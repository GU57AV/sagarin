# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-11-28. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 November 28 Saturday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 4.36 = 9.4 points. The chance of winning is about
NORMDIST(margin / 11.4): favoured by 9.4, the home team wins 79% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
   1  Illinois                = 101.06    7   1   69.72( 242)    1   1  |    1   1  |  101.40    1 |  100.67    1 |  100.33    1 |   93.13    5  BIG TEN
   2  Houston                 =  95.65    7   0   76.21(  71)    2   0  |    2   0  |   95.73    2 |   95.74    2 |   95.12    2 |   94.99    2  BIG 12
   3  Duke                    =  94.77    5   2   75.76(  85)    1   2  |    1   2  |   94.93    3 |   94.41    3 |   94.75    3 |   93.34    4  ACC
   4  Arizona                 =  93.88    7   1   80.83(  23)    1   1  |    3   1  |   93.84    4 |   93.85    4 |   94.11    4 |   95.06    1  BIG 12
   5  Vanderbilt              =  93.46    8   0   68.10( 293)    0   0  |    1   0  |   93.54    5 |   93.51    5 |   93.03    5 |   91.29    7  SEC
   6  Florida                 =  92.31    7   1   79.62(  31)    1   1  |    3   1  |   92.34    6 |   92.33    7 |   92.12    6 |   94.45    3  SEC
   7  St. John's              =  91.80    7   1   73.59( 128)    1   1  |    1   1  |   91.88    7 |   91.67    8 |   91.67    7 |   90.22   12  BIG EAST
   8  UConn                   =  91.45    4   2   82.80(  15)    1   2  |    2   2  |   91.49    8 |   91.54    9 |   91.10    9 |   90.35   11  BIG EAST
   9  Michigan                =  91.43    4   4   80.19(  28)    0   2  |    1   2  |   91.00   12 |   92.44    6 |   91.39    8 |   90.72    9  BIG TEN
  10  Utah State              =  91.28    7   0   67.75( 301)    0   0  |    1   0  |   91.45    9 |   91.12   11 |   90.86   11 |   87.81   21  PAC-12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
  11  Kansas                  =  91.18    7   1   76.66(  68)    0   1  |    1   1  |   91.30   10 |   91.30   10 |   90.46   13 |   89.50   16  BIG 12
  12  Gonzaga                 =  91.05    5   2   78.76(  37)    0   0  |    2   1  |   91.17   11 |   90.82   13 |   90.90   10 |   88.58   18  PAC-12
  13  Michigan State          =  90.76    6   1   74.73( 106)    1   0  |    2   1  |   90.79   13 |   90.87   12 |   90.46   14 |   91.33    6  BIG TEN
  14  Miami                   =  90.36    7   2   69.29( 255)    2   1  |    2   2  |   90.52   14 |   89.99   19 |   90.37   15 |   86.56   25  ACC
  15  Louisville              =  90.34    7   1   78.81(  36)    2   0  |    3   0  |   90.21   17 |   90.53   14 |   90.51   12 |   91.20    8  ACC
  16  UCLA                    =  90.17    7   1   69.00( 260)    1   1  |    1   1  |   90.41   15 |   90.08   18 |   89.31   20 |   87.22   24  BIG TEN
  17  Nebraska                =  90.17    7   0   68.04( 296)    0   0  |    0   0  |   90.22   16 |   90.25   15 |   89.78   16 |   89.90   14  BIG TEN
  18  Virginia                =  90.10    9   0   70.92( 204)    0   0  |    2   0  |   90.17   18 |   90.10   17 |   89.75   17 |   90.22   13  ACC
  19  Texas Tech              =  90.09    7   1   72.84( 154)    1   1  |    2   1  |   90.16   19 |   90.12   16 |   89.71   18 |   89.54   15  BIG 12
  20  Iowa State              =  89.23    4   3   75.02(  95)    0   1  |    1   2  |   89.18   20 |   89.14   20 |   89.61   19 |   88.87   17  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
  21  Iowa                    =  89.14    5   2   69.07( 259)    0   0  |    0   0  |   89.16   21 |   89.12   21 |   89.11   21 |   85.09   30  BIG TEN
  22  Alabama                 =  88.97    6   2   75.06(  93)    0   1  |    0   2  |   89.01   22 |   88.95   22 |   88.82   22 |   87.97   20  SEC
  23  Texas                   =  88.51    8   0   65.15( 343)    1   0  |    2   0  |   88.63   23 |   88.58   23 |   87.85   26 |   87.71   22  SEC
  24  BYU                     =  88.33    7   1   74.04( 118)    0   0  |    1   1  |   88.36   24 |   88.43   24 |   88.00   23 |   88.22   19  BIG 12
  25  Saint Mary's            =  88.15    6   2   77.19(  60)    1   1  |    2   1  |   88.23   25 |   88.12   25 |   87.89   25 |   85.54   27  WCC
  26  Tennessee               =  87.94    7   1   74.08( 117)    2   1  |    2   1  |   87.92   26 |   87.93   26 |   88.00   24 |   90.36   10  SEC
  27  Texas A&M               =  87.59    7   1   70.85( 210)    0   0  |    3   0  |   87.71   27 |   87.68   27 |   86.85   29 |   85.36   29  SEC
  28  Purdue                  =  86.98    4   4   72.91( 152)    0   1  |    0   1  |   86.93   29 |   86.86   28 |   87.44   27 |   84.52   35  BIG TEN
  29  USC                     =  86.84    7   1   71.46( 189)    0   1  |    0   1  |   87.27   28 |   86.17   34 |   86.21   31 |   82.64   55  BIG TEN
  30  Arkansas                =  86.83    4   3   71.26( 194)    0   2  |    0   3  |   86.76   30 |   86.84   29 |   87.09   28 |   85.84   26  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
  31  Ole Miss                =  86.66    6   1   70.87( 208)    1   1  |    1   1  |   86.75   31 |   86.81   30 |   85.96   32 |   83.20   47  SEC
  32  Indiana                 =  86.50    8   0   68.87( 264)    0   0  |    1   0  |   86.53   32 |   86.46   31 |   86.42   30 |   87.36   23  BIG TEN
  33  LSU                     =  86.31    8   0   68.26( 289)    1   0  |    1   0  |   86.45   34 |   86.46   32 |   85.40   37 |   85.47   28  SEC
  34  Baylor                  =  86.22    5   3   74.84( 101)    1   2  |    1   3  |   86.30   35 |   86.35   33 |   85.62   33 |   82.82   52  BIG 12
  35  Missouri                =  86.13    7   1   60.80( 364)    0   0  |    1   1  |   86.52   33 |   85.55   37 |   85.53   36 |   81.74   61  SEC
  36  TCU                     =  85.88    6   2   72.22( 168)    1   0  |    2   1  |   85.94   36 |   85.89   35 |   85.60   34 |   83.80   40  BIG 12
  37  West Virginia           =  85.49    5   2   77.60(  52)    0   2  |    2   2  |   85.57   38 |   85.57   36 |   84.97   43 |   83.52   43  BIG 12
  38  Ohio State              =  85.42    4   3   73.57( 130)    0   3  |    0   3  |   85.40   40 |   85.39   39 |   85.59   35 |   84.33   36  BIG TEN
  39  Auburn                  =  85.42    4   3   75.02(  96)    0   1  |    0   2  |   85.44   39 |   85.45   38 |   85.27   39 |   82.74   54  SEC
  40  North Carolina          =  85.34    5   2   70.98( 202)    0   0  |    0   2  |   85.33   41 |   85.33   40 |   85.35   38 |   83.97   37  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
  41  Saint Louis             =  85.30    4   3   77.36(  55)    0   1  |    1   1  |   85.70   37 |   84.40   43 |   85.21   40 |   83.69   41  A10
  42  Cincinnati              =  85.25    7   1   71.48( 186)    0   0  |    1   1  |   85.29   42 |   85.28   41 |   85.00   42 |   84.90   32  BIG 12
  43  NC State                =  85.16    7   1   67.19( 317)    0   0  |    0   0  |   85.17   43 |   85.15   42 |   85.11   41 |   84.79   34  ACC
  44  Oklahoma State          =  84.66    5   2   71.39( 191)    0   0  |    0   2  |   85.02   44 |   84.15   44 |   84.05   45 |   80.31   73  BIG 12
  45  Marquette               =  84.07    4   4   74.10( 116)    0   2  |    0   4  |   84.43   45 |   83.56   48 |   83.47   49 |   77.61   91  BIG EAST
  46  San Diego State         =  84.01    6   2   74.01( 121)    0   2  |    0   2  |   84.07   46 |   84.01   45 |   83.72   47 |   82.90   51  PAC-12
  47  Florida State           =  83.87    6   1   64.36( 353)    0   1  |    0   1  |   83.93   47 |   83.92   46 |   83.52   48 |   81.38   64  ACC
  48  Wisconsin               =  83.63    5   2   66.77( 323)    0   0  |    0   0  |   83.61   48 |   83.38   50 |   84.18   44 |   83.93   39  BIG TEN
  49  Georgia                 =  83.61    6   2   70.71( 213)    0   0  |    1   1  |   83.58   50 |   83.57   47 |   83.86   46 |   84.83   33  SEC
  50  Minnesota               =  83.45    7   1   71.33( 192)    0   0  |    2   0  |   83.59   49 |   83.51   49 |   82.75   53 |   82.10   58  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
  51  Pittsburgh              =  83.27    8   0   73.34( 140)    0   0  |    0   0  |   83.35   52 |   83.38   51 |   82.76   52 |   83.30   45  ACC
  52  Creighton               =  83.15    7   2   80.52(  26)    3   1  |    4   1  |   83.40   51 |   82.48   57 |   83.37   50 |   83.94   38  BIG EAST
  53  Seton Hall              =  83.02    7   1   72.02( 170)    0   1  |    2   1  |   83.01   53 |   82.96   52 |   83.14   51 |   84.91   31  BIG EAST
  54  Grand Canyon            =  82.70    6   0   66.12( 332)    0   0  |    1   0  |   82.78   54 |   82.67   54 |   82.45   55 |   83.00   49  MOUNTAIN WEST
  55  New Mexico              =  82.60    4   2   66.48( 329)    0   0  |    0   0  |   82.67   55 |   82.71   53 |   82.12   57 |   81.52   63  MOUNTAIN WEST
  56  Villanova               =  82.42    5   3   71.47( 187)    1   1  |    1   1  |   82.38   56 |   82.48   56 |   82.46   54 |   82.94   50  BIG EAST
  57  DePaul                  =  82.24    6   1   71.75( 178)    0   0  |    1   0  |   82.30   57 |   82.35   58 |   81.80   62 |   80.64   69  BIG EAST
  58  Virginia Tech           =  82.24    7   1   69.71( 243)    1   0  |    1   1  |   82.25   58 |   82.54   55 |   81.64   63 |   83.10   48  ACC
  59  VCU                     =  81.98    5   2   76.12(  74)    0   0  |    0   0  |   81.96   61 |   81.96   60 |   82.10   58 |   83.26   46  A10
  60  South Florida           =  81.94    4   3   68.71( 271)    0   0  |    0   0  |   81.92   62 |   81.93   61 |   82.03   59 |   79.65   76  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
  61  SMU                     =  81.93    6   2   64.70( 350)    0   1  |    0   2  |   82.00   59 |   81.74   65 |   82.00   60 |   82.47   56  ACC
  62  Wichita State           =  81.90    6   1   74.78( 103)    0   0  |    0   1  |   81.98   60 |   81.77   64 |   81.84   61 |   82.18   57  AMERICAN
  63  Kentucky                =  81.89    4   3   70.92( 205)    0   1  |    0   2  |   81.84   65 |   81.78   63 |   82.34   56 |   83.36   44  SEC
  64  Nevada                  =  81.84    5   2   74.78( 104)    1   0  |    1   0  |   81.88   63 |   81.89   62 |   81.59   65 |   80.91   67  MOUNTAIN WEST
  65  Xavier                  =  81.77    6   2   71.96( 172)    0   2  |    1   2  |   81.86   64 |   82.02   59 |   80.93   68 |   79.92   75  BIG EAST
  66  Santa Clara             =  81.46    7   2   72.44( 160)    0   0  |    0   0  |   81.43   68 |   81.46   66 |   81.60   64 |   83.56   42  WCC
  67  California              =  81.44    5   2   71.16( 195)    0   1  |    1   2  |   81.45   67 |   81.35   68 |   81.56   66 |   80.47   72  ACC
  68  Notre Dame              =  81.33    8   1   68.22( 290)    0   1  |    1   1  |   81.41   69 |   81.40   67 |   80.83   72 |   81.94   60  ACC
  69  Providence              =  81.31    5   3   76.00(  76)    0   3  |    0   3  |   81.34   70 |   81.34   69 |   81.15   67 |   81.04   66  BIG EAST
  70  George Washington       =  81.18    5   2   64.99( 348)    0   0  |    0   0  |   81.46   66 |   80.70   73 |   80.87   70 |   77.03   98  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
  71  Butler                  =  81.07    5   3   68.43( 284)    0   1  |    0   1  |   81.08   71 |   81.14   70 |   80.92   69 |   78.16   84  BIG EAST
  72  Boise State             =  80.97    5   2   72.25( 166)    0   1  |    0   1  |   80.94   72 |   81.12   71 |   80.85   71 |   80.77   68  PAC-12
  73  Wake Forest             =  80.87    6   2   68.62( 274)    0   1  |    0   1  |   80.89   73 |   80.85   72 |   80.81   73 |   80.57   70  ACC
  74  Oregon                  =  80.56    4   3   74.84( 102)    0   2  |    0   2  |   80.62   74 |   80.61   74 |   80.17   77 |   77.67   90  BIG TEN
  75  Washington              =  80.34    4   2   72.29( 165)    0   1  |    0   1  |   80.29   75 |   80.25   75 |   80.72   74 |   81.96   59  BIG TEN
  76  High Point              =  79.97    8   0   68.45( 283)    0   0  |    1   0  |   80.06   76 |   79.97   76 |   79.61   79 |   82.78   53  BIG SOUTH
  77  UCF                     =  79.93    5   3   72.99( 149)    0   1  |    1   1  |   79.86   78 |   79.89   77 |   80.34   76 |   80.51   71  BIG 12
  78  Clemson                 =  79.89    4   4   69.76( 241)    0   0  |    0   1  |   79.80   80 |   79.83   79 |   80.38   75 |   79.54   78  ACC
  79  Arizona State           =  79.79    5   2   67.51( 307)    0   0  |    0   1  |   79.81   79 |   79.86   78 |   79.59   80 |   79.21   79  BIG 12
  80  Murray State            =  79.69    6   1   67.19( 316)    0   0  |    1   1  |   79.78   81 |   79.81   80 |   79.04   87 |   77.69   89  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
  81  Memphis                 =  79.67    6   1   81.66(  19)    2   1  |    2   1  |   79.88   77 |   79.46   84 |   79.19   83 |   81.67   62  AMERICAN
  82  Mississippi State       =  79.60    5   3   73.58( 129)    0   0  |    0   0  |   79.73   82 |   79.70   81 |   78.88   89 |   77.26   95  SEC
  83  Wyoming                 =  79.55    4   2   72.94( 151)    0   0  |    0   1  |   79.61   83 |   79.63   82 |   79.16   84 |   77.54   93  MOUNTAIN WEST
  84  Georgetown              =  79.39    6   2   68.98( 261)    0   2  |    0   2  |   79.37   86 |   79.47   83 |   79.30   81 |   80.15   74  BIG EAST
  85  Rutgers                 =  79.37    5   2   66.29( 330)    0   1  |    0   1  |   79.44   85 |   79.44   85 |   78.93   88 |   76.30  104  BIG TEN
  86  Syracuse                =  79.21    5   2   65.82( 339)    0   1  |    0   2  |   79.50   84 |   78.60   90 |   79.06   86 |   78.87   81  ACC
  87  Oklahoma                =  79.09    5   2   64.13( 357)    0   0  |    1   0  |   78.87   90 |   79.14   86 |   79.90   78 |   81.23   65  SEC
  88  Stanford                =  79.06    5   3   71.30( 193)    0   0  |    0   1  |   79.06   87 |   78.99   88 |   79.23   82 |   79.07   80  ACC
  89  George Mason            =  79.04    7   1   62.23( 363)    0   0  |    0   0  |   79.03   89 |   79.02   87 |   79.13   85 |   76.93  101  A10
  90  Oregon State            =  78.89    8   0   66.05( 335)    0   0  |    0   0  |   79.05   88 |   78.95   89 |   78.09   94 |   77.74   88  PAC-12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
  91  Illinois State          =  78.49    2   4   80.23(  27)    0   1  |    0   2  |   78.50   92 |   78.50   91 |   78.45   90 |   76.07  106  MVC
  92  South Carolina          =  78.48    6   1   64.30( 354)    0   0  |    0   1  |   78.53   91 |   78.44   92 |   78.35   92 |   78.40   82  SEC
  93  Colorado                =  78.43    3   4   75.46(  89)    0   0  |    0   1  |   78.45   93 |   78.42   93 |   78.39   91 |   77.17   96  BIG 12
  94  Davidson                =  78.21    5   2   69.40( 254)    0   0  |    0   0  |   78.31   94 |   78.01   95 |   78.12   93 |   75.67  113  A10
  95  Wright State            =  78.16    5   2   72.65( 156)    0   0  |    0   0  |   78.30   95 |   78.29   94 |   77.27   99 |   75.81  111  HORIZON
  96  Tulsa                   =  77.85    3   3   72.39( 163)    0   0  |    0   0  |   77.85   97 |   77.80   96 |   77.93   95 |   78.08   85  AMERICAN
  97  Maryland                =  77.76    3   5   75.51(  87)    0   1  |    0   3  |   77.98   96 |   77.39  101 |   77.50   96 |   73.35  143  BIG TEN
  98  UC Santa Barbara        =  77.62    5   0   67.41( 310)    0   0  |    0   0  |   77.72   98 |   77.66   97 |   77.13  102 |   76.27  105  BIG WEST
  99  Miami (OH)              =  77.54    5   0   68.70( 272)    0   0  |    0   0  |   77.57   99 |   77.53   98 |   77.45   97 |   79.57   77  MAC
 100  McNeese                 =  77.32    2   2   74.55( 108)    0   0  |    0   0  |   77.27  100 |   77.48   99 |   77.24  101 |   78.01   87  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 101  Akron                   =  77.20    3   3   70.21( 227)    0   0  |    0   0  |   77.20  101 |   77.08  104 |   77.44   98 |   75.91  109  MAC
 102  Colorado State          =  77.13    5   3   73.26( 142)    0   1  |    0   1  |   77.00  103 |   77.38  102 |   77.24  100 |   78.01   86  PAC-12
 103  Sam Houston             =  76.95    2   4   85.46(   9)    0   2  |    0   2  |   77.04  102 |   76.82  105 |   76.78  104 |   75.29  116  CUSA
 104  Northwestern            =  76.78    5   3   68.67( 273)    0   0  |    0   0  |   76.58  105 |   77.17  103 |   76.95  103 |   78.36   83  BIG TEN
 105  St. Bonaventure         =  76.74    7   1   67.51( 308)    0   0  |    0   0  |   76.79  104 |   76.73  106 |   76.52  105 |   76.68  103  A10
 106  Seattle U               =  76.38    5   3   68.75( 270)    0   0  |    0   0  |   75.97  110 |   77.43  100 |   76.23  106 |   74.36  122  WCC
 107  Boston College          =  76.17    7   1   66.01( 336)    0   0  |    0   1  |   76.23  106 |   76.22  107 |   75.79  110 |   77.01   99  ACC
 108  Texas State             =  76.03    8   0   66.61( 326)    0   0  |    0   0  |   76.20  107 |   75.96  110 |   75.44  114 |   74.26  125  PAC-12
 109  Rhode Island            =  76.02    6   1   64.08( 358)    0   0  |    0   0  |   76.12  108 |   75.97  109 |   75.64  111 |   75.33  115  A10
 110  UNLV                    =  75.99    5   3   73.37( 137)    0   1  |    0   2  |   75.96  111 |   75.95  111 |   76.15  107 |   76.97  100  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 111  Penn State              =  75.96    6   2   66.48( 328)    0   0  |    0   0  |   76.03  109 |   76.01  108 |   75.56  113 |   75.79  112  BIG TEN
 112  Belmont                 =  75.80    3   3   71.53( 184)    0   0  |    0   0  |   75.72  112 |   75.82  112 |   76.12  108 |   76.84  102  MVC
 113  Stephen F. Austin       =  75.66    4   1   70.28( 226)    0   0  |    0   0  |   75.62  113 |   75.65  114 |   75.85  109 |   77.56   92  SOUTHLAND
 114  Utah Valley             =  75.55    4   2   72.42( 162)    0   0  |    0   0  |   75.51  115 |   75.75  113 |   75.34  117 |   77.26   94  BIG WEST
 115  Montana State           =  75.49    2   4   80.99(  22)    0   2  |    0   2  |   75.53  114 |   75.53  115 |   75.24  118 |   73.57  142  BIG SKY
 116  Washington State        =  75.47    3   4   76.76(  66)    0   1  |    0   1  |   75.47  116 |   75.40  117 |   75.63  112 |   74.23  126  PAC-12
 117  UC Irvine               =  75.39    2   3   75.19(  92)    0   0  |    0   0  |   75.37  117 |   75.44  116 |   75.37  115 |   74.02  133  BIG WEST
 118  Western Kentucky        =  75.18    3   3   78.19(  43)    0   1  |    0   1  |   75.29  119 |   75.15  118 |   74.76  123 |   73.58  141  CUSA
 119  Kansas State            =  75.16    3   5   76.17(  72)    0   3  |    0   3  |   75.29  118 |   74.89  120 |   75.12  119 |   75.25  117  BIG 12
 120  Pacific                 =  74.95    5   2   67.34( 311)    0   0  |    0   0  |   74.93  120 |   74.97  119 |   74.96  121 |   75.01  118  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 121  Dayton                  =  74.84    3   4   68.06( 294)    0   0  |    0   1  |   74.71  123 |   74.84  121 |   75.37  116 |   74.77  119  A10
 122  Saint Joseph's          =  74.81    6   1   67.66( 304)    0   0  |    0   0  |   74.79  121 |   74.78  122 |   74.97  120 |   77.09   97  A10
 123  St. Thomas              =  74.70    4   6   70.89( 207)    0   0  |    0   1  |   74.78  122 |   74.43  124 |   74.85  122 |   71.12  170  SUMMIT
 124  Charlotte               =  74.66    5   2   72.57( 158)    0   0  |    0   0  |   74.69  124 |   74.69  123 |   74.46  124 |   74.55  120  AMERICAN
 125  UNC Wilmington          =  74.21    6   1   68.13( 292)    0   0  |    0   0  |   74.21  125 |   74.22  125 |   74.20  126 |   76.02  108  CAA
 126  Yale                    =  74.01    4   4   75.03(  94)    0   0  |    0   1  |   73.94  126 |   73.96  126 |   74.39  125 |   76.05  107  IVY
 127  Furman                  =  73.76    6   1   68.82( 268)    0   0  |    0   0  |   73.81  127 |   73.83  127 |   73.45  133 |   74.17  128  SOCON
 128  Florida Atlantic        =  73.64    4   1   67.91( 298)    0   0  |    0   0  |   73.60  128 |   73.61  128 |   73.88  127 |   75.87  110  AMERICAN
 129  Liberty                 =  73.55    4   4   73.11( 147)    0   0  |    0   0  |   73.54  129 |   73.49  129 |   73.74  128 |   73.74  139  CUSA
 130  UIC                     =  73.48    3   3   68.51( 281)    0   1  |    0   1  |   73.48  130 |   73.42  130 |   73.57  130 |   74.02  132  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 131  Cal State Fullerton     =  73.43    3   2   78.13(  45)    0   1  |    0   2  |   73.45  131 |   73.41  131 |   73.36  135 |   73.23  147  BIG WEST
 132  Duquesne                =  73.38    5   2   67.94( 297)    0   0  |    0   0  |   73.37  132 |   73.36  132 |   73.49  131 |   75.40  114  A10
 133  UAB                     =  73.23    4   3   70.11( 231)    0   0  |    0   0  |   73.19  133 |   73.14  135 |   73.59  129 |   74.08  131  AMERICAN
 134  Utah                    =  73.12    3   3   68.85( 266)    0   0  |    0   1  |   73.08  136 |   73.10  136 |   73.37  134 |   73.99  135  BIG 12
 135  Marshall                =  73.11    4   4   69.79( 240)    0   0  |    0   2  |   73.17  135 |   73.16  134 |   72.76  142 |   70.56  184  SUN BELT
 136  Fordham                 =  73.05    6   2   67.86( 299)    0   1  |    0   1  |   73.01  138 |   73.17  133 |   73.01  137 |   74.31  124  A10
 137  Richmond                =  73.04    5   3   70.33( 223)    0   0  |    0   0  |   73.18  134 |   72.94  141 |   72.65  149 |   73.72  140  A10
 138  Fresno State            =  73.02    4   2   67.10( 319)    0   0  |    0   0  |   72.94  140 |   72.96  139 |   73.46  132 |   74.09  130  PAC-12
 139  App State               =  73.00    4   3   76.24(  70)    0   0  |    0   1  |   73.05  137 |   73.05  137 |   72.67  148 |   73.24  146  SUN BELT
 140  James Madison           =  72.92    4   2   71.59( 183)    0   0  |    0   0  |   73.00  139 |   72.83  146 |   72.73  143 |   71.87  160  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 141  North Texas             =  72.90    3   3   73.81( 126)    0   0  |    0   0  |   72.89  142 |   72.95  140 |   72.85  138 |   74.01  134  AMERICAN
 142  Central Arkansas        =  72.88    3   3   77.94(  48)    0   0  |    0   3  |   72.93  141 |   72.88  142 |   72.68  147 |   72.82  152  UAC
 143  Arkansas State          =  72.85    5   2   68.29( 287)    0   1  |    0   1  |   72.74  145 |   73.00  138 |   73.05  136 |   73.95  136  SUN BELT
 144  Toledo                  =  72.78    3   4   74.95(  98)    0   1  |    0   1  |   72.75  144 |   72.86  144 |   72.77  141 |   72.98  149  MAC
 145  Towson                  =  72.76    5   4   69.53( 248)    0   0  |    0   0  |   72.71  147 |   72.86  143 |   72.78  140 |   72.11  156  CAA
 146  Portland State          =  72.73    3   4   78.16(  44)    0   1  |    0   1  |   72.67  149 |   72.84  145 |   72.82  139 |   73.26  145  BIG SKY
 147  Valparaiso              =  72.71    4   2   70.38( 221)    0   0  |    1   0  |   72.78  143 |   72.66  147 |   72.53  151 |   73.92  137  MVC
 148  Kennesaw State          =  72.64    3   3   68.86( 265)    0   1  |    0   1  |   72.71  146 |   72.45  151 |   72.71  144 |   72.02  158  CUSA
 149  Columbia                =  72.51    5   2   64.24( 356)    0   0  |    0   0  |   72.70  148 |   72.03  156 |   72.60  150 |   71.45  162  IVY
 150  Southern Illinois       =  72.50    2   5   69.52( 249)    0   0  |    0   0  |   72.47  150 |   72.45  150 |   72.69  146 |   70.17  197  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 151  William & Mary          =  72.47    4   2   70.55( 215)    0   1  |    0   1  |   72.44  152 |   72.55  148 |   72.46  153 |   74.22  127  CAA
 152  Loyola Marymount        =  72.46    4   4   68.27( 288)    0   0  |    0   0  |   72.39  153 |   72.49  149 |   72.70  145 |   71.27  167  WCC
 153  San Diego               =  72.36    6   1   67.57( 306)    0   0  |    0   0  |   72.44  151 |   72.23  153 |   72.27  155 |   73.31  144  WCC
 154  Charleston              =  72.33    3   2   70.50( 218)    0   0  |    0   0  |   72.35  154 |   72.35  152 |   72.21  157 |   72.09  157  CAA
 155  San Francisco           =  72.20    5   3   67.81( 300)    0   0  |    0   0  |   72.18  156 |   72.22  154 |   72.25  156 |   73.85  138  WCC
 156  Hawai'i                 =  72.11    3   2   67.75( 302)    0   0  |    0   0  |   72.02  157 |   72.11  155 |   72.53  152 |   74.32  123  MOUNTAIN WEST
 157  Lamar                   =  72.10    2   2   69.57( 247)    0   0  |    0   0  |   72.28  155 |   71.72  161 |   72.02  159 |   69.07  219  SOUTHLAND
 158  UT Arlington            =  71.97    4   2   69.48( 251)    0   0  |    0   0  |   71.96  158 |   71.97  158 |   71.95  160 |   72.85  150  UAC
 159  Northern Iowa           =  71.86    3   5   72.42( 161)    0   1  |    0   1  |   71.69  161 |   72.01  157 |   72.31  154 |   74.52  121  MVC
 160  UTEP                    =  71.81    6   1   65.13( 344)    0   0  |    0   0  |   71.79  159 |   71.83  159 |   71.82  161 |   71.04  171  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 161  UT Rio Grande Valley    =  71.80    2   3   72.95( 150)    0   0  |    0   0  |   71.77  160 |   71.75  160 |   72.05  158 |   72.68  153  SOUTHLAND
 162  Pennsylvania            =  71.60    4   4   70.19( 228)    0   1  |    0   1  |   71.58  164 |   71.59  162 |   71.71  162 |   71.96  159  IVY
 163  UT Martin               =  71.58    3   3   72.88( 153)    0   0  |    0   0  |   71.67  162 |   71.54  163 |   71.27  166 |   69.64  204  OVC
 164  San José State          =  71.50    5   3   68.52( 280)    0   0  |    0   0  |   71.58  163 |   71.25  164 |   71.64  163 |   71.52  161  MOUNTAIN WEST
 165  Tennessee Tech          =  71.22    5   2   70.72( 212)    0   0  |    0   1  |   71.39  165 |   70.93  171 |   70.99  172 |   68.06  237  SOCON
 166  East Tennessee State    =  71.18    2   4   73.30( 141)    0   0  |    0   1  |   71.21  166 |   71.21  165 |   70.97  173 |   70.48  187  SOCON
 167  Siena                   =  71.09    5   3   71.06( 199)    0   1  |    0   1  |   71.04  169 |   71.16  166 |   71.15  167 |   72.44  155  METRO
 168  Massachusetts           =  71.09    3   2   65.59( 340)    0   0  |    0   0  |   71.11  167 |   71.11  167 |   70.96  174 |   70.13  198  MAC
 169  Georgia Tech            =  71.07    6   2   60.64( 365)    0   0  |    0   1  |   71.06  168 |   71.08  168 |   71.08  170 |   72.84  151  ACC
 170  Cornell                 =  71.05    3   3   68.48( 282)    0   0  |    0   0  |   71.02  170 |   70.91  172 |   71.45  164 |   70.89  173  IVY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 171  Middle Tennessee        =  70.95    5   2   70.07( 232)    0   1  |    0   1  |   70.89  172 |   70.91  173 |   71.31  165 |   74.13  129  CUSA
 172  Campbell                =  70.90    3   4   76.01(  75)    0   0  |    0   1  |   70.86  174 |   70.87  174 |   71.14  168 |   71.19  169  CAA
 173  Old Dominion            =  70.87    5   2   68.55( 278)    0   1  |    0   1  |   70.96  171 |   70.96  169 |   70.34  186 |   70.59  183  SUN BELT
 174  Austin Peay             =  70.85    0   4   77.27(  58)    0   0  |    0   0  |   70.86  173 |   70.84  175 |   70.85  175 |   68.64  226  UAC
 175  Drake                   =  70.81    4   3   67.48( 309)    0   0  |    0   0  |   70.76  176 |   70.80  176 |   71.02  171 |   70.83  175  MVC
 176  Temple                  =  70.79    3   4   70.13( 229)    0   0  |    0   0  |   70.64  177 |   70.94  170 |   71.13  169 |   71.32  163  AMERICAN
 177  Loyola Chicago          =  70.60    4   3   69.82( 238)    0   0  |    0   0  |   70.77  175 |   70.45  183 |   70.18  190 |   69.36  213  A10
 178  Howard                  =  70.58    3   3   71.41( 190)    0   0  |    0   0  |   70.56  179 |   70.59  177 |   70.66  180 |   70.88  174  MEAC
 179  Cal State Northridge    =  70.56    1   4   74.24( 112)    0   0  |    0   0  |   70.55  180 |   70.47  182 |   70.82  177 |   68.97  222  BIG WEST
 180  Idaho                   =  70.56    1   4   75.02(  97)    0   0  |    0   0  |   70.51  181 |   70.54  179 |   70.84  176 |   70.35  190  BIG SKY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 181  Florida International   =  70.49    4   2   66.26( 331)    0   0  |    0   0  |   70.48  182 |   70.50  180 |   70.48  183 |   71.25  168  CUSA
 182  Eastern Washington      =  70.48    1   5   81.05(  21)    0   0  |    0   0  |   70.47  184 |   70.47  181 |   70.53  181 |   70.52  186  BIG SKY
 183  Rice                    =  70.46    5   2   72.01( 171)    0   0  |    0   0  |   70.47  183 |   70.42  185 |   70.49  182 |   72.67  154  AMERICAN
 184  Western Michigan        =  70.43    4   1   68.59( 275)    0   0  |    0   0  |   70.58  178 |   70.40  186 |   69.85  196 |   69.39  212  MAC
 185  UC San Diego            =  70.43    3   3   71.61( 182)    0   1  |    0   1  |   70.37  185 |   70.43  184 |   70.67  179 |   73.21  148  BIG WEST
 186  Merrimack               =  70.21    3   4   70.54( 216)    0   1  |    0   1  |   70.12  190 |   70.16  190 |   70.72  178 |   69.53  206  METRO
 187  Texas A&M-Corpus Christ =  70.20    1   5   78.01(  47)    0   0  |    0   1  |   70.19  188 |   70.16  189 |   70.28  187 |   69.28  216  SOUTHLAND
 188  South Dakota State      =  70.19    3   3   69.41( 253)    0   0  |    0   0  |   70.28  187 |   70.20  187 |   69.76  198 |   70.27  194  SUMMIT
 189  Princeton               =  70.17    5   3   72.25( 167)    0   0  |    0   0  |   70.16  189 |   70.18  188 |   70.17  191 |   71.01  172  IVY
 190  Colgate                 =  70.14    2   4   77.02(  62)    0   1  |    0   1  |   70.31  186 |   69.59  198 |   70.42  185 |   68.47  228  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 191  Bradley                 =  70.11    2   5   69.99( 234)    0   0  |    0   0  |   70.02  191 |   70.15  191 |   70.46  184 |   70.30  192  MVC
 192  Hofstra                 =  70.06    1   5   71.73( 180)    0   0  |    0   0  |   69.82  195 |   70.54  178 |   70.18  189 |   71.28  166  CAA
 193  Mercer                  =  69.92    2   5   77.30(  57)    0   0  |    0   1  |   69.90  192 |   69.91  195 |   70.00  194 |   69.96  200  SOCON
 194  Louisiana Tech          =  69.91    4   3   67.00( 320)    0   0  |    0   1  |   69.87  194 |   69.92  193 |   70.05  192 |   70.41  189  SUN BELT
 195  Missouri State          =  69.90    2   1   66.77( 324)    0   0  |    0   0  |   69.90  193 |   69.89  196 |   69.95  195 |   70.79  178  CUSA
 196  Bowling Green           =  69.86    4   3   65.03( 346)    0   0  |    0   1  |   69.75  196 |   70.14  192 |   69.80  197 |   71.29  165  MAC
 197  Kent State              =  69.65    2   3   71.90( 174)    0   0  |    0   0  |   69.45  199 |   69.92  194 |   70.03  193 |   70.80  177  MAC
 198  Ohio                    =  69.61    4   2   69.24( 258)    0   0  |    0   1  |   69.65  197 |   69.68  197 |   69.35  202 |   70.74  179  MAC
 199  North Dakota State      =  69.59    1   7   74.49( 110)    0   1  |    0   1  |   69.49  198 |   69.51  199 |   70.20  188 |   69.00  220  SUMMIT
 200  Troy                    =  69.38    3   5   73.07( 148)    0   0  |    0   2  |   69.35  200 |   69.34  201 |   69.61  199 |   70.53  185  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 201  Monmouth                =  69.22    1   6   79.99(  29)    0   1  |    0   2  |   69.24  201 |   69.22  202 |   69.12  205 |   69.43  209  CAA
 202  Radford                 =  69.21    2   5   75.81(  80)    0   0  |    0   1  |   69.21  202 |   69.22  203 |   69.20  204 |   67.18  255  BIG SOUTH
 203  Samford                 =  69.17    3   2   70.97( 203)    0   0  |    0   0  |   69.15  204 |   69.15  205 |   69.34  203 |   70.61  182  SOCON
 204  Tennessee State         =  69.10    0   3   86.10(   6)    0   0  |    0   1  |   69.05  205 |   69.06  206 |   69.39  201 |   69.24  217  OVC
 205  Chattanooga             =  69.10    4   3   70.99( 201)    0   1  |    0   1  |   69.19  203 |   69.21  204 |   68.50  220 |   67.20  254  SOCON
 206  UC Davis                =  69.08    4   3   64.69( 351)    0   0  |    0   0  |   69.03  206 |   69.02  209 |   69.40  200 |   69.70  203  MOUNTAIN WEST
 207  Boston University       =  69.00    5   2   69.62( 245)    0   0  |    0   0  |   69.02  207 |   69.02  208 |   68.85  212 |   69.96  201  PATRIOT
 208  Drexel                  =  68.93    4   3   70.33( 222)    0   1  |    0   1  |   68.90  211 |   68.92  210 |   69.07  208 |   70.63  181  CAA
 209  Pepperdine              =  68.90    3   3   68.96( 262)    0   0  |    0   0  |   68.98  208 |   68.88  211 |   68.61  217 |   67.36  250  WCC
 210  Montana                 =  68.87    1   3   77.66(  51)    0   0  |    0   0  |   68.63  219 |   69.41  200 |   68.90  210 |   70.02  199  BIG SKY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 211  Eastern Michigan        =  68.87    4   2   69.80( 239)    0   0  |    0   0  |   68.94  209 |   68.69  219 |   68.86  211 |   70.23  196  MAC
 212  Cal Poly                =  68.84    2   3   80.52(  25)    0   1  |    0   1  |   68.85  212 |   68.85  212 |   68.80  213 |   70.43  188  BIG WEST
 213  Buffalo                 =  68.83    1   4   75.81(  81)    0   0  |    0   0  |   68.78  213 |   68.82  213 |   69.12  206 |   67.93  238  MAC
 214  Elon                    =  68.83    3   5   74.88(  99)    0   0  |    0   1  |   68.93  210 |   68.81  214 |   68.46  222 |   68.10  235  CAA
 215  Harvard                 =  68.80    1   6   70.68( 214)    0   0  |    0   0  |   68.78  214 |   68.75  216 |   69.03  209 |   67.31  253  IVY
 216  New Mexico State        =  68.74    1   6   73.77( 127)    0   1  |    0   2  |   68.69  216 |   68.68  220 |   69.07  207 |   67.52  249  CUSA
 217  Portland                =  68.72    2   4   71.84( 176)    0   0  |    0   0  |   68.69  217 |   68.77  215 |   68.77  215 |   69.40  211  WCC
 218  Stony Brook             =  68.72    3   2   68.59( 276)    0   0  |    0   0  |   68.70  215 |   68.74  217 |   68.78  214 |   69.30  215  CAA
 219  South Alabama           =  68.71    5   5   70.29( 225)    0   0  |    0   0  |   68.54  220 |   69.06  207 |   68.74  216 |   70.33  191  SUN BELT
 220  Green Bay               =  68.65    2   4   77.60(  53)    0   0  |    0   2  |   68.66  218 |   68.71  218 |   68.50  221 |   68.80  224  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 221  Florida Gulf Coast      =  68.45    1   5   76.28(  69)    0   0  |    0   1  |   68.50  221 |   68.51  221 |   68.12  227 |   66.07  270  ATLANTIC SUN
 222  Denver                  =  68.42    0   6   78.71(  38)    0   1  |    0   2  |   68.46  222 |   68.43  222 |   68.27  225 |   65.27  278  WCC
 223  American University     =  68.38    4   3   71.81( 177)    0   0  |    0   1  |   68.42  223 |   68.43  223 |   68.17  226 |   69.47  208  PATRIOT
 224  Jacksonville State      =  68.37    3   5   71.86( 175)    0   1  |    0   1  |   68.32  226 |   68.39  224 |   68.53  219 |   69.12  218  CUSA
 225  Southern Miss           =  68.36    4   3   71.08( 196)    0   1  |    0   1  |   68.33  225 |   68.30  227 |   68.56  218 |   70.71  180  SUN BELT
 226  Lipscomb                =  68.35    3   5   76.13(  73)    0   1  |    0   3  |   68.36  224 |   68.36  225 |   68.32  223 |   69.48  207  ATLANTIC SUN
 227  Bethune-Cookman         =  67.99    0   7   83.60(  13)    0   1  |    0   2  |   68.06  227 |   67.99  229 |   67.70  235 |   64.19  291  SWAC
 228  Utah Tech               =  67.93    0   6   84.90(  12)    0   1  |    0   1  |   67.85  229 |   67.90  231 |   68.32  224 |   67.76  244  BIG SKY
 229  Queens University       =  67.90    3   4   78.44(  39)    0   1  |    0   3  |   67.71  232 |   68.31  226 |   67.94  231 |   71.30  164  ATLANTIC SUN
 230  UMass Lowell            =  67.85    5   2   70.31( 224)    0   0  |    0   1  |   67.91  228 |   67.91  230 |   67.50  240 |   67.78  242  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 231  Purdue Fort Wayne       =  67.85    4   2   68.75( 269)    0   0  |    0   0  |   67.77  231 |   68.04  228 |   67.87  233 |   69.63  205  HORIZON
 232  Western Carolina        =  67.77    1   4   79.28(  34)    0   0  |    0   1  |   67.80  230 |   67.80  234 |   67.58  236 |   67.63  246  SOCON
 233  Oakland                 =  67.74    1   8   87.42(   3)    0   3  |    0   4  |   67.60  235 |   67.87  233 |   68.10  228 |   70.82  176  HORIZON
 234  Indiana State           =  67.74    2   4   69.43( 252)    0   0  |    0   0  |   67.67  233 |   67.70  235 |   68.09  229 |   68.35  232  MVC
 235  Milwaukee               =  67.65    1   5   84.92(  11)    0   1  |    0   3  |   67.58  237 |   67.88  232 |   67.54  237 |   67.04  256  HORIZON
 236  Vermont                 =  67.62    2   6   69.50( 250)    0   0  |    0   0  |   67.63  234 |   67.63  236 |   67.51  238 |   65.10  283  AM. EAST
 237  Charleston Southern     =  67.55    3   5   72.55( 159)    0   0  |    0   0  |   67.52  238 |   67.54  237 |   67.72  234 |   67.73  245  BIG SOUTH
 238  Houston Christian       =  67.53    3   1   63.13( 360)    0   0  |    0   0  |   67.58  236 |   67.47  239 |   67.40  242 |   66.48  262  SOUTHLAND
 239  UC Riverside            =  67.46    2   3   72.59( 157)    0   0  |    0   0  |   67.49  239 |   67.47  238 |   67.27  245 |   67.33  252  BIG WEST
 240  Tulane                  =  67.43    2   5   69.29( 256)    0   0  |    0   0  |   67.43  241 |   67.39  240 |   67.50  239 |   66.48  263  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 241  Robert Morris           =  67.31    1   6   78.26(  42)    0   0  |    0   1  |   67.19  243 |   67.22  242 |   68.02  230 |   69.36  214  HORIZON
 242  Northern Illinois       =  67.30    5   3   73.56( 133)    0   0  |    0   1  |   67.48  240 |   67.12  243 |   66.89  254 |   67.54  248  HORIZON
 243  Youngstown State        =  67.15    3   4   74.88( 100)    0   0  |    0   2  |   67.21  242 |   67.08  247 |   67.02  250 |   70.26  195  HORIZON
 244  Idaho State             =  67.11    1   5   79.81(  30)    0   1  |    0   1  |   67.04  246 |   67.12  244 |   67.42  241 |   66.91  257  BIG SKY
 245  East Carolina           =  67.08    3   4   65.12( 345)    0   0  |    0   0  |   67.08  244 |   67.09  246 |   67.08  249 |   66.08  269  AMERICAN
 246  Central Michigan        =  67.02    3   3   74.56( 107)    0   0  |    0   0  |   67.03  247 |   67.11  245 |   66.77  259 |   68.46  229  MAC
 247  Delaware                =  67.01    2   4   76.70(  67)    0   1  |    0   2  |   67.08  245 |   66.98  248 |   66.80  258 |   66.65  259  CUSA
 248  Oral Roberts            =  66.94    3   3   75.67(  86)    0   0  |    0   0  |   66.94  248 |   66.92  251 |   67.02  251 |   67.86  240  SUMMIT
 249  Abilene Christian       =  66.93    2   3   74.04( 119)    0   0  |    0   0  |   66.89  250 |   66.84  253 |   67.28  244 |   68.27  234  UAC
 250  Tarleton State          =  66.91    2   3   73.26( 143)    0   0  |    0   1  |   66.86  252 |   66.93  249 |   67.12  248 |   68.97  221  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 251  La Salle                =  66.90    3   4   68.05( 295)    0   1  |    0   1  |   66.86  251 |   66.88  252 |   67.13  247 |   67.92  239  A10
 252  Georgia State           =  66.85    2   5   69.62( 246)    0   0  |    0   0  |   66.89  249 |   66.92  250 |   66.58  261 |   63.21  315  SUN BELT
 253  Georgia Southern        =  66.77    3   6   69.64( 244)    0   0  |    0   0  |   66.73  254 |   66.80  254 |   66.86  255 |   66.67  258  SUN BELT
 254  Quinnipiac              =  66.71    2   4   67.23( 315)    0   1  |    0   1  |   66.65  255 |   66.72  256 |   66.96  252 |   66.57  261  METRO
 255  Northern Arizona        =  66.71    1   5   82.23(  16)    0   1  |    0   1  |   66.74  253 |   66.75  255 |   66.49  262 |   64.40  289  BIG SKY
 256  California Baptist      =  66.71    2   5   65.41( 342)    0   0  |    0   0  |   66.20  266 |   67.23  241 |   67.88  232 |   69.41  210  BIG WEST
 257  Northern Colorado       =  66.60    1   5   74.19( 115)    0   1  |    0   1  |   66.43  261 |   66.62  258 |   67.31  243 |   69.89  202  BIG SKY
 258  Northeastern            =  66.59    2   6   77.43(  54)    0   1  |    0   2  |   66.60  256 |   66.64  257 |   66.44  263 |   66.00  271  CAA
 259  Winthrop                =  66.58    0   7   68.83( 267)    0   1  |    0   1  |   66.49  258 |   66.48  261 |   67.18  246 |   65.24  280  BIG SOUTH
 260  Wofford                 =  66.57    3   4   73.98( 123)    0   0  |    0   2  |   66.48  259 |   66.58  259 |   66.93  253 |   68.75  225  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 261  Long Island University  =  66.50    1   7   74.02( 120)    0   0  |    0   0  |   66.44  260 |   66.46  262 |   66.81  257 |   66.13  268  NEC
 262  Long Beach State        =  66.49    2   5   75.76(  84)    0   1  |    0   1  |   66.50  257 |   66.51  260 |   66.37  264 |   67.78  243  BIG WEST
 263  Marist                  =  66.42    3   4   66.08( 333)    0   0  |    0   0  |   66.40  262 |   66.32  264 |   66.67  260 |   67.80  241  METRO
 264  Sacramento State        =  66.31    0   4   75.84(  79)    0   0  |    0   0  |   66.29  263 |   66.34  263 |   66.33  266 |   64.53  287  BIG WEST
 265  LSU New Orleans         =  66.29    1   3   77.30(  56)    0   1  |    0   2  |   66.20  267 |   66.20  266 |   66.86  256 |   68.93  223  SOUTHLAND
 266  Bellarmine              =  66.27    3   6   78.30(  41)    0   1  |    0   2  |   66.25  264 |   66.29  265 |   66.34  265 |   67.35  251  ATLANTIC SUN
 267  Evansville              =  66.18    2   4   73.20( 145)    0   0  |    0   1  |   66.22  265 |   66.12  267 |   66.11  268 |   65.13  282  MVC
 268  Nicholls                =  66.10    1   5   73.18( 146)    0   0  |    0   1  |   66.06  268 |   66.07  268 |   66.30  267 |   66.13  267  SOUTHLAND
 269  Iona                    =  65.67    3   5   66.73( 325)    0   1  |    0   1  |   65.64  269 |   65.72  270 |   65.72  271 |   65.72  274  METRO
 270  South Dakota            =  65.52    2   5   67.33( 312)    0   1  |    0   1  |   65.41  271 |   65.57  271 |   65.92  269 |   64.00  297  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 271  Longwood                =  65.42    2   4   71.69( 181)    0   0  |    0   0  |   65.43  270 |   65.42  272 |   65.37  274 |   65.83  272  BIG SOUTH
 272  Southeast Missouri Stat =  65.34    1   5   71.75( 179)    0   0  |    0   0  |   65.35  272 |   65.34  274 |   65.32  276 |   65.27  279  OVC
 273  Fairfield               =  65.24    4   2   65.86( 337)    0   0  |    0   1  |   65.03  275 |   65.38  273 |   65.85  270 |   68.60  227  METRO
 274  Cal State Bakersfield   =  65.20    3   3   68.59( 277)    0   0  |    0   0  |   65.27  273 |   65.26  276 |   64.74  288 |   63.56  307  BIG WEST
 275  IU Indianapolis         =  65.16    3   3   66.53( 327)    0   0  |    0   0  |   65.19  274 |   65.18  277 |   65.01  283 |   64.15  293  HORIZON
 276  Northern Kentucky       =  65.08    2   5   71.46( 188)    0   0  |    0   2  |   64.70  282 |   65.86  269 |   65.24  278 |   68.38  231  HORIZON
 277  North Dakota            =  65.07    3   4   69.26( 257)    0   0  |    0   1  |   64.99  277 |   65.13  279 |   65.33  275 |   66.43  264  SUMMIT
 278  Dartmouth               =  65.04    2   3   64.67( 352)    0   0  |    0   0  |   65.01  276 |   65.08  281 |   65.04  282 |   65.05  284  IVY
 279  North Carolina A&T      =  64.97    3   2   62.25( 362)    0   0  |    0   0  |   64.97  278 |   65.00  282 |   64.93  285 |   65.41  277  CAA
 280  Coastal Carolina        =  64.92    2   5   72.66( 155)    0   1  |    0   3  |   64.75  281 |   65.14  278 |   65.28  277 |   65.82  273  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 281  Ball State              =  64.92    1   4   74.23( 113)    0   0  |    0   1  |   64.89  279 |   64.89  284 |   65.09  281 |   64.04  296  MAC
 282  Navy                    =  64.89    4   4   66.87( 322)    0   0  |    0   0  |   64.52  288 |   65.32  275 |   65.66  272 |   70.29  193  PATRIOT
 283  Omaha                   =  64.86    2   5   73.95( 124)    0   2  |    0   2  |   64.66  285 |   65.12  280 |   65.23  279 |   66.35  265  SUMMIT
 284  Weber State             =  64.86    1   6   75.78(  83)    0   1  |    0   1  |   64.69  284 |   64.89  283 |   65.51  273 |   67.63  247  BIG SKY
 285  Presbyterian            =  64.81    2   4   74.74( 105)    0   0  |    0   2  |   64.81  280 |   64.75  285 |   64.97  284 |   66.60  260  BIG SOUTH
 286  UNC Asheville           =  64.75    2   6   71.07( 198)    0   0  |    0   1  |   64.69  283 |   64.67  286 |   65.14  280 |   65.67  275  BIG SOUTH
 287  Northwestern State      =  64.65    1   5   75.49(  88)    0   0  |    0   1  |   64.62  287 |   64.63  287 |   64.87  286 |   64.21  290  SOUTHLAND
 288  SIU Edwardsville        =  64.62    0   5   77.72(  50)    0   1  |    0   2  |   64.62  286 |   64.51  288 |   64.81  287 |   63.89  299  OVC
 289  Eastern Kentucky        =  64.41    1   4   72.07( 169)    0   0  |    0   0  |   64.50  289 |   64.28  290 |   64.27  292 |   64.05  295  UAC
 290  Southern Utah           =  64.31    0   6   79.40(  33)    0   1  |    0   1  |   64.26  291 |   64.28  291 |   64.56  289 |   64.06  294  BIG SKY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 291  Lehigh                  =  64.13    3   5   67.18( 318)    0   0  |    0   1  |   64.44  290 |   63.39  302 |   64.15  293 |   64.18  292  PATRIOT
 292  Lindenwood              =  63.97    0   6   76.93(  64)    0   1  |    0   2  |   63.88  293 |   63.94  292 |   64.38  290 |   63.13  317  OVC
 293  UNC Greensboro          =  63.86    2   4   70.86( 209)    0   0  |    0   0  |   63.88  294 |   63.87  293 |   63.76  298 |   63.63  305  SOCON
 294  Lafayette               =  63.83    2   5   71.96( 173)    0   0  |    0   0  |   63.84  295 |   63.78  294 |   63.89  295 |   62.00  327  PATRIOT
 295  East Texas A&M          =  63.81    3   4   77.23(  59)    0   0  |    0   0  |   63.93  292 |   63.75  295 |   63.39  303 |   68.27  233  SOUTHLAND
 296  Grambling               =  63.69    2   3   75.42(  90)    0   1  |    0   1  |   63.70  296 |   63.67  296 |   63.69  300 |   65.55  276  SWAC
 297  Central Connecticut     =  63.62    3   3   70.13( 230)    0   0  |    0   0  |   63.31  304 |   64.28  289 |   63.73  299 |   66.16  266  NEC
 298  Brown                   =  63.59    2   6   65.02( 347)    0   0  |    0   0  |   63.58  297 |   63.54  298 |   63.76  297 |   61.87  328  IVY
 299  UMBC                    =  63.57    2   6   78.02(  46)    0   1  |    0   2  |   63.50  298 |   63.49  300 |   64.02  294 |   68.09  236  AM. EAST
 300  SE Louisiana            =  63.51    3   4   78.31(  40)    0   0  |    0   3  |   63.39  301 |   63.65  297 |   63.79  296 |   68.45  230  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 301  Hampton                 =  63.49    0   6   73.50( 134)    0   0  |    0   0  |   63.49  299 |   63.50  299 |   63.47  302 |   62.86  320  CAA
 302  Incarnate Word          =  63.48    0   6   75.98(  77)    0   0  |    0   1  |   63.37  302 |   63.27  304 |   64.30  291 |   63.99  298  SOUTHLAND
 303  Little Rock             =  63.38    2   4   69.97( 235)    0   0  |    0   0  |   63.39  300 |   63.41  301 |   63.29  305 |   63.56  306  UAC
 304  Mercyhurst              =  63.37    2   5   73.24( 144)    0   0  |    0   1  |   63.33  303 |   63.29  303 |   63.67  301 |   64.56  286  NEC
 305  Prairie View A&M        =  63.18    0   6   86.93(   4)    0   2  |    0   3  |   63.20  305 |   63.19  305 |   63.07  308 |   62.22  324  SWAC
 306  Le Moyne                =  63.04    2   5   73.56( 132)    0   1  |    0   2  |   63.03  307 |   62.89  309 |   63.31  304 |   63.84  302  NEC
 307  Sacred Heart            =  63.03    1   4   69.87( 237)    0   0  |    0   0  |   63.00  308 |   63.06  306 |   63.12  307 |   63.01  318  METRO
 308  Jacksonville            =  63.00    1   5   77.10(  61)    0   1  |    0   3  |   63.00  309 |   62.99  307 |   63.04  309 |   62.98  319  ATLANTIC SUN
 309  Wagner                  =  62.99    0   5   86.28(   5)    0   2  |    0   2  |   62.97  310 |   62.91  308 |   63.20  306 |   63.48  309  NEC
 310  Stetson                 =  62.87    0   6   85.54(   8)    0   1  |    0   2  |   62.85  311 |   62.89  310 |   62.94  310 |   62.22  325  ATLANTIC SUN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 311  Louisiana               =  62.73    0   5   75.29(  91)    0   0  |    0   1  |   62.72  312 |   62.65  311 |   62.93  311 |   61.61  331  SUN BELT
 312  UTSA                    =  62.70    4   3   63.46( 359)    0   0  |    0   0  |   63.15  306 |   61.67  323 |   62.68  312 |   63.45  310  AMERICAN
 313  Alabama State           =  62.22    1   4   80.66(  24)    0   0  |    0   1  |   62.24  313 |   62.22  312 |   62.13  317 |   63.28  314  SWAC
 314  Maine                   =  62.22    4   5   70.04( 233)    0   0  |    0   0  |   62.23  314 |   62.20  313 |   62.21  315 |   63.35  313  AM. EAST
 315  Alabama A&M             =  62.13    2   3   64.82( 349)    0   0  |    0   0  |   62.09  316 |   62.15  314 |   62.26  314 |   62.30  322  SWAC
 316  Kansas City             =  62.06    3   5   68.55( 279)    0   0  |    0   0  |   62.18  315 |   62.13  315 |   61.44  328 |   59.59  346  SUMMIT
 317  The Citadel             =  61.96    3   3   69.95( 236)    0   0  |    0   0  |   61.93  318 |   61.90  318 |   62.18  316 |   62.59  321  SOCON
 318  Saint Peter's           =  61.94    0   7   71.49( 185)    0   0  |    0   0  |   61.85  321 |   61.81  321 |   62.57  313 |   62.12  326  METRO
 319  North Alabama           =  61.91    2   2   77.94(  49)    0   1  |    0   1  |   61.98  317 |   61.97  317 |   61.52  327 |   63.14  316  UAC
 320  Bryant                  =  61.83    2   5   73.35( 138)    0   0  |    0   0  |   61.86  320 |   61.90  319 |   61.56  326 |   61.42  333  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 321  New Hampshire           =  61.82    3   4   68.35( 285)    0   0  |    0   0  |   61.92  319 |   61.81  320 |   61.42  331 |   61.62  330  AM. EAST
 322  New Haven               =  61.70    3   3   71.08( 197)    0   0  |    0   0  |   61.72  323 |   61.63  325 |   61.76  320 |   64.50  288  NEC
 323  Air Force               =  61.70    4   3   67.71( 303)    0   0  |    0   0  |   61.76  322 |   61.62  326 |   61.61  322 |   63.86  301  MOUNTAIN WEST
 324  North Florida           =  61.68    3   4   73.38( 136)    0   2  |    0   2  |   61.67  325 |   61.64  324 |   61.81  319 |   63.89  300  ATLANTIC SUN
 325  West Florida            =  61.67    1   5   68.20( 291)    0   0  |    0   0  |   61.68  324 |   61.75  322 |   61.43  330 |   59.15  349  ATLANTIC SUN
 326  Morehead State          =  61.54    1   5   74.20( 114)    0   1  |    0   1  |   61.45  326 |   61.47  329 |   62.04  318 |   63.36  312  OVC
 327  Cleveland State         =  61.53    2   4   73.34( 139)    0   0  |    0   1  |   61.23  328 |   62.12  316 |   61.72  321 |   63.39  311  HORIZON
 328  Southern                =  61.47    0   7   89.68(   1)    0   3  |    0   5  |   61.40  327 |   61.60  327 |   61.57  324 |   63.74  303  SWAC
 329  Fairleigh Dickinson     =  61.10    3   3   76.85(  65)    0   1  |    0   1  |   60.82  331 |   61.56  328 |   61.44  329 |   65.22  281  NEC
 330  Manhattan               =  61.06    3   5   68.33( 286)    0   1  |    0   1  |   61.09  329 |   60.72  333 |   61.58  323 |   62.29  323  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 331  UAlbany                 =  60.94    3   5   64.26( 355)    0   0  |    0   0  |   60.91  330 |   60.86  332 |   61.20  332 |   61.74  329  AM. EAST
 332  Detroit Mercy           =  60.71    0   7   77.00(  63)    0   1  |    0   2  |   60.20  337 |   61.45  330 |   61.56  325 |   64.89  285  HORIZON
 333  Binghamton              =  60.68    4   3   67.24( 313)    0   0  |    0   0  |   60.73  332 |   60.67  334 |   60.48  337 |   61.18  337  AM. EAST
 334  Mount St. Mary's        =  60.58    2   5   66.96( 321)    0   0  |    0   0  |   60.24  336 |   61.26  331 |   60.83  333 |   63.53  308  METRO
 335  Army                    =  60.58    3   5   65.84( 338)    0   1  |    0   1  |   60.69  333 |   60.30  336 |   60.61  335 |   61.30  336  PATRIOT
 336  West Georgia            =  60.39    0   5   73.98( 122)    0   0  |    0   0  |   60.28  335 |   60.53  335 |   60.60  336 |   61.56  332  UAC
 337  Chicago State           =  60.36    3   6   75.78(  82)    0   1  |    0   2  |   60.49  334 |   59.79  343 |   60.82  334 |   63.67  304  NEC
 338  Texas Southern          =  60.06    0   6   82.21(  17)    0   0  |    0   2  |   60.03  338 |   60.04  338 |   60.19  341 |   60.47  342  SWAC
 339  Loyola Maryland         =  60.03    1   5   70.84( 211)    0   1  |    0   1  |   59.93  341 |   60.04  337 |   60.45  339 |   60.51  340  PATRIOT
 340  Southern Indiana        =  59.93    0   7   70.91( 206)    0   1  |    0   1  |   59.96  340 |   59.94  339 |   59.76  344 |   56.79  358  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 341  VMI                     =  59.92    3   4   65.56( 341)    0   0  |    0   0  |   60.01  339 |   59.88  341 |   59.57  345 |   57.98  354  SOCON
 342  South Carolina Upstate  =  59.91    0   7   67.23( 314)    0   0  |    0   0  |   59.81  343 |   59.84  342 |   60.46  338 |   59.52  347  BIG SOUTH
 343  Bucknell                =  59.88    1   8   73.57( 131)    0   1  |    0   1  |   59.84  342 |   59.76  344 |   60.23  340 |   60.50  341  PATRIOT
 344  Stonehill               =  59.86    1   5   75.96(  78)    0   1  |    0   1  |   59.77  344 |   59.90  340 |   60.17  342 |   61.36  335  NEC
 345  North Carolina Central  =  59.65    0   6   73.93( 125)    0   0  |    0   1  |   59.71  345 |   59.71  345 |   59.28  346 |   56.43  359  MEAC
 346  Norfolk State           =  59.55    0   6   74.44( 111)    0   0  |    0   1  |   59.48  346 |   59.49  346 |   59.97  343 |   60.35  343  MEAC
 347  UL Monroe               =  58.66    0   7   83.17(  14)    0   0  |    0   3  |   58.75  347 |   58.59  348 |   58.38  350 |   57.14  356  SUN BELT
 348  Maryland Eastern Shore  =  58.62    0   7   79.51(  32)    0   0  |    0   0  |   58.65  348 |   58.64  347 |   58.44  349 |   58.15  353  MEAC
 349  Holy Cross              =  58.55    1   6   68.93( 263)    0   0  |    0   0  |   58.41  350 |   58.54  349 |   59.22  347 |   59.87  345  PATRIOT
 350  Jackson State           =  58.46    2   5   81.97(  18)    0   1  |    0   3  |   58.54  349 |   58.49  350 |   58.10  352 |   61.41  334  SWAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 351  Eastern Illinois        =  58.42    0   7   87.83(   2)    0   3  |    0   4  |   58.39  351 |   58.33  351 |   58.74  348 |   60.52  339  OVC
 352  Niagara                 =  58.10    1   6   70.51( 217)    0   1  |    0   2  |   58.04  352 |   58.09  352 |   58.37  351 |   58.27  352  METRO
 353  Coppin State            =  57.74    0   7   81.51(  20)    0   0  |    0   0  |   57.79  353 |   57.84  353 |   57.35  354 |   53.69  363  MEAC
 354  South Carolina State    =  57.43    2   5   70.50( 219)    0   0  |    0   0  |   57.53  354 |   57.38  354 |   57.14  356 |   58.54  351  MEAC
 355  Western Illinois        =  57.36    1   7   67.60( 305)    0   0  |    0   1  |   57.41  355 |   57.21  356 |   57.39  353 |   54.18  362  OVC
 356  Delaware State          =  57.19    0   6   70.49( 220)    0   0  |    0   0  |   57.25  356 |   57.22  355 |   56.91  358 |   53.55  364  MEAC
 357  NJIT                    =  56.59    1   8   72.35( 164)    0   0  |    0   0  |   56.47  357 |   56.53  358 |   57.22  355 |   58.81  350  AM. EAST
 358  Canisius                =  56.38    3   4   66.07( 334)    0   0  |    0   0  |   56.17  358 |   56.59  357 |   56.93  357 |   60.74  338  METRO
 359  Gardner-Webb            =  56.14    1   6   74.49( 109)    0   2  |    0   2  |   56.13  359 |   56.15  360 |   56.15  360 |   54.95  361  BIG SOUTH
 360  Morgan State            =  55.88    2   5   62.78( 361)    0   0  |    0   0  |   55.78  360 |   56.20  359 |   55.73  362 |   57.71  355  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 28
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.36]                                               [  4.35]       [  4.38]       [  4.36]       [  3.00]
 361  Rider                   =  55.44    1   7   71.01( 200)    0   1  |    0   1  |   55.36  361 |   55.36  361 |   55.95  361 |   57.05  357  METRO
 362  Florida A&M             =  55.32    0   6   73.39( 135)    0   0  |    0   1  |   55.18  362 |   55.12  362 |   56.28  359 |   59.34  348  SWAC
 363  Mississippi Valley Stat =  54.15    0   6   85.71(   7)    0   0  |    0   1  |   54.23  363 |   54.25  363 |   53.65  363 |   50.69  365  SWAC
 364  Alcorn State            =  51.20    0   9   78.88(  35)    0   0  |    0   2  |   50.98  364 |   51.65  365 |   51.29  365 |   56.06  360  SWAC
 365  Arkansas-Pine Bluff     =  51.00    0   8   85.17(  10)    0   1  |    0   5  |   50.43  365 |   51.86  364 |   51.84  364 |   59.95  344  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         85.80     16   Vanderbilt
   2  BIG TEN                     85.35     18   Illinois
   3  BIG 12                      85.14     16   Houston
   4  BIG EAST                    83.79     11   St. John's
   5  ACC                         83.13     18   Duke
   6  PAC-12                      80.87      9   Utah State
   7  A10                         76.08     14   Saint Louis
   8  MOUNTAIN WEST               74.89     10   Grand Canyon
   9  WCC                         74.40     10   Saint Mary's
  10  AMERICAN                    73.40     13   South Florida
  11  MVC                         72.67     11   Murray State
  12  CUSA                        71.38     10   Sam Houston
  13  MAC                         70.65     12   Miami (OH)
  14  BIG WEST                    70.33     12   UC Santa Barbara
  15  IVY                         69.60      8   Yale
  16  CAA                         69.50     13   UNC Wilmington
  17  BIG SKY                     68.70     11   Montana State
  18  SOUTHLAND                   68.54     12   McNeese
  19  SUN BELT                    68.50     14   Marshall
  20  SOCON                       67.67     11   Furman
  21  SUMMIT                      67.37      8   St. Thomas
  22  HORIZON                     67.03     12   Wright State
  23  UAC                         66.63      9   Central Arkansas
  24  BIG SOUTH                   66.04      9   High Point
  25  ATLANTIC SUN                65.03      8   Florida Gulf Coast
  26  PATRIOT                     63.94     10   Colgate
  27  OVC                         63.54      9   UT Martin
  28  METRO                       63.22     13   Siena
  29  AM. EAST                    62.57      9   UMass Lowell
  30  NEC                         62.50      9   Long Island University
  31  MEAC                        59.58      8   Howard
  32  SWAC                        59.24     12   Bethune-Cookman
```
