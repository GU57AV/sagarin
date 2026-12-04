# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-03. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 03 Thursday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.86 = 8.9 points. The chance of winning is about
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
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
   1  LSU                     = 121.96   10   0   68.08( 262)    1   0  |    3   0  |  122.46    1 |  121.27    1 |  121.08    1 |  115.89    4  SEC
   2  South Carolina          = 120.77   10   0   92.87(   4)    5   0  |    6   0  |  120.93    2 |  120.53    2 |  120.53    2 |  119.77    1  SEC
   3  Michigan                = 115.72    8   0   75.22( 108)    1   0  |    3   0  |  115.82    3 |  115.75    5 |  115.23    5 |  110.32    6  BIG TEN
   4  UConn                   = 115.56    6   3  100.71(   1)    3   3  |    3   3  |  115.49    4 |  115.76    4 |  115.46    3 |  111.75    5  BIG EAST
   5  Texas                   = 115.34    9   0   75.14( 112)    2   0  |    3   0  |  115.12    5 |  115.82    3 |  115.37    4 |  116.21    3  SEC
   6  USC                     = 109.47    7   1   80.44(  45)    1   1  |    2   1  |  109.95    6 |  109.19    6 |  107.95    7 |   99.85   16  BIG TEN
   7  Kentucky                = 108.64    9   0   70.91( 203)    0   0  |    3   0  |  108.60    7 |  108.73    7 |  108.67    6 |  103.36    9  SEC
   8  UCLA                    = 107.42    8   0   78.40(  61)    1   0  |    2   0  |  107.39    8 |  107.32    8 |  107.73    8 |  116.51    2  BIG TEN
   9  Duke                    = 107.03    6   2   80.21(  49)    0   2  |    1   2  |  107.10    9 |  107.05    9 |  106.68    9 |  102.67   10  ACC
  10  Notre Dame              = 106.50    8   0   77.58(  68)    1   0  |    3   0  |  106.74   10 |  106.39   10 |  105.68   10 |  103.69    8  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
  11  Oklahoma                = 105.36    8   1   68.23( 259)    1   0  |    2   1  |  105.41   11 |  105.59   11 |  104.69   11 |  101.21   14  SEC
  12  TCU                     = 104.87   11   0   66.60( 292)    0   0  |    1   0  |  104.96   12 |  104.91   12 |  104.40   12 |  102.36   11  BIG 12
  13  Louisville              = 103.56   10   1   67.32( 270)    1   1  |    1   1  |  103.73   13 |  103.31   13 |  103.32   13 |  104.60    7  ACC
  14  Nebraska                = 103.26    8   0   63.56( 335)    0   0  |    0   0  |  103.52   15 |  103.07   15 |  102.46   15 |   97.53   23  BIG TEN
  15  Illinois                = 103.24    6   0   68.99( 243)    0   0  |    0   0  |  103.70   14 |  102.70   17 |  102.30   16 |   95.88   26  BIG TEN
  16  Maryland                = 103.10    7   1   74.01( 138)    0   1  |    1   1  |  103.26   16 |  103.17   14 |  102.26   17 |  101.00   15  BIG TEN
  17  Iowa                    = 102.86    8   1   76.28(  89)    1   1  |    1   1  |  102.92   17 |  102.80   16 |  102.72   14 |  101.59   12  BIG TEN
  18  Ohio State              = 102.36    7   2   72.74( 167)    0   2  |    1   2  |  102.39   18 |  102.49   18 |  101.95   18 |   99.64   17  BIG TEN
  19  Vanderbilt              = 102.15    8   2   66.68( 289)    0   2  |    0   2  |  102.26   19 |  102.27   19 |  101.42   19 |   97.74   22  SEC
  20  Tennessee               = 100.96    8   2   74.75( 123)    0   1  |    0   2  |  101.10   20 |  101.05   20 |  100.18   21 |   95.45   28  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
  21  Washington              = 100.16    8   0   71.69( 184)    1   0  |    1   0  |  100.39   21 |   99.39   21 |  100.61   20 |   97.97   20  BIG TEN
  22  North Carolina          =  99.08    7   3   86.29(  12)    0   3  |    1   3  |   99.01   22 |   99.20   22 |   99.12   22 |   99.07   19  ACC
  23  Oklahoma State          =  98.23    9   2   69.37( 240)    0   1  |    2   1  |   98.14   24 |   98.39   23 |   98.33   23 |   90.08   42  BIG 12
  24  Baylor                  =  98.12    9   1   66.51( 293)    0   1  |    0   1  |   98.38   23 |   97.79   25 |   97.64   26 |   93.42   30  BIG 12
  25  Michigan State          =  97.87    8   1   66.92( 277)    0   0  |    0   1  |   97.93   25 |   97.85   24 |   97.67   24 |   97.41   24  BIG TEN
  26  Minnesota               =  97.66    9   0   75.62(  98)    0   0  |    0   0  |   97.68   26 |   97.61   26 |   97.66   25 |  101.57   13  BIG TEN
  27  NC State                =  96.34    7   3   81.47(  34)    0   2  |    0   3  |   96.39   27 |   96.17   27 |   96.42   27 |   94.80   29  ACC
  28  West Virginia           =  95.58    8   1   74.71( 125)    0   1  |    0   1  |   95.48   28 |   95.57   28 |   96.03   28 |   99.26   18  BIG 12
  29  Alabama                 =  95.05    9   2   63.65( 334)    0   1  |    0   1  |   94.98   30 |   95.19   29 |   95.08   29 |   90.46   40  SEC
  30  Mississippi State       =  94.97    8   1   72.99( 162)    0   1  |    2   1  |   95.08   29 |   95.12   30 |   94.19   31 |   93.26   31  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
  31  Virginia Tech           =  94.79    9   0   70.40( 215)    2   0  |    2   0  |   94.85   31 |   94.82   31 |   94.46   30 |   96.84   25  ACC
  32  Ole Miss                =  94.00    7   1   70.00( 222)    0   1  |    1   1  |   93.96   32 |   94.01   32 |   94.17   32 |   97.83   21  SEC
  33  Indiana                 =  92.75    9   1   70.66( 208)    0   0  |    0   1  |   92.93   33 |   92.86   33 |   91.76   35 |   88.39   45  BIG TEN
  34  Miami                   =  92.54    9   1   65.58( 310)    0   1  |    0   1  |   92.82   34 |   91.57   36 |   93.14   33 |   91.23   37  ACC
  35  Oregon                  =  92.39    9   2   75.10( 115)    0   0  |    1   1  |   92.35   35 |   92.17   34 |   92.96   34 |   91.96   35  BIG TEN
  36  Butler                  =  91.58    9   0   65.12( 317)    0   0  |    0   0  |   91.78   36 |   91.43   37 |   91.00   36 |   84.21   61  BIG EAST
  37  Virginia                =  91.54    7   3   76.74(  80)    0   1  |    0   2  |   91.63   37 |   91.81   35 |   90.62   37 |   87.71   47  ACC
  38  Arizona State           =  90.83    9   0   65.70( 307)    0   0  |    0   0  |   90.92   38 |   90.84   38 |   90.41   38 |   90.98   38  BIG 12
  39  Clemson                 =  90.44    9   2   67.57( 267)    0   2  |    0   2  |   90.52   40 |   90.44   39 |   90.06   39 |   90.40   41  ACC
  40  California              =  90.40   10   0   70.01( 221)    0   0  |    0   0  |   90.61   39 |   90.25   40 |   89.76   40 |   93.01   32  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
  41  St. John's              =  89.94    5   3   76.18(  91)    0   2  |    0   2  |   90.11   41 |   90.17   41 |   88.79   45 |   80.26   90  BIG EAST
  42  BYU                     =  89.57    9   1   69.79( 228)    0   0  |    0   0  |   89.58   42 |   89.60   42 |   89.47   43 |   87.18   48  BIG 12
  43  Georgia                 =  89.14    8   3   71.58( 186)    0   0  |    0   2  |   89.11   43 |   89.22   43 |   89.15   44 |   88.26   46  SEC
  44  Syracuse                =  88.95    8   1   71.64( 185)    1   0  |    2   0  |   88.88   44 |   88.80   45 |   89.53   42 |   92.85   33  ACC
  45  Iowa State              =  88.79    9   1   66.40( 296)    0   1  |    0   1  |   88.72   46 |   88.56   47 |   89.54   41 |   92.24   34  BIG 12
  46  Columbia                =  88.79    7   3   84.10(  17)    0   3  |    0   3  |   88.81   45 |   88.89   44 |   88.51   46 |   91.75   36  IVY
  47  Wisconsin               =  88.56    7   3   68.96( 244)    0   0  |    0   1  |   88.67   47 |   88.56   48 |   88.06   49 |   80.88   85  BIG TEN
  48  Colorado                =  88.51    9   0   72.61( 169)    0   0  |    2   0  |   88.50   48 |   88.59   46 |   88.45   47 |   95.48   27  BIG 12
  49  South Dakota State      =  88.05    4   4   86.34(  11)    0   3  |    0   3  |   87.99   49 |   88.12   49 |   88.20   48 |   85.53   56  SUMMIT
  50  Villanova               =  87.79    5   5   83.20(  22)    0   2  |    0   2  |   87.82   50 |   87.76   50 |   87.68   50 |   86.00   52  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
  51  Utah                    =  87.60    7   2   70.25( 217)    0   1  |    0   2  |   87.61   51 |   87.56   52 |   87.58   51 |   85.31   58  BIG 12
  52  Rhode Island            =  87.48    4   4   81.60(  32)    0   0  |    0   3  |   87.49   52 |   87.64   51 |   87.17   54 |   82.63   72  A10
  53  Texas Tech              =  87.34    8   2   71.82( 182)    0   1  |    0   1  |   87.41   53 |   87.18   54 |   87.34   52 |   90.79   39  BIG 12
  54  Princeton               =  87.31    7   3   82.73(  25)    0   1  |    1   1  |   87.33   54 |   87.31   53 |   87.27   53 |   88.96   44  IVY
  55  Fairfield               =  86.82    6   3   81.73(  31)    0   0  |    1   2  |   86.81   56 |   86.76   55 |   86.95   55 |   85.63   54  METRO
  56  Harvard                 =  86.71    7   4   80.02(  51)    0   1  |    1   2  |   87.07   55 |   86.08   58 |   86.33   56 |   84.17   62  IVY
  57  Rutgers                 =  86.02   10   1   64.80( 319)    0   0  |    0   1  |   86.05   57 |   86.20   57 |   85.58   59 |   83.15   69  BIG TEN
  58  Kansas                  =  85.92    6   3   77.55(  71)    0   1  |    0   3  |   86.04   58 |   85.72   59 |   85.80   58 |   86.48   50  BIG 12
  59  Florida                 =  85.60    5   4   77.89(  66)    0   0  |    0   2  |   85.33   60 |   86.57   56 |   85.01   61 |   83.58   67  SEC
  60  James Madison           =  85.50    5   5   75.52( 101)    0   0  |    0   2  |   85.47   59 |   85.33   60 |   85.96   57 |   81.58   80  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
  61  Green Bay               =  84.87    5   3   80.41(  47)    0   2  |    1   2  |   84.95   61 |   85.03   61 |   84.25   62 |   81.98   77  HORIZON
  62  Richmond                =  84.56    8   2   71.55( 188)    0   0  |    1   0  |   84.46   62 |   84.49   62 |   85.08   60 |   86.24   51  A10
  63  Auburn                  =  84.27    8   2   74.94( 117)    0   0  |    1   1  |   84.31   63 |   84.37   63 |   83.90   65 |   86.70   49  SEC
  64  Rice                    =  84.16    9   0   65.40( 313)    0   0  |    0   0  |   84.16   66 |   84.23   64 |   84.00   63 |   89.77   43  AMERICAN
  65  Florida State           =  84.14    9   1   68.22( 260)    0   0  |    0   0  |   84.23   65 |   84.12   65 |   83.84   66 |   83.67   66  ACC
  66  Kansas State            =  83.86    8   3   73.79( 143)    0   0  |    0   3  |   83.86   67 |   83.80   66 |   83.94   64 |   85.56   55  BIG 12
  67  Miami (OH)              =  83.69    6   1   71.37( 191)    0   0  |    0   0  |   83.83   68 |   83.58   70 |   83.26   68 |   83.89   64  MAC
  68  South Florida           =  83.68    7   3   74.87( 120)    0   0  |    0   0  |   83.69   69 |   83.72   68 |   83.57   67 |   83.06   70  AMERICAN
  69  Montana State           =  83.55    1   3   91.72(   5)    0   2  |    0   2  |   83.62   70 |   83.63   69 |   83.12   70 |   79.87   92  BIG SKY
  70  Idaho                   =  83.14    5   1   74.12( 132)    0   0  |    0   0  |   82.90   74 |   83.75   67 |   83.02   71 |   81.92   78  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
  71  Pennsylvania            =  83.08    7   2   74.59( 127)    0   2  |    0   2  |   83.10   71 |   83.16   71 |   82.82   72 |   84.91   59  IVY
  72  Illinois State          =  83.03    8   1   70.04( 220)    0   0  |    0   0  |   83.09   72 |   83.05   72 |   82.78   73 |   82.21   75  MVC
  73  Pittsburgh              =  82.97    6   2   58.78( 360)    0   0  |    0   0  |   84.30   64 |   80.82   89 |   81.24   83 |   68.34  206  ACC
  74  Georgia Tech            =  82.91    5   5   81.89(  30)    0   1  |    1   4  |   82.85   75 |   82.90   74 |   83.18   69 |   82.04   76  ACC
  75  Louisiana Tech          =  82.87    5   3   72.77( 165)    0   0  |    0   2  |   82.91   73 |   82.96   73 |   82.57   75 |   81.26   84  SUN BELT
  76  Portland                =  82.58    5   2   68.71( 250)    0   0  |    0   1  |   82.64   76 |   82.58   76 |   82.28   77 |   78.15  106  WCC
  77  Seton Hall              =  82.50    5   5   82.61(  26)    0   2  |    0   3  |   82.47   77 |   82.44   77 |   82.76   74 |   82.54   73  BIG EAST
  78  Santa Clara             =  82.34    7   2   75.12( 114)    0   0  |    0   1  |   82.35   79 |   82.33   78 |   82.30   76 |   85.69   53  WCC
  79  Saint Joseph's          =  82.30    4   3   83.62(  19)    0   2  |    0   2  |   82.38   78 |   82.23   80 |   82.07   78 |   82.51   74  A10
  80  Tulane                  =  81.98    7   1   64.39( 322)    0   0  |    0   1  |   82.01   80 |   82.24   79 |   81.36   82 |   79.84   93  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
  81  Creighton               =  81.91    5   3   80.76(  39)    0   1  |    1   1  |   81.83   84 |   82.62   75 |   80.93   88 |   81.76   79  BIG EAST
  82  Murray State            =  81.90    5   4   74.95( 116)    0   0  |    0   1  |   81.97   82 |   81.73   83 |   81.94   79 |   78.93  102  MVC
  83  Missouri                =  81.84    7   3   68.55( 253)    0   0  |    0   0  |   82.00   81 |   81.73   84 |   81.39   81 |   79.60   96  SEC
  84  UNLV                    =  81.84    3   5   84.66(  13)    0   2  |    0   4  |   81.92   83 |   81.85   81 |   81.45   80 |   79.38   99  MOUNTAIN WEST
  85  Abilene Christian       =  81.64    6   1   69.53( 231)    0   1  |    0   1  |   81.75   85 |   81.75   82 |   80.97   87 |   80.84   86  UAC
  86  Temple                  =  81.29    6   1   76.59(  81)    0   0  |    1   0  |   81.36   86 |   81.26   86 |   81.03   86 |   83.24   68  AMERICAN
  87  Loyola Marymount        =  81.27    7   1   69.39( 238)    0   0  |    0   0  |   81.34   87 |   81.42   85 |   80.67   91 |   81.57   81  WCC
  88  Davidson                =  81.10    4   5   73.78( 144)    0   1  |    0   3  |   81.08   89 |   81.25   87 |   80.91   89 |   75.62  122  A10
  89  George Mason            =  81.10    7   4   76.37(  86)    0   1  |    0   1  |   81.11   88 |   81.07   88 |   81.08   84 |   82.77   71  A10
  90  North Dakota State      =  80.61    2   5   79.08(  56)    0   0  |    0   1  |   80.53   93 |   80.56   90 |   81.08   85 |   76.45  115  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
  91  Army                    =  80.57    6   2   76.46(  84)    0   1  |    0   1  |   80.74   90 |   80.55   91 |   79.88   94 |   80.64   87  PATRIOT
  92  Houston                 =  80.53    9   1   60.71( 352)    0   1  |    0   1  |   80.67   91 |   80.26   92 |   80.41   92 |   79.58   97  BIG 12
  93  Gonzaga                 =  80.27    5   4   76.13(  92)    0   0  |    0   1  |   80.16   94 |   80.21   93 |   80.88   90 |   80.44   88  PAC-12
  94  Arkansas                =  80.13    8   1   66.26( 299)    0   0  |    0   0  |   80.64   92 |   79.08   98 |   79.90   93 |   81.55   82  SEC
  95  Marshall                =  79.57    6   2   73.48( 151)    0   2  |    0   2  |   79.59   96 |   79.61   95 |   79.41   98 |   84.08   63  SUN BELT
  96  Georgetown              =  79.40    5   5   70.58( 209)    0   0  |    0   2  |   79.60   95 |   78.95   99 |   79.41   97 |   74.43  138  BIG EAST
  97  Stanford                =  79.35    6   5   80.65(  41)    0   1  |    0   2  |   79.07   98 |   79.87   94 |   79.55   95 |   84.82   60  ACC
  98  Missouri State          =  79.23    6   3   72.54( 171)    0   0  |    0   1  |   79.47   97 |   79.15   97 |   78.33  100 |   78.76  103  CUSA
  99  Colorado State          =  79.14    5   3   65.55( 311)    0   0  |    0   0  |   78.89  100 |   79.51   96 |   79.49   96 |   76.10  118  PAC-12
 100  Monmouth                =  78.67    6   2   69.87( 227)    0   1  |    0   1  |   78.94   99 |   78.69  100 |   77.49  110 |   76.41  116  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 101  Oregon State            =  78.53    4   4   74.74( 124)    0   1  |    0   1  |   78.52  102 |   78.57  101 |   78.48   99 |   77.46  109  PAC-12
 102  Marquette               =  78.21    5   4   75.33( 107)    0   1  |    0   3  |   78.25  103 |   78.31  102 |   77.89  104 |   79.82   94  BIG EAST
 103  Liberty                 =  78.17    3   3   78.43(  60)    0   0  |    0   1  |   78.60  101 |   77.49  112 |   77.62  107 |   74.30  139  CUSA
 104  Arizona                 =  78.12    6   2   76.35(  87)    0   2  |    0   2  |   78.22  104 |   78.21  103 |   77.53  108 |   83.88   65  BIG 12
 105  DePaul                  =  78.02    9   2   65.37( 314)    0   1  |    0   2  |   78.07  106 |   78.09  104 |   77.68  106 |   78.53  104  BIG EAST
 106  Texas State             =  78.01    9   0   60.19( 355)    0   0  |    0   0  |   78.14  105 |   77.99  106 |   77.50  109 |   75.81  121  PAC-12
 107  California Baptist      =  77.79    5   3   73.39( 155)    0   0  |    0   0  |   77.92  107 |   78.07  105 |   76.71  118 |   76.45  114  BIG WEST
 108  Wake Forest             =  77.64    7   3   64.14( 324)    0   0  |    0   1  |   77.72  112 |   77.11  116 |   78.31  101 |   75.27  129  ACC
 109  Fresno State            =  77.64    6   1   71.57( 187)    0   0  |    0   1  |   77.72  110 |   77.59  109 |   77.37  111 |   79.27  100  PAC-12
 110  UC Irvine               =  77.64    5   2   67.27( 271)    0   1  |    0   1  |   77.72  111 |   77.19  114 |   78.10  102 |   78.22  105  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 111  Massachusetts           =  77.63    3   5   80.81(  38)    0   2  |    0   2  |   77.75  108 |   77.53  111 |   77.31  112 |   75.38  128  MAC
 112  Memphis                 =  77.45    6   2   76.84(  79)    0   1  |    1   2  |   77.46  116 |   77.64  108 |   77.04  115 |   80.27   89  AMERICAN
 113  Xavier                  =  77.42    5   3   72.92( 163)    0   0  |    0   0  |   77.56  113 |   77.57  110 |   76.55  119 |   74.72  137  BIG EAST
 114  San Francisco           =  77.42    6   1   70.25( 218)    0   0  |    0   1  |   77.74  109 |   76.75  120 |   77.29  113 |   80.01   91  WCC
 115  UC Santa Barbara        =  77.34    5   2   68.43( 256)    0   0  |    0   1  |   77.55  114 |   77.13  115 |   76.80  117 |   75.47  125  BIG WEST
 116  UC San Diego            =  77.32    4   2   71.53( 189)    0   1  |    0   1  |   77.06  118 |   77.93  107 |   77.28  114 |   76.85  111  BIG WEST
 117  Grand Canyon            =  77.28    6   3   74.29( 130)    0   0  |    1   0  |   77.47  115 |   77.24  113 |   76.52  120 |   79.51   98  MOUNTAIN WEST
 118  Purdue                  =  77.22    6   2   66.72( 288)    0   0  |    0   0  |   77.15  117 |   76.99  117 |   77.95  103 |   81.53   83  BIG TEN
 119  Coastal Carolina        =  76.93    4   3   74.89( 119)    0   0  |    0   2  |   76.99  119 |   76.88  118 |   76.80  116 |   76.30  117  SUN BELT
 120  Texas A&M               =  76.90    8   1   61.74( 346)    0   0  |    0   1  |   76.72  121 |   76.81  119 |   77.88  105 |   85.47   57  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 121  Florida Gulf Coast      =  76.70    3   5   80.53(  42)    0   2  |    0   3  |   76.88  120 |   76.70  121 |   75.92  129 |   71.94  168  ATLANTIC SUN
 122  SMU                     =  76.39    8   3   68.62( 252)    0   0  |    1   1  |   76.42  122 |   76.46  122 |   76.11  124 |   76.04  119  ACC
 123  Southern Indiana        =  76.16    1   7   86.73(   9)    0   2  |    0   3  |   76.33  123 |   75.60  129 |   76.45  121 |   70.71  182  OVC
 124  San Diego State         =  76.12    4   6   74.02( 137)    0   0  |    0   2  |   76.10  125 |   76.19  123 |   76.04  126 |   75.58  123  PAC-12
 125  UIC                     =  76.07    7   2   70.16( 219)    0   1  |    0   2  |   76.03  126 |   76.16  124 |   76.10  125 |   77.72  107  MVC
 126  St. Thomas              =  76.00    4   3   75.14( 113)    0   0  |    0   1  |   76.01  127 |   75.96  125 |   76.02  127 |   73.78  144  SUMMIT
 127  Middle Tennessee        =  75.94    6   3   76.07(  93)    0   1  |    0   1  |   75.85  128 |   75.91  126 |   76.38  122 |   78.98  101  CUSA
 128  Northwestern            =  75.84    5   5   73.85( 142)    0   0  |    0   1  |   75.82  129 |   75.84  127 |   75.93  128 |   74.93  135  BIG TEN
 129  Toledo                  =  75.69    5   3   73.78( 145)    0   2  |    0   2  |   75.74  130 |   75.75  128 |   75.34  131 |   76.55  113  MAC
 130  High Point              =  75.55    4   5   72.01( 180)    0   0  |    0   0  |   76.25  124 |   74.22  140 |   75.01  134 |   71.24  175  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 131  North Texas             =  75.43    4   2   66.81( 282)    0   1  |    0   1  |   75.31  131 |   75.23  130 |   76.31  123 |   77.64  108  AMERICAN
 132  Ball State              =  75.21    2   6   83.76(  18)    0   3  |    0   3  |   75.21  132 |   74.90  132 |   75.80  130 |   74.77  136  MAC
 133  Northern Colorado       =  75.09    3   3   80.23(  48)    0   1  |    0   2  |   75.16  133 |   74.82  134 |   75.24  132 |   75.45  126  BIG SKY
 134  Belmont                 =  74.98    3   7   82.52(  27)    0   2  |    0   4  |   75.00  135 |   75.02  131 |   74.79  135 |   75.13  132  MVC
 135  Lehigh                  =  74.89    4   5   77.44(  73)    0   1  |    0   1  |   75.07  134 |   74.82  133 |   74.23  138 |   72.58  159  PATRIOT
 136  Jacksonville            =  74.81    1   3   80.50(  43)    0   0  |    0   1  |   74.90  136 |   74.73  136 |   74.55  136 |   71.95  167  ATLANTIC SUN
 137  Tulsa                   =  74.63    5   2   60.08( 356)    1   0  |    1   0  |   74.45  138 |   74.78  135 |   75.11  133 |   73.33  152  AMERICAN
 138  Washington State        =  74.35    2   6   83.56(  20)    0   1  |    0   3  |   74.77  137 |   73.87  145 |   73.43  149 |   69.31  195  PAC-12
 139  George Washington       =  74.28    4   4   73.60( 147)    0   0  |    0   1  |   74.36  140 |   74.37  137 |   73.75  145 |   73.38  151  A10
 140  Pepperdine              =  74.25    3   4   73.42( 154)    0   0  |    0   0  |   74.28  141 |   74.21  141 |   74.17  139 |   71.99  164  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 141  UC Davis                =  74.21    4   5   74.11( 133)    0   0  |    0   0  |   74.19  142 |   74.35  138 |   74.04  141 |   72.12  163  MOUNTAIN WEST
 142  Eastern Washington      =  74.20    3   3   75.81(  97)    0   0  |    0   0  |   74.37  139 |   73.90  144 |   74.00  143 |   71.11  178  BIG SKY
 143  Southern Miss           =  74.17    6   2   66.81( 283)    0   0  |    0   1  |   74.11  143 |   74.23  139 |   74.33  137 |   75.49  124  SUN BELT
 144  Cincinnati              =  73.97    5   4   69.89( 226)    0   0  |    0   1  |   73.98  144 |   73.93  143 |   74.01  142 |   75.40  127  BIG 12
 145  South Dakota            =  73.92    4   3   67.89( 263)    0   0  |    0   0  |   73.90  145 |   74.06  142 |   73.72  146 |   73.26  154  SUMMIT
 146  UTSA                    =  73.79    4   3   72.31( 173)    0   0  |    0   0  |   73.74  146 |   73.73  146 |   74.13  140 |   75.24  130  AMERICAN
 147  UCF                     =  73.67    9   3   65.82( 304)    0   0  |    0   0  |   73.61  148 |   73.73  147 |   73.85  144 |   77.30  110  BIG 12
 148  Dayton                  =  73.66    4   4   76.32(  88)    0   0  |    0   1  |   73.73  147 |   73.62  148 |   73.45  148 |   73.53  149  A10
 149  Binghamton              =  73.48    6   4   75.18( 111)    0   0  |    0   0  |   73.45  149 |   73.44  149 |   73.68  147 |   75.95  120  AM. EAST
 150  Youngstown State        =  73.30    3   3   68.80( 249)    0   0  |    0   1  |   73.35  150 |   73.44  150 |   72.79  155 |   70.19  186  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 151  Idaho State             =  73.23    5   4   72.39( 172)    0   0  |    0   1  |   73.22  151 |   73.27  151 |   73.16  151 |   73.76  145  BIG SKY
 152  Elon                    =  73.10    4   3   73.35( 156)    0   0  |    0   1  |   73.20  152 |   73.04  153 |   72.79  154 |   71.62  170  CAA
 153  Ohio                    =  73.09    3   2   75.95(  95)    0   0  |    0   1  |   73.09  153 |   73.11  152 |   73.04  152 |   75.23  131  MAC
 154  New Mexico              =  72.80    2   5   75.58(  99)    0   0  |    0   2  |   72.71  157 |   72.78  155 |   73.24  150 |   70.79  181  MOUNTAIN WEST
 155  Towson                  =  72.78    4   4   77.49(  72)    0   2  |    0   3  |   72.91  154 |   72.85  154 |   72.12  158 |   71.11  177  CAA
 156  VCU                     =  72.73    5   4   67.18( 273)    0   1  |    0   2  |   72.91  155 |   72.54  158 |   72.34  156 |   69.33  194  A10
 157  La Salle                =  72.72    3   4   80.00(  52)    0   0  |    1   1  |   72.72  156 |   72.64  156 |   72.86  153 |   75.07  133  A10
 158  App State               =  72.54    5   3   71.29( 196)    0   0  |    0   0  |   72.65  158 |   72.62  157 |   71.88  162 |   73.80  143  SUN BELT
 159  Stony Brook             =  72.14    5   1   66.36( 297)    0   0  |    0   0  |   72.18  161 |   72.25  159 |   71.78  163 |   73.16  155  CAA
 160  Sacramento State        =  72.05    4   3   65.63( 309)    0   0  |    0   0  |   72.47  159 |   71.35  167 |   71.56  168 |   68.91  199  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 161  UMBC                    =  72.05    4   5   69.00( 241)    0   0  |    0   0  |   72.20  160 |   71.97  161 |   71.53  169 |   67.62  212  AM. EAST
 162  Troy                    =  71.85    2   5   77.25(  76)    0   1  |    0   2  |   71.75  162 |   71.97  162 |   72.08  160 |   74.14  141  SUN BELT
 163  Austin Peay             =  71.72    3   2   63.70( 332)    0   0  |    0   0  |   71.71  163 |   71.80  163 |   71.63  167 |   69.83  191  UAC
 164  Southern Utah           =  71.69    2   4   72.99( 161)    0   0  |    0   0  |   71.67  165 |   72.06  160 |   71.09  175 |   66.69  216  BIG SKY
 165  Boise State             =  71.68    4   3   65.76( 306)    0   0  |    0   0  |   71.61  166 |   71.60  165 |   72.10  159 |   71.99  165  PAC-12
 166  East Tennessee State    =  71.61    6   3   68.41( 257)    0   1  |    0   2  |   71.70  164 |   71.71  164 |   71.00  176 |   72.44  160  SOCON
 167  Charleston              =  71.50    4   2   70.55( 211)    0   1  |    0   2  |   71.38  167 |   71.32  169 |   72.32  157 |   79.63   95  CAA
 168  Providence              =  71.39    3   6   69.57( 230)    0   1  |    0   1  |   71.31  169 |   71.30  170 |   71.95  161 |   67.33  213  BIG EAST
 169  Drexel                  =  71.34    4   4   72.26( 175)    0   0  |    0   1  |   71.32  168 |   71.48  166 |   71.18  173 |   71.06  179  CAA
 170  Northern Iowa           =  71.30    1   7   82.94(  23)    0   1  |    0   3  |   71.24  170 |   71.33  168 |   71.51  171 |   69.76  192  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 171  Central Arkansas        =  71.30    2   4   74.07( 135)    0   1  |    0   1  |   71.23  171 |   71.29  171 |   71.63  166 |   69.54  193  UAC
 172  Hawai'i                 =  71.24    2   7   79.96(  53)    0   0  |    0   3  |   71.18  172 |   71.15  172 |   71.65  165 |   71.94  169  MOUNTAIN WEST
 173  Radford                 =  71.04    4   3   74.44( 129)    0   1  |    0   2  |   71.09  173 |   71.09  173 |   70.74  179 |   73.57  147  BIG SOUTH
 174  Boston College          =  71.03    5   5   70.49( 214)    0   0  |    0   2  |   70.99  174 |   70.95  175 |   71.38  172 |   69.94  188  ACC
 175  Eastern Kentucky        =  70.98    5   2   62.63( 341)    0   0  |    0   0  |   70.93  175 |   71.01  174 |   71.16  174 |   73.89  142  UAC
 176  Sam Houston             =  70.96    3   2   72.23( 178)    0   0  |    0   0  |   70.90  176 |   70.81  178 |   71.52  170 |   72.81  156  CUSA
 177  Utah Valley             =  70.88    3   3   75.20( 110)    0   0  |    0   1  |   70.88  177 |   70.86  176 |   70.87  178 |   71.97  166  BIG WEST
 178  Howard                  =  70.81    2   7   76.00(  94)    0   0  |    0   1  |   70.88  178 |   70.84  177 |   70.48  182 |   67.23  214  MEAC
 179  Arkansas State          =  70.60    2   6   70.35( 216)    0   0  |    0   0  |   70.44  181 |   70.40  180 |   71.66  164 |   68.60  205  SUN BELT
 180  Furman                  =  70.52    4   4   67.20( 272)    0   0  |    0   0  |   70.59  179 |   70.13  184 |   70.95  177 |   65.79  230  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 181  Maine                   =  70.51    4   5   77.38(  74)    0   2  |    0   3  |   70.52  180 |   70.51  179 |   70.43  183 |   73.38  150  AM. EAST
 182  Vermont                 =  70.38    5   4   69.94( 224)    0   0  |    0   1  |   70.36  182 |   70.23  182 |   70.71  180 |   74.95  134  AM. EAST
 183  Holy Cross              =  70.18    4   4   73.49( 150)    0   0  |    0   0  |   70.16  184 |   70.19  183 |   70.24  185 |   72.18  162  PATRIOT
 184  San Diego               =  70.17    5   4   71.32( 194)    0   0  |    0   1  |   70.31  183 |   70.36  181 |   69.17  199 |   69.83  190  WCC
 185  Southern Illinois       =  70.08    6   2   65.18( 316)    0   0  |    0   1  |   70.08  185 |   69.96  187 |   70.30  184 |   71.35  172  MVC
 186  New Mexico State        =  69.94    5   4   68.95( 245)    0   0  |    0   0  |   70.04  186 |   70.07  185 |   69.29  196 |   66.43  219  CUSA
 187  Chattanooga             =  69.87    4   3   67.13( 276)    0   0  |    0   0  |   69.80  188 |   70.00  186 |   69.97  187 |   68.86  200  SOCON
 188  Bradley                 =  69.69    4   5   71.97( 181)    0   0  |    0   2  |   69.72  189 |   69.73  188 |   69.49  190 |   70.12  187  MVC
 189  Fairleigh Dickinson     =  69.65    4   5   82.10(  28)    0   4  |    0   4  |   70.02  187 |   69.04  199 |   69.22  197 |   72.66  158  NEC
 190  William & Mary          =  69.44    5   2   67.53( 268)    0   0  |    0   1  |   69.46  192 |   69.40  194 |   69.42  192 |   73.64  146  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 191  Duquesne                =  69.44    7   1   65.76( 305)    0   1  |    0   1  |   69.35  193 |   69.48  192 |   69.70  189 |   76.76  112  A10
 192  Georgia Southern        =  69.43    1   6   68.38( 258)    0   0  |    0   0  |   69.21  195 |   69.28  197 |   70.69  181 |   66.08  224  SUN BELT
 193  Pacific                 =  69.42    3   5   75.57( 100)    0   1  |    0   1  |   69.51  190 |   69.33  195 |   69.21  198 |   69.85  189  WCC
 194  Western Illinois        =  69.40    4   2   63.55( 336)    0   1  |    0   1  |   69.08  196 |   69.73  189 |   70.14  186 |   73.56  148  OVC
 195  North Florida           =  69.40    5   2   71.09( 201)    0   0  |    0   0  |   69.48  191 |   69.57  191 |   68.72  204 |   71.33  173  ATLANTIC SUN
 196  Longwood                =  69.29    3   3   74.90( 118)    0   0  |    0   0  |   69.27  194 |   69.29  196 |   69.41  193 |   72.73  157  BIG SOUTH
 197  Robert Morris           =  69.15    4   5   71.37( 190)    0   0  |    0   1  |   69.08  197 |   69.23  198 |   69.32  195 |   68.63  204  HORIZON
 198  Saint Louis             =  69.10    6   4   68.18( 261)    0   0  |    0   0  |   68.98  198 |   69.46  193 |   68.89  200 |   70.37  183  A10
 199  Purdue Fort Wayne       =  69.00    4   4   69.69( 229)    0   0  |    0   0  |   68.88  199 |   68.87  201 |   69.79  188 |   71.21  176  HORIZON
 200  Charlotte               =  68.95    3   5   73.44( 152)    0   0  |    0   0  |   68.86  200 |   68.96  200 |   69.35  194 |   71.52  171  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 201  Old Dominion            =  68.84    3   6   73.53( 149)    0   0  |    0   2  |   68.75  202 |   68.73  203 |   69.44  191 |   70.79  180  SUN BELT
 202  Navy                    =  68.77    5   4   72.26( 176)    0   1  |    0   1  |   68.76  201 |   68.86  202 |   68.64  205 |   74.16  140  PATRIOT
 203  Bryant                  =  68.66    6   1   61.76( 345)    0   0  |    0   0  |   68.38  203 |   69.62  190 |   68.07  206 |   72.36  161  AM. EAST
 204  Eastern Michigan        =  68.35    0   7   84.38(  16)    0   2  |    0   3  |   68.27  205 |   68.23  205 |   68.87  201 |   63.76  259  MAC
 205  Air Force               =  68.24    2   6   69.52( 232)    0   0  |    0   0  |   68.33  204 |   68.28  204 |   67.78  210 |   63.28  262  MOUNTAIN WEST
 206  UAB                     =  67.95    2   4   69.97( 223)    0   0  |    0   1  |   67.86  208 |   68.17  206 |   67.95  208 |   66.30  221  AMERICAN
 207  Penn State              =  67.93    1   8   79.72(  55)    0   1  |    0   2  |   67.82  209 |   67.73  208 |   68.76  203 |   69.25  197  BIG TEN
 208  Montana                 =  67.90    2   4   78.57(  59)    0   0  |    0   1  |   67.87  207 |   67.88  207 |   68.02  207 |   65.84  228  BIG SKY
 209  UT Arlington            =  67.52    3   4   66.91( 278)    0   1  |    0   1  |   67.87  206 |   66.52  215 |   67.83  209 |   65.17  241  UAC
 210  Florida Atlantic        =  67.46    3   5   73.44( 153)    0   1  |    0   2  |   67.68  210 |   67.39  210 |   66.64  216 |   65.88  227  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 211  East Texas A&M          =  67.41    3   5   73.89( 140)    0   1  |    0   1  |   67.46  211 |   67.43  209 |   67.11  213 |   64.72  247  SOUTHLAND
 212  Stephen F. Austin       =  67.39    1   3   71.81( 183)    0   0  |    0   0  |   67.37  212 |   66.68  214 |   68.78  202 |   67.70  211  SOUTHLAND
 213  Western Kentucky        =  67.03    3   3   68.63( 251)    0   1  |    0   1  |   67.12  213 |   67.09  211 |   66.55  217 |   65.37  237  CUSA
 214  Cleveland State         =  66.96    4   4   66.73( 287)    0   0  |    0   0  |   66.80  215 |   67.01  212 |   67.51  211 |   68.85  201  HORIZON
 215  Western Michigan        =  66.91    3   4   71.17( 199)    0   0  |    0   1  |   67.11  214 |   66.34  217 |   67.17  212 |   66.14  223  MAC
 216  Delaware                =  66.78    3   6   73.68( 146)    0   0  |    0   3  |   66.69  216 |   66.87  213 |   66.96  214 |   62.91  268  CUSA
 217  North Alabama           =  66.37    3   3   80.42(  46)    0   1  |    0   3  |   66.34  217 |   66.50  216 |   66.26  221 |   70.22  185  UAC
 218  Siena                   =  66.24    6   4   66.17( 300)    0   0  |    0   1  |   66.28  218 |   66.32  218 |   65.94  224 |   67.93  209  METRO
 219  Brown                   =  66.08    4   6   66.82( 281)    0   1  |    0   1  |   65.94  220 |   65.96  219 |   66.86  215 |   66.42  220  IVY
 220  Bowling Green           =  65.82    3   5   67.74( 265)    0   0  |    0   0  |   65.95  219 |   65.73  222 |   65.44  231 |   65.25  240  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 221  Florida International   =  65.72    2   4   66.74( 286)    0   0  |    0   1  |   65.63  225 |   65.58  228 |   66.41  220 |   65.16  242  CUSA
 222  Drake                   =  65.71    3   6   71.26( 197)    0   1  |    0   2  |   65.71  222 |   65.77  220 |   65.62  230 |   65.14  243  MVC
 223  Oakland                 =  65.68    3   4   78.28(  64)    0   1  |    0   2  |   65.68  223 |   65.65  226 |   65.71  228 |   68.03  208  HORIZON
 224  UNC Wilmington          =  65.68    3   2   59.46( 358)    0   0  |    0   0  |   65.81  221 |   65.74  221 |   65.01  235 |   59.91  296  CAA
 225  Lamar                   =  65.61    1   6   77.83(  67)    0   0  |    0   0  |   65.39  228 |   65.70  224 |   66.43  219 |   65.31  239  SOUTHLAND
 226  East Carolina           =  65.55    3   5   73.30( 157)    0   0  |    0   1  |   65.36  229 |   65.51  230 |   66.47  218 |   69.28  196  AMERICAN
 227  Milwaukee               =  65.55    3   7   72.69( 168)    0   0  |    0   1  |   65.63  224 |   65.62  227 |   65.06  234 |   63.07  264  HORIZON
 228  Hofstra                 =  65.51    2   3   72.01( 179)    0   0  |    0   0  |   65.52  227 |   65.56  229 |   65.35  232 |   65.06  244  CAA
 229  Iona                    =  65.49    4   5   66.49( 295)    0   1  |    0   1  |   65.53  226 |   65.68  225 |   64.98  236 |   62.99  266  METRO
 230  Lindenwood              =  65.32    1   8   72.87( 164)    0   1  |    0   1  |   64.96  237 |   65.73  223 |   66.06  222 |   63.93  256  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 231  McNeese                 =  65.30    1   7   76.50(  83)    0   1  |    0   1  |   65.21  232 |   65.12  236 |   66.03  223 |   67.88  210  SOUTHLAND
 232  Tarleton State          =  65.25    2   4   72.25( 177)    0   2  |    0   2  |   65.28  230 |   65.33  232 |   64.98  237 |   64.48  250  UAC
 233  Akron                   =  65.22    2   7   81.56(  33)    0   2  |    0   3  |   65.27  231 |   65.35  231 |   64.80  241 |   62.31  271  MAC
 234  St. Bonaventure         =  65.18    4   3   64.34( 323)    0   0  |    0   0  |   65.15  233 |   65.19  234 |   65.25  233 |   67.15  215  A10
 235  Loyola Chicago          =  65.15    3   6   71.15( 200)    0   0  |    0   0  |   65.00  235 |   65.07  237 |   65.92  226 |   65.45  235  A10
 236  Nicholls                =  65.09    2   5   70.53( 212)    0   0  |    0   2  |   65.12  234 |   65.14  235 |   64.88  239 |   61.11  285  SOUTHLAND
 237  Kent State              =  64.90    1   6   70.75( 207)    0   0  |    0   1  |   64.56  242 |   65.27  233 |   65.66  229 |   65.33  238  MAC
 238  Yale                    =  64.87    4   2   60.91( 348)    0   0  |    0   0  |   64.87  238 |   64.91  238 |   64.83  240 |   64.44  251  IVY
 239  UTEP                    =  64.85    5   3   62.83( 340)    0   0  |    0   0  |   64.83  239 |   64.84  239 |   64.95  238 |   65.83  229  MOUNTAIN WEST
 240  Kansas City             =  64.84    2   6   74.08( 134)    0   1  |    0   1  |   64.99  236 |   64.70  240 |   64.44  245 |   62.58  270  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 241  UL Monroe               =  64.74    1   7   69.00( 242)    0   0  |    0   1  |   64.57  241 |   64.55  241 |   65.84  227 |   61.06  286  SUN BELT
 242  Cal State Fullerton     =  64.65    3   3   70.58( 210)    0   0  |    0   0  |   64.47  243 |   64.38  244 |   65.93  225 |   69.11  198  BIG WEST
 243  North Carolina A&T      =  64.57    1   6   77.56(  70)    0   1  |    0   1  |   64.70  240 |   64.54  242 |   64.12  248 |   63.21  263  CAA
 244  Loyola Maryland         =  64.45    3   4   64.60( 321)    0   0  |    0   0  |   64.40  244 |   64.44  243 |   64.70  242 |   62.29  272  PATRIOT
 245  Indiana State           =  64.06    6   3   59.93( 357)    0   0  |    0   0  |   64.09  245 |   64.05  247 |   63.95  252 |   65.38  236  MVC
 246  Oral Roberts            =  64.05    1   7   90.15(   6)    0   3  |    0   4  |   63.85  247 |   64.23  245 |   64.59  243 |   63.89  257  SUMMIT
 247  IU Indianapolis         =  63.97    3   4   66.91( 279)    0   0  |    0   0  |   63.93  246 |   63.99  249 |   64.10  249 |   64.62  249  HORIZON
 248  NJIT                    =  63.86    6   3   60.97( 347)    0   0  |    0   0  |   63.81  248 |   63.88  250 |   64.03  251 |   68.65  203  AM. EAST
 249  Wichita State           =  63.76    3   5   69.40( 237)    0   1  |    0   1  |   63.70  249 |   63.84  252 |   63.90  253 |   64.18  254  AMERICAN
 250  Tennessee Tech          =  63.75    3   5   71.05( 202)    0   0  |    0   1  |   63.50  251 |   64.00  248 |   64.37  246 |   66.54  217  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 251  Weber State             =  63.65    3   3   62.29( 342)    0   0  |    0   0  |   63.54  250 |   63.64  254 |   64.16  247 |   64.24  253  BIG SKY
 252  UAlbany                 =  63.62    6   2   60.85( 350)    0   0  |    0   1  |   63.45  252 |   63.56  255 |   64.49  244 |   73.31  153  AM. EAST
 253  Southern                =  63.61    0   8   96.81(   2)    0   3  |    0   6  |   63.28  255 |   64.11  246 |   64.06  250 |   65.72  231  SWAC
 254  Seattle U               =  63.33    4   4   65.31( 315)    0   1  |    0   1  |   63.28  254 |   63.85  251 |   62.58  262 |   61.17  284  WCC
 255  Quinnipiac              =  63.26    2   6   66.78( 284)    0   0  |    0   1  |   63.00  257 |   63.53  256 |   63.85  254 |   64.98  245  METRO
 256  Detroit Mercy           =  63.22    4   5   66.76( 285)    0   2  |    0   2  |   63.38  253 |   63.28  257 |   62.43  267 |   61.20  283  HORIZON
 257  New Hampshire           =  63.16    4   4   59.00( 359)    0   0  |    0   0  |   63.26  256 |   62.94  259 |   63.11  256 |   60.59  291  AM. EAST
 258  Nevada                  =  62.90    1   7   72.55( 170)    0   0  |    0   0  |   62.88  259 |   62.80  260 |   63.14  255 |   61.37  280  MOUNTAIN WEST
 259  Louisiana               =  62.82    4   5   65.96( 302)    0   0  |    0   0  |   62.89  258 |   62.96  258 |   62.24  272 |   61.24  282  SUN BELT
 260  Samford                 =  62.77    2   5   80.92(  36)    0   0  |    0   2  |   62.74  260 |   62.76  261 |   62.97  257 |   65.50  234  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 261  Incarnate Word          =  62.37    2   5   75.52( 102)    0   0  |    0   0  |   62.41  261 |   62.18  265 |   62.56  264 |   65.97  226  SOUTHLAND
 262  Utah State              =  62.31    2   7   82.84(  24)    0   2  |    0   3  |   62.11  263 |   62.61  262 |   62.59  260 |   64.40  252  PAC-12
 263  UT Rio Grande Valley    =  62.18    0   8   78.38(  63)    0   0  |    0   0  |   62.14  262 |   62.16  266 |   62.36  268 |   60.77  289  SOUTHLAND
 264  Little Rock             =  62.14    2   6   75.47( 103)    0   1  |    0   1  |   61.90  270 |   62.60  263 |   62.35  270 |   65.61  232  UAC
 265  Cal State Northridge    =  62.13    2   4   73.53( 148)    0   0  |    0   0  |   62.04  266 |   62.13  267 |   62.52  266 |   64.80  246  BIG WEST
 266  Bucknell                =  62.09    3   6   63.29( 338)    0   0  |    0   0  |   62.00  269 |   62.21  264 |   62.29  271 |   59.35  303  PATRIOT
 267  Wyoming                 =  62.06    3   5   74.81( 122)    0   0  |    0   1  |   62.05  265 |   61.69  276 |   62.76  258 |   68.79  202  MOUNTAIN WEST
 268  Sacred Heart            =  62.05    1   7   68.45( 255)    0   1  |    0   2  |   62.04  267 |   61.99  270 |   62.18  273 |   54.05  335  METRO
 269  SIU Edwardsville        =  61.97    2   4   65.92( 303)    0   0  |    0   0  |   62.02  268 |   62.00  269 |   61.71  276 |   61.97  276  OVC
 270  San José State          =  61.95    3   5   75.39( 105)    0   2  |    0   3  |   62.06  264 |   62.02  268 |   61.37  279 |   62.09  274  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 271  Hampton                 =  61.95    1   5   73.12( 159)    0   0  |    0   0  |   61.30  282 |   63.80  253 |   61.31  280 |   59.00  306  CAA
 272  Mercer                  =  61.94    5   2   61.99( 343)    0   0  |    0   1  |   61.85  271 |   61.95  272 |   62.35  269 |   68.13  207  SOCON
 273  Saint Mary's            =  61.86    1   7   71.33( 193)    0   0  |    0   0  |   61.72  274 |   61.79  273 |   62.60  259 |   62.74  269  WCC
 274  Alabama A&M             =  61.80    2   5   81.00(  35)    0   1  |    0   3  |   61.66  276 |   61.71  275 |   62.58  261 |   65.50  233  SWAC
 275  Stetson                 =  61.80    2   7   75.42( 104)    0   1  |    0   3  |   61.71  275 |   61.61  279 |   62.53  265 |   63.72  260  ATLANTIC SUN
 276  Norfolk State           =  61.78    3   4   75.89(  96)    0   1  |    0   2  |   61.63  278 |   61.99  271 |   62.03  274 |   71.27  174  MEAC
 277  Marist                  =  61.62    2   7   68.81( 248)    0   0  |    0   0  |   61.65  277 |   61.65  278 |   61.43  278 |   59.36  302  METRO
 278  Dartmouth               =  61.62    4   2   60.90( 349)    0   0  |    0   0  |   61.73  273 |   61.74  274 |   60.93  283 |   63.03  265  IVY
 279  Northern Arizona        =  61.60    0   6   82.06(  29)    0   1  |    0   2  |   61.75  272 |   61.68  277 |   60.79  284 |   60.61  290  BIG SKY
 280  Jackson State           =  61.56    1   5   76.97(  78)    0   0  |    0   1  |   61.54  279 |   61.53  280 |   61.73  275 |   59.55  300  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 281  Northeastern            =  61.31    3   5   63.66( 333)    0   0  |    0   0  |   61.33  281 |   61.46  281 |   60.95  282 |   59.40  301  CAA
 282  Buffalo                 =  61.29    4   5   67.13( 275)    0   0  |    0   1  |   61.37  280 |   61.26  282 |   61.03  281 |   62.09  273  MAC
 283  Omaha                   =  61.02    3   5   73.14( 158)    0   1  |    0   1  |   61.17  283 |   61.26  283 |   59.92  298 |   59.32  304  SUMMIT
 284  Central Michigan        =  61.00    1   7   86.45(  10)    0   2  |    0   4  |   60.74  288 |   60.78  286 |   62.56  263 |   70.22  184  MAC
 285  Western Carolina        =  60.95    5   2   58.10( 361)    0   0  |    0   0  |   61.04  284 |   61.04  284 |   60.43  288 |   60.15  292  SOCON
 286  Wofford                 =  60.90    3   5   70.82( 206)    0   0  |    0   1  |   60.77  286 |   60.82  285 |   61.60  277 |   64.64  248  SOCON
 287  Morehead State          =  60.72    0   9   70.83( 205)    0   2  |    0   2  |   60.78  285 |   60.77  287 |   60.40  289 |   55.45  329  OVC
 288  Canisius                =  60.61    4   5   66.50( 294)    0   0  |    0   1  |   60.77  287 |   60.53  289 |   60.04  296 |   60.08  293  METRO
 289  Winthrop                =  60.33    2   5   70.85( 204)    0   0  |    0   1  |   60.26  289 |   60.52  290 |   60.24  293 |   57.10  316  BIG SOUTH
 290  Long Island University  =  60.21    2   6   74.16( 131)    0   0  |    0   0  |   60.09  292 |   60.41  291 |   60.36  290 |   59.56  299  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 291  Fordham                 =  60.20    3   5   64.04( 326)    0   1  |    0   1  |   60.12  290 |   60.31  292 |   60.33  291 |   61.45  279  A10
 292  Jacksonville State      =  60.19    1   5   67.34( 269)    0   0  |    0   0  |   59.95  294 |   60.60  288 |   60.46  287 |   62.94  267  CUSA
 293  Portland State          =  60.03    0   9   74.03( 136)    0   0  |    0   0  |   60.10  291 |   60.08  293 |   59.64  302 |   53.85  338  BIG SKY
 294  Cal State Bakersfield   =  59.95    1   5   80.47(  44)    0   1  |    0   2  |   60.03  293 |   59.82  297 |   59.86  300 |   59.99  294  BIG WEST
 295  Grambling               =  59.93    1   7   77.28(  75)    0   0  |    0   2  |   59.87  295 |   59.86  295 |   60.30  292 |   58.73  307  SWAC
 296  UNC Greensboro          =  59.85    3   4   60.24( 354)    0   0  |    0   2  |   59.79  296 |   59.78  298 |   60.21  294 |   59.69  298  SOCON
 297  Denver                  =  59.85    1   6   74.81( 121)    0   1  |    0   2  |   59.75  297 |   59.64  300 |   60.64  286 |   59.94  295  WCC
 298  Northwestern State      =  59.79    2   5   80.83(  37)    0   2  |    0   2  |   59.62  299 |   60.07  294 |   60.02  297 |   66.03  225  SOUTHLAND
 299  Northern Illinois       =  59.63    3   5   64.89( 318)    0   0  |    0   0  |   59.67  298 |   59.76  299 |   59.27  305 |   60.81  288  HORIZON
 300  UC Riverside            =  59.51    0   6   73.90( 139)    0   0  |    0   0  |   59.30  301 |   59.34  302 |   60.70  285 |   59.91  297  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 301  Campbell                =  59.50    2   8   69.38( 239)    0   0  |    0   1  |   59.39  300 |   59.40  301 |   60.21  295 |   61.66  278  CAA
 302  South Alabama           =  59.24    2   6   66.61( 291)    0   0  |    0   0  |   58.87  306 |   59.84  296 |   59.71  301 |   62.04  275  SUN BELT
 303  Cornell                 =  59.21    4   5   63.75( 331)    0   1  |    0   2  |   59.09  304 |   59.28  304 |   59.58  303 |   61.90  277  IVY
 304  Bethune-Cookman         =  59.10    3   4   63.75( 330)    0   0  |    0   1  |   59.17  302 |   59.30  303 |   58.46  310 |   56.46  318  SWAC
 305  South Carolina Upstate  =  58.94    4   3   63.49( 337)    0   0  |    0   1  |   59.07  305 |   58.88  306 |   58.51  307 |   60.91  287  BIG SOUTH
 306  Southeast Missouri Stat =  58.94    2   8   76.24(  90)    0   2  |    0   2  |   59.16  303 |   57.92  311 |   59.88  299 |   63.86  258  OVC
 307  West Georgia            =  58.92    5   2   54.75( 362)    0   0  |    0   1  |   58.76  307 |   58.98  305 |   59.49  304 |   66.30  222  UAC
 308  UT Martin               =  58.34    2   6   80.75(  40)    0   0  |    0   3  |   58.26  308 |   58.19  308 |   58.99  306 |   66.52  218  OVC
 309  Northern Kentucky       =  58.11    1   7   77.57(  69)    0   2  |    0   2  |   57.80  312 |   58.78  307 |   58.23  312 |   63.94  255  HORIZON
 310  Arkansas-Pine Bluff     =  57.96    1   7   79.78(  54)    0   0  |    0   1  |   58.08  309 |   57.83  313 |   57.67  315 |   56.70  317  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 311  Lipscomb                =  57.91    1   6   75.34( 106)    0   1  |    0   2  |   57.74  313 |   57.98  310 |   58.47  309 |   59.04  305  ATLANTIC SUN
 312  Eastern Illinois        =  57.90    1   9   78.11(  65)    0   1  |    0   2  |   58.00  310 |   58.05  309 |   57.15  317 |   56.09  322  OVC
 313  Utah Tech               =  57.85    1   5   71.30( 195)    0   0  |    0   0  |   57.84  311 |   57.80  314 |   58.01  313 |   61.34  281  BIG SKY
 314  Georgia State           =  57.74    0   8   69.50( 234)    0   1  |    0   1  |   57.63  315 |   57.68  315 |   58.32  311 |   55.77  326  SUN BELT
 315  Wright State            =  57.46    0   7   69.44( 235)    0   1  |    0   1  |   57.49  316 |   57.48  316 |   57.31  316 |   53.90  336  HORIZON
 316  Kennesaw State          =  57.43    2   4   69.41( 236)    0   0  |    0   1  |   57.01  318 |   57.84  312 |   58.48  308 |   63.67  261  CUSA
 317  Lafayette               =  57.42    1   7   63.84( 329)    0   0  |    0   2  |   57.74  314 |   56.43  323 |   57.89  314 |   53.79  339  PATRIOT
 318  Mercyhurst              =  57.20    1   7   66.64( 290)    0   1  |    0   1  |   57.29  317 |   57.34  317 |   56.60  321 |   52.56  342  NEC
 319  Valparaiso              =  56.89    1   7   71.19( 198)    0   1  |    0   1  |   56.90  319 |   56.96  320 |   56.70  320 |   51.88  347  MVC
 320  Boston University       =  56.62    1   7   61.87( 344)    0   0  |    0   0  |   56.51  321 |   56.66  322 |   57.05  318 |   54.33  334  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 321  American University     =  56.58    0   7   69.52( 233)    0   0  |    0   0  |   56.53  320 |   56.68  321 |   56.59  322 |   52.12  346  PATRIOT
 322  Texas A&M-Corpus Christ =  56.48    2   3   75.20( 109)    0   1  |    0   1  |   56.22  324 |   57.17  319 |   56.32  323 |   57.26  315  SOUTHLAND
 323  Maryland Eastern Shore  =  56.39    0  10   84.43(  15)    0   0  |    0   4  |   56.25  323 |   56.40  324 |   56.96  319 |   58.53  308  MEAC
 324  Manhattan               =  56.33    2   6   63.17( 339)    0   0  |    0   0  |   56.16  325 |   57.19  318 |   55.48  329 |   57.58  312  METRO
 325  Coppin State            =  56.17    1   8   78.40(  62)    0   2  |    0   3  |   56.27  322 |   56.19  325 |   55.67  326 |   58.49  309  MEAC
 326  Rider                   =  55.84    2   5   64.12( 325)    0   0  |    0   0  |   55.89  326 |   55.92  326 |   55.50  328 |   55.56  328  METRO
 327  Alabama State           =  55.44    0   5   74.58( 128)    0   0  |    0   1  |   55.34  328 |   55.42  328 |   55.96  324 |   55.86  324  SWAC
 328  Queens University       =  55.29    2   5   66.34( 298)    0   1  |    0   2  |   55.34  327 |   55.33  330 |   55.03  330 |   55.93  323  ATLANTIC SUN
 329  SE Louisiana            =  55.25    2   5   89.89(   7)    0   3  |    0   3  |   55.07  330 |   55.41  329 |   55.73  325 |   57.33  314  SOUTHLAND
 330  Evansville              =  55.09    1   8   68.92( 246)    0   1  |    0   1  |   54.79  331 |   55.56  327 |   55.52  327 |   57.33  313  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 331  Tennessee State         =  54.96    2   6   68.53( 254)    0   2  |    0   2  |   55.25  329 |   54.38  332 |   54.77  332 |   54.69  332  OVC
 332  New Haven               =  54.69    2   6   65.42( 312)    0   1  |    0   1  |   54.70  332 |   54.79  331 |   54.48  333 |   53.02  340  NEC
 333  Merrimack               =  53.73    0   8   71.34( 192)    0   0  |    0   1  |   53.51  333 |   53.57  333 |   54.98  331 |   56.22  319  METRO
 334  Houston Christian       =  53.41    0   7   78.93(  58)    0   0  |    0   0  |   53.34  335 |   53.34  335 |   53.85  334 |   54.51  333  SOUTHLAND
 335  Cal Poly                =  53.40    1   4   79.07(  57)    0   2  |    0   2  |   53.50  334 |   53.45  334 |   52.89  337 |   56.22  320  BIG WEST
 336  Saint Peter's           =  53.05    1   7   76.54(  82)    0   0  |    0   1  |   52.99  336 |   53.29  336 |   52.82  338 |   52.95  341  METRO
 337  Colgate                 =  52.76    2   4   60.76( 351)    0   0  |    0   0  |   52.51  339 |   52.93  337 |   53.51  335 |   56.20  321  PATRIOT
 338  North Dakota            =  52.74    2   4   66.14( 301)    0   0  |    0   0  |   52.66  338 |   52.71  338 |   53.11  336 |   58.05  310  SUMMIT
 339  Long Beach State        =  52.60    0   6   80.18(  50)    0   0  |    0   1  |   52.67  337 |   52.50  339 |   52.46  340 |   54.81  330  BIG WEST
 340  Stonehill               =  52.03    1   7   72.77( 166)    0   1  |    0   1  |   52.09  340 |   51.53  341 |   52.65  339 |   55.68  327  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 341  UMass Lowell            =  52.00    4   4   54.40( 363)    0   0  |    0   0  |   51.74  341 |   52.37  340 |   52.41  341 |   54.75  331  AM. EAST
 342  West Florida            =  51.45    1   7   66.84( 280)    0   0  |    0   0  |   51.44  343 |   51.44  342 |   51.53  344 |   52.20  345  ATLANTIC SUN
 343  Le Moyne                =  51.32    2   6   69.93( 225)    0   1  |    0   2  |   51.48  342 |   50.39  348 |   52.36  342 |   52.51  344  NEC
 344  Florida A&M             =  51.25    0   6   73.10( 160)    0   0  |    0   1  |   50.99  344 |   51.34  343 |   52.17  343 |   50.24  353  SWAC
 345  Morgan State            =  50.92    0   8   88.89(   8)    0   3  |    0   4  |   50.90  346 |   50.83  345 |   51.15  345 |   51.32  349  MEAC
 346  UNC Asheville           =  50.87    1   6   65.64( 308)    0   0  |    0   1  |   50.92  345 |   50.91  344 |   50.61  349 |   52.53  343  BIG SOUTH
 347  Gardner-Webb            =  50.66    0   8   63.98( 327)    0   1  |    0   1  |   50.61  347 |   50.67  346 |   50.87  347 |   48.29  357  BIG SOUTH
 348  Alcorn State            =  50.58    0   5   83.27(  21)    0   1  |    0   2  |   50.50  348 |   50.51  347 |   51.07  346 |   55.83  325  SWAC
 349  North Carolina Central  =  49.23    0   9   73.87( 141)    0   1  |    0   2  |   49.04  350 |   49.24  350 |   50.06  350 |   50.72  351  MEAC
 350  Mount St. Mary's        =  49.11    1   7   72.27( 174)    0   1  |    0   2  |   48.84  351 |   48.82  351 |   50.82  348 |   57.97  311  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 351  Central Connecticut     =  49.00    3   7   64.73( 320)    0   0  |    0   0  |   49.14  349 |   48.62  352 |   49.09  351 |   51.23  350  NEC
 352  Delaware State          =  48.79    1   6   74.67( 126)    0   0  |    0   0  |   48.19  352 |   50.13  349 |   48.82  352 |   53.89  337  MEAC
 353  Presbyterian            =  47.86    0   7   70.52( 213)    0   0  |    0   0  |   47.92  353 |   47.82  353 |   47.66  354 |   40.87  362  BIG SOUTH
 354  Charleston Southern     =  47.15    1   9   67.59( 266)    0   0  |    0   0  |   46.94  354 |   47.58  354 |   47.24  355 |   50.71  352  BIG SOUTH
 355  Texas Southern          =  47.00    0  10   84.45(  14)    0   2  |    0   2  |   46.62  355 |   47.39  355 |   47.86  353 |   51.54  348  SWAC
 356  South Carolina State    =  45.96    2   6   60.46( 353)    0   0  |    0   0  |   46.19  356 |   45.29  356 |   46.22  356 |   48.39  356  MEAC
 357  Chicago State           =  42.42    1   8   68.86( 247)    0   0  |    0   0  |   42.22  357 |   42.81  357 |   42.57  358 |   49.70  354  NEC
 358  LSU New Orleans         =  41.56    0   8   76.46(  85)    0   0  |    0   1  |   40.85  359 |   42.58  358 |   42.66  357 |   46.33  358  SOUTHLAND
 359  Bellarmine              =  41.16    0   6   76.99(  77)    0   1  |    0   1  |   41.19  358 |   41.08  360 |   41.19  361 |   39.95  363  ATLANTIC SUN
 360  Niagara                 =  40.58    1   8   63.86( 328)    0   1  |    0   1  |   40.23  360 |   40.98  361 |   41.39  360 |   45.00  359  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 03
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.86]                                               [  3.85]       [  3.84]       [  3.94]       [  3.55]
 361  Wagner                  =  40.34    0   6   67.15( 274)    0   0  |    0   1  |   39.61  361 |   41.11  359 |   42.01  359 |   48.53  355  NEC
 362  Prairie View A&M        =  38.24    0   2   93.19(   3)    0   1  |    0   1  |   38.15  362 |   37.98  363 |   39.13  362 |   43.84  360  SWAC
 363  Mississippi Valley Stat =  37.08    0   9   67.81( 264)    0   0  |    0   0  |   36.45  363 |   38.42  362 |   37.28  363 |   43.79  361  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.32     16   LSU
   2  BIG TEN                     95.77     18   Michigan
   3  ACC                         89.76     18   Duke
   4  BIG 12                      87.84     16   TCU
   5  BIG EAST                    84.89     11   UConn
   6  PAC-12                      75.34      9   Gonzaga
   7  IVY                         74.71      8   Columbia
   8  AMERICAN                    74.31     13   Rice
   9  A10                         74.21     14   Rhode Island
  10  WCC                         72.25     10   Portland
  11  SUN BELT                    71.20     14   James Madison
  12  BIG SKY                     70.17     11   Montana State
  13  SUMMIT                      70.15      8   South Dakota State
  14  MAC                         69.90     12   Miami (OH)
  15  MVC                         69.89     11   Illinois State
  16  MOUNTAIN WEST               69.74     10   UNLV
  17  CUSA                        69.14     10   Missouri State
  18  UAC                         68.43      9   Abilene Christian
  19  CAA                         68.27     13   Monmouth
  20  BIG WEST                    67.10     12   California Baptist
  21  AM. EAST                    66.41      9   Binghamton
  22  HORIZON                     66.41     12   Green Bay
  23  SOCON                       64.69      9   East Tennessee State
  24  PATRIOT                     64.43     10   Army
  25  OVC                         62.63      9   Southern Indiana
  26  ATLANTIC SUN                61.06      8   Florida Gulf Coast
  27  SOUTHLAND                   60.15     12   East Texas A&M
  28  METRO                       59.59     13   Fairfield
  29  BIG SOUTH                   59.08      9   High Point
  30  MEAC                        55.01      8   Howard
  31  SWAC                        53.63     12   Southern
  32  NEC                         52.98      9   Fairleigh Dickinson
```
