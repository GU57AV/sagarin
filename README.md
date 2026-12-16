# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- [OLRE, Brady West's NCAA tournament rating (expected tournament wins), revived](docs/OLRE.md)
- [Injury adjustment: a team's rating without a player, from the player ratings](docs/INJURY.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-14. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 14 Monday.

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
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
   1  Illinois                = 103.83   10   1   74.44(  90)    2   1  |    3   1  |  104.26    1 |  103.67    1 |  102.31    1 |   94.74    2  BIG TEN
   2  Houston                 =  95.87   11   1   76.63(  56)    3   0  |    3   1  |   96.04    2 |   96.10    2 |   94.70    4 |   94.54    3  BIG 12
   3  Vanderbilt              =  95.77   11   0   71.23( 201)    0   0  |    1   0  |   95.90    3 |   95.88    3 |   94.97    3 |   92.72    6  SEC
   4  Duke                    =  95.75    8   2   78.15(  34)    2   2  |    3   2  |   95.88    4 |   95.45    4 |   95.72    2 |   94.97    1  ACC
   5  Utah State              =  95.19   10   1   70.53( 224)    1   0  |    3   0  |   95.33    5 |   95.18    5 |   94.59    6 |   88.82   18  PAC-12
   6  Arizona                 =  94.58    9   2   79.89(  20)    2   2  |    3   2  |   94.57    6 |   94.54    6 |   94.70    5 |   94.20    4  BIG 12
   7  Kansas                  =  93.04    9   2   78.81(  29)    1   2  |    1   2  |   93.29    7 |   93.02    7 |   92.00    8 |   89.81   12  BIG 12
   8  Miami                   =  92.38    9   3   72.80( 143)    3   2  |    3   3  |   92.64    8 |   92.08   10 |   91.80   10 |   86.74   28  ACC
   9  Florida                 =  92.12    9   2   78.70(  31)    2   2  |    3   2  |   92.17   10 |   92.13    8 |   91.88    9 |   93.38    5  SEC
  10  St. John's              =  92.10   10   2   74.95(  75)    2   1  |    2   2  |   92.29    9 |   91.92   11 |   91.61   11 |   90.12   10  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
  11  Iowa State              =  92.02    8   3   73.30( 125)    0   1  |    3   2  |   91.89   12 |   91.89   12 |   92.86    7 |   89.34   14  BIG 12
  12  UConn                   =  92.02    7   3   80.51(  16)    2   3  |    3   3  |   92.14   11 |   92.10    9 |   91.36   12 |   90.31    9  BIG EAST
  13  UCLA                    =  91.46   10   1   74.52(  86)    2   0  |    2   1  |   91.68   13 |   91.67   13 |   90.16   17 |   89.09   16  BIG TEN
  14  Virginia                =  90.77   11   1   70.92( 210)    0   0  |    2   0  |   90.88   14 |   90.80   14 |   90.25   13 |   89.06   17  ACC
  15  Texas                   =  90.63   11   0   68.97( 275)    1   0  |    4   0  |   90.81   15 |   90.74   15 |   89.64   21 |   90.38    8  SEC
  16  Texas Tech              =  90.62    8   2   73.36( 123)    1   0  |    2   2  |   90.76   16 |   90.71   16 |   89.82   20 |   88.29   20  BIG 12
  17  Gonzaga                 =  90.57    6   4   80.01(  18)    0   1  |    2   2  |   90.75   17 |   90.35   20 |   90.17   15 |   86.85   27  PAC-12
  18  Nebraska                =  90.57   10   1   74.81(  80)    0   0  |    0   1  |   90.69   18 |   90.59   17 |   89.99   19 |   89.73   13  BIG TEN
  19  BYU                     =  90.51    9   2   75.43(  67)    0   1  |    1   2  |   90.55   19 |   90.58   18 |   90.17   14 |   87.47   24  BIG 12
  20  Michigan State          =  90.34   10   1   73.91( 104)    1   0  |    3   1  |   90.38   20 |   90.41   19 |   90.02   18 |   92.23    7  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
  21  Michigan                =  89.77    7   5   79.56(  23)    0   2  |    2   2  |   89.45   22 |   90.30   21 |   90.16   16 |   89.28   15  BIG TEN
  22  Texas A&M               =  89.59   10   1   71.97( 168)    0   0  |    4   0  |   89.91   21 |   89.22   22 |   88.91   22 |   86.92   26  SEC
  23  West Virginia           =  89.01    9   2   74.38(  91)    1   2  |    2   2  |   89.28   23 |   88.78   23 |   88.33   23 |   85.50   32  BIG 12
  24  Auburn                  =  88.54    7   3   72.78( 144)    0   2  |    0   2  |   88.61   24 |   88.54   25 |   88.29   24 |   83.54   50  SEC
  25  Alabama                 =  88.42    7   4   81.13(  15)    1   3  |    2   4  |   88.40   28 |   88.61   24 |   88.18   25 |   87.72   23  SEC
  26  Indiana                 =  88.39   12   0   72.08( 164)    0   0  |    2   0  |   88.51   25 |   88.33   27 |   87.99   26 |   90.04   11  BIG TEN
  27  LSU                     =  88.26   11   0   72.29( 155)    2   0  |    3   0  |   88.42   27 |   88.49   26 |   87.14   30 |   88.39   19  SEC
  28  Louisville              =  88.08    7   4   82.09(  13)    2   2  |    3   2  |   88.05   30 |   88.19   28 |   87.97   27 |   88.11   22  ACC
  29  USC                     =  88.05   11   1   76.44(  58)    1   1  |    1   1  |   88.47   26 |   87.79   30 |   86.72   32 |   86.49   29  BIG TEN
  30  Marquette               =  87.82    8   4   71.35( 195)    0   3  |    0   3  |   88.24   29 |   87.27   32 |   87.06   31 |   79.36   83  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
  31  Ole Miss                =  87.59    9   1   70.45( 228)    1   1  |    1   1  |   87.80   31 |   87.85   29 |   86.22   36 |   84.74   37  SEC
  32  TCU                     =  87.28    9   2   72.92( 136)    1   1  |    2   1  |   87.37   32 |   87.39   31 |   86.66   33 |   85.45   33  BIG 12
  33  Arkansas                =  87.12    8   3   70.66( 219)    0   2  |    1   3  |   87.02   35 |   87.09   34 |   87.58   29 |   87.13   25  SEC
  34  Iowa                    =  87.00    7   4   74.24(  96)    0   1  |    1   2  |   87.06   34 |   87.16   33 |   86.46   35 |   84.14   43  BIG TEN
  35  Baylor                  =  86.74    7   3   73.45( 120)    1   2  |    1   3  |   86.87   36 |   86.93   35 |   85.83   38 |   83.62   48  BIG 12
  36  Purdue                  =  86.70    6   6   78.07(  36)    0   2  |    1   3  |   86.63   38 |   86.34   37 |   87.69   28 |   83.51   51  BIG TEN
  37  Tennessee               =  86.68    8   3   78.35(  33)    2   0  |    3   3  |   86.65   37 |   86.83   36 |   86.54   34 |   88.14   21  SEC
  38  Oklahoma State          =  86.66    8   3   74.61(  84)    0   1  |    1   2  |   87.08   33 |   86.34   38 |   85.44   40 |   81.52   59  BIG 12
  39  Cincinnati              =  86.09   10   1   70.83( 212)    0   0  |    1   1  |   86.19   39 |   86.17   39 |   85.50   39 |   85.45   34  BIG 12
  40  Ohio State              =  85.95    6   5   76.89(  51)    1   3  |    1   3  |   85.98   40 |   85.93   40 |   85.89   37 |   83.03   53  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
  41  Saint Mary's            =  85.75    8   4   77.52(  41)    1   1  |    2   2  |   85.91   41 |   85.80   41 |   85.01   43 |   84.29   40  WCC
  42  San Diego State         =  85.65    8   2   73.87( 107)    0   2  |    0   2  |   85.76   42 |   85.69   42 |   85.15   42 |   83.55   49  PAC-12
  43  North Carolina          =  85.38    7   3   74.63(  83)    0   1  |    0   3  |   85.40   43 |   85.35   43 |   85.32   41 |   84.06   45  ACC
  44  NC State                =  85.01    9   2   68.98( 274)    0   0  |    1   1  |   85.02   45 |   85.04   44 |   84.87   44 |   84.74   36  ACC
  45  Saint Louis             =  84.68    7   4   74.37(  92)    0   0  |    0   1  |   85.04   44 |   83.88   49 |   84.61   46 |   82.96   54  A10
  46  Georgia                 =  84.20    8   3   72.18( 161)    0   1  |    1   2  |   84.16   48 |   84.06   46 |   84.64   45 |   84.71   38  SEC
  47  SMU                     =  84.19   10   2   68.45( 292)    0   1  |    1   2  |   84.40   46 |   83.54   52 |   84.49   47 |   85.06   35  ACC
  48  Florida State           =  84.03    8   3   68.91( 276)    0   2  |    0   3  |   84.13   49 |   84.10   45 |   83.45   50 |   80.78   66  ACC
  49  Seton Hall              =  83.96   10   1   71.73( 178)    0   1  |    1   1  |   83.95   51 |   83.94   48 |   84.04   48 |   86.22   30  BIG EAST
  50  Minnesota               =  83.85    7   4   78.05(  37)    0   2  |    2   3  |   84.08   50 |   83.95   47 |   82.65   57 |   81.24   64  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
  51  Missouri                =  83.66    7   4   69.23( 261)    0   2  |    1   3  |   84.17   47 |   83.13   57 |   82.42   60 |   79.80   77  SEC
  52  Virginia Tech           =  83.56    9   3   70.77( 217)    0   1  |    1   3  |   83.59   53 |   83.79   50 |   83.01   53 |   81.74   57  ACC
  53  Creighton               =  83.49    8   3   81.64(  14)    3   1  |    5   2  |   83.74   52 |   83.08   58 |   83.14   52 |   84.08   44  BIG EAST
  54  Kentucky                =  83.41    8   3   73.45( 121)    1   1  |    2   2  |   83.34   55 |   83.26   56 |   83.99   49 |   86.06   31  SEC
  55  Wake Forest             =  83.28    8   3   69.01( 271)    0   1  |    0   2  |   83.28   57 |   83.29   55 |   83.22   51 |   80.42   70  ACC
  56  Xavier                  =  83.25    9   3   69.60( 247)    1   1  |    1   3  |   83.38   54 |   83.49   53 |   82.23   63 |   80.22   73  BIG EAST
  57  New Mexico              =  83.19    7   2   71.88( 173)    1   0  |    2   0  |   83.28   56 |   83.30   54 |   82.61   58 |   83.63   47  MOUNTAIN WEST
  58  Pittsburgh              =  83.03   10   1   75.15(  72)    0   1  |    0   1  |   83.13   58 |   83.57   51 |   81.58   71 |   83.99   46  ACC
  59  VCU                     =  82.75    8   2   70.94( 209)    0   0  |    0   0  |   82.74   60 |   82.73   59 |   82.82   55 |   83.37   52  A10
  60  Providence              =  82.73    8   4   73.12( 129)    0   3  |    0   3  |   82.78   59 |   82.63   60 |   82.74   56 |   80.63   68  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
  61  Wichita State           =  82.57    8   2   74.01( 101)    0   0  |    0   1  |   82.71   61 |   82.52   63 |   82.11   64 |   82.42   55  AMERICAN
  62  Villanova               =  82.54    8   3   74.23(  97)    1   1  |    1   1  |   82.47   64 |   82.53   62 |   82.85   54 |   84.68   39  BIG EAST
  63  Notre Dame              =  82.50   10   3   73.07( 132)    1   2  |    2   3  |   82.62   62 |   82.62   61 |   81.76   68 |   82.14   56  ACC
  64  High Point              =  82.48   11   0   68.49( 291)    0   0  |    1   0  |   82.53   63 |   82.48   64 |   82.27   62 |   84.14   42  BIG SOUTH
  65  Grand Canyon            =  82.32   10   1   70.05( 239)    0   0  |    1   1  |   82.44   65 |   82.28   67 |   81.84   65 |   84.23   41  MOUNTAIN WEST
  66  DePaul                  =  82.22    8   3   70.83( 213)    0   0  |    1   2  |   82.39   66 |   82.32   66 |   81.32   73 |   79.70   80  BIG EAST
  67  Murray State            =  82.14   11   1   67.19( 324)    0   0  |    0   1  |   82.23   68 |   82.33   65 |   81.38   72 |   80.48   69  MVC
  68  George Washington       =  82.06    9   2   64.92( 354)    0   0  |    0   0  |   82.28   67 |   81.77   71 |   81.67   70 |   78.46   86  A10
  69  Nevada                  =  82.04    8   2   72.89( 139)    0   0  |    1   0  |   82.11   69 |   82.09   68 |   81.68   69 |   81.41   60  MOUNTAIN WEST
  70  Wisconsin               =  81.98    6   5   74.52(  88)    0   0  |    0   3  |   81.96   70 |   81.77   70 |   82.47   59 |   81.65   58  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
  71  Boise State             =  81.83    7   3   72.24( 159)    0   1  |    0   1  |   81.77   72 |   82.00   69 |   81.79   67 |   80.31   71  PAC-12
  72  South Florida           =  81.76    8   3   69.52( 252)    0   0  |    1   0  |   81.77   71 |   81.71   72 |   81.80   66 |   81.32   62  AMERICAN
  73  UCF                     =  81.75    7   4   72.68( 147)    0   1  |    1   2  |   81.67   73 |   81.66   73 |   82.27   61 |   80.30   72  BIG 12
  74  Syracuse                =  81.31    8   2   66.07( 338)    0   1  |    0   2  |   81.51   74 |   80.85   75 |   81.30   74 |   80.74   67  ACC
  75  Arizona State           =  80.98    8   3   69.85( 242)    0   0  |    0   1  |   80.98   76 |   81.05   74 |   80.86   76 |   80.20   74  BIG 12
  76  Wyoming                 =  80.92    8   3   70.82( 214)    0   0  |    0   1  |   81.13   75 |   80.78   78 |   80.26   79 |   78.23   88  MOUNTAIN WEST
  77  California              =  80.78    8   3   71.41( 192)    0   2  |    1   3  |   80.84   78 |   80.79   77 |   80.49   78 |   81.34   61  ACC
  78  Santa Clara             =  80.69    8   5   74.66(  81)    0   0  |    0   0  |   80.68   80 |   80.69   80 |   80.72   77 |   81.16   65  WCC
  79  Mississippi State       =  80.67    7   4   73.76( 112)    0   0  |    0   1  |   80.87   77 |   80.80   76 |   79.56   84 |   77.45   94  SEC
  80  Oregon                  =  80.63    5   5   77.20(  43)    0   3  |    0   4  |   80.79   79 |   80.75   79 |   79.74   81 |   77.25   97  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
  81  Rutgers                 =  80.44    6   4   74.49(  89)    1   1  |    1   3  |   80.57   81 |   80.61   81 |   79.59   83 |   77.37   95  BIG TEN
  82  Oregon State            =  80.16   12   0   66.77( 333)    0   0  |    0   0  |   80.40   82 |   80.32   82 |   78.88   88 |   80.04   76  PAC-12
  83  Oklahoma                =  80.08    7   4   69.19( 264)    0   0  |    2   0  |   79.88   84 |   80.05   83 |   81.04   75 |   79.74   79  SEC
  84  Stanford                =  79.97    8   4   71.35( 194)    0   1  |    0   2  |   79.95   83 |   79.88   84 |   80.26   80 |   79.39   82  ACC
  85  Colorado                =  79.67    5   5   73.79( 111)    0   0  |    0   1  |   79.71   85 |   79.69   87 |   79.44   85 |   76.84  102  BIG 12
  86  Butler                  =  79.54    6   5   72.17( 162)    0   1  |    0   2  |   79.58   87 |   79.81   85 |   78.84   90 |   77.32   96  BIG EAST
  87  Tulsa                   =  79.34    6   3   69.15( 266)    0   0  |    0   0  |   79.30   88 |   79.30   89 |   79.61   82 |   78.63   85  AMERICAN
  88  Memphis                 =  79.34    7   4   80.25(  17)    1   1  |    2   2  |   79.62   86 |   79.34   88 |   78.12   95 |   79.78   78  AMERICAN
  89  South Carolina          =  79.07    9   1   67.06( 327)    0   0  |    1   1  |   79.16   89 |   79.11   90 |   78.63   91 |   81.29   63  SEC
  90  Georgetown              =  79.05    8   3   67.50( 318)    0   2  |    0   3  |   79.08   90 |   79.08   91 |   78.87   89 |   79.62   81  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
  91  Washington              =  78.86    6   5   73.31( 124)    0   2  |    0   3  |   78.81   93 |   78.77   93 |   79.20   86 |   79.34   84  BIG TEN
  92  Seattle U               =  78.68    7   3   68.20( 300)    0   0  |    0   0  |   78.27   96 |   79.71   86 |   78.49   92 |   75.23  116  WCC
  93  Texas State             =  78.67   12   1   68.03( 304)    0   1  |    0   1  |   78.88   91 |   78.81   92 |   77.52  100 |   77.74   93  PAC-12
  94  Maryland                =  78.56    5   6   77.62(  40)    0   2  |    1   4  |   78.82   92 |   78.28   96 |   78.01   97 |   75.40  114  BIG TEN
  95  Davidson                =  78.52   10   2   68.27( 299)    0   0  |    0   0  |   78.62   94 |   78.46   94 |   78.24   94 |   77.76   92  A10
  96  Clemson                 =  78.40    5   6   72.15( 163)    0   1  |    0   3  |   78.30   95 |   78.29   95 |   79.04   87 |   77.79   91  ACC
  97  George Mason            =  78.14    9   2   63.16( 365)    0   0  |    0   0  |   78.18   98 |   78.18   98 |   77.90   98 |   77.00  100  A10
  98  Wright State            =  78.02    6   3   71.94( 169)    0   0  |    0   0  |   78.23   97 |   78.26   97 |   76.71  104 |   75.08  118  HORIZON
  99  Illinois State          =  77.98    5   5   71.98( 167)    0   0  |    0   2  |   77.92   99 |   78.04   99 |   78.10   96 |   75.13  117  MVC
 100  McNeese                 =  77.94    7   2   70.72( 218)    0   0  |    0   0  |   77.86  100 |   77.91  100 |   78.30   93 |   80.09   75  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 101  UC Santa Barbara        =  77.49    7   1   67.83( 310)    0   0  |    0   0  |   77.66  101 |   77.61  101 |   76.56  105 |   76.05  108  BIG WEST
 102  Akron                   =  77.44    4   3   69.20( 263)    0   0  |    0   0  |   77.38  103 |   77.35  103 |   77.88   99 |   76.27  107  MAC
 103  Boston College          =  77.29    9   3   68.30( 297)    0   0  |    0   2  |   77.38  102 |   77.35  102 |   76.77  103 |   76.51  104  ACC
 104  Colorado State          =  76.84    8   4   73.09( 131)    0   1  |    0   1  |   76.75  105 |   77.02  104 |   76.88  102 |   78.41   87  PAC-12
 105  Dayton                  =  76.61    5   6   71.16( 204)    0   0  |    0   2  |   76.46  106 |   76.64  105 |   77.21  101 |   74.60  123  A10
 106  Sam Houston             =  76.61    3   6   82.24(  12)    0   2  |    0   2  |   76.76  104 |   76.52  106 |   76.14  107 |   74.52  127  CUSA
 107  UNLV                    =  76.28    6   5   75.99(  63)    0   2  |    0   3  |   76.30  108 |   76.29  108 |   76.21  106 |   76.49  105  MOUNTAIN WEST
 108  St. Bonaventure         =  76.27    8   3   69.26( 260)    0   0  |    0   0  |   76.37  107 |   76.33  107 |   75.76  111 |   75.60  110  A10
 109  UC Irvine               =  76.06    5   3   71.44( 190)    0   0  |    0   0  |   76.04  110 |   76.13  109 |   76.05  108 |   75.37  115  BIG WEST
 110  Western Kentucky        =  75.95    5   4   75.29(  71)    0   1  |    0   1  |   76.09  109 |   76.00  110 |   75.29  117 |   74.44  128  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 111  Kansas State            =  75.67    5   6   76.82(  53)    0   3  |    0   4  |   75.72  111 |   75.46  114 |   75.85  109 |   76.28  106  BIG 12
 112  Miami (OH)              =  75.61    6   2   70.10( 236)    0   0  |    0   0  |   75.66  112 |   75.62  111 |   75.38  116 |   78.12   89  MAC
 113  UNC Wilmington          =  75.49    9   1   69.01( 272)    0   0  |    0   0  |   75.47  113 |   75.51  112 |   75.51  114 |   77.86   90  CAA
 114  Northwestern            =  75.31    5   6   74.28(  94)    0   2  |    0   2  |   75.14  115 |   75.46  113 |   75.78  110 |   76.59  103  BIG TEN
 115  Stephen F. Austin       =  75.29    6   3   70.77( 216)    0   0  |    0   1  |   75.26  114 |   75.22  115 |   75.53  113 |   76.87  101  SOUTHLAND
 116  Pacific                 =  75.11    6   4   70.23( 234)    0   0  |    0   0  |   75.04  116 |   75.09  116 |   75.42  115 |   74.92  122  WCC
 117  Saint Joseph's          =  74.89    7   2   68.73( 287)    0   0  |    0   0  |   74.88  118 |   74.86  118 |   75.04  118 |   77.10   98  A10
 118  Rhode Island            =  74.87    8   2   64.99( 353)    0   0  |    0   0  |   74.99  117 |   74.90  117 |   74.29  122 |   74.98  119  A10
 119  Belmont                 =  74.81    6   4   71.31( 199)    0   0  |    0   0  |   74.69  119 |   74.69  119 |   75.54  112 |   77.02   99  MVC
 120  Charlotte               =  74.46    8   2   69.57( 250)    0   0  |    0   1  |   74.56  120 |   74.56  120 |   73.88  127 |   75.82  109  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 121  Washington State        =  74.41    4   8   76.23(  59)    0   1  |    0   1  |   74.41  121 |   74.40  122 |   74.40  121 |   71.75  161  PAC-12
 122  Montana State           =  74.34    3   6   79.35(  25)    0   2  |    0   3  |   74.39  122 |   74.55  121 |   73.73  129 |   72.59  151  BIG SKY
 123  Penn State              =  74.18    7   4   68.83( 278)    0   2  |    0   2  |   74.35  123 |   74.31  123 |   73.22  139 |   75.40  113  BIG TEN
 124  Towson                  =  74.18    6   4   69.64( 245)    0   0  |    0   0  |   74.16  125 |   73.98  126 |   74.67  119 |   72.90  150  CAA
 125  San Diego               =  74.13    8   3   70.38( 231)    0   0  |    0   1  |   74.25  124 |   74.15  125 |   73.56  133 |   74.21  134  WCC
 126  Utah Valley             =  74.06    5   4   71.55( 183)    0   0  |    0   0  |   74.01  127 |   74.16  124 |   74.06  125 |   75.59  111  BIG WEST
 127  Richmond                =  73.97    7   4   70.65( 220)    0   0  |    0   0  |   74.08  126 |   73.91  127 |   73.58  132 |   74.03  136  A10
 128  Florida Atlantic        =  73.87    5   4   72.28( 156)    0   0  |    0   0  |   73.82  128 |   73.82  128 |   74.16  123 |   74.57  124  AMERICAN
 129  Southern Illinois       =  73.79    5   5   68.67( 289)    0   0  |    0   0  |   73.74  130 |   73.72  130 |   74.15  124 |   71.37  164  MVC
 130  App State               =  73.70    6   4   74.21(  99)    0   1  |    0   1  |   73.76  129 |   73.76  129 |   73.31  135 |   73.80  140  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 131  Liberty                 =  73.69    4   4   73.47( 119)    0   0  |    0   0  |   73.67  131 |   73.64  132 |   73.92  126 |   73.87  138  CUSA
 132  Hawai'i                 =  73.63    5   3   69.21( 262)    0   0  |    0   0  |   73.47  134 |   73.56  134 |   74.42  120 |   74.54  126  MOUNTAIN WEST
 133  North Texas             =  73.55    6   4   71.19( 203)    0   0  |    0   0  |   73.56  132 |   73.60  133 |   73.40  134 |   74.34  130  AMERICAN
 134  Siena                   =  73.52    9   3   69.41( 256)    0   1  |    0   2  |   73.40  135 |   73.66  131 |   73.79  128 |   74.96  120  METRO
 135  St. Thomas              =  73.44    6   7   69.14( 267)    0   0  |    0   1  |   73.49  133 |   73.21  138 |   73.65  130 |   70.77  178  SUMMIT
 136  UIC                     =  73.28    6   3   66.81( 332)    0   0  |    0   1  |   73.23  138 |   73.20  139 |   73.65  131 |   74.96  121  MVC
 137  Furman                  =  73.21    8   2   67.61( 315)    0   0  |    0   0  |   73.27  136 |   73.27  135 |   72.81  144 |   74.06  135  SOCON
 138  Central Arkansas        =  73.19    4   4   82.63(  11)    0   1  |    0   4  |   73.25  137 |   73.23  137 |   72.86  143 |   74.56  125  UAC
 139  Portland State          =  73.14    5   4   75.30(  70)    0   0  |    0   1  |   73.05  140 |   73.26  136 |   73.29  137 |   74.31  132  BIG SKY
 140  Valparaiso              =  73.01    5   4   70.56( 223)    0   0  |    1   0  |   73.04  141 |   72.97  140 |   72.99  142 |   73.08  149  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 141  Kennesaw State          =  73.00    6   3   67.22( 323)    0   1  |    0   1  |   73.03  142 |   72.78  143 |   73.29  138 |   73.26  145  CUSA
 142  Duquesne                =  72.97    7   3   64.73( 359)    0   0  |    0   0  |   72.91  143 |   72.92  141 |   73.31  136 |   73.68  141  A10
 143  Cal State Fullerton     =  72.88    5   4   74.52(  87)    0   2  |    0   3  |   73.07  139 |   72.54  147 |   72.65  145 |   73.12  148  BIG WEST
 144  Marshall                =  72.71    5   5   69.39( 257)    0   0  |    0   2  |   72.83  145 |   72.81  142 |   72.04  154 |   70.23  193  SUN BELT
 145  Utah                    =  72.62    5   5   69.60( 248)    0   0  |    0   1  |   72.53  148 |   72.58  146 |   73.04  140 |   73.25  146  BIG 12
 146  Fordham                 =  72.60    9   2   65.54( 346)    0   1  |    0   1  |   72.63  147 |   72.66  145 |   72.40  151 |   75.54  112  A10
 147  Tennessee Tech          =  72.59    7   3   73.04( 133)    0   1  |    0   2  |   72.85  144 |   72.68  144 |   71.33  167 |   70.87  176  SOCON
 148  San Francisco           =  72.58    7   4   68.36( 295)    0   0  |    0   0  |   72.49  149 |   72.53  148 |   73.02  141 |   74.22  133  WCC
 149  James Madison           =  72.53    6   4   70.02( 240)    0   0  |    0   0  |   72.69  146 |   72.45  149 |   71.96  155 |   71.50  162  SUN BELT
 150  Rice                    =  72.40    7   3   71.33( 197)    0   0  |    0   0  |   72.43  150 |   72.37  152 |   72.31  152 |   73.39  143  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 151  Arkansas State          =  72.32    8   3   67.25( 321)    0   1  |    0   1  |   72.24  151 |   72.42  150 |   72.51  149 |   74.31  131  SUN BELT
 152  Kent State              =  72.08    6   3   70.80( 215)    0   0  |    0   0  |   71.83  157 |   72.41  151 |   72.56  146 |   73.94  137  MAC
 153  Pennsylvania            =  72.04    6   4   69.55( 251)    0   1  |    0   1  |   71.99  152 |   72.01  153 |   72.31  153 |   73.21  147  IVY
 154  Yale                    =  72.02    5   6   73.81( 110)    0   0  |    0   1  |   71.92  154 |   71.96  154 |   72.56  147 |   74.42  129  IVY
 155  UT Rio Grande Valley    =  71.96    4   4   72.51( 150)    0   0  |    0   0  |   71.87  156 |   71.87  157 |   72.48  150 |   73.39  144  SOUTHLAND
 156  UT Martin               =  71.83    5   5   71.47( 189)    0   0  |    0   0  |   71.96  153 |   71.88  156 |   71.15  169 |   69.91  202  OVC
 157  Old Dominion            =  71.78    7   3   69.64( 246)    0   1  |    0   1  |   71.90  155 |   71.93  155 |   70.99  171 |   72.19  157  SUN BELT
 158  Toledo                  =  71.49    5   6   72.88( 140)    0   1  |    0   1  |   71.46  159 |   71.56  159 |   71.52  162 |   72.44  153  MAC
 159  William & Mary          =  71.49    4   5   74.35(  93)    0   1  |    0   2  |   71.45  160 |   71.63  158 |   71.39  165 |   72.41  154  CAA
 160  Tennessee State         =  71.46    3   4   76.71(  55)    0   0  |    0   2  |   71.42  161 |   71.40  162 |   71.75  159 |   70.50  187  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 161  South Dakota State      =  71.45    6   4   68.83( 279)    0   0  |    0   0  |   71.49  158 |   71.50  160 |   71.21  168 |   71.34  165  SUMMIT
 162  Fresno State            =  71.43    7   4   67.62( 314)    0   0  |    0   0  |   71.35  163 |   71.36  164 |   71.95  156 |   73.87  139  PAC-12
 163  Northern Iowa           =  71.42    3   7   75.11(  73)    0   2  |    0   2  |   71.18  169 |   71.39  163 |   72.54  148 |   73.54  142  MVC
 164  UAB                     =  71.34    5   6   70.41( 230)    0   0  |    0   0  |   71.29  165 |   71.25  166 |   71.77  158 |   72.21  156  AMERICAN
 165  Cornell                 =  71.32    5   4   67.52( 317)    0   0  |    0   0  |   71.28  166 |   71.15  169 |   71.79  157 |   71.18  172  IVY
 166  Georgia Tech            =  71.29    7   5   65.82( 342)    0   1  |    0   2  |   71.26  167 |   71.29  165 |   71.43  164 |   71.84  160  ACC
 167  Loyola Marymount        =  71.21    5   7   70.06( 238)    0   0  |    0   0  |   71.19  168 |   71.16  168 |   71.35  166 |   70.38  189  WCC
 168  Loyola Chicago          =  71.17    6   4   69.67( 244)    0   0  |    0   0  |   71.35  162 |   71.19  167 |   70.35  183 |   70.40  188  A10
 169  Columbia                =  71.13    7   4   65.84( 341)    0   1  |    0   1  |   71.34  164 |   70.76  176 |   70.94  173 |   71.27  170  IVY
 170  Hofstra                 =  71.09    3   8   74.22(  98)    0   0  |    0   2  |   70.79  174 |   71.47  161 |   71.69  161 |   70.65  182  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 171  Idaho                   =  71.08    2   7   73.22( 127)    0   0  |    0   0  |   70.96  171 |   71.01  172 |   71.74  160 |   68.65  222  BIG SKY
 172  Charleston              =  71.05    4   5   71.92( 170)    0   0  |    0   0  |   71.07  170 |   71.09  170 |   70.87  177 |   71.10  173  CAA
 173  Temple                  =  70.91    4   6   71.68( 179)    0   0  |    0   0  |   70.75  175 |   70.95  173 |   71.50  163 |   71.20  171  AMERICAN
 174  Bowling Green           =  70.85    5   4   67.14( 325)    0   0  |    0   1  |   70.71  178 |   71.04  171 |   71.08  170 |   71.41  163  MAC
 175  Texas A&M-Corpus Christ =  70.81    3   6   77.04(  48)    0   0  |    0   1  |   70.79  173 |   70.80  174 |   70.93  174 |   70.77  179  SOUTHLAND
 176  Louisiana Tech          =  70.77    6   4   70.20( 235)    0   0  |    0   1  |   70.72  177 |   70.80  175 |   70.93  176 |   72.38  155  SUN BELT
 177  Stony Brook             =  70.69    6   2   65.69( 343)    0   0  |    0   0  |   70.67  179 |   70.69  177 |   70.80  178 |   71.06  174  CAA
 178  San José State          =  70.69    7   4   66.97( 330)    0   0  |    0   0  |   70.73  176 |   70.61  179 |   70.67  180 |   71.32  167  MOUNTAIN WEST
 179  Drake                   =  70.66    5   5   67.96( 308)    0   1  |    0   1  |   70.60  180 |   70.67  178 |   70.93  175 |   69.89  204  MVC
 180  Lamar                   =  70.62    4   5   67.78( 311)    0   0  |    0   0  |   70.89  172 |   70.31  185 |   70.02  188 |   67.84  235  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 181  Middle Tennessee        =  70.48    5   4   71.04( 207)    0   1  |    0   1  |   70.41  184 |   70.39  184 |   70.95  172 |   72.48  152  CUSA
 182  UT Arlington            =  70.42    4   5   73.99( 103)    0   0  |    0   1  |   70.41  185 |   70.44  183 |   70.42  182 |   72.16  158  UAC
 183  Ohio                    =  70.39    5   3   69.50( 253)    0   0  |    0   1  |   70.46  182 |   70.45  182 |   70.03  187 |   70.69  181  MAC
 184  Western Michigan        =  70.39    6   3   68.72( 288)    0   0  |    0   0  |   70.50  181 |   70.60  180 |   69.56  194 |   69.91  203  MAC
 185  Princeton               =  70.39    6   5   71.82( 176)    0   0  |    0   0  |   70.43  183 |   70.47  181 |   70.09  186 |   70.34  191  IVY
 186  Cal State Northridge    =  70.38    4   5   71.43( 191)    0   0  |    0   0  |   70.36  186 |   70.30  186 |   70.63  181 |   70.56  186  BIG WEST
 187  New Mexico State        =  70.12    1   8   77.19(  44)    0   1  |    0   3  |   70.03  190 |   70.00  190 |   70.70  179 |   66.76  253  CUSA
 188  Campbell                =  70.09    5   6   72.43( 152)    0   0  |    0   1  |   70.03  189 |   70.09  188 |   70.34  184 |   70.72  180  CAA
 189  Delaware                =  70.04    5   4   72.02( 166)    0   1  |    0   1  |   70.10  188 |   70.04  189 |   69.79  191 |   69.52  210  CUSA
 190  UTEP                    =  70.04    6   3   66.84( 331)    0   0  |    0   0  |   70.11  187 |   70.15  187 |   69.54  195 |   69.54  209  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 191  Massachusetts           =  69.92    5   5   69.35( 258)    0   0  |    0   0  |   69.96  191 |   69.97  191 |   69.63  193 |   69.77  206  MAC
 192  East Tennessee State    =  69.86    5   5   68.76( 283)    0   0  |    0   1  |   69.86  192 |   69.86  192 |   69.87  190 |   70.62  183  SOCON
 193  Buffalo                 =  69.84    3   5   72.69( 146)    0   0  |    0   0  |   69.76  193 |   69.80  193 |   70.27  185 |   69.09  218  MAC
 194  American University     =  69.61    6   6   72.85( 141)    0   0  |    0   1  |   69.69  194 |   69.48  195 |   69.51  196 |   69.39  212  PATRIOT
 195  Boston University       =  69.49    7   4   69.09( 269)    0   0  |    0   0  |   69.52  196 |   69.50  194 |   69.34  201 |   70.30  192  PATRIOT
 196  Pepperdine              =  69.46    6   4   67.55( 316)    0   0  |    0   0  |   69.55  195 |   69.46  196 |   69.06  205 |   68.41  227  WCC
 197  Mercer                  =  69.29    4   6   75.96(  64)    0   1  |    0   1  |   69.27  200 |   69.28  198 |   69.40  197 |   70.81  177  SOCON
 198  Eastern Michigan        =  69.27    6   4   68.75( 284)    0   0  |    0   0  |   69.35  197 |   69.11  201 |   69.22  203 |   70.13  197  MAC
 199  Florida International   =  69.27    5   4   68.60( 290)    0   0  |    0   0  |   69.25  201 |   69.27  199 |   69.35  200 |   70.59  185  CUSA
 200  UC Davis                =  69.15    6   4   64.85( 355)    0   0  |    0   0  |   68.98  202 |   69.08  202 |   70.01  189 |   69.93  201  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 201  Colgate                 =  69.06    4   6   74.92(  76)    0   1  |    0   1  |   69.30  198 |   68.53  211 |   69.01  207 |   69.23  216  PATRIOT
 202  Northern Illinois       =  69.06    7   4   72.26( 158)    0   0  |    0   1  |   69.29  199 |   69.05  203 |   68.09  225 |   69.11  217  HORIZON
 203  Queens University       =  69.05    6   7   76.90(  50)    0   2  |    0   5  |   68.84  205 |   69.36  197 |   69.38  198 |   72.03  159  ATLANTIC SUN
 204  UC San Diego            =  69.00    3   5   71.54( 184)    0   1  |    0   1  |   68.85  204 |   68.97  204 |   69.71  192 |   71.33  166  BIG WEST
 205  Eastern Washington      =  68.91    2   8   79.03(  27)    0   0  |    0   0  |   68.71  207 |   69.16  200 |   69.33  202 |   70.13  196  BIG SKY
 206  Samford                 =  68.90    4   4   72.49( 151)    0   0  |    0   0  |   68.90  203 |   68.90  205 |   68.92  208 |   70.38  190  SOCON
 207  Green Bay               =  68.83    4   6   73.11( 130)    0   0  |    0   2  |   68.79  206 |   68.90  206 |   68.88  210 |   68.73  221  HORIZON
 208  Denver                  =  68.63    3   9   73.67( 115)    0   1  |    0   1  |   68.69  208 |   68.57  210 |   68.47  217 |   65.86  273  WCC
 209  Troy                    =  68.57    4   6   71.21( 202)    0   0  |    0   2  |   68.49  212 |   68.48  212 |   69.06  204 |   70.08  199  SUN BELT
 210  South Alabama           =  68.56    6   5   68.80( 281)    0   0  |    0   1  |   68.45  214 |   68.74  207 |   68.72  213 |   70.59  184  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 211  Tulane                  =  68.56    5   6   67.14( 326)    0   0  |    0   0  |   68.52  211 |   68.47  214 |   68.89  209 |   67.18  246  AMERICAN
 212  Elon                    =  68.56    4   6   74.00( 102)    0   0  |    0   1  |   68.67  209 |   68.59  208 |   68.02  227 |   68.56  223  CAA
 213  Austin Peay             =  68.49    1   6   74.63(  82)    0   0  |    0   0  |   68.49  213 |   68.42  216 |   68.58  216 |   67.87  232  UAC
 214  Florida Gulf Coast      =  68.48    3   7   72.90( 138)    0   0  |    0   1  |   68.53  210 |   68.58  209 |   68.08  226 |   66.12  269  ATLANTIC SUN
 215  Merrimack               =  68.41    4   8   70.50( 225)    0   2  |    0   2  |   68.34  215 |   68.38  217 |   68.79  212 |   67.20  245  METRO
 216  Youngstown State        =  68.41    5   5   73.41( 122)    0   0  |    0   2  |   68.33  216 |   68.43  215 |   68.71  214 |   71.31  168  HORIZON
 217  Utah Tech               =  68.37    3   6   76.77(  54)    0   1  |    0   1  |   68.24  218 |   68.34  218 |   69.03  206 |   69.57  207  BIG SKY
 218  Cal Poly                =  68.25    2   6   77.19(  45)    0   1  |    0   1  |   68.24  217 |   68.28  219 |   68.24  221 |   68.22  229  BIG WEST
 219  Portland                =  68.15    4   6   71.91( 171)    0   0  |    0   0  |   68.13  219 |   68.16  221 |   68.23  222 |   69.87  205  WCC
 220  Tarleton State          =  68.14    4   4   71.91( 172)    0   0  |    0   1  |   68.04  221 |   68.22  220 |   68.44  218 |   70.14  195  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 221  Harvard                 =  68.12    1   8   72.38( 153)    0   1  |    0   1  |   68.05  220 |   67.99  223 |   68.66  215 |   66.16  267  IVY
 222  Montana                 =  68.10    3   6   77.16(  47)    0   1  |    0   1  |   67.89  226 |   68.47  213 |   68.33  220 |   70.11  198  BIG SKY
 223  Drexel                  =  67.96    5   5   68.87( 277)    0   1  |    0   1  |   67.92  225 |   67.93  225 |   68.19  224 |   69.54  208  CAA
 224  Northeastern            =  67.95    5   7   73.60( 116)    0   1  |    0   1  |   67.95  223 |   67.99  222 |   67.92  228 |   67.88  231  CAA
 225  Western Carolina        =  67.92    2   6   78.78(  30)    0   1  |    0   2  |   67.95  222 |   67.97  224 |   67.72  229 |   67.52  240  SOCON
 226  Bethune-Cookman         =  67.83    0   9   84.08(   7)    0   2  |    0   3  |   67.94  224 |   67.88  227 |   67.26  236 |   63.65  302  SWAC
 227  Radford                 =  67.78    3   7   74.81(  79)    0   0  |    0   1  |   67.84  227 |   67.86  228 |   67.37  234 |   67.01  248  BIG SOUTH
 228  Howard                  =  67.58    5   6   68.82( 280)    0   0  |    0   0  |   67.52  229 |   67.91  226 |   67.20  237 |   69.31  214  MEAC
 229  Bradley                 =  67.50    2   7   69.76( 243)    0   0  |    0   0  |   67.37  232 |   67.35  233 |   68.34  219 |   68.44  226  MVC
 230  California Baptist      =  67.46    5   6   69.18( 265)    0   0  |    0   0  |   66.92  243 |   67.69  229 |   69.37  199 |   71.30  169  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 231  Long Beach State        =  67.43    4   7   75.31(  69)    0   1  |    0   1  |   67.41  231 |   67.43  231 |   67.54  232 |   69.36  213  BIG WEST
 232  Northern Colorado       =  67.42    3   6   73.82( 109)    0   1  |    0   1  |   67.14  236 |   67.30  235 |   68.84  211 |   70.89  175  BIG SKY
 233  Evansville              =  67.42    5   4   69.57( 249)    0   0  |    0   0  |   67.48  230 |   67.35  234 |   67.28  235 |   67.87  233  MVC
 234  Chattanooga             =  67.39    4   4   68.18( 301)    0   0  |    0   1  |   67.54  228 |   67.58  230 |   66.43  259 |   65.94  272  SOCON
 235  Jacksonville State      =  67.37    5   6   69.45( 255)    0   1  |    0   1  |   67.31  234 |   67.37  232 |   67.61  231 |   69.30  215  CUSA
 236  North Dakota State      =  67.29    2  11   75.32(  68)    0   0  |    0   1  |   67.13  238 |   67.17  238 |   68.21  223 |   67.32  242  SUMMIT
 237  Houston Christian       =  67.28    5   3   65.02( 352)    0   0  |    0   0  |   67.34  233 |   67.29  236 |   67.00  240 |   66.82  251  SOUTHLAND
 238  Indiana State           =  67.18    3   6   67.98( 306)    0   0  |    0   0  |   67.10  239 |   67.09  240 |   67.71  230 |   66.37  263  MVC
 239  La Salle                =  67.12    6   5   68.98( 273)    0   1  |    0   1  |   67.05  240 |   67.07  241 |   67.50  233 |   70.20  194  A10
 240  Oral Roberts            =  67.10    4   4   75.01(  74)    0   0  |    0   2  |   67.14  237 |   67.12  239 |   66.87  245 |   68.37  228  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 241  UMass Lowell            =  67.06    6   6   70.24( 233)    0   0  |    0   1  |   67.18  235 |   67.19  237 |   66.30  261 |   66.50  256  AM. EAST
 242  Monmouth                =  66.96    1  10   76.87(  52)    0   1  |    0   3  |   66.97  242 |   66.91  244 |   67.01  239 |   66.16  268  CAA
 243  Northern Arizona        =  66.94    2   6   78.13(  35)    0   1  |    0   1  |   67.05  241 |   66.97  243 |   66.43  257 |   65.01  282  BIG SKY
 244  UC Riverside            =  66.74    2   6   73.83( 108)    0   0  |    0   0  |   66.75  244 |   66.80  245 |   66.58  250 |   66.29  265  BIG WEST
 245  Lipscomb                =  66.74    3   8   74.59(  85)    0   1  |    0   4  |   66.72  245 |   66.67  247 |   66.96  243 |   67.33  241  ATLANTIC SUN
 246  Northwestern State      =  66.72    3   6   77.01(  49)    0   0  |    0   1  |   66.66  247 |   66.64  248 |   67.11  238 |   66.97  249  SOUTHLAND
 247  Charleston Southern     =  66.71    4   6   69.12( 268)    0   0  |    0   0  |   66.67  246 |   66.68  246 |   66.92  244 |   66.82  252  BIG SOUTH
 248  Idaho State             =  66.58    2   7   76.22(  60)    0   1  |    0   1  |   66.41  250 |   66.98  242 |   66.55  252 |   66.46  259  BIG SKY
 249  Southern Miss           =  66.55    4   7   71.57( 182)    0   1  |    0   1  |   66.53  249 |   66.52  251 |   66.74  249 |   67.85  234  SUN BELT
 250  Georgia State           =  66.53    4   7   67.02( 329)    0   0  |    0   0  |   66.61  248 |   66.62  249 |   66.03  264 |   63.11  309  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 251  Abilene Christian       =  66.45    3   5   71.83( 175)    0   0  |    0   0  |   66.39  251 |   66.38  254 |   66.85  246 |   67.57  239  UAC
 252  Georgia Southern        =  66.43    4   8   69.46( 254)    0   0  |    0   0  |   66.35  254 |   66.43  252 |   66.79  247 |   66.46  260  SUN BELT
 253  Bellarmine              =  66.39    5   6   74.25(  95)    0   1  |    0   2  |   66.37  252 |   66.41  253 |   66.45  256 |   68.81  220  ATLANTIC SUN
 254  Milwaukee               =  66.36    1  10   79.64(  22)    0   1  |    0   3  |   66.36  253 |   66.57  250 |   65.96  265 |   64.37  294  HORIZON
 255  UNC Asheville           =  66.22    3   7   71.86( 174)    0   0  |    0   1  |   66.10  255 |   66.08  257 |   66.96  242 |   66.39  261  BIG SOUTH
 256  Oakland                 =  66.16    1  11   84.45(   6)    0   3  |    0   5  |   65.94  261 |   66.20  255 |   66.98  241 |   68.09  230  HORIZON
 257  Dartmouth               =  66.10    3   5   67.47( 319)    0   0  |    0   0  |   66.03  256 |   66.06  260 |   66.43  258 |   64.97  283  IVY
 258  North Dakota            =  66.08    5   6   70.45( 227)    0   0  |    0   1  |   65.99  259 |   66.08  258 |   66.46  255 |   67.81  237  SUMMIT
 259  Iona                    =  66.07    6   6   65.48( 348)    0   1  |    0   1  |   65.99  258 |   66.00  261 |   66.52  253 |   66.75  254  METRO
 260  Vermont                 =  66.05    3  10   70.35( 232)    0   1  |    0   1  |   66.03  257 |   66.09  256 |   66.09  262 |   64.00  298  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 261  Presbyterian            =  66.05    3   7   73.27( 126)    0   0  |    0   2  |   65.98  260 |   65.97  262 |   66.48  254 |   66.01  270  BIG SOUTH
 262  North Carolina A&T      =  65.75    4   4   64.81( 356)    0   0  |    0   0  |   65.84  262 |   65.56  268 |   65.71  272 |   65.05  281  CAA
 263  Cal State Bakersfield   =  65.63    4   4   68.45( 293)    0   0  |    0   0  |   65.76  263 |   65.75  264 |   64.83  281 |   64.25  297  BIG WEST
 264  Robert Morris           =  65.58    2   9   73.68( 114)    0   0  |    0   1  |   65.39  267 |   65.39  270 |   66.78  248 |   67.06  247  HORIZON
 265  Wofford                 =  65.58    3   7   71.49( 188)    0   0  |    0   2  |   65.47  266 |   65.56  267 |   66.08  263 |   66.39  262  SOCON
 266  East Carolina           =  65.57    4   7   66.68( 334)    0   0  |    0   0  |   65.62  264 |   65.62  266 |   65.28  279 |   64.82  285  AMERICAN
 267  Missouri State          =  65.51    2   5   69.34( 259)    0   0  |    0   0  |   65.29  268 |   65.82  263 |   65.88  269 |   67.57  238  CUSA
 268  Longwood                =  65.51    5   5   68.17( 302)    0   0  |    0   0  |   65.50  265 |   65.52  269 |   65.50  274 |   67.24  244  BIG SOUTH
 269  Northern Kentucky       =  65.41    5   5   68.15( 303)    0   1  |    0   2  |   64.90  275 |   66.07  259 |   66.37  260 |   70.00  200  HORIZON
 270  Omaha                   =  65.40    3   6   75.49(  66)    0   3  |    0   3  |   65.18  269 |   65.66  265 |   65.84  270 |   67.26  243  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 271  Weber State             =  65.36    3   7   73.57( 117)    0   1  |    0   1  |   65.12  272 |   65.27  272 |   66.56  251 |   68.51  224  BIG SKY
 272  Quinnipiac              =  65.25    3   7   67.97( 307)    0   1  |    0   1  |   65.12  271 |   65.22  273 |   65.88  268 |   65.28  277  METRO
 273  Marist                  =  65.24    3   6   65.52( 347)    0   0  |    0   0  |   65.14  270 |   65.08  274 |   65.94  266 |   65.54  274  METRO
 274  Fairfield               =  65.14    7   4   64.67( 360)    0   0  |    0   0  |   64.90  276 |   65.31  271 |   65.88  267 |   68.84  219  METRO
 275  South Dakota            =  64.98    4   8   68.03( 305)    0   1  |    0   1  |   64.89  277 |   65.04  275 |   65.29  278 |   64.61  289  SUMMIT
 276  SIU Edwardsville        =  64.95    3   6   70.07( 237)    0   1  |    0   1  |   64.93  274 |   64.76  279 |   65.37  276 |   65.36  275  OVC
 277  Lindenwood              =  64.91    2   7   72.27( 157)    0   1  |    0   2  |   64.93  273 |   64.52  282 |   65.55  273 |   64.50  291  OVC
 278  Winthrop                =  64.89    1  10   71.61( 180)    0   2  |    0   2  |   64.74  279 |   64.76  278 |   65.77  271 |   64.26  296  BIG SOUTH
 279  Central Michigan        =  64.73    3   7   73.51( 118)    0   0  |    0   0  |   64.78  278 |   64.89  276 |   64.22  292 |   66.47  258  MAC
 280  IU Indianapolis         =  64.71    5   6   68.74( 286)    0   0  |    0   0  |   64.72  280 |   64.75  280 |   64.61  284 |   65.25  278  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 281  Coastal Carolina        =  64.65    4   6   70.46( 226)    0   1  |    0   2  |   64.43  283 |   64.79  277 |   65.34  277 |   66.91  250  SUN BELT
 282  Grambling               =  64.55    4   5   71.75( 177)    0   1  |    0   1  |   64.56  281 |   64.57  281 |   64.45  287 |   66.30  264  SWAC
 283  LSU New Orleans         =  64.53    1   8   72.71( 145)    0   2  |    0   3  |   64.38  286 |   64.39  284 |   65.48  275 |   64.72  286  SOUTHLAND
 284  Sacramento State        =  64.48    0   7   74.90(  77)    0   0  |    0   0  |   64.48  282 |   64.46  283 |   64.53  285 |   62.86  312  BIG WEST
 285  Ball State              =  64.43    2   6   72.24( 160)    0   0  |    0   2  |   64.42  284 |   64.35  285 |   64.63  283 |   63.97  299  MAC
 286  Long Island University  =  64.41    2  10   74.87(  78)    0   0  |    0   1  |   64.36  287 |   64.34  286 |   64.71  282 |   65.96  271  NEC
 287  Jacksonville            =  64.25    1   8   78.69(  32)    0   1  |    0   3  |   64.19  288 |   64.25  287 |   64.52  286 |   61.98  322  ATLANTIC SUN
 288  Lehigh                  =  64.13    4   5   66.45( 336)    0   0  |    0   1  |   64.39  285 |   63.45  296 |   64.25  290 |   64.64  287  PATRIOT
 289  East Texas A&M          =  64.07    3   6   77.23(  42)    0   0  |    0   0  |   64.19  289 |   63.96  290 |   63.75  297 |   67.83  236  SOUTHLAND
 290  Incarnate Word          =  64.02    0  10   78.99(  28)    0   1  |    0   2  |   63.86  294 |   63.79  293 |   65.12  280 |   63.04  311  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 291  SE Louisiana            =  64.01    5   7   77.18(  46)    0   2  |    0   3  |   63.88  293 |   64.06  288 |   64.43  288 |   69.40  211  SOUTHLAND
 292  Louisiana               =  63.98    1   7   73.14( 128)    0   0  |    0   1  |   63.95  292 |   63.91  291 |   64.25  291 |   62.05  320  SUN BELT
 293  Eastern Kentucky        =  63.91    2   6   72.52( 149)    0   1  |    0   1  |   64.09  290 |   63.56  294 |   63.81  295 |   64.56  290  UAC
 294  Kansas City             =  63.90    5   7   67.35( 320)    0   0  |    0   0  |   64.04  291 |   64.00  289 |   63.13  306 |   61.16  337  SUMMIT
 295  Lafayette               =  63.79    3   7   68.32( 296)    0   0  |    0   0  |   63.81  295 |   63.81  292 |   63.70  298 |   61.63  327  PATRIOT
 296  Southeast Missouri Stat =  63.50    2   8   73.90( 105)    0   0  |    0   1  |   63.48  296 |   63.39  297 |   63.77  296 |   64.62  288  OVC
 297  Little Rock             =  63.44    2   7   71.51( 185)    0   0  |    0   0  |   63.44  297 |   63.47  295 |   63.39  300 |   62.61  313  UAC
 298  UNC Greensboro          =  63.36    2   7   71.50( 186)    0   0  |    0   1  |   63.38  298 |   63.38  298 |   63.27  303 |   62.22  317  SOCON
 299  Purdue Fort Wayne       =  63.26    4   6   67.73( 312)    0   0  |    0   0  |   63.21  300 |   63.35  299 |   63.32  302 |   66.21  266  HORIZON
 300  Wagner                  =  63.21    1   8   86.60(   4)    0   3  |    0   4  |   63.21  299 |   63.07  300 |   63.52  299 |   64.42  292  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 301  Nicholls                =  63.11    1   9   72.94( 135)    0   0  |    0   1  |   63.07  301 |   63.07  301 |   63.38  301 |   63.95  300  SOUTHLAND
 302  Saint Peter's           =  63.01    2   7   68.75( 285)    0   0  |    0   1  |   62.82  304 |   62.78  304 |   64.26  289 |   63.73  301  METRO
 303  Prairie View A&M        =  63.01    0   8   83.83(   8)    0   1  |    0   4  |   63.05  302 |   63.01  302 |   62.81  309 |   61.52  330  SWAC
 304  UMBC                    =  62.93    4   8   71.32( 198)    0   0  |    0   2  |   62.78  305 |   62.75  305 |   63.94  294 |   66.61  255  AM. EAST
 305  Brown                   =  62.90    3   8   65.64( 345)    0   0  |    0   0  |   62.84  303 |   62.86  303 |   63.21  305 |   61.69  325  IVY
 306  Southern Utah           =  62.77    0  10   76.03(  62)    0   1  |    0   1  |   62.67  306 |   62.72  306 |   63.25  304 |   61.41  332  BIG SKY
 307  Navy                    =  62.57    5   6   65.66( 344)    0   0  |    0   0  |   62.15  309 |   62.72  307 |   64.10  293 |   68.46  225  PATRIOT
 308  Sacred Heart            =  62.50    3   7   65.85( 340)    0   0  |    0   0  |   62.42  307 |   62.47  309 |   62.91  307 |   62.45  316  METRO
 309  Fairleigh Dickinson     =  62.27    5   4   71.60( 181)    0   1  |    0   1  |   62.04  310 |   62.63  308 |   62.61  311 |   66.49  257  NEC
 310  Stetson                 =  62.22    0   8   87.07(   2)    0   2  |    0   4  |   62.21  308 |   62.19  312 |   62.32  313 |   62.11  318  ATLANTIC SUN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 311  North Florida           =  62.04    4   5   70.83( 211)    0   2  |    0   2  |   62.03  311 |   62.03  313 |   62.08  317 |   64.29  295  ATLANTIC SUN
 312  Alabama A&M             =  61.99    3   5   71.12( 205)    0   0  |    0   1  |   61.99  312 |   62.01  314 |   61.90  320 |   63.38  306  SWAC
 313  The Citadel             =  61.93    3   6   71.34( 196)    0   0  |    0   0  |   61.92  313 |   61.93  316 |   61.96  319 |   61.89  324  SOCON
 314  Air Force               =  61.88    5   5   66.58( 335)    0   0  |    0   0  |   61.89  315 |   61.88  317 |   61.81  322 |   63.62  303  MOUNTAIN WEST
 315  Bryant                  =  61.82    3   8   72.38( 154)    0   0  |    0   0  |   61.89  314 |   61.94  315 |   61.31  326 |   61.59  328  AM. EAST
 316  Morehead State          =  61.82    2   7   70.99( 208)    0   0  |    0   1  |   61.68  318 |   61.69  320 |   62.64  310 |   63.07  310  OVC
 317  Central Connecticut     =  61.81    4   5   67.87( 309)    0   0  |    0   0  |   61.53  320 |   62.23  310 |   62.24  314 |   65.33  276  NEC
 318  Hampton                 =  61.79    1   9   72.04( 165)    0   0  |    0   0  |   61.71  317 |   61.77  319 |   62.15  315 |   61.93  323  CAA
 319  North Alabama           =  61.69    2   5   77.92(  39)    0   1  |    0   1  |   61.81  316 |   61.79  318 |   60.98  329 |   62.55  314  UAC
 320  Southern                =  61.56    0   8   88.85(   1)    0   3  |    0   6  |   61.45  321 |   61.55  322 |   62.02  318 |   63.42  305  SWAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 321  Stonehill               =  61.53    3   6   74.06( 100)    0   1  |    0   1  |   61.38  322 |   61.59  321 |   62.10  316 |   63.56  304  NEC
 322  Cleveland State         =  61.53    3   5   71.23( 200)    0   0  |    0   0  |   61.17  324 |   62.19  311 |   61.84  321 |   64.40  293  HORIZON
 323  New Hampshire           =  61.41    5   7   68.30( 298)    0   0  |    0   2  |   61.56  319 |   61.36  324 |   60.85  330 |   62.51  315  AM. EAST
 324  South Carolina Upstate  =  61.33    3   8   65.98( 339)    0   0  |    0   0  |   61.13  325 |   61.16  325 |   62.48  312 |   61.29  334  BIG SOUTH
 325  Le Moyne                =  61.26    2   9   71.05( 206)    0   1  |    0   1  |   61.22  323 |   61.13  326 |   61.66  323 |   61.09  338  NEC
 326  Mercyhurst              =  61.10    4   7   72.92( 137)    0   1  |    0   2  |   61.08  326 |   60.99  327 |   61.38  325 |   65.25  279  NEC
 327  Detroit Mercy           =  61.08    1   8   73.88( 106)    0   1  |    0   2  |   60.48  332 |   61.53  323 |   62.83  308 |   65.25  280  HORIZON
 328  Bucknell                =  61.02    3   9   72.98( 134)    0   1  |    0   1  |   60.95  327 |   60.87  329 |   61.56  324 |   63.35  308  PATRIOT
 329  West Florida            =  60.85    1   8   70.43( 229)    0   0  |    0   1  |   60.89  329 |   60.89  328 |   60.59  332 |   58.66  348  ATLANTIC SUN
 330  Chicago State           =  60.82    4   9   76.09(  61)    0   1  |    0   2  |   60.94  328 |   60.40  331 |   61.12  327 |   64.84  284  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 331  VMI                     =  60.40    4   5   64.31( 363)    0   0  |    0   1  |   60.55  331 |   60.42  330 |   59.73  340 |   58.61  350  SOCON
 332  UTSA                    =  60.39    4   7   67.70( 313)    0   0  |    0   1  |   60.81  330 |   59.64  340 |   59.97  337 |   62.07  319  AMERICAN
 333  Manhattan               =  60.33    4   7   65.12( 351)    0   1  |    0   1  |   60.29  335 |   60.00  336 |   61.07  328 |   61.38  333  METRO
 334  Army                    =  60.31    4   7   64.78( 357)    0   1  |    0   1  |   60.35  333 |   60.12  335 |   60.53  333 |   61.02  339  PATRIOT
 335  New Haven               =  60.30    3   6   67.04( 328)    0   0  |    0   0  |   60.32  334 |   60.20  334 |   60.38  335 |   61.66  326  NEC
 336  Binghamton              =  60.19    5   5   66.15( 337)    0   0  |    0   0  |   60.26  336 |   60.26  333 |   59.73  339 |   61.47  331  AM. EAST
 337  Southern Indiana        =  59.97    1   8   69.96( 241)    0   1  |    0   1  |   59.96  337 |   59.97  337 |   60.01  336 |   58.27  351  OVC
 338  Mount St. Mary's        =  59.90    3   7   64.55( 361)    0   0  |    0   0  |   59.50  341 |   60.39  332 |   60.74  331 |   62.00  321  METRO
 339  West Georgia            =  59.90    1   7   72.85( 142)    0   1  |    0   1  |   59.77  338 |   59.89  338 |   60.48  334 |   61.24  335  UAC
 340  Maine                   =  59.63    4   9   68.79( 282)    0   0  |    0   0  |   59.69  339 |   59.68  339 |   59.28  344 |   61.21  336  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 341  Alabama State           =  59.50    1   7   83.71(  10)    0   2  |    0   3  |   59.53  340 |   59.48  341 |   59.39  343 |   63.37  307  SWAC
 342  Texas Southern          =  59.27    0   9   79.54(  24)    0   0  |    0   2  |   59.20  342 |   59.23  342 |   59.63  341 |   58.65  349  SWAC
 343  Niagara                 =  58.97    4   6   64.77( 358)    0   2  |    0   2  |   58.87  344 |   58.94  344 |   59.47  342 |   60.62  340  METRO
 344  Delaware State          =  58.96    3   7   64.42( 362)    0   0  |    0   0  |   58.98  343 |   58.99  343 |   58.79  347 |   57.04  356  MEAC
 345  Loyola Maryland         =  58.87    2   7   69.09( 270)    0   1  |    0   1  |   58.64  345 |   58.89  345 |   59.82  338 |   60.48  341  PATRIOT
 346  South Carolina State    =  58.61    3   7   68.39( 294)    0   0  |    0   0  |   58.64  346 |   58.63  347 |   58.47  349 |   59.21  346  MEAC
 347  Norfolk State           =  58.53    1  10   73.72( 113)    0   0  |    0   1  |   58.28  349 |   58.74  346 |   59.22  345 |   59.73  343  MEAC
 348  Eastern Illinois        =  58.43    1  10   77.93(  38)    0   2  |    0   4  |   58.31  348 |   58.35  348 |   59.07  346 |   59.30  345  OVC
 349  UL Monroe               =  58.38    0  11   79.81(  21)    0   1  |    0   4  |   58.56  347 |   58.12  350 |   58.08  350 |   55.21  360  SUN BELT
 350  North Carolina Central  =  58.09    0  10   75.69(  65)    0   1  |    0   2  |   58.13  350 |   58.14  349 |   57.80  351 |   54.99  361  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 351  Jackson State           =  58.01    2   7   83.79(   9)    0   2  |    0   4  |   58.11  351 |   58.06  351 |   57.49  354 |   61.59  329  SWAC
 352  NJIT                    =  57.55    3  11   70.58( 222)    0   0  |    0   1  |   57.37  354 |   57.45  353 |   58.51  348 |   60.41  342  AM. EAST
 353  Western Illinois        =  57.54    1  11   70.62( 221)    0   0  |    0   3  |   57.59  352 |   57.53  352 |   57.35  355 |   53.43  364  OVC
 354  UAlbany                 =  57.41    3   9   65.47( 349)    0   0  |    0   0  |   57.39  353 |   57.34  354 |   57.65  353 |   59.52  344  AM. EAST
 355  Coppin State            =  56.83    1  10   79.29(  26)    0   1  |    0   1  |   56.91  355 |   56.95  355 |   56.26  357 |   54.76  362  MEAC
 356  Mississippi Valley Stat =  56.67    0   9   86.73(   3)    0   2  |    0   3  |   56.77  356 |   56.85  356 |   55.91  358 |   50.65  365  SWAC
 357  Holy Cross              =  56.64    1   9   67.24( 322)    0   0  |    0   0  |   56.44  358 |   56.53  357 |   57.72  352 |   57.74  353  PATRIOT
 358  Gardner-Webb            =  56.49    1   8   71.50( 187)    0   2  |    0   2  |   56.48  357 |   56.52  358 |   56.43  356 |   54.18  363  BIG SOUTH
 359  Morgan State            =  55.50    2   7   63.64( 364)    0   0  |    0   0  |   55.35  359 |   55.72  359 |   55.74  360 |   57.02  357  MEAC
 360  Maryland Eastern Shore  =  55.29    0  12   76.48(  57)    0   0  |    0   0  |   55.24  360 |   55.69  360 |   54.73  363 |   55.96  358  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 14
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.96]                                               [  3.92]       [  3.95]       [  4.13]       [  3.37]
 361  Rider                   =  54.92    2  10   71.38( 193)    0   2  |    0   2  |   54.77  361 |   54.82  361 |   55.73  361 |   57.59  354  METRO
 362  Canisius                =  54.84    3   8   65.20( 350)    0   0  |    0   0  |   54.62  362 |   54.81  362 |   55.85  359 |   58.20  352  METRO
 363  Florida A&M             =  53.42    0  10   72.54( 148)    0   0  |    0   1  |   53.15  363 |   53.12  363 |   55.09  362 |   57.42  355  SWAC
 364  Alcorn State            =  51.60    0  11   79.96(  19)    0   1  |    0   2  |   51.22  364 |   52.09  364 |   52.38  364 |   55.72  359  SWAC
 365  Arkansas-Pine Bluff     =  46.95    0  12   84.71(   5)    0   2  |    0   6  |   46.34  365 |   47.63  365 |   48.34  365 |   58.73  347  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         86.61     16   Vanderbilt
   2  BIG 12                      86.44     16   Houston
   3  BIG TEN                     85.33     18   Illinois
   4  BIG EAST                    84.43     11   St. John's
   5  ACC                         83.72     18   Duke
   6  PAC-12                      81.64      9   Utah State
   7  A10                         76.19     14   Saint Louis
   8  MOUNTAIN WEST               75.01     10   New Mexico
   9  WCC                         74.44     10   Saint Mary's
  10  AMERICAN                    73.39     13   Wichita State
  11  MVC                         72.65     11   Murray State
  12  CUSA                        71.21     10   Sam Houston
  13  MAC                         70.54     12   Akron
  14  BIG WEST                    69.99     12   UC Santa Barbara
  15  CAA                         69.47     13   UNC Wilmington
  16  IVY                         69.25      8   Pennsylvania
  17  BIG SKY                     68.46     11   Montana State
  18  SUN BELT                    68.39     14   App State
  19  SOUTHLAND                   68.36     12   McNeese
  20  SUMMIT                      67.46      8   St. Thomas
  21  SOCON                       67.31     11   Furman
  22  HORIZON                     66.53     12   Wright State
  23  BIG SOUTH                   66.38      9   High Point
  24  UAC                         66.18      9   Central Arkansas
  25  ATLANTIC SUN                65.00      8   Queens University
  26  OVC                         63.82      9   UT Martin
  27  PATRIOT                     63.55     10   American University
  28  METRO                       62.93     13   Siena
  29  NEC                         61.86      9   Long Island University
  30  AM. EAST                    61.56      9   UMass Lowell
  31  SWAC                        58.70     12   Bethune-Cookman
  32  MEAC                        58.67      8   Howard
```
