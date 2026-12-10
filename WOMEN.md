# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-08. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 08 Tuesday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.61 = 8.6 points. The chance of winning is about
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
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
   1  LSU                     = 122.60   11   0   67.28( 278)    0   0  |    3   0  |  123.00    1 |  122.11    1 |  121.77    1 |  115.85    4  SEC
   2  South Carolina          = 120.21   11   0   92.91(   3)    5   0  |    7   0  |  120.37    2 |  120.10    2 |  119.73    2 |  119.73    1  SEC
   3  Michigan                = 119.48   10   0   76.10(  88)    2   0  |    4   0  |  119.51    3 |  119.51    3 |  119.33    3 |  111.53    6  BIG TEN
   4  UConn                   = 115.86    7   3  101.76(   1)    4   3  |    4   3  |  115.81    4 |  116.11    5 |  115.57    5 |  112.23    5  BIG EAST
   5  Texas                   = 115.85   10   0   78.95(  49)    3   0  |    4   0  |  115.65    5 |  116.33    4 |  115.81    4 |  117.03    2  SEC
   6  USC                     = 111.69    9   1   80.99(  32)    2   1  |    3   1  |  112.06    6 |  111.53    6 |  110.39    6 |  101.98   12  BIG TEN
   7  UCLA                    = 107.71    9   0   80.91(  34)    1   0  |    3   0  |  107.66    7 |  107.51    7 |  108.29    7 |  116.79    3  BIG TEN
   8  Kentucky                = 106.67   10   0   67.96( 262)    0   0  |    3   0  |  106.63    9 |  107.06    8 |  106.12    8 |  103.53    9  SEC
   9  Notre Dame              = 106.53    9   0   78.70(  52)    1   0  |    3   0  |  106.75    8 |  106.57    9 |  105.50    9 |  104.00    8  ACC
  10  Duke                    = 105.35    6   3   82.56(  21)    0   2  |    1   3  |  105.49   10 |  105.36   10 |  104.70   11 |   99.81   18  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
  11  Iowa                    = 104.97    9   1   79.75(  39)    2   1  |    2   1  |  104.98   12 |  104.97   11 |  104.88   10 |  102.81   10  BIG TEN
  12  Maryland                = 104.70    8   2   75.79(  99)    0   2  |    1   2  |  104.81   13 |  104.78   12 |  104.05   13 |  100.21   15  BIG TEN
  13  TCU                     = 104.61   11   1   68.79( 248)    0   1  |    1   1  |  104.71   14 |  104.72   13 |  103.97   14 |  101.68   13  BIG 12
  14  Illinois                = 104.60    8   0   69.40( 239)    0   0  |    1   0  |  104.99   11 |  104.23   14 |  103.63   16 |   96.48   24  BIG TEN
  15  Louisville              = 104.23   11   1   67.15( 282)    1   1  |    1   1  |  104.39   15 |  104.00   15 |  103.97   15 |  104.89    7  ACC
  16  Tennessee               = 104.13   10   2   70.97( 209)    0   1  |    0   2  |  104.35   16 |  103.62   17 |  104.14   12 |   95.84   27  SEC
  17  Oklahoma                = 103.44    8   2   73.21( 152)    0   1  |    2   2  |  103.57   17 |  103.65   16 |  102.49   17 |  100.20   16  SEC
  18  Vanderbilt              = 102.43    9   2   65.71( 314)    0   2  |    0   2  |  102.48   18 |  102.62   18 |  101.84   18 |   98.14   21  SEC
  19  Ohio State              = 102.21    8   2   75.91(  94)    0   2  |    1   2  |  102.31   19 |  102.28   19 |  101.66   19 |  100.63   14  BIG TEN
  20  Nebraska                = 100.65    9   1   63.49( 335)    0   1  |    0   1  |  100.94   20 |  100.56   20 |   99.57   20 |   96.38   25  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
  21  Washington              =  99.21    8   1   74.52( 125)    1   1  |    1   1  |   99.54   21 |   98.41   22 |   99.25   21 |   96.04   26  BIG TEN
  22  Baylor                  =  98.46   10   1   67.21( 279)    0   1  |    0   1  |   98.70   22 |   98.21   23 |   97.89   23 |   93.78   31  BIG 12
  23  Oklahoma State          =  98.37    9   3   71.88( 186)    0   2  |    2   2  |   98.32   23 |   98.50   21 |   98.36   22 |   90.16   42  BIG 12
  24  Michigan State          =  97.91    9   1   66.83( 290)    0   0  |    0   1  |   97.95   24 |   97.87   24 |   97.83   25 |   97.96   23  BIG TEN
  25  Minnesota               =  97.80   10   0   76.90(  77)    0   0  |    0   0  |   97.82   25 |   97.69   25 |   97.87   24 |  102.08   11  BIG TEN
  26  North Carolina          =  96.94    8   3   83.23(  18)    0   3  |    1   3  |   96.89   26 |   97.20   26 |   96.67   28 |   98.79   20  ACC
  27  West Virginia           =  96.56    9   1   76.63(  83)    0   1  |    0   1  |   96.46   27 |   96.49   27 |   97.09   27 |   99.69   19  BIG 12
  28  Ole Miss                =  96.38    8   1   68.35( 253)    0   1  |    1   1  |   96.39   28 |   95.95   30 |   97.16   26 |   98.05   22  SEC
  29  Virginia Tech           =  96.20   10   0   73.20( 153)    3   0  |    3   0  |   96.23   29 |   96.16   28 |   96.16   30 |  100.08   17  ACC
  30  Alabama                 =  95.97   10   2   61.24( 349)    0   0  |    0   1  |   95.87   30 |   96.07   29 |   96.25   29 |   90.14   43  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
  31  NC State                =  95.75    8   3   81.29(  31)    0   2  |    0   3  |   95.82   31 |   95.59   32 |   95.78   31 |   94.76   29  ACC
  32  Mississippi State       =  95.62    9   1   71.56( 194)    0   1  |    2   1  |   95.68   32 |   95.89   31 |   94.89   32 |   92.79   33  SEC
  33  Miami                   =  92.75   10   1   66.26( 302)    0   1  |    0   1  |   93.04   33 |   91.89   34 |   93.08   34 |   91.62   37  ACC
  34  Oregon                  =  92.67    9   3   77.16(  71)    0   1  |    1   2  |   92.63   34 |   92.40   33 |   93.36   33 |   91.86   36  BIG TEN
  35  California              =  91.79   11   0   71.33( 201)    0   0  |    0   0  |   91.92   35 |   91.77   35 |   91.31   35 |   94.20   30  ACC
  36  Arizona State           =  91.36   11   0   66.40( 296)    0   0  |    0   0  |   91.43   38 |   91.39   37 |   91.02   36 |   91.88   35  BIG 12
  37  Butler                  =  91.33   11   0   67.91( 263)    0   0  |    0   0  |   91.53   36 |   91.31   38 |   90.47   38 |   86.68   50  BIG EAST
  38  Indiana                 =  91.25    9   2   71.89( 185)    0   0  |    0   1  |   91.47   37 |   91.39   36 |   90.05   39 |   85.55   56  BIG TEN
  39  Clemson                 =  90.21   10   2   66.05( 306)    0   2  |    0   2  |   90.29   39 |   90.25   39 |   89.76   40 |   90.75   40  ACC
  40  Iowa State              =  89.82   10   1   66.29( 300)    0   1  |    0   1  |   89.68   40 |   89.66   41 |   90.73   37 |   92.68   34  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
  41  Georgia                 =  89.35    8   3   71.75( 190)    0   0  |    0   2  |   89.29   43 |   89.41   43 |   89.46   42 |   88.10   44  SEC
  42  St. John's              =  89.26    7   3   75.39( 108)    0   2  |    0   2  |   89.44   41 |   89.52   42 |   88.02   49 |   82.13   74  BIG EAST
  43  BYU                     =  89.22    9   2   71.40( 199)    0   0  |    0   0  |   89.30   42 |   89.18   44 |   88.97   43 |   85.02   60  BIG 12
  44  Syracuse                =  89.18    9   1   72.17( 175)    1   0  |    2   0  |   89.12   44 |   89.11   46 |   89.57   41 |   93.10   32  ACC
  45  Columbia                =  89.00    8   3   81.82(  25)    0   3  |    0   3  |   88.96   45 |   89.17   45 |   88.88   44 |   91.50   38  IVY
  46  Virginia                =  88.63    7   4   75.52( 103)    0   1  |    0   2  |   88.49   47 |   89.84   40 |   86.96   55 |   84.05   65  ACC
  47  Villanova               =  88.45    6   5   83.62(  16)    0   2  |    0   2  |   88.45   48 |   88.46   47 |   88.42   45 |   87.02   48  BIG EAST
  48  Wisconsin               =  88.37    7   4   71.42( 197)    0   1  |    0   2  |   88.53   46 |   88.38   48 |   87.62   51 |   80.48   89  BIG TEN
  49  Colorado                =  88.24   10   0   70.94( 210)    0   0  |    2   0  |   88.24   49 |   88.27   50 |   88.23   47 |   95.56   28  BIG 12
  50  South Dakota State      =  88.19    5   4   86.44(   7)    0   3  |    0   3  |   88.14   50 |   88.28   49 |   88.23   48 |   87.12   47  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
  51  Princeton               =  87.86    9   3   81.91(  24)    0   1  |    1   1  |   87.86   51 |   87.85   52 |   87.92   50 |   90.61   41  IVY
  52  Rhode Island            =  87.76    5   4   78.85(  51)    0   0  |    0   3  |   87.75   52 |   87.91   51 |   87.51   53 |   82.75   71  A10
  53  Utah                    =  87.67    8   2   68.44( 252)    0   1  |    0   2  |   87.72   53 |   87.62   53 |   87.56   52 |   85.32   58  BIG 12
  54  Texas Tech              =  87.35    8   2   72.20( 174)    0   0  |    0   1  |   87.39   54 |   87.21   54 |   87.42   54 |   90.84   39  BIG 12
  55  Kansas State            =  87.16   10   3   71.83( 189)    0   1  |    0   3  |   87.28   55 |   86.30   58 |   88.25   46 |   86.12   52  BIG 12
  56  Fairfield               =  86.80    6   3   81.74(  26)    0   0  |    1   2  |   86.82   58 |   86.74   57 |   86.80   56 |   85.60   55  METRO
  57  Rutgers                 =  86.79   11   2   68.55( 250)    0   1  |    0   2  |   86.83   57 |   86.92   56 |   86.36   57 |   84.48   63  BIG TEN
  58  Harvard                 =  86.64    8   5   81.50(  30)    0   2  |    1   3  |   86.95   56 |   86.20   59 |   86.17   58 |   85.31   59  IVY
  59  Florida                 =  86.17    6   4   76.85(  78)    0   0  |    0   2  |   85.91   60 |   87.09   55 |   85.57   60 |   83.83   66  SEC
  60  Kansas                  =  85.92    7   3   75.26( 113)    0   2  |    0   3  |   86.03   59 |   85.75   60 |   85.77   59 |   86.78   49  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
  61  Montana State           =  85.68    3   3   84.40(  11)    0   2  |    0   2  |   85.77   61 |   85.70   61 |   85.27   61 |   81.88   82  BIG SKY
  62  Auburn                  =  85.31    9   2   75.86(  96)    0   0  |    1   1  |   85.35   62 |   85.42   63 |   84.94   62 |   87.22   46  SEC
  63  Miami (OH)              =  84.87    7   1   69.72( 236)    0   0  |    0   0  |   85.01   63 |   84.75   64 |   84.50   64 |   84.44   64  MAC
  64  Florida State           =  84.80    9   2   70.70( 215)    0   1  |    0   1  |   84.93   64 |   84.70   65 |   84.39   66 |   83.75   68  ACC
  65  Idaho                   =  84.70    6   1   72.06( 179)    0   0  |    0   0  |   84.43   66 |   85.44   62 |   84.45   65 |   82.12   75  BIG SKY
  66  Green Bay               =  84.45    6   3   79.63(  40)    0   2  |    1   2  |   84.56   65 |   84.63   66 |   83.67   68 |   82.62   72  HORIZON
  67  Richmond                =  84.31    9   2   69.85( 231)    0   0  |    1   0  |   84.22   67 |   84.24   67 |   84.84   63 |   86.32   51  A10
  68  James Madison           =  84.03    7   5   74.09( 134)    0   0  |    0   2  |   84.03   68 |   83.93   68 |   84.23   67 |   82.09   76  SUN BELT
  69  Louisiana Tech          =  83.71    6   3   72.38( 168)    0   0  |    0   2  |   83.71   69 |   83.79   69 |   83.57   69 |   82.16   73  SUN BELT
  70  Murray State            =  83.34    6   4   72.21( 173)    0   0  |    0   1  |   83.33   71 |   83.29   72 |   83.48   70 |   78.77  102  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
  71  UNLV                    =  83.31    4   5   81.91(  23)    0   2  |    0   4  |   83.37   70 |   83.33   71 |   83.02   71 |   80.08   92  MOUNTAIN WEST
  72  Rice                    =  83.26    9   1   68.18( 257)    0   0  |    0   0  |   83.31   72 |   83.36   70 |   82.85   73 |   87.75   45  AMERICAN
  73  Illinois State          =  82.81    8   2   72.05( 180)    0   0  |    0   1  |   82.88   74 |   82.88   73 |   82.41   75 |   81.36   84  MVC
  74  Seton Hall              =  82.81    5   7   85.19(   9)    0   2  |    0   4  |   82.81   75 |   82.74   74 |   82.90   72 |   81.25   85  BIG EAST
  75  Saint Joseph's          =  82.61    4   4   85.04(  10)    0   2  |    0   3  |   82.68   76 |   82.61   76 |   82.32   77 |   81.92   81  A10
  76  Pennsylvania            =  82.60    7   3   75.79(  98)    0   1  |    0   2  |   82.63   77 |   82.73   75 |   82.23   78 |   83.53   69  IVY
  77  Georgia Tech            =  82.54    6   5   78.16(  59)    0   1  |    1   4  |   82.47   78 |   82.54   77 |   82.82   74 |   81.93   80  ACC
  78  Santa Clara             =  82.37    7   2   75.17( 115)    0   0  |    0   1  |   82.37   79 |   82.38   79 |   82.35   76 |   85.67   54  WCC
  79  Tulane                  =  82.26    7   1   64.80( 322)    0   0  |    0   1  |   82.32   80 |   82.53   78 |   81.48   83 |   79.91   93  AMERICAN
  80  Missouri                =  82.09    8   3   67.32( 275)    0   0  |    0   0  |   82.26   81 |   81.95   81 |   81.65   81 |   79.57   97  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
  81  South Florida           =  82.00    8   3   73.13( 156)    0   0  |    0   0  |   81.99   84 |   82.32   80 |   81.43   84 |   83.00   70  AMERICAN
  82  Temple                  =  81.96    8   1   76.60(  85)    0   0  |    1   0  |   82.03   83 |   81.93   82 |   81.70   80 |   85.43   57  AMERICAN
  83  Portland                =  81.89    5   3   70.87( 211)    0   0  |    0   1  |   82.06   82 |   81.88   84 |   81.23   85 |   75.94  122  WCC
  84  Davidson                =  81.73    4   6   77.01(  75)    0   1  |    0   4  |   81.65   86 |   81.91   83 |   81.78   79 |   75.22  130  A10
  85  Pittsburgh              =  81.67    7   2   58.41( 358)    0   0  |    0   0  |   82.91   73 |   79.99   91 |   79.51   95 |   68.42  208  ACC
  86  Abilene Christian       =  81.65    6   1   69.65( 237)    0   1  |    0   1  |   81.79   85 |   81.79   85 |   80.79   88 |   80.69   88  UAC
  87  Gonzaga                 =  81.06    6   5   76.54(  86)    0   0  |    0   2  |   80.94   88 |   81.05   87 |   81.58   82 |   80.32   90  PAC-12
  88  George Mason            =  80.97    9   4   75.86(  95)    0   1  |    0   1  |   81.01   87 |   80.92   88 |   80.90   87 |   83.82   67  A10
  89  Creighton               =  80.91    6   3   78.14(  60)    0   1  |    1   1  |   80.87   89 |   81.54   86 |   79.93   91 |   81.65   83  BIG EAST
  90  North Dakota State      =  80.59    2   5   79.05(  47)    0   0  |    0   1  |   80.48   90 |   80.53   89 |   81.14   86 |   76.56  117  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
  91  Georgetown              =  80.29    6   5   71.93( 184)    0   0  |    0   2  |   80.46   92 |   79.88   93 |   80.37   89 |   76.32  120  BIG EAST
  92  Houston                 =  80.29    9   2   62.93( 340)    0   1  |    0   1  |   80.47   91 |   80.07   90 |   79.94   90 |   77.90  107  BIG 12
  93  Arkansas                =  79.84    9   1   65.95( 309)    0   0  |    0   0  |   80.27   93 |   78.94   97 |   79.69   94 |   82.03   77  SEC
  94  Arizona                 =  79.80    7   2   76.74(  81)    0   2  |    0   2  |   79.85   94 |   79.85   94 |   79.48   96 |   84.93   61  BIG 12
  95  Oregon State            =  79.69    5   4   77.02(  74)    0   1  |    1   1  |   79.67   96 |   79.71   96 |   79.74   92 |   79.63   96  PAC-12
  96  Loyola Marymount        =  79.62    7   2   71.03( 208)    0   0  |    0   1  |   79.77   95 |   79.80   95 |   78.67   99 |   80.70   87  WCC
  97  Stanford                =  79.41    6   5   80.92(  33)    0   1  |    0   2  |   79.09   97 |   79.99   92 |   79.72   93 |   84.55   62  ACC
  98  Fresno State            =  78.90    7   1   68.76( 249)    0   0  |    0   1  |   78.95  100 |   78.84   98 |   78.79   97 |   79.53   98  PAC-12
  99  Marshall                =  78.80    6   3   75.32( 111)    0   2  |    0   2  |   78.86  101 |   78.84   99 |   78.48  101 |   81.95   79  SUN BELT
 100  Army                    =  78.73    6   3   76.07(  90)    0   0  |    0   1  |   78.96   99 |   78.76  100 |   77.67  110 |   78.25  105  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 101  Missouri State          =  78.72    7   3   72.02( 181)    0   1  |    0   1  |   78.98   98 |   78.65  101 |   77.77  109 |   78.85  101  CUSA
 102  Marquette               =  78.24    5   6   78.32(  58)    0   2  |    0   4  |   78.28  103 |   78.34  102 |   77.89  106 |   77.04  113  BIG EAST
 103  San Francisco           =  78.16    8   1   71.08( 207)    0   0  |    0   1  |   78.44  102 |   77.60  110 |   78.03  102 |   82.02   78  WCC
 104  Xavier                  =  78.13    6   4   74.26( 130)    0   0  |    0   1  |   78.26  104 |   78.29  103 |   77.25  113 |   74.98  135  BIG EAST
 105  Colorado State          =  78.11    6   3   64.74( 324)    0   0  |    0   0  |   78.00  106 |   78.15  104 |   78.49  100 |   76.36  119  PAC-12
 106  Massachusetts           =  77.88    4   6   78.35(  57)    0   2  |    0   2  |   78.01  105 |   77.68  108 |   77.64  111 |   75.00  133  MAC
 107  Purdue                  =  77.86    6   3   70.03( 227)    0   1  |    0   1  |   77.77  107 |   77.63  109 |   78.70   98 |   81.21   86  BIG TEN
 108  Northwestern            =  77.68    6   5   75.50( 104)    0   0  |    1   1  |   77.66  110 |   77.58  111 |   77.93  105 |   76.86  114  BIG TEN
 109  California Baptist      =  77.65    6   3   72.34( 170)    0   0  |    0   0  |   77.77  108 |   77.89  105 |   76.70  118 |   77.19  111  BIG WEST
 110  DePaul                  =  77.62    9   3   67.32( 276)    0   1  |    0   2  |   77.70  109 |   77.68  107 |   77.20  114 |   77.31  109  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 111  Wake Forest             =  77.56    7   4   66.59( 294)    0   0  |    0   1  |   77.62  111 |   77.20  113 |   78.00  103 |   75.35  128  ACC
 112  UC Irvine               =  77.46    5   3   69.24( 243)    0   1  |    0   1  |   77.54  112 |   77.03  115 |   77.93  104 |   76.77  116  BIG WEST
 113  Middle Tennessee        =  77.40    7   3   74.85( 120)    0   1  |    0   1  |   77.33  114 |   77.34  112 |   77.83  108 |   79.70   95  CUSA
 114  UC San Diego            =  77.37    5   2   72.13( 176)    0   1  |    0   1  |   77.18  115 |   77.80  106 |   77.38  112 |   78.60  103  BIG WEST
 115  Southern Indiana        =  76.99    1   7   87.89(   4)    0   2  |    0   3  |   77.14  116 |   76.52  121 |   77.16  115 |   70.45  180  OVC
 116  Monmouth                =  76.97    6   3   70.76( 214)    0   1  |    0   1  |   77.35  113 |   76.88  116 |   75.50  131 |   74.79  136  CAA
 117  Memphis                 =  76.96    6   3   79.29(  43)    0   1  |    1   2  |   77.04  119 |   77.15  114 |   76.27  121 |   79.48   99  AMERICAN
 118  Grand Canyon            =  76.83    7   3   72.23( 172)    0   0  |    1   0  |   77.05  118 |   76.71  119 |   76.12  125 |   79.77   94  MOUNTAIN WEST
 119  UC Santa Barbara        =  76.79    6   2   65.95( 308)    0   0  |    0   1  |   77.10  117 |   76.41  124 |   76.16  124 |   75.60  126  BIG WEST
 120  Texas A&M               =  76.79    9   1   61.51( 347)    0   0  |    0   1  |   76.59  123 |   76.67  120 |   77.86  107 |   85.68   53  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 121  Texas State             =  76.75   10   0   59.82( 355)    0   0  |    0   0  |   76.92  120 |   76.79  118 |   75.97  126 |   76.44  118  PAC-12
 122  Northern Colorado       =  76.67    4   3   79.85(  38)    0   1  |    0   2  |   76.71  121 |   76.52  122 |   76.79  117 |   77.05  112  BIG SKY
 123  Southern Miss           =  76.62    7   2   67.78( 265)    0   0  |    0   1  |   76.46  125 |   76.79  117 |   77.01  116 |   76.81  115  SUN BELT
 124  UIC                     =  76.39    8   2   71.26( 204)    0   1  |    0   2  |   76.37  126 |   76.46  123 |   76.33  120 |   79.12  100  MVC
 125  Liberty                 =  76.26    3   5   78.02(  62)    0   0  |    0   1  |   76.66  122 |   75.70  128 |   75.56  130 |   72.06  165  CUSA
 126  SMU                     =  76.20    8   4   70.46( 221)    0   0  |    1   2  |   76.23  127 |   76.38  125 |   75.75  128 |   75.63  125  ACC
 127  San Diego State         =  76.17    4   6   74.18( 131)    0   0  |    0   2  |   76.13  128 |   76.23  126 |   76.21  122 |   75.72  123  PAC-12
 128  St. Thomas              =  75.89    4   3   75.05( 117)    0   1  |    0   1  |   75.96  129 |   75.82  127 |   75.73  129 |   73.69  145  SUMMIT
 129  North Texas             =  75.83    5   2   67.11( 283)    0   1  |    0   1  |   75.70  130 |   75.69  129 |   76.65  119 |   78.19  106  AMERICAN
 130  High Point              =  75.81    5   5   69.61( 238)    0   0  |    0   0  |   76.49  124 |   74.45  142 |   75.43  132 |   70.99  176  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 131  Cincinnati              =  75.58    7   4   71.86( 187)    0   1  |    0   1  |   75.54  132 |   75.47  130 |   75.92  127 |   78.37  104  BIG 12
 132  Ball State              =  75.47    2   7   83.26(  17)    0   3  |    0   3  |   75.48  133 |   75.09  135 |   76.17  123 |   74.12  139  MAC
 133  Florida Gulf Coast      =  75.42    4   5   77.91(  66)    0   2  |    0   3  |   75.66  131 |   75.27  134 |   74.65  140 |   72.22  163  ATLANTIC SUN
 134  Jacksonville            =  75.34    2   3   76.63(  84)    0   0  |    0   1  |   75.38  134 |   75.33  132 |   75.20  136 |   72.49  160  ATLANTIC SUN
 135  Toledo                  =  75.29    5   4   73.84( 137)    0   2  |    0   2  |   75.36  135 |   75.37  131 |   74.82  138 |   75.00  132  MAC
 136  Belmont                 =  75.28    3   7   82.73(  20)    0   2  |    0   4  |   75.29  136 |   75.28  133 |   75.26  135 |   75.01  131  MVC
 137  UCF                     =  75.04   10   3   64.69( 326)    0   0  |    0   0  |   74.95  139 |   75.05  136 |   75.41  133 |   77.29  110  BIG 12
 138  Tulsa                   =  74.93    6   2   60.01( 353)    1   0  |    1   0  |   74.77  141 |   75.04  137 |   75.41  134 |   74.12  138  AMERICAN
 139  Coastal Carolina        =  74.89    4   4   72.54( 165)    0   0  |    0   2  |   74.99  138 |   74.92  138 |   74.44  142 |   72.52  159  SUN BELT
 140  Elon                    =  74.87    4   4   75.95(  91)    0   0  |    0   2  |   74.99  137 |   74.67  139 |   74.72  139 |   71.65  171  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 141  George Washington       =  74.64    5   5   72.32( 171)    0   0  |    0   1  |   74.70  142 |   74.65  140 |   74.36  143 |   72.71  156  A10
 142  Eastern Washington      =  74.60    4   4   75.92(  92)    0   0  |    0   0  |   74.80  140 |   74.36  143 |   74.24  144 |   71.95  167  BIG SKY
 143  UC Davis                =  74.37    4   5   74.37( 127)    0   0  |    0   0  |   74.36  144 |   74.49  141 |   74.15  145 |   72.23  162  MOUNTAIN WEST
 144  UTSA                    =  74.25    4   4   75.45( 107)    0   1  |    0   1  |   74.21  145 |   74.17  144 |   74.59  141 |   75.42  127  AMERICAN
 145  Washington State        =  73.99    3   7   81.60(  28)    0   1  |    0   3  |   74.47  143 |   73.48  146 |   72.87  153 |   69.85  189  PAC-12
 146  Boston College          =  73.83    6   5   73.13( 155)    0   0  |    1   2  |   74.10  146 |   72.68  158 |   74.83  137 |   73.25  149  ACC
 147  Pepperdine              =  73.57    4   4   72.35( 169)    0   0  |    0   0  |   73.61  148 |   73.53  145 |   73.49  147 |   73.20  151  WCC
 148  Lehigh                  =  73.55    4   6   79.33(  42)    0   2  |    0   2  |   73.82  147 |   73.44  147 |   72.60  157 |   72.63  158  PATRIOT
 149  Furman                  =  73.36    6   4   66.32( 298)    0   0  |    0   0  |   73.35  149 |   73.01  153 |   74.08  146 |   68.80  202  SOCON
 150  Youngstown State        =  73.26    3   4   70.42( 223)    0   0  |    0   1  |   73.30  150 |   73.43  148 |   72.75  154 |   69.54  193  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 151  Binghamton              =  73.09    7   5   75.47( 105)    0   0  |    0   0  |   73.09  151 |   73.06  151 |   73.17  148 |   76.07  121  AM. EAST
 152  Idaho State             =  73.07    6   4   69.82( 233)    0   0  |    0   1  |   73.08  152 |   73.07  150 |   73.04  150 |   73.22  150  BIG SKY
 153  Stony Brook             =  72.91    6   2   70.28( 225)    0   0  |    0   1  |   73.05  154 |   72.85  155 |   72.45  162 |   74.66  137  CAA
 154  Towson                  =  72.91    4   4   77.13(  73)    0   2  |    0   3  |   73.06  153 |   73.01  152 |   72.06  166 |   71.04  174  CAA
 155  Drexel                  =  72.89    5   4   72.44( 166)    0   0  |    0   1  |   72.79  157 |   73.07  149 |   72.99  151 |   72.78  154  CAA
 156  Dayton                  =  72.87    5   4   74.16( 132)    0   0  |    0   1  |   72.93  156 |   72.85  156 |   72.67  156 |   73.90  141  A10
 157  UMBC                    =  72.87    5   5   67.41( 271)    0   0  |    0   0  |   72.99  155 |   72.80  157 |   72.47  160 |   68.05  213  AM. EAST
 158  South Dakota            =  72.74    5   4   67.45( 270)    0   0  |    0   0  |   72.72  158 |   72.93  154 |   72.49  159 |   71.87  168  SUMMIT
 159  Boise State             =  72.55    4   5   69.77( 234)    0   0  |    0   0  |   72.50  161 |   72.39  162 |   73.06  149 |   70.60  178  PAC-12
 160  VCU                     =  72.53    6   4   66.89( 288)    0   1  |    0   2  |   72.67  159 |   72.49  161 |   71.98  169 |   70.99  175  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 161  App State               =  72.53    5   3   71.73( 192)    0   0  |    0   0  |   72.63  160 |   72.66  159 |   71.82  172 |   73.83  143  SUN BELT
 162  Howard                  =  72.40    4   7   74.29( 129)    0   0  |    0   1  |   72.40  162 |   72.49  160 |   72.24  164 |   69.21  195  MEAC
 163  Ohio                    =  72.21    3   3   74.64( 122)    0   0  |    0   1  |   72.22  165 |   72.25  163 |   72.06  167 |   73.37  148  MAC
 164  Chattanooga             =  72.20    5   3   64.79( 323)    0   0  |    0   0  |   72.15  166 |   72.05  165 |   72.70  155 |   69.02  198  SOCON
 165  Duquesne                =  72.15    8   1   65.15( 317)    0   1  |    0   1  |   72.29  163 |   71.44  171 |   72.92  152 |   77.55  108  A10
 166  Radford                 =  72.09    5   3   74.93( 119)    0   1  |    0   2  |   72.13  167 |   72.09  164 |   71.92  170 |   75.67  124  BIG SOUTH
 167  Northern Iowa           =  71.97    1   7   83.66(  15)    0   1  |    0   3  |   71.89  168 |   71.91  167 |   72.38  163 |   70.09  188  MVC
 168  Sacramento State        =  71.87    5   4   66.70( 292)    0   0  |    0   0  |   72.25  164 |   71.30  173 |   71.32  178 |   69.54  192  BIG WEST
 169  Austin Peay             =  71.81    3   3   66.00( 307)    0   0  |    0   0  |   71.82  169 |   71.87  168 |   71.70  173 |   68.84  201  UAC
 170  Central Arkansas        =  71.76    2   5   75.26( 112)    0   1  |    0   1  |   71.64  171 |   71.78  169 |   72.24  165 |   68.46  207  UAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 171  Southern Utah           =  71.66    3   4   72.64( 164)    0   0  |    0   0  |   71.67  170 |   71.95  166 |   71.06  180 |   68.42  209  BIG SKY
 172  Charleston              =  71.47    4   2   70.81( 213)    0   1  |    0   2  |   71.32  175 |   71.22  177 |   72.58  158 |   80.09   91  CAA
 173  Troy                    =  71.46    3   5   73.80( 138)    0   1  |    0   2  |   71.33  174 |   71.49  170 |   72.01  168 |   73.78  144  SUN BELT
 174  New Mexico              =  71.43    2   6   75.67( 100)    0   0  |    0   2  |   71.39  173 |   71.41  172 |   71.62  174 |   70.16  186  MOUNTAIN WEST
 175  La Salle                =  71.34    3   5   79.05(  48)    0   0  |    1   1  |   71.43  172 |   71.19  179 |   71.26  179 |   73.87  142  A10
 176  Hawai'i                 =  71.34    2   7   80.20(  36)    0   0  |    0   3  |   71.25  178 |   71.26  175 |   71.87  171 |   72.12  164  MOUNTAIN WEST
 177  Maine                   =  71.28    5   5   74.96( 118)    0   2  |    0   3  |   71.26  176 |   71.30  174 |   71.38  177 |   74.04  140  AM. EAST
 178  Providence              =  71.22    3   8   74.41( 126)    0   1  |    0   2  |   71.20  179 |   71.06  181 |   71.61  175 |   67.07  218  BIG EAST
 179  New Mexico State        =  71.15    6   4   67.82( 264)    0   0  |    0   0  |   71.25  177 |   71.25  176 |   70.51  183 |   67.54  215  CUSA
 180  East Tennessee State    =  70.90    7   3   66.10( 304)    0   1  |    0   2  |   71.02  180 |   71.06  180 |   70.11  186 |   72.26  161  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 181  Georgia Southern        =  70.84    2   6   66.08( 305)    0   0  |    0   0  |   70.48  183 |   70.80  183 |   72.45  161 |   66.39  223  SUN BELT
 182  Saint Louis             =  70.84    7   4   67.06( 284)    0   0  |    0   0  |   70.69  182 |   71.20  178 |   70.76  182 |   70.75  177  A10
 183  San Diego               =  70.72    6   4   69.82( 232)    0   0  |    0   1  |   70.88  181 |   70.88  182 |   69.76  191 |   70.39  183  WCC
 184  Bradley                 =  70.44    6   5   70.62( 217)    0   0  |    0   2  |   70.39  184 |   70.57  184 |   70.43  184 |   72.76  155  MVC
 185  Vermont                 =  70.37    5   4   69.88( 230)    0   0  |    0   1  |   70.34  185 |   70.12  186 |   70.92  181 |   75.31  129  AM. EAST
 186  Arkansas State          =  70.27    2   7   71.40( 198)    0   0  |    0   0  |   70.11  187 |   70.06  188 |   71.41  176 |   68.06  212  SUN BELT
 187  Utah Valley             =  70.26    3   4   75.33( 110)    0   0  |    0   1  |   70.33  186 |   70.19  185 |   70.08  187 |   70.19  184  BIG WEST
 188  Eastern Kentucky        =  70.07    5   3   65.03( 319)    0   1  |    0   1  |   70.05  189 |   70.06  187 |   70.16  185 |   73.45  147  UAC
 189  Air Force               =  70.03    3   6   70.50( 219)    0   0  |    0   0  |   70.08  188 |   70.03  189 |   69.82  190 |   66.36  224  MOUNTAIN WEST
 190  Holy Cross              =  69.91    4   5   75.12( 116)    0   0  |    0   0  |   69.95  190 |   69.82  190 |   69.89  189 |   71.78  170  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 191  Fairleigh Dickinson     =  69.53    5   5   72.80( 159)    0   4  |    0   4  |   69.84  191 |   69.00  195 |   69.17  194 |   72.65  157  NEC
 192  Charlotte               =  69.47    3   6   74.10( 133)    0   0  |    0   0  |   69.36  193 |   69.45  191 |   70.00  188 |   70.14  187  AMERICAN
 193  Sam Houston             =  69.44    3   3   75.56( 102)    0   0  |    0   1  |   69.40  192 |   69.38  192 |   69.73  192 |   72.80  153  CUSA
 194  Navy                    =  69.26    5   5   73.29( 149)    0   1  |    0   1  |   69.26  194 |   69.24  193 |   69.34  193 |   73.51  146  PATRIOT
 195  Robert Morris           =  69.11    5   5   70.62( 216)    0   0  |    0   1  |   69.09  196 |   69.13  194 |   69.13  195 |   69.61  190  HORIZON
 196  Pacific                 =  69.06    3   5   75.18( 114)    0   1  |    0   1  |   69.15  195 |   68.98  196 |   68.83  199 |   70.19  185  WCC
 197  William & Mary          =  68.88    5   2   67.00( 285)    0   0  |    0   1  |   68.87  197 |   68.88  197 |   68.93  198 |   73.08  152  CAA
 198  Southern Illinois       =  68.69    6   3   64.83( 321)    0   0  |    0   1  |   68.75  198 |   68.60  198 |   68.56  201 |   68.90  199  MVC
 199  Old Dominion            =  68.24    3   6   72.89( 157)    0   0  |    0   2  |   68.11  202 |   68.16  201 |   68.96  197 |   70.44  181  SUN BELT
 200  Longwood                =  68.23    3   4   73.78( 140)    0   0  |    0   0  |   68.22  199 |   68.22  200 |   68.31  202 |   70.43  182  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 201  Eastern Michigan        =  68.21    1   7   80.40(  35)    0   2  |    0   3  |   68.15  201 |   68.14  202 |   68.59  200 |   64.92  246  MAC
 202  Montana                 =  68.13    2   4   79.10(  46)    0   0  |    0   1  |   68.17  200 |   68.06  204 |   68.07  204 |   65.53  230  BIG SKY
 203  Penn State              =  68.02    1   9   81.60(  27)    0   2  |    0   3  |   67.88  204 |   67.82  205 |   68.97  196 |   69.50  194  BIG TEN
 204  North Florida           =  67.81    5   4   71.18( 206)    0   0  |    0   0  |   67.88  203 |   68.13  203 |   66.92  212 |   68.38  210  ATLANTIC SUN
 205  Western Kentucky        =  67.68    4   3   67.16( 281)    0   1  |    0   1  |   67.73  205 |   67.79  206 |   67.22  209 |   66.16  226  CUSA
 206  Florida Atlantic        =  67.55    4   6   71.66( 193)    0   1  |    0   2  |   67.70  206 |   67.59  207 |   66.83  213 |   66.78  222  AMERICAN
 207  Bryant                  =  67.51    7   1   59.53( 356)    0   0  |    0   0  |   67.25  208 |   68.32  199 |   67.09  210 |   72.02  166  AM. EAST
 208  UT Arlington            =  67.39    3   4   66.64( 293)    0   1  |    0   1  |   67.68  207 |   66.62  217 |   67.59  205 |   65.28  240  UAC
 209  Brown                   =  67.08    5   6   67.32( 274)    0   0  |    0   1  |   66.92  211 |   66.92  211 |   68.09  203 |   67.63  214  IVY
 210  East Texas A&M          =  67.08    3   5   73.51( 145)    0   1  |    0   1  |   67.17  210 |   67.16  208 |   66.54  217 |   64.66  247  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 211  UNC Wilmington          =  67.06    4   2   62.40( 342)    0   0  |    0   0  |   67.17  209 |   67.14  209 |   66.42  218 |   63.65  256  CAA
 212  Delaware                =  66.96    3   6   73.70( 142)    0   0  |    0   3  |   66.90  212 |   67.04  210 |   67.09  211 |   62.96  267  CUSA
 213  Cleveland State         =  66.82    5   4   65.56( 315)    0   0  |    0   0  |   66.67  217 |   66.82  214 |   67.45  206 |   69.13  196  HORIZON
 214  Purdue Fort Wayne       =  66.80    4   5   66.93( 287)    0   0  |    0   0  |   66.68  216 |   66.80  215 |   67.33  207 |   67.46  216  HORIZON
 215  North Alabama           =  66.79    4   3   73.90( 136)    0   1  |    0   3  |   66.75  213 |   66.89  213 |   66.75  215 |   71.81  169  UAC
 216  Drake                   =  66.77    3   7   73.75( 141)    0   1  |    0   2  |   66.70  214 |   66.91  212 |   66.77  214 |   65.47  233  MVC
 217  Iona                    =  66.60    5   5   66.98( 286)    0   1  |    0   1  |   66.64  218 |   66.77  216 |   66.14  219 |   64.92  245  METRO
 218  Western Michigan        =  66.53    3   4   70.56( 218)    0   0  |    0   1  |   66.70  215 |   66.01  221 |   66.74  216 |   65.38  238  MAC
 219  Bowling Green           =  66.25    3   5   68.07( 259)    0   0  |    0   0  |   66.40  219 |   66.03  220 |   66.00  220 |   65.71  228  MAC
 220  Stephen F. Austin       =  66.14    2   4   73.23( 150)    0   0  |    0   0  |   66.16  220 |   65.48  226 |   67.27  208 |   68.68  204  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 221  St. Bonaventure         =  65.79    6   3   64.20( 328)    0   0  |    0   0  |   65.73  222 |   65.82  223 |   66.00  221 |   68.88  200  A10
 222  Milwaukee               =  65.76    3   8   72.70( 162)    0   0  |    0   1  |   65.84  221 |   65.85  222 |   65.21  232 |   62.27  276  HORIZON
 223  UAB                     =  65.72    2   5   70.83( 212)    0   0  |    0   1  |   65.57  224 |   66.14  219 |   65.56  227 |   65.39  237  AMERICAN
 224  Siena                   =  65.65    6   5   65.52( 316)    0   0  |    0   1  |   65.71  223 |   65.74  224 |   65.23  231 |   66.81  220  METRO
 225  Nicholls                =  65.53    3   5   67.30( 277)    0   0  |    0   2  |   65.52  225 |   65.63  225 |   65.35  230 |   61.97  280  SOUTHLAND
 226  Oakland                 =  65.47    4   4   75.59( 101)    0   1  |    0   2  |   65.49  226 |   65.46  228 |   65.42  228 |   69.06  197  HORIZON
 227  Akron                   =  65.34    3   7   78.44(  53)    0   2  |    0   3  |   65.41  227 |   65.47  227 |   64.79  237 |   63.91  254  MAC
 228  Florida International   =  65.27    2   5   66.20( 303)    0   0  |    0   1  |   65.18  228 |   65.16  229 |   65.85  222 |   63.46  258  CUSA
 229  Western Illinois        =  65.09    4   4   67.59( 266)    0   1  |    0   1  |   64.52  233 |   66.37  218 |   65.15  234 |   71.50  172  OVC
 230  Tarleton State          =  65.01    2   4   71.97( 183)    0   2  |    0   2  |   65.02  229 |   65.09  231 |   64.79  236 |   64.51  248  UAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 231  Lamar                   =  64.85    2   6   74.72( 121)    0   0  |    0   0  |   64.64  231 |   64.90  232 |   65.64  225 |   65.50  231  SOUTHLAND
 232  McNeese                 =  64.79    2   7   74.29( 128)    0   1  |    0   1  |   64.66  230 |   64.60  234 |   65.71  223 |   68.34  211  SOUTHLAND
 233  UAlbany                 =  64.62    8   2   60.66( 351)    0   0  |    0   1  |   64.44  234 |   64.48  235 |   65.65  224 |   74.99  134  AM. EAST
 234  Southern                =  64.61    0   9   95.22(   2)    0   4  |    0   6  |   64.25  235 |   65.13  230 |   65.17  233 |   65.11  243  SWAC
 235  Lindenwood              =  64.55    1   9   71.99( 182)    0   1  |    0   1  |   64.22  239 |   64.87  233 |   65.38  229 |   62.44  274  OVC
 236  Cal State Fullerton     =  64.41    4   3   68.19( 256)    0   0  |    0   0  |   64.24  236 |   64.16  240 |   65.64  226 |   69.55  191  BIG WEST
 237  Kansas City             =  64.38    2   7   75.91(  93)    0   1  |    0   1  |   64.54  232 |   64.26  238 |   63.90  247 |   62.45  272  SUMMIT
 238  NJIT                    =  64.30    7   3   60.20( 352)    0   0  |    0   0  |   64.24  237 |   64.29  236 |   64.61  239 |   68.55  205  AM. EAST
 239  Loyola Chicago          =  64.29    3   7   72.76( 160)    0   0  |    0   1  |   64.13  240 |   64.28  237 |   65.01  235 |   65.33  239  A10
 240  Hofstra                 =  64.11    3   4   70.31( 224)    0   0  |    0   0  |   64.10  241 |   64.15  241 |   64.08  244 |   65.44  234  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 241  Detroit Mercy           =  64.11    5   5   66.32( 299)    0   2  |    0   2  |   64.22  238 |   64.21  239 |   63.46  252 |   63.34  261  HORIZON
 242  IU Indianapolis         =  64.01    3   5   66.75( 291)    0   0  |    0   0  |   63.96  243 |   64.01  243 |   64.19  243 |   63.41  259  HORIZON
 243  Weber State             =  63.98    3   4   63.43( 337)    0   0  |    0   0  |   63.88  246 |   63.96  244 |   64.41  240 |   62.63  270  BIG SKY
 244  North Carolina A&T      =  63.97    1   6   76.82(  79)    0   1  |    0   1  |   64.07  242 |   63.93  245 |   63.58  249 |   62.72  269  CAA
 245  Bucknell                =  63.95    3   7   66.27( 301)    0   0  |    0   0  |   63.83  247 |   64.02  242 |   64.35  242 |   59.55  299  PATRIOT
 246  Nevada                  =  63.93    1   8   73.49( 146)    0   0  |    0   0  |   63.89  245 |   63.80  248 |   64.36  241 |   61.48  283  MOUNTAIN WEST
 247  Indiana State           =  63.82    6   4   63.06( 339)    0   0  |    0   0  |   63.90  244 |   63.81  247 |   63.48  251 |   65.48  232  MVC
 248  East Carolina           =  63.63    3   6   70.02( 228)    0   0  |    0   1  |   63.41  249 |   63.62  251 |   64.62  238 |   66.35  225  AMERICAN
 249  UTEP                    =  63.57    5   4   64.71( 325)    0   0  |    0   0  |   63.62  248 |   63.56  252 |   63.35  253 |   65.60  229  MOUNTAIN WEST
 250  Tennessee Tech          =  63.41    4   5   68.50( 251)    0   0  |    0   1  |   63.15  252 |   63.65  249 |   64.04  245 |   67.24  217  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 251  Kent State              =  63.34    1   7   73.78( 139)    0   1  |    0   2  |   63.10  253 |   63.52  253 |   64.00  246 |   65.24  242  MAC
 252  Oral Roberts            =  63.28    1   8   87.38(   5)    0   3  |    0   4  |   63.09  254 |   63.41  254 |   63.85  248 |   63.24  263  SUMMIT
 253  Sacred Heart            =  63.19    1   8   71.46( 196)    0   1  |    0   2  |   63.29  250 |   62.95  258 |   63.19  256 |   53.77  336  METRO
 254  Seattle U               =  63.18    4   5   66.45( 295)    0   1  |    0   1  |   63.17  251 |   63.63  250 |   62.36  268 |   60.52  291  WCC
 255  UT Rio Grande Valley    =  63.07    1   9   77.93(  65)    0   0  |    0   1  |   62.97  257 |   63.06  256 |   63.52  250 |   61.21  285  SOUTHLAND
 256  Wichita State           =  63.05    3   6   71.23( 205)    0   1  |    0   1  |   63.03  255 |   63.08  255 |   63.11  257 |   63.96  253  AMERICAN
 257  Loyola Maryland         =  63.01    3   5   66.35( 297)    0   0  |    0   0  |   63.02  256 |   63.00  257 |   62.96  261 |   61.86  282  PATRIOT
 258  Cal State Northridge    =  62.79    3   4   71.47( 195)    0   0  |    0   0  |   62.72  260 |   62.77  260 |   63.09  258 |   65.28  241  BIG WEST
 259  Yale                    =  62.76    4   4   64.14( 329)    0   0  |    0   0  |   62.80  258 |   62.76  261 |   62.58  264 |   63.10  264  IVY
 260  Incarnate Word          =  62.72    3   5   73.22( 151)    0   0  |    0   0  |   62.73  259 |   62.57  262 |   62.98  260 |   66.88  219  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 261  Louisiana               =  62.62    4   5   65.71( 313)    0   0  |    0   0  |   62.71  261 |   62.80  259 |   61.93  272 |   61.15  286  SUN BELT
 262  Wyoming                 =  62.47    3   6   76.73(  82)    0   0  |    0   2  |   62.37  263 |   62.29  263 |   63.22  254 |   68.73  203  MOUNTAIN WEST
 263  New Hampshire           =  62.42    5   4   58.36( 359)    0   0  |    0   0  |   62.56  262 |   62.17  264 |   62.31  269 |   60.86  288  AM. EAST
 264  Stetson                 =  62.27    2   7   75.80(  97)    0   1  |    0   3  |   62.15  264 |   62.06  267 |   63.20  255 |   63.75  255  ATLANTIC SUN
 265  Hampton                 =  62.16    1   6   73.32( 148)    0   0  |    0   0  |   61.54  273 |   63.92  246 |   61.56  275 |   58.18  306  CAA
 266  UL Monroe               =  62.15    1   8   71.27( 203)    0   0  |    0   2  |   61.95  267 |   62.12  266 |   63.08  259 |   60.45  292  SUN BELT
 267  Samford                 =  61.99    2   6   77.94(  63)    0   0  |    0   2  |   61.97  266 |   61.92  270 |   62.17  270 |   63.55  257  SOCON
 268  San José State          =  61.91    4   5   72.72( 161)    0   2  |    0   3  |   61.98  265 |   61.97  268 |   61.48  277 |   64.43  249  MOUNTAIN WEST
 269  Norfolk State           =  61.90    3   4   76.13(  87)    0   1  |    0   2  |   61.68  269 |   62.15  265 |   62.38  267 |   71.34  173  MEAC
 270  Quinnipiac              =  61.85    2   7   67.56( 268)    0   0  |    0   1  |   61.62  270 |   61.97  269 |   62.63  263 |   64.05  252  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 271  Utah State              =  61.67    2   8   79.23(  45)    0   2  |    0   3  |   61.56  272 |   61.83  271 |   61.80  273 |   62.22  277  PAC-12
 272  Northeastern            =  61.64    3   5   63.98( 331)    0   0  |    0   0  |   61.70  268 |   61.64  274 |   61.34  278 |   59.34  301  CAA
 273  Jackson State           =  61.62    1   5   77.14(  72)    0   0  |    0   1  |   61.62  271 |   61.64  273 |   61.63  274 |   59.48  300  SWAC
 274  Wofford                 =  61.55    4   5   69.26( 242)    0   0  |    0   1  |   61.39  275 |   61.45  275 |   62.42  266 |   65.40  236  SOCON
 275  Little Rock             =  61.34    2   7   74.60( 124)    0   1  |    0   1  |   61.11  279 |   61.77  272 |   61.50  276 |   64.38  250  UAC
 276  West Georgia            =  61.32    6   2   55.06( 362)    0   0  |    0   1  |   61.19  278 |   61.00  284 |   62.45  265 |   66.78  221  UAC
 277  Northern Arizona        =  61.30    0   7   83.87(  13)    0   1  |    0   2  |   61.45  274 |   61.38  277 |   60.54  291 |   60.43  293  BIG SKY
 278  Western Carolina        =  61.28    6   2   55.92( 361)    0   0  |    0   0  |   61.35  276 |   61.44  276 |   60.68  288 |   60.26  295  SOCON
 279  SIU Edwardsville        =  61.24    3   5   68.03( 260)    0   0  |    0   0  |   61.28  277 |   61.26  278 |   61.05  282 |   63.39  260  OVC
 280  Alabama A&M             =  61.21    2   5   80.11(  37)    0   1  |    0   3  |   61.05  281 |   61.11  280 |   62.06  271 |   65.42  235  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 281  Central Michigan        =  61.10    2   7   83.08(  19)    0   3  |    0   4  |   60.82  285 |   60.89  287 |   62.73  262 |   70.54  179  MAC
 282  Omaha                   =  60.98    4   6   70.43( 222)    0   1  |    0   1  |   61.10  280 |   61.23  279 |   60.00  293 |   60.72  289  SUMMIT
 283  Morehead State          =  60.94    0  10   71.32( 202)    0   2  |    0   2  |   60.93  283 |   61.06  283 |   60.75  287 |   55.10  329  OVC
 284  Marist                  =  60.92    2   8   67.97( 261)    0   0  |    0   0  |   60.98  282 |   60.92  286 |   60.63  289 |   58.45  304  METRO
 285  Mercer                  =  60.88    6   2   59.05( 357)    0   0  |    0   1  |   60.71  287 |   61.08  282 |   61.27  279 |   68.47  206  SOCON
 286  Dartmouth               =  60.77    4   3   61.11( 350)    0   0  |    0   0  |   60.91  284 |   60.88  288 |   59.94  295 |   61.39  284  IVY
 287  Canisius                =  60.58    4   6   67.35( 272)    0   0  |    0   1  |   60.75  286 |   60.55  290 |   59.90  296 |   59.77  297  METRO
 288  Fordham                 =  60.55    5   5   59.95( 354)    0   1  |    0   1  |   60.42  288 |   60.69  289 |   60.88  285 |   62.45  273  A10
 289  South Alabama           =  60.54    3   7   69.20( 244)    0   1  |    0   1  |   60.14  290 |   61.10  281 |   61.25  280 |   64.22  251  SUN BELT
 290  Jacksonville State      =  60.44    1   5   67.59( 267)    0   0  |    0   0  |   60.13  291 |   60.94  285 |   60.83  286 |   63.04  265  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 291  Denver                  =  60.42    1   7   77.56(  67)    0   1  |    0   2  |   60.27  289 |   60.38  291 |   61.18  281 |   59.95  296  WCC
 292  Saint Mary's            =  60.25    1   8   72.81( 158)    0   0  |    0   0  |   60.12  292 |   60.20  292 |   60.93  284 |   63.01  266  WCC
 293  UC Riverside            =  59.83    0   7   73.93( 135)    0   0  |    0   0  |   59.63  294 |   59.66  295 |   60.99  283 |   59.12  302  BIG WEST
 294  Northern Illinois       =  59.83    3   6   65.72( 312)    0   0  |    0   0  |   59.84  293 |   59.92  293 |   59.61  297 |   60.70  290  HORIZON
 295  Campbell                =  59.72    2   8   69.75( 235)    0   0  |    0   1  |   59.56  296 |   59.62  296 |   60.58  290 |   62.12  278  CAA
 296  UNC Greensboro          =  59.51    3   5   63.92( 333)    0   0  |    0   2  |   59.43  297 |   59.46  297 |   59.94  294 |   59.71  298  SOCON
 297  Southeast Missouri Stat =  59.44    2   9   76.98(  76)    0   2  |    0   2  |   59.63  295 |   58.50  307 |   60.36  292 |   63.33  262  OVC
 298  Wright State            =  59.11    1   7   69.37( 240)    0   1  |    0   1  |   59.07  299 |   59.08  300 |   59.32  300 |   57.86  310  HORIZON
 299  Buffalo                 =  59.07    4   6   67.34( 273)    0   0  |    0   1  |   58.98  302 |   59.72  294 |   58.26  311 |   61.97  279  MAC
 300  Cornell                 =  59.03    5   6   61.38( 348)    0   1  |    0   2  |   58.93  304 |   59.06  301 |   59.39  299 |   61.06  287  IVY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 301  Portland State          =  59.02    0  10   75.36( 109)    0   0  |    0   0  |   59.12  298 |   59.12  298 |   58.44  307 |   54.05  332  BIG SKY
 302  Bethune-Cookman         =  58.91    3   4   63.46( 336)    0   0  |    0   1  |   59.01  300 |   59.12  299 |   58.11  313 |   56.52  315  SWAC
 303  Winthrop                =  58.89    2   6   67.46( 269)    0   0  |    0   1  |   58.86  305 |   59.03  302 |   58.77  303 |   55.94  323  BIG SOUTH
 304  Cal State Bakersfield   =  58.88    1   7   73.55( 144)    0   1  |    0   2  |   58.97  303 |   58.77  305 |   58.67  306 |   56.93  312  BIG WEST
 305  South Carolina Upstate  =  58.87    5   3   61.66( 345)    0   0  |    0   1  |   58.98  301 |   58.85  304 |   58.39  308 |   62.53  271  BIG SOUTH
 306  Lipscomb                =  58.71    1   7   78.38(  55)    0   1  |    0   2  |   58.52  307 |   58.76  306 |   59.48  298 |   59.08  303  ATLANTIC SUN
 307  Northwestern State      =  58.61    2   6   85.31(   8)    0   3  |    0   3  |   58.46  308 |   58.91  303 |   58.69  304 |   66.15  227  SOUTHLAND
 308  Grambling               =  58.44    1   9   78.91(  50)    0   1  |    0   3  |   58.52  306 |   58.31  311 |   58.36  309 |   58.04  307  SWAC
 309  American University     =  58.37    1   7   67.20( 280)    0   0  |    0   0  |   58.31  310 |   58.33  310 |   58.69  305 |   53.93  335  PATRIOT
 310  Eastern Illinois        =  58.27    1  10   79.35(  41)    0   1  |    0   2  |   58.37  309 |   58.44  308 |   57.48  318 |   55.86  325  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 311  UT Martin               =  58.20    2   7   78.38(  54)    0   0  |    0   3  |   58.09  312 |   58.11  313 |   58.86  302 |   64.95  244  OVC
 312  Long Island University  =  58.06    2   7   71.84( 188)    0   0  |    0   0  |   57.98  313 |   58.28  312 |   57.98  314 |   57.61  311  NEC
 313  Rider                   =  57.97    3   5   62.35( 343)    0   0  |    0   0  |   58.14  311 |   57.44  317 |   58.23  312 |   56.64  313  METRO
 314  Kennesaw State          =  57.94    2   5   69.03( 246)    0   0  |    0   1  |   57.47  315 |   58.37  309 |   59.17  301 |   62.80  268  CUSA
 315  Mercyhurst              =  57.66    2   7   63.96( 332)    0   1  |    0   1  |   57.71  314 |   57.79  314 |   57.18  319 |   53.16  339  NEC
 316  Utah Tech               =  57.45    1   6   72.12( 177)    0   0  |    0   0  |   57.43  316 |   57.35  318 |   57.72  315 |   60.36  294  BIG SKY
 317  Northern Kentucky       =  57.39    1   8   75.46( 106)    0   2  |    0   2  |   57.17  317 |   57.70  315 |   57.72  316 |   61.92  281  HORIZON
 318  Maryland Eastern Shore  =  57.36    1  10   82.43(  22)    0   0  |    0   4  |   57.07  318 |   57.53  316 |   58.27  310 |   62.28  275  MEAC
 319  Georgia State           =  56.83    0   9   72.69( 163)    0   2  |    0   2  |   56.70  319 |   56.72  319 |   57.60  317 |   55.58  327  SUN BELT
 320  Valparaiso              =  56.32    1   8   69.12( 245)    0   1  |    0   1  |   56.31  320 |   56.50  320 |   56.06  322 |   51.62  346  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 321  Texas A&M-Corpus Christ =  55.90    2   4   72.40( 167)    0   1  |    0   1  |   55.71  323 |   56.49  321 |   55.66  323 |   56.04  320  SOUTHLAND
 322  Coppin State            =  55.85    1   9   77.94(  64)    0   2  |    0   3  |   55.97  322 |   55.83  323 |   55.40  326 |   58.00  308  MEAC
 323  Arkansas-Pine Bluff     =  55.81    1   8   78.36(  56)    0   0  |    0   1  |   55.98  321 |   55.73  324 |   55.23  328 |   56.24  318  SWAC
 324  Alabama State           =  55.74    0   6   74.62( 123)    0   0  |    0   1  |   55.62  324 |   55.69  325 |   56.32  321 |   55.53  328  SWAC
 325  New Haven               =  55.52    2   7   64.94( 320)    0   1  |    0   1  |   55.58  325 |   55.52  326 |   55.28  327 |   52.07  342  NEC
 326  Boston University       =  55.19    1   8   63.27( 338)    0   0  |    0   0  |   55.11  326 |   55.16  327 |   55.61  324 |   53.99  333  PATRIOT
 327  Manhattan               =  55.16    2   7   62.50( 341)    0   0  |    0   0  |   55.03  328 |   55.85  322 |   54.47  333 |   56.57  314  METRO
 328  Merrimack               =  54.94    0   9   72.08( 178)    0   0  |    0   1  |   54.69  329 |   54.69  329 |   56.47  320 |   56.30  317  METRO
 329  Lafayette               =  54.77    1   8   62.12( 344)    0   0  |    0   2  |   55.03  327 |   54.14  333 |   54.79  332 |   51.84  344  PATRIOT
 330  Houston Christian       =  54.76    0   9   78.13(  61)    0   0  |    0   0  |   54.65  330 |   54.63  331 |   55.49  325 |   53.54  338  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 331  SE Louisiana            =  54.56    2   6   79.26(  44)    0   3  |    0   3  |   54.44  331 |   54.64  330 |   54.92  330 |   56.10  319  SOUTHLAND
 332  Evansville              =  54.38    1   9   68.14( 258)    0   1  |    0   1  |   54.11  332 |   54.71  328 |   54.90  331 |   55.98  322  MVC
 333  UMass Lowell            =  54.32    5   4   54.91( 363)    0   0  |    0   0  |   54.06  333 |   54.56  332 |   54.99  329 |   56.30  316  AM. EAST
 334  Cal Poly                =  53.63    1   5   76.80(  80)    0   2  |    0   2  |   53.75  334 |   53.60  334 |   53.18  337 |   55.89  324  BIG WEST
 335  North Dakota            =  53.42    2   5   68.83( 247)    0   1  |    0   1  |   53.35  335 |   53.39  336 |   53.75  335 |   57.92  309  SUMMIT
 336  Florida A&M             =  53.38    0   7   73.19( 154)    0   0  |    0   1  |   53.08  336 |   53.54  335 |   54.38  334 |   49.68  354  SWAC
 337  Tennessee State         =  52.63    2   7   71.74( 191)    0   2  |    0   3  |   53.06  337 |   51.84  341 |   52.29  340 |   54.78  331  OVC
 338  Saint Peter's           =  52.59    1   7   76.07(  89)    0   0  |    0   1  |   52.53  339 |   52.84  338 |   52.38  339 |   52.51  341  METRO
 339  Queens University       =  52.58    2   6   64.30( 327)    0   1  |    0   2  |   52.51  340 |   53.06  337 |   51.94  344 |   54.86  330  ATLANTIC SUN
 340  Long Beach State        =  52.57    0   7   77.40(  68)    0   0  |    0   1  |   52.60  338 |   52.47  339 |   52.59  338 |   53.98  334  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 341  Colgate                 =  52.30    2   5   61.58( 346)    0   0  |    0   0  |   52.03  341 |   52.42  340 |   53.20  336 |   56.01  321  PATRIOT
 342  West Florida            =  51.62    1   7   66.84( 289)    0   0  |    0   0  |   51.60  343 |   51.58  342 |   51.77  345 |   51.89  343  ATLANTIC SUN
 343  Morgan State            =  51.60    0  10   86.76(   6)    0   3  |    0   4  |   51.65  342 |   51.27  343 |   52.03  342 |   51.19  349  MEAC
 344  Le Moyne                =  51.33    2   7   68.34( 254)    0   1  |    0   2  |   51.43  344 |   50.62  345 |   52.20  341 |   51.54  347  NEC
 345  Alcorn State            =  50.86    0   5   83.68(  14)    0   1  |    0   2  |   50.75  345 |   50.73  344 |   51.59  346 |   55.70  326  SWAC
 346  Stonehill               =  50.20    1   8   70.04( 226)    0   1  |    0   1  |   50.35  346 |   49.63  348 |   50.64  347 |   53.74  337  NEC
 347  Mount St. Mary's        =  50.10    1   8   73.39( 147)    0   1  |    0   2  |   49.75  348 |   49.87  347 |   52.02  343 |   58.39  305  METRO
 348  Gardner-Webb            =  50.09    0   9   65.74( 311)    0   0  |    0   2  |   50.01  347 |   50.15  346 |   50.36  348 |   48.07  357  BIG SOUTH
 349  Central Connecticut     =  49.07    3   8   65.04( 318)    0   0  |    0   0  |   49.27  349 |   48.56  350 |   49.18  349 |   51.30  348  NEC
 350  Delaware State          =  48.05    1   8   71.37( 200)    0   0  |    0   0  |   47.56  350 |   49.21  349 |   48.01  350 |   52.54  340  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 351  Presbyterian            =  47.38    0   8   69.27( 241)    0   0  |    0   0  |   47.47  351 |   47.43  352 |   46.90  352 |   40.70  362  BIG SOUTH
 352  UNC Asheville           =  47.15    1   8   63.75( 334)    0   0  |    0   1  |   47.17  352 |   47.46  351 |   46.53  353 |   50.34  352  BIG SOUTH
 353  Texas Southern          =  46.73    0  10   84.18(  12)    0   2  |    0   2  |   46.35  353 |   47.07  353 |   47.68  351 |   51.64  345  SWAC
 354  North Carolina Central  =  46.16    0  11   77.38(  69)    0   1  |    0   3  |   46.01  355 |   46.47  354 |   46.24  355 |   50.65  350  MEAC
 355  South Carolina State    =  46.05    3   6   57.52( 360)    0   0  |    0   0  |   46.28  354 |   45.39  355 |   46.28  354 |   49.95  353  MEAC
 356  Bellarmine              =  44.06    0   7   81.59(  29)    0   2  |    0   2  |   44.14  356 |   43.60  357 |   44.57  356 |   39.98  363  ATLANTIC SUN
 357  Charleston Southern     =  43.93    1  11   68.26( 255)    0   0  |    0   0  |   43.73  357 |   44.40  356 |   43.90  357 |   50.39  351  BIG SOUTH
 358  LSU New Orleans         =  41.38    0   9   73.67( 143)    0   0  |    0   1  |   40.69  360 |   42.31  358 |   42.59  358 |   45.42  358  SOUTHLAND
 359  Chicago State           =  41.19    1   9   69.95( 229)    0   1  |    0   1  |   41.01  358 |   41.59  359 |   41.22  362 |   49.36  355  NEC
 360  Prairie View A&M        =  41.04    0   4   77.28(  70)    0   1  |    0   1  |   40.90  359 |   40.82  362 |   42.03  360 |   43.33  361  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.61]                                               [  3.60]       [  3.61]       [  3.66]       [  3.13]
 361  Niagara                 =  40.82    1   9   64.08( 330)    0   1  |    0   1  |   40.52  361 |   41.16  361 |   41.49  361 |   44.42  359  METRO
 362  Wagner                  =  40.53    0   7   70.47( 220)    0   0  |    0   2  |   39.74  362 |   41.36  360 |   42.42  359 |   48.49  356  NEC
 363  Mississippi Valley Stat =  37.67    0  10   65.78( 310)    0   0  |    0   0  |   36.90  363 |   39.21  363 |   38.09  363 |   43.38  360  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.68     16   LSU
   2  BIG TEN                     96.31     18   Michigan
   3  ACC                         89.64     18   Notre Dame
   4  BIG 12                      88.47     16   TCU
   5  BIG EAST                    84.92     11   UConn
   6  PAC-12                      75.43      9   Gonzaga
   7  IVY                         74.47      8   Columbia
   8  A10                         74.46     14   Rhode Island
   9  AMERICAN                    73.91     13   Rice
  10  WCC                         71.92     10   Santa Clara
  11  SUN BELT                    70.97     14   James Madison
  12  BIG SKY                     70.57     11   Montana State
  13  MVC                         70.02     11   Murray State
  14  SUMMIT                      69.93      8   South Dakota State
  15  MOUNTAIN WEST               69.92     10   UNLV
  16  MAC                         69.63     12   Miami (OH)
  17  CUSA                        69.13     10   Missouri State
  18  UAC                         68.57      9   Abilene Christian
  19  CAA                         68.43     13   Monmouth
  20  BIG WEST                    66.96     12   California Baptist
  21  AM. EAST                    66.75      9   Binghamton
  22  HORIZON                     66.34     12   Green Bay
  23  SOCON                       65.01      9   Furman
  24  PATRIOT                     63.90     10   Army
  25  OVC                         61.93      9   Southern Indiana
  26  ATLANTIC SUN                60.98      8   Florida Gulf Coast
  27  SOUTHLAND                   59.95     12   East Texas A&M
  28  METRO                       59.78     13   Fairfield
  29  BIG SOUTH                   58.05      9   High Point
  30  MEAC                        54.92      8   Howard
  31  SWAC                        53.83     12   Southern
  32  NEC                         52.56      9   Fairleigh Dickinson
```
