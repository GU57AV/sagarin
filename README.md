# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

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
visitor rated 80 is favoured by 5 + 4.63 = 9.6 points. The chance of winning is about
NORMDIST(margin / 11.4): favoured by 9.6, the home team wins 80% of the time.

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
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
   1  Illinois                = 100.16    6   1   69.41( 252)    1   1  |    1   1  |  100.51    1 |   99.70    1 |   99.49    1 |   93.01    5  BIG TEN
   2  Houston                 =  95.57    6   0   78.71(  44)    2   0  |    2   0  |   95.65    2 |   95.65    2 |   95.06    2 |   94.80    2  BIG 12
   3  Duke                    =  94.74    5   2   75.78(  93)    1   2  |    1   2  |   94.91    3 |   94.37    3 |   94.71    3 |   93.32    4  ACC
   4  Arizona                 =  93.74    7   1   80.62(  29)    1   1  |    3   1  |   93.70    4 |   93.71    4 |   93.99    4 |   95.00    1  BIG 12
   5  Gonzaga                 =  92.18    5   1   78.14(  50)    0   0  |    2   1  |   92.28    5 |   92.00    7 |   92.12    5 |   90.01   11  PAC-12
   6  Vanderbilt              =  92.04    7   0   69.87( 236)    0   0  |    1   0  |   92.13    6 |   92.11    5 |   91.54    7 |   91.15    8  SEC
   7  Florida                 =  92.03    7   1   79.12(  39)    1   1  |    3   1  |   92.06    7 |   92.04    6 |   91.85    6 |   94.32    3  SEC
   8  UConn                   =  91.31    4   2   82.46(  17)    1   2  |    2   2  |   91.34    8 |   91.40    9 |   91.00    8 |   90.34   10  BIG EAST
   9  Utah State              =  91.18    7   0   67.45( 305)    0   0  |    1   0  |   91.33    9 |   91.00   11 |   90.86   10 |   87.77   21  PAC-12
  10  St. John's              =  91.09    6   1   70.39( 223)    0   0  |    0   1  |   91.16   10 |   91.02   10 |   90.93    9 |   89.02   17  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
  11  Michigan State          =  90.82    6   1   74.76( 107)    1   1  |    2   1  |   90.84   12 |   90.93   12 |   90.50   11 |   91.41    6  BIG TEN
  12  Kansas                  =  90.79    6   1   75.94(  86)    0   1  |    1   1  |   90.91   11 |   90.92   13 |   90.08   13 |   88.99   18  BIG 12
  13  Michigan                =  90.63    3   4   80.86(  25)    0   2  |    1   2  |   90.22   13 |   91.68    8 |   90.48   12 |   90.63    9  BIG TEN
  14  Nebraska                =  90.05    7   0   67.80( 296)    0   0  |    0   0  |   90.09   14 |   90.14   14 |   89.70   15 |   89.84   13  BIG TEN
  15  Texas Tech              =  89.80    6   1   69.15( 262)    1   0  |    1   1  |   89.86   16 |   89.82   15 |   89.48   17 |   88.70   19  BIG 12
  16  UCLA                    =  89.77    6   1   66.13( 324)    1   1  |    1   1  |   90.01   15 |   89.66   16 |   88.96   21 |   86.62   24  BIG TEN
  17  Iowa State              =  89.67    4   2   71.41( 191)    0   1  |    1   1  |   89.61   19 |   89.61   17 |   90.05   14 |   89.89   12  BIG 12
  18  Virginia                =  89.62    8   0   68.51( 278)    0   0  |    2   0  |   89.69   17 |   89.61   18 |   89.36   18 |   89.74   14  ACC
  19  Miami                   =  89.48    6   2   64.67( 345)    1   1  |    1   2  |   89.63   18 |   89.10   20 |   89.54   16 |   85.21   29  ACC
  20  Alabama                 =  89.40    6   1   73.27( 143)    0   0  |    1   1  |   89.43   20 |   89.41   19 |   89.29   19 |   89.21   16  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
  21  Tennessee               =  89.09    7   0   71.30( 192)    2   0  |    2   0  |   89.06   21 |   89.07   21 |   89.23   20 |   91.41    7  SEC
  22  Iowa                    =  88.44    4   2   72.01( 171)    0   0  |    0   0  |   88.46   22 |   88.43   22 |   88.40   22 |   85.05   31  BIG TEN
  23  BYU                     =  88.23    7   1   73.86( 124)    0   0  |    1   1  |   88.26   23 |   88.34   23 |   87.94   24 |   88.21   20  BIG 12
  24  Saint Mary's            =  88.17    6   1   75.28( 102)    1   0  |    2   0  |   88.23   24 |   88.13   25 |   87.99   23 |   86.27   26  WCC
  25  Texas                   =  88.11    7   0   61.63( 365)    0   0  |    1   0  |   88.22   25 |   88.18   24 |   87.51   26 |   86.74   23  SEC
  26  Baylor                  =  87.44    5   2   71.50( 188)    1   2  |    1   2  |   87.49   27 |   87.57   27 |   86.97   28 |   83.86   40  BIG 12
  27  Texas A&M               =  87.44    6   1   67.77( 297)    0   0  |    2   0  |   87.54   26 |   87.56   28 |   86.78   30 |   84.75   33  SEC
  28  Louisville              =  87.43    5   1   73.63( 130)    2   0  |    2   0  |   87.34   28 |   87.59   26 |   87.53   25 |   89.36   15  ACC
  29  Purdue                  =  86.97    4   4   72.75( 156)    0   1  |    0   1  |   86.91   30 |   86.91   29 |   87.34   27 |   84.53   36  BIG TEN
  30  Arkansas                =  86.69    4   3   70.95( 205)    0   2  |    0   3  |   86.62   32 |   86.72   31 |   86.94   29 |   85.80   27  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
  31  USC                     =  86.69    7   1   71.10( 200)    0   1  |    0   1  |   87.10   29 |   86.00   34 |   86.20   32 |   82.46   55  BIG TEN
  32  Ole Miss                =  86.60    6   1   70.67( 215)    1   1  |    1   1  |   86.67   31 |   86.73   30 |   86.01   33 |   83.19   47  SEC
  33  LSU                     =  86.38    8   0   68.22( 285)    1   0  |    1   0  |   86.51   34 |   86.54   32 |   85.53   34 |   85.64   28  SEC
  34  North Carolina          =  86.19    5   1   68.65( 273)    0   0  |    0   1  |   86.17   35 |   86.18   33 |   86.29   31 |   85.20   30  ACC
  35  Missouri                =  86.15    6   1   63.08( 358)    0   0  |    1   1  |   86.57   33 |   85.50   35 |   85.53   35 |   81.73   60  SEC
  36  Saint Louis             =  85.42    4   3   77.55(  60)    0   1  |    1   1  |   85.83   36 |   84.54   43 |   85.31   37 |   83.71   41  A10
  37  Indiana                 =  85.33    7   0   69.25( 257)    0   0  |    1   0  |   85.38   37 |   85.30   37 |   85.22   38 |   87.22   22  BIG TEN
  38  Ohio State              =  85.33    4   3   73.23( 145)    0   3  |    0   3  |   85.30   38 |   85.30   36 |   85.49   36 |   84.31   38  BIG TEN
  39  Auburn                  =  85.24    4   3   74.56( 112)    0   1  |    0   2  |   85.25   39 |   85.27   38 |   85.12   39 |   82.60   53  SEC
  40  NC State                =  85.08    6   1   68.05( 293)    0   0  |    0   1  |   85.09   40 |   85.09   39 |   85.03   41 |   84.73   34  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
  41  Cincinnati              =  85.05    6   1   70.49( 219)    0   0  |    1   1  |   85.09   41 |   85.08   40 |   84.83   42 |   84.53   37  BIG 12
  42  Georgia                 =  84.80    6   1   68.86( 267)    0   0  |    1   1  |   84.75   43 |   84.75   41 |   85.07   40 |   86.32   25  SEC
  43  Oklahoma State          =  84.71    5   2   71.44( 190)    0   0  |    0   2  |   85.06   42 |   84.19   46 |   84.21   43 |   80.32   71  BIG 12
  44  West Virginia           =  84.52    4   2   74.72( 111)    0   2  |    1   2  |   84.62   44 |   84.62   42 |   83.95   47 |   82.38   57  BIG 12
  45  TCU                     =  84.41    5   2   69.05( 263)    1   0  |    1   1  |   84.55   45 |   84.23   45 |   84.18   44 |   82.62   52  BIG 12
  46  Minnesota               =  84.32    7   0   69.50( 249)    0   0  |    2   0  |   84.43   46 |   84.38   44 |   83.72   48 |   83.13   48  BIG TEN
  47  Seton Hall              =  83.88    6   1   73.33( 142)    0   1  |    1   1  |   83.85   49 |   83.83   48 |   84.09   45 |   84.70   35  BIG EAST
  48  Florida State           =  83.82    6   1   64.28( 348)    0   1  |    0   1  |   83.87   48 |   83.87   47 |   83.50   49 |   81.36   63  ACC
  49  San Diego State         =  83.75    6   1   71.57( 183)    0   1  |    0   1  |   83.80   50 |   83.76   49 |   83.50   50 |   83.52   42  PAC-12
  50  Marquette               =  83.61    4   3   69.86( 237)    0   2  |    0   3  |   83.98   47 |   83.04   53 |   83.09   52 |   78.07   87  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
  51  Wisconsin               =  83.59    5   2   66.55( 314)    0   0  |    0   1  |   83.57   51 |   83.40   50 |   84.08   46 |   83.92   39  BIG TEN
  52  Pittsburgh              =  83.09    8   0   72.97( 153)    0   0  |    0   0  |   83.15   53 |   83.18   51 |   82.69   53 |   83.26   45  ACC
  53  Creighton               =  82.98    6   1   75.46(  97)    2   0  |    3   0  |   83.22   52 |   82.26   58 |   83.28   51 |   82.81   51  BIG EAST
  54  Virginia Tech           =  82.74    6   1   70.77( 211)    1   0  |    1   1  |   82.72   54 |   83.08   52 |   82.20   57 |   82.86   50  ACC
  55  Grand Canyon            =  82.62    6   0   65.79( 330)    0   0  |    1   0  |   82.68   55 |   82.58   54 |   82.42   56 |   83.00   49  MOUNTAIN WEST
  56  New Mexico              =  82.49    4   2   66.20( 321)    0   0  |    0   0  |   82.56   56 |   82.58   55 |   82.00   58 |   81.41   62  MOUNTAIN WEST
  57  Villanova               =  82.49    5   2   66.85( 312)    1   0  |    1   0  |   82.44   57 |   82.55   56 |   82.57   55 |   83.35   44  BIG EAST
  58  DePaul                  =  82.24    6   1   71.74( 178)    0   0  |    1   0  |   82.28   58 |   82.33   57 |   81.88   61 |   80.63   69  BIG EAST
  59  Kentucky                =  82.13    4   2   68.34( 282)    0   1  |    0   2  |   82.06   59 |   82.04   60 |   82.61   54 |   84.78   32  SEC
  60  SMU                     =  81.89    6   2   64.64( 347)    0   1  |    0   2  |   81.96   60 |   81.72   64 |   81.94   60 |   82.44   56  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
  61  VCU                     =  81.86    5   2   75.87(  87)    0   0  |    0   0  |   81.83   63 |   81.85   62 |   81.99   59 |   83.19   46  A10
  62  Xavier                  =  81.84    6   1   68.58( 276)    0   1  |    1   1  |   81.92   61 |   82.08   59 |   81.05   66 |   80.20   72  BIG EAST
  63  Nevada                  =  81.84    5   2   74.80( 105)    1   0  |    1   0  |   81.88   62 |   81.88   61 |   81.63   63 |   81.06   65  MOUNTAIN WEST
  64  South Florida           =  81.76    4   3   68.20( 287)    0   0  |    0   0  |   81.74   64 |   81.75   63 |   81.85   62 |   79.54   76  AMERICAN
  65  Notre Dame              =  81.58    7   1   70.71( 213)    0   1  |    1   1  |   81.65   65 |   81.65   65 |   81.15   65 |   81.76   59  ACC
  66  Wichita State           =  81.32    5   1   72.52( 162)    0   0  |    0   1  |   81.40   66 |   81.17   66 |   81.25   64 |   80.79   67  AMERICAN
  67  Providence              =  81.12    5   3   75.69(  94)    0   3  |    0   3  |   81.14   67 |   81.15   67 |   81.01   68 |   80.99   66  BIG EAST
  68  Wake Forest             =  81.00    6   1   66.43( 317)    0   1  |    0   1  |   81.00   69 |   81.00   68 |   81.03   67 |   81.56   61  ACC
  69  High Point              =  80.94    7   0   70.03( 229)    0   0  |    1   0  |   81.00   68 |   80.92   69 |   80.68   70 |   82.56   54  BIG SOUTH
  70  Santa Clara             =  80.86    6   2   73.46( 134)    0   0  |    0   0  |   80.85   70 |   80.87   70 |   80.90   69 |   83.42   43  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
  71  California              =  80.38    4   2   68.11( 292)    0   1  |    0   2  |   80.38   72 |   80.31   71 |   80.53   72 |   79.28   79  ACC
  72  Washington              =  80.16    4   2   71.72( 180)    0   1  |    0   1  |   80.10   73 |   80.11   72 |   80.54   71 |   81.90   58  BIG TEN
  73  George Washington       =  80.06    4   2   66.58( 313)    0   0  |    0   0  |   80.41   71 |   79.47   82 |   79.66   77 |   76.88   98  A10
  74  Arizona State           =  80.03    5   2   68.24( 284)    0   0  |    0   1  |   80.06   74 |   80.08   74 |   79.79   76 |   79.41   77  BIG 12
  75  Boise State             =  79.98    3   2   71.85( 176)    0   1  |    0   1  |   79.96   77 |   80.11   73 |   79.82   74 |   79.86   73  PAC-12
  76  Mississippi State       =  79.90    5   2   72.63( 159)    0   0  |    0   0  |   80.01   75 |   79.99   76 |   79.30   81 |   78.19   85  SEC
  77  Murray State            =  79.89    6   1   67.93( 294)    0   0  |    0   1  |   79.98   76 |   79.99   75 |   79.32   80 |   77.86   90  MVC
  78  Clemson                 =  79.74    4   4   69.51( 248)    0   0  |    0   1  |   79.65   80 |   79.70   79 |   80.18   73 |   79.56   75  ACC
  79  Butler                  =  79.72    4   3   69.36( 253)    0   1  |    0   1  |   79.73   78 |   79.79   77 |   79.50   78 |   77.91   89  BIG EAST
  80  Wyoming                 =  79.65    4   2   73.06( 150)    0   0  |    0   1  |   79.70   79 |   79.72   78 |   79.28   82 |   77.62   94  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
  81  Oregon                  =  79.55    3   3   73.69( 129)    0   2  |    0   2  |   79.60   81 |   79.63   80 |   79.17   84 |   76.90   97  BIG TEN
  82  Georgetown              =  79.52    6   1   65.69( 332)    0   1  |    0   1  |   79.48   82 |   79.63   81 |   79.49   79 |   80.66   68  BIG EAST
  83  Rutgers                 =  79.25    5   2   65.90( 329)    0   1  |    0   1  |   79.31   83 |   79.32   83 |   78.88   86 |   76.23  105  BIG TEN
  84  Oklahoma                =  79.06    5   2   64.18( 350)    0   0  |    1   0  |   78.86   88 |   79.09   84 |   79.82   75 |   81.26   64  SEC
  85  Syracuse                =  79.00    5   2   65.46( 334)    0   1  |    0   2  |   79.29   84 |   78.40   90 |   78.88   87 |   78.84   82  ACC
  86  Memphis                 =  78.94    5   1   80.81(  26)    1   1  |    2   1  |   79.09   85 |   78.83   87 |   78.47   89 |   80.48   70  AMERICAN
  87  Stanford                =  78.88    5   3   70.89( 207)    0   0  |    0   1  |   78.88   87 |   78.81   88 |   79.04   85 |   78.98   80  ACC
  88  UCF                     =  78.88    4   3   71.16( 197)    0   1  |    0   1  |   78.82   89 |   78.86   86 |   79.18   83 |   79.39   78  BIG 12
  89  Oregon State            =  78.85    8   0   65.98( 327)    0   0  |    0   0  |   78.99   86 |   78.92   85 |   78.16   94 |   77.68   92  PAC-12
  90  Illinois State          =  78.64    2   4   80.50(  30)    0   1  |    0   2  |   78.65   91 |   78.65   89 |   78.60   88 |   76.25  104  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
  91  Maryland                =  78.47    3   4   73.98( 123)    0   2  |    0   3  |   78.66   90 |   78.12   95 |   78.31   90 |   74.23  126  BIG TEN
  92  South Carolina          =  78.40    6   1   64.13( 352)    0   0  |    0   1  |   78.44   92 |   78.36   91 |   78.31   91 |   78.43   83  SEC
  93  Colorado                =  78.33    3   4   75.23( 103)    0   0  |    0   1  |   78.35   94 |   78.33   92 |   78.29   92 |   77.14   96  BIG 12
  94  Davidson                =  78.29    5   2   69.55( 247)    0   0  |    0   0  |   78.39   93 |   78.09   96 |   78.24   93 |   75.67  111  A10
  95  Wright State            =  78.16    5   2   72.69( 158)    0   0  |    0   0  |   78.29   95 |   78.28   93 |   77.35  101 |   75.86  108  HORIZON
  96  George Mason            =  78.03    6   1   62.53( 363)    0   0  |    0   0  |   78.03   96 |   78.03   98 |   78.03   95 |   76.72  100  A10
  97  Tulsa                   =  77.83    3   3   72.38( 165)    0   0  |    0   0  |   77.84   97 |   77.79  100 |   77.88   96 |   78.09   86  AMERICAN
  98  McNeese                 =  77.83    1   2   77.10(  68)    0   0  |    0   0  |   77.77   98 |   78.05   97 |   77.68   98 |   77.76   91  SOUTHLAND
  99  Miami (OH)              =  77.73    5   0   69.22( 260)    0   0  |    0   0  |   77.76   99 |   77.72  101 |   77.65   99 |   79.60   74  MAC
 100  Northwestern            =  77.66    4   3   69.89( 233)    0   0  |    0   0  |   77.42  100 |   78.13   94 |   77.84   97 |   78.35   84  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 101  Utah Valley             =  77.22    4   1   73.83( 126)    0   0  |    0   0  |   77.23  101 |   77.24  103 |   77.13  103 |   78.87   81  BIG WEST
 102  Akron                   =  77.18    3   3   70.15( 227)    0   0  |    0   0  |   77.18  102 |   77.06  104 |   77.39  100 |   76.00  107  MAC
 103  Colorado State          =  77.07    5   3   73.09( 149)    0   1  |    0   1  |   76.93  104 |   77.34  102 |   77.17  102 |   78.01   88  PAC-12
 104  Sam Houston             =  76.94    2   4   85.53(   7)    0   2  |    0   2  |   77.02  103 |   76.85  105 |   76.81  104 |   75.22  116  CUSA
 105  Seattle U               =  76.81    5   2   68.12( 291)    0   0  |    0   0  |   76.34  106 |   77.94   99 |   76.70  105 |   75.32  113  WCC
 106  St. Bonaventure         =  76.67    7   1   67.35( 310)    0   0  |    0   0  |   76.72  105 |   76.66  106 |   76.51  106 |   76.71  101  A10
 107  Kansas State            =  76.17    3   4   73.74( 128)    0   2  |    0   2  |   76.30  107 |   75.87  109 |   76.13  108 |   75.51  112  BIG 12
 108  Boston College          =  76.13    7   0   63.20( 356)    0   0  |    0   0  |   76.19  108 |   76.18  108 |   75.78  111 |   77.34   95  ACC
 109  UC Santa Barbara        =  76.10    4   0   68.19( 288)    0   0  |    0   0  |   76.17  109 |   76.19  107 |   75.62  113 |   75.84  110  BIG WEST
 110  St. Thomas              =  76.01    4   4   71.10( 199)    0   0  |    0   1  |   76.05  110 |   75.79  112 |   76.21  107 |   72.84  149  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 111  Rhode Island            =  75.83    6   1   63.61( 355)    0   0  |    0   0  |   75.93  111 |   75.79  111 |   75.49  114 |   75.27  114  A10
 112  Stephen F. Austin       =  75.79    4   1   70.65( 216)    0   0  |    0   0  |   75.76  112 |   75.77  113 |   75.97  110 |   77.67   93  SOUTHLAND
 113  Belmont                 =  75.79    3   3   71.54( 185)    0   0  |    0   0  |   75.72  114 |   75.82  110 |   76.05  109 |   76.85   99  MVC
 114  Montana State           =  75.66    2   4   81.54(  23)    0   2  |    0   2  |   75.69  115 |   75.70  114 |   75.45  115 |   73.60  139  BIG SKY
 115  Western Kentucky        =  75.66    3   2   74.31( 118)    0   0  |    0   0  |   75.73  113 |   75.62  115 |   75.38  116 |   73.55  140  CUSA
 116  Washington State        =  75.56    2   4   78.76(  43)    0   1  |    0   1  |   75.55  117 |   75.49  116 |   75.73  112 |   73.71  133  PAC-12
 117  Texas State             =  75.42    7   0   65.43( 336)    0   0  |    0   0  |   75.60  116 |   75.29  117 |   74.88  120 |   73.19  144  PAC-12
 118  Penn State              =  75.11    5   2   63.65( 354)    0   0  |    0   0  |   75.17  118 |   75.18  118 |   74.75  121 |   74.51  121  BIG TEN
 119  UNC Wilmington          =  74.95    4   1   68.82( 268)    0   0  |    0   0  |   74.95  119 |   74.96  119 |   74.94  119 |   74.98  117  CAA
 120  UNLV                    =  74.89    4   3   74.16( 121)    0   1  |    0   2  |   74.88  120 |   74.88  120 |   74.98  118 |   76.39  102  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 121  Charlotte               =  74.74    5   2   72.71( 157)    0   0  |    0   1  |   74.76  121 |   74.77  121 |   74.58  123 |   74.52  120  AMERICAN
 122  Dayton                  =  74.72    3   4   67.81( 295)    0   0  |    0   1  |   74.62  123 |   74.68  122 |   75.21  117 |   74.67  119  A10
 123  UC Irvine               =  74.64    1   3   73.14( 148)    0   0  |    0   0  |   74.65  122 |   74.62  123 |   74.63  122 |   72.80  152  BIG WEST
 124  Pacific                 =  74.37    4   2   67.47( 304)    0   0  |    0   0  |   74.38  124 |   74.40  124 |   74.30  125 |   74.68  118  WCC
 125  Richmond                =  74.11    4   3   72.43( 163)    0   0  |    0   0  |   74.21  125 |   74.05  126 |   73.79  130 |   73.65  136  A10
 126  Saint Joseph's          =  74.10    5   1   66.33( 318)    0   0  |    0   0  |   74.09  126 |   74.08  125 |   74.22  126 |   76.36  103  A10
 127  Yale                    =  74.06    4   4   75.01( 104)    0   0  |    0   1  |   74.00  127 |   74.01  127 |   74.39  124 |   76.12  106  IVY
 128  Furman                  =  73.82    5   1   69.01( 264)    0   0  |    0   0  |   73.86  129 |   73.87  128 |   73.55  131 |   73.65  135  SOCON
 129  Columbia                =  73.81    5   1   65.63( 333)    0   0  |    0   0  |   73.95  128 |   73.37  133 |   74.01  127 |   73.15  146  IVY
 130  Florida Atlantic        =  73.61    4   1   67.76( 299)    0   0  |    0   0  |   73.57  131 |   73.58  129 |   73.82  129 |   75.86  109  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 131  Cal State Fullerton     =  73.57    2   2   82.49(  16)    0   1  |    0   2  |   73.59  130 |   73.56  130 |   73.51  133 |   72.69  154  BIG WEST
 132  Hofstra                 =  73.56    1   3   75.43(  98)    0   0  |    0   0  |   73.49  132 |   73.50  131 |   73.95  128 |   74.29  123  CAA
 133  UIC                     =  73.39    3   3   68.31( 283)    0   1  |    0   1  |   73.40  133 |   73.33  134 |   73.44  134 |   74.00  130  MVC
 134  North Texas             =  73.37    2   2   73.00( 151)    0   0  |    0   0  |   73.36  134 |   73.42  132 |   73.29  136 |   73.84  132  AMERICAN
 135  UAB                     =  73.22    4   3   70.16( 226)    0   0  |    0   0  |   73.18  135 |   73.13  137 |   73.53  132 |   74.13  128  AMERICAN
 136  Toledo                  =  73.20    3   3   74.44( 114)    0   1  |    0   1  |   73.17  137 |   73.28  135 |   73.22  138 |   73.67  134  MAC
 137  Southern Illinois       =  73.20    2   4   69.78( 238)    0   0  |    0   0  |   73.17  136 |   73.15  136 |   73.41  135 |   71.05  175  MVC
 138  Duquesne                =  73.10    4   2   70.53( 218)    0   0  |    0   0  |   73.08  138 |   73.09  139 |   73.20  140 |   75.23  115  A10
 139  Utah                    =  73.05    3   3   68.52( 277)    0   0  |    0   1  |   73.00  139 |   73.03  140 |   73.26  137 |   73.93  131  BIG 12
 140  Liberty                 =  72.95    3   3   72.09( 169)    0   0  |    0   0  |   72.94  141 |   72.91  142 |   73.06  142 |   73.65  137  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 141  Arkansas State          =  72.93    5   2   68.39( 281)    0   1  |    0   1  |   72.81  145 |   73.10  138 |   73.13  141 |   74.02  129  SUN BELT
 142  UT Rio Grande Valley    =  72.92    2   2   70.86( 208)    0   0  |    0   0  |   72.88  143 |   72.86  143 |   73.20  139 |   73.17  145  SOUTHLAND
 143  App State               =  72.91    4   3   76.02(  85)    0   0  |    0   1  |   72.95  140 |   72.95  141 |   72.66  148 |   73.14  147  SUN BELT
 144  James Madison           =  72.83    4   2   71.28( 194)    0   0  |    0   0  |   72.89  142 |   72.77  146 |   72.69  147 |   71.72  164  SUN BELT
 145  Central Arkansas        =  72.82    3   3   77.82(  57)    0   0  |    0   3  |   72.87  144 |   72.82  144 |   72.65  149 |   72.69  155  UAC
 146  Pennsylvania            =  72.67    3   3   73.38( 138)    0   1  |    0   1  |   72.65  147 |   72.66  149 |   72.83  144 |   72.81  150  IVY
 147  Loyola Marymount        =  72.67    4   3   67.14( 311)    0   0  |    0   0  |   72.60  149 |   72.69  148 |   72.91  143 |   71.72  165  WCC
 148  Fordham                 =  72.66    5   2   66.47( 315)    0   1  |    0   1  |   72.61  148 |   72.81  145 |   72.59  150 |   73.44  141  A10
 149  San Francisco           =  72.65    4   3   68.18( 289)    0   0  |    0   0  |   72.60  150 |   72.71  147 |   72.74  145 |   73.63  138  WCC
 150  Kennesaw State          =  72.64    3   3   68.70( 271)    0   1  |    0   1  |   72.70  146 |   72.46  151 |   72.70  146 |   72.06  161  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 151  William & Mary          =  72.52    4   2   70.81( 209)    0   1  |    0   1  |   72.48  151 |   72.63  150 |   72.50  151 |   74.23  125  CAA
 152  Valparaiso              =  72.39    3   2   71.51( 187)    0   0  |    1   0  |   72.48  152 |   72.30  154 |   72.19  157 |   73.37  142  MVC
 153  East Tennessee State    =  72.37    2   3   75.87(  88)    0   0  |    0   1  |   72.40  153 |   72.40  152 |   72.20  156 |   71.92  163  SOCON
 154  Charleston              =  72.37    3   2   70.60( 217)    0   0  |    0   0  |   72.39  154 |   72.39  153 |   72.25  155 |   72.08  160  CAA
 155  Portland State          =  72.22    2   4   78.77(  42)    0   1  |    0   1  |   72.19  157 |   72.27  156 |   72.27  153 |   72.42  159  BIG SKY
 156  Marshall                =  72.21    3   4   71.99( 172)    0   0  |    0   2  |   72.28  156 |   72.28  155 |   71.81  164 |   70.16  199  SUN BELT
 157  Lamar                   =  72.14    2   2   69.65( 245)    0   0  |    0   0  |   72.31  155 |   71.76  162 |   72.13  159 |   69.06  221  SOUTHLAND
 158  Hawai'i                 =  72.08    3   2   67.66( 301)    0   0  |    0   0  |   71.99  160 |   72.10  158 |   72.42  152 |   74.30  122  MOUNTAIN WEST
 159  UT Arlington            =  72.05    4   2   69.71( 241)    0   0  |    0   0  |   72.05  158 |   72.06  159 |   72.02  160 |   72.81  151  UAC
 160  Northern Iowa           =  71.95    2   5   74.16( 122)    0   1  |    0   1  |   71.80  163 |   72.12  157 |   72.27  154 |   74.21  127  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 161  San Diego               =  71.91    5   1   68.17( 290)    0   0  |    0   0  |   72.00  159 |   71.76  163 |   71.82  163 |   72.44  158  WCC
 162  Towson                  =  71.86    3   4   68.67( 272)    0   0  |    0   0  |   71.83  162 |   71.95  160 |   71.78  165 |   70.40  193  CAA
 163  UT Martin               =  71.81    3   3   73.44( 137)    0   0  |    0   0  |   71.90  161 |   71.73  165 |   71.56  168 |   69.81  208  OVC
 164  Fresno State            =  71.80    3   2   66.20( 322)    0   0  |    0   0  |   71.74  165 |   71.74  164 |   72.17  158 |   73.25  143  PAC-12
 165  UTEP                    =  71.78    6   1   65.02( 339)    0   0  |    0   0  |   71.75  164 |   71.80  161 |   71.86  162 |   70.98  178  MOUNTAIN WEST
 166  Georgia Tech            =  71.63    5   2   62.95( 360)    0   0  |    0   1  |   71.64  166 |   71.63  166 |   71.58  167 |   72.88  148  ACC
 167  Bradley                 =  71.58    2   4   72.13( 167)    0   0  |    0   0  |   71.51  167 |   71.51  167 |   72.02  161 |   71.92  162  MVC
 168  Cornell                 =  71.27    3   3   69.22( 259)    0   0  |    0   0  |   71.25  168 |   71.12  170 |   71.65  166 |   71.02  176  IVY
 169  Campbell                =  71.18    3   4   76.81(  72)    0   0  |    0   1  |   71.15  170 |   71.15  169 |   71.42  169 |   71.34  171  CAA
 170  South Dakota State      =  71.07    3   2   69.76( 239)    0   0  |    0   0  |   71.17  169 |   71.07  171 |   70.65  181 |   71.12  174  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 171  Middle Tennessee        =  71.05    5   2   70.35( 225)    0   1  |    0   1  |   70.99  171 |   71.00  172 |   71.39  170 |   74.26  124  CUSA
 172  Bowling Green           =  71.03    4   2   62.04( 364)    0   0  |    0   0  |   70.89  173 |   71.39  168 |   70.95  173 |   71.40  169  MAC
 173  Massachusetts           =  70.89    3   2   64.88( 342)    0   0  |    0   0  |   70.91  172 |   70.91  174 |   70.78  176 |   70.00  203  MAC
 174  Temple                  =  70.88    3   4   70.41( 221)    0   0  |    0   0  |   70.76  174 |   70.99  173 |   71.19  172 |   71.33  172  AMERICAN
 175  North Dakota State      =  70.70    1   5   76.05(  84)    0   1  |    0   1  |   70.59  179 |   70.62  178 |   71.35  171 |   70.89  181  SUMMIT
 176  Cal State Northridge    =  70.70    1   4   74.79( 106)    0   0  |    0   0  |   70.69  177 |   70.59  179 |   70.94  174 |   69.09  220  BIG WEST
 177  Howard                  =  70.69    3   3   71.72( 179)    0   0  |    0   0  |   70.67  178 |   70.69  175 |   70.75  178 |   70.96  179  MEAC
 178  Austin Peay             =  70.68    0   3   77.18(  67)    0   0  |    0   0  |   70.70  176 |   70.66  176 |   70.68  180 |   69.17  219  UAC
 179  Drake                   =  70.62    3   2   64.65( 346)    0   0  |    0   0  |   70.58  180 |   70.62  177 |   70.77  177 |   70.44  192  MVC
 180  Idaho                   =  70.59    1   3   73.34( 139)    0   0  |    0   0  |   70.54  181 |   70.57  180 |   70.82  175 |   71.01  177  BIG SKY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 181  Western Michigan        =  70.57    4   1   68.96( 266)    0   0  |    0   0  |   70.71  175 |   70.50  182 |   70.06  192 |   69.49  211  MAC
 182  Rice                    =  70.53    5   2   72.11( 168)    0   0  |    0   0  |   70.53  182 |   70.48  184 |   70.58  183 |   72.70  153  AMERICAN
 183  Florida International   =  70.48    4   2   66.21( 320)    0   0  |    0   0  |   70.48  185 |   70.50  181 |   70.46  185 |   71.25  173  CUSA
 184  Eastern Washington      =  70.44    1   5   80.95(  24)    0   0  |    0   0  |   70.43  186 |   70.43  185 |   70.49  184 |   70.53  189  BIG SKY
 185  Old Dominion            =  70.43    5   1   66.15( 323)    0   1  |    0   1  |   70.52  183 |   70.49  183 |   69.95  195 |   70.78  184  SUN BELT
 186  Louisiana Tech          =  70.40    4   2   66.10( 325)    0   0  |    0   1  |   70.35  187 |   70.42  186 |   70.59  182 |   71.35  170  SUN BELT
 187  Troy                    =  70.35    3   4   72.87( 155)    0   0  |    0   2  |   70.30  188 |   70.28  188 |   70.69  179 |   71.45  167  SUN BELT
 188  Loyola Chicago          =  70.34    4   3   69.18( 261)    0   0  |    0   0  |   70.49  184 |   70.18  190 |   70.00  194 |   69.18  217  A10
 189  Siena                   =  70.24    5   2   68.77( 270)    0   1  |    0   1  |   70.21  190 |   70.30  187 |   70.23  188 |   72.63  156  METRO
 190  Missouri State          =  70.23    2   0   64.20( 349)    0   0  |    0   0  |   70.22  189 |   70.22  189 |   70.26  186 |   71.70  166  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 191  Texas A&M-Corpus Christ =  70.18    1   5   77.97(  54)    0   0  |    0   1  |   70.18  191 |   70.14  191 |   70.26  187 |   69.19  216  SOUTHLAND
 192  UC San Diego            =  70.02    2   3   71.79( 177)    0   1  |    0   1  |   69.97  193 |   70.05  193 |   70.18  191 |   72.50  157  BIG WEST
 193  Monmouth                =  69.98    1   5   82.01(  21)    0   1  |    0   2  |   69.99  192 |   69.98  194 |   69.91  196 |   70.19  198  CAA
 194  Mercer                  =  69.96    2   5   77.52(  61)    0   0  |    0   1  |   69.95  194 |   69.96  195 |   70.01  193 |   69.87  205  SOCON
 195  Kent State              =  69.88    2   3   72.62( 160)    0   0  |    0   0  |   69.72  197 |   70.08  192 |   70.22  189 |   70.90  180  MAC
 196  UC Davis                =  69.87    4   2   62.92( 361)    0   0  |    0   0  |   69.81  195 |   69.84  196 |   70.21  190 |   70.30  194  MOUNTAIN WEST
 197  San José State          =  69.75    4   3   66.25( 319)    0   0  |    0   0  |   69.79  196 |   69.67  198 |   69.75  197 |   69.83  207  MOUNTAIN WEST
 198  Ohio                    =  69.63    4   2   69.28( 256)    0   0  |    0   1  |   69.67  198 |   69.70  197 |   69.36  200 |   70.73  185  MAC
 199  Tennessee Tech          =  69.43    4   2   71.28( 195)    0   0  |    0   1  |   69.60  199 |   69.17  204 |   69.20  204 |   66.97  251  SOCON
 200  Princeton               =  69.34    4   2   71.06( 201)    0   0  |    0   0  |   69.35  200 |   69.35  201 |   69.27  202 |   70.51  190  IVY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 201  Jacksonville State      =  69.31    3   4   73.26( 144)    0   1  |    0   1  |   69.27  201 |   69.31  202 |   69.47  199 |   70.25  196  CUSA
 202  Tennessee State         =  69.23    0   3   86.65(   3)    0   1  |    0   1  |   69.18  202 |   69.19  203 |   69.49  198 |   69.26  214  OVC
 203  Samford                 =  69.16    3   2   70.94( 206)    0   0  |    0   0  |   69.13  203 |   69.13  205 |   69.32  201 |   70.56  188  SOCON
 204  South Alabama           =  69.07    4   4   69.92( 232)    0   0  |    0   0  |   68.89  209 |   69.46  199 |   69.08  206 |   70.10  200  SUN BELT
 205  Harvard                 =  69.05    1   5   70.99( 204)    0   0  |    0   0  |   69.04  207 |   68.98  207 |   69.27  203 |   68.15  236  IVY
 206  Boston University       =  69.04    5   2   69.67( 243)    0   0  |    0   0  |   69.05  204 |   69.06  206 |   68.93  210 |   70.06  201  PATRIOT
 207  Eastern Michigan        =  68.96    4   2   70.07( 228)    0   0  |    0   0  |   69.04  206 |   68.81  214 |   68.94  209 |   70.27  195  MAC
 208  Montana                 =  68.96    1   3   78.10(  51)    0   0  |    0   0  |   68.75  216 |   69.44  200 |   68.98  208 |   70.03  202  BIG SKY
 209  Elon                    =  68.91    3   4   72.41( 164)    0   0  |    0   0  |   69.04  205 |   68.80  217 |   68.59  219 |   68.24  234  CAA
 210  Denver                  =  68.88    0   5   80.25(  31)    0   1  |    0   1  |   68.92  208 |   68.89  208 |   68.74  215 |   66.03  269  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 211  American University     =  68.86    3   2   75.38( 100)    0   0  |    0   1  |   68.88  210 |   68.89  209 |   68.72  217 |   69.85  206  PATRIOT
 212  Cal Poly                =  68.85    2   3   80.72(  27)    0   1  |    0   1  |   68.86  211 |   68.86  211 |   68.79  212 |   70.45  191  BIG WEST
 213  Stony Brook             =  68.83    2   2   70.49( 220)    0   0  |    0   0  |   68.81  214 |   68.86  212 |   68.90  211 |   68.67  227  CAA
 214  Vermont                 =  68.83    2   4   69.23( 258)    0   0  |    0   0  |   68.83  212 |   68.86  210 |   68.73  216 |   66.54  259  AM. EAST
 215  Buffalo                 =  68.82    1   3   76.80(  73)    0   0  |    0   0  |   68.76  215 |   68.80  216 |   69.13  205 |   68.68  226  MAC
 216  Green Bay               =  68.79    2   4   78.08(  52)    0   0  |    0   2  |   68.82  213 |   68.80  215 |   68.61  218 |   68.91  224  HORIZON
 217  Portland                =  68.77    2   4   71.91( 175)    0   0  |    0   0  |   68.75  217 |   68.83  213 |   68.78  213 |   69.38  212  WCC
 218  Pepperdine              =  68.69    2   3   69.89( 234)    0   0  |    0   0  |   68.74  218 |   68.72  218 |   68.41  222 |   66.67  256  WCC
 219  Utah Tech               =  68.63    0   5   84.55(  13)    0   1  |    0   1  |   68.53  220 |   68.62  219 |   69.04  207 |   67.94  238  BIG SKY
 220  Florida Gulf Coast      =  68.51    1   5   76.36(  78)    0   0  |    0   1  |   68.56  219 |   68.57  220 |   68.20  226 |   66.06  268  ATLANTIC SUN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 221  New Mexico State        =  68.49    0   6   75.81(  90)    0   1  |    0   2  |   68.45  221 |   68.44  221 |   68.77  214 |   67.10  248  CUSA
 222  Lipscomb                =  68.41    3   5   76.32(  79)    0   1  |    0   3  |   68.42  222 |   68.42  222 |   68.36  223 |   69.59  210  ATLANTIC SUN
 223  Southern Miss           =  68.37    4   3   71.03( 202)    0   1  |    0   1  |   68.35  223 |   68.32  224 |   68.57  220 |   70.64  186  SUN BELT
 224  Drexel                  =  68.31    3   3   70.79( 210)    0   1  |    0   1  |   68.29  224 |   68.28  225 |   68.43  221 |   69.71  209  CAA
 225  Purdue Fort Wayne       =  68.08    3   2   70.71( 212)    0   0  |    0   0  |   67.99  226 |   68.27  226 |   68.09  227 |   69.20  215  HORIZON
 226  Radford                 =  67.99    1   4   79.14(  38)    0   1  |    0   1  |   68.00  225 |   68.00  227 |   67.93  232 |   66.99  250  BIG SOUTH
 227  Queens University       =  67.98    3   4   78.70(  46)    0   1  |    0   3  |   67.81  231 |   68.38  223 |   67.98  231 |   71.43  168  ATLANTIC SUN
 228  Merrimack               =  67.94    1   4   69.75( 240)    0   1  |    0   1  |   67.88  227 |   67.87  228 |   68.34  224 |   67.51  243  METRO
 229  Colgate                 =  67.80    0   4   80.71(  28)    0   1  |    0   1  |   67.81  230 |   67.79  232 |   67.78  233 |   66.19  265  PATRIOT
 230  Western Carolina        =  67.79    1   4   79.30(  37)    0   0  |    0   1  |   67.82  229 |   67.83  230 |   67.58  237 |   67.63  241  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 231  Chattanooga             =  67.75    3   3   72.02( 170)    0   0  |    0   1  |   67.85  228 |   67.85  229 |   67.14  247 |   66.14  266  SOCON
 232  Indiana State           =  67.75    2   4   69.46( 250)    0   0  |    0   0  |   67.69  233 |   67.71  234 |   68.06  229 |   68.32  233  MVC
 233  Marist                  =  67.74    3   3   64.16( 351)    0   0  |    0   0  |   67.71  232 |   67.62  235 |   68.05  230 |   68.05  237  METRO
 234  Oakland                 =  67.71    1   7   85.69(   6)    0   2  |    0   3  |   67.57  237 |   67.83  231 |   68.07  228 |   70.84  182  HORIZON
 235  Robert Morris           =  67.67    1   5   78.89(  40)    0   0  |    0   1  |   67.56  238 |   67.59  236 |   68.31  225 |   69.93  204  HORIZON
 236  Milwaukee               =  67.63    1   5   84.76(  12)    0   1  |    0   3  |   67.58  236 |   67.78  233 |   67.58  238 |   67.15  246  HORIZON
 237  Houston Christian       =  67.54    3   1   63.17( 357)    0   0  |    0   0  |   67.59  235 |   67.46  238 |   67.47  241 |   66.55  258  SOUTHLAND
 238  Bethune-Cookman         =  67.53    0   6   85.20(   9)    0   1  |    0   2  |   67.60  234 |   67.52  237 |   67.23  245 |   64.53  291  SWAC
 239  Tulane                  =  67.49    2   5   69.44( 251)    0   0  |    0   0  |   67.49  240 |   67.46  239 |   67.53  239 |   66.53  261  AMERICAN
 240  Bellarmine              =  67.41    3   5   77.41(  64)    0   1  |    0   2  |   67.37  241 |   67.38  240 |   67.62  235 |   67.60  242  ATLANTIC SUN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 241  Northern Illinois       =  67.35    4   3   75.80(  92)    0   0  |    0   1  |   67.55  239 |   67.07  248 |   67.02  250 |   66.85  253  HORIZON
 242  La Salle                =  67.30    2   4   70.38( 224)    0   1  |    0   1  |   67.25  243 |   67.28  241 |   67.50  240 |   67.49  244  A10
 243  UC Riverside            =  67.25    2   3   71.92( 174)    0   0  |    0   0  |   67.28  242 |   67.26  242 |   67.08  249 |   67.13  247  BIG WEST
 244  East Carolina           =  67.24    3   4   65.45( 335)    0   0  |    0   0  |   67.25  244 |   67.25  243 |   67.22  246 |   66.11  267  AMERICAN
 245  Idaho State             =  67.17    1   5   79.95(  33)    0   1  |    0   1  |   67.09  248 |   67.17  246 |   67.47  242 |   66.95  252  BIG SKY
 246  Georgia Southern        =  67.16    3   5   69.93( 231)    0   0  |    0   0  |   67.13  246 |   67.20  244 |   67.25  244 |   67.39  245  SUN BELT
 247  Youngstown State        =  67.10    3   4   74.75( 109)    0   0  |    0   2  |   67.16  245 |   67.03  250 |   66.93  254 |   70.24  197  HORIZON
 248  Central Michigan        =  67.09    3   3   74.76( 108)    0   0  |    0   0  |   67.11  247 |   67.18  245 |   66.86  256 |   68.48  229  MAC
 249  Abilene Christian       =  67.04    2   3   74.38( 115)    0   0  |    0   0  |   67.00  249 |   66.95  252 |   67.40  243 |   68.40  232  UAC
 250  Northern Colorado       =  67.04    1   4   73.80( 127)    0   1  |    0   1  |   66.88  251 |   67.05  249 |   67.67  234 |   70.61  187  BIG SKY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 251  Georgia State           =  66.95    2   5   69.87( 235)    0   0  |    0   0  |   66.98  250 |   67.02  251 |   66.72  260 |   63.24  310  SUN BELT
 252  Tarleton State          =  66.92    2   3   73.33( 140)    0   0  |    0   1  |   66.87  252 |   66.93  253 |   67.10  248 |   68.97  222  UAC
 253  Quinnipiac              =  66.74    2   4   67.41( 306)    0   1  |    0   1  |   66.69  255 |   66.76  255 |   66.92  255 |   66.58  257  METRO
 254  Delaware                =  66.74    2   3   77.44(  63)    0   1  |    0   1  |   66.79  253 |   66.74  256 |   66.53  262 |   67.05  249  CUSA
 255  Charleston Southern     =  66.74    1   5   74.35( 117)    0   0  |    0   0  |   66.71  254 |   66.73  257 |   66.83  258 |   65.75  274  BIG SOUTH
 256  Wofford                 =  66.65    3   3   74.51( 113)    0   1  |    0   2  |   66.58  257 |   66.66  258 |   66.98  252 |   69.28  213  SOCON
 257  Long Island University  =  66.61    1   7   74.27( 119)    0   0  |    0   1  |   66.56  258 |   66.58  259 |   66.85  257 |   65.96  271  NEC
 258  Oral Roberts            =  66.61    2   3   77.98(  53)    0   0  |    0   0  |   66.60  256 |   66.57  260 |   66.71  261 |   66.83  254  SUMMIT
 259  California Baptist      =  66.54    2   5   64.96( 341)    0   0  |    0   0  |   66.02  269 |   67.16  247 |   67.58  236 |   69.18  218  BIG WEST
 260  Long Beach State        =  66.49    2   5   75.80(  91)    0   1  |    0   1  |   66.52  259 |   66.52  261 |   66.36  264 |   67.77  240  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 261  Winthrop                =  66.46    0   7   68.61( 274)    0   1  |    0   1  |   66.38  260 |   66.36  262 |   66.96  253 |   65.19  283  BIG SOUTH
 262  LSU New Orleans         =  66.31    1   3   77.46(  62)    0   1  |    0   2  |   66.23  263 |   66.23  264 |   66.80  259 |   68.93  223  SOUTHLAND
 263  Navy                    =  66.29    3   3   67.58( 302)    0   0  |    0   0  |   65.90  273 |   66.82  254 |   67.02  251 |   70.80  183  PATRIOT
 264  Sacramento State        =  66.26    0   3   78.79(  41)    0   0  |    0   0  |   66.26  262 |   66.27  263 |   66.28  265 |   65.29  278  BIG WEST
 265  Nicholls                =  66.23    1   5   73.54( 131)    0   0  |    0   1  |   66.20  265 |   66.20  265 |   66.40  263 |   66.26  263  SOUTHLAND
 266  Eastern Kentucky        =  66.20    1   3   74.23( 120)    0   0  |    0   0  |   66.30  261 |   65.99  270 |   66.15  266 |   64.97  287  UAC
 267  Evansville              =  66.17    2   4   73.18( 146)    0   0  |    0   1  |   66.21  264 |   66.11  266 |   66.13  267 |   65.17  284  MVC
 268  Northern Arizona        =  66.03    0   5   84.90(  11)    0   1  |    0   1  |   66.06  267 |   66.06  268 |   65.84  273 |   63.12  314  BIG SKY
 269  Southeast Missouri Stat =  66.03    1   4   73.46( 135)    0   0  |    0   0  |   66.03  268 |   66.02  269 |   66.04  269 |   66.53  260  OVC
 270  UMass Lowell            =  66.03    3   2   71.15( 198)    0   0  |    0   1  |   66.09  266 |   66.08  267 |   65.64  275 |   65.42  277  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 271  Iona                    =  65.94    3   5   67.57( 303)    0   1  |    0   1  |   65.92  272 |   65.98  272 |   65.93  271 |   65.85  273  METRO
 272  Cal State Bakersfield   =  65.86    3   2   70.40( 222)    0   0  |    0   0  |   65.93  271 |   65.91  274 |   65.48  279 |   64.83  289  BIG WEST
 273  Northeastern            =  65.81    2   5   76.47(  76)    0   1  |    0   1  |   65.84  274 |   65.84  275 |   65.60  276 |   66.24  264  CAA
 274  Coastal Carolina        =  65.71    1   5   77.97(  55)    0   2  |    0   2  |   65.51  276 |   65.98  271 |   66.08  268 |   65.66  275  SUN BELT
 275  Lehigh                  =  65.70    3   3   65.35( 337)    0   0  |    0   1  |   66.00  270 |   64.92  286 |   65.86  272 |   65.24  281  PATRIOT
 276  Hampton                 =  65.70    0   4   76.64(  75)    0   0  |    0   0  |   65.69  275 |   65.68  276 |   65.77  274 |   64.50  292  CAA
 277  South Dakota            =  65.55    2   5   67.38( 307)    0   1  |    0   1  |   65.43  277 |   65.60  277 |   65.95  270 |   63.96  300  SUMMIT
 278  Longwood                =  65.37    2   4   71.71( 181)    0   0  |    0   0  |   65.38  278 |   65.37  278 |   65.30  281 |   65.94  272  BIG SOUTH
 279  North Carolina A&T      =  65.28    2   2   65.72( 331)    0   0  |    0   0  |   65.29  279 |   65.29  279 |   65.24  282 |   65.28  280  CAA
 280  Northern Kentucky       =  65.16    2   5   71.67( 182)    0   0  |    0   2  |   64.80  287 |   65.95  273 |   65.23  283 |   68.42  231  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 281  North Dakota            =  65.15    3   4   69.32( 254)    0   0  |    0   1  |   65.07  282 |   65.20  280 |   65.36  280 |   66.46  262  SUMMIT
 282  Dartmouth               =  65.13    2   3   64.97( 340)    0   0  |    0   0  |   65.12  281 |   65.19  281 |   65.09  286 |   65.12  285  IVY
 283  IU Indianapolis         =  65.13    3   3   66.47( 316)    0   0  |    0   0  |   65.15  280 |   65.15  282 |   65.02  288 |   64.20  297  HORIZON
 284  UMBC                    =  65.02    2   5   76.39(  77)    0   1  |    0   2  |   64.94  285 |   64.95  284 |   65.51  277 |   68.42  230  AM. EAST
 285  Presbyterian            =  64.99    1   4   77.74(  59)    0   0  |    0   2  |   64.99  283 |   64.94  285 |   65.09  285 |   66.03  270  BIG SOUTH
 286  Weber State             =  64.93    1   5   75.66(  95)    0   1  |    0   1  |   64.77  289 |   64.97  283 |   65.50  278 |   68.22  235  BIG SKY
 287  Ball State              =  64.90    0   4   77.81(  58)    0   0  |    0   1  |   64.87  286 |   64.86  287 |   65.06  287 |   63.43  307  MAC
 288  East Texas A&M          =  64.89    3   3   77.27(  65)    0   0  |    0   0  |   64.98  284 |   64.85  288 |   64.56  294 |   68.70  225  SOUTHLAND
 289  Northwestern State      =  64.81    1   5   75.85(  89)    0   0  |    0   1  |   64.78  288 |   64.79  289 |   64.98  289 |   64.24  296  SOUTHLAND
 290  SIU Edwardsville        =  64.68    0   5   77.95(  56)    0   1  |    0   2  |   64.70  290 |   64.57  292 |   64.83  291 |   63.86  301  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 291  Fairfield               =  64.60    3   2   67.75( 300)    0   0  |    0   0  |   64.44  292 |   64.69  290 |   65.10  284 |   67.83  239  METRO
 292  UNC Asheville           =  64.59    1   6   72.55( 161)    0   0  |    0   1  |   64.52  291 |   64.57  291 |   64.88  290 |   64.91  288  BIG SOUTH
 293  Southern Utah           =  64.43    0   6   79.78(  35)    0   1  |    0   1  |   64.39  293 |   64.40  293 |   64.65  292 |   64.09  299  BIG SKY
 294  Brown                   =  64.34    2   5   65.24( 338)    0   0  |    0   0  |   64.32  294 |   64.29  296 |   64.56  293 |   62.67  318  IVY
 295  Omaha                   =  64.08    1   5   75.41(  99)    0   2  |    0   2  |   63.90  296 |   64.33  294 |   64.39  295 |   65.20  282  SUMMIT
 296  Prairie View A&M        =  63.92    0   5   85.44(   8)    0   1  |    0   2  |   63.94  295 |   63.92  297 |   63.86  298 |   62.30  321  SWAC
 297  Lindenwood              =  63.92    0   6   76.86(  71)    0   1  |    0   2  |   63.84  297 |   63.87  298 |   64.32  296 |   63.03  315  OVC
 298  UNC Greensboro          =  63.77    2   4   70.71( 214)    0   0  |    0   0  |   63.79  298 |   63.77  299 |   63.65  302 |   63.57  304  SOCON
 299  Grambling               =  63.73    2   3   75.56(  96)    0   1  |    0   1  |   63.74  299 |   63.70  301 |   63.74  300 |   65.51  276  SWAC
 300  Central Connecticut     =  63.67    3   2   71.52( 186)    0   0  |    0   0  |   63.38  302 |   64.33  295 |   63.70  301 |   66.76  255  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 301  SE Louisiana            =  63.60    3   4   78.53(  47)    0   0  |    0   3  |   63.48  300 |   63.73  300 |   63.84  299 |   68.52  228  SOUTHLAND
 302  Incarnate Word          =  63.49    0   6   76.21(  80)    0   0  |    0   1  |   63.37  303 |   63.36  303 |   64.24  297 |   63.86  302  SOUTHLAND
 303  Lafayette               =  63.46    1   4   78.50(  48)    0   0  |    0   0  |   63.46  301 |   63.40  302 |   63.56  304 |   62.62  319  PATRIOT
 304  Mercyhurst              =  63.32    2   5   73.16( 147)    0   0  |    0   1  |   63.29  305 |   63.24  305 |   63.60  303 |   64.57  290  NEC
 305  Little Rock             =  63.32    2   4   69.71( 242)    0   0  |    0   0  |   63.33  304 |   63.35  304 |   63.22  307 |   63.44  306  UAC
 306  Le Moyne                =  63.19    1   4   82.06(  20)    0   1  |    0   2  |   63.19  306 |   63.04  307 |   63.46  305 |   64.26  295  NEC
 307  Wagner                  =  63.01    0   5   86.37(   4)    0   2  |    0   2  |   62.99  307 |   62.92  310 |   63.22  306 |   63.51  305  NEC
 308  Southern                =  62.94    0   6   88.44(   2)    0   2  |    0   4  |   62.80  311 |   63.19  306 |   63.10  308 |   63.78  303  SWAC
 309  Sacred Heart            =  62.94    1   4   69.67( 244)    0   0  |    0   0  |   62.91  310 |   62.97  308 |   63.02  309 |   62.88  317  METRO
 310  Jacksonville            =  62.94    1   5   77.05(  70)    0   1  |    0   3  |   62.94  308 |   62.93  309 |   62.95  310 |   62.88  316  ATLANTIC SUN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 311  Stetson                 =  62.71    0   6   85.16(  10)    0   0  |    0   2  |   62.69  312 |   62.71  311 |   62.79  311 |   62.23  323  ATLANTIC SUN
 312  UTSA                    =  62.44    4   3   62.83( 362)    0   0  |    0   0  |   62.91  309 |   61.32  326 |   62.51  314 |   63.33  309  AMERICAN
 313  Louisiana               =  62.40    0   4   76.15(  81)    0   0  |    0   1  |   62.39  313 |   62.31  312 |   62.60  312 |   61.91  326  SUN BELT
 314  Alabama A&M             =  62.14    2   3   64.80( 343)    0   0  |    0   0  |   62.10  315 |   62.17  314 |   62.27  315 |   62.30  322  SWAC
 315  Alabama State           =  62.09    1   4   80.19(  32)    0   0  |    0   1  |   62.10  314 |   62.09  316 |   62.01  316 |   63.24  311  SWAC
 316  Saint Peter's           =  62.01    0   7   71.55( 184)    0   0  |    0   1  |   61.93  318 |   61.89  320 |   62.56  313 |   62.04  324  METRO
 317  New Hampshire           =  61.96    3   4   68.59( 275)    0   0  |    0   1  |   62.06  316 |   61.92  318 |   61.59  322 |   61.76  328  AM. EAST
 318  North Alabama           =  61.95    2   2   78.33(  49)    0   1  |    0   1  |   62.01  317 |   62.00  317 |   61.57  323 |   63.20  312  UAC
 319  Bryant                  =  61.85    2   5   73.48( 133)    0   0  |    0   0  |   61.88  319 |   61.90  319 |   61.66  320 |   61.40  332  AM. EAST
 320  West Florida            =  61.79    1   5   68.47( 279)    0   0  |    0   0  |   61.80  320 |   61.88  321 |   61.56  324 |   59.17  349  ATLANTIC SUN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 321  New Haven               =  61.70    3   3   71.02( 203)    0   0  |    0   0  |   61.71  321 |   61.63  322 |   61.75  318 |   64.44  293  NEC
 322  Cleveland State         =  61.69    2   4   73.83( 125)    0   0  |    0   1  |   61.40  324 |   62.28  313 |   61.84  317 |   63.42  308  HORIZON
 323  Kansas City             =  61.47    2   5   69.93( 230)    0   0  |    0   0  |   61.59  322 |   61.53  325 |   60.84  331 |   58.45  352  SUMMIT
 324  Mount St. Mary's        =  61.42    2   4   68.41( 280)    0   0  |    0   0  |   61.07  327 |   62.11  315 |   61.64  321 |   64.40  294  METRO
 325  Army                    =  61.30    2   5   68.21( 286)    0   1  |    0   1  |   61.41  323 |   61.04  328 |   61.32  327 |   60.94  339  PATRIOT
 326  Morehead State          =  61.26    1   4   76.06(  83)    0   0  |    0   1  |   61.18  325 |   61.18  327 |   61.73  319 |   64.10  298  OVC
 327  Fairleigh Dickinson     =  61.12    3   3   77.08(  69)    0   1  |    0   1  |   60.83  329 |   61.61  323 |   61.46  326 |   65.29  279  NEC
 328  Air Force               =  61.10    3   3   69.31( 255)    0   0  |    0   0  |   61.16  326 |   61.02  329 |   60.98  328 |   63.13  313  MOUNTAIN WEST
 329  Binghamton              =  60.89    4   3   67.76( 298)    0   0  |    0   0  |   60.92  328 |   60.87  330 |   60.75  332 |   61.32  336  AM. EAST
 330  Detroit Mercy           =  60.79    0   7   77.22(  66)    0   1  |    0   2  |   60.30  334 |   61.54  324 |   61.51  325 |   65.00  286  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 331  UAlbany                 =  60.69    3   5   63.67( 353)    0   0  |    0   0  |   60.66  332 |   60.62  333 |   60.96  329 |   61.60  329  AM. EAST
 332  The Citadel             =  60.69    3   2   65.94( 328)    0   0  |    0   0  |   60.66  331 |   60.64  332 |   60.91  330 |   62.40  320  SOCON
 333  Maine                   =  60.68    2   5   71.47( 189)    0   0  |    0   0  |   60.70  330 |   60.70  331 |   60.54  333 |   61.13  338  AM. EAST
 334  North Carolina Central  =  60.45    0   5   76.68(  74)    0   0  |    0   1  |   60.51  333 |   60.50  334 |   60.14  340 |   57.51  358  MEAC
 335  West Georgia            =  60.26    0   5   73.45( 136)    0   0  |    0   0  |   60.13  336 |   60.48  335 |   60.37  336 |   61.36  334  UAC
 336  North Florida           =  60.18    2   4   71.92( 173)    0   2  |    0   2  |   60.17  335 |   60.18  336 |   60.22  338 |   61.96  325  ATLANTIC SUN
 337  Loyola Maryland         =  60.16    1   5   71.29( 193)    0   1  |    0   1  |   60.08  338 |   60.16  337 |   60.51  334 |   60.63  341  PATRIOT
 338  Texas Southern          =  60.10    0   6   82.38(  19)    0   0  |    0   2  |   60.08  337 |   60.08  338 |   60.19  339 |   60.46  342  SWAC
 339  Southern Indiana        =  60.00    0   6   72.87( 154)    0   1  |    0   1  |   60.04  339 |   60.02  339 |   59.82  343 |   57.66  356  OVC
 340  South Carolina Upstate  =  59.96    0   7   67.36( 309)    0   0  |    0   0  |   59.88  341 |   59.90  341 |   60.41  335 |   59.51  347  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 341  Niagara                 =  59.96    1   4   75.28( 101)    0   1  |    0   2  |   59.89  340 |   59.93  340 |   60.28  337 |   59.73  346  METRO
 342  Norfolk State           =  59.65    0   6   74.73( 110)    0   0  |    0   1  |   59.58  343 |   59.59  342 |   60.01  341 |   60.33  343  MEAC
 343  Bucknell                =  59.64    1   6   74.37( 116)    0   1  |    0   1  |   59.62  342 |   59.53  343 |   59.95  342 |   61.35  335  PATRIOT
 344  Stonehill               =  59.47    1   4   73.33( 141)    0   1  |    0   1  |   59.39  344 |   59.50  344 |   59.75  344 |   61.48  330  NEC
 345  Manhattan               =  59.41    2   5   69.61( 246)    0   1  |    0   1  |   59.37  345 |   59.34  345 |   59.71  345 |   61.28  337  METRO
 346  Chicago State           =  58.97    2   6   76.12(  82)    0   1  |    0   2  |   59.18  346 |   58.31  351 |   59.30  346 |   61.91  327  NEC
 347  Maryland Eastern Shore  =  58.77    0   7   79.88(  34)    0   0  |    0   0  |   58.80  348 |   58.78  346 |   58.56  349 |   58.18  354  MEAC
 348  VMI                     =  58.76    3   3   63.05( 359)    0   0  |    0   0  |   58.86  347 |   58.74  347 |   58.39  350 |   58.09  355  SOCON
 349  Jackson State           =  58.67    2   5   82.44(  18)    0   1  |    0   3  |   58.74  349 |   58.68  348 |   58.32  352 |   61.47  331  SWAC
 350  UL Monroe               =  58.66    0   7   83.15(  15)    0   0  |    0   3  |   58.73  350 |   58.64  349 |   58.38  351 |   57.13  359  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 351  Holy Cross              =  58.58    1   6   69.00( 265)    0   0  |    0   0  |   58.44  351 |   58.58  350 |   59.19  347 |   59.93  345  PATRIOT
 352  Eastern Illinois        =  58.34    0   6   90.72(   1)    0   3  |    0   4  |   58.30  352 |   58.25  352 |   58.67  348 |   61.40  333  OVC
 353  Coppin State            =  57.95    0   7   81.86(  22)    0   0  |    0   0  |   57.99  353 |   58.03  353 |   57.61  354 |   53.74  364  MEAC
 354  Morgan State            =  57.86    2   4   64.69( 344)    0   0  |    0   0  |   57.84  354 |   57.91  354 |   57.80  353 |   58.69  351  MEAC
 355  South Carolina State    =  57.76    2   4   68.79( 269)    0   0  |    0   0  |   57.83  355 |   57.76  355 |   57.46  355 |   58.42  353  MEAC
 356  Delaware State          =  57.26    0   5   71.27( 196)    0   0  |    0   0  |   57.33  356 |   57.27  356 |   56.96  357 |   53.93  363  MEAC
 357  Western Illinois        =  56.77    1   6   67.37( 308)    0   0  |    0   1  |   56.86  357 |   56.57  358 |   56.78  359 |   54.47  361  OVC
 358  NJIT                    =  56.52    1   8   72.37( 166)    0   0  |    0   0  |   56.41  358 |   56.48  359 |   57.06  356 |   58.71  350  AM. EAST
 359  Canisius                =  56.32    3   4   65.99( 326)    0   0  |    0   0  |   56.09  359 |   56.58  357 |   56.79  358 |   60.80  340  METRO
 360  Florida A&M             =  55.34    0   6   73.53( 132)    0   0  |    0   1  |   55.22  361 |   55.15  361 |   56.20  360 |   59.26  348  SWAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 26
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.63]                                               [  4.63]       [  4.62]       [  4.66]       [  3.15]
 361  Gardner-Webb            =  55.34    0   6   78.71(  45)    0   2  |    0   2  |   55.33  360 |   55.35  360 |   55.32  362 |   54.01  362  BIG SOUTH
 362  Rider                   =  55.07    1   6   72.98( 152)    0   1  |    0   1  |   54.99  362 |   55.02  362 |   55.52  361 |   57.66  357  METRO
 363  Mississippi Valley Stat =  54.17    0   6   85.73(   5)    0   0  |    0   1  |   54.24  363 |   54.26  363 |   53.74  363 |   50.69  365  SWAC
 364  Arkansas-Pine Bluff     =  51.24    0   7   84.51(  14)    0   1  |    0   4  |   50.64  365 |   52.23  364 |   51.97  364 |   60.07  344  SWAC
 365  Alcorn State            =  51.22    0   8   79.73(  36)    0   0  |    0   2  |   51.04  364 |   51.64  365 |   51.24  365 |   56.26  360  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         85.84     16   Vanderbilt
   2  BIG TEN                     85.13     18   Illinois
   3  BIG 12                      85.03     16   Houston
   4  BIG EAST                    83.62     11   UConn
   5  ACC                         82.91     18   Duke
   6  PAC-12                      80.64      9   Gonzaga
   7  A10                         75.89     14   Saint Louis
   8  MOUNTAIN WEST               74.61     10   Grand Canyon
   9  WCC                         74.38     10   Saint Mary's
  10  AMERICAN                    73.33     13   South Florida
  11  MVC                         72.85     11   Murray State
  12  CUSA                        71.45     10   Sam Houston
  13  MAC                         70.82     12   Miami (OH)
  14  BIG WEST                    70.29     12   Utah Valley
  15  IVY                         69.96      8   Yale
  16  CAA                         69.94     13   UNC Wilmington
  17  SOUTHLAND                   68.81     12   McNeese
  18  BIG SKY                     68.73     11   Montana State
  19  SUN BELT                    68.60     14   Arkansas State
  20  SUMMIT                      67.58      8   St. Thomas
  21  SOCON                       67.29     11   Furman
  22  HORIZON                     67.10     12   Wright State
  23  UAC                         66.80      9   Central Arkansas
  24  BIG SOUTH                   65.82      9   High Point
  25  ATLANTIC SUN                64.99      8   Florida Gulf Coast
  26  PATRIOT                     64.08     10   Boston University
  27  OVC                         63.56      9   UT Martin
  28  METRO                       63.10     13   Siena
  29  AM. EAST                    62.50      9   Vermont
  30  NEC                         62.34      9   Long Island University
  31  MEAC                        60.05      8   Howard
  32  SWAC                        59.42     12   Bethune-Cookman
```
