# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-09. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 09 Wednesday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.66 = 8.7 points. The chance of winning is about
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
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
   1  LSU                     = 122.59   11   0   67.20( 282)    0   0  |    3   0  |  123.02    1 |  122.07    1 |  121.73    1 |  115.88    4  SEC
   2  South Carolina          = 120.13   11   0   92.80(   3)    5   0  |    7   0  |  120.29    2 |  120.03    2 |  119.61    2 |  119.49    1  SEC
   3  Michigan                = 119.44   10   0   76.09(  85)    2   0  |    4   0  |  119.48    3 |  119.46    3 |  119.26    3 |  111.27    5  BIG TEN
   4  Texas                   = 115.88   10   0   78.82(  50)    3   0  |    4   0  |  115.65    4 |  116.43    4 |  115.80    4 |  116.84    2  SEC
   5  UConn                   = 115.12    7   4  103.05(   1)    4   4  |    4   4  |  115.15    5 |  115.28    5 |  114.68    5 |  110.27    6  BIG EAST
   6  USC                     = 111.74    9   1   81.10(  30)    2   1  |    3   1  |  112.12    6 |  111.59    6 |  110.37    6 |  101.90   12  BIG TEN
   7  UCLA                    = 107.76    9   0   80.97(  31)    1   0  |    3   0  |  107.71    7 |  107.55    7 |  108.37    7 |  116.81    3  BIG TEN
   8  Notre Dame              = 107.35   10   0   81.83(  24)    2   0  |    4   0  |  107.52    8 |  107.42    8 |  106.46    8 |  106.70    7  ACC
   9  Kentucky                = 106.18   11   0   70.68( 211)    1   0  |    4   0  |  106.17    9 |  106.58    9 |  105.51    9 |  105.34    8  SEC
  10  Duke                    = 105.39    6   3   82.79(  18)    0   2  |    1   3  |  105.54   10 |  105.40   10 |  104.75   10 |   99.76   19  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
  11  Maryland                = 104.70    8   2   75.88(  90)    0   2  |    1   2  |  104.83   12 |  104.75   12 |  104.02   15 |  100.07   17  BIG TEN
  12  TCU                     = 104.69   11   1   68.86( 252)    0   1  |    1   1  |  104.80   13 |  104.82   11 |  104.02   14 |  101.65   13  BIG 12
  13  Iowa                    = 104.69   10   1   80.78(  32)    2   1  |    3   1  |  104.73   14 |  104.65   13 |  104.59   11 |  103.31    9  BIG TEN
  14  Illinois                = 104.57    8   0   69.39( 242)    0   0  |    1   0  |  104.96   11 |  104.21   16 |  103.53   16 |   96.46   25  BIG TEN
  15  Louisville              = 104.50   11   2   69.32( 245)    1   2  |    1   2  |  104.61   15 |  104.38   14 |  104.24   13 |  102.80   10  ACC
  16  Tennessee               = 104.25   10   2   71.00( 206)    0   1  |    0   2  |  104.47   16 |  103.74   17 |  104.25   12 |   95.89   27  SEC
  17  Oklahoma                = 104.14    9   2   69.50( 238)    0   1  |    2   2  |  104.23   17 |  104.35   15 |  103.36   17 |  100.16   16  SEC
  18  Vanderbilt              = 102.45   10   2   67.95( 269)    0   2  |    0   2  |  102.50   18 |  102.62   18 |  101.95   18 |   98.74   21  SEC
  19  Ohio State              = 102.09    8   2   75.77(  94)    0   2  |    1   2  |  102.18   19 |  102.19   19 |  101.50   19 |  100.34   14  BIG TEN
  20  Nebraska                = 100.60    9   1   63.45( 333)    0   1  |    0   1  |  100.89   20 |  100.51   20 |   99.50   21 |   96.47   24  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
  21  Michigan State          =  99.50   10   1   65.92( 307)    0   0  |    0   1  |   99.50   22 |   99.43   21 |   99.65   20 |   97.99   23  BIG TEN
  22  Washington              =  99.20    8   1   74.52( 122)    1   1  |    1   1  |   99.55   21 |   98.40   24 |   99.22   22 |   96.03   26  BIG TEN
  23  Baylor                  =  99.02   11   1   65.06( 317)    0   1  |    0   1  |   99.19   23 |   98.80   22 |   98.66   23 |   93.76   31  BIG 12
  24  Oklahoma State          =  98.39    9   3   72.05( 178)    0   2  |    2   2  |   98.38   24 |   98.44   23 |   98.37   25 |   90.38   42  BIG 12
  25  Minnesota               =  98.36   11   0   75.91(  89)    0   0  |    0   0  |   98.37   25 |   98.23   25 |   98.57   24 |  102.14   11  BIG TEN
  26  Virginia Tech           =  97.69   11   0   72.25( 168)    3   0  |    3   0  |   97.69   26 |   97.63   26 |   97.83   26 |  100.28   15  ACC
  27  West Virginia           =  96.64    9   1   76.59(  82)    0   1  |    0   1  |   96.53   27 |   96.57   28 |   97.20   27 |  100.05   18  BIG 12
  28  NC State                =  96.48    9   3   79.82(  41)    0   2  |    0   3  |   96.53   28 |   96.31   29 |   96.63   29 |   94.99   29  ACC
  29  North Carolina          =  96.45    9   3   79.83(  40)    0   3  |    1   3  |   96.43   29 |   96.68   27 |   96.07   31 |   98.77   20  ACC
  30  Ole Miss                =  96.38    8   1   68.27( 260)    0   1  |    1   1  |   96.38   30 |   95.95   31 |   97.17   28 |   98.01   22  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
  31  Alabama                 =  95.83   10   2   61.16( 351)    0   0  |    0   1  |   95.72   32 |   95.91   32 |   96.11   30 |   90.13   43  SEC
  32  Mississippi State       =  95.74    9   1   71.68( 188)    0   1  |    2   1  |   95.79   31 |   96.02   30 |   95.03   32 |   92.75   33  SEC
  33  Oregon                  =  92.68    9   3   77.15(  76)    0   1  |    1   2  |   92.63   34 |   92.40   33 |   93.37   33 |   91.86   36  BIG TEN
  34  Miami                   =  92.57   10   1   65.95( 306)    0   1  |    0   1  |   92.87   33 |   91.69   36 |   92.90   34 |   91.61   38  ACC
  35  California              =  91.74   11   0   71.30( 199)    0   0  |    0   0  |   91.87   35 |   91.71   35 |   91.25   35 |   94.19   30  ACC
  36  Indiana                 =  91.69   10   2   70.29( 221)    0   0  |    0   1  |   91.86   36 |   91.86   34 |   90.67   38 |   85.58   56  BIG TEN
  37  Butler                  =  91.35   11   0   67.95( 268)    0   0  |    0   0  |   91.56   37 |   91.34   38 |   90.45   39 |   86.70   50  BIG EAST
  38  Arizona State           =  91.34   11   0   66.38( 296)    0   0  |    0   0  |   91.42   38 |   91.37   37 |   90.97   37 |   91.85   37  BIG 12
  39  Iowa State              =  90.17   10   2   68.14( 263)    0   2  |    0   2  |   90.04   40 |   90.01   41 |   91.06   36 |   92.07   35  BIG 12
  40  Clemson                 =  90.14   10   2   66.00( 304)    0   2  |    0   2  |   90.22   39 |   90.19   40 |   89.66   40 |   90.86   39  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
  41  Virginia                =  89.62    8   4   73.55( 145)    0   1  |    0   2  |   89.37   42 |   90.95   39 |   88.19   48 |   83.83   66  ACC
  42  Georgia                 =  89.33    8   3   71.66( 189)    0   0  |    0   2  |   89.28   43 |   89.39   43 |   89.44   42 |   88.03   44  SEC
  43  St. John's              =  89.24    7   3   75.38( 105)    0   2  |    0   2  |   89.43   41 |   89.50   42 |   87.97   51 |   82.16   74  BIG EAST
  44  Syracuse                =  89.12    9   1   71.92( 183)    1   0  |    2   0  |   89.07   44 |   89.05   45 |   89.49   41 |   93.06   32  ACC
  45  Columbia                =  89.05    9   3   82.63(  20)    0   3  |    0   3  |   89.01   45 |   89.20   44 |   88.95   43 |   92.39   34  IVY
  46  BYU                     =  88.79   10   2   71.14( 203)    0   0  |    0   0  |   88.88   46 |   88.78   46 |   88.39   45 |   85.25   60  BIG 12
  47  Villanova               =  88.59    6   5   83.80(  15)    0   2  |    0   2  |   88.58   47 |   88.62   47 |   88.54   44 |   87.10   48  BIG EAST
  48  Colorado                =  88.37   10   0   71.15( 202)    0   0  |    2   0  |   88.36   49 |   88.40   48 |   88.38   46 |   95.59   28  BIG 12
  49  Wisconsin               =  88.32    7   4   71.36( 197)    0   1  |    0   2  |   88.50   48 |   88.33   49 |   87.52   54 |   80.45   89  BIG TEN
  50  South Dakota State      =  88.06    5   4   86.33(   7)    0   3  |    0   3  |   88.02   50 |   88.16   50 |   88.09   50 |   87.18   46  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
  51  Fairfield               =  87.90    7   3   80.48(  34)    0   0  |    1   2  |   87.89   51 |   87.82   53 |   88.09   49 |   86.06   52  METRO
  52  Princeton               =  87.85    9   3   81.87(  22)    0   1  |    1   1  |   87.85   52 |   87.84   52 |   87.91   52 |   90.57   41  IVY
  53  Rhode Island            =  87.77    5   4   78.90(  49)    0   0  |    0   3  |   87.76   53 |   87.92   51 |   87.52   53 |   82.80   71  A10
  54  Utah                    =  87.53    8   2   68.18( 261)    0   1  |    0   2  |   87.60   54 |   87.44   54 |   87.44   55 |   85.35   58  BIG 12
  55  Texas Tech              =  87.33    8   2   72.18( 171)    0   0  |    0   1  |   87.38   55 |   87.20   55 |   87.38   56 |   90.83   40  BIG 12
  56  Kansas State            =  87.12   10   3   71.61( 191)    0   1  |    0   3  |   87.23   56 |   86.26   59 |   88.20   47 |   86.04   53  BIG 12
  57  Harvard                 =  86.71    8   5   81.42(  28)    0   2  |    1   3  |   86.99   57 |   86.36   58 |   86.19   57 |   85.32   59  IVY
  58  Rutgers                 =  86.51   11   2   68.15( 262)    0   1  |    0   2  |   86.56   58 |   86.65   57 |   86.04   58 |   84.39   63  BIG TEN
  59  Florida                 =  86.16    6   4   76.84(  78)    0   0  |    0   2  |   85.89   60 |   87.09   56 |   85.57   60 |   83.79   67  SEC
  60  Kansas                  =  85.95    7   3   75.23( 110)    0   2  |    0   3  |   86.06   59 |   85.77   61 |   85.80   59 |   86.76   49  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
  61  Montana State           =  85.72    3   3   84.46(  13)    0   2  |    0   2  |   85.81   61 |   85.75   62 |   85.29   61 |   81.90   81  BIG SKY
  62  Auburn                  =  85.27    9   2   75.80(  92)    0   0  |    1   1  |   85.32   62 |   85.37   63 |   84.87   64 |   87.17   47  SEC
  63  Idaho                   =  85.20    7   1   69.79( 232)    0   0  |    0   0  |   84.94   64 |   85.90   60 |   85.01   62 |   82.31   73  BIG SKY
  64  Florida State           =  84.82    9   2   70.64( 212)    0   1  |    0   1  |   84.95   63 |   84.73   64 |   84.42   66 |   83.74   68  ACC
  65  Miami (OH)              =  84.54    7   1   69.34( 243)    0   0  |    0   0  |   84.69   65 |   84.47   66 |   84.05   67 |   84.39   64  MAC
  66  Green Bay               =  84.53    6   3   79.53(  42)    0   2  |    1   2  |   84.64   66 |   84.69   65 |   83.75   68 |   82.68   72  HORIZON
  67  Richmond                =  84.34    9   2   69.86( 230)    0   0  |    1   0  |   84.25   68 |   84.28   67 |   84.89   63 |   86.30   51  A10
  68  James Madison           =  84.27    7   5   74.24( 127)    0   0  |    0   2  |   84.26   67 |   84.18   68 |   84.49   65 |   82.11   75  SUN BELT
  69  Louisiana Tech          =  83.64    6   3   72.18( 173)    0   0  |    0   2  |   83.64   69 |   83.71   69 |   83.49   69 |   81.99   77  SUN BELT
  70  Murray State            =  83.34    6   4   72.21( 170)    0   0  |    0   1  |   83.32   71 |   83.33   70 |   83.44   70 |   78.82  102  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
  71  UNLV                    =  83.26    4   5   81.87(  23)    0   2  |    0   4  |   83.34   70 |   83.28   72 |   82.93   71 |   80.01   91  MOUNTAIN WEST
  72  Rice                    =  83.18    9   1   68.09( 265)    0   0  |    0   0  |   83.24   72 |   83.28   71 |   82.75   74 |   87.71   45  AMERICAN
  73  Illinois State          =  82.94    8   2   72.26( 167)    0   0  |    0   1  |   83.01   73 |   82.99   73 |   82.55   75 |   81.46   83  MVC
  74  Seton Hall              =  82.74    5   7   85.40(  11)    0   2  |    0   4  |   82.74   76 |   82.69   75 |   82.83   73 |   81.24   84  BIG EAST
  75  Saint Joseph's          =  82.73    4   5   85.11(  12)    0   2  |    0   4  |   82.79   75 |   82.74   74 |   82.44   76 |   81.21   85  A10
  76  Georgia Tech            =  82.57    6   5   78.22(  59)    0   1  |    1   4  |   82.50   78 |   82.57   77 |   82.87   72 |   81.93   80  ACC
  77  Pennsylvania            =  82.51    7   3   75.62( 101)    0   1  |    0   2  |   82.54   77 |   82.64   76 |   82.11   78 |   83.43   69  IVY
  78  Santa Clara             =  82.38    7   2   75.24( 109)    0   0  |    0   1  |   82.37   79 |   82.40   78 |   82.40   77 |   85.73   54  WCC
  79  South Florida           =  82.01    8   3   73.15( 154)    0   0  |    0   0  |   82.00   83 |   82.33   79 |   81.45   83 |   83.01   70  AMERICAN
  80  Temple                  =  81.99    8   1   76.64(  80)    0   0  |    1   0  |   82.06   82 |   81.97   82 |   81.68   80 |   85.43   57  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
  81  Missouri                =  81.98    8   3   67.13( 283)    0   0  |    0   0  |   82.14   80 |   81.81   84 |   81.58   82 |   79.52   97  SEC
  82  Portland                =  81.97    5   3   70.86( 209)    0   0  |    0   1  |   82.13   81 |   81.97   81 |   81.29   84 |   75.94  123  WCC
  83  Davidson                =  81.93    4   7   80.09(  37)    0   2  |    0   5  |   81.84   84 |   82.12   80 |   81.97   79 |   74.98  133  A10
  84  Abilene Christian       =  81.67    6   1   69.66( 236)    0   1  |    0   1  |   81.81   85 |   81.81   83 |   80.78   87 |   80.70   87  UAC
  85  Pittsburgh              =  81.60    7   2   58.22( 360)    0   0  |    0   0  |   82.83   74 |   79.97   93 |   79.35   96 |   68.26  210  ACC
  86  Gonzaga                 =  81.10    6   5   76.61(  81)    0   0  |    0   2  |   80.99   88 |   81.08   87 |   81.63   81 |   80.35   90  PAC-12
  87  George Mason            =  81.02    9   4   75.93(  88)    0   1  |    0   1  |   81.06   86 |   80.97   88 |   80.96   86 |   83.87   65  A10
  88  Tulane                  =  80.91    8   1   61.60( 348)    0   0  |    0   1  |   81.00   87 |   81.20   86 |   79.96   90 |   79.85   93  AMERICAN
  89  Creighton               =  80.86    6   3   78.05(  63)    0   1  |    1   1  |   80.82   89 |   81.49   85 |   79.86   91 |   81.68   82  BIG EAST
  90  North Dakota State      =  80.66    2   5   79.22(  45)    0   0  |    0   1  |   80.55   90 |   80.60   89 |   81.23   85 |   76.46  117  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
  91  Arizona                 =  80.39    8   2   74.56( 121)    0   2  |    0   2  |   80.43   92 |   80.34   90 |   80.28   88 |   85.13   61  BIG 12
  92  Houston                 =  80.25    9   2   62.91( 335)    0   1  |    0   1  |   80.45   91 |   80.03   91 |   79.83   94 |   77.87  109  BIG 12
  93  Georgetown              =  80.20    6   5   71.78( 186)    0   0  |    0   2  |   80.36   93 |   79.81   94 |   80.26   89 |   76.28  120  BIG EAST
  94  Arkansas                =  79.81    9   1   65.86( 308)    0   0  |    0   0  |   80.24   94 |   78.90   97 |   79.64   95 |   81.93   79  SEC
  95  Oregon State            =  79.79    5   4   77.21(  75)    0   1  |    1   1  |   79.78   95 |   79.80   95 |   79.84   93 |   79.76   94  PAC-12
  96  Loyola Marymount        =  79.56    7   2   70.97( 207)    0   0  |    0   1  |   79.70   96 |   79.74   96 |   78.62   98 |   80.67   88  WCC
  97  Stanford                =  79.47    6   5   81.14(  29)    0   1  |    0   2  |   79.14   97 |   80.02   92 |   79.86   92 |   84.70   62  ACC
  98  Fresno State            =  78.79    7   1   68.64( 253)    0   0  |    0   1  |   78.85  100 |   78.74   99 |   78.61   99 |   79.52   98  PAC-12
  99  Marshall                =  78.75    6   3   75.28( 107)    0   2  |    0   2  |   78.81  101 |   78.80   98 |   78.43  100 |   81.96   78  SUN BELT
 100  Missouri State          =  78.74    7   3   72.02( 179)    0   1  |    0   1  |   78.99   98 |   78.66  101 |   77.80  106 |   78.82  101  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 101  Army                    =  78.64    6   3   76.00(  87)    0   0  |    0   1  |   78.88   99 |   78.68  100 |   77.56  111 |   78.27  105  PATRIOT
 102  Marquette               =  78.21    5   6   78.22(  58)    0   2  |    0   4  |   78.26  103 |   78.31  102 |   77.86  105 |   77.18  113  BIG EAST
 103  Xavier                  =  78.09    6   4   74.22( 129)    0   0  |    0   1  |   78.23  104 |   78.25  103 |   77.17  113 |   75.05  130  BIG EAST
 104  San Francisco           =  78.07    8   1   71.01( 205)    0   0  |    0   1  |   78.36  102 |   77.51  109 |   77.91  103 |   82.05   76  WCC
 105  Massachusetts           =  77.90    4   6   78.38(  57)    0   2  |    0   2  |   78.04  105 |   77.70  106 |   77.66  109 |   75.02  131  MAC
 106  California Baptist      =  77.82    7   3   72.10( 176)    0   0  |    0   0  |   77.93  106 |   78.03  104 |   76.94  116 |   77.88  108  BIG WEST
 107  Purdue                  =  77.80    6   3   69.86( 231)    0   1  |    0   1  |   77.70  107 |   77.54  108 |   78.69   97 |   81.15   86  BIG TEN
 108  DePaul                  =  77.58    9   3   67.12( 285)    0   1  |    0   2  |   77.65  108 |   77.64  107 |   77.14  114 |   77.33  110  BIG EAST
 109  UC Irvine               =  77.50    5   3   69.29( 246)    0   1  |    0   1  |   77.58  109 |   77.07  114 |   77.98  101 |   76.79  115  BIG WEST
 110  Northwestern            =  77.48    6   5   75.25( 108)    0   0  |    1   1  |   77.47  111 |   77.35  110 |   77.77  108 |   76.84  114  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 111  Wake Forest             =  77.45    7   4   66.35( 298)    0   0  |    0   1  |   77.51  110 |   77.09  113 |   77.87  104 |   75.31  128  ACC
 112  Middle Tennessee        =  77.39    7   3   74.82( 116)    0   1  |    0   1  |   77.33  113 |   77.34  111 |   77.79  107 |   79.69   95  CUSA
 113  UC San Diego            =  77.39    5   2   72.15( 174)    0   1  |    0   1  |   77.20  115 |   77.83  105 |   77.37  112 |   78.64  103  BIG WEST
 114  San Diego State         =  77.32    5   6   73.03( 155)    0   0  |    0   2  |   77.23  114 |   77.33  112 |   77.65  110 |   76.24  121  PAC-12
 115  Southern Indiana        =  76.98    1   7   87.93(   4)    0   2  |    0   3  |   77.12  116 |   76.58  123 |   77.11  115 |   70.43  181  OVC
 116  Monmouth                =  76.94    6   3   70.75( 210)    0   1  |    0   1  |   77.33  112 |   76.85  116 |   75.44  132 |   74.71  137  CAA
 117  Texas A&M               =  76.87    9   1   61.64( 347)    0   0  |    0   1  |   76.66  124 |   76.74  118 |   77.97  102 |   85.72   55  SEC
 118  UC Santa Barbara        =  76.79    6   2   65.96( 305)    0   0  |    0   1  |   77.10  117 |   76.43  125 |   76.14  124 |   75.52  126  BIG WEST
 119  Northern Colorado       =  76.79    4   3   80.02(  38)    0   1  |    0   2  |   76.82  120 |   76.66  120 |   76.88  118 |   77.19  112  BIG SKY
 120  Memphis                 =  76.79    6   3   78.99(  48)    0   1  |    1   2  |   76.88  119 |   76.97  115 |   76.06  125 |   79.30   99  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 121  Grand Canyon            =  76.77    7   3   72.14( 175)    0   0  |    1   0  |   77.00  118 |   76.64  121 |   76.03  126 |   79.66   96  MOUNTAIN WEST
 122  Texas State             =  76.58   10   0   59.59( 356)    0   0  |    0   0  |   76.77  121 |   76.60  122 |   75.74  129 |   76.35  118  PAC-12
 123  Southern Miss           =  76.55    7   2   67.67( 271)    0   0  |    0   1  |   76.40  127 |   76.70  119 |   76.91  117 |   76.63  116  SUN BELT
 124  UIC                     =  76.48    8   2   71.43( 194)    0   1  |    0   2  |   76.47  125 |   76.56  124 |   76.43  123 |   79.12  100  MVC
 125  Tulsa                   =  76.38    7   2   61.74( 345)    1   0  |    1   0  |   76.10  128 |   76.76  117 |   76.86  120 |   75.21  129  AMERICAN
 126  Liberty                 =  76.36    3   5   78.09(  62)    0   0  |    0   1  |   76.76  122 |   75.82  128 |   75.63  130 |   72.09  164  CUSA
 127  Colorado State          =  76.26    7   3   62.83( 336)    0   0  |    0   0  |   76.43  126 |   75.76  129 |   76.50  122 |   76.31  119  PAC-12
 128  North Texas             =  76.03    5   2   67.33( 280)    0   1  |    0   1  |   75.90  131 |   75.89  126 |   76.87  119 |   78.26  106  AMERICAN
 129  High Point              =  75.99    5   5   69.70( 235)    0   0  |    0   0  |   76.67  123 |   74.67  138 |   75.58  131 |   71.04  174  BIG SOUTH
 130  Ball State              =  75.95    3   7   80.62(  33)    0   3  |    0   3  |   75.92  130 |   75.63  130 |   76.67  121 |   74.36  139  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 131  St. Thomas              =  75.94    4   3   75.02( 113)    0   1  |    0   1  |   76.02  129 |   75.84  127 |   75.77  128 |   73.85  143  SUMMIT
 132  Cincinnati              =  75.56    7   4   71.94( 182)    0   1  |    0   1  |   75.53  133 |   75.47  131 |   75.88  127 |   78.30  104  BIG 12
 133  Florida Gulf Coast      =  75.45    4   5   77.90(  68)    0   2  |    0   3  |   75.69  132 |   75.31  133 |   74.65  138 |   72.20  162  ATLANTIC SUN
 134  Belmont                 =  75.31    3   7   82.77(  19)    0   2  |    0   4  |   75.32  135 |   75.27  134 |   75.30  133 |   74.99  132  MVC
 135  Toledo                  =  75.25    5   4   73.61( 143)    0   2  |    0   2  |   75.34  134 |   75.35  132 |   74.72  137 |   74.96  135  MAC
 136  SMU                     =  75.10    8   5   71.50( 192)    0   0  |    1   2  |   75.17  136 |   75.23  135 |   74.52  139 |   74.49  138  ACC
 137  UCF                     =  74.91   10   3   64.56( 321)    0   0  |    0   0  |   74.83  140 |   74.91  137 |   75.25  134 |   77.23  111  BIG 12
 138  Coastal Carolina        =  74.90    4   4   72.33( 165)    0   0  |    0   2  |   74.99  137 |   74.93  136 |   74.48  140 |   72.51  157  SUN BELT
 139  Elon                    =  74.71    4   4   75.69( 100)    0   0  |    0   2  |   74.84  139 |   74.54  140 |   74.47  141 |   71.64  169  CAA
 140  Eastern Washington      =  74.67    4   4   76.08(  86)    0   0  |    0   0  |   74.89  138 |   74.37  143 |   74.29  142 |   71.96  166  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 141  George Washington       =  74.55    5   5   72.22( 169)    0   0  |    0   1  |   74.61  141 |   74.56  139 |   74.24  143 |   72.54  156  A10
 142  UTSA                    =  74.50    4   4   75.75(  95)    0   1  |    0   1  |   74.45  143 |   74.41  142 |   74.88  136 |   75.54  125  AMERICAN
 143  UC Davis                =  74.40    4   5   74.42( 124)    0   0  |    0   0  |   74.41  144 |   74.52  141 |   74.18  144 |   72.31  160  MOUNTAIN WEST
 144  Jacksonville            =  74.04    2   4   80.29(  36)    0   0  |    0   2  |   74.11  146 |   74.04  144 |   73.72  146 |   72.40  158  ATLANTIC SUN
 145  Washington State        =  74.00    3   7   81.67(  26)    0   1  |    0   3  |   74.50  142 |   73.47  146 |   72.84  152 |   69.68  191  PAC-12
 146  Boston College          =  73.90    6   5   73.15( 153)    0   0  |    1   2  |   74.18  145 |   72.71  160 |   74.92  135 |   73.24  150  ACC
 147  Lehigh                  =  73.66    4   6   79.52(  43)    0   2  |    0   2  |   73.93  147 |   73.56  145 |   72.71  156 |   72.66  155  PATRIOT
 148  Furman                  =  73.43    6   4   66.40( 295)    0   0  |    0   0  |   73.41  149 |   73.08  151 |   74.10  145 |   68.82  203  SOCON
 149  Pepperdine              =  73.39    4   5   73.38( 149)    0   0  |    0   0  |   73.43  148 |   73.38  147 |   73.22  148 |   72.35  159  WCC
 150  Binghamton              =  73.20    7   5   75.57( 102)    0   0  |    0   0  |   73.21  150 |   73.17  149 |   73.27  147 |   76.16  122  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 151  Youngstown State        =  73.12    3   4   70.16( 222)    0   0  |    0   1  |   73.17  151 |   73.30  148 |   72.57  158 |   69.53  194  HORIZON
 152  Idaho State             =  73.09    6   4   69.90( 228)    0   0  |    0   1  |   73.09  153 |   73.09  150 |   73.08  149 |   73.28  149  BIG SKY
 153  Towson                  =  72.96    4   4   77.24(  74)    0   2  |    0   3  |   73.12  152 |   73.06  152 |   72.11  166 |   71.23  173  CAA
 154  Stony Brook             =  72.94    6   2   70.34( 220)    0   0  |    0   1  |   73.08  154 |   72.88  155 |   72.42  163 |   74.74  136  CAA
 155  Dayton                  =  72.88    5   4   74.18( 130)    0   0  |    0   1  |   72.94  156 |   72.85  156 |   72.67  157 |   73.88  140  A10
 156  UMBC                    =  72.86    5   5   67.36( 278)    0   0  |    0   0  |   72.99  155 |   72.80  157 |   72.46  162 |   68.06  212  AM. EAST
 157  Drexel                  =  72.85    5   4   72.36( 164)    0   0  |    0   1  |   72.77  157 |   72.97  153 |   72.95  151 |   72.67  154  CAA
 158  Austin Peay             =  72.74    4   3   63.41( 334)    0   0  |    0   0  |   72.73  159 |   72.72  158 |   72.79  153 |   68.78  204  UAC
 159  South Dakota            =  72.73    5   4   67.44( 276)    0   0  |    0   0  |   72.70  160 |   72.92  154 |   72.50  161 |   71.89  168  SUMMIT
 160  VCU                     =  72.60    6   4   66.79( 291)    0   1  |    0   2  |   72.75  158 |   72.56  161 |   72.00  169 |   71.03  175  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 161  Boise State             =  72.52    4   5   69.73( 233)    0   0  |    0   0  |   72.47  161 |   72.35  163 |   73.04  150 |   70.52  179  PAC-12
 162  Southern Utah           =  72.42    3   5   74.59( 120)    0   0  |    0   1  |   72.41  162 |   72.71  159 |   71.91  171 |   68.36  208  BIG SKY
 163  Howard                  =  72.35    4   7   74.26( 126)    0   0  |    0   1  |   72.36  163 |   72.44  162 |   72.18  165 |   69.14  199  MEAC
 164  Chattanooga             =  72.27    5   3   64.86( 319)    0   0  |    0   0  |   72.23  164 |   72.09  166 |   72.78  154 |   69.06  200  SOCON
 165  Ohio                    =  72.18    3   3   74.61( 119)    0   0  |    0   1  |   72.20  166 |   72.23  164 |   72.04  167 |   73.35  148  MAC
 166  Radford                 =  72.12    5   3   74.98( 114)    0   1  |    0   2  |   72.16  168 |   72.13  165 |   71.93  170 |   75.72  124  BIG SOUTH
 167  Duquesne                =  72.06    9   1   65.05( 318)    0   1  |    0   1  |   72.19  167 |   71.39  170 |   72.75  155 |   78.00  107  A10
 168  Central Arkansas        =  71.82    2   5   75.29( 106)    0   1  |    0   1  |   71.69  169 |   71.86  167 |   72.32  164 |   68.43  207  UAC
 169  Sacramento State        =  71.82    5   4   66.54( 293)    0   0  |    0   0  |   72.20  165 |   71.23  171 |   71.28  177 |   69.51  195  BIG WEST
 170  Charleston              =  71.44    4   2   70.56( 213)    0   1  |    0   2  |   71.28  172 |   71.19  176 |   72.56  159 |   79.87   92  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 171  New Mexico              =  71.42    2   6   75.70(  97)    0   0  |    0   2  |   71.38  171 |   71.39  169 |   71.66  174 |   70.10  187  MOUNTAIN WEST
 172  Troy                    =  71.42    3   5   73.66( 139)    0   1  |    0   2  |   71.27  173 |   71.43  168 |   72.01  168 |   73.73  144  SUN BELT
 173  La Salle                =  71.36    3   5   79.01(  47)    0   0  |    1   1  |   71.46  170 |   71.20  175 |   71.25  178 |   73.87  141  A10
 174  Hawai'i                 =  71.31    2   7   80.30(  35)    0   0  |    0   3  |   71.21  175 |   71.22  172 |   71.89  172 |   72.15  163  MOUNTAIN WEST
 175  Providence              =  71.29    3   8   74.50( 123)    0   1  |    0   2  |   71.27  174 |   71.12  179 |   71.70  173 |   67.17  215  BIG EAST
 176  Northern Iowa           =  71.25    1   8   85.90(   9)    0   2  |    0   4  |   71.21  176 |   71.21  174 |   71.51  175 |   69.98  188  MVC
 177  New Mexico State        =  71.07    6   4   67.74( 270)    0   0  |    0   0  |   71.19  178 |   71.18  177 |   70.35  182 |   67.30  214  CUSA
 178  App State               =  71.06    5   4   74.36( 125)    0   0  |    0   1  |   71.20  177 |   71.22  173 |   70.18  184 |   73.85  142  SUN BELT
 179  East Tennessee State    =  70.92    7   3   66.09( 303)    0   1  |    0   2  |   71.03  179 |   71.10  180 |   70.12  185 |   72.28  161  SOCON
 180  Georgia Southern        =  70.89    2   6   66.11( 302)    0   0  |    0   0  |   70.52  182 |   70.83  182 |   72.55  160 |   66.43  222  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 181  Saint Louis             =  70.78    7   4   66.93( 289)    0   0  |    0   0  |   70.64  181 |   71.18  178 |   70.68  180 |   70.81  176  A10
 182  San Diego               =  70.78    6   4   69.92( 227)    0   0  |    0   1  |   70.94  180 |   70.94  181 |   69.79  189 |   70.37  183  WCC
 183  Vermont                 =  70.43    5   4   69.94( 226)    0   0  |    0   1  |   70.41  183 |   70.18  185 |   70.99  179 |   75.31  127  AM. EAST
 184  Bradley                 =  70.37    6   5   70.55( 214)    0   0  |    0   2  |   70.31  184 |   70.49  183 |   70.37  181 |   72.77  152  MVC
 185  Arkansas State          =  70.30    2   7   71.43( 195)    0   0  |    0   0  |   70.13  186 |   70.09  187 |   71.45  176 |   68.07  211  SUN BELT
 186  Maine                   =  70.18    5   6   76.54(  83)    0   2  |    0   3  |   70.19  185 |   70.22  184 |   70.10  186 |   73.42  147  AM. EAST
 187  Eastern Kentucky        =  70.11    5   3   65.10( 316)    0   1  |    0   1  |   70.09  187 |   70.10  186 |   70.23  183 |   73.53  145  UAC
 188  Utah Valley             =  69.89    4   4   72.54( 160)    0   0  |    0   1  |   69.95  188 |   69.85  189 |   69.70  191 |   70.68  177  BIG WEST
 189  Holy Cross              =  69.87    4   5   75.06( 112)    0   0  |    0   0  |   69.90  190 |   69.78  190 |   69.87  188 |   71.62  170  PATRIOT
 190  Air Force               =  69.86    4   6   69.40( 241)    0   0  |    0   0  |   69.92  189 |   69.87  188 |   69.57  192 |   66.97  217  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 191  Charlotte               =  69.51    3   6   74.14( 131)    0   0  |    0   0  |   69.40  192 |   69.48  191 |   70.05  187 |   70.12  186  AMERICAN
 192  Sam Houston             =  69.46    3   3   75.56( 103)    0   0  |    0   1  |   69.42  191 |   69.41  192 |   69.75  190 |   72.73  153  CUSA
 193  Southern Illinois       =  69.30    7   3   63.83( 329)    0   0  |    0   1  |   69.33  193 |   69.28  193 |   69.20  195 |   69.70  190  MVC
 194  Navy                    =  69.25    5   5   73.27( 151)    0   1  |    0   1  |   69.24  194 |   69.24  194 |   69.32  193 |   73.52  146  PATRIOT
 195  Pacific                 =  69.07    3   5   75.19( 111)    0   1  |    0   1  |   69.16  195 |   68.98  196 |   68.83  200 |   70.26  184  WCC
 196  Robert Morris           =  69.02    5   5   70.53( 215)    0   0  |    0   1  |   69.01  197 |   69.05  195 |   69.00  196 |   69.62  193  HORIZON
 197  William & Mary          =  68.92    5   2   66.99( 286)    0   0  |    0   1  |   68.90  198 |   68.96  197 |   68.91  198 |   73.23  151  CAA
 198  Fairleigh Dickinson     =  68.72    5   6   69.52( 237)    0   4  |    0   4  |   69.05  196 |   68.20  201 |   68.29  202 |   69.77  189  NEC
 199  Eastern Michigan        =  68.34    1   8   79.35(  44)    0   2  |    0   3  |   68.28  199 |   68.20  200 |   68.84  199 |   64.57  247  MAC
 200  Longwood                =  68.27    3   4   73.83( 138)    0   0  |    0   0  |   68.25  200 |   68.26  199 |   68.34  201 |   70.46  180  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 201  Old Dominion            =  68.22    3   6   72.87( 156)    0   0  |    0   2  |   68.08  202 |   68.15  202 |   68.95  197 |   70.41  182  SUN BELT
 202  Penn State              =  68.22    1   9   81.74(  25)    0   2  |    0   3  |   68.06  203 |   68.01  205 |   69.28  194 |   69.42  196  BIG TEN
 203  Montana                 =  68.09    2   4   79.06(  46)    0   0  |    0   1  |   68.13  201 |   68.03  204 |   67.99  203 |   65.54  231  BIG SKY
 204  North Florida           =  67.77    5   4   71.10( 204)    0   0  |    0   0  |   67.85  204 |   68.10  203 |   66.86  213 |   68.31  209  ATLANTIC SUN
 205  Western Kentucky        =  67.77    4   3   67.33( 281)    0   1  |    0   1  |   67.83  205 |   67.89  206 |   67.31  208 |   66.29  225  CUSA
 206  Bryant                  =  67.54    7   1   59.57( 357)    0   0  |    0   0  |   67.28  208 |   68.35  198 |   67.16  209 |   72.08  165  AM. EAST
 207  Florida Atlantic        =  67.54    4   6   71.65( 190)    0   1  |    0   2  |   67.70  206 |   67.56  207 |   66.83  215 |   66.76  220  AMERICAN
 208  UT Arlington            =  67.39    3   4   66.61( 292)    0   1  |    0   1  |   67.68  207 |   66.62  216 |   67.58  204 |   65.27  240  UAC
 209  East Texas A&M          =  67.15    3   5   73.49( 146)    0   1  |    0   1  |   67.24  209 |   67.23  208 |   66.61  216 |   64.90  244  SOUTHLAND
 210  UNC Wilmington          =  67.07    4   2   62.43( 338)    0   0  |    0   0  |   67.19  210 |   67.17  209 |   66.38  218 |   63.65  254  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 211  Delaware                =  66.98    3   6   73.66( 140)    0   0  |    0   3  |   66.92  211 |   67.07  210 |   67.06  211 |   62.92  266  CUSA
 212  Drake                   =  66.89    3   7   73.84( 137)    0   1  |    0   2  |   66.84  212 |   67.03  211 |   66.87  212 |   65.60  230  MVC
 213  North Alabama           =  66.86    4   3   74.02( 133)    0   1  |    0   3  |   66.82  213 |   66.96  212 |   66.85  214 |   71.92  167  UAC
 214  Purdue Fort Wayne       =  66.76    4   5   66.87( 290)    0   0  |    0   0  |   66.63  215 |   66.76  214 |   67.32  207 |   67.50  213  HORIZON
 215  Cleveland State         =  66.76    5   4   65.51( 312)    0   0  |    0   0  |   66.61  216 |   66.75  215 |   67.40  206 |   69.14  198  HORIZON
 216  Iona                    =  66.62    5   5   66.96( 288)    0   1  |    0   1  |   66.66  214 |   66.78  213 |   66.14  219 |   64.77  246  METRO
 217  Western Michigan        =  66.37    3   4   70.35( 219)    0   0  |    0   1  |   66.55  217 |   65.85  221 |   66.58  217 |   65.39  235  MAC
 218  Bowling Green           =  66.32    3   5   68.29( 258)    0   0  |    0   0  |   66.45  218 |   66.14  220 |   66.12  220 |   65.80  227  MAC
 219  Brown                   =  66.32    5   7   67.13( 284)    0   0  |    0   1  |   66.20  220 |   66.17  219 |   67.15  210 |   66.23  226  IVY
 220  Stephen F. Austin       =  66.32    2   4   73.61( 142)    0   0  |    0   0  |   66.32  219 |   65.70  223 |   67.45  205 |   68.83  202  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 221  St. Bonaventure         =  65.82    6   3   64.24( 324)    0   0  |    0   0  |   65.75  221 |   65.84  222 |   66.03  221 |   68.96  201  A10
 222  UAB                     =  65.80    2   5   70.86( 208)    0   0  |    0   1  |   65.64  223 |   66.25  218 |   65.68  224 |   65.35  237  AMERICAN
 223  Oakland                 =  65.65    4   4   75.70(  98)    0   1  |    0   2  |   65.67  222 |   65.61  225 |   65.61  227 |   69.20  197  HORIZON
 224  Nicholls                =  65.56    3   5   67.38( 277)    0   0  |    0   2  |   65.55  224 |   65.65  224 |   65.39  230 |   62.17  278  SOUTHLAND
 225  Siena                   =  65.49    6   5   65.29( 313)    0   0  |    0   1  |   65.55  225 |   65.57  226 |   65.08  233 |   66.53  221  METRO
 226  Akron                   =  65.37    3   7   78.45(  54)    0   2  |    0   3  |   65.44  226 |   65.51  227 |   64.80  236 |   63.96  251  MAC
 227  Tarleton State          =  65.14    2   4   72.28( 166)    0   2  |    0   2  |   65.14  227 |   65.22  228 |   64.95  235 |   64.86  245  UAC
 228  Florida International   =  65.08    2   5   65.80( 310)    0   0  |    0   1  |   64.99  228 |   64.96  230 |   65.73  222 |   63.35  259  CUSA
 229  Western Illinois        =  65.08    4   4   67.57( 273)    0   1  |    0   1  |   64.50  232 |   66.36  217 |   65.22  231 |   71.53  171  OVC
 230  NJIT                    =  64.96    8   3   61.39( 349)    0   0  |    0   0  |   64.89  229 |   64.88  232 |   65.40  229 |   70.16  185  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 231  Lamar                   =  64.86    2   6   74.73( 117)    0   0  |    0   0  |   64.65  231 |   64.91  231 |   65.67  225 |   65.51  232  SOUTHLAND
 232  Kansas City             =  64.60    2   8   75.69(  99)    0   1  |    0   1  |   64.74  230 |   64.48  234 |   64.19  241 |   61.59  284  SUMMIT
 233  UAlbany                 =  64.59    8   2   60.62( 353)    0   0  |    0   1  |   64.41  233 |   64.44  235 |   65.65  226 |   74.98  134  AM. EAST
 234  Southern                =  64.59    0   9   95.26(   2)    0   4  |    0   6  |   64.26  236 |   65.05  229 |   65.14  232 |   65.15  242  SWAC
 235  Lindenwood              =  64.52    1   9   71.89( 184)    0   1  |    0   1  |   64.19  239 |   64.81  233 |   65.44  228 |   62.65  271  OVC
 236  Cal State Fullerton     =  64.49    4   3   68.28( 259)    0   0  |    0   0  |   64.31  235 |   64.24  238 |   65.72  223 |   69.63  192  BIG WEST
 237  Milwaukee               =  64.26    3   9   74.24( 128)    0   1  |    0   2  |   64.39  234 |   64.40  236 |   63.45  248 |   62.34  274  HORIZON
 238  Loyola Chicago          =  64.21    3   7   72.60( 159)    0   0  |    0   1  |   64.04  241 |   64.20  240 |   64.96  234 |   65.29  238  A10
 239  Hofstra                 =  64.20    3   4   70.43( 217)    0   0  |    0   0  |   64.19  238 |   64.25  237 |   64.19  242 |   65.62  229  CAA
 240  Detroit Mercy           =  64.12    5   5   66.24( 299)    0   2  |    0   2  |   64.23  237 |   64.23  239 |   63.42  249 |   63.35  260  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 241  North Carolina A&T      =  63.98    1   6   76.85(  77)    0   1  |    0   1  |   64.08  240 |   63.95  242 |   63.59  246 |   62.72  270  CAA
 242  Weber State             =  63.97    3   4   63.60( 332)    0   0  |    0   0  |   63.89  242 |   63.91  243 |   64.41  239 |   62.74  269  BIG SKY
 243  McNeese                 =  63.96    2   8   72.07( 177)    0   1  |    0   1  |   63.86  243 |   63.79  245 |   64.67  238 |   65.67  228  SOUTHLAND
 244  Bucknell                =  63.91    3   7   66.16( 300)    0   0  |    0   0  |   63.78  244 |   63.98  241 |   64.31  240 |   59.44  301  PATRIOT
 245  East Carolina           =  63.71    3   6   70.10( 224)    0   0  |    0   1  |   63.48  247 |   63.70  246 |   64.74  237 |   66.34  224  AMERICAN
 246  UTEP                    =  63.51    5   4   64.69( 320)    0   0  |    0   0  |   63.58  245 |   63.49  251 |   63.27  254 |   65.47  234  MOUNTAIN WEST
 247  Oral Roberts            =  63.50    1   8   87.71(   5)    0   3  |    0   4  |   63.29  249 |   63.65  247 |   64.11  243 |   63.29  261  SUMMIT
 248  Louisiana               =  63.47    5   5   66.15( 301)    0   0  |    0   0  |   63.52  246 |   63.60  249 |   63.02  261 |   63.28  262  SUN BELT
 249  Tennessee Tech          =  63.35    4   5   68.38( 256)    0   0  |    0   1  |   63.10  254 |   63.59  250 |   63.98  244 |   67.14  216  SOCON
 250  Sacred Heart            =  63.32    1   8   71.46( 193)    0   1  |    0   2  |   63.42  248 |   63.09  256 |   63.29  252 |   53.71  336  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 251  Kent State              =  63.25    1   7   73.64( 141)    0   1  |    0   2  |   63.02  256 |   63.41  252 |   63.97  245 |   65.26  241  MAC
 252  IU Indianapolis         =  63.21    3   6   67.97( 266)    0   0  |    0   0  |   63.16  252 |   63.22  253 |   63.39  250 |   62.91  267  HORIZON
 253  Seattle U               =  63.19    4   5   66.47( 294)    0   1  |    0   1  |   63.19  251 |   63.63  248 |   62.34  268 |   60.51  289  WCC
 254  New Hampshire           =  63.15    6   4   58.94( 359)    0   0  |    0   0  |   63.22  250 |   62.92  259 |   63.24  255 |   62.23  277  AM. EAST
 255  Wichita State           =  63.14    3   6   71.36( 196)    0   1  |    0   1  |   63.11  253 |   63.16  254 |   63.23  256 |   63.92  252  AMERICAN
 256  UT Rio Grande Valley    =  63.11    1   9   77.96(  66)    0   0  |    0   1  |   63.00  257 |   63.10  255 |   63.58  247 |   61.25  286  SOUTHLAND
 257  Loyola Maryland         =  63.01    3   5   66.36( 297)    0   0  |    0   0  |   63.03  255 |   63.01  257 |   62.96  262 |   61.88  281  PATRIOT
 258  Nevada                  =  62.99    1   9   72.51( 161)    0   0  |    0   0  |   62.96  258 |   62.89  261 |   63.30  251 |   60.19  296  MOUNTAIN WEST
 259  Cal State Northridge    =  62.96    3   4   71.77( 187)    0   0  |    0   0  |   62.89  261 |   62.94  258 |   63.27  253 |   65.36  236  BIG WEST
 260  Incarnate Word          =  62.90    3   5   73.47( 147)    0   0  |    0   0  |   62.94  259 |   62.68  262 |   63.15  258 |   66.80  219  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 261  Yale                    =  62.88    5   4   62.38( 339)    0   0  |    0   0  |   62.91  260 |   62.91  260 |   62.70  264 |   63.56  258  IVY
 262  Wyoming                 =  62.39    3   6   76.46(  84)    0   0  |    0   2  |   62.25  262 |   62.31  263 |   63.13  259 |   68.63  205  MOUNTAIN WEST
 263  Stetson                 =  62.24    2   7   75.72(  96)    0   1  |    0   3  |   62.11  263 |   62.03  266 |   63.20  257 |   63.74  253  ATLANTIC SUN
 264  Hampton                 =  62.15    1   6   73.30( 150)    0   0  |    0   0  |   61.54  274 |   63.88  244 |   61.57  275 |   58.17  308  CAA
 265  UL Monroe               =  62.14    1   8   71.24( 201)    0   0  |    0   2  |   61.93  265 |   62.10  264 |   63.12  260 |   60.41  293  SUN BELT
 266  Samford                 =  62.05    2   6   78.02(  65)    0   0  |    0   2  |   62.03  264 |   61.98  267 |   62.26  270 |   63.62  256  SOCON
 267  San José State          =  61.82    4   5   72.49( 162)    0   2  |    0   3  |   61.89  266 |   61.90  271 |   61.34  278 |   64.21  249  MOUNTAIN WEST
 268  Quinnipiac              =  61.81    2   7   67.45( 275)    0   0  |    0   1  |   61.57  273 |   61.93  269 |   62.62  266 |   64.11  250  METRO
 269  Norfolk State           =  61.81    3   4   75.87(  91)    0   1  |    0   2  |   61.59  271 |   62.03  265 |   62.32  269 |   71.31  172  MEAC
 270  Utah State              =  61.77    2   9   78.18(  60)    0   2  |    0   3  |   61.67  270 |   61.92  270 |   61.89  273 |   61.61  283  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 271  Wofford                 =  61.76    4   5   69.50( 239)    0   0  |    0   1  |   61.59  272 |   61.66  273 |   62.66  265 |   65.48  233  SOCON
 272  Jackson State           =  61.74    1   5   77.31(  73)    0   0  |    0   1  |   61.73  268 |   61.75  272 |   61.75  274 |   59.92  298  SWAC
 273  Northeastern            =  61.67    3   5   64.03( 326)    0   0  |    0   0  |   61.74  267 |   61.66  274 |   61.38  277 |   59.38  302  CAA
 274  Indiana State           =  61.63    6   5   62.66( 337)    0   0  |    0   0  |   61.71  269 |   61.93  268 |   60.74  284 |   63.61  257  MVC
 275  West Georgia            =  61.39    6   2   55.17( 363)    0   0  |    0   1  |   61.27  276 |   61.07  281 |   62.55  267 |   66.97  218  UAC
 276  Northern Arizona        =  61.32    0   7   83.87(  14)    0   1  |    0   2  |   61.46  275 |   61.40  275 |   60.56  287 |   60.44  291  BIG SKY
 277  Denver                  =  61.26    2   7   74.95( 115)    0   1  |    0   2  |   61.03  279 |   61.35  276 |   62.12  271 |   61.35  285  WCC
 278  Central Michigan        =  61.22    2   7   83.38(  17)    0   3  |    0   4  |   60.95  281 |   60.93  286 |   62.95  263 |   70.68  178  MAC
 279  Western Carolina        =  61.16    6   2   55.87( 361)    0   0  |    0   0  |   61.24  277 |   61.33  277 |   60.51  289 |   60.28  295  SOCON
 280  Alabama A&M             =  61.09    2   5   79.93(  39)    0   1  |    0   3  |   60.92  282 |   60.99  284 |   61.98  272 |   65.28  239  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 281  Omaha                   =  60.98    4   6   70.42( 218)    0   1  |    0   1  |   61.10  278 |   61.23  278 |   59.94  292 |   60.78  288  SUMMIT
 282  Morehead State          =  60.93    0  10   71.32( 198)    0   2  |    0   2  |   60.91  283 |   61.04  282 |   60.81  283 |   55.28  329  OVC
 283  Marist                  =  60.91    2   8   67.96( 267)    0   0  |    0   0  |   60.98  280 |   60.92  287 |   60.59  286 |   58.42  305  METRO
 284  Mercer                  =  60.91    6   2   59.08( 358)    0   0  |    0   1  |   60.73  285 |   61.10  280 |   61.32  279 |   68.45  206  SOCON
 285  South Alabama           =  60.66    3   7   69.24( 247)    0   1  |    0   1  |   60.27  289 |   61.11  279 |   61.50  276 |   64.23  248  SUN BELT
 286  Canisius                =  60.66    4   6   67.49( 274)    0   0  |    0   1  |   60.83  284 |   60.64  290 |   59.95  291 |   60.03  297  METRO
 287  Fordham                 =  60.59    5   5   59.97( 355)    0   1  |    0   1  |   60.44  287 |   60.72  288 |   60.94  281 |   62.44  273  A10
 288  Dartmouth               =  60.57    4   4   60.87( 352)    0   0  |    0   0  |   60.69  286 |   60.70  289 |   59.83  293 |   60.28  294  IVY
 289  Little Rock             =  60.55    2   8   73.94( 135)    0   1  |    0   1  |   60.35  288 |   61.01  283 |   60.54  288 |   63.63  255  UAC
 290  Jacksonville State      =  60.44    1   5   67.58( 272)    0   0  |    0   0  |   60.12  292 |   60.93  285 |   60.89  282 |   63.06  265  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 291  Eastern Illinois        =  60.09    2  10   77.57(  70)    0   1  |    0   2  |   60.21  290 |   60.00  292 |   59.76  294 |   58.31  307  OVC
 292  SIU Edwardsville        =  60.08    3   6   69.97( 225)    0   1  |    0   1  |   60.12  291 |   60.16  291 |   59.73  295 |   63.24  263  OVC
 293  UC Riverside            =  59.89    0   7   74.00( 134)    0   0  |    0   0  |   59.69  294 |   59.71  296 |   61.08  280 |   59.17  303  BIG WEST
 294  Campbell                =  59.86    2   8   69.88( 229)    0   0  |    0   1  |   59.70  293 |   59.76  294 |   60.74  285 |   62.07  279  CAA
 295  UNC Greensboro          =  59.67    3   5   63.95( 327)    0   0  |    0   2  |   59.58  296 |   59.62  298 |   60.14  290 |   59.68  300  SOCON
 296  Winthrop                =  59.66    2   7   71.95( 181)    0   0  |    0   2  |   59.62  295 |   59.81  293 |   59.60  296 |   55.84  325  BIG SOUTH
 297  Northern Illinois       =  59.53    3   6   65.24( 315)    0   0  |    0   0  |   59.52  297 |   59.63  297 |   59.35  301 |   60.46  290  HORIZON
 298  Portland State          =  59.08    0  10   75.41( 104)    0   0  |    0   0  |   59.17  298 |   59.18  300 |   58.51  308 |   53.98  334  BIG SKY
 299  Buffalo                 =  59.07    4   6   67.33( 279)    0   0  |    0   1  |   58.97  302 |   59.72  295 |   58.27  311 |   62.04  280  MAC
 300  South Carolina Upstate  =  59.03    5   3   61.94( 344)    0   0  |    0   1  |   59.15  299 |   59.03  301 |   58.52  307 |   62.54  272  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 301  Bethune-Cookman         =  59.03    3   4   63.70( 331)    0   0  |    0   1  |   59.13  300 |   59.25  299 |   58.17  312 |   56.47  316  SWAC
 302  Cornell                 =  58.97    5   6   61.37( 350)    0   1  |    0   2  |   58.87  305 |   58.99  302 |   59.35  299 |   61.07  287  IVY
 303  Wright State            =  58.93    1   7   69.05( 249)    0   1  |    0   1  |   58.88  304 |   58.93  304 |   59.15  303 |   57.78  311  HORIZON
 304  Saint Mary's            =  58.90    1   9   72.76( 157)    0   0  |    0   0  |   58.80  306 |   58.88  305 |   59.35  300 |   62.31  275  WCC
 305  Cal State Bakersfield   =  58.90    1   7   73.60( 144)    0   1  |    0   2  |   58.99  301 |   58.79  306 |   58.70  306 |   56.94  313  BIG WEST
 306  Northwestern State      =  58.75    2   6   85.42(  10)    0   3  |    0   3  |   58.61  307 |   58.98  303 |   58.92  305 |   66.41  223  SOUTHLAND
 307  Southeast Missouri Stat =  58.74    2  10   77.81(  69)    0   2  |    0   2  |   58.96  303 |   57.84  311 |   59.50  298 |   63.08  264  OVC
 308  Lipscomb                =  58.74    1   7   78.43(  55)    0   1  |    0   2  |   58.54  308 |   58.77  307 |   59.53  297 |   59.05  304  ATLANTIC SUN
 309  Grambling               =  58.38    1   9   78.58(  52)    0   1  |    0   3  |   58.48  309 |   58.20  310 |   58.29  310 |   57.89  310  SWAC
 310  UT Martin               =  58.37    2   7   78.56(  53)    0   0  |    0   3  |   58.26  310 |   58.25  309 |   59.10  304 |   65.02  243  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 311  Kennesaw State          =  57.97    2   5   69.07( 248)    0   0  |    0   1  |   57.49  313 |   58.38  308 |   59.25  302 |   62.82  268  CUSA
 312  Rider                   =  57.91    3   5   62.30( 341)    0   0  |    0   0  |   58.09  311 |   57.38  315 |   58.14  313 |   56.51  314  METRO
 313  Mercyhurst              =  57.65    2   7   63.95( 328)    0   1  |    0   1  |   57.70  312 |   57.79  312 |   57.16  316 |   53.18  339  NEC
 314  Utah Tech               =  57.49    1   6   72.18( 172)    0   0  |    0   0  |   57.46  314 |   57.39  314 |   57.81  314 |   60.44  292  BIG SKY
 315  Maryland Eastern Shore  =  57.43    1  10   82.50(  21)    0   0  |    0   4  |   57.13  317 |   57.61  313 |   58.36  309 |   62.25  276  MEAC
 316  American University     =  57.19    1   8   69.45( 240)    0   0  |    0   1  |   57.16  316 |   57.30  317 |   57.12  317 |   53.67  337  PATRIOT
 317  Long Island University  =  57.18    2   8   68.95( 251)    0   0  |    0   0  |   57.16  315 |   57.37  316 |   56.93  318 |   55.88  323  NEC
 318  Georgia State           =  56.88    0   9   72.72( 158)    0   2  |    0   2  |   56.74  318 |   56.77  319 |   57.71  315 |   55.60  327  SUN BELT
 319  Northern Kentucky       =  56.71    1   9   77.95(  67)    0   2  |    0   3  |   56.56  319 |   56.94  318 |   56.91  319 |   61.75  282  HORIZON
 320  Coppin State            =  56.39    2   9   75.80(  93)    0   2  |    0   3  |   56.47  320 |   56.37  322 |   56.04  323 |   59.84  299  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 321  Valparaiso              =  56.36    1   8   68.98( 250)    0   1  |    0   1  |   56.35  321 |   56.55  320 |   56.03  324 |   51.60  346  MVC
 322  Texas A&M-Corpus Christ =  55.96    2   4   72.41( 163)    0   1  |    0   1  |   55.77  323 |   56.51  321 |   55.74  326 |   56.09  322  SOUTHLAND
 323  SE Louisiana            =  55.88    2   7   81.47(  27)    0   3  |    0   3  |   55.72  324 |   56.03  323 |   56.30  322 |   56.29  319  SOUTHLAND
 324  Arkansas-Pine Bluff     =  55.83    1   8   78.40(  56)    0   0  |    0   1  |   56.00  322 |   55.76  324 |   55.26  328 |   56.33  318  SWAC
 325  Alabama State           =  55.79    0   6   74.69( 118)    0   0  |    0   1  |   55.67  325 |   55.74  325 |   56.41  321 |   55.60  328  SWAC
 326  Boston University       =  55.51    2   8   62.09( 342)    0   0  |    0   0  |   55.43  326 |   55.47  327 |   55.95  325 |   54.84  331  PATRIOT
 327  New Haven               =  55.28    2   8   64.25( 323)    0   1  |    0   1  |   55.33  327 |   55.28  328 |   55.06  330 |   51.24  348  NEC
 328  Manhattan               =  55.04    2   7   62.34( 340)    0   0  |    0   0  |   54.90  329 |   55.71  326 |   54.42  333 |   56.36  317  METRO
 329  Merrimack               =  54.93    0   9   71.97( 180)    0   0  |    0   1  |   54.67  331 |   54.66  332 |   56.50  320 |   56.48  315  METRO
 330  Houston Christian       =  54.82    0   9   78.13(  61)    0   0  |    0   0  |   54.71  330 |   54.69  331 |   55.55  327 |   53.46  338  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 331  Lafayette               =  54.72    1   8   62.02( 343)    0   0  |    0   2  |   54.99  328 |   54.09  333 |   54.75  332 |   51.71  344  PATRIOT
 332  UMass Lowell            =  54.66    6   4   55.22( 362)    0   0  |    0   0  |   54.42  332 |   54.89  329 |   55.24  329 |   57.70  312  AM. EAST
 333  Evansville              =  54.47    1   9   68.32( 257)    0   1  |    0   1  |   54.19  333 |   54.82  330 |   55.05  331 |   56.19  320  MVC
 334  Cal Poly                =  53.66    1   5   76.82(  79)    0   2  |    0   2  |   53.78  334 |   53.62  334 |   53.22  337 |   55.85  324  BIG WEST
 335  Florida A&M             =  53.38    0   7   73.20( 152)    0   0  |    0   1  |   53.08  337 |   53.54  335 |   54.39  334 |   49.73  354  SWAC
 336  North Dakota            =  53.22    2   5   68.46( 254)    0   1  |    0   1  |   53.15  335 |   53.19  336 |   53.58  335 |   57.91  309  SUMMIT
 337  Tennessee State         =  52.69    2   7   71.81( 185)    0   2  |    0   3  |   53.10  336 |   51.93  341 |   52.36  338 |   54.78  332  OVC
 338  Queens University       =  52.59    2   6   64.32( 322)    0   1  |    0   2  |   52.52  338 |   53.07  337 |   51.98  344 |   54.88  330  ATLANTIC SUN
 339  Colgate                 =  52.34    2   5   61.68( 346)    0   0  |    0   0  |   52.09  340 |   52.41  339 |   53.29  336 |   56.14  321  PATRIOT
 340  Saint Peter's           =  52.28    1   8   74.13( 132)    0   0  |    0   1  |   52.24  339 |   52.50  338 |   52.06  342 |   51.84  342  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 341  Long Beach State        =  52.05    0   8   78.04(  64)    0   0  |    0   1  |   52.06  341 |   52.04  340 |   51.99  343 |   53.86  335  BIG WEST
 342  West Florida            =  51.70    1   7   66.97( 287)    0   0  |    0   0  |   51.68  343 |   51.67  342 |   51.88  345 |   51.97  341  ATLANTIC SUN
 343  Morgan State            =  51.69    0  10   86.84(   6)    0   3  |    0   4  |   51.73  342 |   51.36  343 |   52.12  340 |   51.21  349  MEAC
 344  Le Moyne                =  51.22    2   7   68.14( 264)    0   1  |    0   2  |   51.33  344 |   50.51  345 |   52.12  339 |   51.52  347  NEC
 345  Alcorn State            =  50.94    0   5   83.47(  16)    0   1  |    0   2  |   50.82  345 |   50.80  344 |   51.74  346 |   55.75  326  SWAC
 346  Stonehill               =  50.33    1   8   70.12( 223)    0   1  |    0   1  |   50.49  346 |   49.70  348 |   50.80  347 |   54.03  333  NEC
 347  Mount St. Mary's        =  50.13    1   8   73.42( 148)    0   1  |    0   2  |   49.77  348 |   49.89  347 |   52.11  341 |   58.38  306  METRO
 348  Gardner-Webb            =  50.06    0   9   65.74( 311)    0   0  |    0   2  |   49.97  347 |   50.11  346 |   50.34  348 |   48.03  357  BIG SOUTH
 349  Central Connecticut     =  49.23    3   8   65.26( 314)    0   0  |    0   0  |   49.43  349 |   48.71  350 |   49.34  349 |   51.75  343  NEC
 350  Delaware State          =  47.91    1   8   71.26( 200)    0   0  |    0   0  |   47.42  352 |   49.07  349 |   47.88  351 |   52.37  340  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 351  South Carolina State    =  47.83    3   7   60.34( 354)    0   0  |    0   0  |   47.97  350 |   47.24  353 |   48.31  350 |   49.96  353  MEAC
 352  Presbyterian            =  47.41    0   8   69.33( 244)    0   0  |    0   0  |   47.50  351 |   47.46  352 |   46.89  353 |   40.69  362  BIG SOUTH
 353  UNC Asheville           =  47.19    1   8   63.76( 330)    0   0  |    0   1  |   47.19  353 |   47.50  351 |   46.63  354 |   50.34  352  BIG SOUTH
 354  North Carolina Central  =  46.29    0  11   77.48(  71)    0   1  |    0   3  |   46.13  354 |   46.60  354 |   46.39  355 |   50.66  350  MEAC
 355  Texas Southern          =  46.14    0  11   86.19(   8)    0   3  |    0   3  |   45.83  355 |   46.46  355 |   46.90  352 |   51.63  345  SWAC
 356  Charleston Southern     =  44.25    1  11   68.45( 255)    0   0  |    0   0  |   44.02  356 |   44.77  356 |   44.29  356 |   50.41  351  BIG SOUTH
 357  Bellarmine              =  43.03    0   8   78.82(  51)    0   2  |    0   2  |   43.14  357 |   42.65  357 |   43.30  357 |   39.84  363  ATLANTIC SUN
 358  LSU New Orleans         =  41.44    0   9   73.84( 136)    0   0  |    0   1  |   40.73  360 |   42.38  358 |   42.69  358 |   45.38  358  SOUTHLAND
 359  Prairie View A&M        =  41.13    0   4   77.34(  72)    0   1  |    0   1  |   40.99  358 |   40.93  362 |   42.14  360 |   43.34  361  SWAC
 360  Chicago State           =  41.10    1   9   69.72( 234)    0   1  |    0   1  |   40.90  359 |   41.52  359 |   41.14  362 |   49.26  355  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 09
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.65]       [  3.66]       [  3.74]       [  3.29]
 361  Niagara                 =  40.88    1   9   64.19( 325)    0   1  |    0   1  |   40.58  361 |   41.23  361 |   41.54  361 |   44.56  359  METRO
 362  Wagner                  =  40.53    0   7   70.45( 216)    0   0  |    0   2  |   39.72  362 |   41.34  360 |   42.48  359 |   48.44  356  NEC
 363  Mississippi Valley Stat =  37.70    0  10   65.83( 309)    0   0  |    0   0  |   36.92  363 |   39.23  363 |   38.18  363 |   43.41  360  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.69     16   LSU
   2  BIG TEN                     96.41     18   Michigan
   3  ACC                         89.77     18   Notre Dame
   4  BIG 12                      88.53     16   TCU
   5  BIG EAST                    84.84     11   UConn
   6  PAC-12                      75.35      9   Gonzaga
   7  A10                         74.47     14   Rhode Island
   8  IVY                         74.36      8   Columbia
   9  AMERICAN                    73.96     13   Rice
  10  WCC                         71.86     10   Santa Clara
  11  SUN BELT                    70.94     14   James Madison
  12  BIG SKY                     70.71     11   Montana State
  13  SUMMIT                      69.96      8   South Dakota State
  14  MVC                         69.85     11   Murray State
  15  MOUNTAIN WEST               69.77     10   UNLV
  16  MAC                         69.65     12   Miami (OH)
  17  CUSA                        69.13     10   Missouri State
  18  UAC                         68.63      9   Abilene Christian
  19  CAA                         68.44     13   Monmouth
  20  BIG WEST                    66.93     12   California Baptist
  21  AM. EAST                    66.84      9   Binghamton
  22  HORIZON                     66.05     12   Green Bay
  23  SOCON                       65.06      9   Furman
  24  PATRIOT                     63.81     10   Army
  25  OVC                         61.94      9   Southern Indiana
  26  ATLANTIC SUN                60.69      8   Florida Gulf Coast
  27  SOUTHLAND                   60.06     12   East Texas A&M
  28  METRO                       59.84     13   Fairfield
  29  BIG SOUTH                   58.22      9   High Point
  30  MEAC                        55.21      8   Howard
  31  SWAC                        53.81     12   Southern
  32  NEC                         52.36      9   Fairleigh Dickinson
```
