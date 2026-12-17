# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-16. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 16 Wednesday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.48 = 8.5 points. The chance of winning is about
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
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
   1  Michigan                = 121.91   11   0   80.61(  36)    3   0  |    5   0  |  122.11    1 |  121.47    1 |  121.86    1 |  112.62    4  BIG TEN
   2  LSU                     = 120.99   13   0   66.60( 295)    0   0  |    2   0  |  121.45    2 |  120.58    3 |  119.77    3 |  115.96    3  SEC
   3  South Carolina          = 120.82   13   0   86.40(   6)    5   0  |    7   0  |  120.90    3 |  120.75    2 |  120.57    2 |  120.00    1  SEC
   4  Texas                   = 115.98   13   0   72.94( 151)    3   0  |    3   0  |  115.77    4 |  116.46    4 |  115.93    4 |  117.13    2  SEC
   5  UConn                   = 114.67    9   4  100.98(   1)    5   4  |    5   4  |  114.77    5 |  114.79    5 |  114.05    5 |  110.70    6  BIG EAST
   6  USC                     = 111.30   11   1   80.81(  33)    2   1  |    4   1  |  111.74    6 |  111.18    6 |  109.62    6 |  102.80   12  BIG TEN
   7  Notre Dame              = 108.02   11   0   79.94(  44)    2   0  |    3   0  |  108.25    7 |  108.01    7 |  107.03    7 |  107.07    7  ACC
   8  Duke                    = 106.70    7   3   86.90(   5)    1   2  |    2   3  |  106.82    8 |  106.67    8 |  106.30    9 |  103.43   10  ACC
   9  UCLA                    = 106.54   10   1   81.48(  28)    1   1  |    4   1  |  106.54    9 |  106.38   10 |  106.81    8 |  111.43    5  BIG TEN
  10  Kentucky                = 106.20   12   0   68.19( 262)    1   0  |    3   0  |  106.23   10 |  106.41    9 |  105.64   10 |  105.50    8  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
  11  Louisville              = 104.86   12   2   71.33( 192)    1   2  |    2   2  |  104.97   11 |  104.79   11 |  104.50   11 |  103.43   11  ACC
  12  Tennessee               = 104.54   11   3   71.48( 189)    0   2  |    0   3  |  104.76   12 |  104.09   14 |  104.44   12 |   95.31   28  SEC
  13  Oklahoma                = 104.32   10   2   74.37( 120)    1   1  |    3   2  |  104.45   14 |  104.43   13 |  103.58   13 |  101.19   15  SEC
  14  Illinois                = 104.15   10   0   68.91( 248)    0   0  |    1   0  |  104.57   13 |  103.82   15 |  102.97   16 |   96.74   24  BIG TEN
  15  Maryland                = 104.14    9   3   75.96(  89)    0   3  |    1   3  |  104.15   15 |  104.59   12 |  103.30   15 |   99.49   20  BIG TEN
  16  Iowa                    = 103.72   11   1   78.69(  53)    2   1  |    4   1  |  103.82   16 |  103.68   16 |  103.38   14 |  103.43    9  BIG TEN
  17  TCU                     = 102.90   13   1   69.17( 242)    0   1  |    1   1  |  103.08   17 |  103.09   17 |  101.81   18 |  101.96   14  BIG 12
  18  Vanderbilt              = 102.57   10   2   67.89( 271)    0   2  |    0   2  |  102.61   18 |  102.69   18 |  102.14   17 |   99.04   21  SEC
  19  Ohio State              = 102.14   10   2   74.76( 113)    0   2  |    1   2  |  102.30   19 |  102.18   19 |  101.34   19 |  100.78   18  BIG TEN
  20  Nebraska                = 100.91   10   1   64.40( 331)    0   1  |    0   1  |  101.14   20 |  100.96   20 |   99.86   20 |   96.35   26  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
  21  Baylor                  =  99.42   11   1   65.70( 309)    0   1  |    0   1  |   99.55   21 |   99.42   21 |   98.86   23 |   93.79   33  BIG 12
  22  Oklahoma State          =  99.16   10   4   75.19( 103)    0   3  |    1   3  |   99.15   22 |   99.17   22 |   99.16   21 |   90.04   42  BIG 12
  23  Michigan State          =  99.12   11   1   66.93( 289)    0   0  |    0   1  |   99.15   23 |   99.11   23 |   99.03   22 |   98.22   22  BIG TEN
  24  Washington              =  98.73   10   1   73.18( 143)    1   1  |    1   1  |   99.05   24 |   98.09   24 |   98.59   25 |   96.45   25  BIG TEN
  25  Minnesota               =  98.07   13   0   73.39( 138)    0   0  |    0   0  |   98.11   25 |   97.94   25 |   98.09   26 |  102.24   13  BIG TEN
  26  Virginia Tech           =  97.97   12   0   70.03( 222)    3   0  |    3   0  |   97.99   26 |   97.90   26 |   98.03   27 |  100.97   16  ACC
  27  West Virginia           =  97.96   11   1   77.27(  64)    0   1  |    0   1  |   97.85   27 |   97.86   27 |   98.60   24 |  100.94   17  BIG 12
  28  North Carolina          =  97.31   10   3   81.92(  25)    0   3  |    2   3  |   97.24   28 |   97.54   28 |   97.18   28 |   99.81   19  ACC
  29  Alabama                 =  96.15   12   2   60.09( 357)    0   0  |    0   1  |   96.00   30 |   96.22   29 |   96.67   30 |   90.14   41  SEC
  30  Ole Miss                =  96.03   10   1   65.47( 315)    0   1  |    1   1  |   96.05   29 |   95.51   30 |   96.92   29 |   98.15   23  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
  31  NC State                =  95.36    9   4   81.93(  24)    0   2  |    0   4  |   95.44   31 |   95.24   32 |   95.23   31 |   94.14   32  ACC
  32  Mississippi State       =  95.08   11   1   70.77( 204)    0   1  |    2   1  |   95.15   32 |   95.27   31 |   94.43   32 |   94.19   31  SEC
  33  Miami                   =  93.14   10   3   71.58( 186)    0   3  |    1   3  |   93.47   33 |   92.42   34 |   93.08   34 |   90.39   39  ACC
  34  Oregon                  =  92.81   10   4   77.96(  59)    0   1  |    1   2  |   92.80   34 |   92.52   33 |   93.44   33 |   89.84   43  BIG TEN
  35  Indiana                 =  92.20   11   2   71.31( 194)    0   0  |    0   1  |   92.37   35 |   92.35   35 |   91.21   35 |   86.73   51  BIG TEN
  36  Arizona State           =  91.30   13   0   68.31( 258)    0   0  |    0   0  |   91.39   37 |   91.30   36 |   90.88   36 |   93.08   35  BIG 12
  37  Butler                  =  91.17   13   0   68.22( 261)    0   0  |    0   0  |   91.44   36 |   91.22   37 |   89.89   41 |   88.03   45  BIG EAST
  38  California              =  91.04   12   0   71.55( 187)    0   0  |    0   0  |   91.17   38 |   91.10   38 |   90.32   37 |   94.28   29  ACC
  39  Clemson                 =  90.38   12   2   66.43( 298)    0   2  |    0   2  |   90.45   39 |   90.43   40 |   89.98   40 |   91.54   37  ACC
  40  BYU                     =  90.30   12   2   70.60( 210)    0   0  |    0   0  |   90.41   40 |   90.12   42 |   90.18   38 |   86.11   52  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
  41  St. John's              =  90.22   10   3   73.99( 127)    0   2  |    0   2  |   90.40   41 |   90.44   39 |   89.02   44 |   84.40   62  BIG EAST
  42  Columbia                =  90.12   11   3   83.54(  17)    0   3  |    0   3  |   90.08   42 |   90.22   41 |   90.12   39 |   94.28   30  IVY
  43  Georgia                 =  89.43    9   3   69.47( 232)    0   0  |    0   2  |   89.39   43 |   89.43   44 |   89.60   42 |   87.41   46  SEC
  44  Colorado                =  89.15   12   0   70.49( 214)    0   0  |    2   0  |   89.13   44 |   89.08   45 |   89.36   43 |   95.95   27  BIG 12
  45  Virginia                =  88.88    9   4   73.09( 147)    0   1  |    0   2  |   88.75   45 |   89.90   43 |   87.53   50 |   84.50   60  ACC
  46  Princeton               =  88.66   11   3   81.96(  23)    0   1  |    0   1  |   88.67   46 |   88.61   46 |   88.69   47 |   91.36   38  IVY
  47  Syracuse                =  88.59   10   1   70.19( 220)    1   0  |    2   0  |   88.59   47 |   88.53   47 |   88.73   45 |   93.36   34  ACC
  48  Wisconsin               =  88.35    8   4   69.64( 229)    0   1  |    0   2  |   88.53   48 |   88.39   48 |   87.48   52 |   80.62   90  BIG TEN
  49  Iowa State              =  88.16   11   2   66.34( 299)    0   2  |    0   2  |   88.08   49 |   88.03   49 |   88.71   46 |   92.05   36  BIG 12
  50  Utah                    =  87.99    9   3   69.35( 238)    0   1  |    0   2  |   88.03   50 |   87.99   50 |   87.79   48 |   83.17   71  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
  51  Texas Tech              =  87.65    9   3   73.90( 130)    0   0  |    0   2  |   87.72   51 |   87.47   52 |   87.67   49 |   90.16   40  BIG 12
  52  Rhode Island            =  87.46    6   5   79.48(  46)    0   0  |    0   4  |   87.50   52 |   87.63   51 |   86.96   55 |   82.99   74  A10
  53  Fairfield               =  87.29    8   4   80.11(  40)    0   0  |    1   2  |   87.33   54 |   87.27   53 |   87.17   54 |   85.62   56  METRO
  54  Montana State           =  87.25    4   3   83.21(  18)    0   2  |    0   2  |   87.34   53 |   87.26   54 |   86.84   57 |   83.55   69  BIG SKY
  55  Villanova               =  87.17    7   6   84.41(  13)    0   2  |    0   4  |   87.21   56 |   87.23   56 |   86.86   56 |   86.92   50  BIG EAST
  56  Harvard                 =  87.05    8   5   81.85(  26)    0   2  |    1   3  |   87.32   55 |   86.77   57 |   86.42   59 |   85.63   55  IVY
  57  Kansas State            =  86.74   11   3   72.58( 163)    0   1  |    0   2  |   86.91   57 |   85.92   61 |   87.52   51 |   87.14   49  BIG 12
  58  Florida State           =  86.63   10   2   69.17( 244)    0   1  |    0   1  |   86.71   58 |   86.44   60 |   86.63   58 |   83.99   68  ACC
  59  Rutgers                 =  86.42   12   2   66.45( 297)    0   1  |    1   1  |   86.52   59 |   86.59   58 |   85.63   64 |   84.37   63  BIG TEN
  60  Florida                 =  86.36    7   4   75.67(  94)    0   0  |    0   2  |   86.14   62 |   87.23   55 |   85.71   62 |   84.09   67  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
  61  South Dakota State      =  86.34    5   5   87.03(   4)    0   3  |    0   3  |   86.38   60 |   86.49   59 |   85.92   60 |   85.35   57  SUMMIT
  62  James Madison           =  86.24    8   5   73.87( 132)    0   0  |    0   2  |   86.37   61 |   85.38   65 |   87.28   53 |   82.29   78  SUN BELT
  63  Kansas                  =  85.65    9   4   74.12( 125)    0   2  |    0   2  |   85.69   63 |   85.56   63 |   85.68   63 |   84.35   64  BIG 12
  64  Green Bay               =  85.57    7   3   81.10(  32)    0   2  |    2   2  |   85.68   64 |   85.68   62 |   84.85   67 |   84.61   59  HORIZON
  65  Miami (OH)              =  85.42    8   2   73.08( 148)    0   1  |    0   1  |   85.58   65 |   85.36   66 |   84.86   66 |   84.67   58  MAC
  66  Auburn                  =  85.32    9   2   75.84(  90)    0   0  |    1   1  |   85.39   66 |   85.45   64 |   84.74   68 |   87.21   47  SEC
  67  Richmond                =  85.25   10   2   70.70( 207)    0   0  |    1   1  |   85.16   68 |   85.13   67 |   85.83   61 |   87.18   48  A10
  68  Rice                    =  85.18   10   1   69.88( 226)    0   0  |    0   1  |   85.24   67 |   85.10   68 |   85.06   65 |   88.78   44  AMERICAN
  69  Louisiana Tech          =  84.21    9   3   69.29( 240)    0   0  |    0   2  |   84.23   69 |   84.23   70 |   84.06   69 |   83.07   73  SUN BELT
  70  South Florida           =  83.90    9   3   72.39( 167)    0   0  |    0   0  |   83.77   70 |   84.28   69 |   83.76   70 |   83.37   70  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
  71  UNLV                    =  83.46    6   5   81.39(  29)    0   2  |    0   4  |   83.62   71 |   83.43   72 |   82.83   74 |   82.19   79  MOUNTAIN WEST
  72  Idaho                   =  83.29    9   1   68.16( 263)    0   0  |    0   0  |   83.17   73 |   83.83   71 |   82.77   75 |   83.10   72  BIG SKY
  73  Davidson                =  83.22    5   7   78.39(  54)    0   2  |    0   5  |   83.13   74 |   83.29   73 |   83.47   71 |   75.99  123  A10
  74  Seton Hall              =  83.08    6   8   85.26(   9)    0   2  |    1   5  |   83.10   75 |   83.06   74 |   83.04   73 |   81.58   84  BIG EAST
  75  Illinois State          =  82.89    8   3   74.57( 115)    0   0  |    0   1  |   83.05   76 |   82.98   75 |   82.07   80 |   81.01   87  MVC
  76  Saint Joseph's          =  82.85    4   5   85.45(   8)    0   2  |    0   3  |   82.96   77 |   82.87   76 |   82.35   78 |   81.35   85  A10
  77  Santa Clara             =  82.57    8   2   75.03( 107)    0   0  |    0   1  |   82.53   79 |   82.62   77 |   82.63   77 |   86.05   53  WCC
  78  Arizona                 =  82.57   10   2   72.23( 171)    0   2  |    0   2  |   82.57   78 |   82.49   78 |   82.69   76 |   85.99   54  BIG 12
  79  Pittsburgh              =  82.48    8   2   61.12( 349)    0   0  |    0   0  |   83.53   72 |   81.37   86 |   80.01   93 |   72.00  161  ACC
  80  Georgia Tech            =  82.43    6   6   78.85(  50)    0   1  |    1   5  |   82.48   80 |   82.38   79 |   82.33   79 |   79.08  100  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
  81  Gonzaga                 =  82.37    7   5   76.35(  83)    0   0  |    0   2  |   82.23   82 |   82.30   80 |   83.09   72 |   81.66   83  PAC-12
  82  Missouri                =  82.31    9   4   68.52( 254)    0   1  |    0   1  |   82.47   81 |   82.14   82 |   81.94   81 |   79.61   97  SEC
  83  Pennsylvania            =  82.12    7   3   75.08( 106)    0   1  |    0   2  |   82.20   83 |   82.29   81 |   81.46   84 |   82.98   75  IVY
  84  Abilene Christian       =  81.88    7   1   68.09( 267)    0   1  |    0   1  |   82.01   84 |   82.01   83 |   81.05   87 |   81.13   86  UAC
  85  Murray State            =  81.72    8   4   69.50( 231)    0   0  |    0   2  |   81.85   85 |   81.55   84 |   81.48   83 |   79.38   98  MVC
  86  George Mason            =  81.38   10   4   75.83(  91)    0   1  |    0   2  |   81.39   87 |   81.31   88 |   81.48   82 |   84.22   66  A10
  87  Portland                =  81.26    5   5   77.68(  61)    0   0  |    0   3  |   81.45   86 |   81.33   87 |   80.33   90 |   75.64  126  WCC
  88  Georgetown              =  80.94    7   6   72.26( 170)    0   0  |    0   3  |   81.08   88 |   80.57   91 |   81.01   88 |   75.70  124  BIG EAST
  89  Creighton               =  80.89    6   5   80.35(  39)    0   2  |    0   2  |   80.78   90 |   81.50   85 |   80.22   92 |   80.46   93  BIG EAST
  90  Oregon State            =  80.88    6   4   78.86(  49)    0   1  |    2   1  |   80.83   89 |   80.84   89 |   81.18   86 |   81.87   82  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
  91  North Dakota State      =  80.74    3   6   81.24(  31)    0   0  |    0   1  |   80.66   91 |   80.65   90 |   81.25   85 |   77.31  112  SUMMIT
  92  Temple                  =  80.40    8   2   78.16(  55)    0   0  |    0   1  |   80.57   92 |   80.51   92 |   79.44   97 |   84.25   65  AMERICAN
  93  Fresno State            =  80.30    9   1   67.46( 277)    0   0  |    0   1  |   80.35   93 |   80.20   95 |   80.25   91 |   80.97   88  PAC-12
  94  Stanford                =  79.97    6   6   82.69(  21)    0   1  |    0   3  |   79.61   96 |   80.50   93 |   80.55   89 |   84.42   61  ACC
  95  Tulane                  =  79.96    9   1   60.88( 352)    0   0  |    0   1  |   80.11   95 |   80.34   94 |   78.62  101 |   80.13   94  AMERICAN
  96  Arkansas                =  79.72   10   1   66.61( 294)    0   0  |    0   0  |   80.15   94 |   78.83   99 |   79.53   96 |   82.52   77  SEC
  97  Missouri State          =  79.16    8   4   72.19( 174)    0   1  |    0   1  |   79.41   97 |   78.98   97 |   78.44  105 |   77.20  113  CUSA
  98  Marshall                =  78.87    8   3   73.16( 144)    0   2  |    0   2  |   78.91   99 |   78.91   98 |   78.66  100 |   82.85   76  SUN BELT
  99  Cincinnati              =  78.85    9   4   72.10( 175)    0   1  |    0   1  |   78.81  101 |   78.49  103 |   79.74   94 |   80.01   95  BIG 12
 100  San Francisco           =  78.72    8   2   73.03( 150)    0   0  |    0   2  |   78.94   98 |   78.29  106 |   78.54  102 |   81.97   80  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 101  Houston                 =  78.61    9   4   67.81( 272)    0   2  |    0   2  |   78.90  100 |   78.45  105 |   77.67  109 |   77.89  105  BIG 12
 102  Northwestern            =  78.60    8   5   75.65(  95)    0   0  |    1   1  |   78.53  103 |   78.47  104 |   79.13   99 |   79.18   99  BIG TEN
 103  Purdue                  =  78.56    8   3   66.22( 303)    0   1  |    0   1  |   78.43  105 |   78.25  107 |   79.70   95 |   81.88   81  BIG TEN
 104  Northern Colorado       =  78.54    5   4   79.96(  43)    0   2  |    0   3  |   78.50  104 |   78.68  100 |   78.46  103 |   77.66  108  BIG SKY
 105  Tulsa                   =  78.51    8   2   61.03( 351)    1   0  |    1   0  |   78.13  107 |   79.07   96 |   79.13   98 |   75.67  125  AMERICAN
 106  Army                    =  78.46    7   3   75.24( 100)    0   0  |    0   1  |   78.65  102 |   78.57  101 |   77.47  110 |   78.92  101  PATRIOT
 107  Marquette               =  78.41    6   7   76.66(  77)    0   2  |    0   4  |   78.39  106 |   78.50  102 |   78.32  106 |   76.20  119  BIG EAST
 108  Massachusetts           =  78.03    5   6   76.30(  85)    0   2  |    0   2  |   78.12  108 |   77.90  109 |   77.86  108 |   75.42  127  MAC
 109  Colorado State          =  77.95    8   4   65.50( 314)    0   0  |    0   2  |   77.93  109 |   77.71  110 |   78.46  104 |   76.88  114  PAC-12
 110  Loyola Marymount        =  77.72    8   3   71.01( 200)    0   0  |    0   1  |   77.89  110 |   77.92  108 |   76.65  119 |   79.72   96  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 111  San Diego State         =  77.68    6   6   72.91( 154)    0   0  |    0   2  |   77.58  111 |   77.66  111 |   78.17  107 |   76.73  116  PAC-12
 112  Toledo                  =  77.44    6   4   74.37( 121)    0   2  |    0   2  |   77.49  112 |   77.45  112 |   77.24  112 |   76.42  117  MAC
 113  DePaul                  =  77.23    9   5   71.14( 196)    0   2  |    0   3  |   77.35  114 |   77.31  114 |   76.59  122 |   76.73  115  BIG EAST
 114  Grand Canyon            =  77.20    8   3   72.77( 159)    0   0  |    1   0  |   77.39  113 |   77.08  115 |   76.59  121 |   80.60   91  MOUNTAIN WEST
 115  Wake Forest             =  77.17    8   5   66.06( 307)    0   0  |    0   2  |   77.22  115 |   76.94  116 |   77.38  111 |   75.07  129  ACC
 116  UC San Diego            =  77.03    6   2   70.00( 224)    0   1  |    0   1  |   76.90  118 |   77.39  113 |   76.94  114 |   78.89  102  BIG WEST
 117  Southern Indiana        =  76.89    2   7   84.94(  10)    0   2  |    0   3  |   77.12  116 |   76.42  121 |   76.76  117 |   71.99  162  OVC
 118  Belmont                 =  76.73    4   7   81.64(  27)    0   2  |    0   5  |   76.62  120 |   76.84  118 |   77.03  113 |   76.19  120  MVC
 119  UIC                     =  76.67    9   3   70.41( 218)    0   1  |    0   2  |   76.66  119 |   76.73  119 |   76.57  123 |   77.34  111  MVC
 120  UC Santa Barbara        =  76.58    6   3   68.31( 259)    0   0  |    0   1  |   76.92  117 |   76.23  122 |   75.78  127 |   74.52  133  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 121  UC Irvine               =  76.48    6   4   67.48( 276)    0   1  |    0   1  |   76.60  121 |   76.04  123 |   76.79  116 |   74.12  138  BIG WEST
 122  Southern Miss           =  76.39    8   3   67.37( 281)    0   0  |    0   1  |   76.27  125 |   76.57  120 |   76.60  120 |   76.06  122  SUN BELT
 123  Xavier                  =  76.35    6   5   74.46( 119)    0   0  |    0   1  |   76.47  122 |   76.88  117 |   74.86  134 |   74.20  136  BIG EAST
 124  Middle Tennessee        =  76.11    7   4   75.74(  92)    0   1  |    0   1  |   76.14  127 |   76.03  124 |   76.10  125 |   78.79  103  CUSA
 125  Texas State             =  76.04   12   0   59.10( 360)    0   0  |    0   0  |   76.28  124 |   75.95  126 |   75.18  133 |   77.61  109  PAC-12
 126  North Texas             =  76.04    5   3   70.81( 202)    0   2  |    0   2  |   75.91  128 |   75.90  128 |   76.84  115 |   77.85  106  AMERICAN
 127  Monmouth                =  75.99    7   3   69.38( 235)    0   1  |    0   1  |   76.43  123 |   75.92  127 |   74.25  140 |   75.16  128  CAA
 128  Ball State              =  75.91    3   7   80.72(  34)    0   3  |    0   3  |   75.82  129 |   75.66  130 |   76.76  118 |   74.37  135  MAC
 129  Liberty                 =  75.82    3   6   79.57(  45)    0   0  |    0   1  |   76.17  126 |   75.32  134 |   75.24  132 |   72.14  158  CUSA
 130  UTSA                    =  75.70    4   6   78.74(  52)    0   2  |    0   2  |   75.66  131 |   75.61  131 |   76.00  126 |   74.72  132  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 131  George Washington       =  75.57    6   5   70.55( 212)    0   0  |    0   1  |   75.65  132 |   75.52  132 |   75.34  131 |   72.59  152  A10
 132  California Baptist      =  75.48    7   4   73.15( 145)    0   0  |    0   1  |   75.57  134 |   75.95  125 |   74.21  141 |   77.38  110  BIG WEST
 133  Memphis                 =  75.48    8   3   75.13( 105)    0   1  |    1   2  |   75.60  133 |   75.76  129 |   74.42  138 |   80.66   89  AMERICAN
 134  Washington State        =  75.43    4   9   81.29(  30)    0   1  |    0   4  |   75.78  130 |   75.14  136 |   74.49  137 |   70.62  176  PAC-12
 135  Boston College          =  75.42    8   5   70.72( 206)    0   0  |    1   2  |   75.56  135 |   74.53  142 |   76.46  124 |   74.51  134  ACC
 136  Pepperdine              =  75.36    5   5   72.20( 172)    0   0  |    0   1  |   75.47  136 |   74.98  139 |   75.63  129 |   73.08  145  WCC
 137  Eastern Washington      =  75.24    5   4   74.51( 118)    0   0  |    0   1  |   75.42  137 |   75.09  138 |   74.71  136 |   72.27  156  BIG SKY
 138  Texas A&M               =  75.22    9   3   64.43( 330)    0   1  |    0   2  |   75.11  140 |   75.19  135 |   75.73  128 |   80.52   92  SEC
 139  SMU                     =  75.14    8   5   71.61( 184)    0   0  |    1   2  |   75.22  139 |   75.36  133 |   74.38  139 |   74.93  130  ACC
 140  UCF                     =  75.10   11   3   64.63( 325)    0   0  |    0   0  |   75.05  142 |   75.09  137 |   75.35  130 |   77.69  107  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 141  Florida Gulf Coast      =  75.00    5   6   77.63(  62)    0   2  |    0   3  |   75.30  138 |   74.81  141 |   74.11  142 |   73.34  143  ATLANTIC SUN
 142  Elon                    =  74.97    6   4   71.70( 180)    0   0  |    0   2  |   75.07  141 |   74.87  140 |   74.74  135 |   72.72  151  CAA
 143  High Point              =  74.27    6   6   69.62( 230)    0   0  |    0   0  |   74.68  143 |   73.76  146 |   73.50  146 |   71.33  168  BIG SOUTH
 144  Dayton                  =  74.14    6   4   71.99( 178)    0   0  |    0   1  |   74.14  144 |   74.19  143 |   74.06  143 |   73.84  139  A10
 145  Jacksonville            =  73.94    2   4   80.04(  41)    0   0  |    0   2  |   74.02  145 |   73.95  144 |   73.55  145 |   72.17  157  ATLANTIC SUN
 146  Youngstown State        =  73.67    3   5   74.15( 123)    0   1  |    0   2  |   73.76  146 |   73.79  145 |   73.05  150 |   69.88  183  HORIZON
 147  Austin Peay             =  73.57    5   4   65.56( 311)    0   0  |    0   0  |   73.55  149 |   73.52  147 |   73.73  144 |   69.14  195  UAC
 148  St. Thomas              =  73.42    5   5   72.93( 153)    0   1  |    0   1  |   73.62  148 |   73.35  148 |   72.72  153 |   72.02  160  SUMMIT
 149  Lehigh                  =  73.35    4   6   79.33(  48)    0   2  |    0   2  |   73.65  147 |   73.27  149 |   72.24  161 |   72.87  148  PATRIOT
 150  Stony Brook             =  73.12    6   2   70.60( 211)    0   0  |    0   1  |   73.30  150 |   73.16  150 |   72.26  160 |   74.86  131  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 151  Coastal Carolina        =  72.97    5   5   69.94( 225)    0   0  |    0   2  |   73.07  151 |   73.01  151 |   72.48  154 |   70.92  172  SUN BELT
 152  Binghamton              =  72.96    7   5   75.43(  97)    0   0  |    0   0  |   72.96  154 |   72.95  152 |   72.92  151 |   76.12  121  AM. EAST
 153  Furman                  =  72.89    7   4   65.08( 320)    0   0  |    0   0  |   72.93  155 |   72.54  159 |   73.38  148 |   69.44  191  SOCON
 154  UMBC                    =  72.88    5   5   67.38( 279)    0   0  |    0   0  |   73.00  152 |   72.84  153 |   72.47  155 |   68.22  204  AM. EAST
 155  Duquesne                =  72.86   10   1   64.75( 324)    0   1  |    0   1  |   72.99  153 |   72.30  162 |   73.39  147 |   78.44  104  A10
 156  Chattanooga             =  72.65    7   3   66.21( 304)    0   0  |    0   0  |   72.64  159 |   72.56  157 |   72.88  152 |   71.65  165  SOCON
 157  Towson                  =  72.59    4   4   76.81(  75)    0   2  |    0   2  |   72.76  157 |   72.74  154 |   71.53  169 |   71.09  170  CAA
 158  UC Davis                =  72.55    4   6   72.60( 162)    0   0  |    0   0  |   72.66  158 |   72.63  155 |   71.92  165 |   69.81  185  MOUNTAIN WEST
 159  Sacramento State        =  72.55    6   4   67.14( 285)    0   0  |    0   0  |   72.87  156 |   72.03  165 |   72.13  164 |   70.61  177  BIG WEST
 160  Idaho State             =  72.51    6   4   69.04( 247)    0   0  |    0   1  |   72.52  160 |   72.53  160 |   72.45  156 |   72.41  153  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 161  Central Arkansas        =  72.48    2   6   77.13(  69)    0   1  |    0   1  |   72.30  163 |   72.59  156 |   73.08  149 |   68.15  208  UAC
 162  Howard                  =  72.45    4   9   75.42(  98)    0   0  |    0   1  |   72.44  161 |   72.55  158 |   72.32  159 |   68.24  203  MEAC
 163  Ohio                    =  72.36    4   4   74.02( 126)    0   0  |    0   1  |   72.34  162 |   72.47  161 |   72.22  162 |   73.08  146  MAC
 164  New Mexico State        =  72.12    7   4   68.51( 255)    0   0  |    0   0  |   72.24  164 |   72.15  164 |   71.53  170 |   69.22  194  CUSA
 165  New Mexico              =  72.00    2   6   76.45(  80)    0   0  |    0   2  |   71.93  167 |   71.92  167 |   72.41  157 |   70.67  175  MOUNTAIN WEST
 166  VCU                     =  71.97    6   5   66.26( 302)    0   1  |    0   2  |   72.19  165 |   71.88  168 |   71.18  173 |   68.30  200  A10
 167  Southern Utah           =  71.94    3   6   73.73( 133)    0   0  |    0   1  |   71.99  166 |   72.18  163 |   71.27  172 |   67.24  217  BIG SKY
 168  Drexel                  =  71.83    5   5   72.40( 166)    0   0  |    0   1  |   71.81  168 |   71.93  166 |   71.71  167 |   71.85  163  CAA
 169  Hawai'i                 =  71.45    2   7   80.58(  37)    0   0  |    0   3  |   71.32  171 |   71.34  171 |   72.20  163 |   72.31  155  MOUNTAIN WEST
 170  South Dakota            =  71.39    5   5   66.82( 291)    0   0  |    0   0  |   71.40  170 |   71.61  169 |   70.99  175 |   69.63  189  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 171  App State               =  71.37    5   6   75.22( 101)    0   0  |    0   1  |   71.51  169 |   71.50  170 |   70.57  182 |   72.12  159  SUN BELT
 172  Boise State             =  71.30    4   7   70.66( 209)    0   0  |    0   1  |   71.30  172 |   71.11  173 |   71.62  168 |   68.15  207  PAC-12
 173  Radford                 =  71.15    5   5   76.50(  79)    0   1  |    0   2  |   71.21  173 |   71.19  172 |   70.79  177 |   73.19  144  BIG SOUTH
 174  Vermont                 =  70.98    6   4   69.35( 237)    0   0  |    0   1  |   70.88  174 |   70.75  174 |   71.87  166 |   76.21  118  AM. EAST
 175  Arkansas State          =  70.76    3   8   71.38( 190)    0   1  |    0   1  |   70.51  176 |   70.50  176 |   72.33  158 |   67.82  211  SUN BELT
 176  Holy Cross              =  70.73    5   5   74.25( 122)    0   0  |    0   0  |   70.74  175 |   70.66  175 |   70.78  178 |   72.40  154  PATRIOT
 177  Charlotte               =  70.40    4   6   71.61( 185)    0   0  |    0   0  |   70.26  178 |   70.30  178 |   71.17  174 |   69.76  186  AMERICAN
 178  Navy                    =  70.39    5   6   75.70(  93)    0   1  |    0   2  |   70.28  177 |   70.49  177 |   70.67  180 |   73.56  140  PATRIOT
 179  Eastern Kentucky        =  70.31    6   3   65.09( 319)    0   1  |    0   1  |   70.23  179 |   70.29  179 |   70.65  181 |   74.12  137  UAC
 180  La Salle                =  70.02    3   6   77.14(  68)    0   0  |    0   1  |   70.14  180 |   69.91  182 |   69.69  186 |   71.81  164  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 181  Providence              =  69.90    4   9   73.63( 136)    0   1  |    0   2  |   69.90  181 |   69.87  183 |   69.97  184 |   67.25  215  BIG EAST
 182  Sam Houston             =  69.83    3   3   76.40(  82)    0   0  |    0   1  |   69.77  184 |   69.77  187 |   70.22  183 |   73.06  147  CUSA
 183  Charleston              =  69.78    4   4   71.15( 195)    0   1  |    0   2  |   69.65  187 |   69.56  189 |   70.77  179 |   73.53  141  CAA
 184  Southern Illinois       =  69.77    8   3   64.16( 335)    0   0  |    0   1  |   69.79  183 |   69.78  186 |   69.71  185 |   70.93  171  MVC
 185  East Tennessee State    =  69.76    8   4   64.60( 326)    0   1  |    0   2  |   69.89  182 |   69.95  181 |   68.82  195 |   70.91  173  SOCON
 186  Maine                   =  69.74    5   7   78.11(  57)    0   2  |    0   3  |   69.76  185 |   69.78  185 |   69.59  187 |   72.73  150  AM. EAST
 187  Penn State              =  69.74    1  11   83.91(  15)    0   3  |    0   4  |   69.55  189 |   69.50  190 |   70.97  176 |   68.25  202  BIG TEN
 188  Saint Louis             =  69.69    7   6   68.15( 264)    0   0  |    0   0  |   69.62  188 |   70.03  180 |   69.32  189 |   69.47  190  A10
 189  Georgia Southern        =  69.68    3   7   65.21( 316)    0   0  |    0   0  |   69.41  191 |   69.33  191 |   71.51  171 |   66.02  231  SUN BELT
 190  Air Force               =  69.66    4   6   69.11( 246)    0   0  |    0   0  |   69.70  186 |   69.80  184 |   69.26  191 |   67.08  219  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 191  Bradley                 =  69.46    6   6   70.18( 221)    0   0  |    0   2  |   69.44  190 |   69.62  188 |   69.28  190 |   71.61  166  MVC
 192  Northern Iowa           =  69.20    1   9   83.66(  16)    0   2  |    0   3  |   69.21  193 |   69.18  193 |   69.23  192 |   68.51  198  MVC
 193  Robert Morris           =  69.11    5   6   72.80( 158)    0   0  |    0   2  |   69.10  194 |   69.13  195 |   69.13  193 |   69.71  187  HORIZON
 194  William & Mary          =  69.09    5   2   67.02( 287)    0   0  |    0   1  |   69.09  195 |   69.17  194 |   68.93  194 |   73.41  142  CAA
 195  San Diego               =  69.02    7   5   68.89( 249)    0   0  |    0   1  |   69.26  192 |   69.19  192 |   67.66  203 |   69.35  192  WCC
 196  Old Dominion            =  68.63    3   6   73.08( 149)    0   0  |    0   2  |   68.45  197 |   68.56  197 |   69.50  188 |   70.77  174  SUN BELT
 197  Bryant                  =  68.48    8   2   60.25( 356)    0   0  |    0   0  |   68.25  198 |   68.91  196 |   68.63  196 |   71.33  169  AM. EAST
 198  Fairleigh Dickinson     =  68.44    5   6   69.17( 243)    0   4  |    0   4  |   68.76  196 |   67.86  203 |   68.14  199 |   69.91  182  NEC
 199  Bowling Green           =  68.16    4   6   70.21( 219)    0   1  |    0   1  |   68.16  199 |   68.11  200 |   68.24  198 |   66.98  222  MAC
 200  East Texas A&M          =  68.01    3   6   76.09(  86)    0   1  |    0   1  |   68.11  200 |   68.12  199 |   67.40  208 |   65.26  241  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 201  Western Kentucky        =  68.00    4   5   69.79( 227)    0   1  |    0   1  |   68.09  201 |   68.10  201 |   67.44  205 |   65.60  234  CUSA
 202  Utah Valley             =  68.00    4   5   73.90( 131)    0   0  |    0   2  |   67.98  202 |   68.36  198 |   67.42  206 |   69.67  188  BIG WEST
 203  Montana                 =  67.79    3   5   80.41(  38)    0   0  |    0   2  |   67.91  203 |   67.78  204 |   67.33  211 |   68.19  205  BIG SKY
 204  North Florida           =  67.69    5   5   73.29( 140)    0   0  |    0   0  |   67.80  204 |   68.02  202 |   66.63  217 |   68.15  206  ATLANTIC SUN
 205  Eastern Michigan        =  67.68    2   8   76.68(  76)    0   2  |    0   3  |   67.66  207 |   67.58  208 |   67.93  201 |   64.85  247  MAC
 206  Pacific                 =  67.65    3   7   74.93( 109)    0   1  |    0   1  |   67.72  206 |   67.64  207 |   67.37  209 |   68.41  199  WCC
 207  Iona                    =  67.60    6   5   67.30( 283)    0   1  |    0   1  |   67.65  209 |   67.72  205 |   67.14  212 |   66.80  224  METRO
 208  Florida Atlantic        =  67.54    4   7   72.85( 157)    0   1  |    0   2  |   67.65  208 |   67.64  206 |   66.84  215 |   66.48  227  AMERICAN
 209  UT Arlington            =  67.39    4   5   68.59( 253)    0   1  |    0   1  |   67.74  205 |   66.55  216 |   67.41  207 |   66.67  225  UAC
 210  Troy                    =  67.28    4   7   71.07( 197)    0   1  |    0   2  |   67.22  210 |   67.25  210 |   67.62  204 |   70.10  181  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 211  Lamar                   =  67.18    3   6   72.41( 165)    0   0  |    0   0  |   66.95  211 |   67.02  211 |   68.46  197 |   66.43  228  SOUTHLAND
 212  Drake                   =  67.06    5   7   71.03( 198)    0   1  |    0   2  |   66.87  212 |   67.34  209 |   67.33  210 |   67.64  212  MVC
 213  Florida International   =  66.87    3   5   67.44( 278)    0   0  |    0   1  |   66.67  215 |   66.65  215 |   68.09  200 |   65.27  240  CUSA
 214  St. Bonaventure         =  66.79    7   3   65.14( 317)    0   0  |    0   0  |   66.73  213 |   66.77  214 |   67.08  213 |   70.46  178  A10
 215  Delaware                =  66.68    3   6   73.50( 137)    0   0  |    0   3  |   66.62  216 |   66.82  212 |   66.63  218 |   62.93  269  CUSA
 216  Brown                   =  66.61    5   7   67.50( 275)    0   0  |    0   1  |   66.43  217 |   66.43  219 |   67.69  202 |   66.63  226  IVY
 217  UNC Wilmington          =  66.57    5   2   60.80( 353)    0   0  |    0   0  |   66.71  214 |   66.80  213 |   65.55  227 |   64.15  256  CAA
 218  Tarleton State          =  66.40    4   4   70.46( 217)    0   2  |    0   2  |   66.29  218 |   66.45  218 |   66.79  216 |   69.30  193  UAC
 219  Purdue Fort Wayne       =  65.90    4   6   66.21( 305)    0   0  |    0   0  |   65.75  223 |   65.86  224 |   66.61  219 |   66.12  230  HORIZON
 220  Longwood                =  65.87    3   5   74.90( 110)    0   0  |    0   0  |   65.91  219 |   65.94  223 |   65.54  228 |   69.83  184  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 221  Siena                   =  65.85    7   5   64.02( 336)    0   0  |    0   1  |   65.85  221 |   65.95  222 |   65.65  226 |   66.92  223  METRO
 222  Akron                   =  65.84    4   7   76.09(  87)    0   2  |    0   3  |   65.91  220 |   65.95  221 |   65.35  232 |   65.62  233  MAC
 223  Stephen F. Austin       =  65.81    2   5   74.83( 112)    0   0  |    0   0  |   65.82  222 |   65.20  225 |   66.93  214 |   68.26  201  SOUTHLAND
 224  Southern                =  65.66    0  11   97.48(   2)    0   6  |    0   8  |   65.31  226 |   66.12  220 |   66.25  220 |   65.11  242  SWAC
 225  Western Michigan        =  65.33    3   5   70.75( 205)    0   0  |    0   1  |   65.54  224 |   64.78  233 |   65.43  231 |   64.79  249  MAC
 226  Western Illinois        =  65.31    5   4   64.99( 321)    0   1  |    0   1  |   64.66  235 |   66.52  217 |   65.88  222 |   71.52  167  OVC
 227  Wichita State           =  65.26    5   6   67.15( 284)    0   1  |    0   1  |   65.49  225 |   64.30  240 |   66.10  221 |   65.09  243  AMERICAN
 228  Nicholls                =  65.00    3   5   67.33( 282)    0   0  |    0   2  |   64.99  228 |   65.13  226 |   64.79  235 |   62.65  272  SOUTHLAND
 229  Yale                    =  64.95    6   4   62.29( 344)    0   0  |    0   0  |   65.03  227 |   64.57  237 |   65.28  233 |   64.85  248  IVY
 230  Weber State             =  64.94    4   5   66.07( 306)    0   0  |    0   1  |   64.84  232 |   64.89  229 |   65.48  230 |   64.02  258  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 231  NJIT                    =  64.94    9   3   61.15( 348)    0   0  |    0   0  |   64.86  231 |   64.80  231 |   65.53  229 |   70.39  179  AM. EAST
 232  Oakland                 =  64.91    4   5   77.41(  63)    0   1  |    0   2  |   64.96  229 |   64.90  228 |   64.71  238 |   69.05  197  HORIZON
 233  Loyola Chicago          =  64.86    4   8   73.13( 146)    0   0  |    0   1  |   64.68  233 |   64.80  230 |   65.71  224 |   67.00  221  A10
 234  Detroit Mercy           =  64.78    6   6   65.52( 313)    0   2  |    0   2  |   64.87  230 |   65.00  227 |   63.99  252 |   63.50  261  HORIZON
 235  North Alabama           =  64.65    4   4   68.42( 256)    0   1  |    0   3  |   64.68  234 |   64.71  235 |   64.41  246 |   67.90  210  UAC
 236  Hofstra                 =  64.59    4   4   68.82( 252)    0   0  |    0   0  |   64.60  237 |   64.58  236 |   64.60  239 |   67.64  213  CAA
 237  UAB                     =  64.56    3   6   68.10( 266)    0   0  |    0   1  |   64.50  238 |   64.77  234 |   64.48  243 |   64.52  252  AMERICAN
 238  Kansas City             =  64.46    2   9   78.03(  58)    0   2  |    0   2  |   64.63  236 |   64.31  239 |   63.99  253 |   61.91  277  SUMMIT
 239  Cleveland State         =  64.41    5   6   65.12( 318)    0   0  |    0   0  |   64.21  241 |   64.79  232 |   64.56  240 |   65.60  235  HORIZON
 240  New Hampshire           =  64.35    7   4   60.75( 354)    0   0  |    0   0  |   64.34  239 |   64.34  238 |   64.46  244 |   64.18  254  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 241  UL Monroe               =  64.17    2   8   71.50( 188)    0   0  |    0   2  |   63.75  245 |   64.27  241 |   65.76  223 |   63.26  263  SUN BELT
 242  Bucknell                =  64.13    3   7   66.54( 296)    0   0  |    0   0  |   64.06  242 |   64.12  243 |   64.48  242 |   59.72  299  PATRIOT
 243  UAlbany                 =  64.12    8   4   63.51( 339)    0   1  |    0   2  |   63.96  243 |   63.97  245 |   65.09  234 |   72.82  149  AM. EAST
 244  Milwaukee               =  64.09    3  10   73.67( 135)    0   1  |    0   2  |   64.24  240 |   64.23  242 |   63.23  260 |   61.75  282  HORIZON
 245  West Georgia            =  63.96    6   3   58.47( 362)    0   0  |    0   2  |   63.73  246 |   63.57  251 |   65.65  225 |   67.07  220  UAC
 246  Oral Roberts            =  63.79    1  10   82.85(  20)    0   3  |    0   4  |   63.60  248 |   63.88  246 |   64.44  245 |   61.25  289  SUMMIT
 247  Lindenwood              =  63.78    1  10   73.33( 139)    0   1  |    0   1  |   63.44  250 |   64.05  244 |   64.76  236 |   61.79  281  OVC
 248  North Carolina A&T      =  63.74    3   6   72.05( 176)    0   1  |    0   1  |   63.76  244 |   63.81  249 |   63.52  257 |   64.56  251  CAA
 249  McNeese                 =  63.60    2   8   71.65( 182)    0   1  |    0   1  |   63.45  249 |   63.36  253 |   64.71  237 |   65.34  238  SOUTHLAND
 250  Louisiana               =  63.60    5   7   68.85( 251)    0   0  |    0   0  |   63.63  247 |   63.84  248 |   63.00  261 |   63.11  268  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 251  UT Rio Grande Valley    =  63.49    1  10   79.98(  42)    0   1  |    0   2  |   63.35  253 |   63.46  252 |   64.11  251 |   60.87  291  SOUTHLAND
 252  Nevada                  =  63.45    2   9   70.89( 201)    0   0  |    0   0  |   63.36  252 |   63.30  256 |   64.11  250 |   61.73  283  MOUNTAIN WEST
 253  Wyoming                 =  63.42    3   7   77.25(  67)    0   0  |    0   1  |   63.23  254 |   63.34  254 |   64.37  247 |   67.94  209  MOUNTAIN WEST
 254  Seattle U               =  63.39    4   5   66.65( 292)    0   1  |    0   1  |   63.43  251 |   63.88  247 |   62.26  269 |   60.84  292  WCC
 255  Tennessee Tech          =  63.34    5   6   64.22( 334)    0   0  |    0   1  |   63.16  255 |   63.29  258 |   64.17  249 |   64.71  250  SOCON
 256  Cal State Fullerton     =  63.32    4   4   66.61( 293)    0   0  |    0   0  |   63.12  257 |   63.14  259 |   64.53  241 |   67.13  218  BIG WEST
 257  Samford                 =  63.11    3   7   78.79(  51)    0   0  |    0   3  |   63.09  258 |   62.95  263 |   63.53  256 |   64.86  246  SOCON
 258  Sacred Heart            =  63.08    1   9   71.03( 199)    0   1  |    0   2  |   63.14  256 |   63.06  260 |   62.90  262 |   53.38  339  METRO
 259  Norfolk State           =  63.07    3   6   77.00(  70)    0   1  |    0   3  |   62.77  263 |   63.31  255 |   63.93  254 |   69.09  196  MEAC
 260  Kent State              =  62.95    1   8   73.24( 142)    0   1  |    0   2  |   62.69  264 |   63.05  261 |   63.85  255 |   64.18  253  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 261  Indiana State           =  62.88    6   6   64.48( 329)    0   0  |    0   1  |   62.87  261 |   63.29  257 |   62.19  270 |   63.43  262  MVC
 262  Dartmouth               =  62.88    5   5   62.94( 342)    0   0  |    0   1  |   62.92  260 |   62.98  262 |   62.52  265 |   61.70  284  IVY
 263  UTEP                    =  62.87    6   5   65.81( 308)    0   0  |    0   0  |   62.96  259 |   62.83  264 |   62.54  264 |   66.01  232  MOUNTAIN WEST
 264  Incarnate Word          =  62.64    3   5   73.26( 141)    0   0  |    0   0  |   62.77  262 |   62.27  268 |   62.79  263 |   66.38  229  SOUTHLAND
 265  Fordham                 =  62.53    6   5   58.26( 363)    0   1  |    0   1  |   62.41  266 |   62.28  267 |   63.46  259 |   63.19  266  A10
 266  San José State          =  62.38    5   5   71.62( 183)    0   2  |    0   3  |   62.44  265 |   62.46  265 |   61.97  274 |   65.57  236  MOUNTAIN WEST
 267  Denver                  =  62.36    3   7   74.54( 116)    0   1  |    0   3  |   62.09  269 |   62.38  266 |   63.50  258 |   64.09  257  WCC
 268  Cal State Northridge    =  62.17    3   4   70.53( 213)    0   0  |    0   0  |   62.13  268 |   62.13  270 |   62.43  267 |   64.89  245  BIG WEST
 269  Central Michigan        =  62.09    2   8   83.07(  19)    0   3  |    0   4  |   61.79  273 |   61.65  275 |   64.19  248 |   70.31  180  MAC
 270  Loyola Maryland         =  62.08    3   6   68.25( 260)    0   0  |    0   0  |   62.15  267 |   62.02  271 |   61.88  276 |   61.62  286  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 271  Utah State              =  61.95    2  11   76.97(  71)    0   2  |    0   4  |   61.81  271 |   62.17  269 |   62.14  272 |   59.90  297  PAC-12
 272  IU Indianapolis         =  61.82    3   7   69.22( 241)    0   0  |    0   0  |   61.79  272 |   61.81  273 |   61.93  275 |   62.33  274  HORIZON
 273  Hampton                 =  61.78    1   6   72.64( 161)    0   0  |    0   0  |   61.12  277 |   63.66  250 |   61.10  281 |   57.78  309  CAA
 274  Stetson                 =  61.72    2   9   76.42(  81)    0   1  |    0   3  |   61.65  275 |   61.49  277 |   62.46  266 |   62.23  275  ATLANTIC SUN
 275  Western Carolina        =  61.72    7   3   58.90( 361)    0   0  |    0   1  |   61.82  270 |   61.88  272 |   61.00  284 |   62.79  271  SOCON
 276  Canisius                =  61.59    5   7   69.39( 234)    0   1  |    0   2  |   61.76  274 |   61.61  276 |   60.83  285 |   61.99  276  METRO
 277  Little Rock             =  61.35    2   9   76.05(  88)    0   2  |    0   2  |   61.11  278 |   61.71  274 |   61.72  277 |   63.59  260  UAC
 278  East Carolina           =  61.29    3   7   66.30( 301)    0   0  |    0   1  |   61.07  279 |   61.32  278 |   62.19  271 |   63.21  265  AMERICAN
 279  Marist                  =  61.23    3   8   67.38( 280)    0   0  |    0   0  |   61.30  276 |   61.18  279 |   61.07  283 |   59.86  298  METRO
 280  Wofford                 =  61.22    4   6   72.20( 173)    0   1  |    0   2  |   61.05  280 |   61.15  280 |   62.09  273 |   65.43  237  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 281  Alabama A&M             =  61.21    2   6   85.83(   7)    0   2  |    0   4  |   61.01  281 |   61.01  281 |   62.42  268 |   64.97  244  SWAC
 282  Mercyhurst              =  60.85    3   8   67.02( 288)    0   2  |    0   2  |   60.90  282 |   60.59  283 |   61.09  282 |   56.95  315  NEC
 283  Jacksonville State      =  60.44    1   6   67.14( 286)    0   0  |    0   0  |   60.09  284 |   60.79  282 |   61.27  280 |   61.07  290  CUSA
 284  Quinnipiac              =  60.41    2   8   68.12( 265)    0   0  |    0   1  |   60.20  283 |   60.33  285 |   61.41  278 |   63.24  264  METRO
 285  Northwestern State      =  60.16    3   6   80.69(  35)    0   3  |    0   3  |   59.89  287 |   60.55  284 |   60.60  286 |   67.25  216  SOUTHLAND
 286  UC Riverside            =  59.95    0   7   73.95( 128)    0   0  |    0   0  |   59.76  290 |   59.68  291 |   61.29  279 |   59.07  305  BIG WEST
 287  SIU Edwardsville        =  59.93    3   6   69.70( 228)    0   1  |    0   1  |   59.94  285 |   59.96  287 |   59.79  291 |   63.12  267  OVC
 288  Bethune-Cookman         =  59.91    4   5   63.52( 338)    0   0  |    0   2  |   59.92  286 |   60.25  286 |   59.22  297 |   56.49  316  SWAC
 289  Jackson State           =  59.76    1   6   74.85( 111)    0   0  |    0   1  |   59.84  288 |   59.77  288 |   59.40  294 |   58.67  306  SWAC
 290  Northern Arizona        =  59.67    0   8   84.53(  12)    0   1  |    0   2  |   59.84  289 |   59.74  289 |   58.79  301 |   60.46  293  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 291  Campbell                =  59.61    2   9   71.72( 179)    0   0  |    0   2  |   59.45  293 |   59.45  293 |   60.55  288 |   61.87  279  CAA
 292  South Carolina Upstate  =  59.60    6   4   60.59( 355)    0   0  |    0   1  |   59.65  291 |   59.65  292 |   59.27  296 |   62.40  273  BIG SOUTH
 293  Southeast Missouri Stat =  59.57    3  10   76.64(  78)    0   2  |    0   2  |   59.65  292 |   58.88  302 |   60.56  287 |   64.17  255  OVC
 294  UNC Greensboro          =  59.46    3   5   62.97( 341)    0   0  |    0   2  |   59.34  295 |   59.43  294 |   60.01  290 |   59.64  300  SOCON
 295  Northeastern            =  59.32    3   6   63.65( 337)    0   0  |    0   0  |   59.37  294 |   59.69  290 |   58.46  304 |   57.83  308  CAA
 296  Cornell                 =  59.27    5   6   62.05( 346)    0   1  |    0   2  |   59.17  296 |   59.23  295 |   59.75  292 |   61.64  285  IVY
 297  Mercer                  =  59.04    7   3   59.33( 359)    0   0  |    0   1  |   58.96  297 |   59.12  297 |   59.19  298 |   67.33  214  SOCON
 298  Morehead State          =  58.92    0  11   69.13( 245)    0   2  |    0   2  |   58.91  298 |   59.10  298 |   58.59  303 |   54.15  332  OVC
 299  Winthrop                =  58.78    2   8   72.68( 160)    0   0  |    0   2  |   58.76  300 |   58.89  301 |   58.70  302 |   55.75  323  BIG SOUTH
 300  Georgia State           =  58.78    1  10   72.94( 152)    0   2  |    0   2  |   58.58  303 |   58.53  306 |   60.12  289 |   59.23  302  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 301  South Alabama           =  58.77    3   9   72.01( 177)    0   1  |    0   1  |   58.43  305 |   59.19  296 |   59.41  293 |   63.81  259  SUN BELT
 302  Portland State          =  58.70    0  10   75.00( 108)    0   0  |    0   0  |   58.82  299 |   58.76  303 |   58.06  308 |   53.69  336  BIG SKY
 303  Cal State Bakersfield   =  58.57    1   9   73.69( 134)    0   2  |    0   3  |   58.63  302 |   58.54  305 |   58.39  306 |   55.69  325  BIG WEST
 304  Lipscomb                =  58.56    1   9   74.66( 114)    0   1  |    0   2  |   58.40  306 |   58.51  307 |   59.30  295 |   56.30  317  ATLANTIC SUN
 305  Eastern Illinois        =  58.49    2  11   77.81(  60)    0   1  |    0   2  |   58.70  301 |   58.25  311 |   58.02  309 |   58.32  307  OVC
 306  Buffalo                 =  58.45    4   7   67.98( 269)    0   0  |    0   1  |   58.44  304 |   59.00  299 |   57.51  313 |   61.83  280  MAC
 307  Saint Mary's            =  58.40    1  10   72.47( 164)    0   0  |    0   0  |   58.26  308 |   58.34  309 |   59.14  299 |   61.39  287  WCC
 308  Wright State            =  58.29    1   8   67.91( 270)    0   1  |    0   1  |   58.30  307 |   58.32  310 |   58.19  307 |   56.14  320  HORIZON
 309  Northern Kentucky       =  58.25    2   9   75.51(  96)    0   2  |    0   3  |   57.93  310 |   58.62  304 |   58.92  300 |   62.81  270  HORIZON
 310  Northern Illinois       =  58.10    3   8   66.30( 300)    0   0  |    0   0  |   58.09  309 |   58.35  308 |   57.71  311 |   59.60  301  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 311  Omaha                   =  57.71    4   8   70.66( 208)    0   1  |    0   1  |   57.62  311 |   58.96  300 |   55.72  326 |   60.08  295  SUMMIT
 312  Maryland Eastern Shore  =  57.38    1  10   82.51(  22)    0   0  |    0   4  |   57.07  315 |   57.55  312 |   58.40  305 |   61.91  278  MEAC
 313  Long Island University  =  57.24    2   8   68.87( 250)    0   0  |    0   0  |   57.21  313 |   57.35  313 |   57.15  315 |   56.01  321  NEC
 314  Coppin State            =  57.24    2  11   76.94(  72)    0   2  |    0   3  |   57.31  312 |   57.20  314 |   56.97  317 |   59.12  303  MEAC
 315  American University     =  57.03    1   8   69.34( 239)    0   0  |    0   1  |   57.03  316 |   57.03  316 |   57.00  316 |   53.60  337  PATRIOT
 316  Valparaiso              =  57.02    1  10   70.79( 203)    0   1  |    0   2  |   57.03  317 |   57.18  315 |   56.66  320 |   51.32  347  MVC
 317  UT Martin               =  56.98    3   8   76.92(  74)    0   0  |    0   3  |   56.86  318 |   56.93  317 |   57.57  312 |   65.33  239  OVC
 318  Rider                   =  56.85    3   6   64.58( 327)    0   0  |    0   0  |   57.10  314 |   56.26  321 |   56.82  319 |   56.22  319  METRO
 319  Arkansas-Pine Bluff     =  56.76    1   9   77.27(  65)    0   0  |    0   1  |   56.84  319 |   56.77  320 |   56.35  323 |   56.27  318  SWAC
 320  Kennesaw State          =  56.62    2   7   67.64( 274)    0   0  |    0   1  |   56.26  322 |   56.84  319 |   57.75  310 |   60.06  296  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 321  UMass Lowell            =  56.57    6   6   59.51( 358)    0   0  |    0   0  |   56.28  321 |   56.90  318 |   57.22  314 |   57.39  311  AM. EAST
 322  Grambling               =  56.50    1  10   79.36(  47)    0   1  |    0   3  |   56.68  320 |   56.25  322 |   56.17  324 |   57.14  312  SWAC
 323  Alabama State           =  56.17    1   6   71.33( 191)    0   0  |    0   1  |   56.02  324 |   56.11  323 |   56.92  318 |   57.62  310  SWAC
 324  Tennessee State         =  56.13    4   7   70.46( 216)    0   2  |    0   3  |   56.18  323 |   55.88  324 |   56.40  322 |   61.39  288  OVC
 325  Boston University       =  55.84    2   9   62.16( 345)    0   0  |    0   0  |   55.73  326 |   55.78  325 |   56.42  321 |   53.76  334  PATRIOT
 326  Utah Tech               =  55.80    2   7   71.33( 193)    0   0  |    0   1  |   55.76  325 |   55.70  326 |   56.17  325 |   60.44  294  BIG SKY
 327  New Haven               =  55.61    2   8   64.88( 323)    0   1  |    0   1  |   55.65  327 |   55.69  327 |   55.26  327 |   51.38  346  NEC
 328  Manhattan               =  55.15    3   7   61.10( 350)    0   0  |    0   0  |   55.04  328 |   55.58  328 |   54.84  332 |   57.08  313  METRO
 329  SE Louisiana            =  54.82    2   8   75.20( 102)    0   3  |    0   3  |   54.69  330 |   55.01  329 |   55.05  330 |   54.23  331  SOUTHLAND
 330  Lafayette               =  54.80    1   8   62.03( 347)    0   0  |    0   2  |   55.00  329 |   54.22  331 |   55.02  331 |   51.82  344  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 331  Houston Christian       =  54.55    0  10   76.31(  84)    0   0  |    0   2  |   54.45  331 |   54.42  330 |   55.22  328 |   52.12  342  SOUTHLAND
 332  Merrimack               =  53.73    0  10   70.48( 215)    0   0  |    0   0  |   53.49  332 |   53.52  334 |   55.15  329 |   54.70  329  METRO
 333  Evansville              =  53.49    1  11   68.06( 268)    0   2  |    0   2  |   53.29  334 |   53.61  333 |   54.17  333 |   54.88  328  MVC
 334  North Dakota            =  53.45    2   6   67.77( 273)    0   1  |    0   1  |   53.34  333 |   53.43  335 |   53.91  335 |   57.03  314  SUMMIT
 335  Florida A&M             =  53.17    0   7   72.87( 156)    0   0  |    0   1  |   52.94  336 |   53.16  336 |   54.16  334 |   49.44  353  SWAC
 336  Cal Poly                =  53.08    1   6   75.25(  99)    0   2  |    0   2  |   53.20  335 |   53.04  338 |   52.61  338 |   55.39  326  BIG WEST
 337  Texas A&M-Corpus Christ =  53.02    2   5   69.36( 236)    0   1  |    0   1  |   52.89  337 |   53.65  332 |   52.42  340 |   54.99  327  SOUTHLAND
 338  Queens University       =  52.85    2   7   64.29( 332)    0   1  |    0   2  |   52.81  338 |   53.12  337 |   52.57  339 |   54.26  330  ATLANTIC SUN
 339  Stonehill               =  52.65    1   9   72.90( 155)    0   2  |    0   2  |   52.73  339 |   51.95  341 |   53.60  336 |   53.74  335  NEC
 340  Saint Peter's           =  52.54    1   8   74.53( 117)    0   0  |    0   1  |   52.49  340 |   52.73  339 |   52.38  341 |   52.04  343  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 341  Long Beach State        =  52.11    0   9   76.93(  73)    0   0  |    0   1  |   52.11  341 |   52.13  340 |   52.08  342 |   53.46  338  BIG WEST
 342  Le Moyne                =  52.01    2   9   74.15( 124)    0   2  |    0   4  |   52.07  342 |   51.43  342 |   52.87  337 |   51.71  345  NEC
 343  West Florida            =  50.83    2   7   64.57( 328)    0   0  |    0   0  |   50.77  344 |   50.85  343 |   51.07  345 |   52.65  340  ATLANTIC SUN
 344  Morgan State            =  50.77    0  11   84.71(  11)    0   3  |    0   4  |   50.86  343 |   50.32  344 |   51.24  344 |   49.31  354  MEAC
 345  Colgate                 =  50.10    2   6   62.54( 343)    0   0  |    0   0  |   49.87  345 |   50.21  345 |   50.89  346 |   55.86  322  PATRIOT
 346  Mount St. Mary's        =  49.71    2   9   73.94( 129)    0   2  |    0   3  |   49.40  346 |   49.48  346 |   51.45  343 |   59.10  304  METRO
 347  UNC Asheville           =  48.68    2   9   65.70( 310)    0   0  |    0   1  |   48.61  348 |   48.84  347 |   48.71  347 |   54.14  333  BIG SOUTH
 348  Central Connecticut     =  48.33    3  10   64.92( 322)    0   0  |    0   0  |   48.61  347 |   47.76  351 |   48.17  349 |   51.16  349  NEC
 349  Gardner-Webb            =  47.80    0  10   64.28( 333)    0   0  |    0   2  |   47.69  349 |   48.06  348 |   47.79  350 |   47.37  357  BIG SOUTH
 350  Alcorn State            =  47.75    0   6   87.06(   3)    0   1  |    0   3  |   47.60  350 |   47.84  350 |   48.22  348 |   55.71  324  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 351  North Carolina Central  =  47.09    0  12   75.15( 104)    0   1  |    0   3  |   46.78  353 |   47.53  352 |   47.59  351 |   50.45  352  MEAC
 352  Delaware State          =  47.00    1   9   72.35( 169)    0   0  |    0   0  |   46.59  354 |   47.93  349 |   47.02  354 |   52.51  341  MEAC
 353  South Carolina State    =  46.86    4   9   63.02( 340)    0   0  |    0   2  |   46.92  351 |   46.51  355 |   47.26  353 |   51.28  348  MEAC
 354  Presbyterian            =  46.71    0   9   69.42( 233)    0   0  |    0   0  |   46.85  352 |   46.82  354 |   45.92  355 |   40.85  362  BIG SOUTH
 355  Texas Southern          =  46.65    0  12   84.25(  14)    0   3  |    0   3  |   46.27  355 |   47.03  353 |   47.57  352 |   50.91  350  SWAC
 356  Bellarmine              =  45.44    0  10   77.26(  66)    0   2  |    0   2  |   45.44  356 |   45.22  356 |   45.87  356 |   39.67  363  ATLANTIC SUN
 357  Charleston Southern     =  44.52    1  12   68.36( 257)    0   0  |    0   0  |   44.27  357 |   44.82  357 |   45.04  357 |   50.54  351  BIG SOUTH
 358  Chicago State           =  42.97    1  10   71.67( 181)    0   1  |    0   2  |   42.74  358 |   43.00  358 |   43.91  358 |   48.99  355  NEC
 359  Prairie View A&M        =  42.36    0   5   78.12(  56)    0   1  |    0   1  |   42.23  359 |   42.13  361 |   43.33  359 |   43.45  360  SWAC
 360  Niagara                 =  41.92    1   9   65.52( 312)    0   1  |    0   1  |   41.61  360 |   42.23  360 |   42.64  361 |   45.12  358  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.47]       [  3.47]       [  3.56]       [  2.77]
 361  LSU New Orleans         =  41.77    0  11   70.01( 223)    0   0  |    0   1  |   41.09  361 |   42.63  359 |   43.11  360 |   43.78  359  SOUTHLAND
 362  Wagner                  =  39.85    0   9   72.35( 168)    0   0  |    0   2  |   39.14  362 |   40.45  362 |   41.73  362 |   48.21  356  NEC
 363  Mississippi Valley Stat =  38.00    0  13   66.91( 290)    0   0  |    0   0  |   37.38  363 |   39.01  363 |   38.83  363 |   41.73  361  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.56     16   LSU
   2  BIG TEN                     96.52     18   Michigan
   3  ACC                         90.08     18   Notre Dame
   4  BIG 12                      88.84     16   TCU
   5  BIG EAST                    84.55     11   UConn
   6  PAC-12                      75.99      9   Gonzaga
   7  IVY                         75.21      8   Columbia
   8  A10                         74.90     14   Rhode Island
   9  AMERICAN                    74.17     13   Rice
  10  WCC                         71.65     10   Santa Clara
  11  SUN BELT                    70.84     14   James Madison
  12  BIG SKY                     70.52     11   Montana State
  13  MAC                         69.97     12   Miami (OH)
  14  MOUNTAIN WEST               69.84     10   UNLV
  15  MVC                         69.72     11   Illinois State
  16  CUSA                        69.16     10   Missouri State
  17  UAC                         69.11      9   Abilene Christian
  18  SUMMIT                      68.91      8   South Dakota State
  19  CAA                         67.92     13   Monmouth
  20  AM. EAST                    67.23      9   Binghamton
  21  BIG WEST                    66.28     12   UC San Diego
  22  HORIZON                     65.74     12   Green Bay
  23  SOCON                       64.80      9   Furman
  24  PATRIOT                     63.69     10   Army
  25  OVC                         61.78      9   Southern Indiana
  26  ATLANTIC SUN                60.75      8   Florida Gulf Coast
  27  SOUTHLAND                   60.01     12   East Texas A&M
  28  METRO                       59.76     13   Fairfield
  29  BIG SOUTH                   57.49      9   High Point
  30  MEAC                        55.23      8   Howard
  31  SWAC                        53.66     12   Southern
  32  NEC                         53.10      9   Fairleigh Dickinson
```
