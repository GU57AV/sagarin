# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-07. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 07 Monday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.97 = 9.0 points. The chance of winning is about
NORMDIST(margin / 11.4): favoured by 9.0, the home team wins 78% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
   1  Illinois                = 102.12    8   1   72.75( 149)    2   1  |    2   1  |  102.54    1 |  101.82    1 |  100.88    1 |   94.07    4  BIG TEN
   2  Houston                 =  96.96   10   0   73.45( 126)    2   0  |    2   0  |   97.07    2 |   97.09    2 |   96.23    2 |   95.43    1  BIG 12
   3  Duke                    =  95.59    7   2   76.31(  52)    2   2  |    2   2  |   95.71    3 |   95.29    3 |   95.60    3 |   94.48    2  ACC
   4  Vanderbilt              =  94.88   10   0   72.93( 143)    0   0  |    1   0  |   94.99    4 |   94.97    4 |   94.20    5 |   92.56    6  SEC
   5  Arizona                 =  94.13    8   2   81.02(  16)    1   2  |    3   2  |   94.10    5 |   94.09    5 |   94.34    4 |   94.16    3  BIG 12
   6  Kansas                  =  93.07    9   1   76.86(  45)    0   1  |    2   1  |   93.26    6 |   93.03    6 |   92.36    8 |   90.43   10  BIG 12
   7  St. John's              =  92.75    9   1   75.05(  71)    2   1  |    2   1  |   92.87    7 |   92.62    7 |   92.48    6 |   91.33    8  BIG EAST
   8  Miami                   =  92.53    9   2   69.67( 250)    1   1  |    3   2  |   92.73    9 |   92.13   10 |   92.41    7 |   87.49   23  ACC
   9  Utah State              =  92.52    8   1   69.69( 249)    0   0  |    1   0  |   92.74    8 |   92.37    9 |   91.88   10 |   87.06   25  PAC-12
  10  Florida                 =  92.36    8   2   79.58(  30)    1   2  |    3   2  |   92.39   10 |   92.38    8 |   92.17    9 |   93.34    5  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
  11  UConn                   =  91.77    5   3   82.78(  10)    1   3  |    2   3  |   91.86   11 |   91.85   12 |   91.27   12 |   89.68   11  BIG EAST
  12  Michigan                =  91.16    6   4   79.62(  29)    1   2  |    2   2  |   90.75   13 |   91.89   11 |   91.51   11 |   91.11    9  BIG TEN
  13  UCLA                    =  91.01    9   1   73.09( 140)    2   0  |    2   1  |   91.23   12 |   91.13   13 |   89.87   15 |   88.51   21  BIG TEN
  14  Iowa State              =  90.51    6   3   73.22( 136)    0   2  |    2   2  |   90.39   15 |   90.40   14 |   91.20   13 |   88.90   17  BIG 12
  15  Gonzaga                 =  90.49    5   3   80.19(  23)    0   1  |    2   2  |   90.65   14 |   90.30   15 |   90.16   14 |   87.54   22  PAC-12
  16  Texas Tech              =  90.08    7   1   72.73( 150)    1   1  |    2   1  |   90.19   16 |   90.15   17 |   89.49   17 |   89.43   13  BIG 12
  17  Michigan State          =  90.06    8   1   73.99( 103)    1   1  |    3   1  |   90.10   17 |   90.18   16 |   89.67   16 |   91.85    7  BIG TEN
  18  BYU                     =  89.76    8   1   74.30(  96)    0   0  |    1   1  |   89.78   19 |   89.87   18 |   89.47   18 |   88.55   20  BIG 12
  19  Texas                   =  89.66    9   0   68.65( 286)    1   0  |    3   0  |   89.80   18 |   89.80   19 |   88.77   21 |   89.27   15  SEC
  20  Virginia                =  89.49    9   1   72.46( 159)    0   0  |    2   0  |   89.60   21 |   89.51   20 |   88.96   20 |   88.79   19  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
  21  Texas A&M               =  89.46    9   1   69.88( 241)    0   0  |    3   0  |   89.75   20 |   88.99   22 |   89.06   19 |   86.17   28  SEC
  22  Nebraska                =  89.18    8   1   72.35( 164)    0   0  |    0   1  |   89.27   22 |   89.21   21 |   88.68   22 |   88.89   18  BIG TEN
  23  Indiana                 =  88.56   11   0   70.79( 212)    0   0  |    2   0  |   88.65   23 |   88.40   24 |   88.49   23 |   89.43   12  BIG TEN
  24  Louisville              =  88.37    7   3   81.46(  15)    3   2  |    3   2  |   88.32   24 |   88.55   23 |   88.26   24 |   89.17   16  ACC
  25  Tennessee               =  88.03    8   2   76.73(  48)    2   1  |    3   2  |   88.02   25 |   88.03   26 |   88.03   25 |   89.29   14  SEC
  26  Iowa                    =  87.87    6   3   74.25(  97)    0   1  |    1   1  |   87.89   26 |   88.04   25 |   87.48   26 |   84.91   33  BIG TEN
  27  Alabama                 =  87.68    6   3   77.51(  38)    0   2  |    1   3  |   87.67   27 |   87.86   27 |   87.40   27 |   87.27   24  SEC
  28  Auburn                  =  87.54    6   3   74.51(  89)    0   1  |    0   2  |   87.58   30 |   87.55   29 |   87.40   28 |   83.48   45  SEC
  29  Ole Miss                =  87.49    8   1   72.57( 156)    1   1  |    1   1  |   87.64   28 |   87.71   28 |   86.44   30 |   84.68   37  SEC
  30  USC                     =  87.17    9   1   74.36(  95)    0   1  |    0   1  |   87.62   29 |   86.73   32 |   86.06   32 |   84.39   39  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
  31  Oklahoma State          =  87.07    8   2   73.53( 120)    0   1  |    1   2  |   87.39   31 |   86.77   30 |   86.20   31 |   82.45   56  BIG 12
  32  West Virginia           =  86.63    7   2   75.38(  67)    0   2  |    2   2  |   86.76   32 |   86.75   31 |   85.86   36 |   84.38   40  BIG 12
  33  Saint Mary's            =  86.61    7   3   77.60(  37)    1   1  |    2   2  |   86.73   33 |   86.67   34 |   85.99   34 |   84.89   34  WCC
  34  LSU                     =  86.51   10   0   69.49( 259)    1   0  |    1   0  |   86.66   34 |   86.72   33 |   85.46   40 |   86.51   27  SEC
  35  Arkansas                =  86.39    6   3   73.34( 131)    0   3  |    1   3  |   86.32   38 |   86.40   36 |   86.70   29 |   86.87   26  SEC
  36  TCU                     =  86.34    7   2   75.00(  74)    1   1  |    2   1  |   86.45   35 |   86.38   37 |   85.82   37 |   84.82   35  BIG 12
  37  Baylor                  =  86.32    6   3   74.86(  77)    0   2  |    1   3  |   86.44   37 |   86.50   35 |   85.52   39 |   83.40   48  BIG 12
  38  Cincinnati              =  86.11    9   1   71.97( 176)    0   0  |    0   1  |   86.17   39 |   86.19   38 |   85.69   38 |   85.59   29  BIG 12
  39  Marquette               =  86.00    6   4   72.72( 151)    0   3  |    0   4  |   86.44   36 |   85.26   40 |   85.44   41 |   78.84   81  BIG EAST
  40  Ohio State              =  85.98    6   4   74.99(  75)    1   3  |    1   3  |   85.98   40 |   85.95   39 |   86.03   33 |   83.97   41  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
  41  Purdue                  =  85.28    4   6   76.06(  54)    0   2  |    0   3  |   85.24   42 |   85.05   42 |   85.87   35 |   82.16   59  BIG TEN
  42  Saint Louis             =  85.18    6   4   73.94( 105)    0   0  |    1   1  |   85.53   41 |   84.37   46 |   85.22   42 |   82.43   57  A10
  43  North Carolina          =  85.12    6   3   73.76( 113)    0   0  |    0   2  |   85.14   43 |   85.13   41 |   85.00   43 |   83.36   49  ACC
  44  San Diego State         =  85.02    7   2   74.16( 101)    0   2  |    0   2  |   85.09   44 |   85.04   43 |   84.70   44 |   83.47   46  PAC-12
  45  NC State                =  84.73    8   2   70.22( 227)    1   0  |    1   1  |   84.74   46 |   84.75   45 |   84.61   45 |   84.69   36  ACC
  46  Pittsburgh              =  84.67   10   0   73.93( 106)    0   0  |    1   0  |   84.82   45 |   84.79   44 |   83.84   47 |   84.60   38  ACC
  47  Florida State           =  84.10    8   2   67.25( 316)    0   2  |    0   2  |   84.16   48 |   84.17   47 |   83.67   49 |   81.58   61  ACC
  48  Seton Hall              =  83.70    9   1   70.02( 234)    0   0  |    1   1  |   83.70   50 |   83.60   49 |   83.90   46 |   85.43   30  BIG EAST
  49  Missouri                =  83.69    7   3   66.34( 334)    0   1  |    1   3  |   84.19   47 |   83.14   52 |   82.58   56 |   80.27   72  SEC
  50  Minnesota               =  83.62    7   2   74.55(  87)    0   1  |    2   1  |   83.80   49 |   83.76   48 |   82.58   57 |   82.21   58  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
  51  Georgia                 =  83.51    7   2   71.46( 187)    0   0  |    1   1  |   83.47   51 |   83.45   50 |   83.82   48 |   85.11   32  SEC
  52  Wichita State           =  83.34    8   1   73.78( 109)    0   0  |    0   1  |   83.41   52 |   83.28   51 |   83.14   51 |   83.41   47  AMERICAN
  53  New Mexico              =  83.05    6   2   69.65( 251)    1   0  |    1   0  |   83.14   53 |   83.11   53 |   82.55   58 |   82.85   55  MOUNTAIN WEST
  54  South Florida           =  82.84    6   3   69.36( 262)    0   0  |    1   0  |   82.84   55 |   82.77   54 |   82.95   53 |   80.54   68  AMERICAN
  55  Kentucky                =  82.83    6   3   73.78( 110)    1   2  |    1   2  |   82.77   56 |   82.68   55 |   83.40   50 |   85.26   31  SEC
  56  Creighton               =  82.83    7   3   80.74(  17)    2   2  |    4   2  |   83.11   54 |   82.26   62 |   82.69   55 |   83.24   50  BIG EAST
  57  VCU                     =  82.66    7   2   70.35( 222)    0   0  |    0   0  |   82.64   57 |   82.65   56 |   82.75   54 |   83.02   54  A10
  58  Wisconsin               =  82.63    6   3   71.67( 181)    0   0  |    0   2  |   82.59   58 |   82.53   57 |   83.00   52 |   83.55   44  BIG TEN
  59  Wake Forest             =  82.34    7   3   71.05( 201)    0   1  |    0   2  |   82.35   60 |   82.35   59 |   82.28   62 |   80.41   71  ACC
  60  SMU                     =  82.30    8   2   68.17( 297)    0   1  |    0   2  |   82.37   59 |   82.08   64 |   82.41   60 |   83.97   42  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
  61  Villanova               =  82.29    7   3   72.97( 141)    1   1  |    1   2  |   82.25   63 |   82.32   60 |   82.44   59 |   83.92   43  BIG EAST
  62  Virginia Tech           =  82.23    7   3   73.91( 107)    0   0  |    1   3  |   82.30   61 |   82.42   58 |   81.56   65 |   81.72   60  ACC
  63  Grand Canyon            =  82.15    8   1   69.61( 254)    0   0  |    1   1  |   82.25   64 |   82.11   63 |   81.81   63 |   83.19   52  MOUNTAIN WEST
  64  DePaul                  =  82.14    7   2   70.85( 208)    0   0  |    1   1  |   82.27   62 |   82.27   61 |   81.32   68 |   79.90   77  BIG EAST
  65  Santa Clara             =  82.04    8   3   73.32( 132)    0   0  |    0   0  |   81.98   65 |   82.00   66 |   82.33   61 |   83.11   53  WCC
  66  Nevada                  =  81.93    6   2   73.83( 108)    0   0  |    1   0  |   81.98   66 |   81.99   67 |   81.62   64 |   80.94   63  MOUNTAIN WEST
  67  Xavier                  =  81.83    7   3   72.32( 165)    1   1  |    1   3  |   81.97   67 |   82.06   65 |   80.79   73 |   79.73   78  BIG EAST
  68  George Washington       =  81.70    7   2   63.80( 363)    0   0  |    0   0  |   81.92   68 |   81.38   71 |   81.39   67 |   77.30   97  A10
  69  Wyoming                 =  81.61    7   2   70.64( 215)    0   0  |    0   1  |   81.78   69 |   81.47   68 |   81.13   70 |   78.52   84  MOUNTAIN WEST
  70  High Point              =  81.47   10   0   67.54( 313)    0   0  |    1   0  |   81.53   70 |   81.47   69 |   81.19   69 |   83.22   51  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
  71  Notre Dame              =  81.29    8   3   73.28( 134)    0   2  |    1   3  |   81.42   71 |   81.40   70 |   80.50   75 |   80.83   64  ACC
  72  California              =  81.23    6   3   75.24(  69)    0   2  |    1   3  |   81.27   72 |   81.21   72 |   81.06   71 |   80.98   62  ACC
  73  UCF                     =  81.02    7   3   70.59( 217)    0   1  |    0   1  |   80.93   74 |   80.95   75 |   81.50   66 |   80.77   66  BIG 12
  74  Boise State             =  81.00    6   3   73.53( 121)    0   1  |    0   1  |   80.97   73 |   81.15   73 |   80.87   72 |   80.26   73  PAC-12
  75  Murray State            =  80.81    9   1   67.33( 315)    0   0  |    0   1  |   80.93   75 |   80.97   74 |   80.01   81 |   79.15   80  MVC
  76  Butler                  =  80.79    6   4   70.31( 223)    0   1  |    0   3  |   80.84   77 |   80.88   76 |   80.44   76 |   77.90   91  BIG EAST
  77  Mississippi State       =  80.74    7   3   71.99( 174)    0   0  |    0   0  |   80.88   76 |   80.87   77 |   79.91   83 |   77.98   90  SEC
  78  Oregon                  =  80.57    4   5   78.81(  33)    0   3  |    0   4  |   80.70   78 |   80.66   78 |   79.83   84 |   76.93  101  BIG TEN
  79  Providence              =  80.30    6   4   74.79(  79)    0   3  |    0   3  |   80.35   79 |   80.36   79 |   79.99   82 |   80.04   76  BIG EAST
  80  Colorado                =  80.29    5   4   74.21(  99)    0   0  |    0   1  |   80.28   80 |   80.28   80 |   80.36   78 |   78.06   89  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
  81  Stanford                =  80.29    7   4   72.24( 167)    0   1  |    0   2  |   80.26   81 |   80.19   82 |   80.61   74 |   79.22   79  ACC
  82  Arizona State           =  80.16    7   2   68.72( 282)    0   0  |    0   1  |   80.14   82 |   80.25   81 |   80.06   79 |   80.55   67  BIG 12
  83  Syracuse                =  79.85    6   2   68.65( 285)    0   2  |    0   2  |   80.11   83 |   79.31   90 |   79.70   85 |   80.22   74  ACC
  84  Tulsa                   =  79.79    5   3   70.82( 210)    0   0  |    0   0  |   79.75   85 |   79.76   83 |   80.02   80 |   78.60   83  AMERICAN
  85  Memphis                 =  79.59    7   3   80.56(  20)    2   1  |    2   2  |   79.82   84 |   79.55   86 |   78.71   92 |   80.47   69  AMERICAN
  86  Davidson                =  79.54    8   2   69.92( 238)    0   0  |    0   0  |   79.61   87 |   79.43   88 |   79.43   87 |   77.46   94  A10
  87  Oklahoma                =  79.49    6   4   67.10( 321)    0   0  |    1   1  |   79.29   89 |   79.46   87 |   80.40   77 |   78.82   82  SEC
  88  Rutgers                 =  79.48    5   3   70.26( 225)    0   2  |    0   2  |   79.62   86 |   79.60   85 |   78.70   93 |   76.14  107  BIG TEN
  89  South Carolina          =  79.36    8   1   67.68( 308)    0   0  |    1   1  |   79.42   88 |   79.35   89 |   79.08   89 |   80.81   65  SEC
  90  Washington              =  79.15    5   4   73.73( 116)    0   1  |    0   2  |   79.10   91 |   79.06   92 |   79.51   86 |   80.09   75  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
  91  Georgetown              =  79.02    7   2   67.62( 311)    0   2  |    0   2  |   79.03   92 |   79.08   91 |   78.88   90 |   80.46   70  BIG EAST
  92  Oregon State            =  78.89   10   0   65.43( 347)    0   0  |    0   0  |   79.11   90 |   79.02   93 |   77.71   96 |   78.47   86  PAC-12
  93  Seattle U               =  78.85    7   3   68.47( 291)    0   0  |    0   0  |   78.48   95 |   79.71   84 |   78.87   91 |   75.14  118  WCC
  94  Clemson                 =  78.65    5   5   70.09( 231)    0   0  |    0   2  |   78.56   94 |   78.57   94 |   79.23   88 |   78.43   87  ACC
  95  Maryland                =  78.42    5   5   75.90(  56)    0   2  |    1   3  |   78.64   93 |   78.11   98 |   78.06   94 |   75.67  112  BIG TEN
  96  Texas State             =  78.25   10   1   67.64( 310)    0   1  |    0   1  |   78.43   96 |   78.36   95 |   77.30  100 |   75.69  111  PAC-12
  97  George Mason            =  78.18    7   2   64.41( 359)    0   0  |    0   0  |   78.21   98 |   78.19   97 |   78.01   95 |   76.62  103  A10
  98  Wright State            =  78.14    6   3   72.11( 170)    0   0  |    0   0  |   78.32   97 |   78.34   96 |   76.98  103 |   75.27  115  HORIZON
  99  Colorado State          =  77.30    6   4   73.77( 111)    0   1  |    0   1  |   77.17  101 |   77.52   99 |   77.42   99 |   77.49   93  PAC-12
 100  Akron                   =  77.28    4   3   68.80( 279)    0   0  |    0   0  |   77.23  100 |   77.20  101 |   77.64   97 |   76.08  108  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 101  UC Santa Barbara        =  77.18    6   1   67.22( 317)    0   0  |    0   0  |   77.33   99 |   77.28  100 |   76.36  107 |   75.14  117  BIG WEST
 102  Illinois State          =  77.14    3   5   75.54(  64)    0   0  |    0   2  |   77.14  102 |   77.18  102 |   77.05  102 |   74.71  124  MVC
 103  McNeese                 =  76.99    4   2   70.55( 218)    0   0  |    0   0  |   76.95  103 |   76.98  104 |   77.12  101 |   78.42   88  SOUTHLAND
 104  Dayton                  =  76.94    5   5   70.42( 220)    0   0  |    0   2  |   76.77  106 |   77.03  103 |   77.54   98 |   75.56  113  A10
 105  Boston College          =  76.81    8   2   67.75( 307)    0   0  |    0   1  |   76.88  104 |   76.89  105 |   76.37  106 |   77.15  100  ACC
 106  St. Bonaventure         =  76.70    8   1   67.90( 302)    0   0  |    0   0  |   76.78  105 |   76.73  107 |   76.29  108 |   77.36   95  A10
 107  Miami (OH)              =  76.69    6   1   68.29( 295)    0   0  |    0   0  |   76.73  108 |   76.68  108 |   76.55  105 |   78.47   85  MAC
 108  Penn State              =  76.68    7   2   64.49( 356)    0   0  |    0   1  |   76.76  107 |   76.74  106 |   76.23  109 |   75.93  109  BIG TEN
 109  UNLV                    =  76.57    6   4   75.88(  57)    0   1  |    0   3  |   76.57  109 |   76.56  109 |   76.61  104 |   77.57   92  MOUNTAIN WEST
 110  Sam Houston             =  76.30    2   5   83.33(   8)    0   1  |    0   2  |   76.44  110 |   76.20  110 |   75.93  111 |   74.32  127  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 111  Rhode Island            =  76.06    8   1   64.43( 357)    0   0  |    0   0  |   76.14  111 |   76.12  111 |   75.60  112 |   76.43  104  A10
 112  UC Irvine               =  75.97    4   3   72.14( 169)    0   0  |    0   0  |   75.96  112 |   76.02  112 |   75.95  110 |   74.80  123  BIG WEST
 113  Utah Valley             =  75.31    5   3   70.98( 203)    0   0  |    0   0  |   75.25  114 |   75.48  113 |   75.27  115 |   76.30  105  BIG WEST
 114  Stephen F. Austin       =  75.31    5   2   70.63( 216)    0   0  |    0   0  |   75.28  113 |   75.27  114 |   75.50  113 |   77.34   96  SOUTHLAND
 115  UNC Wilmington          =  75.23    8   1   68.98( 273)    0   0  |    0   0  |   75.22  115 |   75.26  115 |   75.19  117 |   77.25   98  CAA
 116  Northwestern            =  75.17    5   5   72.37( 163)    0   1  |    0   1  |   75.07  116 |   75.25  116 |   75.42  114 |   77.17   99  BIG TEN
 117  Kansas State            =  74.97    3   6   77.93(  36)    0   2  |    0   4  |   75.07  117 |   74.69  121 |   75.04  119 |   74.89  122  BIG 12
 118  Saint Joseph's          =  74.96    6   2   69.60( 255)    0   0  |    0   0  |   74.94  119 |   74.93  118 |   75.09  118 |   76.68  102  A10
 119  Western Kentucky        =  74.90    4   4   76.33(  51)    0   1  |    0   1  |   75.05  118 |   74.94  117 |   74.21  123 |   73.59  139  CUSA
 120  Montana State           =  74.68    3   5   77.50(  39)    0   2  |    0   2  |   74.71  120 |   74.91  119 |   74.13  125 |   72.83  148  BIG SKY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 121  Belmont                 =  74.65    4   4   71.29( 195)    0   0  |    0   0  |   74.56  122 |   74.57  122 |   75.19  116 |   76.18  106  MVC
 122  Charlotte               =  74.63    8   2   69.76( 248)    0   0  |    0   1  |   74.70  121 |   74.69  120 |   74.20  124 |   75.87  110  AMERICAN
 123  Pacific                 =  74.40    5   4   70.70( 213)    0   0  |    0   0  |   74.38  123 |   74.40  123 |   74.48  121 |   74.30  129  WCC
 124  Florida Atlantic        =  74.31    5   3   71.48( 185)    0   0  |    0   0  |   74.26  124 |   74.26  124 |   74.59  120 |   75.11  119  AMERICAN
 125  Washington State        =  74.14    3   7   76.78(  47)    0   1  |    0   1  |   74.17  125 |   74.13  125 |   74.01  126 |   71.50  162  PAC-12
 126  North Texas             =  73.92    6   3   70.42( 221)    0   0  |    0   0  |   73.91  126 |   73.95  126 |   73.93  127 |   75.09  121  AMERICAN
 127  Utah                    =  73.87    4   4   71.31( 193)    0   0  |    0   1  |   73.79  127 |   73.84  127 |   74.29  122 |   74.31  128  BIG 12
 128  Liberty                 =  73.68    4   4   73.36( 130)    0   0  |    0   0  |   73.66  128 |   73.62  128 |   73.87  128 |   73.83  134  CUSA
 129  Southern Illinois       =  73.37    3   5   69.84( 243)    0   0  |    0   0  |   73.32  132 |   73.30  130 |   73.68  129 |   70.83  180  MVC
 130  San Diego               =  73.32    7   2   70.10( 230)    0   0  |    0   0  |   73.40  130 |   73.32  129 |   72.97  137 |   74.12  132  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 131  St. Thomas              =  73.31    4   7   69.83( 246)    0   0  |    0   1  |   73.40  129 |   73.07  135 |   73.37  133 |   69.71  205  SUMMIT
 132  Richmond                =  73.27    6   4   71.24( 196)    0   0  |    0   0  |   73.39  131 |   73.20  131 |   72.84  138 |   73.58  140  A10
 133  UIC                     =  73.21    5   3   66.18( 339)    0   0  |    0   1  |   73.18  133 |   73.15  134 |   73.45  131 |   74.52  125  MVC
 134  Furman                  =  73.10    7   2   68.61( 287)    0   0  |    0   0  |   73.17  134 |   73.17  132 |   72.70  139 |   73.69  137  SOCON
 135  Kennesaw State          =  73.07    5   3   66.88( 325)    0   0  |    0   1  |   73.12  135 |   72.81  138 |   73.37  134 |   72.79  149  CUSA
 136  Portland State          =  73.03    5   4   75.03(  73)    0   0  |    0   1  |   72.94  136 |   73.16  133 |   73.14  135 |   74.06  133  BIG SKY
 137  Hawai'i                 =  72.95    4   3   70.80( 211)    0   0  |    0   0  |   72.83  138 |   72.90  137 |   73.54  130 |   74.26  130  MOUNTAIN WEST
 138  UAB                     =  72.84    5   4   69.45( 261)    0   0  |    0   0  |   72.76  140 |   72.73  142 |   73.38  132 |   73.58  141  AMERICAN
 139  Arkansas State          =  72.81    8   2   66.20( 337)    0   0  |    0   1  |   72.70  142 |   72.93  136 |   73.05  136 |   75.36  114  SUN BELT
 140  App State               =  72.71    5   4   75.85(  59)    0   0  |    0   1  |   72.78  139 |   72.78  139 |   72.28  149 |   73.64  138  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 141  Tennessee Tech          =  72.69    7   2   70.83( 209)    0   1  |    0   1  |   72.89  137 |   72.66  143 |   71.89  157 |   70.59  185  SOCON
 142  Marshall                =  72.65    5   5   69.23( 267)    0   0  |    0   2  |   72.74  141 |   72.74  141 |   72.11  153 |   70.34  189  SUN BELT
 143  Towson                  =  72.65    5   4   69.33( 263)    0   0  |    0   0  |   72.59  144 |   72.76  140 |   72.66  141 |   72.13  157  CAA
 144  Duquesne                =  72.54    5   3   67.09( 322)    0   0  |    0   0  |   72.54  145 |   72.51  144 |   72.59  143 |   73.32  143  A10
 145  Columbia                =  72.44    6   3   66.68( 331)    0   1  |    0   1  |   72.62  143 |   72.05  152 |   72.39  145 |   72.00  159  IVY
 146  Cal State Fullerton     =  72.40    4   3   72.44( 160)    0   1  |    0   2  |   72.47  146 |   72.40  146 |   72.11  154 |   72.41  155  BIG WEST
 147  William & Mary          =  72.38    4   4   74.43(  92)    0   1  |    0   2  |   72.34  147 |   72.51  145 |   72.31  147 |   73.35  142  CAA
 148  Fordham                 =  72.32    8   2   66.14( 340)    0   1  |    0   1  |   72.32  149 |   72.39  147 |   72.15  152 |   75.22  116  A10
 149  Yale                    =  72.28    5   5   73.20( 137)    0   0  |    0   1  |   72.21  150 |   72.22  150 |   72.70  140 |   75.11  120  IVY
 150  Central Arkansas        =  72.24    3   4   82.13(  13)    0   1  |    0   4  |   72.34  148 |   72.23  149 |   71.87  159 |   72.92  147  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 151  Siena                   =  72.19    7   3   70.16( 228)    0   1  |    0   2  |   72.12  152 |   72.28  148 |   72.36  146 |   73.71  136  METRO
 152  Fresno State            =  72.10    6   3   67.81( 304)    0   0  |    0   0  |   72.01  155 |   72.04  153 |   72.62  142 |   74.47  126  PAC-12
 153  UT Martin               =  72.06    4   4   73.30( 133)    0   0  |    0   0  |   72.16  151 |   72.06  151 |   71.61  163 |   70.32  191  OVC
 154  Valparaiso              =  71.99    4   4   72.26( 166)    0   0  |    1   0  |   72.03  154 |   72.02  154 |   71.81  160 |   72.57  152  MVC
 155  Pennsylvania            =  71.98    6   4   69.63( 253)    0   1  |    0   1  |   71.94  157 |   71.95  155 |   72.22  151 |   73.04  146  IVY
 156  Texas A&M-Corpus Christ =  71.95    3   5   75.77(  61)    0   0  |    0   1  |   71.90  158 |   71.89  157 |   72.24  150 |   70.92  177  SOUTHLAND
 157  James Madison           =  71.95    5   4   70.29( 224)    0   0  |    0   0  |   72.09  153 |   71.92  156 |   71.40  167 |   70.89  178  SUN BELT
 158  UT Rio Grande Valley    =  71.84    4   3   71.36( 191)    0   0  |    0   0  |   71.77  159 |   71.77  160 |   72.29  148 |   73.79  135  SOUTHLAND
 159  San Francisco           =  71.81    6   4   67.80( 305)    0   0  |    0   0  |   71.76  160 |   71.82  158 |   71.97  156 |   73.27  144  WCC
 160  Lamar                   =  71.77    4   3   64.86( 352)    0   0  |    0   0  |   72.00  156 |   71.44  166 |   71.42  166 |   68.48  229  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 161  Loyola Marymount        =  71.68    5   5   67.87( 303)    0   0  |    0   0  |   71.66  161 |   71.63  162 |   71.88  158 |   70.87  179  WCC
 162  Northern Iowa           =  71.67    3   6   74.40(  93)    0   2  |    0   2  |   71.47  164 |   71.64  161 |   72.56  144 |   74.19  131  MVC
 163  Rice                    =  71.52    6   3   72.95( 142)    0   0  |    0   0  |   71.54  163 |   71.49  165 |   71.44  165 |   73.13  145  AMERICAN
 164  Toledo                  =  71.49    4   5   73.52( 122)    0   1  |    0   1  |   71.45  165 |   71.58  164 |   71.47  164 |   72.71  150  MAC
 165  Old Dominion            =  71.48    7   2   67.96( 301)    0   1  |    0   1  |   71.58  162 |   71.59  163 |   70.80  180 |   72.43  154  SUN BELT
 166  Kent State              =  71.46    4   3   71.97( 175)    0   0  |    0   0  |   71.20  172 |   71.78  159 |   72.01  155 |   72.68  151  MAC
 167  Cornell                 =  71.33    4   4   69.59( 257)    0   0  |    0   0  |   71.29  167 |   71.16  172 |   71.79  161 |   70.95  176  IVY
 168  Georgia Tech            =  71.29    6   4   64.97( 350)    0   0  |    0   0  |   71.26  168 |   71.31  167 |   71.33  168 |   71.86  160  ACC
 169  Tennessee State         =  71.28    2   4   80.33(  21)    0   1  |    0   2  |   71.23  170 |   71.20  171 |   71.63  162 |   70.15  196  OVC
 170  South Dakota State      =  71.25    4   4   69.83( 245)    0   0  |    0   0  |   71.29  166 |   71.27  168 |   71.01  173 |   70.53  187  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 171  UT Arlington            =  71.23    4   3   71.08( 200)    0   0  |    0   0  |   71.23  171 |   71.26  169 |   71.22  169 |   72.49  153  UAC
 172  Charleston              =  71.19    4   4   71.36( 192)    0   0  |    0   0  |   71.24  169 |   71.22  170 |   70.95  175 |   71.46  163  CAA
 173  Cal State Northridge    =  70.87    3   4   72.06( 172)    0   0  |    0   0  |   70.85  176 |   70.81  175 |   71.09  171 |   70.42  188  BIG WEST
 174  San José State          =  70.86    5   4   68.95( 274)    0   0  |    0   0  |   70.93  175 |   70.70  177 |   70.85  178 |   70.55  186  MOUNTAIN WEST
 175  Loyola Chicago          =  70.86    4   4   70.90( 207)    0   0  |    0   0  |   71.06  173 |   70.78  176 |   70.17  186 |   68.75  221  A10
 176  Colgate                 =  70.85    4   4   74.21(  98)    0   1  |    0   1  |   71.01  174 |   70.36  183 |   71.04  172 |   70.11  197  PATRIOT
 177  Bowling Green           =  70.82    5   4   67.11( 320)    0   1  |    0   1  |   70.70  177 |   71.02  174 |   70.99  174 |   71.43  164  MAC
 178  Hofstra                 =  70.72    2   7   74.85(  78)    0   0  |    0   2  |   70.46  180 |   71.08  173 |   71.12  170 |   71.03  171  CAA
 179  Drake                   =  70.63    4   5   69.80( 247)    0   1  |    0   1  |   70.56  178 |   70.64  178 |   70.91  176 |   69.95  200  MVC
 180  Princeton               =  70.47    6   4   72.09( 171)    0   0  |    0   0  |   70.50  179 |   70.53  180 |   70.26  184 |   71.01  173  IVY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 181  Temple                  =  70.44    3   6   71.21( 197)    0   0  |    0   0  |   70.30  183 |   70.53  179 |   70.89  177 |   70.20  194  AMERICAN
 182  Middle Tennessee        =  70.44    5   4   70.93( 206)    0   1  |    0   1  |   70.38  182 |   70.36  184 |   70.83  179 |   72.31  156  CUSA
 183  Ohio                    =  70.40    5   3   69.60( 256)    0   0  |    0   1  |   70.44  181 |   70.44  181 |   70.14  187 |   70.80  181  MAC
 184  Louisiana Tech          =  70.34    5   4   69.84( 244)    0   0  |    0   1  |   70.29  184 |   70.37  182 |   70.51  183 |   70.97  175  SUN BELT
 185  Campbell                =  70.26    4   5   72.48( 158)    0   0  |    0   1  |   70.20  186 |   70.24  185 |   70.53  182 |   70.67  183  CAA
 186  Idaho                   =  70.24    1   6   74.39(  94)    0   0  |    0   0  |   70.15  187 |   70.20  187 |   70.72  181 |   68.85  220  BIG SKY
 187  East Tennessee State    =  70.21    4   4   69.55( 258)    0   0  |    0   1  |   70.22  185 |   70.23  186 |   70.12  188 |   71.15  168  SOCON
 188  UTEP                    =  70.03    6   3   66.72( 329)    0   0  |    0   0  |   70.07  188 |   70.13  188 |   69.68  194 |   69.72  203  MOUNTAIN WEST
 189  Howard                  =  70.01    5   4   69.02( 271)    0   0  |    0   0  |   69.99  189 |   70.02  189 |   70.11  190 |   71.13  169  MEAC
 190  Samford                 =  69.98    4   3   73.13( 139)    0   0  |    0   0  |   69.97  190 |   69.96  190 |   70.11  189 |   71.36  165  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 191  Massachusetts           =  69.81    4   4   68.72( 283)    0   0  |    0   0  |   69.87  192 |   69.83  192 |   69.48  198 |   69.57  209  MAC
 192  Mercer                  =  69.80    4   5   74.63(  85)    0   0  |    0   1  |   69.77  193 |   69.78  193 |   69.92  191 |   70.99  174  SOCON
 193  Western Michigan        =  69.77    5   2   68.34( 294)    0   0  |    0   0  |   69.91  191 |   69.89  191 |   68.96  208 |   69.60  208  MAC
 194  Merrimack               =  69.70    4   6   69.86( 242)    0   1  |    0   1  |   69.61  194 |   69.64  194 |   70.25  185 |   68.65  223  METRO
 195  Florida International   =  69.57    5   3   67.13( 319)    0   0  |    0   0  |   69.56  195 |   69.58  195 |   69.61  196 |   71.09  170  CUSA
 196  Stony Brook             =  69.51    5   2   66.19( 338)    0   0  |    0   0  |   69.50  196 |   69.49  196 |   69.58  197 |   70.33  190  CAA
 197  Delaware                =  69.19    4   4   72.88( 145)    0   1  |    0   1  |   69.23  199 |   69.16  199 |   69.03  204 |   68.58  227  CUSA
 198  Elon                    =  69.19    4   5   73.51( 123)    0   0  |    0   1  |   69.28  198 |   69.20  198 |   68.76  212 |   68.89  219  CAA
 199  Northern Illinois       =  69.17    7   3   72.62( 153)    0   0  |    0   1  |   69.36  197 |   69.11  202 |   68.46  221 |   69.61  207  HORIZON
 200  New Mexico State        =  69.15    1   7   75.24(  68)    0   1  |    0   2  |   69.07  202 |   69.05  205 |   69.66  195 |   67.00  252  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 201  Radford                 =  69.13    3   6   73.63( 117)    0   1  |    0   1  |   69.16  200 |   69.16  200 |   68.97  207 |   67.10  251  BIG SOUTH
 202  Portland                =  69.11    3   5   73.75( 114)    0   0  |    0   0  |   69.06  203 |   69.11  201 |   69.31  200 |   70.30  192  WCC
 203  Florida Gulf Coast      =  69.04    2   7   74.77(  82)    0   0  |    0   0  |   69.09  201 |   69.09  204 |   68.72  214 |   65.99  270  ATLANTIC SUN
 204  North Dakota State      =  68.97    2   9   74.49(  90)    0   0  |    0   1  |   68.81  207 |   68.85  209 |   69.89  192 |   68.43  230  SUMMIT
 205  Denver                  =  68.97    1   7   75.54(  65)    0   1  |    0   1  |   69.01  204 |   68.94  206 |   68.87  209 |   65.33  280  WCC
 206  UC San Diego            =  68.88    3   5   71.76( 178)    0   1  |    0   1  |   68.77  209 |   68.87  208 |   69.36  199 |   71.32  166  BIG WEST
 207  Austin Peay             =  68.81    0   6   77.30(  41)    0   0  |    0   0  |   68.84  206 |   68.77  211 |   68.78  211 |   67.49  245  UAC
 208  Queens University       =  68.79    5   5   75.99(  55)    0   2  |    0   4  |   68.60  215 |   69.09  203 |   69.05  203 |   72.00  158  ATLANTIC SUN
 209  Pepperdine              =  68.79    4   4   68.60( 288)    0   0  |    0   0  |   68.88  205 |   68.80  210 |   68.37  224 |   67.25  247  WCC
 210  Monmouth                =  68.79    1   8   79.77(  28)    0   1  |    0   3  |   68.80  208 |   68.74  212 |   68.80  210 |   68.08  234  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 211  Buffalo                 =  68.76    2   5   74.70(  84)    0   0  |    0   1  |   68.72  211 |   68.73  213 |   69.02  206 |   68.63  224  MAC
 212  UC Davis                =  68.75    5   4   65.64( 344)    0   0  |    0   0  |   68.66  213 |   68.69  214 |   69.25  202 |   69.45  210  MOUNTAIN WEST
 213  Troy                    =  68.69    4   6   71.49( 184)    0   0  |    0   2  |   68.64  214 |   68.63  216 |   69.03  205 |   70.20  195  SUN BELT
 214  Western Carolina        =  68.67    2   5   76.26(  53)    0   0  |    0   1  |   68.68  212 |   68.68  215 |   68.59  218 |   67.68  241  SOCON
 215  Bradley                 =  68.67    2   6   70.93( 205)    0   0  |    0   0  |   68.57  216 |   68.56  218 |   69.28  201 |   69.62  206  MVC
 216  Eastern Michigan        =  68.64    5   3   68.88( 278)    0   0  |    0   0  |   68.74  210 |   68.43  221 |   68.60  216 |   70.00  198  MAC
 217  South Alabama           =  68.64    6   5   69.03( 270)    0   0  |    0   0  |   68.50  219 |   68.90  207 |   68.73  213 |   70.67  182  SUN BELT
 218  Montana                 =  68.63    2   5   79.80(  27)    0   1  |    0   1  |   68.35  221 |   69.25  197 |   68.65  215 |   70.59  184  BIG SKY
 219  Cal Poly                =  68.57    2   5   79.13(  32)    0   1  |    0   1  |   68.57  217 |   68.57  217 |   68.55  220 |   69.22  212  BIG WEST
 220  American University     =  68.48    5   5   72.87( 146)    0   0  |    0   1  |   68.54  218 |   68.52  219 |   68.20  228 |   69.17  213  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 221  Boston University       =  68.39    6   3   68.99( 272)    0   0  |    0   0  |   68.45  220 |   68.43  220 |   68.07  230 |   69.99  199  PATRIOT
 222  Youngstown State        =  68.38    5   4   72.60( 154)    0   0  |    0   2  |   68.33  222 |   68.40  222 |   68.56  219 |   71.76  161  HORIZON
 223  Long Beach State        =  68.30    4   5   74.90(  76)    0   1  |    0   1  |   68.26  223 |   68.32  223 |   68.44  222 |   70.23  193  BIG WEST
 224  Idaho State             =  68.07    2   6   77.34(  40)    0   1  |    0   1  |   68.00  225 |   68.05  227 |   68.44  223 |   67.14  249  BIG SKY
 225  Green Bay               =  68.07    3   6   73.38( 129)    0   0  |    0   2  |   68.08  224 |   68.12  225 |   67.97  231 |   67.87  237  HORIZON
 226  Tarleton State          =  68.00    3   4   73.77( 112)    0   0  |    0   2  |   67.90  228 |   68.06  226 |   68.27  227 |   69.44  211  UAC
 227  Harvard                 =  68.00    1   8   72.15( 168)    0   1  |    0   1  |   67.95  227 |   67.90  231 |   68.35  225 |   66.10  264  IVY
 228  Utah Tech               =  67.99    2   6   79.21(  31)    0   1  |    0   1  |   67.87  229 |   67.92  230 |   68.59  217 |   69.05  216  BIG SKY
 229  California Baptist      =  67.96    4   5   67.65( 309)    0   0  |    0   0  |   67.41  237 |   68.26  224 |   69.73  193 |   71.03  172  BIG WEST
 230  La Salle                =  67.90    5   4   67.79( 306)    0   1  |    0   1  |   67.82  231 |   67.84  233 |   68.35  226 |   69.72  204  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 231  UMass Lowell            =  67.86    5   5   72.40( 161)    0   0  |    0   1  |   67.96  226 |   67.96  229 |   67.25  239 |   66.81  258  AM. EAST
 232  Eastern Washington      =  67.76    1   8   79.97(  24)    0   0  |    0   0  |   67.66  236 |   67.99  228 |   67.77  233 |   69.08  215  BIG SKY
 233  Northeastern            =  67.74    4   6   72.92( 144)    0   1  |    0   1  |   67.73  233 |   67.74  234 |   67.75  234 |   67.19  248  CAA
 234  Chattanooga             =  67.71    4   4   68.94( 275)    0   1  |    0   1  |   67.85  230 |   67.86  232 |   66.84  250 |   66.00  268  SOCON
 235  Tulane                  =  67.69    4   6   66.79( 326)    0   0  |    0   0  |   67.68  234 |   67.64  237 |   67.83  232 |   66.20  263  AMERICAN
 236  Drexel                  =  67.69    4   5   70.04( 233)    0   1  |    0   1  |   67.68  235 |   67.69  235 |   67.74  235 |   69.10  214  CAA
 237  Bethune-Cookman         =  67.64    0   8   82.24(  11)    0   1  |    0   2  |   67.74  232 |   67.67  236 |   67.18  241 |   63.63  301  SWAC
 238  Oral Roberts            =  67.41    3   4   77.14(  43)    0   0  |    0   1  |   67.39  238 |   67.50  238 |   67.34  238 |   67.84  238  SUMMIT
 239  Jacksonville State      =  67.41    4   6   69.92( 237)    0   1  |    0   1  |   67.37  239 |   67.44  239 |   67.52  237 |   68.54  228  CUSA
 240  East Carolina           =  67.27    4   5   66.26( 335)    0   0  |    0   0  |   67.28  240 |   67.26  240 |   67.21  240 |   66.21  262  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 241  Houston Christian       =  67.18    5   3   64.85( 353)    0   0  |    0   0  |   67.23  241 |   67.18  241 |   66.96  243 |   66.74  259  SOUTHLAND
 242  Indiana State           =  67.16    3   5   66.56( 333)    0   0  |    0   0  |   67.10  242 |   67.09  242 |   67.59  236 |   66.89  257  MVC
 243  Northern Colorado       =  67.01    3   5   71.73( 180)    0   1  |    0   1  |   66.78  249 |   66.94  244 |   68.15  229 |   71.17  167  BIG SKY
 244  Northern Arizona        =  67.00    2   6   78.24(  35)    0   1  |    0   1  |   67.09  243 |   66.97  243 |   66.67  256 |   65.13  282  BIG SKY
 245  Lipscomb                =  66.89    3   7   75.85(  58)    0   0  |    0   4  |   66.88  245 |   66.87  246 |   66.94  245 |   68.16  233  ATLANTIC SUN
 246  Georgia State           =  66.84    3   6   68.16( 298)    0   0  |    0   0  |   66.90  244 |   66.93  245 |   66.41  263 |   63.18  310  SUN BELT
 247  Evansville              =  66.80    4   4   69.90( 239)    0   0  |    0   1  |   66.85  246 |   66.72  249 |   66.71  254 |   66.92  254  MVC
 248  UC Riverside            =  66.79    2   5   72.38( 162)    0   0  |    0   0  |   66.80  248 |   66.85  247 |   66.62  257 |   66.27  261  BIG WEST
 249  Charleston Southern     =  66.78    4   6   69.25( 266)    0   0  |    0   0  |   66.76  250 |   66.75  248 |   66.88  249 |   66.89  256  BIG SOUTH
 250  North Carolina A&T      =  66.76    4   2   62.17( 364)    0   0  |    0   0  |   66.83  247 |   66.50  256 |   66.91  246 |   66.09  266  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 251  North Dakota            =  66.67    5   4   70.26( 226)    0   0  |    0   1  |   66.56  252 |   66.70  252 |   67.08  242 |   68.93  217  SUMMIT
 252  Central Michigan        =  66.59    3   5   74.75(  83)    0   0  |    0   1  |   66.63  251 |   66.71  250 |   66.20  265 |   67.62  243  MAC
 253  Longwood                =  66.52    5   4   69.15( 269)    0   0  |    0   0  |   66.50  253 |   66.51  255 |   66.61  258 |   68.61  226  BIG SOUTH
 254  Bellarmine              =  66.48    5   6   74.48(  91)    0   2  |    0   2  |   66.46  254 |   66.48  257 |   66.56  259 |   68.71  222  ATLANTIC SUN
 255  Southern Miss           =  66.45    4   6   70.14( 229)    0   1  |    0   1  |   66.44  255 |   66.43  258 |   66.50  261 |   67.79  239  SUN BELT
 256  Wofford                 =  66.44    3   6   73.25( 135)    0   1  |    0   2  |   66.34  257 |   66.42  259 |   66.91  247 |   67.53  244  SOCON
 257  Milwaukee               =  66.43    1   8   81.51(  14)    0   1  |    0   3  |   66.44  256 |   66.63  253 |   66.00  267 |   65.42  278  HORIZON
 258  Oakland                 =  66.39    1  10   83.36(   7)    0   2  |    0   4  |   66.19  259 |   66.56  254 |   66.95  244 |   68.29  231  HORIZON
 259  Georgia Southern        =  66.33    3   7   69.27( 264)    0   0  |    0   0  |   66.27  258 |   66.35  261 |   66.56  260 |   65.98  271  SUN BELT
 260  Fairfield               =  66.14    6   3   64.05( 362)    0   0  |    0   0  |   65.87  263 |   66.35  260 |   66.89  248 |   68.63  225  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 261  UNC Asheville           =  66.13    3   6   71.40( 189)    0   0  |    0   1  |   66.03  261 |   66.02  265 |   66.76  252 |   66.90  255  BIG SOUTH
 262  Abilene Christian       =  66.13    3   4   71.21( 198)    0   0  |    0   0  |   66.09  260 |   66.08  264 |   66.36  264 |   67.89  236  UAC
 263  Northern Kentucky       =  65.97    4   5   70.02( 235)    0   1  |    0   2  |   65.47  270 |   66.70  251 |   66.76  253 |   69.88  201  HORIZON
 264  Omaha                   =  65.93    3   5   72.83( 147)    0   2  |    0   2  |   65.71  265 |   66.14  263 |   66.49  262 |   67.11  250  SUMMIT
 265  Winthrop                =  65.84    1   8   67.99( 300)    0   1  |    0   1  |   65.71  266 |   65.70  269 |   66.67  255 |   64.94  284  BIG SOUTH
 266  Robert Morris           =  65.83    1   8   75.04(  72)    0   0  |    0   1  |   65.68  267 |   65.68  270 |   66.77  251 |   67.35  246  HORIZON
 267  Vermont                 =  65.82    2   9   70.99( 202)    0   1  |    0   1  |   65.83  264 |   65.88  267 |   65.70  271 |   63.78  298  AM. EAST
 268  Cal State Bakersfield   =  65.77    4   4   68.70( 284)    0   0  |    0   0  |   65.88  262 |   65.86  268 |   65.15  282 |   64.32  292  BIG WEST
 269  Purdue Fort Wayne       =  65.77    4   4   65.29( 348)    0   0  |    0   0  |   65.67  268 |   65.93  266 |   65.89  268 |   66.97  253  HORIZON
 270  Missouri State          =  65.76    2   4   68.90( 277)    0   0  |    0   0  |   65.57  269 |   66.17  262 |   65.84  269 |   68.17  232  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 271  Dartmouth               =  65.47    2   5   68.08( 299)    0   0  |    0   0  |   65.43  271 |   65.47  271 |   65.65  272 |   64.15  295  IVY
 272  Northwestern State      =  65.43    2   5   75.61(  63)    0   0  |    0   1  |   65.39  273 |   65.37  273 |   65.74  270 |   65.65  275  SOUTHLAND
 273  Sacramento State        =  65.42    0   6   76.80(  46)    0   0  |    0   0  |   65.42  272 |   65.43  272 |   65.45  275 |   63.77  299  BIG WEST
 274  Marist                  =  65.23    3   6   65.54( 345)    0   0  |    0   0  |   65.18  274 |   65.12  274 |   65.63  273 |   65.72  274  METRO
 275  Long Island University  =  65.15    1   9   74.52(  88)    0   0  |    0   1  |   65.10  275 |   65.09  275 |   65.45  274 |   65.10  283  NEC
 276  Presbyterian            =  65.13    2   6   74.77(  81)    0   0  |    0   1  |   65.09  276 |   65.06  277 |   65.42  276 |   65.53  277  BIG SOUTH
 277  Quinnipiac              =  65.09    2   7   68.19( 296)    0   1  |    0   1  |   65.01  277 |   65.09  276 |   65.40  277 |   64.52  290  METRO
 278  Weber State             =  65.02    2   7   74.16( 102)    0   1  |    0   1  |   64.80  280 |   64.99  278 |   66.00  266 |   67.65  242  BIG SKY
 279  Ball State              =  64.94    2   5   73.56( 119)    0   0  |    0   1  |   64.91  278 |   64.88  281 |   65.20  280 |   64.89  286  MAC
 280  Iona                    =  64.90    5   6   65.44( 346)    0   1  |    0   1  |   64.85  279 |   64.92  280 |   65.03  285 |   66.06  267  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 281  South Dakota            =  64.88    3   7   68.45( 292)    0   1  |    0   1  |   64.78  281 |   64.95  279 |   65.20  279 |   64.19  294  SUMMIT
 282  Grambling               =  64.76    3   5   73.58( 118)    0   1  |    0   1  |   64.77  282 |   64.75  282 |   64.71  289 |   65.76  273  SWAC
 283  SIU Edwardsville        =  64.72    2   6   71.75( 179)    0   1  |    0   2  |   64.73  283 |   64.53  284 |   65.04  284 |   64.73  289  OVC
 284  Southeast Missouri Stat =  64.57    1   7   75.42(  66)    0   0  |    0   1  |   64.57  284 |   64.47  286 |   64.77  288 |   64.73  288  OVC
 285  IU Indianapolis         =  64.54    5   4   67.04( 323)    0   0  |    0   0  |   64.55  285 |   64.59  283 |   64.38  292 |   65.89  272  HORIZON
 286  Lindenwood              =  64.47    1   7   73.50( 124)    0   1  |    0   2  |   64.51  287 |   64.04  290 |   65.13  283 |   63.61  303  OVC
 287  SE Louisiana            =  64.44    5   5   75.79(  60)    0   1  |    0   3  |   64.31  288 |   64.51  285 |   64.90  286 |   69.77  202  SOUTHLAND
 288  LSU New Orleans         =  64.38    1   7   73.74( 115)    0   2  |    0   3  |   64.26  289 |   64.26  288 |   65.15  281 |   65.58  276  SOUTHLAND
 289  Lehigh                  =  64.26    4   5   66.68( 330)    0   0  |    0   1  |   64.53  286 |   63.60  296 |   64.35  293 |   64.84  287  PATRIOT
 290  Nicholls                =  64.23    1   8   72.59( 155)    0   0  |    0   1  |   64.20  290 |   64.20  289 |   64.44  291 |   64.20  293  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 291  Incarnate Word          =  64.19    0   9   77.03(  44)    0   0  |    0   1  |   64.04  293 |   63.99  292 |   65.20  278 |   63.10  313  SOUTHLAND
 292  Coastal Carolina        =  64.12    3   6   70.68( 214)    0   2  |    0   2  |   63.93  294 |   64.27  287 |   64.65  290 |   66.00  269  SUN BELT
 293  East Texas A&M          =  64.07    3   6   77.22(  42)    0   0  |    0   0  |   64.19  291 |   63.99  291 |   63.73  297 |   67.69  240  SOUTHLAND
 294  UMBC                    =  63.96    4   6   73.38( 128)    0   0  |    0   2  |   63.82  296 |   63.81  294 |   64.86  287 |   68.89  218  AM. EAST
 295  Lafayette               =  63.92    3   7   68.50( 290)    0   0  |    0   0  |   63.92  295 |   63.91  293 |   63.90  295 |   61.80  328  PATRIOT
 296  Eastern Kentucky        =  63.88    1   6   74.17( 100)    0   0  |    0   1  |   64.06  292 |   63.55  297 |   63.75  296 |   63.62  302  UAC
 297  UNC Greensboro          =  63.65    2   6   69.45( 260)    0   0  |    0   0  |   63.67  297 |   63.66  295 |   63.54  300 |   62.23  321  SOCON
 298  Louisiana               =  63.42    1   6   73.15( 138)    0   0  |    0   1  |   63.40  298 |   63.34  298 |   63.66  299 |   62.31  318  SUN BELT
 299  Little Rock             =  63.25    2   6   71.40( 188)    0   0  |    0   0  |   63.25  299 |   63.28  300 |   63.18  302 |   63.04  315  UAC
 300  New Hampshire           =  63.21    5   5   67.16( 318)    0   0  |    0   1  |   63.25  300 |   63.28  301 |   62.89  309 |   63.28  307  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 301  Southern Utah           =  63.15    0   8   75.21(  70)    0   1  |    0   1  |   63.08  302 |   63.11  302 |   63.52  301 |   62.19  323  BIG SKY
 302  Saint Peter's           =  63.09    2   7   68.93( 276)    0   0  |    0   1  |   62.94  305 |   62.88  307 |   64.14  294 |   63.76  300  METRO
 303  Prairie View A&M        =  63.07    0   6   86.62(   4)    0   1  |    0   3  |   63.09  301 |   63.08  303 |   62.94  308 |   62.28  319  SWAC
 304  Brown                   =  63.00    3   8   65.78( 343)    0   0  |    0   0  |   62.96  304 |   62.98  304 |   63.17  304 |   61.75  329  IVY
 305  Jacksonville            =  62.91    1   7   76.60(  49)    0   2  |    0   2  |   62.89  306 |   62.89  306 |   63.05  307 |   62.18  324  ATLANTIC SUN
 306  Hampton                 =  62.88    0   8   72.54( 157)    0   0  |    0   0  |   62.84  307 |   62.85  308 |   63.10  306 |   61.71  330  CAA
 307  Kansas City             =  62.85    4   5   68.74( 280)    0   0  |    0   0  |   62.99  303 |   62.93  305 |   62.09  318 |   61.33  337  SUMMIT
 308  Central Connecticut     =  62.80    4   4   68.54( 289)    0   0  |    0   0  |   62.48  311 |   63.33  299 |   63.18  303 |   66.10  265  NEC
 309  Alabama A&M             =  62.75    3   4   68.74( 281)    0   0  |    0   0  |   62.74  309 |   62.81  309 |   62.71  310 |   63.51  304  SWAC
 310  Sacred Heart            =  62.74    3   5   66.88( 324)    0   0  |    0   0  |   62.66  310 |   62.72  311 |   63.10  305 |   63.93  296  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 311  Navy                    =  62.56    4   6   66.02( 341)    0   0  |    0   0  |   62.19  315 |   62.80  310 |   63.67  298 |   67.98  235  PATRIOT
 312  Wagner                  =  62.43    0   7   87.00(   2)    0   2  |    0   3  |   62.45  312 |   62.30  315 |   62.58  312 |   63.32  306  NEC
 313  UTSA                    =  62.33    4   5   65.98( 342)    0   0  |    0   0  |   62.82  308 |   61.29  325 |   62.22  317 |   62.77  317  AMERICAN
 314  North Alabama           =  62.33    2   4   79.95(  25)    0   1  |    0   1  |   62.42  313 |   62.40  313 |   61.79  323 |   63.12  311  UAC
 315  Fairleigh Dickinson     =  62.23    5   4   71.48( 186)    0   1  |    0   1  |   61.95  318 |   62.64  312 |   62.62  311 |   66.40  260  NEC
 316  Stetson                 =  62.20    0   7   86.74(   3)    0   2  |    0   3  |   62.20  314 |   62.17  316 |   62.25  316 |   62.23  322  ATLANTIC SUN
 317  Mercyhurst              =  62.08    4   6   71.18( 199)    0   0  |    0   2  |   62.05  316 |   62.00  318 |   62.36  315 |   65.24  281  NEC
 318  Bryant                  =  61.98    3   6   69.63( 252)    0   0  |    0   0  |   62.04  317 |   62.08  317 |   61.56  326 |   61.36  336  AM. EAST
 319  Air Force               =  61.85    5   4   66.21( 336)    0   0  |    0   0  |   61.89  319 |   61.80  319 |   61.80  322 |   63.91  297  MOUNTAIN WEST
 320  Morehead State          =  61.77    2   7   70.93( 204)    0   1  |    0   1  |   61.66  320 |   61.66  321 |   62.46  313 |   63.11  312  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 321  Cleveland State         =  61.64    3   5   71.59( 183)    0   0  |    0   1  |   61.28  324 |   62.31  314 |   61.90  319 |   64.42  291  HORIZON
 322  Le Moyne                =  61.54    2   8   71.39( 190)    0   1  |    0   2  |   61.53  321 |   61.39  323 |   61.88  320 |   61.55  332  NEC
 323  The Citadel             =  61.51    3   5   70.51( 219)    0   0  |    0   0  |   61.50  322 |   61.48  322 |   61.56  325 |   61.91  326  SOCON
 324  Chicago State           =  61.42    4   8   75.77(  62)    0   1  |    0   2  |   61.48  323 |   61.05  328 |   61.85  321 |   64.90  285  NEC
 325  West Florida            =  61.21    1   7   71.96( 177)    0   0  |    0   1  |   61.25  325 |   61.29  324 |   60.89  332 |   59.14  349  ATLANTIC SUN
 326  Southern                =  61.19    0   8   87.96(   1)    0   3  |    0   5  |   61.08  327 |   61.25  326 |   61.52  327 |   63.41  305  SWAC
 327  North Florida           =  61.11    3   5   71.29( 194)    0   2  |    0   2  |   61.13  326 |   61.11  327 |   61.06  330 |   63.07  314  ATLANTIC SUN
 328  Detroit Mercy           =  61.05    1   8   73.98( 104)    0   1  |    0   2  |   60.44  335 |   61.71  320 |   62.41  314 |   65.36  279  HORIZON
 329  New Haven               =  61.02    3   5   69.26( 265)    0   0  |    0   0  |   61.06  329 |   60.92  330 |   61.07  329 |   62.79  316  NEC
 330  Binghamton              =  61.02    5   4   66.64( 332)    0   0  |    0   0  |   61.08  328 |   61.04  329 |   60.76  335 |   62.25  320  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 331  South Carolina Upstate  =  60.77    3   7   64.98( 349)    0   0  |    0   0  |   60.62  332 |   60.64  333 |   61.64  324 |   61.54  333  BIG SOUTH
 332  Alabama State           =  60.76    1   5   80.72(  18)    0   1  |    0   1  |   60.80  330 |   60.75  331 |   60.64  336 |   63.20  309  SWAC
 333  West Georgia            =  60.63    1   6   70.04( 232)    0   0  |    0   0  |   60.50  333 |   60.66  332 |   61.17  328 |   61.31  338  UAC
 334  VMI                     =  60.53    4   5   64.81( 354)    0   0  |    0   0  |   60.64  331 |   60.52  334 |   60.03  340 |   58.79  350  SOCON
 335  Bucknell                =  60.45    2   9   73.47( 125)    0   1  |    0   1  |   60.40  336 |   60.32  338 |   60.90  331 |   61.81  327  PATRIOT
 336  Maine                   =  60.43    4   7   67.59( 312)    0   0  |    0   0  |   60.45  334 |   60.44  336 |   60.31  338 |   61.65  331  AM. EAST
 337  Stonehill               =  60.42    2   6   74.55(  86)    0   1  |    0   1  |   60.34  337 |   60.38  337 |   60.88  333 |   62.04  325  NEC
 338  Manhattan               =  60.21    3   7   66.74( 327)    0   1  |    0   1  |   60.21  339 |   59.86  341 |   60.83  334 |   60.80  339  METRO
 339  Army                    =  60.14    4   6   64.42( 358)    0   1  |    0   1  |   60.22  338 |   59.87  340 |   60.28  339 |   61.45  334  PATRIOT
 340  Mount St. Mary's        =  59.95    3   6   64.91( 351)    0   0  |    0   0  |   59.57  341 |   60.47  335 |   60.61  337 |   63.21  308  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 341  Southern Indiana        =  59.91    1   8   69.90( 240)    0   1  |    0   1  |   59.91  340 |   59.91  339 |   59.94  341 |   58.32  352  OVC
 342  UAlbany                 =  59.07    3   7   64.14( 361)    0   0  |    0   0  |   59.05  343 |   58.97  344 |   59.35  343 |   60.14  343  AM. EAST
 343  North Carolina Central  =  59.04    0   8   73.42( 127)    0   0  |    0   0  |   59.09  342 |   59.09  343 |   58.70  348 |   55.48  359  MEAC
 344  Norfolk State           =  59.03    1   9   74.79(  80)    0   0  |    0   1  |   58.80  344 |   59.28  342 |   59.56  342 |   60.50  341  MEAC
 345  Niagara                 =  58.78    4   6   64.73( 355)    0   1  |    0   2  |   58.68  345 |   58.76  345 |   59.24  344 |   60.64  340  METRO
 346  Texas Southern          =  58.59    0   8   80.29(  22)    0   0  |    0   2  |   58.55  346 |   58.57  346 |   58.82  347 |   59.36  348  SWAC
 347  Eastern Illinois        =  58.46    0   9   82.84(   9)    0   3  |    0   4  |   58.39  348 |   58.35  349 |   58.95  345 |   59.55  346  OVC
 348  Jackson State           =  58.34    2   6   82.17(  12)    0   1  |    0   3  |   58.43  347 |   58.37  348 |   57.93  352 |   61.38  335  SWAC
 349  Loyola Maryland         =  58.34    1   6   72.72( 152)    0   1  |    0   1  |   58.18  351 |   58.38  347 |   58.95  346 |   60.30  342  PATRIOT
 350  South Carolina State    =  58.28    3   6   68.36( 293)    0   0  |    0   0  |   58.35  349 |   58.20  350 |   58.08  350 |   59.43  347  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 351  UL Monroe               =  58.21    0  10   78.41(  34)    0   1  |    0   3  |   58.35  350 |   58.04  351 |   57.94  351 |   55.44  360  SUN BELT
 352  NJIT                    =  57.40    2  10   72.02( 173)    0   0  |    0   1  |   57.23  354 |   57.33  352 |   58.28  349 |   59.67  345  AM. EAST
 353  Western Illinois        =  57.31    1   9   69.22( 268)    0   1  |    0   2  |   57.36  352 |   57.26  354 |   57.18  354 |   53.77  363  OVC
 354  Delaware State          =  57.28    1   7   66.72( 328)    0   0  |    0   0  |   57.33  353 |   57.30  353 |   57.04  355 |   54.71  361  MEAC
 355  Coppin State            =  57.08    0   9   79.85(  26)    0   0  |    0   0  |   57.16  355 |   57.17  355 |   56.56  356 |   53.08  364  MEAC
 356  Maryland Eastern Shore  =  56.78    0  10   76.39(  50)    0   0  |    0   0  |   56.75  356 |   57.06  356 |   56.43  357 |   56.89  357  MEAC
 357  Holy Cross              =  56.72    1   9   67.34( 314)    0   0  |    0   0  |   56.58  357 |   56.61  357 |   57.53  353 |   57.70  354  PATRIOT
 358  Mississippi Valley Stat =  56.31    0   8   85.47(   6)    0   1  |    0   2  |   56.36  358 |   56.45  358 |   55.81  361 |   50.65  365  SWAC
 359  Gardner-Webb            =  56.12    1   7   72.77( 148)    0   2  |    0   2  |   56.12  359 |   56.16  359 |   56.05  359 |   54.57  362  BIG SOUTH
 360  Morgan State            =  55.86    2   6   62.12( 365)    0   0  |    0   0  |   55.72  360 |   56.13  360 |   55.96  360 |   57.22  356  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.97]                                               [  3.95]       [  3.97]       [  4.03]       [  3.13]
 361  Rider                   =  55.39    2   9   69.96( 236)    0   2  |    0   3  |   55.27  361 |   55.29  361 |   56.07  358 |   57.68  355  METRO
 362  Canisius                =  54.98    3   7   64.14( 360)    0   0  |    0   0  |   54.81  362 |   55.01  362 |   55.70  362 |   58.57  351  METRO
 363  Florida A&M             =  53.24    0   9   71.63( 182)    0   0  |    0   1  |   53.06  363 |   53.00  363 |   54.45  363 |   57.71  353  SWAC
 364  Alcorn State            =  51.03    0  10   80.63(  19)    0   1  |    0   3  |   50.72  364 |   51.52  364 |   51.46  364 |   56.11  358  SWAC
 365  Arkansas-Pine Bluff     =  47.87    0  10   86.17(   5)    0   2  |    0   7  |   47.21  365 |   48.87  365 |   48.81  365 |   59.92  344  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         86.23     16   Vanderbilt
   2  BIG 12                      86.08     16   Houston
   3  BIG TEN                     85.23     18   Illinois
   4  BIG EAST                    83.95     11   St. John's
   5  ACC                         83.38     18   Duke
   6  PAC-12                      81.08      9   Utah State
   7  A10                         76.34     14   Saint Louis
   8  MOUNTAIN WEST               74.98     10   New Mexico
   9  WCC                         74.56     10   Saint Mary's
  10  AMERICAN                    73.89     13   Wichita State
  11  MVC                         72.37     11   Murray State
  12  CUSA                        70.95     10   Sam Houston
  13  MAC                         70.55     12   Akron
  14  BIG WEST                    70.29     12   UC Santa Barbara
  15  CAA                         69.61     13   UNC Wilmington
  16  IVY                         69.37      8   Columbia
  17  SOUTHLAND                   68.48     12   McNeese
  18  BIG SKY                     68.42     11   Montana State
  19  SUN BELT                    68.19     14   Arkansas State
  20  SOCON                       67.66     11   Furman
  21  SUMMIT                      67.66      8   St. Thomas
  22  HORIZON                     66.78     12   Wright State
  23  BIG SOUTH                   66.43      9   High Point
  24  UAC                         66.28      9   Central Arkansas
  25  ATLANTIC SUN                64.83      8   Florida Gulf Coast
  26  OVC                         63.84      9   UT Martin
  27  PATRIOT                     63.41     10   Colgate
  28  METRO                       62.95     13   Siena
  29  AM. EAST                    62.31      9   UMass Lowell
  30  NEC                         62.12      9   Long Island University
  31  MEAC                        59.17      8   Howard
  32  SWAC                        58.80     12   Bethune-Cookman
```
