# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-19. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 19 Saturday.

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
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
   1  Michigan                = 121.87   11   0   80.65(  36)    3   0  |    5   0  |  122.10    1 |  121.49    1 |  121.59    1 |  112.65    4  BIG TEN
   2  South Carolina          = 120.88   13   0   86.48(   5)    5   0  |    7   0  |  120.99    3 |  120.80    2 |  120.58    2 |  120.03    1  SEC
   3  LSU                     = 120.87   13   0   66.41( 295)    0   0  |    2   0  |  121.37    2 |  120.42    3 |  119.59    3 |  115.89    3  SEC
   4  Texas                   = 116.06   13   0   72.94( 149)    3   0  |    3   0  |  115.85    4 |  116.57    4 |  116.01    4 |  117.12    2  SEC
   5  UConn                   = 114.68    9   4  101.00(   1)    5   4  |    5   4  |  114.79    5 |  114.76    5 |  114.03    5 |  110.82    6  BIG EAST
   6  USC                     = 111.43   11   1   80.89(  35)    2   1  |    4   1  |  111.90    6 |  111.34    6 |  109.61    6 |  102.73   12  BIG TEN
   7  Notre Dame              = 108.12   11   0   80.12(  42)    2   0  |    3   0  |  108.37    7 |  108.13    7 |  107.01    7 |  107.15    7  ACC
   8  Duke                    = 106.64    7   3   86.84(   4)    1   2  |    2   3  |  106.74    8 |  106.65    8 |  106.15    9 |  103.47   10  ACC
   9  UCLA                    = 106.51   10   1   81.37(  28)    1   1  |    4   1  |  106.51    9 |  106.33    9 |  106.88    8 |  111.60    5  BIG TEN
  10  Kentucky                = 106.09   12   0   68.00( 270)    1   0  |    3   0  |  106.14   10 |  106.30   10 |  105.50   10 |  105.25    8  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
  11  Louisville              = 105.50   13   2   70.02( 216)    1   2  |    2   2  |  105.58   11 |  105.42   11 |  105.30   11 |  103.51    9  ACC
  12  Tennessee               = 104.41   12   3   73.46( 135)    1   2  |    1   3  |  104.66   13 |  103.94   15 |  104.20   12 |   96.91   26  SEC
  13  Oklahoma                = 104.33   11   2   71.64( 178)    1   1  |    3   2  |  104.40   14 |  104.55   12 |  103.62   13 |  101.24   15  SEC
  14  Illinois                = 104.32   11   0   67.89( 274)    0   0  |    1   0  |  104.67   12 |  104.12   14 |  103.16   15 |   96.99   24  BIG TEN
  15  Iowa                    = 103.81   11   1   78.74(  48)    2   1  |    4   1  |  103.92   15 |  103.79   16 |  103.38   14 |  103.45   11  BIG TEN
  16  Maryland                = 103.73   10   3   75.07( 100)    0   3  |    1   3  |  103.78   16 |  104.13   13 |  102.77   17 |   99.49   20  BIG TEN
  17  Vanderbilt              = 103.20   11   2   69.31( 236)    0   2  |    0   2  |  103.21   17 |  103.29   17 |  102.99   16 |   99.21   21  SEC
  18  TCU                     = 102.88   13   1   69.11( 245)    0   1  |    1   1  |  103.06   18 |  103.07   18 |  101.73   18 |  101.98   14  BIG 12
  19  Ohio State              = 102.19   10   2   74.80( 103)    0   2  |    1   2  |  102.37   19 |  102.24   19 |  101.29   19 |  100.70   18  BIG TEN
  20  Nebraska                = 101.00   10   1   64.53( 330)    0   1  |    0   1  |  101.23   20 |  101.07   20 |   99.85   21 |   96.28   27  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
  21  Washington              = 100.60   11   1   73.60( 131)    1   1  |    1   1  |  100.90   21 |   99.74   21 |  100.88   20 |   96.91   25  BIG TEN
  22  Baylor                  =  99.49   11   2   67.54( 282)    0   2  |    0   2  |   99.62   22 |   99.47   22 |   98.97   23 |   92.10   34  BIG 12
  23  Oklahoma State          =  99.21   10   4   75.23(  96)    0   3  |    1   3  |   99.21   23 |   99.21   23 |   99.19   22 |   90.08   42  BIG 12
  24  Michigan State          =  99.03   11   1   66.79( 292)    0   0  |    0   1  |   99.07   24 |   99.02   24 |   98.89   24 |   98.28   22  BIG TEN
  25  Minnesota               =  98.26   13   0   73.57( 132)    0   0  |    0   0  |   98.29   25 |   98.13   26 |   98.33   26 |  102.25   13  BIG TEN
  26  North Carolina          =  97.98   11   3   81.24(  34)    0   3  |    2   3  |   97.87   27 |   98.26   25 |   97.93   27 |   99.75   19  ACC
  27  West Virginia           =  97.94   11   1   77.26(  65)    0   1  |    0   1  |   97.84   28 |   97.84   28 |   98.57   25 |  101.00   17  BIG 12
  28  Virginia Tech           =  97.90   12   0   69.88( 218)    3   0  |    3   0  |   97.94   26 |   97.87   27 |   97.78   28 |  101.18   16  ACC
  29  Alabama                 =  96.17   12   2   60.16( 357)    0   0  |    0   1  |   96.03   29 |   96.19   29 |   96.70   30 |   90.20   40  SEC
  30  Ole Miss                =  95.99   10   1   65.38( 311)    0   1  |    1   1  |   96.01   30 |   95.46   30 |   96.88   29 |   97.84   23  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
  31  Mississippi State       =  95.09   11   1   70.91( 197)    0   1  |    2   1  |   95.16   31 |   95.30   31 |   94.40   32 |   94.24   31  SEC
  32  NC State                =  94.85    9   5   83.04(  20)    0   2  |    0   4  |   94.94   32 |   94.74   32 |   94.65   31 |   91.86   36  ACC
  33  Miami                   =  93.28   10   3   71.85( 175)    0   3  |    1   3  |   93.63   33 |   92.55   34 |   93.15   34 |   90.47   39  ACC
  34  Oregon                  =  92.89   10   4   78.08(  55)    0   1  |    1   2  |   92.86   34 |   92.60   33 |   93.56   33 |   89.95   43  BIG TEN
  35  Indiana                 =  92.12   11   2   71.26( 189)    0   0  |    0   1  |   92.32   35 |   92.26   35 |   91.01   36 |   86.77   50  BIG TEN
  36  Arizona State           =  91.94   14   0   69.29( 238)    0   0  |    0   0  |   91.98   36 |   91.95   36 |   91.73   35 |   94.36   29  BIG 12
  37  Butler                  =  91.04   13   0   68.09( 266)    0   0  |    0   0  |   91.34   37 |   91.13   37 |   89.59   41 |   88.04   44  BIG EAST
  38  California              =  90.84   12   0   71.26( 190)    0   0  |    0   0  |   91.00   38 |   90.90   38 |   90.07   38 |   93.95   32  ACC
  39  BYU                     =  90.42   12   2   70.71( 203)    0   0  |    0   0  |   90.54   39 |   90.21   41 |   90.29   37 |   86.32   52  BIG 12
  40  Clemson                 =  90.33   12   2   66.37( 296)    0   2  |    0   2  |   90.41   40 |   90.38   39 |   89.89   40 |   91.42   37  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
  41  St. John's              =  90.09   10   3   73.77( 124)    0   2  |    0   2  |   90.30   41 |   90.33   40 |   88.71   45 |   84.27   65  BIG EAST
  42  Columbia                =  90.06   11   3   83.49(  17)    0   3  |    0   3  |   90.03   42 |   90.16   42 |   90.04   39 |   94.29   30  IVY
  43  Wisconsin               =  89.43    9   4   67.52( 284)    0   1  |    0   2  |   89.54   43 |   89.50   44 |   88.84   44 |   80.59   90  BIG TEN
  44  Georgia                 =  89.03   10   3   69.51( 226)    0   0  |    0   2  |   89.00   44 |   89.04   45 |   89.15   43 |   87.57   45  SEC
  45  Colorado                =  88.99   12   0   70.28( 209)    0   0  |    2   0  |   88.97   45 |   88.94   46 |   89.15   42 |   95.91   28  BIG 12
  46  Virginia                =  88.95    9   4   73.18( 138)    0   1  |    0   2  |   88.81   46 |   89.98   43 |   87.64   50 |   84.59   61  ACC
  47  Princeton               =  88.62   11   3   81.86(  26)    0   1  |    0   1  |   88.64   47 |   88.58   47 |   88.62   46 |   91.15   38  IVY
  48  Iowa State              =  88.05   11   2   66.05( 304)    0   2  |    0   2  |   87.96   49 |   87.97   50 |   88.60   47 |   92.04   35  BIG 12
  49  Utah                    =  87.98    9   3   69.31( 235)    0   1  |    0   2  |   88.04   48 |   87.99   49 |   87.67   49 |   83.15   73  BIG 12
  50  Syracuse                =  87.89   11   1   69.10( 246)    1   0  |    2   0  |   87.92   50 |   87.82   51 |   87.87   48 |   93.43   33  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
  51  Rhode Island            =  87.87    7   5   77.17(  66)    0   0  |    0   4  |   87.90   51 |   88.02   48 |   87.44   54 |   83.08   75  A10
  52  Texas Tech              =  87.60    9   3   73.67( 127)    0   0  |    0   2  |   87.65   52 |   87.47   53 |   87.61   51 |   90.12   41  BIG 12
  53  Montana State           =  87.35    4   3   83.42(  18)    0   2  |    0   2  |   87.45   53 |   87.39   54 |   86.82   58 |   83.83   68  BIG SKY
  54  Fairfield               =  87.33    8   4   80.21(  41)    0   0  |    1   2  |   87.38   54 |   87.32   55 |   87.12   56 |   85.69   56  METRO
  55  Florida State           =  87.23   11   2   71.14( 194)    0   1  |    1   1  |   87.29   55 |   87.08   57 |   87.26   55 |   86.08   53  ACC
  56  Villanova               =  87.13    7   6   84.37(  12)    0   2  |    0   4  |   87.18   57 |   87.19   56 |   86.83   57 |   86.93   48  BIG EAST
  57  Florida                 =  87.00    8   4   74.03( 121)    0   0  |    0   2  |   86.74   59 |   87.82   52 |   86.58   59 |   84.54   62  SEC
  58  Harvard                 =  86.94    8   5   81.68(  27)    0   2  |    1   3  |   87.23   56 |   86.64   58 |   86.27   60 |   85.68   57  IVY
  59  Kansas State            =  86.74   11   3   72.61( 155)    0   1  |    0   2  |   86.91   58 |   85.94   61 |   87.48   52 |   86.96   47  BIG 12
  60  James Madison           =  86.39    8   5   74.06( 119)    0   0  |    0   2  |   86.51   60 |   85.55   65 |   87.47   53 |   82.39   79  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
  61  South Dakota State      =  86.35    5   5   87.05(   3)    0   3  |    0   3  |   86.38   61 |   86.50   59 |   85.92   61 |   85.37   58  SUMMIT
  62  Rutgers                 =  86.11   12   2   66.13( 302)    0   1  |    1   1  |   86.24   62 |   86.30   60 |   85.15   65 |   84.14   67  BIG TEN
  63  Kansas                  =  85.83    9   4   74.31( 109)    0   2  |    0   2  |   85.85   63 |   85.74   64 |   85.88   62 |   84.41   63  BIG 12
  64  Auburn                  =  85.78   10   2   74.26( 110)    0   0  |    1   1  |   85.85   64 |   85.89   62 |   85.26   64 |   87.29   46  SEC
  65  Green Bay               =  85.69    7   3   81.34(  32)    0   2  |    2   2  |   85.81   65 |   85.84   63 |   84.87   66 |   84.71   60  HORIZON
  66  Miami (OH)              =  85.41    8   2   73.09( 142)    0   1  |    0   1  |   85.58   66 |   85.37   66 |   84.74   67 |   84.71   59  MAC
  67  Richmond                =  85.11   10   2   70.54( 204)    0   0  |    1   1  |   85.03   67 |   84.99   67 |   85.68   63 |   86.81   49  A10
  68  Rice                    =  84.15   10   2   71.39( 186)    0   0  |    0   1  |   84.28   68 |   84.09   70 |   83.72   71 |   86.74   51  AMERICAN
  69  Louisiana Tech          =  84.11    9   3   69.24( 240)    0   0  |    0   2  |   84.14   69 |   84.15   69 |   83.88   69 |   83.12   74  SUN BELT
  70  Davidson                =  84.06    6   7   79.18(  47)    0   2  |    0   5  |   83.94   70 |   84.08   71 |   84.53   68 |   77.30  113  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
  71  South Florida           =  83.93    9   3   72.43( 162)    0   0  |    0   0  |   83.79   71 |   84.34   68 |   83.74   70 |   83.42   71  AMERICAN
  72  UNLV                    =  83.41    6   5   81.27(  33)    0   2  |    0   4  |   83.58   72 |   83.38   73 |   82.72   76 |   82.03   81  MOUNTAIN WEST
  73  Idaho                   =  83.19    9   1   68.10( 265)    0   0  |    0   0  |   83.09   75 |   83.73   72 |   82.61   77 |   83.21   72  BIG SKY
  74  Seton Hall              =  83.07    6   8   85.22(   9)    0   2  |    1   5  |   83.10   74 |   83.05   75 |   82.99   72 |   81.32   85  BIG EAST
  75  Illinois State          =  82.96    8   3   74.67( 105)    0   0  |    0   1  |   83.13   73 |   83.08   74 |   82.01   80 |   81.14   86  MVC
  76  Saint Joseph's          =  82.89    4   5   85.50(   7)    0   2  |    0   3  |   83.01   76 |   82.93   76 |   82.34   78 |   81.43   83  A10
  77  Arizona                 =  82.75   10   2   72.50( 159)    0   2  |    0   2  |   82.76   77 |   82.67   77 |   82.83   75 |   86.00   54  BIG 12
  78  Murray State            =  82.39    9   4   68.95( 250)    0   0  |    0   2  |   82.46   79 |   82.29   78 |   82.26   79 |   79.68   98  MVC
  79  Oregon State            =  82.33    7   4   78.07(  56)    0   1  |    2   1  |   82.22   80 |   82.27   79 |   82.87   74 |   82.57   77  PAC-12
  80  Gonzaga                 =  82.16    7   5   76.11(  87)    0   0  |    0   2  |   82.02   83 |   82.06   82 |   82.92   73 |   81.65   82  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
  81  Pennsylvania            =  82.09    8   3   73.76( 125)    0   1  |    0   2  |   82.17   81 |   82.26   80 |   81.41   83 |   83.49   70  IVY
  82  Abilene Christian       =  81.99    7   1   68.29( 263)    0   1  |    0   1  |   82.14   82 |   82.15   81 |   81.06   86 |   81.34   84  UAC
  83  Missouri                =  81.77   10   4   67.36( 287)    0   1  |    0   1  |   81.92   84 |   81.64   83 |   81.38   84 |   79.80   96  SEC
  84  Georgia Tech            =  81.63    6   7   81.35(  30)    0   1  |    1   6  |   81.71   85 |   81.62   84 |   81.33   85 |   78.97  100  ACC
  85  George Mason            =  81.50   10   4   75.90(  89)    0   1  |    0   2  |   81.51   86 |   81.43   86 |   81.62   81 |   84.33   64  A10
  86  Pittsburgh              =  81.43    9   2   60.54( 355)    0   0  |    0   0  |   82.54   78 |   80.29   92 |   78.82   99 |   72.32  154  ACC
  87  Portland                =  81.13    5   5   77.46(  62)    0   0  |    0   3  |   81.34   87 |   81.20   87 |   80.12   89 |   75.60  127  WCC
  88  Creighton               =  80.97    6   5   80.41(  37)    0   2  |    0   2  |   80.86   88 |   81.59   85 |   80.30   87 |   80.58   91  BIG EAST
  89  North Dakota State      =  80.89    3   6   81.36(  29)    0   0  |    0   1  |   80.79   89 |   80.79   89 |   81.49   82 |   77.55  109  SUMMIT
  90  Santa Clara             =  80.62    8   3   76.82(  75)    0   1  |    0   2  |   80.58   90 |   81.07   88 |   80.00   90 |   85.78   55  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
  91  Fresno State            =  80.37    9   1   67.63( 280)    0   0  |    0   1  |   80.45   92 |   80.28   93 |   80.22   88 |   81.08   87  PAC-12
  92  Temple                  =  80.31    8   2   78.03(  58)    0   0  |    0   1  |   80.49   91 |   80.43   90 |   79.27   97 |   84.24   66  AMERICAN
  93  Tulane                  =  79.99    9   1   61.16( 349)    0   0  |    0   1  |   80.15   93 |   80.37   91 |   78.58  101 |   80.24   93  AMERICAN
  94  Georgetown              =  79.75    7   7   73.07( 144)    0   0  |    0   3  |   79.94   95 |   79.39   94 |   79.59   93 |   73.89  139  BIG EAST
  95  Arkansas                =  79.74   10   1   66.72( 294)    0   0  |    0   0  |   80.15   94 |   78.91   98 |   79.53   94 |   82.44   78  SEC
  96  Missouri State          =  79.32    8   4   72.39( 165)    0   1  |    0   1  |   79.57   96 |   79.16   96 |   78.58  102 |   77.30  112  CUSA
  97  Stanford                =  78.94    6   7   83.03(  21)    0   1  |    0   4  |   78.68  102 |   79.33   95 |   79.34   95 |   83.76   69  ACC
  98  Northwestern            =  78.81    9   5   75.18(  97)    0   0  |    1   1  |   78.75  100 |   78.72  100 |   79.27   96 |   79.60   99  BIG TEN
  99  Cincinnati              =  78.81    9   4   72.04( 172)    0   1  |    0   1  |   78.77   99 |   78.45  104 |   79.69   92 |   80.13   94  BIG 12
 100  Marshall                =  78.81    8   3   73.04( 147)    0   2  |    0   2  |   78.84   97 |   78.84   99 |   78.62  100 |   82.83   76  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 101  Purdue                  =  78.65    8   3   66.23( 299)    0   1  |    0   1  |   78.50  104 |   78.35  106 |   79.85   91 |   82.05   80  BIG TEN
 102  Northern Colorado       =  78.59    5   4   79.78(  43)    0   2  |    0   3  |   78.57  103 |   78.69  101 |   78.51  104 |   77.95  104  BIG SKY
 103  Army                    =  78.55    7   3   75.31(  95)    0   0  |    0   1  |   78.74  101 |   78.67  102 |   77.52  111 |   78.93  101  PATRIOT
 104  Houston                 =  78.52    9   4   67.85( 277)    0   2  |    0   2  |   78.82   98 |   78.38  105 |   77.46  113 |   78.09  103  BIG 12
 105  Tulsa                   =  78.50    8   2   61.15( 350)    1   0  |    1   0  |   78.14  107 |   79.03   97 |   79.07   98 |   75.66  126  AMERICAN
 106  Marquette               =  78.47    6   7   76.66(  79)    0   2  |    0   4  |   78.44  105 |   78.57  103 |   78.40  105 |   76.27  120  BIG EAST
 107  Massachusetts           =  78.15    5   6   76.34(  85)    0   2  |    0   2  |   78.25  106 |   78.01  107 |   77.99  106 |   75.44  128  MAC
 108  Colorado State          =  77.98    8   4   65.36( 312)    0   0  |    0   2  |   77.93  109 |   77.80  109 |   78.57  103 |   76.81  114  PAC-12
 109  San Francisco           =  77.88    8   3   73.35( 137)    0   0  |    0   2  |   78.14  108 |   77.45  111 |   77.56  109 |   79.90   95  WCC
 110  Loyola Marymount        =  77.64    8   3   70.88( 198)    0   0  |    0   1  |   77.80  110 |   77.82  108 |   76.60  119 |   79.79   97  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 111  San Diego State         =  77.48    6   6   72.68( 154)    0   0  |    0   2  |   77.37  113 |   77.48  110 |   77.97  107 |   76.64  116  PAC-12
 112  Toledo                  =  77.43    6   4   74.38( 107)    0   2  |    0   2  |   77.49  111 |   77.45  112 |   77.14  114 |   76.46  117  MAC
 113  Middle Tennessee        =  77.37    8   4   76.58(  81)    0   1  |    0   1  |   77.37  112 |   77.29  114 |   77.52  110 |   80.74   89  CUSA
 114  Wake Forest             =  77.27    8   5   66.12( 303)    0   0  |    0   2  |   77.31  114 |   77.05  115 |   77.47  112 |   75.06  130  ACC
 115  Southern Indiana        =  77.06    2   7   85.31(   8)    0   2  |    0   3  |   77.29  115 |   76.67  121 |   76.85  117 |   72.16  158  OVC
 116  UC San Diego            =  77.02    6   2   69.79( 220)    0   1  |    0   1  |   76.88  119 |   77.43  113 |   76.85  116 |   78.53  102  BIG WEST
 117  Grand Canyon            =  76.99    8   3   72.54( 156)    0   0  |    1   0  |   77.17  116 |   76.91  116 |   76.37  123 |   80.46   92  MOUNTAIN WEST
 118  DePaul                  =  76.77   10   5   69.46( 229)    0   2  |    0   3  |   76.92  118 |   76.86  117 |   75.92  127 |   76.79  115  BIG EAST
 119  UIC                     =  76.68    9   3   70.43( 207)    0   1  |    0   2  |   76.69  120 |   76.76  120 |   76.48  120 |   77.47  110  MVC
 120  Ball State              =  76.67    4   7   80.31(  39)    0   3  |    0   3  |   76.55  121 |   76.41  123 |   77.64  108 |   76.32  118  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 121  Southern Miss           =  76.57    8   3   67.66( 279)    0   0  |    0   1  |   76.46  122 |   76.77  119 |   76.71  118 |   76.17  122  SUN BELT
 122  UC Santa Barbara        =  76.57    6   3   68.39( 260)    0   0  |    0   1  |   76.96  117 |   76.13  125 |   75.71  128 |   74.62  134  BIG WEST
 123  Belmont                 =  76.29    4   8   83.74(  15)    0   3  |    0   6  |   76.22  126 |   76.38  124 |   76.44  121 |   76.31  119  MVC
 124  Xavier                  =  76.25    6   5   74.34( 108)    0   0  |    0   1  |   76.38  123 |   76.81  118 |   74.62  136 |   74.38  136  BIG EAST
 125  California Baptist      =  76.16    8   4   72.46( 160)    0   0  |    0   1  |   76.22  127 |   76.60  122 |   75.09  131 |   77.81  107  BIG WEST
 126  North Texas             =  76.12    6   3   68.09( 267)    0   2  |    0   2  |   75.97  130 |   76.03  126 |   76.94  115 |   77.90  105  AMERICAN
 127  Texas State             =  76.01   12   0   59.12( 360)    0   0  |    0   0  |   76.28  124 |   75.91  127 |   75.06  132 |   77.43  111  PAC-12
 128  UC Irvine               =  75.87    6   5   68.35( 261)    0   1  |    0   1  |   76.02  129 |   75.38  132 |   76.16  124 |   72.80  149  BIG WEST
 129  Liberty                 =  75.81    3   6   79.54(  44)    0   0  |    0   1  |   76.17  128 |   75.31  133 |   75.21  130 |   72.27  155  CUSA
 130  Monmouth                =  75.77    7   3   69.11( 244)    0   1  |    0   1  |   76.23  125 |   75.70  129 |   73.90  143 |   75.02  131  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 131  UTSA                    =  75.65    4   6   78.62(  51)    0   2  |    0   2  |   75.62  134 |   75.57  130 |   75.97  126 |   74.65  133  AMERICAN
 132  Pepperdine              =  75.65    6   5   71.65( 177)    0   0  |    0   1  |   75.75  132 |   75.22  135 |   75.97  125 |   73.83  140  WCC
 133  Memphis                 =  75.59    8   3   75.42(  94)    0   1  |    1   2  |   75.73  133 |   75.89  128 |   74.46  139 |   80.83   88  AMERICAN
 134  Washington State        =  75.51    4   9   81.34(  31)    0   1  |    0   4  |   75.86  131 |   75.23  134 |   74.49  138 |   70.63  177  PAC-12
 135  Boston College          =  75.42    8   5   70.75( 202)    0   0  |    1   2  |   75.58  135 |   74.53  141 |   76.42  122 |   74.53  135  ACC
 136  SMU                     =  75.34    9   5   69.35( 233)    0   0  |    1   2  |   75.41  136 |   75.51  131 |   74.73  134 |   74.91  132  ACC
 137  UCF                     =  75.20   11   3   64.72( 326)    0   0  |    0   0  |   75.15  139 |   75.19  136 |   75.43  129 |   77.84  106  BIG 12
 138  George Washington       =  75.09    6   6   71.47( 184)    0   0  |    0   1  |   75.17  138 |   75.05  137 |   74.81  133 |   71.59  168  A10
 139  Florida Gulf Coast      =  75.03    5   6   77.69(  60)    0   2  |    0   3  |   75.34  137 |   74.83  139 |   74.08  142 |   73.41  143  ATLANTIC SUN
 140  Elon                    =  74.97    6   4   71.48( 183)    0   0  |    0   2  |   75.10  140 |   74.86  138 |   74.65  135 |   72.72  151  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 141  Eastern Washington      =  74.74    6   4   71.94( 174)    0   0  |    0   1  |   74.93  141 |   74.63  140 |   74.17  141 |   72.46  152  BIG SKY
 142  High Point              =  74.47    6   6   69.74( 221)    0   0  |    0   0  |   74.81  142 |   74.12  143 |   73.66  146 |   71.61  167  BIG SOUTH
 143  Jacksonville            =  74.47    2   5   82.60(  24)    0   0  |    0   3  |   74.53  143 |   74.46  142 |   74.22  140 |   72.00  161  ATLANTIC SUN
 144  Texas A&M               =  74.13    9   4   64.48( 332)    0   1  |    0   2  |   74.05  144 |   74.12  144 |   74.53  137 |   77.77  108  SEC
 145  Dayton                  =  74.02    6   4   71.95( 173)    0   0  |    0   1  |   74.04  145 |   74.08  145 |   73.84  144 |   74.06  138  A10
 146  Youngstown State        =  73.73    3   5   74.24( 113)    0   1  |    0   2  |   73.82  146 |   73.85  146 |   73.08  151 |   70.14  182  HORIZON
 147  Austin Peay             =  73.58    5   4   65.49( 310)    0   0  |    0   0  |   73.56  150 |   73.54  147 |   73.78  145 |   69.22  193  UAC
 148  St. Thomas              =  73.51    5   5   73.06( 146)    0   1  |    0   1  |   73.72  147 |   73.43  149 |   72.76  154 |   72.17  157  SUMMIT
 149  Stony Brook             =  73.48    7   2   69.44( 230)    0   0  |    0   1  |   73.65  148 |   73.53  148 |   72.64  155 |   75.15  129  CAA
 150  New Mexico State        =  73.45    8   4   67.86( 275)    0   0  |    0   0  |   73.52  151 |   73.42  150 |   73.21  150 |   69.80  187  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 151  Lehigh                  =  73.31    4   6   79.33(  46)    0   2  |    0   2  |   73.62  149 |   73.24  151 |   72.12  159 |   72.87  147  PATRIOT
 152  UMBC                    =  73.18    5   6   69.60( 223)    0   1  |    0   1  |   73.28  152 |   73.15  152 |   72.83  153 |   68.25  204  AM. EAST
 153  Coastal Carolina        =  73.02    5   5   70.06( 215)    0   0  |    0   2  |   73.10  153 |   73.07  153 |   72.57  157 |   70.92  174  SUN BELT
 154  Binghamton              =  72.97    7   5   75.44(  93)    0   0  |    0   0  |   72.98  154 |   72.97  154 |   72.91  152 |   76.12  123  AM. EAST
 155  Furman                  =  72.87    7   4   64.96( 319)    0   0  |    0   0  |   72.91  156 |   72.54  158 |   73.29  148 |   69.44  191  SOCON
 156  New Mexico              =  72.84    3   6   76.12(  86)    0   0  |    0   2  |   72.77  157 |   72.71  155 |   73.41  147 |   71.98  162  MOUNTAIN WEST
 157  Sacramento State        =  72.59    6   4   67.22( 290)    0   0  |    0   0  |   72.92  155 |   72.07  160 |   72.11  160 |   70.39  178  BIG WEST
 158  Central Arkansas        =  72.57    2   6   77.26(  64)    0   1  |    0   1  |   72.38  160 |   72.68  156 |   73.22  149 |   68.28  203  UAC
 159  Towson                  =  72.46    4   4   76.71(  77)    0   2  |    0   2  |   72.66  158 |   72.63  157 |   71.29  168 |   71.02  171  CAA
 160  Duquesne                =  72.31   10   2   65.21( 315)    0   1  |    0   1  |   72.48  159 |   71.79  164 |   72.59  156 |   76.07  124  A10


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 161  Ohio                    =  72.24    4   4   73.84( 123)    0   0  |    0   1  |   72.22  161 |   72.36  159 |   72.11  161 |   73.09  145  MAC
 162  Chattanooga             =  71.98    8   3   64.88( 320)    0   0  |    0   0  |   72.03  163 |   71.86  162 |   72.04  163 |   72.11  159  SOCON
 163  VCU                     =  71.95    6   5   66.17( 301)    0   1  |    0   2  |   72.21  162 |   71.81  163 |   71.09  172 |   68.38  201  A10
 164  Drexel                  =  71.81    5   5   72.40( 164)    0   0  |    0   1  |   71.80  164 |   71.90  161 |   71.70  167 |   71.85  164  CAA
 165  Howard                  =  71.49    4  10   75.55(  92)    0   0  |    0   1  |   71.52  165 |   71.62  166 |   71.07  174 |   67.53  214  MEAC
 166  Southern Utah           =  71.44    4   6   72.28( 166)    0   0  |    0   1  |   71.49  167 |   71.68  165 |   70.77  178 |   68.12  207  BIG SKY
 167  South Dakota            =  71.39    5   5   66.72( 293)    0   0  |    0   0  |   71.38  168 |   71.59  167 |   71.05  175 |   69.71  188  SUMMIT
 168  App State               =  71.36    5   6   75.18(  98)    0   0  |    0   1  |   71.50  166 |   71.47  168 |   70.54  182 |   72.23  156  SUN BELT
 169  Hawai'i                 =  71.24    2   7   80.21(  40)    0   0  |    0   3  |   71.11  171 |   71.11  170 |   72.04  162 |   72.06  160  MOUNTAIN WEST
 170  Sam Houston             =  71.16    4   3   76.74(  76)    0   0  |    0   1  |   71.05  173 |   71.05  172 |   71.84  165 |   75.85  125  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 171  Idaho State             =  71.06    6   5   70.42( 208)    0   0  |    0   1  |   71.13  170 |   71.12  169 |   70.66  180 |   71.96  163  BIG SKY
 172  UC Davis                =  71.06    4   7   72.71( 153)    0   0  |    0   0  |   71.26  169 |   71.06  171 |   70.18  183 |   69.02  194  MOUNTAIN WEST
 173  Vermont                 =  71.03    6   4   69.42( 231)    0   0  |    0   1  |   70.90  174 |   70.79  174 |   72.00  164 |   76.21  121  AM. EAST
 174  Radford                 =  71.00    5   5   76.36(  84)    0   1  |    0   2  |   71.07  172 |   71.04  173 |   70.62  181 |   73.35  144  BIG SOUTH
 175  Boise State             =  70.87    4   7   70.07( 214)    0   0  |    0   1  |   70.87  175 |   70.70  175 |   71.15  170 |   67.95  210  PAC-12
 176  Arkansas State          =  70.86    3   8   71.52( 181)    0   1  |    0   1  |   70.58  177 |   70.60  177 |   72.53  158 |   68.01  209  SUN BELT
 177  Holy Cross              =  70.72    5   5   74.26( 112)    0   0  |    0   0  |   70.73  176 |   70.64  176 |   70.79  177 |   72.44  153  PATRIOT
 178  Navy                    =  70.44    5   6   75.73(  90)    0   1  |    0   2  |   70.32  178 |   70.53  178 |   70.76  179 |   73.54  142  PATRIOT
 179  Eastern Kentucky        =  70.41    6   3   65.13( 316)    0   1  |    0   1  |   70.32  179 |   70.36  179 |   70.85  176 |   74.31  137  UAC
 180  Charlotte               =  70.38    4   6   71.49( 182)    0   0  |    0   0  |   70.23  180 |   70.28  180 |   71.17  169 |   69.64  190  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 181  La Salle                =  69.97    3   6   77.09(  68)    0   0  |    0   1  |   70.09  181 |   69.84  185 |   69.68  186 |   71.82  165  A10
 182  Charleston              =  69.97    4   4   71.46( 185)    0   1  |    0   2  |   69.81  185 |   69.74  187 |   71.09  173 |   73.67  141  CAA
 183  Providence              =  69.93    4   9   73.66( 129)    0   1  |    0   2  |   69.93  183 |   69.89  183 |   70.02  184 |   67.19  217  BIG EAST
 184  East Tennessee State    =  69.85    8   4   64.66( 327)    0   1  |    0   2  |   69.98  182 |   70.05  182 |   68.91  196 |   71.00  173  SOCON
 185  Southern Illinois       =  69.83    8   3   64.28( 336)    0   0  |    0   1  |   69.85  184 |   69.85  184 |   69.70  185 |   71.00  172  MVC
 186  Saint Louis             =  69.81    7   6   68.32( 262)    0   0  |    0   0  |   69.75  187 |   70.17  181 |   69.38  189 |   69.65  189  A10
 187  Penn State              =  69.80    1  11   83.98(  14)    0   3  |    0   4  |   69.60  188 |   69.56  190 |   71.13  171 |   68.21  205  BIG TEN
 188  Georgia Southern        =  69.80    3   7   65.33( 313)    0   0  |    0   0  |   69.49  189 |   69.44  191 |   71.77  166 |   66.03  231  SUN BELT
 189  Maine                   =  69.78    5   7   78.15(  54)    0   2  |    0   3  |   69.79  186 |   69.80  186 |   69.67  187 |   72.72  150  AM. EAST
 190  Bradley                 =  69.51    6   6   70.20( 210)    0   0  |    0   2  |   69.49  190 |   69.64  189 |   69.35  190 |   71.61  166  MVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 191  Air Force               =  69.35    4   7   70.11( 213)    0   0  |    0   0  |   69.40  191 |   69.44  192 |   69.02  193 |   66.63  226  MOUNTAIN WEST
 192  Utah Valley             =  69.33    5   5   72.53( 157)    0   0  |    0   2  |   69.25  192 |   69.70  188 |   69.00  194 |   70.68  176  BIG WEST
 193  Northern Iowa           =  69.26    1   9   83.68(  16)    0   2  |    0   3  |   69.25  193 |   69.23  194 |   69.33  191 |   68.48  199  MVC
 194  William & Mary          =  69.16    5   3   70.13( 212)    0   0  |    0   1  |   69.16  195 |   69.27  193 |   68.94  195 |   73.00  146  CAA
 195  Robert Morris           =  69.04    5   6   72.85( 151)    0   0  |    0   2  |   69.04  196 |   69.05  196 |   69.05  192 |   69.83  186  HORIZON
 196  San Diego               =  68.98    7   5   68.83( 251)    0   0  |    0   1  |   69.23  194 |   69.16  195 |   67.57  206 |   69.34  192  WCC
 197  Old Dominion            =  68.73    3   6   73.17( 139)    0   0  |    0   2  |   68.54  198 |   68.67  198 |   69.67  188 |   70.72  175  SUN BELT
 198  Bryant                  =  68.48    8   2   60.24( 356)    0   0  |    0   0  |   68.25  199 |   68.90  197 |   68.70  198 |   71.30  170  AM. EAST
 199  Fairleigh Dickinson     =  68.32    5   6   68.97( 248)    0   4  |    0   4  |   68.64  197 |   67.71  206 |   68.07  200 |   69.84  185  NEC
 200  Bowling Green           =  68.14    4   6   70.17( 211)    0   1  |    0   1  |   68.14  200 |   68.08  200 |   68.24  199 |   66.90  220  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 201  Western Kentucky        =  67.89    4   5   69.54( 225)    0   1  |    0   1  |   67.99  201 |   68.01  201 |   67.26  209 |   65.57  235  CUSA
 202  North Florida           =  67.84    5   5   73.45( 136)    0   0  |    0   0  |   67.95  202 |   68.17  199 |   66.73  216 |   68.34  202  ATLANTIC SUN
 203  Pacific                 =  67.83    4   7   73.49( 134)    0   1  |    0   1  |   67.90  204 |   67.80  203 |   67.59  205 |   68.73  196  WCC
 204  Montana                 =  67.80    3   5   80.32(  38)    0   0  |    0   2  |   67.93  203 |   67.81  202 |   67.24  210 |   68.19  206  BIG SKY
 205  Florida Atlantic        =  67.68    4   7   73.07( 145)    0   1  |    0   2  |   67.79  206 |   67.79  204 |   66.99  214 |   66.53  227  AMERICAN
 206  Iona                    =  67.65    6   5   67.40( 286)    0   1  |    0   1  |   67.72  207 |   67.78  205 |   67.12  213 |   66.77  225  METRO
 207  Florida International   =  67.42    4   5   64.81( 324)    0   0  |    0   1  |   67.23  208 |   67.17  208 |   68.72  197 |   65.28  239  CUSA
 208  UT Arlington            =  67.42    4   5   68.66( 253)    0   1  |    0   1  |   67.80  205 |   66.52  215 |   67.45  207 |   66.44  228  UAC
 209  Drake                   =  67.34    6   7   69.29( 237)    0   1  |    0   2  |   67.14  209 |   67.62  207 |   67.69  203 |   68.03  208  MVC
 210  Troy                    =  67.14    4   7   70.79( 200)    0   1  |    0   2  |   67.03  211 |   67.12  210 |   67.63  204 |   69.94  183  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 211  Eastern Michigan        =  67.04    2   9   75.58(  91)    0   2  |    0   3  |   67.03  210 |   66.97  211 |   67.19  212 |   63.60  259  MAC
 212  UNC Wilmington          =  66.82    5   2   61.22( 348)    0   0  |    0   0  |   66.97  212 |   67.12  209 |   65.63  228 |   64.34  250  CAA
 213  St. Bonaventure         =  66.73    7   3   65.06( 318)    0   0  |    0   0  |   66.69  213 |   66.71  212 |   66.97  215 |   70.38  179  A10
 214  Brown                   =  66.70    5   7   67.56( 281)    0   0  |    0   1  |   66.51  216 |   66.51  216 |   67.87  202 |   66.36  229  IVY
 215  Lamar                   =  66.67    3   7   71.21( 192)    0   0  |    0   0  |   66.47  217 |   66.49  217 |   67.88  201 |   64.32  251  SOUTHLAND
 216  East Texas A&M          =  66.52    3   7   74.08( 118)    0   1  |    0   1  |   66.65  214 |   66.65  213 |   65.67  227 |   63.37  262  SOUTHLAND
 217  Akron                   =  66.50    5   7   75.11(  99)    0   2  |    0   3  |   66.56  215 |   66.54  214 |   66.15  221 |   67.71  213  MAC
 218  Purdue Fort Wayne       =  66.43    5   6   65.96( 305)    0   0  |    0   0  |   66.26  218 |   66.35  220 |   67.34  208 |   66.85  222  HORIZON
 219  Delaware                =  66.25    3   7   74.09( 117)    0   0  |    0   3  |   66.24  219 |   66.39  219 |   66.04  223 |   62.21  276  CUSA
 220  Stephen F. Austin       =  66.15    3   5   72.25( 169)    0   0  |    0   0  |   66.10  220 |   65.70  225 |   67.20  211 |   68.66  197  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 221  Tarleton State          =  66.06    4   4   69.65( 222)    0   2  |    0   2  |   65.94  221 |   66.11  222 |   66.45  217 |   68.46  200  UAC
 222  Longwood                =  65.90    3   5   74.93( 102)    0   0  |    0   0  |   65.93  223 |   65.98  223 |   65.61  231 |   69.86  184  BIG SOUTH
 223  Southern                =  65.87    0  12   98.90(   2)    0   7  |    0   9  |   65.55  227 |   66.32  221 |   66.43  218 |   65.14  240  SWAC
 224  Siena                   =  65.86    7   5   64.11( 337)    0   0  |    0   1  |   65.88  224 |   65.96  224 |   65.62  230 |   66.89  221  METRO
 225  Kansas City             =  65.84    3   9   76.38(  83)    0   2  |    0   2  |   65.93  222 |   65.66  227 |   65.76  225 |   63.19  264  SUMMIT
 226  Wichita State           =  65.49    5   6   67.53( 283)    0   1  |    0   1  |   65.70  225 |   64.51  240 |   66.38  220 |   65.38  237  AMERICAN
 227  Western Michigan        =  65.42    3   5   70.77( 201)    0   0  |    0   1  |   65.63  226 |   64.90  231 |   65.51  233 |   64.77  246  MAC
 228  Western Illinois        =  65.36    5   5   67.85( 276)    0   2  |    0   2  |   64.78  235 |   66.43  218 |   65.90  224 |   71.55  169  OVC
 229  Seattle U               =  65.11    5   5   64.85( 322)    0   1  |    0   1  |   65.05  228 |   65.69  226 |   64.25  251 |   61.46  284  WCC
 230  Weber State             =  65.03    4   5   66.18( 300)    0   0  |    0   1  |   64.92  232 |   64.99  230 |   65.59  232 |   64.13  255  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 231  Oakland                 =  64.99    4   5   77.55(  61)    0   1  |    0   2  |   65.04  229 |   65.00  229 |   64.76  240 |   68.86  195  HORIZON
 232  McNeese                 =  64.95    3   8   71.54( 180)    0   1  |    0   1  |   64.74  236 |   64.67  237 |   66.39  219 |   66.79  223  SOUTHLAND
 233  Bucknell                =  64.95    3   8   68.97( 249)    0   0  |    0   1  |   64.85  233 |   64.89  232 |   65.49  234 |   59.70  299  PATRIOT
 234  Yale                    =  64.93    6   4   62.30( 343)    0   0  |    0   0  |   65.01  230 |   64.55  239 |   65.30  236 |   64.93  243  IVY
 235  Loyola Chicago          =  64.85    4   8   73.09( 141)    0   0  |    0   1  |   64.68  238 |   64.79  234 |   65.69  226 |   66.99  218  A10
 236  Detroit Mercy           =  64.82    6   6   65.56( 309)    0   2  |    0   2  |   64.92  231 |   65.05  228 |   63.98  253 |   63.74  258  HORIZON
 237  North Alabama           =  64.80    4   4   68.64( 255)    0   1  |    0   3  |   64.81  234 |   64.87  233 |   64.61  241 |   67.84  212  UAC
 238  NJIT                    =  64.80    9   3   61.02( 352)    0   0  |    0   0  |   64.71  237 |   64.64  238 |   65.46  235 |   70.35  180  AM. EAST
 239  UAB                     =  64.57    3   6   68.07( 268)    0   0  |    0   1  |   64.50  239 |   64.76  235 |   64.54  243 |   64.55  248  AMERICAN
 240  Cleveland State         =  64.47    5   6   65.22( 314)    0   0  |    0   0  |   64.27  243 |   64.76  236 |   64.77  239 |   65.65  234  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 241  Hofstra                 =  64.38    4   4   68.56( 257)    0   0  |    0   0  |   64.38  240 |   64.36  242 |   64.40  247 |   67.52  215  CAA
 242  New Hampshire           =  64.34    7   4   60.72( 354)    0   0  |    0   0  |   64.33  241 |   64.32  243 |   64.44  245 |   64.22  254  AM. EAST
 243  UL Monroe               =  64.32    2   8   71.76( 176)    0   0  |    0   2  |   63.88  247 |   64.40  241 |   66.05  222 |   63.48  261  SUN BELT
 244  UAlbany                 =  64.16    8   4   63.60( 340)    0   1  |    0   2  |   64.00  244 |   63.99  246 |   65.20  237 |   72.83  148  AM. EAST
 245  Milwaukee               =  64.13    3  10   73.74( 126)    0   1  |    0   2  |   64.28  242 |   64.28  244 |   63.21  261 |   61.83  279  HORIZON
 246  Nicholls                =  63.95    3   6   65.64( 307)    0   0  |    0   2  |   63.96  245 |   64.08  245 |   63.67  257 |   60.53  294  SOUTHLAND
 247  North Carolina A&T      =  63.90    3   6   72.14( 171)    0   1  |    0   1  |   63.89  246 |   63.98  247 |   63.74  256 |   64.76  247  CAA
 248  West Georgia            =  63.87    6   3   58.36( 362)    0   0  |    0   2  |   63.66  248 |   63.43  253 |   65.63  229 |   66.98  219  UAC
 249  Oral Roberts            =  63.77    1  10   82.86(  23)    0   3  |    0   4  |   63.58  249 |   63.83  249 |   64.49  244 |   61.27  289  SUMMIT
 250  Lindenwood              =  63.74    1  10   73.16( 140)    0   1  |    0   1  |   63.36  252 |   63.96  248 |   64.94  238 |   61.66  281  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 251  UT Rio Grande Valley    =  63.58    2  10   78.40(  52)    0   1  |    0   2  |   63.44  250 |   63.53  251 |   64.33  249 |   62.51  273  SOUTHLAND
 252  Tennessee Tech          =  63.52    5   6   64.44( 334)    0   0  |    0   1  |   63.31  254 |   63.52  252 |   64.40  246 |   64.79  245  SOCON
 253  Cal State Fullerton     =  63.46    4   5   67.24( 288)    0   0  |    0   0  |   63.22  256 |   63.39  254 |   64.59  242 |   65.99  232  BIG WEST
 254  Nevada                  =  63.43    2  10   71.08( 195)    0   0  |    0   0  |   63.36  253 |   63.28  255 |   64.01  252 |   61.14  290  MOUNTAIN WEST
 255  Louisiana               =  63.39    5   7   68.56( 256)    0   0  |    0   0  |   63.42  251 |   63.65  250 |   62.81  265 |   62.83  269  SUN BELT
 256  Wyoming                 =  63.32    3   7   77.00(  70)    0   0  |    0   1  |   63.12  258 |   63.23  256 |   64.32  250 |   67.86  211  MOUNTAIN WEST
 257  Incarnate Word          =  63.24    4   5   71.19( 193)    0   0  |    0   0  |   63.26  255 |   62.98  259 |   63.62  258 |   66.78  224  SOUTHLAND
 258  UTEP                    =  63.11    6   5   66.26( 298)    0   0  |    0   0  |   63.19  257 |   63.08  257 |   62.82  264 |   66.07  230  MOUNTAIN WEST
 259  Samford                 =  63.11    3   7   78.72(  49)    0   0  |    0   3  |   63.08  260 |   62.94  260 |   63.52  259 |   64.96  242  SOCON
 260  Sacred Heart            =  63.03    2   9   69.22( 241)    0   1  |    0   2  |   63.10  259 |   63.00  258 |   62.83  263 |   55.17  329  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 261  Kent State              =  62.87    1   8   73.09( 143)    0   1  |    0   2  |   62.60  261 |   62.93  261 |   63.90  254 |   64.03  256  MAC
 262  East Carolina           =  62.57    4   7   64.57( 328)    0   0  |    0   1  |   62.22  266 |   62.68  262 |   63.85  255 |   63.98  257  AMERICAN
 263  Dartmouth               =  62.48    5   6   64.72( 325)    0   0  |    0   1  |   62.54  262 |   62.60  263 |   61.98  273 |   61.65  282  IVY
 264  Fordham                 =  62.43    6   5   58.00( 363)    0   1  |    0   1  |   62.32  264 |   62.17  267 |   63.39  260 |   63.13  265  A10
 265  San José State          =  62.34    5   5   71.61( 179)    0   2  |    0   3  |   62.40  263 |   62.44  265 |   61.90  275 |   65.70  233  MOUNTAIN WEST
 266  Indiana State           =  62.22    6   7   66.31( 297)    0   0  |    0   1  |   62.27  265 |   62.59  264 |   61.37  280 |   62.97  267  MVC
 267  Central Michigan        =  62.16    2   8   83.12(  19)    0   3  |    0   4  |   61.83  272 |   61.70  274 |   64.39  248 |   70.33  181  MAC
 268  Cal State Northridge    =  62.15    3   4   70.45( 206)    0   0  |    0   0  |   62.11  267 |   62.10  269 |   62.41  268 |   64.89  244  BIG WEST
 269  Norfolk State           =  62.11    3   7   78.63(  50)    0   1  |    0   3  |   61.87  271 |   62.28  266 |   62.86  262 |   68.65  198  MEAC
 270  Utah State              =  61.91    2  11   76.88(  72)    0   2  |    0   4  |   61.77  274 |   62.11  268 |   62.12  271 |   59.85  297  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 271  IU Indianapolis         =  61.85    3   7   69.26( 239)    0   0  |    0   0  |   61.81  273 |   61.83  271 |   62.06  272 |   62.41  274  HORIZON
 272  Loyola Maryland         =  61.85    3   6   68.01( 269)    0   0  |    0   0  |   61.92  268 |   61.79  272 |   61.62  279 |   61.38  286  PATRIOT
 273  Stetson                 =  61.83    2   9   76.50(  82)    0   1  |    0   3  |   61.75  275 |   61.57  276 |   62.64  267 |   62.25  275  ATLANTIC SUN
 274  Mercyhurst              =  61.83    3   9   69.07( 247)    0   2  |    0   2  |   61.91  269 |   61.56  277 |   61.97  274 |   56.94  311  NEC
 275  Western Carolina        =  61.76    7   3   59.01( 361)    0   0  |    0   1  |   61.87  270 |   61.94  270 |   60.94  282 |   62.86  268  SOCON
 276  Canisius                =  61.46    5   7   69.31( 234)    0   1  |    0   2  |   61.65  276 |   61.50  278 |   60.60  284 |   61.90  278  METRO
 277  Little Rock             =  61.41    2   9   76.09(  88)    0   2  |    0   2  |   61.16  278 |   61.77  273 |   61.85  276 |   63.59  260  UAC
 278  Alabama A&M             =  61.34    2   6   85.81(   6)    0   2  |    0   4  |   61.12  279 |   61.13  281 |   62.65  266 |   65.13  241  SWAC
 279  Wofford                 =  61.26    4   6   72.28( 167)    0   1  |    0   2  |   61.06  280 |   61.18  280 |   62.23  269 |   65.54  236  SOCON
 280  Jacksonville State      =  61.25    1   7   69.39( 232)    0   0  |    0   0  |   60.87  281 |   61.62  275 |   62.20  270 |   60.87  292  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 281  Marist                  =  61.14    3   9   67.24( 289)    0   0  |    0   0  |   61.21  277 |   61.09  282 |   60.98  281 |   58.39  304  METRO
 282  Denver                  =  61.02    3   8   73.85( 122)    0   1  |    0   3  |   60.86  282 |   60.99  283 |   61.77  277 |   62.76  271  WCC
 283  Quinnipiac              =  60.49    2   8   68.20( 264)    0   0  |    0   1  |   60.25  283 |   60.36  284 |   61.74  278 |   63.24  263  METRO
 284  Bethune-Cookman         =  59.94    4   5   63.62( 339)    0   0  |    0   2  |   59.98  284 |   60.29  285 |   59.16  296 |   56.69  314  SWAC
 285  SIU Edwardsville        =  59.88    3   6   69.56( 224)    0   1  |    0   1  |   59.88  286 |   59.92  286 |   59.83  288 |   62.97  266  OVC
 286  Hampton                 =  59.84    1   7   69.92( 217)    0   0  |    0   0  |   59.35  291 |   61.48  279 |   58.93  299 |   55.38  326  CAA
 287  South Carolina Upstate  =  59.75    6   4   60.83( 353)    0   0  |    0   1  |   59.81  287 |   59.85  287 |   59.34  293 |   62.52  272  BIG SOUTH
 288  Northern Arizona        =  59.74    0   8   84.63(  11)    0   1  |    0   2  |   59.90  285 |   59.81  288 |   58.93  298 |   60.30  295  BIG SKY
 289  Southeast Missouri Stat =  59.70    3  10   76.83(  74)    0   2  |    0   2  |   59.75  288 |   59.01  298 |   60.75  283 |   64.32  252  OVC
 290  UNC Greensboro          =  59.59    3   5   63.15( 341)    0   0  |    0   2  |   59.46  289 |   59.59  290 |   60.16  286 |   59.81  298  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 291  Northeastern            =  59.33    3   6   63.65( 338)    0   0  |    0   0  |   59.37  290 |   59.69  289 |   58.52  305 |   58.02  308  CAA
 292  Cornell                 =  59.28    5   6   62.14( 344)    0   1  |    0   2  |   59.19  293 |   59.23  294 |   59.78  289 |   61.58  283  IVY
 293  Northwestern State      =  59.23    3   7   76.62(  80)    0   3  |    0   3  |   59.03  295 |   59.48  291 |   59.59  290 |   64.38  249  SOUTHLAND
 294  Jackson State           =  59.17    1   7   76.83(  73)    0   0  |    0   1  |   59.28  292 |   59.18  297 |   58.63  303 |   58.48  303  SWAC
 295  Mercer                  =  59.10    7   3   59.33( 359)    0   0  |    0   1  |   59.00  296 |   59.19  296 |   59.34  294 |   67.27  216  SOCON
 296  South Alabama           =  59.03    3   9   72.25( 168)    0   1  |    0   1  |   58.68  300 |   59.38  293 |   59.88  287 |   64.30  253  SUN BELT
 297  Eastern Illinois        =  59.02    2  12   78.16(  53)    0   1  |    0   2  |   59.19  294 |   58.86  301 |   58.61  304 |   58.11  306  OVC
 298  Morehead State          =  58.99    0  11   69.12( 243)    0   2  |    0   2  |   58.96  297 |   59.20  295 |   58.74  300 |   54.09  334  OVC
 299  Cal State Bakersfield   =  58.77    1   9   73.66( 128)    0   2  |    0   3  |   58.83  298 |   58.70  302 |   58.65  302 |   55.82  322  BIG WEST
 300  Winthrop                =  58.74    2   8   72.43( 161)    0   0  |    0   2  |   58.70  299 |   58.89  300 |   58.67  301 |   55.49  324  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 301  Georgia State           =  58.73    1  10   72.74( 152)    0   2  |    0   2  |   58.51  301 |   58.47  304 |   60.16  285 |   59.29  300  SUN BELT
 302  Lipscomb                =  58.58    1   9   74.59( 106)    0   1  |    0   2  |   58.42  302 |   58.53  303 |   59.34  292 |   56.32  316  ATLANTIC SUN
 303  Saint Mary's            =  58.45    1  10   72.51( 158)    0   0  |    0   0  |   58.28  305 |   58.33  305 |   59.40  291 |   61.37  287  WCC
 304  Buffalo                 =  58.43    4   7   67.92( 272)    0   0  |    0   1  |   58.40  303 |   59.01  299 |   57.47  311 |   61.73  280  MAC
 305  UC Riverside            =  58.37    0   8   73.55( 133)    0   0  |    0   0  |   58.27  306 |   58.14  308 |   59.21  295 |   58.04  307  BIG WEST
 306  Campbell                =  58.32    2  10   70.97( 196)    0   0  |    0   2  |   58.20  307 |   58.23  307 |   59.02  297 |   60.96  291  CAA
 307  Wright State            =  58.30    1   8   67.91( 273)    0   1  |    0   1  |   58.30  304 |   58.31  306 |   58.24  308 |   56.28  317  HORIZON
 308  Omaha                   =  58.27    5   8   69.85( 219)    0   1  |    0   1  |   58.17  308 |   59.47  292 |   56.43  320 |   61.44  285  SUMMIT
 309  Northern Kentucky       =  57.72    2  10   78.06(  57)    0   3  |    0   4  |   57.48  310 |   57.89  310 |   58.42  307 |   62.79  270  HORIZON
 310  Northern Illinois       =  57.61    3   9   65.13( 317)    0   0  |    0   0  |   57.61  309 |   57.92  309 |   57.01  315 |   58.19  305  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 311  Maryland Eastern Shore  =  57.38    1  10   82.36(  25)    0   0  |    0   4  |   57.04  314 |   57.54  311 |   58.52  306 |   62.04  277  MEAC
 312  Portland State          =  57.21    0  11   74.26( 111)    0   0  |    0   0  |   57.39  311 |   57.39  312 |   56.10  326 |   52.79  342  BIG SKY
 313  Valparaiso              =  57.08    1  10   70.86( 199)    0   1  |    0   2  |   57.11  312 |   57.25  313 |   56.63  318 |   51.28  349  MVC
 314  Long Island University  =  57.07    2   8   68.67( 252)    0   0  |    0   0  |   57.01  316 |   57.22  314 |   57.06  314 |   55.93  320  NEC
 315  Tennessee State         =  57.07    4   8   71.35( 187)    0   2  |    0   3  |   57.02  315 |   56.97  315 |   57.46  312 |   61.28  288  OVC
 316  UT Martin               =  56.96    3   8   76.89(  71)    0   0  |    0   3  |   56.82  318 |   56.89  317 |   57.66  310 |   65.31  238  OVC
 317  American University     =  56.79    1   8   69.12( 242)    0   0  |    0   1  |   56.79  319 |   56.77  319 |   56.82  316 |   53.51  338  PATRIOT
 318  Rider                   =  56.79    3   6   64.52( 331)    0   0  |    0   0  |   57.05  313 |   56.20  323 |   56.79  317 |   56.24  318  METRO
 319  Kennesaw State          =  56.71    2   7   67.80( 278)    0   0  |    0   1  |   56.33  322 |   56.90  316 |   57.99  309 |   60.21  296  CUSA
 320  Grambling               =  56.70    1  10   79.52(  45)    0   1  |    0   3  |   56.87  317 |   56.49  322 |   56.37  321 |   57.64  309  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 321  Coppin State            =  56.61    2  12   77.11(  67)    0   2  |    0   3  |   56.71  320 |   56.60  320 |   56.22  324 |   58.89  302  MEAC
 322  Arkansas-Pine Bluff     =  56.59    1   9   77.05(  69)    0   0  |    0   1  |   56.67  321 |   56.59  321 |   56.20  325 |   56.08  319  SWAC
 323  UMass Lowell            =  56.54    6   6   59.44( 358)    0   0  |    0   0  |   56.25  323 |   56.87  318 |   57.14  313 |   57.35  310  AM. EAST
 324  Boston University       =  55.81    2   9   62.12( 345)    0   0  |    0   0  |   55.69  325 |   55.74  325 |   56.47  319 |   53.62  337  PATRIOT
 325  Utah Tech               =  55.81    2   7   71.24( 191)    0   0  |    0   1  |   55.75  324 |   55.69  326 |   56.29  323 |   60.71  293  BIG SKY
 326  New Haven               =  55.59    2   8   64.82( 323)    0   1  |    0   1  |   55.64  326 |   55.68  327 |   55.18  331 |   51.53  348  NEC
 327  SE Louisiana            =  55.55    3   8   71.28( 188)    0   3  |    0   3  |   55.37  327 |   55.78  324 |   55.89  328 |   56.65  315  SOUTHLAND
 328  Houston Christian       =  55.46    1  10   74.79( 104)    0   0  |    0   2  |   55.32  328 |   55.31  329 |   56.31  322 |   55.19  328  SOUTHLAND
 329  Alabama State           =  55.27    1   7   68.64( 254)    0   0  |    0   1  |   55.16  329 |   55.21  330 |   55.90  327 |   55.80  323  SWAC
 330  Manhattan               =  55.13    3   7   61.03( 351)    0   0  |    0   0  |   55.00  331 |   55.54  328 |   54.91  332 |   56.91  312  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 331  Lafayette               =  54.86    1   8   61.95( 346)    0   0  |    0   2  |   55.03  330 |   54.28  331 |   55.21  330 |   51.71  346  PATRIOT
 332  Merrimack               =  53.78    0  10   70.48( 205)    0   0  |    0   0  |   53.51  332 |   53.54  333 |   55.36  329 |   54.69  330  METRO
 333  North Dakota            =  53.56    2   6   67.95( 271)    0   1  |    0   1  |   53.46  333 |   53.56  332 |   54.01  335 |   56.91  313  SUMMIT
 334  Evansville              =  53.28    1  12   68.40( 259)    0   2  |    0   2  |   53.06  335 |   53.39  334 |   54.02  334 |   54.48  331  MVC
 335  Florida A&M             =  53.25    0   7   73.00( 148)    0   0  |    0   1  |   53.04  336 |   53.19  336 |   54.26  333 |   49.49  353  SWAC
 336  Cal Poly                =  53.22    1   6   74.97( 101)    0   2  |    0   2  |   53.35  334 |   53.17  337 |   52.77  338 |   55.43  325  BIG WEST
 337  Queens University       =  52.99    2   7   64.40( 335)    0   1  |    0   2  |   52.93  337 |   53.27  335 |   52.72  339 |   54.32  333  ATLANTIC SUN
 338  Stonehill               =  52.61    1   9   72.86( 150)    0   2  |    0   2  |   52.70  338 |   51.89  341 |   53.57  336 |   53.69  336  NEC
 339  Texas A&M-Corpus Christ =  52.41    2   6   67.51( 285)    0   1  |    0   1  |   52.33  339 |   52.86  338 |   51.92  342 |   53.90  335  SOUTHLAND
 340  Saint Peter's           =  52.36    1   8   74.18( 115)    0   0  |    0   1  |   52.28  340 |   52.60  339 |   52.24  340 |   52.00  345  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 341  Le Moyne                =  52.05    2   9   74.23( 114)    0   2  |    0   4  |   52.11  341 |   51.47  342 |   52.87  337 |   51.69  347  NEC
 342  Long Beach State        =  51.98    0   9   76.67(  78)    0   0  |    0   1  |   51.95  342 |   52.03  340 |   52.03  341 |   53.37  339  BIG WEST
 343  West Florida            =  50.82    2   7   64.54( 329)    0   0  |    0   0  |   50.77  343 |   50.80  343 |   51.11  345 |   52.53  343  ATLANTIC SUN
 344  Morgan State            =  50.26    0  12   82.87(  22)    0   3  |    0   4  |   50.35  344 |   49.80  345 |   50.72  346 |   48.88  354  MEAC
 345  Colgate                 =  50.19    2   6   62.67( 342)    0   0  |    0   0  |   49.96  345 |   50.22  344 |   51.11  344 |   55.86  321  PATRIOT
 346  Mount St. Mary's        =  49.75    2   9   74.05( 120)    0   2  |    0   3  |   49.43  346 |   49.49  346 |   51.60  343 |   59.11  301  METRO
 347  UNC Asheville           =  48.84    2   9   65.93( 306)    0   0  |    0   1  |   48.76  347 |   48.94  348 |   49.04  348 |   54.41  332  BIG SOUTH
 348  North Carolina Central  =  48.44    1  12   73.65( 130)    0   1  |    0   3  |   47.99  349 |   49.08  347 |   49.18  347 |   52.85  340  MEAC
 349  Central Connecticut     =  48.30    3  10   64.88( 321)    0   0  |    0   0  |   48.59  348 |   47.72  351 |   48.13  350 |   51.24  350  NEC
 350  Gardner-Webb            =  47.97    0  10   64.45( 333)    0   0  |    0   2  |   47.83  350 |   48.23  349 |   48.06  352 |   47.34  357  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 351  Alcorn State            =  47.77    0   7   85.16(  10)    0   1  |    0   3  |   47.58  351 |   47.79  350 |   48.54  349 |   55.32  327  SWAC
 352  South Carolina State    =  47.57    5   9   61.61( 347)    0   0  |    0   2  |   47.57  352 |   47.30  352 |   48.10  351 |   52.79  341  MEAC
 353  Presbyterian            =  46.76    0   9   69.50( 227)    0   0  |    0   0  |   46.91  353 |   46.89  354 |   45.88  354 |   40.85  362  BIG SOUTH
 354  Texas Southern          =  46.54    0  12   84.05(  13)    0   3  |    0   3  |   46.15  354 |   46.92  353 |   47.52  353 |   50.79  352  SWAC
 355  Delaware State          =  45.58    1  10   74.10( 116)    0   0  |    0   1  |   45.25  356 |   46.46  355 |   45.40  356 |   52.41  344  MEAC
 356  Bellarmine              =  45.48    0  10   77.30(  63)    0   2  |    0   2  |   45.49  355 |   45.28  356 |   45.84  355 |   39.66  363  ATLANTIC SUN
 357  Charleston Southern     =  44.75    1  12   68.54( 258)    0   0  |    0   0  |   44.43  357 |   45.16  357 |   45.37  357 |   51.03  351  BIG SOUTH
 358  Chicago State           =  43.37    1  11   72.18( 170)    0   1  |    0   2  |   43.12  358 |   43.42  358 |   44.33  358 |   48.84  355  NEC
 359  Prairie View A&M        =  42.29    0   5   77.97(  59)    0   1  |    0   1  |   42.16  359 |   42.05  360 |   43.26  359 |   43.38  360  SWAC
 360  Niagara                 =  41.98    1   9   65.63( 308)    0   1  |    0   1  |   41.68  360 |   42.29  359 |   42.69  360 |   45.08  358  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.53]                                               [  3.51]       [  3.51]       [  3.65]       [  2.96]
 361  LSU New Orleans         =  41.27    0  12   69.47( 228)    0   0  |    0   1  |   40.65  361 |   42.00  361 |   42.57  361 |   43.59  359  SOUTHLAND
 362  Wagner                  =  39.91    0   9   72.42( 163)    0   0  |    0   2  |   39.18  362 |   40.47  362 |   41.98  362 |   48.20  356  NEC
 363  Mississippi Valley Stat =  38.18    0  13   67.10( 291)    0   0  |    0   0  |   37.54  363 |   39.13  363 |   39.15  363 |   41.92  361  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.53     16   South Carolina
   2  BIG TEN                     96.70     18   Michigan
   3  ACC                         89.97     18   Notre Dame
   4  BIG 12                      88.90     16   TCU
   5  BIG EAST                    84.38     11   UConn
   6  PAC-12                      76.07      9   Oregon State
   7  IVY                         75.14      8   Columbia
   8  A10                         74.90     14   Rhode Island
   9  AMERICAN                    74.23     13   Rice
  10  WCC                         71.43     10   Portland
  11  SUN BELT                    70.88     14   James Madison
  12  BIG SKY                     70.18     11   Montana State
  13  MAC                         70.04     12   Miami (OH)
  14  MVC                         69.71     11   Illinois State
  15  MOUNTAIN WEST               69.71     10   UNLV
  16  CUSA                        69.66     10   Missouri State
  17  SUMMIT                      69.20      8   South Dakota State
  18  UAC                         69.12      9   Abilene Christian
  19  CAA                         67.71     13   Monmouth
  20  AM. EAST                    67.25      9   UMBC
  21  BIG WEST                    66.29     12   UC San Diego
  22  HORIZON                     65.73     12   Green Bay
  23  SOCON                       64.78      9   Furman
  24  PATRIOT                     63.75     10   Army
  25  OVC                         61.98      9   Southern Indiana
  26  ATLANTIC SUN                60.88      8   Florida Gulf Coast
  27  SOUTHLAND                   59.91     12   Lamar
  28  METRO                       59.75     13   Fairfield
  29  BIG SOUTH                   57.58      9   High Point
  30  MEAC                        54.93      8   Howard
  31  SWAC                        53.58     12   Southern
  32  NEC                         53.23      9   Fairleigh Dickinson
```
