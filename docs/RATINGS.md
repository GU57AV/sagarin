# The ratings, one by one

The table on the [front page](../README.md) shows five numbers for every team: the overall **RATING** and four
component ratings, **PREDICTOR**, **GOLDEN_MEAN**, **RECENT** and **ELO_CHESS**, each with its own rank and home edge.
They answer different questions. This page explains what each one counts, how to use it, and when it is the right
one to look at. It applies to the [women's table](../WOMEN.md) too (its settings are in [WOMEN.md](WOMEN.md)). The numbers in
the tables below are the men's, from walk-forward tests on 2021-22 to 2025-26, 28,448 games, where
every game was predicted using only games played on earlier days ([METHOD.md](METHOD.md)).

| rating | counts | answers | best for |
|---|---|---|---|
| **RATING** | a blend: 60% PREDICTOR, 26% GOLDEN_MEAN, 14% RECENT | "how good is this team, all things considered?" | the default for predicting any game |
| **PREDICTOR** | the score margin of every game, all weighted equally | "how many points better than an average D-I team is this team?" | predicting games from November to February |
| **GOLDEN_MEAN** | the score margin, but one-sided blowouts count less | the same question, less swayed by a 40-point rout | a check on PREDICTOR when one result looks like a fluke |
| **RECENT** | the score margin, with recent games weighted more (40-day half-life) | "how good is this team *lately*?" | late February, March, conference and NCAA tournaments, teams on a run or with injuries |
| **ELO_CHESS** | wins and losses only; margins ignored | "how impressive is this team's record, given who it played?" | judging résumés (seeding, selection, "who deserves it"), not predicting |

## Reading any of them

All five are on the same **points scale**. The D-I average is about 72, and the best teams reach the high 90s. Where a game is played is handled by the home edge:

> expected margin = home team's rating − visitor's rating + HOME ADVANTAGE (nothing on a neutral floor)

Each column fits its own home edge, shown in brackets above it. Through the season it is usually about 3–4 points, but higher
in November, when many home games are against much weaker visitors. The chance of winning comes from the expected
margin: P(win) ≈ Φ(margin / 11.4), the normal distribution with an 11.4-point spread, the typical miss.

| expected margin | 0 | 2 | 4 | 6 | 8 | 10 | 15 | 20 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| win probability | 50% | 57% | 64% | 70% | 76% | 81% | 91% | 96% |

**Schedule strength (SCHEDL)** is the rating a team would need to expect to win exactly half the games it has played,
given each opponent and site. It is on the same scale: a SCHEDL of 80 means the schedule so far has been about as
hard as eight-tenths of the way up the D-I ladder. The **top-25 / top-50 records** are wins and losses against teams
in the *current* top 25 and top 50 of this table, so they change as other teams move.

**Early season.** Until a team has played 25 games, every rating leans partly on last season's RATING (80% of it).
The pull starts at the weight of 12 games and fades to nothing. In November, numbers still say as much about last
year's team as this one's.

## PREDICTOR (also called PURE POINTS)

**What it counts:** the final score margin of every D-I game, adjusted for opponent and site, all games weighted
equally. Technically it is least squares: the ratings that best explain every margin at once. Sagarin: "the score is
the only thing that matters". His published PREDICTOR matches ours almost exactly (r ≈ 0.999 through 2016-17).

**Why it works:** margins carry much more information than wins. A 2-point win and a 25-point win are both
wins, but they say very different things about the next game. That is why PREDICTOR beats ELO_CHESS in every slice
of the season.

**Weak spots:**
- **Every point counts the same,** so beating a 340th-ranked team by 45 helps exactly as much as it should,
  according to the model, even if the starters sat for the last ten minutes.
- **It is slow to notice change:** a January injury or a lineup change is diluted by all the games before it.

**Use it:** for predicting games, especially before February, and as the most stable answer to "how good is this
team?".

## GOLDEN_MEAN

**What it counts:** score margins, but residuals beyond 20 points count linearly instead of squared (a Huber fit). A
single freak blowout, in either direction, moves the rating less.

**Caveat:** Sagarin never said how his GOLDEN_MEAN works, only that it "utilizes the actual SCORES of the games in a
different way". Ours is a guess that matches his column well (r 0.986–0.996). In practice it almost always agrees with
PREDICTOR: in five seasons the two differed by 1.5 points or more on only 116 games, and those split 50/50.

**Use it:** as a sanity check. If GOLDEN_MEAN ranks a team well below PREDICTOR, the PREDICTOR number leans on one
or two lopsided results.

## RECENT

**What it counts:** score margins again, but each game's weight halves every 40 days, so a game from five weeks ago
counts half as much as last night's.

**What it catches that the others miss:** injuries and returns, rotation changes, freshmen improving, transfers
settling in, a team that has stopped caring. These show up in RECENT weeks before they move PREDICTOR.

**The trade-off:** fewer effective games means more noise. Early in the season it is just a noisier PREDICTOR, and it is
the worst of the margin-based ratings in December (log loss 0.494 vs 0.491).

**When it is best** (log loss, lower is better):

| games | RATING | PREDICTOR | RECENT |
|---|---:|---:|---:|
| March–April regular season (2,820) | 0.555 | 0.556 | **0.552** |
| postseason, incl. conference tournaments (591) | 0.583 | 0.585 | **0.582** |
| RECENT and PREDICTOR differ by 3+ points (842) | 0.549 | 0.554 | **0.544** |
| …the same, from February on (630) | 0.574 | 0.580 | **0.560** |

When RECENT and PREDICTOR disagree by 3+ points late in the season, the final margin lands on RECENT's side 58% of
the time. That is the clearest signal in these tests.

**Use it:** in late February and March, for tournament games, and for any team whose RECENT rank is far from its
PREDICTOR rank. That gap is the quickest way to spot a team trending up or down.

## ELO_CHESS

**What it counts:** only who won, adjusted for opponent and site, like a chess rating. A 1-point win and a 30-point
win count the same. Technically it is a probit model on wins and losses with a mild prior that keeps unbeaten teams finite.
Sagarin called it "very politically correct": running up the score earns nothing.

**As a predictor, it is the weakest** in every slice, about 0.3–0.5 points worse in RMSE, and worse in log loss by up to 0.017.
When it disagrees with PREDICTOR by 4+ points (4,446 games), the result lands on its side only half the time, and
it is the closer of the two only 40% of the time. Close wins are partly luck, and ELO_CHESS treats them as earned.

**What it is for:** judging records rather than forecasting:
- **Selection and seeding:** "who has the better résumé?" A team that wins close games against good opponents
  ranks high here even if its margins are modest.
- **Fairness arguments:** it can't be gamed by running up the score.
- **A luck detector:** a team ranked much higher in ELO_CHESS than in PREDICTOR has won more close games than its
  margins suggest. That tends not to last, so expect it to drift down. The reverse (good margins, bad record) tends
  to improve.

## RATING (the overall)

**What it is:** a weighted blend of the score-based ratings: 60% PREDICTOR, 26% GOLDEN_MEAN and 14% RECENT, the average of the
weights Sagarin used from 2015-16 to 2022-23. His own weights changed every year. In 2010-11 and 2011-12 the blend was ELO_CHESS plus PREDICTOR (half and half
in 2010-11), a compromise between "deserving" and "predictive" ([METHOD.md](METHOD.md) lists each year's weights).

**Why blend:** the components make slightly different mistakes, so the blend is never the worst. Over all games it
is the best single number, by a hair: log loss 0.5368 vs 0.5370 for PREDICTOR.

**Use it:** when you want one number. It is what the table is sorted by and what the home-advantage example uses.

## Worked examples (2026-27, ratings through November 26)

These are snapshots from the table on that date. The numbers will have moved since.

**Predicting a game.** St. John's (RATING 91.45) played Louisville (87.03) on a neutral floor. Expected margin:
91.45 − 87.03 = **St. John's by 4.4**, with no home edge on a neutral floor. Win chance: Φ(4.4 / 11.4) ≈ **65%**. Had
it been at St. John's, add the home edge (4.67 that week): by 9.1, about 79%.

**Margins ahead of record: Illinois.** 6–1, but #1 in PREDICTOR (100.52) and only #5 in ELO_CHESS (92.97). Its wins
have been lopsided, and wins-only ELO_CHESS can't see that, so it rates Illinois like other one-loss teams.
For predicting Illinois's next game, trust PREDICTOR. Marquette (4–3) is the same story lower down: #47 PREDICTOR,
#85 ELO_CHESS. It has played better than its record.

**Record ahead of margins: Georgia.** 6–0 and #22 in ELO_CHESS, but #44 in PREDICTOR (84.90). Unbeaten, but by
modest margins against a soft schedule. On a résumé, Georgia looks like a top-25 team; as a predictor, about the 40th
best. Teams like this usually slide in the RATING as close wins stop going their way.

**Trends: too early to see.** In November, RECENT and PREDICTOR are built from almost the same few games, so no team
differs by more than about one point. Come February, look for teams whose RECENT rank is 20+ places away from their
PREDICTOR rank. That is where RECENT has been right 58% of the time.

## Which one to look at

| situation | look at | why |
|---|---|---|
| predicting a game in November–February | **RATING** or **PREDICTOR** | the most information, the least noise |
| predicting a game in late February–April | **RATING**, checked against **RECENT** | RECENT is best once teams have changed since the fall |
| a conference or NCAA tournament game | **RECENT** and **RATING** | tournament form matters, and RECENT was best in the postseason |
| a team's RECENT rank is far from its PREDICTOR rank | **RECENT** | the result followed RECENT 58% of the time from February on |
| one result looks like a fluke (a 40-point rout) | **GOLDEN_MEAN** vs PREDICTOR | shows how much that game moved the rating |
| "who has the better résumé?" (seeding, awards) | **ELO_CHESS** plus **SCHEDL** and the top-25/50 records | counts only what a team achieved, against whom |
| a team is far higher in ELO_CHESS than PREDICTOR | expect it to **regress** | it has been winning close games, which is mostly luck |
| November, before ~10 games | any of them, loosely | all still lean on last season's rating |
| deciding whether to bet | none of them alone | see [MARKETS.md](MARKETS.md): the market already knows most of this |

## How they compare by part of the season

Walk-forward, 2021-22 to 2025-26. Each cell is margin RMSE / log loss / pick accuracy; lower is better for the first
two. The best log loss in each row is in bold.

| games | count | RATING | PREDICTOR | GOLDEN_MEAN | RECENT | ELO_CHESS |
|---|---:|---|---|---|---|---|
| November | 5,888 | 12.61 / **0.485** / 74.9% | 12.60 / **0.485** / 74.9% | 12.62 / 0.486 / 74.8% | 12.63 / 0.487 / 74.9% | 12.93 / 0.498 / 74.0% |
| December | 4,899 | 11.66 / **0.491** / 74.1% | 11.65 / **0.491** / 73.9% | 11.67 / **0.491** / 74.2% | 11.74 / 0.494 / 74.1% | 12.07 / 0.504 / 73.3% |
| January | 7,249 | 11.16 / **0.571** / 69.6% | 11.18 / **0.571** / 69.5% | 11.17 / **0.571** / 69.5% | 11.17 / 0.572 / 69.7% | 11.47 / 0.586 / 69.2% |
| February | 7,001 | 11.06 / **0.565** / 69.9% | 11.08 / 0.566 / 69.8% | 11.07 / **0.565** / 69.9% | 11.09 / 0.567 / 69.3% | 11.52 / 0.582 / 69.6% |
| March–April regular season | 2,820 | 11.05 / 0.555 / 71.4% | 11.07 / 0.556 / 71.3% | 11.08 / 0.556 / 71.1% | 11.03 / **0.552** / 70.6% | 11.36 / 0.560 / 69.6% |
| postseason | 591 | 11.26 / 0.583 / 68.5% | 11.29 / 0.585 / 68.4% | 11.29 / 0.584 / 69.2% | 11.22 / **0.582** / 69.2% | 11.54 / 0.584 / 68.0% |
| neutral floor | 3,633 | 11.63 / **0.604** / 66.2% | 11.63 / **0.604** / 66.4% | 11.65 / 0.605 / 66.2% | 11.63 / **0.604** / 65.6% | 11.93 / 0.618 / 64.2% |
| close games (expected margin < 5) | 11,209 | 11.36 / **0.678** / 57.1% | 11.36 / 0.679 / 56.9% | 11.37 / 0.679 / 57.0% | 11.39 / 0.680 / 56.7% | 11.66 / 0.692 / 55.6% |
| mismatches (expected margin ≥ 15) | 4,149 | 12.29 / **0.189** / 95.0% | 12.30 / **0.189** / 95.0% | 12.30 / **0.189** / 95.0% | 12.30 / **0.189** / 95.0% | 12.79 / 0.196 / 95.0% |

**Two things stand out.** First, the differences between the score-based ratings are small, because they are all built from the
same margins. Second, ELO_CHESS is clearly behind everywhere. Log loss is lower in November–December than later only because
early-season schedules have many mismatches, which are easy to call. Per game, ratings get more accurate as the season goes on
(RMSE 12.6 in November, 11.1 by February).
