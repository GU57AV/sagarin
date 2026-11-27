# WINVAL-style NBA player ratings

[WINVAL.md](../WINVAL.md) rates NBA players in the spirit of **WINVAL**, the system Wayne Winston and Jeff Sagarin built
for the Dallas Mavericks around 2002. The Mavericks used it for roster and salary decisions, and it was never
published. This is an independent rebuild from what is public. It is **not their system and not affiliated with them**.

    python -m winval page --markdown > WINVAL.md      # the table, in the Sagarin page layout
    python -m winval ratings --season 2025-26 --top 50
    python -m winval backtest --seasons 2022:2026     # tune the ridge penalty out of sample

## What WINVAL did (what is public)

- **Plus-minus, adjusted:** plain plus-minus (the score change while a player is on the court) is blind to who
  he plays with and against. WINVAL split each game into stretches where the same ten players were on the court, and chose player
  ratings so that the predicted margin in each stretch was as close as possible to the actual one, allowing for
  home court.
- **The unit:** points per 48 minutes better or worse than an average player, split into offense and defense.
- **Known weak spots:** the ratings are noisy for players under about 500 minutes, and confused by players who almost always
  share the court.
- **The same idea in public:** Dan Rosenbaum published it as adjusted plus-minus (APM) in 2004. The later fix for its
  noise, regularized APM (RAPM), pulls every rating toward average.

**Not public:** WINVAL's exact weighting, how it handled the noise, and any later refinements. So this is the
idea, not a copy of the formula.

## How this version works ([winval/model.py](../winval/model.py))

- **Data:** NBA Stats possession data through sportsdataverse (`nba_stats_possessions`), 1996-97 to today. Every
  possession lists the five offensive and five defensive players, and the points scored. Home teams come from
  the team game logs, and names and minutes from the player game logs. Regular season, play-in, playoffs and NBA Cup final.
- **Model:** every possession is one observation:

      points = league average + home court
               + the five offensive players' OFFENSE ratings − the five defenders' DEFENSE ratings

  Possessions with the same ten players and the same home side are pooled, about 70,000 combinations a season. This
  is weighted least squares with a **ridge penalty**: each rating is pulled toward average by 2,000 possessions'
  worth of evidence. It is solved by conjugate gradient, in about 15 seconds a season on a laptop, standard library only.
- **Output:** WINVAL = OFFENSE + DEFENSE, in points per 100 possessions, converted to points per 48 minutes using the
  league pace (about 99 possessions per team per 48). RAW is plain on-court plus-minus, for comparison.

## Choosing the penalty, and whether it beats simpler ratings

Each season was split in half by date. The model is fitted on the first half and predicts every game margin in the second half,
given the lineups that actually played. That isolates how well the ratings capture player value. The comparisons:
- **Team ratings only:** the same regression with whole teams instead of players.
- **Raw plus-minus:** scaled by one factor fitted on the first half.
- **Unpenalized least squares** (`--ridge 0`): closest to a 2002-era method.

Second-half margin RMSE (lower is better) and winners picked, 2021-22 to 2025-26, 3,545 games:

| model | 2021-22 | 2022-23 | 2023-24 | 2024-25 | 2025-26 | all | winner |
|---|---:|---:|---:|---:|---:|---:|---:|
| team ratings only | 15.25 | 13.51 | 14.79 | 15.05 | 15.70 | 14.89 | 63.0% |
| raw plus-minus | 17.87 | 14.05 | 15.12 | 15.50 | 16.32 | 15.84 | 62.5% |
| adjusted, no penalty | 25.94 | 18.10 | 27.12 | 39.37 | 24.94 | 27.98 | 59.4% |
| adjusted, ridge 250 | 15.53 | 13.93 | 15.10 | 16.32 | 16.45 | 15.50 | 63.7% |
| adjusted, ridge 1,000 | 15.13 | 13.24 | 14.65 | 15.34 | 15.70 | 14.85 | **64.5%** |
| **adjusted, ridge 2,000 (default)** | 15.12 | 13.22 | 14.70 | 15.17 | 15.75 | **14.83** | 63.9% |
| adjusted, ridge 4,000 | 15.19 | 13.33 | 14.84 | 15.21 | 15.97 | 14.94 | 63.6% |
| adjusted, ridge 16,000 | 15.51 | 13.69 | 15.28 | 15.66 | 16.63 | 15.39 | 59.8% |

**What this shows:**
- **Raw plus-minus is worse than knowing nothing about players.** Team ratings alone beat it, because raw plus-minus credits
  bench players for their starters' work.
- **Unpenalized adjusted plus-minus is far worse still** (RMSE 28). With only half a season, players who share the court
  can't be told apart, and the ratings explode. The original method needed some way to tame this. How WINVAL did it was never
  published.
- **With a ridge of 1,000–2,000, player ratings beat team ratings,** modestly but in four of five seasons. Most of a
  game's margin is still noise: about 14–15 points of RMSE, compared with a typical NBA margin of 12–13 points.

## Reading the table

- **WINVAL** (per 48 minutes): +5 means a team plays about 5 points per 48 minutes better with him on the court than with
  an average player in his place, after allowing for everyone else on the court.
- **OFFENSE / DEFENSE:** where that value comes from. A defensive anchor (Wembanyama, 2025-26) shows a big DEFENSE number.
- **RAW** vs WINVAL: a big RAW with a modest WINVAL usually means great teammates. Alex Caruso and Ajay Mitchell had the best raw
  plus-minus of 2025-26 next to Shai Gilgeous-Alexander, but rank 5th and 8th adjusted. The reverse means a good player on a weak
  roster: Nikola Jokić was 31st raw and 9th adjusted.
- **Shrinkage:** with the penalty, a player with few minutes sits near zero, because there isn't enough evidence to move
  him. Early in the season everyone's numbers are small. The table lists players with 500+ minutes, less early in the season.

## Known gaps

- **Not WINVAL's formula:** the weighting and noise handling are modern RAPM choices, tuned out of sample.
- **One season at a time:** better player ratings usually carry information across seasons (a prior from last season)
  or add box-score stats. This version doesn't.
- **Lineup data:** some possessions are missing a player id and are dropped (a fraction of a percent).
