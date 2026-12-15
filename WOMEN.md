# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-14. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 14 Monday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.59 = 8.6 points. The chance of winning is about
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
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
   1  LSU                     = 122.80   12   0   68.86( 253)    0   0  |    2   0  |  123.19    1 |  122.37    1 |  121.88    2 |  115.94    4  SEC
   2  Michigan                = 121.98   11   0   80.59(  33)    3   0  |    5   0  |  122.16    2 |  121.51    2 |  122.07    1 |  112.50    5  BIG TEN
   3  South Carolina          = 120.62   12   0   89.87(   3)    5   0  |    7   0  |  120.73    3 |  120.56    3 |  120.24    3 |  119.58    1  SEC
   4  Texas                   = 116.40   12   0   74.57( 118)    3   0  |    3   0  |  116.16    4 |  116.90    4 |  116.49    4 |  117.04    2  SEC
   5  UConn                   = 114.89    8   4  102.85(   1)    5   4  |    5   4  |  114.99    5 |  114.95    5 |  114.37    5 |  110.47    6  BIG EAST
   6  USC                     = 111.16   10   1   78.62(  49)    2   1  |    3   1  |  111.59    6 |  111.12    6 |  109.40    6 |  101.98   12  BIG TEN
   7  Notre Dame              = 107.75   11   0   79.72(  38)    2   0  |    3   0  |  107.93    7 |  107.85    7 |  106.80    8 |  107.02    7  ACC
   8  UCLA                    = 107.28   10   0   78.87(  44)    1   0  |    4   0  |  107.25    8 |  107.08    8 |  107.77    7 |  116.71    3  BIG TEN
   9  Kentucky                = 106.07   12   0   68.03( 270)    1   0  |    3   0  |  106.08    9 |  106.34    9 |  105.48    9 |  105.47    8  SEC
  10  Duke                    = 105.74    6   3   83.27(  17)    0   2  |    1   3  |  105.89   10 |  105.74   10 |  105.06   10 |   99.96   18  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
  11  Louisville              = 104.86   12   2   71.49( 191)    1   2  |    2   2  |  104.96   11 |  104.76   11 |  104.58   11 |  103.41   10  ACC
  12  Tennessee               = 104.70   10   3   73.14( 152)    0   2  |    0   3  |  104.91   12 |  104.28   14 |  104.57   12 |   95.63   28  SEC
  13  Oklahoma                = 104.39   10   2   74.50( 119)    1   1  |    4   2  |  104.52   14 |  104.47   13 |  103.68   13 |  101.18   14  SEC
  14  Illinois                = 104.13   10   0   68.85( 254)    0   0  |    1   0  |  104.53   13 |  103.79   15 |  103.04   16 |   96.73   24  BIG TEN
  15  Maryland                = 104.04    9   3   75.74(  88)    0   3  |    1   3  |  104.02   15 |  104.50   12 |  103.24   14 |   99.23   20  BIG TEN
  16  Iowa                    = 103.55   11   1   78.36(  53)    2   1  |    4   1  |  103.65   16 |  103.49   16 |  103.20   15 |  103.42    9  BIG TEN
  17  TCU                     = 102.81   13   1   68.97( 250)    0   1  |    1   1  |  102.98   17 |  102.96   17 |  101.80   19 |  101.94   13  BIG 12
  18  Ohio State              = 102.75    9   2   73.19( 149)    0   2  |    1   2  |  102.85   18 |  102.83   18 |  102.14   17 |  100.41   16  BIG TEN
  19  Vanderbilt              = 102.37   10   2   67.70( 276)    0   2  |    0   2  |  102.42   19 |  102.51   19 |  101.91   18 |   99.01   21  SEC
  20  Nebraska                = 101.04   10   1   64.67( 326)    0   1  |    0   1  |  101.25   20 |  101.08   20 |  100.04   20 |   96.68   25  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
  21  Baylor                  =  99.41   11   1   65.64( 309)    0   1  |    0   1  |   99.58   21 |   99.26   22 |   98.93   24 |   93.72   32  BIG 12
  22  Michigan State          =  99.28   11   1   66.97( 291)    0   0  |    0   1  |   99.31   22 |   99.26   21 |   99.19   21 |   98.12   22  BIG TEN
  23  Oklahoma State          =  99.13   10   4   75.18( 106)    0   3  |    1   3  |   99.12   23 |   99.13   23 |   99.15   22 |   90.00   42  BIG 12
  24  Minnesota               =  98.79   12   0   74.69( 115)    0   0  |    0   0  |   98.80   25 |   98.66   24 |   98.97   23 |  102.14   11  BIG TEN
  25  Washington              =  98.64   10   1   73.01( 157)    1   1  |    1   1  |   98.96   24 |   97.98   25 |   98.50   26 |   96.30   26  BIG TEN
  26  West Virginia           =  97.91   10   1   78.71(  47)    0   1  |    0   1  |   97.78   27 |   97.80   26 |   98.62   25 |  100.89   15  BIG 12
  27  Virginia Tech           =  97.87   12   0   69.99( 228)    3   0  |    3   0  |   97.89   26 |   97.79   27 |   97.97   28 |  100.41   17  ACC
  28  North Carolina          =  97.41   10   3   81.66(  26)    0   3  |    2   3  |   97.32   28 |   97.67   28 |   97.30   29 |   99.79   19  ACC
  29  Ole Miss                =  97.10    9   1   65.13( 318)    0   1  |    1   1  |   97.04   29 |   96.72   29 |   98.06   27 |   98.00   23  SEC
  30  NC State                =  95.63    9   4   82.10(  23)    0   2  |    0   4  |   95.70   30 |   95.53   31 |   95.54   30 |   94.20   30  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
  31  Mississippi State       =  95.44   10   1   72.61( 164)    0   1  |    2   1  |   95.50   31 |   95.66   30 |   94.77   31 |   94.10   31  SEC
  32  Alabama                 =  94.46   11   2   61.18( 350)    0   0  |    0   1  |   94.45   32 |   94.49   32 |   94.47   32 |   90.19   40  SEC
  33  Miami                   =  92.82   10   2   68.68( 256)    0   2  |    0   2  |   93.14   33 |   92.01   34 |   92.94   33 |   90.99   39  ACC
  34  Indiana                 =  92.30   11   2   71.47( 192)    0   0  |    0   1  |   92.46   34 |   92.44   33 |   91.33   35 |   86.82   51  BIG TEN
  35  Oregon                  =  91.96    9   4   77.92(  60)    0   1  |    1   2  |   91.98   35 |   91.64   35 |   92.48   34 |   89.83   43  BIG TEN
  36  Arizona State           =  91.26   13   0   68.22( 266)    0   0  |    0   0  |   91.35   37 |   91.26   36 |   90.86   36 |   93.01   34  BIG 12
  37  California              =  91.22   12   0   71.80( 184)    0   0  |    0   0  |   91.36   36 |   91.25   37 |   90.55   38 |   94.68   29  ACC
  38  Butler                  =  91.06   13   0   68.08( 268)    0   0  |    0   0  |   91.31   38 |   91.09   38 |   89.91   40 |   87.98   45  BIG EAST
  39  BYU                     =  90.67   11   2   71.49( 190)    0   0  |    0   0  |   90.76   39 |   90.49   41 |   90.60   37 |   86.17   53  BIG 12
  40  Clemson                 =  90.65   11   2   67.43( 281)    0   2  |    0   2  |   90.71   40 |   90.66   40 |   90.36   39 |   91.52   37  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
  41  St. John's              =  90.52    9   3   75.90(  85)    0   2  |    0   2  |   90.69   41 |   90.69   39 |   89.46   43 |   84.31   64  BIG EAST
  42  Columbia                =  89.91   10   3   82.62(  21)    0   3  |    0   3  |   89.87   42 |   90.03   42 |   89.89   41 |   92.90   35  IVY
  43  Syracuse                =  89.33    9   1   72.24( 172)    1   0  |    2   0  |   89.27   43 |   89.29   44 |   89.65   42 |   93.27   33  ACC
  44  Georgia                 =  89.24    9   3   69.27( 241)    0   0  |    0   2  |   89.21   44 |   89.24   45 |   89.35   44 |   87.30   46  SEC
  45  Virginia                =  88.93    9   4   73.15( 151)    0   1  |    0   2  |   88.79   45 |   89.97   43 |   87.57   50 |   84.48   61  ACC
  46  Princeton               =  88.77   11   3   82.03(  24)    0   1  |    0   1  |   88.77   46 |   88.72   46 |   88.83   45 |   91.35   38  IVY
  47  Wisconsin               =  88.43    8   4   69.75( 231)    0   1  |    0   2  |   88.60   47 |   88.46   47 |   87.63   48 |   80.61   92  BIG TEN
  48  Colorado                =  88.00   11   0   72.16( 176)    0   0  |    2   0  |   88.02   48 |   87.98   48 |   87.92   47 |   95.84   27  BIG 12
  49  Iowa State              =  87.95   11   2   66.02( 302)    0   2  |    0   2  |   87.88   49 |   87.87   49 |   88.43   46 |   91.94   36  BIG 12
  50  Montana State           =  87.39    4   3   83.52(  13)    0   2  |    0   2  |   87.48   50 |   87.40   51 |   87.03   54 |   83.58   70  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
  51  Fairfield               =  87.31    8   3   79.30(  41)    0   0  |    1   1  |   87.35   52 |   87.27   53 |   87.25   52 |   86.39   52  METRO
  52  Texas Tech              =  87.30    8   3   74.79( 113)    0   0  |    0   2  |   87.34   53 |   87.17   54 |   87.35   51 |   90.07   41  BIG 12
  53  Rhode Island            =  87.29    6   5   79.08(  43)    0   0  |    0   4  |   87.33   54 |   87.46   50 |   86.83   56 |   82.82   76  A10
  54  Villanova               =  87.25    7   6   84.42(   9)    0   2  |    0   4  |   87.28   55 |   87.33   52 |   86.96   55 |   86.97   50  BIG EAST
  55  Harvard                 =  87.09    8   5   81.86(  25)    0   2  |    1   3  |   87.35   51 |   86.80   56 |   86.50   58 |   85.56   56  IVY
  56  Kansas State            =  86.86   11   3   72.68( 163)    0   1  |    0   2  |   87.03   56 |   86.06   61 |   87.61   49 |   87.16   47  BIG 12
  57  Florida State           =  86.59   10   2   69.10( 245)    0   1  |    0   1  |   86.65   58 |   86.40   60 |   86.64   57 |   83.94   68  ACC
  58  Utah                    =  86.56    8   3   69.90( 230)    0   1  |    0   2  |   86.66   57 |   86.60   57 |   86.06   59 |   82.98   74  BIG 12
  59  Rutgers                 =  86.39   12   2   66.33( 297)    0   1  |    1   1  |   86.48   59 |   86.55   58 |   85.71   62 |   84.33   63  BIG TEN
  60  South Dakota State      =  86.32    5   5   86.95(   4)    0   3  |    0   4  |   86.35   60 |   86.47   59 |   85.88   60 |   85.38   57  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
  61  James Madison           =  86.16    8   5   73.71( 139)    0   0  |    0   2  |   86.29   61 |   85.35   64 |   87.15   53 |   82.16   77  SUN BELT
  62  Florida                 =  86.16    7   4   75.33(  98)    0   0  |    0   2  |   85.93   62 |   87.04   55 |   85.51   63 |   83.98   67  SEC
  63  Green Bay               =  85.46    7   3   80.97(  31)    0   2  |    1   2  |   85.57   63 |   85.58   62 |   84.76   67 |   84.56   60  HORIZON
  64  Auburn                  =  85.31    9   2   75.77(  87)    0   0  |    1   1  |   85.37   64 |   85.45   63 |   84.78   66 |   87.14   49  SEC
  65  Richmond                =  85.22   10   2   70.62( 214)    0   0  |    1   1  |   85.14   67 |   85.10   65 |   85.81   61 |   87.14   48  A10
  66  Kansas                  =  85.19    8   4   75.33(  97)    0   2  |    0   2  |   85.29   65 |   85.06   66 |   85.01   64 |   84.25   65  BIG 12
  67  Rice                    =  85.09   10   1   69.70( 232)    0   0  |    0   1  |   85.16   66 |   85.01   67 |   84.97   65 |   88.67   44  AMERICAN
  68  Miami (OH)              =  84.34    8   1   70.35( 220)    0   0  |    0   0  |   84.52   68 |   84.30   69 |   83.61   70 |   84.70   59  MAC
  69  Idaho                   =  84.27    8   1   69.56( 233)    0   0  |    0   0  |   84.10   69 |   84.87   68 |   83.90   68 |   83.13   71  BIG SKY
  70  Louisiana Tech          =  83.83    8   3   70.89( 207)    0   0  |    0   2  |   83.86   70 |   83.84   70 |   83.64   69 |   82.88   75  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
  71  UNLV                    =  83.48    5   5   81.46(  28)    0   2  |    0   4  |   83.59   71 |   83.47   71 |   82.99   73 |   81.35   85  MOUNTAIN WEST
  72  Davidson                =  83.02    5   7   78.13(  56)    0   2  |    0   5  |   82.92   75 |   83.10   72 |   83.26   72 |   76.08  123  A10
  73  Seton Hall              =  82.92    6   8   85.05(   6)    0   2  |    1   5  |   82.94   74 |   82.88   74 |   82.91   74 |   81.55   84  BIG EAST
  74  Illinois State          =  82.84    8   3   74.62( 117)    0   0  |    0   1  |   82.98   73 |   82.92   73 |   82.09   79 |   81.08   88  MVC
  75  Santa Clara             =  82.71    8   2   75.24( 104)    0   0  |    0   1  |   82.67   78 |   82.74   75 |   82.81   75 |   86.09   54  WCC
  76  Saint Joseph's          =  82.65    4   5   85.10(   5)    0   2  |    0   3  |   82.74   76 |   82.68   76 |   82.20   78 |   81.08   87  A10
  77  Murray State            =  82.65    7   4   71.93( 178)    0   0  |    0   2  |   82.73   77 |   82.49   79 |   82.58   76 |   79.30   97  MVC
  78  Gonzaga                 =  82.56    7   5   76.58(  75)    0   0  |    0   2  |   82.41   80 |   82.51   78 |   83.27   71 |   81.70   83  PAC-12
  79  Pittsburgh              =  82.34    8   2   60.87( 354)    0   0  |    0   0  |   83.37   72 |   81.23   87 |   80.00   92 |   71.89  162  ACC
  80  Portland                =  82.33    5   4   74.82( 112)    0   0  |    0   3  |   82.49   79 |   82.38   81 |   81.52   84 |   75.97  124  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
  81  Missouri                =  82.27    9   4   68.38( 261)    0   1  |    0   1  |   82.39   81 |   82.20   82 |   81.91   81 |   79.64   96  SEC
  82  Arizona                 =  82.25    9   2   73.50( 143)    0   2  |    0   2  |   82.26   83 |   82.18   84 |   82.36   77 |   85.70   55  BIG 12
  83  Pennsylvania            =  82.25    7   3   75.14( 108)    0   1  |    0   2  |   82.32   82 |   82.41   80 |   81.66   82 |   83.01   73  IVY
  84  South Florida           =  82.16    8   3   73.48( 144)    0   0  |    0   0  |   82.12   86 |   82.55   77 |   81.58   83 |   83.07   72  AMERICAN
  85  Georgia Tech            =  82.09    6   6   78.58(  51)    0   1  |    1   5  |   82.15   85 |   82.02   85 |   81.96   80 |   78.99   98  ACC
  86  Abilene Christian       =  82.09    7   1   68.42( 260)    0   1  |    0   1  |   82.21   84 |   82.19   83 |   81.35   85 |   81.22   86  UAC
  87  Georgetown              =  80.95    7   6   72.22( 173)    0   0  |    0   3  |   81.09   87 |   80.59   92 |   81.07   88 |   75.67  125  BIG EAST
  88  George Mason            =  80.92    9   4   75.73(  89)    0   1  |    0   2  |   80.94   88 |   80.87   88 |   80.94   89 |   83.66   69  A10
  89  Oregon State            =  80.80    6   4   78.77(  46)    0   1  |    2   1  |   80.76   89 |   80.75   89 |   81.09   87 |   81.91   81  PAC-12
  90  North Dakota State      =  80.73    3   6   81.21(  30)    0   0  |    0   1  |   80.66   90 |   80.65   90 |   81.16   86 |   77.50  108  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
  91  Creighton               =  80.72    6   4   78.56(  52)    0   1  |    0   1  |   80.63   91 |   81.37   86 |   79.91   93 |   80.76   90  BIG EAST
  92  Temple                  =  80.37    8   2   78.09(  57)    0   0  |    0   1  |   80.53   92 |   80.47   93 |   79.48   96 |   84.18   66  AMERICAN
  93  Fresno State            =  80.14    9   1   67.26( 287)    0   0  |    0   1  |   80.18   95 |   80.03   95 |   80.16   91 |   80.94   89  PAC-12
  94  Tulane                  =  80.09    9   1   61.20( 348)    0   0  |    0   1  |   80.24   94 |   80.42   94 |   78.83   99 |   80.08   94  AMERICAN
  95  Stanford                =  80.07    6   6   82.85(  20)    0   1  |    0   3  |   79.71   96 |   80.61   91 |   80.61   90 |   84.41   62  ACC
  96  Arkansas                =  79.93    9   1   65.84( 306)    0   0  |    0   0  |   80.37   93 |   79.01   96 |   79.72   95 |   82.09   79  SEC
  97  Houston                 =  78.99    9   4   68.22( 267)    0   2  |    0   3  |   79.25   97 |   78.86   98 |   78.10  105 |   77.93  105  BIG 12
  98  Marshall                =  78.70    7   3   73.73( 138)    0   2  |    0   2  |   78.74  100 |   78.74   99 |   78.49  101 |   82.14   78  SUN BELT
  99  San Francisco           =  78.69    8   2   73.04( 155)    0   0  |    0   2  |   78.92   98 |   78.25  106 |   78.53  100 |   82.01   80  WCC
 100  Missouri State          =  78.63    7   4   73.09( 153)    0   1  |    0   1  |   78.91   99 |   78.48  102 |   77.69  107 |   76.94  112  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 101  Purdue                  =  78.58    8   3   66.17( 299)    0   1  |    0   1  |   78.44  102 |   78.27  105 |   79.74   94 |   81.82   82  BIG TEN
 102  Army                    =  78.49    7   3   75.25( 103)    0   0  |    0   1  |   78.68  101 |   78.59  100 |   77.51  110 |   78.88  100  PATRIOT
 103  Northwestern            =  78.47    7   5   76.62(  74)    0   0  |    1   1  |   78.43  104 |   78.33  103 |   78.91   98 |   78.75  102  BIG TEN
 104  Marquette               =  78.45    6   7   76.93(  70)    0   2  |    0   4  |   78.44  103 |   78.52  101 |   78.39  103 |   76.28  119  BIG EAST
 105  Tulsa                   =  78.41    8   2   60.88( 353)    1   0  |    1   0  |   78.04  106 |   78.91   97 |   79.08   97 |   75.53  128  AMERICAN
 106  Xavier                  =  78.10    6   4   74.28( 123)    0   0  |    0   1  |   78.25  105 |   78.32  104 |   77.09  114 |   74.94  133  BIG EAST
 107  Colorado State          =  77.95    8   4   65.62( 310)    0   0  |    0   1  |   77.90  108 |   77.81  108 |   78.44  102 |   77.10  111  PAC-12
 108  Massachusetts           =  77.83    4   6   78.35(  54)    0   2  |    0   2  |   77.96  107 |   77.68  111 |   77.58  108 |   75.24  129  MAC
 109  Northern Colorado       =  77.76    4   4   83.50(  14)    0   2  |    0   3  |   77.76  110 |   77.72  109 |   77.80  106 |   77.25  110  BIG SKY
 110  San Diego State         =  77.73    6   6   72.95( 158)    0   0  |    0   2  |   77.63  111 |   77.71  110 |   78.20  104 |   76.79  114  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 111  Loyola Marymount        =  77.73    8   3   70.97( 206)    0   0  |    0   1  |   77.89  109 |   77.92  107 |   76.67  121 |   79.73   95  WCC
 112  Toledo                  =  77.32    6   4   74.09( 128)    0   2  |    0   2  |   77.35  113 |   77.34  113 |   77.13  113 |   76.28  120  MAC
 113  Grand Canyon            =  77.22    8   3   72.93( 160)    0   0  |    1   0  |   77.42  112 |   77.08  116 |   76.66  122 |   80.65   91  MOUNTAIN WEST
 114  DePaul                  =  77.16    9   5   71.17( 199)    0   2  |    0   3  |   77.27  114 |   77.24  115 |   76.58  123 |   76.76  116  BIG EAST
 115  Memphis                 =  77.10    7   3   77.69(  63)    0   1  |    1   2  |   77.19  117 |   77.30  114 |   76.38  125 |   80.52   93  AMERICAN
 116  UC San Diego            =  77.10    6   2   70.07( 227)    0   1  |    0   1  |   76.96  118 |   77.46  112 |   77.00  115 |   78.90   99  BIG WEST
 117  Southern Indiana        =  77.02    2   7   85.01(   7)    0   2  |    0   3  |   77.24  115 |   76.54  121 |   76.96  116 |   72.02  161  OVC
 118  Cincinnati              =  76.97    8   4   70.72( 210)    0   1  |    0   1  |   76.89  119 |   76.86  118 |   77.51  109 |   78.68  103  BIG 12
 119  UC Santa Barbara        =  76.89    6   3   68.65( 257)    0   0  |    0   1  |   77.21  116 |   76.57  120 |   76.12  129 |   74.52  136  BIG WEST
 120  Belmont                 =  76.85    4   7   81.42(  29)    0   2  |    0   5  |   76.73  121 |   76.97  117 |   77.14  112 |   76.32  117  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 121  Wake Forest             =  76.75    7   5   67.91( 272)    0   0  |    0   2  |   76.83  120 |   76.48  122 |   76.92  117 |   74.98  131  ACC
 122  Southern Miss           =  76.58    7   3   69.29( 240)    0   0  |    0   1  |   76.40  123 |   76.84  119 |   76.85  118 |   75.64  127  SUN BELT
 123  UC Irvine               =  76.51    6   4   67.45( 280)    0   1  |    0   1  |   76.63  122 |   76.09  125 |   76.76  120 |   74.20  140  BIG WEST
 124  Texas A&M               =  76.34    9   2   63.86( 335)    0   1  |    0   2  |   76.18  127 |   76.25  124 |   77.22  111 |   85.21   58  SEC
 125  Middle Tennessee        =  76.15    7   4   75.97(  84)    0   1  |    1   1  |   76.18  128 |   76.07  126 |   76.16  128 |   78.83  101  CUSA
 126  North Texas             =  76.05    5   3   70.85( 208)    0   2  |    0   2  |   75.92  130 |   75.91  129 |   76.83  119 |   77.86  106  AMERICAN
 127  Monmouth                =  75.98    7   3   69.34( 238)    0   1  |    0   1  |   76.39  124 |   75.92  128 |   74.30  142 |   75.15  130  CAA
 128  Texas State             =  75.94   11   0   57.99( 360)    0   0  |    0   0  |   76.21  125 |   75.84  130 |   74.98  135 |   76.29  118  PAC-12
 129  California Baptist      =  75.87    7   4   73.66( 140)    0   0  |    0   1  |   75.96  129 |   76.35  123 |   74.61  140 |   77.57  107  BIG WEST
 130  UIC                     =  75.87    8   3   71.27( 195)    0   1  |    0   2  |   75.89  131 |   75.97  127 |   75.60  131 |   76.86  113  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 131  UTSA                    =  75.84    4   5   78.59(  50)    0   2  |    0   2  |   75.78  133 |   75.74  131 |   76.31  127 |   75.65  126  AMERICAN
 132  Liberty                 =  75.84    3   6   79.51(  39)    0   0  |    0   1  |   76.20  126 |   75.34  135 |   75.26  133 |   72.07  160  CUSA
 133  Ball State              =  75.58    3   7   80.09(  37)    0   3  |    0   3  |   75.50  138 |   75.33  136 |   76.35  126 |   74.10  141  MAC
 134  George Washington       =  75.56    6   5   70.53( 217)    0   0  |    0   1  |   75.62  134 |   75.50  132 |   75.37  132 |   72.49  157  A10
 135  Florida Gulf Coast      =  75.55    5   5   77.34(  64)    0   2  |    0   3  |   75.81  132 |   75.41  134 |   74.71  137 |   74.02  142  ATLANTIC SUN
 136  Pepperdine              =  75.46    5   5   72.32( 168)    0   0  |    0   1  |   75.56  136 |   75.10  138 |   75.71  130 |   73.10  147  WCC
 137  Boston College          =  75.42    8   5   70.68( 212)    0   0  |    1   2  |   75.55  137 |   74.52  143 |   76.52  124 |   74.69  135  ACC
 138  St. Thomas              =  75.33    5   4   73.17( 150)    0   1  |    0   1  |   75.43  139 |   75.33  137 |   74.92  136 |   73.46  145  SUMMIT
 139  Washington State        =  75.22    4   8   81.52(  27)    0   1  |    0   4  |   75.60  135 |   74.84  142 |   74.27  143 |   71.19  172  PAC-12
 140  SMU                     =  75.21    8   5   71.76( 186)    0   0  |    1   2  |   75.28  141 |   75.42  133 |   74.55  141 |   74.84  134  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 141  Eastern Washington      =  75.13    5   4   74.36( 122)    0   0  |    0   0  |   75.32  140 |   74.92  139 |   74.69  138 |   72.34  158  BIG SKY
 142  UCF                     =  74.90   10   3   64.56( 329)    0   0  |    0   0  |   74.84  143 |   74.89  140 |   75.20  134 |   77.28  109  BIG 12
 143  Coastal Carolina        =  74.88    5   4   72.27( 171)    0   0  |    0   2  |   74.94  142 |   74.87  141 |   74.63  139 |   74.41  137  SUN BELT
 144  Elon                    =  74.30    5   4   73.96( 134)    0   0  |    0   2  |   74.43  144 |   74.13  145 |   74.01  145 |   72.75  152  CAA
 145  Dayton                  =  74.24    6   4   72.20( 174)    0   0  |    0   1  |   74.24  145 |   74.27  144 |   74.21  144 |   73.89  143  A10
 146  Jacksonville            =  74.08    2   4   80.46(  35)    0   0  |    0   2  |   74.17  146 |   74.09  146 |   73.69  147 |   72.60  155  ATLANTIC SUN
 147  Austin Peay             =  73.60    4   4   66.07( 300)    0   0  |    0   0  |   73.59  150 |   73.55  148 |   73.74  146 |   68.28  202  UAC
 148  Youngstown State        =  73.56    3   5   74.06( 129)    0   1  |    0   2  |   73.64  149 |   73.69  147 |   72.93  151 |   69.85  187  HORIZON
 149  Lehigh                  =  73.40    4   6   79.31(  40)    0   2  |    0   2  |   73.68  148 |   73.31  149 |   72.33  159 |   72.89  148  PATRIOT
 150  High Point              =  73.37    5   6   71.23( 197)    0   0  |    0   0  |   73.89  147 |   72.73  157 |   72.33  158 |   70.55  178  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 151  Stony Brook             =  73.10    6   2   70.58( 215)    0   0  |    0   1  |   73.27  151 |   73.10  150 |   72.34  156 |   74.95  132  CAA
 152  South Dakota            =  72.93    5   4   67.52( 279)    0   0  |    0   0  |   72.89  155 |   73.09  151 |   72.80  153 |   71.60  169  SUMMIT
 153  UMBC                    =  72.89    5   5   67.42( 282)    0   0  |    0   0  |   72.99  152 |   72.86  153 |   72.51  155 |   68.22  204  AM. EAST
 154  UC Davis                =  72.85    4   6   73.03( 156)    0   0  |    0   0  |   72.96  153 |   72.87  152 |   72.33  157 |   70.09  184  MOUNTAIN WEST
 155  Binghamton              =  72.84    7   5   75.30( 100)    0   0  |    0   0  |   72.85  157 |   72.83  154 |   72.83  152 |   76.20  121  AM. EAST
 156  Duquesne                =  72.78   10   1   64.61( 328)    0   1  |    0   1  |   72.90  154 |   72.21  162 |   73.34  148 |   78.41  104  A10
 157  Chattanooga             =  72.77    6   3   65.88( 305)    0   0  |    0   0  |   72.72  161 |   72.68  158 |   73.17  150 |   70.10  183  SOCON
 158  Idaho State             =  72.73    6   4   69.24( 242)    0   0  |    0   1  |   72.74  160 |   72.74  156 |   72.68  154 |   72.66  154  BIG SKY
 159  Furman                  =  72.71    7   4   64.90( 321)    0   0  |    0   0  |   72.77  159 |   72.29  160 |   73.27  149 |   69.18  195  SOCON
 160  Towson                  =  72.62    4   4   76.88(  71)    0   2  |    0   2  |   72.79  158 |   72.77  155 |   71.63  169 |   71.11  173  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 161  Sacramento State        =  72.57    6   4   67.20( 288)    0   0  |    0   0  |   72.89  156 |   72.06  164 |   72.16  163 |   70.63  177  BIG WEST
 162  Howard                  =  72.32    4   9   75.21( 105)    0   0  |    0   1  |   72.31  162 |   72.41  159 |   72.22  161 |   68.11  207  MEAC
 163  New Mexico State        =  72.17    7   4   68.59( 258)    0   0  |    0   0  |   72.28  163 |   72.19  163 |   71.68  168 |   69.27  193  CUSA
 164  Southern Utah           =  72.01    3   6   73.78( 137)    0   0  |    0   1  |   72.05  164 |   72.26  161 |   71.38  172 |   67.36  214  BIG SKY
 165  New Mexico              =  71.87    2   6   76.21(  82)    0   0  |    0   2  |   71.81  166 |   71.80  167 |   72.23  160 |   70.63  176  MOUNTAIN WEST
 166  Drexel                  =  71.83    5   5   72.40( 167)    0   0  |    0   1  |   71.81  167 |   71.92  165 |   71.74  167 |   71.80  164  CAA
 167  VCU                     =  71.82    6   5   65.97( 303)    0   1  |    0   2  |   72.02  165 |   71.77  168 |   71.05  173 |   68.31  200  A10
 168  Central Arkansas        =  71.70    2   5   75.18( 107)    0   1  |    0   1  |   71.51  168 |   71.87  166 |   72.21  162 |   68.20  205  UAC
 169  Hawai'i                 =  71.38    2   7   80.53(  34)    0   0  |    0   3  |   71.26  172 |   71.27  171 |   72.10  164 |   72.26  159  MOUNTAIN WEST
 170  Boise State             =  71.34    4   7   70.69( 211)    0   0  |    0   0  |   71.35  170 |   71.16  172 |   71.63  170 |   68.17  206  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 171  Ohio                    =  71.25    3   4   74.17( 126)    0   0  |    0   1  |   71.29  171 |   71.32  170 |   70.97  174 |   71.68  167  MAC
 172  App State               =  71.25    5   5   73.99( 131)    0   0  |    0   1  |   71.39  169 |   71.38  169 |   70.38  179 |   72.50  156  SUN BELT
 173  Charleston              =  70.99    4   3   71.17( 198)    0   1  |    0   2  |   70.84  175 |   70.76  175 |   72.08  165 |   76.77  115  CAA
 174  East Tennessee State    =  70.89    7   4   67.79( 275)    0   1  |    0   2  |   71.02  173 |   71.02  173 |   70.10  182 |   71.33  170  SOCON
 175  Radford                 =  70.82    5   4   76.48(  78)    0   1  |    0   2  |   70.91  174 |   70.89  174 |   70.31  180 |   74.35  138  BIG SOUTH
 176  Vermont                 =  70.74    6   4   69.03( 247)    0   0  |    0   1  |   70.66  176 |   70.49  178 |   71.56  171 |   76.12  122  AM. EAST
 177  Arkansas State          =  70.66    3   8   71.33( 194)    0   1  |    0   1  |   70.41  177 |   70.48  179 |   72.06  166 |   67.92  210  SUN BELT
 178  Navy                    =  70.40    5   6   75.65(  91)    0   1  |    0   2  |   70.29  179 |   70.52  177 |   70.64  176 |   73.44  146  PATRIOT
 179  Eastern Kentucky        =  70.36    6   3   65.14( 317)    0   1  |    0   1  |   70.30  178 |   70.35  180 |   70.66  175 |   74.25  139  UAC
 180  Saint Louis             =  70.25    7   5   67.89( 273)    0   0  |    0   0  |   70.14  181 |   70.60  176 |   70.04  184 |   70.36  181  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 181  Holy Cross              =  70.24    4   5   75.49(  92)    0   0  |    0   0  |   70.26  180 |   70.19  181 |   70.25  181 |   71.80  163  PATRIOT
 182  La Salle                =  69.98    3   6   77.05(  67)    0   0  |    0   1  |   70.11  182 |   69.86  183 |   69.65  189 |   71.79  165  A10
 183  Air Force               =  69.81    4   6   69.33( 239)    0   0  |    0   0  |   69.84  183 |   69.92  182 |   69.44  194 |   67.10  218  MOUNTAIN WEST
 184  Southern Illinois       =  69.75    8   3   64.08( 332)    0   0  |    0   1  |   69.78  184 |   69.75  185 |   69.68  188 |   70.90  174  MVC
 185  Bradley                 =  69.70    6   6   70.65( 213)    0   0  |    0   2  |   69.66  186 |   69.85  184 |   69.57  191 |   71.74  166  MVC
 186  Sam Houston             =  69.65    3   3   76.01(  83)    0   0  |    0   1  |   69.60  189 |   69.55  188 |   70.04  183 |   72.77  151  CUSA
 187  Maine                   =  69.64    5   7   77.97(  59)    0   2  |    0   3  |   69.66  185 |   69.68  186 |   69.48  193 |   72.72  153  AM. EAST
 188  Providence              =  69.63    4   9   73.41( 147)    0   1  |    0   2  |   69.63  188 |   69.60  187 |   69.71  187 |   67.18  217  BIG EAST
 189  Montana                 =  69.59    3   4   78.62(  48)    0   0  |    0   1  |   69.64  187 |   69.52  189 |   69.50  192 |   68.45  197  BIG SKY
 190  Troy                    =  69.42    4   6   72.94( 159)    0   1  |    0   2  |   69.31  193 |   69.44  190 |   69.89  186 |   72.84  149  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 191  Charlotte               =  69.42    3   6   74.04( 130)    0   0  |    0   0  |   69.31  192 |   69.37  193 |   69.95  185 |   69.83  188  AMERICAN
 192  Northern Iowa           =  69.37    1   9   83.77(  12)    0   2  |    0   3  |   69.38  190 |   69.37  192 |   69.34  195 |   68.76  196  MVC
 193  Penn State              =  69.35    1  11   83.34(  16)    0   3  |    0   4  |   69.17  195 |   69.13  195 |   70.52  177 |   67.90  211  BIG TEN
 194  William & Mary          =  69.30    5   2   67.53( 278)    0   0  |    0   1  |   69.29  194 |   69.39  191 |   69.19  196 |   73.48  144  CAA
 195  San Diego               =  69.13    7   5   69.02( 248)    0   0  |    0   1  |   69.37  191 |   69.29  194 |   67.78  204 |   69.43  191  WCC
 196  Robert Morris           =  69.01    5   5   70.54( 216)    0   0  |    0   1  |   69.00  196 |   69.03  196 |   68.97  197 |   69.64  190  HORIZON
 197  Georgia Southern        =  68.78    2   7   64.92( 320)    0   0  |    0   0  |   68.54  199 |   68.48  199 |   70.41  178 |   64.36  250  SUN BELT
 198  Old Dominion            =  68.76    3   6   73.43( 146)    0   0  |    0   2  |   68.59  198 |   68.72  198 |   69.59  190 |   70.75  175  SUN BELT
 199  Fairleigh Dickinson     =  68.66    5   6   69.19( 243)    0   4  |    0   4  |   68.99  197 |   68.09  203 |   68.32  199 |   69.88  186  NEC
 200  Western Kentucky        =  68.33    4   4   68.97( 251)    0   1  |    0   1  |   68.41  200 |   68.44  200 |   67.80  203 |   66.11  227  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 201  Bryant                  =  68.28    8   2   59.98( 357)    0   0  |    0   0  |   68.01  202 |   68.85  197 |   68.35  198 |   71.28  171  AM. EAST
 202  Longwood                =  67.98    3   4   73.38( 148)    0   0  |    0   0  |   67.97  203 |   67.97  204 |   68.04  201 |   70.29  182  BIG SOUTH
 203  Utah Valley             =  67.89    4   5   73.89( 135)    0   0  |    0   1  |   67.89  205 |   68.23  201 |   67.28  208 |   69.74  189  BIG WEST
 204  North Florida           =  67.85    5   4   71.24( 196)    0   0  |    0   0  |   67.94  204 |   68.20  202 |   66.79  215 |   68.32  199  ATLANTIC SUN
 205  UT Arlington            =  67.82    4   4   66.06( 301)    0   1  |    0   1  |   68.12  201 |   66.95  211 |   68.14  200 |   67.02  220  UAC
 206  Pacific                 =  67.76    3   7   75.08( 109)    0   1  |    0   1  |   67.84  206 |   67.74  205 |   67.45  207 |   68.41  198  WCC
 207  Eastern Michigan        =  67.66    2   8   76.70(  73)    0   2  |    0   3  |   67.64  209 |   67.58  209 |   67.90  202 |   64.79  246  MAC
 208  East Texas A&M          =  67.61    3   6   75.43(  94)    0   1  |    0   1  |   67.70  207 |   67.72  206 |   67.01  210 |   64.71  247  SOUTHLAND
 209  Florida Atlantic        =  67.53    4   6   71.84( 182)    0   1  |    0   2  |   67.68  208 |   67.59  208 |   66.80  214 |   66.99  221  AMERICAN
 210  Iona                    =  67.52    6   5   67.18( 289)    0   1  |    0   1  |   67.56  210 |   67.63  207 |   67.13  209 |   66.78  223  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 211  Delaware                =  66.88    3   6   73.59( 141)    0   0  |    0   3  |   66.82  211 |   67.01  210 |   66.89  212 |   62.94  267  CUSA
 212  Florida International   =  66.62    3   5   67.17( 290)    0   0  |    0   1  |   66.43  214 |   66.41  215 |   67.77  205 |   65.11  239  CUSA
 213  UNC Wilmington          =  66.57    5   2   60.61( 355)    0   0  |    0   0  |   66.70  212 |   66.77  212 |   65.67  224 |   64.50  248  CAA
 214  St. Bonaventure         =  66.56    7   3   64.83( 322)    0   0  |    0   0  |   66.50  213 |   66.53  214 |   66.86  213 |   70.05  185  A10
 215  Brown                   =  66.51    5   7   67.36( 284)    0   0  |    0   1  |   66.34  216 |   66.35  216 |   67.55  206 |   66.54  224  IVY
 216  Bowling Green           =  66.30    3   6   70.33( 221)    0   1  |    0   1  |   66.34  215 |   66.30  217 |   66.11  219 |   65.20  237  MAC
 217  Purdue Fort Wayne       =  65.98    4   6   66.28( 298)    0   0  |    0   0  |   65.86  221 |   65.91  221 |   66.60  216 |   66.16  226  HORIZON
 218  Drake                   =  65.97    4   7   70.83( 209)    0   1  |    0   2  |   65.88  220 |   66.17  219 |   66.00  220 |   65.97  229  MVC
 219  Akron                   =  65.91    4   7   76.22(  81)    0   2  |    0   3  |   65.97  217 |   66.01  220 |   65.47  229 |   65.62  230  MAC
 220  Stephen F. Austin       =  65.90    2   5   74.89( 111)    0   0  |    0   0  |   65.91  218 |   65.31  225 |   66.94  211 |   68.25  203  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 221  Siena                   =  65.75    7   5   63.78( 337)    0   0  |    0   1  |   65.75  222 |   65.85  222 |   65.56  226 |   66.89  222  METRO
 222  Southern                =  65.73    0  11   97.56(   2)    0   6  |    0   8  |   65.36  224 |   66.27  218 |   66.31  218 |   65.15  238  SWAC
 223  Wichita State           =  65.64    4   6   68.81( 255)    0   1  |    0   1  |   65.89  219 |   64.54  239 |   66.58  217 |   64.31  252  AMERICAN
 224  Western Illinois        =  65.53    5   4   65.34( 313)    0   1  |    0   1  |   64.89  231 |   66.76  213 |   65.99  221 |   71.65  168  OVC
 225  Western Michigan        =  65.48    3   5   71.01( 205)    0   0  |    0   1  |   65.70  223 |   64.91  230 |   65.58  225 |   64.95  243  MAC
 226  Nicholls                =  65.36    3   5   67.41( 283)    0   0  |    0   2  |   65.35  225 |   65.47  223 |   65.21  232 |   62.24  273  SOUTHLAND
 227  Oakland                 =  65.29    4   4   75.31(  99)    0   1  |    0   2  |   65.33  226 |   65.27  226 |   65.14  234 |   69.18  194  HORIZON
 228  UAB                     =  65.19    2   6   70.30( 222)    0   0  |    0   1  |   65.09  227 |   65.41  224 |   65.25  231 |   63.86  258  AMERICAN
 229  Loyola Chicago          =  65.09    4   7   72.74( 161)    0   0  |    0   1  |   64.90  230 |   65.05  229 |   65.96  222 |   67.63  213  A10
 230  Lamar                   =  65.06    2   6   74.71( 114)    0   0  |    0   0  |   64.84  233 |   65.07  228 |   65.94  223 |   65.56  232  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 231  Yale                    =  64.97    6   4   62.30( 343)    0   0  |    0   0  |   65.05  228 |   64.57  237 |   65.32  230 |   64.88  244  IVY
 232  Detroit Mercy           =  64.96    6   6   65.82( 307)    0   2  |    0   2  |   65.02  229 |   65.17  227 |   64.28  248 |   63.55  262  HORIZON
 233  NJIT                    =  64.94    9   3   61.16( 351)    0   0  |    0   0  |   64.86  232 |   64.83  232 |   65.51  227 |   70.39  179  AM. EAST
 234  North Alabama           =  64.78    4   4   68.45( 259)    0   1  |    0   3  |   64.80  234 |   64.89  231 |   64.45  241 |   68.05  209  UAC
 235  Hofstra                 =  64.68    4   4   68.97( 249)    0   0  |    0   0  |   64.68  236 |   64.66  235 |   64.76  238 |   67.82  212  CAA
 236  Weber State             =  64.57    4   4   63.79( 336)    0   0  |    0   0  |   64.46  238 |   64.55  238 |   65.07  236 |   64.15  257  BIG SKY
 237  Kansas City             =  64.56    2   9   78.08(  58)    0   2  |    0   2  |   64.73  235 |   64.40  241 |   64.11  252 |   61.77  280  SUMMIT
 238  North Carolina A&T      =  64.51    2   6   74.40( 121)    0   1  |    0   1  |   64.52  237 |   64.53  240 |   64.41  243 |   63.86  259  CAA
 239  Tarleton State          =  64.46    3   4   68.33( 262)    0   2  |    0   2  |   64.43  239 |   64.57  236 |   64.36  246 |   65.31  235  UAC
 240  Lindenwood              =  64.38    1   9   71.57( 188)    0   1  |    0   1  |   63.98  244 |   64.71  234 |   65.50  228 |   62.20  275  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 241  Cleveland State         =  64.30    5   6   64.82( 323)    0   0  |    0   0  |   64.10  242 |   64.72  233 |   64.37  245 |   65.28  236  HORIZON
 242  New Hampshire           =  64.20    7   4   60.52( 356)    0   0  |    0   0  |   64.18  241 |   64.19  244 |   64.35  247 |   64.15  256  AM. EAST
 243  Milwaukee               =  64.19    3  10   73.78( 136)    0   1  |    0   2  |   64.33  240 |   64.33  242 |   63.34  256 |   61.91  278  HORIZON
 244  UAlbany                 =  64.13    8   3   61.19( 349)    0   0  |    0   1  |   63.95  246 |   64.00  248 |   65.15  233 |   72.80  150  AM. EAST
 245  Bucknell                =  64.06    3   7   66.42( 296)    0   0  |    0   0  |   63.98  245 |   64.04  246 |   64.45  242 |   59.71  300  PATRIOT
 246  Louisiana               =  64.00    5   6   67.34( 285)    0   0  |    0   0  |   64.01  243 |   64.26  243 |   63.48  254 |   62.84  268  SUN BELT
 247  Oral Roberts            =  63.99    1  10   83.00(  19)    0   3  |    0   4  |   63.79  247 |   64.08  245 |   64.66  239 |   61.39  287  SUMMIT
 248  McNeese                 =  63.84    2   8   71.90( 179)    0   1  |    0   1  |   63.70  248 |   63.62  251 |   64.82  237 |   65.50  233  SOUTHLAND
 249  UT Rio Grande Valley    =  63.65    1  10   80.15(  36)    0   1  |    0   2  |   63.52  251 |   63.63  250 |   64.25  249 |   60.98  290  SOUTHLAND
 250  Nevada                  =  63.63    2   9   71.11( 202)    0   0  |    0   0  |   63.54  250 |   63.48  252 |   64.25  250 |   61.93  277  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 251  Seattle U               =  63.55    4   5   66.93( 293)    0   1  |    0   1  |   63.58  249 |   64.01  247 |   62.53  265 |   60.87  291  WCC
 252  West Georgia            =  63.53    6   3   58.00( 359)    0   0  |    0   2  |   63.30  252 |   63.19  256 |   65.13  235 |   67.10  219  UAC
 253  Cal State Fullerton     =  63.36    4   4   66.68( 294)    0   0  |    0   0  |   63.19  253 |   63.16  257 |   64.51  240 |   67.18  216  BIG WEST
 254  Wyoming                 =  63.31    3   7   77.19(  66)    0   0  |    0   1  |   63.11  255 |   63.27  253 |   64.21  251 |   68.06  208  MOUNTAIN WEST
 255  Sacred Heart            =  63.12    1   9   71.02( 204)    0   1  |    0   2  |   63.17  254 |   63.11  258 |   62.97  261 |   53.41  339  METRO
 256  Kent State              =  63.10    1   8   73.45( 145)    0   1  |    0   2  |   62.86  258 |   63.24  254 |   63.89  253 |   64.35  251  MAC
 257  UTEP                    =  62.95    6   5   65.94( 304)    0   0  |    0   0  |   63.05  256 |   62.90  259 |   62.64  263 |   65.97  228  MOUNTAIN WEST
 258  Incarnate Word          =  62.85    3   5   73.53( 142)    0   0  |    0   0  |   62.97  257 |   62.48  262 |   63.03  259 |   66.51  225  SOUTHLAND
 259  Indiana State           =  62.84    6   6   64.71( 324)    0   0  |    0   1  |   62.82  259 |   63.23  255 |   62.17  268 |   63.58  261  MVC
 260  Samford                 =  62.62    3   6   75.82(  86)    0   0  |    0   2  |   62.61  260 |   62.42  264 |   63.00  260 |   64.83  245  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 261  Cal State Northridge    =  62.52    3   4   71.06( 203)    0   0  |    0   0  |   62.47  261 |   62.50  260 |   62.80  262 |   65.03  240  BIG WEST
 262  Fordham                 =  62.41    6   5   58.23( 358)    0   1  |    0   1  |   62.29  264 |   62.18  267 |   63.30  257 |   63.17  266  A10
 263  San José State          =  62.40    5   5   71.57( 189)    0   2  |    0   3  |   62.47  262 |   62.48  263 |   61.99  271 |   65.61  231  MOUNTAIN WEST
 264  Dartmouth               =  62.38    5   4   60.97( 352)    0   0  |    0   0  |   62.41  263 |   62.49  261 |   62.09  269 |   61.67  281  IVY
 265  Central Michigan        =  62.32    2   8   83.42(  15)    0   3  |    0   4  |   62.02  266 |   61.90  270 |   64.37  244 |   70.38  180  MAC
 266  Denver                  =  62.28    3   7   74.25( 124)    0   1  |    0   2  |   62.02  267 |   62.31  265 |   63.35  255 |   64.15  255  WCC
 267  Loyola Maryland         =  62.07    3   6   68.25( 265)    0   0  |    0   0  |   62.14  265 |   62.02  268 |   61.89  273 |   61.59  282  PATRIOT
 268  UL Monroe               =  62.01    1   8   71.14( 200)    0   0  |    0   2  |   61.75  269 |   61.92  269 |   63.26  258 |   60.28  295  SUN BELT
 269  Norfolk State           =  61.92    3   5   74.42( 120)    0   1  |    0   2  |   61.67  271 |   62.20  266 |   62.49  266 |   69.27  192  MEAC
 270  Stetson                 =  61.83    2   9   76.53(  77)    0   1  |    0   3  |   61.76  268 |   61.59  273 |   62.59  264 |   62.37  271  ATLANTIC SUN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 271  Hampton                 =  61.83    1   6   72.70( 162)    0   0  |    0   0  |   61.14  276 |   63.77  249 |   61.16  278 |   57.82  308  CAA
 272  IU Indianapolis         =  61.73    3   7   69.17( 244)    0   0  |    0   0  |   61.71  270 |   61.76  271 |   61.73  274 |   62.33  272  HORIZON
 273  East Carolina           =  61.49    3   7   66.48( 295)    0   0  |    0   1  |   61.29  273 |   61.51  274 |   62.34  267 |   63.32  263  AMERICAN
 274  Western Carolina        =  61.48    7   2   56.81( 362)    0   0  |    0   0  |   61.58  272 |   61.66  272 |   60.73  284 |   62.57  270  SOCON
 275  Tennessee Tech          =  61.39    4   6   65.72( 308)    0   0  |    0   1  |   61.26  274 |   61.49  275 |   61.73  275 |   64.45  249  SOCON
 276  Marist                  =  61.17    3   8   67.29( 286)    0   0  |    0   0  |   61.23  275 |   61.13  277 |   61.02  280 |   59.83  299  METRO
 277  Wofford                 =  61.10    4   6   71.86( 181)    0   1  |    0   2  |   60.92  279 |   61.07  278 |   61.93  272 |   64.96  242  SOCON
 278  Utah State              =  61.04    2  10   75.43(  95)    0   2  |    0   3  |   60.97  277 |   61.19  276 |   61.07  279 |   60.01  297  PAC-12
 279  Alabama A&M             =  60.79    2   5   78.77(  45)    0   1  |    0   3  |   60.60  280 |   60.59  283 |   61.99  270 |   64.98  241  SWAC
 280  Canisius                =  60.75    4   7   70.26( 223)    0   1  |    0   2  |   60.95  278 |   60.81  280 |   59.81  292 |   60.84  292  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 281  Little Rock             =  60.69    2   8   74.22( 125)    0   1  |    0   1  |   60.50  281 |   61.06  279 |   60.83  281 |   63.61  260  UAC
 282  Northwestern State      =  60.38    3   6   80.79(  32)    0   3  |    0   3  |   60.11  284 |   60.78  281 |   60.79  282 |   67.21  215  SOUTHLAND
 283  Quinnipiac              =  60.35    2   8   68.03( 269)    0   0  |    0   1  |   60.16  282 |   60.32  284 |   61.19  277 |   63.24  264  METRO
 284  Jacksonville State      =  60.12    1   5   66.96( 292)    0   0  |    0   0  |   59.74  291 |   60.64  282 |   60.79  283 |   62.23  274  CUSA
 285  SIU Edwardsville        =  60.10    3   6   69.91( 229)    0   1  |    0   1  |   60.12  283 |   60.16  286 |   59.93  290 |   63.18  265  OVC
 286  UC Riverside            =  60.07    0   7   74.14( 127)    0   0  |    0   0  |   59.90  290 |   59.81  290 |   61.33  276 |   59.05  304  BIG WEST
 287  Winthrop                =  59.96    2   7   72.32( 169)    0   0  |    0   2  |   59.90  289 |   60.05  287 |   60.05  288 |   56.04  320  BIG SOUTH
 288  Bethune-Cookman         =  59.91    4   5   63.54( 339)    0   0  |    0   1  |   59.91  288 |   60.23  285 |   59.33  297 |   56.70  316  SWAC
 289  Jackson State           =  59.91    1   6   75.07( 110)    0   0  |    0   1  |   59.99  286 |   59.91  288 |   59.58  294 |   58.68  305  SWAC
 290  Mercyhurst              =  59.84    3   7   64.54( 330)    0   1  |    0   1  |   59.95  287 |   59.55  295 |   59.91  291 |   56.74  315  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 291  Northern Arizona        =  59.82    0   8   84.71(   8)    0   1  |    0   3  |   59.99  285 |   59.90  289 |   58.93  300 |   60.50  294  BIG SKY
 292  UNC Greensboro          =  59.76    3   5   63.88( 334)    0   0  |    0   2  |   59.66  292 |   59.70  292 |   60.31  287 |   59.65  301  SOCON
 293  Campbell                =  59.67    2   9   71.81( 183)    0   0  |    0   2  |   59.52  294 |   59.52  296 |   60.58  285 |   62.17  276  CAA
 294  Mercer                  =  59.58    7   2   56.65( 363)    0   0  |    0   1  |   59.45  295 |   59.65  293 |   59.98  289 |   68.28  201  SOCON
 295  Southeast Missouri Stat =  59.53    3  10   76.55(  76)    0   2  |    0   2  |   59.62  293 |   58.78  306 |   60.52  286 |   64.28  253  OVC
 296  Wright State            =  59.34    1   7   69.36( 236)    0   1  |    0   1  |   59.30  297 |   59.32  298 |   59.58  293 |   57.53  310  HORIZON
 297  Northeastern            =  59.26    3   6   63.56( 338)    0   0  |    0   0  |   59.30  296 |   59.64  294 |   58.39  305 |   57.83  307  CAA
 298  Cornell                 =  59.10    5   6   61.66( 346)    0   1  |    0   2  |   59.02  301 |   59.06  301 |   59.54  295 |   61.45  284  IVY
 299  Morehead State          =  59.07    0  11   69.38( 235)    0   2  |    0   2  |   59.07  298 |   59.29  299 |   58.69  302 |   54.09  332  OVC
 300  South Carolina Upstate  =  58.94    5   4   61.30( 347)    0   0  |    0   1  |   59.05  299 |   59.01  302 |   58.35  307 |   61.38  288  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 301  Portland State          =  58.93    0  10   75.26( 102)    0   0  |    0   0  |   59.05  300 |   59.00  303 |   58.31  308 |   53.72  336  BIG SKY
 302  Northern Illinois       =  58.91    3   7   65.54( 312)    0   0  |    0   0  |   58.86  303 |   59.15  300 |   58.65  304 |   59.85  298  HORIZON
 303  South Alabama           =  58.86    3   8   71.35( 193)    0   1  |    0   1  |   58.52  305 |   59.33  297 |   59.40  296 |   64.16  254  SUN BELT
 304  Cal State Bakersfield   =  58.85    1   9   73.97( 132)    0   2  |    0   3  |   58.91  302 |   58.82  305 |   58.68  303 |   55.69  325  BIG WEST
 305  Eastern Illinois        =  58.55    2  11   77.90(  61)    0   1  |    0   2  |   58.75  304 |   58.32  309 |   58.10  310 |   58.27  306  OVC
 306  Saint Mary's            =  58.43    1  10   72.54( 165)    0   0  |    0   0  |   58.30  306 |   58.37  308 |   59.07  298 |   61.43  285  WCC
 307  Omaha                   =  58.42    4   7   70.17( 225)    0   1  |    0   1  |   58.30  307 |   59.72  291 |   56.51  322 |   60.10  296  SUMMIT
 308  Northern Kentucky       =  58.35    2   9   75.69(  90)    0   2  |    0   3  |   58.06  309 |   58.67  307 |   58.98  299 |   62.67  269  HORIZON
 309  Buffalo                 =  58.31    4   7   67.80( 274)    0   0  |    0   1  |   58.29  308 |   58.86  304 |   57.36  314 |   61.50  283  MAC
 310  Lipscomb                =  58.11    1   8   75.44(  93)    0   1  |    0   2  |   57.95  310 |   58.07  310 |   58.84  301 |   57.12  313  ATLANTIC SUN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 311  Georgia State           =  57.31    0  10   72.19( 175)    0   2  |    0   2  |   57.15  315 |   57.12  317 |   58.37  306 |   55.31  327  SUN BELT
 312  Long Island University  =  57.27    2   8   68.95( 252)    0   0  |    0   0  |   57.24  313 |   57.39  312 |   57.15  316 |   55.93  322  NEC
 313  Coppin State            =  57.25    2  11   76.95(  69)    0   2  |    0   3  |   57.32  311 |   57.22  315 |   56.98  319 |   59.20  302  MEAC
 314  Valparaiso              =  57.25    1  10   71.11( 201)    0   1  |    0   2  |   57.25  312 |   57.40  311 |   56.96  320 |   51.45  347  MVC
 315  UT Martin               =  57.20    3   8   76.99(  68)    0   0  |    0   3  |   57.10  317 |   57.13  316 |   57.77  312 |   65.36  234  OVC
 316  Utah Tech               =  57.20    2   6   69.36( 237)    0   0  |    0   0  |   57.12  316 |   57.08  319 |   57.75  313 |   60.55  293  BIG SKY
 317  American University     =  57.10    1   8   69.43( 234)    0   0  |    0   1  |   57.10  318 |   57.11  318 |   57.07  317 |   53.60  337  PATRIOT
 318  Maryland Eastern Shore  =  57.09    1  10   82.10(  22)    0   0  |    0   4  |   56.80  319 |   57.26  314 |   58.05  311 |   61.84  279  MEAC
 319  Kennesaw State          =  57.06    2   6   68.32( 263)    0   0  |    0   1  |   56.66  320 |   57.32  313 |   58.29  309 |   61.25  289  CUSA
 320  Rider                   =  56.89    3   6   64.66( 327)    0   0  |    0   0  |   57.15  314 |   56.30  322 |   56.88  321 |   56.30  318  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 321  Alabama State           =  56.49    1   6   71.90( 180)    0   0  |    0   1  |   56.34  322 |   56.44  321 |   57.26  315 |   57.80  309  SWAC
 322  Grambling               =  56.36    1  10   79.22(  42)    0   1  |    0   3  |   56.54  321 |   56.18  324 |   55.97  324 |   57.17  312  SWAC
 323  UMass Lowell            =  56.27    6   5   57.21( 361)    0   0  |    0   0  |   55.95  323 |   56.63  320 |   56.99  318 |   57.42  311  AM. EAST
 324  Tennessee State         =  55.79    4   7   70.23( 224)    0   2  |    0   3  |   55.82  325 |   55.68  326 |   55.88  325 |   61.41  286  OVC
 325  Texas A&M-Corpus Christ =  55.73    2   4   71.76( 185)    0   1  |    0   1  |   55.58  326 |   56.22  323 |   55.48  326 |   55.98  321  SOUTHLAND
 326  Arkansas-Pine Bluff     =  55.73    1   8   78.20(  55)    0   0  |    0   1  |   55.90  324 |   55.64  327 |   55.15  330 |   56.21  319  SWAC
 327  Boston University       =  55.57    2   9   61.81( 345)    0   0  |    0   0  |   55.45  328 |   55.54  329 |   56.12  323 |   53.73  334  PATRIOT
 328  New Haven               =  55.50    2   8   64.68( 325)    0   1  |    0   1  |   55.53  327 |   55.59  328 |   55.20  329 |   51.35  349  NEC
 329  Manhattan               =  55.30    2   7   62.69( 341)    0   0  |    0   0  |   55.13  329 |   55.92  325 |   54.92  332 |   56.47  317  METRO
 330  SE Louisiana            =  55.01    2   8   75.30( 101)    0   3  |    0   3  |   54.91  331 |   55.10  330 |   55.29  328 |   54.22  331  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 331  Lafayette               =  54.78    1   8   61.94( 344)    0   0  |    0   2  |   54.99  330 |   54.22  332 |   54.90  333 |   51.82  344  PATRIOT
 332  Houston Christian       =  54.65    0  10   76.41(  79)    0   0  |    0   1  |   54.55  332 |   54.52  331 |   55.34  327 |   52.19  342  SOUTHLAND
 333  Merrimack               =  53.65    0  10   70.41( 218)    0   0  |    0   0  |   53.42  333 |   53.48  334 |   54.96  331 |   54.69  329  METRO
 334  Evansville              =  53.61    1  11   68.26( 264)    0   2  |    0   2  |   53.40  334 |   53.77  333 |   54.20  334 |   54.96  328  MVC
 335  North Dakota            =  53.40    2   6   67.67( 277)    0   1  |    0   1  |   53.31  336 |   53.40  335 |   53.81  336 |   57.00  314  SUMMIT
 336  Cal Poly                =  53.21    1   6   75.37(  96)    0   2  |    0   2  |   53.34  335 |   53.17  337 |   52.73  337 |   55.39  326  BIG WEST
 337  Florida A&M             =  53.16    0   7   73.04( 154)    0   0  |    0   1  |   52.93  337 |   53.15  338 |   54.17  335 |   49.62  353  SWAC
 338  Queens University       =  52.92    2   7   64.50( 331)    0   1  |    0   2  |   52.88  338 |   53.22  336 |   52.57  338 |   54.35  330  ATLANTIC SUN
 339  Saint Peter's           =  52.56    1   8   74.63( 116)    0   0  |    0   1  |   52.51  339 |   52.75  339 |   52.42  339 |   52.03  343  METRO
 340  Long Beach State        =  52.30    0   9   77.21(  65)    0   0  |    0   1  |   52.30  340 |   52.33  340 |   52.24  340 |   53.49  338  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 341  West Florida            =  51.16    2   7   65.10( 319)    0   0  |    0   0  |   51.10  342 |   51.18  341 |   51.36  344 |   52.81  340  ATLANTIC SUN
 342  Le Moyne                =  51.12    2   8   71.74( 187)    0   2  |    0   3  |   51.23  341 |   50.47  343 |   51.88  341 |   51.61  346  NEC
 343  Alcorn State            =  50.77    0   5   83.04(  18)    0   1  |    0   2  |   50.59  345 |   50.65  342 |   51.78  342 |   55.74  324  SWAC
 344  Morgan State            =  50.62    0  11   84.32(  10)    0   3  |    0   4  |   50.68  343 |   50.26  344 |   51.01  346 |   49.30  354  MEAC
 345  Stonehill               =  50.52    1   8   70.14( 226)    0   1  |    0   1  |   50.66  344 |   49.85  347 |   51.12  345 |   53.72  335  NEC
 346  Gardner-Webb            =  49.96    0   9   65.30( 315)    0   0  |    0   2  |   49.86  346 |   49.97  346 |   50.41  348 |   47.99  357  BIG SOUTH
 347  Colgate                 =  49.93    2   6   62.32( 342)    0   0  |    0   0  |   49.73  347 |   50.03  345 |   50.65  347 |   55.90  323  PATRIOT
 348  Mount St. Mary's        =  49.70    2   9   73.97( 133)    0   2  |    0   3  |   49.40  348 |   49.48  348 |   51.38  343 |   59.10  303  METRO
 349  UNC Asheville           =  49.10    2   8   63.99( 333)    0   0  |    0   1  |   48.99  349 |   49.32  349 |   49.18  349 |   53.85  333  BIG SOUTH
 350  Central Connecticut     =  48.13    3   9   65.54( 311)    0   0  |    0   0  |   48.43  350 |   47.51  351 |   47.96  350 |   51.70  345  NEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 351  Presbyterian            =  47.23    0   8   69.07( 246)    0   0  |    0   0  |   47.34  351 |   47.31  352 |   46.60  354 |   40.91  362  BIG SOUTH
 352  Delaware State          =  47.02    1   9   72.40( 166)    0   0  |    0   0  |   46.61  353 |   47.97  350 |   46.98  353 |   52.50  341  MEAC
 353  South Carolina State    =  46.83    4   9   63.05( 340)    0   0  |    0   2  |   46.90  352 |   46.46  355 |   47.23  352 |   51.26  350  MEAC
 354  Texas Southern          =  46.62    0  12   84.26(  11)    0   3  |    0   3  |   46.30  354 |   46.92  353 |   47.46  351 |   50.51  352  SWAC
 355  North Carolina Central  =  46.30    0  11   76.80(  72)    0   1  |    0   3  |   46.05  355 |   46.70  354 |   46.60  355 |   51.37  348  MEAC
 356  Bellarmine              =  44.05    0   9   76.31(  80)    0   2  |    0   2  |   44.08  356 |   43.79  357 |   44.42  356 |   39.68  363  ATLANTIC SUN
 357  Charleston Southern     =  43.90    1  11   67.96( 271)    0   0  |    0   0  |   43.69  357 |   44.18  356 |   44.26  357 |   50.56  351  BIG SOUTH
 358  Chicago State           =  43.00    1  10   71.95( 177)    0   1  |    0   2  |   42.77  358 |   43.05  358 |   43.91  358 |   49.10  355  NEC
 359  Prairie View A&M        =  42.19    0   5   77.76(  62)    0   1  |    0   1  |   42.07  359 |   41.97  361 |   43.10  360 |   43.43  360  SWAC
 360  LSU New Orleans         =  42.02    0  11   70.40( 219)    0   0  |    0   1  |   41.35  361 |   42.85  359 |   43.37  359 |   43.93  359  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.59]                                               [  3.57]       [  3.58]       [  3.67]       [  2.88]
 361  Niagara                 =  41.71    1   9   65.24( 316)    0   1  |    0   1  |   41.42  360 |   42.00  360 |   42.42  361 |   45.07  358  METRO
 362  Wagner                  =  39.80    0   9   72.30( 170)    0   0  |    0   2  |   39.13  362 |   40.42  362 |   41.57  362 |   48.22  356  NEC
 363  Mississippi Valley Stat =  36.32    0  12   65.32( 314)    0   0  |    0   0  |   35.79  363 |   37.26  363 |   36.85  363 |   41.82  361  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.72     16   LSU
   2  BIG TEN                     96.56     18   Michigan
   3  ACC                         90.04     18   Notre Dame
   4  BIG 12                      88.51     16   TCU
   5  BIG EAST                    84.70     11   UConn
   6  PAC-12                      75.86      9   Gonzaga
   7  IVY                         75.12      8   Columbia
   8  A10                         74.84     14   Rhode Island
   9  AMERICAN                    74.18     13   Rice
  10  WCC                         71.81     10   Santa Clara
  11  BIG SKY                     70.86     11   Montana State
  12  SUN BELT                    70.80     14   James Madison
  13  MOUNTAIN WEST               69.89     10   UNLV
  14  MVC                         69.70     11   Illinois State
  15  MAC                         69.62     12   Miami (OH)
  16  SUMMIT                      69.46      8   South Dakota State
  17  CUSA                        69.14     10   Missouri State
  18  UAC                         68.78      9   Abilene Christian
  19  CAA                         68.05     13   Monmouth
  20  AM. EAST                    67.10      9   UMBC
  21  BIG WEST                    66.43     12   UC San Diego
  22  HORIZON                     65.92     12   Green Bay
  23  SOCON                       64.70      9   Chattanooga
  24  PATRIOT                     63.60     10   Army
  25  OVC                         61.91      9   Southern Indiana
  26  ATLANTIC SUN                60.69      8   Florida Gulf Coast
  27  SOUTHLAND                   60.17     12   East Texas A&M
  28  METRO                       59.68     13   Fairfield
  29  BIG SOUTH                   57.92      9   High Point
  30  MEAC                        54.92      8   Howard
  31  SWAC                        53.67     12   Southern
  32  NEC                         52.65      9   Fairleigh Dickinson
```
