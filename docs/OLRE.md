# OLRE: Brady West's NCAA tournament rating

OLRE (**o**rdinal **l**ogistic **r**egression and **e**xpectation) rates only the 64 teams in the NCAA tournament,
and its number means something concrete: **how many tournament games the team is expected to win**. Brady West
(University of Michigan) published it in the *Journal of Quantitative Analysis in Sports* in 2006, followed up
with 2007 results in 2008, and computed it every March on [his page](https://public.websites.umich.edu/~bwest/march.html)
until 2023. One of its inputs is Sagarin's strength of schedule, and that disappeared when Sagarin stopped
publishing. This repo's replica now supplies that input, so OLRE can be computed again, for the men and for the women.

    python -m sagarin olre                      # the latest tournament in the data, fitted on every earlier one
    python -m sagarin olre --season 2025        # a particular tournament (2025 = 2024-25)
    python -m sagarin olre --backtest           # every tournament, each predicted from the earlier ones only
    python -m sagarin olre --league womens      # women's tournament

In March, run it after the First Four. As soon as the round-of-64 games are on ESPN's schedule, it rates the
field from the games played so far.

## How it works ([sagarin/olre.py](../sagarin/olre.py))

Taken from the two papers (West 2006, 2008):

1. **Four numbers per team**, from Division I games before the tournament (conference tournaments included; a
   First Four win counts as a regular-season game, and First Four losers are left out):
   - **WINPCT:** winning percentage.
   - **DIFF:** total point differential, points for minus points against over the whole season.
   - **SAGSOS:** Sagarin's strength of schedule. Here it's the replica's SCHEDL, as of the day before the round of 64.
   - **TOP30WIN:** wins against teams in Sagarin's top 30. Here that's the replica's top 30 by RATING.
2. **An ordinal logistic regression** of tournament wins (0 to 6) on those four, fitted on every earlier
   tournament's 64 teams: P(WINS ≤ j) = logistic(α_j + β·x). This is the proportional-odds model West fitted with
   SAS PROC LOGISTIC. Here it's fitted by maximum likelihood with Newton's method, standard library only.
3. **The bracket's totals:** every year exactly 32 teams win 0 games, 16 win 1, 8 win 2, then 4, 2, 1 and 1. The
   model's 64 × 7 table of probabilities doesn't add up to that, so it is adjusted. West treated the table as
   observed data and found the maximum-likelihood table with those column totals and rows summing to one (Joseph
   Lang's `mph.fit` program in R). The same estimate is computed here directly: its solution has the form
   p / (a_i + b_j).
4. **The rating** is each team's expected number of wins from the adjusted table.

The papers compared OLRE with a simulation: the actual bracket played a million times, with each game decided by
a Bradley–Terry model whose team strengths are the teams' Sagarin ranks (64 for the best team, 1 for the worst).
Here that is computed exactly over the bracket instead of by simulation. A fourth column goes beyond the papers:
this repo's own RATING played through the bracket, with each game's win probability from the rating difference
(Φ(margin/σ), neutral floor).

## How well it predicts

Each tournament was predicted using only the tournaments before it. The score is West's: the sum of squared
errors between expected and actual wins over the 64 teams (lower is better). The papers reported 63.9 (2006) and
60.6 (2007) for OLRE, and 70.0 and 50.4 for the Bradley–Terry simulation.

**Men**, 2013-14 to 2025-26, 12 tournaments (2010-11 to 2012-13 used only for fitting):

| season | OLRE | OLRE unadjusted | OLRE raked | Bradley–Terry ranks | RATING |
|---|---:|---:|---:|---:|---:|
| 2013-14 | 78.6 | 78.7 | 78.6 | 80.5 | 82.9 |
| 2014-15 | 60.3 | 59.9 | 60.3 | 61.5 | 54.2 |
| 2015-16 | 80.1 | 80.2 | 80.1 | 74.0 | 77.3 |
| 2016-17 | 64.9 | 67.3 | 64.4 | 61.0 | 55.1 |
| 2017-18 | 79.9 | 79.9 | 79.9 | 85.9 | 83.5 |
| 2018-19 | 48.7 | 47.5 | 48.5 | 57.6 | 44.9 |
| 2020-21 | 79.4 | 79.8 | 79.3 | 81.0 | 75.4 |
| 2021-22 | 91.6 | 91.4 | 91.6 | 91.0 | 96.2 |
| 2022-23 | 91.2 | 91.1 | 91.2 | 89.0 | 91.0 |
| 2023-24 | 68.3 | 68.2 | 68.2 | 72.2 | 68.3 |
| 2024-25 | 43.0 | 43.7 | 37.4 | 50.7 | 33.2 |
| 2025-26 | 51.8 | 57.0 | 46.2 | 54.9 | 43.1 |
| **mean** | 69.8 | 70.4 | 68.8 | 71.6 | **67.1** |
| correlation with wins | 0.627 | 0.628 | 0.631 | 0.621 | **0.641** |

**Women**, 2016-17 to 2025-26, 9 tournaments (2013-14 to 2015-16 used only for fitting):

| season | OLRE | OLRE unadjusted | OLRE raked | Bradley–Terry ranks | RATING |
|---|---:|---:|---:|---:|---:|
| 2016-17 | 31.3 | 37.5 | 36.5 | 48.0 | 32.3 |
| 2017-18 | 38.6 | 43.0 | 41.2 | 54.4 | 42.0 |
| 2018-19 | 28.0 | 28.3 | 27.8 | 51.5 | 23.8 |
| 2020-21 | 38.7 | 39.6 | 38.4 | 53.3 | 35.7 |
| 2021-22 | 46.9 | 50.4 | 47.1 | 57.3 | 41.0 |
| 2022-23 | 61.2 | 68.0 | 62.7 | 62.6 | 57.5 |
| 2023-24 | 33.0 | 34.3 | 24.3 | 45.0 | 21.4 |
| 2024-25 | 38.1 | 37.0 | 21.1 | 42.1 | 16.9 |
| 2025-26 | 48.3 | 38.3 | 21.7 | 47.7 | 24.2 |
| **mean** | 40.5 | 41.8 | 35.7 | 51.3 | **32.8** |
| correlation with wins | 0.811 | 0.829 | 0.831 | 0.788 | **0.846** |

The women's errors are smaller because their tournament is more predictable: favorites win more often.

**What this shows:**
- **West's main result holds:** OLRE beats the Bradley–Terry simulation on ranks, by a little for the men (69.8 vs
  71.6) and by a lot for the women (40.5 vs 51.3). Ranks throw away how far apart teams are, and in the women's
  game the gaps are big.
- **The adjustment helps a little:** 69.8 vs 70.4 for the men, 40.5 vs 41.8 for the women. West found a bigger gain
  (about 5 points a year).
- **But the maximum-likelihood adjustment does strange things to the favorites.** Because the adjusted
  probabilities have the form p / (a_i + b_j), a cell blows up when a_i + b_j gets close to zero. In the 2025-26
  women's tournament the model gave UCLA an 82% chance of winning the title and a 0.01% chance of losing its first
  game. After the adjustment that first-game loss was 62% likely, and UCLA ranked 11th on OLRE with 2.06 expected
  wins. It won all six games. South Carolina, Texas and UConn were pulled down the same way, and the four teams the
  model liked most all fell out of OLRE's top four. **Raking** (iterative proportional fitting) is the usual
  alternative: it scales each team's probabilities in proportion. It doesn't have this problem, and it predicts
  better, especially for the women (35.7 vs 40.5). It isn't West's method, so it's shown as a variant and the OLRE
  column stays faithful to the paper.
- **The full rating played through the bracket beats all of them** (67.1 and 32.8). OLRE knows only four summary
  numbers per team, whereas RATING knows every margin against every opponent and plays the actual bracket. OLRE's
  strength is the one West argued for: it needs only end-of-season team numbers, not a full rating system, and
  any number can be added as a predictor.

## The fitted model

Fitted on 2010-11 to 2024-25 for the 2025-26 men's tournament, next to West's fit on 2002-03 to 2004-05 (2006 paper, Table 1).
Negative coefficients mean more wins, because the model is for P(WINS ≤ j):

| | WINPCT | DIFF | SAGSOS | TOP30WIN |
|---|---:|---:|---:|---:|
| West, 2006 | −10.85 | −0.0062 | −0.876 | +0.258 |
| West, 2007 | −9.74 | −0.0062 | −0.716 | +0.192 |
| here, men's, 2026 | −4.61 | −0.0044 | −0.200 | −0.060 |
| here, women's, 2026 | −7.56 | −0.0044 | −0.274 | −0.052 |

The signs agree except for TOP30WIN, which overlaps heavily with SAGSOS (playing many top-30 teams *is* a hard
schedule). West's three or four seasons couldn't pin the four effects down separately; fifteen seasons give
smaller and steadier coefficients. The point-differential effect is almost the same.

## Known gaps

- **SAGSOS and the top 30 come from the replica, not from Sagarin.** The replica's SCHEDL matches his published
  one at a rank correlation of 0.98 to 0.999 (see [METHOD.md](METHOD.md)), but it's an approximation.
- **Data from 2010-11 on** (men) and 2013-14 on (women): the ESPN results this repo uses. West used 2002-03 onward.
- **The 2021 men's first-round game between VCU and Oregon** was never played (COVID), and Oregon advanced. It's
  counted as an Oregon win, so the totals still come out 32, 16, 8, 4, 2, 1, 1.
- **Not tested:** West's later models on his page used other predictors, which aren't in the papers. His upset
  count (how many lower-seed wins a rating picked) needs seeds, which the ESPN data doesn't carry.
- **Sources:** West, B.T. (2006), "A Simple and Flexible Rating Method for Predicting Success in the NCAA
  Basketball Tournament", *JQAS* 2(3), doi:10.2202/1559-0410.1039; and (2008), "... Updated Results from 2007",
  *JQAS* 4(2), doi:10.2202/1559-0410.1099. The papers aren't in this repo.
