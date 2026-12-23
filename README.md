# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- [OLRE, Brady West's NCAA tournament rating (expected tournament wins), revived](docs/OLRE.md)
- [Injury adjustment: a team's rating without a player, from the player ratings](docs/INJURY.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-22. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 22 Tuesday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.84 = 8.8 points. The chance of winning is about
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
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
   1  Illinois                = 103.68   11   1   75.98(  50)    2   1  |    3   1  |  104.23    1 |  103.58    1 |  101.51    1 |   95.04    3  BIG TEN
   2  Houston                 =  96.09   12   1   77.73(  31)    2   1  |    3   1  |   96.32    2 |   96.30    2 |   94.72    4 |   95.09    2  BIG 12
   3  Duke                    =  95.68   11   2   76.19(  45)    3   2  |    3   2  |   95.85    3 |   95.31    4 |   95.62    2 |   95.60    1  ACC
   4  Vanderbilt              =  95.32   13   0   68.80( 283)    0   0  |    1   0  |   95.51    4 |   95.51    3 |   94.13    5 |   92.95    7  SEC
   5  Arizona                 =  95.15   11   2   79.96(  18)    2   2  |    4   2  |   95.19    5 |   95.04    5 |   95.17    3 |   94.70    4  BIG 12
   6  UCLA                    =  93.93   12   1   71.91( 171)    2   0  |    2   1  |   94.25    6 |   93.74    7 |   92.94    6 |   89.40   16  BIG TEN
   7  Utah State              =  93.86   11   2   72.49( 151)    2   0  |    3   0  |   94.10    7 |   93.91    6 |   92.71    9 |   87.69   22  PAC-12
   8  Miami                   =  93.44   11   3   68.31( 298)    1   2  |    3   3  |   93.69    8 |   93.23    9 |   92.74    8 |   86.93   27  ACC
   9  Kansas                  =  93.39   11   2   78.32(  28)    0   2  |    3   2  |   93.67    9 |   93.42    8 |   92.11   11 |   90.59   10  BIG 12
  10  Florida                 =  92.82   11   2   77.36(  34)    1   2  |    3   2  |   92.82   10 |   92.79   10 |   92.89    7 |   93.99    5  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
  11  Nebraska                =  92.54   12   1   71.71( 179)    0   0  |    1   1  |   92.59   12 |   92.64   11 |   92.18   10 |   89.73   13  BIG TEN
  12  Texas                   =  92.41   13   0   68.80( 282)    1   0  |    4   0  |   92.70   11 |   92.18   12 |   91.59   12 |   91.17    8  SEC
  13  St. John's              =  92.16   11   2   75.78(  57)    2   0  |    3   2  |   92.38   13 |   92.06   13 |   91.36   14 |   90.48   11  BIG EAST
  14  Virginia                =  91.87   12   1   73.30( 118)    1   0  |    3   1  |   91.99   14 |   91.88   15 |   91.34   15 |   90.34   12  ACC
  15  UConn                   =  91.81    8   4   79.42(  23)    2   4  |    3   4  |   91.98   15 |   91.90   14 |   90.93   18 |   89.40   15  BIG EAST
  16  BYU                     =  91.62   11   3   74.25(  92)    0   2  |    1   3  |   91.68   16 |   91.67   16 |   91.27   17 |   86.35   33  BIG 12
  17  Michigan State          =  91.30   12   1   74.25(  93)    2   0  |    4   1  |   91.29   17 |   91.33   17 |   91.30   16 |   93.13    6  BIG TEN
  18  Iowa State              =  90.99   10   3   70.91( 209)    0   1  |    3   2  |   90.90   20 |   90.93   18 |   91.52   13 |   89.38   17  BIG 12
  19  Gonzaga                 =  90.89    6   5   82.03(  13)    0   3  |    2   5  |   91.09   18 |   90.68   20 |   90.40   20 |   86.46   32  PAC-12
  20  Texas Tech              =  90.83    9   3   74.31(  91)    1   2  |    2   3  |   91.03   19 |   90.91   19 |   89.83   22 |   87.95   21  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
  21  Indiana                 =  90.48   14   0   72.40( 159)    0   0  |    4   0  |   90.65   21 |   90.33   21 |   90.02   21 |   90.99    9  BIG TEN
  22  Ole Miss                =  89.73   12   1   70.60( 219)    1   1  |    2   1  |   89.91   22 |   89.93   23 |   88.55   24 |   86.58   31  SEC
  23  Michigan                =  89.67    8   5   78.12(  29)    0   2  |    2   3  |   89.36   26 |   89.98   22 |   90.44   19 |   89.10   18  BIG TEN
  24  LSU                     =  89.57   13   0   71.68( 182)    2   0  |    3   0  |   89.83   23 |   89.58   24 |   88.38   25 |   89.58   14  SEC
  25  USC                     =  89.25   13   1   73.90( 102)    1   1  |    1   1  |   89.65   24 |   89.12   25 |   87.74   29 |   86.87   28  BIG TEN
  26  West Virginia           =  89.21   12   2   72.49( 152)    0   2  |    1   2  |   89.52   25 |   89.04   26 |   88.23   26 |   86.79   29  BIG 12
  27  Marquette               =  88.89    9   4   72.77( 143)    0   2  |    0   3  |   89.32   27 |   88.47   28 |   87.80   28 |   80.36   72  BIG EAST
  28  Alabama                 =  88.54    8   5   82.47(  10)    1   3  |    1   5  |   88.55   29 |   88.71   27 |   88.18   27 |   87.42   23  SEC
  29  Texas A&M               =  88.39   12   1   68.45( 293)    0   0  |    3   0  |   88.79   28 |   88.03   30 |   87.38   33 |   87.41   24  SEC
  30  Auburn                  =  88.05    9   4   72.16( 166)    0   1  |    0   2  |   88.17   30 |   88.03   29 |   87.58   32 |   82.97   51  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
  31  Tennessee               =  87.57   10   3   75.06(  72)    2   0  |    2   3  |   87.48   32 |   87.67   31 |   87.73   30 |   88.10   20  SEC
  32  Purdue                  =  87.36    8   6   77.30(  35)    0   2  |    1   3  |   87.19   35 |   87.03   36 |   88.73   23 |   83.75   48  BIG TEN
  33  Oklahoma State          =  87.33   10   3   73.72( 107)    0   0  |    2   2  |   87.75   31 |   87.08   35 |   85.99   39 |   82.46   55  BIG 12
  34  Arkansas                =  87.28    9   4   71.23( 197)    0   4  |    0   4  |   87.18   36 |   87.31   33 |   87.65   31 |   86.72   30  SEC
  35  San Diego State         =  87.25   10   2   74.86(  76)    1   2  |    1   2  |   87.36   34 |   87.28   34 |   86.72   34 |   84.91   39  PAC-12
  36  Baylor                  =  87.25    8   3   74.97(  74)    0   2  |    1   3  |   87.41   33 |   87.42   32 |   86.22   36 |   84.25   46  BIG 12
  37  Louisville              =  86.79    9   4   79.55(  22)    2   2  |    4   3  |   86.96   37 |   86.50   39 |   86.58   35 |   88.27   19  ACC
  38  TCU                     =  86.77   11   2   69.91( 246)    1   0  |    2   2  |   86.92   38 |   86.84   37 |   85.97   40 |   85.82   36  BIG 12
  39  Iowa                    =  86.72    9   4   74.87(  75)    0   2  |    2   3  |   86.81   39 |   86.79   38 |   86.17   37 |   85.37   37  BIG TEN
  40  Cincinnati              =  85.84   12   1   70.26( 233)    0   0  |    0   1  |   85.94   40 |   85.93   40 |   85.27   42 |   86.19   34  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
  41  Syracuse                =  85.53   11   2   65.06( 359)    0   2  |    0   2  |   85.53   41 |   85.30   42 |   85.96   41 |   82.12   59  ACC
  42  NC State                =  85.45   10   4   71.12( 201)    0   1  |    2   1  |   85.49   42 |   85.50   41 |   85.21   43 |   83.10   50  ACC
  43  Ohio State              =  85.27    8   6   75.23(  66)    1   4  |    1   4  |   85.36   43 |   85.27   43 |   84.88   45 |   82.21   58  BIG TEN
  44  Kentucky                =  85.18   10   3   73.51( 113)    1   2  |    2   2  |   85.24   44 |   84.57   45 |   86.09   38 |   87.00   26  SEC
  45  Saint Mary's            =  84.71   10   4   75.13(  68)    1   1  |    1   2  |   84.96   45 |   84.61   44 |   83.84   49 |   84.49   42  WCC
  46  SMU                     =  84.69   12   2   69.75( 253)    0   2  |    1   2  |   84.78   46 |   84.31   50 |   85.03   44 |   85.99   35  ACC
  47  Minnesota               =  84.37    9   4   73.47( 114)    0   2  |    2   3  |   84.56   48 |   84.52   47 |   83.22   54 |   81.64   63  BIG TEN
  48  Creighton               =  84.35   10   4   80.65(  16)    3   1  |    5   2  |   84.56   47 |   84.16   51 |   83.82   50 |   84.45   43  BIG EAST
  49  Murray State            =  84.19   13   1   68.09( 308)    0   0  |    0   1  |   84.26   50 |   84.36   49 |   83.63   52 |   81.60   64  MVC
  50  Grand Canyon            =  84.10   11   2   71.42( 193)    0   1  |    0   2  |   84.19   51 |   84.03   52 |   83.87   48 |   84.27   45  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
  51  Saint Louis             =  83.95    9   4   70.17( 239)    0   0  |    0   2  |   84.30   49 |   83.17   58 |   83.93   47 |   82.72   53  A10
  52  Pittsburgh              =  83.95   13   1   71.50( 191)    0   0  |    0   1  |   84.03   52 |   84.54   46 |   82.54   60 |   84.91   38  ACC
  53  North Carolina          =  83.89    9   4   75.14(  67)    0   0  |    1   3  |   83.80   53 |   84.37   48 |   83.40   53 |   84.03   47  ACC
  54  Seton Hall              =  83.71   12   1   71.83( 176)    0   0  |    1   1  |   83.74   54 |   83.70   53 |   83.63   51 |   87.31   25  BIG EAST
  55  Wisconsin               =  83.65    8   5   74.84(  77)    0   0  |    1   3  |   83.55   55 |   83.46   55 |   84.43   46 |   82.61   54  BIG TEN
  56  Virginia Tech           =  83.36   11   3   70.57( 221)    0   1  |    1   3  |   83.45   56 |   83.52   54 |   82.65   59 |   82.84   52  ACC
  57  Wake Forest             =  83.19   10   4   68.46( 292)    0   2  |    0   3  |   83.24   58 |   83.20   56 |   82.98   57 |   80.13   73  ACC
  58  Xavier                  =  83.00   10   4   73.17( 125)    0   1  |    2   4  |   83.21   60 |   83.19   57 |   81.74   65 |   81.01   65  BIG EAST
  59  George Washington       =  82.98   11   2   66.68( 337)    1   0  |    1   0  |   83.21   59 |   82.60   66 |   82.72   58 |   80.61   69  A10
  60  Georgia                 =  82.93   10   3   68.68( 290)    0   1  |    0   2  |   82.93   61 |   82.78   60 |   83.19   56 |   84.55   41  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
  61  Villanova               =  82.92    9   4   76.79(  40)    1   1  |    1   2  |   82.86   62 |   82.89   59 |   83.21   55 |   84.69   40  BIG EAST
  62  Missouri                =  82.90    8   6   72.89( 140)    0   4  |    1   4  |   83.38   57 |   82.63   63 |   81.38   75 |   79.42   80  SEC
  63  Boise State             =  82.55    8   4   72.72( 146)    0   1  |    0   1  |   82.49   67 |   82.71   61 |   82.49   61 |   79.88   76  PAC-12
  64  DePaul                  =  82.52    9   4   70.41( 226)    0   1  |    1   2  |   82.68   63 |   82.61   65 |   81.70   68 |   79.62   78  BIG EAST
  65  Florida State           =  82.51   10   4   68.62( 291)    0   2  |    0   4  |   82.67   64 |   82.66   62 |   81.58   71 |   80.60   70  ACC
  66  VCU                     =  82.51   10   3   68.74( 288)    0   0  |    0   0  |   82.54   66 |   82.53   67 |   82.37   62 |   82.07   60  A10
  67  New Mexico              =  82.50    9   3   73.21( 122)    1   0  |    2   0  |   82.63   65 |   82.63   64 |   81.73   66 |   83.28   49  MOUNTAIN WEST
  68  Notre Dame              =  82.22   11   3   71.53( 190)    0   2  |    2   3  |   82.40   68 |   82.37   68 |   81.14   76 |   82.35   57  ACC
  69  Mississippi State       =  82.06    9   4   73.73( 106)    0   0  |    0   1  |   82.30   69 |   82.16   69 |   80.88   79 |   78.62   86  SEC
  70  Nevada                  =  82.04   10   2   73.04( 133)    0   0  |    1   0  |   82.11   71 |   82.10   70 |   81.66   69 |   82.45   56  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
  71  Providence              =  82.03    8   6   76.57(  41)    0   3  |    0   4  |   82.16   70 |   81.87   71 |   81.72   67 |   79.35   82  BIG EAST
  72  Wichita State           =  81.85    9   3   71.96( 169)    0   1  |    1   1  |   82.04   72 |   81.85   72 |   81.02   77 |   80.80   66  AMERICAN
  73  California              =  81.77   10   3   68.76( 286)    0   3  |    1   3  |   81.81   73 |   81.76   73 |   81.64   70 |   81.68   62  ACC
  74  Colorado                =  81.72    7   6   73.27( 119)    0   0  |    0   3  |   81.81   74 |   81.38   77 |   82.00   64 |   76.74  104  BIG 12
  75  Arizona State           =  81.61    9   3   69.97( 245)    0   1  |    0   1  |   81.64   75 |   81.64   74 |   81.40   74 |   80.54   71  BIG 12
  76  UCF                     =  81.58    8   6   72.41( 158)    0   2  |    0   2  |   81.50   76 |   81.52   76 |   82.05   63 |   78.14   91  BIG 12
  77  Santa Clara             =  81.09    9   5   75.09(  70)    0   0  |    0   2  |   81.04   77 |   81.03   78 |   81.42   72 |   81.74   61  WCC
  78  Rutgers                 =  80.80    8   4   69.89( 248)    1   2  |    1   2  |   80.96   79 |   80.92   82 |   79.90   83 |   77.82   95  BIG TEN
  79  Memphis                 =  80.79    8   5   80.17(  17)    1   2  |    2   4  |   81.02   78 |   80.85   83 |   79.68   86 |   79.89   75  AMERICAN
  80  Oregon State            =  80.69   13   1   66.69( 336)    0   0  |    0   0  |   80.92   80 |   80.96   80 |   79.22   89 |   79.91   74  PAC-12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
  81  High Point              =  80.63   13   1   67.12( 329)    0   1  |    0   1  |   80.66   81 |   81.01   79 |   79.84   84 |   84.30   44  BIG SOUTH
  82  Butler                  =  80.62    8   5   70.74( 218)    0   1  |    0   1  |   80.60   83 |   80.96   81 |   80.09   81 |   77.86   94  BIG EAST
  83  Seattle U               =  80.62   10   3   67.99( 311)    0   0  |    0   0  |   80.16   86 |   81.62   75 |   80.72   80 |   76.37  107  WCC
  84  Oklahoma                =  80.52    8   5   70.23( 235)    0   0  |    2   2  |   80.31   85 |   80.53   85 |   81.41   73 |   79.39   81  SEC
  85  Tulsa                   =  80.50    8   4   70.18( 237)    0   1  |    0   1  |   80.47   84 |   80.35   86 |   80.88   78 |   78.80   85  AMERICAN
  86  Oregon                  =  80.46    7   5   74.38(  89)    0   4  |    0   4  |   80.65   82 |   80.59   84 |   79.39   88 |   77.73   96  BIG TEN
  87  South Florida           =  80.02    9   5   71.34( 194)    0   0  |    0   1  |   80.08   88 |   80.02   87 |   79.76   85 |   79.43   79  AMERICAN
  88  Wyoming                 =  79.92    9   4   70.86( 214)    0   0  |    0   0  |   80.14   87 |   79.81   88 |   79.16   91 |   77.57   99  MOUNTAIN WEST
  89  Stanford                =  79.79   10   4   71.00( 205)    0   0  |    0   1  |   79.79   89 |   79.66   89 |   80.06   82 |   79.78   77  ACC
  90  South Carolina          =  79.61   11   2   67.72( 321)    0   1  |    1   1  |   79.70   90 |   79.62   90 |   79.17   90 |   80.71   67  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
  91  Davidson                =  79.27   12   2   68.44( 295)    0   0  |    0   0  |   79.33   92 |   79.26   91 |   79.01   92 |   78.60   87  A10
  92  Maryland                =  79.20    6   7   76.21(  44)    0   2  |    1   4  |   79.42   91 |   79.06   92 |   78.49   96 |   74.91  121  BIG TEN
  93  Washington              =  79.08    6   6   75.27(  65)    0   3  |    0   4  |   79.04   94 |   78.97   93 |   79.45   87 |   78.54   88  BIG TEN
  94  Texas State             =  78.82   13   2   66.63( 340)    0   1  |    0   1  |   79.08   93 |   78.89   94 |   77.60   99 |   76.91  102  PAC-12
  95  Georgetown              =  78.79    9   4   67.47( 324)    0   2  |    0   2  |   78.85   95 |   78.81   95 |   78.52   95 |   79.02   84  BIG EAST
  96  Clemson                 =  78.33    7   7   73.83( 104)    0   1  |    0   4  |   78.21   96 |   78.23   96 |   79.00   93 |   78.33   89  ACC
  97  Akron                   =  77.98    6   3   69.37( 264)    0   0  |    0   0  |   77.88   98 |   77.89   98 |   78.54   94 |   76.94  101  MAC
  98  George Mason            =  77.94   11   2   63.45( 365)    0   0  |    0   0  |   78.00   97 |   77.96   97 |   77.62   98 |   77.58   98  A10
  99  Colorado State          =  77.44    9   5   73.96(  99)    0   1  |    0   1  |   77.37  100 |   77.53   99 |   77.56  100 |   78.31   90  PAC-12
 100  McNeese                 =  77.43    9   2   70.24( 234)    0   0  |    0   0  |   77.35  101 |   77.37  101 |   77.85   97 |   80.66   68  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 101  UC Santa Barbara        =  77.35    8   2   68.04( 309)    0   0  |    0   0  |   77.53   99 |   77.52  100 |   76.27  109 |   75.85  112  BIG WEST
 102  Illinois State          =  77.15    6   6   73.36( 117)    0   0  |    0   3  |   77.12  103 |   77.20  103 |   77.20  101 |   75.30  117  MVC
 103  Wright State            =  77.04    7   5   71.58( 187)    0   0  |    0   0  |   77.25  102 |   77.29  102 |   75.65  112 |   74.03  134  HORIZON
 104  Sam Houston             =  76.94    5   6   79.70(  21)    0   1  |    0   2  |   77.05  104 |   76.87  106 |   76.57  105 |   75.82  113  CUSA
 105  Boston College          =  76.93   11   3   65.70( 352)    0   0  |    0   1  |   77.04  105 |   77.00  104 |   76.31  108 |   76.79  103  ACC
 106  UC Irvine               =  76.87    7   3   72.69( 147)    0   0  |    0   0  |   76.84  106 |   76.93  105 |   76.89  102 |   77.28  100  BIG WEST
 107  Miami (OH)              =  76.73    9   2   69.80( 251)    0   0  |    0   0  |   76.75  107 |   76.74  107 |   76.65  104 |   79.25   83  MAC
 108  UNC Wilmington          =  76.29   10   1   68.28( 299)    0   0  |    0   0  |   76.27  109 |   76.31  108 |   76.34  107 |   78.10   92  CAA
 109  Western Kentucky        =  76.28    7   4   73.52( 111)    0   1  |    0   1  |   76.48  108 |   76.27  110 |   75.41  114 |   75.31  116  CUSA
 110  Dayton                  =  76.25    6   7   71.04( 204)    0   0  |    0   1  |   76.08  111 |   76.30  109 |   76.88  103 |   74.09  131  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 111  Kansas State            =  76.17    7   6   73.95( 100)    0   2  |    1   3  |   76.20  110 |   75.97  112 |   76.42  106 |   76.48  105  BIG 12
 112  UNLV                    =  76.01    7   6   75.73(  58)    0   1  |    0   4  |   76.05  112 |   76.01  111 |   75.81  111 |   76.37  108  MOUNTAIN WEST
 113  Saint Joseph's          =  75.68   10   2   66.45( 343)    0   0  |    0   0  |   75.65  114 |   75.64  113 |   75.84  110 |   78.06   93  A10
 114  Tennessee Tech          =  75.42    9   3   71.05( 203)    0   2  |    0   2  |   75.94  113 |   74.71  120 |   74.52  121 |   72.56  155  SOCON
 115  Charlotte               =  75.41   11   2   68.90( 280)    0   0  |    0   0  |   75.48  115 |   75.45  115 |   75.00  116 |   77.62   97  AMERICAN
 116  Montana State           =  75.32    4   6   77.47(  33)    0   2  |    0   3  |   75.34  116 |   75.54  114 |   74.84  117 |   72.96  145  BIG SKY
 117  Rhode Island            =  75.14   10   2   65.55( 353)    0   0  |    0   0  |   75.27  117 |   75.07  116 |   74.69  120 |   75.82  114  A10
 118  Penn State              =  74.93    9   5   68.71( 289)    0   2  |    0   2  |   75.10  118 |   75.04  117 |   74.02  127 |   75.46  115  BIG TEN
 119  Liberty                 =  74.87    7   4   69.78( 252)    0   0  |    0   0  |   74.81  119 |   74.73  118 |   75.38  115 |   74.54  126  CUSA
 120  St. Bonaventure         =  74.64    9   4   66.79( 335)    0   0  |    0   0  |   74.77  120 |   74.72  119 |   73.89  128 |   74.04  133  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 121  Belmont                 =  74.61    7   5   71.93( 170)    0   0  |    0   0  |   74.46  122 |   74.45  122 |   75.58  113 |   76.47  106  MVC
 122  Stephen F. Austin       =  74.52    6   5   71.18( 199)    0   0  |    0   1  |   74.47  121 |   74.48  121 |   74.81  118 |   74.90  122  SOUTHLAND
 123  Pacific                 =  74.35    8   5   69.56( 260)    0   0  |    0   0  |   74.29  123 |   74.31  123 |   74.69  119 |   74.34  128  WCC
 124  Arkansas State          =  74.09   10   3   66.04( 346)    0   0  |    0   1  |   73.93  127 |   74.24  124 |   74.50  123 |   74.95  120  SUN BELT
 125  Kennesaw State          =  74.07    7   3   68.99( 276)    0   0  |    0   1  |   74.05  125 |   73.87  126 |   74.52  122 |   74.72  124  CUSA
 126  Northwestern            =  74.01    6   7   74.50(  87)    0   2  |    0   3  |   73.92  128 |   74.02  125 |   74.38  124 |   76.08  109  BIG TEN
 127  Cal State Fullerton     =  73.91    6   4   72.88( 141)    0   2  |    0   3  |   74.05  124 |   73.73  129 |   73.62  129 |   73.60  140  BIG WEST
 128  Richmond                =  73.86    8   5   69.85( 249)    0   0  |    0   0  |   74.00  126 |   73.76  128 |   73.44  130 |   73.38  142  A10
 129  UIC                     =  73.72    8   4   66.67( 338)    0   0  |    0   1  |   73.63  134 |   73.63  130 |   74.31  125 |   74.62  125  MVC
 130  St. Thomas              =  73.70    7   8   69.70( 254)    0   0  |    0   1  |   73.70  132 |   73.54  134 |   74.04  126 |   70.85  179  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 131  Furman                  =  73.70    9   3   67.81( 318)    0   0  |    0   0  |   73.75  130 |   73.78  127 |   73.30  133 |   73.64  139  SOCON
 132  James Madison           =  73.67    9   4   68.21( 305)    0   0  |    0   1  |   73.84  129 |   73.60  133 |   73.07  137 |   72.78  150  SUN BELT
 133  App State               =  73.57    7   5   73.73( 105)    0   0  |    0   2  |   73.66  133 |   73.62  131 |   73.05  139 |   73.93  136  SUN BELT
 134  San Diego               =  73.53    9   4   70.89( 212)    0   1  |    0   1  |   73.73  131 |   73.61  132 |   72.56  148 |   74.46  127  WCC
 135  Loyola Chicago          =  73.36    7   5   71.47( 192)    0   0  |    0   0  |   73.46  135 |   73.47  135 |   72.70  145 |   71.42  171  A10
 136  Central Arkansas        =  73.28    6   4   79.17(  24)    0   2  |    0   4  |   73.39  136 |   73.29  137 |   72.79  141 |   75.92  111  UAC
 137  Portland State          =  73.24    5   5   76.46(  43)    0   0  |    0   1  |   73.19  137 |   73.31  136 |   73.30  134 |   73.91  137  BIG SKY
 138  Southern Illinois       =  73.08    6   6   69.05( 273)    0   0  |    0   0  |   73.03  140 |   73.02  140 |   73.43  131 |   71.34  172  MVC
 139  Fordham                 =  73.06   10   2   65.28( 357)    0   1  |    0   1  |   73.06  139 |   73.17  138 |   72.85  140 |   75.97  110  A10
 140  San Francisco           =  72.98    8   6   71.69( 181)    0   0  |    0   0  |   72.93  141 |   72.91  142 |   73.30  135 |   74.33  129  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 141  Old Dominion            =  72.95    8   4   70.44( 225)    0   1  |    0   1  |   73.14  138 |   72.91  141 |   72.25  154 |   72.65  152  SUN BELT
 142  Washington State        =  72.92    5   9   75.55(  61)    0   1  |    0   2  |   72.90  142 |   73.07  139 |   72.71  144 |   71.62  165  PAC-12
 143  Hawai'i                 =  72.76    6   4   67.91( 313)    0   0  |    0   0  |   72.62  146 |   72.74  144 |   73.39  132 |   73.75  138  MOUNTAIN WEST
 144  Pennsylvania            =  72.72    8   4   68.25( 300)    0   1  |    0   1  |   72.66  144 |   72.66  145 |   73.06  138 |   74.04  132  IVY
 145  Marshall                =  72.69    6   6   69.35( 266)    0   0  |    0   1  |   72.80  143 |   72.83  143 |   71.95  156 |   69.87  201  SUN BELT
 146  North Texas             =  72.59    7   5   69.68( 256)    0   0  |    0   0  |   72.62  145 |   72.64  146 |   72.38  151 |   72.86  146  AMERICAN
 147  Utah Valley             =  72.49    5   5   72.55( 150)    0   0  |    0   0  |   72.46  148 |   72.45  150 |   72.69  146 |   75.01  118  BIG WEST
 148  Siena                   =  72.44   10   4   69.90( 247)    0   1  |    0   1  |   72.42  149 |   72.51  149 |   72.41  150 |   74.85  123  METRO
 149  William & Mary          =  72.42    6   5   73.51( 112)    0   2  |    0   2  |   72.31  151 |   72.57  148 |   72.57  147 |   73.98  135  CAA
 150  Towson                  =  72.37    6   6   71.62( 184)    0   0  |    0   0  |   72.47  147 |   72.10  153 |   72.45  149 |   72.05  158  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 151  Temple                  =  72.34    7   6   71.17( 200)    0   0  |    0   0  |   72.15  152 |   72.39  151 |   73.10  136 |   72.70  151  AMERICAN
 152  Valparaiso              =  72.27    7   4   68.22( 303)    0   0  |    1   0  |   72.33  150 |   72.21  152 |   72.13  155 |   73.58  141  MVC
 153  Kent State              =  72.21    8   3   70.19( 236)    0   0  |    0   0  |   71.93  153 |   72.57  147 |   72.72  143 |   74.98  119  MAC
 154  Yale                    =  71.97    5   6   73.71( 108)    0   0  |    0   1  |   71.83  154 |   71.87  154 |   72.75  142 |   74.25  130  IVY
 155  Campbell                =  71.77    6   7   74.14(  95)    0   1  |    0   2  |   71.67  155 |   71.74  155 |   72.25  153 |   71.49  168  CAA
 156  Tennessee State         =  71.68    4   4   73.54( 110)    0   0  |    0   3  |   71.66  156 |   71.64  156 |   71.80  160 |   70.91  177  OVC
 157  San José State          =  71.62    8   5   67.84( 317)    0   0  |    0   0  |   71.58  157 |   71.61  157 |   71.84  158 |   71.58  166  MOUNTAIN WEST
 158  Florida Atlantic        =  71.51    5   6   73.12( 129)    0   0  |    0   0  |   71.53  158 |   71.51  158 |   71.41  166 |   73.02  144  AMERICAN
 159  Utah                    =  71.43    7   6   68.38( 296)    0   0  |    0   1  |   71.37  160 |   71.36  159 |   71.82  159 |   72.57  154  BIG 12
 160  Rice                    =  71.31    7   5   70.35( 228)    0   0  |    0   0  |   71.39  159 |   71.36  160 |   70.85  175 |   71.01  176  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 161  Charleston              =  71.27    5   6   72.04( 168)    0   0  |    0   0  |   71.27  161 |   71.31  161 |   71.18  167 |   71.44  170  CAA
 162  Cornell                 =  71.22    5   5   68.03( 310)    0   0  |    0   1  |   71.16  163 |   71.10  163 |   71.68  162 |   70.27  188  IVY
 163  Drake                   =  71.20    7   6   69.29( 267)    0   1  |    0   1  |   71.13  165 |   71.19  162 |   71.54  164 |   70.82  180  MVC
 164  Idaho                   =  71.13    2   7   73.23( 120)    0   0  |    0   0  |   71.00  170 |   71.06  165 |   71.84  157 |   68.63  220  BIG SKY
 165  Florida International   =  71.08    7   4   68.76( 287)    0   0  |    0   0  |   71.07  168 |   70.82  174 |   71.56  163 |   72.30  156  CUSA
 166  Middle Tennessee        =  71.08    6   5   72.94( 137)    0   1  |    0   2  |   70.99  171 |   70.92  171 |   71.72  161 |   73.24  143  CUSA
 167  Pepperdine              =  71.03    8   4   67.44( 325)    0   0  |    0   0  |   71.08  167 |   71.06  164 |   70.78  178 |   70.04  192  WCC
 168  Georgia Tech            =  71.01    8   6   66.00( 347)    0   1  |    0   2  |   70.95  172 |   71.05  166 |   71.17  168 |   71.47  169  ACC
 169  South Dakota State      =  71.00    8   4   67.76( 319)    0   0  |    0   0  |   71.06  169 |   71.03  167 |   70.71  182 |   72.05  159  SUMMIT
 170  UT Martin               =  70.98    5   7   73.19( 124)    0   0  |    0   0  |   71.19  162 |   70.97  169 |   70.09  194 |   69.50  211  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 171  Texas A&M-Corpus Christ =  70.96    5   6   74.98(  73)    0   0  |    0   0  |   70.94  173 |   70.93  170 |   71.14  169 |   71.73  162  SOUTHLAND
 172  Columbia                =  70.96    8   4   64.91( 361)    0   1  |    0   1  |   71.16  164 |   70.64  184 |   70.70  183 |   71.51  167  IVY
 173  Toledo                  =  70.94    6   6   71.85( 175)    0   1  |    0   1  |   70.87  174 |   71.02  168 |   71.04  171 |   72.82  147  MAC
 174  UT Rio Grande Valley    =  70.92    5   6   71.86( 173)    0   0  |    0   0  |   70.81  176 |   70.85  173 |   71.51  165 |   71.80  160  SOUTHLAND
 175  Northern Iowa           =  70.91    4   8   74.19(  94)    0   2  |    0   2  |   70.63  182 |   70.81  175 |   72.29  152 |   72.81  148  MVC
 176  Lamar                   =  70.87    5   6   69.18( 269)    0   0  |    0   0  |   71.09  166 |   70.64  183 |   70.36  189 |   68.32  223  SOUTHLAND
 177  Boston University       =  70.79    8   4   69.14( 271)    0   0  |    0   0  |   70.83  175 |   70.70  181 |   70.79  177 |   71.07  174  PATRIOT
 178  Duquesne                =  70.76    7   5   63.45( 364)    0   0  |    0   0  |   70.73  180 |   70.79  177 |   70.84  176 |   70.51  185  A10
 179  Bowling Green           =  70.73    5   6   69.70( 255)    0   1  |    0   1  |   70.62  183 |   70.87  172 |   70.97  173 |   70.51  184  MAC
 180  Cal State Northridge    =  70.68    5   5   70.16( 241)    0   0  |    0   0  |   70.60  185 |   70.65  182 |   71.06  170 |   70.81  181  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 181  Bethune-Cookman         =  70.68    1  11   84.68(   5)    0   2  |    0   6  |   70.72  181 |   70.71  180 |   70.41  188 |   65.57  269  SWAC
 182  Delaware                =  70.67    6   5   72.32( 163)    0   1  |    0   1  |   70.77  178 |   70.72  179 |   70.15  191 |   70.04  191  CUSA
 183  Colgate                 =  70.66    5   7   75.31(  63)    0   1  |    0   2  |   70.79  177 |   70.27  191 |   70.86  174 |   70.00  194  PATRIOT
 184  Stony Brook             =  70.62    7   4   65.90( 349)    0   0  |    0   1  |   70.61  184 |   70.61  185 |   70.65  184 |   69.93  199  CAA
 185  Western Michigan        =  70.60    6   4   70.33( 229)    0   1  |    0   1  |   70.75  179 |   70.81  176 |   69.56  200 |   69.94  198  MAC
 186  Louisiana Tech          =  70.47    8   5   69.03( 274)    0   1  |    0   1  |   70.47  186 |   70.45  186 |   70.49  186 |   72.58  153  SUN BELT
 187  Fresno State            =  70.45    8   5   67.43( 326)    0   0  |    0   0  |   70.25  190 |   70.73  178 |   70.75  181 |   72.79  149  PAC-12
 188  East Tennessee State    =  70.42    8   5   67.88( 315)    0   0  |    0   1  |   70.39  188 |   70.41  188 |   70.55  185 |   72.16  157  SOCON
 189  Ohio                    =  70.39    7   3   68.16( 306)    0   0  |    0   1  |   70.44  187 |   70.42  187 |   70.11  193 |   71.76  161  MAC
 190  Eastern Michigan        =  70.26    6   5   70.55( 222)    0   0  |    0   1  |   70.31  189 |   70.14  192 |   70.24  190 |   70.39  186  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 191  New Mexico State        =  70.18    2   8   76.12(  46)    0   1  |    0   3  |   70.08  193 |   70.08  193 |   70.76  180 |   67.86  228  CUSA
 192  UTEP                    =  70.16    7   4   66.57( 341)    0   0  |    0   0  |   70.22  191 |   70.32  190 |   69.62  199 |   69.70  206  MOUNTAIN WEST
 193  Hofstra                 =  70.16    3   9   72.91( 139)    0   1  |    0   3  |   69.91  196 |   70.39  189 |   70.78  179 |   69.20  214  CAA
 194  Loyola Marymount        =  70.12    6   8   69.48( 262)    0   0  |    0   0  |   70.15  192 |   70.04  194 |   70.14  192 |   69.80  204  WCC
 195  UAB                     =  70.06    6   7   69.17( 270)    0   0  |    0   0  |   70.01  194 |   69.97  197 |   70.47  187 |   71.66  164  AMERICAN
 196  UC Davis                =  69.99    7   5   65.71( 351)    0   0  |    0   0  |   69.74  199 |   70.01  196 |   71.03  172 |   69.85  203  MOUNTAIN WEST
 197  Massachusetts           =  69.96    6   5   68.32( 297)    0   0  |    0   0  |   69.98  195 |   70.02  195 |   69.78  197 |   70.08  190  MAC
 198  Princeton               =  69.75    6   6   71.59( 186)    0   0  |    0   0  |   69.82  197 |   69.82  199 |   69.26  203 |   69.54  210  IVY
 199  Queens University       =  69.64    8   8   73.14( 127)    0   3  |    0   5  |   69.41  202 |   69.93  198 |   70.07  195 |   71.70  163  ATLANTIC SUN
 200  Mercer                  =  69.58    5   8   76.47(  42)    0   0  |    0   1  |   69.57  200 |   69.54  201 |   69.72  198 |   70.76  182  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 201  Northern Illinois       =  69.55    8   5   72.23( 165)    0   1  |    0   2  |   69.78  198 |   69.61  200 |   68.44  216 |   69.43  212  HORIZON
 202  Houston Christian       =  69.48    7   4   65.50( 354)    0   0  |    0   1  |   69.49  201 |   69.50  202 |   69.37  202 |   67.94  226  SOUTHLAND
 203  Merrimack               =  69.21    5   8   70.14( 242)    0   2  |    0   2  |   69.12  203 |   69.09  204 |   69.86  196 |   67.80  229  METRO
 204  Buffalo                 =  69.15    3   8   73.45( 115)    0   0  |    0   0  |   69.09  204 |   69.11  203 |   69.51  201 |   67.59  234  MAC
 205  Florida Gulf Coast      =  68.97    4   8   70.94( 206)    0   0  |    0   0  |   69.08  205 |   68.82  206 |   68.74  209 |   65.95  261  ATLANTIC SUN
 206  Portland                =  68.79    5   8   72.33( 161)    0   0  |    0   0  |   68.71  210 |   68.80  207 |   69.12  204 |   69.54  209  WCC
 207  Denver                  =  68.79    4   9   73.22( 121)    0   1  |    0   1  |   68.85  206 |   68.74  208 |   68.61  212 |   66.85  249  WCC
 208  American University     =  68.76    6   7   72.61( 148)    0   0  |    0   1  |   68.84  207 |   68.74  210 |   68.47  215 |   68.90  217  PATRIOT
 209  Cal Poly                =  68.74    2   8   78.89(  26)    0   1  |    0   2  |   68.72  209 |   68.74  209 |   68.87  208 |   67.51  235  BIG WEST
 210  UT Arlington            =  68.62    4   6   72.42( 157)    0   0  |    0   1  |   68.49  211 |   69.09  205 |   68.30  222 |   70.51  183  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 211  Elon                    =  68.61    5   7   72.72( 145)    0   0  |    0   1  |   68.74  208 |   68.63  212 |   68.02  226 |   68.47  222  CAA
 212  Eastern Washington      =  68.51    2   9   78.08(  30)    0   0  |    0   0  |   68.29  214 |   68.73  211 |   69.06  205 |   69.19  215  BIG SKY
 213  Samford                 =  68.47    5   5   70.89( 213)    0   0  |    0   0  |   68.45  212 |   68.46  214 |   68.53  214 |   69.78  205  SOCON
 214  Tulane                  =  68.43    6   7   66.95( 331)    0   0  |    0   0  |   68.42  213 |   68.36  216 |   68.62  211 |   66.79  251  AMERICAN
 215  Jacksonville State      =  68.32    6   6   70.47( 224)    0   1  |    0   1  |   68.21  217 |   68.29  217 |   68.88  207 |   70.89  178  CUSA
 216  Green Bay               =  68.32    4   8   72.32( 162)    0   0  |    0   1  |   68.23  216 |   68.47  213 |   68.42  218 |   67.44  237  HORIZON
 217  Northwestern State      =  68.20    4   7   75.08(  71)    0   0  |    0   3  |   68.11  218 |   68.12  220 |   68.72  210 |   67.48  236  SOUTHLAND
 218  Northern Arizona        =  68.17    2   8   82.26(  11)    0   2  |    0   4  |   68.26  215 |   68.24  218 |   67.64  233 |   65.06  280  BIG SKY
 219  Howard                  =  68.07    7   7   68.11( 307)    0   0  |    0   0  |   67.94  221 |   68.42  215 |   67.94  228 |   69.57  208  MEAC
 220  Georgia State           =  68.01    4   9   69.59( 258)    0   0  |    0   0  |   68.07  219 |   68.12  219 |   67.56  236 |   63.03  308  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 221  Northeastern            =  68.00    5   9   74.67(  81)    0   1  |    0   1  |   68.05  220 |   67.98  222 |   67.85  230 |   67.26  243  CAA
 222  Western Carolina        =  67.88    3   7   76.91(  38)    0   1  |    0   1  |   67.82  223 |   68.02  221 |   67.88  229 |   67.89  227  SOCON
 223  Cal State Bakersfield   =  67.80    5   5   70.31( 230)    0   0  |    0   0  |   67.91  222 |   67.92  223 |   67.10  242 |   65.57  270  BIG WEST
 224  Oral Roberts            =  67.75    4   6   75.96(  51)    0   0  |    0   3  |   67.82  224 |   67.85  224 |   67.30  240 |   67.79  230  SUMMIT
 225  Utah Tech               =  67.68    4   7   75.95(  52)    0   1  |    0   1  |   67.56  228 |   67.62  227 |   68.29  223 |   69.91  200  BIG SKY
 226  Youngstown State        =  67.66    5   6   74.65(  83)    0   1  |    0   3  |   67.57  227 |   67.71  226 |   67.95  227 |   71.10  173  HORIZON
 227  UC San Diego            =  67.64    3   7   72.97( 136)    0   1  |    0   1  |   67.46  229 |   67.61  228 |   68.43  217 |   69.97  197  BIG WEST
 228  Vermont                 =  67.60    4  10   70.11( 243)    0   1  |    0   1  |   67.62  226 |   67.11  235 |   68.39  220 |   64.95  281  AM. EAST
 229  Evansville              =  67.54    5   6   70.39( 227)    0   0  |    0   0  |   67.62  225 |   67.52  229 |   67.21  241 |   66.94  248  MVC
 230  Montana                 =  67.53    3   7   76.08(  48)    0   1  |    0   1  |   67.36  232 |   67.78  225 |   67.83  231 |   69.09  216  BIG SKY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 231  Harvard                 =  67.50    1  10   72.85( 142)    0   1  |    0   2  |   67.41  231 |   67.39  231 |   68.08  225 |   64.83  287  IVY
 232  Austin Peay             =  67.45    2   8   73.14( 126)    0   0  |    0   0  |   67.42  230 |   67.45  230 |   67.63  234 |   66.79  252  UAC
 233  North Dakota State      =  67.34    3  12   74.43(  88)    0   0  |    0   1  |   67.14  233 |   67.22  232 |   68.40  219 |   67.11  244  SUMMIT
 234  Northern Colorado       =  67.32    3   7   73.86( 103)    0   1  |    0   1  |   67.01  237 |   67.16  234 |   68.92  206 |   70.23  189  BIG SKY
 235  La Salle                =  67.12    6   6   70.84( 217)    0   2  |    0   2  |   67.05  234 |   67.08  236 |   67.50  237 |   70.30  187  A10
 236  Presbyterian            =  67.11    4   8   74.36(  90)    0   0  |    0   1  |   67.03  236 |   66.93  241 |   67.82  232 |   67.29  241  BIG SOUTH
 237  Abilene Christian       =  67.06    4   6   71.27( 195)    0   0  |    0   0  |   66.98  238 |   66.95  240 |   67.59  235 |   67.60  233  UAC
 238  Bradley                 =  67.04    2   9   70.17( 240)    0   0  |    0   0  |   66.83  241 |   66.83  243 |   68.32  221 |   66.97  246  MVC
 239  Long Beach State        =  67.03    4   8   74.64(  84)    0   1  |    0   1  |   67.03  235 |   67.03  237 |   67.05  244 |   68.47  221  BIG WEST
 240  Coastal Carolina        =  67.00    6   7   71.25( 196)    0   1  |    0   2  |   66.66  243 |   67.19  233 |   68.09  224 |   68.66  219  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 241  Dartmouth               =  66.96    4   6   67.50( 323)    0   0  |    0   0  |   66.86  240 |   66.90  242 |   67.47  238 |   64.91  282  IVY
 242  Radford                 =  66.83    4   8   74.13(  96)    0   0  |    0   1  |   66.92  239 |   66.96  239 |   66.26  255 |   67.35  240  BIG SOUTH
 243  Iona                    =  66.76    6   8   67.98( 312)    0   1  |    0   2  |   66.67  242 |   66.64  247 |   67.34  239 |   66.66  256  METRO
 244  Tarleton State          =  66.72    5   5   70.90( 210)    0   1  |    0   1  |   66.57  247 |   66.97  238 |   66.88  245 |   69.99  196  UAC
 245  Troy                    =  66.68    4   8   69.61( 257)    0   0  |    0   1  |   66.62  246 |   66.62  248 |   67.07  243 |   68.01  224  SUN BELT
 246  Bellarmine              =  66.68    6   7   72.99( 135)    0   2  |    0   2  |   66.64  245 |   66.67  246 |   66.84  246 |   68.72  218  ATLANTIC SUN
 247  Drexel                  =  66.67    7   6   67.90( 314)    0   1  |    0   1  |   66.66  244 |   66.71  244 |   66.64  247 |   69.99  195  CAA
 248  California Baptist      =  66.57    5   7   70.86( 215)    0   0  |    0   1  |   66.04  252 |   66.68  245 |   68.59  213 |   71.03  175  BIG WEST
 249  Chattanooga             =  66.38    5   6   65.71( 350)    0   0  |    0   1  |   66.55  248 |   66.59  249 |   65.27  267 |   64.69  288  SOCON
 250  UC Riverside            =  66.29    2   8   74.50(  86)    0   1  |    0   1  |   66.31  249 |   66.36  250 |   66.07  256 |   65.45  273  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 251  Monmouth                =  66.29    2  12   74.71(  80)    0   1  |    0   2  |   66.24  250 |   66.29  251 |   66.51  250 |   65.65  266  CAA
 252  Sacramento State        =  66.08    1   8   74.54(  85)    0   0  |    0   0  |   66.15  251 |   65.64  260 |   66.60  248 |   64.31  293  BIG WEST
 253  South Dakota            =  66.08    5   8   67.88( 316)    0   1  |    0   1  |   65.99  253 |   66.06  252 |   66.50  251 |   65.54  271  SUMMIT
 254  Longwood                =  65.90    6   7   68.22( 302)    0   0  |    0   0  |   65.88  254 |   65.90  254 |   66.00  259 |   66.71  253  BIG SOUTH
 255  Indiana State           =  65.89    3   9   71.67( 183)    0   1  |    0   2  |   65.84  255 |   65.81  258 |   66.28  254 |   65.40  274  MVC
 256  IU Indianapolis         =  65.82    6   6   68.22( 304)    0   0  |    0   0  |   65.80  257 |   65.82  257 |   65.88  260 |   66.04  260  HORIZON
 257  UMass Lowell            =  65.68    6   7   69.58( 259)    0   0  |    0   1  |   65.83  256 |   65.96  253 |   64.52  277 |   65.76  263  AM. EAST
 258  Milwaukee               =  65.66    1  12   79.95(  19)    0   3  |    0   4  |   65.70  258 |   65.80  259 |   65.25  268 |   63.24  305  HORIZON
 259  Oakland                 =  65.60    1  13   84.65(   6)    0   3  |    0   6  |   65.39  261 |   65.59  261 |   66.48  252 |   67.27  242  HORIZON
 260  South Alabama           =  65.58    6   7   69.37( 265)    0   0  |    0   1  |   65.53  259 |   65.89  255 |   65.20  269 |   69.26  213  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 261  Fairfield               =  65.53    8   4   65.11( 358)    0   0  |    0   0  |   65.32  262 |   65.58  262 |   66.36  253 |   69.64  207  METRO
 262  Charleston Southern     =  65.47    4   8   69.21( 268)    0   0  |    0   0  |   65.46  260 |   65.48  264 |   65.52  263 |   65.75  264  BIG SOUTH
 263  Lipscomb                =  65.33    3  11   73.08( 132)    0   0  |    0   4  |   65.31  263 |   65.32  265 |   65.45  265 |   64.88  283  ATLANTIC SUN
 264  Omaha                   =  65.27    3   9   73.94( 101)    0   3  |    0   3  |   65.06  265 |   65.53  263 |   65.70  261 |   65.53  272  SUMMIT
 265  Northern Kentucky       =  65.26    6   6   69.02( 275)    0   0  |    0   1  |   64.70  273 |   65.85  256 |   66.58  249 |   70.04  193  HORIZON
 266  Grambling               =  65.13    5   6   72.94( 138)    0   2  |    0   3  |   65.16  264 |   65.11  267 |   65.04  272 |   67.37  239  SWAC
 267  Marist                  =  65.05    3   8   68.79( 284)    0   0  |    0   2  |   64.90  269 |   64.87  271 |   66.01  258 |   65.14  277  METRO
 268  Wofford                 =  65.03    4   8   70.58( 220)    0   0  |    0   1  |   64.91  268 |   65.06  268 |   65.50  264 |   66.44  259  SOCON
 269  Missouri State          =  65.03    2   7   71.54( 189)    0   1  |    0   1  |   64.78  271 |   65.30  266 |   65.56  262 |   66.68  255  CUSA
 270  Louisiana               =  65.01    2   9   73.09( 131)    0   2  |    0   2  |   65.01  266 |   64.94  270 |   65.15  270 |   61.72  328  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 271  East Carolina           =  64.95    4   8   66.49( 342)    0   0  |    0   0  |   64.98  267 |   64.97  269 |   64.77  274 |   64.11  296  AMERICAN
 272  Winthrop                =  64.92    1  11   72.31( 164)    0   2  |    0   2  |   64.68  274 |   64.84  272 |   66.07  257 |   63.70  299  BIG SOUTH
 273  SIU Edwardsville        =  64.84    3   8   69.82( 250)    0   1  |    0   1  |   64.80  270 |   64.69  277 |   65.30  266 |   64.10  297  OVC
 274  Georgia Southern        =  64.72    4  10   69.48( 261)    0   0  |    0   0  |   64.63  276 |   64.81  274 |   64.91  273 |   65.28  276  SUN BELT
 275  Southern Miss           =  64.65    4   9   72.61( 149)    0   2  |    0   2  |   64.64  275 |   64.80  275 |   64.40  281 |   67.02  245  SUN BELT
 276  North Florida           =  64.62    6   6   71.76( 177)    0   2  |    0   3  |   64.71  272 |   64.20  281 |   65.05  271 |   66.82  250  ATLANTIC SUN
 277  Idaho State             =  64.58    2   9   75.60(  59)    0   1  |    0   1  |   64.47  278 |   64.84  273 |   64.54  276 |   65.40  275  BIG SKY
 278  Central Michigan        =  64.55    3   8   75.29(  64)    0   0  |    0   1  |   64.57  277 |   64.71  276 |   64.17  289 |   66.69  254  MAC
 279  UNC Greensboro          =  64.28    2   9   73.63( 109)    0   0  |    0   1  |   64.26  280 |   64.29  279 |   64.34  285 |   61.82  326  SOCON
 280  Kansas City             =  64.15    7   7   65.91( 348)    0   0  |    0   1  |   64.30  279 |   64.24  280 |   63.32  300 |   62.62  316  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 281  North Dakota            =  64.13    6   8   71.61( 185)    0   0  |    0   1  |   64.01  282 |   64.50  278 |   63.96  290 |   67.72  231  SUMMIT
 282  SE Louisiana            =  64.07    6   8   75.79(  56)    0   1  |    0   3  |   63.95  285 |   64.09  282 |   64.55  275 |   69.86  202  SOUTHLAND
 283  North Carolina A&T      =  64.07    4   6   66.95( 332)    0   0  |    0   0  |   64.15  281 |   63.97  284 |   63.91  291 |   64.39  290  CAA
 284  Long Island University  =  64.03    2  12   76.90(  39)    0   0  |    0   2  |   63.99  283 |   63.93  287 |   64.40  282 |   65.63  267  NEC
 285  Air Force               =  63.94    7   5   64.65( 362)    0   0  |    0   0  |   63.94  286 |   63.77  289 |   64.27  287 |   64.87  284  MOUNTAIN WEST
 286  Jacksonville            =  63.94    1  10   81.48(  14)    0   3  |    0   3  |   63.92  288 |   63.99  283 |   63.90  292 |   61.97  324  ATLANTIC SUN
 287  Lindenwood              =  63.93    2   9   72.39( 160)    0   1  |    0   2  |   63.98  284 |   63.58  291 |   64.42  280 |   63.13  306  OVC
 288  Little Rock             =  63.91    3   9   73.10( 130)    0   0  |    0   0  |   63.93  287 |   63.94  286 |   63.72  293 |   63.33  301  UAC
 289  Southeast Missouri Stat =  63.74    3   8   73.13( 128)    0   0  |    0   0  |   63.67  289 |   63.60  290 |   64.35  283 |   65.62  268  OVC
 290  Brown                   =  63.58    4   8   66.11( 344)    0   0  |    0   0  |   63.50  290 |   63.44  292 |   64.21  288 |   62.69  314  IVY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 291  Robert Morris           =  63.57    2  10   72.48( 154)    0   0  |    0   1  |   63.22  294 |   63.86  288 |   64.50  278 |   65.65  265  HORIZON
 292  UNC Asheville           =  63.44    3  10   71.20( 198)    0   0  |    0   0  |   63.18  296 |   63.94  285 |   63.61  295 |   64.37  292  BIG SOUTH
 293  LSU New Orleans         =  63.32    1  10   72.16( 167)    0   3  |    0   3  |   63.17  297 |   63.14  295 |   64.32  286 |   63.27  304  SOUTHLAND
 294  East Texas A&M          =  63.27    3   9   75.57(  60)    0   0  |    0   0  |   63.40  291 |   63.17  294 |   62.90  307 |   66.47  257  SOUTHLAND
 295  Ball State              =  63.26    2   8   72.43( 156)    0   0  |    0   1  |   63.26  293 |   63.23  293 |   63.37  299 |   63.09  307  MAC
 296  Weber State             =  63.23    3   9   75.44(  62)    0   2  |    0   2  |   63.04  300 |   63.07  296 |   64.35  284 |   67.96  225  BIG SKY
 297  Morehead State          =  63.16    4   8   70.94( 207)    0   0  |    0   2  |   63.16  298 |   62.45  308 |   64.48  279 |   64.85  286  OVC
 298  Lehigh                  =  63.15    4   7   69.11( 272)    0   0  |    0   1  |   63.39  292 |   62.57  304 |   63.19  303 |   64.39  291  PATRIOT
 299  Lafayette               =  63.04    3   9   70.90( 211)    0   0  |    0   1  |   63.15  299 |   63.00  297 |   62.67  312 |   61.50  331  PATRIOT
 300  Eastern Kentucky        =  62.98    2   8   71.54( 188)    0   0  |    0   1  |   63.20  295 |   62.57  305 |   62.79  309 |   63.34  300  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 301  Bryant                  =  62.81    4   9   72.49( 153)    0   0  |    0   1  |   62.85  301 |   62.87  299 |   62.50  315 |   62.90  310  AM. EAST
 302  Southern Utah           =  62.81    0  11   76.09(  47)    0   1  |    0   1  |   62.68  302 |   62.71  300 |   63.51  297 |   60.90  339  BIG SKY
 303  Incarnate Word          =  62.75    1  12   77.27(  36)    0   2  |    0   4  |   62.61  304 |   62.56  306 |   63.70  294 |   62.03  322  SOUTHLAND
 304  Mercyhurst              =  62.74    5   8   74.72(  79)    0   0  |    0   3  |   62.63  303 |   62.60  302 |   63.49  298 |   66.96  247  NEC
 305  Le Moyne                =  62.50    3  10   71.86( 174)    0   1  |    0   2  |   62.40  305 |   62.36  309 |   63.23  302 |   62.25  320  NEC
 306  Stonehill               =  62.46    3   8   74.65(  82)    0   1  |    0   1  |   62.27  307 |   62.57  303 |   63.10  304 |   62.89  311  NEC
 307  Purdue Fort Wayne       =  62.42    4   7   68.77( 285)    0   0  |    0   0  |   62.33  306 |   62.46  307 |   62.75  310 |   65.85  262  HORIZON
 308  Quinnipiac              =  62.38    3   9   70.28( 231)    0   2  |    0   2  |   62.17  309 |   62.91  298 |   62.30  317 |   64.60  289  METRO
 309  Fairleigh Dickinson     =  62.35    6   6   74.80(  78)    0   3  |    0   3  |   62.13  310 |   62.71  301 |   62.63  313 |   67.63  232  NEC
 310  Wagner                  =  62.23    1   9   84.43(   7)    0   3  |    0   4  |   62.23  308 |   62.14  310 |   62.41  316 |   62.93  309  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 311  Nicholls                =  62.12    2  10   71.75( 178)    0   1  |    0   1  |   62.04  312 |   62.05  312 |   62.62  314 |   63.90  298  SOUTHLAND
 312  Stetson                 =  62.11    1  10   82.50(   9)    0   1  |    0   4  |   62.10  311 |   62.09  311 |   62.19  318 |   62.32  318  ATLANTIC SUN
 313  Bucknell                =  62.06    4   9   73.20( 123)    0   1  |    0   1  |   61.95  313 |   61.90  313 |   62.81  308 |   64.86  285  PATRIOT
 314  Saint Peter's           =  62.05    2   9   68.96( 278)    0   0  |    0   0  |   61.85  314 |   61.83  314 |   63.26  301 |   62.26  319  METRO
 315  Manhattan               =  61.96    6   7   65.05( 360)    0   1  |    0   2  |   61.84  315 |   61.71  316 |   62.92  306 |   63.29  303  METRO
 316  Navy                    =  61.74    5   7   65.38( 355)    0   0  |    0   0  |   61.32  317 |   61.73  315 |   63.57  296 |   67.37  238  PATRIOT
 317  UMBC                    =  61.69    4   9   72.46( 155)    0   0  |    0   3  |   61.53  316 |   61.47  318 |   62.74  311 |   66.44  258  AM. EAST
 318  Hampton                 =  61.39    2   9   70.00( 244)    0   0  |    0   0  |   61.29  318 |   61.36  320 |   61.89  319 |   62.03  323  CAA
 319  Sacred Heart            =  61.33    3  10   68.98( 277)    0   0  |    0   1  |   61.26  320 |   61.26  323 |   61.79  321 |   61.35  334  METRO
 320  Southern Indiana        =  61.30    2   9   70.92( 208)    0   2  |    0   2  |   61.28  319 |   61.26  322 |   61.45  325 |   59.48  344  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 321  Southern                =  61.26    0  11   86.94(   1)    0   3  |    0   6  |   61.13  323 |   61.32  321 |   61.71  324 |   62.73  313  SWAC
 322  Central Connecticut     =  61.25    4   7   70.26( 232)    0   0  |    0   1  |   61.04  325 |   61.47  319 |   61.76  322 |   65.07  279  NEC
 323  Prairie View A&M        =  61.23    0   9   85.14(   3)    0   2  |    0   5  |   61.20  321 |   61.62  317 |   60.64  326 |   61.45  332  SWAC
 324  North Alabama           =  61.02    3   7   72.74( 144)    0   1  |    0   1  |   61.13  322 |   61.11  324 |   60.34  328 |   61.97  325  UAC
 325  West Georgia            =  60.97    3   8   71.89( 172)    0   1  |    0   1  |   60.80  328 |   60.88  327 |   61.85  320 |   62.76  312  UAC
 326  VMI                     =  60.89    4   6   66.80( 334)    0   0  |    0   1  |   61.05  324 |   60.94  326 |   60.06  331 |   58.71  350  SOCON
 327  Detroit Mercy           =  60.82    1   9   75.85(  54)    0   2  |    0   3  |   60.19  332 |   61.11  325 |   62.98  305 |   65.10  278  HORIZON
 328  South Carolina Upstate  =  60.70    3  10   68.84( 281)    0   1  |    0   1  |   60.49  330 |   60.62  328 |   61.74  323 |   60.93  338  BIG SOUTH
 329  New Hampshire           =  60.65    5   9   66.91( 333)    0   0  |    0   1  |   60.83  326 |   60.52  330 |   60.08  330 |   61.04  336  AM. EAST
 330  Chicago State           =  60.47    4  11   76.08(  49)    0   1  |    0   3  |   60.58  329 |   60.12  333 |   60.62  327 |   64.17  295  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 331  UTSA                    =  60.34    4   7   67.71( 322)    0   0  |    0   1  |   60.83  327 |   59.39  338 |   60.00  334 |   62.16  321  AMERICAN
 332  Alabama A&M             =  60.22    3   7   73.37( 116)    0   0  |    0   1  |   60.26  331 |   60.24  332 |   60.04  333 |   62.68  315  SWAC
 333  Army                    =  59.83    4   8   66.11( 345)    0   1  |    0   1  |   59.87  333 |   59.64  335 |   59.98  335 |   61.01  337  PATRIOT
 334  Texas Southern          =  59.77    1  11   80.75(  15)    0   1  |    0   5  |   59.65  334 |   59.91  334 |   60.05  332 |   60.65  341  SWAC
 335  Cleveland State         =  59.63    3   7   74.02(  98)    0   0  |    0   0  |   59.34  339 |   60.27  331 |   59.65  337 |   64.19  294  HORIZON
 336  The Citadel             =  59.58    3   8   73.01( 134)    0   0  |    0   0  |   59.36  338 |   60.59  329 |   58.65  347 |   61.64  330  SOCON
 337  Binghamton              =  59.54    6   6   66.67( 339)    0   0  |    0   1  |   59.62  335 |   59.62  336 |   59.06  342 |   62.57  317  AM. EAST
 338  UL Monroe               =  59.48    1  11   79.13(  25)    0   2  |    0   5  |   59.61  336 |   59.24  340 |   59.34  339 |   57.19  354  SUN BELT
 339  West Florida            =  59.48    1  11   67.38( 327)    0   0  |    0   0  |   59.54  337 |   59.48  337 |   59.19  341 |   56.50  358  ATLANTIC SUN
 340  Norfolk State           =  59.26    1  12   74.10(  97)    0   0  |    0   1  |   59.00  340 |   59.36  339 |   60.18  329 |   59.10  346  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 341  Maine                   =  58.94    4  10   68.23( 301)    0   0  |    0   0  |   59.00  341 |   59.00  342 |   58.57  348 |   60.76  340  AM. EAST
 342  Niagara                 =  58.93    5   7   64.39( 363)    0   1  |    0   2  |   58.81  343 |   58.85  343 |   59.56  338 |   61.40  333  METRO
 343  South Carolina State    =  58.90    3  10   70.52( 223)    0   0  |    0   1  |   58.89  342 |   59.00  341 |   58.74  344 |   58.72  349  MEAC
 344  Jackson State           =  58.62    2  11   83.77(   8)    0   2  |    0   4  |   58.67  344 |   58.60  344 |   58.45  350 |   61.65  329  SWAC
 345  Alabama State           =  58.44    2   9   79.70(  20)    0   0  |    0   3  |   58.40  345 |   58.53  345 |   58.46  349 |   63.32  302  SWAC
 346  Holy Cross              =  58.30    1  11   71.09( 202)    0   0  |    0   2  |   58.02  350 |   58.23  350 |   59.65  336 |   57.25  353  PATRIOT
 347  New Haven               =  58.28    3   8   69.43( 263)    0   0  |    0   1  |   58.35  346 |   58.26  347 |   58.04  352 |   61.06  335  NEC
 348  UAlbany                 =  58.26    3  11   67.34( 328)    0   0  |    0   1  |   58.17  348 |   58.25  348 |   58.66  346 |   59.23  345  AM. EAST
 349  Delaware State          =  58.21    3   8   65.37( 356)    0   1  |    0   1  |   58.26  347 |   58.27  346 |   57.88  353 |   56.99  356  MEAC
 350  Loyola Maryland         =  58.16    2   9   68.95( 279)    0   1  |    0   1  |   57.92  352 |   58.15  352 |   59.23  340 |   59.64  343  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 351  Eastern Illinois        =  58.12    1  11   77.18(  37)    0   3  |    0   4  |   58.01  351 |   58.03  353 |   58.78  343 |   59.00  347  OVC
 352  Western Illinois        =  58.09    1  11   71.70( 180)    0   1  |    0   3  |   58.14  349 |   58.18  351 |   57.69  354 |   53.66  364  OVC
 353  Mount St. Mary's        =  57.87    3   9   67.74( 320)    0   1  |    0   2  |   57.51  355 |   58.25  349 |   58.70  345 |   61.74  327  METRO
 354  Coppin State            =  57.76    1  13   78.81(  27)    0   0  |    0   1  |   57.80  353 |   57.83  354 |   57.47  355 |   54.67  361  MEAC
 355  Mississippi Valley Stat =  57.64    0  12   85.66(   2)    0   2  |    0   4  |   57.74  354 |   57.82  355 |   56.89  357 |   50.43  365  SWAC
 356  NJIT                    =  57.29    3  11   70.18( 238)    0   0  |    0   0  |   57.09  357 |   57.18  357 |   58.32  351 |   60.34  342  AM. EAST
 357  North Carolina Central  =  57.28    0  12   77.60(  32)    0   1  |    0   1  |   57.33  356 |   57.38  356 |   56.88  358 |   54.57  362  MEAC
 358  Gardner-Webb            =  57.06    1  10   75.86(  53)    0   2  |    0   2  |   57.06  358 |   57.07  358 |   57.04  356 |   53.98  363  BIG SOUTH
 359  Rider                   =  54.68    2  10   70.84( 216)    0   2  |    0   2  |   54.51  359 |   54.56  359 |   55.65  359 |   57.42  352  METRO
 360  Morgan State            =  53.87    2  10   67.08( 330)    0   0  |    0   0  |   53.78  360 |   53.91  360 |   54.20  360 |   56.75  357  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.84]                                               [  3.78]       [  3.85]       [  4.10]       [  3.35]
 361  Maryland Eastern Shore  =  52.96    0  15   75.83(  55)    0   0  |    0   0  |   52.94  361 |   53.35  361 |   52.34  363 |   54.71  360  MEAC
 362  Canisius                =  52.95    3  10   68.45( 294)    0   0  |    0   1  |   52.78  362 |   52.91  362 |   53.78  361 |   58.07  351  METRO
 363  Florida A&M             =  51.41    0  12   75.10(  69)    0   1  |    0   1  |   51.16  363 |   51.07  363 |   53.13  362 |   57.07  355  SWAC
 364  Alcorn State            =  49.40    0  13   82.19(  12)    0   3  |    0   5  |   49.14  364 |   49.72  364 |   49.87  364 |   55.48  359  SWAC
 365  Arkansas-Pine Bluff     =  47.25    0  12   85.06(   4)    0   2  |    0   6  |   46.53  365 |   47.81  365 |   49.30  365 |   58.75  348  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         87.05     16   Vanderbilt
   2  BIG 12                      86.69     16   Houston
   3  BIG TEN                     85.93     18   Illinois
   4  BIG EAST                    84.62     11   St. John's
   5  ACC                         83.91     18   Duke
   6  PAC-12                      81.65      9   Utah State
   7  A10                         76.18     14   Saint Louis
   8  MOUNTAIN WEST               75.30     10   Grand Canyon
   9  WCC                         74.60     10   Saint Mary's
  10  AMERICAN                    73.08     13   Wichita State
  11  MVC                         72.51     11   Murray State
  12  CUSA                        71.85     10   Sam Houston
  13  MAC                         70.56     12   Akron
  14  BIG WEST                    70.12     12   UC Santa Barbara
  15  IVY                         69.33      8   Pennsylvania
  16  CAA                         69.22     13   UNC Wilmington
  17  SUN BELT                    68.47     14   Arkansas State
  18  SOUTHLAND                   68.16     12   McNeese
  19  BIG SKY                     68.14     11   Montana State
  20  SUMMIT                      67.43      8   St. Thomas
  21  SOCON                       67.42     11   Tennessee Tech
  22  HORIZON                     65.94     12   Wright State
  23  BIG SOUTH                   65.79      9   High Point
  24  UAC                         65.78      9   Central Arkansas
  25  ATLANTIC SUN                65.09      8   Queens University
  26  OVC                         63.98      9   Tennessee State
  27  PATRIOT                     63.65     10   Boston University
  28  METRO                       62.40     13   Siena
  29  NEC                         61.81      9   Long Island University
  30  AM. EAST                    61.38      9   Vermont
  31  SWAC                        58.42     12   Bethune-Cookman
  32  MEAC                        58.29      8   Howard
```
