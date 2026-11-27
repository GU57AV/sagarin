# The women's ratings

[WOMEN.md](../WOMEN.md) applies the same method to women's Division I basketball. **Jeff Sagarin never published
women's ratings**, so unlike the men's version there is nothing of his to match. This is his method, as rebuilt
from his men's ratings, with settings tuned for the women's game and judged only on how well it predicts.

    python -m sagarin page --league womens --markdown > WOMEN.md
    python -m sagarin ratings --league womens --top 25
    python -m sagarin predict --league womens "South Carolina" LSU
    python -m sagarin backtest --league womens --seasons 2022:2026
    python -m sagarin markets --league womens --fetch

Every command takes `--league womens`, except `compare` (there is nothing to compare with) and `lines` (ESPN publishes no
women's lines).

## Data

- **Results:** ESPN, through the sportsdataverse `wbb_schedule_<season>.csv` exports, from 2001 on. The same D-I filter as the
  men's gives the right team counts: 349 in 2014-15 to 2017-18, 356 in 2021-22, 363 in 2026-27.
- **Markets:** Kalshi's women's game series (`KXNCAAWBGAME`) and Polymarket's Women's College Basketball series, both
  from 2025-26 on.
- **No sportsbook lines:** ESPN's odds feeds carry none for women's games, so there is no closing-line benchmark.

## What is different from the men's version

Women's college basketball has a much wider gap between the best and worst teams. The spread of final team ratings is
about 1.45× the men's (standard deviation 14–15 points vs 9–11), so the top of the table sits in the 110s and 120s on the
same 72-average scale. The settings were re-tuned on women's 2014-15 to 2018-19, with walk-forward margin RMSE and log loss:

| setting | men | women | meaning |
|---|---:|---:|---|
| σ (win probability) | 11.4 | 11.8 | P(win) = Φ(margin / σ) |
| preseason prior, pseudo-games | 12 | 4 | how hard early ratings lean on last season |
| prior fades out by game | 25 | 40 | |
| carry-over | 0.8 | 0.9 | prior = carry × last season's rating |
| ELO_CHESS prior sd | 12 | 17.5 | scaled by the 1.45× wider spread |
| new D-I team starts at | −12 | −17 | same scaling |

**Two differences stand out.** First, women's programs carry more from one season to the next (0.9 vs 0.8). Second, the
best prior is lighter but lasts longer. Rosters and program strength are steadier in the women's game, so last season
is a good guide for longer, but a few games of this season soon say more.

The four components, the blend weights (60% PREDICTOR, 26% GOLDEN_MEAN, 14% RECENT) and the home-edge fit are the same
as the men's. [RATINGS.md](RATINGS.md) explains them; everything there applies here too.

## Backtest

Walk-forward, day by day: each game is predicted only from games on earlier days. 2021-22 to 2025-26 is out of sample.

| | games | margin RMSE | log loss | Brier | accuracy |
|---|---:|---:|---:|---:|---:|
| **2021-22..2025-26, all games** | 27,176 | **12.33** | **0.469** | 0.156 | **76.4%** |
| same, from Jan 1 | 16,932 | 11.75 | 0.496 | 0.166 | 75.0% |
| tuning seasons 2014-15..2018-19 | 26,772 | 11.98 | 0.467 | 0.154 | 77.1% |
| 2026-27 to date (through Nov 26) | 1,106 | 14.06 | 0.372 | 0.121 | 82.3% |

By season: 2021-22 log loss 0.485, 2022-23 0.473, 2023-24 0.474, 2024-25 0.454, 2025-26 0.461. Unlike the men's, it
doesn't get worse over time.

| out of sample, all games | RMSE | log loss | accuracy |
|---|---:|---:|---:|
| RATING | 12.33 | 0.4694 | 76.4% |
| PREDICTOR | 12.34 | 0.4697 | 76.4% |
| GOLDEN_MEAN | 12.35 | 0.4701 | 76.4% |
| RECENT | 12.33 | 0.4698 | 76.4% |
| ELO_CHESS | 12.92 | 0.4887 | 75.5% |

**Compared with the men's:**
- **Winners are easier to pick:** 76% against 72%, because more games are mismatches. The margins themselves are harder
  to predict (RMSE 12.3 vs 11.5), because blowouts are bigger.
- **RECENT is the best column after January 1** (log loss 0.4956 vs RATING 0.4958). That's the same late-season edge as in
  the men's game.
- **ELO_CHESS is clearly the worst predictor,** just as in the men's game.

## Against Kalshi and Polymarket

Same method as [MARKETS.md](MARKETS.md): the last pre-tip quote is matched to the ESPN game, and the rating's prediction
uses only earlier games. Untradeable prices are dropped: Polymarket games still at 50¢ or with under $1,000 traded, and Kalshi
spreads over 10¢.

**Women's markets are much thinner than the men's.**

| | men's Kalshi | women's Kalshi | women's Polymarket |
|---|---:|---:|---:|
| median volume per game | $203,500 (2025-26) | $14,700 | $200 |
| median bid-ask spread | 1¢ | 3¢ | (no bid/ask history) |
| games kept after the filter | 99.8% | 93% | 13% |

Women's Polymarket is too thin to use. In 2025-26, 40% of its prices never moved off the 50¢ start, and only 772 games
in two seasons pass the filter. It is left out of the conclusions below. Its numbers look like a big edge for the
rating, but that edge comes from stale prices nobody could actually trade at.

**Kalshi, women's (4,518 games):**

| | games | log loss | Brier | accuracy |
|---|---:|---:|---:|---:|
| Sagarin method | 4,518 | 0.4369 | 0.1452 | 77.7% |
| Kalshi (pre-tip mid) | 4,518 | **0.4337** | **0.1430** | **77.9%** |
| 2025-26: Sagarin method | 3,509 | **0.4531** | 0.1515 | 76.5% |
| 2025-26: Kalshi | 3,509 | 0.4561 | 0.1515 | 76.5% |
| 2026-27: Sagarin method | 1,009 | 0.3802 | 0.1234 | 81.9% |
| 2026-27: Kalshi | 1,009 | **0.3561** | **0.1133** | **83.0%** |

**Unlike in the men's game, the rating is nearly as good as the market here.** In 2025-26, Kalshi's first full women's
season, it was slightly *better*. A logistic fit of the result on both gives the rating a real weight in-sample (0.35, with
the market at 0.65). But fitted on 2025-26 and tested on 2026-27, the combination does worse than the market alone
(0.368 vs 0.356): the market has improved.

**Betting test** (one $1 contract at Kalshi's real ask + fee, when the rating's probability beats it by the threshold):

| edge ≥ | bets | ROI, both seasons | 2025-26 | 2026-27 |
|---:|---:|---:|---:|---:|
| 0% | 2,748 | −0.5% | +1.3% (1,953 bets) | −4.8% (795) |
| 2% | 1,264 | −1.0% | +4.2% (817) | −10.9% (447) |
| 5% | 555 | −2.0% | +9.7% (277) | −13.9% (278) |
| 8% | 279 | +0.8% | +21.3% (110) | −12.3% (169) |
| 12% | 121 | −6.0% | +26.4% (35) | −19.7% (86) |

In 2025-26 the rating's disagreements with Kalshi made money, more the bigger the disagreement. That is what you'd
expect from a young, thin market that hadn't yet learned to price women's games. In 2026-27 so far, the same bets lose at
every threshold. The early-season sample is small and leans on last season's ratings, which hurts most in November. But
treat any edge as unproven until it shows up again later this season.

## Caveats

- **There is no Sagarin original to validate against.** "Sagarin method" here means the men's method carried over.
- **There are no sportsbook lines** to compare with.
- **Women's markets are thin.** At the volumes above, a real bet of any size would move the price. The betting
  test buys one contract at the quoted ask.
- **Kalshi women's coverage starts in 2025-26,** so the market comparison rests on one full season plus November.
