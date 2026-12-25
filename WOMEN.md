# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-23. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 23 Wednesday.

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
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
   1  South Carolina          = 122.28   15   0   92.16(   4)    8   0  |    9   0  |  122.34    1 |  122.20    1 |  122.16    1 |  121.59    1  SEC
   2  LSU                     = 121.31   14   0   68.74( 248)    2   0  |    3   0  |  121.70    2 |  121.08    2 |  120.05    2 |  117.77    3  SEC
   3  Michigan                = 120.38   12   0   77.93(  55)    3   0  |    5   0  |  120.75    3 |  120.06    3 |  119.38    3 |  112.68    4  BIG TEN
   4  Texas                   = 115.95   15   0   78.13(  54)    5   0  |    6   0  |  115.79    4 |  116.38    4 |  115.82    4 |  119.19    2  SEC
   5  UConn                   = 114.27   10   5  101.55(   1)    5   5  |    5   5  |  114.42    5 |  114.36    5 |  113.49    5 |  109.96    5  BIG EAST
   6  USC                     = 112.32   13   1   86.20(   7)    4   1  |    5   1  |  112.73    6 |  112.33    6 |  110.54    6 |  106.62    7  BIG TEN
   7  Duke                    = 107.42    7   5   94.30(   3)    1   4  |    3   5  |  107.52    7 |  107.52    7 |  106.79    8 |  101.83   14  ACC
   8  UCLA                    = 106.69   10   3   86.96(   5)    1   3  |    4   3  |  106.67    9 |  106.57    8 |  107.01    7 |  109.31    6  BIG TEN
   9  Notre Dame              = 106.35   11   2   85.13(   9)    2   2  |    3   2  |  106.72    8 |  106.39    9 |  104.69   12 |  105.00    9  ACC
  10  Louisville              = 105.85   14   2   71.79( 169)    1   2  |    3   2  |  105.92   10 |  105.78   11 |  105.72    9 |  104.08   10  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
  11  Tennessee               = 105.61   13   3   71.52( 176)    1   2  |    1   3  |  105.80   11 |  105.15   13 |  105.64   10 |   96.78   26  SEC
  12  Kentucky                = 105.55   13   0   70.08( 218)    1   0  |    4   0  |  105.62   12 |  105.80   10 |  104.79   11 |  105.75    8  SEC
  13  Oklahoma                = 104.92   12   2   70.36( 209)    2   1  |    4   1  |  104.91   14 |  105.23   12 |  104.38   13 |  101.59   15  SEC
  14  Illinois                = 104.62   13   0   66.21( 313)    0   0  |    1   0  |  104.92   13 |  104.44   14 |  103.65   15 |   97.21   25  BIG TEN
  15  Vanderbilt              = 103.94   12   2   67.16( 290)    0   2  |    0   2  |  103.92   15 |  103.99   16 |  103.94   14 |   98.67   22  SEC
  16  Maryland                = 103.68   10   3   75.23(  89)    0   3  |    1   3  |  103.72   16 |  104.19   15 |  102.53   17 |   99.45   20  BIG TEN
  17  Iowa                    = 103.43   12   1   77.13(  67)    2   1  |    4   1  |  103.60   17 |  103.44   17 |  102.68   16 |  103.58   11  BIG TEN
  18  Nebraska                = 102.40   11   1   67.02( 296)    0   1  |    1   1  |  102.52   18 |  102.64   18 |  101.43   18 |   97.98   23  BIG TEN
  19  TCU                     = 101.77   14   1   69.94( 223)    0   1  |    1   1  |  102.01   19 |  101.98   19 |  100.36   21 |  102.42   12  BIG 12
  20  Ohio State              = 101.38   11   2   75.18(  90)    0   2  |    1   2  |  101.55   20 |  101.53   20 |  100.36   20 |  100.72   18  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
  21  Washington              = 101.06   12   1   71.45( 179)    1   1  |    1   1  |  101.32   21 |  100.36   21 |  101.24   19 |   97.53   24  BIG TEN
  22  Oklahoma State          =  99.94   11   4   76.98(  68)    0   3  |    1   3  |   99.91   22 |   99.92   22 |  100.08   22 |   91.84   35  BIG 12
  23  Minnesota               =  99.61   14   0   71.96( 163)    0   0  |    0   0  |   99.57   23 |   99.47   23 |  100.05   23 |  102.18   13  BIG TEN
  24  Baylor                  =  99.36   12   2   69.57( 233)    0   2  |    0   2  |   99.52   24 |   99.40   24 |   98.59   25 |   93.01   33  BIG 12
  25  North Carolina          =  98.88   12   3   78.82(  48)    0   3  |    2   3  |   98.68   25 |   99.23   25 |   99.11   24 |   99.75   19  ACC
  26  Michigan State          =  98.62   12   1   68.03( 271)    0   0  |    0   1  |   98.68   26 |   98.61   26 |   98.40   26 |   98.72   21  BIG TEN
  27  Virginia Tech           =  98.35   14   0   70.18( 215)    2   0  |    3   0  |   98.37   27 |   98.37   27 |   98.24   27 |  101.39   16  ACC
  28  West Virginia           =  97.19   12   1   77.42(  63)    0   1  |    1   1  |   97.14   28 |   97.10   28 |   97.59   28 |  101.04   17  BIG 12
  29  Mississippi State       =  95.31   12   1   72.50( 145)    0   1  |    2   1  |   95.34   31 |   95.45   29 |   94.89   33 |   94.81   28  SEC
  30  NC State                =  95.29   10   5   81.16(  28)    0   3  |    0   4  |   95.34   30 |   95.21   31 |   95.20   31 |   91.62   36  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
  31  Miami                   =  95.21   12   3   70.08( 219)    0   3  |    1   3  |   95.44   29 |   94.50   32 |   95.53   29 |   91.18   38  ACC
  32  Alabama                 =  95.19   13   3   61.88( 347)    0   1  |    0   1  |   95.07   32 |   95.41   30 |   95.26   30 |   85.54   57  SEC
  33  Ole Miss                =  94.57   11   2   69.21( 238)    0   1  |    1   1  |   94.69   33 |   94.09   33 |   94.95   32 |   95.11   27  SEC
  34  Indiana                 =  93.50   12   2   72.32( 152)    0   0  |    0   1  |   93.64   34 |   93.62   34 |   92.66   35 |   88.12   46  BIG TEN
  35  Oregon                  =  92.33   10   5   78.95(  47)    0   1  |    1   2  |   92.33   35 |   92.08   35 |   92.81   34 |   87.85   48  BIG TEN
  36  Arizona State           =  91.95   15   0   70.45( 206)    0   0  |    1   0  |   91.99   36 |   91.96   36 |   91.72   36 |   94.79   29  BIG 12
  37  St. John's              =  91.38   12   3   73.35( 132)    0   2  |    1   2  |   91.55   37 |   91.54   37 |   90.36   38 |   85.91   55  BIG EAST
  38  Wisconsin               =  91.38   10   4   66.44( 309)    0   1  |    0   2  |   91.46   38 |   91.24   39 |   91.28   37 |   80.63   88  BIG TEN
  39  Butler                  =  91.18   15   0   67.81( 276)    0   0  |    0   0  |   91.38   39 |   91.43   38 |   89.85   43 |   89.22   42  BIG EAST
  40  BYU                     =  90.55   13   2   71.81( 167)    0   0  |    0   1  |   90.67   40 |   90.40   41 |   90.32   40 |   87.94   47  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
  41  Montana State           =  90.42    6   3   85.62(   8)    0   2  |    1   2  |   90.44   41 |   90.42   40 |   90.34   39 |   88.27   44  BIG SKY
  42  Clemson                 =  90.27   12   3   68.21( 263)    0   3  |    0   3  |   90.37   43 |   90.31   43 |   89.79   44 |   91.00   40  ACC
  43  California              =  90.23   13   1   72.36( 151)    0   1  |    0   1  |   90.40   42 |   90.36   42 |   89.26   46 |   92.36   34  ACC
  44  Columbia                =  90.04   11   3   83.75(  13)    0   3  |    2   3  |   90.00   44 |   90.16   44 |   89.98   42 |   94.01   30  IVY
  45  Fairfield               =  89.70   10   4   77.38(  64)    0   0  |    1   2  |   89.63   45 |   89.64   46 |   90.09   41 |   85.66   56  METRO
  46  Green Bay               =  89.47    9   3   80.87(  29)    0   2  |    2   2  |   89.54   46 |   89.31   47 |   89.44   45 |   86.68   53  HORIZON
  47  Rhode Island            =  88.77    8   5   74.66( 103)    0   0  |    0   4  |   88.79   47 |   88.85   48 |   88.53   48 |   83.34   73  A10
  48  Virginia                =  88.73   10   5   74.38( 109)    0   2  |    0   3  |   88.61   50 |   89.76   45 |   87.38   57 |   84.70   61  ACC
  49  Princeton               =  88.71   11   3   82.06(  23)    0   1  |    1   1  |   88.72   48 |   88.66   49 |   88.78   47 |   91.19   37  IVY
  50  Utah                    =  88.60    9   4   71.95( 164)    0   1  |    0   4  |   88.66   49 |   88.59   50 |   88.41   51 |   83.19   76  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
  51  Georgia                 =  88.44   11   3   67.98( 272)    0   0  |    0   1  |   88.44   51 |   88.44   51 |   88.46   50 |   87.25   51  SEC
  52  Colorado                =  87.91   12   1   71.67( 173)    0   0  |    1   0  |   87.94   52 |   87.87   53 |   87.86   53 |   93.63   31  BIG 12
  53  Iowa State              =  87.91   11   3   67.95( 274)    0   2  |    0   2  |   87.85   53 |   87.72   54 |   88.52   49 |   90.15   41  BIG 12
  54  Florida                 =  87.72   10   4   70.36( 211)    0   0  |    0   2  |   87.46   58 |   88.33   52 |   87.68   55 |   84.67   62  SEC
  55  Texas Tech              =  87.61   10   3   74.00( 121)    0   1  |    0   2  |   87.61   54 |   87.50   56 |   87.80   54 |   91.06   39  BIG 12
  56  Syracuse                =  87.54   11   1   68.43( 258)    1   0  |    2   0  |   87.56   55 |   87.48   57 |   87.53   56 |   93.12   32  ACC
  57  Kansas State            =  87.42   12   3   74.07( 117)    0   1  |    0   2  |   87.54   56 |   86.65   60 |   88.34   52 |   88.61   43  BIG 12
  58  Rutgers                 =  87.41   13   2   64.81( 325)    0   1  |    1   1  |   87.51   57 |   87.52   55 |   86.77   59 |   84.50   65  BIG TEN
  59  Villanova               =  87.16    8   7   85.11(  10)    0   3  |    1   5  |   87.21   59 |   87.15   58 |   86.94   58 |   87.46   50  BIG EAST
  60  South Dakota State      =  86.69    7   5   86.72(   6)    0   3  |    1   4  |   86.72   60 |   86.76   59 |   86.47   61 |   88.24   45  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
  61  Harvard                 =  86.14    9   5   80.45(  34)    0   1  |    0   3  |   86.51   61 |   85.78   61 |   85.26   64 |   85.92   54  IVY
  62  James Madison           =  85.72   10   5   72.20( 155)    0   0  |    0   2  |   85.80   62 |   85.00   66 |   86.74   60 |   82.75   79  SUN BELT
  63  Florida State           =  85.56   11   3   72.85( 136)    0   1  |    1   2  |   85.67   63 |   85.52   63 |   85.14   66 |   84.98   60  ACC
  64  Louisiana Tech          =  85.46   10   3   70.31( 213)    0   0  |    0   1  |   85.47   64 |   85.48   64 |   85.43   62 |   83.91   68  SUN BELT
  65  Kansas                  =  85.41    9   5   76.05(  78)    0   3  |    0   3  |   85.46   65 |   85.31   65 |   85.41   63 |   83.73   70  BIG 12
  66  South Florida           =  85.13   11   3   74.12( 116)    0   0  |    0   1  |   84.93   66 |   85.55   62 |   85.19   65 |   85.40   58  AMERICAN
  67  Miami (OH)              =  83.98    8   3   75.30(  88)    0   1  |    0   2  |   84.20   67 |   84.02   67 |   82.97   74 |   83.79   69  MAC
  68  Richmond                =  83.95   12   2   70.01( 222)    0   0  |    1   1  |   83.91   69 |   83.94   68 |   84.17   67 |   87.69   49  A10
  69  Seton Hall              =  83.80    7   9   82.91(  15)    0   2  |    1   6  |   83.77   70 |   83.86   69 |   83.84   68 |   79.52   96  BIG EAST
  70  Rice                    =  83.41   11   2   69.05( 239)    0   0  |    0   1  |   83.57   72 |   83.28   72 |   82.94   75 |   87.02   52  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
  71  UNLV                    =  83.38    6   5   81.22(  27)    0   2  |    0   4  |   83.58   71 |   83.37   71 |   82.58   76 |   82.10   82  MOUNTAIN WEST
  72  Auburn                  =  83.37   10   4   75.84(  81)    0   0  |    1   0  |   83.47   73 |   83.81   70 |   82.15   77 |   83.52   72  SEC
  73  Oregon State            =  83.12    8   4   78.18(  53)    0   1  |    3   1  |   82.97   76 |   83.14   73 |   83.74   69 |   83.02   78  PAC-12
  74  Arizona                 =  83.08   10   3   74.16( 115)    0   2  |    0   3  |   83.11   74 |   83.03   75 |   83.05   73 |   84.44   66  BIG 12
  75  Pittsburgh              =  83.07   10   2   61.21( 351)    0   0  |    0   0  |   83.92   68 |   82.35   83 |   80.71   90 |   73.99  142  ACC
  76  Murray State            =  83.06   10   4   68.63( 251)    0   0  |    0   2  |   83.09   75 |   82.94   77 |   83.09   71 |   80.01   93  MVC
  77  Davidson                =  83.01    6   9   80.04(  38)    0   2  |    0   6  |   82.95   77 |   83.06   74 |   83.12   70 |   75.45  126  A10
  78  Saint Joseph's          =  82.69    6   5   82.72(  16)    0   2  |    1   3  |   82.84   78 |   82.72   78 |   82.00   78 |   82.56   80  A10
  79  Abilene Christian       =  82.45    8   1   68.78( 246)    0   1  |    0   1  |   82.65   79 |   82.47   81 |   81.52   85 |   82.12   81  UAC
  80  Creighton               =  82.37    7   6   81.50(  25)    0   2  |    0   3  |   82.24   84 |   82.94   76 |   81.84   80 |   81.28   85  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
  81  Gonzaga                 =  82.33    7   6   77.44(  62)    0   0  |    0   3  |   82.17   85 |   82.28   85 |   83.08   72 |   80.92   87  PAC-12
  82  Illinois State          =  82.32    9   3   73.40( 131)    0   0  |    1   1  |   82.57   80 |   82.50   80 |   80.93   89 |   81.95   83  MVC
  83  Portland                =  82.31    7   5   74.84(  98)    0   0  |    0   4  |   82.47   81 |   82.34   84 |   81.57   83 |   77.36  107  WCC
  84  Pennsylvania            =  82.27    9   3   73.61( 127)    0   2  |    0   2  |   82.35   82 |   82.43   82 |   81.62   81 |   84.36   67  IVY
  85  Missouri                =  82.18   11   4   67.56( 283)    0   1  |    0   1  |   82.27   83 |   82.09   86 |   81.93   79 |   79.89   94  SEC
  86  Idaho                   =  82.06   10   1   66.94( 298)    0   0  |    0   0  |   82.04   86 |   82.62   79 |   81.10   88 |   83.29   74  BIG SKY
  87  Georgia Tech            =  81.54    7   7   79.24(  44)    0   2  |    0   6  |   81.61   87 |   81.49   87 |   81.32   86 |   79.30   97  ACC
  88  George Mason            =  81.43   11   4   74.76( 100)    0   1  |    0   2  |   81.42   88 |   81.38   88 |   81.61   82 |   84.57   63  A10
  89  Temple                  =  81.12    9   3   79.75(  43)    0   0  |    0   2  |   81.26   89 |   81.18   89 |   80.45   92 |   85.02   59  AMERICAN
  90  North Dakota State      =  80.81    4   7   80.76(  31)    0   0  |    0   2  |   80.74   90 |   80.78   90 |   81.18   87 |   77.48  106  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
  91  Cincinnati              =  80.42    9   5   74.31( 110)    0   2  |    0   2  |   80.33   92 |   80.03   93 |   81.57   84 |   80.49   89  BIG 12
  92  Missouri State          =  80.21    9   5   72.39( 150)    0   1  |    0   1  |   80.36   91 |   80.10   92 |   79.81   94 |   76.93  113  CUSA
  93  Tulsa                   =  80.00    9   3   64.60( 327)    1   0  |    1   0  |   79.70   95 |   80.33   91 |   80.69   91 |   76.86  115  AMERICAN
  94  Arkansas                =  79.87   11   1   67.98( 273)    0   0  |    0   0  |   80.29   93 |   79.01   97 |   79.66   95 |   83.19   75  SEC
  95  Houston                 =  79.51    9   5   71.25( 187)    0   3  |    0   4  |   79.76   94 |   79.45   96 |   78.54   99 |   78.44   99  BIG 12
  96  Santa Clara             =  79.39    8   4   77.85(  56)    0   1  |    0   3  |   79.42   96 |   79.75   94 |   78.63   97 |   84.56   64  WCC
  97  Stanford                =  79.38    6   8   84.20(  11)    0   2  |    0   5  |   79.11   98 |   79.74   95 |   79.86   93 |   83.09   77  ACC
  98  Georgetown              =  79.03    8   8   72.53( 143)    0   0  |    0   3  |   79.27   97 |   78.74   99 |   78.54  100 |   72.89  155  BIG EAST
  99  Fresno State            =  78.94   11   1   65.71( 319)    0   0  |    0   0  |   79.06   99 |   78.93   98 |   78.40  101 |   81.53   84  PAC-12
 100  Toledo                  =  78.46    7   4   73.69( 125)    0   1  |    0   2  |   78.51  100 |   78.44  102 |   78.28  103 |   77.27  109  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 101  Xavier                  =  78.32    8   5   76.15(  75)    0   0  |    0   1  |   78.36  102 |   78.69  100 |   77.51  109 |   77.30  108  BIG EAST
 102  Tulane                  =  78.27   10   2   60.92( 353)    0   0  |    0   1  |   78.50  101 |   78.65  101 |   76.57  117 |   77.97  101  AMERICAN
 103  Wake Forest             =  78.23    9   6   68.16( 266)    0   0  |    0   3  |   78.24  103 |   77.94  108 |   78.69   96 |   75.13  131  ACC
 104  Northwestern            =  78.11   10   5   73.96( 122)    0   0  |    1   1  |   78.14  105 |   77.94  107 |   78.28  102 |   80.05   92  BIG TEN
 105  Northern Colorado       =  78.10    6   5   79.13(  45)    0   2  |    0   3  |   78.11  106 |   78.21  104 |   77.86  106 |   78.13  100  BIG SKY
 106  Colorado State          =  78.06    9   5   66.65( 303)    0   0  |    0   2  |   77.97  108 |   77.98  106 |   78.60   98 |   76.00  121  PAC-12
 107  Army                    =  78.06    7   3   74.55( 106)    0   1  |    0   1  |   78.24  104 |   78.24  103 |   76.94  113 |   78.87   98  PATRIOT
 108  Marshall                =  77.96   10   3   70.56( 202)    0   2  |    0   2  |   77.99  107 |   78.03  105 |   77.67  108 |   83.57   71  SUN BELT
 109  Southern Indiana        =  77.83    4   7   81.65(  24)    0   2  |    0   3  |   77.95  109 |   77.44  112 |   78.00  105 |   74.42  138  OVC
 110  Middle Tennessee        =  77.72    9   5   77.77(  59)    0   1  |    1   1  |   77.67  110 |   77.76  109 |   77.84  107 |   81.06   86  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 111  San Diego State         =  77.58    8   6   71.72( 171)    0   0  |    0   1  |   77.47  113 |   77.58  111 |   78.08  104 |   77.10  110  PAC-12
 112  Marquette               =  77.52    7   8   76.69(  70)    0   2  |    0   5  |   77.53  112 |   77.68  110 |   77.17  110 |   75.92  122  BIG EAST
 113  San Francisco           =  77.34    9   3   72.62( 141)    0   0  |    0   1  |   77.59  111 |   77.03  113 |   76.86  114 |   79.67   95  WCC
 114  Massachusetts           =  77.04    7   6   73.53( 129)    0   2  |    0   2  |   77.15  114 |   76.96  114 |   76.75  115 |   76.63  117  MAC
 115  UTSA                    =  76.59    5   6   78.65(  49)    0   2  |    0   2  |   76.54  117 |   76.51  115 |   76.98  112 |   76.38  119  AMERICAN
 116  Texas State             =  76.58   14   0   60.81( 355)    0   0  |    0   0  |   76.84  115 |   76.47  116 |   75.63  123 |   80.39   91  PAC-12
 117  Loyola Marymount        =  76.29    9   4   70.41( 207)    0   0  |    0   1  |   76.51  118 |   76.43  117 |   75.06  129 |   77.08  111  WCC
 118  Liberty                 =  76.27    4   7   79.82(  42)    0   0  |    0   1  |   76.61  116 |   75.78  124 |   75.71  122 |   73.15  151  CUSA
 119  Purdue                  =  76.24    8   5   67.55( 284)    0   1  |    0   1  |   76.21  121 |   76.10  120 |   76.67  116 |   76.84  116  BIG TEN
 120  Ball State              =  76.23    4   8   80.79(  30)    0   3  |    0   3  |   76.12  122 |   76.00  121 |   77.13  111 |   75.39  127  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 121  UIC                     =  76.23   11   3   68.07( 270)    0   1  |    0   1  |   76.29  120 |   76.33  119 |   75.79  121 |   77.88  102  MVC
 122  California Baptist      =  75.93    8   4   72.18( 156)    0   0  |    0   1  |   76.02  124 |   76.34  118 |   74.81  130 |   77.62  104  BIG WEST
 123  Monmouth                =  75.87    8   3   67.85( 275)    0   1  |    0   1  |   76.31  119 |   75.85  122 |   74.04  143 |   75.32  128  CAA
 124  George Washington       =  75.73    7   6   70.83( 195)    0   0  |    0   1  |   75.78  127 |   75.69  126 |   75.56  125 |   72.54  158  A10
 125  UC Irvine               =  75.68    6   5   68.15( 267)    0   1  |    0   1  |   75.83  126 |   75.20  132 |   75.93  119 |   73.01  152  BIG WEST
 126  North Texas             =  75.67    6   4   70.57( 201)    0   2  |    0   2  |   75.54  132 |   75.64  128 |   76.31  118 |   76.87  114  AMERICAN
 127  Belmont                 =  75.67    4   9   82.27(  21)    0   3  |    0   5  |   75.66  128 |   75.74  125 |   75.56  126 |   74.65  135  MVC
 128  DePaul                  =  75.65   10   6   70.68( 198)    0   1  |    0   3  |   75.86  125 |   75.84  123 |   74.44  136 |   75.81  125  BIG EAST
 129  UC Santa Barbara        =  75.57    6   4   68.31( 262)    0   0  |    0   1  |   76.03  123 |   75.05  137 |   74.58  134 |   72.97  154  BIG WEST
 130  Pepperdine              =  75.53    7   5   71.43( 180)    0   0  |    0   1  |   75.63  129 |   75.08  135 |   75.91  120 |   74.55  136  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 131  Dayton                  =  75.49    8   4   70.60( 199)    0   0  |    0   1  |   75.48  134 |   75.48  129 |   75.59  124 |   75.88  124  A10
 132  Grand Canyon            =  75.30    8   4   70.90( 193)    0   0  |    1   0  |   75.58  131 |   75.13  134 |   74.42  137 |   77.50  105  MOUNTAIN WEST
 133  Memphis                 =  75.30    8   3   75.16(  92)    0   1  |    1   2  |   75.45  135 |   75.66  127 |   74.00  144 |   80.42   90  AMERICAN
 134  Washington State        =  75.29    5  10   80.12(  37)    0   1  |    0   4  |   75.62  130 |   75.07  136 |   74.26  139 |   71.30  168  PAC-12
 135  Eastern Washington      =  75.24    7   4   70.88( 194)    0   0  |    0   1  |   75.38  136 |   75.22  131 |   74.70  132 |   73.42  148  BIG SKY
 136  Florida Gulf Coast      =  75.18    6   7   77.56(  61)    0   2  |    0   3  |   75.54  133 |   74.87  139 |   74.20  141 |   73.89  144  ATLANTIC SUN
 137  Lehigh                  =  75.11    5   6   77.80(  57)    0   2  |    0   3  |   75.28  137 |   75.13  133 |   74.33  138 |   73.44  147  PATRIOT
 138  UC San Diego            =  75.09    6   4   70.54( 204)    0   1  |    0   1  |   75.08  138 |   75.44  130 |   74.52  135 |   75.20  129  BIG WEST
 139  UCF                     =  75.01   11   4   65.48( 322)    0   0  |    0   1  |   74.93  139 |   74.98  138 |   75.42  128 |   77.06  112  BIG 12
 140  Texas A&M               =  74.83   10   4   63.59( 334)    0   1  |    0   2  |   74.70  142 |   74.79  142 |   75.44  127 |   77.84  103  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 141  Southern Miss           =  74.82    8   5   68.81( 245)    0   0  |    0   1  |   74.87  140 |   74.85  140 |   74.60  133 |   73.35  149  SUN BELT
 142  Stony Brook             =  74.70    7   3   72.15( 159)    0   0  |    0   2  |   74.82  141 |   74.82  141 |   73.99  145 |   75.19  130  CAA
 143  Jacksonville            =  74.49    2   5   82.50(  18)    0   0  |    0   2  |   74.55  143 |   74.51  144 |   74.19  142 |   72.01  161  ATLANTIC SUN
 144  SMU                     =  74.40   10   6   68.83( 244)    0   0  |    1   0  |   74.54  144 |   74.53  143 |   73.56  146 |   74.00  141  ACC
 145  Boston College          =  74.21    8   6   72.49( 146)    0   0  |    1   3  |   74.47  145 |   73.29  147 |   74.80  131 |   74.26  139  ACC
 146  Chattanooga             =  73.67    9   3   66.38( 310)    0   0  |    1   0  |   73.72  146 |   73.24  148 |   74.22  140 |   74.71  134  SOCON
 147  New Mexico State        =  73.60    9   4   67.78( 278)    0   0  |    0   0  |   73.70  147 |   73.59  146 |   73.24  148 |   71.13  170  CUSA
 148  Youngstown State        =  73.51    4   6   74.28( 111)    0   1  |    0   2  |   73.60  149 |   73.66  145 |   72.88  154 |   70.91  172  HORIZON
 149  Elon                    =  73.40    6   5   69.86( 227)    0   1  |    0   2  |   73.63  148 |   73.20  150 |   72.75  155 |   70.54  177  CAA
 150  Ohio                    =  73.17    5   4   74.69( 101)    0   0  |    0   0  |   73.11  151 |   73.23  149 |   73.29  147 |   74.48  137  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 151  Binghamton              =  73.09    7   6   76.21(  73)    0   0  |    0   1  |   73.08  152 |   73.12  151 |   73.04  150 |   75.91  123  AM. EAST
 152  High Point              =  72.96    6   7   68.08( 268)    0   0  |    0   0  |   73.40  150 |   72.55  154 |   71.84  164 |   69.62  190  BIG SOUTH
 153  Towson                  =  72.72    6   4   72.46( 147)    0   2  |    0   2  |   72.88  154 |   72.90  152 |   71.71  166 |   72.64  157  CAA
 154  Sacramento State        =  72.59    6   4   67.26( 287)    0   0  |    0   0  |   72.92  153 |   72.11  158 |   72.08  159 |   70.57  176  BIG WEST
 155  UMBC                    =  72.53    6   6   68.07( 269)    0   1  |    0   1  |   72.66  155 |   72.53  156 |   71.94  162 |   68.69  199  AM. EAST
 156  Coastal Carolina        =  72.45    6   6   71.99( 161)    0   0  |    0   3  |   72.55  156 |   72.55  153 |   71.84  163 |   71.62  165  SUN BELT
 157  Central Arkansas        =  72.40    3   6   74.45( 107)    0   1  |    0   1  |   72.17  158 |   72.55  155 |   73.11  149 |   68.71  198  UAC
 158  Sam Houston             =  72.14    5   3   74.67( 102)    0   0  |    0   1  |   72.03  160 |   71.93  161 |   73.01  151 |   76.38  118  CUSA
 159  Drexel                  =  72.11    6   5   70.81( 196)    0   0  |    0   1  |   72.03  161 |   72.35  157 |   71.97  161 |   72.53  159  CAA
 160  New Mexico              =  72.03    3   7   76.11(  77)    0   0  |    0   1  |   71.99  164 |   71.95  159 |   72.33  157 |   70.73  175  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 161  VCU                     =  72.03    7   5   66.86( 301)    0   1  |    0   2  |   72.26  157 |   71.93  160 |   71.22  171 |   69.84  187  A10
 162  Furman                  =  71.97    7   5   66.24( 312)    0   0  |    0   0  |   72.08  159 |   71.59  168 |   72.16  158 |   68.33  207  SOCON
 163  Hawai'i                 =  71.94    2   9   80.14(  36)    0   0  |    0   3  |   71.78  166 |   71.75  164 |   72.95  152 |   70.25  180  MOUNTAIN WEST
 164  UC Davis                =  71.85    4   8   74.17( 114)    0   0  |    0   0  |   72.01  162 |   71.84  163 |   71.15  172 |   69.38  192  MOUNTAIN WEST
 165  Howard                  =  71.79    4  11   75.90(  79)    0   0  |    0   1  |   71.82  165 |   71.88  162 |   71.50  168 |   67.16  220  MEAC
 166  La Salle                =  71.71    5   6   76.18(  74)    0   0  |    0   1  |   71.71  168 |   71.65  167 |   71.81  165 |   74.76  133  A10
 167  Austin Peay             =  71.70    5   6   69.52( 234)    0   0  |    0   0  |   71.76  167 |   71.69  165 |   71.45  169 |   68.43  202  UAC
 168  St. Thomas              =  71.66    5   6   74.40( 108)    0   1  |    0   2  |   72.01  163 |   71.48  169 |   70.51  178 |   71.53  166  SUMMIT
 169  Northern Iowa           =  71.59    3   9   80.64(  33)    0   2  |    0   3  |   71.51  169 |   71.35  170 |   72.38  156 |   70.05  184  MVC
 170  South Dakota            =  71.49    5   6   67.60( 281)    0   0  |    0   0  |   71.49  170 |   71.66  166 |   71.15  173 |   68.64  201  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 171  Boise State             =  71.16    6   7   66.91( 300)    0   0  |    0   1  |   71.12  174 |   70.96  174 |   71.68  167 |   68.33  206  PAC-12
 172  Arkansas State          =  71.15    4   9   71.94( 166)    0   1  |    0   1  |   70.87  177 |   70.85  175 |   72.89  153 |   68.14  211  SUN BELT
 173  William & Mary          =  71.13    6   3   68.71( 249)    0   0  |    0   1  |   71.13  172 |   70.97  173 |   71.44  170 |   73.95  143  CAA
 174  Vermont                 =  71.07    7   4   68.49( 257)    0   0  |    0   2  |   70.95  176 |   70.81  176 |   72.07  160 |   76.14  120  AM. EAST
 175  Idaho State             =  71.04    6   6   70.95( 192)    0   0  |    0   1  |   71.11  175 |   71.04  172 |   70.70  176 |   71.09  171  BIG SKY
 176  Southern Utah           =  71.03    4   7   74.03( 118)    0   0  |    0   2  |   71.13  173 |   71.23  171 |   70.26  183 |   68.40  203  BIG SKY
 177  Duquesne                =  70.88   10   3   66.64( 304)    0   1  |    0   1  |   71.15  171 |   70.40  178 |   70.60  177 |   75.07  132  A10
 178  Holy Cross              =  70.81    5   7   75.04(  94)    0   0  |    0   1  |   70.84  178 |   70.72  177 |   70.87  175 |   70.80  173  PATRIOT
 179  Southern Illinois       =  70.32    9   4   65.82( 316)    0   0  |    0   1  |   70.28  180 |   70.38  179 |   70.36  182 |   71.20  169  MVC
 180  Radford                 =  70.14    5   6   78.56(  50)    0   1  |    0   3  |   70.26  181 |   70.17  182 |   69.60  188 |   73.61  145  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 181  App State               =  70.09    5   7   75.62(  85)    0   0  |    0   1  |   70.29  179 |   70.19  181 |   69.07  193 |   71.66  164  SUN BELT
 182  East Tennessee State    =  69.98    9   4   64.40( 329)    0   1  |    0   2  |   70.09  182 |   70.11  183 |   69.29  191 |   72.02  160  SOCON
 183  Providence              =  69.98    4  11   75.39(  87)    0   1  |    0   3  |   69.97  183 |   69.92  184 |   70.15  185 |   65.91  229  BIG EAST
 184  Saint Louis             =  69.94    7   8   70.34( 212)    0   0  |    0   0  |   69.87  184 |   70.25  180 |   69.64  187 |   68.72  197  A10
 185  Charleston              =  69.83    4   5   72.75( 137)    0   1  |    0   2  |   69.68  187 |   69.59  190 |   70.92  174 |   73.20  150  CAA
 186  Charlotte               =  69.80    4   7   71.79( 168)    0   0  |    0   0  |   69.69  186 |   69.73  186 |   70.43  180 |   68.73  196  AMERICAN
 187  Bradley                 =  69.80    7   7   72.63( 140)    0   0  |    0   2  |   69.78  185 |   69.88  185 |   69.70  186 |   72.99  153  MVC
 188  Eastern Kentucky        =  69.66    8   3   62.66( 341)    0   1  |    0   1  |   69.54  189 |   69.67  188 |   70.16  184 |   74.26  140  UAC
 189  Florida Atlantic        =  69.56    6   7   70.07( 220)    0   1  |    0   2  |   69.58  188 |   69.64  189 |   69.35  190 |   67.93  213  AMERICAN
 190  Navy                    =  69.46    5   7   77.77(  58)    0   1  |    0   3  |   69.39  190 |   69.57  191 |   69.53  189 |   73.57  146  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 191  Utah Valley             =  69.37    5   5   72.52( 144)    0   0  |    0   2  |   69.29  191 |   69.73  187 |   69.04  194 |   70.79  174  BIG WEST
 192  Penn State              =  69.21    2  11   82.44(  19)    0   2  |    0   4  |   69.02  193 |   68.99  193 |   70.41  181 |   69.09  193  BIG TEN
 193  Maine                   =  68.98    5   8   78.27(  52)    0   1  |    0   5  |   69.00  194 |   69.00  192 |   68.85  197 |   71.49  167  AM. EAST
 194  Iona                    =  68.89    8   5   67.04( 294)    0   1  |    0   1  |   68.88  195 |   68.93  195 |   68.81  199 |   68.86  195  METRO
 195  Fairleigh Dickinson     =  68.88    6   7   69.62( 231)    0   4  |    0   4  |   69.13  192 |   68.32  202 |   68.84  198 |   70.14  183  NEC
 196  Air Force               =  68.85    4   8   69.83( 228)    0   0  |    0   0  |   68.88  196 |   68.94  194 |   68.54  201 |   66.09  225  MOUNTAIN WEST
 197  Bowling Green           =  68.68    5   6   69.83( 229)    0   1  |    0   1  |   68.63  200 |   68.64  198 |   68.99  195 |   68.27  209  MAC
 198  Robert Morris           =  68.66    6   6   71.10( 190)    0   0  |    0   3  |   68.68  198 |   68.66  197 |   68.55  200 |   69.95  186  HORIZON
 199  San Diego               =  68.64    9   5   67.20( 289)    0   0  |    0   1  |   68.87  197 |   68.81  196 |   67.35  211 |   70.50  178  WCC
 200  Georgia Southern        =  68.60    3   9   67.03( 295)    0   0  |    0   0  |   68.38  203 |   68.09  203 |   70.47  179 |   64.61  248  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 201  Montana                 =  68.54    4   5   79.12(  46)    0   0  |    0   2  |   68.65  199 |   68.59  199 |   67.98  205 |   69.97  185  BIG SKY
 202  Pacific                 =  68.42    5   7   72.05( 160)    0   1  |    0   1  |   68.47  202 |   68.40  200 |   68.26  203 |   69.43  191  WCC
 203  Western Michigan        =  68.39    5   5   70.59( 200)    0   0  |    0   1  |   68.48  201 |   67.79  204 |   69.11  192 |   68.34  205  MAC
 204  East Texas A&M          =  68.25    4   7   72.42( 148)    0   1  |    0   1  |   68.33  204 |   68.35  201 |   67.75  207 |   64.08  257  SOUTHLAND
 205  Old Dominion            =  67.40    4   7   74.84(  97)    0   1  |    0   3  |   67.20  207 |   67.74  205 |   67.60  209 |   71.83  162  SUN BELT
 206  Brown                   =  67.39    6   7   67.31( 286)    0   1  |    0   1  |   67.10  209 |   67.21  209 |   68.96  196 |   67.39  218  IVY
 207  UNC Wilmington          =  67.23    6   2   59.27( 360)    0   0  |    0   0  |   67.36  205 |   67.53  206 |   66.09  228 |   65.13  241  CAA
 208  Florida International   =  67.21    5   5   62.07( 345)    0   0  |    0   1  |   67.01  210 |   67.02  210 |   68.43  202 |   65.24  237  CUSA
 209  Western Kentucky        =  67.20    4   6   69.66( 230)    0   1  |    0   1  |   67.35  206 |   67.32  207 |   66.39  223 |   64.71  246  CUSA
 210  Delaware                =  67.16    4   7   72.99( 135)    0   0  |    0   3  |   67.11  208 |   67.28  208 |   67.19  213 |   63.87  259  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 211  Troy                    =  67.12    5   7   69.90( 225)    0   1  |    0   2  |   66.96  211 |   67.02  211 |   68.00  204 |   70.24  181  SUN BELT
 212  Longwood                =  66.95    4   6   72.58( 142)    0   0  |    0   0  |   66.95  212 |   66.96  213 |   66.92  216 |   68.69  200  BIG SOUTH
 213  Stephen F. Austin       =  66.83    4   5   71.70( 172)    0   0  |    0   0  |   66.72  213 |   66.48  219 |   67.95  206 |   69.62  189  SOUTHLAND
 214  Eastern Michigan        =  66.64    2   9   74.64( 104)    0   1  |    0   3  |   66.62  214 |   66.55  218 |   66.88  217 |   63.09  269  MAC
 215  Drake                   =  66.63    6   8   68.78( 247)    0   1  |    0   1  |   66.45  215 |   66.97  212 |   66.78  219 |   66.57  223  MVC
 216  Bryant                  =  66.55    8   3   59.98( 358)    0   0  |    0   0  |   66.42  216 |   66.87  214 |   66.49  222 |   68.91  194  AM. EAST
 217  Akron                   =  66.33    5   7   75.08(  93)    0   2  |    0   3  |   66.41  217 |   66.41  221 |   65.81  232 |   67.81  215  MAC
 218  Detroit Mercy           =  66.31    6   7   67.57( 282)    0   3  |    0   3  |   66.38  220 |   66.43  220 |   65.78  233 |   63.63  263  HORIZON
 219  North Florida           =  66.29    5   7   72.15( 158)    0   0  |    0   0  |   66.39  219 |   66.81  216 |   64.93  244 |   66.19  224  ATLANTIC SUN
 220  Purdue Fort Wayne       =  66.28    5   7   66.64( 305)    0   0  |    0   0  |   66.14  222 |   66.19  224 |   67.01  215 |   65.92  227  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 221  Loyola Chicago          =  66.23    5   9   74.02( 119)    0   0  |    0   1  |   66.06  225 |   66.07  226 |   67.26  212 |   68.32  208  A10
 222  Tarleton State          =  66.22    4   4   70.16( 217)    0   2  |    0   2  |   66.10  223 |   66.25  223 |   66.62  221 |   68.38  204  UAC
 223  Lamar                   =  66.02    4   7   69.47( 235)    0   0  |    0   0  |   65.87  226 |   65.81  228 |   67.06  214 |   65.20  238  SOUTHLAND
 224  Kansas City             =  66.02    4   9   74.80(  99)    0   2  |    0   2  |   66.07  224 |   65.85  227 |   66.12  227 |   64.29  254  SUMMIT
 225  Seattle U               =  65.98    5   6   66.92( 299)    0   1  |    0   1  |   65.86  227 |   66.70  217 |   65.16  242 |   61.54  283  WCC
 226  UT Arlington            =  65.96    4   6   68.19( 264)    0   1  |    0   1  |   66.39  218 |   65.13  232 |   65.68  234 |   65.18  239  UAC
 227  Samford                 =  65.95    4   7   75.87(  80)    0   0  |    0   3  |   66.16  221 |   64.68  237 |   67.43  210 |   66.08  226  SOCON
 228  Western Illinois        =  65.86    5   5   68.41( 260)    0   2  |    0   2  |   65.24  233 |   66.84  215 |   66.68  220 |   71.79  163  OVC
 229  McNeese                 =  65.84    4   8   70.37( 208)    0   1  |    0   1  |   65.56  231 |   65.51  231 |   67.68  208 |   67.50  216  SOUTHLAND
 230  St. Bonaventure         =  65.84    8   4   64.15( 332)    0   0  |    0   0  |   65.81  229 |   65.81  229 |   66.04  229 |   69.76  188  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 231  UAB                     =  65.83    5   6   64.93( 323)    0   0  |    0   1  |   65.66  230 |   66.16  225 |   65.97  230 |   65.91  228  AMERICAN
 232  Yale                    =  65.80    7   4   62.60( 342)    0   0  |    0   0  |   65.82  228 |   65.57  230 |   66.13  226 |   65.90  230  IVY
 233  Southern                =  65.76    0  12   98.87(   2)    0   7  |    0   8  |   65.42  232 |   66.27  222 |   66.25  224 |   64.89  245  SWAC
 234  Weber State             =  65.07    4   5   66.37( 311)    0   0  |    0   1  |   64.98  235 |   65.04  233 |   65.54  237 |   64.13  255  BIG SKY
 235  Lindenwood              =  65.00    2  11   71.40( 182)    0   1  |    0   1  |   64.60  238 |   64.96  235 |   66.79  218 |   62.31  274  OVC
 236  Hofstra                 =  64.99    5   4   65.98( 315)    0   0  |    0   0  |   64.95  236 |   65.02  234 |   65.13  243 |   67.91  214  CAA
 237  Oral Roberts            =  64.83    2  10   79.99(  39)    0   3  |    0   4  |   64.53  239 |   64.92  236 |   65.95  231 |   62.04  276  SUMMIT
 238  Wichita State           =  64.78    5   7   68.61( 253)    0   1  |    0   1  |   65.01  234 |   63.93  250 |   65.41  239 |   65.13  242  AMERICAN
 239  NJIT                    =  64.53    9   3   60.68( 356)    0   0  |    0   0  |   64.42  240 |   64.39  241 |   65.27  241 |   70.34  179  AM. EAST
 240  UAlbany                 =  64.49    9   5   64.48( 328)    0   1  |    0   2  |   64.29  244 |   64.36  242 |   65.59  236 |   72.69  156  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 241  Milwaukee               =  64.48    3  10   74.19( 113)    0   0  |    0   2  |   64.65  237 |   64.66  238 |   63.45  260 |   62.59  273  HORIZON
 242  West Georgia            =  64.47    7   4   60.28( 357)    0   0  |    0   1  |   64.30  243 |   63.96  249 |   66.15  225 |   67.25  219  UAC
 243  New Hampshire           =  64.46    7   5   61.78( 349)    0   0  |    0   0  |   64.41  241 |   64.52  239 |   64.56  245 |   63.86  260  AM. EAST
 244  Nevada                  =  64.41    3  10   71.31( 185)    0   0  |    0   0  |   64.31  242 |   64.20  245 |   65.27  240 |   63.69  262  MOUNTAIN WEST
 245  Bucknell                =  64.27    3   9   68.43( 259)    0   0  |    0   0  |   64.22  245 |   64.28  243 |   64.45  249 |   58.44  303  PATRIOT
 246  Cal State Fullerton     =  64.23    5   5   67.24( 288)    0   0  |    0   0  |   63.99  249 |   64.14  246 |   65.47  238 |   67.13  221  BIG WEST
 247  Incarnate Word          =  64.16    5   6   71.16( 189)    0   0  |    0   0  |   64.19  246 |   63.90  251 |   64.47  247 |   67.45  217  SOUTHLAND
 248  UL Monroe               =  64.15    2  10   75.44(  86)    0   1  |    0   3  |   63.75  251 |   64.26  244 |   65.63  235 |   63.26  267  SUN BELT
 249  UTEP                    =  64.09    7   5   67.11( 291)    0   0  |    0   0  |   64.17  247 |   64.02  247 |   63.87  254 |   68.04  212  MOUNTAIN WEST
 250  Oakland                 =  63.89    4   7   77.33(  65)    0   0  |    0   2  |   63.99  248 |   63.87  252 |   63.50  259 |   67.04  222  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 251  North Alabama           =  63.88    5   5   63.29( 336)    0   1  |    0   3  |   63.86  250 |   64.02  248 |   63.69  255 |   65.61  233  UAC
 252  Siena                   =  63.73    8   6   62.71( 340)    0   0  |    0   0  |   63.62  253 |   64.51  240 |   62.78  265 |   65.56  236  METRO
 253  North Carolina A&T      =  63.72    3   6   71.75( 170)    0   1  |    0   1  |   63.73  252 |   63.80  253 |   63.56  257 |   64.69  247  CAA
 254  San José State          =  63.49    6   6   70.18( 216)    0   2  |    0   3  |   63.53  254 |   63.55  255 |   63.22  262 |   65.74  232  MOUNTAIN WEST
 255  Nicholls                =  63.42    3   7   65.69( 320)    0   0  |    0   0  |   63.44  255 |   63.51  256 |   63.15  263 |   59.61  294  SOUTHLAND
 256  Tennessee Tech          =  63.40    5   6   64.29( 330)    0   0  |    0   1  |   63.21  257 |   63.35  258 |   64.30  250 |   64.90  244  SOCON
 257  Louisiana               =  63.34    5   8   68.50( 256)    0   0  |    0   0  |   63.37  256 |   63.65  254 |   62.65  268 |   61.88  278  SUN BELT
 258  UT Rio Grande Valley    =  63.22    2  11   76.96(  69)    0   1  |    0   2  |   63.10  258 |   63.13  259 |   63.92  252 |   61.31  286  SOUTHLAND
 259  Cleveland State         =  63.20    6   7   64.62( 326)    0   0  |    0   0  |   63.06  259 |   63.40  257 |   63.41  261 |   65.09  243  HORIZON
 260  Denver                  =  63.06    4   8   72.41( 149)    0   1  |    0   2  |   62.88  261 |   62.73  264 |   64.46  248 |   64.37  252  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 261  IU Indianapolis         =  63.05    3   9   71.39( 183)    0   0  |    0   0  |   62.94  260 |   62.96  261 |   63.65  256 |   61.79  280  HORIZON
 262  East Carolina           =  62.98    5   7   63.24( 338)    0   0  |    0   1  |   62.60  264 |   63.00  260 |   64.55  246 |   64.37  251  AMERICAN
 263  Western Carolina        =  62.75    8   3   58.31( 363)    0   0  |    0   1  |   62.82  262 |   62.88  262 |   62.20  271 |   64.35  253  SOCON
 264  Fordham                 =  62.71    6   6   59.17( 361)    0   1  |    0   1  |   62.56  266 |   62.44  267 |   63.88  253 |   62.08  275  A10
 265  Sacred Heart            =  62.61    3   9   67.40( 285)    0   0  |    0   1  |   62.68  263 |   62.66  265 |   62.23  270 |   55.82  323  METRO
 266  Indiana State           =  62.53    6   8   68.64( 250)    0   0  |    0   1  |   62.58  265 |   62.88  263 |   61.66  278 |   62.80  271  MVC
 267  Dartmouth               =  62.32    5   6   64.29( 331)    0   0  |    0   2  |   62.37  267 |   62.50  266 |   61.72  277 |   61.38  284  IVY
 268  SIU Edwardsville        =  62.30    5   6   68.56( 255)    0   1  |    0   1  |   62.27  268 |   62.12  268 |   62.76  266 |   65.60  234  OVC
 269  Norfolk State           =  62.07    4   8   79.96(  40)    0   2  |    0   3  |   61.89  272 |   62.10  269 |   62.80  264 |   70.20  182  MEAC
 270  Quinnipiac              =  62.07    3   9   67.60( 280)    0   0  |    0   1  |   61.99  269 |   61.20  279 |   64.04  251 |   63.44  265  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 271  Alabama A&M             =  62.05    2   7   83.66(  14)    0   2  |    0   4  |   61.77  274 |   61.92  270 |   63.51  258 |   64.38  250  SWAC
 272  Mercyhurst              =  61.95    3  10   68.89( 241)    0   2  |    0   2  |   61.94  270 |   61.88  271 |   62.09  274 |   56.32  319  NEC
 273  Cal State Northridge    =  61.91    3   5   70.06( 221)    0   0  |    0   0  |   61.90  271 |   61.86  272 |   62.10  273 |   64.09  256  BIG WEST
 274  South Carolina Upstate  =  61.83    7   4   61.76( 350)    0   0  |    0   1  |   61.86  273 |   61.75  274 |   61.86  276 |   64.52  249  BIG SOUTH
 275  UNC Greensboro          =  61.68    4   5   67.07( 293)    0   0  |    0   2  |   61.51  275 |   61.56  275 |   62.67  267 |   63.48  264  SOCON
 276  Little Rock             =  61.43    2   9   76.13(  76)    0   2  |    0   2  |   61.16  277 |   61.79  273 |   61.95  275 |   63.38  266  UAC
 277  Wofford                 =  61.21    5   6   69.37( 237)    0   1  |    0   2  |   60.99  280 |   61.19  280 |   62.19  272 |   65.58  235  SOCON
 278  Utah State              =  61.15    2  12   75.16(  91)    0   2  |    0   4  |   61.11  279 |   61.28  277 |   61.06  280 |   58.92  299  PAC-12
 279  Bethune-Cookman         =  61.12    5   6   65.71( 318)    0   0  |    0   2  |   61.15  278 |   61.35  276 |   60.54  283 |   59.22  297  SWAC
 280  Northern Arizona        =  61.12    2   8   80.39(  35)    0   1  |    0   3  |   61.22  276 |   61.11  281 |   60.71  281 |   65.14  240  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 281  Canisius                =  60.72    6   8   67.07( 292)    0   1  |    0   1  |   60.88  281 |   60.76  283 |   59.93  290 |   61.62  282  METRO
 282  Jacksonville State      =  60.47    2   7   65.80( 317)    0   0  |    0   0  |   60.13  286 |   60.78  282 |   61.30  279 |   60.11  292  CUSA
 283  Wyoming                 =  60.31    3   9   76.43(  71)    0   0  |    0   0  |   60.26  282 |   60.35  286 |   60.46  284 |   65.86  231  MOUNTAIN WEST
 284  Central Michigan        =  60.27    2   9   80.68(  32)    0   3  |    0   4  |   60.07  287 |   59.66  291 |   62.26  269 |   68.18  210  MAC
 285  Kent State              =  60.22    1  10   71.58( 175)    0   1  |    0   2  |   60.02  289 |   60.49  284 |   60.61  282 |   62.02  277  MAC
 286  Stetson                 =  60.17    2  11   74.01( 120)    0   1  |    0   3  |   60.19  284 |   60.01  288 |   60.38  286 |   59.99  293  ATLANTIC SUN
 287  Marist                  =  60.16    3  10   66.77( 302)    0   0  |    0   0  |   60.25  283 |   60.16  287 |   59.78  291 |   57.84  308  METRO
 288  Loyola Maryland         =  60.11    3   7   68.41( 261)    0   0  |    0   0  |   60.18  285 |   60.40  285 |   59.30  297 |   61.24  287  PATRIOT
 289  Wright State            =  59.97    1  10   72.16( 157)    0   2  |    0   3  |   60.07  288 |   59.56  292 |   60.31  287 |   56.13  321  HORIZON
 290  Winthrop                =  59.76    3   9   69.39( 236)    0   1  |    0   1  |   59.64  291 |   59.87  289 |   60.03  289 |   57.93  307  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 291  Hampton                 =  59.75    2   7   67.69( 279)    0   0  |    0   0  |   59.31  294 |   61.21  278 |   58.96  303 |   56.35  318  CAA
 292  Eastern Illinois        =  59.64    2  13   78.30(  51)    0   1  |    0   2  |   59.76  290 |   59.49  293 |   59.40  295 |   57.57  312  OVC
 293  Valparaiso              =  59.63    1  12   73.40( 130)    0   0  |    0   2  |   59.62  292 |   59.67  290 |   59.59  292 |   51.39  346  MVC
 294  Southeast Missouri Stat =  59.40    3  11   76.26(  72)    0   2  |    0   2  |   59.41  293 |   58.82  298 |   60.45  285 |   63.24  268  OVC
 295  Northeastern            =  59.10    4   6   62.06( 346)    0   0  |    0   0  |   59.13  295 |   59.39  294 |   58.45  306 |   58.62  301  CAA
 296  Arkansas-Pine Bluff     =  58.97    2  10   75.82(  83)    0   0  |    0   1  |   58.95  296 |   58.97  295 |   59.05  301 |   57.37  314  SWAC
 297  Cornell                 =  58.84    5   7   63.27( 337)    0   1  |    0   1  |   58.75  298 |   58.87  296 |   59.14  300 |   61.12  290  IVY
 298  Georgia State           =  58.71    1  11   71.32( 184)    0   2  |    0   2  |   58.49  299 |   58.42  304 |   60.19  288 |   58.66  300  SUN BELT
 299  Rider                   =  58.70    5   6   60.89( 354)    0   0  |    0   0  |   58.78  297 |   58.32  306 |   59.04  302 |   58.20  305  METRO
 300  Northwestern State      =  58.63    3   9   73.07( 134)    0   3  |    0   3  |   58.49  300 |   58.70  300 |   59.14  299 |   61.62  281  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 301  Lipscomb                =  58.59    1  10   73.56( 128)    0   1  |    0   2  |   58.45  301 |   58.47  302 |   59.38  296 |   55.86  322  ATLANTIC SUN
 302  South Alabama           =  58.56    3  10   72.20( 153)    0   1  |    0   1  |   58.26  302 |   58.86  297 |   59.28  298 |   63.98  258  SUN BELT
 303  Northern Kentucky       =  58.44    2  11   77.63(  60)    0   3  |    0   4  |   58.12  306 |   58.62  301 |   59.45  293 |   62.61  272  HORIZON
 304  Saint Mary's            =  58.38    1  11   72.66( 139)    0   0  |    0   0  |   58.19  304 |   58.25  307 |   59.45  294 |   60.87  291  WCC
 305  Cal State Bakersfield   =  58.17    1  10   71.28( 186)    0   2  |    0   3  |   58.26  303 |   58.11  308 |   57.95  309 |   54.72  330  BIG WEST
 306  Northern Illinois       =  58.17    3  10   66.55( 307)    0   1  |    0   1  |   58.17  305 |   58.42  303 |   57.71  310 |   58.26  304  HORIZON
 307  Buffalo                 =  58.11    4   8   68.59( 254)    0   0  |    0   1  |   58.07  307 |   58.72  299 |   57.19  311 |   61.32  285  MAC
 308  Campbell                =  58.04    2  12   70.53( 205)    0   0  |    0   2  |   57.93  308 |   57.83  310 |   58.94  304 |   59.28  296  CAA
 309  American University     =  57.90    1   9   70.70( 197)    0   0  |    0   1  |   57.84  309 |   57.95  309 |   58.07  308 |   53.48  336  PATRIOT
 310  UC Riverside            =  57.60    0   9   73.75( 124)    0   0  |    0   0  |   57.55  312 |   57.31  315 |   58.38  307 |   57.49  313  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 311  Maryland Eastern Shore  =  57.52    1  11   82.71(  17)    0   0  |    0   2  |   57.18  313 |   57.64  312 |   58.72  305 |   61.81  279  MEAC
 312  Morehead State          =  57.52    0  12   71.50( 178)    0   3  |    0   3  |   57.55  311 |   57.70  311 |   57.01  313 |   53.78  333  OVC
 313  Jackson State           =  57.42    1   8   74.90(  96)    0   0  |    0   1  |   57.61  310 |   57.38  313 |   56.69  316 |   57.12  315  SWAC
 314  Mercer                  =  57.14    7   4   58.58( 362)    0   0  |    0   1  |   57.09  314 |   57.31  314 |   57.01  312 |   63.86  261  SOCON
 315  Omaha                   =  56.86    5   9   71.42( 181)    0   1  |    0   2  |   56.73  316 |   58.40  305 |   54.55  327 |   61.21  289  SUMMIT
 316  Portland State          =  56.66    0  12   75.78(  84)    0   1  |    0   1  |   56.86  315 |   56.79  316 |   55.55  321 |   52.84  339  BIG SKY
 317  Coppin State            =  56.15    2  13   77.29(  66)    0   2  |    0   3  |   56.26  317 |   56.13  318 |   55.68  320 |   59.01  298  MEAC
 318  Tennessee State         =  56.14    4   9   73.84( 123)    0   3  |    0   4  |   56.16  318 |   56.05  319 |   56.22  319 |   61.22  288  OVC
 319  Alabama State           =  56.04    1   8   71.24( 188)    0   0  |    0   1  |   55.89  320 |   55.89  320 |   56.94  314 |   55.74  326  SWAC
 320  UMass Lowell            =  55.89    6   7   59.29( 359)    0   0  |    0   0  |   55.64  321 |   56.27  317 |   56.22  318 |   56.22  320  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 321  Long Island University  =  55.82    2   9   69.59( 232)    0   0  |    0   0  |   55.92  319 |   55.78  321 |   55.46  322 |   55.75  325  NEC
 322  Boston University       =  55.74    2  10   62.47( 344)    0   0  |    0   0  |   55.62  322 |   55.62  323 |   56.48  317 |   53.13  338  PATRIOT
 323  Kennesaw State          =  55.64    2   8   67.79( 277)    0   0  |    0   0  |   55.36  323 |   55.65  322 |   56.82  315 |   59.49  295  CUSA
 324  New Haven               =  55.23    2   9   66.63( 306)    0   1  |    0   3  |   55.29  324 |   55.40  324 |   54.62  326 |   51.46  345  NEC
 325  Grambling               =  54.93    1  11   81.38(  26)    0   2  |    0   3  |   55.16  325 |   54.78  327 |   54.22  329 |   57.66  310  SWAC
 326  Queens University       =  54.80    4   7   63.04( 339)    0   1  |    0   2  |   54.63  327 |   55.08  325 |   55.03  324 |   58.08  306  ATLANTIC SUN
 327  Utah Tech               =  54.66    2   8   69.01( 240)    0   0  |    0   0  |   54.63  326 |   54.54  329 |   55.03  325 |   58.48  302  BIG SKY
 328  Houston Christian       =  54.64    2  10   72.73( 138)    0   0  |    0   2  |   54.50  328 |   54.55  328 |   55.38  323 |   55.15  327  SOUTHLAND
 329  Cal Poly                =  54.20    2   6   72.20( 154)    0   2  |    0   2  |   54.27  329 |   54.13  331 |   54.01  331 |   57.80  309  BIG WEST
 330  UT Martin               =  54.06    3  10   74.90(  95)    0   0  |    0   3  |   53.69  333 |   55.07  326 |   53.76  332 |   62.99  270  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 331  SE Louisiana            =  54.00    3   9   70.99( 191)    0   3  |    0   3  |   53.92  330 |   54.15  330 |   54.03  330 |   55.76  324  SOUTHLAND
 332  North Dakota            =  53.79    2   6   68.16( 265)    0   1  |    0   1  |   53.69  334 |   53.80  333 |   54.23  328 |   56.86  316  SUMMIT
 333  Manhattan               =  53.76    3   8   62.52( 343)    0   0  |    0   1  |   53.71  332 |   54.04  332 |   53.44  335 |   56.69  317  METRO
 334  Lafayette               =  53.53    1   9   64.92( 324)    0   0  |    0   2  |   53.79  331 |   52.89  335 |   53.61  334 |   51.79  344  PATRIOT
 335  Saint Peter's           =  53.11    1   9   73.11( 133)    0   0  |    0   1  |   52.96  335 |   53.43  334 |   53.12  336 |   50.96  351  METRO
 336  Le Moyne                =  52.69    3  10   70.30( 214)    0   2  |    0   3  |   52.67  336 |   52.23  337 |   53.64  333 |   52.76  340  NEC
 337  Texas A&M-Corpus Christ =  52.39    2   8   70.36( 210)    0   1  |    0   1  |   52.31  337 |   52.81  336 |   51.93  340 |   53.53  335  SOUTHLAND
 338  Stonehill               =  52.06    1  11   71.98( 162)    0   2  |    0   2  |   52.14  338 |   51.60  340 |   52.60  337 |   51.92  343  NEC
 339  Long Beach State        =  51.88    0  10   74.55( 105)    0   0  |    0   1  |   51.85  339 |   51.90  338 |   51.94  339 |   52.29  341  BIG WEST
 340  Merrimack               =  51.55    0  12   70.56( 203)    0   0  |    0   1  |   51.38  340 |   51.45  341 |   52.50  338 |   53.33  337  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 341  Evansville              =  51.49    1  13   68.88( 242)    0   2  |    0   2  |   51.31  341 |   51.70  339 |   51.87  341 |   53.71  334  MVC
 342  Florida A&M             =  49.71    0   9   71.95( 165)    0   0  |    0   1  |   49.57  344 |   49.96  342 |   49.89  347 |   47.13  357  SWAC
 343  West Florida            =  49.67    2   9   63.44( 335)    0   0  |    0   0  |   49.62  343 |   49.65  343 |   49.89  345 |   51.03  350  ATLANTIC SUN
 344  Morgan State            =  49.61    0  14   82.35(  20)    0   3  |    0   4  |   49.71  342 |   49.22  346 |   49.89  346 |   47.29  356  MEAC
 345  Colgate                 =  49.60    2   7   61.82( 348)    0   0  |    0   0  |   49.42  345 |   49.45  344 |   50.64  342 |   54.25  331  PATRIOT
 346  UNC Asheville           =  49.33    2   9   66.50( 308)    0   0  |    0   1  |   49.23  346 |   49.38  345 |   49.69  348 |   55.00  328  BIG SOUTH
 347  South Carolina State    =  49.16    6   9   61.06( 352)    0   0  |    0   1  |   49.16  347 |   48.71  348 |   49.99  344 |   54.20  332  MEAC
 348  Mount St. Mary's        =  48.91    3  10   69.91( 224)    0   2  |    0   3  |   48.66  348 |   48.72  347 |   50.32  343 |   57.62  311  METRO
 349  Gardner-Webb            =  48.32    0  12   65.58( 321)    0   1  |    0   2  |   48.17  349 |   48.58  349 |   48.52  350 |   47.49  355  BIG SOUTH
 350  North Carolina Central  =  48.08    1  14   71.58( 174)    0   2  |    0   3  |   47.70  350 |   48.56  350 |   48.81  349 |   51.38  347  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 351  Central Connecticut     =  47.02    3  11   66.08( 314)    0   0  |    0   1  |   47.39  351 |   46.46  353 |   46.50  352 |   51.09  349  NEC
 352  Alcorn State            =  47.00    0   7   84.09(  12)    0   0  |    0   3  |   46.74  353 |   47.08  351 |   47.94  351 |   54.88  329  SWAC
 353  Presbyterian            =  46.80    0  10   68.83( 243)    0   0  |    0   0  |   46.93  352 |   46.94  352 |   45.96  355 |   40.80  362  BIG SOUTH
 354  Bellarmine              =  45.87    0  11   75.82(  82)    0   2  |    0   2  |   45.85  354 |   45.75  356 |   46.20  354 |   39.49  363  ATLANTIC SUN
 355  Delaware State          =  45.62    1  11   73.68( 126)    0   0  |    0   1  |   45.30  355 |   46.34  354 |   45.66  356 |   51.97  342  MEAC
 356  Texas Southern          =  45.59    0  13   82.14(  22)    0   3  |    0   3  |   45.26  356 |   45.92  355 |   46.41  353 |   49.51  352  SWAC
 357  Chicago State           =  44.39    1  12   71.51( 177)    0   1  |    0   1  |   44.06  358 |   44.50  358 |   45.62  357 |   48.64  353  NEC
 358  Charleston Southern     =  44.38    1  13   69.88( 226)    0   0  |    0   0  |   44.13  357 |   44.58  357 |   45.10  358 |   51.21  348  BIG SOUTH
 359  Prairie View A&M        =  42.82    0   7   79.89(  41)    0   1  |    0   1  |   42.72  359 |   42.62  360 |   43.66  359 |   43.41  359  SWAC
 360  LSU New Orleans         =  42.02    0  13   68.61( 252)    0   0  |    0   1  |   41.38  360 |   42.66  359 |   43.58  360 |   43.13  360  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 23
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.58]       [  3.01]
 361  Niagara                 =  41.44    1  11   64.04( 333)    0   1  |    0   1  |   41.19  361 |   41.71  361 |   42.03  361 |   44.37  358  METRO
 362  Mississippi Valley Stat =  38.24    0  13   66.95( 297)    0   0  |    0   0  |   37.53  362 |   39.29  362 |   39.27  363 |   41.93  361  SWAC
 363  Wagner                  =  38.12    0  10   74.26( 112)    0   0  |    0   3  |   37.46  363 |   38.76  363 |   39.75  362 |   48.40  354  NEC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.56     16   South Carolina
   2  BIG TEN                     96.80     18   Michigan
   3  ACC                         90.03     18   Duke
   4  BIG 12                      88.98     16   TCU
   5  BIG EAST                    84.61     11   UConn
   6  PAC-12                      76.02      9   Oregon State
   7  IVY                         75.19      8   Columbia
   8  A10                         75.03     14   Rhode Island
   9  AMERICAN                    74.50     13   South Florida
  10  WCC                         71.53     10   Portland
  11  SUN BELT                    70.40     14   James Madison
  12  BIG SKY                     70.36     11   Montana State
  13  MVC                         69.93     11   Murray State
  14  MAC                         69.79     12   Miami (OH)
  15  CUSA                        69.76     10   Missouri State
  16  MOUNTAIN WEST               69.57     10   UNLV
  17  SUMMIT                      69.02      8   South Dakota State
  18  UAC                         68.68      9   Abilene Christian
  19  CAA                         67.89     13   Monmouth
  20  AM. EAST                    66.84      9   Binghamton
  21  HORIZON                     66.29     12   Green Bay
  22  BIG WEST                    66.02     12   California Baptist
  23  SOCON                       65.30      9   Chattanooga
  24  PATRIOT                     63.46     10   Army
  25  OVC                         61.97      9   Southern Indiana
  26  ATLANTIC SUN                60.63      8   Florida Gulf Coast
  27  SOUTHLAND                   59.95     12   East Texas A&M
  28  METRO                       59.64     13   Fairfield
  29  BIG SOUTH                   57.83      9   High Point
  30  MEAC                        55.00      8   Howard
  31  SWAC                        53.30     12   Southern
  32  NEC                         52.91      9   Fairleigh Dickinson
```
