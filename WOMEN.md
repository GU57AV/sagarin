# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-29. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 29 Tuesday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.42 = 8.4 points. The chance of winning is about
NORMDIST(margin / 11.8): favoured by 8.4, the home team wins 76% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
   1  LSU                     = 122.14   15   0   67.05( 295)    1   0  |    3   0  |  122.44    1 |  121.97    1 |  121.19    2 |  117.89    3  SEC
   2  South Carolina          = 121.78   16   0   89.22(   4)    7   0  |    9   0  |  121.89    2 |  121.74    2 |  121.39    1 |  121.84    1  SEC
   3  Michigan                = 119.58   13   0   80.95(  31)    4   0  |    6   0  |  120.06    3 |  119.31    3 |  118.04    3 |  113.22    4  BIG TEN
   4  Texas                   = 115.01   16   0   78.99(  51)    5   0  |    6   0  |  114.97    4 |  115.36    4 |  114.49    4 |  119.37    2  SEC
   5  UConn                   = 114.37   10   5  101.89(   1)    5   5  |    5   5  |  114.54    5 |  114.40    5 |  113.64    5 |  110.21    5  BIG EAST
   6  USC                     = 112.74   14   1   87.39(   6)    4   1  |    6   1  |  113.16    6 |  112.79    6 |  110.87    6 |  107.25    7  BIG TEN
   7  Duke                    = 107.11    8   5   92.71(   3)    1   4  |    3   5  |  107.25    7 |  107.22    7 |  106.29    8 |  102.43   13  ACC
   8  UCLA                    = 106.61   10   3   86.75(   7)    1   3  |    4   3  |  106.59    9 |  106.49    8 |  106.94    7 |  109.46    6  BIG TEN
   9  Notre Dame              = 106.32   12   2   85.49(   9)    2   2  |    3   2  |  106.77    8 |  106.33    9 |  104.35   13 |  105.27    9  ACC
  10  Louisville              = 105.78   14   2   71.91( 165)    1   2  |    3   2  |  105.87   11 |  105.72   10 |  105.50   10 |  104.16   11  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
  11  Tennessee               = 105.66   13   3   71.63( 171)    1   2  |    1   3  |  105.88   10 |  105.21   13 |  105.55    9 |   96.93   24  SEC
  12  Iowa                    = 105.24   13   1   79.52(  47)    3   1  |    5   1  |  105.36   12 |  105.05   14 |  105.08   11 |  104.85   10  BIG TEN
  13  Kentucky                = 104.96   14   0   68.34( 262)    1   0  |    4   0  |  105.06   13 |  105.23   12 |  104.02   15 |  105.86    8  SEC
  14  Oklahoma                = 104.94   12   2   70.35( 206)    1   1  |    4   1  |  104.93   14 |  105.31   11 |  104.27   14 |  101.57   16  SEC
  15  Vanderbilt              = 104.51   13   2   66.24( 313)    0   2  |    0   2  |  104.46   15 |  104.54   15 |  104.65   12 |   98.86   22  SEC
  16  Maryland                = 103.69   10   3   75.30(  88)    0   3  |    1   3  |  103.74   16 |  104.25   16 |  102.43   16 |   99.61   21  BIG TEN
  17  Illinois                = 102.94   13   1   68.01( 270)    0   1  |    1   1  |  103.32   17 |  102.95   17 |  101.29   19 |   95.65   26  BIG TEN
  18  Ohio State              = 102.82   12   2   76.43(  73)    0   2  |    2   2  |  102.90   18 |  102.83   18 |  102.40   17 |  101.12   17  BIG TEN
  19  Nebraska                = 102.10   11   2   69.46( 235)    0   2  |    1   2  |  102.32   19 |  102.22   19 |  100.99   20 |   95.97   25  BIG TEN
  20  TCU                     = 101.67   14   1   69.87( 226)    0   1  |    1   1  |  101.93   20 |  101.88   20 |  100.15   21 |  102.46   12  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
  21  Washington              = 101.59   13   1   73.22( 132)    2   1  |    2   1  |  101.80   21 |  101.05   21 |  101.64   18 |   99.85   19  BIG TEN
  22  Oklahoma State          =  99.87   11   4   76.90(  69)    0   3  |    1   3  |   99.86   22 |   99.90   22 |   99.85   23 |   91.99   35  BIG 12
  23  Minnesota               =  99.72   14   0   72.10( 156)    0   0  |    0   0  |   99.67   23 |   99.62   24 |  100.13   22 |  102.19   14  BIG TEN
  24  Michigan State          =  99.56   12   2   69.93( 224)    0   1  |    0   2  |   99.59   24 |   99.52   25 |   99.53   25 |   98.37   23  BIG TEN
  25  Baylor                  =  99.37   12   2   69.52( 233)    0   2  |    0   2  |   99.56   25 |   99.41   26 |   98.45   27 |   93.06   32  BIG 12
  26  North Carolina          =  99.37   13   3   77.01(  67)    0   3  |    2   3  |   99.14   26 |   99.78   23 |   99.57   24 |   99.80   20  ACC
  27  Virginia Tech           =  98.69   15   0   69.78( 230)    3   0  |    3   0  |   98.71   27 |   98.70   27 |   98.59   26 |  101.67   15  ACC
  28  West Virginia           =  97.32   12   1   77.58(  62)    0   1  |    0   1  |   97.26   28 |   97.22   28 |   97.76   28 |  101.07   18  BIG 12
  29  Mississippi State       =  95.48   13   1   71.01( 189)    0   1  |    2   1  |   95.53   29 |   95.62   29 |   94.96   32 |   95.00   28  SEC
  30  NC State                =  95.29   10   5   81.14(  29)    0   2  |    0   4  |   95.34   31 |   95.21   31 |   95.21   30 |   91.64   36  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
  31  Miami                   =  95.27   13   3   68.72( 249)    0   3  |    1   3  |   95.53   30 |   94.64   32 |   95.34   29 |   91.32   37  ACC
  32  Alabama                 =  95.17   13   3   61.84( 349)    0   0  |    0   1  |   95.05   32 |   95.45   30 |   95.18   31 |   85.60   57  SEC
  33  Indiana                 =  93.93   13   2   73.19( 134)    0   0  |    0   1  |   94.07   33 |   94.08   33 |   93.02   34 |   88.78   43  BIG TEN
  34  Ole Miss                =  93.49   12   2   66.89( 300)    0   1  |    1   1  |   93.63   34 |   93.07   34 |   93.66   33 |   95.08   27  SEC
  35  Arizona State           =  91.85   15   0   70.35( 208)    0   0  |    1   0  |   91.92   35 |   91.88   35 |   91.48   35 |   94.79   29  BIG 12
  36  St. John's              =  91.07   12   3   73.08( 136)    0   2  |    0   2  |   91.29   37 |   91.30   37 |   89.74   43 |   85.91   54  BIG EAST
  37  Butler                  =  91.07   15   0   67.74( 276)    0   0  |    0   0  |   91.33   36 |   91.32   36 |   89.48   44 |   89.20   42  BIG EAST
  38  Oregon                  =  91.04   10   6   80.46(  37)    0   2  |    2   3  |   91.13   38 |   90.94   38 |   90.80   36 |   87.65   49  BIG TEN
  39  Wisconsin               =  90.96   10   5   68.49( 258)    0   2  |    0   3  |   91.13   39 |   90.89   39 |   90.34   39 |   80.45   89  BIG TEN
  40  BYU                     =  90.52   13   2   71.78( 166)    0   0  |    0   1  |   90.67   40 |   90.39   42 |   90.12   40 |   87.93   47  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
  41  Columbia                =  90.43   12   3   83.30(  13)    0   3  |    1   3  |   90.36   42 |   90.52   40 |   90.53   37 |   94.60   30  IVY
  42  Montana State           =  90.37    6   3   85.43(  10)    0   2  |    1   2  |   90.45   41 |   90.42   41 |   89.90   41 |   88.28   45  BIG SKY
  43  California              =  90.13   13   1   72.24( 153)    0   1  |    0   1  |   90.32   43 |   90.24   43 |   89.11   45 |   92.14   34  ACC
  44  Fairfield               =  90.10   11   4   76.44(  72)    0   0  |    1   2  |   90.03   44 |   90.08   45 |   90.43   38 |   85.88   55  METRO
  45  Clemson                 =  89.40   13   3   67.22( 287)    0   3  |    0   3  |   89.53   45 |   89.51   46 |   88.60   49 |   91.09   40  ACC
  46  Georgia                 =  89.35   12   3   67.69( 279)    0   0  |    0   1  |   89.28   47 |   89.26   47 |   89.86   42 |   87.21   51  SEC
  47  Green Bay               =  89.28    9   3   80.72(  33)    0   2  |    2   2  |   89.41   46 |   89.16   48 |   88.93   46 |   86.45   53  HORIZON
  48  Virginia                =  89.26   11   5   73.20( 133)    0   2  |    0   3  |   89.09   48 |   90.22   44 |   88.22   52 |   84.85   61  ACC
  49  Princeton               =  88.80   11   3   82.18(  20)    0   1  |    0   1  |   88.82   49 |   88.76   49 |   88.78   48 |   91.22   38  IVY
  50  Utah                    =  88.72    9   4   72.00( 162)    0   1  |    0   4  |   88.80   50 |   88.72   51 |   88.36   50 |   83.19   76  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
  51  Rhode Island            =  88.59    8   5   74.46( 104)    0   0  |    0   4  |   88.63   51 |   88.73   50 |   88.20   53 |   83.38   73  A10
  52  Iowa State              =  88.10   11   3   67.95( 271)    0   2  |    0   2  |   88.03   52 |   87.83   54 |   88.88   47 |   90.38   41  BIG 12
  53  Colorado                =  87.91   12   1   71.66( 170)    0   0  |    2   0  |   87.93   53 |   87.86   53 |   87.92   55 |   93.64   31  BIG 12
  54  Syracuse                =  87.73   11   2   70.52( 201)    1   1  |    2   1  |   87.74   54 |   87.69   55 |   87.76   56 |   92.56   33  ACC
  55  Florida                 =  87.67   10   4   70.24( 214)    0   0  |    0   2  |   87.43   58 |   88.24   52 |   87.63   57 |   84.71   62  SEC
  56  Texas Tech              =  87.65   10   3   73.99( 118)    0   0  |    0   2  |   87.64   55 |   87.52   56 |   87.94   54 |   91.13   39  BIG 12
  57  Kansas State            =  87.45   12   3   74.10( 113)    0   1  |    0   2  |   87.58   56 |   86.67   60 |   88.35   51 |   88.65   44  BIG 12
  58  Harvard                 =  87.23    9   6   81.95(  22)    0   3  |    0   4  |   87.47   57 |   86.94   59 |   86.76   59 |   85.66   56  IVY
  59  Villanova               =  87.23    8   7   85.15(  11)    0   3  |    1   5  |   87.27   59 |   87.21   57 |   87.06   58 |   87.52   50  BIG EAST
  60  Rutgers                 =  87.05   13   3   66.60( 308)    0   1  |    1   2  |   87.22   60 |   87.21   58 |   86.05   62 |   83.80   68  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
  61  South Dakota State      =  86.43    7   5   86.38(   8)    0   3  |    1   4  |   86.48   61 |   86.50   61 |   86.11   61 |   88.02   46  SUMMIT
  62  James Madison           =  85.69   10   5   72.07( 157)    0   0  |    0   2  |   85.77   63 |   84.96   66 |   86.72   60 |   82.68   79  SUN BELT
  63  Florida State           =  85.68   11   3   72.95( 138)    0   1  |    1   2  |   85.83   62 |   85.62   62 |   85.16   65 |   85.08   59  ACC
  64  Louisiana Tech          =  85.55   10   3   70.39( 204)    0   0  |    0   2  |   85.56   64 |   85.59   63 |   85.44   63 |   83.93   67  SUN BELT
  65  Kansas                  =  85.40    9   5   76.03(  82)    0   3  |    0   3  |   85.45   65 |   85.28   65 |   85.39   64 |   83.60   70  BIG 12
  66  South Florida           =  85.09   11   3   74.07( 114)    0   0  |    0   0  |   84.91   66 |   85.51   64 |   85.06   66 |   85.51   58  AMERICAN
  67  Miami (OH)              =  83.97    8   3   75.21(  90)    0   1  |    0   2  |   84.21   68 |   84.01   67 |   82.87   73 |   83.73   69  MAC
  68  Richmond                =  83.96   12   2   70.00( 221)    0   0  |    1   1  |   83.91   69 |   83.95   68 |   84.23   67 |   87.71   48  A10
  69  Seton Hall              =  83.84    7   9   82.87(  14)    0   2  |    1   6  |   83.82   70 |   83.89   69 |   83.85   68 |   79.51   96  BIG EAST
  70  Murray State            =  83.64   11   4   69.10( 242)    0   0  |    0   2  |   83.64   71 |   83.54   70 |   83.81   69 |   80.83   87  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
  71  Rice                    =  83.45   11   2   69.11( 241)    0   0  |    0   1  |   83.63   72 |   83.31   72 |   82.94   72 |   87.11   52  AMERICAN
  72  UNLV                    =  83.38    6   5   81.21(  28)    0   2  |    0   4  |   83.60   73 |   83.38   71 |   82.45   76 |   82.11   82  MOUNTAIN WEST
  73  Pittsburgh              =  83.37   10   3   63.29( 337)    0   1  |    0   1  |   84.21   67 |   82.83   77 |   80.78   89 |   74.03  141  ACC
  74  Davidson                =  83.08    6   9   80.14(  39)    0   2  |    0   6  |   83.03   75 |   83.13   73 |   83.15   70 |   75.48  127  A10
  75  Arizona                 =  83.00   10   3   74.02( 116)    0   2  |    0   3  |   83.06   74 |   82.97   75 |   82.82   75 |   84.44   65  BIG 12
  76  Auburn                  =  82.70   11   4   74.35( 108)    0   0  |    1   0  |   82.83   76 |   83.12   74 |   81.36   84 |   83.56   71  SEC
  77  Saint Joseph's          =  82.65    6   5   82.78(  15)    0   2  |    0   3  |   82.81   77 |   82.71   78 |   81.83   77 |   82.55   80  A10
  78  Oregon State            =  82.60    8   5   79.50(  48)    0   1  |    3   2  |   82.51   79 |   82.66   79 |   82.85   74 |   82.80   78  PAC-12
  79  Abilene Christian       =  82.45    8   1   68.87( 246)    0   1  |    0   1  |   82.69   78 |   82.50   81 |   81.31   85 |   82.05   83  UAC
  80  Creighton               =  82.34    7   6   81.46(  25)    0   2  |    0   3  |   82.23   82 |   82.89   76 |   81.74   78 |   81.16   85  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
  81  Gonzaga                 =  82.31    7   6   77.33(  63)    0   1  |    0   3  |   82.14   83 |   82.26   83 |   83.10   71 |   80.89   86  PAC-12
  82  Pennsylvania            =  82.24    9   3   73.60( 124)    0   1  |    0   2  |   82.35   80 |   82.45   82 |   81.42   83 |   84.38   66  IVY
  83  Portland                =  82.14    7   5   74.63(  99)    0   0  |    0   4  |   82.34   81 |   82.20   84 |   81.17   87 |   77.35  108  WCC
  84  Idaho                   =  82.04   10   1   66.93( 298)    0   0  |    0   0  |   82.03   85 |   82.61   80 |   81.00   88 |   83.27   75  BIG SKY
  85  Missouri                =  81.97   11   4   67.34( 284)    0   1  |    0   1  |   82.06   84 |   81.91   85 |   81.68   80 |   79.81   94  SEC
  86  Georgia Tech            =  81.78    7   7   79.62(  46)    0   1  |    1   6  |   81.84   86 |   81.74   87 |   81.57   81 |   79.33   97  ACC
  87  Illinois State          =  81.52    9   4   73.51( 126)    0   0  |    1   1  |   81.83   87 |   81.81   86 |   79.66   93 |   79.97   92  MVC
  88  George Mason            =  81.52   11   4   74.88(  96)    0   1  |    0   2  |   81.50   88 |   81.44   88 |   81.72   79 |   84.57   64  A10
  89  Temple                  =  81.00    9   3   79.68(  45)    0   0  |    0   2  |   81.17   89 |   81.09   89 |   80.12   92 |   85.03   60  AMERICAN
  90  North Dakota State      =  80.79    4   7   80.71(  34)    0   0  |    0   2  |   80.71   90 |   80.75   90 |   81.22   86 |   77.46  106  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
  91  Cincinnati              =  80.45    9   5   74.33( 109)    0   2  |    0   2  |   80.38   92 |   80.09   92 |   81.44   82 |   80.44   90  BIG 12
  92  Arkansas                =  80.33   12   1   67.08( 294)    0   0  |    0   0  |   80.68   91 |   79.50   96 |   80.41   91 |   83.31   74  SEC
  93  Missouri State          =  80.08    9   5   72.25( 152)    0   1  |    0   1  |   80.24   93 |   79.98   93 |   79.59   94 |   76.87  116  CUSA
  94  Tulsa                   =  79.98    9   3   64.63( 327)    1   0  |    1   0  |   79.71   95 |   80.35   91 |   80.48   90 |   76.88  114  AMERICAN
  95  Houston                 =  79.57    9   5   71.25( 182)    0   3  |    0   4  |   79.84   94 |   79.54   95 |   78.44   98 |   78.44   99  BIG 12
  96  Santa Clara             =  79.34    8   4   77.72(  60)    0   1  |    0   3  |   79.37   96 |   79.65   94 |   78.63   97 |   84.63   63  WCC
  97  Georgetown              =  78.88    8   8   72.36( 150)    0   0  |    0   3  |   79.11   97 |   78.64  101 |   78.33   99 |   72.86  157  BIG EAST
  98  Fresno State            =  78.68   12   1   66.10( 315)    0   0  |    0   0  |   78.82   98 |   78.67   98 |   78.10  104 |   82.17   81  PAC-12
  99  Toledo                  =  78.56    7   4   73.83( 121)    0   2  |    0   2  |   78.65   99 |   78.57  102 |   78.14  103 |   77.26  110  MAC
 100  Stanford                =  78.51    7   8   82.68(  17)    0   2  |    0   5  |   78.30  102 |   78.81   97 |   78.82   95 |   83.16   77  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 101  Tulane                  =  78.27   10   2   60.99( 355)    0   0  |    0   1  |   78.52  100 |   78.66   99 |   76.50  118 |   77.96  102  AMERICAN
 102  Xavier                  =  78.27    8   5   76.11(  79)    0   0  |    0   1  |   78.33  101 |   78.65  100 |   77.26  110 |   77.28  109  BIG EAST
 103  Northwestern            =  78.11   10   5   73.94( 119)    0   0  |    1   1  |   78.17  103 |   77.94  107 |   78.20  101 |   79.95   93  BIG TEN
 104  Colorado State          =  78.11    9   5   66.66( 305)    0   0  |    0   2  |   78.01  107 |   78.01  105 |   78.74   96 |   75.95  123  PAC-12
 105  Northern Colorado       =  78.05    6   5   79.13(  50)    0   2  |    0   3  |   78.06  105 |   78.26  103 |   77.64  107 |   78.15  100  BIG SKY
 106  Wake Forest             =  77.98    9   6   67.75( 275)    0   0  |    0   3  |   77.99  108 |   77.79  108 |   78.29  100 |   75.00  134  ACC
 107  Army                    =  77.95    7   3   74.37( 106)    0   0  |    0   1  |   78.15  104 |   78.16  104 |   76.71  116 |   78.75   98  PATRIOT
 108  Marshall                =  77.92   10   3   70.51( 202)    0   2  |    0   2  |   77.93  109 |   77.98  106 |   77.78  106 |   83.51   72  SUN BELT
 109  Southern Indiana        =  77.89    4   7   81.83(  23)    0   2  |    0   3  |   78.04  106 |   77.52  111 |   77.97  105 |   74.60  136  OVC
 110  Middle Tennessee        =  77.64    9   5   77.76(  59)    0   1  |    1   1  |   77.63  110 |   77.63  110 |   77.64  108 |   81.23   84  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 111  San Diego State         =  77.54    8   6   71.63( 172)    0   0  |    0   1  |   77.41  113 |   77.51  112 |   78.15  102 |   77.11  111  PAC-12
 112  Marquette               =  77.48    7   8   76.74(  71)    0   2  |    0   5  |   77.48  112 |   77.66  109 |   77.16  111 |   76.02  122  BIG EAST
 113  San Francisco           =  77.28    9   3   72.57( 143)    0   0  |    0   1  |   77.55  111 |   76.98  114 |   76.73  115 |   79.63   95  WCC
 114  Massachusetts           =  77.03    7   6   73.38( 130)    0   2  |    0   2  |   77.14  114 |   76.98  115 |   76.68  117 |   76.63  118  MAC
 115  Belmont                 =  76.91    5   9   82.70(  16)    0   3  |    0   5  |   76.81  116 |   77.04  113 |   77.09  112 |   76.63  117  MVC
 116  Purdue                  =  76.81    9   5   68.24( 265)    0   1  |    0   1  |   76.70  117 |   76.65  116 |   77.56  109 |   77.64  104  BIG TEN
 117  Texas State             =  76.61   14   0   60.91( 357)    0   0  |    0   0  |   76.92  115 |   76.50  117 |   75.46  128 |   80.40   91  PAC-12
 118  UTSA                    =  76.50    5   6   78.51(  52)    0   2  |    0   2  |   76.46  119 |   76.42  118 |   76.83  114 |   76.40  120  AMERICAN
 119  Liberty                 =  76.27    4   7   79.85(  44)    0   0  |    0   1  |   76.63  118 |   75.77  124 |   75.64  123 |   73.15  152  CUSA
 120  Loyola Marymount        =  76.20    9   4   70.28( 212)    0   0  |    0   1  |   76.41  120 |   76.34  119 |   75.02  129 |   77.08  112  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 121  UIC                     =  76.13   12   3   66.73( 304)    0   1  |    0   1  |   76.21  121 |   76.27  120 |   75.56  126 |   77.94  103  MVC
 122  Ball State              =  76.07    4   8   80.60(  36)    0   3  |    0   3  |   75.95  125 |   75.84  123 |   76.99  113 |   75.30  128  MAC
 123  California Baptist      =  75.83    8   4   72.05( 158)    0   0  |    0   1  |   75.92  126 |   76.24  121 |   74.69  131 |   77.59  105  BIG WEST
 124  George Washington       =  75.78    7   6   70.80( 194)    0   0  |    0   1  |   75.84  127 |   75.74  125 |   75.61  124 |   72.61  159  A10
 125  DePaul                  =  75.76   10   6   70.74( 195)    0   2  |    0   3  |   75.98  124 |   75.96  122 |   74.45  137 |   75.78  126  BIG EAST
 126  UC Irvine               =  75.68    6   5   68.15( 267)    0   1  |    0   1  |   75.82  128 |   75.19  133 |   76.01  120 |   73.01  154  BIG WEST
 127  UC Santa Barbara        =  75.66    6   4   68.47( 260)    0   0  |    0   1  |   76.12  122 |   75.16  134 |   74.62  133 |   72.95  156  BIG WEST
 128  Monmouth                =  75.64    8   3   67.57( 281)    0   1  |    0   1  |   76.11  123 |   75.66  126 |   73.58  145 |   75.21  131  CAA
 129  North Texas             =  75.59    6   4   70.53( 199)    0   2  |    0   2  |   75.46  135 |   75.55  128 |   76.25  119 |   76.88  115  AMERICAN
 130  Dayton                  =  75.54    8   4   70.68( 196)    0   0  |    0   1  |   75.53  131 |   75.54  129 |   75.57  125 |   75.92  124  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 131  Pepperdine              =  75.51    7   5   71.41( 175)    0   0  |    0   1  |   75.63  129 |   75.07  135 |   75.85  121 |   74.54  137  WCC
 132  Eastern Washington      =  75.36    7   4   70.97( 190)    0   0  |    0   1  |   75.49  133 |   75.38  131 |   74.72  130 |   73.38  150  BIG SKY
 133  Lehigh                  =  75.31    5   6   78.25(  54)    0   2  |    0   3  |   75.53  132 |   75.29  132 |   74.43  138 |   73.46  147  PATRIOT
 134  Memphis                 =  75.25    8   3   75.10(  93)    0   1  |    1   2  |   75.44  136 |   75.59  127 |   73.84  144 |   80.45   88  AMERICAN
 135  Grand Canyon            =  75.21    8   4   70.82( 192)    0   0  |    1   0  |   75.48  134 |   75.05  137 |   74.37  139 |   77.45  107  MOUNTAIN WEST
 136  Washington State        =  75.20    5  10   80.05(  40)    0   1  |    0   4  |   75.56  130 |   75.02  138 |   74.00  141 |   71.30  168  PAC-12
 137  UC San Diego            =  75.16    6   4   70.58( 198)    0   1  |    0   1  |   75.14  138 |   75.53  130 |   74.58  134 |   75.23  130  BIG WEST
 138  UCF                     =  75.11   11   4   65.57( 322)    0   0  |    0   1  |   75.03  139 |   75.05  136 |   75.54  127 |   76.99  113  BIG 12
 139  Florida Gulf Coast      =  74.98    6   7   77.28(  65)    0   2  |    0   3  |   75.38  137 |   74.67  142 |   73.86  143 |   73.78  144  ATLANTIC SUN
 140  Texas A&M               =  74.92   10   4   63.72( 334)    0   1  |    0   2  |   74.77  142 |   74.84  141 |   75.70  122 |   77.97  101  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 141  Southern Miss           =  74.90    8   5   68.90( 244)    0   0  |    0   1  |   74.96  141 |   74.89  140 |   74.64  132 |   73.46  148  SUN BELT
 142  Stony Brook             =  74.85    7   3   72.47( 148)    0   0  |    0   2  |   75.01  140 |   74.98  139 |   73.94  142 |   75.26  129  CAA
 143  Jacksonville            =  74.50    2   5   82.60(  18)    0   0  |    0   3  |   74.57  144 |   74.52  144 |   74.21  140 |   71.98  162  ATLANTIC SUN
 144  SMU                     =  74.47   10   6   68.90( 245)    0   0  |    1   1  |   74.63  143 |   74.58  143 |   73.57  146 |   74.02  142  ACC
 145  Boston College          =  74.10    8   6   72.27( 151)    0   0  |    1   3  |   74.38  145 |   73.21  148 |   74.52  135 |   74.16  140  ACC
 146  Youngstown State        =  73.66    4   6   74.42( 105)    0   1  |    0   2  |   73.75  146 |   73.82  145 |   73.00  150 |   70.93  171  HORIZON
 147  New Mexico State        =  73.54    9   4   67.77( 274)    0   0  |    0   0  |   73.68  147 |   73.57  146 |   72.91  152 |   71.13  169  CUSA
 148  Elon                    =  73.33    6   5   69.84( 227)    0   0  |    0   2  |   73.59  148 |   73.14  149 |   72.55  157 |   70.77  173  CAA
 149  Chattanooga             =  73.14   10   3   66.02( 316)    0   0  |    1   0  |   73.27  150 |   72.67  153 |   73.51  147 |   75.12  133  SOCON
 150  Drexel                  =  73.07    7   5   69.98( 222)    0   0  |    0   1  |   72.91  154 |   73.29  147 |   73.32  148 |   73.39  149  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 151  Ohio                    =  73.05    5   4   74.51( 101)    0   0  |    0   1  |   73.01  152 |   73.10  150 |   73.13  149 |   74.42  138  MAC
 152  Binghamton              =  72.94    7   6   76.04(  81)    0   0  |    0   1  |   72.94  153 |   73.00  152 |   72.82  156 |   75.90  125  AM. EAST
 153  High Point              =  72.91    6   7   68.05( 269)    0   0  |    0   0  |   73.35  149 |   72.51  155 |   71.79  166 |   69.45  192  BIG SOUTH
 154  Towson                  =  72.90    7   4   70.35( 207)    0   2  |    0   2  |   73.04  151 |   73.08  151 |   71.94  161 |   72.98  155  CAA
 155  Vermont                 =  72.73    8   4   67.84( 273)    0   0  |    0   2  |   72.57  157 |   72.14  158 |   74.51  136 |   76.56  119  AM. EAST
 156  Sacramento State        =  72.49    6   4   67.13( 290)    0   0  |    0   0  |   72.83  155 |   72.02  160 |   71.93  163 |   70.48  178  BIG WEST
 157  Coastal Carolina        =  72.48    6   6   72.02( 161)    0   0  |    0   3  |   72.57  158 |   72.58  154 |   71.94  162 |   71.67  165  SUN BELT
 158  UMBC                    =  72.47    6   6   67.86( 272)    0   1  |    0   1  |   72.60  156 |   72.49  156 |   71.86  164 |   68.54  201  AM. EAST
 159  Central Arkansas        =  72.13    4   6   72.54( 144)    0   1  |    0   1  |   71.91  164 |   72.20  157 |   72.90  154 |   69.25  194  UAC
 160  VCU                     =  72.13    7   5   66.79( 303)    0   1  |    0   2  |   72.38  159 |   72.05  159 |   71.19  172 |   69.88  185  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 161  Sam Houston             =  72.09    5   3   74.58( 100)    0   0  |    0   1  |   71.99  161 |   71.88  162 |   72.91  153 |   76.40  121  CUSA
 162  New Mexico              =  72.03    3   7   76.07(  80)    0   0  |    0   1  |   71.98  163 |   71.94  161 |   72.40  159 |   70.75  175  MOUNTAIN WEST
 163  UC Davis                =  71.87    4   8   74.14( 112)    0   0  |    0   0  |   72.02  160 |   71.85  163 |   71.24  171 |   69.37  193  MOUNTAIN WEST
 164  La Salle                =  71.81    5   6   76.33(  76)    0   0  |    0   1  |   71.80  165 |   71.76  165 |   71.96  160 |   74.83  135  A10
 165  Hawai'i                 =  71.78    2   9   79.96(  41)    0   0  |    0   3  |   71.62  167 |   71.57  167 |   72.87  155 |   70.28  180  MOUNTAIN WEST
 166  Northern Iowa           =  71.69    3   9   80.62(  35)    0   2  |    0   3  |   71.61  168 |   71.43  169 |   72.47  158 |   69.96  184  MVC
 167  Austin Peay             =  71.66    5   6   69.44( 236)    0   0  |    0   0  |   71.73  166 |   71.65  166 |   71.42  167 |   68.48  202  UAC
 168  St. Thomas              =  71.62    5   6   74.35( 107)    0   1  |    0   2  |   71.99  162 |   71.45  168 |   70.38  179 |   71.47  166  SUMMIT
 169  South Dakota            =  71.61    5   6   67.70( 278)    0   0  |    0   0  |   71.60  169 |   71.77  164 |   71.37  168 |   68.63  199  SUMMIT
 170  Furman                  =  71.26    7   6   65.99( 318)    0   0  |    0   0  |   71.42  170 |   70.89  176 |   71.26  170 |   67.14  220  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 171  Boise State             =  71.18    6   7   66.91( 299)    0   0  |    0   1  |   71.12  174 |   70.96  173 |   71.83  165 |   68.25  207  PAC-12
 172  East Tennessee State    =  71.16   10   4   64.02( 332)    0   1  |    0   2  |   71.20  172 |   71.22  170 |   70.88  173 |   72.70  158  SOCON
 173  William & Mary          =  71.10    6   3   68.63( 255)    0   0  |    0   1  |   71.12  175 |   70.95  174 |   71.28  169 |   73.95  143  CAA
 174  Idaho State             =  71.09    6   6   70.94( 191)    0   0  |    0   1  |   71.16  173 |   71.10  172 |   70.79  175 |   71.07  170  BIG SKY
 175  Arkansas State          =  71.02    4   9   71.71( 168)    0   1  |    0   1  |   70.74  178 |   70.62  178 |   72.97  151 |   68.15  208  SUN BELT
 176  Southern Utah           =  71.00    4   7   74.00( 117)    0   0  |    0   2  |   71.10  176 |   71.19  171 |   70.16  182 |   68.39  203  BIG SKY
 177  Duquesne                =  70.97   10   3   66.81( 301)    0   1  |    0   1  |   71.26  171 |   70.46  179 |   70.64  177 |   75.14  132  A10
 178  Howard                  =  70.82    5  11   74.49( 103)    0   0  |    0   1  |   70.88  177 |   70.95  175 |   70.33  180 |   67.34  219  MEAC
 179  Holy Cross              =  70.70    5   7   74.97(  94)    0   0  |    0   0  |   70.71  179 |   70.63  177 |   70.77  176 |   70.76  174  PATRIOT
 180  App State               =  70.15    5   7   75.59(  86)    0   0  |    0   1  |   70.34  180 |   70.26  180 |   69.15  192 |   71.71  164  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 181  Charlotte               =  70.05    4   7   72.05( 159)    0   0  |    0   0  |   69.90  183 |   69.96  184 |   70.82  174 |   68.77  197  AMERICAN
 182  Radford                 =  70.02    5   6   78.36(  53)    0   1  |    0   3  |   70.14  181 |   70.04  183 |   69.46  189 |   73.57  145  BIG SOUTH
 183  Bradley                 =  69.97    7   7   72.84( 139)    0   0  |    0   2  |   69.93  182 |   70.05  182 |   69.98  184 |   73.24  151  MVC
 184  Providence              =  69.91    4  11   75.30(  89)    0   1  |    0   2  |   69.90  184 |   69.85  186 |   70.10  183 |   65.89  226  BIG EAST
 185  Saint Louis             =  69.85    7   8   70.24( 213)    0   0  |    0   0  |   69.80  185 |   70.17  181 |   69.49  187 |   68.58  200  A10
 186  Southern Illinois       =  69.77    9   5   66.93( 297)    0   0  |    0   1  |   69.79  186 |   69.86  185 |   69.46  188 |   70.65  176  MVC
 187  Florida Atlantic        =  69.70    6   7   70.24( 215)    0   1  |    0   2  |   69.76  187 |   69.71  188 |   69.44  190 |   67.87  212  AMERICAN
 188  Eastern Kentucky        =  69.65    8   3   62.63( 342)    0   1  |    0   1  |   69.51  189 |   69.63  189 |   70.30  181 |   74.21  139  UAC
 189  Navy                    =  69.59    5   7   77.82(  58)    0   1  |    0   3  |   69.54  188 |   69.59  190 |   69.82  186 |   73.51  146  PATRIOT
 190  Charleston              =  69.43    4   6   75.31(  87)    0   1  |    0   3  |   69.28  191 |   69.19  191 |   70.49  178 |   73.09  153  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 191  Utah Valley             =  69.37    5   5   72.51( 146)    0   0  |    0   2  |   69.30  190 |   69.73  187 |   69.04  194 |   70.78  172  BIG WEST
 192  Fairleigh Dickinson     =  69.02    6   7   69.71( 231)    0   4  |    0   4  |   69.24  192 |   68.49  200 |   69.10  193 |   70.16  181  NEC
 193  Iona                    =  68.98    9   5   65.35( 324)    0   1  |    0   1  |   68.97  193 |   69.06  192 |   68.90  198 |   68.99  195  METRO
 194  Air Force               =  68.84    4   8   69.82( 228)    0   0  |    0   0  |   68.87  194 |   68.92  193 |   68.54  202 |   66.07  224  MOUNTAIN WEST
 195  Penn State              =  68.77    2  12   81.47(  24)    0   3  |    0   4  |   68.60  199 |   68.56  199 |   69.91  185 |   68.05  210  BIG TEN
 196  Maine                   =  68.75    5   8   78.08(  56)    0   2  |    0   4  |   68.76  196 |   68.78  195 |   68.64  199 |   71.35  167  AM. EAST
 197  Bowling Green           =  68.64    5   7   70.19( 216)    0   1  |    0   1  |   68.60  200 |   68.58  198 |   68.93  196 |   67.69  214  MAC
 198  San Diego               =  68.61    9   5   67.19( 288)    0   0  |    0   1  |   68.86  195 |   68.79  194 |   67.25  212 |   70.53  177  WCC
 199  Robert Morris           =  68.60    6   6   71.07( 185)    0   0  |    0   3  |   68.63  198 |   68.61  197 |   68.43  203 |   69.87  186  HORIZON
 200  Montana                 =  68.54    4   5   79.15(  49)    0   0  |    0   2  |   68.67  197 |   68.62  196 |   67.80  208 |   69.96  183  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 201  Pacific                 =  68.47    5   7   72.05( 160)    0   1  |    0   1  |   68.51  201 |   68.45  201 |   68.33  204 |   69.45  191  WCC
 202  Western Michigan        =  68.30    5   5   70.52( 200)    0   0  |    0   1  |   68.43  202 |   67.67  203 |   68.90  197 |   68.38  204  MAC
 203  East Texas A&M          =  68.28    4   7   72.53( 145)    0   1  |    0   1  |   68.39  203 |   68.40  202 |   67.59  209 |   64.27  253  SOUTHLAND
 204  Georgia Southern        =  67.43    3  10   68.30( 263)    0   0  |    0   1  |   67.26  205 |   66.90  215 |   69.18  191 |   64.24  255  SUN BELT
 205  Troy                    =  67.32    5   7   70.03( 219)    0   1  |    0   2  |   67.10  207 |   67.18  207 |   68.55  201 |   70.33  179  SUN BELT
 206  Florida International   =  67.27    5   5   62.12( 345)    0   0  |    0   1  |   67.06  208 |   67.06  208 |   68.59  200 |   65.15  239  CUSA
 207  Brown                   =  67.23    6   7   67.04( 296)    0   0  |    0   1  |   66.91  210 |   67.03  211 |   68.96  195 |   67.40  218  IVY
 208  Delaware                =  67.20    4   7   73.04( 137)    0   0  |    0   3  |   67.15  206 |   67.33  204 |   67.17  213 |   63.87  259  CUSA
 209  Western Kentucky        =  67.14    4   6   69.50( 234)    0   1  |    0   1  |   67.30  204 |   67.26  206 |   66.23  225 |   64.68  247  CUSA
 210  Old Dominion            =  66.98    5   7   72.73( 141)    0   1  |    0   3  |   66.79  214 |   67.33  205 |   67.13  216 |   71.86  163  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 211  Longwood                =  66.94    4   6   72.59( 142)    0   0  |    0   0  |   66.94  209 |   66.95  212 |   66.92  220 |   68.65  198  BIG SOUTH
 212  Tarleton State          =  66.92    5   4   70.01( 220)    0   2  |    0   2  |   66.80  213 |   66.94  213 |   67.44  210 |   69.85  187  UAC
 213  Stephen F. Austin       =  66.84    4   5   71.68( 169)    0   0  |    0   0  |   66.72  216 |   66.46  220 |   68.07  206 |   69.64  190  SOUTHLAND
 214  Eastern Michigan        =  66.78    2   9   74.77(  98)    0   2  |    0   3  |   66.75  215 |   66.67  218 |   67.12  217 |   63.25  263  MAC
 215  Drake                   =  66.72    6   8   68.73( 248)    0   1  |    0   1  |   66.54  218 |   67.04  210 |   66.91  221 |   66.48  223  MVC
 216  UNC Wilmington          =  66.68    6   3   62.28( 344)    0   0  |    0   1  |   66.84  211 |   67.06  209 |   65.30  238 |   65.16  237  CAA
 217  Samford                 =  66.66    4   8   76.18(  77)    0   0  |    0   3  |   66.82  212 |   65.49  231 |   68.11  205 |   65.74  229  SOCON
 218  Bryant                  =  66.57    8   3   60.06( 359)    0   0  |    0   0  |   66.43  219 |   66.84  217 |   66.71  223 |   68.92  196  AM. EAST
 219  Akron                   =  66.45    5   7   75.13(  92)    0   2  |    0   3  |   66.55  217 |   66.55  219 |   65.85  230 |   67.76  213  MAC
 220  Purdue Fort Wayne       =  66.27    5   7   66.57( 310)    0   0  |    0   0  |   66.12  221 |   66.15  225 |   67.14  214 |   65.89  227  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 221  Loyola Chicago          =  66.26    5   9   74.03( 115)    0   0  |    0   1  |   66.09  222 |   66.09  226 |   67.33  211 |   68.33  205  A10
 222  Detroit Mercy           =  66.22    6   7   67.72( 277)    0   3  |    0   3  |   66.33  220 |   66.38  221 |   65.49  235 |   63.82  260  HORIZON
 223  Seattle U               =  66.09    5   6   67.12( 292)    0   1  |    0   1  |   66.01  224 |   66.89  216 |   64.95  241 |   61.51  282  WCC
 224  UAB                     =  66.03    5   6   65.03( 325)    0   0  |    0   1  |   65.84  226 |   66.34  223 |   66.27  224 |   65.98  225  AMERICAN
 225  Kansas City             =  65.99    4   9   74.79(  97)    0   2  |    0   2  |   66.05  223 |   65.83  227 |   66.03  228 |   64.26  254  SUMMIT
 226  McNeese                 =  65.93    4   8   70.34( 209)    0   1  |    0   1  |   65.60  230 |   65.57  230 |   68.03  207 |   67.54  215  SOUTHLAND
 227  Lamar                   =  65.93    4   7   69.24( 238)    0   0  |    0   0  |   65.77  227 |   65.68  228 |   67.06  218 |   65.05  243  SOUTHLAND
 228  Western Illinois        =  65.92    5   5   68.66( 252)    0   2  |    0   2  |   65.25  232 |   66.90  214 |   66.99  219 |   72.13  161  OVC
 229  North Florida           =  65.72    5   8   71.21( 183)    0   0  |    0   0  |   65.85  225 |   66.19  224 |   64.27  247 |   65.20  236  ATLANTIC SUN
 230  St. Bonaventure         =  65.71    8   4   63.98( 333)    0   0  |    0   0  |   65.67  228 |   65.68  229 |   65.94  229 |   69.82  188  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 231  Southern                =  65.69    0  12   98.70(   2)    0   7  |    0   8  |   65.29  231 |   66.35  222 |   66.13  226 |   64.86  245  SWAC
 232  Yale                    =  65.58    7   4   62.34( 343)    0   0  |    0   0  |   65.62  229 |   65.35  232 |   65.84  231 |   65.88  228  IVY
 233  Weber State             =  65.09    4   5   66.41( 311)    0   0  |    0   1  |   65.00  234 |   65.07  233 |   65.54  234 |   64.12  256  BIG SKY
 234  Lindenwood              =  65.03    2  11   71.39( 176)    0   1  |    0   1  |   64.58  239 |   64.93  235 |   67.13  215 |   62.27  272  OVC
 235  Hofstra                 =  65.00    5   4   66.00( 317)    0   0  |    0   0  |   64.95  235 |   65.04  234 |   65.12  239 |   67.92  211  CAA
 236  West Georgia            =  64.98    7   4   60.94( 356)    0   0  |    0   2  |   64.77  236 |   64.52  238 |   66.73  222 |   67.42  217  UAC
 237  Oral Roberts            =  64.83    2  10   79.94(  42)    0   3  |    0   4  |   64.52  240 |   64.91  236 |   66.04  227 |   62.06  275  SUMMIT
 238  Wichita State           =  64.78    5   7   68.64( 253)    0   1  |    0   1  |   65.00  233 |   63.93  246 |   65.42  236 |   65.10  242  AMERICAN
 239  Milwaukee               =  64.53    3  10   74.19( 110)    0   1  |    0   2  |   64.72  238 |   64.69  237 |   63.41  260 |   62.57  271  HORIZON
 240  Nevada                  =  64.42    3  10   71.30( 179)    0   0  |    0   0  |   64.30  241 |   64.20  242 |   65.33  237 |   63.69  262  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 241  UAlbany                 =  64.42    9   5   64.42( 330)    0   1  |    0   2  |   64.18  245 |   64.34  239 |   65.57  233 |   72.53  160  AM. EAST
 242  Bucknell                =  64.26    3   9   68.43( 261)    0   0  |    0   0  |   64.22  242 |   64.28  240 |   64.38  245 |   58.33  305  PATRIOT
 243  Cal State Fullerton     =  64.24    5   5   67.24( 286)    0   0  |    0   0  |   63.97  248 |   64.13  243 |   65.61  232 |   67.11  221  BIG WEST
 244  UT Arlington            =  64.24    4   7   66.65( 306)    0   1  |    0   1  |   64.73  237 |   63.48  256 |   63.51  257 |   63.06  266  UAC
 245  Incarnate Word          =  64.15    5   6   71.15( 184)    0   0  |    0   0  |   64.20  243 |   63.89  248 |   64.41  244 |   67.47  216  SOUTHLAND
 246  UTEP                    =  64.11    7   5   67.14( 289)    0   0  |    0   0  |   64.20  244 |   64.05  245 |   63.83  251 |   68.05  209  MOUNTAIN WEST
 247  Western Carolina        =  64.09    9   3   58.07( 363)    0   0  |    0   1  |   64.12  246 |   64.21  241 |   63.69  254 |   65.60  233  SOCON
 248  North Alabama           =  63.98    5   5   63.49( 336)    0   1  |    0   3  |   63.93  249 |   64.08  244 |   64.00  249 |   65.72  230  UAC
 249  Oakland                 =  63.92    4   7   77.30(  64)    0   1  |    0   2  |   64.03  247 |   63.91  247 |   63.50  258 |   66.99  222  HORIZON
 250  North Carolina A&T      =  63.80    3   6   71.74( 167)    0   1  |    0   1  |   63.80  250 |   63.84  249 |   63.72  253 |   64.52  248  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 251  NJIT                    =  63.71    9   4   61.82( 350)    0   0  |    0   0  |   63.61  251 |   63.61  252 |   64.28  246 |   69.66  189  AM. EAST
 252  UL Monroe               =  63.56    2  11   76.37(  75)    0   1  |    0   3  |   63.23  256 |   63.55  254 |   64.98  240 |   63.15  265  SUN BELT
 253  Nicholls                =  63.49    3   7   65.81( 319)    0   0  |    0   1  |   63.51  252 |   63.55  253 |   63.26  261 |   59.77  294  SOUTHLAND
 254  San José State          =  63.42    6   6   70.13( 218)    0   2  |    0   3  |   63.48  253 |   63.49  255 |   63.02  263 |   65.71  231  MOUNTAIN WEST
 255  Louisiana               =  63.40    5   8   68.60( 256)    0   0  |    0   0  |   63.43  254 |   63.72  251 |   62.64  267 |   62.06  276  SUN BELT
 256  New Hampshire           =  63.37    8   5   60.37( 358)    0   0  |    0   0  |   63.39  255 |   63.40  258 |   63.23  262 |   64.04  258  AM. EAST
 257  Cleveland State         =  63.27    6   7   64.59( 328)    0   0  |    0   0  |   63.08  257 |   63.42  257 |   63.76  252 |   64.89  244  HORIZON
 258  UT Rio Grande Valley    =  63.17    2  11   76.96(  68)    0   1  |    0   2  |   63.05  258 |   63.05  259 |   63.90  250 |   61.32  283  SOUTHLAND
 259  Denver                  =  63.11    4   8   72.41( 149)    0   1  |    0   2  |   62.93  259 |   62.80  262 |   64.47  243 |   64.34  251  WCC
 260  IU Indianapolis         =  63.02    3   9   71.33( 178)    0   0  |    0   0  |   62.91  260 |   62.92  261 |   63.67  255 |   61.61  281  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 261  East Carolina           =  63.01    5   7   63.22( 340)    0   0  |    0   1  |   62.59  263 |   62.98  260 |   64.90  242 |   64.27  252  AMERICAN
 262  Siena                   =  62.96    8   7   63.50( 335)    0   0  |    0   1  |   62.86  261 |   63.81  250 |   61.82  274 |   65.11  241  METRO
 263  Fordham                 =  62.78    6   6   59.37( 361)    0   1  |    0   1  |   62.61  262 |   62.52  264 |   64.02  248 |   62.15  274  A10
 264  Sacred Heart            =  62.49    3   9   67.12( 291)    0   1  |    0   1  |   62.58  264 |   62.58  263 |   61.95  270 |   55.78  325  METRO
 265  Tennessee Tech          =  62.35    5   7   65.64( 320)    0   0  |    0   1  |   62.27  266 |   62.22  265 |   62.91  264 |   64.38  250  SOCON
 266  UNC Greensboro          =  62.35    5   5   67.29( 285)    0   0  |    0   2  |   62.16  267 |   62.18  266 |   63.44  259 |   65.16  238  SOCON
 267  SIU Edwardsville        =  62.32    5   6   68.47( 259)    0   1  |    0   1  |   62.27  265 |   62.17  267 |   62.80  266 |   65.36  235  OVC
 268  Cal State Northridge    =  61.98    3   5   70.15( 217)    0   0  |    0   0  |   61.99  269 |   61.86  271 |   62.19  269 |   64.07  257  BIG WEST
 269  South Carolina Upstate  =  61.95    7   4   62.10( 347)    0   0  |    0   1  |   62.00  268 |   61.90  270 |   61.85  273 |   64.69  246  BIG SOUTH
 270  Alabama A&M             =  61.93    2   7   83.44(  12)    0   2  |    0   4  |   61.62  272 |   61.79  272 |   63.52  256 |   64.40  249  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 271  Mercyhurst              =  61.93    3  10   68.72( 250)    0   2  |    0   2  |   61.93  270 |   61.93  269 |   61.92  272 |   56.16  319  NEC
 272  Indiana State           =  61.61    6   9   68.07( 268)    0   0  |    0   1  |   61.73  271 |   61.98  268 |   60.39  286 |   60.98  287  MVC
 273  Norfolk State           =  61.39    4   9   81.29(  26)    0   1  |    0   4  |   61.24  273 |   61.46  273 |   61.95  271 |   70.01  182  MEAC
 274  Utah State              =  61.15    2  12   75.15(  91)    0   2  |    0   4  |   61.13  275 |   61.26  274 |   61.05  280 |   58.90  299  PAC-12
 275  Wofford                 =  61.14    5   6   69.15( 239)    0   1  |    0   2  |   60.86  278 |   61.18  276 |   62.25  268 |   65.51  234  SOCON
 276  Northern Arizona        =  61.11    2   8   80.31(  38)    0   1  |    0   3  |   61.20  274 |   61.09  279 |   60.76  281 |   65.15  240  BIG SKY
 277  Bethune-Cookman         =  61.02    5   7   68.30( 264)    0   0  |    0   3  |   61.10  276 |   61.22  275 |   60.33  287 |   59.20  296  SWAC
 278  Canisius                =  60.86    6   8   67.10( 293)    0   1  |    0   1  |   61.01  277 |   60.90  281 |   60.12  291 |   61.66  279  METRO
 279  Kent State              =  60.84    1  11   73.50( 127)    0   2  |    0   3  |   60.57  281 |   61.10  277 |   61.55  277 |   61.90  277  MAC
 280  Little Rock             =  60.81    2  10   77.92(  57)    0   3  |    0   3  |   60.59  280 |   61.10  278 |   61.20  279 |   63.16  264  UAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 281  Valparaiso              =  60.65    2  12   72.16( 155)    0   1  |    0   2  |   60.64  279 |   60.71  283 |   60.57  283 |   53.84  334  MVC
 282  Rider                   =  60.58    6   6   61.16( 354)    0   0  |    0   0  |   60.56  282 |   59.99  288 |   61.73  275 |   60.07  292  METRO
 283  Central Michigan        =  60.44    2   9   80.78(  32)    0   3  |    0   4  |   60.20  285 |   59.69  291 |   62.82  265 |   68.29  206  MAC
 284  Jacksonville State      =  60.37    2   7   65.61( 321)    0   0  |    0   0  |   60.01  289 |   60.65  284 |   61.41  278 |   60.01  293  CUSA
 285  Dartmouth               =  60.27    5   7   64.45( 329)    0   0  |    0   1  |   60.33  283 |   60.78  282 |   59.11  300 |   60.91  289  IVY
 286  Wyoming                 =  60.26    3   9   76.41(  74)    0   0  |    0   0  |   60.18  286 |   60.26  286 |   60.59  282 |   65.67  232  MOUNTAIN WEST
 287  Loyola Maryland         =  60.17    3   7   68.51( 257)    0   0  |    0   0  |   60.21  284 |   60.46  285 |   59.44  298 |   61.22  284  PATRIOT
 288  Quinnipiac              =  60.17    3  10   66.60( 307)    0   0  |    0   1  |   60.12  287 |   59.49  294 |   61.60  276 |   61.70  278  METRO
 289  Stetson                 =  60.10    2  12   73.22( 131)    0   1  |    0   3  |   60.08  288 |   59.94  289 |   60.50  284 |   58.86  300  ATLANTIC SUN
 290  Winthrop                =  59.84    3   9   69.28( 237)    0   0  |    0   2  |   59.70  293 |   60.01  287 |   60.12  290 |   57.74  309  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 291  Marist                  =  59.82    4  10   65.45( 323)    0   0  |    0   0  |   59.90  290 |   59.81  290 |   59.51  296 |   58.60  302  METRO
 292  Wright State            =  59.72    1  10   72.00( 163)    0   2  |    0   3  |   59.81  291 |   59.39  295 |   59.97  292 |   55.92  322  HORIZON
 293  Eastern Illinois        =  59.65    2  13   78.22(  55)    0   1  |    0   2  |   59.79  292 |   59.53  293 |   59.31  299 |   57.24  314  OVC
 294  Hampton                 =  59.65    2   7   67.49( 282)    0   0  |    0   0  |   59.20  294 |   61.09  280 |   58.90  303 |   56.30  318  CAA
 295  South Alabama           =  59.26    3  11   73.47( 128)    0   1  |    0   1  |   58.91  298 |   59.55  292 |   60.26  289 |   63.75  261  SUN BELT
 296  Southeast Missouri Stat =  59.16    3  11   76.15(  78)    0   2  |    0   2  |   59.16  295 |   58.53  303 |   60.29  288 |   63.03  267  OVC
 297  Arkansas-Pine Bluff     =  59.05    2  10   75.89(  83)    0   0  |    0   1  |   59.04  296 |   59.09  298 |   59.03  302 |   57.41  313  SWAC
 298  Northeastern            =  58.96    4   6   61.88( 348)    0   0  |    0   0  |   58.98  297 |   59.25  297 |   58.38  307 |   58.55  303  CAA
 299  Buffalo                 =  58.82    5   8   67.60( 280)    0   0  |    0   1  |   58.71  299 |   59.37  296 |   58.29  308 |   62.17  273  MAC
 300  Northwestern State      =  58.75    3   9   73.13( 135)    0   3  |    0   3  |   58.56  301 |   58.81  299 |   59.48  297 |   61.64  280  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 301  Georgia State           =  58.75    1  11   71.25( 181)    0   2  |    0   2  |   58.50  302 |   58.44  304 |   60.41  285 |   58.67  301  SUN BELT
 302  Lipscomb                =  58.75    1  10   73.68( 123)    0   1  |    0   2  |   58.60  300 |   58.61  300 |   59.65  295 |   55.87  323  ATLANTIC SUN
 303  Northern Kentucky       =  58.50    2  11   77.69(  61)    0   3  |    0   4  |   58.15  304 |   58.60  301 |   59.80  293 |   62.68  270  HORIZON
 304  Northern Illinois       =  58.34    3  10   66.58( 309)    0   1  |    0   1  |   58.31  303 |   58.55  302 |   58.03  311 |   58.14  307  HORIZON
 305  Saint Mary's            =  58.29    1  11   72.49( 147)    0   0  |    0   0  |   58.05  307 |   58.10  307 |   59.69  294 |   60.88  290  WCC
 306  Cornell                 =  58.18    5   8   63.03( 341)    0   1  |    0   1  |   58.12  306 |   58.29  306 |   58.25  309 |   60.11  291  IVY
 307  Cal State Bakersfield   =  58.07    1  10   71.03( 186)    0   2  |    0   3  |   58.15  305 |   58.03  308 |   57.85  312 |   54.47  330  BIG WEST
 308  American University     =  57.98    1   9   70.80( 193)    0   0  |    0   1  |   57.91  308 |   58.02  309 |   58.17  310 |   53.54  336  PATRIOT
 309  Campbell                =  57.95    2  12   70.33( 210)    0   0  |    0   2  |   57.81  309 |   57.70  311 |   59.06  301 |   59.10  297  CAA
 310  Morehead State          =  57.81    0  12   71.98( 164)    0   3  |    0   3  |   57.79  310 |   57.96  310 |   57.61  313 |   53.94  333  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 311  UC Riverside            =  57.61    0   9   73.71( 122)    0   0  |    0   0  |   57.51  312 |   57.31  314 |   58.60  306 |   57.47  312  BIG WEST
 312  Maryland Eastern Shore  =  57.47    1  12   82.09(  21)    0   0  |    0   3  |   57.15  313 |   57.60  312 |   58.61  305 |   61.13  286  MEAC
 313  Jackson State           =  57.40    1   9   76.87(  70)    0   0  |    0   2  |   57.57  311 |   57.35  313 |   56.77  315 |   57.16  315  SWAC
 314  Kennesaw State          =  57.25    2   9   69.95( 223)    0   0  |    0   2  |   56.88  315 |   57.25  315 |   58.86  304 |   59.48  295  CUSA
 315  Omaha                   =  56.80    5   9   71.42( 174)    0   1  |    0   2  |   56.69  316 |   58.37  305 |   54.34  328 |   61.20  285  SUMMIT
 316  Portland State          =  56.70    0  12   75.77(  85)    0   1  |    0   1  |   56.89  314 |   56.84  316 |   55.63  323 |   52.83  341  BIG SKY
 317  Coppin State            =  56.16    2  13   77.27(  66)    0   2  |    0   3  |   56.27  317 |   56.14  319 |   55.75  321 |   59.06  298  MEAC
 318  Alabama State           =  56.12    1   8   71.33( 177)    0   0  |    0   2  |   55.95  321 |   55.95  320 |   57.19  314 |   55.76  326  SWAC
 319  Mercer                  =  56.03    7   5   59.64( 360)    0   0  |    0   1  |   56.02  319 |   56.21  317 |   55.75  322 |   62.86  269  SOCON
 320  Long Island University  =  55.96    2   9   69.90( 225)    0   0  |    0   0  |   56.06  318 |   55.80  322 |   55.85  319 |   55.98  321  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 321  Tennessee State         =  55.96    4   9   73.38( 129)    0   3  |    0   4  |   55.99  320 |   55.87  321 |   55.99  318 |   60.98  288  OVC
 322  UMass Lowell            =  55.75    6   7   59.10( 362)    0   0  |    0   0  |   55.50  323 |   56.17  318 |   56.01  317 |   56.13  320  AM. EAST
 323  Cal Poly                =  55.58    2   7   73.93( 120)    0   2  |    0   2  |   55.54  322 |   55.56  323 |   55.80  320 |   57.79  308  BIG WEST
 324  Boston University       =  55.55    2  10   62.11( 346)    0   0  |    0   0  |   55.38  324 |   55.40  324 |   56.56  316 |   53.05  339  PATRIOT
 325  Queens University       =  54.96    4   7   63.26( 339)    0   1  |    0   2  |   54.79  327 |   55.23  325 |   55.20  327 |   58.20  306  ATLANTIC SUN
 326  Manhattan               =  54.96    4   8   61.73( 351)    0   0  |    0   1  |   54.78  328 |   55.21  326 |   55.25  326 |   57.48  311  METRO
 327  New Haven               =  54.87    2   9   66.10( 314)    0   1  |    0   2  |   54.95  326 |   55.09  327 |   54.13  331 |   51.38  348  NEC
 328  Grambling               =  54.86    1  11   81.23(  27)    0   2  |    0   3  |   55.07  325 |   54.69  329 |   54.25  329 |   57.71  310  SWAC
 329  Utah Tech               =  54.81    2   8   69.05( 243)    0   0  |    0   0  |   54.72  329 |   54.64  330 |   55.50  325 |   58.45  304  BIG SKY
 330  Houston Christian       =  54.68    2  10   72.75( 140)    0   0  |    0   2  |   54.53  330 |   54.57  331 |   55.52  324 |   55.19  327  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 331  UT Martin               =  54.10    3  10   74.97(  95)    0   0  |    0   3  |   53.70  332 |   55.02  328 |   54.09  332 |   62.95  268  OVC
 332  SE Louisiana            =  53.98    3   9   71.01( 187)    0   3  |    0   3  |   53.92  331 |   54.09  332 |   54.02  333 |   55.80  324  SOUTHLAND
 333  North Dakota            =  53.78    2   6   68.19( 266)    0   1  |    0   1  |   53.69  333 |   53.77  333 |   54.24  330 |   56.83  316  SUMMIT
 334  Lafayette               =  53.40    1   9   64.79( 326)    0   0  |    0   2  |   53.67  334 |   52.57  336 |   53.81  334 |   51.86  345  PATRIOT
 335  Stonehill               =  52.96    1  12   71.29( 180)    0   2  |    0   2  |   52.94  335 |   52.60  335 |   53.76  335 |   51.54  346  NEC
 336  Le Moyne                =  52.63    3  10   70.31( 211)    0   2  |    0   3  |   52.64  336 |   52.11  337 |   53.57  336 |   52.76  342  NEC
 337  Texas A&M-Corpus Christ =  52.52    2   8   70.38( 205)    0   1  |    0   1  |   52.43  337 |   52.93  334 |   52.12  339 |   53.84  335  SOUTHLAND
 338  Long Beach State        =  51.86    0  10   74.50( 102)    0   0  |    0   1  |   51.81  338 |   51.85  339 |   52.04  340 |   52.29  343  BIG WEST
 339  Saint Peter's           =  51.71    1  10   70.64( 197)    0   0  |    0   1  |   51.67  339 |   52.05  338 |   51.26  342 |   49.56  352  METRO
 340  Evansville              =  51.56    1  14   69.80( 229)    0   2  |    0   2  |   51.34  340 |   51.74  340 |   52.18  338 |   53.51  337  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 341  West Florida            =  51.41    3   9   63.27( 338)    0   0  |    0   0  |   51.31  341 |   51.20  341 |   52.20  337 |   53.50  338  ATLANTIC SUN
 342  Merrimack               =  50.90    0  13   70.41( 203)    0   0  |    0   1  |   50.71  342 |   50.81  342 |   51.88  341 |   52.83  340  METRO
 343  Florida A&M             =  49.98    0   9   72.23( 154)    0   0  |    0   1  |   49.81  344 |   50.23  343 |   50.27  346 |   47.32  356  SWAC
 344  Morgan State            =  49.88    0  15   80.97(  30)    0   3  |    0   4  |   49.93  343 |   49.53  345 |   50.32  345 |   46.95  357  MEAC
 345  UNC Asheville           =  49.49    2   9   66.80( 302)    0   0  |    0   1  |   49.33  345 |   49.59  344 |   49.96  348 |   55.03  328  BIG SOUTH
 346  Colgate                 =  49.32    2   7   61.36( 352)    0   0  |    0   0  |   49.11  347 |   49.13  347 |   50.60  344 |   54.03  332  PATRIOT
 347  South Carolina State    =  49.22    6   9   61.24( 353)    0   0  |    0   2  |   49.23  346 |   48.76  349 |   50.07  347 |   54.16  331  MEAC
 348  Mount St. Mary's        =  49.16    3  11   69.11( 240)    0   2  |    0   3  |   48.89  348 |   48.92  348 |   50.75  343 |   56.47  317  METRO
 349  Gardner-Webb            =  48.86    0  13   67.43( 283)    0   1  |    0   3  |   48.65  349 |   49.14  346 |   49.22  349 |   47.45  355  BIG SOUTH
 350  North Carolina Central  =  48.14    1  14   71.57( 173)    0   1  |    0   3  |   47.74  350 |   48.60  350 |   49.02  350 |   51.43  347  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 351  Central Connecticut     =  47.21    3  11   66.33( 312)    0   0  |    0   0  |   47.55  351 |   46.70  352 |   46.71  354 |   51.28  349  NEC
 352  Presbyterian            =  46.79    0  10   68.83( 247)    0   0  |    0   0  |   46.93  352 |   46.97  351 |   45.86  355 |   40.85  362  BIG SOUTH
 353  Alcorn State            =  46.01    0   8   87.88(   5)    0   2  |    0   4  |   45.80  353 |   45.98  355 |   46.95  351 |   54.82  329  SWAC
 354  Texas Southern          =  45.73    0  13   82.22(  19)    0   3  |    0   3  |   45.39  355 |   45.99  354 |   46.74  353 |   49.63  351  SWAC
 355  Bellarmine              =  45.71    0  11   75.79(  84)    0   2  |    0   2  |   45.71  354 |   45.64  356 |   45.85  356 |   39.39  363  ATLANTIC SUN
 356  Delaware State          =  45.55    1  11   73.56( 125)    0   0  |    0   1  |   45.20  356 |   46.24  353 |   45.76  357 |   51.96  344  MEAC
 357  Chicago State           =  45.31    1  13   71.01( 188)    0   1  |    0   1  |   44.90  357 |   45.44  357 |   46.84  352 |   48.05  354  NEC
 358  Charleston Southern     =  44.26    1  13   69.62( 232)    0   0  |    0   0  |   43.97  358 |   44.40  358 |   45.24  358 |   51.10  350  BIG SOUTH
 359  Prairie View A&M        =  42.81    0   7   79.88(  43)    0   1  |    0   1  |   42.71  359 |   42.60  360 |   43.65  360 |   43.41  359  SWAC
 360  LSU New Orleans         =  42.16    0  13   68.70( 251)    0   0  |    0   1  |   41.49  360 |   42.74  359 |   43.94  359 |   43.37  360  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.42]                                               [  3.40]       [  3.40]       [  3.55]       [  3.01]
 361  Niagara                 =  41.44    1  11   64.09( 331)    0   1  |    0   1  |   41.17  361 |   41.66  361 |   42.16  361 |   44.32  358  METRO
 362  Mississippi Valley Stat =  39.26    0  14   68.63( 254)    0   0  |    0   1  |   38.44  362 |   40.38  362 |   40.68  362 |   41.71  361  SWAC
 363  Wagner                  =  38.21    0  10   74.18( 111)    0   0  |    0   2  |   37.47  363 |   38.81  363 |   40.28  363 |   48.55  353  NEC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.50     16   LSU
   2  BIG TEN                     96.85     18   Michigan
   3  ACC                         90.01     18   Duke
   4  BIG 12                      89.00     16   TCU
   5  BIG EAST                    84.57     11   UConn
   6  PAC-12                      75.93      9   Oregon State
   7  A10                         75.04     14   Rhode Island
   8  IVY                         75.00      8   Columbia
   9  AMERICAN                    74.52     13   South Florida
  10  WCC                         71.50     10   Portland
  11  BIG SKY                     70.38     11   Montana State
  12  SUN BELT                    70.32     14   James Madison
  13  MVC                         70.02     11   Murray State
  14  MAC                         69.91     12   Miami (OH)
  15  CUSA                        69.89     10   Missouri State
  16  MOUNTAIN WEST               69.53     10   UNLV
  17  SUMMIT                      68.98      8   South Dakota State
  18  UAC                         68.53      9   Abilene Christian
  19  CAA                         67.87     13   Monmouth
  20  AM. EAST                    66.74      9   Binghamton
  21  HORIZON                     66.28     12   Green Bay
  22  BIG WEST                    66.13     12   California Baptist
  23  SOCON                       65.35      9   Chattanooga
  24  PATRIOT                     63.42     10   Army
  25  OVC                         61.98      9   Southern Indiana
  26  ATLANTIC SUN                60.77      8   Florida Gulf Coast
  27  SOUTHLAND                   59.99     12   East Texas A&M
  28  METRO                       59.55     13   Fairfield
  29  BIG SOUTH                   57.90      9   High Point
  30  MEAC                        54.83      8   Howard
  31  SWAC                        53.32     12   Southern
  32  NEC                         53.12      9   Fairleigh Dickinson
```
