# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- [OLRE, Brady West's NCAA tournament rating (expected tournament wins), revived](docs/OLRE.md)
- [Injury adjustment: a team's rating without a player, from the player ratings](docs/INJURY.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-15. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 15 Tuesday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 4.00 = 9.0 points. The chance of winning is about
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
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
   1  Illinois                = 103.81   10   1   74.42(  91)    2   1  |    3   1  |  104.25    1 |  103.66    1 |  102.22    1 |   94.76    2  BIG TEN
   2  Houston                 =  95.82   11   1   76.55(  51)    3   0  |    3   1  |   96.00    2 |   96.05    2 |   94.62    4 |   94.55    3  BIG 12
   3  Vanderbilt              =  95.79   11   0   71.28( 197)    0   0  |    1   0  |   95.94    3 |   95.92    3 |   94.94    2 |   92.73    6  SEC
   4  Utah State              =  95.12   10   1   70.30( 232)    1   0  |    3   0  |   95.28    4 |   95.11    4 |   94.50    6 |   88.83   18  PAC-12
   5  Duke                    =  94.70    9   2   76.29(  56)    2   2  |    3   2  |   94.87    5 |   94.40    6 |   94.51    5 |   94.99    1  ACC
   6  Arizona                 =  94.65    9   2   80.05(  18)    2   2  |    3   2  |   94.64    6 |   94.61    5 |   94.76    3 |   94.25    4  BIG 12
   7  Kansas                  =  93.02    9   2   78.78(  28)    1   2  |    1   2  |   93.27    7 |   93.01    7 |   91.96    8 |   89.81   12  BIG 12
   8  Miami                   =  92.33    9   3   72.73( 147)    3   2  |    3   3  |   92.60    8 |   92.04   10 |   91.71   10 |   86.75   28  ACC
   9  UConn                   =  92.33    8   3   76.38(  53)    2   3  |    3   3  |   92.45    9 |   92.40    8 |   91.70   11 |   90.33    9  BIG EAST
  10  St. John's              =  92.08   10   2   74.93(  77)    2   1  |    2   2  |   92.28   10 |   91.91   11 |   91.56   13 |   90.13   10  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
  11  Iowa State              =  92.03    8   3   73.31( 127)    0   1  |    3   2  |   91.89   12 |   91.90   12 |   92.85    7 |   89.34   14  BIG 12
  12  Florida                 =  92.02    9   2   78.54(  30)    2   2  |    3   2  |   92.06   11 |   92.06    9 |   91.76    9 |   93.39    5  SEC
  13  BYU                     =  91.72   10   2   74.12( 101)    0   1  |    1   2  |   91.73   13 |   91.76   13 |   91.63   12 |   87.57   24  BIG 12
  14  UCLA                    =  91.51   10   1   74.61(  84)    2   0  |    2   1  |   91.73   14 |   91.72   14 |   90.16   17 |   89.13   16  BIG TEN
  15  Texas Tech              =  91.46    9   2   71.32( 195)    1   0  |    2   2  |   91.58   15 |   91.53   15 |   90.85   14 |   88.30   20  BIG 12
  16  Virginia                =  90.78   11   1   70.93( 204)    0   0  |    2   0  |   90.90   16 |   90.82   16 |   90.23   15 |   89.07   17  ACC
  17  Texas                   =  90.63   11   0   68.97( 271)    1   0  |    4   0  |   90.82   17 |   90.75   17 |   89.60   21 |   90.39    8  SEC
  18  Nebraska                =  90.61   10   1   74.89(  81)    0   0  |    1   1  |   90.73   19 |   90.64   18 |   90.02   20 |   89.76   13  BIG TEN
  19  Gonzaga                 =  90.57    6   4   80.09(  17)    0   1  |    2   4  |   90.76   18 |   90.37   20 |   90.15   18 |   86.88   27  PAC-12
  20  Michigan State          =  90.35   10   1   74.00( 103)    1   0  |    3   1  |   90.39   20 |   90.42   19 |   90.06   19 |   92.25    7  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
  21  Michigan                =  89.79    7   5   79.63(  22)    0   2  |    2   3  |   89.47   22 |   90.30   21 |   90.22   16 |   89.30   15  BIG TEN
  22  Texas A&M               =  89.54   10   1   71.86( 176)    0   0  |    4   0  |   89.86   21 |   89.17   22 |   88.83   22 |   86.92   26  SEC
  23  West Virginia           =  89.04    9   2   74.49(  88)    1   2  |    2   2  |   89.31   23 |   88.79   24 |   88.31   24 |   85.61   32  BIG 12
  24  Auburn                  =  88.96    8   3   72.47( 155)    0   2  |    0   2  |   89.01   24 |   88.94   23 |   88.78   23 |   83.91   46  SEC
  25  Alabama                 =  88.37    7   4   81.02(  12)    1   3  |    1   4  |   88.34   29 |   88.55   25 |   88.14   25 |   87.74   23  SEC
  26  Indiana                 =  88.37   12   0   72.04( 168)    0   0  |    2   0  |   88.49   25 |   88.31   28 |   87.93   27 |   90.05   11  BIG TEN
  27  Ole Miss                =  88.27   10   1   69.54( 251)    1   1  |    1   1  |   88.46   26 |   88.50   27 |   86.99   32 |   85.17   35  SEC
  28  LSU                     =  88.26   11   0   72.31( 160)    2   0  |    3   0  |   88.43   27 |   88.51   26 |   87.09   30 |   88.39   19  SEC
  29  Louisville              =  88.16    7   4   82.24(  11)    2   2  |    4   2  |   88.14   31 |   88.26   29 |   88.06   26 |   88.12   21  ACC
  30  USC                     =  88.00   11   1   76.34(  54)    1   1  |    1   1  |   88.43   28 |   87.74   30 |   86.65   33 |   86.42   29  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
  31  Marquette               =  87.84    8   4   71.41( 189)    0   3  |    0   3  |   88.26   30 |   87.30   32 |   87.01   31 |   79.35   83  BIG EAST
  32  TCU                     =  87.28    9   2   72.97( 137)    1   1  |    2   2  |   87.37   32 |   87.39   31 |   86.65   34 |   85.51   33  BIG 12
  33  Arkansas                =  87.07    8   3   70.55( 220)    0   2  |    1   3  |   86.97   35 |   87.04   34 |   87.54   29 |   87.22   25  SEC
  34  Iowa                    =  87.01    7   4   74.27(  95)    0   1  |    1   3  |   87.07   33 |   87.17   33 |   86.45   36 |   84.15   45  BIG TEN
  35  Baylor                  =  86.76    7   3   73.48( 120)    1   2  |    1   3  |   86.89   36 |   86.96   35 |   85.81   38 |   83.63   49  BIG 12
  36  Tennessee               =  86.73    8   3   78.47(  32)    2   0  |    3   3  |   86.70   37 |   86.88   36 |   86.60   35 |   88.07   22  SEC
  37  Purdue                  =  86.71    6   6   78.07(  36)    0   2  |    1   3  |   86.63   38 |   86.35   37 |   87.71   28 |   83.50   51  BIG TEN
  38  Oklahoma State          =  86.60    8   3   74.51(  87)    0   1  |    1   2  |   87.03   34 |   86.28   38 |   85.33   41 |   81.54   59  BIG 12
  39  Ohio State              =  86.27    7   5   75.65(  66)    1   3  |    1   3  |   86.29   39 |   86.24   39 |   86.23   37 |   83.11   53  BIG TEN
  40  Cincinnati              =  86.05   10   1   70.77( 210)    0   0  |    1   1  |   86.16   40 |   86.14   40 |   85.43   39 |   85.47   34  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
  41  San Diego State         =  85.78    8   2   74.09( 102)    0   2  |    0   2  |   85.89   42 |   85.82   41 |   85.24   42 |   83.59   50  PAC-12
  42  Saint Mary's            =  85.77    8   4   77.55(  38)    1   1  |    2   2  |   85.92   41 |   85.81   42 |   85.02   44 |   84.32   41  WCC
  43  North Carolina          =  85.45    8   3   75.72(  65)    0   1  |    1   3  |   85.47   43 |   85.42   43 |   85.39   40 |   84.89   37  ACC
  44  Saint Louis             =  84.98    8   4   72.27( 161)    0   0  |    0   1  |   85.29   44 |   84.22   45 |   85.06   43 |   82.89   54  A10
  45  NC State                =  84.96    9   3   70.54( 221)    0   0  |    1   1  |   84.99   45 |   85.01   44 |   84.79   45 |   83.70   48  ACC
  46  SMU                     =  84.17   10   2   68.40( 292)    0   1  |    1   2  |   84.38   46 |   83.53   52 |   84.45   47 |   85.07   36  ACC
  47  Georgia                 =  84.15    8   3   72.17( 165)    0   1  |    1   2  |   84.11   48 |   84.00   48 |   84.57   46 |   84.78   38  SEC
  48  Florida State           =  83.97    8   3   68.85( 277)    0   2  |    0   3  |   84.08   50 |   84.05   47 |   83.39   52 |   80.79   65  ACC
  49  Minnesota               =  83.85    7   4   78.08(  35)    0   2  |    2   3  |   84.09   49 |   83.96   49 |   82.62   57 |   81.26   63  BIG TEN
  50  Creighton               =  83.84    9   3   79.77(  21)    3   1  |    5   2  |   84.05   51 |   83.49   53 |   83.56   50 |   84.26   43  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
  51  Missouri                =  83.68    7   4   69.24( 263)    0   2  |    1   3  |   84.19   47 |   83.16   57 |   82.43   59 |   79.79   78  SEC
  52  Wake Forest             =  83.63    9   3   67.34( 321)    0   1  |    0   2  |   83.64   52 |   83.64   51 |   83.60   49 |   80.43   68  ACC
  53  Virginia Tech           =  83.56    9   3   70.78( 209)    0   1  |    1   3  |   83.60   54 |   83.80   50 |   82.99   54 |   81.78   57  ACC
  54  Pittsburgh              =  83.55   11   1   73.92( 107)    0   1  |    0   1  |   83.63   53 |   84.09   46 |   82.22   63 |   84.33   40  ACC
  55  Seton Hall              =  83.47   11   1   70.34( 231)    0   1  |    1   1  |   83.49   55 |   83.47   54 |   83.43   51 |   86.36   30  BIG EAST
  56  Kentucky                =  83.39    8   3   73.42( 126)    1   1  |    2   2  |   83.32   57 |   83.24   56 |   83.98   48 |   86.07   31  SEC
  57  Xavier                  =  83.23    9   3   69.58( 247)    1   1  |    1   3  |   83.37   56 |   83.47   55 |   82.18   64 |   80.21   72  BIG EAST
  58  New Mexico              =  83.04    8   2   70.91( 205)    1   0  |    2   0  |   83.14   58 |   83.14   58 |   82.43   60 |   83.84   47  MOUNTAIN WEST
  59  VCU                     =  83.03    9   2   69.31( 261)    0   0  |    0   0  |   83.01   59 |   83.04   59 |   83.14   53 |   83.50   52  A10
  60  Providence              =  82.82    8   4   73.22( 129)    0   3  |    0   3  |   82.86   60 |   82.72   60 |   82.79   56 |   80.66   67  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
  61  Villanova               =  82.56    8   3   74.27(  96)    1   1  |    1   1  |   82.49   64 |   82.55   62 |   82.88   55 |   84.71   39  BIG EAST
  62  High Point              =  82.53   12   0   67.09( 327)    0   0  |    1   0  |   82.59   63 |   82.54   63 |   82.29   61 |   84.30   42  BIG SOUTH
  63  Wichita State           =  82.53    8   2   73.93( 106)    0   0  |    0   1  |   82.66   61 |   82.49   64 |   82.04   65 |   82.43   55  AMERICAN
  64  Notre Dame              =  82.51   10   3   73.09( 135)    1   2  |    2   3  |   82.64   62 |   82.63   61 |   81.73   69 |   82.18   56  ACC
  65  Grand Canyon            =  82.28   10   1   69.96( 239)    0   0  |    1   1  |   82.40   65 |   82.25   67 |   81.79   67 |   84.23   44  MOUNTAIN WEST
  66  DePaul                  =  82.23    8   3   70.85( 207)    0   0  |    1   2  |   82.40   66 |   82.34   65 |   81.32   72 |   79.71   81  BIG EAST
  67  Murray State            =  82.11   11   1   67.15( 325)    0   0  |    0   1  |   82.21   68 |   82.31   66 |   81.31   73 |   80.41   69  MVC
  68  George Washington       =  82.04    9   2   64.89( 358)    0   0  |    0   0  |   82.26   67 |   81.75   71 |   81.63   70 |   78.46   88  A10
  69  Wisconsin               =  81.99    6   5   74.54(  86)    0   0  |    0   2  |   81.97   70 |   81.78   70 |   82.50   58 |   81.69   58  BIG TEN
  70  Nevada                  =  81.99    8   2   72.79( 144)    0   0  |    1   0  |   82.06   69 |   82.04   68 |   81.61   71 |   81.38   60  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
  71  Boise State             =  81.84    7   3   72.25( 162)    0   1  |    0   1  |   81.77   72 |   82.02   69 |   81.78   68 |   80.40   70  PAC-12
  72  UCF                     =  81.78    7   4   72.74( 146)    0   1  |    1   2  |   81.70   73 |   81.68   73 |   82.28   62 |   80.31   71  BIG 12
  73  South Florida           =  81.77    8   3   69.53( 252)    0   0  |    1   0  |   81.78   71 |   81.73   72 |   81.82   66 |   81.34   61  AMERICAN
  74  Mississippi State       =  81.35    8   4   71.94( 171)    0   0  |    0   1  |   81.54   74 |   81.47   74 |   80.29   79 |   77.49   94  SEC
  75  Syracuse                =  81.28    8   2   65.98( 343)    0   1  |    0   2  |   81.48   75 |   80.83   76 |   81.24   74 |   80.74   66  ACC
  76  Arizona State           =  80.96    8   3   69.83( 241)    0   0  |    0   1  |   80.96   77 |   81.03   75 |   80.81   76 |   80.12   73  BIG 12
  77  Wyoming                 =  80.85    8   3   70.70( 213)    0   0  |    0   1  |   81.06   76 |   80.72   79 |   80.17   81 |   78.22   89  MOUNTAIN WEST
  78  California              =  80.77    8   3   71.41( 188)    0   2  |    1   3  |   80.84   78 |   80.79   78 |   80.47   78 |   81.33   62  ACC
  79  Oregon                  =  80.67    5   5   77.37(  39)    0   3  |    0   4  |   80.84   79 |   80.80   77 |   79.76   83 |   77.23   97  BIG TEN
  80  Santa Clara             =  80.63    8   5   74.59(  85)    0   0  |    0   0  |   80.62   80 |   80.62   80 |   80.68   77 |   81.16   64  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
  81  Rutgers                 =  80.39    6   4   74.38(  92)    1   1  |    1   2  |   80.53   81 |   80.56   81 |   79.48   85 |   77.38   96  BIG TEN
  82  Oklahoma                =  80.13    7   4   69.35( 259)    0   0  |    2   0  |   79.93   85 |   80.08   84 |   81.10   75 |   79.72   80  SEC
  83  Oregon State            =  80.03   12   0   66.54( 334)    0   0  |    0   0  |   80.25   82 |   80.24   82 |   78.69   92 |   80.01   75  PAC-12
  84  Stanford                =  79.98    8   4   71.34( 193)    0   1  |    0   2  |   79.95   83 |   79.89   86 |   80.27   80 |   79.34   84  ACC
  85  Colorado                =  79.90    6   5   72.70( 148)    0   0  |    0   1  |   79.95   84 |   79.92   85 |   79.69   84 |   77.03   99  BIG 12
  86  Maryland                =  79.61    6   6   75.48(  67)    0   2  |    1   4  |   79.81   86 |   79.35   89 |   79.20   87 |   75.48  114  BIG TEN
  87  Butler                  =  79.57    6   5   72.24( 163)    0   1  |    0   2  |   79.62   88 |   79.85   87 |   78.87   91 |   77.39   95  BIG EAST
  88  Memphis                 =  79.38    7   4   80.33(  15)    1   1  |    2   2  |   79.67   87 |   79.39   88 |   78.12   95 |   79.80   77  AMERICAN
  89  Georgetown              =  79.11    8   3   67.64( 313)    0   2  |    0   3  |   79.15   89 |   79.15   90 |   78.91   89 |   79.78   79  BIG EAST
  90  Seattle U               =  79.05    8   3   67.67( 311)    0   0  |    0   0  |   78.63   95 |   80.09   83 |   78.91   90 |   75.44  115  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
  91  Clemson                 =  79.05    6   6   73.43( 125)    0   1  |    0   3  |   78.93   91 |   78.92   92 |   79.78   82 |   78.90   85  ACC
  92  Tulsa                   =  78.98    7   3   67.53( 316)    0   0  |    0   0  |   78.96   90 |   78.95   91 |   79.13   88 |   78.62   86  AMERICAN
  93  Washington              =  78.94    6   5   73.46( 123)    0   2  |    0   3  |   78.90   92 |   78.85   93 |   79.31   86 |   79.44   82  BIG TEN
  94  Texas State             =  78.58   12   1   67.90( 306)    0   1  |    0   1  |   78.80   93 |   78.73   94 |   77.37  100 |   77.67   93  PAC-12
  95  Davidson                =  78.58   10   2   68.37( 294)    0   0  |    0   0  |   78.67   94 |   78.52   95 |   78.30   93 |   77.77   92  A10
  96  South Carolina          =  78.32    9   2   67.96( 304)    0   0  |    1   1  |   78.42   96 |   78.36   96 |   77.77   99 |   79.93   76  SEC
  97  George Mason            =  78.06    9   2   63.05( 365)    0   0  |    0   0  |   78.11   98 |   78.10   98 |   77.79   98 |   76.99  101  A10
  98  Wright State            =  77.98    6   3   71.87( 175)    0   0  |    0   0  |   78.19   97 |   78.21   97 |   76.64  104 |   75.06  121  HORIZON
  99  Illinois State          =  77.95    5   5   71.93( 173)    0   0  |    0   2  |   77.90   99 |   78.02   99 |   78.08   96 |   75.13  119  MVC
 100  McNeese                 =  77.87    7   2   70.62( 218)    0   0  |    0   0  |   77.79  100 |   77.85  100 |   78.24   94 |   80.09   74  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 101  UC Santa Barbara        =  77.49    7   1   67.84( 309)    0   0  |    0   0  |   77.66  101 |   77.62  101 |   76.53  105 |   76.04  109  BIG WEST
 102  Akron                   =  77.44    4   3   69.21( 264)    0   0  |    0   0  |   77.38  102 |   77.35  102 |   77.89   97 |   76.28  107  MAC
 103  Boston College          =  77.27    9   3   68.28( 300)    0   0  |    0   2  |   77.37  103 |   77.34  103 |   76.72  103 |   76.52  104  ACC
 104  Colorado State          =  76.90    8   4   73.17( 131)    0   1  |    0   1  |   76.80  104 |   77.09  104 |   76.94  102 |   78.49   87  PAC-12
 105  Dayton                  =  76.70    6   6   70.72( 212)    0   0  |    0   2  |   76.54  106 |   76.73  105 |   77.33  101 |   75.02  123  A10
 106  Sam Houston             =  76.48    4   6   80.71(  13)    0   2  |    0   2  |   76.61  105 |   76.40  106 |   76.05  107 |   75.11  120  CUSA
 107  UNLV                    =  76.28    6   5   75.96(  63)    0   2  |    0   3  |   76.29  108 |   76.28  108 |   76.20  106 |   76.47  105  MOUNTAIN WEST
 108  St. Bonaventure         =  76.24    8   3   69.19( 265)    0   0  |    0   0  |   76.33  107 |   76.30  107 |   75.71  111 |   75.62  111  A10
 109  UC Irvine               =  76.03    5   3   71.36( 191)    0   0  |    0   0  |   76.01  110 |   76.10  109 |   76.01  108 |   75.34  117  BIG WEST
 110  Western Kentucky        =  75.93    5   4   75.22(  71)    0   1  |    0   1  |   76.07  109 |   75.98  110 |   75.23  116 |   74.40  128  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 111  Kansas State            =  75.70    5   6   76.89(  48)    0   3  |    1   3  |   75.75  111 |   75.50  114 |   75.87  110 |   76.30  106  BIG 12
 112  Miami (OH)              =  75.62    6   2   70.10( 236)    0   0  |    0   0  |   75.67  112 |   75.62  111 |   75.40  115 |   78.11   90  MAC
 113  UNC Wilmington          =  75.52    9   1   69.06( 270)    0   0  |    0   0  |   75.50  113 |   75.55  112 |   75.53  114 |   77.88   91  CAA
 114  Northwestern            =  75.37    5   6   74.31(  94)    0   2  |    0   2  |   75.19  115 |   75.52  113 |   75.90  109 |   76.62  103  BIG TEN
 115  Stephen F. Austin       =  75.28    6   3   70.74( 211)    0   0  |    0   1  |   75.25  114 |   75.21  115 |   75.54  113 |   76.84  102  SOUTHLAND
 116  Pacific                 =  74.89    6   5   70.67( 214)    0   0  |    0   0  |   74.82  118 |   74.86  117 |   75.21  117 |   73.84  139  WCC
 117  Saint Joseph's          =  74.87    7   2   68.67( 288)    0   0  |    0   0  |   74.85  117 |   74.84  118 |   75.01  118 |   77.07   98  A10
 118  Rhode Island            =  74.86    8   2   64.98( 356)    0   0  |    0   0  |   74.98  116 |   74.89  116 |   74.27  121 |   74.95  124  A10
 119  Belmont                 =  74.79    6   4   71.27( 198)    0   0  |    0   0  |   74.66  119 |   74.67  119 |   75.55  112 |   77.01  100  MVC
 120  Charlotte               =  74.50    9   2   68.69( 286)    0   0  |    0   0  |   74.59  120 |   74.59  121 |   73.96  128 |   76.16  108  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 121  Montana State           =  74.41    3   6   79.48(  24)    0   2  |    0   3  |   74.46  121 |   74.63  120 |   73.80  130 |   72.58  150  BIG SKY
 122  Washington State        =  74.24    4   8   76.02(  62)    0   1  |    0   1  |   74.25  123 |   74.23  123 |   74.23  122 |   71.71  161  PAC-12
 123  Penn State              =  74.23    7   4   68.91( 273)    0   2  |    0   2  |   74.40  122 |   74.36  122 |   73.27  137 |   75.42  116  BIG TEN
 124  Towson                  =  74.17    6   4   69.64( 244)    0   0  |    0   0  |   74.15  125 |   73.96  126 |   74.65  119 |   72.91  148  CAA
 125  San Diego               =  74.11    8   3   70.36( 228)    0   0  |    0   1  |   74.24  124 |   74.14  124 |   73.50  133 |   74.21  133  WCC
 126  Richmond                =  73.98    7   4   70.66( 215)    0   0  |    0   0  |   74.09  126 |   73.93  127 |   73.57  132 |   74.04  134  A10
 127  Utah Valley             =  73.97    5   4   71.35( 192)    0   0  |    0   0  |   73.91  127 |   74.06  125 |   74.02  126 |   75.51  113  BIG WEST
 128  Florida Atlantic        =  73.89    5   4   72.33( 159)    0   0  |    0   0  |   73.84  129 |   73.85  128 |   74.19  124 |   74.58  125  AMERICAN
 129  St. Thomas              =  73.89    7   7   68.73( 285)    0   0  |    0   1  |   73.89  128 |   73.69  131 |   74.21  123 |   71.17  172  SUMMIT
 130  Southern Illinois       =  73.80    5   5   68.69( 287)    0   0  |    0   0  |   73.74  131 |   73.73  130 |   74.17  125 |   71.37  164  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 131  Liberty                 =  73.73    4   4   73.56( 119)    0   0  |    0   0  |   73.70  132 |   73.68  132 |   73.96  127 |   73.90  137  CUSA
 132  App State               =  73.71    6   4   74.22(  98)    0   1  |    0   1  |   73.78  130 |   73.78  129 |   73.30  136 |   73.85  138  SUN BELT
 133  Hawai'i                 =  73.58    5   3   69.13( 267)    0   0  |    0   0  |   73.43  134 |   73.52  135 |   74.38  120 |   74.54  126  MOUNTAIN WEST
 134  North Texas             =  73.52    6   4   71.17( 201)    0   0  |    0   0  |   73.54  133 |   73.57  134 |   73.37  134 |   74.38  129  AMERICAN
 135  Siena                   =  73.49   10   3   69.57( 248)    0   1  |    0   1  |   73.37  136 |   73.63  133 |   73.75  131 |   75.65  110  METRO
 136  UIC                     =  73.47    7   3   66.21( 338)    0   0  |    0   1  |   73.41  135 |   73.37  136 |   73.87  129 |   75.17  118  MVC
 137  Furman                  =  73.21    8   2   67.63( 314)    0   0  |    0   0  |   73.28  137 |   73.28  138 |   72.81  142 |   74.03  135  SOCON
 138  Portland State          =  73.17    5   4   75.36(  68)    0   0  |    0   1  |   73.09  139 |   73.30  137 |   73.31  135 |   74.32  131  BIG SKY
 139  Valparaiso              =  73.02    5   4   70.59( 219)    0   0  |    1   0  |   73.05  140 |   72.98  139 |   72.99  140 |   73.09  147  MVC
 140  Kennesaw State          =  72.91    6   3   67.07( 328)    0   1  |    0   1  |   72.94  142 |   72.68  143 |   73.20  138 |   73.21  144  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 141  Cal State Fullerton     =  72.89    5   4   74.48(  89)    0   2  |    0   3  |   73.09  138 |   72.54  145 |   72.68  143 |   73.12  146  BIG WEST
 142  Central Arkansas        =  72.87    5   4   79.91(  20)    0   1  |    0   4  |   72.95  141 |   72.91  140 |   72.46  149 |   75.05  122  UAC
 143  Marshall                =  72.76    5   5   69.45( 256)    0   0  |    0   2  |   72.88  144 |   72.87  141 |   72.07  154 |   70.26  195  SUN BELT
 144  Tennessee Tech          =  72.62    7   3   73.07( 136)    0   1  |    0   2  |   72.89  143 |   72.72  142 |   71.28  169 |   70.85  178  SOCON
 145  Fordham                 =  72.59    9   2   65.51( 349)    0   1  |    0   1  |   72.62  146 |   72.65  144 |   72.37  150 |   75.53  112  A10
 146  James Madison           =  72.57    6   4   70.12( 235)    0   0  |    0   0  |   72.74  145 |   72.50  147 |   71.98  155 |   71.59  162  SUN BELT
 147  San Francisco           =  72.56    7   4   68.33( 295)    0   0  |    0   0  |   72.47  147 |   72.51  146 |   73.01  139 |   74.21  132  WCC
 148  Utah                    =  72.54    5   5   69.46( 255)    0   0  |    0   1  |   72.45  149 |   72.49  149 |   72.99  141 |   73.26  143  BIG 12
 149  Rice                    =  72.42    7   3   71.38( 190)    0   0  |    0   0  |   72.46  148 |   72.40  151 |   72.31  151 |   73.42  142  AMERICAN
 150  Arkansas State          =  72.39    8   3   67.34( 320)    0   1  |    0   1  |   72.30  151 |   72.49  148 |   72.60  146 |   74.35  130  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 151  Duquesne                =  72.35    7   4   64.90( 357)    0   0  |    0   0  |   72.32  150 |   72.32  152 |   72.57  147 |   72.37  153  A10
 152  Kent State              =  72.08    6   3   70.81( 208)    0   0  |    0   0  |   71.83  156 |   72.41  150 |   72.56  148 |   73.94  136  MAC
 153  Yale                    =  72.07    5   6   73.89( 110)    0   0  |    0   1  |   71.96  153 |   72.00  153 |   72.64  144 |   74.51  127  IVY
 154  Pennsylvania            =  72.02    6   4   69.50( 254)    0   1  |    0   1  |   71.97  152 |   71.99  154 |   72.28  152 |   73.21  145  IVY
 155  UT Martin               =  71.77    5   5   71.42( 187)    0   0  |    0   0  |   71.91  154 |   71.82  156 |   71.08  172 |   69.86  203  OVC
 156  Old Dominion            =  71.77    7   3   69.61( 246)    0   1  |    0   1  |   71.89  155 |   71.92  155 |   70.93  175 |   72.19  156  SUN BELT
 157  UT Rio Grande Valley    =  71.67    4   5   73.46( 122)    0   0  |    0   0  |   71.58  157 |   71.59  158 |   72.23  153 |   72.78  149  SOUTHLAND
 158  William & Mary          =  71.57    4   5   74.46(  90)    0   1  |    0   2  |   71.52  158 |   71.70  157 |   71.50  164 |   72.51  151  CAA
 159  Toledo                  =  71.51    5   6   72.90( 142)    0   1  |    0   1  |   71.47  159 |   71.57  159 |   71.55  163 |   72.45  152  MAC
 160  Northern Iowa           =  71.44    3   7   75.13(  74)    0   2  |    0   2  |   71.18  168 |   71.39  162 |   72.61  145 |   73.56  141  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 161  Tennessee State         =  71.43    3   4   76.72(  49)    0   0  |    0   2  |   71.39  161 |   71.36  163 |   71.70  161 |   70.49  189  OVC
 162  South Dakota State      =  71.40    6   4   68.75( 281)    0   0  |    0   0  |   71.45  160 |   71.44  161 |   71.14  170 |   71.31  165  SUMMIT
 163  Fresno State            =  71.38    7   4   67.52( 317)    0   0  |    0   0  |   71.29  165 |   71.31  165 |   71.92  156 |   73.83  140  PAC-12
 164  Georgia Tech            =  71.32    7   5   65.83( 345)    0   1  |    0   2  |   71.29  164 |   71.32  164 |   71.46  166 |   71.84  160  ACC
 165  UAB                     =  71.31    5   6   70.39( 227)    0   0  |    0   0  |   71.24  166 |   71.20  166 |   71.76  157 |   72.20  155  AMERICAN
 166  Cornell                 =  71.27    5   4   67.42( 319)    0   0  |    0   0  |   71.23  167 |   71.10  169 |   71.74  158 |   71.19  170  IVY
 167  Loyola Chicago          =  71.18    6   4   69.71( 242)    0   0  |    0   0  |   71.37  162 |   71.20  167 |   70.34  186 |   70.41  190  A10
 168  Loyola Marymount        =  71.15    5   7   69.97( 238)    0   0  |    0   0  |   71.14  169 |   71.11  168 |   71.30  167 |   70.34  193  WCC
 169  Columbia                =  71.14    7   4   65.85( 344)    0   1  |    0   1  |   71.35  163 |   70.76  178 |   70.94  174 |   71.28  166  IVY
 170  Campbell                =  71.13    5   7   74.37(  93)    0   1  |    0   2  |   71.05  171 |   71.09  170 |   71.56  162 |   70.73  182  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 171  Hofstra                 =  71.10    3   8   74.22(  99)    0   0  |    0   2  |   70.79  176 |   71.47  160 |   71.73  160 |   70.65  184  CAA
 172  Idaho                   =  71.07    2   7   73.20( 130)    0   0  |    0   0  |   70.95  172 |   71.00  173 |   71.74  159 |   68.63  222  BIG SKY
 173  Charleston              =  71.05    4   5   71.94( 172)    0   0  |    0   0  |   71.07  170 |   71.09  171 |   70.89  178 |   71.17  173  CAA
 174  Drake                   =  70.97    6   5   68.33( 296)    0   1  |    0   1  |   70.90  174 |   70.96  174 |   71.28  168 |   70.75  181  MVC
 175  Temple                  =  70.86    4   6   71.60( 182)    0   0  |    0   0  |   70.70  180 |   70.89  175 |   71.46  165 |   71.18  171  AMERICAN
 176  Bowling Green           =  70.84    5   4   67.12( 326)    0   0  |    0   1  |   70.70  179 |   71.03  172 |   71.08  171 |   71.41  163  MAC
 177  Texas A&M-Corpus Christ =  70.83    3   6   77.07(  46)    0   0  |    0   1  |   70.80  175 |   70.82  176 |   70.96  173 |   70.78  179  SOUTHLAND
 178  Louisiana Tech          =  70.77    6   4   70.19( 234)    0   0  |    0   1  |   70.72  178 |   70.79  177 |   70.92  176 |   72.36  154  SUN BELT
 179  Delaware                =  70.73    6   4   72.58( 151)    0   1  |    0   1  |   70.77  177 |   70.71  179 |   70.58  182 |   70.88  177  CUSA
 180  Lamar                   =  70.66    4   5   67.88( 307)    0   0  |    0   0  |   70.93  173 |   70.35  187 |   70.05  189 |   67.79  235  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 181  San José State          =  70.65    7   4   66.89( 331)    0   0  |    0   0  |   70.69  181 |   70.57  182 |   70.63  180 |   71.27  167  MOUNTAIN WEST
 182  Stony Brook             =  70.59    6   3   67.87( 308)    0   0  |    0   1  |   70.57  182 |   70.59  181 |   70.67  179 |   71.06  175  CAA
 183  Western Michigan        =  70.42    6   3   68.80( 278)    0   0  |    0   0  |   70.54  183 |   70.63  180 |   69.56  194 |   69.90  202  MAC
 184  UT Arlington            =  70.42    4   5   73.99( 105)    0   0  |    0   1  |   70.41  186 |   70.44  185 |   70.44  185 |   72.14  158  UAC
 185  Princeton               =  70.42    6   5   71.87( 174)    0   0  |    0   0  |   70.46  185 |   70.50  183 |   70.11  188 |   70.37  192  IVY
 186  Ohio                    =  70.42    5   3   69.55( 249)    0   0  |    0   1  |   70.48  184 |   70.47  184 |   70.04  190 |   70.77  180  MAC
 187  East Tennessee State    =  70.41    6   5   68.05( 302)    0   0  |    0   1  |   70.37  187 |   70.43  186 |   70.53  183 |   71.13  174  SOCON
 188  Cal State Northridge    =  70.35    4   5   71.33( 194)    0   0  |    0   0  |   70.31  188 |   70.30  188 |   70.58  181 |   70.63  185  BIG WEST
 189  New Mexico State        =  70.30    2   8   76.29(  55)    0   1  |    0   3  |   70.21  189 |   70.18  189 |   70.91  177 |   67.79  234  CUSA
 190  Middle Tennessee        =  70.11    5   5   72.66( 150)    0   2  |    0   2  |   70.05  190 |   70.03  191 |   70.51  184 |   72.15  157  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 191  UTEP                    =  69.94    6   3   66.67( 332)    0   0  |    0   0  |   70.01  191 |   70.05  190 |   69.44  197 |   69.62  207  MOUNTAIN WEST
 192  Massachusetts           =  69.93    5   5   69.36( 258)    0   0  |    0   0  |   69.97  192 |   69.99  192 |   69.64  192 |   69.77  206  MAC
 193  Buffalo                 =  69.87    3   5   72.74( 145)    0   0  |    0   0  |   69.79  193 |   69.83  193 |   70.29  187 |   69.09  218  MAC
 194  American University     =  69.68    6   6   72.95( 138)    0   0  |    0   1  |   69.76  194 |   69.55  194 |   69.57  193 |   69.43  212  PATRIOT
 195  Boston University       =  69.49    7   4   69.10( 269)    0   0  |    0   0  |   69.52  196 |   69.50  195 |   69.32  201 |   70.31  194  PATRIOT
 196  Pepperdine              =  69.47    6   4   67.59( 315)    0   0  |    0   0  |   69.56  195 |   69.49  196 |   69.06  204 |   68.43  225  WCC
 197  Mercer                  =  69.44    4   7   77.24(  41)    0   1  |    0   1  |   69.42  197 |   69.42  198 |   69.55  195 |   70.69  183  SOCON
 198  Florida International   =  69.27    5   4   68.60( 290)    0   0  |    0   0  |   69.25  200 |   69.27  199 |   69.36  200 |   70.59  187  CUSA
 199  Eastern Michigan        =  69.26    6   4   68.73( 284)    0   0  |    0   0  |   69.34  198 |   69.11  201 |   69.19  202 |   70.13  199  MAC
 200  Queens University       =  69.13    6   7   76.98(  47)    0   2  |    0   5  |   68.92  203 |   69.45  197 |   69.46  196 |   72.04  159  ATLANTIC SUN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 201  UC Davis                =  69.08    6   4   64.74( 360)    0   0  |    0   0  |   68.91  204 |   69.00  202 |   69.98  191 |   69.79  205  MOUNTAIN WEST
 202  Colgate                 =  69.08    4   6   74.97(  76)    0   1  |    0   1  |   69.32  199 |   68.56  210 |   69.03  205 |   69.29  213  PATRIOT
 203  Northern Illinois       =  69.01    7   4   72.21( 164)    0   0  |    0   1  |   69.25  201 |   68.99  203 |   68.00  225 |   69.11  217  HORIZON
 204  Eastern Washington      =  68.93    2   8   79.06(  26)    0   0  |    0   0  |   68.72  206 |   69.17  200 |   69.37  199 |   70.14  198  BIG SKY
 205  Samford                 =  68.93    4   4   72.54( 153)    0   0  |    0   0  |   68.92  202 |   68.92  204 |   68.95  208 |   70.39  191  SOCON
 206  Green Bay               =  68.85    4   6   73.16( 132)    0   0  |    0   2  |   68.81  205 |   68.92  205 |   68.90  211 |   68.75  221  HORIZON
 207  Denver                  =  68.63    3   9   73.67( 116)    0   1  |    0   1  |   68.69  207 |   68.57  209 |   68.49  215 |   65.94  271  WCC
 208  Tulane                  =  68.58    5   6   67.15( 324)    0   0  |    0   0  |   68.54  210 |   68.49  211 |   68.91  210 |   67.17  245  AMERICAN
 209  Elon                    =  68.57    4   6   73.99( 104)    0   0  |    0   1  |   68.68  208 |   68.60  207 |   68.02  224 |   68.54  223  CAA
 210  Troy                    =  68.56    4   6   71.18( 200)    0   0  |    0   2  |   68.48  211 |   68.47  212 |   69.07  203 |   70.05  201  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 211  South Alabama           =  68.52    6   5   68.75( 282)    0   0  |    0   1  |   68.40  212 |   68.69  206 |   68.68  213 |   70.58  188  SUN BELT
 212  Florida Gulf Coast      =  68.49    3   7   72.94( 139)    0   0  |    0   1  |   68.54  209 |   68.59  208 |   68.10  223 |   66.13  267  ATLANTIC SUN
 213  Merrimack               =  68.41    4   8   70.50( 223)    0   2  |    0   2  |   68.34  213 |   68.37  214 |   68.81  212 |   67.23  244  METRO
 214  UC San Diego            =  68.30    3   6   72.48( 154)    0   1  |    0   1  |   68.17  214 |   68.27  215 |   68.96  206 |   70.60  186  BIG WEST
 215  Utah Tech               =  68.29    3   6   76.68(  50)    0   1  |    0   1  |   68.16  216 |   68.25  216 |   68.96  207 |   69.57  208  BIG SKY
 216  Portland                =  68.19    4   6   71.95( 170)    0   0  |    0   0  |   68.16  215 |   68.20  217 |   68.27  219 |   69.85  204  WCC
 217  Tarleton State          =  68.13    4   4   71.78( 178)    0   0  |    0   1  |   68.02  218 |   68.19  218 |   68.44  216 |   70.21  196  UAC
 218  Montana                 =  68.10    3   6   77.16(  44)    0   1  |    0   1  |   67.89  225 |   68.46  213 |   68.34  218 |   70.10  200  BIG SKY
 219  Harvard                 =  68.07    1   8   72.38( 156)    0   1  |    0   1  |   68.00  221 |   67.93  225 |   68.63  214 |   66.17  265  IVY
 220  Austin Peay             =  68.03    1   7   75.83(  64)    0   0  |    0   0  |   68.01  219 |   68.04  220 |   68.11  222 |   67.40  240  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 221  Youngstown State        =  68.00    5   6   75.19(  73)    0   0  |    0   3  |   67.95  224 |   68.04  219 |   68.15  221 |   71.22  169  HORIZON
 222  Western Carolina        =  67.97    2   6   78.90(  27)    0   1  |    0   2  |   68.00  220 |   68.02  221 |   67.77  228 |   67.56  239  SOCON
 223  Northeastern            =  67.97    5   7   73.64( 118)    0   1  |    0   1  |   67.96  222 |   68.01  222 |   67.93  226 |   67.90  231  CAA
 224  Cal Poly                =  67.96    2   7   78.18(  33)    0   1  |    0   1  |   67.96  223 |   68.00  223 |   67.92  227 |   67.92  230  BIG WEST
 225  Bethune-Cookman         =  67.92    0   9   84.26(   7)    0   2  |    0   4  |   68.03  217 |   67.99  224 |   67.33  234 |   63.66  301  SWAC
 226  Radford                 =  67.80    3   7   74.84(  82)    0   0  |    0   1  |   67.86  226 |   67.89  226 |   67.39  233 |   67.01  249  BIG SOUTH
 227  Howard                  =  67.56    5   6   68.77( 279)    0   0  |    0   0  |   67.50  229 |   67.88  227 |   67.21  236 |   69.26  215  MEAC
 228  Drexel                  =  67.54    5   6   70.36( 229)    0   1  |    0   1  |   67.52  228 |   67.54  230 |   67.62  230 |   69.45  210  CAA
 229  Northern Colorado       =  67.50    3   6   73.85( 112)    0   1  |    0   1  |   67.21  234 |   67.38  233 |   68.94  209 |   70.88  176  BIG SKY
 230  Bradley                 =  67.48    2   7   69.69( 243)    0   0  |    0   0  |   67.34  233 |   67.32  234 |   68.37  217 |   68.33  228  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 231  Jacksonville State      =  67.44    5   6   69.55( 250)    0   1  |    0   1  |   67.37  231 |   67.44  231 |   67.70  229 |   69.22  216  CUSA
 232  California Baptist      =  67.43    5   6   69.13( 268)    0   0  |    0   0  |   66.89  242 |   67.64  228 |   69.40  198 |   71.26  168  BIG WEST
 233  Long Beach State        =  67.43    4   7   75.30(  70)    0   1  |    0   1  |   67.40  230 |   67.42  232 |   67.55  231 |   69.29  214  BIG WEST
 234  Chattanooga             =  67.39    4   4   68.18( 301)    0   0  |    0   1  |   67.54  227 |   67.58  229 |   66.40  256 |   65.94  272  SOCON
 235  North Dakota State      =  67.31    2  11   75.33(  69)    0   0  |    0   1  |   67.14  237 |   67.19  237 |   68.27  220 |   67.36  241  SUMMIT
 236  Houston Christian       =  67.28    5   3   65.04( 354)    0   0  |    0   0  |   67.34  232 |   67.29  235 |   67.00  242 |   66.82  252  SOUTHLAND
 237  Evansville              =  67.14    5   5   69.16( 266)    0   0  |    0   0  |   67.20  235 |   67.08  239 |   66.96  244 |   67.04  246  MVC
 238  La Salle                =  67.09    6   5   68.92( 272)    0   1  |    0   1  |   67.03  240 |   67.05  240 |   67.48  232 |   70.15  197  A10
 239  UMass Lowell            =  67.07    6   6   70.27( 233)    0   0  |    0   1  |   67.19  236 |   67.21  236 |   66.30  259 |   66.51  256  AM. EAST
 240  Oral Roberts            =  67.05    4   4   74.91(  78)    0   0  |    0   2  |   67.10  238 |   67.09  238 |   66.80  246 |   68.40  227  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 241  Monmouth                =  66.96    1  11   76.10(  58)    0   1  |    0   3  |   66.96  241 |   66.92  243 |   67.04  239 |   65.46  274  CAA
 242  Northern Arizona        =  66.93    2   6   78.10(  34)    0   1  |    0   1  |   67.04  239 |   66.96  242 |   66.40  257 |   65.00  282  BIG SKY
 243  Northwestern State      =  66.81    3   6   77.21(  43)    0   0  |    0   1  |   66.76  245 |   66.73  246 |   67.17  237 |   67.02  248  SOUTHLAND
 244  Charleston Southern     =  66.80    4   6   69.30( 262)    0   0  |    0   0  |   66.77  244 |   66.77  245 |   67.02  241 |   66.89  251  BIG SOUTH
 245  Lipscomb                =  66.80    3   8   74.65(  83)    0   1  |    0   4  |   66.77  243 |   66.72  247 |   67.05  238 |   67.34  242  ATLANTIC SUN
 246  Indiana State           =  66.74    3   7   68.88( 275)    0   0  |    0   0  |   66.66  247 |   66.64  248 |   67.27  235 |   65.95  270  MVC
 247  UC Riverside            =  66.74    2   6   73.83( 114)    0   0  |    0   0  |   66.75  246 |   66.80  244 |   66.58  250 |   66.29  264  BIG WEST
 248  Idaho State             =  66.60    2   7   76.26(  57)    0   1  |    0   1  |   66.43  250 |   66.99  241 |   66.58  251 |   66.47  257  BIG SKY
 249  Southern Miss           =  66.57    4   7   71.58( 183)    0   1  |    0   1  |   66.54  249 |   66.53  250 |   66.76  249 |   67.84  233  SUN BELT
 250  Georgia State           =  66.54    4   7   67.03( 329)    0   0  |    0   0  |   66.62  248 |   66.63  249 |   66.03  263 |   63.10  311  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 251  Abilene Christian       =  66.45    3   5   71.83( 177)    0   0  |    0   0  |   66.39  251 |   66.38  253 |   66.86  245 |   67.57  238  UAC
 252  Georgia Southern        =  66.40    4   8   69.40( 257)    0   0  |    0   0  |   66.32  253 |   66.39  252 |   66.78  248 |   66.40  261  SUN BELT
 253  Bellarmine              =  66.38    5   6   74.23(  97)    0   1  |    0   2  |   66.36  252 |   66.40  251 |   66.44  254 |   68.80  220  ATLANTIC SUN
 254  UNC Asheville           =  66.26    3   7   71.95( 169)    0   0  |    0   1  |   66.14  254 |   66.13  255 |   67.02  240 |   66.41  260  BIG SOUTH
 255  Presbyterian            =  66.14    3   7   73.47( 121)    0   0  |    0   2  |   66.07  255 |   66.06  258 |   66.57  252 |   66.08  268  BIG SOUTH
 256  Oakland                 =  66.13    1  11   84.47(   6)    0   3  |    0   5  |   65.92  259 |   66.17  254 |   66.99  243 |   68.05  229  HORIZON
 257  North Dakota            =  66.11    5   6   70.49( 224)    0   0  |    0   1  |   66.02  258 |   66.11  256 |   66.50  253 |   67.85  232  SUMMIT
 258  Dartmouth               =  66.09    3   5   67.46( 318)    0   0  |    0   0  |   66.03  257 |   66.05  259 |   66.44  255 |   64.97  283  IVY
 259  Vermont                 =  66.05    3  10   70.36( 230)    0   1  |    0   1  |   66.03  256 |   66.08  257 |   66.10  261 |   64.02  297  AM. EAST
 260  Iona                    =  65.99    6   7   66.53( 335)    0   1  |    0   1  |   65.92  260 |   65.93  260 |   66.39  258 |   66.51  255  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 261  North Carolina A&T      =  65.67    4   4   64.71( 361)    0   0  |    0   0  |   65.76  261 |   65.47  268 |   65.64  269 |   65.06  281  CAA
 262  Omaha                   =  65.65    3   7   75.07(  75)    0   3  |    0   3  |   65.44  267 |   65.90  261 |   66.06  262 |   66.58  254  SUMMIT
 263  Cal State Bakersfield   =  65.62    4   4   68.45( 291)    0   0  |    0   0  |   65.75  262 |   65.75  263 |   64.80  280 |   64.26  296  BIG WEST
 264  Wofford                 =  65.62    3   7   71.55( 184)    0   0  |    0   2  |   65.51  266 |   65.60  266 |   66.12  260 |   66.39  262  SOCON
 265  Longwood                =  65.59    5   5   68.38( 293)    0   0  |    0   0  |   65.59  264 |   65.61  265 |   65.60  270 |   67.28  243  BIG SOUTH
 266  Milwaukee               =  65.57    1  11   78.52(  31)    0   1  |    0   3  |   65.62  263 |   65.71  264 |   65.11  278 |   63.48  305  HORIZON
 267  Robert Morris           =  65.56    2   9   73.64( 117)    0   0  |    0   1  |   65.36  268 |   65.35  269 |   66.78  247 |   67.03  247  HORIZON
 268  East Carolina           =  65.52    4   7   66.59( 333)    0   0  |    0   0  |   65.57  265 |   65.57  267 |   65.25  277 |   64.79  284  AMERICAN
 269  Missouri State          =  65.51    2   5   69.34( 260)    0   0  |    0   0  |   65.29  269 |   65.81  262 |   65.92  265 |   67.63  237  CUSA
 270  Quinnipiac              =  65.23    3   7   67.92( 305)    0   1  |    0   1  |   65.10  271 |   65.20  272 |   65.89  266 |   65.25  279  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 271  Marist                  =  65.23    3   6   65.49( 350)    0   0  |    0   0  |   65.13  270 |   65.07  273 |   65.97  264 |   65.53  273  METRO
 272  Fairfield               =  65.12    7   4   64.62( 362)    0   0  |    0   0  |   64.88  273 |   65.29  271 |   65.88  267 |   68.85  219  METRO
 273  South Dakota            =  64.97    4   8   67.99( 303)    0   1  |    0   1  |   64.87  274 |   65.02  274 |   65.28  276 |   64.62  287  SUMMIT
 274  Lindenwood              =  64.94    2   7   72.34( 158)    0   1  |    0   2  |   64.96  272 |   64.55  281 |   65.58  272 |   64.43  291  OVC
 275  Winthrop                =  64.92    1  10   71.64( 181)    0   2  |    0   2  |   64.76  277 |   64.79  277 |   65.85  268 |   64.26  295  BIG SOUTH
 276  SIU Edwardsville        =  64.87    3   6   70.00( 237)    0   1  |    0   1  |   64.85  275 |   64.67  279 |   65.31  275 |   65.34  275  OVC
 277  IU Indianapolis         =  64.72    5   6   68.77( 280)    0   0  |    0   0  |   64.73  278 |   64.75  278 |   64.59  283 |   65.28  277  HORIZON
 278  Central Michigan        =  64.72    3   7   73.45( 124)    0   0  |    0   0  |   64.76  276 |   64.87  275 |   64.23  293 |   66.45  259  MAC
 279  Northern Kentucky       =  64.71    5   6   68.86( 276)    0   1  |    0   2  |   64.24  288 |   65.33  270 |   65.59  271 |   69.43  211  HORIZON
 280  Coastal Carolina        =  64.68    4   6   70.63( 216)    0   1  |    0   2  |   64.44  282 |   64.87  276 |   65.39  274 |   66.91  250  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 281  LSU New Orleans         =  64.58    1   8   72.68( 149)    0   2  |    0   3  |   64.42  283 |   64.42  283 |   65.56  273 |   64.69  286  SOUTHLAND
 282  Grambling               =  64.55    4   5   71.76( 179)    0   1  |    0   1  |   64.57  280 |   64.58  280 |   64.45  287 |   66.30  263  SWAC
 283  East Texas A&M          =  64.49    3   7   77.23(  42)    0   0  |    0   0  |   64.59  279 |   64.40  284 |   64.25  289 |   67.64  236  SOUTHLAND
 284  Sacramento State        =  64.49    0   7   74.91(  79)    0   0  |    0   0  |   64.48  281 |   64.46  282 |   64.56  284 |   62.85  312  BIG WEST
 285  Long Island University  =  64.41    2  10   74.89(  80)    0   0  |    0   0  |   64.36  286 |   64.34  285 |   64.75  281 |   65.99  269  NEC
 286  Ball State              =  64.39    2   6   72.13( 166)    0   0  |    0   2  |   64.37  284 |   64.31  286 |   64.60  282 |   63.88  299  MAC
 287  Jacksonville            =  64.27    1   8   78.69(  29)    0   1  |    0   3  |   64.21  289 |   64.27  288 |   64.53  285 |   62.05  320  ATLANTIC SUN
 288  Little Rock             =  64.27    3   7   70.41( 226)    0   0  |    0   0  |   64.25  287 |   64.29  287 |   64.30  288 |   63.32  310  UAC
 289  Lehigh                  =  64.11    4   5   66.36( 337)    0   0  |    0   1  |   64.36  285 |   63.46  296 |   64.24  291 |   64.59  289  PATRIOT
 290  Weber State             =  64.08    3   8   75.20(  72)    0   2  |    0   2  |   63.90  295 |   63.93  291 |   65.10  279 |   68.41  226  BIG SKY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 291  SE Louisiana            =  64.07    5   7   77.30(  40)    0   2  |    0   3  |   63.95  292 |   64.14  289 |   64.48  286 |   69.46  209  SOUTHLAND
 292  Louisiana               =  63.97    1   7   73.12( 134)    0   0  |    0   1  |   63.94  293 |   63.90  293 |   64.24  290 |   62.05  319  SUN BELT
 293  Eastern Kentucky        =  63.94    2   6   72.54( 152)    0   1  |    0   1  |   64.12  290 |   63.59  295 |   63.85  298 |   64.56  290  UAC
 294  UNC Greensboro          =  63.91    2   8   73.24( 128)    0   0  |    0   1  |   63.91  294 |   63.91  292 |   63.91  297 |   62.14  316  SOCON
 295  Kansas City             =  63.84    5   7   67.25( 322)    0   0  |    0   1  |   63.98  291 |   63.94  290 |   63.02  306 |   61.05  339  SUMMIT
 296  Lafayette               =  63.78    3   7   68.30( 298)    0   0  |    0   0  |   63.80  296 |   63.80  294 |   63.68  300 |   61.62  329  PATRIOT
 297  Southeast Missouri Stat =  63.49    2   8   73.86( 111)    0   0  |    0   1  |   63.46  297 |   63.38  297 |   63.81  299 |   64.59  288  OVC
 298  Wagner                  =  63.31    1   8   86.82(   3)    0   3  |    0   4  |   63.30  298 |   63.16  299 |   63.61  301 |   64.43  292  NEC
 299  Purdue Fort Wayne       =  63.23    4   6   67.69( 310)    0   0  |    0   0  |   63.17  299 |   63.31  298 |   63.34  303 |   66.15  266  HORIZON
 300  Incarnate Word          =  63.19    0  11   80.57(  14)    0   2  |    0   3  |   63.06  302 |   62.99  302 |   64.11  295 |   62.85  313  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 301  Nicholls                =  63.14    1   9   72.93( 140)    0   0  |    0   1  |   63.09  300 |   63.09  300 |   63.44  302 |   63.91  298  SOUTHLAND
 302  Prairie View A&M        =  63.03    0   8   83.88(   8)    0   1  |    0   4  |   63.08  301 |   63.04  301 |   62.84  310 |   61.51  330  SWAC
 303  Saint Peter's           =  62.94    2   7   68.66( 289)    0   0  |    0   0  |   62.74  304 |   62.70  304 |   64.23  292 |   63.71  300  METRO
 304  UMBC                    =  62.90    4   8   71.30( 196)    0   0  |    0   2  |   62.74  305 |   62.70  305 |   63.95  296 |   66.62  253  AM. EAST
 305  Brown                   =  62.88    3   8   65.61( 348)    0   0  |    0   0  |   62.83  303 |   62.84  303 |   63.22  305 |   61.70  325  IVY
 306  Southern Utah           =  62.73    0  10   76.03(  61)    0   1  |    0   1  |   62.64  306 |   62.68  307 |   63.22  304 |   61.40  332  BIG SKY
 307  Navy                    =  62.56    5   6   65.62( 347)    0   0  |    0   0  |   62.13  309 |   62.69  306 |   64.16  294 |   68.47  224  PATRIOT
 308  Sacred Heart            =  62.48    3   7   65.81( 346)    0   0  |    0   0  |   62.40  307 |   62.45  309 |   62.91  308 |   62.45  315  METRO
 309  Fairleigh Dickinson     =  62.30    5   4   71.69( 180)    0   1  |    0   1  |   62.07  310 |   62.66  308 |   62.61  311 |   66.46  258  NEC
 310  Stetson                 =  62.23    0   8   87.11(   2)    0   2  |    0   4  |   62.22  308 |   62.20  310 |   62.34  313 |   62.12  317  ATLANTIC SUN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 311  Morehead State          =  62.18    3   7   69.62( 245)    0   0  |    0   1  |   62.05  312 |   62.06  313 |   62.98  307 |   63.65  302  OVC
 312  North Florida           =  62.06    4   5   70.87( 206)    0   2  |    0   2  |   62.06  311 |   62.06  312 |   62.09  316 |   64.35  294  ATLANTIC SUN
 313  Alabama A&M             =  62.01    3   5   71.14( 202)    0   0  |    0   1  |   62.02  313 |   62.04  314 |   61.94  319 |   63.35  309  SWAC
 314  The Citadel             =  62.00    3   6   71.48( 185)    0   0  |    0   0  |   61.99  314 |   62.00  315 |   62.01  318 |   61.92  323  SOCON
 315  Hampton                 =  61.84    1   9   72.10( 167)    0   0  |    0   0  |   61.75  317 |   61.81  319 |   62.23  314 |   61.93  322  CAA
 316  Air Force               =  61.83    5   5   66.49( 336)    0   0  |    0   0  |   61.84  316 |   61.83  318 |   61.76  322 |   63.57  303  MOUNTAIN WEST
 317  Bryant                  =  61.82    3   8   72.38( 157)    0   0  |    0   0  |   61.89  315 |   61.93  316 |   61.29  326 |   61.63  328  AM. EAST
 318  Southern                =  61.60    0   8   88.93(   1)    0   3  |    0   6  |   61.49  319 |   61.59  321 |   62.08  317 |   63.47  306  SWAC
 319  Stonehill               =  61.60    3   6   74.13( 100)    0   1  |    0   1  |   61.44  320 |   61.66  320 |   62.16  315 |   63.56  304  NEC
 320  Cleveland State         =  61.51    3   5   71.19( 199)    0   0  |    0   0  |   61.16  325 |   62.17  311 |   61.82  321 |   64.39  293  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 321  Central Connecticut     =  61.51    4   6   69.51( 253)    0   0  |    0   0  |   61.25  323 |   61.90  317 |   61.93  320 |   65.32  276  NEC
 322  South Carolina Upstate  =  61.43    3   8   66.15( 341)    0   0  |    0   0  |   61.23  324 |   61.27  325 |   62.61  312 |   61.27  334  BIG SOUTH
 323  New Hampshire           =  61.39    5   7   68.31( 297)    0   0  |    0   1  |   61.54  318 |   61.33  324 |   60.83  329 |   62.52  314  AM. EAST
 324  North Alabama           =  61.33    2   6   76.07(  59)    0   1  |    0   1  |   61.44  321 |   61.42  323 |   60.67  330 |   61.96  321  UAC
 325  Le Moyne                =  61.30    2   9   71.09( 203)    0   1  |    0   2  |   61.26  322 |   61.18  326 |   61.74  323 |   61.07  337  NEC
 326  Bucknell                =  61.12    3   9   73.14( 133)    0   1  |    0   1  |   61.05  326 |   60.99  327 |   61.67  324 |   63.45  307  PATRIOT
 327  Mercyhurst              =  61.06    4   7   72.87( 143)    0   1  |    0   2  |   61.04  327 |   60.95  328 |   61.37  325 |   65.26  278  NEC
 328  Detroit Mercy           =  61.06    1   8   73.84( 113)    0   1  |    0   2  |   60.45  332 |   61.48  322 |   62.86  309 |   65.21  280  HORIZON
 329  West Florida            =  60.86    1   8   70.45( 225)    0   0  |    0   1  |   60.90  328 |   60.90  329 |   60.60  331 |   58.66  348  ATLANTIC SUN
 330  Chicago State           =  60.79    4   9   76.04(  60)    0   1  |    0   2  |   60.90  329 |   60.36  331 |   61.09  327 |   64.79  285  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 331  VMI                     =  60.45    4   5   64.46( 364)    0   0  |    0   1  |   60.60  331 |   60.48  330 |   59.76  339 |   58.61  350  SOCON
 332  UTSA                    =  60.34    4   7   67.66( 312)    0   0  |    0   1  |   60.77  330 |   59.57  340 |   59.95  337 |   62.08  318  AMERICAN
 333  New Haven               =  60.28    3   6   66.99( 330)    0   0  |    0   0  |   60.30  334 |   60.18  333 |   60.37  334 |   61.66  327  NEC
 334  Army                    =  60.28    4   7   64.81( 359)    0   1  |    0   1  |   60.31  333 |   60.08  334 |   60.52  333 |   61.05  338  PATRIOT
 335  Manhattan               =  60.27    4   7   64.99( 355)    0   1  |    0   1  |   60.22  336 |   59.99  335 |   61.01  328 |   61.37  333  METRO
 336  Binghamton              =  60.15    5   5   66.10( 342)    0   0  |    0   0  |   60.23  335 |   60.23  332 |   59.68  340 |   61.45  331  AM. EAST
 337  Southern Indiana        =  59.94    1   8   69.89( 240)    0   1  |    0   1  |   59.93  337 |   59.94  336 |   60.00  336 |   58.21  351  OVC
 338  West Georgia            =  59.93    1   7   72.92( 141)    0   1  |    0   1  |   59.80  338 |   59.92  337 |   60.54  332 |   61.24  335  UAC
 339  Maine                   =  59.61    4   9   68.74( 283)    0   0  |    0   0  |   59.66  339 |   59.66  339 |   59.26  345 |   61.20  336  AM. EAST
 340  Alabama State           =  59.54    1   7   83.79(  10)    0   2  |    0   3  |   59.56  340 |   59.51  341 |   59.47  342 |   63.36  308  SWAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 341  Mount St. Mary's        =  59.42    3   8   66.15( 340)    0   0  |    0   1  |   59.05  342 |   59.85  338 |   60.19  335 |   61.85  324  METRO
 342  Texas Southern          =  59.25    0   9   79.48(  23)    0   0  |    0   2  |   59.17  341 |   59.21  342 |   59.63  341 |   58.63  349  SWAC
 343  Niagara                 =  58.88    4   6   64.60( 363)    0   2  |    0   2  |   58.78  343 |   58.84  343 |   59.40  343 |   60.60  340  METRO
 344  Loyola Maryland         =  58.78    2   7   68.90( 274)    0   1  |    0   1  |   58.55  347 |   58.77  345 |   59.77  338 |   60.48  341  PATRIOT
 345  Delaware State          =  58.71    3   8   66.18( 339)    0   1  |    0   1  |   58.75  344 |   58.76  346 |   58.47  347 |   57.09  356  MEAC
 346  Norfolk State           =  58.60    1  10   73.90( 109)    0   0  |    0   1  |   58.35  349 |   58.79  344 |   59.33  344 |   59.72  343  MEAC
 347  South Carolina State    =  58.55    3   7   68.29( 299)    0   0  |    0   0  |   58.58  346 |   58.57  347 |   58.38  349 |   59.18  346  MEAC
 348  Eastern Illinois        =  58.43    1  10   77.93(  37)    0   2  |    0   4  |   58.31  350 |   58.35  349 |   59.09  346 |   59.29  345  OVC
 349  Jackson State           =  58.42    2   8   83.88(   9)    0   2  |    0   4  |   58.51  348 |   58.46  348 |   57.99  351 |   61.67  326  SWAC
 350  UL Monroe               =  58.42    0  11   79.92(  19)    0   1  |    0   4  |   58.60  345 |   58.16  351 |   58.14  350 |   55.21  360  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 351  North Carolina Central  =  58.14    0  11   77.13(  45)    0   1  |    0   2  |   58.18  351 |   58.20  350 |   57.89  352 |   54.83  361  MEAC
 352  Western Illinois        =  57.54    1  11   70.63( 217)    0   0  |    0   3  |   57.59  352 |   57.54  352 |   57.34  355 |   53.43  364  OVC
 353  NJIT                    =  57.52    3  11   70.54( 222)    0   0  |    0   0  |   57.33  354 |   57.42  353 |   58.47  348 |   60.41  342  AM. EAST
 354  UAlbany                 =  57.41    3   9   65.45( 351)    0   0  |    0   0  |   57.38  353 |   57.33  354 |   57.69  354 |   59.54  344  AM. EAST
 355  Coppin State            =  56.83    1  10   79.35(  25)    0   1  |    0   1  |   56.91  355 |   56.95  355 |   56.24  357 |   54.74  362  MEAC
 356  Holy Cross              =  56.65    1   9   67.24( 323)    0   0  |    0   0  |   56.44  356 |   56.53  356 |   57.77  353 |   57.74  353  PATRIOT
 357  Gardner-Webb            =  56.36    1   9   73.81( 115)    0   2  |    0   2  |   56.36  358 |   56.40  358 |   56.29  356 |   54.09  363  BIG SOUTH
 358  Mississippi Valley Stat =  56.31    0  10   86.63(   4)    0   2  |    0   3  |   56.43  357 |   56.51  357 |   55.42  360 |   50.64  365  SWAC
 359  Maryland Eastern Shore  =  55.31    0  12   76.50(  52)    0   0  |    0   0  |   55.26  359 |   55.71  359 |   54.77  361 |   55.96  358  MEAC
 360  Rider                   =  54.97    2  10   71.42( 186)    0   2  |    0   2  |   54.81  360 |   54.86  360 |   55.81  359 |   57.59  354  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 15
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.95]       [  3.99]       [  4.21]       [  3.40]
 361  Canisius                =  54.79    3   8   65.12( 353)    0   0  |    0   0  |   54.57  361 |   54.75  361 |   55.81  358 |   58.17  352  METRO
 362  Morgan State            =  54.41    2   8   65.26( 352)    0   0  |    0   0  |   54.32  362 |   54.58  362 |   54.51  362 |   56.93  357  MEAC
 363  Florida A&M             =  52.78    0  11   73.92( 108)    0   0  |    0   2  |   52.55  363 |   52.46  363 |   54.36  363 |   57.22  355  SWAC
 364  Alcorn State            =  51.70    0  11   80.16(  16)    0   1  |    0   2  |   51.32  364 |   52.13  364 |   52.52  364 |   55.72  359  SWAC
 365  Arkansas-Pine Bluff     =  47.01    0  12   84.79(   5)    0   2  |    0   6  |   46.37  365 |   47.68  365 |   48.49  365 |   58.73  347  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         86.67     16   Vanderbilt
   2  BIG 12                      86.58     16   Houston
   3  BIG TEN                     85.42     18   Illinois
   4  BIG EAST                    84.46     11   UConn
   5  ACC                         83.75     18   Duke
   6  PAC-12                      81.60      9   Utah State
   7  A10                         76.18     14   Saint Louis
   8  MOUNTAIN WEST               74.95     10   New Mexico
   9  WCC                         74.44     10   Saint Mary's
  10  AMERICAN                    73.35     13   Wichita State
  11  MVC                         72.63     11   Murray State
  12  CUSA                        71.24     10   Sam Houston
  13  MAC                         70.54     12   Akron
  14  BIG WEST                    69.89     12   UC Santa Barbara
  15  CAA                         69.51     13   UNC Wilmington
  16  IVY                         69.24      8   Yale
  17  SUN BELT                    68.40     14   App State
  18  BIG SKY                     68.35     11   Montana State
  19  SOUTHLAND                   68.32     12   McNeese
  20  SUMMIT                      67.53      8   St. Thomas
  21  SOCON                       67.45     11   Furman
  22  BIG SOUTH                   66.43      9   High Point
  23  HORIZON                     66.36     12   Wright State
  24  UAC                         66.15      9   Central Arkansas
  25  ATLANTIC SUN                65.03      8   Queens University
  26  OVC                         63.84      9   UT Martin
  27  PATRIOT                     63.55     10   American University
  28  METRO                       62.86     13   Siena
  29  NEC                         61.84      9   Long Island University
  30  AM. EAST                    61.55      9   UMass Lowell
  31  SWAC                        58.68     12   Bethune-Cookman
  32  MEAC                        58.51      8   Howard
```
