"""Prediction-market prices for men's college basketball games, for scoring the ratings against them.

Kalshi: series KXNCAAMBGAME, one market per team (markets settled before Kalshi's historical cutoff are under
/historical). Polymarket: the College Basketball series, one moneyline market per game. Both venues have full
coverage from 2025-26 on. Read-only public APIs, no account.

Each market game is first matched to the ESPN game between the same two teams; the price used is the last quote
before ESPN's scheduled tip-off (the venues' own time fields are end-of-game estimates, so later candles include
in-game trading). Kalshi gives hourly yes bid / yes ask / last trade; Polymarket only a price history (mid/last).
Cached per season in .cache/sagarin/{kalshi,polymarket}_<season>.csv; rerunning fetches only what is missing.
"""
from __future__ import annotations

import csv
import datetime as dt
import difflib
import gzip
import json
import os
import re
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass

from . import league
from .data import CACHE, Game, Season

KALSHI = "https://api.elections.kalshi.com/trade-api/v2"
GAMMA = "https://gamma-api.polymarket.com"
CLOB = "https://clob.polymarket.com"
UA = {"User-Agent": "sagarin-replica/1.0", "Accept-Encoding": "gzip"}

FIELDS = ["venue", "id", "game_id", "flip", "tip", "team_a", "team_b", "a_won", "bid", "ask", "last", "volume",
          "fee_rate", "fee_exp"]


def _get(url: str, tries: int = 6):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                raw = r.read()
                if r.headers.get("Content-Encoding") == "gzip":
                    raw = gzip.decompress(raw)
            return json.loads(raw)
        except urllib.error.HTTPError as e:
            if e.code in (400, 404):
                return None
            if e.code == 429 or e.code >= 500:
                time.sleep(2 ** i)            # rate limited or server trouble: back off and retry
                continue
            raise
        except (urllib.error.URLError, TimeoutError, ConnectionError):
            time.sleep(2 ** i)
    return None


def _f(x) -> float | None:
    try:
        return float(x)
    except (TypeError, ValueError):
        return None


def _ts(s: str | None) -> dt.datetime | None:
    if not s:
        return None
    s = s.replace("Z", "+00:00").replace(" ", "T")
    if re.search(r"[+-]\d\d$", s):
        s += ":00"
    try:
        t = dt.datetime.fromisoformat(s)
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)


@dataclass
class Listing:
    venue: str
    id: str
    team_a: str
    team_b: str
    a_won: bool
    when: dt.datetime        # the venue's own (approximate) game time, only used for matching
    ref: str                 # Kalshi market ticker for team_a, or Polymarket token for team_a
    historical: bool = False
    volume: float | None = None
    fee_rate: float = 0.0
    fee_exp: float = 1.0


# ----------------------------------------------------------------------------- listing

def _kalshi_listings() -> list[Listing]:
    by_event: dict[str, list[dict]] = {}
    hist: set[str] = set()
    cur = ""
    while True:                                   # recent: events with their markets
        d = _get(f"{KALSHI}/events?series_ticker={league.current.kalshi}&status=settled&limit=200&with_nested_markets=true"
                 + (f"&cursor={cur}" if cur else ""))
        ev = (d or {}).get("events") or []
        for e in ev:
            if e.get("markets"):
                by_event[e["event_ticker"]] = e["markets"]
        cur = (d or {}).get("cursor")
        if not cur or not ev:
            break
    cur = ""
    while True:                                   # older: the historical archive, market by market
        d = _get(f"{KALSHI}/historical/markets?series_ticker={league.current.kalshi}&limit=1000" + (f"&cursor={cur}" if cur else ""))
        ms = (d or {}).get("markets") or []
        for m in ms:
            if m.get("event_ticker") not in by_event or m["event_ticker"] in hist:
                by_event.setdefault(m["event_ticker"], []).append(m)
                hist.add(m["event_ticker"])
        cur = (d or {}).get("cursor")
        if not cur or not ms:
            break
    out = []
    for ev, ms in by_event.items():
        ms = [m for m in ms if m.get("result") in ("yes", "no")]
        if len(ms) != 2:
            continue
        a, b = ms
        when = _ts(a.get("occurrence_datetime") or a.get("expected_expiration_time"))
        if not when:
            continue
        out.append(Listing("kalshi", ev, a.get("yes_sub_title") or "", b.get("yes_sub_title") or "", a["result"] == "yes",
                           when - dt.timedelta(hours=3), a["ticker"], ev in hist, _f(a.get("volume_fp")), 0.07, 1.0))
    return out


def _pm_fee(m: dict) -> tuple[float, float]:
    fs = m.get("feeSchedule")
    if isinstance(fs, str):
        try:
            fs = json.loads(fs)
        except json.JSONDecodeError:
            fs = None
    if isinstance(fs, dict):
        rate = _f(fs.get("rate") or fs.get("feeRate") or fs.get("takerRate"))
        exp = _f(fs.get("exponent") or fs.get("exp")) or 1.0
        if rate:
            return rate, exp
    return 0.0, 1.0


def _pm_listings() -> list[Listing]:
    out, cur = [], None
    while True:
        d = _get(f"{GAMMA}/events/keyset?series_id={league.current.polymarket}&closed=true&limit=100" + (f"&after_cursor={cur}" if cur else ""))
        ev = (d or {}).get("events") or []
        for e in ev:
            ms = [m for m in e.get("markets") or [] if (m.get("sportsMarketType") or "") == "moneyline"]
            if not ms:
                continue
            m = ms[0]
            try:
                outcomes = json.loads(m.get("outcomes") or "[]")
                tokens = json.loads(m.get("clobTokenIds") or "[]")
                final = [float(x) for x in json.loads(m.get("outcomePrices") or "[]")]
            except (json.JSONDecodeError, ValueError):
                continue
            when = _ts(m.get("gameStartTime") or e.get("startDate"))
            if len(outcomes) != 2 or len(tokens) != 2 or sorted(final) != [0.0, 1.0] or not when:
                continue
            rate, exp = _pm_fee(m)
            out.append(Listing("polymarket", e.get("slug") or str(m.get("id")), outcomes[0], outcomes[1],
                               final[0] == 1.0, when, tokens[0], False, _f(m.get("volumeNum")), rate, exp))
        cur = (d or {}).get("next_cursor")
        if not cur or not ev:
            return out


# ----------------------------------------------------------------------------- matching to ESPN games

_DROP = {"university", "univ", "the", "of"}
# Market spellings of school names that ESPN writes differently (applied before normalising).
_ALIAS = [("massachusetts-lowell", "umass lowell"), ("louisiana-monroe", "ul monroe"),
          ("louisiana-lafayette", "louisiana"), ("texas-rio grande valley", "ut rio grande valley"),
          ("texas-arlington", "ut arlington"), ("texas-san antonio", "utsa"), ("texas-el paso", "utep"),
          ("tennessee-martin", "ut martin"), ("usc upstate", "south carolina upstate"),
          ("nebraska-omaha", "omaha"), ("wisconsin-milwaukee", "milwaukee"), ("wisconsin-green bay", "green bay"),
          ("illinois-chicago", "uic"), ("arkansas-little rock", "little rock"), ("missouri-kansas city", "kansas city"),
          ("maryland-baltimore county", "umbc"), ("maryland-eastern shore", "maryland eastern shore"),
          ("north carolina-", "unc "), ("california-", "uc "), ("cal state-", "cal state ")]


def _norm(s: str) -> str:
    s = s.lower().replace("&amp;", "&").replace("é", "e").replace("'", "")
    for a, b in _ALIAS:
        s = s.replace(a, b)
    s = re.sub(r"\bst\.?(?=\s|$)", "state", s)
    s = re.sub(r"[^a-z0-9&]+", " ", s)
    return " ".join(w for w in s.split() if w not in _DROP)


def _sim(market_name: str, espn_name: str) -> float:
    """Kalshi says 'Michigan St.', Polymarket 'Michigan State Spartans', ESPN 'Michigan State'."""
    a, b = _norm(market_name), _norm(espn_name)
    if not a or not b:
        return 0.0
    if a == b:
        return 1.0
    if a.startswith(b + " "):            # Polymarket adds the mascot
        return 0.97
    return difflib.SequenceMatcher(None, a, b).ratio()


def match(items: list[Listing], sea: Season, min_score: float = 0.80) -> list[tuple[Listing, Game, bool]]:
    """(listing, ESPN game, flip) where flip means team_a is the ESPN away team. Unmatched listings are dropped:
    usually a non-D-I opponent (ESPN's D-I-only list doesn't have the game) or a name the matcher can't pair."""
    by_day: dict[dt.date, list[Game]] = {}
    for g in sea.played():
        by_day.setdefault(g.date, []).append(g)
    out, used = [], set()
    for it in items:
        local = (it.when - dt.timedelta(hours=5)).date()        # ESPN dates are US local dates
        best, score, flip = None, 0.0, False
        for d in (local, local - dt.timedelta(days=1), local + dt.timedelta(days=1)):
            for g in by_day.get(d, []):
                h, a = sea.names[g.home], sea.names[g.away]
                s1 = min(_sim(it.team_a, h), _sim(it.team_b, a))
                s2 = min(_sim(it.team_a, a), _sim(it.team_b, h))
                s, fl = (s1, False) if s1 >= s2 else (s2, True)
                if s > score:
                    best, score, flip = g, s, fl
        if not best or score < min_score or best.id in used:
            continue
        home_won = (not it.a_won) if flip else it.a_won
        if home_won != (best.margin > 0):
            continue                         # results disagree: wrong game
        used.add(best.id)
        out.append((it, best, flip))
    return out


# ----------------------------------------------------------------------------- prices at tip-off

def _kalshi_quote(it: Listing, tip: dt.datetime) -> tuple | None:
    end = int(tip.timestamp())
    path = f"historical/markets/{it.ref}" if it.historical else f"series/{league.current.kalshi}/markets/{it.ref}"
    c = _get(f"{KALSHI}/{path}/candlesticks?start_ts={end - 2 * 86400}&end_ts={end}&period_interval=60")
    for cs in reversed((c or {}).get("candlesticks") or []):
        if cs.get("end_period_ts", 0) > end:
            continue
        pick = lambda part: _f((cs.get(part) or {}).get("close_dollars", (cs.get(part) or {}).get("close")))
        bid, ask, last = pick("yes_bid"), pick("yes_ask"), pick("price")
        if bid and ask and 0 < bid <= ask < 1:
            return bid, ask, last
        if last and 0 < last < 1:
            return None, None, last
    return None


def _pm_quote(it: Listing, tip: dt.datetime) -> tuple | None:
    end = int(tip.timestamp())
    h = _get(f"{CLOB}/prices-history?market={it.ref}&startTs={end - 2 * 86400}&endTs={end}&fidelity=60")
    pts = [x for x in (h or {}).get("history") or [] if x.get("t", 0) <= end]
    return (None, None, float(pts[-1]["p"])) if pts else None


# ----------------------------------------------------------------------------- cache

def _path(venue: str, season: int) -> str:
    return os.path.join(CACHE, league.cache_name(f"{venue}_{season}.csv"))


def load(venue: str, season: int) -> list[dict]:
    p = _path(venue, season)
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def fetch(seasons: list[int], load_season, workers: int = 4, progress=print) -> None:
    os.makedirs(CACHE, exist_ok=True)
    for venue, lister, quoter, nthreads in (("kalshi", _kalshi_listings, _kalshi_quote, workers),
                                            ("polymarket", _pm_listings, _pm_quote, workers * 2)):
        progress(f"{venue}: listing settled games ...")
        items = lister()
        progress(f"{venue}: {len(items)} settled games listed")
        for s in seasons:
            sea = load_season(s)
            pairs = match(items, sea)
            have = {r["id"] for r in load(venue, s)}
            todo = [(it, g, fl) for it, g, fl in pairs if it.id not in have and g.start]
            progress(f"{venue} {s}: {len(pairs)} matched to ESPN D-I games, {len(have)} cached, {len(todo)} to fetch")
            p = _path(venue, s)
            new = not os.path.exists(p) or os.path.getsize(p) == 0
            with open(p, "a", encoding="utf-8", newline="") as f:
                w = csv.DictWriter(f, fieldnames=FIELDS)
                if new:
                    w.writeheader()

                def one(x):
                    it, g, fl = x
                    try:
                        q = quoter(it, g.start)
                    except Exception:            # noqa: BLE001 - one bad game must not stop the download
                        return None
                    return (it, g, fl, q)

                done = 0
                with ThreadPoolExecutor(nthreads) as ex:
                    for res in ex.map(one, todo):
                        done += 1
                        if res is None:
                            continue
                        it, g, fl, q = res
                        bid, ask, last = q if q else (None, None, None)
                        w.writerow({"venue": venue, "id": it.id, "game_id": g.id, "flip": int(fl),
                                    "tip": g.start.isoformat(), "team_a": it.team_a, "team_b": it.team_b,
                                    "a_won": int(it.a_won), "bid": bid, "ask": ask, "last": last, "volume": it.volume,
                                    "fee_rate": it.fee_rate, "fee_exp": it.fee_exp})
                        if done % 500 == 0:
                            f.flush()
                            progress(f"  {done}/{len(todo)}")


# ----------------------------------------------------------------------------- quotes for scoring

@dataclass
class Quote:
    venue: str
    game_id: str
    home_prob: float          # market probability that the ESPN home team wins (Kalshi mid, else last price)
    home_ask: float | None    # cost of a home YES (Kalshi ask; Polymarket last + 1 cent, an assumption)
    away_ask: float | None
    fee_rate: float
    fee_exp: float
    volume: float | None


MIN_PM_VOLUME = 1000.0     # dollars traded over the market's life; thinner Polymarket games are dropped
MAX_SPREAD = 0.10          # Kalshi quotes wider than this aren't a price anyone agreed on


def quotes(venue: str, season: int, dropped: dict | None = None) -> list[Quote]:
    """Tradeable pre-tip quotes. Dropped as untradeable (counted in `dropped`): Polymarket prices still at the 50c
    starting price (nobody traded) or with under MIN_PM_VOLUME traded, and Kalshi spreads wider than MAX_SPREAD."""
    out = []
    for r in load(venue, season):
        bid, ask, last = _f(r["bid"]), _f(r["ask"]), _f(r["last"])
        why = None
        if venue == "polymarket":
            if last is not None and abs(last - 0.5) < 0.005:
                why = "price still at 50c"
            elif (_f(r["volume"]) or 0) < MIN_PM_VOLUME:
                why = f"under ${MIN_PM_VOLUME:,.0f} traded"
        elif bid and ask and ask - bid > MAX_SPREAD:
            why = f"spread over {MAX_SPREAD * 100:.0f}c"
        if why:
            if dropped is not None:
                dropped[why] = dropped.get(why, 0) + 1
            continue
        if bid and ask and 0 < bid <= ask < 1:
            pa, a_ask, b_ask = (bid + ask) / 2, ask, 1 - bid
        elif last and 0 < last < 1:
            pa, a_ask, b_ask = last, min(last + 0.01, 0.99), min(1 - last + 0.01, 0.99)
        else:
            continue                          # no pre-tip quote
        flip = r["flip"] == "1"
        hp, h_ask, w_ask = (1 - pa, b_ask, a_ask) if flip else (pa, a_ask, b_ask)
        out.append(Quote(venue, r["game_id"], hp, h_ask, w_ask, _f(r["fee_rate"]) or 0.0, _f(r["fee_exp"]) or 1.0,
                         _f(r["volume"])))
    return out


def fee(price: float, rate: float, exp: float) -> float:
    """Taker fee per $1 contract: Kalshi 0.07*p*(1-p) (Kalshi rounds the order total up to the cent, which this
    ignores, so small orders pay slightly more); Polymarket rate*(p(1-p))^exp from the market's feeSchedule."""
    if rate <= 0:
        return 0.0
    return rate * (price * (1 - price)) ** exp
