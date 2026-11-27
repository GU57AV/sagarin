"""The player table laid out in the style of Sagarin's pages: fixed width, header repeated every ten players."""
from __future__ import annotations

from . import data

W = 120
LEAGUE = {
    "nba": ("NBA", "NBA", "WINVAL.md"),
    "mens": ("MEN'S COLLEGE BASKETBALL", "Men's D-I", "WINVAL_MEN.md"),
    "womens": ("WOMEN'S COLLEGE BASKETBALL", "Women's D-I", "WINVAL_WOMEN.md"),
}


def _last(se):
    return max((g[0] for g in se.games.values()), default=None)


def _intro(se, f, cut: float, ridge: float) -> list[str]:
    big, _, _ = LEAGUE[se.league]
    last = _last(se)
    ngames = len({q.game for q in se.possessions})
    u = se.game_minutes
    lines = [
        f"WINVAL-STYLE {big} PLAYER RATINGS {data.label(se.season)} - an independent replica",
        "",
        "WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around",
        "2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and",
        "is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md",
    ]
    if se.league != "nba":
        lines += ["WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play)."]
    lines += [
        "",
        f"Through games of {last:%Y %B %d %A}, {ngames} games" + (" between Division I teams." if se.league != "nba"
                                                                    else ".") if last else "",
        "",
        "Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per",
        f"{u} minutes his team is better with him on the floor than with an average player, after allowing for every",
        "teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points",
        f"added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per {u}, for comparison.",
        "",
        f"Players with {cut:.0f}+ minutes" + (" (estimated from possessions)" if se.league != "nba" else "")
        + f". Ratings are pulled toward average by {ridge:g} possessions' worth of",
        f"evidence (ridge regression), so short-minute players sit near zero. Home court = {f.per48(f.home * 100):+.1f} points",
        f"per {u} minutes; pace = {f.pace:.1f} possessions per team per game.",
    ]
    return lines


def _header(title: str, u: int) -> list[str]:
    return [title,
            f"{'WINVAL/' + str(u):>40} {'MINUTES':>8}  |  {'OFFENSE':^13} |  {'DEFENSE':^13} |  {'RAW +/-':^13} |  TEAM"]


def build(se, f, cut: float, ridge: float) -> list[str]:
    ps = sorted((p for p in f.players if f.minutes[p] >= cut), key=lambda p: -f.net(p))
    rank = lambda key: {p: i + 1 for i, p in enumerate(sorted(ps, key=key))}
    r_off, r_def, r_raw = rank(lambda p: -f.off[p]), rank(lambda p: -f.dfn[p]), rank(lambda p: -f.raw[p])
    last = _last(se)
    _, small, _ = LEAGUE[se.league]
    title = f"{data.label(se.season)} {small} (WINVAL-style replica)    through games of {last:%Y %B %d}" if last else ""
    out = _intro(se, f, cut, ridge)
    for i, p in enumerate(ps, 1):
        if i % 10 == 1:
            out += [""] + ["_" * W if i == 1 else ""] + _header(title, se.game_minutes)
        out.append(f"{i:4d}  {se.names.get(p, p)[:25]:<26}={f.per48(f.net(p)):+7.2f} {f.minutes[p]:8.0f}  |"
                   f"{f.per48(f.off[p]):+8.2f} {r_off[p]:4d} |{f.per48(f.dfn[p]):+8.2f} {r_def[p]:4d} |"
                   f"{f.per48(f.raw[p]):+8.2f} {r_raw[p]:4d} |  {se.team_of.get(p, '')}")
    return out


def markdown(lines: list[str], se) -> str:
    last = _last(se)
    _, small, fname = LEAGUE[se.league]
    lg = "" if se.league == "nba" else f" --league {se.league}"
    head = "NBA" if se.league == "nba" else small.replace("D-I", "college basketball").lower()
    others = " · ".join(f"[{LEAGUE[k][1]}]({LEAGUE[k][2]})" for k in LEAGUE if k != se.league)
    return "\n".join([
        f"# WINVAL-style {head} player ratings, {data.label(se.season)}",
        "",
        "Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas "
        "Mavericks. **Not their system and not affiliated with them**; its formula was never published"
        + ("" if se.league == "nba" else ", and it only ever rated NBA players") + ". "
        f"[How it works and how well it predicts](docs/WINVAL.md) · Other tables: {others} · "
        "[College team ratings](README.md)",
        "",
        f"Through {last:%Y-%m-%d}. Regenerate with `python -m winval page{lg} --markdown > {fname}`.",
        "",
        "```",
        *lines,
        "```",
        "",
    ])
