# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-17. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 17 Thursday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.53 = 8.5 points. The chance of winning is about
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
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
   1  Michigan                = 121.91   11   0   80.64(  37)    3   0  |    5   0  |  122.13    1 |  121.49    1 |  121.80    1 |  112.63    4  BIG TEN
   2  LSU                     = 120.92   13   0   66.48( 292)    0   0  |    2   0  |  121.41    2 |  120.48    3 |  119.66    3 |  115.87    3  SEC
   3  South Carolina          = 120.85   13   0   86.50(   6)    5   0  |    7   0  |  120.95    3 |  120.76    2 |  120.57    2 |  120.01    1  SEC
   4  Texas                   = 116.04   13   0   72.92( 149)    3   0  |    3   0  |  115.83    4 |  116.55    4 |  116.00    4 |  117.12    2  SEC
   5  UConn                   = 114.71    9   4  101.05(   1)    5   4  |    5   4  |  114.81    5 |  114.80    5 |  114.07    5 |  110.73    6  BIG EAST
   6  USC                     = 111.44   11   1   80.88(  35)    2   1  |    4   1  |  111.89    6 |  111.32    6 |  109.74    6 |  102.88   12  BIG TEN
   7  Notre Dame              = 108.08   11   0   80.09(  42)    2   0  |    3   0  |  108.31    7 |  108.07    7 |  107.05    7 |  107.12    7  ACC
   8  Duke                    = 106.65    7   3   86.85(   5)    1   2  |    2   3  |  106.75    8 |  106.65    8 |  106.19    9 |  103.42   11  ACC
   9  UCLA                    = 106.55   10   1   81.44(  29)    1   1  |    4   1  |  106.55    9 |  106.38    9 |  106.84    8 |  111.43    5  BIG TEN
  10  Kentucky                = 106.13   12   0   68.10( 265)    1   0  |    3   0  |  106.17   10 |  106.34   10 |  105.57   10 |  105.26    8  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
  11  Louisville              = 105.33   13   2   69.66( 224)    1   2  |    2   2  |  105.38   11 |  105.30   11 |  105.13   11 |  103.46    9  ACC
  12  Tennessee               = 104.57   11   3   71.57( 181)    0   2  |    0   3  |  104.80   12 |  104.13   14 |  104.44   12 |   95.35   28  SEC
  13  Oklahoma                = 104.41   11   2   71.71( 176)    1   1  |    3   2  |  104.49   14 |  104.60   12 |  103.74   13 |  101.21   15  SEC
  14  Illinois                = 104.21   10   0   68.91( 249)    0   0  |    1   0  |  104.63   13 |  103.89   15 |  103.01   16 |   96.76   25  BIG TEN
  15  Maryland                = 104.11    9   3   75.92(  90)    0   3  |    1   3  |  104.12   15 |  104.56   13 |  103.24   15 |   99.47   20  BIG TEN
  16  Iowa                    = 103.77   11   1   78.71(  52)    2   1  |    4   1  |  103.87   16 |  103.74   16 |  103.38   14 |  103.43   10  BIG TEN
  17  TCU                     = 102.88   13   1   69.11( 245)    0   1  |    1   1  |  103.06   17 |  103.07   17 |  101.76   18 |  101.97   14  BIG 12
  18  Vanderbilt              = 102.62   10   2   67.91( 271)    0   2  |    0   2  |  102.67   18 |  102.74   18 |  102.22   17 |   99.09   21  SEC
  19  Ohio State              = 102.21   10   2   74.82( 106)    0   2  |    1   2  |  102.38   19 |  102.27   19 |  101.37   19 |  100.71   18  BIG TEN
  20  Nebraska                = 100.95   10   1   64.47( 330)    0   1  |    0   1  |  101.18   20 |  101.02   20 |   99.84   21 |   96.26   26  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
  21  Washington              = 100.62   11   1   73.63( 134)    1   1  |    1   1  |  100.92   21 |   99.75   21 |  100.97   20 |   96.96   24  BIG TEN
  22  Oklahoma State          =  99.24   10   4   75.23( 100)    0   3  |    1   3  |   99.24   23 |   99.23   23 |   99.26   22 |   90.07   42  BIG 12
  23  Baylor                  =  99.23   11   1   65.35( 312)    0   1  |    0   1  |   99.36   22 |   99.24   22 |   98.65   24 |   93.79   33  BIG 12
  24  Michigan State          =  99.06   11   1   66.86( 290)    0   0  |    0   1  |   99.10   24 |   99.06   24 |   98.93   23 |   98.23   22  BIG TEN
  25  Minnesota               =  98.25   13   0   73.55( 135)    0   0  |    0   0  |   98.28   25 |   98.13   26 |   98.32   26 |  102.24   13  BIG TEN
  26  West Virginia           =  97.95   11   1   77.23(  65)    0   1  |    0   1  |   97.85   27 |   97.86   27 |   98.61   25 |  100.98   17  BIG 12
  27  North Carolina          =  97.91   11   3   81.23(  34)    0   3  |    2   3  |   97.80   28 |   98.17   25 |   97.88   27 |   99.72   19  ACC
  28  Virginia Tech           =  97.84   12   0   69.87( 221)    3   0  |    3   0  |   97.87   26 |   97.79   28 |   97.80   28 |  100.99   16  ACC
  29  Alabama                 =  96.10   12   2   60.04( 357)    0   0  |    0   1  |   95.95   30 |   96.16   29 |   96.59   30 |   90.18   40  SEC
  30  Ole Miss                =  95.96   10   1   65.34( 314)    0   1  |    1   1  |   95.99   29 |   95.44   30 |   96.84   29 |   97.85   23  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
  31  Mississippi State       =  95.09   11   1   70.89( 201)    0   1  |    2   1  |   95.15   31 |   95.29   31 |   94.42   32 |   94.24   31  SEC
  32  NC State                =  94.84    9   5   83.04(  21)    0   2  |    0   4  |   94.94   32 |   94.73   32 |   94.65   31 |   91.85   36  ACC
  33  Miami                   =  93.25   10   3   71.76( 175)    0   3  |    1   3  |   93.58   33 |   92.50   33 |   93.20   34 |   90.47   39  ACC
  34  Oregon                  =  92.76   10   4   77.90(  60)    0   1  |    1   2  |   92.75   34 |   92.47   34 |   93.38   33 |   89.87   43  BIG TEN
  35  Indiana                 =  92.10   11   2   71.22( 191)    0   0  |    0   1  |   92.28   35 |   92.25   35 |   91.04   36 |   86.71   50  BIG TEN
  36  Arizona State           =  91.98   14   0   69.34( 236)    0   0  |    0   0  |   92.01   36 |   91.99   36 |   91.80   35 |   94.36   29  BIG 12
  37  Butler                  =  91.14   13   0   68.21( 260)    0   0  |    0   0  |   91.43   37 |   91.22   37 |   89.81   41 |   88.04   44  BIG EAST
  38  California              =  90.93   12   0   71.37( 186)    0   0  |    0   0  |   91.09   38 |   91.00   38 |   90.15   38 |   94.10   32  ACC
  39  BYU                     =  90.38   12   2   70.71( 206)    0   0  |    0   0  |   90.49   39 |   90.22   41 |   90.22   37 |   86.18   52  BIG 12
  40  Clemson                 =  90.31   12   2   66.35( 295)    0   2  |    0   2  |   90.39   40 |   90.36   39 |   89.90   40 |   91.42   37  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
  41  St. John's              =  90.11   10   3   73.77( 130)    0   2  |    0   2  |   90.31   41 |   90.34   40 |   88.83   46 |   84.26   65  BIG EAST
  42  Columbia                =  90.09   11   3   83.50(  17)    0   3  |    0   3  |   90.05   42 |   90.18   42 |   90.06   39 |   94.27   30  IVY
  43  Wisconsin               =  89.50    9   4   67.58( 276)    0   1  |    0   2  |   89.61   43 |   89.56   44 |   88.98   44 |   80.61   91  BIG TEN
  44  Colorado                =  89.02   12   0   70.29( 214)    0   0  |    2   0  |   89.00   44 |   88.97   46 |   89.18   42 |   95.96   27  BIG 12
  45  Georgia                 =  88.99   10   3   69.45( 231)    0   0  |    0   2  |   88.96   45 |   89.00   45 |   89.06   43 |   87.54   45  SEC
  46  Virginia                =  88.91    9   4   73.10( 143)    0   1  |    0   2  |   88.77   46 |   89.95   43 |   87.56   51 |   84.59   61  ACC
  47  Syracuse                =  88.71   10   1   70.27( 215)    1   0  |    2   0  |   88.70   47 |   88.65   47 |   88.87   45 |   93.36   34  ACC
  48  Princeton               =  88.59   11   3   81.79(  25)    0   1  |    0   1  |   88.61   48 |   88.53   48 |   88.59   48 |   91.12   38  IVY
  49  Iowa State              =  88.09   11   2   66.16( 304)    0   2  |    0   2  |   88.00   50 |   88.00   50 |   88.63   47 |   92.05   35  BIG 12
  50  Utah                    =  88.03    9   3   69.40( 235)    0   1  |    0   2  |   88.09   49 |   88.04   49 |   87.75   49 |   83.17   71  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
  51  Texas Tech              =  87.62    9   3   73.72( 131)    0   0  |    0   2  |   87.67   51 |   87.50   53 |   87.60   50 |   90.14   41  BIG 12
  52  Rhode Island            =  87.46    6   5   79.47(  46)    0   0  |    0   4  |   87.50   52 |   87.63   52 |   86.94   56 |   83.00   74  A10
  53  Montana State           =  87.38    4   3   83.46(  18)    0   2  |    0   2  |   87.47   53 |   87.41   54 |   86.93   57 |   83.81   68  BIG SKY
  54  Fairfield               =  87.29    8   4   80.11(  41)    0   0  |    1   2  |   87.33   54 |   87.27   55 |   87.14   55 |   85.64   57  METRO
  55  Florida State           =  87.24   11   2   71.14( 194)    0   1  |    1   1  |   87.29   55 |   87.09   57 |   87.33   54 |   86.11   53  ACC
  56  Villanova               =  87.12    7   6   84.35(  13)    0   2  |    0   4  |   87.17   57 |   87.18   56 |   86.81   58 |   86.89   48  BIG EAST
  57  Harvard                 =  87.01    8   5   81.77(  26)    0   2  |    1   3  |   87.28   56 |   86.71   58 |   86.37   60 |   85.66   56  IVY
  58  Florida                 =  86.99    8   4   74.06( 121)    0   0  |    0   2  |   86.72   59 |   87.82   51 |   86.58   59 |   84.54   62  SEC
  59  Kansas State            =  86.69   11   3   72.53( 161)    0   1  |    0   2  |   86.85   58 |   85.89   62 |   87.45   52 |   86.95   47  BIG 12
  60  South Dakota State      =  86.35    5   5   87.06(   3)    0   3  |    0   3  |   86.38   61 |   86.51   59 |   85.93   61 |   85.36   58  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
  61  James Madison           =  86.32    8   5   73.96( 125)    0   0  |    0   2  |   86.44   60 |   85.48   65 |   87.36   53 |   82.36   78  SUN BELT
  62  Rutgers                 =  86.21   12   2   66.28( 298)    0   1  |    1   1  |   86.33   62 |   86.40   60 |   85.36   65 |   84.18   66  BIG TEN
  63  Auburn                  =  85.84   10   2   74.31( 113)    0   0  |    1   1  |   85.90   63 |   85.94   61 |   85.38   64 |   87.30   46  SEC
  64  Kansas                  =  85.78    9   4   74.26( 116)    0   2  |    0   2  |   85.80   65 |   85.69   64 |   85.83   62 |   84.35   63  BIG 12
  65  Green Bay               =  85.70    7   3   81.35(  31)    0   2  |    2   2  |   85.81   64 |   85.83   63 |   84.96   66 |   84.67   60  HORIZON
  66  Miami (OH)              =  85.46    8   2   73.12( 141)    0   1  |    0   1  |   85.62   66 |   85.41   66 |   84.86   67 |   84.69   59  MAC
  67  Richmond                =  85.13   10   2   70.56( 208)    0   0  |    1   1  |   85.05   67 |   85.01   67 |   85.71   63 |   86.83   49  A10
  68  Rice                    =  84.10   10   2   71.29( 188)    0   0  |    0   1  |   84.23   68 |   84.02   71 |   83.69   71 |   86.65   51  AMERICAN
  69  Louisiana Tech          =  84.09    9   3   69.21( 240)    0   0  |    0   2  |   84.12   69 |   84.13   69 |   83.87   69 |   83.07   73  SUN BELT
  70  Davidson                =  84.03    6   7   79.17(  48)    0   2  |    0   5  |   83.91   70 |   84.05   70 |   84.51   68 |   77.32  111  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
  71  South Florida           =  83.93    9   3   72.42( 164)    0   0  |    0   0  |   83.80   71 |   84.32   68 |   83.77   70 |   83.42   70  AMERICAN
  72  UNLV                    =  83.44    6   5   81.31(  33)    0   2  |    0   4  |   83.61   72 |   83.42   73 |   82.80   74 |   82.04   80  MOUNTAIN WEST
  73  Idaho                   =  83.29    9   1   68.19( 261)    0   0  |    0   0  |   83.18   73 |   83.82   72 |   82.77   75 |   83.14   72  BIG SKY
  74  Seton Hall              =  83.12    6   8   85.23(   9)    0   2  |    1   5  |   83.14   74 |   83.10   74 |   83.05   72 |   81.41   84  BIG EAST
  75  Illinois State          =  82.93    8   3   74.63( 110)    0   0  |    0   1  |   83.08   75 |   83.02   75 |   82.07   78 |   81.07   87  MVC
  76  Saint Joseph's          =  82.85    4   5   85.42(   8)    0   2  |    0   3  |   82.97   76 |   82.87   76 |   82.32   77 |   81.35   85  A10
  77  Arizona                 =  82.61   10   2   72.30( 168)    0   2  |    0   2  |   82.61   77 |   82.52   77 |   82.72   76 |   85.91   54  BIG 12
  78  Gonzaga                 =  82.19    7   5   76.18(  88)    0   0  |    0   2  |   82.06   81 |   82.10   80 |   82.95   73 |   81.65   83  PAC-12
  79  Pennsylvania            =  82.08    7   3   74.99( 104)    0   1  |    0   2  |   82.17   79 |   82.25   78 |   81.41   81 |   82.97   75  IVY
  80  Abilene Christian       =  81.97    7   1   68.23( 259)    0   1  |    0   1  |   82.11   80 |   82.11   79 |   81.10   85 |   81.28   86  UAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
  81  Missouri                =  81.82   10   4   67.46( 282)    0   1  |    0   1  |   81.97   82 |   81.68   81 |   81.40   83 |   79.84   96  SEC
  82  Murray State            =  81.66    8   4   69.43( 233)    0   0  |    0   2  |   81.78   83 |   81.53   84 |   81.41   82 |   79.24   98  MVC
  83  Georgia Tech            =  81.62    6   7   81.33(  32)    0   1  |    1   6  |   81.70   84 |   81.61   82 |   81.31   84 |   78.97  100  ACC
  84  Pittsburgh              =  81.45    9   2   60.53( 355)    0   0  |    0   0  |   82.53   78 |   80.28   92 |   78.96   99 |   72.29  154  ACC
  85  George Mason            =  81.43   10   4   75.88(  91)    0   1  |    0   2  |   81.44   86 |   81.35   85 |   81.55   79 |   84.29   64  A10
  86  Portland                =  81.25    5   5   77.53(  63)    0   0  |    0   3  |   81.45   85 |   81.32   86 |   80.29   87 |   75.59  126  WCC
  87  Creighton               =  80.92    6   5   80.40(  38)    0   2  |    0   2  |   80.81   87 |   81.54   83 |   80.24   89 |   80.52   93  BIG EAST
  88  North Dakota State      =  80.88    3   6   81.35(  30)    0   0  |    0   1  |   80.79   88 |   80.79   88 |   81.45   80 |   77.52  108  SUMMIT
  89  Oregon State            =  80.82    6   4   78.96(  49)    0   1  |    2   1  |   80.78   89 |   80.77   89 |   81.09   86 |   81.99   81  PAC-12
  90  Santa Clara             =  80.66    8   3   76.86(  73)    0   1  |    0   2  |   80.61   90 |   81.11   87 |   80.02   90 |   85.80   55  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
  91  Fresno State            =  80.34    9   1   67.54( 278)    0   0  |    0   1  |   80.41   92 |   80.24   93 |   80.26   88 |   81.00   88  PAC-12
  92  Temple                  =  80.29    8   2   78.00(  57)    0   0  |    0   1  |   80.47   91 |   80.40   90 |   79.29   95 |   84.13   67  AMERICAN
  93  Tulane                  =  79.99    9   1   61.15( 348)    0   0  |    0   1  |   80.15   93 |   80.37   91 |   78.63  101 |   80.25   94  AMERICAN
  94  Georgetown              =  79.85    7   7   73.25( 138)    0   0  |    0   3  |   80.04   95 |   79.50   94 |   79.71   92 |   73.99  140  BIG EAST
  95  Arkansas                =  79.72   10   1   66.69( 291)    0   0  |    0   0  |   80.13   94 |   78.87   99 |   79.52   94 |   82.44   77  SEC
  96  Missouri State          =  79.32    8   4   72.39( 166)    0   1  |    0   1  |   79.56   96 |   79.16   96 |   78.60  102 |   77.29  113  CUSA
  97  Stanford                =  78.95    6   7   83.05(  20)    0   1  |    0   4  |   78.69  102 |   79.35   95 |   79.28   96 |   83.76   69  ACC
  98  Marshall                =  78.87    8   3   73.16( 140)    0   2  |    0   2  |   78.90   99 |   78.91   98 |   78.67  100 |   82.85   76  SUN BELT
  99  Cincinnati              =  78.76    9   4   71.93( 174)    0   1  |    0   1  |   78.71  101 |   78.39  105 |   79.65   93 |   79.96   95  BIG 12
 100  San Francisco           =  78.68    8   2   72.98( 148)    0   0  |    0   2  |   78.91   98 |   78.25  107 |   78.46  105 |   81.96   82  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 101  Houston                 =  78.64    9   4   68.03( 267)    0   2  |    0   2  |   78.92   97 |   78.54  103 |   77.60  109 |   78.04  103  BIG 12
 102  Purdue                  =  78.63    8   3   66.25( 300)    0   1  |    0   1  |   78.49  105 |   78.33  106 |   79.79   91 |   82.07   79  BIG TEN
 103  Northern Colorado       =  78.60    5   4   79.84(  43)    0   2  |    0   3  |   78.57  103 |   78.69  100 |   78.55  103 |   77.82  106  BIG SKY
 104  Northwestern            =  78.57    8   5   75.59(  93)    0   0  |    1   1  |   78.50  104 |   78.45  104 |   79.07   97 |   79.19   99  BIG TEN
 105  Army                    =  78.56    7   3   75.33(  95)    0   0  |    0   1  |   78.75  100 |   78.67  101 |   77.57  110 |   78.96  101  PATRIOT
 106  Marquette               =  78.49    6   7   76.75(  77)    0   2  |    0   4  |   78.47  106 |   78.59  102 |   78.41  106 |   76.26  119  BIG EAST
 107  Tulsa                   =  78.48    8   2   61.09( 349)    1   0  |    1   0  |   78.11  108 |   79.00   97 |   79.06   98 |   75.66  125  AMERICAN
 108  Massachusetts           =  78.17    5   6   76.37(  87)    0   2  |    0   2  |   78.27  107 |   78.03  108 |   78.03  107 |   75.44  127  MAC
 109  Colorado State          =  77.98    8   4   65.35( 313)    0   0  |    0   2  |   77.93  109 |   77.80  110 |   78.52  104 |   76.84  114  PAC-12
 110  Loyola Marymount        =  77.73    8   3   71.03( 197)    0   0  |    0   1  |   77.89  110 |   77.92  109 |   76.66  121 |   79.73   97  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 111  San Diego State         =  77.46    6   6   72.66( 156)    0   0  |    0   2  |   77.36  112 |   77.46  112 |   77.91  108 |   76.68  116  PAC-12
 112  Toledo                  =  77.43    6   4   74.35( 111)    0   2  |    0   2  |   77.48  111 |   77.44  113 |   77.20  113 |   76.43  117  MAC
 113  Middle Tennessee        =  77.30    8   4   76.44(  84)    0   1  |    0   1  |   77.30  114 |   77.19  114 |   77.53  111 |   80.63   90  CUSA
 114  Wake Forest             =  77.25    8   5   66.09( 305)    0   0  |    0   2  |   77.30  113 |   77.03  115 |   77.48  112 |   75.08  130  ACC
 115  UC San Diego            =  77.20    6   2   70.01( 220)    0   1  |    0   1  |   77.08  117 |   77.56  111 |   77.03  115 |   78.87  102  BIG WEST
 116  Grand Canyon            =  77.01    8   3   72.56( 159)    0   0  |    1   0  |   77.19  116 |   76.91  116 |   76.39  124 |   80.59   92  MOUNTAIN WEST
 117  Southern Indiana        =  76.99    2   7   85.16(  10)    0   2  |    0   3  |   77.20  115 |   76.57  122 |   76.85  118 |   72.10  160  OVC
 118  Belmont                 =  76.80    4   7   81.74(  27)    0   2  |    0   5  |   76.68  121 |   76.91  117 |   77.13  114 |   76.36  118  MVC
 119  DePaul                  =  76.72   10   5   69.33( 237)    0   2  |    0   3  |   76.87  119 |   76.81  118 |   75.92  126 |   76.75  115  BIG EAST
 120  UIC                     =  76.63    9   3   70.35( 212)    0   1  |    0   2  |   76.63  122 |   76.70  121 |   76.53  122 |   77.30  112  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 121  UC Santa Barbara        =  76.62    6   3   68.35( 257)    0   0  |    0   1  |   76.95  118 |   76.28  123 |   75.79  127 |   74.54  133  BIG WEST
 122  UC Irvine               =  76.58    6   4   67.62( 274)    0   1  |    0   1  |   76.72  120 |   76.09  124 |   76.92  117 |   74.16  137  BIG WEST
 123  Southern Miss           =  76.55    8   3   67.60( 275)    0   0  |    0   1  |   76.43  123 |   76.73  120 |   76.72  120 |   76.17  122  SUN BELT
 124  Xavier                  =  76.24    6   5   74.30( 114)    0   0  |    0   1  |   76.36  125 |   76.80  119 |   74.67  134 |   74.31  136  BIG EAST
 125  North Texas             =  76.13    5   3   70.90( 200)    0   2  |    0   2  |   75.99  128 |   76.01  125 |   76.94  116 |   77.91  104  AMERICAN
 126  Texas State             =  76.01   12   0   59.10( 360)    0   0  |    0   0  |   76.26  126 |   75.92  126 |   75.13  132 |   77.44  109  PAC-12
 127  Monmouth                =  75.94    7   3   69.31( 238)    0   1  |    0   1  |   76.38  124 |   75.87  127 |   74.18  140 |   75.15  128  CAA
 128  Ball State              =  75.93    3   7   80.72(  36)    0   3  |    0   3  |   75.83  130 |   75.69  130 |   76.79  119 |   74.36  135  MAC
 129  Liberty                 =  75.80    3   6   79.52(  45)    0   0  |    0   1  |   76.16  127 |   75.28  134 |   75.21  130 |   72.23  157  CUSA
 130  UTSA                    =  75.70    4   6   78.73(  51)    0   2  |    0   2  |   75.66  132 |   75.62  131 |   76.02  125 |   74.72  132  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 131  Washington State        =  75.62    4   9   81.46(  28)    0   1  |    0   4  |   75.97  129 |   75.33  133 |   74.67  135 |   70.63  178  PAC-12
 132  Memphis                 =  75.54    8   3   75.31(  96)    0   1  |    1   2  |   75.67  131 |   75.84  128 |   74.44  137 |   80.81   89  AMERICAN
 133  Pepperdine              =  75.45    5   5   72.44( 163)    0   0  |    0   1  |   75.58  133 |   74.98  137 |   75.76  128 |   73.32  145  WCC
 134  Boston College          =  75.43    8   5   70.75( 205)    0   0  |    1   2  |   75.58  134 |   74.54  141 |   76.45  123 |   74.52  134  ACC
 135  George Washington       =  75.42    6   5   70.31( 213)    0   0  |    0   1  |   75.50  135 |   75.38  132 |   75.17  131 |   72.18  159  A10
 136  California Baptist      =  75.28    7   4   72.87( 151)    0   0  |    0   1  |   75.39  136 |   75.72  129 |   73.97  143 |   77.35  110  BIG WEST
 137  UCF                     =  75.22   11   3   64.71( 324)    0   0  |    0   0  |   75.16  139 |   75.20  135 |   75.47  129 |   77.86  105  BIG 12
 138  Eastern Washington      =  75.14    5   4   74.34( 112)    0   0  |    0   1  |   75.34  137 |   74.96  138 |   74.62  136 |   72.24  156  BIG SKY
 139  Florida Gulf Coast      =  75.02    5   6   77.65(  61)    0   2  |    0   3  |   75.32  138 |   74.82  139 |   74.11  142 |   73.36  144  ATLANTIC SUN
 140  Elon                    =  74.95    6   4   71.58( 180)    0   0  |    0   2  |   75.07  140 |   74.82  140 |   74.69  133 |   72.71  150  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 141  SMU                     =  74.91    8   5   71.25( 190)    0   0  |    1   2  |   75.00  141 |   75.12  136 |   74.15  141 |   74.76  131  ACC
 142  Jacksonville            =  74.41    2   5   82.52(  23)    0   0  |    0   3  |   74.47  143 |   74.41  142 |   74.19  139 |   71.95  162  ATLANTIC SUN
 143  High Point              =  74.41    6   6   69.78( 222)    0   0  |    0   0  |   74.80  142 |   73.93  145 |   73.62  146 |   71.42  168  BIG SOUTH
 144  Texas A&M               =  74.11    9   4   64.47( 331)    0   1  |    0   2  |   74.04  145 |   74.11  143 |   74.44  138 |   77.79  107  SEC
 145  Dayton                  =  74.05    6   4   72.01( 173)    0   0  |    0   1  |   74.06  144 |   74.11  144 |   73.90  144 |   74.07  139  A10
 146  Youngstown State        =  73.73    3   5   74.25( 118)    0   1  |    0   2  |   73.82  146 |   73.85  146 |   73.12  150 |   70.14  182  HORIZON
 147  Austin Peay             =  73.60    5   4   65.59( 309)    0   0  |    0   0  |   73.57  151 |   73.55  147 |   73.80  145 |   69.15  193  UAC
 148  New Mexico State        =  73.52    8   4   67.94( 269)    0   0  |    0   0  |   73.57  150 |   73.48  149 |   73.37  147 |   69.84  185  CUSA
 149  Stony Brook             =  73.51    7   2   69.46( 228)    0   0  |    0   1  |   73.67  148 |   73.54  148 |   72.76  153 |   75.12  129  CAA
 150  St. Thomas              =  73.43    5   5   72.92( 150)    0   1  |    0   1  |   73.63  149 |   73.33  150 |   72.70  155 |   72.05  161  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 151  Lehigh                  =  73.37    4   6   79.37(  47)    0   2  |    0   2  |   73.67  147 |   73.29  151 |   72.24  161 |   72.88  148  PATRIOT
 152  Binghamton              =  73.00    7   5   75.49(  94)    0   0  |    0   0  |   73.01  153 |   73.00  153 |   72.96  151 |   76.16  123  AM. EAST
 153  Coastal Carolina        =  72.99    5   5   70.02( 219)    0   0  |    0   2  |   73.08  152 |   73.04  152 |   72.52  157 |   70.89  173  SUN BELT
 154  Furman                  =  72.88    7   4   64.95( 321)    0   0  |    0   0  |   72.92  156 |   72.53  159 |   73.35  148 |   69.40  192  SOCON
 155  UMBC                    =  72.82    5   5   67.38( 283)    0   0  |    0   0  |   72.93  155 |   72.77  154 |   72.41  159 |   68.28  203  AM. EAST
 156  Chattanooga             =  72.67    7   3   66.19( 303)    0   0  |    0   0  |   72.66  158 |   72.55  158 |   72.89  152 |   71.71  165  SOCON
 157  Sacramento State        =  72.65    6   4   67.29( 285)    0   0  |    0   0  |   72.96  154 |   72.16  163 |   72.21  163 |   70.64  177  BIG WEST
 158  Idaho State             =  72.56    6   4   69.10( 246)    0   0  |    0   1  |   72.57  159 |   72.57  157 |   72.49  158 |   72.53  152  BIG SKY
 159  Towson                  =  72.55    4   4   76.75(  78)    0   2  |    0   2  |   72.73  157 |   72.71  155 |   71.45  170 |   71.06  170  CAA
 160  Central Arkansas        =  72.53    2   6   77.22(  66)    0   1  |    0   1  |   72.34  161 |   72.63  156 |   73.14  149 |   68.26  204  UAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 161  Duquesne                =  72.41   10   2   65.32( 315)    0   1  |    0   1  |   72.56  160 |   71.88  167 |   72.75  154 |   76.18  121  A10
 162  Howard                  =  72.33    4   9   75.26(  97)    0   0  |    0   1  |   72.32  162 |   72.43  160 |   72.21  162 |   68.09  207  MEAC
 163  Ohio                    =  72.31    4   4   73.96( 126)    0   0  |    0   1  |   72.29  163 |   72.42  161 |   72.18  164 |   73.11  147  MAC
 164  Southern Utah           =  72.11    3   6   73.98( 124)    0   0  |    0   1  |   72.16  165 |   72.38  162 |   71.41  171 |   67.34  215  BIG SKY
 165  New Mexico              =  72.10    2   6   76.62(  81)    0   0  |    0   2  |   72.04  166 |   72.02  164 |   72.54  156 |   70.67  176  MOUNTAIN WEST
 166  VCU                     =  71.98    6   5   66.25( 301)    0   1  |    0   2  |   72.20  164 |   71.90  166 |   71.16  173 |   68.37  200  A10
 167  Drexel                  =  71.81    5   5   72.39( 167)    0   0  |    0   1  |   71.80  167 |   71.90  165 |   71.70  168 |   71.86  163  CAA
 168  South Dakota            =  71.44    5   5   66.87( 289)    0   0  |    0   0  |   71.44  169 |   71.65  168 |   71.06  175 |   69.73  188  SUMMIT
 169  App State               =  71.39    5   6   75.23(  99)    0   0  |    0   1  |   71.53  168 |   71.50  169 |   70.57  182 |   72.28  155  SUN BELT
 170  Hawai'i                 =  71.31    2   7   80.35(  39)    0   0  |    0   3  |   71.19  171 |   71.19  170 |   72.05  165 |   72.22  158  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 171  Sam Houston             =  71.14    4   3   76.71(  79)    0   0  |    0   1  |   71.03  174 |   71.03  172 |   71.81  167 |   75.76  124  CUSA
 172  Radford                 =  71.07    5   5   76.46(  83)    0   1  |    0   2  |   71.13  172 |   71.11  171 |   70.74  179 |   73.26  146  BIG SOUTH
 173  Boise State             =  71.02    4   7   70.22( 216)    0   0  |    0   1  |   71.03  173 |   70.86  174 |   71.26  172 |   68.07  208  PAC-12
 174  UC Davis                =  71.01    4   7   72.64( 157)    0   0  |    0   0  |   71.21  170 |   71.02  173 |   70.10  183 |   69.01  195  MOUNTAIN WEST
 175  Vermont                 =  71.01    6   4   69.41( 234)    0   0  |    0   1  |   70.89  175 |   70.77  175 |   71.92  166 |   76.21  120  AM. EAST
 176  Arkansas State          =  70.77    3   8   71.42( 185)    0   1  |    0   1  |   70.51  177 |   70.52  177 |   72.38  160 |   67.86  211  SUN BELT
 177  Holy Cross              =  70.72    5   5   74.25( 117)    0   0  |    0   0  |   70.73  176 |   70.65  176 |   70.78  178 |   72.38  153  PATRIOT
 178  Navy                    =  70.39    5   6   75.68(  92)    0   1  |    0   2  |   70.29  178 |   70.49  178 |   70.68  181 |   73.56  142  PATRIOT
 179  Charlotte               =  70.38    4   6   71.49( 183)    0   0  |    0   0  |   70.24  179 |   70.28  179 |   71.15  174 |   69.67  189  AMERICAN
 180  Eastern Kentucky        =  70.31    6   3   65.03( 319)    0   1  |    0   1  |   70.23  180 |   70.28  180 |   70.70  180 |   74.14  138  UAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 181  La Salle                =  69.96    3   6   77.08(  68)    0   0  |    0   1  |   70.09  181 |   69.84  185 |   69.66  186 |   71.81  164  A10
 182  Charleston              =  69.95    4   4   71.43( 184)    0   1  |    0   2  |   69.80  185 |   69.73  189 |   70.97  177 |   73.67  141  CAA
 183  Providence              =  69.91    4   9   73.66( 133)    0   1  |    0   2  |   69.91  183 |   69.87  183 |   69.97  184 |   67.21  217  BIG EAST
 184  East Tennessee State    =  69.82    8   4   64.63( 325)    0   1  |    0   2  |   69.95  182 |   70.02  182 |   68.90  196 |   70.97  171  SOCON
 185  Southern Illinois       =  69.80    8   3   64.21( 335)    0   0  |    0   1  |   69.81  184 |   69.81  186 |   69.72  185 |   70.95  172  MVC
 186  Saint Louis             =  69.77    7   6   68.27( 258)    0   0  |    0   0  |   69.71  187 |   70.13  181 |   69.36  189 |   69.56  190  A10
 187  Penn State              =  69.77    1  11   83.95(  15)    0   3  |    0   4  |   69.57  189 |   69.53  191 |   71.04  176 |   68.25  205  BIG TEN
 188  Maine                   =  69.74    5   7   78.10(  55)    0   2  |    0   3  |   69.76  186 |   69.77  188 |   69.59  187 |   72.71  151  AM. EAST
 189  Georgia Southern        =  69.74    3   7   65.26( 316)    0   0  |    0   0  |   69.45  192 |   69.39  192 |   71.61  169 |   66.02  232  SUN BELT
 190  Air Force               =  69.68    4   6   69.15( 241)    0   0  |    0   0  |   69.71  188 |   69.80  187 |   69.32  191 |   67.08  218  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 191  Bradley                 =  69.53    6   6   70.21( 217)    0   0  |    0   2  |   69.50  190 |   69.67  190 |   69.35  190 |   71.63  166  MVC
 192  Utah Valley             =  69.47    5   5   72.76( 155)    0   0  |    0   2  |   69.38  193 |   69.87  184 |   69.13  193 |   70.76  175  BIG WEST
 193  Northern Iowa           =  69.23    1   9   83.66(  16)    0   2  |    0   3  |   69.23  194 |   69.21  194 |   69.27  192 |   68.48  198  MVC
 194  San Diego               =  69.21    7   5   69.12( 244)    0   0  |    0   1  |   69.46  191 |   69.38  193 |   67.82  203 |   69.45  191  WCC
 195  William & Mary          =  69.06    5   2   66.99( 287)    0   0  |    0   1  |   69.06  195 |   69.15  195 |   68.90  195 |   73.42  143  CAA
 196  Robert Morris           =  69.03    5   6   72.83( 154)    0   0  |    0   2  |   69.02  196 |   69.04  196 |   69.06  194 |   69.77  187  HORIZON
 197  Old Dominion            =  68.64    3   6   73.10( 144)    0   0  |    0   2  |   68.46  198 |   68.57  198 |   69.54  188 |   70.78  174  SUN BELT
 198  Bryant                  =  68.49    8   2   60.25( 356)    0   0  |    0   0  |   68.26  199 |   68.92  197 |   68.66  197 |   71.34  169  AM. EAST
 199  Fairleigh Dickinson     =  68.31    5   6   69.02( 248)    0   4  |    0   4  |   68.64  197 |   67.72  204 |   68.01  200 |   69.90  184  NEC
 200  Bowling Green           =  68.10    4   6   70.11( 218)    0   1  |    0   1  |   68.10  200 |   68.04  200 |   68.18  198 |   66.86  223  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 201  Western Kentucky        =  67.91    4   5   69.65( 225)    0   1  |    0   1  |   68.00  201 |   68.02  201 |   67.32  209 |   65.53  235  CUSA
 202  North Florida           =  67.83    5   5   73.43( 136)    0   0  |    0   0  |   67.94  202 |   68.16  199 |   66.77  215 |   68.32  202  ATLANTIC SUN
 203  Pacific                 =  67.68    3   7   74.77( 109)    0   1  |    0   1  |   67.77  204 |   67.65  205 |   67.36  208 |   68.34  201  WCC
 204  Eastern Michigan        =  67.66    2   8   76.64(  80)    0   2  |    0   3  |   67.65  208 |   67.57  207 |   67.90  201 |   64.76  246  MAC
 205  Montana                 =  67.66    3   5   80.14(  40)    0   0  |    0   2  |   67.79  203 |   67.65  206 |   67.11  211 |   68.10  206  BIG SKY
 206  Florida Atlantic        =  67.64    4   7   72.99( 146)    0   1  |    0   2  |   67.75  205 |   67.75  202 |   66.96  214 |   66.53  228  AMERICAN
 207  Iona                    =  67.59    6   5   67.29( 286)    0   1  |    0   1  |   67.65  207 |   67.72  203 |   67.11  212 |   66.79  225  METRO
 208  UT Arlington            =  67.37    4   5   68.54( 255)    0   1  |    0   1  |   67.73  206 |   66.52  217 |   67.40  206 |   66.48  229  UAC
 209  Troy                    =  67.16    4   7   70.85( 203)    0   1  |    0   2  |   67.07  209 |   67.17  209 |   67.51  205 |   69.97  183  SUN BELT
 210  Drake                   =  67.13    5   7   71.10( 195)    0   1  |    0   2  |   66.94  210 |   67.42  208 |   67.39  207 |   67.66  213  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 211  Florida International   =  66.94    3   5   67.56( 277)    0   0  |    0   1  |   66.74  213 |   66.72  212 |   68.17  199 |   65.22  239  CUSA
 212  St. Bonaventure         =  66.88    7   3   65.24( 317)    0   0  |    0   0  |   66.82  212 |   66.85  211 |   67.14  210 |   70.46  179  A10
 213  UNC Wilmington          =  66.71    5   2   61.08( 351)    0   0  |    0   0  |   66.85  211 |   66.96  210 |   65.63  229 |   64.23  254  CAA
 214  Lamar                   =  66.65    3   7   71.18( 193)    0   0  |    0   0  |   66.44  217 |   66.47  218 |   67.85  202 |   64.29  252  SOUTHLAND
 215  Brown                   =  66.64    5   7   67.49( 280)    0   0  |    0   1  |   66.46  216 |   66.46  219 |   67.76  204 |   66.57  227  IVY
 216  Akron                   =  66.49    5   7   75.12( 102)    0   2  |    0   3  |   66.54  215 |   66.54  215 |   66.20  222 |   67.74  212  MAC
 217  East Texas A&M          =  66.46    3   7   73.99( 123)    0   1  |    0   1  |   66.59  214 |   66.59  213 |   65.65  228 |   63.33  263  SOUTHLAND
 218  Delaware                =  66.42    3   7   74.28( 115)    0   0  |    0   3  |   66.39  218 |   66.57  214 |   66.22  221 |   62.45  274  CUSA
 219  Stephen F. Austin       =  66.09    3   5   72.17( 171)    0   0  |    0   0  |   66.05  219 |   65.66  226 |   67.07  213 |   68.50  197  SOUTHLAND
 220  Tarleton State          =  66.04    4   4   69.62( 226)    0   2  |    0   2  |   65.93  222 |   66.10  221 |   66.42  217 |   68.43  199  UAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 221  Siena                   =  65.95    7   5   64.17( 336)    0   0  |    0   1  |   65.96  220 |   66.04  222 |   65.72  226 |   66.91  222  METRO
 222  Purdue Fort Wayne       =  65.90    4   6   66.22( 302)    0   0  |    0   0  |   65.74  224 |   65.85  224 |   66.66  216 |   66.17  230  HORIZON
 223  Longwood                =  65.87    3   5   74.90( 105)    0   0  |    0   0  |   65.91  223 |   65.95  223 |   65.56  231 |   69.84  186  BIG SOUTH
 224  Kansas City             =  65.86    3   9   76.43(  85)    0   2  |    0   2  |   65.95  221 |   65.68  225 |   65.81  225 |   63.23  265  SUMMIT
 225  Southern                =  65.82    0  12   98.86(   2)    0   7  |    0   9  |   65.50  227 |   66.27  220 |   66.37  218 |   65.09  240  SWAC
 226  Wichita State           =  65.44    5   6   67.47( 281)    0   1  |    0   1  |   65.65  225 |   64.49  238 |   66.31  219 |   65.28  238  AMERICAN
 227  Western Michigan        =  65.39    3   5   70.71( 207)    0   0  |    0   1  |   65.59  226 |   64.86  230 |   65.50  232 |   64.72  247  MAC
 228  Western Illinois        =  65.34    5   4   65.02( 320)    0   1  |    0   1  |   64.68  235 |   66.54  216 |   65.97  223 |   71.54  167  OVC
 229  Oakland                 =  65.06    4   5   77.60(  62)    0   1  |    0   2  |   65.10  228 |   65.05  227 |   64.85  237 |   69.05  194  HORIZON
 230  Yale                    =  64.96    6   4   62.32( 343)    0   0  |    0   0  |   65.04  229 |   64.58  237 |   65.32  235 |   65.03  241  IVY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 231  Weber State             =  64.93    4   5   65.97( 306)    0   0  |    0   1  |   64.82  231 |   64.88  229 |   65.49  233 |   64.08  256  BIG SKY
 232  McNeese                 =  64.93    3   8   71.52( 182)    0   1  |    0   1  |   64.73  233 |   64.66  236 |   66.27  220 |   66.79  224  SOUTHLAND
 233  NJIT                    =  64.83    9   3   61.09( 350)    0   0  |    0   0  |   64.75  232 |   64.69  235 |   65.45  234 |   70.42  180  AM. EAST
 234  Loyola Chicago          =  64.82    4   8   73.04( 145)    0   0  |    0   1  |   64.64  236 |   64.77  231 |   65.66  227 |   66.95  220  A10
 235  Detroit Mercy           =  64.76    6   6   65.47( 311)    0   2  |    0   2  |   64.86  230 |   64.98  228 |   63.94  252 |   63.49  260  HORIZON
 236  North Alabama           =  64.69    4   4   68.57( 254)    0   1  |    0   3  |   64.72  234 |   64.75  234 |   64.45  243 |   67.88  210  UAC
 237  UAB                     =  64.56    3   6   68.11( 264)    0   0  |    0   1  |   64.49  237 |   64.76  233 |   64.49  241 |   64.52  249  AMERICAN
 238  Cleveland State         =  64.47    5   6   65.22( 318)    0   0  |    0   0  |   64.28  240 |   64.77  232 |   64.70  239 |   65.71  233  HORIZON
 239  Hofstra                 =  64.41    4   4   68.57( 253)    0   0  |    0   0  |   64.41  238 |   64.39  239 |   64.41  244 |   67.51  214  CAA
 240  New Hampshire           =  64.39    7   4   60.79( 353)    0   0  |    0   0  |   64.37  239 |   64.37  240 |   64.49  240 |   64.22  255  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 241  UL Monroe               =  64.25    2   8   71.68( 177)    0   0  |    0   2  |   63.82  245 |   64.35  241 |   65.89  224 |   63.42  262  SUN BELT
 242  UAlbany                 =  64.11    8   4   63.49( 339)    0   1  |    0   2  |   63.95  243 |   63.94  246 |   65.10  236 |   72.81  149  AM. EAST
 243  Milwaukee               =  64.11    3  10   73.70( 132)    0   1  |    0   2  |   64.25  241 |   64.25  242 |   63.23  260 |   61.79  279  HORIZON
 244  Bucknell                =  64.03    3   7   66.48( 293)    0   0  |    0   0  |   63.97  242 |   64.01  244 |   64.34  245 |   59.73  299  PATRIOT
 245  Nicholls                =  63.90    3   6   65.58( 310)    0   0  |    0   2  |   63.92  244 |   64.03  243 |   63.59  256 |   60.53  293  SOUTHLAND
 246  West Georgia            =  63.85    6   3   58.35( 362)    0   0  |    0   2  |   63.63  247 |   63.43  254 |   65.58  230 |   66.97  219  UAC
 247  Oral Roberts            =  63.80    1  10   82.91(  22)    0   3  |    0   4  |   63.61  248 |   63.87  247 |   64.47  242 |   61.27  288  SUMMIT
 248  North Carolina A&T      =  63.77    3   6   72.08( 172)    0   1  |    0   1  |   63.79  246 |   63.84  248 |   63.57  257 |   64.58  248  CAA
 249  Lindenwood              =  63.74    1  10   73.18( 139)    0   1  |    0   1  |   63.38  252 |   63.98  245 |   64.82  238 |   61.72  281  OVC
 250  UT Rio Grande Valley    =  63.57    2  10   78.38(  54)    0   1  |    0   2  |   63.42  250 |   63.51  252 |   64.29  247 |   62.48  273  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 251  Nevada                  =  63.57    2   9   71.09( 196)    0   0  |    0   0  |   63.48  249 |   63.41  255 |   64.21  251 |   61.72  282  MOUNTAIN WEST
 252  Tennessee Tech          =  63.44    5   6   64.34( 334)    0   0  |    0   1  |   63.25  255 |   63.43  253 |   64.28  249 |   64.81  245  SOCON
 253  Louisiana               =  63.38    5   7   68.53( 256)    0   0  |    0   0  |   63.40  251 |   63.64  250 |   62.81  264 |   62.80  270  SUN BELT
 254  Wyoming                 =  63.34    3   7   77.04(  69)    0   0  |    0   1  |   63.15  257 |   63.27  257 |   64.33  246 |   67.89  209  MOUNTAIN WEST
 255  Seattle U               =  63.28    4   5   66.46( 294)    0   1  |    0   1  |   63.35  253 |   63.72  249 |   62.14  273 |   60.76  291  WCC
 256  Incarnate Word          =  63.24    4   5   71.20( 192)    0   0  |    0   0  |   63.26  254 |   62.99  260 |   63.64  255 |   66.75  226  SOUTHLAND
 257  UTEP                    =  63.17    6   5   66.31( 296)    0   0  |    0   0  |   63.25  256 |   63.15  258 |   62.90  262 |   66.12  231  MOUNTAIN WEST
 258  Cal State Fullerton     =  63.10    4   4   66.26( 299)    0   0  |    0   0  |   62.88  262 |   62.96  262 |   64.26  250 |   66.95  221  BIG WEST
 259  Samford                 =  63.09    3   7   78.70(  53)    0   0  |    0   3  |   63.06  259 |   62.92  264 |   63.52  258 |   64.93  243  SOCON
 260  Sacred Heart            =  63.04    1   9   71.01( 198)    0   1  |    0   2  |   63.10  258 |   63.01  259 |   62.84  263 |   53.39  340  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 261  Indiana State           =  62.91    6   6   64.59( 326)    0   0  |    0   1  |   62.90  261 |   63.30  256 |   62.24  270 |   63.45  261  MVC
 262  Kent State              =  62.88    1   8   73.12( 142)    0   1  |    0   2  |   62.62  263 |   62.95  263 |   63.84  253 |   64.05  257  MAC
 263  Dartmouth               =  62.87    5   5   62.95( 341)    0   0  |    0   1  |   62.92  260 |   62.98  261 |   62.49  266 |   61.69  283  IVY
 264  East Carolina           =  62.53    4   7   64.53( 328)    0   0  |    0   1  |   62.20  266 |   62.65  265 |   63.69  254 |   63.97  258  AMERICAN
 265  San José State          =  62.45    5   5   71.66( 179)    0   2  |    0   3  |   62.51  264 |   62.53  266 |   62.05  275 |   65.60  234  MOUNTAIN WEST
 266  Fordham                 =  62.37    6   5   57.91( 363)    0   1  |    0   1  |   62.26  265 |   62.11  270 |   63.29  259 |   63.15  266  A10
 267  Norfolk State           =  62.25    3   7   78.79(  50)    0   1  |    0   3  |   62.00  269 |   62.47  267 |   62.91  261 |   68.81  196  MEAC
 268  Cal State Northridge    =  62.19    3   4   70.52( 210)    0   0  |    0   0  |   62.15  267 |   62.14  269 |   62.44  268 |   64.89  244  BIG WEST
 269  Central Michigan        =  62.14    2   8   83.11(  19)    0   3  |    0   4  |   61.83  273 |   61.69  275 |   64.29  248 |   70.33  181  MAC
 270  Utah State              =  62.07    2  11   77.20(  67)    0   2  |    0   4  |   61.93  271 |   62.29  268 |   62.29  269 |   59.95  297  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 271  Loyola Maryland         =  61.95    3   6   68.12( 263)    0   0  |    0   0  |   62.02  268 |   61.89  272 |   61.71  279 |   61.49  285  PATRIOT
 272  Mercyhurst              =  61.87    3   9   69.13( 243)    0   2  |    0   2  |   61.94  270 |   61.60  278 |   62.08  274 |   56.96  314  NEC
 273  IU Indianapolis         =  61.80    3   7   69.22( 239)    0   0  |    0   0  |   61.77  275 |   61.80  273 |   61.95  276 |   62.35  275  HORIZON
 274  Stetson                 =  61.77    2   9   76.43(  86)    0   1  |    0   3  |   61.70  276 |   61.53  279 |   62.54  265 |   62.23  276  ATLANTIC SUN
 275  Western Carolina        =  61.74    7   3   58.95( 361)    0   0  |    0   1  |   61.84  272 |   61.90  271 |   60.99  283 |   62.84  269  SOCON
 276  Hampton                 =  61.67    1   6   72.53( 160)    0   0  |    0   0  |   61.02  281 |   63.53  251 |   61.00  282 |   57.75  309  CAA
 277  Canisius                =  61.60    5   7   69.46( 230)    0   1  |    0   2  |   61.78  274 |   61.63  276 |   60.81  284 |   61.97  278  METRO
 278  Little Rock             =  61.39    2   9   76.06(  89)    0   2  |    0   2  |   61.14  278 |   61.75  274 |   61.79  277 |   63.59  259  UAC
 279  Jacksonville State      =  61.27    1   7   69.44( 232)    0   0  |    0   0  |   60.92  282 |   61.60  277 |   62.17  272 |   60.92  290  CUSA
 280  Wofford                 =  61.25    4   6   72.27( 169)    0   1  |    0   2  |   61.06  279 |   61.17  280 |   62.17  271 |   65.52  236  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 281  Alabama A&M             =  61.23    2   6   85.83(   7)    0   2  |    0   4  |   61.03  280 |   61.02  282 |   62.48  267 |   64.97  242  SWAC
 282  Marist                  =  61.21    3   8   67.35( 284)    0   0  |    0   0  |   61.27  277 |   61.15  281 |   61.05  281 |   59.83  298  METRO
 283  Denver                  =  61.03    3   8   73.86( 128)    0   1  |    0   3  |   60.87  283 |   61.00  283 |   61.77  278 |   62.95  268  WCC
 284  Quinnipiac              =  60.44    2   8   68.15( 262)    0   0  |    0   1  |   60.23  284 |   60.34  284 |   61.53  280 |   63.25  264  METRO
 285  Bethune-Cookman         =  59.97    4   5   63.66( 338)    0   0  |    0   2  |   59.99  285 |   60.30  285 |   59.24  296 |   56.68  315  SWAC
 286  SIU Edwardsville        =  59.91    3   6   69.68( 223)    0   1  |    0   1  |   59.92  287 |   59.95  286 |   59.82  289 |   63.14  267  OVC
 287  Northern Arizona        =  59.79    0   8   84.69(  11)    0   1  |    0   2  |   59.96  286 |   59.85  287 |   58.92  299 |   60.46  294  BIG SKY
 288  Southeast Missouri Stat =  59.69    3  10   76.82(  75)    0   2  |    0   2  |   59.76  288 |   59.00  299 |   60.70  285 |   64.31  251  OVC
 289  South Carolina Upstate  =  59.67    6   4   60.68( 354)    0   0  |    0   1  |   59.72  289 |   59.74  288 |   59.30  293 |   62.52  272  BIG SOUTH
 290  UNC Greensboro          =  59.46    3   5   63.00( 340)    0   0  |    0   2  |   59.34  291 |   59.43  291 |   60.01  287 |   59.63  300  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 291  Cornell                 =  59.37    5   6   62.21( 344)    0   1  |    0   2  |   59.28  292 |   59.33  292 |   59.84  288 |   61.61  284  IVY
 292  Northeastern            =  59.33    3   6   63.66( 337)    0   0  |    0   0  |   59.37  290 |   59.70  289 |   58.49  305 |   57.85  308  CAA
 293  Northwestern State      =  59.22    3   7   76.59(  82)    0   3  |    0   3  |   59.04  295 |   59.48  290 |   59.52  291 |   64.35  250  SOUTHLAND
 294  Jackson State           =  59.16    1   7   76.80(  76)    0   0  |    0   1  |   59.28  293 |   59.17  294 |   58.63  303 |   58.43  305  SWAC
 295  Mercer                  =  59.06    7   3   59.31( 359)    0   0  |    0   1  |   58.98  296 |   59.16  295 |   59.24  295 |   67.26  216  SOCON
 296  Eastern Illinois        =  59.01    2  12   78.08(  56)    0   1  |    0   2  |   59.18  294 |   58.80  301 |   58.65  301 |   58.19  306  OVC
 297  South Alabama           =  58.96    3   9   72.23( 170)    0   1  |    0   1  |   58.63  301 |   59.32  293 |   59.70  290 |   64.27  253  SUN BELT
 298  Morehead State          =  58.87    0  11   69.05( 247)    0   2  |    0   2  |   58.85  298 |   59.09  296 |   58.55  304 |   54.08  333  OVC
 299  Winthrop                =  58.82    2   8   72.60( 158)    0   0  |    0   2  |   58.79  300 |   58.93  300 |   58.76  300 |   55.87  322  BIG SOUTH
 300  Cal State Bakersfield   =  58.81    1   9   73.81( 129)    0   2  |    0   3  |   58.87  297 |   58.76  303 |   58.65  302 |   55.71  325  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 301  Georgia State           =  58.75    1  10   72.86( 152)    0   2  |    0   2  |   58.54  302 |   58.50  305 |   60.12  286 |   59.26  302  SUN BELT
 302  Portland State          =  58.71    0  10   75.02( 103)    0   0  |    0   0  |   58.83  299 |   58.77  302 |   58.06  309 |   53.69  337  BIG SKY
 303  Lipscomb                =  58.61    1   9   74.78( 107)    0   1  |    0   2  |   58.45  303 |   58.57  304 |   59.36  292 |   56.32  317  ATLANTIC SUN
 304  Buffalo                 =  58.44    4   7   67.94( 268)    0   0  |    0   1  |   58.41  304 |   59.02  298 |   57.47  313 |   61.75  280  MAC
 305  Saint Mary's            =  58.43    1  10   72.52( 162)    0   0  |    0   0  |   58.28  306 |   58.34  306 |   59.27  294 |   61.42  287  WCC
 306  Campbell                =  58.31    2  10   70.98( 199)    0   0  |    0   2  |   58.20  307 |   58.23  309 |   58.93  298 |   60.97  289  CAA
 307  Wright State            =  58.31    1   8   67.94( 270)    0   1  |    0   1  |   58.32  305 |   58.33  307 |   58.22  308 |   56.18  319  HORIZON
 308  UC Riverside            =  58.21    0   8   73.37( 137)    0   0  |    0   0  |   58.11  308 |   58.01  310 |   58.99  297 |   58.08  307  BIG WEST
 309  Northern Illinois       =  58.09    3   8   66.31( 297)    0   0  |    0   0  |   58.08  309 |   58.33  308 |   57.73  311 |   59.60  301  HORIZON
 310  Omaha                   =  57.78    4   8   70.75( 204)    0   1  |    0   1  |   57.70  310 |   59.04  297 |   55.77  328 |   60.10  296  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 311  Northern Kentucky       =  57.66    2  10   78.00(  58)    0   3  |    0   4  |   57.42  311 |   57.91  311 |   58.24  307 |   62.72  271  HORIZON
 312  Maryland Eastern Shore  =  57.36    1  10   82.37(  24)    0   0  |    0   4  |   57.03  316 |   57.53  312 |   58.43  306 |   62.02  277  MEAC
 313  Coppin State            =  57.20    2  11   76.86(  72)    0   2  |    0   3  |   57.27  312 |   57.16  315 |   56.94  316 |   59.13  304  MEAC
 314  Long Island University  =  57.12    2   8   68.71( 250)    0   0  |    0   0  |   57.06  315 |   57.28  313 |   57.07  315 |   56.00  321  NEC
 315  Valparaiso              =  57.10    1  10   70.87( 202)    0   1  |    0   2  |   57.11  313 |   57.27  314 |   56.76  319 |   51.31  348  MVC
 316  UT Martin               =  56.94    3   8   76.88(  71)    0   0  |    0   3  |   56.82  318 |   56.88  317 |   57.58  312 |   65.32  237  OVC
 317  Rider                   =  56.83    3   6   64.56( 327)    0   0  |    0   0  |   57.09  314 |   56.24  322 |   56.83  317 |   56.25  318  METRO
 318  American University     =  56.80    1   8   69.14( 242)    0   0  |    0   1  |   56.80  319 |   56.78  319 |   56.81  318 |   53.55  338  PATRIOT
 319  Grambling               =  56.70    1  10   79.53(  44)    0   1  |    0   3  |   56.88  317 |   56.50  321 |   56.35  322 |   57.63  310  SWAC
 320  Kennesaw State          =  56.66    2   7   67.73( 273)    0   0  |    0   1  |   56.29  322 |   56.86  318 |   57.84  310 |   60.17  295  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 321  UMass Lowell            =  56.59    6   6   59.51( 358)    0   0  |    0   0  |   56.30  321 |   56.91  316 |   57.22  314 |   57.36  311  AM. EAST
 322  Arkansas-Pine Bluff     =  56.57    1   9   77.02(  70)    0   0  |    0   1  |   56.65  320 |   56.56  320 |   56.19  325 |   56.03  320  SWAC
 323  Tennessee State         =  56.21    4   7   70.52( 209)    0   2  |    0   3  |   56.25  323 |   55.98  323 |   56.49  320 |   61.43  286  OVC
 324  Utah Tech               =  55.89    2   7   71.36( 187)    0   0  |    0   1  |   55.83  324 |   55.78  326 |   56.31  323 |   60.70  292  BIG SKY
 325  Boston University       =  55.84    2   9   62.16( 345)    0   0  |    0   0  |   55.73  325 |   55.78  325 |   56.44  321 |   53.74  335  PATRIOT
 326  New Haven               =  55.61    2   8   64.88( 323)    0   1  |    0   1  |   55.66  326 |   55.70  327 |   55.25  330 |   51.35  347  NEC
 327  SE Louisiana            =  55.55    3   8   71.28( 189)    0   3  |    0   3  |   55.37  327 |   55.78  324 |   55.91  326 |   56.67  316  SOUTHLAND
 328  Houston Christian       =  55.45    1  10   74.78( 108)    0   0  |    0   2  |   55.32  328 |   55.30  329 |   56.29  324 |   55.17  328  SOUTHLAND
 329  Alabama State           =  55.28    1   7   68.65( 251)    0   0  |    0   1  |   55.17  329 |   55.22  330 |   55.85  327 |   55.76  324  SWAC
 330  Manhattan               =  55.12    3   7   61.05( 352)    0   0  |    0   0  |   55.00  331 |   55.54  328 |   54.85  332 |   57.05  312  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 331  Lafayette               =  54.87    1   8   61.97( 346)    0   0  |    0   2  |   55.05  330 |   54.30  331 |   55.14  331 |   51.82  345  PATRIOT
 332  Merrimack               =  53.79    0  10   70.51( 211)    0   0  |    0   0  |   53.54  332 |   53.57  333 |   55.27  329 |   54.69  330  METRO
 333  North Dakota            =  53.53    2   6   67.88( 272)    0   1  |    0   1  |   53.43  333 |   53.52  334 |   53.99  335 |   57.01  313  SUMMIT
 334  Evansville              =  53.50    1  11   68.07( 266)    0   2  |    0   2  |   53.29  335 |   53.60  332 |   54.23  334 |   54.84  329  MVC
 335  Cal Poly                =  53.24    1   6   75.25(  98)    0   2  |    0   2  |   53.38  334 |   53.18  336 |   52.79  338 |   55.34  327  BIG WEST
 336  Florida A&M             =  53.23    0   7   72.98( 147)    0   0  |    0   1  |   53.02  336 |   53.18  337 |   54.24  333 |   49.46  353  SWAC
 337  Queens University       =  52.91    2   7   64.35( 333)    0   1  |    0   2  |   52.85  337 |   53.19  335 |   52.63  339 |   54.31  332  ATLANTIC SUN
 338  Stonehill               =  52.61    1   9   72.84( 153)    0   2  |    0   2  |   52.70  338 |   51.88  341 |   53.56  336 |   53.71  336  NEC
 339  Texas A&M-Corpus Christ =  52.38    2   6   67.49( 279)    0   1  |    0   1  |   52.30  339 |   52.87  338 |   51.85  342 |   53.89  334  SOUTHLAND
 340  Saint Peter's           =  52.37    1   8   74.22( 119)    0   0  |    0   1  |   52.30  340 |   52.62  339 |   52.25  340 |   52.03  344  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 341  Long Beach State        =  52.06    0   9   76.84(  74)    0   0  |    0   1  |   52.04  342 |   52.11  340 |   52.07  341 |   53.49  339  BIG WEST
 342  Le Moyne                =  52.03    2   9   74.16( 120)    0   2  |    0   4  |   52.08  341 |   51.45  342 |   52.89  337 |   51.72  346  NEC
 343  West Florida            =  50.80    2   7   64.51( 329)    0   0  |    0   0  |   50.75  344 |   50.80  343 |   51.05  345 |   52.52  342  ATLANTIC SUN
 344  Morgan State            =  50.71    0  11   84.56(  12)    0   3  |    0   4  |   50.80  343 |   50.25  344 |   51.19  344 |   49.28  354  MEAC
 345  Colgate                 =  50.19    2   6   62.68( 342)    0   0  |    0   0  |   49.97  345 |   50.23  345 |   51.02  346 |   55.86  323  PATRIOT
 346  Mount St. Mary's        =  49.70    2   9   73.92( 127)    0   2  |    0   3  |   49.39  346 |   49.46  346 |   51.50  343 |   59.14  303  METRO
 347  UNC Asheville           =  48.82    2   9   65.91( 307)    0   0  |    0   1  |   48.75  347 |   48.92  347 |   48.96  347 |   54.39  331  BIG SOUTH
 348  Central Connecticut     =  48.34    3  10   64.92( 322)    0   0  |    0   0  |   48.63  348 |   47.77  349 |   48.18  349 |   51.15  349  NEC
 349  Gardner-Webb            =  47.93    0  10   64.43( 332)    0   0  |    0   2  |   47.81  349 |   48.21  348 |   47.96  351 |   47.36  357  BIG SOUTH
 350  Alcorn State            =  47.64    0   6   86.97(   4)    0   1  |    0   3  |   47.48  351 |   47.70  350 |   48.21  348 |   55.46  326  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 351  South Carolina State    =  47.56    5   9   61.59( 347)    0   0  |    0   2  |   47.57  350 |   47.28  352 |   48.09  350 |   52.81  341  MEAC
 352  North Carolina Central  =  47.17    0  12   75.22( 101)    0   1  |    0   3  |   46.86  353 |   47.62  351 |   47.71  352 |   50.47  352  MEAC
 353  Presbyterian            =  46.73    0   9   69.46( 229)    0   0  |    0   0  |   46.87  352 |   46.85  354 |   45.92  354 |   40.84  362  BIG SOUTH
 354  Texas Southern          =  46.58    0  12   84.12(  14)    0   3  |    0   3  |   46.20  354 |   46.97  353 |   47.52  353 |   50.83  351  SWAC
 355  Delaware State          =  45.52    1  10   74.01( 122)    0   0  |    0   1  |   45.20  356 |   46.41  355 |   45.26  357 |   52.43  343  MEAC
 356  Bellarmine              =  45.47    0  10   77.25(  64)    0   2  |    0   2  |   45.47  355 |   45.26  356 |   45.87  355 |   39.66  363  ATLANTIC SUN
 357  Charleston Southern     =  44.76    1  12   68.59( 252)    0   0  |    0   0  |   44.46  357 |   45.14  357 |   45.32  356 |   51.00  350  BIG SOUTH
 358  Chicago State           =  42.99    1  10   71.67( 178)    0   1  |    0   2  |   42.75  358 |   43.01  358 |   43.97  358 |   49.01  355  NEC
 359  Prairie View A&M        =  42.27    0   5   77.99(  59)    0   1  |    0   1  |   42.14  359 |   42.05  360 |   43.24  359 |   43.38  360  SWAC
 360  Niagara                 =  42.00    1   9   65.67( 308)    0   1  |    0   1  |   41.70  360 |   42.31  359 |   42.73  360 |   45.10  358  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.63]       [  2.89]
 361  LSU New Orleans         =  41.25    0  12   69.46( 227)    0   0  |    0   1  |   40.64  361 |   42.00  361 |   42.49  361 |   43.59  359  SOUTHLAND
 362  Wagner                  =  39.87    0   9   72.40( 165)    0   0  |    0   2  |   39.16  362 |   40.46  362 |   41.82  362 |   48.22  356  NEC
 363  Mississippi Valley Stat =  38.09    0  13   66.98( 288)    0   0  |    0   0  |   37.45  363 |   39.09  363 |   38.98  363 |   41.93  361  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.51     16   LSU
   2  BIG TEN                     96.70     18   Michigan
   3  ACC                         89.98     18   Notre Dame
   4  BIG 12                      88.88     16   TCU
   5  BIG EAST                    84.39     11   UConn
   6  PAC-12                      75.95      9   Gonzaga
   7  IVY                         75.20      8   Columbia
   8  A10                         74.90     14   Rhode Island
   9  AMERICAN                    74.21     13   Rice
  10  WCC                         71.34     10   Portland
  11  SUN BELT                    70.85     14   James Madison
  12  BIG SKY                     70.55     11   Montana State
  13  MAC                         70.03     12   Miami (OH)
  14  MVC                         69.75     11   Illinois State
  15  MOUNTAIN WEST               69.71     10   UNLV
  16  CUSA                        69.63     10   Missouri State
  17  SUMMIT                      69.13      8   South Dakota State
  18  UAC                         69.08      9   Abilene Christian
  19  CAA                         67.84     13   Monmouth
  20  AM. EAST                    67.22      9   Binghamton
  21  BIG WEST                    66.28     12   UC San Diego
  22  HORIZON                     65.72     12   Green Bay
  23  SOCON                       64.82      9   Furman
  24  PATRIOT                     63.67     10   Army
  25  OVC                         61.86      9   Southern Indiana
  26  ATLANTIC SUN                60.85      8   Florida Gulf Coast
  27  SOUTHLAND                   59.89     12   Lamar
  28  METRO                       59.76     13   Fairfield
  29  BIG SOUTH                   57.56      9   High Point
  30  MEAC                        55.01      8   Howard
  31  SWAC                        53.54     12   Southern
  32  NEC                         53.19      9   Fairleigh Dickinson
```
