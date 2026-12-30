# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- [OLRE, Brady West's NCAA tournament rating (expected tournament wins), revived](docs/OLRE.md)
- [Injury adjustment: a team's rating without a player, from the player ratings](docs/INJURY.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-29. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 29 Tuesday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.82 = 8.8 points. The chance of winning is about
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
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
   1  Illinois                = 103.72   12   1   76.07(  56)    2   1  |    3   1  |  104.30    1 |  103.74    1 |  101.20    1 |   95.23    3  BIG TEN
   2  Houston                 =  96.70   13   1   76.90(  39)    2   1  |    3   1  |   96.93    2 |   96.89    2 |   95.38    3 |   95.33    2  BIG 12
   3  Duke                    =  95.85   11   2   76.51(  47)    3   2  |    4   2  |   96.02    3 |   95.50    3 |   95.73    2 |   95.67    1  ACC
   4  Arizona                 =  94.87   12   2   78.38(  26)    2   2  |    4   2  |   94.94    4 |   94.79    5 |   94.73    4 |   94.86    4  BIG 12
   5  Vanderbilt              =  94.61   14   0   66.94( 331)    0   0  |    1   0  |   94.86    5 |   94.89    4 |   93.07    5 |   93.14    7  SEC
   6  Utah State              =  94.35   12   2   72.32( 161)    1   0  |    3   0  |   94.59    6 |   94.50    6 |   93.06    6 |   87.97   21  PAC-12
   7  Kansas                  =  93.64   12   2   76.91(  37)    0   2  |    2   2  |   93.92    8 |   93.70    7 |   92.33   11 |   90.78   12  BIG 12
   8  UCLA                    =  93.55   13   1   73.01( 133)    2   0  |    3   1  |   93.93    7 |   93.41    8 |   92.15   12 |   90.09   13  BIG TEN
   9  Miami                   =  93.45   12   3   69.94( 237)    1   2  |    4   3  |   93.74    9 |   93.31    9 |   92.51   10 |   87.61   24  ACC
  10  Florida                 =  92.70   12   2   75.73(  61)    1   2  |    3   2  |   92.71   11 |   92.68   10 |   92.69    9 |   94.13    5  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
  11  Michigan State          =  92.53   13   1   73.60( 107)    2   0  |    4   1  |   92.47   14 |   92.50   12 |   92.83    8 |   93.37    6  BIG TEN
  12  Texas                   =  92.46   14   0   67.56( 326)    1   0  |    4   0  |   92.80   10 |   92.34   13 |   91.25   15 |   91.55    8  SEC
  13  Nebraska                =  92.45   12   1   71.60( 182)    0   0  |    1   1  |   92.53   13 |   92.57   11 |   91.93   13 |   89.67   16  BIG TEN
  14  St. John's              =  92.31   12   2   76.82(  41)    2   0  |    3   2  |   92.54   12 |   92.23   14 |   91.46   14 |   91.48    9  BIG EAST
  15  Iowa State              =  92.14   11   3   69.14( 272)    0   1  |    3   2  |   92.01   16 |   92.02   16 |   92.92    7 |   89.32   17  BIG 12
  16  UConn                   =  92.09    9   4   78.41(  25)    2   4  |    3   4  |   92.26   15 |   92.22   15 |   91.12   18 |   89.71   15  BIG EAST
  17  Virginia                =  91.83   13   1   74.05(  97)    1   0  |    3   0  |   91.96   17 |   91.86   17 |   91.18   17 |   91.02   10  ACC
  18  BYU                     =  91.71   11   3   74.39(  90)    0   2  |    1   3  |   91.80   18 |   91.80   18 |   91.18   16 |   86.36   33  BIG 12
  19  Gonzaga                 =  91.06    6   5   82.35(   9)    0   3  |    2   5  |   91.28   19 |   90.86   20 |   90.52   20 |   86.56   31  PAC-12
  20  Texas Tech              =  90.92   10   3   71.92( 171)    1   1  |    2   3  |   91.14   20 |   91.06   19 |   89.70   21 |   87.96   22  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
  21  Ole Miss                =  90.54   13   1   69.17( 270)    1   1  |    2   1  |   90.75   21 |   90.77   21 |   89.22   23 |   86.80   30  SEC
  22  Indiana                 =  90.43   14   0   72.45( 158)    0   0  |    3   0  |   90.66   22 |   90.32   22 |   89.69   22 |   90.97   11  BIG TEN
  23  LSU                     =  90.01   14   0   71.52( 187)    2   0  |    3   0  |   90.32   23 |   90.07   23 |   88.58   26 |   90.06   14  SEC
  24  Michigan                =  89.77    8   5   78.29(  27)    0   2  |    2   3  |   89.40   28 |   90.05   24 |   90.81   19 |   89.23   18  BIG TEN
  25  Texas A&M               =  89.57   13   1   67.11( 329)    0   0  |    3   0  |   89.92   24 |   89.26   25 |   88.65   25 |   87.72   23  SEC
  26  West Virginia           =  89.28   12   2   72.63( 147)    0   2  |    1   2  |   89.64   26 |   89.17   27 |   87.97   29 |   86.81   29  BIG 12
  27  USC                     =  89.27   13   1   74.01( 100)    1   1  |    1   1  |   89.73   25 |   89.20   26 |   87.39   33 |   86.91   27  BIG TEN
  28  Marquette               =  89.03   10   4   74.18(  95)    0   3  |    0   3  |   89.50   27 |   88.71   30 |   87.60   31 |   81.42   65  BIG EAST
  29  Baylor                  =  88.90    9   3   72.85( 140)    0   2  |    1   3  |   89.10   29 |   88.80   29 |   88.19   28 |   84.35   45  BIG 12
  30  Auburn                  =  88.90   10   4   70.51( 220)    0   1  |    0   2  |   88.99   30 |   88.87   28 |   88.55   27 |   82.90   51  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
  31  Alabama                 =  88.34    9   5   81.32(  14)    1   3  |    1   5  |   88.37   32 |   88.50   31 |   87.91   30 |   87.53   25  SEC
  32  Oklahoma State          =  88.27   11   3   72.93( 135)    0   1  |    2   2  |   88.68   31 |   88.11   32 |   86.82   36 |   82.73   54  BIG 12
  33  San Diego State         =  87.90   10   3   76.54(  45)    1   3  |    1   3  |   88.04   33 |   87.95   33 |   87.26   34 |   84.57   42  PAC-12
  34  Purdue                  =  87.43    8   6   77.28(  36)    0   2  |    1   3  |   87.23   34 |   87.14   34 |   88.86   24 |   83.71   49  BIG TEN
  35  Arkansas                =  87.05   10   4   70.61( 217)    0   4  |    0   4  |   86.95   35 |   87.10   35 |   87.42   32 |   86.84   28  SEC
  36  Tennessee               =  86.93   11   3   73.64( 106)    2   0  |    2   3  |   86.89   38 |   87.02   36 |   86.95   35 |   88.10   20  SEC
  37  Cincinnati              =  86.86   13   1   70.04( 233)    0   0  |    1   1  |   86.94   37 |   86.93   37 |   86.41   38 |   86.34   34  BIG 12
  38  Louisville              =  86.78    9   4   79.42(  22)    2   2  |    4   2  |   86.94   36 |   86.52   39 |   86.57   37 |   88.38   19  ACC
  39  Iowa                    =  86.73   10   4   73.18( 121)    0   2  |    2   3  |   86.83   39 |   86.80   38 |   86.20   39 |   85.37   37  BIG TEN
  40  TCU                     =  86.33   12   2   69.35( 265)    1   1  |    2   2  |   86.59   40 |   86.33   40 |   85.21   42 |   86.05   35  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
  41  Murray State            =  85.81   14   1   68.44( 297)    0   0  |    0   1  |   85.85   41 |   85.92   41 |   85.45   40 |   82.29   59  MVC
  42  NC State                =  85.73   10   5   72.90( 137)    0   2  |    2   2  |   85.78   42 |   85.78   42 |   85.43   41 |   82.61   56  ACC
  43  Ohio State              =  85.08    8   6   75.08(  74)    1   4  |    1   4  |   85.17   44 |   85.10   44 |   84.65   46 |   82.23   60  BIG TEN
  44  Minnesota               =  85.01   10   4   71.48( 190)    0   2  |    2   3  |   85.24   43 |   85.13   43 |   83.81   50 |   81.76   62  BIG TEN
  45  Syracuse                =  84.83   11   3   66.65( 340)    0   2  |    0   2  |   84.94   45 |   84.62   45 |   84.79   45 |   81.39   66  ACC
  46  SMU                     =  84.64   12   2   69.62( 251)    0   2  |    1   2  |   84.75   46 |   84.26   49 |   84.84   44 |   86.01   36  ACC
  47  Saint Mary's            =  84.41   11   4   74.52(  86)    1   1  |    1   2  |   84.67   47 |   84.35   48 |   83.40   55 |   84.75   40  WCC
  48  Creighton               =  84.28   10   4   80.60(  16)    3   1  |    5   2  |   84.53   48 |   84.11   51 |   83.55   52 |   84.52   43  BIG EAST
  49  Georgia                 =  84.25   11   3   67.90( 314)    0   1  |    0   2  |   84.18   52 |   84.06   52 |   84.91   43 |   84.60   41  SEC
  50  Grand Canyon            =  84.14   11   2   71.51( 188)    0   1  |    0   2  |   84.26   50 |   84.12   50 |   83.67   51 |   84.35   44  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
  51  Kentucky                =  84.08   11   3   71.69( 176)    1   2  |    2   2  |   84.21   51 |   83.50   56 |   84.60   48 |   87.09   26  SEC
  52  Saint Louis             =  83.96    9   4   70.18( 231)    0   0  |    0   2  |   84.29   49 |   83.16   61 |   84.01   49 |   82.76   53  A10
  53  North Carolina          =  83.91    9   4   75.16(  72)    0   0  |    1   3  |   83.80   54 |   84.44   47 |   83.40   54 |   83.97   48  ACC
  54  Pittsburgh              =  83.83   13   1   71.37( 193)    0   0  |    0   1  |   83.94   53 |   84.45   46 |   82.19   64 |   84.86   38  ACC
  55  Wisconsin               =  83.80    8   5   75.02(  75)    0   0  |    1   3  |   83.68   56 |   83.62   55 |   84.65   47 |   82.67   55  BIG TEN
  56  Seton Hall              =  83.66   12   2   73.42( 113)    0   1  |    1   2  |   83.72   55 |   83.65   53 |   83.44   53 |   86.55   32  BIG EAST
  57  Virginia Tech           =  83.47   11   3   70.67( 213)    0   1  |    1   3  |   83.59   57 |   83.63   54 |   82.64   58 |   82.90   50  ACC
  58  Wake Forest             =  83.28   10   4   68.62( 294)    0   2  |    0   3  |   83.35   61 |   83.32   60 |   82.93   56 |   80.18   73  ACC
  59  Florida State           =  83.26   11   4   69.74( 245)    0   3  |    1   4  |   83.39   58 |   83.37   59 |   82.51   61 |   81.54   64  ACC
  60  New Mexico              =  83.21   10   3   74.31(  93)    1   0  |    2   0  |   83.30   62 |   83.38   58 |   82.53   60 |   84.04   47  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
  61  Xavier                  =  83.14   10   4   73.38( 114)    1   1  |    2   4  |   83.38   60 |   83.38   57 |   81.68   68 |   81.18   67  BIG EAST
  62  George Washington       =  82.98   11   2   66.74( 337)    1   0  |    1   0  |   83.23   63 |   82.62   65 |   82.56   59 |   80.61   72  A10
  63  Missouri                =  82.88    8   6   72.74( 142)    0   4  |    1   4  |   83.38   59 |   82.57   67 |   81.31   75 |   79.50   78  SEC
  64  Villanova               =  82.63   10   4   75.17(  71)    1   1  |    1   2  |   82.58   67 |   82.64   63 |   82.83   57 |   84.81   39  BIG EAST
  65  VCU                     =  82.61   10   3   68.90( 284)    0   0  |    0   0  |   82.63   66 |   82.63   64 |   82.44   62 |   82.16   61  A10
  66  Mississippi State       =  82.60   10   4   73.18( 120)    0   0  |    0   1  |   82.84   64 |   82.72   62 |   81.32   74 |   79.10   84  SEC
  67  DePaul                  =  82.49    9   4   70.42( 222)    0   1  |    1   2  |   82.67   65 |   82.60   66 |   81.48   70 |   79.64   76  BIG EAST
  68  Nevada                  =  82.44   11   2   72.51( 152)    0   0  |    1   0  |   82.51   68 |   82.51   68 |   82.04   65 |   82.79   52  MOUNTAIN WEST
  69  Rutgers                 =  82.26    9   4   67.79( 321)    1   2  |    1   2  |   82.44   70 |   82.20   70 |   81.59   69 |   77.91   93  BIG TEN
  70  Notre Dame              =  82.24   11   3   71.66( 178)    0   2  |    2   3  |   82.46   69 |   82.42   69 |   80.97   77 |   82.41   58  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
  71  Arizona State           =  82.09   11   3   69.70( 248)    0   1  |    0   1  |   82.11   71 |   82.13   71 |   81.92   67 |   81.03   68  BIG 12
  72  Providence              =  81.87    8   6   76.39(  49)    0   3  |    0   4  |   82.03   72 |   81.73   76 |   81.43   73 |   79.25   82  BIG EAST
  73  Santa Clara             =  81.82   10   5   75.61(  64)    0   0  |    0   2  |   81.75   76 |   81.77   74 |   82.23   63 |   82.43   57  WCC
  74  Boise State             =  81.79    9   5   73.04( 131)    0   1  |    0   1  |   81.81   75 |   81.93   73 |   81.46   72 |   79.32   80  PAC-12
  75  California              =  81.75   10   3   68.72( 290)    0   2  |    1   3  |   81.81   74 |   81.76   75 |   81.48   71 |   81.61   63  ACC
  76  Wichita State           =  81.71    9   3   71.84( 172)    0   0  |    0   1  |   81.93   73 |   81.70   77 |   80.75   80 |   80.84   69  AMERICAN
  77  UCF                     =  81.61    8   6   72.49( 153)    0   2  |    1   2  |   81.53   77 |   81.57   78 |   82.00   66 |   78.15   90  BIG 12
  78  Colorado                =  81.26    8   6   72.55( 150)    0   0  |    0   3  |   81.40   78 |   80.95   81 |   81.20   76 |   76.86  103  BIG 12
  79  Seattle U               =  81.08   10   4   69.48( 260)    0   1  |    0   1  |   80.67   81 |   82.08   72 |   80.93   79 |   76.39  106  WCC
  80  Memphis                 =  80.80    8   5   80.35(  17)    1   2  |    2   4  |   81.09   79 |   80.91   82 |   79.39   88 |   79.94   74  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
  81  Butler                  =  80.71    8   6   72.10( 166)    0   1  |    0   2  |   80.72   80 |   81.04   79 |   80.05   84 |   76.87  101  BIG EAST
  82  Tulsa                   =  80.60    8   4   70.36( 224)    0   1  |    0   1  |   80.58   84 |   80.47   85 |   80.95   78 |   78.87   85  AMERICAN
  83  High Point              =  80.60   13   1   67.06( 330)    0   1  |    0   1  |   80.63   82 |   80.97   80 |   79.77   87 |   84.32   46  BIG SOUTH
  84  Oregon                  =  80.43    7   5   74.34(  92)    0   3  |    0   4  |   80.63   83 |   80.61   83 |   79.23   90 |   77.79   96  BIG TEN
  85  South Carolina          =  80.42   12   2   66.73( 338)    0   0  |    1   1  |   80.52   85 |   80.43   86 |   80.00   85 |   80.83   70  SEC
  86  Oregon State            =  80.17   13   2   67.83( 317)    0   0  |    0   0  |   80.43   86 |   80.51   84 |   78.42   96 |   79.51   77  PAC-12
  87  South Florida           =  80.14    9   5   71.44( 191)    0   0  |    0   1  |   80.18   87 |   80.12   87 |   79.96   86 |   79.45   79  AMERICAN
  88  Stanford                =  79.94   10   4   71.18( 197)    0   1  |    0   1  |   79.94   89 |   79.78   89 |   80.19   82 |   79.82   75  ACC
  89  Wyoming                 =  79.92    9   4   70.91( 208)    0   0  |    0   0  |   80.15   88 |   79.83   88 |   79.11   92 |   77.58   99  MOUNTAIN WEST
  90  Oklahoma                =  79.59    9   5   68.57( 295)    0   0  |    2   2  |   79.43   92 |   79.62   90 |   80.20   81 |   79.28   81  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
  91  Washington              =  79.52    7   6   74.21(  94)    0   2  |    0   4  |   79.44   91 |   79.37   91 |   80.09   83 |   78.59   87  BIG TEN
  92  Maryland                =  79.34    7   7   74.84(  77)    0   2  |    1   4  |   79.59   90 |   79.20   92 |   78.50   95 |   75.23  118  BIG TEN
  93  Davidson                =  79.16   12   2   68.37( 299)    0   0  |    0   0  |   79.26   93 |   79.14   93 |   78.75   93 |   78.58   88  A10
  94  UC Irvine               =  78.84    8   3   72.14( 165)    0   0  |    0   0  |   78.94   95 |   78.32   96 |   79.38   89 |   77.85   94  BIG WEST
  95  Texas State             =  78.83   13   2   66.65( 339)    0   1  |    0   1  |   79.15   94 |   78.93   94 |   77.28  102 |   76.91  100  PAC-12
  96  Clemson                 =  78.42    7   8   75.30(  66)    0   2  |    0   5  |   78.30   97 |   78.31   97 |   79.12   91 |   77.82   95  ACC
  97  Georgetown              =  78.36    9   5   69.59( 254)    0   3  |    0   3  |   78.42   96 |   78.42   95 |   77.94   99 |   78.76   86  BIG EAST
  98  Illinois State          =  78.11    7   6   73.03( 132)    0   0  |    0   3  |   78.02   98 |   78.17   98 |   78.40   97 |   75.72  113  MVC
  99  Akron                   =  77.89    6   3   69.21( 268)    0   0  |    0   0  |   77.79  100 |   77.80   99 |   78.51   94 |   76.85  104  MAC
 100  George Mason            =  77.72   11   2   63.13( 365)    0   0  |    0   0  |   77.80   99 |   77.76  100 |   77.29  101 |   77.59   98  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 101  McNeese                 =  77.50    9   2   70.33( 225)    0   0  |    0   0  |   77.41  101 |   77.43  102 |   78.00   98 |   80.77   71  SOUTHLAND
 102  Colorado State          =  77.46    9   5   74.01(  99)    0   1  |    0   1  |   77.40  102 |   77.55  101 |   77.57  100 |   78.31   89  PAC-12
 103  UC Santa Barbara        =  77.19    8   2   67.80( 320)    0   0  |    0   0  |   77.39  103 |   77.42  103 |   75.89  110 |   75.77  112  BIG WEST
 104  Boston College          =  77.06   11   3   65.83( 352)    0   0  |    0   2  |   77.19  105 |   77.15  105 |   76.37  107 |   76.87  102  ACC
 105  Wright State            =  77.04    7   5   71.59( 184)    0   0  |    0   0  |   77.27  104 |   77.31  104 |   75.58  112 |   74.00  131  HORIZON
 106  Sam Houston             =  76.86    5   6   79.56(  21)    0   1  |    0   2  |   76.98  106 |   76.83  106 |   76.41  106 |   75.64  114  CUSA
 107  Miami (OH)              =  76.61    9   2   69.56( 256)    0   0  |    0   0  |   76.62  107 |   76.62  107 |   76.58  104 |   79.20   83  MAC
 108  Dayton                  =  76.34    7   7   70.19( 230)    0   0  |    0   1  |   76.16  112 |   76.39  108 |   77.03  103 |   74.34  127  A10
 109  UNC Wilmington          =  76.29   10   1   68.34( 300)    0   0  |    0   0  |   76.29  109 |   76.33  109 |   76.25  108 |   78.03   92  CAA
 110  UNLV                    =  76.21    7   6   76.03(  57)    0   1  |    0   4  |   76.26  110 |   76.21  110 |   75.98  109 |   76.37  107  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 111  Kansas State            =  76.21    8   6   72.63( 148)    0   2  |    1   3  |   76.22  111 |   76.01  112 |   76.49  105 |   76.60  105  BIG 12
 112  Western Kentucky        =  76.13    7   4   73.25( 116)    0   1  |    0   1  |   76.36  108 |   76.16  111 |   75.10  114 |   75.20  119  CUSA
 113  Saint Joseph's          =  75.60   10   2   66.28( 346)    0   0  |    0   0  |   75.57  114 |   75.56  113 |   75.77  111 |   78.09   91  A10
 114  Tennessee Tech          =  75.36    9   3   71.12( 199)    0   2  |    0   2  |   75.97  113 |   74.74  119 |   73.91  126 |   72.55  152  SOCON
 115  Charlotte               =  75.34   11   2   68.88( 285)    0   0  |    0   0  |   75.44  115 |   75.42  115 |   74.76  115 |   77.62   97  AMERICAN
 116  Montana State           =  75.33    4   6   77.47(  33)    0   2  |    0   3  |   75.37  116 |   75.56  114 |   74.76  116 |   72.93  146  BIG SKY
 117  Rhode Island            =  75.13   10   2   65.60( 355)    0   0  |    0   0  |   75.27  117 |   75.08  116 |   74.64  118 |   75.81  111  A10
 118  Liberty                 =  74.93    7   4   69.85( 240)    0   0  |    0   0  |   74.88  119 |   74.80  118 |   75.42  113 |   74.55  125  CUSA
 119  Penn State              =  74.92    9   5   68.70( 291)    0   2  |    0   2  |   75.10  118 |   75.04  117 |   73.96  125 |   75.49  116  BIG TEN
 120  St. Bonaventure         =  74.52    9   4   66.62( 341)    0   0  |    0   0  |   74.65  120 |   74.61  120 |   73.80  128 |   73.97  132  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 121  Pacific                 =  74.16    8   6   70.93( 206)    0   1  |    0   1  |   74.11  121 |   74.14  122 |   74.40  122 |   74.28  128  WCC
 122  Northwestern            =  74.11    7   7   73.10( 126)    0   2  |    0   3  |   73.99  124 |   74.07  123 |   74.70  117 |   76.17  109  BIG TEN
 123  Arkansas State          =  74.07   10   3   66.05( 348)    0   0  |    0   1  |   73.92  125 |   74.23  121 |   74.43  121 |   74.95  121  SUN BELT
 124  Kennesaw State          =  74.04    7   3   69.01( 280)    0   0  |    0   1  |   74.03  123 |   73.85  124 |   74.45  120 |   74.70  124  CUSA
 125  Cal State Fullerton     =  73.88    6   4   72.87( 139)    0   2  |    0   3  |   74.05  122 |   73.73  126 |   73.44  131 |   73.58  139  BIG WEST
 126  Stephen F. Austin       =  73.85    6   6   70.58( 218)    0   0  |    0   1  |   73.81  127 |   73.82  125 |   74.09  124 |   73.50  141  SOUTHLAND
 127  St. Thomas              =  73.77    7   8   69.77( 242)    0   0  |    0   1  |   73.76  130 |   73.61  129 |   74.17  123 |   70.83  179  SUMMIT
 128  Richmond                =  73.75    8   5   69.68( 249)    0   0  |    0   0  |   73.90  126 |   73.67  128 |   73.29  132 |   73.37  142  A10
 129  James Madison           =  73.62    9   4   68.21( 305)    0   0  |    0   0  |   73.80  128 |   73.58  131 |   72.90  135 |   72.78  149  SUN BELT
 130  Furman                  =  73.62    9   3   67.76( 324)    0   0  |    0   0  |   73.68  131 |   73.71  127 |   73.16  134 |   73.61  138  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 131  San Diego               =  73.53    9   4   71.01( 204)    0   0  |    0   1  |   73.78  129 |   73.60  130 |   72.35  147 |   74.52  126  WCC
 132  Belmont                 =  73.51    7   6   71.54( 186)    0   0  |    0   0  |   73.35  134 |   73.35  134 |   74.50  119 |   75.31  117  MVC
 133  Loyola Chicago          =  73.39    7   5   71.60( 181)    0   0  |    0   0  |   73.54  132 |   73.56  132 |   72.45  146 |   71.50  166  A10
 134  San Francisco           =  73.39    9   6   71.15( 198)    0   0  |    0   0  |   73.30  135 |   73.35  135 |   73.83  127 |   74.83  123  WCC
 135  App State               =  73.38    7   5   73.48( 111)    0   0  |    0   1  |   73.50  133 |   73.46  133 |   72.72  140 |   73.85  136  SUN BELT
 136  Portland State          =  73.22    5   5   76.46(  48)    0   0  |    0   1  |   73.18  136 |   73.30  136 |   73.24  133 |   73.91  134  BIG SKY
 137  Fordham                 =  73.09   10   2   65.33( 357)    0   1  |    0   1  |   73.10  137 |   73.22  137 |   72.81  139 |   75.98  110  A10
 138  Hawai'i                 =  72.93    6   4   68.20( 306)    0   0  |    0   0  |   72.79  140 |   72.86  139 |   73.70  130 |   73.79  137  MOUNTAIN WEST
 139  Washington State        =  72.86    5  10   76.74(  42)    0   2  |    0   3  |   72.87  138 |   72.99  138 |   72.63  144 |   71.47  167  PAC-12
 140  Central Arkansas        =  72.67    7   4   76.88(  40)    0   2  |    0   4  |   72.84  139 |   72.66  142 |   71.94  152 |   76.23  108  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 141  Siena                   =  72.62   11   4   69.73( 246)    0   1  |    0   1  |   72.56  143 |   72.69  141 |   72.71  141 |   75.58  115  METRO
 142  Southern Illinois       =  72.59    6   7   70.11( 232)    0   0  |    0   0  |   72.55  144 |   72.54  145 |   72.88  137 |   71.07  173  MVC
 143  Marshall                =  72.54    6   6   69.19( 269)    0   0  |    0   1  |   72.67  142 |   72.70  140 |   71.68  159 |   69.88  199  SUN BELT
 144  Old Dominion            =  72.49    9   4   69.60( 252)    0   1  |    0   1  |   72.72  141 |   72.48  147 |   71.48  164 |   73.12  144  SUN BELT
 145  William & Mary          =  72.47    6   5   73.51( 110)    0   2  |    0   2  |   72.37  146 |   72.62  143 |   72.62  145 |   73.96  133  CAA
 146  North Texas             =  72.46    7   5   69.53( 258)    0   0  |    0   0  |   72.49  145 |   72.52  146 |   72.24  149 |   72.85  147  AMERICAN
 147  Utah Valley             =  72.44    5   5   72.40( 160)    0   0  |    0   0  |   72.37  147 |   72.39  148 |   72.86  138 |   74.91  122  BIG WEST
 148  UIC                     =  72.36    8   5   67.99( 310)    0   0  |    0   2  |   72.30  148 |   72.34  149 |   72.66  143 |   74.24  129  MVC
 149  Kent State              =  72.19    8   3   70.19( 229)    0   0  |    0   0  |   71.92  151 |   72.54  144 |   72.67  142 |   74.95  120  MAC
 150  Towson                  =  72.19    6   6   71.35( 194)    0   0  |    0   0  |   72.29  149 |   71.90  151 |   72.28  148 |   71.90  159  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 151  Temple                  =  72.17    7   6   70.93( 207)    0   0  |    0   0  |   71.97  150 |   72.21  150 |   72.89  136 |   72.58  151  AMERICAN
 152  Northern Iowa           =  71.84    5   8   74.64(  81)    0   2  |    0   2  |   71.47  156 |   71.65  154 |   73.80  129 |   73.88  135  MVC
 153  Valparaiso              =  71.80    7   5   68.27( 304)    0   0  |    1   0  |   71.86  152 |   71.71  153 |   71.72  155 |   72.62  150  MVC
 154  Tennessee State         =  71.76    4   4   73.81( 105)    0   0  |    0   3  |   71.77  153 |   71.74  152 |   71.76  154 |   70.93  176  OVC
 155  San José State          =  71.64    8   5   67.81( 318)    0   0  |    0   0  |   71.62  154 |   71.64  155 |   71.78  153 |   71.58  164  MOUNTAIN WEST
 156  Florida Atlantic        =  71.54    5   6   73.14( 123)    0   0  |    0   0  |   71.54  155 |   71.52  156 |   71.57  160 |   73.01  145  AMERICAN
 157  Pennsylvania            =  71.48    8   5   69.60( 253)    0   2  |    0   2  |   71.47  157 |   71.48  157 |   71.49  163 |   74.03  130  IVY
 158  Campbell                =  71.42    6   8   75.21(  70)    0   1  |    0   2  |   71.36  158 |   71.41  158 |   71.70  158 |   71.19  170  CAA
 159  Georgia Tech            =  71.28    8   6   66.28( 347)    0   1  |    0   3  |   71.21  163 |   71.33  159 |   71.51  162 |   71.47  168  ACC
 160  Rice                    =  71.25    7   5   70.28( 227)    0   0  |    0   0  |   71.34  159 |   71.32  160 |   70.72  177 |   70.90  177  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 161  Ohio                    =  71.24    8   3   67.97( 313)    0   0  |    0   1  |   71.25  160 |   71.27  161 |   71.14  167 |   72.44  154  MAC
 162  Idaho                   =  71.24    2   8   74.51(  87)    0   0  |    0   0  |   71.09  165 |   71.15  163 |   72.00  150 |   68.32  223  BIG SKY
 163  Yale                    =  71.23    5   7   73.95( 103)    0   0  |    0   1  |   71.09  166 |   71.13  164 |   72.00  151 |   73.53  140  IVY
 164  Charleston              =  71.13    5   6   71.83( 174)    0   0  |    0   0  |   71.12  164 |   71.17  162 |   71.07  170 |   71.33  169  CAA
 165  Florida International   =  71.09    7   4   68.80( 287)    0   0  |    0   0  |   71.09  167 |   70.84  170 |   71.55  161 |   72.29  156  CUSA
 166  Lamar                   =  71.04    5   7   70.39( 223)    0   0  |    0   0  |   71.25  161 |   70.86  169 |   70.53  184 |   68.12  225  SOUTHLAND
 167  Middle Tennessee        =  71.00    6   5   72.73( 143)    0   1  |    0   2  |   70.91  170 |   70.83  171 |   71.71  157 |   73.16  143  CUSA
 168  Pepperdine              =  71.00    8   5   67.86( 316)    0   0  |    0   0  |   71.06  168 |   71.04  165 |   70.67  178 |   69.50  208  WCC
 169  UT Martin               =  70.99    5   7   73.21( 118)    0   0  |    0   0  |   71.21  162 |   71.00  167 |   70.04  192 |   69.56  206  OVC
 170  Toledo                  =  70.98    6   6   71.84( 173)    0   1  |    0   1  |   70.89  171 |   71.04  166 |   71.21  165 |   72.79  148  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 171  UT Rio Grande Valley    =  70.93    5   7   73.12( 124)    0   0  |    0   1  |   70.79  172 |   70.83  172 |   71.72  156 |   71.54  165  SOUTHLAND
 172  Bowling Green           =  70.77    5   6   69.72( 247)    0   1  |    0   1  |   70.65  176 |   70.91  168 |   71.07  169 |   70.50  183  MAC
 173  Columbia                =  70.76    9   4   64.64( 362)    0   1  |    0   1  |   70.95  169 |   70.44  186 |   70.54  183 |   71.91  158  IVY
 174  Duquesne                =  70.67    7   5   63.25( 364)    0   0  |    0   0  |   70.61  178 |   70.67  174 |   70.88  174 |   70.45  184  A10
 175  Boston University       =  70.66    8   4   69.04( 277)    0   0  |    0   0  |   70.73  173 |   70.58  178 |   70.48  185 |   71.12  172  PATRIOT
 176  Utah                    =  70.64    7   7   67.80( 319)    0   0  |    0   1  |   70.59  180 |   70.59  177 |   70.94  172 |   71.18  171  BIG 12
 177  Drake                   =  70.62    7   7   69.13( 273)    0   1  |    0   1  |   70.56  182 |   70.62  175 |   70.84  175 |   69.88  200  MVC
 178  Stony Brook             =  70.59    7   4   65.92( 351)    0   0  |    0   1  |   70.60  179 |   70.59  176 |   70.55  182 |   69.93  198  CAA
 179  Colgate                 =  70.57    5   7   75.23(  68)    0   1  |    0   2  |   70.72  174 |   70.19  190 |   70.65  180 |   69.96  195  PATRIOT
 180  Cal State Northridge    =  70.55    5   5   69.92( 238)    0   0  |    0   0  |   70.46  186 |   70.54  181 |   70.92  173 |   70.77  180  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 181  Cornell                 =  70.54    5   6   69.37( 264)    0   0  |    0   1  |   70.50  184 |   70.42  187 |   70.99  171 |   69.86  201  IVY
 182  South Dakota State      =  70.52    8   5   68.68( 292)    0   0  |    0   0  |   70.59  181 |   70.58  179 |   70.15  191 |   71.85  160  SUMMIT
 183  Western Michigan        =  70.52    6   4   70.25( 228)    0   0  |    0   1  |   70.70  175 |   70.75  173 |   69.32  203 |   69.98  194  MAC
 184  Texas A&M-Corpus Christ =  70.50    5   7   76.54(  46)    0   1  |    0   1  |   70.51  183 |   70.49  183 |   70.47  186 |   71.61  162  SOUTHLAND
 185  Delaware                =  70.47    6   5   72.07( 167)    0   1  |    0   1  |   70.62  177 |   70.57  180 |   69.69  196 |   69.94  196  CUSA
 186  Louisiana Tech          =  70.46    8   5   68.95( 283)    0   1  |    0   1  |   70.47  185 |   70.47  184 |   70.41  187 |   72.50  153  SUN BELT
 187  East Tennessee State    =  70.46    8   5   67.89( 315)    0   0  |    0   1  |   70.42  187 |   70.44  185 |   70.63  181 |   72.12  157  SOCON
 188  Hofstra                 =  70.30    3   9   73.05( 129)    0   1  |    0   3  |   70.01  194 |   70.50  182 |   71.15  166 |   69.26  213  CAA
 189  Princeton               =  70.28    6   7   72.70( 145)    0   0  |    0   1  |   70.35  188 |   70.34  188 |   69.85  193 |   69.52  207  IVY
 190  Eastern Michigan        =  70.27    6   5   70.62( 216)    0   0  |    0   1  |   70.34  189 |   70.17  191 |   70.16  190 |   70.39  185  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 191  New Mexico State        =  70.25    2   8   76.29(  51)    0   1  |    0   3  |   70.15  192 |   70.15  192 |   70.83  176 |   67.83  231  CUSA
 192  Loyola Marymount        =  70.21    7   8   69.46( 262)    0   0  |    0   0  |   70.25  190 |   70.11  193 |   70.25  189 |   70.30  187  WCC
 193  UTEP                    =  70.13    7   4   66.60( 342)    0   0  |    0   0  |   70.21  191 |   70.31  189 |   69.45  201 |   69.69  204  MOUNTAIN WEST
 194  UAB                     =  70.05    6   7   69.10( 276)    0   0  |    0   0  |   69.97  195 |   69.93  198 |   70.66  179 |   71.59  163  AMERICAN
 195  UC Davis                =  70.00    7   5   65.71( 353)    0   0  |    0   0  |   69.75  198 |   70.02  196 |   71.09  168 |   69.82  202  MOUNTAIN WEST
 196  Bethune-Cookman         =  69.99    1  12   85.32(   5)    0   2  |    0   7  |   70.10  193 |   70.09  195 |   69.34  202 |   65.55  268  SWAC
 197  Massachusetts           =  69.94    6   5   68.29( 303)    0   0  |    0   0  |   69.95  196 |   70.00  197 |   69.76  195 |   70.07  190  MAC
 198  Queens University       =  69.85    8   8   73.31( 115)    0   3  |    0   5  |   69.63  200 |   70.09  194 |   70.36  188 |   71.72  161  ATLANTIC SUN
 199  Mercer                  =  69.66    5   8   76.56(  44)    0   0  |    0   1  |   69.64  199 |   69.60  199 |   69.83  194 |   70.75  181  SOCON
 200  Northern Illinois       =  69.48    8   5   72.23( 164)    0   1  |    0   2  |   69.77  197 |   69.58  200 |   68.07  225 |   69.46  211  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 201  Denver                  =  69.35    4  10   74.16(  96)    0   1  |    0   1  |   69.39  201 |   69.26  202 |   69.32  204 |   66.68  253  WCC
 202  Buffalo                 =  69.14    3   8   73.45( 112)    0   0  |    0   0  |   69.07  203 |   69.09  204 |   69.55  200 |   67.60  235  MAC
 203  Northwestern State      =  69.06    5   7   75.65(  62)    0   0  |    0   3  |   68.97  204 |   68.99  205 |   69.57  199 |   69.00  216  SOUTHLAND
 204  Florida Gulf Coast      =  69.03    4   8   70.95( 205)    0   0  |    0   1  |   69.15  202 |   68.91  206 |   68.74  213 |   65.91  261  ATLANTIC SUN
 205  Merrimack               =  69.00    6   8   69.42( 263)    0   2  |    0   2  |   68.90  206 |   68.87  207 |   69.63  197 |   68.15  224  METRO
 206  Houston Christian       =  68.82    7   5   67.24( 327)    0   0  |    0   2  |   68.93  205 |   68.83  208 |   68.35  222 |   67.87  228  SOUTHLAND
 207  Samford                 =  68.80    5   6   72.46( 156)    0   0  |    0   1  |   68.77  208 |   68.78  209 |   68.97  208 |   69.72  203  SOCON
 208  American University     =  68.77    6   7   72.59( 149)    0   0  |    0   1  |   68.87  207 |   68.76  210 |   68.40  221 |   68.90  218  PATRIOT
 209  Portland                =  68.74    5   8   72.26( 162)    0   0  |    0   0  |   68.65  211 |   68.74  211 |   69.11  207 |   69.47  210  WCC
 210  Fresno State            =  68.70    8   6   68.46( 296)    0   0  |    0   0  |   68.41  215 |   69.50  201 |   68.46  219 |   72.43  155  PAC-12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 211  Cal Poly                =  68.70    2   8   78.82(  24)    0   1  |    0   2  |   68.67  210 |   68.69  212 |   68.83  212 |   67.48  237  BIG WEST
 212  UT Arlington            =  68.63    4   6   72.45( 157)    0   0  |    0   1  |   68.46  213 |   69.12  203 |   68.45  220 |   70.53  182  UAC
 213  Elon                    =  68.62    5   7   72.71( 144)    0   0  |    0   1  |   68.75  209 |   68.64  214 |   68.00  228 |   68.46  221  CAA
 214  Harvard                 =  68.58    2  10   71.97( 170)    0   1  |    0   2  |   68.44  214 |   68.35  218 |   69.60  198 |   65.52  269  IVY
 215  Eastern Washington      =  68.46    2   9   77.97(  29)    0   0  |    0   0  |   68.21  219 |   68.65  213 |   69.17  206 |   69.08  215  BIG SKY
 216  Oral Roberts            =  68.46    4   7   77.37(  34)    0   0  |    0   4  |   68.51  212 |   68.61  215 |   67.97  230 |   67.87  227  SUMMIT
 217  Green Bay               =  68.44    4   8   72.46( 155)    0   0  |    0   1  |   68.35  217 |   68.57  216 |   68.56  216 |   67.51  236  HORIZON
 218  Tulane                  =  68.39    6   7   66.93( 332)    0   0  |    0   0  |   68.38  216 |   68.35  219 |   68.54  217 |   66.79  250  AMERICAN
 219  Jacksonville State      =  68.32    6   6   70.43( 221)    0   1  |    0   1  |   68.20  220 |   68.29  220 |   68.91  209 |   70.86  178  CUSA
 220  Northern Arizona        =  68.16    2   8   82.30(  10)    0   2  |    0   3  |   68.29  218 |   68.26  221 |   67.43  238 |   65.06  278  BIG SKY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 221  Northeastern            =  68.07    5   9   74.78(  78)    0   1  |    0   1  |   68.13  221 |   68.07  223 |   67.84  234 |   67.29  242  CAA
 222  Howard                  =  68.01    7   7   67.98( 311)    0   0  |    0   0  |   67.87  224 |   68.36  217 |   67.98  229 |   69.50  209  MEAC
 223  Georgia State           =  67.98    4   9   69.55( 257)    0   0  |    0   0  |   68.05  222 |   68.15  222 |   67.37  239 |   63.00  310  SUN BELT
 224  Western Carolina        =  67.87    3   7   76.91(  38)    0   1  |    0   1  |   67.80  225 |   68.00  224 |   67.92  231 |   67.84  230  SOCON
 225  Utah Tech               =  67.81    4   7   76.16(  53)    0   1  |    0   1  |   67.68  226 |   67.72  228 |   68.53  218 |   69.93  197  BIG SKY
 226  UC San Diego            =  67.76    3   7   73.06( 127)    0   1  |    0   1  |   67.54  228 |   67.68  229 |   68.86  211 |   70.00  193  BIG WEST
 227  Youngstown State        =  67.73    5   6   74.67(  80)    0   1  |    0   3  |   67.62  227 |   67.76  227 |   68.13  224 |   71.05  174  HORIZON
 228  Cal State Bakersfield   =  67.73    5   5   70.29( 226)    0   0  |    0   0  |   67.89  223 |   67.89  225 |   66.73  246 |   65.55  267  BIG WEST
 229  Montana                 =  67.60    3   7   76.15(  54)    0   1  |    0   1  |   67.40  231 |   67.83  226 |   68.02  227 |   69.08  214  BIG SKY
 230  Austin Peay             =  67.54    2   8   73.22( 117)    0   0  |    0   0  |   67.47  230 |   67.50  230 |   67.89  232 |   66.85  249  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 231  Vermont                 =  67.51    4  10   69.98( 236)    0   1  |    0   1  |   67.52  229 |   67.06  234 |   68.31  223 |   64.90  280  AM. EAST
 232  North Dakota State      =  67.39    3  12   74.47(  89)    0   0  |    0   1  |   67.15  232 |   67.24  231 |   68.68  215 |   67.08  244  SUMMIT
 233  Northern Colorado       =  67.36    3   7   73.85( 104)    0   1  |    0   1  |   67.01  235 |   67.19  232 |   69.19  205 |   70.19  188  BIG SKY
 234  Presbyterian            =  67.20    4   8   74.49(  88)    0   0  |    0   2  |   67.12  233 |   67.04  236 |   67.85  233 |   67.23  243  BIG SOUTH
 235  Bradley                 =  67.15    3   9   69.91( 239)    0   0  |    0   0  |   66.90  237 |   66.88  238 |   68.72  214 |   67.72  232  MVC
 236  La Salle                =  67.11    6   6   70.67( 212)    0   2  |    0   2  |   67.03  234 |   67.05  235 |   67.56  235 |   70.33  186  A10
 237  Long Beach State        =  67.00    4   8   74.60(  82)    0   1  |    0   1  |   66.99  236 |   66.99  237 |   67.09  241 |   68.41  222  BIG WEST
 238  Coastal Carolina        =  66.95    6   7   71.21( 196)    0   1  |    0   2  |   66.61  244 |   67.13  233 |   68.07  226 |   68.63  220  SUN BELT
 239  Abilene Christian       =  66.94    4   6   71.09( 201)    0   0  |    0   0  |   66.86  238 |   66.83  240 |   67.49  236 |   67.38  238  UAC
 240  Radford                 =  66.76    4   9   74.95(  76)    0   0  |    0   1  |   66.84  239 |   66.86  239 |   66.22  252 |   67.07  245  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 241  Iona                    =  66.75    6   9   68.14( 308)    0   1  |    0   2  |   66.64  241 |   66.62  244 |   67.43  237 |   65.89  263  METRO
 242  Troy                    =  66.73    4   8   69.58( 255)    0   0  |    0   1  |   66.63  243 |   66.63  243 |   67.35  240 |   67.99  226  SUN BELT
 243  Bellarmine              =  66.67    6   7   73.06( 128)    0   2  |    0   2  |   66.64  242 |   66.66  242 |   66.82  245 |   68.70  219  ATLANTIC SUN
 244  Drexel                  =  66.61    7   6   67.78( 323)    0   1  |    0   1  |   66.57  245 |   66.62  245 |   66.73  247 |   70.00  192  CAA
 245  Evansville              =  66.55    5   7   70.64( 215)    0   0  |    0   0  |   66.69  240 |   66.59  246 |   65.89  258 |   66.38  257  MVC
 246  California Baptist      =  66.52    5   7   70.71( 210)    0   0  |    0   1  |   65.94  252 |   66.57  247 |   68.91  210 |   70.96  175  BIG WEST
 247  Tarleton State          =  66.50    6   5   69.34( 266)    0   0  |    0   1  |   66.35  247 |   66.71  241 |   66.70  248 |   70.04  191  UAC
 248  UC Riverside            =  66.31    2   8   74.54(  85)    0   1  |    0   1  |   66.33  248 |   66.36  249 |   66.11  254 |   65.44  272  BIG WEST
 249  Chattanooga             =  66.28    5   6   65.63( 354)    0   0  |    0   1  |   66.46  246 |   66.49  248 |   65.14  269 |   64.67  286  SOCON
 250  Indiana State           =  66.26    4   9   71.07( 202)    0   1  |    0   2  |   66.16  250 |   66.15  251 |   66.91  244 |   66.09  259  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 251  Monmouth                =  66.25    2  12   74.56(  83)    0   1  |    0   2  |   66.16  249 |   66.22  250 |   66.65  249 |   65.63  265  CAA
 252  Sacramento State        =  66.02    1   8   74.36(  91)    0   0  |    0   0  |   66.07  251 |   65.67  261 |   66.46  250 |   64.24  291  BIG WEST
 253  Dartmouth               =  65.89    4   7   66.28( 345)    0   0  |    0   0  |   65.84  254 |   65.88  254 |   66.18  253 |   63.71  299  IVY
 254  Charleston Southern     =  65.88    4   9   69.74( 244)    0   0  |    0   0  |   65.84  253 |   65.85  255 |   66.11  255 |   65.40  274  BIG SOUTH
 255  South Dakota            =  65.80    5   9   68.97( 282)    0   1  |    0   2  |   65.73  257 |   65.79  257 |   66.09  256 |   65.50  270  SUMMIT
 256  IU Indianapolis         =  65.77    6   6   68.20( 307)    0   0  |    0   0  |   65.78  256 |   65.78  258 |   65.74  261 |   65.99  260  HORIZON
 257  Oakland                 =  65.74    1  13   84.71(   7)    0   3  |    0   6  |   65.49  260 |   65.68  260 |   66.93  243 |   67.35  239  HORIZON
 258  Longwood                =  65.73    6   7   67.98( 312)    0   0  |    0   0  |   65.71  258 |   65.73  259 |   65.84  259 |   66.68  252  BIG SOUTH
 259  UMass Lowell            =  65.67    6   7   69.53( 259)    0   0  |    0   1  |   65.83  255 |   65.96  252 |   64.47  284 |   65.77  264  AM. EAST
 260  Milwaukee               =  65.51    1  12   79.77(  19)    0   2  |    0   4  |   65.56  259 |   65.64  262 |   65.10  270 |   63.27  305  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 261  South Alabama           =  65.51    6   7   69.17( 271)    0   0  |    0   1  |   65.42  261 |   65.83  256 |   65.29  267 |   69.33  212  SUN BELT
 262  Northern Kentucky       =  65.38    6   6   69.12( 274)    0   1  |    0   1  |   64.77  270 |   65.93  253 |   66.98  242 |   70.07  189  HORIZON
 263  Lipscomb                =  65.34    3  11   73.00( 134)    0   0  |    0   4  |   65.28  262 |   65.28  264 |   65.69  262 |   64.78  285  ATLANTIC SUN
 264  Fairfield               =  65.12    8   5   65.20( 359)    0   0  |    0   0  |   64.93  265 |   65.16  266 |   65.90  257 |   68.99  217  METRO
 265  Omaha                   =  65.12    3  10   74.56(  84)    0   3  |    0   3  |   64.92  267 |   65.35  263 |   65.57  264 |   65.26  276  SUMMIT
 266  Wofford                 =  65.07    4   8   70.69( 211)    0   0  |    0   1  |   64.92  266 |   65.06  267 |   65.68  263 |   66.40  256  SOCON
 267  Louisiana               =  65.06    2   9   73.14( 122)    0   1  |    0   2  |   65.07  263 |   65.02  268 |   65.08  271 |   61.72  329  SUN BELT
 268  Missouri State          =  65.04    2   7   71.38( 192)    0   1  |    0   1  |   64.75  272 |   65.28  265 |   65.82  260 |   66.59  254  CUSA
 269  Grambling               =  65.02    5   6   72.81( 141)    0   2  |    0   2  |   65.07  264 |   65.01  269 |   64.85  273 |   67.32  240  SWAC
 270  Winthrop                =  64.92    1  11   72.24( 163)    0   2  |    0   2  |   64.65  274 |   64.78  275 |   66.37  251 |   63.70  300  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 271  SIU Edwardsville        =  64.85    3   8   69.84( 241)    0   1  |    0   1  |   64.80  269 |   64.67  277 |   65.38  266 |   64.08  296  OVC
 272  East Carolina           =  64.83    4   8   66.33( 344)    0   0  |    0   0  |   64.84  268 |   64.84  271 |   64.77  274 |   64.10  295  AMERICAN
 273  Air Force               =  64.81    8   5   65.54( 356)    0   0  |    0   0  |   64.75  271 |   64.72  276 |   65.26  268 |   66.32  258  MOUNTAIN WEST
 274  Georgia Southern        =  64.72    4  10   69.47( 261)    0   0  |    0   0  |   64.61  276 |   64.78  274 |   65.06  272 |   65.26  275  SUN BELT
 275  Southern Miss           =  64.69    4   9   72.53( 151)    0   2  |    0   2  |   64.66  273 |   64.82  272 |   64.61  278 |   66.94  248  SUN BELT
 276  Central Michigan        =  64.64    3   8   75.43(  65)    0   0  |    0   1  |   64.64  275 |   64.79  273 |   64.34  285 |   66.73  251  MAC
 277  Idaho State             =  64.63    2   9   75.63(  63)    0   1  |    0   1  |   64.49  277 |   64.86  270 |   64.76  275 |   65.44  271  BIG SKY
 278  Marist                  =  64.28    3   9   67.67( 325)    0   0  |    0   2  |   64.09  280 |   64.10  282 |   65.42  265 |   63.94  297  METRO
 279  UNC Greensboro          =  64.25    2   9   73.52( 109)    0   0  |    0   1  |   64.23  279 |   64.25  279 |   64.30  286 |   61.76  328  SOCON
 280  North Dakota            =  64.16    6   8   71.63( 179)    0   0  |    0   1  |   64.03  282 |   64.54  278 |   64.06  290 |   67.70  233  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 281  SE Louisiana            =  64.14    6   9   76.36(  50)    0   2  |    0   3  |   64.01  283 |   64.16  281 |   64.67  277 |   69.63  205  SOUTHLAND
 282  Long Island University  =  64.11    2  13   78.13(  28)    0   1  |    0   3  |   64.03  281 |   63.98  285 |   64.70  276 |   65.41  273  NEC
 283  Kansas City             =  64.10    7   7   65.93( 350)    0   0  |    0   1  |   64.29  278 |   64.23  280 |   63.07  307 |   62.56  316  SUMMIT
 284  Jacksonville            =  63.99    1  10   81.70(  13)    0   2  |    0   4  |   64.00  284 |   63.98  284 |   63.98  292 |   62.01  323  ATLANTIC SUN
 285  Lindenwood              =  63.93    2   9   72.43( 159)    0   1  |    0   2  |   63.96  286 |   63.54  290 |   64.51  283 |   63.11  308  OVC
 286  North Carolina A&T      =  63.92    4   6   66.77( 335)    0   0  |    0   0  |   63.98  285 |   63.81  287 |   63.86  294 |   64.39  288  CAA
 287  Little Rock             =  63.89    3   9   73.05( 130)    0   0  |    0   0  |   63.93  287 |   63.93  286 |   63.64  297 |   63.43  301  UAC
 288  Brown                   =  63.85    5   8   65.04( 360)    0   0  |    0   0  |   63.74  288 |   63.69  288 |   64.59  280 |   63.09  309  IVY
 289  Southeast Missouri Stat =  63.76    3   8   73.11( 125)    0   0  |    0   0  |   63.65  289 |   63.58  289 |   64.56  281 |   65.59  266  OVC
 290  UNC Asheville           =  63.54    3  10   71.29( 195)    0   0  |    0   0  |   63.25  295 |   64.01  283 |   63.94  293 |   64.36  289  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 291  North Florida           =  63.47    6   7   73.18( 119)    0   3  |    0   4  |   63.63  290 |   63.08  294 |   63.50  302 |   66.97  247  ATLANTIC SUN
 292  Ball State              =  63.30    2   8   72.48( 154)    0   0  |    0   1  |   63.27  293 |   63.24  292 |   63.51  300 |   63.14  307  MAC
 293  Stonehill               =  63.30    4   8   74.00( 102)    0   1  |    0   1  |   63.04  297 |   63.45  291 |   64.11  289 |   64.12  294  NEC
 294  East Texas A&M          =  63.23    3  10   76.64(  43)    0   1  |    0   1  |   63.35  291 |   63.14  293 |   62.92  310 |   66.42  255  SOUTHLAND
 295  Weber State             =  63.20    3   9   75.27(  67)    0   2  |    0   2  |   62.96  299 |   63.00  295 |   64.60  279 |   67.87  229  BIG SKY
 296  Morehead State          =  63.18    4   8   71.06( 203)    0   0  |    0   2  |   63.18  296 |   62.47  307 |   64.51  282 |   64.84  283  OVC
 297  Lehigh                  =  63.13    4   7   68.98( 281)    0   0  |    0   1  |   63.35  292 |   62.52  306 |   63.32  303 |   64.34  290  PATRIOT
 298  LSU New Orleans         =  63.09    1  11   74.00( 101)    0   4  |    0   4  |   62.92  300 |   62.89  298 |   64.16  287 |   62.98  311  SOUTHLAND
 299  Eastern Kentucky        =  63.06    2   8   71.63( 180)    0   0  |    0   1  |   63.26  294 |   62.65  304 |   62.96  308 |   63.40  302  UAC
 300  Incarnate Word          =  63.01    1  13   79.00(  23)    0   3  |    0   5  |   62.85  301 |   62.79  302 |   64.14  288 |   61.78  327  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 301  Lafayette               =  62.88    3   9   70.66( 214)    0   0  |    0   1  |   62.98  298 |   62.86  299 |   62.49  315 |   61.43  331  PATRIOT
 302  Stetson                 =  62.87    1  11   82.02(  12)    0   1  |    0   4  |   62.84  302 |   62.82  300 |   63.11  305 |   62.09  322  ATLANTIC SUN
 303  Southern Utah           =  62.80    0  11   76.03(  58)    0   1  |    0   1  |   62.65  303 |   62.68  303 |   63.65  296 |   60.84  338  BIG SKY
 304  Mercyhurst              =  62.70    5   8   74.68(  79)    0   0  |    0   3  |   62.57  304 |   62.52  305 |   63.55  299 |   67.06  246  NEC
 305  Fairleigh Dickinson     =  62.59    6   7   76.19(  52)    0   3  |    0   3  |   62.36  305 |   62.92  296 |   62.93  309 |   67.63  234  NEC
 306  Robert Morris           =  62.58    2  11   72.01( 169)    0   0  |    0   1  |   62.24  308 |   62.80  301 |   63.65  295 |   64.85  282  HORIZON
 307  Purdue Fort Wayne       =  62.47    4   7   68.79( 289)    0   0  |    0   0  |   62.33  306 |   62.46  308 |   63.09  306 |   65.90  262  HORIZON
 308  Quinnipiac              =  62.43    4   9   69.01( 279)    0   2  |    0   2  |   62.15  309 |   62.90  297 |   62.79  312 |   64.89  281  METRO
 309  Le Moyne                =  62.37    3  10   71.60( 183)    0   1  |    0   2  |   62.25  307 |   62.20  309 |   63.18  304 |   62.13  320  NEC
 310  Saint Peter's           =  62.15    2   9   69.01( 278)    0   0  |    0   0  |   61.93  311 |   61.89  311 |   63.61  298 |   62.20  319  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 311  Nicholls                =  62.14    2  10   71.67( 177)    0   1  |    0   1  |   62.02  310 |   62.03  310 |   62.88  311 |   63.83  298  SOUTHLAND
 312  Bucknell                =  61.84    4   9   72.89( 138)    0   1  |    0   1  |   61.74  314 |   61.69  313 |   62.54  314 |   64.79  284  PATRIOT
 313  Wagner                  =  61.75    2   9   82.24(  11)    0   3  |    0   4  |   61.74  313 |   61.65  314 |   61.97  318 |   63.37  303  NEC
 314  Manhattan               =  61.71    6   7   64.71( 361)    0   1  |    0   1  |   61.59  315 |   61.49  316 |   62.63  313 |   63.18  306  METRO
 315  Navy                    =  61.67    5   7   65.21( 358)    0   0  |    0   0  |   61.16  317 |   61.58  315 |   64.00  291 |   67.30  241  PATRIOT
 316  Bryant                  =  61.64    4  10   71.73( 175)    0   0  |    0   0  |   61.75  312 |   61.81  312 |   60.86  326 |   62.13  321  AM. EAST
 317  Hampton                 =  61.43    2   9   69.99( 235)    0   0  |    0   0  |   61.29  316 |   61.36  317 |   62.19  316 |   62.01  324  CAA
 318  Sacred Heart            =  61.17    3  10   68.66( 293)    0   0  |    0   0  |   61.08  321 |   61.07  323 |   61.75  321 |   61.13  334  METRO
 319  Southern Indiana        =  61.15    2   9   70.71( 209)    0   2  |    0   2  |   61.13  318 |   61.12  321 |   61.25  323 |   59.49  344  OVC
 320  Central Connecticut     =  61.15    4   7   70.03( 234)    0   0  |    0   1  |   60.89  323 |   61.34  318 |   61.87  320 |   64.96  279  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 321  Southern                =  61.10    0  11   86.83(   2)    0   3  |    0   6  |   60.94  322 |   61.17  320 |   61.64  322 |   62.65  314  SWAC
 322  West Georgia            =  61.06    3   8   72.05( 168)    0   1  |    0   2  |   60.86  324 |   60.95  325 |   62.06  317 |   62.73  312  UAC
 323  North Alabama           =  60.99    3   7   72.70( 146)    0   1  |    0   1  |   61.11  319 |   61.08  322 |   60.32  330 |   61.96  325  UAC
 324  Detroit Mercy           =  60.96    1   9   75.95(  59)    0   2  |    0   3  |   60.27  330 |   61.20  319 |   63.50  301 |   65.11  277  HORIZON
 325  VMI                     =  60.88    4   6   66.82( 334)    0   0  |    0   1  |   61.09  320 |   60.96  324 |   59.85  333 |   58.70  350  SOCON
 326  South Carolina Upstate  =  60.68    3  10   68.80( 288)    0   1  |    0   1  |   60.45  327 |   60.57  326 |   61.88  319 |   60.89  337  BIG SOUTH
 327  UL Monroe               =  60.48    1  12   79.78(  18)    0   3  |    0   5  |   60.52  326 |   60.37  328 |   60.53  327 |   57.09  354  SUN BELT
 328  Alabama A&M             =  60.36    3   7   73.54( 108)    0   0  |    0   2  |   60.37  328 |   60.37  329 |   60.33  329 |   62.66  313  SWAC
 329  UMBC                    =  60.25    4  10   70.52( 219)    0   0  |    0   3  |   60.11  331 |   60.06  333 |   61.17  325 |   64.46  287  AM. EAST
 330  Chicago State           =  60.23    4  12   76.14(  55)    0   1  |    0   3  |   60.36  329 |   59.82  335 |   60.42  328 |   64.14  293  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 331  Prairie View A&M        =  60.02    0  10   86.03(   3)    0   3  |    0   6  |   60.05  332 |   60.34  330 |   59.32  341 |   61.31  333  SWAC
 332  UTSA                    =  60.00    4   8   69.66( 250)    0   0  |    0   2  |   60.54  325 |   58.99  340 |   59.57  337 |   62.22  318  AMERICAN
 333  Norfolk State           =  59.94    1  13   75.22(  69)    0   0  |    0   2  |   59.63  337 |   59.99  334 |   61.17  324 |   58.96  346  MEAC
 334  Texas Southern          =  59.93    1  11   81.03(  15)    0   1  |    0   5  |   59.81  333 |   60.06  332 |   60.22  331 |   60.62  340  SWAC
 335  Army                    =  59.77    4   8   65.94( 349)    0   1  |    0   1  |   59.80  334 |   59.58  337 |   60.02  332 |   60.84  339  PATRIOT
 336  West Florida            =  59.77    1  12   67.78( 322)    0   0  |    0   0  |   59.79  335 |   59.77  336 |   59.68  336 |   56.29  359  ATLANTIC SUN
 337  Cleveland State         =  59.64    3   7   74.01(  98)    0   0  |    0   0  |   59.32  339 |   60.26  331 |   59.81  334 |   64.16  292  HORIZON
 338  New Hampshire           =  59.52    5  10   68.29( 301)    0   1  |    0   2  |   59.78  336 |   59.38  339 |   58.70  347 |   61.06  335  AM. EAST
 339  The Citadel             =  59.52    3   8   72.93( 136)    0   0  |    0   0  |   59.29  340 |   60.51  327 |   58.66  349 |   61.62  330  SOCON
 340  Binghamton              =  59.35    6   6   66.46( 343)    0   0  |    0   1  |   59.44  338 |   59.44  338 |   58.79  345 |   62.48  317  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 341  Niagara                 =  58.79    5   7   64.02( 363)    0   1  |    0   2  |   58.65  342 |   58.71  342 |   59.52  338 |   61.36  332  METRO
 342  Coppin State            =  58.78    2  13   77.67(  31)    0   0  |    0   1  |   58.76  341 |   58.78  341 |   58.83  344 |   57.48  352  MEAC
 343  Alabama State           =  58.45    2   9   79.59(  20)    0   1  |    0   3  |   58.38  344 |   58.48  344 |   58.69  348 |   63.37  304  SWAC
 344  Maine                   =  58.45    4  11   68.09( 309)    0   0  |    0   0  |   58.51  343 |   58.51  343 |   58.09  352 |   60.31  341  AM. EAST
 345  South Carolina State    =  58.33    3  11   71.58( 185)    0   0  |    0   1  |   58.37  345 |   58.45  345 |   57.99  353 |   58.73  348  MEAC
 346  Holy Cross              =  58.33    1  11   71.12( 200)    0   1  |    0   2  |   58.03  351 |   58.23  348 |   59.81  335 |   57.22  353  PATRIOT
 347  Gardner-Webb            =  58.25    1  11   77.62(  32)    0   2  |    0   3  |   58.22  348 |   58.19  349 |   58.47  350 |   53.89  363  BIG SOUTH
 348  Jackson State           =  58.24    2  12   84.82(   6)    0   3  |    0   5  |   58.33  346 |   58.25  347 |   57.80  354 |   61.79  326  SWAC
 349  New Haven               =  58.22    3   8   69.22( 267)    0   0  |    0   1  |   58.25  347 |   58.15  350 |   58.20  351 |   61.01  336  NEC
 350  UAlbany                 =  58.20    3  12   67.12( 328)    0   0  |    0   1  |   58.10  349 |   58.13  351 |   58.78  346 |   58.72  349  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 351  Eastern Illinois        =  58.16    1  11   77.29(  35)    0   3  |    0   4  |   58.02  352 |   58.04  353 |   58.98  342 |   59.02  345  OVC
 352  Mount St. Mary's        =  58.11    4   9   66.86( 333)    0   1  |    0   2  |   57.69  354 |   58.40  346 |   59.38  339 |   62.58  315  METRO
 353  Loyola Maryland         =  58.06    2   9   68.81( 286)    0   1  |    0   1  |   57.78  353 |   58.00  354 |   59.37  340 |   59.62  343  PATRIOT
 354  Western Illinois        =  57.98    1  11   71.49( 189)    0   1  |    0   3  |   58.07  350 |   58.07  352 |   57.43  355 |   53.61  364  OVC
 355  NJIT                    =  57.58    3  12   69.76( 243)    0   0  |    0   0  |   57.36  356 |   57.42  356 |   58.83  343 |   59.74  342  AM. EAST
 356  North Carolina Central  =  57.47    0  12   77.77(  30)    0   1  |    0   2  |   57.50  355 |   57.54  355 |   57.20  356 |   54.53  362  MEAC
 357  Delaware State          =  56.73    3   9   66.77( 336)    0   1  |    0   1  |   56.80  357 |   57.01  358 |   55.90  357 |   56.88  356  MEAC
 358  Mississippi Valley Stat =  56.48    0  14   86.87(   1)    0   3  |    0   6  |   56.58  358 |   57.03  357 |   55.07  359 |   50.39  365  SWAC
 359  Rider                   =  54.19    2  11   69.12( 275)    0   2  |    0   2  |   54.00  359 |   54.09  359 |   55.18  358 |   56.70  357  METRO
 360  Maryland Eastern Shore  =  52.98    0  15   75.82(  60)    0   0  |    0   0  |   52.92  360 |   53.32  360 |   52.64  363 |   54.70  361  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.81]       [  4.16]       [  3.33]
 361  Canisius                =  52.86    3  10   68.29( 302)    0   0  |    0   1  |   52.64  362 |   52.79  362 |   53.94  360 |   58.07  351  METRO
 362  Morgan State            =  52.84    2  11   68.37( 298)    0   0  |    0   1  |   52.76  361 |   52.84  361 |   53.17  362 |   56.66  358  MEAC
 363  Florida A&M             =  51.51    0  12   75.16(  73)    0   1  |    0   1  |   51.19  363 |   51.09  363 |   53.67  361 |   57.06  355  SWAC
 364  Alcorn State            =  50.23    0  14   83.77(   8)    0   4  |    0   6  |   49.90  364 |   50.54  364 |   51.05  364 |   55.37  360  SWAC
 365  Arkansas-Pine Bluff     =  47.50    0  12   85.43(   4)    0   2  |    0   6  |   46.70  365 |   47.89  365 |   50.19  365 |   58.75  347  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         87.18     16   Vanderbilt
   2  BIG 12                      86.96     16   Houston
   3  BIG TEN                     86.13     18   Illinois
   4  BIG EAST                    84.60     11   St. John's
   5  ACC                         83.97     18   Duke
   6  PAC-12                      81.46      9   Utah State
   7  A10                         76.14     14   Saint Louis
   8  MOUNTAIN WEST               75.55     10   Grand Canyon
   9  WCC                         74.77     10   Saint Mary's
  10  AMERICAN                    73.02     13   Wichita State
  11  MVC                         72.42     11   Murray State
  12  CUSA                        71.81     10   Sam Houston
  13  MAC                         70.62     12   Akron
  14  BIG WEST                    70.24     12   UC Irvine
  15  CAA                         69.17     13   UNC Wilmington
  16  IVY                         69.08      8   Pennsylvania
  17  SUN BELT                    68.48     14   Arkansas State
  18  BIG SKY                     68.16     11   Montana State
  19  SOUTHLAND                   68.11     12   McNeese
  20  SOCON                       67.43     11   Tennessee Tech
  21  SUMMIT                      67.42      8   St. Thomas
  22  BIG SOUTH                   65.95      9   High Point
  23  HORIZON                     65.90     12   Wright State
  24  UAC                         65.70      9   Central Arkansas
  25  ATLANTIC SUN                65.12      8   Queens University
  26  OVC                         63.97      9   Tennessee State
  27  PATRIOT                     63.57     10   Boston University
  28  METRO                       62.24     13   Siena
  29  NEC                         61.82      9   Long Island University
  30  AM. EAST                    60.91      9   Vermont
  31  SWAC                        58.24     12   Bethune-Cookman
  32  MEAC                        58.13      8   Howard
```
