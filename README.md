# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-11-27. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 November 27 Friday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 4.60 = 9.6 points. The chance of winning is about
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
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
   1  Illinois                = 101.02    7   1   69.50( 256)    1   1  |    1   1  |  101.34    1 |  100.62    1 |  100.35    1 |   93.14    5  BIG TEN
   2  Houston                 =  95.52    7   0   75.85(  90)    2   0  |    2   0  |   95.59    2 |   95.61    2 |   95.04    2 |   94.95    2  BIG 12
   3  Duke                    =  94.78    5   2   75.81(  91)    1   2  |    1   2  |   94.95    3 |   94.40    3 |   94.75    3 |   93.33    4  ACC
   4  Arizona                 =  93.76    7   1   80.67(  26)    1   1  |    3   1  |   93.72    4 |   93.73    4 |   94.01    4 |   95.06    1  BIG 12
   5  Vanderbilt              =  93.43    8   0   68.01( 296)    0   0  |    1   0  |   93.50    5 |   93.49    5 |   93.03    5 |   91.28    7  SEC
   6  Florida                 =  92.20    7   1   79.50(  36)    1   1  |    3   1  |   92.23    6 |   92.22    7 |   92.02    6 |   94.44    3  SEC
   7  St. John's              =  91.62    7   1   73.26( 145)    1   1  |    1   1  |   91.69    7 |   91.53    8 |   91.49    7 |   90.17   13  BIG EAST
   8  Michigan                =  91.41    4   4   80.25(  29)    0   2  |    1   3  |   91.00   12 |   92.39    6 |   91.35    8 |   90.75    8  BIG TEN
   9  UConn                   =  91.35    4   2   82.69(  16)    1   2  |    2   2  |   91.39    9 |   91.44    9 |   91.03    9 |   90.35   10  BIG EAST
  10  Utah State              =  91.23    7   0   67.62( 306)    0   0  |    1   0  |   91.39    8 |   91.07   11 |   90.85   11 |   87.79   21  PAC-12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
  11  Kansas                  =  91.05    7   1   76.31(  81)    0   1  |    1   1  |   91.15   11 |   91.16   10 |   90.36   13 |   89.46   16  BIG 12
  12  Gonzaga                 =  91.04    5   2   78.80(  39)    0   0  |    2   2  |   91.17   10 |   90.82   13 |   90.93   10 |   88.59   18  PAC-12
  13  Michigan State          =  90.74    6   1   74.68( 114)    1   0  |    2   1  |   90.76   13 |   90.84   12 |   90.43   12 |   91.33    6  BIG TEN
  14  Miami                   =  90.07    7   2   68.59( 280)    2   1  |    2   2  |   90.22   15 |   89.71   18 |   90.13   14 |   86.54   25  ACC
  15  Nebraska                =  90.07    7   0   67.80( 298)    0   0  |    0   0  |   90.12   16 |   90.14   14 |   89.70   15 |   89.87   14  BIG TEN
  16  UCLA                    =  90.01    7   1   68.64( 277)    1   1  |    1   1  |   90.24   14 |   89.92   16 |   89.20   19 |   87.19   24  BIG TEN
  17  Virginia                =  90.01    9   0   70.73( 219)    0   0  |    2   0  |   90.09   17 |   90.01   15 |   89.69   16 |   90.21   12  ACC
  18  Texas Tech              =  89.87    7   1   72.45( 168)    1   1  |    2   1  |   89.94   18 |   89.90   17 |   89.53   18 |   89.48   15  BIG 12
  19  Iowa State              =  89.18    4   3   74.89( 107)    0   1  |    1   2  |   89.13   19 |   89.11   19 |   89.54   17 |   88.86   17  BIG 12
  20  Alabama                 =  88.93    6   2   75.01( 106)    0   1  |    1   2  |   88.97   20 |   88.92   21 |   88.78   21 |   87.94   20  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
  21  Louisville              =  88.82    6   1   77.29(  68)    2   0  |    3   0  |   88.71   21 |   88.99   20 |   88.96   20 |   90.61    9  ACC
  22  Iowa                    =  88.40    4   2   71.90( 185)    0   0  |    0   1  |   88.42   22 |   88.38   23 |   88.33   22 |   85.15   30  BIG TEN
  23  Texas                   =  88.31    8   0   64.67( 350)    1   0  |    2   0  |   88.42   23 |   88.36   24 |   87.71   26 |   87.70   22  SEC
  24  BYU                     =  88.29    7   1   73.95( 126)    0   0  |    1   1  |   88.32   24 |   88.39   22 |   87.98   23 |   88.23   19  BIG 12
  25  Saint Mary's            =  88.09    6   2   77.05(  73)    1   1  |    2   1  |   88.17   25 |   88.06   25 |   87.85   24 |   85.52   27  WCC
  26  Tennessee               =  87.74    7   1   73.71( 133)    2   1  |    2   1  |   87.73   26 |   87.74   26 |   87.81   25 |   90.30   11  SEC
  27  Texas A&M               =  87.52    7   1   70.68( 222)    0   0  |    3   0  |   87.64   27 |   87.61   27 |   86.82   29 |   85.36   29  SEC
  28  Purdue                  =  86.90    4   4   72.70( 163)    0   1  |    0   1  |   86.84   29 |   86.81   28 |   87.32   27 |   84.45   35  BIG TEN
  29  Arkansas                =  86.77    4   3   71.15( 207)    0   2  |    0   3  |   86.71   30 |   86.79   29 |   87.03   28 |   85.84   26  SEC
  30  USC                     =  86.71    7   1   71.19( 206)    0   1  |    0   1  |   87.13   28 |   86.05   34 |   86.15   31 |   82.56   56  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
  31  Ole Miss                =  86.59    6   1   70.69( 221)    1   1  |    1   1  |   86.68   31 |   86.74   30 |   85.95   32 |   83.19   47  SEC
  32  Indiana                 =  86.31    8   0   68.36( 285)    0   0  |    1   0  |   86.34   34 |   86.28   33 |   86.26   30 |   87.34   23  BIG TEN
  33  LSU                     =  86.26    8   0   68.08( 292)    1   0  |    1   0  |   86.39   33 |   86.41   31 |   85.38   37 |   85.48   28  SEC
  34  Baylor                  =  86.16    5   3   74.71( 113)    1   2  |    1   3  |   86.24   35 |   86.29   32 |   85.58   34 |   82.81   53  BIG 12
  35  Missouri                =  86.04    7   1   60.53( 365)    0   0  |    1   1  |   86.42   32 |   85.47   37 |   85.45   36 |   81.72   61  SEC
  36  TCU                     =  85.87    6   2   72.21( 177)    1   0  |    2   2  |   85.92   36 |   85.89   35 |   85.62   33 |   83.81   40  BIG 12
  37  West Virginia           =  85.45    5   2   77.49(  62)    0   2  |    2   2  |   85.53   38 |   85.53   36 |   84.97   42 |   83.52   42  BIG 12
  38  Ohio State              =  85.34    4   3   73.21( 150)    0   3  |    0   3  |   85.31   40 |   85.30   39 |   85.51   35 |   84.31   36  BIG TEN
  39  Saint Louis             =  85.32    4   3   77.45(  63)    0   1  |    1   1  |   85.73   37 |   84.44   43 |   85.23   39 |   83.67   41  A10
  40  Auburn                  =  85.31    4   3   74.72( 112)    0   1  |    0   2  |   85.33   39 |   85.34   38 |   85.17   40 |   82.69   54  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
  41  North Carolina          =  85.23    5   2   70.71( 220)    0   0  |    0   1  |   85.23   42 |   85.22   41 |   85.24   38 |   83.97   38  ACC
  42  Cincinnati              =  85.22    7   1   71.42( 200)    0   0  |    0   1  |   85.26   41 |   85.25   40 |   84.97   41 |   84.97   31  BIG 12
  43  NC State                =  84.98    6   1   67.76( 300)    0   0  |    0   1  |   84.99   44 |   84.98   42 |   84.94   43 |   84.68   33  ACC
  44  Oklahoma State          =  84.67    5   2   71.35( 202)    0   0  |    0   2  |   85.02   43 |   84.17   45 |   84.11   46 |   80.37   71  BIG 12
  45  Minnesota               =  84.19    7   0   69.16( 263)    0   0  |    2   0  |   84.32   46 |   84.24   44 |   83.56   50 |   83.15   48  BIG TEN
  46  Creighton               =  84.16    7   1   78.39(  45)    3   0  |    4   0  |   84.38   45 |   83.47   50 |   84.49   44 |   84.27   37  BIG EAST
  47  Marquette               =  83.94    4   4   73.83( 128)    0   2  |    0   4  |   84.30   47 |   83.41   52 |   83.36   52 |   77.54   94  BIG EAST
  48  San Diego State         =  83.91    6   2   73.80( 130)    0   2  |    0   2  |   83.97   48 |   83.91   46 |   83.64   49 |   82.86   52  PAC-12
  49  Seton Hall              =  83.85    6   1   73.31( 141)    0   1  |    1   1  |   83.82   50 |   83.79   48 |   84.04   47 |   84.62   34  BIG EAST
  50  Florida State           =  83.83    6   1   64.30( 353)    0   1  |    0   1  |   83.89   49 |   83.88   47 |   83.49   51 |   81.37   64  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
  51  Wisconsin               =  83.68    5   2   66.82( 320)    0   0  |    0   1  |   83.66   51 |   83.46   51 |   84.20   45 |   83.92   39  BIG TEN
  52  Georgia                 =  83.64    6   2   70.77( 216)    0   0  |    1   1  |   83.61   52 |   83.60   49 |   83.87   48 |   84.83   32  SEC
  53  Pittsburgh              =  83.20    8   0   73.21( 151)    0   0  |    0   0  |   83.26   53 |   83.29   53 |   82.74   53 |   83.31   45  ACC
  54  Grand Canyon            =  82.62    6   0   65.83( 337)    0   0  |    1   0  |   82.69   54 |   82.58   55 |   82.40   54 |   82.99   50  MOUNTAIN WEST
  55  New Mexico              =  82.52    4   2   66.25( 328)    0   0  |    0   0  |   82.60   55 |   82.58   54 |   82.05   57 |   81.51   63  MOUNTAIN WEST
  56  Villanova               =  82.35    5   3   71.38( 201)    1   1  |    1   1  |   82.32   56 |   82.42   57 |   82.39   55 |   82.93   51  BIG EAST
  57  Virginia Tech           =  82.25    7   1   69.81( 245)    1   0  |    1   1  |   82.25   57 |   82.56   56 |   81.66   64 |   83.12   49  ACC
  58  DePaul                  =  82.19    6   1   71.61( 192)    0   0  |    1   0  |   82.24   58 |   82.30   58 |   81.79   62 |   80.64   68  BIG EAST
  59  Nevada                  =  81.94    5   2   75.05( 105)    1   0  |    1   0  |   81.98   59 |   81.98   59 |   81.69   63 |   81.02   66  MOUNTAIN WEST
  60  VCU                     =  81.91    5   2   76.02(  88)    0   0  |    0   0  |   81.89   61 |   81.90   61 |   82.04   58 |   83.26   46  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
  61  Wichita State           =  81.84    6   1   74.61( 118)    0   0  |    0   1  |   81.90   60 |   81.72   63 |   81.81   61 |   82.18   58  AMERICAN
  62  South Florida           =  81.81    4   3   68.42( 282)    0   0  |    0   0  |   81.80   63 |   81.81   62 |   81.90   59 |   79.57   76  AMERICAN
  63  SMU                     =  81.79    6   2   64.33( 352)    0   1  |    0   2  |   81.84   62 |   81.63   65 |   81.84   60 |   82.43   57  ACC
  64  Xavier                  =  81.69    6   2   71.76( 189)    0   2  |    1   2  |   81.78   64 |   81.92   60 |   80.87   70 |   79.92   74  BIG EAST
  65  Kentucky                =  81.64    4   3   70.39( 228)    0   1  |    0   2  |   81.58   66 |   81.54   66 |   82.09   56 |   83.31   44  SEC
  66  Notre Dame              =  81.60    7   1   70.75( 217)    0   1  |    1   1  |   81.68   65 |   81.67   64 |   81.13   65 |   81.74   60  ACC
  67  George Washington       =  81.24    5   2   65.12( 343)    0   0  |    0   0  |   81.52   67 |   80.75   72 |   80.93   68 |   77.04   98  A10
  68  Providence              =  81.16    5   3   75.75(  94)    0   3  |    0   3  |   81.18   68 |   81.19   67 |   81.03   66 |   81.01   67  BIG EAST
  69  Butler                  =  81.05    5   3   68.39( 283)    0   1  |    0   1  |   81.06   69 |   81.11   68 |   80.90   69 |   78.13   85  BIG EAST
  70  High Point              =  80.96    7   0   70.15( 236)    0   0  |    1   0  |   81.04   70 |   80.94   69 |   80.68   73 |   82.61   55  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
  71  Santa Clara             =  80.92    6   2   73.59( 134)    0   0  |    0   0  |   80.90   71 |   80.93   70 |   80.97   67 |   83.49   43  WCC
  72  Wake Forest             =  80.87    6   2   68.63( 278)    0   1  |    0   1  |   80.89   72 |   80.86   71 |   80.82   71 |   80.57   69  ACC
  73  Boise State             =  80.53    4   2   71.78( 188)    0   1  |    0   1  |   80.50   74 |   80.67   73 |   80.38   75 |   80.20   72  PAC-12
  74  Oregon                  =  80.50    4   3   74.72( 111)    0   2  |    0   2  |   80.56   73 |   80.55   74 |   80.14   78 |   77.66   92  BIG TEN
  75  California              =  80.40    4   2   68.18( 290)    0   1  |    0   2  |   80.40   75 |   80.32   75 |   80.54   74 |   79.28   78  ACC
  76  Washington              =  80.32    4   2   72.24( 176)    0   1  |    0   1  |   80.27   76 |   80.22   76 |   80.69   72 |   81.94   59  BIG TEN
  77  UCF                     =  79.85    5   3   72.76( 161)    0   1  |    0   1  |   79.78   79 |   79.80   79 |   80.26   76 |   80.49   70  BIG 12
  78  Arizona State           =  79.82    5   2   67.61( 307)    0   0  |    0   1  |   79.83   77 |   79.89   77 |   79.60   80 |   79.27   79  BIG 12
  79  Clemson                 =  79.75    4   4   69.52( 255)    0   0  |    0   1  |   79.66   81 |   79.70   80 |   80.22   77 |   79.55   77  ACC
  80  Murray State            =  79.72    6   1   67.39( 309)    0   0  |    0   1  |   79.81   78 |   79.85   78 |   79.11   84 |   77.75   89  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
  81  Wyoming                 =  79.57    4   2   72.99( 157)    0   0  |    0   1  |   79.63   82 |   79.65   81 |   79.20   82 |   77.57   93  MOUNTAIN WEST
  82  Memphis                 =  79.57    6   1   81.24(  23)    2   1  |    2   1  |   79.73   80 |   79.42   83 |   79.11   83 |   81.60   62  AMERICAN
  83  Mississippi State       =  79.45    5   3   73.24( 146)    0   0  |    0   0  |   79.57   83 |   79.54   82 |   78.79   88 |   77.22   95  SEC
  84  Georgetown              =  79.33    6   2   68.85( 270)    0   2  |    0   2  |   79.31   86 |   79.42   84 |   79.25   81 |   80.13   73  BIG EAST
  85  Rutgers                 =  79.26    5   2   65.96( 335)    0   1  |    0   1  |   79.33   85 |   79.32   85 |   78.85   87 |   76.24  105  BIG TEN
  86  Syracuse                =  79.19    5   2   65.81( 338)    0   1  |    0   2  |   79.48   84 |   78.60   89 |   79.05   85 |   78.90   81  ACC
  87  Oklahoma                =  79.07    5   2   64.19( 354)    0   0  |    1   0  |   78.87   89 |   79.09   86 |   79.85   79 |   81.25   65  SEC
  88  Oregon State            =  78.92    8   0   66.09( 330)    0   0  |    0   0  |   79.06   87 |   78.99   87 |   78.17   93 |   77.73   90  PAC-12
  89  Stanford                =  78.89    5   3   70.92( 213)    0   0  |    0   1  |   78.89   88 |   78.81   88 |   79.05   86 |   78.98   80  ACC
  90  Illinois State          =  78.56    2   4   80.39(  27)    0   1  |    0   2  |   78.57   90 |   78.56   90 |   78.50   89 |   76.16  106  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
  91  South Carolina          =  78.40    6   1   64.17( 356)    0   0  |    0   1  |   78.45   91 |   78.36   91 |   78.29   91 |   78.43   84  SEC
  92  Colorado                =  78.35    3   4   75.27( 101)    0   0  |    0   1  |   78.36   93 |   78.33   92 |   78.30   90 |   77.11   96  BIG 12
  93  Davidson                =  78.29    5   2   69.57( 254)    0   0  |    0   0  |   78.39   92 |   78.08   94 |   78.21   92 |   75.70  112  A10
  94  Wright State            =  78.15    5   2   72.69( 165)    0   0  |    0   0  |   78.29   94 |   78.28   93 |   77.31  100 |   75.85  110  HORIZON
  95  George Mason            =  77.95    6   1   62.31( 364)    0   0  |    0   0  |   77.95   95 |   77.94   97 |   77.95   94 |   76.72  101  A10
  96  McNeese                 =  77.85    1   2   77.27(  69)    0   0  |    0   0  |   77.80   97 |   78.03   95 |   77.74   96 |   77.87   88  SOUTHLAND
  97  Tulsa                   =  77.79    3   3   72.25( 175)    0   0  |    0   0  |   77.79   98 |   77.74   98 |   77.85   95 |   78.05   86  AMERICAN
  98  Maryland                =  77.69    3   5   75.40( 100)    0   1  |    0   3  |   77.90   96 |   77.32  102 |   77.44   98 |   73.35  143  BIG TEN
  99  Miami (OH)              =  77.67    5   0   69.04( 265)    0   0  |    0   0  |   77.69  100 |   77.65   99 |   77.58   97 |   79.59   75  MAC
 100  UC Santa Barbara        =  77.62    5   0   67.38( 311)    0   0  |    0   0  |   77.71   99 |   77.64  100 |   77.17  102 |   76.26  104  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 101  Utah Valley             =  77.21    4   1   73.82( 129)    0   0  |    0   0  |   77.23  101 |   77.23  103 |   77.12  103 |   78.86   82  BIG WEST
 102  Akron                   =  77.19    3   3   70.19( 234)    0   0  |    0   0  |   77.19  102 |   77.07  105 |   77.42   99 |   75.96  108  MAC
 103  Colorado State          =  77.07    5   3   73.11( 154)    0   1  |    0   1  |   76.93  104 |   77.34  101 |   77.18  101 |   77.97   87  PAC-12
 104  Sam Houston             =  76.98    2   4   85.57(   7)    0   2  |    0   2  |   77.06  103 |   76.87  106 |   76.84  105 |   75.24  118  CUSA
 105  Seattle U               =  76.82    5   2   68.15( 291)    0   0  |    0   0  |   76.35  107 |   77.95   96 |   76.70  106 |   75.33  114  WCC
 106  Northwestern            =  76.76    5   3   68.71( 274)    0   0  |    0   0  |   76.58  106 |   77.11  104 |   76.91  104 |   78.45   83  BIG TEN
 107  St. Bonaventure         =  76.76    7   1   67.53( 308)    0   0  |    0   0  |   76.81  105 |   76.75  107 |   76.56  107 |   76.72  100  A10
 108  Boston College          =  76.15    7   1   65.99( 333)    0   0  |    0   1  |   76.21  109 |   76.20  108 |   75.79  110 |   77.06   97  ACC
 109  Texas State             =  76.12    8   0   66.74( 321)    0   0  |    0   0  |   76.28  108 |   76.03  109 |   75.58  112 |   74.29  125  PAC-12
 110  Rhode Island            =  75.93    6   1   63.86( 359)    0   0  |    0   0  |   76.03  110 |   75.90  110 |   75.57  113 |   75.32  115  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 111  Penn State              =  75.80    6   2   66.05( 332)    0   0  |    0   0  |   75.86  111 |   75.85  111 |   75.44  114 |   75.73  111  BIG TEN
 112  Belmont                 =  75.80    3   3   71.55( 193)    0   0  |    0   0  |   75.72  113 |   75.82  112 |   76.09  108 |   76.84   99  MVC
 113  Stephen F. Austin       =  75.78    4   1   70.63( 223)    0   0  |    0   0  |   75.75  112 |   75.76  113 |   75.97  109 |   77.67   91  SOUTHLAND
 114  Montana State           =  75.58    2   4   81.39(  22)    0   2  |    0   2  |   75.62  114 |   75.62  114 |   75.36  116 |   73.57  139  BIG SKY
 115  Washington State        =  75.51    3   4   76.83(  75)    0   1  |    0   1  |   75.50  115 |   75.44  115 |   75.67  111 |   74.21  128  PAC-12
 116  St. Thomas              =  75.26    4   5   71.34( 203)    0   0  |    0   1  |   75.33  117 |   74.99  118 |   75.42  115 |   72.08  158  SUMMIT
 117  Kansas State            =  75.22    3   5   76.34(  80)    0   3  |    1   3  |   75.35  116 |   74.96  119 |   75.13  118 |   75.31  116  BIG 12
 118  Western Kentucky        =  75.15    3   3   78.10(  49)    0   1  |    0   1  |   75.25  118 |   75.11  117 |   74.79  121 |   73.54  140  CUSA
 119  Pacific                 =  75.10    5   2   67.72( 301)    0   0  |    0   0  |   75.10  119 |   75.12  116 |   75.10  119 |   75.19  119  WCC
 120  UNLV                    =  74.92    4   3   74.21( 122)    0   1  |    0   2  |   74.91  120 |   74.90  120 |   75.01  120 |   76.41  102  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 121  Charlotte               =  74.72    5   2   72.70( 164)    0   0  |    0   1  |   74.75  121 |   74.76  121 |   74.54  123 |   74.52  121  AMERICAN
 122  Dayton                  =  74.70    3   4   67.72( 302)    0   0  |    0   1  |   74.58  123 |   74.70  122 |   75.20  117 |   74.70  120  A10
 123  UC Irvine               =  74.63    1   3   73.14( 152)    0   0  |    0   0  |   74.64  122 |   74.62  123 |   74.63  122 |   72.80  148  BIG WEST
 124  UNC Wilmington          =  74.39    5   1   68.04( 295)    0   0  |    0   0  |   74.39  124 |   74.40  124 |   74.36  125 |   75.40  113  CAA
 125  Saint Joseph's          =  74.13    5   1   66.38( 327)    0   0  |    0   0  |   74.12  126 |   74.10  125 |   74.24  126 |   76.33  103  A10
 126  Richmond                =  74.09    4   3   72.45( 169)    0   0  |    0   0  |   74.20  125 |   74.03  126 |   73.77  130 |   73.70  135  A10
 127  Yale                    =  74.02    4   4   75.06( 104)    0   0  |    0   1  |   73.96  127 |   73.97  127 |   74.38  124 |   76.09  107  IVY
 128  Furman                  =  73.83    5   1   69.07( 264)    0   0  |    0   0  |   73.87  129 |   73.89  128 |   73.54  132 |   73.62  137  SOCON
 129  Columbia                =  73.79    5   1   65.66( 339)    0   0  |    0   0  |   73.92  128 |   73.40  132 |   73.94  127 |   73.13  146  IVY
 130  Liberty                 =  73.66    4   3   72.71( 162)    0   0  |    0   0  |   73.65  130 |   73.60  129 |   73.83  129 |   74.35  123  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 131  Florida Atlantic        =  73.61    4   1   67.78( 299)    0   0  |    0   0  |   73.57  132 |   73.58  130 |   73.84  128 |   75.86  109  AMERICAN
 132  Cal State Fullerton     =  73.57    2   2   82.54(  17)    0   1  |    0   2  |   73.60  131 |   73.57  131 |   73.48  133 |   72.67  152  BIG WEST
 133  UIC                     =  73.39    3   3   68.33( 286)    0   1  |    0   1  |   73.40  133 |   73.32  133 |   73.46  135 |   73.98  133  MVC
 134  North Texas             =  73.25    3   2   72.35( 172)    0   0  |    0   0  |   73.24  134 |   73.29  134 |   73.23  139 |   74.48  122  AMERICAN
 135  Southern Illinois       =  73.24    2   4   69.89( 241)    0   0  |    0   0  |   73.22  135 |   73.19  136 |   73.46  134 |   71.09  173  MVC
 136  UAB                     =  73.23    4   3   70.15( 237)    0   0  |    0   0  |   73.19  136 |   73.14  137 |   73.57  131 |   74.06  130  AMERICAN
 137  Toledo                  =  73.18    3   3   74.38( 120)    0   1  |    0   1  |   73.14  137 |   73.25  135 |   73.21  140 |   73.65  136  MAC
 138  Utah                    =  73.11    3   3   68.73( 272)    0   0  |    0   1  |   73.06  139 |   73.08  138 |   73.33  136 |   74.00  131  BIG 12
 139  Duquesne                =  73.09    4   2   70.50( 225)    0   0  |    0   0  |   73.07  138 |   73.07  139 |   73.19  141 |   75.25  117  A10
 140  UT Rio Grande Valley    =  72.97    2   2   71.08( 210)    0   0  |    0   0  |   72.93  142 |   72.92  142 |   73.25  137 |   73.25  144  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 141  App State               =  72.97    4   3   76.17(  84)    0   0  |    0   1  |   73.02  140 |   73.02  141 |   72.68  147 |   73.21  145  SUN BELT
 142  James Madison           =  72.92    4   2   71.63( 191)    0   0  |    0   0  |   73.00  141 |   72.82  145 |   72.77  144 |   71.84  162  SUN BELT
 143  Arkansas State          =  72.89    5   2   68.38( 284)    0   1  |    0   1  |   72.77  144 |   73.05  140 |   73.09  142 |   73.99  132  SUN BELT
 144  Central Arkansas        =  72.84    3   3   77.85(  55)    0   0  |    0   3  |   72.88  143 |   72.84  144 |   72.65  149 |   72.73  150  UAC
 145  Fresno State            =  72.81    4   2   66.57( 322)    0   0  |    0   0  |   72.73  145 |   72.76  147 |   73.24  138 |   73.88  134  PAC-12
 146  Towson                  =  72.75    4   4   69.72( 248)    0   0  |    0   0  |   72.70  146 |   72.87  143 |   72.76  146 |   71.55  165  CAA
 147  San Francisco           =  72.67    4   3   68.23( 287)    0   0  |    0   0  |   72.62  148 |   72.73  148 |   72.77  145 |   73.58  138  WCC
 148  Fordham                 =  72.66    5   2   66.44( 325)    0   1  |    0   1  |   72.61  149 |   72.81  146 |   72.59  150 |   73.45  141  A10
 149  Kennesaw State          =  72.61    3   3   68.71( 275)    0   1  |    0   1  |   72.67  147 |   72.42  151 |   72.67  148 |   72.04  160  CUSA
 150  Loyola Marymount        =  72.60    4   3   66.98( 316)    0   0  |    0   0  |   72.53  150 |   72.62  149 |   72.85  143 |   71.68  163  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 151  William & Mary          =  72.48    4   2   70.56( 224)    0   1  |    0   1  |   72.45  152 |   72.56  150 |   72.47  151 |   74.22  127  CAA
 152  Valparaiso              =  72.38    3   2   71.47( 198)    0   0  |    1   0  |   72.46  151 |   72.29  153 |   72.18  156 |   73.36  142  MVC
 153  Charleston              =  72.31    3   2   70.42( 227)    0   0  |    0   0  |   72.33  154 |   72.34  152 |   72.19  155 |   72.05  159  CAA
 154  Portland State          =  72.21    2   4   78.76(  40)    0   1  |    0   1  |   72.17  155 |   72.26  154 |   72.26  154 |   72.39  157  BIG SKY
 155  Lamar                   =  72.16    2   2   69.82( 244)    0   0  |    0   0  |   72.35  153 |   71.75  162 |   72.12  157 |   69.13  219  SOUTHLAND
 156  Hawai'i                 =  72.08    3   2   67.68( 304)    0   0  |    0   0  |   71.99  159 |   72.10  157 |   72.46  152 |   74.35  124  MOUNTAIN WEST
 157  Marshall                =  72.07    3   4   71.71( 190)    0   0  |    0   2  |   72.14  156 |   72.14  155 |   71.66  163 |   70.04  198  SUN BELT
 158  UT Arlington            =  72.06    4   2   69.75( 246)    0   0  |    0   0  |   72.06  157 |   72.07  158 |   72.04  159 |   72.89  147  UAC
 159  Northern Iowa           =  71.96    2   5   74.17( 124)    0   1  |    0   1  |   71.79  161 |   72.13  156 |   72.32  153 |   74.20  129  MVC
 160  San Diego               =  71.91    5   1   68.18( 289)    0   0  |    0   0  |   72.01  158 |   71.76  161 |   71.79  161 |   72.44  156  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 161  UT Martin               =  71.79    3   3   73.42( 139)    0   0  |    0   0  |   71.89  160 |   71.73  163 |   71.52  165 |   69.80  205  OVC
 162  UTEP                    =  71.74    6   1   64.98( 344)    0   0  |    0   0  |   71.72  162 |   71.77  160 |   71.80  160 |   70.98  175  MOUNTAIN WEST
 163  Bradley                 =  71.66    2   4   72.39( 171)    0   0  |    0   0  |   71.59  164 |   71.59  165 |   72.12  158 |   71.98  161  MVC
 164  Pennsylvania            =  71.64    3   4   72.16( 178)    0   1  |    0   1  |   71.62  163 |   71.64  164 |   71.73  162 |   71.63  164  IVY
 165  Georgia Tech            =  71.49    5   2   62.72( 363)    0   0  |    0   0  |   71.50  165 |   71.48  166 |   71.47  166 |   72.79  149  ACC
 166  Hofstra                 =  71.32    1   4   73.10( 155)    0   0  |    0   0  |   71.05  169 |   71.91  159 |   71.39  168 |   72.58  153  CAA
 167  Cornell                 =  71.21    3   3   68.94( 269)    0   0  |    0   0  |   71.19  166 |   71.05  168 |   71.60  164 |   70.98  174  IVY
 168  East Tennessee State    =  71.12    2   4   73.10( 156)    0   0  |    0   1  |   71.15  167 |   71.16  167 |   70.90  173 |   70.40  188  SOCON
 169  Middle Tennessee        =  71.06    5   2   70.34( 230)    0   1  |    0   1  |   71.00  172 |   71.01  171 |   71.41  167 |   74.27  126  CUSA
 170  Campbell                =  71.02    3   4   76.35(  79)    0   0  |    0   1  |   70.97  173 |   70.99  173 |   71.26  169 |   71.22  171  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 171  Massachusetts           =  71.00    3   2   65.30( 342)    0   0  |    0   0  |   71.03  171 |   71.02  170 |   70.88  175 |   70.08  197  MAC
 172  South Dakota State      =  71.00    3   2   69.61( 251)    0   0  |    0   0  |   71.09  168 |   71.00  172 |   70.59  179 |   71.10  172  SUMMIT
 173  Old Dominion            =  70.96    5   2   68.73( 273)    0   1  |    0   1  |   71.04  170 |   71.04  169 |   70.46  182 |   70.64  182  SUN BELT
 174  Temple                  =  70.84    3   4   70.33( 231)    0   0  |    0   0  |   70.72  175 |   70.95  174 |   71.18  171 |   71.36  168  AMERICAN
 175  Austin Peay             =  70.72    0   3   77.33(  66)    0   0  |    0   0  |   70.73  174 |   70.69  175 |   70.71  176 |   69.20  216  UAC
 176  Cal State Northridge    =  70.67    1   4   74.65( 115)    0   0  |    0   0  |   70.66  177 |   70.56  178 |   70.92  172 |   69.12  220  BIG WEST
 177  Idaho                   =  70.62    1   4   75.20( 103)    0   0  |    0   0  |   70.58  179 |   70.60  177 |   70.88  174 |   70.40  189  BIG SKY
 178  Howard                  =  70.61    3   3   71.48( 197)    0   0  |    0   0  |   70.59  178 |   70.62  176 |   70.68  178 |   70.89  176  MEAC
 179  North Dakota State      =  70.60    1   6   75.52(  97)    0   1  |    0   1  |   70.49  182 |   70.52  179 |   71.25  170 |   70.10  196  SUMMIT
 180  Western Michigan        =  70.56    4   1   68.98( 268)    0   0  |    0   0  |   70.71  176 |   70.52  180 |   70.01  191 |   69.47  209  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 181  Rice                    =  70.52    5   2   72.11( 181)    0   0  |    0   0  |   70.53  181 |   70.48  183 |   70.56  180 |   72.70  151  AMERICAN
 182  Eastern Washington      =  70.49    1   5   81.09(  24)    0   0  |    0   0  |   70.48  183 |   70.49  181 |   70.54  181 |   70.55  185  BIG SKY
 183  Florida International   =  70.47    4   2   66.20( 329)    0   0  |    0   0  |   70.47  184 |   70.49  182 |   70.46  183 |   71.25  169  CUSA
 184  Loyola Chicago          =  70.38    4   3   69.30( 261)    0   0  |    0   0  |   70.54  180 |   70.23  187 |   70.01  192 |   69.24  215  A10
 185  Troy                    =  70.34    3   4   72.87( 158)    0   0  |    0   2  |   70.29  185 |   70.27  184 |   70.69  177 |   71.46  166  SUN BELT
 186  Texas A&M-Corpus Christ =  70.27    1   5   78.23(  47)    0   0  |    0   1  |   70.27  186 |   70.24  186 |   70.35  184 |   69.33  213  SOUTHLAND
 187  Siena                   =  70.22    5   2   68.69( 276)    0   1  |    0   1  |   70.20  187 |   70.27  185 |   70.22  187 |   72.57  154  METRO
 188  UC San Diego            =  70.10    2   3   72.12( 180)    0   1  |    0   1  |   70.04  189 |   70.12  188 |   70.28  186 |   72.54  155  BIG WEST
 189  Mercer                  =  70.04    2   5   77.60(  60)    0   0  |    0   1  |   70.02  190 |   70.03  190 |   70.10  190 |   69.97  201  SOCON
 190  Drake                   =  70.01    3   3   66.85( 318)    0   0  |    0   0  |   69.98  191 |   70.01  191 |   70.14  189 |   70.02  200  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 191  Colgate                 =  69.97    1   4   79.61(  34)    0   1  |    0   1  |   70.18  188 |   69.32  200 |   70.32  185 |   67.86  243  PATRIOT
 192  Monmouth                =  69.97    1   5   81.94(  20)    0   1  |    0   2  |   69.97  192 |   69.98  193 |   69.89  194 |   70.12  194  CAA
 193  Louisiana Tech          =  69.87    4   3   66.91( 317)    0   0  |    0   1  |   69.84  194 |   69.89  194 |   70.00  193 |   70.40  187  SUN BELT
 194  San José State          =  69.83    4   3   66.47( 324)    0   0  |    0   0  |   69.87  193 |   69.75  197 |   69.83  196 |   69.88  203  MOUNTAIN WEST
 195  Missouri State          =  69.83    2   1   66.43( 326)    0   0  |    0   0  |   69.83  195 |   69.82  196 |   69.88  195 |   70.75  179  CUSA
 196  Princeton               =  69.81    4   3   72.04( 182)    0   0  |    0   0  |   69.80  196 |   69.85  195 |   69.78  197 |   70.14  193  IVY
 197  Bowling Green           =  69.80    4   3   64.92( 347)    0   0  |    0   1  |   69.70  197 |   70.10  189 |   69.71  198 |   71.23  170  MAC
 198  Kent State              =  69.78    2   3   72.31( 173)    0   0  |    0   0  |   69.61  198 |   69.98  192 |   70.16  188 |   70.85  177  MAC
 199  Ohio                    =  69.55    4   2   69.03( 266)    0   0  |    0   1  |   69.58  200 |   69.61  198 |   69.30  204 |   70.68  180  MAC
 200  Tennessee Tech          =  69.41    4   2   71.13( 208)    0   0  |    0   1  |   69.59  199 |   69.15  201 |   69.12  206 |   66.94  254  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 201  Harvard                 =  69.18    1   5   71.25( 204)    0   0  |    0   0  |   69.15  201 |   69.12  203 |   69.40  200 |   68.17  237  IVY
 202  Merrimack               =  69.15    2   4   69.58( 253)    0   1  |    0   1  |   69.08  205 |   69.08  205 |   69.60  199 |   68.27  234  METRO
 203  Samford                 =  69.14    3   2   70.90( 214)    0   0  |    0   0  |   69.11  204 |   69.11  204 |   69.31  203 |   70.55  184  SOCON
 204  Tennessee State         =  69.11    0   3   86.17(   5)    0   0  |    0   1  |   69.06  206 |   69.07  206 |   69.40  201 |   69.24  214  OVC
 205  Boston University       =  69.10    5   2   69.88( 242)    0   0  |    0   0  |   69.12  203 |   69.12  202 |   68.97  209 |   70.10  195  PATRIOT
 206  UC Davis                =  69.04    4   3   64.61( 351)    0   0  |    0   0  |   69.00  208 |   68.97  207 |   69.35  202 |   69.72  207  MOUNTAIN WEST
 207  Elon                    =  69.00    3   4   72.57( 166)    0   0  |    0   0  |   69.12  202 |   68.90  208 |   68.65  216 |   68.24  235  CAA
 208  Montana                 =  68.97    1   3   78.04(  51)    0   0  |    0   0  |   68.73  217 |   69.50  199 |   68.97  208 |   70.04  199  BIG SKY
 209  Eastern Michigan        =  68.94    4   2   70.02( 238)    0   0  |    0   0  |   69.01  207 |   68.78  217 |   68.92  210 |   70.26  191  MAC
 210  Denver                  =  68.89    0   5   80.27(  28)    0   1  |    0   1  |   68.92  209 |   68.90  209 |   68.74  214 |   66.02  272  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 211  Cal Poly                =  68.83    2   3   80.68(  25)    0   1  |    0   1  |   68.84  211 |   68.84  210 |   68.79  213 |   70.39  190  BIG WEST
 212  Buffalo                 =  68.82    1   3   76.77(  76)    0   0  |    0   0  |   68.76  214 |   68.80  215 |   69.13  205 |   68.67  226  MAC
 213  Stony Brook             =  68.81    2   2   70.49( 226)    0   0  |    0   0  |   68.78  213 |   68.83  211 |   68.88  211 |   68.65  227  CAA
 214  Pepperdine              =  68.79    2   3   70.29( 232)    0   0  |    0   0  |   68.85  210 |   68.82  213 |   68.49  222 |   66.68  257  WCC
 215  American University     =  68.78    4   2   73.26( 144)    0   0  |    0   1  |   68.80  212 |   68.81  214 |   68.61  217 |   70.54  186  PATRIOT
 216  Portland                =  68.77    2   4   71.91( 184)    0   0  |    0   0  |   68.74  216 |   68.83  212 |   68.79  212 |   69.38  211  WCC
 217  Green Bay               =  68.74    2   4   77.90(  52)    0   0  |    0   2  |   68.76  215 |   68.80  216 |   68.57  219 |   68.84  224  HORIZON
 218  Utah Tech               =  68.63    0   5   84.58(  14)    0   1  |    0   1  |   68.53  218 |   68.62  218 |   69.05  207 |   67.93  240  BIG SKY
 219  Florida Gulf Coast      =  68.48    1   5   76.37(  78)    0   0  |    0   0  |   68.53  219 |   68.54  219 |   68.16  225 |   66.07  271  ATLANTIC SUN
 220  Drexel                  =  68.42    3   3   71.08( 211)    0   1  |    0   1  |   68.42  220 |   68.36  221 |   68.53  220 |   69.84  204  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 221  New Mexico State        =  68.42    0   6   75.76(  93)    0   1  |    0   2  |   68.37  222 |   68.35  224 |   68.73  215 |   67.07  252  CUSA
 222  Lipscomb                =  68.39    3   5   76.29(  82)    0   1  |    0   3  |   68.40  221 |   68.41  220 |   68.36  223 |   69.57  208  ATLANTIC SUN
 223  Southern Miss           =  68.37    4   3   71.09( 209)    0   1  |    0   1  |   68.34  223 |   68.31  226 |   68.57  218 |   70.68  181  SUN BELT
 224  Jacksonville State      =  68.34    3   5   71.78( 187)    0   1  |    0   1  |   68.30  224 |   68.36  222 |   68.49  221 |   69.08  221  CUSA
 225  Radford                 =  68.15    1   5   77.87(  54)    0   0  |    0   1  |   68.16  225 |   68.17  228 |   68.10  227 |   66.44  263  BIG SOUTH
 226  Purdue Fort Wayne       =  68.08    3   2   70.73( 218)    0   0  |    0   0  |   67.99  226 |   68.28  227 |   68.09  228 |   69.20  217  HORIZON
 227  South Alabama           =  68.01    4   5   70.27( 233)    0   0  |    0   0  |   67.86  228 |   68.35  225 |   68.01  231 |   69.46  210  SUN BELT
 228  Queens University       =  67.95    3   4   78.63(  42)    0   1  |    0   3  |   67.77  231 |   68.36  223 |   67.98  232 |   71.43  167  ATLANTIC SUN
 229  Chattanooga             =  67.88    3   3   72.26( 174)    0   1  |    0   1  |   67.98  227 |   67.99  229 |   67.21  245 |   66.14  267  SOCON
 230  Charleston Southern     =  67.86    2   5   74.62( 117)    0   0  |    0   0  |   67.83  229 |   67.85  232 |   68.01  230 |   67.16  249  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 231  Western Carolina        =  67.80    1   4   79.41(  37)    0   0  |    0   1  |   67.82  230 |   67.84  233 |   67.60  237 |   67.59  245  SOCON
 232  Oakland                 =  67.79    1   8   87.54(   3)    0   3  |    0   4  |   67.65  235 |   67.92  230 |   68.12  226 |   70.79  178  HORIZON
 233  Indiana State           =  67.75    2   4   69.46( 257)    0   0  |    0   0  |   67.69  233 |   67.71  235 |   68.08  229 |   68.33  233  MVC
 234  Vermont                 =  67.72    2   5   69.25( 262)    0   0  |    0   0  |   67.73  232 |   67.77  234 |   67.59  238 |   65.81  275  AM. EAST
 235  Milwaukee               =  67.70    1   5   85.00(  12)    0   1  |    0   3  |   67.63  236 |   67.91  231 |   67.60  236 |   67.12  251  HORIZON
 236  Robert Morris           =  67.67    1   5   78.88(  38)    0   0  |    0   1  |   67.55  239 |   67.58  237 |   68.35  224 |   69.92  202  HORIZON
 237  Marist                  =  67.64    3   3   63.89( 357)    0   0  |    0   0  |   67.61  237 |   67.52  238 |   67.98  233 |   68.07  239  METRO
 238  Bethune-Cookman         =  67.60    0   6   85.44(  10)    0   1  |    0   3  |   67.68  234 |   67.60  236 |   67.28  243 |   64.54  291  SWAC
 239  Houston Christian       =  67.53    3   1   63.15( 360)    0   0  |    0   0  |   67.59  238 |   67.44  239 |   67.43  241 |   66.54  259  SOUTHLAND
 240  Tulane                  =  67.44    2   5   69.32( 259)    0   0  |    0   0  |   67.44  240 |   67.40  240 |   67.49  239 |   66.48  261  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 241  UC Riverside            =  67.31    2   3   72.13( 179)    0   0  |    0   0  |   67.35  242 |   67.33  241 |   67.13  247 |   67.15  250  BIG WEST
 242  UMass Lowell            =  67.26    4   2   70.02( 239)    0   0  |    0   1  |   67.32  243 |   67.32  242 |   66.91  254 |   66.35  265  AM. EAST
 243  Northern Illinois       =  67.22    4   3   75.42(  99)    0   0  |    0   1  |   67.41  241 |   67.02  250 |   66.82  259 |   66.79  255  HORIZON
 244  East Carolina           =  67.20    3   4   65.36( 341)    0   0  |    0   0  |   67.20  244 |   67.20  244 |   67.19  246 |   66.14  268  AMERICAN
 245  Idaho State             =  67.19    1   5   80.04(  31)    0   1  |    0   1  |   67.11  247 |   67.20  243 |   67.49  240 |   66.95  253  BIG SKY
 246  Georgia Southern        =  67.15    3   5   69.84( 243)    0   0  |    0   0  |   67.12  246 |   67.18  245 |   67.24  244 |   67.40  247  SUN BELT
 247  Youngstown State        =  67.10    3   4   74.74( 108)    0   0  |    0   2  |   67.16  245 |   67.02  249 |   66.95  252 |   70.24  192  HORIZON
 248  Central Michigan        =  67.08    3   3   74.74( 109)    0   0  |    0   0  |   67.10  248 |   67.17  246 |   66.85  257 |   68.47  230  MAC
 249  Northern Colorado       =  67.02    1   4   73.73( 131)    0   1  |    0   1  |   66.85  253 |   67.03  248 |   67.72  234 |   70.59  183  BIG SKY
 250  Abilene Christian       =  67.00    2   3   74.27( 121)    0   0  |    0   0  |   66.96  250 |   66.91  253 |   67.36  242 |   68.34  232  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 251  Oral Roberts            =  66.97    3   3   75.76(  92)    0   0  |    0   0  |   66.96  251 |   66.94  251 |   67.07  250 |   67.87  242  SUMMIT
 252  Delaware                =  66.90    2   3   77.83(  56)    0   1  |    0   1  |   66.97  249 |   66.86  255 |   66.69  260 |   67.17  248  CUSA
 253  La Salle                =  66.88    3   4   67.93( 297)    0   1  |    0   1  |   66.84  254 |   66.86  256 |   67.08  248 |   67.90  241  A10
 254  Tarleton State          =  66.87    2   3   73.12( 153)    0   0  |    0   1  |   66.82  255 |   66.88  254 |   67.07  249 |   68.93  223  UAC
 255  Georgia State           =  66.86    2   5   69.64( 250)    0   0  |    0   0  |   66.89  252 |   66.93  252 |   66.61  261 |   63.20  311  SUN BELT
 256  Quinnipiac              =  66.69    2   4   67.24( 315)    0   1  |    0   1  |   66.64  257 |   66.71  257 |   66.91  255 |   66.61  258  METRO
 257  Northeastern            =  66.65    2   6   77.57(  61)    0   1  |    0   1  |   66.66  256 |   66.70  258 |   66.51  263 |   66.09  269  CAA
 258  Long Island University  =  66.59    1   7   74.19( 123)    0   0  |    0   1  |   66.54  259 |   66.57  261 |   66.86  256 |   66.07  270  NEC
 259  Wofford                 =  66.57    3   3   74.59( 119)    0   0  |    0   2  |   66.49  260 |   66.57  259 |   66.93  253 |   69.35  212  SOCON
 260  Long Beach State        =  66.54    2   5   75.90(  89)    0   1  |    0   1  |   66.56  258 |   66.57  260 |   66.41  264 |   67.81  244  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 261  California Baptist      =  66.54    2   5   64.97( 346)    0   0  |    0   0  |   66.02  268 |   67.14  247 |   67.66  235 |   69.18  218  BIG WEST
 262  Winthrop                =  66.50    0   7   68.60( 279)    0   1  |    0   1  |   66.42  262 |   66.40  263 |   67.06  251 |   65.19  282  BIG SOUTH
 263  Bellarmine              =  66.48    3   6   78.74(  41)    0   1  |    0   2  |   66.45  261 |   66.49  262 |   66.56  262 |   67.43  246  ATLANTIC SUN
 264  LSU New Orleans         =  66.30    1   3   77.40(  64)    0   1  |    0   2  |   66.21  263 |   66.21  265 |   66.83  258 |   68.93  222  SOUTHLAND
 265  Sacramento State        =  66.22    0   3   78.62(  43)    0   0  |    0   0  |   66.20  266 |   66.26  264 |   66.22  266 |   65.25  281  BIG WEST
 266  Nicholls                =  66.18    1   5   73.43( 138)    0   0  |    0   1  |   66.15  267 |   66.15  266 |   66.38  265 |   66.18  266  SOUTHLAND
 267  Evansville              =  66.17    2   4   73.22( 148)    0   0  |    0   1  |   66.21  264 |   66.11  267 |   66.12  267 |   65.12  284  MVC
 268  Eastern Kentucky        =  66.10    1   3   73.96( 125)    0   0  |    0   0  |   66.20  265 |   65.89  271 |   66.04  268 |   64.94  287  UAC
 269  Northern Arizona        =  65.98    0   5   84.76(  13)    0   1  |    0   1  |   66.01  269 |   66.02  268 |   65.78  274 |   63.10  316  BIG SKY
 270  Southeast Missouri Stat =  65.97    1   4   73.29( 143)    0   0  |    0   0  |   65.97  270 |   65.96  269 |   66.00  269 |   66.49  260  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 271  Cal State Bakersfield   =  65.84    3   2   70.36( 229)    0   0  |    0   0  |   65.91  271 |   65.90  270 |   65.42  277 |   64.68  289  BIG WEST
 272  Iona                    =  65.70    3   5   66.82( 319)    0   1  |    0   1  |   65.66  272 |   65.77  274 |   65.71  275 |   65.73  276  METRO
 273  Coastal Carolina        =  65.61    1   5   77.72(  59)    0   1  |    0   2  |   65.41  273 |   65.87  273 |   66.00  270 |   65.65  277  SUN BELT
 274  South Dakota            =  65.49    2   5   67.28( 313)    0   1  |    0   1  |   65.38  274 |   65.54  276 |   65.90  272 |   63.94  298  SUMMIT
 275  Longwood                =  65.30    2   4   71.52( 195)    0   0  |    0   0  |   65.32  275 |   65.31  278 |   65.24  279 |   65.85  274  BIG SOUTH
 276  Fairfield               =  65.27    4   2   65.96( 334)    0   0  |    0   0  |   65.07  279 |   65.40  277 |   65.87  273 |   68.62  228  METRO
 277  North Carolina A&T      =  65.25    2   2   65.63( 340)    0   0  |    0   0  |   65.25  276 |   65.26  279 |   65.22  280 |   65.27  280  CAA
 278  Navy                    =  65.18    3   4   67.70( 303)    0   0  |    0   0  |   64.83  284 |   65.59  275 |   65.94  271 |   69.79  206  PATRIOT
 279  IU Indianapolis         =  65.17    3   3   66.54( 323)    0   0  |    0   0  |   65.19  277 |   65.18  281 |   65.04  285 |   64.24  294  HORIZON
 280  North Dakota            =  65.14    3   4   69.32( 260)    0   0  |    0   1  |   65.06  280 |   65.19  280 |   65.36  278 |   66.45  262  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 281  Dartmouth               =  65.13    2   3   64.97( 345)    0   0  |    0   0  |   65.12  278 |   65.18  282 |   65.10  283 |   65.12  283  IVY
 282  Northern Kentucky       =  65.10    2   5   71.51( 196)    0   0  |    0   2  |   64.73  287 |   65.88  272 |   65.21  282 |   68.41  231  HORIZON
 283  Weber State             =  64.93    1   5   75.68(  95)    0   1  |    0   1  |   64.77  286 |   64.97  284 |   65.55  276 |   68.22  236  BIG SKY
 284  East Texas A&M          =  64.89    3   3   77.26(  70)    0   0  |    0   0  |   64.98  281 |   64.85  285 |   64.55  293 |   68.69  225  SOUTHLAND
 285  Ball State              =  64.88    0   4   77.76(  57)    0   0  |    0   1  |   64.85  283 |   64.85  286 |   65.05  284 |   63.43  306  MAC
 286  Omaha                   =  64.87    2   5   73.94( 127)    0   2  |    0   2  |   64.67  289 |   65.14  283 |   65.22  281 |   66.35  264  SUMMIT
 287  Presbyterian            =  64.86    1   4   77.35(  65)    0   0  |    0   1  |   64.85  282 |   64.80  287 |   65.00  286 |   65.97  273  BIG SOUTH
 288  Lafayette               =  64.82    2   4   75.21( 102)    0   0  |    0   0  |   64.81  285 |   64.75  288 |   64.97  287 |   63.20  310  PATRIOT
 289  Northwestern State      =  64.67    1   5   75.57(  96)    0   0  |    0   1  |   64.64  292 |   64.65  289 |   64.87  289 |   64.21  295  SOUTHLAND
 290  SIU Edwardsville        =  64.66    0   5   77.89(  53)    0   1  |    0   2  |   64.67  290 |   64.55  292 |   64.82  290 |   63.85  300  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 291  Hampton                 =  64.64    0   5   74.73( 110)    0   0  |    0   0  |   64.64  291 |   64.64  290 |   64.65  292 |   63.56  303  CAA
 292  UNC Asheville           =  64.58    1   6   72.51( 167)    0   0  |    0   1  |   64.51  293 |   64.56  291 |   64.90  288 |   64.90  288  BIG SOUTH
 293  Southern Utah           =  64.42    0   6   79.75(  33)    0   1  |    0   1  |   64.38  294 |   64.40  293 |   64.65  291 |   64.07  297  BIG SKY
 294  Lehigh                  =  64.37    3   4   67.25( 314)    0   0  |    0   1  |   64.70  288 |   63.57  302 |   64.42  295 |   64.97  286  PATRIOT
 295  Brown                   =  64.19    2   5   64.87( 348)    0   0  |    0   0  |   64.16  295 |   64.13  295 |   64.41  296 |   62.61  319  IVY
 296  Lindenwood              =  64.05    0   6   77.19(  72)    0   1  |    0   2  |   63.97  297 |   64.03  296 |   64.44  294 |   63.11  314  OVC
 297  Prairie View A&M        =  63.98    0   5   85.57(   8)    0   1  |    0   2  |   64.00  296 |   63.99  297 |   63.91  299 |   62.29  321  SWAC
 298  UNC Greensboro          =  63.86    2   4   70.93( 212)    0   0  |    0   0  |   63.88  298 |   63.87  298 |   63.76  301 |   63.57  302  SOCON
 299  Grambling               =  63.69    2   3   75.43(  98)    0   1  |    0   1  |   63.70  299 |   63.67  300 |   63.70  303 |   65.50  278  SWAC
 300  UMBC                    =  63.69    2   6   78.20(  48)    0   1  |    0   2  |   63.63  300 |   63.60  301 |   64.08  298 |   68.12  238  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 301  Central Connecticut     =  63.66    3   2   71.52( 194)    0   0  |    0   0  |   63.37  302 |   64.31  294 |   63.71  302 |   66.76  256  NEC
 302  SE Louisiana            =  63.59    3   4   78.51(  44)    0   0  |    0   3  |   63.47  301 |   63.72  299 |   63.85  300 |   68.52  229  SOUTHLAND
 303  Incarnate Word          =  63.47    0   6   76.13(  85)    0   0  |    0   1  |   63.34  304 |   63.34  304 |   64.26  297 |   63.86  299  SOUTHLAND
 304  Mercyhurst              =  63.39    2   5   73.35( 140)    0   0  |    0   1  |   63.36  303 |   63.31  305 |   63.67  304 |   64.59  290  NEC
 305  Little Rock             =  63.31    2   4   69.69( 249)    0   0  |    0   0  |   63.32  305 |   63.34  303 |   63.22  305 |   63.44  305  UAC
 306  Wagner                  =  62.99    0   5   86.29(   4)    0   2  |    0   2  |   62.97  306 |   62.91  308 |   63.20  306 |   63.47  304  NEC
 307  Sacred Heart            =  62.97    1   4   69.73( 247)    0   0  |    0   0  |   62.93  309 |   62.99  306 |   63.06  307 |   62.96  317  METRO
 308  Jacksonville            =  62.94    1   5   77.00(  74)    0   1  |    0   2  |   62.94  308 |   62.93  307 |   62.97  309 |   62.88  318  ATLANTIC SUN
 309  Stetson                 =  62.84    0   6   85.50(   9)    0   1  |    0   2  |   62.82  310 |   62.85  309 |   62.92  310 |   62.23  323  ATLANTIC SUN
 310  Le Moyne                =  62.80    1   5   77.74(  58)    0   1  |    0   3  |   62.80  311 |   62.67  310 |   63.02  308 |   63.10  315  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 311  UTSA                    =  62.49    4   3   62.96( 362)    0   0  |    0   0  |   62.96  307 |   61.38  326 |   62.53  313 |   63.39  308  AMERICAN
 312  Louisiana               =  62.41    0   4   76.19(  83)    0   0  |    0   1  |   62.40  312 |   62.32  311 |   62.61  312 |   61.92  327  SUN BELT
 313  Alabama A&M             =  62.12    2   3   64.75( 349)    0   0  |    0   0  |   62.07  314 |   62.14  313 |   62.25  314 |   62.29  322  SWAC
 314  Alabama State           =  62.10    1   4   80.25(  30)    0   0  |    0   1  |   62.11  313 |   62.10  314 |   62.02  315 |   63.20  309  SWAC
 315  Saint Peter's           =  62.08    0   7   71.79( 186)    0   0  |    0   1  |   61.99  316 |   61.96  317 |   62.67  311 |   62.08  325  METRO
 316  New Hampshire           =  61.94    3   4   68.55( 281)    0   0  |    0   1  |   62.04  315 |   61.91  319 |   61.56  322 |   61.74  329  AM. EAST
 317  North Alabama           =  61.92    2   2   78.07(  50)    0   1  |    0   1  |   61.98  317 |   61.97  316 |   61.54  325 |   63.15  312  UAC
 318  Bryant                  =  61.88    2   5   73.52( 135)    0   0  |    0   0  |   61.91  318 |   61.94  318 |   61.66  319 |   61.45  332  AM. EAST
 319  New Haven               =  61.75    3   3   71.20( 205)    0   0  |    0   0  |   61.77  319 |   61.68  321 |   61.80  317 |   64.48  292  NEC
 320  West Florida            =  61.68    1   5   68.22( 288)    0   0  |    0   0  |   61.69  320 |   61.77  320 |   61.45  326 |   59.14  348  ATLANTIC SUN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 321  Cleveland State         =  61.57    2   4   73.45( 137)    0   0  |    0   1  |   61.27  324 |   62.15  312 |   61.75  318 |   63.40  307  HORIZON
 322  Southern                =  61.55    0   7   89.94(   2)    0   3  |    0   5  |   61.47  322 |   61.67  323 |   61.63  320 |   63.72  301  SWAC
 323  Kansas City             =  61.51    2   5   69.93( 240)    0   0  |    0   1  |   61.63  321 |   61.58  324 |   60.82  332 |   58.45  352  SUMMIT
 324  Morehead State          =  61.31    1   4   76.04(  87)    0   1  |    0   1  |   61.23  325 |   61.23  327 |   61.80  316 |   64.10  296  OVC
 325  Mount St. Mary's        =  61.31    2   4   68.05( 294)    0   0  |    0   0  |   60.93  329 |   62.05  315 |   61.54  324 |   64.37  293  METRO
 326  Army                    =  61.24    2   5   68.08( 293)    0   1  |    0   1  |   61.35  323 |   60.98  330 |   61.26  327 |   60.88  338  PATRIOT
 327  Fairleigh Dickinson     =  61.22    3   3   77.32(  67)    0   1  |    0   1  |   60.94  328 |   61.68  322 |   61.55  323 |   65.28  279  NEC
 328  Air Force               =  61.14    3   3   69.42( 258)    0   0  |    0   0  |   61.20  326 |   61.06  329 |   61.01  329 |   63.14  313  MOUNTAIN WEST
 329  Maine                   =  61.09    3   5   70.18( 235)    0   0  |    0   0  |   61.11  327 |   61.10  328 |   61.00  330 |   62.15  324  AM. EAST
 330  Binghamton              =  60.81    4   3   67.66( 305)    0   0  |    0   0  |   60.86  330 |   60.80  331 |   60.65  333 |   61.32  336  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 331  Detroit Mercy           =  60.79    0   7   77.21(  71)    0   1  |    0   2  |   60.29  334 |   61.52  325 |   61.58  321 |   64.98  285  HORIZON
 332  UAlbany                 =  60.78    3   5   63.87( 358)    0   0  |    0   0  |   60.74  331 |   60.71  332 |   61.05  328 |   61.64  330  AM. EAST
 333  The Citadel             =  60.69    3   2   65.95( 336)    0   0  |    0   0  |   60.66  332 |   60.64  333 |   60.90  331 |   62.40  320  SOCON
 334  North Carolina Central  =  60.40    0   5   76.63(  77)    0   0  |    0   0  |   60.45  333 |   60.45  335 |   60.09  340 |   57.50  358  MEAC
 335  West Georgia            =  60.33    0   5   73.71( 132)    0   0  |    0   0  |   60.19  336 |   60.55  334 |   60.47  335 |   61.43  334  UAC
 336  North Florida           =  60.23    2   4   71.97( 183)    0   2  |    0   2  |   60.22  335 |   60.24  336 |   60.27  337 |   61.97  326  ATLANTIC SUN
 337  Loyola Maryland         =  60.20    1   5   71.44( 199)    0   1  |    0   1  |   60.11  337 |   60.21  337 |   60.57  334 |   60.65  341  PATRIOT
 338  Texas Southern          =  60.08    0   6   82.33(  18)    0   0  |    0   2  |   60.06  338 |   60.07  338 |   60.20  339 |   60.45  342  SWAC
 339  Southern Indiana        =  60.01    0   6   72.87( 159)    0   1  |    0   1  |   60.04  339 |   60.02  339 |   59.82  343 |   57.65  356  OVC
 340  South Carolina Upstate  =  59.94    0   7   67.32( 312)    0   0  |    0   0  |   59.85  340 |   59.88  340 |   60.44  336 |   59.50  346  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 341  Bucknell                =  59.86    1   7   73.23( 147)    0   1  |    0   1  |   59.83  341 |   59.75  341 |   60.20  338 |   60.80  340  PATRIOT
 342  Norfolk State           =  59.61    0   6   74.64( 116)    0   0  |    0   1  |   59.55  342 |   59.56  343 |   60.01  341 |   60.33  343  MEAC
 343  Stonehill               =  59.53    1   4   73.48( 136)    0   1  |    0   1  |   59.44  343 |   59.57  342 |   59.84  342 |   61.47  331  NEC
 344  Manhattan               =  59.42    2   5   69.59( 252)    0   1  |    0   1  |   59.38  344 |   59.35  344 |   59.74  344 |   61.29  337  METRO
 345  Chicago State           =  58.99    2   6   76.12(  86)    0   1  |    0   2  |   59.19  345 |   58.33  352 |   59.33  345 |   61.89  328  NEC
 346  Maryland Eastern Shore  =  58.75    0   7   79.85(  32)    0   0  |    0   0  |   58.79  348 |   58.78  345 |   58.55  349 |   58.17  354  MEAC
 347  VMI                     =  58.74    3   3   63.03( 361)    0   0  |    0   0  |   58.84  346 |   58.72  346 |   58.35  351 |   58.09  355  SOCON
 348  UL Monroe               =  58.70    0   7   83.34(  15)    0   0  |    0   3  |   58.79  347 |   58.63  347 |   58.42  350 |   57.13  359  SUN BELT
 349  Niagara                 =  58.61    1   5   73.21( 149)    0   1  |    0   2  |   58.56  350 |   58.59  348 |   58.86  348 |   59.13  349  METRO
 350  Holy Cross              =  58.58    1   6   69.02( 267)    0   0  |    0   0  |   58.44  352 |   58.57  349 |   59.22  346 |   59.93  345  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 351  Jackson State           =  58.54    2   5   82.14(  19)    0   1  |    0   3  |   58.61  349 |   58.56  350 |   58.19  352 |   61.43  333  SWAC
 352  Eastern Illinois        =  58.54    0   6   91.29(   1)    0   3  |    0   4  |   58.49  351 |   58.46  351 |   58.89  347 |   61.40  335  OVC
 353  Coppin State            =  57.85    0   7   81.67(  21)    0   0  |    0   0  |   57.90  353 |   57.94  353 |   57.49  354 |   53.74  364  MEAC
 354  South Carolina State    =  57.74    2   4   68.75( 271)    0   0  |    0   0  |   57.81  354 |   57.75  354 |   57.43  355 |   58.41  353  MEAC
 355  Morgan State            =  57.67    2   4   64.19( 355)    0   0  |    0   0  |   57.65  355 |   57.72  355 |   57.65  353 |   58.63  351  MEAC
 356  Delaware State          =  57.08    0   5   70.82( 215)    0   0  |    0   0  |   57.15  356 |   57.08  356 |   56.78  358 |   53.86  363  MEAC
 357  Western Illinois        =  56.76    1   6   67.39( 310)    0   0  |    0   1  |   56.85  357 |   56.56  358 |   56.75  359 |   54.46  361  OVC
 358  NJIT                    =  56.55    1   8   72.43( 170)    0   0  |    0   0  |   56.43  358 |   56.52  359 |   57.13  356 |   58.73  350  AM. EAST
 359  Canisius                =  56.36    3   4   66.07( 331)    0   0  |    0   0  |   56.13  359 |   56.63  357 |   56.86  357 |   60.83  339  METRO
 360  Florida A&M             =  55.27    0   6   73.30( 142)    0   0  |    0   1  |   55.14  361 |   55.07  361 |   56.18  360 |   59.23  347  SWAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 November 27
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.60]                                               [  4.59]       [  4.61]       [  4.63]       [  3.11]
 361  Gardner-Webb            =  55.26    0   6   78.37(  46)    0   2  |    0   2  |   55.26  360 |   55.28  360 |   55.25  362 |   54.01  362  BIG SOUTH
 362  Rider                   =  55.03    1   6   72.80( 160)    0   1  |    0   1  |   54.95  362 |   54.97  362 |   55.49  361 |   57.57  357  METRO
 363  Mississippi Valley Stat =  54.24    0   6   85.92(   6)    0   0  |    0   1  |   54.31  363 |   54.33  363 |   53.77  363 |   50.69  365  SWAC
 364  Alcorn State            =  51.17    0   8   79.57(  35)    0   0  |    0   2  |   50.96  364 |   51.63  365 |   51.23  365 |   56.24  360  SWAC
 365  Arkansas-Pine Bluff     =  51.06    0   8   85.33(  11)    0   1  |    0   5  |   50.50  365 |   51.94  364 |   51.83  364 |   59.96  344  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         85.71     16   Vanderbilt
   2  BIG TEN                     85.28     18   Illinois
   3  BIG 12                      85.09     16   Houston
   4  BIG EAST                    83.88     11   St. John's
   5  ACC                         82.96     18   Duke
   6  PAC-12                      80.79      9   Utah State
   7  A10                         75.95     14   Saint Louis
   8  MOUNTAIN WEST               74.54     10   Grand Canyon
   9  WCC                         74.46     10   Saint Mary's
  10  AMERICAN                    73.41     13   Wichita State
  11  MVC                         72.78     11   Murray State
  12  CUSA                        71.34     10   Sam Houston
  13  MAC                         70.71     12   Miami (OH)
  14  BIG WEST                    70.42     12   UC Santa Barbara
  15  IVY                         69.87      8   Yale
  16  CAA                         69.77     13   UNC Wilmington
  17  SOUTHLAND                   68.81     12   McNeese
  18  BIG SKY                     68.73     11   Montana State
  19  SUN BELT                    68.51     14   App State
  20  SUMMIT                      67.60      8   St. Thomas
  21  SOCON                       67.19     11   Furman
  22  HORIZON                     67.09     12   Wright State
  23  UAC                         66.79      9   Central Arkansas
  24  BIG SOUTH                   65.94      9   High Point
  25  ATLANTIC SUN                64.87      8   Florida Gulf Coast
  26  PATRIOT                     64.21     10   Colgate
  27  OVC                         63.58      9   UT Martin
  28  METRO                       63.11     13   Siena
  29  AM. EAST                    62.41      9   Vermont
  30  NEC                         62.32      9   Long Island University
  31  MEAC                        59.96      8   Howard
  32  SWAC                        59.28     12   Bethune-Cookman
```
