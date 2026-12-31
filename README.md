# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- [OLRE, Brady West's NCAA tournament rating (expected tournament wins), revived](docs/OLRE.md)
- [Injury adjustment: a team's rating without a player, from the player ratings](docs/INJURY.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-30. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 30 Wednesday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.82 = 8.8 points. The chance of winning is about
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
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
   1  Illinois                = 103.72   12   1   76.07(  54)    2   1  |    3   1  |  104.31    1 |  103.75    1 |  101.14    1 |   95.24    3  BIG TEN
   2  Houston                 =  96.70   13   1   76.86(  41)    2   1  |    3   1  |   96.92    2 |   96.89    2 |   95.36    3 |   95.31    2  BIG 12
   3  Duke                    =  95.90   12   2   76.38(  47)    3   2  |    4   2  |   96.07    3 |   95.58    3 |   95.80    2 |   95.77    1  ACC
   4  Arizona                 =  94.91   12   2   78.54(  25)    2   2  |    4   2  |   94.97    4 |   94.83    5 |   94.79    4 |   94.78    4  BIG 12
   5  Vanderbilt              =  94.64   14   0   66.98( 335)    0   0  |    1   0  |   94.88    5 |   94.92    4 |   93.10    5 |   93.19    7  SEC
   6  Utah State              =  94.33   12   2   72.29( 161)    1   0  |    3   0  |   94.57    6 |   94.47    6 |   93.00    6 |   87.92   22  PAC-12
   7  Kansas                  =  93.71   12   2   77.04(  39)    0   2  |    2   2  |   94.00    7 |   93.78    7 |   92.37   11 |   90.84   11  BIG 12
   8  UCLA                    =  93.51   13   1   72.95( 132)    2   0  |    3   1  |   93.90    8 |   93.38    8 |   92.08   13 |   90.10   12  BIG TEN
   9  Miami                   =  93.46   12   3   69.97( 240)    1   2  |    4   3  |   93.74    9 |   93.33    9 |   92.48   10 |   87.59   24  ACC
  10  Nebraska                =  92.73   13   1   70.15( 231)    0   0  |    1   1  |   92.81   10 |   92.83   10 |   92.25   12 |   89.84   15  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
  11  Florida                 =  92.73   12   2   75.81(  60)    1   2  |    2   2  |   92.74   12 |   92.70   11 |   92.75    9 |   94.16    5  SEC
  12  Michigan State          =  92.53   13   1   73.61( 110)    2   0  |    4   1  |   92.47   13 |   92.49   12 |   92.84    7 |   93.39    6  BIG TEN
  13  Texas                   =  92.47   14   0   67.56( 328)    1   0  |    4   0  |   92.81   11 |   92.35   13 |   91.21   15 |   91.64    8  SEC
  14  UConn                   =  92.13    9   4   78.53(  26)    2   4  |    3   4  |   92.30   14 |   92.26   14 |   91.13   16 |   89.74   16  BIG EAST
  15  Iowa State              =  92.06   11   3   69.09( 275)    0   1  |    3   2  |   91.93   15 |   91.96   15 |   92.83    8 |   89.27   17  BIG 12
  16  BYU                     =  91.78   11   3   74.51(  85)    0   2  |    1   3  |   91.87   17 |   91.87   16 |   91.22   14 |   86.43   31  BIG 12
  17  Virginia                =  91.76   13   1   73.98( 103)    1   0  |    3   0  |   91.90   16 |   91.80   17 |   91.09   17 |   91.00    9  ACC
  18  St. John's              =  91.07   12   3   77.79(  30)    2   0  |    3   2  |   91.31   18 |   91.23   18 |   89.76   20 |   90.03   14  BIG EAST
  19  Gonzaga                 =  91.06    6   5   82.35(   9)    0   3  |    2   5  |   91.27   19 |   90.86   20 |   90.50   19 |   86.59   30  PAC-12
  20  Texas Tech              =  90.89   10   3   71.86( 175)    1   1  |    2   3  |   91.11   20 |   91.04   19 |   89.68   21 |   87.93   21  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
  21  Ole Miss                =  90.51   13   1   69.13( 274)    1   1  |    2   1  |   90.73   21 |   90.76   21 |   89.13   23 |   86.73   29  SEC
  22  Indiana                 =  90.44   14   0   72.47( 154)    0   0  |    3   0  |   90.67   22 |   90.34   22 |   89.67   22 |   90.98   10  BIG TEN
  23  LSU                     =  90.00   14   0   71.52( 189)    2   0  |    3   0  |   90.31   23 |   90.08   23 |   88.53   25 |   90.06   13  SEC
  24  Michigan                =  89.69    9   5   77.18(  38)    0   2  |    2   3  |   89.34   28 |   89.97   24 |   90.68   18 |   89.09   18  BIG TEN
  25  Texas A&M               =  89.44   13   1   66.91( 337)    0   0  |    3   0  |   89.80   24 |   89.13   27 |   88.47   27 |   87.61   23  SEC
  26  USC                     =  89.33   13   2   75.36(  68)    1   1  |    1   2  |   89.76   25 |   89.25   25 |   87.63   31 |   86.20   33  BIG TEN
  27  West Virginia           =  89.30   12   2   72.64( 142)    0   2  |    2   2  |   89.66   26 |   89.20   26 |   87.94   29 |   86.80   28  BIG 12
  28  Marquette               =  88.98   10   4   74.13(  99)    0   3  |    0   3  |   89.45   27 |   88.70   30 |   87.50   33 |   81.38   64  BIG EAST
  29  Baylor                  =  88.88    9   3   72.84( 137)    0   2  |    1   3  |   89.09   29 |   88.80   29 |   88.14   28 |   84.36   45  BIG 12
  30  Auburn                  =  88.88   10   4   70.50( 223)    0   1  |    0   2  |   88.97   30 |   88.85   28 |   88.49   26 |   82.97   51  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
  31  Alabama                 =  88.30    9   5   81.23(  13)    1   3  |    1   5  |   88.32   32 |   88.47   31 |   87.85   30 |   87.43   25  SEC
  32  Oklahoma State          =  88.23   11   3   72.90( 134)    0   1  |    1   2  |   88.65   31 |   88.09   32 |   86.74   36 |   82.67   54  BIG 12
  33  San Diego State         =  87.90   10   3   76.54(  45)    1   3  |    1   3  |   88.03   33 |   87.95   33 |   87.22   34 |   84.58   42  PAC-12
  34  Purdue                  =  87.52    9   6   78.05(  28)    0   2  |    2   3  |   87.35   34 |   87.22   34 |   88.79   24 |   84.32   46  BIG TEN
  35  Arkansas                =  87.11   10   4   70.70( 215)    0   4  |    1   4  |   87.00   36 |   87.16   35 |   87.50   32 |   86.89   27  SEC
  36  Tennessee               =  86.93   11   3   73.64( 109)    2   0  |    2   3  |   86.89   38 |   87.01   36 |   86.94   35 |   88.18   20  SEC
  37  Louisville              =  86.93   10   4   80.18(  17)    2   2  |    4   2  |   87.06   35 |   86.73   39 |   86.73   37 |   88.96   19  ACC
  38  Cincinnati              =  86.84   13   1   70.00( 239)    0   0  |    1   1  |   86.91   37 |   86.91   37 |   86.39   38 |   86.31   32  BIG 12
  39  Iowa                    =  86.72   10   4   73.15( 121)    0   2  |    2   3  |   86.81   39 |   86.78   38 |   86.19   39 |   85.29   37  BIG TEN
  40  TCU                     =  86.26   12   2   69.28( 269)    1   1  |    2   2  |   86.53   40 |   86.25   40 |   85.12   43 |   86.10   34  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
  41  Murray State            =  85.78   14   1   68.43( 298)    0   0  |    0   1  |   85.83   41 |   85.90   41 |   85.37   41 |   82.31   58  MVC
  42  NC State                =  85.74   10   5   72.93( 133)    0   2  |    2   3  |   85.79   42 |   85.80   42 |   85.44   40 |   82.61   55  ACC
  43  Ohio State              =  85.57    9   6   75.25(  72)    1   4  |    1   4  |   85.64   43 |   85.58   43 |   85.20   42 |   82.58   56  BIG TEN
  44  Minnesota               =  84.97   10   4   71.40( 195)    0   2  |    2   3  |   85.20   44 |   85.10   44 |   83.75   50 |   81.72   60  BIG TEN
  45  Syracuse                =  84.90   11   3   66.87( 338)    0   2  |    0   2  |   84.99   45 |   84.70   46 |   84.88   45 |   81.46   63  ACC
  46  SMU                     =  84.67   12   2   69.66( 254)    0   2  |    1   2  |   84.78   46 |   84.30   48 |   84.87   46 |   86.09   35  ACC
  47  North Carolina          =  84.46   10   4   75.40(  66)    0   0  |    1   3  |   84.33   49 |   84.97   45 |   84.09   49 |   84.48   44  ACC
  48  Saint Mary's            =  84.36   11   4   74.43(  91)    1   1  |    1   2  |   84.62   47 |   84.29   49 |   83.37   53 |   84.69   40  WCC
  49  Georgia                 =  84.28   11   3   67.91( 316)    0   1  |    1   2  |   84.21   51 |   84.10   51 |   84.94   44 |   84.63   41  SEC
  50  Creighton               =  84.28   10   4   80.60(  16)    3   1  |    5   2  |   84.53   48 |   84.10   50 |   83.52   52 |   84.51   43  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
  51  Kentucky                =  84.13   11   3   71.78( 180)    1   2  |    3   2  |   84.26   50 |   83.54   53 |   84.67   47 |   87.17   26  SEC
  52  Grand Canyon            =  84.09   11   2   71.42( 194)    0   1  |    0   2  |   84.21   52 |   84.07   52 |   83.60   51 |   84.28   47  MOUNTAIN WEST
  53  Pittsburgh              =  83.78   13   1   71.37( 196)    0   0  |    0   1  |   83.91   53 |   84.41   47 |   82.08   64 |   84.95   38  ACC
  54  Wisconsin               =  83.54    9   5   74.82(  79)    0   0  |    1   3  |   83.44   54 |   83.36   55 |   84.28   48 |   82.94   52  BIG TEN
  55  Seton Hall              =  83.31   12   3   74.60(  82)    0   1  |    1   2  |   83.39   58 |   83.34   57 |   82.90   56 |   85.57   36  BIG EAST
  56  Virginia Tech           =  83.28   11   4   71.86( 177)    0   1  |    1   4  |   83.42   55 |   83.43   54 |   82.39   62 |   82.15   59  ACC
  57  Providence              =  83.25    9   6   77.42(  35)    1   3  |    1   4  |   83.41   56 |   82.88   62 |   83.25   54 |   80.56   73  BIG EAST
  58  Wake Forest             =  83.24   10   4   68.53( 293)    0   2  |    0   3  |   83.31   60 |   83.28   59 |   82.86   57 |   80.18   77  ACC
  59  Florida State           =  83.21   11   4   69.65( 255)    0   3  |    1   4  |   83.33   59 |   83.32   58 |   82.47   61 |   81.55   62  ACC
  60  New Mexico              =  83.18   10   3   74.26(  95)    1   0  |    2   0  |   83.27   63 |   83.35   56 |   82.49   60 |   84.00   49  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
  61  George Washington       =  83.06   12   2   67.61( 325)    1   0  |    1   0  |   83.30   62 |   82.73   64 |   82.62   59 |   81.12   65  A10
  62  Saint Louis             =  83.03    9   5   71.01( 207)    0   0  |    0   1  |   83.39   57 |   82.27   69 |   82.86   58 |   81.67   61  A10
  63  Xavier                  =  82.97   10   5   74.30(  94)    1   1  |    2   4  |   83.20   64 |   83.21   60 |   81.53   71 |   80.44   74  BIG EAST
  64  DePaul                  =  82.85   10   4   71.63( 185)    0   1  |    1   2  |   83.02   65 |   82.96   61 |   81.90   68 |   80.85   69  BIG EAST
  65  Missouri                =  82.82    8   6   72.59( 146)    0   4  |    1   4  |   83.30   61 |   82.55   67 |   81.26   74 |   79.43   79  SEC
  66  Villanova               =  82.68   10   4   75.40(  65)    1   1  |    1   2  |   82.63   68 |   82.67   65 |   82.94   55 |   84.94   39  BIG EAST
  67  Notre Dame              =  82.64   12   3   72.25( 163)    0   2  |    2   3  |   82.84   66 |   82.79   63 |   81.53   70 |   83.16   50  ACC
  68  Mississippi State       =  82.53   10   4   73.10( 124)    0   0  |    0   1  |   82.78   67 |   82.66   66 |   81.21   76 |   78.95   86  SEC
  69  Nevada                  =  82.46   11   2   72.53( 149)    0   0  |    1   0  |   82.52   69 |   82.52   68 |   82.06   65 |   82.75   53  MOUNTAIN WEST
  70  Rutgers                 =  82.31    9   4   67.89( 317)    1   2  |    1   2  |   82.49   70 |   82.26   70 |   81.62   69 |   77.88   93  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
  71  Arizona State           =  82.10   11   3   69.73( 248)    0   1  |    0   1  |   82.13   71 |   82.15   71 |   81.92   67 |   81.04   68  BIG 12
  72  Boise State             =  81.84    9   5   73.09( 126)    0   1  |    0   1  |   81.85   73 |   81.98   73 |   81.50   72 |   79.35   81  PAC-12
  73  Santa Clara             =  81.78   10   5   75.54(  63)    0   0  |    0   1  |   81.70   75 |   81.74   75 |   82.20   63 |   82.35   57  WCC
  74  VCU                     =  81.74   10   4   70.20( 229)    0   0  |    0   0  |   81.81   74 |   81.80   74 |   81.30   73 |   81.05   66  A10
  75  Wichita State           =  81.71    9   3   71.86( 176)    0   0  |    0   1  |   81.94   72 |   81.71   76 |   80.76   79 |   80.79   70  AMERICAN
  76  UCF                     =  81.62    8   6   72.51( 151)    0   2  |    1   2  |   81.55   76 |   81.59   77 |   82.02   66 |   78.12   90  BIG 12
  77  Colorado                =  81.31    8   6   72.60( 144)    0   0  |    0   2  |   81.46   77 |   81.01   80 |   81.23   75 |   76.88  104  BIG 12
  78  California              =  81.21   10   4   70.32( 226)    0   2  |    1   4  |   81.28   78 |   81.28   78 |   80.78   78 |   81.04   67  ACC
  79  Seattle U               =  81.08   10   4   69.50( 264)    0   1  |    0   1  |   80.68   81 |   82.09   72 |   80.90   77 |   76.37  107  WCC
  80  Butler                  =  80.80    8   6   72.19( 164)    0   1  |    0   3  |   80.82   80 |   81.08   79 |   80.17   84 |   76.97  102  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
  81  Memphis                 =  80.72    9   5   78.70(  23)    1   2  |    2   3  |   81.00   79 |   80.82   82 |   79.29   90 |   80.20   76  AMERICAN
  82  Davidson                =  80.53   13   2   68.80( 286)    0   0  |    0   0  |   80.53   84 |   80.52   83 |   80.56   81 |   79.22   84  A10
  83  High Point              =  80.50   13   1   66.92( 336)    0   1  |    0   1  |   80.53   82 |   80.86   81 |   79.67   88 |   84.23   48  BIG SOUTH
  84  South Carolina          =  80.44   12   2   66.77( 343)    0   0  |    1   1  |   80.53   83 |   80.45   84 |   80.01   86 |   80.77   71  SEC
  85  South Florida           =  80.36   10   5   72.54( 148)    0   0  |    0   1  |   80.39   85 |   80.33   86 |   80.30   82 |   80.38   75  AMERICAN
  86  Tulsa                   =  80.32    8   5   71.06( 206)    0   1  |    0   1  |   80.32   87 |   80.20   87 |   80.56   80 |   77.89   92  AMERICAN
  87  Oregon State            =  80.07   13   2   67.74( 323)    0   0  |    0   0  |   80.33   86 |   80.42   85 |   78.28   97 |   79.42   80  PAC-12
  88  Oregon                  =  79.92    7   6   75.92(  57)    0   3  |    0   5  |   80.13   88 |   80.12   88 |   78.63   94 |   77.25  100  BIG TEN
  89  Wyoming                 =  79.88    9   4   70.79( 214)    0   0  |    0   1  |   80.11   89 |   79.78   89 |   79.06   92 |   77.54   98  MOUNTAIN WEST
  90  Stanford                =  79.64   10   5   72.18( 165)    0   1  |    0   1  |   79.67   90 |   79.52   91 |   79.75   87 |   79.28   83  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
  91  Oklahoma                =  79.60    9   5   68.59( 291)    0   0  |    2   2  |   79.44   93 |   79.63   90 |   80.21   83 |   79.34   82  SEC
  92  Washington              =  79.53    7   6   74.24(  96)    0   2  |    0   4  |   79.45   92 |   79.39   92 |   80.11   85 |   78.52   88  BIG TEN
  93  Maryland                =  79.31    7   7   74.82(  78)    0   2  |    1   4  |   79.57   91 |   79.18   93 |   78.48   95 |   75.29  118  BIG TEN
  94  Texas State             =  78.82   13   2   66.66( 345)    0   1  |    0   1  |   79.15   94 |   78.93   94 |   77.23  103 |   76.92  103  PAC-12
  95  UC Irvine               =  78.82    8   3   72.11( 167)    0   0  |    0   0  |   78.92   95 |   78.30   98 |   79.33   89 |   77.82   96  BIG WEST
  96  Clemson                 =  78.51    7   8   75.45(  64)    0   2  |    0   5  |   78.39   98 |   78.40   97 |   79.26   91 |   77.87   94  ACC
  97  Georgetown              =  78.50   10   5   70.80( 212)    0   3  |    0   4  |   78.58   96 |   78.58   95 |   78.02   98 |   79.62   78  BIG EAST
  98  Wright State            =  78.31    8   5   70.98( 208)    0   0  |    0   0  |   78.46   97 |   78.56   96 |   77.24  102 |   74.47  129  HORIZON
  99  Akron                   =  78.29    7   3   69.73( 249)    0   0  |    0   0  |   78.18   99 |   78.19   99 |   78.98   93 |   77.40   99  MAC
 100  Illinois State          =  78.10    7   6   73.01( 129)    0   0  |    0   3  |   78.01  101 |   78.16  100 |   78.38   96 |   75.67  113  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 101  George Mason            =  78.04   12   2   63.74( 365)    0   0  |    0   0  |   78.12  100 |   78.07  101 |   77.67  101 |   78.18   89  A10
 102  Colorado State          =  77.53    9   6   74.93(  76)    0   1  |    0   1  |   77.46  102 |   77.60  102 |   77.75  100 |   77.84   95  PAC-12
 103  McNeese                 =  77.47    9   2   70.28( 228)    0   0  |    0   0  |   77.38  104 |   77.40  104 |   77.99   99 |   80.72   72  SOUTHLAND
 104  UC Santa Barbara        =  77.18    8   2   67.80( 320)    0   0  |    0   0  |   77.39  103 |   77.42  103 |   75.85  112 |   75.77  111  BIG WEST
 105  Boston College          =  77.03   11   3   65.76( 353)    0   0  |    0   2  |   77.15  105 |   77.12  105 |   76.32  109 |   76.87  105  ACC
 106  Sam Houston             =  76.85    5   6   79.54(  19)    0   1  |    0   2  |   76.97  106 |   76.82  106 |   76.38  107 |   75.68  112  CUSA
 107  Miami (OH)              =  76.68    9   2   69.68( 253)    0   0  |    0   0  |   76.68  107 |   76.68  107 |   76.69  105 |   79.22   85  MAC
 108  Dayton                  =  76.39    8   7   69.62( 257)    0   0  |    0   1  |   76.20  111 |   76.44  108 |   77.09  104 |   74.74  126  A10
 109  UNC Wilmington          =  76.29   10   1   68.34( 301)    0   0  |    0   0  |   76.29  109 |   76.33  109 |   76.23  110 |   78.01   91  CAA
 110  UNLV                    =  76.20    7   6   76.01(  55)    0   1  |    0   4  |   76.25  110 |   76.21  110 |   75.96  111 |   76.33  108  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 111  Kansas State            =  76.16    8   6   72.59( 145)    0   2  |    1   3  |   76.18  112 |   75.97  113 |   76.46  106 |   76.60  106  BIG 12
 112  Saint Joseph's          =  76.11   11   2   66.79( 340)    0   0  |    0   0  |   76.07  113 |   76.06  112 |   76.37  108 |   78.85   87  A10
 113  Western Kentucky        =  76.09    7   4   73.20( 119)    0   1  |    0   1  |   76.32  108 |   76.12  111 |   75.05  115 |   75.21  119  CUSA
 114  St. Bonaventure         =  75.60   10   4   67.59( 327)    0   0  |    0   0  |   75.66  115 |   75.68  114 |   75.17  114 |   74.87  123  A10
 115  Tennessee Tech          =  75.45   10   3   70.88( 211)    0   2  |    0   2  |   76.03  114 |   74.85  118 |   74.05  127 |   73.40  142  SOCON
 116  Charlotte               =  75.39   11   2   68.94( 280)    0   0  |    0   0  |   75.50  116 |   75.48  116 |   74.79  116 |   77.66   97  AMERICAN
 117  Montana State           =  75.32    4   6   77.47(  34)    0   2  |    0   3  |   75.36  117 |   75.55  115 |   74.74  117 |   72.90  148  BIG SKY
 118  Penn State              =  75.02    9   5   68.90( 283)    0   2  |    0   2  |   75.18  118 |   75.14  117 |   74.10  126 |   75.61  115  BIG TEN
 119  Liberty                 =  74.89    7   4   69.77( 245)    0   0  |    0   0  |   74.83  120 |   74.75  119 |   75.39  113 |   74.52  128  CUSA
 120  Rhode Island            =  74.72   10   3   66.72( 344)    0   0  |    0   0  |   74.86  119 |   74.71  120 |   74.18  123 |   75.47  116  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 121  Pacific                 =  74.14    8   6   70.92( 210)    0   1  |    0   1  |   74.09  121 |   74.12  122 |   74.38  122 |   74.25  131  WCC
 122  Northwestern            =  74.11    7   7   73.09( 125)    0   2  |    0   3  |   73.98  124 |   74.07  124 |   74.73  118 |   76.26  109  BIG TEN
 123  Arkansas State          =  74.05   10   3   66.05( 351)    0   0  |    0   1  |   73.91  126 |   74.19  121 |   74.43  121 |   75.01  120  SUN BELT
 124  Kennesaw State          =  74.05    7   3   69.02( 277)    0   0  |    0   1  |   74.04  123 |   73.85  125 |   74.45  120 |   74.77  125  CUSA
 125  Fordham                 =  74.00   11   2   66.46( 347)    0   1  |    0   1  |   73.98  125 |   74.07  123 |   73.97  128 |   77.23  101  A10
 126  Cal State Fullerton     =  73.87    6   4   72.85( 136)    0   2  |    0   3  |   74.05  122 |   73.72  128 |   73.41  132 |   73.57  139  BIG WEST
 127  Stephen F. Austin       =  73.87    6   6   70.61( 221)    0   0  |    0   1  |   73.82  127 |   73.84  126 |   74.13  124 |   73.53  141  SOUTHLAND
 128  St. Thomas              =  73.73    7   8   69.74( 247)    0   0  |    0   1  |   73.72  131 |   73.55  132 |   74.12  125 |   70.85  177  SUMMIT
 129  Loyola Chicago          =  73.63    7   6   72.32( 159)    0   0  |    0   0  |   73.78  130 |   73.77  127 |   72.71  143 |   71.16  172  A10
 130  James Madison           =  73.63    9   4   68.23( 306)    0   0  |    0   0  |   73.82  129 |   73.59  130 |   72.88  139 |   72.79  150  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 131  Belmont                 =  73.57    7   6   71.62( 186)    0   0  |    0   0  |   73.40  135 |   73.41  135 |   74.58  119 |   75.35  117  MVC
 132  San Diego               =  73.56    9   4   71.11( 204)    0   0  |    0   1  |   73.82  128 |   73.60  129 |   72.37  147 |   74.56  127  WCC
 133  Richmond                =  73.51    8   6   70.64( 220)    0   0  |    0   0  |   73.67  132 |   73.43  134 |   73.00  135 |   72.91  147  A10
 134  App State               =  73.48    7   5   73.67( 108)    0   0  |    0   1  |   73.60  133 |   73.56  131 |   72.79  140 |   73.95  135  SUN BELT
 135  Furman                  =  73.42   10   3   67.43( 331)    0   0  |    0   0  |   73.51  134 |   73.52  133 |   72.89  138 |   74.01  133  SOCON
 136  San Francisco           =  73.37    9   6   71.12( 202)    0   0  |    0   0  |   73.28  136 |   73.35  136 |   73.81  130 |   74.79  124  WCC
 137  Portland State          =  73.18    5   5   76.41(  46)    0   0  |    0   1  |   73.15  137 |   73.26  137 |   73.19  133 |   73.86  137  BIG SKY
 138  Hawai'i                 =  72.93    6   4   68.20( 307)    0   0  |    0   0  |   72.78  140 |   72.85  139 |   73.71  131 |   73.79  138  MOUNTAIN WEST
 139  Washington State        =  72.86    5  10   76.73(  42)    0   2  |    0   3  |   72.85  138 |   72.99  138 |   72.62  144 |   71.46  167  PAC-12
 140  Central Arkansas        =  72.68    7   4   76.90(  40)    0   2  |    0   4  |   72.85  139 |   72.67  142 |   71.95  153 |   76.22  110  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 141  Siena                   =  72.63   11   4   69.83( 243)    0   1  |    0   1  |   72.55  143 |   72.76  140 |   72.74  141 |   75.64  114  METRO
 142  Southern Illinois       =  72.59    6   7   70.11( 232)    0   0  |    0   0  |   72.55  144 |   72.53  145 |   72.90  137 |   71.08  173  MVC
 143  Marshall                =  72.58    6   6   69.18( 272)    0   0  |    0   2  |   72.71  141 |   72.74  141 |   71.69  160 |   69.90  195  SUN BELT
 144  Utah Valley             =  72.48    5   5   72.48( 153)    0   0  |    0   0  |   72.40  146 |   72.43  148 |   72.93  136 |   74.92  121  BIG WEST
 145  North Texas             =  72.47    7   5   69.54( 261)    0   0  |    0   0  |   72.49  145 |   72.53  144 |   72.26  149 |   72.85  149  AMERICAN
 146  William & Mary          =  72.45    6   5   73.49( 113)    0   2  |    0   2  |   72.36  147 |   72.61  143 |   72.58  145 |   73.92  136  CAA
 147  Old Dominion            =  72.44    9   4   69.51( 262)    0   1  |    0   1  |   72.68  142 |   72.43  147 |   71.42  165 |   73.07  144  SUN BELT
 148  Temple                  =  72.40    7   7   71.44( 192)    0   0  |    0   0  |   72.19  150 |   72.46  146 |   73.16  134 |   72.06  157  AMERICAN
 149  UIC                     =  72.38    8   5   68.04( 311)    0   0  |    0   2  |   72.31  149 |   72.37  150 |   72.72  142 |   74.39  130  MVC
 150  Towson                  =  72.24    6   6   71.44( 193)    0   0  |    0   0  |   72.34  148 |   71.95  151 |   72.34  148 |   71.96  158  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 151  Kent State              =  72.07    8   3   70.01( 238)    0   0  |    0   0  |   71.81  152 |   72.42  149 |   72.56  146 |   74.90  122  MAC
 152  Northern Iowa           =  71.88    5   8   74.76(  80)    0   2  |    0   2  |   71.51  158 |   71.62  156 |   73.90  129 |   73.97  134  MVC
 153  Valparaiso              =  71.82    7   5   68.28( 305)    0   0  |    1   0  |   71.87  151 |   71.72  153 |   71.75  157 |   72.68  152  MVC
 154  Tennessee State         =  71.76    4   4   73.85( 105)    0   0  |    0   3  |   71.77  153 |   71.74  152 |   71.74  158 |   70.97  174  OVC
 155  Florida Atlantic        =  71.70    5   6   73.43( 114)    0   0  |    0   0  |   71.69  154 |   71.69  154 |   71.75  156 |   72.97  145  AMERICAN
 156  San José State          =  71.64    8   5   67.82( 318)    0   0  |    0   0  |   71.61  157 |   71.63  155 |   71.75  155 |   71.54  166  MOUNTAIN WEST
 157  Colgate                 =  71.59    6   7   74.33(  92)    0   1  |    0   2  |   71.65  156 |   71.27  163 |   71.96  152 |   70.68  180  PATRIOT
 158  Campbell                =  71.51    6   8   75.35(  69)    0   1  |    0   2  |   71.45  160 |   71.50  157 |   71.79  154 |   71.24  170  CAA
 159  UT Martin               =  71.49    6   7   72.37( 157)    0   0  |    0   0  |   71.68  155 |   71.46  159 |   70.75  178 |   70.08  189  OVC
 160  Pennsylvania            =  71.48    8   5   69.63( 256)    0   2  |    0   2  |   71.47  159 |   71.48  158 |   71.51  162 |   74.03  132  IVY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 161  Yale                    =  71.30    5   7   74.07( 100)    0   0  |    0   1  |   71.16  166 |   71.20  165 |   72.11  150 |   73.56  140  IVY
 162  Georgia Tech            =  71.29    8   7   68.02( 312)    0   2  |    0   4  |   71.23  164 |   71.32  160 |   71.50  163 |   71.31  169  ACC
 163  Idaho                   =  71.24    2   8   74.51(  86)    0   0  |    0   0  |   71.09  167 |   71.15  166 |   72.01  151 |   68.30  223  BIG SKY
 164  Charleston              =  71.23    5   6   72.02( 171)    0   0  |    0   0  |   71.22  165 |   71.27  162 |   71.20  166 |   71.36  168  CAA
 165  Ohio                    =  71.22    8   3   67.95( 315)    0   0  |    0   1  |   71.24  163 |   71.25  164 |   71.11  169 |   72.51  154  MAC
 166  Rice                    =  71.21    8   5   70.10( 234)    0   0  |    0   0  |   71.29  161 |   71.28  161 |   70.71  179 |   71.55  165  AMERICAN
 167  Lamar                   =  71.04    5   7   70.39( 224)    0   0  |    0   0  |   71.25  162 |   70.86  169 |   70.51  183 |   68.20  226  SOUTHLAND
 168  Florida International   =  71.02    7   4   68.70( 288)    0   0  |    0   0  |   71.02  169 |   70.77  173 |   71.47  164 |   72.17  156  CUSA
 169  Middle Tennessee        =  70.99    6   5   72.71( 139)    0   1  |    0   2  |   70.90  170 |   70.83  172 |   71.69  161 |   73.10  143  CUSA
 170  Pepperdine              =  70.97    8   5   67.81( 319)    0   0  |    0   0  |   71.03  168 |   71.02  167 |   70.61  181 |   69.48  209  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 171  UT Rio Grande Valley    =  70.94    5   7   73.13( 122)    0   0  |    0   1  |   70.79  172 |   70.83  171 |   71.74  159 |   71.56  164  SOUTHLAND
 172  Toledo                  =  70.84    6   7   73.32( 116)    0   2  |    0   2  |   70.74  174 |   70.91  168 |   71.11  168 |   72.70  151  MAC
 173  Bowling Green           =  70.74    5   6   69.71( 251)    0   1  |    0   1  |   70.61  177 |   70.84  170 |   71.07  171 |   70.58  181  MAC
 174  Boston University       =  70.74    9   4   68.51( 295)    0   0  |    0   0  |   70.79  173 |   70.66  176 |   70.66  180 |   71.69  161  PATRIOT
 175  Columbia                =  70.71    9   4   64.63( 362)    0   1  |    0   1  |   70.89  171 |   70.39  187 |   70.51  182 |   71.93  159  IVY
 176  Drake                   =  70.69    7   7   69.23( 271)    0   1  |    0   1  |   70.63  175 |   70.70  174 |   70.95  174 |   69.90  194  MVC
 177  East Tennessee State    =  70.65    9   5   68.34( 302)    0   0  |    0   1  |   70.61  178 |   70.63  177 |   70.89  176 |   72.93  146  SOCON
 178  Utah                    =  70.62    7   7   67.78( 322)    0   0  |    0   1  |   70.57  180 |   70.57  178 |   70.96  173 |   71.17  171  BIG 12
 179  Cornell                 =  70.59    5   6   69.45( 265)    0   0  |    0   1  |   70.53  183 |   70.46  185 |   71.05  172 |   69.86  199  IVY
 180  Stony Brook             =  70.56    7   4   65.83( 352)    0   0  |    0   1  |   70.57  179 |   70.56  179 |   70.51  184 |   69.88  196  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 181  Cal State Northridge    =  70.53    5   5   69.90( 241)    0   0  |    0   0  |   70.45  186 |   70.53  181 |   70.91  175 |   70.76  178  BIG WEST
 182  South Dakota State      =  70.50    8   5   68.65( 290)    0   0  |    0   0  |   70.56  181 |   70.56  180 |   70.14  189 |   71.86  160  SUMMIT
 183  Texas A&M-Corpus Christ =  70.50    5   7   76.54(  44)    0   1  |    0   1  |   70.51  184 |   70.49  183 |   70.48  185 |   71.66  162  SOUTHLAND
 184  Louisiana Tech          =  70.47    8   5   68.97( 279)    0   1  |    0   1  |   70.48  185 |   70.48  184 |   70.43  186 |   72.54  153  SUN BELT
 185  Western Michigan        =  70.44    6   4   70.10( 233)    0   0  |    0   1  |   70.62  176 |   70.67  175 |   69.25  203 |   69.87  198  MAC
 186  Delaware                =  70.39    6   5   71.97( 174)    0   1  |    0   1  |   70.54  182 |   70.50  182 |   69.53  197 |   69.92  192  CUSA
 187  Hofstra                 =  70.29    3   9   73.13( 123)    0   1  |    0   3  |   70.02  194 |   70.45  186 |   71.17  167 |   69.28  213  CAA
 188  Princeton               =  70.26    6   7   72.67( 141)    0   0  |    0   1  |   70.33  187 |   70.32  188 |   69.82  192 |   69.48  208  IVY
 189  New Mexico State        =  70.25    2   8   76.28(  50)    0   1  |    0   3  |   70.15  192 |   70.15  190 |   70.83  177 |   67.88  229  CUSA
 190  Eastern Michigan        =  70.21    6   5   70.52( 222)    0   0  |    0   1  |   70.28  188 |   70.14  191 |   70.09  190 |   70.27  185  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 191  Loyola Marymount        =  70.20    7   8   69.44( 266)    0   0  |    0   0  |   70.23  189 |   70.09  193 |   70.25  188 |   70.27  184  WCC
 192  UTEP                    =  70.10    7   4   66.53( 346)    0   0  |    0   0  |   70.18  191 |   70.28  189 |   69.41  199 |   69.61  206  MOUNTAIN WEST
 193  UC Davis                =  70.00    7   5   65.70( 355)    0   0  |    0   0  |   69.74  195 |   70.01  196 |   71.09  170 |   69.81  202  MOUNTAIN WEST
 194  Bethune-Cookman         =  69.96    1  12   85.28(   5)    0   2  |    0   6  |   70.07  193 |   70.06  194 |   69.27  202 |   65.54  267  SWAC
 195  Northern Illinois       =  69.94    9   5   72.06( 169)    0   1  |    0   2  |   70.18  190 |   70.04  195 |   68.73  217 |   70.69  179  HORIZON
 196  Queens University       =  69.88    8   8   73.35( 115)    0   3  |    0   5  |   69.67  196 |   70.12  192 |   70.36  187 |   71.61  163  ATLANTIC SUN
 197  UAB                     =  69.57    6   8   68.70( 289)    0   0  |    0   0  |   69.51  198 |   69.47  199 |   70.05  191 |   70.37  183  AMERICAN
 198  Massachusetts           =  69.56    6   6   68.92( 282)    0   0  |    0   0  |   69.58  197 |   69.63  197 |   69.31  201 |   69.46  211  MAC
 199  Mercer                  =  69.46    5   9   75.86(  58)    0   0  |    0   1  |   69.46  199 |   69.42  200 |   69.52  198 |   69.83  200  SOCON
 200  Denver                  =  69.35    4  10   74.17(  97)    0   1  |    0   1  |   69.40  200 |   69.26  202 |   69.32  200 |   66.76  252  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 201  Duquesne                =  69.29    7   6   64.28( 363)    0   0  |    0   0  |   69.29  202 |   69.37  201 |   69.14  206 |   69.82  201  A10
 202  American University     =  69.26    7   7   71.99( 173)    0   0  |    0   1  |   69.33  201 |   69.21  203 |   69.06  209 |   69.69  203  PATRIOT
 203  Buffalo                 =  69.15    3   8   73.53( 112)    0   0  |    0   0  |   69.08  204 |   69.11  205 |   69.54  196 |   67.59  237  MAC
 204  Merrimack               =  69.08    6   8   69.56( 260)    0   2  |    0   2  |   68.98  205 |   68.96  207 |   69.73  193 |   68.25  225  METRO
 205  Northwestern State      =  69.06    5   7   75.68(  61)    0   0  |    0   2  |   68.97  206 |   69.00  206 |   69.56  195 |   69.08  214  SOUTHLAND
 206  Florida Gulf Coast      =  69.04    4   8   70.96( 209)    0   0  |    0   1  |   69.16  203 |   68.92  208 |   68.74  216 |   65.90  261  ATLANTIC SUN
 207  Samford                 =  68.87    5   6   72.60( 143)    0   0  |    0   1  |   68.84  208 |   68.85  209 |   69.02  210 |   69.61  205  SOCON
 208  Houston Christian       =  68.81    7   5   67.24( 332)    0   0  |    0   2  |   68.92  207 |   68.82  210 |   68.31  223 |   67.86  231  SOUTHLAND
 209  Tulane                  =  68.78    7   7   67.61( 324)    0   0  |    0   0  |   68.74  209 |   68.72  212 |   69.07  208 |   67.92  228  AMERICAN
 210  Portland                =  68.76    5   8   72.32( 160)    0   0  |    0   0  |   68.68  211 |   68.77  211 |   69.13  207 |   69.50  207  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 211  Cal Poly                =  68.69    2   8   78.82(  22)    0   1  |    0   1  |   68.67  212 |   68.69  213 |   68.82  214 |   67.47  239  BIG WEST
 212  Fresno State            =  68.69    8   6   68.45( 296)    0   0  |    0   0  |   68.40  216 |   69.49  198 |   68.49  221 |   72.42  155  PAC-12
 213  UT Arlington            =  68.64    4   6   72.47( 155)    0   0  |    0   1  |   68.47  214 |   69.12  204 |   68.49  220 |   70.53  182  UAC
 214  Elon                    =  68.60    5   7   72.67( 140)    0   0  |    0   1  |   68.73  210 |   68.62  214 |   67.96  227 |   68.45  221  CAA
 215  Harvard                 =  68.57    2  10   71.99( 172)    0   1  |    0   2  |   68.43  215 |   68.33  217 |   69.59  194 |   65.52  268  IVY
 216  Oral Roberts            =  68.44    4   7   77.34(  37)    0   0  |    0   4  |   68.49  213 |   68.59  215 |   67.92  228 |   67.84  233  SUMMIT
 217  Eastern Washington      =  68.41    2   9   77.88(  29)    0   0  |    0   0  |   68.16  219 |   68.58  216 |   69.14  205 |   69.03  217  BIG SKY
 218  Jacksonville State      =  68.30    6   6   70.39( 225)    0   1  |    0   1  |   68.17  218 |   68.26  220 |   68.90  213 |   70.86  176  CUSA
 219  Northern Arizona        =  68.15    2   8   82.30(  10)    0   2  |    0   3  |   68.29  217 |   68.26  219 |   67.38  239 |   65.05  277  BIG SKY
 220  Howard                  =  68.02    7   7   67.96( 314)    0   0  |    0   0  |   67.90  222 |   68.31  218 |   68.02  225 |   69.47  210  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 221  Georgia State           =  67.98    4   9   69.57( 259)    0   0  |    0   0  |   68.06  220 |   68.15  221 |   67.34  241 |   63.04  308  SUN BELT
 222  Northeastern            =  67.97    5   9   74.69(  81)    0   1  |    0   1  |   68.02  221 |   68.01  222 |   67.66  232 |   67.28  243  CAA
 223  Utah Tech               =  67.78    4   7   76.09(  52)    0   1  |    0   1  |   67.64  225 |   67.69  227 |   68.51  219 |   69.90  193  BIG SKY
 224  UC San Diego            =  67.76    3   7   73.05( 128)    0   1  |    0   1  |   67.53  228 |   67.67  228 |   68.90  212 |   69.99  191  BIG WEST
 225  Green Bay               =  67.74    4   9   72.36( 158)    0   0  |    0   1  |   67.67  224 |   67.87  224 |   67.78  231 |   67.01  249  HORIZON
 226  Cal State Bakersfield   =  67.72    5   5   70.29( 227)    0   0  |    0   0  |   67.88  223 |   67.89  223 |   66.68  247 |   65.54  266  BIG WEST
 227  Western Carolina        =  67.64    4   7   75.32(  70)    0   1  |    0   2  |   67.61  226 |   67.79  226 |   67.51  235 |   68.27  224  SOCON
 228  Vermont                 =  67.58    4  10   70.10( 236)    0   1  |    0   1  |   67.59  227 |   67.13  233 |   68.39  222 |   64.99  278  AM. EAST
 229  Montana                 =  67.56    3   7   76.08(  53)    0   1  |    0   1  |   67.36  231 |   67.79  225 |   68.01  226 |   69.05  216  BIG SKY
 230  Austin Peay             =  67.53    2   8   73.20( 118)    0   0  |    0   0  |   67.46  229 |   67.50  229 |   67.91  229 |   66.87  251  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 231  Youngstown State        =  67.44    5   7   73.70( 107)    0   1  |    0   3  |   67.38  230 |   67.50  230 |   67.59  234 |   70.10  188  HORIZON
 232  North Dakota State      =  67.40    3  12   74.47(  89)    0   0  |    0   1  |   67.15  232 |   67.24  231 |   68.72  218 |   67.06  247  SUMMIT
 233  Northern Colorado       =  67.32    3   7   73.78( 106)    0   1  |    0   1  |   66.97  235 |   67.14  232 |   69.17  204 |   70.10  187  BIG SKY
 234  Presbyterian            =  67.18    4   8   74.46(  90)    0   0  |    0   2  |   67.11  233 |   67.01  235 |   67.79  230 |   67.24  244  BIG SOUTH
 235  Bradley                 =  67.16    3   9   69.89( 242)    0   0  |    0   0  |   66.91  236 |   66.89  238 |   68.77  215 |   67.67  234  MVC
 236  Long Beach State        =  66.99    4   8   74.59(  83)    0   1  |    0   1  |   66.98  234 |   66.98  236 |   67.09  242 |   68.40  222  BIG WEST
 237  Abilene Christian       =  66.95    4   6   71.10( 205)    0   0  |    0   0  |   66.87  237 |   66.85  240 |   67.50  237 |   67.34  241  UAC
 238  Coastal Carolina        =  66.95    6   7   71.23( 200)    0   1  |    0   2  |   66.62  245 |   67.12  234 |   68.06  224 |   68.59  220  SUN BELT
 239  La Salle                =  66.94    6   7   71.65( 184)    0   2  |    0   2  |   66.86  238 |   66.89  237 |   67.40  238 |   69.87  197  A10
 240  Iona                    =  66.79    6   9   68.32( 303)    0   1  |    0   2  |   66.69  242 |   66.63  245 |   67.51  236 |   65.97  260  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 241  Radford                 =  66.76    4   9   74.97(  75)    0   0  |    0   1  |   66.85  239 |   66.86  239 |   66.22  253 |   67.07  246  BIG SOUTH
 242  Drexel                  =  66.70    7   6   67.97( 313)    0   1  |    0   1  |   66.66  243 |   66.71  243 |   66.81  244 |   70.11  186  CAA
 243  Troy                    =  66.69    4   8   69.50( 263)    0   0  |    0   1  |   66.58  246 |   66.59  247 |   67.36  240 |   67.88  230  SUN BELT
 244  Bellarmine              =  66.67    6   7   73.05( 127)    0   2  |    0   2  |   66.64  244 |   66.66  244 |   66.79  245 |   68.68  219  ATLANTIC SUN
 245  Chattanooga             =  66.58    5   7   66.23( 350)    0   0  |    0   1  |   66.72  240 |   66.79  241 |   65.55  266 |   64.18  291  SOCON
 246  Evansville              =  66.55    5   7   70.65( 218)    0   0  |    0   0  |   66.69  241 |   66.59  246 |   65.89  260 |   66.38  257  MVC
 247  California Baptist      =  66.52    5   7   70.70( 216)    0   0  |    0   1  |   65.93  254 |   66.56  248 |   68.94  211 |   70.96  175  BIG WEST
 248  Tarleton State          =  66.51    6   5   69.37( 268)    0   0  |    0   1  |   66.37  247 |   66.72  242 |   66.73  246 |   69.99  190  UAC
 249  Indiana State           =  66.29    4   9   71.12( 203)    0   1  |    0   2  |   66.19  249 |   66.18  251 |   66.96  243 |   66.19  259  MVC
 250  Oakland                 =  66.28    2  13   83.35(   8)    0   3  |    0   6  |   66.00  253 |   66.21  250 |   67.63  233 |   67.95  227  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 251  UC Riverside            =  66.27    2   8   74.48(  87)    0   1  |    0   1  |   66.29  248 |   66.32  249 |   66.07  257 |   65.43  272  BIG WEST
 252  Monmouth                =  66.20    2  12   74.54(  84)    0   1  |    0   3  |   66.10  250 |   66.17  252 |   66.65  248 |   65.62  265  CAA
 253  IU Indianapolis         =  66.12    7   6   68.36( 300)    0   0  |    0   0  |   66.07  251 |   66.14  253 |   66.29  252 |   67.34  242  HORIZON
 254  Sacramento State        =  66.00    1   8   74.32(  93)    0   0  |    0   0  |   66.04  252 |   65.65  261 |   66.43  249 |   64.22  290  BIG WEST
 255  Dartmouth               =  65.93    4   7   66.30( 349)    0   0  |    0   0  |   65.87  255 |   65.91  256 |   66.22  254 |   63.65  298  IVY
 256  Charleston Southern     =  65.90    4   9   69.77( 246)    0   0  |    0   0  |   65.87  256 |   65.86  257 |   66.13  255 |   65.41  274  BIG SOUTH
 257  Milwaukee               =  65.83    2  12   78.63(  24)    0   2  |    0   4  |   65.80  258 |   65.96  255 |   65.70  265 |   64.52  285  HORIZON
 258  Longwood                =  65.80    6   7   68.08( 310)    0   0  |    0   0  |   65.79  259 |   65.80  259 |   65.90  259 |   66.74  253  BIG SOUTH
 259  South Dakota            =  65.78    5   9   68.93( 281)    0   1  |    0   2  |   65.72  260 |   65.77  260 |   66.08  256 |   65.42  273  SUMMIT
 260  UMass Lowell            =  65.70    6   7   69.58( 258)    0   0  |    0   1  |   65.86  257 |   65.99  254 |   64.49  281 |   65.85  262  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 261  South Alabama           =  65.50    6   7   69.15( 273)    0   0  |    0   1  |   65.40  261 |   65.82  258 |   65.32  269 |   69.33  212  SUN BELT
 262  Lipscomb                =  65.36    3  11   73.00( 130)    0   0  |    0   4  |   65.31  262 |   65.30  263 |   65.73  264 |   64.84  281  ATLANTIC SUN
 263  Wofford                 =  65.22    4   9   70.68( 217)    0   0  |    0   2  |   65.12  264 |   65.18  267 |   65.74  263 |   65.69  263  SOCON
 264  SIU Edwardsville        =  65.21    4   8   68.88( 285)    0   1  |    0   1  |   65.16  263 |   65.01  270 |   65.83  261 |   64.63  283  OVC
 265  Fairfield               =  65.19    8   5   65.23( 358)    0   0  |    0   0  |   64.99  267 |   65.23  266 |   65.97  258 |   69.05  215  METRO
 266  Louisiana               =  65.10    2   9   73.23( 117)    0   1  |    0   2  |   65.11  265 |   65.07  268 |   65.11  271 |   61.83  327  SUN BELT
 267  Omaha                   =  65.07    3  10   74.48(  88)    0   3  |    0   3  |   64.86  270 |   65.29  264 |   65.53  267 |   65.19  275  SUMMIT
 268  Grambling               =  65.06    5   6   72.89( 135)    0   2  |    0   2  |   65.11  266 |   65.05  269 |   64.87  274 |   67.43  240  SWAC
 269  Missouri State          =  65.01    2   7   71.32( 198)    0   1  |    0   1  |   64.71  271 |   65.26  265 |   65.83  262 |   66.51  255  CUSA
 270  East Carolina           =  64.97    4   9   67.55( 329)    0   0  |    0   0  |   64.98  268 |   64.98  271 |   64.90  273 |   63.90  296  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 271  Northern Kentucky       =  64.95    6   7   68.44( 297)    0   1  |    0   1  |   64.38  277 |   65.51  262 |   66.38  251 |   68.90  218  HORIZON
 272  Winthrop                =  64.94    1  11   72.28( 162)    0   2  |    0   2  |   64.67  272 |   64.79  275 |   66.42  250 |   63.62  299  BIG SOUTH
 273  Air Force               =  64.93    8   5   65.68( 356)    0   0  |    0   0  |   64.87  269 |   64.85  273 |   65.32  270 |   66.36  258  MOUNTAIN WEST
 274  Southern Miss           =  64.71    4   9   72.56( 147)    0   2  |    0   2  |   64.67  273 |   64.83  274 |   64.65  277 |   67.04  248  SUN BELT
 275  Georgia Southern        =  64.70    4  10   69.43( 267)    0   0  |    0   0  |   64.60  275 |   64.75  277 |   65.04  272 |   65.08  276  SUN BELT
 276  Idaho State             =  64.63    2   9   75.64(  62)    0   1  |    0   1  |   64.50  276 |   64.86  272 |   64.78  276 |   65.44  271  BIG SKY
 277  Central Michigan        =  64.62    3   8   75.39(  67)    0   0  |    0   1  |   64.62  274 |   64.77  276 |   64.34  283 |   66.59  254  MAC
 278  Marist                  =  64.35    3   9   67.79( 321)    0   0  |    0   2  |   64.15  280 |   64.16  280 |   65.52  268 |   63.95  295  METRO
 279  UNC Greensboro          =  64.23    3   9   72.07( 168)    0   0  |    0   1  |   64.21  278 |   64.29  279 |   64.18  285 |   62.38  318  SOCON
 280  Long Island University  =  64.18    2  13   78.24(  27)    0   1  |    0   3  |   64.10  281 |   64.04  283 |   64.79  275 |   65.44  270  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 281  SE Louisiana            =  64.10    6   9   76.30(  49)    0   2  |    0   3  |   63.96  284 |   64.12  281 |   64.62  279 |   69.68  204  SOUTHLAND
 282  North Dakota            =  64.09    6   8   71.53( 188)    0   0  |    0   1  |   63.96  285 |   64.45  278 |   63.99  291 |   67.61  236  SUMMIT
 283  Kansas City             =  63.99    7   7   65.75( 354)    0   0  |    0   1  |   64.19  279 |   64.11  282 |   62.92  306 |   62.50  315  SUMMIT
 284  Jacksonville            =  63.99    1  10   81.73(  12)    0   2  |    0   4  |   63.99  282 |   63.98  284 |   64.00  290 |   62.06  323  ATLANTIC SUN
 285  North Carolina A&T      =  63.92    4   6   66.78( 342)    0   0  |    0   0  |   63.98  283 |   63.80  286 |   63.86  294 |   64.39  287  CAA
 286  Brown                   =  63.75    5   8   64.88( 359)    0   0  |    0   0  |   63.65  287 |   63.59  288 |   64.50  280 |   63.01  309  IVY
 287  Little Rock             =  63.72    4   9   71.84( 179)    0   0  |    0   0  |   63.76  286 |   63.76  287 |   63.47  300 |   64.06  294  UAC
 288  Southeast Missouri Stat =  63.65    3   8   72.99( 131)    0   0  |    0   0  |   63.55  289 |   63.47  290 |   64.47  282 |   65.48  269  OVC
 289  UNC Asheville           =  63.49    3  10   71.21( 201)    0   0  |    0   0  |   63.19  294 |   63.96  285 |   63.88  293 |   64.33  288  BIG SOUTH
 290  Lindenwood              =  63.49    2  10   72.06( 170)    0   1  |    0   2  |   63.53  290 |   63.09  293 |   64.02  289 |   62.53  314  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 291  North Florida           =  63.45    6   7   73.17( 120)    0   3  |    0   4  |   63.61  288 |   63.06  294 |   63.46  301 |   66.95  250  ATLANTIC SUN
 292  Stonehill               =  63.33    4   8   74.14(  98)    0   1  |    0   1  |   63.09  295 |   63.48  289 |   64.10  287 |   64.11  293  NEC
 293  Ball State              =  63.32    2   8   72.52( 150)    0   0  |    0   1  |   63.30  293 |   63.27  291 |   63.54  298 |   63.15  307  MAC
 294  East Texas A&M          =  63.20    3  10   76.60(  43)    0   1  |    0   1  |   63.32  291 |   63.11  292 |   62.89  308 |   66.47  256  SOUTHLAND
 295  Weber State             =  63.20    3   9   75.25(  71)    0   2  |    0   2  |   62.96  298 |   62.99  296 |   64.64  278 |   67.86  232  BIG SKY
 296  Stetson                 =  63.11    1  12   80.94(  15)    0   1  |    0   4  |   63.07  297 |   63.06  295 |   63.40  302 |   61.34  330  ATLANTIC SUN
 297  Eastern Kentucky        =  63.10    2   8   71.70( 181)    0   0  |    0   1  |   63.30  292 |   62.70  303 |   63.01  304 |   63.46  303  UAC
 298  LSU New Orleans         =  63.10    1  11   74.01( 101)    0   4  |    0   4  |   62.93  299 |   62.89  301 |   64.21  284 |   63.00  310  SOUTHLAND
 299  Incarnate Word          =  63.01    1  13   78.98(  21)    0   3  |    0   4  |   62.84  301 |   62.78  302 |   64.15  286 |   61.78  328  SOUTHLAND
 300  Lafayette               =  63.01    3  10   70.17( 230)    0   0  |    0   1  |   63.07  296 |   62.98  298 |   62.78  310 |   61.02  335  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 301  Morehead State          =  62.89    4   9   71.53( 187)    0   0  |    0   2  |   62.92  300 |   62.19  307 |   64.06  288 |   64.57  284  OVC
 302  Southern Utah           =  62.79    0  11   76.00(  56)    0   1  |    0   1  |   62.64  304 |   62.67  304 |   63.66  296 |   60.84  339  BIG SKY
 303  Mercyhurst              =  62.79    5   8   74.87(  77)    0   0  |    0   3  |   62.66  303 |   62.61  305 |   63.67  295 |   67.16  245  NEC
 304  Robert Morris           =  62.76    3  11   71.36( 197)    0   0  |    0   1  |   62.39  306 |   62.96  299 |   63.95  292 |   65.63  264  HORIZON
 305  Fairleigh Dickinson     =  62.66    6   7   76.36(  48)    0   3  |    0   3  |   62.43  305 |   62.99  297 |   63.00  305 |   67.64  235  NEC
 306  Lehigh                  =  62.57    4   8   68.53( 294)    0   0  |    0   1  |   62.82  302 |   61.98  309 |   62.61  313 |   63.62  300  PATRIOT
 307  Quinnipiac              =  62.45    4   9   69.03( 276)    0   2  |    0   2  |   62.16  308 |   62.92  300 |   62.84  309 |   64.91  280  METRO
 308  Le Moyne                =  62.42    3  10   71.65( 182)    0   1  |    0   2  |   62.29  307 |   62.25  306 |   63.25  303 |   62.11  322  NEC
 309  Saint Peter's           =  62.15    2   9   69.00( 278)    0   0  |    0   0  |   61.92  310 |   61.88  311 |   63.63  297 |   62.20  320  METRO
 310  Nicholls                =  62.14    2  10   71.65( 183)    0   1  |    0   1  |   62.01  309 |   62.01  308 |   62.91  307 |   63.87  297  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 311  Manhattan               =  61.76    6   7   64.80( 360)    0   1  |    0   1  |   61.64  313 |   61.55  314 |   62.66  311 |   63.20  306  METRO
 312  Bryant                  =  61.76    4  10   71.85( 178)    0   0  |    0   0  |   61.87  311 |   61.92  310 |   60.97  327 |   62.13  321  AM. EAST
 313  Wagner                  =  61.70    2   9   82.20(  11)    0   3  |    0   4  |   61.69  312 |   61.62  312 |   61.91  318 |   63.39  304  NEC
 314  Purdue Fort Wayne       =  61.60    4   8   67.52( 330)    0   0  |    0   0  |   61.48  314 |   61.61  313 |   62.11  315 |   64.68  282  HORIZON
 315  Hampton                 =  61.45    2   9   70.02( 237)    0   0  |    0   0  |   61.31  316 |   61.36  315 |   62.23  314 |   62.05  324  CAA
 316  Navy                    =  61.37    6   7   64.66( 361)    0   0  |    0   0  |   60.90  321 |   61.29  318 |   63.52  299 |   67.51  238  PATRIOT
 317  Sacred Heart            =  61.26    3  10   68.73( 287)    0   0  |    0   0  |   61.17  318 |   61.14  320 |   61.85  320 |   61.14  333  METRO
 318  VMI                     =  61.22    4   7   67.20( 333)    0   0  |    0   1  |   61.42  315 |   61.29  317 |   60.22  332 |   58.57  350  SOCON
 319  Southern Indiana        =  61.19    2   9   70.80( 213)    0   2  |    0   2  |   61.17  317 |   61.16  319 |   61.28  323 |   59.54  343  OVC
 320  Central Connecticut     =  61.16    4   7   70.10( 235)    0   0  |    0   1  |   60.90  322 |   61.34  316 |   61.89  319 |   64.93  279  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 321  West Georgia            =  61.10    3   8   72.14( 166)    0   1  |    0   2  |   60.91  320 |   60.99  323 |   62.10  316 |   62.75  311  UAC
 322  Southern                =  61.05    0  11   86.72(   2)    0   3  |    0   6  |   60.90  323 |   61.13  321 |   61.59  322 |   62.63  312  SWAC
 323  North Alabama           =  61.02    3   7   72.76( 138)    0   1  |    0   1  |   61.14  319 |   61.11  322 |   60.34  330 |   61.98  325  UAC
 324  Army                    =  60.91    5   8   65.44( 357)    0   1  |    0   1  |   60.85  325 |   60.70  325 |   61.59  321 |   61.55  329  PATRIOT
 325  Bucknell                =  60.91    4  10   72.49( 152)    0   1  |    0   1  |   60.88  324 |   60.81  324 |   61.26  324 |   64.29  289  PATRIOT
 326  South Carolina Upstate  =  60.78    3  10   68.90( 284)    0   1  |    0   1  |   60.54  327 |   60.66  326 |   62.01  317 |   60.87  338  BIG SOUTH
 327  UL Monroe               =  60.49    1  12   79.80(  18)    0   3  |    0   4  |   60.53  328 |   60.38  329 |   60.51  328 |   57.14  353  SUN BELT
 328  Detroit Mercy           =  60.33    1  10   73.98( 102)    0   2  |    0   3  |   59.69  335 |   60.53  328 |   62.65  312 |   63.61  301  HORIZON
 329  Alabama A&M             =  60.32    3   7   73.56( 111)    0   0  |    0   2  |   60.33  330 |   60.30  331 |   60.31  331 |   62.59  313  SWAC
 330  UMBC                    =  60.31    4  10   70.64( 219)    0   0  |    0   2  |   60.17  331 |   60.12  332 |   61.26  325 |   64.50  286  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 331  Chicago State           =  60.22    4  12   76.14(  51)    0   1  |    0   3  |   60.35  329 |   59.82  335 |   60.40  329 |   64.13  292  NEC
 332  UTSA                    =  60.08    4   8   69.82( 244)    0   0  |    0   2  |   60.64  326 |   59.02  339 |   59.67  334 |   62.30  319  AMERICAN
 333  Prairie View A&M        =  60.05    0  10   86.09(   3)    0   3  |    0   6  |   60.08  332 |   60.36  330 |   59.35  338 |   61.32  331  SWAC
 334  Norfolk State           =  59.94    1  13   75.23(  73)    0   0  |    0   2  |   59.63  337 |   59.99  334 |   61.18  326 |   58.96  346  MEAC
 335  Texas Southern          =  59.92    1  11   81.00(  14)    0   1  |    0   4  |   59.79  333 |   60.04  333 |   60.21  333 |   60.68  340  SWAC
 336  West Florida            =  59.67    1  12   67.60( 326)    0   0  |    0   0  |   59.68  336 |   59.68  336 |   59.58  335 |   56.22  358  ATLANTIC SUN
 337  The Citadel             =  59.58    3   9   72.45( 156)    0   0  |    0   1  |   59.35  339 |   60.53  327 |   58.78  343 |   61.05  334  SOCON
 338  New Hampshire           =  59.44    5  10   68.18( 308)    0   1  |    0   2  |   59.70  334 |   59.28  338 |   58.61  347 |   61.01  336  AM. EAST
 339  Binghamton              =  59.32    6   6   66.39( 348)    0   0  |    0   1  |   59.41  338 |   59.41  337 |   58.76  344 |   62.42  317  AM. EAST
 340  Coppin State            =  58.78    2  13   77.69(  32)    0   0  |    0   1  |   58.77  340 |   58.79  341 |   58.80  342 |   57.49  352  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 341  Niagara                 =  58.72    5   7   63.92( 364)    0   1  |    0   2  |   58.59  341 |   58.64  342 |   59.43  336 |   61.27  332  METRO
 342  Maine                   =  58.52    4  11   68.11( 309)    0   0  |    0   0  |   58.57  342 |   58.57  343 |   58.17  349 |   60.31  341  AM. EAST
 343  Alabama State           =  58.41    2   9   79.52(  20)    0   1  |    0   3  |   58.34  343 |   58.43  344 |   58.67  346 |   63.35  305  SWAC
 344  Cleveland State         =  58.30    3   8   73.91( 104)    0   0  |    0   0  |   58.09  348 |   58.92  340 |   58.09  351 |   63.55  302  HORIZON
 345  South Carolina State    =  58.29    3  11   71.48( 191)    0   0  |    0   1  |   58.33  344 |   58.40  345 |   57.93  353 |   58.62  349  MEAC
 346  UAlbany                 =  58.28    3  12   67.17( 334)    0   0  |    0   1  |   58.16  347 |   58.20  348 |   58.92  341 |   58.73  348  AM. EAST
 347  Gardner-Webb            =  58.27    1  11   77.66(  33)    0   2  |    0   3  |   58.25  346 |   58.22  347 |   58.45  348 |   53.93  363  BIG SOUTH
 348  Jackson State           =  58.18    2  12   84.71(   6)    0   3  |    0   5  |   58.29  345 |   58.20  349 |   57.70  354 |   61.89  326  SWAC
 349  Eastern Illinois        =  58.18    1  11   77.40(  36)    0   3  |    0   4  |   58.03  351 |   58.06  351 |   59.04  340 |   59.03  345  OVC
 350  Mount St. Mary's        =  58.09    4   9   66.79( 339)    0   1  |    0   2  |   57.66  353 |   58.39  346 |   59.40  337 |   62.49  316  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 351  Loyola Maryland         =  58.06    2  10   68.57( 292)    0   1  |    0   1  |   57.80  352 |   58.00  352 |   59.30  339 |   59.12  344  PATRIOT
 352  New Haven               =  58.04    3   9   71.30( 199)    0   1  |    0   2  |   58.08  349 |   57.98  353 |   57.97  352 |   60.95  337  NEC
 353  Western Illinois        =  57.98    1  11   71.50( 190)    0   1  |    0   3  |   58.07  350 |   58.08  350 |   57.40  355 |   53.61  364  OVC
 354  NJIT                    =  57.52    3  12   69.72( 250)    0   0  |    0   0  |   57.30  355 |   57.36  355 |   58.75  345 |   59.76  342  AM. EAST
 355  North Carolina Central  =  57.46    0  12   77.75(  31)    0   1  |    0   2  |   57.50  354 |   57.53  354 |   57.18  356 |   54.53  362  MEAC
 356  Holy Cross              =  57.02    1  12   69.69( 252)    0   1  |    0   2  |   56.82  356 |   56.88  358 |   58.12  350 |   56.21  359  PATRIOT
 357  Delaware State          =  56.74    3   9   66.79( 341)    0   1  |    0   1  |   56.81  357 |   57.01  357 |   55.90  357 |   56.86  355  MEAC
 358  Mississippi Valley Stat =  56.49    0  14   86.87(   1)    0   3  |    0   6  |   56.59  358 |   57.04  356 |   55.06  359 |   50.42  365  SWAC
 359  Rider                   =  54.24    2  11   69.24( 270)    0   2  |    0   2  |   54.05  359 |   54.13  359 |   55.24  358 |   56.72  356  METRO
 360  Maryland Eastern Shore  =  53.02    0  15   75.85(  59)    0   0  |    0   0  |   52.95  360 |   53.33  360 |   52.72  363 |   54.79  361  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 30
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.82]                                               [  3.75]       [  3.80]       [  4.15]       [  3.33]
 361  Canisius                =  52.87    3  10   68.30( 304)    0   0  |    0   1  |   52.65  362 |   52.75  362 |   53.98  360 |   58.08  351  METRO
 362  Morgan State            =  52.82    2  11   68.38( 299)    0   0  |    0   1  |   52.75  361 |   52.82  361 |   53.15  362 |   56.62  357  MEAC
 363  Florida A&M             =  51.43    0  12   75.01(  74)    0   1  |    0   1  |   51.10  363 |   51.00  363 |   53.63  361 |   57.01  354  SWAC
 364  Alcorn State            =  50.22    0  14   83.76(   7)    0   4  |    0   6  |   49.90  364 |   50.53  364 |   51.07  364 |   55.36  360  SWAC
 365  Arkansas-Pine Bluff     =  47.45    0  12   85.31(   4)    0   2  |    0   6  |   46.64  365 |   47.83  365 |   50.22  365 |   58.73  347  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         87.17     16   Vanderbilt
   2  BIG 12                      86.96     16   Houston
   3  BIG TEN                     86.14     18   Illinois
   4  BIG EAST                    84.62     11   UConn
   5  ACC                         83.98     18   Duke
   6  PAC-12                      81.45      9   Utah State
   7  A10                         76.19     14   George Washington
   8  MOUNTAIN WEST               75.54     10   Grand Canyon
   9  WCC                         74.76     10   Saint Mary's
  10  AMERICAN                    73.05     13   Wichita State
  11  MVC                         72.44     11   Murray State
  12  CUSA                        71.78     10   Sam Houston
  13  MAC                         70.60     12   Akron
  14  BIG WEST                    70.24     12   UC Irvine
  15  CAA                         69.19     13   UNC Wilmington
  16  IVY                         69.07      8   Pennsylvania
  17  SUN BELT                    68.48     14   Arkansas State
  18  BIG SKY                     68.14     11   Montana State
  19  SOUTHLAND                   68.10     12   McNeese
  20  SOCON                       67.48     11   Tennessee Tech
  21  SUMMIT                      67.38      8   St. Thomas
  22  BIG SOUTH                   65.96      9   High Point
  23  HORIZON                     65.80     12   Wright State
  24  UAC                         65.70      9   Central Arkansas
  25  ATLANTIC SUN                65.15      8   Queens University
  26  OVC                         63.98      9   Tennessee State
  27  PATRIOT                     63.54     10   Colgate
  28  METRO                       62.27     13   Siena
  29  NEC                         61.83      9   Long Island University
  30  AM. EAST                    60.94      9   Vermont
  31  SWAC                        58.21     12   Bethune-Cookman
  32  MEAC                        58.13      8   Howard
```
