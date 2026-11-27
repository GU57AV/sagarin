"""Sagarin's own published final ratings, for comparison. Fetched from sagarin.com or the Wayback Machine,
cached in .cache/sagarin/published_<season>.htm, never committed."""
from __future__ import annotations

import difflib
import os
import re
from dataclasses import dataclass, field

from .data import CACHE, download

LIVE = "http://sagarin.com/sports/cbsend.htm"   # last updated with the 2022-23 final ratings
WAYBACK = "http://web.archive.org/web/{ts}id_/http://sagarin.com/sports/cbsend.htm"
# Snapshots that hold each season's FINAL ratings (checked by hand: the page header names the season).
SNAPSHOTS = {
    2011: "20110501000000",
    2012: "20120501000000",
    2013: "20130501000000",
    2014: "20140501000000",
    2015: "20150501000000",
    2016: "20160501000000",
    2017: "20170501000000",
    2018: "20180506150010",
    2019: "20190506122355",
    2022: "20220524221421",
    2023: None,           # live page
}

ROW = re.compile(r"^\s*(\d+)\s+(.+?)\s*=\s*([\d.]+)\s+(\d+)\s+(\d+)\s+([\d.]+)\(\s*(\d+)\)\s+(\d+)\s+(\d+)\s*\|"
                 r"\s*(\d+)\s+(\d+)\s*\|(.*)$")


@dataclass
class Published:
    season: int
    title: str
    components: list[str]                 # e.g. ["PREDICTOR", "GOLDEN_MEAN", "RECENT"]
    home: dict[str, float]                # "RATING" and each component -> home edge
    rows: dict[str, dict] = field(default_factory=dict)   # Sagarin team name -> values


def fetch(season: int) -> str:
    if season not in SNAPSHOTS:
        raise SystemExit(f"no published Sagarin final known for {season}; have {sorted(SNAPSHOTS)}")
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, f"published_{season}.htm")
    if not os.path.exists(path):
        ts = SNAPSHOTS[season]
        raw = download(LIVE if ts is None else WAYBACK.format(ts=ts), timeout=90)
        with open(path, "wb") as f:
            f.write(raw)
    with open(path, "rb") as f:
        return f.read().decode("latin-1")


def parse(season: int) -> Published:
    text = re.sub(r"<[^>]*>", "", fetch(season)).replace("&amp;", "&")
    lines = text.splitlines()
    title = next((l.strip() for l in lines if "through" in l and "BASKETBALL" in l.upper()), "")
    if str(season - 1) not in title or str(season) not in title:
        raise SystemExit(f"snapshot for {season} holds: {title!r}")
    comps, home = [], {}
    pub = Published(season, title, comps, home)
    for i, l in enumerate(lines):
        if "RATING" in l and "SCHEDL" in l and not comps:
            hdr = l.split("|")[2:]
            comps += [h.strip().split()[0] for h in hdr if h.strip()]
            # 2010-11 puts one home edge on the header line; later pages put one per column on the next line
            src = l.split("RATING")[0] if "HOME ADVANTAGE" in l else lines[i + 1]
            vals = [float(x) for x in re.findall(r"\d+\.\d+", src)]
            home["RATING"] = vals[0]
            for c, v in zip(comps, vals[1:]):
                home[c] = v
        m = ROW.match(l)
        if not m:
            continue
        name = m.group(2).strip()
        if name in pub.rows:
            continue
        rest = [x for x in m.group(12).split("|")]
        cv = {}
        for c, chunk in zip(comps, rest):
            nums = re.findall(r"-?[\d.]+", chunk)
            if nums:
                cv[c] = float(nums[0])
        pub.rows[name] = {"rank": int(m.group(1)), "RATING": float(m.group(3)), "W": int(m.group(4)),
                          "L": int(m.group(5)), "SCHEDL": float(m.group(6)), "SCHEDL_RANK": int(m.group(7)), **cv}
    return pub


# ----------------------------------------------------------------------------- name matching

ALIASES = {   # Sagarin name -> ESPN location name
    "miami-florida": "Miami", "miami-ohio": "Miami (OH)", "saint mary's-cal.": "Saint Mary's",
    "vcu(va. commonwealth)": "VCU", "central florida(ucf)": "UCF", "southern california": "USC",
    "uc irvine": "UC Irvine", "louisiana state": "LSU", "brigham young": "BYU", "texas christian": "TCU",
    "southern methodist": "SMU", "nc state": "NC State", "north carolina state": "NC State",
    "mississippi": "Ole Miss", "texas-el paso": "UTEP", "texas-san antonio": "UTSA",
    "nevada-las vegas": "UNLV", "unlv": "UNLV", "alabama-birmingham": "UAB", "uab": "UAB",
    "wisconsin-milwaukee": "Milwaukee", "milwaukee": "Milwaukee", "wisconsin-green bay": "Green Bay",
    "green bay": "Green Bay", "illinois-chicago": "UIC", "uic": "UIC", "loyola-chicago": "Loyola Chicago",
    "loyola-maryland": "Loyola Maryland", "loyola marymount": "Loyola Marymount",
    "st. john's": "St. John's", "saint joseph's": "Saint Joseph's", "st. joseph's": "Saint Joseph's",
    "saint louis": "Saint Louis", "st. louis": "Saint Louis", "st. bonaventure": "St. Bonaventure",
    "st. francis(pa.)": "Saint Francis", "saint francis(pa.)": "Saint Francis", "st. francis-pa": "Saint Francis",
    "st. francis(n.y.)": "St. Francis Brooklyn", "st. francis-ny": "St. Francis Brooklyn",
    "saint peter's": "Saint Peter's", "st. peter's": "Saint Peter's", "mount st. mary's": "Mount St. Mary's",
    "ark.-pine bluff": "Arkansas-Pine Bluff", "arkansas-pine bluff": "Arkansas-Pine Bluff",
    "arkansas-little rock": "Little Rock", "little rock": "Little Rock", "ualr": "Little Rock",
    "louisiana-lafayette": "Louisiana", "louisiana": "Louisiana", "ul lafayette": "Louisiana",
    "louisiana-monroe": "UL Monroe", "ul monroe": "UL Monroe", "texas-arlington": "UT Arlington",
    "ut arlington": "UT Arlington", "tennessee-martin": "UT Martin", "ut martin": "UT Martin",
    "texas-rio grande valley": "UT Rio Grande Valley", "texas-pan american": "UT Rio Grande Valley",
    "utrgv": "UT Rio Grande Valley", "tenn-chattanooga": "Chattanooga", "chattanooga": "Chattanooga",
    "unc-wilmington": "UNC Wilmington", "nc-wilmington": "UNC Wilmington", "unc wilmington": "UNC Wilmington",
    "unc-greensboro": "UNC Greensboro", "nc-greensboro": "UNC Greensboro", "unc greensboro": "UNC Greensboro",
    "unc-asheville": "UNC Asheville", "nc-asheville": "UNC Asheville", "unc asheville": "UNC Asheville",
    "maryland-baltimore county": "UMBC", "umbc": "UMBC", "maryland-eastern shore": "Maryland Eastern Shore",
    "umass lowell": "UMass Lowell", "massachusetts-lowell": "UMass Lowell", "umkc": "Kansas City",
    "missouri-kansas city": "Kansas City", "kansas city": "Kansas City", "iupui": "IU Indianapolis",
    "iu indy": "IU Indianapolis", "purdue fort wayne": "Purdue Fort Wayne", "ipfw": "Purdue Fort Wayne",
    "fort wayne": "Purdue Fort Wayne", "college of charleston": "Charleston", "charleston": "Charleston",
    "detroit": "Detroit Mercy", "detroit mercy": "Detroit Mercy", "southern miss": "Southern Miss",
    "southern mississippi": "Southern Miss", "hawaii": "Hawai'i", "fla. international": "Florida International",
    "florida international": "Florida International", "fiu": "Florida International",
    "fla. atlantic": "Florida Atlantic", "fla. gulf coast": "Florida Gulf Coast",
    "florida gulf coast": "Florida Gulf Coast", "fgcu": "Florida Gulf Coast", "ole miss": "Ole Miss",
    "cal st. fullerton": "Cal State Fullerton", "cal state fullerton": "Cal State Fullerton",
    "cal st. northridge": "Cal State Northridge", "cal state northridge": "Cal State Northridge",
    "csun": "Cal State Northridge", "cal st. bakersfield": "Cal State Bakersfield",
    "cal state bakersfield": "Cal State Bakersfield", "csu bakersfield": "Cal State Bakersfield",
    "long beach state": "Long Beach State", "cal poly-slo": "Cal Poly", "cal poly": "Cal Poly",
    "sacramento state": "Sacramento State", "cs sacramento": "Sacramento State",
    "seattle": "Seattle U", "seattle u": "Seattle U", "grambling": "Grambling", "grambling state": "Grambling",
    "southeast missouri state": "Southeast Missouri State", "se missouri state": "Southeast Missouri State",
    "southeastern louisiana": "SE Louisiana", "se louisiana": "SE Louisiana",
    "mcneese state": "McNeese", "mcneese": "McNeese", "nicholls state": "Nicholls", "nicholls": "Nicholls",
    "texas a&m-corpus christi": "Texas A&M-Corpus Christi", "texas a&m-cc": "Texas A&M-Corpus Christi",
    "texas a&m-commerce": "East Texas A&M", "texas a&m commerce": "East Texas A&M",
    "east texas a&m": "East Texas A&M", "prairie view a&m": "Prairie View A&M",
    "alabama a&m": "Alabama A&M", "florida a&m": "Florida A&M", "north carolina a&t": "North Carolina A&T",
    "nc a&t": "North Carolina A&T", "north carolina central": "North Carolina Central",
    "nc central": "North Carolina Central", "mississippi valley state": "Mississippi Valley State",
    "miss. valley state": "Mississippi Valley State", "bethune-cookman": "Bethune-Cookman",
    "southern university": "Southern", "southern": "Southern", "southern illinois": "Southern Illinois",
    "siu-edwardsville": "SIU Edwardsville", "siu edwardsville": "SIU Edwardsville",
    "southern utah": "Southern Utah", "utah valley": "Utah Valley", "utah tech": "Utah Tech",
    "dixie state": "Utah Tech", "tarleton state": "Tarleton State", "st. thomas-minn.": "St. Thomas-Minnesota",
    "st. thomas": "St. Thomas-Minnesota", "st. thomas (mn)": "St. Thomas-Minnesota",
    "queens(n.c.)": "Queens University", "queens": "Queens University", "lindenwood": "Lindenwood",
    "southern indiana": "Southern Indiana", "stonehill": "Stonehill", "le moyne": "Le Moyne",
    "texas southern": "Texas Southern", "penn": "Pennsylvania", "pennsylvania": "Pennsylvania",
    "connecticut": "UConn", "uconn": "UConn", "massachusetts": "UMass", "umass": "UMass",
    "xavier-ohio": "Xavier", "albany-ny": "UAlbany", "albany": "UAlbany", "ualbany": "UAlbany",
    "binghamton": "Binghamton", "stony brook": "Stony Brook", "liu brooklyn": "Long Island University",
    "long island u.": "Long Island University", "liu": "Long Island University",
    "long island university": "Long Island University", "cent. connecticut state": "Central Connecticut",
    "central connecticut state": "Central Connecticut", "central connecticut": "Central Connecticut",
    "southern cal": "USC", "usc upstate": "South Carolina Upstate", "sc upstate": "South Carolina Upstate",
    "usc-upstate": "South Carolina Upstate", "south carolina upstate": "South Carolina Upstate",
    "s.c. state": "South Carolina State", "south carolina state": "South Carolina State",
    "gardner-webb": "Gardner-Webb", "william & mary": "William & Mary", "virginia military": "VMI",
    "vmi": "VMI", "the citadel": "The Citadel", "citadel": "The Citadel", "etsu": "East Tennessee State",
    "east tennessee state": "East Tennessee State", "tennessee state": "Tennessee State",
    "middle tennessee": "Middle Tennessee", "middle tennessee state": "Middle Tennessee",
    "western kentucky": "Western Kentucky", "north florida": "North Florida", "njit": "NJIT",
    "new jersey tech": "NJIT", "fairleigh dickinson": "Fairleigh Dickinson", "fdu": "Fairleigh Dickinson",
    "omaha": "Omaha", "nebraska-omaha": "Omaha", "neb.-omaha": "Omaha", "houston christian": "Houston Christian",
    "houston baptist": "Houston Christian", "incarnate word": "Incarnate Word", "abilene christian": "Abilene Christian",
    "grand canyon": "Grand Canyon", "california baptist": "California Baptist", "cal baptist": "California Baptist",
    "north alabama": "North Alabama", "bellarmine": "Bellarmine", "merrimack": "Merrimack",
    "central arkansas": "Central Arkansas", "app state": "App State", "appalachian state": "App State",
    "georgia southern": "Georgia Southern", "army west point": "Army", "army": "Army", "navy": "Navy",
    "pittsburgh": "Pittsburgh", "pitt": "Pittsburgh", "boston university": "Boston University",
    "boston u.": "Boston University", "boston college": "Boston College", "miami(ohio)": "Miami (OH)",
    "miami-oh": "Miami (OH)", "ohio u.": "Ohio", "ohio": "Ohio", "kent state": "Kent State",
    "sam houston state": "Sam Houston", "sam houston": "Sam Houston", "stephen f. austin": "Stephen F. Austin",
    "sfa": "Stephen F. Austin", "lamar": "Lamar", "texas a&m": "Texas A&M", "a&m-corpus christi": "Texas A&M-Corpus Christi",
    "winston-salem state": "Winston-Salem", "savannah state": "Savannah State", "centenary": "Centenary",
    "cal st. sacramento": "Sacramento State", "csu-sacramento": "Sacramento State",
    "uc-irvine": "UC Irvine", "uc-davis": "UC Davis", "uc davis": "UC Davis", "uc-riverside": "UC Riverside",
    "uc riverside": "UC Riverside", "uc-santa barbara": "UC Santa Barbara", "uc santa barbara": "UC Santa Barbara",
    "ucsb": "UC Santa Barbara", "uc-san diego": "UC San Diego", "uc san diego": "UC San Diego",
    "ucla": "UCLA", "ucf": "UCF", "utsa": "UTSA", "utep": "UTEP", "smu": "SMU", "tcu": "TCU", "lsu": "LSU",
    "byu": "BYU", "vcu": "VCU", "unc": "North Carolina", "md.-eastern shore": "Maryland Eastern Shore",
    "chicago state": "Chicago State", "presbyterian": "Presbyterian", "presbyterian college": "Presbyterian",
    "western illinois": "Western Illinois", "n.j.i.t.": "NJIT", "hartford": "Hartford", "wagner": "Wagner",
    "st. mary's": "Saint Mary's", "saint mary's": "Saint Mary's", "san jose state": "San José State",
    "san jose st.": "San José State", "southeastern la.": "SE Louisiana", "american u.": "American",
    "american university": "American", "american": "American", "loyola(chicago)": "Loyola Chicago",
    "loyola(md.)": "Loyola Maryland", "loyola(maryland)": "Loyola Maryland", "tex. a&m-cc": "Texas A&M-Corpus Christi",
    "gw": "George Washington", "george washington": "George Washington", "mt. st. mary's": "Mount St. Mary's",
    "s. utah": "Southern Utah", "nebraska omaha": "Omaha", "purdue-fort wayne": "Purdue Fort Wayne",
    "ipfw(fort wayne)": "Purdue Fort Wayne", "pfw": "Purdue Fort Wayne", "iupui(iu indy)": "IU Indianapolis",
    "mississippi state": "Mississippi State", "missouri state": "Missouri State",
    "central florida": "UCF", "texas-san antonio(utsa)": "UTSA", "se missouri state(semo)": "Southeast Missouri State",
    "mvsu(miss. valley st.)": "Mississippi Valley State", "sc state": "South Carolina State",
    "md.-eastern shore(umes)": "Maryland-Eastern Shore", "centenary": "Centenary Louisiana",
    "fort wayne(ipfw)": "Purdue Fort Wayne", "fort wayne(pfw)": "Purdue Fort Wayne",
    "ark.-little rock(ualr)": "Little Rock", "iona college": "Iona", "ulm": "UL Monroe",
    "tarleton state": "Tarleton", "east tennessee state(ets": "East Tennessee State",
    "east tennessee state(etsu)": "East Tennessee State",
}


def norm(s: str) -> str:
    s = s.lower().replace("&amp;", "&").replace("é", "e")
    s = re.sub(r"\buniv\.?\b|\buniversity\b", "", s)
    s = re.sub(r"\bst\.?(?=\s|$)", "state", s)
    s = re.sub(r"[^a-z0-9&]+", " ", s)
    return " ".join(s.split())


def match(pub_names, espn_names: dict[str, str]):
    """Map Sagarin names to ESPN team ids. Returns (mapping, unmatched, fuzzy list for review)."""
    by_name = {n.lower(): t for t, n in espn_names.items()}
    by_norm = {norm(n): t for t, n in espn_names.items()}
    out, fuzzy, taken = {}, [], set()
    rest = []
    for p in pub_names:
        k = p.lower().strip()
        t = None
        if k in ALIASES and ALIASES[k].lower() in by_name:
            t = by_name[ALIASES[k].lower()]
        elif k in by_name:
            t = by_name[k]
        elif norm(p) in by_norm:
            t = by_norm[norm(p)]
        else:
            # Sagarin often appends a state in parentheses or after a dash: "Miami-Florida", "Xavier-Ohio"
            base = re.split(r"[(\-]", p)[0].strip()
            if base.lower() in by_name and by_name[base.lower()] not in taken:
                t = by_name[base.lower()]
        if t and t not in taken:
            out[p] = t
            taken.add(t)
        else:
            rest.append(p)
    unmatched = []
    free = {norm(espn_names[t]): t for t in espn_names if t not in taken}
    for p in rest:
        c = difflib.get_close_matches(norm(p), list(free), n=1, cutoff=0.75)
        if c:
            t = free.pop(c[0])
            out[p] = t
            fuzzy.append((p, espn_names[t]))
        else:
            unmatched.append(p)
    return out, unmatched, fuzzy


# ----------------------------------------------------------------------------- statistics

def ranks(xs: list[float]) -> list[float]:
    order = sorted(range(len(xs)), key=lambda i: xs[i])
    r = [0.0] * len(xs)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and xs[order[j + 1]] == xs[order[i]]:
            j += 1
        for k in range(i, j + 1):
            r[order[k]] = (i + j) / 2 + 1
        i = j + 1
    return r


def pearson(a: list[float], b: list[float]) -> float:
    n = len(a)
    ma, mb = sum(a) / n, sum(b) / n
    sab = sum((x - ma) * (y - mb) for x, y in zip(a, b))
    saa = sum((x - ma) ** 2 for x in a)
    sbb = sum((y - mb) ** 2 for y in b)
    return sab / (saa * sbb) ** 0.5


def spearman(a, b) -> float:
    return pearson(ranks(a), ranks(b))


def lstsq(X: list[list[float]], y: list[float]) -> list[float]:
    """Ordinary least squares via the normal equations (small k)."""
    k = len(X[0])
    A = [[sum(r[i] * r[j] for r in X) for j in range(k)] for i in range(k)]
    b = [sum(r[i] * v for r, v in zip(X, y)) for i in range(k)]
    for i in range(k):                       # Gauss-Jordan
        piv = max(range(i, k), key=lambda r: abs(A[r][i]))
        A[i], A[piv], b[i], b[piv] = A[piv], A[i], b[piv], b[i]
        for r in range(k):
            if r != i and A[i][i]:
                f = A[r][i] / A[i][i]
                A[r] = [x - f * z for x, z in zip(A[r], A[i])]
                b[r] -= f * b[i]
    return [b[i] / A[i][i] for i in range(k)]
