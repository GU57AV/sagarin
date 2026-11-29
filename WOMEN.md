# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-11-28. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 November 28 Saturday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.86 = 8.9 points. The chance of winning is about
NORMDIST(margin / 11.8): favoured by 8.9, the home team wins 77% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
   1  LSU                     = 121.83    9   0   65.04( 310)    0   0  |    2   0  |  122.32    1 |  121.19    1 |  120.94    1 |  114.98    4  SEC
   2  South Carolina          = 120.32    8   0   94.03(   5)    4   0  |    5   0  |  120.55    2 |  119.95    2 |  120.02    2 |  118.91    1  SEC
   3  UConn                   = 115.72    5   3  103.53(   1)    3   3  |    3   3  |  115.60    3 |  116.02    3 |  115.69    3 |  111.81    5  BIG EAST
   4  Michigan                = 114.66    7   0   75.38( 125)    1   0  |    3   0  |  114.72    4 |  114.79    4 |  114.12    4 |  110.13    6  BIG TEN
   5  Texas                   = 113.63    7   0   74.22( 147)    1   0  |    1   0  |  113.44    5 |  114.16    5 |  113.46    5 |  115.45    3  SEC
   6  UCLA                    = 109.54    7   0   78.48(  70)    1   0  |    3   0  |  109.48    6 |  109.44    6 |  110.01    6 |  116.60    2  BIG TEN
   7  USC                     = 108.28    6   1   77.73(  78)    1   1  |    1   1  |  108.83    7 |  107.84    8 |  106.78   10 |   98.24   20  BIG TEN
   8  Oklahoma                = 107.88    8   0   65.25( 304)    1   0  |    2   0  |  107.90    8 |  107.97    7 |  107.63    7 |  105.37    7  SEC
   9  Duke                    = 107.64    6   1   77.07(  89)    0   1  |    1   1  |  107.73    9 |  107.50    9 |  107.51    8 |  103.23    9  ACC
  10  Kentucky                = 107.38    8   0   68.12( 263)    0   0  |    1   0  |  107.34   10 |  107.47   10 |  107.35    9 |  102.88   10  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
  11  Maryland                = 105.28    6   1   75.02( 130)    0   1  |    1   1  |  105.40   12 |  105.32   11 |  104.69   11 |  100.76   15  BIG TEN
  12  Notre Dame              = 105.25    7   0   73.95( 155)    0   0  |    2   0  |  105.60   11 |  104.92   13 |  104.39   13 |  101.51   14  ACC
  13  TCU                     = 104.86   10   0   64.78( 315)    0   0  |    1   0  |  104.89   14 |  104.94   12 |  104.56   12 |  101.78   13  BIG 12
  14  Illinois                = 104.51    5   0   66.61( 287)    0   0  |    0   0  |  104.92   13 |  103.88   14 |  103.90   14 |   95.36   28  BIG TEN
  15  Vanderbilt              = 103.59    7   1   66.86( 284)    0   1  |    0   1  |  103.68   16 |  103.75   15 |  102.92   16 |  100.09   16  SEC
  16  Nebraska                = 103.43    7   0   65.29( 303)    0   0  |    0   0  |  103.72   15 |  103.02   16 |  102.96   15 |   97.47   22  BIG TEN
  17  Louisville              = 103.09    9   0   64.77( 316)    1   0  |    1   0  |  103.34   17 |  102.65   18 |  102.85   17 |  105.02    8  ACC
  18  Iowa                    = 102.71    7   1   77.47(  81)    1   1  |    1   1  |  102.74   18 |  102.72   17 |  102.59   18 |  101.86   11  BIG TEN
  19  Ohio State              = 101.66    6   2   75.40( 124)    0   2  |    1   2  |  101.74   19 |  101.74   19 |  101.19   19 |   99.36   18  BIG TEN
  20  Tennessee               = 100.83    7   1   70.03( 224)    0   1  |    0   1  |  100.95   20 |  100.91   20 |  100.13   20 |   96.56   24  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
  21  Minnesota               =  99.85    8   0   77.09(  87)    0   0  |    1   0  |   99.83   21 |   99.79   21 |  100.08   21 |  101.79   12  BIG TEN
  22  North Carolina          =  99.34    6   2   86.15(  14)    0   2  |    1   2  |   99.19   23 |   99.65   22 |   99.41   23 |   99.90   17  ACC
  23  Washington              =  99.28    7   0   69.82( 231)    0   0  |    1   0  |   99.50   22 |   98.40   25 |   99.93   22 |   97.80   21  BIG TEN
  24  Baylor                  =  98.80    8   1   64.66( 319)    0   1  |    0   1  |   99.07   24 |   98.43   23 |   98.37   24 |   92.20   32  BIG 12
  25  Michigan State          =  98.45    6   1   66.69( 286)    0   0  |    1   1  |   98.50   25 |   98.42   24 |   98.27   25 |   97.27   23  BIG TEN
  26  Oklahoma State          =  97.68    8   2   71.44( 192)    0   1  |    1   1  |   97.63   26 |   97.81   26 |   97.68   26 |   90.11   41  BIG 12
  27  NC State                =  96.28    7   2   78.07(  77)    0   2  |    0   2  |   96.31   27 |   96.06   27 |   96.51   27 |   95.66   26  ACC
  28  Mississippi State       =  95.44    7   1   70.92( 204)    0   1  |    1   1  |   95.52   28 |   95.57   29 |   94.84   31 |   92.12   34  SEC
  29  Alabama                 =  95.41    8   2   60.87( 348)    0   1  |    0   1  |   95.27   29 |   95.69   28 |   95.48   29 |   89.62   43  SEC
  30  West Virginia           =  95.29    6   1   81.44(  39)    0   1  |    2   1  |   95.25   30 |   95.19   30 |   95.62   28 |   99.13   19  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
  31  Ole Miss                =  95.00    5   1   64.90( 313)    0   1  |    0   1  |   94.94   31 |   95.02   31 |   95.21   30 |   96.10   25  SEC
  32  Virginia Tech           =  94.53    7   0   69.67( 235)    1   0  |    1   0  |   94.57   32 |   94.55   32 |   94.29   32 |   94.88   29  ACC
  33  Virginia                =  93.64    7   1   73.58( 162)    0   1  |    0   1  |   93.76   33 |   93.77   33 |   92.92   33 |   92.77   31  ACC
  34  Indiana                 =  93.30    8   1   71.16( 198)    0   0  |    0   1  |   93.47   34 |   93.38   34 |   92.45   34 |   88.06   46  BIG TEN
  35  Butler                  =  91.62    9   0   65.10( 309)    0   0  |    0   0  |   91.76   35 |   91.45   35 |   91.34   36 |   84.33   64  BIG EAST
  36  Clemson                 =  91.41    8   1   64.47( 324)    0   1  |    0   1  |   91.46   37 |   91.35   37 |   91.29   37 |   90.60   38  ACC
  37  California              =  91.41    9   0   69.68( 234)    0   0  |    0   0  |   91.55   36 |   91.39   36 |   90.79   38 |   91.93   35  ACC
  38  Oregon                  =  91.23    8   2   77.26(  84)    0   0  |    1   1  |   91.22   38 |   91.16   38 |   91.39   35 |   92.18   33  BIG TEN
  39  St. John's              =  90.51    5   3   76.91(  94)    0   1  |    1   2  |   90.64   39 |   90.70   39 |   89.65   41 |   80.72   84  BIG EAST
  40  Colorado                =  90.44    8   0   74.28( 146)    0   0  |    2   0  |   90.41   40 |   90.43   40 |   90.56   39 |   95.40   27  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
  41  Arizona State           =  89.98    8   0   64.75( 317)    0   0  |    0   0  |   90.07   41 |   90.05   41 |   89.46   43 |   90.59   39  BIG 12
  42  Columbia                =  89.91    5   3   88.65(  11)    0   3  |    1   3  |   89.92   42 |   90.00   42 |   89.70   40 |   91.34   36  IVY
  43  Georgia                 =  89.74    7   3   70.47( 211)    0   0  |    0   2  |   89.72   43 |   89.85   43 |   89.65   42 |   87.85   47  SEC
  44  BYU                     =  88.90    9   1   68.95( 248)    0   0  |    0   0  |   88.88   45 |   88.93   44 |   88.91   44 |   87.08   49  BIG 12
  45  Miami                   =  88.77    7   1   64.11( 329)    0   1  |    0   1  |   88.78   46 |   88.83   45 |   88.60   47 |   89.08   45  ACC
  46  Villanova               =  88.76    4   4   84.74(  23)    0   2  |    0   3  |   88.75   47 |   88.75   46 |   88.82   45 |   87.14   48  BIG EAST
  47  Harvard                 =  88.64    7   3   80.33(  52)    0   2  |    0   2  |   88.90   44 |   88.10   48 |   88.53   48 |   86.53   51  IVY
  48  Florida                 =  88.55    5   3   76.48( 102)    0   0  |    0   1  |   88.51   48 |   88.50   47 |   88.79   46 |   84.90   60  SEC
  49  Rhode Island            =  87.82    4   3   80.66(  47)    0   0  |    0   3  |   87.80   49 |   87.95   49 |   87.62   53 |   84.08   65  A10
  50  Princeton               =  87.72    7   2   82.13(  31)    0   1  |    1   1  |   87.73   50 |   87.72   50 |   87.67   50 |   90.67   37  IVY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
  51  Iowa State              =  87.67    8   0   64.93( 312)    0   0  |    0   0  |   87.57   52 |   87.53   53 |   88.36   49 |   93.49   30  BIG 12
  52  Utah                    =  87.59    6   2   71.77( 187)    0   1  |    0   2  |   87.58   51 |   87.59   51 |   87.63   52 |   85.00   59  BIG 12
  53  South Dakota State      =  87.48    4   4   85.73(  19)    0   2  |    0   3  |   87.41   53 |   87.54   52 |   87.65   51 |   85.31   55  SUMMIT
  54  Texas Tech              =  87.25    7   2   74.06( 151)    0   1  |    0   1  |   87.35   54 |   87.12   55 |   87.05   55 |   90.58   40  BIG 12
  55  Wisconsin               =  87.13    6   3   70.32( 217)    0   0  |    0   0  |   87.27   55 |   87.21   54 |   86.39   58 |   80.48   87  BIG TEN
  56  Syracuse                =  86.81    7   1   67.73( 275)    0   0  |    0   1  |   86.75   56 |   86.75   56 |   87.17   54 |   90.00   42  ACC
  57  Kansas                  =  86.48    5   3   78.47(  71)    0   2  |    0   2  |   86.57   58 |   86.22   57 |   86.57   56 |   85.93   53  BIG 12
  58  Richmond                =  85.86    7   2   72.29( 179)    0   0  |    1   1  |   85.75   60 |   85.76   58 |   86.50   57 |   86.34   52  A10
  59  Fairfield               =  85.77    5   3   82.34(  30)    0   0  |    1   2  |   85.76   59 |   85.75   59 |   85.82   59 |   85.07   58  METRO
  60  Pittsburgh              =  85.62    6   1   55.91( 361)    0   0  |    0   1  |   86.71   57 |   83.78   69 |   84.36   61 |   69.46  196  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
  61  James Madison           =  85.09    4   5   76.82(  96)    0   0  |    0   2  |   85.09   61 |   84.95   60 |   85.34   60 |   81.21   81  SUN BELT
  62  Rutgers                 =  84.74    9   1   66.71( 285)    0   0  |    1   0  |   84.79   62 |   84.85   61 |   84.28   62 |   83.17   69  BIG TEN
  63  Green Bay               =  84.53    4   3   81.60(  35)    0   2  |    0   2  |   84.60   63 |   84.67   62 |   83.97   64 |   81.39   80  HORIZON
  64  Rice                    =  84.12    8   0   67.23( 280)    0   0  |    0   0  |   84.13   65 |   84.20   63 |   83.91   65 |   89.56   44  AMERICAN
  65  Kansas State            =  84.05    6   3   75.68( 117)    0   1  |    0   3  |   84.05   66 |   83.98   65 |   84.23   63 |   85.33   54  BIG 12
  66  Miami (OH)              =  84.01    6   1   71.99( 184)    0   0  |    0   0  |   84.13   64 |   83.90   67 |   83.69   67 |   83.89   67  MAC
  67  Louisiana Tech          =  84.00    5   2   70.14( 222)    0   0  |    0   2  |   83.97   67 |   84.19   64 |   83.77   66 |   82.82   71  SUN BELT
  68  Florida State           =  83.83    7   1   65.67( 300)    0   0  |    1   0  |   83.90   68 |   83.80   68 |   83.58   68 |   82.70   72  ACC
  69  Auburn                  =  83.83    7   2   73.94( 156)    0   0  |    0   0  |   83.88   69 |   83.91   66 |   83.43   69 |   84.90   61  SEC
  70  Montana State           =  83.46    1   3   91.63(   7)    0   2  |    0   2  |   83.51   70 |   83.52   70 |   83.16   71 |   79.80   94  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
  71  South Florida           =  83.35    6   3   76.67(  98)    0   0  |    1   1  |   83.37   71 |   83.30   71 |   83.35   70 |   82.85   70  AMERICAN
  72  Pennsylvania            =  82.82    6   1   74.10( 150)    0   1  |    0   1  |   82.83   72 |   82.93   73 |   82.58   74 |   84.47   63  IVY
  73  Murray State            =  82.64    4   4   76.17( 107)    0   0  |    0   2  |   82.70   73 |   82.47   75 |   82.73   72 |   78.39  103  MVC
  74  Idaho                   =  82.53    4   1   74.61( 141)    0   0  |    0   0  |   82.29   78 |   83.08   72 |   82.54   75 |   81.48   79  BIG SKY
  75  Missouri                =  82.50    7   2   66.34( 290)    0   0  |    0   0  |   82.60   74 |   82.45   76 |   82.15   78 |   80.16   89  SEC
  76  Illinois State          =  82.45    7   0   69.87( 228)    0   0  |    1   0  |   82.47   75 |   82.50   74 |   82.24   76 |   84.59   62  MVC
  77  Davidson                =  82.33    3   5   77.63(  80)    0   1  |    0   4  |   82.32   77 |   82.40   77 |   82.23   77 |   75.49  123  A10
  78  Seton Hall              =  82.30    4   5   82.07(  33)    0   2  |    0   3  |   82.27   79 |   82.23   78 |   82.58   73 |   80.16   90  BIG EAST
  79  Georgia Tech            =  81.99    5   4   78.34(  73)    0   1  |    1   4  |   81.96   80 |   82.00   79 |   82.11   79 |   82.58   74  ACC
  80  Portland                =  81.90    4   2   73.01( 167)    0   0  |    0   1  |   81.92   81 |   81.93   80 |   81.74   81 |   78.08  106  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
  81  Arkansas                =  81.88    7   0   62.91( 337)    0   0  |    0   0  |   82.35   76 |   80.84   89 |   81.81   80 |   84.02   66  SEC
  82  Santa Clara             =  81.74    6   2   75.46( 123)    0   0  |    0   1  |   81.76   82 |   81.76   82 |   81.62   82 |   85.27   56  WCC
  83  Tulane                  =  81.54    6   1   60.82( 349)    0   0  |    0   1  |   81.53   83 |   81.85   81 |   80.98   83 |   77.80  109  AMERICAN
  84  Abilene Christian       =  81.37    6   1   68.97( 244)    0   1  |    0   1  |   81.46   84 |   81.45   84 |   80.82   87 |   80.49   86  UAC
  85  UNLV                    =  81.29    3   4   81.48(  38)    0   1  |    0   3  |   81.37   85 |   81.29   85 |   80.90   85 |   79.20   97  MOUNTAIN WEST
  86  Loyola Marymount        =  81.07    6   1   68.22( 261)    0   0  |    0   0  |   81.14   86 |   81.23   86 |   80.46   90 |   80.52   85  WCC
  87  Creighton               =  81.05    4   3   80.36(  51)    0   1  |    0   1  |   80.97   89 |   81.75   83 |   80.10   92 |   80.80   83  BIG EAST
  88  George Mason            =  81.05    6   4   76.43( 103)    0   1  |    0   2  |   81.06   88 |   81.06   87 |   80.95   84 |   81.55   77  A10
  89  Saint Joseph's          =  81.00    3   2   80.07(  57)    0   1  |    0   1  |   81.06   87 |   80.95   88 |   80.83   86 |   81.52   78  A10
  90  Houston                 =  80.49    8   0   59.00( 357)    0   0  |    0   0  |   80.58   90 |   80.13   92 |   80.75   89 |   79.12   98  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
  91  Marquette               =  80.45    5   3   75.94( 110)    0   2  |    0   2  |   80.45   91 |   80.53   90 |   80.28   91 |   82.66   73  BIG EAST
  92  North Dakota State      =  80.38    2   5   78.61(  68)    0   0  |    0   1  |   80.30   92 |   80.34   91 |   80.77   88 |   76.62  114  SUMMIT
  93  Temple                  =  80.20    5   1   75.18( 128)    0   0  |    0   0  |   80.29   93 |   80.13   93 |   79.96   93 |   81.62   76  AMERICAN
  94  Army                    =  79.89    4   2   76.95(  92)    0   1  |    0   1  |   79.99   94 |   79.99   94 |   79.23   98 |   78.50  102  PATRIOT
  95  Marshall                =  79.79    4   2   77.30(  83)    0   2  |    0   2  |   79.84   96 |   79.78   96 |   79.62   94 |   82.54   75  SUN BELT
  96  California Baptist      =  79.67    5   2   72.10( 183)    0   0  |    0   0  |   79.80   97 |   79.83   95 |   78.83  101 |   77.46  112  BIG WEST
  97  Missouri State          =  79.62    6   2   71.06( 202)    0   1  |    0   1  |   79.87   95 |   79.58   97 |   78.65  102 |   79.89   92  CUSA
  98  Oregon State            =  79.55    3   4   76.90(  95)    0   1  |    0   1  |   79.56   99 |   79.55   98 |   79.51   97 |   77.26  113  PAC-12
  99  Georgetown              =  79.48    4   5   74.36( 144)    0   0  |    0   2  |   79.73   98 |   78.86  102 |   79.53   96 |   74.57  136  BIG EAST
 100  Gonzaga                 =  79.13    4   4   75.57( 120)    0   0  |    0   1  |   79.02  101 |   79.16  100 |   79.58   95 |   79.46   96  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 101  UC Irvine               =  78.80    4   2   68.70( 254)    0   1  |    0   1  |   78.89  103 |   78.38  107 |   79.18   99 |   77.93  108  BIG WEST
 102  Monmouth                =  78.78    4   2   71.08( 201)    0   1  |    0   1  |   79.02  100 |   78.79  103 |   77.72  109 |   73.44  145  CAA
 103  Grand Canyon            =  78.67    5   2   75.19( 127)    0   0  |    1   0  |   78.81  104 |   78.65  104 |   78.09  107 |   80.43   88  MOUNTAIN WEST
 104  Colorado State          =  78.64    5   3   64.56( 322)    0   0  |    0   1  |   78.47  106 |   78.89  101 |   78.91  100 |   76.18  119  PAC-12
 105  Stanford                =  78.62    5   4   80.26(  56)    0   1  |    0   2  |   78.33  108 |   79.30   99 |   78.60  103 |   85.08   57  ACC
 106  Massachusetts           =  78.45    3   4   78.12(  76)    0   0  |    0   2  |   78.53  105 |   78.43  106 |   78.14  106 |   75.29  124  MAC
 107  High Point              =  78.40    4   3   70.92( 203)    0   0  |    0   0  |   79.00  102 |   77.10  111 |   78.25  105 |   74.63  135  BIG SOUTH
 108  Arizona                 =  78.37    5   2   78.55(  69)    0   2  |    0   2  |   78.43  107 |   78.54  105 |   77.78  108 |   83.82   68  BIG 12
 109  DePaul                  =  77.75    8   1   64.57( 321)    0   1  |    0   1  |   77.83  109 |   77.80  108 |   77.33  111 |   78.85  100  BIG EAST
 110  Purdue                  =  77.74    5   2   69.02( 242)    0   0  |    0   0  |   77.67  110 |   77.55  110 |   78.40  104 |   81.09   82  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 111  Xavier                  =  77.52    5   3   72.99( 169)    0   0  |    0   0  |   77.64  111 |   77.63  109 |   76.80  114 |   74.63  134  BIG EAST
 112  Florida Gulf Coast      =  77.33    3   4   81.49(  37)    0   2  |    0   3  |   77.55  112 |   77.10  112 |   76.81  113 |   73.61  144  ATLANTIC SUN
 113  Southern Indiana        =  77.16    1   5   84.98(  22)    0   1  |    0   2  |   77.31  113 |   76.51  113 |   77.69  110 |   71.55  173  OVC
 114  UC Santa Barbara        =  76.62    4   2   71.71( 188)    0   0  |    0   1  |   76.95  114 |   76.10  116 |   76.16  118 |   75.11  128  BIG WEST
 115  Fresno State            =  76.54    5   1   71.14( 199)    0   0  |    0   1  |   76.65  115 |   76.45  114 |   76.23  116 |   78.24  104  PAC-12
 116  Wake Forest             =  76.32    6   2   59.13( 356)    0   0  |    0   0  |   76.43  118 |   75.63  124 |   77.17  112 |   72.31  162  ACC
 117  San Francisco           =  76.29    5   1   69.04( 240)    0   0  |    0   1  |   76.59  116 |   75.66  123 |   76.19  117 |   78.11  105  WCC
 118  Texas State             =  76.25    8   0   60.37( 350)    0   0  |    0   0  |   76.52  117 |   75.92  120 |   75.74  122 |   74.56  137  PAC-12
 119  San Diego State         =  76.15    4   4   69.83( 229)    0   0  |    0   1  |   76.14  119 |   76.24  115 |   76.05  119 |   76.27  116  PAC-12
 120  Texas A&M               =  76.00    8   0   59.51( 354)    0   0  |    0   0  |   75.84  121 |   75.98  117 |   76.75  115 |   86.53   50  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 121  Coastal Carolina        =  75.99    2   3   82.09(  32)    0   0  |    0   2  |   76.09  120 |   75.96  118 |   75.59  123 |   74.99  130  SUN BELT
 122  UIC                     =  75.85    7   2   69.64( 236)    0   1  |    0   1  |   75.79  122 |   75.93  119 |   76.00  120 |   77.80  110  MVC
 123  Northwestern            =  75.69    4   5   73.24( 166)    0   0  |    0   1  |   75.67  123 |   75.67  122 |   75.79  121 |   73.33  147  BIG TEN
 124  George Washington       =  75.33    4   3   74.99( 133)    0   0  |    0   1  |   75.42  125 |   75.31  125 |   74.99  127 |   75.03  129  A10
 125  Washington State        =  75.17    2   5   85.97(  17)    0   1  |    0   3  |   75.53  124 |   74.74  129 |   74.42  133 |   71.92  168  PAC-12
 126  UC San Diego            =  75.14    3   2   71.28( 195)    0   1  |    0   1  |   74.91  127 |   75.71  121 |   75.04  126 |   75.20  127  BIG WEST
 127  Liberty                 =  74.85    2   3   76.19( 106)    0   0  |    0   1  |   75.25  126 |   74.20  134 |   74.37  135 |   72.53  157  CUSA
 128  Northern Colorado       =  74.79    3   2   77.07(  88)    0   1  |    0   2  |   74.91  128 |   74.32  133 |   75.14  124 |   76.23  118  BIG SKY
 129  Memphis                 =  74.78    6   0   68.56( 256)    0   0  |    1   0  |   74.87  129 |   74.80  127 |   74.37  134 |   80.07   91  AMERICAN
 130  UC Davis                =  74.73    3   4   75.01( 131)    0   0  |    0   0  |   74.63  132 |   74.95  126 |   74.77  129 |   72.52  158  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 131  Toledo                  =  74.67    4   3   74.90( 135)    0   2  |    0   2  |   74.74  131 |   74.77  128 |   74.18  138 |   75.21  126  MAC
 132  Cincinnati              =  74.46    4   4   72.86( 173)    0   1  |    0   1  |   74.46  134 |   74.43  132 |   74.53  131 |   75.62  121  BIG 12
 133  Sacramento State        =  74.45    4   1   63.48( 334)    0   0  |    0   0  |   74.75  130 |   73.85  142 |   74.24  136 |   71.30  175  BIG WEST
 134  Southern Miss           =  74.43    6   2   66.88( 283)    0   0  |    0   1  |   74.33  135 |   74.54  131 |   74.65  130 |   75.50  122  SUN BELT
 135  North Texas             =  74.33    4   1   62.32( 343)    0   0  |    0   0  |   74.22  136 |   74.18  135 |   75.11  125 |   78.71  101  AMERICAN
 136  Tulsa                   =  74.30    5   2   59.40( 355)    0   0  |    1   0  |   74.04  140 |   74.65  130 |   74.78  128 |   73.29  148  AMERICAN
 137  Eastern Washington      =  74.27    2   2   80.28(  55)    0   0  |    0   0  |   74.48  133 |   73.86  141 |   74.13  139 |   72.25  164  BIG SKY
 138  Ball State              =  74.13    1   5   83.93(  26)    0   2  |    0   2  |   74.19  137 |   73.82  143 |   74.48  132 |   74.95  131  MAC
 139  Dayton                  =  74.09    4   3   76.26( 105)    0   0  |    0   1  |   74.12  138 |   74.06  137 |   74.01  140 |   74.82  132  A10
 140  Youngstown State        =  73.99    1   3   72.24( 180)    0   0  |    0   1  |   74.09  139 |   74.08  136 |   73.38  150 |   67.83  212  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 141  Jacksonville            =  73.97    1   3   79.23(  66)    0   0  |    0   1  |   73.99  141 |   73.96  138 |   73.86  142 |   71.78  169  ATLANTIC SUN
 142  UCF                     =  73.91    9   2   64.42( 325)    0   0  |    0   1  |   73.85  142 |   73.91  139 |   74.18  137 |   78.97   99  BIG 12
 143  South Dakota            =  73.71    4   3   67.38( 277)    0   0  |    0   0  |   73.69  145 |   73.89  140 |   73.48  147 |   72.96  153  SUMMIT
 144  Belmont                 =  73.67    1   7   86.08(  15)    0   2  |    0   4  |   73.76  143 |   73.71  144 |   73.18  152 |   72.42  160  MVC
 145  St. Thomas              =  73.64    4   2   71.27( 196)    0   0  |    0   0  |   73.72  144 |   73.42  150 |   73.71  146 |   73.64  143  SUMMIT
 146  UTSA                    =  73.63    4   3   72.11( 182)    0   0  |    0   0  |   73.60  147 |   73.56  145 |   73.91  141 |   75.26  125  AMERICAN
 147  Pepperdine              =  73.52    2   4   74.72( 138)    0   0  |    0   1  |   73.58  148 |   73.46  149 |   73.41  149 |   70.81  177  WCC
 148  Lehigh                  =  73.50    3   4   74.29( 145)    0   1  |    0   1  |   73.67  146 |   73.52  146 |   72.74  158 |   69.59  195  PATRIOT
 149  Middle Tennessee        =  73.49    4   3   79.42(  62)    0   1  |    0   1  |   73.42  149 |   73.48  148 |   73.78  145 |   78.01  107  CUSA
 150  SMU                     =  73.34    7   2   63.42( 335)    0   0  |    0   0  |   73.34  151 |   73.52  147 |   72.95  156 |   73.67  142  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 151  New Mexico              =  73.28    2   4   75.61( 118)    0   0  |    0   2  |   73.15  152 |   73.25  152 |   73.84  143 |   71.99  167  MOUNTAIN WEST
 152  App State               =  73.27    5   2   70.37( 216)    0   0  |    0   0  |   73.36  150 |   73.34  151 |   72.77  157 |   74.71  133  SUN BELT
 153  Ohio                    =  73.13    3   1   73.52( 163)    0   0  |    0   1  |   73.12  153 |   73.15  153 |   73.16  153 |   75.73  120  MAC
 154  Binghamton              =  73.13    6   3   73.88( 158)    0   0  |    0   0  |   73.09  155 |   73.04  156 |   73.45  148 |   76.38  115  AM. EAST
 155  Idaho State             =  73.05    4   4   72.94( 171)    0   0  |    0   1  |   73.05  156 |   73.08  155 |   72.98  155 |   73.11  151  BIG SKY
 156  Towson                  =  73.02    3   4   81.03(  44)    0   2  |    0   3  |   73.11  154 |   73.08  154 |   72.56  159 |   69.97  190  CAA
 157  Eastern Kentucky        =  72.81    4   2   65.37( 302)    0   0  |    0   0  |   72.71  159 |   72.80  157 |   73.22  151 |   73.83  140  UAC
 158  La Salle                =  72.77    3   3   80.31(  53)    0   0  |    1   1  |   72.78  158 |   72.55  160 |   73.14  154 |   76.26  117  A10
 159  UMBC                    =  72.76    4   4   68.91( 250)    0   0  |    0   0  |   72.89  157 |   72.67  158 |   72.34  162 |   68.49  207  AM. EAST
 160  Arkansas State          =  72.55    2   4   70.63( 210)    0   0  |    0   0  |   72.32  160 |   72.39  162 |   73.84  144 |   72.55  156  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 161  Troy                    =  72.35    1   5   79.75(  60)    0   1  |    0   2  |   72.23  161 |   72.62  159 |   72.33  163 |   73.33  146  SUN BELT
 162  Austin Peay             =  72.07    2   2   65.14( 306)    0   0  |    0   0  |   72.04  163 |   72.14  163 |   72.06  168 |   69.31  200  UAC
 163  Southern Utah           =  72.04    2   3   72.39( 177)    0   0  |    0   0  |   71.98  165 |   72.45  161 |   71.52  171 |   67.77  213  BIG SKY
 164  East Tennessee State    =  71.93    6   1   62.58( 339)    0   0  |    0   1  |   72.00  164 |   72.04  164 |   71.46  172 |   73.24  150  SOCON
 165  VCU                     =  71.93    4   3   61.33( 346)    0   1  |    0   2  |   72.11  162 |   71.68  170 |   71.60  170 |   67.33  218  A10
 166  Providence              =  71.89    3   6   70.31( 218)    0   1  |    0   1  |   71.80  166 |   71.85  166 |   72.35  161 |   67.68  215  BIG EAST
 167  Charleston              =  71.83    4   2   71.11( 200)    0   1  |    0   2  |   71.69  169 |   71.83  167 |   72.42  160 |   79.88   93  CAA
 168  Vermont                 =  71.80    5   3   70.73( 206)    0   0  |    0   1  |   71.74  167 |   71.70  169 |   72.25  164 |   77.57  111  AM. EAST
 169  Boise State             =  71.79    4   3   65.92( 296)    0   0  |    0   0  |   71.72  168 |   71.75  168 |   72.18  166 |   72.02  166  PAC-12
 170  Hawai'i                 =  71.74    2   6   80.49(  49)    0   0  |    0   3  |   71.68  170 |   71.63  172 |   72.19  165 |   72.48  159  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 171  Elon                    =  71.58    3   2   69.95( 225)    0   0  |    0   0  |   71.66  171 |   71.48  173 |   71.44  173 |   69.76  193  CAA
 172  Western Illinois        =  71.31    4   1   64.33( 326)    0   1  |    0   1  |   70.86  175 |   71.90  165 |   72.14  167 |   79.61   95  OVC
 173  Drexel                  =  71.21    4   4   71.83( 186)    0   0  |    0   1  |   71.21  172 |   71.31  174 |   71.06  174 |   70.60  181  CAA
 174  Sam Houston             =  71.19    2   2   74.75( 137)    0   0  |    0   0  |   71.13  174 |   70.96  176 |   71.89  169 |   72.28  163  CUSA
 175  San Diego               =  71.11    5   3   70.82( 205)    0   0  |    0   1  |   71.21  173 |   71.26  175 |   70.45  181 |   70.62  180  WCC
 176  Central Arkansas        =  70.75    1   3   68.03( 265)    0   1  |    0   1  |   70.72  177 |   70.79  177 |   70.84  177 |   67.48  216  UAC
 177  Chattanooga             =  70.70    4   3   68.16( 262)    0   0  |    0   1  |   70.64  181 |   70.75  179 |   70.87  176 |   69.83  192  SOCON
 178  Holy Cross              =  70.70    3   4   75.81( 113)    0   0  |    0   2  |   70.68  178 |   70.76  178 |   70.67  179 |   72.56  155  PATRIOT
 179  Howard                  =  70.69    2   7   75.97( 109)    0   0  |    0   0  |   70.76  176 |   70.72  180 |   70.35  182 |   67.23  220  MEAC
 180  Boston College          =  70.67    5   4   68.34( 259)    0   0  |    0   2  |   70.60  182 |   70.64  181 |   71.03  175 |   70.25  185  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 181  Bryant                  =  70.62    5   1   65.12( 307)    0   0  |    0   0  |   70.34  183 |   71.64  171 |   69.93  186 |   72.81  154  AM. EAST
 182  Radford                 =  70.58    2   3   81.13(  42)    0   1  |    0   2  |   70.67  179 |   70.54  182 |   70.28  183 |   70.02  189  BIG SOUTH
 183  Fairleigh Dickinson     =  70.32    3   4   95.41(   4)    0   4  |    0   4  |   70.67  180 |   69.84  187 |   69.76  188 |   73.97  139  NEC
 184  Southern Illinois       =  70.19    5   2   66.39( 289)    0   0  |    0   1  |   70.14  185 |   70.13  184 |   70.46  180 |   70.13  187  MVC
 185  Maine                   =  70.16    4   4   73.90( 157)    0   1  |    0   2  |   70.17  184 |   70.20  183 |   70.01  184 |   73.06  152  AM. EAST
 186  William & Mary          =  69.96    4   2   71.40( 193)    0   0  |    0   1  |   70.01  186 |   69.83  188 |   69.98  185 |   73.73  141  CAA
 187  New Mexico State        =  69.90    4   3   69.74( 232)    0   0  |    0   0  |   70.00  187 |   70.00  185 |   69.28  194 |   66.58  230  CUSA
 188  Bradley                 =  69.80    3   5   73.83( 159)    0   0  |    0   1  |   69.90  188 |   69.76  189 |   69.42  193 |   69.28  201  MVC
 189  Northern Iowa           =  69.79    1   6   81.02(  45)    0   1  |    0   1  |   69.76  189 |   69.87  186 |   69.79  187 |   69.75  194  MVC
 190  Georgia Southern        =  69.65    1   5   68.11( 264)    0   0  |    0   0  |   69.49  192 |   69.44  192 |   70.72  178 |   67.87  211  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 191  Longwood                =  69.56    2   3   77.18(  85)    0   0  |    0   0  |   69.53  191 |   69.55  191 |   69.68  189 |   71.64  172  BIG SOUTH
 192  Stony Brook             =  69.45    4   1   63.00( 336)    0   0  |    0   0  |   69.53  190 |   69.59  190 |   68.87  198 |   69.40  198  CAA
 193  Utah Valley             =  69.10    2   3   78.81(  67)    0   0  |    0   1  |   69.12  193 |   69.13  193 |   69.00  196 |   71.51  174  BIG WEST
 194  UAB                     =  69.05    1   3   74.02( 153)    0   0  |    0   1  |   69.07  195 |   69.05  195 |   68.99  197 |   68.20  209  AMERICAN
 195  North Florida           =  69.00    5   2   70.45( 212)    0   0  |    0   0  |   69.07  194 |   69.12  194 |   68.52  201 |   70.73  178  ATLANTIC SUN
 196  Charlotte               =  68.95    2   5   76.38( 104)    0   0  |    0   0  |   68.92  196 |   68.92  196 |   69.11  195 |   70.97  176  AMERICAN
 197  Penn State              =  68.93    1   7   79.41(  63)    0   1  |    0   2  |   68.83  198 |   68.77  198 |   69.67  190 |   70.54  182  BIG TEN
 198  Purdue Fort Wayne       =  68.91    3   4   70.25( 219)    0   0  |    0   0  |   68.79  199 |   68.82  197 |   69.55  191 |   70.28  184  HORIZON
 199  Western Michigan        =  68.80    3   3   68.66( 255)    0   0  |    0   0  |   68.88  197 |   68.26  203 |   69.48  192 |   66.62  228  MAC
 200  Pacific                 =  68.62    2   5   76.62(  99)    0   1  |    0   1  |   68.76  200 |   68.46  201 |   68.35  202 |   68.22  208  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 201  Robert Morris           =  68.48    4   3   67.85( 274)    0   0  |    0   1  |   68.39  201 |   68.55  200 |   68.72  199 |   69.88  191  HORIZON
 202  Saint Louis             =  68.39    5   4   67.96( 268)    0   0  |    0   0  |   68.34  203 |   68.62  199 |   68.19  204 |   69.37  199  A10
 203  Western Kentucky        =  68.30    3   2   70.70( 208)    0   1  |    0   1  |   68.37  202 |   68.34  202 |   67.91  207 |   67.45  217  CUSA
 204  Old Dominion            =  68.24    3   4   70.38( 215)    0   0  |    0   1  |   68.20  205 |   68.08  205 |   68.70  200 |   72.18  165  SUN BELT
 205  Bowling Green           =  68.04    3   3   67.37( 278)    0   0  |    0   0  |   68.08  206 |   68.10  204 |   67.77  210 |   69.40  197  MAC
 206  Florida Atlantic        =  68.04    3   5   74.49( 142)    0   1  |    0   3  |   68.27  204 |   67.86  208 |   67.39  214 |   67.10  222  AMERICAN
 207  Delaware                =  67.88    3   5   77.14(  86)    0   0  |    0   2  |   67.75  211 |   67.94  206 |   68.34  203 |   65.52  237  CUSA
 208  Furman                  =  67.87    2   4   66.02( 293)    0   0  |    0   0  |   68.00  207 |   67.43  212 |   68.11  205 |   61.12  286  SOCON
 209  Air Force               =  67.80    2   6   68.97( 246)    0   0  |    0   0  |   67.89  209 |   67.86  207 |   67.35  215 |   63.24  270  MOUNTAIN WEST
 210  Navy                    =  67.75    3   4   74.41( 143)    0   1  |    0   1  |   67.79  210 |   67.83  209 |   67.41  213 |   71.69  171  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 211  Cleveland State         =  67.66    3   4   68.95( 247)    0   0  |    0   0  |   67.55  212 |   67.69  210 |   68.11  206 |   69.17  203  HORIZON
 212  UT Arlington            =  67.58    3   4   67.12( 281)    0   1  |    0   1  |   67.95  208 |   66.58  217 |   67.90  208 |   65.10  241  UAC
 213  Duquesne                =  67.55    6   1   62.35( 342)    0   1  |    0   1  |   67.48  213 |   67.64  211 |   67.67  211 |   74.33  138  A10
 214  Eastern Michigan        =  67.19    0   6   80.60(  48)    0   1  |    0   2  |   67.14  214 |   67.09  213 |   67.64  212 |   63.88  259  MAC
 215  St. Bonaventure         =  67.01    4   1   64.72( 318)    0   0  |    0   0  |   66.96  215 |   66.95  214 |   67.31  216 |   71.78  170  A10
 216  Brown                   =  66.86    4   4   65.93( 295)    0   0  |    0   0  |   66.70  217 |   66.73  216 |   67.79  209 |   69.18  202  IVY
 217  Tarleton State          =  66.83    2   3   76.54( 101)    0   2  |    0   2  |   66.83  216 |   66.87  215 |   66.74  218 |   67.14  221  UAC
 218  North Alabama           =  66.45    2   3   90.09(   9)    0   1  |    0   3  |   66.47  218 |   66.54  218 |   66.20  219 |   68.87  206  UAC
 219  Milwaukee               =  66.36    3   5   72.81( 175)    0   0  |    0   1  |   66.41  219 |   66.37  219 |   66.17  221 |   64.41  250  HORIZON
 220  East Texas A&M          =  66.30    2   4   75.59( 119)    0   1  |    0   1  |   66.39  220 |   66.30  220 |   65.95  222 |   63.46  267  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 221  McNeese                 =  66.20    1   6   79.38(  64)    0   1  |    0   1  |   66.11  222 |   66.08  222 |   66.80  217 |   70.67  179  SOUTHLAND
 222  Akron                   =  66.14    2   6   78.36(  72)    0   1  |    0   2  |   66.20  221 |   66.13  221 |   65.87  223 |   62.67  273  MAC
 223  Drake                   =  65.68    3   5   67.94( 269)    0   0  |    0   0  |   65.62  223 |   65.91  223 |   65.49  226 |   64.90  244  MVC
 224  East Carolina           =  65.53    3   4   70.73( 207)    0   0  |    0   1  |   65.22  227 |   65.88  224 |   66.19  220 |   70.03  188  AMERICAN
 225  Siena                   =  65.48    4   4   67.65( 276)    0   0  |    0   0  |   65.53  224 |   65.53  225 |   65.15  231 |   65.68  236  METRO
 226  Iona                    =  65.41    3   5   68.39( 257)    0   1  |    0   1  |   65.49  225 |   65.53  226 |   64.84  238 |   61.72  282  METRO
 227  Lindenwood              =  65.24    1   8   72.99( 170)    0   1  |    0   1  |   64.99  231 |   65.49  227 |   65.82  225 |   64.25  251  OVC
 228  Oral Roberts            =  65.23    1   6   87.29(  13)    0   2  |    0   3  |   64.99  230 |   65.45  228 |   65.87  224 |   64.16  254  SUMMIT
 229  Yale                    =  65.17    4   2   61.38( 345)    0   0  |    0   0  |   65.15  228 |   65.26  229 |   65.09  233 |   64.47  248  IVY
 230  Kansas City             =  65.15    2   5   74.19( 148)    0   1  |    0   1  |   65.34  226 |   64.91  236 |   64.77  240 |   63.49  265  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 231  Oakland                 =  65.05    2   4   81.57(  36)    0   1  |    0   1  |   65.06  229 |   65.00  233 |   65.12  232 |   66.28  234  HORIZON
 232  New Hampshire           =  64.95    4   3   60.13( 351)    0   0  |    0   0  |   64.93  232 |   64.94  234 |   65.08  234 |   62.51  275  AM. EAST
 233  Hofstra                 =  64.86    1   3   75.09( 129)    0   0  |    0   0  |   64.90  233 |   64.90  237 |   64.62  242 |   62.66  274  CAA
 234  Loyola Chicago          =  64.80    2   5   72.82( 174)    0   0  |    0   0  |   64.66  234 |   64.77  239 |   65.47  227 |   66.73  226  A10
 235  Kent State              =  64.70    1   4   70.23( 220)    0   0  |    0   1  |   64.32  242 |   65.16  231 |   65.45  228 |   67.75  214  MAC
 236  Quinnipiac              =  64.67    2   5   68.38( 258)    0   0  |    0   1  |   64.35  240 |   65.25  230 |   65.00  236 |   67.31  219  METRO
 237  Southern                =  64.66    0   6   99.55(   2)    0   3  |    0   4  |   64.34  241 |   65.04  232 |   65.31  230 |   66.29  233  SWAC
 238  Lamar                   =  64.65    0   6   79.58(  61)    0   0  |    0   0  |   64.47  238 |   64.65  240 |   65.43  229 |   63.66  262  SOUTHLAND
 239  NJIT                    =  64.60    6   2   59.81( 353)    0   0  |    0   0  |   64.54  237 |   64.65  241 |   64.79  239 |   70.20  186  AM. EAST
 240  Norfolk State           =  64.55    3   2   71.57( 191)    0   1  |    0   1  |   64.29  243 |   64.94  235 |   64.95  237 |   72.34  161  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 241  UTEP                    =  64.55    5   3   62.51( 341)    0   0  |    0   0  |   64.55  236 |   64.48  243 |   64.66  241 |   65.39  238  MOUNTAIN WEST
 242  Nicholls                =  64.52    1   5   73.74( 160)    0   0  |    0   1  |   64.56  235 |   64.59  242 |   64.24  244 |   60.03  294  SOUTHLAND
 243  IU Indianapolis         =  64.38    3   3   67.91( 270)    0   0  |    0   0  |   64.38  239 |   64.39  244 |   64.36  243 |   66.50  232  HORIZON
 244  Seattle U               =  64.19    4   3   65.81( 297)    0   1  |    0   1  |   64.03  245 |   64.88  238 |   63.59  249 |   62.97  272  WCC
 245  Montana                 =  64.18    0   4   85.11(  21)    0   0  |    0   1  |   64.20  244 |   64.14  245 |   64.22  245 |   61.99  280  BIG SKY
 246  Stephen F. Austin       =  64.15    0   3   76.96(  91)    0   0  |    0   0  |   63.99  246 |   64.02  246 |   65.06  235 |   66.87  224  SOUTHLAND
 247  Louisiana               =  63.87    3   4   67.85( 273)    0   0  |    0   0  |   63.94  247 |   63.95  247 |   63.43  253 |   62.18  278  SUN BELT
 248  Indiana State           =  63.79    4   3   65.11( 308)    0   0  |    0   0  |   63.85  248 |   63.73  248 |   63.63  248 |   64.93  243  MVC
 249  Wichita State           =  63.69    2   5   73.29( 165)    0   0  |    0   1  |   63.68  249 |   63.66  249 |   63.78  247 |   64.50  247  AMERICAN
 250  Florida International   =  63.49    1   4   71.33( 194)    0   0  |    0   1  |   63.40  254 |   63.40  251 |   64.01  246 |   64.18  253  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 251  UNC Wilmington          =  63.39    2   2   57.46( 358)    0   0  |    0   0  |   63.50  251 |   63.50  250 |   62.73  262 |   57.42  310  CAA
 252  North Carolina A&T      =  63.39    0   6   79.27(  65)    0   1  |    0   1  |   63.53  250 |   63.33  253 |   62.90  260 |   60.72  287  CAA
 253  SIU Edwardsville        =  63.36    2   3   66.19( 292)    0   0  |    0   0  |   63.41  253 |   63.38  252 |   63.10  258 |   63.64  263  OVC
 254  Northern Arizona        =  63.27    0   5   84.30(  25)    0   1  |    0   2  |   63.43  252 |   63.31  254 |   62.56  268 |   61.61  284  BIG SKY
 255  UAlbany                 =  63.07    5   2   64.22( 327)    0   0  |    0   1  |   62.98  258 |   63.02  257 |   63.57  250 |   73.25  149  AM. EAST
 256  Loyola Maryland         =  63.07    2   4   63.49( 333)    0   0  |    0   0  |   63.06  256 |   63.08  255 |   63.10  257 |   59.97  296  PATRIOT
 257  Northwestern State      =  63.07    2   4   85.56(  20)    0   1  |    0   2  |   62.98  257 |   63.00  259 |   63.54  251 |   67.93  210  SOUTHLAND
 258  San José State          =  63.00    3   4   78.23(  74)    0   2  |    0   3  |   63.09  255 |   63.02  258 |   62.57  267 |   63.56  264  MOUNTAIN WEST
 259  Tennessee Tech          =  62.91    3   4   69.34( 237)    0   0  |    0   1  |   62.70  263 |   63.08  256 |   63.49  252 |   66.73  225  SOCON
 260  Dartmouth               =  62.80    3   1   62.26( 344)    0   0  |    0   0  |   62.88  259 |   62.93  260 |   62.21  272 |   64.16  255  IVY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 261  Northeastern            =  62.75    3   4   64.63( 320)    0   0  |    0   0  |   62.73  262 |   62.88  261 |   62.58  266 |   61.55  285  CAA
 262  UL Monroe               =  62.74    0   7   71.70( 190)    0   0  |    0   1  |   62.64  264 |   62.64  263 |   63.32  255 |   60.68  288  SUN BELT
 263  Buffalo                 =  62.71    4   4   68.71( 253)    0   0  |    0   1  |   62.75  261 |   62.64  264 |   62.69  263 |   64.51  246  MAC
 264  Detroit Mercy           =  62.70    3   5   66.91( 282)    0   2  |    0   2  |   62.86  260 |   62.75  262 |   61.91  278 |   58.96  301  HORIZON
 265  Alabama A&M             =  62.55    2   4   75.00( 132)    0   0  |    0   2  |   62.39  265 |   62.49  265 |   63.34  254 |   65.98  235  SWAC
 266  Northern Illinois       =  62.31    3   3   69.11( 239)    0   0  |    0   0  |   62.34  266 |   62.30  266 |   62.22  271 |   64.61  245  HORIZON
 267  Stetson                 =  62.27    1   7   78.12(  75)    0   1  |    0   3  |   62.17  267 |   62.11  269 |   63.03  259 |   63.70  260  ATLANTIC SUN
 268  Cal State Fullerton     =  62.15    2   3   68.97( 245)    0   0  |    0   0  |   61.98  271 |   62.01  271 |   63.10  256 |   66.67  227  BIG WEST
 269  UT Rio Grande Valley    =  62.13    0   6   80.44(  50)    0   0  |    0   0  |   62.11  269 |   62.15  268 |   62.20  273 |   63.13  271  SOUTHLAND
 270  Morehead State          =  62.12    0   8   74.18( 149)    0   2  |    0   2  |   62.16  268 |   62.15  267 |   61.88  279 |   57.81  308  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 271  Wyoming                 =  62.10    3   5   74.91( 134)    0   0  |    0   1  |   62.09  270 |   61.79  275 |   62.67  264 |   69.00  204  MOUNTAIN WEST
 272  South Alabama           =  62.00    2   5   69.28( 238)    0   0  |    0   0  |   61.86  273 |   61.86  274 |   62.86  261 |   66.52  231  SUN BELT
 273  Bucknell                =  61.96    3   5   60.05( 352)    0   0  |    0   1  |   61.90  272 |   62.05  270 |   62.09  275 |   58.97  300  PATRIOT
 274  Mercer                  =  61.85    4   2   63.97( 330)    0   0  |    0   1  |   61.76  274 |   61.87  273 |   62.20  274 |   66.99  223  SOCON
 275  Saint Mary's            =  61.69    1   6   70.44( 214)    0   0  |    0   0  |   61.56  276 |   61.64  278 |   62.32  270 |   63.91  258  WCC
 276  Weber State             =  61.68    2   3   63.52( 332)    0   0  |    0   0  |   61.60  275 |   61.73  276 |   61.97  277 |   63.29  268  BIG SKY
 277  Utah State              =  61.61    2   6   80.76(  46)    0   2  |    0   3  |   61.39  281 |   62.00  272 |   61.87  280 |   64.20  252  PAC-12
 278  West Georgia            =  61.58    4   1   56.09( 360)    0   0  |    0   1  |   61.37  282 |   61.67  277 |   62.32  269 |   68.89  205  UAC
 279  Nevada                  =  61.49    0   6   73.63( 161)    0   0  |    0   0  |   61.48  278 |   61.48  280 |   61.56  281 |   59.94  297  MOUNTAIN WEST
 280  Southeast Missouri Stat =  61.42    2   6   75.27( 126)    0   1  |    0   1  |   61.52  277 |   60.58  292 |   62.58  265 |   65.09  242  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 281  Manhattan               =  61.41    2   4   64.98( 311)    0   0  |    0   0  |   61.45  279 |   61.49  279 |   61.12  282 |   61.77  281  METRO
 282  Western Carolina        =  61.37    4   2   61.29( 347)    0   0  |    0   0  |   61.42  280 |   61.41  281 |   61.04  283 |   60.10  293  SOCON
 283  Incarnate Word          =  60.99    1   5   75.82( 111)    0   0  |    0   0  |   61.12  283 |   60.69  290 |   60.97  284 |   63.27  269  SOUTHLAND
 284  Winthrop                =  60.96    1   4   79.98(  58)    0   0  |    0   1  |   60.98  284 |   60.97  285 |   60.90  286 |   58.94  302  BIG SOUTH
 285  Marist                  =  60.89    1   7   68.77( 252)    0   0  |    0   0  |   60.95  285 |   60.99  284 |   60.41  291 |   56.22  320  METRO
 286  Samford                 =  60.86    1   5   84.34(  24)    0   0  |    0   2  |   60.87  286 |   60.88  288 |   60.78  288 |   62.00  279  SOCON
 287  Fordham                 =  60.77    3   3   63.57( 331)    0   1  |    0   1  |   60.74  287 |   60.77  289 |   60.87  287 |   64.41  249  A10
 288  Central Michigan        =  60.76    1   7   86.07(  16)    0   3  |    0   4  |   60.50  290 |   60.66  291 |   62.01  276 |   70.54  183  MAC
 289  Jacksonville State      =  60.69    1   4   68.02( 266)    0   0  |    0   0  |   60.49  291 |   61.12  283 |   60.76  289 |   63.46  266  CUSA
 290  Omaha                   =  60.62    3   4   70.18( 221)    0   0  |    0   0  |   60.72  288 |   60.91  286 |   59.67  300 |   59.14  299  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 291  Portland State          =  60.52    0   8   72.99( 168)    0   0  |    0   0  |   60.56  289 |   60.53  293 |   60.34  292 |   53.90  336  BIG SKY
 292  Little Rock             =  60.43    1   6   76.75(  97)    0   0  |    0   1  |   60.27  292 |   60.89  287 |   60.26  293 |   64.03  256  UAC
 293  Campbell                =  60.13    1   7   69.92( 227)    0   0  |    0   1  |   59.99  293 |   60.01  294 |   60.92  285 |   60.22  291  CAA
 294  Sacred Heart            =  59.94    0   6   72.38( 178)    0   1  |    0   1  |   59.95  294 |   59.94  296 |   59.86  295 |   53.21  338  METRO
 295  Lipscomb                =  59.90    1   4   75.53( 122)    0   1  |    0   2  |   59.70  295 |   60.01  295 |   60.58  290 |   60.16  292  ATLANTIC SUN
 296  Cal State Northridge    =  59.60    1   4   75.76( 114)    0   0  |    0   0  |   59.55  297 |   59.62  297 |   59.79  296 |   63.69  261  BIG WEST
 297  Utah Tech               =  59.56    1   4   72.57( 176)    0   0  |    0   0  |   59.57  296 |   59.44  299 |   59.74  299 |   62.20  277  BIG SKY
 298  Jackson State           =  59.56    0   5   79.95(  59)    0   0  |    0   1  |   59.55  298 |   59.54  298 |   59.63  301 |   55.96  327  SWAC
 299  Hampton                 =  59.52    0   5   75.70( 116)    0   0  |    0   0  |   58.98  305 |   61.19  282 |   58.72  308 |   56.87  312  CAA
 300  Grambling               =  59.48    1   6   74.65( 139)    0   0  |    0   0  |   59.43  301 |   59.40  300 |   59.87  294 |   58.39  305  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 301  Wofford                 =  59.35    2   5   73.47( 164)    0   0  |    0   1  |   59.34  302 |   59.18  302 |   59.75  298 |   64.02  257  SOCON
 302  Cal State Bakersfield   =  59.33    0   4   85.84(  18)    0   1  |    0   2  |   59.44  300 |   59.14  303 |   59.25  305 |   56.82  313  BIG WEST
 303  Canisius                =  59.27    2   5   69.83( 230)    0   0  |    0   0  |   59.45  299 |   59.22  301 |   58.59  309 |   56.53  317  METRO
 304  Long Island University  =  59.16    1   6   76.59( 100)    0   0  |    0   0  |   59.19  303 |   59.04  306 |   59.27  304 |   58.38  306  NEC
 305  UNC Greensboro          =  59.12    3   2   52.92( 363)    0   0  |    0   1  |   59.05  304 |   59.06  305 |   59.51  302 |   60.61  290  SOCON
 306  Cornell                 =  59.07    3   4   65.18( 305)    0   1  |    0   1  |   58.96  306 |   59.13  304 |   59.38  303 |   61.63  283  IVY
 307  UC Riverside            =  58.85    0   5   74.04( 152)    0   0  |    0   0  |   58.67  308 |   58.77  308 |   59.79  297 |   60.64  289  BIG WEST
 308  Eastern Illinois        =  58.83    1   8   77.71(  79)    0   1  |    0   1  |   58.90  307 |   58.94  307 |   58.31  312 |   56.07  323  OVC
 309  Mercyhurst              =  58.50    1   6   68.78( 251)    0   1  |    0   1  |   58.58  310 |   58.56  311 |   58.05  315 |   53.08  340  NEC
 310  Arkansas-Pine Bluff     =  58.44    1   5   75.53( 121)    0   0  |    0   0  |   58.58  311 |   58.28  313 |   58.15  314 |   56.68  316  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 311  Bethune-Cookman         =  58.41    2   4   67.31( 279)    0   0  |    0   1  |   58.50  312 |   58.57  310 |   57.74  317 |   54.79  334  SWAC
 312  Lafayette               =  58.36    1   5   66.27( 291)    0   0  |    0   1  |   58.64  309 |   57.50  318 |   58.75  307 |   56.04  325  PATRIOT
 313  UT Martin               =  58.17    2   5   81.12(  43)    0   0  |    0   3  |   58.11  313 |   58.08  314 |   58.57  310 |   66.58  229  OVC
 314  Northern Kentucky       =  58.12    1   6   80.29(  54)    0   2  |    0   2  |   57.88  314 |   58.75  309 |   57.92  316 |   65.37  239  HORIZON
 315  Kennesaw State          =  57.91    2   3   69.02( 243)    0   0  |    0   1  |   57.54  318 |   58.32  312 |   58.78  306 |   65.21  240  CUSA
 316  Boston University       =  57.78    1   5   62.57( 340)    0   0  |    0   0  |   57.68  316 |   57.76  316 |   58.21  313 |   56.75  314  PATRIOT
 317  Georgia State           =  57.77    0   6   64.49( 323)    0   0  |    0   0  |   57.68  315 |   57.67  317 |   58.36  311 |   56.68  315  SUN BELT
 318  South Carolina Upstate  =  57.50    3   3   65.76( 298)    0   0  |    0   1  |   57.64  317 |   57.42  320 |   57.06  323 |   59.42  298  BIG SOUTH
 319  Rider                   =  57.46    2   4   66.47( 288)    0   0  |    0   0  |   57.48  319 |   57.49  319 |   57.31  319 |   57.53  309  METRO
 320  Wright State            =  57.32    0   6   71.27( 197)    0   1  |    0   1  |   57.36  321 |   57.33  321 |   57.15  321 |   55.44  330  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 321  Texas A&M-Corpus Christ =  57.28    1   3   81.69(  34)    0   1  |    0   1  |   57.06  323 |   57.82  315 |   57.20  320 |   55.77  328  SOUTHLAND
 322  Coppin State            =  57.26    1   6   76.98(  90)    0   2  |    0   2  |   57.38  320 |   57.26  322 |   56.70  324 |   58.87  303  MEAC
 323  Denver                  =  57.24    1   5   72.14( 181)    0   1  |    0   1  |   57.21  322 |   57.14  323 |   57.53  318 |   59.99  295  WCC
 324  Maryland Eastern Shore  =  56.80    0   8   87.49(  12)    0   0  |    0   4  |   56.70  324 |   56.88  324 |   57.06  322 |   62.45  276  MEAC
 325  American University     =  56.65    0   6   69.03( 241)    0   0  |    0   0  |   56.62  326 |   56.71  325 |   56.66  325 |   52.50  343  PATRIOT
 326  Queens University       =  56.63    2   4   67.87( 272)    0   1  |    0   2  |   56.63  325 |   56.70  326 |   56.51  327 |   56.99  311  ATLANTIC SUN
 327  Cal Poly                =  56.24    1   3   89.60(  10)    0   2  |    0   2  |   56.29  327 |   56.25  327 |   56.00  328 |   58.17  307  BIG WEST
 328  Alabama State           =  56.09    0   5   75.81( 112)    0   0  |    0   1  |   56.01  328 |   56.02  328 |   56.55  326 |   56.16  321  SWAC
 329  Evansville              =  55.36    1   7   70.45( 213)    0   1  |    0   1  |   55.14  330 |   55.67  329 |   55.74  329 |   58.42  304  MVC
 330  Tennessee State         =  55.16    1   6   71.91( 185)    0   2  |    0   2  |   55.60  329 |   54.28  333 |   54.90  330 |   52.98  341  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 331  Valparaiso              =  54.78    0   6   72.92( 172)    0   1  |    0   1  |   54.87  331 |   54.86  331 |   54.25  335 |   45.25  357  MVC
 332  Saint Peter's           =  54.53    1   6   73.97( 154)    0   0  |    0   1  |   54.35  332 |   54.97  330 |   54.45  333 |   53.36  337  METRO
 333  SE Louisiana            =  54.27    1   5   98.65(   3)    0   3  |    0   3  |   54.12  333 |   54.40  332 |   54.68  332 |   56.03  326  SOUTHLAND
 334  Long Beach State        =  54.01    0   5   81.20(  40)    0   0  |    0   1  |   54.06  334 |   53.91  334 |   53.97  337 |   55.23  332  BIG WEST
 335  Houston Christian       =  53.89    0   6   81.19(  41)    0   0  |    0   0  |   53.81  335 |   53.76  335 |   54.43  334 |   56.12  322  SOUTHLAND
 336  Merrimack               =  53.82    0   8   71.71( 189)    0   0  |    0   1  |   53.64  336 |   53.69  336 |   54.79  331 |   56.40  319  METRO
 337  Stonehill               =  53.46    1   6   74.64( 140)    0   1  |    0   1  |   53.47  337 |   53.09  338 |   54.08  336 |   56.52  318  NEC
 338  New Haven               =  53.24    1   5   68.92( 249)    0   1  |    0   2  |   53.27  338 |   53.33  337 |   52.96  339 |   51.15  348  NEC
 339  North Dakota            =  52.84    1   3   65.38( 301)    0   0  |    0   0  |   52.72  339 |   52.77  339 |   53.46  338 |   56.05  324  SUMMIT
 340  West Florida            =  51.56    1   6   67.87( 271)    0   0  |    0   0  |   51.58  340 |   51.53  340 |   51.52  341 |   52.41  344  ATLANTIC SUN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 341  Morgan State            =  51.33    0   7   91.39(   8)    0   2  |    0   4  |   51.32  341 |   51.25  341 |   51.51  342 |   51.10  349  MEAC
 342  Colgate                 =  51.27    1   4   62.75( 338)    0   0  |    0   0  |   51.13  342 |   51.24  342 |   51.92  340 |   55.37  331  PATRIOT
 343  UNC Asheville           =  51.04    1   6   65.69( 299)    0   0  |    0   1  |   51.09  343 |   51.09  343 |   50.74  347 |   52.61  342  BIG SOUTH
 344  Gardner-Webb            =  50.89    0   7   64.12( 328)    0   1  |    0   1  |   50.81  344 |   50.97  344 |   51.07  343 |   49.17  355  BIG SOUTH
 345  UMass Lowell            =  50.59    3   4   54.68( 362)    0   0  |    0   0  |   50.40  346 |   50.94  345 |   50.79  344 |   53.15  339  AM. EAST
 346  Alcorn State            =  50.57    0   5   83.26(  27)    0   1  |    0   2  |   50.54  345 |   50.56  346 |   50.74  346 |   55.68  329  SWAC
 347  Florida A&M             =  50.09    0   5   76.04( 108)    0   0  |    0   1  |   49.89  347 |   50.17  347 |   50.78  345 |   50.86  350  SWAC
 348  Central Connecticut     =  48.86    2   6   65.94( 294)    0   0  |    0   0  |   48.97  348 |   48.48  351 |   49.08  349 |   49.47  354  NEC
 349  Delaware State          =  48.81    1   6   74.83( 136)    0   0  |    0   0  |   48.32  350 |   49.96  348 |   48.76  350 |   54.07  335  MEAC
 350  North Carolina Central  =  48.63    0   8   75.75( 115)    0   1  |    0   2  |   48.40  349 |   48.75  350 |   49.40  348 |   52.18  345  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 351  Charleston Southern     =  48.56    1   7   69.95( 226)    0   0  |    0   0  |   48.19  351 |   49.47  349 |   48.43  351 |   50.62  351  BIG SOUTH
 352  Mount St. Mary's        =  47.07    0   6   70.66( 209)    0   1  |    0   1  |   46.89  352 |   46.80  353 |   48.33  352 |   55.04  333  METRO
 353  Texas Southern          =  46.43    0   8   83.03(  28)    0   2  |    0   2  |   46.02  354 |   46.95  352 |   47.22  353 |   51.66  346  SWAC
 354  Le Moyne                =  46.27    0   6   76.92(  93)    0   1  |    0   2  |   46.21  353 |   46.29  354 |   46.51  354 |   46.42  356  NEC
 355  Presbyterian            =  45.50    0   6   68.31( 260)    0   0  |    0   0  |   45.62  355 |   45.46  355 |   45.07  355 |   40.45  362  BIG SOUTH
 356  Chicago State           =  44.22    1   6   70.08( 223)    0   0  |    0   0  |   43.83  357 |   45.00  356 |   44.43  356 |   51.27  347  NEC
 357  South Carolina State    =  44.11    1   5   56.45( 359)    0   0  |    0   0  |   44.13  356 |   44.19  357 |   43.89  357 |   43.63  361  MEAC
 358  LSU New Orleans         =  41.31    0   6   82.65(  29)    0   0  |    0   1  |   40.58  359 |   42.37  358 |   42.47  358 |   50.05  352  SOUTHLAND
 359  Bellarmine              =  40.92    0   5   77.37(  82)    0   1  |    0   1  |   40.98  358 |   40.83  361 |   40.85  360 |   39.97  363  ATLANTIC SUN
 360  Wagner                  =  40.39    0   5   69.70( 233)    0   0  |    0   2  |   39.68  360 |   41.23  360 |   41.90  359 |   49.97  353  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.86]       [  3.81]       [  3.94]       [  3.59]
 361  Mississippi Valley Stat =  39.64    0   7   67.99( 267)    0   0  |    0   0  |   38.88  361 |   41.30  359 |   39.80  361 |   44.42  359  SWAC
 362  Niagara                 =  39.04    1   7   64.89( 314)    0   1  |    0   1  |   38.77  362 |   39.34  362 |   39.61  362 |   44.66  358  METRO
 363  Prairie View A&M        =  38.31    0   2   93.51(   6)    0   1  |    0   1  |   38.26  363 |   38.05  363 |   38.98  363 |   43.84  360  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.74     16   LSU
   2  BIG TEN                     95.91     18   Michigan
   3  ACC                         89.36     18   Duke
   4  BIG 12                      87.89     16   TCU
   5  BIG EAST                    85.19     11   UConn
   6  IVY                         75.37      8   Columbia
   7  PAC-12                      74.98      9   Oregon State
   8  A10                         74.33     14   Rhode Island
   9  AMERICAN                    73.96     13   Rice
  10  WCC                         71.74     10   Portland
  11  SUN BELT                    71.55     14   James Madison
  12  MAC                         70.23     12   Miami (OH)
  13  BIG SKY                     69.94     11   Montana State
  14  SUMMIT                      69.88      8   South Dakota State
  15  MOUNTAIN WEST               69.86     10   UNLV
  16  MVC                         69.45     11   Murray State
  17  UAC                         68.87      9   Abilene Christian
  18  CUSA                        68.73     10   Missouri State
  19  CAA                         67.68     13   Monmouth
  20  BIG WEST                    67.00     12   California Baptist
  21  AM. EAST                    66.85      9   Binghamton
  22  HORIZON                     66.65     12   Green Bay
  23  PATRIOT                     64.09     10   Army
  24  SOCON                       64.00      9   East Tennessee State
  25  OVC                         63.64      9   Southern Indiana
  26  ATLANTIC SUN                61.45      8   Florida Gulf Coast
  27  SOUTHLAND                   59.90     12   East Texas A&M
  28  METRO                       59.60     13   Fairfield
  29  BIG SOUTH                   59.22      9   High Point
  30  MEAC                        55.27      8   Howard
  31  SWAC                        53.69     12   Southern
  32  NEC                         52.71      9   Fairleigh Dickinson
```
