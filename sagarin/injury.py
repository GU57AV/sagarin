"""Injury adjustment: a team's RATING without one or more of its players, from WINVAL player ratings.

    RATING without them = RATING - K * sum over the missing players of (NET - REPL) * share * played

  NET     the player's WINVAL rating, points per 40 minutes better than an average player (both ends)
  share   the fraction of the game he is on the floor when he plays (34 of 40 minutes = 0.85)
  played  the fraction of his team's games he has played: the team rating already reflects the games he missed
  REPL    the rating of the players who take his minutes
  K       a scale, because the ridge penalty pulls every WINVAL rating toward zero

K and REPL are fitted by `python -m sagarin injury --backtest`: every game in which a regular did not appear in the
play-by-play, predicted walk-forward with and without the adjustment (docs/INJURY.md). College only: the team ratings
are college ratings, and the player ratings come from the same NCAA play-by-play (winval package).
"""
from __future__ import annotations

import datetime as dt
import json
import math
import os
from collections import defaultdict
from dataclasses import dataclass

# Fitted on the backtest (docs/INJURY.md). REPL is per 40 minutes.
# Men 2024-25 + 2025-26 (5,570 games), women the same seasons (4,668 games).
K = {"mens": 0.24, "womens": 0.28}
REPL = {"mens": -5.2, "womens": -9.0}
RIDGE = 1000.0                       # the college WINVAL default

REGULAR_PLAYED = 0.6                 # a regular has played at least 60% of his team's games so far ...
REGULAR_SHARE = 0.35                 # ... and is on the floor at least 35% of the time when he plays (14 minutes)
MIN_TEAM_GAMES = 5
MIN_GAME_POSS = 100                  # a game with fewer possessions in the play-by-play has gaps: skip it


@dataclass
class GameLineups:
    game: str
    date: dt.date
    poss: dict[str, int]                         # team -> possessions in the game (offense + defense)
    on: dict[str, dict[str, int]]                # team -> player -> possessions on the floor


def lineups(possessions) -> list[GameLineups]:
    """Who played in each game, and for how much of it, from the possessions (team ids are ESPN ids)."""
    gs: dict[str, GameLineups] = {}
    for q in possessions:
        g = gs.get(q.game)
        if g is None:
            g = gs[q.game] = GameLineups(q.game, q.date, defaultdict(int), defaultdict(lambda: defaultdict(int)))
        for team, five in ((q.off_team, q.off), (q.def_team, q.dfn)):
            g.poss[team] += 1
            for p in five:
                g.on[team][p] += 1
    return sorted(gs.values(), key=lambda g: (g.date, g.game))


class Usage:
    """Running totals per team and player: games played and share of the floor. Add games in date order."""

    def __init__(self):
        self.team_games = defaultdict(int)
        self.games = defaultdict(int)          # (team, player) -> games played
        self.share = defaultdict(float)        # (team, player) -> sum of on-floor shares in games played

    def add(self, g: GameLineups):
        for t, n in g.poss.items():
            if n < MIN_GAME_POSS / 2:
                continue
            self.team_games[t] += 1
            for p, k in g.on[t].items():
                self.games[t, p] += 1
                self.share[t, p] += k / n

    def player(self, team: str, p: str) -> tuple[float, float]:
        """(share when playing, fraction of team games played)."""
        n = self.games.get((team, p), 0)
        tg = self.team_games.get(team, 0)
        return (self.share[team, p] / n if n else 0.0), (n / tg if tg else 0.0)

    def roster(self, team: str):
        return [p for (t, p) in self.games if t == team]

    def regulars(self, team: str) -> list[str]:
        if self.team_games.get(team, 0) < MIN_TEAM_GAMES:
            return []
        out = []
        for p in self.roster(team):
            share, played = self.player(team, p)
            if played >= REGULAR_PLAYED and share >= REGULAR_SHARE:
                out.append(p)
        return out


def team_loss(players, team: str, us: Usage, net: dict[str, float], k: float, repl: float) -> float:
    """Points a team loses without these players (positive = weaker)."""
    tot = 0.0
    for p in players:
        share, played = us.player(team, p)
        tot += (net.get(p, 0.0) - repl) * share * played
    return k * tot


# ----------------------------------------------------------------------------- player ratings, cached

def _cache_path(league: str, season: int, tag: str) -> str:
    from winval import data as wdata
    return os.path.join(wdata.CACHE, f"net_{league}_{season}_{tag}.json")


def player_net(league: str, season: int, se, before: dt.date | None = None) -> dict[str, float]:
    """WINVAL NET per 40 minutes for every player, fitted on the possessions before `before` (all if None).
    Cached by date and possession count, so a refreshed season is refitted."""
    from winval import model as wmodel
    poss = [q for q in se.possessions if before is None or q.date < before]
    last = max((q.date for q in poss), default=None)
    tag = f"{before or 'all'}_{last}_{len(poss)}_r{RIDGE:g}"
    path = _cache_path(league, season, tag)
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    f = wmodel.fit(poss, ridge=RIDGE, pace=wmodel.season_pace(se))
    out = {p: f.per48(f.net(p)) for p in f.players}
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(out, fh)
    return out


# ----------------------------------------------------------------------------- live use (predict --out)

def find_player(se, us: Usage, teams: list[str], query: str) -> tuple[str, str]:
    """(team, player id) for a (partial) player name on one of the given teams."""
    q = query.lower().strip()
    cands = [(t, p) for t in teams for p in us.roster(t)]
    exact = [c for c in cands if se.names.get(c[1], "").lower() == q]
    if len(exact) == 1:
        return exact[0]
    part = [c for c in (exact or cands) if q in se.names.get(c[1], "").lower()]
    if len(part) == 1:
        return part[0]
    if not part:
        raise SystemExit(f"no player on either team matches {query!r}")
    raise SystemExit(f"{query!r} is ambiguous: " + ", ".join(sorted(se.names[p] for _, p in part)))


def live(league: str, season: int, teams: list[str], out_names: list[str]):
    """For predict --out: {team: points lost}, and a line per missing player."""
    from winval import data as wdata
    se = wdata.load_college(league, season)
    us = Usage()
    for g in lineups(se.possessions):
        us.add(g)
    found = [find_player(se, us, teams, name) for name in out_names]      # name errors before the slow fit
    net = player_net(league, season, se)
    loss, lines = defaultdict(float), []
    for t, p in found:
        share, played = us.player(t, p)
        d = team_loss([p], t, us, net, K[league], REPL[league])
        loss[t] += d
        lines.append((t, se.names.get(p, p), net.get(p, 0.0), share, played, d))
    return loss, lines


# ----------------------------------------------------------------------------- backtest

def checkpoints(season: int) -> list[dt.date]:
    y = season - 1
    return [dt.date(y, 12, 1), dt.date(y, 12, 22), dt.date(season, 1, 12), dt.date(season, 2, 2),
            dt.date(season, 2, 23)]


@dataclass
class Case:
    season: int
    game: object                 # sagarin Game
    pred: float                  # walk-forward RATING margin, home minus away
    x: float                     # sum (NET * share * played), away missing minus home missing
    s: float                     # sum (share * played), away minus home: minutes lost
    out: list[tuple[str, str, float, float, float]]   # team, player, NET, share, played


def cases(league: str, season: int, preds: dict, progress=None) -> list[Case]:
    """Every D-I game from the first checkpoint on in which at least one regular of either team didn't play.
    preds: game id -> (Game, walk-forward RATING margin)."""
    from winval import data as wdata
    se = wdata.load_college(league, season)
    games = lineups(se.possessions)
    cps = checkpoints(season)
    nets = {}
    for cp in cps:
        if progress:
            progress(f"  {league} {season}: WINVAL fit on games before {cp}")
        nets[cp] = player_net(league, season, se, cp)
    us = Usage()
    out = []
    i = 0
    while i < len(games):
        d = games[i].date
        day = [g for g in games[i:] if g.date == d]
        i += len(day)
        cp = max((c for c in cps if c <= d), default=None)
        for g in day:
            if cp is None or g.game not in preds or sum(g.poss.values()) < MIN_GAME_POSS:
                continue
            gm, pred = preds[g.game]
            missing = {t: [p for p in us.regulars(t) if p not in g.on.get(t, {})] for t in (gm.home, gm.away)}
            if not any(missing.values()) or any(g.poss.get(t, 0) < MIN_GAME_POSS / 2 for t in (gm.home, gm.away)):
                continue
            x = s = 0.0
            rows = []
            for t, sign in ((gm.home, -1), (gm.away, 1)):
                for p in missing[t]:
                    share, played = us.player(t, p)
                    n = nets[cp].get(p, 0.0)
                    x += sign * n * share * played
                    s += sign * share * played
                    rows.append((t, se.names.get(p, p), n, share, played))
            out.append(Case(season, gm, pred, x, s, rows))
        for g in day:
            us.add(g)
    return out


def fit_scale(cs: list[Case]) -> tuple[float, float]:
    """Least squares: residual = K * x - K * REPL * s. Returns (K, REPL)."""
    r = [c.game.margin - c.pred for c in cs]
    sxx = sum(c.x * c.x for c in cs)
    sss = sum(c.s * c.s for c in cs)
    sxs = sum(c.x * c.s for c in cs)
    sxr = sum(c.x * y for c, y in zip(cs, r))
    ssr = sum(c.s * y for c, y in zip(cs, r))
    det = sxx * sss - sxs * sxs
    if abs(det) < 1e-12:
        return (sxr / sxx if sxx else 0.0), 0.0
    a = (sxr * sss - ssr * sxs) / det
    b = (ssr * sxx - sxr * sxs) / det
    return a, (-b / a if a else 0.0)


def rmse(cs: list[Case], k: float, repl: float, minutes_only: float | None = None) -> float:
    """minutes_only: ignore WINVAL, every missing minute costs this many points per 40 (the 'a regular is out' rule)."""
    se = 0.0
    for c in cs:
        adj = k * (c.x - repl * c.s) if minutes_only is None else minutes_only * c.s
        se += (c.game.margin - c.pred - adj) ** 2
    return math.sqrt(se / len(cs)) if cs else float("nan")


def fit_minutes_only(cs: list[Case]) -> float:
    r = [c.game.margin - c.pred for c in cs]
    sss = sum(c.s * c.s for c in cs)
    return sum(c.s * y for c, y in zip(cs, r)) / sss if sss else 0.0
