# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- [OLRE, Brady West's NCAA tournament rating (expected tournament wins), revived](docs/OLRE.md)
- [Injury adjustment: a team's rating without a player, from the player ratings](docs/INJURY.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-10. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 10 Thursday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.87 = 8.9 points. The chance of winning is about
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
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
   1  Illinois                = 102.40    9   1   75.18(  79)    2   1  |    3   1  |  102.84    1 |  102.15    1 |  100.95    1 |   94.62    3  BIG TEN
   2  Houston                 =  97.00   11   0   75.22(  78)    2   0  |    3   0  |   97.12    2 |   97.16    2 |   96.16    2 |   96.17    1  BIG 12
   3  Duke                    =  95.59    8   2   77.84(  36)    2   2  |    2   2  |   95.72    3 |   95.27    3 |   95.60    3 |   94.92    2  ACC
   4  Vanderbilt              =  94.99   10   0   73.24( 128)    0   0  |    1   0  |   95.13    4 |   95.11    4 |   94.16    5 |   92.58    6  SEC
   5  Arizona                 =  94.17    8   2   81.11(  14)    1   2  |    3   2  |   94.14    5 |   94.13    5 |   94.37    4 |   94.18    4  BIG 12
   6  Utah State              =  93.50    9   1   71.76( 174)    1   0  |    3   0  |   93.68    6 |   93.42    6 |   92.84    6 |   88.43   21  PAC-12
   7  Kansas                  =  93.22    9   1   77.16(  48)    1   1  |    2   1  |   93.44    7 |   93.18    7 |   92.36    8 |   90.55    9  BIG 12
   8  St. John's              =  92.62   10   1   73.36( 124)    2   1  |    2   1  |   92.77    8 |   92.48    9 |   92.28    9 |   91.49    8  BIG EAST
   9  Florida                 =  92.61    8   2   80.07(  22)    2   2  |    3   2  |   92.64   10 |   92.62    8 |   92.43    7 |   93.48    5  SEC
  10  Miami                   =  92.53    9   2   69.73( 243)    1   1  |    3   2  |   92.74    9 |   92.20   10 |   92.22   10 |   87.29   24  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
  11  UConn                   =  91.58    6   3   77.54(  40)    1   3  |    2   3  |   91.68   11 |   91.66   11 |   91.00   12 |   89.58   11  BIG EAST
  12  Iowa State              =  91.26    7   3   76.03(  64)    0   1  |    3   2  |   91.14   13 |   91.15   13 |   92.02   11 |   89.66   10  BIG 12
  13  UCLA                    =  91.13    9   1   73.47( 116)    2   0  |    2   1  |   91.36   12 |   91.28   12 |   89.86   18 |   88.55   20  BIG TEN
  14  Texas Tech              =  90.93    8   1   70.58( 216)    1   1  |    2   1  |   91.02   14 |   91.00   14 |   90.41   14 |   89.56   12  BIG 12
  15  Gonzaga                 =  90.78    6   3   78.39(  32)    0   1  |    2   2  |   90.92   15 |   90.61   16 |   90.49   13 |   87.52   22  PAC-12
  16  Nebraska                =  90.49    9   1   73.65( 113)    0   0  |    0   1  |   90.57   16 |   90.52   17 |   90.07   16 |   89.29   16  BIG TEN
  17  Michigan State          =  90.27    9   1   75.39(  75)    1   0  |    3   1  |   90.32   18 |   90.35   18 |   89.88   17 |   92.23    7  BIG TEN
  18  Texas                   =  90.16   10   0   66.39( 332)    1   0  |    3   0  |   90.32   17 |   90.30   19 |   89.22   20 |   89.47   13  SEC
  19  Michigan                =  90.02    6   5   80.36(  21)    1   2  |    2   2  |   89.69   21 |   90.63   15 |   90.31   15 |   89.27   17  BIG TEN
  20  Virginia                =  89.85   10   1   71.60( 181)    0   0  |    2   0  |   89.97   19 |   89.88   20 |   89.29   19 |   88.86   19  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
  21  Texas A&M               =  89.64    9   1   70.21( 225)    0   0  |    3   0  |   89.95   20 |   89.21   21 |   89.12   21 |   86.20   28  SEC
  22  BYU                     =  89.08    8   2   76.06(  63)    0   1  |    1   2  |   89.14   22 |   89.20   22 |   88.61   22 |   87.41   23  BIG 12
  23  Indiana                 =  88.74   11   0   71.21( 196)    0   0  |    2   0  |   88.83   23 |   88.65   23 |   88.54   23 |   89.44   14  BIG TEN
  24  West Virginia           =  88.48    8   2   76.83(  54)    0   2  |    2   2  |   88.73   24 |   88.19   25 |   87.94   26 |   85.40   30  BIG 12
  25  Louisville              =  88.40    7   3   81.53(  12)    2   2  |    3   2  |   88.35   25 |   88.57   24 |   88.26   24 |   89.09   18  ACC
  26  Tennessee               =  88.11    8   2   76.85(  53)    2   1  |    3   2  |   88.11   26 |   88.11   26 |   88.12   25 |   89.38   15  SEC
  27  Alabama                 =  87.87    6   4   79.66(  25)    0   3  |    1   4  |   87.85   28 |   88.06   27 |   87.57   27 |   86.80   26  SEC
  28  Auburn                  =  87.74    6   3   74.88(  83)    0   2  |    0   2  |   87.80   29 |   87.74   28 |   87.50   28 |   83.58   45  SEC
  29  Marquette               =  87.53    7   4   70.68( 214)    0   3  |    0   4  |   87.95   27 |   86.85   35 |   87.01   29 |   78.82   82  BIG EAST
  30  Ole Miss                =  87.35    8   1   72.34( 152)    1   1  |    1   1  |   87.53   31 |   87.60   29 |   86.14   33 |   84.55   38  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
  31  USC                     =  87.27   10   1   74.85(  84)    0   1  |    0   1  |   87.72   30 |   86.88   34 |   86.03   36 |   85.14   33  BIG TEN
  32  Iowa                    =  87.21    6   4   76.38(  58)    0   2  |    1   2  |   87.26   33 |   87.35   30 |   86.76   31 |   84.09   40  BIG TEN
  33  Oklahoma State          =  87.00    8   2   73.49( 115)    0   1  |    1   2  |   87.37   32 |   86.71   36 |   85.94   37 |   82.45   57  BIG 12
  34  TCU                     =  86.98    8   2   72.53( 147)    1   1  |    2   1  |   87.07   34 |   87.06   31 |   86.42   32 |   84.91   35  BIG 12
  35  LSU                     =  86.80   10   0   70.04( 234)    1   0  |    2   0  |   86.98   35 |   87.01   32 |   85.66   40 |   86.55   27  SEC
  36  Baylor                  =  86.74    7   3   73.41( 120)    0   2  |    1   3  |   86.84   36 |   86.93   33 |   85.94   38 |   83.59   44  BIG 12
  37  Arkansas                =  86.52    7   3   71.29( 192)    0   3  |    1   3  |   86.43   37 |   86.52   37 |   86.89   30 |   86.89   25  SEC
  38  Cincinnati              =  86.22    9   1   72.21( 155)    0   0  |    0   1  |   86.30   38 |   86.31   38 |   85.75   39 |   85.58   29  BIG 12
  39  Ohio State              =  86.01    6   4   75.01(  81)    1   3  |    1   3  |   86.01   39 |   85.97   39 |   86.06   35 |   83.89   42  BIG TEN
  40  Saint Mary's            =  85.73    8   3   76.42(  56)    1   1  |    2   2  |   85.88   40 |   85.78   40 |   85.01   43 |   85.02   34  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
  41  Purdue                  =  85.41    5   6   77.31(  45)    0   2  |    0   3  |   85.34   43 |   85.18   43 |   86.12   34 |   82.92   55  BIG TEN
  42  San Diego State         =  85.30    7   2   74.72(  89)    0   2  |    0   2  |   85.39   41 |   85.33   41 |   84.87   44 |   83.55   46  PAC-12
  43  North Carolina          =  85.22    6   3   73.90( 103)    0   1  |    0   2  |   85.26   44 |   85.20   42 |   85.12   41 |   83.39   48  ACC
  44  Saint Louis             =  85.02    6   4   73.71( 110)    0   0  |    1   1  |   85.37   42 |   84.19   46 |   85.05   42 |   82.45   56  A10
  45  NC State                =  84.77    8   2   70.30( 222)    0   0  |    1   1  |   84.78   45 |   84.80   44 |   84.64   45 |   84.72   37  ACC
  46  Florida State           =  84.13    8   2   67.35( 312)    0   1  |    0   2  |   84.21   48 |   84.22   45 |   83.64   50 |   81.61   61  ACC
  47  SMU                     =  84.07    9   2   66.90( 322)    0   1  |    0   2  |   84.25   47 |   83.44   51 |   84.48   46 |   84.14   39  ACC
  48  Missouri                =  83.77    7   3   66.53( 328)    0   1  |    1   2  |   84.27   46 |   83.24   56 |   82.57   57 |   80.29   73  SEC
  49  Minnesota               =  83.72    7   3   76.97(  51)    0   2  |    2   2  |   83.93   49 |   83.85   47 |   82.55   58 |   81.89   59  BIG TEN
  50  Seton Hall              =  83.63    9   1   69.85( 238)    0   0  |    1   1  |   83.62   50 |   83.58   49 |   83.78   49 |   85.35   31  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
  51  Georgia                 =  83.63    7   3   74.00( 101)    0   1  |    1   2  |   83.62   51 |   83.48   50 |   83.97   47 |   84.73   36  SEC
  52  Wake Forest             =  83.38    8   3   69.39( 251)    0   1  |    0   2  |   83.38   53 |   83.38   52 |   83.40   51 |   80.48   72  ACC
  53  Wichita State           =  83.34    8   1   73.86( 106)    0   0  |    0   1  |   83.43   52 |   83.29   54 |   83.04   52 |   83.51   47  AMERICAN
  54  Kentucky                =  83.32    7   3   71.83( 173)    1   2  |    1   2  |   83.25   55 |   83.18   57 |   83.89   48 |   85.29   32  SEC
  55  New Mexico              =  83.21    6   2   69.98( 236)    1   0  |    1   0  |   83.30   54 |   83.30   53 |   82.70   55 |   82.97   54  MOUNTAIN WEST
  56  Pittsburgh              =  83.09   10   1   75.23(  77)    0   1  |    1   1  |   83.16   57 |   83.65   48 |   81.76   63 |   83.95   41  ACC
  57  Xavier                  =  83.04    8   3   70.40( 221)    1   1  |    1   3  |   83.15   58 |   83.27   55 |   82.12   61 |   79.89   78  BIG EAST
  58  Creighton               =  82.92    7   3   80.84(  15)    2   2  |    4   2  |   83.19   56 |   82.43   60 |   82.67   56 |   83.08   52  BIG EAST
  59  VCU                     =  82.75    7   2   70.49( 217)    0   0  |    0   0  |   82.73   59 |   82.74   58 |   82.82   53 |   83.05   53  A10
  60  Virginia Tech           =  82.43    8   3   71.72( 175)    0   1  |    1   3  |   82.50   60 |   82.62   59 |   81.79   62 |   81.71   60  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
  61  Wisconsin               =  82.36    6   4   73.03( 134)    0   0  |    0   3  |   82.32   62 |   82.21   63 |   82.81   54 |   82.31   58  BIG TEN
  62  Notre Dame              =  82.21    9   3   71.62( 180)    0   2  |    1   3  |   82.33   61 |   82.32   61 |   81.51   67 |   81.17   64  ACC
  63  Villanova               =  82.21    7   3   72.93( 139)    1   1  |    1   1  |   82.15   63 |   82.24   62 |   82.37   60 |   83.81   43  BIG EAST
  64  Santa Clara             =  82.10    8   3   73.43( 118)    0   0  |    0   0  |   82.04   67 |   82.06   65 |   82.42   59 |   83.18   51  WCC
  65  DePaul                  =  81.99    8   2   68.76( 278)    0   0  |    1   1  |   82.13   64 |   82.13   64 |   81.10   72 |   80.07   76  BIG EAST
  66  Grand Canyon            =  81.94    9   1   68.46( 285)    0   0  |    1   1  |   82.05   66 |   81.91   66 |   81.55   66 |   83.38   49  MOUNTAIN WEST
  67  George Washington       =  81.85    8   2   63.60( 363)    0   0  |    0   0  |   82.06   65 |   81.54   69 |   81.50   68 |   77.47   98  A10
  68  Nevada                  =  81.70    7   2   73.04( 133)    0   0  |    1   0  |   81.75   69 |   81.75   67 |   81.37   69 |   81.20   63  MOUNTAIN WEST
  69  South Florida           =  81.66    7   3   68.06( 300)    0   0  |    1   0  |   81.69   70 |   81.62   68 |   81.62   65 |   80.55   69  AMERICAN
  70  Wyoming                 =  81.64    7   2   70.76( 213)    0   0  |    0   1  |   81.81   68 |   81.53   70 |   81.07   73 |   78.61   84  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
  71  High Point              =  81.51   10   0   67.67( 307)    0   0  |    1   0  |   81.58   71 |   81.53   71 |   81.20   71 |   83.21   50  BIG SOUTH
  72  Providence              =  81.40    7   4   72.90( 141)    0   3  |    0   3  |   81.42   72 |   81.45   72 |   81.22   70 |   80.21   75  BIG EAST
  73  UCF                     =  81.18    7   3   70.88( 211)    0   1  |    0   1  |   81.10   73 |   81.11   74 |   81.64   64 |   80.80   67  BIG 12
  74  Murray State            =  80.94   10   1   65.45( 345)    0   0  |    0   1  |   81.04   74 |   81.17   73 |   80.13   82 |   79.30   79  MVC
  75  Boise State             =  80.90    6   3   73.32( 125)    0   1  |    0   1  |   80.88   77 |   81.05   75 |   80.75   74 |   80.27   74  PAC-12
  76  California              =  80.90    7   3   73.07( 132)    0   2  |    1   3  |   80.95   75 |   80.91   77 |   80.66   77 |   81.22   62  ACC
  77  Mississippi State       =  80.80    7   3   72.06( 164)    0   0  |    0   0  |   80.95   76 |   80.95   76 |   79.84   85 |   77.98   91  SEC
  78  Arizona State           =  80.78    8   2   68.29( 294)    0   0  |    0   1  |   80.76   80 |   80.85   79 |   80.75   75 |   80.85   66  BIG 12
  79  Butler                  =  80.78    6   4   70.20( 226)    0   1  |    0   2  |   80.83   78 |   80.89   78 |   80.38   81 |   77.87   93  BIG EAST
  80  Rutgers                 =  80.67    6   3   73.37( 123)    1   2  |    1   2  |   80.77   79 |   80.82   80 |   79.97   84 |   78.01   90  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
  81  Oregon                  =  80.60    4   5   78.89(  28)    0   3  |    0   4  |   80.74   81 |   80.69   81 |   79.79   86 |   76.91  102  BIG TEN
  82  Syracuse                =  80.49    7   2   68.17( 297)    0   2  |    0   2  |   80.74   82 |   79.96   84 |   80.40   79 |   80.54   71  ACC
  83  Colorado                =  80.40    5   4   74.40(  96)    0   0  |    0   1  |   80.40   83 |   80.40   82 |   80.39   80 |   78.16   89  BIG 12
  84  Stanford                =  80.38    7   4   72.43( 151)    0   1  |    0   2  |   80.36   84 |   80.28   83 |   80.68   76 |   79.27   80  ACC
  85  Tulsa                   =  79.85    5   3   70.94( 207)    0   0  |    0   0  |   79.81   86 |   79.83   85 |   80.08   83 |   78.63   83  AMERICAN
  86  Memphis                 =  79.68    7   3   80.73(  16)    2   1  |    2   2  |   79.92   85 |   79.65   87 |   78.66   93 |   80.55   70  AMERICAN
  87  Oklahoma                =  79.49    6   4   67.14( 315)    0   0  |    1   0  |   79.27   90 |   79.47   88 |   80.44   78 |   78.89   81  SEC
  88  South Carolina          =  79.41    8   1   67.83( 304)    0   0  |    1   1  |   79.49   87 |   79.42   89 |   79.09   91 |   80.89   65  SEC
  89  Georgetown              =  79.33    8   2   65.36( 347)    0   2  |    0   2  |   79.34   89 |   79.35   90 |   79.27   89 |   80.58   68  BIG EAST
  90  Davidson                =  79.31    9   2   69.31( 254)    0   0  |    0   0  |   79.39   88 |   79.20   91 |   79.16   90 |   77.65   96  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
  91  Washington              =  79.20    6   4   71.50( 185)    0   1  |    0   2  |   79.15   92 |   79.10   92 |   79.63   87 |   79.97   77  BIG TEN
  92  Oregon State            =  78.96   10   0   65.61( 343)    0   0  |    0   0  |   79.21   91 |   79.10   93 |   77.63   98 |   78.53   86  PAC-12
  93  Seattle U               =  78.78    7   3   68.40( 288)    0   0  |    0   0  |   78.39   95 |   79.72   86 |   78.72   92 |   75.29  116  WCC
  94  Clemson                 =  78.69    5   5   70.10( 232)    0   0  |    0   2  |   78.58   94 |   78.58   94 |   79.35   88 |   78.45   88  ACC
  95  Maryland                =  78.48    5   6   77.53(  41)    0   2  |    1   4  |   78.71   93 |   78.20   98 |   78.01   95 |   75.50  113  BIG TEN
  96  George Mason            =  78.27    8   2   62.84( 365)    0   0  |    0   0  |   78.30   98 |   78.30   96 |   78.12   94 |   76.54  105  A10
  97  Wright State            =  78.17    6   3   72.19( 157)    0   0  |    0   0  |   78.36   96 |   78.38   95 |   76.94  103 |   75.28  117  HORIZON
  98  Texas State             =  78.11   11   1   67.37( 310)    0   1  |    0   1  |   78.30   97 |   78.25   97 |   77.04  101 |   76.51  106  PAC-12
  99  Illinois State          =  77.64    4   5   73.57( 114)    0   0  |    0   2  |   77.61   99 |   77.68   99 |   77.68   97 |   74.96  123  MVC
 100  Boston College          =  77.37    9   2   67.11( 317)    0   0  |    0   1  |   77.44  100 |   77.44  100 |   76.96  102 |   77.59   97  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 101  Akron                   =  77.29    4   3   68.84( 272)    0   0  |    0   0  |   77.24  102 |   77.18  102 |   77.70   96 |   76.22  109  MAC
 102  UC Santa Barbara        =  77.11    6   1   67.10( 318)    0   0  |    0   0  |   77.27  101 |   77.23  101 |   76.21  108 |   75.17  119  BIG WEST
 103  Dayton                  =  76.90    5   5   70.29( 223)    0   0  |    0   2  |   76.71  107 |   77.02  103 |   77.50   99 |   75.56  112  A10
 104  McNeese                 =  76.88    5   2   69.05( 264)    0   0  |    0   0  |   76.83  104 |   76.87  105 |   77.08  100 |   78.60   85  SOUTHLAND
 105  Colorado State          =  76.78    7   4   72.96( 137)    0   1  |    0   1  |   76.69  109 |   76.96  104 |   76.86  104 |   77.93   92  PAC-12
 106  Sam Houston             =  76.74    3   5   81.27(  13)    0   1  |    0   2  |   76.85  103 |   76.67  109 |   76.37  107 |   74.65  127  CUSA
 107  Miami (OH)              =  76.72    6   1   68.37( 291)    0   0  |    0   0  |   76.76  105 |   76.72  106 |   76.58  106 |   78.53   87  MAC
 108  UNLV                    =  76.69    6   4   76.12(  62)    0   1  |    0   3  |   76.69  108 |   76.68  108 |   76.69  105 |   77.68   95  MOUNTAIN WEST
 109  St. Bonaventure         =  76.64    8   2   68.81( 276)    0   0  |    0   0  |   76.72  106 |   76.70  107 |   76.20  109 |   76.69  104  A10
 110  Rhode Island            =  76.07    8   1   64.42( 357)    0   0  |    0   0  |   76.16  110 |   76.14  110 |   75.59  113 |   76.36  107  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 111  UC Irvine               =  76.04    4   3   72.32( 153)    0   0  |    0   0  |   76.02  111 |   76.09  111 |   75.97  110 |   74.83  125  BIG WEST
 112  Stephen F. Austin       =  75.63    6   2   70.40( 220)    0   0  |    0   1  |   75.61  112 |   75.57  113 |   75.86  111 |   77.82   94  SOUTHLAND
 113  Penn State              =  75.48    7   3   66.65( 326)    0   1  |    0   1  |   75.59  113 |   75.59  112 |   74.82  119 |   75.57  111  BIG TEN
 114  Utah Valley             =  75.30    5   3   70.96( 205)    0   0  |    0   0  |   75.23  114 |   75.44  114 |   75.30  115 |   76.36  108  BIG WEST
 115  UNC Wilmington          =  75.16    8   1   68.86( 271)    0   0  |    0   0  |   75.15  115 |   75.20  115 |   75.11  116 |   77.25   99  CAA
 116  Northwestern            =  75.04    5   5   72.15( 159)    0   1  |    0   1  |   74.92  118 |   75.13  116 |   75.39  114 |   76.99  101  BIG TEN
 117  Belmont                 =  75.00    5   4   71.91( 171)    0   0  |    0   0  |   74.88  120 |   74.91  118 |   75.70  112 |   76.85  103  MVC
 118  Western Kentucky        =  74.98    4   4   76.50(  55)    0   1  |    0   1  |   75.13  116 |   75.02  117 |   74.24  123 |   73.70  136  CUSA
 119  Saint Joseph's          =  74.90    7   2   68.76( 279)    0   0  |    0   0  |   74.89  119 |   74.87  119 |   75.00  117 |   77.01  100  A10
 120  Kansas State            =  74.84    4   6   75.77(  68)    0   2  |    0   4  |   74.94  117 |   74.58  122 |   74.94  118 |   74.93  124  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 121  Montana State           =  74.61    3   5   77.39(  43)    0   2  |    0   2  |   74.64  122 |   74.84  120 |   74.07  126 |   72.84  150  BIG SKY
 122  Charlotte               =  74.58    8   2   69.73( 244)    0   0  |    0   1  |   74.66  121 |   74.65  121 |   74.08  125 |   75.85  110  AMERICAN
 123  Cal State Fullerton     =  74.17    5   3   72.18( 158)    0   1  |    0   2  |   74.29  123 |   73.92  125 |   74.11  124 |   73.19  145  BIG WEST
 124  Florida Atlantic        =  74.16    5   3   71.17( 201)    0   0  |    0   0  |   74.11  125 |   74.10  124 |   74.46  120 |   75.02  121  AMERICAN
 125  Pacific                 =  74.15    5   4   70.14( 229)    0   0  |    0   0  |   74.11  124 |   74.14  123 |   74.30  121 |   74.10  132  WCC
 126  Southern Illinois       =  73.90    4   5   68.91( 269)    0   0  |    0   0  |   73.84  127 |   73.82  128 |   74.28  122 |   71.00  175  MVC
 127  Washington State        =  73.87    3   8   76.14(  61)    0   1  |    0   1  |   73.89  126 |   73.87  126 |   73.78  129 |   70.66  186  PAC-12
 128  North Texas             =  73.80    6   3   70.13( 230)    0   0  |    0   0  |   73.79  128 |   73.83  127 |   73.79  128 |   75.04  120  AMERICAN
 129  Liberty                 =  73.69    4   4   73.38( 121)    0   0  |    0   0  |   73.67  130 |   73.63  130 |   73.88  127 |   73.85  134  CUSA
 130  San Diego               =  73.66    7   3   71.68( 176)    0   0  |    0   1  |   73.78  129 |   73.67  129 |   73.16  136 |   73.92  133  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 131  Duquesne                =  73.30    6   3   66.48( 331)    0   0  |    0   0  |   73.26  132 |   73.24  131 |   73.57  131 |   73.64  137  A10
 132  Richmond                =  73.27    6   4   71.24( 194)    0   0  |    0   0  |   73.40  131 |   73.21  132 |   72.83  142 |   73.52  139  A10
 133  UIC                     =  73.19    5   3   66.22( 336)    0   0  |    0   1  |   73.14  133 |   73.11  135 |   73.50  133 |   74.54  128  MVC
 134  Portland State          =  73.09    5   4   75.27(  76)    0   0  |    0   1  |   73.04  137 |   73.14  133 |   73.27  135 |   74.16  131  BIG SKY
 135  Utah                    =  73.06    4   5   70.41( 219)    0   0  |    0   1  |   72.95  138 |   73.05  136 |   73.53  132 |   73.15  147  BIG 12
 136  Furman                  =  73.05    7   2   68.53( 283)    0   0  |    0   0  |   73.12  134 |   73.12  134 |   72.63  145 |   73.72  135  SOCON
 137  Kennesaw State          =  73.03    6   3   67.37( 311)    0   0  |    0   1  |   73.08  135 |   72.76  140 |   73.30  134 |   73.25  144  CUSA
 138  St. Thomas              =  72.99    5   7   69.07( 261)    0   0  |    0   1  |   73.08  136 |   72.75  142 |   73.10  139 |   70.04  198  SUMMIT
 139  Hawai'i                 =  72.99    4   3   70.87( 212)    0   0  |    0   0  |   72.86  140 |   72.93  138 |   73.61  130 |   74.21  129  MOUNTAIN WEST
 140  Arkansas State          =  72.88    8   2   66.39( 333)    0   0  |    0   1  |   72.78  143 |   72.99  137 |   73.12  138 |   75.39  115  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 141  UT Martin               =  72.75    5   4   72.44( 150)    0   0  |    0   0  |   72.85  141 |   72.79  139 |   72.29  150 |   70.88  178  OVC
 142  James Madison           =  72.72    6   4   70.28( 224)    0   0  |    0   0  |   72.83  142 |   72.71  144 |   72.20  154 |   71.58  161  SUN BELT
 143  Tennessee Tech          =  72.68    7   2   70.89( 208)    0   1  |    0   1  |   72.92  139 |   72.69  145 |   71.67  165 |   70.56  187  SOCON
 144  Marshall                =  72.67    5   5   69.28( 255)    0   0  |    0   2  |   72.77  144 |   72.76  141 |   72.08  157 |   70.37  189  SUN BELT
 145  App State               =  72.66    5   4   75.75(  69)    0   0  |    0   1  |   72.74  145 |   72.73  143 |   72.21  153 |   73.56  138  SUN BELT
 146  Rice                    =  72.61    7   3   71.68( 177)    0   0  |    0   0  |   72.62  146 |   72.57  147 |   72.62  146 |   73.50  140  AMERICAN
 147  Fresno State            =  72.56    7   3   67.69( 306)    0   0  |    0   0  |   72.46  148 |   72.47  150 |   73.15  137 |   74.99  122  PAC-12
 148  Towson                  =  72.48    5   4   69.09( 260)    0   0  |    0   0  |   72.44  149 |   72.54  148 |   72.54  147 |   72.01  159  CAA
 149  Fordham                 =  72.46    9   2   65.27( 350)    0   1  |    0   1  |   72.48  147 |   72.53  149 |   72.28  151 |   75.48  114  A10
 150  Yale                    =  72.37    5   5   73.30( 126)    0   0  |    0   1  |   72.28  151 |   72.30  152 |   72.92  140 |   75.18  118  IVY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 151  Siena                   =  72.35    8   3   70.44( 218)    0   1  |    0   2  |   72.27  152 |   72.46  151 |   72.47  148 |   74.72  126  METRO
 152  Kent State              =  72.30    5   3   71.64( 178)    0   0  |    0   0  |   72.02  154 |   72.63  146 |   72.87  141 |   73.36  141  MAC
 153  Central Arkansas        =  72.29    3   4   82.20(  11)    0   1  |    0   4  |   72.39  150 |   72.28  153 |   71.90  161 |   72.90  149  UAC
 154  UAB                     =  72.26    5   5   69.53( 250)    0   0  |    0   0  |   72.18  153 |   72.15  154 |   72.82  143 |   72.77  151  AMERICAN
 155  Pennsylvania            =  71.99    6   4   69.60( 249)    0   1  |    0   1  |   71.94  156 |   71.96  156 |   72.24  152 |   73.11  148  IVY
 156  Valparaiso              =  71.98    4   4   72.21( 154)    0   0  |    1   0  |   72.01  155 |   72.00  155 |   71.82  164 |   72.64  152  MVC
 157  Loyola Marymount        =  71.97    5   6   69.33( 253)    0   0  |    0   0  |   71.94  157 |   71.91  157 |   72.18  155 |   70.67  185  WCC
 158  UT Rio Grande Valley    =  71.94    4   4   72.48( 149)    0   0  |    0   0  |   71.87  159 |   71.86  158 |   72.37  149 |   73.27  142  SOUTHLAND
 159  Texas A&M-Corpus Christ =  71.89    3   5   75.72(  70)    0   0  |    0   1  |   71.85  160 |   71.84  160 |   72.16  156 |   70.91  177  SOUTHLAND
 160  Toledo                  =  71.79    5   5   72.52( 148)    0   1  |    0   1  |   71.75  161 |   71.85  159 |   71.87  163 |   73.17  146  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 161  San Francisco           =  71.78    6   4   67.71( 305)    0   0  |    0   0  |   71.73  163 |   71.76  162 |   72.01  158 |   73.27  143  WCC
 162  Loyola Chicago          =  71.73    5   4   71.19( 200)    0   0  |    0   0  |   71.88  158 |   71.72  163 |   71.08  169 |   69.96  200  A10
 163  Northern Iowa           =  71.64    3   6   74.28(  99)    0   2  |    0   2  |   71.42  167 |   71.60  165 |   72.66  144 |   74.20  130  MVC
 164  Columbia                =  71.54    6   4   66.73( 324)    0   1  |    0   1  |   71.73  162 |   71.18  169 |   71.41  167 |   71.05  174  IVY
 165  William & Mary          =  71.48    4   5   74.32(  98)    0   1  |    0   2  |   71.45  166 |   71.63  164 |   71.33  168 |   72.42  155  CAA
 166  Old Dominion            =  71.45    7   2   67.95( 301)    0   1  |    0   1  |   71.57  165 |   71.59  166 |   70.70  181 |   72.47  153  SUN BELT
 167  Hofstra                 =  71.42    3   7   74.88(  82)    0   0  |    0   2  |   71.14  171 |   71.78  161 |   71.96  159 |   71.90  160  CAA
 168  Cornell                 =  71.38    5   4   67.61( 308)    0   0  |    0   0  |   71.35  168 |   71.21  168 |   71.87  162 |   71.12  171  IVY
 169  Lamar                   =  71.38    4   4   65.89( 338)    0   0  |    0   0  |   71.60  164 |   71.09  173 |   70.96  175 |   67.93  234  SOUTHLAND
 170  Idaho                   =  71.26    2   6   72.75( 144)    0   0  |    0   0  |   71.14  172 |   71.17  170 |   71.92  160 |   69.30  211  BIG SKY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 171  Tennessee State         =  71.17    2   4   80.02(  23)    0   0  |    0   2  |   71.13  173 |   71.09  172 |   71.49  166 |   70.14  194  OVC
 172  South Dakota State      =  71.16    5   4   68.87( 270)    0   0  |    0   0  |   71.21  169 |   71.21  167 |   70.89  178 |   70.88  179  SUMMIT
 173  Charleston              =  71.13    4   4   71.22( 195)    0   0  |    0   0  |   71.18  170 |   71.16  171 |   70.89  177 |   71.44  165  CAA
 174  UT Arlington            =  71.05    4   4   72.19( 156)    0   0  |    0   0  |   71.04  174 |   71.07  174 |   71.04  172 |   72.12  156  UAC
 175  Georgia Tech            =  71.00    7   4   64.11( 359)    0   0  |    0   0  |   70.98  176 |   71.02  176 |   71.04  171 |   72.08  157  ACC
 176  San José State          =  70.98    6   4   68.37( 290)    0   0  |    0   0  |   71.03  175 |   70.86  177 |   70.97  174 |   71.26  169  MOUNTAIN WEST
 177  Bowling Green           =  70.86    5   4   67.17( 314)    0   1  |    0   1  |   70.73  177 |   71.05  175 |   71.05  170 |   71.35  167  MAC
 178  Drake                   =  70.62    4   5   69.73( 247)    0   1  |    0   1  |   70.55  178 |   70.63  178 |   70.89  179 |   69.98  199  MVC
 179  Temple                  =  70.54    3   6   71.40( 188)    0   0  |    0   0  |   70.39  183 |   70.63  179 |   71.02  173 |   70.33  191  AMERICAN
 180  Middle Tennessee        =  70.53    5   4   71.13( 204)    0   1  |    0   1  |   70.47  182 |   70.45  182 |   70.96  176 |   72.42  154  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 181  Princeton               =  70.46    6   4   72.10( 163)    0   0  |    0   0  |   70.50  180 |   70.53  180 |   70.19  187 |   71.11  172  IVY
 182  Ohio                    =  70.44    5   3   69.73( 242)    0   0  |    0   1  |   70.49  181 |   70.49  181 |   70.15  188 |   70.78  181  MAC
 183  Campbell                =  70.42    4   6   73.78( 108)    0   0  |    0   1  |   70.35  184 |   70.39  183 |   70.73  180 |   70.36  190  CAA
 184  Cal State Northridge    =  70.36    3   5   72.76( 143)    0   0  |    0   0  |   70.34  185 |   70.27  185 |   70.58  183 |   70.09  195  BIG WEST
 185  Colgate                 =  70.32    4   5   75.64(  72)    0   1  |    0   1  |   70.53  179 |   69.79  193 |   70.42  186 |   70.08  196  PATRIOT
 186  Louisiana Tech          =  70.31    5   4   69.74( 241)    0   0  |    0   1  |   70.26  186 |   70.34  184 |   70.46  185 |   71.06  173  SUN BELT
 187  Delaware                =  70.11    5   4   72.12( 162)    0   1  |    0   1  |   70.15  187 |   70.08  187 |   69.98  190 |   69.61  206  CUSA
 188  UTEP                    =  70.07    6   3   66.85( 323)    0   0  |    0   0  |   70.13  188 |   70.18  186 |   69.64  193 |   69.62  204  MOUNTAIN WEST
 189  New Mexico State        =  70.07    1   8   77.09(  50)    0   1  |    0   3  |   69.98  190 |   69.96  190 |   70.64  182 |   66.75  256  CUSA
 190  East Tennessee State    =  70.03    5   4   68.45( 286)    0   0  |    0   1  |   70.04  189 |   70.03  189 |   69.96  191 |   71.49  164  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 191  Samford                 =  69.93    4   3   72.99( 136)    0   0  |    0   0  |   69.91  193 |   69.90  192 |   70.02  189 |   71.28  168  SOCON
 192  Massachusetts           =  69.87    5   4   68.55( 282)    0   0  |    0   0  |   69.93  192 |   69.91  191 |   69.49  197 |   70.27  192  MAC
 193  Western Michigan        =  69.85    5   3   68.81( 274)    0   0  |    0   0  |   69.97  191 |   70.04  188 |   68.99  204 |   68.96  217  MAC
 194  Portland                =  69.57    4   5   72.99( 135)    0   0  |    0   0  |   69.52  196 |   69.54  195 |   69.80  192 |   70.82  180  WCC
 195  Florida International   =  69.55    5   3   67.11( 316)    0   0  |    0   0  |   69.53  195 |   69.55  194 |   69.64  194 |   70.99  176  CUSA
 196  Stony Brook             =  69.54    5   2   66.33( 335)    0   0  |    0   0  |   69.53  194 |   69.53  196 |   69.59  196 |   70.37  188  CAA
 197  Northern Illinois       =  69.24    7   3   72.72( 145)    0   0  |    0   1  |   69.45  197 |   69.22  199 |   68.37  220 |   69.61  207  HORIZON
 198  Mercer                  =  69.22    4   6   75.88(  66)    0   1  |    0   1  |   69.22  199 |   69.20  200 |   69.29  198 |   70.70  183  SOCON
 199  Howard                  =  69.21    5   5   68.78( 277)    0   0  |    0   0  |   69.21  200 |   69.23  198 |   69.16  200 |   70.07  197  MEAC
 200  Elon                    =  69.18    4   5   73.47( 117)    0   0  |    0   1  |   69.27  198 |   69.19  201 |   68.75  209 |   68.87  219  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 201  UC San Diego            =  69.06    3   5   72.05( 165)    0   1  |    0   1  |   68.93  203 |   69.04  203 |   69.64  195 |   71.50  163  BIG WEST
 202  Florida Gulf Coast      =  69.03    2   7   74.75(  88)    0   0  |    0   0  |   69.08  201 |   69.08  202 |   68.69  211 |   65.94  269  ATLANTIC SUN
 203  Queens University       =  68.99    5   7   78.37(  33)    0   2  |    0   5  |   68.80  207 |   69.30  197 |   69.24  199 |   71.38  166  ATLANTIC SUN
 204  Radford                 =  68.94    3   6   73.30( 127)    0   0  |    0   1  |   68.97  202 |   68.97  204 |   68.75  210 |   67.06  246  BIG SOUTH
 205  Green Bay               =  68.84    4   6   73.11( 131)    0   0  |    0   2  |   68.81  205 |   68.90  205 |   68.87  207 |   68.80  220  HORIZON
 206  Denver                  =  68.80    2   8   74.80(  86)    0   1  |    0   1  |   68.85  204 |   68.78  208 |   68.62  213 |   65.57  273  WCC
 207  Western Carolina        =  68.75    2   5   76.39(  57)    0   0  |    0   1  |   68.76  208 |   68.76  209 |   68.66  212 |   67.63  242  SOCON
 208  Pepperdine              =  68.70    5   4   67.51( 309)    0   0  |    0   0  |   68.80  206 |   68.72  210 |   68.23  223 |   67.66  240  WCC
 209  Merrimack               =  68.68    4   7   69.06( 262)    0   1  |    0   1  |   68.60  209 |   68.63  212 |   69.06  202 |   67.59  243  METRO
 210  South Alabama           =  68.65    6   5   69.05( 265)    0   0  |    0   1  |   68.54  213 |   68.86  207 |   68.77  208 |   70.72  182  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 211  Buffalo                 =  68.64    2   5   74.50(  93)    0   0  |    0   0  |   68.58  210 |   68.63  211 |   68.94  205 |   68.55  224  MAC
 212  Troy                    =  68.60    4   6   71.31( 191)    0   0  |    0   2  |   68.53  214 |   68.52  214 |   69.00  203 |   70.17  193  SUN BELT
 213  UC Davis                =  68.57    5   4   65.31( 348)    0   0  |    0   0  |   68.47  215 |   68.49  216 |   69.14  201 |   69.38  210  MOUNTAIN WEST
 214  California Baptist      =  68.56    5   5   68.95( 268)    0   0  |    0   0  |   67.98  222 |   68.86  206 |   70.47  184 |   72.02  158  BIG WEST
 215  Austin Peay             =  68.55    1   6   74.76(  87)    0   0  |    0   0  |   68.57  211 |   68.51  215 |   68.54  216 |   67.89  236  UAC
 216  Cal Poly                =  68.54    2   5   79.08(  27)    0   1  |    0   1  |   68.54  212 |   68.54  213 |   68.55  215 |   69.21  212  BIG WEST
 217  La Salle                =  68.38    6   4   68.31( 293)    0   1  |    0   1  |   68.28  218 |   68.30  217 |   68.91  206 |   70.69  184  A10
 218  Eastern Michigan        =  68.35    5   4   69.78( 240)    0   0  |    0   0  |   68.47  216 |   68.15  222 |   68.24  222 |   69.67  203  MAC
 219  American University     =  68.22    5   6   74.20( 100)    0   0  |    0   1  |   68.30  217 |   68.24  218 |   67.89  227 |   69.00  216  PATRIOT
 220  Monmouth                =  68.20    1   9   78.13(  35)    0   1  |    0   3  |   68.21  220 |   68.15  221 |   68.22  224 |   67.02  248  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 221  Youngstown State        =  68.19    5   4   72.13( 160)    0   0  |    0   2  |   68.13  221 |   68.21  219 |   68.40  218 |   71.53  162  HORIZON
 222  Boston University       =  68.16    6   4   69.61( 248)    0   0  |    0   0  |   68.22  219 |   68.20  220 |   67.85  228 |   69.62  205  PATRIOT
 223  Utah Tech               =  68.00    2   6   79.18(  26)    0   1  |    0   1  |   67.87  224 |   67.96  225 |   68.62  214 |   69.19  213  BIG SKY
 224  Tarleton State          =  67.91    3   4   73.66( 112)    0   0  |    0   1  |   67.81  226 |   68.00  224 |   68.17  226 |   69.45  208  UAC
 225  Harvard                 =  67.90    1   8   71.92( 170)    0   1  |    0   1  |   67.84  225 |   67.78  229 |   68.34  221 |   66.08  266  IVY
 226  UMass Lowell            =  67.86    6   5   71.50( 184)    0   0  |    0   1  |   67.95  223 |   67.96  226 |   67.25  238 |   67.65  241  AM. EAST
 227  Eastern Washington      =  67.72    1   8   79.87(  24)    0   0  |    0   0  |   67.60  231 |   67.93  227 |   67.85  229 |   68.95  218  BIG SKY
 228  Drexel                  =  67.69    4   5   70.00( 235)    0   1  |    0   1  |   67.67  229 |   67.67  230 |   67.76  232 |   69.11  214  CAA
 229  Montana                 =  67.68    2   6   77.62(  39)    0   1  |    0   1  |   67.47  236 |   68.12  223 |   67.78  231 |   69.07  215  BIG SKY
 230  North Dakota State      =  67.66    2  10   74.42(  95)    0   0  |    0   1  |   67.51  234 |   67.54  235 |   68.54  217 |   67.66  239  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 231  Chattanooga             =  67.66    4   4   68.82( 273)    0   1  |    0   1  |   67.80  227 |   67.81  228 |   66.75  248 |   66.01  268  SOCON
 232  Tulane                  =  67.64    4   6   66.71( 325)    0   0  |    0   0  |   67.62  230 |   67.58  233 |   67.82  230 |   66.20  264  AMERICAN
 233  Bethune-Cookman         =  67.59    0   9   83.59(   9)    0   2  |    0   3  |   67.69  228 |   67.63  231 |   67.07  241 |   63.51  301  SWAC
 234  Long Beach State        =  67.57    4   7   75.59(  73)    0   1  |    0   1  |   67.55  233 |   67.57  234 |   67.66  233 |   69.38  209  BIG WEST
 235  Bradley                 =  67.56    2   7   69.84( 239)    0   0  |    0   0  |   67.47  237 |   67.45  237 |   68.20  225 |   68.44  226  MVC
 236  Evansville              =  67.53    5   4   69.73( 246)    0   0  |    0   1  |   67.58  232 |   67.45  236 |   67.46  236 |   67.91  235  MVC
 237  Oral Roberts            =  67.50    3   4   77.32(  44)    0   0  |    0   2  |   67.50  235 |   67.58  232 |   67.35  237 |   67.81  237  SUMMIT
 238  Jacksonville State      =  67.32    4   6   69.73( 245)    0   1  |    0   1  |   67.28  239 |   67.33  238 |   67.50  235 |   68.46  225  CUSA
 239  Northeastern            =  67.26    4   7   73.88( 104)    0   1  |    0   1  |   67.28  240 |   67.27  239 |   67.17  239 |   66.99  249  CAA
 240  Houston Christian       =  67.24    5   3   65.03( 354)    0   0  |    0   0  |   67.30  238 |   67.26  240 |   66.99  243 |   66.87  252  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 241  Indiana State           =  67.16    3   5   66.50( 329)    0   0  |    0   0  |   67.08  241 |   67.07  241 |   67.65  234 |   66.82  254  MVC
 242  Northern Colorado       =  67.11    3   5   72.00( 166)    0   1  |    0   1  |   66.86  245 |   67.02  242 |   68.38  219 |   71.18  170  BIG SKY
 243  Northern Arizona        =  66.95    2   6   78.18(  34)    0   1  |    0   1  |   67.04  242 |   66.95  244 |   66.53  255 |   65.02  283  BIG SKY
 244  Georgia State           =  66.90    3   7   68.22( 296)    0   0  |    0   0  |   66.97  243 |   66.98  243 |   66.46  257 |   62.69  315  SUN BELT
 245  UC Riverside            =  66.87    2   5   72.57( 146)    0   0  |    0   0  |   66.88  244 |   66.93  245 |   66.70  250 |   66.41  261  BIG WEST
 246  Lipscomb                =  66.86    3   7   75.80(  67)    0   0  |    0   4  |   66.84  246 |   66.83  246 |   67.01  242 |   68.17  230  ATLANTIC SUN
 247  Charleston Southern     =  66.75    4   6   69.17( 259)    0   0  |    0   0  |   66.72  247 |   66.72  248 |   66.89  245 |   66.83  253  BIG SOUTH
 248  Georgia Southern        =  66.72    4   7   69.21( 257)    0   0  |    0   0  |   66.63  248 |   66.70  250 |   67.10  240 |   66.81  255  SUN BELT
 249  Vermont                 =  66.62    3   9   70.94( 206)    0   1  |    0   1  |   66.59  250 |   66.63  252 |   66.74  249 |   64.93  286  AM. EAST
 250  East Carolina           =  66.58    4   6   65.71( 341)    0   0  |    0   0  |   66.60  249 |   66.60  253 |   66.46  256 |   65.23  281  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 251  Longwood                =  66.54    5   4   69.21( 258)    0   0  |    0   0  |   66.52  251 |   66.53  254 |   66.65  252 |   68.66  222  BIG SOUTH
 252  Bellarmine              =  66.50    5   6   74.55(  91)    0   2  |    0   2  |   66.48  253 |   66.51  255 |   66.56  254 |   68.73  221  ATLANTIC SUN
 253  Milwaukee               =  66.48    1   9   80.72(  17)    0   1  |    0   3  |   66.48  252 |   66.69  251 |   66.06  265 |   64.94  285  HORIZON
 254  Idaho State             =  66.46    2   7   76.21(  60)    0   1  |    0   1  |   66.33  254 |   66.78  247 |   66.45  258 |   66.41  262  BIG SKY
 255  UNC Asheville           =  66.30    3   7   72.00( 167)    0   0  |    0   1  |   66.19  256 |   66.17  259 |   66.98  244 |   66.43  259  BIG SOUTH
 256  Southern Miss           =  66.28    4   7   71.19( 199)    0   1  |    0   1  |   66.27  255 |   66.26  256 |   66.37  260 |   67.57  244  SUN BELT
 257  North Dakota            =  66.24    5   5   70.12( 231)    0   0  |    0   1  |   66.15  257 |   66.26  257 |   66.62  253 |   68.19  228  SUMMIT
 258  Abilene Christian       =  66.12    3   4   71.20( 198)    0   0  |    0   0  |   66.08  259 |   66.08  261 |   66.38  259 |   67.96  233  UAC
 259  North Carolina A&T      =  66.05    4   3   63.23( 364)    0   0  |    0   0  |   66.15  258 |   65.80  265 |   66.09  264 |   65.31  278  CAA
 260  Oakland                 =  66.03    1  11   84.08(   7)    0   2  |    0   5  |   65.83  260 |   66.15  260 |   66.68  251 |   68.09  231  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 261  Northern Kentucky       =  65.99    4   5   70.05( 233)    0   1  |    0   2  |   65.47  269 |   66.72  249 |   66.89  246 |   69.94  201  HORIZON
 262  Wofford                 =  65.83    3   7   71.88( 172)    0   0  |    0   2  |   65.74  262 |   65.81  264 |   66.26  262 |   66.38  263  SOCON
 263  Winthrop                =  65.83    1   8   67.93( 302)    0   1  |    0   1  |   65.68  265 |   65.67  267 |   66.81  247 |   64.88  288  BIG SOUTH
 264  South Dakota            =  65.81    4   7   69.05( 266)    0   1  |    0   1  |   65.69  264 |   65.88  263 |   66.21  263 |   65.53  276  SUMMIT
 265  Missouri State          =  65.80    2   4   68.95( 267)    0   0  |    0   0  |   65.59  267 |   66.18  258 |   66.00  266 |   68.18  229  CUSA
 266  Central Michigan        =  65.74    3   6   73.76( 109)    0   0  |    0   0  |   65.76  261 |   65.90  262 |   65.31  279 |   66.94  251  MAC
 267  Northwestern State      =  65.67    2   6   77.20(  47)    0   0  |    0   1  |   65.63  266 |   65.61  268 |   65.97  267 |   65.50  277  SOUTHLAND
 268  Cal State Bakersfield   =  65.62    4   4   68.39( 289)    0   0  |    0   0  |   65.73  263 |   65.72  266 |   64.93  283 |   64.23  293  BIG WEST
 269  Sacramento State        =  65.52    0   6   77.11(  49)    0   0  |    0   0  |   65.51  268 |   65.50  269 |   65.61  272 |   63.75  298  BIG WEST
 270  Dartmouth               =  65.38    2   5   67.86( 303)    0   0  |    0   0  |   65.33  270 |   65.37  270 |   65.61  271 |   64.10  294  IVY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 271  Weber State             =  65.29    3   7   73.66( 111)    0   1  |    0   1  |   65.05  273 |   65.28  272 |   66.35  261 |   68.37  227  BIG SKY
 272  Presbyterian            =  65.21    2   7   74.53(  92)    0   0  |    0   1  |   65.16  271 |   65.13  274 |   65.54  275 |   65.09  282  BIG SOUTH
 273  Marist                  =  65.16    3   6   65.37( 346)    0   0  |    0   0  |   65.09  272 |   65.03  276 |   65.70  268 |   65.60  272  METRO
 274  Quinnipiac              =  65.13    2   7   68.24( 295)    0   1  |    0   1  |   65.04  274 |   65.11  275 |   65.55  274 |   64.60  290  METRO
 275  Omaha                   =  65.10    3   6   75.10(  80)    0   3  |    0   3  |   64.91  277 |   65.30  271 |   65.57  273 |   67.02  247  SUMMIT
 276  SIU Edwardsville        =  65.00    3   6   70.20( 227)    0   1  |    0   2  |   64.98  275 |   64.82  279 |   65.39  277 |   65.55  275  OVC
 277  Iona                    =  64.99    5   6   65.59( 344)    0   1  |    0   1  |   64.94  276 |   65.01  277 |   65.17  280 |   66.16  265  METRO
 278  Fairfield               =  64.97    6   4   65.80( 339)    0   0  |    0   0  |   64.74  278 |   65.16  273 |   65.61  270 |   68.57  223  METRO
 279  Coastal Carolina        =  64.78    4   6   70.67( 215)    0   1  |    0   2  |   64.56  281 |   64.93  278 |   65.44  276 |   66.97  250  SUN BELT
 280  Robert Morris           =  64.74    1   9   74.82(  85)    0   0  |    0   1  |   64.59  280 |   64.58  282 |   65.67  269 |   66.63  257  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 281  Grambling               =  64.72    3   5   73.42( 119)    0   1  |    0   1  |   64.74  279 |   64.72  281 |   64.62  285 |   65.66  270  SWAC
 282  SE Louisiana            =  64.69    5   6   76.97(  52)    0   1  |    0   3  |   64.55  282 |   64.76  280 |   65.17  281 |   69.67  202  SOUTHLAND
 283  LSU New Orleans         =  64.48    1   7   73.86( 105)    0   2  |    0   3  |   64.33  288 |   64.34  285 |   65.35  278 |   65.56  274  SOUTHLAND
 284  Purdue Fort Wayne       =  64.44    4   5   66.91( 321)    0   0  |    0   0  |   64.39  285 |   64.55  283 |   64.47  287 |   66.58  258  HORIZON
 285  Lindenwood              =  64.42    1   7   73.23( 129)    0   1  |    0   2  |   64.45  283 |   63.98  290 |   65.10  282 |   63.51  302  OVC
 286  Ball State              =  64.38    2   6   72.13( 161)    0   0  |    0   2  |   64.37  286 |   64.30  286 |   64.55  286 |   64.00  295  MAC
 287  IU Indianapolis         =  64.35    5   5   68.10( 299)    0   0  |    0   0  |   64.37  287 |   64.40  284 |   64.19  292 |   65.64  271  HORIZON
 288  Long Island University  =  64.22    1  10   75.55(  74)    0   0  |    0   1  |   64.19  290 |   64.17  288 |   64.43  288 |   64.97  284  NEC
 289  Jacksonville            =  64.17    1   8   78.41(  30)    0   2  |    0   2  |   64.11  292 |   64.19  287 |   64.43  289 |   62.04  320  ATLANTIC SUN
 290  Lehigh                  =  64.16    4   5   66.50( 330)    0   0  |    0   1  |   64.42  284 |   63.50  297 |   64.26  290 |   64.68  289  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 291  East Texas A&M          =  64.10    3   6   77.29(  46)    0   0  |    0   0  |   64.22  289 |   64.03  289 |   63.76  298 |   67.71  238  SOUTHLAND
 292  Eastern Kentucky        =  63.96    1   6   74.38(  97)    0   0  |    0   1  |   64.14  291 |   63.59  296 |   63.83  296 |   63.72  299  UAC
 293  Lafayette               =  63.92    3   7   68.49( 284)    0   0  |    0   0  |   63.93  293 |   63.92  291 |   63.86  295 |   61.76  325  PATRIOT
 294  Incarnate Word          =  63.90    0  10   78.62(  29)    0   1  |    0   2  |   63.76  295 |   63.69  293 |   64.89  284 |   62.91  313  SOUTHLAND
 295  Southeast Missouri Stat =  63.87    1   8   75.67(  71)    0   0  |    0   1  |   63.86  294 |   63.76  292 |   64.11  294 |   64.24  292  OVC
 296  UNC Greensboro          =  63.62    2   6   69.37( 252)    0   0  |    0   0  |   63.63  297 |   63.62  294 |   63.52  300 |   62.24  318  SOCON
 297  Kansas City             =  63.52    5   6   67.28( 313)    0   0  |    0   0  |   63.66  296 |   63.61  295 |   62.80  309 |   61.41  335  SUMMIT
 298  Louisiana               =  63.41    1   6   73.14( 130)    0   0  |    0   1  |   63.39  298 |   63.33  299 |   63.65  299 |   62.34  317  SUN BELT
 299  Little Rock             =  63.35    2   6   71.63( 179)    0   0  |    0   0  |   63.35  299 |   63.39  298 |   63.27  301 |   63.01  312  UAC
 300  Prairie View A&M        =  63.27    0   7   84.65(   6)    0   1  |    0   4  |   63.31  300 |   63.26  300 |   63.13  307 |   61.69  327  SWAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 301  UMBC                    =  63.26    4   7   71.40( 189)    0   0  |    0   2  |   63.11  301 |   63.09  302 |   64.20  291 |   67.33  245  AM. EAST
 302  Nicholls                =  63.07    1   9   72.93( 140)    0   0  |    0   1  |   63.05  302 |   63.05  303 |   63.22  302 |   63.79  296  SOUTHLAND
 303  Saint Peter's           =  63.02    2   7   68.81( 275)    0   0  |    0   1  |   62.85  304 |   62.81  305 |   64.17  293 |   63.78  297  METRO
 304  Brown                   =  62.90    3   8   65.61( 342)    0   0  |    0   0  |   62.86  303 |   62.88  304 |   63.16  305 |   61.76  326  IVY
 305  Southern Utah           =  62.78    0   9   76.29(  59)    0   1  |    0   1  |   62.70  307 |   62.75  307 |   63.18  303 |   61.91  322  BIG SKY
 306  Sacred Heart            =  62.78    3   6   66.36( 334)    0   0  |    0   0  |   62.70  306 |   62.75  306 |   63.14  306 |   63.22  308  METRO
 307  Central Connecticut     =  62.73    4   4   68.35( 292)    0   0  |    0   0  |   62.41  309 |   63.22  301 |   63.16  304 |   66.04  267  NEC
 308  Wagner                  =  62.71    0   8   88.46(   2)    0   3  |    0   4  |   62.73  305 |   62.58  311 |   62.89  308 |   63.27  306  NEC
 309  Alabama A&M             =  62.69    3   4   68.57( 281)    0   0  |    0   0  |   62.68  308 |   62.75  308 |   62.63  310 |   63.48  303  SWAC
 310  Navy                    =  62.49    4   6   65.78( 340)    0   0  |    0   0  |   62.10  312 |   62.69  309 |   63.81  297 |   68.04  232  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 311  Mercyhurst              =  62.22    4   6   71.21( 197)    0   1  |    0   2  |   62.19  310 |   62.12  313 |   62.58  312 |   65.28  280  NEC
 312  Fairleigh Dickinson     =  62.20    5   4   71.43( 187)    0   1  |    0   1  |   61.94  314 |   62.61  310 |   62.56  313 |   66.42  260  NEC
 313  Stetson                 =  62.15    0   7   86.68(   3)    0   3  |    0   3  |   62.16  311 |   62.10  314 |   62.21  315 |   62.18  319  ATLANTIC SUN
 314  New Hampshire           =  61.86    5   6   68.69( 280)    0   0  |    0   2  |   61.96  313 |   61.93  315 |   61.34  325 |   63.13  310  AM. EAST
 315  Air Force               =  61.86    5   5   66.58( 327)    0   0  |    0   0  |   61.88  315 |   61.85  316 |   61.82  321 |   63.63  300  MOUNTAIN WEST
 316  The Citadel             =  61.85    3   6   71.25( 193)    0   0  |    0   0  |   61.84  316 |   61.83  317 |   61.91  318 |   61.77  324  SOCON
 317  Morehead State          =  61.75    2   7   70.88( 210)    0   1  |    0   1  |   61.63  319 |   61.64  321 |   62.51  314 |   63.08  311  OVC
 318  North Alabama           =  61.72    2   5   77.82(  37)    0   1  |    0   1  |   61.83  317 |   61.81  318 |   61.08  330 |   62.55  316  UAC
 319  Cleveland State         =  61.65    3   5   71.53( 182)    0   0  |    0   1  |   61.29  324 |   62.32  312 |   61.91  319 |   64.40  291  HORIZON
 320  Le Moyne                =  61.63    2   8   71.52( 183)    0   1  |    0   2  |   61.61  320 |   61.49  323 |   61.99  316 |   61.56  330  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 321  Bryant                  =  61.61    3   8   72.00( 168)    0   0  |    0   0  |   61.67  318 |   61.71  319 |   61.15  327 |   61.55  332  AM. EAST
 322  Hampton                 =  61.60    0   9   73.80( 107)    0   0  |    0   0  |   61.57  322 |   61.58  322 |   61.80  322 |   61.48  333  CAA
 323  Chicago State           =  61.53    4   8   75.91(  65)    0   1  |    0   2  |   61.61  321 |   61.13  327 |   61.97  317 |   64.90  287  NEC
 324  Southern                =  61.45    0   8   88.59(   1)    0   3  |    0   6  |   61.35  323 |   61.47  324 |   61.83  320 |   63.42  304  SWAC
 325  North Florida           =  61.18    3   5   71.45( 186)    0   2  |    0   2  |   61.20  326 |   61.19  326 |   61.09  328 |   63.15  309  ATLANTIC SUN
 326  West Florida            =  61.15    1   7   71.95( 169)    0   0  |    0   1  |   61.21  325 |   61.19  325 |   60.82  332 |   59.20  348  ATLANTIC SUN
 327  Detroit Mercy           =  61.09    1   8   73.92( 102)    0   1  |    0   2  |   60.50  333 |   61.65  320 |   62.62  311 |   65.30  279  HORIZON
 328  Bucknell                =  60.96    3   9   72.95( 138)    0   1  |    0   1  |   60.89  328 |   60.81  328 |   61.53  324 |   63.39  305  PATRIOT
 329  South Carolina Upstate  =  60.81    3   7   65.05( 352)    0   0  |    0   0  |   60.65  330 |   60.68  331 |   61.78  323 |   61.55  331  BIG SOUTH
 330  Maine                   =  60.70    4   8   69.05( 263)    0   0  |    0   0  |   60.73  329 |   60.72  329 |   60.55  333 |   61.65  328  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 331  West Georgia            =  60.68    1   6   70.16( 228)    0   0  |    0   0  |   60.53  332 |   60.71  330 |   61.29  326 |   61.31  338  UAC
 332  UTSA                    =  60.60    4   6   68.11( 298)    0   0  |    0   1  |   61.01  327 |   59.90  340 |   60.18  336 |   62.88  314  AMERICAN
 333  VMI                     =  60.51    4   5   64.57( 356)    0   0  |    0   1  |   60.64  331 |   60.51  332 |   59.93  340 |   58.82  349  SOCON
 334  Stonehill               =  60.45    2   6   74.49(  94)    0   1  |    0   1  |   60.33  335 |   60.46  333 |   60.94  331 |   62.00  321  NEC
 335  Manhattan               =  60.41    4   7   65.30( 349)    0   1  |    0   1  |   60.39  334 |   60.09  338 |   61.08  329 |   61.40  336  METRO
 336  New Haven               =  60.30    3   6   67.04( 320)    0   0  |    0   0  |   60.33  336 |   60.21  335 |   60.34  335 |   61.63  329  NEC
 337  Alabama State           =  60.26    1   6   82.24(  10)    0   1  |    0   2  |   60.29  337 |   60.25  334 |   60.13  337 |   63.24  307  SWAC
 338  Binghamton              =  60.13    5   5   66.01( 337)    0   0  |    0   0  |   60.20  338 |   60.18  337 |   59.71  341 |   61.33  337  AM. EAST
 339  Southern Indiana        =  59.94    1   8   69.92( 237)    0   1  |    0   1  |   59.93  339 |   59.93  339 |   59.97  339 |   58.24  352  OVC
 340  Army                    =  59.84    4   6   63.81( 361)    0   1  |    0   1  |   59.89  340 |   59.65  341 |   59.99  338 |   61.25  339  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 341  Mount St. Mary's        =  59.71    3   7   64.36( 358)    0   0  |    0   0  |   59.34  341 |   60.20  336 |   60.41  334 |   61.86  323  METRO
 342  North Carolina Central  =  59.03    0   8   73.38( 122)    0   0  |    0   0  |   59.08  342 |   59.07  343 |   58.71  347 |   55.47  360  MEAC
 343  Norfolk State           =  58.95    1   9   74.60(  90)    0   0  |    0   1  |   58.70  344 |   59.18  342 |   59.57  342 |   60.43  342  MEAC
 344  Niagara                 =  58.92    4   6   64.83( 355)    0   2  |    0   2  |   58.83  343 |   58.88  344 |   59.39  343 |   60.59  341  METRO
 345  UAlbany                 =  58.71    3   8   65.06( 351)    0   0  |    0   0  |   58.67  345 |   58.60  346 |   59.06  344 |   59.84  344  AM. EAST
 346  Texas Southern          =  58.69    0   8   80.49(  20)    0   0  |    0   2  |   58.63  346 |   58.66  345 |   59.01  345 |   59.37  347  SWAC
 347  South Carolina State    =  58.33    3   6   68.42( 287)    0   0  |    0   0  |   58.41  347 |   58.26  347 |   58.12  350 |   59.37  346  MEAC
 348  UL Monroe               =  58.19    0  10   78.40(  31)    0   1  |    0   3  |   58.35  348 |   57.97  351 |   57.94  351 |   55.37  361  SUN BELT
 349  Delaware State          =  58.15    2   7   65.04( 353)    0   0  |    0   0  |   58.18  349 |   58.19  348 |   57.94  352 |   55.66  359  MEAC
 350  Eastern Illinois        =  58.11    0  10   80.63(  18)    0   3  |    0   4  |   58.05  351 |   58.00  350 |   58.55  349 |   58.69  350  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 351  Jackson State           =  57.99    2   7   83.76(   8)    0   2  |    0   4  |   58.09  350 |   58.04  349 |   57.48  354 |   61.47  334  SWAC
 352  NJIT                    =  57.87    3  10   71.14( 203)    0   0  |    0   1  |   57.67  353 |   57.77  353 |   58.87  346 |   60.95  340  AM. EAST
 353  Loyola Maryland         =  57.84    1   7   70.89( 209)    0   1  |    0   1  |   57.68  352 |   57.82  352 |   58.56  348 |   59.42  345  PATRIOT
 354  Western Illinois        =  57.31    1   9   69.24( 256)    0   1  |    0   2  |   57.36  354 |   57.28  354 |   57.12  355 |   53.76  364  OVC
 355  Coppin State            =  57.17    1   9   77.67(  38)    0   0  |    0   0  |   57.22  355 |   57.28  355 |   56.72  356 |   54.77  362  MEAC
 356  Holy Cross              =  56.59    1   9   67.09( 319)    0   0  |    0   0  |   56.43  358 |   56.48  358 |   57.50  353 |   57.67  354  PATRIOT
 357  Maryland Eastern Shore  =  56.56    0  11   77.43(  42)    0   0  |    0   0  |   56.52  357 |   56.86  356 |   56.19  357 |   56.68  357  MEAC
 358  Mississippi Valley Stat =  56.55    0   9   86.41(   4)    0   2  |    0   3  |   56.62  356 |   56.69  357 |   55.96  359 |   50.64  365  SWAC
 359  Gardner-Webb            =  56.14    1   7   72.81( 142)    0   2  |    0   2  |   56.14  359 |   56.18  359 |   56.05  358 |   54.56  363  BIG SOUTH
 360  Morgan State            =  55.54    2   7   63.72( 362)    0   0  |    0   0  |   55.41  360 |   55.75  360 |   55.71  360 |   56.99  356  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.87]                                               [  3.85]       [  3.87]       [  3.97]       [  3.03]
 361  Canisius                =  54.86    3   7   63.97( 360)    0   0  |    0   0  |   54.66  361 |   54.85  361 |   55.70  361 |   58.46  351  METRO
 362  Rider                   =  54.79    2  10   71.16( 202)    0   2  |    0   2  |   54.66  362 |   54.71  362 |   55.51  362 |   57.50  355  METRO
 363  Florida A&M             =  53.14    0   9   71.35( 190)    0   0  |    0   1  |   52.92  363 |   52.88  363 |   54.54  363 |   57.69  353  SWAC
 364  Alcorn State            =  50.99    0  10   80.52(  19)    0   1  |    0   3  |   50.65  364 |   51.46  364 |   51.56  364 |   56.07  358  SWAC
 365  Arkansas-Pine Bluff     =  47.65    0  11   86.10(   5)    0   2  |    0   7  |   47.00  365 |   48.56  365 |   48.73  365 |   59.89  343  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         86.39     16   Vanderbilt
   2  BIG 12                      86.33     16   Houston
   3  BIG TEN                     85.25     18   Illinois
   4  BIG EAST                    84.28     11   St. John's
   5  ACC                         83.58     18   Duke
   6  PAC-12                      81.20      9   Utah State
   7  A10                         76.49     14   Saint Louis
   8  MOUNTAIN WEST               74.96     10   New Mexico
   9  WCC                         74.52     10   Saint Mary's
  10  AMERICAN                    73.64     13   Wichita State
  11  MVC                         72.47     11   Murray State
  12  CUSA                        71.18     10   Sam Houston
  13  MAC                         70.52     12   Akron
  14  BIG WEST                    70.39     12   UC Santa Barbara
  15  CAA                         69.35     13   UNC Wilmington
  16  IVY                         69.24      8   Yale
  17  SOUTHLAND                   68.41     12   McNeese
  18  SUN BELT                    68.30     14   Arkansas State
  19  BIG SKY                     68.27     11   Montana State
  20  SOCON                       67.56     11   Furman
  21  SUMMIT                      67.50      8   St. Thomas
  22  HORIZON                     66.60     12   Wright State
  23  BIG SOUTH                   66.45      9   High Point
  24  UAC                         66.18      9   Central Arkansas
  25  ATLANTIC SUN                65.00      8   Florida Gulf Coast
  26  OVC                         63.81      9   UT Martin
  27  PATRIOT                     63.25     10   Colgate
  28  METRO                       62.75     13   Siena
  29  AM. EAST                    62.07      9   UMass Lowell
  30  NEC                         62.00      9   Long Island University
  31  MEAC                        59.12      8   Howard
  32  SWAC                        58.75     12   Bethune-Cookman
```
