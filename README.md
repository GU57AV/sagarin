# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-08. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 08 Tuesday.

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
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
   1  Illinois                = 102.42    9   1   75.09(  75)    2   1  |    3   1  |  102.84    1 |  102.16    1 |  101.11    1 |   94.62    3  BIG TEN
   2  Houston                 =  96.94   11   0   75.09(  76)    2   0  |    3   0  |   97.05    2 |   97.09    2 |   96.17    2 |   96.12    1  BIG 12
   3  Duke                    =  95.52    8   2   77.76(  35)    2   2  |    2   2  |   95.64    3 |   95.24    3 |   95.54    3 |   94.90    2  ACC
   4  Vanderbilt              =  95.01   10   0   73.20( 131)    0   0  |    1   0  |   95.14    4 |   95.12    4 |   94.28    5 |   92.57    6  SEC
   5  Arizona                 =  94.16    8   2   81.10(  15)    1   2  |    3   2  |   94.12    5 |   94.12    5 |   94.36    4 |   94.18    4  BIG 12
   6  Kansas                  =  93.10    9   1   76.94(  48)    0   1  |    2   1  |   93.30    6 |   93.06    6 |   92.34    7 |   90.49   10  BIG 12
   7  Miami                   =  92.59    9   2   69.79( 242)    1   1  |    3   2  |   92.80    7 |   92.21   10 |   92.42    6 |   87.44   23  ACC
   8  St. John's              =  92.54   10   1   73.24( 129)    2   1  |    2   1  |   92.67    9 |   92.40    8 |   92.24    8 |   91.44    8  BIG EAST
   9  Utah State              =  92.51    8   1   69.61( 253)    0   0  |    2   0  |   92.75    8 |   92.32    9 |   91.84   10 |   87.09   24  PAC-12
  10  Florida                 =  92.40    8   2   79.74(  26)    1   2  |    3   2  |   92.43   10 |   92.43    7 |   92.22    9 |   93.43    5  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
  11  UConn                   =  91.66    6   3   77.76(  36)    1   3  |    2   3  |   91.75   11 |   91.75   12 |   91.10   13 |   89.73   11  BIG EAST
  12  Michigan                =  91.18    6   4   79.63(  27)    1   2  |    2   2  |   90.77   14 |   91.91   11 |   91.57   11 |   91.11    9  BIG TEN
  13  UCLA                    =  91.01    9   1   73.09( 135)    2   0  |    2   1  |   91.23   12 |   91.13   13 |   89.83   17 |   88.53   21  BIG TEN
  14  Texas Tech              =  90.90    8   1   70.52( 215)    1   1  |    2   1  |   90.98   13 |   90.97   14 |   90.45   14 |   89.57   12  BIG 12
  15  Iowa State              =  90.52    6   3   73.26( 128)    0   2  |    2   2  |   90.41   17 |   90.42   16 |   91.21   12 |   88.96   18  BIG 12
  16  Gonzaga                 =  90.52    5   3   80.26(  22)    0   1  |    2   2  |   90.68   15 |   90.34   17 |   90.17   15 |   87.60   22  PAC-12
  17  Nebraska                =  90.50    9   1   73.68( 115)    0   0  |    0   1  |   90.58   16 |   90.52   15 |   90.11   16 |   89.32   15  BIG TEN
  18  Texas                   =  90.18   10   0   66.35( 333)    1   0  |    3   0  |   90.33   18 |   90.31   18 |   89.32   20 |   89.46   13  SEC
  19  Michigan State          =  90.08    8   1   74.04( 102)    1   1  |    3   1  |   90.12   19 |   90.20   19 |   89.69   18 |   91.88    7  BIG TEN
  20  BYU                     =  89.82    8   1   74.46(  93)    0   0  |    1   1  |   89.84   20 |   89.93   20 |   89.52   19 |   88.56   20  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
  21  Virginia                =  89.70   10   1   71.39( 188)    0   0  |    2   0  |   89.81   21 |   89.72   21 |   89.15   21 |   88.86   19  ACC
  22  Texas A&M               =  89.47    9   1   69.87( 238)    0   0  |    3   0  |   89.77   22 |   89.01   22 |   89.03   22 |   86.18   28  SEC
  23  Indiana                 =  88.63   11   0   70.92( 204)    0   0  |    2   0  |   88.72   23 |   88.49   24 |   88.51   23 |   89.45   14  BIG TEN
  24  Louisville              =  88.45    7   3   81.64(  14)    3   2  |    3   2  |   88.40   24 |   88.63   23 |   88.34   24 |   89.20   17  ACC
  25  Tennessee               =  88.04    8   2   76.75(  52)    2   1  |    3   2  |   88.03   25 |   88.04   25 |   88.04   25 |   89.32   16  SEC
  26  Iowa                    =  87.86    6   3   74.23(  98)    0   1  |    1   1  |   87.88   26 |   88.02   26 |   87.45   27 |   84.94   33  BIG TEN
  27  Alabama                 =  87.81    6   4   79.53(  28)    0   3  |    0   4  |   87.80   27 |   88.00   27 |   87.52   26 |   86.79   26  SEC
  28  Auburn                  =  87.60    6   3   74.64(  89)    0   1  |    0   2  |   87.63   30 |   87.61   29 |   87.42   28 |   83.51   44  SEC
  29  Ole Miss                =  87.48    8   1   72.57( 152)    1   1  |    1   1  |   87.64   29 |   87.71   28 |   86.38   31 |   84.68   38  SEC
  30  USC                     =  87.26   10   1   74.86(  83)    0   1  |    0   1  |   87.70   28 |   86.84   32 |   86.12   33 |   85.04   32  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
  31  Oklahoma State          =  87.06    8   2   73.57( 117)    0   1  |    1   2  |   87.41   31 |   86.75   33 |   86.12   32 |   82.46   57  BIG 12
  32  TCU                     =  86.94    8   2   72.45( 154)    1   1  |    2   1  |   87.03   32 |   87.01   30 |   86.45   30 |   84.92   35  BIG 12
  33  LSU                     =  86.79   10   0   70.02( 233)    1   0  |    2   0  |   86.95   33 |   86.99   31 |   85.73   38 |   86.56   27  SEC
  34  Saint Mary's            =  86.62    7   3   77.63(  38)    1   1  |    2   2  |   86.74   34 |   86.68   35 |   86.00   35 |   84.93   34  WCC
  35  West Virginia           =  86.60    7   2   75.28(  71)    0   2  |    2   2  |   86.73   35 |   86.72   34 |   85.79   37 |   84.40   40  BIG 12
  36  Arkansas                =  86.55    7   3   71.39( 189)    0   3  |    1   3  |   86.47   37 |   86.57   37 |   86.90   29 |   86.87   25  SEC
  37  Baylor                  =  86.40    6   3   75.04(  80)    0   2  |    1   3  |   86.52   36 |   86.59   36 |   85.56   40 |   83.40   47  BIG 12
  38  Cincinnati              =  86.12    9   1   72.00( 170)    0   0  |    0   1  |   86.19   39 |   86.20   38 |   85.65   39 |   85.56   29  BIG 12
  39  Ohio State              =  86.04    6   4   75.04(  78)    1   3  |    1   3  |   86.04   40 |   86.01   39 |   86.09   34 |   84.00   42  BIG TEN
  40  Marquette               =  86.00    6   4   72.69( 149)    0   3  |    0   4  |   86.45   38 |   85.30   40 |   85.38   41 |   78.77   82  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
  41  Purdue                  =  85.34    5   6   77.25(  44)    0   2  |    0   3  |   85.29   42 |   85.13   41 |   85.98   36 |   82.95   54  BIG TEN
  42  Saint Louis             =  85.18    6   4   73.92( 106)    0   0  |    1   1  |   85.52   41 |   84.36   46 |   85.21   42 |   82.46   56  A10
  43  North Carolina          =  85.11    6   3   73.74( 113)    0   0  |    0   2  |   85.13   44 |   85.12   42 |   84.98   43 |   83.35   49  ACC
  44  San Diego State         =  85.08    7   2   74.23(  99)    0   2  |    0   2  |   85.15   43 |   85.10   43 |   84.73   44 |   83.50   45  PAC-12
  45  NC State                =  84.71    8   2   70.19( 225)    1   0  |    1   0  |   84.73   46 |   84.74   44 |   84.60   45 |   84.71   36  ACC
  46  Pittsburgh              =  84.62   10   0   73.81( 110)    0   0  |    1   0  |   84.77   45 |   84.74   45 |   83.74   50 |   84.61   39  ACC
  47  Florida State           =  84.10    8   2   67.29( 316)    0   2  |    0   2  |   84.17   48 |   84.19   47 |   83.65   51 |   81.62   61  ACC
  48  SMU                     =  83.99    9   2   66.77( 326)    0   1  |    0   2  |   84.15   49 |   83.40   51 |   84.41   46 |   84.03   41  ACC
  49  Minnesota               =  83.80    7   3   77.24(  45)    0   2  |    2   2  |   84.01   50 |   83.93   48 |   82.70   57 |   81.93   59  BIG TEN
  50  Missouri                =  83.74    7   3   66.49( 332)    0   1  |    1   3  |   84.24   47 |   83.20   54 |   82.61   58 |   80.32   73  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
  51  Seton Hall              =  83.62    9   1   69.86( 239)    0   0  |    1   1  |   83.61   51 |   83.51   49 |   83.81   48 |   85.32   30  BIG EAST
  52  Georgia                 =  83.52    7   3   73.79( 112)    0   1  |    1   2  |   83.49   52 |   83.43   50 |   83.82   47 |   84.69   37  SEC
  53  Wake Forest             =  83.39    8   3   69.36( 257)    0   1  |    0   2  |   83.38   54 |   83.38   52 |   83.47   52 |   80.45   72  ACC
  54  Wichita State           =  83.36    8   1   73.82( 109)    0   0  |    0   1  |   83.44   53 |   83.31   53 |   83.12   53 |   83.46   46  AMERICAN
  55  Kentucky                =  83.23    7   3   71.64( 177)    1   2  |    1   2  |   83.16   57 |   83.09   56 |   83.80   49 |   85.27   31  SEC
  56  New Mexico              =  83.07    6   2   69.69( 251)    1   0  |    1   0  |   83.17   56 |   83.13   55 |   82.57   59 |   82.86   55  MOUNTAIN WEST
  57  Creighton               =  82.96    7   3   81.02(  16)    2   2  |    4   2  |   83.24   55 |   82.41   59 |   82.79   55 |   83.29   50  BIG EAST
  58  South Florida           =  82.85    6   3   69.38( 256)    0   0  |    1   0  |   82.85   58 |   82.78   57 |   82.96   54 |   80.57   68  AMERICAN
  59  VCU                     =  82.69    7   2   70.42( 217)    0   0  |    0   0  |   82.67   59 |   82.69   58 |   82.79   56 |   83.04   53  A10
  60  Villanova               =  82.37    7   3   73.19( 132)    1   1  |    1   2  |   82.33   60 |   82.39   60 |   82.51   61 |   83.98   43  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
  61  Wisconsin               =  82.20    6   4   72.81( 144)    0   0  |    0   2  |   82.15   64 |   82.11   64 |   82.57   60 |   82.27   58  BIG TEN
  62  Notre Dame              =  82.18    9   3   71.54( 182)    0   2  |    1   3  |   82.29   62 |   82.28   63 |   81.53   65 |   81.08   62  ACC
  63  Virginia Tech           =  82.18    7   3   73.80( 111)    0   0  |    1   3  |   82.25   63 |   82.37   61 |   81.51   66 |   81.72   60  ACC
  64  DePaul                  =  82.17    8   2   69.05( 266)    0   0  |    1   2  |   82.30   61 |   82.29   62 |   81.35   68 |   80.12   76  BIG EAST
  65  Santa Clara             =  82.02    8   3   73.29( 127)    0   0  |    0   0  |   81.97   68 |   81.99   67 |   82.32   62 |   83.13   52  WCC
  66  Nevada                  =  81.97    6   2   73.92( 105)    0   0  |    1   0  |   82.02   66 |   82.04   66 |   81.65   63 |   80.95   64  MOUNTAIN WEST
  67  Grand Canyon            =  81.94    9   1   68.43( 284)    0   0  |    1   1  |   82.04   65 |   81.91   68 |   81.58   64 |   83.38   48  MOUNTAIN WEST
  68  Xavier                  =  81.84    7   3   72.33( 157)    1   1  |    1   3  |   81.98   67 |   82.07   65 |   80.77   75 |   79.74   78  BIG EAST
  69  Wyoming                 =  81.62    7   2   70.68( 213)    0   0  |    0   1  |   81.80   69 |   81.49   69 |   81.11   72 |   78.54   84  MOUNTAIN WEST
  70  George Washington       =  81.49    7   2   63.41( 363)    0   0  |    0   0  |   81.71   70 |   81.17   73 |   81.16   71 |   77.20   98  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
  71  High Point              =  81.47   10   0   67.55( 312)    0   0  |    1   0  |   81.53   71 |   81.48   70 |   81.18   70 |   83.21   51  BIG SOUTH
  72  Providence              =  81.42    7   4   72.89( 138)    0   3  |    0   3  |   81.43   72 |   81.46   71 |   81.28   69 |   80.28   74  BIG EAST
  73  California              =  81.22    6   3   75.26(  72)    0   2  |    1   3  |   81.27   73 |   81.20   72 |   81.03   73 |   81.04   63  ACC
  74  UCF                     =  81.02    7   3   70.58( 214)    0   1  |    0   1  |   80.94   76 |   80.95   77 |   81.49   67 |   80.75   67  BIG 12
  75  Boise State             =  80.98    6   3   73.41( 121)    0   1  |    0   1  |   80.95   75 |   81.13   74 |   80.83   74 |   80.26   75  PAC-12
  76  Butler                  =  80.87    6   4   70.38( 220)    0   1  |    0   3  |   80.92   77 |   80.96   76 |   80.50   78 |   77.92   91  BIG EAST
  77  Murray State            =  80.83    9   1   67.43( 314)    0   0  |    0   1  |   80.96   74 |   81.00   75 |   79.98   83 |   79.10   80  MVC
  78  Arizona State           =  80.76    8   2   68.23( 294)    0   0  |    0   1  |   80.74   80 |   80.83   79 |   80.74   76 |   80.87   66  BIG 12
  79  Mississippi State       =  80.73    7   3   71.94( 172)    0   0  |    0   0  |   80.88   78 |   80.87   78 |   79.85   84 |   77.96   90  SEC
  80  Oregon                  =  80.58    4   5   78.84(  31)    0   3  |    0   4  |   80.72   81 |   80.67   80 |   79.84   85 |   76.92  102  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
  81  Syracuse                =  80.52    7   2   68.20( 295)    0   2  |    0   2  |   80.76   79 |   79.99   83 |   80.45   80 |   80.56   69  ACC
  82  Colorado                =  80.33    5   4   74.26(  97)    0   0  |    0   1  |   80.32   82 |   80.33   81 |   80.36   81 |   78.11   89  BIG 12
  83  Stanford                =  80.27    7   4   72.20( 160)    0   1  |    0   2  |   80.24   83 |   80.17   82 |   80.58   77 |   79.23   79  ACC
  84  Tulsa                   =  79.80    5   3   70.83( 208)    0   0  |    0   0  |   79.75   85 |   79.77   84 |   80.03   82 |   78.60   83  AMERICAN
  85  Memphis                 =  79.63    7   3   80.62(  19)    2   1  |    2   2  |   79.86   84 |   79.59   87 |   78.70   93 |   80.50   70  AMERICAN
  86  Oklahoma                =  79.56    6   4   67.20( 317)    0   0  |    1   1  |   79.36   89 |   79.54   88 |   80.49   79 |   78.95   81  SEC
  87  Rutgers                 =  79.51    5   3   70.36( 221)    0   2  |    0   2  |   79.65   86 |   79.64   86 |   78.70   92 |   76.18  109  BIG TEN
  88  Davidson                =  79.42    8   2   69.72( 245)    0   0  |    0   0  |   79.50   87 |   79.31   90 |   79.30   87 |   77.41   95  A10
  89  South Carolina          =  79.39    8   1   67.73( 307)    0   0  |    1   1  |   79.46   88 |   79.39   89 |   79.09   89 |   80.87   65  SEC
  90  Washington              =  79.29    6   4   71.65( 176)    0   1  |    0   2  |   79.24   90 |   79.19   91 |   79.69   86 |   80.11   77  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
  91  Georgetown              =  79.06    7   2   67.66( 309)    0   2  |    0   2  |   79.08   92 |   79.09   92 |   78.92   90 |   80.47   71  BIG EAST
  92  Oregon State            =  78.91   10   0   65.47( 344)    0   0  |    0   0  |   79.14   91 |   79.05   93 |   77.68   96 |   78.48   87  PAC-12
  93  Seattle U               =  78.78    7   3   68.34( 291)    0   0  |    0   0  |   78.38   96 |   79.71   85 |   78.75   91 |   75.20  117  WCC
  94  Clemson                 =  78.64    5   5   70.05( 231)    0   0  |    0   2  |   78.54   94 |   78.56   94 |   79.24   88 |   78.49   86  ACC
  95  Maryland                =  78.47    5   5   75.97(  58)    0   2  |    1   3  |   78.70   93 |   78.17   98 |   78.08   95 |   75.71  111  BIG TEN
  96  George Mason            =  78.29    8   2   62.78( 364)    0   0  |    0   0  |   78.31   98 |   78.31   97 |   78.15   94 |   76.52  105  A10
  97  Texas State             =  78.22   11   1   67.51( 313)    0   1  |    0   1  |   78.39   95 |   78.35   96 |   77.27   99 |   76.52  104  PAC-12
  98  Wright State            =  78.17    6   3   72.19( 162)    0   0  |    0   0  |   78.36   97 |   78.38   95 |   77.01  101 |   75.30  115  HORIZON
  99  Akron                   =  77.29    4   3   68.85( 274)    0   0  |    0   0  |   77.25  100 |   77.19  100 |   77.67   97 |   76.22  108  MAC
 100  UC Santa Barbara        =  77.15    6   1   67.16( 318)    0   0  |    0   0  |   77.30   99 |   77.26   99 |   76.30  107 |   75.13  119  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 101  Illinois State          =  77.07    3   5   75.33(  70)    0   0  |    0   2  |   77.07  101 |   77.10  101 |   77.00  102 |   74.66  124  MVC
 102  McNeese                 =  76.94    4   2   70.42( 218)    0   0  |    0   0  |   76.91  102 |   76.94  104 |   77.12  100 |   78.42   88  SOUTHLAND
 103  Dayton                  =  76.93    5   5   70.39( 219)    0   0  |    0   2  |   76.74  106 |   77.04  102 |   77.52   98 |   75.57  113  A10
 104  Boston College          =  76.81    8   2   67.76( 306)    0   0  |    0   1  |   76.89  103 |   76.90  105 |   76.34  106 |   77.13   99  ACC
 105  Colorado State          =  76.75    7   4   72.86( 142)    0   1  |    0   1  |   76.64  107 |   76.97  103 |   76.80  103 |   77.87   92  PAC-12
 106  Miami (OH)              =  76.74    6   1   68.41( 285)    0   0  |    0   0  |   76.77  105 |   76.73  107 |   76.60  105 |   78.51   85  MAC
 107  St. Bonaventure         =  76.72    8   1   67.93( 302)    0   0  |    0   0  |   76.80  104 |   76.76  106 |   76.29  108 |   77.43   94  A10
 108  UNLV                    =  76.59    6   4   75.91(  60)    0   1  |    0   3  |   76.59  108 |   76.58  108 |   76.61  104 |   77.56   93  MOUNTAIN WEST
 109  Sam Houston             =  76.32    2   5   83.35(  10)    0   1  |    0   2  |   76.46  109 |   76.23  109 |   75.93  110 |   74.29  128  CUSA
 110  Rhode Island            =  76.08    8   1   64.42( 359)    0   0  |    0   0  |   76.16  110 |   76.14  110 |   75.62  113 |   76.36  106  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 111  UC Irvine               =  75.99    4   3   72.20( 161)    0   0  |    0   0  |   75.97  111 |   76.04  111 |   75.96  109 |   74.82  123  BIG WEST
 112  Penn State              =  75.57    7   3   66.74( 328)    0   1  |    0   2  |   75.69  112 |   75.66  112 |   74.92  119 |   75.64  112  BIG TEN
 113  Stephen F. Austin       =  75.42    5   2   70.75( 211)    0   0  |    0   1  |   75.39  113 |   75.36  114 |   75.64  111 |   77.35   96  SOUTHLAND
 114  Utah Valley             =  75.31    5   3   70.98( 203)    0   0  |    0   0  |   75.25  114 |   75.47  113 |   75.29  115 |   76.29  107  BIG WEST
 115  UNC Wilmington          =  75.17    8   1   68.87( 270)    0   0  |    0   0  |   75.17  115 |   75.21  115 |   75.13  116 |   77.25   97  CAA
 116  Northwestern            =  75.06    5   5   72.17( 163)    0   1  |    0   1  |   74.95  119 |   75.17  116 |   75.36  114 |   77.05  100  BIG TEN
 117  Belmont                 =  75.01    5   4   71.93( 173)    0   0  |    0   0  |   74.89  120 |   74.92  120 |   75.63  112 |   76.89  103  MVC
 118  Saint Joseph's          =  74.97    7   2   68.85( 275)    0   0  |    0   0  |   74.96  118 |   74.95  118 |   75.07  117 |   77.04  101  A10
 119  Western Kentucky        =  74.97    4   4   76.47(  56)    0   1  |    0   1  |   75.12  116 |   75.01  117 |   74.27  123 |   73.68  137  CUSA
 120  Kansas State            =  74.90    4   6   75.84(  62)    0   2  |    0   3  |   74.99  117 |   74.67  122 |   74.95  118 |   75.04  121  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 121  Montana State           =  74.70    3   5   77.52(  39)    0   2  |    0   2  |   74.72  121 |   74.92  119 |   74.15  125 |   72.87  147  BIG SKY
 122  Charlotte               =  74.61    8   2   69.76( 243)    0   0  |    0   0  |   74.69  122 |   74.68  121 |   74.16  124 |   75.86  110  AMERICAN
 123  Florida Atlantic        =  74.20    5   3   71.28( 194)    0   0  |    0   0  |   74.16  124 |   74.15  124 |   74.50  120 |   75.09  120  AMERICAN
 124  Pacific                 =  74.20    5   4   70.25( 224)    0   0  |    0   0  |   74.17  123 |   74.20  123 |   74.31  122 |   74.12  131  WCC
 125  Washington State        =  74.12    3   7   76.77(  51)    0   1  |    0   1  |   74.15  125 |   74.11  125 |   73.98  126 |   71.47  163  PAC-12
 126  Utah                    =  73.88    4   4   71.31( 192)    0   0  |    0   1  |   73.79  126 |   73.84  126 |   74.31  121 |   74.31  127  BIG 12
 127  North Texas             =  73.80    6   3   70.12( 228)    0   0  |    0   0  |   73.79  127 |   73.83  127 |   73.79  128 |   75.03  122  AMERICAN
 128  Liberty                 =  73.68    4   4   73.36( 123)    0   0  |    0   0  |   73.66  129 |   73.62  129 |   73.87  127 |   73.82  134  CUSA
 129  San Diego               =  73.64    7   3   71.61( 179)    0   0  |    0   1  |   73.74  128 |   73.64  128 |   73.22  134 |   73.89  133  WCC
 130  Southern Illinois       =  73.38    3   5   69.88( 237)    0   0  |    0   0  |   73.34  132 |   73.32  130 |   73.70  129 |   70.80  182  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 131  St. Thomas              =  73.33    4   7   69.86( 240)    0   0  |    0   1  |   73.42  130 |   73.09  135 |   73.41  132 |   69.75  201  SUMMIT
 132  Richmond                =  73.27    6   4   71.25( 197)    0   0  |    0   0  |   73.40  131 |   73.20  131 |   72.84  137 |   73.58  139  A10
 133  UIC                     =  73.21    5   3   66.19( 336)    0   0  |    0   1  |   73.18  133 |   73.15  134 |   73.47  131 |   74.54  125  MVC
 134  Furman                  =  73.11    7   2   68.61( 280)    0   0  |    0   0  |   73.17  134 |   73.17  133 |   72.70  140 |   73.70  136  SOCON
 135  Kennesaw State          =  73.07    5   3   66.88( 324)    0   0  |    0   1  |   73.12  135 |   72.82  138 |   73.37  133 |   72.78  148  CUSA
 136  Portland State          =  73.06    5   4   75.07(  77)    0   0  |    0   1  |   72.97  136 |   73.19  132 |   73.19  135 |   74.08  132  BIG SKY
 137  Hawai'i                 =  72.97    4   3   70.83( 209)    0   0  |    0   0  |   72.85  138 |   72.92  137 |   73.57  130 |   74.26  129  MOUNTAIN WEST
 138  Arkansas State          =  72.80    8   2   66.15( 337)    0   0  |    0   1  |   72.69  141 |   72.93  136 |   73.03  136 |   75.32  114  SUN BELT
 139  App State               =  72.72    5   4   75.87(  61)    0   0  |    0   1  |   72.79  139 |   72.79  139 |   72.28  149 |   73.65  138  SUN BELT
 140  Tennessee Tech          =  72.69    7   2   70.85( 206)    0   1  |    0   1  |   72.90  137 |   72.67  141 |   71.82  161 |   70.57  187  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 141  Marshall                =  72.65    5   5   69.21( 258)    0   0  |    0   2  |   72.74  140 |   72.73  140 |   72.08  153 |   70.38  189  SUN BELT
 142  Towson                  =  72.52    5   4   69.12( 264)    0   0  |    0   0  |   72.47  144 |   72.63  142 |   72.55  144 |   72.04  157  CAA
 143  Duquesne                =  72.50    5   3   67.00( 322)    0   0  |    0   0  |   72.49  143 |   72.47  144 |   72.56  143 |   73.26  142  A10
 144  Cal State Fullerton     =  72.45    4   3   72.60( 151)    0   1  |    0   2  |   72.52  142 |   72.45  145 |   72.13  151 |   72.44  155  BIG WEST
 145  William & Mary          =  72.37    4   4   74.40(  95)    0   1  |    0   2  |   72.33  146 |   72.49  143 |   72.30  147 |   73.32  140  CAA
 146  Yale                    =  72.30    5   5   73.23( 130)    0   0  |    0   1  |   72.22  148 |   72.24  149 |   72.76  139 |   75.13  118  IVY
 147  UAB                     =  72.29    5   5   69.60( 254)    0   0  |    0   0  |   72.22  149 |   72.19  150 |   72.80  138 |   72.76  149  AMERICAN
 148  Fordham                 =  72.29    8   2   66.08( 338)    0   1  |    0   1  |   72.30  147 |   72.35  146 |   72.12  152 |   75.20  116  A10
 149  Central Arkansas        =  72.25    3   4   82.16(  13)    0   1  |    0   4  |   72.35  145 |   72.24  148 |   71.87  160 |   72.90  146  UAC
 150  Siena                   =  72.17    7   3   70.13( 226)    0   1  |    0   1  |   72.09  152 |   72.26  147 |   72.33  146 |   73.76  135  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 151  Fresno State            =  72.09    6   3   67.78( 305)    0   0  |    0   0  |   72.00  155 |   72.02  152 |   72.62  142 |   74.53  126  PAC-12
 152  UT Rio Grande Valley    =  72.06    4   4   72.76( 147)    0   0  |    0   0  |   71.99  156 |   71.98  155 |   72.47  145 |   73.29  141  SOUTHLAND
 153  UT Martin               =  72.05    4   4   73.29( 126)    0   0  |    0   0  |   72.16  150 |   72.05  151 |   71.58  164 |   70.28  192  OVC
 154  Pennsylvania            =  72.04    6   4   69.70( 250)    0   1  |    0   1  |   72.00  154 |   72.01  153 |   72.28  148 |   73.16  144  IVY
 155  Valparaiso              =  71.99    4   4   72.24( 159)    0   0  |    1   0  |   72.02  153 |   72.01  154 |   71.81  162 |   72.63  152  MVC
 156  James Madison           =  71.95    5   4   70.29( 222)    0   0  |    0   0  |   72.10  151 |   71.94  156 |   71.38  168 |   70.88  179  SUN BELT
 157  Texas A&M-Corpus Christ =  71.95    3   5   75.79(  65)    0   0  |    0   1  |   71.91  158 |   71.90  157 |   72.25  150 |   70.91  177  SOUTHLAND
 158  Lamar                   =  71.76    4   3   64.79( 357)    0   0  |    0   0  |   71.98  157 |   71.46  166 |   71.37  169 |   68.47  228  SOUTHLAND
 159  San Francisco           =  71.74    6   4   67.64( 311)    0   0  |    0   0  |   71.69  160 |   71.75  160 |   71.95  155 |   73.25  143  WCC
 160  Loyola Marymount        =  71.71    5   5   67.93( 303)    0   0  |    0   0  |   71.69  161 |   71.65  162 |   71.91  158 |   70.86  180  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 161  Northern Iowa           =  71.71    3   6   74.44(  94)    0   2  |    0   2  |   71.50  164 |   71.68  161 |   72.63  141 |   74.21  130  MVC
 162  Columbia                =  71.59    6   4   66.83( 325)    0   1  |    0   1  |   71.78  159 |   71.22  172 |   71.47  166 |   71.10  171  IVY
 163  Rice                    =  71.52    6   3   72.96( 137)    0   0  |    0   0  |   71.55  162 |   71.50  165 |   71.42  167 |   73.13  145  AMERICAN
 164  Toledo                  =  71.49    4   5   73.52( 118)    0   1  |    0   1  |   71.45  165 |   71.58  163 |   71.50  165 |   72.70  150  MAC
 165  Hofstra                 =  71.46    3   7   74.96(  81)    0   0  |    0   2  |   71.19  172 |   71.83  158 |   71.94  156 |   71.92  158  CAA
 166  Kent State              =  71.46    4   3   71.96( 171)    0   0  |    0   0  |   71.20  171 |   71.77  159 |   72.01  154 |   72.68  151  MAC
 167  Old Dominion            =  71.44    7   2   67.90( 304)    0   1  |    0   1  |   71.55  163 |   71.56  164 |   70.73  180 |   72.51  153  SUN BELT
 168  Cornell                 =  71.41    5   4   67.66( 308)    0   0  |    0   0  |   71.38  166 |   71.24  169 |   71.88  159 |   71.13  170  IVY
 169  Idaho                   =  71.30    2   6   72.85( 143)    0   0  |    0   0  |   71.19  174 |   71.23  171 |   71.93  157 |   69.34  210  BIG SKY
 170  Tennessee State         =  71.27    2   4   80.33(  20)    0   1  |    0   2  |   71.23  170 |   71.19  174 |   71.61  163 |   70.14  195  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 171  South Dakota State      =  71.24    5   4   69.01( 267)    0   0  |    0   0  |   71.29  167 |   71.26  167 |   70.97  174 |   70.90  178  SUMMIT
 172  UT Arlington            =  71.23    4   3   71.11( 199)    0   0  |    0   0  |   71.23  169 |   71.26  168 |   71.21  171 |   72.46  154  UAC
 173  Georgia Tech            =  71.22    6   4   64.81( 355)    0   0  |    0   0  |   71.19  173 |   71.24  170 |   71.29  170 |   71.85  159  ACC
 174  Charleston              =  71.18    4   4   71.34( 191)    0   0  |    0   0  |   71.23  168 |   71.21  173 |   70.94  176 |   71.45  164  CAA
 175  San José State          =  70.90    6   4   68.20( 296)    0   0  |    0   0  |   70.95  176 |   70.76  178 |   70.92  177 |   71.16  169  MOUNTAIN WEST
 176  Cal State Northridge    =  70.86    3   4   72.03( 168)    0   0  |    0   0  |   70.83  177 |   70.80  176 |   71.08  172 |   70.41  188  BIG WEST
 177  Bowling Green           =  70.83    5   4   67.11( 320)    0   1  |    0   1  |   70.71  178 |   71.02  175 |   71.01  173 |   71.43  165  MAC
 178  Loyola Chicago          =  70.82    4   4   70.82( 210)    0   0  |    0   0  |   71.01  175 |   70.78  177 |   70.10  187 |   68.82  218  A10
 179  Drake                   =  70.61    4   5   69.72( 246)    0   1  |    0   1  |   70.54  179 |   70.63  179 |   70.87  179 |   69.98  197  MVC
 180  Middle Tennessee        =  70.51    5   4   71.05( 200)    0   1  |    0   1  |   70.45  183 |   70.43  183 |   70.91  178 |   72.38  156  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 181  Temple                  =  70.49    3   6   71.30( 193)    0   0  |    0   0  |   70.34  184 |   70.58  180 |   70.95  175 |   70.29  191  AMERICAN
 182  Princeton               =  70.47    6   4   72.10( 165)    0   0  |    0   0  |   70.50  181 |   70.53  181 |   70.23  184 |   70.99  176  IVY
 183  Ohio                    =  70.40    5   3   69.61( 252)    0   0  |    0   1  |   70.45  182 |   70.45  182 |   70.13  186 |   70.82  181  MAC
 184  Louisiana Tech          =  70.34    5   4   69.80( 241)    0   0  |    0   1  |   70.29  185 |   70.37  184 |   70.51  182 |   71.06  173  SUN BELT
 185  Colgate                 =  70.31    4   5   75.61(  67)    0   1  |    0   1  |   70.51  180 |   69.76  192 |   70.45  183 |   70.04  196  PATRIOT
 186  Campbell                =  70.24    4   5   72.44( 156)    0   0  |    0   1  |   70.18  186 |   70.22  185 |   70.53  181 |   70.66  186  CAA
 187  UTEP                    =  70.02    6   3   66.72( 329)    0   0  |    0   0  |   70.07  187 |   70.12  186 |   69.65  193 |   69.73  202  MOUNTAIN WEST
 188  East Tennessee State    =  70.00    5   4   68.40( 287)    0   0  |    0   1  |   70.02  188 |   70.02  187 |   69.90  190 |   71.51  162  SOCON
 189  Samford                 =  69.94    4   3   73.03( 136)    0   0  |    0   0  |   69.93  189 |   69.92  189 |   70.06  188 |   71.28  167  SOCON
 190  Howard                  =  69.93    5   4   68.87( 272)    0   0  |    0   0  |   69.91  191 |   69.94  188 |   70.03  189 |   71.09  172  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 191  Massachusetts           =  69.86    4   4   68.76( 277)    0   0  |    0   0  |   69.92  190 |   69.88  190 |   69.54  197 |   69.59  206  MAC
 192  Western Michigan        =  69.76    5   2   68.32( 292)    0   0  |    0   0  |   69.90  192 |   69.88  191 |   68.92  206 |   69.58  207  MAC
 193  Merrimack               =  69.62    4   6   69.71( 247)    0   1  |    0   1  |   69.52  193 |   69.55  194 |   70.16  185 |   68.67  222  METRO
 194  Stony Brook             =  69.51    5   2   66.22( 335)    0   0  |    0   0  |   69.50  194 |   69.50  196 |   69.59  195 |   70.31  190  CAA
 195  Florida International   =  69.51    5   3   67.01( 321)    0   0  |    0   0  |   69.49  195 |   69.51  195 |   69.56  196 |   71.01  175  CUSA
 196  Queens University       =  69.31    5   6   76.80(  49)    0   2  |    0   4  |   69.10  200 |   69.63  193 |   69.64  194 |   71.64  161  ATLANTIC SUN
 197  Northern Illinois       =  69.21    7   3   72.73( 148)    0   0  |    0   1  |   69.41  196 |   69.16  197 |   68.46  220 |   69.60  205  HORIZON
 198  New Mexico State        =  69.16    1   7   75.25(  73)    0   1  |    0   2  |   69.08  201 |   69.06  204 |   69.68  192 |   67.04  252  CUSA
 199  Delaware                =  69.15    4   4   72.80( 145)    0   1  |    0   1  |   69.20  198 |   69.13  200 |   68.99  204 |   68.62  225  CUSA
 200  Mercer                  =  69.15    4   6   75.82(  63)    0   0  |    0   1  |   69.14  199 |   69.15  198 |   69.21  200 |   70.69  185  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 201  Elon                    =  69.12    4   5   73.36( 125)    0   0  |    0   1  |   69.22  197 |   69.14  199 |   68.71  212 |   68.82  219  CAA
 202  Portland                =  69.10    3   5   73.73( 114)    0   0  |    0   0  |   69.05  205 |   69.10  201 |   69.31  199 |   70.27  193  WCC
 203  Radford                 =  69.04    3   6   73.49( 119)    0   1  |    0   1  |   69.07  203 |   69.07  203 |   68.87  209 |   67.07  251  BIG SOUTH
 204  Florida Gulf Coast      =  69.03    2   7   74.75(  86)    0   0  |    0   0  |   69.08  202 |   69.08  202 |   68.71  211 |   65.96  271  ATLANTIC SUN
 205  Denver                  =  69.01    2   7   74.36(  96)    0   1  |    0   1  |   69.05  204 |   68.99  205 |   68.89  208 |   65.98  269  WCC
 206  UC San Diego            =  68.89    3   5   71.77( 175)    0   1  |    0   1  |   68.77  209 |   68.87  207 |   69.41  198 |   71.38  166  BIG WEST
 207  Green Bay               =  68.88    4   6   73.18( 133)    0   0  |    0   2  |   68.85  208 |   68.93  206 |   68.90  207 |   68.80  220  HORIZON
 208  Austin Peay             =  68.83    0   6   77.33(  41)    0   0  |    0   0  |   68.86  207 |   68.79  210 |   68.81  210 |   67.45  244  UAC
 209  Pepperdine              =  68.78    4   4   68.59( 281)    0   0  |    0   0  |   68.88  206 |   68.79  209 |   68.35  223 |   67.25  247  WCC
 210  Buffalo                 =  68.75    2   5   74.68(  87)    0   0  |    0   1  |   68.70  212 |   68.72  212 |   69.02  202 |   68.62  224  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 211  Western Carolina        =  68.74    2   5   76.42(  57)    0   0  |    0   1  |   68.75  210 |   68.75  211 |   68.66  215 |   67.67  239  SOCON
 212  Troy                    =  68.66    4   6   71.43( 184)    0   0  |    0   2  |   68.60  214 |   68.60  214 |   69.02  203 |   70.18  194  SUN BELT
 213  Cal Poly                =  68.61    2   5   79.28(  30)    0   1  |    0   1  |   68.62  213 |   68.62  213 |   68.61  216 |   69.23  211  BIG WEST
 214  Eastern Michigan        =  68.61    5   3   68.81( 276)    0   0  |    0   0  |   68.71  211 |   68.40  218 |   68.55  218 |   69.97  198  MAC
 215  South Alabama           =  68.59    6   5   68.93( 268)    0   0  |    0   1  |   68.48  216 |   68.79  208 |   68.69  213 |   70.71  184  SUN BELT
 216  UC Davis                =  68.58    5   4   65.32( 347)    0   0  |    0   0  |   68.48  215 |   68.51  215 |   69.09  201 |   69.40  209  MOUNTAIN WEST
 217  La Salle                =  68.41    6   4   68.37( 290)    0   1  |    0   1  |   68.32  220 |   68.34  220 |   68.94  205 |   70.73  183  A10
 218  American University     =  68.40    5   5   72.76( 146)    0   0  |    0   1  |   68.45  217 |   68.43  216 |   68.09  229 |   69.17  213  PATRIOT
 219  Youngstown State        =  68.39    5   4   72.61( 150)    0   0  |    0   2  |   68.34  219 |   68.41  217 |   68.58  217 |   71.74  160  HORIZON
 220  Boston University       =  68.34    6   4   69.90( 236)    0   0  |    0   0  |   68.39  218 |   68.38  219 |   68.05  230 |   69.69  203  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 221  Monmouth                =  68.20    1   9   78.15(  34)    0   1  |    0   3  |   68.22  221 |   68.16  223 |   68.18  227 |   67.01  253  CAA
 222  Long Beach State        =  68.14    4   6   74.85(  84)    0   1  |    0   1  |   68.11  222 |   68.15  224 |   68.27  226 |   69.69  204  BIG WEST
 223  Utah Tech               =  68.04    2   6   79.31(  29)    0   1  |    0   1  |   67.93  224 |   67.98  228 |   68.67  214 |   69.16  214  BIG SKY
 224  Idaho State             =  68.04    2   6   77.28(  43)    0   1  |    0   1  |   67.97  223 |   68.02  226 |   68.41  221 |   67.13  249  BIG SKY
 225  Tarleton State          =  68.01    3   4   73.83( 108)    0   0  |    0   2  |   67.92  225 |   68.08  225 |   68.29  225 |   69.41  208  UAC
 226  California Baptist      =  67.97    4   5   67.66( 310)    0   0  |    0   0  |   67.42  239 |   68.27  221 |   69.78  191 |   71.04  174  BIG WEST
 227  Harvard                 =  67.97    1   8   72.11( 164)    0   1  |    0   1  |   67.92  226 |   67.87  229 |   68.37  222 |   66.06  266  IVY
 228  Eastern Washington      =  67.78    1   8   79.99(  23)    0   0  |    0   0  |   67.67  232 |   68.00  227 |   67.83  231 |   69.03  216  BIG SKY
 229  UMass Lowell            =  67.76    5   5   72.26( 158)    0   0  |    0   1  |   67.87  227 |   67.86  230 |   67.12  241 |   66.77  259  AM. EAST
 230  Northeastern            =  67.72    4   6   72.89( 139)    0   1  |    0   1  |   67.72  229 |   67.73  232 |   67.72  234 |   67.15  248  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 231  Drexel                  =  67.71    4   5   70.06( 230)    0   1  |    0   1  |   67.70  231 |   67.70  233 |   67.78  233 |   69.20  212  CAA
 232  North Dakota State      =  67.71    2  10   74.46(  92)    0   0  |    0   1  |   67.57  234 |   67.61  236 |   68.49  219 |   67.70  238  SUMMIT
 233  Chattanooga             =  67.70    4   4   68.87( 271)    0   1  |    0   1  |   67.83  228 |   67.85  231 |   66.82  251 |   66.02  267  SOCON
 234  Montana                 =  67.68    2   6   77.72(  37)    0   1  |    0   1  |   67.46  238 |   68.16  222 |   67.71  235 |   69.10  215  BIG SKY
 235  Tulane                  =  67.67    4   6   66.75( 327)    0   0  |    0   0  |   67.66  233 |   67.61  235 |   67.82  232 |   66.23  263  AMERICAN
 236  Bradley                 =  67.62    2   7   69.98( 234)    0   0  |    0   0  |   67.54  236 |   67.53  238 |   68.13  228 |   68.40  229  MVC
 237  Bethune-Cookman         =  67.61    0   9   83.63(   9)    0   2  |    0   3  |   67.71  230 |   67.64  234 |   67.12  242 |   63.51  304  SWAC
 238  Oral Roberts            =  67.53    3   4   77.38(  40)    0   0  |    0   2  |   67.52  237 |   67.60  237 |   67.43  239 |   67.83  237  SUMMIT
 239  Evansville              =  67.52    5   4   69.70( 249)    0   0  |    0   1  |   67.57  235 |   67.44  239 |   67.51  237 |   67.90  235  MVC
 240  East Carolina           =  67.32    4   5   66.32( 334)    0   0  |    0   0  |   67.34  240 |   67.32  240 |   67.26  240 |   66.27  262  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 241  Jacksonville State      =  67.31    4   6   69.71( 248)    0   1  |    0   1  |   67.27  242 |   67.32  241 |   67.44  238 |   68.49  227  CUSA
 242  Houston Christian       =  67.22    5   3   64.96( 353)    0   0  |    0   0  |   67.28  241 |   67.22  242 |   66.99  245 |   66.80  258  SOUTHLAND
 243  Indiana State           =  67.15    3   5   66.51( 331)    0   0  |    0   0  |   67.08  243 |   67.07  243 |   67.59  236 |   66.82  257  MVC
 244  Northern Colorado       =  67.14    3   5   72.01( 169)    0   1  |    0   1  |   66.90  246 |   67.07  244 |   68.32  224 |   71.22  168  BIG SKY
 245  Northern Arizona        =  66.97    2   6   78.21(  33)    0   1  |    0   1  |   67.06  244 |   66.97  245 |   66.60  257 |   65.02  282  BIG SKY
 246  Lipscomb                =  66.91    3   7   75.92(  59)    0   0  |    0   4  |   66.91  245 |   66.89  246 |   66.99  244 |   68.22  230  ATLANTIC SUN
 247  UC Riverside            =  66.81    2   5   72.44( 155)    0   0  |    0   0  |   66.82  249 |   66.88  248 |   66.64  255 |   66.35  260  BIG WEST
 248  North Carolina A&T      =  66.81    4   2   62.32( 365)    0   0  |    0   0  |   66.89  247 |   66.56  254 |   66.96  247 |   66.10  264  CAA
 249  Charleston Southern     =  66.79    4   6   69.20( 259)    0   0  |    0   0  |   66.78  250 |   66.77  249 |   66.90  248 |   66.89  254  BIG SOUTH
 250  Georgia State           =  66.78    3   6   68.07( 298)    0   0  |    0   0  |   66.85  248 |   66.88  247 |   66.34  262 |   63.16  311  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 251  North Dakota            =  66.67    5   4   70.25( 223)    0   0  |    0   1  |   66.56  252 |   66.68  253 |   67.08  243 |   68.88  217  SUMMIT
 252  Central Michigan        =  66.65    3   5   74.86(  82)    0   0  |    0   1  |   66.69  251 |   66.77  250 |   66.26  263 |   67.62  242  MAC
 253  Longwood                =  66.51    5   4   69.13( 263)    0   0  |    0   0  |   66.50  254 |   66.50  255 |   66.60  256 |   68.63  223  BIG SOUTH
 254  Milwaukee               =  66.51    1   9   80.78(  17)    0   1  |    0   3  |   66.52  253 |   66.71  252 |   66.09  265 |   64.92  285  HORIZON
 255  Bellarmine              =  66.50    5   6   74.50(  91)    0   2  |    0   2  |   66.48  255 |   66.50  256 |   66.58  258 |   68.68  221  ATLANTIC SUN
 256  Wofford                 =  66.49    3   6   73.36( 124)    0   1  |    0   2  |   66.39  257 |   66.47  257 |   66.97  246 |   67.50  243  SOCON
 257  Southern Miss           =  66.44    4   6   70.13( 227)    0   1  |    0   1  |   66.43  256 |   66.42  258 |   66.51  260 |   67.84  236  SUN BELT
 258  Georgia Southern        =  66.27    3   7   69.16( 261)    0   0  |    0   0  |   66.21  258 |   66.28  259 |   66.53  259 |   65.91  272  SUN BELT
 259  Abilene Christian       =  66.14    3   4   71.22( 198)    0   0  |    0   0  |   66.10  259 |   66.09  262 |   66.37  261 |   67.95  234  UAC
 260  UNC Asheville           =  66.13    3   6   71.39( 187)    0   0  |    0   1  |   66.02  260 |   66.02  263 |   66.77  252 |   66.88  255  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 261  Oakland                 =  66.12    1  11   84.24(   7)    0   2  |    0   5  |   65.93  261 |   66.27  260 |   66.67  254 |   68.10  232  HORIZON
 262  Northern Kentucky       =  66.01    4   5   70.11( 229)    0   1  |    0   2  |   65.51  270 |   66.74  251 |   66.82  250 |   69.93  199  HORIZON
 263  Winthrop                =  65.88    1   8   68.06( 299)    0   1  |    0   1  |   65.74  264 |   65.73  268 |   66.75  253 |   64.93  284  BIG SOUTH
 264  Robert Morris           =  65.84    1   8   75.04(  79)    0   0  |    0   1  |   65.68  265 |   65.68  269 |   66.83  249 |   67.32  246  HORIZON
 265  Missouri State          =  65.78    2   4   68.92( 269)    0   0  |    0   0  |   65.58  269 |   66.18  261 |   65.89  268 |   68.19  231  CUSA
 266  Vermont                 =  65.76    2   9   70.85( 207)    0   1  |    0   1  |   65.76  263 |   65.80  266 |   65.68  270 |   63.79  298  AM. EAST
 267  South Dakota            =  65.74    4   7   68.85( 273)    0   1  |    0   1  |   65.61  268 |   65.82  265 |   66.16  264 |   65.49  278  SUMMIT
 268  Purdue Fort Wayne       =  65.71    4   4   65.18( 351)    0   0  |    0   0  |   65.61  267 |   65.87  264 |   65.86  269 |   66.88  256  HORIZON
 269  Northwestern State      =  65.70    2   6   77.29(  42)    0   0  |    0   1  |   65.66  266 |   65.63  270 |   66.01  267 |   65.55  277  SOUTHLAND
 270  Cal State Bakersfield   =  65.68    4   4   68.49( 283)    0   0  |    0   0  |   65.78  262 |   65.77  267 |   65.04  281 |   64.24  292  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 271  Dartmouth               =  65.43    2   5   67.98( 301)    0   0  |    0   0  |   65.39  272 |   65.43  271 |   65.64  271 |   64.10  294  IVY
 272  Sacramento State        =  65.42    0   6   76.80(  50)    0   0  |    0   0  |   65.41  271 |   65.42  272 |   65.46  276 |   63.72  299  BIG WEST
 273  Presbyterian            =  65.23    2   7   74.59(  90)    0   0  |    0   1  |   65.19  273 |   65.16  274 |   65.53  275 |   65.07  281  BIG SOUTH
 274  Marist                  =  65.15    3   6   65.38( 345)    0   0  |    0   0  |   65.10  274 |   65.04  276 |   65.62  272 |   65.60  275  METRO
 275  Omaha                   =  65.12    3   6   75.19(  74)    0   3  |    0   3  |   64.94  276 |   65.30  273 |   65.57  274 |   67.08  250  SUMMIT
 276  Quinnipiac              =  65.04    2   7   68.08( 297)    0   1  |    0   1  |   64.96  275 |   65.03  277 |   65.41  277 |   64.46  290  METRO
 277  Weber State             =  65.01    2   7   74.14( 101)    0   1  |    0   1  |   64.79  279 |   64.97  278 |   66.03  266 |   67.63  241  BIG SKY
 278  Fairfield               =  64.94    6   4   65.73( 342)    0   0  |    0   0  |   64.71  280 |   65.13  275 |   65.57  273 |   68.49  226  METRO
 279  Iona                    =  64.86    5   6   65.37( 346)    0   1  |    0   1  |   64.82  278 |   64.88  279 |   65.01  282 |   66.00  268  METRO
 280  Grambling               =  64.81    3   5   73.63( 116)    0   1  |    0   1  |   64.82  277 |   64.80  280 |   64.74  286 |   65.74  273  SWAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 281  SIU Edwardsville        =  64.62    2   6   71.62( 178)    0   1  |    0   2  |   64.62  281 |   64.45  284 |   64.93  283 |   64.77  287  OVC
 282  Southeast Missouri Stat =  64.59    1   7   75.46(  69)    0   0  |    0   1  |   64.58  282 |   64.49  283 |   64.82  285 |   64.69  289  OVC
 283  Lindenwood              =  64.49    1   7   73.36( 122)    0   1  |    0   2  |   64.53  283 |   64.05  290 |   65.13  280 |   63.59  302  OVC
 284  LSU New Orleans         =  64.47    1   7   73.86( 107)    0   2  |    0   3  |   64.34  287 |   64.34  285 |   65.27  278 |   65.58  276  SOUTHLAND
 285  IU Indianapolis         =  64.46    5   5   68.28( 293)    0   0  |    0   0  |   64.48  284 |   64.50  282 |   64.32  291 |   65.70  274  HORIZON
 286  SE Louisiana            =  64.44    5   5   75.79(  64)    0   1  |    0   3  |   64.30  288 |   64.50  281 |   64.90  284 |   69.75  200  SOUTHLAND
 287  Ball State              =  64.37    2   6   72.09( 166)    0   0  |    0   2  |   64.37  286 |   64.30  286 |   64.54  288 |   63.98  295  MAC
 288  Long Island University  =  64.22    1  10   75.58(  68)    0   0  |    0   0  |   64.20  289 |   64.18  288 |   64.36  290 |   64.93  283  NEC
 289  Nicholls                =  64.21    1   8   72.54( 153)    0   0  |    0   1  |   64.17  291 |   64.18  289 |   64.46  289 |   64.19  293  SOUTHLAND
 290  Lehigh                  =  64.17    4   5   66.51( 330)    0   0  |    0   1  |   64.44  285 |   63.51  296 |   64.26  292 |   64.74  288  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 291  Incarnate Word          =  64.16    0   9   76.97(  47)    0   0  |    0   1  |   64.01  293 |   63.96  292 |   65.21  279 |   63.10  313  SOUTHLAND
 292  Coastal Carolina        =  64.13    3   6   70.74( 212)    0   2  |    0   2  |   63.93  295 |   64.28  287 |   64.69  287 |   65.98  270  SUN BELT
 293  East Texas A&M          =  64.08    3   6   77.23(  46)    0   0  |    0   0  |   64.19  290 |   63.99  291 |   63.74  297 |   67.65  240  SOUTHLAND
 294  Lafayette               =  63.94    3   7   68.52( 282)    0   0  |    0   0  |   63.95  294 |   63.93  293 |   63.90  295 |   61.79  327  PATRIOT
 295  Eastern Kentucky        =  63.88    1   6   74.16( 100)    0   0  |    0   1  |   64.06  292 |   63.55  295 |   63.75  296 |   63.61  301  UAC
 296  UNC Greensboro          =  63.65    2   6   69.44( 255)    0   0  |    0   0  |   63.67  296 |   63.65  294 |   63.54  300 |   62.21  322  SOCON
 297  Louisiana               =  63.42    1   6   73.14( 134)    0   0  |    0   1  |   63.40  297 |   63.33  297 |   63.66  298 |   62.34  319  SUN BELT
 298  UMBC                    =  63.30    4   7   71.46( 183)    0   0  |    0   2  |   63.16  301 |   63.15  302 |   64.15  293 |   67.33  245  AM. EAST
 299  Little Rock             =  63.26    2   6   71.42( 185)    0   0  |    0   0  |   63.27  298 |   63.29  298 |   63.19  302 |   63.02  316  UAC
 300  Prairie View A&M        =  63.19    0   6   87.02(   3)    0   1  |    0   4  |   63.23  300 |   63.19  301 |   63.05  307 |   62.25  320  SWAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 301  New Hampshire           =  63.19    5   5   67.15( 319)    0   0  |    0   0  |   63.23  299 |   63.26  299 |   62.87  308 |   63.22  308  AM. EAST
 302  Kansas City             =  63.02    4   6   68.38( 288)    0   0  |    0   0  |   63.16  302 |   63.11  303 |   62.27  315 |   60.80  339  SUMMIT
 303  Saint Peter's           =  63.00    2   7   68.76( 278)    0   0  |    0   0  |   62.84  305 |   62.78  308 |   64.09  294 |   63.69  300  METRO
 304  Brown                   =  62.95    3   8   65.69( 343)    0   0  |    0   0  |   62.91  303 |   62.93  304 |   63.14  304 |   61.71  328  IVY
 305  Jacksonville            =  62.93    1   7   76.62(  53)    0   2  |    0   2  |   62.90  304 |   62.91  305 |   63.07  306 |   62.16  323  ATLANTIC SUN
 306  Southern Utah           =  62.90    0   9   76.50(  54)    0   1  |    0   1  |   62.83  306 |   62.85  306 |   63.27  301 |   61.94  325  BIG SKY
 307  Sacred Heart            =  62.80    3   5   66.93( 323)    0   0  |    0   0  |   62.73  308 |   62.78  309 |   63.18  303 |   63.91  297  METRO
 308  Alabama A&M             =  62.76    3   4   68.74( 279)    0   0  |    0   0  |   62.74  307 |   62.81  307 |   62.70  310 |   63.52  303  SWAC
 309  Central Connecticut     =  62.74    4   4   68.38( 289)    0   0  |    0   0  |   62.43  310 |   63.24  300 |   63.14  305 |   66.07  265  NEC
 310  Wagner                  =  62.63    0   8   88.26(   2)    0   3  |    0   4  |   62.65  309 |   62.49  312 |   62.79  309 |   63.26  307  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 311  Navy                    =  62.46    4   6   65.78( 341)    0   0  |    0   0  |   62.09  313 |   62.69  310 |   63.63  299 |   67.97  233  PATRIOT
 312  North Alabama           =  62.32    2   4   79.94(  24)    0   1  |    0   1  |   62.42  311 |   62.40  313 |   61.77  321 |   63.11  312  UAC
 313  Stetson                 =  62.20    0   7   86.74(   4)    0   2  |    0   3  |   62.19  312 |   62.17  315 |   62.27  316 |   62.22  321  ATLANTIC SUN
 314  Fairleigh Dickinson     =  62.18    5   4   71.41( 186)    0   1  |    0   1  |   61.92  315 |   62.58  311 |   62.56  311 |   66.34  261  NEC
 315  Mercyhurst              =  62.03    4   6   71.02( 201)    0   0  |    0   2  |   61.99  314 |   61.94  316 |   62.33  314 |   65.17  280  NEC
 316  Morehead State          =  61.77    2   7   70.91( 205)    0   1  |    0   1  |   61.65  317 |   61.65  321 |   62.48  313 |   63.08  315  OVC
 317  Air Force               =  61.72    5   4   65.92( 340)    0   0  |    0   0  |   61.74  316 |   61.69  318 |   61.65  324 |   63.96  296  MOUNTAIN WEST
 318  Hampton                 =  61.67    0   9   73.97( 104)    0   0  |    0   0  |   61.64  319 |   61.65  320 |   61.81  320 |   61.47  333  CAA
 319  Le Moyne                =  61.65    2   8   71.56( 181)    0   1  |    0   2  |   61.63  320 |   61.50  322 |   61.97  317 |   61.57  330  NEC
 320  Cleveland State         =  61.64    3   5   71.59( 180)    0   0  |    0   1  |   61.29  325 |   62.31  314 |   61.91  318 |   64.40  291  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 321  Bryant                  =  61.59    3   7   71.28( 195)    0   0  |    0   0  |   61.65  318 |   61.68  319 |   61.17  328 |   61.41  334  AM. EAST
 322  The Citadel             =  61.51    3   5   70.52( 216)    0   0  |    0   0  |   61.51  321 |   61.48  323 |   61.56  325 |   61.90  326  SOCON
 323  Chicago State           =  61.44    4   8   75.78(  66)    0   1  |    0   2  |   61.50  322 |   61.09  327 |   61.86  319 |   64.81  286  NEC
 324  Southern                =  61.41    0   8   88.53(   1)    0   3  |    0   6  |   61.32  323 |   61.43  324 |   61.75  322 |   63.40  305  SWAC
 325  West Florida            =  61.25    1   7   72.08( 167)    0   0  |    0   1  |   61.31  324 |   61.29  325 |   60.94  333 |   59.20  349  ATLANTIC SUN
 326  North Florida           =  61.12    3   5   71.26( 196)    0   2  |    0   2  |   61.13  326 |   61.12  326 |   61.06  329 |   63.09  314  ATLANTIC SUN
 327  Detroit Mercy           =  61.06    1   8   73.99( 103)    0   1  |    0   2  |   60.45  335 |   61.71  317 |   62.48  312 |   65.34  279  HORIZON
 328  New Haven               =  61.00    3   5   69.16( 262)    0   0  |    0   0  |   61.03  327 |   60.90  328 |   61.04  331 |   62.81  318  NEC
 329  Bucknell                =  60.93    3   9   72.89( 141)    0   1  |    0   1  |   60.86  329 |   60.77  329 |   61.50  326 |   63.30  306  PATRIOT
 330  South Carolina Upstate  =  60.77    3   7   64.98( 352)    0   0  |    0   0  |   60.61  332 |   60.64  332 |   61.67  323 |   61.52  331  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 331  Maine                   =  60.73    4   8   69.08( 265)    0   0  |    0   0  |   60.75  330 |   60.74  330 |   60.59  335 |   61.67  329  AM. EAST
 332  West Georgia            =  60.64    1   6   70.04( 232)    0   0  |    0   0  |   60.50  333 |   60.66  331 |   61.20  327 |   61.30  338  UAC
 333  UTSA                    =  60.57    4   6   68.04( 300)    0   0  |    0   1  |   60.97  328 |   59.86  340 |   60.13  336 |   62.85  317  AMERICAN
 334  Stonehill               =  60.54    2   6   74.68(  88)    0   1  |    0   1  |   60.45  334 |   60.50  334 |   61.04  332 |   62.02  324  NEC
 335  VMI                     =  60.51    4   5   64.55( 358)    0   0  |    0   1  |   60.63  331 |   60.51  333 |   59.98  340 |   58.83  350  SOCON
 336  Manhattan               =  60.39    4   7   65.25( 349)    0   1  |    0   1  |   60.38  336 |   60.06  338 |   61.05  330 |   61.31  336  METRO
 337  Alabama State           =  60.27    1   6   82.29(  12)    0   1  |    0   2  |   60.31  337 |   60.27  336 |   60.11  337 |   63.22  309  SWAC
 338  Binghamton              =  60.16    5   5   66.06( 339)    0   0  |    0   0  |   60.23  338 |   60.21  337 |   59.77  341 |   61.33  335  AM. EAST
 339  Southern Indiana        =  59.96    1   8   69.96( 235)    0   1  |    0   1  |   59.96  340 |   59.95  339 |   59.98  339 |   58.27  352  OVC
 340  Army                    =  59.93    4   6   63.97( 361)    0   1  |    0   1  |   59.99  339 |   59.74  341 |   60.04  338 |   61.31  337  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 341  Mount St. Mary's        =  59.90    3   6   64.81( 356)    0   0  |    0   0  |   59.51  341 |   60.41  335 |   60.62  334 |   63.16  310  METRO
 342  North Carolina Central  =  59.05    0   8   73.43( 120)    0   0  |    0   0  |   59.10  342 |   59.10  343 |   58.72  347 |   55.47  360  MEAC
 343  Norfolk State           =  59.01    1   9   74.76(  85)    0   0  |    0   1  |   58.78  343 |   59.26  342 |   59.57  342 |   60.49  341  MEAC
 344  Niagara                 =  58.84    4   6   64.91( 354)    0   1  |    0   2  |   58.73  345 |   58.82  344 |   59.31  343 |   60.69  340  METRO
 345  UAlbany                 =  58.78    3   8   65.20( 350)    0   0  |    0   0  |   58.76  344 |   58.68  345 |   59.06  344 |   59.89  343  AM. EAST
 346  Texas Southern          =  58.61    0   8   80.30(  21)    0   0  |    0   2  |   58.56  346 |   58.58  346 |   58.86  346 |   59.36  348  SWAC
 347  Eastern Illinois        =  58.54    0   9   83.05(  11)    0   3  |    0   4  |   58.47  347 |   58.42  347 |   59.04  345 |   59.55  345  OVC
 348  South Carolina State    =  58.33    3   6   68.41( 286)    0   0  |    0   0  |   58.41  349 |   58.25  349 |   58.12  350 |   59.41  347  MEAC
 349  Delaware State          =  58.28    2   7   65.31( 348)    0   0  |    0   0  |   58.30  350 |   58.32  348 |   58.09  351 |   55.82  359  MEAC
 350  UL Monroe               =  58.27    0  10   78.54(  32)    0   1  |    0   3  |   58.42  348 |   58.06  351 |   58.00  352 |   55.46  361  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 351  Jackson State           =  58.03    2   7   83.81(   8)    0   2  |    0   4  |   58.13  351 |   58.07  350 |   57.51  354 |   61.48  332  SWAC
 352  Loyola Maryland         =  57.87    1   7   70.99( 202)    0   1  |    0   1  |   57.73  352 |   57.87  352 |   58.51  348 |   59.50  346  PATRIOT
 353  NJIT                    =  57.34    2  10   71.86( 174)    0   0  |    0   0  |   57.16  354 |   57.25  353 |   58.25  349 |   59.69  344  AM. EAST
 354  Western Illinois        =  57.29    1   9   69.18( 260)    0   1  |    0   2  |   57.34  353 |   57.25  354 |   57.15  355 |   53.74  363  OVC
 355  Coppin State            =  57.05    0   9   79.84(  25)    0   0  |    0   0  |   57.13  355 |   57.14  355 |   56.52  356 |   53.05  364  MEAC
 356  Maryland Eastern Shore  =  56.84    0  10   76.48(  55)    0   0  |    0   0  |   56.81  356 |   57.11  356 |   56.50  357 |   56.87  357  MEAC
 357  Holy Cross              =  56.71    1   9   67.32( 315)    0   0  |    0   0  |   56.56  358 |   56.60  358 |   57.56  353 |   57.68  353  PATRIOT
 358  Mississippi Valley Stat =  56.68    0   9   86.62(   5)    0   2  |    0   3  |   56.74  357 |   56.82  357 |   56.18  358 |   50.64  365  SWAC
 359  Gardner-Webb            =  56.18    1   7   72.89( 140)    0   2  |    0   2  |   56.18  359 |   56.22  359 |   56.10  359 |   54.57  362  BIG SOUTH
 360  Morgan State            =  55.59    2   7   63.80( 362)    0   0  |    0   0  |   55.46  360 |   55.82  360 |   55.70  361 |   57.09  356  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 08
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.94]       [  3.95]       [  4.05]       [  3.02]
 361  Rider                   =  55.29    2   9   69.73( 244)    0   2  |    0   3  |   55.17  361 |   55.19  361 |   56.01  360 |   57.56  355  METRO
 362  Canisius                =  54.89    3   7   64.02( 360)    0   0  |    0   0  |   54.71  362 |   54.90  362 |   55.66  362 |   58.56  351  METRO
 363  Florida A&M             =  53.12    0   9   71.36( 190)    0   0  |    0   1  |   52.92  363 |   52.88  363 |   54.40  363 |   57.64  354  SWAC
 364  Alcorn State            =  51.03    0  10   80.63(  18)    0   1  |    0   3  |   50.72  364 |   51.51  364 |   51.51  364 |   56.11  358  SWAC
 365  Arkansas-Pine Bluff     =  47.95    0  10   86.25(   6)    0   2  |    0   7  |   47.28  365 |   48.94  365 |   48.99  365 |   59.99  342  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         86.34     16   Vanderbilt
   2  BIG 12                      86.22     16   Houston
   3  BIG TEN                     85.27     18   Illinois
   4  BIG EAST                    84.05     11   St. John's
   5  ACC                         83.62     18   Duke
   6  PAC-12                      81.02      9   Utah State
   7  A10                         76.36     14   Saint Louis
   8  MOUNTAIN WEST               74.94     10   New Mexico
   9  WCC                         74.56     10   Saint Mary's
  10  AMERICAN                    73.70     13   Wichita State
  11  MVC                         72.37     11   Murray State
  12  CUSA                        70.95     10   Sam Houston
  13  MAC                         70.52     12   Akron
  14  BIG WEST                    70.27     12   UC Santa Barbara
  15  CAA                         69.52     13   UNC Wilmington
  16  IVY                         69.27      8   Yale
  17  SOUTHLAND                   68.53     12   McNeese
  18  BIG SKY                     68.42     11   Montana State
  19  SUN BELT                    68.18     14   Arkansas State
  20  SOCON                       67.59     11   Furman
  21  SUMMIT                      67.54      8   St. Thomas
  22  HORIZON                     66.83     12   Wright State
  23  BIG SOUTH                   66.44      9   High Point
  24  UAC                         66.29      9   Central Arkansas
  25  ATLANTIC SUN                64.91      8   Queens University
  26  OVC                         63.84      9   UT Martin
  27  PATRIOT                     63.31     10   Colgate
  28  METRO                       62.84     13   Siena
  29  AM. EAST                    62.07      9   UMass Lowell
  30  NEC                         62.05      9   Long Island University
  31  MEAC                        59.26      8   Howard
  32  SWAC                        58.79     12   Bethune-Cookman
```
