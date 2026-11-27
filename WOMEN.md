# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-11-26. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 November 26 Thursday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.93 = 8.9 points. The chance of winning is about
NORMDIST(margin / 11.8): favoured by 8.9, the home team wins 78% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
   1  LSU                     = 124.49    7   0   60.88( 344)    0   0  |    0   0  |  124.88    1 |  124.08    1 |  123.56    1 |  114.50    4  SEC
   2  South Carolina          = 119.16    7   0   98.40(   4)    4   0  |    5   0  |  119.43    2 |  118.74    2 |  118.77    2 |  118.71    1  SEC
   3  Michigan                = 114.36    7   0   74.97( 131)    1   0  |    3   0  |  114.40    3 |  114.50    4 |  113.90    4 |  109.87    6  BIG TEN
   4  UConn                   = 114.35    4   3  101.92(   1)    2   3  |    2   3  |  114.29    4 |  114.58    3 |  114.21    3 |  110.97    5  BIG EAST
   5  Texas                   = 113.42    7   0   73.99( 155)    1   0  |    2   0  |  113.25    5 |  113.94    5 |  113.23    5 |  115.43    3  SEC
   6  USC                     = 109.87    5   1   77.44(  84)    1   1  |    1   1  |  110.28    6 |  109.70    6 |  108.38    8 |   97.63   20  BIG TEN
   7  UCLA                    = 109.46    7   0   77.92(  82)    1   0  |    2   0  |  109.37    7 |  109.46    7 |  109.86    6 |  116.57    2  BIG TEN
   8  Duke                    = 108.54    6   0   73.49( 166)    0   0  |    1   0  |  108.60    8 |  108.41    8 |  108.53    7 |  104.35    9  ACC
   9  Oklahoma                = 107.49    8   0   63.98( 317)    1   0  |    2   0  |  107.47    9 |  107.63    9 |  107.28    9 |  105.40    7  SEC
  10  Maryland                = 105.87    5   1   74.71( 138)    0   1  |    1   1  |  105.97   10 |  105.89   10 |  105.37   10 |  100.46   14  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
  11  TCU                     = 105.50    8   0   60.33( 346)    0   0  |    0   0  |  105.53   11 |  105.50   11 |  105.36   11 |   99.77   17  BIG 12
  12  Kentucky                = 105.22    6   0   64.57( 308)    0   0  |    1   0  |  105.22   13 |  105.41   12 |  104.82   12 |  102.18   10  SEC
  13  Notre Dame              = 105.07    7   0   73.53( 163)    0   0  |    1   0  |  105.40   12 |  104.70   13 |  104.33   13 |  101.36   13  ACC
  14  Illinois                = 104.09    4   0   63.36( 325)    0   0  |    0   0  |  104.56   14 |  103.33   15 |  103.51   14 |   94.46   28  BIG TEN
  15  Nebraska                = 103.69    7   0   65.57( 293)    0   0  |    0   0  |  103.97   15 |  103.25   16 |  103.35   15 |   97.48   21  BIG TEN
  16  Vanderbilt              = 103.27    7   1   66.22( 282)    0   1  |    0   1  |  103.36   16 |  103.42   14 |  102.65   16 |  100.08   16  SEC
  17  Louisville              = 102.86    8   0   65.56( 294)    1   0  |    1   0  |  103.10   17 |  102.46   18 |  102.56   17 |  104.73    8  ACC
  18  Tennessee               = 102.75    6   1   69.38( 232)    0   1  |    0   1  |  102.84   18 |  102.85   17 |  102.18   19 |   96.25   23  SEC
  19  Iowa                    = 102.41    7   1   77.05(  91)    1   1  |    1   1  |  102.44   19 |  102.33   19 |  102.40   18 |  101.78   12  BIG TEN
  20  Ohio State              = 100.81    5   2   76.12( 104)    0   2  |    1   2  |  100.82   20 |  101.09   20 |  100.25   21 |   99.20   19  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
  21  Minnesota               = 100.23    7   0   77.43(  86)    0   0  |    1   0  |  100.17   22 |  100.18   21 |  100.57   20 |  101.82   11  BIG TEN
  22  Baylor                  = 100.15    6   1   61.34( 342)    0   1  |    0   1  |  100.37   21 |   99.88   23 |   99.69   23 |   91.05   35  BIG 12
  23  North Carolina          =  99.70    5   2   89.47(  14)    0   2  |    2   2  |   99.46   23 |  100.14   22 |   99.89   22 |  100.14   15  ACC
  24  Michigan State          =  98.38    6   1   66.75( 274)    0   0  |    1   1  |   98.42   24 |   98.39   24 |   98.20   25 |   97.24   22  BIG TEN
  25  Washington              =  97.91    6   0   66.07( 287)    0   0  |    0   0  |   98.24   25 |   96.74   26 |   98.70   24 |   96.21   24  BIG TEN
  26  Oklahoma State          =  97.68    7   1   66.80( 273)    0   0  |    2   0  |   97.62   26 |   97.83   25 |   97.69   26 |   90.90   37  BIG 12
  27  Alabama                 =  95.41    8   2   61.07( 343)    0   1  |    0   1  |   95.28   27 |   95.67   27 |   95.49   28 |   89.18   46  SEC
  28  West Virginia           =  95.29    6   1   81.45(  43)    0   1  |    2   1  |   95.25   28 |   95.20   29 |   95.62   27 |   99.33   18  BIG 12
  29  NC State                =  95.18    6   1   72.76( 179)    0   1  |    0   1  |   95.19   30 |   95.01   31 |   95.43   29 |   94.75   27  ACC
  30  Mississippi State       =  95.15    6   0   65.28( 298)    0   0  |    0   0  |   95.23   29 |   95.29   28 |   94.52   31 |   91.04   36  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
  31  Ole Miss                =  95.13    5   1   65.45( 296)    0   1  |    0   1  |   95.07   31 |   95.17   30 |   95.30   30 |   96.10   25  SEC
  32  Virginia Tech           =  93.83    7   0   68.33( 253)    1   0  |    1   0  |   93.84   32 |   93.88   32 |   93.69   32 |   94.83   26  ACC
  33  Virginia                =  93.69    7   1   73.69( 161)    0   1  |    0   1  |   93.80   33 |   93.82   33 |   93.00   33 |   92.73   32  ACC
  34  California              =  93.42    7   0   71.96( 190)    0   0  |    0   0  |   93.57   34 |   93.38   34 |   92.84   34 |   91.48   34  ACC
  35  Indiana                 =  92.55    7   0   66.30( 281)    0   0  |    0   0  |   92.75   35 |   92.54   35 |   91.72   36 |   88.11   49  BIG TEN
  36  Clemson                 =  92.42    7   1   62.67( 335)    0   1  |    0   1  |   92.42   36 |   92.40   36 |   92.45   35 |   90.03   40  ACC
  37  Oregon                  =  90.88    7   1   73.53( 164)    0   0  |    0   0  |   90.88   37 |   90.81   37 |   91.04   37 |   92.34   33  BIG TEN
  38  St. John's              =  90.35    4   2   74.60( 143)    0   1  |    1   2  |   90.53   38 |   90.52   38 |   89.27   42 |   80.81   84  BIG EAST
  39  Colorado                =  90.31    6   0   74.81( 135)    0   0  |    1   0  |   90.30   39 |   90.31   39 |   90.33   38 |   93.72   30  BIG 12
  40  Arizona State           =  90.18    7   0   66.95( 272)    0   0  |    0   0  |   90.27   40 |   90.30   40 |   89.59   40 |   90.47   39  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
  41  Georgia                 =  90.00    6   2   69.90( 222)    0   0  |    0   1  |   89.98   42 |   90.11   41 |   89.84   39 |   89.41   43  SEC
  42  Butler                  =  89.77    8   0   62.41( 338)    0   0  |    0   0  |   90.00   41 |   89.38   42 |   89.50   41 |   81.98   79  BIG EAST
  43  Columbia                =  89.30    3   3   95.50(   6)    0   3  |    1   3  |   89.38   43 |   89.36   43 |   88.84   45 |   89.79   41  IVY
  44  Miami                   =  89.10    7   1   65.05( 300)    0   1  |    0   1  |   89.10   44 |   89.21   44 |   88.92   44 |   89.18   45  ACC
  45  Florida                 =  88.81    5   3   76.84(  93)    0   0  |    0   1  |   88.77   45 |   88.79   45 |   89.05   43 |   85.38   54  SEC
  46  Texas Tech              =  88.38    7   1   73.19( 172)    0   1  |    0   1  |   88.41   46 |   88.41   47 |   88.19   47 |   93.95   29  BIG 12
  47  BYU                     =  88.36    8   0   66.14( 285)    0   0  |    0   0  |   88.35   47 |   88.43   46 |   88.32   46 |   89.26   44  BIG 12
  48  Harvard                 =  88.17    6   3   79.12(  64)    0   2  |    0   2  |   88.30   48 |   87.92   49 |   88.07   48 |   86.13   50  IVY
  49  Rhode Island            =  87.94    4   3   80.82(  45)    0   0  |    0   3  |   87.94   49 |   88.07   48 |   87.69   50 |   84.23   63  A10
  50  South Dakota State      =  87.48    3   3   81.79(  37)    0   1  |    0   2  |   87.41   50 |   87.49   50 |   87.73   49 |   84.23   64  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
  51  Princeton               =  87.38    7   2   81.50(  42)    0   1  |    0   1  |   87.39   51 |   87.39   51 |   87.33   51 |   90.50   38  IVY
  52  Utah                    =  87.03    6   2   70.58( 212)    0   1  |    0   2  |   86.99   53 |   87.06   52 |   87.11   52 |   84.83   59  BIG 12
  53  Villanova               =  86.56    3   3   78.95(  68)    0   1  |    0   1  |   86.59   55 |   86.52   54 |   86.54   53 |   85.34   56  BIG EAST
  54  Wisconsin               =  86.56    6   3   69.43( 231)    0   0  |    0   0  |   86.69   54 |   86.61   53 |   85.89   55 |   80.44   86  BIG TEN
  55  Pittsburgh              =  85.98    6   0   52.94( 362)    0   0  |    0   0  |   87.09   52 |   84.03   69 |   84.84   63 |   69.74  189  ACC
  56  Iowa State              =  85.66    7   0   63.61( 322)    0   0  |    0   0  |   85.57   56 |   85.67   55 |   86.08   54 |   93.16   31  BIG 12
  57  Syracuse                =  85.47    6   1   64.82( 304)    0   0  |    0   1  |   85.42   58 |   85.45   57 |   85.76   56 |   88.39   48  ACC
  58  Rutgers                 =  85.42    8   0   61.99( 341)    0   0  |    0   0  |   85.43   57 |   85.61   56 |   85.07   61 |   83.57   69  BIG TEN
  59  Florida State           =  85.38    7   0   63.06( 330)    0   0  |    1   0  |   85.37   59 |   85.42   58 |   85.34   59 |   85.77   52  ACC
  60  James Madison           =  85.33    4   5   77.23(  88)    0   0  |    0   2  |   85.32   61 |   85.21   60 |   85.57   57 |   81.26   82  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
  61  Kansas                  =  85.29    4   3   75.99( 109)    0   2  |    0   3  |   85.36   60 |   85.10   61 |   85.33   60 |   83.98   67  BIG 12
  62  Missouri                =  85.18    6   1   63.83( 319)    0   0  |    0   0  |   85.19   62 |   85.26   59 |   85.00   62 |   82.05   76  SEC
  63  Kansas State            =  85.12    6   1   70.49( 214)    0   1  |    0   1  |   85.07   64 |   85.04   62 |   85.44   58 |   88.58   47  BIG 12
  64  Miami (OH)              =  85.03    6   0   68.99( 240)    0   0  |    0   0  |   85.13   63 |   84.90   63 |   84.83   64 |   85.70   53  MAC
  65  Rice                    =  84.82    7   0   69.04( 237)    0   0  |    0   0  |   84.81   65 |   84.88   64 |   84.71   65 |   89.43   42  AMERICAN
  66  Auburn                  =  84.66    7   1   71.19( 200)    0   0  |    0   1  |   84.69   66 |   84.76   65 |   84.36   68 |   86.04   51  SEC
  67  Fairfield               =  84.59    4   3   80.07(  55)    0   0  |    0   1  |   84.61   67 |   84.57   66 |   84.58   66 |   82.97   72  METRO
  68  South Florida           =  84.55    5   2   78.15(  78)    0   0  |    1   2  |   84.57   68 |   84.52   67 |   84.48   67 |   84.79   60  AMERICAN
  69  Louisiana Tech          =  84.10    5   2   70.59( 211)    0   0  |    0   2  |   84.08   69 |   84.27   68 |   83.89   69 |   83.04   71  SUN BELT
  70  Creighton               =  83.65    4   2   80.04(  56)    0   1  |    1   1  |   83.74   70 |   83.68   70 |   83.21   70 |   82.77   73  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
  71  Montana State           =  83.08    1   3   90.75(  11)    0   2  |    0   2  |   83.11   71 |   83.13   72 |   82.88   72 |   79.77   91  BIG SKY
  72  Loyola Marymount        =  83.03    5   1   69.31( 234)    0   0  |    0   0  |   83.09   72 |   83.14   71 |   82.55   75 |   80.26   87  WCC
  73  Pennsylvania            =  82.96    6   1   74.30( 148)    0   1  |    0   1  |   82.95   73 |   83.07   73 |   82.82   73 |   84.76   61  IVY
  74  UNLV                    =  82.81    3   3   80.46(  50)    0   1  |    0   2  |   82.86   74 |   82.84   75 |   82.59   74 |   80.60   85  MOUNTAIN WEST
  75  Green Bay               =  82.69    3   3   86.09(  21)    0   2  |    0   2  |   82.79   75 |   82.85   74 |   81.95   79 |   81.19   83  HORIZON
  76  Richmond                =  82.65    5   2   71.51( 196)    0   0  |    0   0  |   82.58   76 |   82.61   76 |   83.07   71 |   85.20   57  A10
  77  Davidson                =  82.37    3   5   77.94(  81)    0   1  |    0   4  |   82.36   78 |   82.43   77 |   82.28   76 |   75.54  126  A10
  78  Illinois State          =  82.07    7   0   69.15( 235)    0   0  |    1   0  |   82.06   79 |   82.12   78 |   81.97   78 |   84.19   65  MVC
  79  Arkansas                =  82.02    7   0   63.20( 328)    0   0  |    0   0  |   82.47   77 |   80.98   84 |   82.03   77 |   84.03   66  SEC
  80  California Baptist      =  81.69    5   0   70.60( 210)    0   0  |    0   0  |   81.83   80 |   81.78   79 |   80.93   82 |   81.98   78  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
  81  Georgia Tech            =  81.45    5   2   68.76( 245)    0   0  |    1   1  |   81.41   81 |   81.47   80 |   81.60   80 |   84.44   62  ACC
  82  George Mason            =  81.30    4   4   78.44(  71)    0   1  |    0   1  |   81.33   82 |   81.33   81 |   81.11   81 |   80.13   89  A10
  83  Santa Clara             =  81.13    5   2   73.55( 162)    0   0  |    0   1  |   81.14   84 |   81.24   82 |   80.85   83 |   82.59   75  WCC
  84  Abilene Christian       =  81.09    4   1   69.62( 228)    0   1  |    0   1  |   81.19   83 |   81.17   83 |   80.54   86 |   79.02   95  UAC
  85  Murray State            =  80.74    3   4   79.64(  59)    0   0  |    0   1  |   80.80   85 |   80.70   86 |   80.54   85 |   78.24  101  MVC
  86  Marquette               =  80.69    5   2   70.57( 213)    0   1  |    0   1  |   80.64   86 |   80.84   85 |   80.61   84 |   83.11   70  BIG EAST
  87  Seton Hall              =  80.22    3   4   76.62( 100)    0   1  |    0   2  |   80.19   89 |   80.21   89 |   80.39   87 |   78.05  104  BIG EAST
  88  Temple                  =  80.16    5   1   75.04( 129)    0   0  |    0   0  |   80.25   87 |   80.09   91 |   79.94   88 |   81.60   81  AMERICAN
  89  Marshall                =  80.14    4   2   78.37(  73)    0   2  |    0   2  |   80.20   88 |   80.14   90 |   79.88   89 |   82.75   74  SUN BELT
  90  Tulane                  =  79.83    4   1   51.84( 363)    0   0  |    0   1  |   79.84   91 |   80.22   88 |   79.07   96 |   73.07  151  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
  91  Missouri State          =  79.63    5   2   70.24( 218)    0   1  |    0   1  |   79.86   90 |   79.61   92 |   78.70   99 |   78.98   96  CUSA
  92  Massachusetts           =  79.63    3   3   75.31( 123)    0   0  |    0   1  |   79.68   92 |   79.59   93 |   79.46   92 |   75.95  119  MAC
  93  Oregon State            =  79.54    3   4   76.98(  92)    0   1  |    0   1  |   79.55   94 |   79.56   94 |   79.47   91 |   77.49  108  PAC-12
  94  Saint Joseph's          =  79.53    3   1   76.38( 102)    0   0  |    0   0  |   79.54   95 |   79.54   96 |   79.50   90 |   82.01   77  A10
  95  Army                    =  79.51    4   1   73.86( 159)    0   0  |    0   0  |   79.65   93 |   79.56   95 |   78.80   98 |   78.13  102  PATRIOT
  96  Portland                =  79.43    3   2   77.44(  85)    0   0  |    0   1  |   79.46   96 |   79.53   97 |   79.12   95 |   78.06  103  WCC
  97  Stanford                =  79.37    4   3   78.35(  74)    0   1  |    0   1  |   78.96  100 |   80.35   87 |   79.35   93 |   84.91   58  ACC
  98  Monmouth                =  78.96    4   2   70.98( 202)    0   1  |    0   1  |   79.17   97 |   78.95   99 |   78.06  105 |   73.22  148  CAA
  99  Georgetown              =  78.81    4   3   67.18( 270)    0   0  |    0   1  |   79.13   98 |   78.05  104 |   78.88   97 |   76.28  115  BIG EAST
 100  Gonzaga                 =  78.81    4   4   74.68( 140)    0   0  |    0   1  |   78.68  102 |   78.84  100 |   79.29   94 |   78.91   97  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 101  Idaho                   =  78.68    2   1   76.07( 107)    0   0  |    0   0  |   78.53  103 |   79.04   98 |   78.64  100 |   79.22   93  BIG SKY
 102  Grand Canyon            =  78.60    5   2   75.10( 126)    0   0  |    1   0  |   78.73  101 |   78.59  102 |   78.08  104 |   80.23   88  MOUNTAIN WEST
 103  High Point              =  78.54    4   3   71.04( 201)    0   0  |    0   0  |   79.10   99 |   77.30  110 |   78.46  102 |   74.77  132  BIG SOUTH
 104  North Dakota State      =  78.48    1   5   80.88(  44)    0   0  |    0   1  |   78.50  104 |   78.41  103 |   78.56  101 |   75.56  125  SUMMIT
 105  Arizona                 =  78.41    5   2   78.68(  70)    0   2  |    0   2  |   78.47  105 |   78.60  101 |   77.80  107 |   83.85   68  BIG 12
 106  Purdue                  =  77.75    5   2   68.81( 244)    0   0  |    0   1  |   77.67  107 |   77.61  106 |   78.35  103 |   81.74   80  BIG TEN
 107  Fresno State            =  77.63    3   1   75.68( 116)    0   0  |    0   1  |   77.73  106 |   77.60  107 |   77.25  111 |   77.12  111  PAC-12
 108  Houston                 =  77.62    7   0   55.89( 359)    0   0  |    0   0  |   77.54  109 |   77.86  105 |   77.49  109 |   76.30  114  BIG 12
 109  UC Irvine               =  77.55    2   2   77.42(  87)    0   1  |    0   1  |   77.54  108 |   77.53  108 |   77.64  108 |   77.98  105  BIG WEST
 110  San Diego State         =  77.36    4   2   67.07( 271)    0   0  |    0   1  |   77.37  111 |   77.39  109 |   77.28  110 |   79.04   94  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 111  Southern Indiana        =  77.28    1   5   85.04(  23)    0   1  |    0   2  |   77.48  110 |   76.42  113 |   78.00  106 |   71.86  168  OVC
 112  DePaul                  =  76.77    7   1   62.05( 340)    0   1  |    0   1  |   76.86  114 |   76.85  111 |   76.26  113 |   76.88  112  BIG EAST
 113  San Francisco           =  76.72    5   1   69.04( 236)    0   0  |    0   1  |   76.91  113 |   76.35  115 |   76.57  112 |   77.89  107  WCC
 114  UC Santa Barbara        =  76.69    3   2   73.93( 157)    0   0  |    0   1  |   77.07  112 |   76.09  117 |   76.21  115 |   74.80  131  BIG WEST
 115  Belmont                 =  76.50    1   6   86.29(  19)    0   2  |    0   3  |   76.62  115 |   76.40  114 |   76.21  116 |   72.74  155  MVC
 116  Liberty                 =  76.18    2   2   76.74(  97)    0   0  |    0   1  |   76.56  116 |   75.46  121 |   75.88  120 |   74.66  133  CUSA
 117  Xavier                  =  76.16    4   3   73.87( 158)    0   0  |    0   0  |   76.29  118 |   76.31  116 |   75.28  124 |   74.03  142  BIG EAST
 118  Colorado State          =  76.03    4   3   65.53( 295)    0   0  |    0   1  |   75.87  121 |   76.46  112 |   75.93  119 |   75.83  121  PAC-12
 119  Northwestern            =  75.95    4   4   72.59( 184)    0   0  |    0   1  |   75.90  120 |   75.91  119 |   76.23  114 |   74.34  138  BIG TEN
 120  Florida Gulf Coast      =  75.93    3   3   78.08(  80)    0   1  |    0   2  |   76.31  117 |   75.30  124 |   75.47  123 |   73.75  144  ATLANTIC SUN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 121  Troy                    =  75.90    1   4   83.40(  27)    0   1  |    0   2  |   75.81  123 |   76.01  118 |   76.10  118 |   75.72  123  SUN BELT
 122  Coastal Carolina        =  75.88    2   3   82.07(  34)    0   0  |    0   2  |   75.98  119 |   75.84  120 |   75.50  122 |   75.05  129  SUN BELT
 123  Texas State             =  75.50    6   0   59.15( 350)    0   0  |    0   0  |   75.85  122 |   74.97  126 |   74.99  126 |   72.88  153  PAC-12
 124  George Washington       =  75.41    4   3   75.08( 127)    0   0  |    0   1  |   75.50  124 |   75.37  122 |   75.10  125 |   75.32  128  A10
 125  Texas A&M               =  75.37    6   0   56.23( 356)    0   0  |    0   0  |   75.21  125 |   75.32  123 |   76.11  117 |   85.35   55  SEC
 126  Memphis                 =  75.12    6   0   69.03( 239)    0   0  |    1   0  |   75.21  126 |   75.09  125 |   74.78  128 |   79.94   90  AMERICAN
 127  North Texas             =  74.99    3   1   64.96( 302)    0   0  |    0   0  |   74.86  129 |   74.84  130 |   75.77  121 |   78.84   99  AMERICAN
 128  South Dakota            =  74.84    4   1   63.38( 324)    0   0  |    0   0  |   74.82  130 |   74.96  127 |   74.71  130 |   76.54  113  SUMMIT
 129  Toledo                  =  74.83    4   3   75.26( 125)    0   2  |    0   2  |   74.89  128 |   74.92  128 |   74.38  133 |   75.46  127  MAC
 130  Sacramento State        =  74.80    4   1   64.13( 314)    0   0  |    0   0  |   75.11  127 |   74.16  135 |   74.68  131 |   71.50  173  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 131  UIC                     =  74.49    6   2   70.76( 206)    0   1  |    0   1  |   74.43  133 |   74.60  131 |   74.53  132 |   77.35  109  MVC
 132  Tulsa                   =  74.48    4   1   55.54( 360)    0   0  |    1   0  |   74.21  135 |   74.87  129 |   74.95  127 |   74.25  140  AMERICAN
 133  Northern Colorado       =  74.48    3   2   76.03( 108)    0   1  |    0   2  |   74.52  132 |   74.24  133 |   74.78  129 |   76.21  116  BIG SKY
 134  Washington State        =  74.36    2   4   86.30(  18)    0   1  |    0   3  |   74.65  131 |   74.08  136 |   73.63  142 |   72.12  163  PAC-12
 135  Jacksonville            =  74.26    1   3   79.61(  60)    0   0  |    0   1  |   74.31  134 |   74.27  132 |   74.06  136 |   72.33  159  ATLANTIC SUN
 136  App State               =  74.13    3   2   75.69( 115)    0   0  |    0   0  |   74.18  136 |   74.22  134 |   73.73  141 |   74.39  137  SUN BELT
 137  Idaho State             =  74.04    4   3   74.72( 137)    0   0  |    0   1  |   74.02  138 |   74.06  137 |   74.12  135 |   75.82  122  BIG SKY
 138  Youngstown State        =  73.97    1   3   72.24( 187)    0   0  |    0   1  |   74.06  137 |   74.06  138 |   73.39  148 |   67.79  215  HORIZON
 139  Ball State              =  73.89    1   5   83.55(  26)    0   2  |    0   2  |   73.96  140 |   73.61  143 |   74.15  134 |   74.87  130  MAC
 140  Dayton                  =  73.84    3   2   72.23( 188)    0   0  |    0   0  |   73.85  141 |   73.78  140 |   73.93  138 |   73.17  149  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 141  Cincinnati              =  73.80    4   3   69.64( 227)    0   0  |    0   0  |   73.80  142 |   73.81  139 |   73.80  140 |   76.10  117  BIG 12
 142  UMBC                    =  73.75    3   3   67.89( 260)    0   0  |    0   0  |   73.98  139 |   73.39  147 |   73.47  147 |   68.30  209  AM. EAST
 143  Eastern Washington      =  73.65    2   2   78.89(  69)    0   0  |    0   0  |   73.76  143 |   73.46  146 |   73.53  145 |   71.89  166  BIG SKY
 144  Wake Forest             =  73.62    5   2   57.97( 353)    0   0  |    0   0  |   73.58  145 |   73.63  142 |   73.82  139 |   71.19  178  ACC
 145  Pepperdine              =  73.60    2   4   74.78( 136)    0   0  |    0   0  |   73.65  144 |   73.53  145 |   73.52  146 |   70.91  181  WCC
 146  Middle Tennessee        =  73.60    4   3   79.48(  62)    0   1  |    0   1  |   73.54  147 |   73.54  144 |   73.95  137 |   77.92  106  CUSA
 147  SMU                     =  73.58    7   2   63.74( 321)    0   0  |    0   0  |   73.57  146 |   73.75  141 |   73.32  150 |   73.96  143  ACC
 148  New Mexico              =  73.13    2   4   75.49( 122)    0   0  |    0   2  |   73.02  151 |   73.11  149 |   73.62  143 |   71.78  170  MOUNTAIN WEST
 149  UCF                     =  73.11    7   2   64.01( 316)    0   0  |    0   1  |   73.09  148 |   73.13  148 |   73.14  152 |   77.27  110  BIG 12
 150  Ohio                    =  73.09    3   1   73.37( 170)    0   0  |    0   1  |   73.08  149 |   73.11  150 |   73.08  153 |   76.01  118  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 151  Binghamton              =  73.07    5   3   74.34( 147)    0   0  |    0   0  |   73.04  150 |   72.97  151 |   73.38  149 |   75.64  124  AM. EAST
 152  UTSA                    =  72.88    3   3   72.58( 185)    0   0  |    0   0  |   72.88  152 |   72.82  153 |   73.01  154 |   74.64  134  AMERICAN
 153  Eastern Kentucky        =  72.83    4   2   65.29( 297)    0   0  |    0   0  |   72.73  154 |   72.83  152 |   73.21  151 |   73.67  145  UAC
 154  St. Thomas              =  72.72    2   2   70.67( 207)    0   0  |    0   0  |   72.85  153 |   72.28  162 |   72.93  155 |   69.49  192  SUMMIT
 155  Lehigh                  =  72.52    2   4   74.95( 132)    0   1  |    0   1  |   72.70  155 |   72.56  156 |   71.69  168 |   67.80  214  PATRIOT
 156  San Diego               =  72.44    5   2   68.82( 242)    0   0  |    0   1  |   72.49  156 |   72.50  157 |   72.11  160 |   72.03  165  WCC
 157  La Salle                =  72.43    3   3   79.85(  57)    0   0  |    0   1  |   72.38  158 |   72.37  159 |   72.74  157 |   75.94  120  A10
 158  Arkansas State          =  72.40    2   4   70.37( 215)    0   0  |    0   0  |   72.15  162 |   72.36  160 |   73.58  144 |   72.55  157  SUN BELT
 159  East Tennessee State    =  72.35    6   1   63.15( 329)    0   0  |    0   1  |   72.40  157 |   72.46  158 |   71.95  166 |   73.39  147  SOCON
 160  UC Davis                =  72.34    2   4   75.68( 117)    0   0  |    0   0  |   72.25  159 |   72.71  154 |   72.09  161 |   71.24  177  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 161  UC San Diego            =  72.26    2   2   73.50( 165)    0   1  |    0   1  |   72.18  160 |   72.59  155 |   72.03  163 |   74.45  135  BIG WEST
 162  Providence              =  72.26    3   4   67.98( 259)    0   1  |    0   1  |   72.16  161 |   72.22  163 |   72.78  156 |   69.22  196  BIG EAST
 163  Southern Miss           =  72.13    4   2   65.03( 301)    0   0  |    0   1  |   72.04  163 |   72.33  161 |   72.13  159 |   72.78  154  SUN BELT
 164  Charleston              =  72.13    3   2   72.62( 183)    0   1  |    0   2  |   72.03  164 |   72.07  164 |   72.66  158 |   78.85   98  CAA
 165  Towson                  =  71.79    3   3   75.83( 112)    0   1  |    0   1  |   71.88  165 |   71.79  166 |   71.40  170 |   69.45  193  CAA
 166  Vermont                 =  71.63    5   2   68.49( 249)    0   0  |    0   1  |   71.61  167 |   71.47  169 |   72.05  162 |   78.80  100  AM. EAST
 167  Howard                  =  71.58    2   6   76.48( 101)    0   0  |    0   0  |   71.65  166 |   71.61  168 |   71.23  174 |   68.44  204  MEAC
 168  Boston College          =  71.47    5   2   64.55( 309)    0   0  |    0   1  |   71.37  171 |   71.44  171 |   71.99  165 |   71.41  175  ACC
 169  Elon                    =  71.47    3   2   70.00( 220)    0   0  |    0   0  |   71.52  168 |   71.45  170 |   71.31  171 |   70.05  185  CAA
 170  Drexel                  =  71.39    3   3   71.29( 198)    0   0  |    0   1  |   71.40  170 |   71.42  172 |   71.28  172 |   70.60  182  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 171  Austin Peay             =  71.38    1   2   69.03( 238)    0   0  |    0   0  |   71.40  169 |   71.41  173 |   71.26  173 |   68.65  202  UAC
 172  Hawai'i                 =  71.36    1   5   81.83(  36)    0   0  |    0   2  |   71.30  173 |   71.25  175 |   71.80  167 |   71.07  180  MOUNTAIN WEST
 173  Bowling Green           =  71.33    3   1   62.52( 337)    0   0  |    0   0  |   71.35  172 |   71.36  174 |   71.18  175 |   71.45  174  MAC
 174  Western Illinois        =  71.22    4   1   64.08( 315)    0   1  |    0   1  |   70.79  177 |   71.78  167 |   72.00  164 |   79.61   92  OVC
 175  Radford                 =  70.99    2   3   81.52(  40)    0   1  |    0   2  |   71.07  175 |   70.99  176 |   70.70  178 |   70.00  187  BIG SOUTH
 176  Bryant                  =  70.94    5   1   65.71( 291)    0   0  |    0   0  |   70.66  182 |   72.01  165 |   70.17  186 |   73.15  150  AM. EAST
 177  Sam Houston             =  70.82    2   2   74.06( 153)    0   0  |    0   0  |   70.70  179 |   70.68  179 |   71.56  169 |   72.19  162  CUSA
 178  Fairleigh Dickinson     =  70.80    3   4   95.77(   5)    0   4  |    0   4  |   71.11  174 |   70.43  183 |   70.14  187 |   74.04  141  NEC
 179  Central Arkansas        =  70.76    1   3   67.53( 267)    0   1  |    0   1  |   70.76  178 |   70.76  178 |   70.74  177 |   67.47  216  UAC
 180  Boise State             =  70.74    3   2   62.90( 333)    0   0  |    0   0  |   70.67  181 |   70.76  177 |   70.99  176 |   72.07  164  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 181  Maine                   =  70.67    4   2   68.42( 250)    0   0  |    0   1  |   70.68  180 |   70.66  180 |   70.62  181 |   74.34  139  AM. EAST
 182  VCU                     =  70.58    3   2   56.03( 358)    0   0  |    0   1  |   70.80  176 |   70.25  185 |   70.28  185 |   66.29  230  A10
 183  Holy Cross              =  70.47    3   4   75.63( 118)    0   0  |    0   2  |   70.45  183 |   70.57  181 |   70.38  184 |   72.68  156  PATRIOT
 184  Chattanooga             =  70.44    4   3   67.65( 266)    0   0  |    0   1  |   70.37  185 |   70.48  182 |   70.68  179 |   69.37  194  SOCON
 185  Longwood                =  70.42    2   2   79.41(  63)    0   0  |    0   0  |   70.39  184 |   70.41  184 |   70.59  182 |   73.05  152  BIG SOUTH
 186  William & Mary          =  70.04    3   2   74.42( 146)    0   0  |    0   1  |   70.08  186 |   69.90  186 |   70.11  188 |   72.31  160  CAA
 187  Charlotte               =  69.89    2   3   76.62(  99)    0   0  |    0   1  |   69.86  187 |   69.88  187 |   70.08  189 |   72.55  158  AMERICAN
 188  Georgia Southern        =  69.75    1   5   68.38( 252)    0   0  |    0   0  |   69.65  189 |   69.50  190 |   70.63  180 |   68.11  211  SUN BELT
 189  Stony Brook             =  69.62    4   1   63.29( 326)    0   0  |    0   0  |   69.70  188 |   69.76  188 |   69.04  196 |   69.58  190  CAA
 190  Penn State              =  69.50    1   5   75.56( 120)    0   0  |    0   1  |   69.35  194 |   69.37  193 |   70.42  183 |   71.57  172  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 191  Northern Iowa           =  69.42    1   6   80.49(  49)    0   1  |    0   2  |   69.43  192 |   69.42  192 |   69.37  193 |   68.98  199  MVC
 192  Pacific                 =  69.39    1   4   81.71(  38)    0   1  |    0   1  |   69.56  190 |   69.13  196 |   69.17  195 |   68.66  201  WCC
 193  Florida Atlantic        =  69.38    2   4   83.03(  29)    0   1  |    0   3  |   69.50  191 |   69.47  191 |   68.70  201 |   68.35  208  AMERICAN
 194  UAB                     =  69.35    1   3   74.66( 141)    0   0  |    0   1  |   69.36  193 |   69.34  194 |   69.27  194 |   68.09  212  AMERICAN
 195  Southern Utah           =  69.29    1   3   73.31( 171)    0   0  |    0   0  |   69.31  195 |   69.55  189 |   68.73  200 |   66.02  233  BIG SKY
 196  Air Force               =  69.20    2   5   67.33( 268)    0   0  |    0   1  |   69.23  196 |   69.27  195 |   68.91  197 |   63.71  261  MOUNTAIN WEST
 197  Purdue Fort Wayne       =  69.14    2   3   71.58( 195)    0   0  |    0   0  |   69.02  198 |   69.05  197 |   69.87  190 |   71.26  176  HORIZON
 198  Western Michigan        =  68.77    3   3   68.59( 248)    0   0  |    0   0  |   68.84  199 |   68.20  202 |   69.52  191 |   66.50  226  MAC
 199  UT Arlington            =  68.72    2   3   68.41( 251)    0   1  |    0   1  |   69.14  197 |   67.40  211 |   69.40  192 |   65.17  245  UAC
 200  Bradley                 =  68.63    2   4   72.85( 177)    0   0  |    0   1  |   68.72  200 |   68.65  199 |   68.17  206 |   68.36  207  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 201  Robert Morris           =  68.57    4   3   67.78( 264)    0   0  |    0   1  |   68.46  201 |   68.66  198 |   68.85  199 |   70.01  186  HORIZON
 202  New Mexico State        =  68.28    3   3   70.36( 216)    0   0  |    0   0  |   68.44  202 |   68.27  201 |   67.60  210 |   65.38  241  CUSA
 203  McNeese                 =  68.23    1   5   78.28(  77)    0   1  |    0   1  |   68.12  205 |   68.13  203 |   68.90  198 |   71.18  179  SOUTHLAND
 204  Navy                    =  68.15    3   4   75.08( 128)    0   1  |    0   1  |   68.18  203 |   68.29  200 |   67.75  209 |   71.84  169  PATRIOT
 205  Old Dominion            =  68.13    3   4   70.32( 217)    0   0  |    0   1  |   68.08  206 |   67.96  206 |   68.63  202 |   71.87  167  SUN BELT
 206  Furman                  =  68.06    2   4   66.19( 283)    0   0  |    0   0  |   68.17  204 |   67.72  208 |   68.26  204 |   61.08  288  SOCON
 207  Cleveland State         =  67.95    3   4   69.50( 230)    0   0  |    0   0  |   67.85  207 |   68.04  204 |   68.23  205 |   69.52  191  HORIZON
 208  Duquesne                =  67.91    6   1   62.69( 334)    0   1  |    0   1  |   67.84  208 |   68.03  205 |   67.96  207 |   74.44  136  A10
 209  Utah Valley             =  67.72    1   3   79.05(  66)    0   0  |    0   1  |   67.74  209 |   67.79  207 |   67.47  211 |   68.25  210  BIG WEST
 210  Quinnipiac              =  67.71    2   4   66.53( 277)    0   0  |    0   1  |   67.54  210 |   67.70  209 |   68.50  203 |   68.50  203  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 211  Saint Louis             =  67.28    3   4   68.88( 241)    0   0  |    0   0  |   67.26  212 |   67.43  210 |   67.08  215 |   67.03  218  A10
 212  North Florida           =  67.28    3   2   73.72( 160)    0   0  |    0   0  |   67.40  211 |   67.36  212 |   66.59  220 |   68.38  205  ATLANTIC SUN
 213  Iona                    =  67.18    3   3   68.82( 243)    0   1  |    0   1  |   67.24  213 |   67.25  213 |   66.84  217 |   64.54  251  METRO
 214  Tarleton State          =  67.06    2   3   77.21(  89)    0   2  |    0   2  |   67.07  214 |   67.09  214 |   66.99  216 |   67.31  217  UAC
 215  Brown                   =  67.00    4   4   66.13( 286)    0   0  |    0   0  |   66.87  215 |   66.83  217 |   67.89  208 |   69.27  195  IVY
 216  Eastern Michigan        =  66.91    0   6   80.56(  47)    0   1  |    0   2  |   66.87  216 |   66.80  219 |   67.28  213 |   63.85  259  MAC
 217  St. Bonaventure         =  66.88    4   1   64.50( 310)    0   0  |    0   0  |   66.83  218 |   66.83  218 |   67.20  214 |   71.64  171  A10
 218  North Alabama           =  66.81    2   3   90.28(  12)    0   1  |    0   3  |   66.85  217 |   66.86  216 |   66.54  221 |   69.05  197  UAC
 219  Southern Illinois       =  66.72    3   2   68.18( 255)    0   0  |    0   1  |   66.79  219 |   66.50  221 |   66.83  218 |   66.97  219  MVC
 220  East Carolina           =  66.55    2   3   70.81( 204)    0   0  |    0   0  |   66.16  223 |   66.96  215 |   67.42  212 |   70.38  184  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 221  East Texas A&M          =  66.52    2   4   75.56( 119)    0   1  |    0   1  |   66.59  220 |   66.50  220 |   66.25  222 |   63.63  263  SOUTHLAND
 222  Akron                   =  66.34    2   5   74.71( 139)    0   0  |    0   1  |   66.37  221 |   66.37  222 |   66.16  223 |   62.51  279  MAC
 223  Northern Arizona        =  66.21    0   4   89.13(  15)    0   1  |    0   2  |   66.33  222 |   66.22  223 |   65.69  226 |   62.71  277  BIG SKY
 224  Milwaukee               =  66.10    3   5   72.65( 182)    0   0  |    0   1  |   66.13  224 |   66.08  224 |   66.02  224 |   64.06  258  HORIZON
 225  Florida International   =  66.09    1   3   78.29(  76)    0   0  |    0   1  |   66.00  225 |   65.99  226 |   66.71  219 |   68.99  198  CUSA
 226  North Carolina A&T      =  65.82    0   4   81.52(  41)    0   1  |    0   1  |   65.94  226 |   65.69  228 |   65.56  228 |   62.06  283  CAA
 227  Hofstra                 =  65.61    1   3   76.08( 106)    0   0  |    0   0  |   65.65  227 |   65.64  229 |   65.38  230 |   63.25  270  CAA
 228  Drake                   =  65.59    2   4   70.63( 209)    0   0  |    0   0  |   65.48  229 |   65.92  227 |   65.45  229 |   65.21  244  MVC
 229  Siena                   =  65.49    4   4   67.75( 265)    0   0  |    0   0  |   65.54  228 |   65.52  231 |   65.19  234 |   65.81  235  METRO
 230  Kent State              =  65.33    1   4   71.79( 192)    0   0  |    0   1  |   64.91  235 |   66.05  225 |   65.77  225 |   68.04  213  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 231  Louisiana               =  65.20    3   3   68.06( 258)    0   0  |    0   0  |   65.26  231 |   65.25  232 |   64.87  240 |   62.91  274  SUN BELT
 232  Lindenwood              =  65.20    1   8   72.75( 180)    0   1  |    0   1  |   64.95  234 |   65.53  230 |   65.67  227 |   64.39  255  OVC
 233  Oakland                 =  65.19    2   4   81.85(  35)    0   1  |    0   1  |   65.19  232 |   65.13  233 |   65.34  231 |   66.40  228  HORIZON
 234  Kansas City             =  65.13    2   5   73.93( 156)    0   1  |    0   1  |   65.27  230 |   65.03  235 |   64.76  241 |   63.59  264  SUMMIT
 235  New Hampshire           =  64.99    4   3   60.15( 347)    0   0  |    0   0  |   64.98  233 |   64.92  237 |   65.16  236 |   62.51  280  AM. EAST
 236  UTEP                    =  64.88    5   1   58.00( 352)    0   0  |    0   0  |   64.83  236 |   64.84  239 |   65.20  233 |   66.82  221  MOUNTAIN WEST
 237  NJIT                    =  64.82    6   2   60.13( 348)    0   0  |    0   0  |   64.76  237 |   64.90  238 |   64.96  239 |   70.47  183  AM. EAST
 238  Southern                =  64.62    0   6   99.50(   3)    0   3  |    0   4  |   64.29  242 |   65.03  234 |   65.27  232 |   66.31  229  SWAC
 239  Norfolk State           =  64.61    3   2   71.64( 194)    0   1  |    0   1  |   64.38  240 |   64.94  236 |   65.00  238 |   72.30  161  MEAC
 240  Nicholls                =  64.53    1   5   74.06( 154)    0   0  |    0   1  |   64.56  238 |   64.60  241 |   64.28  246 |   60.13  294  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 241  IU Indianapolis         =  64.44    3   3   68.10( 257)    0   0  |    0   0  |   64.43  239 |   64.47  242 |   64.41  245 |   66.66  225  HORIZON
 242  Loyola Chicago          =  64.43    2   5   72.31( 186)    0   0  |    0   0  |   64.29  241 |   64.42  243 |   65.06  237 |   66.47  227  A10
 243  Alabama A&M             =  64.31    1   4   82.39(  32)    0   0  |    0   2  |   64.15  246 |   64.22  245 |   65.18  235 |   65.76  237  SWAC
 244  Jacksonville State      =  64.28    1   2   64.40( 312)    0   0  |    0   0  |   64.22  243 |   64.25  244 |   64.63  242 |   64.57  250  CUSA
 245  Yale                    =  64.16    3   2   60.76( 345)    0   0  |    0   0  |   64.16  245 |   64.20  246 |   64.04  248 |   63.15  271  IVY
 246  Seattle U               =  64.14    4   3   65.73( 290)    0   1  |    0   1  |   63.97  247 |   64.81  240 |   63.60  255 |   62.99  273  WCC
 247  Detroit Mercy           =  64.01    3   3   68.19( 254)    0   2  |    0   2  |   64.17  244 |   63.96  247 |   63.44  259 |   61.73  284  HORIZON
 248  Montana                 =  63.86    0   4   84.64(  24)    0   0  |    0   1  |   63.84  249 |   63.89  249 |   63.91  249 |   61.72  285  BIG SKY
 249  Western Kentucky        =  63.83    1   2   72.68( 181)    0   1  |    0   1  |   63.94  248 |   63.93  248 |   63.17  264 |   63.07  272  CUSA
 250  Saint Mary's            =  63.76    1   5   72.89( 176)    0   0  |    0   0  |   63.58  251 |   63.72  250 |   64.62  243 |   66.14  231  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 251  Stephen F. Austin       =  63.73    0   3   76.10( 105)    0   0  |    0   0  |   63.55  253 |   63.72  252 |   64.54  244 |   66.79  222  SOUTHLAND
 252  Wichita State           =  63.71    2   4   74.89( 133)    0   0  |    0   1  |   63.71  250 |   63.72  251 |   63.68  252 |   65.79  236  AMERICAN
 253  Indiana State           =  63.54    4   3   64.58( 307)    0   0  |    0   0  |   63.58  252 |   63.49  255 |   63.46  258 |   64.67  249  MVC
 254  UT Rio Grande Valley    =  63.51    0   5   81.58(  39)    0   0  |    0   0  |   63.49  255 |   63.49  256 |   63.61  254 |   63.77  260  SOUTHLAND
 255  SIU Edwardsville        =  63.49    2   3   65.82( 289)    0   0  |    0   0  |   63.53  254 |   63.52  254 |   63.27  262 |   63.47  266  OVC
 256  Delaware                =  63.47    2   4   75.97( 110)    0   0  |    0   1  |   63.37  258 |   63.60  253 |   63.64  253 |   65.04  246  CUSA
 257  Lamar                   =  63.45    0   5   77.52(  83)    0   0  |    0   1  |   63.37  257 |   63.19  262 |   64.24  247 |   63.54  265  SOUTHLAND
 258  Morehead State          =  63.39    0   6   79.09(  65)    0   2  |    0   2  |   63.38  256 |   63.40  258 |   63.37  260 |   60.09  295  OVC
 259  UAlbany                 =  63.35    5   2   64.66( 306)    0   0  |    0   1  |   63.28  259 |   63.32  259 |   63.75  251 |   73.43  146  AM. EAST
 260  Oral Roberts            =  63.31    1   5   88.62(  16)    0   2  |    0   3  |   63.11  262 |   63.47  257 |   63.87  250 |   64.73  248  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 261  Little Rock             =  63.26    1   5   76.70(  98)    0   0  |    0   1  |   63.27  260 |   63.12  263 |   63.48  257 |   64.34  256  UAC
 262  Manhattan               =  63.18    2   3   65.89( 288)    0   0  |    0   0  |   63.19  261 |   63.25  260 |   63.01  265 |   63.30  268  METRO
 263  UNC Wilmington          =  63.03    2   2   57.29( 354)    0   0  |    0   0  |   63.07  263 |   63.24  261 |   62.47  271 |   57.47  311  CAA
 264  Dartmouth               =  62.85    3   1   62.33( 339)    0   0  |    0   0  |   62.92  264 |   62.96  264 |   62.31  272 |   64.19  257  IVY
 265  Stetson                 =  62.80    1   6   80.43(  52)    0   1  |    0   3  |   62.70  265 |   62.64  266 |   63.49  256 |   65.35  242  ATLANTIC SUN
 266  Nevada                  =  62.70    0   5   74.42( 145)    0   0  |    0   0  |   62.68  266 |   62.63  267 |   62.94  268 |   61.33  287  MOUNTAIN WEST
 267  UL Monroe               =  62.69    0   5   70.94( 203)    0   0  |    0   1  |   62.59  268 |   62.61  268 |   63.23  263 |   62.13  281  SUN BELT
 268  Wyoming                 =  62.67    2   4   79.01(  67)    0   0  |    0   2  |   62.58  269 |   62.54  269 |   63.29  261 |   69.81  188  MOUNTAIN WEST
 269  Northeastern            =  62.63    2   4   67.23( 269)    0   0  |    0   0  |   62.64  267 |   62.78  265 |   62.31  273 |   61.05  289  CAA
 270  Tennessee Tech          =  62.31    2   4   72.89( 175)    0   0  |    0   1  |   62.23  271 |   62.14  271 |   63.00  267 |   65.87  234  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 271  Buffalo                 =  62.25    3   3   69.54( 229)    0   0  |    0   1  |   62.26  270 |   62.19  270 |   62.30  274 |   64.45  253  MAC
 272  South Alabama           =  62.20    1   5   71.24( 199)    0   0  |    0   0  |   62.06  272 |   62.08  272 |   63.01  266 |   65.58  239  SUN BELT
 273  Loyola Maryland         =  62.03    1   4   64.82( 303)    0   0  |    0   0  |   62.04  273 |   62.03  274 |   61.98  277 |   58.13  307  PATRIOT
 274  Cal State Fullerton     =  61.97    2   3   68.66( 247)    0   0  |    0   0  |   61.83  277 |   61.85  277 |   62.79  269 |   66.79  223  BIG WEST
 275  Marist                  =  61.96    1   6   70.24( 219)    0   0  |    0   0  |   62.01  274 |   62.04  273 |   61.61  280 |   57.67  309  METRO
 276  Bucknell                =  61.95    2   5   62.99( 332)    0   0  |    0   1  |   61.94  275 |   61.92  275 |   62.06  276 |   58.54  305  PATRIOT
 277  San José State          =  61.81    2   4   85.31(  22)    0   2  |    0   3  |   61.94  276 |   61.87  276 |   61.14  284 |   60.62  292  MOUNTAIN WEST
 278  Mercer                  =  61.64    4   2   63.82( 320)    0   0  |    0   1  |   61.54  279 |   61.71  278 |   61.93  279 |   66.91  220  SOCON
 279  West Georgia            =  61.60    4   1   56.05( 357)    0   0  |    0   1  |   61.41  282 |   61.67  279 |   62.28  275 |   68.88  200  UAC
 280  Northwestern State      =  61.52    1   4   91.10(  10)    0   1  |    0   2  |   61.49  281 |   61.35  282 |   61.95  278 |   66.76  224  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 281  Coppin State            =  61.48    1   4   75.86( 111)    0   2  |    0   2  |   61.56  278 |   61.47  280 |   61.13  285 |   59.98  297  MEAC
 282  Southeast Missouri Stat =  61.41    2   6   75.27( 124)    0   1  |    0   1  |   61.49  280 |   60.63  288 |   62.52  270 |   64.88  247  OVC
 283  Weber State             =  61.34    2   3   63.21( 327)    0   0  |    0   0  |   61.25  284 |   61.43  281 |   61.51  281 |   63.29  269  BIG SKY
 284  Winthrop                =  61.30    1   4   80.45(  51)    0   0  |    0   1  |   61.32  283 |   61.29  284 |   61.25  283 |   59.09  302  BIG SOUTH
 285  Fordham                 =  61.00    3   3   63.91( 318)    0   1  |    0   1  |   60.99  286 |   61.01  285 |   61.06  286 |   64.54  252  A10
 286  Cal State Northridge    =  60.98    1   2   74.82( 134)    0   0  |    0   0  |   60.92  287 |   60.93  286 |   61.32  282 |   65.40  240  BIG WEST
 287  Incarnate Word          =  60.90    1   5   75.69( 114)    0   0  |    0   0  |   61.05  285 |   60.56  289 |   60.89  287 |   63.40  267  SOUTHLAND
 288  Samford                 =  60.84    1   5   84.07(  25)    0   0  |    0   2  |   60.86  288 |   60.86  287 |   60.76  289 |   62.06  282  SOCON
 289  Northern Kentucky       =  60.55    1   5   78.31(  75)    0   2  |    0   2  |   60.25  290 |   61.29  283 |   60.49  291 |   65.72  238  HORIZON
 290  Northern Illinois       =  60.50    2   3   70.64( 208)    0   0  |    0   0  |   60.54  289 |   60.51  290 |   60.31  292 |   62.88  275  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 291  Grambling               =  60.21    1   5   76.81(  96)    0   0  |    0   0  |   60.12  291 |   60.21  294 |   60.57  290 |   59.39  300  SWAC
 292  Utah State              =  60.07    1   5   86.20(  20)    0   2  |    0   3  |   59.92  294 |   60.40  291 |   60.05  294 |   61.51  286  PAC-12
 293  Sacred Heart            =  60.06    0   6   72.80( 178)    0   1  |    0   1  |   60.07  293 |   60.04  295 |   60.01  295 |   53.65  337  METRO
 294  Campbell                =  60.02    1   7   69.88( 224)    0   0  |    0   1  |   59.90  295 |   59.91  296 |   60.76  288 |   60.14  293  CAA
 295  Omaha                   =  60.00    2   3   73.43( 168)    0   0  |    0   0  |   60.11  292 |   60.25  293 |   59.09  306 |   57.76  308  SUMMIT
 296  Utah Tech               =  59.86    1   4   73.09( 174)    0   0  |    0   0  |   59.88  296 |   59.73  298 |   59.99  296 |   62.66  278  BIG SKY
 297  Portland State          =  59.79    0   7   72.22( 189)    0   0  |    0   0  |   59.81  297 |   59.83  297 |   59.63  300 |   54.10  335  BIG SKY
 298  Lipscomb                =  59.55    1   4   74.98( 130)    0   1  |    0   2  |   59.38  302 |   59.57  300 |   60.24  293 |   59.95  298  ATLANTIC SUN
 299  Eastern Illinois        =  59.50    1   7   74.23( 151)    0   1  |    0   1  |   59.54  299 |   59.58  299 |   59.21  305 |   55.91  325  OVC
 300  Cornell                 =  59.49    3   3   64.48( 311)    0   1  |    0   1  |   59.37  303 |   59.55  301 |   59.91  297 |   63.64  262  IVY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 301  Cal State Bakersfield   =  59.49    0   3   80.23(  53)    0   1  |    0   1  |   59.59  298 |   59.25  304 |   59.51  303 |   56.95  315  BIG WEST
 302  Long Island University  =  59.42    1   6   76.81(  95)    0   0  |    0   0  |   59.46  300 |   59.28  303 |   59.54  302 |   58.58  304  NEC
 303  Jackson State           =  59.38    0   5   79.51(  61)    0   0  |    0   1  |   59.36  304 |   59.37  302 |   59.48  304 |   55.88  326  SWAC
 304  Canisius                =  59.27    2   5   69.97( 221)    0   0  |    0   0  |   59.44  301 |   59.20  306 |   58.67  310 |   56.67  319  METRO
 305  UNC Greensboro          =  59.22    3   2   52.97( 361)    0   0  |    0   1  |   59.15  305 |   59.20  305 |   59.54  301 |   60.73  291  SOCON
 306  UC Riverside            =  58.94    0   5   74.23( 150)    0   0  |    0   0  |   58.77  306 |   58.87  307 |   59.80  299 |   61.04  290  BIG WEST
 307  Central Michigan        =  58.72    0   6   92.59(   8)    0   3  |    0   4  |   58.54  311 |   58.50  310 |   59.91  298 |   68.36  206  MAC
 308  Hampton                 =  58.72    0   5   74.27( 149)    0   0  |    0   0  |   58.19  314 |   60.36  292 |   57.93  317 |   56.79  317  CAA
 309  Wofford                 =  58.69    2   4   71.85( 191)    0   0  |    0   1  |   58.69  309 |   58.63  309 |   58.82  308 |   64.43  254  SOCON
 310  Western Carolina        =  58.67    3   1   59.51( 349)    0   0  |    0   0  |   58.75  307 |   58.76  308 |   58.16  314 |   59.14  301  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 311  Arkansas-Pine Bluff     =  58.48    1   5   75.55( 121)    0   0  |    0   0  |   58.62  310 |   58.29  313 |   58.25  312 |   56.98  314  SWAC
 312  Lafayette               =  58.46    1   5   66.74( 275)    0   0  |    0   1  |   58.74  308 |   57.64  317 |   58.77  309 |   56.27  322  PATRIOT
 313  Mercyhurst              =  58.29    1   6   68.70( 246)    0   1  |    0   1  |   58.35  312 |   58.36  312 |   57.94  316 |   53.19  340  NEC
 314  Kennesaw State          =  58.14    2   3   69.72( 226)    0   0  |    0   1  |   57.82  316 |   58.45  311 |   58.92  307 |   65.27  243  CUSA
 315  Boston University       =  58.10    1   5   63.02( 331)    0   0  |    0   0  |   58.04  315 |   58.02  315 |   58.50  311 |   56.77  318  PATRIOT
 316  Bethune-Cookman         =  58.09    2   4   66.31( 280)    0   0  |    0   1  |   58.19  313 |   58.22  314 |   57.46  319 |   54.49  334  SWAC
 317  UT Martin               =  57.85    2   5   80.50(  48)    0   0  |    0   3  |   57.75  317 |   57.95  316 |   58.09  315 |   66.09  232  OVC
 318  Georgia State           =  57.68    0   6   64.38( 313)    0   0  |    0   0  |   57.60  319 |   57.61  318 |   58.16  313 |   56.87  316  SUN BELT
 319  South Carolina Upstate  =  57.59    3   3   65.58( 292)    0   0  |    0   1  |   57.70  318 |   57.54  319 |   57.24  321 |   59.40  299  BIG SOUTH
 320  Denver                  =  57.33    1   5   71.73( 193)    0   1  |    0   1  |   57.27  322 |   57.39  321 |   57.47  318 |   60.02  296  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 321  Wright State            =  57.31    0   6   71.30( 197)    0   1  |    0   1  |   57.35  320 |   57.33  323 |   57.10  323 |   55.52  329  HORIZON
 322  Rider                   =  57.30    2   4   66.33( 279)    0   0  |    0   0  |   57.32  321 |   57.34  322 |   57.11  322 |   57.44  312  METRO
 323  Maryland Eastern Shore  =  57.08    0   6   86.43(  17)    0   0  |    0   2  |   56.97  324 |   57.19  324 |   57.37  320 |   62.76  276  MEAC
 324  Texas A&M-Corpus Christ =  57.03    1   3   80.21(  54)    0   1  |    0   1  |   56.85  325 |   57.46  320 |   57.02  324 |   55.78  327  SOUTHLAND
 325  Queens University       =  56.75    1   3   83.36(  28)    0   1  |    0   2  |   56.75  326 |   56.81  325 |   56.67  326 |   57.21  313  ATLANTIC SUN
 326  Long Beach State        =  56.72    0   4   79.69(  58)    0   0  |    0   1  |   56.73  327 |   56.62  326 |   56.85  325 |   54.93  332  BIG WEST
 327  Tennessee State         =  56.64    1   5   68.12( 256)    0   1  |    0   1  |   57.01  323 |   55.87  331 |   56.53  327 |   52.98  341  OVC
 328  Cal Poly                =  56.19    1   3   89.53(  13)    0   2  |    0   2  |   56.26  328 |   56.17  327 |   55.98  330 |   58.28  306  BIG WEST
 329  American University     =  56.06    0   6   67.88( 261)    0   0  |    0   0  |   56.03  329 |   56.12  328 |   56.06  329 |   52.56  344  PATRIOT
 330  Alabama State           =  56.04    0   5   75.75( 113)    0   0  |    0   1  |   55.98  330 |   55.97  329 |   56.46  328 |   56.22  323  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 331  Evansville              =  55.57    1   6   69.37( 233)    0   1  |    0   1  |   55.32  331 |   55.95  330 |   55.93  331 |   58.85  303  MVC
 332  Valparaiso              =  55.12    0   6   73.46( 167)    0   1  |    0   1  |   55.19  332 |   55.17  333 |   54.71  334 |   45.64  357  MVC
 333  SE Louisiana            =  54.89    1   5   99.51(   2)    0   3  |    0   4  |   54.80  333 |   54.87  334 |   55.31  333 |   56.34  321  SOUTHLAND
 334  Saint Peter's           =  54.68    1   6   74.14( 152)    0   0  |    0   1  |   54.49  334 |   55.19  332 |   54.58  335 |   53.47  338  METRO
 335  Merrimack               =  54.35    0   7   73.18( 173)    0   0  |    0   0  |   54.17  335 |   54.22  335 |   55.38  332 |   57.52  310  METRO
 336  New Haven               =  54.04    1   4   74.63( 142)    0   1  |    0   2  |   54.09  336 |   54.09  336 |   53.72  338 |   52.86  342  NEC
 337  Houston Christian       =  53.62    0   6   80.73(  46)    0   0  |    0   0  |   53.54  337 |   53.57  337 |   54.04  337 |   56.00  324  SOUTHLAND
 338  Stonehill               =  53.41    1   6   74.56( 144)    0   1  |    0   1  |   53.43  338 |   53.00  338 |   54.06  336 |   56.63  320  NEC
 339  UNC Asheville           =  52.34    1   4   64.69( 305)    0   0  |    0   1  |   52.36  339 |   52.38  339 |   52.19  342 |   54.07  336  BIG SOUTH
 340  West Florida            =  52.22    1   4   66.53( 276)    0   0  |    0   0  |   52.20  340 |   52.27  340 |   52.21  340 |   53.37  339  ATLANTIC SUN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 341  Gardner-Webb            =  52.06    0   5   62.60( 336)    0   1  |    0   1  |   51.99  341 |   52.14  341 |   52.20  341 |   49.95  353  BIG SOUTH
 342  Colgate                 =  51.67    1   4   63.47( 323)    0   0  |    0   0  |   51.55  342 |   51.60  342 |   52.28  339 |   55.52  330  PATRIOT
 343  Morgan State            =  51.24    0   7   91.42(   9)    0   2  |    0   4  |   51.25  343 |   51.12  343 |   51.41  344 |   50.79  350  MEAC
 344  North Dakota            =  51.07    0   3   66.16( 284)    0   0  |    0   0  |   51.01  344 |   50.96  344 |   51.52  343 |   52.02  346  SUMMIT
 345  UMass Lowell            =  50.50    2   4   56.25( 355)    0   0  |    0   0  |   50.30  346 |   50.84  345 |   50.72  346 |   52.30  345  AM. EAST
 346  Alcorn State            =  50.35    0   5   82.60(  31)    0   1  |    0   2  |   50.33  345 |   50.39  347 |   50.37  347 |   55.53  328  SWAC
 347  Florida A&M             =  50.26    0   5   76.24( 103)    0   0  |    0   1  |   50.12  347 |   50.22  348 |   50.93  345 |   51.02  349  SWAC
 348  Central Connecticut     =  49.27    2   6   66.46( 278)    0   0  |    0   0  |   49.37  348 |   48.90  349 |   49.52  348 |   49.44  355  NEC
 349  Delaware State          =  49.24    1   5   77.10(  90)    0   0  |    0   0  |   48.71  349 |   50.50  346 |   49.17  349 |   55.30  331  MEAC
 350  Charleston Southern     =  47.92    0   7   73.39( 169)    0   0  |    0   0  |   47.61  350 |   48.78  350 |   47.67  352 |   49.62  354  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 351  North Carolina Central  =  47.58    0   7   78.14(  79)    0   1  |    0   2  |   47.36  351 |   47.81  351 |   48.14  351 |   52.85  343  MEAC
 352  Mount St. Mary's        =  47.14    0   6   70.79( 205)    0   1  |    0   1  |   47.01  352 |   46.87  353 |   48.22  350 |   54.89  333  METRO
 353  Texas Southern          =  46.61    0   8   83.01(  30)    0   2  |    0   2  |   46.27  354 |   46.98  352 |   47.41  353 |   51.82  347  SWAC
 354  Le Moyne                =  46.34    0   6   76.83(  94)    0   1  |    0   2  |   46.30  353 |   46.36  354 |   46.50  354 |   46.36  356  NEC
 355  South Carolina State    =  45.22    1   4   58.52( 351)    0   0  |    0   0  |   45.25  356 |   45.17  356 |   45.13  355 |   44.55  359  MEAC
 356  Presbyterian            =  45.19    0   6   67.83( 263)    0   0  |    0   0  |   45.27  355 |   45.25  355 |   44.77  356 |   40.45  362  BIG SOUTH
 357  Chicago State           =  44.06    1   6   69.88( 225)    0   0  |    0   0  |   43.67  357 |   44.89  357 |   44.21  357 |   51.32  348  NEC
 358  Bellarmine              =  41.26    0   5   78.41(  72)    0   1  |    0   1  |   41.32  358 |   41.17  360 |   41.17  360 |   39.95  363  ATLANTIC SUN
 359  LSU New Orleans         =  40.90    0   6   82.09(  33)    0   0  |    0   1  |   40.21  359 |   41.92  358 |   41.96  358 |   50.06  352  SOUTHLAND
 360  Wagner                  =  40.41    0   5   69.89( 223)    0   0  |    0   2  |   39.74  360 |   41.26  359 |   41.71  359 |   50.11  351  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.93]                                               [  3.93]       [  3.86]       [  4.01]       [  3.67]
 361  Mississippi Valley Stat =  39.52    0   7   67.85( 262)    0   0  |    0   0  |   38.82  362 |   41.07  361 |   39.65  361 |   44.42  360  SWAC
 362  Niagara                 =  39.10    1   7   65.07( 299)    0   1  |    0   1  |   38.85  361 |   39.39  362 |   39.63  362 |   44.58  358  METRO
 363  Prairie View A&M        =  38.05    0   2   92.81(   7)    0   1  |    0   1  |   37.99  363 |   37.94  363 |   38.53  363 |   43.83  361  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.97     16   LSU
   2  BIG TEN                     95.87     18   Michigan
   3  ACC                         89.45     18   Duke
   4  BIG 12                      87.62     16   TCU
   5  BIG EAST                    84.51     11   UConn
   6  IVY                         75.16      8   Columbia
   7  PAC-12                      74.45      9   Oregon State
   8  AMERICAN                    74.29     13   Rice
   9  A10                         73.83     14   Rhode Island
  10  WCC                         72.10     10   Loyola Marymount
  11  SUN BELT                    71.83     14   James Madison
  12  MAC                         70.51     12   Miami (OH)
  13  MOUNTAIN WEST               69.95     10   UNLV
  14  BIG SKY                     69.48     11   Montana State
  15  UAC                         69.28      9   Abilene Christian
  16  SUMMIT                      69.13      8   South Dakota State
  17  MVC                         68.94     11   Illinois State
  18  CUSA                        68.43     10   Missouri State
  19  CAA                         67.79     13   Monmouth
  20  BIG WEST                    67.08     12   California Baptist
  21  AM. EAST                    67.08      9   UMBC
  22  HORIZON                     66.70     12   Green Bay
  23  OVC                         64.00      9   Southern Indiana
  24  PATRIOT                     63.89     10   Army
  25  SOCON                       63.58      9   East Tennessee State
  26  ATLANTIC SUN                61.25      8   Florida Gulf Coast
  27  METRO                       60.16     13   Fairfield
  28  SOUTHLAND                   59.90     12   McNeese
  29  BIG SOUTH                   59.60      9   High Point
  30  MEAC                        56.00      8   Howard
  31  SWAC                        53.83     12   Southern
  32  NEC                         52.89      9   Fairleigh Dickinson
```
