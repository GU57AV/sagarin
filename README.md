# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- [OLRE, Brady West's NCAA tournament rating (expected tournament wins), revived](docs/OLRE.md)
- [Injury adjustment: a team's rating without a player, from the player ratings](docs/INJURY.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-17. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 17 Thursday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.96 = 9.0 points. The chance of winning is about
NORMDIST(margin / 11.4): favoured by 9.0, the home team wins 78% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
   1  Illinois                = 103.84   10   1   74.59(  84)    2   1  |    2   1  |  104.31    1 |  103.70    1 |  102.10    1 |   94.77    2  BIG TEN
   2  Houston                 =  95.88   11   1   76.59(  49)    3   0  |    3   1  |   96.07    2 |   96.12    2 |   94.64    4 |   94.59    3  BIG 12
   3  Vanderbilt              =  95.73   11   0   71.12( 195)    0   0  |    2   0  |   95.89    3 |   95.88    3 |   94.81    2 |   92.68    6  SEC
   4  Utah State              =  95.07   10   1   70.24( 232)    1   0  |    3   0  |   95.25    4 |   95.06    4 |   94.33    6 |   88.83   18  PAC-12
   5  Duke                    =  94.76   10   2   74.28(  91)    2   2  |    2   2  |   94.95    5 |   94.43    6 |   94.56    5 |   94.98    1  ACC
   6  Arizona                 =  94.71    9   2   80.12(  19)    2   2  |    3   2  |   94.71    6 |   94.67    5 |   94.79    3 |   94.27    4  BIG 12
   7  Miami                   =  93.64   10   3   70.00( 240)    3   2  |    3   3  |   93.83    7 |   93.43    7 |   93.19    7 |   86.94   27  ACC
   8  Kansas                  =  93.08    9   2   78.91(  29)    1   2  |    2   2  |   93.35    8 |   93.09    8 |   91.93    9 |   89.85   13  BIG 12
   9  UConn                   =  92.30    8   3   76.36(  51)    2   3  |    3   3  |   92.43    9 |   92.38    9 |   91.63   12 |   90.34    9  BIG EAST
  10  Nebraska                =  92.13   11   1   73.51( 116)    0   0  |    2   1  |   92.20   11 |   92.14   11 |   91.78   11 |   89.86   12  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
  11  St. John's              =  92.11   10   2   75.07(  78)    2   1  |    2   2  |   92.32   10 |   91.95   12 |   91.54   14 |   90.20   10  BIG EAST
  12  Florida                 =  92.10    9   2   78.58(  30)    2   2  |    2   2  |   92.14   12 |   92.15   10 |   91.83   10 |   93.42    5  SEC
  13  Iowa State              =  91.99    8   3   73.39( 124)    0   1  |    3   2  |   91.86   13 |   91.86   13 |   92.78    8 |   89.35   14  BIG 12
  14  BYU                     =  91.73   10   2   74.12(  97)    0   1  |    1   2  |   91.75   14 |   91.77   14 |   91.55   13 |   87.59   24  BIG 12
  15  UCLA                    =  91.51   10   1   74.59(  83)    2   0  |    2   1  |   91.75   15 |   91.74   15 |   90.08   19 |   89.16   16  BIG TEN
  16  Texas Tech              =  91.44    9   2   71.39( 183)    1   0  |    2   2  |   91.57   16 |   91.51   16 |   90.76   15 |   88.32   21  BIG 12
  17  Virginia                =  90.83   11   1   71.03( 197)    0   0  |    2   0  |   90.95   17 |   90.87   17 |   90.24   17 |   89.06   17  ACC
  18  Texas                   =  90.64   12   0   70.11( 234)    1   0  |    4   0  |   90.85   18 |   90.78   18 |   89.48   21 |   90.91    8  SEC
  19  Gonzaga                 =  90.59    6   4   80.13(  18)    0   1  |    2   4  |   90.78   19 |   90.39   20 |   90.15   18 |   86.90   28  PAC-12
  20  Michigan State          =  90.36   10   1   73.96( 100)    1   0  |    2   1  |   90.39   20 |   90.43   19 |   90.06   20 |   92.25    7  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
  21  Michigan                =  89.81    7   5   79.61(  24)    0   2  |    2   3  |   89.50   21 |   90.25   21 |   90.32   16 |   89.33   15  BIG TEN
  22  Alabama                 =  89.04    8   4   81.88(  11)    1   3  |    1   4  |   89.01   24 |   89.19   22 |   88.91   22 |   88.36   20  SEC
  23  Auburn                  =  89.02    8   3   72.60( 147)    0   2  |    0   2  |   89.07   23 |   89.00   23 |   88.78   23 |   83.98   46  SEC
  24  West Virginia           =  88.79   10   2   72.89( 134)    1   2  |    3   2  |   89.10   22 |   88.57   25 |   87.90   24 |   85.80   32  BIG 12
  25  Texas A&M               =  88.55   11   1   69.57( 254)    0   0  |    3   0  |   88.91   25 |   88.18   28 |   87.65   27 |   87.05   26  SEC
  26  LSU                     =  88.38   11   0   72.52( 152)    2   0  |    4   0  |   88.57   26 |   88.63   24 |   87.10   31 |   88.42   19  SEC
  27  Indiana                 =  88.33   12   0   71.97( 168)    0   0  |    2   0  |   88.46   27 |   88.33   27 |   87.76   26 |   89.97   11  BIG TEN
  28  Ole Miss                =  88.17   10   1   69.48( 256)    1   1  |    1   1  |   88.38   29 |   88.41   26 |   86.83   32 |   85.18   35  SEC
  29  USC                     =  87.95   11   1   76.30(  52)    1   1  |    1   1  |   88.41   28 |   87.70   29 |   86.49   35 |   86.43   29  BIG TEN
  30  Marquette               =  87.75    8   4   71.34( 187)    0   3  |    0   4  |   88.20   30 |   87.22   33 |   86.80   33 |   79.33   83  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
  31  Louisville              =  87.52    8   4   80.55(  16)    2   2  |    4   2  |   87.54   31 |   87.57   30 |   87.34   30 |   88.17   22  ACC
  32  TCU                     =  87.38    9   2   73.06( 132)    1   1  |    2   2  |   87.50   32 |   87.47   32 |   86.71   34 |   85.56   33  BIG 12
  33  Tennessee               =  87.35    9   3   76.55(  50)    2   0  |    2   3  |   87.28   33 |   87.50   31 |   87.36   29 |   88.07   23  SEC
  34  Arkansas                =  87.16    8   3   70.74( 202)    0   2  |    1   3  |   87.06   34 |   87.13   34 |   87.63   28 |   87.21   25  SEC
  35  Baylor                  =  86.82    7   3   73.68( 109)    1   2  |    1   3  |   86.96   35 |   87.03   35 |   85.84   37 |   83.73   49  BIG 12
  36  Purdue                  =  86.70    6   6   78.06(  34)    0   2  |    1   3  |   86.63   37 |   86.27   38 |   87.78   25 |   83.49   52  BIG TEN
  37  Ohio State              =  86.35    7   5   75.74(  65)    1   3  |    1   3  |   86.37   38 |   86.33   36 |   86.30   36 |   83.13   53  BIG TEN
  38  Oklahoma State          =  86.29    9   3   73.42( 122)    0   1  |    1   1  |   86.75   36 |   85.96   40 |   84.92   44 |   81.78   58  BIG 12
  39  Iowa                    =  86.17    8   4   72.79( 138)    0   1  |    1   3  |   86.28   39 |   86.33   37 |   85.45   39 |   84.10   45  BIG TEN
  40  Cincinnati              =  85.97   10   1   70.63( 208)    0   0  |    0   0  |   86.08   40 |   86.07   39 |   85.33   40 |   85.46   34  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
  41  San Diego State         =  85.88    8   2   74.24(  92)    0   2  |    0   2  |   86.00   41 |   85.94   41 |   85.26   41 |   83.60   50  PAC-12
  42  Saint Mary's            =  85.72    8   4   77.44(  38)    1   1  |    2   2  |   85.88   42 |   85.76   42 |   84.97   43 |   84.36   40  WCC
  43  North Carolina          =  85.52    8   3   75.85(  63)    0   1  |    1   2  |   85.54   43 |   85.49   43 |   85.46   38 |   84.92   37  ACC
  44  NC State                =  85.05    9   3   70.61( 212)    0   0  |    1   1  |   85.07   45 |   85.09   44 |   84.87   45 |   83.75   48  ACC
  45  Saint Louis             =  84.96    8   4   72.22( 161)    0   0  |    1   1  |   85.26   44 |   84.22   46 |   85.05   42 |   82.84   54  A10
  46  SMU                     =  84.13   10   2   68.29( 297)    0   1  |    0   2  |   84.33   46 |   83.57   49 |   84.33   46 |   85.06   36  ACC
  47  Creighton               =  83.84    9   3   79.85(  22)    3   1  |    5   2  |   84.07   48 |   83.54   51 |   83.47   51 |   84.28   43  BIG EAST
  48  Missouri                =  83.75    7   4   69.27( 261)    0   2  |    1   4  |   84.23   47 |   83.32   59 |   82.47   61 |   79.80   78  SEC
  49  Pittsburgh              =  83.67   11   1   74.16(  94)    0   1  |    1   1  |   83.75   49 |   84.24   45 |   82.23   63 |   84.35   41  ACC
  50  Wake Forest             =  83.59    9   3   67.29( 324)    0   1  |    0   2  |   83.60   51 |   83.60   47 |   83.52   49 |   80.40   71  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
  51  Seton Hall              =  83.57   11   1   70.46( 222)    0   1  |    1   1  |   83.59   52 |   83.57   48 |   83.49   50 |   86.43   30  BIG EAST
  52  Georgia                 =  83.51    9   3   70.28( 229)    0   1  |    1   2  |   83.50   53 |   83.34   57 |   83.86   48 |   84.60   39  SEC
  53  Kentucky                =  83.46    8   3   73.49( 118)    1   1  |    2   2  |   83.39   55 |   83.32   58 |   84.02   47 |   86.09   31  SEC
  54  Minnesota               =  83.38    8   4   75.86(  62)    0   2  |    2   3  |   83.63   50 |   83.51   52 |   82.03   68 |   81.40   61  BIG TEN
  55  Florida State           =  83.33    9   3   67.65( 313)    0   2  |    0   3  |   83.45   54 |   83.43   53 |   82.64   59 |   80.78   67  ACC
  56  Virginia Tech           =  83.31    9   3   70.47( 220)    0   1  |    1   3  |   83.35   56 |   83.54   50 |   82.71   57 |   81.78   57  ACC
  57  Murray State            =  83.24   12   1   67.87( 309)    0   0  |    0   1  |   83.31   57 |   83.41   54 |   82.62   60 |   81.05   64  MVC
  58  Boise State             =  83.19    8   3   71.96( 171)    0   1  |    0   1  |   83.09   61 |   83.40   55 |   83.26   52 |   80.78   66  PAC-12
  59  Xavier                  =  83.13    9   3   69.59( 251)    1   1  |    1   3  |   83.28   58 |   83.36   56 |   82.06   67 |   80.28   72  BIG EAST
  60  New Mexico              =  83.10    8   2   71.02( 198)    1   0  |    2   0  |   83.20   59 |   83.21   60 |   82.46   62 |   83.85   47  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
  61  VCU                     =  83.09    9   2   69.41( 258)    0   0  |    0   0  |   83.06   62 |   83.09   61 |   83.17   54 |   83.51   51  A10
  62  Providence              =  82.98    8   4   73.52( 115)    0   3  |    0   3  |   83.05   63 |   82.85   62 |   82.92   56 |   80.67   68  BIG EAST
  63  Syracuse                =  82.91    9   2   64.35( 363)    0   1  |    0   2  |   83.09   60 |   82.33   68 |   83.18   53 |   80.85   65  ACC
  64  Villanova               =  82.71    8   3   74.51(  86)    1   1  |    1   2  |   82.63   66 |   82.70   64 |   83.02   55 |   84.73   38  BIG EAST
  65  Wichita State           =  82.62    8   2   74.13(  96)    0   0  |    0   1  |   82.75   64 |   82.59   65 |   82.09   66 |   82.46   55  AMERICAN
  66  Notre Dame              =  82.59   10   3   73.24( 126)    1   2  |    2   3  |   82.73   65 |   82.72   63 |   81.75   70 |   82.21   56  ACC
  67  High Point              =  82.43   12   0   66.97( 329)    0   0  |    1   0  |   82.49   68 |   82.44   66 |   82.13   64 |   84.32   42  BIG SOUTH
  68  Grand Canyon            =  82.42   10   1   70.23( 233)    0   0  |    1   1  |   82.55   67 |   82.40   67 |   81.87   69 |   84.25   44  MOUNTAIN WEST
  69  DePaul                  =  82.15    8   3   70.70( 203)    0   0  |    1   3  |   82.32   69 |   82.26   69 |   81.18   74 |   79.66   80  BIG EAST
  70  Wisconsin               =  82.11    6   5   74.67(  81)    0   0  |    0   2  |   82.07   71 |   81.89   71 |   82.65   58 |   81.76   59  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
  71  George Washington       =  82.00    9   2   64.83( 357)    0   0  |    0   0  |   82.22   70 |   81.72   72 |   81.55   72 |   78.41   89  A10
  72  Nevada                  =  81.99    8   2   72.81( 137)    0   0  |    1   0  |   82.06   72 |   82.04   70 |   81.59   71 |   81.42   60  MOUNTAIN WEST
  73  South Florida           =  81.35    8   4   71.24( 191)    0   1  |    1   1  |   81.37   74 |   81.33   74 |   81.28   73 |   80.57   69  AMERICAN
  74  Mississippi State       =  81.24    8   4   71.87( 174)    0   0  |    0   2  |   81.43   73 |   81.38   73 |   80.13   81 |   77.38   96  SEC
  75  Arizona State           =  81.14    8   3   70.07( 235)    0   0  |    0   1  |   81.14   75 |   81.22   75 |   80.98   75 |   80.15   73  BIG 12
  76  Oklahoma                =  81.07    8   4   67.83( 310)    0   0  |    2   1  |   80.85   78 |   81.03   76 |   82.12   65 |   79.72   79  SEC
  77  Wyoming                 =  80.81    8   3   70.64( 207)    0   0  |    0   1  |   81.03   76 |   80.67   80 |   80.11   82 |   78.21   90  MOUNTAIN WEST
  78  California              =  80.78    8   3   71.40( 182)    0   2  |    0   3  |   80.85   79 |   80.80   79 |   80.44   78 |   81.39   62  ACC
  79  Oregon State            =  80.77   13   0   65.85( 345)    0   0  |    0   0  |   80.95   77 |   81.02   77 |   79.51   85 |   80.49   70  PAC-12
  80  Butler                  =  80.72    7   5   70.60( 213)    0   1  |    0   3  |   80.71   80 |   81.00   78 |   80.23   80 |   77.39   95  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
  81  Santa Clara             =  80.64    8   5   74.57(  85)    0   0  |    0   0  |   80.63   81 |   80.63   81 |   80.75   76 |   81.19   63  WCC
  82  Rutgers                 =  80.39    7   4   72.27( 160)    1   1  |    1   2  |   80.53   83 |   80.56   82 |   79.49   86 |   77.62   93  BIG TEN
  83  Oregon                  =  80.37    6   5   75.27(  71)    0   3  |    0   4  |   80.53   82 |   80.51   83 |   79.38   87 |   77.39   94  BIG TEN
  84  UCF                     =  80.30    7   5   71.76( 176)    0   1  |    0   2  |   80.23   84 |   80.37   84 |   80.48   77 |   78.48   88  BIG 12
  85  Stanford                =  79.97    8   4   71.40( 181)    0   1  |    0   2  |   79.94   87 |   79.89   87 |   80.25   79 |   79.33   82  ACC
  86  Colorado                =  79.96    6   5   72.79( 139)    0   0  |    0   1  |   80.01   85 |   79.98   86 |   79.72   84 |   77.02   99  BIG 12
  87  Memphis                 =  79.67    7   5   81.74(  12)    1   2  |    3   3  |   79.95   86 |   79.73   88 |   78.38   94 |   79.82   77  AMERICAN
  88  Maryland                =  79.53    6   6   75.43(  68)    0   2  |    1   4  |   79.72   88 |   79.33   89 |   79.06   90 |   75.45  114  BIG TEN
  89  Clemson                 =  79.10    6   6   73.48( 119)    0   1  |    0   3  |   78.98   90 |   78.97   91 |   79.87   83 |   78.94   84  ACC
  90  Seattle U               =  79.00    8   3   67.61( 315)    0   0  |    0   0  |   78.59   94 |   80.04   85 |   78.83   91 |   75.44  115  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
  91  Georgetown              =  79.00    9   3   66.35( 340)    0   2  |    0   3  |   79.03   89 |   79.04   90 |   78.78   92 |   79.92   76  BIG EAST
  92  Washington              =  78.97    6   5   73.47( 120)    0   2  |    0   3  |   78.92   92 |   78.87   93 |   79.36   88 |   79.47   81  BIG TEN
  93  Tulsa                   =  78.95    7   3   67.52( 321)    0   0  |    0   0  |   78.93   91 |   78.93   92 |   79.11   89 |   78.62   86  AMERICAN
  94  Davidson                =  78.55   10   2   68.39( 293)    0   0  |    0   0  |   78.67   93 |   78.48   94 |   78.22   95 |   77.79   92  A10
  95  South Carolina          =  78.33    9   2   67.95( 302)    0   0  |    1   1  |   78.44   95 |   78.38   95 |   77.74   97 |   79.95   75  SEC
  96  George Mason            =  78.01    9   2   62.99( 365)    0   0  |    0   0  |   78.06   96 |   78.05   96 |   77.71   98 |   76.88  101  A10
  97  Akron                   =  77.84    5   3   69.64( 248)    0   0  |    0   0  |   77.75   99 |   77.74   99 |   78.40   93 |   76.72  103  MAC
  98  Wright State            =  77.79    7   3   70.51( 217)    0   0  |    0   0  |   78.00   97 |   78.02   97 |   76.43  104 |   75.25  118  HORIZON
  99  McNeese                 =  77.76    7   2   70.36( 227)    0   0  |    0   0  |   77.66  101 |   77.77   98 |   78.18   96 |   79.97   74  SOUTHLAND
 100  Texas State             =  77.57   12   2   67.88( 308)    0   1  |    0   1  |   77.83   98 |   77.70  100 |   76.18  106 |   76.79  102  PAC-12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 101  UC Santa Barbara        =  77.51    7   1   67.89( 306)    0   0  |    0   0  |   77.69  100 |   77.65  101 |   76.48  103 |   76.02  109  BIG WEST
 102  Boston College          =  77.07    9   3   68.06( 298)    0   0  |    0   1  |   77.18  102 |   77.15  103 |   76.48  102 |   76.32  107  ACC
 103  Colorado State          =  76.97    8   4   73.29( 125)    0   1  |    0   1  |   76.88  104 |   77.16  102 |   77.02  100 |   78.53   87  PAC-12
 104  Illinois State          =  76.94    5   6   73.49( 117)    0   0  |    0   2  |   76.93  103 |   76.99  104 |   76.90  101 |   74.67  128  MVC
 105  Dayton                  =  76.62    6   6   70.58( 214)    0   0  |    0   1  |   76.46  106 |   76.68  105 |   77.24   99 |   75.01  123  A10
 106  Sam Houston             =  76.56    4   6   80.92(  14)    0   2  |    0   2  |   76.72  105 |   76.43  106 |   76.11  107 |   75.15  120  CUSA
 107  UNLV                    =  76.39    6   5   76.16(  57)    0   2  |    0   3  |   76.40  107 |   76.40  107 |   76.29  105 |   76.57  105  MOUNTAIN WEST
 108  Western Kentucky        =  76.07    6   4   73.60( 112)    0   1  |    0   1  |   76.21  108 |   76.11  108 |   75.38  115 |   74.70  126  CUSA
 109  UC Irvine               =  76.03    5   3   71.37( 184)    0   0  |    0   0  |   76.01  110 |   76.11  109 |   76.00  108 |   75.34  117  BIG WEST
 110  St. Bonaventure         =  75.93    9   3   67.90( 305)    0   0  |    0   0  |   76.01  109 |   76.04  110 |   75.36  116 |   75.78  111  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 111  Kansas State            =  75.77    5   6   76.98(  43)    0   3  |    1   3  |   75.82  111 |   75.55  112 |   75.95  109 |   76.33  106  BIG 12
 112  Miami (OH)              =  75.61    7   2   70.50( 218)    0   0  |    0   0  |   75.63  112 |   75.61  111 |   75.48  113 |   78.71   85  MAC
 113  Saint Joseph's          =  75.52    8   2   66.91( 331)    0   0  |    0   0  |   75.48  113 |   75.49  114 |   75.72  110 |   77.06   97  A10
 114  UNC Wilmington          =  75.49    9   1   69.01( 269)    0   0  |    0   0  |   75.48  114 |   75.52  113 |   75.48  114 |   77.86   91  CAA
 115  Stephen F. Austin       =  75.23    6   3   70.63( 209)    0   0  |    0   1  |   75.20  115 |   75.16  115 |   75.52  112 |   76.89  100  SOUTHLAND
 116  Penn State              =  74.94    8   4   68.76( 281)    0   2  |    0   3  |   75.09  116 |   75.04  116 |   74.09  127 |   75.89  110  BIG TEN
 117  Pacific                 =  74.85    6   5   70.62( 211)    0   0  |    0   0  |   74.79  118 |   74.83  117 |   75.18  117 |   73.84  140  WCC
 118  Belmont                 =  74.81    6   4   71.26( 190)    0   0  |    0   0  |   74.68  119 |   74.67  120 |   75.63  111 |   77.03   98  MVC
 119  Rhode Island            =  74.80    8   2   64.89( 355)    0   0  |    0   0  |   74.94  117 |   74.78  118 |   74.21  126 |   74.89  125  A10
 120  Northwestern            =  74.64    6   6   72.71( 146)    0   2  |    0   2  |   74.49  122 |   74.72  119 |   75.10  118 |   76.69  104  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 121  Charlotte               =  74.54    9   2   68.77( 280)    0   0  |    0   0  |   74.63  120 |   74.63  122 |   73.95  129 |   76.17  108  AMERICAN
 122  Montana State           =  74.46    3   6   79.59(  25)    0   2  |    0   3  |   74.52  121 |   74.65  121 |   73.85  130 |   72.60  153  BIG SKY
 123  Washington State        =  74.31    4   8   76.11(  59)    0   1  |    0   1  |   74.33  123 |   74.28  123 |   74.31  122 |   71.75  161  PAC-12
 124  Towson                  =  74.18    6   4   69.67( 246)    0   0  |    0   0  |   74.17  125 |   73.94  125 |   74.66  119 |   72.93  150  CAA
 125  San Diego               =  74.12    8   3   70.40( 224)    0   0  |    0   1  |   74.26  124 |   74.16  124 |   73.42  135 |   74.22  133  WCC
 126  Florida Atlantic        =  73.97    5   4   72.49( 155)    0   0  |    0   0  |   73.92  127 |   73.92  126 |   74.28  123 |   74.69  127  AMERICAN
 127  Richmond                =  73.95    7   4   70.65( 205)    0   0  |    0   0  |   74.07  126 |   73.89  127 |   73.56  134 |   74.05  134  A10
 128  St. Thomas              =  73.89    7   7   68.77( 279)    0   0  |    0   0  |   73.89  128 |   73.70  132 |   74.25  124 |   71.15  174  SUMMIT
 129  Southern Illinois       =  73.82    5   5   68.73( 283)    0   0  |    0   0  |   73.77  129 |   73.74  131 |   74.21  125 |   71.42  166  MVC
 130  San Francisco           =  73.82    8   4   69.65( 247)    0   0  |    0   0  |   73.70  131 |   73.76  129 |   74.40  121 |   75.43  116  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 131  App State               =  73.68    6   4   74.17(  93)    0   1  |    0   1  |   73.75  130 |   73.75  130 |   73.23  138 |   73.88  139  SUN BELT
 132  Arkansas State          =  73.68    9   3   66.97( 330)    0   1  |    0   1  |   73.53  133 |   73.82  128 |   74.06  128 |   74.96  124  SUN BELT
 133  Hawai'i                 =  73.60    5   3   69.16( 265)    0   0  |    0   0  |   73.44  134 |   73.53  135 |   74.41  120 |   74.52  130  MOUNTAIN WEST
 134  Liberty                 =  73.58    5   4   71.62( 178)    0   0  |    0   0  |   73.57  132 |   73.53  134 |   73.74  132 |   73.93  137  CUSA
 135  Siena                   =  73.49   10   3   69.57( 255)    0   1  |    0   1  |   73.38  136 |   73.64  133 |   73.73  133 |   75.65  112  METRO
 136  UIC                     =  73.38    7   3   66.14( 342)    0   0  |    0   1  |   73.32  137 |   73.29  138 |   73.81  131 |   75.22  119  MVC
 137  Marshall                =  73.30    6   5   69.23( 263)    0   0  |    0   2  |   73.41  135 |   73.40  136 |   72.64  145 |   70.99  177  SUN BELT
 138  Portland State          =  73.23    5   4   75.52(  66)    0   0  |    0   1  |   73.15  140 |   73.34  137 |   73.36  136 |   74.41  132  BIG SKY
 139  Furman                  =  73.21    8   2   67.65( 314)    0   0  |    0   0  |   73.28  138 |   73.29  139 |   72.73  142 |   73.98  135  SOCON
 140  North Texas             =  73.16    7   4   70.03( 238)    0   0  |    0   0  |   73.18  139 |   73.21  140 |   73.02  139 |   74.55  129  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 141  Kennesaw State          =  72.98    6   3   67.17( 326)    0   1  |    0   1  |   73.01  143 |   72.75  144 |   73.27  137 |   73.21  145  CUSA
 142  Valparaiso              =  72.94    5   4   70.38( 226)    0   0  |    1   0  |   72.96  144 |   72.90  142 |   72.91  140 |   73.06  149  MVC
 143  Central Arkansas        =  72.94    5   4   80.01(  21)    0   1  |    0   4  |   73.04  142 |   72.95  141 |   72.51  149 |   75.10  122  UAC
 144  Cal State Fullerton     =  72.85    5   4   74.33(  90)    0   2  |    0   3  |   73.05  141 |   72.56  147 |   72.58  146 |   73.11  146  BIG WEST
 145  Fordham                 =  72.71    9   2   65.74( 346)    0   1  |    0   1  |   72.73  146 |   72.78  143 |   72.47  150 |   75.56  113  A10
 146  Tennessee Tech          =  72.60    7   3   73.07( 131)    0   1  |    0   2  |   72.89  145 |   72.70  145 |   71.15  168 |   70.89  180  SOCON
 147  Utah Valley             =  72.58    5   5   72.74( 144)    0   0  |    0   0  |   72.56  147 |   72.62  146 |   72.55  147 |   75.12  121  BIG WEST
 148  Rice                    =  72.43    7   3   71.45( 180)    0   0  |    0   0  |   72.47  149 |   72.42  148 |   72.26  153 |   73.48  143  AMERICAN
 149  Utah                    =  72.38    6   5   68.93( 272)    0   0  |    0   0  |   72.29  150 |   72.34  149 |   72.82  141 |   73.63  141  BIG 12
 150  Duquesne                =  72.32    7   4   64.94( 354)    0   0  |    0   0  |   72.29  151 |   72.29  151 |   72.52  148 |   72.39  156  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 151  James Madison           =  72.31    7   4   69.19( 264)    0   0  |    0   0  |   72.49  148 |   72.25  152 |   71.62  162 |   71.86  159  SUN BELT
 152  Pennsylvania            =  72.14    6   4   69.73( 245)    0   1  |    0   1  |   72.09  152 |   72.11  153 |   72.38  152 |   73.24  144  IVY
 153  Yale                    =  72.05    5   6   73.85( 104)    0   0  |    0   1  |   71.93  153 |   71.97  154 |   72.69  144 |   74.46  131  IVY
 154  Kent State              =  72.00    6   3   70.64( 206)    0   0  |    0   0  |   71.75  154 |   72.32  150 |   72.47  151 |   73.96  136  MAC
 155  William & Mary          =  71.53    4   5   74.36(  88)    0   1  |    0   2  |   71.49  156 |   71.66  155 |   71.48  164 |   72.49  155  CAA
 156  UT Rio Grande Valley    =  71.48    4   5   73.08( 130)    0   0  |    0   0  |   71.38  160 |   71.39  160 |   72.09  154 |   72.65  152  SOUTHLAND
 157  Tennessee State         =  71.47    3   4   76.92(  44)    0   0  |    0   2  |   71.44  157 |   71.41  158 |   71.69  160 |   70.50  189  OVC
 158  Northern Iowa           =  71.46    3   7   75.15(  74)    0   2  |    0   2  |   71.19  164 |   71.40  159 |   72.72  143 |   73.48  142  MVC
 159  Fresno State            =  71.45    7   4   67.61( 316)    0   0  |    0   0  |   71.35  161 |   71.37  161 |   72.04  155 |   73.90  138  PAC-12
 160  Old Dominion            =  71.43    7   4   70.52( 216)    0   1  |    0   1  |   71.57  155 |   71.60  156 |   70.49  185 |   71.56  162  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 161  Cornell                 =  71.39    5   4   67.54( 319)    0   0  |    0   0  |   71.34  162 |   71.21  165 |   71.89  156 |   71.18  173  IVY
 162  South Dakota State      =  71.27    6   4   68.50( 290)    0   0  |    0   0  |   71.32  163 |   71.29  162 |   71.01  173 |   71.27  170  SUMMIT
 163  Loyola Chicago          =  71.24    6   4   69.83( 243)    0   0  |    0   0  |   71.43  158 |   71.28  163 |   70.37  188 |   70.42  190  A10
 164  UT Martin               =  71.20    5   6   72.11( 164)    0   0  |    0   0  |   71.39  159 |   71.19  166 |   70.39  187 |   69.63  205  OVC
 165  Georgia Tech            =  71.20    7   5   65.55( 350)    0   1  |    0   1  |   71.16  166 |   71.18  168 |   71.38  166 |   71.77  160  ACC
 166  Temple                  =  71.19    5   6   70.76( 201)    0   0  |    0   0  |   71.02  172 |   71.22  164 |   71.84  158 |   71.49  164  AMERICAN
 167  Hofstra                 =  71.18    3   8   74.34(  89)    0   0  |    0   2  |   70.86  176 |   71.54  157 |   71.87  157 |   70.69  184  CAA
 168  Campbell                =  71.17    5   7   74.48(  87)    0   1  |    0   2  |   71.09  168 |   71.12  170 |   71.60  163 |   70.73  182  CAA
 169  Charleston              =  71.14    4   5   72.10( 165)    0   0  |    0   0  |   71.16  165 |   71.18  167 |   70.99  174 |   71.20  172  CAA
 170  Loyola Marymount        =  71.09    5   7   69.86( 242)    0   0  |    0   0  |   71.07  169 |   71.04  172 |   71.27  167 |   70.30  193  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 171  Drake                   =  71.09    6   5   68.48( 292)    0   1  |    0   1  |   71.02  173 |   71.09  171 |   71.38  165 |   70.79  181  MVC
 172  Idaho                   =  71.08    2   7   73.21( 127)    0   0  |    0   0  |   70.96  174 |   71.00  173 |   71.78  159 |   68.64  220  BIG SKY
 173  Toledo                  =  71.07    6   6   72.08( 166)    0   1  |    0   1  |   71.04  170 |   71.15  169 |   71.08  170 |   72.91  151  MAC
 174  Middle Tennessee        =  71.02    6   5   72.77( 141)    0   2  |    0   2  |   70.93  175 |   70.90  174 |   71.64  161 |   73.10  148  CUSA
 175  Columbia                =  70.92    8   4   64.83( 358)    0   1  |    0   1  |   71.11  167 |   70.59  180 |   70.71  178 |   71.56  163  IVY
 176  Louisiana Tech          =  70.78    7   4   70.05( 236)    0   0  |    0   1  |   70.73  178 |   70.78  176 |   71.02  172 |   73.10  147  SUN BELT
 177  Lamar                   =  70.76    4   5   67.99( 299)    0   0  |    0   0  |   71.03  171 |   70.46  186 |   70.14  191 |   67.83  233  SOUTHLAND
 178  Texas A&M-Corpus Christ =  70.74    3   6   76.90(  45)    0   0  |    0   0  |   70.71  179 |   70.72  177 |   70.93  175 |   70.62  185  SOUTHLAND
 179  Delaware                =  70.70    6   4   72.55( 149)    0   1  |    0   1  |   70.76  177 |   70.70  178 |   70.48  186 |   70.89  178  CUSA
 180  Florida International   =  70.64    6   4   70.24( 231)    0   0  |    0   0  |   70.61  181 |   70.48  183 |   71.03  171 |   72.17  157  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 181  San José State          =  70.63    7   4   66.84( 332)    0   0  |    0   0  |   70.65  180 |   70.60  179 |   70.58  180 |   71.29  168  MOUNTAIN WEST
 182  Bowling Green           =  70.62    5   5   67.68( 312)    0   0  |    0   1  |   70.50  183 |   70.80  175 |   70.81  177 |   70.70  183  MAC
 183  Stony Brook             =  70.51    6   3   67.81( 311)    0   0  |    0   1  |   70.50  182 |   70.51  181 |   70.57  181 |   71.05  176  CAA
 184  UT Arlington            =  70.44    4   5   74.00(  98)    0   0  |    0   1  |   70.43  186 |   70.46  185 |   70.50  184 |   72.10  158  UAC
 185  Princeton               =  70.43    6   5   71.90( 172)    0   0  |    0   0  |   70.47  184 |   70.51  182 |   70.10  192 |   70.36  191  IVY
 186  Ohio                    =  70.42    6   3   68.93( 273)    0   0  |    0   1  |   70.47  185 |   70.45  187 |   70.14  190 |   71.42  165  MAC
 187  East Tennessee State    =  70.38    6   5   67.99( 300)    0   0  |    0   1  |   70.34  188 |   70.40  188 |   70.52  182 |   71.09  175  SOCON
 188  Cal State Northridge    =  70.34    4   5   71.29( 188)    0   0  |    0   0  |   70.31  189 |   70.29  189 |   70.60  179 |   70.61  186  BIG WEST
 189  New Mexico State        =  70.31    2   8   76.29(  54)    0   1  |    0   3  |   70.22  190 |   70.18  190 |   70.92  176 |   67.84  232  CUSA
 190  Western Michigan        =  70.25    6   3   68.50( 291)    0   0  |    0   0  |   70.38  187 |   70.46  184 |   69.34  200 |   69.87  202  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 191  UAB                     =  70.21    5   7   70.03( 237)    0   0  |    0   0  |   70.17  191 |   70.12  191 |   70.52  183 |   71.24  171  AMERICAN
 192  UC Davis                =  70.10    7   4   64.50( 360)    0   0  |    0   0  |   69.88  194 |   70.04  194 |   71.13  169 |   70.19  197  MOUNTAIN WEST
 193  UTEP                    =  69.95    6   3   66.71( 335)    0   0  |    0   0  |   70.03  192 |   70.07  192 |   69.42  198 |   69.66  204  MOUNTAIN WEST
 194  Massachusetts           =  69.89    5   5   69.26( 262)    0   0  |    0   1  |   69.93  193 |   69.94  195 |   69.61  195 |   69.71  203  MAC
 195  Queens University       =  69.73    7   7   75.43(  67)    0   2  |    0   5  |   69.48  198 |   70.05  193 |   70.20  189 |   72.50  154  ATLANTIC SUN
 196  American University     =  69.55    6   6   72.78( 140)    0   0  |    0   1  |   69.62  195 |   69.47  197 |   69.37  199 |   69.36  212  PATRIOT
 197  Pepperdine              =  69.47    6   4   67.58( 317)    0   0  |    0   0  |   69.57  196 |   69.49  196 |   69.01  206 |   68.43  223  WCC
 198  Boston University       =  69.47    7   4   69.06( 266)    0   0  |    0   0  |   69.50  197 |   69.47  198 |   69.29  201 |   70.31  192  PATRIOT
 199  Mercer                  =  69.36    4   7   77.10(  41)    0   1  |    0   1  |   69.33  201 |   69.33  199 |   69.51  196 |   70.57  188  SOCON
 200  Buffalo                 =  69.30    3   6   72.88( 135)    0   0  |    0   1  |   69.23  202 |   69.27  200 |   69.66  193 |   68.56  221  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 201  Eastern Michigan        =  69.26    6   4   68.77( 278)    0   0  |    0   0  |   69.35  200 |   69.12  202 |   69.17  202 |   70.18  198  MAC
 202  Colgate                 =  69.18    4   6   75.11(  76)    0   1  |    0   1  |   69.42  199 |   68.65  207 |   69.14  203 |   69.29  213  PATRIOT
 203  Eastern Washington      =  68.94    2   8   79.07(  26)    0   0  |    0   0  |   68.72  205 |   69.18  201 |   69.44  197 |   70.16  201  BIG SKY
 204  Bethune-Cookman         =  68.93    0  10   85.13(   4)    0   2  |    0   5  |   69.02  204 |   68.98  203 |   68.48  215 |   63.60  298  SWAC
 205  Northern Illinois       =  68.90    7   4   72.03( 167)    0   0  |    0   1  |   69.15  203 |   68.90  204 |   67.81  229 |   68.95  218  HORIZON
 206  Samford                 =  68.73    4   4   72.13( 162)    0   0  |    0   0  |   68.72  206 |   68.72  206 |   68.77  210 |   70.29  194  SOCON
 207  Denver                  =  68.61    3   9   73.63( 111)    0   1  |    0   1  |   68.67  207 |   68.54  209 |   68.47  216 |   65.93  269  WCC
 208  Howard                  =  68.55    6   6   67.95( 303)    0   0  |    0   0  |   68.45  211 |   68.87  205 |   68.42  220 |   69.60  206  MEAC
 209  Tulane                  =  68.49    5   6   66.98( 328)    0   0  |    0   0  |   68.45  210 |   68.38  214 |   68.86  209 |   67.10  246  AMERICAN
 210  Merrimack               =  68.45    4   8   70.56( 215)    0   2  |    0   2  |   68.37  213 |   68.41  213 |   68.87  208 |   67.24  244  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 211  Green Bay               =  68.45    4   7   72.74( 143)    0   0  |    0   1  |   68.41  212 |   68.53  210 |   68.50  212 |   68.12  228  HORIZON
 212  Florida Gulf Coast      =  68.41    3   7   72.96( 133)    0   0  |    0   0  |   68.46  209 |   68.49  211 |   68.01  225 |   66.17  262  ATLANTIC SUN
 213  Elon                    =  68.39    5   6   72.51( 153)    0   0  |    0   1  |   68.51  208 |   68.43  212 |   67.83  228 |   69.15  216  CAA
 214  UC San Diego            =  68.36    3   6   72.53( 151)    0   1  |    0   1  |   68.21  216 |   68.32  215 |   69.09  204 |   70.61  187  BIG WEST
 215  Portland                =  68.31    4   7   72.57( 148)    0   0  |    0   0  |   68.27  214 |   68.31  216 |   68.46  217 |   69.51  209  WCC
 216  Utah Tech               =  68.24    3   6   76.61(  48)    0   1  |    0   1  |   68.11  217 |   68.19  218 |   68.93  207 |   69.57  207  BIG SKY
 217  Montana                 =  68.22    3   6   77.45(  36)    0   1  |    0   1  |   68.01  221 |   68.56  208 |   68.50  213 |   70.21  195  BIG SKY
 218  Houston Christian       =  68.18    6   3   64.05( 364)    0   0  |    0   0  |   68.22  215 |   68.19  217 |   68.02  224 |   67.26  243  SOUTHLAND
 219  Harvard                 =  68.13    1   8   72.45( 156)    0   1  |    0   1  |   68.05  218 |   67.98  224 |   68.73  211 |   66.14  263  IVY
 220  Tarleton State          =  68.11    4   4   71.88( 173)    0   0  |    0   2  |   68.01  222 |   68.17  219 |   68.45  218 |   70.20  196  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 221  Northeastern            =  68.03    5   7   73.66( 110)    0   1  |    0   1  |   68.04  219 |   68.05  221 |   67.98  227 |   67.89  231  CAA
 222  Austin Peay             =  68.03    1   7   75.81(  64)    0   0  |    0   0  |   68.00  223 |   68.03  222 |   68.16  222 |   67.39  242  UAC
 223  Cal Poly                =  68.02    2   7   78.24(  33)    0   1  |    0   1  |   68.02  220 |   68.05  220 |   68.00  226 |   67.92  230  BIG WEST
 224  Troy                    =  68.02    4   7   70.46( 223)    0   0  |    0   1  |   67.95  225 |   67.94  227 |   68.49  214 |   69.13  217  SUN BELT
 225  Western Carolina        =  67.97    2   6   78.95(  28)    0   1  |    0   3  |   68.00  224 |   68.01  223 |   67.79  230 |   67.49  239  SOCON
 226  Youngstown State        =  67.92    5   6   75.11(  75)    0   0  |    0   3  |   67.87  227 |   67.97  225 |   68.08  223 |   71.27  169  HORIZON
 227  Radford                 =  67.85    3   7   74.95(  79)    0   0  |    0   1  |   67.92  226 |   67.95  226 |   67.42  236 |   67.07  247  BIG SOUTH
 228  Oral Roberts            =  67.62    4   5   76.85(  46)    0   0  |    0   3  |   67.67  229 |   67.65  229 |   67.32  238 |   68.32  226  SUMMIT
 229  Northern Arizona        =  67.60    2   7   80.06(  20)    0   2  |    0   2  |   67.70  228 |   67.65  230 |   67.08  242 |   65.02  282  BIG SKY
 230  California Baptist      =  67.57    5   6   69.30( 260)    0   0  |    0   0  |   67.00  242 |   67.79  228 |   69.62  194 |   71.36  167  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 231  Northern Colorado       =  67.51    3   6   73.85( 103)    0   1  |    0   1  |   67.22  236 |   67.38  235 |   69.02  205 |   70.89  179  BIG SKY
 232  Drexel                  =  67.49    5   6   70.28( 228)    0   1  |    0   2  |   67.47  231 |   67.50  232 |   67.58  232 |   69.42  210  CAA
 233  Bradley                 =  67.44    2   7   69.57( 253)    0   0  |    0   0  |   67.28  235 |   67.27  238 |   68.45  219 |   68.28  227  MVC
 234  Long Beach State        =  67.42    4   7   75.32(  70)    0   1  |    0   1  |   67.40  232 |   67.41  233 |   67.54  234 |   69.36  211  BIG WEST
 235  Jacksonville State      =  67.41    5   6   69.46( 257)    0   1  |    0   1  |   67.33  233 |   67.39  234 |   67.73  231 |   69.25  215  CUSA
 236  North Dakota State      =  67.40    2  11   75.42(  69)    0   0  |    0   1  |   67.21  237 |   67.27  237 |   68.42  221 |   67.40  241  SUMMIT
 237  Chattanooga             =  67.32    5   4   66.41( 337)    0   0  |    0   1  |   67.47  230 |   67.51  231 |   66.31  255 |   66.26  261  SOCON
 238  Evansville              =  67.24    5   5   69.35( 259)    0   0  |    0   1  |   67.32  234 |   67.21  239 |   67.01  243 |   67.14  245  MVC
 239  La Salle                =  67.16    6   5   69.03( 268)    0   1  |    0   1  |   67.09  239 |   67.11  241 |   67.55  233 |   70.16  199  A10
 240  South Alabama           =  67.13    6   6   69.57( 252)    0   0  |    0   1  |   67.07  240 |   67.29  236 |   67.12  241 |   70.16  200  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 241  UMass Lowell            =  67.05    6   6   70.26( 230)    0   0  |    0   1  |   67.18  238 |   67.19  240 |   66.24  256 |   66.48  256  AM. EAST
 242  Monmouth                =  66.99    1  11   76.15(  58)    0   1  |    0   4  |   66.98  243 |   66.94  243 |   67.13  240 |   65.45  273  CAA
 243  Georgia State           =  66.94    4   8   67.93( 304)    0   0  |    0   0  |   67.02  241 |   67.02  242 |   66.48  253 |   62.87  310  SUN BELT
 244  Northwestern State      =  66.82    3   6   77.25(  40)    0   0  |    0   1  |   66.78  244 |   66.74  245 |   67.14  239 |   66.98  249  SOUTHLAND
 245  Indiana State           =  66.79    3   7   68.97( 270)    0   0  |    0   0  |   66.70  246 |   66.68  246 |   67.37  237 |   66.06  267  MVC
 246  UC Riverside            =  66.75    2   6   73.84( 105)    0   0  |    0   0  |   66.76  245 |   66.81  244 |   66.60  249 |   66.30  259  BIG WEST
 247  Oakland                 =  66.54    1  12   83.74(   9)    0   3  |    0   5  |   66.30  251 |   66.57  247 |   67.50  235 |   67.42  240  HORIZON
 248  Lipscomb                =  66.47    3   9   75.20(  73)    0   1  |    0   4  |   66.46  247 |   66.40  248 |   66.69  248 |   66.93  250  ATLANTIC SUN
 249  Abilene Christian       =  66.45    3   5   71.81( 175)    0   0  |    0   0  |   66.38  249 |   66.37  251 |   66.85  245 |   67.59  237  UAC
 250  Southern Miss           =  66.43    4   7   71.36( 186)    0   1  |    0   1  |   66.39  248 |   66.39  249 |   66.70  247 |   67.80  234  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 251  North Dakota            =  66.39    6   6   69.86( 241)    0   0  |    0   0  |   66.29  252 |   66.38  250 |   66.83  246 |   68.45  222  SUMMIT
 252  Charleston Southern     =  66.38    4   7   68.80( 276)    0   0  |    0   1  |   66.35  250 |   66.36  252 |   66.57  251 |   66.10  265  BIG SOUTH
 253  Presbyterian            =  66.10    3   7   73.40( 123)    0   0  |    0   1  |   66.03  254 |   66.02  254 |   66.55  252 |   66.06  266  BIG SOUTH
 254  Vermont                 =  66.08    3  10   70.39( 225)    0   1  |    0   1  |   66.05  253 |   66.10  253 |   66.16  257 |   64.02  296  AM. EAST
 255  Iona                    =  66.02    6   7   66.57( 336)    0   1  |    0   1  |   65.95  255 |   65.96  256 |   66.43  254 |   66.51  254  METRO
 256  Dartmouth               =  65.80    3   6   68.61( 287)    0   0  |    0   0  |   65.74  258 |   65.77  262 |   66.14  261 |   64.59  288  IVY
 257  Bellarmine              =  65.76    5   7   72.83( 136)    0   1  |    0   2  |   65.74  257 |   65.79  261 |   65.74  267 |   67.55  238  ATLANTIC SUN
 258  Omaha                   =  65.72    3   7   75.25(  72)    0   3  |    0   3  |   65.51  261 |   65.97  255 |   66.14  260 |   66.61  252  SUMMIT
 259  Coastal Carolina        =  65.67    5   6   70.46( 221)    0   1  |    0   2  |   65.37  266 |   65.86  259 |   66.59  250 |   67.93  229  SUN BELT
 260  Cal State Bakersfield   =  65.67    4   4   68.56( 288)    0   0  |    0   0  |   65.81  256 |   65.81  260 |   64.78  281 |   64.27  295  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 261  Missouri State          =  65.66    2   5   69.62( 249)    0   0  |    0   0  |   65.42  264 |   65.95  257 |   66.13  262 |   67.65  236  CUSA
 262  Wofford                 =  65.63    3   7   71.54( 179)    0   0  |    0   2  |   65.51  262 |   65.61  264 |   66.15  259 |   66.29  260  SOCON
 263  Longwood                =  65.60    5   6   68.81( 275)    0   0  |    0   0  |   65.59  260 |   65.60  265 |   65.60  270 |   66.73  251  BIG SOUTH
 264  Milwaukee               =  65.59    1  11   78.54(  31)    0   1  |    0   3  |   65.63  259 |   65.73  263 |   65.16  278 |   63.50  303  HORIZON
 265  Idaho State             =  65.54    2   8   76.03(  60)    0   1  |    0   1  |   65.41  265 |   65.90  258 |   65.46  273 |   65.95  268  BIG SKY
 266  Robert Morris           =  65.54    2   9   73.57( 113)    0   0  |    0   1  |   65.32  268 |   65.32  269 |   66.85  244 |   67.05  248  HORIZON
 267  UNC Asheville           =  65.47    3   8   71.96( 169)    0   0  |    0   0  |   65.35  267 |   65.37  268 |   66.15  258 |   65.93  270  BIG SOUTH
 268  East Carolina           =  65.40    4   7   66.38( 338)    0   0  |    0   0  |   65.43  263 |   65.43  266 |   65.20  277 |   64.83  283  AMERICAN
 269  Quinnipiac              =  65.26    3   7   67.96( 301)    0   1  |    0   1  |   65.12  271 |   65.21  272 |   65.97  266 |   65.26  278  METRO
 270  Fairfield               =  65.25    7   4   64.84( 356)    0   0  |    0   0  |   65.00  274 |   65.41  267 |   66.04  265 |   68.89  219  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 271  Georgia Southern        =  65.24    4   9   68.63( 286)    0   0  |    0   0  |   65.17  269 |   65.28  271 |   65.46  274 |   65.43  274  SUN BELT
 272  South Dakota            =  65.23    4   8   68.30( 296)    0   1  |    0   1  |   65.13  270 |   65.28  270 |   65.56  272 |   64.79  284  SUMMIT
 273  Marist                  =  65.22    3   6   65.45( 351)    0   0  |    0   0  |   65.10  272 |   65.05  274 |   66.05  264 |   65.49  272  METRO
 274  Winthrop                =  65.07    1  11   72.50( 154)    0   2  |    0   2  |   64.89  275 |   64.94  275 |   66.07  263 |   63.90  297  BIG SOUTH
 275  Lindenwood              =  65.04    2   7   72.39( 158)    0   1  |    0   2  |   65.07  273 |   64.65  281 |   65.67  268 |   64.42  292  OVC
 276  Long Island University  =  64.94    2  11   76.17(  56)    0   0  |    0   1  |   64.86  276 |   64.84  278 |   65.42  275 |   65.87  271  NEC
 277  SIU Edwardsville        =  64.88    3   6   70.01( 239)    0   1  |    0   2  |   64.85  277 |   64.68  280 |   65.34  276 |   65.38  275  OVC
 278  Jacksonville            =  64.83    1   9   79.80(  23)    0   1  |    0   2  |   64.74  279 |   64.88  277 |   65.11  280 |   61.96  320  ATLANTIC SUN
 279  Central Michigan        =  64.74    3   7   73.46( 121)    0   0  |    0   1  |   64.78  278 |   64.89  276 |   64.29  290 |   66.58  253  MAC
 280  IU Indianapolis         =  64.68    5   6   68.69( 285)    0   0  |    0   0  |   64.69  281 |   64.71  279 |   64.56  282 |   65.27  277  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 281  LSU New Orleans         =  64.62    1   8   72.73( 145)    0   2  |    0   3  |   64.45  284 |   64.45  284 |   65.66  269 |   64.68  286  SOUTHLAND
 282  East Texas A&M          =  64.61    3   7   77.45(  37)    0   0  |    0   0  |   64.72  280 |   64.48  283 |   64.36  287 |   67.66  235  SOUTHLAND
 283  Northern Kentucky       =  64.61    5   6   68.74( 282)    0   1  |    0   2  |   64.12  289 |   65.20  273 |   65.59  271 |   69.26  214  HORIZON
 284  Grambling               =  64.58    4   6   73.95( 101)    0   2  |    0   2  |   64.60  282 |   64.58  282 |   64.48  285 |   66.38  258  SWAC
 285  Sacramento State        =  64.45    0   7   74.77(  80)    0   0  |    0   0  |   64.44  285 |   64.42  286 |   64.56  283 |   62.87  311  BIG WEST
 286  North Carolina A&T      =  64.41    4   5   65.57( 349)    0   0  |    0   0  |   64.52  283 |   64.24  287 |   64.24  292 |   64.63  287  CAA
 287  Little Rock             =  64.40    3   7   70.69( 204)    0   0  |    0   0  |   64.38  286 |   64.43  285 |   64.42  286 |   63.38  305  UAC
 288  Ball State              =  64.14    2   7   71.19( 194)    0   0  |    0   1  |   64.13  288 |   64.07  289 |   64.32  289 |   63.27  307  MAC
 289  SE Louisiana            =  64.08    5   7   77.32(  39)    0   2  |    0   3  |   63.95  293 |   64.14  288 |   64.53  284 |   69.52  208  SOUTHLAND
 290  Lehigh                  =  64.06    4   5   66.19( 341)    0   0  |    0   1  |   64.29  287 |   63.48  295 |   64.18  293 |   64.58  290  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 291  Weber State             =  64.03    3   8   75.09(  77)    0   2  |    0   2  |   63.85  294 |   63.84  292 |   65.15  279 |   68.42  225  BIG SKY
 292  Lafayette               =  63.97    3   7   68.55( 289)    0   0  |    0   0  |   63.99  291 |   64.00  290 |   63.82  298 |   61.64  328  PATRIOT
 293  Eastern Kentucky        =  63.84    2   6   72.32( 159)    0   1  |    0   1  |   64.02  290 |   63.48  294 |   63.76  299 |   64.45  291  UAC
 294  UNC Greensboro          =  63.84    2   8   73.13( 129)    0   0  |    0   1  |   63.84  295 |   63.83  293 |   63.84  297 |   62.15  317  SOCON
 295  Kansas City             =  63.82    5   7   67.26( 325)    0   0  |    0   1  |   63.97  292 |   63.94  291 |   62.93  306 |   61.01  338  SUMMIT
 296  Southeast Missouri Stat =  63.52    2   8   73.94( 102)    0   0  |    0   1  |   63.48  297 |   63.40  297 |   63.90  296 |   64.59  289  OVC
 297  Louisiana               =  63.49    1   8   71.69( 177)    0   0  |    0   1  |   63.49  296 |   63.42  296 |   63.61  300 |   60.54  341  SUN BELT
 298  Incarnate Word          =  63.16    0  11   80.49(  17)    0   2  |    0   3  |   63.03  300 |   62.96  300 |   64.14  294 |   62.84  313  SOUTHLAND
 299  Purdue Fort Wayne       =  63.15    4   6   67.52( 320)    0   0  |    0   0  |   63.08  298 |   63.21  298 |   63.32  302 |   66.11  264  HORIZON
 300  Saint Peter's           =  63.07    2   8   70.48( 219)    0   0  |    0   0  |   62.88  301 |   62.85  301 |   64.35  288 |   63.56  300  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 301  Prairie View A&M        =  62.99    0   8   83.78(   8)    0   1  |    0   4  |   63.03  299 |   62.99  299 |   62.80  307 |   61.53  330  SWAC
 302  Brown                   =  62.85    3   8   65.63( 347)    0   0  |    0   0  |   62.79  302 |   62.80  303 |   63.23  303 |   61.67  327  IVY
 303  Southern Utah           =  62.81    0  10   76.30(  53)    0   1  |    0   2  |   62.71  303 |   62.75  304 |   63.35  301 |   61.45  331  BIG SKY
 304  UMBC                    =  62.79    4   8   71.11( 196)    0   0  |    0   2  |   62.62  304 |   62.58  307 |   63.92  295 |   66.50  255  AM. EAST
 305  Sacred Heart            =  62.63    3   8   67.55( 318)    0   0  |    0   0  |   62.54  305 |   62.59  306 |   63.09  304 |   62.34  316  METRO
 306  Navy                    =  62.55    5   6   65.58( 348)    0   0  |    0   0  |   62.10  310 |   62.66  305 |   64.27  291 |   68.42  224  PATRIOT
 307  Stetson                 =  62.53    0   9   86.40(   3)    0   2  |    0   4  |   62.52  306 |   62.50  309 |   62.62  309 |   61.89  323  ATLANTIC SUN
 308  North Florida           =  62.53    5   5   69.82( 244)    0   2  |    0   2  |   62.52  307 |   62.53  308 |   62.57  311 |   65.20  280  ATLANTIC SUN
 309  Fairleigh Dickinson     =  62.44    5   4   71.96( 170)    0   1  |    0   1  |   62.22  309 |   62.82  302 |   62.70  308 |   66.46  257  NEC
 310  Wagner                  =  62.39    1   9   84.79(   6)    0   3  |    0   4  |   62.40  308 |   62.27  310 |   62.55  312 |   62.84  312  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 311  Southern                =  62.06    0   9   88.39(   1)    0   3  |    0   5  |   61.93  311 |   62.05  311 |   62.58  310 |   63.26  308  SWAC
 312  Nicholls                =  61.96    1  10   72.54( 150)    0   0  |    0   1  |   61.93  312 |   61.92  313 |   62.17  316 |   63.24  309  SOUTHLAND
 313  The Citadel             =  61.91    3   6   71.36( 185)    0   0  |    0   0  |   61.91  313 |   61.92  314 |   61.89  321 |   61.91  321  SOCON
 314  Alabama A&M             =  61.88    3   5   70.91( 199)    0   0  |    0   0  |   61.88  315 |   61.89  316 |   61.82  322 |   63.30  306  SWAC
 315  Hampton                 =  61.86    1   9   72.12( 163)    0   0  |    0   1  |   61.77  316 |   61.82  317 |   62.34  313 |   61.90  322  CAA
 316  Bryant                  =  61.83    3   8   72.40( 157)    0   0  |    0   0  |   61.91  314 |   61.95  312 |   61.28  326 |   61.63  329  AM. EAST
 317  Air Force               =  61.75    5   5   66.35( 339)    0   0  |    0   0  |   61.76  317 |   61.75  318 |   61.70  323 |   63.55  301  MOUNTAIN WEST
 318  Stonehill               =  61.67    3   6   74.15(  95)    0   1  |    0   1  |   61.51  320 |   61.73  319 |   62.23  314 |   63.56  299  NEC
 319  Central Connecticut     =  61.59    4   6   69.59( 250)    0   0  |    0   0  |   61.34  323 |   61.90  315 |   62.07  317 |   65.30  276  NEC
 320  Mercyhurst              =  61.51    4   8   73.81( 107)    0   1  |    0   2  |   61.45  321 |   61.36  324 |   62.02  319 |   65.05  281  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 321  Le Moyne                =  61.46    2   9   71.23( 193)    0   1  |    0   3  |   61.41  322 |   61.34  325 |   61.91  320 |   61.15  334  NEC
 322  New Hampshire           =  61.42    5   7   68.38( 294)    0   0  |    0   1  |   61.58  318 |   61.38  323 |   60.85  330 |   62.46  315  AM. EAST
 323  North Alabama           =  61.41    2   6   76.22(  55)    0   1  |    0   1  |   61.53  319 |   61.52  321 |   60.67  331 |   61.97  319  UAC
 324  Morehead State          =  61.33    3   8   71.24( 192)    0   0  |    0   2  |   61.21  324 |   61.23  326 |   62.03  318 |   63.54  302  OVC
 325  Manhattan               =  61.29    5   7   65.22( 352)    0   1  |    0   1  |   61.19  325 |   61.03  327 |   62.21  315 |   62.47  314  METRO
 326  Bucknell                =  61.12    3   9   73.15( 128)    0   1  |    0   1  |   61.05  326 |   60.99  328 |   61.67  324 |   63.46  304  PATRIOT
 327  Detroit Mercy           =  61.04    1   8   73.77( 108)    0   1  |    0   2  |   60.41  334 |   61.45  322 |   62.96  305 |   65.26  279  HORIZON
 328  Cleveland State         =  60.92    3   6   72.75( 142)    0   0  |    0   1  |   60.61  330 |   61.55  320 |   61.10  327 |   64.28  294  HORIZON
 329  Chicago State           =  60.78    4   9   75.97(  61)    0   1  |    0   2  |   60.88  327 |   60.40  332 |   61.08  328 |   64.74  285  NEC
 330  Southern Indiana        =  60.46    2   8   68.95( 271)    0   1  |    0   1  |   60.44  332 |   60.44  330 |   60.59  332 |   59.39  344  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 331  VMI                     =  60.45    4   5   64.48( 361)    0   0  |    0   1  |   60.61  329 |   60.49  329 |   59.71  340 |   58.66  349  SOCON
 332  New Haven               =  60.41    3   6   67.11( 327)    0   0  |    0   0  |   60.43  333 |   60.31  333 |   60.51  334 |   61.69  326  NEC
 333  West Florida            =  60.39    1   9   68.71( 284)    0   0  |    0   0  |   60.45  331 |   60.42  331 |   60.08  336 |   57.79  352  ATLANTIC SUN
 334  South Carolina Upstate  =  60.36    3   9   67.45( 322)    0   0  |    0   0  |   60.19  337 |   60.24  334 |   61.30  325 |   61.03  337  BIG SOUTH
 335  Army                    =  60.27    4   7   64.80( 359)    0   1  |    0   1  |   60.30  335 |   60.08  337 |   60.52  333 |   61.03  336  PATRIOT
 336  West Georgia            =  60.23    1   8   74.65(  82)    0   1  |    0   1  |   60.07  338 |   60.20  335 |   60.98  329 |   61.10  335  UAC
 337  UTSA                    =  60.19    4   7   67.35( 323)    0   0  |    0   1  |   60.62  328 |   59.39  341 |   59.81  339 |   62.04  318  AMERICAN
 338  Binghamton              =  60.11    5   5   66.08( 343)    0   0  |    0   0  |   60.20  336 |   60.19  336 |   59.61  341 |   61.43  332  AM. EAST
 339  Texas Southern          =  59.94    0  10   80.76(  15)    0   0  |    0   2  |   59.86  340 |   59.89  338 |   60.36  335 |   58.47  350  SWAC
 340  Alabama State           =  59.87    2   7   81.96(  10)    0   2  |    0   3  |   59.90  339 |   59.81  339 |   59.91  337 |   64.33  293  SWAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 341  Maine                   =  59.67    4   9   68.81( 274)    0   0  |    0   0  |   59.72  341 |   59.72  340 |   59.32  343 |   61.26  333  AM. EAST
 342  UL Monroe               =  59.10    1  11   78.54(  32)    0   1  |    0   4  |   59.23  342 |   58.85  343 |   58.96  347 |   57.02  357  SUN BELT
 343  Niagara                 =  58.78    4   6   64.44( 362)    0   2  |    0   2  |   58.68  343 |   58.72  344 |   59.31  344 |   60.59  339  METRO
 344  Loyola Maryland         =  58.75    2   7   68.79( 277)    0   1  |    0   1  |   58.51  346 |   58.72  345 |   59.84  338 |   60.54  340  PATRIOT
 345  Norfolk State           =  58.72    1  11   73.98(  99)    0   0  |    0   1  |   58.48  347 |   58.87  342 |   59.51  342 |   59.36  345  MEAC
 346  Delaware State          =  58.61    3   8   65.99( 344)    0   1  |    0   1  |   58.65  344 |   58.66  346 |   58.34  351 |   57.04  356  MEAC
 347  South Carolina State    =  58.55    3   8   68.33( 295)    0   0  |    0   0  |   58.58  345 |   58.58  347 |   58.37  350 |   58.82  347  MEAC
 348  Eastern Illinois        =  58.30    1  10   77.54(  35)    0   2  |    0   4  |   58.17  348 |   58.21  349 |   59.00  345 |   59.21  346  OVC
 349  North Carolina Central  =  58.03    0  11   76.99(  42)    0   1  |    0   1  |   58.06  349 |   58.07  350 |   57.79  353 |   54.79  361  MEAC
 350  Mount St. Mary's        =  57.90    3   9   67.88( 307)    0   1  |    0   2  |   57.60  353 |   58.30  348 |   58.48  349 |   61.72  324  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 351  UAlbany                 =  57.75    3  10   66.78( 334)    0   0  |    0   0  |   57.70  350 |   57.67  351 |   58.09  352 |   59.41  343  AM. EAST
 352  Holy Cross              =  57.71    1  10   69.06( 267)    0   1  |    0   1  |   57.45  354 |   57.61  353 |   58.99  346 |   57.55  354  PATRIOT
 353  NJIT                    =  57.59    3  11   70.62( 210)    0   0  |    0   0  |   57.40  355 |   57.49  355 |   58.58  348 |   60.46  342  AM. EAST
 354  Western Illinois        =  57.58    1  11   70.87( 200)    0   0  |    0   2  |   57.62  351 |   57.64  352 |   57.30  354 |   53.46  364  OVC
 355  Jackson State           =  57.52    2   9   83.97(   7)    0   2  |    0   4  |   57.61  352 |   57.57  354 |   57.02  355 |   61.70  325  SWAC
 356  Coppin State            =  56.88    1  11   79.01(  27)    0   1  |    0   1  |   56.96  356 |   56.98  356 |   56.35  356 |   54.67  362  MEAC
 357  Gardner-Webb            =  56.37    1   9   73.83( 106)    0   2  |    0   3  |   56.37  358 |   56.41  358 |   56.28  357 |   54.10  363  BIG SOUTH
 358  Mississippi Valley Stat =  56.33    0  10   86.71(   2)    0   2  |    0   3  |   56.47  357 |   56.54  357 |   55.37  359 |   50.64  365  SWAC
 359  Rider                   =  54.93    2  10   71.26( 189)    0   2  |    0   3  |   54.78  359 |   54.83  359 |   55.80  358 |   57.57  353  METRO
 360  Maryland Eastern Shore  =  54.41    0  13   76.64(  47)    0   0  |    0   1  |   54.38  360 |   54.79  360 |   53.83  363 |   55.70  359  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 17
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.91]       [  3.94]       [  4.20]       [  3.37]
 361  Morgan State            =  54.31    2   8   65.10( 353)    0   0  |    0   0  |   54.23  361 |   54.41  361 |   54.52  360 |   56.96  358  MEAC
 362  Canisius                =  53.22    3   9   66.79( 333)    0   0  |    0   0  |   53.03  362 |   53.25  362 |   53.96  362 |   58.07  351  METRO
 363  Florida A&M             =  52.62    0  11   73.56( 114)    0   0  |    0   1  |   52.37  363 |   52.26  363 |   54.35  361 |   57.16  355  SWAC
 364  Alcorn State            =  50.57    0  12   81.59(  13)    0   2  |    0   4  |   50.27  364 |   50.90  364 |   51.20  364 |   55.65  360  SWAC
 365  Arkansas-Pine Bluff     =  47.13    0  12   84.94(   5)    0   2  |    0   7  |   46.44  365 |   47.85  365 |   48.77  365 |   58.75  348  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         86.72     16   Vanderbilt
   2  BIG 12                      86.48     16   Houston
   3  BIG TEN                     85.41     18   Illinois
   4  BIG EAST                    84.57     11   UConn
   5  ACC                         83.83     18   Duke
   6  PAC-12                      81.76      9   Utah State
   7  A10                         76.20     14   Saint Louis
   8  MOUNTAIN WEST               75.07     10   New Mexico
   9  WCC                         74.56     10   Saint Mary's
  10  AMERICAN                    73.24     13   Wichita State
  11  MVC                         72.65     11   Murray State
  12  CUSA                        71.49     10   Sam Houston
  13  MAC                         70.43     12   Akron
  14  BIG WEST                    69.80     12   UC Santa Barbara
  15  CAA                         69.41     13   UNC Wilmington
  16  IVY                         69.21      8   Pennsylvania
  17  SUN BELT                    68.37     14   App State
  18  BIG SKY                     68.33     11   Montana State
  19  SOUTHLAND                   68.28     12   McNeese
  20  SUMMIT                      67.67      8   St. Thomas
  21  SOCON                       67.40     11   Furman
  22  HORIZON                     66.26     12   Wright State
  23  UAC                         66.21      9   Central Arkansas
  24  BIG SOUTH                   66.18      9   High Point
  25  ATLANTIC SUN                65.08      8   Queens University
  26  OVC                         63.75      9   Tennessee State
  27  PATRIOT                     63.66     10   American University
  28  METRO                       62.73     13   Siena
  29  NEC                         61.91      9   Long Island University
  30  AM. EAST                    61.59      9   UMass Lowell
  31  SWAC                        58.70     12   Bethune-Cookman
  32  MEAC                        58.51      8   Howard
```
