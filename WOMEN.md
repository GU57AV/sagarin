# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-04. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 04 Friday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.85 = 8.9 points. The chance of winning is about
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
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
   1  LSU                     = 121.94   10   0   68.05( 261)    1   0  |    3   0  |  122.45    1 |  121.26    1 |  121.04    1 |  115.89    4  SEC
   2  South Carolina          = 120.80   10   0   92.92(   3)    5   0  |    6   0  |  120.97    2 |  120.57    2 |  120.51    2 |  119.77    1  SEC
   3  Michigan                = 115.71    8   0   75.22( 108)    1   0  |    3   0  |  115.82    3 |  115.74    5 |  115.17    5 |  110.32    6  BIG TEN
   4  UConn                   = 115.57    6   3  100.71(   1)    3   3  |    3   3  |  115.51    4 |  115.78    4 |  115.46    3 |  111.75    5  BIG EAST
   5  Texas                   = 115.34    9   0   75.14( 111)    2   0  |    3   0  |  115.12    5 |  115.82    3 |  115.36    4 |  116.21    3  SEC
   6  USC                     = 109.48    7   1   80.44(  44)    1   1  |    2   1  |  109.97    6 |  109.21    6 |  107.87    7 |   99.85   16  BIG TEN
   7  Kentucky                = 108.63    9   0   70.90( 202)    0   0  |    3   0  |  108.59    7 |  108.73    7 |  108.63    6 |  103.35    9  SEC
   8  UCLA                    = 107.40    8   0   78.36(  62)    1   0  |    2   0  |  107.36    8 |  107.30    8 |  107.75    8 |  116.51    2  BIG TEN
   9  Duke                    = 107.03    6   2   80.22(  51)    0   2  |    1   2  |  107.10    9 |  107.07    9 |  106.65    9 |  102.67   10  ACC
  10  Notre Dame              = 106.55    8   0   77.63(  67)    1   0  |    3   0  |  106.79   10 |  106.44   10 |  105.69   10 |  103.73    8  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
  11  Oklahoma                = 105.55    8   1   68.42( 255)    1   0  |    2   1  |  105.60   11 |  105.79   11 |  104.84   11 |  101.20   14  SEC
  12  TCU                     = 104.86   11   0   66.59( 291)    0   0  |    1   0  |  104.96   12 |  104.91   12 |  104.37   12 |  102.37   11  BIG 12
  13  Louisville              = 103.52   10   1   67.26( 273)    1   1  |    1   1  |  103.70   13 |  103.26   14 |  103.26   13 |  104.58    7  ACC
  14  Maryland                = 103.27    7   1   74.01( 137)    0   1  |    1   1  |  103.43   16 |  103.36   13 |  102.42   16 |  100.99   15  BIG TEN
  15  Nebraska                = 103.24    8   0   63.54( 334)    0   0  |    0   0  |  103.51   15 |  103.05   15 |  102.43   15 |   97.53   23  BIG TEN
  16  Illinois                = 103.16    6   0   68.87( 245)    0   0  |    0   0  |  103.63   14 |  102.61   17 |  102.15   17 |   95.72   26  BIG TEN
  17  Iowa                    = 102.87    8   1   76.30(  90)    1   1  |    1   1  |  102.93   17 |  102.81   16 |  102.70   14 |  101.59   12  BIG TEN
  18  Ohio State              = 102.39    7   2   72.79( 162)    0   2  |    1   2  |  102.43   18 |  102.53   18 |  101.97   18 |   99.64   17  BIG TEN
  19  Vanderbilt              = 102.16    8   2   66.70( 288)    0   2  |    0   2  |  102.28   19 |  102.28   19 |  101.43   19 |   97.75   22  SEC
  20  Tennessee               = 100.95    8   2   74.75( 120)    0   1  |    0   2  |  101.10   20 |  101.05   20 |  100.15   21 |   95.45   28  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
  21  Washington              = 100.18    8   0   71.73( 181)    1   0  |    1   0  |  100.42   21 |   99.40   21 |  100.59   20 |   97.98   20  BIG TEN
  22  North Carolina          =  99.07    7   3   86.23(  11)    0   3  |    1   3  |   99.01   22 |   99.19   22 |   99.11   22 |   99.07   19  ACC
  23  Oklahoma State          =  98.38    9   2   69.46( 234)    0   1  |    2   1  |   98.29   24 |   98.53   23 |   98.45   23 |   90.13   42  BIG 12
  24  Baylor                  =  98.29    9   1   66.50( 294)    0   1  |    0   1  |   98.55   23 |   97.98   24 |   97.75   24 |   93.34   30  BIG 12
  25  Michigan State          =  97.82    8   1   66.90( 281)    0   0  |    0   1  |   97.88   25 |   97.80   25 |   97.63   25 |   97.39   24  BIG TEN
  26  Minnesota               =  97.59    9   0   75.52( 100)    0   0  |    0   0  |   97.61   26 |   97.54   26 |   97.62   26 |  101.49   13  BIG TEN
  27  NC State                =  96.36    7   3   81.52(  34)    0   2  |    0   3  |   96.42   27 |   96.20   27 |   96.43   28 |   94.71   29  ACC
  28  West Virginia           =  96.16    9   1   75.98(  95)    0   1  |    0   1  |   96.08   28 |   96.09   28 |   96.64   27 |   99.54   18  BIG 12
  29  Alabama                 =  95.06    9   2   63.66( 331)    0   1  |    0   1  |   94.99   30 |   95.20   29 |   95.08   29 |   90.47   40  SEC
  30  Mississippi State       =  94.96    8   1   72.99( 161)    0   1  |    2   1  |   95.08   29 |   95.12   30 |   94.17   32 |   93.27   31  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
  31  Virginia Tech           =  94.79    9   0   70.43( 213)    2   0  |    2   0  |   94.86   31 |   94.83   31 |   94.45   30 |   96.84   25  ACC
  32  Ole Miss                =  94.03    7   1   70.04( 221)    0   1  |    1   1  |   93.98   32 |   94.03   32 |   94.21   31 |   97.82   21  SEC
  33  Indiana                 =  92.74    9   1   70.66( 206)    0   0  |    0   1  |   92.93   33 |   92.85   33 |   91.71   35 |   88.39   45  BIG TEN
  34  Miami                   =  92.51    9   1   65.55( 311)    0   1  |    0   1  |   92.80   34 |   91.56   36 |   93.07   33 |   91.23   37  ACC
  35  Oregon                  =  92.43    9   2   75.15( 110)    0   0  |    1   1  |   92.39   35 |   92.21   34 |   93.01   34 |   91.96   35  BIG TEN
  36  Virginia                =  91.56    7   3   76.76(  80)    0   1  |    0   2  |   91.66   36 |   91.84   35 |   90.64   37 |   87.73   47  ACC
  37  Butler                  =  91.40   10   0   66.56( 293)    0   0  |    0   0  |   91.60   37 |   91.26   37 |   90.79   36 |   85.47   58  BIG EAST
  38  Arizona State           =  90.82    9   0   65.69( 308)    0   0  |    0   0  |   90.92   38 |   90.84   38 |   90.38   38 |   91.03   38  BIG 12
  39  California              =  90.53   10   0   70.15( 217)    0   0  |    0   0  |   90.74   39 |   90.39   40 |   89.91   40 |   93.07   32  ACC
  40  Clemson                 =  90.45    9   2   67.58( 267)    0   2  |    0   2  |   90.54   40 |   90.46   39 |   90.06   39 |   90.40   41  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
  41  St. John's              =  89.74    6   3   74.19( 130)    0   2  |    0   2  |   89.90   41 |   89.93   41 |   88.67   45 |   80.63   88  BIG EAST
  42  BYU                     =  89.59    9   1   69.82( 226)    0   0  |    0   0  |   89.60   42 |   89.63   42 |   89.45   43 |   87.17   48  BIG 12
  43  Georgia                 =  89.18    8   3   71.61( 184)    0   0  |    0   2  |   89.15   43 |   89.26   43 |   89.21   44 |   88.28   46  SEC
  44  Syracuse                =  88.91    8   1   71.59( 185)    1   0  |    2   0  |   88.84   44 |   88.74   46 |   89.48   42 |   92.80   33  ACC
  45  Columbia                =  88.81    7   3   84.11(  16)    0   3  |    0   3  |   88.83   45 |   88.91   44 |   88.54   47 |   91.75   36  IVY
  46  Iowa State              =  88.77    9   1   66.35( 297)    0   1  |    0   1  |   88.69   47 |   88.55   47 |   89.51   41 |   92.22   34  BIG 12
  47  Colorado                =  88.70    9   0   72.67( 165)    0   0  |    2   0  |   88.69   46 |   88.78   45 |   88.62   46 |   95.49   27  BIG 12
  48  Wisconsin               =  88.51    7   3   68.90( 244)    0   0  |    0   1  |   88.64   48 |   88.52   48 |   87.98   49 |   80.69   86  BIG TEN
  49  South Dakota State      =  88.07    4   4   86.37(  10)    0   3  |    0   3  |   88.01   49 |   88.13   49 |   88.20   48 |   85.54   55  SUMMIT
  50  Villanova               =  87.79    5   5   83.20(  22)    0   2  |    0   2  |   87.83   50 |   87.76   50 |   87.68   50 |   85.97   52  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
  51  Utah                    =  87.63    7   2   70.34( 215)    0   1  |    0   2  |   87.65   51 |   87.60   51 |   87.57   51 |   85.25   59  BIG 12
  52  Rhode Island            =  87.33    4   4   81.18(  35)    0   0  |    0   3  |   87.33   52 |   87.49   52 |   87.02   54 |   82.68   72  A10
  53  Princeton               =  87.31    7   3   82.73(  25)    0   1  |    1   1  |   87.32   53 |   87.31   53 |   87.28   52 |   88.86   44  IVY
  54  Texas Tech              =  87.21    8   2   71.62( 183)    0   1  |    0   1  |   87.27   54 |   87.05   54 |   87.21   53 |   90.79   39  BIG 12
  55  Fairfield               =  86.83    6   3   81.76(  31)    0   0  |    1   2  |   86.82   55 |   86.78   55 |   86.94   55 |   85.54   54  METRO
  56  Harvard                 =  86.13    7   5   81.54(  33)    0   1  |    1   3  |   86.50   56 |   85.51   59 |   85.73   58 |   84.00   63  IVY
  57  Rutgers                 =  86.03   10   1   64.81( 319)    0   0  |    0   1  |   86.06   57 |   86.21   57 |   85.54   59 |   83.14   69  BIG TEN
  58  Kansas                  =  85.91    6   3   77.55(  70)    0   1  |    0   3  |   86.04   58 |   85.69   58 |   85.81   57 |   86.47   50  BIG 12
  59  James Madison           =  85.50    5   5   75.50( 101)    0   0  |    0   2  |   85.47   59 |   85.32   60 |   85.98   56 |   81.59   81  SUN BELT
  60  Florida                 =  85.49    5   4   77.60(  68)    0   0  |    0   2  |   85.22   60 |   86.44   56 |   84.93   61 |   83.57   67  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
  61  Green Bay               =  84.85    5   3   80.38(  47)    0   2  |    1   2  |   84.94   61 |   85.02   61 |   84.20   62 |   81.96   76  HORIZON
  62  Richmond                =  84.53    8   2   71.54( 187)    0   0  |    1   0  |   84.44   62 |   84.46   62 |   85.08   60 |   86.27   51  A10
  63  Auburn                  =  84.27    8   2   74.96( 115)    0   0  |    1   1  |   84.31   63 |   84.37   63 |   83.89   65 |   86.61   49  SEC
  64  Rice                    =  84.16    9   0   65.42( 312)    0   0  |    0   0  |   84.17   65 |   84.24   64 |   84.00   63 |   89.80   43  AMERICAN
  65  Florida State           =  84.02    9   1   67.99( 262)    0   0  |    0   0  |   84.10   66 |   83.99   65 |   83.72   66 |   83.58   66  ACC
  66  Kansas State            =  83.88    8   3   73.82( 141)    0   0  |    0   3  |   83.89   67 |   83.82   67 |   83.96   64 |   85.53   56  BIG 12
  67  Miami (OH)              =  83.69    6   1   71.39( 189)    0   0  |    0   0  |   83.84   68 |   83.58   69 |   83.26   67 |   83.99   64  MAC
  68  Montana State           =  83.58    1   3   91.78(   4)    0   2  |    0   2  |   83.65   69 |   83.66   68 |   83.12   70 |   79.87   92  BIG SKY
  69  Idaho                   =  83.33    5   1   74.38( 128)    0   0  |    0   0  |   83.10   70 |   83.97   66 |   83.14   68 |   81.94   77  BIG SKY
  70  Illinois State          =  82.98    8   1   70.01( 222)    0   0  |    0   0  |   83.04   71 |   83.00   71 |   82.69   73 |   82.20   74  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
  71  Pennsylvania            =  82.93    7   2   74.42( 126)    0   2  |    0   2  |   82.96   72 |   83.01   70 |   82.65   74 |   84.93   60  IVY
  72  Pittsburgh              =  82.91    6   2   58.79( 359)    0   0  |    0   0  |   84.26   64 |   80.75   90 |   81.08   86 |   68.33  207  ACC
  73  Louisiana Tech          =  82.86    5   3   72.76( 164)    0   0  |    0   2  |   82.89   73 |   82.95   72 |   82.55   75 |   81.26   84  SUN BELT
  74  Georgia Tech            =  82.84    5   5   81.92(  30)    0   1  |    1   4  |   82.79   74 |   82.82   73 |   83.13   69 |   82.06   75  ACC
  75  Seton Hall              =  82.65    5   6   84.10(  17)    0   2  |    0   4  |   82.63   76 |   82.59   76 |   82.84   71 |   81.65   79  BIG EAST
  76  Portland                =  82.61    5   2   68.79( 247)    0   0  |    0   1  |   82.69   75 |   82.61   75 |   82.27   77 |   78.15  106  WCC
  77  Santa Clara             =  82.38    7   2   75.21( 109)    0   0  |    0   1  |   82.39   77 |   82.37   77 |   82.35   76 |   85.79   53  WCC
  78  Saint Joseph's          =  82.25    4   3   83.55(  20)    0   2  |    0   2  |   82.34   78 |   82.19   79 |   82.00   78 |   82.62   73  A10
  79  Gonzaga                 =  82.01    6   4   74.55( 125)    0   0  |    0   1  |   81.84   85 |   81.97   81 |   82.83   72 |   80.58   90  PAC-12
  80  Tulane                  =  81.97    7   1   64.39( 322)    0   0  |    0   1  |   82.01   79 |   82.24   78 |   81.31   83 |   79.83   93  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
  81  Creighton               =  81.96    5   3   80.87(  40)    0   1  |    1   1  |   81.88   83 |   82.65   74 |   80.98   87 |   81.84   78  BIG EAST
  82  Murray State            =  81.92    5   4   74.98( 114)    0   0  |    0   1  |   81.98   80 |   81.75   84 |   81.95   79 |   78.95  101  MVC
  83  South Florida           =  81.85    8   3   72.62( 167)    0   0  |    0   0  |   81.85   84 |   82.08   80 |   81.41   81 |   82.97   70  AMERICAN
  84  UNLV                    =  81.84    3   5   84.65(  12)    0   2  |    0   4  |   81.92   82 |   81.85   82 |   81.43   80 |   79.62   96  MOUNTAIN WEST
  85  Missouri                =  81.79    7   3   68.49( 253)    0   0  |    0   0  |   81.95   81 |   81.68   85 |   81.35   82 |   79.52   98  SEC
  86  Abilene Christian       =  81.66    6   1   69.57( 231)    0   1  |    0   1  |   81.77   86 |   81.78   83 |   80.97   89 |   80.91   85  UAC
  87  Loyola Marymount        =  81.29    7   1   69.44( 235)    0   0  |    0   0  |   81.37   87 |   81.45   86 |   80.69   91 |   81.61   80  WCC
  88  Temple                  =  81.28    6   1   76.59(  81)    0   0  |    1   0  |   81.36   88 |   81.26   87 |   80.98   88 |   83.18   68  AMERICAN
  89  George Mason            =  81.13    7   4   76.40(  88)    0   1  |    0   1  |   81.14   89 |   81.11   89 |   81.11   85 |   82.75   71  A10
  90  Davidson                =  81.09    4   5   73.75( 143)    0   1  |    0   3  |   81.07   90 |   81.24   88 |   80.91   90 |   75.63  124  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
  91  Houston                 =  80.77    9   1   60.91( 348)    0   1  |    0   1  |   80.92   91 |   80.53   92 |   80.57   92 |   79.65   94  BIG 12
  92  North Dakota State      =  80.77    2   5   79.38(  56)    0   0  |    0   1  |   80.68   93 |   80.72   91 |   81.23   84 |   76.55  113  SUMMIT
  93  Army                    =  80.54    6   2   76.43(  86)    0   1  |    0   1  |   80.72   92 |   80.53   93 |   79.81   94 |   80.62   89  PATRIOT
  94  Arkansas                =  80.11    8   1   66.22( 301)    0   0  |    0   0  |   80.62   94 |   79.07   99 |   79.87   93 |   81.53   82  SEC
  95  Georgetown              =  79.55    5   5   70.62( 207)    0   0  |    0   2  |   79.73   95 |   79.09   98 |   79.61   96 |   74.47  137  BIG EAST
  96  Marshall                =  79.53    6   2   73.41( 153)    0   2  |    0   2  |   79.55   96 |   79.58   95 |   79.37   98 |   84.10   62  SUN BELT
  97  Stanford                =  79.51    6   5   80.90(  38)    0   1  |    0   2  |   79.23   98 |   80.04   94 |   79.75   95 |   84.84   61  ACC
  98  Missouri State          =  79.20    6   3   72.50( 169)    0   0  |    0   1  |   79.45   97 |   79.12   97 |   78.29  100 |   78.57  102  CUSA
  99  Colorado State          =  79.04    5   3   65.39( 314)    0   0  |    0   0  |   78.78  100 |   79.43   96 |   79.40   97 |   75.99  121  PAC-12
 100  Monmouth                =  78.64    6   2   69.80( 227)    0   1  |    0   1  |   78.91   99 |   78.67  100 |   77.41  110 |   76.40  117  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 101  Oregon State            =  78.58    4   4   74.80( 118)    0   1  |    0   1  |   78.57  101 |   78.63  101 |   78.52   99 |   77.45  109  PAC-12
 102  Liberty                 =  78.14    3   3   78.37(  61)    0   0  |    0   1  |   78.56  102 |   77.47  112 |   77.54  106 |   74.29  138  CUSA
 103  Arizona                 =  78.13    6   2   76.40(  87)    0   2  |    0   2  |   78.23  103 |   78.22  102 |   77.53  107 |   83.89   65  BIG 12
 104  DePaul                  =  78.02    9   2   65.37( 316)    0   1  |    0   2  |   78.08  105 |   78.09  104 |   77.65  105 |   78.55  103  BIG EAST
 105  Texas State             =  78.01    9   0   60.19( 355)    0   0  |    0   0  |   78.14  104 |   77.99  105 |   77.44  109 |   75.81  123  PAC-12
 106  Marquette               =  77.85    5   5   76.53(  82)    0   1  |    0   3  |   77.91  108 |   77.95  107 |   77.46  108 |   78.21  105  BIG EAST
 107  California Baptist      =  77.82    5   3   73.44( 151)    0   0  |    0   0  |   77.96  106 |   78.11  103 |   76.72  119 |   76.45  116  BIG WEST
 108  Xavier                  =  77.81    6   3   73.09( 159)    0   0  |    0   0  |   77.94  107 |   77.95  106 |   76.99  115 |   76.12  119  BIG EAST
 109  UC Irvine               =  77.67    5   2   67.33( 270)    0   1  |    0   1  |   77.75  110 |   77.23  114 |   78.14  102 |   78.23  104  BIG WEST
 110  Fresno State            =  77.66    6   1   71.59( 186)    0   0  |    0   1  |   77.75  109 |   77.61  110 |   77.35  111 |   79.28   99  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 111  Wake Forest             =  77.62    7   3   64.11( 324)    0   0  |    0   1  |   77.70  112 |   77.11  116 |   78.27  101 |   75.27  132  ACC
 112  Massachusetts           =  77.60    3   5   80.76(  41)    0   2  |    0   2  |   77.72  111 |   77.50  111 |   77.27  112 |   75.33  130  MAC
 113  Memphis                 =  77.57    6   2   76.93(  79)    0   1  |    1   2  |   77.59  114 |   77.77  109 |   77.12  114 |   80.33   91  AMERICAN
 114  Grand Canyon            =  77.39    6   3   74.55( 124)    0   0  |    1   0  |   77.61  113 |   77.30  113 |   76.64  120 |   79.58   97  MOUNTAIN WEST
 115  UC Santa Barbara        =  77.35    5   2   68.47( 254)    0   0  |    0   1  |   77.58  115 |   77.14  115 |   76.79  117 |   75.47  127  BIG WEST
 116  UC San Diego            =  77.31    4   2   71.48( 188)    0   1  |    0   1  |   77.04  118 |   77.95  108 |   77.24  113 |   76.94  111  BIG WEST
 117  Purdue                  =  77.20    6   2   66.70( 287)    0   0  |    0   0  |   77.12  117 |   76.96  117 |   77.96  103 |   81.52   83  BIG TEN
 118  San Francisco           =  77.10    7   1   69.93( 223)    0   0  |    0   1  |   77.41  116 |   76.46  122 |   76.94  116 |   80.68   87  WCC
 119  Coastal Carolina        =  76.92    4   3   74.86( 117)    0   0  |    0   2  |   76.98  119 |   76.88  118 |   76.78  118 |   76.30  118  SUN BELT
 120  Texas A&M               =  76.91    8   1   61.72( 346)    0   0  |    0   1  |   76.71  121 |   76.81  119 |   77.92  104 |   85.49   57  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 121  Florida Gulf Coast      =  76.71    3   5   80.56(  43)    0   2  |    0   3  |   76.90  120 |   76.71  120 |   75.90  129 |   71.96  167  ATLANTIC SUN
 122  SMU                     =  76.44    8   3   68.70( 249)    0   0  |    1   1  |   76.48  122 |   76.50  121 |   76.12  125 |   76.04  120  ACC
 123  San Diego State         =  76.18    4   6   74.10( 134)    0   0  |    0   2  |   76.16  125 |   76.24  123 |   76.13  124 |   75.59  125  PAC-12
 124  Southern Indiana        =  76.15    1   7   86.73(   8)    0   2  |    0   3  |   76.33  123 |   75.60  129 |   76.43  121 |   70.72  181  OVC
 125  UIC                     =  76.01    7   2   70.06( 220)    0   1  |    0   2  |   75.98  127 |   76.10  124 |   76.00  126 |   77.58  108  MVC
 126  St. Thomas              =  75.98    4   3   75.14( 112)    0   0  |    0   1  |   76.00  126 |   75.95  125 |   75.97  128 |   73.77  145  SUMMIT
 127  Middle Tennessee        =  75.95    6   3   76.10(  93)    0   1  |    0   1  |   75.86  129 |   75.92  126 |   76.36  122 |   78.97  100  CUSA
 128  Northwestern            =  75.90    5   5   73.91( 138)    0   0  |    0   1  |   75.89  128 |   75.90  127 |   75.97  127 |   75.07  133  BIG TEN
 129  Toledo                  =  75.68    5   3   73.77( 142)    0   2  |    0   2  |   75.74  130 |   75.74  128 |   75.31  131 |   76.54  114  MAC
 130  High Point              =  75.55    4   5   71.98( 178)    0   0  |    0   0  |   76.27  124 |   74.19  142 |   75.00  134 |   71.09  177  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 131  North Texas             =  75.46    4   2   66.83( 284)    0   1  |    0   1  |   75.34  131 |   75.26  130 |   76.36  123 |   77.64  107  AMERICAN
 132  Northern Colorado       =  75.11    3   3   80.30(  49)    0   1  |    0   2  |   75.19  132 |   74.85  132 |   75.24  132 |   75.44  129  BIG SKY
 133  Ball State              =  74.96    2   7   82.64(  26)    0   3  |    0   3  |   74.97  134 |   74.64  136 |   75.51  130 |   73.60  148  MAC
 134  Lehigh                  =  74.85    4   5   77.35(  73)    0   1  |    0   1  |   75.02  133 |   74.81  134 |   74.14  142 |   72.54  159  PATRIOT
 135  Belmont                 =  74.81    3   7   82.18(  27)    0   2  |    0   4  |   74.82  136 |   74.87  131 |   74.64  135 |   74.94  135  MVC
 136  Jacksonville            =  74.77    1   3   80.43(  45)    0   0  |    0   1  |   74.86  135 |   74.69  135 |   74.51  136 |   71.94  168  ATLANTIC SUN
 137  Tulsa                   =  74.67    5   2   60.13( 356)    1   0  |    1   0  |   74.49  139 |   74.84  133 |   75.11  133 |   73.44  152  AMERICAN
 138  Eastern Washington      =  74.41    3   3   76.24(  91)    0   0  |    0   0  |   74.58  138 |   74.14  143 |   74.20  139 |   71.11  175  BIG SKY
 139  Washington State        =  74.37    2   6   83.61(  18)    0   1  |    0   3  |   74.80  137 |   73.89  145 |   73.42  149 |   69.30  194  PAC-12
 140  George Washington       =  74.34    4   4   73.62( 147)    0   0  |    0   1  |   74.42  140 |   74.44  137 |   73.78  146 |   73.45  151  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 141  UC Davis                =  74.28    4   5   74.20( 129)    0   0  |    0   0  |   74.26  142 |   74.43  138 |   74.08  144 |   72.06  163  MOUNTAIN WEST
 142  Pepperdine              =  74.26    3   4   73.44( 150)    0   0  |    0   0  |   74.29  141 |   74.23  141 |   74.18  140 |   71.99  166  WCC
 143  South Dakota            =  74.22    5   3   67.79( 264)    0   0  |    0   0  |   74.16  143 |   74.37  139 |   74.16  141 |   73.83  143  SUMMIT
 144  Southern Miss           =  74.18    6   2   66.83( 283)    0   0  |    0   1  |   74.12  144 |   74.24  140 |   74.33  137 |   75.48  126  SUN BELT
 145  Cincinnati              =  74.10    6   4   70.08( 219)    0   0  |    0   1  |   74.10  145 |   74.03  144 |   74.21  138 |   76.46  115  BIG 12
 146  UTSA                    =  73.78    4   3   72.28( 174)    0   0  |    0   0  |   73.72  146 |   73.73  146 |   74.12  143 |   75.31  131  AMERICAN
 147  UCF                     =  73.65    9   3   65.75( 306)    0   0  |    0   0  |   73.59  148 |   73.71  147 |   73.83  145 |   77.22  110  BIG 12
 148  Dayton                  =  73.65    4   4   76.32(  89)    0   0  |    0   1  |   73.71  147 |   73.61  148 |   73.44  148 |   73.64  147  A10
 149  Youngstown State        =  73.33    3   3   68.83( 246)    0   0  |    0   1  |   73.39  149 |   73.48  149 |   72.81  154 |   70.25  184  HORIZON
 150  Binghamton              =  73.32    6   4   75.01( 113)    0   0  |    0   0  |   73.29  150 |   73.30  151 |   73.49  147 |   75.92  122  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 151  Idaho State             =  73.28    5   4   72.47( 170)    0   0  |    0   1  |   73.27  151 |   73.32  150 |   73.22  151 |   73.83  142  BIG SKY
 152  Ohio                    =  73.11    3   2   75.99(  94)    0   0  |    0   1  |   73.11  153 |   73.14  152 |   73.06  152 |   75.45  128  MAC
 153  Elon                    =  73.07    4   3   73.31( 156)    0   0  |    0   1  |   73.17  152 |   73.03  153 |   72.73  155 |   71.67  169  CAA
 154  VCU                     =  72.89    5   4   67.32( 272)    0   1  |    0   2  |   73.07  154 |   72.69  156 |   72.50  156 |   69.34  192  A10
 155  New Mexico              =  72.84    2   5   75.63(  97)    0   0  |    0   2  |   72.74  156 |   72.82  155 |   73.27  150 |   70.79  180  MOUNTAIN WEST
 156  Towson                  =  72.80    4   4   77.50(  71)    0   2  |    0   3  |   72.93  155 |   72.87  154 |   72.11  160 |   71.10  176  CAA
 157  La Salle                =  72.70    3   4   80.00(  53)    0   0  |    1   1  |   72.71  157 |   72.62  158 |   72.83  153 |   75.06  134  A10
 158  App State               =  72.53    5   3   71.28( 195)    0   0  |    0   0  |   72.65  158 |   72.62  157 |   71.87  162 |   73.82  144  SUN BELT
 159  UMBC                    =  72.19    4   5   69.01( 240)    0   0  |    0   0  |   72.34  160 |   72.09  160 |   71.68  165 |   67.62  213  AM. EAST
 160  Stony Brook             =  72.11    5   1   66.30( 299)    0   0  |    0   0  |   72.15  161 |   72.22  159 |   71.71  164 |   73.16  155  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 161  Boise State             =  72.06    4   4   68.10( 260)    0   0  |    0   0  |   72.02  162 |   71.92  163 |   72.49  157 |   71.43  171  PAC-12
 162  Sacramento State        =  72.05    4   3   65.64( 310)    0   0  |    0   0  |   72.47  159 |   71.35  168 |   71.54  169 |   68.91  198  BIG WEST
 163  Troy                    =  71.84    2   5   77.22(  75)    0   1  |    0   2  |   71.73  163 |   71.94  162 |   72.14  159 |   74.12  140  SUN BELT
 164  Southern Utah           =  71.72    2   4   73.04( 160)    0   0  |    0   0  |   71.70  165 |   72.07  161 |   71.10  175 |   66.70  216  BIG SKY
 165  Austin Peay             =  71.70    3   2   63.68( 330)    0   0  |    0   0  |   71.69  166 |   71.78  164 |   71.62  167 |   69.82  190  UAC
 166  East Tennessee State    =  71.61    6   3   68.41( 256)    0   1  |    0   2  |   71.71  164 |   71.72  165 |   70.97  176 |   72.47  160  SOCON
 167  Providence              =  71.60    3   7   71.92( 180)    0   1  |    0   2  |   71.53  167 |   71.52  166 |   72.06  161 |   66.99  215  BIG EAST
 168  Charleston              =  71.52    4   2   70.55( 209)    0   1  |    0   2  |   71.40  168 |   71.33  170 |   72.38  158 |   79.63   95  CAA
 169  Hawai'i                 =  71.40    2   7   80.23(  50)    0   0  |    0   3  |   71.33  169 |   71.32  171 |   71.86  163 |   72.00  164  MOUNTAIN WEST
 170  Northern Iowa           =  71.31    1   7   82.94(  23)    0   1  |    0   3  |   71.24  171 |   71.34  169 |   71.53  170 |   69.76  191  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 171  Drexel                  =  71.27    4   4   72.17( 177)    0   0  |    0   1  |   71.25  170 |   71.40  167 |   71.12  174 |   71.07  178  CAA
 172  Central Arkansas        =  71.15    2   4   73.74( 144)    0   1  |    0   1  |   71.07  172 |   71.13  172 |   71.52  171 |   69.22  196  UAC
 173  Radford                 =  71.02    4   3   74.40( 127)    0   1  |    0   2  |   71.07  173 |   71.06  173 |   70.71  181 |   73.57  149  BIG SOUTH
 174  Sam Houston             =  71.00    3   2   72.28( 173)    0   0  |    0   0  |   70.94  175 |   70.84  177 |   71.55  168 |   72.81  156  CUSA
 175  Boston College          =  71.00    5   5   70.49( 211)    0   0  |    0   2  |   70.95  174 |   70.92  175 |   71.34  172 |   69.90  187  ACC
 176  Eastern Kentucky        =  70.98    5   2   62.62( 342)    0   0  |    0   0  |   70.93  176 |   71.00  174 |   71.18  173 |   73.91  141  UAC
 177  Utah Valley             =  70.89    3   3   75.24( 107)    0   0  |    0   1  |   70.90  177 |   70.88  176 |   70.87  177 |   71.99  165  BIG WEST
 178  Howard                  =  70.61    3   7   74.09( 135)    0   0  |    0   1  |   70.63  178 |   70.79  178 |   70.22  184 |   67.66  212  MEAC
 179  Arkansas State          =  70.59    2   6   70.32( 216)    0   0  |    0   0  |   70.42  180 |   70.39  180 |   71.67  166 |   68.57  204  SUN BELT
 180  Maine                   =  70.50    4   5   77.38(  72)    0   2  |    0   3  |   70.52  179 |   70.51  179 |   70.43  182 |   73.38  153  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 181  Vermont                 =  70.37    5   4   69.91( 225)    0   0  |    0   1  |   70.35  182 |   70.21  182 |   70.73  179 |   74.93  136  AM. EAST
 182  Furman                  =  70.34    4   4   67.09( 276)    0   0  |    0   0  |   70.41  181 |   69.93  187 |   70.78  178 |   65.78  230  SOCON
 183  San Diego               =  70.18    5   4   71.35( 193)    0   0  |    0   1  |   70.34  183 |   70.38  181 |   69.15  199 |   69.84  189  WCC
 184  Holy Cross              =  70.10    4   4   73.37( 155)    0   0  |    0   0  |   70.08  185 |   70.11  183 |   70.19  186 |   72.16  162  PATRIOT
 185  Southern Illinois       =  70.07    6   2   65.18( 317)    0   0  |    0   1  |   70.08  184 |   69.96  186 |   70.25  183 |   71.37  172  MVC
 186  New Mexico State        =  69.96    5   4   68.97( 242)    0   0  |    0   0  |   70.06  186 |   70.09  184 |   69.26  196 |   66.43  220  CUSA
 187  Chattanooga             =  69.85    4   3   67.11( 275)    0   0  |    0   0  |   69.78  188 |   69.98  185 |   69.95  187 |   68.86  200  SOCON
 188  Bradley                 =  69.69    4   5   71.97( 179)    0   0  |    0   2  |   69.72  189 |   69.73  188 |   69.49  190 |   70.12  186  MVC
 189  Fairleigh Dickinson     =  69.64    4   5   82.09(  29)    0   4  |    0   4  |   70.00  187 |   69.02  198 |   69.23  197 |   72.66  158  NEC
 190  Pacific                 =  69.43    3   5   75.58(  98)    0   1  |    0   1  |   69.52  190 |   69.34  194 |   69.21  198 |   69.85  188  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 191  Georgia Southern        =  69.41    1   6   68.34( 258)    0   0  |    0   0  |   69.18  194 |   69.25  196 |   70.73  180 |   66.08  225  SUN BELT
 192  William & Mary          =  69.41    5   2   67.49( 268)    0   0  |    0   1  |   69.43  191 |   69.37  193 |   69.38  194 |   73.65  146  CAA
 193  Duquesne                =  69.41    7   1   65.72( 307)    0   1  |    0   1  |   69.33  192 |   69.46  191 |   69.65  189 |   76.76  112  A10
 194  Western Illinois        =  69.40    4   2   63.54( 335)    0   1  |    0   1  |   69.07  195 |   69.72  189 |   70.21  185 |   73.50  150  OVC
 195  Longwood                =  69.27    3   3   74.87( 116)    0   0  |    0   0  |   69.25  193 |   69.27  195 |   69.39  192 |   72.73  157  BIG SOUTH
 196  Robert Morris           =  69.13    4   5   71.35( 192)    0   0  |    0   1  |   69.06  196 |   69.21  197 |   69.29  195 |   68.56  205  HORIZON
 197  Saint Louis             =  69.07    6   4   68.16( 259)    0   0  |    0   0  |   68.96  197 |   69.43  192 |   68.88  200 |   70.30  183  A10
 198  Purdue Fort Wayne       =  69.03    4   4   69.73( 228)    0   0  |    0   0  |   68.90  198 |   68.90  200 |   69.84  188 |   71.34  173  HORIZON
 199  Charlotte               =  68.95    3   5   73.43( 152)    0   0  |    0   0  |   68.85  199 |   68.95  199 |   69.39  193 |   71.54  170  AMERICAN
 200  Old Dominion            =  68.86    3   6   73.55( 149)    0   0  |    0   2  |   68.76  201 |   68.74  202 |   69.48  191 |   70.81  179  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 201  Navy                    =  68.77    5   4   72.27( 175)    0   1  |    0   1  |   68.76  200 |   68.86  201 |   68.67  203 |   74.15  139  PATRIOT
 202  Bryant                  =  68.65    6   1   61.72( 347)    0   0  |    0   0  |   68.37  202 |   69.60  190 |   68.08  207 |   72.32  161  AM. EAST
 203  Eastern Michigan        =  68.31    0   7   84.32(  15)    0   2  |    0   3  |   68.24  204 |   68.20  205 |   68.84  201 |   63.78  260  MAC
 204  Air Force               =  68.23    2   6   69.51( 232)    0   0  |    0   0  |   68.32  203 |   68.26  204 |   67.81  208 |   63.28  262  MOUNTAIN WEST
 205  UAB                     =  68.12    2   4   70.35( 214)    0   0  |    0   1  |   68.02  206 |   68.34  203 |   68.10  206 |   66.62  217  AMERICAN
 206  Montana                 =  68.11    2   4   79.04(  58)    0   0  |    0   1  |   68.09  205 |   68.11  206 |   68.18  205 |   65.86  228  BIG SKY
 207  North Florida           =  67.83    5   3   69.17( 238)    0   0  |    0   0  |   67.90  207 |   68.08  207 |   67.03  213 |   68.88  199  ATLANTIC SUN
 208  Penn State              =  67.80    1   8   79.45(  55)    0   1  |    0   2  |   67.68  210 |   67.61  208 |   68.64  204 |   69.34  193  BIG TEN
 209  Stephen F. Austin       =  67.67    2   3   70.10( 218)    0   0  |    0   0  |   67.66  211 |   67.09  212 |   68.81  202 |   68.77  202  SOUTHLAND
 210  Florida Atlantic        =  67.61    3   5   73.61( 148)    0   1  |    0   2  |   67.82  209 |   67.58  209 |   66.76  216 |   66.14  224  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 211  UT Arlington            =  67.51    3   4   66.90( 280)    0   1  |    0   1  |   67.87  208 |   66.52  215 |   67.80  209 |   65.17  242  UAC
 212  East Texas A&M          =  67.40    3   5   73.89( 140)    0   1  |    0   1  |   67.47  212 |   67.44  210 |   67.07  212 |   64.78  246  SOUTHLAND
 213  Western Kentucky        =  67.04    3   3   68.65( 250)    0   1  |    0   1  |   67.13  213 |   67.11  211 |   66.53  217 |   65.41  235  CUSA
 214  Cleveland State         =  66.93    4   4   66.66( 289)    0   0  |    0   0  |   66.77  215 |   66.97  213 |   67.53  210 |   68.86  201  HORIZON
 215  Western Michigan        =  66.87    3   4   71.08( 199)    0   0  |    0   1  |   67.05  214 |   66.33  217 |   67.08  211 |   66.05  226  MAC
 216  Delaware                =  66.79    3   6   73.70( 145)    0   0  |    0   3  |   66.71  216 |   66.88  214 |   66.98  214 |   62.84  269  CUSA
 217  North Alabama           =  66.36    3   3   80.41(  46)    0   1  |    0   3  |   66.33  217 |   66.49  216 |   66.25  220 |   70.20  185  UAC
 218  Siena                   =  66.21    6   4   66.13( 302)    0   0  |    0   1  |   66.25  218 |   66.29  218 |   65.89  225 |   67.93  210  METRO
 219  Brown                   =  66.06    4   6   66.79( 285)    0   1  |    0   1  |   65.92  219 |   65.94  219 |   66.88  215 |   66.41  221  IVY
 220  Bowling Green           =  65.80    3   5   67.69( 265)    0   0  |    0   0  |   65.92  220 |   65.71  222 |   65.44  230 |   65.25  241  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 221  Drake                   =  65.70    3   6   71.23( 197)    0   1  |    0   2  |   65.69  222 |   65.75  220 |   65.63  229 |   65.01  244  MVC
 222  Oakland                 =  65.67    3   4   78.28(  63)    0   1  |    0   2  |   65.67  223 |   65.63  224 |   65.70  227 |   68.03  209  HORIZON
 223  UNC Wilmington          =  65.66    3   2   59.45( 358)    0   0  |    0   0  |   65.80  221 |   65.73  221 |   64.94  236 |   59.91  296  CAA
 224  Lamar                   =  65.60    1   6   77.80(  66)    0   0  |    0   0  |   65.37  228 |   65.69  223 |   66.42  219 |   65.31  240  SOUTHLAND
 225  East Carolina           =  65.57    3   5   73.30( 157)    0   0  |    0   1  |   65.36  229 |   65.52  228 |   66.53  218 |   69.26  195  AMERICAN
 226  Florida International   =  65.53    2   4   66.57( 292)    0   0  |    0   1  |   65.42  226 |   65.40  229 |   66.24  221 |   65.15  243  CUSA
 227  Milwaukee               =  65.51    3   7   72.64( 166)    0   0  |    0   1  |   65.60  224 |   65.59  225 |   64.99  233 |   62.98  266  HORIZON
 228  Akron                   =  65.42    2   7   81.74(  32)    0   2  |    0   3  |   65.48  225 |   65.55  226 |   64.95  235 |   62.67  271  MAC
 229  Iona                    =  65.35    4   5   66.25( 300)    0   1  |    0   1  |   65.39  227 |   65.53  227 |   64.84  239 |   63.02  263  METRO
 230  McNeese                 =  65.32    1   7   76.52(  84)    0   1  |    0   1  |   65.22  231 |   65.13  235 |   66.11  222 |   67.89  211  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 231  Tarleton State          =  65.23    2   4   72.23( 176)    0   2  |    0   2  |   65.26  230 |   65.31  230 |   64.96  234 |   64.49  250  UAC
 232  St. Bonaventure         =  65.16    4   3   64.30( 323)    0   0  |    0   0  |   65.13  232 |   65.17  232 |   65.25  232 |   67.15  214  A10
 233  Loyola Chicago          =  65.14    3   6   71.14( 198)    0   0  |    0   0  |   64.99  235 |   65.06  236 |   65.93  224 |   65.43  234  A10
 234  Nicholls                =  65.10    2   5   70.54( 210)    0   0  |    0   2  |   65.13  233 |   65.14  234 |   64.88  238 |   61.12  284  SOUTHLAND
 235  Kent State              =  64.89    1   6   70.74( 205)    0   0  |    0   1  |   64.54  238 |   65.27  231 |   65.70  228 |   65.36  236  MAC
 236  UTEP                    =  64.85    5   3   62.84( 341)    0   0  |    0   0  |   64.84  236 |   64.85  237 |   64.93  237 |   65.83  229  MOUNTAIN WEST
 237  Kansas City             =  64.84    2   6   74.08( 136)    0   1  |    0   1  |   65.00  234 |   64.71  238 |   64.43  243 |   62.60  272  SUMMIT
 238  Lindenwood              =  64.78    1   9   72.42( 171)    0   1  |    0   1  |   64.46  241 |   65.15  233 |   65.42  231 |   62.87  268  OVC
 239  UL Monroe               =  64.73    1   7   68.98( 241)    0   0  |    0   1  |   64.55  237 |   64.53  239 |   65.87  226 |   61.05  286  SUN BELT
 240  Cal State Fullerton     =  64.67    3   3   70.61( 208)    0   0  |    0   0  |   64.49  240 |   64.40  241 |   65.97  223 |   69.10  197  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 241  Loyola Maryland         =  64.44    3   4   64.45( 321)    0   0  |    0   0  |   64.39  242 |   64.40  240 |   64.71  240 |   62.26  273  PATRIOT
 242  North Carolina A&T      =  64.41    1   6   77.27(  74)    0   1  |    0   1  |   64.53  239 |   64.39  242 |   63.95  250 |   63.00  265  CAA
 243  Oral Roberts            =  64.08    1   7   90.14(   5)    0   3  |    0   4  |   63.87  246 |   64.27  243 |   64.64  241 |   63.99  256  SUMMIT
 244  Indiana State           =  64.07    6   3   59.93( 357)    0   0  |    0   0  |   64.11  243 |   64.06  245 |   63.94  251 |   65.35  237  MVC
 245  IU Indianapolis         =  63.96    3   4   66.90( 279)    0   0  |    0   0  |   63.93  245 |   63.98  248 |   64.11  246 |   64.62  249  HORIZON
 246  Wichita State           =  63.94    3   5   69.71( 229)    0   1  |    0   1  |   63.86  247 |   64.01  246 |   64.10  247 |   64.44  251  AMERICAN
 247  Hofstra                 =  63.92    3   3   67.09( 277)    0   0  |    0   0  |   63.95  244 |   63.97  249 |   63.71  253 |   65.35  238  CAA
 248  NJIT                    =  63.79    6   3   60.87( 349)    0   0  |    0   0  |   63.73  248 |   63.80  252 |   63.99  249 |   68.56  206  AM. EAST
 249  Tennessee Tech          =  63.71    3   5   71.00( 200)    0   0  |    0   1  |   63.46  250 |   63.96  250 |   64.35  244 |   66.53  219  SOCON
 250  Weber State             =  63.65    3   3   62.30( 343)    0   0  |    0   0  |   63.54  249 |   63.64  253 |   64.17  245 |   64.22  255  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 251  UAlbany                 =  63.63    6   2   60.85( 350)    0   0  |    0   1  |   63.45  251 |   63.56  254 |   64.53  242 |   73.31  154  AM. EAST
 252  Southern                =  63.61    0   8   96.81(   2)    0   3  |    0   6  |   63.29  254 |   64.12  244 |   64.08  248 |   65.71  231  SWAC
 253  Seattle U               =  63.37    4   4   65.40( 313)    0   1  |    0   1  |   63.33  253 |   63.91  251 |   62.56  263 |   61.17  283  WCC
 254  Detroit Mercy           =  63.20    4   5   66.73( 286)    0   2  |    0   2  |   63.36  252 |   63.26  256 |   62.41  268 |   61.08  285  HORIZON
 255  Quinnipiac              =  63.05    2   6   66.44( 296)    0   0  |    0   1  |   62.79  258 |   63.29  255 |   63.75  252 |   64.97  245  METRO
 256  New Hampshire           =  62.95    4   4   58.70( 360)    0   0  |    0   0  |   63.06  255 |   62.73  261 |   62.91  256 |   60.55  291  AM. EAST
 257  Nevada                  =  62.93    1   7   72.59( 168)    0   0  |    0   0  |   62.91  256 |   62.84  258 |   63.18  254 |   61.37  280  MOUNTAIN WEST
 258  Louisiana               =  62.81    4   5   65.96( 304)    0   0  |    0   0  |   62.89  257 |   62.96  257 |   62.22  272 |   61.26  282  SUN BELT
 259  Samford                 =  62.77    2   5   80.90(  39)    0   0  |    0   2  |   62.73  259 |   62.75  260 |   62.97  255 |   65.50  233  SOCON
 260  Yale                    =  62.70    4   3   63.45( 337)    0   0  |    0   0  |   62.72  260 |   62.76  259 |   62.51  266 |   64.28  254  IVY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 261  Incarnate Word          =  62.38    2   5   75.52(  99)    0   0  |    0   0  |   62.41  261 |   62.18  266 |   62.56  265 |   65.99  227  SOUTHLAND
 262  Utah State              =  62.30    2   7   82.86(  24)    0   2  |    0   3  |   62.10  264 |   62.61  262 |   62.57  262 |   64.40  252  PAC-12
 263  Hampton                 =  62.27    1   6   73.41( 154)    0   0  |    0   0  |   61.66  277 |   63.98  247 |   61.67  277 |   58.40  309  CAA
 264  UT Rio Grande Valley    =  62.22    0   8   78.44(  60)    0   0  |    0   0  |   62.18  262 |   62.20  264 |   62.42  267 |   60.81  288  SOUTHLAND
 265  Cal State Northridge    =  62.20    2   4   73.65( 146)    0   0  |    0   0  |   62.11  263 |   62.20  265 |   62.56  264 |   64.76  247  BIG WEST
 266  Bucknell                =  62.06    3   6   63.24( 339)    0   0  |    0   0  |   61.96  269 |   62.17  267 |   62.26  270 |   59.36  302  PATRIOT
 267  Sacred Heart            =  62.02    1   7   68.41( 257)    0   1  |    0   2  |   62.01  266 |   61.96  271 |   62.14  273 |   54.04  335  METRO
 268  Little Rock             =  62.01    2   6   75.29( 105)    0   1  |    0   1  |   61.76  272 |   62.47  263 |   62.25  271 |   65.32  239  UAC
 269  Wyoming                 =  62.00    3   5   74.72( 121)    0   0  |    0   1  |   61.99  268 |   61.63  277 |   62.73  257 |   68.76  203  MOUNTAIN WEST
 270  San José State          =  61.98    3   5   75.42( 103)    0   2  |    0   3  |   62.09  265 |   62.05  268 |   61.37  279 |   62.09  275  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 271  SIU Edwardsville        =  61.96    2   4   65.91( 305)    0   0  |    0   0  |   62.01  267 |   61.99  270 |   61.72  275 |   61.95  276  OVC
 272  Mercer                  =  61.94    5   2   61.99( 344)    0   0  |    0   1  |   61.84  270 |   61.94  272 |   62.38  269 |   68.14  208  SOCON
 273  Saint Mary's            =  61.91    1   7   71.38( 190)    0   0  |    0   0  |   61.76  273 |   61.83  273 |   62.69  258 |   62.75  270  WCC
 274  Alabama A&M             =  61.83    2   5   81.04(  36)    0   1  |    0   3  |   61.69  275 |   61.74  274 |   62.64  259 |   65.55  232  SWAC
 275  Stetson                 =  61.81    2   7   75.45( 102)    0   1  |    0   3  |   61.71  274 |   61.61  278 |   62.58  261 |   63.66  261  ATLANTIC SUN
 276  Norfolk State           =  61.80    3   4   75.90(  96)    0   1  |    0   2  |   61.65  278 |   61.99  269 |   62.09  274 |   71.22  174  MEAC
 277  Northern Arizona        =  61.63    0   6   82.11(  28)    0   1  |    0   2  |   61.78  271 |   61.71  275 |   60.82  286 |   60.62  290  BIG SKY
 278  Dartmouth               =  61.57    4   2   60.82( 351)    0   0  |    0   0  |   61.68  276 |   61.69  276 |   60.87  285 |   63.01  264  IVY
 279  Jackson State           =  61.56    1   5   76.97(  78)    0   0  |    0   1  |   61.54  279 |   61.53  279 |   61.70  276 |   59.55  300  SWAC
 280  Marist                  =  61.40    2   7   68.53( 251)    0   0  |    0   0  |   61.43  280 |   61.44  281 |   61.17  281 |   59.33  303  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 281  Northeastern            =  61.31    3   5   63.65( 332)    0   0  |    0   0  |   61.33  282 |   61.46  280 |   60.95  283 |   59.37  301  CAA
 282  Buffalo                 =  61.29    4   5   67.12( 274)    0   0  |    0   1  |   61.37  281 |   61.27  283 |   61.02  282 |   62.12  274  MAC
 283  Central Michigan        =  60.99    1   7   86.40(   9)    0   2  |    0   4  |   60.72  288 |   60.75  288 |   62.62  260 |   70.32  182  MAC
 284  Western Carolina        =  60.96    5   2   58.11( 361)    0   0  |    0   0  |   61.05  284 |   61.05  285 |   60.40  290 |   60.19  292  SOCON
 285  Omaha                   =  60.92    3   6   71.65( 182)    0   1  |    0   1  |   61.06  283 |   61.10  284 |   59.96  299 |   58.44  308  SUMMIT
 286  Wofford                 =  60.90    3   5   70.81( 204)    0   0  |    0   1  |   60.76  286 |   60.81  286 |   61.63  278 |   64.66  248  SOCON
 287  South Alabama           =  60.75    3   6   67.46( 269)    0   0  |    0   0  |   60.33  290 |   61.37  282 |   61.37  280 |   64.35  253  SUN BELT
 288  Morehead State          =  60.73    0   9   70.83( 203)    0   2  |    0   2  |   60.78  285 |   60.78  287 |   60.43  289 |   55.46  329  OVC
 289  Canisius                =  60.57    4   5   66.45( 295)    0   0  |    0   1  |   60.74  287 |   60.49  291 |   59.98  298 |   60.08  293  METRO
 290  Winthrop                =  60.38    2   5   70.97( 201)    0   0  |    0   1  |   60.34  289 |   60.53  290 |   60.31  292 |   57.04  316  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 291  Jacksonville State      =  60.19    1   5   67.33( 271)    0   0  |    0   0  |   59.94  295 |   60.59  289 |   60.51  288 |   62.94  267  CUSA
 292  Long Island University  =  60.19    2   6   74.14( 132)    0   0  |    0   0  |   60.07  292 |   60.39  292 |   60.33  291 |   59.56  299  NEC
 293  Portland State          =  60.08    0   9   74.11( 133)    0   0  |    0   0  |   60.16  291 |   60.13  294 |   59.67  302 |   53.83  338  BIG SKY
 294  Fordham                 =  60.05    3   5   63.73( 328)    0   1  |    0   1  |   59.97  294 |   60.15  293 |   60.19  296 |   61.49  279  A10
 295  Cal State Bakersfield   =  59.90    1   5   80.34(  48)    0   1  |    0   2  |   59.98  293 |   59.76  298 |   59.82  301 |   60.00  294  BIG WEST
 296  Grambling               =  59.90    1   7   77.21(  76)    0   0  |    0   2  |   59.83  296 |   59.84  296 |   60.27  293 |   58.67  305  SWAC
 297  UNC Greensboro          =  59.85    3   4   60.24( 354)    0   0  |    0   2  |   59.79  297 |   59.78  297 |   60.22  295 |   59.70  298  SOCON
 298  Northwestern State      =  59.84    2   5   80.90(  37)    0   2  |    0   2  |   59.68  299 |   60.08  295 |   60.08  297 |   66.17  223  SOUTHLAND
 299  Denver                  =  59.80    1   6   74.77( 119)    0   1  |    0   2  |   59.71  298 |   59.57  300 |   60.62  287 |   59.79  297  WCC
 300  UC Riverside            =  59.73    0   6   74.18( 131)    0   0  |    0   0  |   59.52  301 |   59.56  301 |   60.93  284 |   59.94  295  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 301  Northern Illinois       =  59.63    3   5   64.89( 318)    0   0  |    0   0  |   59.67  300 |   59.76  299 |   59.27  305 |   60.81  289  HORIZON
 302  Campbell                =  59.48    2   8   69.34( 237)    0   0  |    0   1  |   59.36  302 |   59.37  302 |   60.23  294 |   61.67  278  CAA
 303  Cornell                 =  59.19    4   5   63.73( 329)    0   1  |    0   2  |   59.07  305 |   59.26  303 |   59.59  303 |   61.90  277  IVY
 304  Bethune-Cookman         =  58.96    3   4   63.32( 338)    0   0  |    0   1  |   59.03  306 |   59.16  304 |   58.27  312 |   56.29  318  SWAC
 305  South Carolina Upstate  =  58.94    4   3   63.49( 336)    0   0  |    0   1  |   59.08  304 |   58.87  306 |   58.49  308 |   60.94  287  BIG SOUTH
 306  Southeast Missouri Stat =  58.93    2   8   76.22(  92)    0   2  |    0   2  |   59.14  303 |   57.91  312 |   59.89  300 |   63.83  259  OVC
 307  West Georgia            =  58.93    5   2   54.75( 362)    0   0  |    0   1  |   58.76  307 |   58.98  305 |   59.55  304 |   66.30  222  UAC
 308  UT Martin               =  58.32    2   6   80.71(  42)    0   0  |    0   3  |   58.24  308 |   58.17  308 |   59.00  306 |   66.59  218  OVC
 309  Northern Kentucky       =  58.13    1   7   77.56(  69)    0   2  |    0   2  |   57.81  312 |   58.79  307 |   58.31  311 |   63.95  258  HORIZON
 310  Utah Tech               =  57.90    1   5   71.37( 191)    0   0  |    0   0  |   57.88  311 |   57.83  313 |   58.08  313 |   61.31  281  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 311  Eastern Illinois        =  57.88    1   9   78.09(  65)    0   1  |    0   2  |   57.98  309 |   58.03  309 |   57.13  317 |   56.05  322  OVC
 312  Lipscomb                =  57.87    1   6   75.27( 106)    0   1  |    0   2  |   57.70  313 |   57.94  311 |   58.47  309 |   59.03  304  ATLANTIC SUN
 313  Arkansas-Pine Bluff     =  57.77    1   7   79.49(  54)    0   0  |    0   1  |   57.90  310 |   57.66  315 |   57.42  315 |   56.71  317  SWAC
 314  Georgia State           =  57.75    0   8   69.51( 233)    0   1  |    0   1  |   57.63  315 |   57.67  314 |   58.38  310 |   55.78  326  SUN BELT
 315  Kennesaw State          =  57.61    2   4   69.66( 230)    0   0  |    0   1  |   57.18  318 |   58.03  310 |   58.69  307 |   63.98  257  CUSA
 316  Wright State            =  57.44    0   7   69.40( 236)    0   1  |    0   1  |   57.47  316 |   57.46  316 |   57.31  316 |   53.86  337  HORIZON
 317  Lafayette               =  57.37    1   7   63.77( 327)    0   0  |    0   2  |   57.68  314 |   56.39  324 |   57.88  314 |   53.79  339  PATRIOT
 318  Mercyhurst              =  57.22    1   7   66.65( 290)    0   1  |    0   1  |   57.31  317 |   57.36  317 |   56.60  321 |   52.60  342  NEC
 319  Valparaiso              =  56.90    1   7   71.23( 196)    0   1  |    0   1  |   56.91  319 |   56.98  320 |   56.69  320 |   51.88  347  MVC
 320  Boston University       =  56.58    1   7   61.80( 345)    0   0  |    0   0  |   56.46  320 |   56.61  321 |   57.05  318 |   54.32  334  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 321  Texas A&M-Corpus Christ =  56.51    2   3   75.30( 104)    0   1  |    0   1  |   56.26  323 |   57.20  318 |   56.32  323 |   57.26  314  SOUTHLAND
 322  Maryland Eastern Shore  =  56.41    0  10   84.44(  14)    0   0  |    0   4  |   56.27  322 |   56.42  323 |   57.02  319 |   58.62  306  MEAC
 323  American University     =  56.37    0   7   69.14( 239)    0   0  |    0   0  |   56.32  321 |   56.47  322 |   56.38  322 |   52.11  346  PATRIOT
 324  Manhattan               =  56.30    2   6   63.11( 340)    0   0  |    0   0  |   56.12  325 |   57.15  319 |   55.48  327 |   57.58  312  METRO
 325  Coppin State            =  56.11    1   8   78.20(  64)    0   2  |    0   3  |   56.21  324 |   56.12  325 |   55.66  326 |   58.52  307  MEAC
 326  Rider                   =  55.62    2   5   63.63( 333)    0   0  |    0   0  |   55.67  326 |   55.70  326 |   55.31  329 |   55.54  328  METRO
 327  Alabama State           =  55.45    0   5   74.59( 123)    0   0  |    0   1  |   55.34  328 |   55.42  328 |   55.98  324 |   55.87  324  SWAC
 328  Queens University       =  55.30    2   5   66.35( 298)    0   1  |    0   2  |   55.34  327 |   55.34  330 |   55.04  331 |   55.94  323  ATLANTIC SUN
 329  SE Louisiana            =  55.23    2   5   89.78(   6)    0   3  |    0   3  |   55.05  330 |   55.39  329 |   55.70  325 |   57.32  313  SOUTHLAND
 330  Evansville              =  55.00    1   8   68.75( 248)    0   1  |    0   1  |   54.70  331 |   55.44  327 |   55.47  328 |   57.12  315  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 331  Tennessee State         =  54.95    2   6   68.53( 252)    0   2  |    0   2  |   55.25  329 |   54.37  332 |   54.77  332 |   54.70  332  OVC
 332  New Haven               =  54.66    2   6   65.38( 315)    0   1  |    0   1  |   54.67  332 |   54.76  331 |   54.43  333 |   53.02  340  NEC
 333  Merrimack               =  53.72    0   8   71.30( 194)    0   0  |    0   1  |   53.48  334 |   53.54  333 |   55.04  330 |   56.21  320  METRO
 334  Houston Christian       =  53.44    0   7   78.98(  59)    0   0  |    0   0  |   53.37  335 |   53.37  335 |   53.90  334 |   54.51  333  SOUTHLAND
 335  Cal Poly                =  53.42    1   4   79.12(  57)    0   2  |    0   2  |   53.52  333 |   53.47  334 |   52.91  338 |   56.22  319  BIG WEST
 336  Saint Peter's           =  53.03    1   7   76.53(  83)    0   0  |    0   1  |   52.98  337 |   53.27  336 |   52.81  339 |   52.94  341  METRO
 337  Morgan State            =  53.02    0   9   88.40(   7)    0   3  |    0   4  |   53.02  336 |   52.70  338 |   53.64  335 |   51.27  349  MEAC
 338  North Dakota            =  52.71    2   4   66.09( 303)    0   0  |    0   0  |   52.64  339 |   52.68  339 |   53.09  337 |   58.03  310  SUMMIT
 339  Colgate                 =  52.71    2   4   60.66( 353)    0   0  |    0   0  |   52.45  340 |   52.88  337 |   53.49  336 |   56.20  321  PATRIOT
 340  Long Beach State        =  52.59    0   6   80.14(  52)    0   0  |    0   1  |   52.66  338 |   52.50  340 |   52.47  341 |   54.82  330  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 341  Stonehill               =  52.04    1   7   72.79( 163)    0   1  |    0   1  |   52.11  341 |   51.54  342 |   52.67  340 |   55.65  327  NEC
 342  UMass Lowell            =  51.98    4   4   54.38( 363)    0   0  |    0   0  |   51.72  342 |   52.35  341 |   52.41  342 |   54.75  331  AM. EAST
 343  West Florida            =  51.45    1   7   66.84( 282)    0   0  |    0   0  |   51.43  344 |   51.43  343 |   51.54  345 |   52.21  345  ATLANTIC SUN
 344  Le Moyne                =  51.30    2   6   69.91( 224)    0   1  |    0   2  |   51.46  343 |   50.38  348 |   52.34  343 |   52.51  344  NEC
 345  Florida A&M             =  51.26    0   6   73.11( 158)    0   0  |    0   1  |   50.99  345 |   51.36  344 |   52.20  344 |   50.26  353  SWAC
 346  UNC Asheville           =  50.88    1   6   65.64( 309)    0   0  |    0   1  |   50.92  346 |   50.91  345 |   50.64  349 |   52.54  343  BIG SOUTH
 347  Gardner-Webb            =  50.67    0   8   63.99( 325)    0   1  |    0   1  |   50.61  347 |   50.67  346 |   50.90  348 |   48.29  357  BIG SOUTH
 348  Alcorn State            =  50.58    0   5   83.26(  21)    0   1  |    0   2  |   50.49  348 |   50.50  347 |   51.13  346 |   55.84  325  SWAC
 349  North Carolina Central  =  49.25    0   9   73.89( 139)    0   1  |    0   2  |   49.05  350 |   49.24  350 |   50.10  350 |   50.73  352  MEAC
 350  Mount St. Mary's        =  49.18    1   7   72.30( 172)    0   1  |    0   2  |   48.90  351 |   48.87  351 |   50.96  347 |   57.98  311  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 351  Central Connecticut     =  48.96    3   7   64.68( 320)    0   0  |    0   0  |   49.11  349 |   48.58  352 |   49.04  351 |   51.22  350  NEC
 352  Delaware State          =  48.76    1   6   74.65( 122)    0   0  |    0   0  |   48.17  352 |   50.11  349 |   48.83  352 |   53.89  336  MEAC
 353  Presbyterian            =  47.79    0   7   70.44( 212)    0   0  |    0   0  |   47.86  353 |   47.76  353 |   47.57  354 |   40.87  362  BIG SOUTH
 354  Charleston Southern     =  47.17    1   9   67.59( 266)    0   0  |    0   0  |   46.95  354 |   47.59  354 |   47.31  355 |   50.81  351  BIG SOUTH
 355  Texas Southern          =  47.01    0  10   84.46(  13)    0   2  |    0   2  |   46.62  355 |   47.42  355 |   47.87  353 |   51.58  348  SWAC
 356  South Carolina State    =  46.06    2   6   60.74( 352)    0   0  |    0   0  |   46.32  356 |   45.28  356 |   46.37  356 |   48.73  355  MEAC
 357  Chicago State           =  42.45    1   8   68.91( 243)    0   0  |    0   0  |   42.24  357 |   42.83  357 |   42.65  358 |   49.71  354  NEC
 358  LSU New Orleans         =  41.56    0   8   76.46(  85)    0   0  |    0   1  |   40.85  359 |   42.58  358 |   42.69  357 |   46.31  358  SOUTHLAND
 359  Bellarmine              =  41.17    0   6   77.01(  77)    0   1  |    0   1  |   41.19  358 |   41.08  359 |   41.20  362 |   39.95  363  ATLANTIC SUN
 360  Niagara                 =  40.55    1   8   63.80( 326)    0   1  |    0   1  |   40.19  361 |   40.93  361 |   41.36  360 |   45.00  359  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.85]                                               [  3.84]       [  3.83]       [  3.94]       [  3.56]
 361  Prairie View A&M        =  40.46    0   3   83.59(  19)    0   1  |    0   1  |   40.36  360 |   40.22  362 |   41.31  361 |   43.43  361  SWAC
 362  Wagner                  =  40.27    0   6   67.05( 278)    0   0  |    0   1  |   39.52  362 |   41.02  360 |   42.05  359 |   48.53  356  NEC
 363  Mississippi Valley Stat =  37.07    0   9   67.79( 263)    0   0  |    0   0  |   36.43  363 |   38.40  363 |   37.34  363 |   43.80  360  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.32     16   LSU
   2  BIG TEN                     95.76     18   Michigan
   3  ACC                         89.76     18   Duke
   4  BIG 12                      87.93     16   TCU
   5  BIG EAST                    84.90     11   UConn
   6  PAC-12                      75.58      9   Gonzaga
   7  IVY                         74.34      8   Columbia
   8  AMERICAN                    74.23     13   Rice
   9  A10                         74.20     14   Rhode Island
  10  WCC                         72.23     10   Portland
  11  SUN BELT                    71.30     14   James Madison
  12  BIG SKY                     70.25     11   Montana State
  13  SUMMIT                      70.20      8   South Dakota State
  14  MAC                         69.89     12   Miami (OH)
  15  MVC                         69.86     11   Illinois State
  16  MOUNTAIN WEST               69.77     10   UNLV
  17  CUSA                        69.14     10   Missouri State
  18  UAC                         68.39      9   Abilene Christian
  19  CAA                         68.14     13   Monmouth
  20  BIG WEST                    67.13     12   California Baptist
  21  HORIZON                     66.40     12   Green Bay
  22  AM. EAST                    66.37      9   Binghamton
  23  SOCON                       64.66      9   East Tennessee State
  24  PATRIOT                     64.38     10   Army
  25  OVC                         62.57      9   Southern Indiana
  26  ATLANTIC SUN                60.86      8   Florida Gulf Coast
  27  SOUTHLAND                   60.19     12   Stephen F. Austin
  28  METRO                       59.52     13   Fairfield
  29  BIG SOUTH                   59.07      9   High Point
  30  MEAC                        55.25      8   Howard
  31  SWAC                        53.79     12   Southern
  32  NEC                         52.97      9   Fairleigh Dickinson
```
