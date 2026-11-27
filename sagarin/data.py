"""Men's college basketball results from ESPN, via the sportsdataverse schedule exports. Cached locally.

One CSV per season (named by the year the season ends: 2027 = 2026-27). The raw files are 4-30 MB with
JSON blobs in them; we keep only the columns we use in .cache/sagarin/games_<season>.csv.
"""
from __future__ import annotations

import csv
import datetime as dt
import io
import os
import time
import urllib.request
from collections import Counter, defaultdict
from dataclasses import dataclass

from . import league

BASE = ("https://github.com/sportsdataverse/sportsdataverse-data/releases/download/"
        "espn_{sdv}_schedules/{file}_schedule_{season}.csv")
CACHE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".cache", "sagarin")
UA = {"User-Agent": "sagarin-replica/1.0"}

COLS = ["id", "game_date", "season_type", "neutral_site", "completed", "notes",
        "home_id", "home_name", "home_conf", "home_score",
        "away_id", "away_name", "away_conf", "away_score", "group_id", "group_name", "start"]

MIN_D1_GAMES = 8   # a team needs this many games against other D-I candidates to count as D-I


def current_season(today: dt.date | None = None) -> int:
    t = today or dt.date.today()
    return t.year + 1 if t.month >= 8 else t.year


def parse_season(s: str | int | None) -> int:
    """'2026-27', '2027', 2027 -> 2027 (seasons are named by the year they end)."""
    if s in (None, ""):
        return current_season()
    s = str(s)
    if "-" in s:
        a, b = s.split("-", 1)
        return int(a) + 1
    return int(s)


def label(season: int) -> str:
    return f"{season - 1}-{str(season)[2:]}"


def download(url: str, timeout: int = 180) -> bytes:
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def _fresh(path: str, max_age_h: float) -> bool:
    return os.path.exists(path) and (time.time() - os.path.getmtime(path)) < max_age_h * 3600


def _reduced(season: int) -> list[dict]:
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, league.cache_name(f"games_{season}.csv"))
    max_age = 6 if season >= current_season() else 24 * 365
    if _fresh(path, max_age):
        with open(path, encoding="utf-8") as f:
            stale = "start" not in f.readline()
        if stale:
            os.remove(path)                   # cache from before conference names were kept
    if not _fresh(path, max_age):
        csv.field_size_limit(1 << 30)
        text = download(BASE.format(sdv=league.current.sdv, file=league.current.sdv_file, season=season)).decode("utf-8")
        with open(path, "w", encoding="utf-8", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLS)
            w.writeheader()
            for r in csv.DictReader(io.StringIO(text, newline="")):
                w.writerow({
                    "id": r["id"], "game_date": r["game_date"], "season_type": r["season_type"],
                    "neutral_site": r["neutral_site"].lower(), "completed": r["status_type_completed"].lower(),
                    "notes": r.get("notes_headline", ""),
                    "home_id": r["home_id"], "home_name": r["home_location"] or r["home_display_name"],
                    "home_conf": r["home_conference_id"], "home_score": r["home_score"],
                    "away_id": r["away_id"], "away_name": r["away_location"] or r["away_display_name"],
                    "away_conf": r["away_conference_id"], "away_score": r["away_score"],
                    "group_id": r.get("groups_id", ""), "group_name": r.get("groups_short_name", ""),
                    "start": r.get("date", ""),
                })
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


@dataclass
class Game:
    id: str
    date: dt.date
    season: int
    postseason: bool
    home: str          # ESPN team id
    away: str
    neutral: bool
    home_score: int | None
    away_score: int | None
    start: dt.datetime | None = None   # scheduled tip-off, UTC

    @property
    def played(self) -> bool:
        return self.home_score is not None

    @property
    def margin(self) -> int:
        return self.home_score - self.away_score

    @property
    def loc(self) -> int:
        """+1 if the home team is really at home, 0 on a neutral floor."""
        return 0 if self.neutral else 1


@dataclass
class Season:
    season: int
    games: list[Game]            # D-I vs D-I only, sorted by date (played and scheduled)
    names: dict[str, str]        # team id -> name
    conf: dict[str, str]         # team id -> ESPN conference id (current affiliation, cosmetic only)
    conf_names: dict[str, str] = None   # ESPN conference id -> short name (from conference games)

    @property
    def teams(self) -> list[str]:
        return sorted(self.names)

    def played(self, before: dt.date | None = None) -> list[Game]:
        return [g for g in self.games if g.played and (before is None or g.date < before)]


def _utc(s: str | None) -> dt.datetime | None:
    if not s:
        return None
    try:
        t = dt.datetime.fromisoformat(s.replace("Z", "+00:00"))
    except ValueError:
        return None
    return t if t.tzinfo else t.replace(tzinfo=dt.timezone.utc)


def load(season: int) -> Season:
    rows = _reduced(season)
    seen, raw = set(), []
    for r in rows:
        if r["id"] in seen or not r["home_id"] or not r["away_id"]:
            continue
        seen.add(r["id"])
        done = r["completed"] == "true"
        try:
            hs, as_ = (int(float(r["home_score"])), int(float(r["away_score"]))) if done else (None, None)
        except ValueError:
            hs, as_ = None, None
        if done and hs == 0 and as_ == 0:
            hs = as_ = None          # cancelled / forfeits come through as 0-0
        raw.append((r, Game(r["id"], dt.date.fromisoformat(r["game_date"][:10]), season,
                            r["season_type"] == "3", r["home_id"], r["away_id"],
                            r["neutral_site"] == "true", hs, as_, _utc(r.get("start")))))

    # Division I: ESPN tags D-I teams with a conference id, but with today's affiliation, so a school that
    # moved up later still looks D-I in old seasons. Prune teams that don't play a D-I schedule.
    names, conf = {}, {}
    for r, _ in raw:
        for side in ("home", "away"):
            if r[f"{side}_conf"]:
                names[r[f"{side}_id"]] = r[f"{side}_name"]
                conf[r[f"{side}_id"]] = r[f"{side}_conf"]
    d1 = set(names)
    while True:
        n = Counter()
        for _, g in raw:
            if g.home in d1 and g.away in d1:
                n[g.home] += 1
                n[g.away] += 1
        drop = {t for t in d1 if n[t] < MIN_D1_GAMES}
        if not drop:
            break
        d1 -= drop
    games = sorted((g for _, g in raw if g.home in d1 and g.away in d1), key=lambda g: (g.date, g.id))
    cnames = {}
    for r, _ in raw:
        if r.get("group_id") and r.get("group_name") and r["group_id"] == r["home_conf"]:
            cnames[r["group_id"]] = r["group_name"]
    return Season(season, games, {t: names[t] for t in d1}, {t: conf[t] for t in d1}, cnames)


def find_team(sea: Season, query: str) -> str:
    """Team id from a (partial) name or an ESPN id."""
    if query in sea.names:
        return query
    q = query.lower().strip()
    exact = [t for t, n in sea.names.items() if n.lower() == q]
    if exact:
        return exact[0]
    part = [t for t, n in sea.names.items() if q in n.lower()]
    if len(part) == 1:
        return part[0]
    if not part:
        raise SystemExit(f"no team matches {query!r}")
    raise SystemExit(f"{query!r} is ambiguous: " + ", ".join(sorted(sea.names[t] for t in part)))


def records(games: list[Game]) -> dict[str, list[int]]:
    wl = defaultdict(lambda: [0, 0])
    for g in games:
        if not g.played or g.margin == 0:
            continue
        w, l = (g.home, g.away) if g.margin > 0 else (g.away, g.home)
        wl[w][0] += 1
        wl[l][1] += 1
    return wl
