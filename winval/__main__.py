"""WINVAL-style NBA player ratings (adjusted plus-minus), command line.

  python -m winval ratings  [--season 2026-27] [--min 500] [--top 50] [--ridge 2000]
  python -m winval page     [--season ...] [--markdown]          full table in the Sagarin page layout (WINVAL.md)
  python -m winval backtest [--seasons 2022:2026]                 tune the ridge: first half of a season -> second half

Add --league mens / --league womens for college basketball (2009-10 on; ratings per 40 minutes).
Seasons are named by the year they end (2027 = 2026-27). Data: NBA Stats possessions via sportsdataverse,
cached in .cache/winval. Run from the repository root.
"""
from __future__ import annotations

import argparse
import math
import statistics
import sys

from . import data, model

RIDGE = 2000.0       # default penalty, in possessions (see backtest; docs/WINVAL.md)


def _season_range(s: str) -> list[int]:
    a, _, b = s.partition(":")
    a = data.parse_season(a)
    return list(range(a, data.parse_season(b) + 1)) if b else [a]


def fit_season(season: int, ridge: float, garbage: bool = True, league: str = "nba"):
    se = data.load_league(league, season)
    f = model.fit(se.possessions, ridge=ridge, garbage=garbage, minutes=se.minutes, pace=model.season_pace(se))
    return se, f


def min_minutes(se, given: float | None) -> float:
    """Default cut-off: 500 minutes in a full season, scaled down early in the season."""
    if given is not None:
        return given
    top = max(se.minutes.values()) if se.minutes else 0
    return min(500.0, max(50.0, 0.18 * top))


def cmd_ratings(a):
    se, f = fit_season(data.parse_season(a.season), a.ridge, not a.no_garbage, a.league)
    cut = min_minutes(se, a.min)
    ps = sorted((p for p in f.players if f.minutes[p] >= cut), key=lambda p: -f.net(p))
    lg = {"nba": "NBA", "mens": "men's D-I", "womens": "women's D-I"}[a.league]
    print(f"{data.label(se.season)} {lg}, {len({q.game for q in se.possessions})} games, ridge {a.ridge:g}, "
          f"home court {f.home * 100:+.1f} per 100, pace {f.pace:.1f}; players with {cut:.0f}+ minutes")
    u = se.game_minutes
    print(f"{'':>4} {'player':<26} {'team':<12} {'min':>5} {'net/' + str(u):>7} {'off/' + str(u):>7} {'def/' + str(u):>7} "
          f"{'raw/' + str(u):>7}")
    for i, p in enumerate(ps[: a.top], 1):
        print(f"{i:4d} {se.names.get(p, p)[:26]:<26} {se.team_of.get(p, '')[:12]:<12} {f.minutes[p]:5.0f} "
              f"{f.per48(f.net(p)):+7.1f} {f.per48(f.off[p]):+7.1f} {f.per48(f.dfn[p]):+7.1f} {f.per48(f.raw[p]):+7.1f}")


def cmd_page(a):
    from . import page
    season = data.parse_season(a.season)
    se, f = fit_season(season, a.ridge, league=a.league)
    out = page.build(se, f, min_minutes(se, a.min), a.ridge)
    sys.stdout.write(page.markdown(out, se) if a.markdown else "\n".join(out) + "\n")


def _game_margins(poss, predict):
    """Per game: (actual home margin, predicted home margin) from the possessions as played."""
    act, pred = {}, {}
    for q in poss:
        s = 1 if q.off_home else -1
        act[q.game] = act.get(q.game, 0) + s * q.points
        pred[q.game] = pred.get(q.game, 0.0) + s * predict(q)
    return [(act[g], pred[g]) for g in act]


def _rmse(pairs):
    return math.sqrt(sum((x - y) ** 2 for x, y in pairs) / len(pairs))


def _win_acc(pairs):
    return sum((x > 0) == (y > 0) for x, y in pairs if x != 0) / len(pairs)


def cmd_backtest(a):
    ridges = [float(x) for x in a.ridges.split(",")]
    res = {}
    for s in _season_range(a.seasons):
        se = data.load_league(a.league, s)
        reg = [q for q in se.possessions if a.league != "nba" or q.game[:3] == "002"]
        dates = sorted({q.date for q in reg})
        cut = dates[len(dates) // 2]
        train = [q for q in se.possessions if q.date < cut]
        test = [q for q in se.possessions if q.date >= cut]
        pace = model.season_pace(se)
        rows = {}
        # team-only ratings: the same regression with each team as one "player"
        tq = [data.Possession(q.game, q.date, (q.off_team,), (q.def_team,), q.off_home, q.points, q.seconds, q.garbage,
                              neutral=q.neutral)
              for q in train]
        tf = model.fit(tq, ridge=a.team_ridge, pace=pace)
        rows["team ratings only"] = _game_margins(test, lambda q: model.predict_possession(
            tf, data.Possession(q.game, q.date, (q.off_team,), (q.def_team,), q.off_home, 0, 0, False, neutral=q.neutral)))
        # raw plus-minus, scaled by one factor fitted on the training half
        f0 = model.fit(train, ridge=1e9, pace=pace)          # huge ridge: ratings ~0, gives mu, h and raw
        rawsum = lambda q: (sum(f0.raw.get(p, 0) for p in q.off) - sum(f0.raw.get(p, 0) for p in q.dfn)) / 100
        base = lambda q: f0.mu + f0.home * (0.5 if q.off_home else -0.5)
        num = sum(rawsum(q) * (q.points - base(q)) for q in train)
        den = sum(rawsum(q) ** 2 for q in train) or 1
        k = num / den
        rows["raw plus-minus"] = _game_margins(test, lambda q: base(q) + k * rawsum(q))
        prev = None
        for r in ridges:
            f = model.fit(train, ridge=r, pace=pace, init=prev)
            prev = f
            rows[f"adjusted, ridge {r:g}"] = _game_margins(test, lambda q, f=f: model.predict_possession(f, q))
        res[s] = rows
        print(f"{data.label(s)}: trained on {len(train):,} possessions before {cut}, tested on "
              f"{len({q.game for q in test})} games", file=sys.stderr)
        for name, pairs in rows.items():
            print(f"  {name:<24} margin RMSE {_rmse(pairs):6.2f}   winner {_win_acc(pairs):6.1%}", file=sys.stderr)
    print(f"\nSecond half of each season predicted from the first half, game margins given the lineups actually used")
    names = list(next(iter(res.values())).keys())
    print(f"{'':<26}" + "".join(f"{data.label(s):>10}" for s in res) + f"{'all':>10}{'winner':>9}")
    for nm in names:
        allp = [x for s in res for x in res[s][nm]]
        print(f"{nm:<26}" + "".join(f"{_rmse(res[s][nm]):10.2f}" for s in res) + f"{_rmse(allp):10.2f}"
              f"{_win_acc(allp):9.1%}")


def main(argv=None):
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(prog="python -m winval", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--league", choices=["nba", "mens", "womens"], default="nba",
                        help="nba (default), or men's / women's college basketball")
    r = sub.add_parser("ratings", parents=[common], help="ranked players")
    r.add_argument("--season")
    r.add_argument("--min", type=float, help="minimum minutes (default: 500, less early in the season)")
    r.add_argument("--top", type=int, default=50)
    r.add_argument("--ridge", type=float, default=None, help="0 = plain least squares, closest to the 2002 method")
    r.add_argument("--no-garbage", action="store_true", help="drop garbage-time possessions")
    r.set_defaults(fn=cmd_ratings)
    pg = sub.add_parser("page", parents=[common], help="full table in the Sagarin page layout")
    pg.add_argument("--season")
    pg.add_argument("--min", type=float)
    pg.add_argument("--ridge", type=float, default=None)
    pg.add_argument("--markdown", action="store_true")
    pg.set_defaults(fn=cmd_page)
    b = sub.add_parser("backtest", parents=[common], help="tune the ridge penalty out of sample")
    b.add_argument("--seasons", default="2022:2026")
    b.add_argument("--ridges", default="0,250,1000,2000,4000,8000,16000")
    b.add_argument("--team-ridge", type=float, default=500.0)
    b.set_defaults(fn=cmd_backtest)
    a = ap.parse_args(argv)
    if getattr(a, "ridge", 0) is None:      # tuned out of sample: NBA 2000, college 1000 (docs/WINVAL.md)
        a.ridge = RIDGE if a.league == "nba" else 1000.0
    a.fn(a)


if __name__ == "__main__":
    main()
