"""NBA possessions with the ten players on the court, home teams and player names, from the sportsdataverse
exports of NBA Stats data (seasons named by the year they end: 2027 = 2026-27). Cached in .cache/winval."""
from __future__ import annotations

import csv
import datetime as dt
import gzip
import io
import os
import time
import urllib.request
from collections import defaultdict
from dataclasses import dataclass, field

BASE = "https://github.com/sportsdataverse/sportsdataverse-data/releases/download"
URLS = {
    "possessions": BASE + "/nba_stats_possessions/nba_possessions_{season}.csv.gz",
    "teams": BASE + "/nba_stats_team_game_logs/team_game_logs_{season}.csv",
    "players": BASE + "/nba_stats_player_game_logs/player_game_logs_{season}.csv",
}
CACHE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), ".cache", "winval")
UA = {"User-Agent": "winval-replica/1.0"}

# game_id: 3-digit season type ("002" regular season, "004" playoffs, "005" play-in, "006" NBA Cup final) + ...
KEEP_TYPES = {"002", "004", "005", "006"}


def current_season(today: dt.date | None = None) -> int:
    t = today or dt.date.today()
    return t.year + 1 if t.month >= 9 else t.year


def parse_season(s) -> int:
    if s in (None, ""):
        return current_season()
    s = str(s)
    return int(s.split("-")[0]) + 1 if "-" in s else int(s)


def label(season: int) -> str:
    return f"{season - 1}-{str(season)[2:]}"


def _fetch(kind: str, season: int) -> str:
    os.makedirs(CACHE, exist_ok=True)
    url = URLS[kind].format(season=season)
    path = os.path.join(CACHE, os.path.basename(url))
    max_age = 6 * 3600 if season >= current_season() else 365 * 86400
    if not (os.path.exists(path) and time.time() - os.path.getmtime(path) < max_age):
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=300) as r:
            raw = r.read()
        with open(path, "wb") as f:
            f.write(raw)
    return path


def _rows(path: str):
    if path.endswith(".gz"):
        with gzip.open(path, "rt", encoding="utf-8", newline="") as f:
            yield from csv.DictReader(f)
    else:
        with open(path, encoding="utf-8", newline="") as f:
            yield from csv.DictReader(f)


@dataclass
class Possession:
    game: str
    date: dt.date
    off: tuple[str, ...]       # five player ids
    dfn: tuple[str, ...]
    off_home: bool
    points: int
    seconds: float
    garbage: bool
    off_team: str = ""
    def_team: str = ""
    neutral: bool = False       # no home court (college neutral sites)

    @property
    def side(self) -> float:
        """+1/2 if the offense is at home, -1/2 if away, 0 on a neutral floor."""
        return 0.0 if self.neutral else (0.5 if self.off_home else -0.5)


@dataclass
class Season:
    season: int
    possessions: list[Possession]
    names: dict[str, str]                     # player id -> name
    team_of: dict[str, str]                   # player id -> latest team abbreviation
    team_names: dict[str, str] = field(default_factory=dict)   # team id -> abbreviation
    games: dict[str, tuple[dt.date, str, str, int, int]] = field(default_factory=dict)  # id -> date, home, away, pts
    minutes: dict[str, float] = field(default_factory=dict)    # player id -> minutes played (game logs)
    team_minutes: float = 0.0                                  # sum of team minutes over all games (240 per regulation game)
    pace: float | None = None          # possessions per team per game, when known directly (college)
    league: str = "nba"
    game_minutes: int = 48


COLLEGE = {
    "mens": BASE + "/ncaa_mbb_possessions/ncaa_mbb_possessions_{season}.csv.gz",
    "womens": BASE + "/ncaa_wbb_possessions/ncaa_wbb_possessions_{season}.csv.gz",
}


def load_league(league: str, season: int) -> Season:
    return load(season) if league == "nba" else load_college(league, season)


def load_college(league: str, season: int) -> Season:
    """Men's or women's D-I possessions (NCAA play-by-play with lineups, via sportsdataverse ncaa_*_possessions).
    Neutral sites come from the ESPN schedule used by the team ratings. Minutes are estimated from possessions."""
    os.makedirs(CACHE, exist_ok=True)
    url = COLLEGE[league].format(season=season)
    path = os.path.join(CACHE, os.path.basename(url))
    max_age = 6 * 3600 if season >= current_season() else 365 * 86400
    if not (os.path.exists(path) and time.time() - os.path.getmtime(path) < max_age):
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=600) as r:
            raw = r.read()
        with open(path, "wb") as f:
            f.write(raw)
    neutral, d1 = set(), None
    try:                                   # D-I games and neutral sites from the sagarin package's ESPN data
        from sagarin import data as sdata, league as slg
        prev = slg.current.key
        slg.use(league)
        try:
            sg = sdata.load(season).games
            neutral = {g.id for g in sg if g.neutral}
            d1 = {g.id for g in sg}
        finally:
            slg.use(prev)
    except Exception:                      # noqa: BLE001 - without it every game counts as a home game
        pass
    poss, names, team_of, last_seen, tname = [], {}, {}, {}, {}
    games = {}
    for r in _rows(path):
        hid, aid = r["home_espn_team_id"] or r["home"], r["away_espn_team_id"] or r["away"]
        tname[hid], tname[aid] = r["home"], r["away"]
        home = [r[f"home_{i}_player_id"] or r[f"home_{i}"] for i in range(1, 6)]
        away = [r[f"away_{i}_player_id"] or r[f"away_{i}"] for i in range(1, 6)]
        if "" in home or "" in away or len(set(home)) < 5 or len(set(away)) < 5:
            continue
        try:
            d = dt.datetime.strptime(r["game_date"], "%m/%d/%Y").date()
        except ValueError:
            continue
        off_home = (r["poss_team_espn_team_id"] or r["poss_team"]) == hid if r["poss_team_espn_team_id"] else \
            r["poss_team"] == r["home"]
        g = r["espn_game_id"] or r["contest_id"]
        if d1 is not None and g not in d1:
            continue                           # D-I vs D-I games only, as in the team ratings
        for i in range(1, 6):
            for side, team in (("home", hid), ("away", aid)):
                pid = r[f"{side}_{i}_player_id"] or r[f"{side}_{i}"]
                names[pid] = r.get(f"{side}_{i}_clean_name") or r[f"{side}_{i}"]
                if d.isoformat() >= last_seen.get(pid, ""):
                    last_seen[pid] = d.isoformat()
                    team_of[pid] = r[side]
        try:
            pts = int(float(r["pts"] or 0))
        except ValueError:
            pts = 0
        poss.append(Possession(g, d, tuple(home if off_home else away), tuple(away if off_home else home), off_home,
                               pts, 0.0, r.get("is_garbage_time") in ("1", "true", "TRUE"),
                               hid if off_home else aid, aid if off_home else hid, g in neutral))
        games.setdefault(g, (d, r["home"], r["away"], 0, 0))
    ngames = len(games)
    pace = len(poss) / (2 * ngames) if ngames else 68.0
    on = defaultdict(int)
    for q in poss:
        for p in q.off + q.dfn:
            on[p] += 1
    # each possession on the floor is half a team-possession pair; a full game is `pace` possessions per team
    minutes = {p: (n / 2) / pace * 40 for p, n in on.items()}
    return Season(season, poss, names, team_of, tname, games, minutes, 0.0, pace, league, 40)


def load(season: int, include_playoffs: bool = True) -> Season:
    """NBA season: possessions with lineups, home teams, names and minutes from the game logs."""
    home, dates, abbr, gpts = {}, {}, {}, defaultdict(dict)
    team_min = 0.0
    for r in _rows(_fetch("teams", season)):
        if r["game_id"][:3] in KEEP_TYPES and (include_playoffs or r["game_id"][:3] == "002"):
            team_min += float(r["min"] or 0)
        abbr[r["team_id"]] = r["team_abbreviation"]
        dates[r["game_id"]] = dt.date.fromisoformat(r["game_date"][:10])
        gpts[r["game_id"]][r["team_id"]] = int(float(r["pts"] or 0))
        if " vs. " in r["matchup"]:
            home[r["game_id"]] = r["team_id"]
    names, team_of, last_seen, mins = {}, {}, {}, defaultdict(float)
    for r in _rows(_fetch("players", season)):
        pid = r["player_id"]
        if r["game_id"][:3] in KEEP_TYPES and (include_playoffs or r["game_id"][:3] == "002"):
            mins[pid] += float(r["min"] or 0)
        names[pid] = r["player_name"]
        d = r["game_date"][:10]
        if d >= last_seen.get(pid, ""):
            last_seen[pid] = d
            team_of[pid] = r["team_abbreviation"]
    poss = []
    for r in _rows(_fetch("possessions", season)):
        g = r["game_id"]
        if g[:3] not in KEEP_TYPES or (not include_playoffs and g[:3] != "002") or g not in home:
            continue
        off = tuple(r[f"off_player_{i}"] for i in range(1, 6))
        dfn = tuple(r[f"def_player_{i}"] for i in range(1, 6))
        if "" in off or "" in dfn:
            continue
        try:
            secs = float(r["start_seconds_remaining"]) - float(r["end_seconds_remaining"])
        except ValueError:
            secs = 0.0
        poss.append(Possession(g, dates.get(g), off, dfn, r["offense_team_id"] == home[g], int(float(r["points"] or 0)),
                               max(secs, 0.0), r.get("is_garbage_time") == "true", r["offense_team_id"],
                               r["defense_team_id"]))
    games = {}
    for g, h in home.items():
        teams = [t for t in gpts[g] if t != h]
        if teams:
            a = teams[0]
            games[g] = (dates[g], abbr[h], abbr[a], gpts[g][h], gpts[g][a])
    return Season(season, poss, names, team_of, abbr, games, dict(mins), team_min)
