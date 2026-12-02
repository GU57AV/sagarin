# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-01. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 01 Tuesday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 4.21 = 9.2 points. The chance of winning is about
NORMDIST(margin / 11.4): favoured by 9.2, the home team wins 79% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
   1  Illinois                = 101.17    7   1   70.03( 235)    1   1  |    1   1  |  101.54    1 |  100.81    1 |  100.24    1 |   93.25    5  BIG TEN
   2  Houston                 =  95.91    8   0   74.08( 118)    2   0  |    2   0  |   95.99    2 |   96.04    2 |   95.35    3 |   95.03    2  BIG 12
   3  Duke                    =  95.69    6   2   80.10(  28)    2   2  |    2   2  |   95.83    3 |   95.36    3 |   95.71    2 |   94.47    3  ACC
   4  Arizona                 =  94.10    8   1   78.95(  37)    1   1  |    3   1  |   94.05    4 |   94.06    4 |   94.36    4 |   95.21    1  BIG 12
   5  Vanderbilt              =  93.49    8   0   68.21( 292)    0   0  |    1   0  |   93.58    5 |   93.57    5 |   92.96    5 |   91.23    7  SEC
   6  St. John's              =  92.55    8   1   72.85( 143)    1   1  |    1   1  |   92.63    6 |   92.43    6 |   92.41    6 |   90.24   12  BIG EAST
   7  UConn                   =  92.35    5   2   77.26(  58)    1   2  |    2   2  |   92.38    7 |   92.42    7 |   92.09    7 |   90.43   10  BIG EAST
   8  Florida                 =  91.61    7   2   81.65(  16)    1   2  |    3   2  |   91.66    8 |   91.62    8 |   91.38    8 |   93.25    4  SEC
   9  Kansas                  =  91.37    8   1   75.62(  77)    0   1  |    1   1  |   91.48    9 |   91.51    9 |   90.63   10 |   89.72   15  BIG 12
  10  Gonzaga                 =  91.05    5   2   78.76(  39)    0   0  |    2   1  |   91.18   10 |   90.84   12 |   90.88    9 |   88.56   19  PAC-12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
  11  Michigan State          =  90.88    6   1   74.93(  95)    1   1  |    2   1  |   90.90   12 |   90.99   11 |   90.56   11 |   91.50    6  BIG TEN
  12  Utah State              =  90.87    7   1   70.33( 219)    0   0  |    1   0  |   91.06   11 |   90.73   13 |   90.27   12 |   86.72   25  PAC-12
  13  UCLA                    =  90.39    8   1   70.38( 218)    1   0  |    1   1  |   90.64   13 |   90.34   14 |   89.44   19 |   87.59   23  BIG TEN
  14  Nebraska                =  90.25    7   0   68.29( 290)    0   0  |    0   0  |   90.32   15 |   90.31   15 |   89.83   16 |   89.93   14  BIG TEN
  15  Miami                   =  90.23    7   2   69.21( 265)    2   1  |    2   2  |   90.39   14 |   89.93   18 |   90.09   14 |   86.47   26  ACC
  16  Michigan                =  90.19    5   4   77.83(  52)    0   2  |    1   2  |   89.83   19 |   91.00   10 |   90.19   13 |   90.51    9  BIG TEN
  17  Virginia                =  90.14    9   0   71.03( 196)    0   0  |    2   0  |   90.23   16 |   90.16   16 |   89.73   17 |   90.30   11  ACC
  18  Texas Tech              =  90.04    7   1   72.72( 148)    1   1  |    2   1  |   90.13   17 |   90.10   17 |   89.59   18 |   89.43   16  BIG 12
  19  Texas                   =  89.77    9   0   68.68( 277)    1   0  |    3   0  |   89.88   18 |   89.86   19 |   89.14   22 |   89.36   17  SEC
  20  Iowa                    =  89.39    6   2   72.35( 160)    0   0  |    1   0  |   89.41   20 |   89.37   21 |   89.35   20 |   86.01   28  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
  21  Iowa State              =  89.38    5   3   70.86( 202)    0   2  |    1   2  |   89.29   21 |   89.31   22 |   89.85   15 |   88.65   18  BIG 12
  22  Louisville              =  89.27    7   2   79.86(  31)    3   1  |    3   1  |   89.18   22 |   89.48   20 |   89.28   21 |   89.97   13  ACC
  23  Alabama                 =  88.98    6   2   75.09(  89)    0   1  |    0   2  |   89.02   23 |   88.96   23 |   88.84   23 |   87.97   21  SEC
  24  BYU                     =  88.28    7   1   73.91( 121)    0   0  |    1   1  |   88.32   24 |   88.40   24 |   87.93   25 |   88.34   20  BIG 12
  25  Tennessee               =  88.16    8   1   75.08(  90)    2   1  |    3   1  |   88.15   25 |   88.15   25 |   88.20   24 |   90.60    8  SEC
  26  Texas A&M               =  87.59    7   1   70.91( 200)    0   0  |    3   0  |   87.73   26 |   87.70   26 |   86.77   31 |   85.37   30  SEC
  27  Saint Mary's            =  87.58    7   2   75.86(  72)    1   1  |    2   1  |   87.65   27 |   87.60   27 |   87.22   28 |   85.73   29  WCC
  28  Arkansas                =  87.15    5   3   75.32(  85)    0   2  |    1   3  |   87.07   30 |   87.16   29 |   87.45   26 |   86.79   24  SEC
  29  Ole Miss                =  87.10    7   1   73.54( 129)    1   1  |    1   1  |   87.21   29 |   87.30   28 |   86.28   32 |   84.37   37  SEC
  30  Indiana                 =  86.99    9   0   70.16( 230)    0   0  |    1   0  |   87.03   31 |   86.99   30 |   86.84   30 |   87.89   22  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
  31  USC                     =  86.96    7   1   72.00( 170)    0   1  |    0   1  |   87.44   28 |   86.29   35 |   86.15   33 |   82.71   53  BIG TEN
  32  Auburn                  =  86.95    5   3   76.48(  66)    0   1  |    0   2  |   86.96   32 |   86.93   31 |   86.93   29 |   83.53   42  SEC
  33  Purdue                  =  86.72    4   5   74.53( 104)    0   2  |    0   2  |   86.68   33 |   86.56   33 |   87.23   27 |   83.26   45  BIG TEN
  34  West Virginia           =  86.58    6   2   74.32( 107)    0   2  |    2   2  |   86.66   34 |   86.66   32 |   86.08   34 |   83.60   41  BIG 12
  35  Baylor                  =  86.28    5   3   74.96(  92)    1   2  |    1   3  |   86.38   35 |   86.43   34 |   85.62   37 |   82.91   50  BIG 12
  36  TCU                     =  86.00    6   2   72.57( 154)    1   0  |    2   1  |   86.08   37 |   86.04   37 |   85.62   36 |   83.80   39  BIG 12
  37  LSU                     =  85.96    9   0   69.40( 257)    1   0  |    1   0  |   86.11   36 |   86.12   36 |   84.99   39 |   86.13   27  SEC
  38  Ohio State              =  85.53    5   3   71.69( 177)    0   3  |    0   3  |   85.50   38 |   85.49   38 |   85.71   35 |   84.39   35  BIG TEN
  39  North Carolina          =  85.33    5   3   73.10( 142)    0   0  |    0   2  |   85.34   40 |   85.32   40 |   85.33   38 |   82.97   49  ACC
  40  Cincinnati              =  85.27    7   1   71.57( 179)    0   0  |    0   1  |   85.32   41 |   85.32   39 |   84.98   40 |   84.93   32  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
  41  Missouri                =  85.04    7   2   63.30( 359)    0   0  |    1   2  |   85.49   39 |   84.41   42 |   84.28   43 |   80.59   68  SEC
  42  Saint Louis             =  84.84    4   4   78.08(  47)    0   0  |    1   1  |   85.24   42 |   83.94   46 |   84.77   41 |   82.52   56  A10
  43  Pittsburgh              =  84.61    9   0   75.45(  82)    0   0  |    1   0  |   84.71   44 |   84.67   41 |   84.06   45 |   84.38   36  ACC
  44  Oklahoma State          =  84.45    6   2   70.19( 224)    0   0  |    0   2  |   84.82   43 |   83.98   45 |   83.73   46 |   80.47   72  BIG 12
  45  NC State                =  84.26    7   2   68.14( 298)    0   0  |    0   0  |   84.28   46 |   84.29   43 |   84.11   44 |   83.21   47  ACC
  46  Marquette               =  84.11    5   4   70.82( 203)    0   2  |    0   4  |   84.48   45 |   83.61   49 |   83.46   49 |   77.61   90  BIG EAST
  47  Wisconsin               =  84.07    6   2   69.02( 269)    0   0  |    0   0  |   84.04   48 |   83.83   47 |   84.67   42 |   84.66   34  BIG TEN
  48  San Diego State         =  84.01    6   2   74.19( 112)    0   2  |    0   2  |   84.08   47 |   84.04   44 |   83.68   47 |   82.90   51  PAC-12
  49  Florida State           =  83.72    7   2   66.04( 338)    0   2  |    0   2  |   83.78   49 |   83.78   48 |   83.31   50 |   81.08   63  ACC
  50  Minnesota               =  83.49    7   1   71.47( 182)    0   0  |    2   0  |   83.64   50 |   83.57   50 |   82.68   54 |   82.13   59  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
  51  New Mexico              =  83.37    5   2   70.23( 222)    1   0  |    1   0  |   83.42   51 |   83.52   51 |   82.90   53 |   82.65   55  MOUNTAIN WEST
  52  Georgia                 =  83.34    7   2   71.10( 193)    0   0  |    1   1  |   83.31   52 |   83.30   52 |   83.57   48 |   85.08   31  SEC
  53  Seton Hall              =  83.03    7   1   72.07( 169)    0   1  |    2   1  |   83.03   54 |   82.95   53 |   83.13   51 |   84.88   33  BIG EAST
  54  Creighton               =  83.01    7   2   80.23(  26)    3   1  |    4   1  |   83.26   53 |   82.40   56 |   83.10   52 |   83.92   38  BIG EAST
  55  DePaul                  =  82.68    7   1   69.48( 255)    0   0  |    1   1  |   82.76   55 |   82.79   54 |   82.11   60 |   80.82   66  BIG EAST
  56  Grand Canyon            =  82.51    7   0   64.74( 353)    0   0  |    1   0  |   82.58   56 |   82.47   55 |   82.30   59 |   83.08   48  MOUNTAIN WEST
  57  Wichita State           =  82.42    7   1   73.12( 141)    0   0  |    0   1  |   82.51   57 |   82.28   59 |   82.32   58 |   82.41   57  AMERICAN
  58  South Florida           =  82.34    5   3   71.32( 188)    0   0  |    1   0  |   82.35   58 |   82.27   60 |   82.45   56 |   80.70   67  AMERICAN
  59  Villanova               =  82.26    6   3   72.31( 161)    1   1  |    1   2  |   82.21   59 |   82.31   58 |   82.34   57 |   83.41   44  BIG EAST
  60  Kentucky                =  82.10    4   3   71.37( 185)    0   1  |    0   2  |   82.03   60 |   81.97   62 |   82.62   55 |   83.46   43  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
  61  Virginia Tech           =  82.00    7   2   71.71( 175)    1   0  |    1   2  |   82.02   61 |   82.31   57 |   81.32   67 |   82.21   58  ACC
  62  VCU                     =  81.86    5   2   75.73(  76)    0   0  |    0   0  |   81.83   64 |   81.84   65 |   81.99   61 |   83.22   46  A10
  63  Xavier                  =  81.84    6   2   72.14( 167)    0   2  |    1   2  |   81.94   62 |   82.10   61 |   80.89   71 |   79.98   77  BIG EAST
  64  Nevada                  =  81.82    5   2   74.78(  99)    0   0  |    1   0  |   81.87   63 |   81.88   64 |   81.53   66 |   80.92   65  MOUNTAIN WEST
  65  Boise State             =  81.78    6   2   71.85( 172)    0   1  |    0   1  |   81.72   65 |   81.94   63 |   81.70   63 |   81.02   64  PAC-12
  66  SMU                     =  81.62    7   2   65.82( 344)    0   1  |    0   2  |   81.69   66 |   81.41   69 |   81.69   64 |   82.89   52  ACC
  67  Santa Clara             =  81.60    7   2   72.71( 149)    0   0  |    0   0  |   81.56   67 |   81.61   66 |   81.77   62 |   83.64   40  WCC
  68  California              =  81.50    5   2   71.33( 187)    0   1  |    1   2  |   81.52   69 |   81.43   68 |   81.55   65 |   80.48   71  ACC
  69  Notre Dame              =  81.40    8   1   68.36( 288)    0   1  |    1   1  |   81.49   70 |   81.49   67 |   80.85   72 |   81.97   60  ACC
  70  Wyoming                 =  81.38    5   2   71.82( 173)    0   0  |    0   1  |   81.54   68 |   81.15   72 |   81.13   68 |   77.87   89  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
  71  Butler                  =  81.28    5   3   68.88( 271)    0   1  |    0   2  |   81.31   71 |   81.36   70 |   81.05   70 |   78.25   84  BIG EAST
  72  Wake Forest             =  81.21    6   3   71.19( 191)    0   1  |    0   2  |   81.23   73 |   81.21   71 |   81.09   69 |   80.05   76  ACC
  73  George Washington       =  81.00    6   2   64.31( 358)    0   0  |    0   0  |   81.27   72 |   80.54   74 |   80.67   73 |   77.33   94  A10
  74  Oregon                  =  80.59    4   4   77.66(  54)    0   3  |    0   3  |   80.67   74 |   80.68   73 |   80.08   76 |   77.40   93  BIG TEN
  75  Providence              =  80.46    6   3   73.23( 137)    0   3  |    0   3  |   80.50   75 |   80.52   75 |   80.21   75 |   81.16   62  BIG EAST
  76  UCF                     =  80.17    6   3   71.36( 186)    0   1  |    0   1  |   80.09   77 |   80.13   76 |   80.59   74 |   80.58   69  BIG 12
  77  High Point              =  80.02    8   0   68.68( 278)    0   0  |    1   0  |   80.11   76 |   80.02   77 |   79.62   81 |   82.68   54  BIG SOUTH
  78  Arizona State           =  79.86    6   2   67.24( 317)    0   0  |    0   1  |   79.86   80 |   79.95   78 |   79.69   78 |   79.62   80  BIG 12
  79  Mississippi State       =  79.80    5   3   74.10( 117)    0   0  |    0   0  |   79.93   79 |   79.92   79 |   78.99   87 |   77.30   95  SEC
  80  Syracuse                =  79.73    6   2   68.43( 286)    0   1  |    0   2  |   79.97   78 |   79.22   86 |   79.65   80 |   80.22   73  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
  81  Colorado                =  79.68    4   4   74.15( 115)    0   0  |    0   1  |   79.68   81 |   79.66   80 |   79.76   77 |   77.57   92  BIG 12
  82  Murray State            =  79.54    7   1   68.17( 295)    0   0  |    1   1  |   79.66   82 |   79.65   81 |   78.82   89 |   78.25   85  MVC
  83  Stanford                =  79.43    6   3   70.45( 216)    0   0  |    0   1  |   79.40   85 |   79.37   85 |   79.68   79 |   79.22   81  ACC
  84  Georgetown              =  79.43    6   2   69.01( 270)    0   2  |    0   2  |   79.42   84 |   79.50   82 |   79.34   84 |   80.19   74  BIG EAST
  85  South Carolina          =  79.42    7   1   67.23( 321)    0   0  |    1   1  |   79.46   83 |   79.38   84 |   79.32   85 |   80.08   75  SEC
  86  Rutgers                 =  79.30    5   3   70.02( 237)    0   1  |    0   2  |   79.39   86 |   79.39   83 |   78.73   91 |   76.12  106  BIG TEN
  87  Washington              =  79.21    5   2   69.05( 268)    0   1  |    0   1  |   79.15   88 |   79.15   87 |   79.57   82 |   81.93   61  BIG TEN
  88  George Mason            =  79.12    7   1   62.39( 362)    0   0  |    0   0  |   79.12   89 |   79.11   88 |   79.14   86 |   77.00   99  A10
  89  Memphis                 =  79.05    6   2   80.72(  21)    2   1  |    2   1  |   79.26   87 |   78.88   90 |   78.46   93 |   80.54   70  AMERICAN
  90  Oregon State            =  78.76    9   0   65.72( 346)    0   0  |    0   0  |   78.93   90 |   78.86   91 |   77.84   97 |   78.11   87  PAC-12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
  91  Davidson                =  78.69    6   2   70.55( 211)    0   0  |    0   0  |   78.79   91 |   78.54   95 |   78.56   92 |   76.60  103  A10
  92  Tulsa                   =  78.69    4   3   70.71( 206)    0   0  |    0   0  |   78.68   92 |   78.64   92 |   78.82   90 |   78.19   86  AMERICAN
  93  Oklahoma                =  78.64    5   3   66.32( 335)    0   0  |    1   1  |   78.46   94 |   78.64   93 |   79.44   83 |   79.94   78  SEC
  94  Clemson                 =  78.56    4   5   71.74( 174)    0   0  |    0   2  |   78.47   93 |   78.56   94 |   78.93   88 |   78.68   82  ACC
  95  Illinois State          =  78.42    2   4   80.10(  29)    0   0  |    0   2  |   78.43   95 |   78.43   96 |   78.38   94 |   76.01  107  MVC
  96  Seattle U               =  78.19    6   3   67.42( 313)    0   0  |    0   0  |   77.79   98 |   79.05   89 |   78.26   95 |   74.32  128  WCC
  97  Wright State            =  78.05    5   2   72.45( 156)    0   0  |    0   0  |   78.21   96 |   78.20   97 |   77.06  102 |   75.75  113  HORIZON
  98  Maryland                =  77.77    3   5   75.57(  80)    0   2  |    0   3  |   78.00   97 |   77.43  102 |   77.44   98 |   73.33  144  BIG TEN
  99  Colorado State          =  77.74    6   3   72.35( 159)    0   1  |    0   1  |   77.60  100 |   77.98   98 |   77.89   96 |   78.29   83  PAC-12
 100  UC Santa Barbara        =  77.57    5   0   67.32( 314)    0   0  |    0   0  |   77.69   99 |   77.63   99 |   76.96  103 |   76.20  104  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 101  Miami (OH)              =  77.48    5   0   68.50( 285)    0   0  |    0   0  |   77.51  101 |   77.47  101 |   77.40  100 |   79.65   79  MAC
 102  McNeese                 =  77.38    2   2   74.77( 101)    0   0  |    0   0  |   77.33  102 |   77.51  100 |   77.37  101 |   78.09   88  SOUTHLAND
 103  Akron                   =  77.15    3   3   70.00( 238)    0   0  |    0   0  |   77.12  104 |   77.05  103 |   77.42   99 |   75.89  110  MAC
 104  Sam Houston             =  77.07    2   4   86.06(   8)    0   2  |    0   2  |   77.20  103 |   76.91  104 |   76.84  104 |   75.29  116  CUSA
 105  Penn State              =  76.71    7   2   64.57( 355)    0   0  |    0   1  |   76.77  106 |   76.75  105 |   76.37  107 |   75.87  111  BIG TEN
 106  St. Bonaventure         =  76.70    7   1   67.47( 312)    0   0  |    0   0  |   76.77  105 |   76.70  106 |   76.40  106 |   76.64  102  A10
 107  Texas State             =  76.55    9   0   65.74( 345)    0   0  |    0   0  |   76.73  107 |   76.51  109 |   75.85  113 |   74.68  123  PAC-12
 108  Boston College          =  76.55    7   2   68.67( 279)    0   0  |    0   1  |   76.61  108 |   76.60  108 |   76.19  108 |   76.84  101  ACC
 109  Northwestern            =  76.36    5   4   70.18( 225)    0   0  |    0   1  |   76.17  109 |   76.65  107 |   76.60  105 |   77.59   91  BIG TEN
 110  UNLV                    =  76.04    5   3   73.44( 133)    0   1  |    0   2  |   76.02  110 |   76.04  110 |   76.18  109 |   76.99  100  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 111  Stephen F. Austin       =  75.95    4   2   72.64( 153)    0   0  |    0   0  |   75.91  115 |   75.92  112 |   76.17  110 |   77.15   97  SOUTHLAND
 112  Montana State           =  75.93    3   4   78.71(  40)    0   2  |    0   2  |   75.97  113 |   75.98  111 |   75.70  114 |   74.11  132  BIG SKY
 113  Rhode Island            =  75.91    7   1   63.23( 360)    0   0  |    0   0  |   76.01  111 |   75.89  113 |   75.51  115 |   75.47  114  A10
 114  Washington State        =  75.91    3   5   78.01(  49)    0   1  |    0   1  |   75.92  114 |   75.85  115 |   75.98  112 |   73.79  137  PAC-12
 115  Western Kentucky        =  75.89    4   3   77.17(  59)    0   1  |    0   1  |   76.00  112 |   75.88  114 |   75.45  118 |   74.61  125  CUSA
 116  Dayton                  =  75.56    4   4   69.71( 242)    0   0  |    0   1  |   75.41  118 |   75.59  117 |   76.13  111 |   75.81  112  A10
 117  Utah Valley             =  75.53    4   2   72.39( 157)    0   0  |    0   0  |   75.49  117 |   75.72  116 |   75.38  119 |   77.22   96  BIG WEST
 118  UC Irvine               =  75.53    2   3   75.59(  79)    0   0  |    0   0  |   75.51  116 |   75.57  118 |   75.51  116 |   74.08  133  BIG WEST
 119  Kansas State            =  75.12    3   5   76.13(  68)    0   3  |    0   3  |   75.25  119 |   74.83  122 |   75.13  120 |   75.18  117  BIG 12
 120  Belmont                 =  75.10    3   4   72.68( 152)    0   0  |    0   0  |   75.03  120 |   75.08  119 |   75.46  117 |   75.94  109  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 121  Pacific                 =  74.89    5   2   67.23( 320)    0   0  |    0   0  |   74.87  121 |   74.91  120 |   74.93  122 |   74.97  119  WCC
 122  Saint Joseph's          =  74.89    6   1   67.80( 307)    0   0  |    0   0  |   74.87  122 |   74.85  121 |   75.02  121 |   77.14   98  A10
 123  St. Thomas              =  74.59    4   6   70.73( 204)    0   0  |    0   1  |   74.67  123 |   74.31  124 |   74.76  123 |   71.03  171  SUMMIT
 124  Charlotte               =  74.52    6   2   71.41( 183)    0   0  |    0   0  |   74.56  124 |   74.56  123 |   74.24  124 |   75.06  118  AMERICAN
 125  UNC Wilmington          =  74.15    6   1   67.99( 303)    0   0  |    0   0  |   74.14  125 |   74.18  125 |   74.14  125 |   75.98  108  CAA
 126  North Texas             =  73.65    4   3   73.18( 139)    0   0  |    0   0  |   73.63  126 |   73.70  126 |   73.66  129 |   74.66  124  AMERICAN
 127  Liberty                 =  73.56    4   4   73.12( 140)    0   0  |    0   0  |   73.54  129 |   73.50  128 |   73.76  127 |   73.77  138  CUSA
 128  Duquesne                =  73.55    5   2   68.27( 291)    0   0  |    0   0  |   73.54  128 |   73.51  127 |   73.67  128 |   75.35  115  A10
 129  Yale                    =  73.53    5   4   73.28( 136)    0   0  |    0   1  |   73.46  130 |   73.47  129 |   73.96  126 |   76.18  105  IVY
 130  Richmond                =  73.44    6   3   70.51( 213)    0   0  |    0   0  |   73.56  127 |   73.36  132 |   73.10  137 |   74.31  129  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 131  Cal State Fullerton     =  73.38    3   2   77.95(  50)    0   1  |    0   2  |   73.41  132 |   73.38  131 |   73.24  135 |   73.22  146  BIG WEST
 132  Furman                  =  73.38    6   2   69.34( 261)    0   0  |    0   0  |   73.43  131 |   73.45  130 |   73.02  138 |   73.36  143  SOCON
 133  Florida Atlantic        =  73.33    4   2   69.33( 262)    0   0  |    0   0  |   73.29  133 |   73.29  134 |   73.56  131 |   74.87  121  AMERICAN
 134  UAB                     =  73.22    4   3   70.09( 233)    0   0  |    0   0  |   73.17  135 |   73.13  136 |   73.62  130 |   74.11  131  AMERICAN
 135  Fordham                 =  73.22    7   2   67.48( 311)    0   1  |    0   1  |   73.17  134 |   73.34  133 |   73.16  136 |   74.90  120  A10
 136  UIC                     =  73.16    4   3   65.93( 339)    0   0  |    0   1  |   73.14  137 |   73.12  137 |   73.32  134 |   74.05  134  MVC
 137  Utah                    =  73.11    3   3   68.75( 275)    0   0  |    0   1  |   73.04  138 |   73.10  138 |   73.43  132 |   74.02  135  BIG 12
 138  Marshall                =  73.07    4   4   69.74( 241)    0   0  |    0   2  |   73.14  136 |   73.13  135 |   72.67  145 |   70.54  183  SUN BELT
 139  Fresno State            =  72.94    5   2   67.64( 309)    0   0  |    0   0  |   72.87  141 |   72.88  140 |   73.36  133 |   74.69  122  PAC-12
 140  James Madison           =  72.91    5   2   70.88( 201)    0   0  |    0   0  |   73.00  139 |   72.86  142 |   72.63  146 |   72.76  152  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 141  Central Arkansas        =  72.83    3   3   77.81(  53)    0   0  |    0   3  |   72.88  140 |   72.84  143 |   72.59  148 |   72.88  149  UAC
 142  Portland State          =  72.79    3   4   78.39(  41)    0   0  |    0   1  |   72.74  142 |   72.89  139 |   72.86  139 |   73.30  145  BIG SKY
 143  Towson                  =  72.78    5   4   69.60( 251)    0   0  |    0   0  |   72.74  143 |   72.88  141 |   72.81  142 |   72.19  158  CAA
 144  Toledo                  =  72.74    3   4   74.82(  97)    0   1  |    0   1  |   72.70  144 |   72.80  144 |   72.76  143 |   73.02  148  MAC
 145  Arkansas State          =  72.65    6   2   68.02( 301)    0   1  |    0   1  |   72.55  147 |   72.78  145 |   72.84  141 |   74.59  126  SUN BELT
 146  Valparaiso              =  72.63    4   2   70.14( 231)    0   0  |    1   0  |   72.69  145 |   72.59  146 |   72.44  149 |   73.74  139  MVC
 147  San Diego               =  72.46    7   1   68.04( 300)    0   0  |    0   0  |   72.55  146 |   72.36  152 |   72.28  154 |   74.21  130  WCC
 148  App State               =  72.46    5   3   74.48( 106)    0   0  |    0   1  |   72.52  148 |   72.52  147 |   72.05  157 |   73.65  140  SUN BELT
 149  Southern Illinois       =  72.46    2   5   69.41( 256)    0   0  |    0   0  |   72.42  149 |   72.41  149 |   72.70  144 |   70.10  195  MVC
 150  Hawai'i                 =  72.40    3   3   69.71( 244)    0   0  |    0   0  |   72.31  154 |   72.37  151 |   72.86  140 |   73.59  141  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 151  Loyola Marymount        =  72.38    4   4   68.09( 299)    0   0  |    0   0  |   72.32  153 |   72.40  150 |   72.62  147 |   71.27  167  WCC
 152  William & Mary          =  72.32    4   3   71.50( 181)    0   1  |    0   1  |   72.26  156 |   72.46  148 |   72.31  153 |   73.39  142  CAA
 153  Charleston              =  72.31    4   2   69.18( 266)    0   0  |    0   0  |   72.33  152 |   72.33  153 |   72.19  155 |   72.61  154  CAA
 154  Kennesaw State          =  72.29    4   3   66.44( 331)    0   1  |    0   1  |   72.36  151 |   72.05  156 |   72.44  150 |   72.17  159  CUSA
 155  Tennessee Tech          =  72.26    6   2   71.52( 180)    0   0  |    0   1  |   72.42  150 |   72.11  155 |   71.89  160 |   69.70  202  SOCON
 156  San Francisco           =  72.22    5   3   67.83( 306)    0   0  |    0   0  |   72.19  157 |   72.23  154 |   72.32  152 |   73.86  136  WCC
 157  Lamar                   =  72.10    2   2   69.66( 248)    0   0  |    0   0  |   72.30  155 |   71.76  158 |   71.91  158 |   69.08  219  SOUTHLAND
 158  Columbia                =  71.89    5   3   66.91( 327)    0   1  |    0   1  |   72.10  158 |   71.41  163 |   71.89  159 |   71.32  164  IVY
 159  UT Rio Grande Valley    =  71.78    2   3   72.84( 145)    0   0  |    0   0  |   71.73  159 |   71.72  159 |   72.09  156 |   72.69  153  SOUTHLAND
 160  Northern Iowa           =  71.76    3   6   74.70( 102)    0   2  |    0   2  |   71.60  160 |   71.83  157 |   72.32  151 |   74.34  127  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 161  Pennsylvania            =  71.59    4   4   70.16( 229)    0   1  |    0   1  |   71.57  163 |   71.58  160 |   71.72  161 |   71.96  160  IVY
 162  San José State          =  71.51    5   3   68.57( 284)    0   0  |    0   0  |   71.60  161 |   71.27  164 |   71.60  162 |   71.50  161  MOUNTAIN WEST
 163  UT Martin               =  71.49    3   3   72.68( 151)    0   0  |    0   0  |   71.58  162 |   71.46  162 |   71.12  168 |   69.66  203  OVC
 164  UT Arlington            =  71.19    4   3   70.99( 198)    0   0  |    0   0  |   71.19  164 |   71.22  165 |   71.14  166 |   72.42  156  UAC
 165  Siena                   =  71.15    5   3   71.19( 190)    0   1  |    0   1  |   71.12  167 |   71.21  166 |   71.18  165 |   72.58  155  METRO
 166  Massachusetts           =  71.10    4   2   65.87( 341)    0   0  |    0   0  |   71.14  166 |   71.12  168 |   70.92  172 |   70.76  179  MAC
 167  Old Dominion            =  71.09    6   2   67.65( 308)    0   1  |    0   1  |   71.17  165 |   71.20  167 |   70.53  180 |   71.36  163  SUN BELT
 168  Hofstra                 =  71.06    2   6   72.56( 155)    0   0  |    0   1  |   70.81  172 |   71.50  161 |   71.35  164 |   71.17  169  CAA
 169  Cornell                 =  71.04    3   3   68.40( 287)    0   0  |    0   0  |   71.01  169 |   70.90  170 |   71.47  163 |   70.91  174  IVY
 170  Georgia Tech            =  71.02    6   2   60.54( 365)    0   0  |    0   0  |   70.99  170 |   71.05  169 |   71.09  169 |   72.81  150  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 171  Loyola Chicago          =  70.91    4   4   71.01( 197)    0   0  |    0   0  |   71.09  168 |   70.75  173 |   70.42  184 |   68.80  222  A10
 172  Austin Peay             =  70.82    0   4   77.07(  61)    0   0  |    0   0  |   70.83  171 |   70.79  172 |   70.82  175 |   68.61  225  UAC
 173  Campbell                =  70.73    3   4   75.59(  78)    0   0  |    0   1  |   70.69  176 |   70.69  176 |   71.00  170 |   71.16  170  CAA
 174  Temple                  =  70.73    3   5   71.04( 195)    0   0  |    0   0  |   70.59  177 |   70.85  171 |   71.14  167 |   70.91  173  AMERICAN
 175  Rice                    =  70.73    5   3   72.74( 147)    0   0  |    0   0  |   70.74  173 |   70.71  175 |   70.75  177 |   72.24  157  AMERICAN
 176  UTEP                    =  70.68    6   2   67.19( 322)    0   0  |    0   0  |   70.69  175 |   70.73  174 |   70.50  181 |   70.83  176  MOUNTAIN WEST
 177  Idaho                   =  70.62    1   4   75.20(  88)    0   0  |    0   0  |   70.56  179 |   70.58  177 |   70.93  171 |   70.34  188  BIG SKY
 178  Cal State Northridge    =  70.58    1   4   74.24( 110)    0   0  |    0   0  |   70.56  178 |   70.48  180 |   70.84  174 |   69.03  221  BIG WEST
 179  Colgate                 =  70.55    3   4   75.57(  81)    0   1  |    0   1  |   70.72  174 |   70.01  192 |   70.85  173 |   69.33  215  PATRIOT
 180  Florida International   =  70.55    4   2   66.41( 332)    0   0  |    0   0  |   70.54  180 |   70.56  178 |   70.55  179 |   71.37  162  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 181  East Tennessee State    =  70.49    3   4   70.64( 209)    0   0  |    0   1  |   70.51  181 |   70.52  179 |   70.35  185 |   70.77  178  SOCON
 182  UC San Diego            =  70.46    3   3   71.91( 171)    0   1  |    0   1  |   70.39  183 |   70.44  181 |   70.80  176 |   73.20  147  BIG WEST
 183  Howard                  =  70.41    3   4   72.28( 162)    0   0  |    0   0  |   70.38  184 |   70.42  182 |   70.48  182 |   70.40  186  MEAC
 184  Western Michigan        =  70.33    4   1   68.34( 289)    0   0  |    0   0  |   70.49  182 |   70.32  183 |   69.64  197 |   69.41  210  MAC
 185  South Dakota State      =  70.28    3   4   70.03( 236)    0   0  |    0   0  |   70.36  185 |   70.29  184 |   69.92  194 |   69.75  201  SUMMIT
 186  Texas A&M-Corpus Christ =  70.21    1   5   78.05(  48)    0   0  |    0   1  |   70.20  187 |   70.17  188 |   70.30  186 |   69.28  216  SOUTHLAND
 187  Princeton               =  70.21    5   3   72.36( 158)    0   0  |    0   0  |   70.21  186 |   70.23  185 |   70.13  190 |   71.01  172  IVY
 188  Bradley                 =  70.17    2   5   70.09( 232)    0   0  |    0   0  |   70.07  189 |   70.17  187 |   70.63  178 |   70.29  190  MVC
 189  Middle Tennessee        =  70.17    5   3   69.63( 250)    0   1  |    0   1  |   70.12  188 |   70.11  189 |   70.47  183 |   72.77  151  CUSA
 190  Mercer                  =  70.03    3   5   76.27(  67)    0   0  |    0   1  |   70.01  190 |   70.02  190 |   70.11  191 |   70.57  182  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 191  Drake                   =  69.97    4   4   68.14( 297)    0   0  |    0   0  |   69.91  191 |   70.01  191 |   70.15  189 |   70.15  194  MVC
 192  Bowling Green           =  69.96    4   3   65.22( 351)    0   0  |    0   1  |   69.84  193 |   70.23  186 |   69.96  193 |   71.28  166  MAC
 193  Louisiana Tech          =  69.93    4   3   67.18( 323)    0   0  |    0   1  |   69.89  192 |   69.95  194 |   70.09  192 |   70.44  185  SUN BELT
 194  Kent State              =  69.77    2   3   72.18( 166)    0   0  |    0   0  |   69.56  196 |   70.00  193 |   70.22  187 |   70.84  175  MAC
 195  Merrimack               =  69.65    3   5   70.32( 220)    0   1  |    0   1  |   69.57  195 |   69.57  196 |   70.16  188 |   68.57  227  METRO
 196  Ohio                    =  69.63    4   2   69.34( 260)    0   0  |    0   1  |   69.67  194 |   69.70  195 |   69.35  199 |   70.68  180  MAC
 197  Troy                    =  69.49    4   5   72.26( 163)    0   0  |    0   2  |   69.45  199 |   69.44  198 |   69.76  195 |   71.18  168  SUN BELT
 198  Tennessee State         =  69.48    0   4   86.84(   4)    0   1  |    0   2  |   69.46  198 |   69.39  199 |   69.73  196 |   69.05  220  OVC
 199  Radford                 =  69.47    3   5   74.31( 109)    0   1  |    0   1  |   69.48  197 |   69.48  197 |   69.41  198 |   67.94  239  BIG SOUTH
 200  Monmouth                =  69.26    1   6   80.02(  30)    0   1  |    0   2  |   69.27  200 |   69.26  201 |   69.21  202 |   69.39  211  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 201  Samford                 =  69.17    3   2   70.97( 199)    0   0  |    0   0  |   69.14  202 |   69.15  203 |   69.35  200 |   70.63  181  SOCON
 202  Denver                  =  69.12    1   6   76.95(  63)    0   1  |    0   2  |   69.16  201 |   69.09  205 |   68.98  207 |   66.21  267  WCC
 203  Florida Gulf Coast      =  69.07    2   5   75.01(  91)    0   0  |    0   0  |   69.11  203 |   69.12  204 |   68.80  212 |   67.25  253  ATLANTIC SUN
 204  Portland                =  68.97    3   5   73.54( 130)    0   0  |    0   0  |   68.93  204 |   68.98  207 |   69.12  204 |   70.08  197  WCC
 205  Buffalo                 =  68.91    1   4   75.91(  70)    0   0  |    0   1  |   68.85  207 |   68.88  209 |   69.18  203 |   67.95  237  MAC
 206  Boston University       =  68.88    5   3   70.49( 215)    0   0  |    0   0  |   68.91  205 |   68.91  208 |   68.69  217 |   69.53  205  PATRIOT
 207  Montana                 =  68.86    1   4   79.05(  36)    0   0  |    0   0  |   68.61  215 |   69.39  200 |   68.93  208 |   69.83  199  BIG SKY
 208  Cal Poly                =  68.85    2   3   80.52(  23)    0   1  |    0   1  |   68.85  208 |   68.85  210 |   68.82  211 |   70.47  184  BIG WEST
 209  Eastern Michigan        =  68.82    4   2   69.66( 246)    0   0  |    0   0  |   68.91  206 |   68.63  217 |   68.79  213 |   70.28  191  MAC
 210  Harvard                 =  68.81    1   6   70.73( 205)    0   0  |    0   0  |   68.77  212 |   68.75  213 |   69.11  205 |   67.27  252  IVY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 211  Stony Brook             =  68.80    3   2   68.86( 273)    0   0  |    0   0  |   68.80  210 |   68.78  212 |   68.88  209 |   69.35  214  CAA
 212  American University     =  68.80    5   3   69.88( 240)    0   0  |    0   1  |   68.83  209 |   68.84  211 |   68.59  218 |   69.79  200  PATRIOT
 213  South Alabama           =  68.78    5   5   70.41( 217)    0   0  |    0   0  |   68.60  217 |   69.16  202 |   68.83  210 |   70.36  187  SUN BELT
 214  Eastern Washington      =  68.72    1   6   81.61(  17)    0   0  |    0   0  |   68.62  214 |   69.03  206 |   68.58  219 |   70.19  193  BIG SKY
 215  North Dakota State      =  68.70    1   8   75.39(  83)    0   0  |    0   1  |   68.58  219 |   68.63  216 |   69.33  201 |   68.57  228  SUMMIT
 216  Drexel                  =  68.70    4   4   71.08( 194)    0   1  |    0   1  |   68.68  213 |   68.70  214 |   68.77  214 |   70.08  196  CAA
 217  Elon                    =  68.69    3   5   74.51( 105)    0   0  |    0   1  |   68.78  211 |   68.69  215 |   68.29  221 |   67.94  238  CAA
 218  New Mexico State        =  68.65    1   6   73.48( 132)    0   1  |    0   2  |   68.59  218 |   68.58  219 |   69.05  206 |   67.54  249  CUSA
 219  Jacksonville State      =  68.57    4   5   70.27( 221)    0   1  |    0   1  |   68.52  220 |   68.59  218 |   68.77  215 |   69.37  213  CUSA
 220  Pepperdine              =  68.53    3   4   69.37( 259)    0   0  |    0   0  |   68.61  216 |   68.52  220 |   68.19  225 |   66.70  261  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 221  Lipscomb                =  68.41    3   6   78.28(  43)    0   1  |    0   4  |   68.41  221 |   68.40  221 |   68.44  220 |   69.41  209  ATLANTIC SUN
 222  UC Davis                =  68.38    4   4   64.74( 352)    0   0  |    0   0  |   68.34  222 |   68.29  223 |   68.71  216 |   68.71  224  MOUNTAIN WEST
 223  Western Carolina        =  68.03    1   5   79.19(  35)    0   0  |    0   1  |   68.06  223 |   68.06  225 |   67.86  230 |   67.24  254  SOCON
 224  Milwaukee               =  68.02    1   6   84.43(  12)    0   1  |    0   3  |   67.96  226 |   68.25  224 |   67.85  231 |   66.81  258  HORIZON
 225  Chattanooga             =  67.92    4   4   69.29( 264)    0   1  |    0   1  |   68.04  224 |   68.05  226 |   67.17  246 |   66.10  270  SOCON
 226  Tarleton State          =  67.92    3   3   70.65( 208)    0   0  |    0   1  |   67.83  227 |   67.97  227 |   68.21  224 |   69.51  206  UAC
 227  Bethune-Cookman         =  67.90    0   7   83.43(  13)    0   1  |    0   2  |   67.98  225 |   67.91  230 |   67.57  238 |   64.18  291  SWAC
 228  Utah Tech               =  67.81    0   6   84.65(  11)    0   1  |    0   1  |   67.74  229 |   67.74  232 |   68.27  223 |   67.74  244  BIG SKY
 229  Missouri State          =  67.81    2   2   65.29( 350)    0   0  |    0   0  |   67.62  234 |   68.32  222 |   67.71  233 |   69.23  217  CUSA
 230  Purdue Fort Wayne       =  67.79    4   2   68.61( 281)    0   0  |    0   0  |   67.71  230 |   67.96  228 |   67.81  232 |   69.59  204  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 231  Tulane                  =  67.77    3   5   67.24( 318)    0   0  |    0   0  |   67.76  228 |   67.72  233 |   67.89  229 |   66.58  264  AMERICAN
 232  Indiana State           =  67.71    2   4   69.31( 263)    0   0  |    0   0  |   67.64  232 |   67.66  235 |   68.12  227 |   68.23  233  MVC
 233  Oakland                 =  67.69    1   8   87.29(   3)    0   3  |    0   4  |   67.53  238 |   67.81  231 |   68.16  226 |   70.81  177  HORIZON
 234  UMass Lowell            =  67.60    5   3   70.05( 234)    0   0  |    0   1  |   67.68  231 |   67.67  234 |   67.14  248 |   67.09  255  AM. EAST
 235  Green Bay               =  67.59    2   5   74.93(  94)    0   0  |    0   2  |   67.61  235 |   67.62  236 |   67.44  240 |   67.60  246  HORIZON
 236  Queens University       =  67.56    3   5   81.09(  20)    0   2  |    0   4  |   67.38  240 |   67.96  229 |   67.61  236 |   71.28  165  ATLANTIC SUN
 237  Houston Christian       =  67.55    4   1   60.89( 364)    0   0  |    0   0  |   67.60  236 |   67.52  237 |   67.37  241 |   66.61  263  SOUTHLAND
 238  UC Riverside            =  67.49    2   3   72.69( 150)    0   0  |    0   0  |   67.54  237 |   67.51  238 |   67.26  245 |   67.45  250  BIG WEST
 239  Charleston Southern     =  67.43    4   5   70.56( 210)    0   0  |    0   0  |   67.41  239 |   67.41  239 |   67.60  237 |   68.15  234  BIG SOUTH
 240  Northern Illinois       =  67.43    5   3   73.87( 124)    0   0  |    0   1  |   67.63  233 |   67.28  241 |   66.84  254 |   67.77  241  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 241  Idaho State             =  67.31    1   5   80.62(  22)    0   1  |    0   1  |   67.24  242 |   67.28  240 |   67.62  235 |   66.81  257  BIG SKY
 242  Abilene Christian       =  67.30    3   3   72.21( 165)    0   0  |    0   0  |   67.25  241 |   67.25  242 |   67.64  234 |   68.76  223  UAC
 243  Robert Morris           =  67.27    1   6   78.09(  46)    0   0  |    0   1  |   67.12  246 |   67.14  246 |   68.11  228 |   69.38  212  HORIZON
 244  Southern Miss           =  67.19    4   4   69.51( 253)    0   1  |    0   1  |   67.17  243 |   67.15  245 |   67.32  242 |   69.49  207  SUN BELT
 245  Youngstown State        =  67.12    3   4   74.81(  98)    0   0  |    0   2  |   67.16  244 |   67.05  247 |   67.05  250 |   70.19  192  HORIZON
 246  Central Michigan        =  67.07    3   3   74.70( 103)    0   0  |    0   1  |   67.09  247 |   67.16  244 |   66.82  256 |   68.51  229  MAC
 247  Delaware                =  67.06    2   4   76.81(  64)    0   1  |    0   2  |   67.13  245 |   67.04  248 |   66.80  257 |   66.79  259  CUSA
 248  La Salle                =  67.01    4   4   67.06( 325)    0   1  |    0   1  |   66.95  249 |   66.98  250 |   67.31  243 |   68.60  226  A10
 249  Vermont                 =  66.97    2   7   70.17( 228)    0   0  |    0   0  |   66.98  248 |   67.02  249 |   66.86  252 |   64.63  285  AM. EAST
 250  California Baptist      =  66.85    2   5   65.86( 342)    0   0  |    0   0  |   66.36  262 |   67.23  243 |   68.27  222 |   69.41  208  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 251  Quinnipiac              =  66.80    2   5   68.71( 276)    0   1  |    0   1  |   66.72  254 |   66.79  252 |   67.14  247 |   66.17  269  METRO
 252  Georgia State           =  66.80    2   6   69.14( 267)    0   0  |    0   0  |   66.83  250 |   66.89  251 |   66.47  261 |   62.67  319  SUN BELT
 253  East Carolina           =  66.75    3   5   65.83( 343)    0   0  |    0   0  |   66.76  251 |   66.76  254 |   66.71  260 |   65.51  278  AMERICAN
 254  Oral Roberts            =  66.75    3   3   75.26(  86)    0   0  |    0   0  |   66.75  253 |   66.77  253 |   66.75  258 |   67.74  243  SUMMIT
 255  Georgia Southern        =  66.71    3   6   69.52( 252)    0   0  |    0   0  |   66.67  255 |   66.75  256 |   66.85  253 |   66.65  262  SUN BELT
 256  Northern Arizona        =  66.70    1   5   82.29(  14)    0   1  |    0   1  |   66.75  252 |   66.76  255 |   66.40  265 |   64.42  290  BIG SKY
 257  Northern Colorado       =  66.64    1   5   74.24( 111)    0   1  |    0   1  |   66.44  260 |   66.63  258 |   67.52  239 |   69.92  198  BIG SKY
 258  Northeastern            =  66.58    2   6   77.37(  57)    0   1  |    0   2  |   66.60  256 |   66.63  257 |   66.43  262 |   65.98  271  CAA
 259  Long Island University  =  66.55    1   7   74.04( 119)    0   0  |    0   0  |   66.48  258 |   66.51  261 |   66.94  251 |   66.18  268  NEC
 260  Winthrop                =  66.52    0   7   68.58( 283)    0   1  |    0   1  |   66.41  261 |   66.39  262 |   67.26  244 |   65.21  280  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 261  Long Beach State        =  66.50    2   5   75.76(  74)    0   1  |    0   1  |   66.51  257 |   66.51  260 |   66.42  264 |   67.85  240  BIG WEST
 262  Marist                  =  66.48    3   4   66.18( 337)    0   0  |    0   0  |   66.45  259 |   66.36  263 |   66.82  255 |   67.76  242  METRO
 263  Fairfield               =  66.40    5   2   64.57( 356)    0   0  |    0   1  |   66.15  266 |   66.62  259 |   67.09  249 |   69.19  218  METRO
 264  Wofford                 =  66.33    3   5   73.33( 135)    0   1  |    0   2  |   66.24  264 |   66.33  265 |   66.71  259 |   68.12  235  SOCON
 265  Sacramento State        =  66.28    0   4   75.74(  75)    0   0  |    0   0  |   66.25  263 |   66.34  264 |   66.32  266 |   64.47  289  BIG WEST
 266  Bellarmine              =  66.25    3   6   78.23(  44)    0   1  |    0   2  |   66.23  265 |   66.27  266 |   66.30  267 |   67.39  251  ATLANTIC SUN
 267  North Dakota            =  65.95    4   4   69.70( 245)    0   0  |    0   1  |   65.85  267 |   65.98  267 |   66.28  268 |   67.57  248  SUMMIT
 268  Longwood                =  65.77    3   4   68.62( 280)    0   0  |    0   0  |   65.77  268 |   65.76  269 |   65.76  272 |   66.23  266  BIG SOUTH
 269  Lindenwood              =  65.71    1   6   75.86(  71)    0   1  |    0   2  |   65.76  269 |   65.18  275 |   66.43  263 |   64.63  284  OVC
 270  Evansville              =  65.60    3   4   69.71( 243)    0   0  |    0   1  |   65.66  270 |   65.52  272 |   65.53  275 |   65.61  277  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 271  Nicholls                =  65.60    1   6   74.31( 108)    0   0  |    0   1  |   65.57  271 |   65.57  270 |   65.78  270 |   65.77  273  SOUTHLAND
 272  Dartmouth               =  65.53    2   4   66.27( 336)    0   0  |    0   0  |   65.50  272 |   65.55  271 |   65.60  274 |   64.61  286  IVY
 273  SIU Edwardsville        =  65.22    1   5   73.76( 126)    0   1  |    0   2  |   65.25  273 |   65.03  281 |   65.47  276 |   64.56  287  OVC
 274  LSU New Orleans         =  65.19    1   5   78.30(  42)    0   2  |    0   3  |   65.08  275 |   65.09  280 |   65.80  269 |   67.57  247  SOUTHLAND
 275  South Dakota            =  65.11    2   6   67.97( 304)    0   1  |    0   1  |   65.00  277 |   65.16  276 |   65.46  277 |   63.45  305  SUMMIT
 276  Iona                    =  65.10    3   6   66.78( 329)    0   1  |    0   1  |   65.07  276 |   65.16  277 |   65.11  282 |   64.76  283  METRO
 277  Cal State Bakersfield   =  65.02    3   3   68.16( 296)    0   0  |    0   0  |   65.11  274 |   65.10  279 |   64.50  290 |   63.46  304  BIG WEST
 278  Coastal Carolina        =  65.02    2   5   72.79( 146)    0   2  |    0   3  |   64.85  281 |   65.20  274 |   65.43  278 |   65.84  272  SUN BELT
 279  Northern Kentucky       =  64.99    2   5   71.13( 192)    0   0  |    0   2  |   64.57  287 |   65.77  268 |   65.33  280 |   68.30  231  HORIZON
 280  North Carolina A&T      =  64.96    3   2   62.20( 363)    0   0  |    0   0  |   64.96  278 |   64.98  282 |   64.94  285 |   65.43  279  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 281  Omaha                   =  64.91    2   5   74.04( 120)    0   2  |    0   2  |   64.72  285 |   65.12  278 |   65.33  279 |   66.38  265  SUMMIT
 282  Weber State             =  64.89    1   6   75.81(  73)    0   1  |    0   1  |   64.70  286 |   64.92  283 |   65.67  273 |   67.67  245  BIG SKY
 283  Southeast Missouri Stat =  64.88    1   6   73.80( 125)    0   0  |    0   0  |   64.89  279 |   64.86  284 |   64.89  287 |   65.08  281  OVC
 284  Grambling               =  64.87    3   3   74.15( 114)    0   1  |    0   1  |   64.88  280 |   64.85  285 |   64.91  286 |   66.87  256  SWAC
 285  UNC Asheville           =  64.83    2   6   71.27( 189)    0   0  |    0   1  |   64.76  284 |   64.75  288 |   65.29  281 |   65.73  274  BIG SOUTH
 286  Navy                    =  64.82    4   4   66.68( 330)    0   0  |    0   0  |   64.42  290 |   65.24  273 |   65.77  271 |   70.33  189  PATRIOT
 287  Presbyterian            =  64.81    2   4   74.85(  96)    0   0  |    0   1  |   64.79  282 |   64.76  287 |   65.02  283 |   66.70  260  BIG SOUTH
 288  Ball State              =  64.80    1   4   73.88( 123)    0   0  |    0   1  |   64.77  283 |   64.76  286 |   64.98  284 |   64.00  296  MAC
 289  Northwestern State      =  64.59    1   5   75.23(  87)    0   0  |    0   1  |   64.54  289 |   64.56  289 |   64.83  288 |   64.17  292  SOUTHLAND
 290  Eastern Kentucky        =  64.45    1   4   72.26( 164)    0   0  |    0   0  |   64.56  288 |   64.26  292 |   64.34  292 |   64.16  293  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 291  Southern Utah           =  64.37    0   6   79.48(  33)    0   1  |    0   1  |   64.32  293 |   64.33  291 |   64.66  289 |   64.10  294  BIG SKY
 292  IU Indianapolis         =  64.33    3   4   68.86( 272)    0   0  |    0   0  |   64.37  292 |   64.37  290 |   64.13  297 |   63.94  297  HORIZON
 293  Lafayette               =  64.24    3   5   69.39( 258)    0   0  |    0   0  |   64.25  294 |   64.19  293 |   64.29  293 |   62.79  318  PATRIOT
 294  Lehigh                  =  64.09    3   5   67.15( 324)    0   0  |    0   1  |   64.40  291 |   63.36  300 |   64.14  296 |   64.07  295  PATRIOT
 295  SE Louisiana            =  63.85    3   5   79.69(  32)    0   0  |    0   3  |   63.72  296 |   63.98  294 |   64.15  294 |   68.36  230  SOUTHLAND
 296  East Texas A&M          =  63.78    3   4   77.10(  60)    0   0  |    0   0  |   63.89  295 |   63.74  295 |   63.38  301 |   68.25  232  SOUTHLAND
 297  UNC Greensboro          =  63.62    2   5   69.50( 254)    0   0  |    0   0  |   63.64  297 |   63.62  296 |   63.50  300 |   62.60  320  SOCON
 298  Alabama A&M             =  63.57    3   3   66.40( 333)    0   0  |    0   0  |   63.52  299 |   63.60  297 |   63.71  299 |   63.63  301  SWAC
 299  Brown                   =  63.55    2   7   66.39( 334)    0   0  |    0   0  |   63.54  298 |   63.49  298 |   63.71  298 |   61.54  331  IVY
 300  UMBC                    =  63.54    2   6   77.89(  51)    0   1  |    0   2  |   63.45  300 |   63.44  299 |   64.15  295 |   68.08  236  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 301  Incarnate Word          =  63.48    0   7   77.41(  56)    0   0  |    0   1  |   63.37  301 |   63.27  301 |   64.37  291 |   63.72  299  SOUTHLAND
 302  Prairie View A&M        =  63.12    0   6   86.78(   5)    0   2  |    0   3  |   63.14  302 |   63.12  303 |   63.03  303 |   62.24  326  SWAC
 303  Little Rock             =  63.10    2   5   70.50( 214)    0   0  |    0   0  |   63.11  303 |   63.14  302 |   63.00  304 |   63.16  311  UAC
 304  Wagner                  =  62.94    0   6   86.74(   6)    0   2  |    0   3  |   62.94  304 |   62.82  306 |   63.11  302 |   63.29  308  NEC
 305  Hampton                 =  62.90    0   7   73.34( 134)    0   0  |    0   0  |   62.89  305 |   62.90  305 |   62.93  306 |   62.43  323  CAA
 306  Stetson                 =  62.81    0   6   85.41(   9)    0   1  |    0   2  |   62.79  306 |   62.81  307 |   62.88  307 |   62.23  327  ATLANTIC SUN
 307  Louisiana               =  62.75    0   5   75.36(  84)    0   0  |    0   1  |   62.74  308 |   62.67  308 |   62.96  305 |   61.61  330  SUN BELT
 308  Jacksonville            =  62.67    1   6   78.95(  38)    0   1  |    0   2  |   62.65  309 |   62.66  309 |   62.75  309 |   62.80  317  ATLANTIC SUN
 309  Bryant                  =  62.54    3   5   71.69( 176)    0   0  |    0   0  |   62.57  310 |   62.61  310 |   62.26  315 |   62.45  322  AM. EAST
 310  Le Moyne                =  62.50    2   6   72.08( 168)    0   1  |    0   2  |   62.50  311 |   62.35  312 |   62.79  308 |   63.03  313  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 311  Sacred Heart            =  62.45    2   4   65.91( 340)    0   0  |    0   0  |   62.41  312 |   62.46  311 |   62.64  311 |   63.36  306  METRO
 312  Central Connecticut     =  62.41    3   4   70.17( 227)    0   0  |    0   0  |   62.12  316 |   62.99  304 |   62.56  313 |   65.71  276  NEC
 313  Mercyhurst              =  62.40    2   6   75.93(  69)    0   0  |    0   2  |   62.38  313 |   62.34  313 |   62.61  312 |   64.48  288  NEC
 314  UTSA                    =  62.26    4   4   64.69( 354)    0   0  |    0   0  |   62.76  307 |   61.14  330 |   62.20  317 |   62.92  316  AMERICAN
 315  New Hampshire           =  62.23    4   4   67.28( 316)    0   0  |    0   0  |   62.31  314 |   62.21  315 |   61.89  319 |   62.50  321  AM. EAST
 316  Alabama State           =  62.12    1   4   80.37(  24)    0   0  |    0   1  |   62.14  315 |   62.12  316 |   62.03  318 |   63.22  310  SWAC
 317  The Citadel             =  62.04    3   4   70.18( 226)    0   0  |    0   0  |   62.02  318 |   61.99  317 |   62.23  316 |   62.24  325  SOCON
 318  Saint Peter's           =  61.95    0   7   71.41( 184)    0   0  |    0   0  |   61.84  320 |   61.79  322 |   62.70  310 |   62.05  329  METRO
 319  Morehead State          =  61.93    1   6   74.18( 113)    0   1  |    0   1  |   61.83  321 |   61.84  321 |   62.49  314 |   63.00  314  OVC
 320  Kansas City             =  61.89    3   5   68.19( 293)    0   0  |    0   0  |   62.02  317 |   61.97  318 |   61.16  332 |   59.43  347  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 321  North Alabama           =  61.81    2   3   80.14(  27)    0   1  |    0   1  |   61.89  319 |   61.87  320 |   61.37  328 |   63.15  312  UAC
 322  West Florida            =  61.79    1   6   70.20( 223)    0   0  |    0   1  |   61.81  322 |   61.91  319 |   61.49  325 |   59.05  348  ATLANTIC SUN
 323  North Florida           =  61.62    3   4   73.22( 138)    0   2  |    0   2  |   61.62  324 |   61.58  323 |   61.71  322 |   63.83  298  ATLANTIC SUN
 324  New Haven               =  61.61    3   4   69.66( 247)    0   0  |    0   0  |   61.64  323 |   61.52  325 |   61.66  323 |   63.34  307  NEC
 325  Cleveland State         =  61.58    2   4   73.55( 127)    0   0  |    0   1  |   61.26  327 |   62.23  314 |   61.78  321 |   63.48  303  HORIZON
 326  Maine                   =  61.40    4   6   68.59( 282)    0   0  |    0   0  |   61.42  325 |   61.39  328 |   61.35  329 |   62.42  324  AM. EAST
 327  Southern                =  61.37    0   7   89.49(   1)    0   3  |    0   5  |   61.28  326 |   61.48  327 |   61.57  324 |   63.71  300  SWAC
 328  Air Force               =  61.16    4   4   67.28( 315)    0   0  |    0   0  |   61.24  328 |   61.09  331 |   60.99  333 |   62.97  315  MOUNTAIN WEST
 329  Fairleigh Dickinson     =  61.10    4   3   72.85( 144)    0   1  |    0   1  |   60.84  330 |   61.54  324 |   61.42  327 |   65.73  275  NEC
 330  Manhattan               =  60.92    3   5   68.00( 302)    0   1  |    0   1  |   60.94  329 |   60.57  335 |   61.46  326 |   62.16  328  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 331  Stonehill               =  60.81    1   6   77.57(  55)    0   1  |    0   1  |   60.70  332 |   60.85  332 |   61.21  330 |   61.36  334  NEC
 332  Detroit Mercy           =  60.79    0   7   77.06(  62)    0   1  |    0   2  |   60.23  336 |   61.52  326 |   61.84  320 |   64.98  282  HORIZON
 333  Chicago State           =  60.71    3   7   74.94(  93)    0   1  |    0   2  |   60.81  331 |   60.23  337 |   61.16  331 |   63.24  309  NEC
 334  Binghamton              =  60.62    4   4   66.84( 328)    0   0  |    0   0  |   60.66  333 |   60.64  333 |   60.39  339 |   60.89  337  AM. EAST
 335  Mount St. Mary's        =  60.57    2   5   66.94( 326)    0   0  |    0   0  |   60.21  338 |   61.22  329 |   60.94  334 |   63.48  302  METRO
 336  West Georgia            =  60.53    1   6   69.91( 239)    0   0  |    0   0  |   60.42  335 |   60.59  334 |   60.87  335 |   61.06  336  UAC
 337  Army                    =  60.51    3   5   65.59( 349)    0   1  |    0   1  |   60.62  334 |   60.26  336 |   60.51  337 |   61.13  335  PATRIOT
 338  South Carolina Upstate  =  60.12    1   7   65.70( 347)    0   0  |    0   0  |   60.00  339 |   60.02  339 |   60.81  336 |   60.03  342  BIG SOUTH
 339  VMI                     =  60.11    4   4   64.38( 357)    0   0  |    0   0  |   60.21  337 |   60.08  338 |   59.73  342 |   59.03  349  SOCON
 340  UAlbany                 =  60.01    3   6   65.70( 348)    0   0  |    0   0  |   59.99  340 |   59.95  341 |   60.21  341 |   61.44  332  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 341  Loyola Maryland         =  59.97    1   5   70.69( 207)    0   1  |    0   1  |   59.86  341 |   59.96  340 |   60.45  338 |   60.52  341  PATRIOT
 342  Bucknell                =  59.86    1   8   73.55( 128)    0   1  |    0   1  |   59.83  342 |   59.75  342 |   60.24  340 |   60.56  338  PATRIOT
 343  North Carolina Central  =  59.62    0   6   73.89( 122)    0   0  |    0   0  |   59.68  343 |   59.68  343 |   59.24  343 |   56.53  358  MEAC
 344  Southern Indiana        =  59.14    0   8   69.64( 249)    0   1  |    0   1  |   59.17  344 |   59.16  344 |   58.98  345 |   56.23  359  OVC
 345  Niagara                 =  58.85    2   6   68.84( 274)    0   1  |    0   2  |   58.78  345 |   58.82  346 |   59.19  344 |   59.50  346  METRO
 346  Texas Southern          =  58.74    0   7   79.23(  34)    0   0  |    0   2  |   58.72  346 |   58.72  347 |   58.89  346 |   59.69  345  SWAC
 347  Norfolk State           =  58.57    0   8   76.64(  65)    0   0  |    0   1  |   58.37  349 |   58.88  345 |   58.85  347 |   59.96  343  MEAC
 348  Eastern Illinois        =  58.47    0   7   87.90(   2)    0   3  |    0   4  |   58.43  347 |   58.37  348 |   58.85  348 |   60.53  340  OVC
 349  Jackson State           =  58.34    2   5   81.71(  15)    0   1  |    0   3  |   58.42  348 |   58.36  349 |   57.97  350 |   61.39  333  SWAC
 350  UL Monroe               =  58.18    0   8   81.20(  19)    0   0  |    0   3  |   58.29  350 |   58.06  351 |   57.91  352 |   56.76  357  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 351  Maryland Eastern Shore  =  58.14    0   8   78.16(  45)    0   0  |    0   0  |   58.17  351 |   58.16  350 |   57.95  351 |   57.70  355  MEAC
 352  Holy Cross              =  57.99    1   7   67.23( 319)    0   0  |    0   0  |   57.84  352 |   57.95  352 |   58.67  349 |   58.79  351  PATRIOT
 353  Coppin State            =  57.69    0   7   81.41(  18)    0   0  |    0   0  |   57.75  353 |   57.79  353 |   57.23  354 |   53.72  364  MEAC
 354  South Carolina State    =  57.43    2   5   70.52( 212)    0   0  |    0   0  |   57.53  354 |   57.37  355 |   57.13  357 |   58.55  352  MEAC
 355  Delaware State          =  57.43    1   6   68.17( 294)    0   0  |    0   0  |   57.48  355 |   57.46  354 |   57.15  356 |   55.05  361  MEAC
 356  Western Illinois        =  57.25    1   8   67.89( 305)    0   0  |    0   1  |   57.32  356 |   57.12  356 |   57.21  355 |   53.96  363  OVC
 357  NJIT                    =  56.82    1   9   71.67( 178)    0   0  |    0   0  |   56.68  357 |   56.75  357 |   57.53  353 |   58.23  353  AM. EAST
 358  Canisius                =  56.47    3   5   67.58( 310)    0   0  |    0   0  |   56.25  359 |   56.65  358 |   57.07  358 |   60.56  339  METRO
 359  Gardner-Webb            =  56.30    1   6   74.77( 100)    0   2  |    0   2  |   56.30  358 |   56.32  359 |   56.26  360 |   54.96  362  BIG SOUTH
 360  Morgan State            =  55.92    2   5   62.85( 361)    0   0  |    0   0  |   55.80  360 |   56.22  360 |   55.84  361 |   57.79  354  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 01
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.21]                                               [  4.20]       [  4.22]       [  4.22]       [  3.06]
 361  Florida A&M             =  55.32    0   7   73.53( 131)    0   0  |    0   1  |   55.16  362 |   55.08  362 |   56.43  359 |   59.02  350  SWAC
 362  Mississippi Valley Stat =  55.27    0   7   86.70(   7)    0   1  |    0   2  |   55.31  361 |   55.41  361 |   54.83  363 |   50.68  365  SWAC
 363  Rider                   =  54.62    1   8   74.13( 116)    0   2  |    0   3  |   54.55  363 |   54.56  363 |   55.05  362 |   57.06  356  METRO
 364  Arkansas-Pine Bluff     =  50.91    0   8   84.91(  10)    0   1  |    0   5  |   50.31  365 |   51.70  364 |   51.98  364 |   59.94  344  SWAC
 365  Alcorn State            =  50.82    0  10   80.34(  25)    0   1  |    0   3  |   50.58  364 |   51.27  365 |   51.00  365 |   56.01  360  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         85.94     16   Vanderbilt
   2  BIG 12                      85.35     16   Houston
   3  BIG TEN                     85.33     18   Illinois
   4  BIG EAST                    83.91     11   St. John's
   5  ACC                         83.13     18   Duke
   6  PAC-12                      81.07      9   Gonzaga
   7  A10                         76.19     14   Saint Louis
   8  MOUNTAIN WEST               74.93     10   New Mexico
   9  WCC                         74.59     10   Saint Mary's
  10  AMERICAN                    73.50     13   Wichita State
  11  MVC                         72.41     11   Murray State
  12  CUSA                        71.16     10   Sam Houston
  13  MAC                         70.65     12   Miami (OH)
  14  BIG WEST                    70.34     12   UC Santa Barbara
  15  IVY                         69.52      8   Yale
  16  CAA                         69.48     13   UNC Wilmington
  17  BIG SKY                     68.60     11   Montana State
  18  SOUTHLAND                   68.45     12   McNeese
  19  SUN BELT                    68.36     14   Marshall
  20  SOCON                       67.58     11   Furman
  21  SUMMIT                      67.27      8   St. Thomas
  22  HORIZON                     66.89     12   Wright State
  23  UAC                         66.66      9   Central Arkansas
  24  BIG SOUTH                   66.14      9   High Point
  25  ATLANTIC SUN                65.02      8   Florida Gulf Coast
  26  PATRIOT                     63.97     10   Colgate
  27  OVC                         63.73      9   UT Martin
  28  METRO                       63.19     13   Siena
  29  AM. EAST                    62.41      9   UMass Lowell
  30  NEC                         62.34      9   Long Island University
  31  MEAC                        59.40      8   Howard
  32  SWAC                        59.36     12   Bethune-Cookman
```
