# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- [OLRE, Brady West's NCAA tournament rating (expected tournament wins), revived](docs/OLRE.md)
- [Injury adjustment: a team's rating without a player, from the player ratings](docs/INJURY.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-16. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 16 Wednesday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.94 = 8.9 points. The chance of winning is about
NORMDIST(margin / 11.4): favoured by 8.9, the home team wins 78% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
   1  Illinois                = 103.86   10   1   74.60(  85)    2   1  |    2   1  |  104.31    1 |  103.71    1 |  102.19    1 |   94.77    2  BIG TEN
   2  Houston                 =  95.90   11   1   76.61(  49)    3   0  |    3   1  |   96.08    2 |   96.13    2 |   94.68    4 |   94.59    3  BIG 12
   3  Vanderbilt              =  95.76   11   0   71.15( 195)    0   0  |    2   0  |   95.90    3 |   95.90    3 |   94.87    2 |   92.68    6  SEC
   4  Utah State              =  95.15   10   1   70.39( 231)    1   0  |    3   0  |   95.31    4 |   95.14    4 |   94.45    6 |   88.83   18  PAC-12
   5  Duke                    =  94.72    9   2   76.29(  54)    2   2  |    2   2  |   94.91    5 |   94.38    6 |   94.53    5 |   94.99    1  ACC
   6  Arizona                 =  94.72    9   2   80.13(  19)    2   2  |    3   2  |   94.71    6 |   94.68    5 |   94.80    3 |   94.26    4  BIG 12
   7  Miami                   =  93.65   10   3   70.04( 240)    3   2  |    3   3  |   93.84    7 |   93.43    7 |   93.25    7 |   86.95   26  ACC
   8  Kansas                  =  93.03    9   2   78.82(  29)    1   2  |    2   2  |   93.29    8 |   93.03    8 |   91.93    9 |   89.83   12  BIG 12
   9  UConn                   =  92.36    8   3   76.45(  51)    2   3  |    3   3  |   92.48    9 |   92.44    9 |   91.70   11 |   90.34    9  BIG EAST
  10  St. John's              =  92.18   10   2   75.13(  77)    2   1  |    2   2  |   92.38   10 |   92.01   11 |   91.65   12 |   90.21   10  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
  11  Florida                 =  92.10    9   2   78.59(  30)    2   2  |    2   2  |   92.14   11 |   92.15   10 |   91.82   10 |   93.42    5  SEC
  12  Iowa State              =  92.05    8   3   73.48( 118)    0   1  |    3   2  |   91.92   12 |   91.92   12 |   92.85    8 |   89.35   14  BIG 12
  13  BYU                     =  91.74   10   2   74.13(  97)    0   1  |    1   2  |   91.75   14 |   91.78   13 |   91.60   13 |   87.59   24  BIG 12
  14  UCLA                    =  91.53   10   1   74.61(  84)    2   0  |    2   1  |   91.76   13 |   91.75   14 |   90.14   19 |   89.16   16  BIG TEN
  15  Texas Tech              =  91.44    9   2   71.28( 187)    1   0  |    2   2  |   91.56   15 |   91.50   15 |   90.79   14 |   88.32   21  BIG 12
  16  Nebraska                =  90.83   10   1   75.32(  72)    0   0  |    2   1  |   90.95   16 |   90.87   16 |   90.21   17 |   89.80   13  BIG TEN
  17  Virginia                =  90.81   11   1   70.96( 200)    0   0  |    2   0  |   90.92   17 |   90.86   17 |   90.22   16 |   89.07   17  ACC
  18  Texas                   =  90.71   12   0   70.20( 237)    1   0  |    4   0  |   90.92   18 |   90.84   18 |   89.61   21 |   90.91    8  SEC
  19  Gonzaga                 =  90.60    6   4   80.16(  18)    0   1  |    2   4  |   90.79   19 |   90.40   20 |   90.17   18 |   86.90   28  PAC-12
  20  Michigan State          =  90.36   10   1   73.97( 101)    1   0  |    2   1  |   90.40   20 |   90.44   19 |   90.07   20 |   92.26    7  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
  21  Michigan                =  89.81    7   5   79.63(  24)    0   2  |    2   3  |   89.51   22 |   90.25   21 |   90.28   15 |   89.34   15  BIG TEN
  22  Texas A&M               =  89.58   10   1   71.89( 171)    0   0  |    3   0  |   89.91   21 |   89.22   22 |   88.81   23 |   86.95   27  SEC
  23  Alabama                 =  89.06    8   4   81.90(  10)    1   3  |    1   4  |   89.02   25 |   89.21   23 |   88.92   22 |   88.36   20  SEC
  24  Auburn                  =  88.97    8   3   72.47( 152)    0   2  |    0   2  |   89.02   24 |   88.96   24 |   88.75   24 |   83.94   46  SEC
  25  West Virginia           =  88.80   10   2   72.90( 136)    1   2  |    3   2  |   89.10   23 |   88.57   26 |   87.95   25 |   85.79   32  BIG 12
  26  LSU                     =  88.39   11   0   72.53( 147)    2   0  |    4   0  |   88.57   26 |   88.62   25 |   87.16   31 |   88.42   19  SEC
  27  Indiana                 =  88.38   12   0   72.02( 165)    0   0  |    2   0  |   88.51   27 |   88.34   28 |   87.87   26 |   89.98   11  BIG TEN
  28  Ole Miss                =  88.24   10   1   69.61( 250)    1   1  |    1   1  |   88.44   28 |   88.48   27 |   86.95   33 |   85.18   35  SEC
  29  USC                     =  87.96   11   1   76.29(  55)    1   1  |    1   1  |   88.40   29 |   87.70   29 |   86.55   35 |   86.43   29  BIG TEN
  30  Marquette               =  87.87    8   4   71.48( 181)    0   3  |    0   4  |   88.30   30 |   87.35   33 |   86.99   32 |   79.35   82  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
  31  Louisville              =  87.53    8   4   80.57(  16)    2   2  |    4   2  |   87.55   32 |   87.57   30 |   87.35   30 |   88.17   22  ACC
  32  TCU                     =  87.44    9   2   73.17( 129)    1   1  |    2   2  |   87.56   31 |   87.54   31 |   86.79   34 |   85.55   33  BIG 12
  33  Tennessee               =  87.36    9   3   76.58(  50)    2   0  |    2   3  |   87.29   33 |   87.51   32 |   87.38   29 |   88.07   23  SEC
  34  Arkansas                =  87.15    8   3   70.75( 201)    0   2  |    1   3  |   87.06   35 |   87.13   35 |   87.63   28 |   87.21   25  SEC
  35  Iowa                    =  87.02    7   4   74.26(  92)    0   1  |    1   3  |   87.08   34 |   87.18   34 |   86.46   36 |   84.15   45  BIG TEN
  36  Baylor                  =  86.89    7   3   73.74( 110)    1   2  |    1   3  |   87.02   36 |   87.09   36 |   85.92   38 |   83.73   48  BIG 12
  37  Purdue                  =  86.76    6   6   78.18(  34)    0   2  |    1   3  |   86.69   38 |   86.35   37 |   87.82   27 |   83.51   51  BIG TEN
  38  Oklahoma State          =  86.36    9   3   73.41( 123)    0   1  |    1   1  |   86.81   37 |   86.03   40 |   85.02   44 |   81.78   58  BIG 12
  39  Ohio State              =  86.30    7   5   75.73(  66)    1   3  |    1   3  |   86.32   39 |   86.29   38 |   86.24   37 |   83.13   53  BIG TEN
  40  Cincinnati              =  86.01   10   1   70.71( 204)    0   0  |    0   0  |   86.12   40 |   86.11   39 |   85.38   40 |   85.47   34  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
  41  San Diego State         =  85.84    8   2   74.17(  94)    0   2  |    0   2  |   85.96   41 |   85.89   41 |   85.27   41 |   83.60   50  PAC-12
  42  Saint Mary's            =  85.79    8   4   77.58(  36)    1   1  |    2   2  |   85.95   42 |   85.83   42 |   85.02   43 |   84.38   40  WCC
  43  North Carolina          =  85.52    8   3   75.86(  63)    0   1  |    1   2  |   85.54   43 |   85.50   43 |   85.46   39 |   84.92   37  ACC
  44  NC State                =  85.00    9   3   70.55( 215)    0   0  |    1   1  |   85.02   45 |   85.04   44 |   84.83   45 |   83.71   49  ACC
  45  Saint Louis             =  84.97    8   4   72.25( 160)    0   0  |    1   1  |   85.28   44 |   84.22   45 |   85.05   42 |   82.84   54  A10
  46  SMU                     =  84.14   10   2   68.31( 295)    0   1  |    0   2  |   84.34   46 |   83.57   50 |   84.36   46 |   85.06   36  ACC
  47  Creighton               =  83.86    9   3   79.78(  23)    3   1  |    5   2  |   84.07   48 |   83.55   52 |   83.53   50 |   84.28   43  BIG EAST
  48  Missouri                =  83.68    7   4   69.27( 262)    0   2  |    1   4  |   84.17   47 |   83.22   58 |   82.40   61 |   79.80   78  SEC
  49  Pittsburgh              =  83.62   11   1   74.06(  99)    0   1  |    1   1  |   83.70   49 |   84.18   46 |   82.23   64 |   84.36   41  ACC
  50  Wake Forest             =  83.61    9   3   67.32( 321)    0   1  |    0   2  |   83.61   51 |   83.62   48 |   83.56   49 |   80.40   70  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
  51  Seton Hall              =  83.56   11   1   70.45( 224)    0   1  |    1   1  |   83.57   52 |   83.56   51 |   83.49   51 |   86.42   30  BIG EAST
  52  Georgia                 =  83.52    9   3   70.30( 234)    0   1  |    1   2  |   83.51   54 |   83.35   56 |   83.86   48 |   84.60   39  SEC
  53  Virginia Tech           =  83.45    9   3   70.61( 211)    0   1  |    1   3  |   83.49   56 |   83.68   47 |   82.84   57 |   81.79   57  ACC
  54  Florida State           =  83.44    9   3   67.77( 310)    0   2  |    0   3  |   83.55   53 |   83.53   53 |   82.77   58 |   80.80   65  ACC
  55  Kentucky                =  83.42    8   3   73.46( 120)    1   1  |    2   2  |   83.35   57 |   83.28   57 |   83.99   47 |   86.08   31  SEC
  56  Minnesota               =  83.37    8   4   75.85(  64)    0   2  |    2   3  |   83.62   50 |   83.50   54 |   82.05   66 |   81.39   61  BIG TEN
  57  Xavier                  =  83.35    9   3   69.88( 243)    1   1  |    1   3  |   83.50   55 |   83.59   49 |   82.30   62 |   80.28   71  BIG EAST
  58  Boise State             =  83.19    8   3   72.02( 164)    0   1  |    0   1  |   83.09   59 |   83.40   55 |   83.29   52 |   80.79   66  PAC-12
  59  New Mexico              =  83.11    8   2   71.05( 198)    1   0  |    2   0  |   83.21   58 |   83.22   59 |   82.48   60 |   83.85   47  MOUNTAIN WEST
  60  VCU                     =  83.08    9   2   69.40( 259)    0   0  |    0   0  |   83.06   60 |   83.08   60 |   83.17   54 |   83.51   52  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
  61  Providence              =  82.91    8   4   73.45( 122)    0   3  |    0   3  |   82.97   62 |   82.77   61 |   82.89   56 |   80.67   67  BIG EAST
  62  Syracuse                =  82.87    9   2   64.33( 364)    0   1  |    0   2  |   83.05   61 |   82.28   68 |   83.18   53 |   80.85   64  ACC
  63  Villanova               =  82.63    8   3   74.46(  89)    1   1  |    1   2  |   82.56   66 |   82.63   63 |   82.96   55 |   84.73   38  BIG EAST
  64  Wichita State           =  82.62    8   2   74.14(  96)    0   0  |    0   1  |   82.75   63 |   82.59   64 |   82.12   65 |   82.46   55  AMERICAN
  65  Notre Dame              =  82.60   10   3   73.24( 126)    1   2  |    2   3  |   82.73   64 |   82.73   62 |   81.80   68 |   82.20   56  ACC
  66  High Point              =  82.51   12   0   67.09( 327)    0   0  |    1   0  |   82.57   65 |   82.51   65 |   82.25   63 |   84.33   42  BIG SOUTH
  67  Grand Canyon            =  82.37   10   1   70.11( 238)    0   0  |    1   1  |   82.50   67 |   82.35   66 |   81.85   67 |   84.25   44  MOUNTAIN WEST
  68  DePaul                  =  82.15    8   3   70.70( 205)    0   0  |    1   3  |   82.33   68 |   82.26   69 |   81.22   74 |   79.66   80  BIG EAST
  69  Murray State            =  82.08   11   1   67.16( 325)    0   0  |    0   1  |   82.19   70 |   82.28   67 |   81.25   72 |   80.41   69  MVC
  70  George Washington       =  82.08    9   2   64.96( 354)    0   0  |    0   0  |   82.30   69 |   81.80   72 |   81.65   69 |   78.50   88  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
  71  Wisconsin               =  82.04    6   5   74.55(  87)    0   0  |    0   2  |   82.01   72 |   81.82   71 |   82.56   59 |   81.72   59  BIG TEN
  72  Nevada                  =  81.99    8   2   72.80( 138)    0   0  |    1   0  |   82.06   71 |   82.04   70 |   81.61   70 |   81.42   60  MOUNTAIN WEST
  73  South Florida           =  81.35    8   4   71.25( 191)    0   1  |    1   1  |   81.37   74 |   81.33   74 |   81.28   71 |   80.57   68  AMERICAN
  74  Mississippi State       =  81.30    8   4   71.92( 169)    0   0  |    0   2  |   81.50   73 |   81.44   73 |   80.22   80 |   77.38   95  SEC
  75  Arizona State           =  81.05    8   3   69.97( 241)    0   0  |    0   1  |   81.06   76 |   81.13   75 |   80.89   75 |   80.12   72  BIG 12
  76  Wyoming                 =  80.88    8   3   70.74( 202)    0   0  |    0   1  |   81.09   75 |   80.75   78 |   80.18   81 |   78.22   90  MOUNTAIN WEST
  77  California              =  80.78    8   3   71.41( 184)    0   2  |    0   3  |   80.85   77 |   80.81   77 |   80.46   78 |   81.39   62  ACC
  78  Butler                  =  80.64    7   5   70.56( 214)    0   1  |    0   3  |   80.63   78 |   80.92   76 |   80.17   82 |   77.39   94  BIG EAST
  79  Santa Clara             =  80.63    8   5   74.58(  86)    0   0  |    0   0  |   80.62   79 |   80.62   79 |   80.70   76 |   81.18   63  WCC
  80  Rutgers                 =  80.40    7   4   72.27( 158)    1   1  |    1   2  |   80.53   80 |   80.55   80 |   79.54   85 |   77.62   93  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
  81  Oregon                  =  80.33    6   5   75.16(  74)    0   3  |    0   4  |   80.49   81 |   80.46   81 |   79.37   86 |   77.37   96  BIG TEN
  82  UCF                     =  80.32    7   5   71.79( 176)    0   1  |    0   2  |   80.25   83 |   80.38   82 |   80.50   77 |   78.49   89  BIG 12
  83  Oklahoma                =  80.26    7   4   69.62( 249)    0   0  |    2   1  |   80.06   84 |   80.21   84 |   81.25   73 |   79.78   79  SEC
  84  Oregon State            =  80.10   12   0   66.68( 333)    0   0  |    0   0  |   80.33   82 |   80.32   83 |   78.71   92 |   80.10   73  PAC-12
  85  Stanford                =  80.03    8   4   71.42( 183)    0   1  |    0   2  |   80.00   87 |   79.94   87 |   80.31   79 |   79.33   83  ACC
  86  Colorado                =  79.96    6   5   72.79( 140)    0   0  |    0   1  |   80.00   86 |   79.98   86 |   79.73   84 |   77.02   99  BIG 12
  87  Memphis                 =  79.74    7   5   81.76(  12)    1   2  |    3   3  |   80.01   85 |   79.79   88 |   78.48   93 |   79.82   77  AMERICAN
  88  Maryland                =  79.59    6   6   75.48(  69)    0   2  |    1   4  |   79.78   88 |   79.39   89 |   79.14   89 |   75.49  114  BIG TEN
  89  Clemson                 =  79.08    6   6   73.46( 121)    0   1  |    0   3  |   78.96   91 |   78.95   92 |   79.83   83 |   78.92   84  ACC
  90  Seattle U               =  79.07    8   3   67.71( 311)    0   0  |    0   0  |   78.65   93 |   80.12   85 |   78.90   90 |   75.45  115  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
  91  Tulsa                   =  79.04    7   3   67.66( 312)    0   0  |    0   0  |   79.02   90 |   79.02   91 |   79.19   88 |   78.63   86  AMERICAN
  92  Georgetown              =  79.01    9   3   66.37( 341)    0   2  |    0   3  |   79.04   89 |   79.05   90 |   78.79   91 |   79.92   76  BIG EAST
  93  Washington              =  78.97    6   5   73.48( 117)    0   2  |    0   3  |   78.93   92 |   78.88   93 |   79.35   87 |   79.47   81  BIG TEN
  94  Davidson                =  78.50   10   2   68.29( 296)    0   0  |    0   0  |   78.60   94 |   78.44   94 |   78.19   95 |   77.76   92  A10
  95  South Carolina          =  78.32    9   2   67.94( 303)    0   0  |    1   1  |   78.43   95 |   78.37   95 |   77.75   98 |   79.95   75  SEC
  96  George Mason            =  78.03    9   2   63.02( 365)    0   0  |    0   0  |   78.08   96 |   78.08   96 |   77.74   99 |   76.89  101  A10
  97  Illinois State          =  77.94    5   5   71.91( 170)    0   0  |    0   2  |   77.88   99 |   78.00   98 |   78.07   97 |   75.09  123  MVC
  98  Akron                   =  77.84    5   3   69.64( 247)    0   0  |    0   0  |   77.75  100 |   77.74  101 |   78.39   94 |   76.72  103  MAC
  99  Wright State            =  77.81    7   3   70.54( 217)    0   0  |    0   0  |   78.02   97 |   78.04   97 |   76.47  104 |   75.29  118  HORIZON
 100  McNeese                 =  77.77    7   2   70.40( 229)    0   0  |    0   0  |   77.68  102 |   77.78   99 |   78.15   96 |   80.00   74  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 101  Texas State             =  77.65   12   2   67.98( 301)    0   1  |    0   1  |   77.90   98 |   77.77  100 |   76.30  105 |   76.82  102  PAC-12
 102  UC Santa Barbara        =  77.52    7   1   67.90( 307)    0   0  |    0   0  |   77.69  101 |   77.65  102 |   76.51  103 |   76.02  109  BIG WEST
 103  Boston College          =  77.13    9   3   68.15( 299)    0   0  |    0   1  |   77.23  103 |   77.20  103 |   76.55  102 |   76.37  106  ACC
 104  Colorado State          =  76.98    8   4   73.30( 125)    0   1  |    0   1  |   76.89  104 |   77.17  104 |   77.03  101 |   78.53   87  PAC-12
 105  Dayton                  =  76.64    6   6   70.61( 212)    0   0  |    0   1  |   76.48  106 |   76.70  105 |   77.25  100 |   75.01  124  A10
 106  Sam Houston             =  76.56    4   6   80.91(  14)    0   2  |    0   2  |   76.72  105 |   76.42  106 |   76.11  107 |   75.15  120  CUSA
 107  UNLV                    =  76.38    6   5   76.15(  59)    0   2  |    0   3  |   76.40  107 |   76.39  107 |   76.29  106 |   76.57  105  MOUNTAIN WEST
 108  Western Kentucky        =  76.14    6   4   73.74( 111)    0   1  |    0   1  |   76.28  108 |   76.18  108 |   75.50  113 |   74.74  127  CUSA
 109  UC Irvine               =  76.04    5   3   71.39( 185)    0   0  |    0   0  |   76.02  109 |   76.12  109 |   76.01  108 |   75.34  117  BIG WEST
 110  St. Bonaventure         =  75.93    9   3   67.90( 306)    0   0  |    0   0  |   76.01  110 |   76.03  110 |   75.37  116 |   75.78  111  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 111  Kansas State            =  75.77    5   6   76.99(  44)    0   3  |    1   3  |   75.82  111 |   75.56  112 |   75.95  109 |   76.33  107  BIG 12
 112  Miami (OH)              =  75.61    7   2   70.52( 220)    0   0  |    0   0  |   75.65  112 |   75.62  111 |   75.47  115 |   78.71   85  MAC
 113  Saint Joseph's          =  75.58    8   2   67.02( 329)    0   0  |    0   0  |   75.54  113 |   75.55  113 |   75.78  110 |   77.09   97  A10
 114  UNC Wilmington          =  75.50    9   1   69.02( 268)    0   0  |    0   0  |   75.48  114 |   75.53  114 |   75.49  114 |   77.86   91  CAA
 115  Stephen F. Austin       =  75.23    6   3   70.62( 210)    0   0  |    0   1  |   75.20  115 |   75.15  115 |   75.51  112 |   76.89  100  SOUTHLAND
 116  Penn State              =  74.87    8   4   68.72( 283)    0   2  |    0   3  |   75.03  116 |   74.98  116 |   74.01  128 |   75.89  110  BIG TEN
 117  Rhode Island            =  74.84    8   2   64.96( 353)    0   0  |    0   0  |   74.96  117 |   74.86  117 |   74.26  124 |   74.95  126  A10
 118  Belmont                 =  74.82    6   4   71.28( 188)    0   0  |    0   0  |   74.69  119 |   74.68  120 |   75.61  111 |   77.05   98  MVC
 119  Pacific                 =  74.80    6   5   70.51( 221)    0   0  |    0   0  |   74.74  118 |   74.77  118 |   75.12  117 |   73.83  140  WCC
 120  Northwestern            =  74.64    6   6   72.72( 144)    0   2  |    0   2  |   74.50  122 |   74.73  119 |   75.06  118 |   76.69  104  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 121  Charlotte               =  74.53    9   2   68.75( 280)    0   0  |    0   0  |   74.62  120 |   74.62  122 |   73.97  129 |   76.17  108  AMERICAN
 122  Montana State           =  74.45    3   6   79.57(  25)    0   2  |    0   3  |   74.51  121 |   74.64  121 |   73.84  131 |   72.60  152  BIG SKY
 123  Washington State        =  74.24    4   8   76.02(  60)    0   1  |    0   1  |   74.26  124 |   74.22  123 |   74.23  125 |   71.73  162  PAC-12
 124  Towson                  =  74.14    6   4   69.54( 254)    0   0  |    0   0  |   74.11  125 |   73.94  125 |   74.59  119 |   72.91  149  CAA
 125  San Diego               =  74.13    8   3   70.40( 230)    0   0  |    0   1  |   74.26  123 |   74.16  124 |   73.48  135 |   74.22  133  WCC
 126  Florida Atlantic        =  73.98    5   4   72.50( 151)    0   0  |    0   0  |   73.93  127 |   73.92  126 |   74.28  122 |   74.69  128  AMERICAN
 127  Richmond                =  73.92    7   4   70.58( 213)    0   0  |    0   0  |   74.04  126 |   73.86  127 |   73.53  134 |   74.05  134  A10
 128  St. Thomas              =  73.90    7   7   68.79( 278)    0   0  |    0   0  |   73.90  128 |   73.72  130 |   74.26  123 |   71.18  173  SUMMIT
 129  Southern Illinois       =  73.77    5   5   68.64( 287)    0   0  |    0   0  |   73.72  130 |   73.69  131 |   74.16  126 |   71.36  167  MVC
 130  San Francisco           =  73.73    8   4   69.52( 257)    0   0  |    0   0  |   73.62  132 |   73.66  133 |   74.31  121 |   75.42  116  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 131  Liberty                 =  73.72    4   4   73.53( 116)    0   0  |    0   0  |   73.69  131 |   73.66  132 |   73.96  130 |   73.90  137  CUSA
 132  Arkansas State          =  73.70    9   3   67.01( 330)    0   1  |    0   1  |   73.55  133 |   73.84  128 |   74.09  127 |   74.97  125  SUN BELT
 133  App State               =  73.67    6   4   74.16(  95)    0   1  |    0   1  |   73.74  129 |   73.74  129 |   73.25  138 |   73.88  139  SUN BELT
 134  Hawai'i                 =  73.59    5   3   69.15( 264)    0   0  |    0   0  |   73.44  134 |   73.52  135 |   74.39  120 |   74.51  130  MOUNTAIN WEST
 135  Siena                   =  73.48   10   3   69.54( 255)    0   1  |    0   1  |   73.36  135 |   73.62  134 |   73.73  133 |   75.65  112  METRO
 136  UIC                     =  73.39    7   3   66.15( 343)    0   0  |    0   1  |   73.33  137 |   73.30  138 |   73.80  132 |   75.22  119  MVC
 137  Marshall                =  73.25    6   5   69.15( 265)    0   0  |    0   2  |   73.36  136 |   73.35  136 |   72.61  146 |   70.99  177  SUN BELT
 138  Portland State          =  73.23    5   4   75.51(  68)    0   0  |    0   1  |   73.15  140 |   73.34  137 |   73.36  136 |   74.41  132  BIG SKY
 139  Furman                  =  73.18    8   2   67.57( 316)    0   0  |    0   0  |   73.25  138 |   73.25  139 |   72.76  142 |   74.01  135  SOCON
 140  North Texas             =  73.17    7   4   70.05( 239)    0   0  |    0   0  |   73.19  139 |   73.22  140 |   73.02  139 |   74.56  129  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 141  Kennesaw State          =  72.98    6   3   67.17( 324)    0   1  |    0   1  |   73.01  143 |   72.76  143 |   73.27  137 |   73.21  145  CUSA
 142  Valparaiso              =  72.96    5   4   70.42( 226)    0   0  |    1   0  |   72.98  144 |   72.91  142 |   72.93  140 |   73.07  148  MVC
 143  Central Arkansas        =  72.94    5   4   80.01(  21)    0   1  |    0   4  |   73.03  142 |   72.95  141 |   72.51  147 |   75.10  122  UAC
 144  Cal State Fullerton     =  72.89    5   4   74.50(  88)    0   2  |    0   3  |   73.10  141 |   72.55  147 |   72.66  144 |   73.14  147  BIG WEST
 145  Fordham                 =  72.64    9   2   65.61( 346)    0   1  |    0   1  |   72.66  146 |   72.70  144 |   72.42  151 |   75.51  113  A10
 146  Utah Valley             =  72.56    5   5   72.73( 143)    0   0  |    0   0  |   72.56  148 |   72.62  146 |   72.50  149 |   75.12  121  BIG WEST
 147  Tennessee Tech          =  72.56    7   3   72.94( 134)    0   1  |    0   2  |   72.85  145 |   72.65  145 |   71.17  168 |   70.82  180  SOCON
 148  Rice                    =  72.50    7   3   71.53( 179)    0   0  |    0   0  |   72.54  149 |   72.49  148 |   72.37  152 |   73.50  143  AMERICAN
 149  James Madison           =  72.38    7   4   69.32( 260)    0   0  |    0   0  |   72.56  147 |   72.33  151 |   71.72  161 |   71.88  160  SUN BELT
 150  Utah                    =  72.37    6   5   68.93( 272)    0   0  |    0   0  |   72.29  150 |   72.34  150 |   72.80  141 |   73.63  141  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 151  Duquesne                =  72.28    7   4   64.84( 356)    0   0  |    0   0  |   72.25  151 |   72.25  152 |   72.48  150 |   72.37  155  A10
 152  Pennsylvania            =  72.08    6   4   69.60( 251)    0   1  |    0   1  |   72.03  152 |   72.05  153 |   72.34  153 |   73.22  144  IVY
 153  Kent State              =  72.04    6   3   70.72( 203)    0   0  |    0   0  |   71.79  154 |   72.37  149 |   72.51  148 |   73.97  136  MAC
 154  Yale                    =  71.99    5   6   73.75( 109)    0   0  |    0   1  |   71.87  153 |   71.91  154 |   72.61  145 |   74.45  131  IVY
 155  UT Rio Grande Valley    =  71.55    4   5   73.21( 127)    0   0  |    0   0  |   71.45  157 |   71.46  157 |   72.13  154 |   72.69  151  SOUTHLAND
 156  William & Mary          =  71.54    4   5   74.38(  91)    0   1  |    0   2  |   71.49  156 |   71.67  155 |   71.48  164 |   72.49  154  CAA
 157  Northern Iowa           =  71.45    3   7   75.15(  76)    0   2  |    0   2  |   71.19  165 |   71.41  159 |   72.67  143 |   73.51  142  MVC
 158  Fresno State            =  71.45    7   4   67.60( 313)    0   0  |    0   0  |   71.35  162 |   71.37  160 |   72.01  155 |   73.90  138  PAC-12
 159  Old Dominion            =  71.43    7   4   70.53( 218)    0   1  |    0   1  |   71.58  155 |   71.60  156 |   70.52  182 |   71.57  163  SUN BELT
 160  Tennessee State         =  71.40    3   4   76.62(  48)    0   0  |    0   2  |   71.37  161 |   71.34  162 |   71.65  162 |   70.47  189  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 161  Cornell                 =  71.38    5   4   67.55( 317)    0   0  |    0   0  |   71.34  163 |   71.21  165 |   71.88  156 |   71.18  172  IVY
 162  UAB                     =  71.36    5   6   70.50( 222)    0   0  |    0   0  |   71.30  164 |   71.25  163 |   71.85  157 |   72.25  156  AMERICAN
 163  South Dakota State      =  71.33    6   4   68.62( 288)    0   0  |    0   0  |   71.38  159 |   71.37  161 |   71.07  171 |   71.30  169  SUMMIT
 164  Loyola Chicago          =  71.19    6   4   69.71( 246)    0   0  |    0   0  |   71.38  158 |   71.22  164 |   70.32  187 |   70.40  190  A10
 165  UT Martin               =  71.18    5   6   72.07( 162)    0   0  |    0   0  |   71.37  160 |   71.17  166 |   70.38  186 |   69.62  204  OVC
 166  Georgia Tech            =  71.13    7   5   65.50( 349)    0   1  |    0   1  |   71.10  166 |   71.11  169 |   71.29  166 |   71.75  161  ACC
 167  Temple                  =  71.12    5   6   70.63( 208)    0   0  |    0   0  |   70.95  175 |   71.15  168 |   71.77  158 |   71.43  166  AMERICAN
 168  Campbell                =  71.11    5   7   74.39(  90)    0   1  |    0   2  |   71.03  171 |   71.07  172 |   71.54  163 |   70.73  182  CAA
 169  Hofstra                 =  71.10    3   8   74.20(  93)    0   0  |    0   2  |   70.79  177 |   71.46  158 |   71.76  159 |   70.67  184  CAA
 170  Loyola Marymount        =  71.09    5   7   69.86( 244)    0   0  |    0   0  |   71.07  169 |   71.04  173 |   71.26  167 |   70.30  194  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 171  Idaho                   =  71.08    2   7   73.20( 128)    0   0  |    0   0  |   70.96  174 |   71.00  174 |   71.76  160 |   68.64  221  BIG SKY
 172  Toledo                  =  71.08    6   6   72.10( 161)    0   1  |    0   1  |   71.05  170 |   71.16  167 |   71.07  172 |   72.91  150  MAC
 173  Charleston              =  71.07    4   5   71.97( 167)    0   0  |    0   0  |   71.09  168 |   71.11  170 |   70.92  175 |   71.18  174  CAA
 174  Drake                   =  71.07    6   5   68.45( 293)    0   1  |    0   1  |   71.00  172 |   71.07  171 |   71.37  165 |   70.79  181  MVC
 175  Columbia                =  70.91    8   4   64.81( 357)    0   1  |    0   1  |   71.10  167 |   70.58  181 |   70.70  177 |   71.56  164  IVY
 176  Louisiana Tech          =  70.86    7   4   70.22( 236)    0   0  |    0   1  |   70.81  176 |   70.86  175 |   71.09  170 |   73.16  146  SUN BELT
 177  Texas A&M-Corpus Christ =  70.81    3   6   77.01(  42)    0   0  |    0   0  |   70.78  178 |   70.79  177 |   70.99  173 |   70.66  185  SOUTHLAND
 178  Florida International   =  70.73    6   4   70.42( 227)    0   0  |    0   0  |   70.70  180 |   70.58  180 |   71.11  169 |   72.23  157  CUSA
 179  Delaware                =  70.70    6   4   72.54( 145)    0   1  |    0   1  |   70.75  179 |   70.69  178 |   70.52  181 |   70.89  178  CUSA
 180  Lamar                   =  70.70    4   5   67.93( 305)    0   0  |    0   0  |   70.98  173 |   70.41  187 |   70.09  191 |   67.82  233  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 181  Bowling Green           =  70.67    5   5   67.77( 309)    0   0  |    0   1  |   70.55  183 |   70.86  176 |   70.85  176 |   70.71  183  MAC
 182  San José State          =  70.64    7   4   66.86( 332)    0   0  |    0   0  |   70.66  181 |   70.62  179 |   70.59  178 |   71.29  170  MOUNTAIN WEST
 183  Stony Brook             =  70.50    6   3   67.77( 308)    0   0  |    0   1  |   70.49  184 |   70.50  185 |   70.57  179 |   71.04  176  CAA
 184  Ohio                    =  70.50    6   3   69.07( 267)    0   0  |    0   1  |   70.55  182 |   70.54  183 |   70.21  188 |   71.44  165  MAC
 185  UT Arlington            =  70.44    4   5   73.99( 100)    0   0  |    0   1  |   70.42  187 |   70.45  186 |   70.47  185 |   72.10  159  UAC
 186  Princeton               =  70.43    6   5   71.89( 172)    0   0  |    0   0  |   70.47  185 |   70.51  184 |   70.12  190 |   70.36  192  IVY
 187  East Tennessee State    =  70.37    6   5   67.98( 300)    0   0  |    0   1  |   70.33  188 |   70.39  188 |   70.50  183 |   71.09  175  SOCON
 188  Western Michigan        =  70.34    6   3   68.65( 286)    0   0  |    0   0  |   70.46  186 |   70.55  182 |   69.45  197 |   69.88  201  MAC
 189  Cal State Northridge    =  70.33    4   5   71.27( 189)    0   0  |    0   0  |   70.29  189 |   70.28  189 |   70.57  180 |   70.59  187  BIG WEST
 190  New Mexico State        =  70.31    2   8   76.29(  56)    0   1  |    0   3  |   70.22  190 |   70.19  190 |   70.92  174 |   67.84  231  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 191  Middle Tennessee        =  70.06    5   5   72.52( 148)    0   2  |    0   2  |   70.00  192 |   69.97  193 |   70.48  184 |   72.11  158  CUSA
 192  UTEP                    =  69.94    6   3   66.67( 334)    0   0  |    0   0  |   70.01  191 |   70.05  191 |   69.42  198 |   69.61  205  MOUNTAIN WEST
 193  Massachusetts           =  69.90    5   5   69.29( 261)    0   0  |    0   1  |   69.94  193 |   69.96  194 |   69.62  194 |   69.72  203  MAC
 194  Queens University       =  69.73    7   7   75.42(  70)    0   2  |    0   5  |   69.48  196 |   70.05  192 |   70.19  189 |   72.49  153  ATLANTIC SUN
 195  American University     =  69.55    6   6   72.78( 141)    0   0  |    0   1  |   69.63  194 |   69.48  196 |   69.38  199 |   69.37  211  PATRIOT
 196  Pepperdine              =  69.48    6   4   67.59( 314)    0   0  |    0   0  |   69.57  195 |   69.49  195 |   69.04  205 |   68.43  223  WCC
 197  Boston University       =  69.44    7   4   69.01( 270)    0   0  |    0   0  |   69.47  197 |   69.45  197 |   69.28  201 |   70.31  193  PATRIOT
 198  Mercer                  =  69.34    4   7   77.07(  41)    0   1  |    0   1  |   69.32  200 |   69.32  198 |   69.48  195 |   70.56  188  SOCON
 199  Buffalo                 =  69.30    3   6   72.88( 137)    0   0  |    0   1  |   69.23  201 |   69.28  199 |   69.67  193 |   68.56  222  MAC
 200  Eastern Michigan        =  69.28    6   4   68.78( 279)    0   0  |    0   0  |   69.36  199 |   69.13  200 |   69.19  202 |   70.18  196  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 201  Colgate                 =  69.17    4   6   75.08(  78)    0   1  |    0   1  |   69.41  198 |   68.65  206 |   69.14  203 |   69.29  213  PATRIOT
 202  UC Davis                =  69.10    6   4   64.77( 359)    0   0  |    0   0  |   68.93  203 |   69.00  202 |   70.02  192 |   69.84  202  MOUNTAIN WEST
 203  Northern Illinois       =  68.93    7   4   72.06( 163)    0   0  |    0   1  |   69.17  202 |   68.93  203 |   67.88  225 |   68.97  218  HORIZON
 204  Eastern Washington      =  68.89    2   8   78.98(  27)    0   0  |    0   0  |   68.67  206 |   69.12  201 |   69.36  200 |   70.14  200  BIG SKY
 205  Samford                 =  68.78    4   4   72.26( 159)    0   0  |    0   0  |   68.77  204 |   68.77  205 |   68.83  211 |   70.36  191  SOCON
 206  Green Bay               =  68.77    4   6   73.03( 132)    0   0  |    0   1  |   68.72  205 |   68.86  204 |   68.83  210 |   68.70  220  HORIZON
 207  Tulane                  =  68.60    5   6   67.15( 326)    0   0  |    0   0  |   68.56  208 |   68.51  209 |   68.95  208 |   67.12  244  AMERICAN
 208  Denver                  =  68.60    3   9   73.62( 113)    0   1  |    0   1  |   68.66  207 |   68.53  207 |   68.46  214 |   65.93  269  WCC
 209  Merrimack               =  68.43    4   8   70.53( 219)    0   2  |    0   2  |   68.35  211 |   68.39  212 |   68.84  209 |   67.23  243  METRO
 210  Florida Gulf Coast      =  68.40    3   7   72.96( 133)    0   0  |    0   0  |   68.46  210 |   68.49  210 |   68.00  222 |   66.17  263  ATLANTIC SUN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 211  Elon                    =  68.39    5   6   72.51( 149)    0   0  |    0   1  |   68.51  209 |   68.43  211 |   67.83  226 |   69.16  217  CAA
 212  UC San Diego            =  68.36    3   6   72.53( 146)    0   1  |    0   1  |   68.21  212 |   68.33  213 |   69.04  204 |   70.61  186  BIG WEST
 213  Utah Tech               =  68.30    3   6   76.68(  47)    0   1  |    0   1  |   68.17  214 |   68.26  214 |   68.98  206 |   69.59  206  BIG SKY
 214  Portland                =  68.23    4   7   72.43( 153)    0   0  |    0   0  |   68.19  213 |   68.23  215 |   68.37  219 |   69.48  207  WCC
 215  Montana                 =  68.18    3   6   77.36(  37)    0   1  |    0   1  |   67.97  222 |   68.51  208 |   68.44  215 |   70.16  198  BIG SKY
 216  Troy                    =  68.15    4   7   70.70( 206)    0   0  |    0   1  |   68.08  216 |   68.07  217 |   68.61  213 |   69.23  216  SUN BELT
 217  Tarleton State          =  68.09    4   4   71.85( 173)    0   0  |    0   2  |   67.99  219 |   68.15  216 |   68.43  216 |   70.20  195  UAC
 218  Harvard                 =  68.05    1   8   72.33( 156)    0   1  |    0   1  |   67.98  221 |   67.91  225 |   68.64  212 |   66.15  264  IVY
 219  Austin Peay             =  68.04    1   7   75.82(  65)    0   0  |    0   0  |   68.01  217 |   68.04  219 |   68.14  220 |   67.39  242  UAC
 220  Cal Poly                =  68.01    2   7   78.21(  33)    0   1  |    0   1  |   68.00  218 |   68.04  220 |   67.97  223 |   67.91  229  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 221  Bethune-Cookman         =  68.00    0   9   84.41(   6)    0   2  |    0   4  |   68.11  215 |   68.06  218 |   67.40  234 |   63.74  300  SWAC
 222  Western Carolina        =  67.96    2   6   78.92(  28)    0   1  |    0   3  |   67.99  220 |   68.01  221 |   67.77  227 |   67.49  239  SOCON
 223  Northeastern            =  67.96    5   7   73.59( 114)    0   1  |    0   1  |   67.96  223 |   67.99  223 |   67.91  224 |   67.89  230  CAA
 224  Youngstown State        =  67.95    5   6   75.15(  75)    0   0  |    0   3  |   67.90  225 |   67.99  222 |   68.11  221 |   71.27  171  HORIZON
 225  Radford                 =  67.85    3   7   74.94(  81)    0   0  |    0   1  |   67.91  224 |   67.94  224 |   67.42  233 |   67.07  246  BIG SOUTH
 226  Oral Roberts            =  67.63    4   5   76.86(  45)    0   0  |    0   3  |   67.68  227 |   67.66  227 |   67.36  235 |   68.32  227  SUMMIT
 227  Northern Arizona        =  67.59    2   7   80.04(  20)    0   2  |    0   2  |   67.69  226 |   67.64  229 |   67.10  240 |   65.01  283  BIG SKY
 228  Drexel                  =  67.56    5   6   70.40( 228)    0   1  |    0   2  |   67.53  228 |   67.56  230 |   67.63  229 |   69.42  209  CAA
 229  Northern Colorado       =  67.50    3   6   73.84( 103)    0   1  |    0   1  |   67.21  237 |   67.37  234 |   68.98  207 |   70.88  179  BIG SKY
 230  Howard                  =  67.49    5   6   68.70( 284)    0   0  |    0   0  |   67.43  231 |   67.80  226 |   67.18  237 |   69.24  215  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 231  Long Beach State        =  67.49    4   7   75.42(  71)    0   1  |    0   1  |   67.46  230 |   67.47  232 |   67.61  230 |   69.39  210  BIG WEST
 232  California Baptist      =  67.46    5   6   69.14( 266)    0   0  |    0   0  |   66.91  243 |   67.66  228 |   69.46  196 |   71.33  168  BIG WEST
 233  Bradley                 =  67.44    2   7   69.60( 253)    0   0  |    0   0  |   67.29  233 |   67.27  237 |   68.40  218 |   68.32  226  MVC
 234  North Dakota State      =  67.43    2  11   75.51(  67)    0   0  |    0   1  |   67.26  236 |   67.31  235 |   68.42  217 |   67.42  241  SUMMIT
 235  Jacksonville State      =  67.42    5   6   69.48( 258)    0   1  |    0   1  |   67.35  232 |   67.40  233 |   67.72  228 |   69.29  212  CUSA
 236  Chattanooga             =  67.34    5   4   66.45( 339)    0   0  |    0   1  |   67.49  229 |   67.52  231 |   66.35  256 |   66.27  262  SOCON
 237  Evansville              =  67.19    5   5   69.23( 263)    0   0  |    0   1  |   67.26  234 |   67.14  240 |   66.99  242 |   67.10  245  MVC
 238  Houston Christian       =  67.19    5   3   64.86( 355)    0   0  |    0   0  |   67.26  235 |   67.17  239 |   66.91  243 |   66.74  250  SOUTHLAND
 239  South Alabama           =  67.15    6   6   69.60( 252)    0   0  |    0   1  |   67.09  239 |   67.31  236 |   67.11  238 |   70.17  197  SUN BELT
 240  La Salle                =  67.15    6   5   69.01( 269)    0   1  |    0   1  |   67.08  240 |   67.10  241 |   67.53  231 |   70.16  199  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 241  UMass Lowell            =  67.04    6   6   70.23( 235)    0   0  |    0   1  |   67.17  238 |   67.18  238 |   66.25  257 |   66.48  257  AM. EAST
 242  Monmouth                =  66.99    1  11   76.16(  57)    0   1  |    0   4  |   66.99  242 |   66.94  244 |   67.10  239 |   65.46  273  CAA
 243  Georgia State           =  66.96    4   8   67.95( 302)    0   0  |    0   0  |   67.03  241 |   67.03  243 |   66.50  253 |   62.87  311  SUN BELT
 244  Northwestern State      =  66.75    3   6   77.10(  40)    0   0  |    0   1  |   66.71  245 |   66.67  246 |   67.09  241 |   66.96  248  SOUTHLAND
 245  UC Riverside            =  66.74    2   6   73.83( 105)    0   0  |    0   0  |   66.75  244 |   66.80  245 |   66.59  249 |   66.30  259  BIG WEST
 246  Indiana State           =  66.73    3   7   68.85( 274)    0   0  |    0   0  |   66.64  246 |   66.63  247 |   67.29  236 |   66.01  268  MVC
 247  Idaho State             =  66.67    2   7   76.39(  53)    0   1  |    0   1  |   66.50  247 |   67.07  242 |   66.67  248 |   66.48  256  BIG SKY
 248  Oakland                 =  66.53    1  12   83.72(   9)    0   3  |    0   5  |   66.30  252 |   66.56  248 |   67.45  232 |   67.42  240  HORIZON
 249  Southern Miss           =  66.51    4   7   71.47( 182)    0   1  |    0   1  |   66.48  249 |   66.47  249 |   66.73  246 |   67.81  234  SUN BELT
 250  Lipscomb                =  66.51    3   9   75.24(  73)    0   1  |    0   4  |   66.49  248 |   66.44  250 |   66.69  247 |   66.93  249  ATLANTIC SUN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 251  Abilene Christian       =  66.45    3   5   71.82( 174)    0   0  |    0   0  |   66.39  250 |   66.38  251 |   66.85  244 |   67.60  237  UAC
 252  Charleston Southern     =  66.38    4   7   68.79( 277)    0   0  |    0   1  |   66.35  251 |   66.36  252 |   66.55  251 |   66.10  266  BIG SOUTH
 253  Presbyterian            =  66.09    3   7   73.38( 124)    0   0  |    0   1  |   66.01  254 |   66.01  255 |   66.54  252 |   66.06  267  BIG SOUTH
 254  North Dakota            =  66.07    5   6   70.45( 223)    0   0  |    0   0  |   65.98  255 |   66.07  254 |   66.47  254 |   67.82  232  SUMMIT
 255  Vermont                 =  66.05    3  10   70.35( 232)    0   1  |    0   1  |   66.02  253 |   66.08  253 |   66.12  258 |   64.01  297  AM. EAST
 256  Iona                    =  66.01    6   7   66.56( 335)    0   1  |    0   1  |   65.94  256 |   65.96  257 |   66.43  255 |   66.51  255  METRO
 257  Bellarmine              =  65.80    5   7   72.91( 135)    0   1  |    0   2  |   65.79  258 |   65.84  260 |   65.78  268 |   67.56  238  ATLANTIC SUN
 258  Dartmouth               =  65.71    3   6   68.48( 291)    0   0  |    0   0  |   65.64  260 |   65.68  263 |   66.05  264 |   64.59  288  IVY
 259  Cal State Bakersfield   =  65.67    4   4   68.56( 289)    0   0  |    0   0  |   65.81  257 |   65.81  261 |   64.82  282 |   64.27  296  BIG WEST
 260  Coastal Carolina        =  65.66    5   6   70.45( 225)    0   1  |    0   2  |   65.36  267 |   65.85  259 |   66.56  250 |   67.92  228  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 261  Missouri State          =  65.65    2   5   69.62( 248)    0   0  |    0   0  |   65.42  266 |   65.96  256 |   66.09  261 |   67.65  235  CUSA
 262  Omaha                   =  65.65    3   7   75.08(  79)    0   3  |    0   3  |   65.45  265 |   65.89  258 |   66.07  262 |   66.60  253  SUMMIT
 263  North Carolina A&T      =  65.62    4   4   64.55( 362)    0   0  |    0   0  |   65.70  259 |   65.46  267 |   65.57  272 |   65.07  281  CAA
 264  Wofford                 =  65.62    3   7   71.53( 180)    0   0  |    0   2  |   65.50  263 |   65.61  265 |   66.12  260 |   66.28  261  SOCON
 265  Longwood                =  65.60    5   6   68.81( 276)    0   0  |    0   0  |   65.60  261 |   65.61  264 |   65.60  270 |   66.73  251  BIG SOUTH
 266  Milwaukee               =  65.55    1  11   78.47(  32)    0   1  |    0   3  |   65.60  262 |   65.68  262 |   65.11  280 |   63.49  304  HORIZON
 267  Robert Morris           =  65.52    2   9   73.56( 115)    0   0  |    0   1  |   65.32  269 |   65.31  270 |   66.80  245 |   67.05  247  HORIZON
 268  East Carolina           =  65.46    4   7   66.50( 337)    0   0  |    0   0  |   65.50  264 |   65.50  266 |   65.23  278 |   64.85  284  AMERICAN
 269  UNC Asheville           =  65.46    3   8   71.94( 168)    0   0  |    0   0  |   65.34  268 |   65.36  268 |   66.12  259 |   65.92  270  BIG SOUTH
 270  Quinnipiac              =  65.24    3   7   67.93( 304)    0   1  |    0   1  |   65.10  271 |   65.19  272 |   65.93  267 |   65.25  278  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 271  Marist                  =  65.22    3   6   65.45( 350)    0   0  |    0   0  |   65.11  270 |   65.05  275 |   66.01  265 |   65.50  272  METRO
 272  Fairfield               =  65.17    7   4   64.72( 360)    0   0  |    0   0  |   64.93  276 |   65.33  269 |   65.95  266 |   68.84  219  METRO
 273  Georgia Southern        =  65.13    4   9   68.46( 292)    0   0  |    0   0  |   65.07  272 |   65.17  273 |   65.33  276 |   65.35  274  SUN BELT
 274  South Dakota            =  65.11    4   8   68.19( 298)    0   1  |    0   1  |   65.01  273 |   65.15  274 |   65.44  274 |   64.76  286  SUMMIT
 275  Winthrop                =  65.10    1  11   72.50( 150)    0   2  |    0   2  |   64.93  275 |   64.98  276 |   66.05  263 |   63.85  299  BIG SOUTH
 276  Lindenwood              =  64.96    2   7   72.33( 155)    0   1  |    0   2  |   64.98  274 |   64.56  282 |   65.59  271 |   64.42  293  OVC
 277  Long Island University  =  64.92    2  11   76.15(  58)    0   0  |    0   1  |   64.85  277 |   64.84  279 |   65.39  275 |   65.87  271  NEC
 278  Jacksonville            =  64.84    1   9   79.82(  22)    0   1  |    0   2  |   64.76  280 |   64.89  278 |   65.13  279 |   61.97  318  ATLANTIC SUN
 279  SIU Edwardsville        =  64.83    3   6   69.92( 242)    0   1  |    0   2  |   64.81  278 |   64.63  281 |   65.29  277 |   65.31  275  OVC
 280  Central Michigan        =  64.75    3   7   73.48( 119)    0   0  |    0   1  |   64.79  279 |   64.90  277 |   64.27  290 |   66.58  254  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 281  IU Indianapolis         =  64.68    5   6   68.68( 285)    0   0  |    0   0  |   64.70  281 |   64.70  280 |   64.57  283 |   65.27  277  HORIZON
 282  Northern Kentucky       =  64.65    5   6   68.73( 282)    0   1  |    0   2  |   64.17  288 |   65.25  271 |   65.56  273 |   69.25  214  HORIZON
 283  LSU New Orleans         =  64.61    1   8   72.74( 142)    0   2  |    0   3  |   64.45  284 |   64.45  284 |   65.62  269 |   64.67  287  SOUTHLAND
 284  Grambling               =  64.54    4   5   71.71( 177)    0   1  |    0   1  |   64.55  283 |   64.56  283 |   64.43  286 |   66.28  260  SWAC
 285  East Texas A&M          =  64.52    3   7   77.27(  39)    0   0  |    0   0  |   64.62  282 |   64.42  286 |   64.28  289 |   67.65  236  SOUTHLAND
 286  Sacramento State        =  64.39    0   7   74.64(  82)    0   0  |    0   0  |   64.38  285 |   64.36  287 |   64.49  284 |   62.85  312  BIG WEST
 287  Little Rock             =  64.39    3   7   70.67( 207)    0   0  |    0   0  |   64.37  286 |   64.42  285 |   64.42  287 |   63.38  307  UAC
 288  Ball State              =  64.14    2   7   71.18( 194)    0   0  |    0   1  |   64.13  289 |   64.07  289 |   64.32  288 |   63.26  309  MAC
 289  Lehigh                  =  64.12    4   5   66.38( 340)    0   0  |    0   1  |   64.37  287 |   63.48  295 |   64.25  291 |   64.59  289  PATRIOT
 290  SE Louisiana            =  64.06    5   7   77.28(  38)    0   2  |    0   3  |   63.93  293 |   64.12  288 |   64.47  285 |   69.45  208  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 291  Weber State             =  64.00    3   8   75.03(  80)    0   2  |    0   2  |   63.82  295 |   63.84  292 |   65.09  281 |   68.41  225  BIG SKY
 292  Lafayette               =  63.96    3   7   68.51( 290)    0   0  |    0   0  |   63.97  292 |   63.98  290 |   63.82  297 |   61.63  327  PATRIOT
 293  Kansas City             =  63.84    5   7   67.29( 322)    0   0  |    0   1  |   63.99  291 |   63.96  291 |   62.99  307 |   61.04  337  SUMMIT
 294  Eastern Kentucky        =  63.84    2   6   72.32( 157)    0   1  |    0   1  |   64.02  290 |   63.48  294 |   63.76  299 |   64.45  291  UAC
 295  UNC Greensboro          =  63.82    2   8   73.11( 131)    0   0  |    0   1  |   63.82  294 |   63.82  293 |   63.83  296 |   62.15  316  SOCON
 296  Southeast Missouri Stat =  63.46    2   8   73.80( 106)    0   0  |    0   1  |   63.43  297 |   63.35  297 |   63.82  298 |   64.55  290  OVC
 297  Louisiana               =  63.44    1   8   71.60( 178)    0   0  |    0   1  |   63.44  296 |   63.37  296 |   63.56  301 |   60.51  340  SUN BELT
 298  Wagner                  =  63.40    1   8   86.97(   2)    0   3  |    0   4  |   63.39  298 |   63.27  298 |   63.68  300 |   64.42  292  NEC
 299  Purdue Fort Wayne       =  63.19    4   6   67.58( 315)    0   0  |    0   0  |   63.12  299 |   63.26  299 |   63.33  304 |   66.11  265  HORIZON
 300  Incarnate Word          =  63.10    0  11   80.37(  17)    0   2  |    0   3  |   62.96  302 |   62.89  302 |   64.05  294 |   62.82  313  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 301  Nicholls                =  63.06    1   9   72.80( 139)    0   0  |    0   1  |   63.01  301 |   63.00  301 |   63.41  302 |   63.90  298  SOUTHLAND
 302  Prairie View A&M        =  63.03    0   8   83.87(   7)    0   1  |    0   4  |   63.07  300 |   63.03  300 |   62.84  309 |   61.53  329  SWAC
 303  Saint Peter's           =  63.00    2   8   70.33( 233)    0   0  |    0   0  |   62.81  303 |   62.78  304 |   64.25  292 |   63.47  306  METRO
 304  UMBC                    =  62.89    4   8   71.26( 190)    0   0  |    0   2  |   62.72  306 |   62.69  307 |   63.99  295 |   66.61  252  AM. EAST
 305  Southern Utah           =  62.89    0  10   76.40(  52)    0   1  |    0   2  |   62.79  304 |   62.83  303 |   63.40  303 |   61.49  330  BIG SKY
 306  Brown                   =  62.79    3   8   65.51( 348)    0   0  |    0   0  |   62.72  305 |   62.73  306 |   63.15  305 |   61.68  325  IVY
 307  Sacred Heart            =  62.61    3   8   67.51( 318)    0   0  |    0   0  |   62.52  307 |   62.57  309 |   63.06  306 |   62.33  315  METRO
 308  Navy                    =  62.53    5   6   65.56( 347)    0   0  |    0   0  |   62.10  311 |   62.65  308 |   64.18  293 |   68.42  224  PATRIOT
 309  North Florida           =  62.51    5   5   69.77( 245)    0   2  |    0   2  |   62.50  308 |   62.50  310 |   62.57  311 |   65.19  280  ATLANTIC SUN
 310  Stetson                 =  62.46    0   9   86.32(   4)    0   2  |    0   4  |   62.45  309 |   62.43  311 |   62.56  312 |   61.87  322  ATLANTIC SUN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 311  Fairleigh Dickinson     =  62.37    5   4   71.82( 175)    0   1  |    0   1  |   62.14  310 |   62.74  305 |   62.66  310 |   66.46  258  NEC
 312  Southern                =  61.97    0   9   88.23(   1)    0   3  |    0   5  |   61.85  315 |   61.96  313 |   62.47  313 |   63.26  310  SWAC
 313  Alabama A&M             =  61.91    3   5   70.96( 199)    0   0  |    0   0  |   61.92  312 |   61.93  314 |   61.84  320 |   63.30  308  SWAC
 314  The Citadel             =  61.91    3   6   71.33( 186)    0   0  |    0   0  |   61.91  313 |   61.91  316 |   61.90  319 |   61.90  320  SOCON
 315  Bryant                  =  61.81    3   8   72.36( 154)    0   0  |    0   0  |   61.89  314 |   61.92  315 |   61.28  325 |   61.63  326  AM. EAST
 316  Air Force               =  61.81    5   5   66.47( 338)    0   0  |    0   0  |   61.82  316 |   61.81  318 |   61.74  323 |   63.58  301  MOUNTAIN WEST
 317  Hampton                 =  61.79    1   9   71.98( 166)    0   0  |    0   1  |   61.70  317 |   61.76  319 |   62.23  314 |   61.88  321  CAA
 318  Stonehill               =  61.58    3   6   74.07(  98)    0   1  |    0   1  |   61.42  320 |   61.64  320 |   62.15  315 |   63.57  302  NEC
 319  Central Connecticut     =  61.56    4   6   69.54( 256)    0   0  |    0   0  |   61.31  322 |   61.88  317 |   62.01  316 |   65.29  276  NEC
 320  Mercyhurst              =  61.49    4   8   73.78( 107)    0   1  |    0   2  |   61.44  319 |   61.36  323 |   61.97  318 |   65.05  282  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 321  Cleveland State         =  61.46    3   5   71.07( 197)    0   0  |    0   1  |   61.10  325 |   62.11  312 |   61.79  321 |   64.31  294  HORIZON
 322  New Hampshire           =  61.35    5   7   68.23( 297)    0   0  |    0   1  |   61.50  318 |   61.29  324 |   60.78  330 |   62.47  314  AM. EAST
 323  Morehead State          =  61.33    3   8   71.25( 193)    0   0  |    0   2  |   61.22  324 |   61.23  325 |   62.01  317 |   63.54  303  OVC
 324  Le Moyne                =  61.32    2   9   71.10( 196)    0   1  |    0   3  |   61.27  323 |   61.20  326 |   61.77  322 |   61.07  335  NEC
 325  North Alabama           =  61.30    2   6   75.90(  62)    0   1  |    0   1  |   61.42  321 |   61.40  322 |   60.60  331 |   61.94  319  UAC
 326  Bucknell                =  61.12    3   9   73.15( 130)    0   1  |    0   1  |   61.05  326 |   61.00  327 |   61.68  324 |   63.48  305  PATRIOT
 327  Detroit Mercy           =  61.03    1   8   73.76( 108)    0   1  |    0   2  |   60.42  332 |   61.45  321 |   62.89  308 |   65.22  279  HORIZON
 328  Chicago State           =  60.75    4   9   75.97(  61)    0   1  |    0   2  |   60.86  327 |   60.32  331 |   61.06  328 |   64.76  285  NEC
 329  VMI                     =  60.46    4   5   64.48( 363)    0   0  |    0   1  |   60.61  329 |   60.49  328 |   59.75  341 |   58.66  349  SOCON
 330  Southern Indiana        =  60.46    2   8   68.95( 271)    0   1  |    0   1  |   60.44  331 |   60.44  330 |   60.60  332 |   59.38  343  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 331  West Florida            =  60.44    1   9   68.82( 275)    0   0  |    0   0  |   60.50  330 |   60.46  329 |   60.11  336 |   57.84  352  ATLANTIC SUN
 332  New Haven               =  60.39    3   6   67.09( 328)    0   0  |    0   0  |   60.42  333 |   60.30  332 |   60.48  334 |   61.69  324  NEC
 333  Manhattan               =  60.36    4   7   65.02( 352)    0   1  |    0   1  |   60.31  334 |   60.09  336 |   61.10  327 |   61.34  332  METRO
 334  South Carolina Upstate  =  60.34    3   9   67.44( 319)    0   0  |    0   0  |   60.18  337 |   60.23  333 |   61.26  326 |   61.03  338  BIG SOUTH
 335  Army                    =  60.27    4   7   64.79( 358)    0   1  |    0   1  |   60.29  335 |   60.08  337 |   60.51  333 |   61.04  336  PATRIOT
 336  West Georgia            =  60.22    1   8   74.61(  83)    0   1  |    0   1  |   60.06  338 |   60.20  334 |   60.94  329 |   61.09  334  UAC
 337  UTSA                    =  60.20    4   7   67.37( 320)    0   0  |    0   1  |   60.64  328 |   59.40  342 |   59.81  339 |   62.04  317  AMERICAN
 338  Binghamton              =  60.10    5   5   66.04( 344)    0   0  |    0   0  |   60.18  336 |   60.17  335 |   59.62  342 |   61.42  331  AM. EAST
 339  Texas Southern          =  59.87    0  10   80.60(  15)    0   0  |    0   2  |   59.80  340 |   59.82  338 |   60.30  335 |   58.46  350  SWAC
 340  Alabama State           =  59.83    2   7   81.81(  11)    0   2  |    0   3  |   59.84  339 |   59.82  339 |   59.81  338 |   64.30  295  SWAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 341  Maine                   =  59.61    4   9   68.75( 281)    0   0  |    0   0  |   59.67  341 |   59.66  341 |   59.27  345 |   61.18  333  AM. EAST
 342  Mount St. Mary's        =  59.32    3   8   65.98( 345)    0   0  |    0   1  |   58.95  343 |   59.75  340 |   60.11  337 |   61.84  323  METRO
 343  UL Monroe               =  59.11    1  11   78.53(  31)    0   1  |    0   4  |   59.23  342 |   58.92  343 |   58.95  347 |   56.98  357  SUN BELT
 344  Niagara                 =  58.86    4   6   64.58( 361)    0   2  |    0   2  |   58.76  344 |   58.81  345 |   59.39  344 |   60.58  339  METRO
 345  Loyola Maryland         =  58.77    2   7   68.85( 273)    0   1  |    0   1  |   58.53  347 |   58.75  346 |   59.79  340 |   60.47  341  PATRIOT
 346  Norfolk State           =  58.71    1  11   73.95( 102)    0   0  |    0   1  |   58.46  349 |   58.86  344 |   59.46  343 |   59.36  344  MEAC
 347  Delaware State          =  58.69    3   8   66.15( 342)    0   1  |    0   1  |   58.73  345 |   58.75  347 |   58.44  349 |   57.07  356  MEAC
 348  South Carolina State    =  58.61    3   8   68.42( 294)    0   0  |    0   0  |   58.64  346 |   58.64  348 |   58.43  350 |   58.84  347  MEAC
 349  Jackson State           =  58.42    2   8   83.87(   8)    0   2  |    0   4  |   58.50  348 |   58.45  349 |   57.99  351 |   61.61  328  SWAC
 350  Eastern Illinois        =  58.40    1  10   77.82(  35)    0   2  |    0   4  |   58.27  350 |   58.32  350 |   59.08  346 |   59.23  346  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 351  North Carolina Central  =  58.03    0  11   77.00(  43)    0   1  |    0   1  |   58.07  351 |   58.07  351 |   57.78  354 |   54.79  361  MEAC
 352  UAlbany                 =  57.62    3  10   66.56( 336)    0   0  |    0   0  |   57.58  352 |   57.54  353 |   57.96  352 |   59.34  345  AM. EAST
 353  NJIT                    =  57.52    3  11   70.55( 216)    0   0  |    0   0  |   57.34  354 |   57.43  354 |   58.50  348 |   60.38  342  AM. EAST
 354  Western Illinois        =  57.51    1  11   70.63( 209)    0   0  |    0   2  |   57.54  353 |   57.56  352 |   57.28  355 |   53.42  364  OVC
 355  Coppin State            =  56.78    1  10   79.22(  26)    0   1  |    0   1  |   56.87  355 |   56.90  355 |   56.20  357 |   54.73  362  MEAC
 356  Holy Cross              =  56.64    1   9   67.18( 323)    0   0  |    0   0  |   56.42  356 |   56.51  356 |   57.79  353 |   57.70  353  PATRIOT
 357  Gardner-Webb            =  56.37    1   9   73.83( 104)    0   2  |    0   3  |   56.37  358 |   56.41  358 |   56.30  356 |   54.10  363  BIG SOUTH
 358  Mississippi Valley Stat =  56.25    0  10   86.54(   3)    0   2  |    0   3  |   56.38  357 |   56.45  357 |   55.34  359 |   50.64  365  SWAC
 359  Rider                   =  54.92    2  10   71.25( 192)    0   2  |    0   3  |   54.77  359 |   54.82  359 |   55.76  358 |   57.57  354  METRO
 360  Maryland Eastern Shore  =  54.46    0  13   76.70(  46)    0   0  |    0   1  |   54.46  360 |   54.80  360 |   53.87  363 |   55.73  359  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 16
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.92]       [  4.16]       [  3.36]
 361  Morgan State            =  54.44    2   8   65.31( 351)    0   0  |    0   0  |   54.34  361 |   54.59  361 |   54.57  360 |   56.92  358  MEAC
 362  Canisius                =  53.27    3   9   66.86( 331)    0   0  |    0   0  |   53.08  362 |   53.32  362 |   53.99  362 |   58.07  351  METRO
 363  Florida A&M             =  52.67    0  11   73.69( 112)    0   0  |    0   1  |   52.43  363 |   52.33  363 |   54.32  361 |   57.18  355  SWAC
 364  Alcorn State            =  50.44    0  12   81.42(  13)    0   2  |    0   4  |   50.16  364 |   50.77  364 |   51.05  364 |   55.63  360  SWAC
 365  Arkansas-Pine Bluff     =  47.08    0  12   84.87(   5)    0   2  |    0   7  |   46.42  365 |   47.75  365 |   48.63  365 |   58.75  348  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         86.74     16   Vanderbilt
   2  BIG 12                      86.49     16   Houston
   3  BIG TEN                     85.39     18   Illinois
   4  BIG EAST                    84.59     11   UConn
   5  ACC                         83.84     18   Duke
   6  PAC-12                      81.69      9   Utah State
   7  A10                         76.20     14   Saint Louis
   8  MOUNTAIN WEST               74.98     10   New Mexico
   9  WCC                         74.55     10   Saint Mary's
  10  AMERICAN                    73.36     13   Wichita State
  11  MVC                         72.62     11   Murray State
  12  CUSA                        71.43     10   Sam Houston
  13  MAC                         70.45     12   Akron
  14  BIG WEST                    69.79     12   UC Santa Barbara
  15  CAA                         69.48     13   UNC Wilmington
  16  IVY                         69.17      8   Pennsylvania
  17  BIG SKY                     68.44     11   Montana State
  18  SUN BELT                    68.39     14   Arkansas State
  19  SOUTHLAND                   68.28     12   McNeese
  20  SUMMIT                      67.62      8   St. Thomas
  21  SOCON                       67.39     11   Furman
  22  HORIZON                     66.34     12   Wright State
  23  BIG SOUTH                   66.19      9   High Point
  24  UAC                         66.19      9   Central Arkansas
  25  ATLANTIC SUN                65.09      8   Queens University
  26  OVC                         63.73      9   Tennessee State
  27  PATRIOT                     63.56     10   American University
  28  METRO                       62.76     13   Siena
  29  NEC                         61.98      9   Long Island University
  30  AM. EAST                    61.56      9   UMass Lowell
  31  SWAC                        58.67     12   Bethune-Cookman
  32  MEAC                        58.40      8   Howard
```
