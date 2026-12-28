# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-27. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 27 Sunday.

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
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
   1  South Carolina          = 122.26   15   0   92.15(   4)    8   0  |    9   0  |  122.33    1 |  122.20    1 |  122.04    1 |  121.59    1  SEC
   2  LSU                     = 121.96   15   0   66.80( 301)    2   0  |    3   0  |  122.26    2 |  121.80    2 |  121.00    2 |  117.85    3  SEC
   3  Michigan                = 120.34   12   0   77.92(  55)    3   0  |    5   0  |  120.75    3 |  120.07    3 |  119.10    3 |  112.68    4  BIG TEN
   4  Texas                   = 115.94   15   0   78.12(  54)    5   0  |    6   0  |  115.79    4 |  116.37    4 |  115.80    4 |  119.19    2  SEC
   5  UConn                   = 114.31   10   5  101.55(   1)    5   5  |    5   5  |  114.45    5 |  114.41    5 |  113.55    5 |  109.96    5  BIG EAST
   6  USC                     = 112.28   13   1   86.19(   8)    4   1  |    5   1  |  112.73    6 |  112.33    6 |  110.25    6 |  106.63    7  BIG TEN
   7  Duke                    = 107.40    7   5   94.29(   3)    1   4  |    3   5  |  107.51    7 |  107.52    7 |  106.67    8 |  101.83   14  ACC
   8  UCLA                    = 106.71   10   3   86.94(   6)    1   3  |    4   3  |  106.67    9 |  106.57    8 |  107.11    7 |  109.31    6  BIG TEN
   9  Notre Dame              = 106.33   11   2   85.13(  10)    2   2  |    3   2  |  106.72    8 |  106.40    9 |  104.52   12 |  105.00    9  ACC
  10  Louisville              = 105.85   14   2   71.79( 169)    1   2  |    3   2  |  105.92   10 |  105.78   11 |  105.63    9 |  104.08   10  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
  11  Tennessee               = 105.59   13   3   71.52( 176)    1   2  |    1   3  |  105.80   11 |  105.16   13 |  105.52   10 |   96.78   26  SEC
  12  Kentucky                = 105.53   13   0   70.08( 218)    1   0  |    4   0  |  105.61   12 |  105.80   10 |  104.70   11 |  105.75    8  SEC
  13  Oklahoma                = 104.92   12   2   70.37( 209)    2   1  |    4   1  |  104.91   14 |  105.24   12 |  104.33   13 |  101.59   15  SEC
  14  Illinois                = 104.61   13   0   66.22( 313)    0   0  |    1   0  |  104.93   13 |  104.45   14 |  103.52   15 |   97.21   25  BIG TEN
  15  Vanderbilt              = 103.95   12   2   67.17( 289)    0   2  |    0   2  |  103.93   15 |  103.99   16 |  103.92   14 |   98.67   22  SEC
  16  Maryland                = 103.67   10   3   75.22(  89)    0   3  |    1   3  |  103.72   16 |  104.20   15 |  102.45   17 |   99.46   20  BIG TEN
  17  Iowa                    = 103.42   12   1   77.12(  67)    2   1  |    4   1  |  103.60   17 |  103.44   17 |  102.58   16 |  103.58   11  BIG TEN
  18  Nebraska                = 102.38   11   1   67.02( 295)    0   1  |    1   1  |  102.52   18 |  102.64   18 |  101.31   18 |   97.98   23  BIG TEN
  19  TCU                     = 101.77   14   1   69.94( 223)    0   1  |    1   1  |  102.01   19 |  101.98   19 |  100.32   20 |  102.42   12  BIG 12
  20  Ohio State              = 101.30   11   2   75.10(  92)    0   2  |    1   2  |  101.48   20 |  101.45   20 |  100.25   21 |  100.72   18  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
  21  Washington              = 101.04   12   1   71.45( 179)    1   1  |    1   1  |  101.32   21 |  100.36   21 |  101.09   19 |   97.53   24  BIG TEN
  22  Oklahoma State          =  99.91   11   4   76.95(  69)    0   3  |    1   3  |   99.90   22 |   99.91   22 |   99.97   23 |   91.84   35  BIG 12
  23  Minnesota               =  99.61   14   0   71.97( 163)    0   0  |    0   0  |   99.57   23 |   99.48   23 |  100.03   22 |  102.18   13  BIG TEN
  24  Baylor                  =  99.35   12   2   69.58( 233)    0   2  |    0   2  |   99.53   24 |   99.40   24 |   98.48   25 |   93.01   33  BIG 12
  25  North Carolina          =  98.91   12   3   78.81(  48)    0   3  |    2   3  |   98.71   25 |   99.27   25 |   99.14   24 |   99.76   19  ACC
  26  Michigan State          =  98.54   12   1   68.00( 270)    0   0  |    0   1  |   98.61   26 |   98.52   26 |   98.31   26 |   98.72   21  BIG TEN
  27  Virginia Tech           =  98.32   14   0   70.17( 216)    2   0  |    3   0  |   98.36   27 |   98.36   27 |   98.08   27 |  101.39   16  ACC
  28  West Virginia           =  97.20   12   1   77.42(  63)    0   1  |    1   1  |   97.14   28 |   97.11   28 |   97.61   28 |  101.04   17  BIG 12
  29  Mississippi State       =  95.29   12   1   72.51( 145)    0   1  |    2   1  |   95.34   30 |   95.46   29 |   94.80   32 |   94.81   28  SEC
  30  NC State                =  95.26   10   5   81.10(  28)    0   3  |    0   4  |   95.31   31 |   95.19   31 |   95.16   31 |   91.62   36  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
  31  Miami                   =  95.18   12   3   70.07( 220)    0   3  |    1   3  |   95.44   29 |   94.51   32 |   95.32   29 |   91.18   38  ACC
  32  Alabama                 =  95.14   13   3   61.86( 347)    0   1  |    0   1  |   95.02   32 |   95.41   30 |   95.17   30 |   85.54   57  SEC
  33  Indiana                 =  93.48   12   2   72.31( 152)    0   0  |    0   1  |   93.64   33 |   93.63   33 |   92.50   35 |   88.12   46  BIG TEN
  34  Ole Miss                =  93.43   12   2   67.01( 296)    0   1  |    1   1  |   93.58   34 |   92.98   34 |   93.63   33 |   95.08   27  SEC
  35  Oregon                  =  92.33   10   5   78.95(  47)    0   1  |    1   2  |   92.33   35 |   92.08   35 |   92.82   34 |   87.85   48  BIG TEN
  36  Arizona State           =  91.94   15   0   70.45( 206)    0   0  |    1   0  |   91.99   36 |   91.96   36 |   91.63   36 |   94.79   29  BIG 12
  37  St. John's              =  91.36   12   3   73.34( 132)    0   2  |    1   2  |   91.55   37 |   91.54   37 |   90.17   39 |   85.91   55  BIG EAST
  38  Wisconsin               =  91.36   10   4   66.44( 309)    0   1  |    0   2  |   91.46   38 |   91.25   39 |   91.09   37 |   80.63   88  BIG TEN
  39  Butler                  =  91.16   15   0   67.82( 275)    0   0  |    0   0  |   91.39   39 |   91.44   38 |   89.67   44 |   89.23   42  BIG EAST
  40  BYU                     =  90.54   13   2   71.80( 167)    0   0  |    0   1  |   90.68   40 |   90.40   41 |   90.21   38 |   87.94   47  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
  41  Montana State           =  90.39    6   3   85.61(   9)    0   2  |    1   2  |   90.44   41 |   90.42   40 |   90.11   40 |   88.27   44  BIG SKY
  42  Clemson                 =  90.27   12   3   68.20( 262)    0   3  |    0   3  |   90.37   43 |   90.31   43 |   89.74   43 |   91.00   40  ACC
  43  California              =  90.23   13   1   72.36( 151)    0   1  |    0   1  |   90.40   42 |   90.36   42 |   89.24   45 |   92.36   34  ACC
  44  Columbia                =  90.04   11   3   83.76(  13)    0   3  |    2   3  |   90.01   44 |   90.16   44 |   89.97   42 |   94.01   30  IVY
  45  Fairfield               =  89.69   10   4   77.38(  64)    0   0  |    1   2  |   89.64   45 |   89.64   46 |   90.02   41 |   85.66   56  METRO
  46  Green Bay               =  89.43    9   3   80.86(  29)    0   2  |    2   2  |   89.54   46 |   89.31   47 |   89.19   46 |   86.68   53  HORIZON
  47  Rhode Island            =  88.76    8   5   74.66( 103)    0   0  |    0   4  |   88.79   47 |   88.85   48 |   88.46   50 |   83.34   73  A10
  48  Virginia                =  88.74   10   5   74.38( 109)    0   2  |    0   3  |   88.61   50 |   89.77   45 |   87.40   57 |   84.70   61  ACC
  49  Princeton               =  88.72   11   3   82.07(  23)    0   1  |    1   1  |   88.73   48 |   88.66   49 |   88.75   47 |   91.19   37  IVY
  50  Utah                    =  88.59    9   4   71.95( 165)    0   1  |    0   4  |   88.66   49 |   88.60   50 |   88.27   52 |   83.19   76  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
  51  Georgia                 =  88.46   11   3   67.99( 272)    0   0  |    0   1  |   88.44   51 |   88.44   51 |   88.54   49 |   87.25   51  SEC
  52  Colorado                =  87.92   12   1   71.68( 173)    0   0  |    1   0  |   87.94   52 |   87.87   53 |   87.93   53 |   93.63   31  BIG 12
  53  Iowa State              =  87.91   11   3   67.95( 273)    0   2  |    0   2  |   87.85   53 |   87.72   54 |   88.56   48 |   90.15   41  BIG 12
  54  Florida                 =  87.71   10   4   70.34( 211)    0   0  |    0   2  |   87.46   58 |   88.33   52 |   87.68   55 |   84.67   62  SEC
  55  Texas Tech              =  87.63   10   3   74.01( 120)    0   1  |    0   2  |   87.62   54 |   87.51   56 |   87.88   54 |   91.06   39  BIG 12
  56  Syracuse                =  87.54   11   1   68.43( 257)    1   0  |    2   0  |   87.56   55 |   87.48   57 |   87.53   56 |   93.12   32  ACC
  57  Kansas State            =  87.42   12   3   74.07( 117)    0   1  |    0   2  |   87.55   56 |   86.65   60 |   88.32   51 |   88.61   43  BIG 12
  58  Rutgers                 =  87.37   13   2   64.80( 325)    0   1  |    1   1  |   87.50   57 |   87.52   55 |   86.56   60 |   84.50   65  BIG TEN
  59  Villanova               =  87.20    8   7   85.11(  11)    0   3  |    1   5  |   87.25   59 |   87.20   58 |   87.02   58 |   87.46   50  BIG EAST
  60  South Dakota State      =  86.60    7   5   86.57(   7)    0   3  |    1   4  |   86.64   60 |   86.68   59 |   86.32   61 |   88.24   45  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
  61  Harvard                 =  86.13    9   5   80.44(  34)    0   1  |    0   3  |   86.50   61 |   85.77   61 |   85.21   64 |   85.93   54  IVY
  62  James Madison           =  85.73   10   5   72.21( 154)    0   0  |    0   2  |   85.80   62 |   85.00   66 |   86.82   59 |   82.75   79  SUN BELT
  63  Florida State           =  85.54   11   3   72.85( 136)    0   1  |    1   2  |   85.67   63 |   85.52   63 |   85.03   66 |   84.98   60  ACC
  64  Louisiana Tech          =  85.45   10   3   70.31( 213)    0   0  |    0   1  |   85.46   64 |   85.48   64 |   85.36   63 |   83.91   68  SUN BELT
  65  Kansas                  =  85.41    9   5   76.04(  78)    0   3  |    0   3  |   85.46   65 |   85.31   65 |   85.40   62 |   83.73   70  BIG 12
  66  South Florida           =  85.13   11   3   74.13( 116)    0   0  |    0   1  |   84.94   66 |   85.56   62 |   85.13   65 |   85.40   58  AMERICAN
  67  Richmond                =  83.96   12   2   70.01( 222)    0   0  |    1   1  |   83.91   69 |   83.95   68 |   84.24   67 |   87.69   49  A10
  68  Miami (OH)              =  83.96    8   3   75.29(  88)    0   1  |    0   2  |   84.20   67 |   84.01   67 |   82.86   75 |   83.79   69  MAC
  69  Seton Hall              =  83.80    7   9   82.90(  15)    0   2  |    1   6  |   83.77   70 |   83.87   69 |   83.79   68 |   79.52   96  BIG EAST
  70  Rice                    =  83.41   11   2   69.06( 238)    0   0  |    0   1  |   83.58   72 |   83.28   72 |   82.92   74 |   87.02   52  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
  71  Auburn                  =  83.38   10   4   75.85(  81)    0   0  |    1   0  |   83.48   73 |   83.82   70 |   82.11   77 |   83.52   72  SEC
  72  UNLV                    =  83.37    6   5   81.21(  27)    0   2  |    0   4  |   83.58   71 |   83.38   71 |   82.49   76 |   82.10   82  MOUNTAIN WEST
  73  Oregon State            =  83.11    8   4   78.17(  53)    0   1  |    3   1  |   82.97   76 |   83.14   73 |   83.65   69 |   83.02   78  PAC-12
  74  Arizona                 =  83.06   10   3   74.15( 115)    0   2  |    0   3  |   83.11   74 |   83.03   75 |   82.92   73 |   84.44   66  BIG 12
  75  Murray State            =  83.06   10   4   68.64( 249)    0   0  |    0   2  |   83.10   75 |   82.95   76 |   83.06   72 |   80.01   93  MVC
  76  Pittsburgh              =  83.02   10   2   61.20( 351)    0   0  |    0   0  |   83.92   68 |   82.35   83 |   80.39   91 |   73.99  142  ACC
  77  Davidson                =  83.00    6   9   80.04(  38)    0   2  |    0   6  |   82.95   77 |   83.06   74 |   83.08   71 |   75.45  126  A10
  78  Saint Joseph's          =  82.68    6   5   82.72(  16)    0   2  |    1   3  |   82.84   78 |   82.73   78 |   81.91   79 |   82.56   80  A10
  79  Abilene Christian       =  82.43    8   1   68.78( 245)    0   1  |    0   1  |   82.65   79 |   82.47   81 |   81.37   85 |   82.12   81  UAC
  80  Creighton               =  82.36    7   6   81.49(  25)    0   2  |    0   3  |   82.24   84 |   82.94   77 |   81.79   80 |   81.28   85  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
  81  Gonzaga                 =  82.32    7   6   77.44(  62)    0   0  |    0   3  |   82.17   85 |   82.28   85 |   83.09   70 |   80.92   87  PAC-12
  82  Illinois State          =  82.30    9   3   73.38( 131)    0   0  |    1   1  |   82.58   80 |   82.50   80 |   80.73   89 |   81.95   83  MVC
  83  Portland                =  82.29    7   5   74.83(  98)    0   0  |    0   4  |   82.47   81 |   82.34   84 |   81.45   84 |   77.36  107  WCC
  84  Pennsylvania            =  82.25    9   3   73.59( 127)    0   2  |    0   2  |   82.34   82 |   82.42   82 |   81.50   82 |   84.36   67  IVY
  85  Missouri                =  82.17   11   4   67.56( 282)    0   1  |    0   1  |   82.27   83 |   82.08   86 |   81.92   78 |   79.89   94  SEC
  86  Idaho                   =  82.05   10   1   66.94( 297)    0   0  |    0   0  |   82.04   86 |   82.62   79 |   81.03   88 |   83.29   74  BIG SKY
  87  Georgia Tech            =  81.55    7   7   79.23(  44)    0   2  |    0   6  |   81.62   87 |   81.50   87 |   81.33   86 |   79.30   97  ACC
  88  George Mason            =  81.43   11   4   74.76( 100)    0   1  |    0   2  |   81.42   88 |   81.37   88 |   81.63   81 |   84.57   63  A10
  89  Temple                  =  81.03    9   3   79.69(  43)    0   0  |    0   2  |   81.18   89 |   81.10   89 |   80.21   92 |   85.02   59  AMERICAN
  90  North Dakota State      =  80.81    4   7   80.74(  31)    0   0  |    0   2  |   80.73   90 |   80.78   90 |   81.22   87 |   77.48  106  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
  91  Cincinnati              =  80.41    9   5   74.30( 110)    0   2  |    0   2  |   80.33   92 |   80.03   93 |   81.47   83 |   80.49   89  BIG 12
  92  Missouri State          =  80.21    9   5   72.40( 150)    0   1  |    0   1  |   80.36   91 |   80.11   92 |   79.76   94 |   76.93  113  CUSA
  93  Tulsa                   =  79.98    9   3   64.60( 327)    1   0  |    1   0  |   79.70   95 |   80.32   91 |   80.55   90 |   76.86  115  AMERICAN
  94  Arkansas                =  79.88   11   1   67.99( 271)    0   0  |    0   0  |   80.30   93 |   79.01   97 |   79.66   95 |   83.19   75  SEC
  95  Houston                 =  79.53    9   5   71.25( 188)    0   3  |    0   4  |   79.79   94 |   79.50   96 |   78.47  100 |   78.44   99  BIG 12
  96  Santa Clara             =  79.40    8   4   77.85(  56)    0   1  |    0   3  |   79.42   96 |   79.75   94 |   78.66   97 |   84.56   64  WCC
  97  Stanford                =  79.39    6   8   84.20(  12)    0   2  |    0   5  |   79.10   98 |   79.74   95 |   79.97   93 |   83.09   77  ACC
  98  Georgetown              =  79.02    8   8   72.52( 144)    0   0  |    0   3  |   79.27   97 |   78.74   99 |   78.50   99 |   72.89  155  BIG EAST
  99  Fresno State            =  78.93   11   1   65.73( 318)    0   0  |    0   0  |   79.07   99 |   78.94   98 |   78.33  101 |   81.54   84  PAC-12
 100  Toledo                  =  78.43    7   4   73.68( 126)    0   1  |    0   2  |   78.50  100 |   78.43  102 |   78.11  104 |   77.27  109  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 101  Xavier                  =  78.31    8   5   76.15(  75)    0   0  |    0   1  |   78.36  102 |   78.69  100 |   77.37  109 |   77.30  108  BIG EAST
 102  Wake Forest             =  78.22    9   6   68.16( 265)    0   0  |    0   3  |   78.25  103 |   77.94  107 |   78.62   98 |   75.13  131  ACC
 103  Tulane                  =  78.19   10   2   60.87( 354)    0   0  |    0   1  |   78.44  101 |   78.56  101 |   76.42  117 |   77.97  101  AMERICAN
 104  Northwestern            =  78.10   10   5   73.95( 122)    0   0  |    1   1  |   78.14  105 |   77.94  108 |   78.20  102 |   80.05   92  BIG TEN
 105  Northern Colorado       =  78.08    6   5   79.12(  46)    0   2  |    0   3  |   78.10  106 |   78.21  104 |   77.72  108 |   78.13  100  BIG SKY
 106  Colorado State          =  78.08    9   5   66.66( 303)    0   0  |    0   2  |   77.98  108 |   77.99  106 |   78.67   96 |   76.00  121  PAC-12
 107  Army                    =  78.05    7   3   74.56( 105)    0   1  |    0   1  |   78.25  104 |   78.25  103 |   76.88  113 |   78.87   98  PATRIOT
 108  Marshall                =  77.97   10   3   70.57( 201)    0   2  |    0   2  |   78.00  107 |   78.03  105 |   77.75  106 |   83.57   71  SUN BELT
 109  Southern Indiana        =  77.82    4   7   81.66(  24)    0   2  |    0   3  |   77.96  109 |   77.44  112 |   77.91  105 |   74.43  138  OVC
 110  Middle Tennessee        =  77.71    9   5   77.77(  58)    0   1  |    1   1  |   77.68  110 |   77.77  109 |   77.73  107 |   81.06   86  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 111  San Diego State         =  77.59    8   6   71.72( 172)    0   0  |    0   1  |   77.46  113 |   77.57  111 |   78.17  103 |   77.10  110  PAC-12
 112  Marquette               =  77.58    7   8   76.70(  70)    0   2  |    0   5  |   77.59  112 |   77.75  110 |   77.27  110 |   75.93  122  BIG EAST
 113  San Francisco           =  77.33    9   3   72.62( 141)    0   0  |    0   1  |   77.59  111 |   77.03  113 |   76.81  114 |   79.67   95  WCC
 114  Massachusetts           =  77.04    7   6   73.52( 129)    0   2  |    0   2  |   77.15  114 |   76.96  114 |   76.73  116 |   76.63  117  MAC
 115  UTSA                    =  76.59    5   6   78.64(  49)    0   2  |    0   2  |   76.54  117 |   76.50  115 |   76.94  112 |   76.38  119  AMERICAN
 116  Texas State             =  76.55   14   0   60.82( 355)    0   0  |    0   0  |   76.84  115 |   76.47  116 |   75.46  127 |   80.39   91  PAC-12
 117  Loyola Marymount        =  76.29    9   4   70.42( 207)    0   0  |    0   1  |   76.51  118 |   76.44  117 |   75.13  129 |   77.08  111  WCC
 118  Liberty                 =  76.26    4   7   79.81(  42)    0   0  |    0   1  |   76.61  116 |   75.78  125 |   75.65  122 |   73.15  151  CUSA
 119  Purdue                  =  76.25    8   5   67.55( 283)    0   1  |    0   1  |   76.20  121 |   76.09  120 |   76.76  115 |   76.84  116  BIG TEN
 120  Ball State              =  76.23    4   8   80.77(  30)    0   3  |    0   3  |   76.12  122 |   76.00  121 |   77.17  111 |   75.39  127  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 121  UIC                     =  76.21   11   3   68.08( 269)    0   1  |    0   1  |   76.29  120 |   76.33  119 |   75.68  121 |   77.88  102  MVC
 122  California Baptist      =  75.93    8   4   72.18( 156)    0   0  |    0   1  |   76.02  124 |   76.34  118 |   74.82  130 |   77.62  104  BIG WEST
 123  Monmouth                =  75.86    8   3   67.85( 274)    0   1  |    0   1  |   76.31  119 |   75.85  122 |   73.93  143 |   75.32  128  CAA
 124  Belmont                 =  75.73    4   9   82.28(  21)    0   3  |    0   5  |   75.71  128 |   75.82  124 |   75.64  123 |   74.65  135  MVC
 125  George Washington       =  75.72    7   6   70.83( 195)    0   0  |    0   1  |   75.78  127 |   75.70  126 |   75.50  126 |   72.54  158  A10
 126  UC Irvine               =  75.69    6   5   68.15( 266)    0   1  |    0   1  |   75.84  126 |   75.20  132 |   75.99  119 |   73.01  152  BIG WEST
 127  DePaul                  =  75.64   10   6   70.69( 198)    0   1  |    0   3  |   75.86  125 |   75.84  123 |   74.36  137 |   75.81  125  BIG EAST
 128  North Texas             =  75.59    6   4   70.57( 203)    0   2  |    0   2  |   75.47  134 |   75.54  128 |   76.23  118 |   76.87  114  AMERICAN
 129  UC Santa Barbara        =  75.57    6   4   68.31( 261)    0   0  |    0   1  |   76.03  123 |   75.05  137 |   74.53  134 |   72.97  154  BIG WEST
 130  Pepperdine              =  75.53    7   5   71.43( 180)    0   0  |    0   1  |   75.63  129 |   75.08  135 |   75.88  120 |   74.55  136  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 131  Dayton                  =  75.49    8   4   70.60( 199)    0   0  |    0   1  |   75.48  133 |   75.48  129 |   75.52  125 |   75.88  124  A10
 132  Grand Canyon            =  75.31    8   4   70.91( 193)    0   0  |    1   0  |   75.58  131 |   75.13  134 |   74.47  136 |   77.50  105  MOUNTAIN WEST
 133  Washington State        =  75.27    5  10   80.11(  37)    0   1  |    0   4  |   75.63  130 |   75.07  136 |   74.13  142 |   71.30  168  PAC-12
 134  Memphis                 =  75.26    8   3   75.12(  91)    0   1  |    1   2  |   75.43  135 |   75.60  127 |   73.92  144 |   80.42   90  AMERICAN
 135  Eastern Washington      =  75.23    7   4   70.88( 194)    0   0  |    0   1  |   75.38  136 |   75.22  131 |   74.59  133 |   73.42  148  BIG SKY
 136  Florida Gulf Coast      =  75.17    6   7   77.57(  61)    0   2  |    0   3  |   75.55  132 |   74.87  140 |   74.14  140 |   73.89  144  ATLANTIC SUN
 137  UC San Diego            =  75.10    6   4   70.54( 204)    0   1  |    0   1  |   75.08  138 |   75.44  130 |   74.52  135 |   75.20  129  BIG WEST
 138  Lehigh                  =  75.09    5   6   77.80(  57)    0   2  |    0   3  |   75.28  137 |   75.14  133 |   74.20  138 |   73.44  147  PATRIOT
 139  UCF                     =  75.01   11   4   65.48( 322)    0   0  |    0   1  |   74.93  140 |   74.97  138 |   75.42  128 |   77.06  112  BIG 12
 140  Southern Miss           =  74.89    8   5   68.84( 242)    0   0  |    0   1  |   74.94  139 |   74.93  139 |   74.62  132 |   73.35  149  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 141  Texas A&M               =  74.84   10   4   63.58( 334)    0   1  |    0   2  |   74.70  142 |   74.79  142 |   75.56  124 |   77.84  103  SEC
 142  Stony Brook             =  74.67    7   3   72.14( 159)    0   0  |    0   2  |   74.82  141 |   74.82  141 |   73.78  145 |   75.19  130  CAA
 143  Jacksonville            =  74.49    2   5   82.50(  18)    0   0  |    0   2  |   74.55  143 |   74.51  144 |   74.17  139 |   72.01  161  ATLANTIC SUN
 144  SMU                     =  74.38   10   6   68.81( 244)    0   0  |    1   0  |   74.53  144 |   74.52  143 |   73.48  146 |   74.00  141  ACC
 145  Boston College          =  74.20    8   6   72.50( 146)    0   0  |    1   3  |   74.47  145 |   73.29  147 |   74.73  131 |   74.26  139  ACC
 146  Chattanooga             =  73.67    9   3   66.40( 310)    0   0  |    1   0  |   73.73  146 |   73.25  148 |   74.13  141 |   74.71  134  SOCON
 147  New Mexico State        =  73.58    9   4   67.78( 277)    0   0  |    0   0  |   73.70  147 |   73.59  146 |   73.04  150 |   71.13  170  CUSA
 148  Youngstown State        =  73.51    4   6   74.28( 111)    0   1  |    0   2  |   73.60  149 |   73.66  145 |   72.85  154 |   70.91  172  HORIZON
 149  Elon                    =  73.38    6   5   69.85( 227)    0   1  |    0   2  |   73.63  148 |   73.20  150 |   72.63  155 |   70.54  177  CAA
 150  Ohio                    =  73.16    5   4   74.69( 101)    0   0  |    0   0  |   73.11  151 |   73.23  149 |   73.26  147 |   74.48  137  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 151  Binghamton              =  73.07    7   6   76.20(  73)    0   0  |    0   1  |   73.08  152 |   73.12  151 |   72.98  152 |   75.91  123  AM. EAST
 152  High Point              =  72.97    6   7   68.09( 267)    0   0  |    0   0  |   73.40  150 |   72.55  153 |   71.89  164 |   69.62  190  BIG SOUTH
 153  Towson                  =  72.71    6   4   72.46( 147)    0   2  |    0   2  |   72.88  154 |   72.90  152 |   71.59  167 |   72.64  157  CAA
 154  Sacramento State        =  72.59    6   4   67.27( 286)    0   0  |    0   0  |   72.92  153 |   72.11  158 |   72.01  160 |   70.57  176  BIG WEST
 155  UMBC                    =  72.53    6   6   68.09( 268)    0   1  |    0   1  |   72.67  155 |   72.53  156 |   71.91  162 |   68.69  199  AM. EAST
 156  Coastal Carolina        =  72.46    6   6   71.99( 161)    0   0  |    0   3  |   72.54  156 |   72.55  154 |   71.90  163 |   71.62  165  SUN BELT
 157  Central Arkansas        =  72.41    3   6   74.48( 107)    0   1  |    0   1  |   72.18  158 |   72.55  155 |   73.19  148 |   68.71  198  UAC
 158  Sam Houston             =  72.14    5   3   74.67( 102)    0   0  |    0   1  |   72.03  161 |   71.94  160 |   72.98  153 |   76.38  118  CUSA
 159  Drexel                  =  72.11    6   5   70.82( 196)    0   0  |    0   1  |   72.04  160 |   72.35  157 |   71.95  161 |   72.53  159  CAA
 160  New Mexico              =  72.04    3   7   76.10(  77)    0   0  |    0   1  |   71.99  164 |   71.96  159 |   72.39  157 |   70.73  175  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 161  VCU                     =  72.01    7   5   66.87( 300)    0   1  |    0   2  |   72.26  157 |   71.93  161 |   71.11  174 |   69.84  187  A10
 162  Furman                  =  71.96    7   5   66.25( 312)    0   0  |    0   0  |   72.09  159 |   71.59  168 |   72.07  159 |   68.33  207  SOCON
 163  Hawai'i                 =  71.95    2   9   80.14(  36)    0   0  |    0   3  |   71.78  166 |   71.75  164 |   73.01  151 |   70.25  180  MOUNTAIN WEST
 164  UC Davis                =  71.85    4   8   74.17( 114)    0   0  |    0   0  |   72.02  162 |   71.84  163 |   71.16  172 |   69.38  192  MOUNTAIN WEST
 165  Howard                  =  71.80    4  11   75.90(  79)    0   0  |    0   1  |   71.82  165 |   71.88  162 |   71.52  168 |   67.16  220  MEAC
 166  La Salle                =  71.71    5   6   76.18(  74)    0   0  |    0   1  |   71.71  168 |   71.65  167 |   71.81  165 |   74.76  133  A10
 167  Austin Peay             =  71.70    5   6   69.53( 234)    0   0  |    0   0  |   71.77  167 |   71.70  165 |   71.45  169 |   68.43  202  UAC
 168  St. Thomas              =  71.65    5   6   74.40( 108)    0   1  |    0   2  |   72.01  163 |   71.48  169 |   70.44  181 |   71.53  166  SUMMIT
 169  Northern Iowa           =  71.59    3   9   80.62(  33)    0   2  |    0   3  |   71.51  169 |   71.35  170 |   72.39  156 |   70.06  184  MVC
 170  South Dakota            =  71.50    5   6   67.60( 280)    0   0  |    0   0  |   71.50  170 |   71.66  166 |   71.23  171 |   68.64  201  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 171  Arkansas State          =  71.22    4   9   71.94( 166)    0   1  |    0   1  |   70.93  177 |   70.84  175 |   73.15  149 |   68.14  211  SUN BELT
 172  Boise State             =  71.17    6   7   66.91( 298)    0   0  |    0   1  |   71.12  174 |   70.96  174 |   71.77  166 |   68.34  206  PAC-12
 173  William & Mary          =  71.12    6   3   68.72( 248)    0   0  |    0   1  |   71.14  172 |   70.97  173 |   71.35  170 |   73.95  143  CAA
 174  Vermont                 =  71.09    7   4   68.49( 256)    0   0  |    0   2  |   70.95  176 |   70.81  176 |   72.21  158 |   76.15  120  AM. EAST
 175  Idaho State             =  71.05    6   6   70.95( 192)    0   0  |    0   1  |   71.11  175 |   71.05  172 |   70.75  176 |   71.09  171  BIG SKY
 176  Southern Utah           =  71.03    4   7   74.02( 119)    0   0  |    0   2  |   71.13  173 |   71.24  171 |   70.22  184 |   68.40  203  BIG SKY
 177  Duquesne                =  70.87   10   3   66.64( 305)    0   1  |    0   1  |   71.15  171 |   70.40  178 |   70.50  179 |   75.07  132  A10
 178  Holy Cross              =  70.81    5   7   75.03(  94)    0   0  |    0   1  |   70.84  178 |   70.72  177 |   70.87  175 |   70.80  173  PATRIOT
 179  Southern Illinois       =  70.30    9   4   65.82( 316)    0   0  |    0   1  |   70.27  180 |   70.38  179 |   70.25  183 |   71.20  169  MVC
 180  Radford                 =  70.13    5   6   78.55(  50)    0   1  |    0   3  |   70.25  181 |   70.16  182 |   69.54  189 |   73.61  145  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 181  App State               =  70.09    5   7   75.61(  85)    0   0  |    0   1  |   70.28  179 |   70.19  181 |   69.07  193 |   71.66  164  SUN BELT
 182  Providence              =  69.99    4  11   75.39(  87)    0   1  |    0   3  |   69.98  183 |   69.92  184 |   70.19  185 |   65.91  229  BIG EAST
 183  East Tennessee State    =  69.98    9   4   64.41( 329)    0   1  |    0   2  |   70.09  182 |   70.11  183 |   69.25  191 |   72.02  160  SOCON
 184  Saint Louis             =  69.93    7   8   70.34( 212)    0   0  |    0   0  |   69.87  184 |   70.25  180 |   69.59  188 |   68.72  197  A10
 185  Charleston              =  69.86    4   5   72.77( 137)    0   1  |    0   2  |   69.68  187 |   69.60  190 |   71.12  173 |   73.20  150  CAA
 186  Charlotte               =  69.82    4   7   71.80( 168)    0   0  |    0   0  |   69.69  186 |   69.74  186 |   70.49  180 |   68.73  196  AMERICAN
 187  Bradley                 =  69.81    7   7   72.64( 140)    0   0  |    0   2  |   69.79  185 |   69.89  185 |   69.75  186 |   72.99  153  MVC
 188  Eastern Kentucky        =  69.68    8   3   62.66( 341)    0   1  |    0   1  |   69.54  189 |   69.67  188 |   70.28  182 |   74.26  140  UAC
 189  Florida Atlantic        =  69.56    6   7   70.07( 219)    0   1  |    0   2  |   69.58  188 |   69.64  189 |   69.30  190 |   67.93  213  AMERICAN
 190  Navy                    =  69.46    5   7   77.76(  59)    0   1  |    0   3  |   69.39  190 |   69.56  191 |   69.60  187 |   73.58  146  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 191  Utah Valley             =  69.37    5   5   72.52( 143)    0   0  |    0   2  |   69.29  191 |   69.73  187 |   69.03  194 |   70.79  174  BIG WEST
 192  Penn State              =  69.23    2  11   82.44(  19)    0   2  |    0   4  |   69.02  193 |   68.98  193 |   70.55  178 |   69.09  193  BIG TEN
 193  Maine                   =  68.98    5   8   78.26(  52)    0   1  |    0   5  |   68.99  194 |   68.99  192 |   68.90  198 |   71.49  167  AM. EAST
 194  Fairleigh Dickinson     =  68.93    6   7   69.63( 231)    0   4  |    0   4  |   69.16  192 |   68.37  201 |   68.99  197 |   70.14  183  NEC
 195  Iona                    =  68.87    8   5   67.04( 294)    0   1  |    0   1  |   68.88  195 |   68.94  195 |   68.71  199 |   68.86  195  METRO
 196  Air Force               =  68.85    4   8   69.84( 228)    0   0  |    0   0  |   68.88  196 |   68.95  194 |   68.55  200 |   66.09  225  MOUNTAIN WEST
 197  Bowling Green           =  68.69    5   6   69.83( 229)    0   1  |    0   1  |   68.63  200 |   68.64  198 |   69.02  195 |   68.27  209  MAC
 198  Robert Morris           =  68.65    6   6   71.09( 190)    0   0  |    0   3  |   68.68  198 |   68.66  197 |   68.50  202 |   69.95  186  HORIZON
 199  Georgia Southern        =  68.64    3   9   67.05( 293)    0   0  |    0   0  |   68.39  203 |   68.10  203 |   70.72  177 |   64.61  248  SUN BELT
 200  San Diego               =  68.63    9   5   67.20( 288)    0   0  |    0   1  |   68.87  197 |   68.81  196 |   67.29  211 |   70.50  178  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 201  Montana                 =  68.52    4   5   79.12(  45)    0   0  |    0   2  |   68.65  199 |   68.59  199 |   67.84  207 |   69.97  185  BIG SKY
 202  Pacific                 =  68.43    5   7   72.05( 160)    0   1  |    0   1  |   68.47  202 |   68.40  200 |   68.28  204 |   69.43  191  WCC
 203  Western Michigan        =  68.38    5   5   70.60( 200)    0   0  |    0   1  |   68.48  201 |   67.80  204 |   69.01  196 |   68.34  205  MAC
 204  East Texas A&M          =  68.24    4   7   72.43( 148)    0   1  |    0   1  |   68.34  204 |   68.35  202 |   67.61  209 |   64.08  257  SOUTHLAND
 205  Old Dominion            =  67.42    4   7   74.86(  97)    0   1  |    0   3  |   67.21  207 |   67.74  205 |   67.73  208 |   71.83  162  SUN BELT
 206  Brown                   =  67.41    6   7   67.32( 285)    0   1  |    0   1  |   67.10  209 |   67.22  209 |   69.10  192 |   67.39  218  IVY
 207  Florida International   =  67.23    5   5   62.08( 345)    0   0  |    0   1  |   67.02  210 |   67.02  211 |   68.52  201 |   65.24  237  CUSA
 208  Troy                    =  67.22    5   7   69.92( 224)    0   1  |    0   2  |   67.01  211 |   67.08  210 |   68.36  203 |   70.24  181  SUN BELT
 209  UNC Wilmington          =  67.20    6   2   59.28( 360)    0   0  |    0   0  |   67.37  205 |   67.53  206 |   65.88  231 |   65.13  241  CAA
 210  Western Kentucky        =  67.20    4   6   69.66( 230)    0   1  |    0   1  |   67.35  206 |   67.32  207 |   66.32  223 |   64.72  246  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 211  Delaware                =  67.16    4   7   72.99( 135)    0   0  |    0   3  |   67.11  208 |   67.29  208 |   67.14  214 |   63.87  259  CUSA
 212  Longwood                =  66.95    4   6   72.59( 142)    0   0  |    0   0  |   66.95  212 |   66.96  213 |   66.93  217 |   68.69  200  BIG SOUTH
 213  Stephen F. Austin       =  66.85    4   5   71.72( 171)    0   0  |    0   0  |   66.73  213 |   66.48  219 |   68.05  205 |   69.62  189  SOUTHLAND
 214  Eastern Michigan        =  66.63    2   9   74.64( 104)    0   1  |    0   3  |   66.61  214 |   66.54  218 |   66.90  219 |   63.09  269  MAC
 215  Drake                   =  66.63    6   8   68.77( 246)    0   1  |    0   1  |   66.45  215 |   66.97  212 |   66.80  220 |   66.57  223  MVC
 216  Bryant                  =  66.57    8   3   60.00( 358)    0   0  |    0   0  |   66.42  216 |   66.87  214 |   66.64  222 |   68.91  194  AM. EAST
 217  Akron                   =  66.31    5   7   75.08(  93)    0   2  |    0   3  |   66.41  217 |   66.41  221 |   65.72  233 |   67.81  215  MAC
 218  Purdue Fort Wayne       =  66.30    5   7   66.64( 304)    0   0  |    0   0  |   66.14  222 |   66.19  225 |   67.15  213 |   65.92  227  HORIZON
 219  Detroit Mercy           =  66.29    6   7   67.56( 281)    0   3  |    0   3  |   66.38  220 |   66.43  220 |   65.63  235 |   63.63  263  HORIZON
 220  North Florida           =  66.29    5   7   72.15( 158)    0   0  |    0   0  |   66.39  219 |   66.81  216 |   64.89  244 |   66.19  224  ATLANTIC SUN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 221  Loyola Chicago          =  66.24    5   9   74.03( 118)    0   0  |    0   1  |   66.07  225 |   66.07  226 |   67.27  212 |   68.32  208  A10
 222  Tarleton State          =  66.22    4   4   70.15( 217)    0   2  |    0   2  |   66.10  223 |   66.24  223 |   66.66  221 |   68.38  204  UAC
 223  Lamar                   =  66.04    4   7   69.48( 235)    0   0  |    0   0  |   65.88  226 |   65.82  228 |   67.12  215 |   65.20  238  SOUTHLAND
 224  Kansas City             =  66.02    4   9   74.80(  99)    0   2  |    0   2  |   66.08  224 |   65.86  227 |   66.07  229 |   64.29  254  SUMMIT
 225  UT Arlington            =  65.97    4   6   68.20( 263)    0   1  |    0   1  |   66.40  218 |   65.13  232 |   65.69  234 |   65.18  239  UAC
 226  Seattle U               =  65.95    5   6   66.91( 299)    0   1  |    0   1  |   65.86  227 |   66.70  217 |   64.92  243 |   61.54  283  WCC
 227  Samford                 =  65.94    4   7   75.89(  80)    0   0  |    0   3  |   66.16  221 |   64.68  237 |   67.33  210 |   66.08  226  SOCON
 228  McNeese                 =  65.92    4   8   70.38( 208)    0   1  |    0   1  |   65.60  231 |   65.57  231 |   67.94  206 |   67.50  216  SOUTHLAND
 229  UAB                     =  65.92    5   6   64.93( 323)    0   0  |    0   1  |   65.73  230 |   66.23  224 |   66.12  226 |   65.91  228  AMERICAN
 230  Western Illinois        =  65.90    5   5   68.41( 259)    0   2  |    0   2  |   65.25  233 |   66.85  215 |   66.92  218 |   71.79  163  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 231  St. Bonaventure         =  65.84    8   4   64.14( 332)    0   0  |    0   0  |   65.80  229 |   65.81  229 |   66.08  228 |   69.76  188  A10
 232  Yale                    =  65.79    7   4   62.60( 342)    0   0  |    0   0  |   65.82  228 |   65.57  230 |   66.09  227 |   65.90  230  IVY
 233  Southern                =  65.76    0  12   98.87(   2)    0   7  |    0   8  |   65.42  232 |   66.27  222 |   66.23  225 |   64.89  245  SWAC
 234  Weber State             =  65.08    4   5   66.38( 311)    0   0  |    0   1  |   64.98  235 |   65.05  233 |   65.53  238 |   64.13  255  BIG SKY
 235  Lindenwood              =  65.04    2  11   71.41( 182)    0   1  |    0   1  |   64.61  238 |   64.96  235 |   67.03  216 |   62.31  274  OVC
 236  Hofstra                 =  64.99    5   4   65.98( 315)    0   0  |    0   0  |   64.94  236 |   65.02  234 |   65.12  242 |   67.91  214  CAA
 237  Oral Roberts            =  64.84    2  10   79.99(  39)    0   3  |    0   4  |   64.53  239 |   64.92  236 |   66.03  230 |   62.04  276  SUMMIT
 238  Wichita State           =  64.79    5   7   68.62( 251)    0   1  |    0   1  |   65.01  234 |   63.94  249 |   65.43  239 |   65.13  242  AMERICAN
 239  NJIT                    =  64.56    9   3   60.69( 356)    0   0  |    0   0  |   64.43  240 |   64.40  241 |   65.40  240 |   70.34  179  AM. EAST
 240  West Georgia            =  64.55    7   4   60.34( 357)    0   0  |    0   1  |   64.37  242 |   64.07  247 |   66.24  224 |   67.25  219  UAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 241  Milwaukee               =  64.47    3  10   74.19( 113)    0   0  |    0   2  |   64.65  237 |   64.66  238 |   63.35  261 |   62.59  273  HORIZON
 242  UAlbany                 =  64.45    9   5   64.48( 328)    0   1  |    0   2  |   64.22  244 |   64.36  242 |   65.62  236 |   72.69  156  AM. EAST
 243  New Hampshire           =  64.45    7   5   61.78( 349)    0   0  |    0   0  |   64.41  241 |   64.52  239 |   64.53  246 |   63.86  260  AM. EAST
 244  Nevada                  =  64.43    3  10   71.31( 185)    0   0  |    0   0  |   64.31  243 |   64.21  245 |   65.32  241 |   63.69  262  MOUNTAIN WEST
 245  Bucknell                =  64.26    3   9   68.43( 258)    0   0  |    0   0  |   64.21  245 |   64.28  243 |   64.40  249 |   58.44  303  PATRIOT
 246  Cal State Fullerton     =  64.25    5   5   67.25( 287)    0   0  |    0   0  |   63.99  248 |   64.14  246 |   65.57  237 |   67.13  221  BIG WEST
 247  UL Monroe               =  64.17    2  10   75.42(  86)    0   1  |    0   3  |   63.74  251 |   64.27  244 |   65.80  232 |   63.26  267  SUN BELT
 248  Incarnate Word          =  64.14    5   6   71.15( 189)    0   0  |    0   0  |   64.19  246 |   63.88  251 |   64.41  248 |   67.45  217  SOUTHLAND
 249  UTEP                    =  64.08    7   5   67.11( 290)    0   0  |    0   0  |   64.17  247 |   64.02  248 |   63.83  254 |   68.04  212  MOUNTAIN WEST
 250  Oakland                 =  63.88    4   7   77.32(  65)    0   0  |    0   2  |   63.99  249 |   63.87  252 |   63.48  260 |   67.04  222  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 251  North Alabama           =  63.81    5   5   63.30( 336)    0   1  |    0   3  |   63.77  250 |   63.93  250 |   63.73  255 |   65.61  233  UAC
 252  Siena                   =  63.74    8   6   62.71( 340)    0   0  |    0   0  |   63.61  253 |   64.51  240 |   62.84  264 |   65.56  236  METRO
 253  North Carolina A&T      =  63.73    3   6   71.75( 170)    0   1  |    0   1  |   63.73  252 |   63.80  253 |   63.60  258 |   64.69  247  CAA
 254  San José State          =  63.48    6   6   70.18( 215)    0   2  |    0   3  |   63.54  254 |   63.55  255 |   63.13  262 |   65.74  232  MOUNTAIN WEST
 255  Tennessee Tech          =  63.42    5   6   64.31( 330)    0   0  |    0   1  |   63.23  257 |   63.36  258 |   64.39  250 |   64.90  244  SOCON
 256  Nicholls                =  63.34    3   7   65.66( 320)    0   0  |    0   0  |   63.36  256 |   63.41  256 |   63.10  263 |   59.61  294  SOUTHLAND
 257  Louisiana               =  63.33    5   8   68.51( 255)    0   0  |    0   0  |   63.37  255 |   63.65  254 |   62.60  268 |   61.88  278  SUN BELT
 258  Cleveland State         =  63.23    6   7   64.63( 326)    0   0  |    0   0  |   63.07  259 |   63.41  257 |   63.61  257 |   65.09  243  HORIZON
 259  UT Rio Grande Valley    =  63.23    2  11   76.96(  68)    0   1  |    0   2  |   63.10  258 |   63.12  259 |   63.98  252 |   61.31  286  SOUTHLAND
 260  Denver                  =  63.11    4   8   72.42( 149)    0   1  |    0   2  |   62.92  261 |   62.79  264 |   64.48  247 |   64.37  252  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 261  IU Indianapolis         =  63.05    3   9   71.39( 183)    0   0  |    0   0  |   62.94  260 |   62.95  261 |   63.70  256 |   61.79  280  HORIZON
 262  East Carolina           =  63.01    5   7   63.24( 338)    0   0  |    0   1  |   62.60  264 |   63.01  260 |   64.81  245 |   64.37  251  AMERICAN
 263  Western Carolina        =  62.72    8   3   58.32( 363)    0   0  |    0   1  |   62.82  262 |   62.88  262 |   62.03  274 |   64.35  253  SOCON
 264  Fordham                 =  62.72    6   6   59.18( 361)    0   1  |    0   1  |   62.56  266 |   62.44  267 |   63.95  253 |   62.09  275  A10
 265  Sacred Heart            =  62.60    3   9   67.40( 284)    0   0  |    0   1  |   62.68  263 |   62.65  265 |   62.17  271 |   55.82  323  METRO
 266  Indiana State           =  62.53    6   8   68.64( 250)    0   0  |    0   1  |   62.59  265 |   62.88  263 |   61.60  278 |   62.80  271  MVC
 267  Dartmouth               =  62.31    5   6   64.30( 331)    0   0  |    0   2  |   62.38  267 |   62.50  266 |   61.65  277 |   61.38  284  IVY
 268  SIU Edwardsville        =  62.30    5   6   68.56( 254)    0   1  |    0   1  |   62.27  268 |   62.12  268 |   62.80  266 |   65.60  234  OVC
 269  Quinnipiac              =  62.11    3   9   67.60( 279)    0   0  |    0   1  |   61.99  269 |   61.20  279 |   64.31  251 |   63.44  265  METRO
 270  Norfolk State           =  62.01    4   8   79.84(  41)    0   2  |    0   3  |   61.82  273 |   62.02  269 |   62.81  265 |   70.20  182  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 271  Alabama A&M             =  61.98    2   7   83.50(  14)    0   2  |    0   4  |   61.68  274 |   61.84  272 |   63.54  259 |   64.38  250  SWAC
 272  Mercyhurst              =  61.92    3  10   68.89( 240)    0   2  |    0   2  |   61.93  270 |   61.88  270 |   61.96  275 |   56.32  319  NEC
 273  Cal State Northridge    =  61.91    3   5   70.05( 221)    0   0  |    0   0  |   61.90  271 |   61.86  271 |   62.08  272 |   64.09  256  BIG WEST
 274  South Carolina Upstate  =  61.81    7   4   61.77( 350)    0   0  |    0   1  |   61.86  272 |   61.75  274 |   61.71  276 |   64.52  249  BIG SOUTH
 275  UNC Greensboro          =  61.68    4   5   67.07( 292)    0   0  |    0   2  |   61.51  275 |   61.56  275 |   62.65  267 |   63.48  264  SOCON
 276  Little Rock             =  61.45    2   9   76.13(  76)    0   2  |    0   2  |   61.16  277 |   61.78  273 |   62.04  273 |   63.38  266  UAC
 277  Wofford                 =  61.22    5   6   69.38( 237)    0   1  |    0   2  |   60.98  280 |   61.19  280 |   62.31  270 |   65.58  235  SOCON
 278  Utah State              =  61.15    2  12   75.16(  90)    0   2  |    0   4  |   61.11  279 |   61.28  277 |   61.04  280 |   58.92  299  PAC-12
 279  Northern Arizona        =  61.12    2   8   80.39(  35)    0   1  |    0   3  |   61.22  276 |   61.11  281 |   60.74  282 |   65.14  240  BIG SKY
 280  Bethune-Cookman         =  61.09    5   6   65.71( 319)    0   0  |    0   2  |   61.15  278 |   61.35  276 |   60.37  286 |   59.22  297  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 281  Canisius                =  60.70    6   8   67.07( 291)    0   1  |    0   1  |   60.88  281 |   60.76  283 |   59.84  290 |   61.62  282  METRO
 282  Jacksonville State      =  60.49    2   7   65.82( 317)    0   0  |    0   0  |   60.14  286 |   60.78  282 |   61.48  279 |   60.11  292  CUSA
 283  Wyoming                 =  60.33    3   9   76.43(  71)    0   0  |    0   0  |   60.27  282 |   60.35  286 |   60.58  283 |   65.86  231  MOUNTAIN WEST
 284  Central Michigan        =  60.30    2   9   80.68(  32)    0   3  |    0   4  |   60.07  288 |   59.66  291 |   62.52  269 |   68.18  210  MAC
 285  Kent State              =  60.26    1  10   71.59( 174)    0   1  |    0   2  |   60.02  289 |   60.50  284 |   60.85  281 |   62.02  277  MAC
 286  Stetson                 =  60.19    2  11   74.01( 121)    0   1  |    0   3  |   60.20  284 |   60.01  288 |   60.51  285 |   59.99  293  ATLANTIC SUN
 287  Marist                  =  60.16    3  10   66.77( 302)    0   0  |    0   0  |   60.25  283 |   60.16  287 |   59.79  291 |   57.84  308  METRO
 288  Loyola Maryland         =  60.12    3   7   68.40( 260)    0   0  |    0   0  |   60.18  285 |   60.40  285 |   59.36  298 |   61.24  287  PATRIOT
 289  Wright State            =  59.97    1  10   72.16( 157)    0   2  |    0   3  |   60.07  287 |   59.56  292 |   60.28  288 |   56.13  321  HORIZON
 290  Winthrop                =  59.78    3   9   69.42( 236)    0   1  |    0   1  |   59.65  291 |   59.88  289 |   60.11  289 |   57.92  307  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 291  Hampton                 =  59.76    2   7   67.69( 278)    0   0  |    0   0  |   59.31  294 |   61.20  278 |   59.01  302 |   56.35  318  CAA
 292  Eastern Illinois        =  59.63    2  13   78.29(  51)    0   1  |    0   2  |   59.76  290 |   59.49  293 |   59.35  299 |   57.57  312  OVC
 293  Valparaiso              =  59.60    1  12   73.40( 130)    0   0  |    0   2  |   59.62  292 |   59.67  290 |   59.38  296 |   51.39  346  MVC
 294  Southeast Missouri Stat =  59.41    3  11   76.26(  72)    0   2  |    0   2  |   59.41  293 |   58.82  298 |   60.54  284 |   63.24  268  OVC
 295  Northeastern            =  59.11    4   6   62.06( 346)    0   0  |    0   0  |   59.12  295 |   59.39  294 |   58.51  307 |   58.62  301  CAA
 296  Arkansas-Pine Bluff     =  58.96    2  10   75.83(  82)    0   0  |    0   1  |   58.95  296 |   58.98  295 |   58.97  304 |   57.37  314  SWAC
 297  Cornell                 =  58.85    5   7   63.27( 337)    0   1  |    0   1  |   58.75  298 |   58.88  296 |   59.20  300 |   61.12  290  IVY
 298  Georgia State           =  58.74    1  11   71.33( 184)    0   2  |    0   2  |   58.49  301 |   58.42  303 |   60.35  287 |   58.66  300  SUN BELT
 299  Northwestern State      =  58.71    3   9   73.10( 134)    0   3  |    0   3  |   58.53  300 |   58.76  299 |   59.37  297 |   61.62  281  SOUTHLAND
 300  Rider                   =  58.70    5   6   60.90( 353)    0   0  |    0   0  |   58.79  297 |   58.33  306 |   59.00  303 |   58.20  305  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 301  Lipscomb                =  58.68    1  10   73.57( 128)    0   1  |    0   2  |   58.53  299 |   58.55  302 |   59.52  294 |   55.86  322  ATLANTIC SUN
 302  South Alabama           =  58.60    3  10   72.22( 153)    0   1  |    0   1  |   58.27  302 |   58.87  297 |   59.51  295 |   63.98  258  SUN BELT
 303  Northern Kentucky       =  58.46    2  11   77.64(  60)    0   3  |    0   4  |   58.12  306 |   58.62  301 |   59.64  293 |   62.61  272  HORIZON
 304  Saint Mary's            =  58.41    1  11   72.66( 139)    0   0  |    0   0  |   58.19  304 |   58.25  307 |   59.69  292 |   60.87  291  WCC
 305  Cal State Bakersfield   =  58.18    1  10   71.28( 187)    0   2  |    0   3  |   58.26  303 |   58.11  308 |   57.99  309 |   54.72  330  BIG WEST
 306  Northern Illinois       =  58.18    3  10   66.56( 307)    0   1  |    0   1  |   58.18  305 |   58.42  304 |   57.76  310 |   58.26  304  HORIZON
 307  Buffalo                 =  58.12    4   8   68.59( 253)    0   0  |    0   1  |   58.07  307 |   58.72  300 |   57.22  312 |   61.33  285  MAC
 308  Campbell                =  58.06    2  12   70.54( 205)    0   0  |    0   2  |   57.92  308 |   57.83  310 |   59.09  301 |   59.28  296  CAA
 309  American University     =  57.90    1   9   70.70( 197)    0   0  |    0   1  |   57.85  309 |   57.95  309 |   58.06  308 |   53.48  336  PATRIOT
 310  UC Riverside            =  57.63    0   9   73.75( 124)    0   0  |    0   0  |   57.55  312 |   57.31  315 |   58.56  306 |   57.49  313  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 311  Morehead State          =  57.54    0  12   71.50( 178)    0   3  |    0   3  |   57.56  311 |   57.70  311 |   57.19  313 |   53.78  333  OVC
 312  Maryland Eastern Shore  =  57.54    1  11   82.71(  17)    0   0  |    0   2  |   57.18  313 |   57.64  312 |   58.86  305 |   61.81  279  MEAC
 313  Jackson State           =  57.45    1   8   74.93(  95)    0   0  |    0   1  |   57.63  310 |   57.39  314 |   56.76  316 |   57.12  315  SWAC
 314  Mercer                  =  57.24    7   4   58.66( 362)    0   0  |    0   1  |   57.16  314 |   57.40  313 |   57.29  311 |   63.85  261  SOCON
 315  Omaha                   =  56.85    5   9   71.43( 181)    0   1  |    0   2  |   56.73  316 |   58.40  305 |   54.47  327 |   61.21  289  SUMMIT
 316  Portland State          =  56.66    0  12   75.77(  84)    0   1  |    0   1  |   56.86  315 |   56.79  316 |   55.57  321 |   52.84  339  BIG SKY
 317  Tennessee State         =  56.18    4   9   73.84( 123)    0   3  |    0   4  |   56.22  318 |   56.04  319 |   56.27  318 |   61.22  288  OVC
 318  Coppin State            =  56.15    2  13   77.28(  66)    0   2  |    0   3  |   56.26  317 |   56.14  318 |   55.72  320 |   59.01  298  MEAC
 319  Alabama State           =  56.07    1   8   71.29( 186)    0   0  |    0   1  |   55.91  320 |   55.91  320 |   57.04  314 |   55.74  326  SWAC
 320  UMass Lowell            =  55.89    6   7   59.31( 359)    0   0  |    0   0  |   55.65  321 |   56.28  317 |   56.20  319 |   56.23  320  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 321  Long Island University  =  55.83    2   9   69.58( 232)    0   0  |    0   0  |   55.92  319 |   55.78  321 |   55.57  322 |   55.75  325  NEC
 322  Boston University       =  55.76    2  10   62.48( 344)    0   0  |    0   0  |   55.62  322 |   55.62  323 |   56.61  317 |   53.13  338  PATRIOT
 323  Kennesaw State          =  55.67    2   8   67.80( 276)    0   0  |    0   0  |   55.36  323 |   55.65  322 |   57.02  315 |   59.49  295  CUSA
 324  New Haven               =  55.22    2   9   66.63( 306)    0   1  |    0   3  |   55.29  324 |   55.40  324 |   54.55  326 |   51.46  345  NEC
 325  Grambling               =  54.95    1  11   81.39(  26)    0   2  |    0   3  |   55.17  325 |   54.79  327 |   54.31  328 |   57.66  310  SWAC
 326  Queens University       =  54.80    4   7   63.05( 339)    0   1  |    0   2  |   54.63  327 |   55.08  325 |   55.04  325 |   58.08  306  ATLANTIC SUN
 327  Utah Tech               =  54.70    2   8   69.01( 239)    0   0  |    0   0  |   54.63  326 |   54.54  328 |   55.25  324 |   58.48  302  BIG SKY
 328  Houston Christian       =  54.64    2  10   72.73( 138)    0   0  |    0   2  |   54.50  328 |   54.54  329 |   55.45  323 |   55.15  327  SOUTHLAND
 329  Cal Poly                =  54.20    2   6   72.20( 155)    0   2  |    0   2  |   54.27  329 |   54.13  331 |   54.03  331 |   57.80  309  BIG WEST
 330  SE Louisiana            =  54.02    3   9   70.99( 191)    0   3  |    0   3  |   53.96  330 |   54.15  330 |   54.07  330 |   55.76  324  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 331  UT Martin               =  54.01    3  10   74.90(  96)    0   0  |    0   3  |   53.63  334 |   54.98  326 |   53.88  332 |   62.99  270  OVC
 332  North Dakota            =  53.79    2   6   68.16( 264)    0   1  |    0   1  |   53.69  333 |   53.80  333 |   54.23  329 |   56.86  316  SUMMIT
 333  Manhattan               =  53.79    3   8   62.53( 343)    0   0  |    0   1  |   53.71  332 |   54.05  332 |   53.63  334 |   56.69  317  METRO
 334  Lafayette               =  53.56    1   9   64.93( 324)    0   0  |    0   2  |   53.80  331 |   52.90  335 |   53.79  333 |   51.79  344  PATRIOT
 335  Saint Peter's           =  53.11    1   9   73.12( 133)    0   0  |    0   1  |   52.97  335 |   53.43  334 |   53.12  336 |   50.96  351  METRO
 336  Le Moyne                =  52.69    3  10   70.30( 214)    0   2  |    0   3  |   52.67  336 |   52.23  337 |   53.62  335 |   52.76  340  NEC
 337  Texas A&M-Corpus Christ =  52.39    2   8   70.35( 210)    0   1  |    0   1  |   52.31  337 |   52.81  336 |   51.98  341 |   53.53  335  SOUTHLAND
 338  Stonehill               =  52.10    1  11   71.98( 162)    0   2  |    0   2  |   52.18  338 |   51.60  340 |   52.69  338 |   51.92  343  NEC
 339  Long Beach State        =  51.89    0  10   74.55( 106)    0   0  |    0   1  |   51.85  339 |   51.90  338 |   52.03  340 |   52.30  341  BIG WEST
 340  Merrimack               =  51.60    0  12   70.57( 202)    0   0  |    0   1  |   51.38  340 |   51.45  341 |   52.79  337 |   53.33  337  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 341  Evansville              =  51.51    1  13   68.88( 241)    0   2  |    0   2  |   51.30  341 |   51.69  339 |   52.08  339 |   53.71  334  MVC
 342  Florida A&M             =  49.73    0   9   71.95( 164)    0   0  |    0   1  |   49.56  344 |   49.96  342 |   50.00  345 |   47.13  357  SWAC
 343  West Florida            =  49.69    2   9   63.45( 335)    0   0  |    0   0  |   49.62  343 |   49.66  343 |   50.01  344 |   51.03  350  ATLANTIC SUN
 344  Colgate                 =  49.62    2   7   61.81( 348)    0   0  |    0   0  |   49.41  345 |   49.45  344 |   50.82  342 |   54.25  331  PATRIOT
 345  Morgan State            =  49.62    0  14   82.35(  20)    0   3  |    0   4  |   49.72  342 |   49.22  346 |   49.95  347 |   47.29  356  MEAC
 346  UNC Asheville           =  49.35    2   9   66.50( 308)    0   0  |    0   1  |   49.23  346 |   49.38  345 |   49.82  348 |   55.00  328  BIG SOUTH
 347  South Carolina State    =  49.16    6   9   61.11( 352)    0   0  |    0   1  |   49.15  347 |   48.72  348 |   49.98  346 |   54.19  332  MEAC
 348  Mount St. Mary's        =  48.93    3  10   69.90( 225)    0   2  |    0   3  |   48.66  348 |   48.72  347 |   50.49  343 |   57.62  311  METRO
 349  Gardner-Webb            =  48.35    0  12   65.59( 321)    0   1  |    0   2  |   48.18  349 |   48.59  349 |   48.66  350 |   47.49  355  BIG SOUTH
 350  North Carolina Central  =  48.10    1  14   71.58( 175)    0   2  |    0   3  |   47.70  350 |   48.56  350 |   48.93  349 |   51.38  347  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 351  Central Connecticut     =  47.02    3  11   66.09( 314)    0   0  |    0   1  |   47.39  351 |   46.46  352 |   46.51  353 |   51.09  349  NEC
 352  Presbyterian            =  46.79    0  10   68.84( 243)    0   0  |    0   0  |   46.94  352 |   46.95  351 |   45.87  355 |   40.80  362  BIG SOUTH
 353  Alcorn State            =  45.87    0   8   87.71(   5)    0   1  |    0   4  |   45.69  354 |   45.85  355 |   46.68  351 |   54.81  329  SWAC
 354  Bellarmine              =  45.86    0  11   75.82(  83)    0   2  |    0   2  |   45.86  353 |   45.76  356 |   46.09  354 |   39.49  363  ATLANTIC SUN
 355  Delaware State          =  45.64    1  11   73.69( 125)    0   0  |    0   1  |   45.30  355 |   46.35  353 |   45.81  356 |   51.97  342  MEAC
 356  Texas Southern          =  45.64    0  13   82.13(  22)    0   3  |    0   3  |   45.30  356 |   45.91  354 |   46.57  352 |   49.51  352  SWAC
 357  Chicago State           =  44.48    1  12   71.51( 177)    0   1  |    0   1  |   44.13  358 |   44.58  358 |   45.79  357 |   48.63  353  NEC
 358  Charleston Southern     =  44.42    1  13   69.90( 226)    0   0  |    0   0  |   44.14  357 |   44.59  357 |   45.29  358 |   51.21  348  BIG SOUTH
 359  Prairie View A&M        =  42.83    0   7   79.90(  40)    0   1  |    0   1  |   42.72  359 |   42.62  360 |   43.66  360 |   43.41  359  SWAC
 360  LSU New Orleans         =  42.03    0  13   68.61( 252)    0   0  |    0   1  |   41.37  360 |   42.66  359 |   43.70  359 |   43.13  360  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.47]                                               [  3.45]       [  3.44]       [  3.60]       [  3.01]
 361  Niagara                 =  41.45    1  11   64.04( 333)    0   1  |    0   1  |   41.19  361 |   41.71  361 |   42.05  361 |   44.37  358  METRO
 362  Mississippi Valley Stat =  39.30    0  14   68.76( 247)    0   0  |    0   1  |   38.50  362 |   40.37  362 |   40.74  362 |   41.83  361  SWAC
 363  Wagner                  =  38.17    0  10   74.27( 112)    0   0  |    0   3  |   37.46  363 |   38.77  363 |   40.09  363 |   48.40  354  NEC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.53     16   South Carolina
   2  BIG TEN                     96.78     18   Michigan
   3  ACC                         90.02     18   Duke
   4  BIG 12                      88.98     16   TCU
   5  BIG EAST                    84.61     11   UConn
   6  PAC-12                      76.02      9   Oregon State
   7  IVY                         75.19      8   Columbia
   8  A10                         75.03     14   Rhode Island
   9  AMERICAN                    74.48     13   South Florida
  10  WCC                         71.54     10   Portland
  11  SUN BELT                    70.42     14   James Madison
  12  BIG SKY                     70.36     11   Montana State
  13  MVC                         69.93     11   Murray State
  14  MAC                         69.79     12   Miami (OH)
  15  CUSA                        69.76     10   Missouri State
  16  MOUNTAIN WEST               69.57     10   UNLV
  17  SUMMIT                      69.01      8   South Dakota State
  18  UAC                         68.69      9   Abilene Christian
  19  CAA                         67.89     13   Monmouth
  20  AM. EAST                    66.84      9   Binghamton
  21  HORIZON                     66.29     12   Green Bay
  22  BIG WEST                    66.03     12   California Baptist
  23  SOCON                       65.31      9   Chattanooga
  24  PATRIOT                     63.46     10   Army
  25  OVC                         61.98      9   Southern Indiana
  26  ATLANTIC SUN                60.65      8   Florida Gulf Coast
  27  SOUTHLAND                   59.96     12   East Texas A&M
  28  METRO                       59.65     13   Fairfield
  29  BIG SOUTH                   57.84      9   High Point
  30  MEAC                        55.00      8   Howard
  31  SWAC                        53.30     12   Southern
  32  NEC                         52.93      9   Fairleigh Dickinson
```
