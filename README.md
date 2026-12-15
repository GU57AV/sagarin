# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- [OLRE, Brady West's NCAA tournament rating (expected tournament wins), revived](docs/OLRE.md)
- [Injury adjustment: a team's rating without a player, from the player ratings](docs/INJURY.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-13. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 13 Sunday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 4.00 = 9.0 points. The chance of winning is about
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
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
   1  Illinois                = 103.81   10   1   74.38(  89)    2   1  |    3   1  |  104.22    1 |  103.63    1 |  102.36    1 |   94.74    2  BIG TEN
   2  Houston                 =  95.84   11   1   76.59(  56)    3   0  |    3   1  |   96.01    2 |   96.07    2 |   94.70    4 |   94.54    3  BIG 12
   3  Vanderbilt              =  95.76   11   0   71.20( 200)    0   0  |    1   0  |   95.88    3 |   95.87    3 |   95.01    3 |   92.72    6  SEC
   4  Duke                    =  95.73    8   2   78.13(  37)    2   2  |    3   2  |   95.86    4 |   95.44    4 |   95.72    2 |   94.97    1  ACC
   5  Utah State              =  95.13   10   1   70.39( 227)    1   0  |    3   0  |   95.26    5 |   95.14    5 |   94.60    6 |   88.82   18  PAC-12
   6  Arizona                 =  94.57    9   2   79.88(  20)    2   2  |    3   2  |   94.56    6 |   94.53    6 |   94.70    5 |   94.20    4  BIG 12
   7  Kansas                  =  93.06    9   2   78.82(  30)    1   2  |    1   2  |   93.30    7 |   93.04    7 |   92.05    8 |   89.81   12  BIG 12
   8  Miami                   =  92.36    9   3   72.77( 141)    3   2  |    3   3  |   92.62    8 |   92.06   10 |   91.83   10 |   86.74   28  ACC
   9  Florida                 =  92.10    9   2   78.68(  33)    2   2  |    3   2  |   92.16   10 |   92.12    8 |   91.86    9 |   93.38    5  SEC
  10  St. John's              =  92.08   10   2   74.92(  76)    2   1  |    2   2  |   92.26    9 |   91.90   11 |   91.61   11 |   90.11   10  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
  11  Iowa State              =  92.01    8   3   73.27( 124)    0   1  |    3   2  |   91.87   12 |   91.88   12 |   92.84    7 |   89.34   14  BIG 12
  12  UConn                   =  92.00    7   3   80.48(  16)    2   3  |    3   3  |   92.12   11 |   92.08    9 |   91.37   12 |   90.31    9  BIG EAST
  13  UCLA                    =  91.46   10   1   74.49(  87)    2   0  |    2   1  |   91.67   13 |   91.65   13 |   90.19   14 |   89.09   16  BIG TEN
  14  Virginia                =  90.74   11   1   70.89( 212)    0   0  |    2   0  |   90.85   14 |   90.77   14 |   90.25   13 |   89.05   17  ACC
  15  Texas                   =  90.62   11   0   68.96( 271)    1   0  |    4   0  |   90.80   15 |   90.73   15 |   89.67   21 |   90.38    8  SEC
  16  Texas Tech              =  90.60    8   2   73.33( 121)    1   0  |    2   2  |   90.74   16 |   90.69   16 |   89.82   20 |   88.28   20  BIG 12
  17  Nebraska                =  90.55   10   1   74.79(  79)    0   0  |    0   1  |   90.68   18 |   90.57   17 |   90.00   19 |   89.72   13  BIG TEN
  18  Gonzaga                 =  90.55    6   4   79.98(  19)    0   1  |    2   2  |   90.73   17 |   90.33   20 |   90.16   16 |   86.85   27  PAC-12
  19  BYU                     =  90.47    9   2   75.38(  66)    0   1  |    1   2  |   90.51   19 |   90.55   18 |   90.17   15 |   87.46   24  BIG 12
  20  Michigan State          =  90.32   10   1   73.88( 107)    1   0  |    3   1  |   90.37   20 |   90.40   19 |   90.00   18 |   92.23    7  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
  21  Michigan                =  89.75    7   5   79.55(  24)    0   2  |    2   2  |   89.44   22 |   90.29   21 |   90.10   17 |   89.28   15  BIG TEN
  22  Texas A&M               =  89.59   10   1   71.98( 172)    0   0  |    4   0  |   89.90   21 |   89.22   22 |   88.95   22 |   86.91   26  SEC
  23  West Virginia           =  89.00    9   2   74.35(  92)    1   2  |    2   2  |   89.26   23 |   88.76   23 |   88.37   23 |   85.50   32  BIG 12
  24  Auburn                  =  88.53    7   3   72.76( 142)    0   2  |    0   2  |   88.59   24 |   88.52   25 |   88.31   24 |   83.54   50  SEC
  25  Alabama                 =  88.40    7   4   81.10(  15)    1   3  |    2   4  |   88.38   28 |   88.59   24 |   88.17   25 |   87.71   23  SEC
  26  Indiana                 =  88.38   12   0   72.05( 168)    0   0  |    2   0  |   88.49   25 |   88.31   27 |   88.01   26 |   90.04   11  BIG TEN
  27  LSU                     =  88.24   11   0   72.22( 162)    2   0  |    3   0  |   88.39   27 |   88.46   26 |   87.17   30 |   88.42   19  SEC
  28  Louisville              =  88.06    7   4   82.07(  13)    2   2  |    3   2  |   88.03   30 |   88.17   28 |   87.96   27 |   88.11   22  ACC
  29  USC                     =  88.05   11   1   76.43(  58)    1   1  |    1   1  |   88.46   26 |   87.78   30 |   86.77   32 |   86.49   29  BIG TEN
  30  Marquette               =  87.81    8   4   71.32( 198)    0   3  |    0   3  |   88.22   29 |   87.26   32 |   87.11   31 |   79.35   80  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
  31  Ole Miss                =  87.59    9   1   70.42( 223)    1   1  |    1   1  |   87.79   31 |   87.84   29 |   86.26   36 |   84.74   37  SEC
  32  TCU                     =  87.26    9   2   72.88( 140)    1   1  |    2   1  |   87.34   32 |   87.37   31 |   86.67   33 |   85.45   33  BIG 12
  33  Arkansas                =  87.10    8   3   70.63( 218)    0   2  |    1   3  |   87.01   35 |   87.08   34 |   87.56   29 |   87.13   25  SEC
  34  Iowa                    =  86.98    7   4   74.21(  98)    0   1  |    1   2  |   87.04   34 |   87.14   33 |   86.44   35 |   84.13   43  BIG TEN
  35  Purdue                  =  86.69    6   6   78.05(  38)    0   2  |    1   3  |   86.61   38 |   86.33   37 |   87.65   28 |   83.51   51  BIG TEN
  36  Baylor                  =  86.67    7   3   73.29( 122)    1   2  |    1   3  |   86.79   36 |   86.85   35 |   85.79   38 |   83.58   48  BIG 12
  37  Tennessee               =  86.66    8   3   78.31(  35)    2   0  |    3   3  |   86.63   37 |   86.80   36 |   86.50   34 |   88.14   21  SEC
  38  Oklahoma State          =  86.64    8   3   74.56(  84)    0   1  |    1   2  |   87.05   33 |   86.32   38 |   85.47   40 |   81.50   60  BIG 12
  39  Cincinnati              =  86.17    9   1   72.14( 166)    0   0  |    1   1  |   86.26   39 |   86.25   39 |   85.61   39 |   85.36   34  BIG 12
  40  Ohio State              =  85.93    6   5   76.86(  53)    1   3  |    1   3  |   85.96   40 |   85.91   40 |   85.88   37 |   83.03   53  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
  41  Saint Mary's            =  85.74    8   4   77.50(  43)    1   1  |    2   2  |   85.89   41 |   85.78   41 |   85.00   43 |   84.30   40  WCC
  42  San Diego State         =  85.65    8   2   73.85( 110)    0   2  |    0   2  |   85.74   42 |   85.68   42 |   85.16   42 |   83.55   49  PAC-12
  43  North Carolina          =  85.39    7   3   74.67(  82)    0   1  |    0   3  |   85.41   43 |   85.37   43 |   85.32   41 |   84.05   45  ACC
  44  NC State                =  84.98    9   2   68.94( 272)    0   0  |    1   1  |   85.00   45 |   85.02   44 |   84.85   44 |   84.75   36  ACC
  45  Saint Louis             =  84.68    7   4   74.38(  90)    0   0  |    0   1  |   85.04   44 |   83.88   49 |   84.60   46 |   82.95   54  A10
  46  Georgia                 =  84.19    8   3   72.17( 164)    0   1  |    1   2  |   84.15   48 |   84.06   46 |   84.63   45 |   84.70   38  SEC
  47  SMU                     =  84.17   10   2   68.41( 292)    0   1  |    1   2  |   84.38   46 |   83.53   52 |   84.49   47 |   85.06   35  ACC
  48  Florida State           =  84.01    8   3   68.87( 273)    0   2  |    0   3  |   84.11   49 |   84.08   45 |   83.45   50 |   80.77   67  ACC
  49  Seton Hall              =  83.95   10   1   71.70( 183)    0   1  |    1   1  |   83.93   51 |   83.92   48 |   84.04   48 |   86.22   30  BIG EAST
  50  Minnesota               =  83.84    7   4   78.03(  39)    0   2  |    2   3  |   84.07   50 |   83.93   47 |   82.68   57 |   81.23   65  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
  51  Missouri                =  83.65    7   4   69.21( 261)    0   2  |    1   3  |   84.16   47 |   83.12   57 |   82.42   60 |   79.79   75  SEC
  52  Virginia Tech           =  83.54    9   3   70.73( 216)    0   1  |    1   3  |   83.57   53 |   83.77   50 |   83.01   53 |   81.74   58  ACC
  53  Creighton               =  83.48    8   3   81.62(  14)    3   1  |    5   2  |   83.73   52 |   83.07   58 |   83.16   52 |   84.08   44  BIG EAST
  54  Kentucky                =  83.39    8   3   73.41( 120)    1   1  |    2   2  |   83.31   55 |   83.24   56 |   83.97   49 |   86.06   31  SEC
  55  Wake Forest             =  83.27    8   3   68.99( 269)    0   1  |    0   2  |   83.27   56 |   83.28   55 |   83.25   51 |   80.41   71  ACC
  56  Xavier                  =  83.23    9   3   69.57( 246)    1   1  |    1   3  |   83.36   54 |   83.47   53 |   82.25   63 |   80.21   74  BIG EAST
  57  New Mexico              =  83.17    7   2   71.81( 181)    1   0  |    2   0  |   83.25   57 |   83.29   54 |   82.59   58 |   83.69   47  MOUNTAIN WEST
  58  Pittsburgh              =  83.01   10   1   75.12(  73)    0   1  |    0   1  |   83.11   58 |   83.56   51 |   81.60   71 |   83.99   46  ACC
  59  VCU                     =  82.75    8   2   70.94( 211)    0   0  |    0   0  |   82.74   60 |   82.73   59 |   82.83   54 |   83.44   52  A10
  60  Providence              =  82.73    8   4   73.10( 129)    0   3  |    0   3  |   82.77   59 |   82.62   60 |   82.75   56 |   80.64   69  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
  61  Wichita State           =  82.57    8   2   74.01( 102)    0   0  |    0   1  |   82.70   61 |   82.52   63 |   82.13   64 |   82.43   55  AMERICAN
  62  Villanova               =  82.53    8   3   74.23(  95)    1   1  |    1   1  |   82.46   64 |   82.53   62 |   82.83   55 |   84.68   39  BIG EAST
  63  High Point              =  82.48   11   0   68.48( 290)    0   0  |    1   0  |   82.52   63 |   82.47   64 |   82.29   61 |   84.14   42  BIG SOUTH
  64  Notre Dame              =  82.47   10   3   73.03( 132)    1   2  |    2   3  |   82.59   62 |   82.59   61 |   81.76   68 |   82.14   56  ACC
  65  Grand Canyon            =  82.25   10   1   69.92( 239)    0   0  |    1   1  |   82.38   65 |   82.22   67 |   81.79   65 |   84.26   41  MOUNTAIN WEST
  66  DePaul                  =  82.21    8   3   70.80( 214)    0   0  |    1   2  |   82.37   66 |   82.30   65 |   81.34   73 |   79.70   78  BIG EAST
  67  Murray State            =  82.10   11   1   67.06( 327)    0   0  |    0   1  |   82.18   68 |   82.29   66 |   81.40   72 |   80.52   70  MVC
  68  Nevada                  =  82.05    8   2   72.90( 138)    0   0  |    1   0  |   82.11   69 |   82.10   68 |   81.70   69 |   81.47   61  MOUNTAIN WEST
  69  George Washington       =  82.04    9   2   64.87( 356)    0   0  |    0   0  |   82.25   67 |   81.74   71 |   81.67   70 |   78.45   86  A10
  70  Wisconsin               =  81.99    6   5   74.54(  85)    0   0  |    0   3  |   81.97   70 |   81.78   70 |   82.44   59 |   81.66   59  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
  71  Boise State             =  81.83    7   3   72.23( 161)    0   1  |    0   1  |   81.76   71 |   81.99   69 |   81.78   66 |   80.31   72  PAC-12
  72  South Florida           =  81.74    8   3   69.49( 249)    0   0  |    1   0  |   81.75   72 |   81.69   72 |   81.77   67 |   81.32   64  AMERICAN
  73  UCF                     =  81.74    7   4   72.64( 146)    0   1  |    1   2  |   81.65   74 |   81.64   73 |   82.27   62 |   80.29   73  BIG 12
  74  Wyoming                 =  81.52    7   3   71.96( 174)    0   0  |    0   1  |   81.72   73 |   81.40   74 |   80.89   77 |   78.10   89  MOUNTAIN WEST
  75  Syracuse                =  81.30    8   2   66.04( 337)    0   1  |    0   2  |   81.50   75 |   80.84   77 |   81.30   74 |   80.74   68  ACC
  76  Santa Clara             =  80.92    8   4   74.11(  99)    0   0  |    0   0  |   80.90   76 |   80.92   75 |   81.01   76 |   82.14   57  WCC
  77  Arizona State           =  80.85    8   2   68.29( 299)    0   0  |    0   1  |   80.84   77 |   80.91   76 |   80.79   78 |   80.95   66  BIG 12
  78  California              =  80.73    8   3   71.34( 197)    0   2  |    1   3  |   80.79   79 |   80.75   78 |   80.47   80 |   81.32   63  ACC
  79  Oregon                  =  80.62    5   5   77.16(  50)    0   3  |    0   4  |   80.77   80 |   80.73   80 |   79.75   81 |   77.18   97  BIG TEN
  80  Mississippi State       =  80.60    7   4   73.65( 114)    0   0  |    0   1  |   80.79   78 |   80.73   79 |   79.54   84 |   77.41   94  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
  81  Rutgers                 =  80.44    6   4   74.48(  88)    1   1  |    1   3  |   80.56   81 |   80.60   81 |   79.63   82 |   77.38   95  BIG TEN
  82  Stanford                =  80.25    7   4   72.24( 160)    0   1  |    0   2  |   80.22   83 |   80.15   83 |   80.52   79 |   79.15   82  ACC
  83  Oklahoma                =  80.05    7   4   69.15( 264)    0   0  |    2   0  |   79.85   84 |   80.02   84 |   81.01   75 |   79.78   77  SEC
  84  Oregon State            =  80.03   11   0   65.83( 341)    0   0  |    0   0  |   80.27   82 |   80.19   82 |   78.73   90 |   79.01   84  PAC-12
  85  Colorado                =  79.67    5   5   73.80( 111)    0   0  |    0   1  |   79.71   85 |   79.69   87 |   79.45   85 |   76.82  101  BIG 12
  86  Butler                  =  79.52    6   5   72.15( 165)    0   1  |    0   2  |   79.57   87 |   79.80   85 |   78.83   89 |   77.32   96  BIG EAST
  87  Tulsa                   =  79.33    6   3   69.13( 265)    0   0  |    0   0  |   79.28   88 |   79.29   89 |   79.58   83 |   78.56   85  AMERICAN
  88  Memphis                 =  79.32    7   4   80.21(  17)    1   1  |    2   2  |   79.60   86 |   79.32   88 |   78.13   94 |   79.78   76  AMERICAN
  89  South Carolina          =  79.11    9   1   67.15( 325)    0   0  |    1   1  |   79.19   89 |   79.14   90 |   78.69   91 |   81.38   62  SEC
  90  Georgetown              =  79.03    8   3   67.46( 319)    0   2  |    0   3  |   79.06   90 |   79.06   91 |   78.85   88 |   79.61   79  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
  91  Washington              =  78.81    6   5   73.23( 125)    0   2  |    0   3  |   78.77   93 |   78.73   93 |   79.15   86 |   79.33   81  BIG TEN
  92  Seattle U               =  78.73    7   3   68.33( 295)    0   0  |    0   0  |   78.34   95 |   79.73   86 |   78.58   92 |   75.28  116  WCC
  93  Texas State             =  78.67   12   1   67.99( 304)    0   1  |    0   1  |   78.86   91 |   78.81   92 |   77.57  100 |   77.66   93  PAC-12
  94  Davidson                =  78.60   10   2   68.41( 293)    0   0  |    0   0  |   78.71   94 |   78.50   94 |   78.33   93 |   77.85   91  A10
  95  Maryland                =  78.55    5   6   77.60(  42)    0   2  |    1   4  |   78.80   92 |   78.26   97 |   78.01   96 |   75.39  114  BIG TEN
  96  Clemson                 =  78.37    5   6   72.10( 167)    0   1  |    0   3  |   78.27   96 |   78.26   96 |   78.98   87 |   77.78   92  ACC
  97  George Mason            =  78.12    9   2   63.12( 365)    0   0  |    0   0  |   78.16   98 |   78.16   98 |   77.89   98 |   76.99   99  A10
  98  Wright State            =  78.04    6   3   71.97( 173)    0   0  |    0   0  |   78.24   97 |   78.27   95 |   76.75  104 |   75.08  118  HORIZON
  99  Illinois State          =  77.99    5   5   72.00( 170)    0   0  |    0   2  |   77.93   99 |   78.05   99 |   78.11   95 |   75.17  117  MVC
 100  McNeese                 =  77.66    6   2   69.37( 253)    0   0  |    0   0  |   77.60  101 |   77.63  100 |   78.01   97 |   79.04   83  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 101  UC Santa Barbara        =  77.49    7   1   67.84( 310)    0   0  |    0   0  |   77.66  100 |   77.61  101 |   76.59  105 |   76.05  108  BIG WEST
 102  Akron                   =  77.45    4   3   69.23( 260)    0   0  |    0   0  |   77.39  102 |   77.35  102 |   77.87   99 |   76.25  107  MAC
 103  Boston College          =  77.28    9   3   68.29( 300)    0   0  |    0   2  |   77.38  103 |   77.34  103 |   76.79  103 |   76.51  104  ACC
 104  Colorado State          =  76.85    8   4   73.12( 128)    0   1  |    0   1  |   76.76  105 |   77.03  104 |   76.89  102 |   78.38   87  PAC-12
 105  Sam Houston             =  76.69    3   6   82.41(  12)    0   2  |    0   2  |   76.84  104 |   76.60  106 |   76.23  106 |   74.53  126  CUSA
 106  Dayton                  =  76.59    5   6   71.13( 205)    0   0  |    0   2  |   76.44  106 |   76.63  105 |   77.18  101 |   74.59  123  A10
 107  UNLV                    =  76.29    6   5   76.01(  63)    0   2  |    0   3  |   76.31  108 |   76.30  108 |   76.22  107 |   76.47  105  MOUNTAIN WEST
 108  St. Bonaventure         =  76.28    8   3   69.26( 259)    0   0  |    0   0  |   76.37  107 |   76.33  107 |   75.78  110 |   75.58  111  A10
 109  UC Irvine               =  76.09    5   3   71.48( 190)    0   0  |    0   0  |   76.07  110 |   76.16  109 |   76.08  108 |   75.36  115  BIG WEST
 110  Western Kentucky        =  75.96    5   4   75.31(  70)    0   1  |    0   1  |   76.09  109 |   76.00  110 |   75.33  117 |   74.41  129  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 111  Kansas State            =  75.66    5   6   76.80(  54)    0   3  |    0   4  |   75.71  111 |   75.45  113 |   75.82  109 |   76.28  106  BIG 12
 112  Miami (OH)              =  75.60    6   2   70.08( 236)    0   0  |    0   0  |   75.65  112 |   75.61  111 |   75.36  116 |   78.12   88  MAC
 113  UNC Wilmington          =  75.48    9   1   69.00( 268)    0   0  |    0   0  |   75.47  113 |   75.51  112 |   75.51  114 |   77.85   90  CAA
 114  Northwestern            =  75.29    5   6   74.25(  94)    0   2  |    0   2  |   75.12  115 |   75.44  114 |   75.73  112 |   76.59  103  BIG TEN
 115  Stephen F. Austin       =  75.29    6   3   70.78( 215)    0   0  |    0   1  |   75.26  114 |   75.22  115 |   75.51  113 |   76.87  100  SOUTHLAND
 116  Pacific                 =  75.08    6   4   70.15( 233)    0   0  |    0   0  |   75.02  116 |   75.06  116 |   75.37  115 |   74.88  122  WCC
 117  Belmont                 =  74.99    5   4   71.86( 178)    0   0  |    0   0  |   74.86  119 |   74.87  118 |   75.77  111 |   76.74  102  MVC
 118  Saint Joseph's          =  74.89    7   2   68.71( 287)    0   0  |    0   0  |   74.87  118 |   74.85  119 |   75.03  118 |   77.10   98  A10
 119  Rhode Island            =  74.86    8   2   64.98( 354)    0   0  |    0   0  |   74.98  117 |   74.89  117 |   74.28  121 |   74.98  119  A10
 120  Charlotte               =  74.47    8   2   69.57( 245)    0   0  |    0   1  |   74.56  120 |   74.56  120 |   73.89  126 |   75.84  109  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 121  Washington State        =  74.42    4   8   76.25(  60)    0   1  |    0   1  |   74.42  121 |   74.41  122 |   74.41  119 |   71.75  161  PAC-12
 122  Montana State           =  74.34    3   6   79.38(  25)    0   2  |    0   3  |   74.39  122 |   74.55  121 |   73.74  128 |   72.58  150  BIG SKY
 123  Penn State              =  74.16    7   4   68.79( 280)    0   2  |    0   2  |   74.33  123 |   74.29  123 |   73.20  138 |   75.40  113  BIG TEN
 124  San Diego               =  74.16    8   3   70.40( 225)    0   0  |    0   1  |   74.27  124 |   74.18  125 |   73.62  131 |   74.22  133  WCC
 125  Utah Valley             =  74.11    5   4   71.68( 185)    0   0  |    0   0  |   74.06  126 |   74.22  124 |   74.08  124 |   75.64  110  BIG WEST
 126  Richmond                =  73.97    7   4   70.66( 217)    0   0  |    0   0  |   74.09  125 |   73.92  126 |   73.58  132 |   74.04  135  A10
 127  Florida Atlantic        =  73.86    5   4   72.28( 157)    0   0  |    0   0  |   73.82  127 |   73.81  127 |   74.15  123 |   74.58  124  AMERICAN
 128  Southern Illinois       =  73.84    5   5   68.76( 283)    0   0  |    0   0  |   73.78  128 |   73.77  128 |   74.19  122 |   71.43  164  MVC
 129  App State               =  73.71    6   4   74.22(  96)    0   1  |    0   1  |   73.77  129 |   73.76  129 |   73.34  135 |   73.80  140  SUN BELT
 130  Liberty                 =  73.69    4   4   73.48( 118)    0   0  |    0   0  |   73.67  130 |   73.64  131 |   73.92  125 |   73.88  139  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 131  Hawai'i                 =  73.62    5   3   69.20( 262)    0   0  |    0   0  |   73.47  133 |   73.55  133 |   74.41  120 |   74.53  127  MOUNTAIN WEST
 132  North Texas             =  73.53    6   4   71.16( 203)    0   0  |    0   0  |   73.55  131 |   73.58  132 |   73.39  134 |   74.31  131  AMERICAN
 133  Siena                   =  73.53    9   3   69.41( 252)    0   1  |    0   2  |   73.40  134 |   73.66  130 |   73.81  127 |   74.96  120  METRO
 134  St. Thomas              =  73.44    6   7   69.15( 263)    0   0  |    0   1  |   73.50  132 |   73.21  137 |   73.65  129 |   70.77  179  SUMMIT
 135  UIC                     =  73.27    6   3   66.80( 332)    0   0  |    0   1  |   73.23  137 |   73.19  138 |   73.63  130 |   74.96  121  MVC
 136  Furman                  =  73.22    8   2   67.63( 314)    0   0  |    0   0  |   73.29  135 |   73.28  134 |   72.83  143 |   74.04  136  SOCON
 137  Central Arkansas        =  73.20    4   4   82.66(  11)    0   1  |    0   4  |   73.26  136 |   73.24  136 |   72.89  142 |   74.56  125  UAC
 138  Portland State          =  73.16    5   4   75.34(  68)    0   0  |    0   1  |   73.07  139 |   73.28  135 |   73.30  136 |   74.31  132  BIG SKY
 139  Duquesne                =  73.08    7   3   64.96( 355)    0   0  |    0   0  |   73.03  141 |   73.02  139 |   73.41  133 |   73.73  141  A10
 140  Valparaiso              =  73.01    5   4   70.57( 221)    0   0  |    1   0  |   73.04  140 |   72.97  140 |   73.00  139 |   73.08  149  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 141  Kennesaw State          =  72.98    6   3   67.18( 324)    0   1  |    0   1  |   73.01  142 |   72.75  143 |   73.26  137 |   73.30  145  CUSA
 142  Cal State Fullerton     =  72.88    5   4   74.53(  86)    0   2  |    0   3  |   73.08  138 |   72.53  148 |   72.67  144 |   73.11  148  BIG WEST
 143  UT Martin               =  72.76    5   4   72.50( 150)    0   0  |    0   0  |   72.86  143 |   72.83  141 |   72.20  154 |   71.08  175  OVC
 144  Marshall                =  72.70    5   5   69.36( 255)    0   0  |    0   2  |   72.81  145 |   72.80  142 |   72.05  155 |   70.23  194  SUN BELT
 145  Tennessee Tech          =  72.61    7   3   73.05( 131)    0   1  |    0   2  |   72.86  144 |   72.68  144 |   71.42  165 |   70.87  177  SOCON
 146  Fordham                 =  72.59    9   2   65.52( 347)    0   1  |    0   1  |   72.62  146 |   72.65  145 |   72.39  151 |   75.54  112  A10
 147  Utah                    =  72.56    5   5   69.46( 251)    0   0  |    0   1  |   72.46  150 |   72.54  147 |   72.99  140 |   73.25  146  BIG 12
 148  San Francisco           =  72.55    7   4   68.32( 297)    0   0  |    0   0  |   72.47  149 |   72.50  149 |   72.99  141 |   74.17  134  WCC
 149  Towson                  =  72.55    5   4   69.31( 258)    0   0  |    0   0  |   72.49  148 |   72.63  146 |   72.63  145 |   72.07  157  CAA
 150  James Madison           =  72.46    6   4   69.86( 241)    0   0  |    0   0  |   72.59  147 |   72.45  151 |   71.89  157 |   71.44  163  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 151  Rice                    =  72.41    7   3   71.34( 196)    0   0  |    0   0  |   72.44  151 |   72.38  153 |   72.35  152 |   73.38  143  AMERICAN
 152  Arkansas State          =  72.35    8   3   67.34( 321)    0   1  |    0   1  |   72.28  152 |   72.42  152 |   72.54  148 |   74.39  130  SUN BELT
 153  Kent State              =  72.13    6   3   70.87( 213)    0   0  |    0   0  |   71.87  157 |   72.46  150 |   72.60  147 |   73.93  137  MAC
 154  Yale                    =  72.11    5   6   73.96( 104)    0   0  |    0   1  |   72.03  153 |   72.04  154 |   72.60  146 |   74.44  128  IVY
 155  Pennsylvania            =  72.04    6   4   69.53( 247)    0   1  |    0   1  |   71.99  154 |   72.01  155 |   72.28  153 |   73.20  147  IVY
 156  UT Rio Grande Valley    =  71.96    4   4   72.53( 148)    0   0  |    0   0  |   71.88  156 |   71.88  157 |   72.47  150 |   73.37  144  SOUTHLAND
 157  Old Dominion            =  71.78    7   3   69.63( 243)    0   1  |    0   1  |   71.90  155 |   71.93  156 |   71.02  171 |   72.18  155  SUN BELT
 158  Toledo                  =  71.50    5   6   72.90( 137)    0   1  |    0   1  |   71.47  159 |   71.57  159 |   71.52  164 |   72.45  152  MAC
 159  William & Mary          =  71.49    4   5   74.36(  91)    0   1  |    0   2  |   71.45  161 |   71.64  158 |   71.39  167 |   72.41  153  CAA
 160  Tennessee State         =  71.47    3   4   76.73(  55)    0   0  |    0   2  |   71.43  162 |   71.40  162 |   71.78  158 |   70.50  188  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 161  South Dakota State      =  71.44    6   4   68.81( 278)    0   0  |    0   0  |   71.48  158 |   71.49  160 |   71.20  169 |   71.36  168  SUMMIT
 162  Fresno State            =  71.44    7   4   67.63( 315)    0   0  |    0   0  |   71.35  163 |   71.38  164 |   71.93  156 |   73.91  138  PAC-12
 163  Northern Iowa           =  71.43    3   7   75.14(  72)    0   2  |    0   2  |   71.19  169 |   71.40  163 |   72.50  149 |   73.55  142  MVC
 164  UAB                     =  71.33    5   6   70.39( 226)    0   0  |    0   0  |   71.27  166 |   71.23  167 |   71.74  160 |   72.14  156  AMERICAN
 165  Cornell                 =  71.32    5   4   67.52( 317)    0   0  |    0   0  |   71.28  165 |   71.15  170 |   71.78  159 |   71.17  174  IVY
 166  Georgia Tech            =  71.28    7   5   65.81( 342)    0   1  |    0   2  |   71.25  167 |   71.28  165 |   71.41  166 |   71.84  160  ACC
 167  Loyola Chicago          =  71.28    6   4   69.90( 240)    0   0  |    0   0  |   71.46  160 |   71.27  166 |   70.52  182 |   70.46  189  A10
 168  Loyola Marymount        =  71.24    5   7   70.14( 235)    0   0  |    0   0  |   71.23  168 |   71.21  168 |   71.37  168 |   70.35  191  WCC
 169  Columbia                =  71.13    7   4   65.84( 340)    0   1  |    0   1  |   71.34  164 |   70.75  176 |   70.93  174 |   71.28  172  IVY
 170  Charleston              =  71.12    4   4   71.19( 202)    0   0  |    0   0  |   71.16  170 |   71.15  169 |   70.87  177 |   71.52  162  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 171  Idaho                   =  71.08    2   7   73.22( 126)    0   0  |    0   0  |   70.96  171 |   71.01  172 |   71.72  161 |   68.66  222  BIG SKY
 172  Hofstra                 =  71.08    3   8   74.21(  97)    0   0  |    0   2  |   70.78  175 |   71.46  161 |   71.65  162 |   70.68  183  CAA
 173  Temple                  =  70.96    4   6   71.78( 182)    0   0  |    0   0  |   70.80  174 |   71.01  173 |   71.53  163 |   71.29  171  AMERICAN
 174  Bowling Green           =  70.85    5   4   67.14( 326)    0   0  |    0   1  |   70.71  178 |   71.04  171 |   71.07  170 |   71.41  166  MAC
 175  Texas A&M-Corpus Christ =  70.83    3   6   77.08(  51)    0   0  |    0   1  |   70.81  173 |   70.82  174 |   70.94  173 |   70.76  180  SOUTHLAND
 176  Louisiana Tech          =  70.76    6   4   70.18( 232)    0   0  |    0   1  |   70.71  177 |   70.79  175 |   70.92  175 |   72.36  154  SUN BELT
 177  San José State          =  70.70    7   4   66.99( 330)    0   0  |    0   0  |   70.74  176 |   70.62  179 |   70.68  180 |   71.33  169  MOUNTAIN WEST
 178  Stony Brook             =  70.69    6   2   65.69( 343)    0   0  |    0   0  |   70.67  179 |   70.69  177 |   70.82  178 |   71.06  176  CAA
 179  Drake                   =  70.65    5   5   67.95( 308)    0   1  |    0   1  |   70.59  180 |   70.66  178 |   70.91  176 |   69.91  203  MVC
 180  Lamar                   =  70.54    4   5   67.65( 313)    0   0  |    0   0  |   70.82  172 |   70.23  186 |   69.95  189 |   67.70  237  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 181  Middle Tennessee        =  70.50    5   4   71.08( 207)    0   1  |    0   1  |   70.43  184 |   70.41  183 |   70.96  172 |   72.48  151  CUSA
 182  Western Michigan        =  70.40    6   3   68.72( 285)    0   0  |    0   0  |   70.50  181 |   70.60  180 |   69.59  194 |   69.91  204  MAC
 183  Princeton               =  70.40    6   5   71.82( 179)    0   0  |    0   0  |   70.43  183 |   70.47  181 |   70.11  187 |   70.34  192  IVY
 184  Ohio                    =  70.40    5   3   69.51( 248)    0   0  |    0   1  |   70.46  182 |   70.45  182 |   70.04  188 |   70.69  182  MAC
 185  Cal State Northridge    =  70.38    4   5   71.44( 192)    0   0  |    0   0  |   70.36  185 |   70.30  185 |   70.62  181 |   70.55  187  BIG WEST
 186  UT Arlington            =  70.37    4   5   73.87( 109)    0   0  |    0   1  |   70.36  186 |   70.39  184 |   70.35  184 |   72.07  158  UAC
 187  New Mexico State        =  70.14    1   8   77.24(  44)    0   1  |    0   3  |   70.06  189 |   70.03  190 |   70.73  179 |   66.80  251  CUSA
 188  Campbell                =  70.11    5   6   72.46( 151)    0   0  |    0   1  |   70.05  190 |   70.11  188 |   70.35  185 |   70.73  181  CAA
 189  Delaware                =  70.04    5   4   72.01( 169)    0   1  |    0   1  |   70.10  188 |   70.04  189 |   69.83  191 |   69.52  209  CUSA
 190  UTEP                    =  70.04    6   3   66.84( 331)    0   0  |    0   0  |   70.11  187 |   70.15  187 |   69.55  195 |   69.57  207  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 191  Massachusetts           =  69.92    5   5   69.36( 254)    0   0  |    0   0  |   69.96  191 |   69.98  191 |   69.63  193 |   69.78  206  MAC
 192  East Tennessee State    =  69.84    5   5   68.74( 284)    0   0  |    0   1  |   69.84  192 |   69.85  192 |   69.84  190 |   70.63  184  SOCON
 193  Buffalo                 =  69.74    3   5   72.41( 152)    0   0  |    0   0  |   69.65  193 |   69.71  193 |   70.16  186 |   69.04  218  MAC
 194  American University     =  69.53    6   6   72.66( 145)    0   0  |    0   1  |   69.61  194 |   69.40  196 |   69.45  196 |   69.34  212  PATRIOT
 195  Boston University       =  69.50    7   4   69.11( 267)    0   0  |    0   0  |   69.53  196 |   69.50  194 |   69.36  198 |   70.31  193  PATRIOT
 196  Pepperdine              =  69.46    6   4   67.55( 316)    0   0  |    0   0  |   69.55  195 |   69.47  195 |   69.07  204 |   68.41  227  WCC
 197  Eastern Michigan        =  69.30    6   4   68.80( 279)    0   0  |    0   0  |   69.38  197 |   69.14  202 |   69.24  202 |   70.16  197  MAC
 198  Mercer                  =  69.29    4   6   75.98(  64)    0   1  |    0   1  |   69.28  200 |   69.28  198 |   69.39  197 |   70.84  178  SOCON
 199  Florida International   =  69.26    5   4   68.59( 289)    0   0  |    0   0  |   69.24  201 |   69.26  199 |   69.33  200 |   70.58  186  CUSA
 200  Howard                  =  69.18    5   5   68.71( 286)    0   0  |    0   0  |   69.17  203 |   69.20  200 |   69.16  203 |   70.18  196  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 201  Denver                  =  69.11    3   8   73.95( 106)    0   1  |    0   1  |   69.17  202 |   69.04  204 |   68.95  208 |   66.39  260  WCC
 202  Northern Illinois       =  69.09    7   4   72.30( 155)    0   0  |    0   1  |   69.31  198 |   69.07  203 |   68.17  225 |   69.11  216  HORIZON
 203  Colgate                 =  69.07    4   6   74.94(  75)    0   1  |    0   1  |   69.31  199 |   68.54  212 |   69.03  206 |   69.23  215  PATRIOT
 204  UC San Diego            =  69.06    3   5   71.69( 184)    0   1  |    0   1  |   68.91  205 |   69.04  205 |   69.73  192 |   71.38  167  BIG WEST
 205  Queens University       =  68.97    5   7   78.34(  34)    0   2  |    0   5  |   68.77  208 |   69.29  197 |   69.27  201 |   71.42  165  ATLANTIC SUN
 206  Eastern Washington      =  68.96    2   8   79.14(  27)    0   0  |    0   0  |   68.77  207 |   69.18  201 |   69.35  199 |   70.10  200  BIG SKY
 207  Samford                 =  68.91    4   4   72.52( 149)    0   0  |    0   0  |   68.91  204 |   68.91  207 |   68.93  209 |   70.37  190  SOCON
 208  Green Bay               =  68.84    4   6   73.13( 127)    0   0  |    0   2  |   68.80  206 |   68.91  206 |   68.89  211 |   68.73  221  HORIZON
 209  Tulane                  =  68.60    5   6   67.23( 323)    0   0  |    0   0  |   68.56  210 |   68.51  213 |   68.91  210 |   67.24  243  AMERICAN
 210  Troy                    =  68.56    4   6   71.20( 201)    0   0  |    0   2  |   68.48  213 |   68.47  214 |   69.02  207 |   70.07  201  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 211  Elon                    =  68.55    4   6   74.00( 103)    0   0  |    0   1  |   68.66  209 |   68.59  211 |   68.02  228 |   68.56  223  CAA
 212  South Alabama           =  68.55    6   5   68.78( 282)    0   0  |    0   1  |   68.44  214 |   68.73  209 |   68.70  214 |   70.59  185  SUN BELT
 213  Austin Peay             =  68.52    1   6   74.71(  80)    0   0  |    0   0  |   68.53  212 |   68.46  215 |   68.59  218 |   67.87  232  UAC
 214  Florida Gulf Coast      =  68.49    3   7   72.93( 136)    0   0  |    0   1  |   68.54  211 |   68.59  210 |   68.09  227 |   66.12  269  ATLANTIC SUN
 215  California Baptist      =  68.46    5   5   68.69( 288)    0   0  |    0   0  |   67.86  227 |   68.78  208 |   70.48  183 |   72.02  159  BIG WEST
 216  Youngstown State        =  68.42    5   5   73.44( 119)    0   0  |    0   2  |   68.34  215 |   68.45  217 |   68.71  213 |   71.31  170  HORIZON
 217  UC Davis                =  68.42    5   4   64.98( 353)    0   0  |    0   0  |   68.30  217 |   68.33  219 |   69.06  205 |   69.30  213  MOUNTAIN WEST
 218  Merrimack               =  68.41    4   8   70.51( 222)    0   2  |    0   2  |   68.34  216 |   68.38  218 |   68.78  212 |   67.20  245  METRO
 219  Cal Poly                =  68.25    2   6   77.21(  47)    0   1  |    0   1  |   68.24  218 |   68.28  220 |   68.23  222 |   68.22  229  BIG WEST
 220  Portland                =  68.17    4   6   71.94( 175)    0   0  |    0   0  |   68.16  219 |   68.19  222 |   68.22  223 |   69.84  205  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 221  Tarleton State          =  68.15    4   4   71.93( 176)    0   0  |    0   1  |   68.05  221 |   68.23  221 |   68.44  219 |   70.14  198  UAC
 222  Harvard                 =  68.12    1   8   72.38( 154)    0   1  |    0   1  |   68.05  220 |   67.99  224 |   68.63  216 |   66.16  267  IVY
 223  Montana                 =  68.10    3   6   77.17(  49)    0   1  |    0   1  |   67.89  226 |   68.46  216 |   68.31  220 |   70.13  199  BIG SKY
 224  Utah Tech               =  67.97    2   6   78.94(  28)    0   1  |    0   1  |   67.83  229 |   67.93  226 |   68.61  217 |   69.09  217  BIG SKY
 225  Northeastern            =  67.97    5   7   73.62( 115)    0   1  |    0   1  |   67.96  223 |   68.00  223 |   67.94  229 |   67.89  231  CAA
 226  Drexel                  =  67.96    5   5   68.86( 276)    0   1  |    0   1  |   67.92  225 |   67.92  227 |   68.18  224 |   69.54  208  CAA
 227  Western Carolina        =  67.93    2   6   78.81(  31)    0   1  |    0   2  |   67.96  222 |   67.97  225 |   67.72  230 |   67.52  240  SOCON
 228  Bethune-Cookman         =  67.84    0   9   84.10(   7)    0   2  |    0   3  |   67.94  224 |   67.89  228 |   67.29  237 |   63.65  303  SWAC
 229  Radford                 =  67.78    3   7   74.82(  78)    0   0  |    0   1  |   67.84  228 |   67.87  229 |   67.38  235 |   67.01  248  BIG SOUTH
 230  Bradley                 =  67.49    2   7   69.76( 242)    0   0  |    0   0  |   67.37  233 |   67.35  232 |   68.27  221 |   68.44  226  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 231  Long Beach State        =  67.44    4   7   75.32(  69)    0   1  |    0   1  |   67.42  232 |   67.44  231 |   67.55  232 |   69.36  211  BIG WEST
 232  Evansville              =  67.42    5   4   69.57( 244)    0   0  |    0   0  |   67.48  231 |   67.34  233 |   67.31  236 |   67.86  233  MVC
 233  Chattanooga             =  67.36    4   4   68.09( 303)    0   0  |    0   1  |   67.51  230 |   67.54  230 |   66.42  258 |   65.96  271  SOCON
 234  Jacksonville State      =  67.31    5   6   69.34( 256)    0   1  |    0   1  |   67.26  235 |   67.31  234 |   67.52  233 |   69.25  214  CUSA
 235  Northern Colorado       =  67.29    3   5   72.22( 163)    0   1  |    0   1  |   67.01  242 |   67.16  237 |   68.67  215 |   71.24  173  BIG SKY
 236  Houston Christian       =  67.26    5   3   65.02( 352)    0   0  |    0   0  |   67.32  234 |   67.27  235 |   67.00  238 |   66.79  252  SOUTHLAND
 237  North Dakota State      =  67.25    2  11   75.28(  71)    0   0  |    0   1  |   67.10  238 |   67.13  238 |   68.12  226 |   67.28  242  SUMMIT
 238  Indiana State           =  67.17    3   6   67.98( 306)    0   0  |    0   0  |   67.10  239 |   67.08  240 |   67.68  231 |   66.37  262  MVC
 239  La Salle                =  67.11    6   5   68.97( 270)    0   1  |    0   1  |   67.05  241 |   67.07  241 |   67.48  234 |   70.20  195  A10
 240  Oral Roberts            =  67.09    4   4   75.01(  74)    0   0  |    0   2  |   67.13  237 |   67.12  239 |   66.88  244 |   68.36  228  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 241  UMass Lowell            =  67.09    6   6   70.28( 231)    0   0  |    0   1  |   67.20  236 |   67.21  236 |   66.35  259 |   66.53  255  AM. EAST
 242  Monmouth                =  66.97    1  10   76.90(  52)    0   1  |    0   3  |   66.98  243 |   66.92  244 |   66.99  239 |   66.15  268  CAA
 243  Northern Arizona        =  66.95    2   6   78.15(  36)    0   1  |    0   1  |   67.06  240 |   66.98  243 |   66.46  255 |   65.01  282  BIG SKY
 244  UC Riverside            =  66.84    2   6   74.01( 101)    0   0  |    0   0  |   66.85  244 |   66.90  245 |   66.68  249 |   66.36  263  BIG WEST
 245  Lipscomb                =  66.76    3   8   74.63(  83)    0   1  |    0   4  |   66.74  245 |   66.69  246 |   66.95  241 |   67.31  241  ATLANTIC SUN
 246  Charleston Southern     =  66.71    4   6   69.12( 266)    0   0  |    0   0  |   66.67  246 |   66.68  247 |   66.91  243 |   66.82  250  BIG SOUTH
 247  Idaho State             =  66.60    2   7   76.26(  59)    0   1  |    0   1  |   66.44  249 |   67.00  242 |   66.55  250 |   66.44  259  BIG SKY
 248  Southern Miss           =  66.54    4   7   71.56( 187)    0   1  |    0   1  |   66.51  248 |   66.50  250 |   66.71  248 |   67.80  235  SUN BELT
 249  Georgia State           =  66.53    4   7   67.01( 329)    0   0  |    0   0  |   66.61  247 |   66.62  248 |   66.04  262 |   63.12  309  SUN BELT
 250  Abilene Christian       =  66.44    3   5   71.81( 180)    0   0  |    0   0  |   66.37  251 |   66.37  253 |   66.84  245 |   67.56  239  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 251  Georgia Southern        =  66.43    4   8   69.46( 250)    0   0  |    0   0  |   66.35  253 |   66.43  252 |   66.78  246 |   66.46  258  SUN BELT
 252  Bellarmine              =  66.41    5   6   74.29(  93)    0   1  |    0   2  |   66.38  250 |   66.43  251 |   66.47  254 |   68.81  220  ATLANTIC SUN
 253  Milwaukee               =  66.37    1  10   79.67(  22)    0   1  |    0   3  |   66.37  252 |   66.58  249 |   65.97  264 |   64.37  295  HORIZON
 254  UNC Asheville           =  66.22    3   7   71.89( 177)    0   0  |    0   1  |   66.11  254 |   66.09  256 |   66.96  240 |   66.39  261  BIG SOUTH
 255  Oakland                 =  66.17    1  11   84.50(   6)    0   3  |    0   5  |   65.97  260 |   66.22  254 |   66.95  242 |   68.11  230  HORIZON
 256  Dartmouth               =  66.11    3   5   67.51( 318)    0   0  |    0   0  |   66.05  255 |   66.08  257 |   66.45  257 |   64.97  283  IVY
 257  North Dakota            =  66.06    5   6   70.42( 224)    0   0  |    0   1  |   65.97  259 |   66.06  259 |   66.46  256 |   67.84  234  SUMMIT
 258  Vermont                 =  66.06    3  10   70.37( 229)    0   1  |    0   1  |   66.04  256 |   66.09  255 |   66.08  261 |   64.00  298  AM. EAST
 259  Iona                    =  66.06    6   6   65.47( 349)    0   1  |    0   1  |   65.98  258 |   65.99  260 |   66.50  251 |   66.75  253  METRO
 260  Presbyterian            =  66.05    3   7   73.28( 123)    0   0  |    0   2  |   65.98  257 |   65.97  261 |   66.48  253 |   66.01  270  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 261  North Carolina A&T      =  65.75    4   4   64.81( 357)    0   0  |    0   0  |   65.83  261 |   65.56  267 |   65.71  271 |   65.05  281  CAA
 262  Northwestern State      =  65.65    2   6   77.21(  46)    0   0  |    0   1  |   65.62  263 |   65.59  266 |   65.94  265 |   65.47  274  SOUTHLAND
 263  Cal State Bakersfield   =  65.62    4   4   68.44( 291)    0   0  |    0   0  |   65.75  262 |   65.74  263 |   64.86  281 |   64.25  297  BIG WEST
 264  Robert Morris           =  65.59    2   9   73.71( 113)    0   0  |    0   1  |   65.40  267 |   65.41  270 |   66.75  247 |   67.06  247  HORIZON
 265  East Carolina           =  65.56    4   7   66.66( 333)    0   0  |    0   0  |   65.61  264 |   65.61  265 |   65.25  279 |   64.83  285  AMERICAN
 266  Wofford                 =  65.55    3   7   71.44( 191)    0   0  |    0   2  |   65.44  266 |   65.54  268 |   66.03  263 |   66.34  264  SOCON
 267  Longwood                =  65.50    5   5   68.17( 301)    0   0  |    0   0  |   65.50  265 |   65.52  269 |   65.49  273 |   67.24  244  BIG SOUTH
 268  Missouri State          =  65.50    2   5   69.33( 257)    0   0  |    0   0  |   65.29  268 |   65.81  262 |   65.83  269 |   67.57  238  CUSA
 269  Northern Kentucky       =  65.40    5   5   68.15( 302)    0   1  |    0   2  |   64.90  275 |   66.07  258 |   66.32  260 |   70.00  202  HORIZON
 270  Omaha                   =  65.34    3   6   75.35(  67)    0   3  |    0   3  |   65.13  270 |   65.61  264 |   65.77  270 |   67.20  246  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 271  Weber State             =  65.33    3   7   73.52( 117)    0   1  |    0   1  |   65.09  272 |   65.25  272 |   66.50  252 |   68.46  225  BIG SKY
 272  Quinnipiac              =  65.25    3   7   67.98( 307)    0   1  |    0   1  |   65.12  271 |   65.23  273 |   65.85  268 |   65.28  278  METRO
 273  Marist                  =  65.24    3   6   65.53( 346)    0   0  |    0   0  |   65.15  269 |   65.09  274 |   65.91  266 |   65.58  273  METRO
 274  Fairfield               =  65.13    7   4   64.65( 360)    0   0  |    0   0  |   64.89  276 |   65.30  271 |   65.86  267 |   68.84  219  METRO
 275  SIU Edwardsville        =  64.97    3   6   70.14( 234)    0   1  |    0   1  |   64.96  273 |   64.79  278 |   65.39  275 |   65.39  275  OVC
 276  South Dakota            =  64.96    4   8   67.98( 305)    0   1  |    0   1  |   64.87  277 |   65.02  275 |   65.26  277 |   64.58  291  SUMMIT
 277  Lindenwood              =  64.91    2   7   72.28( 156)    0   1  |    0   2  |   64.93  274 |   64.52  281 |   65.54  272 |   64.49  292  OVC
 278  IU Indianapolis         =  64.77    5   6   68.87( 274)    0   0  |    0   0  |   64.78  278 |   64.81  277 |   64.66  282 |   65.33  277  HORIZON
 279  Central Michigan        =  64.73    3   7   73.52( 116)    0   0  |    0   0  |   64.78  279 |   64.89  276 |   64.21  292 |   66.47  257  MAC
 280  Grambling               =  64.65    4   5   72.00( 171)    0   1  |    0   1  |   64.67  280 |   64.65  280 |   64.57  285 |   66.34  265  SWAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 281  Coastal Carolina        =  64.61    4   6   70.39( 228)    0   1  |    0   2  |   64.39  283 |   64.76  279 |   65.28  276 |   66.90  249  SUN BELT
 282  LSU New Orleans         =  64.54    1   8   72.73( 143)    0   2  |    0   3  |   64.39  284 |   64.39  283 |   65.45  274 |   64.72  286  SOUTHLAND
 283  Sacramento State        =  64.47    0   7   74.91(  77)    0   0  |    0   0  |   64.48  281 |   64.45  282 |   64.49  287 |   62.82  313  BIG WEST
 284  Ball State              =  64.44    2   6   72.25( 159)    0   0  |    0   2  |   64.43  282 |   64.36  284 |   64.63  283 |   63.97  299  MAC
 285  Winthrop                =  64.42    1   9   69.94( 238)    0   2  |    0   2  |   64.28  286 |   64.30  285 |   65.25  278 |   64.60  290  BIG SOUTH
 286  Long Island University  =  64.31    2  10   74.71(  81)    0   0  |    0   1  |   64.27  287 |   64.26  286 |   64.60  284 |   65.93  272  NEC
 287  Jacksonville            =  64.25    1   8   78.69(  32)    0   1  |    0   3  |   64.19  289 |   64.24  287 |   64.51  286 |   61.97  323  ATLANTIC SUN
 288  Lehigh                  =  64.12    4   5   66.44( 335)    0   0  |    0   1  |   64.38  285 |   63.44  295 |   64.24  291 |   64.64  287  PATRIOT
 289  East Texas A&M          =  64.07    3   6   77.24(  45)    0   0  |    0   0  |   64.19  288 |   63.96  290 |   63.75  297 |   67.79  236  SOUTHLAND
 290  SE Louisiana            =  64.00    5   7   77.17(  48)    0   2  |    0   3  |   63.87  293 |   64.05  288 |   64.42  288 |   69.42  210  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 291  Eastern Kentucky        =  63.97    2   6   72.67( 144)    0   1  |    0   1  |   64.15  290 |   63.62  294 |   63.87  294 |   64.62  289  UAC
 292  Incarnate Word          =  63.97    0  10   78.90(  29)    0   1  |    0   2  |   63.82  294 |   63.74  293 |   65.06  280 |   62.99  312  SOUTHLAND
 293  Louisiana               =  63.97    1   7   73.10( 130)    0   0  |    0   1  |   63.94  292 |   63.89  291 |   64.25  290 |   62.02  320  SUN BELT
 294  Kansas City             =  63.94    5   7   67.41( 320)    0   0  |    0   0  |   64.07  291 |   64.03  289 |   63.21  305 |   61.20  337  SUMMIT
 295  Lafayette               =  63.79    3   7   68.32( 298)    0   0  |    0   0  |   63.80  295 |   63.81  292 |   63.71  298 |   61.63  327  PATRIOT
 296  Southeast Missouri Stat =  63.51    2   8   73.95( 105)    0   0  |    0   1  |   63.50  296 |   63.41  297 |   63.75  296 |   64.63  288  OVC
 297  Little Rock             =  63.39    2   7   71.42( 193)    0   0  |    0   0  |   63.38  298 |   63.42  296 |   63.35  300 |   62.51  316  UAC
 298  UNC Greensboro          =  63.37    2   7   71.53( 188)    0   0  |    0   1  |   63.39  297 |   63.38  298 |   63.27  302 |   62.22  317  SOCON
 299  Purdue Fort Wayne       =  63.25    4   6   67.74( 312)    0   0  |    0   0  |   63.21  300 |   63.35  299 |   63.27  303 |   66.20  266  HORIZON
 300  Wagner                  =  63.22    1   8   86.63(   4)    0   3  |    0   4  |   63.21  299 |   63.07  301 |   63.52  299 |   64.41  293  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 301  Nicholls                =  63.11    1   9   72.95( 134)    0   0  |    0   1  |   63.07  301 |   63.07  300 |   63.34  301 |   63.94  300  SOUTHLAND
 302  Saint Peter's           =  63.03    2   7   68.78( 281)    0   0  |    0   1  |   62.84  304 |   62.80  304 |   64.25  289 |   63.77  301  METRO
 303  Prairie View A&M        =  63.02    0   8   83.86(   8)    0   1  |    0   4  |   63.07  302 |   63.02  302 |   62.83  308 |   61.52  330  SWAC
 304  Brown                   =  62.91    3   8   65.66( 345)    0   0  |    0   0  |   62.86  303 |   62.87  303 |   63.20  306 |   61.70  325  IVY
 305  UMBC                    =  62.85    4   8   71.14( 204)    0   0  |    0   2  |   62.69  305 |   62.68  307 |   63.82  295 |   66.58  254  AM. EAST
 306  Southern Utah           =  62.77    0  10   76.05(  62)    0   1  |    0   1  |   62.68  306 |   62.72  306 |   63.22  304 |   61.40  332  BIG SKY
 307  Sacred Heart            =  62.65    3   6   65.98( 339)    0   0  |    0   0  |   62.57  307 |   62.60  309 |   63.07  307 |   63.00  311  METRO
 308  Navy                    =  62.57    5   6   65.68( 344)    0   0  |    0   0  |   62.17  309 |   62.72  305 |   64.04  293 |   68.46  224  PATRIOT
 309  Fairleigh Dickinson     =  62.28    5   4   71.62( 186)    0   1  |    0   1  |   62.04  311 |   62.63  308 |   62.62  311 |   66.49  256  NEC
 310  Stetson                 =  62.17    0   7   86.72(   3)    0   2  |    0   3  |   62.17  308 |   62.12  312 |   62.26  313 |   62.22  318  ATLANTIC SUN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 311  North Florida           =  62.09    4   5   71.00( 210)    0   2  |    0   2  |   62.08  310 |   62.09  313 |   62.13  316 |   64.33  296  ATLANTIC SUN
 312  Alabama A&M             =  61.98    3   5   71.12( 206)    0   0  |    0   1  |   61.99  312 |   62.01  314 |   61.90  320 |   63.38  306  SWAC
 313  The Citadel             =  61.95    3   6   71.39( 195)    0   0  |    0   0  |   61.94  313 |   61.94  315 |   61.99  319 |   61.89  324  SOCON
 314  Air Force               =  61.91    5   5   66.65( 334)    0   0  |    0   0  |   61.93  314 |   61.91  317 |   61.85  321 |   63.65  302  MOUNTAIN WEST
 315  Hampton                 =  61.89    1   9   72.25( 158)    0   0  |    0   0  |   61.82  317 |   61.85  318 |   62.24  314 |   61.97  322  CAA
 316  Bryant                  =  61.83    3   8   72.39( 153)    0   0  |    0   0  |   61.90  315 |   61.94  316 |   61.33  326 |   61.59  329  AM. EAST
 317  Central Connecticut     =  61.82    4   5   67.91( 309)    0   0  |    0   0  |   61.55  320 |   62.24  310 |   62.22  315 |   65.37  276  NEC
 318  Morehead State          =  61.82    2   7   71.00( 209)    0   0  |    0   1  |   61.69  318 |   61.70  320 |   62.63  310 |   63.08  310  OVC
 319  North Alabama           =  61.71    2   5   77.94(  41)    0   1  |    0   1  |   61.82  316 |   61.80  319 |   61.03  329 |   62.56  314  UAC
 320  Southern                =  61.56    0   8   88.88(   1)    0   3  |    0   6  |   61.46  321 |   61.56  322 |   62.01  318 |   63.43  305  SWAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 321  Stonehill               =  61.54    3   6   74.09( 100)    0   1  |    0   1  |   61.38  322 |   61.59  321 |   62.11  317 |   63.56  304  NEC
 322  Cleveland State         =  61.53    3   5   71.24( 199)    0   0  |    0   0  |   61.18  324 |   62.19  311 |   61.83  322 |   64.39  294  HORIZON
 323  New Hampshire           =  61.43    5   7   68.33( 296)    0   0  |    0   2  |   61.58  319 |   61.38  324 |   60.87  330 |   62.55  315  AM. EAST
 324  South Carolina Upstate  =  61.34    3   8   66.00( 338)    0   0  |    0   0  |   61.14  325 |   61.17  325 |   62.47  312 |   61.29  334  BIG SOUTH
 325  Le Moyne                =  61.26    2   9   71.07( 208)    0   1  |    0   1  |   61.23  323 |   61.14  326 |   61.64  323 |   61.09  338  NEC
 326  Mercyhurst              =  61.10    4   7   72.93( 135)    0   1  |    0   2  |   61.08  326 |   61.00  327 |   61.36  325 |   65.25  280  NEC
 327  Detroit Mercy           =  61.07    1   8   73.87( 108)    0   1  |    0   2  |   60.48  332 |   61.52  323 |   62.76  309 |   65.27  279  HORIZON
 328  Bucknell                =  61.01    3   9   72.97( 133)    0   1  |    0   1  |   60.94  328 |   60.87  328 |   61.56  324 |   63.34  307  PATRIOT
 329  Chicago State           =  60.87    4   9   76.21(  61)    0   1  |    0   2  |   61.00  327 |   60.41  331 |   61.19  327 |   64.90  284  NEC
 330  West Florida            =  60.79    1   8   70.29( 230)    0   0  |    0   1  |   60.83  330 |   60.83  329 |   60.53  332 |   58.59  350  ATLANTIC SUN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 331  UTSA                    =  60.42    4   7   67.77( 311)    0   0  |    0   1  |   60.84  329 |   59.67  340 |   60.00  337 |   62.11  319  AMERICAN
 332  VMI                     =  60.40    4   5   64.31( 363)    0   0  |    0   1  |   60.55  331 |   60.42  330 |   59.75  339 |   58.60  349  SOCON
 333  Manhattan               =  60.32    4   7   65.12( 351)    0   1  |    0   1  |   60.29  335 |   60.00  336 |   61.06  328 |   61.38  333  METRO
 334  Army                    =  60.31    4   7   64.78( 358)    0   1  |    0   1  |   60.35  333 |   60.12  335 |   60.52  333 |   61.03  339  PATRIOT
 335  New Haven               =  60.29    3   6   67.03( 328)    0   0  |    0   0  |   60.32  334 |   60.20  334 |   60.35  335 |   61.66  326  NEC
 336  Binghamton              =  60.21    5   5   66.18( 336)    0   0  |    0   0  |   60.28  336 |   60.27  333 |   59.76  338 |   61.48  331  AM. EAST
 337  Southern Indiana        =  59.99    1   8   70.01( 237)    0   1  |    0   1  |   59.99  337 |   59.99  337 |   60.03  336 |   58.27  351  OVC
 338  West Georgia            =  59.91    1   7   72.90( 139)    0   1  |    0   1  |   59.78  338 |   59.90  338 |   60.46  334 |   61.24  336  UAC
 339  Mount St. Mary's        =  59.89    3   7   64.54( 361)    0   0  |    0   0  |   59.49  341 |   60.39  332 |   60.69  331 |   61.99  321  METRO
 340  Maine                   =  59.64    4   9   68.81( 277)    0   0  |    0   0  |   59.70  339 |   59.69  339 |   59.29  344 |   61.24  335  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 341  Alabama State           =  59.47    1   7   83.67(  10)    0   2  |    0   3  |   59.50  340 |   59.48  341 |   59.33  343 |   63.31  308  SWAC
 342  Texas Southern          =  59.27    0   9   79.56(  23)    0   0  |    0   2  |   59.20  342 |   59.24  342 |   59.62  341 |   58.65  348  SWAC
 343  Niagara                 =  58.97    4   6   64.77( 359)    0   2  |    0   2  |   58.87  344 |   58.94  344 |   59.45  342 |   60.62  340  METRO
 344  Delaware State          =  58.95    3   7   64.40( 362)    0   0  |    0   0  |   58.97  343 |   58.99  343 |   58.80  347 |   57.04  356  MEAC
 345  Loyola Maryland         =  58.78    2   7   68.86( 275)    0   1  |    0   1  |   58.55  346 |   58.80  345 |   59.71  340 |   60.46  341  PATRIOT
 346  South Carolina State    =  58.60    3   7   68.38( 294)    0   0  |    0   0  |   58.63  345 |   58.62  347 |   58.46  349 |   59.25  346  MEAC
 347  Norfolk State           =  58.55    1  10   73.75( 112)    0   0  |    0   1  |   58.30  349 |   58.75  346 |   59.21  345 |   59.73  343  MEAC
 348  Eastern Illinois        =  58.43    1  10   77.95(  40)    0   2  |    0   4  |   58.32  348 |   58.36  348 |   59.06  346 |   59.30  345  OVC
 349  UL Monroe               =  58.37    0  11   79.80(  21)    0   1  |    0   4  |   58.55  347 |   58.10  350 |   58.08  350 |   55.21  360  SUN BELT
 350  North Carolina Central  =  58.10    0  10   75.72(  65)    0   1  |    0   2  |   58.15  350 |   58.16  349 |   57.80  351 |   54.98  361  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 351  Jackson State           =  57.99    2   7   83.77(   9)    0   2  |    0   4  |   58.09  351 |   58.03  351 |   57.48  354 |   61.63  328  SWAC
 352  NJIT                    =  57.56    3  11   70.61( 220)    0   0  |    0   1  |   57.38  354 |   57.46  353 |   58.50  348 |   60.44  342  AM. EAST
 353  Western Illinois        =  57.55    1  11   70.62( 219)    0   0  |    0   3  |   57.59  352 |   57.53  352 |   57.37  355 |   53.42  364  OVC
 354  UAlbany                 =  57.41    3   9   65.47( 348)    0   0  |    0   0  |   57.39  353 |   57.34  354 |   57.62  353 |   59.52  344  AM. EAST
 355  Coppin State            =  56.84    1  10   79.31(  26)    0   1  |    0   1  |   56.92  355 |   56.96  355 |   56.28  357 |   54.76  362  MEAC
 356  Mississippi Valley Stat =  56.68    0   9   86.74(   2)    0   2  |    0   3  |   56.78  356 |   56.85  356 |   55.96  358 |   50.65  365  SWAC
 357  Holy Cross              =  56.64    1   9   67.25( 322)    0   0  |    0   0  |   56.44  358 |   56.53  357 |   57.68  352 |   57.74  353  PATRIOT
 358  Gardner-Webb            =  56.48    1   8   71.50( 189)    0   2  |    0   2  |   56.48  357 |   56.52  358 |   56.43  356 |   54.15  363  BIG SOUTH
 359  Morgan State            =  55.49    2   7   63.61( 364)    0   0  |    0   0  |   55.34  359 |   55.71  359 |   55.70  361 |   57.02  357  MEAC
 360  Maryland Eastern Shore  =  55.29    0  12   76.51(  57)    0   0  |    0   0  |   55.25  360 |   55.71  360 |   54.71  363 |   55.96  358  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 13
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.96]       [  3.99]       [  4.17]       [  3.38]
 361  Rider                   =  54.92    2  10   71.40( 194)    0   2  |    0   2  |   54.78  361 |   54.82  361 |   55.72  360 |   57.59  354  METRO
 362  Canisius                =  54.84    3   8   65.20( 350)    0   0  |    0   0  |   54.62  362 |   54.81  362 |   55.81  359 |   58.20  352  METRO
 363  Florida A&M             =  53.42    0  10   72.56( 147)    0   0  |    0   1  |   53.17  363 |   53.13  363 |   55.04  362 |   57.42  355  SWAC
 364  Alcorn State            =  51.70    0  11   80.06(  18)    0   1  |    0   2  |   51.32  364 |   52.18  364 |   52.42  364 |   55.77  359  SWAC
 365  Arkansas-Pine Bluff     =  47.01    0  12   84.80(   5)    0   2  |    0   6  |   46.41  365 |   47.71  365 |   48.31  365 |   58.75  347  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         86.60     16   Vanderbilt
   2  BIG 12                      86.42     16   Houston
   3  BIG TEN                     85.31     18   Illinois
   4  BIG EAST                    84.42     11   St. John's
   5  ACC                         83.72     18   Duke
   6  PAC-12                      81.62      9   Utah State
   7  A10                         76.20     14   Saint Louis
   8  MOUNTAIN WEST               75.00     10   New Mexico
   9  WCC                         74.52     10   Saint Mary's
  10  AMERICAN                    73.39     13   Wichita State
  11  MVC                         72.67     11   Murray State
  12  CUSA                        71.21     10   Sam Houston
  13  MAC                         70.54     12   Akron
  14  BIG WEST                    70.09     12   UC Santa Barbara
  15  CAA                         69.35     13   UNC Wilmington
  16  IVY                         69.27      8   Yale
  17  BIG SKY                     68.41     11   Montana State
  18  SUN BELT                    68.38     14   App State
  19  SOUTHLAND                   68.24     12   McNeese
  20  SUMMIT                      67.44      8   St. Thomas
  21  SOCON                       67.31     11   Furman
  22  HORIZON                     66.55     12   Wright State
  23  BIG SOUTH                   66.33      9   High Point
  24  UAC                         66.18      9   Central Arkansas
  25  ATLANTIC SUN                64.99      8   Queens University
  26  OVC                         63.94      9   UT Martin
  27  PATRIOT                     63.53     10   American University
  28  METRO                       62.94     13   Siena
  29  NEC                         61.86      9   Long Island University
  30  AM. EAST                    61.56      9   UMass Lowell
  31  MEAC                        58.87      8   Howard
  32  SWAC                        58.72     12   Bethune-Cookman
```
