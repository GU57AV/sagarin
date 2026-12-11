"""Sagarin-style men's college basketball ratings, command line.

  python -m sagarin ratings  [--season 2026-27] [--top 50] [--asof YYYY-MM-DD]   ranked table
  python -m sagarin page     [--season ...] [--markdown]                       full table, Sagarin's old layout
  python -m sagarin predict  HOME AWAY [--neutral] [--season ...]               margin and win probability
  python -m sagarin backtest [--seasons 2022-2026] [--lines]                    walk-forward, day by day
  python -m sagarin compare  [--season 2023]                                    vs Sagarin's published final
  python -m sagarin markets  [--seasons 2026:2027] [--fetch]                    vs Kalshi, Polymarket and the line
  python -m sagarin lines    [--season ...]                                     download ESPN lines (about 5 min a season)
  python -m sagarin olre     [--season 2026] [--backtest]                       Brady West's NCAA tournament rating
  python -m sagarin predict  HOME AWAY --out "PLAYER" [--out ...]               the same, without injured players
  python -m sagarin injury   --backtest [--seasons 2025:2026]                   fit and test the injury adjustment

Add --league womens to any command for women's basketball (Sagarin only rated the men; the method carries over).
Seasons are named by the year they end (2027 = 2026-27); "2026-27" works too. Run from the repository root.
Data: ESPN results via sportsdataverse, cached in .cache/sagarin.
"""
from __future__ import annotations

import argparse
import datetime as dt
import math
import sys
import time

from . import data, injury, league, lines, markets, model, olre, page, published, vsmarket
from .model import CENTER, Params, Phi

LABEL = {"rating": "RATING", "predictor": "PREDICTOR", "golden_mean": "GOLDEN_MEAN", "recent": "RECENT",
         "elo_chess": "ELO_CHESS", "elo_score": "ELO_SCORE"}
ALL = ("predictor", "golden_mean", "recent", "elo_chess")


# Settings tuned per league (the men's ones in model.Params; the women's on 2015-16..2018-19, see docs/WOMEN.md).
LEAGUE_PARAMS = {
    "mens": {},
    # Tuned on women's 2014-15..2018-19 walk-forward (flat optimum). Women's team strength is spread about 1.45x
    # wider than the men's (sd of final PREDICTOR 14-15 vs 9-11 points), so the Elo prior and new-team start scale.
    "womens": {"sigma": 11.8, "prior_weight": 4.0, "prior_games": 40.0, "carry": 0.9,
               "elo_sigma": 11.0, "elo_tau": 17.5, "new_team": -17.0},
}


def params_for(season: int, blend: str) -> Params:
    p = Params(**LEAGUE_PARAMS[league.current.key])
    if blend == "season" and season in model.SEASON_BLEND:
        p.blend = dict(model.SEASON_BLEND[season])
    elif blend == "classic":
        p.blend = dict(model.BLEND_CLASSIC)
    else:
        p.blend = dict(model.BLEND_MODERN)
    return p


_prior_cache: dict = {}


def preseason_prior(season: int, p: Params) -> dict[str, float]:
    """carry * last season's final RATING; teams new to D-I start at p.new_team."""
    key = (league.current.key, season, p.carry, p.new_team, p.prior_weight, tuple(sorted(p.blend.items())))
    if key in _prior_cache:
        return _prior_cache[key]
    sea = data.load(season)
    try:
        last = data.load(season - 1)
    except Exception:
        last = None
    out = {}
    if last and last.played():
        q = Params(**{**p.__dict__, "prior_weight": 0.0})
        rt = model.fit(last.teams, last.played(), q, components=set(p.blend))
        for t in sea.teams:
            out[t] = p.carry * rt.rating[t] if t in rt.rating else p.new_team
    _prior_cache[key] = out
    return out


def current_ratings(sea: data.Season, p: Params, asof: dt.date | None, comps) -> model.Ratings:
    games = sea.played(asof)
    prior = preseason_prior(sea.season, p)
    return model.fit(sea.teams, games, p, prior, asof=asof, components=set(comps) | set(p.blend))


# ----------------------------------------------------------------------------- commands

def cmd_ratings(a):
    season = data.parse_season(a.season)
    sea = data.load(season)
    p = params_for(season, a.blend)
    asof = dt.date.fromisoformat(a.asof) if a.asof else None
    rt = current_ratings(sea, p, asof, ALL)
    order = sorted(sea.teams, key=lambda t: -rt.rating[t])
    rank = {k: {t: i + 1 for i, t in enumerate(sorted(sea.teams, key=lambda t: -rt.comp[k][t]))} for k in ALL}
    top25, top50 = set(order[:25]), set(order[:50])
    wl = data.records(rt.games)
    sched = {t: model.schedule_strength(t, rt, p.sigma) for t in sea.teams}
    srank = {t: i + 1 for i, t in enumerate(sorted((t for t in sea.teams if sched[t] is not None),
                                                    key=lambda t: -sched[t]))}
    last = max((g.date for g in rt.games), default=None)
    blend = " + ".join(f"{w:.2f} {LABEL[k]}" for k, w in p.blend.items())
    print(f"{data.label(season)} men's D-I, {len(rt.games)} D-I games through {last}   RATING = {blend}")
    hdr = (f"{'':>4} {'team':<22} {'RATING':>6} {'W':>3} {'L':>3} {'SCHEDL':>12} {'top25':>5} {'top50':>5} | "
           + " | ".join(f"{LABEL[k]:>14}" for k in ALL))
    homes = (f"{'':>4} {'home edge':<22} {rt.home_rating:6.2f} {'':>32} | "
             + " | ".join(f"{rt.home[k]:14.2f}" for k in ALL))
    print(hdr)
    print(homes)
    for i, t in enumerate(order[: a.top], 1):
        w, l = wl.get(t, (0, 0))
        s = sched[t]
        sc = f"{s + CENTER:6.2f}({srank[t]:3d})" if s is not None else f"{'':>12}"
        t25 = "%d-%d" % model.record_vs_top(t, rt, top25 - {t})
        t50 = "%d-%d" % model.record_vs_top(t, rt, top50 - {t})
        comps = " | ".join(f"{rt.comp[k][t] + CENTER:9.2f} {rank[k][t]:4d}" for k in ALL)
        print(f"{i:4d} {sea.names[t][:22]:<22} {rt.rating[t] + CENTER:6.2f} {w:3d} {l:3d} {sc} {t25:>5} {t50:>5} | {comps}")


def cmd_page(a):
    season = data.parse_season(a.season)
    p = params_for(season, a.blend)
    out, last = page.build(season, p, current_ratings)
    text = page.markdown(out, season, last) if a.markdown else "\n".join(out) + "\n"
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stdout.write(text)


def cmd_predict(a):
    season = data.parse_season(a.season)
    sea = data.load(season)
    p = params_for(season, a.blend)
    h, w = data.find_team(sea, a.home), data.find_team(sea, a.away)
    rt = current_ratings(sea, p, None, ALL)
    print(f"{sea.names[h]} {'vs' if a.neutral else 'hosting'} {sea.names[w]}"
          f"{' (neutral floor)' if a.neutral else ''}, ratings through {max((g.date for g in rt.games), default='-')}")
    for k in ("rating",) + ALL:
        m = rt.margin(h, w, a.neutral, k)
        print(f"  {LABEL[k]:<12} expected margin {m:+6.1f} for {sea.names[h]:<20} "
              f"win prob {model.win_prob(m, p.sigma):6.1%}")
    if a.out:
        lg = league.current.key
        loss, rows = injury.live(lg, season, [h, w], a.out)
        print(f"\nWithout {', '.join(r[1] for r in rows)} (WINVAL player ratings, scale {injury.K[lg]:g}, "
              f"replacement {injury.REPL[lg]:+g} per 40):")
        for t, name, net, share, played, d in rows:
            print(f"  {name:<24} {sea.names[t]:<20} WINVAL {net:+5.1f}/40, on the floor {share:4.0%} when playing, "
                  f"played {played:4.0%} of games: {-d:+5.1f} points")
        for t in (h, w):
            if loss.get(t):
                print(f"  {sea.names[t]:<20} RATING {rt.rating[t] + CENTER:6.2f} -> {rt.rating[t] - loss[t] + CENTER:6.2f}")
        m = rt.margin(h, w, a.neutral) - loss.get(h, 0.0) + loss.get(w, 0.0)
        print(f"  {'RATING':<12} expected margin {m:+6.1f} for {sea.names[h]:<20} "
              f"win prob {model.win_prob(m, p.sigma):6.1%}")


def _walk_preds(season: int, p: Params, progress=None) -> dict:
    """game id -> (Game, walk-forward RATING margin), cached in .cache/sagarin per played-game count."""
    import json
    import os
    sea = data.load(season)
    n = len(sea.played())
    path = os.path.join(data.CACHE, league.cache_name(f"walk_{season}_{n}.json"))
    byid = {g.id: g for g in sea.games}
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return {k: (byid[k], v) for k, v in json.load(f).items() if k in byid}
    rows = walk(season, p, (), progress)
    out = {g.id: pr["rating"] for g, pr, _ in rows}
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f)
    return {k: (byid[k], v) for k, v in out.items()}


def cmd_injury(a):
    lg = league.current.key
    seasons = _range(a.seasons)
    say = lambda m: print(m, file=sys.stderr, flush=True)
    by = {}
    for s in seasons:
        say(f"{data.label(s)}: walk-forward team ratings")
        preds = _walk_preds(s, params_for(s, "modern"), say if a.verbose else None)
        by[s] = injury.cases(lg, s, preds, say)
        say(f"  {len(by[s])} games with a regular missing")
    allc = [c for s in seasons for c in by[s]]
    print(f"Injury adjustment, {league.current.label} {data.label(seasons[0])}..{data.label(seasons[-1])}: games from "
          f"Dec 1 in which a regular (played {injury.REGULAR_PLAYED:.0%}+ of games, {injury.REGULAR_SHARE:.0%}+ of the floor)"
          f" did not appear in the play-by-play; RATING walk-forward")
    print(f"\n{'season':<9}{'games':>6} {'no adj':>7} {'K=1':>7} {'minutes':>8} {'fit K':>7} {'REPL':>6} "
          f"{'RMSE fit':>9} {'other season':>13}")
    for s in seasons + ["all"]:
        cs = allc if s == "all" else by[s]
        if not cs:
            continue
        k, repl = injury.fit_scale(cs)
        mo = injury.fit_minutes_only(cs)
        oos = ""
        others = [c for c in allc if s != "all" and c.season != s]
        if others:
            k2, r2 = injury.fit_scale(others)
            oos = f"{injury.rmse(cs, k2, r2):13.2f}"
        lab = data.label(s) if s != "all" else "all"
        print(f"{lab:<9}{len(cs):6d} {injury.rmse(cs, 0, 0):7.2f} {injury.rmse(cs, 1, 0):7.2f} "
              f"{injury.rmse(cs, 0, 0, mo):8.2f} {k:7.2f} {repl:+6.1f} {injury.rmse(cs, k, repl):9.2f} {oos}")
    print("\nno adj: RATING alone. K=1: WINVAL as is. minutes: a flat cost per missing minute, ignoring who it is "
          "(fitted). fit K/REPL: scale and replacement level fitted on those games. other season: K/REPL fitted on the "
          "other season(s) only.")
    # by size of the adjustment
    k, repl = injury.fit_scale(allc)
    print(f"\nBy size of the adjustment (K {k:.2f}, REPL {repl:+.1f}): mean residual of RATING vs mean adjustment")
    bins = [(-99, -6), (-6, -3), (-3, -1), (-1, 1), (1, 3), (3, 6), (6, 99)]
    for lo, hi in bins:
        cs = [c for c in allc if lo <= k * (c.x - repl * c.s) < hi]
        if cs:
            res = sum(c.game.margin - c.pred for c in cs) / len(cs)
            adj = sum(k * (c.x - repl * c.s) for c in cs) / len(cs)
            print(f"  adjustment {lo:+4d}..{hi:+3d}: {len(cs):5d} games, adjustment {adj:+5.1f}, actual residual {res:+5.1f}")
    if a.show:
        big = sorted(allc, key=lambda c: -abs(c.x))[: a.show]
        sea = {s: data.load(s) for s in seasons}
        print(f"\nLargest adjustments:")
        for c in big:
            nm = sea[c.season].names
            g = c.game
            print(f"  {g.date} {nm[g.home]} {g.home_score}-{g.away_score} {nm[g.away]}: RATING {c.pred:+.1f}, "
                  f"adjusted {c.pred + k * (c.x - repl * c.s):+.1f}, actual {g.margin:+d}; out: "
                  + ", ".join(f"{pl} ({nm[t]}, {n:+.1f})" for t, pl, n, sh, pd in c.out))


def walk(season: int, p: Params, comps, progress=None):
    """(game, {component: predicted margin}) for every played game, rated only on earlier days."""
    sea = data.load(season)
    prior = preseason_prior(season, p)
    teams = sea.teams
    played = sea.played()
    dates = sorted({g.date for g in played})
    out, prev = [], None
    for i, d in enumerate(dates):
        train = [g for g in played if g.date < d]
        rt = model.fit(teams, train, p, prior, asof=d, warm=prev, components=set(comps) | set(p.blend))
        prev = rt
        for g in played:
            if g.date == d:
                out.append((g, {k: rt.margin(g.home, g.away, g.neutral, k) for k in ("rating",) + tuple(comps)},
                            len(train)))
        if progress and i % 20 == 0:
            progress(f"  {season} {d} ({i + 1}/{len(dates)})")
    return out


def _metrics(rows, sigma):
    n = len(rows)
    if not n:
        return None
    se = ae = ll = br = acc = 0.0
    for m, pred in rows:
        e = m - pred
        se += e * e
        ae += abs(e)
        pr = min(max(Phi(pred / sigma), 1e-6), 1 - 1e-6)
        y = 1.0 if m > 0 else 0.0
        ll -= y * math.log(pr) + (1 - y) * math.log(1 - pr)
        br += (pr - y) ** 2
        acc += (pr > 0.5) == (y == 1.0)
    return {"n": n, "rmse": (se / n) ** 0.5, "mae": ae / n, "ll": ll / n, "brier": br / n, "acc": acc / n}


def cmd_backtest(a):
    seasons = _range(a.seasons)
    p = params_for(seasons[0], a.blend)
    for k in ("dr_c", "recent_half_life", "sigma", "prior_weight", "prior_games", "carry", "gm_k", "elo_tau"):
        v = getattr(a, k)
        if v is not None:
            setattr(p, k, v)
    comps = ALL if not a.fast else ("predictor",)
    if a.fast:
        p.blend = {"predictor": 1.0}
    t0 = time.time()
    allrows = []
    for s in seasons:
        rows = walk(s, p, comps, progress=(lambda m: print(m, file=sys.stderr)) if a.verbose else None)
        lk = lines.load(s) if a.lines else {}
        allrows += [(s, g, pr, n, lk.get(g.id)) for g, pr, n in rows]
    print(f"walk-forward {seasons[0]}-{seasons[-1]} ({data.label(seasons[0])} .. {data.label(seasons[-1])}),"
          f" sigma {p.sigma}, {time.time() - t0:.0f}s")
    print(f"params: dr_c={p.dr_c} half_life={p.recent_half_life} gm_k={p.gm_k} elo_tau={p.elo_tau} "
          f"prior={p.prior_weight}x{p.prior_games} carry={p.carry} blend={p.blend}")
    late = lambda g: (g.date.month, g.date.day) >= (1, 1) and g.date.month < 8
    sets = [("all games", lambda r: True), ("from Jan 1", lambda r: late(r[1]))]
    keys = ("rating",) + tuple(comps)
    print(f"\n{'':<14}{'':<12} {'games':>6} {'RMSE':>6} {'MAE':>6} {'logloss':>8} {'Brier':>6} {'acc':>6}")
    for name, f in sets:
        sub = [r for r in allrows if f(r)]
        if not sub:
            continue
        for k in keys:
            m = _metrics([(r[1].margin, r[2][k]) for r in sub], p.sigma)
            print(f"{name:<14}{LABEL[k]:<12} {m['n']:6d} {m['rmse']:6.2f} {m['mae']:6.2f} {m['ll']:8.4f} "
                  f"{m['brier']:6.4f} {m['acc']:6.1%}")
        if a.lines:
            wl = [r for r in sub if r[4] is not None]
            if wl:
                mm = _metrics([(r[1].margin, r[2]["rating"]) for r in wl], p.sigma)
                ml = _metrics([(r[1].margin, -r[4]) for r in wl], p.sigma)
                print(f"{name:<14}{'  same games':<12} {mm['n']:6d} {mm['rmse']:6.2f} {mm['mae']:6.2f} "
                      f"{mm['ll']:8.4f} {mm['brier']:6.4f} {mm['acc']:6.1%}   (RATING)")
                print(f"{name:<14}{'  ESPN line':<12} {ml['n']:6d} {ml['rmse']:6.2f} {ml['mae']:6.2f} "
                      f"{ml['ll']:8.4f} {ml['brier']:6.4f} {ml['acc']:6.1%}")
                for edge in (0, 3, 6):
                    w = l = 0
                    for r in wl:
                        line_m = -r[4]
                        d = r[2]["rating"] - line_m
                        res = r[1].margin - line_m
                        if abs(d) < max(edge, 0.5) or res == 0:
                            continue
                        w, l = (w + 1, l) if (d > 0) == (res > 0) else (w, l + 1)
                    if w + l:
                        print(f"{'':<14}  vs spread, model off line by >= {max(edge, 0.5):g}: "
                              f"{w}-{l} ({w / (w + l):.1%}), break-even at -110 is 52.4%")
    if len(seasons) > 1:
        print("\nby season (RATING):")
        for s in seasons:
            m = _metrics([(r[1].margin, r[2]["rating"]) for r in allrows if r[0] == s], p.sigma)
            wl = [r for r in allrows if r[0] == s and r[4] is not None]
            ml = _metrics([(r[1].margin, -r[4]) for r in wl], p.sigma) if wl else None
            extra = f"   line RMSE {ml['rmse']:.2f} on {ml['n']}" if ml else ""
            print(f"  {data.label(s)} {m['n']:5d} games  RMSE {m['rmse']:5.2f}  logloss {m['ll']:.4f}  "
                  f"acc {m['acc']:.1%}{extra}")


def cmd_compare(a):
    if league.current.key != "mens":
        raise SystemExit("Sagarin never published women's ratings, so there is nothing to compare against.")
    season = data.parse_season(a.season)
    pub = published.parse(season)
    sea = data.load(season)
    p = params_for(season, "season")
    comps = {model.PUB_NAMES[c] for c in pub.components if c in model.PUB_NAMES}
    rt = model.fit(sea.teams, sea.played(), Params(**{**p.__dict__, "prior_weight": 0.0}),
                   components=comps | set(ALL))
    mp, un, fz = published.match(list(pub.rows), sea.names)
    print(f"Sagarin: {pub.title}")
    print(f"matched {len(mp)} of {len(pub.rows)} published teams ({len(sea.names)} D-I teams in the ESPN data)"
          + (f"; unmatched: {', '.join(un)}" if un else ""))
    print(f"RATING blend used here: {p.blend}")
    print(f"\n{'column':<12} {'Spearman':>8} {'Pearson':>8} {'RMSE pts':>8} {'top-25 overlap':>15} "
          f"{'home edge ours / his':>22}")
    cols = [("RATING", "rating")] + [(c, model.PUB_NAMES[c]) for c in pub.components if c in model.PUB_NAMES]
    for pc, k in cols:
        names = [n for n in mp if pc in pub.rows[n]]
        his = [pub.rows[n][pc] for n in names]
        ours = [(rt.rating if k == "rating" else rt.comp[k])[mp[n]] for n in names]
        mh = sum(his) / len(his)
        rmse = (sum((o - (h - mh)) ** 2 for o, h in zip(ours, his)) / len(his)) ** 0.5
        top_h = set(sorted(names, key=lambda n: -pub.rows[n][pc])[:25])
        top_o = set(sorted(names, key=lambda n: -ours[names.index(n)])[:25])
        h_ours = rt.home_rating if k == "rating" else rt.home[k]
        h_his = pub.home.get(pc, pub.home.get("RATING"))
        print(f"{pc:<12} {published.spearman(ours, his):8.4f} {published.pearson(ours, his):8.4f} {rmse:8.2f} "
              f"{len(top_h & top_o):>12}/25 {h_ours:>12.2f} / {h_his:.2f}")
    if a.show:
        names = sorted(mp, key=lambda n: pub.rows[n]["rank"])
        our_rank = {t: i + 1 for i, t in enumerate(sorted(sea.teams, key=lambda t: -rt.rating[t]))}
        print(f"\n{'his':>4} {'ours':>4} {'team':<24} {'his':>6} {'ours':>6}")
        for n in names[: a.show]:
            print(f"{pub.rows[n]['rank']:4d} {our_rank[mp[n]]:4d} {n[:24]:<24} {pub.rows[n]['RATING']:6.2f} "
                  f"{rt.rating[mp[n]] + CENTER:6.2f}")
    # schedule strength: compare ranks
    names = [n for n in mp]
    sched = {n: model.schedule_strength(mp[n], rt, p.sigma) for n in names}
    names = [n for n in names if sched[n] is not None]
    print(f"\nSCHEDL (schedule strength) Spearman vs his: "
          f"{published.spearman([sched[n] for n in names], [pub.rows[n]['SCHEDL'] for n in names]):.4f}")


def cmd_markets(a):
    seasons = _range(a.seasons)
    if a.fetch:
        markets.fetch(seasons, data.load, workers=a.workers)
    vsmarket.run(seasons, walk, params_for(seasons[0], a.blend))


def cmd_lines(a):
    if league.current.key == "womens":
        raise SystemExit("ESPN publishes no women's college basketball lines; use the markets command (Kalshi, Polymarket) instead.")
    season = data.parse_season(a.season)
    n = lines.fetch(data.load(season), workers=a.workers)
    print(f"fetched {n}; {len(lines.load(season))} games with a line cached for {data.label(season)}")


OLRE_FIRST = {"mens": 2011, "womens": 2014}     # first season of cached results


def cmd_olre(a):
    """West's OLRE: fitted on every earlier tournament, then the expected wins of each team in the bracket."""
    last = data.parse_season(a.season) if a.season else data.current_season()
    sds = {}
    for y in range(OLRE_FIRST[league.current.key], last + 1):
        if y == 2020:
            continue                                     # no tournament
        sd = olre.season_data(y, params_for, current_ratings, ALL)
        if sd:
            sds[y] = sd
        print(f"  {data.label(y)}: {'bracket' if sd and sd.br.root else 'field only' if sd else 'no tournament yet'}",
              file=sys.stderr, flush=True)
    yrs = sorted(sds)
    if a.backtest:
        done = [y for y in yrs if sds[y].br.root]
        print(f"OLRE walk-forward ({league.current.label}): each tournament predicted from the earlier ones only")
        print("Sum of squared errors, expected vs actual wins over the 64 teams (lower is better); "
              "last row: mean correlation")
        print(f"{'season':<8}" + "".join(f"{m:>20}" for m in olre.METHODS))
        tot, cor, n = {m: 0.0 for m in olre.METHODS}, {m: 0.0 for m in olre.METHODS}, 0
        for i, y in enumerate(done):
            if i < a.min_years:
                continue
            r = olre.predict(sds[y], [sds[z] for z in done[:i]])
            w = sds[y].br.wins
            n += 1
            for m in olre.METHODS:
                tot[m] += olre.sse(r.ew[m], w)
                cor[m] += olre.corr(r.ew[m], w)
            print(f"{data.label(y):<8}" + "".join(f"{olre.sse(r.ew[m], w):20.1f}" for m in olre.METHODS))
        if n:
            print(f"{'mean':<8}" + "".join(f"{tot[m] / n:20.1f}" for m in olre.METHODS))
            print(f"{'corr':<8}" + "".join(f"{cor[m] / n:20.3f}" for m in olre.METHODS))
        return
    target = yrs[-1] if not a.season else data.parse_season(a.season)
    if target not in sds:
        sys.exit(f"no {data.label(target)} tournament in the data (yet)")
    train = [sds[y] for y in yrs if y < target and sds[y].br.root]
    if len(train) < 3:
        sys.exit("need at least three earlier tournaments to fit the model")
    sd = sds[target]
    r = olre.predict(sd, train)
    names = data.load(target).names
    done = sd.br.root is not None
    print(f"OLRE, {data.label(target)} {league.current.label} tournament: model fitted on "
          f"{len(train)} earlier tournaments ({len(train) * 64} teams); inputs as of {sd.br.start - dt.timedelta(days=1)}")
    print("P(WINS <= j) = logistic(alpha_j + " + " + ".join(f"{b:.4g} {f}" for b, f in zip(r.fit.beta, olre.FEATURES))
          + "), alpha = " + ", ".join(f"{x:.3f}" for x in r.fit.alpha))
    hdr = f"{'':>3} {'team':<22} {'WINPCT':>6} {'DIFF':>5} {'SAGSOS':>6} {'TOP30W':>6} |" +           "".join(f"{'P' + str(j):>6}" for j in range(7)) + f" | {'OLRE':>5} {'raked':>5}"
    if done:
        hdr += f" {'RATING':>6} {'actual':>6}"
    print("P0..P6: the model's probabilities of 0..6 wins, before the adjustment to the bracket's totals")
    print(hdr)
    for i, t in enumerate(sorted(sd.br.field, key=lambda t: -r.ew["OLRE"][t]), 1):
        x = sd.X[t]
        line = (f"{i:3d} {names.get(t, sd.br.names.get(t, t))[:22]:<22} {x[0]:6.3f} {x[1]:5.0f} {x[2]:6.2f} {x[3]:6.0f} |"
                + "".join(f"{p:6.3f}" for p in r.P[t]) + f" | {r.ew['OLRE'][t]:5.2f} {r.ew['OLRE raked'][t]:5.2f}")
        if done:
            line += f" {r.ew['RATING'][t]:6.2f} {sd.br.wins[t]:6d}"
        print(line)
    if done:
        print("SSE vs actual wins: " + ", ".join(f"{m} {olre.sse(r.ew[m], sd.br.wins):.1f}" for m in olre.METHODS))


def _range(s: str) -> list[int]:
    a, _, b = s.partition(":") if ":" in s else s.partition("-") if len(s) == 9 and s[4] == "-" else (s, "", "")
    a, b = data.parse_season(a), data.parse_season(b) if b else data.parse_season(a)
    return [y for y in range(a, b + 1) if y not in (2020, 2021) or a == b]


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python -m sagarin", description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--league", choices=sorted(league.LEAGUES), default="mens",
                        help="mens (default) or womens")
    blend_help = "RATING blend: modern (default), classic (ELO_CHESS+PREDICTOR) or season (Sagarin's weights that year)"

    r = sub.add_parser("ratings", parents=[common], help="ranked table")
    r.add_argument("--season")
    r.add_argument("--asof", help="only games before this date")
    r.add_argument("--top", type=int, default=50)
    r.add_argument("--blend", default="modern", help=blend_help)
    r.set_defaults(fn=cmd_ratings)

    pg = sub.add_parser("page", parents=[common], help="full table laid out like Sagarin's old page")
    pg.add_argument("--season")
    pg.add_argument("--blend", default="modern", help=blend_help)
    pg.add_argument("--markdown", action="store_true", help="wrap it as the repo README")
    pg.set_defaults(fn=cmd_page)

    p = sub.add_parser("predict", parents=[common], help="one game")
    p.add_argument("home")
    p.add_argument("away")
    p.add_argument("--neutral", action="store_true")
    p.add_argument("--season")
    p.add_argument("--blend", default="modern", help=blend_help)
    p.add_argument("--out", action="append", metavar="PLAYER",
                   help="a player who won't play (repeat for more); adjusts RATING with WINVAL (docs/INJURY.md)")
    p.set_defaults(fn=cmd_predict)

    ij = sub.add_parser("injury", parents=[common], help="fit and test the WINVAL injury adjustment")
    ij.add_argument("--backtest", action="store_true", help="(the only mode)")
    ij.add_argument("--seasons", default="2025:2026")
    ij.add_argument("--show", type=int, default=0, help="list the N largest adjustments")
    ij.add_argument("-v", "--verbose", action="store_true")
    ij.set_defaults(fn=cmd_injury)

    b = sub.add_parser("backtest", parents=[common], help="walk-forward")
    b.add_argument("--seasons", default="2022:2026",
                   help="e.g. 2022:2026 (end years; 2020 and 2021 are skipped inside a range)")
    b.add_argument("--lines", action="store_true", help="compare with cached ESPN lines (run `lines` first)")
    b.add_argument("--blend", default="modern", help=blend_help)
    b.add_argument("--fast", action="store_true", help="PREDICTOR only")
    b.add_argument("-v", "--verbose", action="store_true")
    for k in ("dr_c", "recent_half_life", "sigma", "prior_weight", "prior_games", "carry", "gm_k", "elo_tau"):
        b.add_argument("--" + k.replace("_", "-"), dest=k, type=float)
    b.set_defaults(fn=cmd_backtest)

    c = sub.add_parser("compare", parents=[common], help="vs Sagarin's published final ratings")
    c.add_argument("--season", default="2023")
    c.add_argument("--show", type=int, default=0, help="list the top N side by side")
    c.set_defaults(fn=cmd_compare)

    mk = sub.add_parser("markets", parents=[common], help="score the ratings against Kalshi, Polymarket and the line")
    mk.add_argument("--seasons", default="2026:2027", help="markets have full coverage from 2025-26 (2026) on")
    mk.add_argument("--fetch", action="store_true", help="download/refresh market prices first (resumable)")
    mk.add_argument("--workers", type=int, default=4, help="Kalshi threads (Polymarket uses twice as many)")
    mk.add_argument("--blend", default="modern", help=blend_help)
    mk.set_defaults(fn=cmd_markets)

    l = sub.add_parser("lines", parents=[common], help="download ESPN closing lines for a season")
    l.add_argument("--season")
    l.add_argument("--workers", type=int, default=12)
    l.set_defaults(fn=cmd_lines)

    o = sub.add_parser("olre", parents=[common], help="Brady West's OLRE tournament rating (expected NCAA wins)")
    o.add_argument("--season", help="tournament to rate (default: the latest in the data)")
    o.add_argument("--backtest", action="store_true", help="walk forward over every tournament instead")
    o.add_argument("--min-years", dest="min_years", type=int, default=3, help="earlier tournaments needed (default 3)")
    o.set_defaults(fn=cmd_olre)

    a = ap.parse_args(argv)
    league.use(a.league)
    a.fn(a)


if __name__ == "__main__":
    main()
