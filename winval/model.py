"""Adjusted plus-minus, the idea behind WINVAL.

Every possession is one observation: the points the offense scored, explained by who was on the floor.

    points per possession = mu + h * (+1/2 if the offense is at home, -1/2 if away)
                            + sum of the five offensive players' OFF ratings
                            - sum of the five defenders' DEF ratings

Possessions with the same ten players and the same home/away side are pooled and weighted by their count. With
`ridge` > 0 each rating is pulled toward zero (the league average) by that many possessions' worth of weight: the
regularized version (RAPM) that tames players who almost always share the floor. ridge = 0 is plain least squares,
closer to the original 2002 method and much noisier. A player's net rating is OFF + DEF: points per possession better
than an average player, for his team, at both ends.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass

from .data import Possession


@dataclass
class Fit:
    players: list[str]
    off: dict[str, float]       # points per 100 possessions added on offense
    dfn: dict[str, float]       # points per 100 possessions saved on defense
    mu: float                   # league points per possession
    home: float                 # home-minus-away points per possession
    poss: dict[str, int]        # possessions on the floor (offense + defense)
    minutes: dict[str, float]
    raw: dict[str, float]       # raw on-court net per 100 (points for minus against), for comparison
    pace: float                 # possessions per team per 48 minutes

    def net(self, p: str) -> float:
        return self.off[p] + self.dfn[p]

    def per48(self, per100: float) -> float:
        return per100 * self.pace / 100


def pool(poss: list[Possession], garbage: bool = True):
    """Pool possessions by (offense five, defense five, offense at home)."""
    agg = defaultdict(lambda: [0, 0])
    for q in poss:
        if not garbage and q.garbage:
            continue
        k = (tuple(sorted(q.off)), tuple(sorted(q.dfn)), q.side)
        agg[k][0] += 1
        agg[k][1] += q.points
    return agg


def fit(poss: list[Possession], ridge: float = 2000.0, garbage: bool = True, tol: float = 1e-8,
        max_iter: int = 600, init: Fit | None = None, minutes: dict | None = None, pace: float | None = None,
        home: float | None = None) -> Fit:
    """minutes and pace come from the game logs when given (the possession time stamps undercount time).

    Home court is estimated first from a team-level fit and then held fixed (pass `home` to set it). Fitted
    jointly with heavily shrunk player ratings, it soaks up lopsided home wins early in the season (college home
    court came out 9.7 points a game in November instead of about 3.8)."""
    if home is None and ridge > 0 and poss and poss[0].off_team:
        tq = [Possession(q.game, q.date, (q.off_team,), (q.def_team,), q.off_home, q.points, q.seconds, q.garbage,
                         neutral=q.neutral) for q in poss]
        home = fit(tq, ridge=50.0, garbage=garbage, pace=pace, home=float("nan")).home
    fixed = home is not None and home == home          # NaN means "estimate it freely"
    agg = pool(poss, garbage)
    players = sorted({p for (o, d, _) in agg for p in o + d})
    ix = {p: i for i, p in enumerate(players)}
    n = len(players)
    # unknowns: x[0..n-1] OFF, x[n..2n-1] DEF, x[2n] mu, x[2n+1] h
    M = 2 * n + 2
    rows = []
    for (o, d, side), (cnt, pts) in agg.items():
        rows.append(([ix[p] for p in o], [n + ix[p] for p in d], side, cnt, pts / cnt - (home * side if fixed else 0.0)))
    reg = [max(ridge, 1e-6)] * (2 * n) + [1e-9, 1e12 if fixed else 1e-9]   # whisker of ridge keeps unseen ends at 0

    def A(v):
        out = [reg[i] * v[i] for i in range(M)]
        mu, h = v[2 * n], v[2 * n + 1]
        for oi, di, s, w, _ in rows:
            e = mu + h * s
            for i in oi:
                e += v[i]
            for i in di:
                e -= v[i]
            e *= w
            for i in oi:
                out[i] += e
            for i in di:
                out[i] -= e
            out[2 * n] += e
            out[2 * n + 1] += e * s
        return out

    b = [0.0] * M
    diag = list(reg)
    for oi, di, s, w, y in rows:
        for i in oi:
            b[i] += w * y
            diag[i] += w
        for i in di:
            b[i] -= w * y
            diag[i] += w
        b[2 * n] += w * y
        b[2 * n + 1] += w * y * s
        diag[2 * n] += w
        diag[2 * n + 1] += w * s * s

    diag = [d if d > 0 else 1.0 for d in diag]     # a player seen only on one end has no data for the other
    x = [0.0] * M
    tot = sum(r[3] for r in rows)
    x[2 * n] = sum(r[3] * r[4] for r in rows) / tot
    if init:
        for p, i in ix.items():
            x[i] = init.off.get(p, 0.0) / 100
            x[n + i] = init.dfn.get(p, 0.0) / 100
    Ax = A(x)
    r = [b[i] - Ax[i] for i in range(M)]
    z = [r[i] / diag[i] for i in range(M)]
    pv = z[:]
    rz = sum(r[i] * z[i] for i in range(M))
    bn = sum(v * v for v in b) ** 0.5
    for _ in range(max_iter):
        if sum(v * v for v in r) ** 0.5 < tol * bn:
            break
        Ap = A(pv)
        pAp = sum(pv[i] * Ap[i] for i in range(M))
        if pAp <= 0:
            break
        al = rz / pAp
        for i in range(M):
            x[i] += al * pv[i]
            r[i] -= al * Ap[i]
        z = [r[i] / diag[i] for i in range(M)]
        rz2 = sum(r[i] * z[i] for i in range(M))
        be = rz2 / rz
        rz = rz2
        pv = [z[i] + be * pv[i] for i in range(M)]

    # with ridge = 0 the OFF/DEF levels are only identified up to a constant; centre them on the
    # possession-weighted average player so "0" means average
    pos_off, pos_def = defaultdict(int), defaultdict(int)
    for (o, d, _), (cnt, _) in agg.items():
        for p in o:
            pos_off[p] += cnt
        for p in d:
            pos_def[p] += cnt
    off = {p: x[ix[p]] for p in players}
    dfn = {p: x[n + ix[p]] for p in players}
    if ridge == 0:
        mo = sum(off[p] * pos_off[p] for p in players) / sum(pos_off.values())
        md = sum(dfn[p] * pos_def[p] for p in players) / sum(pos_def.values())
        off = {p: v - mo for p, v in off.items()}
        dfn = {p: v - md for p, v in dfn.items()}

    # minutes, raw plus-minus and pace from the possessions themselves
    secs, pf, pa, po, pd = (defaultdict(float) for _ in range(5))
    total_secs = 0.0
    for q in poss:
        total_secs += q.seconds
        for p in q.off:
            secs[p] += q.seconds
            pf[p] += q.points
            po[p] += 1
        for p in q.dfn:
            secs[p] += q.seconds
            pa[p] += q.points
            pd[p] += 1
    raw = {p: 100 * ((pf[p] / po[p] if po[p] else 0) - (pa[p] / pd[p] if pd[p] else 0)) for p in players}
    if pace is None:
        pace = len(poss) / (total_secs / 2880) / 2 if total_secs else 100.0
    mins = {p: (minutes or {}).get(p, secs[p] / 60) for p in players}
    return Fit(players, {p: 100 * v for p, v in off.items()}, {p: 100 * v for p, v in dfn.items()}, x[2 * n],
               home if fixed else x[2 * n + 1], {p: int(po[p] + pd[p]) for p in players}, mins, raw, pace)


def season_pace(se) -> float:
    """Possessions per team per 48 minutes. Each possession belongs to one team-game, and a team-game's minutes in
    the logs are player-minutes (240 for a regulation game, i.e. 48 game minutes), so divide by 240."""
    if getattr(se, "pace", None):
        return se.pace
    return len(se.possessions) / (se.team_minutes / 240) if se.team_minutes else 100.0


def predict_possession(f: Fit, q: Possession) -> float:
    """Expected points for the offense on this possession, from the fitted ratings (unknown players = average)."""
    e = f.mu + f.home * q.side
    e += sum(f.off.get(p, 0.0) for p in q.off) / 100
    e -= sum(f.dfn.get(p, 0.0) for p in q.dfn) / 100
    return e
