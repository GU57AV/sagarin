# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-01. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 01 Tuesday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.74 = 8.7 points. The chance of winning is about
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
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
   1  LSU                     = 122.02    9   0   65.47( 306)    0   0  |    2   0  |  122.52    1 |  121.38    1 |  121.09    1 |  114.97    4  SEC
   2  South Carolina          = 120.72    9   0   89.53(  10)    4   0  |    5   0  |  120.90    2 |  120.42    2 |  120.51    2 |  119.06    1  SEC
   3  UConn                   = 115.94    5   3  103.71(   1)    3   3  |    3   3  |  115.80    3 |  116.28    3 |  115.89    3 |  111.85    5  BIG EAST
   4  Texas                   = 115.55    8   0   71.96( 183)    1   0  |    2   0  |  115.33    5 |  116.01    4 |  115.66    4 |  115.47    3  SEC
   5  Michigan                = 115.47    8   0   75.03( 124)    1   0  |    3   0  |  115.53    4 |  115.59    5 |  115.00    5 |  110.27    6  BIG TEN
   6  USC                     = 109.82    7   1   80.65(  45)    1   1  |    2   1  |  110.28    6 |  109.52    6 |  108.42    6 |   99.63   18  BIG TEN
   7  UCLA                    = 108.12    8   0   79.34(  63)    1   0  |    2   0  |  108.09    7 |  108.06    7 |  108.36    7 |  116.66    2  BIG TEN
   8  Oklahoma                = 107.63    8   0   65.03( 312)    1   0  |    2   0  |  107.68    8 |  107.73    8 |  107.27    9 |  105.04    8  SEC
   9  Kentucky                = 107.55    8   0   68.44( 251)    0   0  |    2   0  |  107.52    9 |  107.68    9 |  107.42    8 |  102.93   10  SEC
  10  Duke                    = 107.36    6   1   76.56(  98)    0   1  |    1   1  |  107.39   10 |  107.44   10 |  107.08   10 |  103.30    9  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
  11  Notre Dame              = 105.26    7   0   73.97( 144)    0   0  |    2   0  |  105.58   11 |  105.05   11 |  104.27   12 |  101.41   14  ACC
  12  TCU                     = 104.93   10   0   64.66( 317)    0   0  |    1   0  |  104.98   12 |  105.00   12 |  104.55   11 |  101.81   12  BIG 12
  13  Vanderbilt              = 103.78    8   1   64.69( 316)    0   1  |    0   1  |  103.84   15 |  103.91   13 |  103.28   13 |  100.12   16  SEC
  14  Nebraska                = 103.59    8   0   64.29( 325)    0   0  |    0   0  |  103.89   14 |  103.29   15 |  102.88   15 |   97.59   22  BIG TEN
  15  Illinois                = 103.44    6   0   69.43( 234)    0   0  |    0   0  |  103.94   13 |  102.71   18 |  102.61   17 |   95.80   26  BIG TEN
  16  Louisville              = 103.36   10   0   65.12( 311)    1   0  |    1   0  |  103.59   16 |  102.97   17 |  103.10   14 |  105.16    7  ACC
  17  Maryland                = 103.27    7   1   74.23( 138)    0   1  |    1   1  |  103.43   17 |  103.36   14 |  102.44   18 |  100.93   15  BIG TEN
  18  Iowa                    = 103.00    8   1   76.14( 107)    1   1  |    1   1  |  103.02   18 |  103.01   16 |  102.85   16 |  101.96   11  BIG TEN
  19  Ohio State              = 101.87    6   2   75.58( 115)    0   2  |    1   2  |  101.96   19 |  101.93   19 |  101.38   19 |   99.40   19  BIG TEN
  20  Tennessee               = 101.05    8   1   72.13( 178)    0   1  |    0   1  |  101.17   20 |  101.14   20 |  100.36   21 |   97.08   23  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
  21  Washington              = 100.38    8   0   71.52( 193)    1   0  |    1   0  |  100.58   21 |   99.60   22 |  100.93   20 |   98.00   21  BIG TEN
  22  Minnesota               =  99.63    8   0   76.60(  95)    0   0  |    0   0  |   99.60   22 |   99.56   23 |   99.88   22 |  101.48   13  BIG TEN
  23  North Carolina          =  99.45    7   2   83.03(  25)    0   2  |    1   2  |   99.32   24 |   99.66   21 |   99.61   23 |   99.93   17  ACC
  24  Baylor                  =  99.21    8   1   65.21( 308)    0   1  |    0   1  |   99.47   23 |   98.87   24 |   98.72   24 |   92.39   30  BIG 12
  25  Oklahoma State          =  98.58    9   2   69.88( 225)    0   1  |    2   1  |   98.48   25 |   98.80   25 |   98.64   25 |   90.04   40  BIG 12
  26  Michigan State          =  97.43    7   1   66.23( 295)    0   0  |    0   1  |   97.49   26 |   97.40   26 |   97.22   26 |   96.99   24  BIG TEN
  27  NC State                =  96.68    7   2   79.11(  64)    0   2  |    0   2  |   96.72   27 |   96.47   27 |   96.89   27 |   95.73   27  ACC
  28  West Virginia           =  96.16    7   1   78.50(  70)    0   1  |    2   1  |   96.10   28 |   96.08   28 |   96.54   28 |   99.15   20  BIG 12
  29  Alabama                 =  95.70    8   2   61.33( 346)    0   1  |    0   1  |   95.59   29 |   95.85   29 |   95.86   29 |   89.64   41  SEC
  30  Mississippi State       =  95.42    7   1   70.87( 208)    0   1  |    1   1  |   95.52   30 |   95.55   30 |   94.75   30 |   92.17   32  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
  31  Virginia Tech           =  94.42    8   0   67.47( 272)    0   0  |    1   0  |   94.47   31 |   94.45   31 |   94.13   31 |   94.92   29  ACC
  32  Indiana                 =  93.48    8   1   71.37( 197)    0   0  |    0   1  |   93.66   32 |   93.57   32 |   92.50   33 |   88.13   46  BIG TEN
  33  Ole Miss                =  93.47    6   1   66.70( 284)    0   1  |    0   1  |   93.46   33 |   93.47   33 |   93.50   32 |   96.32   25  SEC
  34  California              =  91.59    9   0   69.89( 224)    0   0  |    0   0  |   91.75   34 |   91.59   35 |   90.94   37 |   92.09   33  ACC
  35  Butler                  =  91.48    9   0   64.97( 313)    0   0  |    0   0  |   91.66   35 |   91.31   36 |   91.03   36 |   84.26   64  BIG EAST
  36  Virginia                =  91.38    7   2   74.25( 137)    0   1  |    0   1  |   91.48   36 |   91.68   34 |   90.41   39 |   88.82   45  ACC
  37  Clemson                 =  91.32    9   1   65.16( 310)    0   1  |    0   1  |   91.38   37 |   91.28   37 |   91.13   34 |   90.82   37  ACC
  38  Arizona State           =  91.24    9   0   66.38( 292)    0   0  |    0   0  |   91.33   38 |   91.26   38 |   90.82   38 |   90.86   36  BIG 12
  39  Oregon                  =  90.86    8   2   76.90(  87)    0   0  |    1   1  |   90.85   39 |   90.77   39 |   91.07   35 |   92.01   34  BIG TEN
  40  St. John's              =  90.21    5   3   76.74(  90)    0   2  |    1   2  |   90.33   40 |   90.49   40 |   89.19   44 |   80.63   84  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
  41  Colorado                =  90.17    8   0   74.08( 142)    0   0  |    2   0  |   90.14   41 |   90.16   41 |   90.30   40 |   95.30   28  BIG 12
  42  Miami                   =  89.76    8   1   62.90( 336)    0   1  |    0   1  |   89.77   42 |   89.80   42 |   89.62   41 |   89.18   44  ACC
  43  Columbia                =  89.64    6   3   86.82(  12)    0   3  |    1   3  |   89.65   43 |   89.77   43 |   89.39   43 |   91.91   35  IVY
  44  BYU                     =  89.17    9   1   69.28( 238)    0   0  |    0   0  |   89.17   44 |   89.20   45 |   89.10   46 |   87.12   48  BIG 12
  45  Georgia                 =  89.14    7   3   69.67( 230)    0   0  |    0   2  |   89.10   45 |   89.22   44 |   89.15   45 |   87.59   47  SEC
  46  Iowa State              =  88.82    9   1   66.41( 291)    0   1  |    0   1  |   88.77   46 |   88.56   47 |   89.56   42 |   92.20   31  BIG 12
  47  Florida                 =  88.60    5   3   76.46( 101)    0   0  |    0   1  |   88.56   47 |   88.56   46 |   88.84   47 |   84.94   60  SEC
  48  Villanova               =  87.98    4   5   84.93(  17)    0   2  |    0   2  |   88.01   48 |   87.92   50 |   87.97   48 |   85.64   53  BIG EAST
  49  South Dakota State      =  87.84    4   4   86.09(  13)    0   3  |    0   3  |   87.77   49 |   87.92   49 |   87.95   49 |   85.45   55  SUMMIT
  50  Rhode Island            =  87.77    4   3   80.59(  47)    0   0  |    0   3  |   87.76   50 |   87.95   48 |   87.51   51 |   84.15   65  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
  51  Princeton               =  87.66    7   2   82.15(  30)    0   1  |    1   1  |   87.68   51 |   87.67   51 |   87.58   50 |   90.74   38  IVY
  52  Utah                    =  87.18    7   2   69.61( 232)    0   1  |    0   2  |   87.17   53 |   87.23   52 |   87.14   53 |   85.08   58  BIG 12
  53  Texas Tech              =  87.18    8   2   71.61( 191)    0   1  |    0   1  |   87.24   52 |   87.07   53 |   87.12   54 |   90.64   39  BIG 12
  54  Wisconsin               =  86.85    6   3   69.93( 222)    0   0  |    0   0  |   87.01   54 |   86.93   54 |   86.03   58 |   80.09   90  BIG TEN
  55  Syracuse                =  86.77    7   1   67.96( 262)    0   0  |    0   0  |   86.71   56 |   86.71   55 |   87.15   52 |   89.52   43  ACC
  56  Harvard                 =  86.58    7   4   79.68(  58)    0   1  |    0   2  |   86.93   55 |   85.98   57 |   86.20   57 |   83.84   66  IVY
  57  Kansas                  =  86.40    5   3   78.21(  73)    0   2  |    0   3  |   86.49   57 |   86.21   56 |   86.41   55 |   85.79   52  BIG 12
  58  Richmond                =  85.72    7   2   72.14( 177)    0   0  |    1   0  |   85.61   59 |   85.63   58 |   86.37   56 |   86.33   50  A10
  59  Fairfield               =  85.64    5   3   82.12(  31)    0   0  |    1   2  |   85.64   58 |   85.62   59 |   85.67   59 |   84.95   59  METRO
  60  James Madison           =  84.86    4   5   76.55(  99)    0   0  |    0   2  |   84.85   60 |   84.75   61 |   85.10   60 |   81.20   80  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
  61  Kansas State            =  84.81    7   3   74.88( 127)    0   1  |    0   3  |   84.79   61 |   84.74   62 |   85.05   61 |   85.57   54  BIG 12
  62  Rutgers                 =  84.62    9   1   66.62( 286)    0   0  |    0   1  |   84.68   62 |   84.79   60 |   84.03   63 |   83.28   70  BIG TEN
  63  Green Bay               =  84.56    4   3   81.34(  38)    0   2  |    0   2  |   84.63   63 |   84.73   63 |   83.92   65 |   81.00   82  HORIZON
  64  Pennsylvania            =  84.47    6   2   76.96(  86)    0   2  |    0   2  |   84.47   64 |   84.51   64 |   84.42   62 |   84.44   62  IVY
  65  Rice                    =  84.17    8   0   67.39( 276)    0   0  |    0   0  |   84.18   66 |   84.25   65 |   83.96   64 |   89.63   42  AMERICAN
  66  Auburn                  =  84.06    7   2   74.44( 134)    0   0  |    0   0  |   84.11   67 |   84.17   66 |   83.66   67 |   84.86   61  SEC
  67  South Florida           =  83.82    7   3   74.96( 125)    0   0  |    1   1  |   83.84   68 |   83.78   68 |   83.79   66 |   83.13   72  AMERICAN
  68  Montana State           =  83.74    1   3   92.08(   5)    0   2  |    0   2  |   83.79   71 |   83.81   67 |   83.37   68 |   79.86   94  BIG SKY
  69  Florida State           =  83.67    8   1   66.99( 279)    0   0  |    1   0  |   83.80   69 |   83.56   70 |   83.34   69 |   83.17   71  ACC
  70  Miami (OH)              =  83.67    6   1   71.39( 196)    0   0  |    0   0  |   83.80   70 |   83.56   71 |   83.31   70 |   83.79   67  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
  71  Louisiana Tech          =  83.48    5   3   73.59( 151)    0   0  |    0   2  |   83.51   72 |   83.57   69 |   83.23   71 |   81.82   76  SUN BELT
  72  Pittsburgh              =  83.07    6   2   58.75( 358)    0   0  |    0   0  |   84.36   65 |   80.96   90 |   81.49   82 |   68.25  207  ACC
  73  Idaho                   =  82.67    4   1   74.78( 129)    0   0  |    0   0  |   82.41   75 |   83.34   72 |   82.55   73 |   81.25   79  BIG SKY
  74  Missouri                =  82.65    7   2   66.51( 288)    0   0  |    0   0  |   82.75   73 |   82.61   73 |   82.31   74 |   80.21   88  SEC
  75  Seton Hall              =  82.42    4   5   82.31(  28)    0   2  |    0   3  |   82.38   76 |   82.36   75 |   82.69   72 |   80.21   87  BIG EAST
  76  Saint Joseph's          =  82.28    3   3   84.32(  22)    0   2  |    0   2  |   82.37   77 |   82.15   76 |   82.09   76 |   81.13   81  A10
  77  Georgia Tech            =  82.09    5   4   78.55(  68)    0   1  |    1   3  |   82.06   80 |   82.09   78 |   82.20   75 |   82.66   73  ACC
  78  Arkansas                =  82.08    8   0   65.38( 307)    0   0  |    0   0  |   82.47   74 |   81.27   87 |   81.91   79 |   85.27   57  SEC
  79  Portland                =  82.06    4   2   73.37( 157)    0   0  |    0   1  |   82.11   79 |   82.12   77 |   81.76   80 |   78.21  106  WCC
  80  Murray State            =  82.05    5   4   75.15( 121)    0   0  |    0   1  |   82.12   78 |   81.89   80 |   82.06   77 |   79.23  100  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
  81  Davidson                =  81.99    3   5   77.09(  84)    0   1  |    0   4  |   81.97   81 |   82.07   79 |   81.91   78 |   75.23  128  A10
  82  Santa Clara             =  81.84    6   2   75.53( 117)    0   0  |    0   1  |   81.87   82 |   81.86   81 |   81.72   81 |   85.33   56  WCC
  83  Creighton               =  81.83    5   3   80.58(  48)    0   1  |    1   1  |   81.77   85 |   82.48   74 |   80.91   90 |   81.73   77  BIG EAST
  84  Illinois State          =  81.76    7   1   71.36( 198)    0   0  |    0   0  |   81.83   84 |   81.84   83 |   81.36   83 |   81.94   74  MVC
  85  Abilene Christian       =  81.74    6   1   69.68( 229)    0   1  |    0   1  |   81.84   83 |   81.83   84 |   81.14   85 |   80.98   83  UAC
  86  UNLV                    =  81.60    3   4   81.83(  32)    0   1  |    0   3  |   81.70   86 |   81.62   85 |   81.13   86 |   79.28   99  MOUNTAIN WEST
  87  Tulane                  =  81.57    6   1   60.92( 349)    0   0  |    0   1  |   81.60   87 |   81.86   82 |   80.90   91 |   77.82  110  AMERICAN
  88  Temple                  =  81.46    6   1   76.86(  88)    0   0  |    1   0  |   81.52   88 |   81.40   86 |   81.30   84 |   83.39   69  AMERICAN
  89  Loyola Marymount        =  81.06    6   1   68.17( 258)    0   0  |    0   0  |   81.16   89 |   81.23   88 |   80.33   93 |   80.47   85  WCC
  90  George Mason            =  81.03    6   4   76.66(  94)    0   1  |    0   1  |   81.05   90 |   81.02   89 |   80.94   88 |   81.87   75  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
  91  Houston                 =  80.91    8   1   62.45( 341)    0   1  |    0   1  |   81.04   91 |   80.60   92 |   80.93   89 |   79.39   98  BIG 12
  92  Army                    =  80.73    5   2   77.69(  75)    0   1  |    0   1  |   80.90   92 |   80.67   91 |   80.12   94 |   80.03   91  PATRIOT
  93  North Dakota State      =  80.53    2   5   78.89(  67)    0   0  |    0   1  |   80.46   93 |   80.47   93 |   80.98   87 |   76.70  115  SUMMIT
  94  Gonzaga                 =  80.05    5   4   75.85( 111)    0   0  |    0   1  |   79.93   95 |   80.02   94 |   80.59   92 |   80.40   86  PAC-12
  95  Marshall                =  79.97    5   2   75.05( 123)    0   2  |    0   2  |   80.01   94 |   79.98   95 |   79.81   95 |   83.46   68  SUN BELT
  96  California Baptist      =  79.63    5   2   72.08( 180)    0   0  |    0   0  |   79.77   97 |   79.82   97 |   78.71  101 |   77.59  112  BIG WEST
  97  Georgetown              =  79.59    4   5   74.60( 132)    0   0  |    0   2  |   79.83   96 |   79.03   99 |   79.63   96 |   74.73  138  BIG EAST
  98  Stanford                =  79.34    6   4   79.77(  57)    0   1  |    0   2  |   79.04   99 |   79.92   96 |   79.52   97 |   85.79   51  ACC
  99  Missouri State          =  79.08    6   2   70.36( 216)    0   1  |    0   1  |   79.33   98 |   79.04   98 |   78.07  103 |   79.20  101  CUSA
 100  UC Irvine               =  78.80    4   2   68.99( 242)    0   1  |    0   1  |   78.90  100 |   78.34  105 |   79.21   98 |   77.95  108  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 101  Oregon State            =  78.78    4   4   74.90( 126)    0   1  |    0   1  |   78.76  103 |   78.83  101 |   78.76  100 |   77.55  113  PAC-12
 102  Arizona                 =  78.69    6   2   77.10(  83)    0   2  |    0   2  |   78.77  102 |   78.80  102 |   78.14  102 |   84.40   63  BIG 12
 103  Colorado State          =  78.51    5   3   64.54( 319)    0   0  |    0   0  |   78.29  107 |   78.84  100 |   78.81   99 |   75.92  120  PAC-12
 104  Monmouth                =  78.30    5   2   70.46( 214)    0   1  |    0   1  |   78.57  105 |   78.39  103 |   77.01  112 |   74.93  135  CAA
 105  Marquette               =  78.27    5   4   75.42( 118)    0   2  |    0   2  |   78.32  106 |   78.37  104 |   77.88  105 |   79.88   93  BIG EAST
 106  Liberty                 =  78.21    3   3   78.46(  71)    0   0  |    0   1  |   78.63  104 |   77.49  110 |   77.77  107 |   74.21  141  CUSA
 107  High Point              =  78.16    4   4   72.32( 173)    0   0  |    0   0  |   78.84  101 |   76.73  115 |   77.87  106 |   73.50  148  BIG SOUTH
 108  Grand Canyon            =  77.92    5   3   76.68(  92)    0   0  |    1   0  |   78.11  108 |   77.88  106 |   77.16  111 |   79.65   96  MOUNTAIN WEST
 109  Massachusetts           =  77.79    3   5   80.83(  43)    0   2  |    0   2  |   77.90  110 |   77.71  108 |   77.50  109 |   75.28  127  MAC
 110  San Francisco           =  77.78    6   1   70.37( 215)    0   0  |    0   1  |   78.01  109 |   77.32  111 |   77.65  108 |   79.81   95  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 111  DePaul                  =  77.70    9   1   63.32( 333)    0   1  |    0   1  |   77.77  111 |   77.78  107 |   77.27  110 |   79.15  102  BIG EAST
 112  Xavier                  =  77.51    5   3   73.00( 165)    0   0  |    0   0  |   77.64  112 |   77.65  109 |   76.69  116 |   74.74  137  BIG EAST
 113  Purdue                  =  77.25    6   2   66.82( 282)    0   0  |    0   0  |   77.19  114 |   77.04  113 |   77.91  104 |   81.55   78  BIG TEN
 114  Coastal Carolina        =  77.22    3   3   78.21(  74)    0   0  |    0   2  |   77.29  113 |   77.17  112 |   76.99  113 |   75.60  122  SUN BELT
 115  Florida Gulf Coast      =  76.75    3   5   80.54(  49)    0   2  |    0   3  |   76.96  115 |   76.63  116 |   76.04  124 |   72.02  162  ATLANTIC SUN
 116  Memphis                 =  76.66    6   1   72.81( 169)    0   0  |    1   1  |   76.67  118 |   76.85  114 |   76.26  118 |   80.19   89  AMERICAN
 117  UC Santa Barbara        =  76.61    4   2   71.63( 190)    0   0  |    0   1  |   76.94  116 |   76.15  120 |   76.05  123 |   75.10  132  BIG WEST
 118  Southern Indiana        =  76.60    1   6   88.75(  11)    0   2  |    0   3  |   76.77  117 |   76.03  121 |   76.90  114 |   71.60  170  OVC
 119  Fresno State            =  76.46    5   1   71.07( 201)    0   0  |    0   1  |   76.57  119 |   76.39  117 |   76.08  122 |   78.02  107  PAC-12
 120  San Diego State         =  76.24    4   5   71.82( 186)    0   0  |    0   2  |   76.20  121 |   76.32  118 |   76.24  119 |   75.84  121  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 121  Texas State             =  76.20    8   0   60.33( 353)    0   0  |    0   0  |   76.48  120 |   75.92  123 |   75.53  128 |   74.50  140  PAC-12
 122  UIC                     =  76.17    7   2   70.16( 220)    0   1  |    0   2  |   76.12  122 |   76.24  119 |   76.27  117 |   77.84  109  MVC
 123  Lehigh                  =  75.91    4   4   76.31( 103)    0   1  |    0   1  |   76.06  123 |   75.84  126 |   75.37  130 |   72.81  157  PATRIOT
 124  Northwestern            =  75.87    5   5   73.79( 149)    0   0  |    0   1  |   75.85  125 |   75.86  125 |   75.93  125 |   75.06  133  BIG TEN
 125  SMU                     =  75.85    8   2   66.50( 289)    0   0  |    1   0  |   75.88  124 |   75.92  124 |   75.60  127 |   76.89  114  ACC
 126  Texas A&M               =  75.84    8   0   59.25( 355)    0   0  |    0   0  |   75.66  128 |   75.75  128 |   76.75  115 |   86.43   49  SEC
 127  Belmont                 =  75.66    2   7   85.12(  16)    0   2  |    0   4  |   75.67  127 |   75.78  127 |   75.42  129 |   75.02  134  MVC
 128  Ball State              =  75.57    2   6   84.32(  21)    0   3  |    0   3  |   75.58  130 |   75.25  132 |   76.09  121 |   75.30  126  MAC
 129  Wake Forest             =  75.57    6   3   61.27( 348)    0   0  |    0   1  |   75.69  126 |   74.97  133 |   76.15  120 |   71.97  165  ACC
 130  Toledo                  =  75.55    5   3   73.81( 148)    0   1  |    0   2  |   75.61  129 |   75.62  129 |   75.20  133 |   76.40  117  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 131  George Washington       =  75.50    4   3   75.25( 120)    0   0  |    0   1  |   75.58  131 |   75.53  130 |   75.10  135 |   75.14  129  A10
 132  UC San Diego            =  75.45    3   2   71.88( 185)    0   1  |    0   1  |   75.28  133 |   75.93  122 |   75.32  131 |   75.46  124  BIG WEST
 133  Middle Tennessee        =  75.40    5   3   76.59(  96)    0   1  |    0   1  |   75.29  132 |   75.42  131 |   75.87  126 |   78.22  105  CUSA
 134  Northern Colorado       =  74.97    3   2   77.02(  85)    0   1  |    0   2  |   75.10  134 |   74.53  136 |   75.23  132 |   76.40  116  BIG SKY
 135  UC Davis                =  74.69    4   4   74.14( 139)    0   0  |    0   0  |   74.61  136 |   74.92  134 |   74.64  139 |   73.35  151  MOUNTAIN WEST
 136  Southern Miss           =  74.65    6   2   67.30( 277)    0   0  |    0   1  |   74.56  138 |   74.77  135 |   74.81  136 |   75.59  123  SUN BELT
 137  Cincinnati              =  74.56    4   4   73.19( 159)    0   1  |    0   1  |   74.57  137 |   74.51  138 |   74.64  138 |   75.43  125  BIG 12
 138  Jacksonville            =  74.50    1   3   80.19(  52)    0   0  |    0   1  |   74.54  139 |   74.52  137 |   74.29  140 |   72.00  163  ATLANTIC SUN
 139  Washington State        =  74.36    2   6   83.55(  24)    0   1  |    0   3  |   74.74  135 |   73.94  145 |   73.47  150 |   69.29  198  PAC-12
 140  Tulsa                   =  74.25    5   2   59.24( 356)    1   0  |    1   0  |   74.05  143 |   74.45  139 |   74.75  137 |   73.03  155  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 141  North Texas             =  74.24    4   1   62.13( 344)    0   0  |    0   0  |   74.11  142 |   74.07  143 |   75.12  134 |   78.35  104  AMERICAN
 142  Dayton                  =  74.23    4   3   76.52( 100)    0   0  |    0   1  |   74.26  141 |   74.21  140 |   74.08  142 |   74.91  136  A10
 143  Sacramento State        =  74.12    4   2   66.68( 285)    0   0  |    0   0  |   74.43  140 |   73.62  146 |   73.73  145 |   71.10  174  BIG WEST
 144  UCF                     =  73.97    9   2   64.29( 324)    0   0  |    0   1  |   73.89  146 |   74.00  144 |   74.24  141 |   78.93  103  BIG 12
 145  Youngstown State        =  73.95    2   3   71.20( 199)    0   0  |    0   1  |   74.00  144 |   74.08  142 |   73.50  148 |   69.79  193  HORIZON
 146  South Dakota            =  73.94    4   3   67.73( 268)    0   0  |    0   0  |   73.92  145 |   74.09  141 |   73.72  146 |   73.14  152  SUMMIT
 147  St. Thomas              =  73.72    4   2   71.39( 195)    0   0  |    0   0  |   73.82  147 |   73.52  148 |   73.68  147 |   73.71  145  SUMMIT
 148  Pepperdine              =  73.60    2   4   74.81( 128)    0   0  |    0   0  |   73.66  148 |   73.55  147 |   73.47  149 |   71.02  176  WCC
 149  UTSA                    =  73.51    4   3   71.97( 182)    0   0  |    0   0  |   73.46  149 |   73.43  149 |   73.83  144 |   75.13  131  AMERICAN
 150  New Mexico              =  73.24    2   4   75.57( 116)    0   0  |    0   2  |   73.11  152 |   73.20  150 |   73.86  143 |   71.71  168  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 151  Idaho State             =  73.11    4   4   73.05( 163)    0   0  |    0   1  |   73.12  151 |   73.13  151 |   73.02  154 |   73.10  154  BIG SKY
 152  Towson                  =  72.99    3   4   81.39(  37)    0   2  |    0   3  |   73.10  153 |   73.06  152 |   72.39  161 |   70.28  185  CAA
 153  App State               =  72.99    5   2   69.85( 226)    0   0  |    0   0  |   73.10  154 |   73.05  153 |   72.39  160 |   74.65  139  SUN BELT
 154  Ohio                    =  72.94    3   2   75.87( 110)    0   0  |    0   1  |   72.94  155 |   72.95  154 |   72.94  155 |   75.13  130  MAC
 155  Eastern Washington      =  72.91    2   3   79.04(  65)    0   0  |    0   0  |   73.14  150 |   72.50  158 |   72.66  157 |   71.15  173  BIG SKY
 156  Eastern Kentucky        =  72.89    4   2   65.52( 304)    0   0  |    0   0  |   72.78  157 |   72.87  155 |   73.37  151 |   74.05  144  UAC
 157  Binghamton              =  72.84    6   3   73.42( 156)    0   0  |    0   0  |   72.79  156 |   72.77  156 |   73.13  152 |   76.25  118  AM. EAST
 158  La Salle                =  72.80    3   3   80.47(  50)    0   0  |    1   1  |   72.78  158 |   72.68  157 |   73.09  153 |   76.21  119  A10
 159  UMBC                    =  72.59    4   4   68.58( 250)    0   0  |    0   0  |   72.74  159 |   72.50  159 |   72.11  164 |   68.29  206  AM. EAST
 160  VCU                     =  72.42    4   4   66.23( 296)    0   1  |    0   2  |   72.61  160 |   72.22  161 |   72.01  168 |   67.02  215  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 161  Elon                    =  72.28    3   3   74.10( 140)    0   0  |    0   1  |   72.38  161 |   72.17  162 |   72.06  166 |   69.80  192  CAA
 162  Vermont                 =  72.04    5   3   71.12( 200)    0   0  |    0   1  |   71.97  162 |   71.88  165 |   72.62  159 |   77.65  111  AM. EAST
 163  Troy                    =  71.94    2   5   77.47(  78)    0   1  |    0   2  |   71.86  164 |   72.05  163 |   72.07  165 |   74.18  142  SUN BELT
 164  Charleston              =  71.91    4   2   71.01( 204)    0   1  |    0   2  |   71.79  165 |   71.80  168 |   72.65  158 |   79.91   92  CAA
 165  Southern Utah           =  71.87    2   3   72.05( 181)    0   0  |    0   0  |   71.78  166 |   72.40  160 |   71.23  173 |   67.36  212  BIG SKY
 166  Austin Peay             =  71.81    2   2   64.53( 320)    0   0  |    0   0  |   71.78  167 |   71.90  164 |   71.82  169 |   69.13  200  UAC
 167  Boise State             =  71.80    4   3   65.89( 300)    0   0  |    0   0  |   71.72  168 |   71.76  169 |   72.21  163 |   72.23  160  PAC-12
 168  East Tennessee State    =  71.78    6   2   66.71( 283)    0   1  |    0   2  |   71.88  163 |   71.86  166 |   71.21  174 |   73.40  150  SOCON
 169  Arkansas State          =  71.68    2   5   70.24( 219)    0   0  |    0   0  |   71.47  169 |   71.53  170 |   72.87  156 |   70.20  188  SUN BELT
 170  Providence              =  71.48    3   6   69.65( 231)    0   1  |    0   1  |   71.39  170 |   71.40  172 |   72.02  167 |   67.54  210  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 171  Central Arkansas        =  71.35    2   4   73.92( 145)    0   1  |    0   1  |   71.26  172 |   71.36  173 |   71.68  171 |   69.72  195  UAC
 172  Hawai'i                 =  71.32    2   7   80.14(  53)    0   0  |    0   3  |   71.24  174 |   71.29  175 |   71.71  170 |   72.00  164  MOUNTAIN WEST
 173  Western Illinois        =  71.30    4   1   64.32( 323)    0   1  |    0   1  |   70.85  177 |   71.85  167 |   72.22  162 |   79.61   97  OVC
 174  San Diego               =  71.26    5   3   70.92( 206)    0   0  |    0   1  |   71.37  171 |   71.42  171 |   70.47  179 |   70.57  180  WCC
 175  Drexel                  =  71.25    4   4   72.23( 175)    0   0  |    0   1  |   71.25  173 |   71.33  174 |   71.07  175 |   70.51  181  CAA
 176  Howard                  =  70.87    2   7   76.16( 106)    0   0  |    0   1  |   70.94  176 |   70.88  176 |   70.53  178 |   67.22  213  MEAC
 177  Sam Houston             =  70.73    3   2   71.66( 189)    0   0  |    0   0  |   70.68  179 |   70.54  178 |   71.30  172 |   72.87  156  CUSA
 178  Radford                 =  70.72    3   3   76.08( 108)    0   1  |    0   2  |   70.78  178 |   70.73  177 |   70.45  180 |   71.77  166  BIG SOUTH
 179  Fairleigh Dickinson     =  70.60    3   5   90.26(   8)    0   4  |    0   4  |   70.97  175 |   70.04  186 |   70.09  187 |   72.19  161  NEC
 180  Southern Illinois       =  70.52    6   2   65.75( 302)    0   0  |    0   1  |   70.52  180 |   70.40  179 |   70.78  177 |   71.48  171  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 181  Boston College          =  70.42    5   4   68.10( 259)    0   0  |    0   1  |   70.36  181 |   70.33  181 |   70.82  176 |   70.21  187  ACC
 182  Maine                   =  70.35    4   4   74.31( 136)    0   1  |    0   2  |   70.36  182 |   70.38  180 |   70.26  184 |   73.13  153  AM. EAST
 183  Holy Cross              =  70.27    4   4   73.50( 154)    0   0  |    0   1  |   70.25  183 |   70.29  183 |   70.29  183 |   72.68  159  PATRIOT
 184  Chattanooga             =  70.26    4   3   67.53( 270)    0   0  |    0   1  |   70.21  184 |   70.33  182 |   70.35  182 |   69.45  196  SOCON
 185  Northern Iowa           =  70.09    1   6   81.56(  35)    0   1  |    0   3  |   70.05  186 |   70.16  185 |   70.12  185 |   69.76  194  MVC
 186  New Mexico State        =  70.06    4   4   70.59( 213)    0   0  |    0   0  |   70.16  185 |   70.22  184 |   69.36  192 |   65.92  230  CUSA
 187  Stony Brook             =  69.73    4   1   63.58( 329)    0   0  |    0   0  |   69.82  187 |   69.86  188 |   69.12  197 |   69.83  191  CAA
 188  Longwood                =  69.59    2   3   77.17(  82)    0   0  |    0   0  |   69.58  189 |   69.57  189 |   69.69  189 |   71.75  167  BIG SOUTH
 189  Bradley                 =  69.57    3   5   73.57( 152)    0   0  |    0   1  |   69.66  188 |   69.54  190 |   69.24  194 |   69.06  201  MVC
 190  William & Mary          =  69.54    4   2   71.05( 202)    0   0  |    0   1  |   69.58  190 |   69.45  191 |   69.56  190 |   73.50  147  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 191  Georgia Southern        =  69.28    1   6   68.33( 253)    0   0  |    0   0  |   69.10  193 |   69.07  195 |   70.44  181 |   65.82  232  SUN BELT
 192  Utah Valley             =  69.28    2   3   78.95(  66)    0   0  |    0   1  |   69.30  192 |   69.31  193 |   69.14  196 |   71.62  169  BIG WEST
 193  North Florida           =  69.24    5   2   70.85( 209)    0   0  |    0   0  |   69.31  191 |   69.38  192 |   68.67  198 |   71.31  172  ATLANTIC SUN
 194  Penn State              =  69.19    1   7   79.79(  55)    0   1  |    0   2  |   69.07  194 |   68.98  196 |   70.09  186 |   70.26  186  BIG TEN
 195  Bryant                  =  69.10    6   1   62.55( 338)    0   0  |    0   0  |   68.85  198 |   70.01  187 |   68.50  202 |   72.76  158  AM. EAST
 196  Robert Morris           =  69.04    4   4   69.69( 228)    0   0  |    0   1  |   68.95  195 |   69.10  194 |   69.33  193 |   69.18  199  HORIZON
 197  Purdue Fort Wayne       =  68.99    3   4   70.30( 217)    0   0  |    0   0  |   68.86  197 |   68.89  197 |   69.72  188 |   70.45  182  HORIZON
 198  Charlotte               =  68.89    2   5   76.28( 104)    0   0  |    0   0  |   68.84  199 |   68.85  198 |   69.15  195 |   70.94  178  AMERICAN
 199  Western Michigan        =  68.84    3   3   68.75( 247)    0   0  |    0   0  |   68.93  196 |   68.33  203 |   69.38  191 |   66.41  224  MAC
 200  Pacific                 =  68.61    2   5   76.43( 102)    0   1  |    0   1  |   68.74  200 |   68.48  201 |   68.29  204 |   68.15  208  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 201  Saint Louis             =  68.32    5   4   67.81( 266)    0   0  |    0   0  |   68.23  203 |   68.71  199 |   67.99  209 |   68.98  202  A10
 202  UAB                     =  68.32    2   4   70.29( 218)    0   0  |    0   1  |   68.22  204 |   68.55  200 |   68.31  203 |   66.56  219  AMERICAN
 203  Western Kentucky        =  68.26    3   2   70.62( 212)    0   1  |    0   1  |   68.34  201 |   68.32  204 |   67.77  212 |   67.50  211  CUSA
 204  Navy                    =  68.26    4   4   72.97( 166)    0   1  |    0   1  |   68.26  202 |   68.34  202 |   68.07  207 |   73.48  149  PATRIOT
 205  Old Dominion            =  68.11    3   5   70.82( 210)    0   0  |    0   1  |   68.05  206 |   67.99  207 |   68.63  199 |   70.97  177  SUN BELT
 206  Eastern Michigan        =  68.09    0   7   84.16(  23)    0   1  |    0   3  |   68.03  207 |   67.97  208 |   68.61  200 |   63.72  260  MAC
 207  Delaware                =  68.06    3   5   77.21(  81)    0   0  |    0   2  |   67.93  210 |   68.13  206 |   68.51  201 |   65.75  233  CUSA
 208  Air Force               =  68.05    2   6   69.38( 236)    0   0  |    0   0  |   68.12  205 |   68.13  205 |   67.60  213 |   63.44  266  MOUNTAIN WEST
 209  Furman                  =  67.83    3   4   65.58( 303)    0   0  |    0   0  |   67.93  209 |   67.45  213 |   68.12  206 |   63.21  270  SOCON
 210  Florida Atlantic        =  67.79    3   5   74.08( 141)    0   1  |    0   3  |   67.98  208 |   67.73  209 |   67.07  215 |   66.50  223  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 211  East Texas A&M          =  67.75    3   4   74.40( 135)    0   1  |    0   1  |   67.82  212 |   67.72  211 |   67.49  214 |   65.87  231  SOUTHLAND
 212  Duquesne                =  67.67    6   1   62.55( 339)    0   1  |    0   1  |   67.60  213 |   67.73  210 |   67.81  210 |   74.17  143  A10
 213  Cleveland State         =  67.56    3   4   68.76( 246)    0   0  |    0   0  |   67.43  214 |   67.56  212 |   68.14  205 |   68.56  205  HORIZON
 214  UT Arlington            =  67.51    3   4   66.97( 280)    0   1  |    0   1  |   67.86  211 |   66.55  217 |   67.79  211 |   65.19  239  UAC
 215  Bowling Green           =  67.11    3   4   67.51( 271)    0   0  |    0   0  |   67.19  215 |   67.09  214 |   66.84  217 |   67.20  214  MAC
 216  Brown                   =  67.06    4   5   68.23( 257)    0   1  |    0   1  |   66.89  216 |   66.91  215 |   68.07  208 |   69.31  197  IVY
 217  North Alabama           =  66.57    3   3   80.60(  46)    0   1  |    0   3  |   66.55  217 |   66.69  216 |   66.46  220 |   70.33  184  UAC
 218  McNeese                 =  66.25    1   6   79.36(  62)    0   1  |    0   1  |   66.14  218 |   66.07  219 |   67.04  216 |   70.61  179  SOUTHLAND
 219  Akron                   =  66.00    2   6   78.26(  72)    0   1  |    0   2  |   66.04  219 |   66.07  220 |   65.71  225 |   62.38  275  MAC
 220  St. Bonaventure         =  65.98    4   2   64.15( 327)    0   0  |    0   0  |   65.97  220 |   65.93  221 |   66.14  222 |   68.93  203  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 221  Florida International   =  65.94    2   4   67.42( 274)    0   0  |    0   1  |   65.81  221 |   65.83  223 |   66.65  218 |   65.53  236  CUSA
 222  Montana                 =  65.73    1   4   82.28(  29)    0   0  |    0   1  |   65.72  222 |   65.75  225 |   65.73  224 |   64.78  245  BIG SKY
 223  East Carolina           =  65.72    3   4   71.54( 192)    0   0  |    0   1  |   65.50  227 |   65.76  224 |   66.57  219 |   70.12  189  AMERICAN
 224  Drake                   =  65.70    3   6   70.91( 207)    0   1  |    0   2  |   65.65  223 |   65.91  222 |   65.50  226 |   64.80  243  MVC
 225  Southern                =  65.61    0   7   96.81(   3)    0   4  |    0   4  |   65.23  228 |   66.12  218 |   66.28  221 |   65.62  235  SWAC
 226  Milwaukee               =  65.57    3   6   72.24( 174)    0   0  |    0   1  |   65.65  224 |   65.64  226 |   65.09  231 |   63.74  259  HORIZON
 227  Hofstra                 =  65.53    2   3   71.91( 184)    0   0  |    0   0  |   65.55  226 |   65.54  228 |   65.40  228 |   65.13  241  CAA
 228  Iona                    =  65.51    3   5   68.60( 249)    0   1  |    0   1  |   65.61  225 |   65.63  227 |   64.87  233 |   62.03  279  METRO
 229  Lindenwood              =  65.20    1   8   72.90( 167)    0   1  |    0   1  |   64.91  233 |   65.46  229 |   65.95  223 |   63.95  256  OVC
 230  Tarleton State          =  65.09    2   4   71.80( 187)    0   2  |    0   2  |   65.13  229 |   65.14  230 |   64.80  234 |   64.25  250  UAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 231  Siena                   =  65.04    5   4   66.14( 298)    0   0  |    0   0  |   65.10  230 |   65.12  231 |   64.67  237 |   66.51  222  METRO
 232  Oakland                 =  64.94    2   4   81.39(  36)    0   0  |    0   1  |   64.95  232 |   64.89  233 |   65.00  232 |   66.36  226  HORIZON
 233  Kansas City             =  64.91    2   5   73.92( 146)    0   1  |    0   1  |   65.08  231 |   64.77  235 |   64.42  242 |   63.22  269  SUMMIT
 234  Yale                    =  64.80    4   2   60.76( 350)    0   0  |    0   0  |   64.79  235 |   64.88  234 |   64.72  235 |   63.98  254  IVY
 235  North Carolina A&T      =  64.70    1   6   77.62(  77)    0   1  |    0   1  |   64.82  234 |   64.64  236 |   64.28  243 |   63.42  267  CAA
 236  Lamar                   =  64.63    0   6   79.53(  59)    0   0  |    0   0  |   64.43  238 |   64.64  237 |   65.49  227 |   63.67  263  SOUTHLAND
 237  Kent State              =  64.62    1   5   70.13( 221)    0   0  |    0   1  |   64.27  239 |   65.03  232 |   65.38  229 |   65.99  228  MAC
 238  UTEP                    =  64.52    5   3   62.47( 340)    0   0  |    0   0  |   64.52  236 |   64.47  238 |   64.57  240 |   65.26  238  MOUNTAIN WEST
 239  Nicholls                =  64.40    1   5   73.62( 150)    0   0  |    0   2  |   64.46  237 |   64.45  239 |   64.08  245 |   59.47  298  SOUTHLAND
 240  Oral Roberts            =  64.22    1   7   90.35(   7)    0   3  |    0   4  |   64.03  242 |   64.38  240 |   64.71  236 |   63.93  258  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 241  IU Indianapolis         =  64.18    3   3   67.58( 269)    0   0  |    0   0  |   64.16  240 |   64.21  241 |   64.21  244 |   66.39  225  HORIZON
 242  NJIT                    =  64.14    6   2   59.26( 354)    0   0  |    0   0  |   64.06  241 |   64.16  242 |   64.42  241 |   69.89  190  AM. EAST
 243  Loyola Chicago          =  64.08    3   5   69.75( 227)    0   0  |    0   0  |   63.96  243 |   64.07  243 |   64.63  238 |   66.33  227  A10
 244  Stephen F. Austin       =  64.08    0   3   76.73(  91)    0   0  |    0   0  |   63.91  244 |   63.91  245 |   65.12  230 |   66.54  221  SOUTHLAND
 245  Wichita State           =  63.91    3   5   69.43( 235)    0   1  |    0   1  |   63.83  245 |   64.02  244 |   64.00  246 |   64.38  248  AMERICAN
 246  UAlbany                 =  63.83    6   2   61.62( 345)    0   0  |    0   1  |   63.69  247 |   63.75  248 |   64.58  239 |   73.58  146  AM. EAST
 247  Northern Arizona        =  63.62    0   5   84.65(  19)    0   1  |    0   2  |   63.77  246 |   63.65  250 |   62.92  259 |   61.65  280  BIG SKY
 248  Quinnipiac              =  63.42    2   6   67.02( 278)    0   0  |    0   1  |   63.13  254 |   63.88  247 |   63.78  247 |   64.95  242  METRO
 249  UNC Wilmington          =  63.28    2   2   57.44( 360)    0   0  |    0   0  |   63.42  248 |   63.36  251 |   62.49  265 |   57.25  315  CAA
 250  Seattle U               =  63.27    4   4   64.91( 314)    0   1  |    0   1  |   63.18  252 |   63.88  246 |   62.53  264 |   61.34  283  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 251  Indiana State           =  63.25    5   3   60.61( 351)    0   0  |    0   0  |   63.29  249 |   63.27  252 |   63.07  254 |   64.79  244  MVC
 252  New Hampshire           =  63.16    4   4   59.12( 357)    0   0  |    0   0  |   63.22  251 |   63.03  257 |   63.17  252 |   60.70  286  AM. EAST
 253  San José State          =  63.14    3   4   78.52(  69)    0   2  |    0   3  |   63.24  250 |   63.17  253 |   62.63  262 |   63.59  265  MOUNTAIN WEST
 254  SIU Edwardsville        =  63.13    2   3   65.50( 305)    0   0  |    0   0  |   63.16  253 |   63.14  254 |   62.93  257 |   63.25  268  OVC
 255  Loyola Maryland         =  63.12    2   4   63.57( 330)    0   0  |    0   0  |   63.10  256 |   63.13  255 |   63.14  253 |   59.89  295  PATRIOT
 256  Detroit Mercy           =  62.93    3   5   67.43( 273)    0   2  |    0   2  |   63.10  255 |   62.98  258 |   62.10  273 |   59.26  302  HORIZON
 257  Tennessee Tech          =  62.90    3   4   69.27( 239)    0   0  |    0   1  |   62.69  261 |   63.06  256 |   63.52  248 |   66.78  216  SOCON
 258  Nevada                  =  62.88    1   7   72.54( 172)    0   0  |    0   0  |   62.86  258 |   62.84  260 |   63.04  256 |   61.39  282  MOUNTAIN WEST
 259  Northwestern State      =  62.85    2   4   85.39(  15)    0   2  |    0   2  |   62.75  260 |   62.81  261 |   63.33  250 |   67.66  209  SOUTHLAND
 260  Dartmouth               =  62.84    4   1   60.59( 352)    0   0  |    0   0  |   62.93  257 |   62.95  259 |   62.28  271 |   64.71  246  IVY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 261  Samford                 =  62.84    2   5   80.83(  44)    0   0  |    0   2  |   62.80  259 |   62.81  262 |   63.06  255 |   65.46  237  SOCON
 262  UL Monroe               =  62.71    0   7   71.67( 188)    0   0  |    0   1  |   62.60  264 |   62.57  266 |   63.48  249 |   61.01  284  SUN BELT
 263  UT Rio Grande Valley    =  62.70    0   7   79.79(  56)    0   0  |    0   0  |   62.65  262 |   62.66  264 |   62.93  258 |   62.55  274  SOUTHLAND
 264  Northeastern            =  62.61    3   4   64.44( 322)    0   0  |    0   0  |   62.60  263 |   62.72  263 |   62.45  267 |   61.44  281  CAA
 265  Buffalo                 =  62.42    4   4   68.25( 255)    0   0  |    0   1  |   62.45  265 |   62.38  267 |   62.34  268 |   64.07  252  MAC
 266  Utah State              =  62.31    2   7   82.88(  26)    0   2  |    0   3  |   62.11  266 |   62.62  265 |   62.61  263 |   64.28  249  PAC-12
 267  Cal State Fullerton     =  62.15    2   3   68.94( 244)    0   0  |    0   0  |   61.96  271 |   61.99  272 |   63.24  251 |   66.68  218  BIG WEST
 268  Hampton                 =  62.07    1   5   73.50( 155)    0   0  |    0   0  |   61.48  278 |   63.75  249 |   61.50  279 |   59.26  303  CAA
 269  Morehead State          =  62.05    0   8   74.03( 143)    0   2  |    0   2  |   62.08  268 |   62.07  271 |   61.87  278 |   57.79  312  OVC
 270  Bucknell                =  62.04    3   6   62.97( 335)    0   0  |    0   1  |   61.98  270 |   62.13  268 |   62.15  272 |   59.25  304  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 271  Wyoming                 =  62.02    3   5   74.69( 131)    0   0  |    0   1  |   62.00  269 |   61.73  274 |   62.65  261 |   68.84  204  MOUNTAIN WEST
 272  Louisiana               =  61.99    3   5   66.33( 293)    0   0  |    0   0  |   62.09  267 |   62.11  269 |   61.37  280 |   59.82  296  SUN BELT
 273  Saint Mary's            =  61.91    1   6   70.75( 211)    0   0  |    0   0  |   61.76  273 |   61.83  273 |   62.71  260 |   63.98  255  WCC
 274  Norfolk State           =  61.90    3   4   76.22( 105)    0   1  |    0   2  |   61.78  272 |   62.10  270 |   62.07  274 |   71.06  175  MEAC
 275  Alabama A&M             =  61.75    2   5   80.95(  42)    0   1  |    0   3  |   61.63  275 |   61.66  275 |   62.46  266 |   65.65  234  SWAC
 276  Jackson State           =  61.70    1   5   77.25(  79)    0   0  |    0   1  |   61.67  274 |   61.66  276 |   61.89  277 |   59.42  299  SWAC
 277  Stetson                 =  61.62    2   7   75.36( 119)    0   1  |    0   3  |   61.51  277 |   61.50  279 |   62.32  269 |   64.04  253  ATLANTIC SUN
 278  Mercer                  =  61.61    4   2   63.47( 331)    0   0  |    0   1  |   61.52  276 |   61.60  277 |   62.00  275 |   66.69  217  SOCON
 279  Weber State             =  61.56    2   3   63.24( 334)    0   0  |    0   0  |   61.46  279 |   61.60  278 |   61.92  276 |   63.07  272  BIG SKY
 280  Western Carolina        =  61.32    4   2   61.29( 347)    0   0  |    0   0  |   61.41  280 |   61.39  282 |   60.84  284 |   60.11  291  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 281  Cal State Bakersfield   =  61.21    1   4   80.43(  51)    0   1  |    0   2  |   61.25  282 |   61.11  284 |   61.22  281 |   60.45  288  BIG WEST
 282  Omaha                   =  61.15    3   5   73.32( 158)    0   1  |    0   1  |   61.27  281 |   61.40  281 |   60.11  288 |   59.31  301  SUMMIT
 283  Jacksonville State      =  60.96    1   4   68.40( 252)    0   0  |    0   0  |   60.72  284 |   61.41  280 |   61.13  282 |   63.93  257  CUSA
 284  Incarnate Word          =  60.89    1   5   75.65( 114)    0   0  |    0   0  |   61.02  283 |   60.60  287 |   60.89  283 |   63.17  271  SOUTHLAND
 285  Central Michigan        =  60.83    1   7   86.05(  14)    0   3  |    0   4  |   60.57  288 |   60.66  285 |   62.28  270 |   70.35  183  MAC
 286  Little Rock             =  60.77    1   6   77.22(  80)    0   1  |    0   1  |   60.57  287 |   61.32  283 |   60.63  285 |   64.17  251  UAC
 287  Northern Illinois       =  60.58    3   4   66.26( 294)    0   0  |    0   0  |   60.62  285 |   60.61  286 |   60.38  286 |   62.33  277  HORIZON
 288  Portland State          =  60.57    0   8   73.06( 161)    0   0  |    0   0  |   60.62  286 |   60.59  288 |   60.33  287 |   53.94  336  BIG SKY
 289  Marist                  =  60.46    1   7   68.25( 256)    0   0  |    0   0  |   60.53  289 |   60.54  289 |   60.01  291 |   55.92  326  METRO
 290  Sacred Heart            =  59.86    0   7   71.02( 203)    0   0  |    0   1  |   59.87  290 |   59.86  291 |   59.79  296 |   52.65  342  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 291  Fordham                 =  59.83    3   4   62.41( 342)    0   1  |    0   1  |   59.80  291 |   59.86  292 |   59.92  293 |   62.35  276  A10
 292  Utah Tech               =  59.79    1   4   72.89( 168)    0   0  |    0   0  |   59.79  292 |   59.69  294 |   60.03  290 |   62.70  273  BIG SKY
 293  Cornell                 =  59.65    3   5   66.17( 297)    0   1  |    0   1  |   59.54  295 |   59.72  293 |   60.05  289 |   60.98  285  IVY
 294  Cal State Northridge    =  59.65    1   4   75.82( 112)    0   0  |    0   0  |   59.59  294 |   59.68  295 |   59.86  295 |   63.63  264  BIG WEST
 295  Grambling               =  59.57    1   6   74.76( 130)    0   0  |    0   1  |   59.52  296 |   59.44  296 |   59.98  292 |   58.70  307  SWAC
 296  Canisius                =  59.55    3   5   68.00( 261)    0   0  |    0   0  |   59.73  293 |   59.44  297 |   58.96  305 |   58.77  306  METRO
 297  South Alabama           =  59.36    2   6   66.85( 281)    0   0  |    0   0  |   59.03  301 |   59.94  290 |   59.75  297 |   62.26  278  SUN BELT
 298  UNC Greensboro          =  59.32    3   3   57.67( 359)    0   0  |    0   2  |   59.27  297 |   59.23  298 |   59.73  299 |   60.55  287  SOCON
 299  Manhattan               =  59.13    2   5   65.19( 309)    0   0  |    0   0  |   59.18  298 |   59.22  299 |   58.77  306 |   60.41  290  METRO
 300  Wofford                 =  59.13    2   5   73.01( 164)    0   0  |    0   1  |   59.09  299 |   58.96  304 |   59.64  300 |   63.67  262  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 301  West Georgia            =  58.98    4   2   56.23( 362)    0   0  |    0   1  |   58.82  305 |   59.05  301 |   59.56  301 |   65.93  229  UAC
 302  Bethune-Cookman         =  58.97    3   4   63.70( 328)    0   0  |    0   1  |   59.02  302 |   59.14  300 |   58.42  309 |   56.81  318  SWAC
 303  Long Island University  =  58.95    1   6   76.58(  97)    0   0  |    0   0  |   58.91  303 |   59.00  302 |   59.02  304 |   58.16  309  NEC
 304  Southeast Missouri Stat =  58.87    2   8   76.07( 109)    0   2  |    0   2  |   59.08  300 |   57.91  313 |   59.74  298 |   63.70  261  OVC
 305  Campbell                =  58.84    1   8   69.93( 223)    0   0  |    0   1  |   58.74  306 |   58.73  307 |   59.50  302 |   59.70  297  CAA
 306  Eastern Illinois        =  58.83    1   8   77.68(  76)    0   1  |    0   2  |   58.91  304 |   58.97  303 |   58.26  311 |   55.98  325  OVC
 307  UC Riverside            =  58.78    0   5   73.86( 147)    0   0  |    0   0  |   58.57  308 |   58.68  308 |   59.86  294 |   60.44  289  BIG WEST
 308  Winthrop                =  58.64    1   5   75.68( 113)    0   0  |    0   1  |   58.64  307 |   58.79  305 |   58.34  310 |   56.38  320  BIG SOUTH
 309  UT Martin               =  58.58    2   6   81.15(  40)    0   0  |    0   3  |   58.51  310 |   58.45  310 |   59.14  303 |   66.54  220  OVC
 310  Mercyhurst              =  58.44    1   6   68.61( 248)    0   1  |    0   1  |   58.53  309 |   58.51  309 |   57.94  314 |   53.33  339  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 311  Boston University       =  58.21    1   6   63.37( 332)    0   0  |    0   0  |   58.09  311 |   58.22  311 |   58.73  307 |   56.16  322  PATRIOT
 312  Northern Kentucky       =  58.07    1   6   79.98(  54)    0   2  |    0   2  |   57.78  312 |   58.76  306 |   57.99  313 |   65.19  240  HORIZON
 313  Kennesaw State          =  57.65    2   3   68.30( 254)    0   0  |    0   1  |   57.20  319 |   58.12  312 |   58.68  308 |   64.58  247  CUSA
 314  Lipscomb                =  57.63    1   5   76.67(  93)    0   1  |    0   2  |   57.48  316 |   57.74  315 |   58.10  312 |   59.91  294  ATLANTIC SUN
 315  South Carolina Upstate  =  57.61    3   3   65.85( 301)    0   0  |    0   1  |   57.77  313 |   57.48  317 |   57.14  321 |   59.92  293  BIG SOUTH
 316  Arkansas-Pine Bluff     =  57.57    1   7   79.49(  60)    0   0  |    0   1  |   57.72  314 |   57.36  318 |   57.28  318 |   56.84  317  SWAC
 317  Rider                   =  57.48    2   4   66.42( 290)    0   0  |    0   0  |   57.49  315 |   57.54  316 |   57.34  317 |   57.65  313  METRO
 318  Texas A&M-Corpus Christ =  57.34    1   3   81.78(  33)    0   1  |    0   1  |   57.15  320 |   57.89  314 |   57.15  320 |   55.78  328  SOUTHLAND
 319  Denver                  =  57.29    1   5   72.20( 176)    0   1  |    0   1  |   57.24  318 |   57.19  320 |   57.68  315 |   59.95  292  WCC
 320  Wright State            =  57.25    0   6   70.93( 205)    0   1  |    0   1  |   57.26  317 |   57.27  319 |   57.17  319 |   55.69  330  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 321  Georgia State           =  57.11    0   7   67.39( 275)    0   1  |    0   1  |   57.03  321 |   57.02  321 |   57.67  316 |   56.25  321  SUN BELT
 322  Queens University       =  56.68    2   4   67.93( 264)    0   1  |    0   2  |   56.69  323 |   56.72  322 |   56.55  324 |   57.02  316  ATLANTIC SUN
 323  American University     =  56.61    0   6   68.98( 243)    0   0  |    0   0  |   56.57  324 |   56.70  323 |   56.61  323 |   52.45  343  PATRIOT
 324  Lafayette               =  56.50    1   6   62.65( 337)    0   0  |    0   1  |   56.85  322 |   55.51  327 |   56.88  322 |   53.68  337  PATRIOT
 325  Coppin State            =  56.40    1   7   81.06(  41)    0   2  |    0   3  |   56.51  325 |   56.42  324 |   55.89  326 |   59.34  300  MEAC
 326  Cal Poly                =  56.06    1   3   89.76(   9)    0   2  |    0   2  |   56.12  326 |   56.07  325 |   55.77  327 |   57.88  311  BIG WEST
 327  Alabama State           =  55.73    0   5   75.12( 122)    0   0  |    0   1  |   55.64  327 |   55.65  326 |   56.26  325 |   55.88  327  SWAC
 328  Valparaiso              =  55.33    0   7   72.12( 179)    0   0  |    0   1  |   55.41  328 |   55.40  329 |   54.91  331 |   45.14  358  MVC
 329  Evansville              =  55.03    1   8   69.01( 240)    0   1  |    0   1  |   54.75  331 |   55.46  328 |   55.40  329 |   57.40  314  MVC
 330  Maryland Eastern Shore  =  54.98    0   9   84.82(  18)    0   0  |    0   4  |   54.90  330 |   54.97  330 |   55.38  330 |   58.77  305  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 331  Tennessee State         =  54.80    2   6   68.01( 260)    0   2  |    0   2  |   55.19  329 |   53.98  335 |   54.67  333 |   54.59  334  OVC
 332  North Dakota            =  54.80    2   3   64.76( 315)    0   0  |    0   0  |   54.67  332 |   54.73  331 |   55.46  328 |   58.60  308  SUMMIT
 333  SE Louisiana            =  54.25    1   5   98.80(   2)    0   3  |    0   3  |   54.11  334 |   54.36  333 |   54.67  334 |   55.72  329  SOUTHLAND
 334  Long Beach State        =  54.22    0   5   81.63(  34)    0   0  |    0   1  |   54.26  333 |   54.14  334 |   54.18  336 |   55.26  333  BIG WEST
 335  Saint Peter's           =  54.13    1   6   73.53( 153)    0   0  |    0   1  |   53.98  335 |   54.50  332 |   54.10  337 |   52.90  340  METRO
 336  Houston Christian       =  53.87    0   6   81.20(  39)    0   0  |    0   0  |   53.79  336 |   53.75  336 |   54.46  335 |   56.10  323  SOUTHLAND
 337  Merrimack               =  53.67    0   8   71.51( 194)    0   0  |    0   1  |   53.47  337 |   53.48  337 |   54.87  332 |   56.43  319  METRO
 338  New Haven               =  52.98    1   6   66.55( 287)    0   1  |    0   2  |   53.02  338 |   53.07  338 |   52.63  338 |   50.41  350  NEC
 339  Stonehill               =  52.00    1   7   72.68( 171)    0   1  |    0   1  |   52.05  339 |   51.57  340 |   52.56  339 |   55.99  324  NEC
 340  West Florida            =  51.65    1   6   67.88( 265)    0   0  |    0   0  |   51.67  340 |   51.61  339 |   51.64  342 |   52.41  344  ATLANTIC SUN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 341  Florida A&M             =  51.28    0   6   73.06( 162)    0   0  |    0   1  |   51.01  343 |   51.43  341 |   52.17  340 |   50.34  352  SWAC
 342  Morgan State            =  51.15    0   7   91.18(   6)    0   3  |    0   4  |   51.13  342 |   51.08  344 |   51.31  343 |   51.06  348  MEAC
 343  UNC Asheville           =  51.13    1   6   65.97( 299)    0   0  |    0   1  |   51.17  341 |   51.16  343 |   50.86  345 |   52.79  341  BIG SOUTH
 344  Colgate                 =  51.10    1   4   62.24( 343)    0   0  |    0   0  |   50.89  345 |   51.22  342 |   51.83  341 |   55.28  332  PATRIOT
 345  Gardner-Webb            =  50.96    0   7   64.23( 326)    0   1  |    0   1  |   50.89  344 |   50.99  345 |   51.23  344 |   49.20  354  BIG SOUTH
 346  UMass Lowell            =  50.42    3   4   54.37( 363)    0   0  |    0   0  |   50.26  347 |   50.60  346 |   50.76  346 |   53.43  338  AM. EAST
 347  Central Connecticut     =  50.37    3   6   64.56( 318)    0   0  |    0   0  |   50.40  346 |   50.11  348 |   50.74  347 |   52.05  345  NEC
 348  Alcorn State            =  50.31    0   5   82.72(  27)    0   0  |    0   2  |   50.25  348 |   50.25  347 |   50.68  348 |   55.59  331  SWAC
 349  Mount St. Mary's        =  48.98    1   6   69.00( 241)    0   1  |    0   1  |   48.74  349 |   48.66  352 |   50.60  349 |   58.06  310  METRO
 350  North Carolina Central  =  48.82    0   9   73.09( 160)    0   1  |    0   2  |   48.64  350 |   48.81  351 |   49.63  350 |   50.38  351  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 351  Delaware State          =  48.62    1   6   74.49( 133)    0   0  |    0   0  |   48.05  351 |   49.94  349 |   48.59  351 |   54.00  335  MEAC
 352  Charleston Southern     =  48.21    1   8   68.85( 245)    0   0  |    0   0  |   47.86  353 |   49.01  350 |   48.25  353 |   51.38  347  BIG SOUTH
 353  Le Moyne                =  48.08    1   6   72.78( 170)    0   1  |    0   2  |   48.02  352 |   47.96  353 |   48.52  352 |   49.07  355  NEC
 354  South Carolina State    =  46.68    2   5   57.37( 361)    0   0  |    0   0  |   46.87  354 |   46.05  355 |   47.07  355 |   48.46  356  MEAC
 355  Texas Southern          =  46.48    0   9   84.39(  20)    0   2  |    0   2  |   46.10  355 |   46.91  354 |   47.30  354 |   51.61  346  SWAC
 356  Presbyterian            =  45.15    0   6   67.94( 263)    0   0  |    0   0  |   45.27  356 |   45.12  356 |   44.68  356 |   40.56  362  BIG SOUTH
 357  Chicago State           =  44.12    1   7   69.49( 233)    0   0  |    0   0  |   43.77  357 |   44.77  357 |   44.42  357 |   50.73  349  NEC
 358  LSU New Orleans         =  40.87    0   7   79.39(  61)    0   0  |    0   1  |   40.23  359 |   41.76  358 |   41.96  359 |   47.95  357  SOUTHLAND
 359  Bellarmine              =  40.68    0   5   76.77(  89)    0   1  |    0   1  |   40.73  358 |   40.59  361 |   40.61  360 |   39.95  363  ATLANTIC SUN
 360  Wagner                  =  40.32    0   5   69.29( 237)    0   0  |    0   2  |   39.49  360 |   41.28  359 |   42.07  358 |   49.68  353  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.74]                                               [  3.74]       [  3.70]       [  3.82]       [  3.50]
 361  Mississippi Valley Stat =  39.25    0   8   67.74( 267)    0   0  |    0   0  |   38.53  362 |   40.73  360 |   39.61  362 |   44.20  360  SWAC
 362  Niagara                 =  39.04    1   7   64.49( 321)    0   1  |    0   1  |   38.76  361 |   39.29  362 |   39.74  361 |   44.92  359  METRO
 363  Prairie View A&M        =  38.43    0   2   93.80(   4)    0   1  |    0   1  |   38.37  363 |   38.17  363 |   39.20  363 |   43.84  361  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.83     16   LSU
   2  BIG TEN                     95.79     18   Michigan
   3  ACC                         89.30     18   Duke
   4  BIG 12                      88.25     16   TCU
   5  BIG EAST                    84.95     11   UConn
   6  IVY                         75.34      8   Columbia
   7  PAC-12                      74.97      9   Gonzaga
   8  A10                         74.26     14   Rhode Island
   9  AMERICAN                    74.18     13   Rice
  10  WCC                         71.87     10   Portland
  11  SUN BELT                    71.10     14   James Madison
  12  MAC                         70.29     12   Miami (OH)
  13  SUMMIT                      70.14      8   South Dakota State
  14  BIG SKY                     70.05     11   Montana State
  15  MOUNTAIN WEST               69.94     10   UNLV
  16  MVC                         69.56     11   Murray State
  17  CUSA                        69.44     10   Missouri State
  18  UAC                         68.52      9   Abilene Christian
  19  CAA                         67.93     13   Monmouth
  20  BIG WEST                    67.16     12   California Baptist
  21  AM. EAST                    66.50      9   Binghamton
  22  HORIZON                     66.47     12   Green Bay
  23  PATRIOT                     64.28     10   Army
  24  SOCON                       64.11      9   East Tennessee State
  25  OVC                         63.26      9   Southern Indiana
  26  ATLANTIC SUN                61.09      8   Florida Gulf Coast
  27  SOUTHLAND                   59.99     12   East Texas A&M
  28  METRO                       59.38     13   Fairfield
  29  BIG SOUTH                   58.91      9   High Point
  30  MEAC                        54.93      8   Howard
  31  SWAC                        53.89     12   Southern
  32  NEC                         52.87      9   Fairleigh Dickinson
```
