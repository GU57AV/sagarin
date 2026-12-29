# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- [OLRE, Brady West's NCAA tournament rating (expected tournament wins), revived](docs/OLRE.md)
- [Injury adjustment: a team's rating without a player, from the player ratings](docs/INJURY.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-28. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 28 Monday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.81 = 8.8 points. The chance of winning is about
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
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
   1  Illinois                = 103.65   11   1   76.01(  55)    2   1  |    3   1  |  104.26    1 |  103.62    1 |  101.08    1 |   95.06    3  BIG TEN
   2  Houston                 =  96.06   12   1   77.71(  31)    2   1  |    3   1  |   96.31    2 |   96.30    2 |   94.56    4 |   95.13    2  BIG 12
   3  Duke                    =  95.68   11   2   76.17(  49)    3   2  |    3   2  |   95.86    3 |   95.32    4 |   95.57    2 |   95.62    1  ACC
   4  Vanderbilt              =  95.30   13   0   68.83( 283)    0   0  |    1   0  |   95.53    4 |   95.53    3 |   93.90    5 |   92.96    7  SEC
   5  Arizona                 =  94.88   12   2   78.39(  27)    2   2  |    4   2  |   94.94    5 |   94.79    5 |   94.78    3 |   94.80    4  BIG 12
   6  UCLA                    =  93.89   12   1   71.92( 173)    2   0  |    2   1  |   94.25    6 |   93.74    7 |   92.63    7 |   89.41   17  BIG TEN
   7  Utah State              =  93.86   11   2   72.56( 149)    2   0  |    3   0  |   94.15    7 |   93.97    6 |   92.45    9 |   87.74   22  PAC-12
   8  Miami                   =  93.42   11   3   68.36( 299)    1   2  |    3   3  |   93.71    8 |   93.26    9 |   92.49    8 |   86.95   26  ACC
   9  Kansas                  =  93.33   11   2   78.25(  28)    0   2  |    3   2  |   93.65    9 |   93.40    8 |   91.88   11 |   90.61   11  BIG 12
  10  Florida                 =  92.84   11   2   77.38(  35)    1   2  |    3   2  |   92.84   10 |   92.81   10 |   92.91    6 |   93.99    5  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
  11  Nebraska                =  92.49   12   1   71.67( 181)    0   0  |    1   1  |   92.57   12 |   92.61   11 |   91.98   10 |   89.66   14  BIG TEN
  12  Texas                   =  92.38   13   0   68.81( 284)    1   0  |    4   0  |   92.72   11 |   92.20   14 |   91.24   16 |   91.17    9  SEC
  13  St. John's              =  92.32   12   2   76.86(  39)    2   0  |    3   2  |   92.54   13 |   92.24   13 |   91.49   13 |   91.48    8  BIG EAST
  14  UConn                   =  92.26    9   4   78.48(  26)    2   4  |    3   4  |   92.44   14 |   92.35   12 |   91.35   14 |   89.63   15  BIG EAST
  15  Virginia                =  91.80   12   1   73.16( 125)    1   0  |    3   1  |   91.95   15 |   91.84   15 |   91.07   18 |   90.43   12  ACC
  16  BYU                     =  91.67   11   3   74.35(  91)    0   2  |    1   3  |   91.76   16 |   91.75   16 |   91.16   17 |   86.38   33  BIG 12
  17  Michigan State          =  91.29   12   1   74.25(  94)    2   0  |    4   1  |   91.28   17 |   91.32   17 |   91.26   15 |   93.14    6  BIG TEN
  18  Iowa State              =  91.01   10   3   70.92( 208)    0   1  |    3   2  |   90.91   20 |   90.94   19 |   91.58   12 |   89.46   16  BIG 12
  19  Texas Tech              =  90.96   10   3   72.00( 168)    1   2  |    2   3  |   91.17   18 |   91.06   18 |   89.83   21 |   87.96   21  BIG 12
  20  Gonzaga                 =  90.92    6   5   82.08(  12)    0   3  |    2   5  |   91.13   19 |   90.73   20 |   90.37   20 |   86.49   32  PAC-12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
  21  Ole Miss                =  90.48   13   1   69.10( 271)    1   1  |    2   1  |   90.67   21 |   90.69   21 |   89.24   23 |   86.86   28  SEC
  22  Indiana                 =  90.39   14   0   72.34( 158)    0   0  |    4   0  |   90.61   22 |   90.28   22 |   89.67   22 |   91.00   10  BIG TEN
  23  LSU                     =  89.95   14   0   71.46( 192)    2   0  |    3   0  |   90.24   23 |   90.00   24 |   88.58   25 |   90.02   13  SEC
  24  Michigan                =  89.76    8   5   78.17(  29)    0   2  |    2   3  |   89.41   27 |   90.04   23 |   90.76   19 |   89.15   18  BIG TEN
  25  USC                     =  89.22   13   1   73.94( 102)    1   1  |    1   1  |   89.68   24 |   89.15   25 |   87.40   32 |   86.89   27  BIG TEN
  26  West Virginia           =  89.22   12   2   72.55( 150)    0   2  |    1   2  |   89.57   25 |   89.09   26 |   87.95   27 |   86.79   29  BIG 12
  27  Marquette               =  89.05   10   4   74.15(  96)    0   2  |    0   3  |   89.51   26 |   88.73   27 |   87.70   29 |   81.36   65  BIG EAST
  28  Alabama                 =  88.55    8   5   82.48(   8)    1   3  |    1   5  |   88.56   29 |   88.72   28 |   88.20   26 |   87.45   24  SEC
  29  Texas A&M               =  88.44   12   1   68.55( 295)    0   0  |    3   0  |   88.85   28 |   88.11   29 |   87.27   33 |   87.47   23  SEC
  30  Auburn                  =  88.02    9   4   72.16( 165)    0   1  |    0   2  |   88.16   30 |   88.03   30 |   87.44   31 |   82.97   51  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
  31  Tennessee               =  87.59   10   3   75.08(  71)    2   0  |    2   3  |   87.50   32 |   87.69   31 |   87.79   28 |   88.11   20  SEC
  32  Purdue                  =  87.38    8   6   77.28(  36)    0   2  |    1   3  |   87.19   35 |   87.03   35 |   88.84   24 |   83.77   49  BIG TEN
  33  Baylor                  =  87.24    8   3   75.05(  73)    0   2  |    1   3  |   87.43   33 |   87.44   32 |   86.06   37 |   84.26   46  BIG 12
  34  San Diego State         =  87.23   10   2   74.87(  76)    1   2  |    1   2  |   87.37   34 |   87.31   33 |   86.48   35 |   84.92   38  PAC-12
  35  Oklahoma State          =  87.20   10   3   73.59( 111)    0   0  |    2   2  |   87.67   31 |   86.99   36 |   85.56   40 |   82.48   55  BIG 12
  36  Arkansas                =  87.19    9   4   71.03( 205)    0   4  |    0   4  |   87.08   36 |   87.21   34 |   87.60   30 |   86.73   30  SEC
  37  Louisville              =  86.80    9   4   79.49(  22)    2   2  |    4   3  |   86.98   38 |   86.51   39 |   86.61   34 |   88.35   19  ACC
  38  TCU                     =  86.80   11   2   70.01( 239)    1   0  |    2   2  |   86.99   37 |   86.86   37 |   85.88   38 |   85.83   36  BIG 12
  39  Iowa                    =  86.72    9   4   74.88(  75)    0   2  |    2   3  |   86.82   39 |   86.80   38 |   86.16   36 |   85.39   37  BIG TEN
  40  Cincinnati              =  85.89   12   1   70.33( 225)    0   0  |    0   1  |   85.99   40 |   85.99   40 |   85.26   41 |   86.20   34  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
  41  NC State                =  85.49   10   4   71.14( 201)    0   1  |    2   1  |   85.53   41 |   85.55   41 |   85.22   42 |   83.06   50  ACC
  42  Syracuse                =  85.41   11   2   64.97( 360)    0   2  |    0   2  |   85.46   42 |   85.21   43 |   85.57   39 |   82.14   61  ACC
  43  Ohio State              =  85.30    8   6   75.25(  66)    1   4  |    1   4  |   85.40   43 |   85.31   42 |   84.90   43 |   82.21   59  BIG TEN
  44  Saint Mary's            =  84.76   10   4   75.19(  67)    1   1  |    1   2  |   85.00   44 |   84.66   44 |   83.90   48 |   84.53   42  WCC
  45  SMU                     =  84.66   12   2   69.68( 253)    0   2  |    1   2  |   84.77   45 |   84.28   49 |   84.87   44 |   86.03   35  ACC
  46  Creighton               =  84.34   10   4   80.67(  16)    3   1  |    5   2  |   84.58   46 |   84.17   50 |   83.64   50 |   84.47   43  BIG EAST
  47  Minnesota               =  84.34    9   4   73.47( 116)    0   2  |    2   3  |   84.57   47 |   84.53   45 |   83.01   56 |   81.65   63  BIG TEN
  48  Murray State            =  84.20   13   1   68.14( 308)    0   0  |    0   1  |   84.30   48 |   84.40   47 |   83.37   53 |   81.63   64  MVC
  49  Grand Canyon            =  84.18   11   2   71.58( 187)    0   1  |    0   2  |   84.29   49 |   84.13   51 |   83.78   49 |   84.31   45  MOUNTAIN WEST
  50  Kentucky                =  84.14   11   3   71.79( 177)    1   2  |    2   2  |   84.27   51 |   83.56   54 |   84.67   45 |   87.03   25  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
  51  Saint Louis             =  83.96    9   4   70.18( 232)    0   0  |    0   2  |   84.29   50 |   83.16   59 |   84.00   47 |   82.74   53  A10
  52  Pittsburgh              =  83.88   13   1   71.43( 194)    0   0  |    0   1  |   83.99   52 |   84.50   46 |   82.27   62 |   84.86   39  ACC
  53  North Carolina          =  83.86    9   4   75.05(  72)    0   0  |    1   3  |   83.75   53 |   84.38   48 |   83.37   54 |   83.97   47  ACC
  54  Wisconsin               =  83.67    8   5   74.84(  77)    0   0  |    1   3  |   83.56   55 |   83.46   55 |   84.51   46 |   82.63   54  BIG TEN
  55  Seton Hall              =  83.62   12   2   73.32( 119)    0   1  |    1   2  |   83.68   54 |   83.62   52 |   83.39   51 |   86.54   31  BIG EAST
  56  Virginia Tech           =  83.38   11   3   70.58( 218)    0   1  |    1   3  |   83.48   56 |   83.56   53 |   82.58   58 |   82.88   52  ACC
  57  Wake Forest             =  83.31   10   4   68.62( 293)    0   2  |    0   3  |   83.38   58 |   83.34   57 |   82.98   57 |   80.17   73  ACC
  58  New Mexico              =  83.18   10   3   74.18(  95)    1   0  |    2   0  |   83.27   59 |   83.35   56 |   82.48   60 |   83.96   48  MOUNTAIN WEST
  59  Georgia                 =  83.03   10   3   68.78( 287)    0   1  |    0   2  |   83.01   62 |   82.87   61 |   83.39   52 |   84.55   41  SEC
  60  Xavier                  =  83.02   10   4   73.26( 120)    0   1  |    2   4  |   83.26   60 |   83.25   58 |   81.59   67 |   81.11   66  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
  61  George Washington       =  82.96   11   2   66.70( 337)    1   0  |    1   0  |   83.21   61 |   82.61   67 |   82.56   59 |   80.60   72  A10
  62  Villanova               =  82.92    9   4   76.78(  41)    1   1  |    1   2  |   82.86   63 |   82.88   60 |   83.21   55 |   84.69   40  BIG EAST
  63  Missouri                =  82.91    8   6   72.90( 140)    0   4  |    1   4  |   83.39   57 |   82.65   64 |   81.33   74 |   79.50   77  SEC
  64  VCU                     =  82.62   10   3   68.88( 282)    0   0  |    0   0  |   82.64   67 |   82.64   65 |   82.47   61 |   82.16   60  A10
  65  Mississippi State       =  82.61   10   4   73.10( 132)    0   0  |    0   1  |   82.84   64 |   82.72   62 |   81.43   73 |   79.05   84  SEC
  66  Florida State           =  82.53   10   4   68.67( 292)    0   2  |    0   4  |   82.69   66 |   82.69   63 |   81.56   69 |   80.61   71  ACC
  67  DePaul                  =  82.52    9   4   70.44( 222)    0   1  |    1   2  |   82.70   65 |   82.63   66 |   81.55   71 |   79.65   76  BIG EAST
  68  Notre Dame              =  82.22   11   3   71.56( 189)    0   2  |    2   3  |   82.43   68 |   82.40   68 |   80.99   76 |   82.35   58  ACC
  69  Nevada                  =  82.02   10   2   73.05( 134)    0   0  |    1   0  |   82.10   70 |   82.09   70 |   81.56   70 |   82.47   56  MOUNTAIN WEST
  70  Providence              =  82.00    8   6   76.57(  44)    0   3  |    0   4  |   82.16   69 |   81.86   71 |   81.59   68 |   79.31   80  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
  71  Boise State             =  81.97    8   5   73.69( 107)    0   1  |    0   1  |   81.96   72 |   82.12   69 |   81.75   66 |   79.23   83  PAC-12
  72  Santa Clara             =  81.80   10   5   75.56(  60)    0   0  |    0   2  |   81.74   75 |   81.73   74 |   82.21   63 |   82.35   57  WCC
  73  Wichita State           =  81.78    9   3   71.93( 172)    0   1  |    1   1  |   82.00   71 |   81.76   73 |   80.87   77 |   80.81   67  AMERICAN
  74  California              =  81.76   10   3   68.77( 288)    0   3  |    1   3  |   81.81   73 |   81.77   72 |   81.53   72 |   81.67   62  ACC
  75  Colorado                =  81.68    7   6   73.22( 121)    0   0  |    0   3  |   81.79   74 |   81.36   78 |   81.82   65 |   76.75  104  BIG 12
  76  UCF                     =  81.62    8   6   72.49( 153)    0   2  |    0   2  |   81.55   77 |   81.57   77 |   82.02   64 |   78.17   91  BIG 12
  77  Arizona State           =  81.53   10   3   69.71( 251)    0   1  |    0   1  |   81.58   76 |   81.59   76 |   81.24   75 |   80.73   68  BIG 12
  78  Rutgers                 =  80.78    8   4   69.91( 241)    1   2  |    1   2  |   80.97   79 |   80.94   81 |   79.67   86 |   77.77   94  BIG TEN
  79  Memphis                 =  80.75    8   5   80.21(  17)    1   2  |    2   4  |   81.02   78 |   80.85   82 |   79.37   87 |   79.94   74  AMERICAN
  80  Butler                  =  80.70    8   6   72.08( 166)    0   1  |    0   2  |   80.72   80 |   81.02   79 |   80.07   82 |   76.86  102  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
  81  High Point              =  80.63   13   1   67.10( 330)    0   1  |    0   1  |   80.66   82 |   80.99   80 |   79.81   85 |   84.33   44  BIG SOUTH
  82  Seattle U               =  80.58   10   3   67.99( 312)    0   0  |    0   0  |   80.15   85 |   81.62   75 |   80.52   79 |   76.36  107  WCC
  83  Oregon                  =  80.50    7   5   74.33(  92)    0   4  |    0   4  |   80.70   81 |   80.65   83 |   79.32   88 |   77.73   95  BIG TEN
  84  Tulsa                   =  80.47    8   4   70.14( 235)    0   1  |    0   1  |   80.45   84 |   80.34   85 |   80.82   78 |   78.81   85  AMERICAN
  85  Oregon State            =  80.19   13   2   67.81( 321)    0   0  |    0   0  |   80.45   83 |   80.50   84 |   78.47   94 |   79.46   78  PAC-12
  86  South Florida           =  80.10    9   5   71.43( 195)    0   0  |    0   1  |   80.15   86 |   80.09   86 |   79.93   84 |   79.43   79  AMERICAN
  87  Wyoming                 =  79.89    9   4   70.85( 213)    0   0  |    0   0  |   80.12   87 |   79.80   87 |   79.10   91 |   77.56   98  MOUNTAIN WEST
  88  Stanford                =  79.81   10   4   71.03( 206)    0   0  |    0   1  |   79.80   89 |   79.67   89 |   80.09   81 |   79.78   75  ACC
  89  South Carolina          =  79.70   11   2   67.87( 319)    0   1  |    1   1  |   79.81   88 |   79.72   88 |   79.14   90 |   80.71   69  SEC
  90  Oklahoma                =  79.57    9   5   68.56( 294)    0   0  |    2   2  |   79.42   91 |   79.58   90 |   80.16   80 |   79.29   81  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
  91  Washington              =  79.53    7   6   74.26(  93)    0   3  |    0   4  |   79.46   90 |   79.39   91 |   80.07   83 |   78.70   87  BIG TEN
  92  Davidson                =  79.22   12   2   68.42( 298)    0   0  |    0   0  |   79.31   93 |   79.23   92 |   78.84   92 |   78.57   88  A10
  93  Maryland                =  79.15    6   7   76.17(  50)    0   2  |    1   4  |   79.40   92 |   79.03   93 |   78.31   95 |   74.92  121  BIG TEN
  94  Texas State             =  78.79   13   2   66.67( 338)    0   1  |    0   1  |   79.10   94 |   78.90   94 |   77.28  100 |   76.91  101  PAC-12
  95  Clemson                 =  78.44    7   7   73.92( 104)    0   1  |    0   4  |   78.30   96 |   78.32   96 |   79.24   89 |   78.33   89  ACC
  96  Georgetown              =  78.43    9   5   69.63( 256)    0   3  |    0   3  |   78.50   95 |   78.47   95 |   78.02   96 |   78.73   86  BIG EAST
  97  Akron                   =  77.99    6   3   69.38( 265)    0   0  |    0   0  |   77.88   98 |   77.89   98 |   78.59   93 |   76.94  100  MAC
  98  George Mason            =  77.91   11   2   63.43( 364)    0   0  |    0   0  |   77.99   97 |   77.94   97 |   77.53   99 |   77.61   96  A10
  99  McNeese                 =  77.49    9   2   70.30( 226)    0   0  |    0   0  |   77.40  100 |   77.42  101 |   77.98   97 |   80.69   70  SOUTHLAND
 100  Colorado State          =  77.45    9   5   73.99( 100)    0   1  |    0   1  |   77.38  101 |   77.54   99 |   77.57   98 |   78.30   90  PAC-12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 101  UC Santa Barbara        =  77.32    8   2   68.03( 310)    0   0  |    0   0  |   77.52   99 |   77.51  100 |   76.12  109 |   75.84  112  BIG WEST
 102  Illinois State          =  77.18    6   6   73.43( 117)    0   0  |    0   3  |   77.14  103 |   77.24  103 |   77.25  101 |   75.32  116  MVC
 103  Wright State            =  77.05    7   5   71.61( 185)    0   0  |    0   0  |   77.27  102 |   77.31  102 |   75.61  113 |   74.02  134  HORIZON
 104  Boston College          =  76.92   11   3   65.69( 352)    0   0  |    0   1  |   77.05  104 |   77.00  104 |   76.22  108 |   76.79  103  ACC
 105  UC Irvine               =  76.90    7   3   72.77( 144)    0   0  |    0   0  |   76.87  106 |   76.97  105 |   76.86  103 |   77.32   99  BIG WEST
 106  Sam Houston             =  76.88    5   6   79.59(  20)    0   1  |    0   2  |   76.99  105 |   76.84  106 |   76.43  105 |   75.77  114  CUSA
 107  Miami (OH)              =  76.74    9   2   69.81( 245)    0   0  |    0   0  |   76.76  107 |   76.75  107 |   76.69  104 |   79.25   82  MAC
 108  Dayton                  =  76.27    7   7   70.15( 234)    0   0  |    0   1  |   76.10  111 |   76.31  108 |   76.96  102 |   74.33  128  A10
 109  UNC Wilmington          =  76.27   10   1   68.28( 301)    0   0  |    0   0  |   76.26  109 |   76.30  109 |   76.24  107 |   78.10   92  CAA
 110  Western Kentucky        =  76.26    7   4   73.52( 113)    0   1  |    0   1  |   76.48  108 |   76.27  110 |   75.25  115 |   75.32  117  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 111  Kansas State            =  76.16    7   6   73.92( 105)    0   2  |    1   3  |   76.19  110 |   75.96  112 |   76.43  106 |   76.44  106  BIG 12
 112  UNLV                    =  75.99    7   6   75.70(  59)    0   1  |    0   4  |   76.04  112 |   76.00  111 |   75.77  112 |   76.35  108  MOUNTAIN WEST
 113  Saint Joseph's          =  75.65   10   2   66.41( 343)    0   0  |    0   0  |   75.63  114 |   75.62  113 |   75.79  110 |   78.07   93  A10
 114  Charlotte               =  75.38   11   2   68.90( 280)    0   0  |    0   0  |   75.47  115 |   75.45  115 |   74.86  117 |   77.58   97  AMERICAN
 115  Tennessee Tech          =  75.36    9   3   71.09( 202)    0   2  |    0   2  |   75.95  113 |   74.72  119 |   73.98  127 |   72.57  155  SOCON
 116  Montana State           =  75.30    4   6   77.43(  33)    0   2  |    0   3  |   75.33  116 |   75.53  114 |   74.73  119 |   72.96  146  BIG SKY
 117  Rhode Island            =  75.13   10   2   65.56( 354)    0   0  |    0   0  |   75.27  117 |   75.07  116 |   74.64  120 |   75.81  113  A10
 118  Penn State              =  74.96    9   5   68.75( 291)    0   2  |    0   2  |   75.13  118 |   75.07  117 |   74.00  126 |   75.48  115  BIG TEN
 119  Liberty                 =  74.86    7   4   69.78( 247)    0   0  |    0   0  |   74.81  119 |   74.73  118 |   75.33  114 |   74.55  126  CUSA
 120  Belmont                 =  74.64    7   5   71.94( 171)    0   0  |    0   0  |   74.45  121 |   74.45  122 |   75.79  111 |   76.47  105  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 121  St. Bonaventure         =  74.61    9   4   66.75( 336)    0   0  |    0   0  |   74.74  120 |   74.69  120 |   73.88  128 |   74.03  133  A10
 122  Stephen F. Austin       =  74.52    6   5   71.17( 199)    0   0  |    0   1  |   74.45  122 |   74.46  121 |   74.90  116 |   74.89  122  SOUTHLAND
 123  Pacific                 =  74.35    8   5   69.57( 258)    0   0  |    0   0  |   74.28  123 |   74.30  123 |   74.75  118 |   74.33  129  WCC
 124  Arkansas State          =  74.10   10   3   66.07( 345)    0   0  |    0   1  |   73.94  127 |   74.25  124 |   74.47  123 |   74.96  120  SUN BELT
 125  Northwestern            =  74.06    6   7   74.51(  86)    0   2  |    0   3  |   73.93  128 |   74.03  125 |   74.63  121 |   76.10  110  BIG TEN
 126  Kennesaw State          =  74.06    7   3   69.00( 277)    0   0  |    0   1  |   74.04  125 |   73.87  126 |   74.47  122 |   74.70  124  CUSA
 127  Cal State Fullerton     =  73.89    6   4   72.89( 141)    0   2  |    0   3  |   74.05  124 |   73.73  129 |   73.48  131 |   73.60  140  BIG WEST
 128  Richmond                =  73.83    8   5   69.81( 244)    0   0  |    0   0  |   73.98  126 |   73.74  128 |   73.38  132 |   73.40  142  A10
 129  St. Thomas              =  73.70    7   8   69.69( 252)    0   0  |    0   1  |   73.68  132 |   73.53  134 |   74.09  125 |   70.85  179  SUMMIT
 130  UIC                     =  73.69    8   4   66.60( 341)    0   0  |    0   1  |   73.58  134 |   73.58  131 |   74.34  124 |   74.59  125  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 131  Furman                  =  73.68    9   3   67.82( 320)    0   0  |    0   0  |   73.74  130 |   73.77  127 |   73.22  135 |   73.63  139  SOCON
 132  James Madison           =  73.62    9   4   68.24( 303)    0   0  |    0   1  |   73.81  129 |   73.58  132 |   72.88  140 |   72.77  151  SUN BELT
 133  San Diego               =  73.49    9   4   70.87( 211)    0   1  |    0   1  |   73.72  131 |   73.59  130 |   72.35  150 |   74.47  127  WCC
 134  App State               =  73.48    7   5   73.67( 110)    0   0  |    0   2  |   73.59  133 |   73.55  133 |   72.84  141 |   73.93  136  SUN BELT
 135  Loyola Chicago          =  73.32    7   5   71.46( 193)    0   0  |    0   0  |   73.46  135 |   73.47  135 |   72.43  149 |   71.41  170  A10
 136  Portland State          =  73.22    5   5   76.44(  46)    0   0  |    0   1  |   73.18  136 |   73.30  136 |   73.26  134 |   73.89  137  BIG SKY
 137  Southern Illinois       =  73.08    6   6   69.03( 273)    0   0  |    0   0  |   73.02  138 |   73.00  138 |   73.48  130 |   71.33  171  MVC
 138  Fordham                 =  73.04   10   2   65.26( 357)    0   1  |    0   1  |   73.05  137 |   73.15  137 |   72.79  142 |   75.97  111  A10
 139  San Francisco           =  72.96    8   6   71.66( 183)    0   0  |    0   0  |   72.92  139 |   72.89  140 |   73.28  133 |   74.31  130  WCC
 140  Hawai'i                 =  72.78    6   4   67.92( 314)    0   0  |    0   0  |   72.62  146 |   72.74  142 |   73.51  129 |   73.73  138  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 141  Washington State        =  72.77    5  10   76.64(  43)    0   2  |    0   3  |   72.76  141 |   72.92  139 |   72.51  146 |   71.48  167  PAC-12
 142  Pennsylvania            =  72.70    8   4   68.25( 302)    0   1  |    0   1  |   72.65  144 |   72.65  144 |   73.02  137 |   74.04  132  IVY
 143  Marshall                =  72.65    6   6   69.31( 267)    0   0  |    0   1  |   72.78  140 |   72.81  141 |   71.81  156 |   69.89  201  SUN BELT
 144  North Texas             =  72.62    7   5   69.72( 250)    0   0  |    0   0  |   72.64  145 |   72.66  143 |   72.43  148 |   72.86  147  AMERICAN
 145  Central Arkansas        =  72.57    7   4   76.76(  42)    0   2  |    0   4  |   72.73  142 |   72.59  146 |   71.86  155 |   76.21  109  UAC
 146  Old Dominion            =  72.50    9   4   69.62( 257)    0   1  |    0   1  |   72.73  143 |   72.49  148 |   71.53  164 |   73.13  144  SUN BELT
 147  Utah Valley             =  72.49    5   5   72.50( 152)    0   0  |    0   0  |   72.42  148 |   72.43  150 |   72.89  139 |   74.98  119  BIG WEST
 148  William & Mary          =  72.44    6   5   73.50( 115)    0   2  |    0   2  |   72.34  150 |   72.59  145 |   72.60  144 |   73.98  135  CAA
 149  Siena                   =  72.40   10   4   69.85( 243)    0   1  |    0   1  |   72.38  149 |   72.48  149 |   72.34  151 |   74.85  123  METRO
 150  Towson                  =  72.40    6   6   71.66( 184)    0   0  |    0   0  |   72.49  147 |   72.13  153 |   72.47  147 |   72.07  159  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 151  Temple                  =  72.33    7   6   71.16( 200)    0   0  |    0   0  |   72.14  152 |   72.38  151 |   73.07  136 |   72.70  152  AMERICAN
 152  Valparaiso              =  72.27    7   4   68.23( 304)    0   0  |    1   0  |   72.32  151 |   72.20  152 |   72.14  152 |   73.58  141  MVC
 153  Kent State              =  72.20    8   3   70.20( 231)    0   0  |    0   0  |   71.93  153 |   72.56  147 |   72.69  143 |   74.98  118  MAC
 154  Yale                    =  71.99    5   6   73.69( 108)    0   0  |    0   1  |   71.82  154 |   71.87  154 |   72.97  138 |   74.25  131  IVY
 155  Tennessee State         =  71.65    4   4   73.51( 114)    0   0  |    0   3  |   71.65  155 |   71.63  155 |   71.69  159 |   70.91  177  OVC
 156  San José State          =  71.62    8   5   67.87( 318)    0   0  |    0   0  |   71.58  156 |   71.62  156 |   71.79  157 |   71.58  165  MOUNTAIN WEST
 157  Florida Atlantic        =  71.54    5   6   73.13( 127)    0   0  |    0   0  |   71.54  157 |   71.52  157 |   71.56  162 |   73.02  145  AMERICAN
 158  Utah                    =  71.49    7   6   68.44( 296)    0   0  |    0   1  |   71.40  159 |   71.40  158 |   72.03  153 |   72.59  154  BIG 12
 159  Campbell                =  71.37    6   8   75.18(  68)    0   1  |    0   2  |   71.31  160 |   71.36  160 |   71.64  161 |   71.20  172  CAA
 160  Rice                    =  71.32    7   5   70.42( 223)    0   0  |    0   0  |   71.42  158 |   71.39  159 |   70.80  179 |   71.04  175  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 161  Charleston              =  71.27    5   6   72.04( 167)    0   0  |    0   0  |   71.27  162 |   71.31  161 |   71.21  167 |   71.43  169  CAA
 162  Ohio                    =  71.27    8   3   68.01( 311)    0   0  |    0   1  |   71.28  161 |   71.29  162 |   71.17  168 |   72.46  156  MAC
 163  Idaho                   =  71.20    2   8   74.47(  88)    0   0  |    0   0  |   71.06  168 |   71.12  164 |   71.95  154 |   68.32  222  BIG SKY
 164  Drake                   =  71.15    7   6   69.24( 268)    0   1  |    0   1  |   71.08  166 |   71.14  163 |   71.48  165 |   70.80  181  MVC
 165  Florida International   =  71.08    7   4   68.78( 286)    0   0  |    0   0  |   71.08  165 |   70.84  173 |   71.55  163 |   72.30  157  CUSA
 166  Middle Tennessee        =  71.07    6   5   72.94( 138)    0   1  |    0   2  |   70.99  172 |   70.91  171 |   71.75  158 |   73.24  143  CUSA
 167  Georgia Tech            =  71.07    8   6   66.06( 347)    0   1  |    0   2  |   71.00  171 |   71.11  165 |   71.30  166 |   71.44  168  ACC
 168  South Dakota State      =  71.01    8   4   67.78( 322)    0   0  |    0   0  |   71.06  167 |   71.04  166 |   70.72  181 |   72.03  160  SUMMIT
 169  Pepperdine              =  70.98    8   4   67.39( 328)    0   0  |    0   0  |   71.04  169 |   71.03  167 |   70.60  185 |   70.01  193  WCC
 170  Columbia                =  70.97    8   4   64.92( 361)    0   1  |    0   1  |   71.16  164 |   70.64  182 |   70.73  180 |   71.51  166  IVY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 171  UT Martin               =  70.95    5   7   73.18( 124)    0   0  |    0   0  |   71.17  163 |   70.96  169 |   69.99  194 |   69.50  211  OVC
 172  Toledo                  =  70.93    6   6   71.87( 174)    0   1  |    0   1  |   70.85  174 |   71.00  168 |   71.16  169 |   72.84  148  MAC
 173  UT Rio Grande Valley    =  70.93    5   6   71.85( 175)    0   0  |    0   0  |   70.80  176 |   70.83  174 |   71.65  160 |   71.80  161  SOUTHLAND
 174  Texas A&M-Corpus Christ =  70.92    5   6   74.91(  74)    0   0  |    0   0  |   70.89  173 |   70.88  172 |   71.11  170 |   71.71  162  SOUTHLAND
 175  Northern Iowa           =  70.88    4   8   74.12(  97)    0   2  |    0   2  |   70.56  186 |   70.73  178 |   72.54  145 |   72.77  150  MVC
 176  Lamar                   =  70.81    5   6   69.10( 272)    0   0  |    0   0  |   71.04  170 |   70.60  184 |   70.25  189 |   68.26  223  SOUTHLAND
 177  Bowling Green           =  70.79    5   6   69.75( 248)    0   1  |    0   1  |   70.67  182 |   70.92  170 |   71.08  172 |   70.51  183  MAC
 178  Boston University       =  70.75    8   4   69.11( 270)    0   0  |    0   0  |   70.81  175 |   70.68  181 |   70.59  186 |   71.07  173  PATRIOT
 179  Duquesne                =  70.73    7   5   63.34( 365)    0   0  |    0   0  |   70.68  181 |   70.73  177 |   70.94  177 |   70.46  185  A10
 180  Cal State Northridge    =  70.66    5   5   70.14( 236)    0   0  |    0   0  |   70.58  185 |   70.63  183 |   71.07  173 |   70.80  180  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 181  Cornell                 =  70.64    5   6   69.46( 262)    0   0  |    0   1  |   70.59  184 |   70.53  186 |   71.05  174 |   69.95  198  IVY
 182  Bethune-Cookman         =  70.63    1  11   84.65(   5)    0   2  |    0   6  |   70.71  179 |   70.69  180 |   70.16  191 |   65.57  267  SWAC
 183  Colgate                 =  70.62    5   7   75.28(  65)    0   1  |    0   2  |   70.76  177 |   70.25  191 |   70.70  182 |   69.99  195  PATRIOT
 184  Delaware                =  70.62    6   5   72.29( 161)    0   1  |    0   1  |   70.75  178 |   70.70  179 |   69.90  195 |   70.03  192  CUSA
 185  Stony Brook             =  70.60    7   4   65.90( 349)    0   0  |    0   1  |   70.60  183 |   70.60  185 |   70.57  187 |   69.93  200  CAA
 186  Western Michigan        =  70.52    6   4   70.24( 229)    0   1  |    0   1  |   70.70  180 |   70.75  176 |   69.34  201 |   69.95  197  MAC
 187  Fresno State            =  70.51    8   5   67.47( 326)    0   0  |    0   0  |   70.29  190 |   70.78  175 |   70.94  176 |   72.81  149  PAC-12
 188  Louisiana Tech          =  70.46    8   5   69.02( 276)    0   1  |    0   1  |   70.47  187 |   70.46  187 |   70.44  188 |   72.59  153  SUN BELT
 189  East Tennessee State    =  70.44    8   5   67.90( 315)    0   0  |    0   1  |   70.41  188 |   70.42  188 |   70.62  184 |   72.12  158  SOCON
 190  Eastern Michigan        =  70.25    6   5   70.56( 219)    0   0  |    0   1  |   70.31  189 |   70.14  192 |   70.15  192 |   70.40  186  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 191  New Mexico State        =  70.21    2   8   76.23(  47)    0   1  |    0   3  |   70.11  193 |   70.11  193 |   70.82  178 |   67.85  228  CUSA
 192  Hofstra                 =  70.20    3   9   72.90( 139)    0   1  |    0   3  |   69.92  196 |   70.40  189 |   71.04  175 |   69.20  214  CAA
 193  UTEP                    =  70.16    7   4   66.61( 340)    0   0  |    0   0  |   70.24  191 |   70.34  190 |   69.52  200 |   69.69  205  MOUNTAIN WEST
 194  Loyola Marymount        =  70.14    6   8   69.50( 260)    0   0  |    0   0  |   70.16  192 |   70.05  194 |   70.24  190 |   69.81  203  WCC
 195  UAB                     =  70.10    6   7   69.20( 269)    0   0  |    0   0  |   70.02  194 |   69.98  198 |   70.70  183 |   71.66  164  AMERICAN
 196  UC Davis                =  70.00    7   5   65.73( 351)    0   0  |    0   0  |   69.74  199 |   70.01  196 |   71.09  171 |   69.83  202  MOUNTAIN WEST
 197  Massachusetts           =  69.96    6   5   68.30( 300)    0   0  |    0   0  |   69.98  195 |   70.02  195 |   69.76  198 |   70.08  190  MAC
 198  Princeton               =  69.71    6   6   71.56( 188)    0   0  |    0   0  |   69.80  197 |   69.80  199 |   69.16  205 |   69.53  210  IVY
 199  Queens University       =  69.69    8   8   73.20( 123)    0   3  |    0   5  |   69.46  202 |   69.99  197 |   70.15  193 |   71.69  163  ATLANTIC SUN
 200  Mercer                  =  69.63    5   8   76.51(  45)    0   0  |    0   1  |   69.62  200 |   69.58  200 |   69.79  197 |   70.76  182  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 201  Houston Christian       =  69.50    7   4   65.62( 353)    0   0  |    0   1  |   69.54  201 |   69.52  202 |   69.26  202 |   67.92  226  SOUTHLAND
 202  Northern Illinois       =  69.48    8   5   72.20( 163)    0   1  |    0   2  |   69.76  198 |   69.58  201 |   68.11  224 |   69.47  212  HORIZON
 203  Buffalo                 =  69.19    3   8   73.53( 112)    0   0  |    0   0  |   69.12  203 |   69.14  203 |   69.58  199 |   67.62  232  MAC
 204  Merrimack               =  69.19    5   8   70.11( 237)    0   2  |    0   2  |   69.09  204 |   69.07  204 |   69.87  196 |   67.79  230  METRO
 205  Florida Gulf Coast      =  68.95    4   8   70.93( 207)    0   0  |    0   0  |   69.07  205 |   68.82  206 |   68.69  211 |   65.96  261  ATLANTIC SUN
 206  Portland                =  68.78    5   8   72.32( 160)    0   0  |    0   0  |   68.69  209 |   68.78  207 |   69.17  203 |   69.53  209  WCC
 207  Denver                  =  68.77    4   9   73.21( 122)    0   1  |    0   1  |   68.84  206 |   68.72  209 |   68.57  217 |   66.85  249  WCC
 208  American University     =  68.75    6   7   72.61( 147)    0   0  |    0   1  |   68.83  207 |   68.73  208 |   68.42  221 |   68.90  217  PATRIOT
 209  Cal Poly                =  68.72    2   8   78.85(  24)    0   1  |    0   2  |   68.69  210 |   68.71  210 |   68.85  209 |   67.49  235  BIG WEST
 210  UT Arlington            =  68.62    4   6   72.40( 155)    0   0  |    0   1  |   68.47  211 |   69.06  205 |   68.48  218 |   70.51  184  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 211  Elon                    =  68.61    5   7   72.71( 145)    0   0  |    0   1  |   68.74  208 |   68.63  212 |   67.99  228 |   68.46  221  CAA
 212  Eastern Washington      =  68.48    2   9   78.00(  30)    0   0  |    0   0  |   68.24  214 |   68.67  211 |   69.16  204 |   69.16  215  BIG SKY
 213  Tulane                  =  68.48    6   7   67.01( 332)    0   0  |    0   0  |   68.46  212 |   68.41  216 |   68.67  213 |   66.80  251  AMERICAN
 214  Samford                 =  68.47    5   5   70.88( 210)    0   0  |    0   0  |   68.45  213 |   68.45  213 |   68.57  216 |   69.77  204  SOCON
 215  Jacksonville State      =  68.33    6   6   70.49( 221)    0   1  |    0   1  |   68.21  216 |   68.29  217 |   68.92  207 |   70.89  178  CUSA
 216  Green Bay               =  68.31    4   8   72.32( 159)    0   0  |    0   1  |   68.22  215 |   68.45  215 |   68.47  219 |   67.42  237  HORIZON
 217  Northwestern State      =  68.21    4   7   75.12(  69)    0   0  |    0   3  |   68.14  218 |   68.15  220 |   68.60  214 |   67.46  236  SOUTHLAND
 218  Howard                  =  68.10    7   7   68.15( 307)    0   0  |    0   0  |   67.97  221 |   68.45  214 |   68.06  226 |   69.56  207  MEAC
 219  Northern Arizona        =  68.08    2   8   82.17(  11)    0   2  |    0   4  |   68.21  217 |   68.18  218 |   67.36  238 |   65.07  278  BIG SKY
 220  Georgia State           =  68.04    4   9   69.68( 254)    0   0  |    0   0  |   68.12  219 |   68.17  219 |   67.45  236 |   63.03  309  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 221  Northeastern            =  67.98    5   9   74.65(  79)    0   1  |    0   1  |   68.03  220 |   67.97  222 |   67.75  233 |   67.22  243  CAA
 222  Western Carolina        =  67.88    3   7   76.90(  38)    0   1  |    0   1  |   67.81  223 |   68.01  221 |   67.90  230 |   67.85  227  SOCON
 223  Utah Tech               =  67.76    4   7   76.11(  52)    0   1  |    0   1  |   67.64  225 |   67.68  227 |   68.46  220 |   69.95  199  BIG SKY
 224  Cal State Bakersfield   =  67.74    5   5   70.28( 227)    0   0  |    0   0  |   67.89  222 |   67.90  223 |   66.79  246 |   65.55  268  BIG WEST
 225  UC San Diego            =  67.68    3   7   72.98( 137)    0   1  |    0   1  |   67.46  229 |   67.61  228 |   68.72  210 |   69.98  196  BIG WEST
 226  Youngstown State        =  67.65    5   6   74.56(  85)    0   1  |    0   3  |   67.55  227 |   67.69  226 |   68.03  227 |   71.05  174  HORIZON
 227  Oral Roberts            =  67.64    4   6   75.74(  58)    0   0  |    0   3  |   67.72  224 |   67.79  224 |   67.04  243 |   67.81  229  SUMMIT
 228  Vermont                 =  67.54    4  10   70.01( 238)    0   1  |    0   1  |   67.55  228 |   67.10  235 |   68.32  222 |   64.89  281  AM. EAST
 229  Montana                 =  67.53    3   7   76.03(  54)    0   1  |    0   1  |   67.34  232 |   67.76  225 |   67.92  229 |   69.09  216  BIG SKY
 230  Evansville              =  67.52    5   6   70.38( 224)    0   0  |    0   0  |   67.62  226 |   67.51  229 |   67.07  242 |   66.95  248  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 231  Harvard                 =  67.51    1  10   72.84( 143)    0   1  |    0   2  |   67.40  231 |   67.38  231 |   68.27  223 |   64.83  287  IVY
 232  Austin Peay             =  67.47    2   8   73.12( 128)    0   0  |    0   0  |   67.40  230 |   67.43  230 |   67.79  232 |   66.79  252  UAC
 233  Northern Colorado       =  67.34    3   7   73.85( 106)    0   1  |    0   1  |   66.99  238 |   67.15  234 |   69.14  206 |   70.20  188  BIG SKY
 234  North Dakota State      =  67.33    3  12   74.37(  90)    0   0  |    0   1  |   67.10  233 |   67.17  232 |   68.58  215 |   67.07  244  SUMMIT
 235  Presbyterian            =  67.12    4   8   74.39(  89)    0   0  |    0   1  |   67.04  234 |   66.95  239 |   67.79  231 |   67.25  241  BIG SOUTH
 236  La Salle                =  67.11    6   6   70.82( 215)    0   2  |    0   2  |   67.03  235 |   67.06  236 |   67.55  235 |   70.30  187  A10
 237  Abilene Christian       =  67.09    4   6   71.32( 196)    0   0  |    0   0  |   67.00  237 |   66.98  238 |   67.63  234 |   67.58  233  UAC
 238  Bradley                 =  67.08    2   9   70.17( 233)    0   0  |    0   0  |   66.82  241 |   66.82  242 |   68.67  212 |   66.97  247  MVC
 239  Long Beach State        =  67.03    4   8   74.63(  81)    0   1  |    0   1  |   67.02  236 |   67.02  237 |   67.09  241 |   68.47  220  BIG WEST
 240  Coastal Carolina        =  66.97    6   7   71.21( 197)    0   1  |    0   2  |   66.63  243 |   67.16  233 |   68.08  225 |   68.64  219  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 241  Dartmouth               =  66.92    4   6   67.45( 327)    0   0  |    0   0  |   66.83  240 |   66.87  241 |   67.39  237 |   64.90  280  IVY
 242  Radford                 =  66.82    4   8   74.10(  98)    0   0  |    0   1  |   66.90  239 |   66.94  240 |   66.29  256 |   67.34  239  BIG SOUTH
 243  Iona                    =  66.76    6   8   67.97( 313)    0   1  |    0   2  |   66.67  242 |   66.64  247 |   67.36  239 |   66.64  256  METRO
 244  Troy                    =  66.73    4   8   69.63( 255)    0   0  |    0   1  |   66.63  245 |   66.63  248 |   67.33  240 |   68.01  224  SUN BELT
 245  Bellarmine              =  66.66    6   7   72.98( 136)    0   2  |    0   2  |   66.63  244 |   66.66  245 |   66.79  245 |   68.68  218  ATLANTIC SUN
 246  Drexel                  =  66.65    7   6   67.87( 317)    0   1  |    0   1  |   66.63  246 |   66.67  244 |   66.72  247 |   69.99  194  CAA
 247  California Baptist      =  66.58    5   7   70.83( 214)    0   0  |    0   1  |   66.01  252 |   66.64  246 |   68.92  208 |   71.01  176  BIG WEST
 248  Tarleton State          =  66.46    6   5   69.34( 266)    0   1  |    0   1  |   66.32  248 |   66.69  243 |   66.65  249 |   70.13  189  UAC
 249  Chattanooga             =  66.39    5   6   65.74( 350)    0   0  |    0   1  |   66.56  247 |   66.59  249 |   65.25  269 |   64.69  288  SOCON
 250  UC Riverside            =  66.29    2   8   74.51(  87)    0   1  |    0   1  |   66.31  249 |   66.35  250 |   66.09  259 |   65.45  271  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 251  Monmouth                =  66.23    2  12   74.58(  84)    0   1  |    0   2  |   66.15  251 |   66.20  251 |   66.60  251 |   65.58  266  CAA
 252  Sacramento State        =  66.11    1   8   74.59(  83)    0   0  |    0   0  |   66.18  250 |   65.68  261 |   66.63  250 |   64.31  293  BIG WEST
 253  South Dakota            =  66.07    5   8   67.88( 316)    0   1  |    0   1  |   65.99  253 |   66.05  252 |   66.45  252 |   65.54  269  SUMMIT
 254  Charleston Southern     =  65.97    4   9   69.89( 242)    0   0  |    0   0  |   65.93  254 |   65.95  254 |   66.20  258 |   65.40  273  BIG SOUTH
 255  Indiana State           =  65.91    3   9   71.67( 182)    0   1  |    0   2  |   65.84  255 |   65.81  258 |   66.42  253 |   65.40  272  MVC
 256  Longwood                =  65.86    6   7   68.13( 309)    0   0  |    0   0  |   65.84  256 |   65.85  256 |   65.99  260 |   66.70  254  BIG SOUTH
 257  IU Indianapolis         =  65.77    6   6   68.19( 306)    0   0  |    0   0  |   65.77  258 |   65.78  260 |   65.75  263 |   65.97  260  HORIZON
 258  Milwaukee               =  65.66    1  12   79.94(  18)    0   3  |    0   4  |   65.70  259 |   65.79  259 |   65.27  268 |   63.23  306  HORIZON
 259  South Alabama           =  65.65    6   7   69.45( 263)    0   0  |    0   1  |   65.56  260 |   65.97  253 |   65.43  266 |   69.33  213  SUN BELT
 260  UMass Lowell            =  65.63    6   7   69.54( 259)    0   0  |    0   1  |   65.79  257 |   65.92  255 |   64.41  284 |   65.74  263  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 261  Oakland                 =  65.57    1  13   84.55(   7)    0   3  |    0   6  |   65.33  261 |   65.52  264 |   66.68  248 |   67.25  242  HORIZON
 262  Fairfield               =  65.53    8   4   65.10( 358)    0   0  |    0   0  |   65.31  262 |   65.57  262 |   66.41  254 |   69.61  206  METRO
 263  Lipscomb                =  65.35    3  11   73.08( 133)    0   0  |    0   4  |   65.30  263 |   65.30  265 |   65.65  264 |   64.87  283  ATLANTIC SUN
 264  Northern Kentucky       =  65.29    6   6   69.02( 275)    0   0  |    0   1  |   64.69  273 |   65.84  257 |   66.84  244 |   70.03  191  HORIZON
 265  Omaha                   =  65.28    3   9   73.94( 103)    0   3  |    0   3  |   65.06  266 |   65.54  263 |   65.76  262 |   65.52  270  SUMMIT
 266  Wofford                 =  65.07    4   8   70.64( 217)    0   0  |    0   1  |   64.92  268 |   65.08  267 |   65.64  265 |   66.41  259  SOCON
 267  Louisiana               =  65.07    2   9   73.13( 126)    0   2  |    0   2  |   65.08  265 |   65.02  269 |   65.11  270 |   61.72  329  SUN BELT
 268  Marist                  =  65.05    3   8   68.76( 290)    0   0  |    0   2  |   64.88  269 |   64.84  271 |   66.21  257 |   65.13  276  METRO
 269  Grambling               =  65.05    5   6   72.87( 142)    0   2  |    0   3  |   65.09  264 |   65.03  268 |   64.91  272 |   67.37  238  SWAC
 270  Missouri State          =  65.04    2   7   71.48( 191)    0   1  |    0   1  |   64.75  271 |   65.28  266 |   65.80  261 |   66.68  255  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 271  East Carolina           =  64.94    4   8   66.46( 342)    0   0  |    0   0  |   64.96  267 |   64.95  270 |   64.86  273 |   64.10  297  AMERICAN
 272  Winthrop                =  64.92    1  11   72.28( 162)    0   2  |    0   2  |   64.65  274 |   64.81  273 |   66.31  255 |   63.71  299  BIG SOUTH
 273  SIU Edwardsville        =  64.83    3   8   69.80( 246)    0   1  |    0   1  |   64.78  270 |   64.67  277 |   65.35  267 |   64.10  296  OVC
 274  Georgia Southern        =  64.74    4  10   69.49( 261)    0   0  |    0   0  |   64.64  276 |   64.81  272 |   65.05  271 |   65.28  275  SUN BELT
 275  Southern Miss           =  64.66    4   9   72.57( 148)    0   2  |    0   2  |   64.62  277 |   64.78  276 |   64.57  278 |   67.02  245  SUN BELT
 276  Central Michigan        =  64.64    3   8   75.42(  62)    0   0  |    0   1  |   64.64  275 |   64.80  274 |   64.34  286 |   66.73  253  MAC
 277  North Florida           =  64.58    6   6   71.71( 179)    0   2  |    0   3  |   64.70  272 |   64.19  281 |   64.84  274 |   66.82  250  ATLANTIC SUN
 278  Idaho State             =  64.56    2   9   75.54(  61)    0   1  |    0   1  |   64.43  278 |   64.79  275 |   64.69  275 |   65.38  274  BIG SKY
 279  UNC Greensboro          =  64.31    2   9   73.67( 109)    0   0  |    0   1  |   64.30  279 |   64.32  279 |   64.34  285 |   61.80  327  SOCON
 280  North Dakota            =  64.12    6   8   71.59( 186)    0   0  |    0   1  |   63.99  282 |   64.48  278 |   64.04  290 |   67.70  231  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 281  Kansas City             =  64.11    7   7   65.91( 348)    0   0  |    0   1  |   64.29  280 |   64.23  280 |   63.10  304 |   62.61  316  SUMMIT
 282  North Carolina A&T      =  64.11    4   6   67.02( 331)    0   0  |    0   0  |   64.18  281 |   64.01  283 |   64.01  291 |   64.41  290  CAA
 283  Long Island University  =  64.01    2  12   76.84(  40)    0   0  |    0   2  |   63.95  285 |   63.89  287 |   64.52  282 |   65.60  265  NEC
 284  SE Louisiana            =  64.01    6   9   76.21(  48)    0   1  |    0   3  |   63.88  288 |   64.03  282 |   64.54  280 |   69.55  208  SOUTHLAND
 285  Little Rock             =  63.92    3   9   73.12( 129)    0   0  |    0   0  |   63.96  283 |   63.97  284 |   63.69  296 |   63.31  302  UAC
 286  Lindenwood              =  63.92    2   9   72.36( 157)    0   1  |    0   2  |   63.95  284 |   63.55  290 |   64.49  283 |   63.12  308  OVC
 287  Air Force               =  63.92    7   5   64.66( 362)    0   0  |    0   0  |   63.93  286 |   63.77  288 |   64.13  288 |   64.86  284  MOUNTAIN WEST
 288  Jacksonville            =  63.90    1  10   81.42(  14)    0   3  |    0   3  |   63.89  287 |   63.95  285 |   63.87  293 |   61.99  323  ATLANTIC SUN
 289  Southeast Missouri Stat =  63.75    3   8   73.11( 130)    0   0  |    0   0  |   63.65  289 |   63.57  289 |   64.53  281 |   65.62  264  OVC
 290  Brown                   =  63.56    4   8   66.07( 346)    0   0  |    0   0  |   63.47  290 |   63.42  291 |   64.23  287 |   62.68  314  IVY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 291  UNC Asheville           =  63.47    3  10   71.20( 198)    0   0  |    0   0  |   63.18  296 |   63.93  286 |   63.83  294 |   64.36  291  BIG SOUTH
 292  LSU New Orleans         =  63.37    1  10   72.18( 164)    0   3  |    0   3  |   63.18  297 |   63.15  293 |   64.60  276 |   63.25  305  SOUTHLAND
 293  Ball State              =  63.32    2   8   72.54( 151)    0   0  |    0   1  |   63.30  292 |   63.27  292 |   63.53  299 |   63.13  307  MAC
 294  Morehead State          =  63.23    4   8   71.08( 203)    0   0  |    0   2  |   63.22  294 |   62.53  307 |   64.56  279 |   64.84  285  OVC
 295  Weber State             =  63.22    3   9   75.37(  63)    0   2  |    0   2  |   63.00  299 |   63.02  295 |   64.58  277 |   67.95  225  BIG SKY
 296  East Texas A&M          =  63.16    3   9   75.35(  64)    0   0  |    0   0  |   63.26  293 |   63.08  294 |   62.85  311 |   66.44  258  SOUTHLAND
 297  Lehigh                  =  63.12    4   7   69.03( 274)    0   0  |    0   1  |   63.34  291 |   62.53  308 |   63.25  303 |   64.36  292  PATRIOT
 298  Lafayette               =  63.02    3   9   70.87( 212)    0   0  |    0   1  |   63.13  298 |   62.98  296 |   62.63  314 |   61.48  331  PATRIOT
 299  Eastern Kentucky        =  62.99    2   8   71.54( 190)    0   0  |    0   1  |   63.20  295 |   62.57  305 |   62.86  310 |   63.34  301  UAC
 300  Incarnate Word          =  62.97    1  13   78.90(  23)    0   3  |    0   5  |   62.80  300 |   62.75  300 |   64.10  289 |   61.80  326  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 301  Southern Utah           =  62.84    0  11   76.13(  51)    0   1  |    0   1  |   62.70  303 |   62.73  302 |   63.69  295 |   60.90  338  BIG SKY
 302  Stetson                 =  62.78    1  11   81.83(  13)    0   1  |    0   4  |   62.75  302 |   62.74  301 |   63.02  308 |   62.13  321  ATLANTIC SUN
 303  Mercyhurst              =  62.73    5   8   74.68(  78)    0   0  |    0   3  |   62.61  304 |   62.57  304 |   63.55  298 |   66.98  246  NEC
 304  Bryant                  =  62.71    4   9   72.43( 154)    0   0  |    0   1  |   62.79  301 |   62.80  298 |   62.24  317 |   62.89  310  AM. EAST
 305  Robert Morris           =  62.56    2  11   71.99( 169)    0   0  |    0   1  |   62.23  308 |   62.79  299 |   63.57  297 |   64.83  286  HORIZON
 306  Le Moyne                =  62.49    3  10   71.84( 176)    0   1  |    0   2  |   62.38  305 |   62.34  310 |   63.28  302 |   62.25  318  NEC
 307  Purdue Fort Wayne       =  62.45    4   7   68.77( 289)    0   0  |    0   0  |   62.32  306 |   62.44  309 |   63.03  305 |   65.85  262  HORIZON
 308  Stonehill               =  62.44    3   8   74.62(  82)    0   1  |    0   1  |   62.26  307 |   62.56  306 |   63.02  306 |   62.88  311  NEC
 309  Quinnipiac              =  62.40    3   9   70.25( 228)    0   2  |    0   2  |   62.14  309 |   62.89  297 |   62.60  315 |   64.58  289  METRO
 310  Fairleigh Dickinson     =  62.28    6   6   74.64(  80)    0   3  |    0   3  |   62.07  311 |   62.63  303 |   62.50  316 |   67.56  234  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 311  Nicholls                =  62.20    2  10   71.78( 178)    0   1  |    0   1  |   62.08  310 |   62.09  311 |   62.92  309 |   63.88  298  SOUTHLAND
 312  Saint Peter's           =  62.06    2   9   68.95( 278)    0   0  |    0   0  |   61.85  313 |   61.82  313 |   63.45  300 |   62.22  319  METRO
 313  Bucknell                =  61.98    4   9   73.10( 131)    0   1  |    0   1  |   61.88  312 |   61.83  312 |   62.70  313 |   64.87  282  PATRIOT
 314  Manhattan               =  61.87    6   7   65.00( 359)    0   1  |    0   2  |   61.75  315 |   61.62  316 |   62.82  312 |   63.29  304  METRO
 315  Wagner                  =  61.83    2   9   82.23(   9)    0   3  |    0   4  |   61.82  314 |   61.74  314 |   62.06  319 |   63.53  300  NEC
 316  Navy                    =  61.79    5   7   65.40( 355)    0   0  |    0   0  |   61.31  317 |   61.72  315 |   64.01  292 |   67.31  240  PATRIOT
 317  UMBC                    =  61.69    4   9   72.39( 156)    0   0  |    0   3  |   61.49  316 |   61.44  319 |   63.02  307 |   66.48  257  AM. EAST
 318  Hampton                 =  61.39    2   9   69.95( 240)    0   0  |    0   0  |   61.26  319 |   61.33  320 |   62.10  318 |   62.04  322  CAA
 319  Southern Indiana        =  61.28    2   9   70.90( 209)    0   2  |    0   2  |   61.27  318 |   61.25  321 |   61.36  325 |   59.47  344  OVC
 320  Sacred Heart            =  61.27    3  10   68.93( 279)    0   0  |    0   1  |   61.18  320 |   61.18  323 |   61.81  323 |   61.31  334  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 321  Central Connecticut     =  61.25    4   7   70.23( 230)    0   0  |    0   1  |   61.01  325 |   61.44  318 |   61.91  321 |   65.06  279  NEC
 322  Prairie View A&M        =  61.22    0   9   85.09(   3)    0   2  |    0   5  |   61.17  321 |   61.59  317 |   60.72  326 |   61.44  332  SWAC
 323  Southern                =  61.20    0  11   86.91(   1)    0   3  |    0   6  |   61.05  324 |   61.24  322 |   61.76  324 |   62.73  312  SWAC
 324  West Georgia            =  61.02    3   8   71.97( 170)    0   1  |    0   1  |   60.83  326 |   60.92  327 |   61.99  320 |   62.73  313  UAC
 325  North Alabama           =  60.98    3   7   72.67( 146)    0   1  |    0   1  |   61.10  323 |   61.07  325 |   60.31  329 |   61.95  324  UAC
 326  VMI                     =  60.91    4   6   66.89( 334)    0   0  |    0   1  |   61.11  322 |   61.00  326 |   59.91  336 |   58.71  349  SOCON
 327  Detroit Mercy           =  60.87    1   9   75.86(  56)    0   2  |    0   3  |   60.19  333 |   61.10  324 |   63.36  301 |   65.11  277  HORIZON
 328  South Carolina Upstate  =  60.70    3  10   68.80( 285)    0   1  |    0   1  |   60.47  331 |   60.60  329 |   61.85  322 |   60.90  339  BIG SOUTH
 329  New Hampshire           =  60.63    5   9   66.89( 335)    0   0  |    0   1  |   60.82  328 |   60.50  330 |   60.05  333 |   61.04  335  AM. EAST
 330  Chicago State           =  60.47    4  11   76.07(  53)    0   1  |    0   3  |   60.58  329 |   60.12  334 |   60.62  327 |   64.16  295  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 331  UL Monroe               =  60.43    1  12   79.70(  19)    0   2  |    0   5  |   60.49  330 |   60.25  332 |   60.53  328 |   57.10  354  SUN BELT
 332  UTSA                    =  60.35    4   7   67.72( 323)    0   0  |    0   1  |   60.83  327 |   59.40  339 |   60.05  334 |   62.16  320  AMERICAN
 333  Alabama A&M             =  60.27    3   7   73.41( 118)    0   0  |    0   1  |   60.29  332 |   60.27  331 |   60.21  331 |   62.67  315  SWAC
 334  Army                    =  59.81    4   8   66.09( 344)    0   1  |    0   1  |   59.85  334 |   59.62  337 |   60.02  335 |   61.01  337  PATRIOT
 335  Texas Southern          =  59.78    1  11   80.74(  15)    0   1  |    0   5  |   59.66  336 |   59.92  335 |   60.07  332 |   60.66  341  SWAC
 336  West Florida            =  59.69    1  12   67.66( 325)    0   0  |    0   0  |   59.71  335 |   59.69  336 |   59.57  340 |   56.23  358  ATLANTIC SUN
 337  Cleveland State         =  59.62    3   7   73.98( 101)    0   0  |    0   0  |   59.31  339 |   60.25  333 |   59.77  337 |   64.16  294  HORIZON
 338  The Citadel             =  59.60    3   8   73.05( 135)    0   0  |    0   0  |   59.37  338 |   60.61  328 |   58.72  347 |   61.61  330  SOCON
 339  Binghamton              =  59.49    6   6   66.62( 339)    0   0  |    0   1  |   59.58  337 |   59.58  338 |   58.96  343 |   62.55  317  AM. EAST
 340  Norfolk State           =  59.24    1  12   74.04(  99)    0   0  |    0   1  |   58.97  341 |   59.32  340 |   60.28  330 |   59.11  346  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 341  Maine                   =  58.92    4  10   68.21( 305)    0   0  |    0   0  |   58.98  340 |   58.98  342 |   58.61  349 |   60.75  340  AM. EAST
 342  Niagara                 =  58.92    5   7   64.38( 363)    0   1  |    0   2  |   58.79  343 |   58.84  343 |   59.63  339 |   61.39  333  METRO
 343  South Carolina State    =  58.90    3  10   70.54( 220)    0   0  |    0   1  |   58.90  342 |   59.00  341 |   58.69  348 |   58.69  350  MEAC
 344  Alabama State           =  58.41    2   9   79.58(  21)    0   0  |    0   3  |   58.34  345 |   58.46  344 |   58.58  350 |   63.30  303  SWAC
 345  New Haven               =  58.31    3   8   69.43( 264)    0   0  |    0   1  |   58.35  344 |   58.26  346 |   58.26  352 |   61.02  336  NEC
 346  Holy Cross              =  58.31    1  11   71.07( 204)    0   0  |    0   2  |   58.01  351 |   58.22  348 |   59.75  338 |   57.24  353  PATRIOT
 347  UAlbany                 =  58.22    3  11   67.27( 329)    0   0  |    0   1  |   58.11  350 |   58.19  349 |   58.76  345 |   59.22  345  AM. EAST
 348  Delaware State          =  58.19    3   8   65.36( 356)    0   1  |    0   1  |   58.25  346 |   58.26  345 |   57.81  353 |   56.99  356  MEAC
 349  Gardner-Webb            =  58.14    1  11   77.39(  34)    0   2  |    0   3  |   58.12  349 |   58.09  353 |   58.36  351 |   53.90  363  BIG SOUTH
 350  Loyola Maryland         =  58.14    2   9   68.90( 281)    0   1  |    0   1  |   57.87  354 |   58.10  352 |   59.39  341 |   59.64  343  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 351  Eastern Illinois        =  58.13    1  11   77.15(  37)    0   3  |    0   4  |   57.99  352 |   58.01  354 |   58.90  344 |   59.00  347  OVC
 352  Jackson State           =  58.08    2  12   84.57(   6)    0   3  |    0   5  |   58.18  347 |   58.10  351 |   57.65  354 |   61.81  325  SWAC
 353  Western Illinois        =  58.05    1  11   71.68( 180)    0   1  |    0   3  |   58.13  348 |   58.15  350 |   57.50  355 |   53.66  364  OVC
 354  Mount St. Mary's        =  57.89    3   9   67.71( 324)    0   1  |    0   2  |   57.49  356 |   58.22  347 |   59.00  342 |   61.73  328  METRO
 355  Mississippi Valley Stat =  57.77    0  13   86.42(   2)    0   3  |    0   5  |   57.90  353 |   57.97  355 |   56.82  358 |   50.42  365  SWAC
 356  Coppin State            =  57.71    1  13   78.75(  25)    0   0  |    0   1  |   57.76  355 |   57.79  356 |   57.34  356 |   54.67  361  MEAC
 357  NJIT                    =  57.53    3  12   69.73( 249)    0   0  |    0   0  |   57.31  358 |   57.39  358 |   58.75  346 |   59.82  342  AM. EAST
 358  North Carolina Central  =  57.34    0  12   77.63(  32)    0   1  |    0   1  |   57.38  357 |   57.42  357 |   57.04  357 |   54.56  362  MEAC
 359  Rider                   =  54.68    2  10   70.78( 216)    0   2  |    0   2  |   54.49  359 |   54.53  359 |   55.78  359 |   57.40  352  METRO
 360  Morgan State            =  53.85    2  10   67.00( 333)    0   0  |    0   0  |   53.73  360 |   53.86  360 |   54.37  360 |   56.74  357  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.74]       [  3.81]       [  4.11]       [  3.35]
 361  Maryland Eastern Shore  =  52.97    0  15   75.80(  57)    0   0  |    0   0  |   52.92  361 |   53.32  361 |   52.58  363 |   54.70  360  MEAC
 362  Canisius                =  52.97    3  10   68.43( 297)    0   0  |    0   1  |   52.76  362 |   52.89  362 |   54.04  361 |   58.07  351  METRO
 363  Florida A&M             =  51.46    0  12   75.08(  70)    0   1  |    0   1  |   51.14  363 |   51.05  363 |   53.55  362 |   57.07  355  SWAC
 364  Alcorn State            =  49.45    0  13   82.19(  10)    0   3  |    0   5  |   49.16  364 |   49.74  364 |   50.17  364 |   55.48  359  SWAC
 365  Arkansas-Pine Bluff     =  47.30    0  12   85.02(   4)    0   2  |    0   6  |   46.50  365 |   47.77  365 |   49.85  365 |   58.75  348  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         87.04     16   Vanderbilt
   2  BIG 12                      86.67     16   Houston
   3  BIG TEN                     85.95     18   Illinois
   4  BIG EAST                    84.65     11   St. John's
   5  ACC                         83.91     18   Duke
   6  PAC-12                      81.52      9   Utah State
   7  A10                         76.17     14   Saint Louis
   8  MOUNTAIN WEST               75.37     10   Grand Canyon
   9  WCC                         74.66     10   Saint Mary's
  10  AMERICAN                    73.09     13   Wichita State
  11  MVC                         72.51     11   Murray State
  12  CUSA                        71.84     10   Sam Houston
  13  MAC                         70.65     12   Akron
  14  BIG WEST                    70.12     12   UC Santa Barbara
  15  IVY                         69.25      8   Pennsylvania
  16  CAA                         69.19     13   UNC Wilmington
  17  SUN BELT                    68.51     14   Arkansas State
  18  SOUTHLAND                   68.17     12   McNeese
  19  BIG SKY                     68.14     11   Montana State
  20  SOCON                       67.43     11   Tennessee Tech
  21  SUMMIT                      67.41      8   St. Thomas
  22  BIG SOUTH                   65.96      9   High Point
  23  HORIZON                     65.86     12   Wright State
  24  UAC                         65.68      9   Central Arkansas
  25  ATLANTIC SUN                65.20      8   Queens University
  26  OVC                         63.98      9   Tennessee State
  27  PATRIOT                     63.63     10   Boston University
  28  METRO                       62.39     13   Siena
  29  NEC                         61.76      9   Long Island University
  30  AM. EAST                    61.37      9   Vermont
  31  SWAC                        58.38     12   Bethune-Cookman
  32  MEAC                        58.29      8   Howard
```
