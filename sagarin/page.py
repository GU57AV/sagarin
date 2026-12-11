"""The ratings laid out the way Sagarin's old newspaper/web page did: one fixed-width table, the header and
home edges repeated every ten teams, then conference averages. Plain text, or wrapped as the repo README."""
from __future__ import annotations

import datetime as dt
from collections import defaultdict

from . import data, league, model
from .model import CENTER, Params

COLS = ("predictor", "golden_mean", "recent", "elo_chess")
NAMES = {"predictor": "PREDICTOR", "golden_mean": "GOLDEN_MEAN", "recent": "RECENT", "elo_chess": "ELO_CHESS"}
W = 136


def _intro(season: int, n_teams: int, last: dt.date | None, rt: model.Ratings, p: Params) -> list[str]:
    h = rt.home_rating
    blend = ", ".join(f"{NAMES[k]} {w:.0%}" for k, w in p.blend.items())
    if league.current.key == "womens":
        about = [
            f"SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS {data.label(season)}",
            "",
            "Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's",
            "ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it",
            "against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md",
        ]
    else:
        about = [
            f"SAGARIN-METHOD COLLEGE BASKETBALL RATINGS {data.label(season)} - an independent replica",
            "",
            "This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds",
            "his method from what he described on his pages, and matches his published finals (2010-11 through",
            "2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;",
            "against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md",
        ]
    return about + [
        "",
        f"Through games of {last:%Y %B %d %A}." if last else "No games played yet.",
        "",
        f"RATINGS, WON-LOST records and SCHEDULE strengths count only games between the {n_teams} Division I",
        "teams listed here.",
        "",
        "TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE",
        "shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a",
        f"visitor rated 80 is favoured by 5 + {h:.2f} = {5 + h:.1f} points. The chance of winning is about",
        f"NORMDIST(margin / {p.sigma}): favoured by {5 + h:.1f}, the home team wins {model.win_prob(5 + h, p.sigma):.0%} of the time.",
        "",
        "SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,",
        "given who each opponent was and where each game was played. Its rank is in parentheses, followed",
        "by the team's won-lost record against the CURRENT top 25 and top 50 in this table.",
        "",
        "PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed",
        "by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.",
        f"The overall RATING blends {blend}.",
        "Early in the season every team leans on last season's rating; that pull is gone by its 25th game.",
        "Each column has its own HOME ADVANTAGE, shown in brackets above it.",
    ]


def _header(title: str, rt: model.Ratings) -> list[str]:
    cols = "".join(f"{NAMES[k]:^13} |" for k in COLS[:-1]) + f"{NAMES[COLS[-1]]:^13}"
    homes = "".join(f"[{rt.home[k]:6.2f}]       " for k in COLS)
    return [
        title,
        f"{'RATING':>38}{'W':>5}{'L':>4}  SCHEDL(RANK) VS top 25 | VS top 50 |" + cols,
        f"{'HOME ADVANTAGE=[' + format(rt.home_rating, '6.2f') + ']':>39}{'':47}" + homes.rstrip(),
    ]


def build(season: int, p: Params, ratings_fn) -> tuple[list[str], dt.date | None]:
    sea = data.load(season)
    rt = ratings_fn(sea, p, None, COLS)
    last = max((g.date for g in rt.games), default=None)
    order = sorted(sea.teams, key=lambda t: -rt.rating[t])
    rank = {k: {t: i + 1 for i, t in enumerate(sorted(sea.teams, key=lambda t: -rt.comp[k][t]))} for k in COLS}
    top25, top50 = set(order[:25]), set(order[:50])
    wl = data.records(rt.games)
    sched = {t: model.schedule_strength(t, rt, p.sigma) for t in sea.teams}
    srank = {t: i + 1 for i, t in enumerate(sorted((t for t in sea.teams if sched[t] is not None),
                                                    key=lambda t: -sched[t]))}
    cname = lambda t: (sea.conf_names or {}).get(sea.conf.get(t, ""), "").upper() or "INDEPENDENT"

    out = _intro(season, len(sea.teams), last, rt, p)
    kind = "Women's College Basketball (Sagarin method)" if league.current.key == "womens" else \
        "College Basketball (Sagarin-method replica)"
    title = (f"{data.label(season)} {kind}    Div I games only    "
             f"through games of {last:%Y %B %d}" if last else "")
    for i, t in enumerate(order, 1):
        if i % 10 == 1:
            out += [""] + ["_" * W if i == 1 else ""] + _header(title, rt)
        w, l = wl.get(t, (0, 0))
        s = sched[t]
        sc = f"{s + CENTER:8.2f}({srank[t]:4d})" if s is not None else " " * 14
        a25, b25 = model.record_vs_top(t, rt, top25 - {t})
        a50, b50 = model.record_vs_top(t, rt, top50 - {t})
        comps = " |".join(f"{rt.comp[k][t] + CENTER:8.2f}{rank[k][t]:5d}" for k in COLS)
        out.append(f"{i:4d}  {sea.names[t][:23]:<24}={rt.rating[t] + CENTER:7.2f}{w:5d}{l:4d}{sc}"
                   f"{a25:5d}{b25:4d}  |{a50:5d}{b50:4d}  |{comps}  {cname(t)}")

    # conference averages, as his part (2) did
    conf = defaultdict(list)
    for t in sea.teams:
        conf[cname(t)].append(rt.rating[t] + CENTER)
    out += ["", "_" * W, "", f"CONFERENCE AVERAGES {data.label(season)} (simple average of the members' RATING)", "",
            f"{'':4}  {'conference':<24} {'average':>8} {'teams':>6}   best team"]
    best = {c: max((t for t in sea.teams if cname(t) == c), key=lambda t: rt.rating[t]) for c in conf}
    for i, (c, v) in enumerate(sorted(conf.items(), key=lambda kv: -sum(kv[1]) / len(kv[1])), 1):
        out.append(f"{i:4d}  {c[:24]:<24} {sum(v) / len(v):8.2f} {len(v):6d}   {sea.names[best[c]]}")
    return out, last


def markdown(lines: list[str], season: int, last: dt.date | None) -> str:
    stamp = f"{last:%Y-%m-%d}" if last else "-"
    if league.current.key == "womens":
        return "\n".join([
            f"# Sagarin-method women's college basketball ratings, {data.label(season)}",
            "",
            "Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid "
            "out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** "
            "[Men's ratings](README.md).",
            "",
            "- [What each rating means and when to use it](docs/RATINGS.md)",
            "- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)",
            "",
            f"Ratings through {stamp}. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` "
            "(Python 3.10+, standard library only).",
            "",
            "```",
            *lines,
            "```",
            "",
        ])
    return "\n".join([
        f"# Sagarin-method college basketball ratings, {data.label(season)}",
        "",
        "An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page "
        "was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it "
        "works and how good it is:",
        "",
        "- [What each rating means and when to use it](docs/RATINGS.md)",
        "- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)",
        "- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)",
        "- [Women's ratings, same method](WOMEN.md)",
        "- [OLRE, Brady West's NCAA tournament rating (expected tournament wins), revived](docs/OLRE.md)",
        "- [Injury adjustment: a team's rating without a player, from the player ratings](docs/INJURY.md)",
        "- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · "
        "[men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)",
        "",
        f"Ratings through {stamp}. Regenerate with `python -m sagarin page --markdown > README.md` "
        "(Python 3.10+, standard library only).",
        "",
        "```",
        *lines,
        "```",
        "",
    ])
