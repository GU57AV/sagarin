# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)

Ratings through 2026-11-26. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 November 26 Thursday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 4.67 = 9.7 points. The chance of winning is about
NORMDIST(margin / 11.4): a 9.7-point favourite wins 80% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
   1  Illinois                = 100.17    6   1   69.39( 244)    1   1  |    1   1  |  100.52    1 |   99.73    1 |   99.51    1 |   92.97    5  BIG TEN
   2  Houston                 =  95.58    6   0   78.72(  43)    2   0  |    2   0  |   95.66    2 |   95.67    2 |   95.07    2 |   94.80    2  BIG 12
   3  Duke                    =  94.64    5   2   75.66(  95)    1   2  |    1   2  |   94.80    3 |   94.27    3 |   94.62    3 |   93.25    4  ACC
   4  Arizona                 =  93.81    7   1   80.75(  28)    1   1  |    3   1  |   93.77    4 |   93.78    4 |   94.04    4 |   95.11    1  BIG 12
   5  Michigan                =  92.62    3   3   78.96(  38)    0   1  |    1   1  |   92.28    5 |   93.35    5 |   92.70    5 |   92.13    6  BIG TEN
   6  Vanderbilt              =  92.07    7   0   69.93( 223)    0   0  |    1   0  |   92.16    6 |   92.14    6 |   91.57    8 |   91.19    7  SEC
   7  Gonzaga                 =  91.92    4   1   76.08(  82)    1   0  |    1   1  |   92.02    7 |   91.72    8 |   91.86    6 |   89.44   15  PAC-12
   8  Florida                 =  91.92    7   1   78.84(  40)    1   1  |    3   1  |   91.94    8 |   91.96    7 |   91.75    7 |   94.24    3  SEC
   9  St. John's              =  91.45    6   0   67.90( 286)    0   0  |    0   0  |   91.52    9 |   91.39   10 |   91.29    9 |   90.15   12  BIG EAST
  10  UConn                   =  91.42    4   2   82.96(  16)    1   2  |    2   2  |   91.46   10 |   91.50    9 |   91.10   10 |   90.46   10  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
  11  Utah State              =  91.05    6   0   64.86( 339)    0   0  |    0   0  |   91.18   11 |   90.89   13 |   90.75   12 |   87.05   24  PAC-12
  12  Michigan State          =  90.80    5   1   71.47( 181)    1   1  |    1   1  |   90.83   14 |   90.91   12 |   90.46   13 |   90.63    9  BIG TEN
  13  Kansas                  =  90.79    6   1   75.92(  87)    0   1  |    1   1  |   90.90   13 |   90.92   11 |   90.08   14 |   88.99   17  BIG 12
  14  UCLA                    =  90.77    6   0   62.71( 355)    1   0  |    1   0  |   90.98   12 |   90.70   14 |   89.98   15 |   87.70   21  BIG TEN
  15  Iowa State              =  90.59    4   1   67.46( 297)    0   0  |    1   0  |   90.52   15 |   90.53   15 |   91.02   11 |   90.88    8  BIG 12
  16  Texas Tech              =  90.20    5   1   66.14( 320)    1   0  |    1   1  |   90.25   16 |   90.21   16 |   89.92   16 |   88.26   19  BIG 12
  17  Nebraska                =  90.05    7   0   67.79( 287)    0   0  |    0   0  |   90.09   17 |   90.14   17 |   89.70   17 |   89.84   13  BIG TEN
  18  Virginia                =  89.61    8   0   68.47( 269)    0   0  |    2   0  |   89.68   18 |   89.59   18 |   89.34   18 |   89.82   14  ACC
  19  Alabama                 =  89.44    5   1   72.68( 152)    0   0  |    1   1  |   89.46   19 |   89.47   19 |   89.32   19 |   89.02   16  SEC
  20  Iowa                    =  88.40    4   2   71.89( 167)    0   0  |    0   0  |   88.42   20 |   88.38   20 |   88.37   21 |   84.98   30  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
  21  Tennessee               =  88.27    6   0   68.28( 275)    1   0  |    1   0  |   88.25   22 |   88.26   22 |   88.34   22 |   90.26   11  SEC
  22  BYU                     =  88.23    7   1   73.84( 124)    0   0  |    1   1  |   88.25   21 |   88.33   21 |   87.93   23 |   88.22   20  BIG 12
  23  Purdue                  =  88.13    4   3   71.65( 175)    0   1  |    0   1  |   88.03   24 |   88.16   23 |   88.51   20 |   85.95   27  BIG TEN
  24  Texas                   =  87.97    6   0   58.82( 365)    0   0  |    1   0  |   88.09   23 |   88.04   24 |   87.34   25 |   86.01   26  SEC
  25  Miami                   =  87.67    5   2   61.14( 362)    0   1  |    0   2  |   87.70   25 |   87.70   25 |   87.44   24 |   83.68   39  ACC
  26  Baylor                  =  87.52    5   1   66.66( 305)    1   1  |    1   1  |   87.56   27 |   87.66   26 |   87.04   27 |   84.36   36  BIG 12
  27  Texas A&M               =  87.47    6   1   67.77( 289)    0   0  |    2   0  |   87.57   26 |   87.60   27 |   86.81   29 |   84.83   31  SEC
  28  Louisville              =  87.03    4   1   68.74( 259)    1   0  |    1   0  |   86.94   29 |   87.17   28 |   87.13   26 |   88.32   18  ACC
  29  Saint Mary's            =  86.93    5   1   72.98( 144)    0   0  |    1   0  |   86.99   28 |   86.91   29 |   86.71   30 |   85.22   29  WCC
  30  Arkansas                =  86.67    4   2   66.25( 314)    0   1  |    0   2  |   86.59   32 |   86.69   31 |   86.95   28 |   86.56   25  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
  31  Ole Miss                =  86.60    6   1   70.66( 204)    1   1  |    1   1  |   86.67   31 |   86.74   30 |   86.01   32 |   83.19   47  SEC
  32  USC                     =  86.37    7   0   67.76( 291)    0   0  |    0   0  |   86.80   30 |   85.63   34 |   85.87   33 |   82.92   51  BIG TEN
  33  North Carolina          =  86.19    5   1   68.63( 263)    0   0  |    0   1  |   86.17   34 |   86.18   32 |   86.30   31 |   85.29   28  ACC
  34  Missouri                =  86.14    6   1   63.04( 353)    0   0  |    1   1  |   86.56   33 |   85.49   35 |   85.53   34 |   81.73   60  SEC
  35  LSU                     =  85.92    7   0   65.80( 327)    1   0  |    1   0  |   86.06   35 |   86.09   33 |   85.02   41 |   84.68   35  SEC
  36  Saint Louis             =  85.34    4   3   77.43(  62)    0   0  |    1   1  |   85.74   36 |   84.45   44 |   85.23   37 |   83.65   40  A10
  37  Ohio State              =  85.33    4   3   73.21( 137)    0   3  |    0   3  |   85.31   38 |   85.31   36 |   85.49   35 |   84.31   37  BIG TEN
  38  Indiana                 =  85.33    7   0   69.23( 249)    0   0  |    1   0  |   85.37   37 |   85.29   37 |   85.22   38 |   87.27   23  BIG TEN
  39  Auburn                  =  85.24    4   3   74.55( 109)    0   1  |    0   2  |   85.26   39 |   85.28   38 |   85.12   39 |   82.61   53  SEC
  40  NC State                =  85.08    6   1   68.03( 283)    0   0  |    0   1  |   85.09   40 |   85.08   39 |   85.02   40 |   84.73   33  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
  41  Georgia                 =  84.95    6   0   65.82( 325)    0   0  |    1   0  |   84.90   44 |   84.89   41 |   85.26   36 |   87.54   22  SEC
  42  TCU                     =  84.92    5   1   65.80( 326)    1   0  |    1   1  |   85.01   42 |   84.86   42 |   84.65   42 |   83.55   41  BIG 12
  43  Cincinnati              =  84.87    5   1   68.09( 282)    0   0  |    0   1  |   84.92   43 |   84.91   40 |   84.61   43 |   83.34   44  BIG 12
  44  Oklahoma State          =  84.72    5   2   71.42( 182)    0   0  |    0   2  |   85.06   41 |   84.19   46 |   84.21   44 |   80.31   72  BIG 12
  45  West Virginia           =  84.52    4   2   74.69( 107)    0   2  |    1   2  |   84.61   45 |   84.61   43 |   83.95   47 |   82.37   55  BIG 12
  46  Minnesota               =  84.31    7   0   69.47( 240)    0   0  |    2   0  |   84.42   46 |   84.37   45 |   83.71   48 |   83.03   49  BIG TEN
  47  Seton Hall              =  83.87    6   1   73.32( 136)    0   1  |    1   1  |   83.85   50 |   83.83   49 |   84.09   45 |   84.69   34  BIG EAST
  48  San Diego State         =  83.85    5   1   70.07( 217)    0   1  |    0   1  |   83.89   48 |   83.88   47 |   83.61   49 |   83.09   48  PAC-12
  49  Florida State           =  83.81    6   1   64.28( 345)    0   1  |    0   1  |   83.87   49 |   83.86   48 |   83.50   50 |   81.35   64  ACC
  50  Marquette               =  83.74    4   3   69.89( 227)    0   2  |    0   3  |   84.11   47 |   83.15   51 |   83.21   51 |   78.12   85  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
  51  Wisconsin               =  83.59    5   2   66.52( 307)    0   0  |    0   1  |   83.56   51 |   83.40   50 |   84.07   46 |   83.92   38  BIG TEN
  52  Virginia Tech           =  82.74    6   1   70.76( 200)    1   0  |    1   1  |   82.72   52 |   83.07   52 |   82.20   58 |   82.85   52  ACC
  53  Grand Canyon            =  82.61    6   0   65.77( 329)    0   0  |    1   0  |   82.67   53 |   82.58   55 |   82.41   55 |   82.99   50  MOUNTAIN WEST
  54  DePaul                  =  82.58    6   0   68.68( 261)    1   0  |    1   0  |   82.61   54 |   82.69   53 |   82.24   57 |   81.43   62  BIG EAST
  55  Villanova               =  82.56    5   2   66.91( 304)    1   0  |    1   0  |   82.51   57 |   82.60   54 |   82.65   53 |   83.41   43  BIG EAST
  56  New Mexico              =  82.48    4   2   66.17( 317)    0   0  |    0   0  |   82.55   56 |   82.57   56 |   82.00   60 |   81.42   63  MOUNTAIN WEST
  57  Pittsburgh              =  82.44    7   0   71.07( 190)    0   0  |    0   0  |   82.50   58 |   82.54   57 |   82.01   59 |   82.21   56  ACC
  58  Creighton               =  82.30    5   1   72.88( 146)    2   0  |    2   0  |   82.60   55 |   81.43   65 |   82.66   52 |   81.91   58  BIG EAST
  59  SMU                     =  82.27    6   1   62.25( 357)    0   1  |    0   1  |   82.31   59 |   82.11   58 |   82.38   56 |   83.31   45  ACC
  60  Kentucky                =  82.12    4   2   68.30( 274)    0   1  |    0   2  |   82.05   60 |   82.03   60 |   82.60   54 |   84.78   32  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
  61  VCU                     =  81.86    5   2   75.88(  90)    0   0  |    0   0  |   81.84   62 |   81.86   61 |   82.00   61 |   83.19   46  A10
  62  Xavier                  =  81.84    6   1   68.56( 265)    0   1  |    1   1  |   81.92   61 |   82.08   59 |   81.04   66 |   80.20   73  BIG EAST
  63  South Florida           =  81.77    4   3   68.19( 279)    0   0  |    0   0  |   81.75   64 |   81.76   63 |   81.86   62 |   79.60   78  AMERICAN
  64  Nevada                  =  81.76    5   2   74.66( 108)    0   0  |    1   0  |   81.79   63 |   81.80   62 |   81.56   63 |   80.98   67  MOUNTAIN WEST
  65  Notre Dame              =  81.57    7   1   70.70( 203)    0   1  |    1   1  |   81.64   65 |   81.64   64 |   81.14   65 |   81.76   59  ACC
  66  Wichita State           =  81.30    5   1   72.48( 155)    0   0  |    0   1  |   81.38   66 |   81.15   67 |   81.23   64 |   80.82   68  AMERICAN
  67  Providence              =  81.12    5   3   75.68(  94)    0   3  |    0   3  |   81.14   67 |   81.15   66 |   81.01   68 |   80.99   66  BIG EAST
  68  Wake Forest             =  81.01    6   1   66.42( 311)    0   1  |    0   1  |   81.00   68 |   81.00   68 |   81.03   67 |   81.57   61  ACC
  69  High Point              =  80.93    7   0   70.01( 220)    0   0  |    1   0  |   81.00   69 |   80.91   69 |   80.67   70 |   82.55   54  BIG SOUTH
  70  Santa Clara             =  80.85    6   2   73.44( 130)    0   0  |    0   0  |   80.84   70 |   80.87   70 |   80.89   69 |   83.42   42  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
  71  Arizona State           =  80.58    5   1   66.31( 312)    0   0  |    0   1  |   80.61   71 |   80.63   71 |   80.37   73 |   80.43   71  BIG 12
  72  California              =  80.35    4   2   68.01( 284)    0   1  |    0   2  |   80.35   73 |   80.27   72 |   80.50   72 |   79.30   79  ACC
  73  Washington              =  80.16    4   2   71.71( 173)    0   1  |    0   1  |   80.09   74 |   80.11   74 |   80.54   71 |   81.91   57  BIG TEN
  74  George Washington       =  80.06    4   2   66.55( 306)    0   0  |    0   0  |   80.41   72 |   79.47   81 |   79.66   76 |   76.88   97  A10
  75  Boise State             =  79.99    3   2   71.86( 169)    0   1  |    0   1  |   79.97   77 |   80.12   73 |   79.83   75 |   79.85   75  PAC-12
  76  Mississippi State       =  79.93    5   2   72.68( 151)    0   0  |    0   0  |   80.04   75 |   80.02   75 |   79.33   80 |   78.29   84  SEC
  77  Murray State            =  79.89    6   1   67.91( 285)    0   0  |    0   1  |   79.98   76 |   79.98   76 |   79.31   81 |   77.86   88  MVC
  78  Clemson                 =  79.73    4   4   69.47( 239)    0   0  |    0   1  |   79.64   80 |   79.69   79 |   80.17   74 |   79.60   77  ACC
  79  Butler                  =  79.67    4   3   69.21( 252)    0   1  |    0   1  |   79.68   79 |   79.74   77 |   79.45   79 |   77.84   89  BIG EAST
  80  Wyoming                 =  79.65    4   2   73.06( 141)    0   0  |    0   1  |   79.71   78 |   79.72   78 |   79.29   82 |   77.63   93  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
  81  Georgetown              =  79.50    6   0   62.13( 358)    0   0  |    0   0  |   79.45   81 |   79.62   80 |   79.52   78 |   81.24   65  BIG EAST
  82  UCF                     =  79.29    4   2   70.09( 215)    0   1  |    0   1  |   79.22   84 |   79.26   83 |   79.65   77 |   80.59   69  BIG 12
  83  Rutgers                 =  79.24    5   2   65.86( 324)    0   1  |    0   1  |   79.30   83 |   79.30   82 |   78.87   85 |   76.22  104  BIG TEN
  84  Syracuse                =  79.02    5   2   65.41( 333)    0   1  |    0   2  |   79.30   82 |   78.42   89 |   78.89   84 |   78.88   81  ACC
  85  Oregon                  =  79.00    3   2   69.49( 238)    0   1  |    0   1  |   79.05   86 |   79.09   84 |   78.60   88 |   77.28   94  BIG TEN
  86  Memphis                 =  78.98    5   1   80.85(  25)    1   1  |    2   1  |   79.12   85 |   78.89   85 |   78.49   89 |   80.48   70  AMERICAN
  87  Stanford                =  78.89    5   3   70.89( 196)    0   0  |    0   1  |   78.88   88 |   78.81   87 |   79.04   83 |   78.98   80  ACC
  88  Oregon State            =  78.80    8   0   65.89( 323)    0   0  |    0   0  |   78.93   87 |   78.87   86 |   78.11   92 |   77.70   91  PAC-12
  89  Illinois State          =  78.64    2   4   80.49(  29)    0   1  |    0   2  |   78.65   89 |   78.65   88 |   78.61   87 |   76.27  103  MVC
  90  Colorado                =  78.34    3   4   75.24( 101)    0   0  |    0   1  |   78.36   92 |   78.33   90 |   78.29   90 |   77.11   96  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
  91  Davidson                =  78.29    5   2   69.55( 237)    0   0  |    0   0  |   78.39   91 |   78.09   94 |   78.24   91 |   75.66  112  A10
  92  Maryland                =  78.21    3   3   70.09( 216)    0   2  |    0   2  |   78.40   90 |   77.83   98 |   78.05   93 |   74.70  118  BIG TEN
  93  Wright State            =  78.16    5   2   72.70( 150)    0   0  |    0   0  |   78.30   93 |   78.29   91 |   77.36  101 |   75.86  108  HORIZON
  94  Oklahoma                =  78.10    4   2   60.93( 363)    0   0  |    0   0  |   77.93   95 |   78.11   93 |   78.83   86 |   80.01   74  SEC
  95  George Mason            =  78.03    6   1   62.52( 356)    0   0  |    0   0  |   78.03   94 |   78.03   96 |   78.03   94 |   76.72   99  A10
  96  McNeese                 =  77.85    1   2   77.17(  66)    0   0  |    0   0  |   77.79   97 |   78.06   95 |   77.70   97 |   77.78   90  SOUTHLAND
  97  Tulsa                   =  77.83    3   3   72.37( 157)    0   0  |    0   0  |   77.84   96 |   77.79   99 |   77.88   95 |   78.10   86  AMERICAN
  98  South Carolina          =  77.74    5   1   61.37( 361)    0   0  |    0   1  |   77.79   98 |   77.69  101 |   77.62   99 |   77.27   95  SEC
  99  Miami (OH)              =  77.74    5   0   69.21( 250)    0   0  |    0   0  |   77.76   99 |   77.72  100 |   77.65   98 |   79.60   76  MAC
 100  Northwestern            =  77.66    4   3   69.90( 225)    0   0  |    0   0  |   77.42  100 |   78.12   92 |   77.84   96 |   78.39   83  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 101  Utah Valley             =  77.22    4   1   73.83( 125)    0   0  |    0   0  |   77.24  101 |   77.24  103 |   77.13  103 |   78.87   82  BIG WEST
 102  Akron                   =  77.19    3   3   70.16( 214)    0   0  |    0   0  |   77.19  102 |   77.06  104 |   77.40  100 |   76.01  106  MAC
 103  Colorado State          =  77.06    5   3   73.05( 142)    0   1  |    0   1  |   76.91  104 |   77.33  102 |   77.16  102 |   78.01   87  PAC-12
 104  Sam Houston             =  76.96    2   4   85.58(   6)    0   2  |    0   2  |   77.04  103 |   76.86  105 |   76.83  104 |   75.23  115  CUSA
 105  Seattle U               =  76.88    5   2   68.28( 276)    0   0  |    0   0  |   76.44  106 |   77.94   97 |   76.79  105 |   75.41  113  WCC
 106  St. Bonaventure         =  76.67    7   1   67.34( 302)    0   0  |    0   0  |   76.72  105 |   76.65  106 |   76.50  106 |   76.70  100  A10
 107  Kansas State            =  76.13    3   3   70.91( 193)    0   1  |    0   1  |   76.27  107 |   75.81  109 |   76.11  108 |   75.69  111  BIG 12
 108  UC Santa Barbara        =  76.11    4   0   68.22( 278)    0   0  |    0   0  |   76.18  108 |   76.19  107 |   75.63  112 |   75.83  110  BIG WEST
 109  St. Thomas              =  75.92    4   4   70.91( 194)    0   0  |    0   1  |   75.96  109 |   75.70  113 |   76.12  107 |   72.74  152  SUMMIT
 110  Rhode Island            =  75.83    6   1   63.60( 349)    0   0  |    0   0  |   75.93  110 |   75.79  110 |   75.49  113 |   75.28  114  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 111  Belmont                 =  75.80    3   3   71.56( 177)    0   0  |    0   0  |   75.73  114 |   75.83  108 |   76.06  109 |   76.86   98  MVC
 112  Stephen F. Austin       =  75.80    4   1   70.65( 205)    0   0  |    0   0  |   75.77  112 |   75.78  111 |   75.98  110 |   77.67   92  SOUTHLAND
 113  Boston College          =  75.72    6   0   60.59( 364)    0   0  |    0   0  |   75.78  111 |   75.77  112 |   75.31  116 |   76.00  107  ACC
 114  Western Kentucky        =  75.66    3   2   74.33( 114)    0   0  |    0   0  |   75.74  113 |   75.63  115 |   75.39  115 |   73.55  140  CUSA
 115  Montana State           =  75.66    2   4   81.53(  23)    0   2  |    0   2  |   75.69  116 |   75.70  114 |   75.45  114 |   73.59  139  BIG SKY
 116  Washington State        =  75.56    2   4   78.75(  41)    0   1  |    0   1  |   75.55  117 |   75.49  116 |   75.73  111 |   73.71  133  PAC-12
 117  Texas State             =  75.53    7   0   65.71( 330)    0   0  |    0   0  |   75.71  115 |   75.39  117 |   74.98  118 |   73.26  143  PAC-12
 118  Penn State              =  75.06    5   2   63.57( 350)    0   0  |    0   0  |   75.12  118 |   75.13  118 |   74.71  121 |   74.45  121  BIG TEN
 119  UNC Wilmington          =  74.95    4   1   68.82( 257)    0   0  |    0   0  |   74.95  119 |   74.96  119 |   74.94  120 |   74.98  117  CAA
 120  UNLV                    =  74.89    4   3   74.14( 119)    0   1  |    0   2  |   74.87  120 |   74.87  120 |   74.97  119 |   76.38  101  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 121  Charlotte               =  74.75    5   2   72.72( 149)    0   0  |    0   1  |   74.77  121 |   74.78  121 |   74.59  123 |   74.52  120  AMERICAN
 122  Dayton                  =  74.70    3   4   67.77( 290)    0   0  |    0   1  |   74.60  123 |   74.66  122 |   75.19  117 |   74.61  119  A10
 123  UC Irvine               =  74.65    1   3   73.16( 140)    0   0  |    0   0  |   74.66  122 |   74.63  123 |   74.64  122 |   72.80  151  BIG WEST
 124  Pacific                 =  74.53    3   2   68.36( 273)    0   0  |    0   0  |   74.55  124 |   74.54  124 |   74.43  124 |   74.40  122  WCC
 125  Richmond                =  74.12    4   3   72.44( 156)    0   0  |    0   0  |   74.22  125 |   74.05  126 |   73.79  130 |   73.65  136  A10
 126  Yale                    =  74.10    4   4   75.07( 102)    0   0  |    0   1  |   74.04  127 |   74.05  127 |   74.43  125 |   76.19  105  IVY
 127  Saint Joseph's          =  74.09    5   1   66.30( 313)    0   0  |    0   0  |   74.08  126 |   74.07  125 |   74.21  126 |   76.37  102  A10
 128  Furman                  =  73.82    5   1   69.00( 253)    0   0  |    0   0  |   73.86  129 |   73.87  128 |   73.56  132 |   73.65  135  SOCON
 129  Columbia                =  73.81    5   1   65.61( 331)    0   0  |    0   0  |   73.95  128 |   73.38  133 |   74.01  127 |   73.15  147  IVY
 130  Cal State Fullerton     =  73.66    2   2   82.73(  17)    0   1  |    0   2  |   73.68  130 |   73.66  129 |   73.59  131 |   72.70  154  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 131  Florida Atlantic        =  73.62    4   1   67.77( 288)    0   0  |    0   0  |   73.58  131 |   73.59  130 |   73.83  129 |   75.86  109  AMERICAN
 132  Hofstra                 =  73.61    1   3   75.58(  98)    0   0  |    0   0  |   73.54  132 |   73.55  131 |   73.99  128 |   74.34  123  CAA
 133  North Texas             =  73.37    2   2   73.00( 143)    0   0  |    0   0  |   73.37  133 |   73.43  132 |   73.30  136 |   73.84  132  AMERICAN
 134  UIC                     =  73.31    3   3   68.26( 277)    0   0  |    0   1  |   73.32  134 |   73.25  135 |   73.37  135 |   73.97  130  MVC
 135  UAB                     =  73.25    4   3   70.23( 213)    0   0  |    0   0  |   73.21  135 |   73.16  136 |   73.55  133 |   74.19  128  AMERICAN
 136  Toledo                  =  73.21    3   3   74.46( 110)    0   1  |    0   1  |   73.18  137 |   73.28  134 |   73.23  138 |   73.66  134  MAC
 137  Southern Illinois       =  73.20    2   4   69.78( 229)    0   0  |    0   0  |   73.18  136 |   73.15  137 |   73.41  134 |   71.05  176  MVC
 138  Duquesne                =  73.09    4   2   70.50( 208)    0   0  |    0   0  |   73.07  138 |   73.08  139 |   73.19  140 |   75.22  116  A10
 139  Utah                    =  73.04    3   3   68.50( 268)    0   0  |    0   1  |   73.00  139 |   73.02  140 |   73.25  137 |   73.92  131  BIG 12
 140  Liberty                 =  72.95    3   3   72.09( 162)    0   0  |    0   0  |   72.94  141 |   72.91  142 |   73.06  142 |   73.65  137  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 141  Arkansas State          =  72.95    5   2   68.41( 270)    0   1  |    0   1  |   72.83  145 |   73.12  138 |   73.14  141 |   74.01  129  SUN BELT
 142  UT Rio Grande Valley    =  72.94    2   2   70.91( 195)    0   0  |    0   0  |   72.90  143 |   72.88  143 |   73.22  139 |   73.18  145  SOUTHLAND
 143  App State               =  72.92    4   3   76.03(  84)    0   0  |    0   1  |   72.96  140 |   72.95  141 |   72.67  149 |   73.15  146  SUN BELT
 144  James Madison           =  72.84    4   2   71.31( 184)    0   0  |    0   0  |   72.90  142 |   72.78  146 |   72.70  147 |   71.72  165  SUN BELT
 145  Central Arkansas        =  72.84    3   3   77.84(  55)    0   0  |    0   3  |   72.88  144 |   72.83  144 |   72.67  148 |   72.71  153  UAC
 146  Pennsylvania            =  72.68    3   3   73.39( 131)    0   1  |    0   1  |   72.66  147 |   72.67  150 |   72.84  144 |   72.82  149  IVY
 147  Loyola Marymount        =  72.67    4   3   67.13( 303)    0   0  |    0   0  |   72.60  150 |   72.69  148 |   72.91  143 |   71.72  164  WCC
 148  Fordham                 =  72.66    5   2   66.45( 310)    0   1  |    0   1  |   72.61  149 |   72.81  145 |   72.58  151 |   73.44  142  A10
 149  William & Mary          =  72.66    4   2   70.87( 197)    0   1  |    0   1  |   72.63  148 |   72.73  147 |   72.63  150 |   74.26  126  CAA
 150  Kennesaw State          =  72.64    3   3   68.69( 260)    0   1  |    0   1  |   72.71  146 |   72.46  151 |   72.70  146 |   72.05  161  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 151  San Francisco           =  72.62    4   3   68.10( 281)    0   0  |    0   0  |   72.57  152 |   72.68  149 |   72.71  145 |   73.62  138  WCC
 152  Valparaiso              =  72.46    3   2   71.62( 176)    1   0  |    1   0  |   72.57  151 |   72.31  154 |   72.27  154 |   73.50  141  MVC
 153  East Tennessee State    =  72.41    2   3   76.00(  85)    0   0  |    0   1  |   72.44  153 |   72.44  152 |   72.23  156 |   71.96  162  SOCON
 154  Charleston              =  72.38    3   2   70.62( 206)    0   0  |    0   0  |   72.40  154 |   72.40  153 |   72.26  155 |   72.08  160  CAA
 155  Marshall                =  72.22    3   4   71.99( 164)    0   0  |    0   2  |   72.28  156 |   72.28  155 |   71.82  163 |   70.16  199  SUN BELT
 156  Portland State          =  72.16    2   4   78.69(  44)    0   0  |    0   1  |   72.13  157 |   72.19  156 |   72.22  157 |   72.41  159  BIG SKY
 157  Lamar                   =  72.15    2   2   69.67( 235)    0   0  |    0   0  |   72.32  155 |   71.77  162 |   72.14  159 |   69.10  221  SOUTHLAND
 158  Hawai'i                 =  72.08    3   2   67.65( 293)    0   0  |    0   0  |   71.99  160 |   72.10  158 |   72.42  152 |   74.30  124  MOUNTAIN WEST
 159  UT Arlington            =  72.07    4   2   69.75( 230)    0   0  |    0   0  |   72.07  158 |   72.08  159 |   72.04  161 |   72.81  150  UAC
 160  Northern Iowa           =  71.97    2   5   74.22( 118)    0   1  |    0   1  |   71.82  163 |   72.14  157 |   72.28  153 |   74.21  127  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 161  San Diego               =  71.92    5   1   68.16( 280)    0   0  |    0   0  |   72.01  159 |   71.76  163 |   71.82  164 |   72.44  158  WCC
 162  Towson                  =  71.86    3   4   68.66( 262)    0   0  |    0   0  |   71.83  162 |   71.95  160 |   71.78  165 |   70.40  194  CAA
 163  UT Martin               =  71.82    3   3   73.47( 129)    0   0  |    0   0  |   71.92  161 |   71.74  165 |   71.58  168 |   69.82  207  OVC
 164  Fresno State            =  71.81    3   2   66.22( 316)    0   0  |    0   0  |   71.75  165 |   71.75  164 |   72.18  158 |   73.26  144  PAC-12
 165  UTEP                    =  71.78    6   1   65.03( 336)    0   0  |    0   0  |   71.75  164 |   71.81  161 |   71.87  162 |   70.98  179  MOUNTAIN WEST
 166  Georgia Tech            =  71.63    5   2   62.94( 354)    0   0  |    0   1  |   71.65  166 |   71.64  166 |   71.58  167 |   72.92  148  ACC
 167  Bradley                 =  71.61    2   4   72.19( 160)    0   0  |    0   0  |   71.54  167 |   71.54  167 |   72.04  160 |   71.89  163  MVC
 168  Cornell                 =  71.28    3   3   69.23( 248)    0   0  |    0   0  |   71.26  168 |   71.13  169 |   71.66  166 |   71.03  177  IVY
 169  Campbell                =  71.14    3   4   76.69(  72)    0   0  |    0   1  |   71.10  170 |   71.10  170 |   71.37  170 |   71.33  172  CAA
 170  South Dakota State      =  71.08    3   2   69.78( 228)    0   0  |    0   0  |   71.18  169 |   71.08  171 |   70.66  181 |   71.14  174  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 171  Middle Tennessee        =  71.05    5   2   70.35( 212)    0   1  |    0   1  |   70.99  171 |   71.01  172 |   71.39  169 |   74.27  125  CUSA
 172  Bowling Green           =  71.04    4   2   62.05( 359)    0   0  |    0   0  |   70.90  172 |   71.40  168 |   70.96  173 |   71.40  169  MAC
 173  Temple                  =  70.88    3   4   70.41( 209)    0   0  |    0   0  |   70.76  174 |   70.99  173 |   71.20  172 |   71.33  171  AMERICAN
 174  Massachusetts           =  70.86    3   2   64.79( 340)    0   0  |    0   0  |   70.88  173 |   70.88  174 |   70.75  178 |   69.94  203  MAC
 175  Cal State Northridge    =  70.71    1   4   74.81( 103)    0   0  |    0   0  |   70.70  176 |   70.60  178 |   70.95  174 |   69.10  220  BIG WEST
 176  Howard                  =  70.70    3   3   71.74( 172)    0   0  |    0   0  |   70.68  178 |   70.70  175 |   70.76  177 |   70.97  180  MEAC
 177  Austin Peay             =  70.69    0   3   77.20(  65)    0   0  |    0   0  |   70.70  177 |   70.67  176 |   70.68  180 |   69.17  219  UAC
 178  North Dakota State      =  70.63    1   5   75.96(  86)    0   0  |    0   1  |   70.51  183 |   70.54  180 |   71.30  171 |   70.88  183  SUMMIT
 179  Drake                   =  70.62    3   2   64.65( 343)    0   0  |    0   0  |   70.58  179 |   70.63  177 |   70.77  176 |   70.44  193  MVC
 180  Idaho                   =  70.59    1   3   73.32( 135)    0   0  |    0   0  |   70.54  180 |   70.57  179 |   70.82  175 |   71.01  178  BIG SKY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 181  Western Michigan        =  70.58    4   1   68.98( 255)    0   0  |    0   0  |   70.72  175 |   70.50  182 |   70.07  191 |   69.50  210  MAC
 182  Rice                    =  70.53    5   2   72.11( 161)    0   0  |    0   0  |   70.54  181 |   70.49  184 |   70.59  182 |   72.70  155  AMERICAN
 183  Florida International   =  70.49    4   2   66.23( 315)    0   0  |    0   0  |   70.49  185 |   70.51  181 |   70.47  185 |   71.25  173  CUSA
 184  Old Dominion            =  70.44    5   1   66.16( 319)    0   1  |    0   1  |   70.53  182 |   70.50  183 |   69.95  194 |   70.78  185  SUN BELT
 185  Eastern Washington      =  70.42    1   5   80.89(  24)    0   0  |    0   0  |   70.41  186 |   70.41  186 |   70.48  184 |   70.55  190  BIG SKY
 186  Louisiana Tech          =  70.40    4   2   66.16( 318)    0   0  |    0   1  |   70.34  187 |   70.41  185 |   70.59  183 |   71.38  170  SUN BELT
 187  Loyola Chicago          =  70.36    4   3   69.21( 251)    0   0  |    0   0  |   70.51  184 |   70.19  190 |   70.02  193 |   69.19  217  A10
 188  Troy                    =  70.35    3   4   72.87( 147)    0   0  |    0   2  |   70.30  188 |   70.28  188 |   70.69  179 |   71.45  167  SUN BELT
 189  Siena                   =  70.26    5   2   68.77( 258)    0   1  |    0   1  |   70.24  189 |   70.31  187 |   70.26  188 |   72.65  156  METRO
 190  Missouri State          =  70.23    2   0   64.17( 346)    0   0  |    0   0  |   70.22  190 |   70.22  189 |   70.26  187 |   71.69  166  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 191  Texas A&M-Corpus Christ =  70.21    1   5   78.03(  51)    0   0  |    0   1  |   70.21  191 |   70.16  191 |   70.29  186 |   69.20  216  SOUTHLAND
 192  UC San Diego            =  70.02    2   3   71.83( 170)    0   1  |    0   1  |   69.98  193 |   70.05  193 |   70.19  190 |   72.49  157  BIG WEST
 193  Monmouth                =  70.02    1   5   82.08(  20)    0   1  |    0   2  |   70.04  192 |   70.02  194 |   69.95  195 |   70.21  198  CAA
 194  Mercer                  =  69.98    2   5   77.56(  60)    0   0  |    0   1  |   69.97  194 |   69.97  195 |   70.03  192 |   69.88  204  SOCON
 195  Kent State              =  69.89    2   3   72.65( 153)    0   0  |    0   0  |   69.73  197 |   70.10  192 |   70.23  189 |   70.91  182  MAC
 196  San José State          =  69.85    4   3   66.45( 309)    0   0  |    0   0  |   69.89  195 |   69.76  197 |   69.82  197 |   69.87  205  MOUNTAIN WEST
 197  Ohio                    =  69.72    4   2   69.33( 245)    0   1  |    0   1  |   69.75  196 |   69.79  196 |   69.44  200 |   70.77  186  MAC
 198  Jacksonville State      =  69.65    3   3   74.05( 120)    0   1  |    0   1  |   69.61  198 |   69.65  198 |   69.80  198 |   71.12  175  CUSA
 199  UC Davis                =  69.60    3   2   61.51( 360)    0   0  |    0   0  |   69.54  200 |   69.55  199 |   69.93  196 |   69.49  211  MOUNTAIN WEST
 200  Tennessee Tech          =  69.44    4   2   71.29( 185)    0   0  |    0   1  |   69.61  199 |   69.17  203 |   69.20  204 |   66.97  251  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 201  Princeton               =  69.35    4   2   71.07( 189)    0   0  |    0   0  |   69.36  201 |   69.36  202 |   69.28  202 |   70.52  191  IVY
 202  Tennessee State         =  69.18    0   3   86.42(   3)    0   1  |    0   1  |   69.13  203 |   69.14  205 |   69.45  199 |   69.26  214  OVC
 203  Samford                 =  69.16    3   2   70.95( 191)    0   0  |    0   0  |   69.14  202 |   69.14  204 |   69.33  201 |   70.57  189  SOCON
 204  South Alabama           =  69.14    4   4   70.06( 218)    0   0  |    0   0  |   68.98  208 |   69.52  200 |   69.16  205 |   70.22  196  SUN BELT
 205  Boston University       =  69.04    5   2   69.68( 233)    0   0  |    0   0  |   69.06  204 |   69.06  206 |   68.94  210 |   70.06  200  PATRIOT
 206  Harvard                 =  69.04    1   5   70.92( 192)    0   0  |    0   0  |   69.02  206 |   68.96  207 |   69.25  203 |   68.09  236  IVY
 207  Eastern Michigan        =  68.97    4   2   70.06( 219)    0   0  |    0   0  |   69.04  205 |   68.81  214 |   68.95  209 |   70.27  195  MAC
 208  Montana                 =  68.93    1   3   77.99(  53)    0   0  |    0   0  |   68.72  218 |   69.41  201 |   68.96  208 |   70.06  201  BIG SKY
 209  Denver                  =  68.90    0   5   80.28(  30)    0   1  |    0   1  |   68.93  209 |   68.90  208 |   68.75  215 |   66.03  269  WCC
 210  Elon                    =  68.88    3   4   72.32( 159)    0   0  |    0   0  |   69.00  207 |   68.75  217 |   68.55  220 |   68.21  235  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 211  Cal Poly                =  68.87    2   3   80.76(  27)    0   1  |    0   1  |   68.88  210 |   68.87  211 |   68.81  212 |   70.45  192  BIG WEST
 212  American University     =  68.85    3   2   75.37( 100)    0   0  |    0   1  |   68.88  211 |   68.88  209 |   68.71  217 |   69.82  206  PATRIOT
 213  Stony Brook             =  68.84    2   2   70.52( 207)    0   0  |    0   0  |   68.82  214 |   68.87  212 |   68.91  211 |   68.68  225  CAA
 214  Vermont                 =  68.84    2   4   69.27( 247)    0   0  |    0   0  |   68.85  212 |   68.88  210 |   68.74  216 |   66.54  259  AM. EAST
 215  Buffalo                 =  68.79    1   3   76.68(  73)    0   0  |    0   0  |   68.73  217 |   68.76  216 |   69.10  206 |   68.66  226  MAC
 216  Green Bay               =  68.79    2   4   78.08(  50)    0   0  |    0   2  |   68.82  213 |   68.80  215 |   68.62  219 |   68.89  224  HORIZON
 217  Portland                =  68.78    2   4   71.92( 166)    0   0  |    0   0  |   68.75  215 |   68.84  213 |   68.78  213 |   69.38  212  WCC
 218  Pepperdine              =  68.69    2   3   69.89( 226)    0   0  |    0   0  |   68.75  216 |   68.73  218 |   68.41  223 |   66.67  256  WCC
 219  Utah Tech               =  68.63    0   5   84.55(  14)    0   1  |    0   1  |   68.54  220 |   68.62  219 |   69.05  207 |   67.93  238  BIG SKY
 220  Florida Gulf Coast      =  68.56    1   5   76.48(  76)    0   0  |    0   1  |   68.61  219 |   68.62  220 |   68.24  227 |   66.10  268  ATLANTIC SUN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 221  Lipscomb                =  68.50    3   5   76.43(  77)    0   2  |    0   3  |   68.50  221 |   68.51  221 |   68.44  222 |   69.61  209  ATLANTIC SUN
 222  New Mexico State        =  68.49    0   6   75.84(  92)    0   1  |    0   2  |   68.45  222 |   68.44  222 |   68.77  214 |   67.09  248  CUSA
 223  Southern Miss           =  68.45    4   3   71.10( 188)    0   1  |    0   1  |   68.44  223 |   68.39  223 |   68.63  218 |   70.66  187  SUN BELT
 224  Drexel                  =  68.31    3   3   70.79( 199)    0   1  |    0   1  |   68.29  224 |   68.29  225 |   68.44  221 |   69.71  208  CAA
 225  Purdue Fort Wayne       =  68.09    3   2   70.74( 201)    0   0  |    0   0  |   68.00  225 |   68.29  226 |   68.10  228 |   69.20  215  HORIZON
 226  Queens University       =  67.96    3   4   78.65(  45)    0   1  |    0   3  |   67.79  232 |   68.36  224 |   67.96  230 |   71.42  168  ATLANTIC SUN
 227  Radford                 =  67.94    1   4   79.04(  37)    0   1  |    0   1  |   67.95  226 |   67.95  228 |   67.89  232 |   66.99  250  BIG SOUTH
 228  Merrimack               =  67.94    1   4   69.74( 231)    0   1  |    0   1  |   67.87  227 |   67.87  229 |   68.34  224 |   67.51  243  METRO
 229  Oakland                 =  67.93    1   7   86.18(   4)    0   3  |    0   3  |   67.82  231 |   67.99  227 |   68.30  226 |   70.93  181  HORIZON
 230  Colgate                 =  67.85    0   4   80.82(  26)    0   1  |    0   1  |   67.85  228 |   67.84  231 |   67.82  233 |   66.21  265  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 231  Western Carolina        =  67.81    1   4   79.33(  36)    0   0  |    0   1  |   67.84  229 |   67.85  230 |   67.59  236 |   67.64  241  SOCON
 232  Indiana State           =  67.75    2   4   69.46( 241)    0   0  |    0   0  |   67.70  233 |   67.71  234 |   68.07  229 |   68.33  233  MVC
 233  Chattanooga             =  67.73    3   3   71.99( 163)    0   0  |    0   1  |   67.83  230 |   67.82  232 |   67.12  247 |   66.14  266  SOCON
 234  Robert Morris           =  67.68    1   5   78.88(  39)    0   0  |    0   1  |   67.56  239 |   67.59  235 |   68.32  225 |   69.94  202  HORIZON
 235  Milwaukee               =  67.65    1   5   84.81(  12)    0   1  |    0   3  |   67.59  237 |   67.81  233 |   67.59  237 |   67.17  246  HORIZON
 236  Marist                  =  67.63    3   3   63.86( 347)    0   0  |    0   0  |   67.61  236 |   67.53  236 |   67.94  231 |   67.98  237  METRO
 237  Houston Christian       =  67.55    3   1   63.21( 352)    0   0  |    0   0  |   67.61  234 |   67.46  238 |   67.48  242 |   66.55  258  SOUTHLAND
 238  Bethune-Cookman         =  67.53    0   6   85.18(   9)    0   1  |    0   2  |   67.61  235 |   67.51  237 |   67.24  245 |   64.52  292  SWAC
 239  Tulane                  =  67.50    2   5   69.45( 242)    0   0  |    0   0  |   67.50  240 |   67.46  239 |   67.53  239 |   66.53  260  AMERICAN
 240  Bellarmine              =  67.43    3   5   77.45(  61)    0   1  |    0   2  |   67.39  241 |   67.40  240 |   67.64  235 |   67.61  242  ATLANTIC SUN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 241  Northern Illinois       =  67.38    4   3   75.85(  91)    0   0  |    0   1  |   67.58  238 |   67.09  249 |   67.05  250 |   66.85  254  HORIZON
 242  La Salle                =  67.30    2   4   70.36( 211)    0   1  |    0   1  |   67.26  243 |   67.29  241 |   67.50  240 |   67.48  244  A10
 243  UC Riverside            =  67.26    2   3   71.94( 165)    0   0  |    0   0  |   67.29  242 |   67.27  242 |   67.09  248 |   67.13  247  BIG WEST
 244  East Carolina           =  67.24    3   4   65.44( 332)    0   0  |    0   0  |   67.24  244 |   67.24  243 |   67.22  246 |   66.11  267  AMERICAN
 245  Georgia Southern        =  67.20    3   5   69.97( 221)    0   0  |    0   0  |   67.17  246 |   67.23  244 |   67.29  244 |   67.42  245  SUN BELT
 246  Idaho State             =  67.18    1   5   79.99(  32)    0   1  |    0   1  |   67.11  247 |   67.18  245 |   67.48  241 |   66.96  252  BIG SKY
 247  Youngstown State        =  67.10    3   4   74.76( 105)    0   0  |    0   2  |   67.17  245 |   67.03  251 |   66.93  254 |   70.22  197  HORIZON
 248  Northern Colorado       =  67.09    1   4   73.94( 121)    0   1  |    0   1  |   66.93  251 |   67.10  248 |   67.71  234 |   70.65  188  BIG SKY
 249  Central Michigan        =  67.06    3   3   74.70( 106)    0   0  |    0   0  |   67.08  248 |   67.15  247 |   66.83  258 |   68.46  229  MAC
 250  Abilene Christian       =  67.05    2   3   74.39( 112)    0   0  |    0   0  |   67.01  250 |   66.96  252 |   67.40  243 |   68.40  232  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 251  Georgia State           =  66.99    2   5   69.95( 222)    0   0  |    0   0  |   67.02  249 |   67.05  250 |   66.75  261 |   63.28  310  SUN BELT
 252  Tarleton State          =  66.92    2   3   73.34( 134)    0   0  |    0   1  |   66.87  252 |   66.94  253 |   67.09  249 |   68.99  222  UAC
 253  Delaware                =  66.82    2   3   77.56(  59)    0   1  |    0   1  |   66.86  253 |   66.82  254 |   66.61  262 |   67.06  249  CUSA
 254  Quinnipiac              =  66.75    2   4   67.42( 298)    0   1  |    0   1  |   66.70  255 |   66.77  256 |   66.93  255 |   66.58  257  METRO
 255  Charleston Southern     =  66.75    1   5   74.37( 113)    0   0  |    0   0  |   66.72  254 |   66.74  257 |   66.84  257 |   65.76  274  BIG SOUTH
 256  Oral Roberts            =  66.65    2   3   78.08(  49)    0   0  |    0   0  |   66.64  256 |   66.61  258 |   66.75  260 |   66.86  253  SUMMIT
 257  Long Island University  =  66.61    1   7   74.27( 116)    0   0  |    0   1  |   66.57  258 |   66.59  261 |   66.85  256 |   65.95  271  NEC
 258  Wofford                 =  66.61    3   3   74.46( 111)    0   1  |    0   2  |   66.53  259 |   66.61  259 |   66.94  253 |   69.28  213  SOCON
 259  Long Beach State        =  66.58    2   5   75.89(  88)    0   1  |    0   1  |   66.60  257 |   66.61  260 |   66.43  263 |   67.76  240  BIG WEST
 260  California Baptist      =  66.54    2   5   64.95( 338)    0   0  |    0   0  |   66.02  268 |   67.16  246 |   67.58  238 |   69.18  218  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 261  Winthrop                =  66.46    0   7   68.60( 264)    0   1  |    0   1  |   66.38  260 |   66.36  262 |   66.96  252 |   65.19  283  BIG SOUTH
 262  LSU New Orleans         =  66.32    1   3   77.42(  63)    0   1  |    0   2  |   66.24  263 |   66.23  264 |   66.82  259 |   68.91  223  SOUTHLAND
 263  Navy                    =  66.29    3   3   67.55( 296)    0   0  |    0   0  |   65.89  273 |   66.81  255 |   67.02  251 |   70.82  184  PATRIOT
 264  Sacramento State        =  66.26    0   3   78.74(  42)    0   0  |    0   0  |   66.25  262 |   66.27  263 |   66.26  265 |   65.24  281  BIG WEST
 265  Nicholls                =  66.24    1   5   73.57( 126)    0   0  |    0   1  |   66.22  264 |   66.21  265 |   66.42  264 |   66.27  263  SOUTHLAND
 266  Eastern Kentucky        =  66.21    1   3   74.27( 117)    0   0  |    0   0  |   66.31  261 |   66.00  270 |   66.17  266 |   64.97  287  UAC
 267  Evansville              =  66.18    2   4   73.19( 139)    0   0  |    0   1  |   66.21  265 |   66.11  266 |   66.14  267 |   65.17  284  MVC
 268  Northern Arizona        =  66.05    0   5   84.94(  11)    0   1  |    0   1  |   66.08  266 |   66.08  267 |   65.86  272 |   63.12  312  BIG SKY
 269  UMass Lowell            =  66.01    3   2   71.11( 187)    0   0  |    0   1  |   66.07  267 |   66.07  268 |   65.62  275 |   65.40  278  AM. EAST
 270  Southeast Missouri Stat =  65.99    1   4   73.35( 133)    0   0  |    0   0  |   65.99  269 |   65.99  271 |   66.01  269 |   66.50  261  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 271  Iona                    =  65.96    3   5   67.57( 295)    0   1  |    0   1  |   65.95  271 |   66.00  269 |   65.95  271 |   65.86  273  METRO
 272  Cal State Bakersfield   =  65.87    3   2   70.39( 210)    0   0  |    0   0  |   65.93  272 |   65.91  274 |   65.49  279 |   64.84  289  BIG WEST
 273  Northeastern            =  65.82    2   5   76.49(  75)    0   1  |    0   1  |   65.85  274 |   65.84  275 |   65.61  276 |   66.24  264  CAA
 274  Hampton                 =  65.71    0   4   76.68(  74)    0   0  |    0   0  |   65.70  275 |   65.70  276 |   65.79  274 |   64.51  293  CAA
 275  Lehigh                  =  65.68    3   3   65.29( 334)    0   0  |    0   1  |   65.98  270 |   64.90  286 |   65.84  273 |   65.23  282  PATRIOT
 276  Coastal Carolina        =  65.65    1   5   77.81(  56)    0   2  |    0   2  |   65.45  276 |   65.92  273 |   66.02  268 |   65.65  275  SUN BELT
 277  South Dakota            =  65.56    2   5   67.39( 300)    0   1  |    0   1  |   65.44  277 |   65.61  277 |   65.96  270 |   63.96  301  SUMMIT
 278  Longwood                =  65.39    2   4   71.76( 171)    0   0  |    0   0  |   65.40  278 |   65.39  278 |   65.31  281 |   65.95  272  BIG SOUTH
 279  North Carolina A&T      =  65.30    2   2   65.77( 328)    0   0  |    0   0  |   65.31  279 |   65.31  279 |   65.26  282 |   65.29  279  CAA
 280  Northern Kentucky       =  65.16    2   5   71.67( 174)    0   0  |    0   2  |   64.80  287 |   65.95  272 |   65.23  283 |   68.41  231  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 281  North Dakota            =  65.15    3   4   69.32( 246)    0   0  |    0   1  |   65.08  282 |   65.21  280 |   65.37  280 |   66.46  262  SUMMIT
 282  IU Indianapolis         =  65.14    3   3   66.49( 308)    0   0  |    0   0  |   65.16  280 |   65.15  282 |   65.04  288 |   64.20  298  HORIZON
 283  Dartmouth               =  65.13    2   3   64.96( 337)    0   0  |    0   0  |   65.12  281 |   65.19  281 |   65.09  287 |   65.12  285  IVY
 284  UMBC                    =  65.03    2   5   76.39(  78)    0   1  |    0   2  |   64.95  284 |   64.96  284 |   65.51  277 |   68.42  230  AM. EAST
 285  Presbyterian            =  65.01    1   4   77.76(  57)    0   0  |    0   2  |   65.00  283 |   64.96  285 |   65.10  284 |   66.03  270  BIG SOUTH
 286  Ball State              =  64.93    0   4   77.95(  54)    0   0  |    0   1  |   64.91  286 |   64.90  287 |   65.10  285 |   63.44  308  MAC
 287  Weber State             =  64.92    1   5   75.64(  96)    0   1  |    0   1  |   64.76  289 |   64.97  283 |   65.49  278 |   68.21  234  BIG SKY
 288  East Texas A&M          =  64.85    3   3   77.11(  67)    0   0  |    0   0  |   64.92  285 |   64.85  288 |   64.52  294 |   68.61  227  SOUTHLAND
 289  Northwestern State      =  64.82    1   5   75.89(  89)    0   0  |    0   1  |   64.79  288 |   64.81  289 |   64.99  289 |   64.25  296  SOUTHLAND
 290  SIU Edwardsville        =  64.70    0   5   78.01(  52)    0   1  |    0   2  |   64.71  290 |   64.58  292 |   64.84  291 |   63.86  302  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 291  UNC Asheville           =  64.60    1   6   72.58( 154)    0   0  |    0   1  |   64.54  291 |   64.59  291 |   64.90  290 |   64.91  288  BIG SOUTH
 292  Fairfield               =  64.60    3   2   67.76( 292)    0   0  |    0   0  |   64.45  293 |   64.69  290 |   65.10  286 |   67.84  239  METRO
 293  Southern Utah           =  64.44    0   6   79.80(  34)    0   1  |    0   1  |   64.40  294 |   64.41  293 |   64.66  292 |   64.08  300  BIG SKY
 294  Brown                   =  64.35    2   5   65.24( 335)    0   0  |    0   0  |   64.32  295 |   64.29  296 |   64.56  293 |   62.67  318  IVY
 295  Omaha                   =  64.07    1   4   75.72(  93)    0   2  |    0   2  |   63.88  297 |   64.33  295 |   64.40  295 |   65.62  276  SUMMIT
 296  UTSA                    =  64.00    4   2   64.44( 344)    0   0  |    0   0  |   64.49  292 |   62.76  311 |   64.18  298 |   64.54  291  AMERICAN
 297  Prairie View A&M        =  63.96    0   5   85.58(   7)    0   1  |    0   2  |   63.98  296 |   63.96  297 |   63.90  299 |   62.32  321  SWAC
 298  Lindenwood              =  63.96    0   6   76.96(  69)    0   1  |    0   2  |   63.88  298 |   63.92  298 |   64.35  296 |   63.07  315  OVC
 299  UNC Greensboro          =  63.77    2   4   70.72( 202)    0   0  |    0   0  |   63.80  299 |   63.78  299 |   63.66  303 |   63.57  305  SOCON
 300  Grambling               =  63.73    2   3   75.58(  97)    0   1  |    0   1  |   63.74  300 |   63.70  301 |   63.75  301 |   65.51  277  SWAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 301  Central Connecticut     =  63.68    3   2   71.55( 178)    0   0  |    0   0  |   63.39  303 |   64.34  294 |   63.72  302 |   66.76  255  NEC
 302  SE Louisiana            =  63.62    3   4   78.57(  47)    0   0  |    0   3  |   63.50  301 |   63.75  300 |   63.86  300 |   68.53  228  SOUTHLAND
 303  Incarnate Word          =  63.50    0   6   76.21(  79)    0   0  |    0   1  |   63.38  304 |   63.36  303 |   64.25  297 |   63.83  303  SOUTHLAND
 304  Lafayette               =  63.46    1   4   78.52(  48)    0   0  |    0   0  |   63.46  302 |   63.40  302 |   63.56  305 |   62.62  319  PATRIOT
 305  Mercyhurst              =  63.34    2   5   73.20( 138)    0   0  |    0   1  |   63.32  306 |   63.26  306 |   63.62  304 |   64.57  290  NEC
 306  Little Rock             =  63.33    2   4   69.72( 232)    0   0  |    0   0  |   63.34  305 |   63.36  304 |   63.23  307 |   63.45  307  UAC
 307  Le Moyne                =  63.15    1   4   81.89(  22)    0   1  |    0   2  |   63.15  307 |   62.99  307 |   63.43  306 |   64.25  297  NEC
 308  Southern                =  63.07    0   6   88.80(   2)    0   2  |    0   4  |   62.93  309 |   63.29  305 |   63.22  308 |   63.81  304  SWAC
 309  Sacred Heart            =  62.95    1   4   69.67( 234)    0   0  |    0   0  |   62.92  310 |   62.97  308 |   63.03  310 |   62.88  317  METRO
 310  Jacksonville            =  62.94    1   5   77.08(  68)    0   1  |    0   3  |   62.94  308 |   62.93  309 |   62.96  311 |   62.89  316  ATLANTIC SUN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 311  Wagner                  =  62.87    0   5   85.92(   5)    0   2  |    0   2  |   62.84  311 |   62.80  310 |   63.10  309 |   63.48  306  NEC
 312  Stetson                 =  62.66    0   6   85.01(  10)    0   0  |    0   2  |   62.64  312 |   62.66  312 |   62.75  312 |   62.21  323  ATLANTIC SUN
 313  Louisiana               =  62.38    0   4   76.10(  81)    0   0  |    0   1  |   62.38  313 |   62.29  314 |   62.58  313 |   61.91  326  SUN BELT
 314  Alabama A&M             =  62.16    2   3   64.77( 341)    0   0  |    0   0  |   62.11  314 |   62.19  315 |   62.29  315 |   62.30  322  SWAC
 315  Alabama State           =  62.09    1   4   80.19(  31)    0   0  |    0   1  |   62.11  315 |   62.10  317 |   62.01  316 |   63.18  311  SWAC
 316  Saint Peter's           =  61.97    0   7   71.47( 180)    0   0  |    0   1  |   61.89  317 |   61.85  321 |   62.53  314 |   62.01  324  METRO
 317  New Hampshire           =  61.93    3   4   68.54( 266)    0   0  |    0   1  |   62.04  316 |   61.89  320 |   61.57  323 |   61.74  328  AM. EAST
 318  Bryant                  =  61.86    2   5   73.48( 128)    0   0  |    0   0  |   61.88  318 |   61.90  318 |   61.67  319 |   61.40  332  AM. EAST
 319  West Florida            =  61.81    1   5   68.51( 267)    0   0  |    0   0  |   61.82  319 |   61.90  319 |   61.58  322 |   59.18  349  ATLANTIC SUN
 320  North Alabama           =  61.75    2   2   77.61(  58)    0   1  |    0   1  |   61.80  320 |   61.82  322 |   61.39  326 |   63.10  314  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 321  Cleveland State         =  61.70    2   4   73.86( 122)    0   0  |    0   1  |   61.42  323 |   62.29  313 |   61.86  317 |   63.43  309  HORIZON
 322  New Haven               =  61.60    3   3   70.83( 198)    0   0  |    0   0  |   61.61  321 |   61.54  325 |   61.66  320 |   64.37  295  NEC
 323  Kansas City             =  61.45    2   5   69.91( 224)    0   0  |    0   0  |   61.57  322 |   61.49  326 |   60.82  330 |   58.45  352  SUMMIT
 324  Mount St. Mary's        =  61.43    2   4   68.40( 271)    0   0  |    0   0  |   61.08  326 |   62.11  316 |   61.64  321 |   64.39  294  METRO
 325  Morehead State          =  61.25    1   4   76.07(  83)    0   0  |    0   1  |   61.17  325 |   61.16  327 |   61.72  318 |   64.10  299  OVC
 326  Air Force               =  61.11    3   3   69.42( 243)    0   0  |    0   0  |   61.17  324 |   61.04  328 |   60.98  327 |   63.11  313  MOUNTAIN WEST
 327  Fairleigh Dickinson     =  61.07    3   3   76.87(  70)    0   1  |    0   1  |   60.78  328 |   61.55  324 |   61.42  325 |   65.26  280  NEC
 328  Detroit Mercy           =  60.81    0   7   77.26(  64)    0   1  |    0   2  |   60.32  333 |   61.55  323 |   61.53  324 |   65.01  286  HORIZON
 329  Binghamton              =  60.78    4   3   67.57( 294)    0   0  |    0   0  |   60.81  327 |   60.78  329 |   60.64  331 |   61.25  337  AM. EAST
 330  The Citadel             =  60.69    3   2   65.94( 322)    0   0  |    0   0  |   60.66  330 |   60.65  331 |   60.91  329 |   62.40  320  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 331  UAlbany                 =  60.69    3   5   63.67( 348)    0   0  |    0   0  |   60.66  331 |   60.63  332 |   60.96  328 |   61.60  329  AM. EAST
 332  Maine                   =  60.68    2   5   71.48( 179)    0   0  |    0   0  |   60.70  329 |   60.70  330 |   60.54  332 |   61.13  338  AM. EAST
 333  North Carolina Central  =  60.49    0   5   76.76(  71)    0   0  |    0   1  |   60.55  332 |   60.53  333 |   60.17  338 |   57.52  358  MEAC
 334  West Georgia            =  60.29    0   5   73.54( 127)    0   0  |    0   0  |   60.17  334 |   60.52  334 |   60.40  335 |   61.37  334  UAC
 335  Loyola Maryland         =  60.16    1   5   71.31( 183)    0   1  |    0   1  |   60.07  336 |   60.16  336 |   60.51  333 |   60.63  340  PATRIOT
 336  North Florida           =  60.13    2   4   71.86( 168)    0   2  |    0   2  |   60.11  335 |   60.16  335 |   60.17  339 |   61.95  325  ATLANTIC SUN
 337  Texas Southern          =  60.09    0   6   82.35(  19)    0   0  |    0   2  |   60.07  337 |   60.07  337 |   60.19  337 |   60.45  341  SWAC
 338  Niagara                 =  60.03    1   4   75.42(  99)    0   1  |    0   2  |   59.97  339 |   60.01  339 |   60.35  336 |   59.73  345  METRO
 339  Southern Indiana        =  60.02    0   6   72.92( 145)    0   1  |    0   1  |   60.06  338 |   60.03  338 |   59.83  342 |   57.67  356  OVC
 340  South Carolina Upstate  =  59.97    0   7   67.37( 301)    0   0  |    0   0  |   59.89  340 |   59.91  340 |   60.41  334 |   59.52  347  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 341  Army                    =  59.71    1   5   68.38( 272)    0   1  |    0   1  |   59.75  341 |   59.68  341 |   59.60  344 |   59.61  346  PATRIOT
 342  Norfolk State           =  59.67    0   6   74.78( 104)    0   0  |    0   1  |   59.60  343 |   59.61  342 |   60.03  340 |   60.33  342  MEAC
 343  Bucknell                =  59.63    1   6   74.32( 115)    0   1  |    0   1  |   59.61  342 |   59.51  344 |   59.95  341 |   61.36  335  PATRIOT
 344  Stonehill               =  59.50    1   4   73.37( 132)    0   1  |    0   1  |   59.42  344 |   59.54  343 |   59.79  343 |   61.47  331  NEC
 345  Manhattan               =  59.30    2   5   69.56( 236)    0   1  |    0   1  |   59.26  345 |   59.26  345 |   59.59  345 |   61.27  336  METRO
 346  Chicago State           =  58.98    2   6   76.15(  80)    0   1  |    0   2  |   59.20  346 |   58.32  351 |   59.31  346 |   61.91  327  NEC
 347  VMI                     =  58.89    3   3   63.43( 351)    0   0  |    0   0  |   59.00  347 |   58.87  346 |   58.50  350 |   58.15  355  SOCON
 348  Maryland Eastern Shore  =  58.78    0   7   79.89(  33)    0   0  |    0   0  |   58.82  348 |   58.80  347 |   58.58  349 |   58.17  354  MEAC
 349  Jackson State           =  58.72    2   5   82.56(  18)    0   1  |    0   3  |   58.80  349 |   58.74  348 |   58.37  352 |   61.49  330  SWAC
 350  UL Monroe               =  58.70    0   7   83.32(  15)    0   0  |    0   3  |   58.78  350 |   58.70  349 |   58.41  351 |   57.13  359  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 351  Holy Cross              =  58.59    1   6   68.99( 254)    0   0  |    0   0  |   58.45  351 |   58.58  350 |   59.20  347 |   59.92  344  PATRIOT
 352  Eastern Illinois        =  58.35    0   6   90.76(   1)    0   3  |    0   4  |   58.31  352 |   58.27  352 |   58.68  348 |   61.40  333  OVC
 353  Coppin State            =  57.97    0   7   81.91(  21)    0   0  |    0   0  |   58.01  353 |   58.05  353 |   57.64  354 |   53.74  364  MEAC
 354  Morgan State            =  57.87    2   4   64.71( 342)    0   0  |    0   0  |   57.86  354 |   57.92  354 |   57.81  353 |   58.69  351  MEAC
 355  South Carolina State    =  57.78    2   4   68.82( 256)    0   0  |    0   0  |   57.85  355 |   57.78  355 |   57.47  355 |   58.43  353  MEAC
 356  Delaware State          =  57.28    0   5   71.29( 186)    0   0  |    0   0  |   57.34  356 |   57.28  356 |   56.98  357 |   53.93  363  MEAC
 357  Western Illinois        =  56.79    1   6   67.39( 299)    0   0  |    0   1  |   56.88  357 |   56.57  358 |   56.80  358 |   54.48  361  OVC
 358  NJIT                    =  56.50    1   8   72.33( 158)    0   0  |    0   0  |   56.39  358 |   56.46  359 |   57.03  356 |   58.69  350  AM. EAST
 359  Canisius                =  56.31    3   4   65.98( 321)    0   0  |    0   0  |   56.09  359 |   56.59  357 |   56.79  359 |   60.80  339  METRO
 360  Florida A&M             =  55.46    0   6   73.85( 123)    0   0  |    0   1  |   55.34  360 |   55.26  361 |   56.33  360 |   59.34  348  SWAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.67]                                               [  4.66]       [  4.66]       [  4.70]       [  3.19]
 361  Gardner-Webb            =  55.32    0   6   78.57(  46)    0   2  |    0   2  |   55.31  361 |   55.33  360 |   55.30  362 |   54.01  362  BIG SOUTH
 362  Rider                   =  54.93    1   6   72.81( 148)    0   1  |    0   1  |   54.83  362 |   54.89  362 |   55.37  361 |   57.65  357  METRO
 363  Mississippi Valley Stat =  54.09    0   6   85.50(   8)    0   0  |    0   1  |   54.15  363 |   54.17  363 |   53.68  363 |   50.69  365  SWAC
 364  Arkansas-Pine Bluff     =  51.29    0   7   84.64(  13)    0   1  |    0   4  |   50.71  365 |   52.25  364 |   52.03  364 |   60.09  343  SWAC
 365  Alcorn State            =  51.23    0   8   79.73(  35)    0   0  |    0   2  |   51.05  364 |   51.66  365 |   51.25  365 |   56.27  360  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         85.66     16   Vanderbilt
   2  BIG TEN                     85.29     18   Illinois
   3  BIG 12                      85.19     16   Houston
   4  BIG EAST                    83.64     11   St. John's
   5  ACC                         82.74     18   Duke
   6  PAC-12                      80.62      9   Gonzaga
   7  A10                         75.89     14   Saint Louis
   8  MOUNTAIN WEST               74.58     10   Grand Canyon
   9  WCC                         74.28     10   Saint Mary's
  10  AMERICAN                    73.46     13   South Florida
  11  MVC                         72.86     11   Murray State
  12  CUSA                        71.49     10   Sam Houston
  13  MAC                         70.83     12   Miami (OH)
  14  BIG WEST                    70.31     12   Utah Valley
  15  IVY                         69.97      8   Yale
  16  CAA                         69.96     13   UNC Wilmington
  17  SOUTHLAND                   68.82     12   McNeese
  18  BIG SKY                     68.73     11   Montana State
  19  SUN BELT                    68.62     14   Arkansas State
  20  SUMMIT                      67.56      8   St. Thomas
  21  SOCON                       67.30     11   Furman
  22  HORIZON                     67.13     12   Wright State
  23  UAC                         66.79      9   Central Arkansas
  24  BIG SOUTH                   65.82      9   High Point
  25  ATLANTIC SUN                65.00      8   Florida Gulf Coast
  26  PATRIOT                     63.93     10   Boston University
  27  OVC                         63.56      9   UT Martin
  28  METRO                       63.08     13   Siena
  29  AM. EAST                    62.48      9   Vermont
  30  NEC                         62.31      9   Long Island University
  31  MEAC                        60.07      8   Howard
  32  SWAC                        59.45     12   Bethune-Cookman
```
