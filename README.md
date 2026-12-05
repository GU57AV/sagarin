# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-04. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 04 Friday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 4.13 = 9.1 points. The chance of winning is about
NORMDIST(margin / 11.4): favoured by 9.1, the home team wins 79% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
   1  Illinois                = 102.14    8   1   72.74( 146)    2   1  |    2   1  |  102.51    1 |  101.85    1 |  101.13    1 |   94.07    4  BIG TEN
   2  Houston                 =  96.72    9   0   73.16( 134)    2   0  |    2   0  |   96.80    2 |   96.85    2 |   96.13    2 |   95.22    1  BIG 12
   3  Duke                    =  95.60    7   2   76.59(  60)    2   2  |    2   2  |   95.72    3 |   95.32    3 |   95.62    3 |   94.50    3  ACC
   4  Vanderbilt              =  94.15    9   0   70.67( 213)    0   0  |    1   0  |   94.26    4 |   94.25    4 |   93.53    5 |   92.07    6  SEC
   5  Arizona                 =  94.03    8   1   78.84(  34)    1   1  |    3   1  |   93.98    5 |   93.99    5 |   94.29    4 |   95.17    2  BIG 12
   6  St. John's              =  92.60    8   1   72.98( 139)    1   1  |    1   1  |   92.69    6 |   92.50    6 |   92.37    6 |   90.27   10  BIG EAST
   7  Miami                   =  91.73    8   2   71.82( 176)    1   1  |    3   2  |   91.93    7 |   91.28   10 |   91.68    7 |   87.27   23  ACC
   8  Florida                 =  91.72    7   2   81.84(  16)    1   2  |    3   2  |   91.77    9 |   91.72    8 |   91.48    8 |   93.30    5  SEC
   9  UConn                   =  91.71    5   3   82.67(  13)    1   3  |    2   3  |   91.78    8 |   91.77    7 |   91.28    9 |   89.79   13  BIG EAST
  10  Kansas                  =  91.53    8   1   75.93(  70)    0   1  |    1   1  |   91.66   10 |   91.68    9 |   90.69   12 |   89.86   12  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
  11  Michigan State          =  91.13    7   1   76.01(  69)    1   1  |    3   1  |   91.16   12 |   91.26   11 |   90.77   11 |   91.86    7  BIG TEN
  12  Gonzaga                 =  91.04    5   2   78.73(  37)    0   0  |    2   1  |   91.18   11 |   90.86   12 |   90.83   10 |   88.55   18  PAC-12
  13  Utah State              =  90.84    7   1   70.33( 229)    0   0  |    1   0  |   91.06   13 |   90.73   14 |   90.12   14 |   86.76   25  PAC-12
  14  UCLA                    =  90.43    8   1   70.59( 218)    1   1  |    1   1  |   90.68   14 |   90.42   15 |   89.35   17 |   87.63   22  BIG TEN
  15  Michigan                =  90.16    5   4   77.77(  43)    0   2  |    1   2  |   89.82   16 |   90.84   13 |   90.38   13 |   90.51    9  BIG TEN
  16  Texas Tech              =  90.12    7   1   72.77( 145)    1   1  |    2   1  |   90.22   15 |   90.19   16 |   89.59   16 |   89.50   14  BIG 12
  17  Texas                   =  89.62    9   0   68.33( 284)    2   0  |    3   0  |   89.75   17 |   89.72   17 |   88.88   20 |   89.36   15  SEC
  18  Iowa State              =  89.39    5   3   70.81( 207)    0   2  |    1   2  |   89.30   20 |   89.32   20 |   89.93   15 |   88.67   16  BIG 12
  19  Iowa                    =  89.35    6   2   72.21( 165)    0   0  |    1   0  |   89.37   18 |   89.33   19 |   89.26   18 |   85.99   28  BIG TEN
  20  Louisville              =  89.27    7   2   79.90(  28)    3   1  |    3   1  |   89.19   22 |   89.47   18 |   89.23   19 |   90.00   11  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
  21  Virginia                =  89.26    9   1   72.12( 167)    0   0  |    2   0  |   89.36   19 |   89.29   21 |   88.76   21 |   88.62   17  ACC
  22  Nebraska                =  89.15    7   1   70.47( 224)    0   0  |    0   1  |   89.24   21 |   89.24   22 |   88.63   22 |   88.33   20  BIG TEN
  23  BYU                     =  88.46    7   1   74.28( 102)    0   0  |    1   1  |   88.51   23 |   88.58   23 |   88.05   24 |   88.42   19  BIG 12
  24  Tennessee               =  88.14    8   1   75.05(  81)    2   1  |    3   1  |   88.13   24 |   88.14   24 |   88.17   23 |   90.66    8  SEC
  25  Saint Mary's            =  87.65    7   2   76.06(  66)    1   1  |    2   1  |   87.73   25 |   87.69   25 |   87.23   26 |   85.77   31  WCC
  26  Alabama                 =  87.48    6   3   77.17(  53)    0   2  |    0   3  |   87.48   26 |   87.68   26 |   87.16   28 |   87.20   24  SEC
  27  Texas A&M               =  87.27    8   1   72.11( 168)    0   0  |    3   0  |   87.43   27 |   87.40   27 |   86.36   32 |   85.90   29  SEC
  28  Ole Miss                =  87.05    7   1   73.41( 125)    1   1  |    1   1  |   87.18   29 |   87.27   28 |   86.08   33 |   84.37   38  SEC
  29  Arkansas                =  87.04    5   3   75.05(  82)    0   2  |    1   3  |   86.96   31 |   87.03   29 |   87.38   25 |   86.70   26  SEC
  30  Indiana                 =  86.98   10   0   68.42( 283)    0   0  |    1   0  |   87.03   30 |   86.99   30 |   86.74   31 |   88.15   21  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
  31  Auburn                  =  86.93    5   3   76.54(  62)    0   1  |    0   2  |   86.96   32 |   86.93   31 |   86.83   29 |   83.53   44  SEC
  32  USC                     =  86.70    8   1   72.55( 151)    0   1  |    0   1  |   87.19   28 |   86.07   37 |   85.76   35 |   83.53   43  BIG TEN
  33  Purdue                  =  86.63    4   5   74.32( 100)    0   2  |    0   2  |   86.55   34 |   86.51   34 |   87.20   27 |   83.16   49  BIG TEN
  34  West Virginia           =  86.61    6   2   74.40(  98)    0   2  |    2   2  |   86.71   33 |   86.71   32 |   85.98   34 |   83.62   42  BIG 12
  35  Ohio State              =  86.58    6   3   74.70(  93)    1   3  |    1   3  |   86.54   35 |   86.54   33 |   86.80   30 |   85.87   30  BIG TEN
  36  Baylor                  =  86.16    5   3   74.78(  89)    0   2  |    1   3  |   86.26   36 |   86.32   35 |   85.42   37 |   82.86   53  BIG 12
  37  TCU                     =  86.03    6   2   72.49( 154)    1   0  |    2   1  |   86.13   38 |   86.06   38 |   85.57   36 |   83.89   40  BIG 12
  38  LSU                     =  85.97    9   0   69.46( 255)    1   0  |    1   0  |   86.14   37 |   86.14   36 |   84.91   41 |   86.14   27  SEC
  39  Cincinnati              =  85.59    8   1   70.98( 202)    0   0  |    0   1  |   85.65   41 |   85.65   39 |   85.25   40 |   85.08   33  BIG 12
  40  Oklahoma State          =  85.39    7   2   71.53( 183)    0   0  |    0   2  |   85.75   39 |   84.98   41 |   84.60   43 |   81.42   61  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
  41  Saint Louis             =  85.39    5   4   76.03(  67)    0   1  |    1   1  |   85.74   40 |   84.55   43 |   85.42   38 |   82.45   56  A10
  42  North Carolina          =  85.37    5   3   73.18( 132)    0   0  |    0   2  |   85.38   43 |   85.37   40 |   85.34   39 |   82.98   50  ACC
  43  Missouri                =  84.95    7   2   63.01( 361)    0   0  |    1   2  |   85.41   42 |   84.34   45 |   84.12   45 |   80.56   72  SEC
  44  Pittsburgh              =  84.58    9   0   75.36(  78)    0   0  |    1   0  |   84.71   44 |   84.66   42 |   83.86   46 |   84.38   37  ACC
  45  NC State                =  84.45    7   2   68.46( 282)    0   0  |    0   0  |   84.48   45 |   84.49   44 |   84.30   44 |   83.26   47  ACC
  46  Wisconsin               =  84.24    6   2   69.38( 257)    0   0  |    0   0  |   84.21   47 |   83.94   47 |   84.89   42 |   84.72   36  BIG TEN
  47  Marquette               =  84.01    5   4   70.81( 206)    0   2  |    0   4  |   84.42   46 |   83.47   51 |   83.24   52 |   77.65   93  BIG EAST
  48  San Diego State         =  83.99    6   2   74.14( 106)    0   2  |    0   2  |   84.07   48 |   84.02   46 |   83.61   48 |   82.94   51  PAC-12
  49  Florida State           =  83.69    7   2   66.03( 342)    0   2  |    0   2  |   83.77   49 |   83.76   48 |   83.24   51 |   81.07   65  ACC
  50  Minnesota               =  83.58    7   2   74.41(  97)    0   1  |    2   1  |   83.74   50 |   83.70   49 |   82.66   57 |   82.08   59  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
  51  Georgia                 =  83.47    7   2   71.34( 192)    0   0  |    1   1  |   83.43   51 |   83.43   52 |   83.71   47 |   85.07   34  SEC
  52  New Mexico              =  83.36    5   2   70.10( 234)    1   0  |    1   0  |   83.41   52 |   83.52   50 |   82.87   55 |   82.69   54  MOUNTAIN WEST
  53  Seton Hall              =  83.21    8   1   71.93( 172)    0   0  |    2   1  |   83.23   53 |   83.09   53 |   83.31   50 |   85.26   32  BIG EAST
  54  Creighton               =  82.94    7   2   80.14(  26)    3   1  |    4   1  |   83.21   54 |   82.34   58 |   82.95   54 |   83.89   41  BIG EAST
  55  South Florida           =  82.83    6   3   69.22( 264)    0   0  |    1   0  |   82.83   56 |   82.76   55 |   82.95   53 |   80.64   70  AMERICAN
  56  Kentucky                =  82.79    5   3   74.29( 101)    1   1  |    1   2  |   82.71   57 |   82.66   56 |   83.41   49 |   84.94   35  SEC
  57  DePaul                  =  82.73    7   1   69.64( 247)    0   0  |    1   1  |   82.83   55 |   82.86   54 |   82.02   61 |   80.82   69  BIG EAST
  58  VCU                     =  82.59    6   2   73.17( 133)    0   0  |    0   0  |   82.56   58 |   82.57   57 |   82.71   56 |   83.25   48  A10
  59  Wichita State           =  82.40    7   1   73.06( 138)    0   0  |    0   1  |   82.49   59 |   82.26   61 |   82.23   60 |   82.59   55  AMERICAN
  60  Santa Clara             =  82.33    8   2   72.35( 160)    0   0  |    0   0  |   82.27   61 |   82.31   59 |   82.61   58 |   83.95   39  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
  61  Wyoming                 =  82.21    6   2   71.05( 197)    0   0  |    0   1  |   82.35   60 |   82.04   64 |   81.87   62 |   78.13   87  MOUNTAIN WEST
  62  Villanova               =  82.19    6   3   72.18( 166)    1   1  |    1   2  |   82.14   62 |   82.22   62 |   82.33   59 |   83.38   46  BIG EAST
  63  Virginia Tech           =  82.02    7   2   71.84( 173)    1   0  |    1   2  |   82.06   63 |   82.29   60 |   81.34   69 |   82.29   57  ACC
  64  Nevada                  =  81.97    6   2   73.78( 110)    1   0  |    1   0  |   82.01   65 |   82.03   65 |   81.69   64 |   81.06   66  MOUNTAIN WEST
  65  Xavier                  =  81.91    7   2   69.27( 263)    0   2  |    1   2  |   82.04   64 |   82.13   63 |   80.95   71 |   80.14   76  BIG EAST
  66  Grand Canyon            =  81.87    7   1   67.67( 302)    0   0  |    1   1  |   81.97   66 |   81.82   67 |   81.52   68 |   82.22   58  MOUNTAIN WEST
  67  High Point              =  81.77   10   0   68.07( 293)    0   0  |    1   0  |   81.83   67 |   81.74   68 |   81.54   67 |   83.45   45  BIG SOUTH
  68  Boise State             =  81.70    6   2   71.75( 178)    0   1  |    0   1  |   81.63   69 |   81.88   66 |   81.63   65 |   80.85   67  PAC-12
  69  SMU                     =  81.64    7   2   65.85( 345)    0   1  |    0   2  |   81.71   68 |   81.44   70 |   81.74   63 |   82.90   52  ACC
  70  California              =  81.59    6   2   72.52( 152)    0   1  |    1   2  |   81.61   70 |   81.53   69 |   81.59   66 |   81.27   63  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
  71  Wake Forest             =  81.21    6   3   71.15( 195)    0   1  |    0   2  |   81.25   72 |   81.22   72 |   81.05   70 |   80.10   77  ACC
  72  Notre Dame              =  81.19    8   2   71.41( 185)    0   2  |    1   2  |   81.30   71 |   81.29   71 |   80.50   74 |   81.60   60  ACC
  73  George Washington       =  80.94    6   2   64.15( 357)    0   0  |    0   0  |   81.19   73 |   80.54   76 |   80.57   73 |   77.20   96  A10
  74  Oregon                  =  80.62    4   4   77.68(  47)    0   3  |    0   3  |   80.72   74 |   80.72   73 |   80.01   79 |   77.43   95  BIG TEN
  75  Providence              =  80.53    6   3   73.42( 122)    0   3  |    0   3  |   80.57   75 |   80.58   74 |   80.26   76 |   81.09   64  BIG EAST
  76  Murray State            =  80.44    8   1   66.36( 335)    0   0  |    1   1  |   80.56   76 |   80.56   75 |   79.73   82 |   78.50   83  MVC
  77  Butler                  =  80.44    6   3   68.00( 296)    0   1  |    0   2  |   80.48   77 |   80.53   77 |   80.08   77 |   78.40   84  BIG EAST
  78  UCF                     =  80.23    6   3   71.40( 187)    0   1  |    0   1  |   80.15   78 |   80.18   78 |   80.65   72 |   80.63   71  BIG 12
  79  Stanford                =  80.02    6   4   72.42( 159)    0   0  |    0   2  |   79.98   79 |   79.96   80 |   80.26   75 |   78.85   81  ACC
  80  Arizona State           =  79.91    6   2   67.35( 315)    0   0  |    0   1  |   79.90   81 |   80.01   79 |   79.74   81 |   79.62   80  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
  81  Mississippi State       =  79.75    6   3   73.15( 135)    0   0  |    0   0  |   79.89   82 |   79.88   81 |   78.88   88 |   77.77   91  SEC
  82  Syracuse                =  79.72    6   2   68.47( 281)    0   1  |    0   2  |   79.97   80 |   79.22   88 |   79.62   83 |   80.24   74  ACC
  83  Colorado                =  79.70    4   4   74.19( 105)    0   0  |    0   1  |   79.70   83 |   79.68   82 |   79.74   80 |   77.52   94  BIG 12
  84  Washington              =  79.64    5   3   72.42( 157)    0   1  |    0   2  |   79.60   85 |   79.54   84 |   80.01   78 |   81.28   62  BIG TEN
  85  South Carolina          =  79.49    7   1   67.45( 312)    0   0  |    1   1  |   79.54   87 |   79.46   85 |   79.32   85 |   80.18   75  SEC
  86  Rutgers                 =  79.48    5   3   70.42( 226)    0   1  |    0   2  |   79.59   86 |   79.59   83 |   78.80   90 |   76.22  105  BIG TEN
  87  Memphis                 =  79.42    7   2   78.83(  36)    2   1  |    2   1  |   79.64   84 |   79.29   86 |   78.71   91 |   80.82   68  AMERICAN
  88  Wright State            =  79.10    6   2   72.64( 148)    0   0  |    0   0  |   79.27   88 |   79.28   87 |   78.09   95 |   76.48  104  HORIZON
  89  Georgetown              =  78.94    7   2   67.46( 311)    0   2  |    0   2  |   78.94   89 |   78.99   90 |   78.82   89 |   80.38   73  BIG EAST
  90  Tulsa                   =  78.76    4   3   70.86( 205)    0   0  |    0   0  |   78.75   91 |   78.72   92 |   78.91   87 |   78.29   85  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
  91  Oklahoma                =  78.69    5   3   66.38( 334)    0   0  |    1   1  |   78.50   95 |   78.66   93 |   79.55   84 |   79.95   79  SEC
  92  Oregon State            =  78.67    9   0   65.56( 347)    0   0  |    0   0  |   78.87   90 |   78.79   91 |   77.59   99 |   78.06   88  PAC-12
  93  Davidson                =  78.65    7   2   69.53( 252)    0   0  |    0   0  |   78.75   92 |   78.51   96 |   78.48   93 |   76.89   99  A10
  94  Clemson                 =  78.64    4   5   71.83( 175)    0   0  |    0   2  |   78.54   94 |   78.62   94 |   79.09   86 |   78.65   82  ACC
  95  Illinois State          =  78.56    3   4   77.47(  49)    0   1  |    0   2  |   78.56   93 |   78.56   95 |   78.54   92 |   76.18  107  MVC
  96  Seattle U               =  78.27    6   3   67.60( 307)    0   0  |    0   0  |   77.90   97 |   79.12   89 |   78.29   94 |   74.42  126  WCC
  97  George Mason            =  78.10    7   2   64.14( 358)    0   0  |    0   0  |   78.12   96 |   78.11   97 |   77.97   96 |   76.58  103  A10
  98  Colorado State          =  77.81    6   3   72.50( 153)    0   1  |    0   1  |   77.67   99 |   78.06   98 |   77.96   97 |   78.27   86  PAC-12
  99  Texas State             =  77.69   10   0   65.48( 349)    0   0  |    0   0  |   77.85   98 |   77.71   99 |   76.92  106 |   75.30  117  PAC-12
 100  McNeese                 =  77.45    2   2   75.02(  83)    0   0  |    0   0  |   77.40  101 |   77.51  100 |   77.51  101 |   78.05   89  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 101  Maryland                =  77.39    4   5   73.37( 126)    0   2  |    0   3  |   77.63  100 |   77.05  105 |   77.01  104 |   73.74  138  BIG TEN
 102  Miami (OH)              =  77.23    6   0   67.57( 308)    0   0  |    0   0  |   77.26  102 |   77.22  101 |   77.10  103 |   79.96   78  MAC
 103  Akron                   =  77.22    4   3   68.65( 274)    0   0  |    0   0  |   77.19  103 |   77.12  102 |   77.56  100 |   75.97  109  MAC
 104  UNLV                    =  77.09    6   3   73.89( 108)    0   1  |    0   2  |   77.05  104 |   77.08  104 |   77.28  102 |   77.87   90  MOUNTAIN WEST
 105  Dayton                  =  77.06    5   4   68.26( 286)    0   0  |    0   1  |   76.89  106 |   77.09  103 |   77.77   98 |   75.95  110  A10
 106  UC Santa Barbara        =  76.81    5   1   67.66( 303)    0   0  |    0   0  |   76.95  105 |   76.90  106 |   76.04  112 |   74.73  122  BIG WEST
 107  St. Bonaventure         =  76.74    7   1   67.54( 310)    0   0  |    0   0  |   76.81  107 |   76.80  108 |   76.36  107 |   76.71  102  A10
 108  Penn State              =  76.64    7   2   64.45( 355)    0   0  |    0   1  |   76.71  108 |   76.68  109 |   76.25  108 |   75.93  111  BIG TEN
 109  Northwestern            =  76.63    5   4   70.73( 210)    0   0  |    0   1  |   76.46  111 |   76.83  107 |   76.98  105 |   77.71   92  BIG TEN
 110  Boston College          =  76.60    7   2   68.64( 275)    0   0  |    0   1  |   76.67  109 |   76.66  110 |   76.19  109 |   76.79  100  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 111  Sam Houston             =  76.47    2   5   83.90(   9)    0   1  |    0   2  |   76.61  110 |   76.33  111 |   76.15  111 |   74.39  128  CUSA
 112  Montana State           =  76.13    3   4   79.24(  30)    0   2  |    0   2  |   76.18  112 |   76.19  112 |   75.84  113 |   74.20  134  BIG SKY
 113  Stephen F. Austin       =  75.95    4   2   72.61( 149)    0   0  |    0   0  |   75.91  115 |   75.91  115 |   76.18  110 |   77.16   97  SOUTHLAND
 114  Western Kentucky        =  75.92    4   3   77.18(  51)    0   1  |    0   1  |   76.04  113 |   75.93  113 |   75.40  116 |   74.60  125  CUSA
 115  Rhode Island            =  75.87    7   1   63.16( 359)    0   0  |    0   0  |   75.96  114 |   75.92  114 |   75.41  115 |   75.44  115  A10
 116  UC Irvine               =  75.33    3   3   73.46( 118)    0   0  |    0   0  |   75.33  116 |   75.38  116 |   75.27  117 |   74.31  131  BIG WEST
 117  Washington State        =  75.28    3   6   78.22(  42)    0   1  |    0   1  |   75.30  117 |   75.25  117 |   75.24  118 |   72.96  149  PAC-12
 118  Belmont                 =  75.05    3   4   72.47( 155)    0   0  |    0   0  |   74.96  120 |   75.01  119 |   75.52  114 |   75.86  112  MVC
 119  UNC Wilmington          =  75.05    7   1   69.15( 268)    0   0  |    0   0  |   75.03  118 |   75.08  118 |   75.05  119 |   76.74  101  CAA
 120  Saint Joseph's          =  74.86    6   1   67.72( 301)    0   0  |    0   0  |   74.85  122 |   74.83  121 |   74.99  120 |   77.13   98  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 121  Charlotte               =  74.84    7   2   71.04( 198)    0   0  |    0   0  |   74.89  121 |   74.89  120 |   74.52  126 |   75.71  113  AMERICAN
 122  Kansas State            =  74.84    3   6   77.75(  44)    0   2  |    0   3  |   74.98  119 |   74.46  125 |   74.90  122 |   74.86  120  BIG 12
 123  North Texas             =  74.80    5   3   72.11( 169)    0   0  |    0   0  |   74.76  123 |   74.83  122 |   74.92  121 |   75.05  119  AMERICAN
 124  St. Thomas              =  74.59    4   6   70.69( 211)    0   0  |    0   1  |   74.65  124 |   74.36  126 |   74.75  123 |   70.91  173  SUMMIT
 125  Pacific                 =  74.54    5   3   68.91( 271)    0   0  |    0   0  |   74.52  125 |   74.55  124 |   74.60  124 |   74.64  124  WCC
 126  Utah Valley             =  74.46    4   3   72.27( 163)    0   0  |    0   0  |   74.44  126 |   74.59  123 |   74.32  127 |   76.08  108  BIG WEST
 127  Florida Atlantic        =  74.28    5   2   70.12( 233)    0   0  |    0   0  |   74.23  127 |   74.23  127 |   74.56  125 |   75.71  114  AMERICAN
 128  Liberty                 =  73.81    4   4   73.64( 114)    0   0  |    0   0  |   73.79  128 |   73.76  128 |   73.99  129 |   73.93  135  CUSA
 129  Duquesne                =  73.68    5   2   68.32( 285)    0   0  |    0   0  |   73.66  130 |   73.64  129 |   73.82  130 |   75.36  116  A10
 130  Yale                    =  73.65    5   4   73.54( 116)    0   0  |    0   1  |   73.56  131 |   73.58  130 |   74.16  128 |   76.21  106  IVY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 131  Richmond                =  73.59    6   3   70.78( 209)    0   0  |    0   0  |   73.71  129 |   73.52  131 |   73.22  138 |   74.42  127  A10
 132  Cal State Fullerton     =  73.43    4   2   74.84(  87)    0   1  |    0   2  |   73.48  132 |   73.43  132 |   73.23  137 |   73.63  140  BIG WEST
 133  Southern Illinois       =  73.33    3   5   69.79( 242)    0   0  |    0   0  |   73.29  134 |   73.27  136 |   73.65  131 |   70.83  176  MVC
 134  UIC                     =  73.27    5   3   66.23( 337)    0   1  |    0   1  |   73.25  135 |   73.21  138 |   73.46  133 |   74.70  123  MVC
 135  Furman                  =  73.24    6   2   69.10( 269)    0   0  |    0   0  |   73.31  133 |   73.31  135 |   72.86  142 |   73.35  142  SOCON
 136  Portland State          =  73.21    4   4   76.63(  59)    0   1  |    0   1  |   73.14  136 |   73.32  134 |   73.30  136 |   73.76  137  BIG SKY
 137  Utah                    =  73.20    3   4   70.50( 221)    0   0  |    0   1  |   73.13  137 |   73.18  139 |   73.54  132 |   73.35  143  BIG 12
 138  Arkansas State          =  73.18    7   2   67.35( 314)    0   0  |    0   1  |   73.05  139 |   73.34  133 |   73.42  134 |   75.16  118  SUN BELT
 139  Fordham                 =  73.14    7   2   67.29( 317)    0   1  |    0   1  |   73.10  138 |   73.26  137 |   73.05  140 |   74.79  121  A10
 140  Toledo                  =  73.05    4   4   74.79(  88)    0   1  |    0   1  |   73.01  140 |   73.12  140 |   73.07  139 |   73.87  136  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 141  Hawai'i                 =  72.87    4   3   70.66( 214)    0   0  |    0   0  |   72.75  141 |   72.82  141 |   73.42  135 |   74.32  130  MOUNTAIN WEST
 142  Towson                  =  72.71    5   4   69.46( 256)    0   0  |    0   0  |   72.66  143 |   72.81  142 |   72.72  143 |   72.03  158  CAA
 143  James Madison           =  72.61    5   3   71.39( 188)    0   0  |    0   0  |   72.72  142 |   72.58  144 |   72.19  150 |   72.04  157  SUN BELT
 144  App State               =  72.56    5   3   74.74(  92)    0   0  |    0   1  |   72.64  145 |   72.64  143 |   72.10  153 |   73.69  139  SUN BELT
 145  UAB                     =  72.49    4   4   69.21( 265)    0   0  |    0   0  |   72.44  149 |   72.40  147 |   72.88  141 |   72.83  151  AMERICAN
 146  Columbia                =  72.45    6   3   66.66( 333)    0   1  |    0   1  |   72.65  144 |   71.99  154 |   72.46  145 |   71.89  160  IVY
 147  Marshall                =  72.45    4   5   70.04( 238)    0   0  |    0   2  |   72.53  148 |   72.53  146 |   71.92  157 |   69.98  193  SUN BELT
 148  San Diego               =  72.44    7   1   68.07( 294)    0   0  |    0   0  |   72.54  147 |   72.36  148 |   72.18  151 |   74.28  132  WCC
 149  William & Mary          =  72.40    4   3   71.69( 179)    0   1  |    0   1  |   72.34  152 |   72.55  145 |   72.40  147 |   73.45  141  CAA
 150  Tennessee Tech          =  72.37    6   2   71.84( 174)    0   0  |    0   1  |   72.56  146 |   72.27  150 |   71.75  160 |   69.74  199  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 151  Valparaiso              =  72.34    4   3   71.35( 191)    0   0  |    1   0  |   72.40  150 |   72.30  149 |   72.16  152 |   73.13  145  MVC
 152  Lamar                   =  72.17    3   2   67.02( 322)    0   0  |    0   0  |   72.37  151 |   71.88  156 |   71.86  158 |   69.24  216  SOUTHLAND
 153  Central Arkansas        =  72.14    3   4   81.84(  17)    0   1  |    0   4  |   72.21  153 |   72.15  151 |   71.80  159 |   72.87  150  UAC
 154  Charleston              =  72.12    4   3   70.65( 215)    0   0  |    0   0  |   72.15  155 |   72.15  152 |   71.97  156 |   72.15  156  CAA
 155  Fresno State            =  72.12    5   3   69.50( 253)    0   0  |    0   0  |   72.05  156 |   72.07  153 |   72.54  144 |   74.32  129  PAC-12
 156  Kennesaw State          =  72.10    4   3   66.19( 338)    0   0  |    0   1  |   72.16  154 |   71.85  157 |   72.28  149 |   72.17  155  CUSA
 157  UT Rio Grande Valley    =  71.99    3   3   72.42( 158)    0   0  |    0   0  |   71.93  157 |   71.92  155 |   72.36  148 |   73.29  144  SOUTHLAND
 158  Loyola Marymount        =  71.80    4   5   68.09( 290)    0   0  |    0   0  |   71.73  159 |   71.83  158 |   72.00  155 |   70.46  184  WCC
 159  UT Martin               =  71.76    4   3   72.21( 164)    0   0  |    0   0  |   71.88  158 |   71.72  160 |   71.34  166 |   70.47  183  OVC
 160  Northern Iowa           =  71.70    3   6   74.47(  96)    0   2  |    0   2  |   71.51  161 |   71.74  159 |   72.41  146 |   74.21  133  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 161  Cornell                 =  71.61    4   3   68.62( 277)    0   0  |    0   0  |   71.55  160 |   71.46  163 |   72.10  154 |   71.60  165  IVY
 162  Pennsylvania            =  71.51    4   4   69.85( 241)    0   1  |    0   1  |   71.49  162 |   71.50  162 |   71.64  161 |   71.88  161  IVY
 163  Rice                    =  71.44    6   3   72.80( 144)    0   0  |    0   0  |   71.45  163 |   71.41  164 |   71.43  163 |   73.08  146  AMERICAN
 164  San José State          =  71.35    5   3   68.20( 288)    0   0  |    0   0  |   71.42  164 |   71.16  168 |   71.38  165 |   71.30  168  MOUNTAIN WEST
 165  Georgia Tech            =  71.31    6   3   63.00( 362)    0   0  |    0   0  |   71.29  165 |   71.34  165 |   71.38  164 |   72.49  153  ACC
 166  San Francisco           =  71.23    5   4   68.63( 276)    0   0  |    0   0  |   71.21  166 |   71.26  166 |   71.27  167 |   73.05  148  WCC
 167  Hofstra                 =  71.18    2   6   72.80( 143)    0   1  |    0   1  |   70.91  172 |   71.60  161 |   71.57  162 |   71.19  169  CAA
 168  UT Arlington            =  71.18    4   3   70.95( 204)    0   0  |    0   0  |   71.17  167 |   71.21  167 |   71.15  169 |   72.42  154  UAC
 169  Siena                   =  71.05    6   3   70.38( 228)    0   1  |    0   1  |   71.03  171 |   71.10  170 |   71.08  170 |   73.06  147  METRO
 170  Old Dominion            =  71.02    6   2   67.65( 304)    0   1  |    0   1  |   71.11  168 |   71.15  169 |   70.40  181 |   71.43  166  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 171  Massachusetts           =  71.01    4   3   67.08( 320)    0   0  |    0   0  |   71.06  170 |   71.02  171 |   70.79  173 |   70.04  192  MAC
 172  Loyola Chicago          =  70.91    4   4   71.01( 199)    0   0  |    0   0  |   71.10  169 |   70.77  173 |   70.32  184 |   68.77  222  A10
 173  Temple                  =  70.76    3   5   71.08( 196)    0   0  |    0   0  |   70.61  177 |   70.86  172 |   71.20  168 |   70.94  172  AMERICAN
 174  Princeton               =  70.69    6   3   72.29( 162)    0   0  |    0   0  |   70.70  176 |   70.73  176 |   70.58  177 |   71.76  163  IVY
 175  UTEP                    =  70.68    6   2   67.30( 316)    0   0  |    0   0  |   70.71  175 |   70.75  174 |   70.42  180 |   70.89  174  MOUNTAIN WEST
 176  Western Michigan        =  70.67    5   1   67.25( 318)    0   0  |    0   0  |   70.80  173 |   70.75  175 |   69.96  192 |   69.87  196  MAC
 177  Colgate                 =  70.60    3   4   75.72(  71)    0   1  |    0   1  |   70.78  174 |   70.06  188 |   70.81  172 |   69.25  215  PATRIOT
 178  Cal State Northridge    =  70.46    2   4   72.44( 156)    0   0  |    0   0  |   70.44  179 |   70.36  182 |   70.72  174 |   69.64  201  BIG WEST
 179  Campbell                =  70.46    3   5   74.57(  95)    0   0  |    0   1  |   70.42  180 |   70.42  179 |   70.71  175 |   70.25  187  CAA
 180  Idaho                   =  70.46    1   5   74.20( 104)    0   0  |    0   0  |   70.38  181 |   70.42  180 |   70.87  171 |   69.51  205  BIG SKY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 181  East Tennessee State    =  70.45    3   4   70.47( 223)    0   0  |    0   1  |   70.46  178 |   70.47  178 |   70.35  183 |   70.70  178  SOCON
 182  Howard                  =  70.40    4   4   70.52( 219)    0   0  |    0   0  |   70.38  182 |   70.41  181 |   70.48  178 |   70.82  177  MEAC
 183  Texas A&M-Corpus Christ =  70.27    1   5   78.28(  40)    0   0  |    0   1  |   70.26  184 |   70.24  184 |   70.38  182 |   69.30  213  SOUTHLAND
 184  South Dakota State      =  70.25    3   4   69.97( 240)    0   0  |    0   0  |   70.33  183 |   70.26  183 |   69.91  193 |   69.75  198  SUMMIT
 185  Middle Tennessee        =  70.24    5   3   69.77( 245)    0   1  |    0   1  |   70.19  185 |   70.18  186 |   70.59  176 |   72.79  152  CUSA
 186  Mercer                  =  70.10    3   5   76.45(  63)    0   0  |    0   1  |   70.08  187 |   70.09  187 |   70.22  187 |   70.55  182  SOCON
 187  Austin Peay             =  70.07    0   5   78.98(  32)    0   0  |    0   0  |   70.09  186 |   70.04  190 |   70.06  191 |   68.30  234  UAC
 188  Samford                 =  70.06    4   2   72.68( 147)    0   0  |    0   0  |   70.03  188 |   70.04  189 |   70.25  186 |   72.03  159  SOCON
 189  Montana                 =  70.01    2   4   77.18(  52)    0   0  |    0   0  |   69.73  192 |   70.58  177 |   70.17  189 |   70.44  185  BIG SKY
 190  Drake                   =  70.00    4   4   68.17( 289)    0   0  |    0   0  |   69.94  189 |   70.03  191 |   70.21  188 |   70.11  190  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 191  Kent State              =  69.97    3   3   70.79( 208)    0   0  |    0   0  |   69.75  191 |   70.20  185 |   70.46  179 |   71.40  167  MAC
 192  Tennessee State         =  69.83    1   4   83.83(  10)    0   1  |    0   2  |   69.80  190 |   69.75  193 |   70.07  190 |   69.82  197  OVC
 193  Merrimack               =  69.81    3   6   70.99( 201)    0   1  |    0   1  |   69.73  193 |   69.72  194 |   70.31  185 |   68.05  240  METRO
 194  Bowling Green           =  69.65    4   4   66.82( 327)    0   0  |    0   1  |   69.53  195 |   69.87  192 |   69.74  196 |   70.61  179  MAC
 195  Florida International   =  69.57    4   3   66.98( 323)    0   0  |    0   0  |   69.56  194 |   69.59  195 |   69.57  197 |   70.59  180  CUSA
 196  Ohio                    =  69.43    4   3   69.32( 261)    0   0  |    0   1  |   69.47  196 |   69.51  196 |   69.14  201 |   69.90  195  MAC
 197  Troy                    =  69.43    4   5   72.10( 170)    0   0  |    0   2  |   69.38  198 |   69.37  199 |   69.76  195 |   71.06  170  SUN BELT
 198  Radford                 =  69.43    3   5   74.20( 103)    0   1  |    0   1  |   69.44  197 |   69.44  197 |   69.33  198 |   67.88  241  BIG SOUTH
 199  UC San Diego            =  69.42    3   4   70.05( 236)    0   1  |    0   1  |   69.32  199 |   69.42  198 |   69.88  194 |   71.83  162  BIG WEST
 200  Denver                  =  69.19    1   6   77.15(  54)    0   1  |    0   2  |   69.23  201 |   69.17  201 |   69.02  206 |   66.23  268  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 201  Elon                    =  69.19    4   5   73.59( 115)    0   0  |    0   1  |   69.28  200 |   69.19  200 |   68.80  213 |   68.89  220  CAA
 202  American University     =  69.13    5   4   71.35( 190)    0   0  |    0   1  |   69.18  202 |   69.15  202 |   68.90  211 |   69.33  211  PATRIOT
 203  Monmouth                =  69.12    1   7   81.50(  19)    0   1  |    0   3  |   69.13  204 |   69.12  204 |   69.09  204 |   69.19  217  CAA
 204  Florida Gulf Coast      =  69.09    2   5   75.09(  80)    0   0  |    0   0  |   69.13  203 |   69.14  203 |   68.79  214 |   67.25  251  ATLANTIC SUN
 205  Portland                =  69.07    3   5   73.74( 112)    0   0  |    0   0  |   69.02  206 |   69.08  205 |   69.26  199 |   70.21  189  WCC
 206  Louisiana Tech          =  69.04    4   4   69.55( 250)    0   0  |    0   1  |   69.01  207 |   69.06  206 |   69.07  205 |   70.08  191  SUN BELT
 207  Stony Brook             =  68.97    4   2   66.75( 330)    0   0  |    0   0  |   68.97  209 |   68.95  209 |   69.01  207 |   69.70  200  CAA
 208  Eastern Michigan        =  68.95    5   2   69.08( 270)    0   0  |    0   0  |   69.06  205 |   68.73  212 |   68.92  210 |   71.05  171  MAC
 209  Boston University       =  68.95    5   3   70.64( 216)    0   0  |    0   0  |   68.99  208 |   68.98  208 |   68.70  220 |   69.48  207  PATRIOT
 210  Cal Poly                =  68.83    2   4   78.93(  33)    0   1  |    0   1  |   68.83  210 |   68.82  211 |   68.87  212 |   69.59  203  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 211  UC Davis                =  68.75    5   4   65.69( 346)    0   0  |    0   0  |   68.69  211 |   68.66  213 |   69.20  200 |   69.49  206  MOUNTAIN WEST
 212  South Alabama           =  68.68    5   5   70.26( 230)    0   0  |    0   0  |   68.50  216 |   69.06  207 |   68.77  216 |   70.22  188  SUN BELT
 213  New Mexico State        =  68.64    1   6   73.42( 124)    0   1  |    0   2  |   68.58  214 |   68.56  217 |   69.09  203 |   67.44  248  CUSA
 214  Bradley                 =  68.63    2   6   70.97( 203)    0   0  |    0   0  |   68.54  215 |   68.59  215 |   69.09  202 |   69.62  202  MVC
 215  Drexel                  =  68.62    4   4   71.00( 200)    0   1  |    0   1  |   68.60  213 |   68.61  214 |   68.71  219 |   69.97  194  CAA
 216  Queens University       =  68.53    4   5   78.29(  39)    0   2  |    0   4  |   68.32  220 |   68.91  210 |   68.75  218 |   71.72  164  ATLANTIC SUN
 217  Jacksonville State      =  68.53    4   5   70.05( 237)    0   1  |    0   1  |   68.47  217 |   68.54  218 |   68.76  217 |   69.30  214  CUSA
 218  Pepperdine              =  68.52    3   4   69.36( 258)    0   0  |    0   0  |   68.61  212 |   68.52  219 |   68.14  228 |   66.69  259  WCC
 219  Tulane                  =  68.46    4   5   67.63( 306)    0   0  |    0   0  |   68.43  218 |   68.39  221 |   68.68  221 |   67.61  245  AMERICAN
 220  Buffalo                 =  68.42    1   5   75.44(  76)    0   0  |    0   1  |   68.38  219 |   68.40  220 |   68.65  222 |   67.18  254  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 221  Idaho State             =  68.38    2   5   78.41(  38)    0   1  |    0   1  |   68.30  221 |   68.34  222 |   68.79  215 |   67.67  243  BIG SKY
 222  Eastern Washington      =  68.32    1   7   81.24(  20)    0   0  |    0   0  |   68.23  222 |   68.57  216 |   68.23  226 |   69.56  204  BIG SKY
 223  North Dakota State      =  68.24    1   9   74.38(  99)    0   1  |    0   1  |   68.11  224 |   68.16  223 |   68.93  209 |   67.59  246  SUMMIT
 224  Indiana State           =  68.07    3   4   68.05( 295)    0   0  |    0   0  |   68.00  229 |   68.00  227 |   68.56  223 |   68.61  225  MVC
 225  Harvard                 =  68.04    1   8   72.31( 161)    0   1  |    0   1  |   68.02  227 |   67.96  228 |   68.32  224 |   66.03  270  IVY
 226  Northern Illinois       =  68.04    6   3   73.54( 117)    0   0  |    0   1  |   68.23  223 |   67.95  229 |   67.38  242 |   68.73  224  HORIZON
 227  UMass Lowell            =  68.00    5   4   71.59( 180)    0   0  |    0   1  |   68.09  225 |   68.08  224 |   67.49  238 |   66.95  256  AM. EAST
 228  Western Carolina        =  67.98    1   5   79.13(  31)    0   0  |    0   1  |   68.01  228 |   68.01  226 |   67.83  230 |   67.26  250  SOCON
 229  Delaware                =  67.92    3   4   73.78( 109)    0   1  |    0   2  |   67.99  230 |   67.89  232 |   67.69  233 |   67.21  252  CUSA
 230  Houston Christian       =  67.92    5   1   61.99( 365)    0   0  |    0   0  |   67.97  231 |   67.93  231 |   67.71  232 |   67.35  249  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 231  Chattanooga             =  67.90    4   4   69.27( 262)    0   1  |    0   1  |   68.02  226 |   68.04  225 |   67.08  247 |   66.18  269  SOCON
 232  Tarleton State          =  67.88    3   3   70.51( 220)    0   0  |    0   1  |   67.78  233 |   67.94  230 |   68.20  227 |   69.46  208  UAC
 233  Bethune-Cookman         =  67.77    0   7   83.12(  11)    0   1  |    0   2  |   67.85  232 |   67.78  233 |   67.39  241 |   64.13  293  SWAC
 234  Northeastern            =  67.76    3   6   74.74(  91)    0   1  |    0   2  |   67.76  234 |   67.77  234 |   67.78  231 |   66.26  267  CAA
 235  Utah Tech               =  67.71    1   6   82.05(  14)    0   1  |    0   1  |   67.62  237 |   67.62  239 |   68.25  225 |   68.48  229  BIG SKY
 236  UC Riverside            =  67.68    2   4   73.75( 111)    0   0  |    0   0  |   67.73  235 |   67.71  236 |   67.46  239 |   67.13  255  BIG WEST
 237  Youngstown State        =  67.66    4   4   73.27( 128)    0   0  |    0   2  |   67.66  236 |   67.65  237 |   67.66  234 |   70.83  175  HORIZON
 238  Central Michigan        =  67.53    3   4   76.40(  64)    0   0  |    0   1  |   67.56  238 |   67.62  238 |   67.26  244 |   68.50  228  MAC
 239  Charleston Southern     =  67.43    4   5   70.50( 222)    0   0  |    0   0  |   67.40  239 |   67.40  242 |   67.60  236 |   68.07  239  BIG SOUTH
 240  Long Beach State        =  67.36    3   5   74.76(  90)    0   1  |    0   1  |   67.34  240 |   67.36  243 |   67.40  240 |   68.96  219  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 241  California Baptist      =  67.32    3   5   66.94( 325)    0   0  |    0   0  |   66.78  250 |   67.71  235 |   68.95  208 |   70.29  186  BIG WEST
 242  Milwaukee               =  67.31    1   7   83.09(  12)    0   1  |    0   3  |   67.29  241 |   67.53  240 |   66.99  252 |   66.28  266  HORIZON
 243  Abilene Christian       =  67.26    3   3   72.07( 171)    0   0  |    0   0  |   67.20  242 |   67.20  244 |   67.59  237 |   68.74  223  UAC
 244  Lipscomb                =  67.10    3   7   76.17(  65)    0   1  |    0   4  |   67.11  244 |   67.11  245 |   67.08  248 |   68.13  237  ATLANTIC SUN
 245  Green Bay               =  67.07    2   6   73.08( 137)    0   0  |    0   2  |   67.11  243 |   67.07  246 |   66.90  253 |   66.55  261  HORIZON
 246  Robert Morris           =  67.04    1   7   76.82(  56)    0   0  |    0   1  |   66.89  245 |   66.88  249 |   67.94  229 |   68.37  232  HORIZON
 247  Missouri State          =  67.00    2   3   67.56( 309)    0   0  |    0   0  |   66.81  249 |   67.45  241 |   67.00  250 |   68.82  221  CUSA
 248  La Salle                =  66.95    4   4   66.82( 326)    0   1  |    0   1  |   66.89  246 |   66.91  247 |   67.28  243 |   68.56  227  A10
 249  East Carolina           =  66.87    3   5   66.11( 341)    0   0  |    0   0  |   66.88  247 |   66.88  250 |   66.83  254 |   65.61  275  AMERICAN
 250  Georgia State           =  66.81    2   6   69.16( 267)    0   0  |    0   0  |   66.86  248 |   66.91  248 |   66.45  264 |   62.76  317  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 251  Bellarmine              =  66.66    4   6   76.58(  61)    0   1  |    0   2  |   66.63  253 |   66.67  255 |   66.76  255 |   68.27  235  ATLANTIC SUN
 252  Oral Roberts            =  66.66    3   3   75.01(  84)    0   0  |    0   0  |   66.65  252 |   66.70  253 |   66.60  259 |   67.72  242  SUMMIT
 253  Vermont                 =  66.65    2   8   69.79( 243)    0   0  |    0   0  |   66.66  251 |   66.69  254 |   66.54  261 |   63.97  296  AM. EAST
 254  Northern Colorado       =  66.63    2   5   72.82( 141)    0   1  |    0   1  |   66.41  258 |   66.60  257 |   67.66  235 |   70.57  181  BIG SKY
 255  Quinnipiac              =  66.62    2   6   68.70( 273)    0   1  |    0   1  |   66.54  254 |   66.61  256 |   67.00  251 |   65.27  281  METRO
 256  Oakland                 =  66.60    1   9   85.13(   8)    0   2  |    0   4  |   66.43  257 |   66.72  251 |   67.11  245 |   69.31  212  HORIZON
 257  Purdue Fort Wayne       =  66.58    4   3   66.80( 328)    0   0  |    0   0  |   66.49  256 |   66.72  252 |   66.66  258 |   68.38  231  HORIZON
 258  Sacramento State        =  66.54    0   5   76.70(  58)    0   0  |    0   0  |   66.51  255 |   66.58  259 |   66.56  260 |   64.14  292  BIG WEST
 259  Southern Miss           =  66.38    4   5   68.72( 272)    0   1  |    0   1  |   66.37  259 |   66.35  262 |   66.48  263 |   68.21  236  SUN BELT
 260  Fairfield               =  66.36    6   2   63.08( 360)    0   0  |    0   1  |   66.12  262 |   66.53  260 |   67.08  246 |   69.37  210  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 261  Wofford                 =  66.34    3   5   73.33( 127)    0   1  |    0   2  |   66.25  261 |   66.34  263 |   66.75  256 |   68.11  238  SOCON
 262  Georgia Southern        =  66.34    3   7   69.34( 260)    0   0  |    0   0  |   66.28  260 |   66.36  261 |   66.51  262 |   65.87  271  SUN BELT
 263  Winthrop                =  66.24    1   7   67.63( 305)    0   1  |    0   1  |   66.12  263 |   66.10  264 |   67.02  249 |   65.63  274  BIG SOUTH
 264  UNC Asheville           =  66.11    3   6   71.40( 186)    0   0  |    0   1  |   66.02  264 |   65.99  266 |   66.71  257 |   66.87  258  BIG SOUTH
 265  North Dakota            =  65.99    4   4   69.78( 244)    0   0  |    0   1  |   65.89  266 |   66.04  265 |   66.33  267 |   67.62  244  SUMMIT
 266  Long Island University  =  65.97    1   8   73.43( 120)    0   0  |    0   0  |   65.90  265 |   65.92  267 |   66.34  266 |   65.47  277  NEC
 267  Longwood                =  65.89    4   4   68.07( 292)    0   0  |    0   0  |   65.89  268 |   65.88  269 |   65.94  271 |   67.18  253  BIG SOUTH
 268  Northern Kentucky       =  65.85    3   5   71.27( 193)    0   0  |    0   2  |   65.39  275 |   66.59  258 |   66.41  265 |   69.38  209  HORIZON
 269  Presbyterian            =  65.83    2   5   76.70(  57)    0   0  |    0   1  |   65.80  269 |   65.77  272 |   66.10  270 |   66.49  262  BIG SOUTH
 270  Cal State Bakersfield   =  65.80    4   3   68.56( 279)    0   0  |    0   0  |   65.89  267 |   65.89  268 |   65.23  281 |   64.65  286  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 271  South Dakota            =  65.77    3   6   67.75( 300)    0   1  |    0   1  |   65.66  271 |   65.80  270 |   66.17  269 |   64.59  287  SUMMIT
 272  Northern Arizona        =  65.68    1   6   80.15(  25)    0   1  |    0   1  |   65.74  270 |   65.80  271 |   65.24  280 |   63.73  299  BIG SKY
 273  Lindenwood              =  65.55    1   6   75.55(  74)    0   1  |    0   2  |   65.59  272 |   65.05  280 |   66.28  268 |   64.55  288  OVC
 274  Evansville              =  65.52    3   4   69.53( 251)    0   0  |    0   1  |   65.59  273 |   65.44  274 |   65.42  277 |   65.56  276  MVC
 275  Dartmouth               =  65.48    2   5   68.25( 287)    0   0  |    0   0  |   65.45  274 |   65.49  273 |   65.61  274 |   64.25  290  IVY
 276  Nicholls                =  65.31    1   7   73.26( 129)    0   0  |    0   1  |   65.28  276 |   65.27  275 |   65.56  276 |   65.01  282  SOUTHLAND
 277  Marist                  =  65.29    3   5   65.10( 352)    0   0  |    0   0  |   65.26  277 |   65.18  277 |   65.59  275 |   66.42  264  METRO
 278  Iona                    =  65.20    4   6   66.29( 336)    0   1  |    0   1  |   65.16  278 |   65.25  276 |   65.28  279 |   65.43  278  METRO
 279  LSU New Orleans         =  65.18    1   5   78.23(  41)    0   2  |    0   3  |   65.06  279 |   65.06  279 |   65.92  272 |   67.49  247  SOUTHLAND
 280  North Carolina A&T      =  64.96    3   2   62.19( 364)    0   0  |    0   0  |   64.95  280 |   64.98  281 |   64.96  284 |   65.36  280  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 281  Omaha                   =  64.92    2   5   74.05( 107)    0   2  |    0   2  |   64.73  281 |   65.12  278 |   65.38  278 |   66.42  263  SUMMIT
 282  Weber State             =  64.80    1   7   75.00(  85)    0   1  |    0   1  |   64.59  286 |   64.79  282 |   65.71  273 |   66.90  257  BIG SKY
 283  Southeast Missouri Stat =  64.73    1   6   73.44( 119)    0   0  |    0   0  |   64.72  282 |   64.69  283 |   64.83  287 |   64.90  284  OVC
 284  Grambling               =  64.70    3   5   73.42( 123)    0   1  |    0   1  |   64.71  283 |   64.68  284 |   64.71  288 |   65.84  272  SWAC
 285  SIU Edwardsville        =  64.68    1   6   73.19( 131)    0   1  |    0   2  |   64.70  284 |   64.50  287 |   64.96  283 |   63.98  295  OVC
 286  Ball State              =  64.68    1   5   75.50(  75)    0   0  |    0   1  |   64.65  285 |   64.63  285 |   64.90  285 |   63.74  298  MAC
 287  Northwestern State      =  64.59    1   5   75.30(  79)    0   0  |    0   1  |   64.54  287 |   64.56  286 |   64.86  286 |   64.17  291  SOUTHLAND
 288  IU Indianapolis         =  64.46    4   4   67.89( 297)    0   0  |    0   0  |   64.49  288 |   64.49  288 |   64.31  292 |   64.95  283  HORIZON
 289  Eastern Kentucky        =  64.36    1   5   71.51( 184)    0   0  |    0   0  |   64.48  289 |   64.15  289 |   64.22  293 |   63.57  302  UAC
 290  UMBC                    =  64.15    3   6   75.44(  77)    0   1  |    0   2  |   64.03  292 |   64.00  292 |   64.97  282 |   68.60  226  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 291  Lehigh                  =  64.08    3   5   67.03( 321)    0   0  |    0   1  |   64.37  290 |   63.38  300 |   64.12  295 |   64.09  294  PATRIOT
 292  Lafayette               =  64.08    3   6   68.60( 278)    0   0  |    0   0  |   64.08  291 |   64.07  291 |   64.10  296 |   62.33  321  PATRIOT
 293  Coastal Carolina        =  63.95    2   6   72.82( 142)    0   2  |    0   3  |   63.79  294 |   64.12  290 |   64.34  291 |   65.39  279  SUN BELT
 294  SE Louisiana            =  63.80    3   5   79.54(  29)    0   0  |    0   3  |   63.66  296 |   63.93  293 |   64.15  294 |   68.40  230  SOUTHLAND
 295  East Texas A&M          =  63.79    3   4   77.07(  55)    0   0  |    0   0  |   63.90  293 |   63.75  295 |   63.41  303 |   68.35  233  SOUTHLAND
 296  Brown                   =  63.71    3   7   66.16( 340)    0   0  |    0   0  |   63.69  295 |   63.65  296 |   63.92  297 |   62.35  320  IVY
 297  UNC Greensboro          =  63.61    2   5   69.49( 254)    0   0  |    0   0  |   63.63  297 |   63.61  297 |   63.51  301 |   62.66  318  SOCON
 298  Incarnate Word          =  63.57    0   7   77.68(  48)    0   0  |    0   1  |   63.44  299 |   63.35  302 |   64.52  290 |   63.80  297  SOUTHLAND
 299  Sacred Heart            =  63.56    3   4   66.94( 324)    0   0  |    0   0  |   63.49  298 |   63.54  298 |   63.89  298 |   64.73  285  METRO
 300  Navy                    =  63.46    4   5   66.02( 343)    0   0  |    0   0  |   63.07  304 |   63.79  294 |   64.52  289 |   69.01  218  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 301  Alabama A&M             =  63.41    3   3   65.94( 344)    0   0  |    0   0  |   63.37  300 |   63.44  299 |   63.52  300 |   63.50  303  SWAC
 302  Southern Utah           =  63.39    0   7   77.37(  50)    0   1  |    0   1  |   63.34  301 |   63.36  301 |   63.67  299 |   63.13  309  BIG SKY
 303  Prairie View A&M        =  63.17    0   6   86.93(   2)    0   2  |    0   3  |   63.20  302 |   63.18  303 |   63.07  304 |   62.24  325  SWAC
 304  Little Rock             =  63.09    2   5   70.40( 227)    0   0  |    0   0  |   63.10  303 |   63.13  304 |   63.00  306 |   63.11  310  UAC
 305  Hampton                 =  62.86    0   7   73.23( 130)    0   0  |    0   0  |   62.84  306 |   62.85  307 |   63.00  305 |   62.33  322  CAA
 306  New Hampshire           =  62.83    5   4   66.75( 331)    0   0  |    0   0  |   62.90  305 |   62.86  306 |   62.49  313 |   63.59  301  AM. EAST
 307  Stetson                 =  62.82    0   6   85.46(   6)    0   1  |    0   2  |   62.80  307 |   62.82  308 |   62.90  308 |   62.25  324  ATLANTIC SUN
 308  Jacksonville            =  62.64    1   6   78.83(  35)    0   1  |    0   2  |   62.62  309 |   62.62  309 |   62.77  309 |   62.80  316  ATLANTIC SUN
 309  Saint Peter's           =  62.58    1   7   70.62( 217)    0   0  |    0   0  |   62.45  310 |   62.38  311 |   63.48  302 |   63.14  308  METRO
 310  Louisiana               =  62.41    0   6   73.12( 136)    0   0  |    0   1  |   62.40  311 |   62.33  312 |   62.60  310 |   60.74  338  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 311  Central Connecticut     =  62.37    3   4   70.07( 235)    0   0  |    0   0  |   62.07  316 |   62.93  305 |   62.58  311 |   65.65  273  NEC
 312  Mercyhurst              =  62.28    2   6   75.65(  73)    0   0  |    0   2  |   62.26  313 |   62.19  314 |   62.57  312 |   64.33  289  NEC
 313  Wagner                  =  62.25    0   7   86.58(   4)    0   2  |    0   3  |   62.27  312 |   62.13  315 |   62.36  314 |   63.21  306  NEC
 314  UTSA                    =  62.22    4   4   64.59( 354)    0   0  |    0   0  |   62.71  308 |   61.15  329 |   62.10  317 |   62.85  314  AMERICAN
 315  Bryant                  =  62.19    3   6   70.01( 239)    0   0  |    0   0  |   62.24  314 |   62.27  313 |   61.82  320 |   61.47  332  AM. EAST
 316  The Citadel             =  62.15    3   4   70.25( 231)    0   0  |    0   0  |   62.13  315 |   62.10  316 |   62.31  315 |   62.20  328  SOCON
 317  Alabama State           =  62.04    1   4   80.12(  27)    0   0  |    0   1  |   62.06  317 |   62.04  317 |   61.97  319 |   63.27  304  SWAC
 318  Le Moyne                =  61.92    2   7   69.57( 249)    0   1  |    0   2  |   61.92  320 |   61.78  320 |   62.22  316 |   61.72  329  NEC
 319  North Alabama           =  61.91    2   3   80.38(  23)    0   1  |    0   1  |   62.00  318 |   61.97  318 |   61.42  323 |   63.22  305  UAC
 320  Kansas City             =  61.78    3   5   68.08( 291)    0   0  |    0   0  |   61.93  319 |   61.87  319 |   60.95  332 |   59.38  348  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 321  Detroit Mercy           =  61.72    1   7   76.03(  68)    0   1  |    0   2  |   61.09  328 |   62.54  310 |   62.92  307 |   66.37  265  HORIZON
 322  Morehead State          =  61.46    1   7   72.56( 150)    0   1  |    0   1  |   61.37  322 |   61.38  324 |   62.05  318 |   62.23  326  OVC
 323  Fairleigh Dickinson     =  61.37    5   3   70.42( 225)    0   1  |    0   1  |   61.12  327 |   61.76  321 |   61.71  321 |   66.58  260  NEC
 324  Maine                   =  61.36    4   6   68.54( 280)    0   0  |    0   0  |   61.37  321 |   61.35  325 |   61.29  326 |   62.26  323  AM. EAST
 325  Southern                =  61.34    0   7   89.35(   1)    0   3  |    0   5  |   61.24  324 |   61.43  323 |   61.62  322 |   63.70  300  SWAC
 326  Air Force               =  61.23    4   4   67.40( 313)    0   0  |    0   0  |   61.31  323 |   61.17  327 |   61.01  331 |   63.05  312  MOUNTAIN WEST
 327  Binghamton              =  61.14    5   4   66.77( 329)    0   0  |    0   0  |   61.19  325 |   61.15  328 |   60.92  334 |   62.21  327  AM. EAST
 328  West Florida            =  61.13    1   7   71.79( 177)    0   0  |    0   1  |   61.16  326 |   61.25  326 |   60.82  335 |   58.82  350  ATLANTIC SUN
 329  North Florida           =  61.07    3   5   71.26( 194)    0   2  |    0   2  |   61.08  329 |   61.05  330 |   61.07  328 |   63.05  311  ATLANTIC SUN
 330  New Haven               =  61.03    3   5   69.34( 259)    0   0  |    0   0  |   61.07  330 |   60.92  332 |   61.04  330 |   62.85  313  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 331  Cleveland State         =  60.96    2   5   71.58( 181)    0   0  |    0   1  |   60.65  332 |   61.55  322 |   61.15  327 |   62.85  315  HORIZON
 332  Stonehill               =  60.93    1   6   77.74(  45)    0   1  |    0   1  |   60.83  331 |   60.94  331 |   61.34  325 |   61.49  331  NEC
 333  West Georgia            =  60.65    1   6   70.15( 232)    0   0  |    0   0  |   60.53  333 |   60.70  333 |   61.07  329 |   61.18  334  UAC
 334  South Carolina Upstate  =  60.55    2   7   65.25( 351)    0   0  |    0   0  |   60.41  334 |   60.44  335 |   61.37  324 |   60.88  336  BIG SOUTH
 335  Manhattan               =  60.37    3   7   67.19( 319)    0   1  |    0   1  |   60.38  335 |   60.03  337 |   60.95  333 |   60.92  335  METRO
 336  VMI                     =  60.11    4   4   64.39( 356)    0   0  |    0   0  |   60.22  336 |   60.09  336 |   59.65  339 |   59.08  349  SOCON
 337  Mount St. Mary's        =  60.08    2   6   66.17( 339)    0   0  |    0   0  |   59.71  339 |   60.67  334 |   60.58  336 |   62.55  319  METRO
 338  Chicago State           =  59.86    3   8   75.71(  72)    0   1  |    0   2  |   60.01  337 |   59.32  340 |   60.21  337 |   63.18  307  NEC
 339  UAlbany                 =  59.83    3   6   65.29( 350)    0   0  |    0   0  |   59.81  338 |   59.75  338 |   60.12  338 |   61.19  333  AM. EAST
 340  Army                    =  59.58    3   6   64.71( 353)    0   1  |    0   1  |   59.70  340 |   59.30  341 |   59.60  340 |   60.61  339  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 341  North Carolina Central  =  59.55    0   6   73.73( 113)    0   0  |    0   0  |   59.62  341 |   59.61  339 |   59.18  344 |   56.56  357  MEAC
 342  Southern Indiana        =  59.14    0   8   69.66( 246)    0   1  |    0   1  |   59.16  342 |   59.16  343 |   59.03  345 |   56.27  359  OVC
 343  Bucknell                =  59.06    1   9   73.42( 121)    0   1  |    0   1  |   59.03  343 |   58.95  345 |   59.36  343 |   60.25  341  PATRIOT
 344  Norfolk State           =  59.00    1   8   74.88(  86)    0   0  |    0   1  |   58.77  345 |   59.29  342 |   59.45  341 |   60.76  337  MEAC
 345  Niagara                 =  58.96    3   6   66.72( 332)    0   1  |    0   2  |   58.86  344 |   58.96  344 |   59.40  342 |   60.20  342  METRO
 346  Texas Southern          =  58.56    0   8   80.22(  24)    0   0  |    0   2  |   58.53  346 |   58.55  346 |   58.72  349 |   59.51  346  SWAC
 347  Loyola Maryland         =  58.36    1   6   72.89( 140)    0   1  |    0   1  |   58.22  351 |   58.41  347 |   58.85  347 |   60.34  340  PATRIOT
 348  Eastern Illinois        =  58.34    0   8   85.44(   7)    0   3  |    0   4  |   58.29  349 |   58.24  350 |   58.77  348 |   60.13  343  OVC
 349  Jackson State           =  58.31    2   6   82.03(  15)    0   1  |    0   3  |   58.39  347 |   58.32  348 |   57.91  352 |   61.55  330  SWAC
 350  UL Monroe               =  58.26    0   9   80.40(  22)    0   0  |    0   3  |   58.38  348 |   58.11  351 |   58.00  351 |   56.55  358  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 351  Maryland Eastern Shore  =  58.22    0   9   77.72(  46)    0   0  |    0   0  |   58.25  350 |   58.24  349 |   58.07  350 |   57.52  356  MEAC
 352  NJIT                    =  57.98    2   9   70.67( 212)    0   0  |    0   0  |   57.80  352 |   57.90  352 |   58.91  346 |   59.82  345  AM. EAST
 353  South Carolina State    =  57.65    2   6   69.18( 266)    0   0  |    0   0  |   57.72  353 |   57.63  353 |   57.41  353 |   58.00  354  MEAC
 354  Western Illinois        =  57.43    1   9   69.61( 248)    0   0  |    0   2  |   57.49  354 |   57.37  354 |   57.32  354 |   53.90  363  OVC
 355  Delaware State          =  57.28    1   6   67.80( 299)    0   0  |    0   0  |   57.33  355 |   57.33  355 |   56.99  356 |   55.04  361  MEAC
 356  Coppin State            =  57.04    0   8   81.81(  18)    0   0  |    0   0  |   57.11  356 |   57.14  356 |   56.53  357 |   53.66  364  MEAC
 357  Holy Cross              =  56.56    1   8   67.86( 298)    0   0  |    0   0  |   56.45  357 |   56.47  357 |   57.22  355 |   58.39  351  PATRIOT
 358  Gardner-Webb            =  56.22    1   6   74.60(  94)    0   2  |    0   2  |   56.22  358 |   56.23  358 |   56.17  358 |   54.96  362  BIG SOUTH
 359  Morgan State            =  55.85    2   5   62.66( 363)    0   0  |    0   0  |   55.71  359 |   56.16  359 |   55.87  361 |   57.74  355  MEAC
 360  Rider                   =  55.34    2   8   71.38( 189)    0   2  |    0   3  |   55.24  361 |   55.24  362 |   55.95  359 |   58.37  352  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 04
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.13]                                               [  4.12]       [  4.13]       [  4.18]       [  3.01]
 361  Canisius                =  55.32    3   6   65.55( 348)    0   0  |    0   0  |   55.16  362 |   55.37  361 |   55.94  360 |   59.42  347  METRO
 362  Mississippi Valley Stat =  55.24    0   7   86.66(   3)    0   1  |    0   2  |   55.30  360 |   55.39  360 |   54.70  363 |   50.68  365  SWAC
 363  Florida A&M             =  54.59    0   8   71.55( 182)    0   0  |    0   1  |   54.41  363 |   54.36  363 |   55.79  362 |   58.01  353  SWAC
 364  Alcorn State            =  50.88    0  10   80.41(  21)    0   1  |    0   3  |   50.60  364 |   51.35  364 |   51.18  365 |   56.03  360  SWAC
 365  Arkansas-Pine Bluff     =  50.26    0   9   85.55(   5)    0   1  |    0   6  |   49.70  365 |   50.89  365 |   51.49  364 |   59.96  344  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         85.91     16   Vanderbilt
   2  BIG 12                      85.49     16   Houston
   3  BIG TEN                     85.42     18   Illinois
   4  BIG EAST                    83.75     11   St. John's
   5  ACC                         83.22     18   Duke
   6  PAC-12                      81.02      9   Gonzaga
   7  A10                         76.32     14   Saint Louis
   8  MOUNTAIN WEST               75.14     10   New Mexico
   9  WCC                         74.50     10   Saint Mary's
  10  AMERICAN                    73.81     13   South Florida
  11  MVC                         72.45     11   Murray State
  12  CUSA                        71.02     10   Sam Houston
  13  MAC                         70.65     12   Miami (OH)
  14  BIG WEST                    70.29     12   UC Santa Barbara
  15  CAA                         69.65     13   UNC Wilmington
  16  IVY                         69.64      8   Yale
  17  BIG SKY                     68.61     11   Montana State
  18  SOUTHLAND                   68.50     12   McNeese
  19  SUN BELT                    68.08     14   Arkansas State
  20  SOCON                       67.67     11   Furman
  21  SUMMIT                      67.27      8   St. Thomas
  22  HORIZON                     66.86     12   Wright State
  23  BIG SOUTH                   66.61      9   High Point
  24  UAC                         66.50      9   Central Arkansas
  25  ATLANTIC SUN                64.88      8   Florida Gulf Coast
  26  OVC                         63.66      9   UT Martin
  27  PATRIOT                     63.39     10   Colgate
  28  METRO                       63.12     13   Siena
  29  AM. EAST                    62.68      9   UMass Lowell
  30  NEC                         62.00      9   Long Island University
  31  MEAC                        59.37      8   Howard
  32  SWAC                        59.19     12   Bethune-Cookman
```
