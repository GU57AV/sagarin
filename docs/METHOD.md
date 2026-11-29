# Sagarin-method ratings: how they work

The pages at the top of the repository (README, WOMEN, WINVAL, WINVAL_MEN, WINVAL_WOMEN) are regenerated automatically
twice a day by a GitHub Action ([.github/workflows/update.yml](../.github/workflows/update.yml)), at 14:37 and 19:13 UTC, after
the day's college and NBA data have been posted. A commit is made only when something changed.

This is the technical reference: the method, data, sources, how close it gets to Sagarin's published ratings, and
backtests. For a plain-language guide to each rating and when to use it, see [RATINGS.md](RATINGS.md). For how the
ratings do against Kalshi, Polymarket and the sportsbooks, see [MARKETS.md](MARKETS.md). The women's version (same method,
its own settings, no Sagarin original to compare with) is described in [WOMEN.md](WOMEN.md).

A rebuild of Jeff Sagarin's men's college basketball ratings, which ran in USA Today from 1985 to 2023,
were used by the NCAA tournament selection committee, and were last updated with the 2022-23 final. It uses ESPN results
and only the Python standard library. Run it from the repository root:

    python -m sagarin page     [--season 2026-27] [--markdown]      the full table in Sagarin's layout (the README)
    python -m sagarin markets  [--seasons 2026:2027] [--fetch]      score against Kalshi, Polymarket and the line
    python -m sagarin ratings  [--season 2026-27] [--top 50] [--asof 2027-01-15] [--blend modern|classic|season]
    python -m sagarin predict  Duke "North Carolina" [--neutral]
    python -m sagarin backtest [--seasons 2022:2026] [--lines]     walk-forward, day by day
    python -m sagarin compare  [--season 2023] [--show 25]           vs Sagarin's published final
    python -m sagarin lines    [--season 2026-27]                    download ESPN lines (about 5 min a season)

Seasons are named by the year they end, as ESPN and KenPom do (`2027` = 2026-27); `2026-27` also works.
Ratings are printed on Sagarin's scale: the D-I average is 72, and expected margin = home rating − away rating + home edge.

| file | what |
|---|---|
| [data.py](../sagarin/data.py) | ESPN results via sportsdataverse, D-I filter, cache |
| [model.py](../sagarin/model.py) | the rating engines, schedule strength, blend weights |
| [published.py](../sagarin/published.py) | Sagarin's published pages: fetch, parse, name matching, statistics |
| [lines.py](../sagarin/lines.py) | ESPN consensus spreads (optional) |
| [page.py](../sagarin/page.py) | the README table, laid out like Sagarin's old page |
| [markets.py](../sagarin/markets.py), [vsmarket.py](../sagarin/vsmarket.py) | Kalshi and Polymarket prices, and the comparison in [MARKETS.md](MARKETS.md) |
| [\_\_main\_\_.py](../sagarin/__main__.py) | CLI |

## How close it gets to Sagarin

`python -m sagarin compare --season <year>` rates each season's final games and compares the result with his published final.
Every published team was matched (345–363 a season). Each season uses that season's own blend weights.
RMSE is in rating points, after aligning the two scales' averages.

| season | his columns | RATING Spearman | RATING RMSE | top-25 overlap | PREDICTOR | 2nd column | 3rd column | SCHEDL Spearman |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| 2010-11 | ELO_CHESS, PREDICTOR | 0.998 | 0.56 | 21/25 | 0.999 | ELO_CHESS 0.996 |  | 0.998 |
| 2011-12 | ELO_CHESS, PREDICTOR | 0.999 | 0.55 | 23/25 | 0.999 | ELO_CHESS 0.994 |  | 0.999 |
| 2012-13 | ELO_SCORE, PREDICTOR | 0.998 | 1.34 | 23/25 | 0.999 | ELO_SCORE 0.996 |  | 0.997 |
| 2013-14 | GOLDEN_MEAN, PREDICTOR, PURE_ELO | 0.998 | 0.64 | 25/25 | 0.998 | GOLDEN_MEAN 0.995 | PURE_ELO 0.988 | 0.997 |
| 2014-15 | GOLDEN_MEAN, PREDICTOR, ELO_SCORE | 0.997 | 0.86 | 25/25 | 0.998 | GOLDEN_MEAN 0.996 | ELO_SCORE 0.988 | 0.998 |
| 2015-16 | PREDICTOR, GOLDEN_MEAN, RECENT | 0.997 | 0.81 | 24/25 | 0.998 | GOLDEN_MEAN 0.995 | RECENT 0.981 | 0.996 |
| 2016-17 | PREDICTOR, GOLDEN_MEAN, RECENT | 0.998 | 0.69 | 24/25 | 0.998 | GOLDEN_MEAN 0.995 | RECENT 0.986 | 0.997 |
| 2017-18 | PREDICTOR, GOLDEN_MEAN, RECENT | 0.994 | 1.05 | 21/25 | 0.994 | GOLDEN_MEAN 0.990 | RECENT 0.859 | 0.991 |
| 2018-19 | PREDICTOR, GOLDEN_MEAN, RECENT | 0.994 | 1.07 | 21/25 | 0.994 | GOLDEN_MEAN 0.989 | RECENT 0.932 | 0.995 |
| 2021-22 | PREDICTOR, GOLDEN_MEAN, RECENT | 0.994 | 1.08 | 23/25 | 0.993 | GOLDEN_MEAN 0.990 | RECENT 0.954 | 0.993 |
| 2022-23 | PREDICTOR, GOLDEN_MEAN, RECENT | 0.987 | 1.31 | 23/25 | 0.991 | GOLDEN_MEAN 0.986 | RECENT 0.981 | 0.979 |

**In short:**
- **RATING:** rank correlation is 0.987–0.999 in every season, and a typical team is within about 0.6–1.3 points of his number.
- **Through 2016-17 it is close to exact:** PREDICTOR r ≈ 0.999.
- **From 2017-18 on, PREDICTOR slips to 0.991–0.994.** Pulling each team permanently toward last season's rating, worth 2–4
  games, lifts that to about 0.997 (2022-23: 0.993 → 0.997). Shrinking toward the average instead makes it worse. So
  he probably kept some preseason information all season in those years, even though the 2016-17 and 2017-18 pages
  say "Starting ratings have no bearing at all". This replication does not do that.
- **Home edges** agree to within about 0.3 points (his 2.4–3.8).

## Backtest (walk-forward, day by day)

Each game is predicted from ratings built only on D-I games played on earlier days, plus the fading preseason prior.
`--blend modern`, σ = 11.4. The settings were tuned on 2014-15..2018-19. 2021-22..2025-26 is the true out-of-sample test:
nothing was fitted to it. 2019-20 (no tournament) and 2020-21 (COVID season) are left out.

| | games | margin RMSE | MAE | log loss | Brier | accuracy |
|---|---:|---:|---:|---:|---:|---:|
| **2021-22..2025-26, all games** | 28,448 | **11.53** | 9.10 | **0.537** | 0.182 | **71.7%** |
| same, from Jan 1 | 17,661 | 11.11 | 8.80 | 0.567 | 0.193 | 70.0% |
| tuning seasons 2014-15..2018-19 | 27,632 | 11.20 | 8.81 | 0.523 | 0.176 | 73.2% |
| 2026-27 to date (through Nov 26) | 1,115 | 13.30 | 10.57 | 0.474 | 0.160 | 75.5% |

By column, out of sample (all games):

| | margin RMSE | log loss | accuracy |
|---|---:|---:|---:|
| RATING (blend) | 11.53 | 0.5368 | 71.7% |
| PREDICTOR | 11.53 | 0.5370 | 71.6% |
| GOLDEN_MEAN (our guess) | 11.54 | 0.5371 | 71.7% |
| RECENT (our guess) | 11.56 | 0.5380 | 71.5% |
| ELO_CHESS (wins only) | 11.89 | 0.5500 | 71.0% |

By season (RATING): 2021-22 RMSE 11.30, 2022-23 11.40, 2023-24 11.55, 2024-25 11.61, 2025-26 11.77.

**Takeaways:**
- **ELO_CHESS** is clearly worse at prediction, as Sagarin always said.
- **The score-based columns** are nearly the same as each other; the blend helps only a little.
- **November and December** are the hard part. The 2026-27 numbers show higher RMSE but a better log loss and
  accuracy, because early-season games include many big mismatches.

### Against the betting line (`backtest --lines`)

ESPN lines exist for 99.8% of out-of-sample games: 28,413 of 28,448. Expected margin from the line = −spread.

| 2021-22..2025-26 | games | margin RMSE | log loss | accuracy |
|---|---:|---:|---:|---:|
| Sagarin replica (RATING) | 28,413 | 11.53 | 0.537 | 71.7% |
| ESPN consensus/median line | 28,413 | **11.24** | **0.527** | **72.6%** |
| replica, from Jan 1 | 17,642 | 11.11 | 0.567 | 69.9% |
| line, from Jan 1 | 17,642 | **10.92** | **0.559** | **70.7%** |
| replica, 2026-27 to date | 1,113 | 13.31 | 0.473 | 75.6% |
| line, 2026-27 to date | 1,113 | **11.95** | **0.429** | 75.3% |

The line RMSE ranges 11.17–11.30 across seasons, against 11.30–11.77 for the replica. **The gap has widened every
season since 2021-22**, from 0.04 to 0.50 points. That fits the transfer-portal era, when last season's rating says
less about this one.

**Against the spread** (pick the side the model favours versus the line; −110 needs 52.4% to break even):

| model off the line by | 2021-22..2025-26 | from Jan 1 | 2026-27 to date |
|---|---:|---:|---:|
| ≥ 0.5 points | 11,790–11,768 (50.0%) | 6,968–7,085 (49.6%) | 490–531 (48.0%) |
| ≥ 3 points | 3,426–3,361 (50.5%) | 1,206–1,260 (48.9%) | 254–314 (44.7%) |
| ≥ 6 points | 773–630 (55.1%) | 74–61 (54.8%) | 98–126 (43.8%) |

There is no usable edge. The 55% on big disagreements (6+ points) comes almost entirely from November and December,
and in 2026-27 the same bucket goes 44%: early-season disagreements are mostly the model being wrong about rosters. A pure
results-based rating, which is what Sagarin's is, doesn't beat the market. Its value is as a fair, transparent
baseline, or as one input among several.

## Known gaps

- **GOLDEN_MEAN and RECENT are guesses.** He never described them. Ours match his columns at r 0.986–0.996
  (GOLDEN_MEAN) and 0.86–0.986 (RECENT); RECENT is the weakest part.
- **The blend weights vary by season**, and no pattern or reason was found. The default is an average.
- **ELO_SCORE ranks match (r 0.988–0.996), but the scale doesn't:** our spread is about 3 points narrower. The
  fractional-win mapping and scale are guesses.
- **From 2017-18 on, PREDICTOR seems to include last-season information** that he didn't disclose (see above).
- **The preseason prior** strength and fade, and the −12 start for new D-I teams, are our choices, tuned for
  prediction rather than taken from him.
- **Data differences:** ESPN occasionally mislabels a neutral site or misses a game. Sagarin's own game file is
  unknown.
- **There is no published Sagarin to compare with after 2022-23.** He stopped updating, so the current-season
  ratings can't be checked against him.
- **Lines:** a consensus or median line from ESPN, not a timestamped close from one book.

## What Sagarin published about his method

His pages explain the method in a few short paragraphs above the ratings table, and the wording changed over the
years. Quotes are from his archived pages (Sources).

- **Two ideas from the start: results-only vs scores-only.** In 2010-11 the overall RATING was "a synthesis of the
  two diametrical opposites, ELO CHESS and PURE POINTS (PREDICTOR)". In ELO_CHESS "only winning and losing
  matters; the score margin is of no consequence", which makes it "very politically correct" but less
  accurate. In PURE POINTS (also called PREDICTOR, BALLANTINE, RHEINGOLD, WHITE OWL) "the score margin is the only
  thing that matters".
- **2012-13: ELO_SCORE replaced ELO_CHESS.** It "applies ELO principles to the actual SCORES". The 2014-15 page
  is more precise: "the score determines what fraction of a victory was attained but since the maximum fraction is
  ONE(1.00), no matter how big the score is, it prevents running up the score".
- **2013-14 and 2014-15: three columns.** GOLDEN_MEAN appears next to PREDICTOR and PURE_ELO (2013-14) or ELO_SCORE
  (2014-15). GOLDEN_MEAN "utilizes the actual SCORES of the games in a different way". That is all he ever says about it.
- **2015-16 to 2022-23: PREDICTOR, GOLDEN_MEAN and RECENT, all score-based.** RECENT "weights RECENT play more
  heavily than earlier games". RATING is "a synthesis of the three".
- **Home advantage:** "compare the RATINGS ... and allow an ADDITIONAL [home edge] points for the home team". Each
  column has its own fitted home edge, around 3–3.8 points for D-I, and it varies during the season.
- **Schedule strength (SCHEDL):** "what the rating would have to be for a hypothetical team to have a mathematical
  expectation of winning precisely 50% of their games against the schedule played ... [taking] into account the
  rating of the opponent and the location of the game."
- **Preseason:** "For the first few weeks of the season, the starting ratings have weight in the process (BAYESIAN),
  but once the teams are all WELL CONNECTED ... the ratings are then done in an UNBIASED manner" (2010-11).
  The 2016-17 and 2017-18 pages say "Starting ratings have no bearing at all".
- **Only D-I vs D-I games count**, postseason included.
- **Diminishing returns on margins:** Wikipedia says PREDICTOR applies "a law of diminishing returns" to the margin.
  Sagarin's own pages never say so for PREDICTOR. The capping he describes is ELO_SCORE's.

**Where he was vague:**
- the exact Elo formula, its scale and how it is iterated
- GOLDEN_MEAN's algorithm
- RECENT's weighting
- how the columns are blended into RATING
- how strong and how long the preseason prior is

## How this replication works ([model.py](../sagarin/model.py))

All ratings are in points: expected margin = home rating − away rating + home edge (no edge on a neutral floor).

| column | how it is computed here | settled by |
|---|---|---|
| PREDICTOR | least squares on the score margin, with one home edge | matches his column best with **no** margin transform (r 0.995–0.999); `--dr-c` adds a log-type damping if wanted |
| ELO_CHESS | probit Bradley–Terry on wins and losses, P(home win) = Φ((r_h − r_a + H)/10.6), Gaussian prior sd 12 points (maximum a posteriori, fitted by IRLS) | prior sd 12 gives the best match with his ELO_CHESS/PURE_ELO (r 0.988–0.996, RMSE 0.9–1.3 points) |
| ELO_SCORE | the same model, but each game counts as a fractional win Φ(margin/10.6), never above 1 | his 2014-15 definition; r 0.988–0.996, but our scale is about 3 points narrower |
| GOLDEN_MEAN | **guess:** Huber regression on the margin (squared errors up to 20 points, linear beyond) | indistinguishable from plain least squares; r 0.986–0.996 vs his column |
| RECENT | **guess:** PREDICTOR with exponential time weights, 40-day half-life | 35–60 days fit best (r 0.86–0.98, the weakest column) |
| RATING | weighted blend of the columns above | weights from regressing his RATING on his own columns (below) |

**Blend weights.** Regressing Sagarin's final RATING on his published columns recovers it almost exactly, to within
0.01–0.12 points, but the weights move from season to season:

| season | weights | | season | weights |
|---|---|---|---|---|
| 2010-11 | 0.49 ELO_CHESS + 0.50 PREDICTOR | | 2016-17 | 0.62 PRED + 0.38 GM + 0.00 RECENT |
| 2011-12 | 0.20 ELO_CHESS + 0.79 PREDICTOR | | 2017-18 | 0.76 PRED + 0.18 GM + 0.05 RECENT |
| 2012-13 | 0.50 ELO_SCORE + 0.50 PREDICTOR | | 2018-19 | 0.74 PRED + 0.17 GM + 0.08 RECENT |
| 2013-14 | 0.74 PRED + 0.14 GM + 0.11 PURE_ELO | | 2021-22 | 0.72 PRED + 0.24 GM + 0.04 RECENT |
| 2014-15 | 0.39 PRED + 0.30 GM + 0.31 ELO_SCORE | | 2022-23 | 0.25 PRED + 0.25 GM + 0.50 RECENT |
| 2015-16 | 0.49 PRED + 0.32 GM + 0.19 RECENT | | | |

`--blend modern` (the default) uses the 2015-16..2022-23 average, 0.60 PREDICTOR + 0.26 GOLDEN_MEAN + 0.14 RECENT.
`--blend classic` uses 0.5 ELO_CHESS + 0.5 PREDICTOR. `--blend season` uses that season's weights (as `compare` does).

**Preseason prior (the guessed part).** Each team starts at 0.8 × last season's RATING; a team new to D-I starts at
−12. The prior counts as 12 pseudo-games at first and fades linearly to zero by the team's 25th game. These settings were
tuned on 2014-15..2018-19 walk-forward margin RMSE. Without a prior, November–December predictions are much worse
(RMSE 15.8 vs 11.7). `compare` rates each final season with no prior, as Sagarin describes.

**Win probability** = Φ(expected margin / 11.4). The 11.4 minimises log loss on 2014-15..2018-19.

**Schedule strength** is solved exactly as he defines it, by bisection on Σ Φ((x − opponent + H·location)/σ) = games/2.
The table also shows each team's record against the current top 25 and top 50, as his does.

## Data

- **Results:** ESPN, through the [sportsdataverse](https://github.com/sportsdataverse/sportsdataverse-data/releases/tag/espn_mens_college_basketball_schedules)
  `mbb_schedule_<season>.csv` exports: one file per season from 2002 on, with the current season refreshed daily. Each
  file has scores, home/away, a neutral-site flag, dates and postseason flags. Only the needed columns are cached in
  `.cache/sagarin/games_<season>.csv`. Cached copies of past seasons are kept for a year; the current season is
  re-downloaded after 6 hours.
- **Division I filter:** ESPN tags D-I teams with a conference id, but uses the conference they are in today, so a
  school that moved up later looks D-I in old seasons too. Teams with fewer than 8 games against other D-I
  candidates are dropped. This reproduces Sagarin's team counts exactly: 345 in 2010-11, 353 in 2018-19, 363 in
  2022-23.
- **Lines:** ESPN's core odds API (`sports.core.api.espn.com/.../events/<id>/competitions/<id>/odds`) lists the
  books' spreads per game for 2023-24 on. For older games we fall back to the game summary's `pickcenter` block.
  We take the consensus line if there is one, otherwise the median of the pre-game books, skipping live-odds feeds.
  It takes one request per game: `python -m sagarin lines` fetches a season in about 5 minutes with 12 threads and caches it in
  `.cache/sagarin/lines_<season>.csv`. Coverage is 99.8–99.9% of D-I games for 2021-22 through 2026-27. Treat it as a
  near-closing market line, not a timestamped close from one book.
- **Sagarin's published ratings:** [sagarin.com/sports/cbsend.htm](http://sagarin.com/sports/cbsend.htm) still
  shows the 2022-23 final (his last; "my ratings are no longer updated on the USA Today website"). Earlier
  finals come from the Wayback Machine (snapshot dates in [published.py](../sagarin/published.py)). The pages are cached in
  `.cache/sagarin/published_<season>.htm` and never committed.

## Sources

- Sagarin's current page, with the 2022-23 final and the PREDICTOR / GOLDEN_MEAN / RECENT text:
  [sagarin.com/sports/cbsend.htm](http://sagarin.com/sports/cbsend.htm)
- 2010-11 final: ELO_CHESS + PREDICTOR, and the Bayesian preseason paragraph:
  [Wayback 2011-05](http://web.archive.org/web/20110501000000/http://sagarin.com/sports/cbsend.htm)
- 2012-13 final, ELO_SCORE: [Wayback 2013-05](http://web.archive.org/web/20130501000000/http://sagarin.com/sports/cbsend.htm)
- 2014-15 final, with ELO_SCORE as a "fraction of a victory":
  [Wayback 2015-05](http://web.archive.org/web/20150501000000/http://sagarin.com/sports/cbsend.htm)
- 2018-19 final: [Wayback 2019-05](http://web.archive.org/web/20190506122355/http://sagarin.com/sports/cbsend.htm)
- [Jeff Sagarin on Wikipedia](https://en.wikipedia.org/wiki/Jeff_Sagarin): USA Today 1985–2023, and the
  "diminishing returns" claim
- [Brady West's March Madness page](https://public.websites.umich.edu/~bwest/march.html), which notes that Sagarin
  stopped computing his ratings in 2024; his OLRE tournament rating, which used Sagarin's schedule strength, is
  rebuilt in [OLRE.md](OLRE.md)
- [sportsdataverse ESPN men's college basketball schedules](https://github.com/sportsdataverse/sportsdataverse-data/releases/tag/espn_mens_college_basketball_schedules)
