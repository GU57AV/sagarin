"""Betting lines from ESPN: the core odds API (books listed per game, 2023-24 on) or, for older games, the
game summary's "pickcenter" block (consensus spread shown after the game). Spreads are from the home side
(negative = home favoured); where there is no consensus line we take the median of the pre-game books.
One request per game, so this is opt-in and cached per season in .cache/sagarin/lines_<season>.csv.
Resumable: rerun to fill in what is missing."""
from __future__ import annotations

import csv
import json
import os
import threading
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor

from . import league
from .data import CACHE, UA, Season

SUMMARY = "https://site.api.espn.com/apis/site/v2/sports/basketball/{league}/summary?event={id}"
FIELDS = ["id", "provider", "spread", "total"]


def _path(season: int) -> str:
    return os.path.join(CACHE, league.cache_name(f"lines_{season}.csv"))


def load(season: int) -> dict[str, float]:
    """game id -> home spread (negative = home favoured), for games that had a line."""
    p = _path(season)
    if not os.path.exists(p):
        return {}
    out = {}
    with open(p, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            if r["spread"] not in ("", "None"):
                out[r["id"]] = float(r["spread"])
    return out


CORE = ("https://sports.core.api.espn.com/v2/sports/basketball/leagues/{league}/events/{id}/"
        "competitions/{id}/odds?limit=50")


def _get(url: str):
    req = urllib.request.Request(url, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        return {} if e.code == 404 else None
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, ConnectionError):
        return None


def _pick(items) -> tuple[str, float] | None:
    """A consensus line if there is one, else the median of the pre-game books (live feeds skipped)."""
    pre = [(((x.get("provider") or {}).get("name") or ""), x.get("spread")) for x in items]
    pre = [(n, float(s)) for n, s in pre if s is not None and "live" not in n.lower()]
    if not pre:
        return None
    for n, s in pre:
        if "consensus" in n.lower():
            return n, s
    xs = sorted(s for _, s in pre)
    m = len(xs) // 2
    med = xs[m] if len(xs) % 2 else (xs[m - 1] + xs[m]) / 2
    return (pre[0][0] if len(pre) == 1 else f"median of {len(pre)}"), med


def _one(gid: str) -> dict:
    """ESPN core odds (2023-24 on), falling back to the game summary's pickcenter (older seasons)."""
    d = _get(CORE.format(league=league.current.espn, id=gid))
    if d is None:
        return {}                     # network trouble: retry on the next run
    got = _pick(d.get("items") or [])
    if got is None:
        s = _get(SUMMARY.format(league=league.current.espn, id=gid))
        if s is None:
            return {}
        got = _pick(s.get("pickcenter") or [])
    if got is None:
        return {"id": gid, "provider": "", "spread": None, "total": None}
    return {"id": gid, "provider": got[0], "spread": got[1], "total": None}


def fetch(sea: Season, workers: int = 6, progress=print) -> int:
    os.makedirs(CACHE, exist_ok=True)
    p = _path(sea.season)
    done = set()
    if os.path.exists(p):
        with open(p, encoding="utf-8", newline="") as f:
            done = {r["id"] for r in csv.DictReader(f) if r["spread"] not in ("", "None")}
    todo = [g.id for g in sea.played() if g.id not in done]
    progress(f"{sea.season}: {len(done)} cached, {len(todo)} to fetch")
    lock = threading.Lock()
    new = not os.path.exists(p)
    with open(p, "a", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if new:
            w.writeheader()
        n = 0
        with ThreadPoolExecutor(workers) as ex:
            for row in ex.map(_one, todo):
                if not row:
                    continue          # network error: leave it for the next run
                with lock:
                    w.writerow(row)
                    n += 1
                    if n % 500 == 0:
                        f.flush()
                        progress(f"  {n}/{len(todo)}")
    return n
