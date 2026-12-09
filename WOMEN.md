# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-07. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 07 Monday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.68 = 8.7 points. The chance of winning is about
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
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
   1  LSU                     = 122.55   11   0   67.20( 276)    0   0  |    3   0  |  122.95    1 |  122.07    1 |  121.74    1 |  115.87    4  SEC
   2  South Carolina          = 120.18   11   0   92.91(   3)    5   0  |    7   0  |  120.34    2 |  120.05    2 |  119.73    2 |  119.74    1  SEC
   3  Michigan                = 119.45   10   0   76.03(  91)    2   0  |    4   0  |  119.47    3 |  119.45    3 |  119.35    3 |  111.52    6  BIG TEN
   4  UConn                   = 115.86    7   3  101.75(   1)    4   3  |    4   3  |  115.81    4 |  116.09    5 |  115.59    5 |  112.25    5  BIG EAST
   5  Texas                   = 115.83   10   0   78.90(  48)    3   0  |    4   0  |  115.63    5 |  116.30    4 |  115.80    4 |  117.02    2  SEC
   6  USC                     = 110.80    8   1   84.39(  10)    2   1  |    3   1  |  111.23    6 |  110.61    6 |  109.31    6 |  101.90   12  BIG TEN
   7  UCLA                    = 107.50    9   0   80.81(  34)    1   0  |    3   0  |  107.45    7 |  107.35    7 |  108.00    7 |  116.80    3  BIG TEN
   8  Kentucky                = 106.63   10   0   67.92( 261)    0   0  |    3   0  |  106.58    9 |  107.02    8 |  106.11    8 |  103.52    9  SEC
   9  Notre Dame              = 106.47    9   0   78.59(  51)    1   0  |    3   0  |  106.68    8 |  106.50    9 |  105.49    9 |  104.01    8  ACC
  10  Duke                    = 105.28    6   3   82.52(  22)    0   2  |    1   3  |  105.43   10 |  105.27   10 |  104.63   11 |   99.80   18  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
  11  Iowa                    = 104.99    9   1   79.73(  38)    2   1  |    2   1  |  105.01   11 |  104.99   11 |  104.95   10 |  102.80   10  BIG TEN
  12  Maryland                = 104.69    8   2   75.79(  96)    0   2  |    1   2  |  104.80   13 |  104.77   12 |  104.07   12 |  100.19   16  BIG TEN
  13  Illinois                = 104.62    8   0   69.36( 240)    0   0  |    1   0  |  105.00   12 |  104.24   14 |  103.71   15 |   96.48   24  BIG TEN
  14  TCU                     = 104.59   11   1   68.76( 248)    0   1  |    1   1  |  104.68   14 |  104.70   13 |  103.98   14 |  101.68   13  BIG 12
  15  Louisville              = 104.23   11   1   67.15( 280)    1   1  |    1   1  |  104.38   15 |  104.00   15 |  103.99   13 |  104.88    7  ACC
  16  Oklahoma                = 103.44    8   2   73.19( 153)    0   1  |    2   2  |  103.57   16 |  103.65   16 |  102.49   16 |  100.22   15  SEC
  17  Vanderbilt              = 102.39    9   2   65.65( 311)    0   2  |    0   2  |  102.45   17 |  102.58   17 |  101.79   17 |   98.11   21  SEC
  18  Ohio State              = 102.18    8   2   75.86(  94)    0   2  |    1   2  |  102.28   18 |  102.24   18 |  101.64   18 |  100.52   14  BIG TEN
  19  Tennessee               = 101.97    9   2   72.95( 159)    0   1  |    0   2  |  102.11   19 |  101.98   19 |  101.35   19 |   95.84   27  SEC
  20  Nebraska                = 101.45    8   1   66.22( 298)    0   1  |    0   1  |  101.80   20 |  101.22   20 |  100.37   20 |   96.41   25  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
  21  Washington              =  99.24    8   1   74.74( 119)    1   1  |    1   1  |   99.57   21 |   98.46   22 |   99.29   21 |   96.05   26  BIG TEN
  22  Baylor                  =  98.37   10   1   67.15( 279)    0   1  |    0   1  |   98.61   22 |   98.11   23 |   97.81   24 |   93.86   31  BIG 12
  23  Oklahoma State          =  98.35    9   3   71.82( 192)    0   2  |    2   2  |   98.29   23 |   98.47   21 |   98.35   22 |   90.17   42  BIG 12
  24  Michigan State          =  97.92    9   1   66.81( 292)    0   0  |    0   1  |   97.96   24 |   97.87   24 |   97.82   23 |   97.97   23  BIG TEN
  25  Minnesota               =  97.62   10   0   76.68(  80)    0   0  |    0   0  |   97.62   25 |   97.56   25 |   97.67   25 |  102.07   11  BIG TEN
  26  North Carolina          =  97.10    8   3   83.26(  17)    0   3  |    1   3  |   97.07   26 |   97.34   26 |   96.83   28 |   98.79   20  ACC
  27  West Virginia           =  96.42    9   1   76.38(  84)    0   1  |    0   1  |   96.32   28 |   96.34   27 |   96.96   27 |   99.69   19  BIG 12
  28  Ole Miss                =  96.33    8   1   68.28( 252)    0   1  |    1   1  |   96.34   27 |   95.90   30 |   97.10   26 |   98.03   22  SEC
  29  Virginia Tech           =  96.20   10   0   73.18( 155)    3   0  |    3   0  |   96.24   29 |   96.17   28 |   96.10   30 |  100.07   17  ACC
  30  Alabama                 =  96.01   10   2   61.29( 349)    0   0  |    0   1  |   95.91   30 |   96.09   29 |   96.29   29 |   90.16   43  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
  31  Mississippi State       =  95.59    9   1   71.51( 198)    0   1  |    2   1  |   95.64   31 |   95.85   31 |   94.87   32 |   92.77   33  SEC
  32  NC State                =  95.57    8   3   80.95(  32)    0   2  |    0   3  |   95.63   32 |   95.47   32 |   95.54   31 |   94.83   29  ACC
  33  Oregon                  =  92.71    9   3   77.25(  70)    0   1  |    1   2  |   92.66   34 |   92.45   33 |   93.36   33 |   91.88   35  BIG TEN
  34  Miami                   =  92.68   10   1   66.15( 300)    0   1  |    0   1  |   92.97   33 |   91.81   35 |   93.06   34 |   91.58   37  ACC
  35  Arizona State           =  92.22   10   0   67.33( 274)    0   0  |    0   0  |   92.27   35 |   92.21   34 |   92.02   35 |   91.74   36  BIG 12
  36  California              =  91.80   11   0   71.36( 203)    0   0  |    0   0  |   91.93   36 |   91.76   36 |   91.34   36 |   94.15   30  ACC
  37  Butler                  =  91.33   11   0   67.88( 262)    0   0  |    0   0  |   91.52   37 |   91.31   37 |   90.53   38 |   86.77   50  BIG EAST
  38  Indiana                 =  91.14    9   2   71.71( 193)    0   0  |    0   1  |   91.36   38 |   91.25   38 |   89.98   39 |   85.46   56  BIG TEN
  39  Clemson                 =  90.37   10   2   66.13( 301)    0   2  |    0   2  |   90.45   39 |   90.39   39 |   89.95   40 |   90.73   40  ACC
  40  Iowa State              =  89.74   10   1   66.25( 297)    0   1  |    0   1  |   89.60   40 |   89.60   41 |   90.61   37 |   92.66   34  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
  41  Georgia                 =  89.31    8   3   71.69( 194)    0   0  |    0   2  |   89.26   42 |   89.38   43 |   89.40   42 |   88.11   44  SEC
  42  St. John's              =  89.24    7   3   75.38( 109)    0   2  |    0   2  |   89.41   41 |   89.50   42 |   88.04   48 |   82.13   75  BIG EAST
  43  BYU                     =  89.17    9   2   71.33( 204)    0   0  |    0   0  |   89.24   43 |   89.13   44 |   88.95   43 |   85.03   59  BIG 12
  44  Syracuse                =  89.13    9   1   72.08( 185)    1   0  |    2   0  |   89.07   44 |   89.06   46 |   89.53   41 |   93.09   32  ACC
  45  Columbia                =  88.96    8   3   81.75(  27)    0   3  |    0   3  |   88.92   45 |   89.12   45 |   88.84   44 |   91.50   38  IVY
  46  Virginia                =  88.57    7   4   75.43( 105)    0   1  |    0   2  |   88.44   47 |   89.79   40 |   86.89   54 |   83.97   64  ACC
  47  Wisconsin               =  88.33    7   4   71.29( 205)    0   1  |    0   2  |   88.49   46 |   88.33   47 |   87.63   50 |   80.35   89  BIG TEN
  48  Colorado                =  88.24   10   0   70.93( 211)    0   0  |    2   0  |   88.24   48 |   88.27   49 |   88.21   45 |   95.57   28  BIG 12
  49  Villanova               =  88.22    6   5   83.24(  19)    0   2  |    0   2  |   88.21   49 |   88.27   48 |   88.14   47 |   86.94   48  BIG EAST
  50  South Dakota State      =  88.16    5   4   86.41(   7)    0   3  |    0   3  |   88.11   50 |   88.25   50 |   88.20   46 |   87.03   47  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
  51  Princeton               =  87.82    9   3   81.85(  26)    0   1  |    1   1  |   87.81   51 |   87.81   52 |   87.89   49 |   90.57   41  IVY
  52  Rhode Island            =  87.73    5   4   78.82(  49)    0   0  |    0   3  |   87.72   52 |   87.88   51 |   87.50   51 |   82.80   71  A10
  53  Utah                    =  87.52    8   2   68.12( 255)    0   1  |    0   2  |   87.56   53 |   87.45   53 |   87.45   52 |   85.22   58  BIG 12
  54  Texas Tech              =  87.31    8   2   72.12( 182)    0   0  |    0   1  |   87.35   54 |   87.17   54 |   87.36   53 |   90.83   39  BIG 12
  55  Fairfield               =  86.77    6   3   81.70(  28)    0   0  |    1   2  |   86.79   56 |   86.72   56 |   86.80   55 |   85.68   53  METRO
  56  Harvard                 =  86.64    8   5   81.51(  31)    0   2  |    1   3  |   86.94   55 |   86.18   58 |   86.19   56 |   85.31   57  IVY
  57  Rutgers                 =  86.52   10   2   66.92( 288)    0   1  |    0   2  |   86.57   57 |   86.67   57 |   86.05   57 |   83.35   69  BIG TEN
  58  Florida                 =  86.12    6   4   76.78(  77)    0   0  |    0   2  |   85.86   59 |   87.04   55 |   85.52   59 |   83.84   65  SEC
  59  Kansas                  =  86.05    7   3   75.49( 103)    0   2  |    0   3  |   86.16   58 |   85.89   59 |   85.91   58 |   86.82   49  BIG 12
  60  Montana State           =  85.65    3   3   84.30(  11)    0   2  |    0   2  |   85.73   60 |   85.68   60 |   85.26   60 |   81.91   78  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
  61  Auburn                  =  85.12    9   2   75.58( 100)    0   0  |    1   1  |   85.15   61 |   85.23   62 |   84.79   63 |   87.24   46  SEC
  62  Kansas State            =  84.84    9   3   72.68( 167)    0   1  |    0   3  |   84.79   64 |   84.74   63 |   85.20   61 |   85.83   52  BIG 12
  63  Miami (OH)              =  84.82    7   1   69.65( 236)    0   0  |    0   0  |   84.95   62 |   84.70   64 |   84.49   65 |   84.35   63  MAC
  64  Idaho                   =  84.79    6   1   72.29( 175)    0   0  |    0   0  |   84.56   66 |   85.43   61 |   84.60   64 |   82.38   73  BIG SKY
  65  Florida State           =  84.73    9   2   70.65( 214)    0   1  |    0   1  |   84.87   63 |   84.62   66 |   84.37   66 |   83.73   67  ACC
  66  Green Bay               =  84.46    6   3   79.64(  39)    0   2  |    1   2  |   84.57   65 |   84.63   65 |   83.70   68 |   82.63   72  HORIZON
  67  Richmond                =  84.33    9   2   69.89( 231)    0   0  |    1   0  |   84.24   67 |   84.26   67 |   84.86   62 |   86.29   51  A10
  68  Louisiana Tech          =  83.71    6   3   72.39( 171)    0   0  |    0   2  |   83.71   68 |   83.79   68 |   83.58   69 |   82.17   74  SUN BELT
  69  James Madison           =  83.71    6   5   73.12( 156)    0   0  |    0   2  |   83.69   69 |   83.65   69 |   83.88   67 |   81.27   84  SUN BELT
  70  Murray State            =  83.31    6   4   72.16( 180)    0   0  |    0   1  |   83.30   71 |   83.27   72 |   83.46   70 |   78.79  102  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
  71  UNLV                    =  83.29    4   5   81.97(  25)    0   2  |    0   4  |   83.35   70 |   83.30   71 |   83.03   72 |   80.02   92  MOUNTAIN WEST
  72  Rice                    =  83.21    9   1   68.06( 258)    0   0  |    0   0  |   83.26   72 |   83.32   70 |   82.82   73 |   87.74   45  AMERICAN
  73  Seton Hall              =  82.93    5   6   84.26(  12)    0   2  |    0   4  |   82.92   75 |   82.85   74 |   83.12   71 |   82.13   76  BIG EAST
  74  Illinois State          =  82.87    8   2   72.10( 184)    0   0  |    0   1  |   82.94   74 |   82.91   73 |   82.50   75 |   81.36   83  MVC
  75  Pennsylvania            =  82.58    7   3   75.78(  97)    0   1  |    0   2  |   82.61   76 |   82.72   75 |   82.22   78 |   83.49   68  IVY
  76  Saint Joseph's          =  82.53    4   4   84.99(   9)    0   2  |    0   3  |   82.60   77 |   82.53   76 |   82.23   77 |   81.91   79  A10
  77  Georgia Tech            =  82.50    6   5   78.10(  60)    0   1  |    1   4  |   82.44   79 |   82.50   77 |   82.78   74 |   81.90   80  ACC
  78  Santa Clara             =  82.44    7   2   75.19( 113)    0   0  |    0   1  |   82.44   78 |   82.45   79 |   82.43   76 |   85.66   55  WCC
  79  Tulane                  =  82.22    7   1   64.74( 323)    0   0  |    0   1  |   82.27   80 |   82.48   78 |   81.48   82 |   79.90   93  AMERICAN
  80  Portland                =  82.02    5   3   71.13( 209)    0   0  |    0   1  |   82.16   81 |   81.99   81 |   81.43   83 |   76.17  121  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
  81  Missouri                =  81.89    8   3   67.18( 277)    0   0  |    0   0  |   82.04   82 |   81.79   84 |   81.41   84 |   79.53   97  SEC
  82  South Florida           =  81.82    8   3   72.78( 164)    0   0  |    0   0  |   81.81   85 |   82.14   80 |   81.29   85 |   83.11   70  AMERICAN
  83  Temple                  =  81.82    7   1   77.36(  67)    0   0  |    1   0  |   81.89   83 |   81.79   85 |   81.54   80 |   84.80   61  AMERICAN
  84  Abilene Christian       =  81.74    6   1   69.78( 235)    0   1  |    0   1  |   81.87   84 |   81.88   82 |   80.95   88 |   80.91   87  UAC
  85  Pittsburgh              =  81.71    7   2   58.42( 358)    0   0  |    0   0  |   82.96   73 |   79.95   91 |   79.65   93 |   68.53  204  ACC
  86  Davidson                =  81.64    4   6   76.92(  75)    0   1  |    0   4  |   81.55   86 |   81.81   83 |   81.67   79 |   75.13  129  A10
  87  George Mason            =  81.14    9   4   75.90(  93)    0   1  |    0   1  |   81.18   87 |   81.07   87 |   81.08   86 |   83.78   66  A10
  88  Creighton               =  81.02    6   3   78.26(  58)    0   1  |    1   1  |   80.98   88 |   81.67   86 |   79.99   90 |   81.87   82  BIG EAST
  89  Gonzaga                 =  80.97    6   5   76.31(  85)    0   0  |    0   2  |   80.86   89 |   80.93   88 |   81.50   81 |   80.19   90  PAC-12
  90  North Dakota State      =  80.51    2   5   78.97(  47)    0   0  |    0   1  |   80.40   90 |   80.47   89 |   81.03   87 |   76.63  117  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
  91  Georgetown              =  80.22    6   5   71.64( 195)    0   0  |    0   2  |   80.38   91 |   79.82   94 |   80.29   89 |   76.11  122  BIG EAST
  92  Houston                 =  80.05    9   2   62.77( 340)    0   1  |    0   1  |   80.23   92 |   79.85   92 |   79.68   91 |   77.89  107  BIG 12
  93  Arkansas                =  79.80    9   1   65.92( 306)    0   0  |    0   0  |   80.22   93 |   78.92   97 |   79.64   94 |   81.90   81  SEC
  94  Arizona                 =  79.70    7   2   76.56(  82)    0   2  |    0   2  |   79.75   95 |   79.76   95 |   79.40   96 |   84.89   60  BIG 12
  95  Loyola Marymount        =  79.66    7   2   71.08( 210)    0   0  |    0   1  |   79.80   94 |   79.83   93 |   78.70   98 |   80.72   88  WCC
  96  Oregon State            =  79.49    5   4   76.69(  79)    0   1  |    1   1  |   79.47   96 |   79.50   96 |   79.58   95 |   79.49   98  PAC-12
  97  Stanford                =  79.39    6   5   80.89(  33)    0   1  |    0   2  |   79.08   97 |   79.95   90 |   79.68   92 |   84.59   62  ACC
  98  Fresno State            =  78.90    7   1   68.76( 247)    0   0  |    0   1  |   78.95  100 |   78.84   98 |   78.82   97 |   79.56   96  PAC-12
  99  Missouri State          =  78.81    7   3   72.16( 179)    0   1  |    0   1  |   79.05   98 |   78.74  101 |   77.87  105 |   78.98  101  CUSA
 100  Marshall                =  78.81    6   3   75.31( 110)    0   2  |    0   2  |   78.87  101 |   78.84   99 |   78.48  101 |   81.95   77  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 101  Army                    =  78.76    6   3   76.10(  88)    0   0  |    0   1  |   78.99   99 |   78.81  100 |   77.73  108 |   78.27  105  PATRIOT
 102  Marquette               =  78.21    5   6   78.30(  57)    0   2  |    0   4  |   78.24  103 |   78.32  102 |   77.85  106 |   77.08  112  BIG EAST
 103  Colorado State          =  78.15    6   3   64.81( 321)    0   0  |    0   0  |   78.03  104 |   78.23  104 |   78.53  100 |   76.33  119  PAC-12
 104  Xavier                  =  78.14    6   4   74.29( 129)    0   0  |    0   1  |   78.28  102 |   78.29  103 |   77.29  112 |   74.97  133  BIG EAST
 105  Massachusetts           =  77.88    4   6   78.36(  54)    0   2  |    0   2  |   78.02  105 |   77.68  107 |   77.66  109 |   75.03  131  MAC
 106  Purdue                  =  77.82    6   3   70.00( 230)    0   1  |    0   1  |   77.74  107 |   77.59  109 |   78.63   99 |   81.18   85  BIG TEN
 107  Wake Forest             =  77.66    7   4   66.68( 293)    0   0  |    0   1  |   77.71  108 |   77.28  111 |   78.13  102 |   75.34  128  ACC
 108  California Baptist      =  77.66    6   3   72.35( 173)    0   0  |    0   0  |   77.77  106 |   77.89  105 |   76.72  117 |   77.20  110  BIG WEST
 109  Northwestern            =  77.66    6   5   75.49( 102)    0   0  |    1   1  |   77.63  110 |   77.56  110 |   77.93  103 |   76.81  114  BIG TEN
 110  DePaul                  =  77.57    9   3   67.23( 275)    0   1  |    0   2  |   77.65  109 |   77.60  108 |   77.17  113 |   77.16  111  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 111  UC Irvine               =  77.46    5   3   69.27( 243)    0   1  |    0   1  |   77.53  112 |   77.06  114 |   77.92  104 |   76.81  116  BIG WEST
 112  UC San Diego            =  77.31    5   2   71.96( 188)    0   1  |    0   1  |   77.10  116 |   77.81  106 |   77.31  111 |   78.46  103  BIG WEST
 113  San Francisco           =  77.31    7   1   70.22( 223)    0   0  |    0   1  |   77.61  111 |   76.71  117 |   77.09  114 |   81.08   86  WCC
 114  Middle Tennessee        =  77.17    7   3   74.71( 120)    0   1  |    0   1  |   77.07  117 |   77.14  112 |   77.61  110 |   79.68   94  CUSA
 115  Monmouth                =  76.95    6   3   70.73( 213)    0   1  |    0   1  |   77.32  113 |   76.87  115 |   75.52  131 |   74.75  136  CAA
 116  Memphis                 =  76.91    6   3   79.19(  45)    0   1  |    1   2  |   76.98  118 |   77.10  113 |   76.27  121 |   79.45   99  AMERICAN
 117  UC Santa Barbara        =  76.85    6   2   66.01( 304)    0   0  |    0   1  |   77.15  115 |   76.48  121 |   76.25  122 |   75.72  124  BIG WEST
 118  Liberty                 =  76.83    3   4   77.74(  64)    0   0  |    0   1  |   77.23  114 |   76.29  125 |   76.10  125 |   73.00  154  CUSA
 119  Grand Canyon            =  76.76    7   3   72.11( 183)    0   0  |    1   0  |   76.98  119 |   76.65  118 |   76.02  126 |   79.67   95  MOUNTAIN WEST
 120  Southern Indiana        =  76.75    1   7   87.37(   5)    0   2  |    0   3  |   76.89  120 |   76.33  124 |   76.97  116 |   70.43  180  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 121  Texas A&M               =  76.75    9   1   61.45( 348)    0   0  |    0   1  |   76.55  122 |   76.63  119 |   77.79  107 |   85.67   54  SEC
 122  Texas State             =  76.64   10   0   59.65( 356)    0   0  |    0   0  |   76.82  121 |   76.63  120 |   75.90  127 |   76.28  120  PAC-12
 123  Southern Miss           =  76.61    7   2   67.78( 264)    0   0  |    0   1  |   76.45  125 |   76.76  116 |   77.02  115 |   76.81  115  SUN BELT
 124  Northern Colorado       =  76.50    4   3   79.42(  41)    0   1  |    0   2  |   76.55  123 |   76.33  123 |   76.63  118 |   76.87  113  BIG SKY
 125  UIC                     =  76.34    8   2   71.14( 207)    0   1  |    0   2  |   76.32  126 |   76.41  122 |   76.29  120 |   79.13  100  MVC
 126  San Diego State         =  76.15    4   6   74.16( 130)    0   0  |    0   2  |   76.12  127 |   76.22  126 |   76.17  123 |   75.73  123  PAC-12
 127  SMU                     =  75.99    8   4   70.28( 222)    0   0  |    1   2  |   76.00  128 |   76.21  127 |   75.55  130 |   75.56  126  ACC
 128  St. Thomas              =  75.90    4   3   75.07( 117)    0   1  |    0   1  |   75.96  129 |   75.82  128 |   75.77  129 |   73.71  145  SUMMIT
 129  High Point              =  75.89    5   5   69.38( 239)    0   0  |    0   0  |   76.52  124 |   74.62  141 |   75.52  132 |   70.96  176  BIG SOUTH
 130  North Texas             =  75.81    5   2   67.10( 282)    0   1  |    0   1  |   75.68  131 |   75.68  129 |   76.61  119 |   78.20  106  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 131  Cincinnati              =  75.55    7   4   71.84( 191)    0   1  |    0   1  |   75.52  132 |   75.45  130 |   75.89  128 |   78.34  104  BIG 12
 132  Ball State              =  75.46    2   7   83.24(  18)    0   3  |    0   3  |   75.46  134 |   75.08  133 |   76.14  124 |   74.07  138  MAC
 133  Jacksonville            =  75.36    2   3   76.66(  81)    0   0  |    0   1  |   75.39  135 |   75.35  132 |   75.24  135 |   72.55  159  ATLANTIC SUN
 134  Washington State        =  75.31    3   6   83.14(  20)    0   1  |    0   3  |   75.73  130 |   74.83  140 |   74.39  143 |   71.48  171  PAC-12
 135  Toledo                  =  75.30    5   4   73.82( 138)    0   2  |    0   2  |   75.37  136 |   75.37  131 |   74.85  138 |   74.95  134  MAC
 136  Elon                    =  75.23    4   4   76.19(  86)    0   0  |    0   2  |   75.35  137 |   74.98  138 |   75.16  136 |   71.74  169  CAA
 137  Florida Gulf Coast      =  75.22    4   5   77.77(  63)    0   2  |    0   3  |   75.46  133 |   75.08  134 |   74.41  142 |   72.31  161  ATLANTIC SUN
 138  Belmont                 =  75.07    3   7   82.52(  23)    0   2  |    0   4  |   75.07  138 |   75.08  135 |   75.01  137 |   74.98  132  MVC
 139  UCF                     =  75.02   10   3   64.66( 325)    0   0  |    0   0  |   74.92  140 |   75.03  136 |   75.39  133 |   77.27  109  BIG 12
 140  Coastal Carolina        =  74.90    4   4   72.59( 170)    0   0  |    0   2  |   75.00  139 |   74.93  139 |   74.44  141 |   72.52  160  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 141  Tulsa                   =  74.87    6   2   59.92( 355)    1   0  |    1   0  |   74.71  141 |   74.98  137 |   75.34  134 |   74.07  137  AMERICAN
 142  UTSA                    =  74.23    4   4   75.42( 106)    0   1  |    0   1  |   74.18  143 |   74.15  144 |   74.55  140 |   75.46  127  AMERICAN
 143  UC Davis                =  74.22    4   5   74.16( 131)    0   0  |    0   0  |   74.23  142 |   74.31  142 |   74.06  144 |   72.08  164  MOUNTAIN WEST
 144  South Dakota            =  74.00    5   3   67.59( 266)    0   0  |    0   0  |   73.93  145 |   74.15  143 |   73.97  145 |   73.72  144  SUMMIT
 145  Boston College          =  73.77    6   5   73.07( 157)    0   0  |    1   2  |   74.03  144 |   72.60  158 |   74.80  139 |   73.24  151  ACC
 146  Lehigh                  =  73.58    4   6   79.37(  42)    0   2  |    0   2  |   73.84  146 |   73.47  146 |   72.65  155 |   72.57  158  PATRIOT
 147  Pepperdine              =  73.58    4   4   72.36( 172)    0   0  |    0   0  |   73.61  147 |   73.54  145 |   73.49  146 |   73.23  152  WCC
 148  George Washington       =  73.34    4   5   73.76( 139)    0   0  |    0   1  |   73.44  148 |   73.39  148 |   72.82  151 |   72.25  163  A10
 149  Youngstown State        =  73.25    3   4   70.39( 220)    0   0  |    0   1  |   73.29  149 |   73.42  147 |   72.74  152 |   69.50  193  HORIZON
 150  Idaho State             =  73.18    6   4   70.01( 229)    0   0  |    0   1  |   73.19  151 |   73.20  150 |   73.15  149 |   73.47  146  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 151  Binghamton              =  73.09    7   4   74.45( 127)    0   0  |    0   0  |   73.08  153 |   73.07  152 |   73.18  147 |   76.39  118  AM. EAST
 152  Towson                  =  73.04    4   4   77.41(  66)    0   2  |    0   3  |   73.19  150 |   73.14  151 |   72.23  161 |   71.11  173  CAA
 153  Drexel                  =  73.03    5   4   72.65( 168)    0   0  |    0   1  |   72.91  157 |   73.24  149 |   73.16  148 |   72.80  156  CAA
 154  Eastern Washington      =  72.92    3   4   75.49( 104)    0   0  |    0   0  |   73.17  152 |   72.60  157 |   72.46  159 |   70.12  187  BIG SKY
 155  UMBC                    =  72.89    5   5   67.45( 268)    0   0  |    0   0  |   73.02  154 |   72.81  154 |   72.50  157 |   68.11  211  AM. EAST
 156  Dayton                  =  72.85    5   4   74.13( 132)    0   0  |    0   1  |   72.91  156 |   72.80  155 |   72.67  154 |   73.87  141  A10
 157  App State               =  72.80    5   3   71.88( 190)    0   0  |    0   0  |   72.91  158 |   72.90  153 |   72.15  164 |   73.89  140  SUN BELT
 158  Stony Brook             =  72.70    5   2   70.05( 227)    0   0  |    0   1  |   72.83  159 |   72.62  156 |   72.28  160 |   73.31  150  CAA
 159  Sacramento State        =  72.67    5   3   65.61( 312)    0   0  |    0   0  |   73.01  155 |   72.14  164 |   72.22  162 |   70.17  185  BIG WEST
 160  VCU                     =  72.63    6   4   66.90( 289)    0   1  |    0   2  |   72.82  160 |   72.44  159 |   72.16  163 |   70.96  175  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 161  Boise State             =  72.43    4   5   69.61( 237)    0   0  |    0   0  |   72.38  161 |   72.26  161 |   72.92  150 |   70.54  178  PAC-12
 162  Howard                  =  72.29    4   7   74.12( 133)    0   0  |    0   1  |   72.29  162 |   72.39  160 |   72.12  166 |   69.13  195  MEAC
 163  Chattanooga             =  72.20    5   3   64.81( 322)    0   0  |    0   0  |   72.15  164 |   72.07  165 |   72.70  153 |   68.96  198  SOCON
 164  Ohio                    =  72.14    3   3   74.54( 124)    0   0  |    0   1  |   72.16  163 |   72.20  162 |   71.99  169 |   73.34  149  MAC
 165  Duquesne                =  71.85    8   1   64.98( 316)    0   1  |    0   1  |   71.97  165 |   71.13  179 |   72.63  156 |   77.36  108  A10
 166  Austin Peay             =  71.78    3   3   65.93( 305)    0   0  |    0   0  |   71.78  166 |   71.83  166 |   71.66  173 |   68.80  200  UAC
 167  Northern Iowa           =  71.74    1   7   83.27(  16)    0   1  |    0   3  |   71.66  169 |   71.77  168 |   72.04  167 |   70.03  190  MVC
 168  Radford                 =  71.74    5   3   74.52( 125)    0   1  |    0   2  |   71.76  167 |   71.80  167 |   71.53  176 |   75.66  125  BIG SOUTH
 169  Southern Utah           =  71.71    3   4   72.62( 169)    0   0  |    0   0  |   71.67  168 |   72.15  163 |   71.07  180 |   68.38  209  BIG SKY
 170  Central Arkansas        =  71.61    2   5   75.09( 116)    0   1  |    0   1  |   71.49  171 |   71.66  169 |   72.01  168 |   68.50  206  UAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 171  La Salle                =  71.47    3   5   79.10(  46)    0   0  |    1   1  |   71.55  170 |   71.34  172 |   71.35  177 |   73.78  142  A10
 172  Troy                    =  71.43    3   5   73.74( 140)    0   1  |    0   2  |   71.30  173 |   71.48  170 |   71.92  170 |   73.78  143  SUN BELT
 173  Charleston              =  71.40    4   2   70.86( 212)    0   1  |    0   2  |   71.26  174 |   71.15  178 |   72.48  158 |   80.09   91  CAA
 174  New Mexico              =  71.39    2   6   75.62(  98)    0   0  |    0   2  |   71.35  172 |   71.38  171 |   71.57  175 |   70.11  188  MOUNTAIN WEST
 175  Providence              =  71.26    3   8   74.49( 126)    0   1  |    0   2  |   71.25  175 |   71.10  180 |   71.64  174 |   67.06  219  BIG EAST
 176  Hawai'i                 =  71.24    2   7   80.04(  37)    0   0  |    0   3  |   71.16  180 |   71.16  177 |   71.76  171 |   72.03  165  MOUNTAIN WEST
 177  Furman                  =  71.23    5   4   68.23( 253)    0   0  |    0   0  |   71.22  178 |   71.02  181 |   71.68  172 |   68.44  208  SOCON
 178  Maine                   =  71.23    5   5   74.88( 118)    0   2  |    0   3  |   71.21  179 |   71.23  175 |   71.33  178 |   74.03  139  AM. EAST
 179  New Mexico State        =  71.15    6   4   67.82( 263)    0   0  |    0   0  |   71.24  176 |   71.27  173 |   70.56  183 |   67.49  216  CUSA
 180  East Tennessee State    =  71.12    7   3   66.33( 296)    0   1  |    0   2  |   71.24  177 |   71.26  174 |   70.36  184 |   72.30  162  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 181  San Diego               =  70.85    6   4   69.89( 232)    0   0  |    0   1  |   70.99  181 |   71.02  182 |   69.95  188 |   70.41  182  WCC
 182  Saint Louis             =  70.81    7   4   67.02( 284)    0   0  |    0   0  |   70.66  182 |   71.18  176 |   70.73  182 |   70.56  177  A10
 183  Georgia Southern        =  70.60    2   6   65.82( 309)    0   0  |    0   0  |   70.26  185 |   70.54  183 |   72.12  165 |   66.39  224  SUN BELT
 184  Utah Valley             =  70.34    3   4   75.54( 101)    0   0  |    0   1  |   70.41  183 |   70.28  184 |   70.19  185 |   70.31  184  BIG WEST
 185  Vermont                 =  70.34    5   4   69.84( 233)    0   0  |    0   1  |   70.32  184 |   70.11  185 |   70.86  181 |   75.10  130  AM. EAST
 186  Arkansas State          =  70.26    2   7   71.38( 202)    0   0  |    0   0  |   70.10  186 |   70.06  186 |   71.32  179 |   68.07  212  SUN BELT
 187  Eastern Kentucky        =  70.02    5   3   64.96( 318)    0   1  |    0   1  |   70.01  187 |   70.02  187 |   70.08  186 |   73.45  147  UAC
 188  Holy Cross              =  69.95    4   5   75.17( 114)    0   0  |    0   0  |   69.99  189 |   69.87  189 |   69.92  189 |   71.76  168  PATRIOT
 189  Air Force               =  69.94    3   6   70.36( 221)    0   0  |    0   0  |   69.99  188 |   69.94  188 |   69.74  190 |   66.09  227  MOUNTAIN WEST
 190  Bradley                 =  69.63    5   5   70.05( 228)    0   0  |    0   2  |   69.64  191 |   69.64  190 |   69.55  192 |   71.08  174  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 191  Fairleigh Dickinson     =  69.59    5   5   72.90( 160)    0   4  |    0   4  |   69.90  190 |   69.08  196 |   69.24  194 |   72.74  157  NEC
 192  Charlotte               =  69.45    3   6   74.07( 134)    0   0  |    0   0  |   69.34  192 |   69.41  191 |   69.97  187 |   70.13  186  AMERICAN
 193  Sam Houston             =  69.31    3   3   75.39( 107)    0   0  |    0   1  |   69.27  193 |   69.26  192 |   69.57  191 |   72.81  155  CUSA
 194  Navy                    =  69.24    5   5   73.26( 151)    0   1  |    0   1  |   69.24  194 |   69.21  193 |   69.30  193 |   73.40  148  PATRIOT
 195  Robert Morris           =  69.15    5   5   70.60( 216)    0   0  |    0   1  |   69.13  196 |   69.18  194 |   69.18  195 |   69.62  192  HORIZON
 196  Pacific                 =  69.06    3   5   75.19( 112)    0   1  |    0   1  |   69.15  195 |   68.98  197 |   68.82  200 |   70.07  189  WCC
 197  William & Mary          =  68.89    5   2   66.98( 286)    0   0  |    0   1  |   68.88  197 |   68.90  198 |   68.94  198 |   73.10  153  CAA
 198  Southern Illinois       =  68.73    6   3   64.91( 319)    0   0  |    0   1  |   68.80  198 |   68.64  200 |   68.64  202 |   68.94  199  MVC
 199  Western Illinois        =  68.31    4   3   64.71( 324)    0   1  |    0   1  |   67.98  203 |   68.66  199 |   69.08  196 |   71.52  170  OVC
 200  Eastern Michigan        =  68.26    1   7   80.48(  35)    0   2  |    0   3  |   68.20  199 |   68.19  202 |   68.64  201 |   64.93  245  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 201  Old Dominion            =  68.25    3   6   72.90( 161)    0   0  |    0   2  |   68.12  200 |   68.18  203 |   68.95  197 |   70.42  181  SUN BELT
 202  Bryant                  =  68.20    6   1   61.04( 352)    0   0  |    0   0  |   67.91  204 |   69.17  195 |   67.65  207 |   71.82  167  AM. EAST
 203  Longwood                =  68.07    3   4   73.53( 145)    0   0  |    0   0  |   68.07  201 |   68.08  204 |   68.11  203 |   70.40  183  BIG SOUTH
 204  Penn State              =  68.02    1   9   81.57(  29)    0   2  |    0   3  |   67.89  205 |   67.83  206 |   68.92  199 |   69.41  194  BIG TEN
 205  North Florida           =  67.93    5   4   71.39( 201)    0   0  |    0   0  |   67.99  202 |   68.25  201 |   67.07  212 |   68.59  203  ATLANTIC SUN
 206  Montana                 =  67.87    2   4   78.63(  50)    0   0  |    0   1  |   67.87  206 |   67.87  205 |   67.84  205 |   65.52  229  BIG SKY
 207  Western Kentucky        =  67.68    4   3   67.15( 278)    0   1  |    0   1  |   67.73  209 |   67.80  207 |   67.24  211 |   66.29  225  CUSA
 208  Florida Atlantic        =  67.62    4   5   72.16( 181)    0   1  |    0   2  |   67.76  208 |   67.68  208 |   66.90  213 |   67.85  214  AMERICAN
 209  UT Arlington            =  67.50    3   4   66.85( 290)    0   1  |    0   1  |   67.79  207 |   66.71  218 |   67.70  206 |   65.35  239  UAC
 210  UNC Wilmington          =  67.31    4   2   62.56( 341)    0   0  |    0   0  |   67.43  210 |   67.35  209 |   66.72  218 |   63.66  256  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 211  Delaware                =  67.12    3   6   73.94( 135)    0   0  |    0   3  |   67.04  212 |   67.20  210 |   67.28  210 |   63.02  266  CUSA
 212  Purdue Fort Wayne       =  67.11    4   5   67.42( 269)    0   0  |    0   0  |   67.02  213 |   67.03  212 |   67.63  208 |   67.47  217  HORIZON
 213  East Texas A&M          =  67.09    3   5   73.52( 146)    0   1  |    0   1  |   67.17  211 |   67.17  211 |   66.58  219 |   64.70  247  SOUTHLAND
 214  Brown                   =  66.95    5   6   67.14( 281)    0   0  |    0   1  |   66.80  214 |   66.79  215 |   67.90  204 |   67.57  215  IVY
 215  North Alabama           =  66.81    4   3   73.93( 136)    0   1  |    0   3  |   66.78  215 |   66.92  213 |   66.78  215 |   71.86  166  UAC
 216  Cleveland State         =  66.78    5   4   65.50( 315)    0   0  |    0   0  |   66.64  218 |   66.78  216 |   67.35  209 |   69.09  196  HORIZON
 217  Drake                   =  66.76    3   7   73.73( 141)    0   1  |    0   2  |   66.70  217 |   66.91  214 |   66.75  217 |   65.21  241  MVC
 218  Iona                    =  66.58    5   5   66.93( 287)    0   1  |    0   1  |   66.61  219 |   66.74  217 |   66.14  220 |   64.79  246  METRO
 219  Western Michigan        =  66.53    3   4   70.56( 217)    0   0  |    0   1  |   66.71  216 |   65.99  221 |   66.76  216 |   65.38  235  MAC
 220  Bowling Green           =  66.26    3   5   68.08( 256)    0   0  |    0   0  |   66.40  220 |   66.06  219 |   65.99  222 |   65.72  228  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 221  Stephen F. Austin       =  65.85    2   4   72.97( 158)    0   0  |    0   0  |   65.87  221 |   65.27  228 |   66.84  214 |   68.51  205  SOUTHLAND
 222  St. Bonaventure         =  65.84    5   3   64.44( 329)    0   0  |    0   0  |   65.78  223 |   65.88  222 |   66.01  221 |   67.98  213  A10
 223  Milwaukee               =  65.74    3   8   72.74( 165)    0   0  |    0   1  |   65.82  222 |   65.83  223 |   65.24  233 |   62.29  276  HORIZON
 224  Siena                   =  65.65    6   5   65.51( 314)    0   0  |    0   1  |   65.71  224 |   65.74  224 |   65.25  232 |   66.90  220  METRO
 225  UAB                     =  65.60    2   5   70.61( 215)    0   0  |    0   1  |   65.47  226 |   66.03  220 |   65.41  230 |   65.37  236  AMERICAN
 226  Oakland                 =  65.48    4   4   75.60(  99)    0   1  |    0   2  |   65.50  225 |   65.47  227 |   65.44  229 |   69.06  197  HORIZON
 227  Nicholls                =  65.41    3   5   67.07( 283)    0   0  |    0   2  |   65.40  228 |   65.53  225 |   65.21  234 |   61.98  279  SOUTHLAND
 228  Akron                   =  65.38    3   7   78.53(  52)    0   2  |    0   3  |   65.45  227 |   65.51  226 |   64.85  236 |   63.93  254  MAC
 229  Florida International   =  65.15    2   5   66.08( 302)    0   0  |    0   1  |   65.07  229 |   65.05  231 |   65.71  223 |   63.52  258  CUSA
 230  Tarleton State          =  65.01    2   4   71.96( 187)    0   2  |    0   2  |   65.02  230 |   65.10  230 |   64.78  237 |   64.53  248  UAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 231  Lamar                   =  64.83    2   6   74.71( 121)    0   0  |    0   0  |   64.63  232 |   64.88  233 |   65.61  226 |   65.49  230  SOUTHLAND
 232  McNeese                 =  64.82    2   7   74.30( 128)    0   1  |    0   1  |   64.69  231 |   64.64  234 |   65.67  225 |   68.33  210  SOUTHLAND
 233  Lindenwood              =  64.65    1   9   72.19( 178)    0   1  |    0   1  |   64.32  236 |   64.99  232 |   65.45  228 |   62.61  271  OVC
 234  Southern                =  64.59    0   9   95.21(   2)    0   4  |    0   6  |   64.23  241 |   65.10  229 |   65.17  235 |   65.13  242  SWAC
 235  Loyola Chicago          =  64.56    3   7   73.27( 150)    0   0  |    0   1  |   64.42  235 |   64.47  235 |   65.30  231 |   65.29  240  A10
 236  Cal State Fullerton     =  64.49    4   3   68.30( 251)    0   0  |    0   0  |   64.31  238 |   64.26  240 |   65.71  224 |   69.62  191  BIG WEST
 237  UAlbany                 =  64.47    7   2   62.48( 342)    0   0  |    0   1  |   64.31  237 |   64.32  239 |   65.45  227 |   74.79  135  AM. EAST
 238  Loyola Maryland         =  64.47    3   4   64.66( 326)    0   0  |    0   0  |   64.43  234 |   64.43  236 |   64.72  238 |   62.35  274  PATRIOT
 239  Kansas City             =  64.46    2   7   75.96(  92)    0   1  |    0   1  |   64.62  233 |   64.35  237 |   64.00  247 |   62.44  273  SUMMIT
 240  NJIT                    =  64.33    7   3   60.22( 354)    0   0  |    0   0  |   64.27  239 |   64.34  238 |   64.62  239 |   68.61  202  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 241  North Carolina A&T      =  64.13    1   6   76.99(  73)    0   1  |    0   1  |   64.24  240 |   64.09  243 |   63.71  250 |   62.83  269  CAA
 242  Detroit Mercy           =  64.10    5   5   66.34( 295)    0   2  |    0   2  |   64.21  242 |   64.18  241 |   63.47  252 |   63.15  264  HORIZON
 243  Nevada                  =  64.09    1   8   73.73( 142)    0   0  |    0   0  |   64.05  244 |   63.96  247 |   64.52  241 |   61.70  283  MOUNTAIN WEST
 244  Hofstra                 =  64.06    3   4   70.19( 224)    0   0  |    0   0  |   64.05  243 |   64.09  242 |   64.02  246 |   65.35  238  CAA
 245  IU Indianapolis         =  64.05    3   5   66.83( 291)    0   0  |    0   0  |   64.01  245 |   64.05  244 |   64.22  244 |   63.41  259  HORIZON
 246  Weber State             =  63.99    3   4   63.45( 336)    0   0  |    0   0  |   63.89  247 |   64.00  246 |   64.42  242 |   62.64  270  BIG SKY
 247  Bucknell                =  63.93    3   7   66.18( 299)    0   0  |    0   0  |   63.81  248 |   64.00  245 |   64.35  243 |   59.53  299  PATRIOT
 248  Indiana State           =  63.83    6   4   63.06( 338)    0   0  |    0   0  |   63.92  246 |   63.82  249 |   63.52  251 |   65.47  231  MVC
 249  East Carolina           =  63.66    3   6   70.18( 225)    0   0  |    0   1  |   63.46  250 |   63.63  252 |   64.59  240 |   66.40  223  AMERICAN
 250  UTEP                    =  63.51    5   4   64.58( 328)    0   0  |    0   0  |   63.55  249 |   63.54  253 |   63.28  253 |   65.37  237  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 251  Tennessee Tech          =  63.45    4   5   68.57( 249)    0   0  |    0   1  |   63.19  252 |   63.72  250 |   64.09  245 |   67.25  218  SOCON
 252  Oral Roberts            =  63.27    1   8   87.44(   4)    0   3  |    0   4  |   63.09  254 |   63.40  255 |   63.82  249 |   63.23  262  SUMMIT
 253  Kent State              =  63.22    1   7   73.56( 144)    0   1  |    0   2  |   63.00  255 |   63.40  254 |   63.84  248 |   65.10  243  MAC
 254  Seattle U               =  63.18    4   5   66.39( 294)    0   1  |    0   1  |   63.17  253 |   63.63  251 |   62.40  265 |   60.52  291  WCC
 255  Sacred Heart            =  63.18    1   8   71.43( 199)    0   1  |    0   2  |   63.28  251 |   62.93  258 |   63.21  254 |   53.74  337  METRO
 256  Yale                    =  62.93    4   4   64.43( 330)    0   0  |    0   0  |   62.97  256 |   62.95  256 |   62.72  261 |   63.20  263  IVY
 257  Wichita State           =  62.86    3   6   71.13( 208)    0   1  |    0   1  |   62.82  257 |   62.95  257 |   62.91  260 |   64.01  253  AMERICAN
 258  Cal State Northridge    =  62.85    3   4   71.53( 197)    0   0  |    0   0  |   62.78  258 |   62.82  260 |   63.19  256 |   65.43  233  BIG WEST
 259  Incarnate Word          =  62.74    3   5   73.23( 152)    0   0  |    0   0  |   62.74  259 |   62.59  261 |   63.01  259 |   66.90  221  SOUTHLAND
 260  Louisiana               =  62.65    4   5   65.73( 310)    0   0  |    0   0  |   62.73  260 |   62.82  259 |   61.97  272 |   61.16  287  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 261  New Hampshire           =  62.47    5   4   58.42( 359)    0   0  |    0   0  |   62.61  261 |   62.21  263 |   62.35  269 |   60.92  288  AM. EAST
 262  Wyoming                 =  62.47    3   6   76.75(  78)    0   0  |    0   2  |   62.37  262 |   62.29  262 |   63.20  255 |   68.73  201  MOUNTAIN WEST
 263  Stetson                 =  62.28    2   7   75.79(  95)    0   1  |    0   3  |   62.16  264 |   62.07  269 |   63.17  257 |   63.77  255  ATLANTIC SUN
 264  Samford                 =  62.22    2   6   78.01(  61)    0   0  |    0   2  |   62.22  263 |   62.14  265 |   62.40  267 |   63.62  257  SOCON
 265  Hampton                 =  62.15    1   6   73.33( 149)    0   0  |    0   0  |   61.53  273 |   63.91  248 |   61.57  276 |   58.21  307  CAA
 266  UL Monroe               =  62.14    1   8   71.25( 206)    0   0  |    0   2  |   61.95  267 |   62.11  266 |   63.02  258 |   60.42  293  SUN BELT
 267  UT Rio Grande Valley    =  62.08    1   8   76.11(  87)    0   0  |    0   0  |   61.98  266 |   62.16  264 |   62.40  266 |   61.45  285  SOUTHLAND
 268  San José State          =  62.04    4   5   72.74( 166)    0   2  |    0   3  |   62.12  265 |   62.10  268 |   61.61  275 |   64.42  249  MOUNTAIN WEST
 269  Quinnipiac              =  61.93    2   7   67.68( 265)    0   0  |    0   1  |   61.70  270 |   62.06  270 |   62.63  263 |   64.31  252  METRO
 270  Norfolk State           =  61.84    3   4   76.07(  90)    0   1  |    0   2  |   61.63  272 |   62.11  267 |   62.27  271 |   71.32  172  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 271  Jackson State           =  61.75    1   5   77.25(  69)    0   0  |    0   1  |   61.74  268 |   61.77  272 |   61.77  273 |   59.53  298  SWAC
 272  Northeastern            =  61.64    3   5   64.01( 334)    0   0  |    0   0  |   61.71  269 |   61.65  275 |   61.34  278 |   59.36  300  CAA
 273  Utah State              =  61.62    2   8   79.24(  44)    0   2  |    0   3  |   61.50  274 |   61.84  271 |   61.76  274 |   62.22  278  PAC-12
 274  Western Carolina        =  61.55    6   2   56.37( 361)    0   0  |    0   0  |   61.63  271 |   61.68  274 |   60.97  283 |   60.31  294  SOCON
 275  Wofford                 =  61.54    4   5   69.27( 242)    0   0  |    0   1  |   61.38  276 |   61.46  276 |   62.36  268 |   65.46  232  SOCON
 276  Alabama A&M             =  61.44    2   5   80.14(  36)    0   1  |    0   3  |   61.29  278 |   61.30  278 |   62.33  270 |   65.41  234  SWAC
 277  West Georgia            =  61.37    6   2   55.16( 362)    0   0  |    0   1  |   61.27  279 |   61.02  284 |   62.50  264 |   66.81  222  UAC
 278  Little Rock             =  61.31    2   7   74.55( 123)    0   1  |    0   1  |   61.08  280 |   61.75  273 |   61.45  277 |   64.36  250  UAC
 279  Northern Arizona        =  61.28    0   7   83.96(  14)    0   1  |    0   2  |   61.43  275 |   61.37  277 |   60.47  289 |   60.43  292  BIG SKY
 280  SIU Edwardsville        =  61.27    3   5   68.06( 257)    0   0  |    0   0  |   61.31  277 |   61.28  279 |   61.07  282 |   63.40  260  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 281  Central Michigan        =  61.10    2   7   83.06(  21)    0   3  |    0   4  |   60.82  285 |   60.90  286 |   62.70  262 |   70.53  179  MAC
 282  Morehead State          =  60.98    0  10   71.39( 200)    0   2  |    0   2  |   60.97  283 |   61.10  282 |   60.77  286 |   55.10  329  OVC
 283  Marist                  =  60.97    2   8   68.05( 259)    0   0  |    0   0  |   61.03  282 |   60.99  285 |   60.65  288 |   58.38  305  METRO
 284  Omaha                   =  60.89    3   6   72.04( 186)    0   1  |    0   1  |   61.06  281 |   61.11  281 |   59.78  296 |   59.03  303  SUMMIT
 285  Mercer                  =  60.85    6   2   58.92( 357)    0   0  |    0   1  |   60.68  287 |   61.04  283 |   61.20  280 |   68.44  207  SOCON
 286  Dartmouth               =  60.75    4   3   61.07( 351)    0   0  |    0   0  |   60.89  284 |   60.86  287 |   59.93  295 |   61.36  286  IVY
 287  Canisius                =  60.60    4   6   67.39( 271)    0   0  |    0   1  |   60.76  286 |   60.56  289 |   59.95  294 |   59.81  296  METRO
 288  South Alabama           =  60.56    3   7   69.24( 244)    0   1  |    0   1  |   60.16  289 |   61.13  280 |   61.23  279 |   64.35  251  SUN BELT
 289  Denver                  =  60.40    1   7   77.51(  65)    0   1  |    0   2  |   60.24  288 |   60.36  290 |   61.15  281 |   59.94  295  WCC
 290  Jacksonville State      =  60.36    1   5   67.50( 267)    0   0  |    0   0  |   60.06  291 |   60.86  288 |   60.74  287 |   63.06  265  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 291  Saint Mary's            =  60.26    1   8   72.83( 162)    0   0  |    0   0  |   60.14  290 |   60.22  291 |   60.89  285 |   62.99  267  WCC
 292  Fordham                 =  59.93    4   5   61.24( 350)    0   1  |    0   1  |   59.85  292 |   60.00  292 |   60.15  293 |   61.67  284  A10
 293  UC Riverside            =  59.80    0   7   73.89( 137)    0   0  |    0   0  |   59.60  296 |   59.64  296 |   60.93  284 |   59.15  301  BIG WEST
 294  UNC Greensboro          =  59.73    3   5   64.07( 331)    0   0  |    0   2  |   59.67  294 |   59.65  295 |   60.17  292 |   59.69  297  SOCON
 295  Northern Illinois       =  59.70    3   6   65.54( 313)    0   0  |    0   0  |   59.71  293 |   59.78  293 |   59.48  298 |   60.59  290  HORIZON
 296  Southeast Missouri Stat =  59.45    2   9   77.01(  72)    0   2  |    0   2  |   59.64  295 |   58.51  308 |   60.35  290 |   63.33  261  OVC
 297  Campbell                =  59.44    2   8   69.34( 241)    0   0  |    0   1  |   59.28  298 |   59.35  297 |   60.26  291 |   61.97  280  CAA
 298  Cal State Bakersfield   =  59.29    1   6   76.95(  74)    0   1  |    0   2  |   59.37  297 |   59.14  301 |   59.23  302 |   58.94  304  BIG WEST
 299  Grambling               =  59.19    1   8   76.43(  83)    0   0  |    0   2  |   59.20  299 |   59.10  302 |   59.36  301 |   58.07  308  SWAC
 300  Wright State            =  59.18    1   7   69.50( 238)    0   1  |    0   1  |   59.15  300 |   59.15  299 |   59.39  300 |   57.88  311  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 301  Cornell                 =  59.15    5   5   61.47( 347)    0   1  |    0   2  |   59.05  302 |   59.17  298 |   59.55  297 |   62.30  275  IVY
 302  Buffalo                 =  59.07    4   6   67.35( 273)    0   0  |    0   1  |   58.97  305 |   59.75  294 |   58.23  311 |   61.95  281  MAC
 303  South Carolina Upstate  =  59.01    5   3   61.86( 346)    0   0  |    0   1  |   59.13  301 |   58.99  305 |   58.56  308 |   62.56  272  BIG SOUTH
 304  Portland State          =  58.95    0  10   75.22( 111)    0   0  |    0   0  |   59.04  303 |   59.04  303 |   58.35  309 |   54.00  335  BIG SKY
 305  Bethune-Cookman         =  58.94    3   4   63.52( 335)    0   0  |    0   1  |   59.03  304 |   59.14  300 |   58.18  313 |   56.56  315  SWAC
 306  Winthrop                =  58.89    2   6   67.40( 270)    0   0  |    0   1  |   58.86  306 |   59.03  304 |   58.76  306 |   55.90  323  BIG SOUTH
 307  Lipscomb                =  58.69    1   7   78.31(  56)    0   1  |    0   2  |   58.49  307 |   58.74  307 |   59.42  299 |   59.06  302  ATLANTIC SUN
 308  Northwestern State      =  58.58    2   6   85.32(   8)    0   3  |    0   3  |   58.44  308 |   58.91  306 |   58.60  307 |   66.13  226  SOUTHLAND
 309  American University     =  58.49    1   7   67.35( 272)    0   0  |    0   0  |   58.42  309 |   58.50  309 |   58.79  305 |   54.09  332  PATRIOT
 310  Eastern Illinois        =  58.28    1  10   79.37(  43)    0   1  |    0   2  |   58.38  310 |   58.45  310 |   57.49  317 |   55.84  325  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 311  UT Martin               =  58.17    2   7   78.35(  55)    0   0  |    0   3  |   58.06  312 |   58.08  313 |   58.81  304 |   64.94  244  OVC
 312  Rider                   =  58.03    3   5   62.43( 344)    0   0  |    0   0  |   58.19  311 |   57.49  317 |   58.29  310 |   56.70  313  METRO
 313  Kennesaw State          =  57.98    2   5   69.13( 245)    0   0  |    0   1  |   57.52  315 |   58.41  311 |   59.17  303 |   62.94  268  CUSA
 314  Long Island University  =  57.93    2   7   71.63( 196)    0   0  |    0   0  |   57.87  313 |   58.12  312 |   57.85  314 |   57.63  312  NEC
 315  Mercyhurst              =  57.71    2   7   64.05( 333)    0   1  |    0   1  |   57.76  314 |   57.84  314 |   57.26  319 |   53.23  340  NEC
 316  Utah Tech               =  57.52    1   6   72.23( 177)    0   0  |    0   0  |   57.50  316 |   57.44  318 |   57.78  315 |   60.66  289  BIG SKY
 317  Northern Kentucky       =  57.34    1   8   75.39( 108)    0   2  |    0   2  |   57.13  317 |   57.67  315 |   57.61  316 |   61.83  282  HORIZON
 318  Maryland Eastern Shore  =  57.34    1  10   82.40(  24)    0   0  |    0   4  |   57.06  318 |   57.51  316 |   58.21  312 |   62.26  277  MEAC
 319  Georgia State           =  56.83    0   9   72.78( 163)    0   2  |    0   2  |   56.71  320 |   56.76  320 |   57.43  318 |   55.56  327  SUN BELT
 320  Valparaiso              =  56.77    1   8   69.78( 234)    0   1  |    0   1  |   56.77  319 |   56.85  319 |   56.64  320 |   51.67  345  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 321  Texas A&M-Corpus Christ =  55.87    2   4   72.32( 174)    0   1  |    0   1  |   55.68  323 |   56.46  321 |   55.64  323 |   56.06  321  SOUTHLAND
 322  Arkansas-Pine Bluff     =  55.82    1   8   78.37(  53)    0   0  |    0   1  |   55.99  321 |   55.74  323 |   55.24  327 |   56.26  318  SWAC
 323  Alabama State           =  55.75    0   6   74.65( 122)    0   0  |    0   1  |   55.63  324 |   55.71  324 |   56.31  321 |   55.54  328  SWAC
 324  Coppin State            =  55.71    1   9   77.90(  62)    0   2  |    0   3  |   55.82  322 |   55.71  325 |   55.25  326 |   58.02  309  MEAC
 325  New Haven               =  55.35    2   7   64.90( 320)    0   1  |    0   1  |   55.39  325 |   55.37  326 |   55.12  328 |   52.04  342  NEC
 326  Boston University       =  55.25    1   8   63.35( 337)    0   0  |    0   0  |   55.17  326 |   55.23  327 |   55.61  324 |   54.01  333  PATRIOT
 327  Manhattan               =  55.13    2   7   62.47( 343)    0   0  |    0   0  |   55.00  328 |   55.83  322 |   54.38  333 |   56.48  316  METRO
 328  Lafayette               =  54.78    1   8   62.15( 345)    0   0  |    0   2  |   55.05  327 |   54.18  332 |   54.76  332 |   51.87  344  PATRIOT
 329  Houston Christian       =  54.76    0   9   78.13(  59)    0   0  |    0   0  |   54.65  329 |   54.64  330 |   55.48  325 |   53.58  339  SOUTHLAND
 330  SE Louisiana            =  54.63    2   6   79.44(  40)    0   3  |    0   3  |   54.50  330 |   54.72  329 |   55.01  329 |   56.10  320  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 331  Merrimack               =  54.45    0   8   72.24( 176)    0   0  |    0   1  |   54.22  331 |   54.13  333 |   56.00  322 |   56.68  314  METRO
 332  Evansville              =  54.40    1   9   68.18( 254)    0   1  |    0   1  |   54.14  332 |   54.75  328 |   54.87  331 |   56.01  322  MVC
 333  UMass Lowell            =  54.26    5   4   54.82( 363)    0   0  |    0   0  |   54.01  333 |   54.49  331 |   54.95  330 |   56.33  317  AM. EAST
 334  Cal Poly                =  53.64    1   5   76.86(  76)    0   2  |    0   2  |   53.76  334 |   53.61  334 |   53.18  336 |   55.89  324  BIG WEST
 335  Florida A&M             =  53.40    0   7   73.18( 154)    0   0  |    0   1  |   53.10  336 |   53.56  335 |   54.38  334 |   49.73  354  SWAC
 336  Tennessee State         =  52.89    2   7   71.92( 189)    0   2  |    0   3  |   53.31  335 |   52.09  341 |   52.59  338 |   54.80  331  OVC
 337  Queens University       =  52.84    2   6   64.58( 327)    0   1  |    0   2  |   52.78  337 |   53.32  336 |   52.22  342 |   54.93  330  ATLANTIC SUN
 338  North Dakota            =  52.65    2   4   66.01( 303)    0   0  |    0   0  |   52.57  339 |   52.64  339 |   53.04  337 |   57.89  310  SUMMIT
 339  Colgate                 =  52.58    2   4   60.39( 353)    0   0  |    0   0  |   52.30  341 |   52.75  338 |   53.46  335 |   56.18  319  PATRIOT
 340  Saint Peter's           =  52.58    1   7   76.09(  89)    0   0  |    0   1  |   52.52  340 |   52.83  337 |   52.36  340 |   52.52  341  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 341  Long Beach State        =  52.55    0   7   77.34(  68)    0   0  |    0   1  |   52.59  338 |   52.45  340 |   52.57  339 |   54.00  334  BIG WEST
 342  Morgan State            =  51.75    0  10   86.83(   6)    0   3  |    0   4  |   51.79  342 |   51.43  343 |   52.17  343 |   51.27  349  MEAC
 343  West Florida            =  51.70    1   7   66.98( 285)    0   0  |    0   0  |   51.68  343 |   51.65  342 |   51.82  345 |   51.93  343  ATLANTIC SUN
 344  Le Moyne                =  51.33    2   7   68.35( 250)    0   1  |    0   2  |   51.43  344 |   50.62  345 |   52.22  341 |   51.63  347  NEC
 345  Alcorn State            =  50.85    0   5   83.69(  15)    0   1  |    0   2  |   50.75  345 |   50.73  344 |   51.52  346 |   55.71  326  SWAC
 346  Stonehill               =  50.23    1   8   70.18( 226)    0   1  |    0   1  |   50.40  346 |   49.61  349 |   50.66  347 |   53.70  338  NEC
 347  Gardner-Webb            =  50.20    0   9   65.87( 307)    0   0  |    0   2  |   50.13  347 |   50.25  346 |   50.45  348 |   48.06  357  BIG SOUTH
 348  Mount St. Mary's        =  50.13    1   8   73.39( 148)    0   1  |    0   2  |   49.82  348 |   49.85  348 |   52.02  344 |   58.37  306  METRO
 349  UNC Asheville           =  49.43    1   7   62.86( 339)    0   0  |    0   1  |   49.49  349 |   49.46  350 |   49.14  351 |   50.77  351  BIG SOUTH
 350  Central Connecticut     =  49.04    3   8   64.98( 317)    0   0  |    0   0  |   49.24  350 |   48.51  351 |   49.16  350 |   51.28  348  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 351  Delaware State          =  48.80    1   7   73.49( 147)    0   0  |    0   0  |   48.24  352 |   50.08  347 |   48.83  352 |   53.78  336  MEAC
 352  North Carolina Central  =  48.53    0  10   75.15( 115)    0   0  |    0   2  |   48.43  351 |   48.39  352 |   49.25  349 |   50.78  350  MEAC
 353  Presbyterian            =  47.27    0   8   69.05( 246)    0   0  |    0   0  |   47.37  353 |   47.33  353 |   46.78  354 |   40.68  362  BIG SOUTH
 354  Texas Southern          =  46.71    0  10   84.15(  13)    0   2  |    0   2  |   46.34  355 |   47.07  354 |   47.63  353 |   51.63  346  SWAC
 355  South Carolina State    =  46.26    3   6   57.76( 360)    0   0  |    0   0  |   46.48  354 |   45.58  355 |   46.55  355 |   50.00  353  MEAC
 356  Bellarmine              =  44.01    0   7   81.52(  30)    0   2  |    0   2  |   44.09  356 |   43.53  357 |   44.56  356 |   39.96  363  ATLANTIC SUN
 357  Charleston Southern     =  43.79    1  11   68.03( 260)    0   0  |    0   0  |   43.61  357 |   44.26  356 |   43.71  357 |   50.42  352  BIG SOUTH
 358  Chicago State           =  41.54    1   9   70.54( 218)    0   1  |    0   1  |   41.37  358 |   41.89  359 |   41.59  361 |   49.42  355  NEC
 359  LSU New Orleans         =  41.29    0   9   73.58( 143)    0   0  |    0   1  |   40.62  360 |   42.23  358 |   42.44  358 |   45.41  358  SOUTHLAND
 360  Prairie View A&M        =  41.00    0   4   77.20(  71)    0   1  |    0   1  |   40.87  359 |   40.79  362 |   41.98  360 |   43.32  361  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 07
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.68]                                               [  3.66]       [  3.68]       [  3.73]       [  3.25]
 361  Niagara                 =  40.79    1   9   64.06( 332)    0   1  |    0   1  |   40.51  361 |   41.07  361 |   41.49  362 |   44.49  359  METRO
 362  Wagner                  =  40.52    0   7   70.48( 219)    0   0  |    0   2  |   39.74  362 |   41.35  360 |   42.34  359 |   48.56  356  NEC
 363  Mississippi Valley Stat =  37.72    0  10   65.84( 308)    0   0  |    0   0  |   36.97  363 |   39.25  363 |   38.08  363 |   43.42  360  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.49     16   LSU
   2  BIG TEN                     96.26     18   Michigan
   3  ACC                         89.62     18   Notre Dame
   4  BIG 12                      88.32     16   TCU
   5  BIG EAST                    84.91     11   UConn
   6  PAC-12                      75.52      9   Gonzaga
   7  IVY                         74.47      8   Columbia
   8  A10                         74.33     14   Rhode Island
   9  AMERICAN                    73.85     13   Rice
  10  WCC                         71.87     10   Santa Clara
  11  SUN BELT                    70.95     14   Louisiana Tech
  12  BIG SKY                     70.40     11   Montana State
  13  SUMMIT                      69.98      8   South Dakota State
  14  MVC                         69.95     11   Murray State
  15  MOUNTAIN WEST               69.90     10   UNLV
  16  MAC                         69.62     12   Miami (OH)
  17  CUSA                        69.16     10   Missouri State
  18  UAC                         68.57      9   Abilene Christian
  19  CAA                         68.46     13   Monmouth
  20  BIG WEST                    67.08     12   California Baptist
  21  AM. EAST                    66.81      9   Binghamton
  22  HORIZON                     66.36     12   Green Bay
  23  SOCON                       64.88      9   Chattanooga
  24  PATRIOT                     64.10     10   Army
  25  OVC                         62.31      9   Southern Indiana
  26  ATLANTIC SUN                61.00      8   Jacksonville
  27  SOUTHLAND                   59.83     12   East Texas A&M
  28  METRO                       59.75     13   Fairfield
  29  BIG SOUTH                   58.26      9   High Point
  30  MEAC                        55.32      8   Howard
  31  SWAC                        53.93     12   Southern
  32  NEC                         52.58      9   Fairleigh Dickinson
```
