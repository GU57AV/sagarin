# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-10. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 10 Thursday.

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
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
   1  LSU                     = 122.61   11   0   67.24( 280)    0   0  |    3   0  |  123.04    1 |  122.08    1 |  121.73    1 |  115.88    4  SEC
   2  South Carolina          = 120.19   11   0   92.75(   3)    5   0  |    7   0  |  120.34    2 |  120.13    2 |  119.67    2 |  119.48    1  SEC
   3  Michigan                = 119.51   10   0   76.22(  86)    2   0  |    4   0  |  119.55    3 |  119.53    3 |  119.26    3 |  111.27    5  BIG TEN
   4  Texas                   = 116.75   11   0   76.63(  80)    3   0  |    3   0  |  116.50    4 |  117.27    4 |  116.90    4 |  116.90    2  SEC
   5  UConn                   = 115.21    7   4  103.11(   1)    4   4  |    4   4  |  115.25    5 |  115.38    5 |  114.77    5 |  110.25    6  BIG EAST
   6  USC                     = 111.75    9   1   81.12(  30)    2   1  |    3   1  |  112.13    6 |  111.64    6 |  110.30    6 |  101.90   12  BIG TEN
   7  UCLA                    = 107.82    9   0   81.09(  31)    1   0  |    4   0  |  107.77    7 |  107.60    7 |  108.46    7 |  116.82    3  BIG TEN
   8  Notre Dame              = 107.36   10   0   81.73(  25)    2   0  |    4   0  |  107.54    8 |  107.44    8 |  106.42    8 |  106.72    7  ACC
   9  Kentucky                = 106.18   11   0   70.69( 211)    1   0  |    3   0  |  106.16    9 |  106.57    9 |  105.49    9 |  105.36    8  SEC
  10  Duke                    = 105.41    6   3   82.81(  19)    0   2  |    1   3  |  105.56   10 |  105.42   10 |  104.76   10 |   99.76   19  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
  11  Iowa                    = 104.72   10   1   80.84(  33)    2   1  |    3   1  |  104.76   13 |  104.68   12 |  104.59   11 |  103.32    9  BIG TEN
  12  Louisville              = 104.68   11   2   69.41( 242)    1   2  |    1   2  |  104.77   12 |  104.58   13 |  104.43   12 |  102.80   10  ACC
  13  Maryland                = 104.65    8   2   75.89(  90)    0   2  |    1   2  |  104.79   11 |  104.71   11 |  103.95   14 |  100.08   17  BIG TEN
  14  Tennessee               = 104.26   10   2   71.00( 206)    0   1  |    0   2  |  104.48   15 |  103.75   16 |  104.23   13 |   95.88   27  SEC
  15  Oklahoma                = 104.09    9   2   69.47( 239)    0   1  |    2   2  |  104.18   16 |  104.29   14 |  103.33   15 |  100.16   16  SEC
  16  Illinois                = 104.09    9   0   71.28( 196)    0   0  |    1   0  |  104.50   14 |  103.74   17 |  102.97   16 |   96.71   24  BIG TEN
  17  TCU                     = 103.72   12   1   69.26( 246)    0   1  |    1   1  |  103.85   17 |  103.85   15 |  102.90   17 |  101.74   13  BIG 12
  18  Vanderbilt              = 102.33   10   2   67.65( 271)    0   2  |    0   2  |  102.38   18 |  102.50   18 |  101.83   18 |   98.74   21  SEC
  19  Ohio State              = 102.22    8   2   75.85(  93)    0   2  |    1   2  |  102.33   19 |  102.29   19 |  101.64   19 |  100.36   14  BIG TEN
  20  Nebraska                = 100.71    9   1   63.57( 333)    0   1  |    0   1  |  101.02   20 |  100.58   20 |   99.60   21 |   96.51   25  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
  21  Michigan State          =  99.54   10   1   65.97( 305)    0   0  |    0   1  |   99.54   21 |   99.47   21 |   99.66   20 |   97.99   23  BIG TEN
  22  Baylor                  =  99.19   11   1   65.30( 312)    0   1  |    0   1  |   99.36   23 |   98.97   22 |   98.84   23 |   93.78   31  BIG 12
  23  Washington              =  99.15    9   1   72.64( 158)    1   1  |    1   1  |   99.46   22 |   98.44   23 |   99.17   22 |   96.09   26  BIG TEN
  24  Minnesota               =  98.38   11   0   75.89(  89)    0   0  |    0   0  |   98.39   24 |   98.26   25 |   98.57   24 |  102.16   11  BIG TEN
  25  Oklahoma State          =  98.32    9   3   72.01( 180)    0   2  |    1   2  |   98.30   25 |   98.36   24 |   98.30   25 |   90.42   42  BIG 12
  26  Virginia Tech           =  97.75   11   0   72.31( 166)    3   0  |    3   0  |   97.75   26 |   97.70   26 |   97.84   26 |  100.28   15  ACC
  27  West Virginia           =  96.66    9   1   76.49(  82)    0   1  |    0   1  |   96.55   28 |   96.59   28 |   97.26   27 |  100.05   18  BIG 12
  28  NC State                =  96.55    9   3   79.95(  41)    0   2  |    0   3  |   96.60   27 |   96.37   29 |   96.68   29 |   95.03   29  ACC
  29  North Carolina          =  96.49    9   3   79.85(  42)    0   3  |    1   3  |   96.47   29 |   96.72   27 |   96.14   31 |   98.79   20  ACC
  30  Ole Miss                =  96.28    8   1   67.99( 267)    0   1  |    1   1  |   96.28   30 |   95.82   31 |   97.12   28 |   98.04   22  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
  31  Alabama                 =  95.96   10   2   61.34( 352)    0   0  |    0   1  |   95.84   31 |   96.06   30 |   96.30   30 |   90.15   43  SEC
  32  Mississippi State       =  95.47    9   1   71.34( 194)    0   1  |    2   1  |   95.53   32 |   95.74   32 |   94.75   32 |   92.72   33  SEC
  33  Oregon                  =  92.76    9   3   77.25(  73)    0   1  |    1   2  |   92.71   34 |   92.48   33 |   93.46   33 |   92.05   36  BIG TEN
  34  Miami                   =  92.58   10   1   65.97( 306)    0   1  |    0   1  |   92.89   33 |   91.70   37 |   92.87   34 |   91.61   38  ACC
  35  Butler                  =  92.32   12   0   69.37( 244)    0   0  |    0   0  |   92.48   35 |   92.34   34 |   91.57   35 |   87.72   47  BIG EAST
  36  California              =  91.76   11   0   71.34( 193)    0   0  |    0   0  |   91.89   36 |   91.74   36 |   91.23   36 |   94.18   30  ACC
  37  Indiana                 =  91.72   10   2   70.34( 218)    0   0  |    0   1  |   91.88   37 |   91.90   35 |   90.67   39 |   85.63   56  BIG TEN
  38  Arizona State           =  91.46   11   0   66.51( 293)    0   0  |    0   0  |   91.54   38 |   91.49   38 |   91.08   38 |   91.94   37  BIG 12
  39  Iowa State              =  90.21   10   2   68.20( 264)    0   2  |    0   2  |   90.07   40 |   90.05   41 |   91.09   37 |   92.06   35  BIG 12
  40  Clemson                 =  90.19   10   2   66.07( 303)    0   2  |    0   2  |   90.28   39 |   90.26   40 |   89.70   40 |   90.80   41  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
  41  Virginia                =  89.65    8   4   73.65( 141)    0   1  |    0   2  |   89.41   41 |   90.97   39 |   88.23   48 |   83.97   65  ACC
  42  Georgia                 =  89.38    8   3   71.72( 184)    0   0  |    0   2  |   89.33   42 |   89.43   42 |   89.51   42 |   88.12   44  SEC
  43  Syracuse                =  89.18    9   1   72.02( 179)    1   0  |    2   0  |   89.13   44 |   89.11   45 |   89.55   41 |   93.08   32  ACC
  44  St. John's              =  88.99    8   3   75.41( 106)    0   2  |    0   2  |   89.19   43 |   89.20   43 |   87.74   53 |   82.82   71  BIG EAST
  45  Columbia                =  88.98    9   3   82.54(  20)    0   3  |    0   3  |   88.95   45 |   89.13   44 |   88.85   43 |   92.35   34  IVY
  46  BYU                     =  88.81   10   2   71.19( 202)    0   0  |    0   0  |   88.91   46 |   88.82   46 |   88.39   45 |   85.33   60  BIG 12
  47  Wisconsin               =  88.56    8   4   69.95( 226)    0   1  |    0   2  |   88.72   47 |   88.58   47 |   87.82   52 |   80.46   90  BIG TEN
  48  Princeton               =  88.55   10   3   82.11(  22)    0   1  |    1   1  |   88.52   48 |   88.52   48 |   88.72   44 |   91.16   39  IVY
  49  Villanova               =  88.45    7   5   83.55(  15)    0   2  |    0   3  |   88.46   49 |   88.49   49 |   88.34   47 |   87.76   46  BIG EAST
  50  Colorado                =  88.32   10   0   71.12( 203)    0   0  |    2   0  |   88.30   50 |   88.33   50 |   88.36   46 |   95.63   28  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
  51  South Dakota State      =  88.18    5   4   86.44(   6)    0   3  |    0   3  |   88.13   51 |   88.28   51 |   88.20   49 |   87.24   49  SUMMIT
  52  Fairfield               =  87.95    7   3   80.55(  35)    0   0  |    1   2  |   87.94   52 |   87.88   52 |   88.10   51 |   86.18   52  METRO
  53  Utah                    =  87.56    8   2   68.22( 262)    0   1  |    0   2  |   87.63   53 |   87.46   53 |   87.44   54 |   85.36   58  BIG 12
  54  Texas Tech              =  87.33    8   2   72.13( 175)    0   0  |    0   1  |   87.37   54 |   87.19   54 |   87.40   55 |   90.90   40  BIG 12
  55  Kansas State            =  87.15   10   3   71.66( 188)    0   1  |    0   3  |   87.27   55 |   86.30   59 |   88.20   50 |   86.12   53  BIG 12
  56  Rhode Island            =  86.86    5   5   80.73(  34)    0   0  |    0   4  |   86.89   57 |   87.02   56 |   86.46   56 |   82.26   75  A10
  57  Harvard                 =  86.73    8   5   81.44(  27)    0   2  |    1   3  |   87.01   56 |   86.39   58 |   86.18   58 |   85.36   59  IVY
  58  Rutgers                 =  86.67   11   2   68.33( 259)    0   1  |    1   1  |   86.72   58 |   86.81   57 |   86.18   59 |   84.49   63  BIG TEN
  59  Kansas                  =  86.37    8   3   75.56( 102)    0   2  |    0   2  |   86.45   59 |   86.21   60 |   86.32   57 |   87.21   50  BIG 12
  60  Florida                 =  86.16    6   4   76.83(  76)    0   0  |    0   2  |   85.89   60 |   87.08   55 |   85.58   60 |   83.80   67  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
  61  Montana State           =  85.72    3   3   84.47(  11)    0   2  |    0   2  |   85.82   61 |   85.76   62 |   85.25   61 |   81.89   81  BIG SKY
  62  Auburn                  =  85.37    9   2   75.96(  87)    0   0  |    1   1  |   85.42   62 |   85.47   63 |   84.96   63 |   87.25   48  SEC
  63  Idaho                   =  85.29    7   1   69.87( 229)    0   0  |    0   0  |   85.04   63 |   86.02   61 |   85.04   62 |   82.40   74  BIG SKY
  64  Florida State           =  84.83    9   2   70.66( 213)    0   1  |    0   1  |   84.97   64 |   84.74   65 |   84.41   66 |   83.79   68  ACC
  65  Green Bay               =  84.59    6   3   79.53(  44)    0   2  |    1   2  |   84.71   66 |   84.76   64 |   83.79   69 |   82.64   73  HORIZON
  66  Miami (OH)              =  84.59    7   1   69.39( 243)    0   0  |    0   0  |   84.74   65 |   84.53   66 |   84.09   67 |   84.43   64  MAC
  67  Richmond                =  84.41    9   2   69.94( 227)    0   0  |    1   1  |   84.31   67 |   84.34   67 |   84.95   64 |   86.47   51  A10
  68  James Madison           =  84.28    7   5   74.24( 128)    0   0  |    0   2  |   84.27   68 |   84.19   68 |   84.50   65 |   82.06   77  SUN BELT
  69  Louisiana Tech          =  83.90    7   3   71.67( 187)    0   0  |    0   2  |   83.89   69 |   83.90   69 |   83.91   68 |   82.64   72  SUN BELT
  70  Seton Hall              =  83.52    6   7   84.34(  12)    0   2  |    1   4  |   83.49   70 |   83.45   70 |   83.78   70 |   81.82   82  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
  71  UNLV                    =  83.37    4   5   82.06(  23)    0   2  |    0   4  |   83.45   71 |   83.40   71 |   83.00   73 |   80.05   91  MOUNTAIN WEST
  72  Murray State            =  83.36    6   4   72.19( 171)    0   0  |    0   2  |   83.34   72 |   83.34   73 |   83.44   71 |   78.90  102  MVC
  73  Rice                    =  83.28    9   1   68.20( 263)    0   0  |    0   1  |   83.34   73 |   83.38   72 |   82.86   75 |   87.82   45  AMERICAN
  74  Illinois State          =  82.92    8   2   72.25( 169)    0   0  |    0   0  |   82.99   74 |   82.97   74 |   82.49   76 |   81.44   85  MVC
  75  Missouri                =  82.59    8   4   69.25( 247)    0   1  |    0   1  |   82.75   76 |   82.42   80 |   82.24   78 |   79.38   99  SEC
  76  Saint Joseph's          =  82.59    4   5   84.92(  10)    0   2  |    0   4  |   82.67   77 |   82.61   76 |   82.23   79 |   81.15   87  A10
  77  Georgia Tech            =  82.58    6   5   78.34(  57)    0   1  |    1   5  |   82.51   79 |   82.59   77 |   82.90   74 |   82.00   79  ACC
  78  Pennsylvania            =  82.49    7   3   75.60( 100)    0   1  |    0   2  |   82.53   78 |   82.63   75 |   82.08   80 |   83.42   69  IVY
  79  Santa Clara             =  82.45    7   2   75.37( 107)    0   0  |    0   1  |   82.44   80 |   82.47   78 |   82.47   77 |   85.84   54  WCC
  80  Gonzaga                 =  82.41    7   5   76.48(  83)    0   0  |    0   2  |   82.26   81 |   82.42   79 |   83.06   72 |   81.36   86  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
  81  Portland                =  81.99    5   3   70.92( 207)    0   0  |    0   1  |   82.16   82 |   82.01   83 |   81.28   84 |   75.96  122  WCC
  82  Temple                  =  81.99    8   1   76.65(  79)    0   0  |    1   0  |   82.07   83 |   81.98   84 |   81.63   82 |   85.47   57  AMERICAN
  83  South Florida           =  81.96    8   3   73.17( 153)    0   0  |    0   0  |   81.94   84 |   82.33   81 |   81.39   83 |   82.97   70  AMERICAN
  84  Davidson                =  81.92    4   7   80.08(  39)    0   2  |    0   5  |   81.84   85 |   82.11   82 |   81.96   81 |   75.01  134  A10
  85  Pittsburgh              =  81.61    7   2   58.25( 360)    0   0  |    0   0  |   82.85   75 |   79.98   93 |   79.29   96 |   68.29  208  ACC
  86  Abilene Christian       =  81.54    6   1   69.61( 236)    0   1  |    0   1  |   81.69   86 |   81.69   85 |   80.63   87 |   80.69   89  UAC
  87  George Mason            =  81.02    9   4   75.88(  91)    0   1  |    0   2  |   81.05   88 |   80.97   88 |   80.95   85 |   83.95   66  A10
  88  Tulane                  =  80.99    8   1   61.69( 348)    0   0  |    0   1  |   81.09   87 |   81.29   87 |   80.02   90 |   79.84   93  AMERICAN
  89  Creighton               =  80.87    6   3   78.01(  63)    0   1  |    0   1  |   80.83   89 |   81.50   86 |   79.85   93 |   81.63   83  BIG EAST
  90  North Dakota State      =  80.50    2   6   81.38(  28)    0   0  |    0   1  |   80.43   92 |   80.47   89 |   80.91   86 |   76.10  121  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
  91  Arizona                 =  80.38    8   2   74.55( 123)    0   2  |    0   2  |   80.42   93 |   80.34   90 |   80.25   89 |   85.14   61  BIG 12
  92  Georgetown              =  80.30    6   6   74.35( 126)    0   0  |    0   3  |   80.46   90 |   79.96   94 |   80.26   88 |   75.49  125  BIG EAST
  93  Houston                 =  80.25    9   2   62.88( 335)    0   1  |    0   1  |   80.45   91 |   80.03   92 |   79.79   94 |   77.84  108  BIG 12
  94  Oregon State            =  79.83    5   4   77.27(  72)    0   1  |    1   1  |   79.82   95 |   79.83   95 |   79.86   92 |   79.80   94  PAC-12
  95  Arkansas                =  79.76    9   1   65.73( 310)    0   0  |    0   0  |   80.20   94 |   78.84   96 |   79.57   95 |   82.02   78  SEC
  96  Stanford                =  79.58    6   5   81.31(  29)    0   1  |    0   2  |   79.24   96 |   80.15   91 |   79.99   91 |   84.77   62  ACC
  97  Marshall                =  78.78    6   3   75.35( 108)    0   2  |    0   2  |   78.84   98 |   78.83   97 |   78.46   98 |   81.98   80  SUN BELT
  98  Missouri State          =  78.78    7   3   72.05( 177)    0   1  |    0   1  |   79.02   97 |   78.71   99 |   77.84  105 |   78.75  103  CUSA
  99  Fresno State            =  78.77    7   1   68.62( 255)    0   0  |    0   1  |   78.83   99 |   78.72   98 |   78.57   97 |   79.53   97  PAC-12
 100  Army                    =  78.59    7   3   75.47( 104)    0   0  |    0   1  |   78.79  100 |   78.61  100 |   77.68  109 |   78.98  101  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 101  Marquette               =  78.37    5   7   79.31(  46)    0   2  |    0   5  |   78.41  102 |   78.46  101 |   78.08   99 |   76.46  116  BIG EAST
 102  Loyola Marymount        =  78.14    7   3   72.56( 159)    0   0  |    0   1  |   78.30  103 |   78.35  102 |   77.08  114 |   79.61   96  WCC
 103  San Francisco           =  78.14    8   1   71.12( 204)    0   0  |    0   1  |   78.42  101 |   77.58  107 |   77.96  103 |   82.18   76  WCC
 104  Xavier                  =  78.08    6   4   74.23( 129)    0   0  |    0   1  |   78.23  104 |   78.24  103 |   77.15  112 |   75.03  133  BIG EAST
 105  Massachusetts           =  77.84    4   6   78.29(  58)    0   2  |    0   2  |   77.98  105 |   77.66  106 |   77.61  110 |   75.12  130  MAC
 106  California Baptist      =  77.79    7   3   72.04( 178)    0   0  |    0   0  |   77.90  106 |   78.00  104 |   76.88  116 |   77.77  109  BIG WEST
 107  Wake Forest             =  77.49    7   4   66.40( 296)    0   0  |    0   1  |   77.55  108 |   77.13  112 |   77.88  104 |   75.35  128  ACC
 108  UC Irvine               =  77.47    5   3   69.24( 248)    0   1  |    0   1  |   77.54  109 |   77.05  113 |   77.96  102 |   76.74  113  BIG WEST
 109  Northwestern            =  77.43    6   5   75.16( 110)    0   0  |    1   1  |   77.42  110 |   77.29  110 |   77.69  108 |   76.78  112  BIG TEN
 110  Middle Tennessee        =  77.43    7   3   74.86( 116)    0   1  |    0   1  |   77.37  112 |   77.37  109 |   77.79  106 |   79.71   95  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 111  San Diego State         =  77.42    5   6   73.21( 152)    0   0  |    0   2  |   77.34  113 |   77.43  108 |   77.76  107 |   76.23  119  PAC-12
 112  Grand Canyon            =  77.40    8   3   73.28( 151)    0   0  |    1   0  |   77.62  107 |   77.22  111 |   76.81  119 |   80.86   88  MOUNTAIN WEST
 113  UC San Diego            =  77.39    5   2   72.17( 172)    0   1  |    0   1  |   77.20  114 |   77.84  105 |   77.36  111 |   78.66  104  BIG WEST
 114  Purdue                  =  77.20    7   3   68.06( 266)    0   1  |    0   1  |   77.10  117 |   76.97  114 |   78.06  100 |   81.62   84  BIG TEN
 115  Southern Indiana        =  77.01    1   7   87.97(   4)    0   2  |    0   3  |   77.15  115 |   76.62  122 |   77.11  113 |   70.46  180  OVC
 116  Monmouth                =  76.97    6   3   70.82( 209)    0   1  |    0   1  |   77.37  111 |   76.87  117 |   75.44  132 |   74.71  137  CAA
 117  Texas A&M               =  76.90    9   1   61.70( 347)    0   0  |    0   1  |   76.70  124 |   76.78  118 |   78.03  101 |   85.71   55  SEC
 118  Northern Colorado       =  76.87    4   3   80.06(  40)    0   1  |    0   2  |   76.91  119 |   76.76  119 |   76.92  115 |   77.20  111  BIG SKY
 119  DePaul                  =  76.87    9   4   69.04( 252)    0   1  |    0   3  |   76.98  118 |   76.96  115 |   76.24  125 |   76.52  115  BIG EAST
 120  UC Santa Barbara        =  76.80    6   2   65.96( 307)    0   0  |    0   1  |   77.11  116 |   76.43  125 |   76.12  126 |   75.51  124  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 121  Memphis                 =  76.75    6   3   79.06(  49)    0   1  |    1   2  |   76.85  120 |   76.92  116 |   75.99  127 |   79.41   98  AMERICAN
 122  Texas State             =  76.58   10   0   59.60( 357)    0   0  |    0   0  |   76.78  121 |   76.62  123 |   75.70  129 |   76.34  117  PAC-12
 123  Southern Miss           =  76.51    7   2   67.61( 272)    0   0  |    0   1  |   76.37  127 |   76.64  121 |   76.85  118 |   76.61  114  SUN BELT
 124  UIC                     =  76.46    8   2   71.39( 192)    0   1  |    0   2  |   76.45  125 |   76.53  124 |   76.38  124 |   79.10  100  MVC
 125  Tulsa                   =  76.39    7   2   61.80( 345)    1   0  |    1   0  |   76.13  128 |   76.72  120 |   76.87  117 |   75.15  129  AMERICAN
 126  Liberty                 =  76.36    3   5   78.10(  60)    0   0  |    0   1  |   76.76  122 |   75.83  126 |   75.62  131 |   72.09  164  CUSA
 127  Colorado State          =  76.28    7   3   62.85( 336)    0   0  |    0   0  |   76.44  126 |   75.76  129 |   76.55  122 |   76.32  118  PAC-12
 128  High Point              =  76.04    5   5   69.75( 233)    0   0  |    0   0  |   76.71  123 |   74.71  139 |   75.64  130 |   71.19  172  BIG SOUTH
 129  North Texas             =  75.97    5   2   67.11( 285)    0   1  |    0   1  |   75.84  129 |   75.83  127 |   76.80  120 |   78.23  106  AMERICAN
 130  UTSA                    =  75.88    4   5   78.57(  53)    0   2  |    0   2  |   75.80  131 |   75.77  128 |   76.40  123 |   75.46  126  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 131  Ball State              =  75.84    3   7   80.50(  36)    0   3  |    0   3  |   75.81  130 |   75.51  130 |   76.58  121 |   74.38  139  MAC
 132  Cincinnati              =  75.58    7   4   71.95( 181)    0   1  |    0   1  |   75.55  133 |   75.49  131 |   75.88  128 |   78.27  105  BIG 12
 133  Belmont                 =  75.38    3   7   82.90(  18)    0   2  |    0   5  |   75.40  136 |   75.35  133 |   75.38  133 |   74.95  135  MVC
 134  Florida Gulf Coast      =  75.38    4   5   77.76(  68)    0   2  |    0   3  |   75.60  132 |   75.32  134 |   74.55  139 |   72.19  162  ATLANTIC SUN
 135  Toledo                  =  75.37    5   4   73.81( 138)    0   2  |    0   2  |   75.46  135 |   75.47  132 |   74.81  137 |   75.11  131  MAC
 136  St. Thomas              =  75.37    4   4   74.81( 117)    0   1  |    0   1  |   75.50  134 |   75.25  136 |   75.03  136 |   72.84  151  SUMMIT
 137  SMU                     =  75.15    8   5   71.61( 189)    0   0  |    1   2  |   75.24  137 |   75.28  135 |   74.56  138 |   74.66  138  ACC
 138  Coastal Carolina        =  74.90    4   4   72.32( 165)    0   0  |    0   2  |   74.99  139 |   74.94  137 |   74.48  140 |   72.51  156  SUN BELT
 139  UCF                     =  74.90   10   3   64.61( 320)    0   0  |    0   0  |   74.82  141 |   74.91  138 |   75.23  134 |   77.20  110  BIG 12
 140  Eastern Washington      =  74.80    4   4   76.31(  85)    0   0  |    0   0  |   75.02  138 |   74.53  143 |   74.39  142 |   72.05  165  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 141  Elon                    =  74.73    4   4   75.73(  95)    0   0  |    0   2  |   74.86  140 |   74.58  141 |   74.45  141 |   71.66  167  CAA
 142  George Washington       =  74.56    5   5   72.25( 170)    0   0  |    0   1  |   74.63  142 |   74.59  140 |   74.23  143 |   72.46  157  A10
 143  UC Davis                =  74.41    4   5   74.44( 125)    0   0  |    0   0  |   74.42  145 |   74.54  142 |   74.17  144 |   72.29  160  MOUNTAIN WEST
 144  Boston College          =  74.20    7   5   71.68( 186)    0   0  |    1   2  |   74.43  144 |   73.14  150 |   75.16  135 |   74.08  140  ACC
 145  Washington State        =  74.05    3   7   81.77(  24)    0   1  |    0   3  |   74.55  143 |   73.53  146 |   72.87  152 |   69.74  189  PAC-12
 146  Jacksonville            =  74.01    2   4   80.24(  38)    0   0  |    0   2  |   74.08  146 |   74.02  144 |   73.69  146 |   72.37  158  ATLANTIC SUN
 147  Lehigh                  =  73.73    4   6   79.54(  43)    0   2  |    0   2  |   74.00  147 |   73.63  145 |   72.73  154 |   72.72  153  PATRIOT
 148  Pepperdine              =  73.44    4   5   73.43( 147)    0   0  |    0   1  |   73.48  148 |   73.43  147 |   73.27  148 |   72.36  159  WCC
 149  Furman                  =  73.42    6   4   66.40( 295)    0   0  |    0   0  |   73.41  149 |   73.09  151 |   74.07  145 |   68.83  200  SOCON
 150  Binghamton              =  73.22    7   5   75.61(  99)    0   0  |    0   0  |   73.21  150 |   73.19  149 |   73.29  147 |   76.15  120  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 151  Youngstown State        =  73.05    3   4   70.11( 222)    0   0  |    0   1  |   73.10  151 |   73.21  148 |   72.52  160 |   69.49  193  HORIZON
 152  Idaho State             =  72.96    6   4   69.74( 234)    0   0  |    0   1  |   72.96  155 |   72.96  153 |   72.96  150 |   73.19  150  BIG SKY
 153  Dayton                  =  72.94    5   4   74.19( 131)    0   0  |    0   1  |   73.01  154 |   72.91  155 |   72.74  153 |   73.90  142  A10
 154  Towson                  =  72.94    4   4   77.21(  74)    0   2  |    0   3  |   73.10  152 |   73.04  152 |   72.04  168 |   71.24  171  CAA
 155  Stony Brook             =  72.90    6   2   70.29( 220)    0   0  |    0   1  |   73.05  153 |   72.86  157 |   72.34  163 |   74.71  136  CAA
 156  UMBC                    =  72.84    5   5   67.32( 279)    0   0  |    0   0  |   72.96  156 |   72.77  158 |   72.42  162 |   68.06  210  AM. EAST
 157  Drexel                  =  72.81    5   4   72.30( 167)    0   0  |    0   1  |   72.73  157 |   72.94  154 |   72.89  151 |   72.67  155  CAA
 158  South Dakota            =  72.69    5   4   67.38( 277)    0   0  |    0   0  |   72.66  159 |   72.87  156 |   72.47  161 |   71.85  166  SUMMIT
 159  Austin Peay             =  72.65    4   3   63.32( 334)    0   0  |    0   0  |   72.65  160 |   72.63  160 |   72.69  156 |   68.73  201  UAC
 160  Boise State             =  72.59    4   5   69.82( 231)    0   0  |    0   0  |   72.54  161 |   72.42  163 |   73.12  149 |   70.52  178  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 161  VCU                     =  72.57    6   4   66.79( 290)    0   1  |    0   2  |   72.73  158 |   72.52  162 |   71.96  169 |   71.04  174  A10
 162  Howard                  =  72.52    4   7   74.52( 124)    0   0  |    0   1  |   72.52  162 |   72.62  161 |   72.34  164 |   69.10  196  MEAC
 163  Southern Utah           =  72.40    3   5   74.58( 122)    0   0  |    0   1  |   72.40  163 |   72.69  159 |   71.87  172 |   68.36  206  BIG SKY
 164  Chattanooga             =  72.24    5   3   64.81( 318)    0   0  |    0   0  |   72.20  165 |   72.06  166 |   72.73  155 |   69.02  198  SOCON
 165  Ohio                    =  72.22    3   3   74.66( 120)    0   0  |    0   1  |   72.23  164 |   72.26  164 |   72.07  166 |   73.36  149  MAC
 166  Radford                 =  72.11    5   3   74.97( 113)    0   1  |    0   2  |   72.16  166 |   72.12  165 |   71.90  171 |   75.70  123  BIG SOUTH
 167  Duquesne                =  72.00    9   1   64.91( 317)    0   1  |    0   1  |   72.12  167 |   71.38  168 |   72.62  158 |   77.93  107  A10
 168  Sacramento State        =  71.72    5   4   66.39( 297)    0   0  |    0   0  |   72.10  168 |   71.12  178 |   71.19  176 |   69.47  194  BIG WEST
 169  Central Arkansas        =  71.72    2   5   74.98( 112)    0   1  |    0   1  |   71.59  169 |   71.75  167 |   72.21  165 |   68.40  205  UAC
 170  Charleston              =  71.47    4   2   70.68( 212)    0   1  |    0   2  |   71.31  171 |   71.24  172 |   72.63  157 |   79.98   92  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 171  Troy                    =  71.39    3   5   73.64( 143)    0   1  |    0   2  |   71.24  173 |   71.38  169 |   72.04  167 |   73.71  144  SUN BELT
 172  La Salle                =  71.36    3   5   79.01(  50)    0   0  |    1   1  |   71.45  170 |   71.22  173 |   71.23  175 |   73.97  141  A10
 173  Hawai'i                 =  71.34    2   7   80.35(  37)    0   0  |    0   3  |   71.24  174 |   71.26  171 |   71.95  170 |   72.16  163  MOUNTAIN WEST
 174  New Mexico              =  71.31    2   6   75.48( 103)    0   0  |    0   2  |   71.27  172 |   71.28  170 |   71.55  173 |   70.06  186  MOUNTAIN WEST
 175  Northern Iowa           =  71.24    1   8   85.91(   8)    0   2  |    0   3  |   71.19  175 |   71.19  176 |   71.50  174 |   69.87  187  MVC
 176  New Mexico State        =  71.06    6   4   67.73( 270)    0   0  |    0   0  |   71.18  177 |   71.18  177 |   70.29  182 |   67.31  214  CUSA
 177  App State               =  71.05    5   4   74.32( 127)    0   0  |    0   1  |   71.19  176 |   71.21  174 |   70.16  184 |   73.82  143  SUN BELT
 178  East Tennessee State    =  70.92    7   3   66.08( 302)    0   1  |    0   2  |   71.03  178 |   71.10  179 |   70.10  185 |   72.27  161  SOCON
 179  Georgia Southern        =  70.88    2   6   66.09( 301)    0   0  |    0   0  |   70.51  181 |   70.83  181 |   72.60  159 |   66.39  222  SUN BELT
 180  Saint Louis             =  70.79    7   4   66.94( 286)    0   0  |    0   0  |   70.65  180 |   71.19  175 |   70.67  179 |   70.77  175  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 181  San Diego               =  70.78    6   4   69.91( 228)    0   0  |    0   1  |   70.95  179 |   70.94  180 |   69.76  189 |   70.36  181  WCC
 182  Providence              =  70.50    3   9   75.17( 109)    0   1  |    0   2  |   70.51  182 |   70.35  183 |   70.75  178 |   66.57  221  BIG EAST
 183  Vermont                 =  70.47    5   4   69.99( 224)    0   0  |    0   1  |   70.44  183 |   70.21  185 |   71.06  177 |   75.38  127  AM. EAST
 184  Bradley                 =  70.32    6   5   70.46( 216)    0   0  |    0   2  |   70.26  184 |   70.44  182 |   70.33  180 |   72.69  154  MVC
 185  Maine                   =  70.22    5   6   76.60(  81)    0   2  |    0   3  |   70.22  185 |   70.26  184 |   70.16  183 |   73.48  147  AM. EAST
 186  Eastern Kentucky        =  70.16    5   3   65.15( 315)    0   1  |    0   1  |   70.13  186 |   70.15  186 |   70.30  181 |   73.59  146  UAC
 187  Air Force               =  69.89    4   6   69.44( 241)    0   0  |    0   0  |   69.95  187 |   69.90  187 |   69.61  192 |   67.09  216  MOUNTAIN WEST
 188  Utah Valley             =  69.86    4   4   72.49( 160)    0   0  |    0   1  |   69.92  188 |   69.82  188 |   69.67  191 |   70.67  176  BIG WEST
 189  Holy Cross              =  69.77    4   5   74.94( 115)    0   0  |    0   0  |   69.81  189 |   69.68  189 |   69.78  188 |   71.59  168  PATRIOT
 190  Charlotte               =  69.52    3   6   74.15( 133)    0   0  |    0   0  |   69.40  190 |   69.49  190 |   70.08  186 |   70.13  184  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 191  Sam Houston             =  69.44    3   3   75.57( 101)    0   0  |    0   1  |   69.39  191 |   69.38  191 |   69.73  190 |   72.72  152  CUSA
 192  Navy                    =  69.35    5   5   73.37( 148)    0   1  |    0   1  |   69.34  192 |   69.35  192 |   69.42  193 |   73.64  145  PATRIOT
 193  Southern Illinois       =  69.29    7   3   63.84( 328)    0   0  |    0   1  |   69.34  193 |   69.25  193 |   69.18  194 |   69.69  190  MVC
 194  Arkansas State          =  69.15    2   8   73.31( 150)    0   1  |    0   1  |   69.01  198 |   68.96  197 |   70.07  187 |   67.84  211  SUN BELT
 195  William & Mary          =  69.10    5   2   67.19( 281)    0   0  |    0   1  |   69.08  196 |   69.18  194 |   69.05  197 |   73.39  148  CAA
 196  Pacific                 =  69.03    3   5   75.14( 111)    0   1  |    0   1  |   69.12  194 |   68.96  196 |   68.80  200 |   70.22  182  WCC
 197  Robert Morris           =  69.02    5   5   70.53( 215)    0   0  |    0   1  |   69.01  197 |   69.06  195 |   69.00  198 |   69.61  191  HORIZON
 198  Fairleigh Dickinson     =  68.78    5   6   69.52( 237)    0   4  |    0   4  |   69.12  195 |   68.20  201 |   68.39  201 |   69.75  188  NEC
 199  Old Dominion            =  68.43    3   6   73.04( 155)    0   0  |    0   2  |   68.28  199 |   68.39  198 |   69.14  195 |   70.56  177  SUN BELT
 200  Eastern Michigan        =  68.33    1   8   79.25(  47)    0   2  |    0   3  |   68.27  200 |   68.21  200 |   68.84  199 |   64.57  247  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 201  Longwood                =  68.27    3   4   73.84( 137)    0   0  |    0   0  |   68.25  202 |   68.27  199 |   68.34  202 |   70.48  179  BIG SOUTH
 202  Montana                 =  68.22    2   4   79.35(  45)    0   0  |    0   1  |   68.27  201 |   68.17  202 |   68.07  203 |   65.58  232  BIG SKY
 203  Penn State              =  68.21    1  10   80.87(  32)    0   2  |    0   3  |   68.08  203 |   68.02  204 |   69.13  196 |   68.42  204  BIG TEN
 204  North Florida           =  67.74    5   4   71.05( 205)    0   0  |    0   0  |   67.82  204 |   68.06  203 |   66.80  212 |   68.30  207  ATLANTIC SUN
 205  Western Kentucky        =  67.63    4   3   67.16( 282)    0   1  |    0   1  |   67.70  206 |   67.75  205 |   67.13  208 |   66.17  226  CUSA
 206  Florida Atlantic        =  67.44    4   6   71.55( 191)    0   1  |    0   2  |   67.61  207 |   67.45  207 |   66.71  214 |   66.70  220  AMERICAN
 207  UT Arlington            =  67.39    3   4   66.85( 289)    0   1  |    0   1  |   67.72  205 |   66.50  215 |   67.63  204 |   65.68  229  UAC
 208  East Texas A&M          =  67.15    3   5   73.48( 146)    0   1  |    0   1  |   67.24  208 |   67.24  208 |   66.57  216 |   64.88  244  SOUTHLAND
 209  UNC Wilmington          =  67.08    4   2   62.46( 338)    0   0  |    0   0  |   67.20  209 |   67.20  209 |   66.33  217 |   63.67  255  CAA
 210  Delaware                =  67.01    3   6   73.69( 140)    0   0  |    0   3  |   66.94  210 |   67.11  211 |   67.07  209 |   62.93  265  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 211  Bryant                  =  66.99    7   2   61.52( 349)    0   0  |    0   0  |   66.79  212 |   67.61  206 |   66.73  213 |   71.09  173  AM. EAST
 212  Drake                   =  66.99    3   7   73.89( 136)    0   1  |    0   2  |   66.92  211 |   67.16  210 |   66.96  210 |   65.60  230  MVC
 213  Cleveland State         =  66.78    5   4   65.52( 311)    0   0  |    0   0  |   66.63  213 |   66.76  212 |   67.46  205 |   69.02  197  HORIZON
 214  Purdue Fort Wayne       =  66.69    4   5   66.79( 291)    0   0  |    0   0  |   66.56  215 |   66.68  213 |   67.30  206 |   67.45  213  HORIZON
 215  Iona                    =  66.48    5   5   66.93( 288)    0   1  |    0   1  |   66.53  216 |   66.64  214 |   65.97  219 |   64.77  246  METRO
 216  Western Michigan        =  66.39    3   4   70.35( 217)    0   0  |    0   1  |   66.56  214 |   65.88  220 |   66.59  215 |   65.36  237  MAC
 217  Bowling Green           =  66.33    3   5   68.29( 260)    0   0  |    0   0  |   66.46  217 |   66.14  219 |   66.13  218 |   65.69  228  MAC
 218  Brown                   =  66.32    5   7   67.13( 284)    0   0  |    0   1  |   66.19  218 |   66.16  218 |   67.20  207 |   66.29  225  IVY
 219  Stephen F. Austin       =  65.85    2   5   74.69( 119)    0   0  |    0   0  |   65.87  219 |   65.25  226 |   66.85  211 |   68.16  209  SOUTHLAND
 220  UAB                     =  65.81    2   5   70.84( 208)    0   0  |    0   1  |   65.64  223 |   66.24  217 |   65.72  224 |   65.35  238  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 221  Siena                   =  65.72    7   5   63.63( 331)    0   0  |    0   1  |   65.71  220 |   65.83  221 |   65.55  227 |   66.73  219  METRO
 222  St. Bonaventure         =  65.71    6   3   64.08( 324)    0   0  |    0   0  |   65.65  222 |   65.73  222 |   65.94  220 |   68.86  199  A10
 223  Oakland                 =  65.63    4   4   75.66(  98)    0   1  |    0   2  |   65.65  221 |   65.60  224 |   65.58  226 |   69.15  195  HORIZON
 224  Nicholls                =  65.57    3   5   67.41( 275)    0   0  |    0   2  |   65.57  224 |   65.67  223 |   65.40  230 |   62.18  277  SOUTHLAND
 225  Akron                   =  65.38    3   7   78.42(  55)    0   2  |    0   3  |   65.45  225 |   65.52  225 |   64.81  235 |   63.95  252  MAC
 226  Tarleton State          =  65.13    2   4   72.29( 168)    0   2  |    0   2  |   65.13  227 |   65.21  227 |   64.96  233 |   64.85  245  UAC
 227  Florida International   =  65.09    2   5   65.82( 308)    0   0  |    0   1  |   64.99  228 |   64.96  231 |   65.78  221 |   63.38  260  CUSA
 228  Western Illinois        =  65.07    4   4   67.53( 273)    0   1  |    0   1  |   64.48  233 |   66.32  216 |   65.25  231 |   71.52  169  OVC
 229  Detroit Mercy           =  65.06    6   5   64.93( 316)    0   2  |    0   2  |   65.14  226 |   65.18  228 |   64.51  239 |   64.25  248  HORIZON
 230  NJIT                    =  64.96    8   3   61.36( 350)    0   0  |    0   0  |   64.88  230 |   64.86  233 |   65.44  228 |   70.08  185  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 231  North Alabama           =  64.87    4   4   69.01( 253)    0   1  |    0   3  |   64.92  229 |   64.97  230 |   64.51  238 |   67.83  212  UAC
 232  Lamar                   =  64.87    2   6   74.73( 118)    0   0  |    0   0  |   64.66  232 |   64.90  232 |   65.69  225 |   65.57  233  SOUTHLAND
 233  UAlbany                 =  64.65    8   2   60.73( 354)    0   0  |    0   1  |   64.46  234 |   64.50  235 |   65.76  222 |   75.06  132  AM. EAST
 234  Southern                =  64.63    0  10   96.20(   2)    0   5  |    0   7  |   64.34  236 |   65.02  229 |   65.16  232 |   65.09  243  SWAC
 235  Kansas City             =  64.61    2   8   75.68(  97)    0   1  |    0   1  |   64.76  231 |   64.49  236 |   64.21  242 |   61.58  282  SUMMIT
 236  Cal State Fullerton     =  64.48    4   3   68.26( 261)    0   0  |    0   0  |   64.30  237 |   64.22  238 |   65.73  223 |   69.60  192  BIG WEST
 237  Lindenwood              =  64.44    1   9   71.82( 183)    0   1  |    0   1  |   64.10  239 |   64.70  234 |   65.42  229 |   62.39  273  OVC
 238  Milwaukee               =  64.25    3   9   74.22( 130)    0   1  |    0   2  |   64.38  235 |   64.40  237 |   63.43  250 |   62.27  276  HORIZON
 239  Hofstra                 =  64.16    3   4   70.34( 219)    0   0  |    0   0  |   64.15  238 |   64.20  239 |   64.15  243 |   65.59  231  CAA
 240  Loyola Chicago          =  64.09    3   7   72.34( 164)    0   0  |    0   1  |   63.92  241 |   64.08  240 |   64.84  234 |   65.23  242  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 241  McNeese                 =  64.01    2   8   72.13( 176)    0   1  |    0   1  |   63.91  242 |   63.83  245 |   64.76  237 |   65.70  227  SOUTHLAND
 242  North Carolina A&T      =  63.98    1   6   76.83(  75)    0   1  |    0   1  |   64.09  240 |   63.95  242 |   63.59  247 |   62.71  270  CAA
 243  Weber State             =  63.97    3   4   63.61( 332)    0   0  |    0   0  |   63.89  243 |   63.91  243 |   64.43  240 |   62.74  269  BIG SKY
 244  Bucknell                =  63.88    3   7   66.14( 300)    0   0  |    0   0  |   63.76  244 |   63.95  241 |   64.26  241 |   59.53  301  PATRIOT
 245  East Carolina           =  63.73    3   6   70.12( 221)    0   0  |    0   1  |   63.49  247 |   63.71  246 |   64.81  236 |   66.39  223  AMERICAN
 246  Louisiana               =  63.53    5   5   66.19( 299)    0   0  |    0   0  |   63.58  246 |   63.66  248 |   63.06  262 |   63.22  262  SUN BELT
 247  UTEP                    =  63.52    5   4   64.71( 319)    0   0  |    0   0  |   63.59  245 |   63.51  250 |   63.26  252 |   65.47  235  MOUNTAIN WEST
 248  Tennessee Tech          =  63.49    4   5   68.47( 257)    0   0  |    0   1  |   63.24  249 |   63.71  247 |   64.12  244 |   67.18  215  SOCON
 249  Oral Roberts            =  63.39    1   8   87.68(   5)    0   3  |    0   4  |   63.18  251 |   63.50  251 |   64.05  246 |   63.26  261  SUMMIT
 250  Sacred Heart            =  63.36    1   8   71.59( 190)    0   1  |    0   2  |   63.46  248 |   63.15  253 |   63.31  251 |   53.76  336  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 251  Kent State              =  63.31    1   7   73.65( 142)    0   1  |    0   2  |   63.09  254 |   63.40  252 |   64.09  245 |   65.25  241  MAC
 252  Seattle U               =  63.20    4   5   66.49( 294)    0   1  |    0   1  |   63.22  250 |   63.64  249 |   62.32  269 |   60.51  289  WCC
 253  Wichita State           =  63.13    3   6   71.34( 195)    0   1  |    0   1  |   63.10  253 |   63.14  254 |   63.23  255 |   63.89  253  AMERICAN
 254  UT Rio Grande Valley    =  63.08    1   9   77.92(  64)    0   0  |    0   1  |   62.98  257 |   63.07  255 |   63.56  248 |   61.20  286  SOUTHLAND
 255  New Hampshire           =  63.05    6   4   58.86( 359)    0   0  |    0   0  |   63.13  252 |   62.82  260 |   63.15  260 |   62.17  278  AM. EAST
 256  Incarnate Word          =  63.01    3   5   73.63( 144)    0   0  |    0   0  |   63.04  255 |   62.79  261 |   63.23  256 |   66.75  218  SOUTHLAND
 257  IU Indianapolis         =  63.00    3   6   67.77( 269)    0   0  |    0   0  |   62.96  258 |   63.00  256 |   63.20  258 |   62.79  268  HORIZON
 258  Yale                    =  62.97    5   4   62.38( 339)    0   0  |    0   0  |   63.00  256 |   62.98  257 |   62.82  264 |   63.55  259  IVY
 259  Loyola Maryland         =  62.94    3   5   66.30( 298)    0   0  |    0   0  |   62.96  259 |   62.93  258 |   62.89  263 |   61.79  281  PATRIOT
 260  Cal State Northridge    =  62.92    3   4   71.70( 185)    0   0  |    0   0  |   62.86  260 |   62.90  259 |   63.21  257 |   65.28  239  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 261  Nevada                  =  62.89    1   9   72.41( 162)    0   0  |    0   0  |   62.86  261 |   62.79  262 |   63.25  254 |   60.20  296  MOUNTAIN WEST
 262  Wyoming                 =  62.37    3   6   76.47(  84)    0   0  |    0   1  |   62.23  262 |   62.27  263 |   63.15  261 |   68.64  202  MOUNTAIN WEST
 263  Stetson                 =  62.26    2   7   75.72(  96)    0   1  |    0   3  |   62.12  263 |   62.06  265 |   63.25  253 |   63.74  254  ATLANTIC SUN
 264  Hampton                 =  62.16    1   6   73.32( 149)    0   0  |    0   0  |   61.55  272 |   63.90  244 |   61.57  274 |   58.17  309  CAA
 265  UL Monroe               =  62.15    1   8   71.22( 198)    0   0  |    0   2  |   61.93  265 |   62.09  264 |   63.20  259 |   60.43  291  SUN BELT
 266  Samford                 =  62.00    2   6   77.86(  66)    0   0  |    0   2  |   61.98  264 |   61.94  268 |   62.22  270 |   63.65  256  SOCON
 267  Norfolk State           =  61.82    3   4   75.87(  92)    0   1  |    0   2  |   61.60  269 |   62.04  266 |   62.36  268 |   71.31  170  MEAC
 268  San José State          =  61.81    4   5   72.47( 161)    0   2  |    0   3  |   61.89  266 |   61.89  270 |   61.32  278 |   64.21  250  MOUNTAIN WEST
 269  Quinnipiac              =  61.81    2   7   67.47( 274)    0   0  |    0   1  |   61.56  271 |   61.90  269 |   62.72  265 |   64.14  251  METRO
 270  Central Michigan        =  61.81    2   8   82.98(  17)    0   3  |    0   4  |   61.50  273 |   61.56  273 |   63.56  249 |   70.21  183  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 271  Wofford                 =  61.74    4   5   69.45( 240)    0   0  |    0   1  |   61.56  270 |   61.64  272 |   62.67  266 |   65.43  236  SOCON
 272  Indiana State           =  61.68    6   5   62.64( 337)    0   0  |    0   0  |   61.75  267 |   61.99  267 |   60.79  282 |   63.58  258  MVC
 273  Utah State              =  61.58    2   9   77.88(  65)    0   2  |    0   3  |   61.48  274 |   61.73  271 |   61.72  273 |   61.57  283  PAC-12
 274  Northeastern            =  61.56    3   5   63.87( 327)    0   0  |    0   0  |   61.63  268 |   61.53  274 |   61.28  279 |   59.29  303  CAA
 275  Jackson State           =  61.45    1   5   76.82(  77)    0   0  |    0   1  |   61.46  276 |   61.46  275 |   61.39  276 |   59.58  300  SWAC
 276  West Georgia            =  61.38    6   2   55.13( 363)    0   0  |    0   1  |   61.24  277 |   61.04  282 |   62.57  267 |   66.96  217  UAC
 277  Northern Arizona        =  61.33    0   7   83.88(  14)    0   1  |    0   2  |   61.47  275 |   61.41  276 |   60.57  286 |   60.45  290  BIG SKY
 278  Denver                  =  61.26    2   7   74.96( 114)    0   1  |    0   2  |   61.03  280 |   61.34  277 |   62.13  271 |   61.35  284  WCC
 279  Western Carolina        =  61.14    6   2   55.86( 361)    0   0  |    0   0  |   61.22  278 |   61.32  279 |   60.45  289 |   60.27  295  SOCON
 280  Omaha                   =  61.05    4   6   70.54( 214)    0   1  |    0   1  |   61.19  279 |   61.33  278 |   59.97  291 |   60.85  288  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 281  Alabama A&M             =  60.97    2   5   79.24(  48)    0   1  |    0   3  |   60.79  283 |   60.87  285 |   61.93  272 |   65.26  240  SWAC
 282  Mercer                  =  60.92    6   2   59.06( 358)    0   0  |    0   1  |   60.73  284 |   61.10  280 |   61.37  277 |   68.42  203  SOCON
 283  Marist                  =  60.86    2   8   67.88( 268)    0   0  |    0   0  |   60.94  281 |   60.85  286 |   60.56  287 |   58.38  307  METRO
 284  Morehead State          =  60.82    0  10   71.20( 201)    0   2  |    0   2  |   60.80  282 |   60.92  284 |   60.71  285 |   55.19  329  OVC
 285  South Alabama           =  60.63    3   7   69.20( 249)    0   1  |    0   1  |   60.24  289 |   61.06  281 |   61.51  275 |   64.21  249  SUN BELT
 286  Dartmouth               =  60.55    4   4   60.86( 353)    0   0  |    0   0  |   60.66  286 |   60.68  287 |   59.83  292 |   60.30  294  IVY
 287  Canisius                =  60.54    4   6   67.36( 278)    0   0  |    0   1  |   60.72  285 |   60.53  290 |   59.79  293 |   59.94  297  METRO
 288  Little Rock             =  60.50    2   8   73.91( 135)    0   1  |    0   1  |   60.31  288 |   60.96  283 |   60.49  288 |   63.63  257  UAC
 289  Fordham                 =  60.50    5   5   59.80( 356)    0   1  |    0   1  |   60.36  287 |   60.62  289 |   60.88  281 |   62.36  274  A10
 290  Jacksonville State      =  60.22    1   5   67.16( 283)    0   0  |    0   0  |   59.90  292 |   60.68  288 |   60.75  284 |   62.59  271  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 291  SIU Edwardsville        =  60.10    3   6   69.96( 225)    0   1  |    0   1  |   60.14  291 |   60.17  291 |   59.77  294 |   63.21  263  OVC
 292  Eastern Illinois        =  60.08    2  10   77.62(  69)    0   1  |    0   2  |   60.20  290 |   59.97  292 |   59.75  295 |   58.18  308  OVC
 293  UC Riverside            =  59.99    0   7   74.11( 134)    0   0  |    0   0  |   59.79  293 |   59.82  294 |   61.20  280 |   59.17  304  BIG WEST
 294  Campbell                =  59.85    2   8   69.86( 230)    0   0  |    0   1  |   59.69  294 |   59.74  295 |   60.76  283 |   62.07  279  CAA
 295  Winthrop                =  59.73    2   7   72.14( 174)    0   0  |    0   2  |   59.69  295 |   59.87  293 |   59.68  296 |   55.89  323  BIG SOUTH
 296  UNC Greensboro          =  59.72    3   5   64.03( 325)    0   0  |    0   2  |   59.62  296 |   59.67  296 |   60.19  290 |   59.79  299  SOCON
 297  Northern Illinois       =  59.46    3   6   65.20( 314)    0   0  |    0   0  |   59.46  297 |   59.56  297 |   59.30  302 |   60.43  292  HORIZON
 298  South Carolina Upstate  =  59.19    5   3   62.16( 342)    0   0  |    0   1  |   59.30  298 |   59.22  299 |   58.67  307 |   62.88  266  BIG SOUTH
 299  Portland State          =  59.09    0  10   75.43( 105)    0   0  |    0   0  |   59.19  299 |   59.20  300 |   58.51  308 |   53.98  333  BIG SKY
 300  Bethune-Cookman         =  59.00    3   4   63.66( 330)    0   0  |    0   1  |   59.11  300 |   59.23  298 |   58.11  312 |   56.47  315  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 301  Wright State            =  58.99    1   7   69.13( 250)    0   1  |    0   1  |   58.93  302 |   58.99  301 |   59.25  304 |   57.83  312  HORIZON
 302  Cornell                 =  58.93    5   6   61.35( 351)    0   1  |    0   2  |   58.84  304 |   58.95  303 |   59.34  301 |   61.06  287  IVY
 303  Saint Mary's            =  58.93    1   9   72.79( 156)    0   0  |    0   0  |   58.82  305 |   58.91  304 |   59.43  300 |   62.33  275  WCC
 304  Cal State Bakersfield   =  58.90    1   7   73.59( 145)    0   1  |    0   2  |   58.99  301 |   58.80  306 |   58.71  306 |   56.95  314  BIG WEST
 305  Lipscomb                =  58.84    1   7   78.51(  54)    0   1  |    0   2  |   58.63  307 |   58.86  305 |   59.64  297 |   59.07  305  ATLANTIC SUN
 306  UT Martin               =  58.79    3   7   75.94(  88)    0   0  |    0   3  |   58.65  306 |   58.72  307 |   59.57  298 |   65.53  234  OVC
 307  Southeast Missouri Stat =  58.74    2  10   77.78(  67)    0   2  |    0   2  |   58.93  303 |   57.87  311 |   59.54  299 |   62.98  264  OVC
 308  Northwestern State      =  58.73    2   6   85.37(   9)    0   3  |    0   3  |   58.58  308 |   58.99  302 |   58.92  305 |   66.35  224  SOUTHLAND
 309  Grambling               =  58.40    1   9   78.59(  52)    0   1  |    0   3  |   58.50  309 |   58.23  310 |   58.30  310 |   57.88  311  SWAC
 310  Buffalo                 =  58.05    4   7   67.39( 276)    0   0  |    0   1  |   58.02  311 |   58.64  308 |   57.11  317 |   61.25  285  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 311  Kennesaw State          =  57.97    2   5   69.05( 251)    0   0  |    0   1  |   57.48  313 |   58.38  309 |   59.29  303 |   62.80  267  CUSA
 312  Rider                   =  57.91    3   5   62.27( 340)    0   0  |    0   0  |   58.10  310 |   57.37  315 |   58.13  311 |   56.45  317  METRO
 313  Mercyhurst              =  57.71    2   7   63.98( 326)    0   1  |    0   1  |   57.76  312 |   57.85  312 |   57.23  315 |   53.20  339  NEC
 314  Maryland Eastern Shore  =  57.51    1  10   82.52(  21)    0   0  |    0   4  |   57.21  315 |   57.69  313 |   58.48  309 |   62.42  272  MEAC
 315  Utah Tech               =  57.48    1   6   72.15( 173)    0   0  |    0   0  |   57.44  314 |   57.36  316 |   57.83  313 |   60.41  293  BIG SKY
 316  American University     =  57.21    1   8   69.49( 238)    0   0  |    0   1  |   57.18  316 |   57.33  317 |   57.14  316 |   53.66  337  PATRIOT
 317  Long Island University  =  57.19    2   8   68.93( 254)    0   0  |    0   0  |   57.17  317 |   57.37  314 |   56.96  319 |   55.87  324  NEC
 318  Georgia State           =  56.83    0   9   72.65( 157)    0   2  |    0   2  |   56.68  318 |   56.69  319 |   57.74  314 |   55.53  328  SUN BELT
 319  Northern Kentucky       =  56.81    1   9   78.03(  62)    0   2  |    0   3  |   56.65  319 |   57.04  318 |   57.09  318 |   61.87  280  HORIZON
 320  Coppin State            =  56.39    2   9   75.80(  94)    0   2  |    0   3  |   56.47  320 |   56.36  322 |   56.05  323 |   59.84  298  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 321  Valparaiso              =  56.33    1   9   70.74( 210)    0   1  |    0   2  |   56.35  321 |   56.52  320 |   55.90  325 |   51.67  345  MVC
 322  Texas A&M-Corpus Christ =  55.95    2   4   72.37( 163)    0   1  |    0   1  |   55.77  323 |   56.49  321 |   55.72  326 |   56.08  322  SOUTHLAND
 323  SE Louisiana            =  55.89    2   7   81.45(  26)    0   3  |    0   3  |   55.72  324 |   56.04  323 |   56.32  322 |   56.28  320  SOUTHLAND
 324  Arkansas-Pine Bluff     =  55.83    1   8   78.39(  56)    0   0  |    0   1  |   55.99  322 |   55.76  324 |   55.25  328 |   56.31  318  SWAC
 325  Alabama State           =  55.74    0   6   74.63( 121)    0   0  |    0   1  |   55.62  325 |   55.68  325 |   56.38  321 |   55.57  327  SWAC
 326  Boston University       =  55.45    2   8   62.00( 344)    0   0  |    0   0  |   55.36  326 |   55.39  327 |   55.94  324 |   54.80  332  PATRIOT
 327  New Haven               =  55.20    2   8   64.24( 322)    0   1  |    0   1  |   55.25  327 |   55.20  328 |   54.98  330 |   51.26  348  NEC
 328  Manhattan               =  54.99    2   7   62.26( 341)    0   0  |    0   0  |   54.85  329 |   55.63  326 |   54.43  332 |   56.30  319  METRO
 329  Merrimack               =  54.87    0   9   71.88( 182)    0   0  |    0   1  |   54.61  332 |   54.60  331 |   56.50  320 |   56.45  316  METRO
 330  Houston Christian       =  54.86    0   9   78.19(  59)    0   0  |    0   1  |   54.74  330 |   54.73  330 |   55.63  327 |   53.44  338  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 331  Lafayette               =  54.68    1   8   62.00( 343)    0   0  |    0   2  |   54.94  328 |   54.05  332 |   54.76  331 |   51.67  344  PATRIOT
 332  UMass Lowell            =  54.64    6   4   55.18( 362)    0   0  |    0   0  |   54.40  333 |   54.88  329 |   55.22  329 |   57.71  313  AM. EAST
 333  Tennessee State         =  54.40    3   7   71.21( 200)    0   2  |    0   3  |   54.65  331 |   53.88  333 |   54.30  334 |   58.99  306  OVC
 334  Cal Poly                =  53.65    1   5   76.78(  78)    0   2  |    0   2  |   53.76  334 |   53.62  335 |   53.22  338 |   55.86  325  BIG WEST
 335  Evansville              =  53.60    1  10   66.63( 292)    0   1  |    0   1  |   53.37  335 |   53.88  334 |   54.10  335 |   54.97  330  MVC
 336  Florida A&M             =  53.37    0   7   73.16( 154)    0   0  |    0   1  |   53.07  337 |   53.54  336 |   54.38  333 |   49.71  353  SWAC
 337  North Dakota            =  53.29    2   5   68.59( 256)    0   1  |    0   1  |   53.22  336 |   53.25  337 |   53.66  336 |   57.91  310  SUMMIT
 338  Queens University       =  52.60    2   6   64.35( 321)    0   1  |    0   2  |   52.52  338 |   53.08  338 |   52.03  341 |   54.91  331  ATLANTIC SUN
 339  Colgate                 =  52.38    2   5   61.72( 346)    0   0  |    0   0  |   52.11  340 |   52.46  340 |   53.38  337 |   56.17  321  PATRIOT
 340  Saint Peter's           =  52.30    1   8   74.15( 132)    0   0  |    0   1  |   52.26  339 |   52.50  339 |   52.08  340 |   51.81  342  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 341  Long Beach State        =  52.06    0   8   78.06(  61)    0   0  |    0   1  |   52.08  341 |   52.05  341 |   52.02  343 |   53.86  334  BIG WEST
 342  West Florida            =  51.68    1   7   66.94( 287)    0   0  |    0   0  |   51.66  342 |   51.63  342 |   51.88  344 |   51.98  341  ATLANTIC SUN
 343  Le Moyne                =  51.12    2   7   68.09( 265)    0   1  |    0   2  |   51.22  343 |   50.40  346 |   52.03  342 |   51.50  347  NEC
 344  Alcorn State            =  50.99    0   5   83.48(  16)    0   1  |    0   2  |   50.85  344 |   50.84  343 |   51.85  345 |   55.80  326  SWAC
 345  Mount St. Mary's        =  50.98    2   8   71.22( 199)    0   1  |    0   2  |   50.61  346 |   50.75  344 |   53.04  339 |   59.36  302  METRO
 346  Morgan State            =  50.77    0  11   84.33(  13)    0   3  |    0   4  |   50.83  345 |   50.43  345 |   51.17  346 |   49.41  354  MEAC
 347  Stonehill               =  50.17    1   8   69.79( 232)    0   1  |    0   1  |   50.32  347 |   49.55  348 |   50.67  347 |   53.84  335  NEC
 348  Gardner-Webb            =  50.08    0   9   65.77( 309)    0   0  |    0   2  |   49.99  348 |   50.13  347 |   50.39  348 |   48.06  357  BIG SOUTH
 349  Central Connecticut     =  49.20    3   8   65.23( 313)    0   0  |    0   0  |   49.40  349 |   48.69  350 |   49.30  349 |   51.76  343  NEC
 350  Delaware State          =  47.93    1   8   71.26( 197)    0   0  |    0   0  |   47.43  352 |   49.08  349 |   47.92  351 |   52.37  340  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 351  South Carolina State    =  47.84    3   7   60.37( 355)    0   0  |    0   0  |   47.98  350 |   47.26  353 |   48.31  350 |   49.99  352  MEAC
 352  Presbyterian            =  47.41    0   8   69.35( 245)    0   0  |    0   0  |   47.52  351 |   47.48  352 |   46.86  353 |   40.70  362  BIG SOUTH
 353  UNC Asheville           =  47.19    1   8   63.75( 329)    0   0  |    0   1  |   47.18  353 |   47.49  351 |   46.68  354 |   50.34  351  BIG SOUTH
 354  North Carolina Central  =  46.41    0  11   77.49(  70)    0   1  |    0   3  |   46.22  354 |   46.75  354 |   46.56  355 |   51.19  349  MEAC
 355  Texas Southern          =  46.16    0  11   86.20(   7)    0   3  |    0   3  |   45.84  355 |   46.47  355 |   46.94  352 |   51.62  346  SWAC
 356  Charleston Southern     =  44.24    1  11   68.43( 258)    0   0  |    0   0  |   44.00  356 |   44.75  356 |   44.32  356 |   50.40  350  BIG SOUTH
 357  Bellarmine              =  43.03    0   8   78.80(  51)    0   2  |    0   2  |   43.14  357 |   42.65  357 |   43.27  357 |   39.83  363  ATLANTIC SUN
 358  LSU New Orleans         =  41.44    0   9   73.81( 139)    0   0  |    0   1  |   40.73  360 |   42.38  358 |   42.73  358 |   45.40  358  SOUTHLAND
 359  Prairie View A&M        =  41.14    0   4   77.32(  71)    0   1  |    0   1  |   40.99  358 |   40.93  361 |   42.15  359 |   43.34  361  SWAC
 360  Chicago State           =  41.07    1   9   69.72( 235)    0   1  |    0   1  |   40.88  359 |   41.47  359 |   41.15  362 |   49.29  355  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 10
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.62]       [  3.69]       [  3.21]
 361  Niagara                 =  40.86    1   9   64.14( 323)    0   1  |    0   1  |   40.55  361 |   41.21  360 |   41.52  361 |   44.57  359  METRO
 362  Wagner                  =  39.98    0   8   70.07( 223)    0   0  |    0   2  |   39.26  362 |   40.69  362 |   41.75  360 |   48.18  356  NEC
 363  Mississippi Valley Stat =  37.81    0  10   66.04( 304)    0   0  |    0   0  |   37.05  363 |   39.25  363 |   38.40  363 |   43.66  360  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.77     16   LSU
   2  BIG TEN                     96.39     18   Michigan
   3  ACC                         89.83     18   Notre Dame
   4  BIG 12                      88.51     16   TCU
   5  BIG EAST                    84.86     11   UConn
   6  PAC-12                      75.50      9   Gonzaga
   7  IVY                         74.44      8   Columbia
   8  A10                         74.38     14   Rhode Island
   9  AMERICAN                    74.06     13   Rice
  10  WCC                         71.74     10   Santa Clara
  11  SUN BELT                    70.89     14   James Madison
  12  BIG SKY                     70.74     11   Montana State
  13  SUMMIT                      69.88      8   South Dakota State
  14  MOUNTAIN WEST               69.83     10   UNLV
  15  MVC                         69.78     11   Murray State
  16  MAC                         69.62     12   Miami (OH)
  17  CUSA                        69.10     10   Missouri State
  18  CAA                         68.44     13   Monmouth
  19  UAC                         68.37      9   Abilene Christian
  20  BIG WEST                    66.92     12   California Baptist
  21  AM. EAST                    66.78      9   Binghamton
  22  HORIZON                     66.11     12   Green Bay
  23  SOCON                       65.06      9   Furman
  24  PATRIOT                     63.80     10   Army
  25  OVC                         62.16      9   Southern Indiana
  26  ATLANTIC SUN                60.69      8   Florida Gulf Coast
  27  SOUTHLAND                   60.03     12   East Texas A&M
  28  METRO                       59.90     13   Fairfield
  29  BIG SOUTH                   58.25      9   High Point
  30  MEAC                        55.15      8   Howard
  31  SWAC                        53.79     12   Southern
  32  NEC                         52.27      9   Fairleigh Dickinson
```
