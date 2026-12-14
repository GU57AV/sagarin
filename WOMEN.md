# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-12. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 12 Saturday.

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
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
   1  LSU                     = 122.47   11   0   67.10( 285)    0   0  |    2   0  |  122.92    1 |  121.94    1 |  121.56    2 |  115.87    4  SEC
   2  Michigan                = 121.79   11   0   80.41(  40)    3   0  |    5   0  |  121.93    2 |  121.38    2 |  121.96    1 |  112.45    5  BIG TEN
   3  South Carolina          = 120.35   12   0   89.37(   3)    5   0  |    7   0  |  120.46    3 |  120.29    3 |  119.98    3 |  119.52    1  SEC
   4  Texas                   = 116.95   11   0   76.97(  77)    3   0  |    4   0  |  116.69    4 |  117.51    4 |  117.06    4 |  116.94    2  SEC
   5  UConn                   = 114.81    8   4  102.66(   1)    5   4  |    5   4  |  114.91    5 |  114.89    5 |  114.23    5 |  110.41    6  BIG EAST
   6  USC                     = 111.64    9   1   81.02(  31)    2   1  |    3   1  |  112.04    6 |  111.58    6 |  110.03    6 |  101.85   12  BIG TEN
   7  Notre Dame              = 107.32   10   0   81.59(  26)    2   0  |    3   0  |  107.51    7 |  107.42    7 |  106.31    8 |  106.84    7  ACC
   8  UCLA                    = 107.22   10   0   78.70(  54)    1   0  |    4   0  |  107.20    8 |  107.05    8 |  107.68    7 |  116.80    3  BIG TEN
   9  Kentucky                = 106.17   11   0   70.70( 209)    1   0  |    4   0  |  106.16    9 |  106.58    9 |  105.47    9 |  105.41    8  SEC
  10  Duke                    = 105.66    6   3   83.16(  17)    0   2  |    1   3  |  105.81   10 |  105.67   10 |  105.00   10 |   99.88   18  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
  11  Louisville              = 104.71   11   2   69.47( 238)    1   2  |    1   2  |  104.80   12 |  104.64   11 |  104.41   12 |  102.84   10  ACC
  12  Tennessee               = 104.69   10   3   73.18( 152)    0   2  |    0   3  |  104.90   11 |  104.24   14 |  104.63   11 |   95.58   28  SEC
  13  Iowa                    = 104.48   10   1   80.48(  38)    2   1  |    3   1  |  104.53   13 |  104.46   12 |  104.30   13 |  103.30    9  BIG TEN
  14  Oklahoma                = 104.16   10   2   74.17( 127)    1   1  |    3   2  |  104.29   15 |  104.25   13 |  103.46   14 |  100.97   15  SEC
  15  Illinois                = 104.10    9   0   71.27( 193)    0   0  |    1   0  |  104.52   14 |  103.78   16 |  102.87   16 |   96.69   25  BIG TEN
  16  TCU                     = 103.87   12   1   69.50( 236)    0   1  |    1   1  |  104.01   16 |  104.03   15 |  102.99   15 |  101.75   13  BIG 12
  17  Maryland                = 102.57    8   3   78.18(  60)    0   3  |    1   3  |  102.66   17 |  103.02   17 |  101.34   19 |   99.15   19  BIG TEN
  18  Ohio State              = 102.50    8   2   76.07(  85)    0   2  |    1   2  |  102.60   18 |  102.59   18 |  101.86   18 |  100.41   16  BIG TEN
  19  Vanderbilt              = 102.42   10   2   67.77( 268)    0   2  |    0   2  |  102.46   19 |  102.57   19 |  101.94   17 |   98.79   21  SEC
  20  Nebraska                = 101.25   10   1   64.69( 322)    0   1  |    0   1  |  101.46   20 |  101.26   20 |  100.34   20 |   97.00   24  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
  21  Michigan State          =  99.68   10   1   66.09( 303)    0   0  |    0   1  |   99.68   21 |   99.63   21 |   99.77   21 |   98.03   23  BIG TEN
  22  Baylor                  =  99.12   11   1   65.23( 310)    0   1  |    0   1  |   99.30   22 |   98.92   22 |   98.71   24 |   93.79   31  BIG 12
  23  Oklahoma State          =  98.89    9   4   75.21( 104)    0   3  |    2   3  |   98.88   23 |   98.90   23 |   98.88   22 |   89.70   43  BIG 12
  24  Minnesota               =  98.65   12   0   74.54( 116)    0   0  |    0   0  |   98.66   25 |   98.52   24 |   98.80   23 |  102.27   11  BIG TEN
  25  Washington              =  98.54   10   1   72.75( 161)    1   1  |    1   1  |   98.85   24 |   97.88   25 |   98.42   26 |   96.20   27  BIG TEN
  26  West Virginia           =  97.91   10   1   78.57(  58)    0   1  |    0   1  |   97.77   26 |   97.80   26 |   98.69   25 |  100.98   14  BIG 12
  27  Virginia Tech           =  97.72   11   0   72.15( 175)    3   0  |    3   0  |   97.73   27 |   97.69   27 |   97.76   28 |  100.24   17  ACC
  28  Ole Miss                =  97.24    9   1   65.22( 311)    0   1  |    1   1  |   97.19   28 |   96.84   28 |   98.21   27 |   98.07   22  SEC
  29  NC State                =  96.58    9   3   79.98(  42)    0   2  |    0   3  |   96.63   29 |   96.42   30 |   96.71   29 |   95.15   29  ACC
  30  North Carolina          =  96.45    9   3   79.79(  43)    0   3  |    1   3  |   96.44   30 |   96.66   29 |   96.13   31 |   98.90   20  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
  31  Alabama                 =  95.97   10   2   61.37( 349)    0   0  |    0   1  |   95.86   31 |   96.04   31 |   96.31   30 |   90.15   42  SEC
  32  Mississippi State       =  95.37    9   1   71.11( 202)    0   1  |    2   1  |   95.44   32 |   95.63   32 |   94.61   32 |   92.66   33  SEC
  33  Miami                   =  92.85   10   1   66.28( 295)    0   1  |    0   1  |   93.17   33 |   91.96   35 |   93.08   34 |   91.39   38  ACC
  34  Oregon                  =  92.67    9   3   77.21(  74)    0   1  |    2   1  |   92.63   34 |   92.39   34 |   93.36   33 |   92.11   36  BIG TEN
  35  Butler                  =  92.38   12   0   69.48( 237)    0   0  |    0   0  |   92.56   35 |   92.43   33 |   91.49   35 |   87.75   46  BIG EAST
  36  Indiana                 =  91.72   10   2   70.36( 215)    0   0  |    0   1  |   91.89   36 |   91.91   36 |   90.63   39 |   85.80   55  BIG TEN
  37  California              =  91.56   11   0   71.14( 200)    0   0  |    0   0  |   91.71   37 |   91.54   37 |   90.94   36 |   94.00   30  ACC
  38  Arizona State           =  91.33   12   0   67.20( 283)    0   0  |    0   0  |   91.43   38 |   91.34   38 |   90.87   38 |   92.26   35  BIG 12
  39  BYU                     =  90.38   11   2   71.11( 201)    0   0  |    0   1  |   90.49   39 |   90.12   41 |   90.36   40 |   85.79   56  BIG 12
  40  Clemson                 =  90.32   10   2   66.13( 301)    0   2  |    0   2  |   90.41   40 |   90.39   40 |   89.83   41 |   90.81   41  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
  41  Iowa State              =  90.03   10   2   67.93( 267)    0   2  |    0   2  |   89.90   41 |   89.89   42 |   90.89   37 |   91.98   37  BIG 12
  42  Virginia                =  89.66    8   4   73.64( 142)    0   1  |    0   2  |   89.41   42 |   90.97   39 |   88.25   46 |   83.93   65  ACC
  43  Georgia                 =  89.32    8   3   71.68( 185)    0   0  |    0   1  |   89.27   43 |   89.36   43 |   89.46   43 |   88.16   45  SEC
  44  Syracuse                =  89.27    9   1   72.11( 176)    1   0  |    2   0  |   89.21   44 |   89.20   44 |   89.61   42 |   93.24   32  ACC
  45  Columbia                =  89.03    9   3   82.54(  22)    0   3  |    0   3  |   89.00   46 |   89.17   45 |   88.90   44 |   92.37   34  IVY
  46  St. John's              =  88.88    8   3   75.21( 103)    0   2  |    0   2  |   89.09   45 |   89.12   46 |   87.50   52 |   82.75   73  BIG EAST
  47  Princeton               =  88.68   10   3   82.34(  23)    0   1  |    0   1  |   88.66   48 |   88.63   48 |   88.87   45 |   91.18   39  IVY
  48  Wisconsin               =  88.60    8   4   69.93( 221)    0   1  |    0   2  |   88.77   47 |   88.64   47 |   87.79   49 |   80.65   91  BIG TEN
  49  South Dakota State      =  88.20    5   4   86.45(   5)    0   3  |    0   3  |   88.14   49 |   88.33   49 |   88.21   47 |   87.08   50  SUMMIT
  50  Fairfield               =  87.96    7   3   80.55(  37)    0   0  |    1   1  |   87.96   50 |   87.86   50 |   88.11   48 |   86.26   53  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
  51  Colorado                =  87.86   11   0   71.79( 184)    0   0  |    2   0  |   87.87   51 |   87.86   51 |   87.79   50 |   96.22   26  BIG 12
  52  Texas Tech              =  87.30    8   2   72.08( 177)    0   0  |    0   1  |   87.33   52 |   87.15   54 |   87.41   53 |   90.94   40  BIG 12
  53  Villanova               =  87.26    7   6   84.60(   9)    0   2  |    1   4  |   87.31   53 |   87.32   52 |   86.97   54 |   87.06   51  BIG EAST
  54  Harvard                 =  86.97    8   5   81.70(  25)    0   2  |    1   3  |   87.25   54 |   86.61   57 |   86.45   55 |   85.48   57  IVY
  55  Rhode Island            =  86.88    5   5   80.70(  34)    0   0  |    0   4  |   86.91   56 |   87.05   55 |   86.40   56 |   82.22   76  A10
  56  Kansas State            =  86.82   11   3   72.56( 163)    0   1  |    0   2  |   87.00   55 |   86.01   60 |   87.59   51 |   87.11   49  BIG 12
  57  Utah                    =  86.56    8   3   69.82( 225)    0   1  |    0   2  |   86.66   57 |   86.59   58 |   86.08   58 |   82.98   71  BIG 12
  58  Rutgers                 =  86.53   11   2   67.94( 266)    0   1  |    1   2  |   86.59   58 |   86.70   56 |   85.97   59 |   84.33   64  BIG TEN
  59  Florida                 =  86.34    6   4   76.97(  76)    0   0  |    0   2  |   86.07   60 |   87.25   53 |   85.80   60 |   83.87   66  SEC
  60  Kansas                  =  86.30    8   3   75.54(  95)    0   2  |    0   3  |   86.35   59 |   86.18   59 |   86.28   57 |   87.24   48  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
  61  Green Bay               =  85.61    7   3   81.07(  30)    0   2  |    1   2  |   85.70   61 |   85.74   61 |   85.00   63 |   84.61   62  HORIZON
  62  Montana State           =  85.56    3   3   84.05(  13)    0   2  |    0   2  |   85.68   62 |   85.59   62 |   84.99   64 |   81.87   81  BIG SKY
  63  Auburn                  =  85.37    9   2   75.97(  86)    0   0  |    1   1  |   85.43   63 |   85.47   63 |   84.92   65 |   87.30   47  SEC
  64  Rice                    =  85.19   10   1   69.78( 227)    0   0  |    0   1  |   85.22   64 |   85.15   64 |   85.13   62 |   88.41   44  AMERICAN
  65  Miami (OH)              =  84.73    7   1   69.67( 232)    0   0  |    0   0  |   84.86   65 |   84.69   66 |   84.20   68 |   84.51   63  MAC
  66  Florida State           =  84.72    9   2   70.61( 211)    0   1  |    0   1  |   84.86   66 |   84.63   67 |   84.25   67 |   83.84   67  ACC
  67  Richmond                =  84.61    9   2   70.16( 218)    0   0  |    1   1  |   84.51   67 |   84.54   68 |   85.16   61 |   86.57   52  A10
  68  Idaho                   =  84.22    8   1   69.44( 240)    0   0  |    0   0  |   84.02   70 |   84.87   65 |   83.89   70 |   82.96   72  BIG SKY
  69  Louisiana Tech          =  84.21    7   3   72.06( 178)    0   0  |    0   2  |   84.22   68 |   84.23   69 |   84.15   69 |   82.74   74  SUN BELT
  70  James Madison           =  84.14    7   5   74.07( 131)    0   0  |    0   2  |   84.11   69 |   84.06   70 |   84.38   66 |   81.88   80  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
  71  UNLV                    =  83.57    4   5   82.59(  21)    0   2  |    0   4  |   83.66   71 |   83.60   71 |   83.14   74 |   80.24   92  MOUNTAIN WEST
  72  Murray State            =  83.50    6   4   72.46( 165)    0   0  |    0   2  |   83.50   72 |   83.49   72 |   83.55   72 |   78.91  100  MVC
  73  Seton Hall              =  83.48    6   7   84.25(  12)    0   2  |    1   5  |   83.48   73 |   83.39   73 |   83.65   71 |   81.87   82  BIG EAST
  74  Illinois State          =  82.98    8   2   72.35( 169)    0   0  |    0   1  |   83.07   74 |   83.06   74 |   82.48   76 |   81.58   84  MVC
  75  Georgia Tech            =  82.77    6   5   78.58(  57)    0   1  |    1   5  |   82.70   76 |   82.77   75 |   83.06   75 |   82.18   77  ACC
  76  Saint Joseph's          =  82.57    4   5   84.91(   8)    0   2  |    0   3  |   82.66   77 |   82.61   76 |   82.13   79 |   81.10   86  A10
  77  Gonzaga                 =  82.51    7   5   76.53(  80)    0   0  |    0   2  |   82.37   80 |   82.45   78 |   83.23   73 |   81.57   85  PAC-12
  78  Missouri                =  82.46    8   4   69.05( 250)    0   1  |    0   1  |   82.63   78 |   82.28   81 |   82.08   80 |   79.29   98  SEC
  79  Pennsylvania            =  82.43    7   3   75.56(  93)    0   1  |    0   2  |   82.48   79 |   82.57   77 |   81.95   81 |   83.38   69  IVY
  80  Santa Clara             =  82.33    7   2   75.15( 105)    0   0  |    0   1  |   82.31   81 |   82.39   79 |   82.34   77 |   85.83   54  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
  81  Davidson                =  82.09    4   7   80.34(  41)    0   2  |    0   5  |   82.00   83 |   82.24   82 |   82.18   78 |   74.93  133  A10
  82  Portland                =  82.04    5   3   70.99( 204)    0   0  |    0   1  |   82.22   82 |   82.07   83 |   81.23   85 |   76.02  122  WCC
  83  South Florida           =  82.02    8   3   73.20( 149)    0   0  |    0   0  |   81.99   84 |   82.38   80 |   81.47   82 |   83.01   70  AMERICAN
  84  Temple                  =  81.82    8   1   76.44(  82)    0   0  |    0   0  |   81.91   85 |   81.84   84 |   81.38   84 |   85.26   59  AMERICAN
  85  Pittsburgh              =  81.66    7   2   58.37( 360)    0   0  |    0   0  |   82.91   75 |   80.12   91 |   79.18   95 |   68.37  201  ACC
  86  Abilene Christian       =  81.62    6   1   69.75( 228)    0   1  |    0   1  |   81.77   86 |   81.78   85 |   80.65   87 |   80.70   90  UAC
  87  North Dakota State      =  81.00    3   6   81.54(  27)    0   0  |    0   2  |   80.93   88 |   80.93   88 |   81.42   83 |   77.73  106  SUMMIT
  88  Tulane                  =  80.95    8   1   61.68( 346)    0   0  |    0   1  |   81.06   87 |   81.25   87 |   79.89   93 |   79.84   94  AMERICAN
  89  Creighton               =  80.93    6   4   78.74(  53)    0   1  |    1   1  |   80.83   89 |   81.64   86 |   80.08   90 |   80.95   87  BIG EAST
  90  George Mason            =  80.72    9   4   75.58(  92)    0   1  |    0   2  |   80.75   90 |   80.71   89 |   80.65   86 |   83.71   68  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
  91  Arizona                 =  80.59    8   2   74.94( 111)    0   2  |    0   2  |   80.63   91 |   80.56   90 |   80.49   88 |   85.32   58  BIG 12
  92  Georgetown              =  80.32    6   6   74.35( 120)    0   0  |    0   3  |   80.49   92 |   79.96   93 |   80.24   89 |   75.39  128  BIG EAST
  93  Oregon State            =  79.91    5   4   77.31(  72)    0   1  |    2   1  |   79.89   94 |   79.91   94 |   80.01   91 |   79.92   93  PAC-12
  94  Arkansas                =  79.83    9   1   65.84( 304)    0   0  |    0   0  |   80.27   93 |   78.95   95 |   79.60   94 |   82.04   79  SEC
  95  Stanford                =  79.51    6   5   81.32(  29)    0   1  |    0   2  |   79.15   95 |   80.10   92 |   79.99   92 |   84.80   61  ACC
  96  Marshall                =  78.88    7   3   74.01( 133)    0   2  |    0   2  |   78.90   99 |   78.91   96 |   78.70   96 |   82.39   75  SUN BELT
  97  San Francisco           =  78.75    8   2   73.12( 154)    0   0  |    0   1  |   78.97   96 |   78.28  103 |   78.67   97 |   82.05   78  WCC
  98  Houston                 =  78.67    9   3   65.21( 312)    0   1  |    0   1  |   78.94   98 |   78.47   99 |   77.86  106 |   77.43  108  BIG 12
  99  Missouri State          =  78.66    7   4   73.08( 156)    0   1  |    0   1  |   78.94   97 |   78.48   98 |   77.73  108 |   77.05  114  CUSA
 100  Fresno State            =  78.48    8   1   69.21( 246)    0   0  |    0   0  |   78.54  101 |   78.46  100 |   78.25  100 |   80.91   88  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 101  Army                    =  78.46    7   3   75.29( 102)    0   0  |    0   1  |   78.66  100 |   78.50   97 |   77.54  110 |   78.86  101  PATRIOT
 102  Marquette               =  78.29    5   7   79.11(  49)    0   2  |    0   4  |   78.33  103 |   78.36  102 |   77.96  104 |   76.20  121  BIG EAST
 103  Loyola Marymount        =  78.22    7   3   72.65( 162)    0   0  |    0   1  |   78.38  102 |   78.40  101 |   77.16  114 |   79.53   96  WCC
 104  UC Irvine               =  78.10    6   3   67.72( 269)    0   1  |    0   1  |   78.15  104 |   77.70  106 |   78.65   98 |   77.09  112  BIG WEST
 105  Colorado State          =  77.95    8   3   63.85( 331)    0   0  |    0   0  |   77.89  106 |   77.83  105 |   78.46   99 |   77.23  110  PAC-12
 106  Xavier                  =  77.80    6   4   73.90( 137)    0   0  |    0   1  |   77.95  105 |   78.00  104 |   76.78  121 |   74.73  136  BIG EAST
 107  Northern Colorado       =  77.77    4   4   83.51(  16)    0   2  |    0   3  |   77.80  108 |   77.65  108 |   77.88  105 |   77.20  111  BIG SKY
 108  Massachusetts           =  77.73    4   6   78.05(  62)    0   2  |    0   2  |   77.86  107 |   77.55  111 |   77.50  111 |   75.13  130  MAC
 109  Middle Tennessee        =  77.69    7   3   75.13( 106)    0   1  |    0   1  |   77.65  109 |   77.55  110 |   78.10  102 |   79.73   95  CUSA
 110  San Diego State         =  77.66    6   6   72.93( 159)    0   0  |    0   1  |   77.57  110 |   77.66  107 |   78.06  103 |   77.06  113  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 111  Northwestern            =  77.44    6   5   75.12( 107)    0   0  |    1   1  |   77.44  113 |   77.33  112 |   77.66  109 |   76.71  115  BIG TEN
 112  Wake Forest             =  77.40    7   4   66.28( 296)    0   0  |    0   1  |   77.47  112 |   77.05  116 |   77.77  107 |   75.12  131  ACC
 113  Grand Canyon            =  77.34    8   3   73.19( 150)    0   0  |    1   0  |   77.55  111 |   77.16  114 |   76.80  120 |   80.84   89  MOUNTAIN WEST
 114  Toledo                  =  77.26    6   4   74.04( 132)    0   2  |    0   2  |   77.28  115 |   77.27  113 |   77.13  116 |   76.33  118  MAC
 115  Southern Indiana        =  77.23    1   7   88.00(   4)    0   2  |    0   3  |   77.38  114 |   76.83  118 |   77.32  113 |   70.47  179  OVC
 116  UC San Diego            =  77.21    5   2   71.97( 180)    0   1  |    0   1  |   77.04  118 |   77.64  109 |   77.15  115 |   78.76  102  BIG WEST
 117  Purdue                  =  77.20    7   3   68.00( 263)    0   1  |    0   1  |   77.09  117 |   76.98  117 |   78.12  101 |   81.71   83  BIG TEN
 118  UC Santa Barbara        =  76.96    6   2   66.20( 299)    0   0  |    0   1  |   77.28  116 |   76.62  123 |   76.21  126 |   75.60  126  BIG WEST
 119  Memphis                 =  76.91    6   3   79.22(  47)    0   1  |    1   2  |   77.02  119 |   77.09  115 |   76.07  127 |   79.46   97  AMERICAN
 120  Cincinnati              =  76.83    8   4   70.55( 212)    0   1  |    0   1  |   76.75  120 |   76.72  120 |   77.39  112 |   78.62  103  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 121  Southern Miss           =  76.68    7   3   69.51( 235)    0   0  |    0   1  |   76.56  123 |   76.80  119 |   77.00  118 |   75.79  123  SUN BELT
 122  DePaul                  =  76.60    9   4   68.70( 258)    0   1  |    0   2  |   76.72  121 |   76.71  121 |   75.91  128 |   76.36  117  BIG EAST
 123  UIC                     =  76.48    8   2   71.41( 190)    0   1  |    0   2  |   76.47  125 |   76.57  124 |   76.33  125 |   79.11   99  MVC
 124  Texas State             =  76.48   10   0   59.47( 356)    0   0  |    0   0  |   76.68  122 |   76.52  125 |   75.53  130 |   76.28  119  PAC-12
 125  Tulsa                   =  76.38    7   2   61.80( 344)    1   0  |    1   0  |   76.15  128 |   76.67  122 |   76.84  119 |   75.05  132  AMERICAN
 126  Texas A&M               =  76.22    9   2   63.66( 335)    0   1  |    0   2  |   76.06  129 |   76.13  127 |   77.07  117 |   85.22   60  SEC
 127  Liberty                 =  76.20    3   5   77.83(  64)    0   0  |    0   1  |   76.56  124 |   75.82  128 |   75.41  132 |   71.82  165  CUSA
 128  California Baptist      =  75.94    7   4   73.76( 140)    0   0  |    0   1  |   76.01  130 |   76.45  126 |   74.67  139 |   77.48  107  BIG WEST
 129  North Texas             =  75.90    5   2   66.99( 288)    0   1  |    0   1  |   75.77  132 |   75.76  131 |   76.73  122 |   78.32  104  AMERICAN
 130  UTSA                    =  75.88    4   5   78.59(  56)    0   2  |    0   2  |   75.81  131 |   75.78  129 |   76.37  123 |   75.66  125  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 131  Monmouth                =  75.86    7   3   69.30( 244)    0   1  |    0   1  |   76.28  127 |   75.77  130 |   74.21  144 |   75.17  129  CAA
 132  High Point              =  75.75    5   5   69.32( 242)    0   0  |    0   0  |   76.42  126 |   74.44  143 |   75.36  133 |   70.93  175  BIG SOUTH
 133  Ball State              =  75.66    3   7   80.59(  36)    0   3  |    0   3  |   75.61  134 |   75.41  133 |   76.36  124 |   74.38  139  MAC
 134  George Washington       =  75.57    6   5   70.52( 213)    0   0  |    0   1  |   75.62  133 |   75.52  132 |   75.41  131 |   72.56  156  A10
 135  Pepperdine              =  75.51    5   5   72.37( 167)    0   0  |    0   1  |   75.60  135 |   75.16  137 |   75.78  129 |   73.22  148  WCC
 136  Florida Gulf Coast      =  75.32    5   5   76.91(  78)    0   2  |    0   3  |   75.54  136 |   75.26  134 |   74.50  141 |   73.97  140  ATLANTIC SUN
 137  Belmont                 =  75.26    3   7   82.78(  19)    0   2  |    0   5  |   75.28  137 |   75.22  135 |   75.27  134 |   74.84  135  MVC
 138  SMU                     =  75.08    8   5   71.54( 188)    0   0  |    1   2  |   75.18  139 |   75.21  136 |   74.42  142 |   74.68  137  ACC
 139  Eastern Washington      =  75.08    5   4   74.26( 123)    0   0  |    0   0  |   75.26  138 |   74.87  141 |   74.68  138 |   72.23  162  BIG SKY
 140  Coastal Carolina        =  75.05    5   4   72.50( 164)    0   0  |    0   2  |   75.11  141 |   75.05  138 |   74.78  137 |   74.43  138  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 141  St. Thomas              =  75.04    4   4   74.15( 128)    0   1  |    0   1  |   75.16  140 |   74.96  139 |   74.64  140 |   72.60  155  SUMMIT
 142  UCF                     =  74.94   10   3   64.66( 323)    0   0  |    0   0  |   74.87  142 |   74.94  140 |   75.25  135 |   77.26  109  BIG 12
 143  Elon                    =  74.68    4   4   75.63(  91)    0   0  |    0   2  |   74.82  143 |   74.55  142 |   74.34  143 |   71.39  169  CAA
 144  Jacksonville            =  74.23    2   4   80.62(  35)    0   0  |    0   2  |   74.32  145 |   74.23  144 |   73.89  145 |   72.73  153  ATLANTIC SUN
 145  Washington State        =  74.09    3   8   82.68(  20)    0   1  |    0   4  |   74.54  144 |   73.66  146 |   72.96  149 |   69.74  190  PAC-12
 146  UC Davis                =  74.05    4   5   73.88( 138)    0   0  |    0   0  |   74.06  147 |   74.20  145 |   73.71  147 |   71.90  164  MOUNTAIN WEST
 147  Boston College          =  73.95    7   5   71.24( 195)    0   0  |    1   2  |   74.20  146 |   72.91  153 |   74.82  136 |   73.82  142  ACC
 148  Lehigh                  =  73.43    4   6   79.35(  44)    0   2  |    0   3  |   73.72  148 |   73.35  148 |   72.35  160 |   72.78  151  PATRIOT
 149  Youngstown State        =  73.34    3   4   70.62( 210)    0   0  |    0   0  |   73.40  149 |   73.49  147 |   72.83  153 |   69.74  189  HORIZON
 150  Stony Brook             =  73.07    6   2   70.50( 214)    0   0  |    0   1  |   73.23  150 |   73.05  149 |   72.41  159 |   74.89  134  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 151  Furman                  =  73.05    7   4   65.47( 308)    0   0  |    0   0  |   73.10  152 |   72.57  160 |   73.72  146 |   69.39  193  SOCON
 152  UMBC                    =  72.99    5   5   67.55( 272)    0   0  |    0   0  |   73.11  151 |   72.92  152 |   72.59  157 |   68.12  206  AM. EAST
 153  Binghamton              =  72.96    7   5   75.39(  99)    0   0  |    0   1  |   72.96  153 |   72.94  151 |   73.02  148 |   76.28  120  AM. EAST
 154  Idaho State             =  72.88    6   4   69.43( 241)    0   0  |    0   1  |   72.89  156 |   72.89  155 |   72.84  151 |   72.93  149  BIG SKY
 155  Dayton                  =  72.88    5   4   74.08( 130)    0   0  |    0   1  |   72.94  154 |   72.85  156 |   72.65  156 |   73.86  141  A10
 156  Drexel                  =  72.85    5   4   72.37( 168)    0   0  |    0   1  |   72.79  158 |   72.97  150 |   72.89  150 |   72.62  154  CAA
 157  South Dakota            =  72.71    5   4   67.38( 276)    0   0  |    0   0  |   72.67  160 |   72.90  154 |   72.52  158 |   71.72  166  SUMMIT
 158  Towson                  =  72.69    4   4   77.04(  75)    0   2  |    0   2  |   72.86  157 |   72.84  157 |   71.69  170 |   71.17  170  CAA
 159  Austin Peay             =  72.66    4   3   63.34( 336)    0   0  |    0   0  |   72.67  161 |   72.64  158 |   72.68  155 |   68.81  197  UAC
 160  Sacramento State        =  72.60    6   4   67.35( 277)    0   0  |    0   0  |   72.92  155 |   72.06  165 |   72.25  161 |   70.96  173  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 161  VCU                     =  72.60    6   4   66.83( 289)    0   1  |    0   2  |   72.77  159 |   72.57  159 |   71.93  166 |   71.03  172  A10
 162  Chattanooga             =  72.35    5   3   65.03( 317)    0   0  |    0   0  |   72.32  163 |   72.20  161 |   72.80  154 |   69.06  195  SOCON
 163  Duquesne                =  72.24    9   1   65.13( 315)    0   1  |    0   1  |   72.37  162 |   71.61  169 |   72.83  152 |   77.94  105  A10
 164  Radford                 =  72.14    5   3   74.94( 110)    0   1  |    0   2  |   72.20  164 |   72.14  163 |   71.90  168 |   75.73  124  BIG SOUTH
 165  Ohio                    =  72.14    3   3   74.50( 118)    0   0  |    0   1  |   72.15  165 |   72.17  162 |   72.02  164 |   73.29  147  MAC
 166  Howard                  =  71.95    4   8   73.98( 136)    0   0  |    0   1  |   71.97  166 |   72.06  166 |   71.68  171 |   68.26  203  MEAC
 167  Southern Utah           =  71.91    3   6   73.60( 144)    0   0  |    0   1  |   71.94  167 |   72.14  164 |   71.36  172 |   67.27  212  BIG SKY
 168  Boise State             =  71.80    4   6   69.81( 226)    0   0  |    0   0  |   71.80  168 |   71.61  168 |   72.17  163 |   68.75  198  PAC-12
 169  Central Arkansas        =  71.68    2   5   74.92( 112)    0   1  |    0   1  |   71.57  169 |   71.66  167 |   72.21  162 |   68.33  202  UAC
 170  New Mexico              =  71.40    2   6   75.48(  96)    0   0  |    0   1  |   71.36  171 |   71.34  171 |   71.69  169 |   70.25  182  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 171  Hawai'i                 =  71.34    2   7   80.46(  39)    0   0  |    0   3  |   71.23  172 |   71.25  172 |   71.99  165 |   72.26  161  MOUNTAIN WEST
 172  App State               =  71.23    5   5   73.99( 135)    0   0  |    0   1  |   71.37  170 |   71.36  170 |   70.35  177 |   72.33  160  SUN BELT
 173  East Tennessee State    =  71.04    7   3   66.22( 298)    0   1  |    0   2  |   71.16  173 |   71.22  173 |   70.20  178 |   72.54  157  SOCON
 174  Charleston              =  70.96    4   3   70.86( 206)    0   1  |    0   2  |   70.83  175 |   70.74  176 |   71.92  167 |   76.67  116  CAA
 175  New Mexico State        =  70.80    6   4   67.40( 275)    0   0  |    0   0  |   70.95  174 |   70.92  175 |   69.95  183 |   67.25  213  CUSA
 176  Saint Louis             =  70.58    7   4   66.65( 290)    0   0  |    0   0  |   70.44  177 |   71.02  174 |   70.36  175 |   70.72  177  A10
 177  Vermont                 =  70.41    5   4   69.87( 224)    0   0  |    0   2  |   70.38  179 |   70.14  181 |   71.08  173 |   75.43  127  AM. EAST
 178  San Diego               =  70.38    7   4   68.72( 257)    0   0  |    0   1  |   70.54  176 |   70.55  177 |   69.37  190 |   70.96  174  WCC
 179  La Salle                =  70.28    3   6   77.53(  69)    0   0  |    0   1  |   70.40  178 |   70.20  179 |   69.93  185 |   72.00  163  A10
 180  Eastern Kentucky        =  70.15    5   3   65.14( 314)    0   1  |    0   1  |   70.11  181 |   70.13  182 |   70.36  176 |   73.60  144  UAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 181  Bradley                 =  70.14    6   5   70.13( 219)    0   0  |    0   2  |   70.07  182 |   70.31  178 |   70.17  179 |   72.48  158  MVC
 182  Maine                   =  70.12    5   6   76.51(  81)    0   2  |    0   4  |   70.12  180 |   70.15  180 |   70.08  180 |   73.48  145  AM. EAST
 183  Holy Cross              =  69.87    4   5   74.97( 109)    0   0  |    0   0  |   69.90  183 |   69.79  183 |   69.88  186 |   71.58  168  PATRIOT
 184  Northern Iowa           =  69.73    1   9   84.36(  10)    0   2  |    0   4  |   69.74  184 |   69.76  184 |   69.64  188 |   68.70  199  MVC
 185  Air Force               =  69.62    4   6   69.07( 248)    0   0  |    0   0  |   69.66  185 |   69.71  185 |   69.29  191 |   66.90  217  MOUNTAIN WEST
 186  Sam Houston             =  69.60    3   3   75.94(  87)    0   0  |    0   1  |   69.56  186 |   69.48  187 |   69.96  182 |   72.75  152  CUSA
 187  Navy                    =  69.48    5   5   73.62( 143)    0   1  |    0   1  |   69.44  187 |   69.51  186 |   69.61  189 |   73.79  143  PATRIOT
 188  Troy                    =  69.46    3   6   74.31( 122)    0   1  |    0   2  |   69.40  188 |   69.37  188 |   69.86  187 |   72.42  159  SUN BELT
 189  Charlotte               =  69.39    3   6   74.01( 134)    0   0  |    0   0  |   69.28  190 |   69.36  189 |   69.93  184 |   70.02  184  AMERICAN
 190  Southern Illinois       =  69.26    7   3   63.80( 334)    0   0  |    0   1  |   69.32  189 |   69.22  191 |   69.12  195 |   69.66  192  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 191  William & Mary          =  69.18    5   2   67.32( 278)    0   0  |    0   1  |   69.17  192 |   69.25  190 |   69.11  196 |   73.30  146  CAA
 192  Robert Morris           =  69.18    5   5   70.72( 208)    0   0  |    0   1  |   69.17  193 |   69.21  192 |   69.15  194 |   69.70  191  HORIZON
 193  Providence              =  69.17    4   9   72.89( 160)    0   1  |    0   2  |   69.18  191 |   69.11  193 |   69.22  192 |   66.85  220  BIG EAST
 194  Arkansas State          =  69.03    2   8   73.18( 153)    0   1  |    0   1  |   68.88  195 |   68.81  194 |   70.07  181 |   67.90  210  SUN BELT
 195  Georgia Southern        =  68.93    2   7   65.14( 313)    0   0  |    0   0  |   68.68  196 |   68.70  195 |   70.43  174 |   64.48  248  SUN BELT
 196  Fairleigh Dickinson     =  68.69    5   6   69.23( 245)    0   4  |    0   4  |   69.03  194 |   68.09  202 |   68.35  199 |   69.85  186  NEC
 197  Old Dominion            =  68.44    3   6   73.09( 155)    0   0  |    0   2  |   68.29  199 |   68.39  196 |   69.19  193 |   70.47  178  SUN BELT
 198  Eastern Michigan        =  68.42    1   8   79.35(  45)    0   2  |    0   3  |   68.36  197 |   68.29  197 |   68.92  198 |   64.44  249  MAC
 199  Pacific                 =  68.28    3   6   74.73( 115)    0   1  |    0   1  |   68.36  198 |   68.26  198 |   68.02  202 |   69.26  194  WCC
 200  Montana                 =  68.18    2   4   79.12(  48)    0   0  |    0   1  |   68.26  200 |   68.12  201 |   67.95  203 |   65.60  230  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 201  Penn State              =  68.09    1  10   80.88(  32)    0   2  |    0   3  |   67.92  203 |   67.92  204 |   69.10  197 |   68.07  208  BIG TEN
 202  Longwood                =  68.01    3   4   73.41( 147)    0   0  |    0   0  |   68.01  202 |   67.98  203 |   68.08  201 |   70.31  180  BIG SOUTH
 203  North Florida           =  67.83    5   4   71.19( 197)    0   0  |    0   0  |   67.91  204 |   68.15  199 |   66.90  212 |   68.39  200  ATLANTIC SUN
 204  Utah Valley             =  67.82    4   5   73.84( 139)    0   0  |    0   1  |   67.82  205 |   68.14  200 |   67.21  207 |   69.78  187  BIG WEST
 205  UT Arlington            =  67.79    4   4   65.82( 305)    0   1  |    0   1  |   68.07  201 |   67.00  211 |   68.09  200 |   66.80  222  UAC
 206  Western Kentucky        =  67.67    4   3   67.24( 281)    0   1  |    0   1  |   67.75  207 |   67.79  205 |   67.13  208 |   66.25  225  CUSA
 207  Florida Atlantic        =  67.67    4   6   71.91( 183)    0   1  |    0   2  |   67.81  206 |   67.72  206 |   66.95  211 |   67.03  215  AMERICAN
 208  Iona                    =  67.58    6   5   67.25( 280)    0   1  |    0   1  |   67.61  208 |   67.69  207 |   67.28  205 |   66.82  221  METRO
 209  East Texas A&M          =  67.18    3   5   73.58( 145)    0   1  |    0   1  |   67.29  209 |   67.30  208 |   66.50  216 |   64.82  245  SOUTHLAND
 210  Delaware                =  66.99    3   6   73.66( 141)    0   0  |    0   3  |   66.93  211 |   67.10  210 |   67.03  209 |   62.98  266  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 211  UNC Wilmington          =  66.80    4   2   61.77( 345)    0   0  |    0   0  |   66.93  210 |   66.94  212 |   65.94  221 |   63.52  261  CAA
 212  Florida International   =  66.66    3   5   67.28( 279)    0   0  |    0   1  |   66.48  213 |   66.45  216 |   67.78  204 |   65.26  234  CUSA
 213  St. Bonaventure         =  66.57    7   3   64.86( 319)    0   0  |    0   0  |   66.51  212 |   66.55  214 |   66.86  213 |   69.99  185  A10
 214  Drake                   =  66.54    3   7   73.18( 151)    0   1  |    0   2  |   66.42  214 |   66.84  213 |   66.52  215 |   65.22  238  MVC
 215  Bryant                  =  66.53    7   2   60.84( 353)    0   0  |    0   0  |   66.33  215 |   67.16  209 |   66.24  219 |   70.91  176  AM. EAST
 216  Brown                   =  66.33    5   7   67.22( 282)    0   0  |    0   1  |   66.18  217 |   66.16  218 |   67.28  206 |   66.37  224  IVY
 217  Western Michigan        =  66.12    3   4   69.88( 223)    0   0  |    0   1  |   66.32  216 |   65.58  224 |   66.31  218 |   65.21  239  MAC
 218  UAB                     =  65.98    2   5   71.15( 199)    0   0  |    0   1  |   65.82  221 |   66.37  217 |   65.96  220 |   65.25  235  AMERICAN
 219  Bowling Green           =  65.96    3   5   67.58( 271)    0   0  |    0   0  |   66.02  219 |   65.89  221 |   65.82  224 |   65.24  237  MAC
 220  Wichita State           =  65.93    4   6   69.32( 243)    0   1  |    0   1  |   66.17  218 |   64.83  232 |   66.97  210 |   64.50  247  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 221  Akron                   =  65.84    3   7   78.78(  52)    0   2  |    0   3  |   65.92  220 |   65.92  219 |   65.32  232 |   64.41  250  MAC
 222  Siena                   =  65.80    7   5   63.82( 333)    0   0  |    0   1  |   65.79  222 |   65.90  220 |   65.67  225 |   66.89  218  METRO
 223  Purdue Fort Wayne       =  65.80    4   6   66.11( 302)    0   0  |    0   0  |   65.71  223 |   65.74  222 |   66.34  217 |   66.10  226  HORIZON
 224  Nicholls                =  65.55    3   5   67.41( 274)    0   0  |    0   2  |   65.55  225 |   65.66  223 |   65.35  230 |   62.22  275  SOUTHLAND
 225  Stephen F. Austin       =  65.55    2   5   74.21( 125)    0   0  |    0   0  |   65.59  224 |   64.91  230 |   66.58  214 |   68.17  205  SOUTHLAND
 226  Oakland                 =  65.47    4   4   75.48(  97)    0   1  |    0   2  |   65.50  226 |   65.46  225 |   65.33  231 |   69.04  196  HORIZON
 227  Western Illinois        =  65.25    5   4   65.01( 318)    0   1  |    0   1  |   64.64  234 |   66.48  215 |   65.57  226 |   71.62  167  OVC
 228  Tarleton State          =  65.17    2   4   72.28( 170)    0   2  |    0   2  |   65.17  227 |   65.26  226 |   65.00  236 |   64.83  244  UAC
 229  Yale                    =  65.08    6   4   62.46( 340)    0   0  |    0   0  |   65.16  228 |   64.73  234 |   65.40  228 |   64.71  246  IVY
 230  Detroit Mercy           =  65.01    6   5   64.82( 321)    0   2  |    0   2  |   65.07  229 |   65.23  228 |   64.38  243 |   64.19  254  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 231  Lamar                   =  65.01    2   6   74.86( 113)    0   0  |    0   0  |   64.79  231 |   65.05  229 |   65.86  223 |   65.70  228  SOUTHLAND
 232  NJIT                    =  64.87    8   3   61.32( 350)    0   0  |    0   0  |   64.79  232 |   64.75  233 |   65.43  227 |   70.25  181  AM. EAST
 233  North Alabama           =  64.82    4   4   68.75( 256)    0   1  |    0   3  |   64.87  230 |   64.90  231 |   64.47  241 |   67.73  211  UAC
 234  Southern                =  64.79    0  10   96.33(   2)    0   5  |    0   7  |   64.48  239 |   65.24  227 |   65.32  233 |   65.15  240  SWAC
 235  Hofstra                 =  64.67    4   4   69.04( 251)    0   0  |    0   0  |   64.65  233 |   64.66  237 |   64.77  239 |   68.04  209  CAA
 236  Weber State             =  64.60    4   4   63.83( 332)    0   0  |    0   0  |   64.49  237 |   64.58  238 |   65.13  235 |   64.15  255  BIG SKY
 237  Cal State Fullerton     =  64.55    4   3   68.33( 260)    0   0  |    0   0  |   64.34  240 |   64.33  241 |   65.86  222 |   69.76  188  BIG WEST
 238  North Carolina A&T      =  64.47    2   6   74.23( 124)    0   1  |    0   1  |   64.49  238 |   64.49  240 |   64.34  244 |   63.87  257  CAA
 239  Kansas City             =  64.46    2   9   77.82(  65)    0   2  |    0   2  |   64.63  235 |   64.30  242 |   64.03  248 |   61.64  279  SUMMIT
 240  Milwaukee               =  64.39    3   9   74.43( 119)    0   1  |    0   2  |   64.52  236 |   64.53  239 |   63.58  253 |   62.28  274  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 241  Lindenwood              =  64.36    1   9   71.59( 186)    0   1  |    0   1  |   63.99  244 |   64.68  236 |   65.39  229 |   62.18  276  OVC
 242  Cleveland State         =  64.26    5   5   63.98( 329)    0   0  |    0   0  |   64.05  241 |   64.69  235 |   64.32  246 |   66.07  227  HORIZON
 243  UAlbany                 =  64.21    8   3   61.30( 351)    0   0  |    0   1  |   64.02  242 |   64.09  246 |   65.20  234 |   72.86  150  AM. EAST
 244  Loyola Chicago          =  64.19    3   7   72.43( 166)    0   0  |    0   1  |   64.02  243 |   64.17  243 |   64.98  237 |   65.32  233  A10
 245  Bucknell                =  64.09    3   7   66.52( 293)    0   0  |    0   0  |   63.98  245 |   64.14  244 |   64.46  242 |   59.71  299  PATRIOT
 246  Oral Roberts            =  64.06    1   9   85.55(   7)    0   3  |    0   4  |   63.89  247 |   64.10  245 |   64.71  240 |   62.46  270  SUMMIT
 247  McNeese                 =  64.04    2   8   72.16( 174)    0   1  |    0   1  |   63.93  246 |   63.85  247 |   64.86  238 |   65.57  231  SOUTHLAND
 248  Tennessee Tech          =  63.50    4   5   68.51( 259)    0   0  |    0   1  |   63.26  252 |   63.71  249 |   64.15  247 |   67.00  216  SOCON
 249  Louisiana               =  63.50    5   5   66.18( 300)    0   0  |    0   0  |   63.52  248 |   63.74  248 |   62.93  262 |   63.15  263  SUN BELT
 250  Wyoming                 =  63.43    3   7   77.26(  73)    0   0  |    0   1  |   63.23  254 |   63.41  252 |   64.33  245 |   68.09  207  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 251  Nevada                  =  63.42    2   9   70.81( 207)    0   0  |    0   0  |   63.36  249 |   63.29  253 |   63.92  249 |   61.36  286  MOUNTAIN WEST
 252  Sacred Heart            =  63.25    1   8   71.40( 191)    0   1  |    0   2  |   63.30  250 |   63.23  254 |   63.10  257 |   53.56  338  METRO
 253  UT Rio Grande Valley    =  63.24    1   9   78.17(  61)    0   0  |    0   1  |   63.14  256 |   63.20  255 |   63.73  252 |   61.26  289  SOUTHLAND
 254  Seattle U               =  63.23    4   5   66.56( 291)    0   1  |    0   1  |   63.26  251 |   63.67  250 |   62.26  269 |   60.64  291  WCC
 255  New Hampshire           =  63.20    6   4   59.09( 357)    0   0  |    0   0  |   63.24  253 |   63.08  256 |   63.25  256 |   62.28  273  AM. EAST
 256  Loyola Maryland         =  63.12    3   5   66.55( 292)    0   0  |    0   0  |   63.14  255 |   63.08  257 |   63.09  258 |   61.88  278  PATRIOT
 257  Kent State              =  63.01    1   8   73.31( 148)    0   1  |    0   2  |   62.80  258 |   63.04  258 |   63.82  251 |   64.32  252  MAC
 258  Incarnate Word          =  62.86    3   5   73.41( 146)    0   0  |    0   0  |   62.91  257 |   62.63  260 |   63.05  260 |   66.61  223  SOUTHLAND
 259  Cal State Northridge    =  62.69    3   4   71.35( 192)    0   0  |    0   0  |   62.63  260 |   62.67  259 |   62.98  261 |   65.25  236  BIG WEST
 260  UTEP                    =  62.66    5   5   66.27( 297)    0   0  |    0   0  |   62.76  259 |   62.59  261 |   62.33  267 |   65.12  241  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 261  Fordham                 =  62.52    6   5   58.48( 359)    0   1  |    0   1  |   62.39  262 |   62.33  263 |   63.45  254 |   63.14  264  A10
 262  San José State          =  62.39    5   5   71.56( 187)    0   2  |    0   3  |   62.45  261 |   62.46  262 |   62.01  272 |   65.61  229  MOUNTAIN WEST
 263  Dartmouth               =  62.19    5   4   60.70( 354)    0   0  |    0   0  |   62.22  263 |   62.26  264 |   61.96  273 |   61.43  284  IVY
 264  Samford                 =  62.19    2   6   77.92(  63)    0   0  |    0   2  |   62.17  264 |   62.13  265 |   62.39  266 |   63.62  259  SOCON
 265  Stetson                 =  62.17    2   8   75.12( 108)    0   1  |    0   3  |   62.07  265 |   61.91  268 |   63.09  259 |   62.66  268  ATLANTIC SUN
 266  UL Monroe               =  62.14    1   8   71.02( 203)    0   0  |    0   2  |   61.93  266 |   61.97  267 |   63.34  255 |   60.34  294  SUN BELT
 267  Central Michigan        =  62.03    2   8   82.97(  18)    0   3  |    0   4  |   61.72  268 |   61.75  272 |   63.86  250 |   70.18  183  MAC
 268  Hampton                 =  61.92    1   6   72.95( 158)    0   0  |    0   0  |   61.31  276 |   63.64  251 |   61.32  278 |   58.05  309  CAA
 269  Norfolk State           =  61.84    3   4   75.85(  89)    0   1  |    0   2  |   61.61  270 |   62.02  266 |   62.47  265 |   71.15  171  MEAC
 270  Quinnipiac              =  61.83    2   7   67.58( 270)    0   0  |    0   1  |   61.56  272 |   61.90  269 |   62.90  263 |   64.14  256  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 271  Western Carolina        =  61.69    7   2   57.16( 361)    0   0  |    0   0  |   61.78  267 |   61.86  271 |   60.99  283 |   62.72  267  SOCON
 272  IU Indianapolis         =  61.61    3   7   69.06( 249)    0   0  |    0   0  |   61.60  271 |   61.64  274 |   61.60  276 |   62.45  271  HORIZON
 273  East Carolina           =  61.61    3   7   67.04( 287)    0   0  |    0   1  |   61.43  274 |   61.66  273 |   62.28  268 |   63.21  262  AMERICAN
 274  Indiana State           =  61.57    6   5   62.38( 341)    0   0  |    0   0  |   61.64  269 |   61.89  270 |   60.70  287 |   63.59  260  MVC
 275  West Georgia            =  61.52    6   2   55.38( 363)    0   0  |    0   1  |   61.39  275 |   61.15  280 |   62.78  264 |   66.88  219  UAC
 276  Denver                  =  61.36    2   7   75.34( 101)    0   1  |    0   1  |   61.15  279 |   61.37  277 |   62.22  270 |   61.63  280  WCC
 277  Northern Arizona        =  61.31    0   7   83.83(  14)    0   1  |    0   2  |   61.46  273 |   61.39  276 |   60.56  288 |   60.52  292  BIG SKY
 278  Utah State              =  61.24    2  10   75.73(  90)    0   2  |    0   3  |   61.17  277 |   61.39  275 |   61.28  280 |   60.09  296  PAC-12
 279  Wofford                 =  61.20    4   6   71.95( 181)    0   1  |    0   2  |   61.03  281 |   61.18  279 |   61.95  274 |   65.10  242  SOCON
 280  Marist                  =  61.06    3   8   67.11( 284)    0   0  |    0   0  |   61.11  280 |   61.01  282 |   60.92  284 |   59.77  298  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 281  Alabama A&M             =  61.02    2   5   79.32(  46)    0   1  |    0   3  |   60.84  282 |   60.86  286 |   62.10  271 |   65.09  243  SWAC
 282  Canisius                =  60.97    4   6   67.97( 264)    0   0  |    0   1  |   61.16  278 |   60.94  283 |   60.18  292 |   60.40  293  METRO
 283  South Alabama           =  60.88    3   7   69.60( 234)    0   1  |    0   1  |   60.48  286 |   61.25  278 |   61.90  275 |   64.36  251  SUN BELT
 284  Morehead State          =  60.82    0  10   71.21( 196)    0   2  |    0   2  |   60.80  283 |   60.92  284 |   60.77  285 |   55.42  327  OVC
 285  Mercer                  =  60.76    6   2   58.75( 358)    0   0  |    0   1  |   60.58  284 |   60.86  285 |   61.32  279 |   68.21  204  SOCON
 286  Little Rock             =  60.67    2   8   74.15( 129)    0   1  |    0   1  |   60.49  285 |   61.03  281 |   60.74  286 |   63.74  258  UAC
 287  Jacksonville State      =  60.41    1   5   67.45( 273)    0   0  |    0   0  |   60.08  288 |   60.82  287 |   61.07  281 |   62.48  269  CUSA
 288  Northwestern State      =  60.18    3   6   80.74(  33)    0   3  |    0   3  |   59.93  292 |   60.59  288 |   60.53  289 |   67.07  214  SOUTHLAND
 289  UC Riverside            =  60.16    0   7   74.33( 121)    0   0  |    0   0  |   59.98  291 |   59.90  291 |   61.40  277 |   59.22  302  BIG WEST
 290  Eastern Illinois        =  60.06    2  10   77.61(  68)    0   1  |    0   2  |   60.17  287 |   59.96  290 |   59.72  295 |   58.19  307  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 291  Campbell                =  60.01    2   8   69.99( 220)    0   0  |    0   1  |   59.85  293 |   59.85  293 |   61.03  282 |   62.39  272  CAA
 292  SIU Edwardsville        =  59.95    3   6   69.61( 233)    0   1  |    0   1  |   59.98  290 |   60.01  289 |   59.71  296 |   63.10  265  OVC
 293  Mercyhurst              =  59.90    3   7   64.61( 324)    0   1  |    0   1  |   60.00  289 |   59.61  297 |   60.03  293 |   56.69  316  NEC
 294  Jackson State           =  59.76    1   6   74.74( 114)    0   0  |    0   1  |   59.84  294 |   59.75  295 |   59.41  300 |   58.78  306  SWAC
 295  UNC Greensboro          =  59.69    3   5   63.88( 330)    0   0  |    0   2  |   59.60  295 |   59.64  296 |   60.19  291 |   59.59  300  SOCON
 296  Winthrop                =  59.61    2   7   72.03( 179)    0   0  |    0   2  |   59.56  296 |   59.76  294 |   59.57  299 |   56.04  321  BIG SOUTH
 297  Southeast Missouri Stat =  59.27    3  10   76.23(  84)    0   2  |    0   2  |   59.39  297 |   58.49  310 |   60.20  290 |   64.21  253  OVC
 298  Cal State Bakersfield   =  59.26    1   8   77.39(  70)    0   2  |    0   3  |   59.29  299 |   59.23  299 |   59.15  302 |   56.93  314  BIG WEST
 299  Bethune-Cookman         =  59.25    4   4   59.92( 355)    0   0  |    0   1  |   59.30  298 |   59.52  298 |   58.57  306 |   56.81  315  SWAC
 300  Cornell                 =  59.22    5   6   61.88( 343)    0   1  |    0   2  |   59.13  302 |   59.18  302 |   59.69  297 |   61.42  285  IVY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 301  Portland State          =  59.15    0  10   75.54(  94)    0   0  |    0   0  |   59.25  300 |   59.23  300 |   58.54  307 |   54.11  333  BIG SKY
 302  Wright State            =  59.13    1   7   69.02( 253)    0   1  |    0   1  |   59.08  303 |   59.10  303 |   59.38  301 |   57.54  312  HORIZON
 303  South Carolina Upstate  =  59.03    5   4   61.46( 348)    0   0  |    0   1  |   59.14  301 |   59.08  304 |   58.43  308 |   61.29  287  BIG SOUTH
 304  Lipscomb                =  58.91    1   7   78.61(  55)    0   1  |    0   2  |   58.71  306 |   58.91  307 |   59.75  294 |   59.00  304  ATLANTIC SUN
 305  Northeastern            =  58.89    3   6   63.16( 337)    0   0  |    0   0  |   58.98  304 |   59.19  301 |   57.99  312 |   57.75  311  CAA
 306  UT Martin               =  58.79    3   7   75.90(  88)    0   0  |    0   3  |   58.63  308 |   58.70  308 |   59.61  298 |   65.53  232  OVC
 307  Northern Illinois       =  58.70    3   7   65.31( 309)    0   0  |    0   0  |   58.66  307 |   58.95  306 |   58.43  309 |   59.96  297  HORIZON
 308  Grambling               =  58.64    1   9   79.05(  50)    0   1  |    0   3  |   58.71  305 |   58.51  309 |   58.59  304 |   57.87  310  SWAC
 309  Omaha                   =  58.60    4   7   70.32( 216)    0   1  |    0   1  |   58.46  309 |   59.89  292 |   56.74  320 |   60.20  295  SUMMIT
 310  Buffalo                 =  58.44    4   7   67.94( 265)    0   0  |    0   1  |   58.40  310 |   59.02  305 |   57.51  314 |   61.61  282  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 311  Saint Mary's            =  58.11    1  10   72.16( 172)    0   0  |    0   0  |   58.01  311 |   58.09  311 |   58.57  305 |   61.27  288  WCC
 312  Kennesaw State          =  57.47    2   6   68.95( 254)    0   0  |    0   1  |   57.06  318 |   57.80  312 |   58.65  303 |   61.62  281  CUSA
 313  Utah Tech               =  57.41    2   6   69.72( 229)    0   0  |    0   0  |   57.34  312 |   57.31  316 |   57.91  313 |   60.96  290  BIG SKY
 314  Georgia State           =  57.39    0  10   72.28( 171)    0   2  |    0   2  |   57.23  316 |   57.20  317 |   58.40  310 |   55.30  330  SUN BELT
 315  Maryland Eastern Shore  =  57.36    1  10   82.33(  24)    0   0  |    0   3  |   57.04  319 |   57.59  313 |   58.30  311 |   61.95  277  MEAC
 316  American University     =  57.33    1   8   69.69( 231)    0   0  |    0   1  |   57.31  314 |   57.41  315 |   57.28  315 |   53.64  336  PATRIOT
 317  Long Island University  =  57.29    2   8   69.02( 252)    0   0  |    0   0  |   57.27  315 |   57.45  314 |   57.10  316 |   55.84  324  NEC
 318  Coppin State            =  57.14    2  10   75.40(  98)    0   2  |    0   3  |   57.22  317 |   57.11  318 |   56.85  319 |   59.46  301  MEAC
 319  Rider                   =  57.08    3   6   64.82( 320)    0   0  |    0   0  |   57.32  313 |   56.52  321 |   57.08  317 |   56.34  318  METRO
 320  Northern Kentucky       =  56.63    1   9   77.72(  66)    0   2  |    0   3  |   56.46  320 |   56.85  319 |   56.95  318 |   61.59  283  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 321  Valparaiso              =  56.43    1   9   70.86( 205)    0   1  |    0   2  |   56.46  321 |   56.63  320 |   55.96  324 |   51.67  346  MVC
 322  UMass Lowell            =  55.95    6   5   56.83( 362)    0   0  |    0   0  |   55.66  324 |   56.20  323 |   56.74  321 |   57.26  313  AM. EAST
 323  SE Louisiana            =  55.89    2   7   81.44(  28)    0   3  |    0   3  |   55.73  323 |   56.07  324 |   56.26  322 |   56.19  320  SOUTHLAND
 324  Arkansas-Pine Bluff     =  55.82    1   8   78.32(  59)    0   0  |    0   1  |   55.99  322 |   55.73  326 |   55.23  328 |   56.25  319  SWAC
 325  Texas A&M-Corpus Christ =  55.74    2   4   71.94( 182)    0   1  |    0   1  |   55.58  325 |   56.26  322 |   55.48  326 |   56.02  322  SOUTHLAND
 326  Alabama State           =  55.61    0   6   74.20( 126)    0   0  |    0   1  |   55.49  326 |   55.54  327 |   56.24  323 |   55.49  326  SWAC
 327  Boston University       =  55.35    2   9   61.55( 347)    0   0  |    0   0  |   55.25  328 |   55.32  329 |   55.84  325 |   53.54  339  PATRIOT
 328  New Haven               =  55.33    2   8   64.44( 326)    0   1  |    0   1  |   55.37  327 |   55.39  328 |   55.05  329 |   51.15  350  NEC
 329  Manhattan               =  55.17    2   7   62.47( 339)    0   0  |    0   0  |   55.00  329 |   55.77  325 |   54.74  331 |   56.43  317  METRO
 330  Houston Christian       =  54.70    0  10   76.38(  83)    0   0  |    0   1  |   54.60  332 |   54.58  330 |   55.39  327 |   52.55  340  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 331  Lafayette               =  54.67    1   8   61.94( 342)    0   0  |    0   2  |   54.90  330 |   54.07  331 |   54.79  330 |   51.81  344  PATRIOT
 332  Tennessee State         =  54.44    3   7   71.26( 194)    0   2  |    0   3  |   54.69  331 |   53.88  332 |   54.38  332 |   58.84  305  OVC
 333  Evansville              =  53.51    1  10   66.47( 294)    0   1  |    0   1  |   53.26  335 |   53.75  333 |   54.11  335 |   55.04  331  MVC
 334  North Dakota            =  53.44    2   5   68.81( 255)    0   1  |    0   1  |   53.34  333 |   53.42  335 |   53.87  336 |   58.07  308  SUMMIT
 335  Florida A&M             =  53.31    0   7   73.07( 157)    0   0  |    0   1  |   53.02  337 |   53.46  334 |   54.29  334 |   49.62  353  SWAC
 336  Merrimack               =  53.21    0  10   69.89( 222)    0   0  |    0   0  |   53.02  336 |   53.03  338 |   54.37  333 |   54.63  332  METRO
 337  Cal Poly                =  53.20    1   6   75.38( 100)    0   2  |    0   2  |   53.33  334 |   53.16  337 |   52.70  338 |   55.39  328  BIG WEST
 338  Queens University       =  52.78    2   6   64.49( 325)    0   1  |    0   2  |   52.69  338 |   53.24  336 |   52.28  340 |   55.32  329  ATLANTIC SUN
 339  Saint Peter's           =  52.49    1   8   74.50( 117)    0   0  |    0   1  |   52.45  339 |   52.67  339 |   52.35  339 |   51.90  343  METRO
 340  Long Beach State        =  51.88    0   8   77.71(  67)    0   0  |    0   1  |   51.88  340 |   51.90  340 |   51.82  344 |   53.96  334  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 341  West Florida            =  51.76    1   7   67.10( 286)    0   0  |    0   0  |   51.74  341 |   51.70  341 |   51.98  343 |   52.19  342  ATLANTIC SUN
 342  Le Moyne                =  51.26    2   7   68.25( 261)    0   1  |    0   2  |   51.37  342 |   50.53  344 |   52.17  341 |   51.60  347  NEC
 343  Alcorn State            =  51.12    0   5   83.63(  15)    0   1  |    0   2  |   50.97  343 |   50.97  342 |   52.05  342 |   55.78  325  SWAC
 344  Mount St. Mary's        =  51.08    2   8   71.17( 198)    0   1  |    0   2  |   50.69  345 |   50.81  343 |   53.24  337 |   59.18  303  METRO
 345  Morgan State            =  50.68    0  11   84.29(  11)    0   3  |    0   3  |   50.74  344 |   50.33  346 |   51.09  345 |   49.40  354  MEAC
 346  Colgate                 =  50.14    2   6   62.54( 338)    0   0  |    0   0  |   49.90  347 |   50.36  345 |   50.77  346 |   55.87  323  PATRIOT
 347  Stonehill               =  50.10    1   8   69.46( 239)    0   1  |    0   1  |   50.23  346 |   49.51  348 |   50.66  347 |   53.58  337  NEC
 348  Gardner-Webb            =  49.98    0   9   65.52( 307)    0   0  |    0   2  |   49.88  348 |   50.02  347 |   50.32  348 |   48.11  357  BIG SOUTH
 349  Central Connecticut     =  49.24    3   8   65.54( 306)    0   0  |    0   0  |   49.46  349 |   48.65  351 |   49.37  349 |   51.68  345  NEC
 350  UNC Asheville           =  49.12    2   8   64.05( 327)    0   0  |    0   1  |   49.02  350 |   49.34  349 |   49.12  350 |   53.94  335  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 351  Delaware State          =  48.13    1   8   71.47( 189)    0   0  |    0   0  |   47.62  351 |   49.24  350 |   48.27  351 |   52.49  341  MEAC
 352  Presbyterian            =  47.34    0   8   69.21( 247)    0   0  |    0   0  |   47.45  352 |   47.40  352 |   46.74  354 |   40.87  362  BIG SOUTH
 353  South Carolina State    =  47.15    4   8   60.86( 352)    0   0  |    0   1  |   47.25  353 |   46.64  354 |   47.65  352 |   51.24  349  MEAC
 354  North Carolina Central  =  46.38    0  11   77.36(  71)    0   1  |    0   3  |   46.19  354 |   46.67  353 |   46.65  355 |   51.09  351  MEAC
 355  Texas Southern          =  46.06    0  11   86.16(   6)    0   3  |    0   3  |   45.76  355 |   46.34  355 |   46.85  353 |   51.51  348  SWAC
 356  Charleston Southern     =  43.98    1  11   68.12( 262)    0   0  |    0   0  |   43.78  356 |   44.33  356 |   44.21  356 |   50.48  352  BIG SOUTH
 357  Bellarmine              =  43.10    0   8   79.01(  51)    0   2  |    0   2  |   43.19  357 |   42.75  357 |   43.34  357 |   39.83  363  ATLANTIC SUN
 358  Niagara                 =  41.59    1   9   65.07( 316)    0   1  |    0   1  |   41.30  358 |   41.85  359 |   42.35  358 |   44.93  358  METRO
 359  LSU New Orleans         =  41.18    0  10   72.16( 173)    0   0  |    0   1  |   40.54  361 |   42.04  358 |   42.32  359 |   44.85  359  SOUTHLAND
 360  Chicago State           =  41.10    1   9   69.71( 230)    0   1  |    0   1  |   40.89  359 |   41.48  360 |   41.26  362 |   49.16  355  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.62]                                               [  3.60]       [  3.61]       [  3.70]       [  3.03]
 361  Prairie View A&M        =  41.02    0   4   76.80(  79)    0   1  |    0   1  |   40.87  360 |   40.80  361 |   42.08  360 |   43.47  360  SWAC
 362  Wagner                  =  40.06    0   8   70.27( 217)    0   0  |    0   2  |   39.31  362 |   40.74  362 |   41.98  361 |   48.34  356  NEC
 363  Mississippi Valley Stat =  37.92    0  11   64.02( 328)    0   0  |    0   0  |   37.21  363 |   39.18  363 |   38.62  363 |   41.98  361  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.83     16   LSU
   2  BIG TEN                     96.37     18   Michigan
   3  ACC                         89.84     18   Notre Dame
   4  BIG 12                      88.59     16   TCU
   5  BIG EAST                    84.54     11   UConn
   6  PAC-12                      75.57      9   Gonzaga
   7  IVY                         74.99      8   Columbia
   8  A10                         74.59     14   Rhode Island
   9  AMERICAN                    74.28     13   Rice
  10  WCC                         71.82     10   Santa Clara
  11  BIG SKY                     70.73     11   Montana State
  12  SUN BELT                    70.71     14   Louisiana Tech
  13  MOUNTAIN WEST               69.92     10   UNLV
  14  MAC                         69.78     12   Miami (OH)
  15  SUMMIT                      69.69      8   South Dakota State
  16  MVC                         69.58     11   Murray State
  17  CUSA                        69.21     10   Missouri State
  18  UAC                         68.45      9   Abilene Christian
  19  CAA                         68.16     13   Monmouth
  20  AM. EAST                    66.80      9   UMBC
  21  BIG WEST                    66.70     12   UC Irvine
  22  HORIZON                     65.76     12   Green Bay
  23  SOCON                       65.05      9   Furman
  24  PATRIOT                     63.59     10   Army
  25  OVC                         62.24      9   Southern Indiana
  26  ATLANTIC SUN                60.76      8   Florida Gulf Coast
  27  SOUTHLAND                   60.09     12   East Texas A&M
  28  METRO                       59.93     13   Fairfield
  29  BIG SOUTH                   58.33      9   High Point
  30  MEAC                        55.08      8   Howard
  31  SWAC                        53.69     12   Southern
  32  NEC                         52.55      9   Fairleigh Dickinson
```
