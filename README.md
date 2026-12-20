# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- [OLRE, Brady West's NCAA tournament rating (expected tournament wins), revived](docs/OLRE.md)
- [Injury adjustment: a team's rating without a player, from the player ratings](docs/INJURY.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-19. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 19 Saturday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.79 = 8.8 points. The chance of winning is about
NORMDIST(margin / 11.4): favoured by 8.8, the home team wins 78% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
   1  Illinois                = 103.94   10   1   74.95(  82)    2   1  |    2   1  |  104.44    1 |  103.79    1 |  102.05    1 |   94.78    2  BIG TEN
   2  Houston                 =  96.13   11   1   77.03(  37)    2   1  |    3   1  |   96.33    2 |   96.33    2 |   94.92    3 |   94.77    3  BIG 12
   3  Vanderbilt              =  95.32   12   0   69.68( 252)    0   0  |    1   0  |   95.50    3 |   95.48    3 |   94.23    5 |   92.73    7  SEC
   4  Utah State              =  95.04   11   1   71.38( 191)    1   0  |    3   0  |   95.23    4 |   95.04    4 |   94.21    6 |   89.17   18  PAC-12
   5  Arizona                 =  94.94   10   2   81.25(  15)    2   2  |    4   2  |   94.96    6 |   94.81    5 |   95.08    2 |   94.72    4  BIG 12
   6  Duke                    =  94.80   10   2   74.32(  94)    2   2  |    2   2  |   95.01    5 |   94.42    6 |   94.61    4 |   95.07    1  ACC
   7  UCLA                    =  93.72   11   1   73.16( 127)    2   0  |    2   1  |   94.03    7 |   93.43    9 |   92.88    8 |   89.24   16  BIG TEN
   8  Miami                   =  93.70   10   3   70.26( 235)    1   2  |    3   3  |   93.92    8 |   93.46    8 |   93.17    7 |   87.03   27  ACC
   9  Kansas                  =  93.44   10   2   79.94(  19)    1   2  |    3   2  |   93.70    9 |   93.49    7 |   92.25    9 |   90.49   11  BIG 12
  10  UConn                   =  92.39    8   3   76.53(  42)    2   3  |    3   3  |   92.53   10 |   92.46   10 |   91.70   12 |   90.39   12  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
  11  Nebraska                =  92.14   11   1   73.49( 113)    0   0  |    1   1  |   92.22   12 |   92.16   11 |   91.74   11 |   89.84   13  BIG TEN
  12  St. John's              =  92.11   11   2   75.67(  61)    2   0  |    3   2  |   92.34   11 |   91.96   12 |   91.44   13 |   90.59    9  BIG EAST
  13  Florida                 =  91.74   10   2   79.17(  25)    2   2  |    2   2  |   91.80   13 |   91.77   13 |   91.40   14 |   93.89    5  SEC
  14  BYU                     =  91.54   10   3   75.36(  71)    0   2  |    1   3  |   91.59   15 |   91.60   14 |   91.21   15 |   86.47   32  BIG 12
  15  Texas Tech              =  91.45    9   2   71.37( 194)    1   0  |    2   2  |   91.59   14 |   91.51   15 |   90.76   16 |   88.43   21  BIG 12
  16  Iowa State              =  91.25    9   3   72.05( 168)    0   1  |    3   2  |   91.12   16 |   91.16   16 |   91.93   10 |   89.39   15  BIG 12
  17  Virginia                =  90.92   11   1   71.23( 195)    0   0  |    2   1  |   91.06   17 |   90.94   17 |   90.30   18 |   89.12   19  ACC
  18  Gonzaga                 =  90.72    6   5   81.72(  11)    0   3  |    2   5  |   90.92   18 |   90.51   19 |   90.27   19 |   86.51   31  PAC-12
  19  Texas                   =  90.57   12   0   70.07( 242)    1   0  |    4   0  |   90.81   19 |   90.69   18 |   89.36   22 |   90.91    8  SEC
  20  Michigan State          =  90.41   11   1   75.59(  65)    2   0  |    3   1  |   90.44   20 |   90.48   20 |   90.13   20 |   92.93    6  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
  21  Indiana                 =  90.17   13   0   73.39( 121)    0   0  |    4   0  |   90.34   21 |   89.98   23 |   89.79   21 |   90.58   10  BIG TEN
  22  LSU                     =  90.04   12   0   73.15( 128)    2   0  |    3   0  |   90.25   22 |   90.04   22 |   89.13   23 |   89.21   17  SEC
  23  Michigan                =  89.95    7   5   79.82(  21)    0   2  |    2   3  |   89.66   24 |   90.31   21 |   90.55   17 |   89.42   14  BIG TEN
  24  West Virginia           =  89.40   11   2   74.19(  96)    0   2  |    2   2  |   89.67   23 |   89.24   26 |   88.58   25 |   86.59   30  BIG 12
  25  Ole Miss                =  89.34   11   1   71.56( 184)    1   1  |    2   1  |   89.52   26 |   89.55   24 |   88.13   26 |   86.25   33  SEC
  26  USC                     =  89.17   12   1   74.75(  87)    1   1  |    1   1  |   89.55   25 |   89.00   27 |   87.88   28 |   86.70   28  BIG TEN
  27  Alabama                 =  89.17    8   4   82.02(  10)    1   3  |    1   4  |   89.14   28 |   89.33   25 |   88.96   24 |   88.48   20  SEC
  28  Marquette               =  88.87    9   4   72.67( 146)    0   2  |    0   3  |   89.28   27 |   88.42   28 |   87.98   27 |   80.28   71  BIG EAST
  29  Texas A&M               =  88.58   11   1   69.67( 253)    0   0  |    3   0  |   88.95   29 |   88.20   29 |   87.67   30 |   87.10   25  SEC
  30  Auburn                  =  87.99    8   4   73.86( 106)    0   2  |    0   2  |   88.10   30 |   88.02   30 |   87.50   31 |   83.01   50  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
  31  Tennessee               =  87.41    9   3   76.49(  43)    2   0  |    2   3  |   87.33   31 |   87.56   31 |   87.46   32 |   88.12   23  SEC
  32  Baylor                  =  87.04    8   3   74.64(  90)    0   2  |    1   3  |   87.18   32 |   87.23   32 |   86.12   38 |   84.36   42  BIG 12
  33  Arkansas                =  87.02    8   4   72.98( 133)    0   4  |    1   4  |   86.93   34 |   87.03   33 |   87.40   33 |   86.64   29  SEC
  34  TCU                     =  86.85   10   2   70.85( 208)    1   0  |    2   2  |   87.01   33 |   86.89   34 |   86.12   37 |   85.71   35  BIG 12
  35  Louisville              =  86.79    9   4   79.32(  23)    2   2  |    4   3  |   86.93   35 |   86.58   35 |   86.55   34 |   88.35   22  ACC
  36  Purdue                  =  86.60    7   6   78.36(  32)    0   2  |    1   3  |   86.54   37 |   86.18   40 |   87.68   29 |   83.76   48  BIG TEN
  37  Oklahoma State          =  86.31    9   3   73.56( 110)    0   0  |    1   1  |   86.80   36 |   85.96   41 |   84.88   43 |   81.89   61  BIG 12
  38  Cincinnati              =  86.31   11   1   71.38( 192)    0   0  |    0   0  |   86.40   38 |   86.39   36 |   85.80   39 |   86.00   34  BIG 12
  39  Ohio State              =  86.27    7   6   77.66(  35)    1   4  |    1   4  |   86.31   41 |   86.25   39 |   86.13   36 |   82.41   56  BIG TEN
  40  San Diego State         =  86.26    9   2   75.86(  56)    1   2  |    1   2  |   86.37   39 |   86.31   37 |   85.70   40 |   84.76   38  PAC-12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
  41  Iowa                    =  86.21    8   4   72.90( 136)    0   2  |    1   3  |   86.34   40 |   86.27   38 |   85.55   41 |   84.23   43  BIG TEN
  42  Kentucky                =  85.27    9   3   75.28(  74)    1   2  |    3   2  |   85.31   42 |   84.64   43 |   86.28   35 |   87.03   26  SEC
  43  Saint Mary's            =  84.99    9   4   76.25(  50)    1   1  |    2   2  |   85.22   43 |   84.92   42 |   84.14   46 |   84.36   41  WCC
  44  Saint Louis             =  84.81    8   4   71.91( 173)    0   0  |    0   1  |   85.11   44 |   84.04   47 |   84.96   42 |   82.70   53  A10
  45  NC State                =  84.37    9   4   72.31( 160)    0   1  |    2   2  |   84.44   45 |   84.47   44 |   83.91   48 |   83.12   49  ACC
  46  Syracuse                =  84.31   10   2   66.36( 339)    0   2  |    0   2  |   84.41   47 |   83.87   49 |   84.71   44 |   82.00   60  ACC
  47  Creighton               =  84.23   10   3   79.67(  22)    3   1  |    5   2  |   84.42   46 |   83.96   48 |   83.88   50 |   85.06   37  BIG EAST
  48  Murray State            =  84.11   13   1   67.93( 308)    0   0  |    0   1  |   84.15   49 |   84.26   45 |   83.68   52 |   81.54   62  MVC
  49  SMU                     =  84.01   11   2   69.11( 282)    0   2  |    0   2  |   84.20   48 |   83.49   53 |   84.15   45 |   85.57   36  ACC
  50  North Carolina          =  83.81    8   4   76.67(  40)    0   1  |    1   3  |   83.73   51 |   84.26   46 |   83.30   54 |   84.12   45  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
  51  Seton Hall              =  83.75   12   1   71.84( 177)    0   0  |    1   1  |   83.77   50 |   83.75   50 |   83.69   51 |   87.39   24  BIG EAST
  52  Georgia                 =  83.53    9   3   70.45( 227)    0   1  |    1   2  |   83.51   53 |   83.40   56 |   83.90   49 |   84.51   40  SEC
  53  Virginia Tech           =  83.43   10   3   71.88( 176)    0   2  |    1   3  |   83.47   54 |   83.64   51 |   82.84   56 |   82.65   55  ACC
  54  Wisconsin               =  83.37    7   5   76.34(  46)    0   0  |    1   3  |   83.28   56 |   83.18   58 |   84.07   47 |   82.70   52  BIG TEN
  55  Minnesota               =  83.33    8   4   75.77(  59)    0   2  |    2   3  |   83.60   52 |   83.49   54 |   81.88   64 |   81.45   63  BIG TEN
  56  Boise State             =  83.26    8   3   72.12( 166)    0   1  |    0   1  |   83.17   57 |   83.44   55 |   83.32   53 |   80.91   66  PAC-12
  57  Wake Forest             =  83.25    9   4   69.12( 281)    0   3  |    0   3  |   83.29   55 |   83.27   57 |   83.04   55 |   79.88   73  ACC
  58  Florida State           =  83.04    9   3   67.13( 325)    0   1  |    0   3  |   83.16   58 |   83.16   59 |   82.32   59 |   80.73   67  ACC
  59  Pittsburgh              =  82.98   12   1   72.97( 135)    0   1  |    0   1  |   83.12   59 |   83.53   52 |   81.39   69 |   84.64   39  ACC
  60  Wichita State           =  82.84    9   2   72.78( 144)    0   0  |    1   1  |   82.98   61 |   82.84   61 |   82.25   60 |   82.68   54  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
  61  Grand Canyon            =  82.71   10   2   72.16( 165)    0   1  |    1   2  |   82.84   63 |   82.68   64 |   82.22   61 |   83.90   47  MOUNTAIN WEST
  62  VCU                     =  82.68    9   3   70.62( 218)    0   0  |    0   0  |   82.69   65 |   82.69   63 |   82.61   58 |   82.02   59  A10
  63  Xavier                  =  82.64    9   4   71.98( 171)    0   1  |    1   4  |   82.84   62 |   82.86   60 |   81.37   71 |   79.78   75  BIG EAST
  64  Villanova               =  82.57    8   4   76.30(  47)    1   1  |    1   2  |   82.51   68 |   82.56   65 |   82.82   57 |   84.20   44  BIG EAST
  65  Notre Dame              =  82.57   10   3   73.23( 125)    0   2  |    2   3  |   82.72   64 |   82.70   62 |   81.66   67 |   82.14   57  ACC
  66  Missouri                =  82.51    7   5   72.41( 157)    0   3  |    1   4  |   83.05   60 |   82.09   69 |   80.98   73 |   79.64   78  SEC
  67  New Mexico              =  82.50    8   3   72.43( 156)    1   0  |    2   0  |   82.65   66 |   82.54   66 |   81.80   65 |   82.71   51  MOUNTAIN WEST
  68  Nevada                  =  82.46    9   2   73.19( 126)    0   0  |    1   0  |   82.52   67 |   82.48   67 |   82.15   62 |   82.11   58  MOUNTAIN WEST
  69  DePaul                  =  82.31    8   4   72.84( 142)    0   1  |    1   3  |   82.48   69 |   82.39   68 |   81.38   70 |   79.49   80  BIG EAST
  70  Providence              =  82.02    8   5   74.89(  83)    0   3  |    0   4  |   82.15   70 |   81.86   71 |   81.75   66 |   79.75   76  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
  71  George Washington       =  81.91   10   2   65.76( 344)    0   0  |    0   0  |   82.13   71 |   81.66   73 |   81.48   68 |   79.09   81  A10
  72  Mississippi State       =  81.88    9   4   73.44( 116)    0   0  |    0   1  |   82.08   72 |   81.97   70 |   80.84   75 |   78.47   87  SEC
  73  Arizona State           =  81.28    8   3   70.25( 236)    0   1  |    0   1  |   81.30   73 |   81.35   75 |   81.11   72 |   80.23   72  BIG 12
  74  Oklahoma                =  81.06    8   4   67.81( 310)    0   0  |    2   1  |   80.81   76 |   81.06   76 |   82.11   63 |   79.82   74  SEC
  75  High Point              =  80.99   12   1   68.48( 297)    0   1  |    1   1  |   81.00   74 |   81.37   74 |   80.23   79 |   84.07   46  BIG SOUTH
  76  Santa Clara             =  80.70    8   5   74.57(  92)    0   0  |    0   1  |   80.68   80 |   80.66   80 |   80.84   74 |   81.08   65  WCC
  77  California              =  80.68    8   3   71.22( 196)    0   2  |    0   3  |   80.74   78 |   80.70   79 |   80.35   78 |   81.38   64  ACC
  78  Oregon State            =  80.67   13   0   65.67( 347)    0   0  |    0   0  |   80.87   75 |   80.93   77 |   79.34   89 |   80.37   69  PAC-12
  79  Seattle U               =  80.64    9   3   68.37( 298)    0   0  |    0   0  |   80.17   85 |   81.69   72 |   80.72   76 |   76.04  111  WCC
  80  Butler                  =  80.55    8   5   70.61( 220)    0   1  |    0   2  |   80.53   82 |   80.89   78 |   80.03   80 |   77.89   94  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
  81  Wyoming                 =  80.54    9   3   70.77( 212)    0   0  |    0   1  |   80.75   77 |   80.44   84 |   79.84   83 |   78.74   85  MOUNTAIN WEST
  82  Oregon                  =  80.51    6   5   75.34(  73)    0   3  |    0   4  |   80.69   79 |   80.63   81 |   79.54   85 |   77.32   98  BIG TEN
  83  UCF                     =  80.44    7   6   72.99( 132)    0   2  |    0   2  |   80.37   83 |   80.50   83 |   80.60   77 |   77.89   93  BIG 12
  84  Rutgers                 =  80.43    7   4   72.31( 161)    1   2  |    1   2  |   80.59   81 |   80.59   82 |   79.49   86 |   77.66   95  BIG TEN
  85  South Florida           =  80.23    8   5   71.10( 201)    0   0  |    1   1  |   80.30   84 |   80.23   85 |   79.95   81 |   78.96   83  AMERICAN
  86  Colorado                =  79.94    6   6   74.02( 101)    0   0  |    0   2  |   79.98   86 |   79.91   86 |   79.78   84 |   76.50  106  BIG 12
  87  Stanford                =  79.69    9   4   71.18( 198)    0   0  |    0   2  |   79.69   88 |   79.60   88 |   79.88   82 |   79.52   79  ACC
  88  Memphis                 =  79.58    7   5   81.59(  12)    1   2  |    2   3  |   79.86   87 |   79.65   87 |   78.24   96 |   79.70   77  AMERICAN
  89  Tulsa                   =  79.33    7   4   69.77( 249)    0   1  |    0   1  |   79.31   90 |   79.29   89 |   79.48   87 |   78.27   89  AMERICAN
  90  Maryland                =  79.12    6   7   75.97(  55)    0   2  |    1   4  |   79.35   89 |   78.92   92 |   78.50   92 |   74.83  121  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
  91  Texas State             =  79.05   13   2   66.89( 330)    0   1  |    0   1  |   79.26   91 |   79.13   90 |   77.99   98 |   77.10  100  PAC-12
  92  Washington              =  78.99    6   6   75.21(  76)    0   2  |    0   4  |   78.96   93 |   78.88   93 |   79.35   88 |   78.54   86  BIG TEN
  93  South Carolina          =  78.96   10   2   69.25( 269)    0   0  |    1   1  |   79.07   92 |   78.98   91 |   78.45   95 |   80.59   68  SEC
  94  Georgetown              =  78.82    9   4   67.73( 312)    0   2  |    0   3  |   78.86   94 |   78.85   94 |   78.59   91 |   79.06   82  BIG EAST
  95  Davidson                =  78.75   11   2   68.54( 295)    0   0  |    0   0  |   78.83   95 |   78.69   95 |   78.48   94 |   78.34   88  A10
  96  Clemson                 =  78.57    6   7   74.71(  89)    0   1  |    0   4  |   78.46   96 |   78.49   96 |   79.22   90 |   78.25   90  ACC
  97  George Mason            =  78.38   10   2   64.23( 363)    0   0  |    0   0  |   78.42   97 |   78.39   97 |   78.22   97 |   77.49   96  A10
  98  UC Santa Barbara        =  78.20    8   1   67.30( 322)    0   0  |    0   0  |   78.36   98 |   78.32   98 |   77.26  100 |   76.62  104  BIG WEST
  99  Akron                   =  77.92    6   3   69.23( 274)    0   0  |    0   0  |   77.82   99 |   77.83   99 |   78.49   93 |   77.00  102  MAC
 100  McNeese                 =  77.46    8   2   70.40( 228)    0   0  |    0   0  |   77.38  101 |   77.40  101 |   77.86   99 |   80.29   70  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 101  Wright State            =  77.25    7   4   70.74( 214)    0   0  |    0   0  |   77.46  100 |   77.50  100 |   75.88  110 |   74.36  129  HORIZON
 102  Sam Houston             =  77.13    5   6   80.06(  18)    0   1  |    0   2  |   77.26  102 |   77.04  103 |   76.79  103 |   76.04  112  CUSA
 103  Boston College          =  77.07    9   3   68.06( 306)    0   0  |    0   1  |   77.18  103 |   77.15  102 |   76.46  105 |   76.34  107  ACC
 104  Illinois State          =  76.95    5   6   73.52( 112)    0   0  |    0   3  |   76.93  104 |   77.03  104 |   76.93  101 |   74.62  125  MVC
 105  UC Irvine               =  76.79    6   3   72.30( 162)    0   0  |    0   0  |   76.76  105 |   76.85  105 |   76.79  104 |   76.29  108  BIG WEST
 106  Colorado State          =  76.50    8   5   74.13(  98)    0   1  |    0   1  |   76.45  108 |   76.62  106 |   76.45  106 |   77.92   92  PAC-12
 107  Miami (OH)              =  76.45    8   2   69.37( 263)    0   0  |    0   0  |   76.46  107 |   76.44  107 |   76.40  107 |   78.75   84  MAC
 108  UNLV                    =  76.44    6   6   76.82(  38)    0   1  |    0   4  |   76.46  106 |   76.42  108 |   76.37  109 |   76.15  110  MOUNTAIN WEST
 109  Dayton                  =  76.32    6   7   71.20( 197)    0   0  |    0   1  |   76.17  111 |   76.36  109 |   76.91  102 |   74.22  133  A10
 110  UNC Wilmington          =  76.30   10   1   68.29( 301)    0   0  |    0   0  |   76.27  110 |   76.32  110 |   76.40  108 |   78.10   91  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 111  Western Kentucky        =  76.20    6   4   73.86( 107)    0   1  |    0   1  |   76.39  109 |   76.19  111 |   75.42  114 |   74.72  124  CUSA
 112  Kansas State            =  75.65    6   6   75.54(  67)    0   2  |    1   3  |   75.71  112 |   75.45  113 |   75.79  111 |   76.59  105  BIG 12
 113  Penn State              =  75.47    9   4   67.77( 311)    0   2  |    0   2  |   75.61  113 |   75.54  112 |   74.73  120 |   76.25  109  BIG TEN
 114  Rhode Island            =  75.23    9   2   65.56( 350)    0   0  |    0   0  |   75.36  115 |   75.18  114 |   74.75  118 |   75.52  116  A10
 115  Tennessee Tech          =  75.09    8   3   71.74( 180)    0   2  |    0   2  |   75.59  114 |   74.31  123 |   74.35  124 |   71.59  165  SOCON
 116  Saint Joseph's          =  75.07    9   2   65.44( 353)    0   0  |    0   0  |   75.06  117 |   75.06  116 |   75.16  115 |   77.02  101  A10
 117  Charlotte               =  75.06   10   2   69.70( 250)    0   0  |    0   0  |   75.14  116 |   75.13  115 |   74.63  122 |   77.36   97  AMERICAN
 118  Northwestern            =  74.92    6   6   73.14( 129)    0   2  |    0   2  |   74.76  119 |   75.01  117 |   75.45  113 |   76.80  103  BIG TEN
 119  Belmont                 =  74.83    7   4   71.11( 200)    0   0  |    0   0  |   74.68  120 |   74.67  119 |   75.77  112 |   77.29   99  MVC
 120  St. Bonaventure         =  74.83    9   4   67.08( 326)    0   0  |    0   0  |   74.96  118 |   74.92  118 |   74.08  128 |   74.28  132  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 121  Stephen F. Austin       =  74.71    6   4   70.75( 213)    0   0  |    0   1  |   74.67  121 |   74.66  120 |   74.98  116 |   75.84  113  SOUTHLAND
 122  Montana State           =  74.36    3   6   79.31(  24)    0   2  |    0   3  |   74.42  122 |   74.56  121 |   73.75  131 |   72.57  153  BIG SKY
 123  Arkansas State          =  74.31   10   3   66.37( 338)    0   0  |    0   1  |   74.14  127 |   74.46  122 |   74.77  117 |   75.17  118  SUN BELT
 124  Kennesaw State          =  74.25    7   3   69.18( 278)    0   0  |    0   1  |   74.24  124 |   74.00  127 |   74.73  119 |   74.75  123  CUSA
 125  Pacific                 =  74.21    7   5   69.54( 258)    0   0  |    0   0  |   74.16  126 |   74.19  124 |   74.46  123 |   73.93  137  WCC
 126  James Madison           =  74.11    8   4   69.61( 255)    0   0  |    0   1  |   74.27  123 |   73.98  128 |   73.70  132 |   72.76  149  SUN BELT
 127  San Diego               =  74.07    8   3   70.33( 231)    0   0  |    0   1  |   74.22  125 |   74.13  125 |   73.37  135 |   74.18  135  WCC
 128  San Francisco           =  74.06    8   5   70.67( 215)    0   0  |    0   0  |   73.96  129 |   73.94  129 |   74.67  121 |   74.77  122  WCC
 129  App State               =  74.04    7   4   74.18(  97)    0   0  |    0   2  |   74.10  128 |   74.08  126 |   73.69  133 |   74.87  120  SUN BELT
 130  St. Thomas              =  73.89    7   7   68.80( 288)    0   0  |    0   0  |   73.88  131 |   73.75  130 |   74.24  127 |   71.23  173  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 131  Towson                  =  73.84    6   5   70.64( 216)    0   0  |    0   0  |   73.89  130 |   73.51  133 |   74.25  126 |   72.37  156  CAA
 132  Liberty                 =  73.68    6   4   71.61( 182)    0   0  |    0   0  |   73.64  133 |   73.64  132 |   73.94  130 |   74.59  126  CUSA
 133  Furman                  =  73.61    9   2   67.02( 328)    0   0  |    0   0  |   73.67  132 |   73.69  131 |   73.21  137 |   74.20  134  SOCON
 134  Southern Illinois       =  73.55    6   5   68.51( 296)    0   0  |    0   0  |   73.48  134 |   73.47  134 |   73.99  129 |   72.02  161  MVC
 135  Hawai'i                 =  73.48    5   3   68.86( 285)    0   0  |    0   0  |   73.31  135 |   73.44  135 |   74.32  125 |   74.34  130  MOUNTAIN WEST
 136  Siena                   =  73.26   10   3   69.19( 277)    0   1  |    0   1  |   73.15  140 |   73.43  136 |   73.40  134 |   75.48  117  METRO
 137  North Texas             =  73.21    7   4   70.05( 243)    0   0  |    0   0  |   73.21  138 |   73.24  138 |   73.13  139 |   74.59  127  AMERICAN
 138  Portland State          =  73.18    5   4   75.47(  69)    0   0  |    0   1  |   73.11  141 |   73.26  137 |   73.30  136 |   74.33  131  BIG SKY
 139  Richmond                =  73.12    7   5   70.45( 226)    0   0  |    0   0  |   73.27  137 |   73.05  140 |   72.61  145 |   73.14  146  A10
 140  Cal State Fullerton     =  73.06    5   4   74.62(  91)    0   2  |    0   3  |   73.28  136 |   72.72  147 |   72.73  141 |   73.18  145  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 141  Central Arkansas        =  73.04    6   4   78.59(  30)    0   2  |    0   4  |   73.15  139 |   73.04  141 |   72.57  147 |   75.83  114  UAC
 142  Washington State        =  72.97    4   9   76.45(  44)    0   1  |    0   2  |   72.97  143 |   73.12  139 |   72.68  142 |   71.22  174  PAC-12
 143  UIC                     =  72.89    7   4   66.64( 335)    0   0  |    0   1  |   72.86  145 |   72.81  145 |   73.21  138 |   74.16  136  MVC
 144  Old Dominion            =  72.86    8   4   70.26( 234)    0   1  |    0   1  |   73.02  142 |   72.80  146 |   72.27  153 |   72.54  154  SUN BELT
 145  Loyola Chicago          =  72.81    7   4   70.37( 229)    0   0  |    0   0  |   72.93  144 |   72.87  142 |   72.20  156 |   71.50  167  A10
 146  Fordham                 =  72.79    9   2   65.87( 342)    0   1  |    0   1  |   72.81  147 |   72.86  143 |   72.55  150 |   75.55  115  A10
 147  Marshall                =  72.71    6   6   69.26( 268)    0   0  |    0   2  |   72.83  146 |   72.82  144 |   71.99  161 |   69.82  200  SUN BELT
 148  Florida Atlantic        =  72.63    5   5   72.64( 148)    0   0  |    0   0  |   72.61  148 |   72.69  148 |   72.61  146 |   73.65  139  AMERICAN
 149  Utah Valley             =  72.56    5   5   72.65( 147)    0   0  |    0   0  |   72.55  149 |   72.55  150 |   72.64  144 |   75.07  119  BIG WEST
 150  William & Mary          =  72.49    5   5   74.84(  85)    0   2  |    0   2  |   72.41  150 |   72.62  149 |   72.56  148 |   73.58  140  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 151  Rice                    =  72.36    7   4   71.52( 187)    0   0  |    0   0  |   72.41  151 |   72.35  151 |   72.20  157 |   72.57  152  AMERICAN
 152  Valparaiso              =  72.32    6   4   68.81( 287)    0   0  |    1   0  |   72.36  152 |   72.27  153 |   72.24  154 |   73.19  144  MVC
 153  Duquesne                =  72.29    7   4   64.96( 357)    0   0  |    0   0  |   72.23  153 |   72.27  154 |   72.54  151 |   72.53  155  A10
 154  Pennsylvania            =  72.28    7   4   68.76( 289)    0   1  |    0   1  |   72.23  154 |   72.24  155 |   72.56  149 |   73.47  141  IVY
 155  Yale                    =  71.98    5   6   73.79( 108)    0   0  |    0   1  |   71.84  155 |   71.93  156 |   72.68  143 |   74.46  128  IVY
 156  Kent State              =  71.98    6   3   70.61( 219)    0   0  |    0   0  |   71.73  156 |   72.30  152 |   72.44  152 |   73.88  138  MAC
 157  Tennessee State         =  71.72    4   4   73.44( 115)    0   0  |    0   3  |   71.70  157 |   71.67  157 |   71.92  162 |   70.80  182  OVC
 158  Utah                    =  71.69    6   6   69.33( 265)    0   0  |    0   0  |   71.64  158 |   71.64  159 |   72.03  159 |   72.61  151  BIG 12
 159  Stony Brook             =  71.59    7   3   66.30( 340)    0   0  |    0   1  |   71.56  159 |   71.57  160 |   71.73  166 |   71.25  171  CAA
 160  Temple                  =  71.58    6   6   70.83( 210)    0   0  |    0   0  |   71.40  163 |   71.65  158 |   72.21  155 |   72.03  160  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 161  Campbell                =  71.53    6   7   73.86( 105)    0   1  |    0   2  |   71.44  160 |   71.49  162 |   72.00  160 |   71.47  168  CAA
 162  Northern Iowa           =  71.53    3   8   75.61(  64)    0   2  |    0   2  |   71.24  166 |   71.46  163 |   72.87  140 |   72.69  150  MVC
 163  UT Rio Grande Valley    =  71.53    5   5   72.64( 149)    0   0  |    0   0  |   71.41  161 |   71.45  164 |   72.18  158 |   73.21  142  SOUTHLAND
 164  Cornell                 =  71.42    5   4   67.57( 317)    0   0  |    0   1  |   71.38  164 |   71.26  166 |   71.92  163 |   71.18  176  IVY
 165  South Dakota State      =  71.24    7   4   67.98( 307)    0   0  |    0   0  |   71.28  165 |   71.27  165 |   71.02  175 |   71.54  166  SUMMIT
 166  Charleston              =  71.21    5   5   71.41( 189)    0   0  |    0   0  |   71.21  167 |   71.25  167 |   71.16  170 |   71.94  162  CAA
 167  UT Martin               =  71.20    5   6   72.12( 167)    0   0  |    0   0  |   71.40  162 |   71.18  168 |   70.37  186 |   69.63  205  OVC
 168  Hofstra                 =  71.19    3   8   74.23(  95)    0   1  |    0   3  |   70.86  176 |   71.56  161 |   71.88  164 |   70.71  183  CAA
 169  San José State          =  71.09    7   5   68.26( 302)    0   0  |    0   0  |   71.07  170 |   71.09  171 |   71.17  169 |   71.04  180  MOUNTAIN WEST
 170  Delaware                =  71.08    6   4   73.14( 130)    0   1  |    0   1  |   71.16  168 |   71.08  172 |   70.76  180 |   71.06  179  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 171  Toledo                  =  71.05    6   6   72.04( 170)    0   1  |    0   1  |   71.01  171 |   71.12  170 |   71.12  172 |   72.81  148  MAC
 172  Georgia Tech            =  71.05    7   6   66.65( 334)    0   1  |    0   2  |   70.99  172 |   71.12  169 |   71.19  168 |   71.10  178  ACC
 173  Idaho                   =  71.05    2   7   73.06( 131)    0   0  |    0   0  |   70.92  175 |   70.97  173 |   71.75  165 |   68.63  221  BIG SKY
 174  Middle Tennessee        =  71.04    6   5   72.86( 141)    0   1  |    0   2  |   70.96  173 |   70.89  176 |   71.68  167 |   73.20  143  CUSA
 175  Columbia                =  70.95    8   4   64.90( 359)    0   1  |    0   1  |   71.15  169 |   70.59  180 |   70.74  181 |   71.64  164  IVY
 176  Texas A&M-Corpus Christ =  70.94    4   6   75.73(  60)    0   0  |    0   0  |   70.93  174 |   70.92  175 |   71.06  174 |   71.02  181  SOUTHLAND
 177  Drake                   =  70.90    6   6   69.51( 259)    0   1  |    0   1  |   70.85  177 |   70.92  174 |   71.13  171 |   70.35  191  MVC
 178  Louisiana Tech          =  70.66    7   5   70.13( 241)    0   1  |    0   1  |   70.63  179 |   70.67  178 |   70.78  179 |   72.26  157  SUN BELT
 179  Bowling Green           =  70.63    5   6   69.56( 257)    0   1  |    0   1  |   70.52  181 |   70.77  177 |   70.85  177 |   70.35  192  MAC
 180  Florida International   =  70.54    6   4   70.13( 240)    0   0  |    0   0  |   70.52  180 |   70.38  185 |   70.89  176 |   72.06  159  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 181  Lamar                   =  70.47    4   6   68.58( 293)    0   0  |    0   0  |   70.74  178 |   70.18  187 |   69.85  193 |   67.11  244  SOUTHLAND
 182  Ohio                    =  70.46    7   3   68.32( 299)    0   0  |    0   1  |   70.51  182 |   70.46  183 |   70.21  188 |   71.87  163  MAC
 183  Princeton               =  70.44    6   5   71.94( 172)    0   0  |    0   0  |   70.49  183 |   70.55  181 |   70.04  190 |   70.36  190  IVY
 184  Pepperdine              =  70.39    7   4   68.56( 294)    0   0  |    0   0  |   70.46  184 |   70.38  184 |   70.07  189 |   69.73  202  WCC
 185  Western Michigan        =  70.32    6   3   68.66( 290)    0   0  |    0   0  |   70.46  185 |   70.53  182 |   69.34  200 |   69.89  198  MAC
 186  Eastern Michigan        =  70.27    6   5   70.56( 225)    0   0  |    0   1  |   70.32  186 |   70.14  189 |   70.31  187 |   70.39  189  MAC
 187  Queens University       =  70.24    8   7   74.11(  99)    0   3  |    0   5  |   69.98  192 |   70.60  179 |   70.73  182 |   73.05  147  ATLANTIC SUN
 188  East Tennessee State    =  70.24    7   5   67.50( 318)    0   0  |    0   1  |   70.21  187 |   70.22  186 |   70.38  185 |   71.39  170  SOCON
 189  New Mexico State        =  70.22    2   8   76.16(  51)    0   1  |    0   3  |   70.14  189 |   70.09  191 |   70.82  178 |   67.93  228  CUSA
 190  Cal State Northridge    =  70.20    4   5   70.99( 204)    0   0  |    0   0  |   70.16  188 |   70.18  188 |   70.45  184 |   70.51  186  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 191  UAB                     =  70.14    5   7   69.89( 247)    0   0  |    0   0  |   70.10  190 |   70.03  193 |   70.53  183 |   71.24  172  AMERICAN
 192  UC Davis                =  70.05    7   4   64.44( 362)    0   0  |    0   0  |   69.81  195 |   70.03  194 |   71.11  173 |   70.13  196  MOUNTAIN WEST
 193  UTEP                    =  69.98    6   3   66.83( 332)    0   0  |    0   0  |   70.06  191 |   70.10  190 |   69.43  199 |   69.67  204  MOUNTAIN WEST
 194  Massachusetts           =  69.91    6   5   68.23( 303)    0   0  |    0   0  |   69.94  193 |   69.97  195 |   69.70  195 |   69.99  197  MAC
 195  Loyola Marymount        =  69.81    5   8   69.21( 275)    0   0  |    0   0  |   69.84  194 |   69.78  196 |   69.73  194 |   69.04  218  WCC
 196  Fresno State            =  69.75    7   5   67.00( 329)    0   0  |    0   0  |   69.59  199 |   70.05  192 |   69.93  191 |   72.09  158  PAC-12
 197  Florida Gulf Coast      =  69.73    4   7   71.66( 181)    0   0  |    0   0  |   69.80  196 |   69.62  198 |   69.66  196 |   66.91  250  ATLANTIC SUN
 198  Mercer                  =  69.70    5   7   76.28(  48)    0   1  |    0   1  |   69.66  197 |   69.68  197 |   69.87  192 |   71.40  169  SOCON
 199  Boston University       =  69.39    7   4   68.96( 283)    0   0  |    0   0  |   69.43  201 |   69.42  199 |   69.16  205 |   70.26  195  PATRIOT
 200  Northern Illinois       =  69.37    8   4   70.59( 223)    0   0  |    0   1  |   69.59  198 |   69.40  200 |   68.32  218 |   69.18  212  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 201  American University     =  69.35    6   6   72.46( 153)    0   0  |    0   1  |   69.43  202 |   69.29  202 |   69.14  206 |   69.26  209  PATRIOT
 202  Houston Christian       =  69.33    7   3   63.86( 364)    0   0  |    0   0  |   69.34  203 |   69.34  201 |   69.33  201 |   68.00  225  SOUTHLAND
 203  Colgate                 =  69.23    4   6   75.17(  77)    0   1  |    0   2  |   69.46  200 |   68.73  209 |   69.18  204 |   69.28  208  PATRIOT
 204  Buffalo                 =  69.13    3   7   72.89( 137)    0   0  |    0   0  |   69.06  204 |   69.09  203 |   69.51  198 |   67.93  229  MAC
 205  Denver                  =  68.90    4   9   73.41( 120)    0   1  |    0   1  |   68.96  205 |   68.84  208 |   68.75  210 |   66.98  247  WCC
 206  Bethune-Cookman         =  68.86    0  10   85.03(   4)    0   2  |    0   5  |   68.95  206 |   68.92  207 |   68.33  217 |   63.47  302  SWAC
 207  Eastern Washington      =  68.70    2   8   78.63(  29)    0   0  |    0   0  |   68.47  209 |   68.94  206 |   69.21  203 |   69.85  199  BIG SKY
 208  Howard                  =  68.61    6   6   68.06( 305)    0   0  |    0   0  |   68.48  208 |   68.94  205 |   68.54  212 |   69.76  201  MEAC
 209  Elon                    =  68.55    5   6   72.79( 143)    0   0  |    0   1  |   68.68  207 |   68.56  210 |   68.00  223 |   69.22  211  CAA
 210  Utah Tech               =  68.52    4   6   75.56(  66)    0   1  |    0   1  |   68.36  211 |   68.50  211 |   69.25  202 |   70.43  188  BIG SKY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 211  UT Arlington            =  68.51    4   6   72.26( 163)    0   0  |    0   1  |   68.40  210 |   68.99  204 |   68.10  221 |   70.53  184  UAC
 212  Merrimack               =  68.42    4   8   70.57( 224)    0   2  |    0   2  |   68.34  212 |   68.39  213 |   68.85  209 |   67.25  240  METRO
 213  Green Bay               =  68.37    4   7   72.58( 151)    0   0  |    0   1  |   68.30  213 |   68.49  212 |   68.43  214 |   67.98  226  HORIZON
 214  UC San Diego            =  68.29    3   6   72.45( 154)    0   1  |    0   1  |   68.11  217 |   68.27  214 |   69.10  207 |   70.48  187  BIG WEST
 215  Portland                =  68.24    4   8   72.55( 152)    0   0  |    0   0  |   68.20  214 |   68.26  215 |   68.42  215 |   68.79  220  WCC
 216  Samford                 =  68.18    4   5   71.02( 203)    0   0  |    0   0  |   68.17  215 |   68.16  216 |   68.23  219 |   69.08  217  SOCON
 217  Tulane                  =  68.16    6   6   65.86( 343)    0   0  |    0   0  |   68.14  216 |   68.09  217 |   68.38  216 |   67.23  242  AMERICAN
 218  Harvard                 =  68.09    1   8   72.37( 158)    0   1  |    0   1  |   68.01  218 |   67.94  220 |   68.75  211 |   66.09  266  IVY
 219  Cal Poly                =  67.99    2   7   78.18(  33)    0   1  |    0   1  |   67.99  219 |   68.02  218 |   67.98  224 |   67.81  230  BIG WEST
 220  Youngstown State        =  67.94    5   6   75.04(  80)    0   1  |    0   3  |   67.87  221 |   67.97  219 |   68.17  220 |   71.13  177  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 221  Georgia State           =  67.84    4   9   69.39( 261)    0   0  |    0   0  |   67.89  220 |   67.92  221 |   67.45  234 |   62.96  309  SUN BELT
 222  Northern Arizona        =  67.72    2   7   80.31(  17)    0   2  |    0   3  |   67.83  222 |   67.78  223 |   67.13  238 |   65.02  283  BIG SKY
 223  Northeastern            =  67.70    5   8   73.43( 119)    0   1  |    0   1  |   67.74  223 |   67.71  225 |   67.50  233 |   67.36  237  CAA
 224  Montana                 =  67.63    3   7   76.15(  52)    0   1  |    0   1  |   67.46  226 |   67.92  222 |   67.81  226 |   69.12  215  BIG SKY
 225  Oral Roberts            =  67.59    4   6   75.63(  63)    0   0  |    0   3  |   67.65  224 |   67.66  226 |   67.20  237 |   67.75  231  SUMMIT
 226  California Baptist      =  67.57    5   6   69.24( 273)    0   0  |    0   0  |   67.00  234 |   67.75  224 |   69.66  197 |   71.20  175  BIG WEST
 227  Austin Peay             =  67.53    1   8   74.83(  86)    0   0  |    0   0  |   67.50  225 |   67.54  227 |   67.60  231 |   66.50  258  UAC
 228  Long Beach State        =  67.48    4   7   75.26(  75)    0   1  |    0   1  |   67.46  227 |   67.44  228 |   67.61  230 |   69.29  207  BIG WEST
 229  North Dakota State      =  67.40    2  11   75.39(  70)    0   0  |    0   1  |   67.21  231 |   67.27  231 |   68.45  213 |   67.46  234  SUMMIT
 230  Northern Colorado       =  67.39    3   7   74.04( 100)    0   1  |    0   1  |   67.10  233 |   67.26  232 |   68.89  208 |   70.28  193  BIG SKY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 231  Jacksonville State      =  67.35    5   6   69.32( 266)    0   1  |    0   1  |   67.27  230 |   67.33  229 |   67.72  227 |   69.14  214  CUSA
 232  Cal State Bakersfield   =  67.23    5   4   69.37( 262)    0   0  |    0   0  |   67.34  228 |   67.32  230 |   66.57  251 |   65.70  270  BIG WEST
 233  La Salle                =  67.22    6   5   69.13( 280)    0   1  |    0   1  |   67.15  232 |   67.18  234 |   67.63  229 |   70.27  194  A10
 234  Evansville              =  67.19    5   5   69.36( 264)    0   0  |    0   0  |   67.28  229 |   67.16  235 |   66.89  241 |   67.13  243  MVC
 235  Western Carolina        =  67.01    2   7   78.06(  34)    0   1  |    0   2  |   67.00  235 |   67.19  233 |   66.74  246 |   66.88  251  SOCON
 236  Northwestern State      =  66.99    3   7   76.64(  41)    0   0  |    0   2  |   66.93  239 |   66.93  241 |   67.32  235 |   66.50  259  SOUTHLAND
 237  Bradley                 =  66.98    2   8   69.66( 254)    0   0  |    0   0  |   66.82  242 |   66.80  242 |   68.05  222 |   67.66  232  MVC
 238  Drexel                  =  66.96    6   6   68.91( 284)    0   1  |    0   1  |   66.96  237 |   66.97  238 |   66.96  239 |   69.67  203  CAA
 239  Presbyterian            =  66.93    4   7   72.98( 134)    0   0  |    0   1  |   66.84  241 |   66.75  243 |   67.64  228 |   67.37  236  BIG SOUTH
 240  Coastal Carolina        =  66.88    6   6   70.63( 217)    0   1  |    0   2  |   66.53  246 |   67.11  236 |   67.97  225 |   69.11  216  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 241  UMass Lowell            =  66.86    6   6   69.95( 245)    0   0  |    0   1  |   67.00  236 |   67.02  237 |   66.00  265 |   66.35  263  AM. EAST
 242  Radford                 =  66.84    3   8   75.36(  72)    0   0  |    0   1  |   66.92  240 |   66.96  239 |   66.25  256 |   66.74  252  BIG SOUTH
 243  Chattanooga             =  66.78    5   5   66.05( 341)    0   0  |    0   1  |   66.95  238 |   66.95  240 |   65.75  267 |   65.53  273  SOCON
 244  Iona                    =  66.74    6   8   67.86( 309)    0   1  |    0   2  |   66.63  243 |   66.68  244 |   67.28  236 |   66.55  257  METRO
 245  Troy                    =  66.64    4   8   69.60( 256)    0   0  |    0   1  |   66.58  244 |   66.60  246 |   66.95  240 |   68.04  224  SUN BELT
 246  Bellarmine              =  66.61    6   7   72.87( 139)    0   2  |    0   2  |   66.57  245 |   66.59  247 |   66.77  245 |   68.58  222  ATLANTIC SUN
 247  Oakland                 =  66.53    1  12   83.68(   8)    0   2  |    0   5  |   66.28  251 |   66.57  248 |   67.52  232 |   67.38  235  HORIZON
 248  Charleston Southern     =  66.48    4   7   69.17( 279)    0   0  |    0   0  |   66.44  247 |   66.45  250 |   66.72  247 |   66.36  262  BIG SOUTH
 249  Tarleton State          =  66.43    4   5   71.79( 178)    0   0  |    0   1  |   66.32  250 |   66.67  245 |   66.46  253 |   69.23  210  UAC
 250  Monmouth                =  66.37    1  12   75.81(  57)    0   1  |    0   3  |   66.34  249 |   66.38  252 |   66.50  252 |   64.94  284  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 251  North Dakota            =  66.36    6   6   69.86( 248)    0   0  |    0   0  |   66.26  252 |   66.36  253 |   66.80  243 |   68.34  223  SUMMIT
 252  UC Riverside            =  66.34    2   7   72.63( 150)    0   0  |    0   0  |   66.34  248 |   66.42  251 |   66.18  258 |   65.48  276  BIG WEST
 253  Abilene Christian       =  66.21    3   6   71.14( 199)    0   0  |    0   0  |   66.15  254 |   66.14  254 |   66.61  250 |   66.67  255  UAC
 254  Missouri State          =  66.19    2   6   71.55( 185)    0   1  |    0   1  |   65.92  256 |   66.48  249 |   66.78  244 |   67.28  238  CUSA
 255  Sacramento State        =  66.17    1   7   74.73(  88)    0   0  |    0   0  |   66.23  253 |   65.74  264 |   66.70  248 |   64.79  286  BIG WEST
 256  Longwood                =  66.06    6   6   67.43( 320)    0   0  |    0   0  |   66.04  255 |   66.05  255 |   66.16  261 |   67.08  245  BIG SOUTH
 257  Wofford                 =  66.00    4   7   71.59( 183)    0   0  |    0   2  |   65.84  259 |   66.00  257 |   66.63  249 |   67.56  233  SOCON
 258  South Dakota            =  65.98    5   8   67.71( 313)    0   1  |    0   1  |   65.89  258 |   65.94  259 |   66.45  254 |   65.50  274  SUMMIT
 259  Vermont                 =  65.93    3  10   70.23( 238)    0   1  |    0   1  |   65.89  257 |   65.99  258 |   66.01  264 |   63.96  297  AM. EAST
 260  Indiana State           =  65.87    3   8   69.96( 244)    0   0  |    0   1  |   65.81  260 |   65.79  263 |   66.27  255 |   65.63  271  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 261  Dartmouth               =  65.83    3   6   68.65( 291)    0   0  |    0   0  |   65.77  261 |   65.82  262 |   66.16  260 |   64.57  290  IVY
 262  Idaho State             =  65.66    2   8   76.27(  49)    0   1  |    0   1  |   65.52  263 |   66.01  256 |   65.59  271 |   66.06  267  BIG SKY
 263  Omaha                   =  65.65    3   7   75.17(  78)    0   3  |    0   3  |   65.44  266 |   65.90  260 |   66.10  262 |   66.49  260  SUMMIT
 264  Lipscomb                =  65.63    3  10   73.44( 117)    0   0  |    0   4  |   65.61  262 |   65.62  266 |   65.70  269 |   65.61  272  ATLANTIC SUN
 265  South Alabama           =  65.52    6   7   69.24( 271)    0   0  |    0   1  |   65.47  265 |   65.89  261 |   65.08  274 |   69.15  213  SUN BELT
 266  Milwaukee               =  65.49    1  11   78.37(  31)    0   1  |    0   3  |   65.52  264 |   65.63  265 |   65.06  275 |   63.37  304  HORIZON
 267  Robert Morris           =  65.46    2   9   73.43( 118)    0   0  |    0   1  |   65.23  267 |   65.24  268 |   66.86  242 |   66.91  249  HORIZON
 268  Marist                  =  65.27    3   6   65.52( 351)    0   0  |    0   0  |   65.13  268 |   65.09  271 |   66.18  259 |   65.50  275  METRO
 269  Fairfield               =  65.19    7   4   64.76( 360)    0   0  |    0   0  |   64.95  274 |   65.29  267 |   66.01  263 |   68.84  219  METRO
 270  SE Louisiana            =  65.18    6   7   76.35(  45)    0   1  |    0   3  |   65.02  270 |   65.20  270 |   65.83  266 |   70.52  185  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 271  Winthrop                =  65.16    1  11   72.76( 145)    0   2  |    0   2  |   64.97  273 |   65.06  272 |   66.20  257 |   64.03  296  BIG SOUTH
 272  SIU Edwardsville        =  65.14    3   7   70.60( 221)    0   1  |    0   1  |   65.10  269 |   64.92  276 |   65.70  268 |   65.03  282  OVC
 273  IU Indianapolis         =  64.96    5   6   69.25( 270)    0   0  |    0   0  |   64.99  272 |   64.97  275 |   64.84  276 |   65.42  277  HORIZON
 274  East Carolina           =  64.96    4   8   66.50( 336)    0   0  |    0   0  |   65.00  271 |   64.99  274 |   64.75  280 |   64.22  292  AMERICAN
 275  Southern Miss           =  64.87    4   8   70.96( 205)    0   1  |    0   1  |   64.84  276 |   65.00  273 |   64.76  279 |   67.03  246  SUN BELT
 276  Lindenwood              =  64.87    2   8   71.89( 174)    0   1  |    0   2  |   64.90  275 |   64.48  281 |   65.44  272 |   63.51  301  OVC
 277  Long Island University  =  64.84    2  11   76.02(  54)    0   0  |    0   1  |   64.77  278 |   64.73  279 |   65.36  273 |   65.88  268  NEC
 278  Central Michigan        =  64.77    3   7   73.57( 109)    0   0  |    0   0  |   64.80  277 |   64.91  277 |   64.36  286 |   66.58  256  MAC
 279  Little Rock             =  64.65    3   8   71.76( 179)    0   0  |    0   0  |   64.64  279 |   64.64  280 |   64.72  281 |   63.35  305  UAC
 280  Georgia Southern        =  64.65    4  10   69.43( 260)    0   0  |    0   0  |   64.57  280 |   64.75  278 |   64.79  278 |   65.35  278  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 281  Northern Kentucky       =  64.64    5   6   68.82( 286)    0   0  |    0   2  |   64.14  287 |   65.23  269 |   65.69  270 |   69.36  206  HORIZON
 282  North Carolina A&T      =  64.45    4   5   65.67( 348)    0   0  |    0   0  |   64.54  281 |   64.29  283 |   64.34  287 |   64.60  289  CAA
 283  Grambling               =  64.38    4   6   73.55( 111)    0   2  |    0   3  |   64.42  282 |   64.38  282 |   64.23  290 |   66.23  264  SWAC
 284  North Florida           =  64.33    6   5   70.24( 237)    0   2  |    0   2  |   64.40  283 |   63.90  288 |   64.83  277 |   66.73  254  ATLANTIC SUN
 285  Louisiana               =  64.31    2   8   71.51( 188)    0   0  |    0   1  |   64.31  286 |   64.24  285 |   64.44  284 |   61.81  324  SUN BELT
 286  Kansas City             =  64.18    6   7   66.75( 333)    0   0  |    0   1  |   64.33  285 |   64.27  284 |   63.37  299 |   62.08  320  SUMMIT
 287  Lehigh                  =  64.18    4   5   66.42( 337)    0   0  |    0   1  |   64.39  284 |   63.60  292 |   64.33  288 |   64.73  287  PATRIOT
 288  UNC Greensboro          =  64.07    2   9   73.31( 123)    0   0  |    0   1  |   64.06  288 |   64.07  286 |   64.12  291 |   61.83  323  SOCON
 289  Southeast Missouri Stat =  63.90    3   8   73.34( 122)    0   0  |    0   1  |   63.84  291 |   63.77  291 |   64.43  285 |   65.73  269  OVC
 290  Jacksonville            =  63.86    1  10   81.33(  14)    0   2  |    0   3  |   63.85  290 |   63.88  289 |   63.84  293 |   61.94  322  ATLANTIC SUN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 291  Eastern Kentucky        =  63.73    2   7   72.05( 169)    0   0  |    0   1  |   63.93  289 |   63.35  295 |   63.59  294 |   63.83  299  UAC
 292  LSU New Orleans         =  63.62    1   9   72.88( 138)    0   3  |    0   3  |   63.48  293 |   63.46  294 |   64.52  282 |   64.08  294  SOUTHLAND
 293  Lafayette               =  63.57    3   8   69.94( 246)    0   0  |    0   1  |   63.62  292 |   63.58  293 |   63.33  301 |   61.62  329  PATRIOT
 294  UNC Asheville           =  63.46    3   9   70.78( 211)    0   0  |    0   0  |   63.21  296 |   63.98  287 |   63.56  296 |   64.63  288  BIG SOUTH
 295  Weber State             =  63.29    3   9   75.50(  68)    0   2  |    0   2  |   63.13  298 |   63.14  300 |   64.27  289 |   67.97  227  BIG SKY
 296  East Texas A&M          =  63.26    3   8   75.79(  58)    0   0  |    0   0  |   63.42  294 |   63.14  299 |   62.83  312 |   66.74  253  SOUTHLAND
 297  Quinnipiac              =  63.24    3   8   69.68( 251)    0   2  |    0   2  |   62.97  301 |   63.87  290 |   63.27  305 |   65.10  281  METRO
 298  Air Force               =  63.20    6   5   65.28( 354)    0   0  |    0   0  |   63.22  295 |   63.03  301 |   63.43  298 |   64.25  291  MOUNTAIN WEST
 299  Ball State              =  63.20    2   8   72.32( 159)    0   0  |    0   1  |   63.20  297 |   63.15  297 |   63.28  304 |   63.14  307  MAC
 300  Morehead State          =  63.12    4   8   70.90( 207)    0   0  |    0   2  |   63.12  299 |   62.41  311 |   64.44  283 |   64.85  285  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 301  Purdue Fort Wayne       =  63.09    4   6   67.46( 319)    0   0  |    0   0  |   63.01  300 |   63.15  298 |   63.33  300 |   66.14  265  HORIZON
 302  Brown                   =  62.91    3   8   65.74( 345)    0   0  |    0   0  |   62.84  303 |   62.86  303 |   63.31  302 |   61.68  325  IVY
 303  Prairie View A&M        =  62.89    0   8   83.58(   9)    0   1  |    0   4  |   62.92  302 |   62.89  302 |   62.71  313 |   61.53  332  SWAC
 304  Fairleigh Dickinson     =  62.85    6   4   70.27( 233)    0   1  |    0   1  |   62.59  305 |   63.23  296 |   63.26  306 |   67.26  239  NEC
 305  Mercyhurst              =  62.76    5   8   74.87(  84)    0   1  |    0   3  |   62.66  304 |   62.62  305 |   63.45  297 |   66.98  248  NEC
 306  UMBC                    =  62.74    4   8   71.04( 202)    0   0  |    0   2  |   62.56  307 |   62.51  306 |   63.95  292 |   66.47  261  AM. EAST
 307  Southern Utah           =  62.70    0  10   76.15(  53)    0   1  |    0   1  |   62.59  306 |   62.65  304 |   63.28  303 |   61.39  334  BIG SKY
 308  Incarnate Word          =  62.69    0  12   78.87(  26)    0   2  |    0   3  |   62.56  308 |   62.50  307 |   63.58  295 |   61.37  336  SOUTHLAND
 309  Stetson                 =  62.53    1   9   84.28(   6)    0   2  |    0   4  |   62.52  309 |   62.49  308 |   62.66  315 |   63.09  308  ATLANTIC SUN
 310  Sacred Heart            =  62.50    3   8   67.38( 321)    0   0  |    0   0  |   62.40  310 |   62.45  309 |   62.98  311 |   62.26  317  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 311  Southern                =  62.37    0  10   86.77(   1)    0   3  |    0   5  |   62.20  312 |   62.42  310 |   63.01  310 |   62.78  312  SWAC
 312  Wagner                  =  62.27    1   9   84.44(   5)    0   3  |    0   4  |   62.27  311 |   62.17  312 |   62.42  317 |   62.83  310  NEC
 313  Nicholls                =  62.18    2  10   71.88( 175)    0   1  |    0   1  |   62.11  313 |   62.12  313 |   62.59  316 |   63.93  298  SOUTHLAND
 314  Saint Peter's           =  62.16    2   9   69.24( 272)    0   0  |    0   0  |   61.99  314 |   61.96  314 |   63.24  308 |   62.33  316  METRO
 315  Le Moyne                =  62.04    3   9   70.28( 232)    0   1  |    0   2  |   61.94  315 |   61.89  316 |   62.71  314 |   62.21  318  NEC
 316  Bryant                  =  61.78    3   8   72.19( 164)    0   0  |    0   1  |   61.85  316 |   61.90  315 |   61.25  325 |   61.63  328  AM. EAST
 317  Navy                    =  61.63    5   7   65.26( 355)    0   0  |    0   0  |   61.22  321 |   61.70  317 |   63.26  307 |   67.25  241  PATRIOT
 318  Stonehill               =  61.56    3   7   73.89( 103)    0   1  |    0   1  |   61.42  319 |   61.62  319 |   62.08  319 |   63.16  306  NEC
 319  Hampton                 =  61.50    2   9   70.21( 239)    0   0  |    0   0  |   61.41  320 |   61.48  321 |   61.94  320 |   62.04  321  CAA
 320  Alabama A&M             =  61.46    3   6   71.37( 193)    0   0  |    0   0  |   61.46  318 |   61.49  320 |   61.42  323 |   62.81  311  SWAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 321  Central Connecticut     =  61.37    4   6   69.19( 276)    0   0  |    0   1  |   61.13  323 |   61.66  318 |   61.85  321 |   65.14  280  NEC
 322  New Hampshire           =  61.37    5   7   68.22( 304)    0   0  |    0   1  |   61.53  317 |   61.30  324 |   60.80  329 |   62.37  314  AM. EAST
 323  Manhattan               =  61.26    5   7   65.05( 356)    0   1  |    0   2  |   61.17  322 |   61.01  327 |   62.12  318 |   62.34  315  METRO
 324  Bucknell                =  61.19    3   9   73.29( 124)    0   1  |    0   1  |   61.12  324 |   61.05  325 |   61.71  322 |   63.55  300  PATRIOT
 325  Detroit Mercy           =  61.07    1   8   73.88( 104)    0   1  |    0   2  |   60.46  330 |   61.39  323 |   63.11  309 |   65.24  279  HORIZON
 326  Southern Indiana        =  61.07    2   9   70.59( 222)    0   2  |    0   2  |   61.04  325 |   61.03  326 |   61.26  324 |   59.41  344  OVC
 327  North Alabama           =  60.85    2   7   74.96(  81)    0   1  |    0   1  |   60.97  326 |   60.96  328 |   60.12  333 |   61.61  330  UAC
 328  Binghamton              =  60.75    6   5   65.48( 352)    0   0  |    0   0  |   60.79  328 |   60.81  329 |   60.44  331 |   62.39  313  AM. EAST
 329  Cleveland State         =  60.73    3   6   72.44( 155)    0   0  |    0   0  |   60.39  331 |   61.41  322 |   60.95  328 |   64.15  293  HORIZON
 330  VMI                     =  60.46    4   5   64.61( 361)    0   0  |    0   1  |   60.63  329 |   60.50  331 |   59.66  336 |   58.67  349  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 331  West Georgia            =  60.40    2   8   72.87( 140)    0   1  |    0   1  |   60.27  333 |   60.31  332 |   61.16  326 |   61.45  333  UAC
 332  UTSA                    =  60.36    4   7   67.68( 314)    0   0  |    0   1  |   60.84  327 |   59.46  338 |   59.99  334 |   62.16  319  AMERICAN
 333  Army                    =  60.33    4   7   64.94( 358)    0   1  |    0   1  |   60.36  332 |   60.13  334 |   60.60  330 |   61.09  338  PATRIOT
 334  South Carolina Upstate  =  60.21    3   9   67.18( 324)    0   0  |    0   0  |   60.02  335 |   60.17  333 |   61.16  327 |   60.98  339  BIG SOUTH
 335  Chicago State           =  60.12    4  10   75.08(  79)    0   1  |    0   3  |   60.25  334 |   59.73  336 |   60.33  332 |   64.03  295  NEC
 336  West Florida            =  59.77    1  10   67.65( 316)    0   0  |    0   0  |   59.83  336 |   59.79  335 |   59.47  338 |   57.00  356  ATLANTIC SUN
 337  The Citadel             =  59.69    3   7   71.38( 190)    0   0  |    0   0  |   59.47  338 |   60.72  330 |   58.75  343 |   61.53  331  SOCON
 338  Maine                   =  59.50    4   9   68.58( 292)    0   0  |    0   0  |   59.55  337 |   59.57  337 |   59.18  341 |   61.26  337  AM. EAST
 339  New Haven               =  59.35    3   7   68.32( 300)    0   0  |    0   1  |   59.40  340 |   59.29  339 |   59.26  339 |   61.38  335  NEC
 340  UL Monroe               =  59.31    1  11   78.78(  28)    0   2  |    0   4  |   59.46  339 |   59.02  340 |   59.19  340 |   57.17  355  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 341  Norfolk State           =  58.90    1  11   74.37(  93)    0   0  |    0   1  |   58.67  341 |   59.00  341 |   59.70  335 |   59.43  343  MEAC
 342  South Carolina State    =  58.51    3   9   69.27( 267)    0   0  |    0   0  |   58.50  342 |   58.62  343 |   58.30  350 |   58.79  347  MEAC
 343  Texas Southern          =  58.50    0  11   81.11(  16)    0   1  |    0   3  |   58.45  344 |   58.63  342 |   58.50  346 |   58.15  351  SWAC
 344  Delaware State          =  58.44    3   8   65.70( 346)    0   1  |    0   1  |   58.48  343 |   58.49  344 |   58.20  351 |   56.99  357  MEAC
 345  Holy Cross              =  58.20    1  11   70.83( 209)    0   0  |    0   2  |   57.92  350 |   58.14  346 |   59.49  337 |   57.36  353  PATRIOT
 346  UAlbany                 =  58.18    3  11   67.28( 323)    0   0  |    0   1  |   58.11  345 |   58.13  348 |   58.59  345 |   59.17  345  AM. EAST
 347  Eastern Illinois        =  58.10    1  11   77.10(  36)    0   3  |    0   4  |   58.00  348 |   58.01  351 |   58.68  344 |   58.94  346  OVC
 348  Loyola Maryland         =  58.04    2   8   67.03( 327)    0   1  |    0   1  |   57.80  352 |   58.01  350 |   59.07  342 |   59.69  341  PATRIOT
 349  Alabama State           =  58.03    2   8   79.84(  20)    0   0  |    0   3  |   58.03  346 |   58.14  345 |   57.84  352 |   63.45  303  SWAC
 350  Niagara                 =  58.01    4   7   63.35( 365)    0   2  |    0   2  |   57.93  349 |   57.98  352 |   58.40  348 |   59.69  342  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 351  Western Illinois        =  57.97    1  11   71.54( 186)    0   1  |    0   2  |   58.01  347 |   58.04  349 |   57.64  353 |   53.68  364  OVC
 352  North Carolina Central  =  57.82    0  11   76.70(  39)    0   1  |    0   1  |   57.86  351 |   57.91  353 |   57.52  354 |   54.78  361  MEAC
 353  Mount St. Mary's        =  57.77    3   9   67.67( 315)    0   1  |    0   2  |   57.46  354 |   58.13  347 |   58.45  347 |   61.63  327  METRO
 354  NJIT                    =  57.38    3  11   70.35( 230)    0   0  |    0   0  |   57.19  356 |   57.28  356 |   58.37  349 |   60.28  340  AM. EAST
 355  Jackson State           =  57.38    2   9   83.83(   7)    0   2  |    0   4  |   57.46  353 |   57.45  354 |   56.87  355 |   61.65  326  SWAC
 356  Coppin State            =  57.22    1  12   78.79(  27)    0   1  |    0   1  |   57.27  355 |   57.32  355 |   56.81  356 |   54.77  362  MEAC
 357  Mississippi Valley Stat =  56.78    0  11   85.36(   2)    0   2  |    0   3  |   56.90  357 |   56.98  357 |   55.91  358 |   50.48  365  SWAC
 358  Gardner-Webb            =  56.41    1   9   74.00( 102)    0   2  |    0   2  |   56.42  358 |   56.46  358 |   56.30  357 |   54.13  363  BIG SOUTH
 359  Rider                   =  54.72    2  10   70.93( 206)    0   2  |    0   2  |   54.57  359 |   54.62  360 |   55.60  359 |   57.40  352  METRO
 360  Maryland Eastern Shore  =  54.33    0  14   75.65(  62)    0   0  |    0   0  |   54.28  360 |   54.69  359 |   53.86  363 |   55.02  360  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 19
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.79]                                               [  3.75]       [  3.80]       [  3.98]       [  3.23]
 361  Morgan State            =  53.80    2   9   65.59( 349)    0   0  |    0   0  |   53.72  361 |   53.87  361 |   54.01  362 |   56.67  358  MEAC
 362  Canisius                =  53.33    3   9   66.83( 331)    0   0  |    0   1  |   53.13  362 |   53.35  362 |   54.17  361 |   58.16  350  METRO
 363  Florida A&M             =  52.59    0  11   73.48( 114)    0   0  |    0   1  |   52.33  363 |   52.23  363 |   54.42  360 |   57.22  354  SWAC
 364  Alcorn State            =  50.56    0  12   81.54(  13)    0   3  |    0   4  |   50.22  364 |   50.98  364 |   51.24  364 |   55.61  359  SWAC
 365  Arkansas-Pine Bluff     =  47.24    0  12   85.08(   3)    0   1  |    0   7  |   46.56  365 |   47.82  365 |   49.03  365 |   58.74  348  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         86.90     16   Vanderbilt
   2  BIG 12                      86.48     16   Houston
   3  BIG TEN                     85.82     18   Illinois
   4  BIG EAST                    84.57     11   UConn
   5  ACC                         83.61     18   Duke
   6  PAC-12                      81.58      9   Utah State
   7  A10                         76.16     14   Saint Louis
   8  MOUNTAIN WEST               75.25     10   Grand Canyon
   9  WCC                         74.60     10   Saint Mary's
  10  AMERICAN                    73.11     13   Wichita State
  11  MVC                         72.47     11   Murray State
  12  CUSA                        71.77     10   Sam Houston
  13  MAC                         70.51     12   Akron
  14  BIG WEST                    70.16     12   UC Santa Barbara
  15  CAA                         69.51     13   UNC Wilmington
  16  IVY                         69.24      8   Pennsylvania
  17  SUN BELT                    68.48     14   Arkansas State
  18  BIG SKY                     68.20     11   Montana State
  19  SOUTHLAND                   68.20     12   McNeese
  20  SUMMIT                      67.79      8   St. Thomas
  21  SOCON                       67.35     11   Tennessee Tech
  22  HORIZON                     66.24     12   Wright State
  23  BIG SOUTH                   65.84      9   High Point
  24  UAC                         65.71      9   Central Arkansas
  25  ATLANTIC SUN                65.34      8   Queens University
  26  OVC                         64.12      9   Tennessee State
  27  PATRIOT                     63.51     10   Boston University
  28  METRO                       62.45     13   Siena
  29  NEC                         61.91      9   Long Island University
  30  AM. EAST                    61.61      9   UMass Lowell
  31  MEAC                        58.45      8   Howard
  32  SWAC                        58.42     12   Bethune-Cookman
```
