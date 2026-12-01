# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-11-29. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 November 29 Sunday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.74 = 8.7 points. The chance of winning is about
NORMDIST(margin / 11.8): favoured by 8.7, the home team wins 77% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
   1  LSU                     = 122.08    9   0   65.46( 306)    0   0  |    2   0  |  122.56    1 |  121.46    1 |  121.21    1 |  114.99    4  SEC
   2  South Carolina          = 120.88    9   0   89.86(   8)    4   0  |    5   0  |  121.05    2 |  120.58    2 |  120.70    2 |  119.05    1  SEC
   3  UConn                   = 115.83    5   3  103.64(   1)    3   3  |    3   3  |  115.70    3 |  116.15    4 |  115.81    4 |  111.82    5  BIG EAST
   4  Texas                   = 115.73    8   0   72.28( 175)    1   0  |    2   0  |  115.50    4 |  116.18    3 |  115.87    3 |  115.47    3  SEC
   5  Michigan                = 114.84    7   0   75.83( 117)    1   0  |    3   0  |  114.90    5 |  114.99    5 |  114.30    5 |  110.19    6  BIG TEN
   6  USC                     = 109.63    7   1   80.24(  52)    1   1  |    1   1  |  110.07    6 |  109.34    6 |  108.34    6 |   99.62   18  BIG TEN
   7  UCLA                    = 108.12    8   0   79.38(  64)    1   0  |    3   0  |  108.10    7 |  108.07    7 |  108.32    7 |  116.66    2  BIG TEN
   8  Oklahoma                = 107.73    8   0   65.27( 311)    1   0  |    2   0  |  107.75    8 |  107.84    8 |  107.42    9 |  105.04    8  SEC
   9  Kentucky                = 107.57    8   0   68.45( 251)    0   0  |    2   0  |  107.53   10 |  107.68    9 |  107.51    8 |  102.90   10  SEC
  10  Duke                    = 107.50    6   1   76.90(  96)    0   1  |    1   1  |  107.58    9 |  107.41   10 |  107.31   10 |  103.27    9  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
  11  Maryland                = 105.40    6   1   75.12( 128)    0   1  |    1   1  |  105.52   11 |  105.45   11 |  104.77   11 |  100.86   15  BIG TEN
  12  Notre Dame              = 105.13    7   0   73.84( 151)    0   0  |    2   0  |  105.44   12 |  104.92   13 |  104.22   13 |  101.51   14  ACC
  13  TCU                     = 105.09   10   0   64.97( 316)    0   0  |    1   0  |  105.14   13 |  105.16   12 |  104.76   12 |  101.80   12  BIG 12
  14  Vanderbilt              = 104.04    8   1   65.06( 315)    0   1  |    0   1  |  104.11   14 |  104.16   14 |  103.52   14 |  100.08   16  SEC
  15  Nebraska                = 103.59    7   0   65.48( 304)    0   0  |    0   0  |  103.88   15 |  103.20   15 |  103.07   16 |   97.55   22  BIG TEN
  16  Louisville              = 103.32   10   0   65.10( 313)    1   0  |    1   0  |  103.54   17 |  102.92   16 |  103.08   15 |  105.16    7  ACC
  17  Illinois                = 103.14    6   0   68.81( 245)    0   0  |    0   0  |  103.60   16 |  102.47   18 |  102.43   18 |   95.80   26  BIG TEN
  18  Iowa                    = 102.83    7   1   77.65(  80)    1   1  |    1   1  |  102.86   18 |  102.83   17 |  102.69   17 |  101.86   11  BIG TEN
  19  Ohio State              = 101.85    6   2   75.50( 124)    0   2  |    1   2  |  101.93   19 |  101.91   19 |  101.40   19 |   99.41   19  BIG TEN
  20  Tennessee               = 101.02    8   1   71.97( 187)    0   1  |    0   1  |  101.14   20 |  101.10   20 |  100.36   21 |   97.07   23  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
  21  Washington              = 100.35    8   0   71.60( 191)    1   0  |    1   0  |  100.55   21 |   99.57   22 |  100.97   20 |   98.07   21  BIG TEN
  22  Minnesota               =  99.50    8   0   76.49( 103)    0   0  |    0   0  |   99.47   22 |   99.42   23 |   99.77   22 |  101.51   13  BIG TEN
  23  North Carolina          =  99.49    7   2   83.13(  24)    0   2  |    1   2  |   99.37   24 |   99.70   21 |   99.65   23 |   99.92   17  ACC
  24  Baylor                  =  99.13    8   1   65.07( 314)    0   1  |    0   1  |   99.39   23 |   98.78   24 |   98.69   24 |   92.39   30  BIG 12
  25  Oklahoma State          =  97.72    8   2   71.32( 199)    0   1  |    2   1  |   97.65   25 |   97.89   25 |   97.70   25 |   90.12   40  BIG 12
  26  Michigan State          =  97.40    7   1   66.20( 297)    0   0  |    0   1  |   97.47   26 |   97.38   26 |   97.19   26 |   96.99   24  BIG TEN
  27  NC State                =  96.65    7   2   79.00(  67)    0   2  |    0   2  |   96.69   27 |   96.43   27 |   96.89   27 |   95.73   27  ACC
  28  Alabama                 =  95.60    8   2   61.19( 349)    0   1  |    0   1  |   95.50   29 |   95.76   28 |   95.75   28 |   89.65   41  SEC
  29  Mississippi State       =  95.44    7   1   70.86( 207)    0   1  |    1   1  |   95.53   28 |   95.55   29 |   94.82   30 |   92.13   32  SEC
  30  West Virginia           =  95.25    6   1   81.40(  34)    0   1  |    2   1  |   95.20   30 |   95.18   30 |   95.60   29 |   99.14   20  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
  31  Virginia Tech           =  94.43    8   0   67.46( 275)    0   0  |    1   0  |   94.48   31 |   94.45   31 |   94.19   31 |   94.91   29  ACC
  32  Indiana                 =  93.52    8   1   71.43( 196)    0   0  |    0   1  |   93.69   32 |   93.61   32 |   92.65   33 |   88.10   46  BIG TEN
  33  Ole Miss                =  93.42    6   1   66.60( 288)    0   1  |    0   1  |   93.42   33 |   93.43   33 |   93.40   32 |   96.31   25  SEC
  34  Butler                  =  91.78    9   0   65.33( 309)    0   0  |    0   0  |   91.93   34 |   91.62   35 |   91.44   35 |   84.27   64  BIG EAST
  35  California              =  91.54    9   0   69.83( 224)    0   0  |    0   0  |   91.69   35 |   91.51   36 |   90.91   37 |   92.01   34  ACC
  36  Virginia                =  91.50    7   2   74.25( 142)    0   1  |    0   1  |   91.59   36 |   91.85   34 |   90.47   40 |   88.92   45  ACC
  37  Clemson                 =  91.41    9   1   65.30( 310)    0   1  |    0   1  |   91.47   37 |   91.37   37 |   91.25   36 |   90.80   38  ACC
  38  Oregon                  =  91.27    8   2   77.35(  84)    0   0  |    1   1  |   91.26   39 |   91.19   39 |   91.44   34 |   92.21   31  BIG TEN
  39  Arizona State           =  91.25    9   0   66.40( 294)    0   0  |    0   0  |   91.33   38 |   91.26   38 |   90.90   38 |   90.88   36  BIG 12
  40  Colorado                =  90.43    8   0   74.30( 140)    0   0  |    2   0  |   90.40   40 |   90.43   40 |   90.58   39 |   95.35   28  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
  41  St. John's              =  90.14    5   3   76.72(  99)    0   2  |    1   2  |   90.25   41 |   90.40   41 |   89.21   44 |   80.66   85  BIG EAST
  42  Miami                   =  89.85    8   1   63.12( 335)    0   1  |    0   1  |   89.86   42 |   89.88   43 |   89.74   41 |   89.16   44  ACC
  43  Columbia                =  89.79    6   3   86.90(  13)    0   3  |    1   3  |   89.79   43 |   89.91   42 |   89.54   42 |   91.89   35  IVY
  44  Georgia                 =  89.54    7   3   70.18( 219)    0   0  |    0   2  |   89.51   44 |   89.62   44 |   89.49   43 |   87.72   47  SEC
  45  BYU                     =  89.14    9   1   69.24( 236)    0   0  |    0   0  |   89.13   45 |   89.17   45 |   89.13   45 |   87.14   49  BIG 12
  46  Villanova               =  88.84    4   4   84.86(  19)    0   2  |    0   3  |   88.83   46 |   88.84   46 |   88.92   46 |   87.19   48  BIG EAST
  47  Florida                 =  88.51    5   3   76.43( 106)    0   0  |    0   1  |   88.47   47 |   88.48   47 |   88.74   47 |   84.94   60  SEC
  48  Princeton               =  87.81    7   2   82.38(  28)    0   1  |    1   1  |   87.82   48 |   87.83   50 |   87.71   50 |   90.82   37  IVY
  49  South Dakota State      =  87.77    4   4   85.95(  16)    0   3  |    0   3  |   87.70   49 |   87.83   49 |   87.92   48 |   85.51   55  SUMMIT
  50  Rhode Island            =  87.71    4   3   80.53(  47)    0   0  |    0   3  |   87.68   50 |   87.88   48 |   87.49   51 |   84.11   66  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
  51  Utah                    =  87.70    6   2   71.73( 189)    0   1  |    0   2  |   87.68   51 |   87.70   51 |   87.76   49 |   84.97   59  BIG 12
  52  Texas Tech              =  87.31    7   2   74.11( 145)    0   1  |    0   1  |   87.41   52 |   87.17   52 |   87.15   53 |   90.67   39  BIG 12
  53  Iowa State              =  86.97    8   1   67.40( 276)    0   1  |    0   1  |   86.99   53 |   86.65   54 |   87.48   52 |   92.10   33  BIG 12
  54  Wisconsin               =  86.79    6   3   69.83( 225)    0   0  |    0   0  |   86.94   54 |   86.85   53 |   86.01   58 |   80.12   91  BIG TEN
  55  Syracuse                =  86.62    7   1   67.68( 268)    0   0  |    0   0  |   86.56   57 |   86.55   55 |   86.98   54 |   89.56   42  ACC
  56  Harvard                 =  86.57    7   4   79.67(  61)    0   1  |    0   2  |   86.91   55 |   85.96   57 |   86.22   57 |   84.04   67  IVY
  57  Kansas                  =  86.49    5   3   78.51(  73)    0   2  |    0   3  |   86.59   56 |   86.22   56 |   86.57   55 |   85.95   52  BIG 12
  58  Richmond                =  85.83    7   2   72.24( 177)    0   0  |    1   1  |   85.72   59 |   85.74   59 |   86.49   56 |   86.37   51  A10
  59  Fairfield               =  85.83    5   3   82.42(  27)    0   0  |    1   2  |   85.82   58 |   85.81   58 |   85.87   59 |   85.09   58  METRO
  60  James Madison           =  85.09    4   5   76.78(  98)    0   0  |    0   2  |   85.09   60 |   84.97   60 |   85.33   60 |   81.12   82  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
  61  Rutgers                 =  84.75    9   1   66.75( 285)    0   0  |    1   1  |   84.80   61 |   84.89   61 |   84.27   63 |   83.34   69  BIG TEN
  62  Pennsylvania            =  84.71    6   2   77.32(  86)    0   2  |    0   2  |   84.70   62 |   84.75   62 |   84.71   61 |   84.41   62  IVY
  63  Green Bay               =  84.57    4   3   81.32(  35)    0   2  |    0   2  |   84.64   63 |   84.71   63 |   84.00   64 |   81.28   80  HORIZON
  64  Kansas State            =  84.46    6   3   76.39( 107)    0   1  |    0   3  |   84.45   64 |   84.38   64 |   84.65   62 |   85.60   54  BIG 12
  65  Rice                    =  84.17    8   0   67.35( 277)    0   0  |    0   0  |   84.19   66 |   84.26   65 |   83.96   65 |   89.55   43  AMERICAN
  66  Auburn                  =  83.81    7   2   73.99( 149)    0   0  |    0   0  |   83.86   68 |   83.90   66 |   83.40   68 |   84.88   61  SEC
  67  Miami (OH)              =  83.80    6   1   71.58( 192)    0   0  |    0   0  |   83.92   67 |   83.67   68 |   83.49   67 |   83.87   68  MAC
  68  South Florida           =  83.73    6   3   77.17(  91)    0   0  |    1   1  |   83.74   69 |   83.71   67 |   83.71   66 |   83.11   71  AMERICAN
  69  Florida State           =  83.60    8   1   66.94( 282)    0   0  |    1   0  |   83.69   70 |   83.56   71 |   83.29   69 |   83.20   70  ACC
  70  Louisiana Tech          =  83.52    5   3   73.58( 154)    0   0  |    0   2  |   83.55   71 |   83.61   69 |   83.27   70 |   81.79   74  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
  71  Montana State           =  83.49    1   3   91.70(   5)    0   2  |    0   2  |   83.54   72 |   83.56   70 |   83.15   71 |   79.83   95  BIG SKY
  72  Pittsburgh              =  83.07    6   2   58.71( 358)    0   0  |    0   0  |   84.32   65 |   80.93   89 |   81.67   82 |   68.24  207  ACC
  73  Idaho                   =  82.68    4   1   74.88( 131)    0   0  |    0   0  |   82.44   76 |   83.26   72 |   82.63   74 |   81.54   78  BIG SKY
  74  Murray State            =  82.61    4   4   76.08( 111)    0   0  |    0   2  |   82.67   74 |   82.44   74 |   82.68   72 |   78.40  102  MVC
  75  Missouri                =  82.61    7   2   66.47( 291)    0   0  |    0   0  |   82.71   73 |   82.55   73 |   82.27   76 |   80.21   90  SEC
  76  Seton Hall              =  82.39    4   5   82.27(  29)    0   2  |    0   3  |   82.35   78 |   82.33   76 |   82.68   73 |   80.23   89  BIG EAST
  77  Saint Joseph's          =  82.27    3   3   84.37(  22)    0   2  |    0   2  |   82.35   77 |   82.15   78 |   82.12   77 |   81.16   81  A10
  78  Georgia Tech            =  82.23    5   4   78.60(  71)    0   1  |    1   4  |   82.20   79 |   82.24   77 |   82.32   75 |   82.74   72  ACC
  79  Arkansas                =  82.09    8   0   65.35( 307)    0   0  |    0   0  |   82.48   75 |   81.27   86 |   81.95   78 |   85.27   57  SEC
  80  Portland                =  82.04    4   2   73.33( 159)    0   0  |    0   1  |   82.07   80 |   82.07   80 |   81.84   81 |   78.21  104  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
  81  Davidson                =  82.03    3   5   77.17(  90)    0   1  |    0   4  |   82.01   82 |   82.12   79 |   81.94   79 |   75.22  127  A10
  82  Illinois State          =  81.99    7   0   69.37( 233)    0   0  |    0   0  |   82.04   81 |   82.05   81 |   81.65   83 |   84.18   65  MVC
  83  Santa Clara             =  81.96    6   2   75.75( 120)    0   0  |    0   1  |   81.98   83 |   81.97   82 |   81.85   80 |   85.41   56  WCC
  84  Creighton               =  81.74    5   3   80.48(  49)    0   1  |    1   1  |   81.67   86 |   82.39   75 |   80.86   90 |   81.72   75  BIG EAST
  85  UNLV                    =  81.61    3   4   81.88(  31)    0   1  |    0   3  |   81.70   84 |   81.63   85 |   81.20   84 |   79.31   98  MOUNTAIN WEST
  86  Abilene Christian       =  81.59    6   1   69.36( 234)    0   1  |    0   1  |   81.68   85 |   81.67   84 |   81.04   85 |   80.74   84  UAC
  87  Tulane                  =  81.58    6   1   60.92( 350)    0   0  |    0   1  |   81.59   87 |   81.86   83 |   80.99   87 |   77.83  109  AMERICAN
  88  George Mason            =  81.12    6   4   76.52( 102)    0   1  |    0   2  |   81.14   88 |   81.11   88 |   81.02   86 |   81.68   76  A10
  89  Loyola Marymount        =  81.02    6   1   68.11( 257)    0   0  |    0   0  |   81.10   89 |   81.19   87 |   80.38   92 |   80.42   87  WCC
  90  Army                    =  80.78    5   2   77.73(  78)    0   1  |    0   1  |   80.93   90 |   80.72   90 |   80.24   93 |   79.92   92  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
  91  Houston                 =  80.75    8   1   62.10( 344)    0   1  |    0   1  |   80.86   91 |   80.41   92 |   80.89   89 |   79.30   99  BIG 12
  92  North Dakota State      =  80.53    2   5   78.89(  69)    0   0  |    0   1  |   80.46   92 |   80.48   91 |   80.91   88 |   76.76  115  SUMMIT
  93  Gonzaga                 =  80.16    5   4   76.04( 113)    0   0  |    0   1  |   80.06   94 |   80.13   93 |   80.67   91 |   80.54   86  PAC-12
  94  Temple                  =  80.13    5   1   75.05( 130)    0   0  |    0   0  |   80.22   93 |   80.07   94 |   79.84   94 |   81.65   77  AMERICAN
  95  Marshall                =  79.73    4   2   77.03(  95)    0   2  |    0   2  |   79.77   96 |   79.71   97 |   79.56   96 |   82.52   73  SUN BELT
  96  California Baptist      =  79.72    5   2   72.18( 180)    0   0  |    0   0  |   79.85   95 |   79.89   96 |   78.83  100 |   77.57  112  BIG WEST
  97  Oregon State            =  79.58    3   4   76.87(  97)    0   1  |    0   1  |   79.59   98 |   79.56   98 |   79.58   95 |   77.26  113  PAC-12
  98  Georgetown              =  79.45    4   5   74.28( 141)    0   0  |    0   2  |   79.68   97 |   78.87  102 |   79.49   97 |   74.58  136  BIG EAST
  99  Stanford                =  79.37    6   4   79.85(  58)    0   1  |    0   2  |   79.09  101 |   79.97   95 |   79.48   98 |   85.79   53  ACC
 100  Grand Canyon            =  79.23    5   2   75.97( 114)    0   0  |    1   0  |   79.39  100 |   79.20   99 |   78.60  102 |   80.89   83  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 101  Missouri State          =  79.15    6   2   70.47( 214)    0   1  |    0   1  |   79.40   99 |   79.11  100 |   78.18  104 |   79.50   97  CUSA
 102  Arizona                 =  78.75    6   2   77.20(  88)    0   2  |    0   2  |   78.83  103 |   78.85  103 |   78.23  103 |   84.36   63  BIG 12
 103  UC Irvine               =  78.73    4   2   68.87( 243)    0   1  |    0   1  |   78.83  104 |   78.27  106 |   79.14   99 |   77.93  108  BIG WEST
 104  Monmouth                =  78.66    5   2   70.60( 211)    0   1  |    0   1  |   78.94  102 |   78.63  104 |   77.55  110 |   75.09  132  CAA
 105  Colorado State          =  78.52    5   3   64.49( 321)    0   0  |    0   0  |   78.31  107 |   78.87  101 |   78.76  101 |   75.96  120  PAC-12
 106  Marquette               =  78.22    5   4   75.37( 126)    0   2  |    0   2  |   78.27  108 |   78.35  105 |   77.79  106 |   79.90   94  BIG EAST
 107  Liberty                 =  78.10    3   3   78.29(  74)    0   0  |    0   1  |   78.51  106 |   77.34  110 |   77.74  107 |   73.97  142  CUSA
 108  High Point              =  77.97    4   4   72.02( 185)    0   0  |    0   0  |   78.59  105 |   76.69  113 |   77.71  109 |   73.50  146  BIG SOUTH
 109  Massachusetts           =  77.71    3   5   80.73(  44)    0   2  |    0   2  |   77.82  109 |   77.61  109 |   77.42  111 |   75.19  129  MAC
 110  DePaul                  =  77.66    9   1   63.27( 333)    0   1  |    0   1  |   77.71  110 |   77.73  107 |   77.28  112 |   78.90  101  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 111  Xavier                  =  77.49    5   3   72.96( 165)    0   0  |    0   0  |   77.61  111 |   77.62  108 |   76.75  114 |   74.57  137  BIG EAST
 112  Purdue                  =  77.32    6   2   66.93( 284)    0   0  |    0   0  |   77.27  114 |   77.12  112 |   77.94  105 |   81.52   79  BIG TEN
 113  Coastal Carolina        =  77.25    3   3   78.24(  75)    0   0  |    0   2  |   77.31  113 |   77.19  111 |   77.06  113 |   75.58  124  SUN BELT
 114  Southern Indiana        =  77.22    1   5   85.10(  18)    0   1  |    0   2  |   77.37  112 |   76.60  116 |   77.72  108 |   71.53  171  OVC
 115  Florida Gulf Coast      =  76.76    3   5   80.52(  48)    0   2  |    0   3  |   76.97  115 |   76.64  114 |   76.11  121 |   72.06  162  ATLANTIC SUN
 116  UC Santa Barbara        =  76.61    4   2   71.62( 190)    0   0  |    0   1  |   76.93  116 |   76.14  119 |   76.10  122 |   75.04  134  BIG WEST
 117  Fresno State            =  76.50    5   1   71.10( 203)    0   0  |    0   1  |   76.61  118 |   76.44  118 |   76.16  120 |   78.02  107  PAC-12
 118  San Diego State         =  76.49    4   5   72.04( 184)    0   0  |    0   2  |   76.47  119 |   76.56  117 |   76.45  116 |   75.90  121  PAC-12
 119  San Francisco           =  76.49    5   1   69.25( 235)    0   0  |    0   1  |   76.78  117 |   75.89  122 |   76.37  117 |   78.13  105  WCC
 120  Memphis                 =  76.45    6   1   72.30( 174)    0   0  |    1   1  |   76.45  121 |   76.61  115 |   76.17  119 |   80.28   88  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 121  Texas State             =  76.20    8   0   60.31( 353)    0   0  |    0   0  |   76.46  120 |   75.90  121 |   75.63  124 |   74.50  138  PAC-12
 122  Lehigh                  =  75.82    4   4   76.37( 109)    0   1  |    0   1  |   75.96  122 |   75.73  125 |   75.38  127 |   72.76  155  PATRIOT
 123  Texas A&M               =  75.79    8   0   59.16( 356)    0   0  |    0   0  |   75.62  127 |   75.72  126 |   76.61  115 |   86.50   50  SEC
 124  UIC                     =  75.76    7   2   69.55( 229)    0   1  |    0   1  |   75.71  123 |   75.81  123 |   75.87  123 |   77.69  110  MVC
 125  SMU                     =  75.62    8   2   66.09( 299)    0   0  |    1   0  |   75.64  125 |   75.65  127 |   75.48  126 |   76.93  114  ACC
 126  Wake Forest             =  75.59    6   3   61.30( 347)    0   0  |    0   1  |   75.71  124 |   74.99  131 |   76.18  118 |   71.96  164  ACC
 127  Belmont                 =  75.55    2   7   84.83(  20)    0   2  |    0   4  |   75.53  128 |   75.79  124 |   75.21  129 |   75.05  133  MVC
 128  Northwestern            =  75.48    4   5   73.03( 164)    0   0  |    0   1  |   75.46  130 |   75.47  129 |   75.58  125 |   73.18  151  BIG TEN
 129  Toledo                  =  75.45    5   3   73.72( 153)    0   1  |    0   2  |   75.50  129 |   75.52  128 |   75.11  131 |   76.21  118  MAC
 130  UC San Diego            =  75.34    3   2   71.50( 194)    0   1  |    0   1  |   75.12  133 |   75.92  120 |   75.20  130 |   75.21  128  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 131  Washington State        =  75.25    2   5   86.09(  15)    0   1  |    0   3  |   75.62  126 |   74.83  133 |   74.44  138 |   71.91  166  PAC-12
 132  George Washington       =  75.20    4   3   74.82( 133)    0   0  |    0   1  |   75.28  131 |   75.23  130 |   74.84  134 |   75.02  135  A10
 133  Northern Colorado       =  75.06    3   2   77.18(  89)    0   1  |    0   2  |   75.18  132 |   74.61  135 |   75.35  128 |   76.34  116  BIG SKY
 134  UC Davis                =  74.74    4   4   74.19( 143)    0   0  |    0   0  |   74.65  134 |   74.97  132 |   74.70  136 |   73.30  149  MOUNTAIN WEST
 135  Southern Miss           =  74.65    6   2   67.28( 280)    0   0  |    0   1  |   74.55  137 |   74.76  134 |   74.85  133 |   75.58  125  SUN BELT
 136  Cincinnati              =  74.58    4   4   73.17( 160)    0   1  |    0   1  |   74.58  135 |   74.54  138 |   74.64  137 |   75.60  123  BIG 12
 137  Jacksonville            =  74.53    1   3   80.22(  53)    0   0  |    0   1  |   74.57  136 |   74.55  137 |   74.33  139 |   71.98  163  ATLANTIC SUN
 138  Tulsa                   =  74.28    5   2   59.38( 354)    1   0  |    1   0  |   74.04  141 |   74.59  136 |   74.76  135 |   73.26  150  AMERICAN
 139  North Texas             =  74.25    4   1   62.13( 343)    0   0  |    0   0  |   74.13  140 |   74.09  141 |   75.03  132 |   78.36  103  AMERICAN
 140  Dayton                  =  74.23    4   3   76.53( 101)    0   0  |    0   1  |   74.25  139 |   74.23  139 |   74.12  141 |   75.11  131  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 141  Sacramento State        =  74.04    4   2   66.50( 290)    0   0  |    0   0  |   74.34  138 |   73.53  146 |   73.72  147 |   70.85  177  BIG WEST
 142  Youngstown State        =  73.96    2   3   71.18( 201)    0   0  |    0   1  |   74.01  142 |   74.09  140 |   73.51  149 |   69.77  193  HORIZON
 143  UCF                     =  73.93    9   2   64.34( 324)    0   0  |    0   1  |   73.85  143 |   73.96  143 |   74.20  140 |   78.95  100  BIG 12
 144  South Dakota            =  73.85    4   3   67.60( 271)    0   0  |    0   0  |   73.83  144 |   74.01  142 |   73.64  148 |   73.14  152  SUMMIT
 145  St. Thomas              =  73.71    4   2   71.34( 198)    0   0  |    0   0  |   73.80  145 |   73.51  147 |   73.74  146 |   73.72  144  SUMMIT
 146  Middle Tennessee        =  73.63    4   3   79.75(  60)    0   1  |    0   1  |   73.56  147 |   73.65  144 |   73.90  142 |   78.03  106  CUSA
 147  Pepperdine              =  73.58    2   4   74.81( 134)    0   0  |    0   1  |   73.63  146 |   73.54  145 |   73.46  150 |   70.71  178  WCC
 148  UTSA                    =  73.51    4   3   71.99( 186)    0   0  |    0   0  |   73.48  149 |   73.44  148 |   73.80  144 |   75.14  130  AMERICAN
 149  Ball State              =  73.43    2   5   80.54(  46)    0   2  |    0   2  |   73.48  148 |   73.16  152 |   73.75  145 |   75.27  126  MAC
 150  New Mexico              =  73.26    2   4   75.62( 122)    0   0  |    0   2  |   73.13  153 |   73.22  151 |   73.86  143 |   71.69  170  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 151  Towson                  =  73.24    3   4   81.66(  33)    0   2  |    0   3  |   73.33  151 |   73.29  149 |   72.77  157 |   70.30  184  CAA
 152  App State               =  73.18    5   2   70.24( 218)    0   0  |    0   0  |   73.28  152 |   73.25  150 |   72.62  159 |   74.39  139  SUN BELT
 153  Ohio                    =  73.14    3   1   73.51( 157)    0   0  |    0   1  |   73.13  154 |   73.14  153 |   73.16  153 |   75.74  122  MAC
 154  Eastern Washington      =  73.10    2   3   79.34(  66)    0   0  |    0   0  |   73.33  150 |   72.68  157 |   72.88  156 |   71.15  174  BIG SKY
 155  Idaho State             =  73.04    4   4   72.94( 166)    0   0  |    0   1  |   73.05  155 |   73.07  154 |   72.96  155 |   73.07  154  BIG SKY
 156  Binghamton              =  72.93    6   3   73.56( 155)    0   0  |    0   0  |   72.89  156 |   72.86  156 |   73.22  152 |   76.19  119  AM. EAST
 157  Eastern Kentucky        =  72.90    4   2   65.54( 303)    0   0  |    0   0  |   72.80  157 |   72.89  155 |   73.34  151 |   73.89  143  UAC
 158  La Salle                =  72.73    3   3   80.26(  51)    0   0  |    1   1  |   72.74  158 |   72.52  158 |   73.09  154 |   76.27  117  A10
 159  VCU                     =  72.57    4   4   66.59( 289)    0   1  |    0   2  |   72.73  159 |   72.37  161 |   72.21  164 |   67.02  216  A10
 160  UMBC                    =  72.49    4   4   68.59( 248)    0   0  |    0   0  |   72.63  160 |   72.39  160 |   72.05  167 |   68.13  208  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 161  Elon                    =  72.27    3   3   74.03( 147)    0   0  |    0   1  |   72.36  161 |   72.14  162 |   72.12  165 |   69.77  194  CAA
 162  Vermont                 =  72.06    5   3   71.11( 202)    0   0  |    0   1  |   72.00  162 |   71.93  166 |   72.58  160 |   77.66  111  AM. EAST
 163  Southern Utah           =  71.97    2   3   72.21( 178)    0   0  |    0   0  |   71.88  163 |   72.49  159 |   71.38  173 |   67.54  211  BIG SKY
 164  Central Arkansas        =  71.95    2   3   70.16( 220)    0   1  |    0   1  |   71.83  167 |   72.05  163 |   72.29  163 |   69.96  190  UAC
 165  Boise State             =  71.94    4   3   66.14( 298)    0   0  |    0   0  |   71.87  164 |   71.90  167 |   72.34  162 |   72.21  159  PAC-12
 166  Austin Peay             =  71.88    2   2   64.69( 320)    0   0  |    0   0  |   71.84  166 |   71.97  165 |   71.88  170 |   69.19  198  UAC
 167  Charleston              =  71.88    4   2   71.01( 205)    0   1  |    0   2  |   71.76  169 |   71.78  170 |   72.55  161 |   79.90   93  CAA
 168  Troy                    =  71.84    2   5   77.34(  85)    0   1  |    0   2  |   71.77  168 |   71.98  164 |   71.84  171 |   74.00  141  SUN BELT
 169  East Tennessee State    =  71.77    6   2   66.68( 287)    0   1  |    0   2  |   71.86  165 |   71.84  168 |   71.26  174 |   73.40  148  SOCON
 170  Arkansas State          =  71.53    2   5   70.05( 223)    0   0  |    0   0  |   71.32  172 |   71.39  173 |   72.67  158 |   70.23  186  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 171  Providence              =  71.49    3   6   69.65( 227)    0   1  |    0   1  |   71.40  170 |   71.41  172 |   72.01  168 |   67.53  212  BIG EAST
 172  Drexel                  =  71.28    4   4   72.26( 176)    0   0  |    0   1  |   71.28  173 |   71.37  174 |   71.11  175 |   70.52  182  CAA
 173  Hawai'i                 =  71.28    2   7   80.04(  55)    0   0  |    0   3  |   71.21  174 |   71.23  175 |   71.65  172 |   71.92  165  MOUNTAIN WEST
 174  San Diego               =  71.26    5   3   70.91( 206)    0   0  |    0   1  |   71.35  171 |   71.42  171 |   70.55  179 |   70.54  181  WCC
 175  Sam Houston             =  71.25    2   2   74.86( 132)    0   0  |    0   0  |   71.19  175 |   71.03  177 |   71.92  169 |   72.30  158  CUSA
 176  Western Illinois        =  71.22    4   1   64.16( 327)    0   1  |    0   1  |   70.78  178 |   71.78  169 |   72.07  166 |   79.60   96  OVC
 177  Radford                 =  71.00    3   3   76.38( 108)    0   1  |    0   2  |   71.03  176 |   71.04  176 |   70.79  177 |   71.72  168  BIG SOUTH
 178  Howard                  =  70.66    2   7   75.97( 115)    0   0  |    0   0  |   70.74  179 |   70.67  178 |   70.32  184 |   67.24  215  MEAC
 179  Fairleigh Dickinson     =  70.64    3   5   90.39(   7)    0   4  |    0   4  |   71.01  177 |   70.06  185 |   70.12  185 |   72.21  160  NEC
 180  Chattanooga             =  70.50    4   3   67.81( 265)    0   0  |    0   1  |   70.45  181 |   70.56  179 |   70.61  178 |   69.43  196  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 181  Maine                   =  70.46    4   4   74.49( 138)    0   1  |    0   2  |   70.48  180 |   70.50  180 |   70.35  182 |   73.09  153  AM. EAST
 182  Boston College          =  70.42    5   4   68.10( 258)    0   0  |    0   1  |   70.36  182 |   70.33  182 |   70.83  176 |   70.19  187  ACC
 183  Holy Cross              =  70.32    3   4   75.23( 127)    0   0  |    0   1  |   70.31  183 |   70.35  181 |   70.34  183 |   72.36  157  PATRIOT
 184  Southern Illinois       =  70.22    5   2   66.43( 293)    0   0  |    0   1  |   70.18  184 |   70.18  183 |   70.45  180 |   70.08  189  MVC
 185  New Mexico State        =  70.02    4   4   70.51( 213)    0   0  |    0   0  |   70.10  185 |   70.17  184 |   69.42  192 |   65.72  234  CUSA
 186  Northern Iowa           =  69.85    1   6   81.13(  40)    0   1  |    0   2  |   69.83  186 |   69.91  187 |   69.84  187 |   69.85  191  MVC
 187  Stony Brook             =  69.71    4   1   63.54( 329)    0   0  |    0   0  |   69.79  187 |   69.83  188 |   69.16  195 |   69.84  192  CAA
 188  William & Mary          =  69.71    4   2   71.34( 197)    0   0  |    0   1  |   69.74  188 |   69.62  190 |   69.75  188 |   73.65  145  CAA
 189  Longwood                =  69.64    2   3   77.24(  87)    0   0  |    0   0  |   69.63  190 |   69.63  189 |   69.75  189 |   71.70  169  BIG SOUTH
 190  Bradley                 =  69.57    3   5   73.55( 156)    0   0  |    0   1  |   69.66  189 |   69.54  191 |   69.22  193 |   69.02  203  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 191  Georgia Southern        =  69.34    1   6   68.50( 250)    0   0  |    0   0  |   69.20  193 |   69.09  194 |   70.38  181 |   65.99  230  SUN BELT
 192  Penn State              =  69.25    1   7   79.85(  57)    0   1  |    0   2  |   69.14  194 |   69.07  195 |   70.05  186 |   70.50  183  BIG TEN
 193  Utah Valley             =  69.24    2   3   78.99(  68)    0   0  |    0   1  |   69.26  191 |   69.27  193 |   69.13  196 |   71.47  172  BIG WEST
 194  North Florida           =  69.19    5   2   70.79( 208)    0   0  |    0   0  |   69.24  192 |   69.33  192 |   68.69  199 |   71.18  173  ATLANTIC SUN
 195  Bryant                  =  69.10    6   1   62.55( 338)    0   0  |    0   0  |   68.85  197 |   70.01  186 |   68.45  201 |   72.71  156  AM. EAST
 196  Purdue Fort Wayne       =  68.95    3   4   70.24( 216)    0   0  |    0   0  |   68.83  198 |   68.86  198 |   69.63  190 |   70.25  185  HORIZON
 197  Charlotte               =  68.90    2   5   76.31( 110)    0   0  |    0   0  |   68.87  196 |   68.87  197 |   69.10  197 |   70.95  175  AMERICAN
 198  Robert Morris           =  68.90    4   4   69.47( 230)    0   0  |    0   1  |   68.81  199 |   68.95  196 |   69.19  194 |   69.13  202  HORIZON
 199  Western Michigan        =  68.84    3   3   68.74( 246)    0   0  |    0   0  |   68.93  195 |   68.32  202 |   69.44  191 |   66.44  224  MAC
 200  Pacific                 =  68.61    2   5   76.43( 105)    0   1  |    0   1  |   68.74  200 |   68.48  200 |   68.29  203 |   68.10  209  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 201  Western Kentucky        =  68.30    3   2   70.62( 210)    0   1  |    0   1  |   68.37  201 |   68.36  201 |   67.86  207 |   67.32  214  CUSA
 202  Old Dominion            =  68.18    3   4   70.55( 212)    0   0  |    0   1  |   68.11  202 |   68.05  204 |   68.70  198 |   72.06  161  SUN BELT
 203  Saint Louis             =  68.13    5   4   67.57( 273)    0   0  |    0   0  |   68.04  205 |   68.48  199 |   67.85  208 |   69.29  197  A10
 204  Eastern Michigan        =  68.12    0   7   84.23(  23)    0   1  |    0   3  |   68.06  204 |   68.00  205 |   68.64  200 |   63.66  261  MAC
 205  Bowling Green           =  68.03    3   3   67.34( 278)    0   0  |    0   0  |   68.06  203 |   68.09  203 |   67.79  211 |   69.18  199  MAC
 206  Navy                    =  67.89    3   4   74.68( 136)    0   1  |    0   1  |   67.92  209 |   67.97  207 |   67.61  212 |   71.82  167  PATRIOT
 207  Air Force               =  67.88    2   6   69.06( 238)    0   0  |    0   0  |   67.95  208 |   67.94  208 |   67.42  214 |   63.27  267  MOUNTAIN WEST
 208  Delaware                =  67.87    3   5   77.13(  93)    0   0  |    0   2  |   67.74  211 |   67.93  209 |   68.32  202 |   65.54  235  CUSA
 209  Furman                  =  67.86    3   4   65.70( 302)    0   0  |    0   0  |   67.96  207 |   67.48  213 |   68.17  204 |   63.23  268  SOCON
 210  Florida Atlantic        =  67.79    3   5   74.08( 146)    0   1  |    0   3  |   67.98  206 |   67.72  210 |   67.08  215 |   66.51  222  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 211  UAB                     =  67.71    2   3   67.58( 272)    0   0  |    0   1  |   67.60  212 |   67.99  206 |   67.61  213 |   67.49  213  AMERICAN
 212  Duquesne                =  67.64    6   1   62.51( 339)    0   1  |    0   1  |   67.58  213 |   67.70  211 |   67.79  210 |   74.17  140  A10
 213  Cleveland State         =  67.64    3   4   68.91( 242)    0   0  |    0   0  |   67.52  214 |   67.65  212 |   68.11  205 |   68.78  206  HORIZON
 214  UT Arlington            =  67.50    3   4   66.93( 283)    0   1  |    0   1  |   67.85  210 |   66.53  217 |   67.81  209 |   65.17  239  UAC
 215  Brown                   =  67.09    4   5   68.30( 253)    0   1  |    0   1  |   66.93  215 |   66.95  214 |   68.02  206 |   69.16  201  IVY
 216  Tarleton State          =  66.74    2   3   75.54( 123)    0   2  |    0   2  |   66.75  216 |   66.77  215 |   66.66  218 |   66.71  219  UAC
 217  North Alabama           =  66.58    2   3   89.45(  10)    0   1  |    0   3  |   66.59  217 |   66.66  216 |   66.38  220 |   69.16  200  UAC
 218  East Texas A&M          =  66.23    2   4   75.77( 119)    0   1  |    0   1  |   66.33  218 |   66.22  218 |   65.83  223 |   63.37  266  SOUTHLAND
 219  McNeese                 =  66.22    1   6   79.36(  65)    0   1  |    0   1  |   66.13  219 |   66.06  219 |   66.89  216 |   70.61  179  SOUTHLAND
 220  Florida International   =  66.03    2   4   67.66( 269)    0   0  |    0   1  |   65.92  222 |   65.93  222 |   66.68  217 |   65.51  236  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 221  St. Bonaventure         =  66.01    4   2   64.20( 325)    0   0  |    0   0  |   66.00  220 |   65.96  221 |   66.15  221 |   68.92  204  A10
 222  Akron                   =  65.91    2   6   78.21(  76)    0   1  |    0   2  |   65.94  221 |   65.97  220 |   65.66  226 |   62.38  276  MAC
 223  Hofstra                 =  65.71    2   3   72.09( 182)    0   0  |    0   0  |   65.74  223 |   65.73  225 |   65.58  227 |   65.11  241  CAA
 224  East Carolina           =  65.70    3   4   71.49( 195)    0   0  |    0   1  |   65.49  229 |   65.78  224 |   66.45  219 |   70.09  188  AMERICAN
 225  Montana                 =  65.69    1   4   82.19(  30)    0   0  |    0   1  |   65.67  224 |   65.70  226 |   65.74  225 |   64.77  246  BIG SKY
 226  Drake                   =  65.62    3   5   67.96( 261)    0   0  |    0   0  |   65.57  228 |   65.83  223 |   65.42  228 |   64.93  244  MVC
 227  Iona                    =  65.55    3   5   68.61( 247)    0   1  |    0   1  |   65.64  225 |   65.66  227 |   64.96  235 |   62.02  279  METRO
 228  Siena                   =  65.53    4   4   67.77( 266)    0   0  |    0   0  |   65.58  227 |   65.59  228 |   65.19  231 |   65.77  233  METRO
 229  Milwaukee               =  65.52    3   6   72.14( 181)    0   0  |    0   1  |   65.59  226 |   65.58  229 |   65.12  232 |   63.66  260  HORIZON
 230  Oral Roberts            =  65.23    1   6   87.30(  11)    0   2  |    0   3  |   64.99  231 |   65.46  230 |   65.85  222 |   64.07  252  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 231  Lindenwood              =  65.16    1   8   72.85( 168)    0   1  |    0   1  |   64.89  233 |   65.45  231 |   65.79  224 |   64.13  251  OVC
 232  Kansas City             =  64.94    2   5   73.94( 150)    0   1  |    0   1  |   65.10  230 |   64.79  236 |   64.51  240 |   63.38  265  SUMMIT
 233  Oakland                 =  64.89    2   4   81.29(  37)    0   0  |    0   1  |   64.90  232 |   64.84  235 |   64.97  234 |   66.19  228  HORIZON
 234  Yale                    =  64.79    4   2   60.75( 351)    0   0  |    0   0  |   64.78  234 |   64.86  234 |   64.71  237 |   63.98  255  IVY
 235  Kent State              =  64.64    1   5   70.14( 221)    0   0  |    0   1  |   64.31  238 |   65.03  232 |   65.31  230 |   65.99  229  MAC
 236  Lamar                   =  64.58    0   6   79.46(  63)    0   0  |    0   0  |   64.40  237 |   64.58  237 |   65.39  229 |   63.65  262  SOUTHLAND
 237  UTEP                    =  64.50    5   3   62.46( 340)    0   0  |    0   0  |   64.50  235 |   64.46  238 |   64.60  238 |   65.26  238  MOUNTAIN WEST
 238  Southern                =  64.44    0   6   99.11(   2)    0   4  |    0   4  |   64.07  240 |   64.94  233 |   65.09  233 |   66.27  227  SWAC
 239  Nicholls                =  64.41    1   5   73.74( 152)    0   0  |    0   1  |   64.46  236 |   64.43  239 |   64.12  245 |   59.83  297  SOUTHLAND
 240  IU Indianapolis         =  64.20    3   3   67.61( 270)    0   0  |    0   0  |   64.18  239 |   64.24  241 |   64.21  244 |   66.45  223  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 241  NJIT                    =  64.10    6   2   59.22( 355)    0   0  |    0   0  |   64.03  241 |   64.14  242 |   64.30  243 |   69.76  195  AM. EAST
 242  Norfolk State           =  64.08    3   3   72.70( 170)    0   1  |    0   1  |   63.87  244 |   64.40  240 |   64.35  241 |   70.87  176  MEAC
 243  Loyola Chicago          =  64.07    3   5   69.71( 226)    0   0  |    0   0  |   63.95  242 |   64.06  243 |   64.58  239 |   66.39  225  A10
 244  Stephen F. Austin       =  64.02    0   3   76.64( 100)    0   0  |    0   0  |   63.86  245 |   63.88  246 |   64.95  236 |   66.56  221  SOUTHLAND
 245  Wichita State           =  63.90    3   5   69.62( 228)    0   1  |    0   1  |   63.83  246 |   64.02  244 |   63.96  246 |   64.43  248  AMERICAN
 246  North Carolina A&T      =  63.76    0   6   79.93(  56)    0   1  |    0   1  |   63.90  243 |   63.70  248 |   63.27  251 |   60.93  285  CAA
 247  UAlbany                 =  63.62    6   2   61.25( 348)    0   0  |    0   1  |   63.49  248 |   63.53  250 |   64.31  242 |   73.41  147  AM. EAST
 248  Northern Arizona        =  63.58    0   5   84.62(  21)    0   1  |    0   2  |   63.72  247 |   63.63  249 |   62.88  259 |   61.62  281  BIG SKY
 249  Quinnipiac              =  63.37    2   6   66.98( 281)    0   0  |    0   1  |   63.10  255 |   63.85  247 |   63.58  247 |   64.91  245  METRO
 250  Indiana State           =  63.30    5   3   60.67( 352)    0   0  |    0   0  |   63.33  250 |   63.31  252 |   63.15  254 |   64.96  243  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 251  UNC Wilmington          =  63.29    2   2   57.43( 361)    0   0  |    0   0  |   63.43  249 |   63.37  251 |   62.58  262 |   57.25  314  CAA
 252  Seattle U               =  63.29    4   4   64.91( 317)    0   1  |    0   1  |   63.18  253 |   63.89  245 |   62.61  261 |   61.33  283  WCC
 253  San José State          =  63.14    3   4   78.54(  72)    0   2  |    0   3  |   63.23  251 |   63.16  253 |   62.70  260 |   63.61  264  MOUNTAIN WEST
 254  New Hampshire           =  63.13    4   4   59.09( 357)    0   0  |    0   0  |   63.19  252 |   62.99  257 |   63.14  255 |   60.62  286  AM. EAST
 255  SIU Edwardsville        =  63.10    2   3   65.48( 305)    0   0  |    0   0  |   63.14  254 |   63.12  254 |   62.89  258 |   63.23  269  OVC
 256  Loyola Maryland         =  63.09    2   4   63.54( 331)    0   0  |    0   0  |   63.08  256 |   63.10  256 |   63.14  256 |   60.02  293  PATRIOT
 257  Tennessee Tech          =  62.95    3   4   69.39( 232)    0   0  |    0   1  |   62.74  259 |   63.12  255 |   63.55  248 |   66.79  217  SOCON
 258  Samford                 =  62.85    2   5   80.84(  41)    0   0  |    0   2  |   62.81  258 |   62.82  259 |   63.06  257 |   65.44  237  SOCON
 259  Detroit Mercy           =  62.83    3   5   67.29( 279)    0   2  |    0   2  |   62.99  257 |   62.88  258 |   62.05  272 |   59.30  301  HORIZON
 260  UL Monroe               =  62.82    0   7   71.91( 188)    0   0  |    0   1  |   62.72  260 |   62.71  261 |   63.46  249 |   60.99  284  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 261  Northwestern State      =  62.76    2   4   85.29(  17)    0   2  |    0   2  |   62.68  261 |   62.71  260 |   63.22  252 |   67.67  210  SOUTHLAND
 262  Stetson                 =  62.62    1   7   78.70(  70)    0   1  |    0   3  |   62.51  264 |   62.46  264 |   63.38  250 |   63.79  257  ATLANTIC SUN
 263  Northeastern            =  62.59    3   4   64.39( 323)    0   0  |    0   0  |   62.58  263 |   62.70  262 |   62.43  265 |   61.46  282  CAA
 264  Dartmouth               =  62.53    3   1   61.69( 345)    0   0  |    0   0  |   62.62  262 |   62.64  263 |   61.93  276 |   63.85  256  IVY
 265  Buffalo                 =  62.43    4   4   68.26( 255)    0   0  |    0   1  |   62.47  265 |   62.38  265 |   62.38  266 |   64.03  254  MAC
 266  UT Rio Grande Valley    =  62.22    0   6   80.57(  45)    0   0  |    0   0  |   62.20  266 |   62.23  266 |   62.30  268 |   63.18  271  SOUTHLAND
 267  Cal State Fullerton     =  62.17    2   3   68.99( 239)    0   0  |    0   0  |   62.00  269 |   62.03  270 |   63.15  253 |   66.67  220  BIG WEST
 268  Morehead State          =  62.12    0   8   74.13( 144)    0   2  |    0   2  |   62.16  267 |   62.15  267 |   61.90  277 |   57.76  312  OVC
 269  Nevada                  =  62.02    0   7   72.81( 169)    0   0  |    0   0  |   61.98  270 |   62.03  271 |   62.16  269 |   59.04  304  MOUNTAIN WEST
 270  Louisiana               =  62.02    3   5   66.36( 295)    0   0  |    0   0  |   62.11  268 |   62.12  268 |   61.45  279 |   59.94  295  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 271  Wyoming                 =  61.96    3   5   74.66( 137)    0   0  |    0   1  |   61.95  271 |   61.66  275 |   62.54  264 |   68.89  205  MOUNTAIN WEST
 272  Bucknell                =  61.89    3   6   62.75( 336)    0   0  |    0   1  |   61.83  272 |   61.98  272 |   61.98  274 |   58.90  305  PATRIOT
 273  Saint Mary's            =  61.85    1   6   70.68( 209)    0   0  |    0   0  |   61.72  274 |   61.79  273 |   62.56  263 |   64.06  253  WCC
 274  Jackson State           =  61.83    1   5   77.48(  82)    0   0  |    0   1  |   61.80  273 |   61.78  274 |   62.05  271 |   59.36  300  SWAC
 275  Utah State              =  61.77    2   6   80.79(  43)    0   2  |    0   3  |   61.57  275 |   62.08  269 |   62.05  273 |   64.35  249  PAC-12
 276  Alabama A&M             =  61.68    2   5   80.81(  42)    0   1  |    0   3  |   61.56  276 |   61.61  278 |   62.33  267 |   65.79  232  SWAC
 277  Mercer                  =  61.62    4   2   63.54( 330)    0   0  |    0   1  |   61.54  277 |   61.62  276 |   61.97  275 |   66.71  218  SOCON
 278  Weber State             =  61.56    2   3   63.25( 334)    0   0  |    0   0  |   61.47  278 |   61.61  277 |   61.85  278 |   63.06  272  BIG SKY
 279  Winthrop                =  61.36    1   4   80.17(  54)    0   0  |    0   1  |   61.40  280 |   61.29  282 |   61.33  280 |   59.30  302  BIG SOUTH
 280  Western Carolina        =  61.36    4   2   61.32( 346)    0   0  |    0   0  |   61.42  279 |   61.41  280 |   60.97  283 |   60.10  292  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 281  Cal State Bakersfield   =  61.05    1   4   79.80(  59)    0   1  |    0   2  |   61.10  281 |   60.94  285 |   61.08  281 |   60.40  289  BIG WEST
 282  Jacksonville State      =  60.93    1   4   68.38( 252)    0   0  |    0   0  |   60.71  284 |   61.40  281 |   61.00  282 |   63.78  258  CUSA
 283  Incarnate Word          =  60.88    1   5   75.65( 121)    0   0  |    0   0  |   61.01  282 |   60.60  288 |   60.87  284 |   63.19  270  SOUTHLAND
 284  Central Michigan        =  60.77    1   7   86.10(  14)    0   3  |    0   4  |   60.52  288 |   60.65  286 |   62.10  270 |   70.54  180  MAC
 285  Omaha                   =  60.67    3   4   70.24( 217)    0   0  |    0   0  |   60.78  283 |   60.97  284 |   59.67  298 |   59.24  303  SUMMIT
 286  Little Rock             =  60.65    1   6   77.16(  92)    0   1  |    0   1  |   60.47  289 |   61.19  283 |   60.47  286 |   64.17  250  UAC
 287  Portland State          =  60.57    0   8   73.07( 162)    0   0  |    0   0  |   60.61  285 |   60.60  287 |   60.36  287 |   53.91  336  BIG SKY
 288  Northern Illinois       =  60.54    3   4   66.21( 296)    0   0  |    0   0  |   60.57  286 |   60.56  289 |   60.34  288 |   62.25  278  HORIZON
 289  Marist                  =  60.49    1   7   68.28( 254)    0   0  |    0   0  |   60.57  287 |   60.56  290 |   60.05  289 |   55.91  325  METRO
 290  Lipscomb                =  59.92    1   4   75.39( 125)    0   1  |    0   2  |   59.72  293 |   60.00  291 |   60.61  285 |   60.14  291  ATLANTIC SUN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 291  Fordham                 =  59.85    3   4   62.45( 341)    0   1  |    0   1  |   59.83  290 |   59.87  292 |   59.88  294 |   62.29  277  A10
 292  Utah Tech               =  59.79    1   4   72.92( 167)    0   0  |    0   0  |   59.79  292 |   59.69  296 |   59.98  291 |   62.68  273  BIG SKY
 293  Sacred Heart            =  59.78    0   6   72.36( 173)    0   0  |    0   1  |   59.80  291 |   59.78  294 |   59.71  296 |   53.24  340  METRO
 294  Cal State Northridge    =  59.69    1   4   75.91( 116)    0   0  |    0   0  |   59.64  295 |   59.72  295 |   59.88  293 |   63.65  263  BIG WEST
 295  Hampton                 =  59.69    0   5   76.07( 112)    0   0  |    0   0  |   59.14  300 |   61.41  279 |   58.81  307 |   56.78  317  CAA
 296  Canisius                =  59.49    3   5   67.89( 264)    0   0  |    0   0  |   59.66  294 |   59.38  297 |   58.97  306 |   58.83  306  METRO
 297  Grambling               =  59.43    1   6   74.75( 135)    0   0  |    0   0  |   59.41  296 |   59.24  299 |   59.89  292 |   58.74  307  SWAC
 298  UNC Greensboro          =  59.33    3   3   57.69( 360)    0   0  |    0   2  |   59.28  298 |   59.25  298 |   59.70  297 |   60.56  287  SOCON
 299  South Alabama           =  59.26    2   6   66.69( 286)    0   0  |    0   0  |   58.95  304 |   59.83  293 |   59.54  300 |   62.38  275  SUN BELT
 300  Wofford                 =  59.13    2   5   73.03( 163)    0   0  |    0   1  |   59.11  301 |   58.97  304 |   59.52  301 |   63.66  259  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 301  Southeast Missouri Stat =  59.12    2   7   77.72(  79)    0   2  |    0   2  |   59.33  297 |   58.13  313 |   60.05  290 |   65.03  242  OVC
 302  Manhattan               =  59.11    2   5   65.16( 312)    0   0  |    0   0  |   59.17  299 |   59.20  300 |   58.70  308 |   60.38  290  METRO
 303  Cornell                 =  59.10    3   4   65.34( 308)    0   1  |    0   1  |   58.98  303 |   59.17  302 |   59.47  303 |   61.89  280  IVY
 304  Campbell                =  59.05    1   8   70.31( 215)    0   0  |    0   1  |   58.95  305 |   58.96  305 |   59.63  299 |   59.70  298  CAA
 305  West Georgia            =  59.02    4   2   56.24( 362)    0   0  |    0   1  |   58.88  306 |   59.11  303 |   59.48  302 |   65.93  231  UAC
 306  Bethune-Cookman         =  59.00    3   4   63.59( 328)    0   0  |    0   1  |   59.04  302 |   59.17  301 |   58.51  310 |   56.82  316  SWAC
 307  Long Island University  =  58.90    1   6   76.48( 104)    0   0  |    0   0  |   58.87  307 |   58.95  306 |   58.97  305 |   58.16  310  NEC
 308  UC Riverside            =  58.86    0   5   74.02( 148)    0   0  |    0   0  |   58.67  309 |   58.77  309 |   59.84  295 |   60.43  288  BIG WEST
 309  Eastern Illinois        =  58.68    1   8   77.48(  81)    0   1  |    0   1  |   58.75  308 |   58.80  307 |   58.14  312 |   56.05  323  OVC
 310  UT Martin               =  58.57    2   6   81.16(  39)    0   0  |    0   3  |   58.51  311 |   58.46  311 |   59.07  304 |   66.38  226  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 311  Mercyhurst              =  58.43    1   6   68.57( 249)    0   1  |    0   1  |   58.51  310 |   58.49  310 |   57.98  314 |   53.35  339  NEC
 312  Boston University       =  58.17    1   6   63.31( 332)    0   0  |    0   0  |   58.06  312 |   58.19  312 |   58.63  309 |   56.09  321  PATRIOT
 313  Northern Kentucky       =  58.15    1   6   80.29(  50)    0   2  |    0   2  |   57.91  313 |   58.78  308 |   58.00  313 |   65.14  240  HORIZON
 314  Arkansas-Pine Bluff     =  57.67    1   6   78.07(  77)    0   0  |    0   1  |   57.84  314 |   57.47  319 |   57.33  318 |   56.70  318  SWAC
 315  South Carolina Upstate  =  57.66    3   3   65.92( 301)    0   0  |    0   1  |   57.82  315 |   57.54  318 |   57.22  319 |   59.92  296  BIG SOUTH
 316  Coppin State            =  57.55    1   6   77.36(  83)    0   2  |    0   2  |   57.66  316 |   57.58  316 |   57.01  322 |   59.38  299  MEAC
 317  Kennesaw State          =  57.51    2   3   68.19( 256)    0   0  |    0   1  |   57.09  321 |   57.98  314 |   58.40  311 |   64.62  247  CUSA
 318  Rider                   =  57.49    2   4   66.43( 292)    0   0  |    0   0  |   57.49  317 |   57.54  317 |   57.34  317 |   57.63  313  METRO
 319  Texas A&M-Corpus Christ =  57.30    1   3   81.70(  32)    0   1  |    0   1  |   57.09  322 |   57.83  315 |   57.18  320 |   55.78  327  SOUTHLAND
 320  Denver                  =  57.27    1   5   72.18( 179)    0   1  |    0   1  |   57.23  319 |   57.19  321 |   57.59  316 |   59.95  294  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 321  Wright State            =  57.26    0   6   71.10( 204)    0   1  |    0   1  |   57.28  318 |   57.29  320 |   57.15  321 |   55.65  329  HORIZON
 322  Georgia State           =  57.17    0   7   67.47( 274)    0   1  |    0   1  |   57.10  320 |   57.09  322 |   57.61  315 |   56.25  320  SUN BELT
 323  Queens University       =  56.70    2   4   67.93( 263)    0   1  |    0   2  |   56.71  324 |   56.74  323 |   56.58  325 |   57.01  315  ATLANTIC SUN
 324  Maryland Eastern Shore  =  56.60    0   8   87.20(  12)    0   0  |    0   4  |   56.48  326 |   56.69  324 |   56.93  323 |   62.56  274  MEAC
 325  American University     =  56.56    0   6   68.91( 240)    0   0  |    0   0  |   56.52  325 |   56.65  325 |   56.56  326 |   52.42  343  PATRIOT
 326  Lafayette               =  56.47    1   6   62.63( 337)    0   0  |    0   1  |   56.82  323 |   55.49  329 |   56.78  324 |   53.66  337  PATRIOT
 327  Cal Poly                =  56.05    1   3   89.72(   9)    0   2  |    0   2  |   56.11  327 |   56.06  326 |   55.78  328 |   57.89  311  BIG WEST
 328  Alabama State           =  55.69    0   5   75.06( 129)    0   0  |    0   1  |   55.61  328 |   55.62  327 |   56.19  327 |   55.87  326  SWAC
 329  Valparaiso              =  55.31    0   7   72.06( 183)    0   0  |    0   1  |   55.37  329 |   55.37  330 |   54.97  331 |   45.15  358  MVC
 330  Evansville              =  55.12    1   7   70.06( 222)    0   1  |    0   1  |   54.84  331 |   55.58  328 |   55.47  329 |   58.37  309  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 331  Tennessee State         =  54.85    2   6   68.08( 259)    0   2  |    0   2  |   55.24  330 |   54.03  334 |   54.70  334 |   54.63  334  OVC
 332  North Dakota            =  54.78    2   3   64.73( 319)    0   0  |    0   0  |   54.65  332 |   54.71  331 |   55.45  330 |   58.56  308  SUMMIT
 333  SE Louisiana            =  54.30    1   5   98.95(   3)    0   3  |    0   3  |   54.15  333 |   54.40  333 |   54.73  333 |   55.75  328  SOUTHLAND
 334  Saint Peter's           =  54.12    1   6   73.50( 158)    0   0  |    0   1  |   53.97  335 |   54.50  332 |   54.09  336 |   52.88  341  METRO
 335  Long Beach State        =  54.07    0   5   81.31(  36)    0   0  |    0   1  |   54.12  334 |   53.97  335 |   54.02  337 |   55.22  331  BIG WEST
 336  Houston Christian       =  53.89    0   6   81.21(  38)    0   0  |    0   0  |   53.81  336 |   53.76  336 |   54.43  335 |   56.08  322  SOUTHLAND
 337  Merrimack               =  53.73    0   8   71.55( 193)    0   0  |    0   1  |   53.55  337 |   53.57  337 |   54.78  332 |   56.43  319  METRO
 338  New Haven               =  53.22    1   5   68.91( 241)    0   1  |    0   2  |   53.25  338 |   53.29  338 |   52.93  338 |   51.23  348  NEC
 339  Stonehill               =  51.98    1   7   72.67( 171)    0   1  |    0   1  |   52.03  339 |   51.57  339 |   52.52  339 |   56.00  324  NEC
 340  West Florida            =  51.48    1   6   67.76( 267)    0   0  |    0   0  |   51.50  340 |   51.45  340 |   51.44  342 |   52.40  344  ATLANTIC SUN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 341  Morgan State            =  51.30    0   7   91.34(   6)    0   3  |    0   4  |   51.29  341 |   51.24  342 |   51.49  341 |   51.06  349  MEAC
 342  Colgate                 =  51.17    1   4   62.37( 342)    0   0  |    0   0  |   50.96  343 |   51.30  341 |   51.80  340 |   55.21  332  PATRIOT
 343  UNC Asheville           =  51.16    1   6   66.01( 300)    0   0  |    0   1  |   51.21  342 |   51.20  343 |   50.85  345 |   52.79  342  BIG SOUTH
 344  Gardner-Webb            =  50.94    0   7   64.19( 326)    0   1  |    0   1  |   50.88  344 |   50.98  344 |   51.15  343 |   49.21  354  BIG SOUTH
 345  Central Connecticut     =  50.51    3   6   64.73( 318)    0   0  |    0   0  |   50.53  345 |   50.25  346 |   50.89  344 |   52.05  345  NEC
 346  UMass Lowell            =  50.44    3   4   54.44( 363)    0   0  |    0   0  |   50.30  346 |   50.62  345 |   50.75  346 |   53.51  338  AM. EAST
 347  Alcorn State            =  50.28    0   5   82.71(  26)    0   0  |    0   2  |   50.24  347 |   50.24  347 |   50.54  348 |   55.61  330  SWAC
 348  Florida A&M             =  49.99    0   5   75.82( 118)    0   0  |    0   1  |   49.77  348 |   50.10  348 |   50.69  347 |   50.80  350  SWAC
 349  North Carolina Central  =  48.83    0   9   73.12( 161)    0   1  |    0   2  |   48.66  349 |   48.82  351 |   49.57  349 |   50.38  352  MEAC
 350  Delaware State          =  48.56    1   6   74.41( 139)    0   0  |    0   0  |   48.01  350 |   49.89  349 |   48.49  351 |   53.94  335  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 351  Charleston Southern     =  48.25    1   8   68.87( 244)    0   0  |    0   0  |   47.90  352 |   49.08  350 |   48.22  353 |   51.42  347  BIG SOUTH
 352  Le Moyne                =  48.04    1   6   72.67( 172)    0   1  |    0   2  |   47.99  351 |   47.93  352 |   48.45  352 |   49.03  355  NEC
 353  Mount St. Mary's        =  47.38    0   6   71.22( 200)    0   1  |    0   1  |   47.19  353 |   47.09  353 |   48.73  350 |   55.18  333  METRO
 354  South Carolina State    =  46.95    2   5   57.84( 359)    0   0  |    0   0  |   47.12  354 |   46.33  355 |   47.34  354 |   48.65  356  MEAC
 355  Texas Southern          =  46.40    0   8   82.99(  25)    0   2  |    0   2  |   45.99  355 |   46.90  354 |   47.22  355 |   51.64  346  SWAC
 356  Presbyterian            =  45.16    0   6   67.95( 262)    0   0  |    0   0  |   45.28  356 |   45.12  356 |   44.71  356 |   40.57  362  BIG SOUTH
 357  Chicago State           =  44.09    1   7   69.44( 231)    0   0  |    0   0  |   43.75  357 |   44.75  357 |   44.32  357 |   50.75  351  NEC
 358  LSU New Orleans         =  40.95    0   7   79.53(  62)    0   0  |    0   1  |   40.31  359 |   41.89  358 |   41.95  358 |   47.96  357  SOUTHLAND
 359  Bellarmine              =  40.80    0   5   77.09(  94)    0   1  |    0   1  |   40.85  358 |   40.72  361 |   40.74  360 |   39.96  363  ATLANTIC SUN
 360  Wagner                  =  40.20    0   5   69.08( 237)    0   0  |    0   2  |   39.40  360 |   41.19  359 |   41.77  359 |   49.73  353  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.75]       [  3.71]       [  3.81]       [  3.45]
 361  Mississippi Valley Stat =  39.39    0   8   68.06( 260)    0   0  |    0   0  |   38.68  362 |   40.91  360 |   39.61  361 |   44.22  360  SWAC
 362  Niagara                 =  38.96    1   7   64.47( 322)    0   1  |    0   1  |   38.69  361 |   39.23  362 |   39.61  362 |   44.91  359  METRO
 363  Prairie View A&M        =  38.38    0   2   93.68(   4)    0   1  |    0   1  |   38.32  363 |   38.13  363 |   39.07  363 |   43.84  361  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.87     16   LSU
   2  BIG TEN                     95.84     18   Michigan
   3  ACC                         89.30     18   Duke
   4  BIG 12                      88.06     16   TCU
   5  BIG EAST                    85.00     11   UConn
   6  IVY                         75.30      8   Columbia
   7  PAC-12                      75.16      9   Gonzaga
   8  A10                         74.24     14   Rhode Island
   9  AMERICAN                    74.01     13   Rice
  10  WCC                         71.74     10   Portland
  11  SUN BELT                    71.11     14   James Madison
  12  MAC                         70.19     12   Miami (OH)
  13  SUMMIT                      70.19      8   South Dakota State
  14  BIG SKY                     70.05     11   Montana State
  15  MOUNTAIN WEST               69.96     10   UNLV
  16  MVC                         69.54     11   Murray State
  17  CUSA                        69.28     10   Missouri State
  18  UAC                         68.76      9   Abilene Christian
  19  CAA                         67.76     13   Monmouth
  20  BIG WEST                    67.13     12   California Baptist
  21  AM. EAST                    66.48      9   Binghamton
  22  HORIZON                     66.45     12   Green Bay
  23  PATRIOT                     64.22     10   Army
  24  SOCON                       64.15      9   East Tennessee State
  25  OVC                         63.34      9   Southern Indiana
  26  ATLANTIC SUN                61.50      8   Florida Gulf Coast
  27  SOUTHLAND                   59.81     12   East Texas A&M
  28  METRO                       59.29     13   Fairfield
  29  BIG SOUTH                   59.24      9   High Point
  30  MEAC                        55.57      8   Howard
  31  SWAC                        53.68     12   Southern
  32  NEC                         52.89      9   Fairleigh Dickinson
```
