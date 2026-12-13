# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- [OLRE, Brady West's NCAA tournament rating (expected tournament wins), revived](docs/OLRE.md)
- [Injury adjustment: a team's rating without a player, from the player ratings](docs/INJURY.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-11. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 11 Friday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.89 = 8.9 points. The chance of winning is about
NORMDIST(margin / 11.4): favoured by 8.9, the home team wins 78% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
   1  Illinois                = 102.38    9   1   75.17(  79)    2   1  |    3   1  |  102.84    1 |  102.15    1 |  100.87    1 |   94.62    3  BIG TEN
   2  Houston                 =  96.98   11   0   75.20(  78)    2   0  |    3   0  |   97.12    2 |   97.15    2 |   96.11    2 |   96.17    1  BIG 12
   3  Duke                    =  95.60    8   2   77.84(  39)    2   2  |    2   2  |   95.73    3 |   95.29    3 |   95.60    3 |   94.91    2  ACC
   4  Vanderbilt              =  94.94   10   0   73.14( 131)    0   0  |    1   0  |   95.08    4 |   95.06    4 |   94.07    5 |   92.56    6  SEC
   5  Arizona                 =  94.17    8   2   81.13(  14)    1   2  |    3   2  |   94.15    5 |   94.14    5 |   94.37    4 |   94.19    4  BIG 12
   6  Utah State              =  93.48    9   1   71.75( 173)    1   0  |    3   0  |   93.68    6 |   93.41    6 |   92.77    6 |   88.42   20  PAC-12
   7  Kansas                  =  93.20    9   1   77.13(  49)    1   1  |    2   1  |   93.43    7 |   93.16    7 |   92.29    8 |   90.53    9  BIG 12
   8  Florida                 =  92.60    8   2   80.05(  22)    2   2  |    3   2  |   92.63   10 |   92.61    8 |   92.42    7 |   93.48    5  SEC
   9  St. John's              =  92.58   10   1   73.28( 126)    2   1  |    2   1  |   92.73    9 |   92.44    9 |   92.20    9 |   91.48    8  BIG EAST
  10  Miami                   =  92.52    9   2   69.72( 243)    1   1  |    3   2  |   92.74    8 |   92.19   10 |   92.16   10 |   87.30   24  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
  11  UConn                   =  91.57    6   3   77.54(  42)    1   3  |    2   3  |   91.67   11 |   91.66   11 |   90.98   12 |   89.58   10  BIG EAST
  12  Iowa State              =  91.26    7   3   76.08(  64)    0   1  |    3   2  |   91.13   13 |   91.15   13 |   92.04   11 |   89.58   11  BIG 12
  13  UCLA                    =  91.12    9   1   73.47( 118)    2   0  |    2   1  |   91.36   12 |   91.28   12 |   89.81   17 |   88.56   19  BIG TEN
  14  Texas Tech              =  90.94    8   1   70.61( 216)    1   1  |    2   1  |   91.03   14 |   91.02   14 |   90.39   15 |   89.57   12  BIG 12
  15  Gonzaga                 =  90.86    6   3   78.62(  30)    0   1  |    2   2  |   91.02   15 |   90.66   16 |   90.55   13 |   87.60   22  PAC-12
  16  Nebraska                =  90.47    9   1   73.63( 114)    0   0  |    0   1  |   90.56   16 |   90.51   17 |   90.04   16 |   89.29   16  BIG TEN
  17  Michigan State          =  90.16    9   1   75.26(  76)    1   0  |    3   1  |   90.21   18 |   90.26   19 |   89.79   18 |   92.13    7  BIG TEN
  18  Texas                   =  90.14   10   0   66.38( 332)    1   0  |    3   0  |   90.31   17 |   90.29   18 |   89.16   20 |   89.46   13  SEC
  19  Michigan                =  90.07    6   5   80.45(  20)    1   2  |    2   2  |   89.73   21 |   90.67   15 |   90.40   14 |   89.30   15  BIG TEN
  20  Virginia                =  89.83   10   1   71.57( 181)    0   0  |    2   0  |   89.95   19 |   89.87   20 |   89.26   19 |   88.84   18  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
  21  Texas A&M               =  89.60    9   1   70.12( 232)    0   0  |    3   0  |   89.92   20 |   89.18   21 |   89.04   21 |   86.20   28  SEC
  22  BYU                     =  89.05    8   2   76.00(  66)    0   1  |    1   2  |   89.11   22 |   89.18   22 |   88.56   22 |   87.40   23  BIG 12
  23  Indiana                 =  88.72   11   0   71.18( 200)    0   0  |    2   0  |   88.81   23 |   88.63   23 |   88.47   23 |   89.43   14  BIG TEN
  24  West Virginia           =  88.46    8   2   76.81(  53)    0   2  |    2   2  |   88.72   24 |   88.18   25 |   87.87   25 |   85.40   31  BIG 12
  25  Louisville              =  88.30    7   3   81.30(  12)    2   2  |    3   2  |   88.25   25 |   88.48   24 |   88.15   24 |   88.98   17  ACC
  26  Alabama                 =  87.91    6   4   79.76(  24)    0   3  |    1   4  |   87.89   27 |   88.11   26 |   87.62   26 |   86.85   26  SEC
  27  Auburn                  =  87.73    6   3   74.88(  83)    0   2  |    0   2  |   87.79   28 |   87.74   27 |   87.46   28 |   83.59   47  SEC
  28  Marquette               =  87.52    7   4   70.68( 214)    0   3  |    0   4  |   87.95   26 |   86.85   35 |   86.94   29 |   78.82   83  BIG EAST
  29  Ole Miss                =  87.34    8   1   72.33( 152)    1   1  |    1   1  |   87.52   30 |   87.59   28 |   86.08   34 |   84.55   38  SEC
  30  Iowa                    =  87.26    6   4   76.47(  56)    0   2  |    1   2  |   87.31   32 |   87.40   29 |   86.82   31 |   84.14   40  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
  31  USC                     =  87.25   10   1   74.85(  84)    0   1  |    0   1  |   87.72   29 |   86.87   34 |   85.98   36 |   85.07   33  BIG TEN
  32  Oklahoma State          =  87.02    8   2   73.57( 116)    0   1  |    1   2  |   87.40   31 |   86.74   36 |   85.91   37 |   82.52   56  BIG 12
  33  TCU                     =  86.97    8   2   72.53( 147)    1   1  |    2   1  |   87.07   33 |   87.06   30 |   86.38   33 |   84.91   35  BIG 12
  34  LSU                     =  86.79   10   0   70.02( 234)    1   0  |    2   0  |   86.97   34 |   87.01   31 |   85.61   40 |   86.56   27  SEC
  35  Baylor                  =  86.71    7   3   73.34( 124)    0   2  |    1   3  |   86.82   35 |   86.91   32 |   85.89   38 |   83.56   48  BIG 12
  36  Tennessee               =  86.71    8   3   78.37(  33)    2   1  |    3   3  |   86.68   36 |   86.89   33 |   86.51   32 |   88.27   21  SEC
  37  Purdue                  =  86.65    6   6   77.99(  37)    0   2  |    1   3  |   86.56   37 |   86.34   38 |   87.56   27 |   83.62   46  BIG TEN
  38  Arkansas                =  86.51    7   3   71.27( 195)    0   3  |    1   3  |   86.42   38 |   86.50   37 |   86.89   30 |   86.88   25  SEC
  39  Cincinnati              =  86.21    9   1   72.18( 157)    0   0  |    0   1  |   86.28   39 |   86.29   39 |   85.71   39 |   85.58   29  BIG 12
  40  Ohio State              =  85.97    6   4   74.95(  82)    1   3  |    1   3  |   85.98   40 |   85.94   40 |   86.02   35 |   83.88   43  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
  41  San Diego State         =  85.75    8   2   74.15(  99)    0   2  |    0   2  |   85.83   42 |   85.79   41 |   85.33   41 |   83.83   44  PAC-12
  42  Saint Mary's            =  85.73    8   3   76.42(  57)    1   1  |    2   2  |   85.88   41 |   85.78   42 |   85.00   44 |   85.02   34  WCC
  43  North Carolina          =  85.20    6   3   73.85( 105)    0   1  |    0   2  |   85.23   44 |   85.18   43 |   85.09   42 |   83.35   49  ACC
  44  Saint Louis             =  85.02    6   4   73.71( 111)    0   0  |    1   1  |   85.37   43 |   84.21   45 |   85.05   43 |   82.53   55  A10
  45  NC State                =  85.01    9   2   69.04( 262)    0   0  |    1   1  |   85.02   45 |   85.05   44 |   84.91   45 |   84.66   37  ACC
  46  Florida State           =  84.03    8   2   67.30( 313)    0   1  |    0   2  |   84.11   48 |   84.13   46 |   83.51   50 |   81.55   61  ACC
  47  SMU                     =  84.03    9   2   66.81( 323)    0   1  |    0   2  |   84.21   47 |   83.41   51 |   84.42   46 |   84.14   41  ACC
  48  Missouri                =  83.75    7   3   66.51( 328)    0   1  |    1   2  |   84.26   46 |   83.24   55 |   82.54   56 |   80.29   72  SEC
  49  Minnesota               =  83.69    7   3   76.96(  52)    0   2  |    2   2  |   83.91   49 |   83.83   47 |   82.50   57 |   81.89   59  BIG TEN
  50  Seton Hall              =  83.69    9   1   69.98( 236)    0   0  |    1   1  |   83.67   50 |   83.65   49 |   83.83   49 |   85.40   30  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
  51  Georgia                 =  83.62    7   3   73.98( 101)    0   1  |    1   2  |   83.60   51 |   83.47   50 |   83.96   47 |   84.73   36  SEC
  52  Wake Forest             =  83.35    8   3   69.35( 251)    0   1  |    0   2  |   83.36   52 |   83.36   52 |   83.35   51 |   80.44   71  ACC
  53  Kentucky                =  83.27    7   3   71.70( 175)    1   2  |    1   2  |   83.20   55 |   83.12   56 |   83.84   48 |   85.17   32  SEC
  54  New Mexico              =  83.18    6   2   69.93( 237)    1   0  |    1   0  |   83.25   53 |   83.30   53 |   82.65   55 |   82.88   54  MOUNTAIN WEST
  55  Pittsburgh              =  83.09   10   1   75.24(  77)    0   1  |    1   1  |   83.16   56 |   83.65   48 |   81.72   64 |   83.96   42  ACC
  56  Xavier                  =  83.03    8   3   70.39( 220)    1   1  |    1   3  |   83.14   57 |   83.26   54 |   82.07   61 |   79.89   78  BIG EAST
  57  Creighton               =  82.96    7   3   80.97(  15)    2   2  |    4   2  |   83.23   54 |   82.49   60 |   82.67   54 |   83.17   52  BIG EAST
  58  VCU                     =  82.73    7   2   70.49( 217)    0   0  |    0   0  |   82.71   59 |   82.72   57 |   82.80   53 |   83.05   53  A10
  59  Wichita State           =  82.59    8   2   74.04( 100)    0   0  |    0   1  |   82.72   58 |   82.52   59 |   82.20   60 |   82.21   58  AMERICAN
  60  Wisconsin               =  82.45    6   4   73.18( 129)    0   0  |    0   3  |   82.40   62 |   82.29   63 |   82.93   52 |   82.38   57  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
  61  Virginia Tech           =  82.43    8   3   71.70( 174)    0   1  |    1   3  |   82.50   61 |   82.61   58 |   81.77   63 |   81.72   60  ACC
  62  Grand Canyon            =  82.41   10   1   70.22( 226)    0   0  |    1   1  |   82.52   60 |   82.37   61 |   82.01   62 |   84.48   39  MOUNTAIN WEST
  63  Notre Dame              =  82.21    9   3   71.62( 179)    0   2  |    1   3  |   82.33   63 |   82.33   62 |   81.47   67 |   81.16   64  ACC
  64  Villanova               =  82.21    7   3   72.93( 137)    1   1  |    1   1  |   82.15   65 |   82.24   64 |   82.38   59 |   83.81   45  BIG EAST
  65  Santa Clara             =  82.13    8   3   73.46( 119)    0   0  |    0   0  |   82.07   66 |   82.09   66 |   82.46   58 |   83.24   50  WCC
  66  DePaul                  =  82.04    8   2   68.81( 273)    0   0  |    1   1  |   82.19   64 |   82.19   65 |   81.13   72 |   80.12   75  BIG EAST
  67  George Washington       =  81.83    8   2   63.58( 363)    0   0  |    0   0  |   82.05   67 |   81.53   69 |   81.47   68 |   77.46   98  A10
  68  Nevada                  =  81.69    7   2   73.04( 135)    0   0  |    1   0  |   81.74   68 |   81.75   67 |   81.35   69 |   81.21   63  MOUNTAIN WEST
  69  South Florida           =  81.67    7   3   68.09( 299)    0   0  |    1   0  |   81.70   69 |   81.63   68 |   81.63   65 |   80.57   69  AMERICAN
  70  Wyoming                 =  81.51    7   3   71.91( 171)    0   0  |    0   1  |   81.69   70 |   81.42   72 |   80.92   73 |   78.01   91  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
  71  High Point              =  81.48   10   0   67.62( 307)    0   0  |    1   0  |   81.55   71 |   81.50   70 |   81.15   71 |   83.20   51  BIG SOUTH
  72  Providence              =  81.39    7   4   72.89( 141)    0   3  |    0   3  |   81.41   72 |   81.44   71 |   81.20   70 |   80.21   73  BIG EAST
  73  UCF                     =  81.16    7   3   70.85( 213)    0   1  |    0   1  |   81.09   73 |   81.10   74 |   81.62   66 |   80.80   67  BIG 12
  74  Murray State            =  80.96   10   1   65.48( 345)    0   0  |    0   1  |   81.06   74 |   81.19   73 |   80.12   83 |   79.31   79  MVC
  75  California              =  80.88    7   3   73.05( 134)    0   2  |    1   3  |   80.94   76 |   80.89   77 |   80.63   77 |   81.21   62  ACC
  76  Boise State             =  80.86    6   3   73.28( 127)    0   1  |    0   1  |   80.84   77 |   81.00   75 |   80.70   75 |   80.20   74  PAC-12
  77  Mississippi State       =  80.78    7   3   72.05( 165)    0   0  |    0   0  |   80.95   75 |   80.94   76 |   79.80   86 |   77.97   92  SEC
  78  Arizona State           =  80.78    8   2   68.29( 293)    0   0  |    0   1  |   80.76   81 |   80.84   79 |   80.74   74 |   80.86   66  BIG 12
  79  Butler                  =  80.77    6   4   70.18( 227)    0   1  |    0   2  |   80.82   78 |   80.88   78 |   80.36   81 |   77.86   93  BIG EAST
  80  Rutgers                 =  80.66    6   3   73.37( 122)    1   2  |    1   2  |   80.77   80 |   80.82   80 |   79.92   84 |   78.01   90  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
  81  Oregon                  =  80.65    4   5   79.08(  28)    0   3  |    0   4  |   80.81   79 |   80.76   81 |   79.82   85 |   76.94  102  BIG TEN
  82  Syracuse                =  80.48    7   2   68.16( 298)    0   2  |    0   2  |   80.73   82 |   79.96   85 |   80.38   80 |   80.54   70  ACC
  83  Colorado                =  80.48    5   4   74.57(  90)    0   0  |    0   1  |   80.49   83 |   80.48   82 |   80.44   79 |   78.27   89  BIG 12
  84  Stanford                =  80.39    7   4   72.45( 151)    0   1  |    0   2  |   80.37   84 |   80.29   83 |   80.68   76 |   79.30   80  ACC
  85  Oregon State            =  80.04   11   0   65.77( 340)    0   0  |    0   0  |   80.26   85 |   80.18   84 |   78.84   92 |   78.98   81  PAC-12
  86  Tulsa                   =  79.92    5   3   71.07( 206)    0   0  |    0   0  |   79.88   86 |   79.90   86 |   80.15   82 |   78.66   84  AMERICAN
  87  Oklahoma                =  79.56    6   4   67.19( 315)    0   0  |    1   0  |   79.34   90 |   79.54   88 |   80.53   78 |   78.94   82  SEC
  88  South Carolina          =  79.41    8   1   67.80( 303)    0   0  |    1   1  |   79.49   88 |   79.42   89 |   79.06   91 |   80.88   65  SEC
  89  Memphis                 =  79.38    7   4   80.41(  21)    2   1  |    2   2  |   79.64   87 |   79.36   90 |   78.29   94 |   79.96   77  AMERICAN
  90  Georgetown              =  79.32    8   2   65.34( 347)    0   2  |    0   2  |   79.33   91 |   79.34   91 |   79.26   89 |   80.58   68  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
  91  Davidson                =  79.29    9   2   69.28( 252)    0   0  |    0   0  |   79.37   89 |   79.20   92 |   79.11   90 |   77.61   96  A10
  92  Washington              =  79.20    6   4   71.49( 185)    0   1  |    0   2  |   79.14   92 |   79.10   93 |   79.65   87 |   79.97   76  BIG TEN
  93  Seattle U               =  78.78    7   3   68.41( 287)    0   0  |    0   0  |   78.39   95 |   79.72   87 |   78.70   93 |   75.28  119  WCC
  94  Clemson                 =  78.69    5   5   70.11( 233)    0   0  |    0   2  |   78.58   94 |   78.58   94 |   79.39   88 |   78.49   88  ACC
  95  Maryland                =  78.41    5   6   77.42(  44)    0   2  |    1   4  |   78.64   93 |   78.14   98 |   77.92   96 |   75.47  115  BIG TEN
  96  George Mason            =  78.26    8   2   62.82( 365)    0   0  |    0   0  |   78.28   98 |   78.29   96 |   78.09   95 |   76.54  105  A10
  97  Wright State            =  78.17    6   3   72.21( 156)    0   0  |    0   0  |   78.36   96 |   78.39   95 |   76.92  104 |   75.28  118  HORIZON
  98  Texas State             =  78.08   11   1   67.34( 312)    0   1  |    0   1  |   78.28   97 |   78.23   97 |   76.96  102 |   76.47  106  PAC-12
  99  Illinois State          =  77.72    4   5   73.68( 113)    0   0  |    0   2  |   77.70   99 |   77.76   99 |   77.74   97 |   74.99  125  MVC
 100  Boston College          =  77.36    9   2   67.10( 318)    0   0  |    0   1  |   77.43  100 |   77.43  100 |   76.92  103 |   77.59   97  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 101  Akron                   =  77.29    4   3   68.83( 271)    0   0  |    0   0  |   77.24  102 |   77.18  103 |   77.71   98 |   76.22  109  MAC
 102  UC Santa Barbara        =  77.08    6   1   67.04( 320)    0   0  |    0   0  |   77.24  101 |   77.19  101 |   76.14  110 |   75.16  121  BIG WEST
 103  Colorado State          =  77.01    8   4   73.41( 120)    0   1  |    0   1  |   76.92  103 |   77.18  102 |   77.08  101 |   78.57   86  PAC-12
 104  McNeese                 =  76.88    5   2   69.06( 259)    0   0  |    0   0  |   76.83  105 |   76.87  105 |   77.10  100 |   78.60   85  SOUTHLAND
 105  Dayton                  =  76.87    5   5   70.23( 224)    0   0  |    0   2  |   76.68  109 |   76.98  104 |   77.48   99 |   75.52  113  A10
 106  Sam Houston             =  76.74    3   5   81.27(  13)    0   1  |    0   2  |   76.86  104 |   76.67  109 |   76.36  107 |   74.66  127  CUSA
 107  UNLV                    =  76.72    6   4   76.16(  62)    0   1  |    0   3  |   76.72  107 |   76.71  106 |   76.71  105 |   77.69   95  MOUNTAIN WEST
 108  Miami (OH)              =  76.71    6   1   68.35( 291)    0   0  |    0   0  |   76.75  106 |   76.71  107 |   76.58  106 |   78.53   87  MAC
 109  St. Bonaventure         =  76.63    8   2   68.79( 275)    0   0  |    0   0  |   76.71  108 |   76.69  108 |   76.17  109 |   76.69  104  A10
 110  UC Irvine               =  76.19    5   3   71.69( 176)    0   0  |    0   0  |   76.16  110 |   76.24  110 |   76.19  108 |   75.42  116  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 111  Rhode Island            =  76.06    8   1   64.41( 358)    0   0  |    0   0  |   76.15  111 |   76.13  111 |   75.56  114 |   76.35  108  A10
 112  Stephen F. Austin       =  75.62    6   2   70.38( 221)    0   0  |    0   1  |   75.59  113 |   75.56  113 |   75.86  111 |   77.82   94  SOUTHLAND
 113  Kansas State            =  75.61    5   6   76.72(  54)    0   2  |    0   4  |   75.66  112 |   75.40  115 |   75.78  112 |   76.18  110  BIG 12
 114  Penn State              =  75.46    7   3   66.61( 327)    0   1  |    0   1  |   75.56  114 |   75.57  112 |   74.78  119 |   75.53  112  BIG TEN
 115  Utah Valley             =  75.30    5   3   70.97( 207)    0   0  |    0   0  |   75.23  115 |   75.44  114 |   75.32  116 |   76.36  107  BIG WEST
 116  UNC Wilmington          =  75.16    8   1   68.86( 270)    0   0  |    0   0  |   75.15  116 |   75.19  116 |   75.10  117 |   77.25   99  CAA
 117  Northwestern            =  75.02    5   5   72.08( 164)    0   1  |    0   1  |   74.88  118 |   75.12  117 |   75.41  115 |   77.01  101  BIG TEN
 118  Belmont                 =  75.01    5   4   71.92( 170)    0   0  |    0   0  |   74.88  119 |   74.91  119 |   75.73  113 |   76.85  103  MVC
 119  Western Kentucky        =  74.97    4   4   76.51(  55)    0   1  |    0   1  |   75.13  117 |   75.03  118 |   74.22  123 |   73.70  134  CUSA
 120  Saint Joseph's          =  74.89    7   2   68.74( 278)    0   0  |    0   0  |   74.88  120 |   74.86  120 |   74.99  118 |   77.01  100  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 121  Charlotte               =  74.56    8   2   69.69( 246)    0   0  |    0   1  |   74.64  121 |   74.64  121 |   74.04  125 |   75.80  111  AMERICAN
 122  Montana State           =  74.28    3   6   79.23(  25)    0   2  |    0   3  |   74.33  122 |   74.49  122 |   73.69  130 |   72.63  152  BIG SKY
 123  Cal State Fullerton     =  74.19    5   3   72.22( 155)    0   1  |    0   2  |   74.32  123 |   73.95  126 |   74.10  124 |   73.20  145  BIG WEST
 124  San Diego               =  74.18    8   3   70.38( 222)    0   0  |    0   1  |   74.28  124 |   74.20  123 |   73.70  129 |   74.24  129  WCC
 125  Florida Atlantic        =  74.15    5   3   71.16( 201)    0   0  |    0   0  |   74.10  126 |   74.10  125 |   74.46  120 |   75.01  123  AMERICAN
 126  Pacific                 =  74.15    5   4   70.14( 230)    0   0  |    0   0  |   74.11  125 |   74.14  124 |   74.31  121 |   74.10  132  WCC
 127  Southern Illinois       =  73.89    4   5   68.90( 269)    0   0  |    0   0  |   73.84  128 |   73.81  129 |   74.27  122 |   71.00  175  MVC
 128  Washington State        =  73.88    3   8   76.16(  63)    0   1  |    0   1  |   73.90  127 |   73.88  127 |   73.79  127 |   70.66  186  PAC-12
 129  North Texas             =  73.81    6   3   70.15( 229)    0   0  |    0   0  |   73.80  129 |   73.84  128 |   73.79  128 |   75.04  122  AMERICAN
 130  Liberty                 =  73.68    4   4   73.37( 121)    0   0  |    0   0  |   73.65  130 |   73.62  130 |   73.88  126 |   73.85  133  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 131  Duquesne                =  73.31    6   3   66.49( 330)    0   0  |    0   0  |   73.27  132 |   73.25  131 |   73.59  132 |   73.60  136  A10
 132  Richmond                =  73.27    6   4   71.24( 198)    0   0  |    0   0  |   73.40  131 |   73.20  132 |   72.83  143 |   73.52  138  A10
 133  UIC                     =  73.16    5   3   66.15( 336)    0   0  |    0   1  |   73.11  133 |   73.08  134 |   73.49  134 |   74.54  128  MVC
 134  Portland State          =  73.12    5   4   75.33(  75)    0   0  |    0   1  |   73.06  137 |   73.17  133 |   73.28  136 |   74.19  131  BIG SKY
 135  Utah                    =  73.06    4   5   70.41( 219)    0   0  |    0   1  |   72.95  138 |   73.04  136 |   73.55  133 |   73.14  147  BIG 12
 136  St. Thomas              =  73.02    5   7   69.12( 257)    0   0  |    0   1  |   73.10  134 |   72.77  140 |   73.15  138 |   70.02  200  SUMMIT
 137  Kennesaw State          =  73.02    6   3   67.35( 311)    0   0  |    0   1  |   73.07  136 |   72.76  141 |   73.30  135 |   73.25  144  CUSA
 138  Hawai'i                 =  73.02    4   3   70.94( 209)    0   0  |    0   0  |   72.89  140 |   72.97  138 |   73.67  131 |   74.23  130  MOUNTAIN WEST
 139  Furman                  =  73.00    7   2   68.44( 285)    0   0  |    0   0  |   73.07  135 |   73.07  135 |   72.58  144 |   73.67  135  SOCON
 140  Arkansas State          =  72.88    8   2   66.37( 333)    0   0  |    0   1  |   72.78  143 |   72.98  137 |   73.11  139 |   75.39  117  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 141  UT Martin               =  72.75    5   4   72.46( 149)    0   0  |    0   0  |   72.85  141 |   72.79  139 |   72.26  151 |   70.89  178  OVC
 142  James Madison           =  72.71    6   4   70.27( 223)    0   0  |    0   0  |   72.83  142 |   72.71  144 |   72.17  155 |   71.58  161  SUN BELT
 143  Tennessee Tech          =  72.67    7   2   70.89( 212)    0   1  |    0   1  |   72.92  139 |   72.69  145 |   71.58  166 |   70.56  187  SOCON
 144  App State               =  72.65    5   4   75.74(  69)    0   0  |    0   1  |   72.73  145 |   72.73  143 |   72.18  154 |   73.55  137  SUN BELT
 145  Marshall                =  72.64    5   5   69.24( 253)    0   0  |    0   2  |   72.74  144 |   72.73  142 |   72.03  158 |   70.35  191  SUN BELT
 146  Fresno State            =  72.56    7   3   67.70( 306)    0   0  |    0   0  |   72.46  148 |   72.48  150 |   73.17  137 |   75.01  124  PAC-12
 147  Rice                    =  72.55    7   3   71.57( 180)    0   0  |    0   0  |   72.57  146 |   72.52  149 |   72.54  146 |   73.49  139  AMERICAN
 148  Towson                  =  72.48    5   4   69.09( 258)    0   0  |    0   0  |   72.44  149 |   72.55  147 |   72.55  145 |   72.01  159  CAA
 149  Fordham                 =  72.47    9   2   65.30( 350)    0   1  |    0   1  |   72.49  147 |   72.52  148 |   72.29  150 |   75.51  114  A10
 150  Yale                    =  72.38    5   5   73.30( 125)    0   0  |    0   1  |   72.28  151 |   72.29  152 |   72.95  140 |   75.18  120  IVY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 151  Siena                   =  72.34    8   3   70.43( 218)    0   1  |    0   2  |   72.27  152 |   72.45  151 |   72.45  147 |   74.71  126  METRO
 152  Central Arkansas        =  72.29    3   4   82.21(  11)    0   1  |    0   4  |   72.39  150 |   72.29  153 |   71.89  161 |   72.90  149  UAC
 153  Kent State              =  72.28    5   3   71.63( 178)    0   0  |    0   0  |   72.01  155 |   72.62  146 |   72.85  141 |   73.32  141  MAC
 154  UAB                     =  72.26    5   5   69.53( 249)    0   0  |    0   0  |   72.17  153 |   72.14  154 |   72.83  142 |   72.76  150  AMERICAN
 155  Valparaiso              =  72.03    4   4   72.29( 153)    0   0  |    1   0  |   72.08  154 |   71.99  155 |   71.89  162 |   72.70  151  MVC
 156  Loyola Marymount        =  71.99    5   6   69.36( 250)    0   0  |    0   0  |   71.96  156 |   71.93  157 |   72.20  153 |   70.71  182  WCC
 157  Pennsylvania            =  71.99    6   4   69.60( 247)    0   1  |    0   1  |   71.94  157 |   71.95  156 |   72.24  152 |   73.11  148  IVY
 158  UT Rio Grande Valley    =  71.92    4   4   72.46( 150)    0   0  |    0   0  |   71.84  159 |   71.83  159 |   72.37  148 |   73.26  143  SOUTHLAND
 159  Texas A&M-Corpus Christ =  71.84    3   5   75.64(  71)    0   0  |    0   1  |   71.80  160 |   71.79  161 |   72.11  156 |   70.88  179  SOUTHLAND
 160  San Francisco           =  71.83    6   4   67.77( 304)    0   0  |    0   0  |   71.78  161 |   71.82  160 |   72.09  157 |   73.29  142  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 161  Toledo                  =  71.79    5   5   72.52( 148)    0   1  |    0   1  |   71.74  162 |   71.84  158 |   71.88  163 |   73.17  146  MAC
 162  Loyola Chicago          =  71.69    5   4   71.14( 203)    0   0  |    0   0  |   71.86  158 |   71.68  163 |   71.02  172 |   69.96  201  A10
 163  William & Mary          =  71.49    4   5   74.34(  97)    0   1  |    0   2  |   71.46  164 |   71.63  164 |   71.35  167 |   72.42  154  CAA
 164  Old Dominion            =  71.44    7   2   67.94( 301)    0   1  |    0   1  |   71.57  163 |   71.58  165 |   70.66  181 |   72.47  153  SUN BELT
 165  Hofstra                 =  71.39    3   7   74.81(  85)    0   0  |    0   2  |   71.11  172 |   71.74  162 |   71.95  159 |   71.92  160  CAA
 166  Cornell                 =  71.38    5   4   67.60( 308)    0   0  |    0   0  |   71.34  165 |   71.20  169 |   71.87  164 |   71.12  172  IVY
 167  Tennessee State         =  71.38    3   4   76.40(  59)    0   0  |    0   2  |   71.33  166 |   71.31  166 |   71.71  165 |   70.38  189  OVC
 168  Northern Iowa           =  71.34    3   7   75.09(  80)    0   2  |    0   2  |   71.13  171 |   71.29  167 |   72.34  149 |   73.44  140  MVC
 169  Idaho                   =  71.28    2   6   72.80( 143)    0   0  |    0   0  |   71.16  170 |   71.19  171 |   71.95  160 |   69.33  211  BIG SKY
 170  South Dakota State      =  71.21    5   4   68.94( 268)    0   0  |    0   0  |   71.25  167 |   71.26  168 |   70.92  176 |   70.97  177  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 171  Charleston              =  71.16    4   4   71.25( 196)    0   0  |    0   0  |   71.20  169 |   71.19  170 |   70.92  177 |   71.43  165  CAA
 172  UT Arlington            =  71.06    4   4   72.23( 154)    0   0  |    0   0  |   71.06  173 |   71.08  172 |   71.06  168 |   72.14  156  UAC
 173  Columbia                =  71.02    7   4   65.62( 342)    0   1  |    0   1  |   71.22  168 |   70.64  177 |   70.83  178 |   71.27  169  IVY
 174  Georgia Tech            =  70.99    7   4   64.10( 360)    0   0  |    0   0  |   70.97  175 |   71.01  174 |   71.05  170 |   72.07  157  ACC
 175  San José State          =  70.97    6   4   68.36( 289)    0   0  |    0   0  |   71.02  174 |   70.84  175 |   70.95  175 |   71.26  170  MOUNTAIN WEST
 176  Bowling Green           =  70.86    5   4   67.16( 316)    0   1  |    0   1  |   70.73  177 |   71.04  173 |   71.05  169 |   71.35  167  MAC
 177  Drake                   =  70.75    5   5   68.17( 296)    0   1  |    0   1  |   70.68  178 |   70.76  176 |   71.00  173 |   70.06  199  MVC
 178  Lamar                   =  70.55    4   5   67.60( 309)    0   0  |    0   0  |   70.80  176 |   70.25  185 |   70.00  189 |   67.72  238  SOUTHLAND
 179  Temple                  =  70.54    3   6   71.39( 188)    0   0  |    0   0  |   70.38  184 |   70.62  178 |   71.03  171 |   70.32  192  AMERICAN
 180  Middle Tennessee        =  70.53    5   4   71.12( 204)    0   1  |    0   1  |   70.46  182 |   70.44  182 |   70.96  174 |   72.42  155  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 181  Ohio                    =  70.51    5   3   69.77( 241)    0   0  |    0   1  |   70.56  179 |   70.56  179 |   70.19  186 |   70.79  181  MAC
 182  Campbell                =  70.48    4   6   73.90( 102)    0   0  |    0   1  |   70.41  183 |   70.46  181 |   70.79  179 |   70.46  188  CAA
 183  Princeton               =  70.46    6   4   72.10( 162)    0   0  |    0   0  |   70.50  181 |   70.53  180 |   70.16  187 |   71.11  173  IVY
 184  Cal State Northridge    =  70.36    3   5   72.82( 142)    0   0  |    0   0  |   70.35  185 |   70.28  184 |   70.59  182 |   70.11  195  BIG WEST
 185  Colgate                 =  70.31    4   5   75.64(  70)    0   1  |    0   1  |   70.53  180 |   69.78  193 |   70.39  185 |   70.08  197  PATRIOT
 186  Louisiana Tech          =  70.30    5   4   69.73( 242)    0   0  |    0   1  |   70.25  186 |   70.34  183 |   70.45  184 |   71.05  174  SUN BELT
 187  New Mexico State        =  70.11    1   8   77.17(  47)    0   1  |    0   3  |   70.02  190 |   69.99  190 |   70.68  180 |   66.80  256  CUSA
 188  Delaware                =  70.10    5   4   72.12( 158)    0   1  |    0   1  |   70.14  187 |   70.08  187 |   69.94  191 |   69.61  206  CUSA
 189  UTEP                    =  70.06    6   3   66.80( 324)    0   0  |    0   0  |   70.11  188 |   70.16  186 |   69.61  195 |   69.64  204  MOUNTAIN WEST
 190  East Tennessee State    =  70.04    5   4   68.46( 284)    0   0  |    0   1  |   70.05  189 |   70.05  188 |   69.99  190 |   71.49  164  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 191  Samford                 =  69.93    4   3   73.00( 136)    0   0  |    0   0  |   69.91  193 |   69.90  191 |   70.01  188 |   71.28  168  SOCON
 192  Massachusetts           =  69.86    5   4   68.53( 282)    0   0  |    0   0  |   69.93  192 |   69.90  192 |   69.48  197 |   70.27  193  MAC
 193  Western Michigan        =  69.85    5   3   68.83( 272)    0   0  |    0   0  |   69.97  191 |   70.04  189 |   68.97  204 |   68.97  217  MAC
 194  Florida International   =  69.54    5   3   67.10( 317)    0   0  |    0   0  |   69.52  195 |   69.54  194 |   69.65  194 |   70.98  176  CUSA
 195  Stony Brook             =  69.53    5   2   66.33( 335)    0   0  |    0   0  |   69.52  194 |   69.53  195 |   69.58  196 |   70.37  190  CAA
 196  Portland                =  69.53    4   5   72.92( 138)    0   0  |    0   0  |   69.49  196 |   69.50  196 |   69.75  192 |   70.83  180  WCC
 197  Northern Illinois       =  69.24    7   3   72.74( 145)    0   0  |    0   1  |   69.46  197 |   69.23  199 |   68.32  221 |   69.61  207  HORIZON
 198  Mercer                  =  69.22    4   6   75.89(  68)    0   1  |    0   1  |   69.21  199 |   69.20  200 |   69.31  198 |   70.70  183  SOCON
 199  Howard                  =  69.21    5   5   68.78( 276)    0   0  |    0   0  |   69.21  200 |   69.23  198 |   69.17  200 |   70.07  198  MEAC
 200  Elon                    =  69.13    4   5   73.36( 123)    0   0  |    0   1  |   69.22  198 |   69.15  201 |   68.71  210 |   68.88  219  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 201  UC San Diego            =  69.08    3   5   72.08( 163)    0   1  |    0   1  |   68.94  203 |   69.06  203 |   69.69  193 |   71.53  163  BIG WEST
 202  Denver                  =  69.03    3   8   73.77( 109)    0   1  |    0   1  |   69.10  201 |   68.96  204 |   68.86  207 |   66.29  264  WCC
 203  Florida Gulf Coast      =  69.02    2   7   74.75(  86)    0   0  |    0   0  |   69.08  202 |   69.07  202 |   68.68  211 |   65.94  270  ATLANTIC SUN
 204  Queens University       =  68.99    5   7   78.40(  32)    0   2  |    0   5  |   68.80  205 |   69.30  197 |   69.26  199 |   71.42  166  ATLANTIC SUN
 205  Radford                 =  68.86    3   6   73.25( 128)    0   0  |    0   1  |   68.88  204 |   68.90  206 |   68.67  212 |   67.06  246  BIG SOUTH
 206  Green Bay               =  68.82    4   6   73.08( 133)    0   0  |    0   2  |   68.79  206 |   68.88  207 |   68.86  208 |   68.77  220  HORIZON
 207  Western Carolina        =  68.75    2   5   76.40(  58)    0   0  |    0   1  |   68.76  207 |   68.76  209 |   68.66  213 |   67.62  242  SOCON
 208  Merrimack               =  68.67    4   7   69.06( 261)    0   1  |    0   1  |   68.60  209 |   68.62  212 |   69.07  202 |   67.58  243  METRO
 209  Pepperdine              =  68.64    5   4   67.41( 310)    0   0  |    0   0  |   68.75  208 |   68.66  210 |   68.15  226 |   67.64  241  WCC
 210  South Alabama           =  68.64    6   5   69.04( 263)    0   0  |    0   1  |   68.53  213 |   68.84  208 |   68.77  209 |   70.70  184  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 211  Buffalo                 =  68.64    2   5   74.50(  93)    0   0  |    0   0  |   68.58  210 |   68.63  211 |   68.95  205 |   68.54  224  MAC
 212  California Baptist      =  68.63    5   5   69.03( 264)    0   0  |    0   0  |   68.04  222 |   68.93  205 |   70.57  183 |   72.04  158  BIG WEST
 213  Troy                    =  68.60    4   6   71.31( 191)    0   0  |    0   2  |   68.54  212 |   68.53  214 |   69.03  203 |   70.17  194  SUN BELT
 214  UC Davis                =  68.57    5   4   65.30( 349)    0   0  |    0   0  |   68.46  216 |   68.49  215 |   69.16  201 |   69.38  209  MOUNTAIN WEST
 215  Cal Poly                =  68.56    2   5   79.11(  27)    0   1  |    0   1  |   68.56  211 |   68.55  213 |   68.57  216 |   69.23  212  BIG WEST
 216  Austin Peay             =  68.50    1   6   74.66(  88)    0   0  |    0   0  |   68.52  214 |   68.45  216 |   68.52  217 |   67.84  235  UAC
 217  La Salle                =  68.37    6   4   68.29( 292)    0   1  |    0   1  |   68.27  218 |   68.29  217 |   68.90  206 |   70.69  185  A10
 218  Eastern Michigan        =  68.35    5   4   69.79( 240)    0   0  |    0   0  |   68.47  215 |   68.15  221 |   68.25  223 |   69.70  202  MAC
 219  American University     =  68.21    5   6   74.18(  98)    0   0  |    0   1  |   68.28  217 |   68.23  218 |   67.87  228 |   69.00  216  PATRIOT
 220  Monmouth                =  68.20    1   9   78.12(  36)    0   1  |    0   3  |   68.21  219 |   68.14  222 |   68.25  224 |   67.02  247  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 221  Youngstown State        =  68.18    5   4   72.11( 159)    0   0  |    0   2  |   68.12  221 |   68.20  219 |   68.41  219 |   71.53  162  HORIZON
 222  Boston University       =  68.13    6   4   69.55( 248)    0   0  |    0   0  |   68.19  220 |   68.17  220 |   67.82  231 |   69.63  205  PATRIOT
 223  Utah Tech               =  68.00    2   6   79.19(  26)    0   1  |    0   1  |   67.87  224 |   67.96  226 |   68.64  214 |   69.19  213  BIG SKY
 224  Tarleton State          =  67.96    3   4   73.84( 107)    0   0  |    0   1  |   67.86  225 |   68.05  224 |   68.22  225 |   69.47  208  UAC
 225  Harvard                 =  67.90    1   8   71.92( 169)    0   1  |    0   1  |   67.84  226 |   67.78  229 |   68.37  220 |   66.08  267  IVY
 226  UMass Lowell            =  67.85    6   5   71.49( 184)    0   0  |    0   1  |   67.95  223 |   67.95  227 |   67.22  238 |   67.65  240  AM. EAST
 227  Eastern Washington      =  67.80    1   8   80.02(  23)    0   0  |    0   0  |   67.68  229 |   68.02  225 |   67.95  227 |   68.96  218  BIG SKY
 228  Montana                 =  67.72    2   6   77.78(  40)    0   1  |    0   1  |   67.52  235 |   68.13  223 |   67.85  229 |   69.13  214  BIG SKY
 229  North Dakota State      =  67.70    2  10   74.47(  94)    0   0  |    0   1  |   67.54  234 |   67.57  234 |   68.61  215 |   67.69  239  SUMMIT
 230  Drexel                  =  67.68    4   5   69.99( 235)    0   1  |    0   1  |   67.67  230 |   67.67  231 |   67.77  232 |   69.11  215  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 231  Bethune-Cookman         =  67.65    0   9   83.73(   8)    0   2  |    0   3  |   67.75  228 |   67.69  230 |   67.10  241 |   63.52  301  SWAC
 232  Chattanooga             =  67.64    4   4   68.80( 274)    0   1  |    0   1  |   67.78  227 |   67.80  228 |   66.72  250 |   66.01  269  SOCON
 233  Tulane                  =  67.64    4   6   66.71( 325)    0   0  |    0   0  |   67.62  231 |   67.58  233 |   67.83  230 |   66.20  265  AMERICAN
 234  Bradley                 =  67.57    2   7   69.84( 239)    0   0  |    0   0  |   67.46  237 |   67.45  236 |   68.25  222 |   68.43  226  MVC
 235  Long Beach State        =  67.56    4   7   75.57(  73)    0   1  |    0   1  |   67.54  233 |   67.56  235 |   67.66  234 |   69.38  210  BIG WEST
 236  Evansville              =  67.51    5   4   69.70( 245)    0   0  |    0   1  |   67.56  232 |   67.43  237 |   67.42  236 |   67.89  234  MVC
 237  Oral Roberts            =  67.49    3   4   77.33(  45)    0   0  |    0   2  |   67.50  236 |   67.58  232 |   67.32  237 |   67.81  236  SUMMIT
 238  Jacksonville State      =  67.32    4   6   69.72( 244)    0   1  |    0   1  |   67.27  240 |   67.33  238 |   67.51  235 |   68.46  225  CUSA
 239  Northeastern            =  67.26    4   7   73.88( 103)    0   1  |    0   1  |   67.27  239 |   67.27  239 |   67.17  239 |   66.99  249  CAA
 240  Houston Christian       =  67.22    5   3   64.99( 354)    0   0  |    0   0  |   67.27  238 |   67.23  240 |   66.96  244 |   66.86  252  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 241  Indiana State           =  67.16    3   5   66.49( 329)    0   0  |    0   0  |   67.08  241 |   67.07  241 |   67.67  233 |   66.81  255  MVC
 242  Northern Colorado       =  67.16    3   5   72.10( 161)    0   1  |    0   1  |   66.89  246 |   67.06  242 |   68.46  218 |   71.21  171  BIG SKY
 243  Lipscomb                =  66.94    3   7   75.90(  67)    0   0  |    0   4  |   66.92  245 |   66.89  246 |   67.10  240 |   68.18  229  ATLANTIC SUN
 244  UC Riverside            =  66.93    2   5   72.71( 146)    0   0  |    0   0  |   66.95  244 |   66.99  243 |   66.75  247 |   66.49  259  BIG WEST
 245  Northern Arizona        =  66.93    2   6   78.14(  35)    0   1  |    0   1  |   67.02  242 |   66.95  245 |   66.48  254 |   65.01  283  BIG SKY
 246  Georgia State           =  66.89    3   7   68.21( 295)    0   0  |    0   0  |   66.96  243 |   66.97  244 |   66.44  258 |   62.68  314  SUN BELT
 247  Charleston Southern     =  66.77    4   6   69.22( 254)    0   0  |    0   0  |   66.74  247 |   66.74  249 |   66.94  245 |   66.83  253  BIG SOUTH
 248  Georgia Southern        =  66.68    4   7   69.16( 256)    0   0  |    0   0  |   66.60  248 |   66.67  250 |   67.08  242 |   66.83  254  SUN BELT
 249  Vermont                 =  66.62    3   9   70.95( 208)    0   1  |    0   1  |   66.59  249 |   66.63  251 |   66.75  248 |   64.93  286  AM. EAST
 250  East Carolina           =  66.57    4   6   65.68( 341)    0   0  |    0   0  |   66.59  250 |   66.59  252 |   66.45  257 |   65.22  281  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 251  Milwaukee               =  66.55    1   9   80.88(  16)    0   1  |    0   3  |   66.55  251 |   66.77  248 |   66.14  264 |   64.95  285  HORIZON
 252  Longwood                =  66.53    5   4   69.21( 255)    0   0  |    0   0  |   66.51  252 |   66.52  253 |   66.64  251 |   68.66  222  BIG SOUTH
 253  Bellarmine              =  66.47    5   6   74.50(  92)    0   2  |    0   2  |   66.46  253 |   66.48  254 |   66.53  253 |   68.75  221  ATLANTIC SUN
 254  Idaho State             =  66.46    2   7   76.21(  61)    0   1  |    0   1  |   66.33  255 |   66.78  247 |   66.46  256 |   66.40  262  BIG SKY
 255  Southern Miss           =  66.35    4   7   71.28( 192)    0   1  |    0   1  |   66.33  254 |   66.32  255 |   66.47  255 |   67.58  244  SUN BELT
 256  UNC Asheville           =  66.30    3   7   72.01( 166)    0   0  |    0   1  |   66.19  256 |   66.17  259 |   66.99  243 |   66.43  260  BIG SOUTH
 257  North Dakota            =  66.24    5   5   70.13( 231)    0   0  |    0   1  |   66.15  258 |   66.25  256 |   66.62  252 |   68.20  228  SUMMIT
 258  Abilene Christian       =  66.08    3   4   71.08( 205)    0   0  |    0   0  |   66.04  259 |   66.03  261 |   66.35  260 |   67.96  233  UAC
 259  North Carolina A&T      =  66.07    4   3   63.30( 364)    0   0  |    0   0  |   66.17  257 |   65.83  264 |   66.10  265 |   65.31  279  CAA
 260  Oakland                 =  66.05    1  11   84.20(   6)    0   2  |    0   5  |   65.86  260 |   66.11  260 |   66.75  249 |   68.05  231  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 261  Winthrop                =  65.85    1   8   67.95( 300)    0   1  |    0   1  |   65.68  263 |   65.68  267 |   66.88  246 |   64.87  288  BIG SOUTH
 262  Missouri State          =  65.81    2   4   68.97( 267)    0   0  |    0   0  |   65.59  267 |   66.19  258 |   66.05  266 |   68.18  230  CUSA
 263  South Dakota            =  65.78    4   7   68.98( 266)    0   1  |    0   1  |   65.66  264 |   65.84  263 |   66.18  263 |   65.54  276  SUMMIT
 264  Wofford                 =  65.76    3   7   71.85( 172)    0   0  |    0   2  |   65.66  265 |   65.74  265 |   66.22  262 |   66.38  263  SOCON
 265  Central Michigan        =  65.71    3   6   73.70( 112)    0   0  |    0   0  |   65.74  261 |   65.87  262 |   65.29  279 |   66.95  251  MAC
 266  Northwestern State      =  65.65    2   6   77.13(  50)    0   0  |    0   1  |   65.61  266 |   65.59  268 |   65.94  267 |   65.49  277  SOUTHLAND
 267  Cal State Bakersfield   =  65.60    4   4   68.37( 288)    0   0  |    0   0  |   65.72  262 |   65.71  266 |   64.89  284 |   64.22  293  BIG WEST
 268  Sacramento State        =  65.53    0   6   77.13(  48)    0   0  |    0   0  |   65.51  268 |   65.50  269 |   65.63  271 |   63.76  298  BIG WEST
 269  Northern Kentucky       =  65.52    5   5   68.41( 286)    0   1  |    0   2  |   65.04  273 |   66.20  257 |   66.34  261 |   70.10  196  HORIZON
 270  Dartmouth               =  65.38    2   5   67.87( 302)    0   0  |    0   0  |   65.33  269 |   65.37  270 |   65.62  272 |   64.09  294  IVY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 271  Weber State             =  65.35    3   7   73.77( 110)    0   1  |    0   1  |   65.12  272 |   65.29  272 |   66.44  259 |   68.39  227  BIG SKY
 272  Presbyterian            =  65.23    2   7   74.56(  91)    0   0  |    0   1  |   65.18  270 |   65.15  274 |   65.56  274 |   65.09  282  BIG SOUTH
 273  Marist                  =  65.19    3   6   65.44( 346)    0   0  |    0   0  |   65.12  271 |   65.06  276 |   65.77  268 |   65.59  273  METRO
 274  Quinnipiac              =  65.12    2   7   68.24( 294)    0   1  |    0   1  |   65.03  274 |   65.10  275 |   65.58  273 |   64.60  290  METRO
 275  Omaha                   =  65.06    3   6   74.97(  81)    0   3  |    0   3  |   64.85  277 |   65.29  271 |   65.54  275 |   67.00  248  SUMMIT
 276  SIU Edwardsville        =  65.00    3   6   70.22( 225)    0   1  |    0   2  |   64.99  275 |   64.82  279 |   65.40  276 |   65.56  275  OVC
 277  Iona                    =  64.99    5   6   65.59( 344)    0   1  |    0   1  |   64.94  276 |   65.00  277 |   65.19  280 |   66.16  266  METRO
 278  Fairfield               =  64.98    6   4   65.80( 338)    0   0  |    0   0  |   64.74  279 |   65.16  273 |   65.64  270 |   68.57  223  METRO
 279  Grambling               =  64.73    3   5   73.48( 117)    0   1  |    0   1  |   64.76  278 |   64.74  281 |   64.64  285 |   65.68  271  SWAC
 280  Coastal Carolina        =  64.70    4   6   70.63( 215)    0   1  |    0   2  |   64.47  282 |   64.85  278 |   65.38  278 |   66.96  250  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 281  SE Louisiana            =  64.69    5   6   76.97(  51)    0   1  |    0   3  |   64.55  280 |   64.76  280 |   65.17  281 |   69.67  203  SOUTHLAND
 282  Robert Morris           =  64.69    1   9   74.70(  87)    0   0  |    0   1  |   64.53  281 |   64.52  283 |   65.67  269 |   66.59  257  HORIZON
 283  LSU New Orleans         =  64.48    1   7   73.85( 106)    0   2  |    0   3  |   64.33  288 |   64.33  285 |   65.40  277 |   65.56  274  SOUTHLAND
 284  Purdue Fort Wayne       =  64.44    4   5   66.90( 322)    0   0  |    0   0  |   64.38  286 |   64.54  282 |   64.49  287 |   66.58  258  HORIZON
 285  Lindenwood              =  64.40    1   7   73.18( 130)    0   1  |    0   2  |   64.43  283 |   63.96  290 |   65.09  282 |   63.48  303  OVC
 286  IU Indianapolis         =  64.40    5   5   68.17( 297)    0   0  |    0   0  |   64.41  284 |   64.44  284 |   64.24  292 |   65.67  272  HORIZON
 287  Ball State              =  64.37    2   6   72.11( 160)    0   0  |    0   2  |   64.36  287 |   64.29  286 |   64.55  286 |   64.00  295  MAC
 288  Long Island University  =  64.23    1  10   75.56(  74)    0   0  |    0   1  |   64.20  290 |   64.18  288 |   64.47  288 |   64.97  284  NEC
 289  Jacksonville            =  64.17    1   8   78.41(  31)    0   2  |    0   2  |   64.10  292 |   64.18  287 |   64.42  289 |   62.04  320  ATLANTIC SUN
 290  Lehigh                  =  64.15    4   5   66.48( 331)    0   0  |    0   1  |   64.41  285 |   63.49  296 |   64.26  291 |   64.68  289  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 291  East Texas A&M          =  64.12    3   6   77.32(  46)    0   0  |    0   0  |   64.23  289 |   64.04  289 |   63.77  298 |   67.72  237  SOUTHLAND
 292  Eastern Kentucky        =  63.95    1   6   74.37(  96)    0   0  |    0   1  |   64.14  291 |   63.59  295 |   63.83  297 |   63.72  299  UAC
 293  Incarnate Word          =  63.95    0  10   78.70(  29)    0   1  |    0   2  |   63.80  295 |   63.73  292 |   64.96  283 |   62.93  313  SOUTHLAND
 294  Lafayette               =  63.91    3   7   68.49( 283)    0   0  |    0   0  |   63.93  293 |   63.92  291 |   63.85  296 |   61.76  326  PATRIOT
 295  Southeast Missouri Stat =  63.84    1   8   75.62(  72)    0   0  |    0   1  |   63.82  294 |   63.72  293 |   64.10  294 |   64.22  292  OVC
 296  Kansas City             =  63.53    5   6   67.30( 314)    0   0  |    0   0  |   63.66  296 |   63.61  294 |   62.76  308 |   61.44  334  SUMMIT
 297  Louisiana               =  63.41    1   6   73.14( 132)    0   0  |    0   1  |   63.39  297 |   63.33  298 |   63.64  299 |   62.34  316  SUN BELT
 298  Little Rock             =  63.34    2   6   71.63( 177)    0   0  |    0   0  |   63.34  298 |   63.38  297 |   63.27  300 |   63.01  312  UAC
 299  UMBC                    =  63.30    4   7   71.47( 186)    0   0  |    0   2  |   63.14  300 |   63.13  301 |   64.28  290 |   67.31  245  AM. EAST
 300  UNC Greensboro          =  63.24    2   7   71.28( 193)    0   0  |    0   1  |   63.26  299 |   63.25  299 |   63.11  306 |   62.14  318  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 301  Nicholls                =  63.07    1   9   72.92( 139)    0   0  |    0   1  |   63.04  301 |   63.04  302 |   63.26  301 |   63.79  297  SOUTHLAND
 302  Saint Peter's           =  63.00    2   7   68.75( 277)    0   0  |    0   1  |   62.83  304 |   62.78  305 |   64.17  293 |   63.79  296  METRO
 303  Brown                   =  62.91    3   8   65.62( 343)    0   0  |    0   0  |   62.86  303 |   62.88  304 |   63.18  304 |   61.76  325  IVY
 304  Prairie View A&M        =  62.88    0   8   83.63(   9)    0   1  |    0   4  |   62.93  302 |   62.88  303 |   62.68  309 |   61.42  335  SWAC
 305  Southern Utah           =  62.78    0   9   76.29(  60)    0   1  |    0   1  |   62.70  307 |   62.74  308 |   63.21  302 |   61.91  322  BIG SKY
 306  Sacred Heart            =  62.78    3   6   66.36( 334)    0   0  |    0   0  |   62.70  306 |   62.75  306 |   63.15  305 |   63.22  308  METRO
 307  Central Connecticut     =  62.73    4   4   68.36( 290)    0   0  |    0   0  |   62.41  309 |   63.22  300 |   63.19  303 |   66.05  268  NEC
 308  Wagner                  =  62.71    0   8   88.45(   2)    0   3  |    0   4  |   62.72  305 |   62.57  311 |   62.90  307 |   63.27  306  NEC
 309  Alabama A&M             =  62.69    3   4   68.59( 280)    0   0  |    0   0  |   62.69  308 |   62.75  307 |   62.63  311 |   63.48  302  SWAC
 310  Navy                    =  62.51    4   6   65.80( 339)    0   0  |    0   0  |   62.10  312 |   62.69  309 |   63.90  295 |   68.04  232  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 311  Mercyhurst              =  62.22    4   6   71.20( 199)    0   1  |    0   2  |   62.18  310 |   62.11  313 |   62.61  312 |   65.27  280  NEC
 312  Fairleigh Dickinson     =  62.21    5   4   71.45( 187)    0   1  |    0   1  |   61.95  314 |   62.62  310 |   62.56  313 |   66.42  261  NEC
 313  Stetson                 =  62.15    0   7   86.68(   3)    0   3  |    0   3  |   62.16  311 |   62.10  314 |   62.22  315 |   62.18  317  ATLANTIC SUN
 314  Air Force               =  61.89    5   5   66.63( 326)    0   0  |    0   0  |   61.90  315 |   61.88  316 |   61.85  321 |   63.62  300  MOUNTAIN WEST
 315  New Hampshire           =  61.87    5   6   68.70( 279)    0   0  |    0   2  |   61.97  313 |   61.93  315 |   61.34  325 |   63.14  310  AM. EAST
 316  The Citadel             =  61.87    3   6   71.27( 194)    0   0  |    0   0  |   61.86  316 |   61.85  317 |   61.92  318 |   61.76  324  SOCON
 317  Morehead State          =  61.76    2   7   70.90( 211)    0   1  |    0   1  |   61.63  320 |   61.64  320 |   62.53  314 |   63.08  311  OVC
 318  North Alabama           =  61.72    2   5   77.85(  38)    0   1  |    0   1  |   61.84  317 |   61.82  318 |   61.07  329 |   62.55  315  UAC
 319  Cleveland State         =  61.65    3   5   71.53( 182)    0   0  |    0   1  |   61.29  324 |   62.32  312 |   61.91  319 |   64.40  291  HORIZON
 320  Le Moyne                =  61.64    2   8   71.53( 183)    0   1  |    0   2  |   61.62  321 |   61.49  323 |   62.02  316 |   61.56  329  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 321  Bryant                  =  61.60    3   8   72.00( 167)    0   0  |    0   0  |   61.67  318 |   61.71  319 |   61.13  327 |   61.55  330  AM. EAST
 322  Hampton                 =  61.60    0   9   73.80( 108)    0   0  |    0   0  |   61.56  322 |   61.57  322 |   61.84  322 |   61.48  332  CAA
 323  Chicago State           =  61.59    4   8   76.01(  65)    0   1  |    0   2  |   61.67  319 |   61.18  326 |   62.02  317 |   64.91  287  NEC
 324  Southern                =  61.46    0   8   88.60(   1)    0   3  |    0   6  |   61.36  323 |   61.47  324 |   61.87  320 |   63.43  304  SWAC
 325  North Florida           =  61.15    3   5   71.35( 190)    0   2  |    0   2  |   61.17  326 |   61.16  327 |   61.05  330 |   63.17  309  ATLANTIC SUN
 326  West Florida            =  61.15    1   7   71.95( 168)    0   0  |    0   1  |   61.21  325 |   61.19  325 |   60.81  332 |   59.20  348  ATLANTIC SUN
 327  Detroit Mercy           =  61.07    1   8   73.88( 104)    0   1  |    0   2  |   60.47  333 |   61.60  321 |   62.64  310 |   65.31  278  HORIZON
 328  Bucknell                =  60.93    3   9   72.90( 140)    0   1  |    0   1  |   60.86  327 |   60.78  328 |   61.51  324 |   63.39  305  PATRIOT
 329  South Carolina Upstate  =  60.81    3   7   65.02( 353)    0   0  |    0   0  |   60.63  330 |   60.67  331 |   61.80  323 |   61.53  331  BIG SOUTH
 330  Maine                   =  60.70    4   8   69.06( 260)    0   0  |    0   0  |   60.73  329 |   60.72  329 |   60.56  334 |   61.65  327  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 331  West Georgia            =  60.69    1   6   70.17( 228)    0   0  |    0   0  |   60.53  332 |   60.71  330 |   61.33  326 |   61.31  338  UAC
 332  VMI                     =  60.45    4   5   64.46( 357)    0   0  |    0   1  |   60.59  331 |   60.46  332 |   59.85  340 |   58.76  349  SOCON
 333  Stonehill               =  60.42    2   6   74.38(  95)    0   1  |    0   1  |   60.30  337 |   60.42  333 |   60.93  331 |   62.00  321  NEC
 334  Manhattan               =  60.41    4   7   65.31( 348)    0   1  |    0   1  |   60.39  335 |   60.09  339 |   61.10  328 |   61.40  336  METRO
 335  UTSA                    =  60.39    4   7   67.74( 305)    0   0  |    0   1  |   60.81  328 |   59.64  341 |   59.96  339 |   62.11  319  AMERICAN
 336  Army                    =  60.36    4   7   64.89( 355)    0   1  |    0   1  |   60.40  334 |   60.16  338 |   60.58  333 |   61.00  339  PATRIOT
 337  New Haven               =  60.30    3   6   67.00( 321)    0   0  |    0   0  |   60.32  336 |   60.21  336 |   60.34  336 |   61.62  328  NEC
 338  Alabama State           =  60.27    1   6   82.26(  10)    0   1  |    0   2  |   60.30  338 |   60.26  334 |   60.16  337 |   63.24  307  SWAC
 339  Binghamton              =  60.16    5   5   66.07( 337)    0   0  |    0   0  |   60.23  339 |   60.22  335 |   59.73  341 |   61.33  337  AM. EAST
 340  Southern Indiana        =  59.94    1   8   69.93( 238)    0   1  |    0   1  |   59.93  340 |   59.93  340 |   59.97  338 |   58.24  352  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 341  Mount St. Mary's        =  59.72    3   7   64.36( 359)    0   0  |    0   0  |   59.34  341 |   60.20  337 |   60.46  335 |   61.86  323  METRO
 342  Norfolk State           =  58.97    1   9   74.63(  89)    0   0  |    0   1  |   58.72  345 |   59.20  342 |   59.63  342 |   60.43  342  MEAC
 343  Niagara                 =  58.92    4   6   64.84( 356)    0   2  |    0   2  |   58.83  343 |   58.88  344 |   59.41  343 |   60.59  341  METRO
 344  North Carolina Central  =  58.88    0   9   73.58( 115)    0   0  |    0   0  |   58.92  342 |   58.92  343 |   58.59  349 |   55.19  361  MEAC
 345  Texas Southern          =  58.76    0   8   80.65(  17)    0   0  |    0   2  |   58.70  346 |   58.73  345 |   59.08  345 |   59.38  346  SWAC
 346  UAlbany                 =  58.73    3   8   65.10( 351)    0   0  |    0   0  |   58.69  347 |   58.62  347 |   59.12  344 |   59.81  344  AM. EAST
 347  South Carolina State    =  58.70    3   7   68.56( 281)    0   0  |    0   0  |   58.73  344 |   58.68  346 |   58.60  348 |   59.26  347  MEAC
 348  UL Monroe               =  58.17    0  10   78.34(  34)    0   1  |    0   3  |   58.33  348 |   57.94  351 |   57.91  352 |   55.36  360  SUN BELT
 349  Delaware State          =  58.15    2   7   65.05( 352)    0   0  |    0   0  |   58.18  349 |   58.19  348 |   57.93  351 |   55.65  359  MEAC
 350  Eastern Illinois        =  58.11    0  10   80.65(  18)    0   3  |    0   4  |   58.05  351 |   58.01  350 |   58.58  350 |   58.69  350  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 351  Jackson State           =  57.98    2   7   83.74(   7)    0   2  |    0   4  |   58.08  350 |   58.03  349 |   57.47  354 |   61.47  333  SWAC
 352  NJIT                    =  57.87    3  10   71.15( 202)    0   0  |    0   1  |   57.68  352 |   57.77  353 |   58.90  346 |   60.95  340  AM. EAST
 353  Loyola Maryland         =  57.85    1   7   70.90( 210)    0   1  |    0   1  |   57.68  353 |   57.82  352 |   58.61  347 |   59.42  345  PATRIOT
 354  Coppin State            =  57.16    1   9   77.68(  41)    0   0  |    0   0  |   57.22  354 |   57.28  354 |   56.70  356 |   54.77  362  MEAC
 355  Western Illinois        =  57.15    1  10   69.03( 265)    0   1  |    0   2  |   57.21  355 |   57.12  355 |   56.96  355 |   53.48  364  OVC
 356  Mississippi Valley Stat =  56.62    0   9   86.58(   4)    0   2  |    0   3  |   56.70  356 |   56.77  357 |   55.99  359 |   50.64  365  SWAC
 357  Holy Cross              =  56.59    1   9   67.08( 319)    0   0  |    0   0  |   56.42  358 |   56.47  358 |   57.54  353 |   57.66  354  PATRIOT
 358  Maryland Eastern Shore  =  56.58    0  11   77.44(  43)    0   0  |    0   0  |   56.53  357 |   56.86  356 |   56.22  357 |   56.68  357  MEAC
 359  Gardner-Webb            =  56.10    1   7   72.74( 144)    0   2  |    0   2  |   56.11  359 |   56.14  359 |   56.01  358 |   54.53  363  BIG SOUTH
 360  Morgan State            =  55.55    2   7   63.73( 362)    0   0  |    0   0  |   55.41  360 |   55.76  360 |   55.74  360 |   56.98  356  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.89]                                               [  3.87]       [  3.88]       [  4.01]       [  3.05]
 361  Canisius                =  54.85    3   7   63.95( 361)    0   0  |    0   0  |   54.65  362 |   54.84  361 |   55.73  361 |   58.43  351  METRO
 362  Rider                   =  54.83    2  10   71.25( 197)    0   2  |    0   2  |   54.70  361 |   54.74  362 |   55.58  362 |   57.49  355  METRO
 363  Florida A&M             =  53.14    0   9   71.36( 189)    0   0  |    0   1  |   52.91  363 |   52.88  363 |   54.62  363 |   57.66  353  SWAC
 364  Alcorn State            =  51.00    0  10   80.52(  19)    0   1  |    0   3  |   50.66  364 |   51.46  364 |   51.61  364 |   56.07  358  SWAC
 365  Arkansas-Pine Bluff     =  47.67    0  11   86.11(   5)    0   2  |    0   7  |   47.01  365 |   48.56  365 |   48.84  365 |   59.89  343  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  BIG 12                      86.38     16   Houston
   2  SEC                         86.29     16   Vanderbilt
   3  BIG TEN                     85.31     18   Illinois
   4  BIG EAST                    84.28     11   St. John's
   5  ACC                         83.58     18   Duke
   6  PAC-12                      81.39      9   Utah State
   7  A10                         76.48     14   Saint Louis
   8  MOUNTAIN WEST               75.00     10   New Mexico
   9  WCC                         74.60     10   Saint Mary's
  10  AMERICAN                    73.54     13   Wichita State
  11  MVC                         72.46     11   Murray State
  12  CUSA                        71.18     10   Sam Houston
  13  MAC                         70.52     12   Akron
  14  BIG WEST                    70.42     12   UC Santa Barbara
  15  CAA                         69.36     13   UNC Wilmington
  16  IVY                         69.18      8   Yale
  17  SOUTHLAND                   68.33     12   McNeese
  18  SUN BELT                    68.29     14   Arkansas State
  19  BIG SKY                     68.26     11   Montana State
  20  SOCON                       67.51     11   Furman
  21  SUMMIT                      67.50      8   St. Thomas
  22  HORIZON                     66.56     12   Wright State
  23  BIG SOUTH                   66.44      9   High Point
  24  UAC                         66.18      9   Central Arkansas
  25  ATLANTIC SUN                65.01      8   Florida Gulf Coast
  26  OVC                         63.81      9   UT Martin
  27  PATRIOT                     63.30     10   Colgate
  28  METRO                       62.75     13   Siena
  29  AM. EAST                    62.08      9   UMass Lowell
  30  NEC                         62.01      9   Long Island University
  31  MEAC                        59.15      8   Howard
  32  SWAC                        58.74     12   Bethune-Cookman
```
