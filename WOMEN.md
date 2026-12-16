# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-15. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 15 Tuesday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.53 = 8.5 points. The chance of winning is about
NORMDIST(margin / 11.8): favoured by 8.5, the home team wins 77% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
   1  Michigan                = 121.92   11   0   80.59(  33)    3   0  |    5   0  |  122.12    1 |  121.46    1 |  121.96    1 |  112.50    5  BIG TEN
   2  LSU                     = 121.13   13   0   66.86( 292)    0   0  |    2   0  |  121.57    2 |  120.75    2 |  119.91    3 |  115.97    4  SEC
   3  South Carolina          = 120.65   12   0   89.84(   3)    5   0  |    7   0  |  120.76    3 |  120.59    3 |  120.24    2 |  119.58    1  SEC
   4  Texas                   = 116.64   12   0   74.96( 112)    3   0  |    3   0  |  116.39    4 |  117.18    4 |  116.71    4 |  117.05    2  SEC
   5  UConn                   = 114.98    8   4  102.93(   1)    5   4  |    5   4  |  115.08    5 |  115.02    5 |  114.45    5 |  110.46    6  BIG EAST
   6  USC                     = 111.13   10   1   78.61(  51)    2   1  |    3   1  |  111.57    6 |  111.10    6 |  109.32    6 |  101.97   12  BIG TEN
   7  Notre Dame              = 108.02   11   0   79.90(  40)    2   0  |    3   0  |  108.24    7 |  108.00    7 |  107.09    8 |  107.02    7  ACC
   8  UCLA                    = 107.25   10   0   78.87(  46)    1   0  |    4   0  |  107.22    8 |  107.05    8 |  107.78    7 |  116.71    3  BIG TEN
   9  Kentucky                = 106.15   12   0   68.08( 263)    1   0  |    3   0  |  106.19    9 |  106.36    9 |  105.59    9 |  105.48    8  SEC
  10  Duke                    = 105.83    6   3   83.41(  16)    0   2  |    1   3  |  106.01   10 |  105.78   10 |  105.15   10 |   99.96   18  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
  11  Louisville              = 104.99   12   2   71.52( 188)    1   2  |    2   2  |  105.09   11 |  104.91   11 |  104.68   11 |  103.42    9  ACC
  12  Tennessee               = 104.47   11   3   71.41( 192)    0   2  |    0   3  |  104.68   12 |  104.06   14 |  104.35   12 |   95.64   28  SEC
  13  Oklahoma                = 104.38   10   2   74.47( 122)    1   1  |    3   2  |  104.51   14 |  104.47   13 |  103.66   13 |  101.18   14  SEC
  14  Illinois                = 104.14   10   0   68.87( 252)    0   0  |    1   0  |  104.54   13 |  103.80   15 |  103.01   16 |   96.74   24  BIG TEN
  15  Maryland                = 104.09    9   3   75.80(  89)    0   3  |    1   3  |  104.08   15 |  104.53   12 |  103.28   15 |   99.24   20  BIG TEN
  16  Iowa                    = 103.73   11   1   78.68(  48)    2   1  |    4   1  |  103.83   16 |  103.69   16 |  103.40   14 |  103.40   10  BIG TEN
  17  TCU                     = 103.00   13   1   69.26( 240)    0   1  |    1   1  |  103.16   17 |  103.17   17 |  101.97   18 |  101.94   13  BIG 12
  18  Ohio State              = 102.94    9   2   73.49( 142)    0   2  |    1   2  |  103.03   18 |  103.05   18 |  102.32   17 |  100.43   16  BIG TEN
  19  Vanderbilt              = 102.41   10   2   67.71( 275)    0   2  |    0   2  |  102.46   19 |  102.54   19 |  101.96   19 |   99.01   21  SEC
  20  Nebraska                = 100.90   10   1   64.45( 332)    0   1  |    0   1  |  101.13   20 |  100.94   20 |   99.84   20 |   96.36   25  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
  21  Baylor                  =  99.40   11   1   65.68( 312)    0   1  |    0   1  |   99.53   21 |   99.40   21 |   98.88   23 |   93.72   32  BIG 12
  22  Michigan State          =  99.33   11   1   67.07( 288)    0   0  |    0   1  |   99.36   22 |   99.30   22 |   99.25   21 |   98.12   22  BIG TEN
  23  Oklahoma State          =  99.11   10   4   75.14( 107)    0   3  |    1   3  |   99.10   23 |   99.12   23 |   99.11   22 |   90.01   42  BIG 12
  24  Washington              =  98.70   10   1   73.15( 148)    1   1  |    1   1  |   99.02   24 |   98.05   24 |   98.56   24 |   96.32   26  BIG TEN
  25  Minnesota               =  97.97   13   0   73.25( 147)    0   0  |    0   0  |   98.02   25 |   97.84   25 |   97.97   26 |  102.23   11  BIG TEN
  26  West Virginia           =  97.91   11   1   77.18(  65)    0   1  |    0   1  |   97.80   27 |   97.81   26 |   98.55   25 |  100.92   15  BIG 12
  27  Virginia Tech           =  97.88   12   0   70.03( 224)    3   0  |    3   0  |   97.90   26 |   97.80   27 |   97.95   27 |  100.41   17  ACC
  28  North Carolina          =  97.31   10   3   81.66(  27)    0   3  |    2   3  |   97.24   28 |   97.55   28 |   97.19   28 |   99.80   19  ACC
  29  Ole Miss                =  96.23   10   1   65.41( 315)    0   1  |    1   1  |   96.21   29 |   95.84   29 |   97.00   29 |   98.09   23  SEC
  30  NC State                =  95.48    9   4   82.07(  23)    0   2  |    0   4  |   95.56   30 |   95.37   31 |   95.34   30 |   94.20   30  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
  31  Mississippi State       =  95.45   10   1   72.59( 163)    0   1  |    2   1  |   95.51   31 |   95.67   30 |   94.77   31 |   94.10   31  SEC
  32  Alabama                 =  94.49   11   2   61.28( 348)    0   0  |    0   1  |   94.47   32 |   94.51   32 |   94.51   32 |   90.19   40  SEC
  33  Miami                   =  93.02   10   2   68.90( 249)    0   2  |    1   2  |   93.34   33 |   92.23   34 |   93.14   33 |   91.02   39  ACC
  34  Indiana                 =  92.31   11   2   71.48( 191)    0   0  |    0   1  |   92.47   34 |   92.47   33 |   91.32   35 |   86.79   51  BIG TEN
  35  Oregon                  =  91.99    9   4   77.89(  60)    0   1  |    1   2  |   92.00   35 |   91.65   35 |   92.53   34 |   89.83   43  BIG TEN
  36  Arizona State           =  91.27   13   0   68.25( 260)    0   0  |    0   0  |   91.36   36 |   91.27   36 |   90.85   36 |   93.02   34  BIG 12
  37  California              =  91.06   12   0   71.56( 187)    0   0  |    0   0  |   91.20   38 |   91.10   37 |   90.36   37 |   94.29   29  ACC
  38  Butler                  =  91.05   13   0   68.07( 264)    0   0  |    0   0  |   91.31   37 |   91.09   38 |   89.86   41 |   87.97   45  BIG EAST
  39  Clemson                 =  90.48   12   2   66.46( 297)    0   2  |    0   2  |   90.56   40 |   90.50   40 |   90.10   39 |   91.59   37  ACC
  40  St. John's              =  90.41    9   3   75.69(  91)    0   2  |    0   2  |   90.59   39 |   90.62   39 |   89.26   45 |   84.24   64  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
  41  BYU                     =  90.29   12   2   70.60( 213)    0   0  |    0   0  |   90.40   41 |   90.11   41 |   90.16   38 |   86.22   53  BIG 12
  42  Columbia                =  89.94   10   3   82.67(  21)    0   3  |    0   3  |   89.90   42 |   90.05   42 |   89.92   40 |   92.91   35  IVY
  43  Syracuse                =  89.45    9   1   72.40( 167)    1   0  |    2   0  |   89.39   43 |   89.41   44 |   89.76   42 |   93.28   33  ACC
  44  Georgia                 =  89.33    9   3   69.33( 237)    0   0  |    0   2  |   89.29   44 |   89.33   45 |   89.47   43 |   87.31   46  SEC
  45  Colorado                =  89.08   12   0   70.46( 219)    0   0  |    2   0  |   89.06   45 |   89.01   46 |   89.28   44 |   95.94   27  BIG 12
  46  Virginia                =  88.88    9   4   73.06( 149)    0   1  |    0   2  |   88.75   46 |   89.90   43 |   87.52   51 |   84.47   60  ACC
  47  Princeton               =  88.71   11   3   81.96(  24)    0   1  |    0   1  |   88.72   47 |   88.66   47 |   88.78   46 |   91.36   38  IVY
  48  Wisconsin               =  88.44    8   4   69.74( 228)    0   1  |    0   2  |   88.62   48 |   88.47   48 |   87.61   50 |   80.60   89  BIG TEN
  49  Iowa State              =  88.16   11   2   66.37( 300)    0   2  |    0   2  |   88.08   49 |   88.06   49 |   88.69   47 |   91.98   36  BIG 12
  50  Utah                    =  87.92    9   3   69.27( 239)    0   1  |    0   2  |   87.96   50 |   87.91   50 |   87.74   48 |   83.23   71  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
  51  Texas Tech              =  87.50    8   3   75.15( 106)    0   0  |    0   2  |   87.57   51 |   87.27   53 |   87.61   49 |   90.10   41  BIG 12
  52  Rhode Island            =  87.42    6   5   79.39(  42)    0   0  |    0   4  |   87.46   52 |   87.59   51 |   86.93   56 |   82.85   75  A10
  53  Montana State           =  87.34    4   3   83.41(  15)    0   2  |    0   2  |   87.43   53 |   87.36   52 |   86.94   55 |   83.58   69  BIG SKY
  54  Fairfield               =  87.30    8   3   79.28(  44)    0   0  |    1   1  |   87.33   55 |   87.26   54 |   87.21   53 |   86.39   52  METRO
  55  Villanova               =  87.15    7   6   84.38(  11)    0   2  |    0   4  |   87.19   56 |   87.22   55 |   86.84   57 |   86.97   50  BIG EAST
  56  Harvard                 =  87.07    8   5   81.88(  25)    0   2  |    1   3  |   87.33   54 |   86.78   57 |   86.46   59 |   85.55   56  IVY
  57  Kansas State            =  86.69   11   3   72.51( 165)    0   1  |    0   2  |   86.86   57 |   85.88   61 |   87.46   52 |   87.15   48  BIG 12
  58  Florida State           =  86.60   10   2   69.11( 243)    0   1  |    0   1  |   86.67   58 |   86.42   60 |   86.62   58 |   83.98   67  ACC
  59  Rutgers                 =  86.45   12   2   66.42( 299)    0   1  |    1   1  |   86.54   59 |   86.62   58 |   85.74   62 |   84.34   62  BIG TEN
  60  South Dakota State      =  86.34    5   5   86.94(   4)    0   3  |    0   3  |   86.38   60 |   86.50   59 |   85.91   60 |   85.36   57  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
  61  Florida                 =  86.31    7   4   75.60(  93)    0   0  |    0   2  |   86.08   62 |   87.18   56 |   85.66   63 |   84.04   66  SEC
  62  James Madison           =  86.17    8   5   73.70( 136)    0   0  |    0   2  |   86.29   61 |   85.35   64 |   87.15   54 |   82.21   77  SUN BELT
  63  Green Bay               =  85.60    7   3   81.16(  30)    0   2  |    2   2  |   85.71   63 |   85.72   62 |   84.92   66 |   84.58   59  HORIZON
  64  Auburn                  =  85.35    9   2   75.83(  88)    0   0  |    1   1  |   85.42   64 |   85.49   63 |   84.80   67 |   87.15   47  SEC
  65  Richmond                =  85.18   10   2   70.57( 216)    0   0  |    1   1  |   85.10   67 |   85.06   66 |   85.78   61 |   87.12   49  A10
  66  Rice                    =  85.18   10   1   69.87( 227)    0   0  |    0   1  |   85.23   66 |   85.11   65 |   85.07   64 |   88.69   44  AMERICAN
  67  Kansas                  =  85.16    8   4   75.40(  99)    0   2  |    0   2  |   85.26   65 |   85.02   67 |   84.98   65 |   84.29   63  BIG 12
  68  Miami (OH)              =  84.58    8   1   70.59( 214)    0   0  |    0   0  |   84.78   68 |   84.54   69 |   83.83   69 |   84.83   58  MAC
  69  Idaho                   =  84.28    8   1   69.61( 230)    0   0  |    0   0  |   84.11   69 |   84.89   68 |   83.89   68 |   83.12   72  BIG SKY
  70  South Florida           =  83.86    9   3   72.34( 170)    0   0  |    0   0  |   83.73   72 |   84.23   70 |   83.73   70 |   83.37   70  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
  71  Louisiana Tech          =  83.78    8   3   70.87( 205)    0   0  |    0   2  |   83.82   70 |   83.80   71 |   83.61   71 |   82.93   74  SUN BELT
  72  UNLV                    =  83.64    5   5   81.75(  26)    0   2  |    0   4  |   83.77   71 |   83.62   72 |   83.14   73 |   81.47   84  MOUNTAIN WEST
  73  Seton Hall              =  83.09    6   8   85.25(   7)    0   2  |    1   5  |   83.11   75 |   83.07   74 |   83.07   75 |   81.58   83  BIG EAST
  74  Davidson                =  83.05    5   7   78.16(  54)    0   2  |    0   5  |   82.96   76 |   83.12   73 |   83.29   72 |   76.08  122  A10
  75  Illinois State          =  82.97    8   3   74.69( 117)    0   0  |    0   1  |   83.12   74 |   83.06   75 |   82.19   79 |   81.07   86  MVC
  76  Saint Joseph's          =  82.82    4   5   85.41(   6)    0   2  |    0   3  |   82.93   77 |   82.84   76 |   82.33   78 |   81.23   85  A10
  77  Santa Clara             =  82.57    8   2   75.01( 110)    0   0  |    0   1  |   82.53   78 |   82.61   77 |   82.64   76 |   86.02   54  WCC
  78  Pittsburgh              =  82.43    8   2   61.08( 351)    0   0  |    0   0  |   83.46   73 |   81.35   86 |   80.02   92 |   71.96  162  ACC
  79  Gonzaga                 =  82.42    7   5   76.43(  81)    0   0  |    0   2  |   82.27   81 |   82.37   78 |   83.13   74 |   81.66   82  PAC-12
  80  Missouri                =  82.26    9   4   68.40( 257)    0   1  |    0   1  |   82.38   80 |   82.19   81 |   81.91   81 |   79.66   97  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
  81  Portland                =  82.26    5   4   74.74( 115)    0   0  |    0   2  |   82.43   79 |   82.31   80 |   81.42   84 |   75.97  123  WCC
  82  Arizona                 =  82.25    9   2   73.51( 141)    0   2  |    0   2  |   82.26   82 |   82.17   82 |   82.33   77 |   85.70   55  BIG 12
  83  Pennsylvania            =  82.17    7   3   75.06( 108)    0   1  |    0   2  |   82.24   83 |   82.33   79 |   81.56   82 |   83.00   73  IVY
  84  Georgia Tech            =  82.14    6   6   78.64(  49)    0   1  |    1   5  |   82.20   84 |   82.08   83 |   82.00   80 |   79.01   99  ACC
  85  Abilene Christian       =  81.94    7   1   68.16( 262)    0   1  |    0   1  |   82.07   85 |   82.06   84 |   81.15   85 |   81.04   87  UAC
  86  Murray State            =  81.69    8   4   69.50( 231)    0   0  |    0   2  |   81.82   86 |   81.51   85 |   81.46   83 |   79.33   98  MVC
  87  Georgetown              =  80.95    7   6   72.24( 174)    0   0  |    0   3  |   81.09   87 |   80.58   90 |   81.05   88 |   75.67  124  BIG EAST
  88  George Mason            =  80.77    9   4   75.50(  95)    0   1  |    0   2  |   80.79   88 |   80.73   88 |   80.77   89 |   83.62   68  A10
  89  Oregon State            =  80.77    6   4   78.72(  47)    0   1  |    2   1  |   80.73   89 |   80.73   89 |   81.05   87 |   81.91   80  PAC-12
  90  North Dakota State      =  80.65    3   6   81.10(  31)    0   0  |    0   1  |   80.58   90 |   80.57   91 |   81.11   86 |   77.46  109  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
  91  Creighton               =  80.58    6   4   78.30(  53)    0   1  |    0   1  |   80.47   92 |   81.24   87 |   79.81   93 |   80.57   90  BIG EAST
  92  Temple                  =  80.36    8   2   78.09(  56)    0   0  |    0   1  |   80.53   91 |   80.47   93 |   79.45   96 |   84.18   65  AMERICAN
  93  Fresno State            =  80.22    9   1   67.31( 283)    0   0  |    0   1  |   80.27   93 |   80.13   95 |   80.20   91 |   80.95   88  PAC-12
  94  Tulane                  =  80.07    9   1   61.18( 349)    0   0  |    0   1  |   80.21   94 |   80.42   94 |   78.79  100 |   80.14   94  AMERICAN
  95  Stanford                =  80.03    6   6   82.79(  20)    0   1  |    0   3  |   79.67   96 |   80.56   92 |   80.58   90 |   84.37   61  ACC
  96  Arkansas                =  79.47   10   1   66.25( 303)    0   0  |    0   0  |   79.91   95 |   78.56   99 |   79.24   97 |   82.41   76  SEC
  97  Cincinnati              =  78.80    9   4   72.03( 177)    0   1  |    0   1  |   78.75  100 |   78.43  102 |   79.70   94 |   79.93   95  BIG 12
  98  San Francisco           =  78.72    8   2   73.00( 152)    0   0  |    0   2  |   78.94   97 |   78.28  105 |   78.58  102 |   81.97   79  WCC
  99  Northern Colorado       =  78.69    5   4   80.18(  38)    0   2  |    0   3  |   78.66  102 |   78.79   97 |   78.67  101 |   77.70  107  BIG SKY
 100  Marshall                =  78.62    7   3   73.60( 138)    0   2  |    0   2  |   78.66  101 |   78.66   98 |   78.40  104 |   82.11   78  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 101  Houston                 =  78.59    9   4   67.75( 274)    0   2  |    0   2  |   78.87   98 |   78.45  100 |   77.67  107 |   77.88  105  BIG 12
 102  Missouri State          =  78.55    7   4   73.06( 150)    0   1  |    0   1  |   78.83   99 |   78.40  103 |   77.61  108 |   76.97  113  CUSA
 103  Tulsa                   =  78.53    8   2   61.07( 353)    1   0  |    1   0  |   78.14  107 |   79.07   96 |   79.19   98 |   75.64  126  AMERICAN
 104  Purdue                  =  78.50    8   3   66.13( 304)    0   1  |    0   1  |   78.37  104 |   78.17  107 |   79.64   95 |   81.84   81  BIG TEN
 105  Northwestern            =  78.38    7   5   76.52(  78)    0   0  |    1   1  |   78.34  105 |   78.25  106 |   78.80   99 |   78.68  103  BIG TEN
 106  Army                    =  78.35    7   3   75.05( 109)    0   0  |    0   1  |   78.54  103 |   78.44  101 |   77.36  110 |   78.80  102  PATRIOT
 107  Marquette               =  78.28    6   7   76.57(  76)    0   2  |    0   4  |   78.26  106 |   78.36  104 |   78.20  106 |   76.20  120  BIG EAST
 108  Colorado State          =  78.07    8   4   65.69( 311)    0   0  |    0   2  |   78.01  108 |   77.95  108 |   78.55  103 |   77.10  112  PAC-12
 109  Massachusetts           =  77.85    4   6   78.35(  52)    0   2  |    0   2  |   77.98  109 |   77.70  111 |   77.59  109 |   75.19  128  MAC
 110  San Diego State         =  77.77    6   6   72.98( 153)    0   0  |    0   2  |   77.66  111 |   77.75  110 |   78.25  105 |   76.77  114  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 111  Loyola Marymount        =  77.70    8   3   70.93( 204)    0   0  |    0   1  |   77.86  110 |   77.89  109 |   76.64  121 |   79.69   96  WCC
 112  Toledo                  =  77.44    6   4   74.33( 123)    0   2  |    0   2  |   77.48  112 |   77.43  112 |   77.27  111 |   76.40  116  MAC
 113  DePaul                  =  77.24    9   5   71.15( 198)    0   2  |    0   3  |   77.36  113 |   77.31  114 |   76.63  122 |   76.71  115  BIG EAST
 114  Grand Canyon            =  77.06    8   3   72.64( 162)    0   0  |    1   0  |   77.26  114 |   76.91  117 |   76.45  124 |   80.53   91  MOUNTAIN WEST
 115  UC San Diego            =  77.05    6   2   70.00( 226)    0   1  |    0   1  |   76.92  118 |   77.41  113 |   76.95  113 |   78.87  100  BIG WEST
 116  Memphis                 =  77.03    7   3   77.64(  61)    0   1  |    1   2  |   77.12  116 |   77.22  115 |   76.25  126 |   80.52   92  AMERICAN
 117  Southern Indiana        =  76.94    2   7   84.86(   8)    0   2  |    0   3  |   77.16  115 |   76.46  122 |   76.86  115 |   72.04  161  OVC
 118  Belmont                 =  76.80    4   7   81.65(  28)    0   2  |    0   5  |   76.69  121 |   76.92  116 |   77.08  112 |   76.35  117  MVC
 119  UIC                     =  76.79    9   3   70.50( 217)    0   1  |    0   2  |   76.77  120 |   76.86  118 |   76.73  119 |   77.31  111  MVC
 120  Wake Forest             =  76.77    7   5   67.98( 268)    0   0  |    0   2  |   76.85  119 |   76.50  121 |   76.90  114 |   75.05  130  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 121  UC Santa Barbara        =  76.73    6   3   68.47( 256)    0   0  |    0   1  |   77.05  117 |   76.40  123 |   75.95  128 |   74.50  133  BIG WEST
 122  Southern Miss           =  76.53    7   3   69.16( 241)    0   0  |    0   1  |   76.37  124 |   76.79  119 |   76.75  118 |   75.62  127  SUN BELT
 123  UC Irvine               =  76.47    6   4   67.39( 281)    0   1  |    0   1  |   76.60  122 |   76.02  125 |   76.76  117 |   74.13  140  BIG WEST
 124  Xavier                  =  76.24    6   5   74.28( 124)    0   0  |    0   1  |   76.36  125 |   76.76  120 |   74.77  136 |   74.00  141  BIG EAST
 125  Middle Tennessee        =  76.08    7   4   75.92(  87)    0   1  |    0   1  |   76.11  128 |   76.02  126 |   76.07  127 |   78.87  101  CUSA
 126  North Texas             =  76.02    5   3   70.80( 207)    0   2  |    0   2  |   75.89  129 |   75.89  128 |   76.81  116 |   77.85  106  AMERICAN
 127  Monmouth                =  75.99    7   3   69.36( 236)    0   1  |    0   1  |   76.42  123 |   75.92  127 |   74.28  141 |   75.16  129  CAA
 128  Texas State             =  75.90   11   0   57.87( 361)    0   0  |    0   0  |   76.17  127 |   75.80  129 |   74.94  134 |   76.31  118  PAC-12
 129  UTSA                    =  75.86    4   5   78.62(  50)    0   2  |    0   2  |   75.80  131 |   75.77  130 |   76.32  125 |   75.66  125  AMERICAN
 130  Ball State              =  75.84    3   7   80.61(  32)    0   3  |    0   3  |   75.75  132 |   75.58  131 |   76.68  120 |   74.25  136  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 131  Liberty                 =  75.81    3   6   79.49(  41)    0   0  |    0   1  |   76.17  126 |   75.30  135 |   75.23  132 |   72.09  159  CUSA
 132  Florida Gulf Coast      =  75.61    5   5   77.51(  62)    0   2  |    0   3  |   75.86  130 |   75.47  132 |   74.75  137 |   74.14  138  ATLANTIC SUN
 133  California Baptist      =  75.57    7   4   73.28( 146)    0   0  |    0   1  |   75.66  133 |   76.05  124 |   74.30  140 |   77.42  110  BIG WEST
 134  George Washington       =  75.52    6   5   70.47( 218)    0   0  |    0   1  |   75.59  134 |   75.46  134 |   75.31  131 |   72.54  154  A10
 135  Pepperdine              =  75.41    5   5   72.26( 173)    0   0  |    0   1  |   75.51  137 |   75.04  138 |   75.66  129 |   73.08  146  WCC
 136  Boston College          =  75.37    8   5   70.61( 212)    0   0  |    1   2  |   75.51  136 |   74.48  142 |   76.45  123 |   74.46  134  ACC
 137  Eastern Washington      =  75.26    5   4   74.52( 121)    0   0  |    0   1  |   75.45  138 |   75.09  137 |   74.77  135 |   72.38  157  BIG SKY
 138  SMU                     =  75.25    8   5   71.81( 181)    0   0  |    1   2  |   75.32  139 |   75.46  133 |   74.55  138 |   74.88  132  ACC
 139  Washington State        =  75.19    4   8   81.50(  29)    0   1  |    0   4  |   75.59  135 |   74.82  140 |   74.22  142 |   71.19  171  PAC-12
 140  Texas A&M               =  75.15    9   3   64.34( 333)    0   1  |    0   2  |   75.05  140 |   75.13  136 |   75.62  130 |   80.49   93  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 141  UCF                     =  74.98   11   3   64.48( 330)    0   0  |    0   0  |   74.93  141 |   74.96  139 |   75.22  133 |   77.67  108  BIG 12
 142  Coastal Carolina        =  74.78    5   4   72.11( 176)    0   0  |    0   2  |   74.85  142 |   74.78  141 |   74.51  139 |   74.14  139  SUN BELT
 143  Elon                    =  74.35    5   4   74.10( 128)    0   0  |    0   2  |   74.48  143 |   74.20  143 |   74.05  144 |   72.75  151  CAA
 144  Dayton                  =  74.15    6   4   71.99( 178)    0   0  |    0   1  |   74.15  145 |   74.20  144 |   74.08  143 |   73.85  143  A10
 145  Jacksonville            =  74.06    2   4   80.44(  37)    0   0  |    0   2  |   74.15  144 |   74.07  145 |   73.64  146 |   72.61  153  ATLANTIC SUN
 146  Austin Peay             =  73.72    4   4   66.25( 302)    0   0  |    0   0  |   73.71  148 |   73.67  147 |   73.85  145 |   68.36  200  UAC
 147  Youngstown State        =  73.67    3   5   74.19( 125)    0   1  |    0   2  |   73.76  147 |   73.80  146 |   73.04  149 |   69.88  186  HORIZON
 148  St. Thomas              =  73.44    5   5   72.96( 155)    0   1  |    0   1  |   73.64  150 |   73.35  148 |   72.76  153 |   72.06  160  SUMMIT
 149  Lehigh                  =  73.39    4   6   79.31(  43)    0   2  |    0   2  |   73.69  149 |   73.31  149 |   72.30  158 |   72.89  147  PATRIOT
 150  High Point              =  73.32    5   6   71.16( 197)    0   0  |    0   0  |   73.84  146 |   72.67  155 |   72.28  159 |   70.58  177  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 151  Stony Brook             =  73.11    6   2   70.58( 215)    0   0  |    0   1  |   73.29  151 |   73.13  150 |   72.32  157 |   74.91  131  CAA
 152  Binghamton              =  72.96    7   5   75.43(  98)    0   0  |    0   0  |   72.97  154 |   72.96  151 |   72.94  151 |   76.21  119  AM. EAST
 153  UMBC                    =  72.89    5   5   67.40( 280)    0   0  |    0   0  |   73.00  153 |   72.86  152 |   72.49  154 |   68.20  205  AM. EAST
 154  Duquesne                =  72.88   10   1   64.79( 327)    0   1  |    0   1  |   73.00  152 |   72.31  161 |   73.44  147 |   78.46  104  A10
 155  Furman                  =  72.73    7   4   64.82( 324)    0   0  |    0   0  |   72.79  157 |   72.33  159 |   73.21  148 |   69.30  193  SOCON
 156  UC Davis                =  72.71    4   6   72.86( 157)    0   0  |    0   0  |   72.84  156 |   72.71  154 |   72.12  163 |   70.08  183  MOUNTAIN WEST
 157  Chattanooga             =  72.70    6   3   65.77( 309)    0   0  |    0   0  |   72.66  159 |   72.63  156 |   73.03  150 |   70.16  182  SOCON
 158  Towson                  =  72.61    4   4   76.85(  72)    0   2  |    0   2  |   72.79  158 |   72.77  153 |   71.59  168 |   71.10  172  CAA
 159  Sacramento State        =  72.59    6   4   67.23( 285)    0   0  |    0   0  |   72.91  155 |   72.07  164 |   72.17  161 |   70.63  176  BIG WEST
 160  Idaho State             =  72.46    6   4   68.93( 248)    0   0  |    0   1  |   72.48  160 |   72.47  157 |   72.40  155 |   72.45  156  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 161  Howard                  =  72.33    4   9   75.22( 103)    0   0  |    0   1  |   72.31  161 |   72.43  158 |   72.23  160 |   68.13  207  MEAC
 162  Central Arkansas        =  72.22    2   6   76.67(  75)    0   1  |    0   1  |   72.04  164 |   72.31  160 |   72.79  152 |   67.84  212  UAC
 163  New Mexico State        =  72.12    7   4   68.53( 254)    0   0  |    0   0  |   72.23  162 |   72.14  163 |   71.58  169 |   69.25  194  CUSA
 164  New Mexico              =  71.94    2   6   76.35(  82)    0   0  |    0   2  |   71.88  166 |   71.87  166 |   72.33  156 |   70.64  175  MOUNTAIN WEST
 165  Southern Utah           =  71.93    3   6   73.71( 135)    0   0  |    0   1  |   71.98  165 |   72.17  162 |   71.27  171 |   67.32  216  BIG SKY
 166  VCU                     =  71.86    6   5   65.97( 307)    0   1  |    0   2  |   72.06  163 |   71.82  167 |   71.07  172 |   68.28  201  A10
 167  Drexel                  =  71.82    5   5   72.39( 168)    0   0  |    0   1  |   71.81  167 |   71.93  165 |   71.71  165 |   71.80  163  CAA
 168  South Dakota            =  71.44    5   5   66.91( 291)    0   0  |    0   0  |   71.44  169 |   71.66  168 |   71.04  173 |   69.66  189  SUMMIT
 169  Hawai'i                 =  71.37    2   7   80.52(  35)    0   0  |    0   3  |   71.25  171 |   71.26  170 |   72.12  162 |   72.25  158  MOUNTAIN WEST
 170  App State               =  71.36    5   5   74.14( 127)    0   0  |    0   1  |   71.50  168 |   71.50  169 |   70.50  179 |   72.52  155  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 171  Boise State             =  71.32    4   7   70.69( 209)    0   0  |    0   1  |   71.32  170 |   71.14  172 |   71.62  167 |   68.16  206  PAC-12
 172  Ohio                    =  71.08    3   4   73.84( 132)    0   0  |    0   1  |   71.11  172 |   71.19  171 |   70.79  176 |   71.56  167  MAC
 173  East Tennessee State    =  70.85    7   4   67.75( 273)    0   1  |    0   2  |   70.98  173 |   70.99  173 |   70.03  184 |   71.29  169  SOCON
 174  Radford                 =  70.85    5   4   76.48(  80)    0   1  |    0   2  |   70.93  174 |   70.92  174 |   70.33  180 |   74.34  135  BIG SOUTH
 175  Vermont                 =  70.78    6   4   69.06( 245)    0   0  |    0   1  |   70.69  175 |   70.53  176 |   71.63  166 |   76.12  121  AM. EAST
 176  Arkansas State          =  70.67    3   8   71.35( 194)    0   1  |    0   1  |   70.41  176 |   70.48  178 |   72.11  164 |   67.90  211  SUN BELT
 177  Navy                    =  70.40    5   6   75.65(  92)    0   1  |    0   2  |   70.30  178 |   70.50  177 |   70.66  178 |   73.46  144  PATRIOT
 178  Eastern Kentucky        =  70.37    6   3   65.12( 320)    0   1  |    0   1  |   70.30  177 |   70.35  179 |   70.69  177 |   74.25  137  UAC
 179  Saint Louis             =  70.34    7   5   68.00( 267)    0   0  |    0   0  |   70.22  180 |   70.71  175 |   70.15  182 |   70.50  178  A10
 180  Holy Cross              =  70.26    4   5   75.50(  97)    0   0  |    0   0  |   70.29  179 |   70.20  180 |   70.27  181 |   71.77  165  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 181  La Salle                =  69.96    3   6   77.02(  68)    0   0  |    0   1  |   70.09  181 |   69.85  181 |   69.62  188 |   71.78  164  A10
 182  Charleston              =  69.89    4   4   71.58( 186)    0   1  |    0   2  |   69.76  183 |   69.67  187 |   70.88  175 |   73.98  142  CAA
 183  Providence              =  69.83    4   9   73.52( 140)    0   1  |    0   2  |   69.83  182 |   69.80  182 |   69.89  185 |   67.18  218  BIG EAST
 184  Georgia Southern        =  69.74    3   7   65.39( 317)    0   0  |    0   0  |   69.48  190 |   69.41  190 |   71.49  170 |   66.19  230  SUN BELT
 185  Penn State              =  69.74    1  11   83.88(  13)    0   3  |    0   4  |   69.55  189 |   69.51  189 |   70.95  174 |   68.20  204  BIG TEN
 186  Southern Illinois       =  69.69    8   3   64.00( 335)    0   0  |    0   1  |   69.71  184 |   69.69  186 |   69.58  189 |   70.86  173  MVC
 187  Sam Houston             =  69.69    3   3   76.10(  85)    0   0  |    0   1  |   69.63  187 |   69.61  188 |   70.08  183 |   72.79  150  CUSA
 188  Maine                   =  69.68    5   7   78.01(  57)    0   2  |    0   3  |   69.71  185 |   69.72  185 |   69.54  191 |   72.73  152  AM. EAST
 189  Air Force               =  69.62    4   6   69.06( 246)    0   0  |    0   0  |   69.66  186 |   69.75  184 |   69.22  194 |   67.05  222  MOUNTAIN WEST
 190  Bradley                 =  69.61    6   6   70.41( 221)    0   0  |    0   2  |   69.58  188 |   69.77  183 |   69.44  192 |   71.54  168  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 191  Northern Iowa           =  69.21    1   9   83.63(  14)    0   2  |    0   3  |   69.22  192 |   69.20  191 |   69.23  193 |   68.62  197  MVC
 192  Charlotte               =  69.18    3   6   73.64( 137)    0   0  |    0   0  |   69.08  194 |   69.12  195 |   69.71  186 |   69.60  190  AMERICAN
 193  Robert Morris           =  69.14    5   6   72.84( 159)    0   0  |    0   2  |   69.13  193 |   69.15  194 |   69.17  195 |   69.71  187  HORIZON
 194  Troy                    =  69.11    4   6   72.65( 161)    0   1  |    0   2  |   68.99  196 |   69.11  196 |   69.64  187 |   72.82  148  SUN BELT
 195  William & Mary          =  69.06    5   2   67.00( 290)    0   0  |    0   1  |   69.06  195 |   69.15  193 |   68.92  196 |   73.44  145  CAA
 196  San Diego               =  69.01    7   5   68.87( 251)    0   0  |    0   1  |   69.26  191 |   69.18  192 |   67.65  205 |   69.42  191  WCC
 197  Old Dominion            =  68.71    3   6   73.33( 144)    0   0  |    0   2  |   68.53  198 |   68.65  198 |   69.56  190 |   70.74  174  SUN BELT
 198  Fairleigh Dickinson     =  68.54    5   6   69.16( 242)    0   4  |    0   4  |   68.87  197 |   67.95  204 |   68.22  201 |   69.91  185  NEC
 199  Bryant                  =  68.42    8   2   60.19( 357)    0   0  |    0   0  |   68.20  202 |   68.86  197 |   68.57  197 |   71.26  170  AM. EAST
 200  Western Kentucky        =  68.34    4   4   68.99( 247)    0   1  |    0   1  |   68.42  199 |   68.45  199 |   67.79  204 |   66.08  231  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 201  Bowling Green           =  68.25    4   6   70.36( 222)    0   1  |    0   1  |   68.25  201 |   68.21  201 |   68.35  199 |   66.99  223  MAC
 202  East Texas A&M          =  68.04    3   6   76.13(  84)    0   1  |    0   1  |   68.13  203 |   68.16  202 |   67.46  207 |   65.24  240  SOUTHLAND
 203  UT Arlington            =  68.02    4   4   66.46( 296)    0   1  |    0   1  |   68.33  200 |   67.18  211 |   68.27  200 |   67.08  221  UAC
 204  Utah Valley             =  67.95    4   5   73.87( 131)    0   0  |    0   2  |   67.94  204 |   68.30  200 |   67.34  210 |   69.71  188  BIG WEST
 205  Montana                 =  67.82    3   5   80.45(  36)    0   0  |    0   2  |   67.93  205 |   67.80  205 |   67.38  209 |   68.25  203  BIG SKY
 206  North Florida           =  67.76    5   4   71.07( 202)    0   0  |    0   0  |   67.86  206 |   68.12  203 |   66.65  218 |   68.13  208  ATLANTIC SUN
 207  Eastern Michigan        =  67.73    2   8   76.75(  74)    0   2  |    0   3  |   67.71  208 |   67.64  208 |   68.00  203 |   64.91  246  MAC
 208  Pacific                 =  67.70    3   7   75.00( 111)    0   1  |    0   1  |   67.78  207 |   67.68  206 |   67.40  208 |   68.37  199  WCC
 209  Iona                    =  67.54    6   5   67.20( 286)    0   1  |    0   1  |   67.59  210 |   67.66  207 |   67.12  212 |   66.77  225  METRO
 210  Florida Atlantic        =  67.52    4   7   72.98( 154)    0   1  |    0   2  |   67.66  209 |   67.56  209 |   66.86  216 |   66.68  226  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 211  Lamar                   =  67.23    3   6   72.51( 164)    0   0  |    0   0  |   66.99  211 |   67.08  212 |   68.51  198 |   66.36  229  SOUTHLAND
 212  Drake                   =  67.07    5   7   71.09( 201)    0   1  |    0   2  |   66.88  212 |   67.36  210 |   67.34  211 |   67.75  213  MVC
 213  Delaware                =  66.87    3   6   73.58( 139)    0   0  |    0   3  |   66.81  214 |   67.00  213 |   66.87  215 |   62.95  268  CUSA
 214  Florida International   =  66.86    3   5   67.45( 277)    0   0  |    0   1  |   66.67  216 |   66.64  216 |   68.07  202 |   65.34  239  CUSA
 215  St. Bonaventure         =  66.74    7   3   65.07( 321)    0   0  |    0   0  |   66.68  215 |   66.73  215 |   67.05  213 |   70.21  181  A10
 216  UNC Wilmington          =  66.74    5   2   61.02( 355)    0   0  |    0   0  |   66.87  213 |   66.93  214 |   65.81  224 |   64.65  250  CAA
 217  Brown                   =  66.54    5   7   67.41( 279)    0   0  |    0   1  |   66.37  218 |   66.37  219 |   67.61  206 |   66.55  227  IVY
 218  Tarleton State          =  66.53    4   4   70.63( 211)    0   2  |    0   2  |   66.41  217 |   66.59  217 |   66.92  214 |   69.30  192  UAC
 219  Akron                   =  65.88    4   7   76.02(  86)    0   2  |    0   3  |   65.93  219 |   66.00  221 |   65.43  230 |   65.64  234  MAC
 220  Longwood                =  65.88    3   5   74.90( 114)    0   0  |    0   0  |   65.92  220 |   65.96  223 |   65.54  227 |   70.04  184  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 221  Siena                   =  65.87    7   5   63.98( 336)    0   0  |    0   1  |   65.87  221 |   65.98  222 |   65.69  225 |   66.91  224  METRO
 222  Stephen F. Austin       =  65.76    2   5   74.73( 116)    0   0  |    0   0  |   65.77  222 |   65.16  227 |   66.84  217 |   68.27  202  SOUTHLAND
 223  Purdue Fort Wayne       =  65.75    4   6   65.98( 305)    0   0  |    0   0  |   65.62  224 |   65.70  224 |   66.40  219 |   65.93  233  HORIZON
 224  Southern                =  65.69    0  11   97.48(   2)    0   6  |    0   8  |   65.33  226 |   66.22  220 |   66.28  220 |   65.14  242  SWAC
 225  Western Michigan        =  65.53    3   5   71.12( 199)    0   0  |    0   1  |   65.76  223 |   64.97  230 |   65.63  226 |   65.07  244  MAC
 226  Western Illinois        =  65.34    5   4   65.04( 322)    0   1  |    0   1  |   64.69  235 |   66.55  218 |   65.85  223 |   71.57  166  OVC
 227  Nicholls                =  65.31    3   5   67.62( 276)    0   0  |    0   2  |   65.30  227 |   65.44  225 |   65.11  235 |   62.65  271  SOUTHLAND
 228  Oakland                 =  65.23    4   4   75.21( 104)    0   1  |    0   2  |   65.28  228 |   65.22  226 |   65.07  236 |   69.17  196  HORIZON
 229  Wichita State           =  65.18    5   6   67.08( 287)    0   1  |    0   1  |   65.40  225 |   64.22  244 |   66.01  222 |   65.16  241  AMERICAN
 230  Loyola Chicago          =  65.11    4   7   72.85( 158)    0   0  |    0   1  |   64.92  230 |   65.06  228 |   66.05  221 |   67.62  215  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 231  Yale                    =  64.96    6   4   62.30( 342)    0   0  |    0   0  |   65.04  229 |   64.58  238 |   65.30  233 |   64.87  248  IVY
 232  NJIT                    =  64.91    9   3   61.12( 350)    0   0  |    0   0  |   64.83  232 |   64.78  234 |   65.49  229 |   70.41  179  AM. EAST
 233  Weber State             =  64.90    4   5   65.98( 306)    0   0  |    0   1  |   64.80  233 |   64.86  232 |   65.42  231 |   64.06  258  BIG SKY
 234  Detroit Mercy           =  64.79    6   6   65.53( 313)    0   2  |    0   2  |   64.87  231 |   65.01  229 |   64.03  251 |   63.49  261  HORIZON
 235  North Alabama           =  64.71    4   4   68.51( 255)    0   1  |    0   3  |   64.74  234 |   64.81  233 |   64.41  245 |   67.93  210  UAC
 236  North Carolina A&T      =  64.63    2   6   74.56( 120)    0   1  |    0   1  |   64.64  236 |   64.65  236 |   64.56  242 |   64.05  259  CAA
 237  Hofstra                 =  64.58    4   4   68.80( 253)    0   0  |    0   0  |   64.58  237 |   64.57  239 |   64.61  238 |   67.65  214  CAA
 238  Cleveland State         =  64.47    5   6   65.22( 318)    0   0  |    0   0  |   64.28  242 |   64.87  231 |   64.58  239 |   65.63  235  HORIZON
 239  UAB                     =  64.38    3   6   68.05( 265)    0   0  |    0   1  |   64.32  240 |   64.59  237 |   64.28  247 |   64.36  253  AMERICAN
 240  Kansas City             =  64.37    2   9   77.90(  59)    0   2  |    0   2  |   64.55  238 |   64.22  243 |   63.89  253 |   61.86  280  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 241  Lindenwood              =  64.37    1   9   71.50( 190)    0   1  |    0   1  |   63.96  246 |   64.69  235 |   65.52  228 |   62.08  275  OVC
 242  New Hampshire           =  64.32    7   4   60.71( 356)    0   0  |    0   0  |   64.30  241 |   64.31  241 |   64.45  243 |   64.18  256  AM. EAST
 243  UAlbany                 =  64.24    8   3   61.38( 346)    0   0  |    0   1  |   64.06  243 |   64.10  245 |   65.32  232 |   72.79  149  AM. EAST
 244  Milwaukee               =  64.19    3  10   73.78( 133)    0   1  |    0   2  |   64.32  239 |   64.33  240 |   63.33  258 |   61.92  278  HORIZON
 245  Bucknell                =  64.07    3   7   66.45( 298)    0   0  |    0   0  |   63.99  245 |   64.06  246 |   64.44  244 |   59.72  299  PATRIOT
 246  Louisiana               =  64.02    5   6   67.43( 278)    0   0  |    0   0  |   64.03  244 |   64.30  242 |   63.48  256 |   63.19  266  SUN BELT
 247  Oral Roberts            =  63.90    1  10   82.93(  18)    0   3  |    0   4  |   63.70  247 |   64.01  247 |   64.58  240 |   61.51  285  SUMMIT
 248  West Georgia            =  63.70    6   3   58.35( 359)    0   0  |    0   2  |   63.46  250 |   63.42  253 |   65.28  234 |   67.08  220  UAC
 249  Nevada                  =  63.62    2   9   71.10( 200)    0   0  |    0   0  |   63.54  248 |   63.47  251 |   64.27  248 |   61.94  277  MOUNTAIN WEST
 250  McNeese                 =  63.62    2   8   71.67( 185)    0   1  |    0   1  |   63.47  249 |   63.39  254 |   64.67  237 |   65.34  238  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 251  UT Rio Grande Valley    =  63.56    1  10   80.02(  39)    0   1  |    0   2  |   63.42  252 |   63.54  250 |   64.20  249 |   60.88  291  SOUTHLAND
 252  Wyoming                 =  63.46    3   7   77.31(  63)    0   0  |    0   1  |   63.25  253 |   63.42  252 |   64.40  246 |   67.98  209  MOUNTAIN WEST
 253  Seattle U               =  63.40    4   5   66.65( 294)    0   1  |    0   1  |   63.45  251 |   63.86  248 |   62.33  267 |   60.85  292  WCC
 254  Cal State Fullerton     =  63.39    4   4   66.71( 293)    0   0  |    0   0  |   63.20  254 |   63.20  258 |   64.57  241 |   67.17  219  BIG WEST
 255  Sacred Heart            =  63.13    1   9   70.99( 203)    0   1  |    0   2  |   63.18  255 |   63.12  259 |   62.95  261 |   53.35  339  METRO
 256  Kent State              =  63.09    1   8   73.45( 143)    0   1  |    0   2  |   62.83  257 |   63.22  257 |   63.91  252 |   64.39  252  MAC
 257  Norfolk State           =  62.97    3   6   76.86(  71)    0   1  |    0   3  |   62.65  260 |   63.28  255 |   63.74  254 |   69.23  195  MEAC
 258  UTEP                    =  62.89    6   5   65.84( 308)    0   0  |    0   0  |   62.99  256 |   62.84  260 |   62.57  264 |   65.95  232  MOUNTAIN WEST
 259  Indiana State           =  62.83    6   6   64.48( 329)    0   0  |    0   1  |   62.82  258 |   63.23  256 |   62.14  269 |   63.47  262  MVC
 260  Incarnate Word          =  62.68    3   5   73.30( 145)    0   0  |    0   0  |   62.80  259 |   62.31  265 |   62.83  262 |   66.37  228  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 261  Samford                 =  62.59    3   6   75.77(  90)    0   0  |    0   2  |   62.59  261 |   62.39  264 |   62.97  260 |   64.81  249  SOCON
 262  Dartmouth               =  62.46    5   4   61.08( 352)    0   0  |    0   0  |   62.48  262 |   62.56  261 |   62.14  270 |   61.68  281  IVY
 263  Fordham                 =  62.44    6   5   58.25( 360)    0   1  |    0   1  |   62.33  264 |   62.20  267 |   63.36  257 |   63.20  265  A10
 264  Denver                  =  62.44    3   7   74.62( 118)    0   1  |    0   3  |   62.16  266 |   62.47  262 |   63.57  255 |   64.16  257  WCC
 265  San José State          =  62.36    5   5   71.52( 189)    0   2  |    0   3  |   62.42  263 |   62.43  263 |   61.94  273 |   65.59  236  MOUNTAIN WEST
 266  Cal State Northridge    =  62.30    3   4   70.67( 210)    0   0  |    0   0  |   62.26  265 |   62.27  266 |   62.57  263 |   64.90  247  BIG WEST
 267  Central Michigan        =  62.10    2   8   83.06(  17)    0   3  |    0   4  |   61.83  270 |   61.62  273 |   64.19  250 |   70.29  180  MAC
 268  Loyola Maryland         =  62.09    3   6   68.27( 259)    0   0  |    0   0  |   62.16  267 |   62.03  270 |   61.91  274 |   61.61  282  PATRIOT
 269  UL Monroe               =  62.05    1   8   71.25( 195)    0   0  |    0   2  |   61.77  272 |   62.05  269 |   63.31  259 |   60.16  295  SUN BELT
 270  Western Carolina        =  61.95    7   3   59.16( 358)    0   0  |    0   1  |   62.05  268 |   62.09  268 |   61.27  278 |   62.70  270  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 271  Hampton                 =  61.86    1   6   72.69( 160)    0   0  |    0   0  |   61.17  277 |   63.82  249 |   61.18  282 |   57.81  308  CAA
 272  IU Indianapolis         =  61.85    3   7   69.27( 238)    0   0  |    0   0  |   61.82  271 |   61.85  271 |   61.94  272 |   62.33  272  HORIZON
 273  Stetson                 =  61.79    2   9   76.53(  77)    0   1  |    0   3  |   61.71  273 |   61.54  274 |   62.54  265 |   62.29  273  ATLANTIC SUN
 274  Canisius                =  61.72    5   7   69.43( 233)    0   1  |    0   2  |   61.87  269 |   61.76  272 |   61.02  284 |   61.98  276  METRO
 275  East Carolina           =  61.51    3   7   66.53( 295)    0   0  |    0   1  |   61.29  274 |   61.50  275 |   62.42  266 |   63.35  263  AMERICAN
 276  Tennessee Tech          =  61.37    4   6   65.69( 310)    0   0  |    0   1  |   61.24  276 |   61.47  276 |   61.74  275 |   64.45  251  SOCON
 277  Marist                  =  61.22    3   8   67.36( 282)    0   0  |    0   0  |   61.28  275 |   61.17  278 |   61.07  283 |   59.84  298  METRO
 278  Utah State              =  61.14    2  10   75.50(  96)    0   2  |    0   4  |   61.05  278 |   61.32  277 |   61.19  280 |   59.97  297  PAC-12
 279  Wofford                 =  61.08    4   6   71.92( 180)    0   1  |    0   2  |   60.92  280 |   61.00  280 |   61.95  271 |   65.14  243  SOCON
 280  Alabama A&M             =  60.98    2   6   85.46(   5)    0   2  |    0   4  |   60.80  281 |   60.79  282 |   62.14  268 |   65.01  245  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 281  Mercyhurst              =  60.92    3   8   67.06( 289)    0   2  |    0   2  |   60.97  279 |   60.67  283 |   61.19  281 |   56.94  315  NEC
 282  Little Rock             =  60.66    2   8   74.17( 126)    0   1  |    0   1  |   60.47  282 |   61.00  279 |   60.82  285 |   63.61  260  UAC
 283  Jacksonville State      =  60.54    1   6   67.30( 284)    0   0  |    0   0  |   60.18  283 |   60.92  281 |   61.35  276 |   61.17  290  CUSA
 284  Quinnipiac              =  60.37    2   8   68.05( 266)    0   0  |    0   1  |   60.17  284 |   60.33  285 |   61.28  277 |   63.22  264  METRO
 285  Northwestern State      =  60.17    3   6   80.56(  34)    0   3  |    0   3  |   59.91  286 |   60.56  284 |   60.59  287 |   67.26  217  SOUTHLAND
 286  UC Riverside            =  59.94    0   7   73.93( 130)    0   0  |    0   0  |   59.76  291 |   59.67  293 |   61.24  279 |   59.09  304  BIG WEST
 287  Winthrop                =  59.94    2   7   72.29( 172)    0   0  |    0   2  |   59.89  288 |   60.02  287 |   60.03  291 |   56.06  319  BIG SOUTH
 288  SIU Edwardsville        =  59.94    3   6   69.71( 229)    0   1  |    0   1  |   59.96  285 |   59.98  288 |   59.77  292 |   63.14  267  OVC
 289  Bethune-Cookman         =  59.83    4   5   63.30( 338)    0   0  |    0   2  |   59.84  289 |   60.16  286 |   59.18  296 |   56.51  316  SWAC
 290  Jackson State           =  59.82    1   6   74.95( 113)    0   0  |    0   1  |   59.90  287 |   59.82  290 |   59.47  294 |   58.72  305  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 291  Mercer                  =  59.81    7   2   57.09( 363)    0   0  |    0   1  |   59.68  292 |   59.86  289 |   60.27  289 |   68.40  198  SOCON
 292  Campbell                =  59.77    2   9   71.99( 179)    0   0  |    0   2  |   59.61  293 |   59.61  294 |   60.71  286 |   62.19  274  CAA
 293  Northern Arizona        =  59.64    0   8   84.49(  10)    0   1  |    0   2  |   59.82  290 |   59.72  291 |   58.72  300 |   60.47  294  BIG SKY
 294  UNC Greensboro          =  59.55    3   5   63.22( 339)    0   0  |    0   2  |   59.45  295 |   59.50  295 |   60.07  290 |   59.63  300  SOCON
 295  Southeast Missouri Stat =  59.50    3  10   76.49(  79)    0   2  |    0   2  |   59.60  294 |   58.75  303 |   60.50  288 |   64.26  254  OVC
 296  Northeastern            =  59.31    3   6   63.65( 337)    0   0  |    0   0  |   59.36  296 |   59.68  292 |   58.45  303 |   57.82  307  CAA
 297  Cornell                 =  59.31    5   6   62.03( 344)    0   1  |    0   2  |   59.21  297 |   59.27  296 |   59.76  293 |   61.60  283  IVY
 298  Morehead State          =  59.06    0  11   69.41( 234)    0   2  |    0   2  |   59.05  298 |   59.25  297 |   58.72  301 |   54.15  332  OVC
 299  South Carolina Upstate  =  58.93    5   4   61.32( 347)    0   0  |    0   1  |   59.04  299 |   58.99  299 |   58.34  305 |   61.39  288  BIG SOUTH
 300  Portland State          =  58.89    0  10   75.20( 105)    0   0  |    0   0  |   59.00  300 |   58.96  301 |   58.26  308 |   53.71  336  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 301  South Alabama           =  58.73    3   8   71.16( 196)    0   1  |    0   1  |   58.40  303 |   59.20  298 |   59.32  295 |   64.24  255  SUN BELT
 302  Cal State Bakersfield   =  58.66    1   9   73.76( 134)    0   2  |    0   3  |   58.71  302 |   58.62  305 |   58.49  302 |   55.68  324  BIG WEST
 303  Eastern Illinois        =  58.57    2  11   77.91(  58)    0   1  |    0   2  |   58.77  301 |   58.35  308 |   58.10  310 |   58.39  306  OVC
 304  Saint Mary's            =  58.41    1  10   72.50( 166)    0   0  |    0   0  |   58.28  306 |   58.36  307 |   59.11  297 |   61.42  286  WCC
 305  Buffalo                 =  58.39    4   7   67.92( 269)    0   0  |    0   1  |   58.37  304 |   58.94  302 |   57.48  313 |   61.59  284  MAC
 306  Wright State            =  58.29    1   8   67.92( 270)    0   1  |    0   1  |   58.31  305 |   58.32  309 |   58.20  309 |   56.15  318  HORIZON
 307  Northern Kentucky       =  58.29    2   9   75.57(  94)    0   2  |    0   3  |   57.98  308 |   58.67  304 |   58.92  298 |   62.71  269  HORIZON
 308  Northern Illinois       =  58.13    3   8   66.36( 301)    0   0  |    0   0  |   58.12  307 |   58.39  306 |   57.73  312 |   59.60  301  HORIZON
 309  Lipscomb                =  58.09    1   8   75.39( 100)    0   1  |    0   2  |   57.93  309 |   58.04  310 |   58.84  299 |   57.13  311  ATLANTIC SUN
 310  Omaha                   =  57.71    4   8   70.70( 208)    0   1  |    0   1  |   57.62  310 |   58.96  300 |   55.76  326 |   60.14  296  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 311  Maryland Eastern Shore  =  57.31    1  10   82.40(  22)    0   0  |    0   4  |   57.01  318 |   57.46  311 |   58.31  306 |   61.92  279  MEAC
 312  Georgia State           =  57.30    0  10   72.21( 175)    0   2  |    0   2  |   57.14  313 |   57.10  317 |   58.38  304 |   55.36  326  SUN BELT
 313  Long Island University  =  57.24    2   8   68.89( 250)    0   0  |    0   0  |   57.21  312 |   57.35  312 |   57.13  316 |   55.99  320  NEC
 314  Coppin State            =  57.22    2  11   76.92(  70)    0   2  |    0   3  |   57.29  311 |   57.19  315 |   56.96  318 |   59.13  302  MEAC
 315  UT Martin               =  57.19    3   8   76.97(  69)    0   0  |    0   3  |   57.09  315 |   57.12  316 |   57.79  311 |   65.35  237  OVC
 316  Valparaiso              =  57.07    1  10   70.84( 206)    0   1  |    0   2  |   57.08  316 |   57.22  314 |   56.76  320 |   51.34  348  MVC
 317  American University     =  57.05    1   8   69.37( 235)    0   0  |    0   1  |   57.05  317 |   57.06  318 |   57.02  317 |   53.60  337  PATRIOT
 318  Kennesaw State          =  57.02    2   6   68.23( 261)    0   0  |    0   1  |   56.61  320 |   57.28  313 |   58.31  307 |   61.22  289  CUSA
 319  Rider                   =  56.87    3   6   64.61( 328)    0   0  |    0   0  |   57.13  314 |   56.29  322 |   56.84  319 |   56.24  317  METRO
 320  Arkansas-Pine Bluff     =  56.61    1   9   77.11(  67)    0   0  |    0   1  |   56.69  319 |   56.61  320 |   56.25  322 |   55.80  322  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 321  UMass Lowell            =  56.57    6   5   57.67( 362)    0   0  |    0   0  |   56.24  323 |   56.94  319 |   57.31  314 |   57.43  310  AM. EAST
 322  Alabama State           =  56.41    1   6   71.75( 183)    0   0  |    0   1  |   56.25  322 |   56.37  321 |   57.18  315 |   57.79  309  SWAC
 323  Grambling               =  56.37    1  10   79.27(  45)    0   1  |    0   3  |   56.55  321 |   56.16  323 |   55.98  324 |   57.10  312  SWAC
 324  Utah Tech               =  55.82    2   7   71.37( 193)    0   0  |    0   1  |   55.79  324 |   55.74  325 |   56.14  323 |   60.47  293  BIG SKY
 325  Boston University       =  55.80    2   9   62.10( 343)    0   0  |    0   0  |   55.68  326 |   55.75  324 |   56.38  321 |   53.74  334  PATRIOT
 326  Tennessee State         =  55.75    4   7   70.16( 223)    0   2  |    0   3  |   55.78  325 |   55.62  327 |   55.84  325 |   61.39  287  OVC
 327  New Haven               =  55.56    2   8   64.81( 326)    0   1  |    0   1  |   55.59  327 |   55.66  326 |   55.25  327 |   51.35  347  NEC
 328  Manhattan               =  55.10    3   7   61.04( 354)    0   0  |    0   0  |   54.98  328 |   55.59  328 |   54.72  332 |   57.07  313  METRO
 329  SE Louisiana            =  54.94    2   8   75.28( 102)    0   3  |    0   3  |   54.80  330 |   55.12  329 |   55.19  329 |   54.23  331  SOUTHLAND
 330  Lafayette               =  54.76    1   8   61.92( 345)    0   0  |    0   2  |   54.97  329 |   54.18  331 |   54.92  331 |   51.82  344  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 331  Houston Christian       =  54.58    0  10   76.34(  83)    0   0  |    0   2  |   54.48  331 |   54.46  330 |   55.24  328 |   52.16  342  SOUTHLAND
 332  Merrimack               =  53.68    0  10   70.43( 220)    0   0  |    0   0  |   53.45  332 |   53.49  334 |   55.05  330 |   54.69  329  METRO
 333  Evansville              =  53.63    1  11   68.28( 258)    0   2  |    0   2  |   53.42  333 |   53.77  332 |   54.26  333 |   54.94  328  MVC
 334  North Dakota            =  53.46    2   6   67.78( 272)    0   1  |    0   1  |   53.36  334 |   53.45  335 |   53.90  335 |   57.03  314  SUMMIT
 335  Cal Poly                =  53.16    1   6   75.28( 101)    0   2  |    0   2  |   53.29  335 |   53.12  337 |   52.69  337 |   55.38  325  BIG WEST
 336  Florida A&M             =  53.13    0   7   73.02( 151)    0   0  |    0   1  |   52.90  337 |   53.12  338 |   54.14  334 |   49.59  353  SWAC
 337  Texas A&M-Corpus Christ =  53.06    2   5   69.45( 232)    0   1  |    0   1  |   52.93  336 |   53.69  333 |   52.43  339 |   54.97  327  SOUTHLAND
 338  Queens University       =  52.90    2   7   64.46( 331)    0   1  |    0   2  |   52.85  338 |   53.16  336 |   52.58  338 |   54.28  330  ATLANTIC SUN
 339  Stonehill               =  52.65    1   9   72.90( 156)    0   2  |    0   2  |   52.72  339 |   51.95  341 |   53.62  336 |   53.72  335  NEC
 340  Saint Peter's           =  52.55    1   8   74.58( 119)    0   0  |    0   1  |   52.50  340 |   52.74  339 |   52.40  340 |   52.04  343  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 341  Long Beach State        =  52.27    0   9   77.18(  66)    0   0  |    0   1  |   52.27  341 |   52.30  340 |   52.24  341 |   53.48  338  BIG WEST
 342  Le Moyne                =  51.17    2   8   71.75( 184)    0   2  |    0   3  |   51.28  342 |   50.53  343 |   51.91  342 |   51.71  345  NEC
 343  West Florida            =  50.96    2   7   64.81( 325)    0   0  |    0   0  |   50.90  343 |   50.99  342 |   51.15  346 |   52.69  340  ATLANTIC SUN
 344  Morgan State            =  50.77    0  11   84.70(   9)    0   3  |    0   4  |   50.85  344 |   50.32  345 |   51.23  345 |   49.30  354  MEAC
 345  Alcorn State            =  50.66    0   5   82.85(  19)    0   1  |    0   2  |   50.47  345 |   50.51  344 |   51.74  343 |   55.78  323  SWAC
 346  Colgate                 =  50.10    2   6   62.54( 341)    0   0  |    0   0  |   49.87  347 |   50.23  346 |   50.87  347 |   55.86  321  PATRIOT
 347  Gardner-Webb            =  49.99    0   9   65.39( 316)    0   0  |    0   2  |   49.88  346 |   49.98  347 |   50.46  348 |   48.00  357  BIG SOUTH
 348  Mount St. Mary's        =  49.71    2   9   73.97( 129)    0   2  |    0   3  |   49.41  348 |   49.49  348 |   51.42  344 |   59.11  303  METRO
 349  UNC Asheville           =  49.12    2   8   64.04( 334)    0   0  |    0   1  |   49.01  349 |   49.33  349 |   49.21  349 |   53.87  333  BIG SOUTH
 350  Central Connecticut     =  48.29    3  10   64.88( 323)    0   0  |    0   0  |   48.57  350 |   47.73  351 |   48.14  350 |   51.15  350  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 351  Presbyterian            =  47.24    0   8   69.09( 244)    0   0  |    0   0  |   47.35  351 |   47.32  352 |   46.60  354 |   40.93  362  BIG SOUTH
 352  Delaware State          =  47.00    1   9   72.37( 169)    0   0  |    0   0  |   46.59  353 |   47.95  350 |   47.00  353 |   52.51  341  MEAC
 353  South Carolina State    =  46.74    4   9   62.99( 340)    0   0  |    0   2  |   46.81  352 |   46.36  355 |   47.12  352 |   51.28  349  MEAC
 354  Texas Southern          =  46.66    0  12   84.26(  12)    0   3  |    0   3  |   46.29  354 |   47.04  353 |   47.58  351 |   50.90  351  SWAC
 355  North Carolina Central  =  46.26    0  11   76.77(  73)    0   1  |    0   3  |   46.00  355 |   46.67  354 |   46.58  355 |   51.37  346  MEAC
 356  Bellarmine              =  45.48    0  10   77.23(  64)    0   2  |    0   2  |   45.46  356 |   45.25  356 |   45.97  356 |   39.68  363  ATLANTIC SUN
 357  Charleston Southern     =  43.85    1  11   67.89( 271)    0   0  |    0   0  |   43.63  357 |   44.11  357 |   44.27  357 |   50.68  352  BIG SOUTH
 358  Chicago State           =  42.94    1  10   71.81( 182)    0   1  |    0   2  |   42.71  358 |   42.97  358 |   43.89  358 |   49.01  355  NEC
 359  Prairie View A&M        =  42.36    0   5   78.11(  55)    0   1  |    0   1  |   42.23  359 |   42.14  361 |   43.32  359 |   43.44  360  SWAC
 360  Niagara                 =  41.86    1   9   65.48( 314)    0   1  |    0   1  |   41.55  360 |   42.16  360 |   42.59  361 |   45.11  358  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.52]       [  3.60]       [  2.85]
 361  LSU New Orleans         =  41.67    0  11   70.02( 225)    0   0  |    0   1  |   40.99  361 |   42.53  359 |   43.00  360 |   43.78  359  SOUTHLAND
 362  Wagner                  =  39.82    0   9   72.33( 171)    0   0  |    0   2  |   39.13  362 |   40.44  362 |   41.64  362 |   48.22  356  NEC
 363  Mississippi Valley Stat =  36.24    0  12   65.21( 319)    0   0  |    0   0  |   35.71  363 |   37.18  363 |   36.82  363 |   41.82  361  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.49     16   LSU
   2  BIG TEN                     96.55     18   Michigan
   3  ACC                         90.05     18   Notre Dame
   4  BIG 12                      88.76     16   TCU
   5  BIG EAST                    84.53     11   UConn
   6  PAC-12                      75.87      9   Gonzaga
   7  IVY                         75.14      8   Columbia
   8  A10                         74.88     14   Rhode Island
   9  AMERICAN                    74.21     13   Rice
  10  WCC                         71.76     10   Santa Clara
  11  SUN BELT                    70.83     14   James Madison
  12  BIG SKY                     70.64     11   Montana State
  13  MOUNTAIN WEST               69.87     10   UNLV
  14  MAC                         69.81     12   Miami (OH)
  15  MVC                         69.76     11   Illinois State
  16  CUSA                        69.19     10   Missouri State
  17  UAC                         69.10      9   Abilene Christian
  18  SUMMIT                      68.91      8   South Dakota State
  19  CAA                         67.98     13   Monmouth
  20  AM. EAST                    67.20      9   Binghamton
  21  BIG WEST                    66.34     12   UC San Diego
  22  HORIZON                     65.78     12   Green Bay
  23  SOCON                       64.74      9   Furman
  24  PATRIOT                     63.63     10   Army
  25  OVC                         61.85      9   Southern Indiana
  26  ATLANTIC SUN                60.83      8   Florida Gulf Coast
  27  SOUTHLAND                   60.05     12   East Texas A&M
  28  METRO                       59.76     13   Fairfield
  29  BIG SOUTH                   57.68      9   High Point
  30  MEAC                        55.07      8   Howard
  31  SWAC                        53.73     12   Southern
  32  NEC                         53.02      9   Fairleigh Dickinson
```
