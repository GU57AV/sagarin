# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-20. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 20 Sunday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.55 = 8.6 points. The chance of winning is about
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
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
   1  South Carolina          = 122.29   15   0   92.01(   4)    7   0  |    9   0  |  122.33    1 |  122.25    1 |  122.22    1 |  121.57    1  SEC
   2  Michigan                = 121.78   11   0   80.65(  38)    3   0  |    5   0  |  122.04    2 |  121.41    2 |  121.35    2 |  112.55    4  BIG TEN
   3  LSU                     = 121.07   14   0   68.42( 259)    1   0  |    3   0  |  121.46    3 |  120.84    3 |  119.82    3 |  117.77    3  SEC
   4  Texas                   = 115.71   15   0   77.66(  59)    5   0  |    5   0  |  115.53    4 |  116.17    4 |  115.61    4 |  119.19    2  SEC
   5  UConn                   = 114.54    9   5  102.62(   1)    5   5  |    5   5  |  114.67    5 |  114.64    5 |  113.76    5 |  109.89    5  BIG EAST
   6  USC                     = 112.27   13   1   86.05(   6)    4   1  |    5   1  |  112.66    6 |  112.25    6 |  110.63    6 |  106.55    7  BIG TEN
   7  Duke                    = 107.24    7   5   93.79(   3)    1   4  |    2   5  |  107.33    7 |  107.35    7 |  106.67    8 |  101.76   14  ACC
   8  UCLA                    = 106.49   10   3   86.78(   5)    1   3  |    4   3  |  106.48    9 |  106.39    8 |  106.73    7 |  109.29    6  BIG TEN
   9  Notre Dame              = 106.16   11   2   85.07(  10)    2   2  |    3   2  |  106.51    8 |  106.19    9 |  104.58   11 |  105.00    9  ACC
  10  Louisville              = 105.73   14   2   71.64( 176)    1   2  |    3   2  |  105.78   10 |  105.69   11 |  105.59    9 |  104.01   10  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
  11  Kentucky                = 105.56   13   0   70.26( 204)    1   0  |    4   0  |  105.62   11 |  105.86   10 |  104.80   10 |  105.63    8  SEC
  12  Oklahoma                = 104.56   11   2   72.16( 160)    1   1  |    4   1  |  104.58   13 |  104.85   12 |  103.89   13 |  101.45   15  SEC
  13  Tennessee               = 104.39   12   3   73.45( 132)    1   2  |    1   3  |  104.65   12 |  103.92   14 |  104.16   12 |   96.82   27  SEC
  14  Maryland                = 103.86   10   3   75.31(  94)    0   3  |    1   3  |  103.89   14 |  104.30   13 |  102.86   14 |   99.44   20  BIG TEN
  15  Iowa                    = 103.12   12   1   76.75(  69)    2   1  |    4   1  |  103.30   15 |  103.09   15 |  102.43   16 |  103.52   11  BIG TEN
  16  Vanderbilt              = 102.98   11   2   69.10( 240)    0   2  |    0   2  |  103.00   16 |  103.09   16 |  102.67   15 |   98.81   21  SEC
  17  Illinois                = 102.52   12   0   66.18( 308)    0   0  |    1   0  |  102.87   17 |  102.55   17 |  100.95   19 |   97.04   26  BIG TEN
  18  Nebraska                = 102.21   11   1   66.70( 299)    0   1  |    1   1  |  102.32   18 |  102.47   18 |  101.30   18 |   98.00   24  BIG TEN
  19  TCU                     = 101.64   14   1   69.79( 214)    0   1  |    1   1  |  101.87   19 |  101.85   19 |  100.25   21 |  102.39   12  BIG 12
  20  Ohio State              = 101.42   11   2   75.22(  96)    0   2  |    1   2  |  101.60   20 |  101.56   20 |  100.37   20 |  101.10   17  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
  21  Washington              = 101.03   12   1   71.50( 178)    1   1  |    1   1  |  101.30   21 |  100.25   21 |  101.35   17 |   97.44   25  BIG TEN
  22  Baylor                  =  99.81   11   2   68.00( 272)    0   2  |    0   2  |   99.94   22 |   99.81   22 |   99.27   24 |   92.52   33  BIG 12
  23  Minnesota               =  99.72   14   0   72.15( 161)    0   0  |    0   0  |   99.70   23 |   99.52   24 |  100.20   22 |  102.27   13  BIG TEN
  24  Oklahoma State          =  99.72   11   4   76.67(  72)    0   3  |    1   3  |   99.67   24 |   99.70   23 |   99.94   23 |   91.26   38  BIG 12
  25  Michigan State          =  98.52   12   1   67.98( 274)    0   0  |    0   1  |   98.57   25 |   98.51   25 |   98.29   25 |   98.68   22  BIG TEN
  26  North Carolina          =  98.07   11   3   81.09(  32)    0   3  |    2   3  |   97.95   26 |   98.39   26 |   98.04   26 |   99.76   19  ACC
  27  Virginia Tech           =  97.26   13   0   70.32( 202)    3   0  |    3   0  |   97.31   27 |   97.33   27 |   96.90   28 |  101.16   16  ACC
  28  West Virginia           =  97.21   12   1   77.41(  62)    0   1  |    1   1  |   97.16   28 |   97.12   28 |   97.61   27 |  101.02   18  BIG 12
  29  Ole Miss                =  95.65   11   1   67.07( 295)    0   1  |    1   1  |   95.69   29 |   95.15   31 |   96.38   29 |   98.56   23  SEC
  30  Mississippi State       =  95.38   12   1   72.64( 146)    0   1  |    2   1  |   95.39   30 |   95.53   29 |   95.04   31 |   94.95   28  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
  31  NC State                =  95.33   10   5   81.35(  30)    0   2  |    0   4  |   95.38   31 |   95.25   30 |   95.28   30 |   92.10   35  ACC
  32  Alabama                 =  94.39   12   3   61.14( 353)    0   0  |    0   1  |   94.41   32 |   94.32   32 |   94.44   32 |   85.38   59  SEC
  33  Miami                   =  94.07   11   3   69.62( 225)    0   3  |    1   3  |   94.35   33 |   93.37   34 |   94.15   33 |   90.93   39  ACC
  34  Indiana                 =  93.49   12   2   72.35( 154)    0   0  |    0   1  |   93.63   34 |   93.56   33 |   92.75   34 |   87.98   43  BIG TEN
  35  Oregon                  =  92.16   10   5   78.76(  49)    0   1  |    2   2  |   92.18   35 |   91.89   36 |   92.57   35 |   87.69   46  BIG TEN
  36  Arizona State           =  91.98   14   0   69.36( 235)    0   0  |    0   0  |   92.01   36 |   92.01   35 |   91.80   36 |   94.32   29  BIG 12
  37  Butler                  =  91.08   14   0   66.55( 301)    0   0  |    0   0  |   91.29   37 |   91.33   37 |   89.71   42 |   87.92   44  BIG EAST
  38  Wisconsin               =  90.94   10   4   65.87( 312)    0   1  |    0   1  |   91.06   39 |   90.70   39 |   90.90   37 |   80.52   89  BIG TEN
  39  St. John's              =  90.90   11   3   74.98( 102)    0   2  |    1   2  |   91.06   38 |   91.08   38 |   89.86   40 |   85.50   58  BIG EAST
  40  BYU                     =  90.46   13   2   71.78( 169)    0   0  |    0   1  |   90.56   40 |   90.29   43 |   90.32   39 |   87.88   45  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
  41  Columbia                =  90.32   11   3   83.95(  15)    0   3  |    2   3  |   90.28   42 |   90.41   41 |   90.33   38 |   94.18   30  IVY
  42  Clemson                 =  90.26   12   3   68.25( 266)    0   3  |    0   3  |   90.35   41 |   90.31   42 |   89.76   41 |   90.89   40  ACC
  43  California              =  89.64   12   1   72.69( 144)    0   1  |    0   1  |   89.85   43 |   89.77   44 |   88.51   47 |   92.47   34  ACC
  44  Virginia                =  89.56    9   5   75.32(  93)    0   2  |    0   3  |   89.37   44 |   90.65   40 |   88.34   49 |   84.39   66  ACC
  45  Georgia                 =  89.17   10   3   69.66( 221)    0   0  |    0   1  |   89.15   45 |   89.14   45 |   89.31   43 |   87.13   49  SEC
  46  Rhode Island            =  88.93    8   5   74.88( 107)    0   0  |    0   4  |   88.94   46 |   88.99   46 |   88.78   45 |   83.43   72  A10
  47  Princeton               =  88.87   11   3   82.27(  24)    0   1  |    1   1  |   88.88   47 |   88.81   47 |   88.96   44 |   91.41   37  IVY
  48  Montana State           =  88.74    5   3   85.65(   7)    0   2  |    1   2  |   88.80   48 |   88.72   48 |   88.50   48 |   86.53   51  BIG SKY
  49  Fairfield               =  88.65    9   4   79.08(  47)    0   0  |    1   2  |   88.64   49 |   88.63   49 |   88.74   46 |   85.88   55  METRO
  50  Utah                    =  88.15    9   3   69.63( 223)    0   1  |    0   2  |   88.20   50 |   88.18   50 |   87.86   54 |   83.53   71  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
  51  Colorado                =  88.03   12   1   71.75( 170)    0   0  |    2   0  |   88.06   51 |   87.99   52 |   87.95   53 |   93.66   31  BIG 12
  52  Texas Tech              =  87.84   10   3   74.59( 111)    0   0  |    0   2  |   87.86   52 |   87.70   54 |   88.00   52 |   91.53   36  BIG 12
  53  Syracuse                =  87.80   11   1   68.88( 247)    1   0  |    2   0  |   87.84   53 |   87.71   53 |   87.80   55 |   93.32   32  ACC
  54  Iowa State              =  87.76   11   3   67.81( 282)    0   2  |    0   2  |   87.72   54 |   87.55   55 |   88.34   50 |   90.12   41  BIG 12
  55  Green Bay               =  87.43    8   3   81.41(  29)    0   2  |    2   2  |   87.51   55 |   87.48   56 |   86.99   58 |   85.97   53  HORIZON
  56  Rutgers                 =  87.34   13   2   64.70( 330)    0   1  |    1   1  |   87.42   56 |   87.44   57 |   86.82   59 |   84.48   64  BIG TEN
  57  Florida                 =  87.33    9   4   72.26( 157)    0   0  |    0   2  |   87.08   58 |   88.04   51 |   87.09   57 |   84.70   63  SEC
  58  Kansas State            =  87.27   12   3   73.84( 128)    0   1  |    0   2  |   87.38   57 |   86.52   59 |   88.18   51 |   88.59   42  BIG 12
  59  Villanova               =  86.96    8   6   83.34(  17)    0   2  |    1   4  |   87.02   59 |   86.96   58 |   86.69   60 |   87.51   48  BIG EAST
  60  Harvard                 =  86.49    9   5   80.86(  35)    0   2  |    0   3  |   86.85   60 |   86.09   60 |   85.65   62 |   86.07   52  IVY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
  61  James Madison           =  86.12    9   5   73.28( 136)    0   0  |    0   2  |   86.20   61 |   85.33   66 |   87.24   56 |   82.76   79  SUN BELT
  62  Florida State           =  85.71   11   3   72.89( 141)    0   1  |    1   2  |   85.83   62 |   85.66   61 |   85.35   64 |   85.18   60  ACC
  63  Louisiana Tech          =  85.54   10   3   70.28( 203)    0   0  |    0   2  |   85.53   63 |   85.54   64 |   85.59   63 |   84.01   69  SUN BELT
  64  Richmond                =  85.51   11   2   71.34( 184)    0   0  |    1   1  |   85.42   65 |   85.34   65 |   86.19   61 |   87.63   47  A10
  65  South Dakota State      =  85.40    6   5   85.17(   9)    0   3  |    0   4  |   85.49   64 |   85.57   63 |   84.72   68 |   85.89   54  SUMMIT
  66  Kansas                  =  85.22    9   5   75.81(  85)    0   3  |    0   3  |   85.26   67 |   85.11   68 |   85.19   66 |   83.33   73  BIG 12
  67  Auburn                  =  85.18   10   3   75.54(  88)    0   0  |    1   0  |   85.29   66 |   85.26   67 |   84.53   69 |   85.80   56  SEC
  68  South Florida           =  85.16   10   3   74.21( 116)    0   0  |    0   1  |   84.95   68 |   85.58   62 |   85.26   65 |   85.15   61  AMERICAN
  69  Seton Hall              =  84.69    7   8   83.99(  13)    0   2  |    1   6  |   84.60   69 |   84.67   69 |   85.13   67 |   81.46   85  BIG EAST
  70  Miami (OH)              =  83.76    8   3   75.10(  99)    0   1  |    0   1  |   83.99   70 |   83.81   70 |   82.70   77 |   83.60   70  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
  71  Davidson                =  83.56    6   8   80.65(  37)    0   2  |    0   6  |   83.47   74 |   83.64   71 |   83.83   70 |   76.59  114  A10
  72  Rice                    =  83.53   11   2   69.10( 241)    0   0  |    0   1  |   83.68   72 |   83.44   73 |   83.07   74 |   87.13   50  AMERICAN
  73  UNLV                    =  83.45    6   5   81.26(  31)    0   2  |    0   4  |   83.62   73 |   83.46   72 |   82.70   76 |   82.02   81  MOUNTAIN WEST
  74  Pittsburgh              =  83.13   10   2   61.20( 352)    0   0  |    0   0  |   83.96   71 |   82.40   81 |   80.98   88 |   73.88  142  ACC
  75  Murray State            =  83.09   10   4   68.68( 250)    0   0  |    0   2  |   83.12   75 |   83.01   75 |   83.11   72 |   80.10   93  MVC
  76  Oregon State            =  82.94    8   4   78.00(  55)    0   1  |    3   1  |   82.78   79 |   82.95   77 |   83.59   71 |   83.08   77  PAC-12
  77  Arizona                 =  82.93   10   3   74.01( 121)    0   2  |    0   3  |   82.94   76 |   82.85   78 |   82.99   75 |   84.43   65  BIG 12
  78  Idaho                   =  82.92    9   1   67.71( 284)    0   0  |    0   0  |   82.85   77 |   83.44   74 |   82.24   78 |   82.88   78  BIG SKY
  79  Saint Joseph's          =  82.73    5   5   83.90(  16)    0   2  |    1   3  |   82.85   78 |   82.79   79 |   82.14   79 |   82.13   80  A10
  80  Creighton               =  82.35    7   5   80.54(  39)    0   2  |    0   2  |   82.17   83 |   82.96   76 |   81.98   80 |   81.82   82  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
  81  Gonzaga                 =  82.34    7   6   77.55(  60)    0   1  |    0   3  |   82.19   82 |   82.29   82 |   83.09   73 |   81.14   88  PAC-12
  82  Pennsylvania            =  82.33    9   3   73.78( 130)    0   1  |    0   2  |   82.41   80 |   82.47   80 |   81.76   83 |   84.27   68  IVY
  83  Missouri                =  82.06   11   4   67.60( 287)    0   1  |    0   1  |   82.16   84 |   81.98   84 |   81.77   82 |   79.98   95  SEC
  84  Illinois State          =  81.95    9   3   72.87( 142)    0   0  |    0   1  |   82.19   81 |   82.12   83 |   80.61   90 |   81.58   84  MVC
  85  Georgia Tech            =  81.84    6   7   81.77(  27)    0   1  |    1   6  |   81.93   87 |   81.78   87 |   81.57   84 |   78.97   99  ACC
  86  Portland                =  81.84    6   5   74.73( 109)    0   0  |    0   4  |   82.01   86 |   81.85   86 |   81.07   87 |   75.97  122  WCC
  87  Abilene Christian       =  81.84    7   1   68.36( 260)    0   1  |    0   1  |   82.04   85 |   81.90   85 |   80.85   89 |   81.24   86  UAC
  88  George Mason            =  81.62   11   4   74.98( 101)    0   1  |    0   2  |   81.60   88 |   81.55   88 |   81.83   81 |   84.86   62  A10
  89  North Dakota State      =  81.00    4   6   80.51(  40)    0   0  |    0   2  |   80.91   90 |   80.96   90 |   81.49   85 |   78.19  102  SUMMIT
  90  Temple                  =  80.80    8   3   79.55(  45)    0   0  |    0   2  |   80.94   89 |   80.86   91 |   80.05   92 |   84.34   67  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
  91  Santa Clara             =  80.65    8   3   76.84(  67)    0   1  |    0   2  |   80.61   91 |   81.03   89 |   80.11   91 |   85.78   57  WCC
  92  Cincinnati              =  80.31    9   5   74.14( 118)    0   2  |    0   2  |   80.20   93 |   79.94   92 |   81.43   86 |   80.21   91  BIG 12
  93  Arkansas                =  79.84   11   1   67.99( 273)    0   0  |    0   0  |   80.26   92 |   79.00   97 |   79.62   95 |   83.20   75  SEC
  94  Fresno State            =  79.84   10   1   65.76( 313)    0   0  |    0   0  |   79.93   94 |   79.82   94 |   79.46   96 |   81.16   87  PAC-12
  95  Stanford                =  79.46    6   8   84.38(  11)    0   2  |    0   5  |   79.21   96 |   79.82   93 |   79.88   93 |   83.26   74  ACC
  96  Missouri State          =  79.33    8   5   73.06( 139)    0   1  |    0   1  |   79.56   95 |   79.17   95 |   78.63   98 |   76.49  116  CUSA
  97  Colorado State          =  79.01    9   4   66.18( 307)    0   0  |    0   2  |   78.81  100 |   79.11   96 |   79.70   94 |   77.88  105  PAC-12
  98  Georgetown              =  78.84    7   8   73.00( 140)    0   0  |    0   3  |   79.09   97 |   78.57  101 |   78.28  101 |   72.17  158  BIG EAST
  99  Marshall                =  78.79    9   3   71.56( 177)    0   2  |    0   2  |   78.82   99 |   78.84   98 |   78.57   99 |   83.13   76  SUN BELT
 100  Houston                 =  78.73    9   4   68.34( 261)    0   2  |    0   3  |   79.04   98 |   78.59   99 |   77.66  107 |   78.81  101  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 101  Northwestern            =  78.65    9   5   74.97( 103)    0   0  |    1   1  |   78.63  102 |   78.47  103 |   79.09   97 |   79.50   98  BIG TEN
 102  Army                    =  78.46    7   3   75.17(  98)    0   0  |    0   1  |   78.65  101 |   78.59  100 |   77.39  109 |   78.96  100  PATRIOT
 103  Tulane                  =  78.20   10   2   60.92( 355)    0   0  |    0   1  |   78.43  103 |   78.54  102 |   76.57  119 |   78.04  104  AMERICAN
 104  Massachusetts           =  77.89    6   6   75.42(  91)    0   2  |    0   2  |   77.99  104 |   77.77  107 |   77.70  106 |   76.04  120  MAC
 105  Tulsa                   =  77.79    8   3   62.48( 345)    1   0  |    1   0  |   77.47  112 |   78.40  104 |   78.06  102 |   74.83  131  AMERICAN
 106  Marquette               =  77.79    6   8   78.29(  51)    0   2  |    0   5  |   77.82  106 |   77.95  105 |   77.38  110 |   75.55  126  BIG EAST
 107  Middle Tennessee        =  77.79    9   4   76.76(  68)    0   1  |    1   1  |   77.75  107 |   77.76  108 |   78.02  103 |   81.77   83  CUSA
 108  Toledo                  =  77.78    6   4   74.93( 104)    0   2  |    0   2  |   77.83  105 |   77.79  106 |   77.56  108 |   76.62  113  MAC
 109  Purdue                  =  77.70    8   4   67.82( 279)    0   1  |    0   1  |   77.61  108 |   77.49  111 |   78.52  100 |   79.99   94  BIG TEN
 110  Wake Forest             =  77.58    8   6   67.83( 277)    0   0  |    0   3  |   77.60  109 |   77.39  113 |   77.86  105 |   74.57  137  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 111  Northern Colorado       =  77.53    5   5   80.45(  41)    0   2  |    0   3  |   77.55  110 |   77.66  110 |   77.23  111 |   77.03  111  BIG SKY
 112  San Diego State         =  77.44    7   6   72.00( 166)    0   0  |    0   1  |   77.34  114 |   77.44  112 |   77.86  104 |   76.80  112  PAC-12
 113  Xavier                  =  77.33    7   5   75.21(  97)    0   0  |    0   1  |   77.43  113 |   77.73  109 |   76.17  121 |   75.58  124  BIG EAST
 114  San Francisco           =  77.27    9   3   72.54( 150)    0   0  |    0   1  |   77.51  111 |   76.95  116 |   76.86  116 |   79.68   97  WCC
 115  Loyola Marymount        =  77.14    9   3   70.56( 197)    0   0  |    0   1  |   77.32  115 |   77.34  114 |   76.02  122 |   79.83   96  WCC
 116  Southern Indiana        =  77.04    3   7   82.79(  20)    0   2  |    0   3  |   77.23  116 |   76.68  117 |   76.87  115 |   73.09  152  OVC
 117  UIC                     =  76.94   10   3   69.30( 238)    0   1  |    0   1  |   76.94  117 |   77.01  115 |   76.77  117 |   77.54  109  MVC
 118  UTSA                    =  76.65    5   6   78.73(  50)    0   2  |    0   2  |   76.59  119 |   76.56  118 |   77.10  112 |   76.33  117  AMERICAN
 119  Texas State             =  76.46   14   0   60.56( 357)    0   0  |    0   0  |   76.71  118 |   76.35  121 |   75.61  127 |   80.14   92  PAC-12
 120  Belmont                 =  76.44    4   8   83.96(  14)    0   3  |    0   5  |   76.36  122 |   76.55  119 |   76.58  118 |   76.59  115  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 121  Ball State              =  76.21    4   8   80.90(  34)    0   3  |    0   3  |   76.10  123 |   76.01  123 |   77.05  113 |   75.56  125  MAC
 122  Liberty                 =  76.18    4   6   79.26(  46)    0   0  |    0   1  |   76.53  120 |   75.65  127 |   75.68  125 |   73.38  147  CUSA
 123  North Texas             =  76.18    6   3   68.29( 262)    0   2  |    0   2  |   76.01  126 |   76.13  122 |   77.01  114 |   78.19  103  AMERICAN
 124  Monmouth                =  76.03    8   3   68.02( 271)    0   1  |    0   1  |   76.46  121 |   75.98  124 |   74.30  142 |   75.34  129  CAA
 125  California Baptist      =  76.00    8   4   72.28( 156)    0   0  |    0   1  |   76.08  124 |   76.41  120 |   74.90  131 |   77.57  107  BIG WEST
 126  UC Irvine               =  75.77    6   5   68.29( 263)    0   1  |    0   1  |   75.92  128 |   75.29  132 |   76.00  123 |   72.93  153  BIG WEST
 127  Florida Gulf Coast      =  75.69    6   6   76.73(  70)    0   2  |    0   3  |   76.02  125 |   75.36  131 |   74.89  132 |   74.43  140  ATLANTIC SUN
 128  Grand Canyon            =  75.67    8   4   71.46( 179)    0   0  |    1   0  |   75.93  127 |   75.56  129 |   74.78  133 |   77.57  108  MOUNTAIN WEST
 129  Southern Miss           =  75.56    8   4   68.48( 258)    0   0  |    0   1  |   75.54  134 |   75.59  128 |   75.62  126 |   74.75  133  SUN BELT
 130  DePaul                  =  75.53   10   6   70.50( 198)    0   2  |    0   3  |   75.73  130 |   75.71  126 |   74.33  141 |   75.48  127  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 131  Memphis                 =  75.49    8   3   75.39(  92)    0   1  |    1   2  |   75.61  133 |   75.85  125 |   74.28  144 |   80.37   90  AMERICAN
 132  Boston College          =  75.45    8   5   70.71( 196)    0   0  |    1   2  |   75.62  132 |   74.52  143 |   76.43  120 |   74.46  138  ACC
 133  UC Santa Barbara        =  75.42    6   4   68.05( 270)    0   0  |    0   1  |   75.84  129 |   74.98  137 |   74.44  137 |   72.80  154  BIG WEST
 134  Pepperdine              =  75.37    7   5   71.18( 187)    0   0  |    0   1  |   75.47  135 |   74.93  138 |   75.74  124 |   74.45  139  WCC
 135  Washington State        =  75.36    4  10   80.82(  36)    0   1  |    0   4  |   75.71  131 |   75.08  134 |   74.39  139 |   69.74  186  PAC-12
 136  Eastern Washington      =  75.16    7   4   70.81( 194)    0   0  |    0   1  |   75.30  136 |   75.08  133 |   74.69  134 |   73.17  151  BIG SKY
 137  UCF                     =  75.04   11   4   65.57( 316)    0   0  |    0   1  |   74.96  139 |   75.01  135 |   75.43  128 |   77.13  110  BIG 12
 138  UC San Diego            =  75.04    6   4   70.47( 199)    0   1  |    0   1  |   75.03  138 |   75.39  130 |   74.42  138 |   75.00  130  BIG WEST
 139  Lehigh                  =  75.01    5   6   77.54(  61)    0   2  |    0   3  |   75.18  137 |   74.99  136 |   74.29  143 |   73.47  146  PATRIOT
 140  Dayton                  =  74.92    7   4   72.22( 158)    0   0  |    0   1  |   74.90  141 |   74.91  139 |   75.08  129 |   75.66  123  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 141  George Washington       =  74.86    6   6   71.27( 186)    0   0  |    0   1  |   74.96  140 |   74.83  140 |   74.50  136 |   71.26  169  A10
 142  Jacksonville            =  74.58    2   5   82.71(  21)    0   0  |    0   3  |   74.64  144 |   74.58  142 |   74.36  140 |   72.07  160  ATLANTIC SUN
 143  SMU                     =  74.56    9   6   69.72( 217)    0   0  |    1   1  |   74.69  142 |   74.68  141 |   73.77  146 |   73.26  148  ACC
 144  Texas A&M               =  74.50    9   4   64.96( 321)    0   1  |    0   2  |   74.40  145 |   74.50  144 |   74.92  130 |   77.78  106  SEC
 145  High Point              =  74.29    6   6   69.39( 234)    0   0  |    0   0  |   74.66  143 |   73.91  145 |   73.41  148 |   71.25  170  BIG SOUTH
 146  Chattanooga             =  73.91    9   3   66.73( 298)    0   0  |    1   0  |   73.92  146 |   73.52  148 |   74.56  135 |   74.70  134  SOCON
 147  Stony Brook             =  73.72    7   2   69.77( 215)    0   0  |    0   1  |   73.89  147 |   73.78  146 |   72.92  154 |   75.37  128  CAA
 148  New Mexico State        =  73.66    9   4   67.81( 281)    0   0  |    0   0  |   73.73  148 |   73.62  147 |   73.43  147 |   70.90  176  CUSA
 149  Binghamton              =  73.41    7   6   76.68(  71)    0   0  |    0   1  |   73.42  151 |   73.39  150 |   73.41  149 |   76.01  121  AM. EAST
 150  St. Thomas              =  73.39    5   5   72.85( 143)    0   1  |    0   1  |   73.64  149 |   73.27  151 |   72.58  159 |   71.62  164  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 151  Elon                    =  73.39    6   5   69.83( 213)    0   0  |    0   2  |   73.59  150 |   73.23  152 |   72.80  156 |   70.37  181  CAA
 152  Youngstown State        =  73.31    4   6   73.94( 126)    0   1  |    0   1  |   73.39  152 |   73.46  149 |   72.65  158 |   70.77  177  HORIZON
 153  UMBC                    =  73.13    5   6   69.46( 228)    0   1  |    0   1  |   73.22  153 |   73.11  154 |   72.77  157 |   68.31  203  AM. EAST
 154  Coastal Carolina        =  73.06    6   5   69.74( 216)    0   0  |    0   2  |   73.15  154 |   73.13  153 |   72.55  160 |   71.61  165  SUN BELT
 155  Furman                  =  72.88    7   4   64.89( 323)    0   0  |    0   0  |   72.95  155 |   72.49  160 |   73.31  150 |   69.31  190  SOCON
 156  Austin Peay             =  72.83    5   5   67.66( 286)    0   0  |    0   0  |   72.84  157 |   72.79  156 |   72.88  155 |   68.90  195  UAC
 157  New Mexico              =  72.70    3   6   75.91(  82)    0   0  |    0   1  |   72.62  159 |   72.59  158 |   73.27  151 |   72.02  162  MOUNTAIN WEST
 158  Towson                  =  72.65    5   4   74.00( 122)    0   2  |    0   2  |   72.82  158 |   72.84  155 |   71.58  169 |   71.51  168  CAA
 159  Sacramento State        =  72.55    6   4   67.13( 293)    0   0  |    0   0  |   72.90  156 |   72.01  161 |   72.10  163 |   70.34  182  BIG WEST
 160  Central Arkansas        =  72.54    2   6   77.41(  63)    0   1  |    0   1  |   72.30  161 |   72.77  157 |   73.19  152 |   68.13  206  UAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 161  Ohio                    =  72.47    4   4   74.20( 117)    0   0  |    0   1  |   72.45  160 |   72.56  159 |   72.40  161 |   73.23  149  MAC
 162  Sam Houston             =  72.04    5   3   74.47( 112)    0   0  |    0   1  |   71.92  164 |   71.82  164 |   72.95  153 |   76.30  118  CUSA
 163  Arkansas State          =  71.87    4   8   71.65( 174)    0   1  |    0   1  |   71.52  169 |   71.60  168 |   73.85  145 |   69.16  192  SUN BELT
 164  UC Davis                =  71.81    4   8   74.10( 120)    0   0  |    0   0  |   71.97  162 |   71.79  165 |   71.11  172 |   69.24  191  MOUNTAIN WEST
 165  Howard                  =  71.79    4  11   75.95(  80)    0   0  |    0   1  |   71.81  165 |   71.87  163 |   71.50  171 |   67.00  219  MEAC
 166  Drexel                  =  71.78    5   5   72.33( 155)    0   0  |    0   1  |   71.76  166 |   71.89  162 |   71.68  167 |   72.20  157  CAA
 167  William & Mary          =  71.74    6   3   69.62( 224)    0   0  |    0   1  |   71.72  167 |   71.60  167 |   72.08  164 |   74.14  141  CAA
 168  VCU                     =  71.67    6   5   66.16( 309)    0   1  |    0   2  |   71.94  163 |   71.53  169 |   70.78  179 |   68.31  201  A10
 169  Southern Utah           =  71.53    4   6   72.38( 153)    0   0  |    0   1  |   71.58  168 |   71.75  166 |   70.92  177 |   68.26  204  BIG SKY
 170  La Salle                =  71.45    5   6   75.91(  81)    0   0  |    0   1  |   71.46  170 |   71.37  171 |   71.53  170 |   74.61  135  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 171  Hawai'i                 =  71.28    2   8   79.87(  43)    0   0  |    0   3  |   71.15  174 |   71.11  173 |   72.13  162 |   70.91  175  MOUNTAIN WEST
 172  South Dakota            =  71.25    5   6   67.30( 291)    0   0  |    0   0  |   71.26  171 |   71.45  170 |   70.84  178 |   68.57  199  SUMMIT
 173  Northern Iowa           =  71.21    2   9   81.88(  25)    0   2  |    0   2  |   71.14  175 |   70.98  176 |   71.96  165 |   68.64  198  MVC
 174  Boise State             =  71.20    5   7   68.28( 264)    0   0  |    0   1  |   71.18  172 |   71.01  175 |   71.67  168 |   67.98  209  PAC-12
 175  Idaho State             =  71.10    6   6   71.07( 189)    0   0  |    0   1  |   71.17  173 |   71.12  172 |   70.73  181 |   71.21  172  BIG SKY
 176  Radford                 =  71.02    5   5   76.58(  74)    0   1  |    0   2  |   71.09  176 |   71.02  174 |   70.73  180 |   73.51  145  BIG SOUTH
 177  Holy Cross              =  70.97    5   6   75.54(  89)    0   0  |    0   1  |   70.99  177 |   70.88  177 |   71.07  174 |   72.10  159  PATRIOT
 178  Vermont                 =  70.82    7   4   68.21( 267)    0   0  |    0   2  |   70.70  179 |   70.60  178 |   71.74  166 |   76.21  119  AM. EAST
 179  Duquesne                =  70.65   10   3   66.33( 306)    0   1  |    0   1  |   70.95  178 |   70.12  185 |   70.39  185 |   74.80  132  A10
 180  Southern Illinois       =  70.45    9   3   64.89( 324)    0   0  |    0   1  |   70.41  180 |   70.51  179 |   70.51  183 |   72.31  156  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 181  Eastern Kentucky        =  70.41    7   3   64.52( 332)    0   1  |    0   1  |   70.27  183 |   70.42  180 |   71.01  176 |   74.60  136  UAC
 182  Providence              =  70.28    4  10   75.06( 100)    0   1  |    0   3  |   70.25  184 |   70.24  183 |   70.46  184 |   66.84  222  BIG EAST
 183  East Tennessee State    =  70.21    9   4   64.80( 327)    0   1  |    0   2  |   70.31  182 |   70.34  182 |   69.54  191 |   71.90  163  SOCON
 184  App State               =  70.14    5   7   75.82(  84)    0   0  |    0   1  |   70.34  181 |   70.22  184 |   69.13  193 |   71.56  166  SUN BELT
 185  Charlotte               =  70.08    4   7   72.13( 162)    0   0  |    0   0  |   69.98  185 |   70.02  186 |   70.63  182 |   68.92  194  AMERICAN
 186  Saint Louis             =  70.03    7   7   69.45( 229)    0   0  |    0   0  |   69.96  186 |   70.35  181 |   69.78  189 |   69.07  193  A10
 187  Charleston              =  69.98    4   5   73.18( 137)    0   1  |    0   2  |   69.84  187 |   69.74  189 |   71.05  175 |   73.19  150  CAA
 188  Old Dominion            =  69.92    4   6   73.13( 138)    0   0  |    0   2  |   69.68  188 |   69.82  188 |   71.08  173 |   72.02  161  SUN BELT
 189  Navy                    =  69.71    5   7   78.01(  54)    0   1  |    0   3  |   69.63  190 |   69.82  187 |   69.83  188 |   73.56  144  PATRIOT
 190  Maine                   =  69.64    5   7   77.97(  57)    0   2  |    0   5  |   69.65  189 |   69.65  191 |   69.58  190 |   72.39  155  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 191  Florida Atlantic        =  69.42    6   7   69.96( 211)    0   1  |    0   2  |   69.46  191 |   69.45  192 |   69.23  192 |   67.98  208  AMERICAN
 192  Utah Valley             =  69.33    5   5   72.57( 147)    0   0  |    0   2  |   69.25  193 |   69.70  190 |   69.01  194 |   70.72  178  BIG WEST
 193  San Diego               =  69.24    8   5   68.08( 269)    0   0  |    0   1  |   69.44  192 |   69.38  193 |   68.09  203 |   69.64  189  WCC
 194  Penn State              =  69.14    2  11   82.42(  22)    0   3  |    0   4  |   68.97  195 |   68.93  195 |   70.27  186 |   68.88  197  BIG TEN
 195  Bradley                 =  68.83    6   7   71.65( 175)    0   0  |    0   2  |   68.87  196 |   68.95  194 |   68.42  199 |   71.23  171  MVC
 196  Fairleigh Dickinson     =  68.80    6   7   69.46( 227)    0   4  |    0   4  |   69.05  194 |   68.27  201 |   68.68  195 |   70.15  183  NEC
 197  Air Force               =  68.69    4   8   69.66( 222)    0   0  |    0   0  |   68.72  197 |   68.79  196 |   68.36  200 |   65.85  231  MOUNTAIN WEST
 198  Robert Morris           =  68.57    6   6   71.02( 191)    0   0  |    0   2  |   68.60  198 |   68.59  198 |   68.46  197 |   69.90  185  HORIZON
 199  East Texas A&M          =  68.37    4   7   72.56( 148)    0   1  |    0   1  |   68.43  200 |   68.45  199 |   67.98  204 |   64.00  256  SOUTHLAND
 200  Montana                 =  68.36    4   5   78.83(  48)    0   0  |    0   2  |   68.47  199 |   68.39  200 |   67.87  207 |   69.95  184  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 201  Georgia Southern        =  68.32    3   8   65.38( 319)    0   0  |    0   0  |   68.11  202 |   67.84  204 |   70.10  187 |   64.75  245  SUN BELT
 202  Bryant                  =  68.27    8   2   59.89( 358)    0   0  |    0   0  |   68.05  203 |   68.70  197 |   68.44  198 |   71.03  174  AM. EAST
 203  Longwood                =  68.20    4   5   74.27( 115)    0   0  |    0   0  |   68.15  201 |   68.16  202 |   68.48  196 |   71.14  173  BIG SOUTH
 204  Iona                    =  68.00    7   5   67.17( 292)    0   1  |    0   1  |   68.03  204 |   68.10  203 |   67.73  210 |   68.11  207  METRO
 205  Pacific                 =  67.83    4   7   73.44( 133)    0   1  |    0   1  |   67.92  205 |   67.79  205 |   67.52  214 |   68.88  196  WCC
 206  Bowling Green           =  67.67    4   6   69.70( 219)    0   1  |    0   1  |   67.68  206 |   67.62  206 |   67.73  211 |   66.68  223  MAC
 207  Troy                    =  67.20    5   7   70.08( 208)    0   1  |    0   2  |   67.06  209 |   67.15  209 |   67.91  205 |   70.53  179  SUN BELT
 208  Western Kentucky        =  67.17    4   6   69.67( 220)    0   1  |    0   1  |   67.30  207 |   67.30  207 |   66.37  221 |   64.91  244  CUSA
 209  Florida International   =  67.09    5   5   61.96( 347)    0   0  |    0   1  |   66.90  210 |   66.91  210 |   68.27  201 |   65.38  235  CUSA
 210  UNC Wilmington          =  66.92    5   2   61.36( 351)    0   0  |    0   0  |   67.08  208 |   67.22  208 |   65.71  235 |   64.62  246  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 211  Lamar                   =  66.88    3   7   71.41( 182)    0   0  |    0   0  |   66.68  213 |   66.65  214 |   68.16  202 |   64.31  250  SOUTHLAND
 212  Purdue Fort Wayne       =  66.82    5   6   66.46( 303)    0   0  |    0   0  |   66.65  215 |   66.70  213 |   67.78  208 |   66.95  220  HORIZON
 213  Eastern Michigan        =  66.69    2   9   74.91( 105)    0   2  |    0   3  |   66.69  212 |   66.61  216 |   66.86  216 |   63.16  266  MAC
 214  Brown                   =  66.68    5   7   67.54( 288)    0   0  |    0   1  |   66.48  218 |   66.49  217 |   67.88  206 |   66.21  228  IVY
 215  St. Bonaventure         =  66.66    7   4   65.48( 317)    0   0  |    0   0  |   66.61  216 |   66.63  215 |   66.94  215 |   69.69  187  A10
 216  Stephen F. Austin       =  66.66    4   5   71.44( 180)    0   0  |    0   0  |   66.53  217 |   66.36  220 |   67.76  209 |   69.65  188  SOUTHLAND
 217  Western Michigan        =  66.47    4   5   69.41( 232)    0   0  |    0   1  |   66.66  214 |   65.91  226 |   66.72  217 |   66.11  229  MAC
 218  Drake                   =  66.45    6   8   68.66( 252)    0   1  |    0   1  |   66.30  221 |   66.71  212 |   66.59  219 |   66.68  224  MVC
 219  UT Arlington            =  66.33    4   6   68.88( 246)    0   1  |    0   1  |   66.80  211 |   65.41  230 |   66.06  225 |   65.30  236  UAC
 220  Akron                   =  66.25    5   7   74.91( 106)    0   2  |    0   3  |   66.33  220 |   66.32  221 |   65.76  234 |   67.65  215  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 221  North Florida           =  66.25    5   7   72.05( 164)    0   0  |    0   0  |   66.34  219 |   66.77  211 |   64.89  242 |   65.95  230  ATLANTIC SUN
 222  Tarleton State          =  66.19    4   4   70.20( 206)    0   2  |    0   2  |   66.08  224 |   66.24  223 |   66.58  220 |   68.38  200  UAC
 223  Delaware                =  66.18    3   7   74.13( 119)    0   0  |    0   3  |   66.18  223 |   66.32  222 |   65.92  228 |   62.30  273  CUSA
 224  Samford                 =  66.01    4   7   76.05(  79)    0   0  |    0   3  |   66.21  222 |   64.73  238 |   67.54  212 |   66.30  227  SOCON
 225  Siena                   =  65.93    8   5   63.45( 340)    0   0  |    0   0  |   65.93  226 |   66.00  225 |   65.83  231 |   67.29  216  METRO
 226  UAB                     =  65.91    4   6   66.67( 300)    0   0  |    0   1  |   65.76  227 |   66.13  224 |   66.10  224 |   65.18  238  AMERICAN
 227  Kansas City             =  65.88    3   9   76.24(  77)    0   2  |    0   2  |   65.97  225 |   65.72  228 |   65.82  232 |   63.22  265  SUMMIT
 228  Southern                =  65.83    0  12   98.80(   2)    0   7  |    0   8  |   65.45  230 |   66.43  218 |   66.34  222 |   65.18  237  SWAC
 229  McNeese                 =  65.82    4   8   70.41( 201)    0   1  |    0   1  |   65.56  229 |   65.52  229 |   67.53  213 |   67.74  212  SOUTHLAND
 230  Yale                    =  65.56    7   4   62.31( 346)    0   0  |    0   0  |   65.59  228 |   65.30  231 |   65.91  229 |   65.72  233  IVY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 231  Western Illinois        =  65.43    5   5   67.95( 276)    0   2  |    0   2  |   64.86  234 |   66.42  219 |   66.00  227 |   71.52  167  OVC
 232  Loyola Chicago          =  65.23    4   9   74.00( 124)    0   0  |    0   0  |   65.10  231 |   65.12  232 |   66.03  226 |   66.45  226  A10
 233  Seattle U               =  65.09    5   5   64.82( 325)    0   1  |    0   1  |   65.02  232 |   65.75  227 |   64.19  246 |   61.72  281  WCC
 234  Weber State             =  64.95    4   5   66.10( 310)    0   0  |    0   1  |   64.83  235 |   64.95  234 |   65.46  236 |   64.05  254  BIG SKY
 235  Bucknell                =  64.93    3   8   68.94( 245)    0   0  |    0   0  |   64.83  236 |   64.87  235 |   65.45  237 |   59.90  294  PATRIOT
 236  Lindenwood              =  64.88    2  10   71.28( 185)    0   1  |    0   1  |   64.43  242 |   65.01  233 |   66.60  218 |   63.09  267  OVC
 237  Wichita State           =  64.70    5   7   68.49( 257)    0   1  |    0   1  |   64.93  233 |   63.85  247 |   65.33  240 |   65.00  241  AMERICAN
 238  Oral Roberts            =  64.70    2  10   79.82(  44)    0   3  |    0   4  |   64.40  243 |   64.82  237 |   65.76  233 |   61.98  277  SUMMIT
 239  NJIT                    =  64.70    9   3   60.86( 356)    0   0  |    0   0  |   64.61  239 |   64.55  242 |   65.35  239 |   70.42  180  AM. EAST
 240  Hofstra                 =  64.62    4   4   68.86( 248)    0   0  |    0   0  |   64.63  238 |   64.60  241 |   64.66  244 |   67.74  211  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 241  Detroit Mercy           =  64.62    6   6   65.67( 315)    0   2  |    0   2  |   64.73  237 |   64.85  236 |   63.77  252 |   63.54  263  HORIZON
 242  New Hampshire           =  64.59    7   5   61.89( 348)    0   0  |    0   0  |   64.55  240 |   64.63  240 |   64.70  243 |   63.60  262  AM. EAST
 243  UL Monroe               =  64.55    2   9   73.40( 134)    0   0  |    0   2  |   64.12  246 |   64.63  239 |   66.24  223 |   63.36  264  SUN BELT
 244  Milwaukee               =  64.35    3  10   73.97( 125)    0   1  |    0   2  |   64.51  241 |   64.51  243 |   63.37  257 |   62.12  274  HORIZON
 245  UAlbany                 =  64.32    9   4   63.39( 341)    0   1  |    0   2  |   64.15  245 |   64.13  245 |   65.39  238 |   73.83  143  AM. EAST
 246  Oakland                 =  64.18    4   6   76.19(  78)    0   1  |    0   2  |   64.28  244 |   64.14  244 |   63.82  251 |   67.22  218  HORIZON
 247  West Georgia            =  64.15    7   3   58.20( 363)    0   0  |    0   2  |   63.97  247 |   63.62  252 |   65.86  230 |   67.68  214  UAC
 248  Cal State Fullerton     =  64.03    5   5   66.98( 296)    0   0  |    0   0  |   63.80  249 |   63.95  246 |   65.18  241 |   66.92  221  BIG WEST
 249  UTEP                    =  63.85    7   5   66.79( 297)    0   0  |    0   0  |   63.93  248 |   63.79  249 |   63.65  255 |   67.72  213  MOUNTAIN WEST
 250  North Carolina A&T      =  63.72    3   6   71.69( 172)    0   1  |    0   1  |   63.72  250 |   63.81  248 |   63.52  256 |   64.56  247  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 251  Incarnate Word          =  63.70    5   5   70.08( 209)    0   0  |    0   0  |   63.70  251 |   63.52  254 |   64.05  247 |   67.76  210  SOUTHLAND
 252  Tennessee Tech          =  63.60    5   6   64.57( 331)    0   0  |    0   1  |   63.40  254 |   63.59  253 |   64.49  245 |   64.92  243  SOCON
 253  Nicholls                =  63.51    3   7   65.72( 314)    0   0  |    0   1  |   63.53  252 |   63.62  251 |   63.21  258 |   59.62  295  SOUTHLAND
 254  Louisiana               =  63.48    5   8   68.67( 251)    0   0  |    0   0  |   63.50  253 |   63.78  250 |   62.87  262 |   62.01  275  SUN BELT
 255  Nevada                  =  63.40    2  10   71.04( 190)    0   0  |    0   0  |   63.32  255 |   63.23  256 |   64.04  248 |   61.25  285  MOUNTAIN WEST
 256  North Alabama           =  63.27    4   5   65.29( 320)    0   1  |    0   3  |   63.30  256 |   63.51  255 |   62.72  265 |   65.13  240  UAC
 257  UT Rio Grande Valley    =  63.26    2  11   77.02(  66)    0   1  |    0   2  |   63.13  257 |   63.17  257 |   63.97  249 |   61.18  288  SOUTHLAND
 258  IU Indianapolis         =  63.18    3   9   71.67( 173)    0   0  |    0   0  |   63.09  259 |   63.12  259 |   63.67  254 |   61.98  278  HORIZON
 259  Sacred Heart            =  63.06    2   9   69.33( 236)    0   1  |    0   1  |   63.11  258 |   63.05  260 |   62.86  263 |   55.15  327  METRO
 260  Cleveland State         =  62.96    6   7   64.38( 334)    0   0  |    0   0  |   62.85  262 |   63.14  258 |   63.05  259 |   64.96  242  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 261  Western Carolina        =  62.90    8   3   58.53( 361)    0   0  |    0   1  |   62.96  260 |   63.03  261 |   62.46  270 |   64.27  251  SOCON
 262  San José State          =  62.89    6   5   69.92( 212)    0   2  |    0   3  |   62.93  261 |   62.97  262 |   62.60  267 |   66.47  225  MOUNTAIN WEST
 263  Fordham                 =  62.78    6   6   59.14( 360)    0   1  |    0   1  |   62.63  264 |   62.54  265 |   63.88  250 |   62.33  272  A10
 264  Dartmouth               =  62.65    5   6   64.79( 328)    0   0  |    0   2  |   62.70  263 |   62.76  264 |   62.22  274 |   61.61  282  IVY
 265  Indiana State           =  62.51    6   8   68.60( 253)    0   0  |    0   1  |   62.55  265 |   62.89  263 |   61.65  278 |   62.95  269  MVC
 266  East Carolina           =  62.40    4   7   64.47( 333)    0   0  |    0   1  |   62.09  270 |   62.44  266 |   63.69  253 |   64.05  255  AMERICAN
 267  Wyoming                 =  62.34    3   8   77.75(  58)    0   0  |    0   0  |   62.28  266 |   62.09  269 |   63.03  260 |   67.23  217  MOUNTAIN WEST
 268  Mercyhurst              =  62.28    3  10   69.28( 239)    0   2  |    0   2  |   62.27  267 |   62.19  267 |   62.51  269 |   56.34  319  NEC
 269  SIU Edwardsville        =  62.20    5   6   68.49( 256)    0   1  |    0   1  |   62.18  268 |   62.03  270 |   62.61  266 |   65.67  234  OVC
 270  Cal State Northridge    =  62.16    3   5   70.46( 200)    0   0  |    0   0  |   62.13  269 |   62.11  268 |   62.36  271 |   63.92  258  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 271  UNC Greensboro          =  61.88    4   5   67.51( 289)    0   0  |    0   2  |   61.68  272 |   61.76  274 |   62.94  261 |   63.79  260  SOCON
 272  South Carolina Upstate  =  61.82    7   4   61.76( 350)    0   0  |    0   1  |   61.84  271 |   61.77  273 |   61.86  276 |   64.48  248  BIG SOUTH
 273  Norfolk State           =  61.80    3   7   78.27(  52)    0   1  |    0   2  |   61.60  273 |   61.85  271 |   62.56  268 |   68.31  202  MEAC
 274  Little Rock             =  61.52    2   9   76.34(  76)    0   2  |    0   2  |   61.25  275 |   61.85  272 |   62.05  275 |   63.63  261  UAC
 275  Alabama A&M             =  61.38    2   6   85.22(   8)    0   2  |    0   4  |   61.16  277 |   61.16  277 |   62.75  264 |   65.13  239  SWAC
 276  Wofford                 =  61.31    5   6   69.58( 226)    0   1  |    0   2  |   61.09  278 |   61.34  276 |   62.22  273 |   65.73  232  SOCON
 277  Utah State              =  61.27    2  12   75.43(  90)    0   2  |    0   4  |   61.22  276 |   61.40  275 |   61.23  280 |   58.91  300  PAC-12
 278  Northern Arizona        =  61.16    1   8   82.82(  19)    0   1  |    0   3  |   61.27  274 |   61.15  278 |   60.66  284 |   64.33  249  BIG SKY
 279  Denver                  =  61.03    3   8   73.83( 129)    0   1  |    0   2  |   60.87  280 |   60.99  280 |   61.78  277 |   62.95  268  WCC
 280  Marist                  =  61.01    3   9   67.13( 294)    0   0  |    0   0  |   61.07  279 |   60.95  281 |   60.84  282 |   58.35  304  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 281  Jacksonville State      =  60.63    2   7   66.09( 311)    0   0  |    0   0  |   60.32  284 |   60.94  282 |   61.40  279 |   60.24  293  CUSA
 282  Central Michigan        =  60.56    2   9   80.99(  33)    0   3  |    0   4  |   60.33  283 |   60.13  288 |   62.33  272 |   68.16  205  MAC
 283  Canisius                =  60.50    5   8   68.54( 255)    0   1  |    0   1  |   60.71  281 |   60.57  284 |   59.42  293 |   60.54  292  METRO
 284  Winthrop                =  60.47    3   8   70.14( 207)    0   0  |    0   2  |   60.34  282 |   60.66  283 |   60.69  283 |   58.64  302  BIG SOUTH
 285  Kent State              =  60.19    1  10   71.40( 183)    0   1  |    0   2  |   60.01  288 |   60.47  285 |   60.47  285 |   61.93  279  MAC
 286  Stetson                 =  60.18    2  10   74.80( 108)    0   1  |    0   3  |   60.20  285 |   60.01  289 |   60.44  286 |   60.97  290  ATLANTIC SUN
 287  Bethune-Cookman         =  60.01    4   6   65.42( 318)    0   0  |    0   2  |   60.08  286 |   60.31  286 |   59.15  295 |   56.12  320  SWAC
 288  Quinnipiac              =  59.96    2   9   67.69( 285)    0   0  |    0   1  |   59.77  290 |   59.82  290 |   61.01  281 |   61.76  280  METRO
 289  Loyola Maryland         =  59.93    3   7   68.17( 268)    0   0  |    0   0  |   60.03  287 |   60.16  287 |   59.07  297 |   60.88  291  PATRIOT
 290  Hampton                 =  59.79    2   7   67.81( 283)    0   0  |    0   0  |   59.39  292 |   61.09  279 |   59.05  298 |   56.42  318  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 291  Wright State            =  59.77    1  10   71.92( 167)    0   2  |    0   3  |   59.85  289 |   59.49  292 |   59.94  289 |   55.87  324  HORIZON
 292  Northeastern            =  59.38    3   6   63.76( 338)    0   0  |    0   0  |   59.42  291 |   59.70  291 |   58.59  301 |   57.98  306  CAA
 293  Southeast Missouri Stat =  59.33    3  10   76.46(  75)    0   2  |    0   2  |   59.37  293 |   58.71  298 |   60.36  287 |   64.11  252  OVC
 294  Morehead State          =  59.15    0  11   69.41( 233)    0   2  |    0   2  |   59.09  294 |   59.38  293 |   58.98  299 |   54.02  333  OVC
 295  Cornell                 =  59.11    5   7   63.67( 339)    0   1  |    0   1  |   59.04  295 |   59.08  294 |   59.43  292 |   61.20  287  IVY
 296  Arkansas-Pine Bluff     =  58.96    2  10   75.87(  83)    0   0  |    0   1  |   58.94  297 |   58.94  297 |   59.13  296 |   57.39  312  SWAC
 297  Georgia State           =  58.81    1  11   71.73( 171)    0   2  |    0   2  |   58.60  299 |   58.55  302 |   60.19  288 |   58.75  301  SUN BELT
 298  Eastern Illinois        =  58.78    2  12   77.98(  56)    0   1  |    0   1  |   58.97  296 |   58.60  301 |   58.31  304 |   57.79  308  OVC
 299  Lipscomb                =  58.77    1  10   74.00( 123)    0   1  |    0   2  |   58.63  298 |   58.65  300 |   59.60  290 |   56.03  321  ATLANTIC SUN
 300  South Alabama           =  58.64    3  10   72.42( 151)    0   1  |    0   1  |   58.36  301 |   58.94  296 |   59.27  294 |   63.90  259  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 301  Valparaiso              =  58.60    1  11   72.40( 152)    0   1  |    0   2  |   58.60  300 |   58.67  299 |   58.45  303 |   51.27  349  MVC
 302  Saint Mary's            =  58.50    1  10   72.54( 149)    0   0  |    0   0  |   58.32  303 |   58.36  303 |   59.50  291 |   61.41  284  WCC
 303  Buffalo                 =  58.41    4   7   67.81( 280)    0   0  |    0   1  |   58.35  302 |   59.08  295 |   57.41  311 |   61.50  283  MAC
 304  Northern Illinois       =  58.11    3  10   66.46( 304)    0   1  |    0   1  |   58.11  304 |   58.35  304 |   57.63  310 |   58.20  305  HORIZON
 305  Northwestern State      =  57.98    3   8   73.89( 127)    0   3  |    0   3  |   57.89  308 |   58.08  306 |   58.18  306 |   62.68  271  SOUTHLAND
 306  Cal State Bakersfield   =  57.94    1  10   70.90( 192)    0   2  |    0   3  |   58.02  306 |   57.94  307 |   57.65  309 |   54.48  330  BIG WEST
 307  Rider                   =  57.92    4   6   63.07( 342)    0   0  |    0   0  |   58.09  305 |   57.47  312 |   58.00  307 |   57.83  307  METRO
 308  Jackson State           =  57.70    1   8   75.30(  95)    0   0  |    0   1  |   57.89  307 |   57.64  310 |   57.01  314 |   57.27  313  SWAC
 309  Northern Kentucky       =  57.70    2  10   78.22(  53)    0   3  |    0   4  |   57.46  310 |   57.80  308 |   58.55  302 |   62.80  270  HORIZON
 310  Maryland Eastern Shore  =  57.65    1  11   82.91(  18)    0   0  |    0   3  |   57.33  312 |   57.78  309 |   58.77  300 |   62.01  276  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 311  UC Riverside            =  57.52    0   9   73.67( 131)    0   0  |    0   0  |   57.49  309 |   57.24  313 |   58.21  305 |   57.46  311  BIG WEST
 312  Tennessee State         =  57.51    4   8   72.10( 163)    0   2  |    0   3  |   57.40  311 |   57.62  311 |   57.79  308 |   61.23  286  OVC
 313  American University     =  57.10    1   8   69.70( 218)    0   0  |    0   1  |   57.06  313 |   57.18  314 |   57.12  312 |   53.67  337  PATRIOT
 314  Mercer                  =  57.04    7   4   58.45( 362)    0   0  |    0   1  |   57.03  314 |   57.17  315 |   56.87  317 |   64.06  253  SOCON
 315  Campbell                =  56.78    2  11   69.44( 230)    0   0  |    0   2  |   56.74  317 |   56.75  317 |   57.02  313 |   59.45  297  CAA
 316  Coppin State            =  56.66    2  12   77.31(  64)    0   2  |    0   3  |   56.77  316 |   56.61  319 |   56.28  319 |   58.97  299  MEAC
 317  Omaha                   =  56.62    5   9   71.08( 188)    0   1  |    0   2  |   56.48  318 |   58.15  305 |   54.35  328 |   61.13  289  SUMMIT
 318  Portland State          =  56.61    0  12   75.73(  86)    0   1  |    0   1  |   56.82  315 |   56.73  318 |   55.49  321 |   52.79  341  BIG SKY
 319  UMass Lowell            =  56.43    6   6   59.26( 359)    0   0  |    0   0  |   56.13  319 |   56.82  316 |   56.98  315 |   57.06  314  AM. EAST
 320  Kennesaw State          =  55.83    2   8   67.98( 275)    0   0  |    0   1  |   55.56  323 |   55.88  320 |   56.87  316 |   59.49  296  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 321  Boston University       =  55.82    2  10   62.53( 344)    0   0  |    0   0  |   55.69  322 |   55.75  322 |   56.50  318 |   53.12  340  PATRIOT
 322  New Haven               =  55.72    2   8   64.92( 322)    0   1  |    0   2  |   55.77  320 |   55.81  321 |   55.33  322 |   51.46  348  NEC
 323  Long Island University  =  55.63    2   9   69.32( 237)    0   0  |    0   0  |   55.75  321 |   55.60  323 |   55.16  324 |   55.77  325  NEC
 324  Alabama State           =  55.26    1   7   68.55( 254)    0   0  |    0   1  |   55.16  325 |   55.13  324 |   55.95  320 |   55.91  323  SWAC
 325  Grambling               =  55.12    1  11   81.77(  28)    0   2  |    0   3  |   55.35  324 |   54.96  326 |   54.41  327 |   57.62  310  SWAC
 326  Utah Tech               =  54.67    2   8   69.07( 242)    0   0  |    0   0  |   54.66  326 |   54.58  327 |   54.91  325 |   58.36  303  BIG SKY
 327  Houston Christian       =  54.55    2  10   72.66( 145)    0   0  |    0   2  |   54.42  327 |   54.48  328 |   55.25  323 |   55.16  326  SOUTHLAND
 328  Cal Poly                =  54.11    2   6   72.03( 165)    0   2  |    0   2  |   54.18  328 |   54.04  332 |   53.92  331 |   57.76  309  BIG WEST
 329  Queens University       =  54.04    3   7   64.30( 336)    0   1  |    0   2  |   53.94  329 |   54.29  329 |   54.01  330 |   56.92  315  ATLANTIC SUN
 330  UT Martin               =  53.98    3   9   75.66(  87)    0   0  |    0   3  |   53.63  333 |   55.08  325 |   53.42  333 |   63.98  257  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 331  SE Louisiana            =  53.87    3   9   70.89( 193)    0   3  |    0   3  |   53.80  330 |   54.04  331 |   53.86  332 |   55.91  322  SOUTHLAND
 332  Manhattan               =  53.74    3   8   62.64( 343)    0   0  |    0   1  |   53.71  331 |   54.09  330 |   53.20  335 |   56.91  316  METRO
 333  North Dakota            =  53.60    2   6   67.82( 278)    0   1  |    0   1  |   53.49  334 |   53.60  333 |   54.05  329 |   56.85  317  SUMMIT
 334  Lafayette               =  53.40    1   9   64.81( 326)    0   0  |    0   2  |   53.67  332 |   52.79  337 |   53.31  334 |   51.95  346  PATRIOT
 335  Merrimack               =  53.37    0  11   69.43( 231)    0   0  |    0   0  |   53.13  335 |   53.16  335 |   54.79  326 |   53.76  335  METRO
 336  Texas A&M-Corpus Christ =  53.04    2   7   70.21( 205)    0   1  |    0   1  |   52.93  336 |   53.48  334 |   52.69  338 |   53.73  336  SOUTHLAND
 337  Saint Peter's           =  52.46    1   8   74.41( 113)    0   0  |    0   1  |   52.35  337 |   52.80  336 |   52.33  339 |   52.07  345  METRO
 338  Le Moyne                =  52.13    3   9   70.74( 195)    0   2  |    0   3  |   52.15  339 |   51.63  339 |   52.98  336 |   53.13  339  NEC
 339  Stonehill               =  52.13    1  11   72.20( 159)    0   2  |    0   2  |   52.22  338 |   51.58  340 |   52.72  337 |   52.40  343  NEC
 340  Long Beach State        =  51.93    0   9   76.59(  73)    0   0  |    0   1  |   51.90  340 |   51.97  338 |   52.02  340 |   53.54  338  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 341  Evansville              =  51.28    1  13   68.80( 249)    0   2  |    0   2  |   51.13  341 |   51.57  341 |   51.43  341 |   53.96  334  MVC
 342  West Florida            =  50.48    2   8   64.04( 337)    0   0  |    0   0  |   50.41  342 |   50.42  343 |   50.88  343 |   51.77  347  ATLANTIC SUN
 343  Florida A&M             =  50.31    0   8   69.00( 244)    0   0  |    0   1  |   50.15  343 |   50.53  342 |   50.57  344 |   47.36  357  SWAC
 344  Colgate                 =  49.61    2   7   61.88( 349)    0   0  |    0   0  |   49.47  345 |   49.44  344 |   50.55  345 |   54.23  331  PATRIOT
 345  Morgan State            =  49.59    0  14   82.37(  23)    0   3  |    0   4  |   49.71  344 |   49.18  347 |   49.83  347 |   47.44  356  MEAC
 346  Mount St. Mary's        =  49.45    3   9   71.82( 168)    0   2  |    0   3  |   49.15  348 |   49.22  346 |   51.13  342 |   59.38  298  METRO
 347  South Carolina State    =  49.38    6   9   61.12( 354)    0   0  |    0   2  |   49.37  346 |   48.93  349 |   50.29  346 |   54.05  332  MEAC
 348  UNC Asheville           =  49.30    2   9   66.53( 302)    0   0  |    0   1  |   49.22  347 |   49.35  345 |   49.55  348 |   54.90  329  BIG SOUTH
 349  North Carolina Central  =  48.55    1  13   73.29( 135)    0   1  |    0   3  |   48.10  349 |   49.13  348 |   49.38  349 |   52.74  342  MEAC
 350  Gardner-Webb            =  48.24    0  11   64.78( 329)    0   0  |    0   2  |   48.09  350 |   48.48  350 |   48.47  350 |   47.58  355  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 351  Central Connecticut     =  47.25    3  11   66.39( 305)    0   0  |    0   1  |   47.62  351 |   46.66  354 |   46.78  352 |   51.14  351  NEC
 352  Alcorn State            =  47.09    0   7   84.30(  12)    0   1  |    0   3  |   46.84  353 |   47.28  351 |   47.78  351 |   55.02  328  SWAC
 353  Presbyterian            =  46.95    0  10   69.04( 243)    0   0  |    0   0  |   47.06  352 |   47.09  352 |   46.17  353 |   40.80  362  BIG SOUTH
 354  Delaware State          =  45.93    1  10   74.41( 114)    0   0  |    0   1  |   45.58  354 |   46.70  353 |   45.97  355 |   52.40  344  MEAC
 355  Texas Southern          =  45.40    0  13   81.78(  26)    0   3  |    0   3  |   45.08  356 |   45.74  355 |   46.15  354 |   49.46  352  SWAC
 356  Bellarmine              =  45.23    0  10   77.19(  65)    0   2  |    0   2  |   45.23  355 |   45.06  356 |   45.52  356 |   39.52  363  ATLANTIC SUN
 357  Charleston Southern     =  44.48    1  13   70.01( 210)    0   0  |    0   0  |   44.24  357 |   44.70  357 |   45.10  358 |   51.21  350  BIG SOUTH
 358  Chicago State           =  44.20    1  12   71.42( 181)    0   1  |    0   1  |   43.89  358 |   44.31  358 |   45.30  357 |   48.69  353  NEC
 359  Prairie View A&M        =  43.27    0   6   80.32(  42)    0   1  |    0   1  |   43.16  359 |   43.02  359 |   44.22  359 |   43.39  359  SWAC
 360  Niagara                 =  42.31    1  10   64.31( 335)    0   1  |    0   1  |   41.97  360 |   42.60  360 |   43.21  361 |   44.87  358  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 20
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.55]                                               [  3.54]       [  3.53]       [  3.67]       [  3.03]
 361  LSU New Orleans         =  41.74    0  13   68.26( 265)    0   0  |    0   1  |   41.12  361 |   42.39  361 |   43.23  360 |   42.79  360  SOUTHLAND
 362  Mississippi Valley Stat =  38.44    0  13   67.34( 290)    0   0  |    0   0  |   37.79  362 |   39.38  362 |   39.48  363 |   41.95  361  SWAC
 363  Wagner                  =  38.24    0  10   74.64( 110)    0   0  |    0   3  |   37.62  363 |   38.82  363 |   39.81  362 |   48.40  354  NEC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.50     16   South Carolina
   2  BIG TEN                     96.80     18   Michigan
   3  ACC                         89.94     18   Duke
   4  BIG 12                      88.88     16   TCU
   5  BIG EAST                    84.57     11   UConn
   6  PAC-12                      76.21      9   Oregon State
   7  IVY                         75.25      8   Columbia
   8  A10                         75.04     14   Rhode Island
   9  AMERICAN                    74.33     13   South Florida
  10  WCC                         71.40     10   Portland
  11  SUN BELT                    70.86     14   James Madison
  12  BIG SKY                     70.25     11   Montana State
  13  MVC                         69.80     11   Murray State
  14  MOUNTAIN WEST               69.61     10   UNLV
  15  CUSA                        69.59     10   Missouri State
  16  MAC                         69.53     12   Miami (OH)
  17  SUMMIT                      68.98      8   South Dakota State
  18  UAC                         68.79      9   Abilene Christian
  19  CAA                         67.73     13   Monmouth
  20  AM. EAST                    67.26      9   Binghamton
  21  BIG WEST                    65.98     12   California Baptist
  22  HORIZON                     65.92     12   Green Bay
  23  SOCON                       65.53      9   Chattanooga
  24  PATRIOT                     63.49     10   Army
  25  OVC                         62.03      9   Southern Indiana
  26  ATLANTIC SUN                60.65      8   Florida Gulf Coast
  27  SOUTHLAND                   59.95     12   East Texas A&M
  28  METRO                       59.72     13   Fairfield
  29  BIG SOUTH                   58.31      9   High Point
  30  MEAC                        55.17      8   Howard
  31  SWAC                        53.23     12   Southern
  32  NEC                         52.93      9   Fairleigh Dickinson
```
