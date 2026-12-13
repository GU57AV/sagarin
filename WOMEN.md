# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-11. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 11 Friday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.61 = 8.6 points. The chance of winning is about
NORMDIST(margin / 11.8): favoured by 8.6, the home team wins 77% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
   1  LSU                     = 122.72   11   0   67.47( 277)    0   0  |    3   0  |  123.14    1 |  122.22    1 |  121.84    2 |  115.88    4  SEC
   2  Michigan                = 121.72   11   0   80.02(  39)    3   0  |    5   0  |  121.85    2 |  121.30    2 |  121.95    1 |  112.37    5  BIG TEN
   3  South Carolina          = 120.05   11   0   92.48(   3)    5   0  |    7   0  |  120.19    3 |  120.00    3 |  119.52    3 |  119.43    1  SEC
   4  Texas                   = 116.75   11   0   76.60(  82)    3   0  |    3   0  |  116.50    4 |  117.28    4 |  116.89    4 |  116.91    2  SEC
   5  UConn                   = 115.25    7   4  102.88(   1)    4   4  |    4   4  |  115.31    5 |  115.41    5 |  114.72    5 |  110.27    6  BIG EAST
   6  USC                     = 111.73    9   1   81.14(  29)    2   1  |    3   1  |  112.13    6 |  111.63    6 |  110.22    6 |  101.89   12  BIG TEN
   7  Notre Dame              = 107.36   10   0   81.74(  24)    2   0  |    4   0  |  107.55    7 |  107.45    7 |  106.37    8 |  106.73    7  ACC
   8  UCLA                    = 107.16   10   0   78.57(  54)    1   0  |    4   0  |  107.14    8 |  106.97    8 |  107.62    7 |  116.83    3  BIG TEN
   9  Kentucky                = 106.16   11   0   70.68( 211)    1   0  |    3   0  |  106.15    9 |  106.55    9 |  105.46    9 |  105.37    8  SEC
  10  Duke                    = 105.40    6   3   82.81(  18)    0   2  |    1   3  |  105.55   10 |  105.42   10 |  104.73   10 |   99.77   18  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
  11  Iowa                    = 104.67   10   1   80.76(  31)    2   1  |    3   1  |  104.72   12 |  104.63   11 |  104.51   11 |  103.31    9  BIG TEN
  12  Louisville              = 104.67   11   2   69.40( 244)    1   2  |    1   2  |  104.77   11 |  104.58   12 |  104.40   12 |  102.80   10  ACC
  13  Oklahoma                = 104.32    9   2   69.68( 234)    0   1  |    2   2  |  104.44   14 |  104.41   13 |  103.64   14 |  100.24   16  SEC
  14  Tennessee               = 104.13   10   2   70.87( 208)    0   1  |    0   2  |  104.38   15 |  103.64   16 |  104.03   13 |   95.86   27  SEC
  15  Illinois                = 104.06    9   0   71.23( 196)    0   0  |    1   0  |  104.48   13 |  103.72   15 |  102.89   16 |   96.69   24  BIG TEN
  16  TCU                     = 103.74   12   1   69.28( 248)    0   1  |    1   1  |  103.87   16 |  103.87   14 |  102.89   15 |  101.73   13  BIG 12
  17  Maryland                = 102.58    8   3   78.23(  60)    0   3  |    1   3  |  102.67   17 |  103.04   17 |  101.38   19 |   99.10   19  BIG TEN
  18  Ohio State              = 102.43    8   2   76.00(  89)    0   2  |    1   2  |  102.55   18 |  102.48   19 |  101.82   18 |  100.38   14  BIG TEN
  19  Vanderbilt              = 102.33   10   2   67.65( 273)    0   2  |    0   2  |  102.38   19 |  102.49   18 |  101.83   17 |   98.75   21  SEC
  20  Nebraska                = 100.69    9   1   63.57( 333)    0   1  |    0   1  |  101.00   20 |  100.58   20 |   99.55   21 |   96.49   25  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
  21  Michigan State          =  99.54   10   1   65.98( 305)    0   0  |    0   1  |   99.55   21 |   99.48   21 |   99.66   20 |   97.97   23  BIG TEN
  22  Washington              =  99.16    9   1   72.62( 158)    1   1  |    1   1  |   99.47   22 |   98.46   24 |   99.16   22 |   96.10   26  BIG TEN
  23  Baylor                  =  99.14   11   1   65.24( 311)    0   1  |    0   1  |   99.32   23 |   98.94   22 |   98.77   23 |   93.79   31  BIG 12
  24  Minnesota               =  98.40   11   0   75.90(  91)    0   0  |    0   0  |   98.41   24 |   98.27   25 |   98.58   24 |  102.16   11  BIG TEN
  25  Oklahoma State          =  98.39    9   3   72.10( 176)    0   2  |    1   2  |   98.38   25 |   98.46   23 |   98.34   25 |   90.42   42  BIG 12
  26  Virginia Tech           =  97.73   11   0   72.31( 165)    3   0  |    3   0  |   97.74   26 |   97.69   26 |   97.79   26 |  100.27   15  ACC
  27  West Virginia           =  96.72    9   1   76.51(  84)    0   1  |    0   1  |   96.61   27 |   96.65   28 |   97.33   27 |  100.05   17  BIG 12
  28  NC State                =  96.56    9   3   79.96(  41)    0   2  |    0   3  |   96.61   28 |   96.39   29 |   96.69   29 |   95.02   29  ACC
  29  North Carolina          =  96.49    9   3   79.83(  42)    0   3  |    1   3  |   96.47   29 |   96.73   27 |   96.16   31 |   98.80   20  ACC
  30  Ole Miss                =  96.31    8   1   67.99( 267)    0   1  |    1   1  |   96.31   30 |   95.84   31 |   97.15   28 |   98.05   22  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
  31  Alabama                 =  95.94   10   2   61.33( 350)    0   0  |    0   1  |   95.82   31 |   96.03   30 |   96.27   30 |   90.14   43  SEC
  32  Mississippi State       =  95.49    9   1   71.36( 193)    0   1  |    2   1  |   95.54   32 |   95.76   32 |   94.74   32 |   92.66   33  SEC
  33  Miami                   =  92.75   10   1   65.99( 304)    0   1  |    0   1  |   93.07   33 |   91.85   36 |   93.04   34 |   91.64   38  ACC
  34  Oregon                  =  92.71    9   3   77.25(  75)    0   1  |    1   2  |   92.67   34 |   92.43   33 |   93.39   33 |   92.06   35  BIG TEN
  35  Butler                  =  92.34   12   0   69.41( 242)    0   0  |    0   0  |   92.52   35 |   92.37   34 |   91.54   35 |   87.71   47  BIG EAST
  36  California              =  91.76   11   0   71.35( 194)    0   0  |    0   0  |   91.90   36 |   91.75   37 |   91.23   36 |   94.19   30  ACC
  37  Indiana                 =  91.71   10   2   70.35( 217)    0   0  |    0   1  |   91.88   37 |   91.90   35 |   90.64   39 |   85.62   56  BIG TEN
  38  Arizona State           =  91.39   11   0   66.38( 296)    0   0  |    0   0  |   91.46   38 |   91.41   38 |   91.03   38 |   91.96   37  BIG 12
  39  Clemson                 =  90.16   10   2   66.05( 302)    0   2  |    0   2  |   90.25   39 |   90.23   40 |   89.67   40 |   90.79   41  ACC
  40  Iowa State              =  90.16   10   2   68.11( 265)    0   2  |    0   2  |   90.02   40 |   89.99   41 |   91.03   37 |   92.04   36  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
  41  Virginia                =  89.68    8   4   73.67( 139)    0   1  |    0   2  |   89.44   41 |   90.99   39 |   88.27   48 |   83.97   65  ACC
  42  Georgia                 =  89.38    8   3   71.72( 184)    0   0  |    0   2  |   89.32   42 |   89.43   42 |   89.53   42 |   88.11   45  SEC
  43  Syracuse                =  89.27    9   1   72.11( 175)    1   0  |    2   0  |   89.22   43 |   89.18   43 |   89.63   41 |   93.09   32  ACC
  44  Columbia                =  89.03    9   3   82.57(  19)    0   3  |    0   3  |   89.00   45 |   89.17   45 |   88.90   43 |   92.37   34  IVY
  45  St. John's              =  88.95    8   3   75.39( 104)    0   2  |    0   2  |   89.16   44 |   89.17   44 |   87.64   53 |   82.80   71  BIG EAST
  46  BYU                     =  88.82   10   2   71.19( 200)    0   0  |    0   0  |   88.91   46 |   88.84   46 |   88.39   45 |   85.35   59  BIG 12
  47  Princeton               =  88.65   10   3   82.29(  22)    0   1  |    1   1  |   88.62   48 |   88.61   47 |   88.85   44 |   91.21   39  IVY
  48  Wisconsin               =  88.56    8   4   69.95( 224)    0   1  |    0   2  |   88.73   47 |   88.59   48 |   87.79   52 |   80.45   91  BIG TEN
  49  Villanova               =  88.45    7   5   83.53(  14)    0   2  |    0   3  |   88.46   49 |   88.49   49 |   88.33   47 |   87.74   46  BIG EAST
  50  Colorado                =  88.32   10   0   71.13( 204)    0   0  |    2   0  |   88.30   50 |   88.34   50 |   88.37   46 |   95.73   28  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
  51  South Dakota State      =  88.17    5   4   86.42(   6)    0   3  |    0   3  |   88.12   51 |   88.28   51 |   88.17   50 |   87.25   48  SUMMIT
  52  Fairfield               =  87.93    7   3   80.52(  34)    0   0  |    1   2  |   87.93   52 |   87.86   52 |   88.05   51 |   86.18   52  METRO
  53  Utah                    =  87.53    8   2   68.15( 264)    0   1  |    0   2  |   87.60   53 |   87.44   53 |   87.40   55 |   85.25   60  BIG 12
  54  Texas Tech              =  87.35    8   2   72.16( 171)    0   0  |    0   1  |   87.39   54 |   87.19   54 |   87.44   54 |   90.91   40  BIG 12
  55  Kansas State            =  87.15   10   3   71.66( 186)    0   1  |    0   3  |   87.27   55 |   86.28   59 |   88.20   49 |   86.12   53  BIG 12
  56  Rhode Island            =  86.88    5   5   80.75(  32)    0   0  |    0   4  |   86.90   57 |   87.04   56 |   86.47   56 |   82.23   75  A10
  57  Harvard                 =  86.73    8   5   81.42(  26)    0   2  |    1   3  |   87.00   56 |   86.41   58 |   86.15   58 |   85.35   58  IVY
  58  Rutgers                 =  86.62   11   2   68.18( 262)    0   1  |    1   1  |   86.67   58 |   86.77   57 |   86.10   59 |   84.53   63  BIG TEN
  59  Kansas                  =  86.36    8   3   75.54( 100)    0   2  |    0   2  |   86.43   59 |   86.21   60 |   86.31   57 |   87.21   50  BIG 12
  60  Florida                 =  86.19    6   4   76.86(  77)    0   0  |    0   2  |   85.92   60 |   87.10   55 |   85.63   60 |   83.82   67  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
  61  Montana State           =  85.55    3   3   83.96(  12)    0   2  |    0   2  |   85.67   61 |   85.58   62 |   85.00   62 |   81.85   81  BIG SKY
  62  Auburn                  =  85.41    9   2   76.01(  88)    0   0  |    1   1  |   85.47   62 |   85.52   63 |   84.98   65 |   87.23   49  SEC
  63  Idaho                   =  85.28    7   1   69.87( 228)    0   0  |    0   0  |   85.03   64 |   86.01   61 |   84.99   63 |   82.37   74  BIG SKY
  64  Rice                    =  85.04   10   1   69.42( 241)    0   0  |    0   1  |   85.07   63 |   85.01   64 |   84.98   64 |   88.37   44  AMERICAN
  65  Florida State           =  84.82    9   2   70.66( 212)    0   1  |    0   1  |   84.97   65 |   84.74   66 |   84.38   67 |   83.79   68  ACC
  66  Miami (OH)              =  84.60    7   1   69.41( 243)    0   0  |    0   0  |   84.75   66 |   84.54   67 |   84.08   68 |   84.42   64  MAC
  67  Richmond                =  84.59    9   2   70.15( 222)    0   0  |    1   1  |   84.50   68 |   84.52   68 |   85.14   61 |   86.55   51  A10
  68  Green Bay               =  84.59    6   3   79.53(  43)    0   2  |    1   2  |   84.71   67 |   84.76   65 |   83.76   71 |   82.63   73  HORIZON
  69  James Madison           =  84.27    7   5   74.21( 129)    0   0  |    0   2  |   84.25   69 |   84.18   69 |   84.50   66 |   82.01   78  SUN BELT
  70  Louisiana Tech          =  84.04    7   3   71.82( 183)    0   0  |    0   2  |   84.04   70 |   84.04   70 |   84.02   69 |   82.65   72  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
  71  Seton Hall              =  83.67    6   7   84.37(  10)    0   2  |    1   4  |   83.65   71 |   83.58   71 |   83.89   70 |   81.85   82  BIG EAST
  72  UNLV                    =  83.51    4   5   82.40(  20)    0   2  |    0   4  |   83.60   72 |   83.54   72 |   83.12   73 |   80.14   92  MOUNTAIN WEST
  73  Murray State            =  83.50    6   4   72.43( 162)    0   0  |    0   2  |   83.49   73 |   83.48   73 |   83.56   72 |   78.92  102  MVC
  74  Illinois State          =  82.91    8   2   72.25( 168)    0   0  |    0   0  |   82.99   74 |   82.97   74 |   82.44   77 |   81.42   85  MVC
  75  Georgia Tech            =  82.60    6   5   78.37(  58)    0   1  |    1   5  |   82.53   78 |   82.60   75 |   82.91   75 |   82.01   79  ACC
  76  Saint Joseph's          =  82.57    4   5   84.90(   9)    0   2  |    0   4  |   82.65   76 |   82.59   76 |   82.20   78 |   81.11   87  A10
  77  Missouri                =  82.47    8   4   69.02( 254)    0   1  |    0   1  |   82.63   77 |   82.28   81 |   82.10   79 |   79.20   99  SEC
  78  Santa Clara             =  82.47    7   2   75.40( 103)    0   0  |    0   1  |   82.45   80 |   82.48   78 |   82.50   76 |   85.90   54  WCC
  79  Pennsylvania            =  82.43    7   3   75.58(  98)    0   1  |    0   2  |   82.47   79 |   82.57   77 |   81.97   81 |   83.39   69  IVY
  80  Gonzaga                 =  82.39    7   5   76.46(  86)    0   0  |    0   2  |   82.24   81 |   82.40   79 |   83.05   74 |   81.37   86  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
  81  Portland                =  81.97    5   3   70.92( 206)    0   0  |    0   1  |   82.13   82 |   82.00   83 |   81.21   84 |   75.97  121  WCC
  82  South Florida           =  81.96    8   3   73.16( 150)    0   0  |    0   0  |   81.93   84 |   82.33   80 |   81.39   83 |   82.96   70  AMERICAN
  83  Temple                  =  81.94    8   1   76.59(  83)    0   0  |    1   0  |   82.03   83 |   81.95   84 |   81.56   82 |   85.46   57  AMERICAN
  84  Davidson                =  81.94    4   7   80.11(  38)    0   2  |    0   5  |   81.85   85 |   82.12   82 |   81.97   80 |   75.03  134  A10
  85  Pittsburgh              =  81.63    7   2   58.32( 359)    0   0  |    0   0  |   82.88   75 |   80.03   92 |   79.23   95 |   68.34  204  ACC
  86  Abilene Christian       =  81.54    6   1   69.62( 236)    0   1  |    0   1  |   81.69   86 |   81.70   85 |   80.59   87 |   80.68   89  UAC
  87  Tulane                  =  80.96    8   1   61.70( 347)    0   0  |    0   1  |   81.07   87 |   81.25   87 |   79.94   91 |   79.82   94  AMERICAN
  88  George Mason            =  80.90    9   4   75.87(  92)    0   1  |    0   2  |   80.92   88 |   80.87   88 |   80.84   86 |   83.91   66  A10
  89  Creighton               =  80.74    6   3   77.71(  69)    0   1  |    0   1  |   80.67   89 |   81.48   86 |   79.65   93 |   81.57   84  BIG EAST
  90  North Dakota State      =  80.50    2   6   81.36(  27)    0   0  |    0   1  |   80.42   91 |   80.47   89 |   80.92   85 |   76.07  120  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
  91  Arizona                 =  80.40    8   2   74.67( 121)    0   2  |    0   2  |   80.44   90 |   80.36   90 |   80.28   88 |   85.21   61  BIG 12
  92  Georgetown              =  80.23    6   6   74.21( 128)    0   0  |    0   3  |   80.40   92 |   79.89   93 |   80.18   89 |   75.41  126  BIG EAST
  93  Arkansas                =  79.85    9   1   65.87( 306)    0   0  |    0   0  |   80.28   93 |   78.98   95 |   79.63   94 |   82.06   77  SEC
  94  Oregon State            =  79.83    5   4   77.26(  74)    0   1  |    1   1  |   79.82   94 |   79.83   94 |   79.85   92 |   79.82   95  PAC-12
  95  Stanford                =  79.62    6   5   81.35(  28)    0   1  |    0   2  |   79.27   95 |   80.18   91 |   80.06   90 |   84.82   62  ACC
  96  Missouri State          =  78.78    7   3   72.05( 178)    0   1  |    0   1  |   79.02   96 |   78.71   97 |   77.83  105 |   78.75  103  CUSA
  97  Marshall                =  78.74    6   3   75.25( 107)    0   2  |    0   2  |   78.79   98 |   78.78   96 |   78.42   96 |   81.93   80  SUN BELT
  98  Houston                 =  78.61    9   3   65.18( 312)    0   1  |    0   1  |   78.88   97 |   78.41  101 |   77.82  106 |   77.49  109  BIG 12
  99  Fresno State            =  78.58    8   1   69.26( 249)    0   0  |    0   1  |   78.64  100 |   78.56   99 |   78.38   97 |   80.63   90  PAC-12
 100  Army                    =  78.58    7   3   75.45( 102)    0   0  |    0   1  |   78.78   99 |   78.61   98 |   77.66  108 |   78.96  101  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 101  Marquette               =  78.37    5   7   79.29(  45)    0   2  |    0   5  |   78.40  102 |   78.44  100 |   78.07  100 |   76.44  116  BIG EAST
 102  San Francisco           =  78.18    8   1   71.14( 203)    0   0  |    0   1  |   78.46  101 |   77.63  108 |   77.99  102 |   82.22   76  WCC
 103  Loyola Marymount        =  78.16    7   3   72.58( 159)    0   0  |    0   1  |   78.32  103 |   78.36  102 |   77.11  113 |   79.63   97  WCC
 104  Xavier                  =  77.90    6   4   74.05( 134)    0   0  |    0   1  |   78.05  104 |   78.10  103 |   76.92  115 |   74.88  136  BIG EAST
 105  Massachusetts           =  77.86    4   6   78.29(  59)    0   2  |    0   2  |   77.99  105 |   77.68  107 |   77.62  110 |   75.13  131  MAC
 106  San Diego State         =  77.82    6   6   73.12( 152)    0   0  |    0   2  |   77.72  107 |   77.81  105 |   78.22   98 |   77.10  112  PAC-12
 107  California Baptist      =  77.74    7   3   71.98( 179)    0   0  |    0   0  |   77.86  106 |   77.95  104 |   76.83  117 |   77.68  108  BIG WEST
 108  Wake Forest             =  77.48    7   4   66.39( 295)    0   0  |    0   1  |   77.54  108 |   77.13  111 |   77.87  104 |   75.35  128  ACC
 109  Middle Tennessee        =  77.43    7   3   74.89( 117)    0   1  |    0   1  |   77.37  112 |   77.37  109 |   77.76  107 |   79.71   96  CUSA
 110  UC Irvine               =  77.40    5   3   69.21( 251)    0   1  |    0   1  |   77.47  110 |   76.97  114 |   77.91  103 |   76.74  114  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 111  Northwestern            =  77.40    6   5   75.12( 110)    0   0  |    1   1  |   77.40  111 |   77.27  110 |   77.64  109 |   76.77  113  BIG TEN
 112  UC San Diego            =  77.36    5   2   72.14( 174)    0   1  |    0   1  |   77.18  114 |   77.81  106 |   77.32  112 |   78.68  104  BIG WEST
 113  Grand Canyon            =  77.28    8   3   73.17( 149)    0   0  |    1   0  |   77.49  109 |   77.09  112 |   76.71  120 |   80.85   88  MOUNTAIN WEST
 114  Purdue                  =  77.23    7   3   68.10( 266)    0   1  |    0   1  |   77.13  116 |   77.00  113 |   78.12   99 |   81.64   83  BIG TEN
 115  Southern Indiana        =  77.21    1   7   87.99(   4)    0   2  |    0   3  |   77.36  113 |   76.80  117 |   77.32  111 |   70.43  180  OVC
 116  Texas A&M               =  76.89    9   1   61.70( 348)    0   0  |    0   1  |   76.68  122 |   76.77  119 |   78.04  101 |   85.70   55  SEC
 117  DePaul                  =  76.85    9   4   69.01( 255)    0   1  |    0   3  |   76.96  117 |   76.94  115 |   76.19  125 |   76.49  115  BIG EAST
 118  Northern Colorado       =  76.84    4   3   80.00(  40)    0   1  |    0   2  |   76.88  118 |   76.74  120 |   76.86  116 |   77.15  111  BIG SKY
 119  UC Santa Barbara        =  76.83    6   2   66.02( 303)    0   0  |    0   1  |   77.15  115 |   76.48  124 |   76.16  126 |   75.47  125  BIG WEST
 120  Memphis                 =  76.76    6   3   79.09(  48)    0   1  |    1   2  |   76.87  119 |   76.94  116 |   75.96  127 |   79.42   98  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 121  Southern Miss           =  76.67    7   3   69.46( 238)    0   0  |    0   1  |   76.54  124 |   76.80  118 |   77.01  114 |   75.76  122  SUN BELT
 122  Texas State             =  76.54   10   0   59.55( 356)    0   0  |    0   0  |   76.74  120 |   76.57  122 |   75.61  129 |   76.25  119  PAC-12
 123  UIC                     =  76.46    8   2   71.37( 192)    0   1  |    0   2  |   76.45  125 |   76.54  123 |   76.34  124 |   79.09  100  MVC
 124  Tulsa                   =  76.35    7   2   61.78( 346)    1   0  |    1   0  |   76.11  128 |   76.63  121 |   76.82  119 |   75.15  129  AMERICAN
 125  Liberty                 =  76.30    3   5   78.01(  64)    0   0  |    0   1  |   76.71  121 |   75.78  126 |   75.55  131 |   72.06  163  CUSA
 126  Colorado State          =  76.27    7   3   62.84( 335)    0   0  |    0   0  |   76.42  126 |   75.76  129 |   76.57  121 |   76.33  117  PAC-12
 127  North Texas             =  75.99    5   2   67.12( 286)    0   1  |    0   1  |   75.86  129 |   75.84  125 |   76.83  118 |   78.34  105  AMERICAN
 128  High Point              =  75.99    5   5   69.69( 233)    0   0  |    0   0  |   76.65  123 |   74.70  139 |   75.58  130 |   71.18  171  BIG SOUTH
 129  UTSA                    =  75.87    4   5   78.55(  55)    0   2  |    0   2  |   75.79  130 |   75.77  127 |   76.36  123 |   75.48  124  AMERICAN
 130  Monmouth                =  75.86    7   3   69.30( 246)    0   1  |    0   1  |   76.28  127 |   75.77  128 |   74.21  142 |   75.13  130  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 131  Ball State              =  75.68    3   7   80.44(  35)    0   3  |    0   3  |   75.62  132 |   75.43  132 |   76.37  122 |   74.37  139  MAC
 132  Cincinnati              =  75.58    7   4   71.93( 181)    0   1  |    0   1  |   75.54  133 |   75.50  131 |   75.89  128 |   78.26  106  BIG 12
 133  Toledo                  =  75.57    5   4   73.84( 136)    0   2  |    0   2  |   75.67  131 |   75.64  130 |   75.03  135 |   75.11  133  MAC
 134  Belmont                 =  75.39    3   7   82.90(  17)    0   2  |    0   5  |   75.41  136 |   75.36  133 |   75.39  132 |   74.95  135  MVC
 135  St. Thomas              =  75.35    4   4   74.76( 119)    0   1  |    0   1  |   75.48  135 |   75.25  135 |   74.97  136 |   72.79  151  SUMMIT
 136  Florida Gulf Coast      =  75.29    4   5   77.63(  70)    0   2  |    0   3  |   75.51  134 |   75.25  136 |   74.44  139 |   72.27  160  ATLANTIC SUN
 137  SMU                     =  75.14    8   5   71.59( 189)    0   0  |    1   2  |   75.23  137 |   75.26  134 |   74.54  137 |   74.67  138  ACC
 138  UCF                     =  74.91   10   3   64.63( 322)    0   0  |    0   0  |   74.83  140 |   74.92  138 |   75.24  133 |   77.23  110  BIG 12
 139  Coastal Carolina        =  74.89    4   4   72.31( 166)    0   0  |    0   2  |   74.98  139 |   74.93  137 |   74.46  138 |   72.50  156  SUN BELT
 140  Eastern Washington      =  74.77    4   4   76.28(  87)    0   0  |    0   0  |   75.00  138 |   74.50  142 |   74.32  141 |   72.02  165  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 141  Elon                    =  74.65    4   4   75.58(  97)    0   0  |    0   2  |   74.79  141 |   74.51  141 |   74.35  140 |   71.55  168  CAA
 142  George Washington       =  74.52    5   5   72.17( 170)    0   0  |    0   1  |   74.59  142 |   74.54  140 |   74.19  143 |   72.38  157  A10
 143  UC Davis                =  74.29    4   5   74.27( 126)    0   0  |    0   0  |   74.31  145 |   74.38  143 |   74.02  144 |   72.03  164  MOUNTAIN WEST
 144  Boston College          =  74.21    7   5   71.69( 185)    0   0  |    1   2  |   74.44  144 |   73.15  150 |   75.15  134 |   74.10  140  ACC
 145  Washington State        =  74.05    3   7   81.76(  23)    0   1  |    0   3  |   74.55  143 |   73.53  145 |   72.83  151 |   69.76  189  PAC-12
 146  Jacksonville            =  74.03    2   4   80.26(  37)    0   0  |    0   2  |   74.10  146 |   74.03  144 |   73.69  146 |   72.34  158  ATLANTIC SUN
 147  Pepperdine              =  73.50    4   5   73.42( 145)    0   0  |    0   1  |   73.55  148 |   73.48  146 |   73.33  147 |   72.21  162  WCC
 148  Lehigh                  =  73.41    4   6   79.32(  44)    0   2  |    0   2  |   73.69  147 |   73.33  147 |   72.34  161 |   72.75  152  PATRIOT
 149  Furman                  =  73.38    6   4   66.34( 297)    0   0  |    0   0  |   73.38  149 |   73.07  151 |   74.00  145 |   68.81  197  SOCON
 150  Binghamton              =  73.22    7   5   75.60(  96)    0   0  |    0   0  |   73.22  150 |   73.19  149 |   73.29  148 |   76.28  118  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 151  Youngstown State        =  73.10    3   4   70.19( 220)    0   0  |    0   1  |   73.16  151 |   73.26  148 |   72.57  157 |   69.52  193  HORIZON
 152  Idaho State             =  72.95    6   4   69.75( 231)    0   0  |    0   1  |   72.95  156 |   72.95  152 |   72.96  149 |   73.19  150  BIG SKY
 153  Stony Brook             =  72.93    6   2   70.25( 219)    0   0  |    0   1  |   73.09  152 |   72.88  156 |   72.32  163 |   74.71  137  CAA
 154  Dayton                  =  72.91    5   4   74.14( 131)    0   0  |    0   1  |   72.97  154 |   72.89  155 |   72.69  153 |   73.87  142  A10
 155  UMBC                    =  72.88    5   5   67.37( 280)    0   0  |    0   0  |   73.01  153 |   72.82  158 |   72.47  158 |   67.96  209  AM. EAST
 156  Drexel                  =  72.81    5   4   72.32( 164)    0   0  |    0   1  |   72.74  159 |   72.92  153 |   72.88  150 |   72.59  154  CAA
 157  Towson                  =  72.77    4   4   77.11(  76)    0   2  |    0   3  |   72.93  157 |   72.92  154 |   71.79  172 |   71.16  172  CAA
 158  South Dakota            =  72.67    5   4   67.34( 281)    0   0  |    0   0  |   72.64  161 |   72.86  157 |   72.46  159 |   71.81  166  SUMMIT
 159  Austin Peay             =  72.65    4   3   63.32( 334)    0   0  |    0   0  |   72.65  160 |   72.63  160 |   72.67  154 |   68.75  199  UAC
 160  Sacramento State        =  72.64    6   4   67.46( 278)    0   0  |    0   0  |   72.96  155 |   72.07  165 |   72.33  162 |   70.90  175  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 161  VCU                     =  72.62    6   4   66.88( 291)    0   1  |    0   2  |   72.79  158 |   72.58  161 |   71.98  169 |   71.01  174  A10
 162  Southern Utah           =  72.39    3   5   74.57( 122)    0   0  |    0   1  |   72.39  162 |   72.68  159 |   71.84  171 |   68.35  203  BIG SKY
 163  Chattanooga             =  72.30    5   3   64.94( 316)    0   0  |    0   0  |   72.26  163 |   72.13  163 |   72.77  152 |   69.11  196  SOCON
 164  Ohio                    =  72.12    3   3   74.47( 124)    0   0  |    0   1  |   72.13  165 |   72.17  162 |   71.98  168 |   73.24  149  MAC
 165  Radford                 =  72.08    5   3   74.94( 115)    0   1  |    0   2  |   72.12  166 |   72.09  164 |   71.84  170 |   75.67  123  BIG SOUTH
 166  Duquesne                =  72.05    9   1   64.98( 314)    0   1  |    0   1  |   72.19  164 |   71.42  169 |   72.67  156 |   77.92  107  A10
 167  Howard                  =  71.88    4   8   73.84( 137)    0   0  |    0   1  |   71.90  167 |   71.98  166 |   71.59  173 |   68.20  207  MEAC
 168  Central Arkansas        =  71.71    2   5   74.95( 113)    0   1  |    0   1  |   71.58  169 |   71.72  167 |   72.23  164 |   68.40  201  UAC
 169  Boise State             =  71.71    4   6   69.67( 235)    0   0  |    0   0  |   71.71  168 |   71.53  168 |   72.01  167 |   68.80  198  PAC-12
 170  Charleston              =  71.48    4   2   70.70( 210)    0   1  |    0   2  |   71.31  171 |   71.24  174 |   72.67  155 |   79.97   93  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 171  Troy                    =  71.42    3   5   73.64( 141)    0   1  |    0   2  |   71.26  173 |   71.42  170 |   72.13  165 |   73.64  144  SUN BELT
 172  Hawai'i                 =  71.39    2   7   80.42(  36)    0   0  |    0   3  |   71.28  172 |   71.30  171 |   72.03  166 |   72.30  159  MOUNTAIN WEST
 173  La Salle                =  71.34    3   5   78.97(  49)    0   0  |    1   1  |   71.43  170 |   71.20  176 |   71.22  176 |   73.96  141  A10
 174  New Mexico              =  71.30    2   6   75.46( 101)    0   0  |    0   2  |   71.25  174 |   71.27  172 |   71.57  174 |   70.15  183  MOUNTAIN WEST
 175  Northern Iowa           =  71.22    1   8   85.88(   8)    0   2  |    0   3  |   71.18  176 |   71.18  177 |   71.50  175 |   69.90  187  MVC
 176  New Mexico State        =  71.04    6   4   67.71( 272)    0   0  |    0   0  |   71.17  177 |   71.17  178 |   70.22  182 |   67.31  213  CUSA
 177  App State               =  71.04    5   4   74.30( 125)    0   0  |    0   1  |   71.18  175 |   71.20  175 |   70.15  184 |   73.79  143  SUN BELT
 178  East Tennessee State    =  70.90    7   3   66.06( 301)    0   1  |    0   2  |   71.02  178 |   71.09  179 |   70.06  186 |   72.25  161  SOCON
 179  Saint Louis             =  70.84    7   4   67.02( 288)    0   0  |    0   0  |   70.69  180 |   71.24  173 |   70.70  179 |   70.84  176  A10
 180  San Diego               =  70.75    6   4   69.87( 227)    0   0  |    0   1  |   70.92  179 |   70.92  180 |   69.71  190 |   70.43  181  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 181  Georgia Southern        =  70.64    2   6   65.68( 309)    0   0  |    0   0  |   70.25  183 |   70.61  181 |   72.37  160 |   66.12  226  SUN BELT
 182  Providence              =  70.51    3   9   75.18( 109)    0   1  |    0   2  |   70.51  181 |   70.36  183 |   70.77  178 |   66.61  221  BIG EAST
 183  Vermont                 =  70.44    5   4   69.92( 226)    0   0  |    0   1  |   70.41  182 |   70.18  185 |   71.06  177 |   75.40  127  AM. EAST
 184  Bradley                 =  70.26    6   5   70.36( 216)    0   0  |    0   2  |   70.20  185 |   70.38  182 |   70.28  181 |   72.55  155  MVC
 185  Maine                   =  70.24    5   6   76.62(  81)    0   2  |    0   3  |   70.24  184 |   70.27  184 |   70.19  183 |   73.52  147  AM. EAST
 186  Eastern Kentucky        =  70.14    5   3   65.13( 313)    0   1  |    0   1  |   70.10  186 |   70.13  186 |   70.31  180 |   73.58  146  UAC
 187  Utah Valley             =  69.95    4   4   72.68( 157)    0   0  |    0   1  |   70.00  187 |   69.92  187 |   69.78  189 |   70.84  177  BIG WEST
 188  Air Force               =  69.88    4   6   69.43( 239)    0   0  |    0   0  |   69.94  188 |   69.89  188 |   69.59  192 |   67.10  215  MOUNTAIN WEST
 189  Holy Cross              =  69.80    4   5   74.97( 112)    0   0  |    0   0  |   69.84  189 |   69.71  189 |   69.81  188 |   71.59  167  PATRIOT
 190  Charlotte               =  69.54    3   6   74.18( 130)    0   0  |    0   0  |   69.42  190 |   69.51  190 |   70.11  185 |   70.14  184  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 191  Navy                    =  69.36    5   5   73.39( 146)    0   1  |    0   1  |   69.34  191 |   69.36  191 |   69.44  193 |   73.63  145  PATRIOT
 192  Sam Houston             =  69.28    3   3   75.24( 108)    0   0  |    0   1  |   69.24  193 |   69.21  194 |   69.63  191 |   72.65  153  CUSA
 193  Southern Illinois       =  69.28    7   3   63.83( 330)    0   0  |    0   1  |   69.33  192 |   69.24  193 |   69.15  195 |   69.67  191  MVC
 194  William & Mary          =  69.18    5   2   67.34( 282)    0   0  |    0   1  |   69.16  194 |   69.26  192 |   69.11  196 |   73.34  148  CAA
 195  Robert Morris           =  69.02    5   5   70.54( 214)    0   0  |    0   1  |   69.02  196 |   69.07  195 |   68.98  198 |   69.64  192  HORIZON
 196  Arkansas State          =  69.01    2   8   73.19( 148)    0   1  |    0   1  |   68.87  197 |   68.81  196 |   70.00  187 |   67.81  210  SUN BELT
 197  Fairleigh Dickinson     =  68.71    5   6   69.29( 247)    0   4  |    0   4  |   69.05  195 |   68.13  201 |   68.33  200 |   69.80  188  NEC
 198  Pacific                 =  68.59    3   6   75.11( 111)    0   1  |    0   1  |   68.68  198 |   68.54  197 |   68.32  202 |   69.32  194  WCC
 199  Old Dominion            =  68.48    3   6   73.11( 153)    0   0  |    0   2  |   68.33  199 |   68.43  198 |   69.21  194 |   70.55  178  SUN BELT
 200  Eastern Michigan        =  68.36    1   8   79.27(  46)    0   2  |    0   3  |   68.30  200 |   68.23  200 |   68.87  199 |   64.61  247  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 201  Longwood                =  68.26    3   4   73.83( 138)    0   0  |    0   0  |   68.24  201 |   68.26  199 |   68.32  201 |   70.45  179  BIG SOUTH
 202  Penn State              =  68.03    1  10   80.76(  30)    0   2  |    0   3  |   67.87  203 |   67.86  204 |   69.02  197 |   68.06  208  BIG TEN
 203  Montana                 =  68.03    2   4   78.91(  50)    0   0  |    0   1  |   68.09  202 |   67.99  203 |   67.86  203 |   65.54  230  BIG SKY
 204  North Florida           =  67.75    5   4   71.08( 205)    0   0  |    0   0  |   67.83  204 |   68.08  202 |   66.81  211 |   68.33  205  ATLANTIC SUN
 205  Western Kentucky        =  67.63    4   3   67.18( 283)    0   1  |    0   1  |   67.71  206 |   67.75  205 |   67.11  207 |   66.18  225  CUSA
 206  Florida Atlantic        =  67.47    4   6   71.56( 190)    0   1  |    0   2  |   67.63  207 |   67.49  207 |   66.74  214 |   66.76  219  AMERICAN
 207  UT Arlington            =  67.47    3   4   67.05( 287)    0   1  |    0   1  |   67.80  205 |   66.60  214 |   67.69  204 |   65.91  227  UAC
 208  East Texas A&M          =  67.15    3   5   73.50( 144)    0   1  |    0   1  |   67.24  208 |   67.26  208 |   66.54  215 |   64.85  244  SOUTHLAND
 209  UNC Wilmington          =  67.04    4   2   62.39( 338)    0   0  |    0   0  |   67.17  209 |   67.17  209 |   66.23  217 |   63.63  256  CAA
 210  Bryant                  =  67.00    7   2   61.53( 349)    0   0  |    0   0  |   66.79  211 |   67.61  206 |   66.77  212 |   71.09  173  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 211  Delaware                =  66.99    3   6   73.66( 140)    0   0  |    0   3  |   66.93  210 |   67.09  210 |   67.04  208 |   62.94  266  CUSA
 212  Drake                   =  66.80    3   7   73.62( 142)    0   1  |    0   2  |   66.72  212 |   67.01  211 |   66.76  213 |   65.32  236  MVC
 213  Purdue Fort Wayne       =  66.70    4   5   66.77( 292)    0   0  |    0   0  |   66.55  214 |   66.68  212 |   67.35  205 |   67.42  212  HORIZON
 214  St. Bonaventure         =  66.53    7   3   64.81( 319)    0   0  |    0   0  |   66.48  216 |   66.51  215 |   66.81  210 |   69.96  186  A10
 215  Iona                    =  66.50    5   5   66.95( 289)    0   1  |    0   1  |   66.55  213 |   66.66  213 |   65.97  218 |   64.76  246  METRO
 216  Brown                   =  66.35    5   7   67.17( 284)    0   0  |    0   1  |   66.22  217 |   66.19  218 |   67.26  206 |   66.33  223  IVY
 217  Western Michigan        =  66.34    3   4   70.27( 218)    0   0  |    0   1  |   66.51  215 |   65.85  221 |   66.53  216 |   65.31  237  MAC
 218  Bowling Green           =  66.09    3   5   67.90( 269)    0   0  |    0   0  |   66.20  218 |   65.92  220 |   65.93  219 |   65.34  235  MAC
 219  Siena                   =  65.94    7   5   63.97( 328)    0   0  |    0   1  |   65.94  219 |   66.01  219 |   65.81  224 |   67.04  217  METRO
 220  UAB                     =  65.85    2   5   70.89( 207)    0   0  |    0   1  |   65.69  221 |   66.25  217 |   65.80  225 |   65.26  239  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 221  Stephen F. Austin       =  65.79    2   5   74.51( 123)    0   0  |    0   0  |   65.85  220 |   65.06  227 |   66.91  209 |   68.20  206  SOUTHLAND
 222  Oakland                 =  65.60    4   4   75.63(  95)    0   1  |    0   2  |   65.63  223 |   65.58  224 |   65.53  226 |   69.12  195  HORIZON
 223  Akron                   =  65.56    3   7   78.58(  53)    0   2  |    0   3  |   65.64  222 |   65.67  222 |   65.00  232 |   64.28  249  MAC
 224  Nicholls                =  65.56    3   5   67.41( 279)    0   0  |    0   2  |   65.55  224 |   65.66  223 |   65.37  227 |   62.18  277  SOUTHLAND
 225  Tarleton State          =  65.13    2   4   72.29( 167)    0   2  |    0   2  |   65.13  226 |   65.23  225 |   64.97  233 |   64.83  245  UAC
 226  Florida International   =  65.11    2   5   65.82( 307)    0   0  |    0   1  |   65.00  227 |   64.97  230 |   65.83  223 |   63.39  260  CUSA
 227  Western Illinois        =  65.08    4   4   67.53( 276)    0   1  |    0   1  |   64.48  233 |   66.32  216 |   65.33  229 |   71.48  169  OVC
 228  Detroit Mercy           =  65.07    6   5   64.96( 315)    0   2  |    0   2  |   65.16  225 |   65.19  226 |   64.50  238 |   64.21  250  HORIZON
 229  Lamar                   =  65.02    2   6   74.91( 116)    0   0  |    0   0  |   64.80  228 |   65.05  228 |   65.87  221 |   65.59  229  SOUTHLAND
 230  NJIT                    =  64.87    8   3   61.27( 351)    0   0  |    0   0  |   64.80  229 |   64.77  233 |   65.37  228 |   70.12  185  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 231  North Alabama           =  64.72    4   4   68.69( 257)    0   1  |    0   3  |   64.77  230 |   64.81  232 |   64.36  240 |   67.75  211  UAC
 232  UAlbany                 =  64.72    8   2   60.84( 353)    0   0  |    0   1  |   64.52  232 |   64.55  234 |   65.88  220 |   75.11  132  AM. EAST
 233  Southern                =  64.64    0  10   96.21(   2)    0   5  |    0   7  |   64.35  236 |   65.05  229 |   65.16  231 |   65.08  242  SWAC
 234  Kansas City             =  64.61    2   8   75.68(  94)    0   1  |    0   1  |   64.75  231 |   64.50  236 |   64.19  243 |   61.56  283  SUMMIT
 235  Cal State Fullerton     =  64.56    4   3   68.34( 261)    0   0  |    0   0  |   64.36  235 |   64.32  238 |   65.85  222 |   69.68  190  BIG WEST
 236  Cleveland State         =  64.49    5   5   64.33( 324)    0   0  |    0   0  |   64.29  237 |   64.92  231 |   64.54  237 |   66.26  224  HORIZON
 237  Milwaukee               =  64.26    3   9   74.25( 127)    0   1  |    0   2  |   64.40  234 |   64.41  237 |   63.42  250 |   62.24  276  HORIZON
 238  Lindenwood              =  64.24    1   9   71.44( 191)    0   1  |    0   1  |   63.89  243 |   64.52  235 |   65.23  230 |   62.16  278  OVC
 239  Hofstra                 =  64.20    3   4   70.39( 215)    0   0  |    0   0  |   64.19  238 |   64.24  239 |   64.17  244 |   65.53  231  CAA
 240  Loyola Chicago          =  64.11    3   7   72.36( 163)    0   0  |    0   1  |   63.94  241 |   64.09  240 |   64.88  234 |   65.24  241  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 241  McNeese                 =  64.06    2   8   72.18( 169)    0   1  |    0   1  |   63.94  240 |   63.88  244 |   64.86  236 |   65.66  228  SOUTHLAND
 242  Weber State             =  63.97    3   4   63.61( 332)    0   0  |    0   0  |   63.89  242 |   63.91  243 |   64.44  239 |   62.74  269  BIG SKY
 243  North Carolina A&T      =  63.95    1   6   76.79(  78)    0   1  |    0   1  |   64.05  239 |   63.92  242 |   63.56  249 |   62.67  270  CAA
 244  Bucknell                =  63.89    3   7   66.17( 300)    0   0  |    0   0  |   63.77  244 |   63.96  241 |   64.26  241 |   59.53  299  PATRIOT
 245  East Carolina           =  63.72    3   6   70.08( 223)    0   0  |    0   1  |   63.46  248 |   63.70  247 |   64.86  235 |   66.39  222  AMERICAN
 246  Louisiana               =  63.54    5   5   66.22( 299)    0   0  |    0   0  |   63.56  245 |   63.79  245 |   63.00  262 |   63.17  262  SUN BELT
 247  Tennessee Tech          =  63.49    4   5   68.47( 259)    0   0  |    0   1  |   63.24  249 |   63.72  246 |   64.14  245 |   67.17  214  SOCON
 248  UTEP                    =  63.48    5   4   64.64( 321)    0   0  |    0   0  |   63.55  246 |   63.48  251 |   63.20  259 |   65.38  234  MOUNTAIN WEST
 249  Oral Roberts            =  63.39    1   8   87.69(   5)    0   3  |    0   4  |   63.19  252 |   63.49  250 |   64.07  246 |   63.25  261  SUMMIT
 250  Sacred Heart            =  63.38    1   8   71.61( 188)    0   1  |    0   2  |   63.49  247 |   63.17  253 |   63.30  252 |   53.77  337  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 251  Kent State              =  63.31    1   7   73.25( 147)    0   1  |    0   2  |   63.08  254 |   63.39  252 |   64.19  242 |   64.86  243  MAC
 252  UT Rio Grande Valley    =  63.17    1   9   78.06(  63)    0   0  |    0   1  |   63.07  255 |   63.15  254 |   63.67  248 |   61.15  287  SOUTHLAND
 253  Seattle U               =  63.17    4   5   66.45( 294)    0   1  |    0   1  |   63.20  251 |   63.62  249 |   62.25  269 |   60.52  289  WCC
 254  New Hampshire           =  63.14    6   4   58.97( 358)    0   0  |    0   0  |   63.23  250 |   62.88  260 |   63.24  255 |   62.26  275  AM. EAST
 255  Wichita State           =  63.13    3   6   71.34( 195)    0   1  |    0   1  |   63.10  253 |   63.14  255 |   63.25  254 |   63.90  253  AMERICAN
 256  Incarnate Word          =  63.00    3   5   73.61( 143)    0   0  |    0   0  |   63.04  256 |   62.79  262 |   63.21  258 |   66.71  220  SOUTHLAND
 257  Yale                    =  63.00    5   4   62.43( 337)    0   0  |    0   0  |   63.02  257 |   63.00  256 |   62.86  265 |   63.60  257  IVY
 258  IU Indianapolis         =  62.99    3   6   67.75( 271)    0   0  |    0   0  |   62.94  259 |   62.99  257 |   63.19  260 |   62.77  268  HORIZON
 259  Nevada                  =  62.97    1   9   72.53( 160)    0   0  |    0   0  |   62.93  260 |   62.88  261 |   63.33  251 |   60.32  294  MOUNTAIN WEST
 260  Loyola Maryland         =  62.94    3   5   66.30( 298)    0   0  |    0   0  |   62.95  258 |   62.93  258 |   62.89  264 |   61.83  280  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 261  Cal State Northridge    =  62.92    3   4   71.64( 187)    0   0  |    0   0  |   62.86  261 |   62.90  259 |   63.22  257 |   65.26  240  BIG WEST
 262  Wyoming                 =  62.38    3   6   76.48(  85)    0   0  |    0   1  |   62.24  262 |   62.29  263 |   63.18  261 |   68.67  200  MOUNTAIN WEST
 263  Stetson                 =  62.22    2   7   75.55(  99)    0   1  |    0   3  |   62.08  263 |   62.01  265 |   63.22  256 |   63.56  258  ATLANTIC SUN
 264  UL Monroe               =  62.13    1   8   71.14( 202)    0   0  |    0   2  |   61.91  266 |   62.05  264 |   63.25  253 |   60.42  292  SUN BELT
 265  Central Michigan        =  62.01    2   8   83.00(  16)    0   3  |    0   4  |   61.71  268 |   61.74  272 |   63.80  247 |   70.21  182  MAC
 266  Samford                 =  62.00    2   6   77.87(  66)    0   0  |    0   2  |   61.98  264 |   61.94  269 |   62.22  270 |   63.65  254  SOCON
 267  Hampton                 =  61.93    1   6   72.97( 154)    0   0  |    0   0  |   61.32  275 |   63.64  248 |   61.34  276 |   58.10  309  CAA
 268  Quinnipiac              =  61.90    2   7   67.58( 275)    0   0  |    0   1  |   61.63  270 |   61.98  268 |   62.91  263 |   64.17  252  METRO
 269  San José State          =  61.82    4   5   72.48( 161)    0   2  |    0   3  |   61.91  265 |   61.90  270 |   61.33  277 |   64.20  251  MOUNTAIN WEST
 270  Norfolk State           =  61.78    3   4   75.80(  93)    0   1  |    0   2  |   61.56  271 |   61.99  267 |   62.37  268 |   71.30  170  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 271  Wofford                 =  61.73    4   5   69.42( 240)    0   0  |    0   1  |   61.54  272 |   61.65  273 |   62.68  266 |   65.41  233  SOCON
 272  Indiana State           =  61.68    6   5   62.63( 336)    0   0  |    0   0  |   61.76  267 |   62.00  266 |   60.78  283 |   63.54  259  MVC
 273  Utah State              =  61.60    2   9   77.90(  65)    0   2  |    0   3  |   61.50  273 |   61.76  271 |   61.75  273 |   61.64  282  PAC-12
 274  Northeastern            =  61.57    3   5   63.89( 329)    0   0  |    0   0  |   61.65  269 |   61.54  274 |   61.29  278 |   59.29  302  CAA
 275  West Georgia            =  61.41    6   2   55.18( 363)    0   0  |    0   1  |   61.28  276 |   61.06  281 |   62.63  267 |   66.92  218  UAC
 276  Northern Arizona        =  61.26    0   7   83.75(  13)    0   1  |    0   2  |   61.40  274 |   61.34  276 |   60.52  287 |   60.47  290  BIG SKY
 277  Denver                  =  61.26    2   7   74.94( 114)    0   1  |    0   2  |   61.02  280 |   61.34  277 |   62.12  271 |   61.34  286  WCC
 278  Western Carolina        =  61.13    6   2   55.86( 361)    0   0  |    0   0  |   61.22  277 |   61.31  278 |   60.41  289 |   60.29  295  SOCON
 279  Omaha                   =  61.06    4   6   70.58( 213)    0   1  |    0   1  |   61.20  278 |   61.34  275 |   59.96  293 |   60.84  288  SUMMIT
 280  Alabama A&M             =  60.97    2   5   79.26(  47)    0   1  |    0   3  |   60.78  283 |   60.86  284 |   61.97  272 |   65.27  238  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 281  Mercer                  =  60.90    6   2   59.02( 357)    0   0  |    0   1  |   60.72  284 |   61.07  280 |   61.39  275 |   68.37  202  SOCON
 282  Canisius                =  60.85    4   6   67.87( 270)    0   0  |    0   1  |   61.04  279 |   60.79  286 |   60.11  292 |   60.46  291  METRO
 283  Marist                  =  60.84    2   8   67.90( 268)    0   0  |    0   0  |   60.92  281 |   60.82  285 |   60.56  285 |   58.50  307  METRO
 284  Morehead State          =  60.84    0  10   71.21( 198)    0   2  |    0   2  |   60.82  282 |   60.95  283 |   60.75  284 |   55.22  330  OVC
 285  South Alabama           =  60.65    3   7   69.23( 250)    0   1  |    0   1  |   60.24  288 |   61.08  279 |   61.57  274 |   64.36  248  SUN BELT
 286  Dartmouth               =  60.59    4   4   60.91( 352)    0   0  |    0   0  |   60.71  285 |   60.71  287 |   59.86  294 |   60.36  293  IVY
 287  Fordham                 =  60.56    5   5   59.85( 355)    0   1  |    0   1  |   60.42  286 |   60.67  288 |   60.96  280 |   62.39  274  A10
 288  Little Rock             =  60.50    2   8   73.90( 135)    0   1  |    0   1  |   60.30  287 |   60.96  282 |   60.51  288 |   63.63  255  UAC
 289  Jacksonville State      =  60.22    1   5   67.14( 285)    0   0  |    0   0  |   59.88  293 |   60.67  289 |   60.80  281 |   62.53  271  CUSA
 290  Northwestern State      =  60.20    3   6   80.73(  33)    0   3  |    0   3  |   59.95  292 |   60.59  290 |   60.55  286 |   67.08  216  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 291  SIU Edwardsville        =  60.10    3   6   69.93( 225)    0   1  |    0   1  |   60.15  291 |   60.17  291 |   59.81  295 |   63.16  263  OVC
 292  Mercyhurst              =  60.09    3   7   64.89( 317)    0   1  |    0   1  |   60.18  289 |   59.76  295 |   60.30  290 |   56.79  316  NEC
 293  Eastern Illinois        =  60.05    2  10   77.59(  71)    0   1  |    0   2  |   60.18  290 |   59.95  292 |   59.71  297 |   58.16  308  OVC
 294  UC Riverside            =  59.98    0   7   74.09( 133)    0   0  |    0   0  |   59.77  295 |   59.80  294 |   61.22  279 |   59.16  303  BIG WEST
 295  Campbell                =  59.86    2   8   69.85( 229)    0   0  |    0   1  |   59.69  296 |   59.74  296 |   60.79  282 |   62.09  279  CAA
 296  Jackson State           =  59.74    1   6   74.72( 120)    0   0  |    0   1  |   59.82  294 |   59.74  297 |   59.41  305 |   58.82  306  SWAC
 297  UNC Greensboro          =  59.72    3   5   64.03( 326)    0   0  |    0   2  |   59.63  298 |   59.68  298 |   60.21  291 |   59.81  298  SOCON
 298  Winthrop                =  59.72    2   7   72.15( 172)    0   0  |    0   2  |   59.67  297 |   59.87  293 |   59.68  298 |   56.01  323  BIG SOUTH
 299  Cal State Bakersfield   =  59.48    1   8   77.42(  73)    0   2  |    0   3  |   59.54  299 |   59.36  301 |   59.44  304 |   56.91  315  BIG WEST
 300  Bethune-Cookman         =  59.28    4   4   60.09( 354)    0   0  |    0   1  |   59.31  300 |   59.57  299 |   58.62  309 |   56.97  314  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 301  Northern Illinois       =  59.26    3   6   64.85( 318)    0   0  |    0   0  |   59.26  302 |   59.40  300 |   59.01  307 |   60.25  297  HORIZON
 302  Cornell                 =  59.26    5   6   61.92( 345)    0   1  |    0   2  |   59.17  303 |   59.22  303 |   59.72  296 |   61.52  285  IVY
 303  Wright State            =  59.20    1   7   69.15( 252)    0   1  |    0   1  |   59.15  304 |   59.17  304 |   59.47  303 |   57.83  312  HORIZON
 304  South Carolina Upstate  =  59.17    5   3   62.14( 341)    0   0  |    0   1  |   59.27  301 |   59.22  302 |   58.63  308 |   62.95  265  BIG SOUTH
 305  Portland State          =  59.03    0  10   75.33( 105)    0   0  |    0   0  |   59.13  305 |   59.13  305 |   58.44  311 |   53.90  334  BIG SKY
 306  Saint Mary's            =  58.96    1   9   72.83( 155)    0   0  |    0   0  |   58.84  307 |   58.93  306 |   59.52  302 |   62.41  273  WCC
 307  Lipscomb                =  58.86    1   7   78.53(  56)    0   1  |    0   2  |   58.66  308 |   58.87  307 |   59.68  299 |   59.02  304  ATLANTIC SUN
 308  UT Martin               =  58.77    3   7   75.91(  90)    0   0  |    0   3  |   58.63  310 |   58.69  309 |   59.57  300 |   65.50  232  OVC
 309  Southeast Missouri Stat =  58.73    2  10   77.77(  67)    0   2  |    0   2  |   58.92  306 |   57.86  312 |   59.55  301 |   62.97  264  OVC
 310  Grambling               =  58.54    1   9   78.80(  51)    0   1  |    0   3  |   58.63  309 |   58.37  311 |   58.48  310 |   57.87  310  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 311  Buffalo                 =  58.22    4   7   67.64( 274)    0   0  |    0   1  |   58.18  311 |   58.81  308 |   57.28  316 |   61.52  284  MAC
 312  Kennesaw State          =  57.98    2   5   69.06( 253)    0   0  |    0   1  |   57.48  313 |   58.38  310 |   59.34  306 |   62.81  267  CUSA
 313  Rider                   =  57.93    3   5   62.27( 339)    0   0  |    0   0  |   58.11  312 |   57.38  315 |   58.14  313 |   56.44  319  METRO
 314  Utah Tech               =  57.45    1   6   72.07( 177)    0   0  |    0   0  |   57.41  314 |   57.33  316 |   57.84  315 |   60.28  296  BIG SKY
 315  Maryland Eastern Shore  =  57.45    1  10   82.37(  21)    0   0  |    0   4  |   57.11  317 |   57.68  313 |   58.42  312 |   62.44  272  MEAC
 316  Long Island University  =  57.24    2   8   68.97( 256)    0   0  |    0   0  |   57.21  315 |   57.41  314 |   57.03  318 |   55.80  326  NEC
 317  American University     =  57.21    1   8   69.50( 237)    0   0  |    0   1  |   57.18  316 |   57.32  317 |   57.15  317 |   53.65  338  PATRIOT
 318  Coppin State            =  56.99    2  10   75.31( 106)    0   2  |    0   3  |   57.07  318 |   56.97  318 |   56.68  320 |   59.29  301  MEAC
 319  Georgia State           =  56.90    0   9   72.81( 156)    0   2  |    0   2  |   56.75  319 |   56.75  320 |   57.85  314 |   55.67  328  SUN BELT
 320  Northern Kentucky       =  56.66    1   9   77.76(  68)    0   2  |    0   3  |   56.50  320 |   56.89  319 |   56.93  319 |   61.64  281  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 321  Valparaiso              =  56.36    1   9   70.79( 209)    0   1  |    0   2  |   56.38  321 |   56.55  321 |   55.90  325 |   51.67  345  MVC
 322  SE Louisiana            =  55.90    2   7   81.45(  25)    0   3  |    0   3  |   55.74  324 |   56.06  323 |   56.30  323 |   56.28  322  SOUTHLAND
 323  Alabama State           =  55.90    0   6   74.88( 118)    0   0  |    0   1  |   55.77  323 |   55.86  324 |   56.57  321 |   55.59  329  SWAC
 324  Arkansas-Pine Bluff     =  55.86    1   8   78.43(  57)    0   0  |    0   1  |   56.02  322 |   55.78  325 |   55.28  329 |   56.30  321  SWAC
 325  Texas A&M-Corpus Christ =  55.73    2   4   71.93( 180)    0   1  |    0   1  |   55.57  325 |   56.25  322 |   55.47  327 |   56.00  324  SOUTHLAND
 326  Boston University       =  55.49    2   8   62.05( 343)    0   0  |    0   0  |   55.40  326 |   55.42  327 |   56.02  324 |   54.83  333  PATRIOT
 327  New Haven               =  55.23    2   8   64.31( 325)    0   1  |    0   1  |   55.28  327 |   55.23  328 |   54.99  330 |   51.31  348  NEC
 328  Manhattan               =  54.99    2   7   62.25( 340)    0   0  |    0   0  |   54.84  329 |   55.62  326 |   54.47  332 |   56.30  320  METRO
 329  Merrimack               =  54.89    0   9   71.88( 182)    0   0  |    0   1  |   54.62  332 |   54.60  331 |   56.56  322 |   56.46  318  METRO
 330  Houston Christian       =  54.88    0   9   78.17(  61)    0   0  |    0   1  |   54.77  330 |   54.74  330 |   55.62  326 |   53.41  339  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 331  UMass Lowell            =  54.72    6   4   55.26( 362)    0   0  |    0   0  |   54.48  333 |   54.94  329 |   55.29  328 |   57.78  313  AM. EAST
 332  Lafayette               =  54.68    1   8   61.99( 344)    0   0  |    0   2  |   54.93  328 |   54.03  332 |   54.80  331 |   51.69  344  PATRIOT
 333  Tennessee State         =  54.39    3   7   71.21( 199)    0   2  |    0   3  |   54.64  331 |   53.86  333 |   54.29  334 |   58.94  305  OVC
 334  Cal Poly                =  53.58    1   5   76.78(  79)    0   2  |    0   2  |   53.70  334 |   53.55  335 |   53.16  338 |   55.87  325  BIG WEST
 335  Evansville              =  53.56    1  10   66.56( 293)    0   1  |    0   1  |   53.32  335 |   53.83  334 |   54.10  335 |   54.93  331  MVC
 336  Florida A&M             =  53.35    0   7   73.14( 151)    0   0  |    0   1  |   53.05  337 |   53.52  336 |   54.36  333 |   49.68  353  SWAC
 337  North Dakota            =  53.26    2   5   68.56( 258)    0   1  |    0   1  |   53.19  336 |   53.23  337 |   53.63  337 |   57.86  311  SUMMIT
 338  Colgate                 =  52.67    2   5   62.14( 342)    0   0  |    0   0  |   52.40  339 |   52.71  339 |   53.78  336 |   56.56  317  PATRIOT
 339  Queens University       =  52.60    2   6   64.35( 323)    0   1  |    0   2  |   52.52  338 |   53.07  338 |   52.05  343 |   54.92  332  ATLANTIC SUN
 340  Saint Peter's           =  52.30    1   8   74.13( 132)    0   0  |    0   1  |   52.26  340 |   52.50  340 |   52.08  341 |   51.81  342  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 341  Long Beach State        =  52.08    0   8   78.09(  62)    0   0  |    0   1  |   52.09  341 |   52.08  341 |   52.06  342 |   53.87  335  BIG WEST
 342  West Florida            =  51.67    1   7   66.92( 290)    0   0  |    0   0  |   51.64  342 |   51.61  342 |   51.87  345 |   51.97  341  ATLANTIC SUN
 343  Le Moyne                =  51.20    2   7   68.18( 263)    0   1  |    0   2  |   51.30  343 |   50.46  345 |   52.12  340 |   51.57  346  NEC
 344  Alcorn State            =  50.99    0   5   83.47(  15)    0   1  |    0   2  |   50.85  344 |   50.83  343 |   51.89  344 |   55.79  327  SWAC
 345  Mount St. Mary's        =  50.96    2   8   71.17( 201)    0   1  |    0   2  |   50.57  346 |   50.73  344 |   53.04  339 |   59.35  300  METRO
 346  Morgan State            =  50.64    0  11   84.28(  11)    0   3  |    0   4  |   50.69  345 |   50.31  346 |   51.03  346 |   49.41  354  MEAC
 347  Stonehill               =  50.19    1   8   69.81( 230)    0   1  |    0   1  |   50.34  347 |   49.57  348 |   50.71  347 |   53.85  336  NEC
 348  Gardner-Webb            =  50.08    0   9   65.76( 308)    0   0  |    0   2  |   49.98  348 |   50.13  347 |   50.42  348 |   48.08  357  BIG SOUTH
 349  Central Connecticut     =  49.28    3   8   65.32( 310)    0   0  |    0   0  |   49.49  349 |   48.77  350 |   49.35  349 |   51.78  343  NEC
 350  Delaware State          =  47.92    1   8   71.23( 197)    0   0  |    0   0  |   47.41  352 |   49.06  349 |   47.94  351 |   52.38  340  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 351  South Carolina State    =  47.70    4   7   58.12( 360)    0   0  |    0   0  |   47.78  350 |   47.27  353 |   48.17  350 |   51.02  350  MEAC
 352  Presbyterian            =  47.40    0   8   69.33( 245)    0   0  |    0   0  |   47.50  351 |   47.47  352 |   46.82  353 |   40.70  362  BIG SOUTH
 353  UNC Asheville           =  47.18    1   8   63.74( 331)    0   0  |    0   1  |   47.16  353 |   47.49  351 |   46.71  354 |   50.48  352  BIG SOUTH
 354  North Carolina Central  =  46.39    0  11   77.45(  72)    0   1  |    0   3  |   46.19  354 |   46.73  354 |   46.57  355 |   51.17  349  MEAC
 355  Texas Southern          =  46.12    0  11   86.17(   7)    0   3  |    0   3  |   45.82  355 |   46.41  355 |   46.88  352 |   51.54  347  SWAC
 356  Charleston Southern     =  44.21    1  11   68.40( 260)    0   0  |    0   0  |   43.96  356 |   44.73  356 |   44.33  356 |   50.63  351  BIG SOUTH
 357  Bellarmine              =  43.00    0   8   78.75(  52)    0   2  |    0   2  |   43.10  357 |   42.63  357 |   43.22  357 |   39.83  363  ATLANTIC SUN
 358  Niagara                 =  41.33    1   9   64.65( 320)    0   1  |    0   1  |   41.03  358 |   41.56  359 |   42.14  359 |   44.91  358  METRO
 359  LSU New Orleans         =  41.16    0  10   72.14( 173)    0   0  |    0   1  |   40.52  361 |   42.04  358 |   42.28  358 |   44.87  359  SOUTHLAND
 360  Chicago State           =  41.08    1   9   69.71( 232)    0   1  |    0   1  |   40.88  359 |   41.47  360 |   41.20  362 |   49.13  355  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 11
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.59]       [  3.61]       [  3.68]       [  3.14]
 361  Prairie View A&M        =  40.95    0   4   76.69(  80)    0   1  |    0   1  |   40.80  360 |   40.74  362 |   41.98  360 |   43.33  360  SWAC
 362  Wagner                  =  40.04    0   8   70.18( 221)    0   0  |    0   2  |   39.31  362 |   40.74  361 |   41.89  361 |   48.21  356  NEC
 363  Mississippi Valley Stat =  37.93    0  11   64.01( 327)    0   0  |    0   0  |   37.22  363 |   39.23  363 |   38.58  363 |   41.97  361  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.77     16   LSU
   2  BIG TEN                     96.36     18   Michigan
   3  ACC                         89.85     18   Notre Dame
   4  BIG 12                      88.41     16   TCU
   5  BIG EAST                    84.84     11   UConn
   6  PAC-12                      75.42      9   Gonzaga
   7  IVY                         74.50      8   Columbia
   8  A10                         74.45     14   Rhode Island
   9  AMERICAN                    74.20     13   Rice
  10  WCC                         71.70     10   Santa Clara
  11  SUN BELT                    70.89     14   James Madison
  12  BIG SKY                     70.68     11   Montana State
  13  SUMMIT                      69.88      8   South Dakota State
  14  MOUNTAIN WEST               69.83     10   UNLV
  15  MVC                         69.77     11   Murray State
  16  MAC                         69.64     12   Miami (OH)
  17  CUSA                        69.08     10   Missouri State
  18  UAC                         68.36      9   Abilene Christian
  19  CAA                         68.32     13   Monmouth
  20  BIG WEST                    67.04     12   California Baptist
  21  AM. EAST                    66.80      9   Binghamton
  22  HORIZON                     65.91     12   Green Bay
  23  SOCON                       65.06      9   Furman
  24  PATRIOT                     63.80     10   Army
  25  OVC                         62.16      9   Southern Indiana
  26  ATLANTIC SUN                60.68      8   Florida Gulf Coast
  27  SOUTHLAND                   60.13     12   East Texas A&M
  28  METRO                       59.98     13   Fairfield
  29  BIG SOUTH                   58.23      9   High Point
  30  MEAC                        55.09      8   Howard
  31  SWAC                        53.69     12   Southern
  32  NEC                         52.56      9   Fairleigh Dickinson
```
