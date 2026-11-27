"""The rating engines.

Every rating is in points: expected margin = rating(home) - rating(away) + home edge (0 on a neutral floor).

  PREDICTOR   weighted least squares on the score margin, with diminishing returns on big margins
  RECENT      PREDICTOR with games weighted down exponentially by age
  GOLDEN_MEAN Elo principles applied to the scores: each game's result is the win probability its margin
              implies (a 20-point win is a 0.97 "win"), fitted by a probit Bradley-Terry model
              (Sagarin's ELO_SCORE of 2012-13, which GOLDEN_MEAN replaced - see README)
  ELO_CHESS   the same probit model on wins and losses only
  RATING      a weighted blend; weights read off Sagarin's own published columns (README)

Early in the season each team is also pulled toward a preseason prior (last season's rating, regressed);
the pull fades to zero once a team has played PRIOR_GAMES games, as Sagarin describes ("BAYESIAN" until the
teams are "WELL CONNECTED", then unbiased).
"""
from __future__ import annotations

import datetime as dt
import math
from dataclasses import dataclass, field

from .data import Game

SQRT2 = math.sqrt(2.0)
INV_SQRT2PI = 1.0 / math.sqrt(2.0 * math.pi)


def Phi(z: float) -> float:
    return 0.5 * (1.0 + math.erf(z / SQRT2))


def phi(z: float) -> float:
    return INV_SQRT2PI * math.exp(-0.5 * z * z)


@dataclass
class Params:
    # diminishing returns: margin m counts as sign(m) * C * ln(1 + |m| / C); C <= 0 means no transform
    dr_c: float = 0.0
    recent_half_life: float = 40.0   # days
    sigma: float = 11.4              # sd of the actual margin around the expected margin (win prob = Phi(m/sigma))
    elo_sigma: float = 10.6          # ELO_CHESS / ELO_SCORE probit scale (calibrated against his columns)
    elo_tau: float = 12.0            # ELO_CHESS / GOLDEN_MEAN: prior sd of a team's rating, points
    prior_games: float = 25.0        # preseason prior fades to zero over this many games...
    prior_weight: float = 12.0       # ...starting at this many pseudo-games
    carry: float = 0.8               # preseason prior = carry * last season's rating
    new_team: float = -12.0          # preseason prior for a team with no rating last season
    gm_k: float = 20.0               # GOLDEN_MEAN: Huber threshold, points
    # RATING blend (component -> weight); see README for where these came from
    blend: dict = field(default_factory=lambda: dict(BLEND_MODERN))


# Sagarin's final RATING regressed on his own published component columns, per season (the fit is
# near exact: residual sd 0.01-0.12 points). The default is the 2015-16..2022-23 average.
SEASON_BLEND = {
    2011: {"elo_chess": 0.49, "predictor": 0.50},
    2012: {"elo_chess": 0.20, "predictor": 0.79},
    2013: {"elo_score": 0.50, "predictor": 0.50},
    2014: {"golden_mean": 0.14, "predictor": 0.74, "elo_chess": 0.11},
    2015: {"golden_mean": 0.30, "predictor": 0.39, "elo_score": 0.31},
    2016: {"predictor": 0.49, "golden_mean": 0.32, "recent": 0.19},
    2017: {"predictor": 0.62, "golden_mean": 0.38, "recent": 0.00},
    2018: {"predictor": 0.76, "golden_mean": 0.18, "recent": 0.05},
    2019: {"predictor": 0.74, "golden_mean": 0.17, "recent": 0.08},
    2022: {"predictor": 0.72, "golden_mean": 0.24, "recent": 0.04},
    2023: {"predictor": 0.25, "golden_mean": 0.25, "recent": 0.50},
}
BLEND_MODERN = {"predictor": 0.60, "golden_mean": 0.26, "recent": 0.14}
BLEND_CLASSIC = {"elo_chess": 0.50, "predictor": 0.50}
CENTER = 72.0     # Sagarin's scale: D-I average about 72, sd about 8.6 (published finals 2011-2023)

COMPONENTS = ("predictor", "golden_mean", "recent", "elo_chess", "elo_score")
PUB_NAMES = {"PREDICTOR": "predictor", "GOLDEN_MEAN": "golden_mean", "RECENT": "recent",
             "ELO_CHESS": "elo_chess", "PURE_ELO": "elo_chess", "ELO_SCORE": "elo_score"}


def dr(m: float, c: float) -> float:
    if c <= 0:
        return float(m)
    return math.copysign(c * math.log1p(abs(m) / c), m)


# ----------------------------------------------------------------------------- solvers

def _prior_terms(teams, games, prior, p: Params):
    """Per-team prior mean and pseudo-game weight, fading as the team plays."""
    n = {t: 0 for t in teams}
    for g in games:
        n[g.home] += 1
        n[g.away] += 1
    mu, w = {}, {}
    for t in teams:
        mu[t] = prior.get(t, 0.0) if prior else 0.0
        w[t] = p.prior_weight * max(0.0, 1.0 - n[t] / p.prior_games) if prior else 0.0
    return mu, w


def _cg(n, hi, ai, lc, w, y, pdiag, pmu, x, tol=1e-7, maxit=400):
    """Solve the normal equations of  sum_k w_k (y_k - (x[hi_k] - x[ai_k] + x[n]*lc_k))^2 + sum_i pdiag_i (x_i - pmu_i)^2
    by Jacobi-preconditioned conjugate gradient. x has n team entries plus the home edge at x[n]. In place."""
    m = n + 1
    ridge = 1e-6                                   # pins down the overall level when nothing else does
    diag = [pdiag[i] + ridge for i in range(n)] + [ridge]
    b = [pdiag[i] * pmu[i] for i in range(n)] + [0.0]
    for h, a, l, wk, yk in zip(hi, ai, lc, w, y):
        diag[h] += wk
        diag[a] += wk
        diag[n] += wk * l * l
        b[h] += wk * yk
        b[a] -= wk * yk
        b[n] += wk * l * yk

    def A(v):
        out = [(pdiag[i] + ridge) * v[i] for i in range(n)] + [ridge * v[n]]
        vh = v[n]
        for h, a, l, wk in zip(hi, ai, lc, w):
            d = wk * (v[h] - v[a] + vh * l)
            out[h] += d
            out[a] -= d
            out[n] += d * l
        return out

    Ax = A(x)
    r = [b[i] - Ax[i] for i in range(m)]
    z = [r[i] / diag[i] for i in range(m)]
    p = z[:]
    rz = sum(r[i] * z[i] for i in range(m))
    bn = sum(v * v for v in b) ** 0.5 or 1.0
    for _ in range(maxit):
        if sum(v * v for v in r) ** 0.5 < tol * bn:
            break
        Ap = A(p)
        pAp = sum(p[i] * Ap[i] for i in range(m))
        if pAp <= 0:
            break
        al = rz / pAp
        for i in range(m):
            x[i] += al * p[i]
            r[i] -= al * Ap[i]
        z = [r[i] / diag[i] for i in range(m)]
        rz2 = sum(r[i] * z[i] for i in range(m))
        be = rz2 / rz
        rz = rz2
        p = [z[i] + be * p[i] for i in range(m)]
    return x


def _index(teams, games):
    ix = {t: i for i, t in enumerate(teams)}
    return ix, [ix[g.home] for g in games], [ix[g.away] for g in games], [g.loc for g in games]


def wls(teams, games, ys, ws, mu, pw, init=None, h0=3.0):
    """Minimise sum w (y - (r_home - r_away + H*loc))^2 + sum pw (r - mu)^2.

    Returns (ratings, H). Without any prior weight the ratings are centred on 0."""
    ix, hi, ai, lc = _index(teams, games)
    n = len(teams)
    x = [(init or {}).get(t, mu.get(t, 0.0)) for t in teams] + [h0]
    _cg(n, hi, ai, lc, ws, ys, [pw[t] for t in teams], [mu[t] for t in teams], x)
    r = {t: x[ix[t]] for t in teams}
    if not any(v > 0 for v in pw.values()):
        m = sum(r.values()) / n
        r = {t: v - m for t, v in r.items()}
    return r, x[n]


def probit(teams, games, outcomes, sigma, tau, mu, pw, init=None, h0=3.0, tol=1e-3, max_iter=30):
    """MAP probit Bradley-Terry: P(home wins) = Phi((r_home - r_away + H*loc) / sigma).

    outcomes are 0..1 (fractional results allowed). Prior: r ~ N(mu, tau^2) plus pw pseudo-games at mu.
    Fitted by iteratively reweighted least squares (Fisher scoring)."""
    ix, hi, ai, lc = _index(teams, games)
    n = len(teams)
    info0 = (2.0 / math.pi) / sigma ** 2      # Fisher information of one game at z = 0
    pdiag = [1.0 / tau ** 2 + pw[t] * info0 for t in teams]
    pmu = [mu[t] for t in teams]
    x = [(init or {}).get(t, mu.get(t, 0.0)) for t in teams] + [h0]
    for _ in range(max_iter):
        W, Y = [], []
        for h, a, l, s in zip(hi, ai, lc, outcomes):
            eta = x[h] - x[a] + x[n] * l
            z = eta / sigma
            P = min(max(Phi(z), 1e-9), 1 - 1e-9)
            d = max(phi(z), 1e-12)
            wk = d * d / (P * (1 - P)) / sigma ** 2
            W.append(wk)
            Y.append(eta + (s - P) * d / (P * (1 - P)) / sigma / wk)
        old = x[:]
        _cg(n, hi, ai, lc, W, Y, pdiag, pmu, x, tol=1e-6)
        if max(abs(u - v) for u, v in zip(x, old)) < tol:
            break
    return {t: x[ix[t]] for t in teams}, x[n]


# ----------------------------------------------------------------------------- the ratings

@dataclass
class Ratings:
    asof: dt.date | None
    comp: dict[str, dict[str, float]]   # component -> team -> rating (centred on 0)
    home: dict[str, float]              # component -> home edge
    rating: dict[str, float]            # blended RATING
    home_rating: float
    games: list[Game]

    def margin(self, home: str, away: str, neutral: bool = False, which: str = "rating") -> float:
        r = self.rating if which == "rating" else self.comp[which]
        h = self.home_rating if which == "rating" else self.home[which]
        return r[home] - r[away] + (0.0 if neutral else h)


def fit(teams, games: list[Game], p: Params, prior: dict | None = None, asof: dt.date | None = None,
        warm: Ratings | None = None, components=None) -> Ratings:
    """Fit every component on the given (played, D-I) games."""
    components = components or set(COMPONENTS) & (set(p.blend) | {"predictor"})
    mu, pw = _prior_terms(teams, games, prior, p)
    comp, home = {}, {}
    ws = lambda k: (warm.comp.get(k) if warm else None)
    hs = lambda k: (warm.home.get(k, 3.0) if warm else 3.0)
    ys = [dr(g.margin, p.dr_c) for g in games]
    if "predictor" in components:
        comp["predictor"], home["predictor"] = wls(teams, games, ys, [1.0] * len(games), mu, pw,
                                                   ws("predictor"), hs("predictor"))
    if "recent" in components:
        end = asof or (max(g.date for g in games) + dt.timedelta(days=1) if games else None)
        lam = math.log(2) / p.recent_half_life
        w = [math.exp(-lam * (end - g.date).days) for g in games]
        comp["recent"], home["recent"] = wls(teams, games, ys, w, mu, pw, ws("recent"), hs("recent"))
    if "golden_mean" in components:
        # Huber regression on the raw margin (iteratively reweighted): a residual beyond gm_k points counts
        # linearly instead of squared - a "middle way" between PREDICTOR and the capped ELO_SCORE. A guess.
        r0, h0 = ws("golden_mean"), hs("golden_mean")
        w = [1.0] * len(games)
        ym = [float(g.margin) for g in games]
        for _ in range(6):
            r0, h0 = wls(teams, games, ym, w, mu, pw, r0, h0)
            w = [min(1.0, p.gm_k / max(1e-9, abs(y - (r0[g.home] - r0[g.away] + h0 * g.loc))))
                 for g, y in zip(games, ym)]
        comp["golden_mean"], home["golden_mean"] = r0, h0
    if "elo_score" in components:
        # Sagarin 2015: "the score determines what fraction of a victory was attained", never more than 1
        out = [Phi(g.margin / p.elo_sigma) for g in games]
        comp["elo_score"], home["elo_score"] = probit(teams, games, out, p.elo_sigma, p.elo_tau, mu, pw,
                                                      ws("elo_score"), hs("elo_score"))
    if "elo_chess" in components:
        out = [1.0 if g.margin > 0 else 0.0 for g in games]
        comp["elo_chess"], home["elo_chess"] = probit(teams, games, out, p.elo_sigma, p.elo_tau, mu, pw,
                                                      ws("elo_chess"), hs("elo_chess"))
    # The margin transform shrinks PREDICTOR/RECENT; put them back on a points scale by regressing the real
    # margins on the fitted ones (one factor per component, same games).
    for k in ("predictor", "recent"):
        if k in comp and p.dr_c > 0 and games:
            num = den = 0.0
            for g in games:
                e = comp[k][g.home] - comp[k][g.away] + home[k] * g.loc
                num += e * g.margin
                den += e * e
            if den > 0:
                f = num / den
                comp[k] = {t: v * f for t, v in comp[k].items()}
                home[k] *= f
    # centre each component (priors can shift the mean a little)
    for k in comp:
        m = sum(comp[k].values()) / len(comp[k])
        comp[k] = {t: v - m for t, v in comp[k].items()}
    blend = {k: w for k, w in p.blend.items() if k in comp} or {next(iter(comp)): 1.0}
    wsum = sum(blend.values())
    rating = {t: sum(w * comp[k][t] for k, w in blend.items()) / wsum for t in teams}
    h = sum(w * home[k] for k, w in blend.items()) / wsum
    return Ratings(asof, comp, home, rating, h, games)


# ----------------------------------------------------------------------------- schedule strength etc.

def schedule_strength(team: str, rt: Ratings, sigma: float) -> float | None:
    """Sagarin's SCHEDL: the rating a team would need to expect to win exactly half its games so far,
    given each opponent's rating and where each game was played."""
    opp = []
    for g in rt.games:
        if g.home == team:
            opp.append((rt.rating[g.away], g.loc))
        elif g.away == team:
            opp.append((rt.rating[g.home], -g.loc))
    if not opp:
        return None
    lo, hi = -60.0, 60.0
    for _ in range(50):
        x = (lo + hi) / 2
        e = sum(Phi((x - o + rt.home_rating * loc) / sigma) for o, loc in opp)
        if e < len(opp) / 2:
            lo = x
        else:
            hi = x
    return (lo + hi) / 2


def record_vs_top(team: str, rt: Ratings, top: set[str]) -> tuple[int, int]:
    w = l = 0
    for g in rt.games:
        if g.margin == 0:
            continue
        if g.home == team and g.away in top:
            w, l = (w + 1, l) if g.margin > 0 else (w, l + 1)
        elif g.away == team and g.home in top:
            w, l = (w + 1, l) if g.margin < 0 else (w, l + 1)
    return w, l


def win_prob(margin: float, sigma: float) -> float:
    return Phi(margin / sigma)
