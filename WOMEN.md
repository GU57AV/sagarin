# Sagarin-method women's college basketball ratings, 2026-27

Jeff Sagarin's method, as rebuilt from his men's ratings, applied to women's college basketball and laid out the way his page was. **Sagarin never published women's ratings and is not affiliated with this.** [Men's ratings](README.md).

- [What each rating means and when to use it](docs/RATINGS.md)
- [The women's version: settings, backtests, and how it does against Kalshi and Polymarket](docs/WOMEN.md)

Ratings through 2026-12-31. Regenerate with `python -m sagarin page --league womens --markdown > WOMEN.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD WOMEN'S COLLEGE BASKETBALL RATINGS 2026-27

Jeff Sagarin never published women's ratings. This applies the method rebuilt from his men's
ratings to the women's game, with its own tuned settings. There is no Sagarin original to check it
against; docs/WOMEN.md shows how well it predicts. What each column means: docs/RATINGS.md

Through games of 2026 December 31 Thursday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 363 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.26 = 8.3 points. The chance of winning is about
NORMDIST(margin / 11.8): favoured by 8.3, the home team wins 76% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
   1  South Carolina          = 122.40   17   0   89.42(   4)    6   0  |   10   0  |  122.45    1 |  122.41    1 |  122.17    1 |  122.15    1  SEC
   2  LSU                     = 121.88   16   0   69.21( 246)    1   0  |    3   0  |  122.21    2 |  121.72    2 |  120.72    2 |  118.14    3  SEC
   3  Michigan                = 119.51   13   0   80.72(  28)    4   0  |    6   0  |  119.99    3 |  119.33    3 |  117.82    3 |  113.23    4  BIG TEN
   4  UConn                   = 115.34   11   5  100.14(   1)    5   5  |    5   5  |  115.41    4 |  115.43    4 |  114.89    4 |  110.42    5  BIG EAST
   5  Texas                   = 114.97   17   0   80.69(  30)    5   0  |    6   0  |  114.94    5 |  115.28    5 |  114.51    5 |  119.38    2  SEC
   6  USC                     = 112.91   14   1   87.78(   5)    4   1  |    7   1  |  113.34    6 |  113.02    6 |  110.89    6 |  107.52    7  BIG TEN
   7  Duke                    = 106.50    9   5   92.85(   3)    1   5  |    3   5  |  106.67    7 |  106.65    7 |  105.47    9 |  102.74   12  ACC
   8  UCLA                    = 106.30   11   3   85.35(   9)    1   3  |    4   3  |  106.30    8 |  106.20    8 |  106.50    7 |  109.45    6  BIG TEN
   9  Notre Dame              = 105.77   13   2   85.62(   8)    2   2  |    4   2  |  106.26    9 |  105.80    9 |  103.62   14 |  105.80    9  ACC
  10  Tennessee               = 105.60   14   3   72.70( 145)    1   3  |    1   3  |  105.80   10 |  105.24   14 |  105.40   10 |   97.47   24  SEC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
  11  Louisville              = 105.58   15   2   72.87( 143)    1   2  |    3   2  |  105.71   11 |  105.46   11 |  105.22   12 |  104.42   11  ACC
  12  Vanderbilt              = 105.48   14   2   67.67( 286)    0   2  |    0   2  |  105.39   14 |  105.43   12 |  105.97    8 |   99.19   22  SEC
  13  Iowa                    = 105.48   13   1   79.88(  36)    3   1  |    6   1  |  105.59   12 |  105.33   13 |  105.26   11 |  105.10   10  BIG TEN
  14  Kentucky                = 105.46   15   0   70.61( 204)    1   0  |    4   0  |  105.50   13 |  105.73   10 |  104.76   13 |  106.38    8  SEC
  15  Oklahoma                = 103.95   12   3   73.35( 130)    0   1  |    4   2  |  104.07   15 |  104.19   15 |  103.02   15 |   99.54   20  SEC
  16  Maryland                = 103.61   11   3   77.37(  59)    1   3  |    2   3  |  103.65   16 |  104.14   16 |  102.44   17 |  101.33   15  BIG TEN
  17  Illinois                = 103.11   13   1   68.20( 273)    0   1  |    1   1  |  103.49   17 |  103.15   17 |  101.43   18 |   95.80   28  BIG TEN
  18  Ohio State              = 102.98   12   2   76.59(  68)    0   2  |    2   2  |  103.09   18 |  102.97   18 |  102.54   16 |  101.30   16  BIG TEN
  19  Nebraska                = 102.27   11   2   69.64( 235)    0   2  |    1   2  |  102.48   19 |  102.39   19 |  101.16   20 |   95.99   27  BIG TEN
  20  Washington              = 101.50   13   1   73.00( 140)    1   1  |    2   1  |  101.71   20 |  101.07   21 |  101.41   19 |   99.76   19  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
  21  TCU                     = 100.96   14   2   71.79( 172)    0   1  |    1   2  |  101.25   21 |  101.21   20 |   99.28   24 |   99.40   21  BIG 12
  22  Minnesota               = 100.17   14   1   73.88( 121)    0   1  |    0   1  |  100.10   22 |  100.14   22 |  100.52   21 |  100.42   18  BIG TEN
  23  Baylor                  =  99.90   13   2   71.21( 185)    0   2  |    0   2  |  100.02   23 |  100.01   23 |   99.16   27 |   94.19   31  BIG 12
  24  Virginia Tech           =  99.74   16   0   71.35( 180)    3   0  |    3   0  |   99.75   24 |   99.67   24 |   99.81   22 |  102.10   13  ACC
  25  Michigan State          =  99.67   12   2   70.08( 223)    0   2  |    0   2  |   99.69   25 |   99.62   25 |   99.66   23 |   98.45   23  BIG TEN
  26  Oklahoma State          =  99.48   12   4   76.98(  63)    0   3  |    1   3  |   99.51   26 |   99.53   26 |   99.26   25 |   91.90   37  BIG 12
  27  North Carolina          =  99.05   14   3   78.67(  48)    0   3  |    2   3  |   98.88   27 |   99.37   27 |   99.16   26 |  100.71   17  ACC
  28  West Virginia           =  96.85   13   1   78.02(  53)    0   1  |    0   1  |   96.83   28 |   96.78   28 |   97.10   28 |  101.37   14  BIG 12
  29  Mississippi State       =  95.78   14   1   72.67( 149)    0   1  |    2   1  |   95.83   29 |   95.92   29 |   95.30   30 |   95.25   29  SEC
  30  Miami                   =  95.41   13   4   70.70( 198)    0   3  |    1   4  |   95.64   30 |   94.82   31 |   95.48   29 |   90.12   42  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
  31  NC State                =  95.33   11   5   82.50(  17)    0   2  |    1   4  |   95.39   31 |   95.24   30 |   95.19   31 |   92.82   33  ACC
  32  Alabama                 =  94.49   13   4   63.47( 339)    0   1  |    0   2  |   94.49   33 |   94.58   32 |   94.31   33 |   85.80   54  SEC
  33  Ole Miss                =  94.47   13   2   69.11( 249)    1   1  |    2   1  |   94.51   32 |   94.16   34 |   94.88   32 |   96.70   26  SEC
  34  Indiana                 =  94.04   13   2   73.29( 132)    0   0  |    0   1  |   94.19   34 |   94.19   33 |   93.14   34 |   88.70   44  BIG TEN
  35  Arizona State           =  92.88   16   0   71.82( 171)    0   0  |    1   0  |   92.90   35 |   92.85   35 |   92.83   35 |   96.88   25  BIG 12
  36  Montana State           =  91.51    7   3   82.93(  15)    0   2  |    1   2  |   91.58   37 |   91.53   37 |   91.20   36 |   87.83   45  BIG SKY
  37  Butler                  =  91.34   16   0   69.28( 243)    0   0  |    1   0  |   91.60   36 |   91.60   36 |   89.73   44 |   90.41   40  BIG EAST
  38  Oregon                  =  91.07   10   6   80.55(  31)    0   2  |    2   3  |   91.16   40 |   90.96   39 |   90.89   37 |   87.51   46  BIG TEN
  39  St. John's              =  91.04   12   4   74.62( 107)    0   1  |    0   3  |   91.27   38 |   91.28   38 |   89.66   45 |   84.94   58  BIG EAST
  40  Wisconsin               =  91.01   10   5   68.51( 262)    0   2  |    0   2  |   91.19   39 |   90.93   40 |   90.38   39 |   80.28   92  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
  41  California              =  90.73   13   2   73.53( 128)    0   2  |    0   2  |   90.90   41 |   90.79   42 |   89.85   43 |   91.90   36  ACC
  42  Columbia                =  90.24   12   3   83.07(  14)    0   3  |    1   3  |   90.18   42 |   90.35   43 |   90.31   41 |   94.64   30  IVY
  43  Fairfield               =  90.01   11   4   76.34(  69)    0   0  |    1   2  |   89.94   44 |   89.99   45 |   90.32   40 |   85.54   55  METRO
  44  Virginia                =  89.98   11   6   74.81( 104)    0   3  |    0   4  |   89.75   46 |   90.90   41 |   89.21   48 |   84.48   59  ACC
  45  Clemson                 =  89.97   14   3   68.09( 276)    0   3  |    0   3  |   90.05   43 |   90.08   44 |   89.40   47 |   92.06   34  ACC
  46  BYU                     =  89.73   13   3   72.66( 150)    0   0  |    0   1  |   89.94   45 |   89.57   46 |   89.09   49 |   86.43   52  BIG 12
  47  Georgia                 =  89.45   12   4   69.37( 241)    0   1  |    0   2  |   89.36   47 |   89.37   47 |   89.97   42 |   87.12   48  SEC
  48  Iowa State              =  89.40   12   3   69.90( 228)    1   2  |    1   2  |   89.24   48 |   89.23   48 |   90.46   38 |   93.37   32  BIG 12
  49  Princeton               =  88.59   11   3   81.86(  23)    0   1  |    0   1  |   88.61   50 |   88.55   50 |   88.54   50 |   90.84   39  IVY
  50  Utah                    =  88.58   10   4   72.68( 147)    0   1  |    0   3  |   88.70   49 |   88.61   49 |   88.03   52 |   84.08   64  BIG 12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
  51  Kansas State            =  88.39   13   3   75.51(  86)    0   1  |    2   2  |   88.45   51 |   87.62   54 |   89.53   46 |   90.38   41  BIG 12
  52  Green Bay               =  88.24   10   3   78.89(  46)    0   2  |    2   2  |   88.44   52 |   88.16   51 |   87.54   53 |   86.58   51  HORIZON
  53  Syracuse                =  88.08   11   3   72.88( 142)    1   1  |    2   2  |   88.05   53 |   88.09   52 |   88.21   51 |   91.15   38  ACC
  54  Florida                 =  87.30   10   5   72.22( 158)    0   1  |    0   3  |   87.11   58 |   87.84   53 |   87.08   55 |   84.33   60  SEC
  55  Texas Tech              =  87.21   10   4   75.92(  79)    0   1  |    0   3  |   87.24   56 |   87.14   57 |   87.22   54 |   89.95   43  BIG 12
  56  Rhode Island            =  87.17    9   5   72.69( 146)    0   0  |    0   4  |   87.23   57 |   87.48   55 |   86.33   62 |   83.43   69  A10
  57  Harvard                 =  87.16    9   6   81.88(  21)    0   3  |    0   4  |   87.42   54 |   86.83   59 |   86.63   58 |   85.21   56  IVY
  58  Rutgers                 =  87.11   13   3   66.66( 304)    0   1  |    1   2  |   87.28   55 |   87.28   56 |   86.06   64 |   83.33   71  BIG TEN
  59  Colorado                =  86.99   12   2   73.30( 131)    0   0  |    2   1  |   87.06   59 |   87.00   58 |   86.66   57 |   91.97   35  BIG 12
  60  Villanova               =  86.78    9   7   84.13(  10)    0   3  |    1   5  |   86.85   60 |   86.79   60 |   86.48   59 |   87.41   47  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
  61  South Dakota State      =  86.54    7   6   86.64(   7)    0   2  |    1   4  |   86.56   61 |   86.60   62 |   86.35   61 |   86.70   50  SUMMIT
  62  South Florida           =  86.45   12   3   74.35( 113)    0   0  |    0   0  |   86.19   62 |   86.76   61 |   87.01   56 |   85.92   53  AMERICAN
  63  Kansas                  =  85.96    9   6   78.06(  52)    0   2  |    0   4  |   85.96   63 |   85.86   63 |   86.11   63 |   83.45   68  BIG 12
  64  James Madison           =  85.47   11   5   72.15( 160)    0   1  |    0   2  |   85.54   64 |   84.76   66 |   86.46   60 |   82.82   74  SUN BELT
  65  Florida State           =  85.31   11   4   74.42( 109)    0   1  |    1   2  |   85.50   65 |   85.22   64 |   84.67   66 |   84.12   63  ACC
  66  Louisiana Tech          =  85.03   11   3   70.52( 206)    0   0  |    0   2  |   85.07   66 |   85.13   65 |   84.68   65 |   84.29   61  SUN BELT
  67  UNLV                    =  84.23    7   5   80.19(  34)    0   2  |    0   4  |   84.42   67 |   84.18   67 |   83.49   69 |   82.73   75  MOUNTAIN WEST
  68  Miami (OH)              =  84.01    8   3   75.23(  92)    0   1  |    0   1  |   84.24   68 |   84.08   68 |   82.83   75 |   83.86   66  MAC
  69  Davidson                =  83.70    7   9   78.88(  47)    0   2  |    0   6  |   83.61   70 |   83.74   70 |   84.00   67 |   75.96  124  A10
  70  Seton Hall              =  83.55    7  10   82.68(  16)    0   2  |    1   6  |   83.56   71 |   83.67   71 |   83.31   70 |   78.43  100  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
  71  Rice                    =  83.49   12   2   68.73( 257)    0   0  |    0   1  |   83.63   69 |   83.31   74 |   83.20   72 |   87.05   49  AMERICAN
  72  Murray State            =  83.48   12   4   69.92( 226)    0   0  |    0   2  |   83.51   73 |   83.40   73 |   83.50   68 |   81.71   84  MVC
  73  Auburn                  =  83.37   11   5   75.92(  78)    0   1  |    1   1  |   83.43   74 |   83.85   69 |   82.21   80 |   83.32   72  SEC
  74  Arizona                 =  83.32   10   4   75.69(  83)    0   2  |    0   4  |   83.36   76 |   83.28   75 |   83.24   71 |   83.89   65  BIG 12
  75  Abilene Christian       =  83.17    9   1   68.72( 258)    0   1  |    0   1  |   83.38   75 |   83.23   76 |   82.17   81 |   82.46   78  UAC
  76  Saint Joseph's          =  82.99    7   5   81.63(  24)    0   2  |    0   3  |   83.12   77 |   83.08   77 |   82.23   79 |   83.04   73  A10
  77  Creighton               =  82.99    8   6   81.96(  19)    0   2  |    0   3  |   82.84   79 |   83.50   72 |   82.67   77 |   81.96   82  BIG EAST
  78  Portland                =  82.74    8   5   73.97( 118)    0   0  |    0   4  |   82.91   78 |   82.76   79 |   82.01   82 |   78.18  102  WCC
  79  Richmond                =  82.73   12   3   69.94( 224)    0   0  |    1   1  |   82.79   80 |   82.71   81 |   82.50   78 |   85.05   57  A10
  80  Oregon State            =  82.67    8   5   79.56(  42)    0   1  |    3   2  |   82.58   81 |   82.73   80 |   82.89   74 |   82.63   76  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
  81  Pittsburgh              =  82.56   10   4   65.79( 322)    0   2  |    0   2  |   83.52   72 |   81.80   87 |   79.88   89 |   74.70  135  ACC
  82  Gonzaga                 =  82.39    8   6   77.83(  55)    0   1  |    0   3  |   82.24   83 |   82.34   82 |   83.15   73 |   82.14   81  PAC-12
  83  Idaho                   =  82.37   11   1   66.13( 318)    0   0  |    0   0  |   82.34   82 |   82.87   78 |   81.59   85 |   83.59   67  BIG SKY
  84  Pennsylvania            =  82.06    9   3   73.38( 129)    0   1  |    0   2  |   82.18   84 |   82.26   83 |   81.14   87 |   84.14   62  IVY
  85  Missouri                =  82.04   11   5   68.98( 251)    0   1  |    0   2  |   82.15   85 |   81.99   84 |   81.70   84 |   79.59   95  SEC
  86  Georgia Tech            =  82.03    8   7   79.82(  37)    0   1  |    1   6  |   82.11   86 |   81.95   86 |   81.89   83 |   80.78   89  ACC
  87  Illinois State          =  81.73    9   5   74.91( 101)    0   0  |    0   1  |   82.02   87 |   81.97   85 |   80.07   88 |   79.25   96  MVC
  88  Cincinnati              =  81.56   10   5   74.23( 115)    0   2  |    0   2  |   81.41   88 |   81.32   88 |   82.70   76 |   81.27   86  BIG 12
  89  North Dakota State      =  80.79    4   7   80.71(  29)    0   0  |    0   2  |   80.72   89 |   80.76   89 |   81.19   86 |   77.58  109  SUMMIT
  90  Missouri State          =  80.22    9   5   72.40( 157)    0   1  |    0   1  |   80.38   90 |   80.14   90 |   79.67   90 |   77.01  112  CUSA


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
  91  Houston                 =  80.04    9   6   73.90( 120)    0   3  |    0   5  |   80.27   91 |   80.00   92 |   79.13   94 |   77.88  104  BIG 12
  92  George Mason            =  79.98   11   5   74.32( 114)    0   1  |    0   2  |   80.06   93 |   79.99   93 |   79.61   91 |   82.29   80  A10
  93  Temple                  =  79.94    9   4   78.56(  49)    0   0  |    0   2  |   80.14   92 |   80.07   91 |   78.87   96 |   82.39   79  AMERICAN
  94  Arkansas                =  79.65   12   2   68.91( 252)    0   1  |    0   1  |   80.00   94 |   78.93   94 |   79.46   92 |   83.39   70  SEC
  95  Georgetown              =  79.18    8   9   73.82( 122)    0   0  |    0   3  |   79.37   95 |   78.93   95 |   78.80   97 |   72.53  160  BIG EAST
  96  Wake Forest             =  78.76   10   6   68.23( 270)    0   1  |    0   3  |   78.72   96 |   78.59   97 |   79.23   93 |   75.83  125  ACC
  97  Northwestern            =  78.50   10   6   75.47(  89)    0   1  |    1   2  |   78.53   98 |   78.29  101 |   78.78   98 |   79.96   94  BIG TEN
  98  Toledo                  =  78.48    7   4   73.72( 125)    0   2  |    0   2  |   78.58   97 |   78.52   98 |   77.95  101 |   77.24  110  MAC
  99  Tulsa                   =  78.42    9   4   65.60( 324)    0   0  |    1   0  |   78.34  100 |   78.62   96 |   78.39   99 |   75.68  127  AMERICAN
 100  Colorado State          =  78.42    9   5   67.11( 294)    0   0  |    0   2  |   78.33  101 |   78.25  102 |   79.11   95 |   76.45  119  PAC-12


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 101  Tulane                  =  78.23   11   2   61.09( 354)    0   0  |    0   1  |   78.47   99 |   78.50   99 |   76.69  116 |   78.43  101  AMERICAN
 102  Northern Colorado       =  78.20    7   5   77.43(  58)    0   2  |    0   3  |   78.22  102 |   78.43  100 |   77.70  104 |   78.84   97  BIG SKY
 103  Army                    =  78.03    8   3   73.28( 133)    0   0  |    0   1  |   78.21  103 |   78.19  104 |   76.96  113 |   78.81   98  PATRIOT
 104  Stanford                =  77.93    7   9   83.49(  11)    0   2  |    0   6  |   77.76  108 |   78.21  103 |   78.11  100 |   82.54   77  ACC
 105  Middle Tennessee        =  77.88    9   5   77.98(  54)    0   1  |    1   1  |   77.88  106 |   77.88  106 |   77.84  103 |   81.25   87  CUSA
 106  Fresno State            =  77.86   12   2   66.89( 299)    0   0  |    0   0  |   78.05  104 |   77.77  108 |   77.20  112 |   80.17   93  PAC-12
 107  Santa Clara             =  77.84    8   5   76.59(  67)    0   1  |    0   3  |   77.96  105 |   78.11  105 |   76.84  114 |   81.86   83  WCC
 108  Marquette               =  77.69    8   8   76.21(  72)    0   2  |    0   5  |   77.67  109 |   77.84  107 |   77.45  109 |   76.60  115  BIG EAST
 109  San Francisco           =  77.63   10   3   73.01( 139)    0   0  |    0   1  |   77.85  107 |   77.31  111 |   77.26  110 |   80.77   90  WCC
 110  Xavier                  =  77.35    8   6   77.63(  56)    0   1  |    0   2  |   77.52  110 |   77.69  109 |   75.97  123 |   77.21  111  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 111  Belmont                 =  77.30    5   9   83.26(  12)    0   3  |    0   6  |   77.20  111 |   77.38  110 |   77.55  108 |   76.97  113  MVC
 112  San Diego State         =  77.12    8   6   71.07( 188)    0   0  |    0   1  |   77.01  115 |   77.10  114 |   77.65  105 |   76.48  118  PAC-12
 113  Purdue                  =  77.10    9   5   68.59( 261)    0   1  |    0   1  |   76.97  117 |   76.95  116 |   77.91  102 |   77.85  105  BIG TEN
 114  Dayton                  =  77.06    9   4   72.14( 161)    0   0  |    0   1  |   76.99  116 |   76.98  115 |   77.56  107 |   77.76  106  A10
 115  Marshall                =  77.01   10   4   70.57( 205)    0   2  |    0   2  |   77.03  113 |   77.11  113 |   76.72  115 |   81.06   88  SUN BELT
 116  Southern Indiana        =  76.92    5   7   79.66(  40)    0   2  |    0   3  |   77.15  112 |   76.59  119 |   76.57  118 |   75.04  131  OVC
 117  Memphis                 =  76.92    9   3   75.98(  75)    0   1  |    1   2  |   76.95  118 |   77.27  112 |   76.15  122 |   81.63   85  AMERICAN
 118  Massachusetts           =  76.91    7   6   73.15( 136)    0   1  |    0   2  |   77.01  114 |   76.86  117 |   76.53  119 |   75.97  123  MAC
 119  UTSA                    =  76.83    6   6   77.61(  57)    0   2  |    0   2  |   76.77  119 |   76.72  118 |   77.26  111 |   76.73  114  AMERICAN
 120  Ball State              =  76.61    5   8   79.94(  35)    0   3  |    0   3  |   76.48  122 |   76.37  121 |   77.64  106 |   76.58  116  MAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 121  Texas State             =  76.47   15   0   60.98( 356)    0   0  |    0   0  |   76.74  120 |   76.32  123 |   75.55  125 |   80.72   91  PAC-12
 122  George Washington       =  76.42    8   6   71.31( 182)    0   0  |    0   1  |   76.43  123 |   76.34  122 |   76.52  120 |   74.09  141  A10
 123  UIC                     =  76.33   12   3   66.88( 300)    0   1  |    0   2  |   76.40  125 |   76.48  120 |   75.71  124 |   78.44   99  MVC
 124  UC Santa Barbara        =  76.18    7   4   69.16( 248)    0   0  |    0   1  |   76.62  121 |   75.66  129 |   75.25  131 |   74.53  138  BIG WEST
 125  UC Irvine               =  76.09    7   5   66.61( 308)    0   1  |    0   1  |   76.18  126 |   75.59  131 |   76.60  117 |   72.82  158  BIG WEST
 126  Liberty                 =  76.04    4   7   79.53(  43)    0   0  |    0   1  |   76.41  124 |   75.58  132 |   75.32  128 |   73.02  153  CUSA
 127  Grand Canyon            =  75.90    9   4   70.15( 218)    0   0  |    1   0  |   76.10  128 |   75.72  127 |   75.36  126 |   77.67  107  MOUNTAIN WEST
 128  Lehigh                  =  75.89    6   6   76.04(  74)    0   2  |    0   3  |   76.04  129 |   75.87  125 |   75.28  129 |   73.36  148  PATRIOT
 129  Eastern Washington      =  75.80    8   4   71.33( 181)    0   0  |    0   1  |   75.91  131 |   75.85  126 |   75.27  130 |   74.66  136  BIG SKY
 130  DePaul                  =  75.76   10   6   70.78( 197)    0   2  |    0   3  |   75.98  130 |   75.96  124 |   74.46  135 |   75.70  126  BIG EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 131  Monmouth                =  75.63    8   3   67.60( 289)    0   1  |    0   1  |   76.11  127 |   75.67  128 |   73.52  145 |   74.96  133  CAA
 132  Washington State        =  75.50    5  10   80.45(  33)    0   1  |    0   4  |   75.85  132 |   75.30  134 |   74.34  136 |   71.59  165  PAC-12
 133  Texas A&M               =  75.29   10   5   65.39( 326)    0   2  |    0   3  |   75.13  136 |   75.15  137 |   76.23  121 |   77.63  108  SEC
 134  California Baptist      =  75.26    8   5   72.43( 154)    0   0  |    0   1  |   75.39  133 |   75.63  130 |   73.99  139 |   76.32  120  BIG WEST
 135  Southern Miss           =  75.15    9   5   68.75( 256)    0   0  |    0   1  |   75.20  135 |   75.17  136 |   74.87  132 |   74.49  139  SUN BELT
 136  UC San Diego            =  75.12    7   4   69.54( 239)    0   1  |    0   1  |   75.08  138 |   75.42  133 |   74.72  134 |   75.38  128  BIG WEST
 137  Loyola Marymount        =  75.00    9   5   69.57( 238)    0   0  |    0   1  |   75.28  134 |   75.19  135 |   73.48  147 |   74.63  137  WCC
 138  Stony Brook             =  74.92    7   3   72.56( 151)    0   0  |    0   2  |   75.08  137 |   75.07  138 |   73.92  141 |   75.16  129  CAA
 139  Pepperdine              =  74.84    7   6   71.39( 178)    0   0  |    0   1  |   75.00  139 |   74.44  140 |   74.87  133 |   73.55  147  WCC
 140  Boston College          =  74.73    8   7   74.39( 112)    0   1  |    1   4  |   74.97  140 |   73.85  146 |   75.33  127 |   74.02  142  ACC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 141  Jacksonville            =  74.53    3   5   79.61(  41)    0   0  |    0   3  |   74.58  142 |   74.55  139 |   74.31  138 |   72.96  156  ATLANTIC SUN
 142  SMU                     =  74.23   10   7   70.32( 213)    0   0  |    1   1  |   74.42  143 |   74.32  141 |   73.25  148 |   73.27  149  ACC
 143  UCF                     =  74.20   11   5   66.99( 297)    0   0  |    0   1  |   74.18  144 |   74.18  143 |   74.33  137 |   76.57  117  BIG 12
 144  Florida Gulf Coast      =  74.17    6   8   76.33(  70)    0   2  |    0   3  |   74.60  141 |   73.85  145 |   72.89  153 |   71.80  163  ATLANTIC SUN
 145  Youngstown State        =  74.01    5   6   72.14( 162)    0   1  |    0   1  |   74.05  145 |   74.18  142 |   73.49  146 |   71.28  170  HORIZON
 146  North Texas             =  73.91    6   5   72.53( 152)    0   1  |    0   2  |   73.82  146 |   74.08  144 |   73.99  140 |   76.14  122  AMERICAN
 147  New Mexico State        =  73.53    9   4   67.83( 279)    0   0  |    0   0  |   73.69  147 |   73.56  147 |   72.79  155 |   71.01  174  CUSA
 148  Elon                    =  73.41    6   5   69.94( 225)    0   0  |    0   2  |   73.67  148 |   73.26  148 |   72.58  156 |   70.76  178  CAA
 149  Chattanooga             =  73.32   10   3   66.30( 313)    0   0  |    1   0  |   73.42  149 |   72.93  153 |   73.63  144 |   75.16  130  SOCON
 150  Coastal Carolina        =  73.15    6   7   73.59( 127)    0   0  |    0   3  |   73.21  150 |   73.19  149 |   72.84  154 |   71.44  168  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 151  Ohio                    =  72.99    5   4   74.40( 110)    0   0  |    0   1  |   72.95  151 |   73.02  151 |   73.09  150 |   74.29  140  MAC
 152  Drexel                  =  72.94    7   5   69.75( 231)    0   0  |    0   1  |   72.81  154 |   73.11  150 |   73.17  149 |   73.11  150  CAA
 153  Central Arkansas        =  72.88    5   6   72.99( 141)    0   1  |    0   1  |   72.67  155 |   72.94  152 |   73.69  143 |   70.83  177  UAC
 154  UMBC                    =  72.76    7   6   68.62( 260)    0   1  |    0   1  |   72.87  153 |   72.73  155 |   72.32  158 |   70.64  180  AM. EAST
 155  Towson                  =  72.73    7   4   70.12( 221)    0   2  |    0   2  |   72.89  152 |   72.92  154 |   71.69  164 |   72.96  155  CAA
 156  Binghamton              =  72.43    7   7   75.31(  91)    0   0  |    0   1  |   72.48  159 |   72.51  156 |   72.05  160 |   73.86  143  AM. EAST
 157  Duquesne                =  72.41   11   3   68.40( 264)    0   1  |    0   1  |   72.55  158 |   72.06  158 |   72.47  157 |   77.93  103  A10
 158  VCU                     =  72.40    8   5   66.61( 307)    0   2  |    0   2  |   72.63  156 |   72.31  157 |   71.54  165 |   71.43  169  A10
 159  Vermont                 =  72.26    8   5   68.33( 267)    0   0  |    0   2  |   72.15  161 |   71.72  162 |   73.79  142 |   74.99  132  AM. EAST
 160  High Point              =  72.16    6   8   67.64( 287)    0   0  |    0   0  |   72.62  157 |   71.76  161 |   70.91  173 |   67.89  209  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 161  Sam Houston             =  72.12    5   3   74.54( 108)    0   0  |    0   1  |   72.03  162 |   71.90  160 |   72.90  152 |   76.29  121  CUSA
 162  Sacramento State        =  72.05    7   4   66.80( 302)    0   0  |    0   0  |   72.40  160 |   71.58  163 |   71.43  167 |   71.22  173  BIG WEST
 163  Austin Peay             =  71.94    6   6   67.81( 281)    0   0  |    0   0  |   71.97  163 |   71.95  159 |   71.77  162 |   69.10  189  UAC
 164  St. Thomas              =  71.54    5   6   74.21( 116)    0   1  |    0   1  |   71.93  164 |   71.35  166 |   70.23  182 |   71.23  172  SUMMIT
 165  New Mexico              =  71.49    4   7   74.72( 105)    0   0  |    0   1  |   71.47  166 |   71.41  164 |   71.71  163 |   71.48  167  MOUNTAIN WEST
 166  Furman                  =  71.48    7   6   66.14( 317)    0   0  |    0   0  |   71.66  165 |   71.10  168 |   71.43  166 |   67.17  218  SOCON
 167  East Tennessee State    =  71.25   10   4   64.30( 334)    0   1  |    0   2  |   71.29  168 |   71.33  167 |   70.95  170 |   73.07  151  SOCON
 168  South Dakota            =  71.24    5   7   68.39( 265)    0   0  |    0   0  |   71.24  169 |   71.39  165 |   70.92  171 |   68.04  207  SUMMIT
 169  Boise State             =  71.20    7   7   66.62( 306)    0   0  |    0   1  |   71.15  170 |   70.99  170 |   71.81  161 |   68.91  193  PAC-12
 170  UC Davis                =  71.14    4   9   74.93( 100)    0   0  |    0   0  |   71.38  167 |   71.05  169 |   70.29  180 |   69.07  190  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 171  Charlotte               =  71.06    5   7   73.10( 137)    0   0  |    0   0  |   70.88  174 |   70.92  171 |   72.13  159 |   71.72  164  AMERICAN
 172  Arkansas State          =  71.06    4  10   72.42( 156)    0   1  |    0   1  |   70.77  177 |   70.67  178 |   73.01  151 |   67.75  211  SUN BELT
 173  La Salle                =  70.93    5   7   75.55(  85)    0   1  |    0   1  |   70.97  171 |   70.88  173 |   70.85  174 |   73.04  152  A10
 174  William & Mary          =  70.92    6   3   68.32( 268)    0   0  |    0   1  |   70.94  172 |   70.83  175 |   70.98  169 |   73.73  144  CAA
 175  Idaho State             =  70.86    6   6   70.62( 202)    0   0  |    0   1  |   70.93  173 |   70.86  174 |   70.59  177 |   70.59  181  BIG SKY
 176  Radford                 =  70.82    6   6   76.25(  71)    0   2  |    0   3  |   70.88  175 |   70.82  176 |   70.54  178 |   73.72  145  BIG SOUTH
 177  Howard                  =  70.77    5  11   74.39( 111)    0   0  |    0   2  |   70.84  176 |   70.90  172 |   70.24  181 |   67.14  219  MEAC
 178  Northern Iowa           =  70.68    3  10   79.32(  45)    0   2  |    0   3  |   70.71  178 |   70.50  179 |   70.92  172 |   68.20  204  MVC
 179  Southern Utah           =  70.54    4   8   73.80( 123)    0   0  |    0   2  |   70.70  179 |   70.69  177 |   69.58  187 |   67.78  210  BIG SKY
 180  Hawai'i                 =  70.47    2  10   78.19(  51)    0   0  |    0   3  |   70.38  180 |   70.31  180 |   71.13  168 |   67.65  213  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 181  Holy Cross              =  70.28    5   8   75.48(  88)    0   0  |    0   0  |   70.33  181 |   70.24  182 |   70.11  183 |   70.35  182  PATRIOT
 182  App State               =  70.14    5   8   75.82(  81)    0   1  |    0   1  |   70.33  182 |   70.24  181 |   69.13  193 |   70.95  175  SUN BELT
 183  Eastern Kentucky        =  69.93    9   3   61.51( 349)    0   1  |    0   1  |   69.78  185 |   69.88  184 |   70.71  175 |   74.70  134  UAC
 184  Southern Illinois       =  69.91   10   5   66.05( 319)    0   0  |    0   1  |   69.93  183 |   70.01  183 |   69.65  185 |   70.92  176  MVC
 185  Providence              =  69.65    4  12   75.01(  96)    0   1  |    0   2  |   69.65  186 |   69.61  188 |   69.71  184 |   65.03  237  BIG EAST
 186  San Diego               =  69.62   10   5   66.03( 320)    0   0  |    0   1  |   69.78  184 |   69.70  186 |   68.82  200 |   70.71  179  WCC
 187  East Texas A&M          =  69.61    5   7   70.22( 215)    0   1  |    0   1  |   69.59  187 |   69.69  187 |   69.54  188 |   64.18  256  SOUTHLAND
 188  Saint Louis             =  69.58    7   9   71.00( 192)    0   0  |    0   0  |   69.59  188 |   69.84  185 |   69.04  195 |   68.23  203  A10
 189  Charleston              =  69.55    4   6   75.41(  90)    0   2  |    0   3  |   69.40  189 |   69.31  190 |   70.67  176 |   73.00  154  CAA
 190  Penn State              =  69.27    2  12   82.13(  18)    0   3  |    0   4  |   69.07  194 |   69.06  192 |   70.54  179 |   68.32  200  BIG TEN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 191  Navy                    =  69.26    6   7   75.49(  87)    0   1  |    0   3  |   69.23  190 |   69.18  191 |   69.49  190 |   73.66  146  PATRIOT
 192  Bradley                 =  69.22    7   8   72.07( 163)    0   0  |    0   2  |   69.21  192 |   69.36  189 |   69.03  196 |   71.54  166  MVC
 193  Maine                   =  69.09    6   8   77.03(  61)    0   2  |    0   4  |   69.06  195 |   69.06  193 |   69.29  191 |   72.94  157  AM. EAST
 194  Florida Atlantic        =  69.08    6   8   70.44( 210)    0   1  |    0   2  |   69.19  193 |   69.05  194 |   68.66  203 |   67.05  220  AMERICAN
 195  Robert Morris           =  69.02    7   6   70.98( 194)    0   0  |    0   2  |   69.03  196 |   69.04  195 |   68.92  197 |   71.27  171  HORIZON
 196  Fairleigh Dickinson     =  69.00    6   7   69.66( 233)    0   4  |    0   4  |   69.21  191 |   68.45  200 |   69.11  194 |   70.01  183  NEC
 197  Iona                    =  68.94    9   5   65.36( 327)    0   1  |    0   1  |   68.94  197 |   69.02  196 |   68.83  199 |   69.07  191  METRO
 198  Bowling Green           =  68.59    5   7   70.16( 217)    0   1  |    0   1  |   68.58  199 |   68.53  198 |   68.78  201 |   67.48  215  MAC
 199  Western Michigan        =  68.59    5   5   71.01( 191)    0   0  |    0   1  |   68.71  198 |   68.00  204 |   69.13  192 |   68.77  194  MAC
 200  Utah Valley             =  68.42    5   6   70.80( 196)    0   0  |    0   2  |   68.40  202 |   68.76  197 |   67.88  209 |   68.25  201  BIG WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 201  Air Force               =  68.38    5   8   68.64( 259)    0   0  |    0   0  |   68.44  201 |   68.48  199 |   67.94  207 |   66.98  222  MOUNTAIN WEST
 202  Montana                 =  68.32    4   6   79.51(  44)    0   0  |    0   2  |   68.48  200 |   68.43  201 |   67.46  212 |   69.67  187  BIG SKY
 203  Troy                    =  68.11    6   7   70.32( 212)    0   1  |    0   2  |   67.80  203 |   68.04  202 |   69.52  189 |   72.01  161  SUN BELT
 204  Georgia Southern        =  67.85    4  10   68.21( 272)    0   0  |    0   1  |   67.66  204 |   67.35  208 |   69.61  186 |   65.02  238  SUN BELT
 205  Drake                   =  67.66    7   8   69.20( 247)    0   1  |    0   2  |   67.42  206 |   67.96  205 |   68.10  205 |   68.11  206  MVC
 206  Pacific                 =  67.51    5   8   72.46( 153)    0   1  |    0   1  |   67.61  205 |   67.52  207 |   67.10  215 |   68.55  197  WCC
 207  Florida International   =  67.33    5   5   62.02( 343)    0   0  |    0   1  |   67.10  209 |   67.11  212 |   68.71  202 |   65.20  234  CUSA
 208  Seattle U               =  67.30    6   6   68.25( 269)    0   1  |    0   1  |   67.16  208 |   68.03  203 |   66.50  222 |   64.76  249  WCC
 209  Brown                   =  67.30    6   8   68.17( 274)    0   0  |    0   1  |   67.02  212 |   67.09  213 |   68.89  198 |   67.62  214  IVY
 210  Old Dominion            =  67.25    6   7   72.00( 165)    0   1  |    0   3  |   67.02  211 |   67.56  206 |   67.65  210 |   72.61  159  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 211  Delaware                =  67.08    4   7   72.74( 144)    0   1  |    0   3  |   67.04  210 |   67.19  209 |   67.01  218 |   63.65  263  CUSA
 212  Western Kentucky        =  67.04    4   6   69.28( 242)    0   1  |    0   1  |   67.22  207 |   67.18  210 |   66.00  227 |   64.55  250  CUSA
 213  Eastern Michigan        =  66.88    2   9   74.93(  99)    0   2  |    0   3  |   66.83  215 |   66.79  216 |   67.25  214 |   63.16  270  MAC
 214  Tarleton State          =  66.81    5   5   71.20( 186)    0   2  |    0   2  |   66.70  216 |   66.82  215 |   67.28  213 |   68.91  192  UAC
 215  Bryant                  =  66.79    9   3   60.79( 358)    0   0  |    0   0  |   66.62  217 |   67.05  214 |   67.01  219 |   69.79  186  AM. EAST
 216  Samford                 =  66.73    4   8   76.13(  73)    0   0  |    0   3  |   66.91  214 |   65.55  228 |   68.12  204 |   65.75  227  SOCON
 217  UNC Wilmington          =  66.72    6   3   62.41( 342)    0   0  |    0   1  |   66.92  213 |   67.11  211 |   65.18  238 |   65.10  235  CAA
 218  Stephen F. Austin       =  66.71    4   6   71.04( 190)    0   0  |    0   0  |   66.58  218 |   66.30  220 |   68.07  206 |   68.34  199  SOUTHLAND
 219  Akron                   =  66.45    5   7   75.14(  94)    0   2  |    0   3  |   66.54  219 |   66.54  219 |   65.90  229 |   68.24  202  MAC
 220  UAB                     =  66.28    5   6   65.27( 328)    0   0  |    0   1  |   66.07  223 |   66.58  218 |   66.61  221 |   66.24  223  AMERICAN


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 221  Purdue Fort Wayne       =  66.23    5   8   66.66( 305)    0   0  |    0   0  |   66.09  222 |   66.11  223 |   67.02  217 |   64.89  245  HORIZON
 222  Kansas City             =  66.16    4   9   74.86( 103)    0   2  |    0   2  |   66.21  220 |   66.03  225 |   66.19  224 |   64.77  248  SUMMIT
 223  Longwood                =  66.14    5   6   70.64( 200)    0   0  |    0   0  |   66.20  221 |   66.21  222 |   65.80  232 |   68.67  196  BIG SOUTH
 224  Detroit Mercy           =  65.90    6   8   67.56( 290)    0   3  |    0   3  |   66.02  224 |   66.08  224 |   65.02  241 |   63.20  269  HORIZON
 225  Western Illinois        =  65.88    5   5   68.45( 263)    0   2  |    0   2  |   65.21  231 |   66.79  217 |   67.05  216 |   71.90  162  OVC
 226  Loyola Chicago          =  65.87    5  10   75.01(  97)    0   0  |    0   1  |   65.72  225 |   65.72  226 |   66.79  220 |   68.00  208  A10
 227  McNeese                 =  65.78    5   8   69.59( 237)    0   1  |    0   1  |   65.45  227 |   65.41  231 |   67.88  208 |   68.17  205  SOUTHLAND
 228  St. Bonaventure         =  65.67    8   5   64.73( 331)    0   0  |    0   0  |   65.65  226 |   65.63  227 |   65.80  231 |   68.74  195  A10
 229  Southern                =  65.60    0  12   98.55(   2)    0   6  |    0   8  |   65.21  230 |   66.28  221 |   65.98  228 |   64.84  247  SWAC
 230  Weber State             =  65.45    5   5   66.35( 312)    0   0  |    0   1  |   65.38  228 |   65.43  229 |   65.84  230 |   66.14  224  BIG SKY


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 231  Lindenwood              =  65.37    3  11   70.99( 193)    0   1  |    0   1  |   64.92  235 |   65.27  232 |   67.48  211 |   63.89  260  OVC
 232  Yale                    =  65.20    8   4   61.25( 352)    0   0  |    0   0  |   65.28  229 |   64.98  234 |   65.30  235 |   65.97  226  IVY
 233  Hofstra                 =  65.09    5   4   66.24( 316)    0   0  |    0   0  |   65.04  233 |   65.12  233 |   65.22  236 |   67.66  212  CAA
 234  Nevada                  =  65.03    4  10   71.27( 183)    0   0  |    0   0  |   64.86  236 |   64.77  236 |   66.21  223 |   65.00  239  MOUNTAIN WEST
 235  Lamar                   =  64.96    5   7   67.53( 291)    0   0  |    0   0  |   64.84  237 |   64.81  235 |   65.76  233 |   65.38  232  SOUTHLAND
 236  North Florida           =  64.95    5   9   71.87( 168)    0   0  |    0   0  |   65.14  232 |   65.41  230 |   63.25  259 |   64.94  241  ATLANTIC SUN
 237  Wichita State           =  64.79    5   8   70.08( 222)    0   0  |    0   1  |   65.03  234 |   64.01  246 |   65.22  237 |   64.90  243  AMERICAN
 238  Milwaukee               =  64.55    4  10   73.25( 134)    0   1  |    0   2  |   64.71  238 |   64.69  237 |   63.58  254 |   63.71  262  HORIZON
 239  Denver                  =  64.54    5   8   72.68( 148)    0   1  |    0   2  |   64.27  242 |   64.30  242 |   66.16  225 |   67.24  217  WCC
 240  UTEP                    =  64.52    7   6   67.77( 284)    0   0  |    0   0  |   64.56  239 |   64.42  240 |   64.50  247 |   67.41  216  MOUNTAIN WEST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 241  Oral Roberts            =  64.51    2  10   79.68(  39)    0   2  |    0   4  |   64.21  243 |   64.51  238 |   65.75  234 |   61.97  280  SUMMIT
 242  Bucknell                =  64.45    4   9   66.85( 301)    0   0  |    0   0  |   64.39  240 |   64.44  239 |   64.71  245 |   59.25  298  PATRIOT
 243  Fordham                 =  64.45    6   7   61.51( 348)    0   1  |    0   1  |   64.18  244 |   64.14  244 |   66.15  226 |   62.09  277  A10
 244  Cleveland State         =  64.29    6   8   66.28( 314)    0   0  |    0   0  |   64.05  246 |   64.41  241 |   65.07  240 |   65.21  233  HORIZON
 245  Western Carolina        =  64.09    9   3   58.01( 363)    0   0  |    0   1  |   64.14  245 |   64.26  243 |   63.58  253 |   65.47  231  SOCON
 246  UAlbany                 =  63.95    9   6   63.91( 337)    0   1  |    0   2  |   63.76  248 |   63.87  247 |   64.89  244 |   69.92  184  AM. EAST
 247  North Alabama           =  63.94    6   5   61.35( 351)    0   1  |    0   3  |   63.90  247 |   64.07  245 |   63.89  251 |   65.60  228  UAC
 248  Cal State Fullerton     =  63.90    5   6   68.04( 277)    0   0  |    0   0  |   63.64  250 |   63.84  248 |   65.10  239 |   67.05  221  BIG WEST
 249  UT Arlington            =  63.87    4   7   66.26( 315)    0   1  |    0   1  |   64.39  241 |   63.07  260 |   63.13  260 |   62.71  273  UAC
 250  NJIT                    =  63.68    9   4   61.76( 346)    0   0  |    0   0  |   63.58  251 |   63.58  252 |   64.30  249 |   69.62  188  AM. EAST


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 251  North Carolina A&T      =  63.65    3   6   71.44( 176)    0   1  |    0   1  |   63.65  249 |   63.68  250 |   63.59  252 |   64.41  252  CAA
 252  West Georgia            =  63.64    7   5   60.27( 360)    0   0  |    0   2  |   63.55  252 |   63.16  258 |   64.92  243 |   64.93  242  UAC
 253  UT Rio Grande Valley    =  63.63    3  11   75.97(  76)    0   1  |    0   2  |   63.49  254 |   63.47  253 |   64.50  246 |   63.45  264  SOUTHLAND
 254  Nicholls                =  63.54    4   7   64.25( 336)    0   0  |    0   2  |   63.54  253 |   63.60  251 |   63.42  255 |   60.80  287  SOUTHLAND
 255  IU Indianapolis         =  63.47    4   9   69.90( 227)    0   0  |    0   0  |   63.33  256 |   63.35  254 |   64.26  250 |   61.89  281  HORIZON
 256  Incarnate Word          =  63.28    5   7   69.81( 229)    0   0  |    0   0  |   63.34  255 |   63.10  259 |   63.33  257 |   65.55  229  SOUTHLAND
 257  Oakland                 =  63.22    4   8   75.57(  84)    0   1  |    0   2  |   63.33  257 |   63.25  256 |   62.70  266 |   65.50  230  HORIZON
 258  New Hampshire           =  63.16    8   6   60.64( 359)    0   0  |    0   0  |   63.19  258 |   63.21  257 |   62.96  262 |   63.42  265  AM. EAST
 259  East Carolina           =  63.09    5   8   65.22( 329)    0   0  |    0   1  |   62.71  262 |   62.96  261 |   64.95  242 |   64.29  254  AMERICAN
 260  UL Monroe               =  63.08    2  12   75.07(  95)    0   1  |    0   3  |   62.85  261 |   62.95  263 |   64.36  248 |   62.46  274  SUN BELT


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 261  Louisiana               =  63.03    5   9   68.34( 266)    0   0  |    0   0  |   63.08  259 |   63.30  255 |   62.31  269 |   60.91  286  SUN BELT
 262  Siena                   =  62.95    8   7   63.45( 340)    0   0  |    0   1  |   62.85  260 |   63.76  249 |   61.84  275 |   64.88  246  METRO
 263  Indiana State           =  62.60    7   9   67.92( 278)    0   0  |    0   1  |   62.63  263 |   62.95  262 |   61.83  276 |   62.30  275  MVC
 264  Cal State Northridge    =  62.55    3   6   70.13( 220)    0   0  |    0   0  |   62.55  265 |   62.40  266 |   62.80  264 |   63.41  266  BIG WEST
 265  San José State          =  62.51    6   7   70.22( 216)    0   2  |    0   3  |   62.63  264 |   62.58  264 |   61.85  272 |   65.10  236  MOUNTAIN WEST
 266  Tennessee Tech          =  62.44    5   7   65.79( 321)    0   0  |    0   1  |   62.33  267 |   62.39  267 |   63.01  261 |   64.49  251  SOCON
 267  Sacred Heart            =  62.40    3   9   66.99( 296)    0   1  |    0   1  |   62.51  266 |   62.47  265 |   61.85  273 |   55.77  326  METRO
 268  UNC Greensboro          =  62.25    5   5   66.95( 298)    0   1  |    0   2  |   62.08  268 |   62.10  269 |   63.27  258 |   64.89  244  SOCON
 269  SIU Edwardsville        =  61.95    5   7   67.82( 280)    0   1  |    0   1  |   61.88  270 |   61.83  271 |   62.44  267 |   64.07  258  OVC
 270  Little Rock             =  61.94    3  10   76.60(  66)    0   2  |    0   3  |   61.64  271 |   62.18  268 |   62.77  265 |   64.33  253  UAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 271  Mercyhurst              =  61.91    3  10   68.79( 253)    0   2  |    0   2  |   61.94  269 |   61.88  270 |   61.84  274 |   56.06  324  NEC
 272  Alabama A&M             =  61.79    2   7   83.13(  13)    0   2  |    0   4  |   61.45  272 |   61.71  272 |   63.41  256 |   64.20  255  SWAC
 273  Norfolk State           =  61.48    4   9   81.47(  25)    0   1  |    0   5  |   61.33  273 |   61.50  273 |   62.11  270 |   69.81  185  MEAC
 274  Wofford                 =  61.22    5   6   69.24( 244)    0   1  |    0   2  |   60.94  277 |   61.27  275 |   62.34  268 |   65.99  225  SOCON
 275  Utah State              =  60.99    2  12   74.96(  98)    0   2  |    0   4  |   60.96  276 |   61.09  276 |   60.95  284 |   58.70  304  PAC-12
 276  Kent State              =  60.97    1  11   73.62( 126)    0   2  |    0   3  |   60.65  279 |   61.33  274 |   61.67  277 |   62.02  279  MAC
 277  Northern Arizona        =  60.96    2   9   78.42(  50)    0   1  |    0   3  |   61.04  274 |   60.94  278 |   60.63  286 |   63.34  268  BIG SKY
 278  Canisius                =  60.81    6   8   67.05( 295)    0   1  |    0   1  |   60.98  275 |   60.86  279 |   60.02  291 |   61.57  282  METRO
 279  Winthrop                =  60.73    4   9   69.38( 240)    0   0  |    0   2  |   60.57  282 |   60.86  280 |   61.14  282 |   60.00  292  BIG SOUTH
 280  South Carolina Upstate  =  60.69    7   5   60.90( 357)    0   0  |    0   1  |   60.79  278 |   60.77  281 |   60.09  290 |   62.77  272  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 281  Valparaiso              =  60.61    2  12   72.06( 164)    0   1  |    0   2  |   60.60  281 |   60.67  285 |   60.51  287 |   53.77  333  MVC
 282  Rider                   =  60.51    6   6   61.08( 355)    0   0  |    0   0  |   60.50  283 |   59.92  287 |   61.67  278 |   60.08  291  METRO
 283  Bethune-Cookman         =  60.51    5   7   67.80( 283)    0   0  |    0   3  |   60.63  280 |   60.71  283 |   59.63  292 |   59.07  301  SWAC
 284  Wyoming                 =  60.51    3  10   75.94(  77)    0   0  |    0   0  |   60.42  284 |   60.42  286 |   61.03  283 |   64.95  240  MOUNTAIN WEST
 285  Jacksonville State      =  60.48    2   7   65.67( 323)    0   0  |    0   0  |   60.11  288 |   60.74  282 |   61.60  279 |   59.96  293  CUSA
 286  Central Michigan        =  60.42    2   9   80.49(  32)    0   3  |    0   4  |   60.14  287 |   59.75  292 |   62.83  263 |   68.38  198  MAC
 287  Quinnipiac              =  60.31    3  10   66.79( 303)    0   0  |    0   1  |   60.25  285 |   59.59  293 |   61.93  271 |   62.06  278  METRO
 288  Dartmouth               =  60.17    5   7   64.47( 332)    0   0  |    0   1  |   60.24  286 |   60.70  284 |   58.92  299 |   61.03  285  IVY
 289  Lipscomb                =  60.10    2  10   73.05( 138)    0   1  |    0   2  |   59.87  290 |   59.87  289 |   61.51  280 |   59.16  300  ATLANTIC SUN
 290  Marist                  =  59.89    4  10   65.51( 325)    0   0  |    0   0  |   59.97  289 |   59.89  288 |   59.56  293 |   58.66  306  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 291  Southeast Missouri Stat =  59.87    4  11   75.16(  93)    0   2  |    0   2  |   59.81  291 |   59.33  296 |   61.15  281 |   64.00  259  OVC
 292  Hampton                 =  59.59    2   7   67.40( 293)    0   0  |    0   0  |   59.14  294 |   61.01  277 |   58.87  301 |   56.42  322  CAA
 293  Loyola Maryland         =  59.56    3   8   67.40( 292)    0   0  |    0   0  |   59.62  292 |   59.79  290 |   58.91  300 |   59.52  295  PATRIOT
 294  South Alabama           =  59.49    4  11   71.96( 166)    0   1  |    0   1  |   59.09  296 |   59.75  291 |   60.69  285 |   64.14  257  SUN BELT
 295  Eastern Illinois        =  59.18    2  14   76.90(  65)    0   1  |    0   2  |   59.36  293 |   58.99  299 |   58.75  303 |   56.15  323  OVC
 296  Northeastern            =  59.05    4   6   61.94( 344)    0   0  |    0   0  |   59.04  298 |   59.37  294 |   58.52  305 |   58.70  305  CAA
 297  Stetson                 =  59.05    2  13   71.90( 167)    0   1  |    0   3  |   59.06  297 |   58.95  300 |   59.18  294 |   57.74  312  ATLANTIC SUN
 298  Arkansas-Pine Bluff     =  59.04    2  10   75.84(  80)    0   0  |    0   1  |   59.02  299 |   59.10  298 |   59.03  297 |   57.25  314  SWAC
 299  Wright State            =  59.03    1  11   71.04( 189)    0   2  |    0   3  |   59.14  295 |   58.71  301 |   59.16  296 |   54.96  330  HORIZON
 300  Northern Kentucky       =  59.00    3  11   75.72(  82)    0   3  |    0   4  |   58.62  302 |   59.19  297 |   60.31  288 |   63.87  261  HORIZON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 301  Buffalo                 =  58.87    5   8   67.71( 285)    0   0  |    0   1  |   58.79  300 |   59.35  295 |   58.36  307 |   62.11  276  MAC
 302  Cal State Bakersfield   =  58.72    2  10   70.25( 214)    0   2  |    0   3  |   58.76  301 |   58.67  302 |   58.65  304 |   57.09  316  BIG WEST
 303  Georgia State           =  58.68    1  12   70.67( 199)    0   2  |    0   2  |   58.42  303 |   58.43  305 |   60.25  289 |   58.23  307  SUN BELT
 304  Northwestern State      =  58.35    3  10   71.84( 170)    0   2  |    0   3  |   58.16  304 |   58.45  304 |   59.01  298 |   60.21  290  SOUTHLAND
 305  Cornell                 =  58.16    5   8   62.87( 341)    0   1  |    0   1  |   58.10  305 |   58.27  306 |   58.23  309 |   59.73  294  IVY
 306  Campbell                =  58.14    2  12   70.61( 203)    0   1  |    0   2  |   57.98  307 |   57.96  308 |   59.17  295 |   59.01  303  CAA
 307  Northern Illinois       =  57.99    3  11   67.63( 288)    0   1  |    0   1  |   57.98  306 |   58.24  307 |   57.56  310 |   57.81  310  HORIZON
 308  Jackson State           =  57.47    1   9   76.93(  64)    0   0  |    0   2  |   57.62  308 |   57.47  310 |   56.81  316 |   56.82  319  SWAC
 309  UC Riverside            =  57.40    0  10   72.43( 155)    0   0  |    0   0  |   57.31  309 |   57.12  314 |   58.30  308 |   56.42  321  BIG WEST
 310  Maryland Eastern Shore  =  57.40    1  12   81.96(  20)    0   0  |    0   3  |   57.09  311 |   57.54  309 |   58.46  306 |   61.14  284  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 311  American University     =  57.24    1  10   71.59( 173)    0   0  |    0   1  |   57.23  310 |   57.30  311 |   57.15  313 |   53.36  335  PATRIOT
 312  Kennesaw State          =  57.17    2   9   69.73( 232)    0   0  |    0   2  |   56.77  313 |   57.20  313 |   58.81  302 |   59.44  296  CUSA
 313  Morehead State          =  57.05    0  13   70.45( 208)    0   3  |    0   3  |   57.07  312 |   57.25  312 |   56.60  319 |   53.34  336  OVC
 314  Omaha                   =  56.86    5   9   71.48( 174)    0   1  |    0   2  |   56.76  314 |   58.46  303 |   54.33  333 |   61.44  283  SUMMIT
 315  Tennessee State         =  56.83    4  10   74.06( 117)    0   3  |    0   4  |   56.75  315 |   56.84  315 |   57.13  315 |   60.61  288  OVC
 316  Saint Mary's            =  56.73    1  12   72.18( 159)    0   0  |    0   0  |   56.59  316 |   56.61  317 |   57.56  311 |   60.30  289  WCC
 317  UMass Lowell            =  56.24    7   7   59.16( 362)    0   0  |    0   0  |   55.96  321 |   56.62  316 |   56.72  317 |   58.02  308  AM. EAST
 318  Alabama State           =  56.13    1   8   71.25( 184)    0   0  |    0   2  |   55.93  322 |   55.96  320 |   57.25  312 |   55.39  327  SWAC
 319  Coppin State            =  56.11    2  13   77.28(  60)    0   2  |    0   3  |   56.21  317 |   56.08  319 |   55.75  323 |   59.21  299  MEAC
 320  Mercer                  =  56.08    7   5   59.82( 361)    0   0  |    0   1  |   56.06  318 |   56.24  318 |   55.83  322 |   63.11  271  SOCON


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 321  Boston University       =  56.06    3  10   61.68( 347)    0   0  |    0   0  |   55.87  323 |   55.91  322 |   57.15  314 |   54.58  331  PATRIOT
 322  Long Island University  =  55.90    2   9   69.81( 230)    0   0  |    0   0  |   55.97  320 |   55.76  324 |   55.90  321 |   56.00  325  NEC
 323  Cal Poly                =  55.86    3   7   71.85( 169)    0   2  |    0   2  |   55.82  324 |   55.80  323 |   56.15  320 |   59.44  297  BIG WEST
 324  Portland State          =  55.77    0  13   76.98(  62)    0   1  |    0   2  |   56.01  319 |   55.96  321 |   54.41  331 |   53.02  338  BIG SKY
 325  Houston Christian       =  55.56    3  10   70.88( 195)    0   0  |    0   2  |   55.37  325 |   55.42  326 |   56.67  318 |   56.92  318  SOUTHLAND
 326  New Haven               =  55.08    2  10   66.48( 310)    0   1  |    0   2  |   55.14  327 |   55.26  327 |   54.50  329 |   51.41  347  NEC
 327  Grambling               =  55.05    1  11   81.38(  26)    0   2  |    0   4  |   55.24  326 |   54.93  330 |   54.47  330 |   57.93  309  SWAC
 328  Manhattan               =  55.02    4   8   61.82( 345)    0   0  |    0   1  |   54.83  328 |   55.26  328 |   55.37  324 |   57.41  313  METRO
 329  UT Martin               =  54.83    4  10   73.19( 135)    0   1  |    0   3  |   54.41  332 |   55.69  325 |   55.00  327 |   63.37  267  OVC
 330  SE Louisiana            =  54.77    3  10   70.62( 201)    0   3  |    0   3  |   54.62  329 |   54.86  331 |   55.27  325 |   55.20  328  SOUTHLAND


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 331  Queens University       =  54.68    4   8   64.28( 335)    0   1  |    0   2  |   54.53  330 |   54.99  329 |   54.76  328 |   57.76  311  ATLANTIC SUN
 332  Utah Tech               =  54.58    2   9   70.36( 211)    0   0  |    0   0  |   54.51  331 |   54.47  332 |   55.10  326 |   59.06  302  BIG SKY
 333  North Dakota            =  53.82    2   6   68.23( 271)    0   1  |    0   1  |   53.70  334 |   53.79  333 |   54.34  332 |   56.96  317  SUMMIT
 334  Lafayette               =  53.51    1  10   64.96( 330)    0   0  |    0   2  |   53.74  333 |   52.71  334 |   54.04  334 |   51.52  346  PATRIOT
 335  Stonehill               =  52.83    1  12   71.07( 187)    0   2  |    0   2  |   52.80  335 |   52.48  335 |   53.62  335 |   51.76  344  NEC
 336  Le Moyne                =  52.57    3  10   70.13( 219)    0   2  |    0   3  |   52.57  336 |   52.05  336 |   53.54  336 |   52.62  341  NEC
 337  Saint Peter's           =  51.60    1  10   70.44( 209)    0   0  |    0   1  |   51.56  337 |   51.91  337 |   51.20  342 |   49.51  351  METRO
 338  Evansville              =  51.56    1  15   69.60( 236)    0   2  |    0   2  |   51.36  338 |   51.75  338 |   52.09  337 |   53.42  334  MVC
 339  Long Beach State        =  51.11    0  11   74.67( 106)    0   0  |    0   1  |   51.10  339 |   51.07  341 |   51.22  341 |   51.67  345  BIG WEST
 340  UNC Asheville           =  51.05    3   9   66.55( 309)    0   0  |    0   1  |   50.77  341 |   51.23  339 |   51.94  339 |   57.18  315  BIG SOUTH


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 341  Merrimack               =  50.91    0  13   70.46( 207)    0   0  |    0   1  |   50.70  343 |   50.80  342 |   52.01  338 |   53.18  337  METRO
 342  Texas A&M-Corpus Christ =  50.87    2   9   67.81( 282)    0   1  |    0   1  |   50.91  340 |   51.12  340 |   50.26  345 |   52.09  342  SOUTHLAND
 343  West Florida            =  50.78    3  10   63.71( 338)    0   0  |    0   0  |   50.71  342 |   50.54  343 |   51.48  340 |   52.93  339  ATLANTIC SUN
 344  Morgan State            =  49.71    0  15   80.87(  27)    0   2  |    0   4  |   49.77  344 |   49.27  345 |   50.26  346 |   46.90  357  MEAC
 345  Florida A&M             =  49.54    0   9   71.48( 175)    0   0  |    0   1  |   49.39  345 |   49.71  344 |   49.88  348 |   47.14  356  SWAC
 346  South Carolina State    =  49.30    6   9   61.18( 353)    0   0  |    0   2  |   49.28  346 |   48.88  347 |   50.17  347 |   54.32  332  MEAC
 347  Mount St. Mary's        =  49.21    3  11   69.22( 245)    0   2  |    0   3  |   48.93  347 |   48.95  346 |   50.90  343 |   56.52  320  METRO
 348  Colgate                 =  49.07    2   8   61.38( 350)    0   0  |    0   0  |   48.92  348 |   48.74  348 |   50.30  344 |   52.80  340  PATRIOT
 349  Gardner-Webb            =  48.29    0  14   68.14( 275)    0   1  |    0   3  |   48.14  349 |   48.54  349 |   48.47  350 |   47.29  355  BIG SOUTH
 350  North Carolina Central  =  48.04    1  14   71.38( 179)    0   2  |    0   3  |   47.63  351 |   48.49  350 |   48.94  349 |   51.33  349  MEAC


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 351  Presbyterian            =  47.66    0  11   69.00( 250)    0   0  |    0   0  |   47.75  350 |   47.79  351 |   47.00  352 |   40.79  362  BIG SOUTH
 352  Central Connecticut     =  47.15    3  11   66.45( 311)    0   0  |    0   0  |   47.50  352 |   46.63  352 |   46.61  354 |   51.36  348  NEC
 353  Bellarmine              =  46.06    0  12   74.89( 102)    0   2  |    0   2  |   46.03  353 |   46.00  354 |   46.27  356 |   39.38  363  ATLANTIC SUN
 354  Alcorn State            =  45.87    0   8   87.51(   6)    0   2  |    0   4  |   45.65  354 |   45.90  355 |   46.79  353 |   54.98  329  SWAC
 355  Delaware State          =  45.71    1  11   73.77( 124)    0   0  |    0   1  |   45.32  355 |   46.42  353 |   46.06  357 |   52.05  343  MEAC
 356  Chicago State           =  45.65    1  13   71.43( 177)    0   1  |    0   2  |   45.22  356 |   45.74  356 |   47.34  351 |   48.51  353  NEC
 357  Texas Southern          =  45.51    0  13   81.88(  22)    0   3  |    0   3  |   45.16  357 |   45.73  357 |   46.59  355 |   49.50  352  SWAC
 358  Charleston Southern     =  44.26    1  13   69.65( 234)    0   0  |    0   0  |   43.95  358 |   44.42  358 |   45.26  358 |   51.21  350  BIG SOUTH
 359  Prairie View A&M        =  42.77    0   7   79.78(  38)    0   1  |    0   1  |   42.66  359 |   42.57  359 |   43.63  359 |   43.40  359  SWAC
 360  Niagara                 =  41.60    1  11   64.33( 333)    0   1  |    0   1  |   41.32  360 |   41.88  360 |   42.31  360 |   44.36  358  METRO


2026-27 Women's College Basketball (Sagarin method)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.26]                                               [  3.25]       [  3.24]       [  3.34]       [  2.92]
 361  LSU New Orleans         =  40.51    0  14   68.78( 254)    0   0  |    0   1  |   39.99  361 |   41.05  361 |   41.71  361 |   43.08  360  SOUTHLAND
 362  Mississippi Valley Stat =  39.41    0  14   68.77( 255)    0   0  |    0   1  |   38.58  362 |   40.50  362 |   40.96  362 |   41.84  361  SWAC
 363  Wagner                  =  38.08    0  10   73.96( 119)    0   0  |    0   2  |   37.31  363 |   38.68  363 |   40.28  363 |   48.47  354  NEC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         97.60     16   South Carolina
   2  BIG TEN                     96.98     18   Michigan
   3  ACC                         90.09     18   Duke
   4  BIG 12                      89.09     16   TCU
   5  BIG EAST                    84.61     11   UConn
   6  PAC-12                      75.85      9   Oregon State
   7  A10                         75.10     14   Rhode Island
   8  IVY                         74.86      8   Columbia
   9  AMERICAN                    74.50     13   South Florida
  10  WCC                         71.37     10   Portland
  11  BIG SKY                     70.40     11   Montana State
  12  SUN BELT                    70.32     14   James Madison
  13  MVC                         70.10     11   Murray State
  14  MAC                         69.98     12   Miami (OH)
  15  CUSA                        69.89     10   Missouri State
  16  MOUNTAIN WEST               69.42     10   UNLV
  17  SUMMIT                      68.93      8   South Dakota State
  18  UAC                         68.68      9   Abilene Christian
  19  CAA                         67.87     13   Monmouth
  20  AM. EAST                    66.71      9   UMBC
  21  HORIZON                     66.24     12   Green Bay
  22  BIG WEST                    66.05     12   UC Santa Barbara
  23  SOCON                       65.43      9   Chattanooga
  24  PATRIOT                     63.33     10   Army
  25  OVC                         61.99      9   Southern Indiana
  26  ATLANTIC SUN                60.54      8   Jacksonville
  27  SOUTHLAND                   59.80     12   East Texas A&M
  28  METRO                       59.55     13   Fairfield
  29  BIG SOUTH                   57.98      9   High Point
  30  MEAC                        54.82      8   Howard
  31  SWAC                        53.22     12   Southern
  32  NEC                         53.13      9   Fairleigh Dickinson
```
