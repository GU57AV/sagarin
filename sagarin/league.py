"""Men's or women's college basketball: the data sources and cache names that differ between the two.

Sagarin only ever published men's ratings; the women's version applies the same method to the women's game.
"""
from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class League:
    key: str            # "mens" / "womens"
    label: str          # "men's" / "women's"
    espn: str           # ESPN API path segment
    sdv: str            # sportsdataverse release name part
    sdv_file: str       # sportsdataverse file prefix
    kalshi: str         # Kalshi game series
    polymarket: int     # Polymarket series id
    prefix: str         # cache file prefix ("" keeps the men's cache names unchanged)
    page: str           # file the `page --markdown` output is meant for


LEAGUES = {
    "mens": League("mens", "men's", "mens-college-basketball", "mens_college_basketball", "mbb",
                   "KXNCAAMBGAME", 10470, "", "README.md"),
    "womens": League("womens", "women's", "womens-college-basketball", "womens_college_basketball", "wbb",
                     "KXNCAAWBGAME", 10471, "w", "WOMEN.md"),
}

current = LEAGUES["mens"]


def use(key: str) -> League:
    global current
    current = LEAGUES[key]
    return current


def cache_name(name: str) -> str:
    """Cache file name for the current league: games_2027.csv (men) or wgames_2027.csv (women)."""
    return current.prefix + name
