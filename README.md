# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- [OLRE, Brady West's NCAA tournament rating (expected tournament wins), revived](docs/OLRE.md)
- [Injury adjustment: a team's rating without a player, from the player ratings](docs/INJURY.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-23. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 23 Wednesday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.82 = 8.8 points. The chance of winning is about
NORMDIST(margin / 11.4): favoured by 8.8, the home team wins 78% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
   1  Illinois                = 103.70   11   1   76.01(  53)    2   1  |    3   1  |  104.26    1 |  103.61    1 |  101.46    1 |   95.06    3  BIG TEN
   2  Houston                 =  96.09   12   1   77.74(  31)    2   1  |    3   1  |   96.32    2 |   96.30    2 |   94.70    4 |   95.09    2  BIG 12
   3  Duke                    =  95.70   11   2   76.22(  46)    3   2  |    3   2  |   95.88    3 |   95.34    4 |   95.64    2 |   95.62    1  ACC
   4  Vanderbilt              =  95.32   13   0   68.80( 283)    0   0  |    1   0  |   95.52    4 |   95.52    3 |   94.09    5 |   92.95    7  SEC
   5  Arizona                 =  95.18   11   2   80.01(  18)    2   2  |    4   2  |   95.22    5 |   95.08    5 |   95.19    3 |   94.79    4  BIG 12
   6  UCLA                    =  93.91   12   1   71.89( 173)    2   0  |    2   1  |   94.24    6 |   93.73    7 |   92.87    7 |   89.40   17  BIG TEN
   7  Utah State              =  93.89   11   2   72.54( 151)    2   0  |    3   0  |   94.14    7 |   93.96    6 |   92.70    8 |   87.74   22  PAC-12
   8  Miami                   =  93.41   11   3   68.27( 300)    1   2  |    3   3  |   93.67    9 |   93.22    9 |   92.69    9 |   86.95   26  ACC
   9  Kansas                  =  93.41   11   2   78.35(  28)    0   2  |    3   2  |   93.69    8 |   93.45    8 |   92.11   11 |   90.61   11  BIG 12
  10  Florida                 =  92.83   11   2   77.37(  35)    1   2  |    3   2  |   92.83   10 |   92.80   10 |   92.89    6 |   93.99    5  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
  11  Nebraska                =  92.52   12   1   71.67( 182)    0   0  |    1   1  |   92.57   12 |   92.61   11 |   92.13   10 |   89.66   13  BIG TEN
  12  Texas                   =  92.39   13   0   68.77( 286)    1   0  |    4   0  |   92.68   11 |   92.17   14 |   91.52   14 |   91.17    9  SEC
  13  St. John's              =  92.35   12   2   76.89(  40)    2   0  |    3   2  |   92.56   13 |   92.26   13 |   91.62   12 |   91.48    8  BIG EAST
  14  UConn                   =  92.23    9   4   78.47(  27)    2   4  |    3   4  |   92.39   14 |   92.30   12 |   91.42   15 |   89.63   14  BIG EAST
  15  Virginia                =  91.90   12   1   73.32( 122)    1   0  |    3   1  |   92.03   15 |   91.91   15 |   91.35   16 |   90.42   12  ACC
  16  BYU                     =  91.62   11   3   74.26(  93)    0   2  |    1   3  |   91.69   16 |   91.68   16 |   91.25   18 |   86.35   33  BIG 12
  17  Michigan State          =  91.29   12   1   74.24(  94)    2   0  |    4   1  |   91.28   17 |   91.32   17 |   91.29   17 |   93.13    6  BIG TEN
  18  Iowa State              =  91.01   10   3   70.93( 208)    0   1  |    3   2  |   90.91   20 |   90.94   18 |   91.55   13 |   89.46   16  BIG 12
  19  Gonzaga                 =  90.89    6   5   82.04(  13)    0   3  |    2   5  |   91.10   18 |   90.69   20 |   90.39   20 |   86.47   32  PAC-12
  20  Texas Tech              =  90.84    9   3   74.32(  91)    1   2  |    2   3  |   91.04   19 |   90.92   19 |   89.82   22 |   87.96   21  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
  21  Indiana                 =  90.48   14   0   72.41( 158)    0   0  |    4   0  |   90.66   21 |   90.34   21 |   89.98   21 |   90.99   10  BIG TEN
  22  Michigan                =  89.72    8   5   78.17(  29)    0   2  |    2   3  |   89.40   27 |   90.03   22 |   90.52   19 |   89.15   18  BIG TEN
  23  Ole Miss                =  89.71   12   1   70.58( 219)    1   1  |    2   1  |   89.90   22 |   89.93   23 |   88.48   24 |   86.57   30  SEC
  24  LSU                     =  89.56   13   0   71.68( 181)    2   0  |    3   0  |   89.83   23 |   89.58   24 |   88.32   25 |   89.59   15  SEC
  25  USC                     =  89.24   13   1   73.90( 105)    1   1  |    1   1  |   89.66   24 |   89.13   25 |   87.69   30 |   86.88   27  BIG TEN
  26  West Virginia           =  89.21   12   2   72.50( 154)    0   2  |    1   2  |   89.53   25 |   89.05   26 |   88.18   27 |   86.79   28  BIG 12
  27  Marquette               =  89.07   10   4   74.08( 100)    0   2  |    0   3  |   89.48   26 |   88.70   28 |   87.98   28 |   81.34   65  BIG EAST
  28  Alabama                 =  88.54    8   5   82.48(   9)    1   3  |    1   5  |   88.55   29 |   88.71   27 |   88.19   26 |   87.45   24  SEC
  29  Texas A&M               =  88.40   12   1   68.46( 294)    0   0  |    3   0  |   88.80   28 |   88.05   29 |   87.36   33 |   87.47   23  SEC
  30  Auburn                  =  88.05    9   4   72.16( 166)    0   1  |    0   2  |   88.17   30 |   88.04   30 |   87.56   32 |   82.97   51  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
  31  Tennessee               =  87.58   10   3   75.07(  71)    2   0  |    2   3  |   87.49   32 |   87.68   31 |   87.75   29 |   88.11   20  SEC
  32  Purdue                  =  87.42    8   6   77.37(  34)    0   2  |    1   3  |   87.24   35 |   87.09   36 |   88.80   23 |   83.78   49  BIG TEN
  33  Oklahoma State          =  87.33   10   3   73.74( 109)    0   0  |    2   2  |   87.76   31 |   87.09   35 |   85.95   40 |   82.48   55  BIG 12
  34  San Diego State         =  87.25   10   2   74.87(  76)    1   2  |    1   2  |   87.36   34 |   87.29   33 |   86.69   34 |   84.92   38  PAC-12
  35  Baylor                  =  87.25    8   3   74.98(  73)    0   2  |    1   3  |   87.41   33 |   87.43   32 |   86.19   36 |   84.26   46  BIG 12
  36  Arkansas                =  87.24    9   4   71.14( 201)    0   4  |    0   4  |   87.13   36 |   87.26   34 |   87.62   31 |   86.72   29  SEC
  37  Louisville              =  86.81    9   4   79.57(  22)    2   2  |    4   3  |   86.98   37 |   86.52   39 |   86.61   35 |   88.35   19  ACC
  38  TCU                     =  86.77   11   2   69.91( 245)    1   0  |    2   2  |   86.92   38 |   86.85   37 |   85.95   39 |   85.83   36  BIG 12
  39  Iowa                    =  86.72    9   4   74.88(  75)    0   2  |    2   3  |   86.82   39 |   86.80   38 |   86.18   37 |   85.39   37  BIG TEN
  40  Cincinnati              =  85.84   12   1   70.26( 232)    0   0  |    0   1  |   85.94   40 |   85.93   40 |   85.26   42 |   86.21   34  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
  41  Syracuse                =  85.54   11   2   65.07( 359)    0   2  |    0   2  |   85.54   41 |   85.32   42 |   85.92   41 |   82.16   60  ACC
  42  NC State                =  85.45   10   4   71.13( 202)    0   1  |    2   1  |   85.49   42 |   85.51   41 |   85.20   43 |   83.06   50  ACC
  43  Ohio State              =  85.29    8   6   75.24(  67)    1   4  |    1   4  |   85.38   43 |   85.30   43 |   84.89   45 |   82.21   59  BIG TEN
  44  Kentucky                =  85.19   10   3   73.52( 117)    1   2  |    2   2  |   85.25   44 |   84.58   45 |   86.08   38 |   87.01   25  SEC
  45  Saint Mary's            =  84.76   10   4   75.18(  68)    1   1  |    1   2  |   85.00   45 |   84.66   44 |   83.89   48 |   84.53   42  WCC
  46  SMU                     =  84.70   12   2   69.77( 251)    0   2  |    1   2  |   84.79   46 |   84.31   50 |   85.02   44 |   86.00   35  ACC
  47  Minnesota               =  84.36    9   4   73.47( 119)    0   2  |    2   3  |   84.56   48 |   84.52   47 |   83.19   56 |   81.65   63  BIG TEN
  48  Creighton               =  84.36   10   4   80.66(  16)    3   1  |    5   2  |   84.57   47 |   84.16   51 |   83.80   50 |   84.47   43  BIG EAST
  49  Murray State            =  84.23   13   1   68.14( 306)    0   0  |    0   1  |   84.30   50 |   84.40   48 |   83.63   51 |   81.64   64  MVC
  50  Grand Canyon            =  84.14   11   2   71.51( 193)    0   1  |    0   2  |   84.23   51 |   84.07   52 |   83.88   49 |   84.31   44  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
  51  Saint Louis             =  83.96    9   4   70.18( 236)    0   0  |    0   2  |   84.30   49 |   83.18   59 |   83.96   47 |   82.74   53  A10
  52  Pittsburgh              =  83.96   13   1   71.52( 192)    0   0  |    0   1  |   84.04   52 |   84.56   46 |   82.51   60 |   84.86   39  ACC
  53  North Carolina          =  83.88    9   4   75.12(  69)    0   0  |    1   3  |   83.79   53 |   84.36   49 |   83.38   53 |   83.98   47  ACC
  54  Wisconsin               =  83.66    8   5   74.85(  77)    0   0  |    1   3  |   83.57   55 |   83.46   55 |   84.46   46 |   82.64   54  BIG TEN
  55  Seton Hall              =  83.63   12   2   73.32( 123)    0   1  |    1   2  |   83.68   54 |   83.62   53 |   83.45   52 |   86.54   31  BIG EAST
  56  Virginia Tech           =  83.36   11   3   70.59( 218)    0   1  |    1   3  |   83.45   56 |   83.53   54 |   82.64   59 |   82.84   52  ACC
  57  Wake Forest             =  83.19   10   4   68.46( 293)    0   2  |    0   3  |   83.24   59 |   83.21   58 |   82.95   57 |   80.14   73  ACC
  58  New Mexico              =  83.18   10   3   74.18(  95)    1   0  |    2   0  |   83.26   58 |   83.34   56 |   82.51   61 |   83.96   48  MOUNTAIN WEST
  59  Xavier                  =  83.01   10   4   73.18( 127)    0   1  |    2   4  |   83.22   60 |   83.21   57 |   81.73   67 |   81.09   66  BIG EAST
  60  George Washington       =  82.98   11   2   66.67( 337)    1   0  |    1   0  |   83.20   61 |   82.60   65 |   82.70   58 |   80.60   72  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
  61  Georgia                 =  82.94   10   3   68.69( 291)    0   1  |    0   2  |   82.94   62 |   82.79   61 |   83.21   55 |   84.55   41  SEC
  62  Villanova               =  82.92    9   4   76.79(  41)    1   1  |    1   2  |   82.87   63 |   82.89   60 |   83.22   54 |   84.69   40  BIG EAST
  63  Missouri                =  82.92    8   6   72.91( 142)    0   4  |    1   4  |   83.39   57 |   82.65   63 |   81.38   74 |   79.50   77  SEC
  64  VCU                     =  82.56   10   3   68.80( 284)    0   0  |    0   0  |   82.59   66 |   82.59   66 |   82.41   62 |   82.12   61  A10
  65  DePaul                  =  82.54    9   4   70.43( 225)    0   1  |    1   2  |   82.70   64 |   82.63   64 |   81.69   69 |   79.65   76  BIG EAST
  66  Florida State           =  82.52   10   4   68.63( 292)    0   2  |    0   4  |   82.67   65 |   82.67   62 |   81.57   72 |   80.62   71  ACC
  67  Notre Dame              =  82.23   11   3   71.55( 189)    0   2  |    2   3  |   82.42   67 |   82.39   67 |   81.12   76 |   82.35   58  ACC
  68  Mississippi State       =  82.07    9   4   73.74( 108)    0   0  |    0   1  |   82.31   68 |   82.18   68 |   80.86   79 |   78.68   86  SEC
  69  Providence              =  82.04    8   6   76.59(  42)    0   3  |    0   4  |   82.18   69 |   81.88   71 |   81.71   68 |   79.30   81  BIG EAST
  70  Nevada                  =  82.03   10   2   73.05( 136)    0   0  |    1   0  |   82.09   70 |   82.08   70 |   81.64   70 |   82.47   56  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
  71  Boise State             =  81.98    8   5   73.69( 112)    0   1  |    0   1  |   81.96   72 |   82.12   69 |   81.77   66 |   79.24   83  PAC-12
  72  Wichita State           =  81.84    9   3   71.97( 171)    0   1  |    1   1  |   82.05   71 |   81.82   72 |   81.00   77 |   80.81   67  AMERICAN
  73  Santa Clara             =  81.79   10   5   75.55(  59)    0   0  |    0   2  |   81.73   75 |   81.72   74 |   82.18   63 |   82.35   57  WCC
  74  California              =  81.77   10   3   68.76( 289)    0   3  |    1   3  |   81.81   74 |   81.76   73 |   81.62   71 |   81.67   62  ACC
  75  Colorado                =  81.73    7   6   73.29( 124)    0   0  |    0   3  |   81.82   73 |   81.39   78 |   81.98   65 |   76.74  104  BIG 12
  76  UCF                     =  81.59    8   6   72.42( 156)    0   2  |    0   2  |   81.51   77 |   81.53   77 |   82.05   64 |   78.15   91  BIG 12
  77  Arizona State           =  81.51   10   3   69.69( 256)    0   1  |    0   1  |   81.54   76 |   81.55   76 |   81.31   75 |   80.72   68  BIG 12
  78  Rutgers                 =  80.81    8   4   69.91( 244)    1   2  |    1   2  |   80.97   79 |   80.94   81 |   79.87   83 |   77.77   94  BIG TEN
  79  Memphis                 =  80.79    8   5   80.18(  17)    1   2  |    2   4  |   81.03   78 |   80.86   82 |   79.64   86 |   79.93   74  AMERICAN
  80  Butler                  =  80.72    8   6   72.09( 168)    0   1  |    0   2  |   80.72   80 |   81.02   79 |   80.14   81 |   76.86  102  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
  81  Seattle U               =  80.61   10   3   67.99( 312)    0   0  |    0   0  |   80.16   86 |   81.62   75 |   80.70   80 |   76.37  107  WCC
  82  High Point              =  80.61   13   1   67.09( 330)    0   1  |    0   1  |   80.63   82 |   80.99   80 |   79.81   84 |   84.31   45  BIG SOUTH
  83  Oklahoma                =  80.52    8   5   70.23( 234)    0   0  |    2   2  |   80.31   85 |   80.54   84 |   81.42   73 |   79.41   80  SEC
  84  Oregon                  =  80.49    7   5   74.32(  92)    0   4  |    0   4  |   80.69   81 |   80.63   83 |   79.42   88 |   77.74   95  BIG TEN
  85  Tulsa                   =  80.47    8   4   70.14( 239)    0   1  |    0   1  |   80.45   83 |   80.33   86 |   80.86   78 |   78.78   84  AMERICAN
  86  Oregon State            =  80.20   13   2   67.78( 320)    0   0  |    0   0  |   80.44   84 |   80.48   85 |   78.65   93 |   79.46   78  PAC-12
  87  South Florida           =  80.02    9   5   71.34( 195)    0   0  |    0   1  |   80.08   88 |   80.02   87 |   79.78   85 |   79.44   79  AMERICAN
  88  Wyoming                 =  79.91    9   4   70.85( 214)    0   0  |    0   0  |   80.13   87 |   79.80   88 |   79.14   90 |   77.56   98  MOUNTAIN WEST
  89  Stanford                =  79.80   10   4   71.02( 206)    0   0  |    0   1  |   79.80   89 |   79.67   89 |   80.08   82 |   79.79   75  ACC
  90  South Carolina          =  79.60   11   2   67.71( 324)    0   1  |    1   1  |   79.70   90 |   79.61   90 |   79.14   89 |   80.72   69  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
  91  Davidson                =  79.26   12   2   68.44( 296)    0   0  |    0   0  |   79.33   92 |   79.26   91 |   78.98   92 |   78.59   87  A10
  92  Maryland                =  79.16    6   7   76.16(  48)    0   2  |    1   4  |   79.39   91 |   79.02   92 |   78.44   95 |   74.92  121  BIG TEN
  93  Washington              =  79.09    6   6   75.28(  66)    0   3  |    0   4  |   79.05   94 |   78.98   93 |   79.47   87 |   78.54   88  BIG TEN
  94  Texas State             =  78.81   13   2   66.63( 339)    0   1  |    0   1  |   79.08   93 |   78.89   94 |   77.54  100 |   76.92  101  PAC-12
  95  Georgetown              =  78.42    9   5   69.61( 258)    0   3  |    0   3  |   78.49   95 |   78.46   95 |   78.02   96 |   78.73   85  BIG EAST
  96  Clemson                 =  78.31    7   7   73.79( 107)    0   1  |    0   4  |   78.19   96 |   78.22   96 |   79.01   91 |   78.31   89  ACC
  97  Akron                   =  77.98    6   3   69.38( 266)    0   0  |    0   0  |   77.89   98 |   77.89   98 |   78.55   94 |   76.94  100  MAC
  98  George Mason            =  77.94   11   2   63.46( 364)    0   0  |    0   0  |   78.00   97 |   77.96   97 |   77.61   98 |   77.59   96  A10
  99  McNeese                 =  77.46    9   2   70.28( 230)    0   0  |    0   0  |   77.39  100 |   77.40  101 |   77.90   97 |   80.70   70  SOUTHLAND
 100  Colorado State          =  77.45    9   5   73.97( 101)    0   1  |    0   1  |   77.38  101 |   77.54   99 |   77.57   99 |   78.30   90  PAC-12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 101  UC Santa Barbara        =  77.35    8   2   68.03( 309)    0   0  |    0   0  |   77.53   99 |   77.52  100 |   76.25  109 |   75.85  112  BIG WEST
 102  Illinois State          =  77.19    6   6   73.43( 120)    0   0  |    0   3  |   77.16  103 |   77.25  103 |   77.24  101 |   75.32  116  MVC
 103  Wright State            =  77.03    7   5   71.58( 187)    0   0  |    0   0  |   77.24  102 |   77.29  102 |   75.64  112 |   74.03  134  HORIZON
 104  Boston College          =  76.92   11   3   65.68( 352)    0   0  |    0   1  |   77.04  104 |   76.99  104 |   76.29  108 |   76.80  103  ACC
 105  Sam Houston             =  76.91    5   6   79.63(  21)    0   1  |    0   2  |   77.02  105 |   76.87  106 |   76.52  105 |   75.77  114  CUSA
 106  UC Irvine               =  76.91    7   3   72.77( 146)    0   0  |    0   0  |   76.88  106 |   76.97  105 |   76.93  102 |   77.33   99  BIG WEST
 107  Miami (OH)              =  76.74    9   2   69.80( 249)    0   0  |    0   0  |   76.75  107 |   76.74  107 |   76.67  104 |   79.25   82  MAC
 108  UNC Wilmington          =  76.29   10   1   68.28( 299)    0   0  |    0   0  |   76.27  109 |   76.31  108 |   76.32  107 |   78.10   92  CAA
 109  Western Kentucky        =  76.28    7   4   73.52( 116)    0   1  |    0   1  |   76.48  108 |   76.27  110 |   75.39  114 |   75.31  117  CUSA
 110  Dayton                  =  76.25    7   7   70.13( 241)    0   0  |    0   1  |   76.08  111 |   76.30  109 |   76.88  103 |   74.34  128  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 111  Kansas State            =  76.18    7   6   73.95( 103)    0   2  |    1   3  |   76.21  110 |   75.97  112 |   76.42  106 |   76.47  106  BIG 12
 112  UNLV                    =  76.01    7   6   75.73(  58)    0   1  |    0   4  |   76.06  112 |   76.02  111 |   75.81  111 |   76.36  108  MOUNTAIN WEST
 113  Saint Joseph's          =  75.65   10   2   66.41( 343)    0   0  |    0   0  |   75.63  114 |   75.62  113 |   75.82  110 |   78.07   93  A10
 114  Tennessee Tech          =  75.41    9   3   71.05( 204)    0   2  |    0   2  |   75.94  113 |   74.71  120 |   74.43  123 |   72.56  155  SOCON
 115  Charlotte               =  75.40   11   2   68.90( 281)    0   0  |    0   0  |   75.48  115 |   75.45  115 |   74.97  116 |   77.59   97  AMERICAN
 116  Montana State           =  75.32    4   6   77.46(  33)    0   2  |    0   3  |   75.34  116 |   75.53  114 |   74.82  118 |   72.95  145  BIG SKY
 117  Rhode Island            =  75.14   10   2   65.55( 353)    0   0  |    0   0  |   75.27  117 |   75.07  116 |   74.68  120 |   75.81  113  A10
 118  Penn State              =  74.94    9   5   68.71( 290)    0   2  |    0   2  |   75.10  118 |   75.04  117 |   74.02  127 |   75.46  115  BIG TEN
 119  Liberty                 =  74.87    7   4   69.77( 250)    0   0  |    0   0  |   74.81  119 |   74.73  118 |   75.37  115 |   74.55  126  CUSA
 120  St. Bonaventure         =  74.64    9   4   66.80( 336)    0   0  |    0   0  |   74.77  120 |   74.73  119 |   73.89  128 |   74.04  132  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 121  Belmont                 =  74.62    7   5   71.93( 172)    0   0  |    0   0  |   74.46  122 |   74.45  122 |   75.61  113 |   76.47  105  MVC
 122  Stephen F. Austin       =  74.52    6   5   71.17( 199)    0   0  |    0   1  |   74.46  121 |   74.47  121 |   74.82  117 |   74.89  122  SOUTHLAND
 123  Pacific                 =  74.35    8   5   69.56( 260)    0   0  |    0   0  |   74.29  123 |   74.31  123 |   74.70  119 |   74.33  129  WCC
 124  Arkansas State          =  74.10   10   3   66.06( 346)    0   0  |    0   1  |   73.94  127 |   74.25  124 |   74.50  122 |   74.96  120  SUN BELT
 125  Kennesaw State          =  74.06    7   3   68.98( 277)    0   0  |    0   1  |   74.04  125 |   73.87  126 |   74.50  121 |   74.70  124  CUSA
 126  Northwestern            =  74.02    6   7   74.51(  87)    0   2  |    0   3  |   73.93  128 |   74.03  125 |   74.42  124 |   76.10  109  BIG TEN
 127  Cal State Fullerton     =  73.91    6   4   72.89( 144)    0   2  |    0   3  |   74.05  124 |   73.73  129 |   73.60  129 |   73.60  140  BIG WEST
 128  Richmond                =  73.86    8   5   69.85( 247)    0   0  |    0   0  |   74.00  126 |   73.76  128 |   73.43  131 |   73.38  142  A10
 129  St. Thomas              =  73.70    7   8   69.70( 254)    0   0  |    0   1  |   73.69  132 |   73.54  134 |   74.04  126 |   70.85  179  SUMMIT
 130  Furman                  =  73.69    9   3   67.81( 319)    0   0  |    0   0  |   73.75  130 |   73.77  127 |   73.29  134 |   73.64  139  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 131  UIC                     =  73.68    8   4   66.59( 340)    0   0  |    0   1  |   73.58  134 |   73.58  133 |   74.28  125 |   74.59  125  MVC
 132  James Madison           =  73.67    9   4   68.22( 304)    0   0  |    0   1  |   73.84  129 |   73.61  131 |   73.04  138 |   72.78  149  SUN BELT
 133  App State               =  73.56    7   5   73.73( 110)    0   0  |    0   2  |   73.66  133 |   73.62  130 |   73.03  139 |   73.93  136  SUN BELT
 134  San Diego               =  73.53    9   4   70.89( 211)    0   1  |    0   1  |   73.73  131 |   73.61  132 |   72.52  148 |   74.47  127  WCC
 135  Loyola Chicago          =  73.35    7   5   71.46( 194)    0   0  |    0   0  |   73.46  135 |   73.47  135 |   72.65  146 |   71.41  171  A10
 136  Central Arkansas        =  73.27    6   4   79.14(  23)    0   2  |    0   4  |   73.38  136 |   73.27  137 |   72.77  142 |   75.91  111  UAC
 137  Portland State          =  73.24    5   5   76.46(  44)    0   0  |    0   1  |   73.19  137 |   73.32  136 |   73.30  133 |   73.89  137  BIG SKY
 138  Southern Illinois       =  73.08    6   6   69.04( 273)    0   0  |    0   0  |   73.03  140 |   73.01  140 |   73.43  130 |   71.34  172  MVC
 139  Fordham                 =  73.06   10   2   65.28( 357)    0   1  |    0   1  |   73.06  139 |   73.17  138 |   72.85  140 |   75.97  110  A10
 140  San Francisco           =  72.95    8   6   71.66( 185)    0   0  |    0   0  |   72.91  141 |   72.88  142 |   73.28  135 |   74.31  130  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 141  Old Dominion            =  72.95    8   4   70.44( 224)    0   1  |    0   1  |   73.14  138 |   72.91  141 |   72.21  154 |   72.66  152  SUN BELT
 142  Washington State        =  72.92    5   9   75.54(  61)    0   1  |    0   2  |   72.89  142 |   73.07  139 |   72.72  143 |   71.60  165  PAC-12
 143  Hawai'i                 =  72.76    6   4   67.91( 315)    0   0  |    0   0  |   72.61  146 |   72.74  144 |   73.41  132 |   73.74  138  MOUNTAIN WEST
 144  Pennsylvania            =  72.71    8   4   68.25( 301)    0   1  |    0   1  |   72.66  144 |   72.65  145 |   73.06  137 |   74.04  133  IVY
 145  Marshall                =  72.68    6   6   69.35( 267)    0   0  |    0   1  |   72.80  143 |   72.82  143 |   71.93  156 |   69.87  201  SUN BELT
 146  North Texas             =  72.60    7   5   69.71( 253)    0   0  |    0   0  |   72.63  145 |   72.65  146 |   72.39  151 |   72.87  146  AMERICAN
 147  Utah Valley             =  72.47    5   5   72.51( 153)    0   0  |    0   0  |   72.43  148 |   72.44  150 |   72.68  145 |   74.98  119  BIG WEST
 148  Siena                   =  72.43   10   4   69.88( 246)    0   1  |    0   1  |   72.41  149 |   72.50  149 |   72.39  150 |   74.85  123  METRO
 149  William & Mary          =  72.40    6   5   73.49( 118)    0   2  |    0   2  |   72.30  151 |   72.55  148 |   72.56  147 |   73.97  135  CAA
 150  Towson                  =  72.40    6   6   71.66( 184)    0   0  |    0   0  |   72.50  147 |   72.14  153 |   72.47  149 |   72.06  159  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 151  Temple                  =  72.34    7   6   71.17( 200)    0   0  |    0   0  |   72.15  152 |   72.39  151 |   73.09  136 |   72.70  151  AMERICAN
 152  Valparaiso              =  72.27    7   4   68.22( 303)    0   0  |    1   0  |   72.33  150 |   72.20  152 |   72.13  155 |   73.58  141  MVC
 153  Kent State              =  72.20    8   3   70.19( 235)    0   0  |    0   0  |   71.93  153 |   72.56  147 |   72.71  144 |   74.98  118  MAC
 154  Yale                    =  71.97    5   6   73.70( 111)    0   0  |    0   1  |   71.83  154 |   71.87  154 |   72.78  141 |   74.24  131  IVY
 155  Campbell                =  71.76    6   7   74.12(  97)    0   1  |    0   2  |   71.67  155 |   71.73  155 |   72.23  153 |   71.47  168  CAA
 156  Tennessee State         =  71.67    4   4   73.54( 115)    0   0  |    0   3  |   71.66  156 |   71.64  156 |   71.78  160 |   70.91  177  OVC
 157  San José State          =  71.63    8   5   67.85( 318)    0   0  |    0   0  |   71.58  157 |   71.62  157 |   71.83  159 |   71.58  166  MOUNTAIN WEST
 158  Florida Atlantic        =  71.52    5   6   73.13( 132)    0   0  |    0   0  |   71.53  158 |   71.52  158 |   71.43  166 |   73.03  144  AMERICAN
 159  Utah                    =  71.43    7   6   68.39( 297)    0   0  |    0   1  |   71.37  160 |   71.37  160 |   71.85  158 |   72.59  153  BIG 12
 160  Rice                    =  71.34    7   5   70.42( 226)    0   0  |    0   0  |   71.42  159 |   71.39  159 |   70.87  175 |   71.04  175  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 161  Ohio                    =  71.28    8   3   68.00( 311)    0   0  |    0   1  |   71.28  161 |   71.30  162 |   71.25  167 |   72.46  156  MAC
 162  Charleston              =  71.27    5   6   72.03( 169)    0   0  |    0   0  |   71.27  162 |   71.31  161 |   71.18  169 |   71.44  169  CAA
 163  Idaho                   =  71.21    2   8   74.50(  88)    0   0  |    0   0  |   71.08  167 |   71.14  164 |   71.92  157 |   68.33  222  BIG SKY
 164  Cornell                 =  71.21    5   5   68.02( 310)    0   0  |    0   1  |   71.15  165 |   71.09  165 |   71.67  162 |   70.26  188  IVY
 165  Drake                   =  71.17    7   6   69.25( 268)    0   1  |    0   1  |   71.09  166 |   71.16  163 |   71.50  165 |   70.79  181  MVC
 166  Florida International   =  71.08    7   4   68.76( 288)    0   0  |    0   0  |   71.07  169 |   70.83  175 |   71.56  163 |   72.30  157  CUSA
 167  Middle Tennessee        =  71.08    6   5   72.94( 140)    0   1  |    0   2  |   70.99  172 |   70.92  171 |   71.72  161 |   73.24  143  CUSA
 168  Pepperdine              =  71.03    8   4   67.44( 327)    0   0  |    0   0  |   71.08  168 |   71.06  167 |   70.75  181 |   70.03  193  WCC
 169  Georgia Tech            =  71.02    8   6   66.02( 347)    0   1  |    0   2  |   70.96  173 |   71.07  166 |   71.20  168 |   71.43  170  ACC
 170  South Dakota State      =  71.01    8   4   67.77( 321)    0   0  |    0   0  |   71.06  170 |   71.04  168 |   70.72  183 |   72.03  160  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 171  Columbia                =  70.97    8   4   64.92( 361)    0   1  |    0   1  |   71.17  164 |   70.65  183 |   70.72  184 |   71.52  167  IVY
 172  UT Martin               =  70.96    5   7   73.17( 128)    0   0  |    0   0  |   71.18  163 |   70.96  170 |   70.06  194 |   69.49  211  OVC
 173  Toledo                  =  70.93    6   6   71.87( 175)    0   1  |    0   1  |   70.86  175 |   71.01  169 |   71.06  172 |   72.84  147  MAC
 174  Texas A&M-Corpus Christ =  70.92    5   6   74.92(  74)    0   0  |    0   0  |   70.90  174 |   70.88  172 |   71.09  170 |   71.70  162  SOUTHLAND
 175  UT Rio Grande Valley    =  70.91    5   6   71.84( 177)    0   0  |    0   0  |   70.80  177 |   70.83  174 |   71.52  164 |   71.80  161  SOUTHLAND
 176  Northern Iowa           =  70.86    4   8   74.13(  96)    0   2  |    0   2  |   70.57  186 |   70.74  178 |   72.28  152 |   72.77  150  MVC
 177  Boston University       =  70.78    8   4   69.13( 271)    0   0  |    0   0  |   70.83  176 |   70.70  182 |   70.75  182 |   71.07  173  PATRIOT
 178  Lamar                   =  70.77    5   6   69.04( 274)    0   0  |    0   0  |   70.99  171 |   70.54  186 |   70.25  190 |   68.26  223  SOUTHLAND
 179  Bowling Green           =  70.73    5   6   69.70( 255)    0   1  |    0   1  |   70.61  183 |   70.87  173 |   70.98  174 |   70.51  183  MAC
 180  Duquesne                =  70.71    7   5   63.34( 365)    0   0  |    0   0  |   70.68  182 |   70.74  179 |   70.79  180 |   70.47  185  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 181  Cal State Northridge    =  70.68    5   5   70.15( 238)    0   0  |    0   0  |   70.60  185 |   70.64  184 |   71.06  171 |   70.80  180  BIG WEST
 182  Bethune-Cookman         =  70.67    1  11   84.67(   5)    0   2  |    0   6  |   70.72  181 |   70.70  181 |   70.37  189 |   65.56  268  SWAC
 183  Colgate                 =  70.66    5   7   75.30(  65)    0   1  |    0   2  |   70.79  178 |   70.28  191 |   70.83  176 |   70.00  194  PATRIOT
 184  Delaware                =  70.66    6   5   72.31( 162)    0   1  |    0   1  |   70.77  179 |   70.72  180 |   70.11  193 |   70.03  192  CUSA
 185  Stony Brook             =  70.61    7   4   65.90( 349)    0   0  |    0   1  |   70.61  184 |   70.61  185 |   70.63  185 |   69.93  200  CAA
 186  Western Michigan        =  70.59    6   4   70.33( 228)    0   1  |    0   1  |   70.75  180 |   70.80  176 |   69.53  201 |   69.94  198  MAC
 187  Fresno State            =  70.49    8   5   67.46( 326)    0   0  |    0   0  |   70.29  190 |   70.77  177 |   70.81  178 |   72.81  148  PAC-12
 188  Louisiana Tech          =  70.47    8   5   69.03( 275)    0   1  |    0   1  |   70.47  187 |   70.46  187 |   70.49  188 |   72.58  154  SUN BELT
 189  East Tennessee State    =  70.42    8   5   67.89( 316)    0   0  |    0   1  |   70.39  188 |   70.41  188 |   70.56  186 |   72.17  158  SOCON
 190  Eastern Michigan        =  70.26    6   5   70.56( 221)    0   0  |    0   1  |   70.31  189 |   70.15  192 |   70.24  191 |   70.40  186  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 191  New Mexico State        =  70.21    2   8   76.23(  45)    0   1  |    0   3  |   70.11  193 |   70.12  193 |   70.80  179 |   67.85  227  CUSA
 192  UTEP                    =  70.16    7   4   66.58( 341)    0   0  |    0   0  |   70.22  191 |   70.33  190 |   69.61  199 |   69.71  205  MOUNTAIN WEST
 193  Hofstra                 =  70.16    3   9   72.91( 143)    0   1  |    0   3  |   69.91  196 |   70.39  189 |   70.81  177 |   69.20  214  CAA
 194  Loyola Marymount        =  70.13    6   8   69.49( 263)    0   0  |    0   0  |   70.16  192 |   70.04  194 |   70.16  192 |   69.81  203  WCC
 195  UAB                     =  70.07    6   7   69.18( 270)    0   0  |    0   0  |   70.02  194 |   69.97  197 |   70.51  187 |   71.67  164  AMERICAN
 196  UC Davis                =  69.99    7   5   65.71( 351)    0   0  |    0   0  |   69.74  199 |   70.00  196 |   71.04  173 |   69.85  202  MOUNTAIN WEST
 197  Massachusetts           =  69.96    6   5   68.32( 298)    0   0  |    0   0  |   69.98  195 |   70.02  195 |   69.77  197 |   70.08  190  MAC
 198  Princeton               =  69.73    6   6   71.58( 188)    0   0  |    0   0  |   69.81  197 |   69.82  199 |   69.23  203 |   69.53  210  IVY
 199  Queens University       =  69.63    8   8   73.13( 130)    0   3  |    0   5  |   69.40  202 |   69.92  198 |   70.06  195 |   71.69  163  ATLANTIC SUN
 200  Mercer                  =  69.61    5   8   76.50(  43)    0   0  |    0   1  |   69.59  200 |   69.56  201 |   69.76  198 |   70.77  182  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 201  Northern Illinois       =  69.54    8   5   72.22( 165)    0   1  |    0   2  |   69.78  198 |   69.61  200 |   68.39  219 |   69.46  212  HORIZON
 202  Houston Christian       =  69.47    7   4   65.49( 354)    0   0  |    0   1  |   69.49  201 |   69.49  202 |   69.34  202 |   67.92  226  SOUTHLAND
 203  Buffalo                 =  69.21    3   8   73.55( 114)    0   0  |    0   0  |   69.14  203 |   69.16  203 |   69.58  200 |   67.62  232  MAC
 204  Merrimack               =  69.20    5   8   70.13( 240)    0   2  |    0   2  |   69.11  204 |   69.09  204 |   69.85  196 |   67.79  229  METRO
 205  Florida Gulf Coast      =  68.96    4   8   70.94( 207)    0   0  |    0   0  |   69.08  205 |   68.82  206 |   68.74  209 |   65.95  261  ATLANTIC SUN
 206  Denver                  =  68.79    4   9   73.22( 125)    0   1  |    0   1  |   68.85  206 |   68.74  209 |   68.61  213 |   66.85  249  WCC
 207  Portland                =  68.78    5   8   72.31( 161)    0   0  |    0   0  |   68.70  210 |   68.79  207 |   69.12  204 |   69.53  209  WCC
 208  American University     =  68.75    6   7   72.61( 149)    0   0  |    0   1  |   68.83  207 |   68.73  210 |   68.46  216 |   68.89  217  PATRIOT
 209  Cal Poly                =  68.75    2   8   78.89(  25)    0   1  |    0   2  |   68.72  209 |   68.74  208 |   68.87  208 |   67.48  235  BIG WEST
 210  UT Arlington            =  68.61    4   6   72.41( 159)    0   0  |    0   1  |   68.48  211 |   69.07  205 |   68.32  222 |   70.51  184  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 211  Elon                    =  68.61    5   7   72.72( 148)    0   0  |    0   1  |   68.74  208 |   68.63  212 |   68.01  226 |   68.47  221  CAA
 212  Eastern Washington      =  68.48    2   9   78.03(  30)    0   0  |    0   0  |   68.26  215 |   68.70  211 |   69.06  205 |   69.17  215  BIG SKY
 213  Samford                 =  68.46    5   5   70.88( 212)    0   0  |    0   0  |   68.45  212 |   68.46  213 |   68.54  214 |   69.77  204  SOCON
 214  Tulane                  =  68.43    6   7   66.95( 333)    0   0  |    0   0  |   68.42  213 |   68.36  216 |   68.62  212 |   66.80  251  AMERICAN
 215  Jacksonville State      =  68.33    6   6   70.48( 223)    0   1  |    0   1  |   68.21  217 |   68.29  217 |   68.89  207 |   70.90  178  CUSA
 216  Green Bay               =  68.31    4   8   72.31( 163)    0   0  |    0   1  |   68.22  216 |   68.45  214 |   68.42  217 |   67.44  237  HORIZON
 217  Northern Arizona        =  68.20    2   8   82.35(  10)    0   2  |    0   4  |   68.29  214 |   68.28  218 |   67.62  234 |   65.07  278  BIG SKY
 218  Northwestern State      =  68.19    4   7   75.07(  72)    0   0  |    0   3  |   68.10  218 |   68.11  220 |   68.69  210 |   67.45  236  SOUTHLAND
 219  Howard                  =  68.07    7   7   68.11( 308)    0   0  |    0   0  |   67.94  221 |   68.42  215 |   67.95  227 |   69.57  207  MEAC
 220  Georgia State           =  68.01    4   9   69.59( 259)    0   0  |    0   0  |   68.07  219 |   68.12  219 |   67.54  236 |   63.03  309  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 221  Northeastern            =  68.00    5   9   74.66(  80)    0   1  |    0   1  |   68.05  220 |   67.98  222 |   67.83  231 |   67.22  243  CAA
 222  Western Carolina        =  67.88    3   7   76.91(  38)    0   1  |    0   1  |   67.82  223 |   68.01  221 |   67.89  228 |   67.85  228  SOCON
 223  Cal State Bakersfield   =  67.79    5   5   70.31( 229)    0   0  |    0   0  |   67.91  222 |   67.92  223 |   67.05  244 |   65.55  269  BIG WEST
 224  Oral Roberts            =  67.74    4   6   75.94(  54)    0   0  |    0   3  |   67.81  224 |   67.84  224 |   67.27  240 |   67.79  230  SUMMIT
 225  Utah Tech               =  67.74    4   7   76.07(  50)    0   1  |    0   1  |   67.63  225 |   67.66  226 |   68.36  221 |   69.94  199  BIG SKY
 226  UC San Diego            =  67.65    3   7   72.98( 139)    0   1  |    0   1  |   67.47  229 |   67.62  228 |   68.48  215 |   69.98  195  BIG WEST
 227  Youngstown State        =  67.59    5   6   74.52(  85)    0   1  |    0   3  |   67.51  228 |   67.65  227 |   67.88  229 |   71.05  174  HORIZON
 228  Vermont                 =  67.55    4  10   70.02( 242)    0   1  |    0   1  |   67.56  227 |   67.11  235 |   68.30  223 |   64.89  281  AM. EAST
 229  Evansville              =  67.54    5   6   70.39( 227)    0   0  |    0   0  |   67.62  226 |   67.52  229 |   67.19  241 |   66.95  248  MVC
 230  Montana                 =  67.53    3   7   76.06(  52)    0   1  |    0   1  |   67.35  232 |   67.77  225 |   67.84  230 |   69.09  216  BIG SKY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 231  Harvard                 =  67.50    1  10   72.85( 145)    0   1  |    0   2  |   67.41  231 |   67.39  231 |   68.12  224 |   64.83  287  IVY
 232  Austin Peay             =  67.45    2   8   73.13( 129)    0   0  |    0   0  |   67.41  230 |   67.44  230 |   67.65  233 |   66.79  252  UAC
 233  North Dakota State      =  67.32    3  12   74.40(  89)    0   0  |    0   1  |   67.12  233 |   67.19  232 |   68.41  218 |   67.08  244  SUMMIT
 234  Northern Colorado       =  67.31    3   7   73.85( 106)    0   1  |    0   1  |   66.99  237 |   67.15  234 |   68.95  206 |   70.20  189  BIG SKY
 235  Presbyterian            =  67.12    4   8   74.37(  90)    0   0  |    0   1  |   67.04  235 |   66.94  241 |   67.82  232 |   67.26  241  BIG SOUTH
 236  La Salle                =  67.12    6   6   70.83( 215)    0   2  |    0   2  |   67.04  234 |   67.07  236 |   67.50  237 |   70.30  187  A10
 237  Abilene Christian       =  67.05    4   6   71.26( 196)    0   0  |    0   0  |   66.97  238 |   66.94  240 |   67.58  235 |   67.59  233  UAC
 238  Bradley                 =  67.04    2   9   70.16( 237)    0   0  |    0   0  |   66.83  241 |   66.83  243 |   68.38  220 |   66.97  247  MVC
 239  Long Beach State        =  67.03    4   8   74.63(  82)    0   1  |    0   1  |   67.02  236 |   67.02  237 |   67.05  243 |   68.47  220  BIG WEST
 240  Coastal Carolina        =  67.00    6   7   71.24( 197)    0   1  |    0   2  |   66.66  244 |   67.19  233 |   68.09  225 |   68.66  219  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 241  Dartmouth               =  66.95    4   6   67.49( 325)    0   0  |    0   0  |   66.86  240 |   66.90  242 |   67.46  238 |   64.90  280  IVY
 242  Radford                 =  66.83    4   8   74.11(  98)    0   0  |    0   1  |   66.91  239 |   66.95  239 |   66.26  255 |   67.34  239  BIG SOUTH
 243  Iona                    =  66.78    6   8   67.98( 313)    0   1  |    0   2  |   66.69  242 |   66.66  246 |   67.36  239 |   66.64  256  METRO
 244  Tarleton State          =  66.71    5   5   70.88( 213)    0   1  |    0   1  |   66.56  247 |   66.96  238 |   66.89  245 |   69.98  196  UAC
 245  Troy                    =  66.69    4   8   69.62( 257)    0   0  |    0   1  |   66.62  246 |   66.63  248 |   67.11  242 |   68.02  224  SUN BELT
 246  Drexel                  =  66.68    7   6   67.92( 314)    0   1  |    0   1  |   66.67  243 |   66.72  244 |   66.67  247 |   69.97  197  CAA
 247  Bellarmine              =  66.68    6   7   72.99( 138)    0   2  |    0   2  |   66.65  245 |   66.67  245 |   66.83  246 |   68.68  218  ATLANTIC SUN
 248  California Baptist      =  66.55    5   7   70.83( 216)    0   0  |    0   1  |   66.02  252 |   66.65  247 |   68.63  211 |   71.02  176  BIG WEST
 249  Chattanooga             =  66.39    5   6   65.72( 350)    0   0  |    0   1  |   66.56  248 |   66.59  249 |   65.27  268 |   64.70  288  SOCON
 250  UC Riverside            =  66.29    2   8   74.51(  86)    0   1  |    0   1  |   66.31  249 |   66.36  250 |   66.08  257 |   65.46  272  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 251  Monmouth                =  66.24    2  12   74.62(  83)    0   1  |    0   2  |   66.19  251 |   66.23  251 |   66.47  252 |   65.60  267  CAA
 252  Sacramento State        =  66.12    1   8   74.59(  84)    0   0  |    0   0  |   66.19  250 |   65.68  260 |   66.63  248 |   64.31  293  BIG WEST
 253  South Dakota            =  66.07    5   8   67.88( 317)    0   1  |    0   1  |   65.99  253 |   66.05  252 |   66.49  250 |   65.54  270  SUMMIT
 254  Indiana State           =  65.90    3   9   71.67( 183)    0   1  |    0   2  |   65.84  255 |   65.82  257 |   66.31  254 |   65.41  273  MVC
 255  Longwood                =  65.90    6   7   68.22( 305)    0   0  |    0   0  |   65.88  254 |   65.89  255 |   66.00  259 |   66.70  254  BIG SOUTH
 256  IU Indianapolis         =  65.75    6   6   68.13( 307)    0   0  |    0   0  |   65.75  257 |   65.75  259 |   65.79  260 |   65.99  260  HORIZON
 257  Milwaukee               =  65.66    1  12   79.95(  19)    0   3  |    0   4  |   65.70  258 |   65.80  258 |   65.25  269 |   63.23  306  HORIZON
 258  UMass Lowell            =  65.65    6   7   69.55( 261)    0   0  |    0   1  |   65.80  256 |   65.93  254 |   64.48  277 |   65.74  264  AM. EAST
 259  South Alabama           =  65.63    6   7   69.48( 264)    0   0  |    0   1  |   65.58  259 |   65.95  253 |   65.28  267 |   69.31  213  SUN BELT
 260  Oakland                 =  65.56    1  13   84.57(   6)    0   3  |    0   6  |   65.35  261 |   65.54  262 |   66.48  251 |   67.25  242  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 261  Fairfield               =  65.54    8   4   65.12( 358)    0   0  |    0   0  |   65.33  262 |   65.59  261 |   66.38  253 |   69.61  206  METRO
 262  Charleston Southern     =  65.47    4   8   69.20( 269)    0   0  |    0   0  |   65.45  260 |   65.47  264 |   65.53  263 |   65.74  263  BIG SOUTH
 263  Lipscomb                =  65.33    3  11   73.08( 135)    0   0  |    0   4  |   65.31  263 |   65.32  265 |   65.48  265 |   64.87  282  ATLANTIC SUN
 264  Omaha                   =  65.27    3   9   73.93( 104)    0   3  |    0   3  |   65.05  265 |   65.53  263 |   65.71  261 |   65.52  271  SUMMIT
 265  Northern Kentucky       =  65.26    6   6   69.01( 276)    0   0  |    0   1  |   64.70  273 |   65.84  256 |   66.62  249 |   70.04  191  HORIZON
 266  Grambling               =  65.12    5   6   72.93( 141)    0   2  |    0   3  |   65.15  264 |   65.10  267 |   65.02  271 |   67.37  238  SWAC
 267  Marist                  =  65.05    3   8   68.79( 285)    0   0  |    0   2  |   64.89  269 |   64.86  271 |   66.04  258 |   65.13  276  METRO
 268  Wofford                 =  65.03    4   8   70.58( 220)    0   0  |    0   1  |   64.90  268 |   65.06  268 |   65.52  264 |   66.43  259  SOCON
 269  Missouri State          =  65.03    2   7   71.52( 191)    0   1  |    0   1  |   64.77  271 |   65.30  266 |   65.60  262 |   66.68  255  CUSA
 270  Louisiana               =  65.00    2   9   73.08( 134)    0   2  |    0   2  |   65.00  266 |   64.93  270 |   65.12  270 |   61.72  328  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 271  East Carolina           =  64.95    4   8   66.50( 342)    0   0  |    0   0  |   64.98  267 |   64.97  269 |   64.79  274 |   64.12  296  AMERICAN
 272  Winthrop                =  64.92    1  11   72.30( 164)    0   2  |    0   2  |   64.68  274 |   64.84  272 |   66.11  256 |   63.70  299  BIG SOUTH
 273  SIU Edwardsville        =  64.84    3   8   69.81( 248)    0   1  |    0   1  |   64.80  270 |   64.68  277 |   65.31  266 |   64.10  297  OVC
 274  Georgia Southern        =  64.72    4  10   69.49( 262)    0   0  |    0   0  |   64.64  275 |   64.81  273 |   64.93  273 |   65.28  275  SUN BELT
 275  Southern Miss           =  64.62    4   9   72.57( 150)    0   2  |    0   2  |   64.61  276 |   64.77  275 |   64.40  281 |   67.01  245  SUN BELT
 276  North Florida           =  64.61    6   6   71.75( 178)    0   2  |    0   3  |   64.70  272 |   64.20  281 |   65.01  272 |   66.82  250  ATLANTIC SUN
 277  Central Michigan        =  64.59    3   8   75.36(  64)    0   0  |    0   1  |   64.61  277 |   64.75  276 |   64.24  287 |   66.73  253  MAC
 278  Idaho State             =  64.55    2   9   75.55(  60)    0   1  |    0   1  |   64.44  278 |   64.80  274 |   64.54  275 |   65.38  274  BIG SKY
 279  UNC Greensboro          =  64.26    2   9   73.61( 113)    0   0  |    0   1  |   64.25  280 |   64.27  279 |   64.31  285 |   61.81  326  SOCON
 280  Kansas City             =  64.14    7   7   65.91( 348)    0   0  |    0   1  |   64.30  279 |   64.24  280 |   63.28  300 |   62.62  316  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 281  North Dakota            =  64.12    6   8   71.59( 186)    0   0  |    0   1  |   64.00  282 |   64.49  278 |   63.97  289 |   67.70  231  SUMMIT
 282  North Carolina A&T      =  64.11    4   6   67.04( 332)    0   0  |    0   0  |   64.19  281 |   64.02  282 |   63.95  290 |   64.41  290  CAA
 283  Long Island University  =  64.03    2  12   76.90(  39)    0   0  |    0   2  |   63.98  283 |   63.93  287 |   64.42  280 |   65.62  265  NEC
 284  SE Louisiana            =  63.96    6   9   76.19(  47)    0   1  |    0   3  |   63.84  288 |   63.99  283 |   64.46  278 |   69.55  208  SOUTHLAND
 285  Jacksonville            =  63.94    1  10   81.47(  14)    0   3  |    0   3  |   63.92  287 |   63.99  284 |   63.90  291 |   61.98  324  ATLANTIC SUN
 286  Air Force               =  63.94    7   5   64.65( 362)    0   0  |    0   0  |   63.94  286 |   63.77  288 |   64.24  286 |   64.87  284  MOUNTAIN WEST
 287  Little Rock             =  63.93    3   9   73.13( 131)    0   0  |    0   0  |   63.96  285 |   63.97  285 |   63.73  292 |   63.31  303  UAC
 288  Lindenwood              =  63.93    2   9   72.37( 160)    0   1  |    0   2  |   63.96  284 |   63.57  290 |   64.43  279 |   63.12  308  OVC
 289  Southeast Missouri Stat =  63.74    3   8   73.12( 133)    0   0  |    0   0  |   63.66  289 |   63.59  289 |   64.37  283 |   65.62  266  OVC
 290  Brown                   =  63.58    4   8   66.09( 345)    0   0  |    0   0  |   63.49  290 |   63.44  291 |   64.21  288 |   62.68  314  IVY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 291  UNC Asheville           =  63.44    3  10   71.19( 198)    0   0  |    0   0  |   63.18  296 |   63.94  286 |   63.64  294 |   64.36  292  BIG SOUTH
 292  LSU New Orleans         =  63.32    1  10   72.15( 167)    0   3  |    0   3  |   63.16  297 |   63.14  293 |   64.36  284 |   63.26  305  SOUTHLAND
 293  Ball State              =  63.32    2   8   72.54( 152)    0   0  |    0   1  |   63.30  293 |   63.28  292 |   63.46  298 |   63.13  307  MAC
 294  East Texas A&M          =  63.23    3   9   75.51(  62)    0   0  |    0   0  |   63.36  292 |   63.12  294 |   62.88  307 |   66.44  258  SOUTHLAND
 295  Weber State             =  63.21    3   9   75.40(  63)    0   2  |    0   2  |   63.02  299 |   63.05  295 |   64.37  282 |   67.95  225  BIG SKY
 296  Morehead State          =  63.20    4   8   71.03( 205)    0   0  |    0   2  |   63.20  294 |   62.50  307 |   64.53  276 |   64.87  283  OVC
 297  Lehigh                  =  63.15    4   7   69.11( 272)    0   0  |    0   1  |   63.38  291 |   62.57  304 |   63.20  303 |   64.38  291  PATRIOT
 298  Lafayette               =  63.04    3   9   70.90( 210)    0   0  |    0   1  |   63.15  298 |   63.00  296 |   62.67  312 |   61.48  331  PATRIOT
 299  Eastern Kentucky        =  62.98    2   8   71.54( 190)    0   0  |    0   1  |   63.20  295 |   62.57  303 |   62.80  308 |   63.34  301  UAC
 300  Bryant                  =  62.80    4   9   72.49( 155)    0   0  |    0   1  |   62.85  300 |   62.87  298 |   62.47  315 |   62.89  310  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 301  Southern Utah           =  62.80    0  11   76.08(  49)    0   1  |    0   1  |   62.67  301 |   62.70  301 |   63.53  296 |   60.90  339  BIG SKY
 302  Incarnate Word          =  62.75    1  12   77.25(  36)    0   2  |    0   4  |   62.60  303 |   62.55  306 |   63.72  293 |   62.02  322  SOUTHLAND
 303  Mercyhurst              =  62.74    5   8   74.71(  79)    0   0  |    0   3  |   62.63  302 |   62.60  302 |   63.50  297 |   66.97  246  NEC
 304  Robert Morris           =  62.52    2  11   71.98( 170)    0   0  |    0   1  |   62.24  307 |   62.80  299 |   63.23  302 |   64.83  286  HORIZON
 305  Le Moyne                =  62.50    3  10   71.85( 176)    0   1  |    0   2  |   62.39  304 |   62.35  309 |   63.23  301 |   62.25  319  NEC
 306  Stonehill               =  62.46    3   8   74.64(  81)    0   1  |    0   1  |   62.26  306 |   62.57  305 |   63.08  304 |   62.88  311  NEC
 307  Purdue Fort Wayne       =  62.43    4   7   68.77( 287)    0   0  |    0   0  |   62.33  305 |   62.45  308 |   62.80  310 |   65.85  262  HORIZON
 308  Quinnipiac              =  62.38    3   9   70.27( 231)    0   2  |    0   2  |   62.16  308 |   62.90  297 |   62.35  316 |   64.59  289  METRO
 309  Fairleigh Dickinson     =  62.36    6   6   74.80(  78)    0   3  |    0   3  |   62.15  309 |   62.71  300 |   62.63  314 |   67.56  234  NEC
 310  Nicholls                =  62.12    2  10   71.74( 179)    0   1  |    0   1  |   62.03  311 |   62.04  311 |   62.65  313 |   63.89  298  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 311  Stetson                 =  62.10    1  10   82.48(   8)    0   1  |    0   4  |   62.09  310 |   62.08  310 |   62.19  317 |   62.31  318  ATLANTIC SUN
 312  Saint Peter's           =  62.05    2   9   68.98( 278)    0   0  |    0   0  |   61.86  313 |   61.83  313 |   63.30  299 |   62.22  320  METRO
 313  Bucknell                =  62.05    4   9   73.20( 126)    0   1  |    0   1  |   61.94  312 |   61.90  312 |   62.80  309 |   64.86  285  PATRIOT
 314  Manhattan               =  61.94    6   7   65.03( 360)    0   1  |    0   2  |   61.82  315 |   61.70  316 |   62.89  306 |   63.29  304  METRO
 315  Wagner                  =  61.83    2   9   82.25(  11)    0   3  |    0   4  |   61.83  314 |   61.75  314 |   61.99  318 |   63.53  300  NEC
 316  Navy                    =  61.74    5   7   65.39( 355)    0   0  |    0   0  |   61.31  317 |   61.72  315 |   63.64  295 |   67.32  240  PATRIOT
 317  UMBC                    =  61.67    4   9   72.41( 157)    0   0  |    0   3  |   61.51  316 |   61.45  319 |   62.77  311 |   66.48  257  AM. EAST
 318  Hampton                 =  61.39    2   9   69.99( 243)    0   0  |    0   0  |   61.28  318 |   61.35  320 |   61.92  319 |   62.02  323  CAA
 319  Sacred Heart            =  61.33    3  10   68.96( 279)    0   0  |    0   1  |   61.25  320 |   61.25  323 |   61.79  321 |   61.31  334  METRO
 320  Southern Indiana        =  61.29    2   9   70.91( 209)    0   2  |    0   2  |   61.27  319 |   61.26  321 |   61.43  325 |   59.48  344  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 321  Central Connecticut     =  61.25    4   7   70.25( 233)    0   0  |    0   1  |   61.03  325 |   61.46  318 |   61.78  322 |   65.06  279  NEC
 322  Prairie View A&M        =  61.22    0   9   85.12(   3)    0   2  |    0   5  |   61.19  321 |   61.61  317 |   60.65  326 |   61.44  332  SWAC
 323  Southern                =  61.20    0  11   86.93(   1)    0   3  |    0   6  |   61.07  323 |   61.25  322 |   61.66  324 |   62.73  313  SWAC
 324  North Alabama           =  61.02    3   7   72.74( 147)    0   1  |    0   1  |   61.13  322 |   61.11  324 |   60.34  328 |   61.97  325  UAC
 325  West Georgia            =  60.97    3   8   71.88( 174)    0   1  |    0   1  |   60.80  328 |   60.88  327 |   61.86  320 |   62.76  312  UAC
 326  VMI                     =  60.88    4   6   66.80( 335)    0   0  |    0   1  |   61.05  324 |   60.94  326 |   60.03  333 |   58.72  350  SOCON
 327  Detroit Mercy           =  60.83    1   9   75.85(  56)    0   2  |    0   3  |   60.19  332 |   61.11  325 |   63.05  305 |   65.11  277  HORIZON
 328  South Carolina Upstate  =  60.70    3  10   68.83( 282)    0   1  |    0   1  |   60.49  330 |   60.62  328 |   61.76  323 |   60.91  338  BIG SOUTH
 329  New Hampshire           =  60.65    5   9   66.91( 334)    0   0  |    0   1  |   60.83  326 |   60.52  330 |   60.08  330 |   61.04  335  AM. EAST
 330  Chicago State           =  60.47    4  11   76.07(  51)    0   1  |    0   3  |   60.58  329 |   60.12  333 |   60.63  327 |   64.17  295  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 331  UTSA                    =  60.35    4   7   67.72( 323)    0   0  |    0   1  |   60.83  327 |   59.40  338 |   60.01  334 |   62.16  321  AMERICAN
 332  Alabama A&M             =  60.22    3   7   73.36( 121)    0   0  |    0   1  |   60.25  331 |   60.23  332 |   60.05  331 |   62.68  315  SWAC
 333  Army                    =  59.82    4   8   66.10( 344)    0   1  |    0   1  |   59.87  333 |   59.63  335 |   59.99  335 |   61.01  337  PATRIOT
 334  Texas Southern          =  59.77    1  11   80.74(  15)    0   1  |    0   5  |   59.65  334 |   59.91  334 |   60.05  332 |   60.65  341  SWAC
 335  Cleveland State         =  59.59    3   7   73.96( 102)    0   0  |    0   0  |   59.30  339 |   60.24  331 |   59.63  337 |   64.17  294  HORIZON
 336  The Citadel             =  59.57    3   8   72.99( 137)    0   0  |    0   0  |   59.35  338 |   60.58  329 |   58.65  348 |   61.63  330  SOCON
 337  Binghamton              =  59.53    6   6   66.65( 338)    0   0  |    0   1  |   59.61  335 |   59.61  336 |   59.04  342 |   62.55  317  AM. EAST
 338  West Florida            =  59.47    1  11   67.37( 328)    0   0  |    0   0  |   59.53  337 |   59.48  337 |   59.20  341 |   56.50  358  ATLANTIC SUN
 339  UL Monroe               =  59.46    1  11   79.10(  24)    0   2  |    0   5  |   59.60  336 |   59.23  340 |   59.31  339 |   57.19  354  SUN BELT
 340  Norfolk State           =  59.26    1  12   74.09(  99)    0   0  |    0   1  |   59.00  340 |   59.35  339 |   60.20  329 |   59.09  346  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 341  Maine                   =  58.94    4  10   68.23( 302)    0   0  |    0   0  |   59.00  341 |   59.00  341 |   58.57  349 |   60.75  340  AM. EAST
 342  Niagara                 =  58.92    5   7   64.39( 363)    0   1  |    0   2  |   58.80  343 |   58.85  343 |   59.57  338 |   61.40  333  METRO
 343  South Carolina State    =  58.89    3  10   70.50( 222)    0   0  |    0   1  |   58.89  342 |   58.99  342 |   58.72  345 |   58.72  349  MEAC
 344  Jackson State           =  58.61    2  11   83.76(   7)    0   2  |    0   4  |   58.66  344 |   58.59  344 |   58.44  351 |   61.64  329  SWAC
 345  Alabama State           =  58.44    2   9   79.69(  20)    0   0  |    0   3  |   58.39  345 |   58.52  345 |   58.49  350 |   63.32  302  SWAC
 346  New Haven               =  58.30    3   8   69.44( 265)    0   0  |    0   1  |   58.36  346 |   58.27  346 |   58.10  352 |   61.02  336  NEC
 347  Holy Cross              =  58.30    1  11   71.08( 203)    0   0  |    0   2  |   58.01  350 |   58.23  350 |   59.67  336 |   57.24  353  PATRIOT
 348  UAlbany                 =  58.26    3  11   67.34( 329)    0   0  |    0   1  |   58.16  348 |   58.25  348 |   58.68  346 |   59.23  345  AM. EAST
 349  Delaware State          =  58.21    3   8   65.36( 356)    0   1  |    0   1  |   58.26  347 |   58.27  347 |   57.88  353 |   56.99  356  MEAC
 350  Loyola Maryland         =  58.14    2   9   68.92( 280)    0   1  |    0   1  |   57.89  352 |   58.13  352 |   59.25  340 |   59.64  343  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 351  Eastern Illinois        =  58.12    1  11   77.18(  37)    0   3  |    0   4  |   58.01  351 |   58.03  353 |   58.80  343 |   59.00  347  OVC
 352  Western Illinois        =  58.08    1  11   71.69( 180)    0   1  |    0   3  |   58.14  349 |   58.17  351 |   57.66  354 |   53.66  364  OVC
 353  Mount St. Mary's        =  57.87    3   9   67.73( 322)    0   1  |    0   2  |   57.51  355 |   58.24  349 |   58.75  344 |   61.73  327  METRO
 354  Coppin State            =  57.73    1  13   78.76(  26)    0   0  |    0   1  |   57.77  353 |   57.80  355 |   57.43  355 |   54.67  361  MEAC
 355  Mississippi Valley Stat =  57.67    0  12   85.70(   2)    0   2  |    0   4  |   57.77  354 |   57.85  354 |   56.88  358 |   50.43  365  SWAC
 356  NJIT                    =  57.54    3  12   69.76( 252)    0   0  |    0   0  |   57.33  356 |   57.41  356 |   58.66  347 |   59.81  342  AM. EAST
 357  North Carolina Central  =  57.27    0  12   77.58(  32)    0   1  |    0   1  |   57.32  357 |   57.37  357 |   56.89  357 |   54.57  362  MEAC
 358  Gardner-Webb            =  57.07    1  10   75.87(  55)    0   2  |    0   2  |   57.08  358 |   57.09  358 |   57.03  356 |   53.98  363  BIG SOUTH
 359  Rider                   =  54.68    2  10   70.80( 217)    0   2  |    0   2  |   54.50  359 |   54.55  359 |   55.66  359 |   57.40  352  METRO
 360  Morgan State            =  53.87    2  10   67.08( 331)    0   0  |    0   0  |   53.78  360 |   53.91  360 |   54.23  360 |   56.75  357  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.76]       [  3.83]       [  4.09]       [  3.33]
 361  Canisius                =  52.96    3  10   68.45( 295)    0   0  |    0   1  |   52.78  362 |   52.90  362 |   53.83  361 |   58.07  351  METRO
 362  Maryland Eastern Shore  =  52.95    0  15   75.81(  57)    0   0  |    0   0  |   52.92  361 |   53.32  361 |   52.37  363 |   54.70  360  MEAC
 363  Florida A&M             =  51.42    0  12   75.09(  70)    0   1  |    0   1  |   51.15  363 |   51.07  363 |   53.20  362 |   57.06  355  SWAC
 364  Alcorn State            =  49.39    0  13   82.18(  12)    0   3  |    0   5  |   49.13  364 |   49.72  364 |   49.91  364 |   55.48  359  SWAC
 365  Arkansas-Pine Bluff     =  47.25    0  12   85.05(   4)    0   2  |    0   6  |   46.52  365 |   47.79  365 |   49.39  365 |   58.75  348  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         87.05     16   Vanderbilt
   2  BIG 12                      86.69     16   Houston
   3  BIG TEN                     85.94     18   Illinois
   4  BIG EAST                    84.66     11   St. John's
   5  ACC                         83.92     18   Duke
   6  PAC-12                      81.54      9   Utah State
   7  A10                         76.18     14   Saint Louis
   8  MOUNTAIN WEST               75.37     10   Grand Canyon
   9  WCC                         74.67     10   Saint Mary's
  10  AMERICAN                    73.09     13   Wichita State
  11  MVC                         72.51     11   Murray State
  12  CUSA                        71.85     10   Sam Houston
  13  MAC                         70.65     12   Akron
  14  BIG WEST                    70.12     12   UC Santa Barbara
  15  IVY                         69.33      8   Pennsylvania
  16  CAA                         69.22     13   UNC Wilmington
  17  SUN BELT                    68.47     14   Arkansas State
  18  BIG SKY                     68.14     11   Montana State
  19  SOUTHLAND                   68.13     12   McNeese
  20  SUMMIT                      67.42      8   St. Thomas
  21  SOCON                       67.42     11   Tennessee Tech
  22  HORIZON                     65.84     12   Wright State
  23  BIG SOUTH                   65.78      9   High Point
  24  UAC                         65.78      9   Central Arkansas
  25  ATLANTIC SUN                65.09      8   Queens University
  26  OVC                         63.98      9   Tennessee State
  27  PATRIOT                     63.64     10   Boston University
  28  METRO                       62.39     13   Siena
  29  NEC                         61.77      9   Long Island University
  30  AM. EAST                    61.40      9   Vermont
  31  SWAC                        58.42     12   Bethune-Cookman
  32  MEAC                        58.28      8   Howard
```
