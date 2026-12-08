# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-06. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 06 Sunday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 4.00 = 9.0 points. The chance of winning is about
NORMDIST(margin / 11.4): favoured by 9.0, the home team wins 79% of the time.

SCHEDL is the rating a team would need to expect to win exactly half of the games it has played,
given who each opponent was and where each game was played. Its rank is in parentheses, followed
by the team's won-lost record against the CURRENT top 25 and top 50 in this table.

PREDICTOR counts only the score margin.  GOLDEN_MEAN is a second fit on the scores, less swayed
by a single blowout.  RECENT gives later games more weight.  ELO_CHESS counts only who won.
The overall RATING blends PREDICTOR 60%, GOLDEN_MEAN 26%, RECENT 14%.
Early in the season every team leans on last season's rating; that pull is gone by its 25th game.
Each column has its own HOME ADVANTAGE, shown in brackets above it.

________________________________________________________________________________________________________________________________________
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
   1  Illinois                = 102.08    8   1   72.60( 156)    2   1  |    2   1  |  102.47    1 |  101.80    1 |  100.91    1 |   94.07    4  BIG TEN
   2  Houston                 =  96.95   10   0   73.43( 127)    2   0  |    2   0  |   97.06    2 |   97.08    2 |   96.26    2 |   95.43    1  BIG 12
   3  Duke                    =  95.58    7   2   76.30(  54)    2   2  |    2   2  |   95.70    3 |   95.29    3 |   95.60    3 |   94.48    2  ACC
   4  Vanderbilt              =  94.88   10   0   72.90( 144)    0   0  |    1   0  |   94.98    4 |   94.97    4 |   94.25    5 |   92.56    6  SEC
   5  Arizona                 =  94.13    8   2   80.98(  17)    1   2  |    3   2  |   94.10    5 |   94.10    5 |   94.35    4 |   94.14    3  BIG 12
   6  Kansas                  =  93.11    9   1   76.92(  46)    0   1  |    2   1  |   93.30    6 |   93.06    6 |   92.43    8 |   90.42   10  BIG 12
   7  St. John's              =  92.74    9   1   75.00(  74)    2   1  |    2   1  |   92.85    7 |   92.60    7 |   92.49    6 |   91.33    8  BIG EAST
   8  Miami                   =  92.53    9   2   69.65( 250)    1   1  |    3   2  |   92.72    9 |   92.12   10 |   92.46    7 |   87.49   23  ACC
   9  Utah State              =  92.52    8   1   69.67( 249)    0   0  |    1   0  |   92.73    8 |   92.36    9 |   91.93   10 |   87.06   25  PAC-12
  10  Florida                 =  92.34    8   2   79.57(  30)    1   2  |    3   2  |   92.37   10 |   92.37    8 |   92.15    9 |   93.34    5  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
  11  UConn                   =  91.77    5   3   82.77(  10)    1   3  |    2   3  |   91.85   11 |   91.84   12 |   91.28   12 |   89.68   11  BIG EAST
  12  Michigan                =  91.15    6   4   79.63(  29)    1   2  |    2   2  |   90.75   13 |   91.88   11 |   91.48   11 |   91.12    9  BIG TEN
  13  UCLA                    =  91.01    9   1   73.07( 139)    2   0  |    2   1  |   91.22   12 |   91.12   13 |   89.90   15 |   88.52   20  BIG TEN
  14  Iowa State              =  90.49    6   3   73.20( 135)    0   2  |    2   2  |   90.38   15 |   90.39   14 |   91.17   13 |   88.90   16  BIG 12
  15  Gonzaga                 =  90.49    5   3   80.19(  23)    0   1  |    2   2  |   90.65   14 |   90.30   15 |   90.16   14 |   87.55   22  PAC-12
  16  Texas Tech              =  90.11    7   1   72.80( 149)    1   1  |    2   1  |   90.21   16 |   90.17   16 |   89.54   17 |   89.43   12  BIG 12
  17  Michigan State          =  90.05    8   1   73.96( 103)    1   1  |    3   1  |   90.09   17 |   90.17   17 |   89.65   16 |   91.85    7  BIG TEN
  18  BYU                     =  89.73    8   1   74.25(  96)    0   0  |    1   1  |   89.75   20 |   89.84   18 |   89.46   18 |   88.52   19  BIG 12
  19  Texas                   =  89.66    9   0   68.63( 283)    1   0  |    3   0  |   89.80   18 |   89.79   19 |   88.81   22 |   89.28   14  SEC
  20  Texas A&M               =  89.51    9   1   69.95( 236)    0   0  |    3   0  |   89.80   19 |   89.04   23 |   89.13   20 |   86.17   28  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
  21  Virginia                =  89.47    9   1   72.43( 160)    0   0  |    2   0  |   89.58   21 |   89.50   20 |   88.96   21 |   88.78   18  ACC
  22  Iowa                    =  89.28    6   2   72.17( 171)    0   0  |    1   0  |   89.32   22 |   89.26   21 |   89.13   19 |   85.84   29  BIG TEN
  23  Nebraska                =  89.17    8   1   72.34( 166)    0   0  |    0   1  |   89.27   23 |   89.21   22 |   88.69   23 |   88.90   17  BIG TEN
  24  Louisville              =  88.37    7   3   81.47(  16)    3   2  |    3   2  |   88.32   24 |   88.55   24 |   88.27   24 |   89.17   15  ACC
  25  Tennessee               =  88.01    8   2   76.70(  49)    2   1  |    3   2  |   88.01   25 |   88.02   25 |   88.02   25 |   89.29   13  SEC
  26  Alabama                 =  87.64    6   3   77.40(  40)    0   2  |    0   3  |   87.63   26 |   87.81   26 |   87.35   27 |   87.26   24  SEC
  27  Auburn                  =  87.52    6   3   74.47(  91)    0   1  |    0   2  |   87.55   28 |   87.53   27 |   87.41   26 |   83.47   46  SEC
  28  USC                     =  87.18    9   1   74.36(  95)    0   1  |    0   1  |   87.62   27 |   86.73   32 |   86.12   31 |   84.39   38  BIG TEN
  29  Ole Miss                =  87.12    7   1   73.51( 123)    1   1  |    1   1  |   87.27   30 |   87.34   28 |   86.05   32 |   84.29   40  SEC
  30  Indiana                 =  87.04   10   0   68.65( 282)    0   0  |    1   0  |   87.11   31 |   87.06   29 |   86.74   28 |   88.19   21  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
  31  Oklahoma State          =  87.03    8   2   73.46( 125)    0   1  |    1   2  |   87.35   29 |   86.72   33 |   86.23   30 |   82.46   56  BIG 12
  32  West Virginia           =  86.64    7   2   75.37(  68)    0   2  |    2   2  |   86.76   32 |   86.75   30 |   85.91   35 |   84.38   39  BIG 12
  33  Saint Mary's            =  86.61    7   3   77.58(  38)    1   1  |    2   2  |   86.72   33 |   86.66   34 |   86.00   34 |   84.90   34  WCC
  34  LSU                     =  86.53   10   0   69.52( 258)    1   0  |    1   0  |   86.68   34 |   86.74   31 |   85.50   40 |   86.52   27  SEC
  35  TCU                     =  86.35    7   2   75.01(  73)    1   1  |    2   1  |   86.45   35 |   86.38   36 |   85.85   37 |   84.83   35  BIG 12
  36  Baylor                  =  86.31    6   3   74.82(  79)    0   2  |    1   3  |   86.42   37 |   86.48   35 |   85.53   39 |   83.40   47  BIG 12
  37  Arkansas                =  86.30    6   3   73.17( 137)    0   2  |    1   3  |   86.22   38 |   86.32   37 |   86.60   29 |   86.78   26  SEC
  38  Cincinnati              =  86.10    9   1   71.95( 178)    0   0  |    1   1  |   86.16   39 |   86.17   38 |   85.70   38 |   85.60   30  BIG 12
  39  Marquette               =  86.00    6   4   72.70( 153)    0   3  |    0   4  |   86.44   36 |   85.26   40 |   85.49   41 |   78.84   82  BIG EAST
  40  Ohio State              =  85.99    6   4   74.98(  76)    1   3  |    1   3  |   85.99   40 |   85.96   39 |   86.04   33 |   83.97   41  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
  41  Purdue                  =  85.29    4   6   76.05(  56)    0   3  |    0   3  |   85.26   42 |   85.06   42 |   85.86   36 |   82.22   58  BIG TEN
  42  Saint Louis             =  85.17    6   4   73.92( 105)    0   0  |    1   1  |   85.52   41 |   84.36   46 |   85.20   42 |   82.43   57  A10
  43  North Carolina          =  85.10    6   3   73.71( 112)    0   0  |    0   3  |   85.12   43 |   85.10   41 |   84.98   43 |   83.35   49  ACC
  44  San Diego State         =  85.02    7   2   74.15( 100)    0   2  |    0   2  |   85.08   44 |   85.04   43 |   84.73   44 |   83.48   45  PAC-12
  45  NC State                =  84.68    8   2   70.15( 229)    1   0  |    1   0  |   84.70   46 |   84.71   45 |   84.57   45 |   84.68   36  ACC
  46  Pittsburgh              =  84.61   10   0   73.77( 109)    0   0  |    1   0  |   84.75   45 |   84.71   44 |   83.82   46 |   84.60   37  ACC
  47  Florida State           =  84.07    8   2   67.19( 319)    0   2  |    0   2  |   84.14   48 |   84.15   47 |   83.66   48 |   81.56   61  ACC
  48  Missouri                =  83.68    7   3   66.32( 334)    0   1  |    1   3  |   84.18   47 |   83.12   51 |   82.58   57 |   80.28   72  SEC
  49  Minnesota               =  83.62    7   2   74.55(  89)    0   1  |    2   1  |   83.80   49 |   83.75   48 |   82.61   56 |   82.22   59  BIG TEN
  50  Georgia                 =  83.49    7   2   71.40( 191)    0   0  |    1   1  |   83.45   50 |   83.43   49 |   83.78   47 |   85.12   33  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
  51  Wichita State           =  83.31    8   1   73.71( 111)    0   0  |    0   1  |   83.38   51 |   83.25   50 |   83.14   51 |   83.38   48  AMERICAN
  52  Seton Hall              =  83.22    8   1   72.00( 176)    0   0  |    1   1  |   83.24   52 |   83.10   52 |   83.32   49 |   85.30   31  BIG EAST
  53  New Mexico              =  83.03    6   2   69.62( 252)    1   0  |    1   0  |   83.12   54 |   83.09   53 |   82.55   58 |   82.85   55  MOUNTAIN WEST
  54  Creighton               =  82.91    7   3   80.91(  18)    3   2  |    4   2  |   83.19   53 |   82.34   59 |   82.79   54 |   83.31   50  BIG EAST
  55  South Florida           =  82.84    6   3   69.36( 261)    0   0  |    1   0  |   82.84   55 |   82.77   54 |   82.96   52 |   80.54   68  AMERICAN
  56  Kentucky                =  82.74    6   3   73.62( 116)    1   1  |    1   2  |   82.67   56 |   82.60   55 |   83.29   50 |   85.18   32  SEC
  57  Wisconsin               =  82.60    6   3   71.61( 185)    0   0  |    0   1  |   82.56   57 |   82.49   57 |   82.94   53 |   83.54   44  BIG TEN
  58  VCU                     =  82.51    6   2   72.92( 143)    0   0  |    0   0  |   82.49   58 |   82.50   56 |   82.62   55 |   82.98   54  A10
  59  SMU                     =  82.30    8   2   68.16( 298)    0   1  |    0   2  |   82.37   59 |   82.09   64 |   82.41   60 |   83.97   42  ACC
  60  Wake Forest             =  82.30    7   3   70.95( 204)    0   1  |    0   2  |   82.31   61 |   82.30   61 |   82.25   62 |   80.40   71  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
  61  Villanova               =  82.28    7   3   72.96( 141)    1   1  |    1   2  |   82.24   63 |   82.31   60 |   82.42   59 |   83.92   43  BIG EAST
  62  Virginia Tech           =  82.28    7   3   73.94( 104)    1   0  |    1   3  |   82.35   60 |   82.47   58 |   81.61   65 |   81.76   60  ACC
  63  DePaul                  =  82.17    7   2   70.90( 209)    0   0  |    1   1  |   82.29   62 |   82.30   62 |   81.38   68 |   79.91   77  BIG EAST
  64  Grand Canyon            =  82.11    8   1   69.51( 259)    0   0  |    1   1  |   82.20   64 |   82.07   65 |   81.78   63 |   83.20   52  MOUNTAIN WEST
  65  Santa Clara             =  82.02    8   3   73.30( 131)    0   0  |    0   0  |   81.97   67 |   81.99   67 |   82.31   61 |   83.11   53  WCC
  66  Nevada                  =  81.93    6   2   73.82( 107)    0   0  |    1   0  |   81.98   66 |   81.99   66 |   81.64   64 |   80.94   63  MOUNTAIN WEST
  67  Xavier                  =  81.87    7   3   72.35( 165)    1   2  |    1   3  |   82.01   65 |   82.09   63 |   80.86   73 |   79.78   78  BIG EAST
  68  George Washington       =  81.68    7   2   63.76( 363)    0   0  |    0   0  |   81.90   68 |   81.36   71 |   81.38   67 |   77.28   97  A10
  69  Wyoming                 =  81.61    7   2   70.63( 216)    0   0  |    0   1  |   81.78   69 |   81.47   68 |   81.16   70 |   78.52   84  MOUNTAIN WEST
  70  High Point              =  81.46   10   0   67.52( 313)    0   0  |    1   0  |   81.52   70 |   81.46   69 |   81.21   69 |   83.22   51  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
  71  California              =  81.31    6   3   75.32(  69)    0   2  |    1   3  |   81.36   72 |   81.30   72 |   81.16   71 |   80.99   62  ACC
  72  Notre Dame              =  81.28    8   3   73.26( 134)    0   2  |    1   3  |   81.40   71 |   81.39   70 |   80.52   75 |   80.83   64  ACC
  73  Boise State             =  80.99    6   3   73.52( 122)    0   1  |    0   1  |   80.96   73 |   81.15   73 |   80.86   72 |   80.26   73  PAC-12
  74  UCF                     =  80.95    7   3   70.45( 219)    0   1  |    1   1  |   80.86   75 |   80.89   75 |   81.44   66 |   80.77   66  BIG 12
  75  Murray State            =  80.80    9   1   67.29( 315)    0   0  |    0   1  |   80.91   74 |   80.94   74 |   80.03   78 |   79.15   80  MVC
  76  Butler                  =  80.73    6   4   70.20( 227)    0   1  |    0   3  |   80.77   76 |   80.81   76 |   80.41   76 |   77.92   90  BIG EAST
  77  Oregon                  =  80.57    4   5   78.81(  33)    0   3  |    0   4  |   80.69   77 |   80.66   77 |   79.86   82 |   76.93  101  BIG TEN
  78  Providence              =  80.29    6   4   74.77(  81)    0   3  |    0   3  |   80.34   78 |   80.35   78 |   79.99   79 |   80.04   76  BIG EAST
  79  Stanford                =  80.29    7   4   72.23( 169)    0   1  |    0   2  |   80.26   80 |   80.19   80 |   80.61   74 |   79.22   79  ACC
  80  Colorado                =  80.28    5   4   74.19(  98)    0   0  |    0   1  |   80.27   79 |   80.27   79 |   80.36   77 |   78.06   89  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
  81  Arizona State           =  80.08    7   2   68.58( 285)    0   0  |    0   1  |   80.07   82 |   80.17   81 |   79.98   80 |   80.56   67  BIG 12
  82  Mississippi State       =  79.98    6   3   73.59( 117)    0   0  |    0   0  |   80.13   81 |   80.12   82 |   79.04   89 |   77.82   91  SEC
  83  Tulsa                   =  79.74    5   3   70.72( 212)    0   0  |    0   0  |   79.69   85 |   79.71   84 |   79.97   81 |   78.59   83  AMERICAN
  84  Syracuse                =  79.69    6   2   68.43( 291)    0   1  |    0   2  |   79.95   83 |   79.15   89 |   79.56   83 |   80.17   74  ACC
  85  Memphis                 =  79.58    7   3   80.51(  20)    2   1  |    2   2  |   79.80   84 |   79.53   86 |   78.74   92 |   80.47   69  AMERICAN
  86  Davidson                =  79.54    8   2   69.90( 239)    0   0  |    0   0  |   79.61   86 |   79.43   87 |   79.46   85 |   77.46   94  A10
  87  Rutgers                 =  79.42    5   3   70.22( 224)    0   1  |    0   2  |   79.54   87 |   79.54   85 |   78.65   93 |   76.11  107  BIG TEN
  88  South Carolina          =  79.35    8   1   67.65( 309)    0   0  |    1   1  |   79.41   88 |   79.34   88 |   79.09   88 |   80.81   65  SEC
  89  Washington              =  79.13    5   4   73.70( 113)    0   1  |    0   2  |   79.09   90 |   79.04   91 |   79.47   84 |   80.09   75  BIG TEN
  90  Georgetown              =  79.01    7   2   67.59( 312)    0   2  |    0   2  |   79.02   91 |   79.07   90 |   78.88   91 |   80.46   70  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
  91  Oregon State            =  78.90   10   0   65.43( 348)    0   0  |    0   0  |   79.11   89 |   79.02   92 |   77.76   97 |   78.49   85  PAC-12
  92  Seattle U               =  78.87    7   3   68.48( 290)    0   0  |    0   0  |   78.49   94 |   79.71   83 |   78.90   90 |   75.14  118  WCC
  93  Clemson                 =  78.61    5   5   70.05( 232)    0   0  |    0   2  |   78.52   93 |   78.54   93 |   79.15   87 |   78.41   87  ACC
  94  Maryland                =  78.42    5   5   75.89(  59)    0   2  |    1   3  |   78.63   92 |   78.11   98 |   78.08   94 |   75.67  111  BIG TEN
  95  Oklahoma                =  78.38    5   4   68.57( 286)    0   0  |    1   1  |   78.22   98 |   78.32   95 |   79.21   86 |   78.92   81  SEC
  96  Texas State             =  78.24   10   1   67.62( 310)    0   1  |    0   1  |   78.43   95 |   78.30   96 |   77.37  101 |   75.66  112  PAC-12
  97  George Mason            =  78.19    7   2   64.42( 358)    0   0  |    0   0  |   78.22   97 |   78.20   97 |   78.03   95 |   76.63  103  A10
  98  Wright State            =  78.15    6   3   72.12( 172)    0   0  |    0   0  |   78.33   96 |   78.34   94 |   77.02  103 |   75.27  115  HORIZON
  99  McNeese                 =  77.87    3   2   72.82( 148)    0   0  |    0   0  |   77.82   99 |   77.92   99 |   77.97   96 |   78.36   88  SOUTHLAND
 100  Akron                   =  77.28    4   3   68.81( 278)    0   0  |    0   0  |   77.24  101 |   77.20  102 |   77.63   98 |   76.08  108  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 101  Colorado State          =  77.28    6   4   73.73( 110)    0   1  |    0   1  |   77.16  102 |   77.50  100 |   77.40  100 |   77.49   93  PAC-12
 102  UC Santa Barbara        =  77.18    6   1   67.21( 316)    0   0  |    0   0  |   77.33  100 |   77.28  101 |   76.40  107 |   75.15  116  BIG WEST
 103  Illinois State          =  77.14    3   5   75.54(  64)    0   0  |    0   2  |   77.14  103 |   77.18  103 |   77.05  102 |   74.72  124  MVC
 104  Dayton                  =  76.96    5   5   70.41( 220)    0   0  |    0   2  |   76.78  105 |   77.05  104 |   77.54   99 |   75.56  113  A10
 105  Boston College          =  76.83    8   2   67.78( 306)    0   0  |    0   2  |   76.90  104 |   76.91  105 |   76.41  106 |   77.16  100  ACC
 106  St. Bonaventure         =  76.70    8   1   67.88( 304)    0   0  |    0   0  |   76.77  106 |   76.73  106 |   76.31  108 |   77.37   95  A10
 107  Miami (OH)              =  76.68    6   1   68.28( 295)    0   0  |    0   0  |   76.72  107 |   76.68  108 |   76.54  105 |   78.47   86  MAC
 108  Penn State              =  76.62    7   2   64.42( 356)    0   0  |    0   1  |   76.70  108 |   76.68  107 |   76.19  109 |   75.90  109  BIG TEN
 109  UNLV                    =  76.57    6   4   75.87(  60)    0   1  |    0   3  |   76.57  109 |   76.56  109 |   76.62  104 |   77.57   92  MOUNTAIN WEST
 110  Sam Houston             =  76.31    2   5   83.35(   8)    0   1  |    0   2  |   76.44  110 |   76.20  110 |   75.95  111 |   74.33  127  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 111  Rhode Island            =  76.06    8   1   64.42( 357)    0   0  |    0   0  |   76.14  111 |   76.12  111 |   75.62  112 |   76.43  104  A10
 112  UC Irvine               =  75.99    4   3   72.19( 170)    0   0  |    0   0  |   75.98  112 |   76.04  112 |   75.98  110 |   74.77  123  BIG WEST
 113  Utah Valley             =  75.32    5   3   71.00( 203)    0   0  |    0   0  |   75.26  114 |   75.49  113 |   75.26  115 |   76.30  105  BIG WEST
 114  Stephen F. Austin       =  75.32    5   2   70.65( 215)    0   0  |    0   0  |   75.28  113 |   75.29  114 |   75.51  113 |   77.35   96  SOUTHLAND
 115  UNC Wilmington          =  75.23    8   1   68.98( 275)    0   0  |    0   0  |   75.23  115 |   75.27  115 |   75.20  116 |   77.25   98  CAA
 116  Northwestern            =  75.15    5   5   72.36( 164)    0   1  |    0   1  |   75.06  116 |   75.24  116 |   75.37  114 |   77.17   99  BIG TEN
 117  Saint Joseph's          =  74.95    6   2   69.58( 255)    0   0  |    0   0  |   74.93  119 |   74.92  118 |   75.08  118 |   76.67  102  A10
 118  Kansas State            =  74.93    3   6   77.86(  36)    0   2  |    0   3  |   75.04  118 |   74.65  120 |   74.97  119 |   74.90  121  BIG 12
 119  Western Kentucky        =  74.90    4   4   76.31(  53)    0   1  |    0   1  |   75.04  117 |   74.93  117 |   74.23  123 |   73.59  139  CUSA
 120  Montana State           =  74.69    3   5   77.52(  39)    0   2  |    0   2  |   74.72  120 |   74.91  119 |   74.14  125 |   72.83  147  BIG SKY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 121  Belmont                 =  74.65    4   4   71.30( 194)    0   0  |    0   0  |   74.56  122 |   74.57  122 |   75.16  117 |   76.18  106  MVC
 122  Charlotte               =  74.59    8   2   69.70( 248)    0   0  |    0   0  |   74.66  121 |   74.65  121 |   74.18  124 |   75.89  110  AMERICAN
 123  Pacific                 =  74.41    5   4   70.71( 213)    0   0  |    0   0  |   74.39  123 |   74.42  123 |   74.48  121 |   74.30  129  WCC
 124  Florida Atlantic        =  74.30    5   3   71.47( 187)    0   0  |    0   0  |   74.26  124 |   74.25  124 |   74.59  120 |   75.14  117  AMERICAN
 125  Washington State        =  74.14    3   7   76.77(  48)    0   1  |    0   1  |   74.17  125 |   74.13  125 |   74.01  126 |   71.50  162  PAC-12
 126  North Texas             =  73.96    6   3   70.52( 218)    0   0  |    0   0  |   73.95  126 |   74.00  126 |   73.95  127 |   75.09  120  AMERICAN
 127  Utah                    =  73.87    4   4   71.30( 195)    0   0  |    0   1  |   73.78  127 |   73.84  127 |   74.28  122 |   74.31  128  BIG 12
 128  Liberty                 =  73.69    4   4   73.38( 129)    0   0  |    0   0  |   73.67  128 |   73.64  128 |   73.87  128 |   73.83  135  CUSA
 129  Southern Illinois       =  73.36    3   5   69.84( 244)    0   0  |    0   0  |   73.32  132 |   73.30  130 |   73.68  129 |   70.83  178  MVC
 130  San Diego               =  73.35    7   2   70.21( 226)    0   0  |    0   0  |   73.44  129 |   73.31  129 |   73.05  137 |   74.09  132  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 131  St. Thomas              =  73.32    4   7   69.85( 243)    0   0  |    0   1  |   73.41  130 |   73.08  136 |   73.37  133 |   69.71  203  SUMMIT
 132  Richmond                =  73.27    6   4   71.25( 197)    0   0  |    0   0  |   73.40  131 |   73.21  132 |   72.84  139 |   73.58  140  A10
 133  UIC                     =  73.20    5   3   66.17( 339)    0   0  |    0   1  |   73.18  134 |   73.15  135 |   73.43  131 |   74.52  125  MVC
 134  Fordham                 =  73.16    7   2   67.21( 317)    0   1  |    0   1  |   73.15  135 |   73.23  131 |   73.06  136 |   74.83  122  A10
 135  Furman                  =  73.11    7   2   68.62( 284)    0   0  |    0   0  |   73.18  133 |   73.18  133 |   72.72  140 |   73.69  137  SOCON
 136  Kennesaw State          =  73.05    5   3   66.81( 326)    0   0  |    0   1  |   73.09  136 |   72.81  139 |   73.34  134 |   72.76  148  CUSA
 137  Portland State          =  73.04    5   4   75.04(  72)    0   0  |    0   1  |   72.95  137 |   73.17  134 |   73.15  135 |   74.06  133  BIG SKY
 138  Hawai'i                 =  72.93    4   3   70.77( 210)    0   0  |    0   0  |   72.81  138 |   72.88  138 |   73.50  130 |   74.25  130  MOUNTAIN WEST
 139  UAB                     =  72.88    5   4   69.54( 256)    0   0  |    0   0  |   72.81  139 |   72.78  140 |   73.39  132 |   73.57  141  AMERICAN
 140  Arkansas State          =  72.80    8   2   66.18( 338)    0   0  |    0   1  |   72.69  143 |   72.92  137 |   73.04  138 |   75.36  114  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 141  App State               =  72.71    5   4   75.85(  61)    0   0  |    0   1  |   72.78  140 |   72.78  141 |   72.30  150 |   73.64  138  SUN BELT
 142  Marshall                =  72.66    5   5   69.23( 267)    0   0  |    0   2  |   72.75  142 |   72.75  143 |   72.14  151 |   70.37  188  SUN BELT
 143  Towson                  =  72.64    5   4   69.32( 262)    0   0  |    0   0  |   72.59  145 |   72.76  142 |   72.66  143 |   72.10  157  CAA
 144  Tennessee Tech          =  72.57    7   2   70.73( 211)    0   0  |    0   1  |   72.75  141 |   72.53  145 |   71.87  157 |   70.58  183  SOCON
 145  Duquesne                =  72.53    5   3   67.07( 322)    0   0  |    0   0  |   72.53  146 |   72.51  146 |   72.57  144 |   73.32  143  A10
 146  William & Mary          =  72.51    4   3   71.89( 179)    0   1  |    0   1  |   72.46  148 |   72.63  144 |   72.51  145 |   73.52  142  CAA
 147  Columbia                =  72.45    6   3   66.70( 329)    0   1  |    0   1  |   72.63  144 |   72.06  153 |   72.41  147 |   72.00  158  IVY
 148  Cal State Fullerton     =  72.41    4   3   72.45( 159)    0   1  |    0   2  |   72.48  147 |   72.40  147 |   72.13  152 |   72.41  155  BIG WEST
 149  Yale                    =  72.28    5   5   73.20( 136)    0   0  |    0   1  |   72.21  150 |   72.22  149 |   72.66  142 |   75.11  119  IVY
 150  Central Arkansas        =  72.22    3   4   82.04(  13)    0   1  |    0   4  |   72.31  149 |   72.21  150 |   71.86  158 |   72.90  146  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 151  Fresno State            =  72.19    6   3   67.95( 303)    0   0  |    0   0  |   72.10  152 |   72.13  151 |   72.68  141 |   74.47  126  PAC-12
 152  Siena                   =  72.17    7   3   70.15( 228)    0   1  |    0   1  |   72.10  153 |   72.26  148 |   72.34  148 |   73.70  136  METRO
 153  UT Martin               =  72.07    4   4   73.31( 130)    0   0  |    0   0  |   72.17  151 |   72.07  152 |   71.65  163 |   70.32  190  OVC
 154  Valparaiso              =  72.00    4   4   72.27( 168)    0   0  |    1   0  |   72.03  155 |   72.02  154 |   71.81  159 |   72.57  152  MVC
 155  James Madison           =  71.95    5   4   70.31( 223)    0   0  |    0   0  |   72.09  154 |   71.92  155 |   71.43  166 |   70.88  177  SUN BELT
 156  UT Rio Grande Valley    =  71.89    4   3   71.47( 188)    0   0  |    0   0  |   71.82  157 |   71.81  157 |   72.32  149 |   73.85  134  SOUTHLAND
 157  Loyola Marymount        =  71.86    4   5   68.21( 296)    0   0  |    0   0  |   71.83  156 |   71.81  158 |   72.10  153 |   70.52  186  WCC
 158  Pennsylvania            =  71.80    5   4   69.87( 242)    0   1  |    0   1  |   71.76  158 |   71.78  160 |   72.02  154 |   72.60  151  IVY
 159  San Francisco           =  71.80    6   4   67.79( 305)    0   0  |    0   0  |   71.76  159 |   71.82  156 |   71.94  156 |   73.27  144  WCC
 160  Northern Iowa           =  71.67    3   6   74.41(  93)    0   2  |    0   2  |   71.48  164 |   71.65  161 |   72.51  146 |   74.19  131  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 161  Texas A&M-Corpus Christ =  71.59    2   5   77.05(  45)    0   0  |    0   1  |   71.56  162 |   71.54  164 |   71.79  160 |   70.17  195  SOUTHLAND
 162  Toledo                  =  71.50    4   5   73.54( 119)    0   1  |    0   1  |   71.47  165 |   71.60  163 |   71.47  164 |   72.71  149  MAC
 163  Rice                    =  71.49    6   3   72.88( 146)    0   0  |    0   0  |   71.51  163 |   71.46  165 |   71.44  165 |   73.11  145  AMERICAN
 164  Old Dominion            =  71.48    7   2   67.95( 302)    0   1  |    0   1  |   71.58  161 |   71.60  162 |   70.84  179 |   72.43  154  SUN BELT
 165  Kent State              =  71.47    4   3   71.98( 177)    0   0  |    0   0  |   71.20  172 |   71.78  159 |   72.01  155 |   72.68  150  MAC
 166  Lamar                   =  71.37    3   3   65.73( 344)    0   0  |    0   0  |   71.61  160 |   71.01  173 |   71.04  172 |   67.86  238  SOUTHLAND
 167  Cornell                 =  71.33    4   4   69.60( 253)    0   0  |    0   0  |   71.29  167 |   71.16  171 |   71.79  161 |   70.95  176  IVY
 168  Tennessee State         =  71.29    2   4   80.34(  22)    0   1  |    0   2  |   71.24  168 |   71.21  170 |   71.66  162 |   70.16  196  OVC
 169  South Dakota State      =  71.25    4   4   69.84( 245)    0   0  |    0   0  |   71.30  166 |   71.27  166 |   71.02  173 |   70.52  185  SUMMIT
 170  UT Arlington            =  71.24    4   3   71.09( 201)    0   0  |    0   0  |   71.23  169 |   71.27  167 |   71.21  168 |   72.49  153  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 171  Georgia Tech            =  71.22    6   4   64.92( 351)    0   0  |    0   1  |   71.21  171 |   71.25  168 |   71.25  167 |   71.86  160  ACC
 172  Charleston              =  71.19    4   4   71.35( 192)    0   0  |    0   0  |   71.23  170 |   71.22  169 |   70.95  174 |   71.45  163  CAA
 173  San José State          =  70.95    5   4   69.07( 270)    0   0  |    0   0  |   71.02  174 |   70.79  176 |   70.93  175 |   70.55  184  MOUNTAIN WEST
 174  Cal State Northridge    =  70.88    3   4   72.08( 174)    0   0  |    0   0  |   70.85  176 |   70.81  175 |   71.10  169 |   70.42  187  BIG WEST
 175  Loyola Chicago          =  70.87    4   4   70.91( 207)    0   0  |    0   0  |   71.06  173 |   70.78  177 |   70.21  186 |   68.75  221  A10
 176  Colgate                 =  70.86    4   4   74.23(  97)    0   1  |    0   1  |   71.02  175 |   70.37  182 |   71.08  170 |   70.11  197  PATRIOT
 177  Bowling Green           =  70.74    5   4   67.10( 320)    0   0  |    0   1  |   70.62  177 |   70.94  174 |   70.89  177 |   71.42  164  MAC
 178  Hofstra                 =  70.71    2   7   74.85(  78)    0   0  |    0   2  |   70.46  180 |   71.09  172 |   71.07  171 |   71.03  171  CAA
 179  Drake                   =  70.63    4   5   69.80( 247)    0   1  |    0   1  |   70.56  178 |   70.65  178 |   70.90  176 |   69.96  200  MVC
 180  Princeton               =  70.49    6   4   72.10( 173)    0   0  |    0   0  |   70.51  179 |   70.54  179 |   70.29  184 |   71.01  173  IVY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 181  Middle Tennessee        =  70.43    5   4   70.91( 208)    0   1  |    0   1  |   70.38  182 |   70.36  184 |   70.81  180 |   72.31  156  CUSA
 182  Temple                  =  70.42    3   6   71.18( 198)    0   0  |    0   0  |   70.28  184 |   70.52  180 |   70.85  178 |   70.18  193  AMERICAN
 183  Ohio                    =  70.40    5   3   69.60( 254)    0   0  |    0   1  |   70.44  181 |   70.44  181 |   70.15  187 |   70.80  179  MAC
 184  Louisiana Tech          =  70.34    5   4   69.82( 246)    0   0  |    0   1  |   70.29  183 |   70.36  183 |   70.51  182 |   70.97  175  SUN BELT
 185  Idaho                   =  70.25    1   6   74.41(  94)    0   0  |    0   0  |   70.16  186 |   70.20  186 |   70.70  181 |   68.85  220  BIG SKY
 186  East Tennessee State    =  70.20    4   4   69.53( 257)    0   0  |    0   1  |   70.22  185 |   70.22  185 |   70.09  190 |   71.16  167  SOCON
 187  Campbell                =  70.20    4   5   72.39( 163)    0   0  |    0   1  |   70.14  187 |   70.18  187 |   70.47  183 |   70.67  180  CAA
 188  Howard                  =  70.01    5   4   69.01( 273)    0   0  |    0   0  |   69.98  189 |   70.02  189 |   70.10  189 |   71.11  170  MEAC
 189  UTEP                    =  70.00    6   3   66.64( 331)    0   0  |    0   0  |   70.04  188 |   70.09  188 |   69.67  194 |   69.73  202  MOUNTAIN WEST
 190  Samford                 =  69.99    4   3   73.12( 138)    0   0  |    0   0  |   69.97  190 |   69.96  190 |   70.12  188 |   71.36  165  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 191  Mercer                  =  69.81    4   5   74.65(  87)    0   0  |    0   1  |   69.79  193 |   69.80  193 |   69.93  191 |   70.99  174  SOCON
 192  Massachusetts           =  69.80    4   4   68.72( 280)    0   0  |    0   0  |   69.87  192 |   69.83  192 |   69.47  198 |   69.57  208  MAC
 193  Western Michigan        =  69.78    5   2   68.34( 294)    0   0  |    0   0  |   69.92  191 |   69.89  191 |   68.98  208 |   69.60  207  MAC
 194  Merrimack               =  69.71    4   6   69.87( 241)    0   1  |    0   1  |   69.61  194 |   69.65  194 |   70.26  185 |   68.65  223  METRO
 195  Florida International   =  69.55    5   3   67.09( 321)    0   0  |    0   0  |   69.54  195 |   69.56  195 |   69.58  197 |   71.13  168  CUSA
 196  Stony Brook             =  69.52    5   2   66.21( 337)    0   0  |    0   0  |   69.50  196 |   69.50  196 |   69.60  196 |   70.34  189  CAA
 197  Elon                    =  69.19    4   5   73.52( 120)    0   0  |    0   1  |   69.28  198 |   69.20  198 |   68.78  211 |   68.89  219  CAA
 198  Delaware                =  69.19    4   4   72.88( 145)    0   1  |    0   1  |   69.23  199 |   69.16  201 |   69.07  203 |   68.58  227  CUSA
 199  Northern Illinois       =  69.19    7   3   72.63( 155)    0   0  |    0   1  |   69.37  197 |   69.12  202 |   68.53  219 |   69.61  206  HORIZON
 200  Portland                =  69.18    3   5   73.91( 106)    0   0  |    0   0  |   69.13  201 |   69.19  199 |   69.38  199 |   70.31  191  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 201  Radford                 =  69.15    3   6   73.66( 115)    0   1  |    0   1  |   69.18  200 |   69.18  200 |   69.00  207 |   67.10  251  BIG SOUTH
 202  New Mexico State        =  69.15    1   7   75.24(  70)    0   1  |    0   2  |   69.08  202 |   69.05  204 |   69.65  195 |   67.00  253  CUSA
 203  Denver                  =  68.99    1   7   75.57(  63)    0   1  |    0   1  |   69.02  203 |   68.95  205 |   68.89  209 |   65.33  280  WCC
 204  North Dakota State      =  68.98    2   9   74.50(  90)    0   0  |    0   1  |   68.82  207 |   68.86  209 |   69.86  192 |   68.44  229  SUMMIT
 205  UC San Diego            =  68.90    3   5   71.82( 180)    0   1  |    0   1  |   68.80  209 |   68.89  208 |   69.34  200 |   71.30  166  BIG WEST
 206  Florida Gulf Coast      =  68.86    2   6   74.70(  86)    0   0  |    0   1  |   68.91  204 |   68.91  207 |   68.50  220 |   66.56  262  ATLANTIC SUN
 207  Austin Peay             =  68.81    0   6   77.31(  43)    0   0  |    0   0  |   68.84  206 |   68.78  211 |   68.76  212 |   67.49  245  UAC
 208  Queens University       =  68.81    5   5   76.04(  57)    0   2  |    0   4  |   68.62  215 |   69.12  203 |   69.06  204 |   71.98  159  ATLANTIC SUN
 209  Monmouth                =  68.79    1   8   79.79(  27)    0   1  |    0   3  |   68.81  208 |   68.75  212 |   68.78  210 |   68.08  234  CAA
 210  UC Davis                =  68.79    5   4   65.70( 345)    0   0  |    0   0  |   68.70  212 |   68.73  214 |   69.27  201 |   69.46  209  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 211  Pepperdine              =  68.78    4   4   68.57( 287)    0   0  |    0   0  |   68.87  205 |   68.78  210 |   68.38  225 |   67.28  247  WCC
 212  Buffalo                 =  68.77    2   5   74.71(  85)    0   0  |    0   1  |   68.72  211 |   68.74  213 |   69.02  205 |   68.63  224  MAC
 213  Troy                    =  68.69    4   6   71.50( 186)    0   0  |    0   2  |   68.64  214 |   68.64  216 |   69.01  206 |   70.18  194  SUN BELT
 214  Western Carolina        =  68.68    2   5   76.27(  55)    0   0  |    0   1  |   68.69  213 |   68.69  215 |   68.60  216 |   67.68  241  SOCON
 215  Bradley                 =  68.67    2   6   70.94( 205)    0   0  |    0   0  |   68.58  217 |   68.56  218 |   69.23  202 |   69.64  205  MVC
 216  South Alabama           =  68.65    6   5   69.06( 271)    0   0  |    0   0  |   68.51  219 |   68.91  206 |   68.74  213 |   70.65  181  SUN BELT
 217  Eastern Michigan        =  68.64    5   3   68.88( 276)    0   0  |    0   0  |   68.74  210 |   68.43  221 |   68.60  215 |   70.01  198  MAC
 218  Montana                 =  68.63    2   5   79.81(  26)    0   1  |    0   1  |   68.36  221 |   69.25  197 |   68.64  214 |   70.59  182  BIG SKY
 219  Cal Poly                =  68.58    2   5   79.16(  32)    0   1  |    0   1  |   68.58  216 |   68.58  217 |   68.56  218 |   69.22  211  BIG WEST
 220  American University     =  68.48    5   5   72.87( 147)    0   0  |    0   1  |   68.53  218 |   68.52  219 |   68.21  228 |   69.17  212  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 221  Boston University       =  68.45    6   3   69.10( 269)    0   0  |    0   0  |   68.51  220 |   68.50  220 |   68.15  229 |   69.97  199  PATRIOT
 222  Long Beach State        =  68.31    4   5   74.91(  77)    0   1  |    0   1  |   68.27  222 |   68.33  222 |   68.45  222 |   70.24  192  BIG WEST
 223  Youngstown State        =  68.28    5   4   72.65( 154)    0   0  |    0   2  |   68.23  223 |   68.30  223 |   68.45  223 |   71.77  161  HORIZON
 224  Idaho State             =  68.09    2   6   77.37(  41)    0   1  |    0   1  |   68.02  225 |   68.06  227 |   68.46  221 |   67.14  250  BIG SKY
 225  Green Bay               =  68.08    3   6   73.39( 128)    0   0  |    0   2  |   68.09  224 |   68.12  225 |   67.97  231 |   67.86  236  HORIZON
 226  Harvard                 =  68.05    1   8   72.29( 167)    0   1  |    0   1  |   68.01  226 |   67.97  230 |   68.39  224 |   66.08  268  IVY
 227  Tarleton State          =  68.01    3   4   73.81( 108)    0   0  |    0   2  |   67.92  228 |   68.07  226 |   68.27  227 |   69.44  210  UAC
 228  Utah Tech               =  68.00    2   6   79.24(  31)    0   1  |    0   1  |   67.88  230 |   67.93  231 |   68.59  217 |   69.06  216  BIG SKY
 229  California Baptist      =  67.97    4   5   67.70( 308)    0   0  |    0   0  |   67.43  238 |   68.29  224 |   69.69  193 |   71.01  172  BIG WEST
 230  La Salle                =  67.88    5   4   67.75( 307)    0   1  |    0   1  |   67.80  231 |   67.82  233 |   68.33  226 |   69.69  204  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 231  UMass Lowell            =  67.88    5   5   72.43( 161)    0   0  |    0   1  |   67.97  227 |   67.97  229 |   67.30  240 |   66.81  259  AM. EAST
 232  Eastern Washington      =  67.79    1   8   80.03(  25)    0   0  |    0   0  |   67.69  234 |   68.02  228 |   67.77  233 |   69.06  215  BIG SKY
 233  Chattanooga             =  67.75    4   4   69.02( 272)    0   1  |    0   1  |   67.89  229 |   67.90  232 |   66.92  247 |   66.01  271  SOCON
 234  Northeastern            =  67.75    4   6   72.94( 142)    0   1  |    0   1  |   67.74  233 |   67.75  234 |   67.77  234 |   67.19  249  CAA
 235  Tulane                  =  67.69    4   6   66.78( 327)    0   0  |    0   0  |   67.68  235 |   67.64  237 |   67.82  232 |   66.20  265  AMERICAN
 236  Drexel                  =  67.68    4   5   70.02( 233)    0   1  |    0   1  |   67.67  236 |   67.68  236 |   67.72  235 |   69.08  214  CAA
 237  Bethune-Cookman         =  67.66    0   8   82.28(  11)    0   1  |    0   2  |   67.76  232 |   67.69  235 |   67.22  241 |   63.63  301  SWAC
 238  Houston Christian       =  67.58    5   2   64.30( 359)    0   0  |    0   0  |   67.63  237 |   67.59  238 |   67.35  238 |   67.24  248  SOUTHLAND
 239  Jacksonville State      =  67.41    4   6   69.92( 237)    0   1  |    0   1  |   67.37  239 |   67.44  240 |   67.50  237 |   68.53  228  CUSA
 240  Oral Roberts            =  67.39    3   4   77.08(  44)    0   0  |    0   1  |   67.37  240 |   67.47  239 |   67.34  239 |   67.79  240  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 241  East Carolina           =  67.26    4   5   66.24( 335)    0   0  |    0   0  |   67.28  241 |   67.26  241 |   67.21  242 |   66.22  264  AMERICAN
 242  Indiana State           =  67.16    3   5   66.54( 333)    0   0  |    0   0  |   67.09  243 |   67.09  242 |   67.56  236 |   66.89  258  MVC
 243  Lipscomb                =  67.01    3   7   76.04(  58)    0   1  |    0   4  |   67.02  244 |   66.99  243 |   67.03  244 |   68.18  232  ATLANTIC SUN
 244  Northern Arizona        =  67.01    2   6   78.25(  35)    0   1  |    0   1  |   67.10  242 |   66.97  244 |   66.70  255 |   65.13  281  BIG SKY
 245  Northern Colorado       =  66.98    3   5   71.68( 183)    0   1  |    0   1  |   66.76  250 |   66.91  246 |   68.08  230 |   71.12  169  BIG SKY
 246  Georgia State           =  66.83    3   6   68.14( 299)    0   0  |    0   0  |   66.89  245 |   66.92  245 |   66.42  263 |   63.21  310  SUN BELT
 247  UC Riverside            =  66.81    2   5   72.43( 162)    0   0  |    0   0  |   66.82  248 |   66.87  247 |   66.64  256 |   66.27  263  BIG WEST
 248  Evansville              =  66.80    4   4   69.89( 240)    0   0  |    0   1  |   66.85  246 |   66.72  249 |   66.73  253 |   66.93  255  MVC
 249  Charleston Southern     =  66.78    4   6   69.27( 265)    0   0  |    0   0  |   66.77  249 |   66.76  248 |   66.88  250 |   66.90  257  BIG SOUTH
 250  North Carolina A&T      =  66.77    4   2   62.19( 364)    0   0  |    0   0  |   66.84  247 |   66.51  256 |   66.94  245 |   66.09  267  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 251  North Dakota            =  66.65    5   4   70.22( 225)    0   0  |    0   1  |   66.55  252 |   66.68  252 |   67.07  243 |   68.89  218  SUMMIT
 252  Central Michigan        =  66.59    3   5   74.75(  83)    0   0  |    0   1  |   66.64  251 |   66.71  250 |   66.21  265 |   67.62  243  MAC
 253  Longwood                =  66.53    5   4   69.17( 268)    0   0  |    0   0  |   66.52  253 |   66.52  255 |   66.61  258 |   68.62  226  BIG SOUTH
 254  Wofford                 =  66.46    3   6   73.28( 133)    0   1  |    0   2  |   66.36  257 |   66.44  257 |   66.91  249 |   67.53  244  SOCON
 255  Southern Miss           =  66.45    4   6   70.14( 230)    0   1  |    0   1  |   66.44  255 |   66.43  258 |   66.49  261 |   67.80  239  SUN BELT
 256  Milwaukee               =  66.44    1   8   81.53(  15)    0   1  |    0   3  |   66.45  254 |   66.65  253 |   66.01  266 |   65.43  278  HORIZON
 257  Bellarmine              =  66.41    5   6   74.43(  92)    0   1  |    0   2  |   66.38  256 |   66.41  259 |   66.51  260 |   68.71  222  ATLANTIC SUN
 258  Oakland                 =  66.40    1  10   83.37(   7)    0   2  |    0   4  |   66.20  259 |   66.56  254 |   66.91  248 |   68.30  230  HORIZON
 259  Georgia Southern        =  66.35    3   7   69.31( 264)    0   0  |    0   0  |   66.29  258 |   66.37  261 |   66.56  259 |   66.02  270  SUN BELT
 260  Fairfield               =  66.17    6   3   64.10( 362)    0   0  |    0   0  |   65.90  262 |   66.39  260 |   66.92  246 |   68.63  225  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 261  UNC Asheville           =  66.13    3   6   71.41( 190)    0   0  |    0   1  |   66.04  261 |   66.03  265 |   66.75  252 |   66.90  256  BIG SOUTH
 262  Abilene Christian       =  66.10    3   4   71.14( 200)    0   0  |    0   0  |   66.07  260 |   66.06  264 |   66.33  264 |   67.86  237  UAC
 263  Northern Kentucky       =  65.97    4   5   70.01( 234)    0   1  |    0   2  |   65.48  270 |   66.71  251 |   66.71  254 |   69.89  201  HORIZON
 264  Robert Morris           =  65.92    1   8   74.99(  75)    0   0  |    0   1  |   65.78  265 |   65.77  269 |   66.83  251 |   67.31  246  HORIZON
 265  Omaha                   =  65.92    3   5   72.77( 151)    0   2  |    0   2  |   65.69  267 |   66.15  263 |   66.47  262 |   67.07  252  SUMMIT
 266  Winthrop                =  65.83    1   8   68.00( 301)    0   1  |    0   1  |   65.71  266 |   65.70  270 |   66.63  257 |   64.94  283  BIG SOUTH
 267  Vermont                 =  65.83    2   9   71.00( 202)    0   1  |    0   1  |   65.84  264 |   65.89  267 |   65.69  271 |   63.78  298  AM. EAST
 268  Cal State Bakersfield   =  65.78    4   4   68.70( 281)    0   0  |    0   0  |   65.88  263 |   65.87  268 |   65.18  281 |   64.32  292  BIG WEST
 269  Purdue Fort Wayne       =  65.77    4   4   65.29( 349)    0   0  |    0   0  |   65.68  268 |   65.94  266 |   65.87  268 |   66.97  254  HORIZON
 270  Missouri State          =  65.75    2   4   68.87( 277)    0   0  |    0   0  |   65.56  269 |   66.16  262 |   65.78  269 |   68.17  233  CUSA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 271  Dartmouth               =  65.49    2   5   68.11( 300)    0   0  |    0   0  |   65.45  271 |   65.48  271 |   65.65  273 |   64.15  295  IVY
 272  Sacramento State        =  65.43    0   6   76.83(  47)    0   0  |    0   0  |   65.43  272 |   65.44  272 |   65.44  275 |   63.77  300  BIG WEST
 273  Northwestern State      =  65.37    2   5   75.41(  66)    0   0  |    0   1  |   65.32  273 |   65.30  273 |   65.68  272 |   65.60  276  SOUTHLAND
 274  Marist                  =  65.24    3   6   65.57( 346)    0   0  |    0   0  |   65.20  274 |   65.13  274 |   65.60  274 |   65.72  275  METRO
 275  Long Island University  =  65.17    1   9   74.59(  88)    0   0  |    0   0  |   65.13  275 |   65.11  275 |   65.44  276 |   65.09  282  NEC
 276  Presbyterian            =  65.12    2   6   74.75(  82)    0   0  |    0   2  |   65.09  276 |   65.06  277 |   65.40  277 |   65.53  277  BIG SOUTH
 277  Quinnipiac              =  65.09    2   7   68.20( 297)    0   1  |    0   1  |   65.02  277 |   65.09  276 |   65.37  278 |   64.53  290  METRO
 278  Weber State             =  65.02    2   7   74.17(  99)    0   1  |    0   1  |   64.81  280 |   65.00  278 |   65.97  267 |   67.66  242  BIG SKY
 279  Ball State              =  64.95    2   5   73.58( 118)    0   0  |    0   1  |   64.92  278 |   64.88  281 |   65.20  280 |   64.89  285  MAC
 280  Iona                    =  64.92    5   6   65.46( 347)    0   1  |    0   1  |   64.88  279 |   64.95  280 |   65.02  284 |   66.07  269  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 281  LSU New Orleans         =  64.91    1   6   75.38(  67)    0   2  |    0   3  |   64.78  283 |   64.78  283 |   65.69  270 |   66.60  260  SOUTHLAND
 282  South Dakota            =  64.91    3   7   68.50( 289)    0   1  |    0   1  |   64.80  282 |   64.98  279 |   65.21  279 |   64.22  293  SUMMIT
 283  Grambling               =  64.79    3   5   73.67( 114)    0   1  |    0   1  |   64.81  281 |   64.79  282 |   64.76  286 |   65.83  274  SWAC
 284  SIU Edwardsville        =  64.73    2   6   71.78( 181)    0   1  |    0   2  |   64.74  284 |   64.54  285 |   65.03  283 |   64.73  289  OVC
 285  Southeast Missouri Stat =  64.58    1   7   75.45(  65)    0   0  |    0   1  |   64.58  285 |   64.49  286 |   64.75  287 |   64.73  288  OVC
 286  IU Indianapolis         =  64.55    5   4   67.06( 323)    0   0  |    0   0  |   64.56  286 |   64.60  284 |   64.40  291 |   65.89  273  HORIZON
 287  Lindenwood              =  64.48    1   7   73.52( 121)    0   1  |    0   2  |   64.52  288 |   64.05  291 |   65.13  282 |   63.61  303  OVC
 288  East Texas A&M          =  64.29    3   5   77.31(  42)    0   0  |    0   0  |   64.36  289 |   64.28  287 |   63.99  295 |   68.21  231  SOUTHLAND
 289  Lehigh                  =  64.26    4   5   66.67( 330)    0   0  |    0   1  |   64.53  287 |   63.59  295 |   64.34  293 |   64.85  286  PATRIOT
 290  Nicholls                =  64.19    1   8   72.54( 158)    0   0  |    0   1  |   64.17  290 |   64.16  289 |   64.36  292 |   64.16  294  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 291  Coastal Carolina        =  64.11    3   6   70.65( 214)    0   2  |    0   2  |   63.93  294 |   64.27  288 |   64.61  288 |   66.00  272  SUN BELT
 292  SE Louisiana            =  64.07    4   5   77.68(  37)    0   1  |    0   3  |   63.94  293 |   64.13  290 |   64.52  290 |   69.10  213  SOUTHLAND
 293  UMBC                    =  64.06    4   6   73.47( 124)    0   1  |    0   2  |   63.92  295 |   63.90  293 |   64.92  285 |   68.91  217  AM. EAST
 294  Lafayette               =  63.99    3   6   68.42( 292)    0   0  |    0   0  |   63.99  292 |   63.98  292 |   63.98  296 |   62.29  320  PATRIOT
 295  Eastern Kentucky        =  63.87    1   6   74.14( 101)    0   0  |    0   1  |   64.04  291 |   63.53  296 |   63.74  297 |   63.62  302  UAC
 296  UNC Greensboro          =  63.66    2   6   69.47( 260)    0   0  |    0   0  |   63.69  296 |   63.67  294 |   63.55  300 |   62.24  322  SOCON
 297  Incarnate Word          =  63.59    0   8   76.35(  52)    0   0  |    0   1  |   63.45  297 |   63.40  299 |   64.53  289 |   63.34  306  SOUTHLAND
 298  Louisiana               =  63.48    1   6   73.28( 132)    0   0  |    0   1  |   63.45  298 |   63.40  298 |   63.72  298 |   62.30  318  SUN BELT
 299  Alabama A&M             =  63.44    3   3   66.10( 340)    0   0  |    0   0  |   63.40  299 |   63.47  297 |   63.51  301 |   63.59  304  SWAC
 300  Little Rock             =  63.22    2   6   71.34( 193)    0   0  |    0   0  |   63.22  301 |   63.25  302 |   63.16  305 |   63.00  315  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 301  New Hampshire           =  63.22    5   5   67.19( 318)    0   0  |    0   0  |   63.25  300 |   63.30  301 |   62.91  310 |   63.28  308  AM. EAST
 302  Prairie View A&M        =  63.18    0   6   86.92(   3)    0   2  |    0   3  |   63.20  302 |   63.18  303 |   63.06  308 |   62.29  319  SWAC
 303  Southern Utah           =  63.15    0   8   75.21(  71)    0   1  |    0   1  |   63.08  303 |   63.11  304 |   63.50  302 |   62.19  324  BIG SKY
 304  Saint Peter's           =  63.10    2   7   69.00( 274)    0   0  |    0   0  |   62.95  306 |   62.89  307 |   64.13  294 |   63.77  299  METRO
 305  Brown                   =  63.01    3   8   65.80( 343)    0   0  |    0   0  |   62.98  305 |   63.00  305 |   63.16  304 |   61.75  329  IVY
 306  Hampton                 =  62.88    0   8   72.56( 157)    0   0  |    0   0  |   62.85  307 |   62.86  308 |   63.08  307 |   61.71  330  CAA
 307  Kansas City             =  62.86    4   5   68.73( 279)    0   0  |    0   0  |   62.99  304 |   62.93  306 |   62.14  317 |   61.33  337  SUMMIT
 308  Jacksonville            =  62.81    1   7   76.42(  50)    0   1  |    0   3  |   62.78  309 |   62.80  310 |   62.93  309 |   62.18  325  ATLANTIC SUN
 309  Central Connecticut     =  62.80    4   4   68.56( 288)    0   0  |    0   0  |   62.49  311 |   63.35  300 |   63.17  303 |   66.10  266  NEC
 310  Sacred Heart            =  62.77    3   5   66.93( 324)    0   0  |    0   0  |   62.69  310 |   62.75  311 |   63.12  306 |   63.94  296  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 311  Navy                    =  62.57    4   6   66.07( 341)    0   0  |    0   0  |   62.22  314 |   62.82  309 |   63.63  299 |   67.96  235  PATRIOT
 312  Wagner                  =  62.44    0   7   87.03(   2)    0   2  |    0   3  |   62.46  312 |   62.32  314 |   62.58  311 |   63.32  307  NEC
 313  UTSA                    =  62.34    4   5   66.00( 342)    0   0  |    0   0  |   62.82  308 |   61.29  326 |   62.24  316 |   62.77  317  AMERICAN
 314  North Alabama           =  62.32    2   4   79.76(  28)    0   1  |    0   1  |   62.41  313 |   62.38  312 |   61.82  322 |   63.13  312  UAC
 315  Stetson                 =  62.21    0   7   86.77(   4)    0   2  |    0   3  |   62.21  315 |   62.18  315 |   62.26  315 |   62.23  323  ATLANTIC SUN
 316  Mercyhurst              =  62.13    3   6   73.06( 140)    0   0  |    0   2  |   62.10  317 |   62.05  318 |   62.43  313 |   64.83  287  NEC
 317  Alabama State           =  62.11    1   4   80.16(  24)    0   1  |    0   1  |   62.14  316 |   62.08  317 |   62.01  318 |   63.27  309  SWAC
 318  Bryant                  =  61.99    3   6   69.64( 251)    0   0  |    0   0  |   62.04  318 |   62.08  316 |   61.58  327 |   61.36  336  AM. EAST
 319  Air Force               =  61.86    5   4   66.21( 336)    0   0  |    0   0  |   61.89  319 |   61.80  319 |   61.81  323 |   63.91  297  MOUNTAIN WEST
 320  Morehead State          =  61.77    2   7   70.93( 206)    0   1  |    0   1  |   61.66  320 |   61.66  322 |   62.44  312 |   63.11  313  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 321  Cleveland State         =  61.68    3   5   71.69( 182)    0   0  |    0   1  |   61.33  324 |   62.36  313 |   61.93  319 |   64.43  291  HORIZON
 322  Le Moyne                =  61.56    2   8   71.43( 189)    0   1  |    0   2  |   61.55  321 |   61.41  324 |   61.87  320 |   61.59  332  NEC
 323  The Citadel             =  61.52    3   5   70.53( 217)    0   0  |    0   0  |   61.51  322 |   61.49  323 |   61.59  326 |   61.91  327  SOCON
 324  Chicago State           =  61.41    4   8   75.77(  62)    0   1  |    0   2  |   61.47  323 |   61.03  329 |   61.86  321 |   64.90  284  NEC
 325  Fairleigh Dickinson     =  61.34    5   3   70.38( 222)    0   1  |    0   1  |   61.09  328 |   61.74  320 |   61.68  324 |   66.59  261  NEC
 326  West Florida            =  61.26    1   7   72.07( 175)    0   0  |    0   1  |   61.30  325 |   61.34  325 |   60.95  332 |   59.14  349  ATLANTIC SUN
 327  Southern                =  61.20    0   8   88.00(   1)    0   3  |    0   5  |   61.11  327 |   61.27  327 |   61.51  328 |   63.41  305  SWAC
 328  North Florida           =  61.11    3   5   71.29( 196)    0   2  |    0   2  |   61.13  326 |   61.11  328 |   61.06  330 |   63.07  314  ATLANTIC SUN
 329  Detroit Mercy           =  61.04    1   8   73.99( 102)    0   1  |    0   2  |   60.45  335 |   61.71  321 |   62.35  314 |   65.36  279  HORIZON
 330  New Haven               =  61.01    3   5   69.24( 266)    0   0  |    0   0  |   61.05  329 |   60.91  331 |   61.05  331 |   62.79  316  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 331  Binghamton              =  60.99    5   4   66.55( 332)    0   0  |    0   0  |   61.04  330 |   61.00  330 |   60.74  336 |   62.29  321  AM. EAST
 332  South Carolina Upstate  =  60.78    3   7   65.01( 350)    0   0  |    0   0  |   60.63  332 |   60.66  333 |   61.62  325 |   61.55  333  BIG SOUTH
 333  West Georgia            =  60.63    1   6   70.05( 231)    0   0  |    0   0  |   60.50  333 |   60.67  332 |   61.14  329 |   61.31  338  UAC
 334  VMI                     =  60.54    4   5   64.83( 353)    0   0  |    0   0  |   60.66  331 |   60.54  334 |   60.07  340 |   58.80  350  SOCON
 335  Stonehill               =  60.48    2   6   74.75(  84)    0   1  |    0   1  |   60.40  336 |   60.44  337 |   60.91  333 |   62.03  326  NEC
 336  Maine                   =  60.45    4   7   67.62( 311)    0   0  |    0   0  |   60.47  334 |   60.45  336 |   60.32  338 |   61.69  331  AM. EAST
 337  Bucknell                =  60.44    2   9   73.45( 126)    0   1  |    0   1  |   60.39  337 |   60.31  338 |   60.89  335 |   61.79  328  PATRIOT
 338  Manhattan               =  60.29    3   7   66.93( 325)    0   1  |    0   1  |   60.29  338 |   59.94  339 |   60.91  334 |   60.79  339  METRO
 339  Army                    =  60.15    4   6   64.44( 355)    0   1  |    0   1  |   60.23  339 |   59.88  341 |   60.28  339 |   61.46  334  PATRIOT
 340  Mount St. Mary's        =  59.95    3   6   64.91( 352)    0   0  |    0   0  |   59.58  341 |   60.48  335 |   60.57  337 |   63.21  311  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 341  Southern Indiana        =  59.93    1   8   69.92( 238)    0   1  |    0   1  |   59.92  340 |   59.92  340 |   59.95  341 |   58.32  352  OVC
 342  North Carolina Central  =  59.21    0   7   71.18( 199)    0   0  |    0   1  |   59.27  342 |   59.26  343 |   58.86  347 |   55.62  359  MEAC
 343  UAlbany                 =  59.07    3   7   64.15( 360)    0   0  |    0   0  |   59.05  343 |   58.98  344 |   59.32  343 |   60.12  343  AM. EAST
 344  Norfolk State           =  59.04    1   9   74.80(  80)    0   0  |    0   1  |   58.81  344 |   59.28  342 |   59.54  342 |   60.51  341  MEAC
 345  Niagara                 =  58.79    4   6   64.75( 354)    0   1  |    0   2  |   58.69  345 |   58.77  345 |   59.23  344 |   60.67  340  METRO
 346  Texas Southern          =  58.63    0   8   80.34(  21)    0   0  |    0   2  |   58.59  346 |   58.61  346 |   58.83  348 |   59.43  348  SWAC
 347  Eastern Illinois        =  58.45    0   9   82.82(   9)    0   3  |    0   4  |   58.38  348 |   58.34  348 |   58.93  345 |   59.55  346  OVC
 348  Loyola Maryland         =  58.34    1   6   72.75( 152)    0   1  |    0   1  |   58.19  351 |   58.39  347 |   58.91  346 |   60.30  342  PATRIOT
 349  Jackson State           =  58.31    2   6   82.07(  12)    0   1  |    0   3  |   58.39  347 |   58.34  349 |   57.91  352 |   61.38  335  SWAC
 350  South Carolina State    =  58.28    3   6   68.37( 293)    0   0  |    0   0  |   58.36  349 |   58.20  350 |   58.10  350 |   59.43  347  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 351  UL Monroe               =  58.21    0  10   78.39(  34)    0   1  |    0   3  |   58.36  350 |   58.01  351 |   57.94  351 |   55.46  360  SUN BELT
 352  NJIT                    =  57.85    2   9   70.40( 221)    0   0  |    0   0  |   57.66  352 |   57.76  352 |   58.81  349 |   59.73  345  AM. EAST
 353  Delaware State          =  57.30    1   7   66.75( 328)    0   0  |    0   0  |   57.35  353 |   57.32  353 |   57.07  355 |   54.71  361  MEAC
 354  Western Illinois        =  57.28    1   9   69.32( 263)    0   0  |    0   2  |   57.33  354 |   57.24  354 |   57.14  354 |   53.78  363  OVC
 355  Coppin State            =  57.06    0   8   81.84(  14)    0   0  |    0   0  |   57.15  355 |   57.16  355 |   56.51  356 |   53.70  364  MEAC
 356  Maryland Eastern Shore  =  56.79    0  10   76.41(  51)    0   0  |    0   0  |   56.76  356 |   57.07  356 |   56.41  357 |   56.90  357  MEAC
 357  Holy Cross              =  56.73    1   9   67.36( 314)    0   0  |    0   0  |   56.59  357 |   56.63  357 |   57.50  353 |   57.70  354  PATRIOT
 358  Mississippi Valley Stat =  56.26    0   8   85.34(   6)    0   1  |    0   2  |   56.31  358 |   56.39  358 |   55.83  361 |   50.66  365  SWAC
 359  Gardner-Webb            =  56.14    1   7   72.78( 150)    0   2  |    0   2  |   56.14  359 |   56.17  359 |   56.07  358 |   54.59  362  BIG SOUTH
 360  Morgan State            =  55.87    2   6   62.14( 365)    0   0  |    0   0  |   55.74  360 |   56.14  360 |   55.95  360 |   57.20  356  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 06
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.00]                                               [  3.99]       [  4.00]       [  4.06]       [  3.13]
 361  Rider                   =  55.40    2   9   69.98( 235)    0   2  |    0   3  |   55.28  361 |   55.30  361 |   56.06  359 |   57.68  355  METRO
 362  Canisius                =  54.98    3   7   64.13( 361)    0   0  |    0   0  |   54.80  362 |   55.02  362 |   55.66  362 |   58.54  351  METRO
 363  Florida A&M             =  53.24    0   9   71.65( 184)    0   0  |    0   1  |   53.07  363 |   53.01  363 |   54.39  363 |   57.71  353  SWAC
 364  Alcorn State            =  51.01    0  10   80.62(  19)    0   1  |    0   3  |   50.71  364 |   51.50  364 |   51.40  364 |   56.11  358  SWAC
 365  Arkansas-Pine Bluff     =  47.87    0  10   86.20(   5)    0   2  |    0   7  |   47.23  365 |   48.88  365 |   48.72  365 |   59.92  344  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         86.07     16   Vanderbilt
   2  BIG 12                      86.07     16   Houston
   3  BIG TEN                     85.21     18   Illinois
   4  BIG EAST                    83.91     11   St. John's
   5  ACC                         83.36     18   Duke
   6  PAC-12                      81.09      9   Utah State
   7  A10                         76.39     14   Saint Louis
   8  MOUNTAIN WEST               74.98     10   New Mexico
   9  WCC                         74.59     10   Saint Mary's
  10  AMERICAN                    73.88     13   Wichita State
  11  MVC                         72.37     11   Murray State
  12  CUSA                        70.94     10   Sam Houston
  13  MAC                         70.55     12   Akron
  14  BIG WEST                    70.30     12   UC Santa Barbara
  15  CAA                         69.62     13   UNC Wilmington
  16  IVY                         69.36      8   Columbia
  17  SOUTHLAND                   68.50     12   McNeese
  18  BIG SKY                     68.42     11   Montana State
  19  SUN BELT                    68.19     14   Arkansas State
  20  SOCON                       67.66     11   Furman
  21  SUMMIT                      67.66      8   St. Thomas
  22  HORIZON                     66.79     12   Wright State
  23  BIG SOUTH                   66.44      9   High Point
  24  UAC                         66.27      9   Central Arkansas
  25  ATLANTIC SUN                64.81      8   Florida Gulf Coast
  26  OVC                         63.84      9   UT Martin
  27  PATRIOT                     63.43     10   Colgate
  28  METRO                       62.97     13   Siena
  29  AM. EAST                    62.37      9   UMass Lowell
  30  NEC                         62.04      9   Long Island University
  31  MEAC                        59.20      8   Howard
  32  SWAC                        58.98     12   Bethune-Cookman
```
