# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-11-29. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 November 29 Sunday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 4.34 = 9.3 points. The chance of winning is about
NORMDIST(margin / 11.4): favoured by 9.3, the home team wins 79% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
   1  Illinois                = 101.07    7   1   69.79( 242)    1   1  |    1   1  |  101.43    1 |  100.69    1 |  100.27    1 |   93.15    5  BIG TEN
   2  Houston                 =  95.93    8   0   74.05( 116)    2   0  |    2   0  |   96.00    2 |   96.05    2 |   95.42    2 |   95.12    1  BIG 12
   3  Duke                    =  94.82    5   2   75.87(  73)    1   2  |    1   2  |   94.99    3 |   94.46    3 |   94.80    3 |   93.33    4  ACC
   4  Arizona                 =  93.87    7   1   80.81(  22)    1   1  |    3   1  |   93.83    4 |   93.84    4 |   94.11    4 |   95.06    2  BIG 12
   5  Vanderbilt              =  93.42    8   0   68.01( 295)    0   0  |    1   0  |   93.50    5 |   93.48    5 |   92.96    5 |   91.24    7  SEC
   6  Florida                 =  92.33    7   1   79.64(  31)    1   1  |    3   1  |   92.37    6 |   92.35    7 |   92.16    6 |   94.47    3  SEC
   7  St. John's              =  91.77    7   1   73.58( 128)    1   1  |    1   1  |   91.86    7 |   91.66    8 |   91.63    7 |   90.21   13  BIG EAST
   8  UConn                   =  91.46    4   2   82.83(  14)    1   2  |    2   2  |   91.50    8 |   91.56    9 |   91.10    9 |   90.35   10  BIG EAST
   9  Michigan                =  91.45    4   4   80.20(  29)    0   2  |    1   2  |   91.01   12 |   92.45    6 |   91.45    8 |   90.71    9  BIG TEN
  10  Kansas                  =  91.21    7   1   76.69(  66)    0   1  |    1   1  |   91.33    9 |   91.34   10 |   90.45   13 |   89.50   16  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
  11  Gonzaga                 =  91.04    5   2   78.73(  37)    0   0  |    2   1  |   91.17   10 |   90.82   12 |   90.89   10 |   88.56   18  PAC-12
  12  Utah State              =  90.84    7   1   70.22( 219)    0   0  |    1   0  |   91.03   11 |   90.68   13 |   90.33   15 |   86.68   24  PAC-12
  13  Michigan State          =  90.78    6   1   74.76(  98)    1   0  |    2   1  |   90.81   13 |   90.89   11 |   90.48   12 |   91.33    6  BIG TEN
  14  Miami                   =  90.36    7   2   69.30( 257)    2   1  |    2   2  |   90.52   14 |   90.00   19 |   90.33   14 |   86.55   25  ACC
  15  Louisville              =  90.34    7   1   78.69(  38)    2   0  |    3   0  |   90.21   17 |   90.57   14 |   90.48   11 |   91.12    8  ACC
  16  Nebraska                =  90.19    7   0   68.07( 293)    0   0  |    0   0  |   90.25   16 |   90.28   15 |   89.80   16 |   89.91   14  BIG TEN
  17  UCLA                    =  90.17    7   1   69.01( 261)    1   1  |    1   1  |   90.41   15 |   90.09   17 |   89.27   20 |   87.21   23  BIG TEN
  18  Virginia                =  90.10    9   0   70.94( 196)    0   0  |    2   0  |   90.19   18 |   90.11   16 |   89.74   17 |   90.22   12  ACC
  19  Texas Tech              =  90.02    7   1   72.65( 151)    1   1  |    2   1  |   90.09   19 |   90.06   18 |   89.63   18 |   89.51   15  BIG 12
  20  Iowa State              =  89.17    4   3   74.69( 101)    0   1  |    1   2  |   89.11   21 |   89.08   21 |   89.59   19 |   88.77   17  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
  21  Iowa                    =  89.14    5   2   69.07( 260)    0   0  |    0   0  |   89.16   20 |   89.13   20 |   89.08   21 |   85.09   30  BIG TEN
  22  Alabama                 =  88.98    6   2   75.08(  89)    0   1  |    0   2  |   89.02   22 |   88.96   22 |   88.83   22 |   87.97   20  SEC
  23  Texas                   =  88.57    8   0   65.38( 341)    1   0  |    2   0  |   88.69   23 |   88.65   23 |   87.87   25 |   87.71   21  SEC
  24  BYU                     =  88.25    7   1   73.85( 124)    0   0  |    1   1  |   88.28   24 |   88.36   24 |   87.92   24 |   88.22   19  BIG 12
  25  Saint Mary's            =  88.06    6   2   77.02(  61)    1   1  |    2   1  |   88.14   25 |   88.04   25 |   87.78   26 |   85.45   27  WCC
  26  Tennessee               =  87.99    7   1   74.21( 112)    2   1  |    2   1  |   87.98   26 |   87.99   26 |   88.05   23 |   90.34   11  SEC
  27  Texas A&M               =  87.55    7   1   70.80( 202)    0   0  |    3   0  |   87.68   27 |   87.65   27 |   86.79   29 |   85.37   29  SEC
  28  Purdue                  =  86.99    4   4   72.92( 145)    0   1  |    0   1  |   86.93   29 |   86.87   28 |   87.48   27 |   84.48   35  BIG TEN
  29  USC                     =  86.88    7   1   71.73( 171)    0   1  |    0   1  |   87.35   28 |   86.18   34 |   86.20   31 |   82.59   55  BIG TEN
  30  Arkansas                =  86.83    4   3   71.26( 187)    0   2  |    0   3  |   86.76   30 |   86.84   29 |   87.11   28 |   85.83   26  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
  31  Ole Miss                =  86.63    6   1   70.79( 203)    1   1  |    1   1  |   86.73   31 |   86.79   30 |   85.88   32 |   83.19   46  SEC
  32  Indiana                 =  86.51    8   0   68.90( 266)    0   0  |    1   0  |   86.54   32 |   86.49   31 |   86.41   30 |   87.35   22  BIG TEN
  33  Baylor                  =  86.19    5   3   74.73( 100)    1   2  |    1   3  |   86.28   35 |   86.33   32 |   85.57   35 |   82.82   51  BIG 12
  34  LSU                     =  86.14    8   0   67.90( 298)    1   0  |    1   0  |   86.28   34 |   86.31   33 |   85.21   39 |   85.45   28  SEC
  35  Missouri                =  86.12    7   1   60.85( 364)    0   0  |    1   1  |   86.52   33 |   85.54   37 |   85.49   36 |   81.64   62  SEC
  36  TCU                     =  85.89    6   2   72.27( 161)    1   0  |    2   1  |   85.94   36 |   85.93   35 |   85.57   34 |   83.78   40  BIG 12
  37  West Virginia           =  85.54    5   2   77.67(  54)    0   2  |    2   2  |   85.63   37 |   85.63   36 |   84.98   42 |   83.52   42  BIG 12
  38  North Carolina          =  85.48    5   2   71.34( 184)    0   0  |    0   2  |   85.49   38 |   85.46   38 |   85.47   37 |   83.96   37  ACC
  39  Ohio State              =  85.43    5   3   71.54( 175)    0   3  |    0   3  |   85.40   40 |   85.39   40 |   85.60   33 |   84.37   36  BIG TEN
  40  Auburn                  =  85.39    4   3   74.91(  92)    0   1  |    0   2  |   85.41   39 |   85.42   39 |   85.23   38 |   82.74   52  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
  41  Cincinnati              =  85.26    7   1   71.50( 176)    0   0  |    1   1  |   85.30   42 |   85.30   41 |   84.99   41 |   84.93   32  BIG 12
  42  NC State                =  85.18    7   1   67.18( 319)    0   0  |    0   0  |   85.20   43 |   85.18   42 |   85.14   40 |   84.79   34  ACC
  43  Saint Louis             =  84.90    4   4   78.19(  43)    0   1  |    1   1  |   85.30   41 |   84.02   43 |   84.81   43 |   82.56   56  A10
  44  Oklahoma State          =  84.46    6   2   70.17( 221)    0   0  |    0   2  |   84.82   44 |   83.96   44 |   83.83   46 |   80.54   71  BIG 12
  45  Marquette               =  84.08    4   4   74.14( 114)    0   2  |    0   4  |   84.45   45 |   83.58   48 |   83.43   49 |   77.60   92  BIG EAST
  46  San Diego State         =  83.92    6   2   73.93( 121)    0   2  |    0   2  |   83.98   46 |   83.93   45 |   83.62   47 |   82.88   50  PAC-12
  47  Florida State           =  83.84    7   1   63.84( 359)    0   1  |    0   1  |   83.90   47 |   83.89   46 |   83.46   48 |   81.41   63  ACC
  48  Wisconsin               =  83.70    5   2   67.01( 321)    0   0  |    0   0  |   83.70   48 |   83.40   51 |   84.27   44 |   83.93   38  BIG TEN
  49  Georgia                 =  83.68    6   2   70.86( 197)    0   0  |    1   1  |   83.64   50 |   83.63   47 |   83.93   45 |   84.86   33  SEC
  50  Minnesota               =  83.49    7   1   71.44( 179)    0   0  |    2   0  |   83.64   49 |   83.56   49 |   82.75   53 |   82.14   59  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
  51  New Mexico              =  83.27    5   2   70.10( 228)    1   0  |    1   0  |   83.32   53 |   83.43   50 |   82.79   52 |   82.64   54  MOUNTAIN WEST
  52  Pittsburgh              =  83.27    8   0   73.34( 134)    0   0  |    0   0  |   83.35   52 |   83.39   52 |   82.71   54 |   83.29   44  ACC
  53  Creighton               =  83.12    7   2   80.50(  25)    3   1  |    4   1  |   83.37   51 |   82.45   56 |   83.31   50 |   83.93   39  BIG EAST
  54  Seton Hall              =  83.05    7   1   72.08( 164)    0   1  |    2   1  |   83.05   54 |   82.97   53 |   83.17   51 |   84.95   31  BIG EAST
  55  Grand Canyon            =  82.41    7   0   64.54( 353)    0   0  |    1   0  |   82.48   55 |   82.36   57 |   82.22   58 |   83.05   48  MOUNTAIN WEST
  56  Villanova               =  82.40    5   3   71.44( 178)    1   1  |    1   1  |   82.36   56 |   82.46   55 |   82.46   56 |   82.94   49  BIG EAST
  57  South Florida           =  82.32    5   3   71.28( 185)    0   0  |    1   0  |   82.33   57 |   82.25   59 |   82.43   57 |   80.70   68  AMERICAN
  58  Virginia Tech           =  82.24    7   1   69.72( 243)    1   0  |    1   1  |   82.25   59 |   82.56   54 |   81.63   65 |   83.11   47  ACC
  59  DePaul                  =  82.21    6   1   71.76( 169)    0   0  |    1   0  |   82.27   58 |   82.31   58 |   81.72   62 |   80.69   69  BIG EAST
  60  Kentucky                =  81.99    4   3   71.14( 189)    0   1  |    0   2  |   81.93   62 |   81.87   64 |   82.46   55 |   83.39   43  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
  61  Wichita State           =  81.96    6   1   74.95(  91)    0   0  |    0   1  |   82.04   60 |   81.80   65 |   81.88   61 |   82.22   58  AMERICAN
  62  SMU                     =  81.91    6   2   64.71( 350)    0   1  |    0   2  |   81.97   61 |   81.73   66 |   81.98   60 |   82.38   57  ACC
  63  VCU                     =  81.89    5   2   75.81(  75)    0   0  |    0   0  |   81.87   65 |   81.87   63 |   82.02   59 |   83.21   45  A10
  64  Nevada                  =  81.84    5   2   74.78(  97)    1   0  |    1   0  |   81.88   63 |   81.89   62 |   81.58   67 |   80.90   67  MOUNTAIN WEST
  65  Xavier                  =  81.78    6   2   71.99( 165)    0   2  |    1   2  |   81.88   64 |   82.04   60 |   80.90   71 |   79.90   76  BIG EAST
  66  Boise State             =  81.76    6   2   71.80( 167)    0   1  |    0   1  |   81.70   66 |   81.92   61 |   81.69   64 |   81.02   66  PAC-12
  67  Santa Clara             =  81.58    7   2   72.66( 150)    0   0  |    0   0  |   81.54   67 |   81.58   67 |   81.71   63 |   83.63   41  WCC
  68  California              =  81.48    5   2   71.26( 186)    0   1  |    1   2  |   81.50   69 |   81.40   69 |   81.58   66 |   80.47   74  ACC
  69  Wyoming                 =  81.36    5   2   71.70( 174)    0   0  |    0   1  |   81.51   68 |   81.12   72 |   81.17   68 |   77.88   89  MOUNTAIN WEST
  70  Notre Dame              =  81.33    8   1   68.25( 290)    0   1  |    1   1  |   81.42   71 |   81.42   68 |   80.82   73 |   81.93   61  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
  71  Providence              =  81.28    5   3   75.94(  69)    0   3  |    0   3  |   81.31   72 |   81.31   70 |   81.11   69 |   81.03   65  BIG EAST
  72  Butler                  =  81.16    5   3   68.59( 280)    0   1  |    0   1  |   81.18   73 |   81.24   71 |   80.98   70 |   78.15   84  BIG EAST
  73  George Washington       =  81.15    5   2   64.93( 346)    0   0  |    0   0  |   81.43   70 |   80.67   74 |   80.83   72 |   77.00   99  A10
  74  Wake Forest             =  80.82    6   2   68.56( 282)    0   1  |    0   1  |   80.84   74 |   80.80   73 |   80.76   74 |   80.47   73  ACC
  75  Oregon                  =  80.43    4   3   74.48( 105)    0   2  |    0   2  |   80.49   75 |   80.51   75 |   80.03   77 |   77.67   90  BIG TEN
  76  UCF                     =  79.96    5   3   73.04( 141)    0   1  |    1   1  |   79.89   77 |   79.92   77 |   80.37   76 |   80.53   72  BIG 12
  77  High Point              =  79.93    8   0   68.43( 286)    0   0  |    1   0  |   80.02   76 |   79.93   76 |   79.56   81 |   82.68   53  BIG SOUTH
  78  Clemson                 =  79.93    4   4   69.86( 238)    0   0  |    0   1  |   79.84   78 |   79.87   78 |   80.42   75 |   79.55   78  ACC
  79  Arizona State           =  79.75    5   2   67.45( 309)    0   0  |    0   1  |   79.77   80 |   79.82   79 |   79.57   80 |   79.20   79  BIG 12
  80  Murray State            =  79.67    6   1   67.24( 316)    0   0  |    1   1  |   79.77   79 |   79.80   80 |   78.99   86 |   77.67   91  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
  81  Mississippi State       =  79.64    5   3   73.69( 126)    0   0  |    0   0  |   79.77   81 |   79.74   81 |   78.89   88 |   77.25   95  SEC
  82  Rutgers                 =  79.42    5   2   66.38( 327)    0   1  |    0   1  |   79.50   82 |   79.50   82 |   78.93   87 |   76.32  105  BIG TEN
  83  Georgetown              =  79.40    6   2   69.01( 262)    0   2  |    0   2  |   79.39   84 |   79.48   83 |   79.31   83 |   80.15   75  BIG EAST
  84  Washington              =  79.31    5   2   69.36( 256)    0   1  |    0   1  |   79.27   85 |   79.23   84 |   79.67   79 |   81.99   60  BIG TEN
  85  Stanford                =  79.27    6   3   70.14( 223)    0   0  |    0   1  |   79.25   87 |   79.22   85 |   79.49   82 |   79.15   80  ACC
  86  Syracuse                =  79.18    5   2   65.70( 338)    0   1  |    0   2  |   79.46   83 |   78.64   90 |   79.03   85 |   78.86   81  ACC
  87  Oklahoma                =  79.09    5   2   64.12( 357)    0   0  |    1   0  |   78.87   89 |   79.14   86 |   79.93   78 |   81.21   64  SEC
  88  George Mason            =  79.09    7   1   62.31( 362)    0   0  |    0   0  |   79.08   88 |   79.07   87 |   79.16   84 |   76.99  100  A10
  89  Memphis                 =  79.04    6   2   80.64(  23)    2   1  |    2   1  |   79.25   86 |   78.81   88 |   78.53   91 |   80.64   70  AMERICAN
  90  Davidson                =  78.66    6   2   70.48( 212)    0   0  |    0   0  |   78.75   91 |   78.49   93 |   78.60   90 |   76.62  104  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
  91  Oregon State            =  78.64    9   0   65.52( 339)    0   0  |    0   0  |   78.79   90 |   78.73   89 |   77.81   95 |   78.12   86  PAC-12
  92  Tulsa                   =  78.62    4   3   70.54( 211)    0   0  |    0   0  |   78.61   92 |   78.57   91 |   78.73   89 |   78.13   85  AMERICAN
  93  South Carolina          =  78.49    6   1   64.33( 354)    0   0  |    0   1  |   78.54   93 |   78.45   94 |   78.34   94 |   78.38   83  SEC
  94  Illinois State          =  78.49    2   4   80.24(  28)    0   1  |    0   2  |   78.50   94 |   78.50   92 |   78.44   92 |   76.06  108  MVC
  95  Colorado                =  78.40    3   4   75.40(  83)    0   0  |    0   1  |   78.41   95 |   78.39   95 |   78.37   93 |   77.14   97  BIG 12
  96  Wright State            =  78.10    5   2   72.52( 153)    0   0  |    0   0  |   78.25   96 |   78.24   96 |   77.18  101 |   75.78  112  HORIZON
  97  Maryland                =  77.75    3   5   75.48(  81)    0   1  |    0   3  |   77.98   97 |   77.39  101 |   77.47   96 |   73.34  144  BIG TEN
  98  UC Santa Barbara        =  77.62    5   0   67.43( 310)    0   0  |    0   0  |   77.73   98 |   77.67   97 |   77.09  102 |   76.26  106  BIG WEST
  99  Miami (OH)              =  77.53    5   0   68.63( 277)    0   0  |    0   0  |   77.55   99 |   77.52   99 |   77.43   98 |   79.63   77  MAC
 100  McNeese                 =  77.40    2   2   74.87(  95)    0   0  |    0   0  |   77.36  100 |   77.53   98 |   77.35   99 |   78.10   87  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 101  Akron                   =  77.18    3   3   70.14( 226)    0   0  |    0   0  |   77.18  102 |   77.06  104 |   77.44   97 |   75.95  110  MAC
 102  Sam Houston             =  77.10    2   4   86.09(   7)    0   2  |    0   2  |   77.22  101 |   76.93  105 |   76.93  104 |   75.37  115  CUSA
 103  Colorado State          =  77.09    5   3   73.17( 138)    0   1  |    0   1  |   76.96  103 |   77.33  102 |   77.20  100 |   77.91   88  PAC-12
 104  Northwestern            =  76.83    5   3   68.78( 270)    0   0  |    0   0  |   76.63  106 |   77.18  103 |   77.03  103 |   78.39   82  BIG TEN
 105  St. Bonaventure         =  76.72    7   1   67.49( 308)    0   0  |    0   0  |   76.79  104 |   76.71  106 |   76.48  105 |   76.69  103  A10
 106  Texas State             =  76.60    9   0   65.74( 336)    0   0  |    0   0  |   76.76  105 |   76.55  107 |   76.02  110 |   74.68  122  PAC-12
 107  Seattle U               =  76.37    5   3   68.72( 274)    0   0  |    0   0  |   75.94  110 |   77.44  100 |   76.21  106 |   74.27  127  WCC
 108  Boston College          =  76.18    7   1   66.05( 331)    0   0  |    0   1  |   76.25  107 |   76.24  108 |   75.80  112 |   77.06   98  ACC
 109  Rhode Island            =  75.92    6   1   63.86( 358)    0   0  |    0   0  |   76.02  108 |   75.90  110 |   75.54  114 |   75.26  116  A10
 110  UNLV                    =  75.91    5   3   73.20( 137)    0   1  |    0   2  |   75.88  111 |   75.90  111 |   76.04  109 |   76.94  101  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 111  Penn State              =  75.89    6   2   66.32( 329)    0   0  |    0   0  |   75.96  109 |   75.95  109 |   75.47  115 |   75.71  113  BIG TEN
 112  Belmont                 =  75.77    3   3   71.43( 182)    0   0  |    0   0  |   75.68  112 |   75.79  112 |   76.13  107 |   76.86  102  MVC
 113  Stephen F. Austin       =  75.68    4   1   70.32( 216)    0   0  |    0   0  |   75.63  113 |   75.67  114 |   75.88  111 |   77.52   93  SOUTHLAND
 114  Utah Valley             =  75.55    4   2   72.42( 155)    0   0  |    0   0  |   75.51  116 |   75.76  113 |   75.36  117 |   77.27   94  BIG WEST
 115  Dayton                  =  75.53    4   4   69.69( 244)    0   0  |    0   1  |   75.40  117 |   75.55  115 |   76.07  108 |   75.84  111  A10
 116  Washington State        =  75.52    3   4   76.88(  63)    0   1  |    0   1  |   75.52  114 |   75.45  118 |   75.65  113 |   74.28  126  PAC-12
 117  Montana State           =  75.47    2   4   80.94(  21)    0   2  |    0   2  |   75.51  115 |   75.52  116 |   75.22  118 |   73.57  142  BIG SKY
 118  UC Irvine               =  75.40    2   3   75.20(  86)    0   0  |    0   0  |   75.38  118 |   75.45  117 |   75.38  116 |   74.02  134  BIG WEST
 119  Western Kentucky        =  75.25    3   3   78.37(  40)    0   1  |    0   1  |   75.37  119 |   75.23  119 |   74.79  123 |   73.58  141  CUSA
 120  Kansas State            =  75.18    3   5   76.19(  67)    0   3  |    0   3  |   75.30  120 |   74.90  121 |   75.15  119 |   75.18  117  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 121  Pacific                 =  74.95    5   2   67.35( 312)    0   0  |    0   0  |   74.93  121 |   74.98  120 |   74.97  121 |   75.03  119  WCC
 122  Saint Joseph's          =  74.89    6   1   67.81( 299)    0   0  |    0   0  |   74.87  122 |   74.85  122 |   75.03  120 |   77.19   96  A10
 123  St. Thomas              =  74.67    4   6   70.86( 198)    0   0  |    0   1  |   74.75  123 |   74.38  124 |   74.84  122 |   71.06  171  SUMMIT
 124  Charlotte               =  74.53    6   2   71.43( 183)    0   0  |    0   0  |   74.57  124 |   74.57  123 |   74.30  124 |   75.10  118  AMERICAN
 125  UNC Wilmington          =  74.29    6   1   68.29( 288)    0   0  |    0   0  |   74.29  125 |   74.29  125 |   74.28  125 |   76.01  109  CAA
 126  Furman                  =  73.75    6   1   68.80( 269)    0   0  |    0   0  |   73.80  126 |   73.82  126 |   73.42  132 |   74.20  130  SOCON
 127  North Texas             =  73.64    4   3   73.15( 139)    0   0  |    0   0  |   73.62  127 |   73.68  127 |   73.64  128 |   74.66  123  AMERICAN
 128  Liberty                 =  73.55    4   4   73.10( 140)    0   0  |    0   0  |   73.54  128 |   73.49  129 |   73.75  127 |   73.73  138  CUSA
 129  Yale                    =  73.55    5   4   73.35( 133)    0   0  |    0   1  |   73.48  130 |   73.50  128 |   73.93  126 |   76.24  107  IVY
 130  Duquesne                =  73.51    5   2   68.14( 292)    0   0  |    0   0  |   73.50  129 |   73.46  130 |   73.62  129 |   75.38  114  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 131  Cal State Fullerton     =  73.42    3   2   78.08(  48)    0   1  |    0   2  |   73.44  131 |   73.41  131 |   73.32  135 |   73.25  147  BIG WEST
 132  Florida Atlantic        =  73.30    4   2   69.25( 258)    0   0  |    0   0  |   73.27  132 |   73.26  132 |   73.51  131 |   74.83  120  AMERICAN
 133  UAB                     =  73.21    4   3   70.05( 232)    0   0  |    0   0  |   73.16  134 |   73.11  135 |   73.58  130 |   74.06  133  AMERICAN
 134  UIC                     =  73.16    4   3   65.86( 333)    0   1  |    0   1  |   73.15  135 |   73.12  134 |   73.28  136 |   74.09  132  MVC
 135  Marshall                =  73.08    4   4   69.68( 245)    0   0  |    0   2  |   73.14  136 |   73.13  133 |   72.71  144 |   70.56  183  SUN BELT
 136  Utah                    =  73.07    3   3   68.65( 276)    0   0  |    0   1  |   73.01  138 |   73.07  137 |   73.34  133 |   74.01  135  BIG 12
 137  Richmond                =  73.04    5   3   70.32( 217)    0   0  |    0   0  |   73.18  133 |   72.94  138 |   72.66  146 |   73.72  139  A10
 138  James Madison           =  72.99    5   2   71.00( 194)    0   0  |    0   0  |   73.07  137 |   72.92  139 |   72.78  141 |   72.74  153  SUN BELT
 139  Fordham                 =  72.99    6   2   67.72( 303)    0   1  |    0   1  |   72.95  139 |   73.10  136 |   72.95  137 |   74.26  128  A10
 140  Fresno State            =  72.93    5   2   67.62( 306)    0   0  |    0   0  |   72.86  141 |   72.87  141 |   73.33  134 |   74.71  121  PAC-12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 141  Central Arkansas        =  72.86    3   3   77.89(  51)    0   0  |    0   3  |   72.91  140 |   72.87  142 |   72.65  147 |   72.85  150  UAC
 142  Towson                  =  72.80    5   4   69.62( 247)    0   0  |    0   0  |   72.75  142 |   72.90  140 |   72.82  139 |   72.20  158  CAA
 143  Toledo                  =  72.76    3   4   74.89(  94)    0   1  |    0   1  |   72.73  143 |   72.83  143 |   72.76  142 |   73.04  149  MAC
 144  Portland State          =  72.72    3   4   78.13(  46)    0   1  |    0   1  |   72.65  147 |   72.82  144 |   72.81  140 |   73.29  146  BIG SKY
 145  Kennesaw State          =  72.66    3   3   68.91( 265)    0   1  |    0   1  |   72.73  144 |   72.46  148 |   72.74  143 |   72.05  159  CUSA
 146  Arkansas State          =  72.64    6   2   67.97( 297)    0   1  |    0   1  |   72.54  148 |   72.78  145 |   72.83  138 |   74.59  124  SUN BELT
 147  Valparaiso              =  72.64    4   2   70.13( 227)    0   0  |    1   0  |   72.71  146 |   72.58  147 |   72.46  152 |   73.82  137  MVC
 148  Columbia                =  72.52    5   2   64.26( 355)    0   0  |    0   0  |   72.71  145 |   72.03  156 |   72.59  148 |   71.45  162  IVY
 149  William & Mary          =  72.51    4   3   71.73( 172)    0   1  |    0   1  |   72.49  150 |   72.59  146 |   72.49  151 |   73.41  143  CAA
 150  Southern Illinois       =  72.49    2   5   69.50( 252)    0   0  |    0   0  |   72.46  151 |   72.45  150 |   72.71  145 |   70.17  196  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 151  Charleston              =  72.43    4   2   69.52( 251)    0   0  |    0   0  |   72.45  152 |   72.45  149 |   72.32  154 |   72.66  155  CAA
 152  San Diego               =  72.43    6   1   67.75( 300)    0   0  |    0   0  |   72.51  149 |   72.31  153 |   72.28  155 |   73.32  145  WCC
 153  App State               =  72.39    5   3   74.42( 106)    0   0  |    0   1  |   72.45  153 |   72.45  151 |   72.02  158 |   73.64  140  SUN BELT
 154  Loyola Marymount        =  72.33    4   4   67.98( 296)    0   0  |    0   0  |   72.26  155 |   72.38  152 |   72.55  149 |   71.25  169  WCC
 155  San Francisco           =  72.17    5   3   67.73( 302)    0   0  |    0   0  |   72.15  156 |   72.19  154 |   72.24  156 |   73.86  136  WCC
 156  Lamar                   =  72.11    2   2   69.62( 248)    0   0  |    0   0  |   72.29  154 |   71.75  161 |   71.99  159 |   69.06  219  SOUTHLAND
 157  Hawai'i                 =  72.10    3   2   67.67( 304)    0   0  |    0   0  |   72.00  157 |   72.09  155 |   72.55  150 |   74.26  129  MOUNTAIN WEST
 158  UT Arlington            =  71.87    4   2   69.22( 259)    0   0  |    0   0  |   71.87  158 |   71.88  158 |   71.86  160 |   72.77  152  UAC
 159  UT Rio Grande Valley    =  71.83    2   3   73.04( 142)    0   0  |    0   0  |   71.79  160 |   71.78  160 |   72.09  157 |   72.72  154  SOUTHLAND
 160  Northern Iowa           =  71.82    3   5   72.35( 158)    0   1  |    0   1  |   71.65  161 |   71.94  157 |   72.35  153 |   74.58  125  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 161  UTEP                    =  71.82    6   1   65.17( 345)    0   0  |    0   0  |   71.81  159 |   71.85  159 |   71.79  161 |   71.06  170  MOUNTAIN WEST
 162  Pennsylvania            =  71.61    4   4   70.19( 220)    0   1  |    0   1  |   71.59  163 |   71.60  162 |   71.72  162 |   71.94  160  IVY
 163  UT Martin               =  71.53    3   3   72.75( 146)    0   0  |    0   0  |   71.62  162 |   71.50  163 |   71.20  166 |   69.71  203  OVC
 164  San José State          =  71.47    5   3   68.46( 284)    0   0  |    0   0  |   71.55  164 |   71.22  165 |   71.60  163 |   71.50  161  MOUNTAIN WEST
 165  Tennessee Tech          =  71.19    5   2   70.70( 206)    0   0  |    0   1  |   71.37  165 |   70.94  170 |   70.88  173 |   68.02  236  SOCON
 166  Siena                   =  71.14    5   3   71.21( 188)    0   1  |    0   1  |   71.09  167 |   71.22  164 |   71.18  167 |   72.61  156  METRO
 167  Georgia Tech            =  71.12    6   2   60.72( 365)    0   0  |    0   1  |   71.11  166 |   71.13  166 |   71.15  168 |   72.77  151  ACC
 168  Cornell                 =  71.05    3   3   68.48( 283)    0   0  |    0   0  |   71.02  169 |   70.91  171 |   71.45  164 |   70.91  173  IVY
 169  Massachusetts           =  71.05    4   2   65.73( 337)    0   0  |    0   0  |   71.09  168 |   71.07  167 |   70.89  171 |   70.72  178  MAC
 170  Middle Tennessee        =  70.95    5   2   70.05( 231)    0   1  |    0   1  |   70.89  172 |   70.90  172 |   71.32  165 |   74.13  131  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 171  Old Dominion            =  70.91    5   2   68.71( 275)    0   1  |    0   1  |   71.00  170 |   71.00  168 |   70.34  184 |   70.59  182  SUN BELT
 172  Campbell                =  70.87    3   4   75.90(  72)    0   0  |    0   1  |   70.83  174 |   70.84  174 |   71.12  169 |   71.27  168  CAA
 173  Austin Peay             =  70.86    0   4   77.28(  57)    0   0  |    0   0  |   70.87  173 |   70.84  175 |   70.85  174 |   68.65  224  UAC
 174  Rice                    =  70.73    5   3   72.72( 147)    0   0  |    0   0  |   70.73  175 |   70.70  176 |   70.78  177 |   72.27  157  AMERICAN
 175  Loyola Chicago          =  70.73    4   4   70.65( 208)    0   0  |    0   0  |   70.89  171 |   70.59  177 |   70.30  186 |   68.82  222  A10
 176  Temple                  =  70.72    3   4   70.04( 233)    0   0  |    0   0  |   70.57  179 |   70.86  173 |   71.10  170 |   71.33  166  AMERICAN
 177  Cal State Northridge    =  70.57    1   4   74.24( 109)    0   0  |    0   0  |   70.55  180 |   70.47  182 |   70.83  176 |   69.00  221  BIG WEST
 178  Idaho                   =  70.56    1   4   74.99(  90)    0   0  |    0   0  |   70.50  182 |   70.53  180 |   70.85  175 |   70.35  188  BIG SKY
 179  Colgate                 =  70.55    3   4   75.61(  80)    0   1  |    0   1  |   70.71  176 |   70.02  192 |   70.89  172 |   69.41  210  PATRIOT
 180  East Tennessee State    =  70.55    3   4   70.70( 205)    0   0  |    0   1  |   70.58  177 |   70.58  178 |   70.36  183 |   70.76  176  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 181  Florida International   =  70.53    4   2   66.34( 328)    0   0  |    0   0  |   70.52  181 |   70.54  179 |   70.52  182 |   71.36  165  CUSA
 182  Hofstra                 =  70.51    2   5   70.14( 224)    0   0  |    0   0  |   70.27  185 |   70.96  169 |   70.70  178 |   71.40  163  CAA
 183  Howard                  =  70.48    3   4   72.41( 156)    0   0  |    0   0  |   70.46  183 |   70.50  181 |   70.54  180 |   70.43  186  MEAC
 184  Western Michigan        =  70.42    4   1   68.58( 281)    0   0  |    0   0  |   70.58  178 |   70.40  183 |   69.80  196 |   69.42  209  MAC
 185  UC San Diego            =  70.31    3   3   71.44( 180)    0   1  |    0   1  |   70.25  186 |   70.31  184 |   70.58  179 |   73.18  148  BIG WEST
 186  South Dakota State      =  70.26    3   4   69.97( 237)    0   0  |    0   0  |   70.34  184 |   70.27  185 |   69.88  195 |   69.72  202  SUMMIT
 187  Texas A&M-Corpus Christ =  70.25    1   5   78.17(  45)    0   0  |    0   1  |   70.25  187 |   70.22  186 |   70.33  185 |   69.32  214  SOUTHLAND
 188  Princeton               =  70.19    5   3   72.30( 159)    0   0  |    0   0  |   70.19  188 |   70.21  187 |   70.16  190 |   71.01  172  IVY
 189  Bradley                 =  70.16    2   5   70.06( 229)    0   0  |    0   0  |   70.05  190 |   70.19  189 |   70.53  181 |   70.33  190  MVC
 190  Drake                   =  70.11    4   4   68.45( 285)    0   0  |    0   0  |   70.07  189 |   70.12  190 |   70.26  187 |   70.25  192  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 191  Louisiana Tech          =  69.94    4   3   67.11( 320)    0   0  |    0   1  |   69.90  192 |   69.96  193 |   70.09  191 |   70.40  187  SUN BELT
 192  Bowling Green           =  69.93    4   3   65.21( 343)    0   0  |    0   1  |   69.82  194 |   70.20  188 |   69.88  194 |   71.30  167  MAC
 193  Mercer                  =  69.92    2   5   77.30(  56)    0   0  |    0   1  |   69.90  191 |   69.92  194 |   70.01  192 |   69.99  198  SOCON
 194  Missouri State          =  69.86    2   1   66.54( 326)    0   0  |    0   0  |   69.85  193 |   69.85  195 |   69.91  193 |   70.75  177  CUSA
 195  Kent State              =  69.79    2   3   72.27( 160)    0   0  |    0   0  |   69.59  198 |   70.03  191 |   70.20  189 |   70.84  175  MAC
 196  Merrimack               =  69.73    3   5   70.39( 213)    0   1  |    0   1  |   69.65  196 |   69.65  197 |   70.22  188 |   68.63  225  METRO
 197  Ohio                    =  69.67    4   2   69.38( 254)    0   0  |    0   1  |   69.70  195 |   69.73  196 |   69.39  201 |   70.70  179  MAC
 198  Radford                 =  69.61    3   5   74.63( 103)    0   0  |    0   1  |   69.61  197 |   69.62  198 |   69.59  199 |   68.08  234  BIG SOUTH
 199  Tennessee State         =  69.51    0   4   86.93(   4)    0   0  |    0   2  |   69.48  199 |   69.42  200 |   69.76  197 |   69.02  220  OVC
 200  Troy                    =  69.34    3   5   72.97( 144)    0   0  |    0   2  |   69.31  200 |   69.30  201 |   69.59  198 |   70.54  184  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 201  Monmouth                =  69.23    1   6   80.00(  30)    0   1  |    0   2  |   69.24  201 |   69.23  203 |   69.16  204 |   69.43  208  CAA
 202  Samford                 =  69.18    3   2   70.99( 195)    0   0  |    0   0  |   69.15  204 |   69.16  205 |   69.35  202 |   70.63  181  SOCON
 203  Florida Gulf Coast      =  69.14    2   5   75.13(  87)    0   0  |    0   1  |   69.17  203 |   69.18  204 |   68.89  210 |   67.30  253  ATLANTIC SUN
 204  Chattanooga             =  69.12    4   3   71.06( 191)    0   1  |    0   1  |   69.22  202 |   69.23  202 |   68.49  220 |   67.28  255  SOCON
 205  UC Davis                =  69.10    4   3   64.72( 349)    0   0  |    0   0  |   69.04  205 |   69.03  208 |   69.43  200 |   69.68  204  MOUNTAIN WEST
 206  Boston University       =  69.00    5   2   69.61( 249)    0   0  |    0   0  |   69.03  206 |   69.02  209 |   68.84  212 |   69.89  199  PATRIOT
 207  Drexel                  =  68.95    4   3   70.38( 214)    0   1  |    0   1  |   68.92  211 |   68.94  210 |   69.09  207 |   70.66  180  CAA
 208  Montana                 =  68.93    1   3   77.82(  52)    0   0  |    0   0  |   68.68  217 |   69.47  199 |   68.98  209 |   70.13  197  BIG SKY
 209  Pepperdine              =  68.90    3   3   68.96( 263)    0   0  |    0   0  |   68.99  207 |   68.88  212 |   68.59  217 |   67.35  252  WCC
 210  American University     =  68.90    5   3   70.01( 235)    0   0  |    0   1  |   68.93  210 |   68.94  211 |   68.71  216 |   69.86  201  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 211  Eastern Michigan        =  68.88    4   2   69.85( 239)    0   0  |    0   0  |   68.96  208 |   68.71  218 |   68.86  211 |   70.24  193  MAC
 212  Elon                    =  68.86    3   5   74.90(  93)    0   0  |    0   1  |   68.96  209 |   68.84  213 |   68.48  221 |   68.10  233  CAA
 213  Buffalo                 =  68.85    1   4   75.80(  76)    0   0  |    0   0  |   68.79  213 |   68.83  214 |   69.13  205 |   67.94  237  MAC
 214  Cal Poly                =  68.82    2   3   80.43(  26)    0   1  |    0   1  |   68.83  212 |   68.83  215 |   68.79  214 |   70.45  185  BIG WEST
 215  Harvard                 =  68.81    1   6   70.69( 207)    0   0  |    0   0  |   68.77  214 |   68.75  216 |   69.05  208 |   67.28  254  IVY
 216  New Mexico State        =  68.75    1   6   73.79( 125)    0   1  |    0   2  |   68.70  216 |   68.68  219 |   69.10  206 |   67.51  249  CUSA
 217  South Alabama           =  68.75    5   5   70.37( 215)    0   0  |    0   0  |   68.59  221 |   69.11  206 |   68.79  213 |   70.34  189  SUN BELT
 218  Eastern Washington      =  68.73    1   6   81.65(  17)    0   0  |    0   0  |   68.64  218 |   69.05  207 |   68.55  219 |   70.22  194  BIG SKY
 219  Stony Brook             =  68.73    3   2   68.61( 279)    0   0  |    0   0  |   68.71  215 |   68.74  217 |   68.79  215 |   69.32  215  CAA
 220  North Dakota State      =  68.71    1   8   75.40(  84)    0   1  |    0   1  |   68.61  219 |   68.65  220 |   69.25  203 |   68.57  226  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 221  Denver                  =  68.55    0   6   79.10(  35)    0   1  |    0   2  |   68.59  220 |   68.53  221 |   68.39  222 |   65.31  278  WCC
 222  Jacksonville State      =  68.40    3   5   71.89( 166)    0   1  |    0   1  |   68.35  222 |   68.42  222 |   68.57  218 |   69.12  218  CUSA
 223  Lipscomb                =  68.34    3   6   78.20(  42)    0   1  |    0   4  |   68.34  223 |   68.34  224 |   68.32  224 |   69.40  211  ATLANTIC SUN
 224  Portland                =  68.29    2   5   73.57( 129)    0   0  |    0   0  |   68.26  224 |   68.33  225 |   68.34  223 |   69.18  216  WCC
 225  Milwaukee               =  68.10    1   6   84.58(  12)    0   1  |    0   3  |   68.03  226 |   68.34  223 |   67.96  230 |   66.83  260  HORIZON
 226  Western Carolina        =  68.03    1   5   79.20(  34)    0   0  |    0   1  |   68.06  225 |   68.07  226 |   67.86  234 |   67.27  256  SOCON
 227  Tarleton State          =  67.99    3   3   70.82( 201)    0   0  |    0   1  |   67.90  228 |   68.05  227 |   68.25  226 |   69.49  207  UAC
 228  Bethune-Cookman         =  67.95    0   7   83.51(  13)    0   1  |    0   2  |   68.02  227 |   67.94  231 |   67.65  236 |   64.21  291  SWAC
 229  Utah Tech               =  67.87    0   6   84.78(  11)    0   1  |    0   1  |   67.81  229 |   67.80  232 |   68.29  225 |   67.79  242  BIG SKY
 230  Purdue Fort Wayne       =  67.86    4   2   68.77( 271)    0   0  |    0   0  |   67.78  230 |   68.04  229 |   67.88  232 |   69.65  205  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 231  Oakland                 =  67.82    1   8   87.56(   3)    0   3  |    0   4  |   67.67  236 |   67.95  230 |   68.21  227 |   70.86  174  HORIZON
 232  Indiana State           =  67.77    2   4   69.48( 253)    0   0  |    0   0  |   67.70  233 |   67.73  233 |   68.14  228 |   68.36  229  MVC
 233  Tulane                  =  67.77    3   5   67.24( 315)    0   0  |    0   0  |   67.76  231 |   67.72  234 |   67.87  233 |   66.62  263  AMERICAN
 234  UMass Lowell            =  67.65    5   3   70.14( 225)    0   0  |    0   1  |   67.72  232 |   67.71  235 |   67.27  245 |   67.11  257  AM. EAST
 235  Green Bay               =  67.65    2   5   75.09(  88)    0   0  |    0   2  |   67.67  235 |   67.68  236 |   67.47  239 |   67.64  248  HORIZON
 236  Queens University       =  67.64    3   5   81.26(  20)    0   2  |    0   4  |   67.46  240 |   68.04  228 |   67.64  237 |   71.37  164  ATLANTIC SUN
 237  Charleston Southern     =  67.53    3   5   72.49( 154)    0   0  |    0   0  |   67.50  238 |   67.51  237 |   67.70  235 |   67.78  244  BIG SOUTH
 238  Houston Christian       =  67.50    3   1   62.99( 360)    0   0  |    0   0  |   67.55  237 |   67.47  239 |   67.35  241 |   66.46  265  SOUTHLAND
 239  Northern Illinois       =  67.49    5   3   73.97( 119)    0   0  |    0   1  |   67.68  234 |   67.33  240 |   67.00  253 |   67.81  241  HORIZON
 240  UC Riverside            =  67.46    2   3   72.59( 152)    0   0  |    0   0  |   67.50  239 |   67.47  238 |   67.26  246 |   67.37  251  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 241  Robert Morris           =  67.29    1   6   78.19(  44)    0   0  |    0   1  |   67.16  244 |   67.19  242 |   68.05  229 |   69.40  212  HORIZON
 242  Idaho State             =  67.25    1   5   80.33(  27)    0   1  |    0   1  |   67.18  242 |   67.24  241 |   67.56  238 |   66.88  258  BIG SKY
 243  Southern Miss           =  67.22    4   4   69.61( 250)    0   1  |    0   1  |   67.21  241 |   67.18  244 |   67.33  242 |   69.52  206  SUN BELT
 244  Youngstown State        =  67.12    3   4   74.86(  96)    0   0  |    0   2  |   67.18  243 |   67.05  247 |   67.01  252 |   70.20  195  HORIZON
 245  East Carolina           =  67.11    3   4   65.18( 344)    0   0  |    0   0  |   67.11  246 |   67.12  245 |   67.11  249 |   66.09  270  AMERICAN
 246  Delaware                =  67.05    2   4   76.78(  64)    0   1  |    0   2  |   67.11  245 |   67.02  250 |   66.82  258 |   66.78  261  CUSA
 247  Central Michigan        =  67.03    3   3   74.63( 102)    0   0  |    0   0  |   67.04  247 |   67.12  246 |   66.78  260 |   68.50  228  MAC
 248  Oral Roberts            =  66.98    3   3   75.77(  77)    0   0  |    0   0  |   66.98  249 |   66.96  251 |   67.03  251 |   67.86  239  SUMMIT
 249  Vermont                 =  66.97    2   7   70.16( 222)    0   0  |    0   0  |   66.97  250 |   67.02  249 |   66.83  257 |   64.67  284  AM. EAST
 250  Georgia State           =  66.96    2   5   69.85( 240)    0   0  |    0   0  |   67.00  248 |   67.03  248 |   66.67  261 |   63.32  312  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 251  Abilene Christian       =  66.93    2   3   74.04( 117)    0   0  |    0   0  |   66.89  251 |   66.85  253 |   67.29  243 |   68.23  232  UAC
 252  La Salle                =  66.93    3   4   68.07( 294)    0   1  |    0   1  |   66.88  252 |   66.91  252 |   67.17  247 |   67.90  238  A10
 253  Quinnipiac              =  66.81    2   5   68.75( 272)    0   1  |    0   1  |   66.74  254 |   66.81  254 |   67.12  248 |   66.18  267  METRO
 254  Georgia Southern        =  66.77    3   6   69.63( 246)    0   0  |    0   0  |   66.73  255 |   66.80  255 |   66.88  256 |   66.68  262  SUN BELT
 255  Northern Arizona        =  66.73    1   5   82.34(  15)    0   1  |    0   1  |   66.77  253 |   66.78  256 |   66.48  262 |   64.44  290  BIG SKY
 256  California Baptist      =  66.66    2   5   65.28( 342)    0   0  |    0   0  |   66.15  265 |   67.18  243 |   67.92  231 |   69.38  213  BIG WEST
 257  Winthrop                =  66.63    0   7   68.93( 264)    0   1  |    0   1  |   66.53  257 |   66.52  261 |   67.27  244 |   65.32  277  BIG SOUTH
 258  Northern Colorado       =  66.62    1   5   74.22( 110)    0   1  |    0   1  |   66.44  262 |   66.62  257 |   67.39  240 |   69.88  200  BIG SKY
 259  Northeastern            =  66.57    2   6   77.39(  55)    0   1  |    0   2  |   66.59  256 |   66.61  259 |   66.43  263 |   66.03  271  CAA
 260  Long Island University  =  66.56    1   7   74.07( 115)    0   0  |    0   0  |   66.50  258 |   66.52  262 |   66.90  255 |   66.12  269  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 261  Wofford                 =  66.55    3   4   73.90( 123)    0   0  |    0   2  |   66.46  261 |   66.55  260 |   66.91  254 |   68.78  223  SOCON
 262  Marist                  =  66.50    3   4   66.24( 330)    0   0  |    0   0  |   66.47  260 |   66.39  264 |   66.78  259 |   67.78  243  METRO
 263  Long Beach State        =  66.47    2   5   75.71(  79)    0   1  |    0   1  |   66.49  259 |   66.49  263 |   66.37  264 |   67.84  240  BIG WEST
 264  Fairfield               =  66.39    5   2   64.55( 352)    0   0  |    0   1  |   66.14  267 |   66.62  258 |   67.06  250 |   69.17  217  METRO
 265  Sacramento State        =  66.33    0   4   75.92(  70)    0   0  |    0   0  |   66.31  263 |   66.36  265 |   66.36  266 |   64.53  289  BIG WEST
 266  Bellarmine              =  66.28    3   6   78.31(  41)    0   1  |    0   2  |   66.26  264 |   66.30  266 |   66.34  267 |   67.40  250  ATLANTIC SUN
 267  Evansville              =  66.11    2   4   73.03( 143)    0   0  |    0   1  |   66.15  266 |   66.04  268 |   66.03  268 |   65.05  281  MVC
 268  North Dakota            =  66.05    4   4   69.83( 241)    0   0  |    0   1  |   65.96  268 |   66.09  267 |   66.36  265 |   67.64  247  SUMMIT
 269  Longwood                =  65.76    3   4   68.62( 278)    0   0  |    0   0  |   65.76  269 |   65.75  270 |   65.73  271 |   66.15  268  BIG SOUTH
 270  Dartmouth               =  65.61    2   4   66.54( 325)    0   0  |    0   0  |   65.59  270 |   65.65  271 |   65.66  274 |   64.65  285  IVY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 271  Nicholls                =  65.59    1   6   74.33( 107)    0   0  |    0   1  |   65.57  271 |   65.56  272 |   65.73  272 |   65.73  273  SOUTHLAND
 272  South Dakota            =  65.47    2   5   67.20( 317)    0   1  |    0   1  |   65.36  272 |   65.52  273 |   65.88  270 |   63.96  298  SUMMIT
 273  LSU New Orleans         =  65.42    1   4   72.69( 149)    0   1  |    0   2  |   65.33  274 |   65.34  274 |   65.97  269 |   67.66  246  SOUTHLAND
 274  Southeast Missouri Stat =  65.34    1   5   71.71( 173)    0   0  |    0   0  |   65.34  273 |   65.33  275 |   65.34  277 |   65.26  279  OVC
 275  SIU Edwardsville        =  65.26    1   5   73.92( 122)    0   1  |    0   2  |   65.28  275 |   65.07  281 |   65.47  276 |   64.58  287  OVC
 276  Cal State Bakersfield   =  65.08    3   3   68.28( 289)    0   0  |    0   0  |   65.16  276 |   65.15  278 |   64.60  288 |   63.51  307  BIG WEST
 277  Northern Kentucky       =  65.07    2   5   71.43( 181)    0   0  |    0   2  |   64.67  284 |   65.86  269 |   65.28  279 |   68.35  230  HORIZON
 278  Iona                    =  65.02    3   6   66.71( 324)    0   1  |    0   1  |   65.00  277 |   65.09  279 |   65.01  283 |   64.71  283  METRO
 279  North Carolina A&T      =  64.99    3   2   62.28( 363)    0   0  |    0   0  |   64.99  278 |   65.01  282 |   64.95  285 |   65.44  276  CAA
 280  Coastal Carolina        =  64.95    2   5   72.71( 148)    0   1  |    0   3  |   64.77  282 |   65.16  277 |   65.32  278 |   65.83  272  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 281  Ball State              =  64.91    1   4   74.21( 113)    0   0  |    0   1  |   64.89  279 |   64.88  284 |   65.09  282 |   64.05  296  MAC
 282  Weber State             =  64.89    1   6   75.82(  74)    0   1  |    0   1  |   64.71  283 |   64.94  283 |   65.58  275 |   67.66  245  BIG SKY
 283  Navy                    =  64.87    4   4   66.80( 323)    0   0  |    0   0  |   64.49  289 |   65.29  276 |   65.70  273 |   70.30  191  PATRIOT
 284  Grambling               =  64.85    3   3   74.21( 111)    0   1  |    0   1  |   64.85  280 |   64.82  285 |   64.92  286 |   66.88  259  SWAC
 285  Omaha                   =  64.84    2   5   73.95( 120)    0   2  |    0   2  |   64.64  286 |   65.09  280 |   65.23  280 |   66.33  266  SUMMIT
 286  Presbyterian            =  64.82    2   4   74.74(  99)    0   0  |    0   2  |   64.81  281 |   64.76  286 |   64.99  284 |   66.58  264  BIG SOUTH
 287  UNC Asheville           =  64.73    2   6   71.03( 193)    0   0  |    0   1  |   64.67  285 |   64.65  287 |   65.16  281 |   65.59  275  BIG SOUTH
 288  Northwestern State      =  64.66    1   5   75.48(  82)    0   0  |    0   1  |   64.62  287 |   64.63  288 |   64.88  287 |   64.20  292  SOUTHLAND
 289  Eastern Kentucky        =  64.42    1   4   72.10( 163)    0   0  |    0   0  |   64.51  288 |   64.28  290 |   64.28  293 |   64.05  295  UAC
 290  IU Indianapolis         =  64.36    3   4   68.90( 267)    0   0  |    0   0  |   64.39  291 |   64.39  289 |   64.16  294 |   63.96  297  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 291  Southern Utah           =  64.29    0   6   79.35(  32)    0   1  |    0   1  |   64.25  292 |   64.26  291 |   64.56  289 |   64.11  294  BIG SKY
 292  Lafayette               =  64.23    3   5   69.36( 255)    0   0  |    0   0  |   64.23  293 |   64.17  292 |   64.30  292 |   62.77  319  PATRIOT
 293  Lehigh                  =  64.12    3   5   67.20( 318)    0   0  |    0   1  |   64.43  290 |   63.38  301 |   64.15  295 |   64.15  293  PATRIOT
 294  Lindenwood              =  63.97    0   6   76.91(  62)    0   1  |    0   2  |   63.88  295 |   63.93  293 |   64.40  291 |   63.16  313  OVC
 295  UNC Greensboro          =  63.85    2   4   70.82( 200)    0   0  |    0   0  |   63.87  296 |   63.86  294 |   63.76  298 |   63.69  304  SOCON
 296  East Texas A&M          =  63.78    3   4   77.15(  58)    0   0  |    0   0  |   63.90  294 |   63.72  295 |   63.38  301 |   68.27  231  SOUTHLAND
 297  Incarnate Word          =  63.59    0   7   77.80(  53)    0   0  |    0   1  |   63.49  298 |   63.38  300 |   64.42  290 |   63.85  300  SOUTHLAND
 298  SE Louisiana            =  63.57    3   4   78.42(  39)    0   0  |    0   3  |   63.45  300 |   63.71  296 |   63.88  297 |   68.56  227  SOUTHLAND
 299  Brown                   =  63.56    2   6   64.93( 347)    0   0  |    0   0  |   63.55  297 |   63.52  297 |   63.73  299 |   61.85  330  IVY
 300  UMBC                    =  63.55    2   6   77.99(  49)    0   1  |    0   2  |   63.47  299 |   63.46  298 |   64.04  296 |   68.06  235  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 301  Little Rock             =  63.42    2   4   70.03( 234)    0   0  |    0   0  |   63.43  301 |   63.46  299 |   63.33  302 |   63.58  305  UAC
 302  Mercyhurst              =  63.38    2   5   73.25( 136)    0   0  |    0   1  |   63.34  302 |   63.29  302 |   63.69  300 |   64.61  286  NEC
 303  Prairie View A&M        =  63.17    0   6   86.90(   5)    0   2  |    0   3  |   63.19  303 |   63.18  303 |   63.07  304 |   62.24  326  SWAC
 304  Jacksonville            =  63.01    1   5   77.11(  60)    0   1  |    0   3  |   63.00  304 |   62.99  305 |   63.05  305 |   62.95  317  ATLANTIC SUN
 305  Wagner                  =  62.99    0   5   86.28(   6)    0   2  |    0   2  |   62.97  305 |   62.91  307 |   63.22  303 |   63.50  308  NEC
 306  Hampton                 =  62.96    0   7   73.49( 130)    0   0  |    0   0  |   62.96  306 |   62.97  306 |   62.93  308 |   62.42  324  CAA
 307  Stetson                 =  62.90    0   6   85.60(   8)    0   1  |    0   2  |   62.88  307 |   62.90  308 |   62.97  306 |   62.23  327  ATLANTIC SUN
 308  Louisiana               =  62.74    0   5   75.32(  85)    0   0  |    0   1  |   62.73  308 |   62.66  310 |   62.95  307 |   61.60  331  SUN BELT
 309  Le Moyne                =  62.64    2   6   72.36( 157)    0   1  |    0   2  |   62.64  310 |   62.50  312 |   62.90  309 |   63.01  315  NEC
 310  Bryant                  =  62.61    3   5   71.80( 168)    0   0  |    0   0  |   62.64  311 |   62.68  309 |   62.38  314 |   62.45  322  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 311  Sacred Heart            =  62.53    2   4   66.01( 332)    0   0  |    0   0  |   62.48  312 |   62.55  311 |   62.66  310 |   63.37  310  METRO
 312  Central Connecticut     =  62.43    3   4   70.24( 218)    0   0  |    0   0  |   62.14  315 |   63.04  304 |   62.53  313 |   65.71  274  NEC
 313  New Hampshire           =  62.29    4   4   67.35( 313)    0   0  |    0   0  |   62.36  313 |   62.31  313 |   61.96  319 |   62.62  320  AM. EAST
 314  Alabama State           =  62.21    1   4   80.62(  24)    0   0  |    0   1  |   62.23  314 |   62.21  314 |   62.12  318 |   63.32  311  SWAC
 315  UTSA                    =  62.19    4   4   64.60( 351)    0   0  |    0   0  |   62.66  309 |   61.15  331 |   62.14  317 |   62.93  318  AMERICAN
 316  Alabama A&M             =  62.13    2   3   64.84( 348)    0   0  |    0   0  |   62.09  316 |   62.16  315 |   62.26  315 |   62.27  325  SWAC
 317  Morehead State          =  62.01    1   6   74.28( 108)    0   1  |    0   1  |   61.92  320 |   61.93  319 |   62.53  312 |   62.97  316  OVC
 318  The Citadel             =  61.98    3   3   70.00( 236)    0   0  |    0   0  |   61.95  319 |   61.92  320 |   62.18  316 |   62.61  321  SOCON
 319  Kansas City             =  61.96    3   5   68.29( 287)    0   0  |    0   0  |   62.08  317 |   62.02  317 |   61.29  331 |   59.47  346  SUMMIT
 320  Saint Peter's           =  61.95    0   7   71.49( 177)    0   0  |    0   0  |   61.86  321 |   61.81  322 |   62.63  311 |   62.06  329  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 321  North Alabama           =  61.91    2   2   77.93(  50)    0   1  |    0   1  |   61.98  318 |   61.97  318 |   61.50  327 |   63.15  314  UAC
 322  West Florida            =  61.74    1   6   70.05( 230)    0   0  |    0   1  |   61.76  322 |   61.86  321 |   61.48  328 |   58.99  349  ATLANTIC SUN
 323  New Haven               =  61.73    3   3   71.13( 190)    0   0  |    0   0  |   61.74  323 |   61.67  323 |   61.80  320 |   64.55  288  NEC
 324  Air Force               =  61.68    4   3   67.66( 305)    0   0  |    0   0  |   61.74  324 |   61.60  325 |   61.58  324 |   63.78  301  MOUNTAIN WEST
 325  North Florida           =  61.68    3   4   73.37( 132)    0   2  |    0   2  |   61.67  325 |   61.64  324 |   61.80  321 |   63.89  299  ATLANTIC SUN
 326  Cleveland State         =  61.55    2   4   73.39( 131)    0   0  |    0   1  |   61.25  328 |   62.14  316 |   61.75  322 |   63.39  309  HORIZON
 327  Maine                   =  61.51    4   6   68.74( 273)    0   0  |    0   0  |   61.52  326 |   61.50  329 |   61.46  329 |   62.44  323  AM. EAST
 328  Southern                =  61.42    0   7   89.61(   1)    0   3  |    0   5  |   61.34  327 |   61.54  326 |   61.56  325 |   63.72  302  SWAC
 329  Fairleigh Dickinson     =  61.07    3   3   76.70(  65)    0   1  |    0   1  |   60.80  331 |   61.53  327 |   61.42  330 |   65.14  280  NEC
 330  Manhattan               =  61.01    3   5   68.16( 291)    0   1  |    0   1  |   61.04  329 |   60.66  334 |   61.54  326 |   62.16  328  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 331  UAlbany                 =  60.92    3   5   64.21( 356)    0   0  |    0   0  |   60.89  330 |   60.84  332 |   61.20  332 |   61.60  332  AM. EAST
 332  Detroit Mercy           =  60.79    0   7   77.12(  59)    0   1  |    0   2  |   60.26  336 |   61.53  328 |   61.71  323 |   64.98  282  HORIZON
 333  Binghamton              =  60.71    4   3   67.32( 314)    0   0  |    0   0  |   60.76  332 |   60.70  333 |   60.48  339 |   61.24  336  AM. EAST
 334  Mount St. Mary's        =  60.60    2   5   66.98( 322)    0   0  |    0   0  |   60.24  337 |   61.27  330 |   60.88  334 |   63.51  306  METRO
 335  Army                    =  60.57    3   5   65.77( 334)    0   1  |    0   1  |   60.67  333 |   60.31  336 |   60.58  337 |   61.26  335  PATRIOT
 336  Norfolk State           =  60.46    0   7   75.92(  71)    0   0  |    0   1  |   60.37  335 |   60.38  335 |   60.96  333 |   60.21  342  MEAC
 337  Chicago State           =  60.34    3   6   75.73(  78)    0   1  |    0   2  |   60.48  334 |   59.77  343 |   60.81  335 |   63.71  303  NEC
 338  South Carolina Upstate  =  60.12    1   7   65.76( 335)    0   0  |    0   0  |   60.02  338 |   60.05  338 |   60.73  336 |   60.12  343  BIG SOUTH
 339  Loyola Maryland         =  60.04    1   5   70.85( 199)    0   1  |    0   1  |   59.94  340 |   60.05  337 |   60.48  338 |   60.53  339  PATRIOT
 340  VMI                     =  59.90    3   4   65.51( 340)    0   0  |    0   0  |   60.00  339 |   59.87  342 |   59.53  344 |   57.96  353  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 341  Bucknell                =  59.89    1   8   73.59( 127)    0   1  |    0   1  |   59.85  342 |   59.77  344 |   60.24  340 |   60.48  341  PATRIOT
 342  Stonehill               =  59.88    1   5   75.96(  68)    0   1  |    0   1  |   59.79  343 |   59.89  340 |   60.22  341 |   61.43  333  NEC
 343  Southern Indiana        =  59.87    0   7   70.74( 204)    0   1  |    0   1  |   59.90  341 |   59.88  341 |   59.71  343 |   56.79  357  OVC
 344  West Georgia            =  59.87    0   6   72.19( 162)    0   0  |    0   0  |   59.76  344 |   59.97  339 |   60.12  342 |   60.63  337  UAC
 345  North Carolina Central  =  59.67    0   6   74.00( 118)    0   0  |    0   1  |   59.73  345 |   59.73  345 |   59.30  345 |   56.47  359  MEAC
 346  Niagara                 =  58.81    2   6   68.88( 268)    0   1  |    0   2  |   58.75  347 |   58.78  346 |   59.14  346 |   59.42  347  METRO
 347  Texas Southern          =  58.78    0   7   79.34(  33)    0   0  |    0   2  |   58.76  346 |   58.77  347 |   58.86  347 |   59.68  345  SWAC
 348  Eastern Illinois        =  58.44    0   7   87.82(   2)    0   3  |    0   4  |   58.40  349 |   58.34  349 |   58.78  348 |   60.52  340  OVC
 349  Jackson State           =  58.40    2   5   81.81(  16)    0   1  |    0   3  |   58.47  348 |   58.42  348 |   58.03  350 |   61.42  334  SWAC
 350  UL Monroe               =  58.19    0   8   81.27(  19)    0   0  |    0   3  |   58.31  350 |   58.07  351 |   57.92  351 |   56.74  358  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 351  Maryland Eastern Shore  =  58.11    0   8   78.12(  47)    0   0  |    0   0  |   58.15  351 |   58.14  350 |   57.91  352 |   57.71  355  MEAC
 352  Holy Cross              =  58.06    1   7   67.37( 311)    0   0  |    0   0  |   57.93  352 |   58.03  352 |   58.67  349 |   58.84  350  PATRIOT
 353  Coppin State            =  57.77    0   7   81.57(  18)    0   0  |    0   0  |   57.82  353 |   57.87  353 |   57.35  355 |   53.70  363  MEAC
 354  South Carolina State    =  57.46    2   5   70.56( 209)    0   0  |    0   0  |   57.55  354 |   57.41  354 |   57.16  356 |   58.63  351  MEAC
 355  Western Illinois        =  57.35    1   7   67.59( 307)    0   0  |    0   1  |   57.41  355 |   57.20  356 |   57.36  354 |   54.17  362  OVC
 356  Delaware State          =  57.24    0   6   70.54( 210)    0   0  |    0   0  |   57.30  356 |   57.27  355 |   56.94  358 |   53.64  364  MEAC
 357  NJIT                    =  56.85    1   9   71.75( 170)    0   0  |    0   0  |   56.72  357 |   56.79  357 |   57.50  353 |   58.22  352  AM. EAST
 358  Canisius                =  56.54    3   5   67.74( 301)    0   0  |    0   0  |   56.32  358 |   56.75  358 |   57.11  357 |   60.61  338  METRO
 359  Gardner-Webb            =  56.15    1   6   74.50( 104)    0   2  |    0   2  |   56.14  359 |   56.16  360 |   56.15  360 |   54.95  361  BIG SOUTH
 360  Morgan State            =  55.93    2   5   62.88( 361)    0   0  |    0   0  |   55.82  360 |   56.25  359 |   55.79  362 |   57.79  354  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 29
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.34]                                               [  4.33]       [  4.35]       [  4.36]       [  3.14]
 361  Rider                   =  55.47    1   7   71.05( 192)    0   1  |    0   1  |   55.38  361 |   55.39  361 |   55.99  361 |   57.12  356  METRO
 362  Florida A&M             =  55.29    0   6   73.27( 135)    0   0  |    0   1  |   55.14  362 |   55.08  362 |   56.31  359 |   59.32  348  SWAC
 363  Mississippi Valley Stat =  54.10    0   6   85.57(   9)    0   0  |    0   1  |   54.17  363 |   54.20  363 |   53.59  363 |   50.69  365  SWAC
 364  Alcorn State            =  51.30    0   9   79.06(  36)    0   0  |    0   2  |   51.07  364 |   51.76  365 |   51.43  365 |   56.08  360  SWAC
 365  Arkansas-Pine Bluff     =  50.99    0   8   85.12(  10)    0   1  |    0   5  |   50.41  365 |   51.83  364 |   51.91  364 |   59.99  344  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         85.80     16   Vanderbilt
   2  BIG TEN                     85.30     18   Illinois
   3  BIG 12                      85.13     16   Houston
   4  BIG EAST                    83.79     11   St. John's
   5  ACC                         83.16     18   Duke
   6  PAC-12                      80.92      9   Gonzaga
   7  A10                         76.14     14   Saint Louis
   8  MOUNTAIN WEST               75.10     10   New Mexico
   9  WCC                         74.36     10   Saint Mary's
  10  AMERICAN                    73.47     13   South Florida
  11  MVC                         72.56     11   Murray State
  12  CUSA                        71.41     10   Sam Houston
  13  MAC                         70.67     12   Miami (OH)
  14  BIG WEST                    70.31     12   UC Santa Barbara
  15  IVY                         69.61      8   Yale
  16  CAA                         69.52     13   UNC Wilmington
  17  BIG SKY                     68.55     11   Montana State
  18  SOUTHLAND                   68.45     12   McNeese
  19  SUN BELT                    68.35     14   Marshall
  20  SOCON                       67.64     11   Furman
  21  SUMMIT                      67.37      8   St. Thomas
  22  HORIZON                     66.93     12   Wright State
  23  UAC                         66.68      9   Central Arkansas
  24  BIG SOUTH                   66.14      9   High Point
  25  ATLANTIC SUN                65.09      8   Florida Gulf Coast
  26  PATRIOT                     64.02     10   Colgate
  27  OVC                         63.70      9   UT Martin
  28  METRO                       63.27     13   Siena
  29  AM. EAST                    62.56      9   UMass Lowell
  30  NEC                         62.34      9   Long Island University
  31  MEAC                        59.64      8   Howard
  32  SWAC                        59.22     12   Bethune-Cookman
```
