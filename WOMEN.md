# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-05. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 05 Saturday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.83 = 8.8 points. The chance of winning is about
NORMDIST(margin / 11.8): favoured by 8.8, the home team wins 77% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
   1  LSU                     = 121.79   10   0   67.80( 261)    1   0  |    2   0  |  122.28    1 |  121.14    1 |  120.87    1 |  115.86    4  SEC
   2  South Carolina          = 120.89   10   0   93.02(   3)    5   0  |    6   0  |  121.06    2 |  120.69    2 |  120.58    2 |  119.92    1  SEC
   3  Michigan                = 117.85    9   0   79.49(  46)    2   0  |    4   0  |  117.95    3 |  117.79    3 |  117.57    3 |  111.46    6  BIG TEN
   4  UConn                   = 115.75    7   3  101.69(   1)    4   3  |    4   3  |  115.69    4 |  116.02    4 |  115.50    4 |  112.49    5  BIG EAST
   5  Texas                   = 115.34    9   0   75.43( 103)    2   0  |    3   0  |  115.14    5 |  115.82    5 |  115.33    5 |  116.30    3  SEC
   6  USC                     = 110.75    8   1   84.16(  14)    2   1  |    3   1  |  111.16    6 |  110.54    6 |  109.39    6 |  101.91   13  BIG TEN
   7  Kentucky                = 108.68    9   0   70.96( 199)    0   0  |    3   0  |  108.66    7 |  108.77    7 |  108.64    7 |  103.35    9  SEC
   8  UCLA                    = 107.67    8   0   78.83(  52)    1   0  |    3   0  |  107.63    8 |  107.56    8 |  108.06    8 |  116.53    2  BIG TEN
   9  Duke                    = 107.10    6   2   80.26(  39)    0   2  |    1   2  |  107.17    9 |  107.15    9 |  106.69    9 |  102.77   11  ACC
  10  Notre Dame              = 106.58    8   0   77.76(  62)    1   0  |    2   0  |  106.78   10 |  106.63   10 |  105.65   10 |  103.79    8  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
  11  Iowa                    = 104.85    9   1   79.37(  48)    2   1  |    2   1  |  104.85   12 |  104.85   11 |  104.84   11 |  102.78   10  BIG TEN
  12  TCU                     = 104.80   11   0   66.56( 293)    0   0  |    1   0  |  104.91   11 |  104.84   12 |  104.26   12 |  102.30   12  BIG 12
  13  Illinois                = 103.69    7   0   72.54( 171)    0   0  |    1   0  |  104.15   13 |  103.16   16 |  102.73   15 |   96.58   24  BIG TEN
  14  Maryland                = 103.69    7   2   77.26(  69)    0   2  |    1   2  |  103.83   14 |  103.80   14 |  102.92   14 |  100.18   17  BIG TEN
  15  Oklahoma                = 103.67    8   2   73.48( 143)    1   1  |    2   2  |  103.82   15 |  103.82   13 |  102.72   16 |  100.34   16  SEC
  16  Louisville              = 103.55   10   1   67.27( 274)    1   1  |    1   1  |  103.73   16 |  103.27   15 |  103.27   13 |  104.75    7  ACC
  17  Vanderbilt              = 102.64    8   2   67.22( 276)    0   2  |    0   2  |  102.74   17 |  102.76   17 |  101.95   17 |   98.09   20  SEC
  18  Ohio State              = 101.89    8   2   75.61(  98)    0   2  |    1   2  |  101.98   18 |  101.95   18 |  101.37   18 |  100.42   15  BIG TEN
  19  Nebraska                = 101.40    8   1   66.16( 302)    0   1  |    0   1  |  101.72   19 |  101.19   19 |  100.37   19 |   96.43   25  BIG TEN
  20  Tennessee               = 101.04    8   2   74.93( 111)    0   1  |    0   2  |  101.20   20 |  101.09   20 |  100.22   20 |   95.50   27  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
  21  Washington              =  99.12    8   1   74.53( 118)    1   1  |    1   1  |   99.43   21 |   98.34   23 |   99.19   21 |   95.93   26  BIG TEN
  22  North Carolina          =  98.78    7   3   85.78(   9)    0   3  |    1   3  |   98.74   22 |   98.86   21 |   98.84   22 |   98.91   19  ACC
  23  Baylor                  =  98.40    9   1   66.48( 296)    0   1  |    0   1  |   98.65   23 |   98.13   24 |   97.86   24 |   93.66   30  BIG 12
  24  Oklahoma State          =  98.21    9   2   69.35( 237)    0   1  |    2   1  |   98.15   24 |   98.36   22 |   98.22   23 |   89.90   43  BIG 12
  25  Michigan State          =  97.82    8   1   66.94( 282)    0   0  |    0   1  |   97.88   25 |   97.79   25 |   97.62   26 |   97.37   22  BIG TEN
  26  Minnesota               =  97.73    9   0   75.66(  97)    0   0  |    0   0  |   97.74   26 |   97.69   26 |   97.77   25 |  101.50   14  BIG TEN
  27  NC State                =  96.34    7   3   81.38(  32)    0   2  |    0   3  |   96.40   27 |   96.19   28 |   96.40   28 |   94.72   29  ACC
  28  West Virginia           =  96.26    9   1   76.17(  91)    0   1  |    0   1  |   96.17   28 |   96.19   27 |   96.75   27 |   99.57   18  BIG 12
  29  Alabama                 =  94.84    9   2   63.32( 337)    0   1  |    0   1  |   94.78   30 |   94.97   29 |   94.87   29 |   90.41   41  SEC
  30  Mississippi State       =  94.78    8   1   72.82( 164)    0   1  |    2   1  |   94.90   29 |   94.94   30 |   93.93   32 |   92.93   32  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
  31  Virginia Tech           =  94.56    9   0   70.11( 221)    2   0  |    2   0  |   94.64   31 |   94.57   31 |   94.19   31 |   96.85   23  ACC
  32  Ole Miss                =  94.01    7   1   70.12( 219)    0   1  |    1   1  |   93.98   32 |   93.97   32 |   94.21   30 |   97.96   21  SEC
  33  Oregon                  =  92.65    9   2   75.48( 102)    0   0  |    1   1  |   92.62   34 |   92.39   33 |   93.27   33 |   91.97   35  BIG TEN
  34  Miami                   =  92.64    9   1   65.54( 315)    0   1  |    0   1  |   92.94   33 |   91.68   34 |   93.15   34 |   91.31   37  ACC
  35  Butler                  =  91.47   10   0   66.56( 292)    0   0  |    0   0  |   91.68   35 |   91.34   36 |   90.82   35 |   85.40   57  BIG EAST
  36  Virginia                =  91.24    7   3   76.41(  87)    0   1  |    0   2  |   91.35   36 |   91.50   35 |   90.29   37 |   87.64   46  ACC
  37  Indiana                 =  91.11    9   2   71.76( 184)    0   0  |    0   1  |   91.32   37 |   91.31   37 |   89.87   39 |   85.61   52  BIG TEN
  38  Arizona State           =  90.88    9   0   65.70( 312)    0   0  |    0   0  |   90.97   38 |   90.90   38 |   90.45   36 |   91.04   38  BIG 12
  39  California              =  90.49   10   0   70.13( 218)    0   0  |    0   0  |   90.69   39 |   90.39   40 |   89.86   40 |   93.15   31  ACC
  40  Clemson                 =  90.44    9   2   67.65( 265)    0   2  |    0   2  |   90.53   40 |   90.45   39 |   90.02   38 |   90.54   40  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
  41  St. John's              =  89.73    6   3   74.15( 127)    0   2  |    0   2  |   89.90   41 |   89.92   41 |   88.62   48 |   80.60   87  BIG EAST
  42  Georgia                 =  89.04    8   3   71.37( 191)    0   0  |    0   2  |   89.00   43 |   89.10   42 |   89.10   43 |   88.08   44  SEC
  43  Iowa State              =  89.01    9   1   66.56( 294)    0   1  |    0   1  |   88.91   45 |   88.81   46 |   89.80   41 |   92.59   34  BIG 12
  44  Columbia                =  88.99    7   3   84.12(  16)    0   3  |    0   3  |   89.01   42 |   89.09   43 |   88.71   45 |   91.75   36  IVY
  45  BYU                     =  88.93    9   2   70.96( 200)    0   0  |    0   0  |   88.97   44 |   88.98   44 |   88.68   47 |   84.78   61  BIG 12
  46  Syracuse                =  88.81    8   1   71.66( 186)    1   0  |    2   0  |   88.73   47 |   88.73   47 |   89.31   42 |   92.62   33  ACC
  47  Colorado                =  88.79    9   0   72.87( 161)    0   0  |    2   0  |   88.78   46 |   88.85   45 |   88.70   46 |   95.46   28  BIG 12
  48  Princeton               =  88.56    8   3   83.51(  20)    0   1  |    0   1  |   88.54   48 |   88.53   48 |   88.72   44 |   90.35   42  IVY
  49  Wisconsin               =  88.33    7   4   71.25( 192)    0   1  |    0   2  |   88.49   49 |   88.31   49 |   87.69   51 |   80.33   90  BIG TEN
  50  South Dakota State      =  88.08    4   4   86.41(   8)    0   3  |    0   3  |   88.02   50 |   88.13   50 |   88.22   49 |   85.55   54  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
  51  Villanova               =  87.94    5   5   83.42(  21)    0   2  |    0   3  |   87.97   51 |   87.92   51 |   87.82   50 |   86.10   50  BIG EAST
  52  Utah                    =  87.55    7   2   69.73( 229)    0   1  |    0   2  |   87.59   52 |   87.48   53 |   87.50   52 |   85.18   58  BIG 12
  53  Rhode Island            =  87.37    4   4   81.22(  34)    0   0  |    0   3  |   87.37   53 |   87.54   52 |   87.04   54 |   82.68   74  A10
  54  Texas Tech              =  87.24    8   2   71.87( 182)    0   1  |    0   1  |   87.31   54 |   87.07   54 |   87.29   53 |   90.80   39  BIG 12
  55  Fairfield               =  86.86    6   3   81.82(  29)    0   0  |    1   1  |   86.86   55 |   86.82   57 |   86.94   55 |   85.56   53  METRO
  56  Rutgers                 =  86.76   10   2   67.36( 271)    0   1  |    1   2  |   86.79   56 |   86.92   55 |   86.34   56 |   83.14   68  BIG TEN
  57  Harvard                 =  86.04    7   5   81.35(  33)    0   1  |    1   3  |   86.39   57 |   85.49   60 |   85.59   58 |   83.93   64  IVY
  58  Florida                 =  85.92    5   4   78.17(  60)    0   0  |    0   2  |   85.65   59 |   86.86   56 |   85.35   59 |   83.69   66  SEC
  59  Kansas                  =  85.91    6   3   77.75(  63)    0   1  |    0   3  |   86.01   58 |   85.72   58 |   85.80   57 |   86.49   48  BIG 12
  60  Idaho                   =  84.86    6   1   72.31( 176)    0   0  |    0   0  |   84.61   61 |   85.50   59 |   84.73   61 |   82.51   75  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
  61  Green Bay               =  84.67    6   3   79.83(  42)    0   2  |    1   2  |   84.77   60 |   84.84   61 |   83.93   66 |   82.86   72  HORIZON
  62  Richmond                =  84.54    8   2   71.49( 189)    0   0  |    1   1  |   84.44   64 |   84.46   64 |   85.09   60 |   86.17   49  A10
  63  Montana State           =  84.49    2   3   84.14(  15)    0   2  |    0   2  |   84.57   62 |   84.56   63 |   84.02   62 |   79.72   92  BIG SKY
  64  Auburn                  =  84.43    8   2   75.20( 107)    0   0  |    1   1  |   84.46   63 |   84.57   62 |   84.02   63 |   86.63   47  SEC
  65  Florida State           =  84.06    9   1   68.01( 258)    0   0  |    0   0  |   84.15   65 |   84.03   65 |   83.73   67 |   83.59   67  ACC
  66  Kansas State            =  83.89    8   3   73.83( 134)    0   0  |    0   2  |   83.89   67 |   83.84   66 |   83.98   64 |   85.54   55  BIG 12
  67  James Madison           =  83.79    6   5   73.21( 152)    0   0  |    0   2  |   83.80   68 |   83.66   67 |   83.98   65 |   81.57   80  SUN BELT
  68  Miami (OH)              =  83.60    6   1   71.24( 193)    0   0  |    0   0  |   83.75   69 |   83.48   68 |   83.18   69 |   83.99   63  MAC
  69  Murray State            =  83.49    6   4   72.60( 169)    0   0  |    0   2  |   83.50   70 |   83.37   70 |   83.70   68 |   78.98  102  MVC
  70  Rice                    =  83.28    9   1   68.23( 255)    0   0  |    0   1  |   83.32   71 |   83.39   69 |   82.92   73 |   87.64   45  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
  71  UNLV                    =  83.14    4   5   81.70(  31)    0   2  |    0   4  |   83.18   72 |   83.14   71 |   82.96   72 |   79.59   96  MOUNTAIN WEST
  72  Illinois State          =  83.10    8   1   70.41( 206)    0   0  |    0   0  |   83.16   73 |   83.12   72 |   82.77   74 |   82.51   76  MVC
  73  Pennsylvania            =  82.87    7   2   74.31( 123)    0   2  |    0   2  |   82.90   74 |   82.95   73 |   82.58   76 |   84.85   59  IVY
  74  Georgia Tech            =  82.78    5   5   81.81(  30)    0   1  |    1   5  |   82.72   76 |   82.75   74 |   83.05   70 |   81.81   79  ACC
  75  Seton Hall              =  82.78    5   6   84.35(  11)    0   2  |    1   4  |   82.75   75 |   82.72   76 |   82.97   71 |   81.87   78  BIG EAST
  76  Pittsburgh              =  82.75    6   2   58.66( 358)    0   0  |    0   0  |   84.04   66 |   80.82   90 |   80.75   89 |   68.27  210  ACC
  77  Louisiana Tech          =  82.64    5   3   72.31( 178)    0   0  |    0   2  |   82.67   77 |   82.75   75 |   82.34   77 |   81.22   84  SUN BELT
  78  Saint Joseph's          =  82.43    4   3   83.62(  18)    0   2  |    0   2  |   82.51   78 |   82.38   77 |   82.19   79 |   82.74   73  A10
  79  Santa Clara             =  82.31    7   2   75.11( 109)    0   0  |    0   1  |   82.32   79 |   82.30   78 |   82.29   78 |   85.67   51  WCC
  80  Gonzaga                 =  81.99    6   4   74.49( 120)    0   0  |    0   1  |   81.83   83 |   81.96   81 |   82.75   75 |   80.54   88  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
  81  Portland                =  81.89    5   3   70.94( 201)    0   0  |    0   1  |   82.01   80 |   81.87   83 |   81.39   81 |   75.95  125  WCC
  82  Tulane                  =  81.80    7   1   64.09( 328)    0   0  |    0   1  |   81.84   82 |   82.05   80 |   81.11   83 |   79.82   91  AMERICAN
  83  South Florida           =  81.80    8   3   72.68( 165)    0   0  |    0   0  |   81.80   84 |   82.05   79 |   81.29   82 |   83.09   71  AMERICAN
  84  Abilene Christian       =  81.76    6   1   69.76( 227)    0   1  |    0   1  |   81.88   81 |   81.88   82 |   81.04   86 |   80.98   86  UAC
  85  Missouri                =  81.54    7   3   68.13( 256)    0   0  |    0   0  |   81.70   85 |   81.40   85 |   81.09   85 |   79.38   98  SEC
  86  George Mason            =  81.49    8   4   76.50(  84)    0   1  |    0   2  |   81.52   86 |   81.39   86 |   81.53   80 |   83.10   70  A10
  87  Temple                  =  81.25    6   1   76.52(  83)    0   0  |    0   0  |   81.34   87 |   81.21   88 |   80.93   87 |   83.10   69  AMERICAN
  88  Creighton               =  81.19    6   3   78.66(  55)    0   1  |    1   1  |   81.16   89 |   81.81   84 |   80.20   92 |   81.92   77  BIG EAST
  89  Loyola Marymount        =  81.18    7   1   69.17( 241)    0   0  |    0   0  |   81.27   88 |   81.33   87 |   80.54   90 |   81.37   83  WCC
  90  Davidson                =  80.99    4   5   73.83( 133)    0   1  |    0   3  |   80.96   90 |   81.15   89 |   80.79   88 |   75.71  128  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
  91  Houston                 =  80.73    9   1   60.88( 349)    0   1  |    0   1  |   80.87   91 |   80.52   92 |   80.47   91 |   79.65   94  BIG 12
  92  North Dakota State      =  80.62    2   5   79.16(  50)    0   0  |    0   1  |   80.52   92 |   80.57   91 |   81.09   84 |   76.60  114  SUMMIT
  93  Arkansas                =  79.78    8   1   65.82( 311)    0   0  |    0   0  |   80.25   93 |   78.85  101 |   79.49   95 |   81.50   81  SEC
  94  Arizona                 =  79.72    7   2   76.53(  82)    0   2  |    0   2  |   79.76   94 |   79.77   94 |   79.43   97 |   84.83   60  BIG 12
  95  Georgetown              =  79.52    5   5   70.40( 207)    0   0  |    0   2  |   79.70   95 |   79.05   99 |   79.60   94 |   74.22  138  BIG EAST
  96  Stanford                =  79.42    6   5   80.97(  35)    0   1  |    0   2  |   79.12  101 |   79.99   93 |   79.63   93 |   84.62   62  ACC
  97  Missouri State          =  79.40    6   3   72.85( 163)    0   0  |    0   1  |   79.64   96 |   79.35   97 |   78.48  100 |   78.72  104  CUSA
  98  Oregon State            =  79.39    5   4   76.48(  86)    0   1  |    1   1  |   79.37   99 |   79.42   96 |   79.44   96 |   79.32   99  PAC-12
  99  Marshall                =  79.39    6   2   73.10( 154)    0   2  |    0   2  |   79.40   97 |   79.44   95 |   79.22   99 |   83.73   65  SUN BELT
 100  Fresno State            =  79.35    7   1   69.39( 234)    0   0  |    0   1  |   79.39   98 |   79.26   98 |   79.36   98 |   79.58   97  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 101  Army                    =  78.94    6   3   76.15(  92)    0   1  |    0   1  |   79.15  100 |   78.97  100 |   77.99  104 |   78.17  108  PATRIOT
 102  Monmouth                =  78.76    6   2   69.92( 225)    0   1  |    0   1  |   79.04  102 |   78.81  102 |   77.50  110 |   76.49  118  CAA
 103  DePaul                  =  78.15    9   2   65.63( 313)    0   1  |    0   1  |   78.20  103 |   78.21  103 |   77.84  108 |   78.87  103  BIG EAST
 104  Marquette               =  78.03    5   5   76.74(  79)    0   1  |    0   3  |   78.08  105 |   78.13  106 |   77.65  109 |   78.22  107  BIG EAST
 105  Xavier                  =  78.02    6   3   73.38( 146)    0   0  |    0   0  |   78.15  104 |   78.16  105 |   77.18  113 |   76.27  120  BIG EAST
 106  Colorado State          =  78.01    6   3   64.58( 325)    0   0  |    0   0  |   77.87  107 |   78.18  104 |   78.31  101 |   76.12  122  PAC-12
 107  Texas State             =  77.86    9   0   59.99( 353)    0   0  |    0   0  |   78.01  106 |   77.86  108 |   77.23  112 |   75.95  124  PAC-12
 108  California Baptist      =  77.73    6   3   72.44( 172)    0   0  |    0   0  |   77.85  108 |   77.96  107 |   76.82  118 |   77.26  110  BIG WEST
 109  Northwestern            =  77.65    6   5   75.52( 100)    0   0  |    1   1  |   77.62  109 |   77.56  111 |   77.94  105 |   77.11  111  BIG TEN
 110  Wake Forest             =  77.55    7   3   64.05( 329)    0   0  |    0   1  |   77.61  110 |   77.07  115 |   78.18  102 |   75.42  131  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 111  UC Irvine               =  77.50    5   3   69.30( 239)    0   1  |    0   1  |   77.56  112 |   77.14  113 |   77.92  106 |   76.85  113  BIG WEST
 112  Memphis                 =  77.49    6   2   76.88(  77)    0   1  |    1   2  |   77.52  114 |   77.69  110 |   76.99  114 |   80.34   89  AMERICAN
 113  Grand Canyon            =  77.35    6   3   74.54( 117)    0   0  |    1   0  |   77.57  111 |   77.27  112 |   76.61  122 |   79.60   95  MOUNTAIN WEST
 114  Purdue                  =  77.27    6   2   66.75( 288)    0   0  |    0   0  |   77.19  117 |   77.02  116 |   78.07  103 |   81.43   82  BIG TEN
 115  UC San Diego            =  77.26    5   2   71.84( 183)    0   1  |    0   1  |   77.03  119 |   77.78  109 |   77.29  111 |   78.40  105  BIG WEST
 116  Massachusetts           =  77.19    3   6   79.76(  43)    0   2  |    0   2  |   77.31  116 |   77.10  114 |   76.84  117 |   73.89  141  MAC
 117  San Francisco           =  77.15    7   1   70.12( 220)    0   0  |    0   1  |   77.45  115 |   76.52  121 |   76.99  115 |   81.05   85  WCC
 118  Liberty                 =  77.07    3   4   78.07(  61)    0   0  |    0   1  |   77.53  113 |   76.36  125 |   76.44  124 |   73.25  153  CUSA
 119  UC Santa Barbara        =  76.83    6   2   66.06( 304)    0   0  |    0   1  |   77.08  118 |   76.58  120 |   76.23  126 |   75.56  129  BIG WEST
 120  Coastal Carolina        =  76.79    4   3   74.89( 112)    0   0  |    0   2  |   76.84  121 |   76.77  117 |   76.63  121 |   76.27  121  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 121  Texas A&M               =  76.76    8   1   61.54( 346)    0   0  |    0   1  |   76.56  125 |   76.65  118 |   77.84  107 |   85.51   56  SEC
 122  Florida Gulf Coast      =  76.69    3   5   80.63(  38)    0   2  |    0   3  |   76.89  120 |   76.65  119 |   75.93  129 |   72.10  161  ATLANTIC SUN
 123  Northern Colorado       =  76.66    4   3   79.71(  44)    0   1  |    0   2  |   76.68  123 |   76.49  122 |   76.87  116 |   76.94  112  BIG SKY
 124  Southern Indiana        =  76.39    1   7   86.80(   6)    0   2  |    0   3  |   76.57  124 |   75.83  130 |   76.66  119 |   70.65  180  OVC
 125  UIC                     =  76.36    8   2   71.13( 196)    0   1  |    0   2  |   76.32  127 |   76.43  123 |   76.37  125 |   79.13  101  MVC
 126  SMU                     =  76.29    8   3   68.47( 250)    0   0  |    1   1  |   76.34  126 |   76.38  124 |   75.92  130 |   76.08  123  ACC
 127  Middle Tennessee        =  76.29    6   3   76.65(  80)    0   1  |    0   1  |   76.21  128 |   76.27  126 |   76.66  120 |   79.17  100  CUSA
 128  San Diego State         =  76.15    4   6   74.16( 126)    0   0  |    0   2  |   76.13  129 |   76.22  127 |   76.10  127 |   75.75  127  PAC-12
 129  High Point              =  76.07    5   5   69.71( 230)    0   0  |    0   0  |   76.70  122 |   74.84  135 |   75.69  131 |   71.22  174  BIG SOUTH
 130  St. Thomas              =  75.99    4   3   75.18( 108)    0   0  |    0   1  |   76.03  130 |   75.89  129 |   75.98  128 |   73.74  146  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 131  Toledo                  =  75.92    5   3   73.92( 130)    0   2  |    0   2  |   75.98  131 |   75.97  128 |   75.59  133 |   76.46  119  MAC
 132  North Texas             =  75.79    5   2   67.17( 278)    0   1  |    0   1  |   75.66  132 |   75.67  131 |   76.56  123 |   78.25  106  AMERICAN
 133  Jacksonville            =  75.51    2   3   76.96(  76)    0   0  |    0   1  |   75.55  134 |   75.48  132 |   75.40  135 |   73.05  154  ATLANTIC SUN
 134  Washington State        =  75.15    3   6   82.97(  24)    0   1  |    0   3  |   75.56  133 |   74.65  138 |   74.31  138 |   71.41  172  PAC-12
 135  Ball State              =  75.10    2   7   82.83(  25)    0   3  |    0   3  |   75.11  135 |   74.77  137 |   75.68  132 |   73.84  144  MAC
 136  Tulsa                   =  74.96    6   2   60.15( 352)    1   0  |    1   0  |   74.78  138 |   75.14  133 |   75.44  134 |   73.95  140  AMERICAN
 137  Belmont                 =  74.94    3   7   82.40(  26)    0   2  |    0   5  |   74.95  137 |   74.98  134 |   74.78  136 |   75.02  134  MVC
 138  Lehigh                  =  74.82    4   5   77.26(  70)    0   1  |    0   1  |   75.01  136 |   74.79  136 |   74.06  144 |   72.48  158  PATRIOT
 139  Cincinnati              =  74.27    6   4   70.26( 212)    0   0  |    0   1  |   74.27  140 |   74.20  142 |   74.43  137 |   76.51  117  BIG 12
 140  UC Davis                =  74.27    4   5   74.23( 124)    0   0  |    0   0  |   74.28  139 |   74.35  139 |   74.14  142 |   72.26  160  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 141  Pepperdine              =  74.18    3   4   73.35( 149)    0   0  |    0   1  |   74.21  141 |   74.15  143 |   74.14  141 |   72.28  159  WCC
 142  Southern Miss           =  74.16    6   2   66.67( 291)    0   0  |    0   1  |   74.10  142 |   74.23  141 |   74.28  139 |   75.53  130  SUN BELT
 143  South Dakota            =  74.11    5   3   67.67( 264)    0   0  |    0   0  |   74.06  143 |   74.27  140 |   74.08  143 |   73.81  145  SUMMIT
 144  UTSA                    =  73.90    4   3   72.36( 175)    0   0  |    0   0  |   73.84  144 |   73.86  145 |   74.24  140 |   75.41  132  AMERICAN
 145  Youngstown State        =  73.78    3   4   71.18( 194)    0   0  |    0   1  |   73.84  145 |   73.92  144 |   73.26  149 |   69.49  193  HORIZON
 146  UCF                     =  73.75    9   3   65.87( 310)    0   0  |    0   0  |   73.68  147 |   73.81  146 |   73.94  145 |   77.27  109  BIG 12
 147  Dayton                  =  73.67    4   4   76.37(  88)    0   0  |    0   1  |   73.74  146 |   73.63  147 |   73.44  146 |   73.68  147  A10
 148  Idaho State             =  73.33    6   4   70.20( 215)    0   0  |    0   1  |   73.33  148 |   73.36  148 |   73.30  148 |   73.55  148  BIG SKY
 149  Binghamton              =  73.27    7   4   74.66( 115)    0   0  |    0   0  |   73.25  151 |   73.26  150 |   73.35  147 |   76.53  116  AM. EAST
 150  George Washington       =  73.22    4   5   73.38( 147)    0   0  |    0   1  |   73.31  149 |   73.33  149 |   72.64  153 |   71.80  167  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 151  Eastern Washington      =  73.03    3   4   75.69(  96)    0   0  |    0   0  |   73.27  150 |   72.70  154 |   72.65  152 |   70.15  188  BIG SKY
 152  Towson                  =  73.02    4   4   77.57(  66)    0   2  |    0   2  |   73.15  153 |   73.11  151 |   72.27  158 |   71.10  178  CAA
 153  Sacramento State        =  72.89    5   3   65.94( 307)    0   0  |    0   0  |   73.25  152 |   72.26  159 |   72.48  155 |   70.28  186  BIG WEST
 154  Elon                    =  72.87    4   3   73.02( 156)    0   0  |    0   1  |   72.98  154 |   72.81  152 |   72.49  154 |   71.58  168  CAA
 155  La Salle                =  72.79    3   4   80.21(  41)    0   0  |    0   1  |   72.80  156 |   72.69  155 |   72.92  151 |   75.10  133  A10
 156  VCU                     =  72.78    5   4   67.28( 273)    0   1  |    0   2  |   72.96  155 |   72.60  156 |   72.33  157 |   69.35  196  A10
 157  App State               =  72.63    5   3   71.57( 188)    0   0  |    0   0  |   72.75  157 |   72.71  153 |   71.95  161 |   74.02  139  SUN BELT
 158  Chattanooga             =  72.53    5   3   65.34( 317)    0   0  |    0   0  |   72.49  158 |   72.29  158 |   73.14  150 |   69.22  197  SOCON
 159  UMBC                    =  72.32    4   5   69.28( 240)    0   0  |    0   0  |   72.48  159 |   72.23  161 |   71.82  164 |   67.84  215  AM. EAST
 160  Stony Brook             =  72.23    5   1   66.51( 295)    0   0  |    0   0  |   72.28  160 |   72.34  157 |   71.76  167 |   73.30  152  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 161  Ohio                    =  72.21    3   3   74.41( 122)    0   0  |    0   1  |   72.23  161 |   72.26  160 |   72.03  160 |   73.39  151  MAC
 162  Boise State             =  71.97    4   4   68.01( 259)    0   0  |    0   0  |   71.93  162 |   71.80  165 |   72.43  156 |   71.50  169  PAC-12
 163  Radford                 =  71.88    5   3   74.88( 113)    0   1  |    0   2  |   71.89  163 |   71.99  163 |   71.67  171 |   75.81  126  BIG SOUTH
 164  Austin Peay             =  71.75    3   3   65.91( 308)    0   0  |    0   0  |   71.75  164 |   71.81  164 |   71.66  172 |   68.88  202  UAC
 165  Southern Utah           =  71.75    3   4   72.67( 166)    0   0  |    0   0  |   71.70  165 |   72.18  162 |   71.16  177 |   68.45  209  BIG SKY
 166  New Mexico              =  71.61    2   6   76.02(  95)    0   0  |    0   2  |   71.57  167 |   71.63  167 |   71.78  165 |   70.09  189  MOUNTAIN WEST
 167  Northern Iowa           =  71.58    1   7   82.99(  23)    0   1  |    0   3  |   71.51  168 |   71.61  168 |   71.83  163 |   69.92  190  MVC
 168  East Tennessee State    =  71.55    6   3   68.38( 254)    0   1  |    0   2  |   71.65  166 |   71.66  166 |   70.90  179 |   72.62  157  SOCON
 169  Providence              =  71.39    3   7   71.75( 185)    0   1  |    0   2  |   71.32  169 |   71.30  171 |   71.89  162 |   66.76  221  BIG EAST
 170  Troy                    =  71.36    3   5   73.94( 129)    0   1  |    0   2  |   71.26  171 |   71.42  170 |   71.70  170 |   73.89  142  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 171  Charleston              =  71.33    4   2   70.14( 217)    0   1  |    0   2  |   71.19  175 |   71.17  175 |   72.23  159 |   79.66   93  CAA
 172  Drexel                  =  71.31    4   4   72.31( 177)    0   0  |    0   1  |   71.28  170 |   71.44  169 |   71.17  176 |   71.21  175  CAA
 173  Hawai'i                 =  71.30    2   7   80.21(  40)    0   0  |    0   3  |   71.23  173 |   71.21  173 |   71.76  166 |   72.04  164  MOUNTAIN WEST
 174  Furman                  =  71.26    5   4   68.11( 257)    0   0  |    0   0  |   71.25  172 |   71.04  177 |   71.74  168 |   68.51  206  SOCON
 175  Sam Houston             =  71.15    3   2   72.57( 170)    0   0  |    0   0  |   71.08  176 |   71.02  178 |   71.71  169 |   73.02  155  CUSA
 176  New Mexico State        =  71.15    6   4   67.77( 262)    0   0  |    0   0  |   71.22  174 |   71.25  172 |   70.64  183 |   67.50  216  CUSA
 177  Central Arkansas        =  71.08    2   4   73.62( 141)    0   1  |    0   1  |   70.98  177 |   71.12  176 |   71.45  174 |   69.10  199  UAC
 178  Eastern Kentucky        =  70.92    5   2   62.65( 342)    0   0  |    0   0  |   70.87  179 |   70.94  180 |   71.08  178 |   73.85  143  UAC
 179  Boston College          =  70.90    5   5   70.35( 208)    0   0  |    0   2  |   70.85  180 |   70.84  181 |   71.18  175 |   69.63  192  ACC
 180  Saint Louis             =  70.81    7   4   67.05( 281)    0   0  |    0   0  |   70.65  181 |   71.20  174 |   70.79  182 |   70.62  181  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 181  San Diego               =  70.78    6   4   69.91( 226)    0   0  |    0   1  |   70.90  178 |   70.95  179 |   69.93  189 |   70.42  183  WCC
 182  Arkansas State          =  70.56    2   6   70.26( 211)    0   0  |    0   0  |   70.38  185 |   70.37  184 |   71.66  173 |   68.50  207  SUN BELT
 183  Maine                   =  70.54    4   5   77.40(  67)    0   2  |    0   3  |   70.55  182 |   70.54  183 |   70.48  184 |   73.40  149  AM. EAST
 184  Vermont                 =  70.43    5   4   70.07( 223)    0   0  |    0   1  |   70.40  184 |   70.26  185 |   70.85  181 |   75.00  135  AM. EAST
 185  Howard                  =  70.40    3   7   73.76( 135)    0   0  |    0   1  |   70.42  183 |   70.57  182 |   70.02  188 |   67.27  218  MEAC
 186  Utah Valley             =  70.24    3   4   75.48( 101)    0   0  |    0   1  |   70.30  186 |   70.17  186 |   70.12  186 |   70.34  185  BIG WEST
 187  Holy Cross              =  70.04    4   4   73.37( 148)    0   0  |    0   0  |   70.01  187 |   70.07  187 |   70.14  185 |   72.09  162  PATRIOT
 188  Southern Illinois       =  69.97    6   2   65.24( 320)    0   0  |    0   1  |   69.98  188 |   69.86  188 |   70.12  187 |   71.17  177  MVC
 189  Air Force               =  69.86    3   6   70.25( 213)    0   0  |    0   0  |   69.91  189 |   69.85  189 |   69.69  191 |   66.14  225  MOUNTAIN WEST
 190  Bradley                 =  69.75    5   5   70.49( 205)    0   0  |    0   2  |   69.74  191 |   69.82  190 |   69.68  192 |   71.23  173  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 191  Fairleigh Dickinson     =  69.53    4   5   82.10(  27)    0   4  |    0   4  |   69.90  190 |   68.90  199 |   69.14  198 |   72.63  156  NEC
 192  Georgia Southern        =  69.47    1   6   68.39( 253)    0   0  |    0   0  |   69.23  195 |   69.26  192 |   70.89  180 |   66.43  224  SUN BELT
 193  Duquesne                =  69.33    7   1   65.57( 314)    0   1  |    0   1  |   69.26  194 |   69.38  191 |   69.54  193 |   76.60  115  A10
 194  Pacific                 =  69.27    3   5   75.52(  99)    0   1  |    0   1  |   69.36  192 |   69.18  195 |   69.04  199 |   70.16  187  WCC
 195  William & Mary          =  69.26    5   2   67.18( 277)    0   0  |    0   1  |   69.29  193 |   69.21  194 |   69.21  197 |   73.39  150  CAA
 196  Purdue Fort Wayne       =  68.95    4   4   69.61( 231)    0   0  |    0   0  |   68.82  199 |   68.81  201 |   69.77  190 |   71.18  176  HORIZON
 197  Charlotte               =  68.93    3   5   73.33( 150)    0   0  |    0   0  |   68.82  198 |   68.93  198 |   69.41  194 |   71.43  171  AMERICAN
 198  Robert Morris           =  68.93    5   5   70.21( 214)    0   0  |    0   1  |   68.89  197 |   69.02  197 |   68.97  200 |   69.36  195  HORIZON
 199  Navy                    =  68.90    5   4   72.43( 173)    0   1  |    0   1  |   68.92  196 |   68.85  200 |   68.89  201 |   74.33  137  PATRIOT
 200  Old Dominion            =  68.73    3   6   73.38( 145)    0   0  |    0   2  |   68.64  200 |   68.59  202 |   69.36  195 |   70.82  179  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 201  Western Illinois        =  68.66    4   3   65.28( 319)    0   1  |    0   1  |   68.33  201 |   69.05  196 |   69.34  196 |   71.90  165  OVC
 202  Eastern Michigan        =  68.33    0   7   84.34(  12)    0   2  |    0   3  |   68.25  202 |   68.21  204 |   68.84  202 |   63.89  257  MAC
 203  Bryant                  =  68.20    6   1   61.03( 347)    0   0  |    0   0  |   67.89  208 |   69.25  193 |   67.58  211 |   71.88  166  AM. EAST
 204  UAB                     =  68.19    2   4   70.32( 209)    0   0  |    0   1  |   68.09  205 |   68.41  203 |   68.24  205 |   66.47  222  AMERICAN
 205  Longwood                =  68.15    3   4   73.62( 140)    0   0  |    0   0  |   68.15  204 |   68.14  205 |   68.18  206 |   70.56  182  BIG SOUTH
 206  Florida Atlantic        =  68.04    4   5   72.64( 168)    0   1  |    0   2  |   68.20  203 |   68.04  206 |   67.36  212 |   67.87  214  AMERICAN
 207  Montana                 =  67.95    2   4   78.88(  51)    0   0  |    0   1  |   67.94  207 |   67.96  208 |   68.00  208 |   65.69  231  BIG SKY
 208  UT Arlington            =  67.73    3   4   67.27( 275)    0   1  |    0   1  |   68.08  206 |   66.77  217 |   68.04  207 |   65.34  236  UAC
 209  North Florida           =  67.72    5   3   68.99( 243)    0   0  |    0   0  |   67.80  209 |   67.98  207 |   66.90  215 |   68.78  204  ATLANTIC SUN
 210  Penn State              =  67.71    1   8   79.25(  49)    0   1  |    0   2  |   67.59  211 |   67.53  209 |   68.56  204 |   69.38  194  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 211  Stephen F. Austin       =  67.68    2   3   70.14( 216)    0   0  |    0   0  |   67.65  210 |   67.13  212 |   68.83  203 |   68.83  203  SOUTHLAND
 212  Western Kentucky        =  67.42    3   3   69.36( 236)    0   1  |    0   1  |   67.53  212 |   67.48  210 |   66.86  216 |   65.71  230  CUSA
 213  East Texas A&M          =  67.20    3   5   73.63( 139)    0   1  |    0   1  |   67.27  213 |   67.24  211 |   66.81  217 |   64.74  246  SOUTHLAND
 214  Cleveland State         =  67.07    4   4   66.84( 286)    0   0  |    0   0  |   66.90  215 |   67.09  213 |   67.72  210 |   68.90  201  HORIZON
 215  Brown                   =  66.92    5   6   66.93( 283)    0   1  |    0   1  |   66.77  216 |   66.78  216 |   67.83  209 |   67.43  217  IVY
 216  Western Michigan        =  66.86    3   4   71.09( 197)    0   0  |    0   1  |   67.05  214 |   66.33  220 |   67.06  213 |   66.02  227  MAC
 217  Delaware                =  66.75    3   6   73.72( 136)    0   0  |    0   3  |   66.67  217 |   66.84  214 |   66.93  214 |   62.82  267  CUSA
 218  Drake                   =  66.65    3   7   73.67( 138)    0   1  |    0   2  |   66.59  218 |   66.80  215 |   66.63  219 |   64.92  244  MVC
 219  North Alabama           =  66.63    4   3   73.85( 131)    0   1  |    0   3  |   66.58  219 |   66.72  218 |   66.65  218 |   72.05  163  UAC
 220  Iona                    =  66.33    5   5   66.43( 298)    0   1  |    0   1  |   66.35  220 |   66.49  219 |   65.90  225 |   64.67  247  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 221  St. Bonaventure         =  66.21    5   3   65.03( 321)    0   0  |    0   0  |   66.17  221 |   66.18  221 |   66.39  220 |   68.17  211  A10
 222  Milwaukee               =  65.84    3   8   72.90( 160)    0   0  |    0   1  |   65.91  222 |   65.92  222 |   65.40  232 |   62.43  273  HORIZON
 223  Oakland                 =  65.83    3   4   78.72(  53)    0   1  |    0   2  |   65.84  224 |   65.80  223 |   65.86  226 |   68.16  212  HORIZON
 224  Bowling Green           =  65.77    3   5   67.64( 266)    0   0  |    0   0  |   65.89  223 |   65.67  224 |   65.45  231 |   65.31  240  MAC
 225  Siena                   =  65.53    6   5   65.34( 318)    0   0  |    0   1  |   65.58  226 |   65.63  225 |   65.14  235 |   66.83  220  METRO
 226  Lamar                   =  65.51    1   6   77.71(  65)    0   0  |    0   0  |   65.29  229 |   65.60  226 |   66.33  221 |   65.43  235  SOUTHLAND
 227  UNC Wilmington          =  65.45    3   2   59.10( 356)    0   0  |    0   0  |   65.59  225 |   65.52  228 |   64.69  242 |   59.88  295  CAA
 228  Akron                   =  65.44    2   7   81.93(  28)    0   2  |    0   3  |   65.51  227 |   65.57  227 |   64.92  238 |   62.68  268  MAC
 229  Nicholls                =  65.37    3   5   67.13( 279)    0   0  |    0   2  |   65.36  228 |   65.47  229 |   65.20  233 |   61.97  277  SOUTHLAND
 230  East Carolina           =  65.18    3   5   72.93( 159)    0   0  |    0   1  |   64.94  233 |   65.20  231 |   66.22  222 |   69.15  198  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 231  Florida International   =  65.12    2   5   66.01( 306)    0   0  |    0   1  |   65.05  231 |   65.01  236 |   65.62  229 |   63.43  261  CUSA
 232  Loyola Chicago          =  65.11    3   6   71.07( 198)    0   0  |    0   0  |   64.96  232 |   65.03  235 |   65.90  224 |   65.29  241  A10
 233  Tarleton State          =  65.05    2   4   72.07( 181)    0   2  |    0   2  |   65.07  230 |   65.12  232 |   64.81  240 |   64.57  250  UAC
 234  Kent State              =  64.95    1   6   70.82( 204)    0   0  |    0   1  |   64.59  235 |   65.30  230 |   65.82  227 |   65.33  238  MAC
 235  Lindenwood              =  64.74    1   9   72.36( 174)    0   1  |    0   1  |   64.42  238 |   65.08  233 |   65.46  230 |   62.94  265  OVC
 236  UL Monroe               =  64.69    1   7   68.94( 245)    0   0  |    0   1  |   64.51  236 |   64.42  239 |   65.97  223 |   60.93  286  SUN BELT
 237  Kansas City             =  64.65    2   6   74.07( 128)    0   1  |    0   1  |   64.81  234 |   64.52  238 |   64.20  246 |   62.56  271  SUMMIT
 238  Cal State Fullerton     =  64.56    4   3   68.41( 252)    0   0  |    0   0  |   64.39  240 |   64.30  241 |   65.75  228 |   69.71  191  BIG WEST
 239  NJIT                    =  64.55    7   3   60.55( 350)    0   0  |    0   0  |   64.45  237 |   64.60  237 |   64.85  239 |   69.00  200  AM. EAST
 240  Southern                =  64.52    0   9   95.10(   2)    0   3  |    0   6  |   64.15  243 |   65.07  234 |   65.07  237 |   65.11  243  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 241  Loyola Maryland         =  64.45    3   4   64.48( 326)    0   0  |    0   0  |   64.41  239 |   64.42  240 |   64.70  241 |   62.27  274  PATRIOT
 242  McNeese                 =  64.36    2   7   73.61( 142)    0   1  |    0   1  |   64.27  241 |   64.19  242 |   65.07  236 |   68.11  213  SOUTHLAND
 243  UAlbany                 =  64.22    7   2   62.29( 344)    0   0  |    0   1  |   64.04  245 |   64.13  243 |   65.14  234 |   74.80  136  AM. EAST
 244  North Carolina A&T      =  64.13    1   6   77.03(  72)    0   1  |    0   1  |   64.25  242 |   64.08  244 |   63.70  252 |   62.90  266  CAA
 245  Hofstra                 =  64.02    3   3   67.44( 270)    0   0  |    0   0  |   64.06  244 |   64.06  245 |   63.80  250 |   65.58  232  CAA
 246  Indiana State           =  63.98    6   3   59.60( 355)    0   0  |    0   0  |   64.03  246 |   63.97  247 |   63.79  251 |   65.32  239  MVC
 247  Bucknell                =  63.97    3   7   66.16( 303)    0   0  |    0   0  |   63.83  247 |   64.02  246 |   64.46  243 |   59.64  297  PATRIOT
 248  Weber State             =  63.88    3   4   63.32( 338)    0   0  |    0   0  |   63.78  249 |   63.90  249 |   64.31  244 |   62.65  269  BIG SKY
 249  IU Indianapolis         =  63.82    3   4   66.68( 290)    0   0  |    0   0  |   63.78  248 |   63.83  251 |   64.01  248 |   64.59  249  HORIZON
 250  Wichita State           =  63.72    3   5   69.56( 232)    0   1  |    0   1  |   63.66  250 |   63.81  252 |   63.83  249 |   64.30  252  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 251  Tennessee Tech          =  63.67    3   5   70.90( 202)    0   0  |    0   1  |   63.41  253 |   63.93  248 |   64.27  245 |   66.47  223  SOCON
 252  UTEP                    =  63.60    5   4   64.66( 323)    0   0  |    0   0  |   63.63  251 |   63.64  255 |   63.42  255 |   65.34  237  MOUNTAIN WEST
 253  Oral Roberts            =  63.53    1   8   87.84(   5)    0   3  |    0   4  |   63.35  254 |   63.66  254 |   64.06  247 |   63.24  262  SUMMIT
 254  Detroit Mercy           =  63.34    4   5   66.93( 284)    0   2  |    0   2  |   63.49  252 |   63.42  256 |   62.53  264 |   61.03  285  HORIZON
 255  Seattle U               =  63.23    4   5   66.42( 299)    0   1  |    0   1  |   63.19  255 |   63.73  253 |   62.50  265 |   60.52  289  WCC
 256  Nevada                  =  63.21    1   7   72.98( 157)    0   0  |    0   0  |   63.18  256 |   63.10  257 |   63.51  254 |   61.83  280  MOUNTAIN WEST
 257  Quinnipiac              =  62.88    2   6   66.22( 301)    0   0  |    0   1  |   62.60  262 |   63.09  258 |   63.65  253 |   64.86  245  METRO
 258  Incarnate Word          =  62.87    3   5   73.43( 144)    0   0  |    0   0  |   62.87  257 |   62.71  261 |   63.15  257 |   66.93  219  SOUTHLAND
 259  Cal State Northridge    =  62.83    3   4   71.49( 190)    0   0  |    0   0  |   62.75  260 |   62.80  260 |   63.20  256 |   65.52  234  BIG WEST
 260  New Hampshire           =  62.75    4   4   58.35( 359)    0   0  |    0   0  |   62.86  258 |   62.51  263 |   62.69  259 |   60.35  292  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 261  Louisiana               =  62.74    4   5   65.87( 309)    0   0  |    0   0  |   62.81  259 |   62.90  259 |   62.14  269 |   61.23  284  SUN BELT
 262  Yale                    =  62.63    4   3   63.32( 339)    0   0  |    0   0  |   62.64  261 |   62.69  262 |   62.44  266 |   64.15  255  IVY
 263  UT Rio Grande Valley    =  62.23    1   8   76.36(  89)    0   0  |    0   0  |   62.12  263 |   62.29  264 |   62.55  263 |   61.50  282  SOUTHLAND
 264  Hampton                 =  62.12    1   6   73.23( 151)    0   0  |    0   0  |   61.52  275 |   63.84  250 |   61.52  275 |   58.21  308  CAA
 265  San José State          =  62.03    4   5   72.87( 162)    0   2  |    0   3  |   62.11  264 |   62.08  266 |   61.62  274 |   64.32  251  MOUNTAIN WEST
 266  Samford                 =  62.02    2   6   77.72(  64)    0   0  |    0   2  |   62.00  265 |   62.00  267 |   62.11  271 |   63.56  259  SOCON
 267  Sacred Heart            =  62.01    1   7   68.44( 251)    0   1  |    0   2  |   62.00  266 |   61.96  268 |   62.12  270 |   54.02  331  METRO
 268  Norfolk State           =  61.92    3   4   76.11(  94)    0   1  |    0   2  |   61.75  269 |   62.10  265 |   62.27  268 |   71.49  170  MEAC
 269  Wyoming                 =  61.89    3   5   74.54( 116)    0   0  |    0   1  |   61.87  267 |   61.56  274 |   62.61  260 |   68.54  205  MOUNTAIN WEST
 270  Wofford                 =  61.81    4   5   69.39( 235)    0   0  |    0   1  |   61.63  272 |   61.79  270 |   62.58  261 |   65.75  229  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 271  Stetson                 =  61.78    2   7   75.33( 104)    0   1  |    0   3  |   61.69  270 |   61.57  273 |   62.56  262 |   63.54  260  ATLANTIC SUN
 272  Western Carolina        =  61.72    6   2   56.81( 361)    0   0  |    0   0  |   61.79  268 |   61.78  271 |   61.26  279 |   60.43  290  SOCON
 273  Utah State              =  61.70    2   8   79.54(  45)    0   2  |    0   3  |   61.58  273 |   61.90  269 |   61.83  272 |   62.11  276  PAC-12
 274  Alabama A&M             =  61.60    2   5   80.81(  36)    0   1  |    0   3  |   61.46  276 |   61.48  277 |   62.42  267 |   65.57  233  SWAC
 275  Buffalo                 =  61.58    4   5   67.58( 267)    0   0  |    0   1  |   61.65  271 |   61.56  275 |   61.30  278 |   62.48  272  MAC
 276  Jackson State           =  61.55    1   5   76.97(  75)    0   0  |    0   1  |   61.54  274 |   61.53  276 |   61.67  273 |   59.63  298  SWAC
 277  Little Rock             =  61.29    2   7   74.52( 119)    0   1  |    0   1  |   61.07  280 |   61.75  272 |   61.40  277 |   64.28  253  UAC
 278  Central Michigan        =  61.21    1   7   86.50(   7)    0   2  |    0   4  |   60.91  284 |   60.99  284 |   62.89  258 |   70.40  184  MAC
 279  Northeastern            =  61.21    3   5   63.47( 334)    0   0  |    0   0  |   61.22  278 |   61.37  279 |   60.85  283 |   59.37  299  CAA
 280  Northern Arizona        =  61.13    0   7   83.71(  17)    0   1  |    0   2  |   61.27  277 |   61.23  280 |   60.30  290 |   60.40  291  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 281  Marist                  =  61.02    2   8   67.91( 260)    0   0  |    0   0  |   61.06  281 |   61.09  282 |   60.73  285 |   58.58  306  METRO
 282  Omaha                   =  61.00    3   6   72.15( 180)    0   1  |    0   1  |   61.15  279 |   61.20  281 |   60.00  294 |   58.71  304  SUMMIT
 283  Morehead State          =  60.99    0   9   71.16( 195)    0   2  |    0   2  |   61.04  282 |   61.04  283 |   60.72  286 |   55.54  328  OVC
 284  South Alabama           =  60.80    3   6   67.49( 269)    0   0  |    0   0  |   60.38  287 |   61.38  278 |   61.48  276 |   64.60  248  SUN BELT
 285  Mercer                  =  60.78    6   2   58.80( 357)    0   0  |    0   1  |   60.64  286 |   60.93  285 |   61.11  280 |   68.46  208  SOCON
 286  Canisius                =  60.77    4   5   66.69( 289)    0   0  |    0   1  |   60.94  283 |   60.72  287 |   60.13  292 |   60.29  293  METRO
 287  Dartmouth               =  60.66    4   3   60.92( 348)    0   0  |    0   0  |   60.79  285 |   60.81  286 |   59.86  297 |   61.35  283  IVY
 288  Saint Mary's            =  60.41    1   8   73.06( 155)    0   0  |    0   0  |   60.31  288 |   60.36  289 |   60.95  282 |   63.10  263  WCC
 289  Fordham                 =  60.23    4   5   61.64( 345)    0   1  |    0   1  |   60.17  290 |   60.27  290 |   60.38  288 |   61.85  279  A10
 290  SIU Edwardsville        =  60.13    2   5   68.70( 247)    0   0  |    0   0  |   60.21  289 |   60.18  292 |   59.72  298 |   61.66  281  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 291  Denver                  =  60.07    1   6   75.24( 106)    0   1  |    0   2  |   59.93  291 |   59.96  294 |   60.85  284 |   60.02  294  WCC
 292  Jacksonville State      =  60.05    1   5   67.08( 280)    0   0  |    0   0  |   59.79  294 |   60.47  288 |   60.38  287 |   63.04  264  CUSA
 293  Long Island University  =  60.02    2   6   73.83( 132)    0   0  |    0   0  |   59.90  292 |   60.23  291 |   60.17  291 |   59.36  300  NEC
 294  UC Riverside            =  60.00    0   7   74.16( 125)    0   0  |    0   0  |   59.81  293 |   59.87  295 |   61.04  281 |   59.21  301  BIG WEST
 295  Northwestern State      =  59.64    2   5   80.66(  37)    0   2  |    0   2  |   59.43  299 |   60.01  293 |   59.88  296 |   66.14  226  SOUTHLAND
 296  UNC Greensboro          =  59.63    3   4   59.92( 354)    0   0  |    0   2  |   59.58  297 |   59.55  297 |   59.99  295 |   59.72  296  SOCON
 297  Campbell                =  59.57    2   8   69.49( 233)    0   0  |    0   1  |   59.44  298 |   59.48  298 |   60.33  289 |   62.13  275  CAA
 298  Northern Illinois       =  59.56    3   5   64.65( 324)    0   0  |    0   0  |   59.59  295 |   59.66  296 |   59.22  303 |   60.82  287  HORIZON
 299  South Carolina Upstate  =  59.47    5   3   62.45( 343)    0   0  |    0   1  |   59.59  296 |   59.40  299 |   59.11  304 |   62.58  270  BIG SOUTH
 300  Cal State Bakersfield   =  59.28    1   6   77.03(  73)    0   1  |    0   2  |   59.36  300 |   59.15  302 |   59.22  302 |   59.04  303  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 301  Cornell                 =  59.24    4   5   63.77( 332)    0   1  |    0   2  |   59.12  303 |   59.33  300 |   59.62  299 |   61.91  278  IVY
 302  Grambling               =  59.13    1   8   76.34(  90)    0   0  |    0   2  |   59.12  302 |   59.05  305 |   59.30  301 |   58.12  310  SWAC
 303  Southeast Missouri Stat =  59.05    2   8   76.49(  85)    0   2  |    0   2  |   59.30  301 |   57.94  312 |   60.08  293 |   63.85  258  OVC
 304  Winthrop                =  59.02    2   6   67.55( 268)    0   0  |    0   1  |   58.99  305 |   59.17  301 |   58.88  306 |   55.85  323  BIG SOUTH
 305  Portland State          =  59.00    0  10   75.29( 105)    0   0  |    0   0  |   59.09  304 |   59.10  303 |   58.43  311 |   53.97  333  BIG SKY
 306  West Georgia            =  58.90    5   2   54.66( 362)    0   0  |    0   1  |   58.73  307 |   58.93  307 |   59.56  300 |   65.92  228  UAC
 307  Bethune-Cookman         =  58.84    3   4   63.21( 340)    0   0  |    0   1  |   58.93  306 |   59.03  306 |   58.10  312 |   56.13  317  SWAC
 308  Northern Kentucky       =  58.53    1   7   78.27(  58)    0   2  |    0   2  |   58.22  309 |   59.06  304 |   58.82  308 |   63.99  256  HORIZON
 309  Eastern Illinois        =  58.36    1   9   78.69(  54)    0   1  |    0   2  |   58.46  308 |   58.55  308 |   57.56  315 |   56.09  319  OVC
 310  Lipscomb                =  58.29    1   6   76.15(  93)    0   1  |    0   2  |   58.13  310 |   58.32  309 |   58.91  305 |   59.06  302  ATLANTIC SUN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 311  Georgia State           =  58.12    0   8   70.31( 210)    0   1  |    0   1  |   58.01  311 |   57.96  311 |   58.87  307 |   55.83  324  SUN BELT
 312  UT Martin               =  58.00    2   7   78.33(  57)    0   0  |    0   3  |   57.92  312 |   57.86  313 |   58.59  310 |   65.12  242  OVC
 313  Kennesaw State          =  57.62    2   4   69.74( 228)    0   0  |    0   1  |   57.19  317 |   57.99  310 |   58.78  309 |   64.19  254  CUSA
 314  Wright State            =  57.61    0   7   69.34( 238)    0   1  |    0   1  |   57.64  314 |   57.63  314 |   57.47  316 |   53.80  336  HORIZON
 315  Utah Tech               =  57.52    1   6   72.22( 179)    0   0  |    0   0  |   57.50  315 |   57.45  315 |   57.72  314 |   60.78  288  BIG SKY
 316  Lafayette               =  57.41    1   7   63.86( 331)    0   0  |    0   2  |   57.71  313 |   56.43  321 |   57.92  313 |   53.74  338  PATRIOT
 317  Mercyhurst              =  57.22    1   7   66.75( 287)    0   1  |    0   1  |   57.32  316 |   57.36  316 |   56.57  318 |   52.58  342  NEC
 318  Valparaiso              =  56.67    1   7   70.87( 203)    0   1  |    0   1  |   56.69  318 |   56.76  317 |   56.38  320 |   51.56  346  MVC
 319  Maryland Eastern Shore  =  56.48    0  10   84.52(  10)    0   0  |    0   4  |   56.33  319 |   56.47  320 |   57.14  317 |   58.67  305  MEAC
 320  American University     =  56.37    0   7   69.13( 242)    0   0  |    0   0  |   56.33  320 |   56.47  319 |   56.38  319 |   52.10  344  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 321  Coppin State            =  56.16    1   8   78.22(  59)    0   2  |    0   3  |   56.25  321 |   56.16  322 |   55.73  323 |   58.50  307  MEAC
 322  Texas A&M-Corpus Christ =  56.11    2   4   72.97( 158)    0   1  |    0   1  |   55.91  323 |   56.70  318 |   55.87  322 |   56.12  318  SOUTHLAND
 323  Arkansas-Pine Bluff     =  56.04    1   8   78.63(  56)    0   0  |    0   1  |   56.21  322 |   55.93  324 |   55.49  326 |   56.40  315  SWAC
 324  Rider                   =  55.66    2   5   63.70( 333)    0   0  |    0   0  |   55.70  324 |   55.74  325 |   55.34  328 |   55.51  329  METRO
 325  Alabama State           =  55.55    0   6   74.42( 121)    0   0  |    0   1  |   55.42  325 |   55.54  326 |   56.12  321 |   55.54  327  SWAC
 326  Manhattan               =  55.31    2   7   62.75( 341)    0   0  |    0   0  |   55.19  328 |   56.04  323 |   54.47  334 |   56.79  313  METRO
 327  Queens University       =  55.31    2   5   66.48( 297)    0   1  |    0   2  |   55.35  326 |   55.34  328 |   55.07  329 |   55.91  322  ATLANTIC SUN
 328  Boston University       =  55.23    1   8   63.37( 336)    0   0  |    0   0  |   55.14  329 |   55.27  329 |   55.53  325 |   53.96  334  PATRIOT
 329  Evansville              =  55.07    1   8   68.84( 246)    0   1  |    0   1  |   54.77  330 |   55.49  327 |   55.61  324 |   57.23  312  MVC
 330  Tennessee State         =  54.97    2   6   68.58( 249)    0   2  |    0   2  |   55.30  327 |   54.30  332 |   54.81  331 |   54.81  330  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 331  New Haven               =  54.75    2   6   65.54( 316)    0   1  |    0   1  |   54.76  331 |   54.86  330 |   54.52  333 |   53.02  340  NEC
 332  SE Louisiana            =  54.53    2   6   79.47(  47)    0   3  |    0   3  |   54.40  332 |   54.64  331 |   54.90  330 |   56.09  320  SOUTHLAND
 333  Houston Christian       =  54.11    0   8   77.27(  68)    0   0  |    0   0  |   54.01  333 |   54.00  334 |   54.71  332 |   53.75  337  SOUTHLAND
 334  Merrimack               =  54.01    0   8   71.61( 187)    0   0  |    0   0  |   53.77  335 |   53.84  335 |   55.41  327 |   56.50  314  METRO
 335  UMass Lowell            =  53.73    5   4   54.19( 363)    0   0  |    0   0  |   53.42  336 |   54.09  333 |   54.39  335 |   56.23  316  AM. EAST
 336  Cal Poly                =  53.66    1   5   76.88(  78)    0   2  |    0   2  |   53.77  334 |   53.66  336 |   53.16  338 |   55.82  325  BIG WEST
 337  Saint Peter's           =  53.14    1   7   76.60(  81)    0   0  |    0   1  |   53.07  337 |   53.40  337 |   52.93  340 |   52.94  341  METRO
 338  Morgan State            =  52.88    0   9   88.29(   4)    0   3  |    0   4  |   52.88  338 |   52.54  340 |   53.49  336 |   51.27  348  MEAC
 339  North Dakota            =  52.68    2   4   66.05( 305)    0   0  |    0   0  |   52.60  339 |   52.65  339 |   53.04  339 |   57.76  311  SUMMIT
 340  Colgate                 =  52.59    2   4   60.45( 351)    0   0  |    0   0  |   52.33  341 |   52.76  338 |   53.39  337 |   56.09  321  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 341  Long Beach State        =  52.42    0   7   77.23(  71)    0   0  |    0   1  |   52.47  340 |   52.31  341 |   52.44  342 |   54.01  332  BIG WEST
 342  West Florida            =  51.47    1   7   66.90( 285)    0   0  |    0   0  |   51.46  343 |   51.44  342 |   51.57  344 |   52.09  345  ATLANTIC SUN
 343  Le Moyne                =  51.44    2   6   70.08( 222)    0   1  |    0   2  |   51.57  342 |   50.59  344 |   52.45  341 |   52.43  343  NEC
 344  Florida A&M             =  51.23    0   6   73.10( 153)    0   0  |    0   1  |   50.97  344 |   51.33  343 |   52.19  343 |   50.22  353  SWAC
 345  Gardner-Webb            =  50.55    0   8   63.86( 330)    0   1  |    0   1  |   50.49  345 |   50.56  345 |   50.83  347 |   48.33  357  BIG SOUTH
 346  Alcorn State            =  50.55    0   5   83.21(  22)    0   1  |    0   2  |   50.44  346 |   50.46  346 |   51.14  345 |   55.76  326  SWAC
 347  Stonehill               =  50.04    1   8   70.04( 224)    0   1  |    0   1  |   50.21  347 |   49.43  349 |   50.42  348 |   53.62  339  NEC
 348  UNC Asheville           =  49.83    1   7   63.45( 335)    0   0  |    0   1  |   49.90  348 |   49.81  348 |   49.51  349 |   50.91  350  BIG SOUTH
 349  Mount St. Mary's        =  49.27    1   7   72.65( 167)    0   1  |    0   2  |   48.99  350 |   48.94  350 |   51.10  346 |   58.15  309  METRO
 350  Delaware State          =  49.06    1   6   75.10( 110)    0   0  |    0   0  |   48.43  351 |   50.44  347 |   49.19  350 |   53.95  335  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 351  Central Connecticut     =  48.84    3   8   64.70( 322)    0   0  |    0   0  |   49.00  349 |   48.38  351 |   48.96  352 |   51.10  349  NEC
 352  North Carolina Central  =  48.49    0  10   74.74( 114)    0   1  |    0   2  |   48.39  352 |   48.35  352 |   49.19  351 |   50.53  352  MEAC
 353  Presbyterian            =  47.24    0   8   68.98( 244)    0   0  |    0   0  |   47.32  353 |   47.26  353 |   46.84  355 |   40.43  362  BIG SOUTH
 354  Texas Southern          =  46.67    0  10   84.19(  13)    0   2  |    0   2  |   46.29  355 |   47.07  354 |   47.55  353 |   51.52  347  SWAC
 355  South Carolina State    =  46.59    3   6   58.14( 360)    0   0  |    0   0  |   46.81  354 |   45.93  355 |   46.90  354 |   50.06  354  MEAC
 356  Charleston Southern     =  45.23    1  10   67.70( 263)    0   0  |    0   0  |   45.02  356 |   45.82  356 |   45.08  356 |   50.85  351  BIG SOUTH
 357  Chicago State           =  42.34    1   8   68.59( 248)    0   0  |    0   0  |   42.13  357 |   42.72  357 |   42.53  357 |   49.46  355  NEC
 358  LSU New Orleans         =  41.24    0   9   73.69( 137)    0   0  |    0   1  |   40.58  360 |   42.18  358 |   42.31  358 |   45.30  358  SOUTHLAND
 359  Bellarmine              =  41.16    0   6   77.01(  74)    0   1  |    0   1  |   41.18  358 |   41.08  361 |   41.20  362 |   39.97  363  ATLANTIC SUN
 360  Niagara                 =  40.94    1   8   64.16( 327)    0   1  |    0   1  |   40.59  359 |   41.29  359 |   41.76  360 |   45.14  359  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.83]                                               [  3.82]       [  3.82]       [  3.91]       [  3.49]
 361  Prairie View A&M        =  40.48    0   3   83.57(  19)    0   1  |    0   1  |   40.38  361 |   40.25  362 |   41.34  361 |   43.44  361  SWAC
 362  Wagner                  =  40.40    0   6   67.33( 272)    0   0  |    0   1  |   39.64  362 |   41.15  360 |   42.27  359 |   48.66  356  NEC
 363  Mississippi Valley Stat =  37.81    0  10   66.37( 300)    0   0  |    0   0  |   37.15  363 |   39.12  363 |   38.24  363 |   43.47  360  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.20     16   LSU
   2  BIG TEN                     96.00     18   Michigan
   3  ACC                         89.68     18   Duke
   4  BIG 12                      88.02     16   TCU
   5  BIG EAST                    84.91     11   UConn
   6  PAC-12                      75.73      9   Gonzaga
   7  IVY                         74.49      8   Columbia
   8  A10                         74.35     14   Rhode Island
   9  AMERICAN                    74.18     13   Rice
  10  WCC                         72.05     10   Santa Clara
  11  SUN BELT                    71.13     14   James Madison
  12  BIG SKY                     70.33     11   Idaho
  13  MVC                         70.14     11   Murray State
  14  SUMMIT                      70.08      8   South Dakota State
  15  MAC                         69.85     12   Miami (OH)
  16  MOUNTAIN WEST               69.83     10   UNLV
  17  CUSA                        69.20     10   Missouri State
  18  UAC                         68.35      9   Abilene Christian
  19  CAA                         68.10     13   Monmouth
  20  BIG WEST                    67.10     12   California Baptist
  21  AM. EAST                    66.67      9   Binghamton
  22  HORIZON                     66.49     12   Green Bay
  23  SOCON                       65.00      9   Chattanooga
  24  PATRIOT                     64.27     10   Army
  25  OVC                         62.37      9   Southern Indiana
  26  ATLANTIC SUN                60.99      8   Florida Gulf Coast
  27  SOUTHLAND                   60.07     12   Stephen F. Austin
  28  METRO                       59.52     13   Fairfield
  29  BIG SOUTH                   58.61      9   High Point
  30  MEAC                        55.25      8   Howard
  31  SWAC                        53.66     12   Southern
  32  NEC                         52.73      9   Fairleigh Dickinson
```
