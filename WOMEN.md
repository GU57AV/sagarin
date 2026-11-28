# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-11-27. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 November 27 Friday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.88 = 8.9 points. The chance of winning is about
NORMDIST(margin / 11.8): favoured by 8.9, the home team wins 77% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
   1  LSU                     = 122.32    8   0   62.75( 339)    0   0  |    1   0  |  122.81    1 |  121.72    1 |  121.33    1 |  114.55    4  SEC
   2  South Carolina          = 119.01    7   0   97.87(   4)    4   0  |    5   0  |  119.27    2 |  118.62    2 |  118.60    2 |  118.75    1  SEC
   3  Michigan                = 114.58    7   0   75.44( 118)    1   0  |    3   0  |  114.65    3 |  114.68    4 |  114.11    4 |  109.95    6  BIG TEN
   4  UConn                   = 114.56    4   3  102.13(   1)    2   3  |    2   3  |  114.50    4 |  114.77    3 |  114.43    3 |  110.97    5  BIG EAST
   5  Texas                   = 113.49    7   0   74.12( 152)    1   0  |    2   0  |  113.31    5 |  114.01    5 |  113.30    5 |  115.43    3  SEC
   6  UCLA                    = 109.49    7   0   78.46(  73)    1   0  |    2   0  |  109.43    6 |  109.44    6 |  109.87    6 |  116.59    2  BIG TEN
   7  USC                     = 108.51    6   1   78.04(  81)    1   1  |    1   1  |  109.00    7 |  108.15    8 |  107.09    9 |   98.12   20  BIG TEN
   8  Duke                    = 108.45    6   0   73.18( 172)    0   0  |    1   0  |  108.52    8 |  108.27    7 |  108.46    7 |  104.47    9  ACC
   9  Oklahoma                = 107.68    8   0   64.82( 313)    1   0  |    2   0  |  107.70    9 |  107.76    9 |  107.48    8 |  105.40    7  SEC
  10  Kentucky                = 106.41    7   0   65.68( 297)    0   0  |    1   0  |  106.40   10 |  106.57   10 |  106.17   10 |  102.50   10  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
  11  Maryland                = 105.70    5   1   74.57( 143)    0   1  |    1   1  |  105.80   11 |  105.73   11 |  105.18   11 |  100.61   14  BIG TEN
  12  Notre Dame              = 105.25    7   0   73.91( 156)    0   0  |    2   0  |  105.59   12 |  104.90   12 |  104.43   12 |  101.39   13  ACC
  13  Illinois                = 104.54    5   0   66.64( 282)    0   0  |    0   0  |  104.94   13 |  103.92   14 |  103.99   14 |   95.36   27  BIG TEN
  14  TCU                     = 104.49    9   0   62.65( 340)    0   0  |    0   0  |  104.54   14 |  104.54   13 |  104.19   13 |  100.42   15  BIG 12
  15  Nebraska                = 103.41    7   0   65.23( 304)    0   0  |    0   0  |  103.69   15 |  102.99   16 |  102.98   15 |   97.46   22  BIG TEN
  16  Vanderbilt              = 103.40    7   1   66.52( 285)    0   1  |    0   1  |  103.48   16 |  103.54   15 |  102.75   17 |  100.07   17  SEC
  17  Louisville              = 103.15    9   0   64.90( 311)    1   0  |    1   0  |  103.36   17 |  102.79   17 |  102.89   16 |  104.84    8  ACC
  18  Iowa                    = 102.54    7   1   77.22(  90)    1   1  |    1   1  |  102.58   18 |  102.49   18 |  102.48   18 |  101.78   12  BIG TEN
  19  Ohio State              = 101.10    5   2   76.73(  99)    0   2  |    1   2  |  101.17   20 |  101.23   19 |  100.55   19 |   99.25   18  BIG TEN
  20  Tennessee               = 101.08    7   1   70.41( 219)    0   1  |    0   1  |  101.20   19 |  101.17   20 |  100.35   20 |   96.56   24  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
  21  Minnesota               =  99.84    8   0   77.06(  91)    0   0  |    1   0  |   99.80   22 |   99.79   21 |  100.09   21 |  101.91   11  BIG TEN
  22  Baylor                  =  99.77    7   1   62.90( 337)    0   1  |    0   1  |  100.01   21 |   99.42   23 |   99.42   24 |   91.38   35  BIG 12
  23  North Carolina          =  99.37    6   2   86.36(  16)    0   2  |    2   2  |   99.18   23 |   99.76   22 |   99.46   23 |  100.20   16  ACC
  24  Washington              =  98.94    7   0   69.26( 238)    0   0  |    1   0  |   99.16   24 |   98.05   25 |   99.65   22 |   97.64   21  BIG TEN
  25  Michigan State          =  98.42    6   1   66.73( 281)    0   0  |    1   1  |   98.46   25 |   98.40   24 |   98.25   25 |   97.23   23  BIG TEN
  26  Oklahoma State          =  96.56    7   2   69.31( 235)    0   1  |    2   1  |   96.50   26 |   96.77   26 |   96.46   26 |   89.46   45  BIG 12
  27  NC State                =  95.89    7   1   75.16( 126)    0   1  |    0   1  |   95.89   28 |   95.73   29 |   96.21   27 |   96.15   25  ACC
  28  Mississippi State       =  95.85    7   0   67.92( 265)    0   0  |    1   0  |   95.92   27 |   96.00   27 |   95.29   31 |   92.81   32  SEC
  29  Alabama                 =  95.52    8   2   61.06( 344)    0   1  |    0   1  |   95.38   29 |   95.81   28 |   95.58   29 |   89.46   44  SEC
  30  West Virginia           =  95.33    6   1   81.55(  37)    0   1  |    1   1  |   95.30   30 |   95.24   30 |   95.66   28 |   99.22   19  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
  31  Ole Miss                =  95.15    5   1   65.35( 303)    0   1  |    0   1  |   95.09   31 |   95.17   31 |   95.35   30 |   96.11   26  SEC
  32  Virginia Tech           =  94.28    7   0   69.29( 236)    1   0  |    1   0  |   94.31   32 |   94.30   32 |   94.10   32 |   94.86   29  ACC
  33  Virginia                =  93.51    7   1   73.34( 166)    0   1  |    0   1  |   93.62   33 |   93.63   33 |   92.80   33 |   92.71   33  ACC
  34  Indiana                 =  92.28    7   1   69.12( 239)    0   0  |    0   1  |   92.48   34 |   92.34   34 |   91.32   35 |   86.60   48  BIG TEN
  35  Butler                  =  91.47    9   0   64.94( 310)    0   0  |    0   0  |   91.61   35 |   91.27   37 |   91.25   36 |   84.29   62  BIG EAST
  36  Clemson                 =  91.45    8   1   64.61( 317)    0   1  |    0   1  |   91.49   37 |   91.39   36 |   91.37   34 |   90.69   38  ACC
  37  California              =  91.34    8   0   70.60( 216)    0   0  |    0   0  |   91.50   36 |   91.42   35 |   90.54   39 |   91.77   34  ACC
  38  Oregon                  =  90.70    7   2   75.35( 121)    0   0  |    0   1  |   90.70   38 |   90.63   38 |   90.82   37 |   90.98   36  BIG TEN
  39  Colorado                =  90.52    7   0   77.24(  89)    0   0  |    2   0  |   90.50   39 |   90.51   39 |   90.60   38 |   95.36   28  BIG 12
  40  Columbia                =  90.22    4   3   91.61(   7)    0   3  |    0   3  |   90.23   41 |   90.33   40 |   89.98   41 |   90.89   37  IVY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
  41  Georgia                 =  90.20    7   2   67.90( 266)    0   0  |    0   1  |   90.16   42 |   90.31   41 |   90.11   40 |   89.53   42  SEC
  42  Arizona State           =  90.15    7   0   67.11( 276)    0   0  |    0   0  |   90.26   40 |   90.24   42 |   89.53   42 |   90.25   40  BIG 12
  43  St. John's              =  88.94    4   3   77.81(  87)    0   1  |    0   2  |   89.15   43 |   89.01   43 |   87.87   51 |   79.37   94  BIG EAST
  44  Miami                   =  88.68    7   1   63.97( 325)    0   1  |    0   1  |   88.70   44 |   88.74   44 |   88.52   45 |   89.03   46  ACC
  45  Florida                 =  88.49    5   3   76.35( 103)    0   0  |    0   1  |   88.46   46 |   88.43   46 |   88.71   44 |   84.76   59  SEC
  46  South Dakota State      =  88.45    4   3   81.89(  31)    0   1  |    0   2  |   88.35   48 |   88.48   45 |   88.81   43 |   85.36   55  SUMMIT
  47  Villanova               =  88.36    3   4   84.60(  24)    0   2  |    0   2  |   88.36   47 |   88.36   47 |   88.38   47 |   85.48   54  BIG EAST
  48  Harvard                 =  88.33    6   3   79.66(  59)    0   2  |    0   2  |   88.53   45 |   87.89   50 |   88.31   48 |   86.23   50  IVY
  49  Texas Tech              =  88.07    7   1   72.79( 182)    0   1  |    0   1  |   88.14   49 |   87.99   49 |   87.92   50 |   93.63   30  BIG 12
  50  BYU                     =  88.05    8   1   68.16( 260)    0   0  |    0   0  |   88.05   50 |   88.09   48 |   87.97   49 |   86.58   49  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
  51  Iowa State              =  87.74    8   0   65.01( 307)    0   0  |    0   0  |   87.64   52 |   87.61   52 |   88.41   46 |   93.47   31  BIG 12
  52  Rhode Island            =  87.68    4   3   80.30(  49)    0   0  |    0   3  |   87.68   51 |   87.80   51 |   87.46   52 |   83.84   67  A10
  53  Princeton               =  87.38    7   2   81.59(  36)    0   1  |    1   1  |   87.39   53 |   87.39   53 |   87.34   54 |   90.44   39  IVY
  54  Utah                    =  87.34    6   2   71.30( 202)    0   1  |    0   2  |   87.32   54 |   87.36   54 |   87.39   53 |   84.93   57  BIG 12
  55  Syracuse                =  86.80    7   1   67.77( 271)    0   0  |    0   1  |   86.73   57 |   86.75   56 |   87.16   55 |   89.98   41  ACC
  56  Wisconsin               =  86.79    6   3   69.81( 222)    0   0  |    0   0  |   86.92   56 |   86.87   55 |   86.07   57 |   80.39   86  BIG TEN
  57  Kansas                  =  86.55    5   3   78.55(  71)    0   2  |    0   3  |   86.63   58 |   86.32   57 |   86.66   56 |   85.92   53  BIG 12
  58  Pittsburgh              =  85.90    6   0   52.82( 363)    0   0  |    0   0  |   87.02   55 |   84.02   64 |   84.63   60 |   69.89  189  ACC
  59  Fairfield               =  85.37    5   3   81.69(  32)    0   0  |    1   2  |   85.37   59 |   85.36   58 |   85.37   59 |   84.80   58  METRO
  60  James Madison           =  85.14    4   5   76.88(  97)    0   0  |    0   2  |   85.14   60 |   85.01   59 |   85.38   58 |   81.20   82  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
  61  Kansas State            =  84.37    6   2   73.23( 169)    0   1  |    0   2  |   84.35   62 |   84.27   62 |   84.62   61 |   87.18   47  BIG 12
  62  Rutgers                 =  84.36    8   1   64.61( 318)    0   0  |    0   1  |   84.39   61 |   84.52   60 |   83.89   64 |   82.15   75  BIG TEN
  63  Louisiana Tech          =  84.29    5   2   70.91( 210)    0   0  |    0   2  |   84.26   63 |   84.47   61 |   84.06   63 |   83.10   69  SUN BELT
  64  Florida State           =  84.08    7   1   65.86( 294)    0   0  |    1   0  |   84.14   65 |   84.04   63 |   83.88   65 |   82.72   70  ACC
  65  Miami (OH)              =  84.05    6   1   72.01( 197)    0   0  |    0   0  |   84.17   64 |   83.91   65 |   83.76   66 |   83.89   66  MAC
  66  Richmond                =  83.91    6   2   73.68( 163)    0   0  |    1   0  |   83.83   66 |   83.83   67 |   84.39   62 |   86.12   51  A10
  67  Auburn                  =  83.74    7   2   73.69( 162)    0   0  |    0   1  |   83.78   67 |   83.84   66 |   83.36   68 |   85.10   56  SEC
  68  Rice                    =  83.71    8   0   66.77( 279)    0   0  |    0   0  |   83.72   68 |   83.78   68 |   83.53   67 |   89.49   43  AMERICAN
  69  Missouri                =  83.10    6   2   65.51( 300)    0   0  |    0   0  |   83.19   69 |   83.09   70 |   82.75   71 |   79.26   96  SEC
  70  Montana State           =  83.08    1   3   90.74(   9)    0   2  |    0   2  |   83.11   70 |   83.12   69 |   82.85   70 |   79.75   92  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
  71  South Florida           =  82.80    5   3   77.97(  83)    0   0  |    1   1  |   82.85   72 |   82.80   73 |   82.64   72 |   82.63   73  AMERICAN
  72  Georgia Tech            =  82.78    5   3   74.14( 151)    0   1  |    1   2  |   82.72   73 |   82.77   74 |   83.07   69 |   84.09   63  ACC
  73  Green Bay               =  82.76    3   3   86.28(  17)    0   2  |    0   2  |   82.86   71 |   82.93   71 |   82.00   76 |   81.27   81  HORIZON
  74  Pennsylvania            =  82.71    6   1   73.79( 160)    0   1  |    0   1  |   82.71   74 |   82.82   72 |   82.52   73 |   84.55   61  IVY
  75  Davidson                =  82.37    3   5   77.91(  86)    0   1  |    0   4  |   82.36   75 |   82.44   75 |   82.26   74 |   75.44  126  A10
  76  Illinois State          =  82.32    7   0   69.67( 229)    0   0  |    1   0  |   82.33   77 |   82.38   77 |   82.16   75 |   84.56   60  MVC
  77  Tulane                  =  82.08    5   1   57.92( 356)    0   0  |    0   1  |   82.06   79 |   82.40   76 |   81.58   79 |   76.22  116  AMERICAN
  78  Abilene Christian       =  82.00    5   1   68.15( 261)    0   1  |    0   1  |   82.09   78 |   82.05   78 |   81.53   80 |   79.22   97  UAC
  79  Arkansas                =  81.88    7   0   62.89( 338)    0   0  |    0   0  |   82.34   76 |   80.85   86 |   81.83   77 |   84.02   65  SEC
  80  Seton Hall              =  81.45    4   4   78.43(  74)    0   1  |    0   2  |   81.40   80 |   81.42   80 |   81.71   78 |   80.76   85  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
  81  UNLV                    =  81.26    3   4   81.39(  40)    0   1  |    0   3  |   81.34   81 |   81.26   82 |   80.88   82 |   79.21   98  MOUNTAIN WEST
  82  Loyola Marymount        =  81.17    6   1   68.40( 256)    0   0  |    0   0  |   81.23   82 |   81.32   81 |   80.61   87 |   80.82   84  WCC
  83  Saint Joseph's          =  80.95    3   2   79.88(  57)    0   1  |    0   1  |   81.00   83 |   80.89   85 |   80.81   83 |   81.48   77  A10
  84  George Mason            =  80.94    5   4   77.25(  88)    0   1  |    0   1  |   80.97   84 |   80.95   83 |   80.78   84 |   81.27   80  A10
  85  Creighton               =  80.92    4   3   79.92(  56)    0   1  |    1   1  |   80.83   86 |   81.61   79 |   79.98   92 |   80.83   83  BIG EAST
  86  Santa Clara             =  80.87    5   2   73.13( 173)    0   0  |    0   1  |   80.90   85 |   80.92   84 |   80.62   86 |   82.26   74  WCC
  87  UC Irvine               =  80.67    3   2   73.30( 167)    0   1  |    0   1  |   80.75   87 |   80.25   91 |   81.15   81 |   78.29  103  BIG WEST
  88  Murray State            =  80.57    3   4   79.29(  63)    0   0  |    0   1  |   80.64   89 |   80.53   89 |   80.38   88 |   78.04  105  MVC
  89  California Baptist      =  80.54    5   1   72.10( 195)    0   0  |    0   0  |   80.66   88 |   80.71   88 |   79.69   95 |   80.03   87  BIG WEST
  90  Houston                 =  80.46    8   0   58.92( 351)    0   0  |    0   0  |   80.55   90 |   80.08   93 |   80.77   85 |   79.12   99  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
  91  Marquette               =  80.38    5   3   75.85( 112)    0   2  |    0   2  |   80.37   91 |   80.47   90 |   80.22   90 |   82.64   72  BIG EAST
  92  Idaho                   =  80.36    3   1   78.11(  79)    0   0  |    0   0  |   80.18   93 |   80.83   87 |   80.28   89 |   81.46   78  BIG SKY
  93  Temple                  =  80.24    5   1   75.21( 124)    0   0  |    0   0  |   80.32   92 |   80.16   92 |   80.03   91 |   81.63   76  AMERICAN
  94  Marshall                =  80.01    4   2   77.91(  85)    0   2  |    0   2  |   80.07   94 |   80.00   94 |   79.79   94 |   82.65   71  SUN BELT
  95  Army                    =  79.91    4   2   76.98(  93)    0   1  |    0   1  |   80.01   96 |   79.99   95 |   79.32   98 |   78.35  102  PATRIOT
  96  Georgetown              =  79.77    4   4   71.49( 201)    0   0  |    0   2  |   80.02   95 |   79.09  101 |   79.94   93 |   75.64  125  BIG EAST
  97  Massachusetts           =  79.60    3   3   75.25( 123)    0   0  |    0   1  |   79.66   98 |   79.55   97 |   79.45   97 |   75.75  120  MAC
  98  Oregon State            =  79.56    3   4   76.96(  95)    0   1  |    0   1  |   79.56   99 |   79.59   96 |   79.50   96 |   77.53  111  PAC-12
  99  Missouri State          =  79.51    6   2   70.85( 212)    0   1  |    0   1  |   79.74   97 |   79.50   98 |   78.55  102 |   79.80   91  CUSA
 100  Portland                =  79.25    3   2   77.03(  92)    0   0  |    0   1  |   79.30  100 |   79.32   99 |   78.90  100 |   77.76  109  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 101  Monmouth                =  78.80    4   2   70.89( 211)    0   1  |    0   1  |   79.02  102 |   78.79  103 |   77.84  109 |   73.24  150  CAA
 102  Gonzaga                 =  78.72    4   4   74.77( 137)    0   0  |    0   1  |   78.60  104 |   78.75  104 |   79.17   99 |   79.32   95  PAC-12
 103  Colorado State          =  78.62    5   3   64.56( 319)    0   0  |    0   1  |   78.43  106 |   78.96  102 |   78.84  101 |   75.98  117  PAC-12
 104  Grand Canyon            =  78.55    5   2   75.01( 134)    0   0  |    1   0  |   78.68  103 |   78.53  106 |   77.99  107 |   80.03   88  MOUNTAIN WEST
 105  High Point              =  78.53    4   3   70.99( 205)    0   0  |    0   0  |   79.12  101 |   77.24  111 |   78.42  104 |   74.62  133  BIG SOUTH
 106  Arizona                 =  78.51    5   2   78.68(  70)    0   2  |    0   2  |   78.57  105 |   78.68  105 |   77.92  108 |   83.72   68  BIG 12
 107  Stanford                =  78.39    4   4   80.45(  48)    0   1  |    0   2  |   78.09  108 |   79.16  100 |   78.28  105 |   84.03   64  ACC
 108  North Dakota State      =  78.33    1   5   80.57(  45)    0   0  |    0   1  |   78.30  107 |   78.35  107 |   78.44  103 |   75.67  122  SUMMIT
 109  DePaul                  =  77.69    8   1   64.40( 322)    0   1  |    0   1  |   77.76  109 |   77.74  108 |   77.30  111 |   78.65  101  BIG EAST
 110  Purdue                  =  77.65    5   2   68.78( 251)    0   0  |    0   1  |   77.59  110 |   77.49  110 |   78.26  106 |   81.32   79  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 111  Fresno State            =  77.48    4   1   72.88( 180)    0   0  |    0   1  |   77.55  111 |   77.49  109 |   77.14  112 |   77.62  110  PAC-12
 112  Florida Gulf Coast      =  77.22    3   4   81.60(  34)    0   2  |    0   3  |   77.43  112 |   77.00  112 |   76.71  114 |   73.37  147  ATLANTIC SUN
 113  Southern Indiana        =  77.07    1   5   84.60(  23)    0   1  |    0   2  |   77.29  113 |   76.21  115 |   77.77  110 |   71.57  174  OVC
 114  San Diego State         =  76.57    4   3   68.69( 252)    0   0  |    0   1  |   76.58  116 |   76.59  113 |   76.47  115 |   77.17  113  PAC-12
 115  San Francisco           =  76.53    5   1   69.11( 240)    0   0  |    0   1  |   76.73  115 |   76.15  116 |   76.38  116 |   78.13  104  WCC
 116  UC Santa Barbara        =  76.39    3   2   73.48( 165)    0   0  |    0   1  |   76.78  114 |   75.78  120 |   75.89  118 |   74.76  132  BIG WEST
 117  Xavier                  =  76.16    4   3   73.89( 158)    0   0  |    0   0  |   76.31  118 |   76.31  114 |   75.28  123 |   73.83  145  BIG EAST
 118  Texas A&M               =  76.10    7   0   58.29( 354)    0   0  |    0   0  |   75.93  120 |   76.08  117 |   76.90  113 |   86.03   52  SEC
 119  Liberty                 =  75.98    2   2   76.07( 108)    0   0  |    0   1  |   76.34  117 |   75.33  124 |   75.63  121 |   74.58  134  CUSA
 120  Coastal Carolina        =  75.89    2   3   82.05(  30)    0   0  |    0   2  |   75.99  119 |   75.86  119 |   75.50  122 |   74.92  131  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 121  UIC                     =  75.79    7   2   69.61( 232)    0   1  |    0   1  |   75.72  122 |   75.87  118 |   75.96  117 |   77.77  108  MVC
 122  Northwestern            =  75.71    4   5   73.23( 168)    0   0  |    0   1  |   75.68  123 |   75.69  121 |   75.84  119 |   73.09  152  BIG TEN
 123  Dayton                  =  75.55    4   2   73.97( 154)    0   0  |    0   0  |   75.55  124 |   75.48  122 |   75.72  120 |   75.66  123  A10
 124  Texas State             =  75.48    7   0   60.29( 347)    0   0  |    0   0  |   75.80  121 |   75.06  125 |   74.90  127 |   73.89  143  PAC-12
 125  George Washington       =  75.40    4   3   75.11( 129)    0   0  |    0   1  |   75.49  125 |   75.37  123 |   75.08  124 |   75.12  129  A10
 126  Memphis                 =  74.80    6   0   68.59( 254)    0   0  |    1   0  |   74.88  127 |   74.80  128 |   74.45  131 |   80.03   89  AMERICAN
 127  UC Davis                =  74.75    3   4   75.03( 133)    0   0  |    0   0  |   74.64  131 |   74.99  126 |   74.79  128 |   72.88  154  MOUNTAIN WEST
 128  Toledo                  =  74.75    4   3   75.10( 131)    0   2  |    0   2  |   74.82  129 |   74.84  127 |   74.27  133 |   75.35  127  MAC
 129  Northern Colorado       =  74.71    3   2   76.96(  94)    0   1  |    0   2  |   74.83  128 |   74.23  132 |   75.06  125 |   76.26  115  BIG SKY
 130  Washington State        =  74.69    2   5   85.36(  20)    0   1  |    0   3  |   75.00  126 |   74.37  131 |   73.97  137 |   71.73  171  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 131  Sacramento State        =  74.50    4   1   63.57( 330)    0   0  |    0   0  |   74.81  130 |   73.85  139 |   74.37  132 |   71.66  173  BIG WEST
 132  Cincinnati              =  74.48    4   4   72.99( 177)    0   1  |    0   1  |   74.48  132 |   74.45  130 |   74.52  129 |   75.70  121  BIG 12
 133  App State               =  74.40    4   2   72.46( 190)    0   0  |    0   0  |   74.44  133 |   74.50  129 |   74.00  136 |   74.30  139  SUN BELT
 134  North Texas             =  74.31    4   1   62.21( 343)    0   0  |    0   0  |   74.20  134 |   74.19  134 |   75.03  126 |   78.82  100  AMERICAN
 135  Ball State              =  74.14    1   5   83.95(  26)    0   2  |    0   2  |   74.19  135 |   73.84  141 |   74.46  130 |   74.94  130  MAC
 136  Youngstown State        =  74.04    1   3   72.31( 192)    0   0  |    0   1  |   74.14  137 |   74.13  135 |   73.43  147 |   67.93  210  HORIZON
 137  Eastern Washington      =  74.02    2   2   79.57(  60)    0   0  |    0   0  |   74.15  136 |   73.85  140 |   73.82  140 |   72.10  164  BIG SKY
 138  Idaho State             =  74.00    4   3   74.64( 141)    0   0  |    0   1  |   73.98  138 |   74.00  136 |   74.09  135 |   75.65  124  BIG SKY
 139  Southern Miss           =  74.00    5   2   65.55( 299)    0   0  |    0   1  |   73.87  141 |   74.19  133 |   74.20  134 |   74.43  136  SUN BELT
 140  Jacksonville            =  73.91    1   3   79.09(  68)    0   0  |    0   1  |   73.94  139 |   73.90  137 |   73.78  141 |   71.68  172  ATLANTIC SUN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 141  Belmont                 =  73.83    1   7   86.16(  18)    0   2  |    0   3  |   73.93  140 |   73.89  138 |   73.33  149 |   72.51  158  MVC
 142  Wake Forest             =  73.69    5   2   58.07( 355)    0   0  |    0   0  |   73.64  143 |   73.68  143 |   73.91  138 |   71.18  177  ACC
 143  UMBC                    =  73.64    4   3   68.67( 253)    0   0  |    0   0  |   73.86  142 |   73.33  147 |   73.31  150 |   69.65  192  AM. EAST
 144  UCF                     =  73.59    8   2   64.76( 314)    0   0  |    0   1  |   73.56  144 |   73.60  144 |   73.73  143 |   78.03  106  BIG 12
 145  SMU                     =  73.52    7   2   63.74( 327)    0   0  |    0   0  |   73.52  145 |   73.68  142 |   73.21  152 |   73.91  142  ACC
 146  UTSA                    =  73.46    4   3   71.81( 199)    0   0  |    0   0  |   73.43  146 |   73.41  146 |   73.69  145 |   75.24  128  AMERICAN
 147  Middle Tennessee        =  73.43    4   3   79.29(  64)    0   1  |    0   1  |   73.36  148 |   73.41  145 |   73.74  142 |   77.99  107  CUSA
 148  Pepperdine              =  73.32    2   4   74.41( 146)    0   0  |    0   0  |   73.37  147 |   73.24  150 |   73.21  151 |   70.76  181  WCC
 149  New Mexico              =  73.30    2   4   75.78( 113)    0   0  |    0   2  |   73.18  149 |   73.29  148 |   73.84  139 |   71.94  167  MOUNTAIN WEST
 150  Binghamton              =  73.17    6   3   73.95( 155)    0   0  |    0   0  |   73.13  150 |   73.09  151 |   73.51  146 |   76.44  114  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 151  South Dakota            =  73.06    4   2   64.64( 316)    0   0  |    0   0  |   73.04  153 |   73.26  149 |   72.79  155 |   74.16  140  SUMMIT
 152  Ohio                    =  73.06    3   1   73.21( 170)    0   0  |    0   1  |   73.05  151 |   73.08  152 |   73.05  153 |   75.84  118  MAC
 153  San Diego               =  72.98    5   2   69.83( 221)    0   0  |    0   1  |   73.05  152 |   73.02  153 |   72.62  157 |   72.10  165  WCC
 154  Eastern Kentucky        =  72.91    4   2   65.41( 302)    0   0  |    0   0  |   72.81  154 |   72.91  154 |   73.33  148 |   73.85  144  UAC
 155  Lehigh                  =  72.56    2   4   75.05( 132)    0   1  |    0   1  |   72.75  155 |   72.61  157 |   71.70  171 |   67.70  214  PATRIOT
 156  Troy                    =  72.52    1   5   79.95(  55)    0   1  |    0   2  |   72.41  160 |   72.85  156 |   72.40  161 |   73.56  146  SUN BELT
 157  La Salle                =  72.50    3   3   80.01(  54)    0   0  |    1   1  |   72.50  158 |   72.28  161 |   72.88  154 |   75.82  119  A10
 158  VCU                     =  72.48    4   2   57.01( 358)    0   0  |    0   1  |   72.61  156 |   72.31  160 |   72.22  163 |   67.48  217  A10
 159  Arkansas State          =  72.47    2   4   70.50( 217)    0   0  |    0   0  |   72.25  163 |   72.32  159 |   73.71  144 |   72.51  159  SUN BELT
 160  UC San Diego            =  72.47    2   2   73.70( 161)    0   1  |    0   1  |   72.36  161 |   72.88  155 |   72.19  165 |   74.53  135  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 161  St. Thomas              =  72.45    3   2   68.80( 250)    0   0  |    0   0  |   72.56  157 |   72.10  163 |   72.63  156 |   70.76  180  SUMMIT
 162  East Tennessee State    =  72.37    6   1   63.30( 333)    0   0  |    0   1  |   72.43  159 |   72.48  158 |   71.93  167 |   73.32  148  SOCON
 163  Towson                  =  72.22    3   3   76.32( 104)    0   1  |    0   2  |   72.32  162 |   72.23  162 |   71.77  169 |   69.58  193  CAA
 164  Tulsa                   =  72.03    4   2   56.97( 359)    0   0  |    1   0  |   71.90  165 |   72.05  164 |   72.53  159 |   72.03  166  AMERICAN
 165  Providence              =  72.00    3   5   68.81( 248)    0   1  |    0   1  |   71.91  164 |   71.95  165 |   72.49  160 |   68.18  206  BIG EAST
 166  Charleston              =  71.93    4   2   71.77( 200)    0   1  |    0   2  |   71.79  167 |   71.92  166 |   72.54  158 |   79.96   90  CAA
 167  Vermont                 =  71.91    5   3   70.96( 207)    0   0  |    0   1  |   71.88  166 |   71.75  168 |   72.31  162 |   77.38  112  AM. EAST
 168  Hawai'i                 =  71.71    2   5   79.51(  61)    0   0  |    0   2  |   71.64  168 |   71.61  170 |   72.20  164 |   73.13  151  MOUNTAIN WEST
 169  Austin Peay             =  71.49    1   2   69.27( 237)    0   0  |    0   0  |   71.50  169 |   71.52  171 |   71.37  173 |   68.76  203  UAC
 170  Elon                    =  71.36    3   2   69.78( 224)    0   0  |    0   0  |   71.42  170 |   71.33  172 |   71.19  174 |   69.90  188  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 171  Boise State             =  71.35    4   2   63.40( 332)    0   0  |    0   0  |   71.28  171 |   71.32  173 |   71.73  170 |   73.07  153  PAC-12
 172  Western Illinois        =  71.28    4   1   64.31( 323)    0   1  |    0   1  |   70.84  174 |   71.88  167 |   72.06  166 |   79.58   93  OVC
 173  Sam Houston             =  71.20    2   2   74.75( 138)    0   0  |    0   0  |   71.14  172 |   70.97  175 |   71.90  168 |   72.37  160  CUSA
 174  Boston College          =  71.17    5   3   65.86( 293)    0   0  |    0   1  |   71.07  173 |   71.12  174 |   71.66  172 |   70.59  182  ACC
 175  Central Arkansas        =  70.82    1   3   67.87( 268)    0   1  |    0   1  |   70.80  176 |   70.87  176 |   70.84  177 |   67.53  216  UAC
 176  Howard                  =  70.75    2   7   76.05( 110)    0   0  |    0   0  |   70.82  175 |   70.78  177 |   70.38  180 |   67.30  218  MEAC
 177  Chattanooga             =  70.72    4   3   68.18( 259)    0   0  |    0   1  |   70.66  179 |   70.77  178 |   70.92  176 |   69.71  191  SOCON
 178  Bryant                  =  70.68    5   1   65.21( 305)    0   0  |    0   0  |   70.41  182 |   71.71  169 |   69.96  183 |   72.85  155  AM. EAST
 179  Radford                 =  70.62    2   3   81.15(  42)    0   1  |    0   2  |   70.70  178 |   70.59  180 |   70.31  181 |   70.00  187  BIG SOUTH
 180  Holy Cross              =  70.53    3   4   75.67( 116)    0   0  |    0   1  |   70.51  180 |   70.60  179 |   70.48  179 |   72.59  157  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 181  Bowling Green           =  70.43    3   2   65.96( 291)    0   0  |    0   0  |   70.45  181 |   70.46  181 |   70.29  182 |   70.96  179  MAC
 182  Fairleigh Dickinson     =  70.40    3   4   95.65(   5)    0   4  |    0   4  |   70.74  177 |   69.94  183 |   69.78  186 |   73.93  141  NEC
 183  Penn State              =  70.10    1   6   79.22(  67)    0   1  |    0   2  |   69.98  184 |   69.92  184 |   70.95  175 |   71.38  176  BIG TEN
 184  William & Mary          =  69.92    3   2   74.16( 150)    0   0  |    0   1  |   69.96  185 |   69.81  187 |   69.92  184 |   72.27  162  CAA
 185  New Mexico State        =  69.89    4   3   69.71( 228)    0   0  |    0   0  |   69.98  183 |   69.96  182 |   69.34  190 |   66.61  227  CUSA
 186  Georgia Southern        =  69.86    1   5   68.52( 255)    0   0  |    0   0  |   69.72  188 |   69.64  190 |   70.82  178 |   67.97  208  SUN BELT
 187  Maine                   =  69.79    4   3   72.25( 194)    0   1  |    0   2  |   69.81  186 |   69.83  186 |   69.63  188 |   74.37  138  AM. EAST
 188  Longwood                =  69.77    2   2   78.12(  78)    0   0  |    0   0  |   69.74  187 |   69.79  188 |   69.91  185 |   72.74  156  BIG SOUTH
 189  Stony Brook             =  69.60    4   1   63.27( 334)    0   0  |    0   0  |   69.68  189 |   69.74  189 |   68.98  198 |   69.35  197  CAA
 190  Southern Utah           =  69.58    1   3   73.90( 157)    0   0  |    0   0  |   69.61  190 |   69.84  185 |   68.98  199 |   66.17  233  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 191  Northern Iowa           =  69.52    1   6   80.55(  46)    0   1  |    0   2  |   69.50  191 |   69.58  191 |   69.50  189 |   69.29  198  MVC
 192  Drexel                  =  69.34    3   4   72.02( 196)    0   0  |    0   1  |   69.38  193 |   69.42  192 |   69.00  197 |   69.18  200  CAA
 193  Pacific                 =  69.32    2   4   78.30(  77)    0   1  |    0   1  |   69.45  192 |   69.13  195 |   69.12  194 |   70.06  186  WCC
 194  Air Force               =  69.30    2   5   67.55( 274)    0   0  |    0   1  |   69.34  194 |   69.34  193 |   69.03  196 |   64.03  256  MOUNTAIN WEST
 195  UAB                     =  69.25    1   3   74.48( 145)    0   0  |    0   1  |   69.26  195 |   69.24  194 |   69.19  191 |   68.00  207  AMERICAN
 196  Bradley                 =  69.11    2   5   75.11( 130)    0   0  |    0   1  |   69.23  196 |   69.10  196 |   68.66  202 |   67.55  215  MVC
 197  Charlotte               =  69.04    2   4   76.05( 109)    0   0  |    0   1  |   69.03  197 |   69.03  197 |   69.13  193 |   71.42  175  AMERICAN
 198  Western Michigan        =  68.93    3   3   68.80( 249)    0   0  |    0   0  |   69.01  198 |   68.37  200 |   69.64  187 |   66.64  225  MAC
 199  Purdue Fort Wayne       =  68.48    2   4   70.97( 206)    0   0  |    0   0  |   68.38  200 |   68.39  199 |   69.06  195 |   69.41  196  HORIZON
 200  Robert Morris           =  68.47    4   3   67.84( 269)    0   0  |    0   1  |   68.38  199 |   68.55  198 |   68.72  201 |   69.87  190  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 201  McNeese                 =  68.39    1   5   79.24(  65)    0   1  |    0   1  |   68.26  202 |   68.25  203 |   69.18  192 |   71.74  170  SOUTHLAND
 202  Old Dominion            =  68.37    3   4   70.70( 215)    0   0  |    0   1  |   68.32  201 |   68.25  202 |   68.85  200 |   72.26  163  SUN BELT
 203  North Florida           =  68.12    4   2   72.25( 193)    0   0  |    0   0  |   68.19  203 |   68.27  201 |   67.57  213 |   70.25  185  ATLANTIC SUN
 204  Navy                    =  68.00    3   4   74.87( 136)    0   1  |    0   1  |   68.04  204 |   68.12  204 |   67.64  211 |   71.82  169  PATRIOT
 205  Cleveland State         =  67.92    3   4   69.44( 233)    0   0  |    0   0  |   67.81  209 |   67.98  206 |   68.25  204 |   69.27  199  HORIZON
 206  Saint Louis             =  67.90    4   4   69.02( 244)    0   0  |    0   0  |   67.85  206 |   68.11  205 |   67.75  209 |   68.65  204  A10
 207  Southern Illinois       =  67.81    4   2   68.96( 246)    0   0  |    0   1  |   67.83  207 |   67.67  208 |   68.00  205 |   69.47  194  MVC
 208  Furman                  =  67.71    2   4   65.87( 292)    0   0  |    0   0  |   67.81  208 |   67.34  212 |   67.94  206 |   61.04  286  SOCON
 209  Duquesne                =  67.70    6   1   62.61( 341)    0   1  |    0   1  |   67.64  211 |   67.80  207 |   67.81  208 |   74.38  137  A10
 210  Florida Atlantic        =  67.68    2   5   78.42(  75)    0   1  |    0   3  |   67.96  205 |   67.43  211 |   66.93  216 |   65.64  239  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 211  Quinnipiac              =  67.58    2   4   66.53( 284)    0   0  |    0   1  |   67.40  213 |   67.54  209 |   68.45  203 |   68.52  205  METRO
 212  Utah Valley             =  67.48    1   3   78.82(  69)    0   0  |    0   1  |   67.51  212 |   67.54  210 |   67.25  215 |   67.92  211  BIG WEST
 213  Iona                    =  67.28    3   4   69.04( 243)    0   1  |    0   1  |   67.35  214 |   67.33  213 |   66.92  217 |   63.08  270  METRO
 214  UT Arlington            =  67.25    3   3   65.51( 301)    0   1  |    0   1  |   67.70  210 |   65.96  226 |   67.73  210 |   65.56  240  UAC
 215  Eastern Michigan        =  67.20    0   6   80.78(  44)    0   1  |    0   2  |   67.14  215 |   67.11  214 |   67.60  212 |   63.83  261  MAC
 216  St. Bonaventure         =  67.07    4   1   64.84( 312)    0   0  |    0   0  |   67.02  216 |   67.02  215 |   67.38  214 |   71.92  168  A10
 217  Brown                   =  66.98    4   4   66.09( 290)    0   0  |    0   0  |   66.83  217 |   66.82  217 |   67.90  207 |   69.45  195  IVY
 218  Tarleton State          =  66.80    2   3   76.62( 101)    0   2  |    0   2  |   66.81  218 |   66.84  216 |   66.71  218 |   67.14  219  UAC
 219  North Alabama           =  66.57    2   3   90.32(  10)    0   1  |    0   3  |   66.59  219 |   66.66  218 |   66.29  221 |   69.10  201  UAC
 220  East Texas A&M          =  66.47    2   4   75.71( 114)    0   1  |    0   1  |   66.54  220 |   66.46  219 |   66.16  222 |   63.49  267  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 221  Northern Arizona        =  66.39    0   4   89.61(  12)    0   1  |    0   2  |   66.54  221 |   66.34  220 |   65.84  225 |   62.77  275  BIG SKY
 222  Western Kentucky        =  66.27    2   2   72.68( 185)    0   1  |    0   1  |   66.38  222 |   66.31  221 |   65.74  228 |   66.26  231  CUSA
 223  Milwaukee               =  66.25    3   5   72.71( 184)    0   0  |    0   1  |   66.29  223 |   66.24  222 |   66.09  223 |   64.33  252  HORIZON
 224  Delaware                =  66.06    2   5   80.47(  47)    0   0  |    0   2  |   65.98  225 |   66.05  224 |   66.41  220 |   65.06  244  CUSA
 225  Akron                   =  66.03    2   6   78.05(  80)    0   1  |    0   2  |   66.08  224 |   66.02  225 |   65.79  227 |   62.50  278  MAC
 226  East Carolina           =  65.81    3   3   67.04( 277)    0   0  |    0   0  |   65.48  228 |   66.13  223 |   66.62  219 |   70.44  183  AMERICAN
 227  Siena                   =  65.55    4   4   67.72( 273)    0   0  |    0   0  |   65.60  226 |   65.59  230 |   65.25  232 |   65.92  234  METRO
 228  Hofstra                 =  65.47    1   3   76.17( 106)    0   0  |    0   0  |   65.52  227 |   65.51  231 |   65.21  237 |   62.89  274  CAA
 229  Drake                   =  65.45    2   5   69.65( 230)    0   0  |    0   0  |   65.35  230 |   65.79  227 |   65.25  235 |   63.98  259  MVC
 230  Lindenwood              =  65.42    1   8   73.21( 171)    0   1  |    0   1  |   65.17  231 |   65.73  228 |   65.93  224 |   64.31  253  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 231  Kansas City             =  65.20    2   5   74.30( 148)    0   1  |    0   1  |   65.38  229 |   64.99  236 |   64.84  242 |   63.67  263  SUMMIT
 232  Oral Roberts            =  65.16    1   6   87.28(  14)    0   2  |    0   3  |   64.93  235 |   65.36  232 |   65.80  226 |   64.40  251  SUMMIT
 233  UTEP                    =  65.15    5   2   60.15( 348)    0   0  |    0   0  |   65.11  233 |   65.11  233 |   65.40  230 |   65.76  236  MOUNTAIN WEST
 234  Oakland                 =  65.14    2   4   81.61(  33)    0   1  |    0   1  |   65.14  232 |   65.08  234 |   65.25  234 |   66.24  232  HORIZON
 235  Kent State              =  65.05    1   4   70.93( 208)    0   0  |    0   1  |   64.67  236 |   65.60  229 |   65.69  229 |   67.83  213  MAC
 236  New Hampshire           =  64.94    4   3   60.11( 349)    0   0  |    0   0  |   64.94  234 |   64.88  239 |   65.10  239 |   62.41  279  AM. EAST
 237  Norfolk State           =  64.70    3   2   71.85( 198)    0   1  |    0   1  |   64.46  241 |   65.03  235 |   65.12  238 |   72.30  161  MEAC
 238  NJIT                    =  64.70    6   2   59.98( 350)    0   0  |    0   0  |   64.63  238 |   64.75  240 |   64.86  241 |   70.37  184  AM. EAST
 239  Nicholls                =  64.61    1   5   73.85( 159)    0   0  |    0   1  |   64.65  237 |   64.68  241 |   64.32  246 |   60.04  295  SOUTHLAND
 240  Loyola Chicago          =  64.59    2   5   72.58( 188)    0   0  |    0   0  |   64.44  242 |   64.56  242 |   65.25  233 |   66.69  223  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 241  Lamar                   =  64.55    0   6   79.45(  62)    0   0  |    0   1  |   64.42  243 |   64.44  244 |   65.35  231 |   63.64  265  SOUTHLAND
 242  Southern                =  64.54    0   6   99.30(   2)    0   3  |    0   4  |   64.21  244 |   64.91  238 |   65.22  236 |   66.28  230  SWAC
 243  IU Indianapolis         =  64.51    3   3   68.14( 262)    0   0  |    0   0  |   64.50  240 |   64.54  243 |   64.50  245 |   66.64  226  HORIZON
 244  North Carolina A&T      =  64.45    0   5   81.53(  38)    0   1  |    0   1  |   64.58  239 |   64.36  245 |   64.04  248 |   61.62  285  CAA
 245  Seattle U               =  64.20    4   3   65.82( 295)    0   1  |    0   1  |   64.02  247 |   64.92  237 |   63.62  252 |   63.00  273  WCC
 246  Yale                    =  64.13    3   2   60.72( 345)    0   0  |    0   0  |   64.14  245 |   64.16  246 |   64.03  249 |   63.12  269  IVY
 247  Alabama A&M             =  64.09    1   4   81.59(  35)    0   0  |    0   2  |   63.92  249 |   63.99  248 |   64.99  240 |   65.82  235  SWAC
 248  Montana                 =  64.07    0   4   84.89(  21)    0   0  |    0   1  |   64.08  246 |   64.01  247 |   64.13  247 |   62.00  282  BIG SKY
 249  Louisiana               =  63.90    3   4   67.89( 267)    0   0  |    0   0  |   63.96  248 |   63.98  249 |   63.49  257 |   62.17  280  SUN BELT
 250  Stephen F. Austin       =  63.79    0   3   76.12( 107)    0   0  |    0   0  |   63.66  252 |   63.62  253 |   64.66  243 |   66.70  222  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 251  Saint Mary's            =  63.70    1   5   72.82( 181)    0   0  |    0   0  |   63.52  253 |   63.63  252 |   64.61  244 |   66.33  229  WCC
 252  Indiana State           =  63.70    4   3   65.06( 306)    0   0  |    0   0  |   63.75  250 |   63.65  251 |   63.57  254 |   64.91  245  MVC
 253  Wichita State           =  63.70    2   4   75.13( 127)    0   0  |    0   1  |   63.70  251 |   63.70  250 |   63.67  251 |   65.76  237  AMERICAN
 254  SIU Edwardsville        =  63.42    2   3   66.21( 289)    0   0  |    0   0  |   63.47  254 |   63.45  254 |   63.16  259 |   63.59  266  OVC
 255  Florida International   =  63.40    1   4   71.18( 204)    0   0  |    0   1  |   63.33  255 |   63.33  255 |   63.86  250 |   64.22  254  CUSA
 256  UAlbany                 =  63.10    5   2   64.30( 324)    0   0  |    0   1  |   63.01  258 |   63.06  259 |   63.56  255 |   73.24  149  AM. EAST
 257  Detroit Mercy           =  63.07    3   4   66.37( 287)    0   2  |    0   2  |   63.24  256 |   63.10  257 |   62.28  270 |   59.93  296  HORIZON
 258  UL Monroe               =  63.06    0   6   72.60( 186)    0   0  |    0   1  |   62.97  261 |   62.98  261 |   63.58  253 |   61.65  284  SUN BELT
 259  Buffalo                 =  63.03    4   3   68.32( 257)    0   0  |    0   1  |   63.03  257 |   62.96  262 |   63.14  260 |   65.56  241  MAC
 260  Morehead State          =  62.98    0   7   75.31( 122)    0   2  |    0   2  |   62.99  260 |   63.00  260 |   62.91  262 |   58.93  302  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 261  Northwestern State      =  62.98    2   4   85.50(  19)    0   1  |    0   2  |   62.89  263 |   62.93  264 |   63.45  258 |   67.93  209  SOUTHLAND
 262  Tennessee Tech          =  62.94    3   4   69.39( 234)    0   0  |    0   1  |   62.75  264 |   63.08  258 |   63.52  256 |   66.66  224  SOCON
 263  UNC Wilmington          =  62.93    2   2   57.02( 357)    0   0  |    0   0  |   62.99  259 |   63.11  256 |   62.33  268 |   57.49  310  CAA
 264  Dartmouth               =  62.83    3   1   62.32( 342)    0   0  |    0   0  |   62.91  262 |   62.94  263 |   62.27  271 |   64.17  255  IVY
 265  Northeastern            =  62.50    2   4   67.03( 278)    0   0  |    0   0  |   62.51  265 |   62.65  265 |   62.17  273 |   60.84  288  CAA
 266  Northern Illinois       =  62.24    3   3   68.96( 245)    0   0  |    0   0  |   62.26  266 |   62.23  266 |   62.18  272 |   64.42  250  HORIZON
 267  Cal State Fullerton     =  62.20    2   3   69.06( 241)    0   0  |    0   0  |   62.05  269 |   62.07  268 |   63.09  261 |   67.02  220  BIG WEST
 268  Stetson                 =  62.20    1   7   77.95(  84)    0   1  |    0   3  |   62.10  267 |   62.05  269 |   62.89  263 |   63.76  262  ATLANTIC SUN
 269  Bucknell                =  62.16    3   5   60.44( 346)    0   0  |    0   1  |   62.10  268 |   62.23  267 |   62.29  269 |   59.16  300  PATRIOT
 270  South Alabama           =  61.97    1   5   70.83( 213)    0   0  |    0   0  |   61.82  272 |   61.82  272 |   62.85  264 |   65.28  242  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 271  UT Rio Grande Valley    =  61.90    0   6   80.07(  53)    0   0  |    0   0  |   61.88  270 |   61.92  270 |   61.92  278 |   63.04  271  SOUTHLAND
 272  Loyola Maryland         =  61.86    1   4   64.45( 321)    0   0  |    0   0  |   61.88  271 |   61.85  271 |   61.78  279 |   58.04  308  PATRIOT
 273  Cal State Northridge    =  61.73    1   3   74.31( 147)    0   0  |    0   0  |   61.69  276 |   61.62  279 |   62.10  275 |   64.01  257  BIG WEST
 274  Weber State             =  61.72    2   3   63.59( 329)    0   0  |    0   0  |   61.63  277 |   61.78  273 |   61.95  277 |   63.32  268  BIG SKY
 275  Wyoming                 =  61.70    2   5   76.88(  98)    0   0  |    0   2  |   61.75  274 |   61.24  283 |   62.33  267 |   67.86  212  MOUNTAIN WEST
 276  Marist                  =  61.69    1   6   69.77( 225)    0   0  |    0   0  |   61.73  275 |   61.76  275 |   61.36  280 |   57.62  309  METRO
 277  Mercer                  =  61.68    4   2   63.94( 326)    0   0  |    0   1  |   61.57  278 |   61.76  274 |   62.02  276 |   66.87  221  SOCON
 278  West Georgia            =  61.65    4   1   56.12( 361)    0   0  |    0   1  |   61.45  281 |   61.74  276 |   62.36  266 |   68.85  202  UAC
 279  San José State          =  61.64    2   4   84.78(  22)    0   2  |    0   3  |   61.78  273 |   61.71  277 |   60.94  286 |   60.53  290  MOUNTAIN WEST
 280  Manhattan               =  61.44    2   4   65.01( 308)    0   0  |    0   0  |   61.48  280 |   61.51  281 |   61.12  282 |   61.77  283  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 281  Southeast Missouri Stat =  61.41    2   6   75.20( 125)    0   1  |    0   1  |   61.50  279 |   60.56  293 |   62.57  265 |   65.06  243  OVC
 282  Jacksonville State      =  61.30    1   3   70.44( 218)    0   0  |    0   0  |   61.12  284 |   61.70  278 |   61.34  281 |   64.82  247  CUSA
 283  Omaha                   =  61.25    3   3   70.93( 209)    0   0  |    0   0  |   61.34  282 |   61.53  280 |   60.36  293 |   59.85  297  SUMMIT
 284  Winthrop                =  61.19    1   4   80.16(  51)    0   0  |    0   1  |   61.21  283 |   61.18  284 |   61.12  283 |   59.02  301  BIG SOUTH
 285  Nevada                  =  61.08    0   6   72.92( 178)    0   0  |    0   0  |   61.08  285 |   61.05  285 |   61.12  284 |   59.74  298  MOUNTAIN WEST
 286  Samford                 =  61.02    1   5   84.53(  25)    0   0  |    0   2  |   61.04  286 |   61.05  286 |   60.93  287 |   62.07  281  SOCON
 287  Fordham                 =  60.90    3   3   63.69( 328)    0   1  |    0   1  |   60.88  287 |   60.91  289 |   61.00  285 |   64.56  249  A10
 288  Central Michigan        =  60.82    1   6   88.62(  13)    0   3  |    0   4  |   60.52  289 |   60.82  290 |   62.11  274 |   71.00  178  MAC
 289  Incarnate Word          =  60.80    1   5   75.38( 119)    0   0  |    0   0  |   60.87  288 |   60.67  292 |   60.76  290 |   63.02  272  SOUTHLAND
 290  Northern Kentucky       =  60.64    1   5   78.32(  76)    0   2  |    0   2  |   60.33  291 |   61.35  282 |   60.63  291 |   65.75  238  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 291  Utah State              =  60.63    2   5   80.08(  52)    0   2  |    0   3  |   60.44  290 |   61.01  287 |   60.78  289 |   64.60  248  PAC-12
 292  Little Rock             =  60.29    1   6   76.73( 100)    0   0  |    0   1  |   60.13  293 |   60.75  291 |   60.08  294 |   63.89  260  UAC
 293  Western Carolina        =  60.20    4   1   58.66( 352)    0   0  |    0   0  |   60.27  292 |   60.26  294 |   59.75  300 |   60.40  291  SOCON
 294  Campbell                =  60.04    1   7   69.81( 223)    0   0  |    0   1  |   59.90  295 |   59.93  297 |   60.82  288 |   60.17  292  CAA
 295  Sacred Heart            =  60.03    0   6   72.58( 187)    0   1  |    0   1  |   60.06  294 |   60.03  295 |   59.93  298 |   53.43  339  METRO
 296  Lipscomb                =  59.88    1   4   75.54( 117)    0   1  |    0   2  |   59.68  299 |   59.97  296 |   60.55  292 |   60.14  293  ATLANTIC SUN
 297  Portland State          =  59.87    0   7   72.34( 191)    0   0  |    0   0  |   59.89  296 |   59.91  299 |   59.69  301 |   54.13  336  BIG SKY
 298  Utah Tech               =  59.84    1   4   73.06( 175)    0   0  |    0   0  |   59.85  297 |   59.70  300 |   60.02  297 |   62.61  276  BIG SKY
 299  Eastern Illinois        =  59.82    1   7   74.68( 139)    0   1  |    0   1  |   59.85  298 |   59.91  298 |   59.51  304 |   56.03  325  OVC
 300  Grambling               =  59.69    1   6   75.13( 128)    0   0  |    0   0  |   59.64  301 |   59.62  302 |   60.04  296 |   58.44  305  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 301  Cornell                 =  59.63    3   3   64.51( 320)    0   1  |    0   1  |   59.51  305 |   59.68  301 |   60.06  295 |   63.65  264  IVY
 302  Cal State Bakersfield   =  59.60    0   3   80.19(  50)    0   1  |    0   1  |   59.68  300 |   59.40  305 |   59.59  303 |   56.96  314  BIG WEST
 303  Jackson State           =  59.54    0   5   79.86(  58)    0   0  |    0   1  |   59.52  304 |   59.53  303 |   59.61  302 |   55.93  326  SWAC
 304  Coppin State            =  59.41    1   5   74.56( 144)    0   2  |    0   2  |   59.53  303 |   59.42  304 |   58.90  308 |   58.85  304  MEAC
 305  Canisius                =  59.36    2   5   69.99( 220)    0   0  |    0   0  |   59.54  302 |   59.30  306 |   58.72  310 |   56.63  318  METRO
 306  Hampton                 =  59.35    0   5   75.38( 120)    0   0  |    0   0  |   58.83  309 |   60.98  288 |   58.55  312 |   56.83  316  CAA
 307  UNC Greensboro          =  59.14    3   2   53.07( 362)    0   0  |    0   1  |   59.07  307 |   59.10  307 |   59.50  305 |   60.70  289  SOCON
 308  Long Island University  =  59.11    1   6   76.48( 102)    0   0  |    0   0  |   59.15  306 |   58.95  309 |   59.22  307 |   58.39  306  NEC
 309  Wofford                 =  59.08    2   5   73.05( 176)    0   0  |    0   1  |   59.05  308 |   59.00  308 |   59.34  306 |   64.01  258  SOCON
 310  UC Riverside            =  58.92    0   5   74.19( 149)    0   0  |    0   0  |   58.74  310 |   58.85  310 |   59.82  299 |   61.02  287  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 311  Arkansas-Pine Bluff     =  58.55    1   5   75.68( 115)    0   0  |    0   0  |   58.68  311 |   58.40  313 |   58.27  316 |   56.86  315  SWAC
 312  Mercyhurst              =  58.44    1   6   68.84( 247)    0   1  |    0   1  |   58.51  313 |   58.50  311 |   58.04  317 |   53.25  340  NEC
 313  Lafayette               =  58.30    1   5   66.54( 283)    0   0  |    0   1  |   58.53  312 |   57.58  319 |   58.64  311 |   56.22  321  PATRIOT
 314  Bethune-Cookman         =  58.22    2   4   66.76( 280)    0   0  |    0   1  |   58.31  314 |   58.37  314 |   57.57  319 |   54.89  334  SWAC
 315  Boston University       =  58.07    1   5   62.98( 336)    0   0  |    0   0  |   58.01  315 |   57.99  316 |   58.51  314 |   56.74  317  PATRIOT
 316  UT Martin               =  58.05    2   5   80.82(  43)    0   0  |    0   3  |   57.96  316 |   58.08  315 |   58.36  315 |   66.48  228  OVC
 317  Kennesaw State          =  58.02    2   3   69.06( 242)    0   0  |    0   1  |   57.64  318 |   58.47  312 |   58.82  309 |   64.89  246  CUSA
 318  Georgia State           =  57.98    0   6   64.74( 315)    0   0  |    0   0  |   57.89  317 |   57.90  318 |   58.51  313 |   56.96  313  SUN BELT
 319  Texas A&M-Corpus Christ =  57.55    1   3   81.45(  39)    0   1  |    0   1  |   57.36  321 |   57.98  317 |   57.55  320 |   55.80  327  SOUTHLAND
 320  South Carolina Upstate  =  57.52    3   3   65.69( 296)    0   0  |    0   1  |   57.62  319 |   57.51  320 |   57.12  323 |   59.44  299  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 321  Denver                  =  57.45    1   5   72.48( 189)    0   1  |    0   1  |   57.43  320 |   57.38  321 |   57.66  318 |   60.06  294  WCC
 322  Rider                   =  57.31    2   4   66.25( 288)    0   0  |    0   0  |   57.34  322 |   57.35  322 |   57.15  322 |   57.41  312  METRO
 323  Wright State            =  57.28    0   6   71.21( 203)    0   1  |    0   1  |   57.32  323 |   57.30  323 |   57.09  324 |   55.45  331  HORIZON
 324  Maryland Eastern Shore  =  56.94    0   7   87.05(  15)    0   0  |    0   3  |   56.83  325 |   57.06  324 |   57.20  321 |   62.54  277  MEAC
 325  Tennessee State         =  56.56    1   5   67.73( 272)    0   1  |    0   1  |   56.89  324 |   55.91  330 |   56.37  327 |   53.04  341  OVC
 326  Long Beach State        =  56.36    0   4   79.23(  66)    0   0  |    0   1  |   56.37  327 |   56.26  326 |   56.53  326 |   54.90  333  BIG WEST
 327  Cal Poly                =  56.32    1   3   89.91(  11)    0   2  |    0   2  |   56.37  326 |   56.33  325 |   56.08  330 |   58.29  307  BIG WEST
 328  Alabama State           =  56.21    0   5   75.99( 111)    0   0  |    0   1  |   56.13  329 |   56.15  329 |   56.66  325 |   56.19  322  SWAC
 329  American University     =  56.16    0   6   68.04( 263)    0   0  |    0   0  |   56.14  328 |   56.19  328 |   56.14  329 |   52.28  345  PATRIOT
 330  Evansville              =  55.85    1   6   69.61( 231)    0   1  |    0   1  |   55.58  330 |   56.24  327 |   56.25  328 |   58.89  303  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 331  Queens University       =  55.53    1   4   73.62( 164)    0   1  |    0   2  |   55.55  331 |   55.63  331 |   55.27  332 |   55.46  330  ATLANTIC SUN
 332  Valparaiso              =  54.73    0   6   72.75( 183)    0   1  |    0   1  |   54.81  332 |   54.80  333 |   54.24  336 |   45.38  357  MVC
 333  Saint Peter's           =  54.58    1   6   74.08( 153)    0   0  |    0   1  |   54.41  333 |   55.02  332 |   54.50  334 |   53.43  338  METRO
 334  SE Louisiana            =  54.38    1   5   98.89(   3)    0   3  |    0   4  |   54.24  334 |   54.47  334 |   54.77  333 |   56.04  324  SOUTHLAND
 335  Merrimack               =  54.27    0   7   72.89( 179)    0   0  |    0   1  |   54.08  335 |   54.12  335 |   55.37  331 |   57.47  311  METRO
 336  Houston Christian       =  53.89    0   6   81.21(  41)    0   0  |    0   0  |   53.82  337 |   53.77  337 |   54.41  335 |   56.06  323  SOUTHLAND
 337  New Haven               =  53.82    1   4   74.61( 142)    0   1  |    0   1  |   53.87  336 |   53.87  336 |   53.50  340 |   52.75  344  NEC
 338  West Florida            =  53.57    1   5   67.11( 275)    0   0  |    0   0  |   53.57  338 |   53.46  338 |   53.75  338 |   52.80  343  ATLANTIC SUN
 339  Stonehill               =  53.49    1   6   74.66( 140)    0   1  |    0   1  |   53.51  339 |   53.11  339 |   54.12  337 |   56.55  319  NEC
 340  North Dakota            =  52.94    1   3   65.57( 298)    0   0  |    0   0  |   52.84  340 |   52.87  340 |   53.53  339 |   56.29  320  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 341  Gardner-Webb            =  52.39    0   6   63.19( 335)    0   1  |    0   1  |   52.29  341 |   52.47  341 |   52.65  341 |   49.46  354  BIG SOUTH
 342  UNC Asheville           =  52.20    1   5   67.93( 264)    0   0  |    0   1  |   52.23  342 |   52.23  342 |   51.99  343 |   54.15  335  BIG SOUTH
 343  Colgate                 =  51.68    1   4   63.48( 331)    0   0  |    0   0  |   51.55  343 |   51.61  343 |   52.33  342 |   55.55  329  PATRIOT
 344  Morgan State            =  51.29    0   7   91.40(   8)    0   2  |    0   4  |   51.28  344 |   51.19  344 |   51.48  344 |   50.88  350  MEAC
 345  Alcorn State            =  50.65    0   5   83.53(  27)    0   1  |    0   2  |   50.62  345 |   50.66  346 |   50.75  346 |   55.63  328  SWAC
 346  UMass Lowell            =  50.47    2   4   56.24( 360)    0   0  |    0   0  |   50.27  346 |   50.79  345 |   50.71  347 |   52.26  346  AM. EAST
 347  Florida A&M             =  50.35    0   5   76.22( 105)    0   0  |    0   1  |   50.15  347 |   50.44  347 |   51.01  345 |   50.89  349  SWAC
 348  Central Connecticut     =  49.24    2   6   66.48( 286)    0   0  |    0   0  |   49.34  348 |   48.90  349 |   49.46  348 |   49.36  355  NEC
 349  Delaware State          =  48.81    1   6   74.92( 135)    0   0  |    0   0  |   48.34  349 |   49.94  348 |   48.72  349 |   54.10  337  MEAC
 350  Charleston Southern     =  47.77    0   7   73.08( 174)    0   0  |    0   0  |   47.44  351 |   48.65  350 |   47.56  352 |   49.60  353  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 351  North Carolina Central  =  47.65    0   7   78.48(  72)    0   1  |    0   2  |   47.47  350 |   47.72  351 |   48.28  350 |   52.89  342  MEAC
 352  Mount St. Mary's        =  47.10    0   6   70.74( 214)    0   1  |    0   1  |   46.94  352 |   46.83  352 |   48.25  351 |   55.04  332  METRO
 353  Texas Southern          =  46.32    0   8   82.72(  28)    0   2  |    0   2  |   45.95  354 |   46.77  353 |   47.11  353 |   51.64  347  SWAC
 354  Le Moyne                =  46.24    0   6   76.89(  96)    0   1  |    0   2  |   46.18  353 |   46.26  354 |   46.45  354 |   46.43  356  NEC
 355  South Carolina State    =  45.19    1   4   58.50( 353)    0   0  |    0   0  |   45.23  355 |   45.15  356 |   45.09  355 |   44.62  358  MEAC
 356  Presbyterian            =  45.14    0   6   67.77( 270)    0   0  |    0   0  |   45.22  356 |   45.18  355 |   44.71  356 |   40.45  362  BIG SOUTH
 357  Chicago State           =  44.08    1   6   69.77( 226)    0   0  |    0   0  |   43.68  357 |   44.92  357 |   44.23  357 |   51.30  348  NEC
 358  LSU New Orleans         =  41.14    0   6   82.36(  29)    0   0  |    0   1  |   40.44  359 |   42.15  358 |   42.25  358 |   50.03  352  SOUTHLAND
 359  Bellarmine              =  41.13    0   5   77.98(  82)    0   1  |    0   1  |   41.19  358 |   41.05  360 |   41.04  360 |   39.93  363  ATLANTIC SUN
 360  Wagner                  =  40.22    0   5   69.75( 227)    0   0  |    0   1  |   39.53  360 |   41.04  361 |   41.67  359 |   50.09  351  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.88]                                               [  3.88]       [  3.83]       [  3.95]       [  3.57]
 361  Mississippi Valley Stat =  39.71    0   7   68.22( 258)    0   0  |    0   0  |   38.99  361 |   41.29  359 |   39.86  361 |   44.41  360  SWAC
 362  Niagara                 =  39.06    1   7   64.95( 309)    0   1  |    0   1  |   38.80  362 |   39.35  362 |   39.61  362 |   44.59  359  METRO
 363  Prairie View A&M        =  38.47    0   2   94.00(   6)    0   1  |    0   1  |   38.43  363 |   38.23  363 |   39.08  363 |   43.84  361  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.71     16   LSU
   2  BIG TEN                     95.81     18   Michigan
   3  ACC                         89.32     18   Duke
   4  BIG 12                      87.87     16   TCU
   5  BIG EAST                    84.70     11   UConn
   6  IVY                         75.28      8   Columbia
   7  PAC-12                      74.79      9   Oregon State
   8  A10                         74.28     14   Rhode Island
   9  AMERICAN                    73.76     13   Rice
  10  WCC                         71.88     10   Loyola Marymount
  11  SUN BELT                    71.70     14   James Madison
  12  MAC                         70.59     12   Miami (OH)
  13  MOUNTAIN WEST               69.84     10   UNLV
  14  BIG SKY                     69.78     11   Montana State
  15  SUMMIT                      69.61      8   South Dakota State
  16  MVC                         68.97     11   Illinois State
  17  UAC                         68.86      9   Abilene Christian
  18  CUSA                        68.51     10   Missouri State
  19  CAA                         67.53     13   Monmouth
  20  BIG WEST                    67.27     12   UC Irvine
  21  AM. EAST                    66.93      9   UMBC
  22  HORIZON                     66.73     12   Green Bay
  23  OVC                         64.00      9   Southern Indiana
  24  PATRIOT                     63.92     10   Army
  25  SOCON                       63.87      9   East Tennessee State
  26  ATLANTIC SUN                61.44      8   Florida Gulf Coast
  27  METRO                       60.05     13   Fairfield
  28  SOUTHLAND                   60.04     12   McNeese
  29  BIG SOUTH                   59.46      9   High Point
  30  MEAC                        55.59      8   Howard
  31  SWAC                        53.86     12   Southern
  32  NEC                         52.78      9   Fairleigh Dickinson
```
