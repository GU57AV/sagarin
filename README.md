# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- [OLRE, Brady West's NCAA tournament rating (expected tournament wins), revived](docs/OLRE.md)
- [Injury adjustment: a team's rating without a player, from the player ratings](docs/INJURY.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-12. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 12 Saturday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 4.01 = 9.0 points. The chance of winning is about
NORMDIST(margin / 11.4): favoured by 9.0, the home team wins 79% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
   1  Illinois                = 103.84   10   1   74.38(  94)    2   1  |    3   1  |  104.24    1 |  103.65    1 |  102.46    1 |   94.84    3  BIG TEN
   2  Houston                 =  96.93   11   0   75.15(  74)    3   0  |    3   0  |   97.06    2 |   97.10    2 |   96.05    2 |   96.17    1  BIG 12
   3  Vanderbilt              =  95.76   11   0   71.19( 205)    0   0  |    1   0  |   95.88    3 |   95.86    3 |   95.05    4 |   92.71    6  SEC
   4  Duke                    =  95.70    8   2   78.03(  37)    2   2  |    3   2  |   95.83    4 |   95.40    4 |   95.68    3 |   94.99    2  ACC
   5  Utah State              =  95.10   10   1   70.36( 224)    1   0  |    3   0  |   95.22    5 |   95.09    5 |   94.62    6 |   88.72   18  PAC-12
   6  Arizona                 =  94.49    9   2   79.75(  20)    1   2  |    3   2  |   94.48    6 |   94.44    6 |   94.64    5 |   94.13    4  BIG 12
   7  Kansas                  =  93.07    9   2   78.77(  28)    1   2  |    1   2  |   93.30    7 |   93.04    7 |   92.11    7 |   89.89   12  BIG 12
   8  Miami                   =  92.37    9   3   72.78( 146)    3   2  |    3   3  |   92.62    8 |   92.06   10 |   91.89   10 |   86.75   26  ACC
   9  Florida                 =  92.15    9   2   78.67(  30)    2   2  |    3   2  |   92.19   10 |   92.16    8 |   91.91    9 |   93.49    5  SEC
  10  St. John's              =  92.09   10   2   74.97(  79)    2   1  |    2   2  |   92.28    9 |   91.91   11 |   91.62   11 |   90.13   10  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
  11  UConn                   =  92.00    7   3   80.47(  17)    2   3  |    3   3  |   92.11   11 |   92.07    9 |   91.38   12 |   90.32    9  BIG EAST
  12  Iowa State              =  91.21    7   3   75.98(  64)    0   1  |    3   2  |   91.08   14 |   91.09   14 |   91.98    8 |   89.46   15  BIG 12
  13  Texas Tech              =  91.04    8   1   70.70( 219)    1   0  |    2   1  |   91.14   13 |   91.13   13 |   90.44   13 |   89.49   14  BIG 12
  14  UCLA                    =  90.97    9   1   73.11( 134)    2   0  |    2   1  |   91.22   12 |   91.15   12 |   89.60   20 |   88.35   19  BIG TEN
  15  Texas                   =  90.63   11   0   68.97( 271)    1   0  |    4   0  |   90.80   15 |   90.74   15 |   89.72   19 |   90.37    8  SEC
  16  Nebraska                =  90.57   10   1   74.81(  81)    0   0  |    0   1  |   90.69   16 |   90.59   16 |   90.02   17 |   89.72   13  BIG TEN
  17  BYU                     =  90.48    9   2   75.40(  70)    0   1  |    1   2  |   90.51   18 |   90.55   17 |   90.21   14 |   87.48   23  BIG 12
  18  Gonzaga                 =  90.42    6   4   79.74(  21)    0   1  |    2   2  |   90.61   17 |   90.20   20 |   90.05   16 |   86.66   27  PAC-12
  19  Michigan State          =  90.28   10   1   73.81( 113)    1   0  |    3   1  |   90.32   19 |   90.36   18 |   89.96   18 |   92.23    7  BIG TEN
  20  Virginia                =  89.82   10   1   71.56( 186)    0   0  |    2   0  |   89.95   20 |   89.86   21 |   89.23   21 |   88.94   17  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
  21  Michigan                =  89.74    7   5   79.55(  24)    0   2  |    2   2  |   89.43   22 |   90.29   19 |   90.06   15 |   89.28   16  BIG TEN
  22  Texas A&M               =  89.62   10   1   72.02( 167)    0   0  |    4   0  |   89.93   21 |   89.26   22 |   89.02   22 |   86.91   25  SEC
  23  Alabama                 =  88.47    7   4   81.16(  15)    1   3  |    2   4  |   88.44   24 |   88.65   23 |   88.25   23 |   87.79   22  SEC
  24  Indiana                 =  88.32   12   0   71.98( 170)    0   0  |    2   0  |   88.43   25 |   88.23   24 |   88.00   24 |   90.03   11  BIG TEN
  25  West Virginia           =  88.31    8   2   76.65(  57)    0   2  |    2   2  |   88.58   23 |   88.03   26 |   87.66   26 |   85.37   32  BIG 12
  26  Louisville              =  88.08    7   4   82.11(  13)    2   2  |    3   2  |   88.05   27 |   88.19   25 |   87.97   25 |   88.18   20  ACC
  27  Marquette               =  87.76    8   4   71.26( 202)    0   3  |    0   3  |   88.16   26 |   87.20   31 |   87.11   29 |   79.34   81  BIG EAST
  28  Auburn                  =  87.62    6   3   74.66(  87)    0   2  |    0   2  |   87.68   29 |   87.62   28 |   87.32   28 |   83.51   50  SEC
  29  Ole Miss                =  87.48    9   1   70.29( 227)    1   1  |    1   1  |   87.67   30 |   87.72   27 |   86.20   34 |   84.73   37  SEC
  30  TCU                     =  87.29    9   2   72.90( 142)    1   1  |    2   1  |   87.37   31 |   87.41   30 |   86.75   32 |   85.45   31  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
  31  USC                     =  87.28   10   1   74.84(  80)    0   1  |    0   1  |   87.73   28 |   86.95   33 |   85.96   35 |   85.16   34  BIG TEN
  32  Iowa                    =  87.25    6   4   76.46(  58)    0   2  |    1   2  |   87.29   32 |   87.42   29 |   86.77   31 |   84.22   42  BIG TEN
  33  LSU                     =  86.74   10   0   69.94( 237)    1   0  |    2   0  |   86.93   34 |   86.96   32 |   85.50   39 |   86.51   28  SEC
  34  Baylor                  =  86.66    7   3   73.28( 128)    1   2  |    1   3  |   86.78   35 |   86.85   34 |   85.81   37 |   83.57   49  BIG 12
  35  Tennessee               =  86.65    8   3   78.30(  33)    2   0  |    3   3  |   86.63   36 |   86.81   35 |   86.48   33 |   88.15   21  SEC
  36  Purdue                  =  86.63    6   6   78.01(  38)    0   2  |    1   3  |   86.57   37 |   86.28   38 |   87.57   27 |   83.51   51  BIG TEN
  37  Oklahoma State          =  86.59    8   3   74.44(  92)    0   1  |    1   2  |   86.98   33 |   86.31   37 |   85.46   40 |   81.48   60  BIG 12
  38  Arkansas                =  86.48    7   3   71.34( 199)    0   3  |    1   3  |   86.39   38 |   86.46   36 |   86.88   30 |   87.04   24  SEC
  39  Cincinnati              =  86.13    9   1   72.06( 165)    0   0  |    1   1  |   86.21   39 |   86.22   39 |   85.61   38 |   85.35   33  BIG 12
  40  Ohio State              =  85.93    6   5   76.84(  53)    1   3  |    1   3  |   85.95   40 |   85.91   40 |   85.88   36 |   83.04   53  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
  41  Saint Mary's            =  85.71    8   4   77.43(  44)    1   1  |    2   2  |   85.86   41 |   85.78   41 |   84.97   43 |   84.24   41  WCC
  42  San Diego State         =  85.60    8   2   73.79( 115)    0   2  |    0   2  |   85.69   42 |   85.63   42 |   85.16   42 |   83.63   48  PAC-12
  43  North Carolina          =  85.38    7   3   74.64(  88)    0   1  |    0   3  |   85.40   43 |   85.36   43 |   85.30   41 |   84.04   45  ACC
  44  NC State                =  84.98    9   2   68.93( 273)    0   0  |    1   1  |   84.99   45 |   85.02   44 |   84.85   44 |   84.75   36  ACC
  45  Saint Louis             =  84.68    7   4   74.41(  93)    0   0  |    0   1  |   85.04   44 |   83.90   48 |   84.59   45 |   82.95   54  A10
  46  SMU                     =  84.09   10   2   68.36( 298)    0   1  |    1   2  |   84.30   46 |   83.43   51 |   84.42   46 |   84.91   35  ACC
  47  Florida State           =  84.04    8   3   68.91( 275)    0   2  |    0   3  |   84.13   48 |   84.11   45 |   83.49   50 |   80.78   67  ACC
  48  Seton Hall              =  83.98   10   1   71.73( 183)    0   1  |    1   1  |   83.96   50 |   83.95   46 |   84.10   47 |   86.22   29  BIG EAST
  49  Minnesota               =  83.83    7   4   78.09(  35)    0   2  |    2   3  |   84.05   49 |   83.92   47 |   82.71   56 |   81.20   65  BIG TEN
  50  Georgia                 =  83.70    7   3   74.14( 100)    0   1  |    1   2  |   83.68   52 |   83.56   50 |   84.04   48 |   84.69   38  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
  51  Missouri                =  83.64    7   4   69.22( 259)    0   2  |    1   3  |   84.14   47 |   83.14   55 |   82.41   58 |   79.81   76  SEC
  52  Creighton               =  83.50    8   3   81.64(  14)    3   1  |    5   2  |   83.74   51 |   83.09   57 |   83.21   52 |   84.06   44  BIG EAST
  53  Wake Forest             =  83.37    8   3   69.28( 257)    0   1  |    0   2  |   83.37   53 |   83.37   53 |   83.33   51 |   80.35   72  ACC
  54  Kentucky                =  83.27    8   3   73.22( 131)    1   2  |    2   2  |   83.20   56 |   83.13   56 |   83.83   49 |   86.04   30  SEC
  55  Xavier                  =  83.19    9   3   69.54( 246)    1   1  |    1   3  |   83.31   54 |   83.42   52 |   82.24   61 |   80.21   74  BIG EAST
  56  New Mexico              =  83.16    7   2   71.79( 181)    1   0  |    2   0  |   83.24   55 |   83.28   54 |   82.59   57 |   83.67   47  MOUNTAIN WEST
  57  Pittsburgh              =  82.99   10   1   75.08(  76)    0   1  |    0   1  |   83.07   57 |   83.56   49 |   81.59   70 |   83.98   46  ACC
  58  VCU                     =  82.86    8   2   71.09( 209)    0   0  |    0   0  |   82.84   58 |   82.84   58 |   82.97   53 |   83.48   52  A10
  59  Providence              =  82.74    8   4   73.14( 133)    0   3  |    0   3  |   82.78   59 |   82.64   60 |   82.78   55 |   80.64   69  BIG EAST
  60  High Point              =  82.56   11   0   68.55( 291)    0   0  |    1   0  |   82.61   61 |   82.55   61 |   82.39   59 |   84.14   43  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
  61  Villanova               =  82.54    8   3   74.25(  96)    1   1  |    1   1  |   82.47   65 |   82.54   62 |   82.83   54 |   84.68   39  BIG EAST
  62  Wichita State           =  82.52    8   2   73.94( 109)    0   0  |    0   1  |   82.65   60 |   82.46   64 |   82.11   63 |   82.35   55  AMERICAN
  63  Notre Dame              =  82.43   10   3   72.97( 137)    0   2  |    2   3  |   82.54   62 |   82.54   63 |   81.75   69 |   82.14   57  ACC
  64  Virginia Tech           =  82.43    8   3   71.77( 182)    0   1  |    1   3  |   82.49   63 |   82.64   59 |   81.75   67 |   81.61   59  ACC
  65  DePaul                  =  82.32    8   3   70.91( 214)    0   0  |    1   2  |   82.48   64 |   82.41   65 |   81.46   72 |   79.69   79  BIG EAST
  66  Grand Canyon            =  82.24   10   1   69.91( 239)    0   0  |    1   1  |   82.36   66 |   82.21   67 |   81.79   66 |   84.27   40  MOUNTAIN WEST
  67  Murray State            =  82.06   11   1   67.03( 330)    0   0  |    0   1  |   82.13   68 |   82.24   66 |   81.40   73 |   80.52   70  MVC
  68  Nevada                  =  82.06    8   2   72.94( 139)    0   0  |    1   0  |   82.11   69 |   82.10   68 |   81.75   68 |   81.47   61  MOUNTAIN WEST
  69  George Washington       =  81.94    9   2   64.69( 360)    0   0  |    0   0  |   82.16   67 |   81.66   72 |   81.58   71 |   78.42   86  A10
  70  Wisconsin               =  81.93    6   5   74.45(  91)    0   0  |    0   3  |   81.91   70 |   81.73   71 |   82.36   60 |   81.63   58  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
  71  Boise State             =  81.87    7   3   72.32( 157)    0   1  |    0   1  |   81.80   71 |   82.04   69 |   81.85   64 |   80.35   71  PAC-12
  72  South Florida           =  81.78    8   3   69.54( 247)    0   0  |    1   0  |   81.79   72 |   81.74   70 |   81.80   65 |   81.31   62  AMERICAN
  73  UCF                     =  81.66    7   4   72.51( 150)    0   2  |    1   2  |   81.58   74 |   81.57   73 |   82.17   62 |   80.27   73  BIG 12
  74  Wyoming                 =  81.47    7   3   71.83( 180)    0   0  |    0   1  |   81.65   73 |   81.39   74 |   80.85   77 |   78.05   89  MOUNTAIN WEST
  75  Syracuse                =  81.34    8   2   66.16( 338)    0   2  |    0   2  |   81.55   75 |   80.83   77 |   81.36   74 |   80.76   68  ACC
  76  Santa Clara             =  80.95    8   4   74.14( 101)    0   0  |    0   0  |   80.93   77 |   80.96   75 |   81.02   76 |   82.17   56  WCC
  77  California              =  80.88    8   3   71.55( 188)    0   2  |    1   3  |   80.94   76 |   80.89   76 |   80.61   79 |   81.26   64  ACC
  78  Arizona State           =  80.74    8   2   68.20( 304)    0   0  |    0   1  |   80.73   79 |   80.80   78 |   80.69   78 |   80.84   66  BIG 12
  79  Mississippi State       =  80.64    7   4   73.68( 117)    0   0  |    0   1  |   80.83   78 |   80.76   79 |   79.61   84 |   77.40   94  SEC
  80  Rutgers                 =  80.52    6   4   74.50(  90)    1   2  |    1   3  |   80.64   81 |   80.68   80 |   79.75   81 |   77.42   93  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
  81  Oregon                  =  80.50    5   5   76.91(  52)    0   3  |    0   4  |   80.65   80 |   80.59   81 |   79.66   82 |   77.08   97  BIG TEN
  82  Stanford                =  80.31    7   4   72.33( 156)    0   1  |    0   2  |   80.29   82 |   80.22   82 |   80.61   80 |   79.17   82  ACC
  83  Oklahoma                =  80.10    7   4   69.22( 260)    0   0  |    2   0  |   79.89   84 |   80.07   84 |   81.05   75 |   79.78   78  SEC
  84  Oregon State            =  79.98   11   0   65.71( 346)    0   0  |    0   0  |   80.21   83 |   80.12   83 |   78.73   90 |   78.97   83  PAC-12
  85  Colorado                =  79.73    5   5   73.90( 111)    0   0  |    0   1  |   79.77   85 |   79.75   86 |   79.51   86 |   76.91   99  BIG 12
  86  Butler                  =  79.53    6   5   72.17( 163)    0   1  |    0   2  |   79.57   86 |   79.81   85 |   78.84   88 |   77.29   95  BIG EAST
  87  Tulsa                   =  79.30    6   3   69.08( 266)    0   0  |    0   0  |   79.26   88 |   79.26   89 |   79.54   85 |   78.54   85  AMERICAN
  88  Memphis                 =  79.29    7   4   80.17(  18)    1   1  |    2   2  |   79.56   87 |   79.29   88 |   78.15   94 |   79.79   77  AMERICAN
  89  Washington              =  79.16    6   4   71.26( 203)    0   1  |    0   2  |   79.10   90 |   79.05   91 |   79.65   83 |   79.91   75  BIG TEN
  90  South Carolina          =  79.06    9   1   67.12( 326)    0   0  |    1   1  |   79.14   89 |   79.08   90 |   78.67   91 |   81.29   63  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
  91  Georgetown              =  78.95    8   3   67.34( 320)    0   2  |    0   3  |   78.97   91 |   78.97   92 |   78.79   89 |   79.56   80  BIG EAST
  92  Seattle U               =  78.76    7   3   68.37( 297)    0   0  |    0   0  |   78.36   94 |   79.75   87 |   78.62   92 |   75.29  116  WCC
  93  Davidson                =  78.61   10   2   68.41( 295)    0   0  |    0   0  |   78.71   92 |   78.51   93 |   78.35   93 |   77.85   91  A10
  94  Maryland                =  78.38    5   6   77.33(  45)    0   2  |    1   4  |   78.62   93 |   78.11   98 |   77.86   96 |   75.36  115  BIG TEN
  95  Clemson                 =  78.27    5   6   71.91( 174)    0   0  |    0   3  |   78.17   98 |   78.17   97 |   78.88   87 |   77.80   92  ACC
  96  George Mason            =  78.18    9   2   63.22( 365)    0   0  |    0   0  |   78.22   97 |   78.22   95 |   77.96   95 |   77.00   98  A10
  97  Texas State             =  78.03   11   1   67.24( 321)    0   1  |    0   1  |   78.24   95 |   78.19   96 |   76.86  102 |   76.57  102  PAC-12
  98  Wright State            =  78.03    6   3   71.95( 172)    0   0  |    0   0  |   78.23   96 |   78.25   94 |   76.77  104 |   75.07  117  HORIZON
  99  Illinois State          =  77.61    4   5   73.41( 124)    0   0  |    0   2  |   77.58  100 |   77.67   99 |   77.62   98 |   74.98  120  MVC
 100  UC Santa Barbara        =  77.44    7   1   67.72( 312)    0   0  |    0   0  |   77.60   99 |   77.55  100 |   76.58  105 |   76.01  108  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 101  Akron                   =  77.36    4   3   69.04( 270)    0   0  |    0   0  |   77.31  102 |   77.26  102 |   77.78   97 |   76.23  107  MAC
 102  Boston College          =  77.30    9   3   68.25( 303)    0   0  |    0   2  |   77.39  101 |   77.35  101 |   76.80  103 |   76.48  104  ACC
 103  Colorado State          =  76.91    8   4   73.22( 130)    0   1  |    0   1  |   76.82  103 |   77.10  103 |   76.95  101 |   78.40   87  PAC-12
 104  McNeese                 =  76.84    5   2   68.96( 272)    0   0  |    0   0  |   76.79  105 |   76.81  104 |   77.10  100 |   78.59   84  SOUTHLAND
 105  Sam Houston             =  76.66    3   6   82.39(  11)    0   2  |    0   2  |   76.80  104 |   76.56  106 |   76.22  106 |   74.51  128  CUSA
 106  Dayton                  =  76.59    5   6   71.15( 207)    0   0  |    0   2  |   76.43  106 |   76.68  105 |   77.15   99 |   74.57  127  A10
 107  St. Bonaventure         =  76.22    8   3   69.16( 262)    0   0  |    0   0  |   76.31  107 |   76.27  107 |   75.74  110 |   75.57  112  A10
 108  UNLV                    =  76.19    6   5   75.88(  65)    0   1  |    0   3  |   76.20  108 |   76.19  109 |   76.12  108 |   76.44  105  MOUNTAIN WEST
 109  UC Irvine               =  76.15    5   3   71.61( 185)    0   0  |    0   0  |   76.12  109 |   76.21  108 |   76.14  107 |   75.38  114  BIG WEST
 110  Western Kentucky        =  75.96    5   4   75.30(  72)    0   1  |    0   1  |   76.09  110 |   76.00  110 |   75.36  116 |   74.41  129  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 111  Kansas State            =  75.65    5   6   76.79(  54)    0   3  |    0   4  |   75.70  111 |   75.45  113 |   75.81  109 |   76.27  106  BIG 12
 112  Miami (OH)              =  75.59    6   2   70.07( 232)    0   0  |    0   0  |   75.65  112 |   75.61  111 |   75.34  117 |   78.09   88  MAC
 113  UNC Wilmington          =  75.55    9   1   69.12( 264)    0   0  |    0   0  |   75.53  113 |   75.58  112 |   75.57  113 |   77.86   90  CAA
 114  Stephen F. Austin       =  75.31    6   3   70.82( 217)    0   0  |    0   1  |   75.28  114 |   75.24  115 |   75.53  114 |   76.88  100  SOUTHLAND
 115  Northwestern            =  75.18    5   6   74.09( 103)    0   2  |    0   2  |   75.02  117 |   75.33  114 |   75.59  112 |   76.55  103  BIG TEN
 116  Pacific                 =  75.11    6   4   70.21( 230)    0   0  |    0   0  |   75.06  116 |   75.09  116 |   75.40  115 |   74.89  123  WCC
 117  Rhode Island            =  75.01    8   2   65.24( 352)    0   0  |    0   0  |   75.13  115 |   75.05  117 |   74.41  121 |   75.02  118  A10
 118  Belmont                 =  74.99    5   4   71.86( 177)    0   0  |    0   0  |   74.86  119 |   74.88  119 |   75.73  111 |   76.79  101  MVC
 119  Saint Joseph's          =  74.93    7   2   68.82( 281)    0   0  |    0   0  |   74.91  118 |   74.90  118 |   75.08  118 |   77.09   96  A10
 120  Charlotte               =  74.49    8   2   69.60( 244)    0   0  |    0   1  |   74.58  120 |   74.58  120 |   73.95  126 |   75.82  109  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 121  Washington State        =  74.45    4   8   76.30(  59)    0   1  |    0   1  |   74.46  121 |   74.44  122 |   74.45  120 |   71.79  161  PAC-12
 122  Montana State           =  74.34    3   6   79.39(  26)    0   2  |    0   3  |   74.39  122 |   74.55  121 |   73.74  129 |   72.58  150  BIG SKY
 123  Utah Valley             =  74.23    5   4   71.90( 175)    0   0  |    0   0  |   74.19  125 |   74.35  123 |   74.18  123 |   75.67  110  BIG WEST
 124  Penn State              =  74.16    7   4   68.80( 283)    0   2  |    0   2  |   74.33  123 |   74.29  124 |   73.20  138 |   75.40  113  BIG TEN
 125  San Diego               =  74.12    8   3   70.36( 225)    0   0  |    0   1  |   74.23  124 |   74.13  125 |   73.61  131 |   74.17  134  WCC
 126  Richmond                =  73.98    7   4   70.75( 218)    0   0  |    0   0  |   74.09  126 |   73.91  126 |   73.60  132 |   74.05  135  A10
 127  Southern Illinois       =  73.90    5   5   68.88( 277)    0   0  |    0   0  |   73.85  127 |   73.84  128 |   74.24  122 |   71.44  163  MVC
 128  Florida Atlantic        =  73.89    5   4   72.34( 155)    0   0  |    0   0  |   73.85  128 |   73.84  127 |   74.17  124 |   74.57  126  AMERICAN
 129  Hawai'i                 =  73.78    5   3   69.57( 245)    0   0  |    0   0  |   73.63  131 |   73.71  131 |   74.53  119 |   74.63  124  MOUNTAIN WEST
 130  Liberty                 =  73.77    4   4   73.58( 121)    0   0  |    0   0  |   73.75  130 |   73.72  130 |   73.97  125 |   73.88  138  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 131  North Texas             =  73.77    6   3   70.06( 233)    0   0  |    0   0  |   73.76  129 |   73.80  129 |   73.77  128 |   74.93  122  AMERICAN
 132  Siena                   =  73.58    9   3   69.49( 251)    0   1  |    0   2  |   73.45  133 |   73.71  132 |   73.87  127 |   75.00  119  METRO
 133  St. Thomas              =  73.46    6   7   69.17( 261)    0   0  |    0   1  |   73.51  132 |   73.23  135 |   73.64  130 |   70.78  180  SUMMIT
 134  Furman                  =  73.29    8   2   67.75( 309)    0   0  |    0   0  |   73.36  134 |   73.35  133 |   72.91  142 |   74.04  136  SOCON
 135  Central Arkansas        =  73.23    4   4   82.62(  10)    0   1  |    0   4  |   73.28  135 |   73.26  134 |   72.96  141 |   74.57  125  UAC
 136  UIC                     =  73.21    6   3   66.66( 332)    0   0  |    0   1  |   73.16  136 |   73.13  137 |   73.56  133 |   74.93  121  MVC
 137  Portland State          =  73.11    5   4   75.28(  73)    0   0  |    0   1  |   73.03  138 |   73.23  136 |   73.24  137 |   74.26  132  BIG SKY
 138  Duquesne                =  73.03    7   3   64.84( 356)    0   0  |    0   0  |   72.98  141 |   72.97  138 |   73.34  135 |   73.70  140  A10
 139  Utah                    =  72.99    4   5   70.27( 228)    0   0  |    0   1  |   72.88  143 |   72.97  139 |   73.50  134 |   72.94  149  BIG 12
 140  Kennesaw State          =  72.98    6   3   67.17( 324)    0   1  |    0   1  |   73.01  139 |   72.76  143 |   73.26  136 |   73.30  144  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 141  Valparaiso              =  72.98    5   4   70.52( 221)    0   0  |    1   0  |   73.00  140 |   72.93  140 |   72.97  140 |   73.07  148  MVC
 142  Cal State Fullerton     =  72.91    5   4   74.60(  89)    0   2  |    0   3  |   73.10  137 |   72.56  148 |   72.71  143 |   73.13  147  BIG WEST
 143  UT Martin               =  72.78    5   4   72.54( 148)    0   0  |    0   0  |   72.88  142 |   72.85  141 |   72.24  153 |   71.03  176  OVC
 144  Marshall                =  72.70    5   5   69.35( 255)    0   0  |    0   2  |   72.81  145 |   72.80  142 |   72.06  156 |   70.23  195  SUN BELT
 145  Fordham                 =  72.67    9   2   65.66( 347)    0   1  |    0   1  |   72.69  147 |   72.72  144 |   72.47  148 |   75.59  111  A10
 146  App State               =  72.63    5   4   75.66(  68)    0   0  |    0   1  |   72.71  146 |   72.71  145 |   72.15  155 |   73.48  142  SUN BELT
 147  San Francisco           =  72.62    7   4   68.46( 292)    0   0  |    0   0  |   72.54  149 |   72.57  147 |   73.03  139 |   74.18  133  WCC
 148  Tennessee Tech          =  72.61    7   3   73.05( 135)    0   2  |    0   2  |   72.85  144 |   72.67  146 |   71.49  165 |   70.82  178  SOCON
 149  James Madison           =  72.46    6   4   69.86( 240)    0   0  |    0   0  |   72.59  148 |   72.45  151 |   71.92  158 |   71.43  164  SUN BELT
 150  Towson                  =  72.44    5   4   69.11( 265)    0   0  |    0   0  |   72.39  151 |   72.52  149 |   72.52  146 |   72.00  159  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 151  Rice                    =  72.42    7   3   71.34( 198)    0   0  |    0   0  |   72.44  150 |   72.38  153 |   72.38  151 |   73.38  143  AMERICAN
 152  Arkansas State          =  72.35    8   3   67.34( 319)    0   1  |    0   1  |   72.28  152 |   72.42  152 |   72.53  145 |   74.39  130  SUN BELT
 153  Kent State              =  72.12    6   3   70.85( 216)    0   0  |    0   0  |   71.86  156 |   72.45  150 |   72.59  144 |   73.85  139  MAC
 154  Yale                    =  72.04    5   6   73.80( 114)    0   0  |    0   1  |   71.96  155 |   71.97  156 |   72.50  147 |   74.38  131  IVY
 155  Pennsylvania            =  72.02    6   4   69.50( 250)    0   1  |    0   1  |   71.97  153 |   71.99  154 |   72.26  152 |   73.15  146  IVY
 156  Loyola Marymount        =  72.01    5   6   69.39( 253)    0   0  |    0   0  |   71.97  154 |   71.99  155 |   72.23  154 |   70.70  184  WCC
 157  UT Rio Grande Valley    =  71.91    4   4   72.45( 152)    0   0  |    0   0  |   71.83  157 |   71.83  157 |   72.40  150 |   73.29  145  SOUTHLAND
 158  Old Dominion            =  71.65    7   3   69.52( 248)    0   1  |    0   1  |   71.77  158 |   71.79  158 |   70.92  176 |   72.15  156  SUN BELT
 159  Fresno State            =  71.49    7   4   67.70( 313)    0   0  |    0   0  |   71.41  163 |   71.43  162 |   71.96  157 |   73.92  137  PAC-12
 160  William & Mary          =  71.49    4   5   74.37(  95)    0   1  |    0   2  |   71.45  160 |   71.64  159 |   71.38  167 |   72.40  153  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 161  Tennessee State         =  71.45    3   4   76.70(  56)    0   0  |    0   2  |   71.41  164 |   71.38  164 |   71.77  159 |   70.46  190  OVC
 162  Toledo                  =  71.45    5   6   72.84( 145)    0   1  |    0   1  |   71.42  162 |   71.51  160 |   71.45  166 |   72.42  152  MAC
 163  South Dakota State      =  71.40    6   4   68.72( 285)    0   0  |    0   0  |   71.43  161 |   71.45  161 |   71.15  169 |   71.40  167  SUMMIT
 164  Northern Iowa           =  71.38    3   7   75.11(  75)    0   2  |    0   2  |   71.15  170 |   71.36  165 |   72.41  149 |   73.53  141  MVC
 165  Loyola Chicago          =  71.29    6   4   69.92( 238)    0   0  |    0   0  |   71.47  159 |   71.28  166 |   70.56  184 |   70.45  191  A10
 166  UAB                     =  71.29    5   6   70.33( 226)    0   0  |    0   0  |   71.23  166 |   71.20  168 |   71.68  162 |   72.13  157  AMERICAN
 167  Cornell                 =  71.26    5   4   67.39( 318)    0   0  |    0   0  |   71.23  167 |   71.09  171 |   71.73  161 |   71.13  174  IVY
 168  Georgia Tech            =  71.22    7   5   65.75( 344)    0   1  |    0   2  |   71.19  168 |   71.22  167 |   71.34  168 |   71.82  160  ACC
 169  Charleston              =  71.12    4   4   71.21( 204)    0   0  |    0   0  |   71.17  169 |   71.16  169 |   70.88  178 |   71.52  162  CAA
 170  Columbia                =  71.12    7   4   65.82( 342)    0   1  |    0   1  |   71.33  165 |   70.75  178 |   70.92  175 |   71.27  172  IVY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 171  Idaho                   =  71.11    2   7   73.27( 129)    0   0  |    0   0  |   70.99  172 |   71.04  174 |   71.74  160 |   68.69  221  BIG SKY
 172  UT Arlington            =  71.09    4   4   72.31( 160)    0   0  |    0   0  |   71.08  171 |   71.10  170 |   71.09  170 |   72.20  155  UAC
 173  Hofstra                 =  71.03    3   8   74.22(  98)    0   0  |    0   2  |   70.74  178 |   71.41  163 |   71.56  164 |   70.71  183  CAA
 174  Temple                  =  71.02    4   6   71.85( 179)    0   0  |    0   0  |   70.87  173 |   71.08  172 |   71.56  163 |   71.32  170  AMERICAN
 175  Bowling Green           =  70.85    5   4   67.15( 325)    0   1  |    0   1  |   70.71  179 |   71.04  173 |   71.06  171 |   71.40  168  MAC
 176  Stony Brook             =  70.79    6   2   65.82( 343)    0   0  |    0   0  |   70.76  177 |   70.78  175 |   70.95  174 |   71.07  175  CAA
 177  Texas A&M-Corpus Christ =  70.79    3   6   76.99(  51)    0   0  |    0   1  |   70.77  176 |   70.77  176 |   70.91  177 |   70.75  181  SOUTHLAND
 178  San José State          =  70.76    7   4   67.07( 328)    0   0  |    0   0  |   70.80  175 |   70.67  179 |   70.74  180 |   71.33  169  MOUNTAIN WEST
 179  Drake                   =  70.74    5   5   68.09( 307)    0   1  |    0   1  |   70.67  180 |   70.75  177 |   71.02  172 |   69.98  203  MVC
 180  Louisiana Tech          =  70.58    6   4   70.01( 235)    0   0  |    0   1  |   70.52  181 |   70.60  180 |   70.75  179 |   72.22  154  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 181  Lamar                   =  70.57    4   5   67.67( 314)    0   0  |    0   0  |   70.83  174 |   70.25  186 |   70.01  189 |   67.74  237  SOUTHLAND
 182  Middle Tennessee        =  70.51    5   4   71.10( 208)    0   1  |    0   1  |   70.44  185 |   70.42  184 |   70.95  173 |   72.48  151  CUSA
 183  Princeton               =  70.48    6   5   71.94( 173)    0   0  |    0   0  |   70.52  182 |   70.56  182 |   70.19  186 |   70.37  193  IVY
 184  Ohio                    =  70.40    5   3   69.52( 249)    0   0  |    0   1  |   70.46  184 |   70.45  183 |   70.06  188 |   70.69  185  MAC
 185  Western Michigan        =  70.39    6   3   68.69( 287)    0   0  |    0   0  |   70.48  183 |   70.59  181 |   69.60  195 |   69.89  204  MAC
 186  Cal State Northridge    =  70.38    4   5   71.45( 192)    0   0  |    0   0  |   70.36  186 |   70.30  185 |   70.62  182 |   70.55  189  BIG WEST
 187  Campbell                =  70.13    5   6   72.50( 151)    0   0  |    0   1  |   70.08  188 |   70.13  188 |   70.36  185 |   70.73  182  CAA
 188  New Mexico State        =  70.08    1   8   77.14(  49)    0   1  |    0   3  |   70.00  190 |   69.97  191 |   70.67  181 |   66.76  253  CUSA
 189  UTEP                    =  70.03    6   3   66.82( 331)    0   0  |    0   0  |   70.10  187 |   70.14  187 |   69.57  196 |   69.56  206  MOUNTAIN WEST
 190  Delaware                =  70.02    5   4   72.00( 168)    0   1  |    0   1  |   70.07  189 |   70.00  189 |   69.83  190 |   69.51  207  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 191  Massachusetts           =  69.93    5   5   69.38( 254)    0   0  |    0   0  |   69.97  191 |   69.98  190 |   69.64  194 |   69.77  205  MAC
 192  East Tennessee State    =  69.85    5   5   68.77( 284)    0   0  |    0   1  |   69.85  192 |   69.86  192 |   69.83  191 |   70.63  187  SOCON
 193  Buffalo                 =  69.73    3   5   72.38( 154)    0   0  |    0   0  |   69.64  193 |   69.70  193 |   70.15  187 |   69.03  215  MAC
 194  Portland                =  69.55    4   5   73.02( 136)    0   0  |    0   0  |   69.51  194 |   69.53  194 |   69.77  192 |   70.82  179  WCC
 195  Boston University       =  69.47    7   4   69.05( 268)    0   0  |    0   0  |   69.50  195 |   69.46  195 |   69.35  197 |   70.26  194  PATRIOT
 196  Florida International   =  69.31    5   4   68.69( 288)    0   0  |    0   0  |   69.29  199 |   69.31  197 |   69.35  198 |   70.59  188  CUSA
 197  Eastern Michigan        =  69.29    6   4   68.80( 282)    0   0  |    0   0  |   69.37  196 |   69.14  200 |   69.24  202 |   70.15  198  MAC
 198  Mercer                  =  69.20    4   6   75.85(  67)    0   1  |    0   1  |   69.18  200 |   69.17  198 |   69.30  199 |   70.83  177  SOCON
 199  Howard                  =  69.15    5   5   68.67( 289)    0   0  |    0   0  |   69.14  202 |   69.17  199 |   69.12  203 |   70.15  197  MEAC
 200  UC San Diego            =  69.11    3   5   71.85( 178)    0   1  |    0   1  |   68.96  204 |   69.10  201 |   69.75  193 |   71.40  166  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 201  Denver                  =  69.11    3   8   73.94( 110)    0   1  |    0   1  |   69.17  201 |   69.04  204 |   68.96  206 |   66.38  263  WCC
 202  Northern Illinois       =  69.10    7   4   72.32( 158)    0   0  |    0   1  |   69.32  198 |   69.07  203 |   68.23  224 |   69.07  214  HORIZON
 203  Colgate                 =  69.10    4   6   74.97(  78)    0   1  |    0   1  |   69.34  197 |   68.57  213 |   69.07  204 |   69.26  211  PATRIOT
 204  Florida Gulf Coast      =  69.03    2   7   74.77(  83)    0   0  |    0   1  |   69.09  203 |   69.09  202 |   68.68  215 |   65.96  271  ATLANTIC SUN
 205  Queens University       =  69.00    5   7   78.38(  32)    0   2  |    0   5  |   68.80  208 |   69.33  196 |   69.30  200 |   71.42  165  ATLANTIC SUN
 206  Samford                 =  68.91    4   4   72.52( 149)    0   0  |    0   0  |   68.91  206 |   68.91  208 |   68.93  207 |   70.37  192  SOCON
 207  Radford                 =  68.90    3   6   73.36( 126)    0   0  |    0   1  |   68.93  205 |   68.95  205 |   68.70  214 |   67.11  246  BIG SOUTH
 208  Green Bay               =  68.86    4   6   73.18( 132)    0   0  |    0   2  |   68.83  207 |   68.91  207 |   68.90  208 |   68.77  219  HORIZON
 209  Western Carolina        =  68.70    2   5   76.28(  60)    0   0  |    0   1  |   68.71  210 |   68.73  210 |   68.61  217 |   67.64  240  SOCON
 210  Pepperdine              =  68.64    5   4   67.42( 317)    0   0  |    0   0  |   68.75  209 |   68.66  211 |   68.13  227 |   67.65  239  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 211  UC Davis                =  68.64    5   4   65.42( 350)    0   0  |    0   0  |   68.53  214 |   68.56  214 |   69.25  201 |   69.44  208  MOUNTAIN WEST
 212  South Alabama           =  68.62    6   5   68.93( 274)    0   0  |    0   1  |   68.51  216 |   68.81  209 |   68.74  212 |   70.65  186  SUN BELT
 213  California Baptist      =  68.61    5   5   69.04( 269)    0   0  |    0   0  |   68.00  222 |   68.94  206 |   70.58  183 |   72.07  158  BIG WEST
 214  Troy                    =  68.60    4   6   71.29( 200)    0   0  |    0   2  |   68.53  213 |   68.52  215 |   69.03  205 |   70.08  201  SUN BELT
 215  Tulane                  =  68.58    5   6   67.20( 322)    0   0  |    0   0  |   68.54  212 |   68.49  216 |   68.89  209 |   67.22  244  AMERICAN
 216  Elon                    =  68.56    4   6   74.01( 107)    0   0  |    0   1  |   68.67  211 |   68.59  212 |   68.03  228 |   68.55  223  CAA
 217  Austin Peay             =  68.51    1   6   74.71(  85)    0   0  |    0   0  |   68.52  215 |   68.46  218 |   68.56  218 |   67.86  234  UAC
 218  Youngstown State        =  68.45    5   5   73.36( 125)    0   0  |    0   2  |   68.37  217 |   68.47  217 |   68.73  213 |   71.28  171  HORIZON
 219  Merrimack               =  68.41    4   8   70.49( 222)    0   2  |    0   2  |   68.34  218 |   68.38  220 |   68.80  210 |   67.29  242  METRO
 220  Cal Poly                =  68.24    2   6   77.21(  47)    0   1  |    0   1  |   68.24  220 |   68.27  221 |   68.22  225 |   68.21  227  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 221  American University     =  68.19    5   6   74.12( 102)    0   0  |    0   1  |   68.25  219 |   68.21  222 |   67.86  230 |   68.89  218  PATRIOT
 222  Monmouth                =  68.10    1   9   77.98(  39)    0   1  |    0   3  |   68.11  221 |   68.04  224 |   68.18  226 |   66.99  247  CAA
 223  Montana                 =  68.08    3   6   77.16(  48)    0   1  |    0   1  |   67.88  226 |   68.45  219 |   68.29  222 |   70.12  200  BIG SKY
 224  Tarleton State          =  68.08    4   4   71.89( 176)    0   0  |    0   1  |   67.97  223 |   68.19  223 |   68.36  221 |   70.12  199  UAC
 225  Utah Tech               =  68.00    2   6   79.05(  27)    0   1  |    0   1  |   67.87  227 |   67.96  226 |   68.62  216 |   69.11  213  BIG SKY
 226  Harvard                 =  67.99    1   8   72.08( 164)    0   1  |    0   1  |   67.93  224 |   67.87  228 |   68.49  220 |   66.08  268  IVY
 227  North Dakota State      =  67.83    2  10   74.69(  86)    0   0  |    0   1  |   67.66  229 |   67.70  229 |   68.79  211 |   67.77  236  SUMMIT
 228  Bethune-Cookman         =  67.82    0   9   84.08(   7)    0   2  |    0   3  |   67.93  225 |   67.87  227 |   67.27  237 |   63.65  303  SWAC
 229  Eastern Washington      =  67.81    1   8   80.03(  19)    0   0  |    0   0  |   67.68  228 |   68.03  225 |   68.00  229 |   69.03  216  BIG SKY
 230  Bradley                 =  67.52    2   7   69.82( 241)    0   0  |    0   0  |   67.41  234 |   67.38  233 |   68.25  223 |   68.46  224  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 231  Drexel                  =  67.51    4   5   69.61( 242)    0   1  |    0   1  |   67.49  232 |   67.49  231 |   67.62  232 |   68.98  217  CAA
 232  Chattanooga             =  67.48    4   4   68.37( 296)    0   0  |    0   1  |   67.63  230 |   67.63  230 |   66.56  249 |   65.98  270  SOCON
 233  Long Beach State        =  67.44    4   7   75.36(  71)    0   1  |    0   1  |   67.42  233 |   67.43  232 |   67.52  235 |   69.33  210  BIG WEST
 234  Evansville              =  67.44    5   4   69.60( 243)    0   0  |    0   0  |   67.50  231 |   67.36  235 |   67.35  236 |   67.88  232  MVC
 235  Jacksonville State      =  67.36    5   6   69.34( 256)    0   1  |    0   1  |   67.31  236 |   67.37  234 |   67.55  234 |   69.25  212  CUSA
 236  Northeastern            =  67.30    4   7   74.04( 105)    0   1  |    0   1  |   67.32  235 |   67.34  236 |   67.17  238 |   66.94  248  CAA
 237  Indiana State           =  67.23    3   6   68.11( 306)    0   0  |    0   0  |   67.15  240 |   67.14  239 |   67.71  231 |   66.38  262  MVC
 238  La Salle                =  67.22    6   5   69.08( 267)    0   1  |    0   1  |   67.16  239 |   67.18  238 |   67.58  233 |   70.21  196  A10
 239  Northern Colorado       =  67.19    3   5   72.03( 166)    0   1  |    0   1  |   66.93  243 |   67.08  242 |   68.54  219 |   71.18  173  BIG SKY
 240  Houston Christian       =  67.14    5   3   64.84( 357)    0   0  |    0   0  |   67.20  237 |   67.14  240 |   66.89  243 |   66.78  252  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 241  Oral Roberts            =  67.09    4   4   75.05(  77)    0   0  |    0   2  |   67.12  241 |   67.11  241 |   66.89  244 |   68.36  226  SUMMIT
 242  UMass Lowell            =  67.08    6   6   70.26( 229)    0   0  |    0   1  |   67.19  238 |   67.21  237 |   66.37  259 |   66.50  257  AM. EAST
 243  Northern Arizona        =  66.94    2   6   78.11(  34)    0   1  |    0   1  |   67.04  242 |   66.96  244 |   66.48  254 |   65.01  285  BIG SKY
 244  Lipscomb                =  66.93    3   7   75.88(  66)    0   0  |    0   4  |   66.90  244 |   66.88  246 |   67.12  239 |   68.21  228  ATLANTIC SUN
 245  UC Riverside            =  66.86    2   6   74.05( 104)    0   0  |    0   0  |   66.87  245 |   66.93  245 |   66.70  247 |   66.36  264  BIG WEST
 246  Charleston Southern     =  66.72    4   6   69.13( 263)    0   0  |    0   0  |   66.68  246 |   66.69  247 |   66.91  242 |   66.81  251  BIG SOUTH
 247  Vermont                 =  66.64    3   9   71.00( 212)    0   1  |    0   1  |   66.60  249 |   66.66  248 |   66.76  246 |   64.89  287  AM. EAST
 248  Idaho State             =  66.60    2   7   76.27(  61)    0   1  |    0   1  |   66.44  250 |   67.01  243 |   66.54  251 |   66.44  261  BIG SKY
 249  East Carolina           =  66.60    4   6   65.73( 345)    0   0  |    0   0  |   66.62  248 |   66.62  250 |   66.46  255 |   65.16  282  AMERICAN
 250  Georgia State           =  66.56    4   7   67.05( 329)    0   0  |    0   0  |   66.63  247 |   66.64  249 |   66.07  262 |   63.11  310  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 251  Southern Miss           =  66.46    4   7   71.52( 190)    0   1  |    0   1  |   66.44  251 |   66.42  252 |   66.61  248 |   67.67  238  SUN BELT
 252  Georgia Southern        =  66.43    4   8   69.46( 252)    0   0  |    0   0  |   66.35  253 |   66.42  253 |   66.77  245 |   66.46  259  SUN BELT
 253  Bellarmine              =  66.38    5   6   74.24(  97)    0   2  |    0   2  |   66.36  252 |   66.40  254 |   66.45  257 |   68.74  220  ATLANTIC SUN
 254  Milwaukee               =  66.33    1  10   79.62(  23)    0   1  |    0   3  |   66.34  254 |   66.53  251 |   65.94  266 |   64.36  295  HORIZON
 255  UNC Asheville           =  66.28    3   7   71.98( 171)    0   0  |    0   1  |   66.17  255 |   66.15  256 |   66.99  240 |   66.45  260  BIG SOUTH
 256  Oakland                 =  66.19    1  11   84.49(   6)    0   3  |    0   5  |   66.00  259 |   66.25  255 |   66.94  241 |   68.11  230  HORIZON
 257  Iona                    =  66.12    6   6   65.58( 348)    0   1  |    0   1  |   66.05  257 |   66.07  259 |   66.55  250 |   66.83  250  METRO
 258  Dartmouth               =  66.11    3   5   67.51( 315)    0   0  |    0   0  |   66.05  256 |   66.08  257 |   66.42  258 |   65.02  284  IVY
 259  Presbyterian            =  66.07    3   7   73.31( 127)    0   0  |    0   2  |   66.00  258 |   65.99  261 |   66.51  252 |   66.06  269  BIG SOUTH
 260  North Dakota            =  66.06    5   6   70.41( 223)    0   0  |    0   1  |   65.97  261 |   66.06  260 |   66.45  256 |   67.84  235  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 261  Abilene Christian       =  66.01    3   4   70.94( 213)    0   0  |    0   0  |   65.96  262 |   65.95  262 |   66.31  260 |   67.88  231  UAC
 262  North Carolina A&T      =  65.88    4   4   65.19( 353)    0   0  |    0   0  |   65.99  260 |   65.63  268 |   65.87  268 |   65.09  283  CAA
 263  Northwestern State      =  65.72    2   6   77.33(  46)    0   0  |    0   1  |   65.69  264 |   65.66  265 |   66.00  264 |   65.51  275  SOUTHLAND
 264  Longwood                =  65.64    5   5   68.33( 301)    0   0  |    0   0  |   65.64  265 |   65.65  267 |   65.61  273 |   67.26  243  BIG SOUTH
 265  Cal State Bakersfield   =  65.62    4   4   68.42( 293)    0   0  |    0   0  |   65.74  263 |   65.73  264 |   64.88  282 |   64.27  297  BIG WEST
 266  Wofford                 =  65.55    3   7   71.46( 191)    0   0  |    0   2  |   65.45  266 |   65.54  269 |   66.02  263 |   66.33  265  SOCON
 267  Missouri State          =  65.47    2   5   69.28( 258)    0   0  |    0   0  |   65.26  269 |   65.79  263 |   65.76  271 |   67.59  241  CUSA
 268  Quinnipiac              =  65.40    3   7   68.32( 302)    0   1  |    0   1  |   65.28  268 |   65.39  270 |   65.94  265 |   65.45  277  METRO
 269  Northern Kentucky       =  65.40    5   5   68.14( 305)    0   1  |    0   2  |   64.90  275 |   66.07  258 |   66.27  261 |   69.99  202  HORIZON
 270  Omaha                   =  65.39    3   6   75.43(  69)    0   3  |    0   3  |   65.17  270 |   65.66  266 |   65.82  269 |   67.22  245  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 271  Sacramento State        =  65.38    0   6   76.70(  55)    0   0  |    0   0  |   65.36  267 |   65.35  271 |   65.51  275 |   63.81  300  BIG WEST
 272  Weber State             =  65.35    3   7   73.59( 120)    0   1  |    0   1  |   65.12  272 |   65.29  272 |   66.49  253 |   68.44  225  BIG SKY
 273  Marist                  =  65.25    3   6   65.55( 349)    0   0  |    0   0  |   65.16  271 |   65.10  274 |   65.88  267 |   65.59  274  METRO
 274  Fairfield               =  65.05    6   4   65.86( 340)    0   0  |    0   0  |   64.81  279 |   65.24  273 |   65.74  272 |   68.62  222  METRO
 275  SIU Edwardsville        =  64.98    3   6   70.17( 231)    0   1  |    0   1  |   64.97  273 |   64.80  278 |   65.39  277 |   65.43  278  OVC
 276  South Dakota            =  64.96    4   8   67.99( 308)    0   1  |    0   1  |   64.87  276 |   65.02  275 |   65.26  279 |   64.59  291  SUMMIT
 277  Lindenwood              =  64.93    2   7   72.31( 159)    0   1  |    0   2  |   64.95  274 |   64.54  282 |   65.55  274 |   64.49  292  OVC
 278  IU Indianapolis         =  64.81    5   6   68.88( 278)    0   0  |    0   0  |   64.82  277 |   64.84  277 |   64.69  283 |   65.32  279  HORIZON
 279  Grambling               =  64.79    3   5   73.56( 122)    0   1  |    0   1  |   64.81  278 |   64.79  280 |   64.69  284 |   65.70  273  SWAC
 280  Robert Morris           =  64.75    1   9   74.79(  82)    0   0  |    0   1  |   64.58  281 |   64.58  281 |   65.79  270 |   66.60  254  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 281  Central Michigan        =  64.73    3   7   73.52( 123)    0   0  |    0   0  |   64.78  280 |   64.90  276 |   64.19  291 |   66.46  258  MAC
 282  Coastal Carolina        =  64.65    4   6   70.55( 220)    0   1  |    0   2  |   64.43  282 |   64.80  279 |   65.31  278 |   66.93  249  SUN BELT
 283  LSU New Orleans         =  64.47    1   7   73.66( 118)    0   2  |    0   3  |   64.32  285 |   64.32  284 |   65.40  276 |   65.45  276  SOUTHLAND
 284  Ball State              =  64.43    2   6   72.25( 161)    0   0  |    0   2  |   64.43  283 |   64.35  283 |   64.62  285 |   63.97  298  MAC
 285  Winthrop                =  64.43    1   9   69.97( 236)    0   2  |    0   2  |   64.29  286 |   64.32  285 |   65.21  280 |   64.60  290  BIG SOUTH
 286  Long Island University  =  64.31    2  10   74.72(  84)    0   0  |    0   1  |   64.27  288 |   64.26  286 |   64.57  286 |   65.91  272  NEC
 287  Jacksonville            =  64.23    1   8   78.62(  31)    0   2  |    0   3  |   64.16  289 |   64.24  287 |   64.49  287 |   61.97  321  ATLANTIC SUN
 288  East Texas A&M          =  64.17    3   6   77.44(  43)    0   0  |    0   0  |   64.29  287 |   64.06  288 |   63.82  294 |   67.86  233  SOUTHLAND
 289  Lehigh                  =  64.13    4   5   66.46( 334)    0   0  |    0   1  |   64.39  284 |   63.46  295 |   64.25  290 |   64.65  289  PATRIOT
 290  Kansas City             =  63.95    5   7   67.42( 316)    0   0  |    0   0  |   64.08  290 |   64.04  289 |   63.25  303 |   61.21  338  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 291  SE Louisiana            =  63.94    5   7   77.13(  50)    0   1  |    0   3  |   63.82  294 |   63.99  290 |   64.37  288 |   69.41  209  SOUTHLAND
 292  Incarnate Word          =  63.90    0  10   78.75(  29)    0   1  |    0   2  |   63.75  295 |   63.67  293 |   64.95  281 |   62.96  313  SOUTHLAND
 293  Eastern Kentucky        =  63.87    1   6   74.20(  99)    0   0  |    0   1  |   64.06  291 |   63.51  294 |   63.76  296 |   63.76  302  UAC
 294  Louisiana               =  63.86    1   7   72.92( 141)    0   0  |    0   1  |   63.83  293 |   63.77  292 |   64.15  292 |   61.99  320  SUN BELT
 295  Lafayette               =  63.82    3   7   68.36( 299)    0   0  |    0   0  |   63.83  292 |   63.83  291 |   63.74  297 |   61.66  327  PATRIOT
 296  Southeast Missouri Stat =  63.52    2   8   73.98( 108)    0   0  |    0   1  |   63.52  296 |   63.43  297 |   63.72  298 |   64.68  288  OVC
 297  Little Rock             =  63.40    2   7   71.44( 193)    0   0  |    0   0  |   63.40  297 |   63.43  296 |   63.36  300 |   62.51  316  UAC
 298  UNC Greensboro          =  63.34    2   7   71.43( 194)    0   0  |    0   1  |   63.36  298 |   63.35  300 |   63.23  306 |   62.18  318  SOCON
 299  Purdue Fort Wayne       =  63.25    4   6   67.74( 310)    0   0  |    0   0  |   63.21  300 |   63.35  299 |   63.23  307 |   66.21  267  HORIZON
 300  Wagner                  =  63.22    1   8   86.63(   3)    0   3  |    0   4  |   63.21  299 |   63.07  301 |   63.52  299 |   64.41  294  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 301  Saint Peter's           =  63.06    2   7   68.86( 279)    0   0  |    0   1  |   62.88  304 |   62.83  305 |   64.25  289 |   63.80  301  METRO
 302  Nicholls                =  63.04    1   9   72.85( 144)    0   0  |    0   1  |   63.01  302 |   63.01  302 |   63.24  304 |   63.89  299  SOUTHLAND
 303  Brown                   =  63.01    3   8   65.85( 341)    0   0  |    0   0  |   62.96  303 |   62.98  304 |   63.30  302 |   61.77  325  IVY
 304  Prairie View A&M        =  62.98    0   8   83.80(   9)    0   1  |    0   4  |   63.03  301 |   62.98  303 |   62.78  309 |   61.47  332  SWAC
 305  Central Connecticut     =  62.89    4   4   68.70( 286)    0   0  |    0   0  |   62.59  309 |   63.35  298 |   63.35  301 |   66.26  266  NEC
 306  UMBC                    =  62.85    4   8   71.16( 206)    0   0  |    0   2  |   62.70  306 |   62.69  310 |   63.78  295 |   66.58  255  AM. EAST
 307  Southern Utah           =  62.81    0  10   76.13(  63)    0   1  |    0   1  |   62.72  305 |   62.77  307 |   63.24  305 |   61.40  333  BIG SKY
 308  Sacred Heart            =  62.74    3   6   66.16( 337)    0   0  |    0   0  |   62.67  308 |   62.70  309 |   63.14  308 |   63.09  311  METRO
 309  Alabama A&M             =  62.70    3   4   68.58( 290)    0   0  |    0   0  |   62.69  307 |   62.75  308 |   62.62  312 |   63.46  306  SWAC
 310  Navy                    =  62.61    4   6   65.97( 339)    0   0  |    0   0  |   62.19  310 |   62.78  306 |   64.06  293 |   68.17  229  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 311  Fairleigh Dickinson     =  62.33    5   4   71.70( 184)    0   1  |    0   1  |   62.09  312 |   62.68  311 |   62.68  311 |   66.52  256  NEC
 312  Stetson                 =  62.12    0   7   86.61(   4)    0   2  |    0   3  |   62.12  311 |   62.07  314 |   62.22  315 |   62.21  317  ATLANTIC SUN
 313  North Florida           =  62.08    4   5   71.02( 210)    0   2  |    0   2  |   62.07  313 |   62.07  313 |   62.14  317 |   64.33  296  ATLANTIC SUN
 314  The Citadel             =  62.01    3   6   71.52( 189)    0   0  |    0   0  |   62.00  314 |   61.99  315 |   62.07  319 |   61.90  324  SOCON
 315  Air Force               =  61.92    5   5   66.66( 333)    0   0  |    0   0  |   61.93  315 |   61.92  317 |   61.87  322 |   63.63  304  MOUNTAIN WEST
 316  Hampton                 =  61.86    1   9   72.20( 162)    0   0  |    0   0  |   61.80  318 |   61.84  319 |   62.18  316 |   61.94  322  CAA
 317  Bryant                  =  61.85    3   8   72.43( 153)    0   0  |    0   0  |   61.92  316 |   61.96  316 |   61.36  325 |   61.60  329  AM. EAST
 318  Morehead State          =  61.83    2   7   71.01( 211)    0   0  |    0   1  |   61.70  319 |   61.70  320 |   62.61  313 |   63.07  312  OVC
 319  North Alabama           =  61.78    2   5   78.05(  36)    0   1  |    0   1  |   61.90  317 |   61.88  318 |   61.10  328 |   62.57  314  UAC
 320  Le Moyne                =  61.60    2   8   71.42( 195)    0   1  |    0   1  |   61.57  321 |   61.46  324 |   61.97  320 |   61.53  330  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 321  Cleveland State         =  61.60    3   5   71.40( 196)    0   0  |    0   0  |   61.24  325 |   62.27  312 |   61.87  323 |   64.42  293  HORIZON
 322  Stonehill               =  61.53    3   6   74.04( 106)    0   1  |    0   1  |   61.37  323 |   61.58  321 |   62.10  318 |   63.49  305  NEC
 323  Southern                =  61.52    0   8   88.79(   1)    0   3  |    0   6  |   61.43  322 |   61.51  322 |   61.95  321 |   63.42  307  SWAC
 324  South Carolina Upstate  =  61.45    3   8   66.21( 336)    0   0  |    0   0  |   61.26  324 |   61.28  326 |   62.55  314 |   61.31  335  BIG SOUTH
 325  New Hampshire           =  61.43    5   7   68.33( 300)    0   0  |    0   2  |   61.58  320 |   61.38  325 |   60.88  330 |   62.54  315  AM. EAST
 326  West Florida            =  61.16    1   7   71.99( 169)    0   0  |    0   1  |   61.22  326 |   61.21  327 |   60.83  331 |   59.20  347  ATLANTIC SUN
 327  Detroit Mercy           =  61.04    1   8   73.84( 112)    0   1  |    0   2  |   60.46  332 |   61.50  323 |   62.68  310 |   65.26  280  HORIZON
 328  Mercyhurst              =  61.04    4   7   72.89( 143)    0   1  |    0   2  |   61.03  327 |   60.93  328 |   61.28  326 |   65.23  281  NEC
 329  Bucknell                =  60.95    3   9   72.93( 140)    0   1  |    0   1  |   60.88  329 |   60.80  329 |   61.51  324 |   63.33  308  PATRIOT
 330  Chicago State           =  60.89    4   9   76.26(  62)    0   1  |    0   2  |   61.03  328 |   60.40  331 |   61.20  327 |   64.90  286  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 331  VMI                     =  60.46    4   5   64.41( 362)    0   0  |    0   1  |   60.60  331 |   60.47  330 |   59.82  339 |   58.61  350  SOCON
 332  UTSA                    =  60.39    4   7   67.72( 311)    0   0  |    0   1  |   60.81  330 |   59.64  341 |   59.96  338 |   62.07  319  AMERICAN
 333  New Haven               =  60.33    3   6   67.08( 327)    0   0  |    0   0  |   60.36  333 |   60.23  334 |   60.38  335 |   61.70  326  NEC
 334  Army                    =  60.31    4   7   64.79( 359)    0   1  |    0   1  |   60.35  334 |   60.12  336 |   60.51  333 |   61.02  339  PATRIOT
 335  Manhattan               =  60.30    4   7   65.14( 354)    0   1  |    0   1  |   60.28  337 |   59.98  338 |   61.02  329 |   61.38  334  METRO
 336  Alabama State           =  60.30    1   6   82.33(  12)    0   1  |    0   2  |   60.32  335 |   60.30  333 |   60.23  336 |   63.31  309  SWAC
 337  Binghamton              =  60.24    5   5   66.25( 335)    0   0  |    0   0  |   60.31  336 |   60.30  332 |   59.81  340 |   61.50  331  AM. EAST
 338  Southern Indiana        =  60.01    1   8   70.04( 234)    0   1  |    0   1  |   60.00  338 |   60.00  337 |   60.04  337 |   58.27  351  OVC
 339  West Georgia            =  59.93    1   7   72.95( 138)    0   1  |    0   1  |   59.81  339 |   59.93  339 |   60.44  334 |   61.24  337  UAC
 340  Mount St. Mary's        =  59.75    3   7   64.38( 363)    0   0  |    0   0  |   59.35  341 |   60.23  335 |   60.53  332 |   61.90  323  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 341  Maine                   =  59.66    4   9   68.84( 280)    0   0  |    0   0  |   59.73  340 |   59.72  340 |   59.30  343 |   61.26  336  AM. EAST
 342  Texas Southern          =  59.17    0   9   79.41(  25)    0   0  |    0   2  |   59.11  342 |   59.14  342 |   59.53  341 |   58.70  349  SWAC
 343  Delaware State          =  59.03    3   7   64.56( 361)    0   0  |    0   0  |   59.05  343 |   59.06  343 |   58.90  347 |   57.05  356  MEAC
 344  North Carolina Central  =  58.95    0   9   73.64( 119)    0   0  |    0   1  |   58.99  344 |   58.99  344 |   58.69  348 |   55.14  361  MEAC
 345  Niagara                 =  58.90    4   6   64.81( 358)    0   2  |    0   2  |   58.80  345 |   58.86  345 |   59.39  342 |   60.63  341  METRO
 346  South Carolina State    =  58.62    3   7   68.42( 294)    0   0  |    0   0  |   58.65  346 |   58.63  347 |   58.49  350 |   59.25  346  MEAC
 347  Norfolk State           =  58.56    1  10   73.78( 116)    0   0  |    0   1  |   58.32  348 |   58.77  346 |   59.20  344 |   59.73  342  MEAC
 348  Eastern Illinois        =  58.41    1  10   77.90(  40)    0   3  |    0   4  |   58.30  349 |   58.35  348 |   59.01  346 |   59.29  345  OVC
 349  UL Monroe               =  58.29    0  11   79.66(  22)    0   1  |    0   4  |   58.45  347 |   58.10  349 |   58.00  351 |   55.20  360  SUN BELT
 350  Jackson State           =  58.01    2   7   83.82(   8)    0   2  |    0   4  |   58.11  350 |   58.06  350 |   57.50  354 |   61.62  328  SWAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 351  NJIT                    =  57.98    3  10   71.36( 197)    0   0  |    0   1  |   57.79  351 |   57.87  351 |   59.03  345 |   60.98  340  AM. EAST
 352  Loyola Maryland         =  57.83    1   7   70.87( 215)    0   1  |    0   1  |   57.65  352 |   57.81  352 |   58.64  349 |   59.43  344  PATRIOT
 353  UAlbany                 =  57.37    3   9   65.42( 351)    0   0  |    0   0  |   57.36  353 |   57.31  353 |   57.55  353 |   59.52  343  AM. EAST
 354  Coppin State            =  57.06    1   9   77.59(  42)    0   0  |    0   0  |   57.12  355 |   57.18  354 |   56.58  356 |   54.72  362  MEAC
 355  Western Illinois        =  57.06    1  10   68.90( 276)    0   1  |    0   2  |   57.12  354 |   57.02  355 |   56.84  355 |   53.46  364  OVC
 356  Maryland Eastern Shore  =  56.69    0  11   77.64(  41)    0   0  |    0   0  |   56.64  357 |   57.00  356 |   56.36  358 |   56.59  358  MEAC
 357  Mississippi Valley Stat =  56.68    0   9   86.72(   2)    0   2  |    0   3  |   56.77  356 |   56.84  357 |   56.02  359 |   50.65  365  SWAC
 358  Holy Cross              =  56.60    1   9   67.18( 323)    0   0  |    0   0  |   56.41  359 |   56.50  359 |   57.60  352 |   57.71  353  PATRIOT
 359  Gardner-Webb            =  56.54    1   8   71.56( 187)    0   2  |    0   2  |   56.53  358 |   56.57  358 |   56.49  357 |   54.16  363  BIG SOUTH
 360  Morgan State            =  55.42    2   7   63.47( 364)    0   0  |    0   0  |   55.28  360 |   55.63  360 |   55.62  362 |   56.94  357  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 12
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.01]                                               [  3.97]       [  4.00]       [  4.18]       [  3.37]
 361  Rider                   =  54.87    2  10   71.28( 201)    0   2  |    0   2  |   54.73  361 |   54.77  362 |   55.65  361 |   57.50  354  METRO
 362  Canisius                =  54.79    3   8   65.13( 355)    0   0  |    0   0  |   54.57  362 |   54.79  361 |   55.72  360 |   58.19  352  METRO
 363  Florida A&M             =  53.42    0  10   72.57( 147)    0   0  |    0   1  |   53.17  363 |   53.14  363 |   54.98  363 |   57.42  355  SWAC
 364  Alcorn State            =  51.14    0  10   80.80(  16)    0   1  |    0   2  |   50.78  364 |   51.60  364 |   51.80  364 |   56.13  359  SWAC
 365  Arkansas-Pine Bluff     =  46.93    0  12   84.65(   5)    0   2  |    0   6  |   46.32  365 |   47.69  365 |   48.14  365 |   58.74  348  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  BIG 12                      86.44     16   Houston
   2  SEC                         86.37     16   Vanderbilt
   3  BIG TEN                     85.25     18   Illinois
   4  BIG EAST                    84.42     11   St. John's
   5  ACC                         83.61     18   Duke
   6  PAC-12                      81.54      9   Utah State
   7  A10                         76.23     14   Saint Louis
   8  MOUNTAIN WEST               75.03     10   New Mexico
   9  WCC                         74.66     10   Saint Mary's
  10  AMERICAN                    73.49     13   Wichita State
  11  MVC                         72.64     11   Murray State
  12  CUSA                        71.21     10   Sam Houston
  13  MAC                         70.52     12   Akron
  14  BIG WEST                    70.20     12   UC Santa Barbara
  15  CAA                         69.37     13   UNC Wilmington
  16  IVY                         69.25      8   Yale
  17  BIG SKY                     68.31     11   Montana State
  18  SUN BELT                    68.27     14   Marshall
  19  SOUTHLAND                   68.15     12   McNeese
  20  SUMMIT                      67.52      8   St. Thomas
  21  SOCON                       67.40     11   Furman
  22  BIG SOUTH                   66.51      9   High Point
  23  HORIZON                     66.48     12   Wright State
  24  UAC                         66.21      9   Central Arkansas
  25  ATLANTIC SUN                65.12      8   Florida Gulf Coast
  26  OVC                         63.89      9   UT Martin
  27  PATRIOT                     63.30     10   Boston University
  28  METRO                       62.94     13   Siena
  29  NEC                         62.01      9   Long Island University
  30  AM. EAST                    61.68      9   UMass Lowell
  31  MEAC                        59.19      8   Howard
  32  SWAC                        58.79     12   Bethune-Cookman
```
