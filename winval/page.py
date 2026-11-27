"""The player table laid out in the style of Sagarin's pages: fixed width, header repeated every ten players."""
from __future__ import annotations

from . import data

W = 112


def _intro(se, f, cut: float, ridge: float) -> list[str]:
    last = max((g[0] for g in se.games.values()), default=None)
    ngames = len({q.game for q in se.possessions})
    return [
        f"WINVAL-STYLE NBA PLAYER RATINGS {data.label(se.season)} - an independent replica",
        "",
        "WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around",
        "2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and",
        "is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md",
        "",
        f"Through games of {last:%Y %B %d %A}, {ngames} games." if last else "",
        "",
        "Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per",
        "48 minutes his team is better with him on the floor than with an average player, after allowing for every",
        "teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points",
        "added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 48, for comparison.",
        "",
        f"Players with {cut:.0f}+ minutes. Ratings are pulled toward average by {ridge:g} possessions' worth of evidence",
        f"(ridge regression), so short-minute players sit near zero. Home court = {f.per48(f.home * 100):+.1f} points per",
        f"48 minutes; pace = {f.pace:.1f} possessions per team per 48.",
    ]


def _header(title: str) -> list[str]:
    return [title,
            f"{'WINVAL':>40} {'MINUTES':>8}  |  {'OFFENSE':^13} |  {'DEFENSE':^13} |  {'RAW +/-':^13} |  TEAM"]


def build(se, f, cut: float, ridge: float) -> list[str]:
    ps = sorted((p for p in f.players if f.minutes[p] >= cut), key=lambda p: -f.net(p))
    rank = lambda key: {p: i + 1 for i, p in enumerate(sorted(ps, key=key))}
    r_off, r_def, r_raw = rank(lambda p: -f.off[p]), rank(lambda p: -f.dfn[p]), rank(lambda p: -f.raw[p])
    last = max((g[0] for g in se.games.values()), default=None)
    title = f"{data.label(se.season)} NBA (WINVAL-style replica)    through games of {last:%Y %B %d}" if last else ""
    out = _intro(se, f, cut, ridge)
    for i, p in enumerate(ps, 1):
        if i % 10 == 1:
            out += [""] + ["_" * W if i == 1 else ""] + _header(title)
        out.append(f"{i:4d}  {se.names.get(p, p)[:25]:<26}={f.per48(f.net(p)):+7.2f} {f.minutes[p]:8.0f}  |"
                   f"{f.per48(f.off[p]):+8.2f} {r_off[p]:4d} |{f.per48(f.dfn[p]):+8.2f} {r_def[p]:4d} |"
                   f"{f.per48(f.raw[p]):+8.2f} {r_raw[p]:4d} |  {se.team_of.get(p, '')}")
    return out


def markdown(lines: list[str], se) -> str:
    last = max((g[0] for g in se.games.values()), default=None)
    return "\n".join([
        f"# WINVAL-style NBA player ratings, {data.label(se.season)}",
        "",
        "Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas "
        "Mavericks. **Not their system and not affiliated with them**; its formula was never published. "
        "[How it works and how well it predicts](docs/WINVAL.md) · [College basketball ratings](README.md)",
        "",
        f"Through {last:%Y-%m-%d}. Regenerate with `python -m winval page --markdown > WINVAL.md`.",
        "",
        "```",
        *lines,
        "```",
        "",
    ])
