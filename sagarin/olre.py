"""OLRE: Brady West's NCAA tournament rating (ordinal logistic regression and expectation).

West, B.T., "A Simple and Flexible Rating Method for Predicting Success in the NCAA Basketball Tournament",
Journal of Quantitative Analysis in Sports 2(3), 2006, and the update with 2007 results, JQAS 4(2), 2008.

For the 64 teams in the bracket (First Four losers dropped, First Four games counted as regular season):
  1. four numbers from the games before the tournament: winning percentage (WINPCT), total point differential
     (DIFF), Sagarin's schedule strength (SAGSOS) and wins against Sagarin's top 30 (TOP30WIN), D-I games only;
  2. a proportional-odds (cumulative logit) model of tournament wins, 0-6, fitted on earlier tournaments;
  3. each team's predicted P(0..6 wins), adjusted by maximum likelihood so the 64 x 7 table has row sums 1 and
     column sums 32, 16, 8, 4, 2, 1, 1 (West used Lang's mph.fit in R for this);
  4. the rating is the expected number of wins.
Sagarin stopped publishing in 2023, which is why West stopped computing OLRE; here SAGSOS and the top 30 come
from this package's replica (SCHEDL and RATING as of the day before the round of 64).

For comparison, as in the papers: expected wins with the bracket played out by a Bradley-Terry model whose
strengths are the teams' Sagarin ranks (64 = best), and, beyond the papers, with this package's own win
probabilities. Both are computed exactly over the bracket instead of by simulating a million tournaments.
"""
from __future__ import annotations

import datetime as dt
import math
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field

from . import data, league, model
from .model import CENTER, Phi

FEATURES = ("WINPCT", "DIFF", "SAGSOS", "TOP30WIN")
TARGETS = (32, 16, 8, 4, 2, 1, 1)          # teams finishing with 0, 1, ..., 6 wins
_TOURNEY = re.compile(r"^(NCAA )?(MEN'S|WOMEN'S) (BASKETBALL )?CHAMPIONSHIP", re.I)
# A first-round game that was never played: (league, season) -> {team that advanced: opponent}.
WALKOVERS = {("mens", 2021): {"2483": "2670"}}     # Oregon advanced, VCU withdrew (COVID), 2021


# ----------------------------------------------------------------------------- the bracket

@dataclass
class Node:
    """A bracket game: a first-round pairing (teams) or the winners of two earlier games (kids)."""
    teams: tuple[str, str] | None = None
    kids: tuple["Node", "Node"] | None = None


@dataclass
class Bracket:
    season: int
    start: dt.date                      # first day of the round of 64
    field: list[str]                    # the 64 teams
    wins: dict[str, int]                # tournament wins (First Four not counted)
    root: Node | None                   # None before the tournament is over
    names: dict[str, str] = field(default_factory=dict)


def bracket(season: int) -> Bracket | None:
    """The tournament from ESPN's notes ('Men's Basketball Championship - ...'). Once it is over: the field, each
    team's wins and the bracket. Before (round of 64 scheduled, First Four played): the field only, root None."""
    allrows = [r for r in data._reduced(season) if r["season_type"] == "3" and _TOURNEY.search(r["notes"] or "")]
    per_day = Counter(r["game_date"][:10] for r in allrows)
    big = [d for d, n in per_day.items() if n >= 8]
    if not big:
        return None
    start = min(big)
    names = {}
    for r in allrows:
        names[r["home_id"]], names[r["away_id"]] = r["home_name"], r["away_name"]
    rows = [r for r in allrows if r["completed"] == "true" and r["home_score"] and r["away_score"]]
    if sum(r["game_date"][:10] >= start for r in rows) < 63 - len(WALKOVERS.get((league.current.key, season), {})):
        # not finished: the field is the teams in the first two days of the main draw (the round of 64)
        d2 = (dt.date.fromisoformat(start) + dt.timedelta(days=1)).isoformat()
        r64 = [r for r in allrows if start <= r["game_date"][:10] <= d2]
        field_ = sorted({t for r in r64 for t in (r["home_id"], r["away_id"]) if t and t != "-1"})
        if len(r64) != 32 or len(field_) != 64:
            return None
        return Bracket(season, dt.date.fromisoformat(start), field_, {}, None, names)
    games = []
    for r in rows:
        if r["game_date"][:10] < start:
            continue                                    # First Four: a regular-season game for the winner
        hs, as_ = int(float(r["home_score"])), int(float(r["away_score"]))
        win, lose = (r["home_id"], r["away_id"]) if hs > as_ else (r["away_id"], r["home_id"])
        games.append((r["start"] or r["game_date"], r["home_id"], r["away_id"], win, lose))
    games.sort()
    wins = Counter(g[3] for g in games)
    # build the tree from each team's path: a game's two sides are the games its two teams won before it
    last: dict[str, Node] = {}
    walk = WALKOVERS.get((league.current.key, season), {})
    for _, h, a, w, l in games:
        sides = []
        for t in (h, a):
            if t in last:
                sides.append(last[t])
            elif t in walk:                             # advanced without playing a first-round game
                sides.append(Node(teams=(t, walk[t])))
                wins[t] += 1
            else:
                sides.append(None)
        if sides == [None, None]:
            node = Node(teams=(h, a))
        elif None in sides:
            return None                                 # unexpected shape: give up rather than guess
        else:
            node = Node(kids=tuple(sides))
        last[w] = node
    root = last[max(wins, key=wins.get)]
    field_ = sorted(set(_leaves(root)))
    if len(field_) != 64:
        return None
    return Bracket(season, dt.date.fromisoformat(start), field_, {t: wins.get(t, 0) for t in field_}, root, names)


def _leaves(n: Node):
    if n.teams:
        yield from n.teams
    else:
        for k in n.kids:
            yield from _leaves(k)


def expected_wins(root: Node, pwin) -> dict[str, float]:
    """Exact expected tournament wins when team i beats j with probability pwin(i, j)."""
    ew = defaultdict(float)

    def go(n: Node) -> dict[str, float]:          # team -> P(wins this game)
        if n.teams:
            a, b = n.teams
            left, right = {a: 1.0}, {b: 1.0}
        else:
            left, right = go(n.kids[0]), go(n.kids[1])
        out = {}
        for x, px in left.items():
            out[x] = px * sum(py * pwin(x, y) for y, py in right.items())
        for y, py in right.items():
            out[y] = py * sum(px * pwin(y, x) for x, px in left.items())
        for t, p in out.items():
            ew[t] += p
        return out

    go(root)
    return dict(ew)


# ----------------------------------------------------------------------------- the four inputs

def features(br: Bracket, rt: model.Ratings, sigma: float) -> dict[str, list[float]]:
    """WINPCT, DIFF, SAGSOS, TOP30WIN from the D-I games before the round of 64 (rt fitted on exactly those)."""
    top = set(sorted(rt.rating, key=rt.rating.get, reverse=True)[:30])
    w, l, diff = Counter(), Counter(), Counter()
    for g in rt.games:
        if g.margin == 0:
            continue
        hw = g.margin > 0
        w[g.home if hw else g.away] += 1
        l[g.away if hw else g.home] += 1
        diff[g.home] += g.margin
        diff[g.away] -= g.margin
    out = {}
    for t in br.field:
        n = w[t] + l[t]
        sos = model.schedule_strength(t, rt, sigma)
        out[t] = [w[t] / n if n else 0.5, float(diff[t]), CENTER + (sos or 0.0),
                  float(model.record_vs_top(t, rt, top)[0])]
    return out


# ----------------------------------------------------------------------------- ordinal logistic regression

def _sig(z: float) -> float:
    return 1 / (1 + math.exp(-z)) if z >= 0 else math.exp(z) / (1 + math.exp(z))


@dataclass
class OLR:
    """Cumulative logit, as in SAS PROC LOGISTIC: P(WINS <= j) = 1 / (1 + exp(-(alpha_j + x.beta)))."""
    alpha: list[float]                  # 6 increasing intercepts
    beta: list[float]                   # one per feature, on the original scale
    n: int = 0

    def probs(self, x) -> list[float]:
        eta = sum(b * v for b, v in zip(self.beta, x))
        cum = [_sig(a + eta) for a in self.alpha] + [1.0]
        return [max(1e-12, cum[0])] + [max(1e-12, cum[j] - cum[j - 1]) for j in range(1, 7)]


def fit_olr(X: list[list[float]], y: list[int], iters: int = 100) -> OLR:
    """Maximum likelihood by Newton's method (numerical Hessian; 10 parameters), on standardized features."""
    k = len(X[0])
    mu = [sum(r[i] for r in X) / len(X) for i in range(k)]
    sd = [max(1e-9, math.sqrt(sum((r[i] - mu[i]) ** 2 for r in X) / len(X))) for i in range(k)]
    Z = [[(r[i] - mu[i]) / sd[i] for i in range(k)] for r in X]
    # params: alpha_0, log(alpha_j - alpha_{j-1}) for j = 1..5, beta (standardized)
    cnt = Counter(y)
    cum, th = 0, []
    for j in range(6):
        cum += cnt.get(j, 0)
        q = min(max(cum / len(y), 1e-3), 1 - 1e-3)
        th.append(math.log(q / (1 - q)))
    th = [th[0]] + [math.log(max(1e-3, th[j] - th[j - 1])) for j in range(1, 6)]
    theta = th + [0.0] * k

    def unpack(t):
        a = [t[0]]
        for j in range(1, 6):
            a.append(a[-1] + math.exp(t[j]))
        return a, t[6:]

    def nll(t):
        a, b = unpack(t)
        s = 0.0
        for z, yy in zip(Z, y):
            eta = sum(bi * zi for bi, zi in zip(b, z))
            hi = _sig(a[yy] + eta) if yy < 6 else 1.0
            lo = _sig(a[yy - 1] + eta) if yy > 0 else 0.0
            s -= math.log(max(hi - lo, 1e-300))
        return s

    h = 1e-4
    m = len(theta)
    f0 = nll(theta)
    for _ in range(iters):
        g = [(nll(theta[:i] + [theta[i] + h] + theta[i + 1:]) - nll(theta[:i] + [theta[i] - h] + theta[i + 1:])) / (2 * h)
             for i in range(m)]
        H = [[0.0] * m for _ in range(m)]
        for i in range(m):
            for j in range(i, m):
                def at(di, dj):
                    t = list(theta)
                    t[i] += di
                    t[j] += dj
                    return nll(t)
                v = (at(h, h) - at(h, -h) - at(-h, h) + at(-h, -h)) / (4 * h * h)
                H[i][j] = H[j][i] = v
        for i in range(m):
            H[i][i] += 1e-6
        step = _solve(H, g)
        lam, ok = 1.0, False
        while lam > 1e-6:
            t = [a - lam * s for a, s in zip(theta, step)]
            f = nll(t)
            if f < f0:
                theta, ok = t, True
                break
            lam /= 2
        if not ok or f0 - f < 1e-9:
            if ok:
                f0 = f
            break
        f0 = f
    a, b = unpack(theta)
    beta = [bi / sd[i] for i, bi in enumerate(b)]
    shift = sum(bi * mu[i] / sd[i] for i, bi in enumerate(b))
    return OLR([aj - shift for aj in a], beta, len(y))


def _solve(A, b):
    n = len(b)
    M = [row[:] + [b[i]] for i, row in enumerate(A)]
    for c in range(n):
        p = max(range(c, n), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        if abs(M[c][c]) < 1e-15:
            continue
        for r in range(n):
            if r != c:
                f = M[r][c] / M[c][c]
                for k in range(c, n + 1):
                    M[r][k] -= f * M[c][k]
    return [M[i][n] / M[i][i] if abs(M[i][i]) > 1e-15 else 0.0 for i in range(n)]


# ----------------------------------------------------------------------------- the marginal adjustment

def adjust(P: list[list[float]], targets=TARGETS, iters: int = 2000, tol: float = 1e-10) -> list[list[float]]:
    """Treat the predicted probabilities as an observed table and find the maximum-likelihood fitted table with
    row sums 1 and column sums `targets` (Lang's multinomial-Poisson model, as West did with mph.fit).

    Lagrange conditions give m_ij = p_ij / (a_i + b_j); solved by alternating one-dimensional root finds for each
    a_i and b_j (coordinate ascent on the concave dual)."""
    n, k = len(P), len(P[0])
    a, b = [1.0] * n, [0.0] * k

    def root(ps, others, target):
        # find x with sum p / (x + o) = target, x + o > 0 for all o; the sum falls as x rises
        lo = -min(others) + 1e-12
        hi = lo + 1.0
        while sum(p / (hi + o) for p, o in zip(ps, others)) > target:
            hi = lo + (hi - lo) * 2
        for _ in range(200):
            mid = (lo + hi) / 2
            if sum(p / (mid + o) for p, o in zip(ps, others)) > target:
                lo = mid
            else:
                hi = mid
            if hi - lo < 1e-14 * max(1.0, abs(hi)):
                break
        return (lo + hi) / 2

    for _ in range(iters):
        for i in range(n):
            a[i] = root(P[i], b, 1.0)
        for j in range(k):
            b[j] = root([P[i][j] for i in range(n)], a, targets[j])
        worst = max(abs(sum(P[i][j] / (a[i] + b[j]) for j in range(k)) - 1) for i in range(n))
        if worst < tol:
            break
    return [[P[i][j] / (a[i] + b[j]) for j in range(k)] for i in range(n)]


def rake(P: list[list[float]], targets=TARGETS, iters: int = 1000, tol: float = 1e-10) -> list[list[float]]:
    """The same margins by iterative proportional fitting: m_ij = p_ij * r_i * c_j (the table closest to P in
    Kullback-Leibler terms). Not West's method; a variant that keeps each team's probabilities in proportion."""
    M = [r[:] for r in P]
    for _ in range(iters):
        for j, tj in enumerate(targets):
            f = tj / sum(r[j] for r in M)
            for r in M:
                r[j] *= f
        worst = 0.0
        for r in M:
            sr = sum(r)
            worst = max(worst, abs(sr - 1))
            for j in range(len(r)):
                r[j] /= sr
        if worst < tol:
            break
    return M


# ----------------------------------------------------------------------------- one season, and the backtest

@dataclass
class SeasonData:
    br: Bracket
    X: dict[str, list[float]]
    rating: dict[str, float]            # RATING as of the day before the round of 64
    sigma: float


def season_data(season: int, params_for, current_ratings, comps) -> SeasonData | None:
    br = bracket(season)
    if br is None:
        return None
    sea = data.load(season)
    p = params_for(season, "modern")
    rt = current_ratings(sea, p, br.start, comps)
    return SeasonData(br, features(br, rt, p.sigma), rt.rating, p.sigma)


@dataclass
class Result:
    season: int
    ew: dict[str, dict[str, float]]     # method -> team -> expected wins
    P: dict[str, list[float]]           # team -> the model's P(0..6 wins), before any adjustment
    fit: OLR


METHODS = ("OLRE", "OLRE unadjusted", "OLRE raked", "Bradley-Terry ranks", "RATING")
# OLRE = West's rating (MLE-adjusted); raked = proportional adjustment instead; Bradley-Terry ranks = the
# papers' comparison; RATING = this package's ratings played through the bracket.


def predict(sd: SeasonData, train: list[SeasonData]) -> Result:
    X = [s.X[t] for s in train for t in s.br.field]
    y = [s.br.wins[t] for s in train for t in s.br.field]
    olr = fit_olr(X, y)
    teams = sd.br.field
    P0 = [olr.probs(sd.X[t]) for t in teams]
    ev = lambda P: {t: sum(j * p for j, p in enumerate(r)) for t, r in zip(teams, P)}
    ew = {"OLRE": ev(adjust(P0)), "OLRE unadjusted": ev(P0), "OLRE raked": ev(rake(P0))}
    if sd.br.root is None:
        return Result(sd.br.season, ew, dict(zip(teams, P0)), olr)
    rank = {t: 64 - i for i, t in enumerate(sorted(teams, key=sd.rating.get, reverse=True))}
    ew["Bradley-Terry ranks"] = expected_wins(sd.br.root, lambda i, j: rank[i] / (rank[i] + rank[j]))
    ew["RATING"] = expected_wins(sd.br.root, lambda i, j: Phi((sd.rating[i] - sd.rating[j]) / sd.sigma))
    return Result(sd.br.season, ew, dict(zip(teams, P0)), olr)


def sse(ew: dict[str, float], wins: dict[str, int]) -> float:
    return sum((ew[t] - wins[t]) ** 2 for t in wins)


def corr(ew: dict[str, float], wins: dict[str, int]) -> float:
    ts = list(wins)
    x, y = [ew[t] for t in ts], [wins[t] for t in ts]
    mx, my = sum(x) / len(x), sum(y) / len(y)
    sxy = sum((a - mx) * (b - my) for a, b in zip(x, y))
    return sxy / math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))
