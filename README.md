# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- [OLRE, Brady West's NCAA tournament rating (expected tournament wins), revived](docs/OLRE.md)
- [Injury adjustment: a team's rating without a player, from the player ratings](docs/INJURY.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-20. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 20 Sunday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.81 = 8.8 points. The chance of winning is about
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
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
   1  Illinois                = 103.71   11   1   76.04(  54)    2   1  |    3   1  |  104.24    1 |  103.58    1 |  101.69    1 |   95.01    3  BIG TEN
   2  Houston                 =  96.20   12   1   77.91(  35)    2   1  |    3   1  |   96.41    2 |   96.41    2 |   94.94    3 |   95.11    1  BIG 12
   3  Vanderbilt              =  95.31   12   0   69.64( 251)    0   0  |    1   0  |   95.50    3 |   95.47    3 |   94.19    5 |   92.73    7  SEC
   4  Arizona                 =  94.95   10   2   81.29(  15)    2   2  |    4   2  |   94.98    5 |   94.83    5 |   95.07    2 |   94.69    4  BIG 12
   5  Utah State              =  94.92   11   1   71.17( 196)    1   0  |    3   0  |   95.12    4 |   94.91    4 |   94.07    6 |   89.15   19  PAC-12
   6  Duke                    =  94.64   10   2   74.08( 100)    2   2  |    2   2  |   94.85    6 |   94.25    6 |   94.44    4 |   95.02    2  ACC
   7  UCLA                    =  93.72   11   1   73.21( 125)    2   0  |    2   1  |   94.06    7 |   93.43    8 |   92.83    8 |   89.25   17  BIG TEN
   8  Miami                   =  93.65   10   3   70.30( 229)    1   2  |    3   3  |   93.89    8 |   93.43    9 |   93.04    7 |   87.03   27  ACC
   9  Kansas                  =  93.43   10   2   79.99(  20)    1   2  |    3   2  |   93.71    9 |   93.46    7 |   92.19   10 |   90.44   11  BIG 12
  10  Nebraska                =  92.69   12   1   71.96( 170)    0   0  |    1   1  |   92.73   10 |   92.74   10 |   92.41    9 |   89.91   13  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
  11  St. John's              =  92.13   11   2   75.66(  65)    2   0  |    3   2  |   92.35   11 |   92.01   11 |   91.40   13 |   90.60    9  BIG EAST
  12  Florida                 =  91.84   10   2   79.28(  25)    2   2  |    2   2  |   91.91   13 |   91.85   13 |   91.54   12 |   93.90    5  SEC
  13  UConn                   =  91.78    8   4   79.57(  23)    2   4  |    3   4  |   91.94   12 |   91.86   12 |   90.92   16 |   89.39   15  BIG EAST
  14  Virginia                =  91.73   12   1   73.07( 130)    1   0  |    3   1  |   91.84   14 |   91.72   14 |   91.25   14 |   90.30   12  ACC
  15  BYU                     =  91.58   10   3   75.45(  71)    0   2  |    1   3  |   91.64   16 |   91.64   15 |   91.20   15 |   86.46   32  BIG 12
  16  Texas Tech              =  91.52    9   2   71.54( 185)    1   0  |    2   2  |   91.67   15 |   91.58   16 |   90.77   17 |   88.49   21  BIG 12
  17  Iowa State              =  91.19    9   3   72.02( 169)    0   1  |    3   2  |   91.07   17 |   91.10   17 |   91.87   11 |   89.39   14  BIG 12
  18  Gonzaga                 =  90.79    6   5   81.83(  12)    0   3  |    2   5  |   90.99   18 |   90.58   19 |   90.31   19 |   86.52   31  PAC-12
  19  Texas                   =  90.63   12   0   70.14( 236)    1   0  |    4   0  |   90.87   19 |   90.75   18 |   89.39   22 |   90.91    8  SEC
  20  Michigan State          =  90.46   11   1   75.72(  63)    2   0  |    4   1  |   90.49   20 |   90.53   20 |   90.20   20 |   92.93    6  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
  21  Indiana                 =  90.21   13   0   73.50( 116)    0   0  |    4   0  |   90.40   21 |   90.01   23 |   89.80   21 |   90.59   10  BIG TEN
  22  LSU                     =  90.07   12   0   73.21( 126)    2   0  |    3   0  |   90.29   22 |   90.08   22 |   89.09   23 |   89.25   18  SEC
  23  Michigan                =  89.89    7   5   79.75(  22)    0   2  |    2   3  |   89.60   24 |   90.23   21 |   90.52   18 |   89.36   16  BIG TEN
  24  West Virginia           =  89.44   11   2   74.22(  96)    0   2  |    1   2  |   89.72   23 |   89.28   26 |   88.56   25 |   86.59   30  BIG 12
  25  Ole Miss                =  89.26   11   1   71.52( 188)    1   1  |    2   1  |   89.46   26 |   89.47   24 |   88.01   26 |   86.24   33  SEC
  26  USC                     =  89.20   12   1   74.81(  82)    1   1  |    1   1  |   89.59   25 |   89.04   27 |   87.84   28 |   86.73   28  BIG TEN
  27  Alabama                 =  89.16    8   4   82.00(  11)    1   3  |    1   4  |   89.14   28 |   89.32   25 |   88.94   24 |   88.49   20  SEC
  28  Marquette               =  88.90    9   4   72.70( 145)    0   2  |    0   3  |   89.31   27 |   88.47   28 |   87.93   27 |   80.30   71  BIG EAST
  29  Texas A&M               =  88.67   11   1   69.87( 245)    0   0  |    3   0  |   89.05   29 |   88.32   29 |   87.71   30 |   87.14   25  SEC
  30  Auburn                  =  87.99    8   4   73.86( 105)    0   2  |    0   2  |   88.10   30 |   88.02   30 |   87.48   32 |   83.00   50  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
  31  Tennessee               =  87.52   10   3   75.02(  77)    2   0  |    2   3  |   87.44   32 |   87.66   31 |   87.64   31 |   88.11   23  SEC
  32  Oklahoma State          =  87.36   10   3   73.75( 108)    0   0  |    1   2  |   87.77   31 |   87.07   33 |   86.12   37 |   82.52   56  BIG 12
  33  Baylor                  =  87.09    8   3   74.69(  87)    0   2  |    1   3  |   87.24   33 |   87.28   32 |   86.14   36 |   84.36   42  BIG 12
  34  Arkansas                =  86.97    8   4   72.84( 141)    0   4  |    0   4  |   86.86   36 |   86.99   34 |   87.36   33 |   86.70   29  SEC
  35  TCU                     =  86.81   10   2   70.74( 214)    1   0  |    2   2  |   86.95   34 |   86.89   35 |   86.05   39 |   85.71   35  BIG 12
  36  Louisville              =  86.80    9   4   79.36(  24)    2   2  |    4   3  |   86.94   35 |   86.59   36 |   86.57   34 |   88.35   22  ACC
  37  Purdue                  =  86.62    7   6   78.38(  31)    0   2  |    1   3  |   86.55   37 |   86.18   41 |   87.72   29 |   83.77   48  BIG TEN
  38  San Diego State         =  86.40    9   2   76.15(  51)    1   2  |    1   2  |   86.52   38 |   86.47   37 |   85.80   40 |   84.82   38  PAC-12
  39  Cincinnati              =  86.26   11   1   71.33( 194)    0   0  |    0   1  |   86.35   40 |   86.35   38 |   85.73   41 |   86.00   34  BIG 12
  40  Iowa                    =  86.26    8   4   73.01( 132)    0   2  |    1   3  |   86.39   39 |   86.31   39 |   85.61   42 |   84.26   43  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
  41  Ohio State              =  86.24    7   6   77.62(  36)    1   4  |    1   4  |   86.28   41 |   86.21   40 |   86.10   38 |   82.38   58  BIG TEN
  42  Kentucky                =  85.38    9   3   75.36(  73)    1   2  |    2   2  |   85.42   42 |   84.75   43 |   86.38   35 |   87.13   26  SEC
  43  Saint Mary's            =  85.03    9   4   76.25(  47)    1   1  |    2   2  |   85.26   43 |   84.96   42 |   84.19   44 |   84.43   41  WCC
  44  Minnesota               =  84.36    9   4   73.59( 113)    0   2  |    2   3  |   84.57   44 |   84.49   44 |   83.21   54 |   81.60   62  BIG TEN
  45  NC State                =  84.36    9   4   72.30( 160)    0   1  |    2   1  |   84.43   46 |   84.45   45 |   83.90   49 |   83.12   49  ACC
  46  Syracuse                =  84.33   10   2   66.44( 337)    0   2  |    0   2  |   84.42   47 |   83.90   49 |   84.70   43 |   82.04   60  ACC
  47  Creighton               =  84.30   10   3   79.77(  21)    3   1  |    5   2  |   84.50   45 |   84.05   48 |   83.92   48 |   85.08   37  BIG EAST
  48  Murray State            =  84.04   13   1   67.92( 306)    0   0  |    0   1  |   84.09   50 |   84.19   47 |   83.57   51 |   81.53   63  MVC
  49  SMU                     =  83.99   11   2   69.06( 284)    0   2  |    1   2  |   84.18   49 |   83.47   53 |   84.16   45 |   85.58   36  ACC
  50  Saint Louis             =  83.98    9   4   70.16( 234)    0   0  |    0   1  |   84.33   48 |   83.20   57 |   83.92   47 |   82.64   55  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
  51  North Carolina          =  83.75    8   4   76.57(  43)    0   1  |    1   3  |   83.68   52 |   84.19   46 |   83.26   53 |   84.13   45  ACC
  52  Seton Hall              =  83.67   12   1   71.69( 179)    0   0  |    1   1  |   83.69   51 |   83.66   50 |   83.60   50 |   87.37   24  BIG EAST
  53  Virginia Tech           =  83.42   10   3   71.83( 173)    0   2  |    1   3  |   83.49   54 |   83.59   51 |   82.83   58 |   82.66   53  ACC
  54  Wisconsin               =  83.29    7   5   76.19(  50)    0   0  |    1   3  |   83.22   57 |   83.08   58 |   84.01   46 |   82.64   54  BIG TEN
  55  Wake Forest             =  83.26    9   4   69.13( 279)    0   3  |    0   3  |   83.31   56 |   83.29   56 |   83.04   56 |   79.88   74  ACC
  56  Florida State           =  83.23    9   4   68.92( 286)    0   2  |    0   4  |   83.35   55 |   83.35   55 |   82.48   60 |   80.48   69  ACC
  57  Boise State             =  83.22    8   3   72.03( 167)    0   1  |    0   1  |   83.14   59 |   83.41   54 |   83.26   52 |   80.82   66  PAC-12
  58  Missouri                =  83.03    7   6   75.33(  74)    0   4  |    1   5  |   83.52   53 |   82.74   63 |   81.51   70 |   79.39   80  SEC
  59  Pittsburgh              =  83.00   12   1   72.99( 133)    0   1  |    0   1  |   83.14   58 |   83.55   52 |   81.37   73 |   84.62   39  ACC
  60  Georgia                 =  82.95   10   3   68.83( 288)    0   1  |    0   2  |   82.96   61 |   82.82   61 |   83.18   55 |   84.47   40  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
  61  Wichita State           =  82.85    9   2   72.82( 142)    0   0  |    1   1  |   82.99   60 |   82.86   60 |   82.23   63 |   82.68   52  AMERICAN
  62  Grand Canyon            =  82.78   10   2   72.24( 163)    0   1  |    1   2  |   82.91   63 |   82.75   62 |   82.27   62 |   83.96   47  MOUNTAIN WEST
  63  Xavier                  =  82.72    9   4   72.11( 165)    0   1  |    1   4  |   82.92   62 |   82.94   59 |   81.43   72 |   79.85   75  BIG EAST
  64  VCU                     =  82.65    9   3   70.57( 223)    0   0  |    0   0  |   82.67   65 |   82.67   65 |   82.56   59 |   82.02   61  A10
  65  Notre Dame              =  82.56   10   3   73.26( 123)    0   2  |    2   3  |   82.72   64 |   82.70   64 |   81.62   69 |   82.15   59  ACC
  66  Villanova               =  82.56    8   4   76.31(  46)    1   1  |    1   2  |   82.51   67 |   82.55   66 |   82.83   57 |   84.18   44  BIG EAST
  67  New Mexico              =  82.46    8   3   72.33( 158)    1   0  |    2   0  |   82.60   66 |   82.52   67 |   81.77   65 |   82.75   51  MOUNTAIN WEST
  68  DePaul                  =  82.21    8   4   72.65( 148)    0   1  |    1   3  |   82.40   68 |   82.30   68 |   81.24   74 |   79.44   79  BIG EAST
  69  Nevada                  =  82.12   10   2   73.16( 129)    0   0  |    1   0  |   82.18   69 |   82.18   69 |   81.75   66 |   82.49   57  MOUNTAIN WEST
  70  Providence              =  82.03    8   5   74.91(  79)    0   3  |    0   4  |   82.16   70 |   81.87   72 |   81.73   67 |   79.78   76  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
  71  Mississippi State       =  81.91    9   4   73.45( 118)    0   0  |    0   1  |   82.12   71 |   82.00   70 |   80.82   75 |   78.47   87  SEC
  72  California              =  81.90    9   3   69.59( 254)    0   2  |    1   3  |   81.92   73 |   81.88   71 |   81.86   64 |   81.50   64  ACC
  73  George Washington       =  81.88   10   2   65.66( 349)    0   0  |    0   0  |   82.09   72 |   81.62   75 |   81.45   71 |   79.07   81  A10
  74  Arizona State           =  81.78    9   3   70.25( 233)    0   1  |    0   1  |   81.80   74 |   81.83   73 |   81.63   68 |   80.65   67  BIG 12
  75  Oklahoma                =  81.17    8   4   67.90( 307)    0   0  |    2   1  |   80.92   77 |   81.17   77 |   82.27   61 |   79.90   73  SEC
  76  High Point              =  80.91   12   1   68.39( 298)    0   1  |    1   1  |   80.93   76 |   81.29   76 |   80.14   79 |   83.99   46  BIG SOUTH
  77  Rutgers                 =  80.86    8   4   69.99( 240)    1   2  |    1   2  |   81.00   75 |   80.98   78 |   80.03   80 |   77.85   95  BIG TEN
  78  Oregon State            =  80.68   13   0   65.68( 347)    0   0  |    0   0  |   80.89   78 |   80.94   79 |   79.30   89 |   80.43   70  PAC-12
  79  Seattle U               =  80.61    9   3   68.34( 300)    0   0  |    0   0  |   80.14   85 |   81.66   74 |   80.66   77 |   75.99  112  WCC
  80  Santa Clara             =  80.59    8   5   74.41(  94)    0   0  |    0   1  |   80.58   81 |   80.55   82 |   80.75   76 |   81.00   65  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
  81  Butler                  =  80.56    8   5   70.58( 222)    0   1  |    0   1  |   80.53   82 |   80.89   80 |   80.03   81 |   77.90   94  BIG EAST
  82  Oregon                  =  80.46    7   5   74.42(  93)    0   3  |    0   4  |   80.64   80 |   80.58   81 |   79.45   87 |   77.84   96  BIG TEN
  83  UCF                     =  80.45    7   6   73.04( 131)    0   2  |    0   2  |   80.40   83 |   80.48   83 |   80.63   78 |   77.91   93  BIG 12
  84  Wyoming                 =  80.44    9   3   70.59( 221)    0   0  |    0   0  |   80.65   79 |   80.32   84 |   79.76   85 |   78.67   85  MOUNTAIN WEST
  85  South Florida           =  80.18    8   5   71.04( 200)    0   0  |    1   1  |   80.25   84 |   80.17   85 |   79.90   82 |   78.94   83  AMERICAN
  86  Colorado                =  80.01    6   6   74.16(  99)    0   0  |    0   2  |   80.06   86 |   79.99   86 |   79.86   83 |   76.55  106  BIG 12
  87  Stanford                =  79.66    9   4   71.15( 197)    0   0  |    0   2  |   79.66   88 |   79.57   88 |   79.84   84 |   79.56   78  ACC
  88  Memphis                 =  79.62    7   5   81.59(  13)    1   2  |    2   3  |   79.91   87 |   79.70   87 |   78.26   96 |   79.70   77  AMERICAN
  89  Tulsa                   =  79.37    7   4   69.81( 248)    0   1  |    0   1  |   79.35   89 |   79.33   89 |   79.54   86 |   78.27   90  AMERICAN
  90  Maryland                =  79.11    6   7   76.03(  55)    0   2  |    1   4  |   79.33   90 |   78.96   92 |   78.45   93 |   74.90  119  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
  91  Washington              =  79.02    6   6   75.30(  75)    0   2  |    0   4  |   78.99   93 |   78.91   93 |   79.37   88 |   78.56   86  BIG TEN
  92  South Carolina          =  78.99   10   2   69.27( 270)    0   0  |    1   1  |   79.10   92 |   79.01   90 |   78.46   92 |   80.63   68  SEC
  93  Texas State             =  78.94   13   2   66.80( 331)    0   1  |    0   1  |   79.17   91 |   79.01   91 |   77.82   99 |   76.99  102  PAC-12
  94  Davidson                =  78.70   11   2   68.47( 296)    0   0  |    0   0  |   78.78   94 |   78.64   95 |   78.43   94 |   78.24   91  A10
  95  Georgetown              =  78.67    9   4   67.41( 318)    0   2  |    0   2  |   78.72   95 |   78.71   94 |   78.40   95 |   79.04   82  BIG EAST
  96  Clemson                 =  78.58    6   7   74.75(  85)    0   1  |    0   4  |   78.45   96 |   78.49   96 |   79.25   90 |   78.27   89  ACC
  97  George Mason            =  78.34   10   2   64.16( 363)    0   0  |    0   0  |   78.38   97 |   78.34   97 |   78.16   97 |   77.47   97  A10
  98  UC Santa Barbara        =  78.13    8   1   67.19( 324)    0   0  |    0   0  |   78.30   98 |   78.26   98 |   77.16  102 |   76.64  104  BIG WEST
  99  Akron                   =  77.92    6   3   69.23( 272)    0   0  |    0   0  |   77.82   99 |   77.83   99 |   78.49   91 |   76.98  103  MAC
 100  Boston College          =  77.73   10   3   66.44( 338)    0   0  |    0   1  |   77.82  100 |   77.78  100 |   77.29  101 |   76.46  107  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 101  Colorado State          =  77.48    9   5   74.05( 102)    0   1  |    0   1  |   77.40  101 |   77.60  101 |   77.60  100 |   78.45   88  PAC-12
 102  McNeese                 =  77.42    8   2   70.33( 228)    0   0  |    0   0  |   77.34  103 |   77.36  103 |   77.84   98 |   80.15   72  SOUTHLAND
 103  Wright State            =  77.17    7   4   70.61( 218)    0   0  |    0   0  |   77.38  102 |   77.42  102 |   75.81  110 |   74.31  129  HORIZON
 104  Sam Houston             =  77.09    5   6   80.01(  19)    0   1  |    0   2  |   77.21  104 |   77.00  106 |   76.74  106 |   76.00  111  CUSA
 105  Illinois State          =  77.03    5   6   73.68( 110)    0   0  |    0   3  |   77.00  105 |   77.11  104 |   77.01  104 |   74.64  125  MVC
 106  UC Irvine               =  76.94    7   3   72.80( 143)    0   0  |    0   0  |   76.90  106 |   77.00  105 |   77.03  103 |   77.12  100  BIG WEST
 107  UNLV                    =  76.46    6   6   76.87(  39)    0   1  |    0   4  |   76.49  107 |   76.44  107 |   76.39  108 |   76.16  110  MOUNTAIN WEST
 108  Miami (OH)              =  76.44    8   2   69.36( 267)    0   0  |    0   0  |   76.45  108 |   76.44  108 |   76.40  107 |   78.74   84  MAC
 109  UNC Wilmington          =  76.30   10   1   68.29( 303)    0   0  |    0   0  |   76.27  110 |   76.32  109 |   76.38  109 |   78.13   92  CAA
 110  Dayton                  =  76.25    6   7   71.03( 201)    0   0  |    0   1  |   76.09  111 |   76.31  110 |   76.84  105 |   74.13  132  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 111  Western Kentucky        =  76.19    6   4   73.87( 104)    0   1  |    0   1  |   76.38  109 |   76.18  111 |   75.38  113 |   74.72  124  CUSA
 112  Kansas State            =  75.64    6   6   75.52(  67)    0   2  |    1   3  |   75.69  112 |   75.43  114 |   75.78  112 |   76.59  105  BIG 12
 113  Penn State              =  75.43    9   4   67.69( 312)    0   2  |    0   2  |   75.57  114 |   75.51  113 |   74.67  121 |   76.25  108  BIG TEN
 114  Montana State           =  75.36    4   6   77.44(  37)    0   2  |    0   3  |   75.37  115 |   75.57  112 |   74.91  116 |   73.02  147  BIG SKY
 115  Rhode Island            =  75.23    9   2   65.57( 352)    0   0  |    0   0  |   75.36  116 |   75.19  115 |   74.76  118 |   75.52  116  A10
 116  Saint Joseph's          =  75.13    9   2   65.58( 351)    0   0  |    0   0  |   75.12  117 |   75.12  116 |   75.24  114 |   77.05  101  A10
 117  Tennessee Tech          =  75.08    8   3   71.74( 177)    0   2  |    0   2  |   75.60  113 |   74.32  122 |   74.26  126 |   71.59  164  SOCON
 118  Charlotte               =  75.04   10   2   69.67( 250)    0   0  |    0   0  |   75.11  118 |   75.11  117 |   74.59  122 |   77.34   98  AMERICAN
 119  Belmont                 =  74.83    7   4   71.10( 199)    0   0  |    0   0  |   74.67  120 |   74.66  120 |   75.79  111 |   77.28   99  MVC
 120  Stephen F. Austin       =  74.71    6   4   70.75( 213)    0   0  |    0   1  |   74.66  121 |   74.66  119 |   75.00  115 |   75.83  115  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 121  St. Bonaventure         =  74.71    9   4   66.90( 330)    0   0  |    0   0  |   74.85  119 |   74.79  118 |   73.94  130 |   74.20  131  A10
 122  Arkansas State          =  74.34   10   3   66.41( 339)    0   0  |    0   1  |   74.17  124 |   74.49  121 |   74.78  117 |   75.19  117  SUN BELT
 123  Kennesaw State          =  74.24    7   3   69.18( 275)    0   0  |    0   1  |   74.24  123 |   74.00  127 |   74.71  119 |   74.74  123  CUSA
 124  San Francisco           =  74.11    8   5   70.77( 212)    0   0  |    0   0  |   74.02  128 |   74.01  126 |   74.70  120 |   74.83  120  WCC
 125  Pacific                 =  74.11    7   5   69.43( 262)    0   0  |    0   0  |   74.06  127 |   74.09  125 |   74.34  123 |   73.91  136  WCC
 126  James Madison           =  74.08    8   4   69.56( 256)    0   0  |    0   1  |   74.24  122 |   73.94  128 |   73.64  134 |   72.69  150  SUN BELT
 127  Northwestern            =  74.07    6   7   74.54(  91)    0   2  |    0   3  |   74.00  129 |   74.10  124 |   74.34  124 |   76.18  109  BIG TEN
 128  App State               =  74.06    7   4   74.20(  97)    0   0  |    0   2  |   74.14  125 |   74.10  123 |   73.70  132 |   74.80  121  SUN BELT
 129  Cal State Fullerton     =  73.92    6   4   72.97( 135)    0   2  |    0   3  |   74.06  126 |   73.71  132 |   73.69  133 |   73.68  137  BIG WEST
 130  St. Thomas              =  73.91    7   7   68.77( 290)    0   0  |    0   1  |   73.89  131 |   73.76  130 |   74.26  125 |   71.22  171  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 131  Towson                  =  73.80    6   5   70.55( 224)    0   0  |    0   0  |   73.84  132 |   73.49  134 |   74.17  127 |   72.30  156  CAA
 132  San Diego               =  73.78    8   4   71.78( 174)    0   0  |    0   1  |   73.94  130 |   73.83  129 |   73.02  138 |   74.04  134  WCC
 133  Liberty                 =  73.67    6   4   71.60( 182)    0   0  |    0   0  |   73.63  134 |   73.63  133 |   73.93  131 |   74.58  126  CUSA
 134  Furman                  =  73.65    9   2   67.10( 327)    0   0  |    0   0  |   73.71  133 |   73.73  131 |   73.23  136 |   74.28  130  SOCON
 135  Southern Illinois       =  73.54    6   5   68.49( 294)    0   0  |    0   0  |   73.47  135 |   73.45  135 |   73.98  129 |   71.98  160  MVC
 136  Portland State          =  73.36    5   5   76.69(  40)    0   0  |    0   1  |   73.31  137 |   73.43  136 |   73.42  135 |   73.99  135  BIG SKY
 137  Loyola Chicago          =  73.30    7   5   71.34( 193)    0   0  |    0   0  |   73.38  136 |   73.42  137 |   72.70  142 |   71.31  169  A10
 138  Hawai'i                 =  73.26    5   4   69.37( 266)    0   0  |    0   0  |   73.10  140 |   73.22  138 |   74.03  128 |   73.47  138  MOUNTAIN WEST
 139  Richmond                =  73.16    7   5   70.52( 225)    0   0  |    0   0  |   73.31  138 |   73.09  141 |   72.66  144 |   73.20  142  A10
 140  Central Arkansas        =  73.12    6   4   78.74(  29)    0   2  |    0   4  |   73.22  139 |   73.13  139 |   72.64  146 |   75.86  114  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 141  Fordham                 =  73.01   10   2   65.19( 355)    0   1  |    0   1  |   73.01  142 |   73.11  140 |   72.83  139 |   75.93  113  A10
 142  Washington State        =  72.91    4   9   76.31(  45)    0   1  |    0   2  |   72.90  143 |   73.05  142 |   72.64  145 |   71.07  176  PAC-12
 143  Old Dominion            =  72.90    8   4   70.27( 231)    0   1  |    0   1  |   73.06  141 |   72.84  144 |   72.27  152 |   72.56  153  SUN BELT
 144  UIC                     =  72.78    7   4   66.40( 340)    0   0  |    0   1  |   72.73  145 |   72.71  145 |   73.13  137 |   74.10  133  MVC
 145  Marshall                =  72.74    6   6   69.32( 268)    0   0  |    0   1  |   72.86  144 |   72.85  143 |   72.02  160 |   69.90  200  SUN BELT
 146  North Texas             =  72.56    7   5   69.63( 253)    0   0  |    0   0  |   72.59  146 |   72.61  146 |   72.32  151 |   72.95  148  AMERICAN
 147  Utah Valley             =  72.55    5   5   72.64( 149)    0   0  |    0   0  |   72.53  147 |   72.54  147 |   72.67  143 |   75.09  118  BIG WEST
 148  Siena                   =  72.39   10   4   69.83( 247)    0   1  |    0   1  |   72.37  149 |   72.46  149 |   72.35  150 |   74.78  122  METRO
 149  William & Mary          =  72.39    5   5   74.62(  89)    0   2  |    0   2  |   72.31  151 |   72.52  148 |   72.48  149 |   73.46  139  CAA
 150  Rice                    =  72.34    7   4   71.49( 189)    0   0  |    0   0  |   72.38  148 |   72.33  151 |   72.15  158 |   72.56  154  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 151  Valparaiso              =  72.30    6   4   68.78( 289)    0   0  |    1   0  |   72.34  150 |   72.26  152 |   72.22  154 |   73.18  144  MVC
 152  Pennsylvania            =  72.23    7   4   68.69( 292)    0   1  |    0   1  |   72.18  152 |   72.19  153 |   72.51  147 |   73.44  140  IVY
 153  Yale                    =  72.03    5   6   73.82( 107)    0   0  |    0   1  |   71.89  153 |   71.94  154 |   72.76  141 |   74.39  127  IVY
 154  Kent State              =  72.01    7   3   70.03( 239)    0   0  |    0   0  |   71.75  155 |   72.35  150 |   72.50  148 |   74.32  128  MAC
 155  Utah                    =  71.80    6   6   69.45( 261)    0   0  |    0   1  |   71.74  156 |   71.75  155 |   72.17  156 |   72.62  152  BIG 12
 156  Tennessee State         =  71.78    4   4   73.53( 114)    0   0  |    0   3  |   71.76  154 |   71.74  156 |   71.97  162 |   70.81  182  OVC
 157  Temple                  =  71.61    6   6   70.87( 209)    0   0  |    0   0  |   71.43  160 |   71.67  158 |   72.26  153 |   72.03  159  AMERICAN
 158  Florida Atlantic        =  71.58    5   6   73.20( 127)    0   0  |    0   0  |   71.60  157 |   71.60  159 |   71.42  167 |   73.08  145  AMERICAN
 159  Campbell                =  71.57    6   7   73.92( 103)    0   1  |    0   2  |   71.47  158 |   71.53  160 |   72.05  159 |   71.46  166  CAA
 160  UT Rio Grande Valley    =  71.52    5   5   72.63( 151)    0   0  |    0   0  |   71.40  163 |   71.44  161 |   72.19  155 |   73.18  143  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 161  Stony Brook             =  71.45    7   3   66.09( 342)    0   0  |    0   1  |   71.44  159 |   71.43  162 |   71.57  165 |   71.15  174  CAA
 162  Cornell                 =  71.45    5   4   67.61( 313)    0   0  |    0   1  |   71.40  162 |   71.29  164 |   71.98  161 |   71.22  172  IVY
 163  Northern Iowa           =  71.43    3   8   75.52(  68)    0   2  |    0   2  |   71.13  166 |   71.38  163 |   72.80  140 |   72.66  151  MVC
 164  Hofstra                 =  71.39    3   8   74.58(  90)    0   1  |    0   3  |   71.09  170 |   71.67  157 |   72.15  157 |   70.86  181  CAA
 165  UT Martin               =  71.20    5   6   72.13( 164)    0   0  |    0   0  |   71.40  161 |   71.18  167 |   70.36  187 |   69.62  206  OVC
 166  Charleston              =  71.20    5   5   71.40( 191)    0   0  |    0   0  |   71.19  165 |   71.23  165 |   71.15  169 |   71.93  161  CAA
 167  South Dakota State      =  71.18    7   4   67.88( 308)    0   0  |    0   0  |   71.22  164 |   71.20  166 |   70.97  175 |   71.49  165  SUMMIT
 168  Idaho                   =  71.14    2   7   73.24( 124)    0   0  |    0   0  |   71.00  171 |   71.06  169 |   71.83  163 |   68.64  221  BIG SKY
 169  Florida International   =  71.13    7   4   68.91( 287)    0   0  |    0   0  |   71.11  167 |   70.94  172 |   71.57  166 |   72.35  155  CUSA
 170  San José State          =  71.12    7   5   68.32( 301)    0   0  |    0   0  |   71.10  169 |   71.13  168 |   71.19  168 |   71.06  177  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 171  Middle Tennessee        =  71.04    6   5   72.87( 140)    0   1  |    0   2  |   70.96  172 |   70.89  175 |   71.69  164 |   73.20  141  CUSA
 172  Toledo                  =  70.96    6   6   71.92( 171)    0   1  |    0   1  |   70.90  174 |   71.05  170 |   71.04  174 |   72.79  149  MAC
 173  Georgia Tech            =  70.95    7   6   66.55( 334)    0   1  |    0   2  |   70.89  175 |   71.01  171 |   71.10  170 |   71.10  175  ACC
 174  Texas A&M-Corpus Christ =  70.95    4   6   75.74(  59)    0   0  |    0   0  |   70.93  173 |   70.93  173 |   71.07  173 |   70.99  180  SOUTHLAND
 175  Columbia                =  70.91    8   4   64.82( 359)    0   1  |    0   1  |   71.10  168 |   70.57  183 |   70.67  183 |   71.63  163  IVY
 176  Duquesne                =  70.88    7   5   63.62( 365)    0   0  |    0   0  |   70.86  176 |   70.93  174 |   70.90  177 |   70.48  185  A10
 177  Drake                   =  70.84    6   6   69.42( 263)    0   1  |    0   1  |   70.78  177 |   70.85  177 |   71.07  172 |   70.26  194  MVC
 178  Boston University       =  70.72    8   4   69.00( 285)    0   0  |    0   0  |   70.75  178 |   70.62  180 |   70.78  179 |   71.02  179  PATRIOT
 179  Bowling Green           =  70.72    5   6   69.63( 252)    0   1  |    0   1  |   70.60  182 |   70.86  176 |   70.94  176 |   70.41  189  MAC
 180  Delaware                =  70.62    6   5   72.30( 161)    0   1  |    0   1  |   70.72  179 |   70.65  178 |   70.15  190 |   70.01  199  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 181  Louisiana Tech          =  70.59    7   5   70.10( 237)    0   1  |    0   1  |   70.56  183 |   70.59  182 |   70.69  181 |   72.26  157  SUN BELT
 182  Colgate                 =  70.53    5   6   74.64(  88)    0   1  |    0   2  |   70.70  180 |   70.05  194 |   70.69  182 |   70.30  192  PATRIOT
 183  UTEP                    =  70.49    7   3   66.50( 335)    0   0  |    0   0  |   70.55  184 |   70.62  181 |   70.01  192 |   70.34  191  MOUNTAIN WEST
 184  Princeton               =  70.49    6   5   72.03( 166)    0   0  |    0   0  |   70.54  185 |   70.55  184 |   70.12  191 |   70.38  190  IVY
 185  Ohio                    =  70.44    7   3   68.30( 302)    0   0  |    0   1  |   70.49  186 |   70.45  186 |   70.19  189 |   71.86  162  MAC
 186  Lamar                   =  70.35    4   6   68.35( 299)    0   0  |    0   0  |   70.61  181 |   70.10  191 |   69.72  197 |   66.99  246  SOUTHLAND
 187  Pepperdine              =  70.33    7   4   68.47( 297)    0   0  |    0   0  |   70.41  188 |   70.33  187 |   69.99  193 |   69.71  205  WCC
 188  Western Michigan        =  70.32    6   3   68.68( 293)    0   0  |    0   0  |   70.46  187 |   70.55  185 |   69.32  203 |   69.89  201  MAC
 189  Queens University       =  70.31    8   7   74.19(  98)    0   3  |    0   5  |   70.06  194 |   70.63  179 |   70.81  178 |   73.06  146  ATLANTIC SUN
 190  East Tennessee State    =  70.30    7   5   67.58( 315)    0   0  |    0   1  |   70.27  190 |   70.29  188 |   70.46  185 |   71.44  167  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 191  Eastern Michigan        =  70.30    6   5   70.62( 217)    0   0  |    0   1  |   70.35  189 |   70.17  189 |   70.32  188 |   70.44  187  MAC
 192  UAB                     =  70.17    5   7   69.93( 243)    0   0  |    0   0  |   70.12  191 |   70.05  193 |   70.58  184 |   71.24  170  AMERICAN
 193  New Mexico State        =  70.17    2   8   76.11(  53)    0   1  |    0   3  |   70.07  193 |   70.07  192 |   70.74  180 |   67.91  229  CUSA
 194  Cal State Northridge    =  70.14    4   5   70.88( 208)    0   0  |    0   0  |   70.09  192 |   70.12  190 |   70.37  186 |   70.42  188  BIG WEST
 195  UC Davis                =  70.02    7   4   64.39( 362)    0   0  |    0   0  |   69.78  197 |   69.99  196 |   71.07  171 |   70.09  196  MOUNTAIN WEST
 196  Massachusetts           =  69.95    6   5   68.27( 304)    0   0  |    0   0  |   69.97  195 |   70.01  195 |   69.73  196 |   70.07  197  MAC
 197  Loyola Marymount        =  69.78    5   8   69.18( 274)    0   0  |    0   0  |   69.81  196 |   69.74  199 |   69.71  199 |   69.05  217  WCC
 198  Bethune-Cookman         =  69.70    1  10   84.27(   6)    0   2  |    0   5  |   69.77  198 |   69.74  198 |   69.33  202 |   65.71  267  SWAC
 199  Fresno State            =  69.68    7   5   66.90( 329)    0   0  |    0   0  |   69.51  202 |   69.96  197 |   69.88  194 |   72.08  158  PAC-12
 200  Mercer                  =  69.67    5   7   76.21(  48)    0   1  |    0   1  |   69.64  200 |   69.65  200 |   69.86  195 |   71.38  168  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 201  Florida Gulf Coast      =  69.60    4   7   71.56( 184)    0   0  |    0   0  |   69.67  199 |   69.47  201 |   69.50  200 |   66.89  249  ATLANTIC SUN
 202  Northern Illinois       =  69.36    8   4   70.59( 220)    0   0  |    0   1  |   69.59  201 |   69.40  202 |   68.26  217 |   69.16  211  HORIZON
 203  Houston Christian       =  69.35    7   3   63.90( 364)    0   0  |    0   0  |   69.35  203 |   69.36  203 |   69.31  204 |   67.99  225  SOUTHLAND
 204  American University     =  69.23    6   6   72.27( 162)    0   0  |    0   1  |   69.31  204 |   69.17  204 |   69.01  209 |   69.16  210  PATRIOT
 205  Buffalo                 =  69.12    3   7   72.87( 138)    0   0  |    0   0  |   69.05  205 |   69.07  205 |   69.49  201 |   67.92  228  MAC
 206  Denver                  =  68.83    4   9   73.30( 121)    0   1  |    0   1  |   68.90  206 |   68.78  208 |   68.67  211 |   66.93  248  WCC
 207  Eastern Washington      =  68.72    2   8   78.67(  30)    0   0  |    0   0  |   68.49  209 |   68.96  207 |   69.26  205 |   69.85  203  BIG SKY
 208  Merrimack               =  68.67    4   8   71.03( 202)    0   2  |    0   2  |   68.59  208 |   68.56  209 |   69.18  207 |   67.43  237  METRO
 209  UT Arlington            =  68.56    4   6   72.34( 157)    0   0  |    0   1  |   68.44  210 |   69.05  206 |   68.19  219 |   70.50  184  UAC
 210  Elon                    =  68.55    5   6   72.79( 144)    0   0  |    0   1  |   68.68  207 |   68.56  210 |   68.00  223 |   69.22  208  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 211  UC San Diego            =  68.30    3   6   72.45( 154)    0   1  |    0   1  |   68.11  215 |   68.26  213 |   69.16  208 |   70.51  183  BIG WEST
 212  Green Bay               =  68.28    4   7   72.43( 155)    0   0  |    0   1  |   68.22  211 |   68.40  211 |   68.33  214 |   67.92  227  HORIZON
 213  Portland                =  68.24    4   8   72.56( 152)    0   0  |    0   0  |   68.19  212 |   68.26  214 |   68.44  212 |   68.73  220  WCC
 214  Tulane                  =  68.20    6   6   65.90( 345)    0   0  |    0   0  |   68.18  213 |   68.12  216 |   68.40  213 |   67.23  242  AMERICAN
 215  Samford                 =  68.17    4   5   71.01( 203)    0   0  |    0   0  |   68.16  214 |   68.16  215 |   68.24  218 |   69.07  216  SOCON
 216  Cal Poly                =  68.07    2   7   78.36(  32)    0   1  |    0   1  |   68.06  216 |   68.09  217 |   68.05  220 |   67.83  230  BIG WEST
 217  Howard                  =  68.03    6   7   68.48( 295)    0   0  |    0   0  |   67.93  217 |   68.34  212 |   67.89  225 |   69.04  218  MEAC
 218  North Dakota State      =  68.03    3  11   74.45(  92)    0   0  |    0   1  |   67.82  221 |   67.90  220 |   69.20  206 |   67.68  232  SUMMIT
 219  Northeastern            =  67.84    5   8   73.66( 111)    0   1  |    0   1  |   67.89  219 |   67.81  222 |   67.67  230 |   67.38  238  CAA
 220  Georgia State           =  67.83    4   9   69.38( 265)    0   0  |    0   0  |   67.89  220 |   67.92  218 |   67.42  236 |   62.95  310  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 221  Youngstown State        =  67.82    5   6   74.79(  83)    0   1  |    0   3  |   67.74  222 |   67.88  221 |   68.03  222 |   71.03  178  HORIZON
 222  Northern Arizona        =  67.78    2   7   80.47(  17)    0   2  |    0   3  |   67.90  218 |   67.81  223 |   67.18  240 |   65.06  282  BIG SKY
 223  Utah Tech               =  67.72    4   7   75.93(  57)    0   1  |    0   1  |   67.61  225 |   67.68  226 |   68.30  216 |   69.89  202  BIG SKY
 224  Oral Roberts            =  67.65    4   6   75.72(  60)    0   0  |    0   3  |   67.71  223 |   67.74  225 |   67.26  239 |   67.76  231  SUMMIT
 225  Montana                 =  67.63    3   7   76.14(  52)    0   1  |    0   1  |   67.46  228 |   67.92  219 |   67.83  226 |   69.13  212  BIG SKY
 226  Long Beach State        =  67.62    4   7   75.54(  66)    0   1  |    0   1  |   67.60  226 |   67.60  227 |   67.75  227 |   69.35  207  BIG WEST
 227  Vermont                 =  67.58    4  10   70.15( 235)    0   1  |    0   1  |   67.61  224 |   67.12  235 |   68.33  215 |   64.98  284  AM. EAST
 228  California Baptist      =  67.58    5   6   69.25( 271)    0   0  |    0   0  |   67.01  237 |   67.75  224 |   69.72  198 |   71.19  173  BIG WEST
 229  Austin Peay             =  67.52    1   8   74.82(  81)    0   0  |    0   0  |   67.49  227 |   67.52  228 |   67.62  231 |   66.49  257  UAC
 230  Northern Colorado       =  67.41    3   7   74.06( 101)    0   1  |    0   1  |   67.12  233 |   67.28  231 |   68.94  210 |   70.28  193  BIG SKY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 231  Jacksonville State      =  67.33    5   6   69.28( 269)    0   1  |    0   1  |   67.25  231 |   67.31  230 |   67.72  229 |   69.11  214  CUSA
 232  Cal State Bakersfield   =  67.29    5   4   69.51( 259)    0   0  |    0   0  |   67.41  229 |   67.40  229 |   66.58  251 |   65.72  266  BIG WEST
 233  Evansville              =  67.22    5   5   69.39( 264)    0   0  |    0   0  |   67.31  230 |   67.20  233 |   66.89  243 |   67.13  243  MVC
 234  La Salle                =  67.21    6   5   69.10( 281)    0   1  |    0   1  |   67.14  232 |   67.16  234 |   67.62  232 |   70.26  195  A10
 235  Harvard                 =  67.19    1   9   71.33( 195)    0   1  |    0   1  |   67.11  234 |   67.10  237 |   67.72  228 |   65.10  281  IVY
 236  Drexel                  =  67.08    6   6   69.07( 283)    0   1  |    0   1  |   67.07  235 |   67.09  238 |   67.07  241 |   69.75  204  CAA
 237  Western Carolina        =  67.07    2   7   78.13(  34)    0   1  |    0   1  |   67.05  236 |   67.24  232 |   66.83  244 |   66.89  250  SOCON
 238  Northwestern State      =  66.99    3   7   76.64(  42)    0   0  |    0   2  |   66.93  239 |   66.94  240 |   67.30  238 |   66.47  259  SOUTHLAND
 239  Bradley                 =  66.92    2   8   69.53( 258)    0   0  |    0   0  |   66.75  244 |   66.73  244 |   68.04  221 |   67.58  233  MVC
 240  Presbyterian            =  66.90    4   7   72.96( 136)    0   0  |    0   1  |   66.81  241 |   66.72  245 |   67.62  233 |   67.37  239  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 241  Dartmouth               =  66.89    4   6   67.38( 319)    0   0  |    0   0  |   66.80  242 |   66.84  242 |   67.41  237 |   64.94  286  IVY
 242  Coastal Carolina        =  66.89    6   6   70.65( 216)    0   1  |    0   2  |   66.53  247 |   67.11  236 |   67.98  224 |   69.11  213  SUN BELT
 243  Iona                    =  66.89    6   8   68.17( 305)    0   1  |    0   2  |   66.80  243 |   66.79  243 |   67.45  235 |   66.77  251  METRO
 244  Radford                 =  66.84    3   8   75.36(  72)    0   0  |    0   1  |   66.92  240 |   66.97  239 |   66.24  257 |   66.70  254  BIG SOUTH
 245  Chattanooga             =  66.76    5   5   66.03( 343)    0   0  |    0   1  |   66.94  238 |   66.93  241 |   65.71  267 |   65.52  272  SOCON
 246  Bellarmine              =  66.65    6   7   72.97( 134)    0   2  |    0   2  |   66.62  245 |   66.65  246 |   66.82  245 |   68.62  222  ATLANTIC SUN
 247  Troy                    =  66.64    4   8   69.58( 255)    0   0  |    0   1  |   66.58  246 |   66.60  248 |   66.98  242 |   68.04  224  SUN BELT
 248  Oakland                 =  66.58    1  12   83.73(   8)    0   2  |    0   5  |   66.32  250 |   66.62  247 |   67.61  234 |   67.44  236  HORIZON
 249  Charleston Southern     =  66.48    4   7   69.17( 276)    0   0  |    0   0  |   66.44  248 |   66.46  251 |   66.73  248 |   66.35  260  BIG SOUTH
 250  UC Riverside            =  66.36    2   7   72.63( 150)    0   0  |    0   0  |   66.36  249 |   66.44  252 |   66.21  258 |   65.44  274  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 251  Tarleton State          =  66.35    4   5   71.72( 178)    0   0  |    0   1  |   66.24  252 |   66.58  249 |   66.42  254 |   69.20  209  UAC
 252  Sacramento State        =  66.20    1   7   74.83(  80)    0   0  |    0   0  |   66.26  251 |   65.79  262 |   66.74  247 |   64.80  289  BIG WEST
 253  Abilene Christian       =  66.20    3   6   71.12( 198)    0   0  |    0   0  |   66.14  254 |   66.13  254 |   66.61  250 |   66.65  255  UAC
 254  Monmouth                =  66.18    1  12   75.51(  69)    0   1  |    0   2  |   66.15  253 |   66.21  253 |   66.28  256 |   64.81  288  CAA
 255  Missouri State          =  66.18    2   6   71.53( 186)    0   1  |    0   1  |   65.91  257 |   66.47  250 |   66.81  246 |   67.27  240  CUSA
 256  South Dakota            =  66.09    5   8   67.87( 309)    0   1  |    0   1  |   66.00  256 |   66.07  255 |   66.54  253 |   65.55  271  SUMMIT
 257  Longwood                =  66.07    6   6   67.45( 317)    0   0  |    0   0  |   66.05  255 |   66.06  256 |   66.18  261 |   67.08  244  BIG SOUTH
 258  Wofford                 =  66.00    4   7   71.60( 181)    0   0  |    0   1  |   65.85  258 |   66.01  257 |   66.65  249 |   67.55  234  SOCON
 259  Indiana State           =  65.85    3   8   69.93( 244)    0   0  |    0   1  |   65.78  260 |   65.77  263 |   66.28  255 |   65.64  269  MVC
 260  UMass Lowell            =  65.68    6   7   69.53( 257)    0   0  |    0   1  |   65.83  259 |   65.96  258 |   64.52  281 |   65.73  265  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 261  North Dakota            =  65.65    6   7   70.70( 215)    0   0  |    0   1  |   65.58  262 |   65.70  264 |   65.88  264 |   68.08  223  SUMMIT
 262  Lipscomb                =  65.63    3  10   73.43( 119)    0   0  |    0   4  |   65.61  261 |   65.61  266 |   65.73  265 |   65.60  270  ATLANTIC SUN
 263  Omaha                   =  65.56    3   8   74.69(  86)    0   3  |    0   3  |   65.33  265 |   65.82  261 |   66.01  262 |   66.02  263  SUMMIT
 264  South Alabama           =  65.48    6   7   69.17( 277)    0   0  |    0   1  |   65.43  264 |   65.83  260 |   65.07  272 |   69.08  215  SUN BELT
 265  Milwaukee               =  65.48    1  11   78.34(  33)    0   1  |    0   3  |   65.51  263 |   65.62  265 |   65.07  271 |   63.35  304  HORIZON
 266  Fairfield               =  65.36    7   4   65.13( 357)    0   0  |    0   0  |   65.13  266 |   65.43  267 |   66.18  260 |   69.04  219  METRO
 267  Northern Kentucky       =  65.32    6   6   69.14( 278)    0   0  |    0   2  |   64.77  275 |   65.92  259 |   66.54  252 |   70.06  198  HORIZON
 268  SE Louisiana            =  65.21    6   7   76.40(  44)    0   1  |    0   3  |   65.05  267 |   65.24  268 |   65.88  263 |   70.46  186  SOUTHLAND
 269  Winthrop                =  65.12    1  11   72.66( 147)    0   2  |    0   2  |   64.92  270 |   65.02  270 |   66.18  259 |   63.96  298  BIG SOUTH
 270  SIU Edwardsville        =  65.07    3   7   70.44( 227)    0   1  |    0   1  |   65.03  268 |   64.87  275 |   65.62  268 |   64.99  283  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 271  East Carolina           =  64.95    4   8   66.48( 336)    0   0  |    0   0  |   64.99  269 |   64.98  271 |   64.76  276 |   64.23  293  AMERICAN
 272  Southern Miss           =  64.91    4   8   70.98( 204)    0   1  |    0   1  |   64.88  272 |   65.04  269 |   64.81  274 |   67.02  245  SUN BELT
 273  IU Indianapolis         =  64.87    5   6   69.10( 280)    0   0  |    0   0  |   64.89  271 |   64.91  274 |   64.72  277 |   65.32  278  HORIZON
 274  Marist                  =  64.85    3   7   67.13( 326)    0   0  |    0   1  |   64.72  277 |   64.69  277 |   65.72  266 |   65.33  277  METRO
 275  Lindenwood              =  64.81    2   8   71.77( 175)    0   1  |    0   2  |   64.85  273 |   64.43  280 |   65.39  269 |   63.42  303  OVC
 276  Long Island University  =  64.81    2  11   75.95(  56)    0   0  |    0   1  |   64.73  276 |   64.69  278 |   65.37  270 |   65.88  264  NEC
 277  Central Michigan        =  64.80    3   7   73.65( 112)    0   0  |    0   0  |   64.83  274 |   64.95  273 |   64.40  284 |   66.65  256  MAC
 278  Idaho State             =  64.69    2   9   75.72(  62)    0   1  |    0   1  |   64.59  280 |   64.97  272 |   64.59  279 |   65.40  275  BIG SKY
 279  Georgia Southern        =  64.69    4  10   69.49( 260)    0   0  |    0   0  |   64.60  279 |   64.79  276 |   64.86  273 |   65.39  276  SUN BELT
 280  Little Rock             =  64.65    3   8   71.77( 176)    0   0  |    0   0  |   64.64  278 |   64.65  279 |   64.71  278 |   63.34  305  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 281  North Carolina A&T      =  64.41    4   5   65.60( 350)    0   0  |    0   0  |   64.51  281 |   64.25  283 |   64.31  286 |   64.56  291  CAA
 282  Grambling               =  64.36    4   6   73.49( 117)    0   2  |    0   3  |   64.39  283 |   64.36  281 |   64.20  289 |   66.19  261  SWAC
 283  North Florida           =  64.34    6   5   70.28( 230)    0   2  |    0   2  |   64.41  282 |   63.92  288 |   64.81  275 |   66.73  253  ATLANTIC SUN
 284  Louisiana               =  64.31    2   8   71.52( 187)    0   0  |    0   1  |   64.31  284 |   64.25  282 |   64.43  283 |   61.81  323  SUN BELT
 285  UNC Greensboro          =  64.10    2   9   73.35( 120)    0   0  |    0   1  |   64.08  286 |   64.10  285 |   64.15  290 |   61.83  322  SOCON
 286  Kansas City             =  64.09    6   7   66.61( 333)    0   0  |    0   1  |   64.24  285 |   64.19  284 |   63.22  307 |   61.93  321  SUMMIT
 287  Jacksonville            =  63.89    1  10   81.34(  14)    0   2  |    0   3  |   63.87  288 |   63.93  287 |   63.87  292 |   61.94  320  ATLANTIC SUN
 288  Southeast Missouri Stat =  63.85    3   8   73.29( 122)    0   0  |    0   1  |   63.78  289 |   63.72  291 |   64.39  285 |   65.70  268  OVC
 289  Eastern Kentucky        =  63.72    2   7   72.03( 168)    0   0  |    0   1  |   63.92  287 |   63.33  294 |   63.59  295 |   63.86  300  UAC
 290  LSU New Orleans         =  63.63    1   9   72.87( 139)    0   3  |    0   3  |   63.48  292 |   63.46  293 |   64.57  280 |   64.07  296  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 291  Lafayette               =  63.60    3   8   69.94( 242)    0   0  |    0   1  |   63.65  290 |   63.62  292 |   63.35  301 |   61.77  324  PATRIOT
 292  UNC Asheville           =  63.48    3   9   70.81( 211)    0   0  |    0   0  |   63.23  294 |   64.00  286 |   63.62  294 |   64.62  290  BIG SOUTH
 293  Robert Morris           =  63.45    2  10   72.31( 159)    0   0  |    0   1  |   63.13  298 |   63.76  290 |   64.27  288 |   65.47  273  HORIZON
 294  Lehigh                  =  63.37    4   6   67.33( 321)    0   0  |    0   1  |   63.61  291 |   62.79  303 |   63.44  296 |   64.44  292  PATRIOT
 295  Quinnipiac              =  63.33    3   8   69.84( 246)    0   2  |    0   2  |   63.07  300 |   63.91  289 |   63.38  299 |   65.20  280  METRO
 296  East Texas A&M          =  63.32    3   8   75.90(  58)    0   0  |    0   0  |   63.47  293 |   63.20  295 |   62.90  310 |   66.75  252  SOUTHLAND
 297  Weber State             =  63.29    3   9   75.50(  70)    0   2  |    0   2  |   63.12  299 |   63.14  297 |   64.30  287 |   67.94  226  BIG SKY
 298  Ball State              =  63.21    2   8   72.35( 156)    0   0  |    0   1  |   63.21  295 |   63.17  296 |   63.30  304 |   63.13  307  MAC
 299  Morehead State          =  63.13    4   8   70.92( 206)    0   0  |    0   2  |   63.13  297 |   62.42  310 |   64.46  282 |   64.84  287  OVC
 300  Air Force               =  63.12    6   5   65.17( 356)    0   0  |    0   0  |   63.15  296 |   62.91  299 |   63.36  300 |   64.19  294  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 301  Purdue Fort Wayne       =  63.02    4   6   67.32( 322)    0   0  |    0   0  |   62.93  301 |   63.07  298 |   63.32  302 |   66.06  262  HORIZON
 302  Brown                   =  62.97    3   8   65.90( 344)    0   0  |    0   0  |   62.91  303 |   62.86  301 |   63.42  297 |   61.72  327  IVY
 303  Prairie View A&M        =  62.87    0   8   83.56(   9)    0   1  |    0   4  |   62.91  302 |   62.88  300 |   62.71  313 |   61.52  330  SWAC
 304  Incarnate Word          =  62.77    0  12   78.99(  26)    0   2  |    0   3  |   62.64  304 |   62.59  305 |   63.67  293 |   61.36  336  SOUTHLAND
 305  Mercyhurst              =  62.73    5   8   74.76(  84)    0   1  |    0   3  |   62.63  305 |   62.59  306 |   63.40  298 |   66.95  247  NEC
 306  UMBC                    =  62.71    4   8   70.95( 205)    0   0  |    0   2  |   62.52  307 |   62.47  308 |   63.96  291 |   66.48  258  AM. EAST
 307  Southern Utah           =  62.70    0  10   76.21(  49)    0   1  |    0   1  |   62.58  306 |   62.64  304 |   63.30  305 |   61.35  337  BIG SKY
 308  Stetson                 =  62.50    1   9   84.24(   7)    0   2  |    0   4  |   62.48  309 |   62.46  309 |   62.63  314 |   63.04  309  ATLANTIC SUN
 309  Bryant                  =  62.43    4   8   71.57( 183)    0   0  |    0   1  |   62.49  308 |   62.51  307 |   62.03  317 |   62.84  312  AM. EAST
 310  Fairleigh Dickinson     =  62.41    6   5   72.70( 146)    0   2  |    0   2  |   62.18  311 |   62.79  302 |   62.71  312 |   67.48  235  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 311  Wagner                  =  62.32    1   9   84.50(   4)    0   3  |    0   4  |   62.32  310 |   62.23  311 |   62.49  316 |   62.92  311  NEC
 312  Le Moyne                =  62.20    3   9   70.48( 226)    0   1  |    0   2  |   62.10  313 |   62.07  313 |   62.89  311 |   62.41  316  NEC
 313  Nicholls                =  62.18    2  10   71.89( 172)    0   1  |    0   1  |   62.11  312 |   62.12  312 |   62.63  315 |   63.92  299  SOUTHLAND
 314  Saint Peter's           =  62.09    2   9   69.08( 282)    0   0  |    0   0  |   61.91  314 |   61.89  314 |   63.22  306 |   62.35  317  METRO
 315  Manhattan               =  62.00    6   7   65.08( 358)    0   1  |    0   2  |   61.88  315 |   61.76  315 |   62.95  309 |   63.34  306  METRO
 316  Navy                    =  61.61    5   7   65.22( 354)    0   0  |    0   0  |   61.19  320 |   61.66  316 |   63.31  303 |   67.24  241  PATRIOT
 317  Stonehill               =  61.49    3   7   73.74( 109)    0   1  |    0   1  |   61.34  317 |   61.59  317 |   61.98  318 |   63.04  308  NEC
 318  Alabama A&M             =  61.43    3   6   71.35( 192)    0   0  |    0   0  |   61.43  316 |   61.46  318 |   61.38  324 |   62.80  313  SWAC
 319  Hampton                 =  61.40    2   9   69.98( 241)    0   0  |    0   0  |   61.30  318 |   61.38  322 |   61.87  319 |   61.95  319  CAA
 320  Sacred Heart            =  61.32    3   9   67.52( 316)    0   0  |    0   0  |   61.26  319 |   61.30  323 |   61.65  321 |   61.61  328  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 321  Central Connecticut     =  61.16    4   7   70.09( 238)    0   0  |    0   1  |   60.93  325 |   61.44  319 |   61.61  322 |   64.98  285  NEC
 322  Southern                =  61.16    0  11   86.80(   1)    0   3  |    0   6  |   61.04  322 |   61.21  324 |   61.56  323 |   62.62  314  SWAC
 323  Bucknell                =  61.15    3   9   73.18( 128)    0   1  |    0   1  |   61.10  321 |   61.02  326 |   61.66  320 |   63.48  301  PATRIOT
 324  Detroit Mercy           =  61.08    1   8   73.85( 106)    0   1  |    0   2  |   60.46  330 |   61.39  321 |   63.18  308 |   65.26  279  HORIZON
 325  Southern Indiana        =  61.07    2   9   70.60( 219)    0   2  |    0   2  |   61.04  323 |   61.05  325 |   61.26  325 |   59.40  344  OVC
 326  North Alabama           =  60.84    2   7   74.97(  78)    0   1  |    0   1  |   60.97  324 |   60.95  327 |   60.12  332 |   61.60  329  UAC
 327  Cleveland State         =  60.76    3   6   72.48( 153)    0   0  |    0   0  |   60.42  331 |   61.41  320 |   60.99  328 |   64.15  295  HORIZON
 328  New Hampshire           =  60.73    5   8   67.27( 323)    0   0  |    0   1  |   60.91  326 |   60.64  330 |   60.13  331 |   61.47  333  AM. EAST
 329  Binghamton              =  60.60    6   5   65.29( 353)    0   0  |    0   0  |   60.64  329 |   60.65  329 |   60.33  330 |   62.44  315  AM. EAST
 330  VMI                     =  60.49    4   5   64.66( 360)    0   0  |    0   1  |   60.66  328 |   60.53  331 |   59.67  337 |   58.67  349  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 331  West Georgia            =  60.40    2   8   72.91( 137)    0   1  |    0   1  |   60.26  332 |   60.31  332 |   61.16  327 |   61.44  335  UAC
 332  UTSA                    =  60.32    4   7   67.59( 314)    0   0  |    0   1  |   60.79  327 |   59.44  338 |   59.94  334 |   62.14  318  AMERICAN
 333  South Carolina Upstate  =  60.22    3   9   67.19( 325)    0   0  |    0   0  |   60.02  334 |   60.17  333 |   61.20  326 |   60.97  340  BIG SOUTH
 334  Chicago State           =  60.12    4  10   75.08(  76)    0   1  |    0   3  |   60.24  333 |   59.73  335 |   60.34  329 |   64.02  297  NEC
 335  Army                    =  59.84    4   8   66.22( 341)    0   1  |    0   1  |   59.89  335 |   59.65  337 |   60.01  333 |   61.02  339  PATRIOT
 336  West Florida            =  59.81    1  10   67.71( 311)    0   0  |    0   0  |   59.86  336 |   59.84  334 |   59.51  338 |   56.99  357  ATLANTIC SUN
 337  The Citadel             =  59.71    3   7   71.44( 190)    0   0  |    0   0  |   59.48  339 |   60.75  328 |   58.77  343 |   61.52  331  SOCON
 338  Maine                   =  59.62    4   9   68.74( 291)    0   0  |    0   0  |   59.66  337 |   59.68  336 |   59.34  340 |   61.45  334  AM. EAST
 339  UL Monroe               =  59.34    1  11   78.84(  27)    0   2  |    0   4  |   59.49  338 |   59.06  339 |   59.20  341 |   57.17  355  SUN BELT
 340  Niagara                 =  59.07    5   7   64.64( 361)    0   2  |    0   2  |   58.96  340 |   59.01  340 |   59.71  336 |   61.47  332  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 341  Norfolk State           =  58.89    1  11   74.35(  95)    0   0  |    0   1  |   58.66  341 |   59.00  341 |   59.72  335 |   59.41  343  MEAC
 342  Texas Southern          =  58.58    0  11   81.25(  16)    0   1  |    0   4  |   58.51  342 |   58.70  342 |   58.62  345 |   58.14  350  SWAC
 343  South Carolina State    =  58.47    3   9   69.22( 273)    0   0  |    0   0  |   58.46  344 |   58.59  343 |   58.27  349 |   58.75  347  MEAC
 344  New Haven               =  58.40    3   8   69.75( 249)    0   0  |    0   1  |   58.47  343 |   58.37  345 |   58.14  350 |   61.18  338  NEC
 345  Delaware State          =  58.39    3   8   65.68( 348)    0   1  |    0   1  |   58.43  345 |   58.43  344 |   58.11  351 |   57.09  356  MEAC
 346  Jackson State           =  58.28    2  10   84.40(   5)    0   2  |    0   5  |   58.34  346 |   58.29  346 |   57.99  352 |   61.76  325  SWAC
 347  UAlbany                 =  58.23    3  11   67.35( 320)    0   0  |    0   1  |   58.15  347 |   58.21  349 |   58.60  347 |   59.24  345  AM. EAST
 348  Holy Cross              =  58.19    1  11   70.86( 210)    0   0  |    0   2  |   57.91  351 |   58.12  350 |   59.51  339 |   57.28  353  PATRIOT
 349  Alabama State           =  58.12    2   8   80.03(  18)    0   0  |    0   3  |   58.10  348 |   58.24  347 |   57.96  353 |   63.43  302  SWAC
 350  Eastern Illinois        =  58.09    1  11   77.11(  38)    0   3  |    0   4  |   57.99  350 |   58.00  353 |   58.69  344 |   58.93  346  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 351  Loyola Maryland         =  58.08    2   8   67.08( 328)    0   1  |    0   1  |   57.85  353 |   58.07  352 |   59.14  342 |   59.76  342  PATRIOT
 352  Western Illinois        =  58.03    1  11   71.60( 180)    0   1  |    0   3  |   58.08  349 |   58.11  351 |   57.68  354 |   53.67  364  OVC
 353  Mount St. Mary's        =  57.86    3   9   67.74( 310)    0   1  |    0   2  |   57.52  354 |   58.24  348 |   58.60  346 |   61.74  326  METRO
 354  North Carolina Central  =  57.82    0  11   76.67(  41)    0   1  |    0   1  |   57.85  352 |   57.90  354 |   57.55  355 |   54.76  362  MEAC
 355  NJIT                    =  57.35    3  11   70.27( 232)    0   0  |    0   0  |   57.17  356 |   57.26  356 |   58.34  348 |   60.32  341  AM. EAST
 356  Coppin State            =  57.21    1  12   78.78(  28)    0   1  |    0   1  |   57.27  355 |   57.31  355 |   56.80  357 |   54.77  361  MEAC
 357  Gardner-Webb            =  56.97    1  10   75.72(  61)    0   2  |    0   2  |   56.95  357 |   56.99  357 |   57.00  356 |   54.06  363  BIG SOUTH
 358  Mississippi Valley Stat =  56.72    0  11   85.29(   2)    0   2  |    0   3  |   56.84  358 |   56.92  358 |   55.79  358 |   50.47  365  SWAC
 359  Rider                   =  54.68    2  10   70.91( 207)    0   2  |    0   2  |   54.52  359 |   54.57  360 |   55.60  359 |   57.42  352  METRO
 360  Maryland Eastern Shore  =  54.34    0  14   75.67(  64)    0   0  |    0   0  |   54.28  360 |   54.71  359 |   53.91  363 |   54.99  360  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.76]       [  3.83]       [  4.02]       [  3.21]
 361  Morgan State            =  53.89    2   9   65.79( 346)    0   0  |    0   0  |   53.82  361 |   53.94  361 |   54.13  361 |   56.87  358  MEAC
 362  Canisius                =  53.25    3   9   66.68( 332)    0   0  |    0   1  |   53.04  362 |   53.26  362 |   54.11  362 |   58.13  351  METRO
 363  Florida A&M             =  52.60    0  11   73.52( 115)    0   0  |    0   1  |   52.32  363 |   52.23  363 |   54.46  360 |   57.21  354  SWAC
 364  Alcorn State            =  49.39    0  13   82.19(  10)    0   3  |    0   5  |   49.15  364 |   49.72  364 |   49.80  364 |   55.44  359  SWAC
 365  Arkansas-Pine Bluff     =  47.25    0  12   85.08(   3)    0   1  |    0   7  |   46.56  365 |   47.83  365 |   49.12  365 |   58.73  348  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         86.93     16   Vanderbilt
   2  BIG 12                      86.60     16   Houston
   3  BIG TEN                     85.87     18   Illinois
   4  BIG EAST                    84.50     11   St. John's
   5  ACC                         83.75     18   Duke
   6  PAC-12                      81.67      9   Utah State
   7  A10                         76.03     14   Saint Louis
   8  MOUNTAIN WEST               75.23     10   Grand Canyon
   9  WCC                         74.54     10   Saint Mary's
  10  AMERICAN                    72.98     13   Wichita State
  11  MVC                         72.43     11   Murray State
  12  CUSA                        71.77     10   Sam Houston
  13  MAC                         70.51     12   Akron
  14  BIG WEST                    70.26     12   UC Santa Barbara
  15  CAA                         69.50     13   UNC Wilmington
  16  IVY                         69.27      8   Pennsylvania
  17  SUN BELT                    68.48     14   Arkansas State
  18  SOUTHLAND                   68.20     12   McNeese
  19  BIG SKY                     68.16     11   Montana State
  20  SUMMIT                      67.77      8   St. Thomas
  21  SOCON                       67.36     11   Tennessee Tech
  22  HORIZON                     66.10     12   Wright State
  23  BIG SOUTH                   65.89      9   High Point
  24  UAC                         65.71      9   Central Arkansas
  25  ATLANTIC SUN                65.34      8   Queens University
  26  OVC                         64.12      9   Tennessee State
  27  PATRIOT                     63.63     10   Boston University
  28  METRO                       62.44     13   Siena
  29  NEC                         61.74      9   Long Island University
  30  AM. EAST                    61.66      9   Vermont
  31  MEAC                        58.38      8   Howard
  32  SWAC                        58.37     12   Bethune-Cookman
```
