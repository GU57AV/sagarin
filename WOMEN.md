# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-21. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 21 Monday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.47 = 8.5 points. The chance of winning is about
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
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
   1  South Carolina          = 122.29   15   0   92.17(   4)    8   0  |    9   0  |  122.34    1 |  122.20    1 |  122.23    1 |  121.57    1  SEC
   2  LSU                     = 121.27   14   0   68.68( 249)    2   0  |    3   0  |  121.65    2 |  121.05    2 |  120.06    2 |  117.76    3  SEC
   3  Michigan                = 120.23   12   0   77.48(  63)    3   0  |    5   0  |  120.59    3 |  119.88    3 |  119.30    3 |  112.67    4  BIG TEN
   4  Texas                   = 115.84   15   0   77.94(  57)    5   0  |    5   0  |  115.66    4 |  116.29    4 |  115.75    4 |  119.18    2  SEC
   5  UConn                   = 114.58    9   5  102.81(   1)    5   5  |    5   5  |  114.70    5 |  114.69    5 |  113.87    5 |  109.88    5  BIG EAST
   6  USC                     = 112.26   13   1   86.02(   7)    4   1  |    5   1  |  112.66    6 |  112.24    6 |  110.57    6 |  106.62    7  BIG TEN
   7  Duke                    = 107.26    7   5   94.05(   3)    1   4  |    2   5  |  107.35    7 |  107.36    7 |  106.72    8 |  101.80   14  ACC
   8  UCLA                    = 106.67   10   3   86.94(   5)    1   3  |    4   3  |  106.65    9 |  106.55    8 |  106.95    7 |  109.32    6  BIG TEN
   9  Notre Dame              = 106.40   11   2   85.20(   9)    2   2  |    3   2  |  106.74    8 |  106.43    9 |  104.85   12 |  105.02    9  ACC
  10  Tennessee               = 105.72   13   3   71.63( 171)    1   2  |    1   3  |  105.91   10 |  105.24   13 |  105.83    9 |   96.90   26  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
  11  Louisville              = 105.69   14   2   71.58( 173)    1   2  |    3   2  |  105.76   11 |  105.60   11 |  105.55   10 |  104.03   10  ACC
  12  Kentucky                = 105.59   13   0   70.18( 211)    1   0  |    4   0  |  105.65   12 |  105.84   10 |  104.91   11 |  105.74    8  SEC
  13  Oklahoma                = 104.98   12   2   70.42( 203)    2   1  |    4   1  |  104.95   13 |  105.32   12 |  104.46   13 |  101.58   15  SEC
  14  Vanderbilt              = 104.04   12   2   67.28( 288)    0   2  |    0   2  |  104.00   14 |  104.07   15 |  104.12   14 |   98.77   21  SEC
  15  Maryland                = 103.76   10   3   75.32(  91)    0   3  |    1   3  |  103.80   15 |  104.29   14 |  102.65   16 |   99.48   20  BIG TEN
  16  Iowa                    = 103.43   12   1   77.10(  68)    2   1  |    4   1  |  103.59   16 |  103.43   16 |  102.72   15 |  103.59   11  BIG TEN
  17  Illinois                = 102.64   12   0   66.42( 305)    0   0  |    1   0  |  102.99   17 |  102.69   17 |  101.04   19 |   97.05   25  BIG TEN
  18  Nebraska                = 102.32   11   1   66.89( 298)    0   1  |    1   1  |  102.43   18 |  102.57   18 |  101.37   17 |   98.03   23  BIG TEN
  19  TCU                     = 101.79   14   1   69.98( 217)    0   1  |    1   1  |  102.03   19 |  102.01   19 |  100.40   21 |  102.41   12  BIG 12
  20  Ohio State              = 101.42   11   2   75.26(  93)    0   2  |    1   2  |  101.60   20 |  101.55   20 |  100.42   20 |  100.72   18  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
  21  Washington              = 100.99   12   1   71.32( 183)    1   1  |    1   1  |  101.24   21 |  100.27   21 |  101.22   18 |   97.51   24  BIG TEN
  22  Oklahoma State          =  99.98   11   4   77.07(  69)    0   3  |    1   3  |   99.94   22 |   99.96   22 |  100.19   23 |   91.88   35  BIG 12
  23  Minnesota               =  99.76   14   0   72.22( 158)    0   0  |    0   0  |   99.74   23 |   99.54   23 |  100.25   22 |  102.29   13  BIG TEN
  24  Baylor                  =  99.47   12   2   69.66( 227)    0   2  |    0   2  |   99.63   24 |   99.47   24 |   98.79   25 |   93.28   32  BIG 12
  25  North Carolina          =  98.86   12   3   78.83(  48)    0   3  |    2   3  |   98.66   25 |   99.22   25 |   99.06   24 |   99.78   19  ACC
  26  Michigan State          =  98.52   12   1   67.90( 274)    0   0  |    0   1  |   98.57   26 |   98.51   26 |   98.30   26 |   98.70   22  BIG TEN
  27  Virginia Tech           =  98.29   14   0   70.08( 215)    2   0  |    3   0  |   98.31   27 |   98.31   27 |   98.17   27 |  101.39   16  ACC
  28  West Virginia           =  97.20   12   1   77.40(  66)    0   1  |    1   1  |   97.15   28 |   97.11   28 |   97.58   28 |  101.06   17  BIG 12
  29  Mississippi State       =  95.45   12   1   72.67( 145)    0   1  |    2   1  |   95.46   29 |   95.59   29 |   95.11   31 |   94.87   29  SEC
  30  NC State                =  95.29   10   5   81.30(  30)    0   3  |    0   4  |   95.34   30 |   95.21   31 |   95.24   30 |   91.81   36  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
  31  Alabama                 =  95.16   13   3   61.83( 349)    0   1  |    0   1  |   95.06   31 |   95.34   30 |   95.25   29 |   85.53   58  SEC
  32  Ole Miss                =  94.47   11   2   68.99( 242)    0   1  |    1   1  |   94.60   32 |   93.97   32 |   94.82   32 |   95.09   27  SEC
  33  Miami                   =  94.06   11   3   69.70( 224)    0   3  |    1   3  |   94.35   33 |   93.37   34 |   94.08   33 |   90.91   39  ACC
  34  Indiana                 =  93.38   12   2   72.18( 159)    0   0  |    0   1  |   93.51   34 |   93.49   33 |   92.60   35 |   88.03   45  BIG TEN
  35  Oregon                  =  92.33   10   5   78.97(  47)    0   1  |    2   2  |   92.33   35 |   92.07   35 |   92.83   34 |   87.90   47  BIG TEN
  36  Arizona State           =  91.98   15   0   70.49( 201)    0   0  |    1   0  |   92.02   36 |   92.01   36 |   91.79   36 |   94.88   28  BIG 12
  37  Butler                  =  91.08   14   0   66.57( 302)    0   0  |    0   0  |   91.29   37 |   91.32   37 |   89.69   44 |   87.89   48  BIG EAST
  38  St. John's              =  91.06   11   3   75.11(  95)    0   2  |    1   2  |   91.24   38 |   91.21   38 |   89.98   42 |   85.62   57  BIG EAST
  39  Wisconsin               =  90.92   10   4   65.95( 314)    0   1  |    0   1  |   91.02   39 |   90.76   39 |   90.80   37 |   80.33   89  BIG TEN
  40  BYU                     =  90.65   13   2   71.93( 165)    0   0  |    0   1  |   90.76   40 |   90.49   41 |   90.50   38 |   87.92   46  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
  41  Montana State           =  90.49    6   3   85.71(   8)    0   2  |    1   2  |   90.49   41 |   90.47   42 |   90.50   39 |   88.29   44  BIG SKY
  42  Columbia                =  90.28   11   3   84.03(  14)    0   3  |    2   3  |   90.23   43 |   90.37   43 |   90.32   40 |   94.23   30  IVY
  43  Clemson                 =  90.20   12   3   68.10( 267)    0   3  |    0   3  |   90.30   42 |   90.23   44 |   89.71   43 |   90.88   40  ACC
  44  Fairfield               =  89.78   10   4   77.46(  64)    0   0  |    1   2  |   89.70   45 |   89.71   46 |   90.21   41 |   85.85   55  METRO
  45  California              =  89.77   12   1   72.81( 143)    0   1  |    0   1  |   89.97   44 |   89.90   45 |   88.65   47 |   92.50   34  ACC
  46  Virginia                =  89.67    9   5   75.38(  90)    0   2  |    0   3  |   89.47   46 |   90.76   40 |   88.49   48 |   84.38   66  ACC
  47  Princeton               =  88.95   11   3   82.36(  21)    0   1  |    1   1  |   88.95   47 |   88.89   48 |   89.06   45 |   91.46   37  IVY
  48  Rhode Island            =  88.85    8   5   74.76( 104)    0   0  |    0   4  |   88.86   48 |   88.92   47 |   88.65   46 |   83.40   72  A10
  49  Georgia                 =  88.42   11   3   67.92( 273)    0   0  |    0   1  |   88.43   49 |   88.42   49 |   88.41   49 |   87.10   51  SEC
  50  Utah                    =  88.34    9   4   71.76( 167)    0   1  |    0   3  |   88.39   50 |   88.38   50 |   88.06   52 |   83.17   77  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
  51  Colorado                =  87.95   12   1   71.64( 170)    0   0  |    2   0  |   87.98   51 |   87.91   52 |   87.88   54 |   93.62   31  BIG 12
  52  Iowa State              =  87.83   11   3   67.87( 275)    0   2  |    0   2  |   87.77   52 |   87.66   53 |   88.39   50 |   90.13   41  BIG 12
  53  Texas Tech              =  87.74   10   3   74.25( 112)    0   1  |    0   2  |   87.74   53 |   87.64   54 |   87.90   53 |   91.28   38  BIG 12
  54  Syracuse                =  87.55   11   1   68.48( 259)    1   0  |    2   0  |   87.58   56 |   87.50   57 |   87.55   55 |   93.12   33  ACC
  55  Rutgers                 =  87.54   13   2   64.93( 321)    0   1  |    1   1  |   87.62   54 |   87.63   55 |   87.01   59 |   84.68   62  BIG TEN
  56  Green Bay               =  87.50    8   3   81.43(  27)    0   2  |    2   2  |   87.59   55 |   87.56   56 |   87.03   58 |   85.92   54  HORIZON
  57  Kansas State            =  87.36   12   3   73.95( 117)    0   1  |    0   2  |   87.47   57 |   86.59   60 |   88.27   51 |   88.62   42  BIG 12
  58  Florida                 =  87.31    9   4   72.23( 156)    0   0  |    0   2  |   87.06   58 |   88.00   51 |   87.09   57 |   84.80   61  SEC
  59  Villanova               =  86.97    8   6   83.46(  16)    0   2  |    1   4  |   87.04   59 |   86.96   58 |   86.72   60 |   87.63   49  BIG EAST
  60  South Dakota State      =  86.79    7   5   86.70(   6)    0   3  |    1   4  |   86.82   60 |   86.84   59 |   86.59   61 |   88.31   43  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
  61  Harvard                 =  86.42    9   5   80.78(  32)    0   1  |    0   3  |   86.79   61 |   86.02   61 |   85.59   63 |   86.05   53  IVY
  62  James Madison           =  86.11    9   5   73.21( 132)    0   0  |    0   2  |   86.20   62 |   85.32   66 |   87.18   56 |   82.70   79  SUN BELT
  63  Florida State           =  85.64   11   3   72.97( 139)    0   1  |    1   2  |   85.75   63 |   85.57   63 |   85.28   66 |   85.25   59  ACC
  64  Richmond                =  85.59   11   2   71.44( 177)    0   0  |    1   1  |   85.51   64 |   85.42   65 |   86.29   62 |   87.62   50  A10
  65  Louisiana Tech          =  85.43   10   3   70.27( 209)    0   0  |    0   2  |   85.43   65 |   85.43   64 |   85.45   64 |   83.80   68  SUN BELT
  66  Kansas                  =  85.32    9   5   75.87(  82)    0   3  |    0   3  |   85.37   66 |   85.20   67 |   85.28   67 |   83.64   70  BIG 12
  67  South Florida           =  85.27   11   3   74.36( 110)    0   0  |    0   1  |   85.06   67 |   85.71   62 |   85.37   65 |   85.80   56  AMERICAN
  68  Seton Hall              =  84.68    7   8   83.93(  15)    0   2  |    1   6  |   84.58   68 |   84.69   68 |   85.11   68 |   81.41   85  BIG EAST
  69  Miami (OH)              =  83.79    8   3   75.06(  97)    0   1  |    0   1  |   84.02   69 |   83.84   70 |   82.69   76 |   83.57   71  MAC
  70  Rice                    =  83.58   11   2   69.18( 237)    0   0  |    0   1  |   83.75   71 |   83.44   73 |   83.14   73 |   87.07   52  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
  71  Davidson                =  83.57    6   8   80.64(  34)    0   2  |    0   6  |   83.48   74 |   83.64   71 |   83.86   69 |   76.58  118  A10
  72  UNLV                    =  83.47    6   5   81.30(  29)    0   2  |    0   4  |   83.65   72 |   83.47   72 |   82.70   75 |   82.17   81  MOUNTAIN WEST
  73  Auburn                  =  83.45   10   4   75.95(  80)    0   0  |    1   0  |   83.54   73 |   83.92   69 |   82.24   77 |   83.70   69  SEC
  74  Oregon State            =  83.16    8   4   78.22(  54)    0   1  |    3   1  |   82.99   77 |   83.17   74 |   83.82   70 |   83.08   78  PAC-12
  75  Pittsburgh              =  83.11   10   2   61.21( 353)    0   0  |    0   0  |   83.94   70 |   82.38   82 |   80.89   89 |   73.98  139  ACC
  76  Arizona                 =  83.11   10   3   74.18( 113)    0   2  |    0   3  |   83.13   75 |   83.04   75 |   83.15   71 |   84.46   65  BIG 12
  77  Murray State            =  83.09   10   4   68.67( 251)    0   0  |    0   2  |   83.11   76 |   83.00   77 |   83.15   72 |   80.09   93  MVC
  78  Saint Joseph's          =  82.58    6   5   82.69(  19)    0   2  |    1   3  |   82.72   78 |   82.62   79 |   81.92   79 |   82.56   80  A10
  79  Portland                =  82.50    7   5   74.99(  98)    0   0  |    0   4  |   82.64   80 |   82.49   80 |   81.90   80 |   77.43  110  WCC
  80  Abilene Christian       =  82.47    8   1   68.79( 247)    0   1  |    0   1  |   82.66   79 |   82.48   81 |   81.61   84 |   82.10   82  UAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
  81  Creighton               =  82.46    7   5   80.70(  33)    0   2  |    0   2  |   82.30   82 |   83.03   76 |   82.09   78 |   81.94   83  BIG EAST
  82  Gonzaga                 =  82.31    7   6   77.45(  65)    0   0  |    0   3  |   82.16   85 |   82.25   84 |   83.07   74 |   81.15   87  PAC-12
  83  Pennsylvania            =  82.24    9   3   73.56( 128)    0   2  |    0   2  |   82.31   81 |   82.38   83 |   81.65   83 |   84.24   67  IVY
  84  Missouri                =  82.14   11   4   67.67( 281)    0   1  |    0   1  |   82.23   84 |   82.06   86 |   81.88   81 |   79.96   95  SEC
  85  Idaho                   =  82.12   10   1   67.03( 292)    0   0  |    0   0  |   82.09   86 |   82.66   78 |   81.26   87 |   83.18   76  BIG SKY
  86  Illinois State          =  82.01    9   3   72.95( 141)    0   0  |    0   1  |   82.25   83 |   82.18   85 |   80.67   91 |   81.77   84  MVC
  87  Georgia Tech            =  81.57    7   7   79.27(  45)    0   2  |    1   6  |   81.65   87 |   81.52   87 |   81.35   86 |   79.31   99  ACC
  88  George Mason            =  81.56   11   4   74.89( 101)    0   1  |    0   2  |   81.54   88 |   81.50   88 |   81.73   82 |   84.61   63  A10
  89  Temple                  =  81.10    9   3   79.73(  44)    0   0  |    0   2  |   81.24   89 |   81.15   89 |   80.45   92 |   84.99   60  AMERICAN
  90  North Dakota State      =  80.72    4   7   80.63(  35)    0   0  |    0   2  |   80.66   90 |   80.69   90 |   81.02   88 |   77.44  109  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
  91  Cincinnati              =  80.33    9   5   74.10( 114)    0   2  |    0   2  |   80.22   92 |   79.98   92 |   81.44   85 |   80.25   90  BIG 12
  92  Tulsa                   =  80.08    9   3   64.69( 325)    1   0  |    1   0  |   79.76   95 |   80.40   91 |   80.83   90 |   76.99  114  AMERICAN
  93  Arkansas                =  79.92   11   1   68.06( 269)    0   0  |    0   0  |   80.35   91 |   79.05   99 |   79.68   95 |   83.20   73  SEC
  94  Fresno State            =  79.66   10   1   65.50( 318)    0   0  |    0   0  |   79.76   94 |   79.66   95 |   79.23   96 |   81.01   88  PAC-12
  95  Houston                 =  79.61    9   5   71.31( 184)    0   3  |    0   4  |   79.85   93 |   79.54   96 |   78.73   97 |   78.55  101  BIG 12
  96  Santa Clara             =  79.46    8   4   77.87(  58)    0   1  |    0   3  |   79.50   97 |   79.82   93 |   78.63   99 |   84.52   64  WCC
  97  Stanford                =  79.34    6   8   84.18(  12)    0   2  |    0   5  |   79.08   99 |   79.71   94 |   79.76   93 |   83.18   75  ACC
  98  Missouri State          =  79.26    8   5   72.96( 140)    0   1  |    0   1  |   79.50   96 |   79.11   98 |   78.54  100 |   76.49  119  CUSA
  99  Colorado State          =  79.04    9   4   66.21( 310)    0   0  |    0   2  |   78.83  100 |   79.14   97 |   79.73   94 |   77.89  105  PAC-12
 100  Georgetown              =  79.00    7   8   73.22( 131)    0   0  |    0   3  |   79.26   98 |   78.70  101 |   78.45  102 |   72.30  158  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 101  Marshall                =  78.70    9   3   71.44( 178)    0   2  |    0   2  |   78.73  101 |   78.74  100 |   78.51  101 |   83.20   74  SUN BELT
 102  Army                    =  78.33    7   3   74.94( 100)    0   1  |    0   1  |   78.51  102 |   78.52  103 |   77.23  109 |   78.97  100  PATRIOT
 103  Tulane                  =  78.27   10   2   60.91( 355)    0   0  |    0   1  |   78.50  103 |   78.64  102 |   76.61  119 |   77.98  103  AMERICAN
 104  Northwestern            =  77.96   10   5   73.73( 126)    0   0  |    1   1  |   78.00  104 |   77.78  105 |   78.15  103 |   79.71   97  BIG TEN
 105  Purdue                  =  77.80    8   4   67.94( 271)    0   1  |    0   1  |   77.70  108 |   77.57  109 |   78.69   98 |   80.00   94  BIG TEN
 106  Marquette               =  77.80    6   8   78.28(  52)    0   2  |    0   5  |   77.82  106 |   77.95  104 |   77.40  108 |   75.53  126  BIG EAST
 107  Toledo                  =  77.77    6   4   75.12(  94)    0   1  |    0   2  |   77.84  105 |   77.77  106 |   77.51  107 |   76.61  116  MAC
 108  Middle Tennessee        =  77.76    9   5   77.83(  59)    0   1  |    1   1  |   77.71  107 |   77.75  107 |   77.97  106 |   81.19   86  CUSA
 109  Wake Forest             =  77.64    8   6   68.05( 270)    0   0  |    0   3  |   77.69  109 |   77.35  112 |   77.97  105 |   74.57  135  ACC
 110  San Diego State         =  77.56    8   6   71.68( 168)    0   0  |    0   1  |   77.45  112 |   77.56  110 |   78.00  104 |   77.24  111  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 111  Northern Colorado       =  77.46    5   5   80.30(  39)    0   2  |    0   3  |   77.48  111 |   77.60  108 |   77.10  112 |   77.05  113  BIG SKY
 112  San Francisco           =  77.28    9   3   72.53( 147)    0   0  |    0   1  |   77.52  110 |   76.97  115 |   76.84  115 |   79.69   98  WCC
 113  Massachusetts           =  77.24    7   6   73.86( 122)    0   2  |    0   2  |   77.35  113 |   77.16  114 |   76.96  114 |   76.69  115  MAC
 114  Xavier                  =  77.15    7   5   74.95(  99)    0   0  |    0   1  |   77.26  115 |   77.53  111 |   75.98  122 |   75.48  128  BIG EAST
 115  Loyola Marymount        =  77.13    9   3   70.53( 200)    0   0  |    0   1  |   77.30  114 |   77.33  113 |   75.99  121 |   79.75   96  WCC
 116  Southern Indiana        =  76.87    3   7   82.77(  18)    0   2  |    0   3  |   77.08  116 |   76.53  118 |   76.65  117 |   73.06  151  OVC
 117  UIC                     =  76.84   10   3   69.15( 240)    0   1  |    0   1  |   76.86  117 |   76.92  116 |   76.64  118 |   77.59  106  MVC
 118  Belmont                 =  76.65    4   8   84.12(  13)    0   3  |    0   5  |   76.55  120 |   76.77  117 |   76.84  116 |   76.60  117  MVC
 119  UTSA                    =  76.60    5   6   78.67(  49)    0   2  |    0   2  |   76.55  121 |   76.50  119 |   77.01  113 |   76.35  120  AMERICAN
 120  Texas State             =  76.46   14   0   60.56( 357)    0   0  |    0   0  |   76.71  119 |   76.35  121 |   75.56  127 |   80.21   92  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 121  Liberty                 =  76.43    4   7   80.00(  42)    0   0  |    0   1  |   76.76  118 |   75.93  124 |   75.94  123 |   73.12  150  CUSA
 122  North Texas             =  76.28    6   3   68.53( 254)    0   2  |    0   2  |   76.11  124 |   76.21  122 |   77.14  110 |   78.33  102  AMERICAN
 123  Ball State              =  76.25    4   8   80.95(  31)    0   3  |    0   3  |   76.13  123 |   76.05  123 |   77.10  111 |   75.60  125  MAC
 124  California Baptist      =  76.02    8   4   72.32( 153)    0   0  |    0   1  |   76.10  125 |   76.43  120 |   74.92  132 |   77.58  108  BIG WEST
 125  Monmouth                =  75.95    8   3   67.93( 272)    0   1  |    0   1  |   76.38  122 |   75.92  125 |   74.18  143 |   75.34  130  CAA
 126  George Washington       =  75.73    7   6   70.82( 195)    0   0  |    0   1  |   75.79  129 |   75.68  127 |   75.59  126 |   72.42  157  A10
 127  UC Irvine               =  75.71    6   5   68.20( 264)    0   1  |    0   1  |   75.87  127 |   75.23  131 |   75.92  124 |   73.00  152  BIG WEST
 128  Grand Canyon            =  75.56    8   4   71.34( 182)    0   0  |    1   0  |   75.82  128 |   75.42  129 |   74.70  133 |   77.59  107  MOUNTAIN WEST
 129  UC Santa Barbara        =  75.56    6   4   68.28( 263)    0   0  |    0   1  |   76.00  126 |   75.06  136 |   74.58  135 |   72.92  153  BIG WEST
 130  DePaul                  =  75.50   10   6   70.39( 204)    0   1  |    0   3  |   75.70  130 |   75.68  128 |   74.31  139 |   75.42  129  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 131  Memphis                 =  75.44    8   3   75.42(  87)    0   1  |    1   2  |   75.59  132 |   75.77  126 |   74.19  142 |   80.23   91  AMERICAN
 132  Pepperdine              =  75.43    7   5   71.27( 186)    0   0  |    0   1  |   75.53  134 |   74.99  137 |   75.80  125 |   74.41  137  WCC
 133  Boston College          =  75.31    8   5   70.64( 199)    0   0  |    1   2  |   75.50  135 |   74.33  144 |   76.31  120 |   74.34  138  ACC
 134  Florida Gulf Coast      =  75.29    6   7   77.71(  61)    0   2  |    0   3  |   75.65  131 |   74.96  139 |   74.37  138 |   73.98  140  ATLANTIC SUN
 135  Washington State        =  75.22    5  10   80.04(  41)    0   1  |    0   4  |   75.55  133 |   74.98  138 |   74.25  141 |   71.07  171  PAC-12
 136  Eastern Washington      =  75.17    7   4   70.81( 197)    0   0  |    0   1  |   75.31  136 |   75.11  132 |   74.68  134 |   73.29  146  BIG SKY
 137  Southern Miss           =  75.11    8   5   69.21( 236)    0   0  |    0   1  |   75.13  138 |   75.10  133 |   75.03  131 |   73.28  147  SUN BELT
 138  Lehigh                  =  75.10    5   6   77.76(  60)    0   2  |    0   3  |   75.27  137 |   75.10  134 |   74.38  137 |   73.51  142  PATRIOT
 139  UCF                     =  75.09   11   4   65.62( 317)    0   0  |    0   1  |   75.01  140 |   75.06  135 |   75.49  128 |   77.15  112  BIG 12
 140  UC San Diego            =  75.04    6   4   70.47( 202)    0   1  |    0   1  |   75.02  139 |   75.39  130 |   74.44  136 |   75.16  131  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 141  Dayton                  =  74.92    7   4   72.32( 154)    0   0  |    0   1  |   74.90  141 |   74.91  140 |   75.05  130 |   75.80  124  A10
 142  SMU                     =  74.71    9   6   69.88( 223)    0   0  |    1   1  |   74.84  142 |   74.81  141 |   73.94  145 |   73.43  145  ACC
 143  Texas A&M               =  74.60    9   4   65.07( 320)    0   1  |    0   2  |   74.50  144 |   74.59  142 |   75.07  129 |   77.95  104  SEC
 144  Jacksonville            =  74.37    2   5   82.34(  22)    0   0  |    0   3  |   74.43  145 |   74.38  143 |   74.11  144 |   72.00  160  ATLANTIC SUN
 145  High Point              =  74.33    6   6   69.43( 233)    0   0  |    0   0  |   74.69  143 |   73.98  145 |   73.43  147 |   71.26  168  BIG SOUTH
 146  Stony Brook             =  73.77    7   2   70.00( 216)    0   0  |    0   1  |   73.94  146 |   73.82  146 |   72.95  152 |   75.53  127  CAA
 147  Chattanooga             =  73.69    9   3   66.38( 306)    0   0  |    1   0  |   73.73  148 |   73.25  150 |   74.30  140 |   74.70  134  SOCON
 148  New Mexico State        =  73.59    9   4   67.72( 279)    0   0  |    0   0  |   73.67  149 |   73.56  147 |   73.30  148 |   70.91  174  CUSA
 149  St. Thomas              =  73.56    5   5   73.14( 133)    0   1  |    0   1  |   73.81  147 |   73.36  149 |   72.83  155 |   71.77  163  SUMMIT
 150  Elon                    =  73.31    6   5   69.67( 226)    0   1  |    0   2  |   73.54  150 |   73.10  152 |   72.70  156 |   70.32  179  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 151  Youngstown State        =  73.25    4   6   73.89( 119)    0   1  |    0   1  |   73.34  151 |   73.39  148 |   72.60  157 |   70.77  176  HORIZON
 152  Binghamton              =  73.15    7   6   76.29(  73)    0   0  |    0   1  |   73.14  152 |   73.18  151 |   73.12  149 |   75.96  123  AM. EAST
 153  Austin Peay             =  72.85    5   5   67.64( 282)    0   0  |    0   0  |   72.85  154 |   72.81  154 |   72.91  154 |   68.90  195  UAC
 154  Towson                  =  72.77    6   4   72.52( 148)    0   2  |    0   2  |   72.92  153 |   72.93  153 |   71.81  168 |   72.65  154  CAA
 155  UMBC                    =  72.63    6   6   68.20( 266)    0   1  |    0   1  |   72.76  156 |   72.62  155 |   72.08  162 |   68.67  201  AM. EAST
 156  Furman                  =  72.55    7   4   64.53( 327)    0   0  |    0   0  |   72.63  157 |   72.17  160 |   72.95  153 |   69.01  192  SOCON
 157  Sacramento State        =  72.45    6   4   67.02( 293)    0   0  |    0   0  |   72.78  155 |   71.96  163 |   71.97  165 |   70.29  181  BIG WEST
 158  Central Arkansas        =  72.37    3   6   74.44( 108)    0   1  |    0   1  |   72.15  161 |   72.52  156 |   73.04  150 |   68.80  198  UAC
 159  Ohio                    =  72.22    4   4   73.87( 121)    0   0  |    0   1  |   72.20  160 |   72.31  158 |   72.12  160 |   73.14  148  MAC
 160  Coastal Carolina        =  72.19    6   6   71.55( 174)    0   0  |    0   3  |   72.30  159 |   72.29  159 |   71.56  171 |   71.40  166  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 161  Drexel                  =  72.17    6   5   70.87( 194)    0   0  |    0   1  |   72.11  163 |   72.35  157 |   72.07  163 |   72.51  156  CAA
 162  New Mexico              =  72.17    3   7   76.32(  72)    0   0  |    0   1  |   72.13  162 |   72.10  161 |   72.45  158 |   70.94  173  MOUNTAIN WEST
 163  VCU                     =  72.11    7   5   66.94( 297)    0   1  |    0   2  |   72.34  158 |   71.97  162 |   71.37  172 |   69.91  185  A10
 164  Sam Houston             =  72.08    5   3   74.52( 107)    0   0  |    0   1  |   71.96  164 |   71.87  165 |   72.95  151 |   76.27  122  CUSA
 165  Arkansas State          =  71.84    4   8   71.60( 172)    0   1  |    0   1  |   71.48  170 |   71.59  169 |   73.84  146 |   69.20  190  SUN BELT
 166  Howard                  =  71.84    4  11   75.96(  79)    0   0  |    0   1  |   71.86  166 |   71.92  164 |   71.57  170 |   67.10  220  MEAC
 167  UC Davis                =  71.76    4   8   74.05( 115)    0   0  |    0   0  |   71.93  165 |   71.75  166 |   71.07  173 |   69.21  189  MOUNTAIN WEST
 168  La Salle                =  71.72    5   6   76.20(  75)    0   0  |    0   1  |   71.72  167 |   71.66  168 |   71.81  167 |   74.77  133  A10
 169  William & Mary          =  71.63    6   3   69.41( 234)    0   0  |    0   1  |   71.62  168 |   71.45  171 |   71.96  166 |   73.94  141  CAA
 170  Southern Utah           =  71.53    4   6   72.37( 152)    0   0  |    0   1  |   71.57  169 |   71.75  167 |   70.92  178 |   68.36  206  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 171  Northern Iowa           =  71.37    2   9   82.14(  25)    0   2  |    0   2  |   71.30  172 |   71.13  174 |   72.12  161 |   68.68  200  MVC
 172  South Dakota            =  71.33    5   6   67.38( 285)    0   0  |    0   0  |   71.35  171 |   71.52  170 |   70.94  177 |   68.64  202  SUMMIT
 173  Hawai'i                 =  71.31    2   8   79.90(  43)    0   0  |    0   3  |   71.18  174 |   71.15  173 |   72.19  159 |   70.97  172  MOUNTAIN WEST
 174  Boise State             =  71.17    5   7   68.20( 265)    0   0  |    0   1  |   71.14  175 |   70.97  175 |   71.62  169 |   67.87  212  PAC-12
 175  Idaho State             =  71.13    6   6   71.08( 190)    0   0  |    0   1  |   71.20  173 |   71.15  172 |   70.77  179 |   71.23  169  BIG SKY
 176  Vermont                 =  71.13    7   4   68.59( 253)    0   0  |    0   2  |   71.02  177 |   70.87  177 |   72.06  164 |   76.34  121  AM. EAST
 177  Holy Cross              =  71.01    5   7   75.30(  92)    0   0  |    0   1  |   71.04  176 |   70.92  176 |   71.06  174 |   70.81  175  PATRIOT
 178  Duquesne                =  70.66   10   3   66.27( 307)    0   1  |    0   1  |   70.94  178 |   70.14  179 |   70.37  181 |   74.93  132  A10
 179  Southern Illinois       =  70.32    9   3   64.72( 324)    0   0  |    0   1  |   70.28  179 |   70.39  178 |   70.34  183 |   72.11  159  MVC
 180  Providence              =  70.12    4  10   74.80( 103)    0   1  |    0   3  |   70.09  181 |   70.06  181 |   70.34  184 |   66.69  222  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 181  App State               =  70.02    5   7   75.54(  86)    0   0  |    0   1  |   70.22  180 |   70.07  180 |   69.02  193 |   71.50  164  SUN BELT
 182  Charlotte               =  69.96    4   7   71.99( 162)    0   0  |    0   0  |   69.86  184 |   69.90  185 |   70.53  180 |   68.81  197  AMERICAN
 183  Radford                 =  69.95    5   6   78.43(  50)    0   1  |    0   3  |   70.06  182 |   69.98  184 |   69.43  189 |   73.47  144  BIG SOUTH
 184  Charleston              =  69.92    4   5   73.03( 137)    0   1  |    0   2  |   69.77  185 |   69.67  187 |   71.02  175 |   73.14  149  CAA
 185  East Tennessee State    =  69.89    9   4   64.31( 333)    0   1  |    0   2  |   70.01  183 |   70.02  183 |   69.17  191 |   71.84  162  SOCON
 186  Old Dominion            =  69.80    4   6   73.01( 138)    0   0  |    0   2  |   69.58  188 |   69.66  188 |   70.97  176 |   71.88  161  SUN BELT
 187  Saint Louis             =  69.75    7   8   70.09( 214)    0   0  |    0   0  |   69.70  186 |   70.05  182 |   69.44  188 |   68.48  203  A10
 188  Navy                    =  69.67    5   7   78.00(  55)    0   1  |    0   3  |   69.60  187 |   69.77  186 |   69.80  187 |   73.50  143  PATRIOT
 189  Eastern Kentucky        =  69.58    8   3   62.55( 344)    0   1  |    0   1  |   69.46  189 |   69.59  190 |   70.04  186 |   74.46  136  UAC
 190  Florida Atlantic        =  69.38    6   7   69.90( 221)    0   1  |    0   2  |   69.41  190 |   69.43  191 |   69.19  190 |   67.98  210  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 191  Utah Valley             =  69.28    5   5   72.41( 150)    0   0  |    0   2  |   69.20  191 |   69.65  189 |   68.97  194 |   70.63  177  BIG WEST
 192  Penn State              =  69.19    2  11   82.44(  20)    0   2  |    0   4  |   69.01  194 |   68.98  193 |   70.35  182 |   69.12  191  BIG TEN
 193  Maine                   =  69.00    5   8   78.30(  51)    0   1  |    0   5  |   69.03  193 |   69.03  192 |   68.85  197 |   71.50  165  AM. EAST
 194  Iona                    =  68.89    8   5   67.00( 295)    0   1  |    0   1  |   68.88  196 |   68.92  195 |   68.88  196 |   68.89  196  METRO
 195  Fairleigh Dickinson     =  68.86    6   7   69.58( 230)    0   4  |    0   4  |   69.11  192 |   68.32  202 |   68.78  198 |   70.13  183  NEC
 196  Bradley                 =  68.83    6   7   71.65( 169)    0   0  |    0   2  |   68.87  197 |   68.96  194 |   68.44  199 |   71.21  170  MVC
 197  Bowling Green           =  68.75    5   6   69.94( 219)    0   1  |    0   1  |   68.69  199 |   68.68  198 |   69.10  192 |   68.26  207  MAC
 198  San Diego               =  68.75    9   5   67.33( 287)    0   0  |    0   1  |   68.96  195 |   68.91  196 |   67.50  210 |   70.45  178  WCC
 199  Air Force               =  68.68    4   8   69.65( 228)    0   0  |    0   0  |   68.71  198 |   68.79  197 |   68.34  201 |   65.84  228  MOUNTAIN WEST
 200  Montana                 =  68.52    4   5   79.09(  46)    0   0  |    0   2  |   68.62  200 |   68.57  199 |   68.01  204 |   69.97  184  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 201  Robert Morris           =  68.51    6   6   70.97( 192)    0   0  |    0   2  |   68.54  201 |   68.52  200 |   68.38  200 |   69.84  186  HORIZON
 202  Georgia Southern        =  68.34    3   8   65.41( 319)    0   0  |    0   0  |   68.12  203 |   67.87  203 |   70.17  185 |   64.79  248  SUN BELT
 203  East Texas A&M          =  68.26    4   7   72.42( 149)    0   1  |    0   1  |   68.33  202 |   68.34  201 |   67.82  206 |   64.04  256  SOUTHLAND
 204  Pacific                 =  67.81    4   7   73.42( 129)    0   1  |    0   1  |   67.89  204 |   67.78  204 |   67.51  209 |   68.92  194  WCC
 205  Brown                   =  67.45    6   7   67.40( 284)    0   1  |    0   1  |   67.17  206 |   67.28  206 |   68.96  195 |   67.39  216  IVY
 206  Troy                    =  67.17    5   7   69.94( 218)    0   1  |    0   2  |   67.02  210 |   67.12  209 |   67.93  205 |   70.29  182  SUN BELT
 207  Delaware                =  67.16    4   7   73.06( 136)    0   0  |    0   3  |   67.11  208 |   67.26  207 |   67.18  212 |   63.89  259  CUSA
 208  Florida International   =  67.13    5   5   62.00( 346)    0   0  |    0   1  |   66.93  211 |   66.93  212 |   68.33  202 |   65.33  236  CUSA
 209  Western Kentucky        =  67.09    4   6   69.49( 231)    0   1  |    0   1  |   67.23  205 |   67.21  208 |   66.25  221 |   64.80  247  CUSA
 210  Longwood                =  67.07    4   6   72.77( 144)    0   0  |    0   0  |   67.07  209 |   67.09  210 |   67.04  213 |   68.76  199  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 211  UNC Wilmington          =  66.99    5   2   61.64( 350)    0   0  |    0   0  |   67.16  207 |   67.29  205 |   65.74  232 |   64.82  246  CAA
 212  Stephen F. Austin       =  66.93    4   5   71.88( 166)    0   0  |    0   0  |   66.82  212 |   66.60  216 |   68.04  203 |   69.75  187  SOUTHLAND
 213  Bryant                  =  66.67    8   3   60.07( 359)    0   0  |    0   0  |   66.54  215 |   67.00  211 |   66.58  218 |   68.95  193  AM. EAST
 214  Drake                   =  66.64    6   8   68.91( 244)    0   1  |    0   1  |   66.49  217 |   66.89  213 |   66.81  214 |   66.65  223  MVC
 215  Eastern Michigan        =  66.61    2   9   74.73( 105)    0   1  |    0   3  |   66.61  213 |   66.52  217 |   66.77  215 |   63.13  268  MAC
 216  Western Michigan        =  66.32    4   5   69.18( 238)    0   0  |    0   1  |   66.51  216 |   65.76  227 |   66.58  219 |   65.99  227  MAC
 217  North Florida           =  66.28    5   7   72.12( 160)    0   0  |    0   0  |   66.37  218 |   66.80  214 |   64.92  243 |   66.23  226  ATLANTIC SUN
 218  Akron                   =  66.21    5   7   74.84( 102)    0   2  |    0   3  |   66.30  219 |   66.28  220 |   65.72  234 |   67.67  214  MAC
 219  Tarleton State          =  66.18    4   4   70.12( 213)    0   2  |    0   2  |   66.07  222 |   66.23  222 |   66.57  220 |   68.38  205  UAC
 220  Lamar                   =  66.14    4   7   69.59( 229)    0   0  |    0   0  |   66.00  223 |   65.90  224 |   67.19  211 |   65.20  238  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 221  Detroit Mercy           =  66.13    6   7   67.48( 283)    0   3  |    0   3  |   66.17  221 |   66.24  221 |   65.72  233 |   63.60  262  HORIZON
 222  UT Arlington            =  66.11    4   6   68.52( 255)    0   1  |    0   1  |   66.56  214 |   65.25  231 |   65.77  231 |   65.26  237  UAC
 223  Samford                 =  66.08    4   7   76.16(  77)    0   0  |    0   3  |   66.28  220 |   64.79  237 |   67.61  207 |   66.31  225  SOCON
 224  Seattle U               =  66.03    5   6   67.01( 294)    0   1  |    0   1  |   65.88  225 |   66.74  215 |   65.33  239 |   61.63  282  WCC
 225  UAB                     =  65.94    4   6   66.69( 301)    0   0  |    0   1  |   65.79  229 |   66.19  223 |   66.14  223 |   65.13  239  AMERICAN
 226  Purdue Fort Wayne       =  65.94    5   7   66.23( 309)    0   0  |    0   0  |   65.81  227 |   65.86  225 |   66.63  217 |   65.63  233  HORIZON
 227  Kansas City             =  65.87    3   9   76.20(  76)    0   2  |    0   2  |   65.96  224 |   65.71  228 |   65.78  230 |   63.15  267  SUMMIT
 228  St. Bonaventure         =  65.84    8   4   64.15( 334)    0   0  |    0   0  |   65.81  228 |   65.81  226 |   66.02  226 |   69.73  188  A10
 229  McNeese                 =  65.83    4   8   70.38( 205)    0   1  |    0   1  |   65.56  230 |   65.51  230 |   67.59  208 |   67.54  215  SOUTHLAND
 230  Yale                    =  65.80    7   4   62.60( 342)    0   0  |    0   0  |   65.82  226 |   65.57  229 |   66.13  225 |   65.84  229  IVY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 231  Southern                =  65.75    0  12   98.76(   2)    0   7  |    0   8  |   65.37  231 |   66.38  218 |   66.24  222 |   65.07  243  SWAC
 232  Western Illinois        =  65.37    5   5   67.80( 277)    0   2  |    0   2  |   64.80  236 |   66.35  219 |   65.98  227 |   71.39  167  OVC
 233  Loyola Chicago          =  65.19    4   9   73.92( 118)    0   0  |    0   0  |   65.06  232 |   65.08  232 |   65.96  229 |   66.48  224  A10
 234  Weber State             =  65.05    4   5   66.26( 308)    0   0  |    0   1  |   64.93  235 |   65.06  234 |   65.56  237 |   64.08  254  BIG SKY
 235  Hofstra                 =  65.05    5   4   66.03( 313)    0   0  |    0   0  |   65.01  233 |   65.07  233 |   65.17  242 |   67.92  211  CAA
 236  Oral Roberts            =  64.89    2  10   80.14(  40)    0   3  |    0   4  |   64.59  237 |   65.00  235 |   65.98  228 |   62.13  274  SUMMIT
 237  Lindenwood              =  64.89    2  10   71.25( 188)    0   1  |    0   1  |   64.42  240 |   64.99  236 |   66.67  216 |   63.12  269  OVC
 238  Wichita State           =  64.73    5   7   68.50( 256)    0   1  |    0   1  |   64.95  234 |   63.87  251 |   65.35  238 |   64.99  244  AMERICAN
 239  NJIT                    =  64.55    9   3   60.69( 356)    0   0  |    0   0  |   64.45  239 |   64.41  240 |   65.22  240 |   70.31  180  AM. EAST
 240  New Hampshire           =  64.53    7   5   61.87( 347)    0   0  |    0   0  |   64.48  238 |   64.58  239 |   64.66  244 |   63.92  258  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 241  UAlbany                 =  64.51    9   5   64.50( 328)    0   1  |    0   2  |   64.31  243 |   64.39  241 |   65.57  236 |   72.65  155  AM. EAST
 242  West Georgia            =  64.49    7   4   60.28( 358)    0   0  |    0   2  |   64.31  242 |   64.02  247 |   66.13  224 |   67.25  218  UAC
 243  Bucknell                =  64.25    3   9   68.41( 262)    0   0  |    0   0  |   64.20  245 |   64.26  243 |   64.47  245 |   58.44  302  PATRIOT
 244  Milwaukee               =  64.19    3  10   73.75( 125)    0   0  |    0   2  |   64.36  241 |   64.35  242 |   63.17  260 |   62.05  275  HORIZON
 245  Oakland                 =  64.14    4   6   76.08(  78)    0   0  |    0   2  |   64.23  244 |   64.10  245 |   63.78  253 |   67.17  219  HORIZON
 246  UL Monroe               =  64.13    2  10   75.40(  89)    0   1  |    0   3  |   63.74  251 |   64.24  244 |   65.57  235 |   63.15  266  SUN BELT
 247  Cal State Fullerton     =  64.03    5   5   66.98( 296)    0   0  |    0   0  |   63.79  250 |   63.96  248 |   65.19  241 |   66.88  221  BIG WEST
 248  UTEP                    =  63.95    7   5   66.88( 299)    0   0  |    0   0  |   64.03  246 |   63.88  250 |   63.73  254 |   67.77  213  MOUNTAIN WEST
 249  North Alabama           =  63.88    5   5   63.29( 339)    0   1  |    0   3  |   63.88  248 |   64.04  246 |   63.61  257 |   65.62  234  UAC
 250  North Carolina A&T      =  63.86    3   6   71.94( 164)    0   1  |    0   1  |   63.86  249 |   63.94  249 |   63.69  255 |   64.78  249  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 251  Incarnate Word          =  63.84    5   5   70.26( 210)    0   0  |    0   0  |   63.89  247 |   63.55  255 |   64.19  248 |   68.00  209  SOUTHLAND
 252  Siena                   =  63.80    8   6   62.80( 341)    0   0  |    0   0  |   63.69  252 |   64.59  238 |   62.83  265 |   65.58  235  METRO
 253  San José State          =  63.56    6   6   70.30( 208)    0   2  |    0   3  |   63.59  253 |   63.62  252 |   63.34  258 |   65.79  230  MOUNTAIN WEST
 254  Tennessee Tech          =  63.49    5   6   64.43( 330)    0   0  |    0   1  |   63.30  256 |   63.44  256 |   64.37  246 |   64.94  245  SOCON
 255  Nicholls                =  63.46    3   7   65.71( 316)    0   0  |    0   1  |   63.48  254 |   63.56  254 |   63.18  259 |   59.65  294  SOUTHLAND
 256  Nevada                  =  63.34    2  10   70.96( 193)    0   0  |    0   0  |   63.26  257 |   63.17  258 |   63.99  249 |   61.39  284  MOUNTAIN WEST
 257  Louisiana               =  63.32    5   8   68.45( 260)    0   0  |    0   0  |   63.34  255 |   63.62  253 |   62.64  266 |   61.87  277  SUN BELT
 258  UT Rio Grande Valley    =  63.26    2  11   77.03(  70)    0   1  |    0   2  |   63.14  258 |   63.17  259 |   63.94  251 |   61.31  287  SOUTHLAND
 259  IU Indianapolis         =  63.11    3   9   71.50( 175)    0   0  |    0   0  |   63.01  259 |   63.03  260 |   63.66  256 |   61.86  278  HORIZON
 260  Cleveland State         =  63.00    6   7   64.45( 329)    0   0  |    0   0  |   62.89  260 |   63.20  257 |   63.13  261 |   65.08  242  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 261  East Carolina           =  62.93    5   7   63.24( 340)    0   0  |    0   1  |   62.58  264 |   62.99  261 |   64.31  247 |   64.48  250  AMERICAN
 262  Western Carolina        =  62.70    8   3   58.21( 363)    0   0  |    0   1  |   62.76  261 |   62.82  263 |   62.21  271 |   64.23  252  SOCON
 263  Fordham                 =  62.65    6   6   59.00( 361)    0   1  |    0   1  |   62.50  265 |   62.38  266 |   63.78  252 |   62.15  273  A10
 264  Sacred Heart            =  62.58    3   9   67.35( 286)    0   0  |    0   1  |   62.65  262 |   62.61  264 |   62.23  270 |   55.75  325  METRO
 265  Indiana State           =  62.57    6   8   68.67( 250)    0   0  |    0   1  |   62.62  263 |   62.93  262 |   61.73  277 |   62.83  271  MVC
 266  Dartmouth               =  62.39    5   6   64.42( 331)    0   0  |    0   2  |   62.44  266 |   62.57  265 |   61.83  275 |   61.47  283  IVY
 267  Wyoming                 =  62.33    3   8   77.66(  62)    0   0  |    0   0  |   62.27  267 |   62.07  267 |   63.06  262 |   67.34  217  MOUNTAIN WEST
 268  SIU Edwardsville        =  62.19    5   6   68.44( 261)    0   1  |    0   1  |   62.17  268 |   62.02  269 |   62.63  267 |   65.64  231  OVC
 269  Quinnipiac              =  62.10    3   9   67.70( 280)    0   0  |    0   1  |   62.02  270 |   61.27  276 |   63.98  250 |   63.42  264  METRO
 270  Cal State Northridge    =  62.09    3   5   70.36( 206)    0   0  |    0   0  |   62.07  269 |   62.04  268 |   62.29  269 |   64.07  255  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 271  Mercyhurst              =  62.00    3  10   68.87( 245)    0   2  |    0   2  |   61.98  271 |   61.94  270 |   62.18  272 |   56.32  320  NEC
 272  UNC Greensboro          =  61.85    4   5   67.19( 289)    0   0  |    0   2  |   61.67  273 |   61.72  272 |   62.90  263 |   63.54  263  SOCON
 273  South Carolina Upstate  =  61.70    7   4   61.61( 351)    0   0  |    0   1  |   61.73  272 |   61.62  273 |   61.71  278 |   64.48  251  BIG SOUTH
 274  Little Rock             =  61.53    2   9   76.33(  71)    0   2  |    0   2  |   61.26  276 |   61.85  271 |   62.06  274 |   63.67  261  UAC
 275  Alabama A&M             =  61.46    2   6   85.17(  10)    0   2  |    0   4  |   61.22  277 |   61.24  277 |   62.88  264 |   65.13  241  SWAC
 276  Utah State              =  61.32    2  12   75.41(  88)    0   2  |    0   4  |   61.28  275 |   61.46  274 |   61.25  280 |   59.21  298  PAC-12
 277  Wofford                 =  61.22    5   6   69.38( 235)    0   1  |    0   2  |   60.99  279 |   61.22  278 |   62.16  273 |   65.64  232  SOCON
 278  Northern Arizona        =  61.19    2   8   80.55(  36)    0   1  |    0   3  |   61.29  274 |   61.19  279 |   60.76  282 |   65.13  240  BIG SKY
 279  Bethune-Cookman         =  61.11    5   6   65.75( 315)    0   0  |    0   2  |   61.13  278 |   61.35  275 |   60.58  283 |   59.26  297  SWAC
 280  Denver                  =  61.04    3   8   73.82( 123)    0   1  |    0   2  |   60.88  281 |   61.00  281 |   61.79  276 |   62.95  270  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 281  Canisius                =  60.73    6   8   67.06( 291)    0   1  |    0   1  |   60.89  280 |   60.77  283 |   59.96  290 |   61.64  280  METRO
 282  Norfolk State           =  60.69    3   8   80.42(  37)    0   2  |    0   3  |   60.55  282 |   60.74  284 |   61.20  281 |   68.25  208  MEAC
 283  Jacksonville State      =  60.63    2   7   66.12( 312)    0   0  |    0   0  |   60.31  284 |   60.94  282 |   61.42  279 |   60.22  292  CUSA
 284  Central Michigan        =  60.59    2   9   81.37(  28)    0   3  |    0   4  |   60.40  283 |   60.00  288 |   62.48  268 |   68.43  204  MAC
 285  Marist                  =  60.17    3  10   66.78( 300)    0   0  |    0   0  |   60.27  285 |   60.16  287 |   59.79  291 |   57.83  306  METRO
 286  Loyola Maryland         =  60.14    3   7   68.49( 258)    0   0  |    0   0  |   60.22  286 |   60.40  285 |   59.31  296 |   61.21  289  PATRIOT
 287  Stetson                 =  60.11    2  11   74.00( 116)    0   1  |    0   3  |   60.14  287 |   59.96  289 |   60.27  285 |   59.96  293  ATLANTIC SUN
 288  Kent State              =  60.05    1  10   71.37( 181)    0   1  |    0   2  |   59.87  288 |   60.33  286 |   60.34  284 |   61.92  276  MAC
 289  Winthrop                =  59.81    3   9   69.47( 232)    0   1  |    0   2  |   59.70  290 |   59.93  290 |   60.04  288 |   57.98  305  BIG SOUTH
 290  Hampton                 =  59.80    2   7   67.78( 278)    0   0  |    0   0  |   59.39  292 |   61.16  280 |   59.05  300 |   56.44  319  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 291  Wright State            =  59.77    1  10   72.04( 161)    0   2  |    0   3  |   59.85  289 |   59.47  291 |   59.99  289 |   55.99  322  HORIZON
 292  Eastern Illinois        =  59.57    2  13   78.28(  53)    0   1  |    0   1  |   59.69  291 |   59.37  292 |   59.39  294 |   57.68  310  OVC
 293  Southeast Missouri Stat =  59.27    3  11   76.28(  74)    0   2  |    0   2  |   59.28  293 |   58.70  298 |   60.27  286 |   63.24  265  OVC
 294  Northeastern            =  59.05    3   6   63.38( 337)    0   0  |    0   0  |   59.12  294 |   59.34  293 |   58.25  306 |   57.81  307  CAA
 295  Arkansas-Pine Bluff     =  58.88    2  10   75.75(  85)    0   0  |    0   1  |   58.85  296 |   58.87  296 |   58.98  301 |   57.28  313  SWAC
 296  Cornell                 =  58.87    5   7   63.30( 338)    0   1  |    0   1  |   58.79  297 |   58.91  295 |   59.14  298 |   61.12  290  IVY
 297  Rider                   =  58.78    5   6   60.91( 354)    0   0  |    0   0  |   58.86  295 |   58.40  303 |   59.15  297 |   58.21  303  METRO
 298  Lipscomb                =  58.76    1  10   73.89( 120)    0   1  |    0   2  |   58.62  298 |   58.63  301 |   59.59  292 |   56.05  321  ATLANTIC SUN
 299  Georgia State           =  58.75    1  11   71.40( 180)    0   2  |    0   2  |   58.54  300 |   58.47  302 |   60.20  287 |   58.68  300  SUN BELT
 300  Northwestern State      =  58.65    3   9   73.12( 134)    0   3  |    0   3  |   58.51  301 |   58.72  297 |   59.10  299 |   61.63  281  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 301  South Alabama           =  58.63    3  10   72.31( 155)    0   1  |    0   1  |   58.35  302 |   58.93  294 |   59.32  295 |   63.88  260  SUN BELT
 302  Valparaiso              =  58.60    1  11   72.38( 151)    0   0  |    0   2  |   58.62  299 |   58.67  299 |   58.40  304 |   51.22  348  MVC
 303  Saint Mary's            =  58.51    1  10   72.54( 146)    0   0  |    0   0  |   58.33  303 |   58.37  304 |   59.58  293 |   61.37  285  WCC
 304  Cal State Bakersfield   =  58.16    1  10   71.29( 185)    0   2  |    0   3  |   58.24  304 |   58.11  307 |   57.93  308 |   54.70  330  BIG WEST
 305  Northern Illinois       =  58.09    3  10   66.43( 304)    0   1  |    0   1  |   58.09  305 |   58.33  305 |   57.63  309 |   58.18  304  HORIZON
 306  Buffalo                 =  58.06    4   8   68.50( 257)    0   0  |    0   1  |   58.01  306 |   58.67  300 |   57.13  310 |   61.29  288  MAC
 307  American University     =  58.03    1   9   70.81( 196)    0   0  |    0   1  |   57.96  307 |   58.07  308 |   58.22  307 |   53.45  336  PATRIOT
 308  UC Riverside            =  57.60    0   9   73.78( 124)    0   0  |    0   0  |   57.56  309 |   57.32  313 |   58.30  305 |   57.45  312  BIG WEST
 309  Northern Kentucky       =  57.58    2  10   77.97(  56)    0   3  |    0   4  |   57.32  311 |   57.75  309 |   58.42  303 |   62.80  272  HORIZON
 310  Maryland Eastern Shore  =  57.58    1  11   82.81(  17)    0   0  |    0   3  |   57.25  312 |   57.72  310 |   58.70  302 |   61.81  279  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 311  Jackson State           =  57.54    1   8   75.10(  96)    0   0  |    0   1  |   57.73  308 |   57.52  312 |   56.79  315 |   57.10  314  SWAC
 312  Morehead State          =  57.44    0  12   71.40( 179)    0   3  |    0   3  |   57.49  310 |   57.65  311 |   56.83  314 |   53.81  334  OVC
 313  Mercer                  =  57.10    7   4   58.44( 362)    0   0  |    0   1  |   57.06  313 |   57.28  314 |   56.94  312 |   64.00  257  SOCON
 314  Coppin State            =  56.76    2  12   77.38(  67)    0   2  |    0   3  |   56.87  314 |   56.72  316 |   56.38  320 |   59.18  299  MEAC
 315  Omaha                   =  56.73    5   9   71.26( 187)    0   1  |    0   2  |   56.60  317 |   58.27  306 |   54.44  326 |   61.11  291  SUMMIT
 316  Campbell                =  56.67    2  11   69.16( 239)    0   0  |    0   2  |   56.62  316 |   56.62  317 |   56.99  311 |   59.42  296  CAA
 317  Portland State          =  56.65    0  12   75.78(  84)    0   1  |    0   1  |   56.85  315 |   56.78  315 |   55.54  321 |   52.78  340  BIG SKY
 318  Tennessee State         =  56.37    4   9   74.32( 111)    0   3  |    0   4  |   56.39  318 |   56.28  319 |   56.44  319 |   61.32  286  OVC
 319  UMass Lowell            =  56.18    6   6   59.01( 360)    0   0  |    0   0  |   55.90  321 |   56.57  318 |   56.68  317 |   57.03  315  AM. EAST
 320  Alabama State           =  56.06    1   8   71.25( 189)    0   0  |    0   2  |   55.92  320 |   55.93  320 |   56.93  313 |   55.73  326  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 321  Long Island University  =  55.88    2   9   69.68( 225)    0   0  |    0   0  |   55.99  319 |   55.85  321 |   55.50  322 |   55.75  324  NEC
 322  Boston University       =  55.81    2  10   62.56( 343)    0   0  |    0   0  |   55.69  322 |   55.70  324 |   56.51  318 |   53.14  338  PATRIOT
 323  Kennesaw State          =  55.67    2   8   67.80( 276)    0   0  |    0   1  |   55.40  324 |   55.71  323 |   56.76  316 |   59.46  295  CUSA
 324  New Haven               =  55.61    2   8   64.59( 326)    0   1  |    0   2  |   55.65  323 |   55.76  322 |   55.18  324 |   51.45  346  NEC
 325  Grambling               =  55.03    1  11   81.62(  26)    0   2  |    0   3  |   55.26  325 |   54.88  326 |   54.31  327 |   57.73  309  SWAC
 326  Houston Christian       =  54.69    2  10   72.83( 142)    0   0  |    0   2  |   54.56  327 |   54.61  327 |   55.40  323 |   55.17  327  SOUTHLAND
 327  Utah Tech               =  54.68    2   8   69.04( 241)    0   0  |    0   0  |   54.66  326 |   54.57  328 |   54.95  325 |   58.45  301  BIG SKY
 328  Queens University       =  54.23    3   7   64.42( 332)    0   1  |    0   2  |   54.12  329 |   54.47  329 |   54.22  328 |   56.99  316  ATLANTIC SUN
 329  UT Martin               =  54.21    3   9   75.91(  81)    0   0  |    0   3  |   53.84  331 |   55.27  325 |   53.80  332 |   64.09  253  OVC
 330  Cal Poly                =  54.21    2   6   72.23( 157)    0   2  |    0   2  |   54.28  328 |   54.14  331 |   54.01  331 |   57.80  308  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 331  SE Louisiana            =  53.99    3   9   70.97( 191)    0   3  |    0   3  |   53.91  330 |   54.15  330 |   54.02  330 |   55.81  323  SOUTHLAND
 332  Manhattan               =  53.76    3   8   62.52( 345)    0   0  |    0   1  |   53.72  333 |   54.06  332 |   53.37  335 |   56.71  318  METRO
 333  North Dakota            =  53.73    2   6   68.06( 268)    0   1  |    0   1  |   53.63  334 |   53.73  333 |   54.18  329 |   56.83  317  SUMMIT
 334  Lafayette               =  53.47    1   9   64.91( 323)    0   0  |    0   2  |   53.75  332 |   52.82  336 |   53.48  334 |   51.78  345  PATRIOT
 335  Saint Peter's           =  53.03    1   9   73.09( 135)    0   0  |    0   1  |   52.89  335 |   53.34  335 |   53.04  336 |   50.93  351  METRO
 336  Texas A&M-Corpus Christ =  53.00    2   7   70.16( 212)    0   1  |    0   1  |   52.87  336 |   53.51  334 |   52.58  338 |   53.79  335  SOUTHLAND
 337  Le Moyne                =  52.64    3  10   70.34( 207)    0   2  |    0   3  |   52.63  337 |   52.17  337 |   53.60  333 |   52.76  341  NEC
 338  Stonehill               =  52.07    1  11   71.97( 163)    0   2  |    0   2  |   52.14  338 |   51.60  340 |   52.62  337 |   52.02  343  NEC
 339  Long Beach State        =  51.91    0  10   74.66( 106)    0   0  |    0   1  |   51.89  339 |   51.94  338 |   51.96  340 |   52.34  342  BIG WEST
 340  Merrimack               =  51.64    0  12   70.72( 198)    0   0  |    0   1  |   51.49  340 |   51.55  341 |   52.48  339 |   53.37  337  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 341  Evansville              =  51.38    1  13   68.92( 243)    0   2  |    0   2  |   51.21  341 |   51.65  339 |   51.61  341 |   53.92  333  MVC
 342  Florida A&M             =  50.23    0   8   68.77( 248)    0   0  |    0   1  |   50.06  342 |   50.48  342 |   50.49  343 |   47.24  357  SWAC
 343  West Florida            =  49.75    2   9   63.54( 336)    0   0  |    0   0  |   49.71  343 |   49.75  343 |   49.91  346 |   51.09  350  ATLANTIC SUN
 344  Colgate                 =  49.61    2   7   61.85( 348)    0   0  |    0   0  |   49.45  345 |   49.48  344 |   50.57  342 |   54.26  331  PATRIOT
 345  Morgan State            =  49.56    0  14   82.33(  23)    0   3  |    0   4  |   49.68  344 |   49.17  346 |   49.77  347 |   47.29  356  MEAC
 346  South Carolina State    =  49.33    6   9   61.22( 352)    0   0  |    0   2  |   49.32  346 |   48.89  348 |   50.20  345 |   54.25  332  MEAC
 347  UNC Asheville           =  49.27    2   9   66.50( 303)    0   0  |    0   1  |   49.19  347 |   49.28  345 |   49.56  348 |   54.94  329  BIG SOUTH
 348  Mount St. Mary's        =  48.87    3  10   69.89( 222)    0   2  |    0   3  |   48.64  348 |   48.70  349 |   50.20  344 |   57.61  311  METRO
 349  North Carolina Central  =  48.65    1  13   73.28( 130)    0   2  |    0   3  |   48.22  349 |   49.15  347 |   49.53  349 |   52.80  339  MEAC
 350  Gardner-Webb            =  48.37    0  11   64.91( 322)    0   1  |    0   2  |   48.21  350 |   48.62  350 |   48.64  350 |   47.69  355  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 351  Central Connecticut     =  47.13    3  11   66.19( 311)    0   0  |    0   1  |   47.50  351 |   46.55  353 |   46.61  352 |   51.21  349  NEC
 352  Alcorn State            =  47.03    0   7   84.22(  11)    0   0  |    0   3  |   46.79  353 |   47.15  351 |   47.87  351 |   55.03  328  SWAC
 353  Presbyterian            =  46.82    0  10   68.87( 246)    0   0  |    0   0  |   46.95  352 |   46.95  352 |   46.02  355 |   40.79  362  BIG SOUTH
 354  Bellarmine              =  45.87    0  11   75.84(  83)    0   2  |    0   2  |   45.83  354 |   45.73  356 |   46.29  354 |   39.49  363  ATLANTIC SUN
 355  Texas Southern          =  45.62    0  13   82.20(  24)    0   3  |    0   3  |   45.30  355 |   45.96  355 |   46.40  353 |   49.52  352  SWAC
 356  Delaware State          =  45.54    1  11   73.60( 127)    0   0  |    0   1  |   45.23  356 |   46.27  354 |   45.49  356 |   51.96  344  MEAC
 357  Charleston Southern     =  44.42    1  13   69.93( 220)    0   0  |    0   0  |   44.17  357 |   44.64  357 |   45.04  358 |   51.25  347  BIG SOUTH
 358  Chicago State           =  44.22    1  12   71.46( 176)    0   1  |    0   1  |   43.90  358 |   44.33  358 |   45.34  357 |   48.64  353  NEC
 359  Prairie View A&M        =  43.26    0   6   80.36(  38)    0   1  |    0   1  |   43.15  359 |   43.02  359 |   44.18  359 |   43.42  359  SWAC
 360  LSU New Orleans         =  42.04    0  13   68.60( 252)    0   0  |    0   1  |   41.40  360 |   42.70  360 |   43.54  360 |   43.18  360  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.45]       [  3.56]       [  2.97]
 361  Niagara                 =  41.37    1  11   63.97( 335)    0   1  |    0   1  |   41.12  361 |   41.63  361 |   41.96  361 |   44.42  358  METRO
 362  Mississippi Valley Stat =  38.33    0  13   67.12( 290)    0   0  |    0   0  |   37.65  362 |   39.35  362 |   39.34  363 |   41.94  361  SWAC
 363  Wagner                  =  38.19    0  10   74.42( 109)    0   0  |    0   3  |   37.55  363 |   38.83  363 |   39.76  362 |   48.40  354  NEC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.54     16   South Carolina
   2  BIG TEN                     96.73     18   Michigan
   3  ACC                         90.02     18   Duke
   4  BIG 12                      88.98     16   TCU
   5  BIG EAST                    84.58     11   UConn
   6  PAC-12                      76.21      9   Oregon State
   7  IVY                         75.30      8   Columbia
   8  A10                         75.05     14   Rhode Island
   9  AMERICAN                    74.58     13   South Florida
  10  WCC                         71.39     10   Portland
  11  SUN BELT                    70.68     14   James Madison
  12  BIG SKY                     70.36     11   Montana State
  13  MVC                         69.85     11   Murray State
  14  CUSA                        69.68     10   Missouri State
  15  MOUNTAIN WEST               69.61     10   UNLV
  16  MAC                         69.49     12   Miami (OH)
  17  SUMMIT                      69.20      8   South Dakota State
  18  UAC                         68.83      9   Abilene Christian
  19  CAA                         67.76     13   Monmouth
  20  AM. EAST                    66.93      9   Binghamton
  21  BIG WEST                    66.01     12   California Baptist
  22  HORIZON                     65.93     12   Green Bay
  23  SOCON                       65.40      9   Chattanooga
  24  PATRIOT                     63.54     10   Army
  25  OVC                         61.80      9   Southern Indiana
  26  ATLANTIC SUN                60.58      8   Florida Gulf Coast
  27  SOUTHLAND                   60.01     12   East Texas A&M
  28  METRO                       59.65     13   Fairfield
  29  BIG SOUTH                   57.97      9   High Point
  30  MEAC                        54.99      8   Howard
  31  SWAC                        53.36     12   Southern
  32  NEC                         52.96      9   Fairleigh Dickinson
```
