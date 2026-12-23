# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-22. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 22 Tuesday.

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
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
   1  South Carolina          = 122.29   15   0   92.15(   4)    8   0  |    9   0  |  122.34    1 |  122.22    1 |  122.20    1 |  121.58    1  SEC
   2  LSU                     = 121.32   14   0   68.74( 249)    2   0  |    3   0  |  121.71    2 |  121.09    2 |  120.08    2 |  117.76    3  SEC
   3  Michigan                = 120.40   12   0   77.91(  55)    3   0  |    5   0  |  120.76    3 |  120.08    3 |  119.45    3 |  112.68    4  BIG TEN
   4  Texas                   = 115.94   15   0   78.13(  54)    5   0  |    6   0  |  115.78    4 |  116.36    4 |  115.82    4 |  119.19    2  SEC
   5  UConn                   = 114.59    9   5  102.82(   1)    5   5  |    5   5  |  114.71    5 |  114.69    5 |  113.85    5 |  109.89    5  BIG EAST
   6  USC                     = 112.32   13   1   86.18(   7)    4   1  |    5   1  |  112.72    6 |  112.33    6 |  110.61    6 |  106.63    7  BIG TEN
   7  Duke                    = 107.35    7   5   94.29(   3)    1   4  |    3   5  |  107.45    7 |  107.45    7 |  106.77    8 |  101.82   14  ACC
   8  UCLA                    = 106.68   10   3   86.94(   5)    1   3  |    4   3  |  106.66    9 |  106.56    8 |  106.98    7 |  109.32    6  BIG TEN
   9  Notre Dame              = 106.35   11   2   85.07(   9)    2   2  |    3   2  |  106.71    8 |  106.40    9 |  104.75   12 |  104.99    9  ACC
  10  Louisville              = 105.86   14   2   71.78( 168)    1   2  |    3   2  |  105.92   10 |  105.78   11 |  105.75    9 |  104.06   10  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
  11  Tennessee               = 105.63   13   3   71.51( 176)    1   2  |    1   3  |  105.81   11 |  105.17   13 |  105.70   10 |   96.80   26  SEC
  12  Kentucky                = 105.55   13   0   70.07( 220)    1   0  |    4   0  |  105.61   12 |  105.79   10 |  104.80   11 |  105.75    8  SEC
  13  Oklahoma                = 104.92   12   2   70.37( 207)    2   1  |    4   1  |  104.91   13 |  105.23   12 |  104.40   13 |  101.59   15  SEC
  14  Illinois                = 104.60   13   0   66.19( 313)    0   0  |    1   0  |  104.90   14 |  104.42   14 |  103.66   15 |   97.21   25  BIG TEN
  15  Vanderbilt              = 103.94   12   2   67.15( 290)    0   2  |    0   2  |  103.92   15 |  103.98   16 |  103.94   14 |   98.66   22  SEC
  16  Maryland                = 103.71   10   3   75.24(  87)    0   3  |    1   3  |  103.74   16 |  104.23   15 |  102.58   17 |   99.46   20  BIG TEN
  17  Iowa                    = 103.44   12   1   77.11(  67)    2   1  |    4   1  |  103.61   17 |  103.46   17 |  102.70   16 |  103.57   11  BIG TEN
  18  Nebraska                = 102.39   11   1   66.99( 296)    0   1  |    1   1  |  102.51   18 |  102.63   18 |  101.45   18 |   97.97   23  BIG TEN
  19  TCU                     = 101.76   14   1   69.93( 223)    0   1  |    1   1  |  102.00   19 |  101.98   19 |  100.35   21 |  102.40   12  BIG 12
  20  Ohio State              = 101.38   11   2   75.16(  90)    0   2  |    1   2  |  101.56   20 |  101.52   20 |  100.38   20 |  100.71   18  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
  21  Washington              = 101.07   12   1   71.47( 180)    1   1  |    1   1  |  101.32   21 |  100.37   21 |  101.28   19 |   97.53   24  BIG TEN
  22  Oklahoma State          =  99.94   11   4   76.98(  68)    0   3  |    1   3  |   99.91   22 |   99.92   22 |  100.11   22 |   91.83   35  BIG 12
  23  Minnesota               =  99.61   14   0   71.96( 164)    0   0  |    0   0  |   99.57   24 |   99.47   23 |  100.05   23 |  102.17   13  BIG TEN
  24  Baylor                  =  99.42   12   2   69.62( 234)    0   2  |    0   2  |   99.57   23 |   99.45   24 |   98.69   25 |   93.16   32  BIG 12
  25  North Carolina          =  98.80   12   3   78.76(  48)    0   3  |    2   3  |   98.61   26 |   99.15   25 |   98.99   24 |   99.75   19  ACC
  26  Michigan State          =  98.60   12   1   68.00( 271)    0   0  |    0   1  |   98.66   25 |   98.59   26 |   98.37   26 |   98.73   21  BIG TEN
  27  Virginia Tech           =  98.34   14   0   70.15( 217)    2   0  |    3   0  |   98.35   27 |   98.35   27 |   98.26   27 |  101.39   16  ACC
  28  West Virginia           =  97.16   12   1   77.37(  64)    0   1  |    1   1  |   97.11   28 |   97.06   28 |   97.55   28 |  101.05   17  BIG 12
  29  NC State                =  95.31   10   5   81.23(  27)    0   3  |    0   4  |   95.37   30 |   95.23   31 |   95.22   31 |   91.75   36  ACC
  30  Mississippi State       =  95.31   12   1   72.50( 146)    0   1  |    2   1  |   95.34   31 |   95.46   29 |   94.91   32 |   94.79   29  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
  31  Miami                   =  95.22   12   3   70.07( 218)    0   3  |    1   3  |   95.44   29 |   94.51   32 |   95.57   29 |   91.19   38  ACC
  32  Alabama                 =  95.18   13   3   61.88( 347)    0   1  |    0   1  |   95.07   32 |   95.40   30 |   95.24   30 |   85.53   58  SEC
  33  Ole Miss                =  94.49   11   2   69.03( 241)    0   1  |    1   1  |   94.62   33 |   94.01   33 |   94.84   33 |   95.08   27  SEC
  34  Indiana                 =  93.47   12   2   72.28( 153)    0   0  |    0   1  |   93.60   34 |   93.59   34 |   92.66   35 |   88.06   46  BIG TEN
  35  Oregon                  =  92.35   10   5   78.98(  47)    0   1  |    1   2  |   92.35   35 |   92.09   35 |   92.83   34 |   87.88   48  BIG TEN
  36  Arizona State           =  92.02   15   0   70.54( 200)    0   0  |    1   0  |   92.05   36 |   92.04   36 |   91.83   36 |   94.89   28  BIG 12
  37  Wisconsin               =  91.37   10   4   66.41( 309)    0   1  |    0   2  |   91.44   38 |   91.22   39 |   91.31   37 |   80.62   89  BIG TEN
  38  St. John's              =  91.31   12   3   73.21( 132)    0   2  |    1   2  |   91.48   37 |   91.46   38 |   90.30   40 |   85.73   56  BIG EAST
  39  Butler                  =  91.23   15   0   67.84( 275)    0   0  |    0   0  |   91.42   39 |   91.47   37 |   89.96   43 |   89.34   42  BIG EAST
  40  BYU                     =  90.57   13   2   71.83( 167)    0   0  |    0   1  |   90.69   40 |   90.42   41 |   90.37   39 |   87.98   47  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
  41  Montana State           =  90.43    6   3   85.62(   8)    0   2  |    1   2  |   90.44   41 |   90.43   40 |   90.39   38 |   88.27   44  BIG SKY
  42  Clemson                 =  90.26   12   3   68.17( 265)    0   3  |    0   3  |   90.35   43 |   90.29   43 |   89.78   44 |   90.94   40  ACC
  43  California              =  90.24   13   1   72.36( 151)    0   1  |    0   1  |   90.41   42 |   90.37   42 |   89.26   46 |   92.37   34  ACC
  44  Columbia                =  90.10   11   3   83.85(  13)    0   3  |    2   3  |   90.05   44 |   90.21   44 |   90.08   42 |   94.10   30  IVY
  45  Fairfield               =  89.75   10   4   77.44(  63)    0   0  |    1   2  |   89.68   45 |   89.68   46 |   90.16   41 |   85.85   55  METRO
  46  Green Bay               =  89.40    9   3   80.82(  30)    0   2  |    2   2  |   89.47   46 |   89.22   47 |   89.45   45 |   86.65   53  HORIZON
  47  Rhode Island            =  88.78    8   5   74.67( 102)    0   0  |    0   4  |   88.79   47 |   88.85   48 |   88.56   48 |   83.40   73  A10
  48  Princeton               =  88.75   11   3   82.11(  23)    0   1  |    1   1  |   88.76   48 |   88.69   49 |   88.86   47 |   91.42   37  IVY
  49  Virginia                =  88.74   10   5   74.40( 109)    0   2  |    0   3  |   88.62   50 |   89.76   45 |   87.38   57 |   84.64   62  ACC
  50  Utah                    =  88.68    9   4   72.10( 159)    0   1  |    0   4  |   88.72   49 |   88.68   50 |   88.50   49 |   83.34   74  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
  51  Georgia                 =  88.46   11   3   68.00( 272)    0   0  |    0   1  |   88.46   51 |   88.46   51 |   88.46   50 |   87.20   51  SEC
  52  Colorado                =  87.92   12   1   71.68( 174)    0   0  |    1   0  |   87.95   52 |   87.87   53 |   87.86   53 |   93.63   31  BIG 12
  53  Iowa State              =  87.78   11   3   67.72( 279)    0   2  |    0   2  |   87.70   53 |   87.65   54 |   88.32   51 |   90.07   41  BIG 12
  54  Florida                 =  87.63   10   4   70.25( 213)    0   0  |    0   2  |   87.38   58 |   88.24   52 |   87.56   56 |   84.62   64  SEC
  55  Texas Tech              =  87.60   10   3   73.99( 120)    0   1  |    0   2  |   87.60   54 |   87.49   57 |   87.77   54 |   91.07   39  BIG 12
  56  Syracuse                =  87.57   11   1   68.48( 259)    1   0  |    2   0  |   87.59   55 |   87.51   56 |   87.56   55 |   93.14   33  ACC
  57  Rutgers                 =  87.46   13   2   64.85( 325)    0   1  |    1   1  |   87.55   56 |   87.57   55 |   86.89   58 |   84.65   61  BIG TEN
  58  Kansas State            =  87.40   12   3   74.05( 117)    0   1  |    0   2  |   87.52   57 |   86.64   60 |   88.31   52 |   88.60   43  BIG 12
  59  Villanova               =  86.93    8   6   83.41(  15)    0   2  |    1   4  |   87.00   59 |   86.92   58 |   86.69   60 |   87.65   49  BIG EAST
  60  South Dakota State      =  86.68    7   5   86.71(   6)    0   3  |    1   4  |   86.71   60 |   86.74   59 |   86.46   61 |   88.24   45  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
  61  Harvard                 =  86.19    9   5   80.56(  34)    0   1  |    0   3  |   86.56   61 |   85.77   61 |   85.33   64 |   86.06   54  IVY
  62  James Madison           =  85.79   10   5   72.35( 152)    0   0  |    0   2  |   85.88   62 |   85.01   66 |   86.84   59 |   82.82   79  SUN BELT
  63  Florida State           =  85.54   11   3   72.82( 137)    0   1  |    1   2  |   85.66   63 |   85.50   63 |   85.15   66 |   84.96   60  ACC
  64  Louisiana Tech          =  85.46   10   3   70.30( 212)    0   0  |    0   1  |   85.46   64 |   85.47   64 |   85.44   62 |   83.90   68  SUN BELT
  65  Kansas                  =  85.40    9   5   76.03(  77)    0   3  |    0   3  |   85.45   65 |   85.30   65 |   85.39   63 |   83.68   70  BIG 12
  66  South Florida           =  85.19   11   3   74.20( 113)    0   0  |    0   1  |   84.99   66 |   85.61   62 |   85.28   65 |   85.62   57  AMERICAN
  67  Seton Hall              =  84.65    7   8   83.87(  12)    0   2  |    1   6  |   84.55   67 |   84.66   67 |   85.06   67 |   81.45   85  BIG EAST
  68  Miami (OH)              =  83.98    8   3   75.29(  86)    0   1  |    0   2  |   84.20   68 |   84.01   68 |   82.98   74 |   83.76   69  MAC
  69  Richmond                =  83.88   12   2   69.91( 225)    0   0  |    1   1  |   83.84   70 |   83.88   69 |   84.07   68 |   87.63   50  A10
  70  Auburn                  =  83.44   10   4   75.94(  78)    0   0  |    1   0  |   83.53   73 |   83.88   70 |   82.23   77 |   83.67   71  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
  71  UNLV                    =  83.41    6   5   81.22(  28)    0   2  |    0   4  |   83.60   71 |   83.41   71 |   82.63   76 |   82.10   81  MOUNTAIN WEST
  72  Rice                    =  83.41   11   2   69.05( 240)    0   0  |    0   1  |   83.57   72 |   83.28   72 |   82.95   75 |   87.04   52  AMERICAN
  73  Oregon State            =  83.14    8   4   78.20(  53)    0   1  |    3   1  |   82.98   76 |   83.15   73 |   83.77   69 |   83.05   78  PAC-12
  74  Pittsburgh              =  83.08   10   2   61.22( 351)    0   0  |    0   0  |   83.93   69 |   82.36   83 |   80.80   90 |   73.99  141  ACC
  75  Arizona                 =  83.08   10   3   74.16( 115)    0   2  |    0   3  |   83.10   74 |   83.02   75 |   83.08   73 |   84.44   66  BIG 12
  76  Murray State            =  83.05   10   4   68.62( 254)    0   0  |    0   2  |   83.09   75 |   82.94   77 |   83.10   70 |   80.01   93  MVC
  77  Davidson                =  82.98    6   9   80.01(  39)    0   2  |    0   6  |   82.93   77 |   83.04   74 |   83.09   71 |   75.33  127  A10
  78  Saint Joseph's          =  82.67    6   5   82.68(  17)    0   2  |    1   3  |   82.81   78 |   82.70   78 |   82.01   78 |   82.56   80  A10
  79  Abilene Christian       =  82.44    8   1   68.76( 248)    0   1  |    0   1  |   82.64   79 |   82.45   80 |   81.54   84 |   82.07   82  UAC
  80  Creighton               =  82.39    7   6   81.49(  26)    0   2  |    0   3  |   82.25   84 |   82.96   76 |   81.88   80 |   81.27   86  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
  81  Gonzaga                 =  82.34    7   6   77.46(  62)    0   0  |    0   3  |   82.18   85 |   82.29   85 |   83.09   72 |   80.94   88  PAC-12
  82  Portland                =  82.34    7   5   74.85(  96)    0   0  |    0   4  |   82.49   80 |   82.36   82 |   81.63   82 |   77.39  108  WCC
  83  Illinois State          =  82.24    9   3   73.26( 131)    0   0  |    1   1  |   82.48   81 |   82.40   81 |   80.88   89 |   81.86   83  MVC
  84  Pennsylvania            =  82.18    9   3   73.48( 129)    0   2  |    0   2  |   82.26   83 |   82.34   84 |   81.57   83 |   84.25   67  IVY
  85  Missouri                =  82.17   11   4   67.56( 282)    0   1  |    0   1  |   82.27   82 |   82.08   86 |   81.92   79 |   79.88   94  SEC
  86  Idaho                   =  82.08   10   1   66.97( 297)    0   0  |    0   0  |   82.06   86 |   82.63   79 |   81.14   88 |   83.33   75  BIG SKY
  87  Georgia Tech            =  81.53    7   7   79.23(  45)    0   2  |    0   6  |   81.61   87 |   81.48   87 |   81.30   86 |   79.29   97  ACC
  88  George Mason            =  81.45   11   4   74.79(  99)    0   1  |    0   2  |   81.44   88 |   81.39   88 |   81.63   81 |   84.63   63  A10
  89  Temple                  =  81.10    9   3   79.72(  43)    0   0  |    0   2  |   81.23   89 |   81.15   89 |   80.43   92 |   85.01   59  AMERICAN
  90  North Dakota State      =  80.81    4   7   80.76(  31)    0   0  |    0   2  |   80.74   90 |   80.79   90 |   81.17   87 |   77.50  107  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
  91  Cincinnati              =  80.38    9   5   74.20( 112)    0   2  |    0   2  |   80.27   93 |   80.03   93 |   81.48   85 |   80.33   92  BIG 12
  92  Missouri State          =  80.22    9   5   72.40( 150)    0   1  |    0   1  |   80.36   92 |   80.10   92 |   79.83   95 |   76.93  113  CUSA
  93  Tulsa                   =  80.00    9   3   64.58( 327)    1   0  |    1   0  |   79.69   95 |   80.34   91 |   80.72   91 |   76.89  115  AMERICAN
  94  Arkansas                =  79.96   11   1   68.12( 269)    0   0  |    0   0  |   80.38   91 |   79.10   98 |   79.76   96 |   83.28   76  SEC
  95  Houston                 =  79.51    9   5   71.25( 188)    0   3  |    0   4  |   79.76   94 |   79.44   96 |   78.58   98 |   78.45   99  BIG 12
  96  Stanford                =  79.39    6   8   84.23(  10)    0   2  |    0   5  |   79.12   98 |   79.76   94 |   79.85   93 |   83.11   77  ACC
  97  Santa Clara             =  79.34    8   4   77.74(  59)    0   1  |    0   3  |   79.37   96 |   79.69   95 |   78.54   99 |   84.47   65  WCC
  98  Colorado State          =  79.13    9   4   66.36( 312)    0   0  |    0   2  |   78.91  100 |   79.24   97 |   79.83   94 |   77.91  102  PAC-12
  99  Georgetown              =  78.98    7   8   73.16( 133)    0   0  |    0   3  |   79.25   97 |   78.68  100 |   78.41  101 |   72.21  159  BIG EAST
 100  Fresno State            =  78.94   11   1   65.72( 319)    0   0  |    0   0  |   79.07   99 |   78.93   99 |   78.43  100 |   81.53   84  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 101  Toledo                  =  78.44    7   4   73.67( 126)    0   1  |    0   2  |   78.48  102 |   78.42  102 |   78.29  102 |   77.23  109  MAC
 102  Tulane                  =  78.26   10   2   60.90( 354)    0   0  |    0   1  |   78.49  101 |   78.63  101 |   76.58  116 |   77.97  101  AMERICAN
 103  Wake Forest             =  78.24    9   6   68.15( 267)    0   0  |    0   3  |   78.25  104 |   77.94  106 |   78.72   97 |   75.11  131  ACC
 104  Northern Colorado       =  78.20    6   5   79.30(  44)    0   2  |    0   3  |   78.19  105 |   78.32  104 |   78.01  105 |   78.33  100  BIG SKY
 105  Army                    =  78.16    7   3   74.70( 100)    0   1  |    0   1  |   78.34  103 |   78.35  103 |   77.06  110 |   78.99   98  PATRIOT
 106  Northwestern            =  77.96   10   5   73.72( 124)    0   0  |    1   1  |   78.00  106 |   77.78  107 |   78.12  103 |   79.74   95  BIG TEN
 107  Marshall                =  77.94   10   3   70.54( 201)    0   2  |    0   2  |   77.98  107 |   78.01  105 |   77.64  108 |   83.56   72  SUN BELT
 108  Southern Indiana        =  77.75    4   7   81.60(  24)    0   2  |    0   3  |   77.88  108 |   77.36  112 |   77.91  106 |   74.28  139  OVC
 109  Middle Tennessee        =  77.72    9   5   77.77(  58)    0   1  |    1   1  |   77.67  109 |   77.77  108 |   77.87  107 |   81.08   87  CUSA
 110  San Diego State         =  77.58    8   6   71.72( 171)    0   0  |    0   1  |   77.47  111 |   77.58  111 |   78.07  104 |   77.10  110  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 111  Marquette               =  77.43    7   8   76.51(  71)    0   2  |    0   5  |   77.45  112 |   77.59  110 |   77.04  111 |   75.78  122  BIG EAST
 112  San Francisco           =  77.35    9   3   72.63( 141)    0   0  |    0   1  |   77.60  110 |   77.04  113 |   76.89  113 |   79.69   96  WCC
 113  Xavier                  =  77.26    7   5   75.09(  91)    0   0  |    0   1  |   77.37  113 |   77.64  109 |   76.06  118 |   75.60  124  BIG EAST
 114  Massachusetts           =  77.06    7   6   73.55( 128)    0   2  |    0   2  |   77.16  114 |   76.97  114 |   76.77  114 |   76.72  117  MAC
 115  UTSA                    =  76.59    5   6   78.67(  49)    0   2  |    0   2  |   76.54  117 |   76.50  115 |   77.00  112 |   76.36  119  AMERICAN
 116  Texas State             =  76.56   14   0   60.78( 355)    0   0  |    0   0  |   76.82  115 |   76.45  116 |   75.65  123 |   80.43   90  PAC-12
 117  Ball State              =  76.30    4   8   80.89(  29)    0   3  |    0   3  |   76.18  122 |   76.08  120 |   77.17  109 |   75.53  126  MAC
 118  Loyola Marymount        =  76.29    9   4   70.42( 205)    0   0  |    0   1  |   76.52  118 |   76.44  117 |   75.06  129 |   77.08  111  WCC
 119  Liberty                 =  76.28    4   7   79.82(  42)    0   0  |    0   1  |   76.62  116 |   75.78  123 |   75.73  121 |   73.16  151  CUSA
 120  Purdue                  =  76.22    8   5   67.53( 284)    0   1  |    0   1  |   76.19  121 |   76.08  121 |   76.63  115 |   76.81  116  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 121  UIC                     =  76.15   11   3   67.96( 273)    0   1  |    0   1  |   76.21  120 |   76.26  119 |   75.70  122 |   77.64  104  MVC
 122  California Baptist      =  75.94    8   4   72.18( 156)    0   0  |    0   1  |   76.03  124 |   76.34  118 |   74.81  131 |   77.63  105  BIG WEST
 123  Monmouth                =  75.89    8   3   67.85( 274)    0   1  |    0   1  |   76.32  119 |   75.86  122 |   74.08  143 |   75.33  128  CAA
 124  George Washington       =  75.72    7   6   70.81( 195)    0   0  |    0   1  |   75.77  127 |   75.68  126 |   75.56  124 |   72.46  158  A10
 125  UC Irvine               =  75.68    6   5   68.15( 266)    0   1  |    0   1  |   75.84  125 |   75.20  133 |   75.91  120 |   73.02  152  BIG WEST
 126  Belmont                 =  75.66    4   9   82.25(  21)    0   3  |    0   5  |   75.65  129 |   75.75  125 |   75.54  125 |   74.64  135  MVC
 127  North Texas             =  75.66    6   4   70.54( 202)    0   2  |    0   2  |   75.53  133 |   75.62  128 |   76.29  117 |   76.92  114  AMERICAN
 128  UC Santa Barbara        =  75.58    6   4   68.32( 262)    0   0  |    0   1  |   76.04  123 |   75.06  137 |   74.60  134 |   72.98  153  BIG WEST
 129  DePaul                  =  75.57   10   6   70.53( 203)    0   1  |    0   3  |   75.78  126 |   75.75  124 |   74.36  138 |   75.58  125  BIG EAST
 130  Pepperdine              =  75.53    7   5   71.43( 181)    0   0  |    0   1  |   75.64  130 |   75.08  135 |   75.91  119 |   74.56  136  WCC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 131  Grand Canyon            =  75.41    8   4   71.09( 189)    0   0  |    1   0  |   75.68  128 |   75.26  131 |   74.51  136 |   77.55  106  MOUNTAIN WEST
 132  Dayton                  =  75.41    8   4   70.44( 204)    0   0  |    0   1  |   75.39  135 |   75.39  130 |   75.51  126 |   75.73  123  A10
 133  Memphis                 =  75.31    8   3   75.19(  88)    0   1  |    1   2  |   75.46  134 |   75.67  127 |   74.02  145 |   80.37   91  AMERICAN
 134  Washington State        =  75.31    5  10   80.13(  38)    0   1  |    0   4  |   75.64  131 |   75.08  136 |   74.31  139 |   71.30  168  PAC-12
 135  Eastern Washington      =  75.26    7   4   70.90( 193)    0   0  |    0   1  |   75.39  136 |   75.23  132 |   74.74  132 |   73.45  146  BIG SKY
 136  Florida Gulf Coast      =  75.18    6   7   77.55(  61)    0   2  |    0   3  |   75.53  132 |   74.87  139 |   74.21  142 |   73.86  143  ATLANTIC SUN
 137  Lehigh                  =  75.13    5   6   77.83(  56)    0   2  |    0   3  |   75.30  137 |   75.15  134 |   74.38  137 |   73.48  145  PATRIOT
 138  UC San Diego            =  75.10    6   4   70.54( 199)    0   1  |    0   1  |   75.08  138 |   75.44  129 |   74.52  135 |   75.20  130  BIG WEST
 139  UCF                     =  75.00   11   4   65.46( 322)    0   0  |    0   1  |   74.92  139 |   74.96  138 |   75.40  127 |   77.04  112  BIG 12
 140  Southern Miss           =  74.83    8   5   68.81( 246)    0   0  |    0   1  |   74.87  140 |   74.85  140 |   74.61  133 |   73.36  149  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 141  Texas A&M               =  74.79   10   4   63.54( 334)    0   1  |    0   2  |   74.67  143 |   74.76  142 |   75.38  128 |   77.86  103  SEC
 142  Stony Brook             =  74.72    7   3   72.17( 157)    0   0  |    0   2  |   74.83  141 |   74.83  141 |   74.06  144 |   75.20  129  CAA
 143  SMU                     =  74.60    9   6   69.75( 229)    0   0  |    1   0  |   74.73  142 |   74.75  143 |   73.76  146 |   73.40  148  ACC
 144  Jacksonville            =  74.51    2   5   82.51(  18)    0   0  |    0   2  |   74.57  145 |   74.52  144 |   74.22  141 |   72.03  160  ATLANTIC SUN
 145  High Point              =  74.25    6   6   69.35( 239)    0   0  |    0   0  |   74.60  144 |   73.94  145 |   73.31  147 |   71.19  169  BIG SOUTH
 146  Boston College          =  74.21    8   6   72.49( 147)    0   0  |    1   3  |   74.47  146 |   73.29  148 |   74.83  130 |   74.31  137  ACC
 147  Chattanooga             =  73.66    9   3   66.37( 311)    0   0  |    1   0  |   73.72  147 |   73.23  149 |   74.24  140 |   74.69  134  SOCON
 148  New Mexico State        =  73.62    9   4   67.78( 277)    0   0  |    0   0  |   73.70  148 |   73.59  147 |   73.30  148 |   71.14  171  CUSA
 149  Youngstown State        =  73.50    4   6   74.26( 111)    0   1  |    0   2  |   73.58  149 |   73.64  146 |   72.87  154 |   70.88  173  HORIZON
 150  Elon                    =  73.30    6   5   69.67( 230)    0   1  |    0   2  |   73.53  150 |   73.09  152 |   72.65  156 |   70.32  181  CAA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 151  Binghamton              =  73.11    7   6   76.23(  74)    0   0  |    0   1  |   73.10  151 |   73.14  150 |   73.07  151 |   75.98  121  AM. EAST
 152  Ohio                    =  73.07    5   4   74.53( 106)    0   0  |    0   0  |   73.01  152 |   73.13  151 |   73.19  149 |   74.29  138  MAC
 153  Towson                  =  72.72    6   4   72.46( 148)    0   2  |    0   2  |   72.87  154 |   72.89  153 |   71.73  166 |   72.65  156  CAA
 154  Sacramento State        =  72.60    6   4   67.27( 287)    0   0  |    0   0  |   72.93  153 |   72.12  158 |   72.10  161 |   70.58  177  BIG WEST
 155  UMBC                    =  72.53    6   6   68.08( 270)    0   1  |    0   1  |   72.67  155 |   72.53  156 |   71.96  163 |   68.70  198  AM. EAST
 156  Coastal Carolina        =  72.45    6   6   71.99( 162)    0   0  |    0   3  |   72.55  156 |   72.56  154 |   71.83  164 |   71.62  163  SUN BELT
 157  Central Arkansas        =  72.41    3   6   74.46( 107)    0   1  |    0   1  |   72.18  158 |   72.55  155 |   73.11  150 |   68.70  197  UAC
 158  Sam Houston             =  72.15    5   3   74.68( 101)    0   0  |    0   1  |   72.04  160 |   71.94  160 |   73.02  152 |   76.41  118  CUSA
 159  Drexel                  =  72.11    6   5   70.82( 194)    0   0  |    0   1  |   72.03  162 |   72.35  157 |   71.98  162 |   72.53  157  CAA
 160  Furman                  =  72.05    7   5   66.39( 310)    0   0  |    0   0  |   72.17  159 |   71.63  168 |   72.29  159 |   68.46  201  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 161  New Mexico              =  72.03    3   7   76.11(  76)    0   0  |    0   1  |   71.99  164 |   71.95  159 |   72.31  158 |   70.72  176  MOUNTAIN WEST
 162  VCU                     =  72.03    7   5   66.84( 301)    0   1  |    0   2  |   72.26  157 |   71.92  161 |   71.24  171 |   69.82  187  A10
 163  Hawai'i                 =  71.94    2   9   80.16(  37)    0   0  |    0   3  |   71.79  166 |   71.75  164 |   72.95  153 |   70.25  182  MOUNTAIN WEST
 164  UC Davis                =  71.87    4   8   74.19( 114)    0   0  |    0   0  |   72.04  161 |   71.85  163 |   71.17  172 |   69.41  191  MOUNTAIN WEST
 165  Howard                  =  71.78    4  11   75.88(  79)    0   0  |    0   1  |   71.81  165 |   71.86  162 |   71.49  168 |   67.08  220  MEAC
 166  La Salle                =  71.70    5   6   76.17(  75)    0   0  |    0   1  |   71.70  168 |   71.65  167 |   71.80  165 |   74.79  133  A10
 167  Austin Peay             =  71.69    5   6   69.50( 235)    0   0  |    0   0  |   71.75  167 |   71.68  165 |   71.44  170 |   68.41  203  UAC
 168  St. Thomas              =  71.68    5   6   74.42( 108)    0   1  |    0   2  |   72.01  163 |   71.51  169 |   70.54  178 |   71.54  165  SUMMIT
 169  Northern Iowa           =  71.57    3   9   80.60(  33)    0   2  |    0   3  |   71.49  170 |   71.34  170 |   72.35  157 |   70.03  184  MVC
 170  South Dakota            =  71.48    5   6   67.59( 281)    0   0  |    0   0  |   71.49  169 |   71.66  166 |   71.13  173 |   68.63  200  SUMMIT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 171  Vermont                 =  71.16    7   4   68.69( 251)    0   0  |    0   2  |   71.05  176 |   70.92  175 |   72.13  160 |   76.27  120  AM. EAST
 172  Boise State             =  71.16    6   7   66.90( 300)    0   0  |    0   1  |   71.12  174 |   70.96  173 |   71.65  167 |   68.33  205  PAC-12
 173  William & Mary          =  71.13    6   3   68.70( 250)    0   0  |    0   1  |   71.13  173 |   70.96  174 |   71.45  169 |   73.94  142  CAA
 174  Arkansas State          =  71.09    4   9   71.85( 166)    0   1  |    0   1  |   70.83  178 |   70.79  176 |   72.80  155 |   68.01  211  SUN BELT
 175  Southern Utah           =  71.05    4   7   74.05( 118)    0   0  |    0   2  |   71.14  172 |   71.25  171 |   70.28  183 |   68.42  202  BIG SKY
 176  Idaho State             =  71.04    6   6   70.96( 191)    0   0  |    0   1  |   71.12  175 |   71.05  172 |   70.69  176 |   71.10  172  BIG SKY
 177  Duquesne                =  70.88   10   3   66.63( 304)    0   1  |    0   1  |   71.15  171 |   70.39  178 |   70.62  177 |   75.04  132  A10
 178  Holy Cross              =  70.81    5   7   75.04(  92)    0   0  |    0   1  |   70.84  177 |   70.71  177 |   70.87  174 |   70.83  174  PATRIOT
 179  Southern Illinois       =  70.30    9   4   65.80( 317)    0   0  |    0   1  |   70.26  179 |   70.36  179 |   70.37  182 |   71.17  170  MVC
 180  Radford                 =  70.05    5   6   78.50(  50)    0   1  |    0   3  |   70.16  181 |   70.06  183 |   69.52  188 |   73.44  147  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 181  Providence              =  70.02    4  10   74.59( 104)    0   1  |    0   3  |   69.99  183 |   69.96  184 |   70.24  184 |   66.70  222  BIG EAST
 182  App State               =  69.99    5   7   75.49(  84)    0   0  |    0   1  |   70.19  180 |   70.08  182 |   68.97  195 |   71.45  167  SUN BELT
 183  East Tennessee State    =  69.97    9   4   64.38( 329)    0   1  |    0   2  |   70.08  182 |   70.09  181 |   69.28  191 |   71.97  161  SOCON
 184  Saint Louis             =  69.92    7   8   70.32( 211)    0   0  |    0   0  |   69.85  184 |   70.23  180 |   69.63  187 |   68.69  199  A10
 185  Charleston              =  69.82    4   5   72.73( 139)    0   1  |    0   2  |   69.68  187 |   69.59  190 |   70.86  175 |   73.20  150  CAA
 186  Charlotte               =  69.79    4   7   71.78( 169)    0   0  |    0   0  |   69.68  186 |   69.72  187 |   70.40  180 |   68.72  196  AMERICAN
 187  Bradley                 =  69.78    7   7   72.61( 142)    0   0  |    0   2  |   69.77  185 |   69.87  185 |   69.67  186 |   72.97  154  MVC
 188  Eastern Kentucky        =  69.65    8   3   62.63( 341)    0   1  |    0   1  |   69.53  189 |   69.65  188 |   70.13  185 |   74.22  140  UAC
 189  Florida Atlantic        =  69.55    6   7   70.07( 219)    0   1  |    0   2  |   69.57  188 |   69.63  189 |   69.35  190 |   67.92  213  AMERICAN
 190  Navy                    =  69.46    5   7   77.77(  57)    0   1  |    0   3  |   69.40  190 |   69.57  191 |   69.52  189 |   73.57  144  PATRIOT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 191  Utah Valley             =  69.38    5   5   72.52( 145)    0   0  |    0   2  |   69.30  191 |   69.74  186 |   69.05  193 |   70.80  175  BIG WEST
 192  Penn State              =  69.21    2  11   82.45(  19)    0   2  |    0   4  |   69.03  193 |   68.99  193 |   70.38  181 |   69.09  192  BIG TEN
 193  Maine                   =  68.97    5   8   78.26(  51)    0   1  |    0   5  |   69.00  194 |   69.00  192 |   68.83  199 |   71.48  166  AM. EAST
 194  Iona                    =  68.90    8   5   67.05( 294)    0   1  |    0   1  |   68.89  195 |   68.94  194 |   68.85  197 |   68.86  194  METRO
 195  Fairleigh Dickinson     =  68.88    6   7   69.63( 233)    0   4  |    0   4  |   69.14  192 |   68.34  202 |   68.83  198 |   70.14  183  NEC
 196  Air Force               =  68.79    4   8   69.76( 228)    0   0  |    0   0  |   68.83  197 |   68.88  195 |   68.46  201 |   66.03  228  MOUNTAIN WEST
 197  Bowling Green           =  68.67    5   6   69.81( 227)    0   1  |    0   1  |   68.62  200 |   68.63  198 |   68.98  194 |   68.25  207  MAC
 198  San Diego               =  68.65    9   5   67.21( 289)    0   0  |    0   1  |   68.88  196 |   68.82  196 |   67.38  211 |   70.51  178  WCC
 199  Robert Morris           =  68.64    6   6   71.07( 190)    0   0  |    0   3  |   68.66  198 |   68.64  197 |   68.55  200 |   69.90  186  HORIZON
 200  Georgia Southern        =  68.60    3   9   67.03( 295)    0   0  |    0   0  |   68.39  203 |   68.10  203 |   70.42  179 |   64.60  248  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 201  Montana                 =  68.56    4   5   79.14(  46)    0   0  |    0   2  |   68.66  199 |   68.60  199 |   68.03  204 |   69.98  185  BIG SKY
 202  Pacific                 =  68.42    5   7   72.05( 160)    0   1  |    0   1  |   68.47  201 |   68.40  200 |   68.26  203 |   69.44  190  WCC
 203  Western Michigan        =  68.37    5   5   70.57( 197)    0   0  |    0   1  |   68.46  202 |   67.76  204 |   69.11  192 |   68.28  206  MAC
 204  East Texas A&M          =  68.27    4   7   72.44( 149)    0   1  |    0   1  |   68.34  204 |   68.36  201 |   67.79  207 |   64.06  257  SOUTHLAND
 205  Old Dominion            =  67.40    4   7   74.84(  97)    0   1  |    0   3  |   67.21  207 |   67.74  205 |   67.57  209 |   71.82  162  SUN BELT
 206  Brown                   =  67.39    6   7   67.32( 286)    0   1  |    0   1  |   67.10  208 |   67.21  209 |   68.93  196 |   67.40  217  IVY
 207  UNC Wilmington          =  67.25    6   2   59.29( 360)    0   0  |    0   0  |   67.38  205 |   67.55  206 |   66.15  225 |   65.14  240  CAA
 208  Florida International   =  67.22    5   5   62.06( 345)    0   0  |    0   1  |   67.02  211 |   67.03  211 |   68.41  202 |   65.23  237  CUSA
 209  Western Kentucky        =  67.20    4   6   69.64( 231)    0   1  |    0   1  |   67.34  206 |   67.31  207 |   66.40  222 |   64.70  246  CUSA
 210  Troy                    =  67.20    5   7   70.01( 222)    0   1  |    0   2  |   67.04  210 |   67.12  210 |   68.03  205 |   70.37  179  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 211  Delaware                =  67.16    4   7   72.99( 136)    0   0  |    0   3  |   67.10  209 |   67.27  208 |   67.20  212 |   63.85  261  CUSA
 212  Longwood                =  66.96    4   6   72.60( 143)    0   0  |    0   0  |   66.96  212 |   66.97  212 |   66.94  214 |   68.72  195  BIG SOUTH
 213  Stephen F. Austin       =  66.82    4   5   71.70( 173)    0   0  |    0   0  |   66.72  213 |   66.47  219 |   67.93  206 |   69.61  189  SOUTHLAND
 214  Eastern Michigan        =  66.62    2   9   74.61( 103)    0   1  |    0   3  |   66.60  214 |   66.52  218 |   66.85  216 |   63.05  269  MAC
 215  Drake                   =  66.61    6   8   68.76( 247)    0   1  |    0   1  |   66.43  215 |   66.95  213 |   66.75  218 |   66.55  223  MVC
 216  Bryant                  =  66.55    8   3   59.99( 358)    0   0  |    0   0  |   66.42  216 |   66.88  214 |   66.47  221 |   69.00  193  AM. EAST
 217  Detroit Mercy           =  66.30    6   7   67.55( 283)    0   3  |    0   3  |   66.37  219 |   66.41  220 |   65.81  232 |   63.61  263  HORIZON
 218  North Florida           =  66.29    5   7   72.15( 158)    0   0  |    0   0  |   66.39  218 |   66.80  215 |   64.94  244 |   66.19  225  ATLANTIC SUN
 219  Akron                   =  66.26    5   7   74.93(  93)    0   2  |    0   3  |   66.34  220 |   66.33  222 |   65.76  233 |   67.71  215  MAC
 220  Tarleton State          =  66.21    4   4   70.16( 216)    0   2  |    0   2  |   66.10  222 |   66.25  223 |   66.61  219 |   68.38  204  UAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 221  Purdue Fort Wayne       =  66.18    5   7   66.53( 305)    0   0  |    0   0  |   66.05  224 |   66.09  225 |   66.89  215 |   65.79  231  HORIZON
 222  Kansas City             =  66.03    4   9   74.81(  98)    0   2  |    0   2  |   66.08  223 |   65.86  226 |   66.14  227 |   64.30  254  SUMMIT
 223  Lamar                   =  66.01    4   7   69.46( 236)    0   0  |    0   0  |   65.87  226 |   65.80  228 |   67.05  213 |   65.19  239  SOUTHLAND
 224  Seattle U               =  66.00    5   6   66.93( 299)    0   1  |    0   1  |   65.87  225 |   66.70  217 |   65.23  242 |   61.56  283  WCC
 225  UT Arlington            =  65.97    4   6   68.20( 264)    0   1  |    0   1  |   66.40  217 |   65.12  233 |   65.68  234 |   65.19  238  UAC
 226  Samford                 =  65.95    4   7   75.87(  80)    0   0  |    0   3  |   66.16  221 |   64.67  237 |   67.45  210 |   66.08  227  SOCON
 227  Southern                =  65.85    0  12   98.94(   2)    0   7  |    0   8  |   65.50  231 |   66.38  221 |   66.36  223 |   65.08  243  SWAC
 228  St. Bonaventure         =  65.85    8   4   64.16( 332)    0   0  |    0   0  |   65.81  228 |   65.82  227 |   66.04  229 |   69.76  188  A10
 229  UAB                     =  65.83    5   6   64.92( 324)    0   0  |    0   1  |   65.66  229 |   66.16  224 |   65.94  231 |   65.90  230  AMERICAN
 230  McNeese                 =  65.82    4   8   70.34( 209)    0   1  |    0   1  |   65.54  230 |   65.50  230 |   67.61  208 |   67.56  216  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 231  Yale                    =  65.80    7   4   62.60( 342)    0   0  |    0   0  |   65.82  227 |   65.57  229 |   66.14  226 |   65.90  229  IVY
 232  Western Illinois        =  65.76    5   5   68.22( 263)    0   2  |    0   2  |   65.15  233 |   66.73  216 |   66.53  220 |   71.61  164  OVC
 233  Loyola Chicago          =  65.28    4   9   73.87( 121)    0   0  |    0   1  |   65.16  232 |   65.16  231 |   66.04  228 |   66.51  224  A10
 234  Weber State             =  65.17    4   5   66.47( 308)    0   0  |    0   1  |   65.07  234 |   65.16  232 |   65.63  235 |   64.23  255  BIG SKY
 235  Lindenwood              =  65.06    2  11   71.48( 179)    0   1  |    0   1  |   64.66  237 |   65.04  234 |   66.77  217 |   62.36  274  OVC
 236  Hofstra                 =  64.98    5   4   65.97( 315)    0   0  |    0   0  |   64.94  236 |   65.01  235 |   65.12  243 |   67.91  214  CAA
 237  Oral Roberts            =  64.84    2  10   80.01(  40)    0   3  |    0   4  |   64.54  239 |   64.93  236 |   65.95  230 |   62.05  276  SUMMIT
 238  Wichita State           =  64.79    5   7   68.62( 253)    0   1  |    0   1  |   65.01  235 |   63.94  250 |   65.42  239 |   65.14  242  AMERICAN
 239  NJIT                    =  64.53    9   3   60.69( 356)    0   0  |    0   0  |   64.43  240 |   64.39  241 |   65.24  241 |   70.34  180  AM. EAST
 240  UAlbany                 =  64.49    9   5   64.49( 328)    0   1  |    0   2  |   64.29  244 |   64.37  242 |   65.57  237 |   72.71  155  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 241  West Georgia            =  64.48    7   4   60.29( 357)    0   0  |    0   1  |   64.31  243 |   63.97  249 |   66.15  224 |   67.26  218  UAC
 242  New Hampshire           =  64.47    7   5   61.79( 349)    0   0  |    0   0  |   64.42  241 |   64.52  240 |   64.58  245 |   63.92  260  AM. EAST
 243  Nevada                  =  64.42    3  10   71.32( 185)    0   0  |    0   0  |   64.32  242 |   64.21  245 |   65.27  240 |   63.71  262  MOUNTAIN WEST
 244  Milwaukee               =  64.40    3  10   74.07( 116)    0   0  |    0   2  |   64.56  238 |   64.57  238 |   63.39  260 |   62.37  273  HORIZON
 245  Bucknell                =  64.27    3   9   68.42( 260)    0   0  |    0   0  |   64.22  245 |   64.27  243 |   64.47  248 |   58.43  303  PATRIOT
 246  Cal State Fullerton     =  64.24    5   5   67.26( 288)    0   0  |    0   0  |   64.00  247 |   64.15  246 |   65.46  238 |   67.15  219  BIG WEST
 247  UL Monroe               =  64.14    2  10   75.43(  85)    0   1  |    0   3  |   63.75  251 |   64.26  244 |   65.59  236 |   63.26  267  SUN BELT
 248  UTEP                    =  64.07    7   5   67.08( 292)    0   0  |    0   0  |   64.15  246 |   64.00  248 |   63.87  253 |   68.08  210  MOUNTAIN WEST
 249  North Alabama           =  63.88    5   5   63.30( 337)    0   1  |    0   3  |   63.86  250 |   64.02  247 |   63.67  255 |   65.62  233  UAC
 250  Oakland                 =  63.88    4   7   77.31(  65)    0   0  |    0   2  |   63.97  248 |   63.85  251 |   63.49  258 |   67.01  221  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 251  Incarnate Word          =  63.82    5   5   70.24( 214)    0   0  |    0   0  |   63.87  249 |   63.52  255 |   64.15  250 |   67.97  212  SOUTHLAND
 252  Siena                   =  63.75    8   6   62.72( 340)    0   0  |    0   0  |   63.64  253 |   64.53  239 |   62.78  264 |   65.58  235  METRO
 253  North Carolina A&T      =  63.73    3   6   71.75( 170)    0   1  |    0   1  |   63.73  252 |   63.81  252 |   63.55  257 |   64.68  247  CAA
 254  San José State          =  63.51    6   6   70.19( 215)    0   2  |    0   3  |   63.55  254 |   63.57  254 |   63.25  262 |   65.74  232  MOUNTAIN WEST
 255  Tennessee Tech          =  63.41    5   6   64.31( 330)    0   0  |    0   1  |   63.23  257 |   63.36  257 |   64.30  249 |   64.91  245  SOCON
 256  Nicholls                =  63.40    3   7   65.66( 320)    0   0  |    0   0  |   63.42  255 |   63.49  256 |   63.11  263 |   59.62  294  SOUTHLAND
 257  Louisiana               =  63.34    5   8   68.49( 258)    0   0  |    0   0  |   63.37  256 |   63.65  253 |   62.66  267 |   61.89  278  SUN BELT
 258  UT Rio Grande Valley    =  63.22    2  11   76.95(  69)    0   1  |    0   2  |   63.10  258 |   63.13  259 |   63.90  252 |   61.30  286  SOUTHLAND
 259  Denver                  =  63.14    4   8   72.56( 144)    0   1  |    0   2  |   62.97  260 |   62.76  264 |   64.54  247 |   64.52  249  WCC
 260  Cleveland State         =  63.12    6   7   64.58( 326)    0   0  |    0   0  |   63.00  259 |   63.33  258 |   63.29  261 |   65.02  244  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 261  East Carolina           =  63.06    5   7   63.40( 336)    0   0  |    0   1  |   62.69  264 |   63.12  260 |   64.56  246 |   64.49  251  AMERICAN
 262  IU Indianapolis         =  63.03    3   9   71.38( 183)    0   0  |    0   0  |   62.93  261 |   62.95  261 |   63.62  256 |   61.77  280  HORIZON
 263  Western Carolina        =  62.74    8   3   58.30( 363)    0   0  |    0   1  |   62.81  262 |   62.87  263 |   62.24  269 |   64.33  253  SOCON
 264  Fordham                 =  62.70    6   6   59.16( 361)    0   1  |    0   1  |   62.55  266 |   62.43  267 |   63.85  254 |   62.07  275  A10
 265  Sacred Heart            =  62.62    3   9   67.41( 285)    0   0  |    0   1  |   62.69  263 |   62.66  265 |   62.25  268 |   55.83  323  METRO
 266  Indiana State           =  62.57    6   8   68.65( 252)    0   0  |    0   1  |   62.62  265 |   62.92  262 |   61.71  277 |   62.82  271  MVC
 267  Dartmouth               =  62.32    5   6   64.29( 331)    0   0  |    0   2  |   62.37  267 |   62.50  266 |   61.74  276 |   61.39  284  IVY
 268  SIU Edwardsville        =  62.28    5   6   68.54( 257)    0   1  |    0   1  |   62.26  268 |   62.10  268 |   62.74  265 |   65.58  236  OVC
 269  Quinnipiac              =  62.06    3   9   67.61( 280)    0   0  |    0   1  |   61.99  269 |   61.20  278 |   63.98  251 |   63.45  265  METRO
 270  Alabama A&M             =  62.05    2   7   83.63(  14)    0   2  |    0   4  |   61.77  273 |   61.92  270 |   63.48  259 |   64.36  252  SWAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 271  Mercyhurst              =  62.00    3  10   68.91( 243)    0   2  |    0   2  |   61.99  270 |   61.94  269 |   62.17  272 |   56.32  318  NEC
 272  Cal State Northridge    =  61.92    3   5   70.07( 221)    0   0  |    0   0  |   61.90  271 |   61.86  271 |   62.11  273 |   64.10  256  BIG WEST
 273  South Carolina Upstate  =  61.84    7   4   61.77( 350)    0   0  |    0   1  |   61.86  272 |   61.76  273 |   61.90  275 |   64.52  250  BIG SOUTH
 274  UNC Greensboro          =  61.68    4   5   67.05( 293)    0   0  |    0   2  |   61.50  274 |   61.56  274 |   62.66  266 |   63.45  266  SOCON
 275  Little Rock             =  61.48    2   9   76.27(  73)    0   2  |    0   2  |   61.23  276 |   61.79  272 |   62.02  274 |   63.46  264  UAC
 276  Wofford                 =  61.22    5   6   69.39( 238)    0   1  |    0   2  |   61.00  279 |   61.21  277 |   62.17  271 |   65.60  234  SOCON
 277  Utah State              =  61.17    2  12   75.18(  89)    0   2  |    0   4  |   61.13  278 |   61.29  276 |   61.08  280 |   58.96  299  PAC-12
 278  Northern Arizona        =  61.13    2   8   80.42(  36)    0   1  |    0   3  |   61.23  275 |   61.13  279 |   60.71  281 |   65.14  241  BIG SKY
 279  Bethune-Cookman         =  61.13    5   6   65.72( 318)    0   0  |    0   2  |   61.16  277 |   61.36  275 |   60.58  282 |   59.23  296  SWAC
 280  Norfolk State           =  60.81    3   8   80.47(  35)    0   2  |    0   3  |   60.66  281 |   60.85  281 |   61.36  278 |   68.20  208  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 281  Canisius                =  60.73    6   8   67.09( 291)    0   1  |    0   1  |   60.90  280 |   60.77  283 |   59.97  290 |   61.62  282  METRO
 282  Jacksonville State      =  60.47    2   7   65.83( 316)    0   0  |    0   0  |   60.15  286 |   60.79  282 |   61.28  279 |   60.14  292  CUSA
 283  Wyoming                 =  60.37    3   9   76.56(  70)    0   0  |    0   0  |   60.34  282 |   60.35  286 |   60.51  284 |   66.11  226  MOUNTAIN WEST
 284  Central Michigan        =  60.26    2   9   80.69(  32)    0   3  |    0   4  |   60.07  287 |   59.66  290 |   62.19  270 |   68.19  209  MAC
 285  Kent State              =  60.21    1  10   71.57( 175)    0   1  |    0   2  |   60.02  288 |   60.49  284 |   60.55  283 |   62.02  277  MAC
 286  Marist                  =  60.17    3  10   66.78( 302)    0   0  |    0   0  |   60.26  283 |   60.16  287 |   59.78  291 |   57.85  308  METRO
 287  Stetson                 =  60.16    2  11   74.00( 119)    0   1  |    0   3  |   60.19  284 |   60.01  288 |   60.34  286 |   59.98  293  ATLANTIC SUN
 288  Loyola Maryland         =  60.11    3   7   68.40( 261)    0   0  |    0   0  |   60.17  285 |   60.40  285 |   59.27  297 |   61.21  288  PATRIOT
 289  Wright State            =  59.91    1  10   72.01( 161)    0   2  |    0   3  |   60.01  289 |   59.49  292 |   60.27  287 |   56.03  321  HORIZON
 290  Winthrop                =  59.79    3   9   69.44( 237)    0   1  |    0   1  |   59.67  291 |   59.90  289 |   60.05  289 |   57.94  307  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 291  Hampton                 =  59.75    2   7   67.74( 278)    0   0  |    0   0  |   59.34  294 |   61.11  280 |   58.99  303 |   56.26  320  CAA
 292  Eastern Illinois        =  59.61    2  13   78.26(  52)    0   1  |    0   2  |   59.73  290 |   59.46  293 |   59.38  295 |   57.55  312  OVC
 293  Valparaiso              =  59.55    1  12   73.27( 130)    0   0  |    0   2  |   59.54  292 |   59.59  291 |   59.54  292 |   51.28  347  MVC
 294  Southeast Missouri Stat =  59.40    3  11   76.27(  72)    0   2  |    0   2  |   59.41  293 |   58.82  298 |   60.43  285 |   63.22  268  OVC
 295  Northeastern            =  59.10    4   6   62.06( 346)    0   0  |    0   0  |   59.13  295 |   59.39  294 |   58.45  306 |   58.67  301  CAA
 296  Arkansas-Pine Bluff     =  58.98    2  10   75.83(  81)    0   0  |    0   1  |   58.96  296 |   58.98  295 |   59.08  302 |   57.38  314  SWAC
 297  Cornell                 =  58.87    5   7   63.29( 338)    0   1  |    0   1  |   58.79  298 |   58.91  296 |   59.15  299 |   61.12  290  IVY
 298  Rider                   =  58.78    5   6   60.91( 353)    0   0  |    0   0  |   58.85  297 |   58.40  304 |   59.14  300 |   58.22  305  METRO
 299  Georgia State           =  58.73    1  11   71.35( 184)    0   2  |    0   2  |   58.51  299 |   58.44  303 |   60.19  288 |   58.68  300  SUN BELT
 300  Northwestern State      =  58.64    3   9   73.08( 135)    0   3  |    0   3  |   58.49  300 |   58.71  300 |   59.10  301 |   61.63  281  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 301  Lipscomb                =  58.58    1  10   73.55( 127)    0   1  |    0   2  |   58.45  301 |   58.47  302 |   59.36  296 |   55.85  322  ATLANTIC SUN
 302  South Alabama           =  58.56    3  10   72.20( 155)    0   1  |    0   1  |   58.27  302 |   58.85  297 |   59.24  298 |   63.98  258  SUN BELT
 303  Northern Kentucky       =  58.42    2  11   77.61(  60)    0   3  |    0   4  |   58.11  306 |   58.61  301 |   59.40  294 |   62.58  272  HORIZON
 304  Saint Mary's            =  58.39    1  11   72.68( 140)    0   0  |    0   0  |   58.21  304 |   58.27  307 |   59.40  293 |   60.84  291  WCC
 305  Cal State Bakersfield   =  58.18    1  10   71.29( 186)    0   2  |    0   3  |   58.26  303 |   58.12  308 |   57.95  309 |   54.72  330  BIG WEST
 306  Northern Illinois       =  58.14    3  10   66.51( 307)    0   1  |    0   1  |   58.14  305 |   58.39  306 |   57.66  310 |   58.22  304  HORIZON
 307  Buffalo                 =  58.11    4   8   68.59( 255)    0   0  |    0   1  |   58.07  307 |   58.72  299 |   57.19  311 |   61.32  285  MAC
 308  Campbell                =  57.97    2  12   70.42( 206)    0   0  |    0   2  |   57.86  308 |   57.75  310 |   58.84  304 |   59.20  297  CAA
 309  American University     =  57.91    1   9   70.70( 196)    0   0  |    0   1  |   57.85  309 |   57.95  309 |   58.07  308 |   53.46  336  PATRIOT
 310  UC Riverside            =  57.60    0   9   73.76( 123)    0   0  |    0   0  |   57.55  311 |   57.31  315 |   58.34  307 |   57.49  313  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 311  Maryland Eastern Shore  =  57.52    1  11   82.72(  16)    0   0  |    0   2  |   57.19  313 |   57.65  312 |   58.69  305 |   61.82  279  MEAC
 312  Morehead State          =  57.51    0  12   71.49( 177)    0   3  |    0   3  |   57.55  312 |   57.69  311 |   56.96  313 |   53.76  333  OVC
 313  Jackson State           =  57.45    1   8   74.92(  94)    0   0  |    0   1  |   57.64  310 |   57.41  314 |   56.70  316 |   57.12  315  SWAC
 314  Mercer                  =  57.23    7   4   58.63( 362)    0   0  |    0   1  |   57.18  314 |   57.42  313 |   57.10  312 |   63.96  259  SOCON
 315  Omaha                   =  56.85    5   9   71.41( 182)    0   1  |    0   2  |   56.72  316 |   58.39  305 |   54.57  327 |   61.19  289  SUMMIT
 316  Portland State          =  56.67    0  12   75.79(  83)    0   1  |    0   1  |   56.87  315 |   56.80  316 |   55.56  321 |   52.84  339  BIG SKY
 317  Coppin State            =  56.16    2  13   77.30(  66)    0   2  |    0   3  |   56.27  317 |   56.14  318 |   55.68  320 |   58.98  298  MEAC
 318  Tennessee State         =  56.15    4   9   73.85( 122)    0   3  |    0   4  |   56.17  318 |   56.06  319 |   56.24  319 |   61.23  287  OVC
 319  Alabama State           =  56.07    1   8   71.28( 187)    0   0  |    0   1  |   55.92  320 |   55.93  320 |   56.96  314 |   55.78  325  SWAC
 320  UMass Lowell            =  55.89    6   7   59.30( 359)    0   0  |    0   0  |   55.65  321 |   56.28  317 |   56.25  318 |   56.27  319  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 321  Long Island University  =  55.84    2   9   69.64( 232)    0   0  |    0   0  |   55.94  319 |   55.80  321 |   55.45  322 |   55.73  326  NEC
 322  Boston University       =  55.74    2  10   62.48( 344)    0   0  |    0   0  |   55.63  322 |   55.63  323 |   56.46  317 |   53.15  338  PATRIOT
 323  Kennesaw State          =  55.64    2   8   67.80( 276)    0   0  |    0   0  |   55.37  323 |   55.66  322 |   56.78  315 |   59.49  295  CUSA
 324  New Haven               =  55.23    2   9   66.64( 303)    0   1  |    0   3  |   55.29  324 |   55.40  324 |   54.63  326 |   51.47  345  NEC
 325  Grambling               =  55.00    1  11   81.53(  25)    0   2  |    0   3  |   55.22  325 |   54.89  327 |   54.27  328 |   57.73  310  SWAC
 326  Queens University       =  54.81    4   7   63.05( 339)    0   1  |    0   2  |   54.64  327 |   55.09  325 |   55.04  324 |   58.08  306  ATLANTIC SUN
 327  Utah Tech               =  54.67    2   8   69.03( 242)    0   0  |    0   0  |   54.65  326 |   54.56  329 |   54.99  325 |   58.49  302  BIG SKY
 328  Houston Christian       =  54.64    2  10   72.74( 138)    0   0  |    0   2  |   54.51  328 |   54.56  328 |   55.37  323 |   55.17  327  SOUTHLAND
 329  Cal Poly                =  54.20    2   6   72.21( 154)    0   2  |    0   2  |   54.27  329 |   54.14  331 |   54.01  331 |   57.80  309  BIG WEST
 330  UT Martin               =  54.05    3  10   74.90(  95)    0   0  |    0   3  |   53.69  333 |   55.07  326 |   53.71  332 |   62.99  270  OVC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 331  SE Louisiana            =  53.98    3   9   70.96( 192)    0   3  |    0   3  |   53.90  330 |   54.14  330 |   54.01  330 |   55.81  324  SOUTHLAND
 332  North Dakota            =  53.78    2   6   68.14( 268)    0   1  |    0   1  |   53.67  334 |   53.78  333 |   54.22  329 |   56.84  316  SUMMIT
 333  Manhattan               =  53.76    3   8   62.52( 343)    0   0  |    0   1  |   53.72  332 |   54.05  332 |   53.40  335 |   56.69  317  METRO
 334  Lafayette               =  53.54    1   9   64.93( 323)    0   0  |    0   2  |   53.81  331 |   52.90  335 |   53.59  334 |   51.79  344  PATRIOT
 335  Saint Peter's           =  53.12    1   9   73.12( 134)    0   0  |    0   1  |   52.98  335 |   53.44  334 |   53.13  336 |   50.95  351  METRO
 336  Le Moyne                =  52.71    3  10   70.34( 210)    0   2  |    0   3  |   52.69  336 |   52.25  337 |   53.66  333 |   52.75  340  NEC
 337  Texas A&M-Corpus Christ =  52.39    2   8   70.35( 208)    0   1  |    0   1  |   52.31  337 |   52.80  336 |   51.91  340 |   53.53  335  SOUTHLAND
 338  Stonehill               =  52.06    1  11   71.97( 163)    0   2  |    0   2  |   52.13  338 |   51.59  340 |   52.60  337 |   51.96  342  NEC
 339  Long Beach State        =  51.88    0  10   74.56( 105)    0   0  |    0   1  |   51.86  339 |   51.90  338 |   51.92  339 |   52.29  341  BIG WEST
 340  Merrimack               =  51.54    0  12   70.56( 198)    0   0  |    0   1  |   51.37  340 |   51.44  341 |   52.43  338 |   53.34  337  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 341  Evansville              =  51.48    1  13   68.88( 244)    0   2  |    0   2  |   51.30  341 |   51.70  339 |   51.81  341 |   53.70  334  MVC
 342  Florida A&M             =  49.71    0   9   71.94( 165)    0   0  |    0   1  |   49.57  344 |   49.95  342 |   49.87  346 |   47.14  357  SWAC
 343  West Florida            =  49.66    2   9   63.44( 335)    0   0  |    0   0  |   49.62  343 |   49.64  343 |   49.86  347 |   51.03  350  ATLANTIC SUN
 344  Morgan State            =  49.62    0  14   82.36(  20)    0   3  |    0   4  |   49.73  342 |   49.22  346 |   49.89  345 |   47.26  356  MEAC
 345  Colgate                 =  49.60    2   7   61.83( 348)    0   0  |    0   0  |   49.43  345 |   49.46  344 |   50.61  342 |   54.25  332  PATRIOT
 346  UNC Asheville           =  49.34    2   9   66.52( 306)    0   0  |    0   1  |   49.24  347 |   49.39  345 |   49.68  348 |   55.02  328  BIG SOUTH
 347  South Carolina State    =  49.31    6   9   61.17( 352)    0   0  |    0   1  |   49.29  346 |   48.90  347 |   50.14  344 |   54.26  331  MEAC
 348  Mount St. Mary's        =  48.90    3  10   69.91( 226)    0   2  |    0   3  |   48.66  348 |   48.72  348 |   50.27  343 |   57.61  311  METRO
 349  Gardner-Webb            =  48.33    0  12   65.59( 321)    0   1  |    0   2  |   48.17  349 |   48.59  350 |   48.49  350 |   47.50  355  BIG SOUTH
 350  North Carolina Central  =  48.15    1  14   71.71( 172)    0   2  |    0   3  |   47.77  350 |   48.64  349 |   48.87  349 |   51.38  346  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 351  Central Connecticut     =  47.04    3  11   66.10( 314)    0   0  |    0   1  |   47.41  351 |   46.47  353 |   46.52  352 |   51.10  349  NEC
 352  Alcorn State            =  46.97    0   7   84.08(  11)    0   0  |    0   3  |   46.73  353 |   47.07  351 |   47.85  351 |   54.88  329  SWAC
 353  Presbyterian            =  46.80    0  10   68.83( 245)    0   0  |    0   0  |   46.93  352 |   46.94  352 |   45.98  355 |   40.79  362  BIG SOUTH
 354  Bellarmine              =  45.88    0  11   75.81(  82)    0   2  |    0   2  |   45.85  354 |   45.75  356 |   46.23  354 |   39.49  363  ATLANTIC SUN
 355  Delaware State          =  45.61    1  11   73.68( 125)    0   0  |    0   1  |   45.30  355 |   46.33  354 |   45.62  356 |   51.95  343  MEAC
 356  Texas Southern          =  45.60    0  13   82.15(  22)    0   3  |    0   3  |   45.27  356 |   45.93  355 |   46.40  353 |   49.51  352  SWAC
 357  Charleston Southern     =  44.41    1  13   69.92( 224)    0   0  |    0   0  |   44.16  357 |   44.62  357 |   45.08  358 |   51.24  348  BIG SOUTH
 358  Chicago State           =  44.36    1  12   71.49( 178)    0   1  |    0   1  |   44.04  358 |   44.48  358 |   45.57  357 |   48.63  353  NEC
 359  Prairie View A&M        =  42.82    0   7   79.89(  41)    0   1  |    0   1  |   42.72  359 |   42.62  360 |   43.66  359 |   43.41  359  SWAC
 360  LSU New Orleans         =  42.00    0  13   68.58( 256)    0   0  |    0   1  |   41.37  360 |   42.64  359 |   43.53  360 |   43.14  360  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 22
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.48]                                               [  3.46]       [  3.45]       [  3.59]       [  3.03]
 361  Niagara                 =  41.46    1  11   64.06( 333)    0   1  |    0   1  |   41.21  361 |   41.72  361 |   42.05  361 |   44.38  358  METRO
 362  Mississippi Valley Stat =  38.24    0  13   66.96( 298)    0   0  |    0   0  |   37.55  362 |   39.31  362 |   39.24  363 |   41.94  361  SWAC
 363  Wagner                  =  38.17    0  10   74.34( 110)    0   0  |    0   3  |   37.52  363 |   38.80  363 |   39.80  362 |   48.41  354  NEC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.56     16   South Carolina
   2  BIG TEN                     96.79     18   Michigan
   3  ACC                         90.04     18   Duke
   4  BIG 12                      88.98     16   TCU
   5  BIG EAST                    84.58     11   UConn
   6  PAC-12                      76.15      9   Oregon State
   7  IVY                         75.20      8   Columbia
   8  A10                         74.95     14   Rhode Island
   9  AMERICAN                    74.50     13   South Florida
  10  WCC                         71.55     10   Portland
  11  SUN BELT                    70.39     14   James Madison
  12  BIG SKY                     70.39     11   Montana State
  13  MVC                         69.91     11   Murray State
  14  MAC                         69.78     12   Miami (OH)
  15  CUSA                        69.77     10   Missouri State
  16  MOUNTAIN WEST               69.58     10   UNLV
  17  SUMMIT                      69.02      8   South Dakota State
  18  UAC                         68.69      9   Abilene Christian
  19  CAA                         67.88     13   Monmouth
  20  AM. EAST                    66.86      9   Binghamton
  21  HORIZON                     66.24     12   Green Bay
  22  BIG WEST                    66.02     12   California Baptist
  23  SOCON                       65.32      9   Chattanooga
  24  PATRIOT                     63.47     10   Army
  25  OVC                         61.95      9   Southern Indiana
  26  ATLANTIC SUN                60.63      8   Florida Gulf Coast
  27  SOUTHLAND                   59.92     12   East Texas A&M
  28  METRO                       59.66     13   Fairfield
  29  BIG SOUTH                   57.97      9   High Point
  30  MEAC                        54.87      8   Howard
  31  SWAC                        53.32     12   Southern
  32  NEC                         52.92      9   Fairleigh Dickinson
```
