# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-30. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 30 Wednesday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.31 = 8.3 points. The chance of winning is about
NORMDIST(margin / 11.8): favoured by 8.3, the home team wins 76% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
   1  LSU                     = 122.24   15   0   67.27( 288)    1   0  |    3   0  |  122.54    1 |  122.08    1 |  121.29    1 |  117.90    3  SEC
   2  South Carolina          = 121.70   16   0   89.11(   4)    7   0  |    9   0  |  121.82    2 |  121.66    2 |  121.25    2 |  121.92    1  SEC
   3  Michigan                = 119.62   13   0   81.00(  30)    4   0  |    6   0  |  120.10    3 |  119.38    3 |  118.03    3 |  113.42    4  BIG TEN
   4  Texas                   = 114.97   16   0   78.99(  47)    5   0  |    6   0  |  114.94    4 |  115.33    4 |  114.44    4 |  119.17    2  SEC
   5  UConn                   = 114.45   10   5  101.91(   1)    5   5  |    5   5  |  114.60    5 |  114.48    5 |  113.72    5 |  110.34    5  BIG EAST
   6  USC                     = 112.91   14   1   87.80(   5)    4   1  |    7   1  |  113.33    6 |  112.98    6 |  110.98    6 |  107.50    7  BIG TEN
   7  Duke                    = 107.12    8   5   92.66(   3)    1   4  |    3   5  |  107.28    7 |  107.20    7 |  106.30    8 |  102.43   12  ACC
   8  Notre Dame              = 106.35   12   2   85.53(   8)    2   2  |    3   2  |  106.81    8 |  106.37    8 |  104.37   13 |  105.36    9  ACC
   9  UCLA                    = 106.19   11   3   85.28(  10)    1   3  |    3   3  |  106.20    9 |  106.09    9 |  106.35    7 |  109.33    6  BIG TEN
  10  Louisville              = 105.83   14   2   72.02( 164)    1   2  |    3   2  |  105.93   11 |  105.77   10 |  105.54   10 |  104.20   11  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
  11  Tennessee               = 105.82   13   3   71.99( 166)    1   2  |    1   3  |  106.02   10 |  105.44   11 |  105.66    9 |   97.10   24  SEC
  12  Iowa                    = 105.43   13   1   79.85(  41)    3   1  |    6   1  |  105.53   12 |  105.28   12 |  105.27   11 |  105.07   10  BIG TEN
  13  Kentucky                = 104.91   14   0   68.21( 264)    1   0  |    4   0  |  105.02   13 |  105.18   14 |  103.98   15 |  105.78    8  SEC
  14  Oklahoma                = 104.89   12   2   70.29( 215)    1   1  |    4   1  |  104.89   14 |  105.24   13 |  104.22   14 |  101.57   14  SEC
  15  Vanderbilt              = 104.57   13   2   66.28( 316)    0   2  |    0   2  |  104.52   15 |  104.60   15 |  104.74   12 |   98.90   22  SEC
  16  Maryland                = 103.48   11   3   77.30(  63)    1   3  |    2   3  |  103.53   16 |  103.99   16 |  102.31   17 |  101.33   15  BIG TEN
  17  Illinois                = 103.08   13   1   68.16( 265)    0   1  |    1   1  |  103.46   17 |  103.10   17 |  101.43   19 |   95.78   27  BIG TEN
  18  Ohio State              = 102.89   12   2   76.54(  71)    0   2  |    2   2  |  102.98   18 |  102.91   18 |  102.47   16 |  101.08   17  BIG TEN
  19  Nebraska                = 102.22   11   2   69.56( 235)    0   2  |    1   2  |  102.42   19 |  102.33   19 |  101.11   20 |   96.10   26  BIG TEN
  20  Washington              = 101.59   13   1   73.24( 132)    2   1  |    2   1  |  101.82   20 |  101.05   20 |  101.63   18 |   99.93   19  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
  21  TCU                     = 100.76   14   2   71.53( 175)    0   1  |    1   2  |  101.05   21 |  101.02   21 |   99.03   26 |   99.15   21  BIG 12
  22  Minnesota               = 100.22   14   1   73.99( 116)    0   1  |    0   1  |  100.15   22 |  100.18   22 |  100.61   21 |  100.41   18  BIG TEN
  23  Baylor                  =  99.84   13   2   70.97( 194)    0   2  |    0   2  |   99.98   23 |   99.88   23 |   99.15   25 |   94.16   31  BIG 12
  24  Michigan State          =  99.64   12   2   70.09( 222)    0   1  |    0   2  |   99.67   24 |   99.60   26 |   99.61   23 |   98.43   23  BIG TEN
  25  Oklahoma State          =  99.54   12   4   77.14(  65)    0   3  |    1   3  |   99.56   25 |   99.60   25 |   99.34   24 |   92.24   35  BIG 12
  26  North Carolina          =  99.42   13   3   77.08(  66)    0   3  |    2   3  |   99.20   26 |   99.82   24 |   99.65   22 |   99.71   20  ACC
  27  Virginia Tech           =  98.76   15   0   69.85( 229)    3   0  |    3   0  |   98.77   27 |   98.77   27 |   98.69   27 |  101.70   13  ACC
  28  West Virginia           =  96.87   13   1   78.01(  55)    0   1  |    0   1  |   96.84   28 |   96.81   28 |   97.10   28 |  101.27   16  BIG 12
  29  Mississippi State       =  95.56   13   1   71.20( 187)    0   1  |    2   1  |   95.62   29 |   95.72   29 |   95.02   32 |   94.59   30  SEC
  30  NC State                =  95.37   10   5   81.31(  27)    0   2  |    0   4  |   95.42   31 |   95.29   31 |   95.31   30 |   91.73   37  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
  31  Miami                   =  95.26   13   3   68.71( 251)    0   3  |    1   3  |   95.53   30 |   94.63   32 |   95.31   29 |   91.45   38  ACC
  32  Alabama                 =  95.20   13   3   61.89( 347)    0   0  |    0   1  |   95.07   32 |   95.47   30 |   95.24   31 |   85.60   55  SEC
  33  Indiana                 =  93.98   13   2   73.26( 131)    0   0  |    0   1  |   94.13   33 |   94.13   33 |   93.08   34 |   88.72   44  BIG TEN
  34  Ole Miss                =  93.46   12   2   66.86( 301)    0   1  |    1   1  |   93.60   34 |   93.02   34 |   93.64   33 |   94.66   29  SEC
  35  Arizona State           =  92.82   16   0   71.76( 172)    0   0  |    1   0  |   92.84   35 |   92.80   35 |   92.77   35 |   97.07   25  BIG 12
  36  Butler                  =  91.25   16   0   69.17( 242)    0   0  |    1   0  |   91.51   36 |   91.51   36 |   89.68   44 |   90.40   41  BIG EAST
  37  St. John's              =  91.08   12   4   74.70( 102)    0   2  |    0   3  |   91.29   37 |   91.30   37 |   89.74   43 |   84.93   59  BIG EAST
  38  Wisconsin               =  91.03   10   5   68.51( 259)    0   2  |    0   3  |   91.21   38 |   90.97   38 |   90.42   38 |   80.39   89  BIG TEN
  39  Oregon                  =  90.94   10   6   80.38(  35)    0   2  |    2   3  |   91.04   39 |   90.84   39 |   90.70   36 |   87.49   46  BIG TEN
  40  Montana State           =  90.40    6   3   85.50(   9)    0   2  |    1   2  |   90.49   40 |   90.47   40 |   89.91   41 |   88.10   45  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
  41  Columbia                =  90.28   12   3   83.12(  14)    0   3  |    1   3  |   90.22   42 |   90.38   41 |   90.37   39 |   94.68   28  IVY
  42  California              =  90.09   13   1   72.16( 160)    0   1  |    0   1  |   90.28   41 |   90.19   42 |   89.06   47 |   92.26   34  ACC
  43  Fairfield               =  90.03   11   4   76.38(  72)    0   0  |    1   2  |   89.96   43 |   90.01   44 |   90.34   40 |   85.64   54  METRO
  44  BYU                     =  89.68   13   3   72.61( 145)    0   0  |    0   1  |   89.90   44 |   89.51   46 |   89.08   46 |   86.54   52  BIG 12
  45  Iowa State              =  89.48   12   3   70.08( 224)    1   2  |    1   2  |   89.30   47 |   89.34   47 |   90.50   37 |   93.36   32  BIG 12
  46  Clemson                 =  89.45   13   3   67.31( 287)    0   3  |    0   3  |   89.59   45 |   89.58   45 |   88.65   49 |   91.08   39  ACC
  47  Georgia                 =  89.36   12   3   67.76( 278)    0   0  |    0   1  |   89.28   48 |   89.27   48 |   89.87   42 |   87.02   48  SEC
  48  Green Bay               =  89.29    9   3   80.75(  34)    0   2  |    2   2  |   89.44   46 |   89.18   49 |   88.86   48 |   86.56   51  HORIZON
  49  Virginia                =  89.21   11   5   73.15( 136)    0   2  |    0   3  |   89.04   49 |   90.14   43 |   88.18   51 |   84.86   60  ACC
  50  Utah                    =  88.50   10   4   72.62( 144)    0   1  |    0   4  |   88.61   50 |   88.52   50 |   87.99   52 |   84.13   63  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
  51  Kansas State            =  88.50   13   3   75.70(  85)    0   1  |    2   2  |   88.55   51 |   87.74   53 |   89.68   45 |   90.35   42  BIG 12
  52  Princeton               =  88.46   11   3   81.77(  24)    0   1  |    0   1  |   88.49   52 |   88.44   51 |   88.38   50 |   90.72   40  IVY
  53  Syracuse                =  87.78   11   2   70.63( 201)    1   1  |    2   1  |   87.79   53 |   87.73   54 |   87.82   53 |   92.51   33  ACC
  54  Florida                 =  87.73   10   4   70.28( 216)    0   0  |    0   2  |   87.49   54 |   88.31   52 |   87.72   54 |   84.82   61  SEC
  55  Texas Tech              =  87.30   10   4   76.11(  78)    0   1  |    0   3  |   87.34   56 |   87.19   57 |   87.32   55 |   90.18   43  BIG 12
  56  Harvard                 =  87.15    9   6   81.87(  22)    0   3  |    0   4  |   87.41   55 |   86.84   59 |   86.62   57 |   85.39   57  IVY
  57  Rhode Island            =  87.15    9   5   72.63( 143)    0   0  |    0   3  |   87.21   57 |   87.46   55 |   86.29   61 |   83.38   72  A10
  58  Rutgers                 =  87.05   13   3   66.56( 309)    0   1  |    0   2  |   87.21   58 |   87.21   56 |   86.04   64 |   83.40   71  BIG TEN
  59  Colorado                =  86.84   12   2   73.05( 140)    0   0  |    2   1  |   86.93   59 |   86.85   58 |   86.47   58 |   91.92   36  BIG 12
  60  Villanova               =  86.77    9   7   84.14(  11)    0   3  |    1   4  |   86.85   60 |   86.79   60 |   86.43   60 |   87.36   47  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
  61  South Florida           =  86.44   12   3   74.32( 113)    0   0  |    0   0  |   86.18   62 |   86.75   61 |   87.01   56 |   86.04   53  AMERICAN
  62  South Dakota State      =  86.41    7   6   86.45(   7)    0   3  |    1   4  |   86.45   61 |   86.49   62 |   86.12   62 |   86.66   50  SUMMIT
  63  Kansas                  =  85.94    9   6   78.03(  54)    0   3  |    0   4  |   85.95   63 |   85.83   63 |   86.09   63 |   83.45   69  BIG 12
  64  Florida State           =  85.79   11   3   73.16( 134)    0   1  |    1   2  |   85.93   64 |   85.74   64 |   85.26   66 |   85.41   56  ACC
  65  Louisiana Tech          =  85.55   10   3   70.40( 208)    0   0  |    0   2  |   85.57   65 |   85.60   65 |   85.42   65 |   83.84   66  SUN BELT
  66  James Madison           =  85.42   11   5   72.19( 159)    0   0  |    0   2  |   85.49   66 |   84.70   66 |   86.44   59 |   82.84   76  SUN BELT
  67  UNLV                    =  84.20    7   5   80.21(  38)    0   2  |    0   4  |   84.39   67 |   84.14   67 |   83.48   69 |   82.82   77  MOUNTAIN WEST
  68  Miami (OH)              =  84.06    8   3   75.36(  92)    0   1  |    0   2  |   84.29   69 |   84.12   68 |   82.92   74 |   83.80   67  MAC
  69  Davidson                =  83.65    7   9   78.83(  48)    0   2  |    0   6  |   83.57   71 |   83.69   69 |   83.96   67 |   76.03  125  A10
  70  Murray State            =  83.53   11   4   68.98( 245)    0   0  |    0   1  |   83.53   72 |   83.47   72 |   83.67   68 |   80.64   88  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
  71  Pittsburgh              =  83.49   10   3   63.56( 336)    0   1  |    0   1  |   84.35   68 |   82.88   77 |   80.92   88 |   74.29  138  ACC
  72  Seton Hall              =  83.48    7  10   82.69(  15)    0   2  |    0   6  |   83.48   73 |   83.58   71 |   83.30   70 |   78.44   98  BIG EAST
  73  Rice                    =  83.47   12   2   68.78( 250)    0   0  |    0   0  |   83.61   70 |   83.29   73 |   83.22   72 |   86.97   49  AMERICAN
  74  Arizona                 =  83.32   10   4   75.78(  84)    0   3  |    0   4  |   83.36   74 |   83.27   74 |   83.26   71 |   83.99   65  BIG 12
  75  Creighton               =  83.08    8   6   82.19(  19)    0   2  |    0   3  |   82.94   77 |   83.60   70 |   82.76   76 |   82.24   82  BIG EAST
  76  Saint Joseph's          =  82.98    7   5   81.62(  25)    0   2  |    0   3  |   83.11   75 |   83.06   76 |   82.25   79 |   83.03   75  A10
  77  Auburn                  =  82.82   11   4   74.50( 108)    0   0  |    1   0  |   82.94   76 |   83.23   75 |   81.55   81 |   83.51   68  SEC
  78  Richmond                =  82.64   12   3   69.84( 230)    0   0  |    1   0  |   82.71   78 |   82.63   79 |   82.40   78 |   84.98   58  A10
  79  Oregon State            =  82.59    8   5   79.50(  45)    0   1  |    3   2  |   82.51   80 |   82.65   78 |   82.84   75 |   82.71   78  PAC-12
  80  Gonzaga                 =  82.43    8   6   77.89(  58)    0   1  |    0   3  |   82.28   81 |   82.38   82 |   83.19   73 |   82.34   81  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
  81  Abilene Christian       =  82.37    8   1   68.88( 248)    0   1  |    0   1  |   82.61   79 |   82.43   81 |   81.22   83 |   81.96   83  UAC
  82  Missouri                =  82.11   11   4   67.45( 285)    0   1  |    0   1  |   82.19   83 |   82.06   85 |   81.84   80 |   80.00   94  SEC
  83  Pennsylvania            =  82.07    9   3   73.37( 128)    0   1  |    0   2  |   82.18   84 |   82.27   83 |   81.19   84 |   84.11   64  IVY
  84  Idaho                   =  82.04   10   1   66.97( 298)    0   0  |    0   0  |   82.03   85 |   82.62   80 |   80.98   87 |   83.45   70  BIG SKY
  85  Portland                =  82.01    7   5   74.46( 109)    0   0  |    0   3  |   82.22   82 |   82.08   84 |   81.01   86 |   77.26  113  WCC
  86  Georgia Tech            =  81.74    7   7   79.61(  43)    0   1  |    1   5  |   81.81   87 |   81.71   87 |   81.54   82 |   79.28   96  ACC
  87  Illinois State          =  81.64    9   4   73.73( 125)    0   0  |    1   1  |   81.96   86 |   81.93   86 |   79.74   91 |   80.02   93  MVC
  88  Cincinnati              =  81.48   10   5   74.19( 114)    0   2  |    0   2  |   81.34   88 |   81.17   88 |   82.69   77 |   81.27   84  BIG 12
  89  North Dakota State      =  80.81    4   7   80.75(  33)    0   0  |    0   2  |   80.74   89 |   80.78   89 |   81.19   85 |   77.51  108  SUMMIT
  90  Arkansas                =  80.36   12   1   67.11( 291)    0   0  |    0   0  |   80.70   90 |   79.52   96 |   80.46   90 |   83.26   73  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
  91  Missouri State          =  80.17    9   5   72.32( 155)    0   1  |    0   1  |   80.33   91 |   80.09   91 |   79.65   93 |   76.78  118  CUSA
  92  Tulsa                   =  80.09    9   3   64.78( 329)    1   0  |    1   0  |   79.81   95 |   80.46   90 |   80.61   89 |   76.97  115  AMERICAN
  93  Houston                 =  80.08    9   6   73.85( 121)    0   3  |    0   5  |   80.30   92 |   80.04   92 |   79.18   94 |   78.02  104  BIG 12
  94  George Mason            =  80.02   11   5   74.42( 110)    0   1  |    0   1  |   80.10   93 |   80.03   93 |   79.68   92 |   82.49   79  A10
  95  Temple                  =  79.89    9   4   78.53(  50)    0   0  |    0   2  |   80.09   94 |   80.01   94 |   78.82   99 |   82.38   80  AMERICAN
  96  Santa Clara             =  79.42    8   4   77.82(  60)    0   1  |    0   3  |   79.44   96 |   79.74   95 |   78.71  100 |   84.62   62  WCC
  97  Georgetown              =  79.21    8   9   73.92( 119)    0   0  |    0   3  |   79.40   97 |   78.96   97 |   78.86   97 |   72.56  158  BIG EAST
  98  Toledo                  =  78.66    7   4   73.97( 117)    0   2  |    0   2  |   78.75   98 |   78.67  100 |   78.23  102 |   77.37  110  MAC
  99  Northwestern            =  78.60   10   6   75.58(  88)    0   1  |    1   2  |   78.62   99 |   78.41  102 |   78.87   95 |   80.03   92  BIG TEN
 100  Stanford                =  78.47    7   8   82.65(  16)    0   2  |    0   5  |   78.26  103 |   78.76   99 |   78.84   98 |   83.20   74  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 101  Xavier                  =  78.43    8   5   76.38(  74)    0   0  |    0   1  |   78.51  101 |   78.77   98 |   77.44  110 |   77.34  111  BIG EAST
 102  Tulane                  =  78.34   11   2   61.08( 356)    0   0  |    0   1  |   78.58  100 |   78.65  101 |   76.77  116 |   78.37   99  AMERICAN
 103  Colorado State          =  78.22    9   5   66.75( 305)    0   0  |    0   2  |   78.10  107 |   78.14  104 |   78.86   96 |   76.08  124  PAC-12
 104  Wake Forest             =  78.15    9   6   67.80( 274)    0   0  |    0   3  |   78.14  105 |   77.97  107 |   78.53  101 |   75.03  134  ACC
 105  Army                    =  78.12    8   3   73.36( 129)    0   0  |    0   1  |   78.29  102 |   78.28  103 |   77.08  115 |   78.98   97  PATRIOT
 106  Fresno State            =  78.04   12   2   67.02( 297)    0   0  |    0   0  |   78.21  104 |   77.99  105 |   77.43  111 |   80.32   90  PAC-12
 107  Southern Indiana        =  77.96    4   7   81.97(  21)    0   2  |    0   3  |   78.10  106 |   77.62  110 |   77.97  103 |   74.58  135  OVC
 108  Northern Colorado       =  77.78    6   5   78.74(  49)    0   2  |    0   3  |   77.81  108 |   77.99  106 |   77.25  114 |   78.04  103  BIG SKY
 109  Middle Tennessee        =  77.75    9   5   77.91(  57)    0   1  |    1   1  |   77.74  109 |   77.75  109 |   77.81  106 |   81.22   85  CUSA
 110  Marquette               =  77.60    7   8   76.80(  70)    0   2  |    0   5  |   77.60  110 |   77.78  108 |   77.29  113 |   75.98  126  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 111  San Diego State         =  77.36    8   6   71.34( 181)    0   0  |    0   1  |   77.23  112 |   77.33  111 |   77.96  104 |   76.84  117  PAC-12
 112  San Francisco           =  77.19    9   3   72.49( 149)    0   0  |    0   1  |   77.45  111 |   76.89  116 |   76.62  118 |   79.68   95  WCC
 113  Belmont                 =  77.17    5   9   83.18(  13)    0   3  |    0   5  |   77.09  113 |   77.27  112 |   77.35  112 |   76.91  116  MVC
 114  Dayton                  =  77.14    9   4   72.25( 158)    0   0  |    0   1  |   77.05  114 |   77.05  114 |   77.66  107 |   77.95  105  A10
 115  Purdue                  =  77.08    9   5   68.55( 255)    0   1  |    0   1  |   76.96  118 |   76.91  115 |   77.94  105 |   77.85  106  BIG TEN
 116  UTSA                    =  77.00    6   6   77.86(  59)    0   2  |    0   2  |   76.94  119 |   76.89  117 |   77.45  109 |   77.16  114  AMERICAN
 117  Marshall                =  76.99   10   4   70.55( 203)    0   2  |    0   2  |   77.03  115 |   77.09  113 |   76.65  117 |   81.09   86  SUN BELT
 118  Massachusetts           =  76.92    7   6   73.18( 133)    0   2  |    0   2  |   77.02  116 |   76.86  118 |   76.56  119 |   76.38  121  MAC
 119  Texas State             =  76.75   15   0   61.30( 352)    0   0  |    0   0  |   77.01  117 |   76.63  119 |   75.84  123 |   80.90   87  PAC-12
 120  Ball State              =  76.53    5   8   79.85(  42)    0   3  |    0   3  |   76.40  123 |   76.29  123 |   77.53  108 |   76.39  120  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 121  George Washington       =  76.40    8   6   71.27( 184)    0   0  |    0   1  |   76.41  122 |   76.32  122 |   76.49  120 |   73.98  142  A10
 122  UIC                     =  76.29   12   3   66.85( 303)    0   1  |    0   2  |   76.37  124 |   76.45  120 |   75.68  124 |   78.14  101  MVC
 123  Loyola Marymount        =  76.22    9   4   70.26( 217)    0   0  |    0   1  |   76.43  121 |   76.35  121 |   75.09  129 |   77.33  112  WCC
 124  Liberty                 =  76.08    4   7   79.61(  44)    0   0  |    0   1  |   76.46  120 |   75.57  129 |   75.39  127 |   72.98  153  CUSA
 125  Grand Canyon            =  76.01    9   4   70.32( 213)    0   0  |    1   0  |   76.22  125 |   75.84  127 |   75.47  126 |   78.05  102  MOUNTAIN WEST
 126  Lehigh                  =  75.91    6   6   76.12(  77)    0   2  |    0   3  |   76.06  128 |   75.88  126 |   75.33  128 |   73.52  146  PATRIOT
 127  DePaul                  =  75.85   10   6   70.83( 197)    0   2  |    0   3  |   76.06  129 |   76.05  125 |   74.57  133 |   75.78  128  BIG EAST
 128  UC Santa Barbara        =  75.68    6   4   68.47( 260)    0   0  |    0   1  |   76.14  126 |   75.18  133 |   74.68  130 |   72.88  156  BIG WEST
 129  California Baptist      =  75.68    8   4   71.89( 169)    0   0  |    0   1  |   75.76  130 |   76.12  124 |   74.50  134 |   77.50  109  BIG WEST
 130  Monmouth                =  75.66    8   3   67.67( 282)    0   1  |    0   1  |   76.13  127 |   75.69  128 |   73.57  146 |   75.17  131  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 131  UC Irvine               =  75.60    6   5   68.09( 268)    0   1  |    0   1  |   75.74  131 |   75.09  135 |   75.95  121 |   72.98  154  BIG WEST
 132  Pepperdine              =  75.37    7   5   71.26( 186)    0   0  |    0   0  |   75.50  133 |   74.92  138 |   75.66  125 |   74.50  136  WCC
 133  Washington State        =  75.33    5  10   80.21(  37)    0   1  |    0   4  |   75.69  132 |   75.14  134 |   74.14  139 |   71.46  170  PAC-12
 134  Eastern Washington      =  75.28    7   4   70.84( 196)    0   0  |    0   1  |   75.42  134 |   75.30  132 |   74.63  131 |   73.55  145  BIG SKY
 135  Memphis                 =  75.13    8   3   74.96( 100)    0   1  |    1   2  |   75.33  135 |   75.46  130 |   73.67  144 |   80.19   91  AMERICAN
 136  UC San Diego            =  75.06    6   4   70.45( 205)    0   1  |    0   1  |   75.05  138 |   75.42  131 |   74.48  135 |   75.05  132  BIG WEST
 137  Texas A&M               =  75.04   10   4   63.90( 335)    0   1  |    0   2  |   74.88  140 |   74.95  137 |   75.88  122 |   78.22  100  SEC
 138  Stony Brook             =  74.90    7   3   72.61( 146)    0   0  |    0   2  |   75.07  137 |   75.04  136 |   73.93  141 |   75.37  130  CAA
 139  Southern Miss           =  74.86    8   5   68.82( 249)    0   0  |    0   1  |   74.92  139 |   74.85  139 |   74.58  132 |   73.43  149  SUN BELT
 140  Florida Gulf Coast      =  74.84    6   7   77.08(  67)    0   2  |    0   3  |   75.26  136 |   74.54  141 |   73.66  145 |   73.48  147  ATLANTIC SUN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 141  SMU                     =  74.63   10   6   69.11( 244)    0   0  |    1   1  |   74.79  141 |   74.75  140 |   73.76  143 |   74.20  140  ACC
 142  Jacksonville            =  74.36    2   5   82.32(  17)    0   0  |    0   3  |   74.43  142 |   74.38  142 |   74.04  140 |   71.89  162  ATLANTIC SUN
 143  UCF                     =  74.29   11   5   67.05( 295)    0   0  |    0   1  |   74.27  144 |   74.26  143 |   74.41  137 |   76.59  119  BIG 12
 144  Boston College          =  74.00    8   6   72.15( 161)    0   0  |    1   3  |   74.29  143 |   73.11  150 |   74.38  138 |   74.02  141  ACC
 145  North Texas             =  73.76    6   5   72.30( 156)    0   2  |    0   2  |   73.69  146 |   73.92  144 |   73.80  142 |   75.96  127  AMERICAN
 146  Youngstown State        =  73.59    4   6   74.33( 112)    0   1  |    0   2  |   73.68  147 |   73.76  145 |   72.90  152 |   70.91  175  HORIZON
 147  New Mexico State        =  73.54    9   4   67.78( 276)    0   0  |    0   0  |   73.69  145 |   73.56  146 |   72.88  154 |   71.15  173  CUSA
 148  Elon                    =  73.36    6   5   69.89( 228)    0   0  |    0   2  |   73.63  148 |   73.17  147 |   72.57  157 |   70.75  177  CAA
 149  Chattanooga             =  73.18   10   3   66.08( 318)    0   0  |    1   0  |   73.30  149 |   72.71  153 |   73.54  147 |   75.04  133  SOCON
 150  Ohio                    =  73.10    5   4   74.56( 106)    0   0  |    0   1  |   73.05  150 |   73.15  148 |   73.20  148 |   74.34  137  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 151  Drexel                  =  72.91    7   5   69.73( 231)    0   0  |    0   1  |   72.76  154 |   73.12  149 |   73.16  149 |   73.11  150  CAA
 152  Binghamton              =  72.89    7   6   75.99(  80)    0   0  |    0   1  |   72.90  152 |   72.94  152 |   72.74  156 |   75.71  129  AM. EAST
 153  Towson                  =  72.78    7   4   70.20( 219)    0   2  |    0   2  |   72.93  151 |   72.96  151 |   71.81  163 |   72.85  157  CAA
 154  Vermont                 =  72.67    8   4   67.77( 277)    0   0  |    0   2  |   72.50  159 |   72.08  158 |   74.45  136 |   76.35  123  AM. EAST
 155  Sacramento State        =  72.55    6   4   67.21( 289)    0   0  |    0   0  |   72.89  153 |   72.07  159 |   71.98  160 |   70.60  179  BIG WEST
 156  Coastal Carolina        =  72.48    6   6   72.00( 165)    0   0  |    0   3  |   72.57  157 |   72.57  154 |   71.92  161 |   71.73  164  SUN BELT
 157  Duquesne                =  72.44   11   3   68.39( 261)    0   1  |    0   1  |   72.59  156 |   72.03  160 |   72.56  158 |   77.81  107  A10
 158  UMBC                    =  72.33    6   6   67.66( 283)    0   1  |    0   1  |   72.48  160 |   72.33  155 |   71.67  164 |   68.50  199  AM. EAST
 159  VCU                     =  72.32    8   5   66.55( 311)    0   1  |    0   2  |   72.55  158 |   72.24  157 |   71.50  166 |   71.40  171  A10
 160  Central Arkansas        =  72.20    4   6   72.52( 148)    0   1  |    0   1  |   71.99  163 |   72.28  156 |   72.98  151 |   69.20  192  UAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 161  High Point              =  72.20    6   8   67.71( 281)    0   0  |    0   0  |   72.67  155 |   71.79  163 |   70.95  172 |   67.96  209  BIG SOUTH
 162  Sam Houston             =  72.11    5   3   74.58( 103)    0   0  |    0   1  |   72.01  162 |   71.90  161 |   72.90  153 |   76.35  122  CUSA
 163  Northern Iowa           =  71.99    3   9   81.11(  29)    0   2  |    0   4  |   71.91  164 |   71.75  164 |   72.80  155 |   70.18  182  MVC
 164  St. Thomas              =  71.76    5   6   74.56( 107)    0   1  |    0   2  |   72.15  161 |   71.53  166 |   70.52  176 |   71.67  167  SUMMIT
 165  South Dakota            =  71.68    5   6   67.76( 279)    0   0  |    0   0  |   71.67  166 |   71.83  162 |   71.45  167 |   68.87  196  SUMMIT
 166  Austin Peay             =  71.63    5   6   69.39( 236)    0   0  |    0   0  |   71.69  165 |   71.63  165 |   71.37  170 |   68.46  201  UAC
 167  Furman                  =  71.39    7   6   66.05( 319)    0   0  |    0   0  |   71.58  167 |   70.98  171 |   71.38  169 |   67.15  222  SOCON
 168  New Mexico              =  71.35    4   7   74.57( 105)    0   0  |    0   1  |   71.34  169 |   71.27  168 |   71.54  165 |   71.28  172  MOUNTAIN WEST
 169  UC Davis                =  71.30    4   9   75.13(  93)    0   0  |    0   0  |   71.52  168 |   71.21  169 |   70.50  177 |   69.32  191  MOUNTAIN WEST
 170  East Tennessee State    =  71.25   10   4   64.20( 334)    0   1  |    0   2  |   71.28  170 |   71.32  167 |   70.97  171 |   73.03  151  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 171  Boise State             =  71.14    6   7   66.86( 300)    0   0  |    0   1  |   71.09  171 |   70.91  174 |   71.83  162 |   68.34  205  PAC-12
 172  Arkansas State          =  71.06    4  10   72.46( 151)    0   1  |    0   1  |   70.79  177 |   70.65  178 |   72.99  150 |   67.60  213  SUN BELT
 173  Charlotte               =  71.04    5   7   73.06( 138)    0   0  |    0   0  |   70.85  176 |   70.89  175 |   72.10  159 |   71.76  163  AMERICAN
 174  Idaho State             =  70.97    6   6   70.83( 198)    0   0  |    0   1  |   71.04  172 |   70.97  172 |   70.70  175 |   71.06  174  BIG SKY
 175  Howard                  =  70.91    5  11   74.58( 104)    0   0  |    0   2  |   70.97  173 |   71.04  170 |   70.41  180 |   67.39  218  MEAC
 176  La Salle                =  70.84    5   7   75.51(  89)    0   0  |    0   1  |   70.88  175 |   70.80  176 |   70.75  174 |   72.99  152  A10
 177  Southern Utah           =  70.78    4   7   73.77( 123)    0   0  |    0   2  |   70.91  174 |   70.96  173 |   69.89  184 |   68.40  202  BIG SKY
 178  William & Mary          =  70.74    6   3   68.14( 266)    0   0  |    0   1  |   70.77  178 |   70.61  179 |   70.86  173 |   73.65  144  CAA
 179  Radford                 =  70.70    6   6   76.17(  76)    0   1  |    0   3  |   70.77  179 |   70.71  177 |   70.41  179 |   73.66  143  BIG SOUTH
 180  Hawai'i                 =  70.68    2  10   78.41(  51)    0   0  |    0   3  |   70.58  180 |   70.52  180 |   71.39  168 |   68.07  207  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 181  App State               =  70.25    5   7   75.59(  86)    0   0  |    0   1  |   70.44  181 |   70.35  181 |   69.23  189 |   71.68  166  SUN BELT
 182  Holy Cross              =  70.21    5   8   75.39(  90)    0   0  |    0   0  |   70.27  182 |   70.17  182 |   70.06  183 |   70.27  181  PATRIOT
 183  Southern Illinois       =  69.86    9   5   67.03( 296)    0   0  |    0   1  |   69.88  183 |   69.96  184 |   69.56  187 |   70.66  178  MVC
 184  Providence              =  69.74    4  11   75.02(  98)    0   1  |    0   2  |   69.72  184 |   69.69  185 |   69.87  185 |   65.75  229  BIG EAST
 185  Eastern Kentucky        =  69.68    8   3   62.64( 342)    0   1  |    0   1  |   69.53  186 |   69.65  187 |   70.34  182 |   74.28  139  UAC
 186  Saint Louis             =  69.67    7   9   71.13( 189)    0   0  |    0   0  |   69.66  185 |   69.98  183 |   69.14  192 |   68.37  203  A10
 187  Charleston              =  69.31    4   6   75.05(  96)    0   1  |    0   3  |   69.17  191 |   69.08  191 |   70.35  181 |   72.91  155  CAA
 188  Utah Valley             =  69.31    5   5   72.43( 153)    0   0  |    0   2  |   69.24  188 |   69.67  186 |   68.94  195 |   70.86  176  BIG WEST
 189  Bradley                 =  69.21    7   8   72.06( 163)    0   0  |    0   2  |   69.21  190 |   69.35  188 |   68.96  194 |   71.55  169  MVC
 190  Penn State              =  69.20    2  12   82.10(  20)    0   3  |    0   4  |   69.00  193 |   68.97  192 |   70.46  178 |   68.36  204  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 191  Florida Atlantic        =  69.17    6   8   70.54( 204)    0   1  |    0   2  |   69.29  187 |   69.09  190 |   68.79  198 |   67.16  221  AMERICAN
 192  Navy                    =  69.16    6   7   75.37(  91)    0   1  |    0   3  |   69.15  192 |   69.09  189 |   69.35  188 |   73.45  148  PATRIOT
 193  Fairleigh Dickinson     =  69.00    6   7   69.57( 234)    0   4  |    0   4  |   69.22  189 |   68.48  200 |   69.07  193 |   69.97  185  NEC
 194  Iona                    =  68.89    9   5   65.29( 324)    0   1  |    0   1  |   68.88  194 |   68.97  193 |   68.78  199 |   68.88  195  METRO
 195  Robert Morris           =  68.73    6   6   71.34( 180)    0   0  |    0   3  |   68.76  196 |   68.76  194 |   68.53  202 |   70.18  183  HORIZON
 196  Maine                   =  68.71    5   8   78.08(  53)    0   2  |    0   4  |   68.71  197 |   68.74  195 |   68.61  201 |   71.61  168  AM. EAST
 197  Bowling Green           =  68.65    5   7   70.19( 220)    0   1  |    0   1  |   68.61  200 |   68.59  197 |   68.92  196 |   67.67  212  MAC
 198  Western Michigan        =  68.58    5   5   70.94( 195)    0   0  |    0   1  |   68.70  198 |   67.98  205 |   69.20  191 |   68.82  197  MAC
 199  San Diego               =  68.56    9   5   67.06( 293)    0   0  |    0   1  |   68.81  195 |   68.74  196 |   67.17  215 |   70.42  180  WCC
 200  Montana                 =  68.50    4   5   79.12(  46)    0   0  |    0   2  |   68.65  199 |   68.58  198 |   67.70  209 |   70.04  184  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 201  Air Force               =  68.46    5   8   68.69( 253)    0   0  |    0   0  |   68.51  201 |   68.56  199 |   68.08  206 |   66.86  224  MOUNTAIN WEST
 202  Pacific                 =  68.44    5   7   71.96( 167)    0   1  |    0   1  |   68.47  202 |   68.41  202 |   68.36  203 |   69.36  190  WCC
 203  East Texas A&M          =  68.34    4   7   72.57( 147)    0   1  |    0   1  |   68.46  203 |   68.48  201 |   67.60  210 |   64.30  252  SOUTHLAND
 204  Troy                    =  68.18    6   7   70.43( 206)    0   1  |    0   2  |   67.88  204 |   68.11  203 |   69.58  186 |   72.18  160  SUN BELT
 205  Drake                   =  67.72    7   8   69.28( 238)    0   1  |    0   2  |   67.48  205 |   68.03  204 |   68.18  205 |   68.29  206  MVC
 206  Georgia Southern        =  67.44    3  10   68.34( 263)    0   0  |    0   1  |   67.26  206 |   66.89  212 |   69.23  190 |   64.26  253  SUN BELT
 207  Florida International   =  67.34    5   5   62.09( 344)    0   0  |    0   1  |   67.12  208 |   67.11  207 |   68.69  200 |   65.12  238  CUSA
 208  Brown                   =  67.29    6   8   68.12( 267)    0   0  |    0   1  |   67.01  209 |   67.09  209 |   68.85  197 |   67.39  217  IVY
 209  Stephen F. Austin       =  66.97    4   5   71.80( 170)    0   0  |    0   0  |   66.84  213 |   66.59  218 |   68.21  204 |   69.59  188  SOUTHLAND
 210  Western Kentucky        =  66.97    4   6   69.25( 240)    0   1  |    0   1  |   67.15  207 |   67.09  208 |   65.97  229 |   64.54  247  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 211  Delaware                =  66.96    4   7   72.72( 142)    0   0  |    0   3  |   66.93  210 |   67.08  210 |   66.91  219 |   63.66  261  CUSA
 212  Eastern Michigan        =  66.91    2   9   75.04(  97)    0   2  |    0   3  |   66.87  211 |   66.81  216 |   67.28  213 |   63.39  263  MAC
 213  Tarleton State          =  66.81    5   4   69.95( 227)    0   2  |    0   2  |   66.68  215 |   66.83  215 |   67.31  212 |   69.83  187  UAC
 214  Old Dominion            =  66.80    5   7   72.48( 150)    0   1  |    0   3  |   66.62  216 |   67.11  206 |   67.00  218 |   71.73  165  SUN BELT
 215  Samford                 =  66.67    4   8   76.02(  79)    0   0  |    0   3  |   66.85  212 |   65.49  231 |   68.08  207 |   65.68  231  SOCON
 216  UNC Wilmington          =  66.66    6   3   62.31( 343)    0   0  |    0   1  |   66.84  214 |   67.03  211 |   65.20  240 |   65.17  235  CAA
 217  Bryant                  =  66.56    8   3   60.09( 360)    0   0  |    0   0  |   66.41  218 |   66.84  213 |   66.70  221 |   68.91  194  AM. EAST
 218  Akron                   =  66.41    5   7   75.13(  94)    0   2  |    0   3  |   66.50  217 |   66.51  219 |   65.84  232 |   68.04  208  MAC
 219  Purdue Fort Wayne       =  66.32    5   7   66.63( 306)    0   0  |    0   0  |   66.17  221 |   66.20  224 |   67.24  214 |   65.91  228  HORIZON
 220  Detroit Mercy           =  66.30    6   7   67.86( 272)    0   3  |    0   3  |   66.41  219 |   66.46  221 |   65.54  234 |   63.97  258  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 221  Longwood                =  66.22    5   6   70.75( 200)    0   0  |    0   0  |   66.27  220 |   66.27  223 |   65.92  230 |   68.79  198  BIG SOUTH
 222  UAB                     =  66.15    5   6   65.15( 325)    0   0  |    0   1  |   65.94  223 |   66.46  220 |   66.47  224 |   66.09  225  AMERICAN
 223  Kansas City             =  66.06    4   9   74.81( 101)    0   2  |    0   2  |   66.12  222 |   65.91  226 |   66.08  226 |   64.38  250  SUMMIT
 224  Loyola Chicago          =  66.00    5  10   75.11(  95)    0   0  |    0   2  |   65.85  224 |   65.86  227 |   66.90  220 |   67.85  211  A10
 225  Lamar                   =  65.94    4   7   69.26( 239)    0   0  |    0   0  |   65.76  226 |   65.73  228 |   67.10  216 |   65.07  239  SOUTHLAND
 226  McNeese                 =  65.92    4   8   70.31( 214)    0   1  |    0   1  |   65.59  229 |   65.55  230 |   68.06  208 |   67.54  214  SOUTHLAND
 227  Western Illinois        =  65.92    5   5   68.53( 258)    0   2  |    0   2  |   65.26  232 |   66.83  214 |   67.05  217 |   71.96  161  OVC
 228  Seattle U               =  65.89    5   6   66.75( 304)    0   1  |    0   1  |   65.83  225 |   66.69  217 |   64.67  244 |   61.55  281  WCC
 229  St. Bonaventure         =  65.76    8   5   64.86( 328)    0   0  |    0   0  |   65.74  227 |   65.72  229 |   65.91  231 |   69.08  193  A10
 230  Southern                =  65.66    0  12   98.65(   2)    0   7  |    0   8  |   65.27  231 |   66.34  222 |   66.07  227 |   64.85  244  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 231  North Florida           =  65.54    5   8   70.97( 193)    0   0  |    0   0  |   65.68  228 |   66.01  225 |   64.04  250 |   65.00  241  ATLANTIC SUN
 232  Nevada                  =  65.33    4  10   71.60( 173)    0   0  |    0   0  |   65.16  233 |   65.06  234 |   66.59  223 |   65.41  233  MOUNTAIN WEST
 233  Lindenwood              =  65.29    3  11   70.80( 199)    0   1  |    0   1  |   64.85  236 |   65.18  232 |   67.41  211 |   63.79  260  OVC
 234  Yale                    =  65.20    8   4   61.23( 353)    0   0  |    0   0  |   65.27  230 |   64.97  235 |   65.29  237 |   65.98  226  IVY
 235  Hofstra                 =  65.11    5   4   66.31( 315)    0   0  |    0   0  |   65.06  234 |   65.14  233 |   65.27  238 |   67.89  210  CAA
 236  West Georgia            =  64.93    7   4   60.90( 357)    0   0  |    0   2  |   64.73  238 |   64.47  240 |   66.67  222 |   67.41  216  UAC
 237  Weber State             =  64.93    4   5   66.25( 317)    0   0  |    0   1  |   64.84  237 |   64.90  236 |   65.35  236 |   64.13  255  BIG SKY
 238  Oral Roberts            =  64.82    2  10   80.07(  39)    0   3  |    0   4  |   64.50  242 |   64.88  237 |   66.05  228 |   62.20  273  SUMMIT
 239  Wichita State           =  64.80    5   8   70.09( 223)    0   1  |    0   1  |   65.04  235 |   64.03  246 |   65.23  239 |   64.88  243  AMERICAN
 240  UTEP                    =  64.53    7   6   67.79( 275)    0   0  |    0   0  |   64.59  241 |   64.44  241 |   64.48  245 |   67.32  219  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 241  Milwaukee               =  64.53    3  10   74.17( 115)    0   1  |    0   2  |   64.72  239 |   64.70  238 |   63.38  259 |   62.45  272  HORIZON
 242  Bucknell                =  64.50    4   9   66.92( 299)    0   0  |    0   0  |   64.44  243 |   64.48  239 |   64.77  242 |   59.35  297  PATRIOT
 243  Fordham                 =  64.48    6   7   61.51( 350)    0   1  |    0   1  |   64.23  244 |   64.13  244 |   66.19  225 |   62.13  275  A10
 244  UAlbany                 =  64.41    9   5   64.46( 331)    0   1  |    0   2  |   64.18  245 |   64.33  242 |   65.56  233 |   72.42  159  AM. EAST
 245  UT Arlington            =  64.12    4   7   66.59( 307)    0   1  |    0   1  |   64.61  240 |   63.37  258 |   63.39  258 |   62.90  269  UAC
 246  Cal State Fullerton     =  64.11    5   5   67.05( 294)    0   0  |    0   0  |   63.83  250 |   64.01  247 |   65.48  235 |   67.18  220  BIG WEST
 247  Western Carolina        =  64.08    9   3   58.01( 363)    0   0  |    0   1  |   64.12  246 |   64.23  243 |   63.58  254 |   65.57  232  SOCON
 248  Incarnate Word          =  64.07    5   6   71.04( 190)    0   0  |    0   0  |   64.12  247 |   63.82  249 |   64.34  247 |   67.43  215  SOUTHLAND
 249  Oakland                 =  63.99    4   7   77.42(  62)    0   1  |    0   2  |   64.10  248 |   63.98  248 |   63.57  255 |   67.00  223  HORIZON
 250  North Alabama           =  63.99    5   5   63.54( 337)    0   1  |    0   3  |   63.94  249 |   64.09  245 |   64.02  251 |   65.73  230  UAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 251  NJIT                    =  63.70    9   4   61.79( 348)    0   0  |    0   0  |   63.60  252 |   63.61  254 |   64.28  248 |   69.59  189  AM. EAST
 252  North Carolina A&T      =  63.62    3   6   71.45( 179)    0   1  |    0   1  |   63.62  251 |   63.65  251 |   63.57  256 |   64.40  249  CAA
 253  Nicholls                =  63.55    3   7   65.77( 320)    0   0  |    0   2  |   63.57  253 |   63.63  253 |   63.29  260 |   59.77  294  SOUTHLAND
 254  UL Monroe               =  63.55    2  11   76.38(  73)    0   1  |    0   3  |   63.22  256 |   63.49  256 |   65.03  241 |   63.34  265  SUN BELT
 255  Cleveland State         =  63.39    6   7   64.75( 330)    0   0  |    0   0  |   63.20  257 |   63.54  255 |   63.91  252 |   65.12  237  HORIZON
 256  New Hampshire           =  63.37    8   5   60.38( 359)    0   0  |    0   0  |   63.39  254 |   63.41  257 |   63.21  261 |   64.17  254  AM. EAST
 257  Louisiana               =  63.34    5   8   68.53( 257)    0   0  |    0   0  |   63.38  255 |   63.65  252 |   62.55  265 |   62.03  276  SUN BELT
 258  UT Rio Grande Valley    =  63.28    2  11   77.07(  68)    0   1  |    0   2  |   63.16  258 |   63.17  259 |   64.05  249 |   61.35  284  SOUTHLAND
 259  Denver                  =  63.06    4   8   72.34( 154)    0   1  |    0   2  |   62.89  260 |   62.72  263 |   64.42  246 |   64.59  246  WCC
 260  IU Indianapolis         =  63.03    3   9   71.32( 183)    0   0  |    0   0  |   62.91  259 |   62.94  260 |   63.73  253 |   61.43  282  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 261  East Carolina           =  62.96    5   8   65.10( 326)    0   0  |    0   1  |   62.59  263 |   62.83  261 |   64.76  243 |   64.32  251  AMERICAN
 262  Siena                   =  62.95    8   7   63.49( 338)    0   0  |    0   1  |   62.86  261 |   63.79  250 |   61.83  273 |   65.04  240  METRO
 263  San José State          =  62.70    6   7   70.35( 211)    0   2  |    0   3  |   62.82  262 |   62.80  262 |   62.01  270 |   65.18  234  MOUNTAIN WEST
 264  Sacred Heart            =  62.48    3   9   67.08( 292)    0   1  |    0   1  |   62.58  264 |   62.56  264 |   61.93  271 |   55.79  326  METRO
 265  Tennessee Tech          =  62.15    5   7   65.32( 323)    0   0  |    0   1  |   62.07  265 |   62.06  265 |   62.67  264 |   64.11  256  SOCON
 266  UNC Greensboro          =  62.10    5   5   66.86( 302)    0   0  |    0   2  |   61.93  268 |   61.93  268 |   63.14  262 |   64.90  242  SOCON
 267  Cal State Northridge    =  61.97    3   5   70.12( 221)    0   0  |    0   0  |   61.97  266 |   61.85  269 |   62.18  268 |   64.06  257  BIG WEST
 268  SIU Edwardsville        =  61.96    5   7   67.73( 280)    0   1  |    0   1  |   61.90  269 |   61.83  270 |   62.47  266 |   63.79  259  OVC
 269  Mercyhurst              =  61.94    3  10   68.70( 252)    0   2  |    0   2  |   61.94  267 |   61.95  267 |   61.88  272 |   56.05  321  NEC
 270  Alabama A&M             =  61.89    2   7   83.42(  12)    0   2  |    0   4  |   61.58  271 |   61.74  271 |   63.50  257 |   64.42  248  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 271  Indiana State           =  61.59    6   9   68.03( 271)    0   0  |    0   1  |   61.71  270 |   61.96  266 |   60.36  287 |   60.79  288  MVC
 272  Norfolk State           =  61.45    4   9   81.38(  26)    0   1  |    0   5  |   61.31  272 |   61.46  272 |   62.03  269 |   69.87  186  MEAC
 273  Northern Arizona        =  61.18    2   8   80.38(  36)    0   1  |    0   3  |   61.27  273 |   61.16  274 |   60.88  280 |   65.17  236  BIG SKY
 274  Wofford                 =  61.13    5   6   69.16( 243)    0   1  |    0   2  |   60.85  277 |   61.18  273 |   62.20  267 |   65.92  227  SOCON
 275  Utah State              =  60.98    2  12   75.02(  99)    0   2  |    0   4  |   60.96  275 |   61.10  276 |   60.84  281 |   58.78  303  PAC-12
 276  Canisius                =  60.91    6   8   67.17( 290)    0   1  |    0   1  |   61.07  274 |   60.95  280 |   60.14  288 |   61.64  279  METRO
 277  Bethune-Cookman         =  60.83    5   7   68.04( 270)    0   0  |    0   3  |   60.92  276 |   61.02  279 |   60.07  290 |   59.19  298  SWAC
 278  Kent State              =  60.82    1  11   73.45( 127)    0   2  |    0   3  |   60.53  282 |   61.13  275 |   61.47  277 |   61.86  277  MAC
 279  Little Rock             =  60.77    2  10   77.94(  56)    0   3  |    0   3  |   60.55  281 |   61.06  278 |   61.17  278 |   63.07  266  UAC
 280  Winthrop                =  60.73    4   9   69.38( 237)    0   0  |    0   2  |   60.58  280 |   60.86  281 |   61.15  279 |   60.01  291  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 281  Valparaiso              =  60.63    2  12   72.13( 162)    0   1  |    0   2  |   60.63  278 |   60.70  283 |   60.50  284 |   53.75  335  MVC
 282  Rider                   =  60.53    6   6   61.10( 355)    0   0  |    0   0  |   60.52  283 |   59.94  287 |   61.69  274 |   60.03  290  METRO
 283  South Carolina Upstate  =  60.50    7   5   60.70( 358)    0   0  |    0   1  |   60.61  279 |   60.56  285 |   59.93  291 |   62.75  270  BIG SOUTH
 284  Central Michigan        =  60.48    2   9   80.78(  32)    0   3  |    0   4  |   60.24  285 |   59.73  291 |   62.91  263 |   68.48  200  MAC
 285  Jacksonville State      =  60.44    2   7   65.62( 321)    0   0  |    0   0  |   60.07  288 |   60.73  282 |   61.52  276 |   59.92  292  CUSA
 286  Wyoming                 =  60.44    3  10   75.87(  82)    0   0  |    0   0  |   60.35  284 |   60.47  286 |   60.79  282 |   64.77  245  MOUNTAIN WEST
 287  Dartmouth               =  60.17    5   7   64.45( 332)    0   0  |    0   1  |   60.23  286 |   60.68  284 |   58.94  301 |   60.96  286  IVY
 288  Quinnipiac              =  60.15    3  10   66.57( 308)    0   0  |    0   1  |   60.11  287 |   59.45  293 |   61.65  275 |   61.65  278  METRO
 289  Stetson                 =  59.99    2  12   73.06( 139)    0   1  |    0   3  |   59.96  290 |   59.82  289 |   60.40  286 |   58.87  302  ATLANTIC SUN
 290  Marist                  =  59.91    4  10   65.54( 322)    0   0  |    0   0  |   59.99  289 |   59.91  288 |   59.58  296 |   58.68  304  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 291  Eastern Illinois        =  59.81    2  13   78.39(  52)    0   1  |    0   3  |   59.94  291 |   59.72  292 |   59.44  298 |   57.37  314  OVC
 292  Hampton                 =  59.64    2   7   67.48( 284)    0   0  |    0   0  |   59.19  295 |   61.06  277 |   58.90  302 |   56.47  319  CAA
 293  Wright State            =  59.62    1  10   71.77( 171)    0   2  |    0   3  |   59.71  292 |   59.28  297 |   59.87  292 |   55.84  324  HORIZON
 294  Loyola Maryland         =  59.54    3   8   67.35( 286)    0   0  |    0   0  |   59.59  293 |   59.78  290 |   58.87  303 |   59.51  295  PATRIOT
 295  Southeast Missouri Stat =  59.26    3  11   76.26(  75)    0   2  |    0   2  |   59.25  294 |   58.65  301 |   60.41  285 |   63.03  267  OVC
 296  Arkansas-Pine Bluff     =  59.10    2  10   75.92(  81)    0   0  |    0   1  |   59.08  296 |   59.15  298 |   59.09  299 |   57.45  312  SWAC
 297  South Alabama           =  59.08    3  11   73.15( 135)    0   1  |    0   1  |   58.73  299 |   59.34  295 |   60.09  289 |   63.61  262  SUN BELT
 298  Georgia State           =  58.98    1  11   71.55( 174)    0   2  |    0   2  |   58.72  300 |   58.67  300 |   60.69  283 |   59.00  300  SUN BELT
 299  Northeastern            =  58.97    4   6   61.90( 346)    0   0  |    0   0  |   58.97  297 |   59.28  296 |   58.38  307 |   58.66  305  CAA
 300  Buffalo                 =  58.92    5   8   67.81( 273)    0   0  |    0   1  |   58.84  298 |   59.39  294 |   58.41  306 |   62.18  274  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 301  Lipscomb                =  58.79    1  10   73.75( 124)    0   1  |    0   2  |   58.63  301 |   58.65  302 |   59.71  293 |   55.88  323  ATLANTIC SUN
 302  Northwestern State      =  58.74    3   9   73.11( 137)    0   3  |    0   3  |   58.53  302 |   58.79  299 |   59.49  297 |   61.64  280  SOUTHLAND
 303  Northern Kentucky       =  58.41    2  11   77.54(  61)    0   3  |    0   4  |   58.07  306 |   58.51  304 |   59.68  294 |   62.57  271  HORIZON
 304  Northern Illinois       =  58.35    3  10   66.56( 310)    0   1  |    0   1  |   58.32  303 |   58.57  303 |   58.08  310 |   57.97  308  HORIZON
 305  Cornell                 =  58.14    5   8   62.96( 341)    0   1  |    0   1  |   58.09  305 |   58.24  306 |   58.22  309 |   59.88  293  IVY
 306  Saint Mary's            =  58.12    1  11   72.27( 157)    0   0  |    0   0  |   57.87  307 |   57.91  308 |   59.59  295 |   60.84  287  WCC
 307  Cal State Bakersfield   =  58.06    1  10   70.99( 191)    0   2  |    0   3  |   58.14  304 |   58.01  307 |   57.84  311 |   54.41  331  BIG WEST
 308  Campbell                =  57.97    2  12   70.43( 207)    0   0  |    0   2  |   57.83  308 |   57.79  309 |   58.94  300 |   58.97  301  CAA
 309  UC Riverside            =  57.58    0   9   73.65( 126)    0   0  |    0   0  |   57.46  310 |   57.28  312 |   58.61  305 |   57.47  311  BIG WEST
 310  Jackson State           =  57.47    1   9   76.93(  69)    0   0  |    0   2  |   57.63  309 |   57.44  311 |   56.79  315 |   57.10  316  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 311  Maryland Eastern Shore  =  57.31    1  12   81.86(  23)    0   0  |    0   3  |   57.01  312 |   57.44  310 |   58.37  308 |   61.12  285  MEAC
 312  American University     =  57.15    1  10   71.50( 177)    0   0  |    0   1  |   57.15  311 |   57.20  313 |   57.03  314 |   53.28  337  PATRIOT
 313  Kennesaw State          =  57.10    2   9   69.68( 232)    0   0  |    0   2  |   56.72  316 |   57.13  314 |   58.68  304 |   59.37  296  CUSA
 314  Morehead State          =  56.91    0  13   70.36( 209)    0   3  |    0   3  |   56.95  313 |   57.08  315 |   56.45  316 |   53.27  338  OVC
 315  Omaha                   =  56.89    5   9   71.51( 176)    0   1  |    0   2  |   56.78  314 |   58.48  305 |   54.37  331 |   61.40  283  SUMMIT
 316  Portland State          =  56.55    0  12   75.59(  87)    0   1  |    0   1  |   56.75  315 |   56.69  316 |   55.48  323 |   52.79  341  BIG SKY
 317  Alabama State           =  56.14    1   8   71.46( 178)    0   0  |    0   2  |   55.97  320 |   55.98  320 |   57.21  312 |   55.76  327  SWAC
 318  Coppin State            =  56.12    2  13   77.27(  64)    0   2  |    0   3  |   56.22  317 |   56.09  319 |   55.75  320 |   59.13  299  MEAC
 319  Boston University       =  56.04    3  10   61.65( 349)    0   0  |    0   0  |   55.85  321 |   55.89  321 |   57.10  313 |   54.47  330  PATRIOT
 320  Long Island University  =  56.01    2   9   69.96( 226)    0   0  |    0   0  |   56.08  318 |   55.87  322 |   55.95  318 |   55.99  322  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 321  Mercer                  =  56.01    7   5   59.67( 361)    0   0  |    0   1  |   55.99  319 |   56.18  317 |   55.73  321 |   63.01  268  SOCON
 322  UMass Lowell            =  55.75    6   7   59.13( 362)    0   0  |    0   0  |   55.51  323 |   56.18  318 |   55.99  317 |   56.23  320  AM. EAST
 323  Tennessee State         =  55.74    4   9   73.00( 141)    0   3  |    0   4  |   55.78  322 |   55.62  324 |   55.77  319 |   60.72  289  OVC
 324  Cal Poly                =  55.49    2   7   73.87( 120)    0   2  |    0   2  |   55.45  324 |   55.45  325 |   55.71  322 |   57.81  309  BIG WEST
 325  New Haven               =  55.08    2  10   66.44( 314)    0   1  |    0   2  |   55.14  325 |   55.26  327 |   54.50  329 |   51.32  348  NEC
 326  Manhattan               =  55.07    4   8   61.91( 345)    0   0  |    0   1  |   54.89  327 |   55.32  326 |   55.38  324 |   57.44  313  METRO
 327  Grambling               =  54.89    1  11   81.21(  28)    0   2  |    0   4  |   55.09  326 |   54.78  329 |   54.27  332 |   57.65  310  SWAC
 328  Queens University       =  54.89    4   7   63.11( 340)    0   1  |    0   2  |   54.72  328 |   55.16  328 |   55.12  327 |   58.26  307  ATLANTIC SUN
 329  UT Martin               =  54.83    4  10   73.29( 130)    0   0  |    0   3  |   54.40  330 |   55.71  323 |   55.05  328 |   63.37  264  OVC
 330  Utah Tech               =  54.66    2   8   68.91( 246)    0   0  |    0   0  |   54.56  329 |   54.49  330 |   55.36  326 |   58.43  306  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 331  Houston Christian       =  54.50    2  10   72.44( 152)    0   0  |    0   1  |   54.34  331 |   54.39  331 |   55.38  325 |   55.16  328  SOUTHLAND
 332  North Dakota            =  53.91    2   6   68.38( 262)    0   1  |    0   1  |   53.80  333 |   53.89  333 |   54.42  330 |   56.94  317  SUMMIT
 333  SE Louisiana            =  53.87    3   9   70.99( 192)    0   3  |    0   3  |   53.82  332 |   53.98  332 |   53.94  334 |   55.82  325  SOUTHLAND
 334  Lafayette               =  53.51    1  10   64.95( 327)    0   0  |    0   2  |   53.74  334 |   52.73  335 |   53.98  333 |   51.51  346  PATRIOT
 335  Stonehill               =  52.99    1  12   71.26( 185)    0   2  |    0   2  |   52.96  335 |   52.63  336 |   53.78  335 |   51.72  345  NEC
 336  Le Moyne                =  52.55    3  10   70.22( 218)    0   2  |    0   3  |   52.56  336 |   52.01  338 |   53.49  336 |   52.67  342  NEC
 337  Texas A&M-Corpus Christ =  52.51    2   8   70.36( 210)    0   1  |    0   1  |   52.43  337 |   52.90  334 |   52.14  339 |   53.82  334  SOUTHLAND
 338  Long Beach State        =  51.79    0  10   74.40( 111)    0   0  |    0   1  |   51.74  338 |   51.78  340 |   52.01  340 |   52.29  343  BIG WEST
 339  Evansville              =  51.71    1  14   69.96( 225)    0   2  |    0   2  |   51.48  340 |   51.86  339 |   52.39  337 |   53.87  333  MVC
 340  Saint Peter's           =  51.69    1  10   70.56( 202)    0   0  |    0   1  |   51.65  339 |   52.01  337 |   51.24  343 |   49.51  352  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 341  West Florida            =  51.40    3   9   63.24( 339)    0   0  |    0   0  |   51.29  341 |   51.19  341 |   52.22  338 |   53.49  336  ATLANTIC SUN
 342  UNC Asheville           =  50.99    3   9   66.51( 312)    0   0  |    0   1  |   50.71  342 |   51.16  342 |   51.85  341 |   57.28  315  BIG SOUTH
 343  Merrimack               =  50.83    0  13   70.33( 212)    0   0  |    0   1  |   50.63  343 |   50.73  343 |   51.83  342 |   52.86  340  METRO
 344  Florida A&M             =  49.86    0   9   71.95( 168)    0   0  |    0   1  |   49.69  345 |   50.08  344 |   50.18  347 |   47.32  355  SWAC
 345  Morgan State            =  49.72    0  15   80.82(  31)    0   3  |    0   4  |   49.79  344 |   49.29  345 |   50.22  346 |   46.86  357  MEAC
 346  Mount St. Mary's        =  49.21    3  11   69.23( 241)    0   2  |    0   3  |   48.94  348 |   48.96  346 |   50.87  344 |   56.59  318  METRO
 347  South Carolina State    =  49.19    6   9   61.15( 354)    0   0  |    0   2  |   49.18  346 |   48.75  348 |   50.02  348 |   54.30  332  MEAC
 348  Colgate                 =  49.14    2   8   61.49( 351)    0   0  |    0   0  |   49.00  347 |   48.82  347 |   50.35  345 |   52.89  339  PATRIOT
 349  Gardner-Webb            =  48.19    0  14   68.05( 269)    0   1  |    0   3  |   48.05  349 |   48.46  349 |   48.31  350 |   47.31  356  BIG SOUTH
 350  North Carolina Central  =  47.97    1  14   71.33( 182)    0   1  |    0   3  |   47.57  351 |   48.39  350 |   48.88  349 |   51.41  347  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 351  Presbyterian            =  47.58    0  11   68.91( 247)    0   0  |    0   0  |   47.67  350 |   47.69  351 |   46.97  352 |   40.79  362  BIG SOUTH
 352  Central Connecticut     =  47.17    3  11   66.46( 313)    0   0  |    0   0  |   47.51  352 |   46.66  352 |   46.63  355 |   51.23  349  NEC
 353  Alcorn State            =  45.88    0   8   87.48(   6)    0   2  |    0   4  |   45.67  354 |   45.85  355 |   46.81  354 |   54.85  329  SWAC
 354  Texas Southern          =  45.76    0  13   82.24(  18)    0   3  |    0   3  |   45.41  355 |   46.01  354 |   46.83  353 |   49.63  351  SWAC
 355  Delaware State          =  45.75    1  11   73.85( 122)    0   0  |    0   1  |   45.38  356 |   46.43  353 |   46.08  356 |   52.02  344  MEAC
 356  Bellarmine              =  45.72    0  11   75.83(  83)    0   2  |    0   2  |   45.71  353 |   45.67  356 |   45.85  357 |   39.38  363  ATLANTIC SUN
 357  Chicago State           =  45.45    1  13   71.15( 188)    0   1  |    0   2  |   45.05  357 |   45.52  357 |   47.05  351 |   48.24  354  NEC
 358  Charleston Southern     =  44.25    1  13   69.59( 233)    0   0  |    0   0  |   43.97  358 |   44.38  358 |   45.25  358 |   51.15  350  BIG SOUTH
 359  Prairie View A&M        =  42.89    0   7   79.96(  40)    0   1  |    0   1  |   42.77  359 |   42.68  359 |   43.76  360 |   43.41  359  SWAC
 360  LSU New Orleans         =  42.10    0  13   68.60( 254)    0   0  |    0   1  |   41.43  360 |   42.68  360 |   43.90  359 |   43.37  360  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.31]                                               [  3.30]       [  3.29]       [  3.39]       [  2.92]
 361  Niagara                 =  41.63    1  11   64.37( 333)    0   1  |    0   1  |   41.36  361 |   41.87  361 |   42.33  361 |   44.31  358  METRO
 362  Mississippi Valley Stat =  39.21    0  14   68.55( 256)    0   0  |    0   1  |   38.39  362 |   40.35  362 |   40.64  362 |   41.74  361  SWAC
 363  Wagner                  =  38.07    0  10   73.95( 118)    0   0  |    0   2  |   37.31  363 |   38.67  363 |   40.19  363 |   48.47  353  NEC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.55     16   LSU
   2  BIG TEN                     96.95     18   Michigan
   3  ACC                         90.05     18   Duke
   4  BIG 12                      89.08     16   TCU
   5  BIG EAST                    84.63     11   UConn
   6  PAC-12                      75.87      9   Oregon State
   7  A10                         75.11     14   Rhode Island
   8  IVY                         74.84      8   Columbia
   9  AMERICAN                    74.48     13   South Florida
  10  WCC                         71.43     10   Portland
  11  SUN BELT                    70.28     14   Louisiana Tech
  12  BIG SKY                     70.28     11   Montana State
  13  MVC                         70.12     11   Murray State
  14  MAC                         70.00     12   Miami (OH)
  15  CUSA                        69.85     10   Missouri State
  16  MOUNTAIN WEST               69.50     10   UNLV
  17  SUMMIT                      69.04      8   South Dakota State
  18  UAC                         68.50      9   Abilene Christian
  19  CAA                         67.82     13   Monmouth
  20  AM. EAST                    66.71      9   Binghamton
  21  HORIZON                     66.30     12   Green Bay
  22  BIG WEST                    66.07     12   UC Santa Barbara
  23  SOCON                       65.33      9   Chattanooga
  24  PATRIOT                     63.33     10   Army
  25  OVC                         61.97      9   Southern Indiana
  26  ATLANTIC SUN                60.69      8   Florida Gulf Coast
  27  SOUTHLAND                   59.98     12   East Texas A&M
  28  METRO                       59.56     13   Fairfield
  29  BIG SOUTH                   57.93      9   High Point
  30  MEAC                        54.80      8   Howard
  31  SWAC                        53.30     12   Southern
  32  NEC                         53.14      9   Fairleigh Dickinson
```
