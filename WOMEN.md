# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-19. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 19 Saturday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.51 = 8.5 points. The chance of winning is about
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
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
   1  Michigan                = 121.86   11   0   80.62(  37)    3   0  |    5   0  |  122.09    1 |  121.48    1 |  121.57    1 |  112.65    4  BIG TEN
   2  South Carolina          = 121.12   14   0   89.64(   4)    6   0  |    8   0  |  121.20    3 |  121.05    2 |  120.88    2 |  121.21    1  SEC
   3  LSU                     = 120.91   13   0   66.53( 298)    0   0  |    2   0  |  121.37    2 |  120.53    3 |  119.62    3 |  115.92    3  SEC
   4  Texas                   = 115.71   14   0   75.29(  94)    4   0  |    4   0  |  115.55    4 |  116.14    4 |  115.60    4 |  117.90    2  SEC
   5  UConn                   = 114.80    9   4  101.08(   1)    5   4  |    5   4  |  114.90    5 |  114.91    5 |  114.15    5 |  110.65    5  BIG EAST
   6  USC                     = 112.06   12   1   83.44(  18)    3   1  |    4   1  |  112.48    6 |  111.99    6 |  110.37    6 |  104.98    9  BIG TEN
   7  Notre Dame              = 107.70   11   1   82.89(  23)    2   1  |    3   1  |  108.01    7 |  107.68    7 |  106.41    9 |  105.12    8  ACC
   8  Duke                    = 107.14    7   4   90.60(   3)    1   3  |    2   4  |  107.20    8 |  107.22    8 |  106.76    8 |  103.06   12  ACC
   9  UCLA                    = 106.55   10   2   84.09(  12)    1   2  |    4   2  |  106.56    9 |  106.40    9 |  106.80    7 |  110.46    6  BIG TEN
  10  Kentucky                = 105.99   12   0   67.90( 272)    1   0  |    3   0  |  106.03   10 |  106.21   10 |  105.42   10 |  105.29    7  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
  11  Louisville              = 105.41   13   2   69.94( 212)    1   2  |    2   2  |  105.50   11 |  105.31   11 |  105.23   11 |  103.53   10  ACC
  12  Oklahoma                = 104.45   11   2   71.99( 162)    1   1  |    4   1  |  104.49   14 |  104.75   12 |  103.74   13 |  101.41   15  SEC
  13  Tennessee               = 104.44   12   3   73.52( 127)    1   2  |    1   3  |  104.69   13 |  103.97   15 |  104.23   12 |   96.93   26  SEC
  14  Illinois                = 104.35   11   0   67.84( 275)    0   0  |    1   0  |  104.70   12 |  104.15   14 |  103.21   15 |   96.98   25  BIG TEN
  15  Iowa                    = 103.92   11   1   78.95(  46)    2   1  |    4   1  |  104.03   15 |  103.90   16 |  103.50   14 |  103.35   11  BIG TEN
  16  Maryland                = 103.86   10   3   75.33(  93)    0   3  |    1   3  |  103.89   16 |  104.29   13 |  102.90   17 |   99.52   20  BIG TEN
  17  Vanderbilt              = 103.15   11   2   69.13( 239)    0   2  |    0   2  |  103.17   17 |  103.24   17 |  102.92   16 |   98.83   21  SEC
  18  TCU                     = 102.80   13   1   69.10( 240)    0   1  |    1   1  |  103.00   18 |  102.99   18 |  101.64   18 |  102.04   14  BIG 12
  19  Ohio State              = 102.06   10   2   74.66( 104)    0   2  |    1   2  |  102.26   19 |  102.12   19 |  101.08   19 |  100.71   18  BIG TEN
  20  Nebraska                = 101.03   10   1   64.62( 323)    0   1  |    0   1  |  101.26   20 |  101.10   20 |   99.87   21 |   96.28   27  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
  21  Washington              = 100.53   11   1   73.36( 134)    1   1  |    1   1  |  100.84   21 |   99.67   22 |  100.84   20 |   97.15   24  BIG TEN
  22  Baylor                  =  99.76   11   2   68.09( 266)    0   2  |    0   2  |   99.88   22 |   99.77   21 |   99.23   22 |   92.35   34  BIG 12
  23  Oklahoma State          =  99.17   10   4   75.19(  96)    0   3  |    1   3  |   99.16   23 |   99.17   23 |   99.19   23 |   90.22   40  BIG 12
  24  Michigan State          =  98.60   12   1   68.11( 265)    0   0  |    0   1  |   98.64   24 |   98.58   24 |   98.47   25 |   98.71   22  BIG TEN
  25  Minnesota               =  98.22   13   0   73.51( 128)    0   0  |    0   0  |   98.27   25 |   98.11   26 |   98.27   26 |  102.26   13  BIG TEN
  26  North Carolina          =  98.10   11   3   81.21(  33)    0   3  |    2   3  |   97.98   26 |   98.38   25 |   98.11   27 |   99.85   19  ACC
  27  West Virginia           =  97.89   11   1   77.24(  63)    0   1  |    0   1  |   97.79   27 |   97.77   27 |   98.52   24 |  100.78   17  BIG 12
  28  Virginia Tech           =  97.31   13   0   70.34( 200)    3   0  |    3   0  |   97.38   28 |   97.31   28 |   97.03   29 |  101.40   16  ACC
  29  Ole Miss                =  96.17   10   1   65.43( 309)    0   1  |    1   1  |   96.19   29 |   95.61   30 |   97.14   28 |   97.93   23  SEC
  30  Alabama                 =  96.00   12   2   59.91( 356)    0   0  |    0   1  |   95.88   30 |   95.97   29 |   96.52   30 |   90.25   39  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
  31  Mississippi State       =  94.91   11   1   70.62( 196)    0   1  |    2   1  |   94.99   31 |   95.09   31 |   94.25   32 |   94.14   31  SEC
  32  NC State                =  94.85    9   5   83.23(  19)    0   2  |    0   4  |   94.93   32 |   94.77   32 |   94.67   31 |   92.05   35  ACC
  33  Miami                   =  93.38   10   3   71.85( 166)    0   3  |    1   3  |   93.71   33 |   92.67   33 |   93.29   33 |   90.70   38  ACC
  34  Oregon                  =  92.19   10   5   78.79(  47)    0   1  |    2   3  |   92.22   35 |   91.91   36 |   92.62   34 |   87.90   46  BIG TEN
  35  Indiana                 =  92.11   11   2   71.27( 182)    0   0  |    0   1  |   92.31   34 |   92.25   34 |   91.01   36 |   86.83   51  BIG TEN
  36  Arizona State           =  92.08   14   0   69.52( 225)    0   0  |    0   0  |   92.11   36 |   92.10   35 |   91.93   35 |   94.36   29  BIG 12
  37  Butler                  =  91.43   14   0   67.09( 293)    0   0  |    0   0  |   91.68   37 |   91.55   37 |   90.15   40 |   88.18   44  BIG EAST
  38  California              =  90.84   12   0   71.23( 183)    0   0  |    0   0  |   90.98   38 |   90.93   38 |   90.07   41 |   93.82   32  ACC
  39  Clemson                 =  90.54   12   2   66.62( 297)    0   2  |    0   2  |   90.60   40 |   90.59   39 |   90.18   39 |   91.45   36  ACC
  40  BYU                     =  90.53   13   2   71.86( 165)    0   0  |    0   1  |   90.64   39 |   90.33   41 |   90.42   37 |   87.90   45  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
  41  Columbia                =  90.25   11   3   83.84(  15)    0   3  |    1   3  |   90.20   42 |   90.34   40 |   90.31   38 |   94.29   30  IVY
  42  St. John's              =  90.06   10   3   73.93( 119)    0   2  |    0   2  |   90.27   41 |   90.29   42 |   88.71   47 |   84.40   65  BIG EAST
  43  Wisconsin               =  89.56    9   4   67.57( 285)    0   1  |    0   1  |   89.66   43 |   89.62   44 |   89.02   43 |   80.67   90  BIG TEN
  44  Georgia                 =  89.22   10   3   69.70( 218)    0   0  |    0   2  |   89.19   44 |   89.21   45 |   89.37   42 |   87.41   47  SEC
  45  Virginia                =  89.09    9   4   73.42( 132)    0   1  |    0   2  |   88.93   45 |   90.16   43 |   87.77   53 |   84.71   60  ACC
  46  Montana State           =  88.78    5   3   85.58(   6)    0   2  |    1   2  |   88.83   46 |   88.75   46 |   88.58   48 |   86.43   53  BIG SKY
  47  Princeton               =  88.72   11   3   82.04(  26)    0   1  |    0   1  |   88.73   47 |   88.67   47 |   88.77   45 |   91.21   37  IVY
  48  Colorado                =  88.70   12   0   69.91( 213)    0   0  |    2   0  |   88.71   48 |   88.64   48 |   88.79   44 |   95.64   28  BIG 12
  49  Fairfield               =  88.66    9   4   79.10(  44)    0   0  |    1   2  |   88.65   49 |   88.63   49 |   88.77   46 |   85.83   57  METRO
  50  Utah                    =  88.14    9   3   69.57( 224)    0   1  |    0   2  |   88.19   50 |   88.16   50 |   87.87   52 |   83.45   72  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
  51  Syracuse                =  87.85   11   1   69.03( 243)    1   0  |    2   0  |   87.89   51 |   87.77   53 |   87.88   51 |   93.48   33  ACC
  52  Iowa State              =  87.80   11   3   67.73( 279)    0   2  |    0   2  |   87.76   53 |   87.59   54 |   88.36   49 |   90.00   41  BIG 12
  53  Rhode Island            =  87.79    7   5   77.21(  64)    0   0  |    0   4  |   87.83   52 |   87.94   51 |   87.38   54 |   83.11   76  A10
  54  Texas Tech              =  87.36    9   3   73.50( 130)    0   0  |    0   2  |   87.42   54 |   87.21   57 |   87.36   55 |   89.91   42  BIG 12
  55  Villanova               =  87.26    7   6   84.61(  11)    0   2  |    1   4  |   87.31   55 |   87.30   56 |   86.96   58 |   87.29   48  BIG EAST
  56  Green Bay               =  87.23    8   3   81.00(  34)    0   2  |    2   2  |   87.30   56 |   87.30   55 |   86.80   59 |   85.86   56  HORIZON
  57  Kansas State            =  87.08   12   3   73.70( 125)    0   1  |    0   2  |   87.22   58 |   86.31   61 |   87.92   50 |   88.51   43  BIG 12
  58  Florida State           =  87.01   11   2   71.04( 189)    0   1  |    1   1  |   87.04   59 |   86.95   58 |   87.02   57 |   86.07   54  ACC
  59  Florida                 =  86.96    8   4   73.97( 118)    0   0  |    0   2  |   86.70   60 |   87.78   52 |   86.57   60 |   84.51   63  SEC
  60  Harvard                 =  86.96    8   5   81.87(  28)    0   2  |    0   3  |   87.29   57 |   86.51   59 |   86.37   61 |   85.87   55  IVY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
  61  James Madison           =  86.22    9   5   73.39( 133)    0   0  |    0   2  |   86.30   61 |   85.43   65 |   87.34   56 |   82.65   79  SUN BELT
  62  Rutgers                 =  86.12   12   2   66.24( 303)    0   1  |    1   1  |   86.25   62 |   86.31   60 |   85.20   66 |   84.35   66  BIG TEN
  63  Auburn                  =  85.75   10   2   74.34( 110)    0   0  |    1   0  |   85.82   63 |   85.84   62 |   85.25   65 |   87.22   49  SEC
  64  Kansas                  =  85.71    9   4   74.17( 114)    0   2  |    0   2  |   85.76   64 |   85.55   63 |   85.77   63 |   84.27   67  BIG 12
  65  Louisiana Tech          =  85.50   10   3   70.23( 203)    0   0  |    0   2  |   85.49   65 |   85.49   64 |   85.59   64 |   84.07   69  SUN BELT
  66  Richmond                =  85.22   10   2   70.70( 194)    0   0  |    1   1  |   85.14   67 |   85.10   67 |   85.79   62 |   86.90   50  A10
  67  South Dakota State      =  85.20    6   5   84.92(   9)    0   3  |    0   4  |   85.28   66 |   85.36   66 |   84.55   68 |   85.71   58  SUMMIT
  68  Seton Hall              =  84.55    7   8   83.73(  17)    0   2  |    1   6  |   84.47   68 |   84.51   68 |   84.96   67 |   81.38   83  BIG EAST
  69  South Florida           =  84.05    9   3   72.54( 151)    0   0  |    0   0  |   83.91   71 |   84.48   69 |   83.91   70 |   83.40   73  AMERICAN
  70  Rice                    =  84.04   10   2   71.35( 178)    0   0  |    0   1  |   84.17   69 |   83.97   70 |   83.64   72 |   86.77   52  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
  71  Davidson                =  83.89    6   7   79.05(  45)    0   2  |    0   5  |   83.75   72 |   83.96   71 |   84.34   69 |   77.20  111  A10
  72  Miami (OH)              =  83.69    8   3   74.87( 101)    0   1  |    0   1  |   83.92   70 |   83.72   72 |   82.64   76 |   83.56   71  MAC
  73  UNLV                    =  83.46    6   5   81.25(  32)    0   2  |    0   4  |   83.63   73 |   83.44   74 |   82.75   75 |   81.94   80  MOUNTAIN WEST
  74  Illinois State          =  83.18    8   3   74.90( 100)    0   0  |    0   1  |   83.36   74 |   83.32   75 |   82.16   80 |   81.42   82  MVC
  75  Idaho                   =  83.03    9   1   67.82( 276)    0   0  |    0   0  |   82.96   77 |   83.55   73 |   82.38   78 |   83.01   78  BIG SKY
  76  Oregon State            =  83.02    8   4   78.03(  55)    0   1  |    3   1  |   82.89   78 |   82.95   77 |   83.72   71 |   83.06   77  PAC-12
  77  Arizona                 =  82.99   10   3   74.07( 117)    0   2  |    0   3  |   83.01   76 |   82.89   78 |   83.10   74 |   84.52   62  BIG 12
  78  Saint Joseph's          =  82.97    4   5   85.54(   7)    0   2  |    0   3  |   83.08   75 |   83.00   76 |   82.43   77 |   81.59   81  A10
  79  Gonzaga                 =  82.52    7   6   77.69(  59)    0   1  |    0   3  |   82.36   81 |   82.48   79 |   83.30   73 |   81.23   84  PAC-12
  80  Murray State            =  82.33    9   4   68.99( 245)    0   0  |    0   2  |   82.40   79 |   82.25   80 |   82.20   79 |   79.42   98  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
  81  Pennsylvania            =  81.97    9   3   73.24( 139)    0   1  |    0   2  |   82.05   83 |   82.13   81 |   81.29   85 |   84.16   68  IVY
  82  Portland                =  81.91    6   5   74.76( 103)    0   0  |    0   4  |   82.08   82 |   81.93   83 |   81.17   86 |   76.12  121  WCC
  83  Abilene Christian       =  81.82    7   1   68.03( 269)    0   1  |    0   1  |   81.97   84 |   81.97   82 |   80.89   87 |   81.17   85  UAC
  84  Missouri                =  81.72   10   4   67.31( 289)    0   1  |    0   1  |   81.87   85 |   81.57   85 |   81.33   83 |   79.94   95  SEC
  85  Georgia Tech            =  81.62    6   7   81.36(  31)    0   1  |    1   6  |   81.70   86 |   81.60   84 |   81.31   84 |   78.94  100  ACC
  86  George Mason            =  81.58   10   4   76.01(  86)    0   1  |    0   2  |   81.58   87 |   81.52   87 |   81.74   81 |   84.57   61  A10
  87  Pittsburgh              =  81.28    9   2   60.17( 354)    0   0  |    0   0  |   82.37   80 |   80.17   92 |   78.66  101 |   72.24  156  ACC
  88  North Dakota State      =  81.11    3   6   81.63(  29)    0   0  |    0   2  |   81.00   88 |   81.01   88 |   81.73   82 |   77.48  109  SUMMIT
  89  Creighton               =  80.95    6   5   80.39(  38)    0   2  |    0   2  |   80.83   89 |   81.55   86 |   80.31   88 |   80.69   89  BIG EAST
  90  Santa Clara             =  80.48    8   3   76.58(  74)    0   1  |    0   2  |   80.44   92 |   80.90   89 |   79.86   90 |   85.55   59  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
  91  Fresno State            =  80.46    9   1   67.71( 280)    0   0  |    0   1  |   80.55   90 |   80.33   91 |   80.30   89 |   81.14   86  PAC-12
  92  Temple                  =  80.36    8   2   78.11(  53)    0   0  |    0   1  |   80.55   91 |   80.50   90 |   79.32   96 |   84.45   64  AMERICAN
  93  Arkansas                =  79.82   11   1   67.98( 270)    0   0  |    0   0  |   80.25   93 |   78.94   99 |   79.61   94 |   83.28   74  SEC
  94  Georgetown              =  79.79    7   7   73.11( 141)    0   0  |    0   3  |   79.97   94 |   79.46   94 |   79.63   93 |   73.91  139  BIG EAST
  95  Missouri State          =  79.41    8   5   73.28( 138)    0   1  |    0   1  |   79.65   95 |   79.22   96 |   78.72  100 |   76.68  115  CUSA
  96  Tulane                  =  79.13   10   1   59.34( 358)    0   0  |    0   1  |   79.32   96 |   79.47   93 |   77.69  106 |   80.40   91  AMERICAN
  97  Colorado State          =  79.10    9   4   66.24( 302)    0   0  |    0   2  |   78.90   97 |   79.17   97 |   79.82   91 |   77.81  105  PAC-12
  98  Stanford                =  79.05    6   7   83.19(  20)    0   1  |    0   4  |   78.78  101 |   79.45   95 |   79.46   95 |   83.65   70  ACC
  99  Cincinnati              =  78.89    9   4   72.15( 159)    0   1  |    0   1  |   78.84  100 |   78.53  104 |   79.75   92 |   80.04   93  BIG 12
 100  Marshall                =  78.85    9   3   71.61( 170)    0   2  |    0   2  |   78.86   98 |   78.88  100 |   78.74   99 |   83.18   75  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 101  Northwestern            =  78.68    9   5   75.04(  98)    0   0  |    1   1  |   78.63  103 |   78.56  102 |   79.15   98 |   79.53   97  BIG TEN
 102  Tulsa                   =  78.61    8   2   61.39( 350)    1   0  |    1   0  |   78.24  105 |   79.13   98 |   79.19   97 |   75.85  124  AMERICAN
 103  Houston                 =  78.55    9   4   68.04( 268)    0   2  |    0   3  |   78.86   99 |   78.43  105 |   77.51  110 |   78.60  101  BIG 12
 104  Army                    =  78.54    7   3   75.28(  95)    0   0  |    0   1  |   78.72  102 |   78.66  101 |   77.51  109 |   78.98   99  PATRIOT
 105  Marquette               =  78.44    6   7   76.75(  71)    0   2  |    0   4  |   78.42  104 |   78.55  103 |   78.32  103 |   76.29  119  BIG EAST
 106  Massachusetts           =  77.89    6   6   75.37(  91)    0   2  |    0   2  |   77.99  106 |   77.76  107 |   77.69  107 |   76.04  122  MAC
 107  Loyola Marymount        =  77.76    8   3   71.04( 190)    0   0  |    0   1  |   77.91  107 |   77.94  106 |   76.73  116 |   79.71   96  WCC
 108  Purdue                  =  77.75    8   4   67.78( 277)    0   1  |    0   1  |   77.65  110 |   77.51  111 |   78.62  102 |   80.01   94  BIG TEN
 109  Wake Forest             =  77.72    8   6   68.07( 267)    0   0  |    0   3  |   77.72  109 |   77.54  110 |   78.02  105 |   74.95  131  ACC
 110  San Diego State         =  77.62    6   6   72.77( 147)    0   0  |    0   2  |   77.50  112 |   77.62  108 |   78.12  104 |   76.59  116  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 111  Middle Tennessee        =  77.53    8   4   76.80(  70)    0   1  |    1   1  |   77.52  111 |   77.44  112 |   77.68  108 |   81.07   87  CUSA
 112  San Francisco           =  77.51    9   3   72.80( 146)    0   0  |    0   2  |   77.77  108 |   77.13  114 |   77.11  112 |   80.09   92  WCC
 113  Northern Colorado       =  77.47    5   5   80.29(  39)    0   2  |    0   3  |   77.49  113 |   77.56  109 |   77.25  111 |   76.90  113  BIG SKY
 114  Toledo                  =  77.38    6   4   74.32( 111)    0   2  |    0   2  |   77.44  114 |   77.40  113 |   77.11  113 |   76.49  117  MAC
 115  Southern Indiana        =  76.94    2   7   85.06(   8)    0   2  |    0   3  |   77.16  115 |   76.54  120 |   76.71  117 |   72.10  161  OVC
 116  DePaul                  =  76.85   10   5   69.61( 222)    0   2  |    0   3  |   77.00  116 |   76.95  115 |   75.99  124 |   76.82  114  BIG EAST
 117  UIC                     =  76.63    9   3   70.29( 201)    0   1  |    0   1  |   76.65  117 |   76.72  118 |   76.41  119 |   77.26  110  MVC
 118  UC San Diego            =  76.47    6   3   70.18( 205)    0   1  |    0   1  |   76.38  119 |   76.85  116 |   76.17  122 |   76.91  112  BIG WEST
 119  Belmont                 =  76.38    4   8   83.86(  14)    0   3  |    0   5  |   76.30  121 |   76.48  121 |   76.53  118 |   76.43  118  MVC
 120  Xavier                  =  76.21    6   5   74.35( 109)    0   0  |    0   1  |   76.35  120 |   76.75  117 |   74.61  140 |   74.46  137  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 121  Ball State              =  76.20    4   8   80.73(  35)    0   3  |    0   3  |   76.11  125 |   75.99  125 |   77.01  114 |   75.58  128  MAC
 122  North Texas             =  76.20    6   3   68.34( 258)    0   2  |    0   2  |   76.03  126 |   76.13  122 |   77.01  115 |   78.10  102  AMERICAN
 123  California Baptist      =  76.13    8   4   72.42( 155)    0   0  |    0   1  |   76.20  123 |   76.55  119 |   75.06  130 |   77.74  108  BIG WEST
 124  UC Irvine               =  76.05    6   5   68.65( 249)    0   1  |    0   1  |   76.19  124 |   75.58  129 |   76.31  121 |   73.17  148  BIG WEST
 125  Monmouth                =  76.04    7   3   69.61( 221)    0   1  |    0   1  |   76.49  118 |   76.02  124 |   74.17  145 |   75.16  130  CAA
 126  Liberty                 =  75.93    3   6   79.73(  43)    0   0  |    0   1  |   76.27  122 |   75.48  130 |   75.35  127 |   72.33  155  CUSA
 127  Memphis                 =  75.79    8   3   75.74(  88)    0   1  |    1   2  |   75.93  130 |   76.08  123 |   74.70  135 |   81.03   88  AMERICAN
 128  Grand Canyon            =  75.76    8   4   71.59( 172)    0   0  |    1   0  |   76.01  128 |   75.64  127 |   74.86  132 |   77.78  106  MOUNTAIN WEST
 129  UTSA                    =  75.71    4   6   78.66(  50)    0   2  |    0   2  |   75.68  134 |   75.64  128 |   75.99  123 |   74.65  134  AMERICAN
 130  Southern Miss           =  75.64    8   4   68.52( 254)    0   0  |    0   1  |   75.61  135 |   75.68  126 |   75.71  126 |   74.77  133  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 131  Pepperdine              =  75.60    6   5   71.57( 173)    0   0  |    0   1  |   75.71  133 |   75.16  134 |   75.96  125 |   73.68  144  WCC
 132  UC Santa Barbara        =  75.59    6   4   68.27( 262)    0   0  |    0   1  |   76.03  127 |   75.11  137 |   74.62  139 |   72.75  150  BIG WEST
 133  Washington State        =  75.58    4   9   81.45(  30)    0   1  |    0   4  |   75.93  129 |   75.29  133 |   74.63  137 |   70.64  179  PAC-12
 134  Texas State             =  75.52   13   0   58.98( 359)    0   0  |    0   0  |   75.83  131 |   75.36  132 |   74.52  141 |   77.86  103  PAC-12
 135  Florida Gulf Coast      =  75.43    6   6   76.48(  76)    0   2  |    0   3  |   75.73  132 |   75.15  135 |   74.64  136 |   74.30  138  ATLANTIC SUN
 136  Boston College          =  75.38    8   5   70.68( 195)    0   0  |    1   2  |   75.55  136 |   74.47  143 |   76.34  120 |   74.59  135  ACC
 137  SMU                     =  75.33    9   5   69.37( 230)    0   0  |    1   1  |   75.41  137 |   75.46  131 |   74.73  134 |   74.77  132  ACC
 138  George Washington       =  75.17    6   6   71.61( 171)    0   0  |    0   1  |   75.25  138 |   75.12  136 |   74.92  131 |   71.59  168  A10
 139  Dayton                  =  75.03    7   4   72.39( 157)    0   0  |    0   1  |   74.99  142 |   75.04  138 |   75.16  129 |   75.58  127  A10
 140  Lehigh                  =  75.01    5   6   77.57(  60)    0   2  |    0   3  |   75.19  139 |   74.98  139 |   74.32  143 |   73.32  145  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 141  UCF                     =  74.95   11   3   64.48( 328)    0   0  |    0   0  |   74.90  143 |   74.96  140 |   75.19  128 |   77.83  104  BIG 12
 142  Elon                    =  74.94    6   4   71.35( 177)    0   0  |    0   2  |   75.07  141 |   74.82  141 |   74.63  138 |   72.66  151  CAA
 143  Eastern Washington      =  74.91    6   4   71.98( 163)    0   0  |    0   1  |   75.08  140 |   74.81  142 |   74.38  142 |   72.52  153  BIG SKY
 144  Jacksonville            =  74.42    2   5   82.49(  24)    0   0  |    0   3  |   74.47  145 |   74.43  144 |   74.19  144 |   72.11  160  ATLANTIC SUN
 145  Texas A&M               =  74.37    9   4   64.78( 321)    0   1  |    0   2  |   74.28  146 |   74.36  145 |   74.75  133 |   77.77  107  SEC
 146  High Point              =  74.32    6   6   69.40( 228)    0   0  |    0   0  |   74.68  144 |   73.95  146 |   73.44  150 |   71.24  172  BIG SOUTH
 147  New Mexico State        =  73.76    9   4   67.91( 271)    0   0  |    0   0  |   73.82  148 |   73.71  148 |   73.59  148 |   70.99  177  CUSA
 148  Stony Brook             =  73.66    7   2   69.73( 216)    0   0  |    0   1  |   73.83  147 |   73.73  147 |   72.84  154 |   75.40  129  CAA
 149  Austin Peay             =  73.39    5   4   65.17( 313)    0   0  |    0   0  |   73.36  150 |   73.34  149 |   73.60  147 |   68.99  195  UAC
 150  St. Thomas              =  73.37    5   5   72.84( 145)    0   1  |    0   1  |   73.59  149 |   73.29  150 |   72.58  156 |   71.89  163  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 151  Binghamton              =  73.20    7   6   76.41(  79)    0   0  |    0   1  |   73.21  151 |   73.21  151 |   73.15  152 |   75.77  125  AM. EAST
 152  UMBC                    =  73.10    5   6   69.46( 227)    0   1  |    0   1  |   73.19  152 |   73.06  152 |   72.74  155 |   68.17  206  AM. EAST
 153  New Mexico              =  72.93    3   6   76.25(  81)    0   0  |    0   2  |   72.85  154 |   72.80  156 |   73.51  149 |   72.12  159  MOUNTAIN WEST
 154  Coastal Carolina        =  72.87    6   5   69.62( 220)    0   0  |    0   2  |   72.95  153 |   72.95  153 |   72.34  158 |   71.55  169  SUN BELT
 155  Central Arkansas        =  72.75    2   6   77.56(  61)    0   1  |    0   1  |   72.56  158 |   72.86  154 |   73.41  151 |   68.29  204  UAC
 156  Towson                  =  72.64    4   4   77.15(  65)    0   2  |    0   2  |   72.83  156 |   72.82  155 |   71.47  166 |   71.10  174  CAA
 157  Furman                  =  72.64    7   4   64.51( 327)    0   0  |    0   0  |   72.70  157 |   72.28  158 |   73.05  153 |   69.12  194  SOCON
 158  Sacramento State        =  72.50    6   4   67.04( 295)    0   0  |    0   0  |   72.84  155 |   71.93  161 |   72.04  161 |   70.24  183  BIG WEST
 159  Duquesne                =  72.27   10   2   65.10( 314)    0   1  |    0   1  |   72.43  159 |   71.76  165 |   72.57  157 |   75.97  123  A10
 160  Ohio                    =  72.26    4   4   73.85( 122)    0   0  |    0   1  |   72.25  161 |   72.37  157 |   72.13  159 |   73.07  149  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 161  Youngstown State        =  72.13    3   6   74.11( 116)    0   1  |    0   2  |   72.29  160 |   72.24  159 |   71.24  168 |   68.88  196  HORIZON
 162  VCU                     =  71.98    6   5   66.37( 300)    0   1  |    0   2  |   72.23  162 |   71.84  162 |   71.15  169 |   68.46  201  A10
 163  Chattanooga             =  71.93    8   3   64.79( 320)    0   0  |    0   0  |   71.96  163 |   71.80  164 |   72.01  162 |   71.85  164  SOCON
 164  Arkansas State          =  71.85    4   8   71.62( 169)    0   1  |    0   1  |   71.51  167 |   71.60  167 |   73.80  146 |   69.23  193  SUN BELT
 165  Drexel                  =  71.85    5   5   72.42( 156)    0   0  |    0   1  |   71.82  164 |   71.96  160 |   71.74  165 |   72.12  158  CAA
 166  Southern Utah           =  71.59    4   6   72.48( 154)    0   0  |    0   1  |   71.63  165 |   71.83  163 |   70.95  176 |   68.29  205  BIG SKY
 167  Howard                  =  71.50    4  10   75.60(  90)    0   0  |    0   1  |   71.54  166 |   71.60  166 |   71.12  171 |   67.48  217  MEAC
 168  Idaho State             =  71.26    6   6   71.28( 181)    0   0  |    0   1  |   71.34  168 |   71.28  169 |   70.89  177 |   71.27  171  BIG SKY
 169  Hawai'i                 =  71.25    2   7   80.25(  41)    0   0  |    0   3  |   71.12  171 |   71.13  170 |   72.07  160 |   71.97  162  MOUNTAIN WEST
 170  South Dakota            =  71.19    5   6   67.26( 291)    0   0  |    0   0  |   71.19  170 |   71.38  168 |   70.78  179 |   68.58  199  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 171  Sam Houston             =  71.04    4   3   76.57(  75)    0   0  |    0   1  |   70.93  172 |   70.91  172 |   71.74  164 |   75.71  126  CUSA
 172  UC Davis                =  71.04    4   7   72.69( 150)    0   0  |    0   0  |   71.24  169 |   71.04  171 |   70.19  184 |   69.25  192  MOUNTAIN WEST
 173  Vermont                 =  70.91    7   4   68.27( 261)    0   0  |    0   2  |   70.80  174 |   70.69  174 |   71.80  163 |   76.21  120  AM. EAST
 174  Radford                 =  70.84    5   5   76.19(  83)    0   1  |    0   2  |   70.91  173 |   70.88  173 |   70.46  182 |   73.22  147  BIG SOUTH
 175  Boise State             =  70.74    4   7   69.95( 210)    0   0  |    0   1  |   70.75  175 |   70.57  177 |   71.02  174 |   67.75  211  PAC-12
 176  La Salle                =  70.67    4   6   77.08(  67)    0   0  |    0   1  |   70.72  176 |   70.60  175 |   70.56  181 |   73.85  141  A10
 177  Holy Cross              =  70.62    5   5   74.13( 115)    0   0  |    0   0  |   70.65  177 |   70.53  178 |   70.66  180 |   72.44  154  PATRIOT
 178  Navy                    =  70.50    5   6   75.84(  87)    0   1  |    0   2  |   70.38  179 |   70.60  176 |   70.85  178 |   73.71  143  PATRIOT
 179  Eastern Kentucky        =  70.46    7   3   64.64( 322)    0   1  |    0   1  |   70.36  180 |   70.41  179 |   70.98  175 |   74.56  136  UAC
 180  Charlotte               =  70.42    4   6   71.56( 174)    0   0  |    0   0  |   70.27  181 |   70.33  181 |   71.26  167 |   69.77  188  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 181  App State               =  70.24    5   7   76.01(  84)    0   0  |    0   1  |   70.43  178 |   70.34  180 |   69.26  192 |   71.83  165  SUN BELT
 182  Providence              =  70.12    4   9   73.88( 121)    0   1  |    0   2  |   70.11  182 |   70.08  183 |   70.25  183 |   67.17  222  BIG EAST
 183  Charleston              =  70.06    4   4   71.42( 176)    0   1  |    0   2  |   69.90  184 |   69.84  185 |   71.10  172 |   73.83  142  CAA
 184  Old Dominion            =  69.86    4   6   73.11( 142)    0   0  |    0   2  |   69.63  190 |   69.77  186 |   71.02  173 |   72.22  157  SUN BELT
 185  Saint Louis             =  69.86    7   6   68.32( 259)    0   0  |    0   0  |   69.80  187 |   70.23  182 |   69.44  189 |   69.52  190  A10
 186  Penn State              =  69.78    1  11   84.09(  13)    0   3  |    0   4  |   69.57  191 |   69.53  192 |   71.13  170 |   68.32  202  BIG TEN
 187  East Tennessee State    =  69.76    8   4   64.52( 326)    0   1  |    0   2  |   69.89  185 |   69.96  184 |   68.82  197 |   71.01  175  SOCON
 188  Southern Illinois       =  69.75    8   3   64.18( 332)    0   0  |    0   1  |   69.78  188 |   69.76  187 |   69.64  187 |   71.01  176  MVC
 189  Fairleigh Dickinson     =  69.74    6   6   69.05( 242)    0   4  |    0   4  |   69.95  183 |   69.22  196 |   69.80  186 |   71.24  173  NEC
 190  Maine                   =  69.67    5   7   78.04(  54)    0   2  |    0   4  |   69.69  189 |   69.68  189 |   69.58  188 |   72.61  152  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 191  San Diego               =  69.61    8   5   68.49( 255)    0   0  |    0   1  |   69.80  186 |   69.75  188 |   68.50  199 |   69.88  186  WCC
 192  Bradley                 =  69.45    6   6   70.18( 204)    0   0  |    0   2  |   69.45  192 |   69.54  191 |   69.29  191 |   71.66  166  MVC
 193  Air Force               =  69.33    4   7   70.08( 207)    0   0  |    0   0  |   69.37  193 |   69.40  194 |   69.00  195 |   66.68  226  MOUNTAIN WEST
 194  Utah Valley             =  69.32    5   5   72.50( 152)    0   0  |    0   2  |   69.24  196 |   69.67  190 |   68.97  196 |   70.65  178  BIG WEST
 195  Northern Iowa           =  69.29    1   9   83.75(  16)    0   2  |    0   2  |   69.29  194 |   69.25  195 |   69.42  190 |   68.48  200  MVC
 196  William & Mary          =  69.28    5   3   70.40( 199)    0   0  |    0   1  |   69.28  195 |   69.42  193 |   69.02  194 |   73.25  146  CAA
 197  Robert Morris           =  69.08    5   6   72.86( 144)    0   0  |    0   2  |   69.07  197 |   69.09  197 |   69.12  193 |   69.78  187  HORIZON
 198  Bryant                  =  68.42    8   2   60.15( 355)    0   0  |    0   0  |   68.22  200 |   68.78  198 |   68.63  198 |   71.29  170  AM. EAST
 199  Georgia Southern        =  68.33    3   8   65.38( 311)    0   0  |    0   0  |   68.11  201 |   67.91  203 |   70.06  185 |   64.85  243  SUN BELT
 200  Montana                 =  68.31    4   5   78.69(  48)    0   0  |    0   2  |   68.41  198 |   68.34  199 |   67.82  206 |   69.95  185  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 201  East Texas A&M          =  68.22    4   7   72.34( 158)    0   1  |    0   1  |   68.27  199 |   68.30  200 |   67.86  204 |   63.93  259  SOUTHLAND
 202  Iona                    =  68.00    7   5   67.05( 294)    0   1  |    0   1  |   68.03  202 |   68.10  201 |   67.71  207 |   68.06  207  METRO
 203  Bowling Green           =  67.92    4   6   69.89( 214)    0   1  |    0   1  |   67.91  203 |   67.88  204 |   68.03  201 |   66.79  225  MAC
 204  Pacific                 =  67.80    4   7   73.44( 131)    0   1  |    0   1  |   67.88  205 |   67.75  206 |   67.56  210 |   68.82  197  WCC
 205  North Florida           =  67.77    5   6   73.07( 143)    0   0  |    0   0  |   67.89  204 |   68.09  202 |   66.68  215 |   67.22  221  ATLANTIC SUN
 206  Florida Atlantic        =  67.60    5   7   71.66( 167)    0   1  |    0   2  |   67.71  206 |   67.76  205 |   66.86  214 |   67.49  216  AMERICAN
 207  Drake                   =  67.20    6   7   69.08( 241)    0   1  |    0   1  |   67.01  209 |   67.45  207 |   67.55  211 |   67.81  209  MVC
 208  Troy                    =  67.09    5   7   69.97( 209)    0   1  |    0   2  |   66.96  211 |   67.06  210 |   67.70  208 |   70.42  181  SUN BELT
 209  Western Kentucky        =  66.96    4   6   69.15( 237)    0   1  |    0   1  |   67.08  208 |   67.08  209 |   66.21  223 |   64.48  248  CUSA
 210  Florida International   =  66.96    5   5   61.88( 347)    0   0  |    0   1  |   66.76  212 |   66.78  211 |   68.10  200 |   65.42  234  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 211  UNC Wilmington          =  66.95    5   2   61.41( 349)    0   0  |    0   0  |   67.09  207 |   67.25  208 |   65.78  233 |   64.63  245  CAA
 212  Stephen F. Austin       =  66.75    4   5   71.63( 168)    0   0  |    0   0  |   66.63  214 |   66.43  218 |   67.84  205 |   69.74  189  SOUTHLAND
 213  Eastern Michigan        =  66.75    2   9   75.14(  97)    0   2  |    0   3  |   66.74  213 |   66.68  212 |   66.91  213 |   63.23  264  MAC
 214  Brown                   =  66.72    5   7   67.58( 284)    0   0  |    0   1  |   66.53  215 |   66.53  213 |   67.90  202 |   66.31  228  IVY
 215  Lamar                   =  66.67    3   7   71.17( 185)    0   0  |    0   0  |   66.46  217 |   66.48  215 |   67.90  203 |   64.12  252  SOUTHLAND
 216  UT Arlington            =  66.54    4   6   68.97( 246)    0   1  |    0   1  |   66.98  210 |   65.64  230 |   66.32  221 |   65.34  236  UAC
 217  Purdue Fort Wayne       =  66.53    5   6   66.11( 304)    0   0  |    0   0  |   66.36  219 |   66.44  217 |   67.41  212 |   66.87  224  HORIZON
 218  St. Bonaventure         =  66.40    7   4   65.18( 312)    0   0  |    0   0  |   66.35  220 |   66.39  220 |   66.66  216 |   69.51  191  A10
 219  Western Michigan        =  66.37    4   5   69.35( 231)    0   0  |    0   1  |   66.51  216 |   65.91  226 |   66.62  217 |   66.04  229  MAC
 220  Akron                   =  66.32    5   7   74.81( 102)    0   2  |    0   3  |   66.39  218 |   66.36  221 |   65.93  228 |   67.58  215  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 221  Delaware                =  66.29    3   7   74.21( 113)    0   0  |    0   3  |   66.27  221 |   66.42  219 |   66.09  224 |   62.36  272  CUSA
 222  Tarleton State          =  66.15    4   4   70.01( 208)    0   2  |    0   2  |   66.05  222 |   66.20  222 |   66.52  218 |   68.29  203  UAC
 223  McNeese                 =  65.98    4   8   70.55( 197)    0   1  |    0   1  |   65.72  228 |   65.67  229 |   67.63  209 |   67.83  208  SOUTHLAND
 224  Southern                =  65.93    0  12   98.88(   2)    0   7  |    0   8  |   65.58  229 |   66.45  216 |   66.48  219 |   65.22  237  SWAC
 225  Longwood                =  65.91    3   5   74.94(  99)    0   0  |    0   0  |   65.93  224 |   65.99  223 |   65.63  235 |   69.97  184  BIG SOUTH
 226  Siena                   =  65.89    8   5   63.37( 340)    0   0  |    0   0  |   65.89  225 |   65.95  224 |   65.79  231 |   67.35  218  METRO
 227  Kansas City             =  65.88    3   9   76.47(  77)    0   2  |    0   2  |   65.98  223 |   65.69  228 |   65.79  232 |   63.34  263  SUMMIT
 228  Yale                    =  65.72    7   4   62.54( 343)    0   0  |    0   0  |   65.76  227 |   65.45  231 |   66.07  225 |   65.76  232  IVY
 229  UAB                     =  65.61    4   6   66.27( 301)    0   0  |    0   1  |   65.49  230 |   65.83  227 |   65.68  234 |   64.88  242  AMERICAN
 230  Wichita State           =  65.56    5   6   67.67( 283)    0   1  |    0   1  |   65.78  226 |   64.59  239 |   66.43  220 |   65.40  235  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 231  Western Illinois        =  65.45    5   5   67.89( 274)    0   2  |    0   2  |   64.86  233 |   66.52  214 |   65.98  227 |   71.60  167  OVC
 232  Seattle U               =  65.26    5   5   65.04( 315)    0   1  |    0   1  |   65.17  231 |   65.94  225 |   64.39  245 |   61.77  280  WCC
 233  Loyola Chicago          =  65.00    4   8   73.28( 137)    0   0  |    0   0  |   64.83  235 |   64.94  234 |   65.82  230 |   67.10  223  A10
 234  Bucknell                =  64.97    3   8   69.03( 244)    0   0  |    0   0  |   64.86  232 |   64.93  235 |   65.52  237 |   60.03  293  PATRIOT
 235  Weber State             =  64.96    4   5   66.08( 307)    0   0  |    0   1  |   64.84  234 |   64.96  233 |   65.48  238 |   63.97  256  BIG SKY
 236  Oral Roberts            =  64.96    2  10   80.27(  40)    0   3  |    0   4  |   64.67  238 |   65.06  232 |   65.98  226 |   62.11  274  SUMMIT
 237  NJIT                    =  64.92    9   3   61.14( 352)    0   0  |    0   0  |   64.83  236 |   64.80  237 |   65.56  236 |   70.59  180  AM. EAST
 238  Detroit Mercy           =  64.71    6   6   65.42( 310)    0   2  |    0   2  |   64.81  237 |   64.92  236 |   63.84  250 |   63.64  262  HORIZON
 239  New Hampshire           =  64.65    7   5   61.96( 346)    0   0  |    0   0  |   64.61  239 |   64.64  238 |   64.79  241 |   63.66  261  AM. EAST
 240  UL Monroe               =  64.53    2   9   73.28( 136)    0   0  |    0   2  |   64.13  242 |   64.54  240 |   66.25  222 |   63.17  265  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 241  Hofstra                 =  64.40    4   4   68.62( 251)    0   0  |    0   0  |   64.40  240 |   64.39  241 |   64.42  244 |   67.79  210  CAA
 242  UAlbany                 =  64.26    9   4   63.43( 338)    0   1  |    0   2  |   64.10  243 |   64.09  243 |   65.29  239 |   73.86  140  AM. EAST
 243  West Georgia            =  64.19    7   3   58.03( 362)    0   0  |    0   2  |   63.96  246 |   63.80  248 |   65.87  229 |   67.70  213  UAC
 244  Milwaukee               =  64.07    3  10   73.69( 126)    0   1  |    0   2  |   64.22  241 |   64.24  242 |   63.14  262 |   62.01  277  HORIZON
 245  Oakland                 =  64.00    4   6   76.01(  85)    0   1  |    0   2  |   64.09  244 |   64.00  244 |   63.64  253 |   67.24  220  HORIZON
 246  UTEP                    =  63.89    7   5   66.87( 296)    0   0  |    0   0  |   63.97  245 |   63.81  247 |   63.72  251 |   67.70  212  MOUNTAIN WEST
 247  North Carolina A&T      =  63.80    3   6   72.07( 161)    0   1  |    0   1  |   63.80  247 |   63.89  246 |   63.62  254 |   64.59  246  CAA
 248  Lindenwood              =  63.71    1  10   73.18( 140)    0   1  |    0   1  |   63.36  253 |   63.89  245 |   64.91  240 |   61.63  282  OVC
 249  North Alabama           =  63.66    4   5   66.09( 306)    0   1  |    0   3  |   63.71  248 |   63.78  249 |   63.25  258 |   65.22  238  UAC
 250  Incarnate Word          =  63.64    5   5   69.94( 211)    0   0  |    0   0  |   63.65  249 |   63.40  255 |   64.01  248 |   67.62  214  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 251  Tennessee Tech          =  63.63    5   6   64.61( 324)    0   0  |    0   1  |   63.42  252 |   63.65  252 |   64.51  243 |   64.84  244  SOCON
 252  Nicholls                =  63.55    3   7   65.74( 308)    0   0  |    0   1  |   63.58  250 |   63.66  251 |   63.23  259 |   59.67  295  SOUTHLAND
 253  Cal State Fullerton     =  63.47    4   5   67.24( 292)    0   0  |    0   0  |   63.24  255 |   63.42  254 |   64.60  242 |   66.00  230  BIG WEST
 254  Louisiana               =  63.46    5   8   68.62( 250)    0   0  |    0   0  |   63.47  251 |   63.76  250 |   62.88  264 |   61.99  278  SUN BELT
 255  Nevada                  =  63.42    2  10   71.06( 188)    0   0  |    0   0  |   63.35  254 |   63.24  256 |   64.02  247 |   61.26  288  MOUNTAIN WEST
 256  Cleveland State         =  63.25    6   6   63.40( 339)    0   0  |    0   0  |   63.11  257 |   63.50  253 |   63.36  256 |   65.49  233  HORIZON
 257  UT Rio Grande Valley    =  63.20    2  11   76.89(  69)    0   1  |    0   2  |   63.07  259 |   63.13  257 |   63.88  249 |   61.10  289  SOUTHLAND
 258  Samford                 =  63.15    3   7   78.68(  49)    0   0  |    0   3  |   63.13  256 |   62.97  259 |   63.59  255 |   65.14  240  SOCON
 259  Sacred Heart            =  63.00    2   9   69.23( 234)    0   1  |    0   1  |   63.07  258 |   62.97  260 |   62.80  266 |   55.17  327  METRO
 260  San José State          =  62.93    6   5   70.09( 206)    0   2  |    0   3  |   62.97  260 |   62.99  258 |   62.66  268 |   66.44  227  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 261  IU Indianapolis         =  62.85    3   8   70.72( 193)    0   0  |    0   0  |   62.77  262 |   62.81  262 |   63.26  257 |   62.22  273  HORIZON
 262  Western Carolina        =  62.77    8   3   58.41( 361)    0   0  |    0   1  |   62.81  261 |   62.91  261 |   62.37  270 |   64.21  250  SOCON
 263  Dartmouth               =  62.51    5   6   64.81( 318)    0   0  |    0   1  |   62.58  263 |   62.64  264 |   62.01  273 |   61.68  281  IVY
 264  Wyoming                 =  62.46    3   8   77.89(  56)    0   0  |    0   1  |   62.40  264 |   62.22  266 |   63.18  260 |   67.25  219  MOUNTAIN WEST
 265  East Carolina           =  62.44    4   7   64.38( 329)    0   0  |    0   1  |   62.11  268 |   62.54  265 |   63.67  252 |   63.97  257  AMERICAN
 266  Indiana State           =  62.30    6   7   66.38( 299)    0   0  |    0   1  |   62.34  265 |   62.69  263 |   61.43  280 |   62.98  266  MVC
 267  Fordham                 =  62.24    6   5   57.53( 363)    0   1  |    0   1  |   62.13  267 |   62.01  269 |   63.17  261 |   62.95  267  A10
 268  Cal State Northridge    =  62.20    3   5   70.51( 198)    0   0  |    0   0  |   62.17  266 |   62.15  268 |   62.42  269 |   63.93  258  BIG WEST
 269  Kent State              =  62.19    1   9   71.16( 186)    0   1  |    0   2  |   61.99  270 |   62.20  267 |   63.07  263 |   62.50  271  MAC
 270  Central Michigan        =  62.16    2   8   83.04(  22)    0   3  |    0   4  |   61.85  271 |   61.73  273 |   64.33  246 |   70.41  182  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 271  Loyola Maryland         =  61.98    3   6   68.24( 264)    0   0  |    0   0  |   62.05  269 |   61.96  271 |   61.72  278 |   61.53  285  PATRIOT
 272  Norfolk State           =  61.91    3   7   78.42(  51)    0   1  |    0   2  |   61.69  273 |   62.00  270 |   62.68  267 |   68.59  198  MEAC
 273  Mercyhurst              =  61.72    3   9   68.71( 248)    0   2  |    0   2  |   61.77  272 |   61.55  275 |   61.81  275 |   56.62  317  NEC
 274  Little Rock             =  61.52    2   9   76.35(  80)    0   2  |    0   2  |   61.28  279 |   61.82  272 |   62.00  274 |   63.71  260  UAC
 275  Stetson                 =  61.50    2   9   76.19(  82)    0   1  |    0   3  |   61.43  276 |   61.27  279 |   62.21  271 |   62.03  276  ATLANTIC SUN
 276  Alabama A&M             =  61.48    2   6   85.91(   5)    0   2  |    0   4  |   61.27  280 |   61.27  278 |   62.80  265 |   65.19  239  SWAC
 277  South Carolina Upstate  =  61.47    7   4   61.11( 353)    0   0  |    0   1  |   61.46  274 |   61.51  276 |   61.46  279 |   64.05  254  BIG SOUTH
 278  Utah State              =  61.45    2  12   75.64(  89)    0   2  |    0   4  |   61.39  277 |   61.60  274 |   61.41  281 |   58.98  299  PAC-12
 279  Northern Arizona        =  61.34    1   8   83.13(  21)    0   1  |    0   3  |   61.45  275 |   61.33  277 |   60.84  284 |   64.57  247  BIG SKY
 280  Marist                  =  61.23    3   9   67.34( 288)    0   0  |    0   0  |   61.29  278 |   61.19  282 |   61.05  282 |   58.41  303  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 281  Wofford                 =  61.20    5   6   69.60( 223)    0   1  |    0   2  |   60.97  281 |   61.25  280 |   62.07  272 |   65.79  231  SOCON
 282  Denver                  =  60.99    3   8   73.83( 123)    0   1  |    0   3  |   60.84  282 |   60.91  284 |   61.73  277 |   62.78  268  WCC
 283  Jacksonville State      =  60.82    1   7   68.73( 247)    0   0  |    0   0  |   60.47  284 |   61.11  283 |   61.76  276 |   60.27  292  CUSA
 284  Winthrop                =  60.55    3   8   70.26( 202)    0   0  |    0   2  |   60.41  285 |   60.74  285 |   60.80  285 |   58.72  301  BIG SOUTH
 285  Canisius                =  60.36    5   8   68.37( 257)    0   1  |    0   1  |   60.59  283 |   60.42  287 |   59.28  295 |   60.58  291  METRO
 286  SIU Edwardsville        =  60.24    4   6   68.60( 252)    0   1  |    0   1  |   60.20  286 |   60.27  288 |   60.33  287 |   64.22  249  OVC
 287  Bethune-Cookman         =  60.15    4   5   63.79( 334)    0   0  |    0   2  |   60.19  287 |   60.48  286 |   59.35  294 |   56.56  318  SWAC
 288  Quinnipiac              =  59.93    2   9   67.74( 278)    0   0  |    0   1  |   59.76  288 |   59.80  289 |   60.89  283 |   61.80  279  METRO
 289  Hampton                 =  59.88    2   7   67.89( 273)    0   0  |    0   0  |   59.47  291 |   61.22  281 |   59.14  297 |   56.50  319  CAA
 290  UNC Greensboro          =  59.74    3   5   63.68( 336)    0   0  |    0   2  |   59.61  289 |   59.74  290 |   60.30  288 |   60.01  294  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 291  Southeast Missouri Stat =  59.46    3  10   76.41(  78)    0   2  |    0   2  |   59.53  290 |   58.74  297 |   60.49  286 |   64.09  253  OVC
 292  Northeastern            =  59.39    3   6   63.78( 335)    0   0  |    0   0  |   59.44  292 |   59.70  291 |   58.58  299 |   58.05  307  CAA
 293  Cornell                 =  59.13    5   6   61.99( 345)    0   1  |    0   1  |   59.04  294 |   59.09  294 |   59.64  290 |   61.54  284  IVY
 294  Morehead State          =  59.03    0  11   69.19( 235)    0   2  |    0   2  |   58.99  295 |   59.25  293 |   58.79  298 |   53.96  334  OVC
 295  Eastern Illinois        =  58.98    2  12   78.11(  52)    0   1  |    0   1  |   59.16  293 |   58.81  296 |   58.56  300 |   57.89  309  OVC
 296  South Alabama           =  58.75    3  10   72.49( 153)    0   1  |    0   1  |   58.48  296 |   58.98  295 |   59.45  292 |   64.03  255  SUN BELT
 297  Saint Mary's            =  58.62    1  10   72.73( 148)    0   0  |    0   0  |   58.45  297 |   58.50  299 |   59.60  291 |   61.61  283  WCC
 298  Georgia State           =  58.59    1  11   71.33( 180)    0   2  |    0   2  |   58.38  299 |   58.35  301 |   59.92  289 |   58.56  302  SUN BELT
 299  UC Riverside            =  58.53    0   8   73.77( 124)    0   0  |    0   0  |   58.44  298 |   58.27  302 |   59.38  293 |   58.15  306  BIG WEST
 300  Lipscomb                =  58.47    1  10   73.50( 129)    0   1  |    0   2  |   58.33  301 |   58.44  300 |   59.17  296 |   55.82  324  ATLANTIC SUN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 301  Rider                   =  58.16    4   6   63.53( 337)    0   0  |    0   0  |   58.35  300 |   57.64  309 |   58.32  302 |   57.91  308  METRO
 302  Buffalo                 =  58.16    4   7   67.57( 286)    0   0  |    0   1  |   58.14  303 |   58.72  298 |   57.21  310 |   61.46  286  MAC
 303  Omaha                   =  58.16    5   8   69.71( 217)    0   1  |    0   1  |   58.07  304 |   59.35  292 |   56.29  321 |   61.35  287  SUMMIT
 304  Cal State Bakersfield   =  58.07    1  10   71.08( 187)    0   2  |    0   3  |   58.15  302 |   58.02  305 |   57.81  305 |   54.52  330  BIG WEST
 305  Wright State            =  58.00    1   9   69.84( 215)    0   1  |    0   2  |   58.05  305 |   58.04  303 |   57.73  306 |   56.07  320  HORIZON
 306  Northwestern State      =  57.94    3   8   73.93( 120)    0   3  |    0   3  |   57.87  307 |   58.03  304 |   58.12  304 |   62.70  269  SOUTHLAND
 307  Jackson State           =  57.75    1   8   75.33(  92)    0   0  |    0   1  |   57.93  306 |   57.70  307 |   57.04  312 |   57.24  312  SWAC
 308  Arkansas-Pine Bluff     =  57.64    1  10   77.25(  62)    0   0  |    0   1  |   57.69  308 |   57.64  310 |   57.40  309 |   56.00  321  SWAC
 309  Northern Kentucky       =  57.57    2  10   77.85(  57)    0   3  |    0   4  |   57.34  311 |   57.72  306 |   58.27  303 |   62.58  270  HORIZON
 310  Northern Illinois       =  57.37    3   9   64.81( 319)    0   0  |    0   0  |   57.39  310 |   57.68  308 |   56.73  316 |   58.19  305  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 311  Maryland Eastern Shore  =  57.31    1  10   82.32(  25)    0   0  |    0   4  |   56.98  316 |   57.46  311 |   58.42  301 |   62.09  275  MEAC
 312  Portland State          =  57.24    0  11   74.28( 112)    0   0  |    0   0  |   57.42  309 |   57.41  312 |   56.13  322 |   52.77  342  BIG SKY
 313  Mercer                  =  57.18    7   4   58.49( 360)    0   0  |    0   1  |   57.15  312 |   57.34  313 |   56.98  313 |   64.13  251  SOCON
 314  Tennessee State         =  57.17    4   8   71.48( 175)    0   2  |    0   3  |   57.10  313 |   57.14  315 |   57.49  307 |   61.05  290  OVC
 315  Valparaiso              =  57.06    1  10   70.86( 192)    0   1  |    0   2  |   57.09  314 |   57.23  314 |   56.62  318 |   51.28  349  MVC
 316  American University     =  56.86    1   8   69.30( 232)    0   0  |    0   1  |   56.82  317 |   56.99  316 |   56.78  315 |   53.68  337  PATRIOT
 317  Grambling               =  56.84    1  10   79.86(  42)    0   1  |    0   2  |   57.00  315 |   56.64  320 |   56.54  320 |   57.67  311  SWAC
 318  UT Martin               =  56.77    3   8   76.68(  73)    0   0  |    0   3  |   56.64  320 |   56.71  318 |   57.43  308 |   64.96  241  OVC
 319  Campbell                =  56.72    2  11   69.40( 229)    0   0  |    0   2  |   56.68  318 |   56.70  319 |   56.91  314 |   59.43  296  CAA
 320  UMass Lowell            =  56.56    6   6   59.47( 357)    0   0  |    0   0  |   56.27  321 |   56.92  317 |   57.15  311 |   57.22  313  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 321  Coppin State            =  56.55    2  12   77.10(  66)    0   2  |    0   3  |   56.66  319 |   56.54  321 |   56.11  323 |   58.92  300  MEAC
 322  Boston University       =  55.95    2  10   62.70( 341)    0   0  |    0   0  |   55.83  322 |   55.88  323 |   56.62  319 |   53.30  340  PATRIOT
 323  Kennesaw State          =  55.71    2   8   67.68( 281)    0   0  |    0   1  |   55.40  325 |   55.89  322 |   56.70  317 |   59.42  297  CUSA
 324  New Haven               =  55.65    2   8   64.93( 316)    0   1  |    0   1  |   55.70  323 |   55.74  324 |   55.28  326 |   51.52  348  NEC
 325  Long Island University  =  55.45    2   9   69.17( 236)    0   0  |    0   0  |   55.56  324 |   55.48  325 |   54.95  329 |   55.78  325  NEC
 326  Alabama State           =  55.27    1   7   68.55( 253)    0   0  |    0   1  |   55.16  327 |   55.17  326 |   55.89  324 |   55.89  323  SWAC
 327  Lafayette               =  55.04    1   8   62.46( 344)    0   0  |    0   2  |   55.17  326 |   54.52  329 |   55.45  325 |   52.16  345  PATRIOT
 328  Utah Tech               =  54.76    2   8   69.14( 238)    0   0  |    0   1  |   54.75  328 |   54.67  327 |   54.96  328 |   58.37  304  BIG SKY
 329  Houston Christian       =  54.60    2  10   72.69( 149)    0   0  |    0   2  |   54.47  329 |   54.54  328 |   55.27  327 |   55.16  328  SOUTHLAND
 330  Queens University       =  54.15    3   7   64.29( 331)    0   1  |    0   2  |   54.03  331 |   54.42  330 |   54.12  332 |   56.92  315  ATLANTIC SUN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 331  Cal Poly                =  54.10    2   6   72.10( 160)    0   2  |    0   2  |   54.19  330 |   54.02  333 |   53.90  334 |   57.74  310  BIG WEST
 332  SE Louisiana            =  54.07    3   9   71.18( 184)    0   3  |    0   3  |   54.00  332 |   54.26  331 |   54.06  333 |   55.94  322  SOUTHLAND
 333  Manhattan               =  53.80    3   8   62.63( 342)    0   0  |    0   1  |   53.77  333 |   54.15  332 |   53.27  337 |   57.05  314  METRO
 334  Stonehill               =  53.55    1  10   74.35( 108)    0   2  |    0   2  |   53.54  334 |   53.09  337 |   54.44  331 |   53.68  338  NEC
 335  Merrimack               =  53.49    0  11   69.51( 226)    0   0  |    0   0  |   53.27  336 |   53.30  335 |   54.82  330 |   53.83  335  METRO
 336  North Dakota            =  53.40    2   6   67.68( 282)    0   1  |    0   1  |   53.30  335 |   53.38  334 |   53.84  336 |   56.88  316  SUMMIT
 337  Evansville              =  53.16    1  12   68.25( 263)    0   2  |    0   2  |   52.94  337 |   53.27  336 |   53.86  335 |   54.14  332  MVC
 338  Texas A&M-Corpus Christ =  52.44    2   6   67.49( 287)    0   1  |    0   1  |   52.35  339 |   52.87  338 |   51.98  341 |   53.73  336  SOUTHLAND
 339  Saint Peter's           =  52.43    1   8   74.45( 106)    0   0  |    0   1  |   52.34  340 |   52.70  339 |   52.32  339 |   52.15  346  METRO
 340  Le Moyne                =  52.36    3   9   70.94( 191)    0   2  |    0   3  |   52.36  338 |   51.89  341 |   53.24  338 |   53.25  341  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 341  Long Beach State        =  52.05    0   9   76.74(  72)    0   0  |    0   1  |   52.02  341 |   52.09  340 |   52.12  340 |   53.43  339  BIG WEST
 342  Florida A&M             =  50.62    0   8   69.28( 233)    0   0  |    0   1  |   50.45  342 |   50.88  342 |   50.90  343 |   47.41  356  SWAC
 343  West Florida            =  50.48    2   8   63.88( 333)    0   0  |    0   0  |   50.41  343 |   50.46  343 |   50.85  344 |   51.73  347  ATLANTIC SUN
 344  Morgan State            =  50.22    0  13   80.69(  36)    0   3  |    0   4  |   50.28  344 |   49.90  344 |   50.55  345 |   47.63  355  MEAC
 345  Colgate                 =  49.62    2   7   61.83( 348)    0   0  |    0   0  |   49.46  345 |   49.54  345 |   50.45  346 |   54.32  331  PATRIOT
 346  Mount St. Mary's        =  49.50    3   9   71.94( 164)    0   2  |    0   3  |   49.19  347 |   49.30  346 |   51.15  342 |   59.42  298  METRO
 347  South Carolina State    =  49.45    6   9   61.17( 351)    0   0  |    0   2  |   49.42  346 |   49.02  349 |   50.40  347 |   54.06  333  MEAC
 348  UNC Asheville           =  49.08    2   9   66.09( 305)    0   0  |    0   1  |   48.97  348 |   49.21  347 |   49.31  349 |   54.77  329  BIG SOUTH
 349  North Carolina Central  =  48.51    1  13   73.29( 135)    0   1  |    0   3  |   48.07  350 |   49.08  348 |   49.31  348 |   52.61  343  MEAC
 350  Central Connecticut     =  48.22    3  10   64.81( 317)    0   0  |    0   0  |   48.53  349 |   47.62  351 |   47.99  352 |   51.17  350  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 351  Gardner-Webb            =  48.10    0  11   64.52( 325)    0   0  |    0   2  |   47.94  351 |   48.34  350 |   48.31  351 |   47.27  357  BIG SOUTH
 352  Alcorn State            =  47.60    0   7   84.84(  10)    0   1  |    0   3  |   47.41  352 |   47.61  352 |   48.38  350 |   55.18  326  SWAC
 353  Presbyterian            =  46.88    0   9   69.63( 219)    0   0  |    0   0  |   47.02  353 |   47.02  353 |   46.03  354 |   40.94  362  BIG SOUTH
 354  Delaware State          =  45.77    1  10   74.38( 107)    0   0  |    0   1  |   45.41  354 |   46.69  354 |   45.65  355 |   52.55  344  MEAC
 355  Texas Southern          =  45.47    0  13   81.97(  27)    0   3  |    0   3  |   45.15  356 |   45.83  355 |   46.16  353 |   49.53  352  SWAC
 356  Bellarmine              =  45.16    0  10   77.00(  68)    0   2  |    0   2  |   45.17  355 |   44.96  357 |   45.49  356 |   39.54  363  ATLANTIC SUN
 357  Charleston Southern     =  44.73    1  12   68.29( 260)    0   0  |    0   0  |   44.41  357 |   45.14  356 |   45.34  358 |   51.16  351  BIG SOUTH
 358  Chicago State           =  44.33    1  12   71.34( 179)    0   1  |    0   1  |   44.00  358 |   44.51  358 |   45.42  357 |   48.70  353  NEC
 359  Niagara                 =  42.38    1  10   64.33( 330)    0   1  |    0   1  |   42.03  360 |   42.68  359 |   43.31  360 |   44.97  358  METRO
 360  Prairie View A&M        =  42.26    0   5   77.82(  58)    0   1  |    0   1  |   42.14  359 |   42.03  361 |   43.21  361 |   43.39  359  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.51]                                               [  3.49]       [  3.51]       [  3.61]       [  2.98]
 361  LSU New Orleans         =  41.91    0  13   68.37( 256)    0   0  |    0   1  |   41.28  361 |   42.59  360 |   43.34  359 |   42.86  360  SOUTHLAND
 362  Mississippi Valley Stat =  38.46    0  13   67.29( 290)    0   0  |    0   0  |   37.79  362 |   39.44  362 |   39.46  363 |   41.93  361  SWAC
 363  Wagner                  =  38.22    0  10   74.64( 105)    0   0  |    0   2  |   37.63  363 |   38.71  363 |   39.79  362 |   48.46  354  NEC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.54     16   South Carolina
   2  BIG TEN                     96.62     18   Michigan
   3  ACC                         89.98     18   Notre Dame
   4  BIG 12                      88.90     16   TCU
   5  BIG EAST                    84.59     11   UConn
   6  PAC-12                      76.22      9   Oregon State
   7  IVY                         75.25      8   Columbia
   8  A10                         75.00     14   Rhode Island
   9  AMERICAN                    74.27     13   South Florida
  10  WCC                         71.55     10   Portland
  11  SUN BELT                    70.84     14   James Madison
  12  BIG SKY                     70.33     11   Montana State
  13  MAC                         69.77     12   Miami (OH)
  14  MVC                         69.70     11   Illinois State
  15  MOUNTAIN WEST               69.65     10   UNLV
  16  CUSA                        69.44     10   Missouri State
  17  SUMMIT                      69.16      8   South Dakota State
  18  UAC                         68.94      9   Abilene Christian
  19  CAA                         67.66     13   Monmouth
  20  AM. EAST                    67.30      9   Binghamton
  21  BIG WEST                    66.21     12   UC San Diego
  22  HORIZON                     65.57     12   Green Bay
  23  SOCON                       64.67      9   Furman
  24  PATRIOT                     63.91     10   Army
  25  OVC                         61.97      9   Southern Indiana
  26  ATLANTIC SUN                60.92      8   Florida Gulf Coast
  27  SOUTHLAND                   59.91     12   East Texas A&M
  28  METRO                       59.76     13   Fairfield
  29  BIG SOUTH                   57.99      9   High Point
  30  MEAC                        55.15      8   Howard
  31  SWAC                        53.29     12   Southern
  32  NEC                         53.25      9   Fairleigh Dickinson
```
