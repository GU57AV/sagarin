"""Score the ratings against Kalshi, Polymarket and the sportsbook line on the same games, and test whether
betting the model's disagreements would have paid after fees. Model probabilities are walk-forward: each game is
rated only from games played on earlier days."""
from __future__ import annotations

import math
from collections import defaultdict

from . import data, lines, markets
from .model import Phi


def _clip(p: float) -> float:
    return min(max(p, 1e-4), 1 - 1e-4)


def _logit(p: float) -> float:
    p = _clip(p)
    return math.log(p / (1 - p))


def score(pairs) -> dict:
    """pairs: (prob home wins, home won 0/1)."""
    n = len(pairs)
    if not n:
        return {"n": 0}
    ll = -sum(math.log(_clip(p)) if y else math.log(1 - _clip(p)) for p, y in pairs) / n
    br = sum((p - y) ** 2 for p, y in pairs) / n
    acc = sum((p > 0.5) == bool(y) for p, y in pairs if p != 0.5) / n
    return {"n": n, "ll": ll, "brier": br, "acc": acc}


def logistic(X: list[list[float]], y: list[int], iters: int = 50) -> list[float]:
    """Logistic regression by Newton's method (no intercept term unless X has a column of ones)."""
    k = len(X[0])
    b = [0.0] * k
    for _ in range(iters):
        g = [0.0] * k
        H = [[0.0] * k for _ in range(k)]
        for x, t in zip(X, y):
            z = sum(bi * xi for bi, xi in zip(b, x))
            p = 1 / (1 + math.exp(-max(-30, min(30, z))))
            for i in range(k):
                g[i] += (t - p) * x[i]
                for j in range(k):
                    H[i][j] += p * (1 - p) * x[i] * x[j]
        # solve H d = g
        A = [row[:] + [gi] for row, gi in zip(H, g)]
        for i in range(k):
            piv = max(range(i, k), key=lambda r: abs(A[r][i]))
            A[i], A[piv] = A[piv], A[i]
            for r in range(k):
                if r != i and A[i][i]:
                    f = A[r][i] / A[i][i]
                    A[r] = [a - f * c for a, c in zip(A[r], A[i])]
        d = [A[i][k] / A[i][i] for i in range(k)]
        b = [bi + di for bi, di in zip(b, d)]
        if max(abs(di) for di in d) < 1e-8:
            break
    return b


def run(seasons: list[int], walk, p, out=print, thresholds=(0.0, 0.02, 0.05, 0.08, 0.12)) -> None:
    rows = []          # one per (game, venue): dict
    for s in seasons:
        preds = {g.id: (g, pr["rating"]) for g, pr, _ in walk(s, p, tuple(p.blend))}
        lk = lines.load(s)
        for venue in ("kalshi", "polymarket"):
            raw = markets.load(venue, s)
            dropped: dict = {}
            qs = markets.quotes(venue, s, dropped)
            why = ", ".join(f"{n} {k}" for k, n in dropped.items())
            out(f"{data.label(s)} {venue}: {len(raw)} games matched to ESPN D-I games, {len(qs)} with a tradeable pre-tip "
                f"quote" + (f" (dropped: {why})" if why else ""))
            for q in qs:
                if q.game_id not in preds:
                    continue
                g, m = preds[q.game_id]
                rows.append({"season": s, "venue": venue, "g": g, "q": q, "model": Phi(m / p.sigma),
                             "margin": m, "book": Phi(-lk[g.id] / p.sigma) if g.id in lk else None,
                             "y": int(g.margin > 0)})
    if not rows:
        out("no matched games: run `python -m sagarin markets --fetch` first")
        return

    out("\nAccuracy on the same games (probability the home team wins; lower log loss / Brier is better)")
    out(f"{'':38} {'games':>6} {'log loss':>9} {'Brier':>7} {'accuracy':>9}")
    for venue in ("kalshi", "polymarket"):
        for s in seasons + [None]:
            has_book = any(r["book"] is not None for r in rows)
            sub = [r for r in rows if r["venue"] == venue and (s is None or r["season"] == s)
                   and (r["book"] is not None or not has_book)]
            if not sub:
                continue
            tag = f"{venue} {data.label(s) if s else 'all'}"
            for name, key in (("Sagarin replica", "model"), (venue.capitalize(), None)) +                     ((("sportsbook line", "book"),) if has_book else ()):
                pr = [((r["q"].home_prob if key is None else r[key]), r["y"]) for r in sub]
                sc = score(pr)
                out(f"{tag + ': ' + name:<38} {sc['n']:6d} {sc['ll']:9.4f} {sc['brier']:7.4f} {sc['acc']:9.1%}")
            out("")

    # Does the model add information the market doesn't have?  y ~ a*logit(market) + b*logit(model)
    out("Information test: logistic fit of the result on logit(market) and logit(model), all games")
    for venue in ("kalshi", "polymarket"):
        sub = [r for r in rows if r["venue"] == venue]
        X = [[_logit(r["q"].home_prob), _logit(r["model"])] for r in sub]
        y = [r["y"] for r in sub]
        b = logistic(X, y)
        both = score([(1 / (1 + math.exp(-(b[0] * x[0] + b[1] * x[1]))), t) for x, t in zip(X, y)])
        mk = score([(r["q"].home_prob, r["y"]) for r in sub])
        out(f"  {venue:<11} weight on market {b[0]:5.2f}, on model {b[1]:5.2f}; log loss market alone {mk['ll']:.4f}, "
            f"combined {both['ll']:.4f} (in-sample, {len(sub)} games)")
        if len(seasons) > 1:
            tr = [r for r in sub if r["season"] == seasons[0]]
            te = [r for r in sub if r["season"] != seasons[0]]
            if tr and te:
                b2 = logistic([[_logit(r["q"].home_prob), _logit(r["model"])] for r in tr], [r["y"] for r in tr])
                comb = score([(1 / (1 + math.exp(-(b2[0] * _logit(r["q"].home_prob) + b2[1] * _logit(r["model"])))),
                               r["y"]) for r in te])
                mk2 = score([(r["q"].home_prob, r["y"]) for r in te])
                out(f"  {'':<11} fitted on {data.label(seasons[0])}, tested on later games: market {mk2['ll']:.4f}, "
                    f"combined {comb['ll']:.4f} ({len(te)} games)")

    # Betting: take the side the model likes when its probability beats the ask + fee by the threshold.
    out("\nBetting test: one $1 contract on the model's side when model prob - (ask + fee) >= threshold")
    out("(Kalshi: real ask from the last pre-tip candle, fee 0.07*p*(1-p). Polymarket: last price + 1 cent,"
        " an assumed half-spread, plus the market's fee if it has one.)")
    out(f"{'':12} {'edge >=':>8} {'bets':>6} {'won':>6} {'avg price':>10} {'profit':>9} {'ROI':>7}   by season")
    for venue in ("kalshi", "polymarket"):
        for t in thresholds:
            res = defaultdict(lambda: [0, 0, 0.0, 0.0])      # season -> bets, wins, cost, profit
            for r in rows:
                if r["venue"] != venue:
                    continue
                q = r["q"]
                best = None
                for side, prob, ask in (("home", r["model"], q.home_ask), ("away", 1 - r["model"], q.away_ask)):
                    if ask is None or not 0 < ask < 1:
                        continue
                    cost = ask + markets.fee(ask, q.fee_rate, q.fee_exp)
                    if prob - cost >= t and (best is None or prob - cost > best[0]):
                        best = (prob - cost, side, cost)
                if not best:
                    continue
                _, side, cost = best
                won = (r["y"] == 1) == (side == "home")
                for key in (r["season"], "all"):
                    res[key][0] += 1
                    res[key][1] += won
                    res[key][2] += cost
                    res[key][3] += (1 - cost) if won else -cost
            a = res["all"]
            if not a[0]:
                continue
            per = "  ".join(f"{data.label(s)}: {res[s][0]} bets {res[s][3] / res[s][2]:+.1%}" for s in seasons if res[s][0])
            out(f"{venue:<12} {t:8.0%} {a[0]:6d} {a[1] / a[0]:6.1%} {a[2] / a[0]:10.2f} {a[3]:+9.1f} {a[3] / a[2]:+7.1%}   {per}")
        out("")

    # Where the model and the market disagree most, who was right?
    out("Calibration where they disagree (Kalshi and Polymarket pooled): games grouped by model minus market")
    out(f"{'model - market':>16} {'games':>6} {'model avg':>10} {'market avg':>11} {'home won':>9}")
    buckets = [(-1, -0.15), (-0.15, -0.08), (-0.08, -0.03), (-0.03, 0.03), (0.03, 0.08), (0.08, 0.15), (0.15, 1)]
    for lo, hi in buckets:
        sub = [r for r in rows if lo <= r["model"] - r["q"].home_prob < hi]
        if sub:
            out(f"{f'{lo:+.2f}..{hi:+.2f}':>16} {len(sub):6d} {sum(r['model'] for r in sub) / len(sub):10.1%} "
                f"{sum(r['q'].home_prob for r in sub) / len(sub):11.1%} {sum(r['y'] for r in sub) / len(sub):9.1%}")
