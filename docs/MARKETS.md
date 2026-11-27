# How the ratings do against prediction markets

Men's college basketball. For the women's game, see [WOMEN.md](WOMEN.md#against-kalshi-and-polymarket).

**Short answer: the markets are better.** Kalshi, Polymarket and the sportsbook line all predict college basketball
games more accurately than this rating, by about the same margin. The rating adds no information on top of a market
price, and betting its disagreements with the market would have lost money at every threshold tried. Where the two
disagree, the market has been right.

That is not a knock on the method. A rating built only from final scores can't know about injuries, lineups,
travel or motivation, and the market prices all of that in.

Reproduce with:

    python -m sagarin markets --fetch      # download/refresh market prices (resumable), then score
    python -m sagarin markets              # score using what is cached

## What was compared

- **Games:** men's D-I games in 2025-26 and 2026-27 to date (through November 26), the seasons both venues fully cover. Each
  market game is matched to the ESPN game between the same two teams; results must agree.
- **The rating:** win probability Φ(expected margin / 11.4) from the overall RATING, **walk-forward**: each game is rated only from
  games played on earlier days, exactly as it would have been on the morning of the game.
- **Kalshi:** [series KXNCAAMBGAME](https://kalshi.com/markets/kxncaambgame), one market per team. We use the mid
  of the yes bid and ask in the last hourly candle before ESPN's scheduled tip-off. Kalshi's own time field is an
  end-of-game estimate, so later candles include in-game trading. The median bid-ask spread was 1¢. 5,837 games
  matched, 5,828 (99.8%) with a quote.
- **Polymarket:** the College Basketball series, moneyline market. We use the last point of the price history
  before tip-off; Polymarket's API has no bid/ask history. 6,208 games matched; 5,223 kept after the liquidity filter.
- **Sportsbook line:** ESPN's consensus or median closing spread, turned into a probability the same way as the rating's margin.
- **Liquidity filter:** prices nobody could really trade at are dropped. That means Polymarket games still at the
  50¢ starting price or with under $1,000 traded (985 men's games, mostly small-conference), and Kalshi quotes with a
  spread over 10¢ (1 game).
- **Not matched:** 9% of Kalshi's games and 22% of Polymarket's. Almost all are against non-D-I schools, which Polymarket
  lists a lot of and which aren't in the D-I-only data. The rest are a few dozen duplicate Polymarket listings.

## Accuracy on the same games

Probability that the home team wins. Lower log loss and Brier score are better.

| | games | log loss | Brier | accuracy |
|---|---:|---:|---:|---:|
| **Kalshi games** | | | | |
| Sagarin replica | 5,822 | 0.5165 | 0.1754 | 72.4% |
| Kalshi (pre-tip mid) | 5,822 | **0.4959** | **0.1677** | 73.0% |
| sportsbook line | 5,822 | 0.4966 | 0.1685 | **73.1%** |
| **Polymarket games** | | | | |
| Sagarin replica | 5,214 | 0.5304 | 0.1807 | 71.6% |
| Polymarket (pre-tip price) | 5,214 | 0.5079 | **0.1722** | 72.4% |
| sportsbook line | 5,214 | **0.5073** | 0.1724 | **72.5%** |

By season the picture is the same. In 2025-26 on Kalshi's games: replica 0.527, Kalshi 0.512, line 0.513. In 2026-27 to
date: replica 0.470, Kalshi 0.422, line 0.425. The gap is bigger in November because the rating still leans on last
season, while the market already knows who transferred in and out.

**Kalshi, Polymarket and the sportsbooks agree closely.** In these tests, the prediction markets priced college
basketball as well as the sportsbook closing line.

## Does the rating add anything the market doesn't know?

A logistic regression of the result on both the market's and the rating's probabilities (in log-odds) shows how much
weight each deserves:

| | weight on market | weight on rating | log loss, market alone | market + rating |
|---|---:|---:|---:|---:|
| Kalshi, all games (in-sample) | 1.18 | −0.17 | 0.4958 | 0.4954 |
| Kalshi, fitted on 2025-26, tested on 2026-27 | | | 0.4225 | 0.4210 |
| Polymarket, all games (in-sample) | 1.10 | −0.09 | 0.5078 | 0.5076 |
| Polymarket, fitted on 2025-26, tested on 2026-27 | | | 0.4842 | 0.4854 |

**The rating's weight is close to zero, and slightly negative on both venues.** Adding it barely changes the log loss, and makes it worse out of
sample on Polymarket. Everything the rating knows, the market already knows.

## Who is right when they disagree?

Games grouped by how far the rating's home-win probability is from the market's (Kalshi and Polymarket pooled):

| rating minus market | games | rating said | market said | home team actually won |
|---|---:|---:|---:|---:|
| −15 points or more | 201 | 47.4% | 67.8% | **74.1%** |
| −8 to −15 | 689 | 52.9% | 63.6% | **64.3%** |
| −3 to −8 | 1,788 | 58.7% | 63.8% | **65.5%** |
| within 3 | 4,879 | 72.2% | 72.1% | 72.2% |
| +3 to +8 | 1,999 | 65.5% | 60.3% | **58.4%** |
| +8 to +15 | 1,007 | 63.8% | 53.0% | **50.8%** |
| +15 or more | 487 | 68.1% | 46.4% | **42.1%** |

In every bucket the result lands at or beyond the market's number, never toward the rating's. When the rating is far
from the market, the rating is the one that's missing something: an injury, a suspension, a lineup change, or simply that
this is a different team from last season's.

## Betting test

Buy one $1 contract on the side the rating likes whenever its probability beats the cost (price + fee) by at
least the threshold.
- **Kalshi:** uses the real ask from the last pre-tip candle and Kalshi's taker fee, 0.07·p·(1−p).
- **Polymarket:** we only have a mid/last price, so the cost is that price + 1¢ as an assumed half-spread, plus the market's
  fee if it has one.

| venue | edge ≥ | bets | won | avg price | profit ($) | ROI |
|---|---:|---:|---:|---:|---:|---:|
| Kalshi | 0% | 4,386 | 48.8% | 0.52 | −132.6 | −5.8% |
| Kalshi | 2% | 2,709 | 44.3% | 0.48 | −98.6 | −7.6% |
| Kalshi | 5% | 1,469 | 41.3% | 0.46 | −73.6 | −10.8% |
| Kalshi | 8% | 788 | 38.3% | 0.44 | −41.8 | −12.2% |
| Kalshi | 12% | 377 | 34.2% | 0.43 | −31.5 | −19.6% |
| Polymarket | 0% | 4,406 | 49.5% | 0.52 | −107.1 | −4.7% |
| Polymarket | 2% | 2,916 | 46.2% | 0.49 | −97.1 | −6.7% |
| Polymarket | 5% | 1,699 | 44.4% | 0.48 | −63.9 | −7.8% |
| Polymarket | 8% | 974 | 42.4% | 0.47 | −40.0 | −8.8% |
| Polymarket | 12% | 488 | 38.9% | 0.45 | −28.3 | −13.0% |

**On both venues, the bigger the "edge", the bigger the loss.** That is the signature of a model that is missing information rather
than one that has found mispricings. Both seasons lose at every threshold. The losses are steepest in 2026-27
to date (−8% to −20%), when the rating leans most on last season.

## What this means for using the ratings

- **Don't bet the RATING against these markets on its own.** On average the market is the better forecast, and the
  rating's disagreements are where it is most wrong.
- **The rating is still useful** as a transparent, fair baseline, for understanding why a market is priced where
  it is, for teams and games markets don't list, and for résumé questions (ELO_CHESS, SCHEDL) that markets don't answer.
- **Where an edge might come from instead:** things the rating can't see, such as injury and lineup news, travel, and
  lines that move after the news. Or a model that starts from the market price and adjusts it, rather than one that
  replaces it.

## Caveats

- **Two seasons, one of them barely started.** About 6,000 games per venue is plenty to compare accuracy, but the
  betting results are noisy at high thresholds (a few hundred bets).
- **Quotes are hourly candles,** so the price can be up to an hour before tip-off. Late news would favour the market even
  more if we used the true last price.
- **Polymarket cost is assumed:** with no bid/ask history, the betting cost assumes a 1¢ half-spread.
- **Kalshi fee rounding:** Kalshi rounds fees up to the cent per order, which this ignores. Small orders would do
  slightly worse.
- **Taxes ignored:** gambling/contract winnings and losses can be taxed asymmetrically, which only makes betting worse.
