# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-13. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 13 Sunday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.58 = 8.6 points. The chance of winning is about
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
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
   1  LSU                     = 122.82   12   0   68.87( 253)    0   0  |    2   0  |  123.23    1 |  122.37    1 |  121.93    2 |  115.94    4  SEC
   2  Michigan                = 121.99   11   0   80.60(  34)    3   0  |    5   0  |  122.16    2 |  121.51    2 |  122.16    1 |  112.50    5  BIG TEN
   3  South Carolina          = 120.64   12   0   89.88(   3)    5   0  |    7   0  |  120.75    3 |  120.58    3 |  120.29    3 |  119.58    1  SEC
   4  Texas                   = 116.31   12   0   74.34( 124)    3   0  |    3   0  |  116.08    4 |  116.80    4 |  116.37    4 |  117.04    2  SEC
   5  UConn                   = 114.90    8   4  102.85(   1)    5   4  |    5   4  |  114.99    5 |  114.96    5 |  114.38    5 |  110.48    6  BIG EAST
   6  USC                     = 111.18   10   1   78.62(  51)    2   1  |    3   1  |  111.60    6 |  111.13    6 |  109.48    6 |  101.98   12  BIG TEN
   7  Notre Dame              = 107.76   11   0   79.73(  39)    2   0  |    3   0  |  107.93    7 |  107.86    7 |  106.85    8 |  107.02    7  ACC
   8  UCLA                    = 107.39   10   0   79.08(  45)    1   0  |    4   0  |  107.37    8 |  107.20    8 |  107.86    7 |  116.71    3  BIG TEN
   9  Kentucky                = 106.08   12   0   68.05( 268)    1   0  |    3   0  |  106.09    9 |  106.35    9 |  105.52    9 |  105.47    8  SEC
  10  Duke                    = 105.75    6   3   83.29(  17)    0   2  |    1   3  |  105.91   10 |  105.76   10 |  105.09   10 |   99.96   18  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
  11  Louisville              = 104.87   12   2   71.48( 192)    1   2  |    2   2  |  104.98   11 |  104.76   11 |  104.62   12 |  103.41   10  ACC
  12  Tennessee               = 104.72   10   3   73.16( 155)    0   2  |    0   3  |  104.92   12 |  104.30   14 |  104.62   11 |   95.64   28  SEC
  13  Oklahoma                = 104.38   10   2   74.49( 118)    1   1  |    4   2  |  104.51   14 |  104.47   13 |  103.68   13 |  101.16   14  SEC
  14  Illinois                = 104.13   10   0   68.84( 254)    0   0  |    1   0  |  104.52   13 |  103.80   15 |  103.08   16 |   96.73   24  BIG TEN
  15  Maryland                = 104.04    9   3   75.72(  92)    0   3  |    1   3  |  104.02   15 |  104.50   12 |  103.26   14 |   99.23   20  BIG TEN
  16  Iowa                    = 103.55   11   1   78.35(  56)    2   1  |    4   1  |  103.65   16 |  103.49   16 |  103.23   15 |  103.41    9  BIG TEN
  17  TCU                     = 102.83   13   1   68.98( 249)    0   1  |    1   1  |  103.00   17 |  102.99   17 |  101.83   19 |  101.93   13  BIG 12
  18  Ohio State              = 102.73    9   2   73.17( 153)    0   2  |    1   2  |  102.84   18 |  102.80   18 |  102.14   17 |  100.40   17  BIG TEN
  19  Vanderbilt              = 102.40   10   2   67.74( 274)    0   2  |    0   2  |  102.45   19 |  102.56   19 |  101.93   18 |   99.00   21  SEC
  20  Nebraska                = 101.02   10   1   64.64( 325)    0   1  |    0   1  |  101.24   20 |  101.06   20 |  100.04   20 |   96.68   25  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
  21  Baylor                  =  99.40   11   1   65.62( 308)    0   1  |    0   1  |   99.57   21 |   99.24   22 |   98.95   24 |   93.77   32  BIG 12
  22  Michigan State          =  99.28   11   1   66.97( 292)    0   0  |    0   1  |   99.31   22 |   99.26   21 |   99.20   21 |   98.12   22  BIG TEN
  23  Oklahoma State          =  99.06    9   4   75.66(  94)    0   3  |    1   3  |   99.06   23 |   99.07   23 |   99.02   22 |   89.67   43  BIG 12
  24  Minnesota               =  98.77   12   0   74.68( 114)    0   0  |    0   0  |   98.79   25 |   98.65   24 |   98.96   23 |  102.14   11  BIG TEN
  25  Washington              =  98.66   10   1   73.01( 158)    1   1  |    1   1  |   98.97   24 |   97.99   25 |   98.54   26 |   96.25   26  BIG TEN
  26  West Virginia           =  97.94   10   1   78.77(  48)    0   1  |    0   1  |   97.81   27 |   97.84   26 |   98.65   25 |  100.89   15  BIG 12
  27  Virginia Tech           =  97.88   12   0   69.99( 228)    3   0  |    3   0  |   97.89   26 |   97.79   28 |   98.01   28 |  100.41   16  ACC
  28  North Carolina          =  97.53   10   3   81.84(  26)    0   3  |    2   3  |   97.43   28 |   97.80   27 |   97.42   29 |   99.79   19  ACC
  29  Ole Miss                =  97.15    9   1   65.23( 315)    0   1  |    1   1  |   97.10   29 |   96.74   29 |   98.13   27 |   97.99   23  SEC
  30  Alabama                 =  96.08   10   2   61.47( 345)    0   0  |    0   1  |   96.01   30 |   96.05   30 |   96.47   30 |   90.18   40  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
  31  NC State                =  95.65    9   4   82.12(  23)    0   2  |    0   4  |   95.72   31 |   95.54   32 |   95.57   31 |   94.21   30  ACC
  32  Mississippi State       =  95.37   10   1   72.57( 165)    0   1  |    2   1  |   95.43   32 |   95.58   31 |   94.73   32 |   94.08   31  SEC
  33  Miami                   =  92.88   10   2   68.75( 256)    0   2  |    0   2  |   93.20   33 |   92.04   34 |   93.06   33 |   91.00   39  ACC
  34  Indiana                 =  92.24   11   2   71.38( 195)    0   0  |    0   1  |   92.39   34 |   92.39   33 |   91.30   35 |   86.76   51  BIG TEN
  35  Oregon                  =  91.97    9   4   77.92(  63)    0   1  |    1   2  |   91.99   35 |   91.64   35 |   92.47   34 |   89.85   42  BIG TEN
  36  Arizona State           =  91.27   13   0   68.23( 264)    0   0  |    0   0  |   91.36   37 |   91.26   36 |   90.89   36 |   93.01   34  BIG 12
  37  California              =  91.22   12   0   71.80( 185)    0   0  |    0   0  |   91.36   36 |   91.26   37 |   90.55   38 |   94.68   29  ACC
  38  Butler                  =  91.10   13   0   68.11( 266)    0   0  |    0   0  |   91.35   38 |   91.14   38 |   89.99   40 |   87.99   45  BIG EAST
  39  Clemson                 =  90.68   11   2   67.48( 278)    0   2  |    0   2  |   90.74   39 |   90.69   40 |   90.41   39 |   91.52   37  ACC
  40  BYU                     =  90.63   11   2   71.46( 193)    0   0  |    0   0  |   90.72   40 |   90.43   41 |   90.59   37 |   86.17   53  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
  41  St. John's              =  90.53    9   3   75.91(  89)    0   2  |    0   2  |   90.70   41 |   90.70   39 |   89.51   43 |   84.30   64  BIG EAST
  42  Columbia                =  89.92   10   3   82.63(  21)    0   3  |    0   3  |   89.88   42 |   90.04   42 |   89.90   41 |   92.91   35  IVY
  43  Syracuse                =  89.32    9   1   72.24( 175)    1   0  |    2   0  |   89.26   43 |   89.28   44 |   89.66   42 |   93.27   33  ACC
  44  Georgia                 =  89.19    8   3   71.56( 190)    0   0  |    0   2  |   89.16   44 |   89.21   45 |   89.31   44 |   87.45   46  SEC
  45  Virginia                =  88.94    9   4   73.17( 152)    0   1  |    0   2  |   88.81   45 |   89.98   43 |   87.56   50 |   84.48   61  ACC
  46  Princeton               =  88.79   11   3   82.04(  24)    0   1  |    0   1  |   88.79   46 |   88.73   46 |   88.86   45 |   91.35   38  IVY
  47  Wisconsin               =  88.44    8   4   69.76( 232)    0   1  |    0   2  |   88.60   47 |   88.47   47 |   87.67   48 |   80.60   92  BIG TEN
  48  Colorado                =  87.98   11   0   72.14( 178)    0   0  |    2   0  |   88.01   48 |   87.97   48 |   87.90   47 |   95.85   27  BIG 12
  49  Iowa State              =  87.95   11   2   66.02( 303)    0   2  |    0   2  |   87.88   49 |   87.87   49 |   88.42   46 |   91.95   36  BIG 12
  50  Montana State           =  87.41    4   3   83.53(  13)    0   2  |    0   2  |   87.49   50 |   87.41   52 |   87.09   54 |   83.58   70  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
  51  Texas Tech              =  87.33    8   3   74.80( 111)    0   0  |    0   2  |   87.37   51 |   87.22   55 |   87.37   51 |   90.07   41  BIG 12
  52  Fairfield               =  87.32    8   3   79.31(  42)    0   0  |    1   1  |   87.35   53 |   87.27   54 |   87.27   52 |   86.39   52  METRO
  53  Rhode Island            =  87.30    6   5   79.09(  44)    0   0  |    0   4  |   87.34   54 |   87.46   51 |   86.84   56 |   82.83   76  A10
  54  Villanova               =  87.26    7   6   84.43(   9)    0   2  |    0   4  |   87.29   55 |   87.34   53 |   86.96   55 |   86.98   50  BIG EAST
  55  Harvard                 =  87.10    8   5   81.86(  25)    0   2  |    1   3  |   87.36   52 |   86.80   56 |   86.52   58 |   85.57   56  IVY
  56  Kansas State            =  86.84   11   3   72.64( 164)    0   1  |    0   2  |   87.01   56 |   86.03   61 |   87.59   49 |   87.16   47  BIG 12
  57  Florida                 =  86.62    6   4   77.40(  68)    0   0  |    0   2  |   86.34   60 |   87.55   50 |   86.09   59 |   84.02   67  SEC
  58  Florida State           =  86.62   10   2   69.14( 244)    0   1  |    0   1  |   86.68   57 |   86.43   60 |   86.71   57 |   83.93   68  ACC
  59  Utah                    =  86.53    8   3   69.86( 230)    0   1  |    0   2  |   86.63   58 |   86.57   57 |   86.05   60 |   82.97   74  BIG 12
  60  Rutgers                 =  86.40   12   2   66.33( 297)    0   1  |    1   1  |   86.48   59 |   86.55   58 |   85.76   63 |   84.32   63  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
  61  South Dakota State      =  86.30    5   5   86.93(   4)    0   3  |    0   4  |   86.34   61 |   86.46   59 |   85.87   61 |   85.35   57  SUMMIT
  62  James Madison           =  86.15    8   5   73.70( 139)    0   0  |    0   2  |   86.28   62 |   85.34   64 |   87.13   53 |   82.16   78  SUN BELT
  63  Green Bay               =  85.44    7   3   80.95(  31)    0   2  |    1   2  |   85.54   63 |   85.55   62 |   84.78   66 |   84.55   60  HORIZON
  64  Auburn                  =  85.26    9   2   75.77(  90)    0   0  |    1   1  |   85.32   64 |   85.38   63 |   84.77   67 |   87.13   49  SEC
  65  Richmond                =  85.22   10   2   70.61( 215)    0   0  |    1   1  |   85.14   67 |   85.09   65 |   85.80   62 |   87.13   48  A10
  66  Kansas                  =  85.17    8   4   75.31( 100)    0   2  |    0   2  |   85.27   65 |   85.04   66 |   84.99   65 |   84.23   65  BIG 12
  67  Rice                    =  85.09   10   1   69.69( 233)    0   0  |    0   1  |   85.16   66 |   85.01   67 |   84.99   64 |   88.67   44  AMERICAN
  68  Miami (OH)              =  84.33    8   1   70.32( 222)    0   0  |    0   0  |   84.51   68 |   84.29   69 |   83.62   70 |   84.69   59  MAC
  69  Idaho                   =  84.27    8   1   69.54( 234)    0   0  |    0   0  |   84.09   69 |   84.86   68 |   83.92   68 |   83.13   71  BIG SKY
  70  Louisiana Tech          =  83.93    8   3   70.87( 209)    0   0  |    0   2  |   83.96   70 |   83.95   70 |   83.77   69 |   82.89   75  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
  71  UNLV                    =  83.48    5   5   81.48(  28)    0   2  |    0   4  |   83.60   71 |   83.48   71 |   83.02   73 |   81.34   85  MOUNTAIN WEST
  72  Davidson                =  83.07    5   7   78.21(  59)    0   2  |    0   5  |   82.97   73 |   83.16   72 |   83.33   71 |   76.09  124  A10
  73  Seton Hall              =  82.93    6   8   85.06(   6)    0   2  |    1   5  |   82.95   75 |   82.88   74 |   82.92   74 |   81.55   84  BIG EAST
  74  Illinois State          =  82.82    8   3   74.58( 117)    0   0  |    0   1  |   82.95   74 |   82.89   73 |   82.10   80 |   81.07   87  MVC
  75  Santa Clara             =  82.72    8   2   75.25( 105)    0   0  |    0   1  |   82.68   78 |   82.74   75 |   82.83   75 |   86.10   54  WCC
  76  Saint Joseph's          =  82.66    4   5   85.11(   5)    0   2  |    0   3  |   82.75   76 |   82.69   76 |   82.23   78 |   81.09   86  A10
  77  Murray State            =  82.65    7   4   71.95( 180)    0   0  |    0   2  |   82.73   77 |   82.50   79 |   82.60   76 |   79.29   97  MVC
  78  Gonzaga                 =  82.56    7   5   76.58(  81)    0   0  |    0   2  |   82.42   80 |   82.52   78 |   83.28   72 |   81.70   83  PAC-12
  79  Pittsburgh              =  82.37    8   2   60.87( 351)    0   0  |    0   0  |   83.38   72 |   81.24   87 |   80.11   92 |   71.89  163  ACC
  80  Portland                =  82.34    5   4   74.82( 109)    0   0  |    0   3  |   82.50   79 |   82.38   81 |   81.57   84 |   75.97  125  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
  81  Pennsylvania            =  82.27    7   3   75.15( 107)    0   1  |    0   2  |   82.34   82 |   82.43   80 |   81.71   82 |   83.02   73  IVY
  82  Missouri                =  82.27    9   4   68.38( 259)    0   1  |    0   1  |   82.38   81 |   82.19   82 |   81.91   81 |   79.64   96  SEC
  83  Georgia Tech            =  82.22    6   6   78.66(  50)    0   1  |    1   5  |   82.26   83 |   82.16   83 |   82.14   79 |   78.98   98  ACC
  84  South Florida           =  82.20    8   3   73.53( 143)    0   0  |    0   0  |   82.17   84 |   82.60   77 |   81.62   83 |   83.09   72  AMERICAN
  85  Arizona                 =  82.15    9   2   73.30( 149)    0   2  |    0   2  |   82.16   85 |   82.08   84 |   82.27   77 |   85.61   55  BIG 12
  86  Abilene Christian       =  81.65    6   1   70.03( 227)    0   1  |    0   1  |   81.81   86 |   81.82   85 |   80.66   89 |   80.89   89  UAC
  87  Georgetown              =  80.96    7   6   72.24( 174)    0   0  |    0   3  |   81.09   87 |   80.60   92 |   81.09   87 |   75.67  127  BIG EAST
  88  George Mason            =  80.91    9   4   75.72(  93)    0   1  |    0   2  |   80.93   88 |   80.86   88 |   80.91   88 |   83.64   69  A10
  89  Oregon State            =  80.81    6   4   78.76(  49)    0   1  |    2   1  |   80.76   89 |   80.76   89 |   81.11   86 |   81.90   81  PAC-12
  90  North Dakota State      =  80.73    3   6   81.20(  30)    0   0  |    0   1  |   80.66   90 |   80.65   90 |   81.14   85 |   77.50  108  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
  91  Creighton               =  80.71    6   4   78.53(  54)    0   1  |    0   1  |   80.61   91 |   81.36   86 |   79.90   93 |   80.77   90  BIG EAST
  92  Temple                  =  80.37    8   2   78.08(  61)    0   0  |    0   1  |   80.52   92 |   80.46   94 |   79.51   96 |   84.18   66  AMERICAN
  93  Tulane                  =  80.27    9   1   61.31( 346)    0   0  |    0   1  |   80.41   93 |   80.61   91 |   79.03   98 |   80.10   94  AMERICAN
  94  Fresno State            =  80.16    9   1   67.29( 283)    0   0  |    0   1  |   80.20   95 |   80.03   95 |   80.22   91 |   80.93   88  PAC-12
  95  Stanford                =  80.05    6   6   82.83(  20)    0   1  |    0   3  |   79.69   96 |   80.58   93 |   80.56   90 |   84.40   62  ACC
  96  Arkansas                =  79.77    9   1   65.54( 311)    0   0  |    0   0  |   80.23   94 |   78.83   98 |   79.53   95 |   82.08   79  SEC
  97  Houston                 =  78.99    9   4   68.19( 265)    0   2  |    0   3  |   79.25   97 |   78.84   97 |   78.13  106 |   77.93  106  BIG 12
  98  Marshall                =  78.77    7   3   73.86( 137)    0   2  |    0   2  |   78.81  100 |   78.81   99 |   78.56  101 |   82.26   77  SUN BELT
  99  San Francisco           =  78.70    8   2   73.02( 157)    0   0  |    0   2  |   78.92   98 |   78.26  105 |   78.57  100 |   81.99   80  WCC
 100  Missouri State          =  78.61    7   4   73.07( 156)    0   1  |    0   1  |   78.89   99 |   78.45  102 |   77.67  108 |   76.93  112  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 101  Marquette               =  78.56    6   7   76.95(  75)    0   2  |    0   4  |   78.54  102 |   78.66  100 |   78.47  102 |   76.29  119  BIG EAST
 102  Purdue                  =  78.54    8   3   66.11( 301)    0   1  |    0   1  |   78.41  103 |   78.24  106 |   79.68   94 |   81.76   82  BIG TEN
 103  Army                    =  78.50    7   3   75.25( 104)    0   0  |    0   1  |   78.68  101 |   78.60  101 |   77.53  110 |   78.89   99  PATRIOT
 104  Northwestern            =  78.44    7   5   76.58(  82)    0   0  |    1   1  |   78.40  104 |   78.31  104 |   78.89   99 |   78.72  101  BIG TEN
 105  Tulsa                   =  78.39    8   2   60.85( 352)    1   0  |    1   0  |   78.02  106 |   78.88   96 |   79.07   97 |   75.49  129  AMERICAN
 106  Xavier                  =  78.18    6   4   74.39( 121)    0   0  |    0   1  |   78.32  105 |   78.39  103 |   77.21  112 |   75.05  132  BIG EAST
 107  Colorado State          =  77.94    8   4   65.59( 309)    0   0  |    0   1  |   77.89  109 |   77.80  108 |   78.40  103 |   77.10  111  PAC-12
 108  UC Irvine               =  77.84    6   3   67.28( 285)    0   1  |    0   1  |   77.89  110 |   77.41  113 |   78.40  104 |   76.85  115  BIG WEST
 109  Massachusetts           =  77.83    4   6   78.35(  57)    0   2  |    0   2  |   77.96  107 |   77.68  111 |   77.58  109 |   75.23  130  MAC
 110  Northern Colorado       =  77.74    4   4   83.47(  14)    0   2  |    0   3  |   77.74  111 |   77.70  110 |   77.82  107 |   77.24  110  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 111  San Diego State         =  77.73    6   6   72.96( 159)    0   0  |    0   2  |   77.63  112 |   77.71  109 |   78.19  105 |   76.85  113  PAC-12
 112  Loyola Marymount        =  77.73    8   3   70.97( 207)    0   0  |    0   1  |   77.89  108 |   77.92  107 |   76.66  121 |   79.72   95  WCC
 113  Toledo                  =  77.33    6   4   74.10( 129)    0   2  |    0   2  |   77.36  114 |   77.34  114 |   77.17  115 |   76.26  120  MAC
 114  Memphis                 =  77.23    7   3   77.86(  64)    0   1  |    1   2  |   77.32  115 |   77.42  112 |   76.54  124 |   80.50   93  AMERICAN
 115  Grand Canyon            =  77.21    8   3   72.92( 160)    0   0  |    1   0  |   77.40  113 |   77.06  117 |   76.65  122 |   80.65   91  MOUNTAIN WEST
 116  DePaul                  =  77.15    9   5   71.14( 202)    0   2  |    0   3  |   77.25  116 |   77.21  116 |   76.59  123 |   76.74  117  BIG EAST
 117  Southern Indiana        =  77.02    2   7   85.01(   7)    0   2  |    0   3  |   77.24  117 |   76.53  122 |   76.99  117 |   72.03  162  OVC
 118  Cincinnati              =  76.96    8   4   70.71( 212)    0   1  |    0   1  |   76.88  119 |   76.85  119 |   77.51  111 |   78.68  102  BIG 12
 119  UC Santa Barbara        =  76.92    6   3   68.68( 257)    0   0  |    0   1  |   77.23  118 |   76.60  121 |   76.17  129 |   74.55  137  BIG WEST
 120  Belmont                 =  76.90    4   7   81.47(  29)    0   2  |    0   5  |   76.77  121 |   77.03  118 |   77.21  113 |   76.38  118  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 121  UC San Diego            =  76.90    5   2   71.43( 194)    0   1  |    0   1  |   76.74  122 |   77.30  115 |   76.83  119 |   78.64  103  BIG WEST
 122  Wake Forest             =  76.76    7   5   67.93( 270)    0   0  |    0   2  |   76.84  120 |   76.50  123 |   76.93  118 |   74.98  133  ACC
 123  Southern Miss           =  76.67    7   3   69.33( 241)    0   0  |    0   1  |   76.53  123 |   76.81  120 |   77.01  116 |   75.64  128  SUN BELT
 124  Texas A&M               =  76.35    9   2   63.88( 334)    0   1  |    0   2  |   76.19  128 |   76.26  125 |   77.19  114 |   85.22   58  SEC
 125  Middle Tennessee        =  76.20    7   4   76.02(  87)    0   1  |    1   1  |   76.22  125 |   76.12  126 |   76.25  127 |   78.86  100  CUSA
 126  Monmouth                =  75.99    7   3   69.35( 239)    0   1  |    0   1  |   76.40  124 |   75.93  128 |   74.34  142 |   75.17  131  CAA
 127  North Texas             =  75.96    5   2   67.06( 291)    0   1  |    0   1  |   75.83  131 |   75.80  130 |   76.81  120 |   78.31  105  AMERICAN
 128  Texas State             =  75.93   11   0   57.96( 359)    0   0  |    0   0  |   76.20  126 |   75.82  129 |   75.00  135 |   76.23  121  PAC-12
 129  California Baptist      =  75.88    7   4   73.66( 140)    0   0  |    0   1  |   75.96  129 |   76.36  124 |   74.62  140 |   77.57  107  BIG WEST
 130  UIC                     =  75.86    8   3   71.23( 198)    0   1  |    0   2  |   75.87  130 |   75.96  127 |   75.61  131 |   76.85  114  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 131  UTSA                    =  75.85    4   5   78.61(  52)    0   2  |    0   2  |   75.79  132 |   75.75  131 |   76.32  126 |   75.68  126  AMERICAN
 132  Liberty                 =  75.84    3   6   79.51(  40)    0   0  |    0   1  |   76.20  127 |   75.33  135 |   75.27  134 |   72.07  161  CUSA
 133  George Washington       =  75.57    6   5   70.56( 217)    0   0  |    0   1  |   75.64  134 |   75.52  132 |   75.40  132 |   72.49  158  A10
 134  Florida Gulf Coast      =  75.48    5   5   77.17(  71)    0   2  |    0   3  |   75.70  133 |   75.41  134 |   74.65  138 |   74.03  142  ATLANTIC SUN
 135  Pepperdine              =  75.45    5   5   72.31( 171)    0   0  |    0   1  |   75.55  136 |   75.09  138 |   75.71  130 |   73.09  148  WCC
 136  Ball State              =  75.45    3   7   79.92(  38)    0   3  |    0   3  |   75.38  139 |   75.19  137 |   76.23  128 |   74.10  141  MAC
 137  Boston College          =  75.40    8   5   70.66( 213)    0   0  |    1   2  |   75.52  137 |   74.50  143 |   76.53  125 |   74.69  136  ACC
 138  St. Thomas              =  75.34    5   4   73.18( 151)    0   1  |    0   1  |   75.43  138 |   75.33  136 |   74.96  136 |   73.47  145  SUMMIT
 139  SMU                     =  75.22    8   5   71.77( 186)    0   0  |    1   2  |   75.28  141 |   75.42  133 |   74.57  141 |   74.83  135  ACC
 140  Washington State        =  75.20    4   8   81.50(  27)    0   1  |    0   4  |   75.58  135 |   74.82  142 |   74.29  143 |   71.15  172  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 141  Eastern Washington      =  75.11    5   4   74.33( 125)    0   0  |    0   0  |   75.29  140 |   74.91  140 |   74.72  137 |   72.30  159  BIG SKY
 142  UCF                     =  74.98   10   3   64.62( 326)    0   0  |    0   0  |   74.91  143 |   74.97  139 |   75.29  133 |   77.28  109  BIG 12
 143  Coastal Carolina        =  74.88    5   4   72.28( 173)    0   0  |    0   2  |   74.94  142 |   74.87  141 |   74.62  139 |   74.41  139  SUN BELT
 144  Elon                    =  74.32    5   4   73.98( 133)    0   0  |    0   2  |   74.46  144 |   74.14  145 |   74.06  145 |   72.76  153  CAA
 145  Dayton                  =  74.26    6   4   72.23( 176)    0   0  |    0   1  |   74.25  145 |   74.28  144 |   74.24  144 |   73.91  143  A10
 146  Jacksonville            =  74.08    2   4   80.47(  36)    0   0  |    0   2  |   74.17  146 |   74.08  146 |   73.68  147 |   72.60  156  ATLANTIC SUN
 147  Austin Peay             =  73.61    4   4   66.07( 302)    0   0  |    0   0  |   73.59  150 |   73.56  148 |   73.76  146 |   68.26  202  UAC
 148  Youngstown State        =  73.54    3   5   74.03( 131)    0   1  |    0   2  |   73.63  149 |   73.67  147 |   72.93  151 |   69.68  188  HORIZON
 149  Lehigh                  =  73.41    4   6   79.31(  41)    0   2  |    0   2  |   73.69  148 |   73.32  149 |   72.36  157 |   72.89  149  PATRIOT
 150  High Point              =  73.36    5   6   71.20( 199)    0   0  |    0   0  |   73.88  147 |   72.71  158 |   72.32  158 |   70.55  176  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 151  Stony Brook             =  73.11    6   2   70.59( 216)    0   0  |    0   1  |   73.27  151 |   73.11  150 |   72.41  156 |   74.95  134  CAA
 152  South Dakota            =  72.90    5   4   67.50( 277)    0   0  |    0   0  |   72.87  155 |   73.08  151 |   72.73  154 |   71.60  169  SUMMIT
 153  UMBC                    =  72.90    5   5   67.44( 279)    0   0  |    0   0  |   73.00  152 |   72.86  152 |   72.53  155 |   68.23  205  AM. EAST
 154  Chattanooga             =  72.87    6   3   65.99( 304)    0   0  |    0   0  |   72.81  159 |   72.80  155 |   73.29  150 |   70.17  182  SOCON
 155  Binghamton              =  72.84    7   5   75.30( 102)    0   0  |    0   0  |   72.85  157 |   72.83  154 |   72.84  152 |   76.21  122  AM. EAST
 156  Idaho State             =  72.84    6   4   69.37( 237)    0   0  |    0   1  |   72.85  158 |   72.84  153 |   72.79  153 |   72.89  150  BIG SKY
 157  Duquesne                =  72.79   10   1   64.62( 327)    0   1  |    0   1  |   72.90  153 |   72.21  161 |   73.38  148 |   78.40  104  A10
 158  UC Davis                =  72.74    4   6   72.88( 161)    0   0  |    0   0  |   72.87  156 |   72.75  157 |   72.21  160 |   69.93  184  MOUNTAIN WEST
 159  Furman                  =  72.73    7   4   64.92( 319)    0   0  |    0   0  |   72.78  161 |   72.31  160 |   73.31  149 |   69.19  193  SOCON
 160  Towson                  =  72.63    4   4   76.89(  76)    0   2  |    0   2  |   72.79  160 |   72.77  156 |   71.67  168 |   71.11  173  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 161  Sacramento State        =  72.58    6   4   67.21( 287)    0   0  |    0   0  |   72.89  154 |   72.06  164 |   72.19  161 |   70.64  175  BIG WEST
 162  Howard                  =  72.38    4   9   75.30( 101)    0   0  |    0   1  |   72.37  162 |   72.47  159 |   72.28  159 |   68.24  204  MEAC
 163  Ohio                    =  72.08    3   3   74.43( 120)    0   0  |    0   1  |   72.09  163 |   72.12  163 |   71.93  166 |   73.13  147  MAC
 164  Southern Utah           =  71.90    3   6   73.60( 141)    0   0  |    0   1  |   71.94  165 |   72.14  162 |   71.31  171 |   67.19  214  BIG SKY
 165  Drexel                  =  71.84    5   5   72.41( 167)    0   0  |    0   1  |   71.82  166 |   71.92  165 |   71.75  167 |   71.80  165  CAA
 166  VCU                     =  71.83    6   5   65.97( 305)    0   1  |    0   2  |   72.02  164 |   71.77  166 |   71.09  172 |   68.31  198  A10
 167  New Mexico              =  71.72    2   6   75.99(  88)    0   0  |    0   2  |   71.67  167 |   71.66  168 |   72.04  163 |   70.41  177  MOUNTAIN WEST
 168  Central Arkansas        =  71.55    2   5   74.81( 110)    0   1  |    0   1  |   71.38  169 |   71.70  167 |   72.02  165 |   68.26  201  UAC
 169  Hawai'i                 =  71.37    2   7   80.53(  35)    0   0  |    0   3  |   71.25  171 |   71.27  170 |   72.07  162 |   72.25  160  MOUNTAIN WEST
 170  Boise State             =  71.35    4   7   70.71( 211)    0   0  |    0   0  |   71.36  170 |   71.18  171 |   71.65  169 |   68.17  206  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 171  App State               =  71.25    5   5   73.98( 132)    0   0  |    0   1  |   71.39  168 |   71.39  169 |   70.37  178 |   72.51  157  SUN BELT
 172  Charleston              =  71.00    4   3   71.18( 200)    0   1  |    0   2  |   70.85  175 |   70.78  175 |   72.03  164 |   76.77  116  CAA
 173  Radford                 =  70.90    5   4   76.63(  80)    0   1  |    0   2  |   70.99  173 |   70.96  173 |   70.42  176 |   74.50  138  BIG SOUTH
 174  East Tennessee State    =  70.89    7   4   67.80( 273)    0   1  |    0   2  |   71.01  172 |   71.02  172 |   70.11  180 |   71.34  170  SOCON
 175  New Mexico State        =  70.75    6   4   67.21( 288)    0   0  |    0   0  |   70.91  174 |   70.85  174 |   69.86  185 |   66.98  219  CUSA
 176  Vermont                 =  70.74    6   4   69.03( 247)    0   0  |    0   1  |   70.66  176 |   70.49  178 |   71.53  170 |   76.11  123  AM. EAST
 177  Navy                    =  70.40    5   6   75.65(  95)    0   1  |    0   2  |   70.29  177 |   70.52  177 |   70.62  173 |   73.44  146  PATRIOT
 178  Eastern Kentucky        =  70.29    6   3   65.02( 317)    0   1  |    0   1  |   70.24  179 |   70.28  179 |   70.57  174 |   74.12  140  UAC
 179  Saint Louis             =  70.24    7   5   67.88( 271)    0   0  |    0   0  |   70.14  180 |   70.60  176 |   70.05  182 |   70.36  180  A10
 180  Holy Cross              =  70.24    4   5   75.48(  97)    0   0  |    0   0  |   70.26  178 |   70.19  180 |   70.23  179 |   71.80  164  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 181  La Salle                =  69.98    3   6   77.05(  73)    0   0  |    0   1  |   70.11  181 |   69.86  183 |   69.64  188 |   71.79  166  A10
 182  Air Force               =  69.79    4   6   69.30( 242)    0   0  |    0   0  |   69.82  182 |   69.90  181 |   69.43  193 |   67.07  216  MOUNTAIN WEST
 183  Bradley                 =  69.70    6   6   70.65( 214)    0   0  |    0   2  |   69.66  184 |   69.87  182 |   69.55  190 |   71.65  167  MVC
 184  Sam Houston             =  69.66    3   3   76.05(  86)    0   0  |    0   1  |   69.62  186 |   69.56  186 |   70.05  183 |   72.78  152  CUSA
 185  Maine                   =  69.66    5   7   78.01(  62)    0   2  |    0   3  |   69.68  183 |   69.70  184 |   69.48  192 |   72.72  155  AM. EAST
 186  Providence              =  69.61    4   9   73.39( 147)    0   1  |    0   2  |   69.60  187 |   69.57  185 |   69.67  187 |   67.17  215  BIG EAST
 187  Montana                 =  69.59    3   4   78.60(  53)    0   0  |    0   1  |   69.63  185 |   69.51  187 |   69.54  191 |   68.44  197  BIG SKY
 188  Charlotte               =  69.43    3   6   74.06( 130)    0   0  |    0   0  |   69.33  190 |   69.38  189 |   69.94  184 |   69.83  186  AMERICAN
 189  Penn State              =  69.36    1  11   83.35(  16)    0   3  |    0   4  |   69.19  193 |   69.16  193 |   70.51  175 |   68.04  210  BIG TEN
 190  Northern Iowa           =  69.36    1   9   83.76(  12)    0   2  |    0   3  |   69.37  188 |   69.36  190 |   69.31  194 |   68.75  195  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 191  Troy                    =  69.32    4   6   72.88( 162)    0   1  |    0   2  |   69.22  192 |   69.35  191 |   69.71  186 |   72.76  154  SUN BELT
 192  William & Mary          =  69.32    5   2   67.56( 276)    0   0  |    0   1  |   69.31  191 |   69.39  188 |   69.22  195 |   73.48  144  CAA
 193  San Diego               =  69.11    7   5   69.00( 248)    0   0  |    0   1  |   69.34  189 |   69.28  192 |   67.82  203 |   69.46  191  WCC
 194  Southern Illinois       =  69.08    7   3   63.51( 338)    0   0  |    0   1  |   69.12  194 |   69.08  194 |   68.90  197 |   69.63  189  MVC
 195  Arkansas State          =  69.01    2   8   73.24( 150)    0   1  |    0   1  |   68.86  197 |   68.79  197 |   70.08  181 |   68.05  209  SUN BELT
 196  Robert Morris           =  69.01    5   5   70.54( 218)    0   0  |    0   1  |   69.01  195 |   69.02  195 |   69.00  196 |   69.52  190  HORIZON
 197  Georgia Southern        =  68.82    2   7   64.99( 318)    0   0  |    0   0  |   68.58  199 |   68.55  199 |   70.39  177 |   64.45  249  SUN BELT
 198  Old Dominion            =  68.78    3   6   73.45( 146)    0   0  |    0   2  |   68.61  198 |   68.72  198 |   69.58  189 |   70.74  174  SUN BELT
 199  Fairleigh Dickinson     =  68.66    5   6   69.19( 243)    0   4  |    0   4  |   68.99  196 |   68.09  203 |   68.29  199 |   69.88  185  NEC
 200  Western Kentucky        =  68.29    4   4   68.88( 252)    0   1  |    0   1  |   68.36  200 |   68.40  200 |   67.77  205 |   65.98  229  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 201  Bryant                  =  68.25    8   2   59.95( 357)    0   0  |    0   0  |   67.99  203 |   68.84  196 |   68.30  198 |   71.27  171  AM. EAST
 202  Pacific                 =  67.99    3   6   74.28( 126)    0   1  |    0   1  |   68.08  202 |   67.93  205 |   67.71  206 |   68.66  196  WCC
 203  Longwood                =  67.98    3   4   73.37( 148)    0   0  |    0   0  |   67.97  204 |   67.96  204 |   68.04  201 |   70.28  181  BIG SOUTH
 204  Utah Valley             =  67.89    4   5   73.90( 136)    0   0  |    0   1  |   67.89  206 |   68.23  201 |   67.27  208 |   69.76  187  BIG WEST
 205  UT Arlington            =  67.86    4   4   66.13( 299)    0   1  |    0   1  |   68.16  201 |   66.96  211 |   68.22  200 |   67.03  218  UAC
 206  North Florida           =  67.83    5   4   71.15( 201)    0   0  |    0   0  |   67.92  205 |   68.18  202 |   66.80  214 |   68.30  200  ATLANTIC SUN
 207  Eastern Michigan        =  67.66    2   8   76.70(  79)    0   2  |    0   3  |   67.64  209 |   67.57  209 |   67.90  202 |   64.78  244  MAC
 208  East Texas A&M          =  67.63    3   6   75.44(  98)    0   1  |    0   1  |   67.72  207 |   67.74  206 |   67.06  210 |   64.74  245  SOUTHLAND
 209  Florida Atlantic        =  67.57    4   6   71.87( 182)    0   1  |    0   2  |   67.71  208 |   67.64  207 |   66.85  213 |   66.96  220  AMERICAN
 210  Iona                    =  67.52    6   5   67.18( 290)    0   1  |    0   1  |   67.56  210 |   67.63  208 |   67.16  209 |   66.78  223  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 211  Delaware                =  66.89    3   6   73.59( 142)    0   0  |    0   3  |   66.83  211 |   67.02  210 |   66.91  211 |   62.94  268  CUSA
 212  Florida International   =  66.66    3   5   67.25( 286)    0   0  |    0   1  |   66.48  214 |   66.46  215 |   67.79  204 |   65.14  237  CUSA
 213  UNC Wilmington          =  66.59    5   2   60.61( 353)    0   0  |    0   0  |   66.70  212 |   66.79  212 |   65.71  224 |   64.51  247  CAA
 214  St. Bonaventure         =  66.57    7   3   64.85( 320)    0   0  |    0   0  |   66.51  213 |   66.54  214 |   66.86  212 |   70.07  183  A10
 215  Brown                   =  66.51    5   7   67.36( 282)    0   0  |    0   1  |   66.34  216 |   66.36  216 |   67.52  207 |   66.54  225  IVY
 216  Bowling Green           =  66.32    3   6   70.36( 221)    0   1  |    0   1  |   66.36  215 |   66.33  217 |   66.11  219 |   65.32  234  MAC
 217  Drake                   =  65.98    4   7   70.85( 210)    0   1  |    0   2  |   65.89  217 |   66.18  219 |   66.01  220 |   66.06  228  MVC
 218  Purdue Fort Wayne       =  65.93    4   6   66.22( 298)    0   0  |    0   0  |   65.83  220 |   65.87  220 |   66.51  217 |   66.07  227  HORIZON
 219  Siena                   =  65.75    7   5   63.78( 336)    0   0  |    0   1  |   65.75  222 |   65.84  221 |   65.57  226 |   66.89  221  METRO
 220  Akron                   =  65.74    3   7   78.82(  47)    0   2  |    0   3  |   65.83  219 |   65.81  222 |   65.22  231 |   64.37  250  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 221  Stephen F. Austin       =  65.73    2   5   74.59( 116)    0   0  |    0   0  |   65.76  221 |   65.13  227 |   66.75  215 |   68.26  203  SOUTHLAND
 222  Southern                =  65.72    0  11   97.55(   2)    0   6  |    0   8  |   65.35  224 |   66.26  218 |   66.31  218 |   65.15  236  SWAC
 223  Wichita State           =  65.64    4   6   68.80( 255)    0   1  |    0   1  |   65.89  218 |   64.54  239 |   66.58  216 |   64.29  251  AMERICAN
 224  Western Illinois        =  65.51    5   4   65.32( 314)    0   1  |    0   1  |   64.88  230 |   66.76  213 |   65.91  222 |   71.65  168  OVC
 225  Western Michigan        =  65.48    3   5   71.01( 206)    0   0  |    0   1  |   65.71  223 |   64.91  231 |   65.58  225 |   64.95  240  MAC
 226  UAB                     =  65.38    2   6   70.37( 220)    0   0  |    0   1  |   65.26  227 |   65.63  223 |   65.42  229 |   63.85  258  AMERICAN
 227  Nicholls                =  65.36    3   5   67.41( 280)    0   0  |    0   2  |   65.35  225 |   65.47  224 |   65.21  232 |   62.25  275  SOUTHLAND
 228  Oakland                 =  65.28    4   4   75.29( 103)    0   1  |    0   2  |   65.32  226 |   65.26  225 |   65.14  233 |   69.18  194  HORIZON
 229  Lamar                   =  65.06    2   6   74.72( 113)    0   0  |    0   0  |   64.85  232 |   65.07  228 |   65.93  221 |   65.55  231  SOUTHLAND
 230  Loyola Chicago          =  64.96    4   7   72.52( 166)    0   0  |    0   1  |   64.78  234 |   64.91  230 |   65.83  223 |   67.63  212  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 231  Detroit Mercy           =  64.96    6   6   65.82( 306)    0   2  |    0   2  |   65.02  229 |   65.17  226 |   64.31  247 |   63.58  259  HORIZON
 232  Yale                    =  64.95    6   4   62.28( 341)    0   0  |    0   0  |   65.04  228 |   64.55  237 |   65.30  230 |   64.78  243  IVY
 233  NJIT                    =  64.95    9   3   61.15( 349)    0   0  |    0   0  |   64.87  231 |   64.83  233 |   65.48  227 |   70.39  178  AM. EAST
 234  North Alabama           =  64.78    4   4   68.46( 258)    0   1  |    0   3  |   64.82  233 |   64.87  232 |   64.46  242 |   68.06  208  UAC
 235  Hofstra                 =  64.70    4   4   68.98( 250)    0   0  |    0   0  |   64.69  235 |   64.68  235 |   64.77  237 |   67.83  211  CAA
 236  Weber State             =  64.57    4   4   63.79( 335)    0   0  |    0   0  |   64.46  238 |   64.55  238 |   65.07  235 |   64.16  252  BIG SKY
 237  Cleveland State         =  64.53    5   5   64.27( 329)    0   0  |    0   0  |   64.30  241 |   64.99  229 |   64.64  238 |   66.25  226  HORIZON
 238  North Carolina A&T      =  64.48    2   6   74.34( 123)    0   1  |    0   1  |   64.49  237 |   64.50  240 |   64.35  243 |   63.86  257  CAA
 239  Tarleton State          =  64.45    3   4   68.35( 260)    0   2  |    0   2  |   64.43  239 |   64.57  236 |   64.34  245 |   65.33  233  UAC
 240  Kansas City             =  64.41    2   9   77.81(  65)    0   2  |    0   2  |   64.59  236 |   64.24  243 |   63.96  251 |   61.49  283  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 241  Lindenwood              =  64.38    1   9   71.59( 189)    0   1  |    0   1  |   63.99  245 |   64.73  234 |   65.44  228 |   62.28  274  OVC
 242  New Hampshire           =  64.19    7   4   60.51( 354)    0   0  |    0   0  |   64.17  242 |   64.18  244 |   64.35  244 |   64.15  253  AM. EAST
 243  Milwaukee               =  64.18    3  10   73.77( 138)    0   1  |    0   2  |   64.31  240 |   64.32  241 |   63.34  255 |   61.88  277  HORIZON
 244  UAlbany                 =  64.12    8   3   61.18( 348)    0   0  |    0   1  |   63.94  246 |   63.98  248 |   65.11  234 |   72.80  151  AM. EAST
 245  Bucknell                =  64.09    3   7   66.43( 296)    0   0  |    0   0  |   64.01  244 |   64.08  245 |   64.49  241 |   59.71  300  PATRIOT
 246  Louisiana               =  64.04    5   6   67.38( 281)    0   0  |    0   0  |   64.05  243 |   64.31  242 |   63.54  254 |   62.98  267  SUN BELT
 247  Oral Roberts            =  63.97    1  10   82.99(  19)    0   3  |    0   4  |   63.78  247 |   64.08  246 |   64.61  239 |   61.38  286  SUMMIT
 248  McNeese                 =  63.86    2   8   71.96( 179)    0   1  |    0   1  |   63.74  248 |   63.66  250 |   64.79  236 |   65.55  232  SOUTHLAND
 249  UT Rio Grande Valley    =  63.61    1  10   80.09(  37)    0   1  |    0   2  |   63.49  250 |   63.59  251 |   64.18  249 |   60.96  290  SOUTHLAND
 250  Seattle U               =  63.56    4   5   66.92( 293)    0   1  |    0   1  |   63.58  249 |   64.02  247 |   62.59  263 |   60.88  291  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 251  Nevada                  =  63.50    2   9   70.94( 208)    0   0  |    0   0  |   63.43  251 |   63.37  252 |   64.08  250 |   61.71  279  MOUNTAIN WEST
 252  Cal State Fullerton     =  63.37    4   4   66.70( 294)    0   0  |    0   0  |   63.20  252 |   63.17  256 |   64.49  240 |   67.20  213  BIG WEST
 253  Wyoming                 =  63.32    3   7   77.20(  70)    0   0  |    0   1  |   63.13  254 |   63.28  253 |   64.22  248 |   68.08  207  MOUNTAIN WEST
 254  Sacred Heart            =  63.12    1   9   71.02( 205)    0   1  |    0   2  |   63.16  253 |   63.11  257 |   62.99  260 |   53.41  339  METRO
 255  Kent State              =  63.12    1   8   73.48( 145)    0   1  |    0   2  |   62.87  256 |   63.26  254 |   63.87  252 |   64.45  248  MAC
 256  Incarnate Word          =  62.86    3   5   73.51( 144)    0   0  |    0   0  |   62.97  255 |   62.48  260 |   63.07  259 |   66.57  224  SOUTHLAND
 257  Indiana State           =  62.84    6   6   64.67( 322)    0   0  |    0   1  |   62.82  257 |   63.23  255 |   62.18  268 |   63.54  261  MVC
 258  UTEP                    =  62.57    5   5   66.11( 300)    0   0  |    0   0  |   62.69  258 |   62.50  259 |   62.21  267 |   64.89  242  MOUNTAIN WEST
 259  Cal State Northridge    =  62.55    3   4   71.09( 203)    0   0  |    0   0  |   62.49  259 |   62.52  258 |   62.85  261 |   65.11  238  BIG WEST
 260  Fordham                 =  62.41    6   5   58.24( 358)    0   1  |    0   1  |   62.30  262 |   62.19  266 |   63.29  257 |   63.17  265  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 261  San José State          =  62.39    5   5   71.54( 191)    0   2  |    0   3  |   62.45  260 |   62.46  262 |   62.00  271 |   65.58  230  MOUNTAIN WEST
 262  Dartmouth               =  62.37    5   4   60.94( 350)    0   0  |    0   0  |   62.39  261 |   62.46  261 |   62.09  270 |   61.66  280  IVY
 263  Central Michigan        =  62.32    2   8   83.43(  15)    0   3  |    0   4  |   62.03  267 |   61.91  269 |   64.32  246 |   70.37  179  MAC
 264  UL Monroe               =  62.30    1   8   71.30( 197)    0   0  |    0   2  |   62.07  266 |   62.14  267 |   63.57  253 |   60.36  295  SUN BELT
 265  Samford                 =  62.29    2   6   78.14(  60)    0   0  |    0   2  |   62.28  263 |   62.23  264 |   62.48  264 |   63.47  262  SOCON
 266  Denver                  =  62.27    3   7   74.24( 127)    0   1  |    0   2  |   62.00  268 |   62.30  263 |   63.34  256 |   64.14  254  WCC
 267  Stetson                 =  62.18    2   8   75.04( 108)    0   1  |    0   3  |   62.08  265 |   61.89  270 |   63.14  258 |   62.58  270  ATLANTIC SUN
 268  Loyola Maryland         =  62.07    3   6   68.26( 262)    0   0  |    0   0  |   62.14  264 |   62.02  268 |   61.89  273 |   61.58  281  PATRIOT
 269  Norfolk State           =  61.93    3   5   74.45( 119)    0   1  |    0   2  |   61.68  270 |   62.22  265 |   62.47  265 |   69.28  192  MEAC
 270  Hampton                 =  61.84    1   6   72.71( 163)    0   0  |    0   0  |   61.15  276 |   63.78  249 |   61.18  277 |   57.83  308  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 271  IU Indianapolis         =  61.70    3   7   69.14( 245)    0   0  |    0   0  |   61.69  269 |   61.74  271 |   61.68  275 |   62.30  273  HORIZON
 272  East Carolina           =  61.49    3   7   66.49( 295)    0   0  |    0   1  |   61.29  274 |   61.52  274 |   62.26  266 |   63.30  264  AMERICAN
 273  West Georgia            =  61.47    6   2   55.36( 363)    0   0  |    0   1  |   61.35  272 |   61.07  278 |   62.75  262 |   66.79  222  UAC
 274  Western Carolina        =  61.47    7   2   56.79( 362)    0   0  |    0   0  |   61.56  271 |   61.66  272 |   60.75  282 |   62.54  271  SOCON
 275  Tennessee Tech          =  61.44    4   6   65.81( 307)    0   0  |    0   1  |   61.32  273 |   61.54  273 |   61.77  274 |   64.61  246  SOCON
 276  Marist                  =  61.17    3   8   67.29( 284)    0   0  |    0   0  |   61.22  275 |   61.12  276 |   61.02  280 |   59.82  299  METRO
 277  Utah State              =  61.11    2  10   75.61(  96)    0   2  |    0   3  |   61.03  277 |   61.26  275 |   61.15  278 |   60.10  297  PAC-12
 278  Wofford                 =  61.10    4   6   71.86( 183)    0   1  |    0   2  |   60.93  279 |   61.07  277 |   61.91  272 |   65.00  239  SOCON
 279  Alabama A&M             =  60.96    2   5   78.99(  46)    0   1  |    0   3  |   60.77  280 |   60.78  281 |   62.09  269 |   64.95  241  SWAC
 280  Canisius                =  60.74    4   7   70.25( 225)    0   1  |    0   2  |   60.94  278 |   60.79  280 |   59.84  291 |   60.84  292  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 281  Little Rock             =  60.50    2   8   73.96( 135)    0   1  |    0   1  |   60.33  281 |   60.85  279 |   60.56  285 |   63.55  260  UAC
 282  Quinnipiac              =  60.35    2   8   68.05( 267)    0   0  |    0   1  |   60.18  282 |   60.33  284 |   61.12  279 |   63.35  263  METRO
 283  Northwestern State      =  60.27    3   6   80.71(  33)    0   3  |    0   3  |   60.01  286 |   60.66  283 |   60.65  283 |   67.06  217  SOUTHLAND
 284  Jacksonville State      =  60.26    1   5   67.18( 289)    0   0  |    0   0  |   59.93  288 |   60.67  282 |   60.94  281 |   62.36  272  CUSA
 285  UC Riverside            =  60.21    0   7   74.38( 122)    0   0  |    0   0  |   60.03  285 |   59.95  289 |   61.48  276 |   59.24  302  BIG WEST
 286  SIU Edwardsville        =  60.04    3   6   69.79( 231)    0   1  |    0   1  |   60.06  284 |   60.10  285 |   59.83  292 |   63.03  266  OVC
 287  Winthrop                =  59.98    2   7   72.32( 170)    0   0  |    0   2  |   59.92  289 |   60.08  286 |   60.07  289 |   56.03  321  BIG SOUTH
 288  Northern Arizona        =  59.91    0   8   84.84(   8)    0   1  |    0   3  |   60.08  283 |   60.00  287 |   58.99  298 |   60.73  293  BIG SKY
 289  Mercer                  =  59.87    7   2   56.82( 361)    0   0  |    0   1  |   59.74  291 |   59.95  288 |   60.28  288 |   68.30  199  SOCON
 290  Mercyhurst              =  59.84    3   7   64.55( 328)    0   1  |    0   1  |   59.95  287 |   59.52  296 |   59.94  290 |   56.76  314  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 291  UNC Greensboro          =  59.77    3   5   63.89( 333)    0   0  |    0   2  |   59.67  292 |   59.71  291 |   60.30  287 |   59.62  301  SOCON
 292  Jackson State           =  59.75    1   6   74.77( 112)    0   0  |    0   1  |   59.84  290 |   59.71  292 |   59.44  296 |   58.71  306  SWAC
 293  Campbell                =  59.69    2   9   71.85( 184)    0   0  |    0   2  |   59.55  294 |   59.55  295 |   60.58  284 |   62.16  276  CAA
 294  Southeast Missouri Stat =  59.45    3  10   76.46(  83)    0   2  |    0   2  |   59.55  293 |   58.69  307 |   60.41  286 |   64.12  255  OVC
 295  Bethune-Cookman         =  59.40    4   4   60.02( 356)    0   0  |    0   1  |   59.44  295 |   59.68  293 |   58.71  302 |   56.67  316  SWAC
 296  Wright State            =  59.32    1   7   69.33( 240)    0   1  |    0   1  |   59.27  297 |   59.29  298 |   59.56  293 |   57.54  310  HORIZON
 297  Northeastern            =  59.24    3   6   63.54( 337)    0   0  |    0   0  |   59.28  296 |   59.62  294 |   58.36  305 |   57.83  309  CAA
 298  Cornell                 =  59.10    5   6   61.66( 344)    0   1  |    0   2  |   59.02  302 |   59.06  301 |   59.53  294 |   61.45  284  IVY
 299  Cal State Bakersfield   =  59.09    1   8   77.14(  72)    0   2  |    0   3  |   59.13  298 |   59.06  302 |   58.97  299 |   56.75  315  BIG WEST
 300  Morehead State          =  59.06    0  11   69.36( 238)    0   2  |    0   2  |   59.07  299 |   59.28  299 |   58.64  304 |   54.09  332  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 301  South Carolina Upstate  =  58.94    5   4   61.28( 347)    0   0  |    0   1  |   59.05  300 |   59.02  303 |   58.35  306 |   61.24  289  BIG SOUTH
 302  Portland State          =  58.92    0  10   75.24( 106)    0   0  |    0   0  |   59.03  301 |   58.99  304 |   58.31  308 |   53.72  335  BIG SKY
 303  Northern Illinois       =  58.91    3   7   65.55( 310)    0   0  |    0   0  |   58.86  303 |   59.17  300 |   58.64  303 |   59.89  298  HORIZON
 304  South Alabama           =  58.87    3   8   71.37( 196)    0   1  |    0   1  |   58.55  305 |   59.36  297 |   59.37  297 |   64.03  256  SUN BELT
 305  Lipscomb                =  58.62    1   7   78.38(  55)    0   1  |    0   2  |   58.43  306 |   58.61  308 |   59.45  295 |   58.80  305  ATLANTIC SUN
 306  Eastern Illinois        =  58.50    2  11   77.81(  66)    0   1  |    0   2  |   58.70  304 |   58.27  310 |   58.06  310 |   58.20  307  OVC
 307  Omaha                   =  58.42    4   7   70.18( 226)    0   1  |    0   1  |   58.30  307 |   59.72  290 |   56.55  321 |   60.19  296  SUMMIT
 308  Northern Kentucky       =  58.36    2   9   75.73(  91)    0   2  |    0   3  |   58.07  310 |   58.70  306 |   58.95  300 |   62.76  269  HORIZON
 309  Saint Mary's            =  58.31    1  10   72.38( 169)    0   0  |    0   0  |   58.20  309 |   58.28  309 |   58.86  301 |   61.26  287  WCC
 310  Buffalo                 =  58.31    4   7   67.80( 272)    0   0  |    0   1  |   58.29  308 |   58.86  305 |   57.36  314 |   61.50  282  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 311  Georgia State           =  57.33    0  10   72.22( 177)    0   2  |    0   2  |   57.17  314 |   57.15  316 |   58.35  307 |   55.31  328  SUN BELT
 312  Long Island University  =  57.27    2   8   68.95( 251)    0   0  |    0   0  |   57.24  312 |   57.39  311 |   57.12  315 |   55.93  323  NEC
 313  Coppin State            =  57.25    2  11   76.96(  74)    0   2  |    0   3  |   57.33  311 |   57.22  315 |   56.98  317 |   59.21  303  MEAC
 314  Valparaiso              =  57.23    1  10   71.08( 204)    0   1  |    0   2  |   57.23  313 |   57.38  312 |   56.98  318 |   51.44  347  MVC
 315  Utah Tech               =  57.22    2   6   69.41( 236)    0   0  |    0   0  |   57.15  316 |   57.11  318 |   57.74  312 |   60.71  294  BIG SKY
 316  UT Martin               =  57.14    3   8   76.87(  77)    0   0  |    0   3  |   57.05  318 |   57.06  319 |   57.68  313 |   65.24  235  OVC
 317  American University     =  57.10    1   8   69.43( 235)    0   0  |    0   1  |   57.10  317 |   57.11  317 |   57.07  316 |   53.59  337  PATRIOT
 318  Maryland Eastern Shore  =  57.10    1  10   82.12(  22)    0   0  |    0   4  |   56.80  319 |   57.27  314 |   58.02  311 |   61.84  278  MEAC
 319  Kennesaw State          =  57.07    2   6   68.34( 261)    0   0  |    0   1  |   56.68  320 |   57.34  313 |   58.26  309 |   61.25  288  CUSA
 320  Rider                   =  56.89    3   6   64.66( 323)    0   0  |    0   0  |   57.15  315 |   56.30  321 |   56.87  319 |   56.30  318  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 321  Grambling               =  56.40    1  10   79.20(  43)    0   1  |    0   3  |   56.57  321 |   56.23  322 |   55.99  325 |   57.47  311  SWAC
 322  UMass Lowell            =  56.10    6   5   56.92( 360)    0   0  |    0   0  |   55.78  324 |   56.44  320 |   56.85  320 |   57.39  312  AM. EAST
 323  Tennessee State         =  55.97    4   7   70.27( 224)    0   2  |    0   3  |   56.05  322 |   55.69  325 |   56.15  323 |   61.43  285  OVC
 324  Arkansas-Pine Bluff     =  55.76    1   8   78.22(  58)    0   0  |    0   1  |   55.93  323 |   55.68  326 |   55.18  330 |   56.23  319  SWAC
 325  Texas A&M-Corpus Christ =  55.70    2   4   71.75( 188)    0   1  |    0   1  |   55.55  325 |   56.19  323 |   55.45  327 |   55.97  322  SOUTHLAND
 326  SE Louisiana            =  55.56    2   7   80.95(  32)    0   3  |    0   3  |   55.43  327 |   55.68  327 |   55.91  326 |   56.12  320  SOUTHLAND
 327  Alabama State           =  55.55    0   6   74.11( 128)    0   0  |    0   1  |   55.43  328 |   55.48  330 |   56.22  322 |   55.43  326  SWAC
 328  Boston University       =  55.53    2   9   61.77( 343)    0   0  |    0   0  |   55.42  329 |   55.50  329 |   56.06  324 |   53.73  334  PATRIOT
 329  New Haven               =  55.49    2   8   64.65( 324)    0   1  |    0   1  |   55.51  326 |   55.57  328 |   55.20  329 |   51.34  349  NEC
 330  Manhattan               =  55.30    2   7   62.69( 339)    0   0  |    0   0  |   55.13  330 |   55.92  324 |   54.87  332 |   56.47  317  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 331  Lafayette               =  54.77    1   8   61.94( 342)    0   0  |    0   2  |   54.99  331 |   54.22  332 |   54.86  333 |   51.82  344  PATRIOT
 332  Houston Christian       =  54.66    0  10   76.37(  84)    0   0  |    0   1  |   54.56  332 |   54.53  331 |   55.34  328 |   52.47  342  SOUTHLAND
 333  Merrimack               =  53.63    0  10   70.39( 219)    0   0  |    0   0  |   53.41  333 |   53.46  334 |   54.88  331 |   54.69  330  METRO
 334  Evansville              =  53.59    1  11   68.24( 263)    0   2  |    0   2  |   53.39  334 |   53.76  333 |   54.14  335 |   54.93  329  MVC
 335  North Dakota            =  53.41    2   6   67.69( 275)    0   1  |    0   1  |   53.32  336 |   53.41  335 |   53.82  336 |   57.02  313  SUMMIT
 336  Florida A&M             =  53.34    0   7   73.17( 154)    0   0  |    0   1  |   53.10  337 |   53.34  337 |   54.37  334 |   49.63  353  SWAC
 337  Cal Poly                =  53.24    1   6   75.41(  99)    0   2  |    0   2  |   53.37  335 |   53.20  338 |   52.74  337 |   55.40  327  BIG WEST
 338  Queens University       =  52.92    2   7   64.19( 330)    0   1  |    0   2  |   52.85  338 |   53.37  336 |   52.43  338 |   54.31  331  ATLANTIC SUN
 339  Saint Peter's           =  52.56    1   8   74.63( 115)    0   0  |    0   1  |   52.51  339 |   52.75  339 |   52.42  339 |   52.03  343  METRO
 340  Long Beach State        =  52.30    0   9   77.21(  69)    0   0  |    0   1  |   52.30  340 |   52.33  340 |   52.22  340 |   53.49  338  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 341  Le Moyne                =  51.14    2   8   71.76( 187)    0   2  |    0   3  |   51.25  341 |   50.48  343 |   51.89  341 |   51.61  346  NEC
 342  West Florida            =  50.94    2   7   64.67( 321)    0   0  |    0   0  |   50.90  342 |   50.96  341 |   51.08  344 |   52.74  340  ATLANTIC SUN
 343  Alcorn State            =  50.79    0   5   83.12(  18)    0   1  |    0   2  |   50.61  344 |   50.68  342 |   51.73  342 |   55.73  325  SWAC
 344  Morgan State            =  50.62    0  11   84.33(  10)    0   3  |    0   4  |   50.69  343 |   50.26  344 |   51.01  345 |   49.29  354  MEAC
 345  Stonehill               =  50.31    1   8   69.88( 229)    0   1  |    0   1  |   50.48  345 |   49.61  347 |   50.93  346 |   53.69  336  NEC
 346  Gardner-Webb            =  50.00    0   9   65.34( 313)    0   0  |    0   2  |   49.89  346 |   50.02  346 |   50.40  348 |   47.97  357  BIG SOUTH
 347  Colgate                 =  49.93    2   6   62.32( 340)    0   0  |    0   0  |   49.72  347 |   50.03  345 |   50.60  347 |   55.91  324  PATRIOT
 348  Mount St. Mary's        =  49.70    2   9   73.97( 134)    0   2  |    0   3  |   49.41  348 |   49.49  348 |   51.34  343 |   59.10  304  METRO
 349  UNC Asheville           =  49.09    2   8   63.95( 332)    0   0  |    0   1  |   48.97  349 |   49.33  349 |   49.12  349 |   53.77  333  BIG SOUTH
 350  Central Connecticut     =  48.12    3   9   65.52( 312)    0   0  |    0   0  |   48.42  350 |   47.51  351 |   47.96  350 |   51.69  345  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 351  Presbyterian            =  47.24    0   8   69.08( 246)    0   0  |    0   0  |   47.34  351 |   47.32  352 |   46.63  354 |   40.90  362  BIG SOUTH
 352  Delaware State          =  47.02    1   9   72.41( 168)    0   0  |    0   0  |   46.61  353 |   47.98  350 |   46.95  353 |   52.49  341  MEAC
 353  South Carolina State    =  46.91    4   8   60.45( 355)    0   0  |    0   1  |   46.97  352 |   46.53  355 |   47.36  352 |   51.18  350  MEAC
 354  Texas Southern          =  46.61    0  12   84.27(  11)    0   3  |    0   3  |   46.29  354 |   46.90  353 |   47.42  351 |   50.45  352  SWAC
 355  North Carolina Central  =  46.33    0  11   76.83(  78)    0   1  |    0   3  |   46.09  355 |   46.73  354 |   46.59  355 |   51.37  348  MEAC
 356  Bellarmine              =  44.08    0   9   76.32(  85)    0   2  |    0   2  |   44.11  356 |   43.81  357 |   44.48  356 |   39.68  363  ATLANTIC SUN
 357  Charleston Southern     =  43.93    1  11   68.02( 269)    0   0  |    0   0  |   43.73  357 |   44.22  356 |   44.25  357 |   50.55  351  BIG SOUTH
 358  Chicago State           =  43.11    1  10   71.94( 181)    0   1  |    0   2  |   42.87  358 |   43.20  358 |   43.97  358 |   49.12  355  NEC
 359  Prairie View A&M        =  42.18    0   5   77.76(  67)    0   1  |    0   1  |   42.07  359 |   41.96  361 |   43.10  360 |   43.43  360  SWAC
 360  LSU New Orleans         =  42.03    0  11   70.28( 223)    0   0  |    0   1  |   41.38  361 |   42.88  359 |   43.29  359 |   43.92  359  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.58]                                               [  3.57]       [  3.57]       [  3.67]       [  2.90]
 361  Niagara                 =  41.70    1   9   65.23( 316)    0   1  |    0   1  |   41.40  360 |   41.99  360 |   42.42  361 |   45.06  358  METRO
 362  Wagner                  =  39.80    0   9   72.31( 172)    0   0  |    0   2  |   39.14  362 |   40.43  362 |   41.51  362 |   48.22  356  NEC
 363  Mississippi Valley Stat =  37.98    0  11   64.09( 331)    0   0  |    0   0  |   37.30  363 |   39.14  363 |   38.73  363 |   42.02  361  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.84     16   LSU
   2  BIG TEN                     96.56     18   Michigan
   3  ACC                         90.06     18   Notre Dame
   4  BIG 12                      88.50     16   TCU
   5  BIG EAST                    84.72     11   UConn
   6  PAC-12                      75.87      9   Gonzaga
   7  IVY                         75.13      8   Columbia
   8  A10                         74.84     14   Rhode Island
   9  AMERICAN                    74.22     13   Rice
  10  WCC                         71.82     10   Santa Clara
  11  BIG SKY                     70.86     11   Montana State
  12  SUN BELT                    70.72     14   James Madison
  13  MOUNTAIN WEST               69.81     10   UNLV
  14  MAC                         69.66     12   Miami (OH)
  15  MVC                         69.64     11   Illinois State
  16  SUMMIT                      69.44      8   South Dakota State
  17  CUSA                        69.02     10   Missouri State
  18  UAC                         68.46      9   Abilene Christian
  19  CAA                         68.06     13   Monmouth
  20  AM. EAST                    67.08      9   UMBC
  21  BIG WEST                    66.56     12   UC Irvine
  22  HORIZON                     65.93     12   Green Bay
  23  SOCON                       64.72      9   Chattanooga
  24  PATRIOT                     63.60     10   Army
  25  OVC                         61.90      9   Southern Indiana
  26  ATLANTIC SUN                60.77      8   Florida Gulf Coast
  27  SOUTHLAND                   60.20     12   East Texas A&M
  28  METRO                       59.67     13   Fairfield
  29  BIG SOUTH                   57.93      9   High Point
  30  MEAC                        54.94      8   Howard
  31  SWAC                        53.70     12   Southern
  32  NEC                         52.64      9   Fairleigh Dickinson
```
