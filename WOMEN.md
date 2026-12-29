# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-28. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 28 Monday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.45 = 8.5 points. The chance of winning is about
NORMDIST(margin / 11.8): favoured by 8.5, the home team wins 76% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
   1  LSU                     = 122.03   15   0   66.84( 300)    2   0  |    3   0  |  122.33    1 |  121.84    1 |  121.10    2 |  117.87    3  SEC
   2  South Carolina          = 121.73   16   0   89.16(   4)    8   0  |    9   0  |  121.84    2 |  121.69    2 |  121.37    1 |  121.77    1  SEC
   3  Michigan                = 120.38   12   0   77.96(  56)    3   0  |    5   0  |  120.79    3 |  120.12    3 |  119.08    3 |  112.69    4  BIG TEN
   4  Texas                   = 114.87   16   0   78.89(  48)    5   0  |    6   0  |  114.83    4 |  115.23    4 |  114.36    4 |  119.34    2  SEC
   5  UConn                   = 114.25   10   5  101.46(   1)    5   5  |    5   5  |  114.39    5 |  114.35    5 |  113.48    5 |  110.04    5  BIG EAST
   6  USC                     = 112.20   13   1   86.18(   8)    4   1  |    5   1  |  112.67    6 |  112.26    6 |  110.09    6 |  106.72    7  BIG TEN
   7  Duke                    = 107.03    8   5   92.59(   3)    1   4  |    3   5  |  107.17    7 |  107.15    7 |  106.20    8 |  102.33   13  ACC
   8  UCLA                    = 106.68   10   3   86.94(   6)    1   3  |    4   3  |  106.66    9 |  106.55    8 |  107.03    7 |  109.43    6  BIG TEN
   9  Notre Dame              = 106.27   12   2   85.47(  10)    2   2  |    3   2  |  106.72    8 |  106.27    9 |  104.31   13 |  105.16    9  ACC
  10  Louisville              = 105.69   14   2   71.74( 169)    1   2  |    3   2  |  105.79   11 |  105.64   10 |  105.39   10 |  104.12   10  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
  11  Tennessee               = 105.57   13   3   71.49( 176)    1   2  |    1   3  |  105.79   10 |  105.13   13 |  105.49    9 |   96.83   26  SEC
  12  Oklahoma                = 104.98   12   2   70.36( 207)    2   1  |    4   1  |  104.99   13 |  105.30   11 |  104.36   12 |  101.53   16  SEC
  13  Kentucky                = 104.93   14   0   68.33( 263)    1   0  |    4   0  |  105.03   12 |  105.20   12 |  104.01   14 |  105.86    8  SEC
  14  Illinois                = 104.58   13   0   66.17( 313)    0   0  |    1   0  |  104.90   14 |  104.44   14 |  103.44   15 |   97.21   25  BIG TEN
  15  Vanderbilt              = 104.36   13   2   66.15( 314)    0   2  |    0   2  |  104.31   15 |  104.40   15 |  104.49   11 |   98.63   22  SEC
  16  Maryland                = 103.68   10   3   75.27(  90)    0   3  |    1   3  |  103.73   16 |  104.20   16 |  102.46   17 |   99.47   20  BIG TEN
  17  Iowa                    = 103.45   12   1   77.14(  67)    2   1  |    4   1  |  103.63   17 |  103.48   17 |  102.59   16 |  103.58   11  BIG TEN
  18  Nebraska                = 102.39   11   1   67.06( 292)    0   1  |    1   1  |  102.53   18 |  102.65   18 |  101.29   18 |   97.98   23  BIG TEN
  19  TCU                     = 101.61   14   1   69.79( 226)    0   1  |    1   1  |  101.86   19 |  101.82   19 |  100.13   20 |  102.44   12  BIG 12
  20  Ohio State              = 101.14   11   2   74.94(  95)    0   2  |    1   2  |  101.34   20 |  101.29   20 |  100.02   22 |  100.72   18  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
  21  Washington              = 101.07   12   1   71.37( 182)    1   1  |    1   1  |  101.33   21 |  100.47   21 |  101.06   19 |   97.53   24  BIG TEN
  22  Oklahoma State          =  99.87   11   4   76.92(  70)    0   3  |    1   3  |   99.86   22 |   99.88   22 |   99.87   23 |   91.83   35  BIG 12
  23  Minnesota               =  99.67   14   0   72.04( 162)    0   0  |    0   0  |   99.63   23 |   99.56   24 |  100.08   21 |  102.17   14  BIG TEN
  24  North Carolina          =  99.35   13   3   77.00(  68)    0   3  |    2   3  |   99.12   25 |   99.75   23 |   99.56   24 |   99.78   19  ACC
  25  Baylor                  =  99.34   12   2   69.56( 232)    0   2  |    0   2  |   99.53   24 |   99.40   25 |   98.46   26 |   93.02   32  BIG 12
  26  Michigan State          =  98.63   12   1   68.02( 271)    0   0  |    0   1  |   98.69   26 |   98.62   26 |   98.40   27 |   98.77   21  BIG TEN
  27  Virginia Tech           =  98.58   15   0   69.69( 229)    2   0  |    3   0  |   98.59   27 |   98.58   27 |   98.49   25 |  101.70   15  ACC
  28  West Virginia           =  97.28   12   1   77.56(  61)    0   1  |    0   1  |   97.22   28 |   97.19   28 |   97.72   28 |  101.07   17  BIG 12
  29  Mississippi State       =  95.36   13   1   70.84( 195)    0   1  |    2   1  |   95.42   30 |   95.50   29 |   94.84   32 |   94.91   28  SEC
  30  Miami                   =  95.34   13   3   68.75( 246)    0   3  |    1   3  |   95.59   29 |   94.72   32 |   95.43   29 |   91.28   37  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
  31  NC State                =  95.26   10   5   81.11(  29)    0   3  |    0   4  |   95.31   31 |   95.18   31 |   95.18   31 |   91.63   36  ACC
  32  Alabama                 =  95.19   13   3   61.86( 350)    0   1  |    0   1  |   95.07   32 |   95.44   30 |   95.22   30 |   85.54   57  SEC
  33  Indiana                 =  93.51   12   2   72.34( 153)    0   0  |    0   1  |   93.68   33 |   93.66   33 |   92.51   35 |   88.12   46  BIG TEN
  34  Ole Miss                =  93.38   12   2   66.87( 299)    0   1  |    1   1  |   93.52   34 |   92.94   34 |   93.54   33 |   95.08   27  SEC
  35  Oregon                  =  92.51   10   5   79.19(  45)    0   1  |    2   2  |   92.50   35 |   92.25   35 |   93.00   34 |   87.89   48  BIG TEN
  36  Arizona State           =  91.86   15   0   70.38( 206)    0   0  |    1   0  |   91.93   36 |   91.89   36 |   91.50   36 |   94.78   29  BIG 12
  37  Wisconsin               =  91.33   10   4   66.41( 309)    0   1  |    0   2  |   91.43   37 |   91.26   39 |   91.01   37 |   80.58   88  BIG TEN
  38  St. John's              =  91.20   12   3   73.21( 135)    0   2  |    0   2  |   91.40   39 |   91.41   38 |   89.91   42 |   85.90   54  BIG EAST
  39  Butler                  =  91.18   15   0   67.87( 273)    0   0  |    0   0  |   91.43   38 |   91.44   37 |   89.65   44 |   89.23   42  BIG EAST
  40  BYU                     =  90.55   13   2   71.82( 167)    0   0  |    0   1  |   90.70   40 |   90.41   41 |   90.21   38 |   87.94   47  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
  41  Montana State           =  90.38    6   3   85.59(   9)    0   2  |    1   2  |   90.44   41 |   90.42   40 |   90.05   40 |   88.27   44  BIG SKY
  42  California              =  90.14   13   1   72.23( 155)    0   1  |    0   1  |   90.33   42 |   90.26   42 |   89.11   45 |   92.36   34  ACC
  43  Columbia                =  89.92   11   3   83.60(  12)    0   3  |    1   3  |   89.90   43 |   90.04   44 |   89.81   43 |   94.07   30  IVY
  44  Fairfield               =  89.79   10   4   77.55(  62)    0   0  |    1   2  |   89.75   44 |   89.73   45 |   90.08   39 |   85.69   56  METRO
  45  Georgia                 =  89.45   12   3   67.73( 277)    0   0  |    0   1  |   89.37   46 |   89.35   46 |   89.99   41 |   87.25   51  SEC
  46  Green Bay               =  89.33    9   3   80.85(  31)    0   2  |    2   2  |   89.45   45 |   89.20   48 |   89.03   46 |   86.70   53  HORIZON
  47  Virginia                =  89.26   11   5   73.21( 134)    0   2  |    0   3  |   89.10   48 |   90.21   43 |   88.23   52 |   84.86   61  ACC
  48  Clemson                 =  89.20   13   3   66.89( 298)    0   3  |    0   3  |   89.34   47 |   89.30   47 |   88.38   49 |   91.05   40  ACC
  49  Princeton               =  88.71   11   3   82.07(  22)    0   1  |    0   1  |   88.73   49 |   88.66   50 |   88.73   47 |   91.20   38  IVY
  50  Utah                    =  88.60    9   4   71.97( 163)    0   1  |    0   4  |   88.68   50 |   88.61   51 |   88.25   51 |   83.19   76  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
  51  Rhode Island            =  88.59    8   5   74.48( 105)    0   0  |    0   4  |   88.62   51 |   88.71   49 |   88.21   53 |   83.35   73  A10
  52  Colorado                =  88.02   12   1   71.71( 170)    0   0  |    2   0  |   88.03   52 |   87.96   53 |   88.07   54 |   93.67   31  BIG 12
  53  Iowa State              =  87.89   11   3   67.91( 272)    0   2  |    0   2  |   87.82   54 |   87.72   55 |   88.53   48 |   90.15   41  BIG 12
  54  Syracuse                =  87.82   11   2   70.63( 199)    1   1  |    2   1  |   87.83   53 |   87.78   54 |   87.85   56 |   92.59   33  ACC
  55  Florida                 =  87.73   10   4   70.36( 210)    0   0  |    0   2  |   87.49   58 |   88.32   52 |   87.67   57 |   84.66   62  SEC
  56  Texas Tech              =  87.64   10   3   73.95( 120)    0   1  |    0   2  |   87.62   55 |   87.51   57 |   87.92   55 |   91.07   39  BIG 12
  57  Kansas State            =  87.43   12   3   74.09( 114)    0   1  |    0   2  |   87.56   56 |   86.66   60 |   88.33   50 |   88.60   43  BIG 12
  58  Rutgers                 =  87.36   13   2   64.82( 324)    0   1  |    1   1  |   87.49   57 |   87.51   56 |   86.49   61 |   84.49   65  BIG TEN
  59  Harvard                 =  87.25    9   6   82.03(  23)    0   2  |    0   4  |   87.49   59 |   86.96   59 |   86.80   59 |   85.89   55  IVY
  60  Villanova               =  87.21    8   7   85.12(  11)    0   3  |    1   5  |   87.26   60 |   87.19   58 |   87.03   58 |   87.49   50  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
  61  South Dakota State      =  86.49    7   5   86.54(   7)    0   3  |    1   4  |   86.53   61 |   86.56   61 |   86.20   62 |   88.24   45  SUMMIT
  62  James Madison           =  85.72   10   5   72.14( 159)    0   0  |    0   2  |   85.80   63 |   84.98   66 |   86.76   60 |   82.78   79  SUN BELT
  63  Florida State           =  85.68   11   3   72.93( 139)    0   1  |    1   2  |   85.83   62 |   85.61   62 |   85.14   65 |   84.97   60  ACC
  64  Louisiana Tech          =  85.54   10   3   70.36( 209)    0   0  |    0   2  |   85.55   64 |   85.57   63 |   85.46   63 |   83.94   68  SUN BELT
  65  Kansas                  =  85.41    9   5   76.03(  80)    0   3  |    0   3  |   85.45   65 |   85.31   65 |   85.39   64 |   83.71   70  BIG 12
  66  South Florida           =  85.08   11   3   74.05( 115)    0   0  |    0   0  |   84.90   66 |   85.50   64 |   85.07   66 |   85.41   58  AMERICAN
  67  Miami (OH)              =  83.93    8   3   75.27(  89)    0   1  |    0   2  |   84.17   68 |   83.98   67 |   82.80   75 |   83.80   69  MAC
  68  Richmond                =  83.91   12   2   69.95( 222)    0   0  |    1   1  |   83.86   69 |   83.89   68 |   84.17   67 |   87.68   49  A10
  69  Seton Hall              =  83.74    7   9   82.82(  15)    0   2  |    1   6  |   83.72   70 |   83.81   69 |   83.73   68 |   79.52   96  BIG EAST
  70  Pittsburgh              =  83.45   10   3   63.34( 336)    0   1  |    0   1  |   84.27   67 |   82.93   77 |   80.88   89 |   74.05  141  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
  71  Rice                    =  83.40   11   2   69.04( 239)    0   0  |    0   1  |   83.58   71 |   83.27   71 |   82.91   73 |   87.02   52  AMERICAN
  72  UNLV                    =  83.37    6   5   81.22(  28)    0   2  |    0   4  |   83.58   72 |   83.37   70 |   82.47   76 |   82.09   83  MOUNTAIN WEST
  73  Oregon State            =  83.17    8   4   78.22(  54)    0   1  |    3   1  |   83.03   75 |   83.20   72 |   83.69   69 |   83.01   78  PAC-12
  74  Murray State            =  83.07   10   4   68.66( 253)    0   0  |    0   2  |   83.12   73 |   82.97   76 |   83.06   71 |   80.02   93  MVC
  75  Davidson                =  83.04    6   9   80.11(  37)    0   2  |    0   6  |   83.00   76 |   83.10   74 |   83.12   70 |   75.46  126  A10
  76  Arizona                 =  83.01   10   3   74.03( 117)    0   2  |    0   3  |   83.06   74 |   82.98   75 |   82.86   74 |   84.42   66  BIG 12
  77  Auburn                  =  82.74   11   4   74.39( 107)    0   0  |    1   0  |   82.87   78 |   83.14   73 |   81.41   84 |   83.57   71  SEC
  78  Saint Joseph's          =  82.72    6   5   82.79(  16)    0   2  |    0   3  |   82.89   77 |   82.78   79 |   81.92   78 |   82.63   80  A10
  79  Illinois State          =  82.42    9   3   73.47( 131)    0   0  |    1   1  |   82.69   79 |   82.64   80 |   80.83   90 |   81.95   84  MVC
  80  Abilene Christian       =  82.38    8   1   68.75( 245)    0   1  |    0   1  |   82.62   80 |   82.43   83 |   81.28   86 |   82.10   82  UAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
  81  Creighton               =  82.34    7   6   81.46(  25)    0   2  |    0   3  |   82.23   84 |   82.92   78 |   81.75   80 |   81.27   85  BIG EAST
  82  Pennsylvania            =  82.30    9   3   73.66( 125)    0   2  |    0   2  |   82.40   82 |   82.49   82 |   81.51   82 |   84.42   67  IVY
  83  Gonzaga                 =  82.25    7   6   77.32(  63)    0   0  |    0   3  |   82.10   85 |   82.19   85 |   83.01   72 |   80.92   87  PAC-12
  84  Portland                =  82.25    7   5   74.67( 100)    0   0  |    0   4  |   82.43   81 |   82.29   84 |   81.38   85 |   77.36  107  WCC
  85  Missouri                =  82.17   11   4   67.55( 282)    0   1  |    0   1  |   82.28   83 |   82.07   86 |   81.93   77 |   79.88   94  SEC
  86  Idaho                   =  82.05   10   1   66.94( 296)    0   0  |    0   0  |   82.04   86 |   82.62   81 |   81.03   88 |   83.29   75  BIG SKY
  87  Georgia Tech            =  81.71    7   7   79.53(  44)    0   2  |    1   6  |   81.77   87 |   81.67   87 |   81.52   81 |   79.31   97  ACC
  88  George Mason            =  81.54   11   4   74.92(  97)    0   1  |    0   2  |   81.52   88 |   81.46   88 |   81.76   79 |   84.61   63  A10
  89  Temple                  =  81.02    9   3   79.70(  43)    0   0  |    0   2  |   81.18   89 |   81.11   89 |   80.17   93 |   85.04   59  AMERICAN
  90  North Dakota State      =  80.80    4   7   80.72(  33)    0   0  |    0   2  |   80.72   90 |   80.76   90 |   81.21   87 |   77.49  106  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
  91  Cincinnati              =  80.42    9   5   74.32( 110)    0   2  |    0   2  |   80.34   92 |   80.05   92 |   81.44   83 |   80.49   89  BIG 12
  92  Arkansas                =  80.37   12   1   67.14( 288)    0   0  |    0   0  |   80.71   91 |   79.54   95 |   80.46   92 |   83.32   74  SEC
  93  Missouri State          =  80.13    9   5   72.31( 154)    0   1  |    0   1  |   80.28   93 |   80.03   93 |   79.64   94 |   76.85  114  CUSA
  94  Tulsa                   =  79.98    9   3   64.60( 327)    1   0  |    1   0  |   79.69   95 |   80.35   91 |   80.49   91 |   76.83  115  AMERICAN
  95  Houston                 =  79.55    9   5   71.24( 187)    0   3  |    0   4  |   79.82   94 |   79.52   96 |   78.46   99 |   78.44   99  BIG 12
  96  Santa Clara             =  79.31    8   4   77.71(  59)    0   1  |    0   3  |   79.34   96 |   79.65   94 |   78.58   96 |   84.55   64  WCC
  97  Georgetown              =  78.98    8   8   72.49( 149)    0   0  |    0   3  |   79.23   97 |   78.71   97 |   78.45  100 |   72.88  156  BIG EAST
  98  Fresno State            =  78.70   12   1   66.10( 316)    0   0  |    0   0  |   78.84   98 |   78.67   99 |   78.13  102 |   82.18   81  PAC-12
  99  Toledo                  =  78.45    7   4   73.70( 124)    0   1  |    0   2  |   78.53  100 |   78.46  102 |   78.09  104 |   77.26  109  MAC
 100  Stanford                =  78.36    7   8   82.61(  18)    0   2  |    0   5  |   78.17  103 |   78.70   98 |   78.56   97 |   83.08   77  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 101  Tulane                  =  78.28   10   2   60.99( 354)    0   0  |    0   1  |   78.53   99 |   78.66  101 |   76.52  117 |   77.96  101  AMERICAN
 102  Xavier                  =  78.28    8   5   76.12(  78)    0   0  |    0   1  |   78.34  101 |   78.67  100 |   77.30  109 |   77.29  108  BIG EAST
 103  Wake Forest             =  78.11    9   6   68.04( 270)    0   0  |    0   3  |   78.14  105 |   77.82  108 |   78.51   98 |   75.14  131  ACC
 104  Northwestern            =  78.11   10   5   73.96( 119)    0   0  |    1   1  |   78.16  104 |   77.95  107 |   78.19  101 |   80.04   92  BIG TEN
 105  Colorado State          =  78.11    9   5   66.66( 304)    0   0  |    0   2  |   78.01  108 |   77.99  106 |   78.73   95 |   75.96  121  PAC-12
 106  Marshall                =  78.08   10   3   70.78( 197)    0   2  |    0   2  |   78.09  106 |   78.15  105 |   77.93  105 |   83.56   72  SUN BELT
 107  Army                    =  78.08    7   3   74.55( 103)    0   1  |    0   1  |   78.27  102 |   78.28  103 |   76.88  113 |   78.87   98  PATRIOT
 108  Northern Colorado       =  78.03    6   5   79.12(  46)    0   2  |    0   3  |   78.04  107 |   78.22  104 |   77.64  108 |   78.13  100  BIG SKY
 109  Southern Indiana        =  77.80    4   7   81.63(  24)    0   2  |    0   3  |   77.95  109 |   77.43  112 |   77.86  106 |   74.42  138  OVC
 110  Middle Tennessee        =  77.68    9   5   77.72(  58)    0   1  |    1   1  |   77.65  110 |   77.74  109 |   77.67  107 |   81.06   86  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 111  San Diego State         =  77.52    8   6   71.63( 172)    0   0  |    0   1  |   77.40  113 |   77.49  111 |   78.10  103 |   77.11  110  PAC-12
 112  Marquette               =  77.52    7   8   76.62(  72)    0   2  |    0   5  |   77.52  112 |   77.69  110 |   77.20  110 |   75.86  124  BIG EAST
 113  San Francisco           =  77.32    9   3   72.61( 143)    0   0  |    0   1  |   77.58  111 |   77.02  113 |   76.79  115 |   79.66   95  WCC
 114  Massachusetts           =  77.04    7   6   73.47( 132)    0   2  |    0   2  |   77.14  114 |   76.98  114 |   76.69  116 |   76.64  117  MAC
 115  UTSA                    =  76.57    5   6   78.64(  49)    0   2  |    0   2  |   76.53  117 |   76.49  116 |   76.92  112 |   76.38  119  AMERICAN
 116  Texas State             =  76.57   14   0   60.84( 355)    0   0  |    0   0  |   76.86  115 |   76.49  115 |   75.45  128 |   80.38   91  PAC-12
 117  Liberty                 =  76.30    4   7   79.88(  41)    0   0  |    0   1  |   76.66  116 |   75.79  125 |   75.68  122 |   73.17  151  CUSA
 118  Loyola Marymount        =  76.28    9   4   70.40( 205)    0   0  |    0   1  |   76.49  118 |   76.41  117 |   75.12  129 |   77.08  111  WCC
 119  Purdue                  =  76.27    8   5   67.55( 281)    0   1  |    0   1  |   76.22  121 |   76.11  120 |   76.80  114 |   76.82  116  BIG TEN
 120  Ball State              =  76.22    4   8   80.76(  32)    0   3  |    0   3  |   76.10  123 |   75.98  121 |   77.16  111 |   75.39  127  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 121  UIC                     =  76.18   11   3   68.04( 269)    0   1  |    0   1  |   76.26  120 |   76.30  119 |   75.63  123 |   77.87  102  MVC
 122  California Baptist      =  75.95    8   4   72.19( 157)    0   0  |    0   1  |   76.03  124 |   76.35  118 |   74.84  130 |   77.61  104  BIG WEST
 123  Monmouth                =  75.80    8   3   67.75( 275)    0   1  |    0   1  |   76.26  119 |   75.79  124 |   73.83  146 |   75.24  129  CAA
 124  Belmont                 =  75.76    4   9   82.27(  21)    0   3  |    0   5  |   75.74  128 |   75.84  123 |   75.70  121 |   74.63  135  MVC
 125  George Washington       =  75.73    7   6   70.83( 196)    0   0  |    0   1  |   75.79  127 |   75.71  126 |   75.49  127 |   72.53  159  A10
 126  UC Irvine               =  75.70    6   5   68.16( 265)    0   1  |    0   1  |   75.84  126 |   75.20  133 |   76.02  119 |   73.02  153  BIG WEST
 127  DePaul                  =  75.69   10   6   70.71( 198)    0   1  |    0   3  |   75.91  125 |   75.89  122 |   74.39  139 |   75.81  125  BIG EAST
 128  UC Santa Barbara        =  75.68    6   4   68.48( 258)    0   0  |    0   1  |   76.14  122 |   75.19  134 |   74.66  135 |   72.97  155  BIG WEST
 129  North Texas             =  75.58    6   4   70.53( 202)    0   2  |    0   2  |   75.45  135 |   75.53  128 |   76.22  118 |   76.87  113  AMERICAN
 130  Pepperdine              =  75.52    7   5   71.43( 177)    0   0  |    0   1  |   75.63  129 |   75.08  138 |   75.87  120 |   74.54  136  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 131  Dayton                  =  75.49    8   4   70.61( 200)    0   0  |    0   1  |   75.49  133 |   75.49  129 |   75.50  126 |   75.87  123  A10
 132  Eastern Washington      =  75.32    7   4   70.98( 192)    0   0  |    0   1  |   75.47  134 |   75.34  131 |   74.69  133 |   73.41  149  BIG SKY
 133  Grand Canyon            =  75.32    8   4   70.92( 193)    0   0  |    1   0  |   75.60  131 |   75.13  135 |   74.49  137 |   77.50  105  MOUNTAIN WEST
 134  Lehigh                  =  75.30    5   6   78.26(  53)    0   2  |    0   3  |   75.52  132 |   75.28  132 |   74.43  138 |   73.47  147  PATRIOT
 135  Washington State        =  75.27    5  10   80.11(  38)    0   1  |    0   4  |   75.63  130 |   75.08  137 |   74.09  142 |   71.28  168  PAC-12
 136  Memphis                 =  75.25    8   3   75.09(  93)    0   1  |    1   2  |   75.43  136 |   75.58  127 |   73.87  144 |   80.41   90  AMERICAN
 137  UCF                     =  75.12   11   4   65.59( 322)    0   0  |    0   1  |   75.04  139 |   75.08  136 |   75.52  125 |   77.03  112  BIG 12
 138  UC San Diego            =  75.11    6   4   70.57( 201)    0   1  |    0   1  |   75.09  138 |   75.47  130 |   74.55  136 |   75.20  130  BIG WEST
 139  Florida Gulf Coast      =  74.95    6   7   77.26(  66)    0   2  |    0   3  |   75.35  137 |   74.63  142 |   73.85  145 |   73.78  144  ATLANTIC SUN
 140  Southern Miss           =  74.91    8   5   68.92( 240)    0   0  |    0   1  |   74.97  141 |   74.89  140 |   74.67  134 |   73.47  148  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 141  Stony Brook             =  74.88    7   3   72.48( 150)    0   0  |    0   2  |   75.04  140 |   75.00  139 |   74.01  143 |   75.27  128  CAA
 142  Texas A&M               =  74.85   10   4   63.59( 334)    0   1  |    0   2  |   74.71  142 |   74.79  141 |   75.60  124 |   77.78  103  SEC
 143  Jacksonville            =  74.54    2   5   82.63(  17)    0   0  |    0   3  |   74.60  144 |   74.56  144 |   74.26  140 |   72.02  161  ATLANTIC SUN
 144  SMU                     =  74.48   10   6   68.89( 241)    0   0  |    1   1  |   74.63  143 |   74.60  143 |   73.60  147 |   73.99  142  ACC
 145  Boston College          =  74.25    8   6   72.50( 147)    0   0  |    1   3  |   74.52  145 |   73.35  147 |   74.77  131 |   74.26  140  ACC
 146  Chattanooga             =  73.66    9   3   66.40( 311)    0   0  |    1   0  |   73.73  146 |   73.26  150 |   74.10  141 |   74.71  134  SOCON
 147  New Mexico State        =  73.57    9   4   67.79( 274)    0   0  |    0   0  |   73.70  147 |   73.58  146 |   72.99  151 |   71.14  170  CUSA
 148  Youngstown State        =  73.55    4   6   74.34( 109)    0   1  |    0   2  |   73.64  148 |   73.72  145 |   72.87  156 |   70.89  172  HORIZON
 149  Elon                    =  73.26    6   5   69.75( 227)    0   1  |    0   2  |   73.53  149 |   73.06  152 |   72.47  157 |   70.52  177  CAA
 150  Ohio                    =  73.20    5   4   74.75(  99)    0   0  |    0   1  |   73.16  151 |   73.26  149 |   73.30  148 |   74.47  137  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 151  High Point              =  73.07    6   7   68.25( 264)    0   0  |    0   0  |   73.50  150 |   72.65  154 |   71.98  160 |   69.63  189  BIG SOUTH
 152  Drexel                  =  73.06    7   5   69.99( 220)    0   0  |    0   1  |   72.91  153 |   73.29  148 |   73.27  149 |   73.34  150  CAA
 153  Binghamton              =  73.05    7   6   76.17(  77)    0   0  |    0   1  |   73.05  152 |   73.10  151 |   72.93  153 |   75.92  122  AM. EAST
 154  Vermont                 =  72.95    8   4   68.11( 268)    0   0  |    0   2  |   72.80  155 |   72.35  158 |   74.71  132 |   76.63  118  AM. EAST
 155  Towson                  =  72.72    6   4   72.50( 148)    0   2  |    0   2  |   72.91  154 |   72.91  153 |   71.57  167 |   72.65  158  CAA
 156  UMBC                    =  72.58    6   6   68.12( 267)    0   1  |    0   1  |   72.72  157 |   72.60  155 |   71.96  161 |   68.72  197  AM. EAST
 157  Sacramento State        =  72.45    6   4   67.05( 293)    0   0  |    0   0  |   72.79  156 |   71.97  159 |   71.90  163 |   70.41  178  BIG WEST
 158  Coastal Carolina        =  72.40    6   6   71.88( 165)    0   0  |    0   3  |   72.48  158 |   72.49  157 |   71.84  165 |   71.62  165  SUN BELT
 159  Central Arkansas        =  72.38    3   6   74.39( 106)    0   1  |    0   1  |   72.14  160 |   72.50  156 |   73.20  150 |   68.68  200  UAC
 160  Sam Houston             =  72.09    5   3   74.57( 102)    0   0  |    0   1  |   71.99  164 |   71.87  163 |   72.91  154 |   76.37  120  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 161  New Mexico              =  72.04    3   7   76.08(  79)    0   0  |    0   1  |   71.99  163 |   71.95  160 |   72.40  158 |   70.74  175  MOUNTAIN WEST
 162  VCU                     =  71.99    7   5   66.77( 301)    0   1  |    0   2  |   72.25  159 |   71.91  161 |   71.04  173 |   69.86  186  A10
 163  UC Davis                =  71.87    4   8   74.13( 113)    0   0  |    0   0  |   72.02  161 |   71.85  164 |   71.24  172 |   69.38  192  MOUNTAIN WEST
 164  Hawai'i                 =  71.83    2   9   79.98(  40)    0   0  |    0   3  |   71.68  169 |   71.63  168 |   72.89  155 |   70.27  179  MOUNTAIN WEST
 165  Furman                  =  71.80    7   5   66.07( 317)    0   0  |    0   0  |   71.95  165 |   71.43  170 |   71.89  164 |   68.33  205  SOCON
 166  La Salle                =  71.80    5   6   76.30(  75)    0   0  |    0   1  |   71.80  167 |   71.75  165 |   71.93  162 |   74.84  133  A10
 167  Howard                  =  71.80    4  11   75.89(  82)    0   0  |    0   1  |   71.83  166 |   71.88  162 |   71.53  168 |   67.15  220  MEAC
 168  Austin Peay             =  71.70    5   6   69.53( 233)    0   0  |    0   0  |   71.76  168 |   71.69  166 |   71.44  169 |   68.42  202  UAC
 169  St. Thomas              =  71.65    5   6   74.39( 108)    0   1  |    0   2  |   72.01  162 |   71.48  169 |   70.42  179 |   71.50  166  SUMMIT
 170  Northern Iowa           =  71.59    3   9   80.60(  35)    0   2  |    0   3  |   71.51  170 |   71.35  171 |   72.40  159 |   70.04  181  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 171  South Dakota            =  71.51    5   6   67.61( 279)    0   0  |    0   0  |   71.50  171 |   71.67  167 |   71.25  171 |   68.63  201  SUMMIT
 172  Boise State             =  71.17    6   7   66.89( 297)    0   0  |    0   1  |   71.12  176 |   70.95  175 |   71.79  166 |   68.29  208  PAC-12
 173  Idaho State             =  71.14    6   6   71.00( 191)    0   0  |    0   1  |   71.21  173 |   71.15  173 |   70.86  174 |   71.09  171  BIG SKY
 174  William & Mary          =  71.13    6   3   68.67( 252)    0   0  |    0   1  |   71.15  174 |   70.97  174 |   71.34  170 |   73.97  143  CAA
 175  Arkansas State          =  71.06    4   9   71.77( 168)    0   1  |    0   1  |   70.78  177 |   70.67  177 |   72.96  152 |   68.12  210  SUN BELT
 176  Southern Utah           =  71.03    4   7   74.03( 116)    0   0  |    0   2  |   71.13  175 |   71.23  172 |   70.20  183 |   68.41  203  BIG SKY
 177  Duquesne                =  70.92   10   3   66.72( 303)    0   1  |    0   1  |   71.21  172 |   70.44  178 |   70.56  178 |   75.07  132  A10
 178  Holy Cross              =  70.75    5   7   75.04(  94)    0   0  |    0   0  |   70.76  178 |   70.68  176 |   70.82  175 |   70.78  173  PATRIOT
 179  Southern Illinois       =  70.36    9   4   65.85( 319)    0   0  |    0   1  |   70.35  179 |   70.43  179 |   70.29  181 |   71.25  169  MVC
 180  East Tennessee State    =  70.10    9   4   64.65( 326)    0   1  |    0   2  |   70.22  181 |   70.23  181 |   69.34  190 |   72.06  160  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 181  App State               =  70.05    5   7   75.53(  86)    0   0  |    0   1  |   70.25  180 |   70.14  182 |   69.05  193 |   71.65  164  SUN BELT
 182  Radford                 =  70.02    5   6   78.44(  50)    0   1  |    0   3  |   70.14  182 |   70.05  183 |   69.45  188 |   73.61  145  BIG SOUTH
 183  Charlotte               =  69.94    4   7   71.88( 164)    0   0  |    0   0  |   69.81  186 |   69.86  186 |   70.64  176 |   68.72  196  AMERICAN
 184  Providence              =  69.94    4  11   75.34(  87)    0   1  |    0   2  |   69.93  183 |   69.88  185 |   70.11  184 |   65.89  229  BIG EAST
 185  Saint Louis             =  69.93    7   8   70.33( 211)    0   0  |    0   0  |   69.87  184 |   70.25  180 |   69.58  187 |   68.71  198  A10
 186  Bradley                 =  69.85    7   7   72.68( 142)    0   0  |    0   2  |   69.83  185 |   69.93  184 |   69.80  185 |   72.99  154  MVC
 187  Florida Atlantic        =  69.71    6   7   70.26( 215)    0   1  |    0   2  |   69.76  187 |   69.72  188 |   69.45  189 |   67.90  213  AMERICAN
 188  Eastern Kentucky        =  69.66    8   3   62.66( 341)    0   1  |    0   1  |   69.52  188 |   69.65  189 |   70.28  182 |   74.27  139  UAC
 189  Navy                    =  69.50    5   7   77.80(  57)    0   1  |    0   3  |   69.42  189 |   69.59  190 |   69.67  186 |   73.58  146  PATRIOT
 190  Charleston              =  69.38    4   6   75.32(  88)    0   1  |    0   3  |   69.25  191 |   69.15  191 |   70.40  180 |   73.11  152  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 191  Utah Valley             =  69.36    5   5   72.51( 146)    0   0  |    0   2  |   69.29  190 |   69.72  187 |   69.03  194 |   70.77  174  BIG WEST
 192  Penn State              =  69.22    2  11   82.43(  19)    0   2  |    0   4  |   69.01  193 |   68.97  192 |   70.57  177 |   69.04  193  BIG TEN
 193  Maine                   =  68.95    5   8   78.28(  52)    0   1  |    0   4  |   68.96  194 |   68.97  193 |   68.87  197 |   71.48  167  AM. EAST
 194  Air Force               =  68.85    4   8   69.84( 224)    0   0  |    0   0  |   68.88  195 |   68.94  194 |   68.55  200 |   66.08  226  MOUNTAIN WEST
 195  Fairleigh Dickinson     =  68.80    6   7   69.49( 234)    0   4  |    0   4  |   69.02  192 |   68.28  202 |   68.85  198 |   70.02  182  NEC
 196  Iona                    =  68.80    8   5   66.98( 294)    0   1  |    0   1  |   68.81  197 |   68.89  195 |   68.61  199 |   68.90  194  METRO
 197  Bowling Green           =  68.68    5   7   70.25( 216)    0   1  |    0   1  |   68.64  199 |   68.62  197 |   68.96  195 |   67.79  214  MAC
 198  San Diego               =  68.63    9   5   67.20( 286)    0   0  |    0   1  |   68.87  196 |   68.80  196 |   67.28  210 |   70.53  176  WCC
 199  Robert Morris           =  68.56    6   6   71.02( 189)    0   0  |    0   3  |   68.60  200 |   68.57  199 |   68.40  203 |   69.93  185  HORIZON
 200  Montana                 =  68.52    4   5   79.12(  47)    0   0  |    0   2  |   68.66  198 |   68.59  198 |   67.82  207 |   69.97  184  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 201  Pacific                 =  68.43    5   7   72.04( 161)    0   1  |    0   1  |   68.47  201 |   68.41  200 |   68.29  204 |   69.42  191  WCC
 202  Western Michigan        =  68.28    5   5   70.45( 203)    0   0  |    0   1  |   68.40  202 |   67.69  203 |   68.88  196 |   68.31  206  MAC
 203  East Texas A&M          =  68.22    4   7   72.41( 152)    0   1  |    0   1  |   68.33  203 |   68.33  201 |   67.57  208 |   64.06  256  SOUTHLAND
 204  Georgia Southern        =  67.54    3  10   68.43( 259)    0   0  |    0   1  |   67.37  205 |   67.02  210 |   69.22  191 |   64.39  249  SUN BELT
 205  Brown                   =  67.36    6   7   67.20( 287)    0   1  |    0   1  |   67.05  207 |   67.16  207 |   69.06  192 |   67.38  219  IVY
 206  Troy                    =  67.24    5   7   69.94( 223)    0   1  |    0   2  |   67.03  208 |   67.08  208 |   68.42  202 |   70.21  180  SUN BELT
 207  Delaware                =  67.22    4   7   73.04( 137)    0   0  |    0   3  |   67.17  206 |   67.35  204 |   67.21  213 |   63.87  258  CUSA
 208  Western Kentucky        =  67.22    4   6   69.66( 230)    0   1  |    0   1  |   67.37  204 |   67.34  205 |   66.32  224 |   64.72  245  CUSA
 209  Florida International   =  67.18    5   5   61.96( 348)    0   0  |    0   1  |   66.97  209 |   66.98  211 |   68.46  201 |   65.18  237  CUSA
 210  Old Dominion            =  67.03    5   7   72.69( 141)    0   1  |    0   3  |   66.86  211 |   67.30  206 |   67.24  212 |   71.86  162  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 211  Longwood                =  66.94    4   6   72.58( 144)    0   0  |    0   0  |   66.94  210 |   66.94  213 |   66.91  218 |   68.69  199  BIG SOUTH
 212  Stephen F. Austin       =  66.85    4   5   71.70( 171)    0   0  |    0   0  |   66.73  213 |   66.47  219 |   68.06  205 |   69.64  188  SOUTHLAND
 213  UNC Wilmington          =  66.67    6   3   62.24( 346)    0   1  |    0   1  |   66.82  212 |   67.02  209 |   65.34  237 |   65.17  238  CAA
 214  Drake                   =  66.64    6   8   68.78( 244)    0   1  |    0   1  |   66.45  215 |   66.97  212 |   66.81  220 |   66.56  223  MVC
 215  Bryant                  =  66.59    8   3   60.04( 359)    0   0  |    0   0  |   66.45  216 |   66.85  214 |   66.72  221 |   68.86  195  AM. EAST
 216  Eastern Michigan        =  66.59    2   9   74.61( 101)    0   1  |    0   3  |   66.56  214 |   66.48  218 |   66.87  219 |   63.09  268  MAC
 217  North Florida           =  66.34    5   7   72.18( 158)    0   0  |    0   0  |   66.44  217 |   66.84  216 |   64.93  242 |   66.18  224  ATLANTIC SUN
 218  Akron                   =  66.34    5   7   75.11(  92)    0   2  |    0   3  |   66.44  218 |   66.44  220 |   65.70  231 |   67.78  215  MAC
 219  Detroit Mercy           =  66.28    6   7   67.56( 280)    0   3  |    0   3  |   66.38  219 |   66.42  221 |   65.60  233 |   63.62  262  HORIZON
 220  Purdue Fort Wayne       =  66.25    5   7   66.57( 306)    0   0  |    0   0  |   66.10  221 |   66.13  225 |   67.11  214 |   65.88  230  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 221  Loyola Chicago          =  66.23    5   9   74.02( 118)    0   0  |    0   1  |   66.06  223 |   66.06  226 |   67.27  211 |   68.30  207  A10
 222  Tarleton State          =  66.13    4   4   70.17( 218)    0   2  |    0   2  |   66.02  224 |   66.14  224 |   66.59  223 |   68.38  204  UAC
 223  Kansas City             =  66.04    4   9   74.83(  98)    0   2  |    0   2  |   66.10  222 |   65.89  227 |   66.08  228 |   64.28  253  SUMMIT
 224  Seattle U               =  66.03    5   6   67.08( 290)    0   1  |    0   1  |   65.95  225 |   66.81  217 |   64.94  241 |   61.54  283  WCC
 225  UAB                     =  66.02    5   6   65.05( 323)    0   0  |    0   1  |   65.83  226 |   66.34  222 |   66.23  225 |   65.90  228  AMERICAN
 226  Samford                 =  65.98    4   7   75.97(  81)    0   0  |    0   3  |   66.21  220 |   64.70  236 |   67.35  209 |   66.11  225  SOCON
 227  Lamar                   =  65.91    4   7   69.22( 236)    0   0  |    0   0  |   65.76  228 |   65.67  229 |   67.04  216 |   65.02  242  SOUTHLAND
 228  McNeese                 =  65.91    4   8   70.33( 213)    0   1  |    0   1  |   65.59  230 |   65.55  230 |   67.97  206 |   67.50  216  SOUTHLAND
 229  Western Illinois        =  65.90    5   5   68.41( 261)    0   2  |    0   2  |   65.24  232 |   66.85  215 |   66.97  217 |   71.79  163  OVC
 230  St. Bonaventure         =  65.84    8   4   64.14( 332)    0   0  |    0   0  |   65.80  227 |   65.81  228 |   66.08  227 |   69.77  187  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 231  Southern                =  65.74    0  12   98.87(   2)    0   7  |    0   8  |   65.41  231 |   66.24  223 |   66.21  226 |   64.89  243  SWAC
 232  Yale                    =  65.72    7   4   62.50( 342)    0   0  |    0   0  |   65.75  229 |   65.50  231 |   66.01  230 |   65.92  227  IVY
 233  Weber State             =  65.10    4   5   66.40( 310)    0   0  |    0   1  |   65.00  234 |   65.07  232 |   65.56  235 |   64.12  254  BIG SKY
 234  Lindenwood              =  65.02    2  11   71.39( 180)    0   1  |    0   1  |   64.58  239 |   64.93  234 |   67.06  215 |   62.30  274  OVC
 235  Hofstra                 =  64.99    5   4   65.96( 318)    0   0  |    0   0  |   64.94  235 |   65.02  233 |   65.12  239 |   67.92  212  CAA
 236  West Georgia            =  64.96    7   4   60.82( 356)    0   0  |    0   2  |   64.73  236 |   64.53  238 |   66.70  222 |   67.47  217  UAC
 237  Oral Roberts            =  64.85    2  10   79.98(  39)    0   3  |    0   4  |   64.54  240 |   64.92  235 |   66.06  229 |   62.04  276  SUMMIT
 238  Wichita State           =  64.82    5   7   68.69( 250)    0   1  |    0   1  |   65.04  233 |   63.97  246 |   65.45  236 |   65.11  240  AMERICAN
 239  UAlbany                 =  64.46    9   5   64.51( 330)    0   1  |    0   2  |   64.22  243 |   64.39  240 |   65.63  232 |   72.69  157  AM. EAST
 240  Milwaukee               =  64.46    3  10   74.17( 111)    0   0  |    0   2  |   64.64  238 |   64.65  237 |   63.32  260 |   62.59  272  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 241  Nevada                  =  64.42    3  10   71.30( 186)    0   0  |    0   0  |   64.30  241 |   64.20  242 |   65.32  238 |   63.66  261  MOUNTAIN WEST
 242  Bucknell                =  64.27    3   9   68.42( 260)    0   0  |    0   0  |   64.22  242 |   64.29  241 |   64.40  248 |   58.44  303  PATRIOT
 243  Cal State Fullerton     =  64.24    5   5   67.24( 285)    0   0  |    0   0  |   63.97  246 |   64.12  243 |   65.59  234 |   67.11  221  BIG WEST
 244  UT Arlington            =  64.22    4   7   66.63( 305)    0   1  |    0   1  |   64.72  237 |   63.46  255 |   63.49  258 |   63.12  267  UAC
 245  Incarnate Word          =  64.15    5   6   71.15( 188)    0   0  |    0   0  |   64.20  245 |   63.89  248 |   64.42  247 |   67.46  218  SOUTHLAND
 246  UTEP                    =  64.11    7   5   67.14( 289)    0   0  |    0   0  |   64.20  244 |   64.05  245 |   63.85  253 |   68.04  211  MOUNTAIN WEST
 247  North Alabama           =  63.96    5   5   63.49( 335)    0   1  |    0   3  |   63.91  248 |   64.06  244 |   63.97  250 |   65.75  231  UAC
 248  North Carolina A&T      =  63.87    3   6   71.85( 166)    0   1  |    0   1  |   63.87  249 |   63.94  247 |   63.77  254 |   64.63  246  CAA
 249  Oakland                 =  63.87    4   7   77.29(  64)    0   0  |    0   2  |   63.97  247 |   63.85  249 |   63.45  259 |   67.04  222  HORIZON
 250  NJIT                    =  63.66    9   4   61.72( 351)    0   0  |    0   0  |   63.57  250 |   63.59  251 |   64.19  249 |   69.53  190  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 251  Siena                   =  63.60    8   6   62.49( 343)    0   0  |    0   0  |   63.47  252 |   64.39  239 |   62.68  265 |   65.52  236  METRO
 252  UL Monroe               =  63.58    2  11   76.41(  74)    0   1  |    0   3  |   63.25  257 |   63.58  252 |   64.97  240 |   63.07  269  SUN BELT
 253  Tennessee Tech          =  63.53    5   6   64.44( 331)    0   0  |    0   1  |   63.33  256 |   63.45  256 |   64.53  244 |   64.86  244  SOCON
 254  San José State          =  63.47    6   6   70.17( 217)    0   2  |    0   3  |   63.53  251 |   63.54  253 |   63.09  263 |   65.74  232  MOUNTAIN WEST
 255  Nicholls                =  63.41    3   7   65.67( 321)    0   0  |    0   1  |   63.43  253 |   63.48  254 |   63.19  262 |   59.63  294  SOUTHLAND
 256  New Hampshire           =  63.41    8   5   60.42( 358)    0   0  |    0   0  |   63.43  254 |   63.44  257 |   63.25  261 |   64.05  257  AM. EAST
 257  Louisiana               =  63.33    5   8   68.50( 257)    0   0  |    0   0  |   63.37  255 |   63.64  250 |   62.60  267 |   61.88  278  SUN BELT
 258  Cleveland State         =  63.22    6   7   64.58( 329)    0   0  |    0   0  |   63.05  258 |   63.39  258 |   63.62  256 |   65.02  241  HORIZON
 259  UT Rio Grande Valley    =  63.15    2  11   76.93(  69)    0   1  |    0   2  |   63.03  259 |   63.03  260 |   63.88  252 |   61.30  285  SOUTHLAND
 260  Denver                  =  63.11    4   8   72.42( 151)    0   1  |    0   2  |   62.93  261 |   62.80  264 |   64.48  245 |   64.35  252  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 261  IU Indianapolis         =  63.03    3   9   71.38( 181)    0   0  |    0   0  |   62.92  262 |   62.93  262 |   63.69  255 |   61.79  280  HORIZON
 262  East Carolina           =  63.02    5   7   63.24( 338)    0   0  |    0   1  |   62.60  264 |   63.00  261 |   64.88  243 |   64.36  251  AMERICAN
 263  Western Carolina        =  62.88    8   3   58.68( 362)    0   0  |    0   1  |   62.98  260 |   63.04  259 |   62.14  271 |   64.46  248  SOCON
 264  Fordham                 =  62.69    6   6   59.17( 361)    0   1  |    0   1  |   62.52  266 |   62.41  266 |   63.94  251 |   62.08  275  A10
 265  Sacred Heart            =  62.57    3   9   67.25( 284)    0   0  |    0   1  |   62.65  263 |   62.66  265 |   62.10  272 |   55.77  324  METRO
 266  Indiana State           =  62.51    6   8   68.62( 255)    0   0  |    0   1  |   62.58  265 |   62.87  263 |   61.58  276 |   62.80  271  MVC
 267  SIU Edwardsville        =  62.36    5   6   68.63( 254)    0   1  |    0   1  |   62.32  267 |   62.17  267 |   62.87  264 |   65.60  234  OVC
 268  Quinnipiac              =  62.20    3   9   67.74( 276)    0   0  |    0   1  |   62.07  268 |   61.31  274 |   64.44  246 |   63.45  264  METRO
 269  Cal State Northridge    =  62.00    3   5   70.17( 219)    0   0  |    0   0  |   62.00  269 |   61.88  269 |   62.21  270 |   64.09  255  BIG WEST
 270  Alabama A&M             =  61.92    2   7   83.47(  13)    0   2  |    0   4  |   61.62  272 |   61.77  271 |   63.50  257 |   64.37  250  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 271  Mercyhurst              =  61.91    3  10   68.86( 243)    0   2  |    0   2  |   61.91  270 |   61.89  268 |   61.93  273 |   56.31  319  NEC
 272  South Carolina Upstate  =  61.85    7   4   61.93( 349)    0   0  |    0   1  |   61.90  271 |   61.79  270 |   61.76  275 |   64.52  247  BIG SOUTH
 273  UNC Greensboro          =  61.63    4   5   67.07( 291)    0   0  |    0   2  |   61.46  273 |   61.51  272 |   62.61  266 |   63.47  263  SOCON
 274  Norfolk State           =  61.39    4   9   81.29(  27)    0   2  |    0   4  |   61.23  274 |   61.46  273 |   61.92  274 |   70.01  183  MEAC
 275  Wofford                 =  61.15    5   6   69.20( 237)    0   1  |    0   2  |   60.89  278 |   61.17  279 |   62.25  269 |   65.57  235  SOCON
 276  Utah State              =  61.14    2  12   75.16(  91)    0   2  |    0   4  |   61.11  277 |   61.27  277 |   61.04  280 |   58.90  299  PAC-12
 277  Northern Arizona        =  61.09    2   8   80.34(  36)    0   1  |    0   3  |   61.18  275 |   61.07  281 |   60.73  281 |   65.15  239  BIG SKY
 278  Bethune-Cookman         =  61.09    5   7   68.39( 262)    0   0  |    0   3  |   61.17  276 |   61.27  276 |   60.40  285 |   59.31  296  SWAC
 279  Little Rock             =  60.97    2  10   78.13(  55)    0   3  |    0   3  |   60.74  280 |   61.28  275 |   61.36  279 |   63.34  265  UAC
 280  Kent State              =  60.89    1  11   73.48( 130)    0   2  |    0   3  |   60.61  281 |   61.15  280 |   61.57  277 |   61.91  277  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 281  Canisius                =  60.66    6   8   66.95( 295)    0   1  |    0   1  |   60.83  279 |   60.72  284 |   59.78  290 |   61.64  281  METRO
 282  Jacksonville State      =  60.50    2   7   65.82( 320)    0   0  |    0   0  |   60.14  286 |   60.77  283 |   61.52  278 |   60.12  292  CUSA
 283  Dartmouth               =  60.39    5   7   64.59( 328)    0   0  |    0   1  |   60.44  282 |   60.88  282 |   59.25  299 |   60.96  290  IVY
 284  Central Michigan        =  60.29    2   9   80.67(  34)    0   3  |    0   4  |   60.05  288 |   59.64  291 |   62.56  268 |   68.18  209  MAC
 285  Wyoming                 =  60.28    3   9   76.43(  73)    0   0  |    0   0  |   60.20  285 |   60.29  286 |   60.60  282 |   65.69  233  MOUNTAIN WEST
 286  Loyola Maryland         =  60.22    3   7   68.55( 256)    0   0  |    0   0  |   60.27  283 |   60.52  285 |   59.48  295 |   61.29  286  PATRIOT
 287  Marist                  =  60.14    3  10   66.74( 302)    0   0  |    0   0  |   60.23  284 |   60.15  287 |   59.76  291 |   57.81  308  METRO
 288  Stetson                 =  60.03    2  11   73.76( 123)    0   1  |    0   3  |   60.03  289 |   59.86  289 |   60.33  286 |   59.82  293  ATLANTIC SUN
 289  Wright State            =  59.95    1  10   72.14( 160)    0   2  |    0   3  |   60.06  287 |   59.54  293 |   60.26  287 |   56.13  321  HORIZON
 290  Winthrop                =  59.87    3   9   69.44( 235)    0   1  |    0   2  |   59.74  291 |   59.99  288 |   60.20  289 |   57.91  307  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 291  Hampton                 =  59.76    2   7   67.67( 278)    0   0  |    0   0  |   59.31  294 |   61.19  278 |   59.02  304 |   56.33  318  CAA
 292  Eastern Illinois        =  59.63    2  13   78.30(  51)    0   1  |    0   2  |   59.76  290 |   59.49  294 |   59.33  297 |   57.57  312  OVC
 293  Valparaiso              =  59.59    1  12   73.39( 133)    0   0  |    0   2  |   59.62  292 |   59.67  290 |   59.32  298 |   51.38  347  MVC
 294  Southeast Missouri Stat =  59.34    3  11   76.24(  76)    0   2  |    0   2  |   59.34  293 |   58.72  300 |   60.47  283 |   63.23  266  OVC
 295  South Alabama           =  59.31    3  11   73.55( 129)    0   1  |    0   1  |   58.95  297 |   59.60  292 |   60.26  288 |   63.85  259  SUN BELT
 296  Northeastern            =  59.06    4   6   62.00( 347)    0   0  |    0   0  |   59.07  295 |   59.35  295 |   58.48  308 |   58.59  301  CAA
 297  Arkansas-Pine Bluff     =  59.03    2  10   75.83(  83)    0   0  |    0   1  |   59.01  296 |   59.05  296 |   59.05  303 |   57.31  314  SWAC
 298  Cornell                 =  58.84    5   7   63.25( 337)    0   1  |    0   1  |   58.74  298 |   58.88  297 |   59.21  300 |   61.12  288  IVY
 299  Georgia State           =  58.76    1  11   71.32( 185)    0   2  |    0   2  |   58.51  302 |   58.44  303 |   60.41  284 |   58.66  300  SUN BELT
 300  Northwestern State      =  58.75    3   9   73.13( 136)    0   3  |    0   3  |   58.56  301 |   58.79  298 |   59.44  296 |   61.61  282  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 301  Lipscomb                =  58.73    1  10   73.60( 127)    0   1  |    0   2  |   58.58  300 |   58.61  302 |   59.59  294 |   55.84  322  ATLANTIC SUN
 302  Rider                   =  58.60    5   6   60.74( 357)    0   0  |    0   0  |   58.68  299 |   58.24  306 |   58.90  305 |   58.16  305  METRO
 303  Northern Kentucky       =  58.47    2  11   77.67(  60)    0   3  |    0   4  |   58.12  306 |   58.61  301 |   59.68  292 |   62.59  273  HORIZON
 304  Saint Mary's            =  58.30    1  11   72.51( 145)    0   0  |    0   0  |   58.07  307 |   58.11  308 |   59.64  293 |   60.88  291  WCC
 305  Cal State Bakersfield   =  58.21    1  10   71.33( 184)    0   2  |    0   3  |   58.28  303 |   58.14  307 |   58.02  310 |   54.71  330  BIG WEST
 306  Buffalo                 =  58.20    4   8   68.67( 251)    0   0  |    0   1  |   58.14  305 |   58.79  299 |   57.36  312 |   61.34  284  MAC
 307  Northern Illinois       =  58.18    3  10   66.56( 307)    0   1  |    0   1  |   58.18  304 |   58.42  304 |   57.77  311 |   58.24  304  HORIZON
 308  Campbell                =  58.03    2  12   70.45( 204)    0   0  |    0   2  |   57.88  309 |   57.78  311 |   59.10  301 |   59.25  297  CAA
 309  American University     =  58.02    1   9   70.86( 194)    0   0  |    0   1  |   57.95  308 |   58.06  309 |   58.20  309 |   53.52  336  PATRIOT
 310  Maryland Eastern Shore  =  57.68    1  11   82.89(  14)    0   0  |    0   3  |   57.31  313 |   57.79  310 |   59.05  302 |   61.81  279  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 311  UC Riverside            =  57.65    0   9   73.77( 122)    0   0  |    0   0  |   57.56  311 |   57.32  315 |   58.62  307 |   57.49  313  BIG WEST
 312  Morehead State          =  57.56    0  12   71.55( 173)    0   3  |    0   3  |   57.56  312 |   57.71  312 |   57.26  314 |   53.77  334  OVC
 313  Jackson State           =  57.42    1   9   76.91(  71)    0   0  |    0   2  |   57.60  310 |   57.37  313 |   56.78  316 |   57.15  315  SWAC
 314  Mercer                  =  57.19    7   4   58.58( 363)    0   0  |    0   1  |   57.11  314 |   57.33  314 |   57.29  313 |   63.82  260  SOCON
 315  Kennesaw State          =  57.17    2   9   69.83( 225)    0   0  |    0   2  |   56.81  316 |   57.18  316 |   58.72  306 |   59.43  295  CUSA
 316  Omaha                   =  56.84    5   9   71.43( 178)    0   1  |    0   2  |   56.73  317 |   58.40  305 |   54.44  327 |   61.20  287  SUMMIT
 317  Portland State          =  56.68    0  12   75.79(  85)    0   1  |    0   1  |   56.87  315 |   56.81  317 |   55.59  323 |   52.84  340  BIG SKY
 318  Coppin State            =  56.16    2  13   77.28(  65)    0   2  |    0   3  |   56.27  318 |   56.14  319 |   55.74  321 |   59.01  298  MEAC
 319  Alabama State           =  56.14    1   8   71.35( 183)    0   0  |    0   2  |   55.97  320 |   55.96  321 |   57.20  315 |   55.77  323  SWAC
 320  Tennessee State         =  56.07    4   9   73.64( 126)    0   3  |    0   4  |   56.08  319 |   56.00  320 |   56.16  318 |   61.03  289  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 321  Long Island University  =  55.88    2   9   69.65( 231)    0   0  |    0   0  |   55.95  321 |   55.83  322 |   55.65  322 |   55.74  326  NEC
 322  UMass Lowell            =  55.81    6   7   59.19( 360)    0   0  |    0   0  |   55.56  323 |   56.24  318 |   56.08  319 |   56.16  320  AM. EAST
 323  Boston University       =  55.75    2  10   62.41( 345)    0   0  |    0   0  |   55.58  322 |   55.60  323 |   56.73  317 |   53.08  339  PATRIOT
 324  Cal Poly                =  55.54    2   7   73.90( 121)    0   2  |    0   2  |   55.50  324 |   55.51  324 |   55.76  320 |   57.80  309  BIG WEST
 325  New Haven               =  54.95    2   9   66.23( 312)    0   1  |    0   2  |   55.03  326 |   55.16  325 |   54.23  330 |   51.41  346  NEC
 326  Grambling               =  54.93    1  11   81.35(  26)    0   2  |    0   3  |   55.15  325 |   54.78  328 |   54.31  328 |   57.66  310  SWAC
 327  Utah Tech               =  54.84    2   8   69.10( 238)    0   0  |    0   0  |   54.75  327 |   54.67  329 |   55.49  325 |   58.48  302  BIG SKY
 328  Queens University       =  54.83    4   7   63.05( 340)    0   1  |    0   2  |   54.66  328 |   55.09  326 |   55.08  326 |   58.10  306  ATLANTIC SUN
 329  Houston Christian       =  54.66    2  10   72.73( 140)    0   0  |    0   2  |   54.51  329 |   54.55  330 |   55.50  324 |   55.17  327  SOUTHLAND
 330  UT Martin               =  54.06    3  10   74.93(  96)    0   0  |    0   3  |   53.67  333 |   55.02  327 |   53.98  332 |   63.01  270  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 331  SE Louisiana            =  53.96    3   9   71.00( 190)    0   3  |    0   3  |   53.90  330 |   54.07  331 |   54.01  331 |   55.75  325  SOUTHLAND
 332  North Dakota            =  53.79    2   6   68.15( 266)    0   1  |    0   1  |   53.69  331 |   53.79  333 |   54.23  329 |   56.85  316  SUMMIT
 333  Manhattan               =  53.73    3   8   62.42( 344)    0   0  |    0   1  |   53.65  334 |   53.99  332 |   53.59  335 |   56.62  317  METRO
 334  Lafayette               =  53.46    1   9   64.72( 325)    0   0  |    0   2  |   53.68  332 |   52.79  336 |   53.73  334 |   51.73  344  PATRIOT
 335  Saint Peter's           =  53.05    1   9   73.01( 138)    0   0  |    0   1  |   52.90  336 |   53.41  334 |   53.03  337 |   50.91  351  METRO
 336  Stonehill               =  53.04    1  12   71.41( 179)    0   2  |    0   2  |   53.01  335 |   52.69  337 |   53.84  333 |   51.56  345  NEC
 337  Le Moyne                =  52.66    3  10   70.33( 212)    0   2  |    0   3  |   52.64  337 |   52.21  338 |   53.58  336 |   52.75  341  NEC
 338  Texas A&M-Corpus Christ =  52.51    2   8   70.36( 208)    0   1  |    0   1  |   52.42  338 |   52.92  335 |   52.10  340 |   53.82  333  SOUTHLAND
 339  Long Beach State        =  51.87    0  10   74.53( 104)    0   0  |    0   1  |   51.83  339 |   51.87  339 |   52.04  342 |   52.29  342  BIG WEST
 340  Evansville              =  51.49    1  13   68.89( 242)    0   2  |    0   2  |   51.26  340 |   51.66  340 |   52.11  339 |   53.71  335  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 341  Merrimack               =  51.41    0  12   70.29( 214)    0   0  |    0   1  |   51.19  342 |   51.28  341 |   52.61  338 |   53.24  338  METRO
 342  West Florida            =  51.30    3   9   63.10( 339)    0   0  |    0   0  |   51.20  341 |   51.09  342 |   52.10  341 |   53.47  337  ATLANTIC SUN
 343  Florida A&M             =  49.98    0   9   72.21( 156)    0   0  |    0   1  |   49.81  344 |   50.22  343 |   50.24  346 |   47.39  355  SWAC
 344  Morgan State            =  49.92    0  15   81.03(  30)    0   3  |    0   4  |   49.97  343 |   49.55  344 |   50.35  345 |   47.12  357  MEAC
 345  Colgate                 =  49.54    2   7   61.68( 352)    0   0  |    0   0  |   49.32  345 |   49.40  345 |   50.78  343 |   54.25  331  PATRIOT
 346  UNC Asheville           =  49.29    2   9   66.51( 308)    0   0  |    0   1  |   49.17  347 |   49.31  346 |   49.78  348 |   55.01  328  BIG SOUTH
 347  South Carolina State    =  49.25    6   9   61.25( 353)    0   0  |    0   2  |   49.26  346 |   48.77  348 |   50.11  347 |   54.21  332  MEAC
 348  Mount St. Mary's        =  48.98    3  10   69.97( 221)    0   2  |    0   3  |   48.70  348 |   48.77  349 |   50.59  344 |   57.61  311  METRO
 349  Gardner-Webb            =  48.78    0  13   67.27( 283)    0   2  |    0   3  |   48.59  349 |   48.99  347 |   49.19  349 |   47.37  356  BIG SOUTH
 350  North Carolina Central  =  48.10    1  14   71.51( 175)    0   2  |    0   3  |   47.70  350 |   48.56  350 |   48.96  350 |   51.35  348  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 351  Central Connecticut     =  47.05    3  11   66.10( 315)    0   0  |    0   0  |   47.40  351 |   46.53  352 |   46.51  353 |   51.09  350  NEC
 352  Presbyterian            =  46.72    0  10   68.73( 247)    0   0  |    0   0  |   46.86  352 |   46.88  351 |   45.79  356 |   40.80  362  BIG SOUTH
 353  Alcorn State            =  45.90    0   8   87.73(   5)    0   1  |    0   4  |   45.71  354 |   45.87  355 |   46.79  351 |   54.82  329  SWAC
 354  Bellarmine              =  45.81    0  11   75.82(  84)    0   2  |    0   2  |   45.80  353 |   45.74  356 |   45.99  354 |   39.49  363  ATLANTIC SUN
 355  Texas Southern          =  45.76    0  13   82.31(  20)    0   3  |    0   3  |   45.42  355 |   46.02  354 |   46.74  352 |   49.51  352  SWAC
 356  Delaware State          =  45.59    1  11   73.58( 128)    0   0  |    0   1  |   45.24  356 |   46.27  353 |   45.79  357 |   51.95  343  MEAC
 357  Chicago State           =  44.50    1  12   71.54( 174)    0   1  |    0   1  |   44.14  357 |   44.61  357 |   45.82  355 |   48.63  353  NEC
 358  Charleston Southern     =  44.34    1  13   69.75( 228)    0   0  |    0   0  |   44.07  358 |   44.47  358 |   45.24  358 |   51.20  349  BIG SOUTH
 359  Prairie View A&M        =  42.81    0   7   79.88(  42)    0   1  |    0   1  |   42.71  359 |   42.60  360 |   43.65  360 |   43.41  359  SWAC
 360  LSU New Orleans         =  42.17    0  13   68.72( 248)    0   0  |    0   1  |   41.51  360 |   42.75  359 |   43.92  359 |   43.38  360  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.45]                                               [  3.44]       [  3.42]       [  3.58]       [  3.04]
 361  Niagara                 =  41.38    1  11   63.91( 333)    0   1  |    0   1  |   41.12  361 |   41.64  361 |   42.00  361 |   44.37  358  METRO
 362  Mississippi Valley Stat =  39.30    0  14   68.70( 249)    0   0  |    0   1  |   38.48  362 |   40.41  362 |   40.72  362 |   41.83  361  SWAC
 363  Wagner                  =  38.11    0  10   74.17( 112)    0   0  |    0   2  |   37.38  363 |   38.71  363 |   40.09  363 |   48.39  354  NEC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.48     16   LSU
   2  BIG TEN                     96.79     18   Michigan
   3  ACC                         90.00     18   Duke
   4  BIG 12                      88.98     16   TCU
   5  BIG EAST                    84.58     11   UConn
   6  PAC-12                      75.99      9   Oregon State
   7  IVY                         75.06      8   Columbia
   8  A10                         75.03     14   Rhode Island
   9  AMERICAN                    74.51     13   South Florida
  10  WCC                         71.52     10   Portland
  11  BIG SKY                     70.38     11   Montana State
  12  SUN BELT                    70.32     14   James Madison
  13  MVC                         69.95     11   Murray State
  14  CUSA                        69.90     10   Missouri State
  15  MAC                         69.84     12   Miami (OH)
  16  MOUNTAIN WEST               69.56     10   UNLV
  17  SUMMIT                      69.00      8   South Dakota State
  18  UAC                         68.48      9   Abilene Christian
  19  CAA                         67.89     13   Monmouth
  20  AM. EAST                    66.83      9   Binghamton
  21  HORIZON                     66.26     12   Green Bay
  22  BIG WEST                    66.15     12   California Baptist
  23  SOCON                       65.33      9   Chattanooga
  24  PATRIOT                     63.49     10   Army
  25  OVC                         61.97      9   Southern Indiana
  26  ATLANTIC SUN                60.82      8   Florida Gulf Coast
  27  SOUTHLAND                   59.97     12   East Texas A&M
  28  METRO                       59.61     13   Fairfield
  29  BIG SOUTH                   57.88      9   High Point
  30  MEAC                        54.99      8   Howard
  31  SWAC                        53.34     12   Southern
  32  NEC                         52.99      9   Fairleigh Dickinson
```
