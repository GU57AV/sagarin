# WINVAL-style player ratings: NBA and college

[WINVAL.md](../WINVAL.md) rates NBA players in the spirit of **WINVAL**, the system Wayne Winston and Jeff Sagarin built
for the Dallas Mavericks around 2002. The Mavericks used it for roster and salary decisions, and it was never
published. This is an independent rebuild from what is public. It is **not their system and not affiliated with them**.

    python -m winval page --markdown > WINVAL.md      # the table, in the Sagarin page layout
    python -m winval page --league mens --markdown > WINVAL_MEN.md       # men's college basketball
    python -m winval page --league womens --markdown > WINVAL_WOMEN.md   # women's college basketball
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

  Home court is estimated first from the same regression with whole teams, then held fixed while the players are
  fitted. Fitted jointly, heavily shrunk player ratings let home court soak up lopsided home wins early in a season.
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
| raw plus-minus | 17.87 | 14.04 | 15.11 | 15.50 | 16.33 | 15.83 | 62.4% |
| adjusted, no penalty | 25.94 | 18.10 | 27.12 | 39.37 | 24.94 | 27.98 | 59.4% |
| adjusted, ridge 1,000 | 15.13 | 13.26 | 14.65 | 15.35 | 15.70 | 14.85 | **64.7%** |
| **adjusted, ridge 2,000 (default)** | 15.12 | 13.24 | 14.70 | 15.18 | 15.75 | **14.83** | 64.0% |
| adjusted, ridge 4,000 | 15.19 | 13.34 | 14.83 | 15.21 | 15.98 | 14.95 | 63.6% |

An earlier run with home court fitted jointly also tried ridges of 250 (RMSE 15.50), 8,000 (15.15) and 16,000 (15.39),
all worse.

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

## College basketball

WINVAL itself only ever rated NBA players. `--league mens` and `--league womens` apply the same method to Division I
college basketball, from 2009-10 on:
- **Data:** the sportsdataverse `ncaa_mbb_possessions` / `ncaa_wbb_possessions` files, built from NCAA play-by-play
  with lineups. Every possession lists the ten players and the points scored.
- **Games:** D-I vs D-I only, the same games as the team ratings. Neutral-site games (11% of possessions) get no home
  court, using the ESPN flags from the team ratings.
- **Units:** ratings per 40 minutes (a college game). Minutes are estimated from possessions on the floor; the play-by-play
  has no clock per player.
- **Size:** a men's season is about 880,000 possessions, 10,000 players and 350,000 distinct ten-player matchups. A fit
  takes about 2½ minutes.

**Penalty:** tuned the same way (first half of a season predicts the second), on 2024-25 and 2025-26, 5,303 games:

| model | 2024-25 | 2025-26 | all | winner |
|---|---:|---:|---:|---:|
| team ratings only | 11.84 | 11.99 | 11.92 | 65.4% |
| raw plus-minus | 12.52 | 12.78 | 12.66 | **66.3%** |
| adjusted, ridge 500 | 11.82 | 11.95 | 11.88 | **66.3%** |
| **adjusted, ridge 1,000 (default)** | 11.74 | 11.81 | **11.77** | 66.2% |
| adjusted, ridge 2,000 | 11.85 | 11.88 | 11.86 | 65.7% |

College player ratings beat team-only ratings more clearly than in the NBA. The best penalty is lower, 1,000
possessions: college players carry a bigger share of their team's value, and teams use fewer distinct lineups.

**Cross-check:** sportsdataverse also publishes its own college RAPM (`ncaa_mbb_rapm`, `ncaa_wbb_rapm`), computed
independently from the same play-by-play. At a ridge of 1,000 ours matches theirs almost exactly for 2025-26:

| | players (500+ min) | net, Spearman | offense | defense |
|---|---:|---:|---:|---:|
| men | 2,281 | 0.996 | 0.996 | 0.996 |
| women | 2,179 | 0.995 | 0.994 | 0.993 |

The 2025-26 leaders were Yaxel Lendeborg (Michigan) for the men and Sarah Strong (UConn) for the women.

## Injury adjustment

The college player ratings can adjust a team's Sagarin-style RATING when players are out:
`python -m sagarin predict LSU Texas --league womens --out "Mikaylah Williams"`. Tested on games where regulars sat out:
a missing player costs about a quarter of what their WINVAL rating says. See [INJURY.md](INJURY.md).

## Known gaps

- **Not WINVAL's formula:** the weighting and noise handling are modern RAPM choices, tuned out of sample.
- **One season at a time:** better player ratings usually carry information across seasons (a prior from last season)
  or add box-score stats. This version doesn't.
- **Lineup data:** some possessions are missing a player id and are dropped (a fraction of a percent). College lineups
  come from NCAA substitution records, which have occasional errors.
- **College minutes are estimates** from possessions on the floor, not the box score.
