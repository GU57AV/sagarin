# Injury adjustment: a team's rating without a player

Neither of Sagarin's ratings knows who is playing. Both measure a team as it has been, with or without its injured
players. This adjustment uses the [WINVAL-style player ratings](WINVAL.md) to estimate what a team is worth without one
or more players, and how that changes a prediction. College only (men's and women's), because the team ratings are
college ratings.

    python -m sagarin predict LSU Texas --neutral --league womens --out "Mikaylah Williams"
    python -m sagarin predict Duke "North Carolina" --out "FIRST PLAYER" --out "SECOND PLAYER"   # several out
    python -m sagarin injury --backtest --seasons 2025:2026 --show 15        # fit and test it

You supply the injury news: the program can't know who is out. Names can be partial, and must match a player on one of the two teams.

## The formula ([sagarin/injury.py](../sagarin/injury.py))

    RATING without them = RATING − K × Σ (NET − REPL) × share × played

- **NET:** the player's WINVAL rating this season, in points per 40 minutes better than an average player, at both ends.
- **share:** the fraction of the game the player is on the floor when they play, from the play-by-play. For example, 30 of 40 minutes = 0.76.
- **played:** the fraction of the team's games they have played. A player who already missed games is partly priced into the
  team rating, so less is taken off.
- **REPL:** the rating of whoever takes their minutes.
- **K:** a scale factor.

Both ratings are in points, so the result is a team RATING to use like any other. Its difference with the
opponent's RATING, plus home court, gives the expected margin.

## Fitting K and REPL

Taken at face value (K = 1, REPL = 0), the formula makes predictions **worse**. So both are fitted on games where it
can be checked:
- **Which games:** every D-I game from December 1 on in which a team's **regular** did not appear in the play-by-play at all.
  A regular has played 60%+ of the team's games so far, and is on the floor 35%+ of the time when playing.
- **The prediction:** RATING walk-forward, from the games before that day only.
- **The player ratings:** WINVAL fitted only on games before the most recent of five checkpoints (Dec 1, Dec 22, Jan 12, Feb 2, Feb 23).

Margin RMSE on those games (lower is better):

| | games | RATING alone | K = 1 | flat cost per missing minute | fitted K, REPL | fitted on the other season |
|---|---:|---:|---:|---:|---:|---:|
| men 2024-25 | 2,746 | 11.16 | 11.20 | 11.13 | 11.12 | 11.12 |
| men 2025-26 | 2,824 | 11.30 | 11.35 | 11.28 | 11.27 | 11.27 |
| women 2024-25 | 2,221 | 11.57 | 11.61 | 11.48 | 11.47 | 11.47 |
| women 2025-26 | 2,447 | 11.94 | 12.01 | 11.84 | 11.83 | 11.83 |

Fitted on both seasons: **men K 0.24, REPL −5.2; women K 0.28, REPL −9.0**. These are the defaults.

The fitted adjustment is unbiased. Grouped by its size, it matches what RATING actually missed by:

| adjustment | men: games | predicted | actual | women: games | predicted | actual |
|---|---:|---:|---:|---:|---:|---:|
| −6 to −3 | 10 | −3.5 | −2.3 | 111 | −3.7 | −5.2 |
| −3 to −1 | 545 | −1.4 | −1.6 | 1,259 | −1.7 | −1.6 |
| −1 to +1 | 4,492 | 0.0 | −0.3 | 1,880 | 0.0 | −0.5 |
| +1 to +3 | 518 | +1.4 | +1.2 | 1,313 | +1.6 | +1.5 |
| +3 to +6 | 5 | +3.5 | +6.8 | 103 | +3.7 | +5.0 |

(Negative = home team weaker than RATING says: a home regular out, or the reverse for the visitor.)

## What this shows

- **A missing regular costs less than WINVAL says.** The scale is a quarter: WINVAL ratings fitted on part of a season are
  noisy, and when a player sits, the coach and teammates adapt.
- **The replacement is below average.** REPL is negative, so even a regular rated below average costs the team
  something when absent. Their minutes go to players who were not good enough to start.
- **Most of the value is knowing that a regular is out, not which one.** A flat cost per missing minute, ignoring who
  the player is, does almost as well (men 11.20 vs 11.20 over both seasons, women 11.67 vs 11.66). WINVAL's part is
  to tell a star from a role player, and with in-season ratings that signal is weak.
- **The gain is modest:** about 0.1 points of RMSE on the affected games, holding up out of sample. Single games stay
  noisy (RMSE 11–12), and betting lines already know the injury news.

## Examples

LSU women, Dec 11, 2026: Mikaylah Williams is #1 in women's WINVAL at +9.8 per 40, on the floor 76% of the time, and has played every
game. Without her, LSU drops **4.0 points**, from 122.6 to 118.6, and LSU over Texas on a neutral floor moves from +5.9 (69%) to
+1.9 (56%).

A men's star of the same quality would cost about 0.24 × (9.8 + 5.2) × 0.76 ≈ 2.7 points. An average regular
playing 30 minutes costs about 0.9 for the men and 1.9 for the women.

## Gaps

- **Absence from the play-by-play is the injury signal.** That catches injuries, suspensions and coach's decisions alike,
  and occasionally a lineup data gap. Games where either team has under 50 possessions are skipped.
- **Two seasons per league** (2024-25 and 2025-26 have lineup files cached here). The fitted values move a little between
  seasons. Women's REPL went from −7.5 to −10.5.
- **Players who come back** from a long absence are not handled: their team rating understates them, and there's no `--in`.
- **NBA:** the player ratings exist, but this package has no NBA team ratings to adjust.
