# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-09. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 09 Wednesday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.91 = 8.9 points. The chance of winning is about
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
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
   1  Illinois                = 102.40    9   1   75.16(  77)    2   1  |    3   1  |  102.83    1 |  102.15    1 |  101.02    1 |   94.61    3  BIG TEN
   2  Houston                 =  97.01   11   0   75.25(  74)    2   0  |    3   0  |   97.13    2 |   97.17    2 |   96.20    2 |   96.16    1  BIG 12
   3  Duke                    =  95.58    8   2   77.83(  38)    2   2  |    3   2  |   95.71    3 |   95.26    3 |   95.59    3 |   94.92    2  ACC
   4  Vanderbilt              =  95.00   10   0   73.24( 130)    0   0  |    1   0  |   95.14    4 |   95.12    4 |   94.22    5 |   92.56    6  SEC
   5  Arizona                 =  94.15    8   2   81.09(  14)    1   2  |    3   2  |   94.12    5 |   94.12    5 |   94.36    4 |   94.17    4  BIG 12
   6  Utah State              =  93.59    9   1   71.95( 170)    1   0  |    3   0  |   93.78    6 |   93.50    6 |   92.97    6 |   88.43   21  PAC-12
   7  Kansas                  =  93.21    9   1   77.11(  49)    1   1  |    2   1  |   93.42    7 |   93.15    7 |   92.39    8 |   90.55    9  BIG 12
   8  Florida                 =  92.60    8   2   80.09(  22)    2   2  |    3   2  |   92.64   10 |   92.61    8 |   92.40    7 |   93.48    5  SEC
   9  St. John's              =  92.56   10   1   73.29( 128)    2   1  |    2   1  |   92.70    9 |   92.41    9 |   92.24   10 |   91.44    8  BIG EAST
  10  Miami                   =  92.52    9   2   69.71( 248)    1   1  |    3   2  |   92.73    8 |   92.18   10 |   92.27    9 |   87.29   24  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
  11  UConn                   =  91.57    6   3   77.53(  40)    1   3  |    2   3  |   91.67   11 |   91.65   11 |   91.01   12 |   89.58   10  BIG EAST
  12  UCLA                    =  90.99    9   1   73.08( 134)    2   0  |    2   1  |   91.21   12 |   91.14   12 |   89.76   18 |   88.53   20  BIG TEN
  13  Texas Tech              =  90.91    8   1   70.54( 215)    1   1  |    2   1  |   90.99   13 |   90.98   13 |   90.42   14 |   89.56   11  BIG 12
  14  Gonzaga                 =  90.76    6   3   78.37(  34)    0   1  |    2   2  |   90.90   14 |   90.59   15 |   90.48   13 |   87.53   22  PAC-12
  15  Iowa State              =  90.55    6   3   73.30( 127)    0   1  |    2   2  |   90.43   16 |   90.44   17 |   91.25   11 |   88.95   18  BIG 12
  16  Nebraska                =  90.48    9   1   73.65( 115)    0   0  |    0   1  |   90.56   15 |   90.51   16 |   90.08   16 |   89.29   15  BIG TEN
  17  Michigan State          =  90.25    9   1   75.37(  73)    1   0  |    3   1  |   90.30   18 |   90.34   18 |   89.87   17 |   92.23    7  BIG TEN
  18  Texas                   =  90.16   10   0   66.39( 331)    1   0  |    3   0  |   90.31   17 |   90.30   19 |   89.26   20 |   89.47   13  SEC
  19  Michigan                =  90.04    6   5   80.43(  21)    1   2  |    2   2  |   89.73   21 |   90.62   14 |   90.30   15 |   89.28   16  BIG TEN
  20  Virginia                =  89.84   10   1   71.58( 180)    0   0  |    2   0  |   89.95   19 |   89.87   20 |   89.30   19 |   88.86   19  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
  21  Texas A&M               =  89.62    9   1   70.13( 228)    0   0  |    3   0  |   89.92   20 |   89.18   22 |   89.14   21 |   86.20   28  SEC
  22  BYU                     =  89.08    8   2   76.06(  62)    0   1  |    1   2  |   89.14   22 |   89.20   21 |   88.62   22 |   87.42   23  BIG 12
  23  Indiana                 =  88.77   11   0   71.22( 198)    0   0  |    2   0  |   88.86   23 |   88.64   23 |   88.62   23 |   89.51   12  BIG TEN
  24  West Virginia           =  88.47    8   2   76.78(  52)    0   2  |    2   2  |   88.71   24 |   88.17   25 |   87.97   26 |   85.41   30  BIG 12
  25  Louisville              =  88.39    7   3   81.52(  12)    2   2  |    3   2  |   88.34   25 |   88.55   24 |   88.26   24 |   89.08   17  ACC
  26  Tennessee               =  88.05    8   2   76.77(  53)    2   1  |    3   2  |   88.05   26 |   88.06   27 |   88.06   25 |   89.33   14  SEC
  27  Iowa                    =  87.93    6   3   74.42(  95)    0   1  |    1   1  |   87.96   27 |   88.10   26 |   87.52   28 |   84.94   35  BIG TEN
  28  Alabama                 =  87.85    6   4   79.63(  26)    0   3  |    0   4  |   87.84   29 |   88.05   28 |   87.55   27 |   86.80   26  SEC
  29  Auburn                  =  87.72    6   3   74.84(  85)    0   2  |    0   2  |   87.77   30 |   87.71   29 |   87.51   29 |   83.59   44  SEC
  30  Marquette               =  87.53    7   4   70.65( 214)    0   3  |    0   4  |   87.94   28 |   86.84   35 |   87.06   30 |   78.82   82  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
  31  Ole Miss                =  87.45    8   1   72.57( 150)    1   1  |    1   1  |   87.61   32 |   87.69   30 |   86.29   33 |   84.59   39  SEC
  32  USC                     =  87.29   10   1   74.88(  83)    0   1  |    0   1  |   87.74   31 |   86.90   34 |   86.10   34 |   85.11   33  BIG TEN
  33  Oklahoma State          =  86.99    8   2   73.45( 120)    0   1  |    1   2  |   87.35   33 |   86.69   36 |   85.99   37 |   82.45   57  BIG 12
  34  TCU                     =  86.97    8   2   72.52( 154)    1   1  |    2   1  |   87.06   34 |   87.05   31 |   86.45   32 |   84.91   36  BIG 12
  35  LSU                     =  86.80   10   0   70.03( 235)    1   0  |    2   0  |   86.97   35 |   87.01   32 |   85.69   40 |   86.56   27  SEC
  36  Baylor                  =  86.72    7   3   73.37( 123)    0   2  |    1   3  |   86.82   36 |   86.91   33 |   85.95   38 |   83.58   45  BIG 12
  37  Arkansas                =  86.51    7   3   71.28( 194)    0   3  |    1   3  |   86.42   37 |   86.51   37 |   86.87   31 |   86.89   25  SEC
  38  Cincinnati              =  86.23    9   1   72.21( 160)    0   0  |    1   1  |   86.30   38 |   86.31   38 |   85.77   39 |   85.59   29  BIG 12
  39  Ohio State              =  86.01    6   4   75.00(  81)    1   3  |    1   3  |   86.01   39 |   85.98   39 |   86.06   35 |   83.89   42  BIG TEN
  40  Saint Mary's            =  85.66    8   3   76.28(  59)    1   1  |    2   2  |   85.80   40 |   85.72   40 |   84.96   43 |   85.00   34  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
  41  Purdue                  =  85.35    5   6   77.25(  47)    0   2  |    0   3  |   85.29   42 |   85.13   43 |   86.03   36 |   82.94   55  BIG TEN
  42  North Carolina          =  85.21    6   3   73.88( 107)    0   1  |    0   3  |   85.24   43 |   85.19   41 |   85.10   41 |   83.40   48  ACC
  43  San Diego State         =  85.15    7   2   74.40(  96)    0   2  |    0   2  |   85.22   44 |   85.18   42 |   84.76   44 |   83.49   46  PAC-12
  44  Saint Louis             =  85.00    6   4   73.68( 113)    0   0  |    1   1  |   85.35   41 |   84.17   46 |   85.02   42 |   82.45   56  A10
  45  NC State                =  84.75    8   2   70.28( 221)    0   0  |    1   0  |   84.77   45 |   84.79   44 |   84.63   45 |   84.72   38  ACC
  46  Florida State           =  84.12    8   2   67.32( 312)    0   1  |    0   2  |   84.19   48 |   84.20   45 |   83.64   50 |   81.62   61  ACC
  47  SMU                     =  84.06    9   2   66.86( 323)    0   1  |    0   2  |   84.24   47 |   83.43   51 |   84.48   46 |   84.14   40  ACC
  48  Missouri                =  83.75    7   3   66.50( 329)    0   1  |    1   2  |   84.25   46 |   83.23   56 |   82.56   58 |   80.29   73  SEC
  49  Minnesota               =  83.74    7   3   77.06(  50)    0   2  |    2   2  |   83.96   49 |   83.87   47 |   82.61   57 |   81.86   59  BIG TEN
  50  Georgia                 =  83.62    7   3   73.99( 102)    0   1  |    1   2  |   83.61   50 |   83.48   50 |   83.95   47 |   84.73   37  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
  51  Seton Hall              =  83.62    9   1   69.82( 241)    0   0  |    1   1  |   83.60   51 |   83.57   49 |   83.78   49 |   85.35   31  BIG EAST
  52  Wake Forest             =  83.40    8   3   69.39( 256)    0   1  |    0   2  |   83.39   52 |   83.39   52 |   83.44   51 |   80.48   72  ACC
  53  Kentucky                =  83.31    7   3   71.82( 174)    1   2  |    1   2  |   83.25   55 |   83.17   57 |   83.87   48 |   85.29   32  SEC
  54  Wichita State           =  83.30    8   1   73.75( 111)    0   0  |    0   1  |   83.39   53 |   83.24   55 |   83.04   52 |   83.46   47  AMERICAN
  55  New Mexico              =  83.21    6   2   69.98( 237)    1   0  |    1   0  |   83.29   54 |   83.29   54 |   82.71   56 |   82.96   54  MOUNTAIN WEST
  56  Pittsburgh              =  83.09   10   1   75.21(  75)    0   1  |    1   1  |   83.15   58 |   83.64   48 |   81.79   62 |   83.95   41  ACC
  57  Xavier                  =  83.08    8   3   70.46( 216)    1   1  |    1   3  |   83.19   57 |   83.32   53 |   82.19   61 |   79.96   78  BIG EAST
  58  Creighton               =  82.96    7   3   80.93(  15)    2   2  |    4   2  |   83.22   56 |   82.47   60 |   82.73   54 |   83.13   52  BIG EAST
  59  VCU                     =  82.72    7   2   70.46( 218)    0   0  |    0   0  |   82.70   59 |   82.71   58 |   82.80   53 |   83.04   53  A10
  60  Virginia Tech           =  82.30    7   3   73.92( 105)    0   1  |    1   3  |   82.38   60 |   82.47   59 |   81.64   63 |   81.76   60  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
  61  Wisconsin               =  82.29    6   4   72.89( 140)    0   0  |    0   2  |   82.25   62 |   82.13   63 |   82.72   55 |   82.29   58  BIG TEN
  62  Notre Dame              =  82.20    9   3   71.60( 179)    0   2  |    1   3  |   82.31   61 |   82.31   61 |   81.52   67 |   81.17   63  ACC
  63  Villanova               =  82.19    7   3   72.92( 138)    1   1  |    1   1  |   82.14   63 |   82.22   62 |   82.34   60 |   83.80   43  BIG EAST
  64  Santa Clara             =  82.05    8   3   73.34( 126)    0   0  |    0   0  |   81.99   67 |   82.01   65 |   82.36   59 |   83.17   51  WCC
  65  DePaul                  =  81.98    8   2   68.74( 279)    0   0  |    1   1  |   82.12   64 |   82.13   64 |   81.13   73 |   80.07   76  BIG EAST
  66  Grand Canyon            =  81.93    9   1   68.42( 288)    0   0  |    1   1  |   82.03   66 |   81.89   66 |   81.54   66 |   83.38   49  MOUNTAIN WEST
  67  George Washington       =  81.83    8   2   63.55( 363)    0   0  |    0   0  |   82.04   65 |   81.52   71 |   81.50   68 |   77.48   98  A10
  68  Wyoming                 =  81.74    7   2   70.95( 205)    0   0  |    0   1  |   81.92   68 |   81.63   68 |   81.19   72 |   78.62   83  MOUNTAIN WEST
  69  Nevada                  =  81.68    7   2   73.01( 135)    0   0  |    1   0  |   81.73   69 |   81.74   67 |   81.37   69 |   81.20   62  MOUNTAIN WEST
  70  South Florida           =  81.65    7   3   68.04( 300)    0   0  |    1   0  |   81.68   70 |   81.60   69 |   81.59   65 |   80.54   69  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
  71  High Point              =  81.52   10   0   67.68( 305)    0   0  |    1   0  |   81.59   71 |   81.54   70 |   81.23   70 |   83.21   50  BIG SOUTH
  72  Providence              =  81.39    7   4   72.87( 141)    0   3  |    0   3  |   81.40   72 |   81.44   72 |   81.23   71 |   80.20   75  BIG EAST
  73  California              =  81.18    6   3   75.12(  79)    0   2  |    1   3  |   81.24   73 |   81.18   73 |   80.97   74 |   80.97   64  ACC
  74  UCF                     =  81.17    7   3   70.85( 210)    0   1  |    1   1  |   81.09   74 |   81.10   76 |   81.64   64 |   80.80   67  BIG 12
  75  Boise State             =  80.99    6   3   73.45( 119)    0   1  |    0   1  |   80.96   76 |   81.12   75 |   80.84   75 |   80.28   74  PAC-12
  76  Murray State            =  80.93   10   1   65.42( 345)    0   0  |    0   1  |   81.02   75 |   81.15   74 |   80.15   82 |   79.30   79  MVC
  77  Mississippi State       =  80.79    7   3   72.05( 165)    0   0  |    0   0  |   80.94   77 |   80.94   77 |   79.87   85 |   77.99   91  SEC
  78  Butler                  =  80.77    6   4   70.18( 227)    0   1  |    0   2  |   80.82   78 |   80.88   78 |   80.39   80 |   77.87   92  BIG EAST
  79  Arizona State           =  80.77    8   2   68.26( 294)    0   0  |    0   1  |   80.75   80 |   80.83   79 |   80.74   76 |   80.86   66  BIG 12
  80  Rutgers                 =  80.68    6   3   73.36( 124)    1   2  |    1   2  |   80.77   79 |   80.81   80 |   80.02   84 |   78.02   90  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
  81  Oregon                  =  80.58    4   5   78.86(  29)    0   3  |    0   4  |   80.72   82 |   80.67   81 |   79.81   86 |   76.91  102  BIG TEN
  82  Syracuse                =  80.48    7   2   68.14( 297)    0   2  |    0   2  |   80.73   81 |   79.95   84 |   80.41   78 |   80.54   70  ACC
  83  Colorado                =  80.34    5   4   74.29( 100)    0   0  |    0   1  |   80.34   83 |   80.34   82 |   80.35   81 |   78.11   89  BIG 12
  84  Stanford                =  80.28    7   4   72.22( 159)    0   1  |    0   2  |   80.25   84 |   80.18   83 |   80.59   77 |   79.23   80  ACC
  85  Tulsa                   =  79.81    5   3   70.85( 209)    0   0  |    0   0  |   79.76   86 |   79.78   85 |   80.03   83 |   78.60   84  AMERICAN
  86  Memphis                 =  79.64    7   3   80.64(  17)    2   1  |    2   2  |   79.88   85 |   79.61   87 |   78.67   93 |   80.49   71  AMERICAN
  87  Oklahoma                =  79.46    6   4   67.10( 317)    0   0  |    1   0  |   79.25   90 |   79.45   88 |   80.40   79 |   78.89   81  SEC
  88  South Carolina          =  79.41    8   1   67.81( 304)    0   0  |    1   1  |   79.48   87 |   79.42   89 |   79.10   91 |   80.89   65  SEC
  89  Davidson                =  79.36    9   2   69.39( 254)    0   0  |    0   0  |   79.44   88 |   79.25   91 |   79.23   90 |   77.74   95  A10
  90  Georgetown              =  79.31    8   2   65.32( 347)    0   2  |    0   2  |   79.31   89 |   79.32   90 |   79.25   89 |   80.57   68  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
  91  Washington              =  79.21    6   4   71.51( 183)    0   1  |    0   2  |   79.16   92 |   79.11   92 |   79.62   87 |   79.96   77  BIG TEN
  92  Oregon State            =  78.95   10   0   65.58( 342)    0   0  |    0   0  |   79.19   91 |   79.09   93 |   77.67   97 |   78.53   85  PAC-12
  93  Seattle U               =  78.81    7   3   68.44( 285)    0   0  |    0   0  |   78.43   95 |   79.73   86 |   78.77   92 |   75.26  116  WCC
  94  Clemson                 =  78.67    5   5   70.07( 232)    0   0  |    0   2  |   78.56   94 |   78.57   94 |   79.30   88 |   78.45   87  ACC
  95  Maryland                =  78.46    5   6   77.49(  41)    0   2  |    1   4  |   78.69   93 |   78.18   98 |   78.02   95 |   75.49  113  BIG TEN
  96  George Mason            =  78.26    8   2   62.81( 365)    0   0  |    0   0  |   78.28   98 |   78.28   97 |   78.11   94 |   76.53  105  A10
  97  Texas State             =  78.21   11   1   67.51( 309)    0   1  |    0   1  |   78.39   96 |   78.34   96 |   77.20   99 |   76.52  106  PAC-12
  98  Wright State            =  78.17    6   3   72.20( 161)    0   0  |    0   0  |   78.36   97 |   78.38   95 |   76.97  102 |   75.28  115  HORIZON
  99  Boston College          =  77.38    9   2   67.11( 316)    0   0  |    0   2  |   77.44   99 |   77.44   99 |   76.99  101 |   77.59   97  ACC
 100  Akron                   =  77.29    4   3   68.85( 273)    0   0  |    0   0  |   77.25  101 |   77.19  101 |   77.69   96 |   76.22  109  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 101  UC Santa Barbara        =  77.11    6   1   67.09( 319)    0   0  |    0   0  |   77.27  100 |   77.22  100 |   76.24  108 |   75.17  118  BIG WEST
 102  Illinois State          =  76.97    3   5   75.19(  76)    0   0  |    0   2  |   76.97  102 |   76.99  103 |   76.93  103 |   74.63  126  MVC
 103  McNeese                 =  76.93    4   2   70.38( 220)    0   0  |    0   0  |   76.88  103 |   76.92  105 |   77.12  100 |   78.41   88  SOUTHLAND
 104  Dayton                  =  76.89    5   5   70.27( 223)    0   0  |    0   2  |   76.70  107 |   77.01  102 |   77.48   98 |   75.57  112  A10
 105  Colorado State          =  76.72    7   4   72.83( 144)    0   1  |    0   1  |   76.61  109 |   76.94  104 |   76.78  104 |   77.84   93  PAC-12
 106  Miami (OH)              =  76.71    6   1   68.36( 290)    0   0  |    0   0  |   76.75  105 |   76.71  106 |   76.57  106 |   78.52   86  MAC
 107  Sam Houston             =  76.69    3   5   81.15(  13)    0   1  |    0   2  |   76.81  104 |   76.61  109 |   76.33  107 |   74.63  127  CUSA
 108  UNLV                    =  76.67    6   4   76.09(  61)    0   1  |    0   3  |   76.67  108 |   76.66  108 |   76.68  105 |   77.68   96  MOUNTAIN WEST
 109  St. Bonaventure         =  76.65    8   2   68.81( 277)    0   0  |    0   0  |   76.72  106 |   76.70  107 |   76.22  109 |   76.71  104  A10
 110  Rhode Island            =  76.08    8   1   64.42( 358)    0   0  |    0   0  |   76.16  110 |   76.15  110 |   75.60  113 |   76.35  108  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 111  UC Irvine               =  76.03    4   3   72.30( 156)    0   0  |    0   0  |   76.01  111 |   76.08  111 |   75.98  110 |   74.82  124  BIG WEST
 112  Stephen F. Austin       =  75.56    6   2   70.23( 224)    0   0  |    0   1  |   75.53  113 |   75.50  113 |   75.79  111 |   77.80   94  SOUTHLAND
 113  Penn State              =  75.47    7   3   66.63( 326)    0   1  |    0   1  |   75.58  112 |   75.58  112 |   74.82  119 |   75.57  111  BIG TEN
 114  Utah Valley             =  75.31    5   3   71.01( 203)    0   0  |    0   0  |   75.24  114 |   75.47  114 |   75.30  115 |   76.36  107  BIG WEST
 115  UNC Wilmington          =  75.18    8   1   68.89( 270)    0   0  |    0   0  |   75.17  115 |   75.22  115 |   75.13  116 |   77.23   99  CAA
 116  Belmont                 =  75.00    5   4   71.92( 171)    0   0  |    0   0  |   74.89  119 |   74.92  118 |   75.66  112 |   76.85  103  MVC
 117  Northwestern            =  75.00    5   5   72.10( 164)    0   1  |    0   1  |   74.89  118 |   75.10  116 |   75.32  114 |   77.00  101  BIG TEN
 118  Western Kentucky        =  74.98    4   4   76.50(  56)    0   1  |    0   1  |   75.13  116 |   75.02  117 |   74.26  123 |   73.70  137  CUSA
 119  Saint Joseph's          =  74.90    7   2   68.76( 278)    0   0  |    0   0  |   74.88  120 |   74.87  120 |   74.99  117 |   77.02  100  A10
 120  Kansas State            =  74.84    4   6   75.76(  67)    0   2  |    0   3  |   74.93  117 |   74.58  122 |   74.91  118 |   74.94  123  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 121  Montana State           =  74.64    3   5   77.43(  42)    0   2  |    0   2  |   74.67  121 |   74.87  119 |   74.10  125 |   72.84  150  BIG SKY
 122  Charlotte               =  74.58    8   2   69.74( 245)    0   0  |    0   0  |   74.66  122 |   74.66  121 |   74.11  124 |   75.86  110  AMERICAN
 123  Florida Atlantic        =  74.21    5   3   71.30( 193)    0   0  |    0   0  |   74.16  123 |   74.16  123 |   74.50  120 |   75.07  120  AMERICAN
 124  Pacific                 =  74.16    5   4   70.20( 226)    0   0  |    0   0  |   74.13  124 |   74.15  124 |   74.29  121 |   74.12  131  WCC
 125  Southern Illinois       =  73.89    4   5   68.89( 269)    0   0  |    0   0  |   73.83  126 |   73.81  127 |   74.26  122 |   70.99  177  MVC
 126  Washington State        =  73.86    3   8   76.14(  60)    0   1  |    0   1  |   73.89  125 |   73.87  125 |   73.77  128 |   70.66  186  PAC-12
 127  North Texas             =  73.80    6   3   70.13( 229)    0   0  |    0   0  |   73.79  127 |   73.83  126 |   73.78  127 |   75.03  121  AMERICAN
 128  Liberty                 =  73.70    4   4   73.42( 121)    0   0  |    0   0  |   73.68  129 |   73.65  129 |   73.89  126 |   73.83  134  CUSA
 129  San Diego               =  73.65    7   3   71.64( 176)    0   0  |    0   1  |   73.76  128 |   73.66  128 |   73.19  135 |   73.89  133  WCC
 130  Duquesne                =  73.34    6   3   66.58( 327)    0   0  |    0   0  |   73.31  132 |   73.28  130 |   73.61  129 |   73.71  135  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 131  St. Thomas              =  73.27    4   7   69.77( 243)    0   0  |    0   1  |   73.35  131 |   73.03  136 |   73.37  133 |   69.73  201  SUMMIT
 132  Richmond                =  73.26    6   4   71.22( 196)    0   0  |    0   0  |   73.39  130 |   73.19  131 |   72.82  141 |   73.54  139  A10
 133  UIC                     =  73.11    5   3   66.03( 337)    0   0  |    0   1  |   73.07  135 |   73.04  135 |   73.40  132 |   74.52  128  MVC
 134  Furman                  =  73.08    7   2   68.58( 282)    0   0  |    0   0  |   73.15  133 |   73.15  132 |   72.67  143 |   73.70  136  SOCON
 135  Utah                    =  73.08    4   5   70.46( 217)    0   0  |    0   1  |   72.98  136 |   73.08  134 |   73.52  131 |   73.15  148  BIG 12
 136  Kennesaw State          =  73.05    6   3   67.41( 311)    0   0  |    0   1  |   73.09  134 |   72.80  140 |   73.31  134 |   73.22  144  CUSA
 137  Portland State          =  73.01    5   4   75.06(  80)    0   0  |    0   1  |   72.92  137 |   73.14  133 |   73.16  136 |   74.10  132  BIG SKY
 138  Hawai'i                 =  72.95    4   3   70.79( 212)    0   0  |    0   0  |   72.83  141 |   72.90  138 |   73.57  130 |   74.17  130  MOUNTAIN WEST
 139  Arkansas State          =  72.85    8   2   66.32( 333)    0   0  |    0   1  |   72.75  144 |   72.95  137 |   73.07  138 |   75.40  114  SUN BELT
 140  UT Martin               =  72.78    5   4   72.48( 155)    0   0  |    0   0  |   72.87  139 |   72.81  139 |   72.34  148 |   70.89  180  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 141  App State               =  72.72    5   4   75.86(  64)    0   0  |    0   1  |   72.79  142 |   72.79  141 |   72.26  151 |   73.61  138  SUN BELT
 142  James Madison           =  72.72    6   4   70.27( 222)    0   0  |    0   0  |   72.83  140 |   72.71  143 |   72.24  152 |   71.57  162  SUN BELT
 143  Tennessee Tech          =  72.69    7   2   70.87( 207)    0   1  |    0   1  |   72.91  138 |   72.68  144 |   71.74  165 |   70.59  187  SOCON
 144  Marshall                =  72.67    5   5   69.27( 258)    0   0  |    0   2  |   72.77  143 |   72.76  142 |   72.09  157 |   70.37  188  SUN BELT
 145  Fresno State            =  72.55    7   3   67.68( 306)    0   0  |    0   0  |   72.45  146 |   72.47  148 |   73.13  137 |   74.99  122  PAC-12
 146  Towson                  =  72.49    5   4   69.10( 263)    0   0  |    0   0  |   72.44  147 |   72.55  146 |   72.55  145 |   72.01  158  CAA
 147  Cal State Fullerton     =  72.45    4   3   72.61( 149)    0   1  |    0   2  |   72.52  145 |   72.46  149 |   72.12  155 |   72.47  154  BIG WEST
 148  William & Mary          =  72.35    4   4   74.46(  94)    0   1  |    0   2  |   72.29  150 |   72.53  147 |   72.28  149 |   73.32  141  CAA
 149  Siena                   =  72.35    8   3   70.45( 219)    0   1  |    0   1  |   72.27  151 |   72.46  150 |   72.49  146 |   74.72  125  METRO
 150  UAB                     =  72.32    5   5   69.64( 252)    0   0  |    0   0  |   72.25  152 |   72.22  154 |   72.84  140 |   72.77  151  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 151  Kent State              =  72.32    5   3   71.69( 175)    0   0  |    0   0  |   72.04  154 |   72.65  145 |   72.90  139 |   73.37  140  MAC
 152  Central Arkansas        =  72.31    3   4   82.25(  11)    0   1  |    0   4  |   72.41  148 |   72.30  152 |   71.92  159 |   72.90  149  UAC
 153  Yale                    =  72.31    5   5   73.19( 131)    0   0  |    0   1  |   72.22  153 |   72.23  153 |   72.80  142 |   75.13  119  IVY
 154  Fordham                 =  72.28    8   2   66.08( 335)    0   1  |    0   1  |   72.30  149 |   72.35  151 |   72.12  156 |   75.21  117  A10
 155  UT Rio Grande Valley    =  72.04    4   4   72.72( 147)    0   0  |    0   0  |   71.98  157 |   71.97  157 |   72.47  147 |   73.26  143  SOUTHLAND
 156  Pennsylvania            =  72.03    6   4   69.69( 251)    0   1  |    0   1  |   71.99  156 |   72.00  156 |   72.28  150 |   73.17  147  IVY
 157  Valparaiso              =  71.99    4   4   72.26( 158)    0   0  |    1   0  |   72.02  155 |   72.01  155 |   71.83  164 |   72.66  152  MVC
 158  Loyola Marymount        =  71.96    5   6   69.32( 257)    0   0  |    0   0  |   71.94  158 |   71.91  158 |   72.17  154 |   70.67  185  WCC
 159  Texas A&M-Corpus Christ =  71.92    3   5   75.73(  70)    0   0  |    0   1  |   71.88  160 |   71.87  159 |   72.21  153 |   70.91  179  SOUTHLAND
 160  Toledo                  =  71.79    5   5   72.52( 153)    0   1  |    0   1  |   71.75  161 |   71.85  160 |   71.85  163 |   73.17  146  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 161  San Francisco           =  71.74    6   4   67.66( 307)    0   0  |    0   0  |   71.69  163 |   71.74  162 |   71.97  158 |   73.26  142  WCC
 162  Lamar                   =  71.68    4   3   64.61( 356)    0   0  |    0   0  |   71.90  159 |   71.39  166 |   71.27  169 |   68.43  227  SOUTHLAND
 163  Northern Iowa           =  71.64    3   6   74.30(  99)    0   2  |    0   2  |   71.43  166 |   71.60  163 |   72.61  144 |   74.20  129  MVC
 164  Columbia                =  71.54    6   4   66.72( 325)    0   1  |    0   1  |   71.73  162 |   71.17  170 |   71.41  168 |   71.05  174  IVY
 165  Rice                    =  71.53    6   3   73.00( 136)    0   0  |    0   0  |   71.56  165 |   71.51  165 |   71.41  167 |   73.18  145  AMERICAN
 166  Old Dominion            =  71.46    7   2   67.95( 301)    0   1  |    0   1  |   71.57  164 |   71.59  164 |   70.72  180 |   72.48  153  SUN BELT
 167  Hofstra                 =  71.41    3   7   74.90(  82)    0   0  |    0   2  |   71.14  171 |   71.78  161 |   71.92  160 |   71.94  160  CAA
 168  Cornell                 =  71.39    5   4   67.62( 308)    0   0  |    0   0  |   71.35  167 |   71.21  169 |   71.87  162 |   71.12  172  IVY
 169  South Dakota State      =  71.26    5   4   69.07( 264)    0   0  |    0   0  |   71.31  168 |   71.29  167 |   71.00  174 |   70.93  178  SUMMIT
 170  Idaho                   =  71.24    2   6   72.73( 146)    0   0  |    0   0  |   71.12  172 |   71.17  171 |   71.90  161 |   69.29  209  BIG SKY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 171  Charleston              =  71.18    4   4   71.33( 192)    0   0  |    0   0  |   71.23  169 |   71.21  168 |   70.94  176 |   71.50  163  CAA
 172  Tennessee State         =  71.18    2   4   80.03(  23)    0   0  |    0   2  |   71.14  170 |   71.10  173 |   71.51  166 |   70.15  195  OVC
 173  UT Arlington            =  71.03    4   4   72.16( 162)    0   0  |    0   0  |   71.02  174 |   71.05  174 |   71.02  171 |   72.09  157  UAC
 174  Georgia Tech            =  70.97    7   4   64.07( 359)    0   0  |    0   1  |   70.96  176 |   70.99  175 |   71.00  172 |   72.11  156  ACC
 175  San José State          =  70.95    6   4   68.31( 292)    0   0  |    0   0  |   71.00  175 |   70.82  176 |   70.96  175 |   71.20  169  MOUNTAIN WEST
 176  Bowling Green           =  70.92    5   4   67.28( 313)    0   1  |    0   1  |   70.79  177 |   71.11  172 |   71.10  170 |   71.41  166  MAC
 177  Loyola Chicago          =  70.83    4   4   70.83( 211)    0   0  |    0   0  |   71.02  173 |   70.80  177 |   70.07  190 |   68.85  218  A10
 178  Drake                   =  70.61    4   5   69.71( 249)    0   1  |    0   1  |   70.55  178 |   70.63  178 |   70.88  178 |   69.98  198  MVC
 179  Temple                  =  70.53    3   6   71.39( 188)    0   0  |    0   0  |   70.38  183 |   70.62  179 |   71.00  173 |   70.33  190  AMERICAN
 180  Middle Tennessee        =  70.53    5   4   71.12( 202)    0   1  |    0   1  |   70.47  181 |   70.44  181 |   70.94  177 |   72.43  155  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 181  Princeton               =  70.44    6   4   72.04( 166)    0   0  |    0   0  |   70.47  180 |   70.50  180 |   70.17  187 |   71.03  175  IVY
 182  Campbell                =  70.43    4   6   73.81( 109)    0   0  |    0   1  |   70.37  184 |   70.41  184 |   70.75  179 |   70.36  189  CAA
 183  Louisiana Tech          =  70.39    5   4   69.95( 238)    0   0  |    0   1  |   70.34  185 |   70.43  182 |   70.54  182 |   71.09  173  SUN BELT
 184  Ohio                    =  70.37    5   3   69.57( 253)    0   0  |    0   1  |   70.42  182 |   70.42  183 |   70.09  188 |   70.76  181  MAC
 185  Cal State Northridge    =  70.30    3   5   72.65( 148)    0   0  |    0   0  |   70.29  186 |   70.22  185 |   70.52  183 |   70.01  197  BIG WEST
 186  Colgate                 =  70.28    4   5   75.56(  72)    0   1  |    0   1  |   70.49  179 |   69.74  193 |   70.40  184 |   70.04  196  PATRIOT
 187  UTEP                    =  70.07    6   3   66.83( 324)    0   0  |    0   0  |   70.12  187 |   70.17  186 |   69.66  194 |   69.63  205  MOUNTAIN WEST
 188  New Mexico State        =  70.05    1   8   77.06(  51)    0   1  |    0   3  |   69.96  190 |   69.94  190 |   70.63  181 |   66.75  258  CUSA
 189  East Tennessee State    =  70.02    5   4   68.45( 284)    0   0  |    0   1  |   70.03  188 |   70.03  188 |   69.94  192 |   71.49  165  SOCON
 190  Howard                  =  69.97    5   4   68.97( 267)    0   0  |    0   0  |   69.94  191 |   69.97  189 |   70.07  189 |   71.15  171  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 191  Samford                 =  69.92    4   3   72.99( 137)    0   0  |    0   0  |   69.91  192 |   69.90  191 |   70.03  191 |   71.31  168  SOCON
 192  Western Michigan        =  69.88    5   3   68.87( 272)    0   0  |    0   0  |   70.00  189 |   70.07  187 |   69.04  202 |   69.03  214  MAC
 193  Massachusetts           =  69.82    5   4   68.44( 287)    0   0  |    0   0  |   69.89  193 |   69.86  192 |   69.43  197 |   70.22  193  MAC
 194  Merrimack               =  69.63    4   6   69.73( 246)    0   1  |    0   1  |   69.54  195 |   69.56  195 |   70.18  186 |   68.78  219  METRO
 195  Florida International   =  69.59    5   3   67.20( 315)    0   0  |    0   0  |   69.57  194 |   69.59  194 |   69.67  193 |   71.01  176  CUSA
 196  Stony Brook             =  69.50    5   2   66.19( 334)    0   0  |    0   0  |   69.48  196 |   69.48  196 |   69.56  196 |   70.31  191  CAA
 197  Northern Illinois       =  69.26    7   3   72.76( 145)    0   0  |    0   1  |   69.47  197 |   69.23  198 |   68.46  219 |   69.61  206  HORIZON
 198  Mercer                  =  69.23    4   6   75.91(  63)    0   1  |    0   1  |   69.23  199 |   69.21  199 |   69.29  199 |   70.70  183  SOCON
 199  Elon                    =  69.18    4   5   73.48( 118)    0   0  |    0   1  |   69.27  198 |   69.20  200 |   68.76  210 |   68.87  217  CAA
 200  Delaware                =  69.16    4   4   72.83( 142)    0   1  |    0   1  |   69.21  200 |   69.14  201 |   68.97  204 |   68.63  223  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 201  Portland                =  69.10    3   5   73.74( 112)    0   0  |    0   0  |   69.05  202 |   69.10  202 |   69.32  198 |   70.30  192  WCC
 202  UC San Diego            =  69.05    3   5   72.03( 167)    0   1  |    0   1  |   68.93  204 |   69.04  204 |   69.59  195 |   71.49  164  BIG WEST
 203  Florida Gulf Coast      =  69.04    2   7   74.79(  87)    0   0  |    0   1  |   69.10  201 |   69.09  203 |   68.71  213 |   65.94  269  ATLANTIC SUN
 204  Queens University       =  69.00    5   7   78.38(  33)    0   2  |    0   5  |   68.80  208 |   69.31  197 |   69.25  200 |   71.38  167  ATLANTIC SUN
 205  Radford                 =  68.97    3   6   73.35( 125)    0   0  |    0   1  |   69.00  203 |   69.00  205 |   68.79  209 |   67.06  247  BIG SOUTH
 206  Green Bay               =  68.86    4   6   73.16( 132)    0   0  |    0   2  |   68.83  207 |   68.92  206 |   68.89  206 |   68.78  220  HORIZON
 207  Austin Peay             =  68.82    0   6   77.30(  45)    0   0  |    0   0  |   68.84  206 |   68.78  210 |   68.82  208 |   67.50  244  UAC
 208  Denver                  =  68.81    2   8   74.81(  86)    0   1  |    0   1  |   68.86  205 |   68.78  209 |   68.63  215 |   65.58  273  WCC
 209  Western Carolina        =  68.74    2   5   76.39(  58)    0   0  |    0   1  |   68.76  210 |   68.76  211 |   68.66  214 |   67.66  241  SOCON
 210  Pepperdine              =  68.70    5   4   67.51( 310)    0   0  |    0   0  |   68.80  209 |   68.72  212 |   68.25  223 |   67.66  242  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 211  Troy                    =  68.65    4   6   71.41( 186)    0   0  |    0   2  |   68.59  211 |   68.58  214 |   69.03  203 |   70.19  194  SUN BELT
 212  Buffalo                 =  68.65    2   5   74.52(  91)    0   0  |    0   0  |   68.59  212 |   68.64  213 |   68.94  205 |   68.55  225  MAC
 213  South Alabama           =  68.65    6   5   69.04( 266)    0   0  |    0   1  |   68.54  214 |   68.85  207 |   68.76  211 |   70.72  182  SUN BELT
 214  Cal Poly                =  68.55    2   5   79.10(  28)    0   1  |    0   1  |   68.55  213 |   68.55  215 |   68.55  216 |   69.20  211  BIG WEST
 215  UC Davis                =  68.53    5   4   65.23( 349)    0   0  |    0   0  |   68.43  216 |   68.46  216 |   69.07  201 |   69.35  208  MOUNTAIN WEST
 216  California Baptist      =  68.52    5   5   68.89( 271)    0   0  |    0   0  |   67.95  226 |   68.83  208 |   70.40  185 |   71.98  159  BIG WEST
 217  La Salle                =  68.36    6   4   68.29( 293)    0   1  |    0   1  |   68.27  218 |   68.29  217 |   68.89  207 |   70.67  184  A10
 218  Eastern Michigan        =  68.35    5   4   69.78( 242)    0   0  |    0   0  |   68.47  215 |   68.15  221 |   68.24  224 |   69.66  203  MAC
 219  Youngstown State        =  68.26    5   4   72.28( 157)    0   0  |    0   2  |   68.20  221 |   68.29  218 |   68.46  218 |   71.60  161  HORIZON
 220  American University     =  68.23    5   6   74.21( 101)    0   0  |    0   1  |   68.30  217 |   68.25  219 |   67.90  229 |   69.01  215  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 221  Boston University       =  68.21    6   4   69.70( 250)    0   0  |    0   0  |   68.26  219 |   68.25  220 |   67.90  230 |   69.68  202  PATRIOT
 222  Monmouth                =  68.20    1   9   78.13(  36)    0   1  |    0   3  |   68.21  220 |   68.15  222 |   68.20  226 |   67.01  249  CAA
 223  Utah Tech               =  68.12    2   6   79.36(  27)    0   1  |    0   1  |   67.99  225 |   68.06  226 |   68.74  212 |   69.22  210  BIG SKY
 224  Idaho State             =  68.10    2   6   77.33(  44)    0   1  |    0   1  |   68.03  223 |   68.09  225 |   68.44  220 |   67.16  246  BIG SKY
 225  Long Beach State        =  68.09    4   6   74.75(  88)    0   1  |    0   1  |   68.05  222 |   68.09  224 |   68.23  225 |   69.65  204  BIG WEST
 226  UMass Lowell            =  67.92    6   5   71.63( 177)    0   0  |    0   1  |   68.02  224 |   68.02  227 |   67.34  239 |   67.73  239  AM. EAST
 227  Tarleton State          =  67.91    3   4   73.67( 114)    0   0  |    0   1  |   67.82  228 |   68.01  228 |   68.17  227 |   69.44  207  UAC
 228  Harvard                 =  67.89    1   8   71.91( 172)    0   1  |    0   1  |   67.84  227 |   67.78  231 |   68.30  222 |   66.06  266  IVY
 229  Eastern Washington      =  67.73    1   8   79.89(  24)    0   0  |    0   0  |   67.61  233 |   67.94  229 |   67.82  232 |   68.94  216  BIG SKY
 230  Tulane                  =  67.72    4   6   66.87( 322)    0   0  |    0   0  |   67.71  230 |   67.66  233 |   67.87  231 |   66.24  264  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 231  Drexel                  =  67.70    4   5   70.03( 234)    0   1  |    0   1  |   67.69  232 |   67.69  232 |   67.77  233 |   69.18  212  CAA
 232  Montana                 =  67.68    2   6   77.64(  39)    0   1  |    0   1  |   67.47  236 |   68.11  223 |   67.77  234 |   69.06  213  BIG SKY
 233  Chattanooga             =  67.66    4   4   68.83( 275)    0   1  |    0   1  |   67.81  229 |   67.82  230 |   66.78  248 |   66.01  268  SOCON
 234  North Dakota State      =  67.62    2  10   74.36(  98)    0   0  |    0   1  |   67.47  237 |   67.51  236 |   68.46  217 |   67.63  243  SUMMIT
 235  Bethune-Cookman         =  67.59    0   9   83.61(   9)    0   2  |    0   3  |   67.70  231 |   67.63  234 |   67.09  241 |   63.50  302  SWAC
 236  Bradley                 =  67.55    2   7   69.83( 240)    0   0  |    0   0  |   67.46  238 |   67.44  238 |   68.12  228 |   68.39  228  MVC
 237  Evansville              =  67.53    5   4   69.72( 247)    0   0  |    0   1  |   67.57  234 |   67.45  237 |   67.49  236 |   67.91  236  MVC
 238  Oral Roberts            =  67.50    3   4   77.33(  43)    0   0  |    0   2  |   67.50  235 |   67.58  235 |   67.38  238 |   67.80  238  SUMMIT
 239  Jacksonville State      =  67.33    4   6   69.75( 244)    0   1  |    0   1  |   67.29  239 |   67.35  239 |   67.48  237 |   68.47  226  CUSA
 240  Northeastern            =  67.26    4   7   73.88( 108)    0   1  |    0   1  |   67.27  241 |   67.27  240 |   67.17  240 |   66.98  250  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 241  Houston Christian       =  67.24    5   3   65.00( 353)    0   0  |    0   0  |   67.29  240 |   67.25  241 |   66.99  244 |   66.87  254  SOUTHLAND
 242  Indiana State           =  67.15    3   5   66.48( 330)    0   0  |    0   0  |   67.07  242 |   67.06  242 |   67.62  235 |   66.82  257  MVC
 243  Northern Colorado       =  67.09    3   5   71.98( 169)    0   1  |    0   1  |   66.85  247 |   67.00  243 |   68.32  221 |   71.19  170  BIG SKY
 244  Northern Arizona        =  66.96    2   6   78.20(  35)    0   1  |    0   1  |   67.05  243 |   66.96  245 |   66.57  254 |   65.02  283  BIG SKY
 245  Georgia State           =  66.92    3   7   68.25( 295)    0   0  |    0   0  |   66.98  244 |   66.99  244 |   66.49  257 |   62.70  316  SUN BELT
 246  Lipscomb                =  66.89    3   7   75.84(  66)    0   0  |    0   4  |   66.88  245 |   66.87  247 |   67.00  243 |   68.22  230  ATLANTIC SUN
 247  UC Riverside            =  66.86    2   5   72.55( 151)    0   0  |    0   0  |   66.87  246 |   66.93  246 |   66.69  250 |   66.40  261  BIG WEST
 248  Charleston Southern     =  66.74    4   6   69.18( 262)    0   0  |    0   0  |   66.72  248 |   66.72  248 |   66.89  245 |   66.83  256  BIG SOUTH
 249  Georgia Southern        =  66.71    4   7   69.20( 261)    0   0  |    0   0  |   66.63  249 |   66.70  251 |   67.08  242 |   66.84  255  SUN BELT
 250  East Carolina           =  66.57    4   6   65.69( 341)    0   0  |    0   0  |   66.59  250 |   66.59  252 |   66.44  258 |   65.24  280  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 251  Longwood                =  66.56    5   4   69.24( 260)    0   0  |    0   0  |   66.54  251 |   66.55  253 |   66.66  251 |   68.66  222  BIG SOUTH
 252  Milwaukee               =  66.51    1   9   80.77(  16)    0   1  |    0   3  |   66.52  252 |   66.71  249 |   66.09  264 |   64.92  285  HORIZON
 253  Bellarmine              =  66.48    5   6   74.49(  92)    0   2  |    0   2  |   66.46  253 |   66.48  254 |   66.55  255 |   68.72  221  ATLANTIC SUN
 254  Southern Miss           =  66.43    4   6   70.11( 230)    0   1  |    0   1  |   66.42  254 |   66.41  255 |   66.51  256 |   67.82  237  SUN BELT
 255  North Dakota            =  66.24    5   5   70.10( 231)    0   0  |    0   1  |   66.15  256 |   66.25  256 |   66.61  253 |   68.19  231  SUMMIT
 256  Abilene Christian       =  66.14    3   4   71.25( 195)    0   0  |    0   0  |   66.10  257 |   66.10  259 |   66.38  259 |   68.00  235  UAC
 257  UNC Asheville           =  66.13    3   6   71.38( 191)    0   0  |    0   1  |   66.02  258 |   66.01  260 |   66.78  247 |   66.94  252  BIG SOUTH
 258  North Carolina A&T      =  66.06    4   3   63.27( 364)    0   0  |    0   0  |   66.16  255 |   65.79  265 |   66.12  263 |   65.32  278  CAA
 259  Oakland                 =  66.04    1  11   84.10(   7)    0   2  |    0   5  |   65.84  259 |   66.16  258 |   66.65  252 |   68.09  233  HORIZON
 260  Northern Kentucky       =  65.98    4   5   70.03( 233)    0   1  |    0   2  |   65.47  268 |   66.71  250 |   66.84  246 |   69.94  199  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 261  Wofford                 =  65.84    3   7   71.90( 173)    0   0  |    0   2  |   65.75  262 |   65.82  262 |   66.25  260 |   66.37  263  SOCON
 262  Winthrop                =  65.83    1   8   67.94( 302)    0   1  |    0   1  |   65.68  264 |   65.68  267 |   66.76  249 |   64.88  286  BIG SOUTH
 263  Missouri State          =  65.79    2   4   68.93( 268)    0   0  |    0   0  |   65.58  267 |   66.18  257 |   65.94  266 |   68.18  232  CUSA
 264  Vermont                 =  65.77    2   9   70.85( 208)    0   1  |    0   1  |   65.77  261 |   65.81  263 |   65.70  267 |   63.84  297  AM. EAST
 265  Central Michigan        =  65.74    3   6   73.77( 110)    0   0  |    0   0  |   65.77  260 |   65.91  261 |   65.30  279 |   66.94  253  MAC
 266  South Dakota            =  65.73    4   7   68.85( 274)    0   1  |    0   1  |   65.59  266 |   65.80  264 |   66.14  262 |   65.50  277  SUMMIT
 267  Northwestern State      =  65.70    2   6   77.27(  46)    0   0  |    0   1  |   65.65  265 |   65.63  268 |   66.00  265 |   65.53  276  SOUTHLAND
 268  Cal State Bakersfield   =  65.61    4   4   68.37( 289)    0   0  |    0   0  |   65.73  263 |   65.71  266 |   64.96  282 |   64.22  291  BIG WEST
 269  Sacramento State        =  65.40    0   6   76.76(  54)    0   0  |    0   0  |   65.39  269 |   65.40  269 |   65.46  274 |   63.72  300  BIG WEST
 270  Dartmouth               =  65.40    2   5   67.91( 303)    0   0  |    0   0  |   65.36  270 |   65.39  270 |   65.62  271 |   64.10  294  IVY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 271  Presbyterian            =  65.22    2   7   74.57(  90)    0   0  |    0   2  |   65.18  271 |   65.15  274 |   65.53  273 |   65.07  282  BIG SOUTH
 272  Weber State             =  65.21    3   7   73.49( 117)    0   1  |    0   1  |   64.97  275 |   65.22  272 |   66.23  261 |   68.34  229  BIG SKY
 273  Marist                  =  65.16    3   6   65.39( 346)    0   0  |    0   0  |   65.10  272 |   65.04  276 |   65.66  268 |   65.61  272  METRO
 274  Omaha                   =  65.12    3   6   75.15(  78)    0   3  |    0   3  |   64.93  276 |   65.31  271 |   65.58  272 |   67.06  248  SUMMIT
 275  Quinnipiac              =  65.07    2   7   68.11( 298)    0   1  |    0   1  |   64.99  273 |   65.05  275 |   65.46  275 |   64.52  289  METRO
 276  SIU Edwardsville        =  65.00    3   6   70.20( 225)    0   1  |    0   2  |   64.98  274 |   64.82  279 |   65.37  277 |   65.56  275  OVC
 277  Fairfield               =  64.98    6   4   65.80( 339)    0   0  |    0   0  |   64.74  279 |   65.17  273 |   65.63  270 |   68.56  224  METRO
 278  Iona                    =  64.93    5   6   65.48( 344)    0   1  |    0   1  |   64.88  277 |   64.95  277 |   65.10  280 |   66.10  265  METRO
 279  Grambling               =  64.79    3   5   73.61( 116)    0   1  |    0   1  |   64.81  278 |   64.79  280 |   64.72  285 |   65.74  270  SWAC
 280  Coastal Carolina        =  64.77    4   6   70.66( 213)    0   1  |    0   2  |   64.55  281 |   64.93  278 |   65.41  276 |   66.97  251  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 281  Robert Morris           =  64.76    1   9   74.88(  84)    0   0  |    0   1  |   64.62  280 |   64.62  281 |   65.64  269 |   66.67  259  HORIZON
 282  LSU New Orleans         =  64.48    1   7   73.88( 106)    0   2  |    0   3  |   64.35  287 |   64.35  285 |   65.32  278 |   65.57  274  SOUTHLAND
 283  Purdue Fort Wayne       =  64.45    4   5   66.93( 321)    0   0  |    0   0  |   64.40  285 |   64.56  282 |   64.44  288 |   66.58  260  HORIZON
 284  Lindenwood              =  64.43    1   7   73.25( 129)    0   1  |    0   2  |   64.46  282 |   63.99  290 |   65.09  281 |   63.51  301  OVC
 285  SE Louisiana            =  64.42    5   5   75.75(  68)    0   1  |    0   3  |   64.29  288 |   64.49  283 |   64.88  283 |   69.73  200  SOUTHLAND
 286  IU Indianapolis         =  64.42    5   5   68.23( 296)    0   0  |    0   0  |   64.43  283 |   64.46  284 |   64.25  292 |   65.69  271  HORIZON
 287  Ball State              =  64.38    2   6   72.13( 163)    0   0  |    0   2  |   64.38  286 |   64.30  286 |   64.55  286 |   64.00  295  MAC
 288  Long Island University  =  64.23    1  10   75.57(  71)    0   0  |    0   0  |   64.20  289 |   64.19  288 |   64.41  290 |   64.94  284  NEC
 289  Nicholls                =  64.21    1   8   72.54( 152)    0   0  |    0   1  |   64.17  290 |   64.17  289 |   64.48  287 |   64.19  293  SOUTHLAND
 290  Jacksonville            =  64.18    1   8   78.42(  32)    0   2  |    0   3  |   64.11  293 |   64.19  287 |   64.43  289 |   62.04  321  ATLANTIC SUN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 291  Lehigh                  =  64.16    4   5   66.51( 328)    0   0  |    0   1  |   64.42  284 |   63.49  298 |   64.26  291 |   64.76  288  PATRIOT
 292  East Texas A&M          =  64.06    3   6   77.19(  48)    0   0  |    0   0  |   64.17  291 |   63.98  291 |   63.73  299 |   67.67  240  SOUTHLAND
 293  Eastern Kentucky        =  63.96    1   6   74.38(  97)    0   0  |    0   1  |   64.14  292 |   63.59  297 |   63.83  297 |   63.72  299  UAC
 294  Lafayette               =  63.92    3   7   68.50( 283)    0   0  |    0   0  |   63.93  294 |   63.92  292 |   63.88  296 |   61.77  324  PATRIOT
 295  Incarnate Word          =  63.90    0  10   78.64(  30)    0   1  |    0   2  |   63.76  296 |   63.69  294 |   64.87  284 |   62.90  314  SOUTHLAND
 296  Southeast Missouri Stat =  63.89    1   8   75.73(  69)    0   0  |    0   1  |   63.88  295 |   63.79  293 |   64.09  295 |   64.22  292  OVC
 297  UNC Greensboro          =  63.62    2   6   69.39( 255)    0   0  |    0   0  |   63.64  298 |   63.63  295 |   63.53  301 |   62.23  319  SOCON
 298  Kansas City             =  63.53    5   6   67.27( 314)    0   0  |    0   0  |   63.66  297 |   63.61  296 |   62.84  309 |   61.42  335  SUMMIT
 299  Louisiana               =  63.42    1   6   73.16( 133)    0   0  |    0   1  |   63.40  299 |   63.34  300 |   63.66  300 |   62.34  318  SUN BELT
 300  Prairie View A&M        =  63.34    0   7   84.82(   6)    0   1  |    0   4  |   63.38  300 |   63.33  301 |   63.20  304 |   61.69  327  SWAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 301  Little Rock             =  63.34    2   6   71.62( 178)    0   0  |    0   0  |   63.34  301 |   63.38  299 |   63.26  303 |   63.01  313  UAC
 302  UMBC                    =  63.29    4   7   71.43( 184)    0   0  |    0   2  |   63.15  302 |   63.14  303 |   64.19  293 |   67.33  245  AM. EAST
 303  Saint Peter's           =  63.03    2   7   68.83( 276)    0   0  |    0   0  |   62.86  303 |   62.81  306 |   64.14  294 |   63.78  298  METRO
 304  Southern Utah           =  62.91    0   9   76.51(  55)    0   1  |    0   1  |   62.83  304 |   62.86  304 |   63.31  302 |   61.98  323  BIG SKY
 305  Brown                   =  62.86    3   8   65.54( 343)    0   0  |    0   0  |   62.82  305 |   62.83  305 |   63.09  307 |   61.74  325  IVY
 306  Sacred Heart            =  62.78    3   6   66.37( 332)    0   0  |    0   0  |   62.71  307 |   62.76  307 |   63.13  306 |   63.22  308  METRO
 307  Central Connecticut     =  62.73    4   4   68.35( 291)    0   0  |    0   0  |   62.41  309 |   63.22  302 |   63.15  305 |   66.04  267  NEC
 308  Wagner                  =  62.72    0   8   88.49(   2)    0   3  |    0   4  |   62.74  306 |   62.59  311 |   62.90  308 |   63.27  306  NEC
 309  Alabama A&M             =  62.70    3   4   68.59( 281)    0   0  |    0   0  |   62.69  308 |   62.75  308 |   62.64  310 |   63.49  303  SWAC
 310  Navy                    =  62.48    4   6   65.78( 340)    0   0  |    0   0  |   62.10  312 |   62.69  309 |   63.73  298 |   68.06  234  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 311  Mercyhurst              =  62.23    4   6   71.22( 197)    0   1  |    0   2  |   62.20  311 |   62.12  314 |   62.56  312 |   65.21  281  NEC
 312  Stetson                 =  62.21    0   7   86.77(   3)    0   3  |    0   3  |   62.22  310 |   62.16  313 |   62.26  315 |   62.23  320  ATLANTIC SUN
 313  Fairleigh Dickinson     =  62.19    5   4   71.40( 187)    0   1  |    0   1  |   61.93  314 |   62.60  310 |   62.57  311 |   66.40  262  NEC
 314  New Hampshire           =  61.88    5   6   68.71( 280)    0   0  |    0   1  |   61.98  313 |   61.94  315 |   61.36  325 |   63.13  311  AM. EAST
 315  The Citadel             =  61.81    3   6   71.14( 201)    0   0  |    0   0  |   61.80  316 |   61.78  317 |   61.89  319 |   61.72  326  SOCON
 316  Morehead State          =  61.75    2   7   70.89( 206)    0   1  |    0   1  |   61.63  319 |   61.64  322 |   62.49  314 |   63.08  312  OVC
 317  North Alabama           =  61.72    2   5   77.83(  37)    0   1  |    0   1  |   61.83  315 |   61.81  316 |   61.10  328 |   62.54  317  UAC
 318  Air Force               =  61.70    5   4   65.90( 338)    0   0  |    0   0  |   61.73  317 |   61.67  319 |   61.63  323 |   63.94  296  MOUNTAIN WEST
 319  Cleveland State         =  61.66    3   5   71.57( 181)    0   0  |    0   1  |   61.31  324 |   62.34  312 |   61.91  318 |   64.41  290  HORIZON
 320  Hampton                 =  61.66    0   9   73.93( 103)    0   0  |    0   0  |   61.63  320 |   61.64  321 |   61.84  320 |   61.54  333  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 321  Bryant                  =  61.66    3   7   71.39( 190)    0   0  |    0   0  |   61.72  318 |   61.76  318 |   61.21  327 |   61.58  330  AM. EAST
 322  Le Moyne                =  61.64    2   8   71.54( 182)    0   1  |    0   2  |   61.62  321 |   61.49  323 |   61.98  316 |   61.56  331  NEC
 323  Chicago State           =  61.51    4   8   75.85(  65)    0   1  |    0   2  |   61.58  322 |   61.14  327 |   61.94  317 |   64.86  287  NEC
 324  Southern                =  61.42    0   8   88.53(   1)    0   3  |    0   6  |   61.33  323 |   61.43  324 |   61.79  321 |   63.41  304  SWAC
 325  West Florida            =  61.17    1   7   71.98( 168)    0   0  |    0   1  |   61.23  325 |   61.21  325 |   60.84  332 |   59.20  348  ATLANTIC SUN
 326  North Florida           =  61.16    3   5   71.42( 185)    0   2  |    0   2  |   61.18  326 |   61.17  326 |   61.09  329 |   63.14  309  ATLANTIC SUN
 327  Detroit Mercy           =  61.09    1   8   73.93( 104)    0   1  |    0   2  |   60.51  332 |   61.65  320 |   62.55  313 |   65.30  279  HORIZON
 328  Bucknell                =  60.93    3   9   72.89( 139)    0   1  |    0   1  |   60.86  328 |   60.78  328 |   61.50  324 |   63.33  305  PATRIOT
 329  South Carolina Upstate  =  60.81    3   7   65.05( 351)    0   0  |    0   0  |   60.65  330 |   60.68  330 |   61.75  322 |   61.55  332  BIG SOUTH
 330  Maine                   =  60.70    4   8   69.05( 265)    0   0  |    0   0  |   60.73  329 |   60.72  329 |   60.55  334 |   61.65  328  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 331  West Georgia            =  60.62    1   6   70.00( 236)    0   0  |    0   0  |   60.47  333 |   60.64  331 |   61.22  326 |   61.30  338  UAC
 332  UTSA                    =  60.60    4   6   68.11( 299)    0   0  |    0   1  |   61.00  327 |   59.90  340 |   60.17  336 |   62.89  315  AMERICAN
 333  VMI                     =  60.51    4   5   64.57( 357)    0   0  |    0   1  |   60.64  331 |   60.51  332 |   59.95  340 |   58.82  349  SOCON
 334  Stonehill               =  60.44    2   6   74.46(  93)    0   1  |    0   1  |   60.32  336 |   60.45  334 |   60.93  331 |   61.99  322  NEC
 335  Manhattan               =  60.41    4   7   65.30( 348)    0   1  |    0   1  |   60.39  334 |   60.09  338 |   61.08  330 |   61.40  336  METRO
 336  New Haven               =  60.30    3   6   67.04( 320)    0   0  |    0   0  |   60.33  335 |   60.21  336 |   60.32  335 |   61.63  329  NEC
 337  Alabama State           =  60.28    1   6   82.30(  10)    0   1  |    0   2  |   60.32  337 |   60.28  335 |   60.13  337 |   63.22  307  SWAC
 338  Binghamton              =  60.14    5   5   66.04( 336)    0   0  |    0   0  |   60.22  338 |   60.19  337 |   59.74  341 |   61.34  337  AM. EAST
 339  Mount St. Mary's        =  59.98    3   6   64.86( 355)    0   0  |    0   0  |   59.59  341 |   60.49  333 |   60.72  333 |   63.13  310  METRO
 340  Southern Indiana        =  59.95    1   8   69.94( 239)    0   1  |    0   1  |   59.94  339 |   59.94  339 |   59.97  339 |   58.24  352  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 341  Army                    =  59.86    4   6   63.84( 361)    0   1  |    0   1  |   59.91  340 |   59.66  341 |   59.99  338 |   61.25  339  PATRIOT
 342  North Carolina Central  =  59.04    0   8   73.41( 122)    0   0  |    0   1  |   59.09  342 |   59.08  343 |   58.72  347 |   55.47  360  MEAC
 343  Norfolk State           =  59.01    1   9   74.74(  89)    0   0  |    0   1  |   58.77  344 |   59.25  342 |   59.60  342 |   60.45  342  MEAC
 344  Niagara                 =  58.90    4   6   64.87( 354)    0   2  |    0   2  |   58.81  343 |   58.87  344 |   59.37  343 |   60.68  341  METRO
 345  UAlbany                 =  58.77    3   8   65.19( 350)    0   0  |    0   0  |   58.74  345 |   58.66  345 |   59.08  344 |   59.90  343  AM. EAST
 346  Texas Southern          =  58.69    0   8   80.50(  20)    0   0  |    0   2  |   58.63  346 |   58.66  346 |   58.98  345 |   59.37  346  SWAC
 347  South Carolina State    =  58.34    3   6   68.44( 286)    0   0  |    0   0  |   58.42  347 |   58.27  347 |   58.14  350 |   59.37  347  MEAC
 348  UL Monroe               =  58.22    0  10   78.48(  31)    0   1  |    0   3  |   58.37  348 |   58.01  351 |   57.97  351 |   55.39  361  SUN BELT
 349  Delaware State          =  58.15    2   7   65.05( 352)    0   0  |    0   0  |   58.18  349 |   58.19  348 |   57.96  352 |   55.67  359  MEAC
 350  Eastern Illinois        =  58.11    0  10   80.63(  18)    0   3  |    0   4  |   58.06  351 |   58.01  350 |   58.53  349 |   58.68  350  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 351  Jackson State           =  58.02    2   7   83.80(   8)    0   2  |    0   4  |   58.11  350 |   58.07  349 |   57.50  353 |   61.48  334  SWAC
 352  NJIT                    =  57.87    3  10   71.15( 200)    0   0  |    0   0  |   57.68  353 |   57.78  353 |   58.86  346 |   60.94  340  AM. EAST
 353  Loyola Maryland         =  57.86    1   7   70.96( 204)    0   1  |    0   1  |   57.70  352 |   57.85  352 |   58.53  348 |   59.50  345  PATRIOT
 354  Western Illinois        =  57.32    1   9   69.27( 259)    0   1  |    0   2  |   57.37  354 |   57.29  354 |   57.16  355 |   53.77  363  OVC
 355  Coppin State            =  56.97    0   9   79.66(  25)    0   0  |    0   0  |   57.06  355 |   57.06  356 |   56.45  357 |   53.05  364  MEAC
 356  Maryland Eastern Shore  =  56.81    0  10   76.43(  57)    0   0  |    0   0  |   56.76  356 |   57.11  355 |   56.47  356 |   56.82  357  MEAC
 357  Holy Cross              =  56.59    1   9   67.09( 318)    0   0  |    0   0  |   56.43  358 |   56.48  358 |   57.46  354 |   57.67  354  PATRIOT
 358  Mississippi Valley Stat =  56.57    0   9   86.44(   4)    0   2  |    0   3  |   56.64  357 |   56.70  357 |   56.02  359 |   50.64  365  SWAC
 359  Gardner-Webb            =  56.15    1   7   72.83( 143)    0   2  |    0   2  |   56.15  359 |   56.19  359 |   56.06  358 |   54.56  362  BIG SOUTH
 360  Morgan State            =  55.56    2   7   63.75( 362)    0   0  |    0   0  |   55.43  360 |   55.78  360 |   55.70  360 |   57.07  356  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.91]                                               [  3.89]       [  3.90]       [  4.01]       [  3.02]
 361  Canisius                =  54.86    3   7   63.99( 360)    0   0  |    0   0  |   54.67  362 |   54.86  361 |   55.67  361 |   58.54  351  METRO
 362  Rider                   =  54.80    2  10   71.19( 199)    0   2  |    0   2  |   54.68  361 |   54.72  362 |   55.50  362 |   57.52  355  METRO
 363  Florida A&M             =  53.14    0   9   71.39( 189)    0   0  |    0   1  |   52.94  363 |   52.90  363 |   54.48  363 |   57.69  353  SWAC
 364  Alcorn State            =  51.01    0  10   80.57(  19)    0   1  |    0   3  |   50.68  364 |   51.48  364 |   51.52  364 |   56.12  358  SWAC
 365  Arkansas-Pine Bluff     =  47.64    0  11   86.10(   5)    0   2  |    0   7  |   47.00  365 |   48.56  365 |   48.64  365 |   59.88  344  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         86.38     16   Vanderbilt
   2  BIG 12                      86.28     16   Houston
   3  BIG TEN                     85.27     18   Illinois
   4  BIG EAST                    84.27     11   St. John's
   5  ACC                         83.58     18   Duke
   6  PAC-12                      81.20      9   Utah State
   7  A10                         76.41     14   Saint Louis
   8  MOUNTAIN WEST               74.94     10   New Mexico
   9  WCC                         74.47     10   Saint Mary's
  10  AMERICAN                    73.56     13   Wichita State
  11  MVC                         72.40     11   Murray State
  12  CUSA                        71.09     10   Sam Houston
  13  MAC                         70.52     12   Akron
  14  BIG WEST                    70.27     12   UC Santa Barbara
  15  CAA                         69.43     13   UNC Wilmington
  16  IVY                         69.23      8   Yale
  17  SOUTHLAND                   68.51     12   McNeese
  18  BIG SKY                     68.43     11   Montana State
  19  SUN BELT                    68.33     14   Arkansas State
  20  SOCON                       67.56     11   Furman
  21  SUMMIT                      67.53      8   St. Thomas
  22  HORIZON                     66.62     12   Wright State
  23  BIG SOUTH                   66.44      9   High Point
  24  UAC                         66.21      9   Central Arkansas
  25  ATLANTIC SUN                65.02      8   Florida Gulf Coast
  26  OVC                         63.82      9   UT Martin
  27  PATRIOT                     63.25     10   Colgate
  28  METRO                       62.84     13   Siena
  29  AM. EAST                    62.00      9   UMass Lowell
  30  NEC                         62.00      9   Long Island University
  31  MEAC                        59.23      8   Howard
  32  SWAC                        58.77     12   Bethune-Cookman
```
