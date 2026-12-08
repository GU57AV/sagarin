# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-06. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 06 Sunday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.62 = 8.6 points. The chance of winning is about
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
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
   1  LSU                     = 122.58   11   0   67.23( 278)    0   0  |    3   0  |  122.97    1 |  122.09    1 |  121.77    1 |  115.86    4  SEC
   2  South Carolina          = 120.12   11   0   92.79(   3)    5   0  |    7   0  |  120.29    2 |  119.96    2 |  119.72    2 |  119.73    1  SEC
   3  Michigan                = 117.83    9   0   79.25(  47)    2   0  |    4   0  |  117.93    3 |  117.80    3 |  117.45    3 |  111.42    6  BIG TEN
   4  Texas                   = 115.82   10   0   78.89(  50)    3   0  |    3   0  |  115.62    4 |  116.28    4 |  115.82    4 |  117.03    2  SEC
   5  UConn                   = 115.64    7   3  101.47(   1)    4   3  |    4   3  |  115.61    5 |  115.85    5 |  115.38    5 |  112.22    5  BIG EAST
   6  USC                     = 110.81    8   1   84.41(  12)    2   1  |    3   1  |  111.24    6 |  110.60    6 |  109.39    6 |  101.90   12  BIG TEN
   7  UCLA                    = 107.70    9   0   81.14(  33)    1   0  |    4   0  |  107.65    7 |  107.56    7 |  108.15    7 |  116.80    3  BIG TEN
   8  Kentucky                = 106.68   10   0   67.97( 262)    0   0  |    2   0  |  106.63    9 |  107.07    8 |  106.19    8 |  103.52    9  SEC
   9  Notre Dame              = 106.49    9   0   78.62(  52)    1   0  |    3   0  |  106.70    8 |  106.51    9 |  105.56    9 |  104.00    8  ACC
  10  Duke                    = 105.25    6   3   82.50(  25)    0   2  |    1   3  |  105.40   10 |  105.24   10 |  104.63   11 |   99.79   18  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
  11  Iowa                    = 104.90    9   1   79.51(  43)    2   1  |    2   1  |  104.91   11 |  104.90   11 |  104.88   10 |  102.77   10  BIG TEN
  12  TCU                     = 104.69   11   1   68.91( 247)    0   1  |    1   1  |  104.78   12 |  104.80   12 |  104.13   12 |  101.73   13  BIG 12
  13  Louisville              = 104.22   11   1   67.16( 281)    1   1  |    1   1  |  104.37   13 |  103.99   13 |  104.01   13 |  104.88    7  ACC
  14  Illinois                = 103.79    7   0   72.71( 165)    0   0  |    1   0  |  104.25   14 |  103.27   16 |  102.75   15 |   96.42   24  BIG TEN
  15  Maryland                = 103.53    7   2   77.01(  74)    0   2  |    1   2  |  103.68   15 |  103.59   15 |  102.78   14 |  100.13   15  BIG TEN
  16  Oklahoma                = 103.35    8   2   73.06( 155)    0   1  |    2   2  |  103.47   16 |  103.62   14 |  102.32   16 |  100.12   16  SEC
  17  Vanderbilt              = 102.43    9   2   65.73( 311)    0   2  |    0   2  |  102.49   17 |  102.62   17 |  101.84   17 |   98.11   21  SEC
  18  Ohio State              = 102.21    8   2   75.94(  96)    0   2  |    1   2  |  102.29   18 |  102.29   18 |  101.69   18 |  100.52   14  BIG TEN
  19  Tennessee               = 102.09    9   2   73.09( 153)    0   1  |    0   2  |  102.22   19 |  102.09   19 |  101.49   19 |   95.94   27  SEC
  20  Nebraska                = 101.46    8   1   66.26( 299)    0   1  |    0   1  |  101.81   20 |  101.20   20 |  100.42   20 |   96.42   25  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
  21  Washington              =  99.23    8   1   74.65( 120)    1   1  |    1   1  |   99.55   21 |   98.43   22 |   99.30   21 |   96.02   26  BIG TEN
  22  Oklahoma State          =  98.41    9   3   71.82( 192)    0   2  |    1   2  |   98.35   23 |   98.54   21 |   98.42   22 |   90.12   43  BIG 12
  23  Baylor                  =  98.36   10   1   67.18( 279)    0   1  |    0   1  |   98.60   22 |   98.09   23 |   97.83   24 |   93.86   30  BIG 12
  24  Michigan State          =  97.91    9   1   66.82( 292)    0   0  |    0   1  |   97.96   24 |   97.85   24 |   97.83   23 |   97.97   23  BIG TEN
  25  Minnesota               =  97.60   10   0   76.67(  82)    0   0  |    0   0  |   97.61   25 |   97.54   25 |   97.65   25 |  102.07   11  BIG TEN
  26  North Carolina          =  97.13    8   3   83.29(  20)    0   3  |    1   3  |   97.09   26 |   97.36   26 |   96.86   28 |   98.79   20  ACC
  27  West Virginia           =  96.47    9   1   76.39(  85)    0   1  |    0   1  |   96.37   28 |   96.39   27 |   97.02   27 |   99.69   19  BIG 12
  28  Ole Miss                =  96.37    8   1   68.39( 251)    0   1  |    1   1  |   96.37   27 |   95.94   30 |   97.16   26 |   98.01   22  SEC
  29  Virginia Tech           =  96.25   10   0   73.24( 150)    3   0  |    3   0  |   96.28   29 |   96.20   28 |   96.18   30 |  100.07   17  ACC
  30  Alabama                 =  96.09   10   2   61.37( 348)    0   0  |    0   1  |   96.00   30 |   96.16   29 |   96.38   29 |   90.31   42  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
  31  Mississippi State       =  95.64    9   1   71.57( 197)    0   1  |    2   1  |   95.69   31 |   95.89   31 |   94.94   32 |   92.79   33  SEC
  32  NC State                =  95.63    8   3   81.04(  35)    0   2  |    0   3  |   95.68   32 |   95.53   32 |   95.60   31 |   94.82   29  ACC
  33  Oregon                  =  92.78    9   3   77.34(  68)    0   1  |    1   2  |   92.73   34 |   92.54   33 |   93.42   33 |   91.82   35  BIG TEN
  34  Miami                   =  92.56   10   1   66.16( 301)    0   1  |    0   1  |   92.85   33 |   91.68   35 |   92.96   34 |   91.57   37  ACC
  35  Arizona State           =  92.26   10   0   67.37( 273)    0   0  |    0   0  |   92.30   35 |   92.24   34 |   92.09   35 |   91.75   36  BIG 12
  36  Butler                  =  91.45   11   0   68.08( 258)    0   0  |    0   0  |   91.66   36 |   91.31   37 |   90.75   36 |   86.79   50  BIG EAST
  37  Indiana                 =  91.24    9   2   71.85( 191)    0   0  |    0   1  |   91.46   37 |   91.36   36 |   90.11   38 |   85.53   56  BIG TEN
  38  Clemson                 =  90.40   10   2   66.18( 300)    0   2  |    0   2  |   90.48   39 |   90.42   38 |   90.00   39 |   90.74   40  ACC
  39  California              =  90.38   10   0   70.02( 230)    0   0  |    0   0  |   90.59   38 |   90.27   39 |   89.69   40 |   93.15   31  ACC
  40  Iowa State              =  89.78   10   1   66.31( 297)    0   1  |    0   1  |   89.64   40 |   89.64   41 |   90.66   37 |   92.66   34  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
  41  St. John's              =  89.29    7   3   75.42( 110)    0   2  |    0   2  |   89.45   41 |   89.53   42 |   88.13   49 |   82.13   74  BIG EAST
  42  Georgia                 =  89.28    8   3   71.59( 196)    0   0  |    0   2  |   89.23   43 |   89.35   43 |   89.33   42 |   88.01   44  SEC
  43  BYU                     =  89.24    9   2   71.42( 200)    0   0  |    0   0  |   89.31   42 |   89.20   44 |   89.04   43 |   85.03   59  BIG 12
  44  Syracuse                =  89.16    9   1   72.13( 181)    1   0  |    2   0  |   89.09   44 |   89.08   45 |   89.57   41 |   93.08   32  ACC
  45  Columbia                =  88.74    8   3   81.69(  29)    0   3  |    0   3  |   88.70   45 |   88.90   46 |   88.60   45 |   91.48   38  IVY
  46  Virginia                =  88.59    7   4   75.48( 107)    0   1  |    0   2  |   88.46   47 |   89.81   40 |   86.89   55 |   83.99   64  ACC
  47  Princeton               =  88.53    8   3   83.48(  16)    0   1  |    1   1  |   88.50   46 |   88.50   47 |   88.68   44 |   90.49   41  IVY
  48  Colorado                =  88.36   10   0   71.02( 209)    0   0  |    2   0  |   88.35   49 |   88.40   48 |   88.30   46 |   95.55   28  BIG 12
  49  Villanova               =  88.28    6   5   83.33(  17)    0   2  |    0   3  |   88.28   50 |   88.34   49 |   88.20   48 |   86.91   48  BIG EAST
  50  Wisconsin               =  88.28    7   4   71.31( 203)    0   1  |    0   2  |   88.45   48 |   88.27   51 |   87.59   50 |   80.35   89  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
  51  South Dakota State      =  88.19    5   4   86.47(   7)    0   3  |    0   3  |   88.14   51 |   88.28   50 |   88.26   47 |   87.05   47  SUMMIT
  52  Utah                    =  87.48    8   2   68.13( 256)    0   1  |    0   2  |   87.52   52 |   87.41   53 |   87.45   51 |   85.22   58  BIG 12
  53  Texas Tech              =  87.35    8   2   72.20( 177)    0   0  |    0   1  |   87.41   53 |   87.18   54 |   87.40   52 |   90.83   39  BIG 12
  54  Rhode Island            =  87.35    4   4   81.10(  34)    0   0  |    0   3  |   87.35   54 |   87.53   52 |   86.99   53 |   82.69   71  A10
  55  Fairfield               =  86.92    6   3   81.90(  28)    0   0  |    1   2  |   86.92   56 |   86.86   56 |   86.99   54 |   85.66   53  METRO
  56  Harvard                 =  86.72    8   5   81.66(  30)    0   2  |    1   3  |   87.04   55 |   86.19   58 |   86.31   56 |   85.31   57  IVY
  57  Rutgers                 =  86.62   10   2   66.99( 288)    0   1  |    1   1  |   86.65   57 |   86.76   57 |   86.21   57 |   83.33   68  BIG TEN
  58  Kansas                  =  86.06    7   3   75.50( 106)    0   2  |    0   2  |   86.17   58 |   85.87   59 |   85.94   58 |   86.83   49  BIG 12
  59  Florida                 =  86.05    6   4   76.68(  81)    0   0  |    0   2  |   85.80   59 |   86.97   55 |   85.46   59 |   83.84   65  SEC
  60  Auburn                  =  85.15    9   2   75.61(  99)    0   0  |    1   1  |   85.17   60 |   85.25   61 |   84.83   62 |   87.23   46  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
  61  Kansas State            =  84.88    9   3   72.73( 164)    0   1  |    0   3  |   84.83   62 |   84.77   62 |   85.24   60 |   85.85   52  BIG 12
  62  Idaho                   =  84.78    6   1   72.27( 175)    0   0  |    0   0  |   84.54   66 |   85.42   60 |   84.63   63 |   82.36   73  BIG SKY
  63  Miami (OH)              =  84.77    7   1   69.55( 236)    0   0  |    0   0  |   84.90   61 |   84.63   65 |   84.49   64 |   84.36   63  MAC
  64  Florida State           =  84.68    9   2   70.53( 216)    0   1  |    0   1  |   84.81   63 |   84.56   66 |   84.34   65 |   83.74   66  ACC
  65  Montana State           =  84.59    2   3   84.54(  10)    0   2  |    0   2  |   84.67   64 |   84.67   63 |   84.10   66 |   79.81   94  BIG SKY
  66  Green Bay               =  84.48    6   3   79.65(  41)    0   2  |    1   2  |   84.57   65 |   84.64   64 |   83.75   68 |   82.62   72  HORIZON
  67  Richmond                =  84.47    9   2   70.03( 229)    0   0  |    1   1  |   84.38   67 |   84.40   67 |   85.00   61 |   86.34   51  A10
  68  James Madison           =  83.70    6   5   73.09( 154)    0   0  |    0   2  |   83.69   68 |   83.64   68 |   83.84   67 |   81.24   83  SUN BELT
  69  UNLV                    =  83.44    4   5   82.35(  27)    0   2  |    0   4  |   83.50   69 |   83.43   69 |   83.23   70 |   80.11   91  MOUNTAIN WEST
  70  Rice                    =  83.30    9   1   68.21( 254)    0   0  |    0   1  |   83.33   70 |   83.41   70 |   82.95   72 |   87.74   45  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
  71  Murray State            =  83.28    6   4   72.10( 183)    0   0  |    0   2  |   83.27   71 |   83.23   71 |   83.40   69 |   78.71  103  MVC
  72  Seton Hall              =  83.00    5   6   84.43(  11)    0   2  |    1   4  |   82.99   74 |   82.89   73 |   83.22   71 |   82.12   75  BIG EAST
  73  Illinois State          =  82.93    8   2   72.10( 184)    0   0  |    0   0  |   82.99   73 |   82.98   72 |   82.60   74 |   81.36   82  MVC
  74  Louisiana Tech          =  82.63    5   3   71.94( 187)    0   0  |    0   2  |   82.65   75 |   82.73   74 |   82.34   76 |   80.95   86  SUN BELT
  75  Georgia Tech            =  82.60    6   5   78.24(  59)    0   1  |    1   5  |   82.53   77 |   82.59   76 |   82.88   73 |   81.91   77  ACC
  76  Pennsylvania            =  82.59    7   3   75.76(  98)    0   1  |    0   2  |   82.61   76 |   82.72   75 |   82.24   77 |   83.47   67  IVY
  77  Santa Clara             =  82.47    7   2   75.26( 111)    0   0  |    0   1  |   82.47   79 |   82.48   77 |   82.46   75 |   85.65   54  WCC
  78  Saint Joseph's          =  82.42    4   4   84.89(   9)    0   2  |    0   3  |   82.50   78 |   82.41   78 |   82.12   78 |   81.89   78  A10
  79  Tulane                  =  82.14    7   1   64.55( 328)    0   0  |    0   1  |   82.20   80 |   82.40   79 |   81.41   81 |   79.90   93  AMERICAN
  80  Portland                =  81.93    5   3   71.00( 210)    0   0  |    0   1  |   82.06   81 |   81.91   81 |   81.40   82 |   75.97  122  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
  81  South Florida           =  81.86    8   3   72.79( 162)    0   0  |    0   0  |   81.86   84 |   82.10   80 |   81.37   85 |   83.09   69  AMERICAN
  82  Temple                  =  81.83    7   1   77.38(  67)    0   0  |    1   0  |   81.90   83 |   81.80   83 |   81.60   80 |   84.76   61  AMERICAN
  83  Missouri                =  81.82    8   3   67.10( 284)    0   0  |    0   0  |   81.98   82 |   81.72   85 |   81.32   86 |   79.49   98  SEC
  84  Pittsburgh              =  81.79    7   2   58.50( 358)    0   0  |    0   0  |   83.06   72 |   79.92   94 |   79.84   93 |   68.52  205  ACC
  85  Davidson                =  81.71    4   6   76.90(  75)    0   1  |    0   4  |   81.63   86 |   81.90   82 |   81.74   79 |   75.15  129  A10
  86  Abilene Christian       =  81.67    6   1   69.67( 233)    0   1  |    0   1  |   81.78   85 |   81.80   84 |   80.92   88 |   80.92   87  UAC
  87  George Mason            =  81.39    8   4   76.35(  87)    0   1  |    0   2  |   81.43   87 |   81.30   88 |   81.38   84 |   83.03   70  A10
  88  Loyola Marymount        =  81.24    7   1   69.24( 242)    0   0  |    0   0  |   81.34   88 |   81.39   87 |   80.56   89 |   81.37   81  WCC
  89  Creighton               =  81.05    6   3   78.31(  56)    0   1  |    0   1  |   81.02   89 |   81.65   86 |   80.05   92 |   82.06   76  BIG EAST
  90  Gonzaga                 =  80.89    6   5   76.27(  89)    0   0  |    0   2  |   80.80   90 |   80.81   89 |   81.39   83 |   80.13   90  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
  91  Houston                 =  80.60    9   1   60.41( 352)    0   1  |    0   1  |   80.75   91 |   80.39   91 |   80.39   91 |   79.71   95  BIG 12
  92  North Dakota State      =  80.49    2   5   78.95(  49)    0   0  |    0   1  |   80.40   93 |   80.43   90 |   81.00   87 |   76.63  117  SUMMIT
  93  Georgetown              =  80.33    6   5   71.71( 194)    0   0  |    0   2  |   80.48   92 |   79.93   92 |   80.44   90 |   76.11  121  BIG EAST
  94  Arizona                 =  79.76    7   2   76.63(  83)    0   2  |    0   2  |   79.80   95 |   79.82   95 |   79.47   97 |   84.90   60  BIG 12
  95  Arkansas                =  79.72    9   1   65.84( 309)    0   0  |    0   0  |   80.15   94 |   78.84   98 |   79.55   96 |   81.78   80  SEC
  96  Oregon State            =  79.54    5   4   76.75(  80)    0   1  |    1   1  |   79.51   96 |   79.55   96 |   79.63   94 |   79.49   99  PAC-12
  97  Stanford                =  79.35    6   5   80.85(  37)    0   1  |    0   2  |   79.05   97 |   79.92   93 |   79.60   95 |   84.55   62  ACC
  98  Fresno State            =  78.92    7   1   68.79( 248)    0   0  |    0   1  |   78.96   99 |   78.86   97 |   78.86   98 |   79.56   96  PAC-12
  99  Missouri State          =  78.76    7   3   72.12( 182)    0   1  |    0   1  |   79.01   98 |   78.68  101 |   77.85  105 |   78.99  102  CUSA
 100  Marshall                =  78.76    6   3   75.23( 112)    0   2  |    0   2  |   78.82  101 |   78.79   99 |   78.44  101 |   81.85   79  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 101  Army                    =  78.74    6   3   76.06(  94)    0   0  |    0   1  |   78.96  100 |   78.78  100 |   77.72  107 |   78.10  107  PATRIOT
 102  Xavier                  =  78.16    6   4   74.29( 127)    0   0  |    0   1  |   78.29  102 |   78.30  102 |   77.34  111 |   74.98  132  BIG EAST
 103  Colorado State          =  78.15    6   3   64.82( 323)    0   0  |    0   0  |   78.04  104 |   78.22  104 |   78.52  100 |   76.34  118  PAC-12
 104  Marquette               =  78.14    5   6   78.27(  58)    0   2  |    0   4  |   78.19  103 |   78.22  103 |   77.77  106 |   77.06  112  BIG EAST
 105  Memphis                 =  77.87    6   2   77.30(  69)    0   1  |    1   2  |   77.91  105 |   78.06  105 |   77.37  110 |   80.36   88  AMERICAN
 106  Purdue                  =  77.81    6   3   69.99( 231)    0   1  |    0   1  |   77.73  107 |   77.56  110 |   78.63   99 |   81.20   84  BIG TEN
 107  Northwestern            =  77.67    6   5   75.53( 104)    0   0  |    1   1  |   77.65  110 |   77.56  109 |   77.99  103 |   76.82  114  BIG TEN
 108  Wake Forest             =  77.67    7   4   66.72( 293)    0   0  |    0   1  |   77.72  108 |   77.30  111 |   78.15  102 |   75.33  128  ACC
 109  California Baptist      =  77.64    6   3   72.32( 173)    0   0  |    0   0  |   77.75  106 |   77.87  106 |   76.71  118 |   77.19  110  BIG WEST
 110  DePaul                  =  77.59    9   3   67.26( 276)    0   1  |    0   2  |   77.66  109 |   77.63  108 |   77.22  113 |   77.15  111  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 111  UC Irvine               =  77.48    5   3   69.28( 241)    0   1  |    0   1  |   77.55  112 |   77.08  115 |   77.92  104 |   76.80  115  BIG WEST
 112  Massachusetts           =  77.44    3   6   80.13(  39)    0   2  |    0   2  |   77.60  111 |   77.25  112 |   77.12  114 |   74.17  137  MAC
 113  UC San Diego            =  77.30    5   2   71.95( 186)    0   1  |    0   1  |   77.08  117 |   77.80  107 |   77.32  112 |   78.46  104  BIG WEST
 114  San Francisco           =  77.22    7   1   70.25( 223)    0   0  |    0   1  |   77.52  113 |   76.61  119 |   77.05  115 |   81.00   85  WCC
 115  Grand Canyon            =  77.22    6   3   74.30( 126)    0   0  |    1   0  |   77.41  114 |   77.21  113 |   76.39  122 |   79.45  100  MOUNTAIN WEST
 116  Middle Tennessee        =  77.18    7   3   74.74( 119)    0   1  |    0   1  |   77.08  118 |   77.16  114 |   77.63  109 |   79.53   97  CUSA
 117  Liberty                 =  76.97    3   4   78.00(  61)    0   0  |    0   1  |   77.36  115 |   76.46  123 |   76.29  123 |   72.92  155  CUSA
 118  Monmouth                =  76.97    6   3   70.96( 211)    0   1  |    0   1  |   77.34  116 |   76.88  116 |   75.54  132 |   74.74  135  CAA
 119  Texas State             =  76.76   10   0   59.78( 356)    0   0  |    0   0  |   76.93  120 |   76.72  117 |   76.08  126 |   76.27  120  PAC-12
 120  UC Santa Barbara        =  76.75    6   2   65.96( 305)    0   0  |    0   1  |   77.02  119 |   76.47  122 |   76.15  124 |   75.64  125  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 121  Texas A&M               =  76.66    9   1   61.52( 346)    0   0  |    0   1  |   76.47  124 |   76.56  120 |   77.64  108 |   85.57   55  SEC
 122  Southern Indiana        =  76.61    1   7   87.37(   6)    0   2  |    0   3  |   76.76  121 |   76.17  127 |   76.81  117 |   70.42  182  OVC
 123  Southern Miss           =  76.56    7   2   67.68( 265)    0   0  |    0   1  |   76.40  125 |   76.71  118 |   76.99  116 |   76.78  116  SUN BELT
 124  Northern Colorado       =  76.50    4   3   79.41(  45)    0   1  |    0   2  |   76.54  123 |   76.32  125 |   76.65  119 |   76.87  113  BIG SKY
 125  UIC                     =  76.42    8   2   71.18( 206)    0   1  |    0   2  |   76.39  126 |   76.51  121 |   76.40  121 |   79.12  101  MVC
 126  San Diego State         =  76.15    4   6   74.16( 129)    0   0  |    0   2  |   76.12  127 |   76.22  126 |   76.13  125 |   75.73  123  PAC-12
 127  SMU                     =  76.12    8   4   70.51( 217)    0   0  |    1   2  |   76.12  128 |   76.34  124 |   75.70  130 |   75.63  126  ACC
 128  High Point              =  75.94    5   5   69.42( 238)    0   0  |    0   0  |   76.57  122 |   74.70  141 |   75.56  131 |   70.91  176  BIG SOUTH
 129  St. Thomas              =  75.85    4   3   75.00( 117)    0   1  |    0   1  |   75.91  129 |   75.77  128 |   75.77  129 |   73.69  146  SUMMIT
 130  North Texas             =  75.75    5   2   67.03( 287)    0   1  |    0   1  |   75.61  131 |   75.63  129 |   76.54  120 |   78.20  106  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 131  Cincinnati              =  75.53    7   4   71.80( 193)    0   1  |    0   1  |   75.50  132 |   75.43  130 |   75.86  128 |   78.34  105  BIG 12
 132  Ball State              =  75.32    2   7   83.17(  21)    0   3  |    0   3  |   75.31  135 |   75.02  135 |   75.93  127 |   74.06  139  MAC
 133  Elon                    =  75.25    4   4   76.23(  90)    0   0  |    0   2  |   75.36  134 |   75.00  136 |   75.22  134 |   71.73  169  CAA
 134  Washington State        =  75.21    3   6   83.01(  22)    0   1  |    0   3  |   75.63  130 |   74.70  140 |   74.36  141 |   71.46  171  PAC-12
 135  Jacksonville            =  75.20    2   3   76.32(  88)    0   0  |    0   1  |   75.24  136 |   75.19  131 |   75.07  135 |   72.53  160  ATLANTIC SUN
 136  Belmont                 =  75.14    3   7   82.61(  24)    0   2  |    0   5  |   75.15  137 |   75.16  132 |   75.06  136 |   74.99  131  MVC
 137  Florida Gulf Coast      =  75.10    4   5   77.53(  64)    0   2  |    0   3  |   75.36  133 |   74.91  137 |   74.34  142 |   72.34  162  ATLANTIC SUN
 138  Toledo                  =  75.05    5   4   73.61( 142)    0   2  |    0   2  |   75.12  138 |   75.11  133 |   74.61  138 |   74.91  133  MAC
 139  Tulsa                   =  74.89    6   2   59.92( 355)    1   0  |    1   0  |   74.72  141 |   75.03  134 |   75.36  133 |   74.09  138  AMERICAN
 140  Coastal Carolina        =  74.88    4   4   72.52( 169)    0   0  |    0   2  |   74.98  140 |   74.90  138 |   74.42  140 |   72.52  161  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 141  Lehigh                  =  74.86    4   5   77.22(  71)    0   1  |    0   1  |   75.07  139 |   74.77  139 |   74.14  144 |   72.54  159  PATRIOT
 142  UTSA                    =  74.23    4   4   75.42( 109)    0   1  |    0   1  |   74.19  143 |   74.15  144 |   74.54  139 |   75.45  127  AMERICAN
 143  UC Davis                =  74.21    4   5   74.15( 130)    0   0  |    0   0  |   74.22  142 |   74.28  142 |   74.06  145 |   72.07  165  MOUNTAIN WEST
 144  UCF                     =  74.04    9   3   66.15( 302)    0   0  |    0   0  |   73.98  145 |   74.10  145 |   74.20  143 |   77.24  109  BIG 12
 145  South Dakota            =  74.02    5   3   67.57( 267)    0   0  |    0   0  |   73.96  146 |   74.19  143 |   74.00  146 |   73.75  144  SUMMIT
 146  Boston College          =  73.83    6   5   73.17( 152)    0   0  |    1   2  |   74.10  144 |   72.66  156 |   74.87  137 |   73.27  151  ACC
 147  Pepperdine              =  73.64    4   4   72.43( 171)    0   0  |    0   1  |   73.67  147 |   73.61  146 |   73.54  147 |   73.23  152  WCC
 148  Youngstown State        =  73.42    3   4   70.74( 213)    0   0  |    0   1  |   73.45  149 |   73.60  147 |   72.95  151 |   69.50  194  HORIZON
 149  George Washington       =  73.38    4   5   73.82( 140)    0   0  |    0   1  |   73.48  148 |   73.43  148 |   72.86  153 |   72.26  164  A10
 150  Idaho State             =  73.32    6   4   70.15( 228)    0   0  |    0   1  |   73.31  150 |   73.34  149 |   73.29  148 |   73.50  148  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 151  Binghamton              =  73.07    7   4   74.42( 125)    0   0  |    0   0  |   73.07  153 |   73.04  152 |   73.16  150 |   76.31  119  AM. EAST
 152  Towson                  =  73.04    4   4   77.62(  63)    0   2  |    0   3  |   73.18  151 |   73.14  151 |   72.26  161 |   71.12  173  CAA
 153  Drexel                  =  73.03    5   4   72.64( 166)    0   0  |    0   1  |   72.91  158 |   73.24  150 |   73.17  149 |   72.78  156  CAA
 154  Eastern Washington      =  72.92    3   4   75.48( 108)    0   0  |    0   0  |   73.16  152 |   72.59  157 |   72.49  157 |   70.12  189  BIG SKY
 155  Dayton                  =  72.88    5   4   74.17( 128)    0   0  |    0   1  |   72.94  157 |   72.83  154 |   72.70  156 |   73.88  141  A10
 156  Stony Brook             =  72.83    5   2   70.37( 219)    0   0  |    0   1  |   72.95  156 |   72.74  155 |   72.46  158 |   73.28  150  CAA
 157  App State               =  72.80    5   3   71.86( 190)    0   0  |    0   0  |   72.91  159 |   72.90  153 |   72.15  163 |   73.87  142  SUN BELT
 158  VCU                     =  72.78    6   4   67.06( 286)    0   1  |    0   2  |   72.96  155 |   72.59  158 |   72.35  160 |   71.02  175  A10
 159  Sacramento State        =  72.69    5   3   65.64( 313)    0   0  |    0   0  |   73.01  154 |   72.16  163 |   72.24  162 |   70.17  187  BIG WEST
 160  Boise State             =  72.41    4   5   69.59( 234)    0   0  |    0   0  |   72.36  161 |   72.25  161 |   72.89  152 |   70.54  181  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 161  UMBC                    =  72.38    4   5   69.32( 240)    0   0  |    0   0  |   72.53  160 |   72.31  160 |   71.89  170 |   67.81  214  AM. EAST
 162  Howard                  =  72.31    4   7   74.15( 131)    0   0  |    0   1  |   72.31  162 |   72.41  159 |   72.15  164 |   69.13  196  MEAC
 163  Chattanooga             =  72.28    5   3   64.89( 321)    0   0  |    0   0  |   72.25  163 |   72.08  165 |   72.84  154 |   68.98  199  SOCON
 164  Ohio                    =  72.15    3   3   74.55( 123)    0   0  |    0   1  |   72.16  164 |   72.20  162 |   71.99  167 |   73.34  149  MAC
 165  Duquesne                =  72.03    8   1   65.31( 317)    0   1  |    0   1  |   72.14  165 |   71.34  174 |   72.83  155 |   77.37  108  A10
 166  Northern Iowa           =  71.75    1   7   83.31(  19)    0   1  |    0   2  |   71.67  168 |   71.77  167 |   72.05  166 |   70.07  190  MVC
 167  Radford                 =  71.74    5   3   74.52( 124)    0   1  |    0   2  |   71.76  166 |   71.80  166 |   71.55  175 |   75.67  124  BIG SOUTH
 168  Austin Peay             =  71.70    3   3   65.84( 308)    0   0  |    0   0  |   71.70  167 |   71.75  168 |   71.61  174 |   68.82  200  UAC
 169  Southern Utah           =  71.69    3   4   72.60( 167)    0   0  |    0   0  |   71.65  169 |   72.12  164 |   71.08  179 |   68.38  209  BIG SKY
 170  Providence              =  71.62    3   7   72.30( 174)    0   1  |    0   2  |   71.59  171 |   71.41  172 |   72.11  165 |   67.23  219  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 171  Troy                    =  71.59    3   5   74.11( 133)    0   1  |    0   2  |   71.46  173 |   71.69  169 |   71.99  168 |   73.77  143  SUN BELT
 172  New Mexico              =  71.59    2   6   75.98(  95)    0   0  |    0   2  |   71.55  172 |   71.58  171 |   71.79  171 |   70.20  186  MOUNTAIN WEST
 173  Central Arkansas        =  71.57    2   5   75.03( 116)    0   1  |    0   1  |   71.46  174 |   71.62  170 |   71.95  169 |   68.50  206  UAC
 174  La Salle                =  71.51    3   5   79.19(  48)    0   0  |    1   1  |   71.59  170 |   71.39  173 |   71.40  176 |   73.71  145  A10
 175  Charleston              =  71.34    4   2   70.75( 212)    0   1  |    0   2  |   71.21  179 |   71.10  180 |   72.36  159 |   80.03   92  CAA
 176  Maine                   =  71.26    5   5   74.94( 118)    0   2  |    0   3  |   71.23  177 |   71.26  176 |   71.35  177 |   74.05  140  AM. EAST
 177  Hawai'i                 =  71.24    2   7   80.09(  40)    0   0  |    0   3  |   71.16  180 |   71.15  179 |   71.73  172 |   72.06  166  MOUNTAIN WEST
 178  Furman                  =  71.22    5   4   68.02( 260)    0   0  |    0   0  |   71.21  178 |   70.99  182 |   71.69  173 |   68.43  208  SOCON
 179  New Mexico State        =  71.20    6   4   67.87( 263)    0   0  |    0   0  |   71.28  175 |   71.30  175 |   70.66  183 |   67.50  217  CUSA
 180  East Tennessee State    =  71.12    7   3   66.33( 296)    0   1  |    0   2  |   71.23  176 |   71.26  177 |   70.37  185 |   72.30  163  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 181  San Diego               =  70.86    6   4   69.89( 232)    0   0  |    0   1  |   70.99  181 |   71.02  181 |   69.99  188 |   70.41  183  WCC
 182  Saint Louis             =  70.78    7   4   66.98( 289)    0   0  |    0   0  |   70.63  182 |   71.16  178 |   70.73  181 |   70.59  178  A10
 183  Vermont                 =  70.52    5   4   70.21( 225)    0   0  |    0   1  |   70.50  184 |   70.29  185 |   71.01  180 |   75.04  130  AM. EAST
 184  Holy Cross              =  70.48    4   4   74.12( 132)    0   0  |    0   0  |   70.50  183 |   70.39  183 |   70.56  184 |   72.63  158  PATRIOT
 185  Utah Valley             =  70.37    3   4   75.59( 100)    0   0  |    0   1  |   70.43  185 |   70.31  184 |   70.22  186 |   70.31  184  BIG WEST
 186  Arkansas State          =  70.21    2   7   71.32( 202)    0   0  |    0   0  |   70.05  187 |   70.04  187 |   71.21  178 |   68.07  211  SUN BELT
 187  Eastern Kentucky        =  70.15    5   3   65.22( 318)    0   1  |    0   1  |   70.14  186 |   70.16  186 |   70.17  187 |   73.65  147  UAC
 188  Air Force               =  69.93    3   6   70.32( 220)    0   0  |    0   0  |   69.98  188 |   69.92  188 |   69.73  191 |   66.13  226  MOUNTAIN WEST
 189  Southern Illinois       =  69.78    6   2   64.88( 322)    0   0  |    0   1  |   69.80  190 |   69.69  190 |   69.88  189 |   70.76  177  MVC
 190  Bradley                 =  69.78    5   5   70.30( 222)    0   0  |    0   2  |   69.77  191 |   69.80  189 |   69.73  192 |   71.07  174  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 191  Fairleigh Dickinson     =  69.57    5   5   72.87( 160)    0   4  |    0   4  |   69.88  189 |   69.06  195 |   69.18  195 |   72.73  157  NEC
 192  Charlotte               =  69.40    3   6   73.96( 135)    0   0  |    0   0  |   69.29  193 |   69.38  191 |   69.87  190 |   70.13  188  AMERICAN
 193  Sam Houston             =  69.36    3   3   75.50( 105)    0   0  |    0   1  |   69.32  192 |   69.31  192 |   69.60  193 |   72.97  154  CUSA
 194  Georgia Southern        =  69.20    1   6   68.00( 261)    0   0  |    0   0  |   68.98  196 |   68.91  198 |   70.69  182 |   66.36  225  SUN BELT
 195  Robert Morris           =  69.15    5   5   70.60( 215)    0   0  |    0   1  |   69.13  195 |   69.19  194 |   69.19  194 |   69.61  193  HORIZON
 196  Pacific                 =  69.06    3   5   75.19( 114)    0   1  |    0   1  |   69.15  194 |   68.97  196 |   68.83  201 |   70.06  191  WCC
 197  William & Mary          =  68.96    5   2   67.10( 283)    0   0  |    0   1  |   68.94  197 |   68.96  197 |   69.02  197 |   73.15  153  CAA
 198  Navy                    =  68.93    5   4   72.40( 172)    0   1  |    0   1  |   68.94  198 |   68.90  199 |   68.93  199 |   74.25  136  PATRIOT
 199  Western Illinois        =  68.36    4   3   64.73( 325)    0   1  |    0   1  |   68.03  202 |   68.73  200 |   69.10  196 |   71.51  170  OVC
 200  Bryant                  =  68.28    6   1   61.14( 351)    0   0  |    0   0  |   68.00  203 |   69.26  193 |   67.71  207 |   71.95  167  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 201  Old Dominion            =  68.28    3   6   72.97( 157)    0   0  |    0   2  |   68.16  200 |   68.20  201 |   68.94  198 |   70.57  179  SUN BELT
 202  Eastern Michigan        =  68.25    1   7   80.45(  38)    0   2  |    0   3  |   68.19  199 |   68.16  202 |   68.63  202 |   64.92  245  MAC
 203  Longwood                =  68.10    3   4   73.57( 143)    0   0  |    0   0  |   68.09  201 |   68.10  204 |   68.13  203 |   70.31  185  BIG SOUTH
 204  Penn State              =  68.00    1   9   81.55(  31)    0   2  |    0   3  |   67.88  206 |   67.82  207 |   68.85  200 |   69.42  195  BIG TEN
 205  Montana                 =  67.92    2   4   78.75(  51)    0   0  |    0   1  |   67.92  204 |   67.91  205 |   67.92  204 |   65.68  229  BIG SKY
 206  North Florida           =  67.83    5   4   71.23( 205)    0   0  |    0   0  |   67.89  205 |   68.14  203 |   66.99  212 |   68.60  204  ATLANTIC SUN
 207  Western Kentucky        =  67.78    4   3   67.34( 275)    0   1  |    0   1  |   67.83  208 |   67.89  206 |   67.36  209 |   66.49  223  CUSA
 208  Florida Atlantic        =  67.60    4   5   72.13( 180)    0   1  |    0   2  |   67.74  209 |   67.67  208 |   66.88  213 |   67.88  213  AMERICAN
 209  UT Arlington            =  67.57    3   4   66.98( 290)    0   1  |    0   1  |   67.85  207 |   66.80  217 |   67.77  206 |   65.36  238  UAC
 210  UNC Wilmington          =  67.31    4   2   62.55( 340)    0   0  |    0   0  |   67.42  210 |   67.35  209 |   66.76  216 |   63.66  257  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 211  Purdue Fort Wayne       =  67.14    4   5   67.49( 269)    0   0  |    0   0  |   67.05  212 |   67.06  212 |   67.65  208 |   67.60  216  HORIZON
 212  East Texas A&M          =  67.09    3   5   73.54( 145)    0   1  |    0   1  |   67.17  211 |   67.18  210 |   66.62  219 |   64.68  247  SOUTHLAND
 213  Delaware                =  67.03    3   6   73.92( 138)    0   0  |    0   3  |   66.95  213 |   67.12  211 |   67.18  211 |   63.03  265  CUSA
 214  Brown                   =  66.96    5   6   67.17( 280)    0   0  |    0   1  |   66.82  214 |   66.81  216 |   67.88  205 |   67.62  215  IVY
 215  Cleveland State         =  66.80    5   4   65.53( 314)    0   0  |    0   0  |   66.67  217 |   66.82  215 |   67.36  210 |   69.08  197  HORIZON
 216  North Alabama           =  66.80    4   3   73.90( 139)    0   1  |    0   3  |   66.77  215 |   66.90  213 |   66.76  215 |   71.87  168  UAC
 217  Drake                   =  66.76    3   7   73.74( 141)    0   1  |    0   2  |   66.70  216 |   66.90  214 |   66.76  217 |   65.23  241  MVC
 218  Iona                    =  66.55    5   5   66.89( 291)    0   1  |    0   1  |   66.58  218 |   66.72  218 |   66.12  221 |   64.78  246  METRO
 219  Western Michigan        =  66.38    3   4   70.30( 221)    0   0  |    0   1  |   66.57  219 |   65.80  222 |   66.63  218 |   65.37  236  MAC
 220  Bowling Green           =  66.16    3   5   67.85( 264)    0   0  |    0   0  |   66.27  220 |   66.04  219 |   65.85  224 |   65.72  228  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 221  Stephen F. Austin       =  65.88    2   4   73.02( 156)    0   0  |    0   0  |   65.90  221 |   65.32  230 |   66.83  214 |   68.62  202  SOUTHLAND
 222  St. Bonaventure         =  65.84    5   3   64.45( 329)    0   0  |    0   0  |   65.79  222 |   65.88  221 |   66.00  222 |   67.98  212  A10
 223  Siena                   =  65.66    6   5   65.51( 315)    0   0  |    0   1  |   65.71  223 |   65.74  223 |   65.26  233 |   66.89  220  METRO
 224  Milwaukee               =  65.62    3   8   72.57( 168)    0   0  |    0   1  |   65.70  224 |   65.70  224 |   65.15  235 |   62.11  277  HORIZON
 225  UAB                     =  65.61    2   5   70.63( 214)    0   0  |    0   1  |   65.48  225 |   66.04  220 |   65.38  230 |   65.37  237  AMERICAN
 226  Oakland                 =  65.44    4   4   75.55( 101)    0   1  |    0   2  |   65.46  227 |   65.42  228 |   65.41  229 |   69.02  198  HORIZON
 227  Nicholls                =  65.42    3   5   67.08( 285)    0   0  |    0   2  |   65.41  228 |   65.54  225 |   65.23  234 |   61.99  279  SOUTHLAND
 228  Akron                   =  65.40    3   7   78.59(  53)    0   2  |    0   3  |   65.47  226 |   65.53  226 |   64.88  237 |   63.92  254  MAC
 229  Lamar                   =  65.35    1   6   77.43(  66)    0   0  |    0   0  |   65.12  229 |   65.46  227 |   66.17  220 |   65.47  230  SOUTHLAND
 230  Florida International   =  65.12    2   5   66.05( 304)    0   0  |    0   1  |   65.04  230 |   65.01  233 |   65.66  225 |   63.54  259  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 231  Kent State              =  65.05    1   6   71.06( 208)    0   0  |    0   1  |   64.72  232 |   65.34  229 |   65.97  223 |   65.18  242  MAC
 232  Tarleton State          =  64.99    2   4   71.93( 189)    0   2  |    0   2  |   65.00  231 |   65.08  232 |   64.75  239 |   64.53  248  UAC
 233  McNeese                 =  64.64    2   7   74.05( 134)    0   1  |    0   1  |   64.53  235 |   64.48  236 |   65.42  228 |   68.24  210  SOUTHLAND
 234  Lindenwood              =  64.61    1   9   72.15( 179)    0   1  |    0   1  |   64.29  238 |   64.97  234 |   65.35  231 |   62.61  270  OVC
 235  Loyola Maryland         =  64.57    3   4   64.77( 324)    0   0  |    0   0  |   64.53  234 |   64.53  235 |   64.83  238 |   62.36  273  PATRIOT
 236  Loyola Chicago          =  64.55    3   7   73.29( 149)    0   0  |    0   1  |   64.41  236 |   64.47  237 |   65.29  232 |   65.27  240  A10
 237  Southern                =  64.53    0   9   95.12(   2)    0   4  |    0   6  |   64.16  243 |   65.09  231 |   65.08  236 |   65.12  244  SWAC
 238  UAlbany                 =  64.48    7   2   62.49( 341)    0   0  |    0   1  |   64.32  237 |   64.33  238 |   65.43  227 |   74.79  134  AM. EAST
 239  Cal State Fullerton     =  64.45    4   3   68.25( 253)    0   0  |    0   0  |   64.27  239 |   64.22  241 |   65.64  226 |   69.61  192  BIG WEST
 240  Kansas City             =  64.41    2   7   75.89(  97)    0   1  |    0   1  |   64.57  233 |   64.28  240 |   63.97  247 |   62.48  272  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 241  NJIT                    =  64.31    7   3   60.20( 354)    0   0  |    0   0  |   64.25  240 |   64.32  239 |   64.56  241 |   68.61  203  AM. EAST
 242  Nevada                  =  64.25    1   8   73.92( 137)    0   0  |    0   0  |   64.21  241 |   64.13  242 |   64.67  240 |   61.73  282  MOUNTAIN WEST
 243  North Carolina A&T      =  64.07    1   6   76.89(  76)    0   1  |    0   1  |   64.18  242 |   64.03  245 |   63.65  250 |   62.88  268  CAA
 244  Hofstra                 =  64.02    3   4   70.16( 227)    0   0  |    0   0  |   64.02  245 |   64.06  244 |   63.94  249 |   65.39  234  CAA
 245  Detroit Mercy           =  63.99    5   5   66.27( 298)    0   2  |    0   2  |   64.10  244 |   64.06  243 |   63.39  252 |   63.14  263  HORIZON
 246  IU Indianapolis         =  63.92    3   5   66.64( 294)    0   0  |    0   0  |   63.88  246 |   63.92  249 |   64.10  245 |   63.22  261  HORIZON
 247  Weber State             =  63.92    3   4   63.37( 336)    0   0  |    0   0  |   63.82  247 |   63.93  248 |   64.35  243 |   62.66  269  BIG SKY
 248  Bucknell                =  63.91    3   7   66.15( 303)    0   0  |    0   0  |   63.78  249 |   63.97  246 |   64.33  244 |   59.53  298  PATRIOT
 249  Indiana State           =  63.74    6   4   62.73( 339)    0   0  |    0   0  |   63.81  248 |   63.71  252 |   63.45  251 |   65.29  239  MVC
 250  East Carolina           =  63.63    3   6   70.19( 226)    0   0  |    0   1  |   63.45  251 |   63.61  253 |   64.45  242 |   66.40  224  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 251  UTEP                    =  63.54    5   4   64.62( 326)    0   0  |    0   0  |   63.58  250 |   63.56  254 |   63.33  253 |   65.38  235  MOUNTAIN WEST
 252  Tennessee Tech          =  63.45    4   5   68.57( 249)    0   0  |    0   1  |   63.19  255 |   63.72  251 |   64.07  246 |   67.24  218  SOCON
 253  Oral Roberts            =  63.41    1   8   87.73(   5)    0   3  |    0   4  |   63.23  253 |   63.55  255 |   63.96  248 |   63.27  260  SUMMIT
 254  Seattle U               =  63.26    4   5   66.43( 295)    0   1  |    0   1  |   63.22  254 |   63.73  250 |   62.53  262 |   60.55  290  WCC
 255  Sacred Heart            =  63.22    1   8   71.53( 198)    0   1  |    0   2  |   63.32  252 |   62.96  257 |   63.29  254 |   53.79  336  METRO
 256  Wichita State           =  62.96    3   6   71.13( 207)    0   1  |    0   1  |   62.91  257 |   63.06  256 |   62.99  258 |   64.02  253  AMERICAN
 257  Yale                    =  62.92    4   4   64.42( 330)    0   0  |    0   0  |   62.96  256 |   62.95  258 |   62.68  261 |   63.19  262  IVY
 258  Cal State Northridge    =  62.83    3   4   71.50( 199)    0   0  |    0   0  |   62.76  258 |   62.80  259 |   63.18  256 |   65.42  233  BIG WEST
 259  Incarnate Word          =  62.69    3   5   73.17( 151)    0   0  |    0   0  |   62.69  259 |   62.54  261 |   62.95  260 |   66.87  221  SOUTHLAND
 260  Louisiana               =  62.61    4   5   65.69( 312)    0   0  |    0   0  |   62.69  260 |   62.79  260 |   61.94  272 |   61.16  287  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 261  Wyoming                 =  62.50    3   6   76.80(  79)    0   0  |    0   1  |   62.41  262 |   62.34  262 |   63.21  255 |   68.74  201  MOUNTAIN WEST
 262  New Hampshire           =  62.47    5   4   58.41( 359)    0   0  |    0   0  |   62.61  261 |   62.20  263 |   62.35  269 |   60.93  288  AM. EAST
 263  Samford                 =  62.22    2   6   77.99(  62)    0   0  |    0   2  |   62.22  263 |   62.14  265 |   62.39  267 |   63.61  258  SOCON
 264  Hampton                 =  62.20    1   6   73.38( 148)    0   0  |    0   0  |   61.57  274 |   63.97  247 |   61.61  276 |   58.23  308  CAA
 265  Stetson                 =  62.14    2   7   75.53( 103)    0   1  |    0   3  |   62.03  265 |   61.94  271 |   63.00  257 |   63.76  255  ATLANTIC SUN
 266  UL Monroe               =  62.14    1   8   71.27( 204)    0   0  |    0   2  |   61.95  267 |   62.12  267 |   62.96  259 |   60.46  291  SUN BELT
 267  UT Rio Grande Valley    =  62.07    1   8   76.11(  91)    0   0  |    0   0  |   61.97  266 |   62.16  264 |   62.36  268 |   61.45  284  SOUTHLAND
 268  San José State          =  62.03    4   5   72.78( 163)    0   2  |    0   3  |   62.10  264 |   62.09  268 |   61.62  275 |   64.43  249  MOUNTAIN WEST
 269  Quinnipiac              =  61.88    2   7   67.62( 266)    0   0  |    0   1  |   61.68  270 |   62.03  269 |   62.51  263 |   64.27  252  METRO
 270  Norfolk State           =  61.85    3   4   76.09(  92)    0   1  |    0   2  |   61.64  272 |   62.12  266 |   62.24  271 |   71.33  172  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 271  Utah State              =  61.77    2   8   79.61(  42)    0   2  |    0   3  |   61.64  271 |   62.00  270 |   61.89  273 |   62.27  275  PAC-12
 272  Jackson State           =  61.76    1   5   77.27(  70)    0   0  |    0   1  |   61.74  269 |   61.78  273 |   61.77  274 |   59.51  299  SWAC
 273  Northeastern            =  61.68    3   5   64.06( 333)    0   0  |    0   0  |   61.75  268 |   61.68  275 |   61.38  278 |   59.39  300  CAA
 274  Alabama A&M             =  61.58    2   5   80.91(  36)    0   1  |    0   3  |   61.44  275 |   61.45  277 |   62.43  265 |   65.46  231  SWAC
 275  Western Carolina        =  61.55    6   2   56.38( 361)    0   0  |    0   0  |   61.63  273 |   61.68  274 |   61.00  282 |   60.32  294  SOCON
 276  Wofford                 =  61.54    4   5   69.02( 246)    0   0  |    0   1  |   61.34  276 |   61.57  276 |   62.31  270 |   65.45  232  SOCON
 277  Little Rock             =  61.36    2   7   74.64( 121)    0   1  |    0   1  |   61.14  279 |   61.82  272 |   61.48  277 |   64.39  250  UAC
 278  West Georgia            =  61.36    6   2   55.16( 362)    0   0  |    0   1  |   61.25  278 |   61.00  284 |   62.45  264 |   66.81  222  UAC
 279  Northern Arizona        =  61.17    0   7   83.74(  14)    0   1  |    0   2  |   61.32  277 |   61.27  278 |   60.32  288 |   60.40  292  BIG SKY
 280  Marist                  =  60.98    2   8   68.07( 259)    0   0  |    0   0  |   61.05  281 |   61.01  282 |   60.66  286 |   58.39  307  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 281  Morehead State          =  60.98    0  10   71.41( 201)    0   2  |    0   2  |   60.98  282 |   61.10  281 |   60.74  285 |   55.11  329  OVC
 282  Omaha                   =  60.90    3   6   72.06( 185)    0   1  |    0   1  |   61.06  280 |   61.10  280 |   59.84  295 |   59.06  303  SUMMIT
 283  Central Michigan        =  60.87    2   7   82.89(  23)    0   3  |    0   4  |   60.62  286 |   60.63  287 |   62.39  266 |   70.55  180  MAC
 284  Mercer                  =  60.82    6   2   58.76( 357)    0   0  |    0   1  |   60.67  285 |   61.01  283 |   61.16  280 |   68.46  207  SOCON
 285  Dartmouth               =  60.81    4   3   61.14( 350)    0   0  |    0   0  |   60.95  283 |   60.92  285 |   60.01  293 |   61.42  285  IVY
 286  Canisius                =  60.60    4   6   67.38( 272)    0   0  |    0   1  |   60.77  284 |   60.55  288 |   59.99  294 |   59.80  296  METRO
 287  South Alabama           =  60.55    3   7   69.18( 243)    0   1  |    0   1  |   60.15  288 |   61.11  279 |   61.18  279 |   64.38  251  SUN BELT
 288  Denver                  =  60.39    1   7   77.52(  65)    0   1  |    0   2  |   60.24  287 |   60.33  289 |   61.14  281 |   59.94  295  WCC
 289  Jacksonville State      =  60.33    1   5   67.47( 270)    0   0  |    0   0  |   60.04  291 |   60.84  286 |   60.65  287 |   63.05  264  CUSA
 290  Saint Mary's            =  60.26    1   8   72.83( 161)    0   0  |    0   0  |   60.14  289 |   60.23  290 |   60.84  284 |   63.01  266  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 291  SIU Edwardsville        =  60.04    2   5   68.54( 250)    0   0  |    0   0  |   60.11  290 |   60.10  291 |   59.64  296 |   61.38  286  OVC
 292  Fordham                 =  59.92    4   5   61.23( 349)    0   1  |    0   1  |   59.85  292 |   60.00  292 |   60.12  291 |   61.69  283  A10
 293  UC Riverside            =  59.82    0   7   73.93( 136)    0   0  |    0   0  |   59.62  294 |   59.66  296 |   60.92  283 |   59.16  301  BIG WEST
 294  UNC Greensboro          =  59.75    3   5   64.11( 331)    0   0  |    0   2  |   59.69  293 |   59.67  295 |   60.19  290 |   59.70  297  SOCON
 295  Northern Illinois       =  59.59    3   6   65.40( 316)    0   0  |    0   0  |   59.61  295 |   59.68  294 |   59.38  299 |   60.38  293  HORIZON
 296  Campbell                =  59.45    2   8   69.36( 239)    0   0  |    0   1  |   59.30  297 |   59.37  297 |   60.24  289 |   62.01  278  CAA
 297  Cal State Bakersfield   =  59.25    1   6   76.84(  78)    0   1  |    0   2  |   59.32  296 |   59.11  301 |   59.17  302 |   58.93  304  BIG WEST
 298  Grambling               =  59.15    1   8   76.37(  86)    0   0  |    0   2  |   59.16  299 |   59.06  302 |   59.31  300 |   58.06  309  SWAC
 299  Cornell                 =  59.11    5   5   61.46( 347)    0   1  |    0   2  |   59.01  302 |   59.13  300 |   59.49  297 |   62.29  274  IVY
 300  Buffalo                 =  59.10    4   6   67.39( 271)    0   0  |    0   1  |   59.01  303 |   59.77  293 |   58.26  310 |   61.95  280  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 301  Southeast Missouri Stat =  59.07    2   8   76.49(  84)    0   2  |    0   2  |   59.29  298 |   58.02  313 |   60.07  292 |   63.67  256  OVC
 302  South Carolina Upstate  =  59.03    5   3   61.88( 345)    0   0  |    0   1  |   59.14  300 |   59.00  304 |   58.59  307 |   62.56  271  BIG SOUTH
 303  Winthrop                =  59.02    2   6   67.53( 268)    0   0  |    0   1  |   58.97  305 |   59.19  298 |   58.89  305 |   55.93  324  BIG SOUTH
 304  Wright State            =  58.99    1   7   69.42( 237)    0   1  |    0   1  |   58.96  306 |   58.94  305 |   59.20  301 |   57.87  310  HORIZON
 305  Bethune-Cookman         =  58.94    3   4   63.52( 335)    0   0  |    0   1  |   59.02  301 |   59.14  299 |   58.20  312 |   56.57  315  SWAC
 306  Portland State          =  58.91    0  10   75.18( 115)    0   0  |    0   0  |   59.00  304 |   59.02  303 |   58.32  309 |   53.99  335  BIG SKY
 307  Lipscomb                =  58.70    1   7   78.34(  55)    0   1  |    0   2  |   58.51  307 |   58.75  307 |   59.42  298 |   59.06  302  ATLANTIC SUN
 308  American University     =  58.49    1   7   67.35( 274)    0   0  |    0   0  |   58.42  309 |   58.50  308 |   58.80  306 |   54.09  332  PATRIOT
 309  Northwestern State      =  58.46    2   6   84.89(   8)    0   3  |    0   3  |   58.32  310 |   58.79  306 |   58.44  308 |   66.08  227  SOUTHLAND
 310  Eastern Illinois        =  58.32    1  10   79.46(  44)    0   1  |    0   2  |   58.42  308 |   58.50  309 |   57.54  317 |   55.94  323  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 311  UT Martin               =  58.26    2   7   78.54(  54)    0   0  |    0   3  |   58.17  311 |   58.12  312 |   58.89  304 |   65.14  243  OVC
 312  Rider                   =  57.99    3   5   62.37( 343)    0   0  |    0   0  |   58.16  312 |   57.47  317 |   58.26  311 |   56.69  313  METRO
 313  Long Island University  =  57.94    2   7   71.63( 195)    0   0  |    0   0  |   57.88  313 |   58.13  311 |   57.83  314 |   57.62  312  NEC
 314  Kennesaw State          =  57.93    2   5   69.07( 244)    0   0  |    0   1  |   57.48  315 |   58.37  310 |   59.08  303 |   62.94  267  CUSA
 315  Mercyhurst              =  57.71    2   7   64.05( 334)    0   1  |    0   1  |   57.75  314 |   57.84  315 |   57.26  319 |   53.24  340  NEC
 316  Utah Tech               =  57.49    1   6   72.19( 178)    0   0  |    0   0  |   57.47  316 |   57.42  318 |   57.71  315 |   60.64  289  BIG SKY
 317  Northern Kentucky       =  57.48    1   8   75.54( 102)    0   2  |    0   2  |   57.27  317 |   57.87  314 |   57.66  316 |   61.86  281  HORIZON
 318  Maryland Eastern Shore  =  57.35    1  10   82.42(  26)    0   0  |    0   4  |   57.08  318 |   57.53  316 |   58.18  313 |   62.26  276  MEAC
 319  Georgia State           =  56.87    0   9   72.90( 158)    0   2  |    0   2  |   56.76  319 |   56.83  319 |   57.42  318 |   55.56  327  SUN BELT
 320  Valparaiso              =  56.62    1   8   69.56( 235)    0   1  |    0   1  |   56.62  320 |   56.69  320 |   56.52  320 |   51.55  347  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 321  Coppin State            =  56.22    1   8   78.27(  57)    0   2  |    0   3  |   56.31  321 |   56.21  322 |   55.83  323 |   58.62  305  MEAC
 322  Texas A&M-Corpus Christ =  55.93    2   4   72.44( 170)    0   1  |    0   1  |   55.72  323 |   56.53  321 |   55.70  324 |   56.09  321  SOUTHLAND
 323  Alabama State           =  55.72    0   6   74.62( 122)    0   0  |    0   1  |   55.61  324 |   55.69  324 |   56.25  321 |   55.53  328  SWAC
 324  Arkansas-Pine Bluff     =  55.67    1   8   78.16(  60)    0   0  |    0   1  |   55.85  322 |   55.59  325 |   55.09  327 |   56.24  318  SWAC
 325  New Haven               =  55.34    2   7   64.94( 320)    0   1  |    0   1  |   55.38  325 |   55.36  326 |   55.14  326 |   52.06  342  NEC
 326  Boston University       =  55.27    1   8   63.37( 337)    0   0  |    0   0  |   55.19  326 |   55.25  327 |   55.59  325 |   54.03  333  PATRIOT
 327  Manhattan               =  55.11    2   7   62.45( 342)    0   0  |    0   0  |   54.99  328 |   55.82  323 |   54.31  333 |   56.47  316  METRO
 328  Lafayette               =  54.75    1   8   62.12( 344)    0   0  |    0   2  |   55.03  327 |   54.14  331 |   54.69  331 |   51.87  344  PATRIOT
 329  SE Louisiana            =  54.55    2   6   79.39(  46)    0   3  |    0   3  |   54.43  329 |   54.64  329 |   54.93  329 |   56.11  320  SOUTHLAND
 330  Merrimack               =  54.43    0   8   72.23( 176)    0   0  |    0   1  |   54.22  330 |   54.12  332 |   55.91  322 |   56.69  314  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 331  Evansville              =  54.36    1   9   68.12( 257)    0   1  |    0   1  |   54.09  331 |   54.73  328 |   54.79  330 |   56.06  322  MVC
 332  UMass Lowell            =  54.27    5   4   54.84( 363)    0   0  |    0   0  |   54.02  332 |   54.48  330 |   54.95  328 |   56.35  317  AM. EAST
 333  Houston Christian       =  54.00    0   8   77.12(  73)    0   0  |    0   0  |   53.90  333 |   53.90  333 |   54.62  332 |   53.67  339  SOUTHLAND
 334  Cal Poly                =  53.67    1   5   76.89(  77)    0   2  |    0   2  |   53.78  334 |   53.65  334 |   53.19  337 |   55.90  325  BIG WEST
 335  Florida A&M             =  53.26    0   7   72.88( 159)    0   0  |    0   1  |   52.97  336 |   53.42  335 |   54.26  334 |   49.73  354  SWAC
 336  Tennessee State         =  52.88    2   7   71.93( 188)    0   2  |    0   3  |   53.30  335 |   52.07  342 |   52.56  339 |   54.81  331  OVC
 337  Queens University       =  52.84    2   6   64.57( 327)    0   1  |    0   2  |   52.78  337 |   53.31  336 |   52.19  342 |   54.92  330  ATLANTIC SUN
 338  Morgan State            =  52.77    0   9   88.17(   4)    0   3  |    0   4  |   52.76  338 |   52.45  340 |   53.39  336 |   51.33  349  MEAC
 339  North Dakota            =  52.62    2   4   65.95( 306)    0   0  |    0   0  |   52.53  339 |   52.60  339 |   53.00  338 |   57.84  311  SUMMIT
 340  Colgate                 =  52.59    2   4   60.40( 353)    0   0  |    0   0  |   52.31  342 |   52.76  338 |   53.44  335 |   56.18  319  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 341  Saint Peter's           =  52.56    1   7   76.07(  93)    0   0  |    0   1  |   52.51  340 |   52.80  337 |   52.34  341 |   52.52  341  METRO
 342  Long Beach State        =  52.38    0   7   77.19(  72)    0   0  |    0   1  |   52.42  341 |   52.28  341 |   52.40  340 |   54.00  334  BIG WEST
 343  West Florida            =  51.76    1   7   67.12( 282)    0   0  |    0   0  |   51.75  343 |   51.72  343 |   51.89  345 |   52.01  343  ATLANTIC SUN
 344  Le Moyne                =  51.22    2   7   68.16( 255)    0   1  |    0   2  |   51.32  344 |   50.51  345 |   52.10  343 |   51.62  346  NEC
 345  Alcorn State            =  50.83    0   5   83.62(  15)    0   1  |    0   2  |   50.74  345 |   50.71  344 |   51.45  346 |   55.73  326  SWAC
 346  Stonehill               =  50.27    1   8   70.25( 224)    0   1  |    0   1  |   50.44  346 |   49.65  349 |   50.69  347 |   53.74  338  NEC
 347  Gardner-Webb            =  50.20    0   9   65.87( 307)    0   0  |    0   2  |   50.13  347 |   50.25  346 |   50.41  348 |   48.07  357  BIG SOUTH
 348  Mount St. Mary's        =  50.16    1   8   73.46( 147)    0   1  |    0   2  |   49.85  348 |   49.89  348 |   51.99  344 |   58.40  306  METRO
 349  UNC Asheville           =  49.45    1   7   62.90( 338)    0   0  |    0   1  |   49.51  349 |   49.49  350 |   49.12  351 |   50.78  350  BIG SOUTH
 350  Central Connecticut     =  49.06    3   8   65.01( 319)    0   0  |    0   0  |   49.25  350 |   48.54  351 |   49.18  350 |   51.34  348  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 351  Delaware State          =  48.80    1   7   73.48( 146)    0   0  |    0   0  |   48.24  352 |   50.08  347 |   48.79  352 |   53.77  337  MEAC
 352  North Carolina Central  =  48.55    0  10   75.19( 113)    0   0  |    0   2  |   48.45  351 |   48.41  352 |   49.24  349 |   50.77  351  MEAC
 353  Presbyterian            =  47.28    0   8   69.05( 245)    0   0  |    0   0  |   47.36  353 |   47.33  353 |   46.81  354 |   40.69  362  BIG SOUTH
 354  Texas Southern          =  46.73    0  10   84.21(  13)    0   2  |    0   2  |   46.36  355 |   47.11  354 |   47.64  353 |   51.64  345  SWAC
 355  South Carolina State    =  46.46    3   6   57.98( 360)    0   0  |    0   0  |   46.67  354 |   45.84  355 |   46.75  355 |   50.06  353  MEAC
 356  Charleston Southern     =  44.94    1  10   67.24( 277)    0   0  |    0   0  |   44.70  356 |   45.56  356 |   44.84  356 |   50.68  352  BIG SOUTH
 357  Bellarmine              =  43.98    0   7   81.44(  32)    0   2  |    0   2  |   44.05  357 |   43.50  357 |   44.56  357 |   39.96  363  ATLANTIC SUN
 358  Chicago State           =  42.20    1   8   68.35( 252)    0   0  |    0   0  |   41.96  358 |   42.64  358 |   42.43  358 |   49.46  355  NEC
 359  LSU New Orleans         =  41.28    0   9   73.55( 144)    0   0  |    0   1  |   40.60  359 |   42.23  359 |   42.39  359 |   45.43  358  SOUTHLAND
 360  Niagara                 =  40.67    1   9   64.08( 332)    0   1  |    0   1  |   40.40  360 |   40.94  361 |   41.35  362 |   44.49  359  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.61]       [  3.62]       [  3.65]       [  3.21]
 361  Wagner                  =  40.45    0   7   70.39( 218)    0   0  |    0   2  |   39.68  362 |   41.29  360 |   42.20  360 |   48.56  356  NEC
 362  Prairie View A&M        =  40.43    0   3   83.31(  18)    0   1  |    0   1  |   40.31  361 |   40.19  362 |   41.35  361 |   43.44  360  SWAC
 363  Mississippi Valley Stat =  37.64    0  10   65.78( 310)    0   0  |    0   0  |   36.90  363 |   39.19  363 |   37.93  363 |   43.42  361  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.49     16   LSU
   2  BIG TEN                     96.08     18   Michigan
   3  ACC                         89.56     18   Notre Dame
   4  BIG 12                      88.33     16   TCU
   5  BIG EAST                    84.96     11   UConn
   6  PAC-12                      75.53      9   Gonzaga
   7  IVY                         74.55      8   Columbia
   8  A10                         74.36     14   Rhode Island
   9  AMERICAN                    73.93     13   Rice
  10  WCC                         72.03     10   Santa Clara
  11  SUN BELT                    70.77     14   James Madison
  12  BIG SKY                     70.29     11   Idaho
  13  MVC                         70.05     11   Murray State
  14  MOUNTAIN WEST               70.00     10   UNLV
  15  SUMMIT                      69.99      8   South Dakota State
  16  MAC                         69.66     12   Miami (OH)
  17  CUSA                        69.17     10   Missouri State
  18  UAC                         68.57      9   Abilene Christian
  19  CAA                         68.47     13   Monmouth
  20  BIG WEST                    67.05     12   California Baptist
  21  AM. EAST                    66.78      9   Binghamton
  22  HORIZON                     66.34     12   Green Bay
  23  SOCON                       64.89      9   Chattanooga
  24  PATRIOT                     64.26     10   Army
  25  OVC                         62.12      9   Southern Indiana
  26  ATLANTIC SUN                60.94      8   Jacksonville
  27  SOUTHLAND                   59.78     12   East Texas A&M
  28  METRO                       59.75     13   Fairfield
  29  BIG SOUTH                   58.41      9   High Point
  30  MEAC                        55.54      8   Howard
  31  SWAC                        53.85     12   Southern
  32  NEC                         52.64      9   Fairleigh Dickinson
```
