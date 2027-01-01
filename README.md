# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- [OLRE, Brady West's NCAA tournament rating (expected tournament wins), revived](docs/OLRE.md)
- [Injury adjustment: a team's rating without a player, from the player ratings](docs/INJURY.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-31. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 31 Thursday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.66 = 8.7 points. The chance of winning is about
NORMDIST(margin / 11.4): favoured by 8.7, the home team wins 78% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
   1  Illinois                = 103.66   12   1   76.07(  49)    2   1  |    3   1  |  104.25    1 |  103.70    1 |  101.06    1 |   95.24    3  BIG TEN
   2  Houston                 =  96.79   13   1   76.99(  37)    2   1  |    3   1  |   97.02    2 |   96.99    2 |   95.43    3 |   95.32    2  BIG 12
   3  Duke                    =  95.93   12   2   76.39(  44)    3   2  |    4   2  |   96.09    3 |   95.63    3 |   95.82    2 |   95.80    1  ACC
   4  Arizona                 =  95.02   12   2   78.69(  23)    2   2  |    4   2  |   95.08    4 |   94.96    4 |   94.88    4 |   94.79    4  BIG 12
   5  Vanderbilt              =  94.55   14   0   66.82( 342)    0   0  |    1   0  |   94.79    5 |   94.83    5 |   93.00    6 |   93.18    7  SEC
   6  Utah State              =  94.33   12   2   72.35( 148)    1   0  |    3   0  |   94.58    6 |   94.47    6 |   92.97    8 |   87.93   22  PAC-12
   7  Kansas                  =  93.79   12   2   77.16(  35)    0   2  |    2   2  |   94.08    7 |   93.87    7 |   92.43   11 |   90.88   11  BIG 12
   8  Miami                   =  93.64   12   3   70.29( 228)    1   2  |    4   3  |   93.92    9 |   93.53    8 |   92.62   10 |   87.64   23  ACC
   9  UCLA                    =  93.61   13   1   72.99( 125)    2   0  |    3   1  |   93.99    8 |   93.53    9 |   92.14   14 |   90.10   14  BIG TEN
  10  Florida                 =  92.86   12   2   75.96(  52)    1   2  |    2   2  |   92.87   11 |   92.85   11 |   92.87    9 |   94.20    5  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
  11  Nebraska                =  92.81   13   1   70.24( 232)    0   0  |    1   1  |   92.89   10 |   92.91   10 |   92.32   12 |   89.88   16  BIG TEN
  12  Michigan State          =  92.66   13   1   73.77( 102)    2   0  |    4   1  |   92.59   14 |   92.63   12 |   93.00    7 |   93.39    6  BIG TEN
  13  Texas                   =  92.50   14   0   67.61( 325)    1   0  |    4   0  |   92.85   12 |   92.40   14 |   91.21   16 |   91.65    8  SEC
  14  UConn                   =  92.48   10   4   79.60(  18)    2   4  |    3   4  |   92.63   13 |   92.62   13 |   91.57   15 |   90.15   12  BIG EAST
  15  Gonzaga                 =  92.43    7   5   81.14(  12)    0   3  |    2   5  |   92.57   15 |   92.24   15 |   92.20   13 |   86.67   30  PAC-12
  16  Iowa State              =  92.20   11   3   69.39( 271)    0   1  |    3   2  |   92.05   16 |   92.09   16 |   93.02    5 |   89.30   17  BIG 12
  17  Virginia                =  91.74   13   1   73.93(  97)    1   0  |    3   0  |   91.88   17 |   91.78   18 |   91.07   18 |   91.03    9  ACC
  18  BYU                     =  91.73   11   3   74.46(  87)    0   2  |    1   3  |   91.83   18 |   91.82   17 |   91.12   17 |   86.43   31  BIG 12
  19  St. John's              =  91.14   12   3   77.88(  28)    2   0  |    3   2  |   91.38   19 |   91.31   19 |   89.82   20 |   90.03   15  BIG EAST
  20  Texas Tech              =  90.95   10   3   71.95( 163)    1   1  |    2   3  |   91.17   20 |   91.10   20 |   89.73   21 |   87.96   21  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
  21  Ole Miss                =  90.54   13   1   69.16( 273)    1   1  |    2   1  |   90.76   21 |   90.79   21 |   89.09   23 |   86.69   29  SEC
  22  Indiana                 =  90.45   14   0   72.56( 140)    0   0  |    3   0  |   90.67   22 |   90.35   22 |   89.68   22 |   91.00   10  BIG TEN
  23  LSU                     =  90.25   14   0   71.88( 166)    2   0  |    3   0  |   90.58   23 |   90.33   23 |   88.73   25 |   90.11   13  SEC
  24  Michigan                =  89.80    9   5   77.36(  34)    0   2  |    2   3  |   89.46   27 |   90.02   24 |   90.85   19 |   89.17   18  BIG TEN
  25  Texas A&M               =  89.56   13   1   67.16( 335)    0   0  |    3   0  |   89.92   24 |   89.28   27 |   88.59   26 |   87.62   24  SEC
  26  West Virginia           =  89.41   12   2   72.85( 130)    0   2  |    2   2  |   89.77   26 |   89.32   25 |   88.04   29 |   86.84   27  BIG 12
  27  USC                     =  89.39   13   2   75.39(  65)    1   1  |    1   2  |   89.82   25 |   89.31   26 |   87.66   31 |   86.21   33  BIG TEN
  28  Baylor                  =  89.02    9   3   73.04( 124)    0   2  |    1   3  |   89.23   28 |   88.95   28 |   88.25   28 |   84.40   45  BIG 12
  29  Auburn                  =  88.89   10   4   70.47( 223)    0   1  |    0   2  |   88.99   30 |   88.88   29 |   88.51   27 |   82.94   51  SEC
  30  Marquette               =  88.72   10   5   75.62(  56)    0   3  |    0   4  |   89.22   29 |   88.43   31 |   87.13   34 |   80.98   69  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
  31  Oklahoma State          =  88.33   11   3   73.07( 121)    0   1  |    1   2  |   88.75   31 |   88.17   32 |   86.80   37 |   82.68   54  BIG 12
  32  Alabama                 =  88.32    9   5   81.24(  11)    1   3  |    1   5  |   88.35   32 |   88.49   30 |   87.88   30 |   87.39   25  SEC
  33  San Diego State         =  87.86   10   3   76.45(  41)    1   3  |    1   3  |   88.00   33 |   87.91   33 |   87.16   33 |   84.56   43  PAC-12
  34  Purdue                  =  87.65    9   6   78.22(  25)    0   2  |    2   3  |   87.48   34 |   87.36   34 |   88.92   24 |   84.37   46  BIG TEN
  35  Arkansas                =  87.07   10   4   70.57( 220)    0   4  |    1   4  |   86.96   37 |   87.11   35 |   87.48   32 |   86.82   28  SEC
  36  Louisville              =  87.00   10   4   80.32(  17)    2   2  |    4   2  |   87.14   35 |   86.76   39 |   86.82   36 |   89.00   19  ACC
  37  Tennessee               =  87.00   11   3   73.76( 103)    2   0  |    2   3  |   86.96   38 |   87.08   36 |   87.02   35 |   88.21   20  SEC
  38  Cincinnati              =  86.92   13   1   70.12( 236)    0   0  |    1   1  |   87.00   36 |   86.99   37 |   86.47   38 |   86.35   32  BIG 12
  39  Iowa                    =  86.76   10   4   73.28( 115)    0   2  |    2   3  |   86.85   39 |   86.82   38 |   86.26   39 |   85.36   37  BIG TEN
  40  TCU                     =  86.41   12   2   69.50( 267)    1   1  |    2   2  |   86.68   40 |   86.38   40 |   85.26   42 |   86.18   34  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
  41  Murray State            =  85.83   14   1   68.51( 294)    0   0  |    0   1  |   85.89   41 |   85.95   41 |   85.38   41 |   82.35   57  MVC
  42  NC State                =  85.83   10   5   73.05( 123)    0   2  |    2   3  |   85.87   42 |   85.89   42 |   85.50   40 |   82.64   55  ACC
  43  Ohio State              =  85.59    9   6   75.25(  69)    1   4  |    1   4  |   85.66   43 |   85.61   43 |   85.24   43 |   82.62   56  BIG TEN
  44  Creighton               =  85.22   11   4   81.32(  10)    3   1  |    6   2  |   85.44   44 |   85.08   45 |   84.59   48 |   85.14   38  BIG EAST
  45  Minnesota               =  85.03   10   4   71.49( 188)    0   2  |    2   3  |   85.26   45 |   85.16   44 |   83.80   51 |   81.72   60  BIG TEN
  46  Syracuse                =  84.86   11   3   66.77( 344)    0   2  |    0   2  |   84.96   46 |   84.64   47 |   84.83   46 |   81.45   63  ACC
  47  SMU                     =  84.78   12   2   69.86( 249)    0   2  |    1   2  |   84.90   47 |   84.38   49 |   84.98   45 |   86.13   35  ACC
  48  North Carolina          =  84.50   10   4   75.45(  64)    0   0  |    1   3  |   84.37   50 |   85.01   46 |   84.15   50 |   84.50   44  ACC
  49  Georgia                 =  84.45   11   3   68.28( 305)    0   1  |    1   2  |   84.40   49 |   84.19   51 |   85.16   44 |   84.71   41  SEC
  50  Saint Mary's            =  84.39   11   4   74.49(  86)    1   1  |    1   2  |   84.65   48 |   84.32   50 |   83.40   53 |   84.68   42  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
  51  Grand Canyon            =  84.19   11   2   71.60( 180)    0   1  |    0   2  |   84.32   51 |   84.19   52 |   83.67   52 |   84.30   47  MOUNTAIN WEST
  52  Kentucky                =  84.19   11   3   71.85( 169)    1   2  |    3   2  |   84.31   52 |   83.60   53 |   84.74   47 |   87.25   26  SEC
  53  Pittsburgh              =  83.86   13   1   71.51( 186)    0   0  |    0   1  |   83.99   53 |   84.49   48 |   82.15   65 |   84.93   40  ACC
  54  Wisconsin               =  83.50    9   5   74.78(  78)    0   0  |    1   3  |   83.40   59 |   83.32   60 |   84.26   49 |   82.93   52  BIG TEN
  55  Florida State           =  83.40   11   4   69.97( 240)    0   3  |    1   4  |   83.52   54 |   83.51   54 |   82.67   59 |   81.65   62  ACC
  56  Virginia Tech           =  83.35   11   4   71.94( 164)    0   1  |    1   4  |   83.49   56 |   83.49   55 |   82.47   62 |   82.23   59  ACC
  57  Seton Hall              =  83.35   12   3   74.67(  82)    0   1  |    1   2  |   83.43   58 |   83.39   57 |   82.94   57 |   85.54   36  BIG EAST
  58  Wake Forest             =  83.30   10   4   68.64( 291)    0   2  |    0   3  |   83.37   60 |   83.34   59 |   82.91   58 |   80.18   77  ACC
  59  Providence              =  83.28    9   6   77.44(  33)    1   3  |    1   4  |   83.44   57 |   82.92   62 |   83.27   54 |   80.56   73  BIG EAST
  60  New Mexico              =  83.19   10   3   74.24(  91)    1   0  |    2   0  |   83.26   64 |   83.41   56 |   82.48   61 |   84.06   49  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
  61  Saint Louis             =  83.15    9   5   71.20( 202)    0   0  |    0   1  |   83.50   55 |   82.39   69 |   83.01   56 |   81.70   61  A10
  62  Xavier                  =  83.11   10   5   74.59(  83)    1   1  |    2   4  |   83.34   62 |   83.36   58 |   81.67   69 |   80.52   74  BIG EAST
  63  George Washington       =  83.07   12   2   67.63( 324)    1   0  |    1   0  |   83.31   63 |   82.74   65 |   82.62   60 |   81.20   65  A10
  64  DePaul                  =  82.98   10   4   71.84( 170)    0   1  |    1   2  |   83.15   65 |   83.09   61 |   82.02   68 |   80.89   70  BIG EAST
  65  Missouri                =  82.86    8   6   72.70( 134)    0   4  |    1   4  |   83.35   61 |   82.59   67 |   81.30   74 |   79.43   79  SEC
  66  Villanova               =  82.76   10   4   75.50(  63)    1   1  |    1   2  |   82.71   68 |   82.75   64 |   83.03   55 |   84.98   39  BIG EAST
  67  Notre Dame              =  82.66   12   3   72.32( 151)    0   2  |    2   3  |   82.85   66 |   82.82   63 |   81.56   71 |   83.22   50  ACC
  68  Mississippi State       =  82.58   10   4   73.20( 117)    0   0  |    0   1  |   82.84   67 |   82.71   66 |   81.22   76 |   78.96   86  SEC
  69  Nevada                  =  82.48   11   2   72.56( 139)    0   0  |    1   0  |   82.54   70 |   82.55   68 |   82.06   67 |   82.80   53  MOUNTAIN WEST
  70  Rutgers                 =  82.38    9   4   68.02( 315)    1   2  |    1   2  |   82.56   69 |   82.33   70 |   81.67   70 |   77.95   94  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
  71  Arizona State           =  82.25   11   3   69.94( 244)    0   1  |    0   1  |   82.27   71 |   82.30   71 |   82.07   66 |   81.10   66  BIG 12
  72  UCF                     =  81.83    8   6   72.89( 128)    0   2  |    1   2  |   81.76   74 |   81.77   75 |   82.24   63 |   78.37   91  BIG 12
  73  Boise State             =  81.83    9   5   73.07( 122)    0   1  |    0   1  |   81.83   73 |   82.01   73 |   81.49   72 |   79.25   84  PAC-12
  74  VCU                     =  81.77   10   4   70.25( 231)    0   0  |    0   0  |   81.85   72 |   81.84   74 |   81.34   73 |   81.07   67  A10
  75  Santa Clara             =  81.77   10   5   75.56(  58)    0   0  |    0   1  |   81.69   75 |   81.73   76 |   82.20   64 |   82.34   58  WCC
  76  Colorado                =  81.33    8   6   72.63( 136)    0   0  |    0   2  |   81.48   77 |   81.01   79 |   81.25   75 |   76.83  104  BIG 12
  77  Wichita State           =  81.31   10   3   71.79( 174)    0   0  |    0   1  |   81.56   76 |   81.31   77 |   80.22   83 |   81.23   64  AMERICAN
  78  California              =  81.15   10   4   70.17( 235)    0   2  |    1   4  |   81.22   78 |   81.21   78 |   80.71   78 |   81.00   68  ACC
  79  Seattle U               =  81.09   10   4   69.55( 263)    0   1  |    0   1  |   80.70   80 |   82.10   72 |   80.86   77 |   76.39  109  WCC
  80  Memphis                 =  80.78    9   5   78.82(  22)    1   2  |    2   3  |   81.07   79 |   80.88   81 |   79.32   91 |   80.24   76  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
  81  Davidson                =  80.63   13   2   68.95( 281)    0   0  |    0   0  |   80.63   81 |   80.64   83 |   80.64   80 |   79.26   83  A10
  82  High Point              =  80.56   13   1   67.02( 337)    0   1  |    0   1  |   80.60   84 |   80.92   80 |   79.74   88 |   84.27   48  BIG SOUTH
  83  Butler                  =  80.55    8   7   73.51( 109)    0   2  |    0   4  |   80.60   83 |   80.84   82 |   79.79   86 |   76.48  107  BIG EAST
  84  South Carolina          =  80.52   12   2   66.91( 339)    0   0  |    1   1  |   80.62   82 |   80.54   84 |   80.07   84 |   80.79   71  SEC
  85  South Florida           =  80.51   10   5   72.75( 132)    0   0  |    0   1  |   80.54   85 |   80.47   85 |   80.47   81 |   80.36   75  AMERICAN
  86  Tulsa                   =  80.44    8   5   71.27( 196)    0   1  |    0   1  |   80.43   86 |   80.32   87 |   80.69   79 |   78.02   93  AMERICAN
  87  Oregon State            =  80.05   13   2   67.70( 322)    0   0  |    0   0  |   80.31   87 |   80.40   86 |   78.23   96 |   79.40   80  PAC-12
  88  Oregon                  =  79.97    7   6   76.01(  51)    0   3  |    0   5  |   80.18   88 |   80.18   88 |   78.68   94 |   77.27   99  BIG TEN
  89  Oklahoma                =  79.76    9   5   68.85( 284)    0   0  |    2   2  |   79.60   92 |   79.80   89 |   80.39   82 |   79.38   81  SEC
  90  Wyoming                 =  79.76    9   4   70.60( 219)    0   0  |    0   1  |   79.99   89 |   79.66   90 |   78.95   92 |   77.44   97  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
  91  Stanford                =  79.64   10   5   72.21( 156)    0   1  |    0   1  |   79.67   90 |   79.52   91 |   79.77   87 |   79.31   82  ACC
  92  Washington              =  79.45    7   6   74.06(  94)    0   2  |    0   4  |   79.38   93 |   79.32   92 |   80.02   85 |   78.48   88  BIG TEN
  93  Maryland                =  79.36    7   7   74.88(  75)    0   2  |    1   4  |   79.62   91 |   79.22   93 |   78.52   95 |   75.31  117  BIG TEN
  94  UC Irvine               =  78.99    9   3   72.11( 159)    0   0  |    0   0  |   79.09   95 |   78.48   97 |   79.51   89 |   78.38   90  BIG WEST
  95  Texas State             =  78.95   13   2   66.88( 340)    0   1  |    0   1  |   79.28   94 |   79.06   94 |   77.35  102 |   77.00  102  PAC-12
  96  Georgetown              =  78.61   10   5   70.96( 210)    0   3  |    0   4  |   78.68   96 |   78.69   95 |   78.15   98 |   79.68   78  BIG EAST
  97  Clemson                 =  78.58    7   8   75.52(  61)    0   2  |    0   5  |   78.45   97 |   78.47   98 |   79.34   90 |   77.91   96  ACC
  98  Wright State            =  78.26    8   5   70.90( 211)    0   0  |    0   0  |   78.41   98 |   78.51   96 |   77.15  104 |   74.44  127  HORIZON
  99  Akron                   =  78.24    7   3   69.62( 259)    0   0  |    0   0  |   78.12  100 |   78.14   99 |   78.93   93 |   77.29   98  MAC
 100  George Mason            =  78.10   12   2   63.82( 365)    0   0  |    0   0  |   78.17   99 |   78.12  100 |   77.73  101 |   78.24   92  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 101  Illinois State          =  77.96    7   6   72.83( 131)    0   0  |    0   3  |   77.87  101 |   78.02  101 |   78.23   97 |   75.56  113  MVC
 102  Colorado State          =  77.59    9   6   75.04(  74)    0   1  |    0   1  |   77.52  102 |   77.66  102 |   77.80  100 |   77.92   95  PAC-12
 103  McNeese                 =  77.47    9   2   70.28( 229)    0   0  |    0   0  |   77.38  104 |   77.39  104 |   77.97   99 |   80.65   72  SOUTHLAND
 104  UC Santa Barbara        =  77.26    9   2   67.99( 318)    0   0  |    0   0  |   77.42  103 |   77.49  103 |   76.15  109 |   76.54  106  BIG WEST
 105  Boston College          =  77.04   11   3   65.74( 353)    0   0  |    0   2  |   77.17  105 |   77.13  105 |   76.33  108 |   76.91  103  ACC
 106  Miami (OH)              =  76.64    9   2   69.59( 262)    0   0  |    0   0  |   76.63  107 |   76.63  106 |   76.66  105 |   79.22   85  MAC
 107  Western Kentucky        =  76.52    8   4   73.71( 105)    0   1  |    0   1  |   76.72  106 |   76.53  107 |   75.65  112 |   76.23  111  CUSA
 108  Dayton                  =  76.43    8   7   69.67( 258)    0   0  |    0   1  |   76.24  110 |   76.48  108 |   77.17  103 |   74.76  122  A10
 109  Kansas State            =  76.36    8   6   72.89( 127)    0   2  |    1   3  |   76.39  108 |   76.11  111 |   76.66  106 |   76.77  105  BIG 12
 110  UNLV                    =  76.28    7   6   76.13(  47)    0   1  |    0   4  |   76.33  109 |   76.29  109 |   76.05  111 |   76.43  108  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 111  UNC Wilmington          =  76.21   11   1   68.23( 308)    0   0  |    0   0  |   76.22  111 |   76.25  110 |   76.13  110 |   78.43   89  CAA
 112  Saint Joseph's          =  76.14   11   2   66.81( 343)    0   0  |    0   0  |   76.10  112 |   76.09  112 |   76.40  107 |   78.81   87  A10
 113  Sam Houston             =  75.60    5   7   77.86(  29)    0   1  |    0   2  |   75.78  114 |   75.59  115 |   74.90  115 |   74.06  131  CUSA
 114  St. Bonaventure         =  75.53   10   4   67.48( 328)    0   0  |    0   0  |   75.59  115 |   75.61  114 |   75.12  114 |   74.88  120  A10
 115  Charlotte               =  75.45   11   3   69.77( 254)    0   0  |    0   0  |   75.54  116 |   75.54  116 |   74.85  116 |   77.05  101  AMERICAN
 116  Tennessee Tech          =  75.43   10   3   70.89( 212)    0   2  |    0   2  |   76.02  113 |   74.85  118 |   73.95  128 |   73.42  142  SOCON
 117  Montana State           =  75.42    5   6   76.50(  40)    0   2  |    0   3  |   75.47  117 |   75.62  113 |   74.83  117 |   73.71  138  BIG SKY
 118  Penn State              =  75.08    9   5   69.01( 277)    0   2  |    0   2  |   75.24  118 |   75.20  117 |   74.16  123 |   75.66  112  BIG TEN
 119  Liberty                 =  74.91    7   4   69.80( 252)    0   0  |    0   0  |   74.85  119 |   74.77  119 |   75.41  113 |   74.55  125  CUSA
 120  Rhode Island            =  74.71   10   3   66.69( 346)    0   0  |    0   0  |   74.85  120 |   74.69  120 |   74.15  124 |   75.44  115  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 121  Arkansas State          =  74.28   10   4   67.23( 333)    0   0  |    0   1  |   74.13  121 |   74.41  121 |   74.63  120 |   74.51  126  SUN BELT
 122  Northwestern            =  74.11    7   7   73.10( 118)    0   2  |    0   3  |   73.98  124 |   74.05  123 |   74.79  118 |   76.33  110  BIG TEN
 123  Pacific                 =  74.03    8   6   70.74( 214)    0   1  |    0   1  |   73.99  123 |   74.01  124 |   74.23  121 |   74.17  130  WCC
 124  Fordham                 =  74.02   11   2   66.47( 348)    0   1  |    0   1  |   73.99  122 |   74.09  122 |   74.00  127 |   77.24  100  A10
 125  Stephen F. Austin       =  73.80    6   6   70.48( 222)    0   0  |    0   1  |   73.75  130 |   73.76  127 |   74.08  125 |   73.44  141  SOUTHLAND
 126  St. Thomas              =  73.80    7   8   69.81( 251)    0   0  |    0   1  |   73.77  129 |   73.62  128 |   74.21  122 |   70.88  177  SUMMIT
 127  James Madison           =  73.77   10   4   68.44( 298)    0   0  |    0   0  |   73.93  125 |   73.79  125 |   73.05  134 |   73.58  139  SUN BELT
 128  Kennesaw State          =  73.77    7   4   69.49( 268)    0   0  |    0   1  |   73.79  128 |   73.58  130 |   74.01  126 |   73.87  136  CUSA
 129  Loyola Chicago          =  73.63    7   6   72.33( 150)    0   0  |    0   0  |   73.79  127 |   73.78  126 |   72.68  142 |   71.23  173  A10
 130  Belmont                 =  73.61    7   6   71.70( 178)    0   0  |    0   0  |   73.44  133 |   73.44  133 |   74.68  119 |   75.39  116  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 131  San Diego               =  73.57    9   4   71.13( 205)    0   0  |    0   1  |   73.83  126 |   73.61  129 |   72.37  148 |   74.57  124  WCC
 132  Richmond                =  73.49    8   6   70.61( 218)    0   0  |    0   0  |   73.65  131 |   73.40  134 |   72.96  137 |   72.96  147  A10
 133  San Francisco           =  73.46    9   6   71.25( 198)    0   0  |    0   0  |   73.36  134 |   73.45  132 |   73.91  130 |   74.83  121  WCC
 134  Furman                  =  73.40   10   3   67.40( 330)    0   0  |    0   0  |   73.48  132 |   73.50  131 |   72.87  139 |   74.03  132  SOCON
 135  Portland State          =  73.19    5   6   76.56(  39)    0   0  |    0   1  |   73.14  135 |   73.32  135 |   73.18  132 |   73.14  145  BIG SKY
 136  North Texas             =  73.08    7   6   70.80( 213)    0   0  |    0   0  |   73.08  136 |   73.12  136 |   72.99  136 |   72.60  151  AMERICAN
 137  Hawai'i                 =  72.91    6   4   68.14( 310)    0   0  |    0   0  |   72.76  139 |   72.83  138 |   73.73  131 |   73.79  137  MOUNTAIN WEST
 138  Washington State        =  72.79    5  10   76.63(  38)    0   2  |    0   3  |   72.79  138 |   72.91  137 |   72.53  147 |   71.34  172  PAC-12
 139  Southern Illinois       =  72.69    6   7   70.23( 233)    0   0  |    0   0  |   72.64  141 |   72.63  142 |   73.01  135 |   71.07  174  MVC
 140  Cal State Fullerton     =  72.69    6   5   71.48( 190)    0   2  |    0   3  |   72.92  137 |   72.45  144 |   72.10  152 |   72.21  156  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 141  William & Mary          =  72.64    7   5   72.30( 153)    0   2  |    0   2  |   72.54  142 |   72.80  139 |   72.77  141 |   74.44  128  CAA
 142  Siena                   =  72.56   11   4   69.73( 256)    0   1  |    0   1  |   72.48  143 |   72.69  140 |   72.64  144 |   75.55  114  METRO
 143  App State               =  72.53    7   6   72.92( 126)    0   0  |    0   1  |   72.69  140 |   72.65  141 |   71.62  163 |   72.78  149  SUN BELT
 144  Utah Valley             =  72.50    6   5   71.40( 192)    0   0  |    0   0  |   72.43  144 |   72.45  145 |   72.91  138 |   74.93  119  BIG WEST
 145  UIC                     =  72.46    8   5   68.18( 309)    0   0  |    0   2  |   72.38  146 |   72.44  146 |   72.83  140 |   74.43  129  MVC
 146  Temple                  =  72.43    7   7   71.49( 187)    0   0  |    0   0  |   72.23  149 |   72.50  143 |   73.18  133 |   72.04  157  AMERICAN
 147  Towson                  =  72.22    6   6   71.40( 193)    0   0  |    0   0  |   72.32  148 |   71.93  154 |   72.33  149 |   71.99  159  CAA
 148  Central Arkansas        =  72.19    7   5   75.55(  60)    0   2  |    0   4  |   72.40  145 |   72.19  148 |   71.31  166 |   74.63  123  UAC
 149  Tennessee State         =  72.15    5   4   71.87( 167)    0   0  |    0   3  |   72.15  150 |   72.12  149 |   72.21  151 |   71.42  169  OVC
 150  Charleston              =  72.10    6   6   71.24( 200)    0   0  |    0   0  |   72.07  151 |   72.11  150 |   72.23  150 |   71.64  163  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 151  Kent State              =  72.08    8   3   70.04( 238)    0   0  |    0   0  |   71.82  156 |   72.42  147 |   72.56  146 |   74.96  118  MAC
 152  Old Dominion            =  72.08   10   4   68.48( 297)    0   1  |    0   1  |   72.34  147 |   72.05  152 |   70.98  173 |   73.32  144  SUN BELT
 153  Florida Atlantic        =  72.02    6   6   73.45( 110)    0   0  |    0   0  |   72.01  153 |   72.02  153 |   72.06  154 |   73.90  135  AMERICAN
 154  Florida International   =  71.95    8   4   69.46( 269)    0   0  |    0   0  |   71.90  154 |   71.71  157 |   72.60  145 |   73.08  146  CUSA
 155  Marshall                =  71.89    6   7   68.58( 293)    0   0  |    0   2  |   72.06  152 |   72.10  151 |   70.80  177 |   68.97  216  SUN BELT
 156  Northern Iowa           =  71.88    5   8   74.75(  79)    0   2  |    0   2  |   71.52  160 |   71.61  159 |   73.94  129 |   73.93  134  MVC
 157  Valparaiso              =  71.83    7   5   68.32( 301)    0   0  |    1   0  |   71.89  155 |   71.73  156 |   71.77  159 |   72.68  150  MVC
 158  San José State          =  71.77    8   5   68.07( 313)    0   0  |    0   0  |   71.74  157 |   71.76  155 |   71.89  156 |   71.61  165  MOUNTAIN WEST
 159  Idaho                   =  71.75    3   8   73.30( 114)    0   0  |    0   0  |   71.59  159 |   71.64  158 |   72.65  143 |   68.84  219  BIG SKY
 160  UT Martin               =  71.53    6   7   72.42( 145)    0   0  |    0   0  |   71.72  158 |   71.50  160 |   70.76  178 |   70.09  188  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 161  Louisiana Tech          =  71.50    9   5   69.14( 275)    0   1  |    0   1  |   71.44  163 |   71.49  161 |   71.80  157 |   73.40  143  SUN BELT
 162  Campbell                =  71.50    6   9   75.59(  57)    0   1  |    0   2  |   71.44  164 |   71.48  162 |   71.78  158 |   70.84  178  CAA
 163  Pennsylvania            =  71.47    8   5   69.62( 260)    0   2  |    0   2  |   71.45  162 |   71.47  163 |   71.52  165 |   73.99  133  IVY
 164  Colgate                 =  71.43    6   7   74.09(  93)    0   1  |    0   2  |   71.49  161 |   71.10  169 |   71.77  160 |   70.60  180  PATRIOT
 165  Georgia Tech            =  71.36    8   7   68.10( 311)    0   2  |    0   4  |   71.30  165 |   71.38  164 |   71.58  164 |   71.39  170  ACC
 166  Cal State Northridge    =  71.31    6   5   69.81( 250)    0   0  |    0   0  |   71.20  168 |   71.25  166 |   71.91  155 |   71.39  171  BIG WEST
 167  Ohio                    =  71.24    8   3   67.99( 317)    0   0  |    0   1  |   71.26  166 |   71.29  165 |   71.08  171 |   72.54  154  MAC
 168  Yale                    =  71.22    5   7   73.88(  98)    0   0  |    0   1  |   71.07  170 |   71.11  168 |   72.08  153 |   73.50  140  IVY
 169  Rice                    =  71.15    8   5   70.00( 239)    0   0  |    0   0  |   71.24  167 |   71.22  167 |   70.65  179 |   71.44  167  AMERICAN
 170  Middle Tennessee        =  71.02    6   6   72.72( 133)    0   1  |    0   2  |   70.92  171 |   70.86  172 |   71.74  161 |   72.47  155  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 171  Lamar                   =  70.96    5   7   70.21( 234)    0   0  |    0   0  |   71.16  169 |   70.78  175 |   70.42  184 |   68.07  224  SOUTHLAND
 172  Drake                   =  70.85    7   7   69.51( 265)    0   1  |    0   1  |   70.79  174 |   70.86  171 |   71.10  169 |   70.00  192  MVC
 173  UT Rio Grande Valley    =  70.81    5   7   72.89( 129)    0   0  |    0   1  |   70.66  177 |   70.69  176 |   71.65  162 |   71.42  168  SOUTHLAND
 174  Pepperdine              =  70.80    8   5   67.58( 326)    0   0  |    0   0  |   70.86  173 |   70.84  174 |   70.47  182 |   69.49  207  WCC
 175  Toledo                  =  70.79    6   7   73.22( 116)    0   2  |    0   2  |   70.69  175 |   70.86  173 |   71.09  170 |   72.60  152  MAC
 176  Bowling Green           =  70.77    5   6   69.78( 253)    0   1  |    0   1  |   70.65  178 |   70.88  170 |   71.10  168 |   70.64  179  MAC
 177  Columbia                =  70.68    9   4   64.59( 362)    0   1  |    0   1  |   70.86  172 |   70.37  186 |   70.51  181 |   71.92  160  IVY
 178  East Tennessee State    =  70.63    9   5   68.31( 302)    0   0  |    0   1  |   70.59  179 |   70.60  177 |   70.88  176 |   72.92  148  SOCON
 179  Boston University       =  70.62    9   4   68.33( 300)    0   0  |    0   0  |   70.67  176 |   70.54  180 |   70.53  180 |   71.62  164  PATRIOT
 180  Utah                    =  70.53    7   7   67.64( 323)    0   0  |    0   1  |   70.48  183 |   70.48  183 |   70.88  175 |   71.02  176  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 181  South Dakota State      =  70.48    8   5   68.61( 292)    0   0  |    0   0  |   70.53  182 |   70.55  179 |   70.11  188 |   71.84  161  SUMMIT
 182  Texas A&M-Corpus Christ =  70.43    5   7   76.42(  43)    0   1  |    0   1  |   70.44  184 |   70.42  185 |   70.41  185 |   71.57  166  SOUTHLAND
 183  Delaware                =  70.40    6   5   72.04( 161)    0   1  |    0   1  |   70.56  180 |   70.52  182 |   69.52  195 |   70.06  189  CUSA
 184  Loyola Marymount        =  70.40    7   8   69.75( 255)    0   0  |    0   0  |   70.43  185 |   70.31  187 |   70.45  183 |   70.57  182  WCC
 185  Western Michigan        =  70.36    6   4   69.97( 241)    0   0  |    0   1  |   70.54  181 |   70.59  178 |   69.15  207 |   69.80  197  MAC
 186  Queens University       =  70.32    9   8   72.40( 147)    0   3  |    0   5  |   70.09  190 |   70.54  181 |   70.94  174 |   72.03  158  ATLANTIC SUN
 187  Hofstra                 =  70.28    3   9   73.07( 120)    0   1  |    0   3  |   70.00  192 |   70.43  184 |   71.20  167 |   69.28  211  CAA
 188  Stony Brook             =  70.25    8   4   65.43( 356)    0   0  |    0   1  |   70.28  186 |   70.26  189 |   70.15  187 |   70.33  185  CAA
 189  Princeton               =  70.16    6   7   72.52( 142)    0   0  |    0   1  |   70.24  187 |   70.23  190 |   69.70  192 |   69.46  208  IVY
 190  Eastern Michigan        =  70.13    6   5   70.35( 226)    0   0  |    0   1  |   70.20  188 |   70.04  191 |   70.00  189 |   70.15  187  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 191  UTEP                    =  70.10    7   4   66.53( 347)    0   0  |    0   0  |   70.18  189 |   70.28  188 |   69.41  201 |   69.56  204  MOUNTAIN WEST
 192  UC Davis                =  70.00    7   5   65.70( 354)    0   0  |    0   0  |   69.75  195 |   70.01  193 |   71.08  172 |   69.90  193  MOUNTAIN WEST
 193  Bethune-Cookman         =  69.92    1  12   85.25(   4)    0   2  |    0   6  |   70.05  191 |   70.03  192 |   69.19  206 |   65.42  273  SWAC
 194  UAB                     =  69.76    6   8   68.99( 278)    0   0  |    0   0  |   69.69  196 |   69.65  197 |   70.29  186 |   70.58  181  AMERICAN
 195  Florida Gulf Coast      =  69.71    5   8   71.57( 183)    0   0  |    0   1  |   69.81  194 |   69.59  198 |   69.50  197 |   67.55  236  ATLANTIC SUN
 196  Northern Illinois       =  69.63    9   5   71.66( 179)    0   1  |    0   2  |   69.89  193 |   69.72  194 |   68.35  222 |   70.46  183  HORIZON
 197  Massachusetts           =  69.63    6   6   69.05( 276)    0   0  |    0   0  |   69.66  197 |   69.70  195 |   69.37  202 |   69.56  203  MAC
 198  New Mexico State        =  69.50    2   9   75.30(  67)    0   1  |    0   3  |   69.44  199 |   69.43  199 |   69.86  191 |   67.04  246  CUSA
 199  Mercer                  =  69.45    5   9   75.85(  53)    0   0  |    0   1  |   69.46  198 |   69.42  201 |   69.51  196 |   69.89  195  SOCON
 200  Duquesne                =  69.36    7   6   64.39( 363)    0   0  |    0   0  |   69.35  200 |   69.43  200 |   69.26  203 |   69.89  194  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 201  Cornell                 =  69.29    5   7   71.09( 206)    0   1  |    0   2  |   69.29  201 |   69.20  202 |   69.42  200 |   69.64  201  IVY
 202  American University     =  69.21    7   7   71.91( 165)    0   0  |    0   1  |   69.28  202 |   69.17  203 |   68.99  211 |   69.66  200  PATRIOT
 203  Denver                  =  69.11    4  10   73.79( 101)    0   1  |    0   1  |   69.16  203 |   69.02  206 |   69.05  208 |   66.48  255  WCC
 204  Buffalo                 =  69.09    3   8   73.38( 113)    0   0  |    0   0  |   69.01  205 |   69.06  205 |   69.49  198 |   67.53  237  MAC
 205  Cal Poly                =  69.01    3   8   77.96(  27)    0   1  |    0   1  |   68.97  206 |   68.99  207 |   69.19  205 |   68.53  221  BIG WEST
 206  Merrimack               =  68.99    6   8   69.42( 270)    0   2  |    0   2  |   68.89  208 |   68.87  210 |   69.67  193 |   68.19  223  METRO
 207  Northern Arizona        =  68.99    3   8   80.53(  15)    0   2  |    0   3  |   69.06  204 |   69.09  204 |   68.53  219 |   66.59  251  BIG SKY
 208  Northwestern State      =  68.97    5   7   75.52(  62)    0   0  |    0   2  |   68.89  209 |   68.90  208 |   69.44  199 |   68.93  217  SOUTHLAND
 209  Tulane                  =  68.92    7   7   67.82( 320)    0   0  |    0   0  |   68.88  210 |   68.87  211 |   69.22  204 |   67.98  225  AMERICAN
 210  Fresno State            =  68.86    8   6   68.71( 287)    0   0  |    0   0  |   68.54  214 |   69.70  196 |   68.67  218 |   72.60  153  PAC-12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 211  Samford                 =  68.83    5   6   72.53( 141)    0   0  |    0   1  |   68.80  211 |   68.81  212 |   68.97  212 |   69.60  202  SOCON
 212  Houston Christian       =  68.80    7   5   67.24( 332)    0   0  |    0   2  |   68.92  207 |   68.79  213 |   68.28  223 |   67.82  231  SOUTHLAND
 213  Georgia State           =  68.73    5   9   68.96( 279)    0   0  |    0   0  |   68.78  212 |   68.88  209 |   68.26  225 |   63.95  295  SUN BELT
 214  UC San Diego            =  68.67    4   7   73.53( 108)    0   1  |    0   1  |   68.42  216 |   68.54  216 |   69.96  190 |   71.05  175  BIG WEST
 215  Portland                =  68.64    5   8   72.12( 158)    0   0  |    0   0  |   68.56  213 |   68.63  214 |   69.03  209 |   69.33  210  WCC
 216  Harvard                 =  68.48    2  10   71.83( 171)    0   1  |    0   2  |   68.34  217 |   68.24  220 |   69.53  194 |   65.48  271  IVY
 217  Jacksonville State      =  68.43    7   6   70.44( 224)    0   1  |    0   1  |   68.31  218 |   68.37  219 |   69.02  210 |   71.76  162  CUSA
 218  Oral Roberts            =  68.39    4   7   77.12(  36)    0   0  |    0   4  |   68.45  215 |   68.56  215 |   67.84  227 |   67.63  234  SUMMIT
 219  Eastern Washington      =  68.20    3   9   76.45(  42)    0   0  |    0   0  |   67.95  220 |   68.37  218 |   68.93  213 |   69.05  215  BIG SKY
 220  Howard                  =  68.10    7   7   68.07( 314)    0   0  |    0   0  |   67.97  219 |   68.38  217 |   68.14  226 |   69.52  206  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 221  Montana                 =  67.79    4   7   74.84(  76)    0   1  |    0   1  |   67.57  225 |   67.97  221 |   68.41  221 |   69.79  198  BIG SKY
 222  Troy                    =  67.76    5   8   70.31( 227)    0   0  |    0   1  |   67.61  224 |   67.62  227 |   68.70  216 |   69.09  212  SUN BELT
 223  Cal State Bakersfield   =  67.72    5   6   71.04( 208)    0   0  |    0   0  |   67.88  221 |   67.89  222 |   66.72  245 |   65.65  266  BIG WEST
 224  Green Bay               =  67.68    4   9   72.27( 154)    0   0  |    0   1  |   67.62  223 |   67.82  224 |   67.73  228 |   66.91  248  HORIZON
 225  Elon                    =  67.67    5   8   71.57( 182)    0   0  |    0   1  |   67.86  222 |   67.75  225 |   66.76  244 |   67.36  239  CAA
 226  Western Carolina        =  67.59    4   7   75.20(  71)    0   1  |    0   2  |   67.56  226 |   67.73  226 |   67.47  234 |   68.25  222  SOCON
 227  Vermont                 =  67.47    4  10   69.92( 245)    0   1  |    0   1  |   67.48  227 |   67.02  231 |   68.27  224 |   64.93  279  AM. EAST
 228  North Dakota State      =  67.46    3  12   74.56(  85)    0   0  |    0   1  |   67.21  231 |   67.30  229 |   68.83  215 |   67.08  245  SUMMIT
 229  UT Arlington            =  67.40    4   7   71.24( 199)    0   0  |    0   1  |   67.31  228 |   67.82  223 |   67.04  238 |   69.08  213  UAC
 230  Youngstown State        =  67.36    5   7   73.56( 107)    0   1  |    0   3  |   67.30  229 |   67.41  228 |   67.52  232 |   70.03  190  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 231  Bradley                 =  67.21    3   9   69.96( 243)    0   0  |    0   0  |   66.94  234 |   66.93  232 |   68.87  214 |   67.69  232  MVC
 232  Northeastern            =  67.12    5  10   74.67(  81)    0   1  |    0   1  |   67.22  230 |   67.17  230 |   66.60  246 |   66.86  249  CAA
 233  Presbyterian            =  67.09    4   8   74.34(  89)    0   0  |    0   2  |   67.02  232 |   66.92  233 |   67.68  229 |   67.18  243  BIG SOUTH
 234  Long Beach State        =  66.95    4   9   74.58(  84)    0   1  |    0   1  |   66.94  233 |   66.90  234 |   67.05  237 |   67.88  229  BIG WEST
 235  Utah Tech               =  66.92    4   8   75.67(  55)    0   1  |    0   1  |   66.81  235 |   66.82  236 |   67.53  231 |   68.92  218  BIG SKY
 236  Northern Colorado       =  66.91    3   8   73.60( 106)    0   1  |    0   1  |   66.57  242 |   66.74  239 |   68.69  217 |   69.37  209  BIG SKY
 237  La Salle                =  66.89    6   7   71.56( 184)    0   2  |    0   2  |   66.81  236 |   66.84  235 |   67.33  235 |   69.83  196  A10
 238  Iona                    =  66.76    6   9   68.28( 303)    0   1  |    0   2  |   66.66  241 |   66.60  242 |   67.48  233 |   65.96  263  METRO
 239  Austin Peay             =  66.75    2   9   73.08( 119)    0   0  |    0   0  |   66.68  240 |   66.74  240 |   67.04  239 |   66.21  259  UAC
 240  Radford                 =  66.65    4   9   74.82(  77)    0   0  |    0   1  |   66.74  238 |   66.75  238 |   66.09  256 |   66.99  247  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 241  Chattanooga             =  66.60    5   7   66.28( 349)    0   0  |    0   1  |   66.75  237 |   66.81  237 |   65.59  266 |   64.22  291  SOCON
 242  Evansville              =  66.57    5   7   70.70( 216)    0   0  |    0   0  |   66.71  239 |   66.59  243 |   65.90  258 |   66.43  256  MVC
 243  Tarleton State          =  66.53    6   5   69.37( 272)    0   0  |    0   1  |   66.39  243 |   66.71  241 |   66.77  243 |   70.03  191  UAC
 244  Drexel                  =  66.35    7   7   68.66( 290)    0   1  |    0   1  |   66.32  244 |   66.38  246 |   66.42  248 |   69.74  199  CAA
 245  California Baptist      =  66.33    5   8   71.06( 207)    0   0  |    0   1  |   65.79  254 |   66.40  245 |   68.51  220 |   70.31  186  BIG WEST
 246  Indiana State           =  66.31    4   9   71.15( 204)    0   1  |    0   2  |   66.20  245 |   66.19  250 |   66.99  240 |   66.13  261  MVC
 247  Monmouth                =  66.27    2  13   74.34(  90)    0   1  |    0   3  |   66.17  246 |   66.23  248 |   66.77  242 |   64.97  278  CAA
 248  Oakland                 =  66.23    2  13   83.25(   8)    0   3  |    0   6  |   65.95  251 |   66.15  251 |   67.61  230 |   67.95  227  HORIZON
 249  South Alabama           =  66.22    7   7   69.87( 248)    0   0  |    0   1  |   66.07  248 |   66.57  244 |   66.18  252 |   70.35  184  SUN BELT
 250  Abilene Christian       =  66.20    4   7   70.26( 230)    0   0  |    0   0  |   66.16  247 |   66.12  253 |   66.52  247 |   66.58  252  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 251  Missouri State          =  66.11    3   7   72.26( 155)    0   1  |    0   1  |   65.77  255 |   66.35  247 |   67.09  236 |   67.91  228  CUSA
 252  IU Indianapolis         =  66.10    7   6   68.34( 299)    0   0  |    0   0  |   66.06  249 |   66.12  252 |   66.25  251 |   67.35  240  HORIZON
 253  Coastal Carolina        =  66.03    6   8   70.98( 209)    0   1  |    0   2  |   65.76  257 |   66.21  249 |   66.82  241 |   67.98  226  SUN BELT
 254  UC Riverside            =  65.97    2   9   73.39( 112)    0   1  |    0   1  |   66.01  250 |   66.04  254 |   65.70  264 |   64.41  287  BIG WEST
 255  Charleston Southern     =  65.88    4   9   69.72( 257)    0   0  |    0   0  |   65.84  252 |   65.84  257 |   66.10  255 |   65.43  272  BIG SOUTH
 256  Dartmouth               =  65.83    4   7   66.12( 351)    0   0  |    0   0  |   65.77  256 |   65.81  258 |   66.13  253 |   63.60  301  IVY
 257  South Dakota            =  65.78    5   9   68.92( 282)    0   1  |    0   2  |   65.71  259 |   65.77  259 |   66.12  254 |   65.51  270  SUMMIT
 258  Milwaukee               =  65.76    2  12   78.54(  24)    0   2  |    0   4  |   65.74  258 |   65.88  256 |   65.62  265 |   64.49  286  HORIZON
 259  Longwood                =  65.72    6   7   67.90( 319)    0   0  |    0   0  |   65.70  260 |   65.71  260 |   65.80  261 |   66.70  250  BIG SOUTH
 260  UMass Lowell            =  65.65    6   7   69.50( 266)    0   0  |    0   1  |   65.81  253 |   65.94  255 |   64.43  282 |   65.83  264  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 261  Bellarmine              =  65.43    6   8   71.45( 191)    0   2  |    0   2  |   65.48  261 |   65.49  261 |   65.11  273 |   67.28  241  ATLANTIC SUN
 262  Lipscomb                =  65.36    4  11   71.82( 173)    0   0  |    0   4  |   65.30  262 |   65.29  263 |   65.78  262 |   65.26  274  ATLANTIC SUN
 263  Wofford                 =  65.22    4   9   70.69( 217)    0   0  |    0   2  |   65.12  266 |   65.18  266 |   65.75  263 |   65.74  265  SOCON
 264  SIU Edwardsville        =  65.18    4   8   68.82( 285)    0   1  |    0   1  |   65.12  265 |   64.97  270 |   65.82  260 |   64.64  283  OVC
 265  Louisiana               =  65.17    2  10   72.69( 135)    0   1  |    0   2  |   65.18  263 |   65.15  267 |   65.19  272 |   61.23  332  SUN BELT
 266  Fairfield               =  65.17    8   5   65.19( 358)    0   0  |    0   0  |   64.96  270 |   65.21  264 |   65.97  257 |   69.05  214  METRO
 267  Jacksonville            =  65.09    2  10   80.49(  16)    0   2  |    0   4  |   65.02  267 |   65.10  268 |   65.35  270 |   63.94  297  ATLANTIC SUN
 268  Sacramento State        =  65.06    1   9   73.39( 111)    0   0  |    0   0  |   65.15  264 |   64.70  277 |   65.37  269 |   63.48  306  BIG WEST
 269  Omaha                   =  64.99    3  10   74.36(  88)    0   3  |    0   3  |   64.80  272 |   65.20  265 |   65.45  268 |   65.20  277  SUMMIT
 270  East Carolina           =  64.96    4   9   67.56( 327)    0   0  |    0   0  |   64.98  268 |   64.98  269 |   64.86  275 |   63.95  294  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 271  Grambling               =  64.92    5   6   72.62( 137)    0   2  |    0   2  |   64.97  269 |   64.90  271 |   64.71  277 |   67.24  242  SWAC
 272  Winthrop                =  64.89    1  11   72.17( 157)    0   2  |    0   2  |   64.61  274 |   64.73  275 |   66.38  249 |   63.57  302  BIG SOUTH
 273  Northern Kentucky       =  64.87    6   7   68.28( 304)    0   1  |    0   1  |   64.29  281 |   65.42  262 |   66.33  250 |   68.82  220  HORIZON
 274  Air Force               =  64.85    8   5   65.58( 355)    0   0  |    0   0  |   64.80  273 |   64.77  272 |   65.22  271 |   66.33  257  MOUNTAIN WEST
 275  North Carolina A&T      =  64.84    5   6   67.27( 331)    0   0  |    0   0  |   64.85  271 |   64.74  274 |   64.94  274 |   65.65  267  CAA
 276  Southeast Missouri Stat =  64.71    4   8   71.71( 177)    0   0  |    0   0  |   64.54  276 |   64.47  279 |   65.87  259 |   66.03  262  OVC
 277  Central Michigan        =  64.60    3   8   75.34(  66)    0   0  |    0   1  |   64.60  275 |   64.75  273 |   64.32  284 |   66.56  254  MAC
 278  Georgia Southern        =  64.49    5  10   68.69( 288)    0   0  |    0   0  |   64.40  277 |   64.54  278 |   64.75  276 |   65.24  275  SUN BELT
 279  Idaho State             =  64.46    2   9   75.30(  68)    0   1  |    0   1  |   64.31  279 |   64.72  276 |   64.62  279 |   65.24  276  BIG SKY
 280  Marist                  =  64.31    3   9   67.71( 321)    0   0  |    0   2  |   64.11  282 |   64.12  283 |   65.51  267 |   63.95  296  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 281  North Florida           =  64.20    7   7   72.57( 138)    0   3  |    0   4  |   64.29  280 |   63.91  288 |   64.40  283 |   67.86  230  ATLANTIC SUN
 282  Kansas City             =  64.14    7   7   65.99( 352)    0   0  |    0   1  |   64.34  278 |   64.27  281 |   63.02  304 |   62.65  314  SUMMIT
 283  UNC Greensboro          =  64.13    3   9   71.86( 168)    0   0  |    0   1  |   64.11  283 |   64.18  282 |   64.10  287 |   62.33  320  SOCON
 284  Long Island University  =  64.10    2  13   78.13(  26)    0   1  |    0   3  |   64.02  284 |   63.96  286 |   64.70  278 |   65.53  269  NEC
 285  North Dakota            =  64.09    6   8   71.53( 185)    0   0  |    0   1  |   63.96  286 |   64.45  280 |   64.00  289 |   67.65  233  SUMMIT
 286  SE Louisiana            =  64.00    6   9   76.13(  48)    0   2  |    0   3  |   63.86  287 |   64.03  285 |   64.51  280 |   69.53  205  SOUTHLAND
 287  Southern Miss           =  63.98    4  10   72.47( 143)    0   2  |    0   2  |   63.98  285 |   64.09  284 |   63.73  294 |   66.16  260  SUN BELT
 288  Little Rock             =  63.81    4   9   72.03( 162)    0   0  |    0   0  |   63.85  288 |   63.86  289 |   63.54  299 |   64.25  290  UAC
 289  Brown                   =  63.68    5   8   64.77( 359)    0   0  |    0   0  |   63.58  289 |   63.52  290 |   64.45  281 |   63.03  312  IVY
 290  UNC Asheville           =  63.47    3  10   71.17( 203)    0   0  |    0   0  |   63.17  294 |   63.93  287 |   63.90  293 |   64.33  288  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 291  Lindenwood              =  63.46    2  10   72.04( 160)    0   1  |    0   2  |   63.52  290 |   63.01  293 |   64.01  288 |   62.62  315  OVC
 292  Ball State              =  63.28    2   8   72.43( 144)    0   0  |    0   1  |   63.25  292 |   63.22  292 |   63.52  300 |   63.13  310  MAC
 293  Stonehill               =  63.22    4   8   73.95(  96)    0   1  |    0   1  |   62.99  296 |   63.36  291 |   63.98  291 |   64.06  292  NEC
 294  LSU New Orleans         =  63.11    1  11   74.03(  95)    0   4  |    0   4  |   62.94  298 |   62.90  298 |   64.23  285 |   63.08  311  SOUTHLAND
 295  Eastern Kentucky        =  63.07    3   8   70.74( 215)    0   0  |    0   1  |   63.25  291 |   62.68  302 |   63.02  305 |   63.94  298  UAC
 296  East Texas A&M          =  63.06    3  10   76.34(  45)    0   1  |    0   1  |   63.18  293 |   62.96  294 |   62.75  309 |   66.29  258  SOUTHLAND
 297  Incarnate Word          =  63.03    1  13   78.93(  21)    0   3  |    0   4  |   62.86  299 |   62.80  301 |   64.20  286 |   61.78  327  SOUTHLAND
 298  Stetson                 =  63.01    1  12   80.79(  14)    0   1  |    0   4  |   62.98  297 |   62.96  295 |   63.25  302 |   61.24  330  ATLANTIC SUN
 299  Lafayette               =  62.95    3  10   70.09( 237)    0   0  |    0   1  |   63.02  295 |   62.93  296 |   62.73  310 |   61.02  335  PATRIOT
 300  Morehead State          =  62.83    4   9   71.37( 194)    0   0  |    0   2  |   62.86  300 |   62.14  307 |   64.00  290 |   64.54  284  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 301  Robert Morris           =  62.70    3  11   71.25( 197)    0   0  |    0   1  |   62.32  305 |   62.88  299 |   63.96  292 |   65.53  268  HORIZON
 302  Mercyhurst              =  62.68    5   8   74.72(  80)    0   0  |    0   3  |   62.55  302 |   62.49  304 |   63.57  296 |   67.12  244  NEC
 303  Southern Utah           =  62.66    0  12   75.55(  59)    0   1  |    0   1  |   62.50  303 |   62.56  303 |   63.55  298 |   60.16  341  BIG SKY
 304  Fairleigh Dickinson     =  62.58    6   7   76.21(  46)    0   3  |    0   3  |   62.36  304 |   62.92  297 |   62.91  307 |   67.57  235  NEC
 305  Lehigh                  =  62.57    4   8   68.51( 296)    0   0  |    0   1  |   62.80  301 |   61.99  310 |   62.68  311 |   63.66  300  PATRIOT
 306  Quinnipiac              =  62.41    4   9   68.95( 280)    0   2  |    0   2  |   62.12  308 |   62.87  300 |   62.84  308 |   64.85  281  METRO
 307  Le Moyne                =  62.40    3  10   71.57( 181)    0   1  |    0   2  |   62.28  306 |   62.23  305 |   63.22  303 |   62.09  324  NEC
 308  Weber State             =  62.24    3  10   74.12(  92)    0   2  |    0   2  |   62.05  310 |   62.07  308 |   63.35  301 |   66.58  253  BIG SKY
 309  Nicholls                =  62.19    2  10   71.76( 175)    0   1  |    0   1  |   62.07  309 |   62.06  309 |   62.98  306 |   63.93  299  SOUTHLAND
 310  North Alabama           =  62.14    4   7   72.32( 152)    0   1  |    0   1  |   62.22  307 |   62.20  306 |   61.74  321 |   63.54  304  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 311  Saint Peter's           =  62.10    2   9   68.89( 283)    0   0  |    0   0  |   61.87  311 |   61.83  312 |   63.63  295 |   62.21  321  METRO
 312  Bryant                  =  61.74    4  10   71.83( 172)    0   0  |    0   0  |   61.85  312 |   61.90  311 |   60.94  328 |   62.17  322  AM. EAST
 313  Manhattan               =  61.70    6   7   64.70( 360)    0   1  |    0   1  |   61.58  314 |   61.50  315 |   62.59  313 |   63.16  309  METRO
 314  Wagner                  =  61.68    2   9   82.09(   9)    0   3  |    0   4  |   61.66  313 |   61.59  313 |   61.90  317 |   63.40  307  NEC
 315  Purdue Fort Wayne       =  61.57    4   8   67.47( 329)    0   0  |    0   0  |   61.44  315 |   61.57  314 |   62.14  315 |   64.66  282  HORIZON
 316  Hampton                 =  61.40    2   9   69.89( 247)    0   0  |    0   0  |   61.25  317 |   61.29  316 |   62.22  314 |   62.05  325  CAA
 317  Navy                    =  61.35    6   7   64.62( 361)    0   0  |    0   0  |   60.87  320 |   61.26  319 |   63.55  297 |   67.45  238  PATRIOT
 318  Sacred Heart            =  61.25    3  10   68.71( 286)    0   0  |    0   0  |   61.16  318 |   61.12  320 |   61.86  319 |   61.15  333  METRO
 319  VMI                     =  61.20    4   7   67.18( 334)    0   0  |    0   1  |   61.40  316 |   61.27  318 |   60.18  333 |   58.56  349  SOCON
 320  Central Connecticut     =  61.08    4   7   69.96( 242)    0   0  |    0   1  |   60.83  322 |   61.27  317 |   61.84  320 |   64.87  280  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 321  UL Monroe               =  61.05    1  13   79.39(  20)    0   3  |    0   4  |   61.07  319 |   60.99  322 |   61.13  326 |   56.97  354  SUN BELT
 322  Southern                =  61.00    0  11   86.61(   2)    0   3  |    0   6  |   60.84  321 |   61.07  321 |   61.53  322 |   62.60  316  SWAC
 323  West Georgia            =  60.93    3   9   71.71( 176)    0   1  |    0   2  |   60.75  326 |   60.82  323 |   61.94  316 |   62.13  323  UAC
 324  Army                    =  60.86    5   8   65.36( 357)    0   1  |    0   1  |   60.80  323 |   60.65  326 |   61.53  323 |   61.54  328  PATRIOT
 325  Bucknell                =  60.81    4  10   72.33( 149)    0   1  |    0   1  |   60.77  325 |   60.70  325 |   61.16  325 |   64.30  289  PATRIOT
 326  Southern Indiana        =  60.76    2  10   70.35( 225)    0   2  |    0   2  |   60.77  324 |   60.75  324 |   60.71  329 |   58.97  345  OVC
 327  South Carolina Upstate  =  60.66    3  10   68.68( 289)    0   1  |    0   1  |   60.43  328 |   60.54  327 |   61.90  318 |   60.79  338  BIG SOUTH
 328  Alabama A&M             =  60.40    3   7   73.71( 104)    0   0  |    0   2  |   60.41  329 |   60.38  330 |   60.39  330 |   62.70  313  SWAC
 329  Detroit Mercy           =  60.28    1  10   73.87( 100)    0   2  |    0   3  |   59.64  335 |   60.50  329 |   62.67  312 |   63.55  303  HORIZON
 330  UMBC                    =  60.26    4  10   70.54( 221)    0   0  |    0   2  |   60.12  331 |   60.06  333 |   61.26  324 |   64.50  285  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 331  UTSA                    =  60.13    4   8   69.90( 246)    0   0  |    0   2  |   60.68  327 |   59.08  339 |   59.71  334 |   62.34  319  AMERICAN
 332  Chicago State           =  60.12    4  12   76.01(  50)    0   1  |    0   3  |   60.26  330 |   59.70  335 |   60.28  331 |   64.04  293  NEC
 333  Texas Southern          =  59.98    1  11   81.06(  13)    0   1  |    0   4  |   59.86  333 |   60.10  332 |   60.25  332 |   60.76  339  SWAC
 334  Prairie View A&M        =  59.92    0  10   85.88(   3)    0   3  |    0   6  |   59.95  332 |   60.23  331 |   59.25  339 |   61.23  331  SWAC
 335  Norfolk State           =  59.88    1  13   75.14(  72)    0   0  |    0   2  |   59.58  337 |   59.93  334 |   61.09  327 |   58.99  344  MEAC
 336  West Florida            =  59.69    1  13   67.06( 336)    0   0  |    0   0  |   59.72  334 |   59.68  336 |   59.57  335 |   55.50  359  ATLANTIC SUN
 337  The Citadel             =  59.56    3   9   72.41( 146)    0   0  |    0   1  |   59.33  339 |   60.51  328 |   58.75  341 |   61.10  334  SOCON
 338  New Hampshire           =  59.37    5  10   68.08( 312)    0   1  |    0   2  |   59.62  336 |   59.22  338 |   58.55  346 |   60.99  337  AM. EAST
 339  Binghamton              =  59.24    6   6   66.25( 350)    0   0  |    0   1  |   59.33  338 |   59.33  337 |   58.66  344 |   62.36  318  AM. EAST
 340  Coppin State            =  58.73    2  13   77.61(  32)    0   0  |    0   1  |   58.73  340 |   58.74  341 |   58.72  342 |   57.49  352  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 341  Niagara                 =  58.71    5   7   63.88( 364)    0   1  |    0   2  |   58.57  341 |   58.63  342 |   59.44  337 |   61.29  329  METRO
 342  Maine                   =  58.45    4  11   68.01( 316)    0   0  |    0   0  |   58.51  342 |   58.50  343 |   58.12  348 |   60.29  340  AM. EAST
 343  Alabama State           =  58.36    2   9   79.41(  19)    0   1  |    0   3  |   58.28  344 |   58.38  346 |   58.61  345 |   63.26  308  SWAC
 344  South Carolina State    =  58.29    3  11   71.49( 189)    0   0  |    0   1  |   58.33  343 |   58.41  344 |   57.89  352 |   58.67  347  MEAC
 345  Cleveland State         =  58.29    3   8   73.87(  99)    0   0  |    0   0  |   58.07  347 |   58.90  340 |   58.10  349 |   63.51  305  HORIZON
 346  Gardner-Webb            =  58.28    1  11   77.67(  30)    0   2  |    0   3  |   58.27  345 |   58.23  347 |   58.45  347 |   53.95  363  BIG SOUTH
 347  UAlbany                 =  58.14    3  12   66.98( 338)    0   0  |    0   1  |   58.03  349 |   58.05  349 |   58.79  340 |   58.69  346  AM. EAST
 348  Jackson State           =  58.13    2  12   84.66(   6)    0   3  |    0   5  |   58.24  346 |   58.14  348 |   57.66  353 |   61.80  326  SWAC
 349  Mount St. Mary's        =  58.11    4   9   66.75( 345)    0   1  |    0   2  |   57.67  352 |   58.39  345 |   59.46  336 |   62.48  317  METRO
 350  Loyola Maryland         =  58.03    2  10   68.51( 295)    0   1  |    0   1  |   57.76  351 |   57.96  351 |   59.30  338 |   59.12  343  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 351  New Haven               =  58.00    3   9   71.21( 201)    0   1  |    0   2  |   58.04  348 |   57.94  352 |   57.95  351 |   61.00  336  NEC
 352  Western Illinois        =  57.90    1  11   71.37( 195)    0   1  |    0   3  |   58.00  350 |   57.99  350 |   57.30  354 |   53.61  364  OVC
 353  NJIT                    =  57.44    3  12   69.59( 261)    0   0  |    0   0  |   57.22  354 |   57.28  354 |   58.68  343 |   59.73  342  AM. EAST
 354  North Carolina Central  =  57.40    0  12   77.65(  31)    0   1  |    0   2  |   57.44  353 |   57.46  353 |   57.13  356 |   54.50  362  MEAC
 355  Holy Cross              =  56.97    1  12   69.54( 264)    0   1  |    0   2  |   56.75  356 |   56.87  357 |   58.08  350 |   56.22  358  PATRIOT
 356  Delaware State          =  56.79    3   9   66.86( 341)    0   1  |    0   1  |   56.86  355 |   57.07  355 |   55.95  357 |   56.94  355  MEAC
 357  Eastern Illinois        =  56.74    1  12   75.25(  70)    0   3  |    0   4  |   56.66  357 |   56.67  358 |   57.22  355 |   58.06  351  OVC
 358  Mississippi Valley Stat =  56.45    0  14   86.80(   1)    0   3  |    0   6  |   56.56  358 |   57.00  356 |   54.98  359 |   50.41  365  SWAC
 359  Rider                   =  54.21    2  11   69.14( 274)    0   2  |    0   2  |   54.02  359 |   54.09  359 |   55.24  358 |   56.70  356  METRO
 360  Maryland Eastern Shore  =  52.96    0  15   75.73(  54)    0   0  |    0   0  |   52.91  360 |   53.21  360 |   52.71  363 |   54.89  361  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 31
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.66]                                               [  3.60]       [  3.64]       [  3.93]       [  3.15]
 361  Canisius                =  52.85    3  10   68.25( 307)    0   0  |    0   1  |   52.63  362 |   52.74  362 |   54.01  360 |   58.12  350  METRO
 362  Morgan State            =  52.76    2  11   68.27( 306)    0   0  |    0   1  |   52.69  361 |   52.75  361 |   53.11  362 |   56.65  357  MEAC
 363  Florida A&M             =  51.46    0  12   75.05(  73)    0   1  |    0   1  |   51.12  363 |   51.02  363 |   53.69  361 |   57.03  353  SWAC
 364  Alcorn State            =  50.27    0  14   83.79(   7)    0   4  |    0   6  |   49.93  364 |   50.58  364 |   51.13  364 |   55.45  360  SWAC
 365  Arkansas-Pine Bluff     =  47.32    0  12   85.20(   5)    0   2  |    0   6  |   46.50  365 |   47.68  365 |   50.12  365 |   58.57  348  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         87.24     16   Vanderbilt
   2  BIG 12                      87.05     16   Houston
   3  BIG TEN                     86.18     18   Illinois
   4  BIG EAST                    84.75     11   UConn
   5  ACC                         84.03     18   Duke
   6  PAC-12                      81.63      9   Utah State
   7  A10                         76.21     14   Saint Louis
   8  MOUNTAIN WEST               75.55     10   Grand Canyon
   9  WCC                         74.73     10   Saint Mary's
  10  AMERICAN                    73.15     13   Wichita State
  11  MVC                         72.47     11   Murray State
  12  CUSA                        71.82     10   Western Kentucky
  13  MAC                         70.57     12   Akron
  14  BIG WEST                    70.21     12   UC Irvine
  15  CAA                         69.14     13   UNC Wilmington
  16  IVY                         68.85      8   Pennsylvania
  17  SUN BELT                    68.53     14   Arkansas State
  18  SOUTHLAND                   68.05     12   McNeese
  19  BIG SKY                     68.05     11   Montana State
  20  SOCON                       67.46     11   Tennessee Tech
  21  SUMMIT                      67.39      8   St. Thomas
  22  BIG SOUTH                   65.91      9   High Point
  23  HORIZON                     65.73     12   Wright State
  24  UAC                         65.45      9   Central Arkansas
  25  ATLANTIC SUN                65.35      8   Queens University
  26  OVC                         63.92      9   Tennessee State
  27  PATRIOT                     63.48     10   Colgate
  28  METRO                       62.24     13   Siena
  29  NEC                         61.76      9   Long Island University
  30  AM. EAST                    60.86      9   Vermont
  31  SWAC                        58.18     12   Bethune-Cookman
  32  MEAC                        58.11      8   Howard
```
