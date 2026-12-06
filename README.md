# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-05. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 05 Saturday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 4.14 = 9.1 points. The chance of winning is about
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
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
   1  Illinois                = 102.06    8   1   72.51( 154)    2   1  |    2   1  |  102.44    1 |  101.78    1 |  100.96    1 |   94.09    4  BIG TEN
   2  Houston                 =  96.86   10   0   73.40( 125)    2   0  |    2   0  |   96.96    2 |   96.99    2 |   96.19    2 |   95.40    1  BIG 12
   3  Duke                    =  95.59    7   2   76.51(  48)    2   2  |    2   2  |   95.71    3 |   95.30    3 |   95.60    3 |   94.51    2  ACC
   4  Vanderbilt              =  94.13    9   0   70.60( 222)    0   0  |    1   0  |   94.24    4 |   94.23    4 |   93.46    5 |   92.01    6  SEC
   5  Arizona                 =  94.07    8   2   80.88(  18)    1   2  |    3   2  |   94.04    5 |   94.03    5 |   94.29    4 |   94.15    3  BIG 12
   6  St. John's              =  92.64    9   1   74.76(  80)    2   1  |    2   1  |   92.74    6 |   92.55    6 |   92.41    6 |   91.30    8  BIG EAST
   7  Utah State              =  92.49    8   1   69.58( 251)    0   0  |    1   0  |   92.69    7 |   92.32    7 |   91.96    8 |   87.05   25  PAC-12
   8  Miami                   =  92.41    9   2   69.45( 255)    3   1  |    3   2  |   92.60    8 |   92.00    8 |   92.39    7 |   87.47   23  ACC
   9  UConn                   =  91.78    5   3   82.93(   9)    1   3  |    2   3  |   91.86    9 |   91.85    9 |   91.31   10 |   89.79   12  BIG EAST
  10  Florida                 =  91.72    7   2   81.91(  15)    1   2  |    3   2  |   91.78   10 |   91.74   11 |   91.46    9 |   93.33    5  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
  11  Kansas                  =  91.45    8   1   75.75(  61)    0   1  |    1   1  |   91.59   11 |   91.60   12 |   90.58   13 |   89.89   11  BIG 12
  12  UCLA                    =  91.06    9   1   72.97( 140)    2   0  |    2   1  |   91.30   12 |   91.05   13 |   90.01   15 |   88.49   20  BIG TEN
  13  Michigan                =  91.03    6   4   79.55(  30)    1   2  |    2   2  |   90.64   13 |   91.77   10 |   91.31   11 |   91.13    9  BIG TEN
  14  Iowa State              =  90.46    6   3   73.11( 135)    0   2  |    2   2  |   90.34   15 |   90.36   14 |   91.12   12 |   88.97   17  BIG 12
  15  Gonzaga                 =  90.45    5   3   80.11(  25)    0   1  |    2   2  |   90.61   14 |   90.25   15 |   90.14   14 |   87.52   22  PAC-12
  16  Michigan State          =  90.10    8   1   74.02(  99)    1   1  |    3   1  |   90.14   17 |   90.22   16 |   89.68   16 |   91.95    7  BIG TEN
  17  Texas Tech              =  90.05    7   1   72.68( 151)    1   1  |    2   1  |   90.16   16 |   90.11   17 |   89.51   17 |   89.42   13  BIG 12
  18  BYU                     =  89.74    8   1   74.25(  94)    0   0  |    1   1  |   89.75   18 |   89.84   18 |   89.48   18 |   88.64   19  BIG 12
  19  Texas                   =  89.58    9   0   68.45( 286)    1   0  |    3   0  |   89.72   19 |   89.71   19 |   88.77   21 |   89.28   14  SEC
  20  Virginia                =  89.34    9   1   72.18( 166)    0   0  |    2   0  |   89.45   20 |   89.36   20 |   88.85   20 |   88.66   18  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
  21  Iowa                    =  89.25    6   2   72.11( 172)    0   0  |    1   0  |   89.29   22 |   89.23   21 |   89.13   19 |   85.84   30  BIG TEN
  22  Nebraska                =  89.20    8   1   72.37( 160)    0   0  |    0   1  |   89.29   21 |   89.23   22 |   88.72   22 |   89.10   16  BIG TEN
  23  Louisville              =  88.33    7   3   81.42(  17)    3   2  |    3   2  |   88.28   23 |   88.50   23 |   88.23   24 |   89.25   15  ACC
  24  Tennessee               =  88.20    8   1   75.21(  68)    2   1  |    3   1  |   88.20   24 |   88.20   24 |   88.24   23 |   90.61   10  SEC
  25  Alabama                 =  87.61    6   3   77.35(  44)    0   2  |    0   3  |   87.60   27 |   87.78   25 |   87.31   25 |   87.24   24  SEC
  26  Texas A&M               =  87.47    8   1   72.50( 156)    0   0  |    3   0  |   87.63   26 |   87.59   26 |   86.54   30 |   86.05   28  SEC
  27  USC                     =  87.24    9   1   74.32(  92)    0   1  |    0   1  |   87.71   25 |   86.68   30 |   86.27   31 |   84.38   38  BIG TEN
  28  Ole Miss                =  87.08    7   1   73.42( 124)    1   1  |    1   1  |   87.23   28 |   87.29   27 |   86.07   33 |   84.30   40  SEC
  29  Indiana                 =  86.98   10   0   68.52( 280)    0   0  |    1   0  |   87.04   30 |   86.99   28 |   86.71   28 |   88.17   21  BIG TEN
  30  Auburn                  =  86.89    5   3   76.40(  50)    0   1  |    0   2  |   86.92   31 |   86.88   29 |   86.76   27 |   83.44   44  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
  31  Oklahoma State          =  86.87    8   2   73.28( 130)    0   0  |    1   2  |   87.17   29 |   86.58   32 |   86.13   32 |   82.43   57  BIG 12
  32  Ohio State              =  86.71    6   3   74.99(  74)    1   3  |    1   3  |   86.68   32 |   86.68   31 |   86.90   26 |   85.99   29  BIG TEN
  33  Saint Mary's            =  86.51    7   3   77.43(  41)    1   1  |    2   2  |   86.63   33 |   86.55   34 |   85.93   34 |   84.86   35  WCC
  34  West Virginia           =  86.46    7   2   75.08(  70)    0   2  |    2   2  |   86.57   34 |   86.57   33 |   85.77   35 |   84.30   39  BIG 12
  35  Baylor                  =  86.39    6   3   74.72(  83)    1   2  |    1   3  |   86.51   35 |   86.54   36 |   85.62   39 |   83.38   45  BIG 12
  36  Arkansas                =  86.35    6   3   73.13( 134)    0   2  |    1   3  |   86.29   38 |   86.35   37 |   86.63   29 |   86.75   26  SEC
  37  LSU                     =  86.34   10   0   69.08( 270)    1   0  |    1   0  |   86.48   36 |   86.54   35 |   85.34   42 |   86.47   27  SEC
  38  TCU                     =  86.19    7   2   74.64(  86)    1   0  |    2   1  |   86.28   39 |   86.25   38 |   85.71   37 |   84.81   36  BIG 12
  39  Cincinnati              =  86.08    9   1   71.92( 177)    0   0  |    1   1  |   86.14   40 |   86.16   39 |   85.69   38 |   85.58   31  BIG 12
  40  Marquette               =  85.93    6   4   72.62( 153)    0   2  |    0   4  |   86.35   37 |   85.23   41 |   85.42   40 |   78.83   80  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
  41  Saint Louis             =  85.34    5   4   75.97(  57)    0   0  |    1   1  |   85.70   41 |   84.49   46 |   85.38   41 |   82.46   56  A10
  42  North Carolina          =  85.33    5   3   73.09( 136)    0   0  |    0   3  |   85.34   43 |   85.32   40 |   85.27   43 |   82.96   54  ACC
  43  Purdue                  =  85.23    4   6   75.92(  59)    0   3  |    0   3  |   85.20   44 |   85.01   42 |   85.75   36 |   82.19   59  BIG TEN
  44  Missouri                =  85.20    7   2   63.53( 361)    0   0  |    1   2  |   85.68   42 |   84.57   45 |   84.34   45 |   80.70   65  SEC
  45  San Diego State         =  84.92    7   2   73.91( 103)    0   2  |    0   2  |   84.98   45 |   84.93   43 |   84.64   44 |   83.36   47  PAC-12
  46  Pittsburgh              =  84.65   10   0   73.74( 108)    0   0  |    1   0  |   84.77   46 |   84.73   44 |   83.93   47 |   84.66   37  ACC
  47  NC State                =  84.33    7   2   68.19( 294)    0   0  |    0   0  |   84.36   47 |   84.36   47 |   84.19   46 |   83.18   50  ACC
  48  Florida State           =  84.01    8   2   67.07( 324)    0   2  |    0   2  |   84.07   48 |   84.07   48 |   83.62   49 |   81.58   61  ACC
  49  Minnesota               =  83.63    7   2   74.57(  89)    0   1  |    2   1  |   83.80   49 |   83.76   49 |   82.66   56 |   82.25   58  BIG TEN
  50  Georgia                 =  83.43    7   2   71.27( 195)    0   0  |    1   1  |   83.39   50 |   83.38   50 |   83.71   48 |   85.10   34  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
  51  Wichita State           =  83.28    8   1   73.64( 114)    0   0  |    0   1  |   83.34   51 |   83.22   51 |   83.14   52 |   83.36   46  AMERICAN
  52  Seton Hall              =  83.08    8   1   71.72( 183)    0   1  |    1   1  |   83.11   53 |   82.96   53 |   83.19   50 |   85.15   33  BIG EAST
  53  New Mexico              =  82.92    6   2   69.44( 256)    1   0  |    1   0  |   83.01   54 |   82.96   52 |   82.43   58 |   82.84   55  MOUNTAIN WEST
  54  Creighton               =  82.90    7   3   80.85(  19)    3   2  |    4   2  |   83.17   52 |   82.33   59 |   82.80   55 |   83.32   48  BIG EAST
  55  South Florida           =  82.82    6   3   69.30( 263)    0   0  |    1   0  |   82.82   55 |   82.75   54 |   82.94   53 |   80.54   67  AMERICAN
  56  Kentucky                =  82.63    6   3   73.54( 118)    1   1  |    1   2  |   82.56   56 |   82.50   55 |   83.17   51 |   85.16   32  SEC
  57  Wisconsin               =  82.51    6   3   71.46( 191)    0   0  |    0   1  |   82.48   57 |   82.40   57 |   82.84   54 |   83.47   43  BIG TEN
  58  VCU                     =  82.49    6   2   72.88( 143)    0   0  |    0   0  |   82.46   58 |   82.48   56 |   82.60   57 |   82.99   53  A10
  59  SMU                     =  82.24    8   2   68.05( 298)    0   1  |    0   2  |   82.31   59 |   82.02   63 |   82.35   59 |   83.96   41  ACC
  60  Virginia Tech           =  82.21    7   3   73.81( 106)    1   0  |    1   3  |   82.28   60 |   82.40   58 |   81.55   65 |   81.73   60  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
  61  Villanova               =  82.16    7   3   72.86( 144)    1   1  |    1   2  |   82.11   63 |   82.19   61 |   82.28   61 |   83.90   42  BIG EAST
  62  DePaul                  =  82.09    7   2   70.74( 216)    0   0  |    1   1  |   82.21   61 |   82.21   60 |   81.33   67 |   79.89   77  BIG EAST
  63  Grand Canyon            =  82.07    8   1   69.42( 257)    0   0  |    1   1  |   82.16   62 |   82.02   62 |   81.75   62 |   83.18   51  MOUNTAIN WEST
  64  Santa Clara             =  82.02    8   3   73.31( 127)    0   0  |    0   0  |   81.97   64 |   81.99   64 |   82.29   60 |   83.09   52  WCC
  65  Nevada                  =  81.92    6   2   73.78( 107)    0   0  |    1   0  |   81.96   65 |   81.97   65 |   81.64   64 |   80.94   63  MOUNTAIN WEST
  66  California              =  81.71    6   2   72.81( 148)    0   1  |    1   2  |   81.74   69 |   81.67   67 |   81.68   63 |   81.38   62  ACC
  67  Xavier                  =  81.70    7   3   72.09( 174)    0   2  |    1   3  |   81.83   67 |   81.95   66 |   80.69   72 |   79.73   78  BIG EAST
  68  George Washington       =  81.68    7   2   63.78( 360)    0   0  |    0   0  |   81.91   66 |   81.32   70 |   81.40   66 |   77.30   96  A10
  69  Wyoming                 =  81.61    7   2   70.59( 223)    0   0  |    0   1  |   81.77   68 |   81.47   69 |   81.18   69 |   78.49   83  MOUNTAIN WEST
  70  High Point              =  81.48   10   0   67.56( 308)    0   0  |    1   0  |   81.54   70 |   81.48   68 |   81.24   68 |   83.26   49  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
  71  Wake Forest             =  81.12    6   3   71.02( 206)    0   1  |    0   2  |   81.14   72 |   81.14   72 |   80.98   70 |   80.01   76  ACC
  72  Notre Dame              =  81.10    8   3   73.02( 138)    0   2  |    1   3  |   81.23   71 |   81.21   71 |   80.36   74 |   80.77   64  ACC
  73  Boise State             =  80.96    6   3   73.44( 120)    0   1  |    0   1  |   80.92   73 |   81.11   73 |   80.83   71 |   80.24   72  PAC-12
  74  Murray State            =  80.53    8   1   66.72( 334)    0   0  |    0   1  |   80.65   74 |   80.66   74 |   79.75   81 |   78.43   85  MVC
  75  Oregon                  =  80.42    4   5   78.56(  33)    0   3  |    0   4  |   80.54   75 |   80.49   75 |   79.76   80 |   76.78  101  BIG TEN
  76  Butler                  =  80.35    6   3   67.86( 303)    0   1  |    0   2  |   80.40   76 |   80.44   76 |   79.99   78 |   78.37   87  BIG EAST
  77  Providence              =  80.32    6   4   74.80(  78)    0   3  |    0   3  |   80.37   77 |   80.37   77 |   80.01   77 |   80.06   75  BIG EAST
  78  Colorado                =  80.22    5   4   74.07(  97)    0   0  |    0   1  |   80.21   78 |   80.21   78 |   80.31   75 |   78.00   90  BIG 12
  79  UCF                     =  80.16    6   3   71.20( 201)    0   1  |    1   1  |   80.08   79 |   80.10   79 |   80.59   73 |   80.55   66  BIG 12
  80  Arizona State           =  80.01    7   2   68.46( 285)    0   0  |    0   1  |   80.00   80 |   80.10   80 |   79.92   79 |   80.49   68  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
  81  Stanford                =  79.96    6   4   72.33( 161)    0   0  |    0   2  |   79.92   82 |   79.89   82 |   80.22   76 |   78.81   81  ACC
  82  Mississippi State       =  79.78    6   3   73.19( 133)    0   0  |    0   0  |   79.93   81 |   79.91   81 |   78.88   88 |   77.77   91  SEC
  83  Syracuse                =  79.63    6   2   68.26( 292)    0   1  |    0   2  |   79.88   83 |   79.12   87 |   79.51   82 |   80.16   73  ACC
  84  South Carolina          =  79.48    7   1   67.40( 315)    0   0  |    1   1  |   79.53   86 |   79.46   85 |   79.30   84 |   80.29   71  SEC
  85  Memphis                 =  79.46    7   3   80.26(  23)    2   1  |    2   2  |   79.67   84 |   79.40   86 |   78.66   92 |   80.42   69  AMERICAN
  86  Rutgers                 =  79.43    5   3   70.24( 229)    0   1  |    0   2  |   79.55   85 |   79.55   84 |   78.70   91 |   76.12  107  BIG TEN
  87  Washington              =  79.05    5   4   73.65( 112)    0   1  |    0   2  |   79.01   87 |   78.95   89 |   79.39   83 |   80.10   74  BIG TEN
  88  Georgetown              =  78.99    7   2   67.52( 310)    0   2  |    0   2  |   78.99   88 |   79.04   88 |   78.86   89 |   80.39   70  BIG EAST
  89  Seattle U               =  78.86    7   3   68.46( 284)    0   0  |    0   0  |   78.48   92 |   79.70   83 |   78.91   87 |   75.11  116  WCC
  90  Oregon State            =  78.72   10   0   65.20( 351)    0   0  |    0   0  |   78.93   89 |   78.83   90 |   77.63   96 |   78.42   86  PAC-12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
  91  Tulsa                   =  78.72    4   3   70.73( 217)    0   0  |    0   0  |   78.70   90 |   78.68   91 |   78.86   90 |   78.17   89  AMERICAN
  92  Davidson                =  78.58    7   2   69.41( 258)    0   0  |    0   0  |   78.69   91 |   78.45   93 |   78.40   93 |   76.84  100  A10
  93  Clemson                 =  78.54    4   5   71.65( 185)    0   0  |    0   2  |   78.44   93 |   78.51   92 |   79.03   86 |   78.48   84  ACC
  94  Oklahoma                =  78.23    5   4   68.33( 290)    0   0  |    1   1  |   78.07   97 |   78.17   95 |   79.05   85 |   78.89   79  SEC
  95  Wright State            =  78.14    6   3   72.14( 170)    0   0  |    0   0  |   78.31   94 |   78.32   94 |   77.05  102 |   75.27  113  HORIZON
  96  George Mason            =  78.12    7   2   64.25( 357)    0   0  |    0   0  |   78.15   96 |   78.13   97 |   77.97   94 |   76.59  103  A10
  97  Texas State             =  78.09   10   1   67.30( 317)    0   1  |    0   1  |   78.27   95 |   78.14   96 |   77.26  100 |   75.55  111  PAC-12
  98  McNeese                 =  77.86    3   2   72.85( 146)    0   0  |    0   0  |   77.82   98 |   77.92   98 |   77.93   95 |   78.31   88  SOUTHLAND
  99  Maryland                =  77.53    4   5   73.57( 116)    0   2  |    0   3  |   77.78   99 |   77.19  101 |   77.11  101 |   73.72  135  BIG TEN
 100  Akron                   =  77.26    4   3   68.75( 276)    0   0  |    0   0  |   77.21  101 |   77.18  102 |   77.60   97 |   76.06  108  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 101  Colorado State          =  77.18    6   4   73.57( 117)    0   1  |    0   1  |   77.06  102 |   77.41   99 |   77.30   99 |   77.43   93  PAC-12
 102  UC Santa Barbara        =  77.17    6   1   67.17( 321)    0   0  |    0   0  |   77.31  100 |   77.26  100 |   76.42  107 |   75.13  114  BIG WEST
 103  Illinois State          =  77.04    3   5   75.25(  66)    0   0  |    0   2  |   77.05  103 |   77.06  103 |   76.95  103 |   74.63  124  MVC
 104  Boston College          =  76.84    8   2   67.88( 302)    0   0  |    0   2  |   76.91  104 |   76.92  105 |   76.43  106 |   77.15   98  ACC
 105  Dayton                  =  76.84    5   5   70.16( 231)    0   0  |    0   2  |   76.67  107 |   76.93  104 |   77.43   98 |   75.49  112  A10
 106  Miami (OH)              =  76.76    6   1   68.45( 287)    0   0  |    0   0  |   76.80  105 |   76.76  106 |   76.60  104 |   78.56   82  MAC
 107  St. Bonaventure         =  76.68    8   1   67.84( 304)    0   0  |    0   0  |   76.76  106 |   76.69  107 |   76.31  108 |   77.36   95  A10
 108  Penn State              =  76.58    7   2   64.32( 356)    0   0  |    0   1  |   76.65  108 |   76.63  108 |   76.16  109 |   75.89  109  BIG TEN
 109  Sam Houston             =  76.41    2   5   83.66(   7)    0   2  |    0   2  |   76.54  109 |   76.31  110 |   76.07  110 |   74.43  127  CUSA
 110  UNLV                    =  76.39    6   4   75.62(  62)    0   1  |    0   3  |   76.37  110 |   76.38  109 |   76.45  105 |   77.51   92  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 111  Rhode Island            =  76.09    8   1   64.50( 354)    0   0  |    0   0  |   76.16  111 |   76.15  111 |   75.66  112 |   76.47  104  A10
 112  UC Irvine               =  75.96    4   3   72.11( 173)    0   0  |    0   0  |   75.94  112 |   76.00  112 |   75.96  111 |   74.74  123  BIG WEST
 113  Stephen F. Austin       =  75.37    5   2   70.80( 213)    0   0  |    0   0  |   75.34  113 |   75.35  114 |   75.55  113 |   77.42   94  SOUTHLAND
 114  Utah Valley             =  75.31    5   3   70.99( 208)    0   0  |    0   0  |   75.26  114 |   75.49  113 |   75.23  115 |   76.33  105  BIG WEST
 115  UNC Wilmington          =  75.24    8   1   68.99( 274)    0   0  |    0   0  |   75.23  115 |   75.27  115 |   75.21  116 |   77.30   97  CAA
 116  Washington State        =  75.20    3   6   78.04(  36)    0   1  |    0   1  |   75.22  116 |   75.17  116 |   75.16  117 |   72.82  148  PAC-12
 117  Northwestern            =  75.06    5   5   72.19( 165)    0   1  |    0   1  |   74.97  119 |   75.15  117 |   75.24  114 |   77.09   99  BIG TEN
 118  Saint Joseph's          =  74.89    6   2   69.47( 254)    0   0  |    0   0  |   74.87  121 |   74.86  121 |   75.03  119 |   76.62  102  A10
 119  Kansas State            =  74.87    3   6   77.76(  37)    0   3  |    0   3  |   74.98  118 |   74.60  124 |   74.90  121 |   74.85  120  BIG 12
 120  Charlotte               =  74.86    7   2   71.10( 204)    0   0  |    0   0  |   74.92  120 |   74.91  119 |   74.52  123 |   75.68  110  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 121  Western Kentucky        =  74.85    4   4   76.20(  54)    0   1  |    0   1  |   74.99  117 |   74.88  120 |   74.21  126 |   73.57  141  CUSA
 122  North Texas             =  74.81    5   3   72.17( 167)    0   0  |    0   0  |   74.78  122 |   74.82  122 |   74.92  120 |   74.95  119  AMERICAN
 123  Montana State           =  74.73    3   5   77.62(  38)    0   2  |    0   2  |   74.76  123 |   74.94  118 |   74.20  127 |   72.85  147  BIG SKY
 124  Pacific                 =  74.68    5   3   69.25( 265)    0   0  |    0   0  |   74.66  124 |   74.69  123 |   74.74  122 |   74.79  122  WCC
 125  Belmont                 =  74.59    4   4   71.26( 197)    0   0  |    0   0  |   74.51  125 |   74.52  125 |   75.08  118 |   76.17  106  MVC
 126  Florida Atlantic        =  74.22    5   3   71.29( 194)    0   0  |    0   0  |   74.18  126 |   74.17  126 |   74.51  124 |   75.09  117  AMERICAN
 127  Utah                    =  73.83    4   4   71.24( 199)    0   0  |    0   1  |   73.76  127 |   73.80  127 |   74.24  125 |   74.30  129  BIG 12
 128  Liberty                 =  73.70    4   4   73.42( 122)    0   0  |    0   0  |   73.68  128 |   73.65  128 |   73.88  128 |   73.90  133  CUSA
 129  Southern Illinois       =  73.39    3   5   69.91( 241)    0   0  |    0   0  |   73.35  132 |   73.33  129 |   73.71  129 |   70.91  177  MVC
 130  St. Thomas              =  73.37    4   7   69.94( 240)    0   0  |    0   1  |   73.46  129 |   73.13  137 |   73.41  133 |   69.79  203  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 131  San Diego               =  73.33    7   2   70.14( 232)    0   0  |    0   0  |   73.41  130 |   73.29  131 |   73.07  137 |   74.07  132  WCC
 132  Richmond                =  73.27    6   4   71.26( 196)    0   0  |    0   0  |   73.40  131 |   73.20  132 |   72.84  139 |   73.60  139  A10
 133  UIC                     =  73.19    5   3   66.13( 341)    0   0  |    0   1  |   73.17  134 |   73.14  136 |   73.40  134 |   74.52  125  MVC
 134  Arkansas State          =  73.14    7   2   67.25( 318)    0   1  |    0   1  |   73.02  137 |   73.29  130 |   73.41  132 |   75.13  115  SUN BELT
 135  Furman                  =  73.14    7   2   68.66( 277)    0   0  |    0   0  |   73.20  133 |   73.20  133 |   72.75  140 |   73.70  136  SOCON
 136  Kennesaw State          =  73.10    5   3   66.92( 328)    0   1  |    0   1  |   73.13  135 |   72.88  139 |   73.39  135 |   72.80  149  CUSA
 137  Fordham                 =  73.07    7   2   67.22( 319)    0   1  |    0   1  |   73.06  136 |   73.15  135 |   73.01  138 |   74.79  121  A10
 138  Portland State          =  73.05    5   4   75.07(  71)    0   0  |    0   1  |   72.96  138 |   73.19  134 |   73.16  136 |   74.07  131  BIG SKY
 139  Hawai'i                 =  72.97    4   3   70.90( 211)    0   0  |    0   0  |   72.86  140 |   72.93  138 |   73.53  130 |   74.32  128  MOUNTAIN WEST
 140  UAB                     =  72.94    5   4   69.70( 247)    0   0  |    0   0  |   72.87  139 |   72.84  140 |   73.43  131 |   73.63  137  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 141  App State               =  72.74    5   4   75.96(  58)    0   0  |    0   1  |   72.81  141 |   72.80  142 |   72.35  147 |   73.59  140  SUN BELT
 142  Towson                  =  72.72    5   4   69.52( 253)    0   0  |    0   0  |   72.68  145 |   72.82  141 |   72.74  141 |   72.20  159  CAA
 143  Marshall                =  72.70    5   5   69.19( 267)    0   0  |    0   2  |   72.78  142 |   72.78  143 |   72.18  150 |   70.36  188  SUN BELT
 144  James Madison           =  72.61    5   3   71.46( 190)    0   0  |    0   0  |   72.73  144 |   72.59  145 |   72.16  151 |   72.05  161  SUN BELT
 145  Tennessee Tech          =  72.59    7   2   70.79( 214)    0   0  |    0   1  |   72.76  143 |   72.51  147 |   71.97  157 |   70.59  181  SOCON
 146  Duquesne                =  72.57    5   3   67.20( 320)    0   0  |    0   0  |   72.57  147 |   72.55  146 |   72.59  144 |   73.37  142  A10
 147  William & Mary          =  72.55    4   3   72.04( 176)    0   1  |    0   1  |   72.50  149 |   72.67  144 |   72.56  145 |   73.61  138  CAA
 148  Cal State Fullerton     =  72.43    4   3   72.50( 157)    0   1  |    0   2  |   72.50  148 |   72.40  148 |   72.15  152 |   72.41  155  BIG WEST
 149  Columbia                =  72.41    6   3   66.63( 336)    0   1  |    0   1  |   72.59  146 |   72.02  154 |   72.39  146 |   71.97  163  IVY
 150  Yale                    =  72.34    5   5   73.28( 129)    0   0  |    0   1  |   72.28  151 |   72.29  149 |   72.71  142 |   75.06  118  IVY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 151  Central Arkansas        =  72.24    3   4   82.11(  13)    0   1  |    0   4  |   72.33  150 |   72.24  150 |   71.89  158 |   72.92  146  UAC
 152  Charleston              =  72.19    4   3   70.77( 215)    0   0  |    0   0  |   72.22  152 |   72.22  151 |   72.03  155 |   72.13  160  CAA
 153  Fresno State            =  72.18    6   3   67.94( 300)    0   0  |    0   0  |   72.10  153 |   72.13  152 |   72.65  143 |   74.47  126  PAC-12
 154  Valparaiso              =  72.02    4   4   72.33( 163)    0   0  |    1   0  |   72.05  154 |   72.04  153 |   71.82  159 |   72.60  153  MVC
 155  UT Rio Grande Valley    =  71.89    4   3   71.49( 188)    0   0  |    0   0  |   71.82  157 |   71.82  156 |   72.30  149 |   73.85  134  SOUTHLAND
 156  Loyola Marymount        =  71.86    4   5   68.21( 293)    0   0  |    0   0  |   71.83  156 |   71.81  157 |   72.09  153 |   70.51  186  WCC
 157  Pennsylvania            =  71.85    5   4   69.99( 237)    0   1  |    0   1  |   71.81  158 |   71.83  155 |   72.06  154 |   72.67  151  IVY
 158  UT Martin               =  71.79    4   3   72.28( 164)    0   0  |    0   0  |   71.91  155 |   71.76  158 |   71.34  167 |   70.56  183  OVC
 159  San Francisco           =  71.63    6   4   67.49( 311)    0   0  |    0   0  |   71.59  160 |   71.64  161 |   71.77  162 |   73.14  143  WCC
 160  Texas A&M-Corpus Christ =  71.57    2   5   77.04(  46)    0   0  |    0   1  |   71.54  161 |   71.53  164 |   71.80  161 |   70.12  195  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 161  Northern Iowa           =  71.55    3   6   74.29(  93)    0   2  |    0   2  |   71.36  165 |   71.59  162 |   72.31  148 |   74.14  130  MVC
 162  Toledo                  =  71.55    4   5   73.64( 113)    0   1  |    0   1  |   71.52  164 |   71.65  160 |   71.48  164 |   72.71  150  MAC
 163  Rice                    =  71.50    6   3   72.91( 141)    0   0  |    0   0  |   71.52  163 |   71.48  165 |   71.48  165 |   73.09  145  AMERICAN
 164  Kent State              =  71.44    4   3   71.90( 178)    0   0  |    0   0  |   71.19  171 |   71.73  159 |   72.01  156 |   72.65  152  MAC
 165  Old Dominion            =  71.43    7   2   67.81( 305)    0   1  |    0   1  |   71.52  162 |   71.54  163 |   70.81  179 |   72.33  158  SUN BELT
 166  Lamar                   =  71.38    3   3   65.77( 346)    0   0  |    0   0  |   71.62  159 |   71.00  173 |   71.07  172 |   67.86  238  SOUTHLAND
 167  Cornell                 =  71.36    4   4   69.68( 248)    0   0  |    0   0  |   71.32  166 |   71.19  170 |   71.82  160 |   70.97  175  IVY
 168  Georgia Tech            =  71.33    6   3   63.04( 362)    0   0  |    0   1  |   71.31  168 |   71.35  166 |   71.41  166 |   72.36  157  ACC
 169  Tennessee State         =  71.31    2   4   80.34(  21)    0   1  |    0   2  |   71.25  169 |   71.24  169 |   71.69  163 |   70.14  194  OVC
 170  South Dakota State      =  71.27    4   4   69.88( 243)    0   0  |    0   0  |   71.31  167 |   71.29  167 |   71.04  174 |   70.53  185  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 171  UT Arlington            =  71.25    4   3   71.13( 202)    0   0  |    0   0  |   71.25  170 |   71.28  168 |   71.22  168 |   72.50  154  UAC
 172  Siena                   =  71.10    6   3   70.49( 225)    0   1  |    0   1  |   71.07  174 |   71.15  171 |   71.12  171 |   73.12  144  METRO
 173  Colgate                 =  70.94    4   4   74.39(  91)    0   1  |    0   1  |   71.09  172 |   70.44  183 |   71.18  169 |   70.10  197  PATRIOT
 174  Massachusetts           =  70.92    4   3   66.88( 329)    0   0  |    0   0  |   70.97  176 |   70.93  175 |   70.69  182 |   69.88  202  MAC
 175  San José State          =  70.91    5   4   69.00( 273)    0   0  |    0   0  |   70.98  175 |   70.74  179 |   70.91  176 |   70.53  184  MOUNTAIN WEST
 176  Cal State Northridge    =  70.89    3   4   72.13( 171)    0   0  |    0   0  |   70.87  177 |   70.83  176 |   71.12  170 |   70.43  187  BIG WEST
 177  Loyola Chicago          =  70.89    4   4   70.99( 209)    0   0  |    0   0  |   71.08  173 |   70.79  177 |   70.27  185 |   68.70  225  A10
 178  Bowling Green           =  70.76    5   4   67.13( 322)    0   0  |    0   1  |   70.64  180 |   70.96  174 |   70.89  177 |   71.41  167  MAC
 179  Drake                   =  70.75    4   5   70.09( 234)    0   1  |    0   1  |   70.68  178 |   70.77  178 |   71.02  175 |   69.94  199  MVC
 180  Hofstra                 =  70.74    2   7   74.91(  75)    0   0  |    0   2  |   70.50  181 |   71.12  172 |   71.06  173 |   70.96  176  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 181  Princeton               =  70.62    6   3   72.14( 169)    0   0  |    0   0  |   70.64  179 |   70.66  180 |   70.47  183 |   71.75  165  IVY
 182  Temple                  =  70.41    3   6   71.20( 200)    0   0  |    0   0  |   70.27  184 |   70.51  181 |   70.82  178 |   70.22  192  AMERICAN
 183  Ohio                    =  70.41    5   3   69.61( 250)    0   0  |    0   1  |   70.45  182 |   70.45  182 |   70.17  188 |   70.80  178  MAC
 184  Middle Tennessee        =  70.40    5   4   71.01( 207)    0   1  |    0   1  |   70.34  183 |   70.33  184 |   70.78  180 |   72.40  156  CUSA
 185  Idaho                   =  70.32    1   6   74.65(  85)    0   0  |    0   0  |   70.24  185 |   70.29  185 |   70.76  181 |   68.91  223  BIG SKY
 186  Campbell                =  70.15    4   5   72.33( 162)    0   0  |    0   1  |   70.10  187 |   70.14  187 |   70.42  184 |   70.57  182  CAA
 187  East Tennessee State    =  70.12    4   4   69.36( 260)    0   0  |    0   1  |   70.14  186 |   70.14  186 |   69.99  190 |   71.03  172  SOCON
 188  Howard                  =  70.06    5   4   69.16( 269)    0   0  |    0   0  |   70.03  189 |   70.07  189 |   70.15  189 |   71.12  170  MEAC
 189  UTEP                    =  70.04    6   3   66.73( 332)    0   0  |    0   0  |   70.08  188 |   70.13  188 |   69.73  193 |   69.76  204  MOUNTAIN WEST
 190  Samford                 =  70.01    4   3   73.19( 132)    0   0  |    0   0  |   69.99  190 |   69.98  190 |   70.17  187 |   71.42  166  SOCON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 191  Mercer                  =  69.78    4   5   74.62(  87)    0   0  |    0   1  |   69.76  192 |   69.77  192 |   69.90  191 |   71.00  173  SOCON
 192  Western Michigan        =  69.76    5   2   68.29( 291)    0   0  |    0   0  |   69.89  191 |   69.86  191 |   68.99  207 |   69.49  208  MAC
 193  Merrimack               =  69.74    3   6   70.86( 212)    0   1  |    0   1  |   69.66  193 |   69.66  193 |   70.25  186 |   68.05  234  METRO
 194  Florida International   =  69.55    5   3   67.09( 323)    0   0  |    0   0  |   69.54  194 |   69.56  194 |   69.56  196 |   71.10  171  CUSA
 195  Stony Brook             =  69.52    5   2   66.21( 339)    0   0  |    0   0  |   69.50  195 |   69.49  195 |   69.61  195 |   70.36  189  CAA
 196  Radford                 =  69.27    3   6   73.87( 104)    0   1  |    0   1  |   69.29  198 |   69.30  196 |   69.14  202 |   67.14  252  BIG SOUTH
 197  Delaware                =  69.23    4   4   72.99( 139)    0   1  |    0   1  |   69.27  199 |   69.19  200 |   69.14  203 |   68.64  229  CUSA
 198  Elon                    =  69.23    4   5   73.64( 115)    0   0  |    0   1  |   69.32  197 |   69.23  198 |   68.83  212 |   68.92  222  CAA
 199  Northern Illinois       =  69.19    7   3   72.66( 152)    0   0  |    0   1  |   69.36  196 |   69.11  204 |   68.60  220 |   69.66  206  HORIZON
 200  Portland                =  69.19    3   5   73.95( 102)    0   0  |    0   0  |   69.14  201 |   69.20  199 |   69.38  197 |   70.32  190  WCC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 201  New Mexico State        =  69.14    1   7   75.24(  67)    0   1  |    0   2  |   69.07  203 |   69.05  205 |   69.63  194 |   66.99  254  CUSA
 202  Louisiana Tech          =  69.14    4   4   69.74( 245)    0   0  |    0   1  |   69.12  202 |   69.17  201 |   69.16  201 |   70.11  196  SUN BELT
 203  American University     =  69.11    5   4   71.24( 198)    0   0  |    0   1  |   69.16  200 |   69.14  203 |   68.86  209 |   69.18  214  PATRIOT
 204  Denver                  =  68.90    1   7   75.56(  63)    0   1  |    0   1  |   68.93  204 |   68.88  208 |   68.80  213 |   65.30  280  WCC
 205  UC San Diego            =  68.87    3   5   71.77( 180)    0   1  |    0   1  |   68.78  210 |   68.87  209 |   69.28  198 |   71.27  168  BIG WEST
 206  Monmouth                =  68.86    1   8   79.89(  28)    0   1  |    0   3  |   68.88  206 |   68.82  210 |   68.83  211 |   68.17  233  CAA
 207  Florida Gulf Coast      =  68.86    2   6   74.73(  82)    0   0  |    0   1  |   68.91  205 |   68.91  207 |   68.52  224 |   66.56  262  ATLANTIC SUN
 208  Queens University       =  68.83    5   5   76.10(  56)    0   2  |    0   4  |   68.64  215 |   69.14  202 |   69.07  204 |   71.99  162  ATLANTIC SUN
 209  Austin Peay             =  68.83    0   6   77.38(  43)    0   0  |    0   0  |   68.86  208 |   68.80  211 |   68.75  215 |   67.49  245  UAC
 210  Buffalo                 =  68.81    2   5   74.81(  77)    0   0  |    0   1  |   68.77  211 |   68.78  213 |   69.06  205 |   68.67  226  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 211  UC Davis                =  68.79    5   4   65.73( 347)    0   0  |    0   0  |   68.70  212 |   68.73  214 |   69.25  199 |   69.46  210  MOUNTAIN WEST
 212  Pepperdine              =  68.78    4   4   68.57( 278)    0   0  |    0   0  |   68.87  207 |   68.78  212 |   68.39  229 |   67.27  248  WCC
 213  Troy                    =  68.71    4   6   71.57( 186)    0   0  |    0   2  |   68.67  213 |   68.66  216 |   68.99  206 |   70.15  193  SUN BELT
 214  Eastern Michigan        =  68.70    5   3   69.03( 272)    0   0  |    0   0  |   68.80  209 |   68.51  221 |   68.67  216 |   70.02  198  MAC
 215  South Alabama           =  68.70    6   5   69.21( 266)    0   0  |    0   0  |   68.57  219 |   68.97  206 |   68.77  214 |   70.66  179  SUN BELT
 216  Bradley                 =  68.69    2   6   71.05( 205)    0   0  |    0   0  |   68.61  217 |   68.59  219 |   69.22  200 |   69.64  207  MVC
 217  Jacksonville State      =  68.66    4   5   70.31( 227)    0   1  |    0   1  |   68.60  218 |   68.66  215 |   68.89  208 |   69.45  211  CUSA
 218  Montana                 =  68.66    2   5   79.87(  29)    0   1  |    0   1  |   68.39  221 |   69.27  197 |   68.66  217 |   70.61  180  BIG SKY
 219  Western Carolina        =  68.64    2   5   76.21(  53)    0   0  |    0   1  |   68.65  214 |   68.65  217 |   68.57  222 |   67.68  240  SOCON
 220  Cal Poly                =  68.62    2   5   79.29(  32)    0   1  |    0   1  |   68.62  216 |   68.62  218 |   68.59  221 |   69.25  213  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 221  Boston University       =  68.48    6   3   69.17( 268)    0   0  |    0   0  |   68.54  220 |   68.52  220 |   68.18  232 |   69.92  200  PATRIOT
 222  Tulane                  =  68.41    4   5   67.53( 309)    0   0  |    0   0  |   68.38  222 |   68.34  225 |   68.64  218 |   67.56  243  AMERICAN
 223  Long Beach State        =  68.37    4   5   75.02(  73)    0   1  |    0   1  |   68.33  223 |   68.37  223 |   68.51  225 |   70.27  191  BIG WEST
 224  Youngstown State        =  68.35    5   4   72.75( 149)    0   0  |    0   2  |   68.30  224 |   68.36  224 |   68.50  226 |   71.84  164  HORIZON
 225  Harvard                 =  68.10    1   8   72.38( 159)    0   1  |    0   1  |   68.06  227 |   68.02  231 |   68.40  228 |   66.04  269  IVY
 226  Idaho State             =  68.09    2   6   77.40(  42)    0   1  |    0   1  |   68.02  228 |   68.07  229 |   68.47  227 |   67.09  253  BIG SKY
 227  California Baptist      =  68.09    4   5   67.74( 306)    0   0  |    0   0  |   67.56  239 |   68.42  222 |   69.77  192 |   70.99  174  BIG WEST
 228  Green Bay               =  68.09    3   6   73.43( 121)    0   0  |    0   2  |   68.10  225 |   68.13  226 |   67.97  234 |   67.88  237  HORIZON
 229  North Dakota State      =  68.07    1   9   74.13(  96)    0   0  |    0   1  |   67.94  231 |   67.98  232 |   68.84  210 |   67.34  246  SUMMIT
 230  Indiana State           =  68.06    3   4   68.02( 299)    0   0  |    0   0  |   67.98  229 |   67.98  234 |   68.55  223 |   68.66  228  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 231  Tarleton State          =  68.06    3   4   73.97( 101)    0   0  |    0   2  |   67.97  230 |   68.11  227 |   68.32  230 |   69.46  209  UAC
 232  Utah Tech               =  68.03    2   6   79.37(  31)    0   1  |    0   1  |   67.93  232 |   67.98  233 |   68.61  219 |   69.06  218  BIG SKY
 233  UMass Lowell            =  68.00    5   5   72.73( 150)    0   0  |    0   1  |   68.09  226 |   68.09  228 |   67.45  237 |   66.82  259  AM. EAST
 234  La Salle                =  67.86    5   4   67.68( 307)    0   1  |    0   1  |   67.78  235 |   67.80  236 |   68.30  231 |   69.67  205  A10
 235  Eastern Washington      =  67.80    1   8   80.06(  27)    0   0  |    0   0  |   67.71  237 |   68.04  230 |   67.77  235 |   69.08  216  BIG SKY
 236  Chattanooga             =  67.77    4   4   69.05( 271)    0   1  |    0   1  |   67.90  233 |   67.91  235 |   66.94  248 |   66.00  270  SOCON
 237  Drexel                  =  67.73    4   5   70.13( 233)    0   1  |    0   1  |   67.72  236 |   67.73  237 |   67.75  236 |   69.03  219  CAA
 238  Bethune-Cookman         =  67.70    0   8   82.36(  11)    0   1  |    0   2  |   67.79  234 |   67.73  238 |   67.28  241 |   63.64  301  SWAC
 239  Houston Christian       =  67.55    5   2   64.20( 359)    0   0  |    0   0  |   67.60  238 |   67.55  239 |   67.33  240 |   67.16  251  SOUTHLAND
 240  Northeastern            =  67.45    3   6   74.01( 100)    0   1  |    0   1  |   67.45  240 |   67.45  242 |   67.45  238 |   66.16  266  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 241  Oral Roberts            =  67.42    3   4   77.08(  45)    0   0  |    0   1  |   67.40  241 |   67.50  240 |   67.40  239 |   67.81  239  SUMMIT
 242  East Carolina           =  67.28    4   5   66.30( 338)    0   0  |    0   0  |   67.30  242 |   67.28  243 |   67.22  242 |   66.30  264  AMERICAN
 243  Lipscomb                =  67.05    3   7   76.11(  55)    0   1  |    0   4  |   67.06  244 |   67.04  245 |   67.06  244 |   68.23  232  ATLANTIC SUN
 244  Northern Arizona        =  67.02    2   6   78.26(  35)    0   1  |    0   1  |   67.10  243 |   66.98  246 |   66.73  256 |   65.12  283  BIG SKY
 245  Missouri State          =  66.99    2   3   67.48( 312)    0   0  |    0   0  |   66.77  249 |   67.48  241 |   67.00  245 |   68.67  227  CUSA
 246  Northern Colorado       =  66.97    3   5   71.67( 184)    0   1  |    0   1  |   66.76  251 |   66.91  247 |   68.02  233 |   71.12  169  BIG SKY
 247  Georgia State           =  66.97    3   6   68.41( 288)    0   0  |    0   0  |   67.02  245 |   67.06  244 |   66.58  261 |   63.34  306  SUN BELT
 248  Evansville              =  66.85    4   4   69.89( 242)    0   0  |    0   1  |   66.90  246 |   66.76  249 |   66.81  253 |   66.86  258  MVC
 249  UC Riverside            =  66.81    2   5   72.44( 158)    0   0  |    0   0  |   66.82  248 |   66.87  248 |   66.64  257 |   66.26  265  BIG WEST
 250  North Carolina A&T      =  66.79    4   2   62.27( 364)    0   0  |    0   0  |   66.87  247 |   66.53  257 |   66.98  246 |   66.10  267  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 251  Charleston Southern     =  66.77    4   6   69.33( 261)    0   0  |    0   0  |   66.76  250 |   66.76  250 |   66.87  250 |   66.94  256  BIG SOUTH
 252  North Dakota            =  66.68    5   4   70.27( 228)    0   0  |    0   1  |   66.57  253 |   66.71  253 |   67.10  243 |   68.92  221  SUMMIT
 253  Central Michigan        =  66.61    3   5   74.79(  79)    0   0  |    0   1  |   66.65  252 |   66.73  252 |   66.23  267 |   67.64  242  MAC
 254  Vermont                 =  66.55    2   8   69.62( 249)    0   0  |    0   0  |   66.55  254 |   66.60  255 |   66.45  265 |   63.98  297  AM. EAST
 255  Wofford                 =  66.52    3   6   73.38( 126)    0   1  |    0   2  |   66.42  257 |   66.50  258 |   66.96  247 |   67.56  244  SOCON
 256  Milwaukee               =  66.49    1   8   81.63(  16)    0   1  |    0   3  |   66.49  255 |   66.73  251 |   66.04  268 |   65.59  276  HORIZON
 257  Southern Miss           =  66.47    4   6   70.20( 230)    0   1  |    0   1  |   66.47  256 |   66.45  260 |   66.51  264 |   67.89  235  SUN BELT
 258  Quinnipiac              =  66.42    2   6   68.39( 289)    0   1  |    0   1  |   66.33  259 |   66.39  262 |   66.83  252 |   65.14  281  METRO
 259  Bellarmine              =  66.41    5   6   74.51(  90)    0   1  |    0   2  |   66.38  258 |   66.41  261 |   66.52  263 |   68.75  224  ATLANTIC SUN
 260  Oakland                 =  66.38    1  10   83.39(   8)    0   3  |    0   4  |   66.19  261 |   66.55  256 |   66.86  251 |   68.28  230  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 261  Georgia Southern        =  66.32    3   7   69.31( 262)    0   0  |    0   0  |   66.27  260 |   66.34  263 |   66.53  262 |   66.06  268  SUN BELT
 262  Fairfield               =  66.23    6   2   62.92( 363)    0   0  |    0   0  |   65.96  264 |   66.46  259 |   66.93  249 |   69.29  212  METRO
 263  Abilene Christian       =  66.17    3   4   71.32( 192)    0   0  |    0   0  |   66.13  262 |   66.13  265 |   66.38  266 |   67.88  236  UAC
 264  UNC Asheville           =  66.15    3   6   71.47( 189)    0   0  |    0   1  |   66.06  263 |   66.04  266 |   66.77  255 |   66.94  257  BIG SOUTH
 265  Omaha                   =  66.03    3   5   73.05( 137)    0   2  |    0   2  |   65.80  266 |   66.27  264 |   66.59  259 |   67.16  250  SUMMIT
 266  Robert Morris           =  65.95    1   8   75.05(  72)    0   0  |    0   1  |   65.81  265 |   65.81  268 |   66.80  254 |   67.33  247  HORIZON
 267  Northern Kentucky       =  65.88    4   5   70.02( 236)    0   0  |    0   2  |   65.38  273 |   66.63  254 |   66.58  260 |   69.89  201  HORIZON
 268  Winthrop                =  65.86    1   8   68.07( 297)    0   1  |    0   1  |   65.74  269 |   65.74  271 |   66.61  258 |   64.95  285  BIG SOUTH
 269  Purdue Fort Wayne       =  65.79    4   4   65.32( 349)    0   0  |    0   0  |   65.70  270 |   65.97  267 |   65.86  270 |   66.97  255  HORIZON
 270  Longwood                =  65.79    4   4   67.90( 301)    0   0  |    0   0  |   65.78  267 |   65.79  269 |   65.82  271 |   67.18  249  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 271  Cal State Bakersfield   =  65.68    4   4   68.48( 283)    0   0  |    0   0  |   65.78  268 |   65.76  270 |   65.13  284 |   64.17  294  BIG WEST
 272  Sacramento State        =  65.44    0   6   76.88(  47)    0   0  |    0   0  |   65.44  271 |   65.45  272 |   65.44  276 |   63.77  298  BIG WEST
 273  Dartmouth               =  65.43    2   5   68.08( 295)    0   0  |    0   0  |   65.40  272 |   65.43  273 |   65.58  275 |   64.17  295  IVY
 274  Northwestern State      =  65.36    2   5   75.42(  64)    0   0  |    0   1  |   65.32  274 |   65.29  274 |   65.68  272 |   65.60  275  SOUTHLAND
 275  Marist                  =  65.33    3   5   65.20( 350)    0   0  |    0   0  |   65.30  275 |   65.23  276 |   65.67  273 |   66.50  263  METRO
 276  Iona                    =  65.22    4   6   66.31( 337)    0   1  |    0   1  |   65.18  276 |   65.26  275 |   65.32  280 |   65.50  278  METRO
 277  Long Island University  =  65.17    1   9   74.62(  88)    0   0  |    0   0  |   65.14  277 |   65.12  277 |   65.42  277 |   65.13  282  NEC
 278  Presbyterian            =  65.09    2   6   74.71(  84)    0   0  |    0   2  |   65.05  278 |   65.02  280 |   65.36  278 |   65.52  277  BIG SOUTH
 279  Weber State             =  65.03    2   7   74.20(  95)    0   1  |    0   1  |   64.82  283 |   65.02  279 |   65.95  269 |   67.66  241  BIG SKY
 280  South Dakota            =  65.03    3   7   68.51( 281)    0   1  |    0   1  |   64.94  280 |   65.08  278 |   65.36  279 |   64.20  293  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 281  Ball State              =  64.97    2   5   73.65( 111)    0   0  |    0   1  |   64.94  279 |   64.91  281 |   65.21  282 |   64.91  286  MAC
 282  LSU New Orleans         =  64.89    1   6   75.33(  65)    0   2  |    0   3  |   64.77  284 |   64.77  283 |   65.63  274 |   66.58  260  SOUTHLAND
 283  SIU Edwardsville        =  64.89    2   6   72.06( 175)    0   1  |    0   2  |   64.90  281 |   64.70  284 |   65.17  283 |   64.83  290  OVC
 284  Grambling               =  64.82    3   5   73.74( 109)    0   1  |    0   1  |   64.83  282 |   64.81  282 |   64.81  287 |   65.86  272  SWAC
 285  Southeast Missouri Stat =  64.74    1   6   73.42( 123)    0   0  |    0   0  |   64.72  285 |   64.70  285 |   64.90  286 |   64.90  288  OVC
 286  Lindenwood              =  64.57    1   7   73.83( 105)    0   1  |    0   2  |   64.63  286 |   64.09  291 |   65.23  281 |   63.68  300  OVC
 287  IU Indianapolis         =  64.41    5   4   66.87( 330)    0   0  |    0   0  |   64.42  289 |   64.46  286 |   64.28  294 |   65.82  273  HORIZON
 288  Eastern Kentucky        =  64.39    1   5   71.73( 182)    0   0  |    0   0  |   64.55  288 |   64.09  290 |   64.27  295 |   63.72  299  UAC
 289  East Texas A&M          =  64.35    3   5   77.46(  40)    0   0  |    0   0  |   64.42  290 |   64.34  287 |   64.06  296 |   68.24  231  SOUTHLAND
 290  Lehigh                  =  64.29    4   5   66.73( 333)    0   0  |    0   1  |   64.57  287 |   63.62  298 |   64.36  292 |   64.86  289  PATRIOT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 291  UMBC                    =  64.16    4   6   73.67( 110)    0   1  |    0   2  |   64.04  292 |   64.02  293 |   64.99  285 |   68.99  220  AM. EAST
 292  Nicholls                =  64.16    1   8   72.51( 155)    0   0  |    0   1  |   64.14  291 |   64.13  289 |   64.30  293 |   64.16  296  SOUTHLAND
 293  Coastal Carolina        =  64.11    3   6   70.62( 221)    0   2  |    0   2  |   63.93  294 |   64.26  288 |   64.58  289 |   65.98  271  SUN BELT
 294  Lafayette               =  64.02    3   6   68.50( 282)    0   0  |    0   0  |   64.03  293 |   64.01  294 |   64.03  297 |   62.26  321  PATRIOT
 295  SE Louisiana            =  63.95    4   5   77.55(  39)    0   0  |    0   3  |   63.81  295 |   64.02  292 |   64.38  291 |   69.13  215  SOUTHLAND
 296  Brown                   =  63.74    3   7   66.20( 340)    0   0  |    0   0  |   63.72  296 |   63.68  297 |   63.97  298 |   62.42  318  IVY
 297  UNC Greensboro          =  63.69    2   6   69.54( 252)    0   0  |    0   0  |   63.71  297 |   63.70  296 |   63.57  300 |   62.24  322  SOCON
 298  Incarnate Word          =  63.61    0   8   76.44(  49)    0   0  |    0   1  |   63.48  298 |   63.43  302 |   64.53  290 |   63.36  305  SOUTHLAND
 299  Navy                    =  63.54    4   5   66.11( 342)    0   0  |    0   0  |   63.15  303 |   63.83  295 |   64.67  288 |   69.08  217  PATRIOT
 300  Sacred Heart            =  63.53    3   4   66.94( 327)    0   0  |    0   0  |   63.46  299 |   63.52  299 |   63.88  299 |   64.67  291  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 301  Alabama A&M             =  63.41    3   3   66.03( 343)    0   0  |    0   0  |   63.38  301 |   63.44  301 |   63.51  302 |   63.60  302  SWAC
 302  New Hampshire           =  63.35    5   5   67.45( 313)    0   0  |    0   0  |   63.38  300 |   63.45  300 |   63.04  307 |   63.43  304  AM. EAST
 303  Prairie View A&M        =  63.22    0   6   87.10(   2)    0   2  |    0   3  |   63.25  302 |   63.23  303 |   63.11  305 |   62.31  320  SWAC
 304  Little Rock             =  63.13    2   5   70.54( 224)    0   0  |    0   0  |   63.14  304 |   63.16  304 |   63.04  306 |   63.22  309  UAC
 305  Southern Utah           =  63.11    0   8   75.18(  69)    0   1  |    0   1  |   63.04  305 |   63.08  305 |   63.44  303 |   62.16  324  BIG SKY
 306  Hampton                 =  63.03    0   8   72.90( 142)    0   0  |    0   0  |   63.00  307 |   63.02  306 |   63.20  304 |   61.80  328  CAA
 307  Kansas City             =  62.88    4   5   68.77( 275)    0   0  |    0   0  |   63.01  306 |   62.96  307 |   62.21  317 |   61.31  336  SUMMIT
 308  Jacksonville            =  62.70    1   7   76.22(  52)    0   1  |    0   3  |   62.68  309 |   62.68  309 |   62.82  308 |   62.16  325  ATLANTIC SUN
 309  Saint Peter's           =  62.60    1   7   70.68( 218)    0   0  |    0   0  |   62.46  311 |   62.40  311 |   63.54  301 |   63.20  311  METRO
 310  Louisiana               =  62.56    0   6   73.50( 119)    0   0  |    0   1  |   62.55  310 |   62.48  310 |   62.72  309 |   60.75  339  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 311  Wagner                  =  62.43    0   7   87.00(   3)    0   2  |    0   3  |   62.45  312 |   62.31  313 |   62.56  311 |   63.26  308  NEC
 312  Central Connecticut     =  62.32    3   4   69.97( 238)    0   0  |    0   0  |   62.02  317 |   62.88  308 |   62.58  310 |   65.64  274  NEC
 313  UTSA                    =  62.29    4   5   65.90( 345)    0   0  |    0   0  |   62.77  308 |   61.23  326 |   62.20  318 |   62.70  316  AMERICAN
 314  Stetson                 =  62.25    0   7   86.87(   4)    0   2  |    0   3  |   62.25  313 |   62.23  315 |   62.30  314 |   62.24  323  ATLANTIC SUN
 315  Mercyhurst              =  62.22    3   6   73.30( 128)    0   0  |    0   2  |   62.19  315 |   62.14  316 |   62.49  312 |   64.98  284  NEC
 316  Bryant                  =  62.15    3   6   69.96( 239)    0   0  |    0   0  |   62.20  314 |   62.24  314 |   61.77  322 |   61.44  335  AM. EAST
 317  Alabama State           =  62.04    1   4   80.10(  26)    0   0  |    0   1  |   62.06  316 |   62.04  317 |   61.97  320 |   63.29  307  SWAC
 318  Le Moyne                =  61.97    2   7   69.72( 246)    0   1  |    0   2  |   61.97  319 |   61.82  319 |   62.27  316 |   61.74  330  NEC
 319  North Alabama           =  61.88    2   3   80.16(  24)    0   1  |    0   1  |   61.98  318 |   61.95  318 |   61.37  327 |   63.20  310  UAC
 320  Morehead State          =  61.76    2   7   70.94( 210)    0   1  |    0   1  |   61.65  320 |   61.66  322 |   62.42  313 |   63.10  312  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 321  Cleveland State         =  61.76    3   5   71.82( 179)    0   0  |    0   1  |   61.44  323 |   62.37  312 |   62.01  319 |   64.45  292  HORIZON
 322  The Citadel             =  61.55    3   5   70.63( 220)    0   0  |    0   0  |   61.55  321 |   61.52  323 |   61.63  324 |   61.93  327  SOCON
 323  Chicago State           =  61.46    4   8   75.85(  60)    0   1  |    0   2  |   61.51  322 |   61.08  329 |   61.91  321 |   64.91  287  NEC
 324  Fairleigh Dickinson     =  61.35    5   3   70.47( 226)    0   1  |    0   1  |   61.10  328 |   61.75  320 |   61.70  323 |   66.57  261  NEC
 325  West Florida            =  61.30    1   7   72.15( 168)    0   0  |    0   1  |   61.33  324 |   61.38  324 |   60.99  331 |   59.15  350  ATLANTIC SUN
 326  Southern                =  61.21    0   8   88.04(   1)    0   3  |    0   5  |   61.12  327 |   61.28  325 |   61.49  326 |   63.43  303  SWAC
 327  Air Force               =  61.19    4   4   67.35( 316)    0   0  |    0   0  |   61.26  325 |   61.12  327 |   60.99  332 |   62.94  314  MOUNTAIN WEST
 328  North Florida           =  61.12    3   5   71.30( 193)    0   2  |    0   2  |   61.14  326 |   61.11  328 |   61.07  329 |   63.06  313  ATLANTIC SUN
 329  Detroit Mercy           =  61.04    1   8   74.02(  98)    0   1  |    0   2  |   60.46  335 |   61.71  321 |   62.29  315 |   65.36  279  HORIZON
 330  Binghamton              =  61.04    5   4   66.64( 335)    0   0  |    0   0  |   61.08  329 |   61.04  330 |   60.82  335 |   62.32  319  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 331  New Haven               =  61.03    3   5   69.27( 264)    0   0  |    0   0  |   61.07  330 |   60.93  331 |   61.05  330 |   62.79  315  NEC
 332  South Carolina Upstate  =  60.79    3   7   65.05( 352)    0   0  |    0   0  |   60.65  332 |   60.67  333 |   61.60  325 |   61.55  332  BIG SOUTH
 333  Maine                   =  60.69    4   7   68.07( 296)    0   0  |    0   0  |   60.72  331 |   60.70  332 |   60.55  337 |   61.77  329  AM. EAST
 334  West Georgia            =  60.60    1   6   70.07( 235)    0   0  |    0   0  |   60.48  334 |   60.64  334 |   61.08  328 |   61.22  337  UAC
 335  Stonehill               =  60.47    2   6   74.74(  81)    0   1  |    0   1  |   60.38  336 |   60.43  337 |   60.89  334 |   61.94  326  NEC
 336  VMI                     =  60.44    4   5   64.59( 353)    0   0  |    0   0  |   60.55  333 |   60.43  336 |   59.99  340 |   58.61  351  SOCON
 337  Bucknell                =  60.33    2   9   73.27( 131)    0   1  |    0   1  |   60.28  338 |   60.18  338 |   60.79  336 |   61.70  331  PATRIOT
 338  Manhattan               =  60.32    3   7   67.03( 325)    0   1  |    0   1  |   60.33  337 |   59.97  339 |   60.92  333 |   60.81  338  METRO
 339  Army                    =  60.13    4   6   64.40( 355)    0   1  |    0   1  |   60.22  339 |   59.86  340 |   60.25  339 |   61.49  334  PATRIOT
 340  Mount St. Mary's        =  59.99    2   6   65.91( 344)    0   0  |    0   0  |   59.62  340 |   60.55  335 |   60.54  338 |   62.44  317  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 341  North Carolina Central  =  59.19    0   7   71.11( 203)    0   0  |    0   1  |   59.25  341 |   59.25  342 |   58.85  348 |   55.58  359  MEAC
 342  Southern Indiana        =  59.17    0   8   69.75( 244)    0   1  |    0   1  |   59.19  342 |   59.19  343 |   59.07  344 |   56.40  357  OVC
 343  UAlbany                 =  59.10    3   7   64.21( 358)    0   0  |    0   0  |   59.09  343 |   59.01  345 |   59.32  343 |   60.16  342  AM. EAST
 344  Norfolk State           =  59.06    1   9   74.87(  76)    0   0  |    0   1  |   58.84  345 |   59.30  341 |   59.54  341 |   60.53  340  MEAC
 345  Niagara                 =  59.05    3   6   66.80( 331)    0   1  |    0   2  |   58.95  344 |   59.04  344 |   59.48  342 |   60.11  343  METRO
 346  Texas Southern          =  58.61    0   8   80.33(  22)    0   0  |    0   2  |   58.58  346 |   58.59  346 |   58.79  349 |   59.41  349  SWAC
 347  Eastern Illinois        =  58.40    0   9   82.76(  10)    0   3  |    0   4  |   58.34  349 |   58.30  349 |   58.86  347 |   59.53  346  OVC
 348  Jackson State           =  58.40    2   6   82.23(  12)    0   1  |    0   3  |   58.48  347 |   58.43  347 |   57.99  351 |   61.54  333  SWAC
 349  Loyola Maryland         =  58.37    1   6   72.86( 145)    0   1  |    0   1  |   58.22  351 |   58.42  348 |   58.89  346 |   60.30  341  PATRIOT
 350  South Carolina State    =  58.36    3   6   68.54( 279)    0   0  |    0   0  |   58.44  348 |   58.28  350 |   58.18  350 |   59.46  347  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 351  UL Monroe               =  58.15    0  10   78.38(  34)    0   0  |    0   3  |   58.28  350 |   57.99  351 |   57.89  352 |   55.49  360  SUN BELT
 352  NJIT                    =  57.97    2   9   70.65( 219)    0   0  |    0   0  |   57.78  352 |   57.89  352 |   58.93  345 |   59.81  345  AM. EAST
 353  Delaware State          =  57.40    1   7   67.00( 326)    0   0  |    0   0  |   57.45  353 |   57.42  353 |   57.15  355 |   54.70  361  MEAC
 354  Western Illinois        =  57.33    1   9   69.40( 259)    0   0  |    0   2  |   57.38  354 |   57.27  354 |   57.21  354 |   53.87  363  OVC
 355  Coppin State            =  57.10    0   8   81.92(  14)    0   0  |    0   0  |   57.18  355 |   57.20  355 |   56.57  356 |   53.70  364  MEAC
 356  Holy Cross              =  56.75    1   9   67.40( 314)    0   0  |    0   0  |   56.62  357 |   56.65  357 |   57.48  353 |   57.70  354  PATRIOT
 357  Maryland Eastern Shore  =  56.73    0  10   76.33(  51)    0   0  |    0   0  |   56.70  356 |   57.01  356 |   56.34  357 |   56.84  356  MEAC
 358  Gardner-Webb            =  56.15    1   7   72.82( 147)    0   2  |    0   2  |   56.15  358 |   56.19  358 |   56.09  358 |   54.55  362  BIG SOUTH
 359  Morgan State            =  55.90    2   6   62.21( 365)    0   0  |    0   0  |   55.77  359 |   56.18  359 |   55.93  361 |   57.12  355  MEAC
 360  Rider                   =  55.44    2   8   71.53( 187)    0   2  |    0   3  |   55.33  360 |   55.35  360 |   56.08  359 |   58.44  352  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 05
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  4.14]                                               [  4.12]       [  4.14]       [  4.21]       [  3.25]
 361  Canisius                =  55.30    3   6   65.49( 348)    0   0  |    0   0  |   55.13  362 |   55.34  361 |   55.94  360 |   59.43  348  METRO
 362  Mississippi Valley Stat =  55.15    0   7   86.43(   5)    0   1  |    0   2  |   55.21  361 |   55.29  362 |   54.60  362 |   50.68  365  SWAC
 363  Florida A&M             =  53.28    0   9   71.76( 181)    0   0  |    0   1  |   53.12  363 |   53.07  363 |   54.37  363 |   57.73  353  SWAC
 364  Alcorn State            =  51.00    0  10   80.60(  20)    0   1  |    0   3  |   50.71  364 |   51.45  364 |   51.36  365 |   56.06  358  SWAC
 365  Arkansas-Pine Bluff     =  50.31    0   9   85.67(   6)    0   1  |    0   6  |   49.75  365 |   50.87  365 |   51.63  364 |   60.01  344  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         85.88     16   Vanderbilt
   2  BIG 12                      85.86     16   Houston
   3  BIG TEN                     85.17     18   Illinois
   4  BIG EAST                    83.81     11   St. John's
   5  ACC                         83.26     18   Duke
   6  PAC-12                      81.13      9   Utah State
   7  A10                         76.31     14   Saint Louis
   8  MOUNTAIN WEST               74.88     10   New Mexico
   9  WCC                         74.58     10   Saint Mary's
  10  AMERICAN                    73.92     13   Wichita State
  11  MVC                         72.42     11   Murray State
  12  CUSA                        71.20     10   Sam Houston
  13  MAC                         70.66     12   Akron
  14  BIG WEST                    70.30     12   UC Santa Barbara
  15  CAA                         69.71     13   UNC Wilmington
  16  IVY                         69.48      8   Columbia
  17  SOUTHLAND                   68.50     12   McNeese
  18  BIG SKY                     68.44     11   Montana State
  19  SUN BELT                    68.13     14   Arkansas State
  20  SOCON                       67.66     11   Furman
  21  SUMMIT                      67.60      8   St. Thomas
  22  HORIZON                     66.79     12   Wright State
  23  BIG SOUTH                   66.37      9   High Point
  24  UAC                         66.28      9   Central Arkansas
  25  ATLANTIC SUN                64.81      8   Florida Gulf Coast
  26  OVC                         63.77      9   UT Martin
  27  PATRIOT                     63.60     10   Colgate
  28  METRO                       63.10     13   Siena
  29  AM. EAST                    62.56      9   UMass Lowell
  30  NEC                         62.05      9   Long Island University
  31  MEAC                        59.22      8   Howard
  32  SWAC                        59.10     12   Bethune-Cookman
```
