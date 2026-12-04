# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-03. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 03 Thursday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 4.15 = 9.2 points. The chance of winning is about
NORMDIST(margin / 11.4): favoured by 9.2, the home team wins 79% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
   1  Illinois                = 101.11    7   1   69.95( 237)    1   1  |    1   1  |  101.50    1 |  100.77    1 |  100.04    1 |   93.24    5  BIG TEN
   2  Houston                 =  96.72    9   0   73.14( 138)    2   0  |    2   0  |   96.79    2 |   96.84    2 |   96.16    2 |   95.22    1  BIG 12
   3  Duke                    =  95.55    6   2   79.85(  28)    2   2  |    2   2  |   95.67    3 |   95.26    3 |   95.56    3 |   94.50    3  ACC
   4  Vanderbilt              =  94.15    9   0   70.64( 211)    0   0  |    1   0  |   94.25    4 |   94.23    4 |   93.56    5 |   92.07    6  SEC
   5  Arizona                 =  94.06    8   1   78.91(  34)    1   1  |    3   1  |   94.01    5 |   94.02    5 |   94.32    4 |   95.21    2  BIG 12
   6  St. John's              =  92.56    8   1   72.90( 143)    1   1  |    1   1  |   92.66    6 |   92.45    7 |   92.35    6 |   90.25   11  BIG EAST
   7  UConn                   =  92.41    5   2   77.71(  44)    1   2  |    2   2  |   92.45    7 |   92.48    6 |   92.11    7 |   90.51   10  BIG EAST
   8  Miami                   =  91.72    8   2   71.87( 174)    1   1  |    3   2  |   91.92    8 |   91.27   10 |   91.72    8 |   87.28   23  ACC
   9  Florida                 =  91.70    7   2   81.83(  17)    1   2  |    3   2  |   91.75    9 |   91.70    8 |   91.45    9 |   93.30    4  SEC
  10  Kansas                  =  91.52    8   1   75.91(  71)    0   1  |    1   1  |   91.65   10 |   91.67    9 |   90.72   12 |   89.86   13  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
  11  Michigan State          =  91.13    7   1   76.00(  69)    1   1  |    3   1  |   91.16   12 |   91.25   11 |   90.77   11 |   91.86    7  BIG TEN
  12  Gonzaga                 =  91.05    5   2   78.76(  37)    0   0  |    2   1  |   91.18   11 |   90.84   13 |   90.85   10 |   88.56   18  PAC-12
  13  Utah State              =  90.84    7   1   70.31( 226)    0   0  |    1   0  |   91.05   13 |   90.72   14 |   90.16   14 |   86.76   25  PAC-12
  14  UCLA                    =  90.42    8   1   70.56( 213)    1   1  |    1   1  |   90.67   14 |   90.41   15 |   89.38   17 |   87.63   22  BIG TEN
  15  Michigan                =  90.21    5   4   77.87(  43)    0   2  |    1   2  |   89.87   16 |   90.91   12 |   90.37   13 |   90.57    9  BIG TEN
  16  Texas Tech              =  90.05    7   1   72.73( 149)    1   1  |    2   1  |   90.14   15 |   90.10   16 |   89.55   16 |   89.43   14  BIG 12
  17  Texas                   =  89.63    9   0   68.35( 287)    2   0  |    3   0  |   89.75   17 |   89.72   17 |   88.93   20 |   89.36   15  SEC
  18  Iowa State              =  89.36    5   3   70.77( 207)    0   2  |    1   2  |   89.27   20 |   89.29   20 |   89.88   15 |   88.67   16  BIG 12
  19  Iowa                    =  89.35    6   2   72.22( 165)    0   0  |    1   0  |   89.37   18 |   89.33   19 |   89.28   18 |   86.00   28  BIG TEN
  20  Louisville              =  89.26    7   2   79.89(  27)    3   1  |    3   1  |   89.18   22 |   89.45   18 |   89.24   19 |   89.99   12  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
  21  Virginia                =  89.26    9   1   72.12( 171)    0   0  |    2   0  |   89.36   19 |   89.28   21 |   88.77   21 |   88.62   17  ACC
  22  Nebraska                =  89.14    7   1   70.44( 222)    0   0  |    0   1  |   89.23   21 |   89.22   22 |   88.63   22 |   88.33   20  BIG TEN
  23  BYU                     =  88.45    7   1   74.26( 101)    0   0  |    1   1  |   88.50   23 |   88.57   23 |   88.05   24 |   88.42   19  BIG 12
  24  Tennessee               =  88.12    8   1   75.02(  83)    2   1  |    3   1  |   88.11   24 |   88.11   24 |   88.16   23 |   90.65    8  SEC
  25  Saint Mary's            =  87.64    7   2   76.03(  68)    1   1  |    2   1  |   87.71   25 |   87.67   26 |   87.24   26 |   85.77   31  WCC
  26  Alabama                 =  87.50    6   3   77.24(  52)    0   2  |    0   3  |   87.50   26 |   87.70   25 |   87.16   27 |   87.21   24  SEC
  27  Texas A&M               =  87.27    8   1   72.10( 172)    0   0  |    3   0  |   87.42   27 |   87.39   27 |   86.38   32 |   85.90   30  SEC
  28  Ole Miss                =  87.06    7   1   73.40( 125)    1   1  |    1   1  |   87.18   28 |   87.26   28 |   86.14   33 |   84.37   38  SEC
  29  Arkansas                =  87.03    5   3   75.04(  82)    0   2  |    1   3  |   86.95   31 |   87.02   29 |   87.37   25 |   86.70   26  SEC
  30  Indiana                 =  86.97   10   0   68.40( 286)    0   0  |    1   0  |   87.02   30 |   86.97   30 |   86.76   31 |   88.15   21  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
  31  Auburn                  =  86.93    5   3   76.52(  62)    0   1  |    0   2  |   86.95   32 |   86.92   31 |   86.85   29 |   83.53   43  SEC
  32  USC                     =  86.69    8   1   72.53( 153)    0   1  |    0   1  |   87.18   29 |   86.06   37 |   85.81   35 |   83.53   44  BIG TEN
  33  Ohio State              =  86.62    6   3   74.72(  92)    1   3  |    1   3  |   86.58   34 |   86.58   33 |   86.85   30 |   85.91   29  BIG TEN
  34  Purdue                  =  86.61    4   5   74.30(  99)    0   2  |    0   2  |   86.53   35 |   86.49   34 |   87.16   28 |   83.15   49  BIG TEN
  35  West Virginia           =  86.60    6   2   74.38(  98)    0   2  |    2   2  |   86.69   33 |   86.69   32 |   86.01   34 |   83.61   42  BIG 12
  36  Baylor                  =  86.16    5   3   74.78(  88)    0   2  |    1   3  |   86.26   36 |   86.31   35 |   85.44   37 |   82.86   53  BIG 12
  37  TCU                     =  86.03    6   2   72.49( 157)    1   0  |    2   1  |   86.12   38 |   86.05   38 |   85.60   36 |   83.89   41  BIG 12
  38  LSU                     =  85.97    9   0   69.44( 257)    1   0  |    1   0  |   86.13   37 |   86.13   36 |   84.94   41 |   86.14   27  SEC
  39  Cincinnati              =  85.59    8   1   70.99( 202)    0   0  |    0   1  |   85.65   41 |   85.65   39 |   85.27   40 |   85.08   32  BIG 12
  40  Oklahoma State          =  85.37    7   2   71.48( 185)    0   0  |    0   2  |   85.73   39 |   84.95   41 |   84.63   43 |   81.40   61  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
  41  North Carolina          =  85.36    5   3   73.17( 135)    0   0  |    0   2  |   85.37   43 |   85.35   40 |   85.33   39 |   82.98   50  ACC
  42  Saint Louis             =  85.34    5   4   75.90(  72)    0   1  |    1   1  |   85.69   40 |   84.49   43 |   85.37   38 |   82.43   56  A10
  43  Missouri                =  84.94    7   2   62.99( 361)    0   0  |    1   2  |   85.40   42 |   84.33   45 |   84.14   45 |   80.56   72  SEC
  44  Pittsburgh              =  84.54    9   0   75.35(  79)    0   0  |    1   0  |   84.66   44 |   84.61   42 |   83.89   46 |   84.38   37  ACC
  45  NC State                =  84.41    7   2   68.40( 285)    0   0  |    0   0  |   84.43   46 |   84.44   44 |   84.25   44 |   83.23   47  ACC
  46  Wisconsin               =  84.21    6   2   69.34( 261)    0   0  |    0   0  |   84.18   47 |   83.92   47 |   84.86   42 |   84.68   36  BIG TEN
  47  Marquette               =  84.07    5   4   70.93( 203)    0   2  |    0   4  |   84.48   45 |   83.52   50 |   83.34   50 |   77.66   92  BIG EAST
  48  San Diego State         =  83.98    6   2   74.12( 107)    0   2  |    0   2  |   84.06   48 |   84.01   46 |   83.62   48 |   82.93   51  PAC-12
  49  Florida State           =  83.73    7   2   66.07( 344)    0   2  |    0   2  |   83.80   49 |   83.79   48 |   83.28   51 |   81.08   64  ACC
  50  Minnesota               =  83.58    7   2   74.40(  97)    0   1  |    2   1  |   83.74   50 |   83.69   49 |   82.70   57 |   82.08   59  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
  51  Georgia                 =  83.46    7   2   71.33( 192)    0   0  |    1   1  |   83.42   51 |   83.42   52 |   83.69   47 |   85.07   33  SEC
  52  New Mexico              =  83.35    5   2   70.07( 233)    1   0  |    1   0  |   83.40   52 |   83.51   51 |   82.87   55 |   82.69   54  MOUNTAIN WEST
  53  Seton Hall              =  83.00    7   1   72.16( 169)    0   0  |    2   1  |   83.02   54 |   82.91   53 |   83.10   52 |   84.87   35  BIG EAST
  54  Creighton               =  82.96    7   2   80.19(  24)    3   1  |    4   1  |   83.22   53 |   82.35   58 |   83.00   53 |   83.92   40  BIG EAST
  55  South Florida           =  82.82    6   3   69.20( 268)    0   0  |    1   0  |   82.82   55 |   82.75   55 |   82.95   54 |   80.63   71  AMERICAN
  56  Kentucky                =  82.79    5   3   74.29( 100)    1   1  |    1   2  |   82.71   57 |   82.66   56 |   83.40   49 |   84.94   34  SEC
  57  DePaul                  =  82.72    7   1   69.61( 248)    0   0  |    1   1  |   82.82   56 |   82.84   54 |   82.05   61 |   80.81   69  BIG EAST
  58  VCU                     =  82.57    6   2   73.14( 137)    0   0  |    0   0  |   82.55   58 |   82.56   57 |   82.71   56 |   83.25   46  A10
  59  Wichita State           =  82.39    7   1   73.04( 141)    0   0  |    0   1  |   82.49   59 |   82.26   60 |   82.25   60 |   82.59   55  AMERICAN
  60  Santa Clara             =  82.25    8   2   72.21( 167)    0   0  |    0   0  |   82.20   61 |   82.23   61 |   82.53   58 |   83.93   39  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
  61  Wyoming                 =  82.24    6   2   71.11( 197)    0   0  |    0   1  |   82.38   60 |   82.07   64 |   81.94   62 |   78.18   87  MOUNTAIN WEST
  62  Villanova               =  82.13    6   3   72.14( 170)    1   1  |    1   2  |   82.09   62 |   82.17   62 |   82.27   59 |   83.38   45  BIG EAST
  63  Virginia Tech           =  82.04    7   2   71.85( 175)    1   0  |    1   2  |   82.08   63 |   82.31   59 |   81.36   68 |   82.29   57  ACC
  64  Nevada                  =  81.97    6   2   73.78( 111)    1   0  |    1   0  |   82.01   65 |   82.02   65 |   81.71   64 |   81.06   66  MOUNTAIN WEST
  65  Xavier                  =  81.93    7   2   69.30( 262)    0   2  |    1   2  |   82.06   64 |   82.15   63 |   80.99   70 |   80.16   76  BIG EAST
  66  Grand Canyon            =  81.86    7   1   67.65( 305)    0   0  |    1   1  |   81.96   66 |   81.80   66 |   81.52   67 |   82.21   58  MOUNTAIN WEST
  67  SMU                     =  81.63    7   2   65.82( 347)    0   1  |    0   2  |   81.69   67 |   81.42   69 |   81.71   63 |   82.89   52  ACC
  68  Boise State             =  81.63    6   2   71.61( 182)    0   1  |    0   1  |   81.57   69 |   81.78   67 |   81.57   66 |   80.89   67  PAC-12
  69  California              =  81.58    6   2   72.50( 154)    0   1  |    1   2  |   81.60   68 |   81.52   68 |   81.60   65 |   81.27   63  ACC
  70  Wake Forest             =  81.20    6   3   71.13( 196)    0   1  |    0   2  |   81.23   71 |   81.21   71 |   81.06   69 |   80.10   77  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
  71  Notre Dame              =  81.17    8   2   71.39( 188)    0   2  |    1   2  |   81.28   70 |   81.27   70 |   80.52   74 |   81.60   60  ACC
  72  High Point              =  81.08    9   0   69.36( 259)    0   0  |    1   0  |   81.15   73 |   81.07   72 |   80.78   71 |   83.22   48  BIG SOUTH
  73  George Washington       =  80.93    6   2   64.14( 359)    0   0  |    0   0  |   81.19   72 |   80.54   74 |   80.58   73 |   77.20   96  A10
  74  Oregon                  =  80.62    4   4   77.68(  45)    0   3  |    0   3  |   80.71   74 |   80.71   73 |   80.03   78 |   77.43   95  BIG TEN
  75  Providence              =  80.47    6   3   73.32( 129)    0   3  |    0   3  |   80.51   76 |   80.53   76 |   80.21   76 |   81.08   65  BIG EAST
  76  Murray State            =  80.43    8   1   66.31( 337)    0   0  |    1   1  |   80.54   75 |   80.53   75 |   79.76   80 |   78.46   83  MVC
  77  Butler                  =  80.41    6   3   67.96( 297)    0   1  |    0   2  |   80.46   77 |   80.50   77 |   80.08   77 |   78.39   84  BIG EAST
  78  UCF                     =  80.22    6   3   71.38( 189)    0   1  |    0   1  |   80.14   78 |   80.17   78 |   80.64   72 |   80.63   70  BIG 12
  79  Stanford                =  79.97    6   4   72.32( 162)    0   0  |    0   2  |   79.93   80 |   79.91   80 |   80.22   75 |   78.81   81  ACC
  80  Arizona State           =  79.89    6   2   67.32( 318)    0   0  |    0   1  |   79.89   81 |   79.99   79 |   79.73   82 |   79.62   80  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
  81  Syracuse                =  79.76    6   2   68.55( 282)    0   1  |    0   2  |   80.00   79 |   79.26   88 |   79.66   83 |   80.26   74  ACC
  82  Mississippi State       =  79.75    6   3   73.15( 136)    0   0  |    0   0  |   79.89   82 |   79.87   81 |   78.91   87 |   77.77   91  SEC
  83  Colorado                =  79.69    4   4   74.16( 105)    0   0  |    0   1  |   79.68   83 |   79.66   82 |   79.74   81 |   77.51   94  BIG 12
  84  Washington              =  79.61    5   3   72.38( 161)    0   1  |    0   2  |   79.57   85 |   79.51   84 |   79.96   79 |   81.28   62  BIG TEN
  85  South Carolina          =  79.48    7   1   67.42( 314)    0   0  |    1   1  |   79.52   87 |   79.45   85 |   79.33   85 |   80.18   75  SEC
  86  Rutgers                 =  79.47    5   3   70.37( 224)    0   1  |    0   2  |   79.57   86 |   79.58   83 |   78.81   90 |   76.21  106  BIG TEN
  87  Memphis                 =  79.42    7   2   78.82(  36)    2   1  |    2   1  |   79.63   84 |   79.29   86 |   78.76   91 |   80.82   68  AMERICAN
  88  Wright State            =  79.11    6   2   72.64( 151)    0   0  |    0   0  |   79.27   88 |   79.27   87 |   78.15   95 |   76.48  104  HORIZON
  89  Georgetown              =  78.94    7   2   67.46( 313)    0   2  |    0   2  |   78.94   89 |   78.99   90 |   78.82   89 |   80.37   73  BIG EAST
  90  Tulsa                   =  78.75    4   3   70.83( 205)    0   0  |    0   0  |   78.73   92 |   78.70   92 |   78.89   88 |   78.28   85  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
  91  Davidson                =  78.72    7   2   69.67( 245)    0   0  |    0   0  |   78.82   91 |   78.59   95 |   78.57   92 |   76.91   99  A10
  92  Oregon State            =  78.66    9   0   65.54( 349)    0   0  |    0   0  |   78.86   90 |   78.78   91 |   77.63   99 |   78.06   88  PAC-12
  93  Oklahoma                =  78.66    5   3   66.32( 336)    0   0  |    1   1  |   78.47   95 |   78.64   93 |   79.50   84 |   79.92   79  SEC
  94  Clemson                 =  78.62    4   5   71.81( 177)    0   0  |    0   2  |   78.52   94 |   78.60   94 |   79.04   86 |   78.64   82  ACC
  95  Illinois State          =  78.55    3   4   77.44(  49)    0   1  |    0   2  |   78.55   93 |   78.55   96 |   78.54   93 |   76.18  107  MVC
  96  Seattle U               =  78.23    6   3   67.53( 311)    0   0  |    0   0  |   77.85   97 |   79.08   89 |   78.27   94 |   74.38  128  WCC
  97  George Mason            =  78.21    7   2   64.48( 356)    0   0  |    0   0  |   78.23   96 |   78.22   97 |   78.08   96 |   76.67  103  A10
  98  Colorado State          =  77.79    6   3   72.46( 159)    0   1  |    0   1  |   77.65  100 |   78.04   98 |   77.94   97 |   78.26   86  PAC-12
  99  Texas State             =  77.69   10   0   65.47( 351)    0   0  |    0   0  |   77.84   98 |   77.71   99 |   76.98  105 |   75.30  117  PAC-12
 100  Maryland                =  77.43    4   5   73.43( 122)    0   2  |    0   3  |   77.67   99 |   77.08  103 |   77.06  104 |   73.74  137  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 101  McNeese                 =  77.36    2   2   74.72(  91)    0   0  |    0   0  |   77.32  101 |   77.42  100 |   77.43  101 |   78.02   89  SOUTHLAND
 102  Miami (OH)              =  77.22    6   0   67.57( 309)    0   0  |    0   0  |   77.26  102 |   77.22  101 |   77.10  103 |   79.96   78  MAC
 103  Akron                   =  77.21    4   3   68.64( 277)    0   0  |    0   0  |   77.18  103 |   77.11  102 |   77.53  100 |   75.97  109  MAC
 104  UNLV                    =  77.08    6   3   73.87( 109)    0   1  |    0   2  |   77.04  105 |   77.07  105 |   77.29  102 |   77.86   90  MOUNTAIN WEST
 105  Dayton                  =  77.05    5   4   68.26( 288)    0   0  |    0   1  |   76.88  108 |   77.08  104 |   77.75   98 |   75.90  111  A10
 106  Sam Houston             =  76.96    2   4   85.73(   6)    0   1  |    0   2  |   77.08  104 |   76.83  107 |   76.70  107 |   75.21  118  CUSA
 107  UC Santa Barbara        =  76.82    5   1   67.68( 304)    0   0  |    0   0  |   76.95  106 |   76.90  106 |   76.08  112 |   74.73  122  BIG WEST
 108  St. Bonaventure         =  76.80    7   1   67.68( 303)    0   0  |    0   0  |   76.88  107 |   76.79  109 |   76.45  108 |   76.75  101  A10
 109  Penn State              =  76.73    7   2   64.63( 355)    0   0  |    0   1  |   76.80  109 |   76.78  110 |   76.36  109 |   75.96  110  BIG TEN
 110  Boston College          =  76.64    7   2   68.74( 275)    0   0  |    0   1  |   76.70  110 |   76.70  111 |   76.24  110 |   76.80  100  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 111  Northwestern            =  76.58    5   4   70.62( 212)    0   0  |    0   1  |   76.41  111 |   76.81  108 |   76.90  106 |   77.66   93  BIG TEN
 112  Montana State           =  76.09    3   4   79.11(  31)    0   2  |    0   2  |   76.13  112 |   76.15  112 |   75.82  113 |   74.19  133  BIG SKY
 113  Stephen F. Austin       =  75.90    4   2   72.49( 156)    0   0  |    0   0  |   75.86  115 |   75.87  114 |   76.14  111 |   77.09   98  SOUTHLAND
 114  Western Kentucky        =  75.86    4   3   77.17(  53)    0   1  |    0   1  |   75.97  113 |   75.86  115 |   75.36  116 |   74.59  126  CUSA
 115  Rhode Island            =  75.85    7   1   63.10( 360)    0   0  |    0   0  |   75.93  114 |   75.89  113 |   75.40  115 |   75.42  115  A10
 116  UC Irvine               =  75.36    3   3   73.55( 118)    0   0  |    0   0  |   75.35  116 |   75.41  116 |   75.30  117 |   74.36  129  BIG WEST
 117  Washington State        =  75.24    3   6   78.15(  42)    0   1  |    0   1  |   75.26  117 |   75.20  117 |   75.22  118 |   72.95  147  PAC-12
 118  Kansas State            =  75.08    3   5   76.09(  66)    0   2  |    0   3  |   75.22  118 |   74.72  123 |   75.13  119 |   75.16  119  BIG 12
 119  Belmont                 =  75.04    3   4   72.47( 158)    0   0  |    0   0  |   74.96  120 |   75.00  119 |   75.48  114 |   75.86  112  MVC
 120  UNC Wilmington          =  75.02    7   1   69.10( 271)    0   0  |    0   0  |   75.01  119 |   75.05  118 |   75.03  121 |   76.71  102  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 121  Saint Joseph's          =  74.91    6   1   67.82( 301)    0   0  |    0   0  |   74.90  121 |   74.88  120 |   75.03  120 |   77.15   97  A10
 122  Charlotte               =  74.82    7   2   71.02( 200)    0   0  |    0   0  |   74.87  122 |   74.87  121 |   74.53  125 |   75.69  114  AMERICAN
 123  Pacific                 =  74.70    5   3   69.29( 263)    0   0  |    0   0  |   74.68  123 |   74.72  122 |   74.73  123 |   74.70  123  WCC
 124  St. Thomas              =  74.59    4   6   70.69( 209)    0   0  |    0   1  |   74.65  124 |   74.36  125 |   74.75  122 |   70.91  174  SUMMIT
 125  Utah Valley             =  74.45    4   3   72.27( 164)    0   0  |    0   0  |   74.43  125 |   74.59  124 |   74.29  126 |   76.07  108  BIG WEST
 126  Florida Atlantic        =  74.27    5   2   70.12( 232)    0   0  |    0   0  |   74.23  126 |   74.23  126 |   74.56  124 |   75.70  113  AMERICAN
 127  Liberty                 =  73.77    4   4   73.55( 117)    0   0  |    0   0  |   73.75  127 |   73.71  127 |   73.95  128 |   73.91  134  CUSA
 128  Yale                    =  73.65    5   4   73.55( 119)    0   0  |    0   1  |   73.56  131 |   73.58  130 |   74.13  127 |   76.24  105  IVY
 129  North Texas             =  73.64    4   3   73.17( 134)    0   0  |    0   0  |   73.62  129 |   73.69  128 |   73.65  130 |   74.61  125  AMERICAN
 130  Duquesne                =  73.62    5   2   68.24( 289)    0   0  |    0   0  |   73.61  130 |   73.59  129 |   73.77  129 |   75.35  116  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 131  Richmond                =  73.58    6   3   70.77( 208)    0   0  |    0   0  |   73.70  128 |   73.51  131 |   73.21  137 |   74.42  127  A10
 132  Cal State Fullerton     =  73.43    4   2   74.84(  86)    0   1  |    0   2  |   73.47  132 |   73.43  132 |   73.26  136 |   73.63  139  BIG WEST
 133  Southern Illinois       =  73.32    3   5   69.77( 242)    0   0  |    0   0  |   73.28  135 |   73.26  137 |   73.64  131 |   70.83  178  MVC
 134  UIC                     =  73.30    5   3   66.21( 340)    0   1  |    0   1  |   73.28  134 |   73.24  138 |   73.48  133 |   74.66  124  MVC
 135  Furman                  =  73.25    6   2   69.09( 272)    0   0  |    0   0  |   73.30  133 |   73.31  134 |   72.88  142 |   73.35  142  SOCON
 136  Portland State          =  73.21    4   4   76.63(  60)    0   1  |    0   1  |   73.13  136 |   73.32  133 |   73.30  135 |   73.76  136  BIG SKY
 137  Utah                    =  73.19    3   4   70.48( 220)    0   0  |    0   1  |   73.12  137 |   73.17  139 |   73.51  132 |   73.35  143  BIG 12
 138  Fordham                 =  73.14    7   2   67.29( 319)    0   1  |    0   1  |   73.10  138 |   73.26  136 |   73.06  139 |   74.78  121  A10
 139  Arkansas State          =  73.13    7   2   67.24( 320)    0   0  |    0   1  |   73.00  140 |   73.29  135 |   73.37  134 |   75.11  120  SUN BELT
 140  Toledo                  =  73.05    4   4   74.79(  87)    0   1  |    0   1  |   73.01  139 |   73.12  140 |   73.06  138 |   73.87  135  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 141  Towson                  =  72.71    5   4   69.46( 256)    0   0  |    0   0  |   72.66  142 |   72.81  141 |   72.72  143 |   72.04  158  CAA
 142  James Madison           =  72.61    5   3   71.39( 187)    0   0  |    0   0  |   72.72  141 |   72.58  142 |   72.22  150 |   72.04  157  SUN BELT
 143  UAB                     =  72.51    4   4   69.22( 266)    0   0  |    0   0  |   72.46  147 |   72.43  146 |   72.88  141 |   72.85  149  AMERICAN
 144  App State               =  72.49    5   3   74.57(  95)    0   0  |    0   1  |   72.56  143 |   72.56  143 |   72.05  154 |   73.69  138  SUN BELT
 145  Marshall                =  72.44    4   5   70.03( 235)    0   0  |    0   2  |   72.53  145 |   72.53  145 |   71.93  156 |   69.97  195  SUN BELT
 146  San Diego               =  72.42    7   1   67.99( 296)    0   0  |    0   0  |   72.51  146 |   72.32  149 |   72.18  151 |   74.24  131  WCC
 147  Hawai'i                 =  72.38    3   3   69.63( 247)    0   0  |    0   0  |   72.28  151 |   72.35  148 |   72.88  140 |   73.55  140  MOUNTAIN WEST
 148  William & Mary          =  72.38    4   3   71.68( 181)    0   1  |    0   1  |   72.32  150 |   72.53  144 |   72.38  146 |   73.43  141  CAA
 149  Tennessee Tech          =  72.38    6   2   71.83( 176)    0   0  |    0   1  |   72.55  144 |   72.26  151 |   71.84  159 |   69.74  199  SOCON
 150  Valparaiso              =  72.35    4   3   71.37( 191)    0   0  |    1   0  |   72.41  148 |   72.31  150 |   72.16  152 |   73.14  145  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 151  Loyola Marymount        =  72.33    4   4   68.03( 294)    0   0  |    0   0  |   72.26  152 |   72.37  147 |   72.56  144 |   71.27  169  WCC
 152  Central Arkansas        =  72.14    3   4   81.85(  16)    0   1  |    0   4  |   72.21  153 |   72.15  152 |   71.80  160 |   72.87  148  UAC
 153  Kennesaw State          =  72.13    4   3   66.22( 338)    0   0  |    0   1  |   72.20  154 |   71.88  156 |   72.31  149 |   72.19  155  CUSA
 154  Lamar                   =  72.13    3   2   66.89( 327)    0   0  |    0   0  |   72.33  149 |   71.82  157 |   71.85  158 |   69.19  215  SOUTHLAND
 155  Charleston              =  72.12    4   3   70.65( 210)    0   0  |    0   0  |   72.14  155 |   72.14  153 |   71.97  155 |   72.16  156  CAA
 156  Fresno State            =  72.11    5   3   69.49( 255)    0   0  |    0   0  |   72.04  157 |   72.06  154 |   72.52  145 |   74.33  130  PAC-12
 157  UT Rio Grande Valley    =  71.98    3   3   72.42( 160)    0   0  |    0   0  |   71.93  158 |   71.92  155 |   72.33  148 |   73.29  144  SOUTHLAND
 158  Columbia                =  71.89    5   3   66.89( 328)    0   1  |    0   1  |   72.11  156 |   71.39  163 |   71.86  157 |   71.35  167  IVY
 159  UT Martin               =  71.76    4   3   72.21( 166)    0   0  |    0   0  |   71.87  159 |   71.72  159 |   71.37  164 |   70.46  184  OVC
 160  Northern Iowa           =  71.69    3   6   74.48(  96)    0   2  |    0   2  |   71.52  161 |   71.74  158 |   72.36  147 |   74.21  132  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 161  Cornell                 =  71.62    4   3   68.65( 276)    0   0  |    0   0  |   71.57  160 |   71.47  161 |   72.11  153 |   71.60  164  IVY
 162  Pennsylvania            =  71.44    4   4   69.84( 239)    0   1  |    0   1  |   71.42  163 |   71.43  162 |   71.58  161 |   71.86  161  IVY
 163  San José State          =  71.35    5   3   68.20( 290)    0   0  |    0   0  |   71.42  162 |   71.16  168 |   71.39  163 |   71.31  168  MOUNTAIN WEST
 164  Georgia Tech            =  71.28    6   3   62.94( 362)    0   0  |    0   0  |   71.26  164 |   71.31  164 |   71.33  165 |   72.46  152  ACC
 165  San Francisco           =  71.21    5   4   68.61( 278)    0   0  |    0   0  |   71.19  165 |   71.24  166 |   71.24  166 |   73.05  146  WCC
 166  Siena                   =  71.19    5   3   71.29( 193)    0   1  |    0   1  |   71.16  166 |   71.25  165 |   71.19  167 |   72.58  151  METRO
 167  Hofstra                 =  71.16    2   6   72.77( 148)    0   1  |    0   1  |   70.89  171 |   71.59  160 |   71.51  162 |   71.19  170  CAA
 168  UT Arlington            =  71.15    4   3   70.88( 204)    0   0  |    0   0  |   71.14  167 |   71.18  167 |   71.12  169 |   72.38  153  UAC
 169  Massachusetts           =  71.03    4   3   67.13( 322)    0   0  |    0   0  |   71.08  170 |   71.04  170 |   70.82  172 |   70.12  191  MAC
 170  Old Dominion            =  71.01    6   2   67.61( 308)    0   1  |    0   1  |   71.10  168 |   71.13  169 |   70.41  182 |   71.40  166  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 171  Loyola Chicago          =  70.90    4   4   71.00( 201)    0   0  |    0   0  |   71.09  169 |   70.76  175 |   70.35  183 |   68.76  222  A10
 172  Rice                    =  70.78    5   3   72.83( 144)    0   0  |    0   0  |   70.79  173 |   70.77  174 |   70.76  173 |   72.23  154  AMERICAN
 173  Temple                  =  70.74    3   5   71.05( 199)    0   0  |    0   0  |   70.60  177 |   70.84  171 |   71.17  168 |   70.93  173  AMERICAN
 174  UTEP                    =  70.72    6   2   67.33( 317)    0   0  |    0   0  |   70.74  175 |   70.78  173 |   70.48  180 |   70.91  175  MOUNTAIN WEST
 175  Western Michigan        =  70.71    5   1   67.36( 316)    0   0  |    0   0  |   70.84  172 |   70.79  172 |   70.03  192 |   69.93  196  MAC
 176  Princeton               =  70.70    6   3   72.29( 163)    0   0  |    0   0  |   70.70  176 |   70.74  176 |   70.60  176 |   71.73  163  IVY
 177  Colgate                 =  70.59    3   4   75.70(  74)    0   1  |    0   1  |   70.77  174 |   70.05  188 |   70.82  171 |   69.29  212  PATRIOT
 178  Cal State Northridge    =  70.48    2   4   72.49( 155)    0   0  |    0   0  |   70.46  178 |   70.38  182 |   70.73  174 |   69.66  201  BIG WEST
 179  Campbell                =  70.48    3   5   74.62(  94)    0   0  |    0   1  |   70.44  180 |   70.44  179 |   70.72  175 |   70.28  187  CAA
 180  Idaho                   =  70.45    1   5   74.19( 104)    0   0  |    0   0  |   70.37  182 |   70.41  181 |   70.84  170 |   69.51  204  BIG SKY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 181  East Tennessee State    =  70.44    3   4   70.47( 221)    0   0  |    0   1  |   70.45  179 |   70.46  178 |   70.33  185 |   70.70  179  SOCON
 182  Howard                  =  70.41    4   4   70.53( 215)    0   0  |    0   0  |   70.39  181 |   70.42  180 |   70.49  179 |   70.85  176  MEAC
 183  South Dakota State      =  70.27    3   4   70.00( 236)    0   0  |    0   0  |   70.34  183 |   70.27  183 |   69.91  193 |   69.78  198  SUMMIT
 184  Texas A&M-Corpus Christ =  70.24    1   5   78.17(  41)    0   0  |    0   1  |   70.22  184 |   70.20  185 |   70.34  184 |   69.25  213  SOUTHLAND
 185  Middle Tennessee        =  70.23    5   3   69.76( 243)    0   1  |    0   1  |   70.18  185 |   70.17  186 |   70.57  177 |   72.79  150  CUSA
 186  Mercer                  =  70.11    3   5   76.48(  63)    0   0  |    0   1  |   70.09  187 |   70.10  187 |   70.22  187 |   70.55  183  SOCON
 187  Austin Peay             =  70.08    0   5   79.01(  32)    0   0  |    0   0  |   70.10  186 |   70.04  189 |   70.06  191 |   68.31  234  UAC
 188  Samford                 =  70.07    4   2   72.68( 150)    0   0  |    0   0  |   70.03  188 |   70.04  190 |   70.26  186 |   72.03  159  SOCON
 189  Montana                 =  70.03    2   4   77.24(  51)    0   0  |    0   0  |   69.75  191 |   70.59  177 |   70.19  188 |   70.46  185  BIG SKY
 190  Bradley                 =  69.97    2   5   69.57( 250)    0   0  |    0   0  |   69.84  190 |   69.98  191 |   70.50  178 |   70.18  189  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 191  Kent State              =  69.96    3   3   70.79( 206)    0   0  |    0   0  |   69.74  192 |   70.20  184 |   70.44  181 |   71.40  165  MAC
 192  Drake                   =  69.91    4   4   67.99( 295)    0   0  |    0   0  |   69.85  189 |   69.94  192 |   70.10  190 |   70.08  193  MVC
 193  Merrimack               =  69.67    3   5   70.35( 225)    0   1  |    0   1  |   69.59  194 |   69.59  194 |   70.17  189 |   68.52  228  METRO
 194  Bowling Green           =  69.63    4   4   66.80( 330)    0   0  |    0   1  |   69.52  196 |   69.85  193 |   69.70  197 |   70.58  181  MAC
 195  Tennessee State         =  69.63    0   4   87.36(   2)    0   1  |    0   2  |   69.60  193 |   69.55  196 |   69.87  194 |   69.08  216  OVC
 196  Florida International   =  69.56    4   3   66.96( 325)    0   0  |    0   0  |   69.55  195 |   69.57  195 |   69.54  198 |   70.59  180  CUSA
 197  Troy                    =  69.46    4   5   72.16( 168)    0   0  |    0   2  |   69.41  199 |   69.40  200 |   69.76  196 |   71.11  171  SUN BELT
 198  UC San Diego            =  69.44    3   4   70.14( 231)    0   1  |    0   1  |   69.34  200 |   69.45  199 |   69.86  195 |   71.87  160  BIG WEST
 199  Radford                 =  69.44    3   5   74.22( 102)    0   1  |    0   1  |   69.45  197 |   69.45  198 |   69.36  199 |   67.89  241  BIG SOUTH
 200  Ohio                    =  69.39    4   3   69.20( 267)    0   0  |    0   1  |   69.42  198 |   69.46  197 |   69.09  202 |   69.85  197  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 201  Denver                  =  69.19    1   6   77.16(  54)    0   1  |    0   2  |   69.24  202 |   69.17  201 |   69.04  206 |   66.23  268  WCC
 202  Elon                    =  69.15    4   5   73.50( 120)    0   0  |    0   1  |   69.24  201 |   69.15  203 |   68.79  215 |   68.85  220  CAA
 203  American University     =  69.14    5   4   71.37( 190)    0   0  |    0   1  |   69.19  203 |   69.16  202 |   68.93  209 |   69.35  209  PATRIOT
 204  Monmouth                =  69.13    1   7   81.53(  18)    0   1  |    0   3  |   69.14  204 |   69.13  205 |   69.08  203 |   69.25  214  CAA
 205  Florida Gulf Coast      =  69.09    2   5   75.09(  81)    0   0  |    0   0  |   69.13  205 |   69.14  204 |   68.80  212 |   67.25  252  ATLANTIC SUN
 206  Portland                =  69.04    3   5   73.66( 115)    0   0  |    0   0  |   68.99  208 |   69.05  208 |   69.22  200 |   70.15  190  WCC
 207  Louisiana Tech          =  69.03    4   4   69.55( 252)    0   0  |    0   1  |   69.01  207 |   69.06  206 |   69.06  205 |   70.08  192  SUN BELT
 208  Stony Brook             =  68.96    4   2   66.74( 332)    0   0  |    0   0  |   68.96  209 |   68.94  209 |   69.01  207 |   69.70  200  CAA
 209  Eastern Michigan        =  68.96    5   2   69.09( 273)    0   0  |    0   0  |   69.06  206 |   68.73  213 |   68.94  208 |   71.06  172  MAC
 210  Boston University       =  68.90    5   3   70.53( 216)    0   0  |    0   0  |   68.94  210 |   68.93  211 |   68.67  222 |   69.45  207  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 211  Cal Poly                =  68.83    2   4   78.94(  33)    0   1  |    0   1  |   68.83  211 |   68.83  212 |   68.86  211 |   69.60  203  BIG WEST
 212  UC Davis                =  68.75    5   4   65.68( 348)    0   0  |    0   0  |   68.69  212 |   68.65  214 |   69.17  201 |   69.48  205  MOUNTAIN WEST
 213  South Alabama           =  68.68    5   5   70.22( 228)    0   0  |    0   0  |   68.50  216 |   69.05  207 |   68.76  217 |   70.28  188  SUN BELT
 214  Drexel                  =  68.64    4   4   71.06( 198)    0   1  |    0   1  |   68.62  214 |   68.64  215 |   68.73  219 |   70.03  194  CAA
 215  New Mexico State        =  68.64    1   6   73.42( 123)    0   1  |    0   2  |   68.58  215 |   68.56  217 |   69.07  204 |   67.44  249  CUSA
 216  Queens University       =  68.56    4   5   78.41(  38)    0   2  |    0   4  |   68.35  220 |   68.94  210 |   68.76  216 |   71.78  162  ATLANTIC SUN
 217  Pepperdine              =  68.56    3   4   69.42( 258)    0   0  |    0   0  |   68.65  213 |   68.55  218 |   68.18  228 |   66.72  260  WCC
 218  Jacksonville State      =  68.53    4   5   70.07( 234)    0   1  |    0   1  |   68.48  217 |   68.54  219 |   68.75  218 |   69.30  211  CUSA
 219  Buffalo                 =  68.50    1   5   75.50(  78)    0   0  |    0   1  |   68.46  218 |   68.48  220 |   68.72  220 |   67.23  253  MAC
 220  Tulane                  =  68.45    4   5   67.63( 307)    0   0  |    0   0  |   68.43  219 |   68.39  221 |   68.67  221 |   67.62  246  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 221  Idaho State             =  68.38    2   5   78.40(  39)    0   1  |    0   1  |   68.30  221 |   68.34  222 |   68.79  214 |   67.67  244  BIG SKY
 222  Eastern Washington      =  68.35    1   7   81.32(  19)    0   0  |    0   0  |   68.27  222 |   68.61  216 |   68.24  225 |   69.61  202  BIG SKY
 223  Harvard                 =  68.17    1   7   70.25( 227)    0   0  |    0   0  |   68.14  225 |   68.11  224 |   68.44  224 |   66.20  269  IVY
 224  North Dakota State      =  68.15    1   9   74.21( 103)    0   1  |    0   1  |   68.03  226 |   68.08  225 |   68.79  213 |   67.57  247  SUMMIT
 225  UMass Lowell            =  68.07    5   4   71.70( 179)    0   0  |    0   1  |   68.15  224 |   68.15  223 |   67.59  237 |   67.06  257  AM. EAST
 226  Indiana State           =  68.06    3   4   68.03( 293)    0   0  |    0   0  |   67.99  230 |   67.99  228 |   68.53  223 |   68.60  226  MVC
 227  Northern Illinois       =  68.06    6   3   73.57( 116)    0   0  |    0   1  |   68.25  223 |   67.97  229 |   67.44  240 |   68.76  223  HORIZON
 228  Western Carolina        =  67.98    1   5   79.13(  30)    0   0  |    0   1  |   68.01  228 |   68.01  227 |   67.83  230 |   67.26  251  SOCON
 229  Houston Christian       =  67.93    5   1   62.01( 365)    0   0  |    0   0  |   67.98  231 |   67.92  231 |   67.74  232 |   67.36  250  SOUTHLAND
 230  Delaware                =  67.92    3   4   73.78( 110)    0   1  |    0   2  |   67.99  229 |   67.89  232 |   67.71  233 |   67.21  254  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 231  Chattanooga             =  67.90    4   4   69.27( 265)    0   1  |    0   1  |   68.02  227 |   68.04  226 |   67.10  246 |   66.18  270  SOCON
 232  Tarleton State          =  67.87    3   3   70.50( 218)    0   0  |    0   1  |   67.77  233 |   67.94  230 |   68.19  227 |   69.45  206  UAC
 233  Bethune-Cookman         =  67.77    0   7   83.13(  11)    0   1  |    0   2  |   67.85  232 |   67.78  233 |   67.41  241 |   64.13  293  SWAC
 234  Northeastern            =  67.76    3   6   74.74(  90)    0   1  |    0   2  |   67.75  234 |   67.77  234 |   67.79  231 |   66.26  267  CAA
 235  Utah Tech               =  67.70    1   6   82.04(  13)    0   1  |    0   1  |   67.61  237 |   67.62  239 |   68.22  226 |   68.48  230  BIG SKY
 236  UC Riverside            =  67.69    2   4   73.76( 113)    0   0  |    0   0  |   67.73  235 |   67.71  236 |   67.47  239 |   67.13  256  BIG WEST
 237  Youngstown State        =  67.65    4   4   73.28( 130)    0   0  |    0   2  |   67.66  236 |   67.65  237 |   67.65  234 |   70.83  177  HORIZON
 238  Central Michigan        =  67.53    3   4   76.40(  64)    0   0  |    0   1  |   67.55  238 |   67.63  238 |   67.27  243 |   68.49  229  MAC
 239  Charleston Southern     =  67.42    4   5   70.50( 219)    0   0  |    0   0  |   67.40  239 |   67.40  242 |   67.59  236 |   68.07  240  BIG SOUTH
 240  Long Beach State        =  67.36    3   5   74.77(  89)    0   1  |    0   1  |   67.34  240 |   67.37  243 |   67.39  242 |   68.96  218  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 241  California Baptist      =  67.34    3   5   67.02( 323)    0   0  |    0   0  |   66.81  249 |   67.75  235 |   68.91  210 |   70.34  186  BIG WEST
 242  Milwaukee               =  67.31    1   7   83.09(  12)    0   1  |    0   3  |   67.29  241 |   67.52  240 |   66.99  250 |   66.28  266  HORIZON
 243  Abilene Christian       =  67.25    3   3   72.05( 173)    0   0  |    0   0  |   67.20  242 |   67.19  244 |   67.59  238 |   68.74  224  UAC
 244  Lipscomb                =  67.11    3   7   76.17(  65)    0   1  |    0   4  |   67.11  244 |   67.12  245 |   67.06  248 |   68.13  238  ATLANTIC SUN
 245  Green Bay               =  67.08    2   6   73.10( 139)    0   0  |    0   2  |   67.12  243 |   67.08  246 |   66.89  253 |   66.56  261  HORIZON
 246  Robert Morris           =  67.03    1   7   76.83(  56)    0   0  |    0   1  |   66.89  245 |   66.89  248 |   67.90  229 |   68.37  233  HORIZON
 247  Missouri State          =  66.99    2   3   67.53( 312)    0   0  |    0   0  |   66.80  250 |   67.44  241 |   66.95  251 |   68.81  221  CUSA
 248  La Salle                =  66.94    4   4   66.79( 331)    0   1  |    0   1  |   66.88  246 |   66.90  247 |   67.25  244 |   68.55  227  A10
 249  East Carolina           =  66.86    3   5   66.08( 343)    0   0  |    0   0  |   66.87  247 |   66.87  250 |   66.81  255 |   65.61  275  AMERICAN
 250  Georgia State           =  66.79    2   6   69.14( 270)    0   0  |    0   0  |   66.83  248 |   66.89  249 |   66.45  265 |   62.72  319  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 251  Quinnipiac              =  66.78    2   5   68.60( 279)    0   1  |    0   1  |   66.70  251 |   66.77  252 |   67.17  245 |   66.10  271  METRO
 252  Bellarmine              =  66.67    4   6   76.59(  61)    0   1  |    0   2  |   66.64  254 |   66.68  256 |   66.77  256 |   68.27  236  ATLANTIC SUN
 253  Purdue Fort Wayne       =  66.65    4   3   66.99( 324)    0   0  |    0   0  |   66.57  255 |   66.81  251 |   66.71  258 |   68.43  231  HORIZON
 254  Oral Roberts            =  66.65    3   3   75.00(  85)    0   0  |    0   0  |   66.64  253 |   66.69  254 |   66.62  260 |   67.71  243  SUMMIT
 255  Vermont                 =  66.64    2   8   69.78( 240)    0   0  |    0   0  |   66.65  252 |   66.69  255 |   66.51  262 |   63.94  295  AM. EAST
 256  Northern Colorado       =  66.62    2   5   72.82( 146)    0   1  |    0   1  |   66.41  259 |   66.60  257 |   67.59  235 |   70.57  182  BIG SKY
 257  Oakland                 =  66.59    1   9   85.14(  10)    0   2  |    0   4  |   66.43  257 |   66.72  253 |   67.06  247 |   69.31  210  HORIZON
 258  Sacramento State        =  66.53    0   5   76.69(  59)    0   0  |    0   0  |   66.50  256 |   66.57  259 |   66.56  261 |   64.14  292  BIG WEST
 259  Marist                  =  66.45    3   4   66.16( 342)    0   0  |    0   0  |   66.41  258 |   66.32  264 |   66.83  254 |   67.74  242  METRO
 260  Southern Miss           =  66.39    4   5   68.76( 274)    0   1  |    0   1  |   66.38  260 |   66.36  262 |   66.47  264 |   68.28  235  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 261  Wofford                 =  66.34    3   5   73.35( 127)    0   1  |    0   2  |   66.25  262 |   66.34  263 |   66.74  257 |   68.12  239  SOCON
 262  Georgia Southern        =  66.33    3   7   69.34( 260)    0   0  |    0   0  |   66.28  261 |   66.36  261 |   66.50  263 |   65.87  272  SUN BELT
 263  Fairfield               =  66.33    5   2   64.29( 358)    0   0  |    0   1  |   66.08  263 |   66.52  260 |   67.02  249 |   69.04  217  METRO
 264  Winthrop                =  66.17    1   7   67.64( 306)    0   1  |    0   1  |   66.06  264 |   66.04  265 |   66.90  252 |   65.63  274  BIG SOUTH
 265  UNC Asheville           =  66.11    3   6   71.41( 186)    0   0  |    0   1  |   66.02  265 |   65.99  267 |   66.69  259 |   66.87  259  BIG SOUTH
 266  North Dakota            =  65.99    4   4   69.78( 241)    0   0  |    0   1  |   65.89  267 |   66.04  266 |   66.32  267 |   67.62  245  SUMMIT
 267  Long Island University  =  65.95    1   8   73.41( 124)    0   0  |    0   0  |   65.89  269 |   65.91  268 |   66.29  269 |   65.44  278  NEC
 268  Longwood                =  65.90    4   4   68.09( 292)    0   0  |    0   0  |   65.89  266 |   65.89  269 |   65.93  272 |   67.19  255  BIG SOUTH
 269  Northern Kentucky       =  65.84    3   5   71.27( 194)    0   0  |    0   2  |   65.39  276 |   66.59  258 |   66.36  266 |   69.38  208  HORIZON
 270  Presbyterian            =  65.83    2   5   76.70(  58)    0   0  |    0   1  |   65.79  270 |   65.77  273 |   66.09  271 |   66.48  262  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 271  Cal State Bakersfield   =  65.80    4   3   68.56( 281)    0   0  |    0   0  |   65.89  268 |   65.88  270 |   65.27  279 |   64.65  285  BIG WEST
 272  South Dakota            =  65.75    3   6   67.72( 302)    0   1  |    0   1  |   65.64  272 |   65.78  272 |   66.16  270 |   64.58  287  SUMMIT
 273  Northern Arizona        =  65.69    1   6   80.16(  25)    0   1  |    0   1  |   65.74  271 |   65.81  271 |   65.26  280 |   63.74  298  BIG SKY
 274  Lindenwood              =  65.59    1   6   75.62(  76)    0   1  |    0   2  |   65.63  273 |   65.09  279 |   66.32  268 |   64.59  286  OVC
 275  Dartmouth               =  65.55    2   5   68.48( 283)    0   0  |    0   0  |   65.53  275 |   65.56  274 |   65.65  275 |   64.35  289  IVY
 276  Evansville              =  65.53    3   4   69.54( 253)    0   0  |    0   1  |   65.59  274 |   65.44  275 |   65.43  277 |   65.56  277  MVC
 277  Nicholls                =  65.31    1   7   73.27( 131)    0   0  |    0   1  |   65.28  277 |   65.27  276 |   65.54  276 |   65.02  281  SOUTHLAND
 278  Iona                    =  65.19    3   6   66.92( 326)    0   1  |    0   1  |   65.15  278 |   65.24  277 |   65.23  281 |   64.82  284  METRO
 279  LSU New Orleans         =  65.18    1   5   78.25(  40)    0   2  |    0   3  |   65.07  279 |   65.07  280 |   65.88  273 |   67.53  248  SOUTHLAND
 280  North Carolina A&T      =  64.96    3   2   62.19( 364)    0   0  |    0   0  |   64.95  280 |   64.98  281 |   64.96  283 |   65.36  280  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 281  Omaha                   =  64.93    2   5   74.08( 108)    0   2  |    0   2  |   64.73  282 |   65.13  278 |   65.37  278 |   66.42  263  SUMMIT
 282  Grambling               =  64.86    3   4   74.14( 106)    0   1  |    0   1  |   64.86  281 |   64.84  282 |   64.87  286 |   66.41  264  SWAC
 283  Weber State             =  64.79    1   7   75.00(  84)    0   1  |    0   1  |   64.59  286 |   64.79  283 |   65.66  274 |   66.90  258  BIG SKY
 284  Southeast Missouri Stat =  64.73    1   6   73.47( 121)    0   0  |    0   0  |   64.73  283 |   64.70  284 |   64.81  288 |   64.91  283  OVC
 285  SIU Edwardsville        =  64.68    1   6   73.21( 133)    0   1  |    0   2  |   64.70  284 |   64.50  287 |   64.95  284 |   63.99  294  OVC
 286  Ball State              =  64.68    1   5   75.51(  77)    0   0  |    0   1  |   64.65  285 |   64.63  285 |   64.90  285 |   63.74  297  MAC
 287  Northwestern State      =  64.58    1   5   75.30(  80)    0   0  |    0   1  |   64.54  287 |   64.55  286 |   64.84  287 |   64.17  291  SOUTHLAND
 288  IU Indianapolis         =  64.46    4   4   67.89( 298)    0   0  |    0   0  |   64.49  288 |   64.49  288 |   64.31  291 |   64.95  282  HORIZON
 289  Eastern Kentucky        =  64.35    1   5   71.51( 184)    0   0  |    0   0  |   64.48  289 |   64.14  289 |   64.21  293 |   63.57  300  UAC
 290  UMBC                    =  64.23    3   6   75.68(  75)    0   1  |    0   2  |   64.11  292 |   64.09  292 |   64.99  282 |   68.66  225  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 291  Lafayette               =  64.18    3   5   69.28( 264)    0   0  |    0   0  |   64.19  291 |   64.13  290 |   64.20  294 |   62.77  318  PATRIOT
 292  Lehigh                  =  64.15    3   5   67.23( 321)    0   0  |    0   1  |   64.45  290 |   63.43  298 |   64.19  295 |   64.17  290  PATRIOT
 293  Coastal Carolina        =  63.95    2   6   72.83( 145)    0   2  |    0   3  |   63.79  294 |   64.11  291 |   64.31  292 |   65.39  279  SUN BELT
 294  SE Louisiana            =  63.80    3   5   79.56(  29)    0   0  |    0   3  |   63.66  295 |   63.94  293 |   64.14  296 |   68.41  232  SOUTHLAND
 295  East Texas A&M          =  63.73    3   4   76.95(  55)    0   0  |    0   0  |   63.84  293 |   63.70  295 |   63.35  302 |   68.23  237  SOUTHLAND
 296  UNC Greensboro          =  63.62    2   5   69.52( 254)    0   0  |    0   0  |   63.64  296 |   63.63  296 |   63.51  300 |   62.66  320  SOCON
 297  Incarnate Word          =  63.54    0   7   77.62(  47)    0   0  |    0   1  |   63.42  298 |   63.32  300 |   64.46  289 |   63.78  296  SOUTHLAND
 298  Brown                   =  63.48    2   7   66.22( 339)    0   0  |    0   0  |   63.46  297 |   63.42  299 |   63.65  297 |   61.54  331  IVY
 299  Alabama A&M             =  63.41    3   3   65.94( 345)    0   0  |    0   0  |   63.37  299 |   63.43  297 |   63.53  299 |   63.50  302  SWAC
 300  Navy                    =  63.39    4   5   65.88( 346)    0   0  |    0   0  |   63.01  304 |   63.72  294 |   64.38  290 |   68.88  219  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 301  Southern Utah           =  63.34    0   7   77.26(  50)    0   1  |    0   1  |   63.29  300 |   63.31  301 |   63.61  298 |   63.12  311  BIG SKY
 302  Prairie View A&M        =  63.18    0   6   86.96(   3)    0   2  |    0   3  |   63.20  301 |   63.19  302 |   63.07  304 |   62.24  324  SWAC
 303  Little Rock             =  63.09    2   5   70.40( 223)    0   0  |    0   0  |   63.10  302 |   63.13  303 |   62.99  305 |   63.11  312  UAC
 304  Wagner                  =  63.00    0   6   86.87(   4)    0   2  |    0   3  |   63.01  303 |   62.87  305 |   63.18  303 |   63.31  306  NEC
 305  Hampton                 =  62.86    0   7   73.24( 132)    0   0  |    0   0  |   62.84  305 |   62.85  306 |   62.97  306 |   62.33  322  CAA
 306  Stetson                 =  62.83    0   6   85.47(   8)    0   1  |    0   2  |   62.81  307 |   62.83  307 |   62.91  307 |   62.25  323  ATLANTIC SUN
 307  New Hampshire           =  62.75    5   4   66.61( 335)    0   0  |    0   0  |   62.81  306 |   62.77  308 |   62.45  314 |   63.42  304  AM. EAST
 308  Jacksonville            =  62.64    1   6   78.84(  35)    0   1  |    0   2  |   62.62  309 |   62.61  309 |   62.75  310 |   62.80  317  ATLANTIC SUN
 309  Sacred Heart            =  62.57    2   4   66.20( 341)    0   0  |    0   0  |   62.51  311 |   62.57  311 |   62.79  309 |   63.48  303  METRO
 310  Saint Peter's           =  62.53    1   7   70.54( 214)    0   0  |    0   0  |   62.41  312 |   62.34  313 |   63.40  301 |   63.13  310  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 311  Bryant                  =  62.53    3   5   71.68( 180)    0   0  |    0   0  |   62.57  310 |   62.61  310 |   62.19  316 |   62.39  321  AM. EAST
 312  Louisiana               =  62.39    0   6   73.08( 140)    0   0  |    0   1  |   62.39  313 |   62.31  314 |   62.58  312 |   60.74  337  SUN BELT
 313  Mercyhurst              =  62.37    2   6   75.80(  73)    0   0  |    0   2  |   62.35  314 |   62.29  315 |   62.63  311 |   64.43  288  NEC
 314  Central Connecticut     =  62.31    3   4   69.95( 238)    0   0  |    0   0  |   62.02  317 |   62.88  304 |   62.51  313 |   65.60  276  NEC
 315  UTSA                    =  62.26    4   4   64.64( 354)    0   0  |    0   0  |   62.75  308 |   61.19  328 |   62.15  318 |   62.88  315  AMERICAN
 316  The Citadel             =  62.10    3   4   70.19( 229)    0   0  |    0   0  |   62.08  315 |   62.06  316 |   62.28  315 |   62.19  327  SOCON
 317  Alabama State           =  62.05    1   4   80.13(  26)    0   0  |    0   1  |   62.07  316 |   62.04  317 |   61.97  320 |   63.27  307  SWAC
 318  Le Moyne                =  61.92    2   7   69.56( 251)    0   1  |    0   2  |   61.92  320 |   61.77  320 |   62.19  317 |   61.71  329  NEC
 319  North Alabama           =  61.91    2   3   80.39(  22)    0   1  |    0   1  |   62.00  318 |   61.97  318 |   61.43  324 |   63.21  309  UAC
 320  Kansas City             =  61.83    3   5   68.14( 291)    0   0  |    0   0  |   61.98  319 |   61.92  319 |   61.03  331 |   59.42  347  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 321  Detroit Mercy           =  61.72    1   7   76.06(  67)    0   1  |    0   2  |   61.10  328 |   62.55  312 |   62.87  308 |   66.38  265  HORIZON
 322  New Haven               =  61.59    3   4   69.60( 249)    0   0  |    0   0  |   61.61  321 |   61.50  323 |   61.65  321 |   63.37  305  NEC
 323  Morehead State          =  61.45    1   7   72.55( 152)    0   1  |    0   1  |   61.36  322 |   61.37  325 |   62.01  319 |   62.23  326  OVC
 324  Southern                =  61.33    0   7   89.36(   1)    0   3  |    0   5  |   61.24  325 |   61.43  324 |   61.59  322 |   63.70  299  SWAC
 325  Maine                   =  61.31    4   6   68.45( 284)    0   0  |    0   0  |   61.33  323 |   61.30  326 |   61.25  327 |   62.24  325  AM. EAST
 326  Air Force               =  61.23    4   4   67.39( 315)    0   0  |    0   0  |   61.31  324 |   61.16  329 |   61.01  332 |   63.01  314  MOUNTAIN WEST
 327  Fairleigh Dickinson     =  61.14    4   3   72.80( 147)    0   1  |    0   1  |   60.87  330 |   61.59  321 |   61.49  323 |   65.85  273  NEC
 328  West Florida            =  61.14    1   7   71.81( 178)    0   0  |    0   1  |   61.16  326 |   61.25  327 |   60.83  336 |   58.83  351  ATLANTIC SUN
 329  Binghamton              =  61.10    5   4   66.72( 333)    0   0  |    0   0  |   61.14  327 |   61.10  331 |   60.90  335 |   62.15  328  AM. EAST
 330  North Florida           =  61.03    3   5   71.15( 195)    0   2  |    0   2  |   61.04  329 |   61.01  332 |   61.03  330 |   63.01  313  ATLANTIC SUN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 331  Cleveland State         =  60.95    2   5   71.58( 183)    0   0  |    0   1  |   60.65  332 |   61.55  322 |   61.14  328 |   62.84  316  HORIZON
 332  Stonehill               =  60.88    1   6   77.61(  48)    0   1  |    0   1  |   60.78  331 |   60.89  333 |   61.30  326 |   61.45  332  NEC
 333  West Georgia            =  60.64    1   6   70.16( 230)    0   0  |    0   0  |   60.53  333 |   60.70  334 |   61.04  329 |   61.18  335  UAC
 334  South Carolina Upstate  =  60.54    2   7   65.25( 352)    0   0  |    0   0  |   60.41  335 |   60.43  335 |   61.33  325 |   60.88  336  BIG SOUTH
 335  Mount St. Mary's        =  60.52    2   5   66.84( 329)    0   0  |    0   0  |   60.14  337 |   61.14  330 |   61.00  333 |   63.51  301  METRO
 336  Manhattan               =  60.45    3   6   66.67( 334)    0   1  |    0   1  |   60.48  334 |   60.09  337 |   60.99  334 |   61.20  334  METRO
 337  VMI                     =  60.12    4   4   64.41( 357)    0   0  |    0   0  |   60.23  336 |   60.10  336 |   59.68  339 |   59.08  349  SOCON
 338  Chicago State           =  59.95    3   8   75.96(  70)    0   1  |    0   2  |   60.13  338 |   59.34  341 |   60.33  337 |   63.25  308  NEC
 339  UAlbany                 =  59.92    3   6   65.47( 350)    0   0  |    0   0  |   59.89  339 |   59.84  338 |   60.17  338 |   61.32  333  AM. EAST
 340  Army                    =  59.63    3   6   64.90( 353)    0   1  |    0   1  |   59.75  340 |   59.36  340 |   59.63  340 |   60.64  338  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 341  North Carolina Central  =  59.57    0   6   73.77( 112)    0   0  |    0   0  |   59.63  341 |   59.63  339 |   59.19  342 |   56.56  357  MEAC
 342  Southern Indiana        =  59.15    0   8   69.67( 246)    0   1  |    0   1  |   59.17  342 |   59.16  342 |   59.02  344 |   56.28  359  OVC
 343  Bucknell                =  59.02    1   9   73.37( 126)    0   1  |    0   1  |   59.00  343 |   58.92  344 |   59.32  341 |   60.20  341  PATRIOT
 344  Niagara                 =  58.77    2   6   68.60( 280)    0   1  |    0   2  |   58.69  344 |   58.73  345 |   59.15  343 |   59.38  348  METRO
 345  Norfolk State           =  58.67    0   8   76.83(  57)    0   0  |    0   1  |   58.46  346 |   58.98  343 |   59.01  345 |   59.98  343  MEAC
 346  Texas Southern          =  58.56    0   8   80.24(  23)    0   0  |    0   2  |   58.54  345 |   58.55  346 |   58.70  348 |   59.51  346  SWAC
 347  Loyola Maryland         =  58.33    1   6   72.96( 142)    0   1  |    0   1  |   58.20  351 |   58.39  347 |   58.77  347 |   60.32  340  PATRIOT
 348  Jackson State           =  58.31    2   6   82.03(  14)    0   1  |    0   3  |   58.39  347 |   58.33  348 |   57.91  352 |   61.55  330  SWAC
 349  Eastern Illinois        =  58.28    0   8   85.40(   9)    0   3  |    0   4  |   58.23  349 |   58.18  350 |   58.68  349 |   60.13  342  OVC
 350  UL Monroe               =  58.26    0   9   80.41(  21)    0   0  |    0   3  |   58.38  348 |   58.11  351 |   58.00  351 |   56.55  358  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 351  Maryland Eastern Shore  =  58.19    0   9   77.67(  46)    0   0  |    0   0  |   58.22  350 |   58.21  349 |   58.03  350 |   57.52  355  MEAC
 352  NJIT                    =  57.91    2   9   70.52( 217)    0   0  |    0   0  |   57.73  352 |   57.83  352 |   58.81  346 |   59.69  345  AM. EAST
 353  South Carolina State    =  57.65    2   6   69.18( 269)    0   0  |    0   0  |   57.72  353 |   57.62  353 |   57.41  354 |   58.01  353  MEAC
 354  Western Illinois        =  57.50    1   9   69.75( 244)    0   0  |    0   2  |   57.57  354 |   57.39  354 |   57.42  353 |   54.02  363  OVC
 355  Delaware State          =  57.30    1   6   67.84( 300)    0   0  |    0   0  |   57.35  355 |   57.35  355 |   57.02  357 |   55.02  361  MEAC
 356  Coppin State            =  57.13    0   8   81.94(  15)    0   0  |    0   0  |   57.20  356 |   57.24  356 |   56.62  358 |   53.68  364  MEAC
 357  Holy Cross              =  56.55    1   8   67.85( 299)    0   0  |    0   0  |   56.44  357 |   56.46  358 |   57.17  355 |   58.35  352  PATRIOT
 358  Canisius                =  56.47    3   5   67.54( 310)    0   0  |    0   0  |   56.25  359 |   56.61  357 |   57.12  356 |   60.54  339  METRO
 359  Gardner-Webb            =  56.26    1   6   74.64(  93)    0   2  |    0   2  |   56.27  358 |   56.28  359 |   56.21  360 |   54.96  362  BIG SOUTH
 360  Morgan State            =  55.87    2   5   62.70( 363)    0   0  |    0   0  |   55.74  360 |   56.18  360 |   55.86  361 |   57.75  354  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.15]                                               [  4.14]       [  4.16]       [  4.19]       [  3.01]
 361  Florida A&M             =  55.26    0   7   73.34( 128)    0   0  |    0   1  |   55.09  362 |   55.00  362 |   56.49  359 |   58.98  350  SWAC
 362  Mississippi Valley Stat =  55.25    0   7   86.68(   5)    0   1  |    0   2  |   55.31  361 |   55.40  361 |   54.75  363 |   50.68  365  SWAC
 363  Rider                   =  54.52    1   8   73.71( 114)    0   2  |    0   3  |   54.44  363 |   54.44  363 |   54.99  362 |   57.02  356  METRO
 364  Alcorn State            =  50.87    0  10   80.42(  20)    0   1  |    0   3  |   50.60  364 |   51.35  364 |   51.14  365 |   56.03  360  SWAC
 365  Arkansas-Pine Bluff     =  50.25    0   9   85.56(   7)    0   1  |    0   6  |   49.70  365 |   50.89  365 |   51.40  364 |   59.96  344  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         85.90     16   Vanderbilt
   2  BIG 12                      85.50     16   Houston
   3  BIG TEN                     85.36     18   Illinois
   4  BIG EAST                    83.78     11   St. John's
   5  ACC                         83.21     18   Duke
   6  PAC-12                      81.00      9   Gonzaga
   7  A10                         76.33     14   Saint Louis
   8  MOUNTAIN WEST               75.09     10   New Mexico
   9  WCC                         74.56     10   Saint Mary's
  10  AMERICAN                    73.67     13   South Florida
  11  MVC                         72.56     11   Murray State
  12  CUSA                        71.06     10   Sam Houston
  13  MAC                         70.66     12   Miami (OH)
  14  BIG WEST                    70.29     12   UC Santa Barbara
  15  CAA                         69.64     13   UNC Wilmington
  16  IVY                         69.56      8   Yale
  17  BIG SKY                     68.61     11   Montana State
  18  SOUTHLAND                   68.47     12   McNeese
  19  SUN BELT                    68.07     14   Arkansas State
  20  SOCON                       67.66     11   Furman
  21  SUMMIT                      67.27      8   St. Thomas
  22  HORIZON                     66.87     12   Wright State
  23  BIG SOUTH                   66.53      9   High Point
  24  UAC                         66.50      9   Central Arkansas
  25  ATLANTIC SUN                64.88      8   Florida Gulf Coast
  26  OVC                         63.64      9   UT Martin
  27  PATRIOT                     63.39     10   Colgate
  28  METRO                       63.19     13   Siena
  29  AM. EAST                    62.72      9   UMass Lowell
  30  NEC                         62.12      9   Long Island University
  31  MEAC                        59.35      8   Howard
  32  SWAC                        59.26     12   Bethune-Cookman
```
