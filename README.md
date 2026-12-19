# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- [OLRE, Brady West's NCAA tournament rating (expected tournament wins), revived](docs/OLRE.md)
- [Injury adjustment: a team's rating without a player, from the player ratings](docs/INJURY.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-18. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 18 Friday.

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
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
   1  Illinois                = 103.86   10   1   74.64(  83)    2   1  |    2   1  |  104.35    1 |  103.71    1 |  102.05    1 |   94.76    2  BIG TEN
   2  Houston                 =  95.96   11   1   76.71(  44)    3   1  |    3   1  |   96.16    2 |   96.18    2 |   94.75    3 |   94.70    3  BIG 12
   3  Vanderbilt              =  95.30   12   0   69.58( 256)    0   0  |    2   0  |   95.47    3 |   95.48    3 |   94.26    5 |   92.84    6  SEC
   4  Utah State              =  94.99   10   1   70.15( 233)    1   0  |    3   0  |   95.18    4 |   94.97    4 |   94.17    6 |   88.72   19  PAC-12
   5  Duke                    =  94.79   10   2   74.35(  89)    2   2  |    2   2  |   94.98    5 |   94.47    6 |   94.59    4 |   95.01    1  ACC
   6  Arizona                 =  94.69    9   2   80.07(  19)    2   2  |    3   2  |   94.70    6 |   94.66    5 |   94.76    2 |   94.25    4  BIG 12
   7  Miami                   =  93.60   10   3   69.98( 240)    3   2  |    3   3  |   93.80    7 |   93.40    7 |   93.11    7 |   86.97   27  ACC
   8  Kansas                  =  93.04    9   2   78.76(  30)    0   2  |    2   2  |   93.29    8 |   93.11    8 |   91.81    9 |   89.84   13  BIG 12
   9  UConn                   =  92.33    8   3   76.39(  47)    2   3  |    3   3  |   92.46    9 |   92.41    9 |   91.64   11 |   90.34   10  BIG EAST
  10  St. John's              =  92.12   10   2   75.12(  78)    2   1  |    2   2  |   92.33   10 |   91.97   11 |   91.52   12 |   90.20   11  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
  11  Nebraska                =  92.11   11   1   73.44( 117)    0   0  |    1   1  |   92.19   11 |   92.14   10 |   91.71   10 |   89.85   12  BIG TEN
  12  Florida                 =  91.75   10   2   79.17(  26)    1   2  |    2   2  |   91.81   12 |   91.80   12 |   91.39   14 |   93.85    5  SEC
  13  BYU                     =  91.69   10   2   74.10(  96)    0   1  |    1   2  |   91.72   13 |   91.75   14 |   91.47   13 |   87.58   24  BIG 12
  14  UCLA                    =  91.48   10   1   74.53(  86)    2   0  |    2   1  |   91.71   14 |   91.76   13 |   90.00   20 |   89.15   17  BIG TEN
  15  Texas Tech              =  91.45    9   2   71.40( 184)    1   0  |    2   2  |   91.58   15 |   91.52   15 |   90.74   15 |   88.32   21  BIG 12
  16  Iowa State              =  91.29    9   3   72.18( 163)    0   1  |    3   2  |   91.17   16 |   91.20   16 |   91.94    8 |   89.29   15  BIG 12
  17  Virginia                =  90.80   11   1   71.01( 198)    0   0  |    2   1  |   90.92   17 |   90.86   17 |   90.18   18 |   89.07   18  ACC
  18  Gonzaga                 =  90.67    6   4   80.31(  18)    0   2  |    2   4  |   90.87   18 |   90.48   19 |   90.21   17 |   86.96   28  PAC-12
  19  Texas                   =  90.62   12   0   70.10( 234)    1   0  |    4   0  |   90.83   19 |   90.76   18 |   89.42   22 |   90.91    8  SEC
  20  Michigan State          =  90.37   10   1   73.98(  98)    1   0  |    2   1  |   90.41   20 |   90.45   20 |   90.06   19 |   92.24    7  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
  21  LSU                     =  90.16   12   0   73.24( 122)    2   0  |    4   0  |   90.36   21 |   90.18   22 |   89.26   23 |   89.22   16  SEC
  22  Michigan                =  89.87    7   5   79.65(  24)    0   2  |    2   3  |   89.56   23 |   90.27   21 |   90.43   16 |   89.35   14  BIG TEN
  23  Indiana                 =  89.85   13   0   72.78( 140)    0   0  |    3   0  |   89.99   22 |   89.71   23 |   89.52   21 |   90.49    9  BIG TEN
  24  Alabama                 =  89.05    8   4   81.87(  10)    1   3  |    2   4  |   89.01   24 |   89.20   24 |   88.90   24 |   88.38   20  SEC
  25  Auburn                  =  88.90    8   3   72.50( 155)    0   1  |    0   2  |   88.96   26 |   88.91   25 |   88.61   25 |   83.97   45  SEC
  26  West Virginia           =  88.69   10   2   72.74( 143)    1   2  |    2   2  |   88.99   25 |   88.50   26 |   87.74   28 |   85.83   32  BIG 12
  27  Texas A&M               =  88.44   11   1   69.39( 261)    0   0  |    3   0  |   88.80   27 |   88.08   28 |   87.54   29 |   87.06   26  SEC
  28  Ole Miss                =  88.21   10   1   69.63( 248)    1   1  |    1   1  |   88.42   28 |   88.46   27 |   86.83   32 |   85.20   35  SEC
  29  USC                     =  87.94   11   1   76.29(  48)    1   1  |    1   1  |   88.39   29 |   87.70   29 |   86.42   35 |   86.42   30  BIG TEN
  30  Marquette               =  87.65    8   4   71.20( 195)    0   2  |    0   3  |   88.11   30 |   87.12   34 |   86.67   33 |   79.32   83  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
  31  Louisville              =  87.53    8   4   80.56(  15)    2   2  |    4   3  |   87.54   31 |   87.58   30 |   87.36   30 |   88.17   22  ACC
  32  Tennessee               =  87.32    9   3   76.52(  46)    2   0  |    2   3  |   87.24   33 |   87.47   31 |   87.34   31 |   88.07   23  SEC
  33  TCU                     =  87.31    9   2   73.03( 131)    1   0  |    2   2  |   87.45   32 |   87.38   32 |   86.59   34 |   85.56   33  BIG 12
  34  Arkansas                =  87.27    8   3   70.87( 201)    0   3  |    1   3  |   87.17   34 |   87.24   33 |   87.75   26 |   87.24   25  SEC
  35  Baylor                  =  86.82    7   3   73.70( 108)    1   2  |    1   3  |   86.97   35 |   87.04   35 |   85.81   37 |   83.74   48  BIG 12
  36  Purdue                  =  86.65    6   6   78.00(  34)    0   2  |    1   3  |   86.57   37 |   86.23   38 |   87.75   27 |   83.53   50  BIG TEN
  37  Ohio State              =  86.40    7   5   75.86(  62)    1   3  |    1   3  |   86.41   38 |   86.38   36 |   86.35   36 |   83.15   52  BIG TEN
  38  Oklahoma State          =  86.25    9   3   73.40( 121)    0   0  |    1   1  |   86.72   36 |   85.93   40 |   84.85   44 |   81.77   59  BIG 12
  39  Iowa                    =  86.21    8   4   72.89( 133)    0   2  |    1   3  |   86.33   39 |   86.30   37 |   85.52   38 |   84.13   43  BIG TEN
  40  Cincinnati              =  85.98   10   1   70.65( 209)    0   0  |    0   0  |   86.09   40 |   86.08   39 |   85.32   40 |   85.46   34  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
  41  San Diego State         =  85.83    8   2   74.18(  93)    0   2  |    0   2  |   85.95   41 |   85.90   41 |   85.18   41 |   83.59   49  PAC-12
  42  North Carolina          =  85.53    8   3   75.88(  61)    0   0  |    1   2  |   85.55   42 |   85.51   42 |   85.47   39 |   84.93   37  ACC
  43  NC State                =  85.08    9   3   70.68( 207)    0   0  |    1   2  |   85.10   43 |   85.13   43 |   84.89   43 |   83.78   47  ACC
  44  Saint Mary's            =  84.85    9   4   76.07(  56)    1   1  |    2   2  |   85.04   45 |   84.88   44 |   83.96   47 |   84.34   41  WCC
  45  Saint Louis             =  84.77    8   4   71.87( 175)    0   0  |    0   1  |   85.07   44 |   84.03   45 |   84.89   42 |   82.80   53  A10
  46  SMU                     =  84.28   10   2   68.44( 295)    0   2  |    0   2  |   84.48   46 |   83.73   46 |   84.47   45 |   85.11   36  ACC
  47  Creighton               =  83.88    9   3   79.86(  23)    3   1  |    5   2  |   84.10   47 |   83.57   49 |   83.46   50 |   84.31   42  BIG EAST
  48  Wake Forest             =  83.67    9   3   67.34( 325)    0   2  |    0   2  |   83.68   48 |   83.68   47 |   83.60   49 |   80.44   71  ACC
  49  Kentucky                =  83.56    8   3   73.61( 110)    1   2  |    2   2  |   83.49   52 |   83.43   53 |   84.12   46 |   86.13   31  SEC
  50  Seton Hall              =  83.54   11   1   70.44( 223)    0   1  |    1   1  |   83.56   50 |   83.55   51 |   83.45   51 |   86.48   29  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
  51  Georgia                 =  83.53    9   3   70.31( 229)    0   1  |    1   2  |   83.52   51 |   83.36   58 |   83.89   48 |   84.60   40  SEC
  52  Minnesota               =  83.42    8   4   75.90(  60)    0   2  |    2   3  |   83.68   49 |   83.56   50 |   82.04   65 |   81.40   62  BIG TEN
  53  Florida State           =  83.31    9   3   67.65( 318)    0   1  |    0   3  |   83.43   53 |   83.41   55 |   82.61   59 |   80.80   66  ACC
  54  Virginia Tech           =  83.26    9   3   70.35( 227)    0   0  |    1   3  |   83.30   55 |   83.49   52 |   82.64   58 |   81.75   60  ACC
  55  Murray State            =  83.24   12   1   67.88( 310)    0   0  |    0   1  |   83.31   54 |   83.42   54 |   82.58   60 |   81.05   64  MVC
  56  Boise State             =  83.19    8   3   71.96( 172)    0   1  |    0   1  |   83.09   59 |   83.40   56 |   83.24   52 |   80.78   67  PAC-12
  57  Xavier                  =  83.13    9   3   69.60( 250)    0   1  |    1   3  |   83.28   56 |   83.36   57 |   82.03   66 |   80.28   72  BIG EAST
  58  Pittsburgh              =  83.01   12   1   72.99( 132)    0   0  |    0   1  |   83.13   57 |   83.58   48 |   81.43   70 |   84.60   39  ACC
  59  VCU                     =  82.98    9   2   69.16( 270)    0   0  |    0   0  |   82.97   61 |   82.99   59 |   83.03   54 |   83.42   51  A10
  60  Providence              =  82.98    8   4   73.53( 113)    0   3  |    0   3  |   83.05   60 |   82.86   60 |   82.90   56 |   80.66   68  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
  61  Syracuse                =  82.93    9   2   64.28( 362)    0   2  |    0   2  |   83.12   58 |   82.36   67 |   83.17   53 |   80.87   65  ACC
  62  Grand Canyon            =  82.78   10   2   72.18( 162)    0   1  |    1   2  |   82.90   63 |   82.75   61 |   82.27   61 |   83.97   46  MOUNTAIN WEST
  63  Villanova               =  82.67    8   3   74.45(  87)    1   1  |    1   1  |   82.59   66 |   82.66   64 |   82.99   55 |   84.75   38  BIG EAST
  64  Wichita State           =  82.66    9   2   72.57( 150)    0   0  |    1   1  |   82.78   64 |   82.68   63 |   82.08   63 |   82.56   55  AMERICAN
  65  Notre Dame              =  82.55   10   3   73.20( 124)    1   2  |    2   3  |   82.69   65 |   82.69   62 |   81.68   68 |   82.24   56  ACC
  66  Nevada                  =  82.46    9   2   73.15( 127)    0   0  |    1   0  |   82.51   68 |   82.49   65 |   82.17   62 |   82.14   57  MOUNTAIN WEST
  67  New Mexico              =  82.41    8   3   72.24( 160)    1   0  |    2   0  |   82.55   67 |   82.46   66 |   81.70   67 |   82.64   54  MOUNTAIN WEST
  68  Missouri                =  82.37    7   5   72.23( 161)    0   3  |    1   4  |   82.90   62 |   81.98   69 |   80.84   74 |   79.54   81  SEC
  69  Wisconsin               =  82.12    6   5   74.70(  82)    0   0  |    0   3  |   82.08   71 |   81.92   70 |   82.68   57 |   81.77   58  BIG TEN
  70  DePaul                  =  82.12    8   3   70.68( 206)    0   0  |    1   2  |   82.30   69 |   82.24   68 |   81.12   72 |   79.68   79  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
  71  George Washington       =  82.00    9   2   64.85( 358)    0   0  |    0   0  |   82.22   70 |   81.72   71 |   81.53   69 |   78.41   88  A10
  72  South Florida           =  81.33    8   4   71.22( 193)    0   1  |    1   1  |   81.35   73 |   81.31   74 |   81.27   71 |   80.56   69  AMERICAN
  73  Mississippi State       =  81.27    8   4   71.90( 173)    0   0  |    0   2  |   81.47   72 |   81.41   72 |   80.15   80 |   77.38   96  SEC
  74  Arizona State           =  81.21    8   3   70.07( 236)    0   1  |    0   1  |   81.22   74 |   81.28   75 |   81.03   73 |   80.13   73  BIG 12
  75  High Point              =  81.05   12   1   68.53( 293)    0   1  |    1   1  |   81.09   75 |   81.38   73 |   80.30   78 |   84.02   44  BIG SOUTH
  76  Oklahoma                =  81.04    8   4   67.84( 313)    0   0  |    2   0  |   80.82   78 |   81.01   78 |   82.06   64 |   79.78   78  SEC
  77  Wyoming                 =  80.80    8   3   70.65( 210)    0   0  |    0   1  |   81.03   76 |   80.67   80 |   80.08   81 |   78.18   90  MOUNTAIN WEST
  78  Oregon State            =  80.77   13   0   65.84( 343)    0   0  |    0   0  |   80.95   77 |   81.04   76 |   79.47   85 |   80.48   70  PAC-12
  79  Butler                  =  80.73    7   5   70.62( 213)    0   1  |    0   2  |   80.72   80 |   81.02   77 |   80.22   79 |   77.44   95  BIG EAST
  80  California              =  80.68    8   3   71.31( 186)    0   2  |    0   3  |   80.74   79 |   80.71   79 |   80.32   77 |   81.40   61  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
  81  Santa Clara             =  80.67    8   5   74.57(  85)    0   0  |    0   0  |   80.64   81 |   80.64   81 |   80.81   75 |   81.16   63  WCC
  82  Oregon                  =  80.39    6   5   75.25(  73)    0   3  |    0   4  |   80.56   82 |   80.54   82 |   79.41   88 |   77.34   97  BIG TEN
  83  UCF                     =  80.38    7   5   71.83( 176)    0   2  |    0   2  |   80.31   84 |   80.45   84 |   80.59   76 |   78.51   87  BIG 12
  84  Rutgers                 =  80.36    7   4   72.17( 164)    1   2  |    1   3  |   80.51   83 |   80.53   83 |   79.44   86 |   77.62   93  BIG TEN
  85  Colorado                =  79.94    6   5   72.75( 142)    0   0  |    0   1  |   79.99   85 |   79.97   86 |   79.69   84 |   77.01  100  BIG 12
  86  Memphis                 =  79.62    7   5   81.70(  11)    1   2  |    3   3  |   79.90   86 |   79.68   87 |   78.32   95 |   79.80   77  AMERICAN
  87  Stanford                =  79.56    9   4   70.98( 199)    0   0  |    0   2  |   79.55   88 |   79.50   88 |   79.71   83 |   79.61   80  ACC
  88  Maryland                =  79.51    6   6   75.42(  68)    0   2  |    1   4  |   79.71   87 |   79.32   89 |   79.02   90 |   75.45  116  BIG TEN
  89  Seattle U               =  79.19    8   3   67.93( 308)    0   0  |    0   0  |   78.78   94 |   80.25   85 |   79.00   91 |   75.55  115  WCC
  90  Clemson                 =  79.11    6   6   73.46( 116)    0   1  |    0   3  |   78.99   89 |   78.98   92 |   79.91   82 |   78.92   84  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
  91  Washington              =  79.01    6   5   73.52( 114)    0   2  |    0   3  |   78.96   92 |   78.92   93 |   79.41   87 |   79.49   82  BIG TEN
  92  Tulsa                   =  79.00    7   3   67.63( 321)    0   0  |    0   0  |   78.98   91 |   78.98   91 |   79.17   89 |   78.61   86  AMERICAN
  93  Georgetown              =  78.96    9   3   66.29( 340)    0   2  |    0   3  |   78.99   90 |   79.00   90 |   78.75   92 |   79.91   76  BIG EAST
  94  Davidson                =  78.77   11   2   68.55( 292)    0   0  |    0   0  |   78.86   93 |   78.71   94 |   78.52   93 |   78.32   89  A10
  95  South Carolina          =  78.29    9   2   67.87( 311)    0   0  |    1   1  |   78.40   95 |   78.34   95 |   77.70   97 |   79.94   75  SEC
  96  UC Santa Barbara        =  78.10    8   1   67.07( 329)    0   0  |    0   0  |   78.25   96 |   78.22   96 |   77.19  100 |   76.52  107  BIG WEST
  97  George Mason            =  77.90    9   2   62.91( 365)    0   0  |    0   0  |   77.95   98 |   77.96   98 |   77.57   98 |   76.80  102  A10
  98  Akron                   =  77.82    5   3   69.60( 253)    0   0  |    0   0  |   77.73  100 |   77.72  100 |   78.39   94 |   76.74  104  MAC
  99  Wright State            =  77.79    7   3   70.45( 220)    0   0  |    0   0  |   78.01   97 |   78.02   97 |   76.40  105 |   75.21  118  HORIZON
 100  McNeese                 =  77.77    7   2   70.36( 226)    0   0  |    0   0  |   77.66  101 |   77.77   99 |   78.20   96 |   79.96   74  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 101  Texas State             =  77.57   12   2   67.90( 309)    0   1  |    0   1  |   77.84   99 |   77.71  101 |   76.14  108 |   76.79  103  PAC-12
 102  Boston College          =  77.07    9   3   68.07( 304)    0   0  |    0   1  |   77.18  102 |   77.15  102 |   76.47  104 |   76.33  110  ACC
 103  Illinois State          =  76.89    5   6   73.43( 118)    0   0  |    0   2  |   76.87  103 |   76.93  103 |   76.87  101 |   74.65  126  MVC
 104  UC Irvine               =  76.77    6   3   72.32( 159)    0   0  |    0   0  |   76.75  105 |   76.84  104 |   76.76  102 |   76.36  109  BIG WEST
 105  Sam Houston             =  76.61    4   6   80.99(  14)    0   2  |    0   2  |   76.77  104 |   76.48  107 |   76.15  107 |   75.21  119  CUSA
 106  Dayton                  =  76.60    6   6   70.57( 216)    0   0  |    0   1  |   76.43  107 |   76.68  106 |   77.22   99 |   75.00  122  A10
 107  Colorado State          =  76.57    8   5   74.23(  91)    0   1  |    0   1  |   76.53  106 |   76.69  105 |   76.53  103 |   78.03   91  PAC-12
 108  UNLV                    =  76.34    6   5   76.07(  55)    0   2  |    0   3  |   76.36  108 |   76.36  108 |   76.24  106 |   76.58  106  MOUNTAIN WEST
 109  Western Kentucky        =  76.02    6   4   73.50( 115)    0   1  |    0   1  |   76.17  109 |   76.07  109 |   75.32  115 |   74.65  125  CUSA
 110  St. Bonaventure         =  75.86    9   3   67.78( 314)    0   0  |    0   0  |   75.95  110 |   75.99  110 |   75.26  116 |   75.77  112  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 111  Kansas State            =  75.56    6   6   75.39(  69)    0   3  |    1   4  |   75.62  111 |   75.37  114 |   75.69  111 |   76.50  108  BIG 12
 112  Saint Joseph's          =  75.52    8   2   66.91( 331)    0   0  |    0   0  |   75.48  113 |   75.50  112 |   75.71  110 |   77.06   99  A10
 113  Miami (OH)              =  75.49    7   2   70.32( 228)    0   0  |    0   0  |   75.52  112 |   75.51  111 |   75.34  114 |   78.62   85  MAC
 114  UNC Wilmington          =  75.43    9   1   68.90( 279)    0   0  |    0   0  |   75.41  114 |   75.46  113 |   75.41  113 |   77.83   92  CAA
 115  Stephen F. Austin       =  75.25    6   3   70.64( 211)    0   0  |    0   1  |   75.21  115 |   75.17  115 |   75.54  112 |   76.89  101  SOUTHLAND
 116  Charlotte               =  75.09   10   2   69.70( 245)    0   0  |    0   1  |   75.16  116 |   75.16  116 |   74.65  118 |   77.27   98  AMERICAN
 117  Belmont                 =  74.91    7   4   71.25( 190)    0   0  |    0   0  |   74.76  119 |   74.76  120 |   75.81  109 |   77.45   94  MVC
 118  Penn State              =  74.85    8   4   68.64( 287)    0   2  |    0   2  |   75.00  117 |   74.96  117 |   74.01  127 |   75.91  111  BIG TEN
 119  Rhode Island            =  74.78    8   2   64.87( 357)    0   0  |    0   0  |   74.93  118 |   74.77  119 |   74.18  125 |   74.89  124  A10
 120  Northwestern            =  74.74    6   6   72.87( 135)    0   2  |    0   2  |   74.59  120 |   74.84  118 |   75.22  117 |   76.72  105  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 121  Montana State           =  74.34    3   6   79.26(  25)    0   2  |    0   3  |   74.40  121 |   74.54  121 |   73.72  129 |   72.54  154  BIG SKY
 122  Pacific                 =  74.23    7   5   69.55( 257)    0   0  |    0   0  |   74.18  124 |   74.21  122 |   74.46  120 |   73.96  133  WCC
 123  Washington State        =  74.20    4   8   75.95(  58)    0   1  |    0   1  |   74.21  123 |   74.19  123 |   74.20  124 |   71.78  163  PAC-12
 124  Towson                  =  74.14    6   4   69.65( 247)    0   0  |    0   0  |   74.14  125 |   73.89  125 |   74.62  119 |   72.92  150  CAA
 125  San Diego               =  74.13    8   3   70.44( 221)    0   0  |    0   1  |   74.28  122 |   74.18  124 |   73.39  132 |   74.23  132  WCC
 126  St. Thomas              =  73.88    7   7   68.76( 283)    0   0  |    0   0  |   73.88  126 |   73.69  129 |   74.26  123 |   71.13  176  SUMMIT
 127  San Francisco           =  73.80    8   4   69.60( 252)    0   0  |    0   0  |   73.68  128 |   73.74  128 |   74.39  122 |   75.41  117  WCC
 128  Arkansas State          =  73.70    9   3   67.03( 330)    0   1  |    0   1  |   73.55  129 |   73.85  126 |   74.09  126 |   74.95  123  SUN BELT
 129  App State               =  73.67    6   4   74.21(  92)    0   1  |    0   2  |   73.75  127 |   73.75  127 |   73.19  136 |   73.94  135  SUN BELT
 130  Hawai'i                 =  73.61    5   3   69.18( 268)    0   0  |    0   0  |   73.45  131 |   73.54  131 |   74.43  121 |   74.53  127  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 131  Southern Illinois       =  73.52    6   5   68.47( 294)    0   0  |    0   0  |   73.46  130 |   73.44  132 |   73.96  128 |   71.87  160  MVC
 132  Siena                   =  73.50   10   3   69.58( 254)    0   1  |    0   2  |   73.39  134 |   73.64  130 |   73.71  130 |   75.64  113  METRO
 133  Liberty                 =  73.42    5   4   71.30( 187)    0   0  |    0   0  |   73.40  133 |   73.39  134 |   73.62  131 |   73.87  137  CUSA
 134  Marshall                =  73.29    6   5   69.24( 266)    0   0  |    0   2  |   73.41  132 |   73.40  133 |   72.62  142 |   71.00  179  SUN BELT
 135  Furman                  =  73.21    8   2   67.66( 317)    0   0  |    0   0  |   73.29  135 |   73.29  135 |   72.73  141 |   73.94  134  SOCON
 136  North Texas             =  73.16    7   4   69.99( 239)    0   0  |    0   0  |   73.18  137 |   73.21  137 |   73.03  137 |   74.51  129  AMERICAN
 137  Portland State          =  73.12    5   4   75.34(  70)    0   0  |    0   1  |   73.05  140 |   73.21  136 |   73.26  134 |   74.37  130  BIG SKY
 138  Richmond                =  73.06    7   5   70.31( 230)    0   0  |    0   0  |   73.22  136 |   73.00  138 |   72.51  148 |   73.00  149  A10
 139  Kennesaw State          =  73.05    6   3   67.33( 326)    0   1  |    0   1  |   73.07  138 |   72.82  142 |   73.35  133 |   73.25  144  CUSA
 140  Central Arkansas        =  72.95    5   4   80.02(  20)    0   1  |    0   4  |   73.05  139 |   72.96  139 |   72.50  149 |   75.09  121  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 141  UIC                     =  72.89    7   4   66.65( 335)    0   0  |    0   1  |   72.85  144 |   72.81  143 |   73.20  135 |   74.24  131  MVC
 142  Loyola Chicago          =  72.85    7   4   70.40( 225)    0   0  |    0   0  |   72.99  142 |   72.85  141 |   72.27  154 |   71.49  167  A10
 143  Cal State Fullerton     =  72.81    5   4   74.25(  90)    0   2  |    0   3  |   73.00  141 |   72.51  147 |   72.52  147 |   73.09  148  BIG WEST
 144  Fordham                 =  72.79    9   2   65.89( 341)    0   1  |    0   1  |   72.81  145 |   72.87  140 |   72.55  144 |   75.59  114  A10
 145  Tennessee Tech          =  72.65    7   3   73.08( 129)    0   2  |    0   2  |   72.96  143 |   72.76  144 |   71.12  172 |   70.85  181  SOCON
 146  Florida Atlantic        =  72.63    5   5   72.62( 148)    0   0  |    0   0  |   72.61  146 |   72.71  145 |   72.61  143 |   73.75  139  AMERICAN
 147  Utah Valley             =  72.52    5   5   72.62( 149)    0   0  |    0   0  |   72.51  149 |   72.54  146 |   72.54  145 |   75.12  120  BIG WEST
 148  Valparaiso              =  72.47    6   4   69.18( 269)    0   0  |    1   0  |   72.51  148 |   72.41  149 |   72.38  153 |   73.33  143  MVC
 149  James Madison           =  72.40    7   4   69.36( 263)    0   0  |    0   1  |   72.58  147 |   72.36  151 |   71.71  164 |   71.91  159  SUN BELT
 150  Rice                    =  72.38    7   3   71.37( 185)    0   0  |    0   0  |   72.43  150 |   72.37  150 |   72.18  155 |   73.43  142  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 151  Utah                    =  72.36    6   5   68.90( 278)    0   0  |    0   0  |   72.27  153 |   72.32  153 |   72.84  138 |   73.64  140  BIG 12
 152  William & Mary          =  72.34    5   5   74.61(  84)    0   1  |    0   2  |   72.27  152 |   72.48  148 |   72.42  151 |   73.55  141  CAA
 153  Duquesne                =  72.31    7   4   64.99( 353)    0   0  |    0   0  |   72.27  151 |   72.30  154 |   72.52  146 |   72.43  156  A10
 154  Pennsylvania            =  72.15    6   4   69.75( 244)    0   1  |    0   1  |   72.10  154 |   72.12  155 |   72.39  152 |   73.25  145  IVY
 155  Yale                    =  72.12    5   6   73.95( 100)    0   0  |    0   1  |   71.99  155 |   72.03  156 |   72.80  140 |   74.52  128  IVY
 156  Kent State              =  71.99    6   3   70.63( 212)    0   0  |    0   0  |   71.74  156 |   72.32  152 |   72.45  150 |   73.91  136  MAC
 157  Stony Brook             =  71.60    7   3   66.29( 339)    0   0  |    0   1  |   71.58  157 |   71.58  158 |   71.78  163 |   71.30  173  CAA
 158  Campbell                =  71.56    6   7   73.84( 104)    0   1  |    0   2  |   71.47  160 |   71.50  160 |   72.04  158 |   71.41  170  CAA
 159  Northern Iowa           =  71.53    3   8   75.62(  65)    0   2  |    0   2  |   71.25  166 |   71.45  162 |   72.83  139 |   72.70  152  MVC
 160  UT Rio Grande Valley    =  71.49    4   5   73.09( 128)    0   0  |    0   0  |   71.38  162 |   71.39  165 |   72.11  156 |   72.64  153  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 161  South Dakota State      =  71.47    7   4   68.37( 296)    0   0  |    0   0  |   71.52  158 |   71.48  161 |   71.27  169 |   71.83  161  SUMMIT
 162  Fresno State            =  71.47    7   4   67.69( 316)    0   0  |    0   0  |   71.36  164 |   71.40  164 |   72.09  157 |   73.87  138  PAC-12
 163  Tennessee State         =  71.46    3   4   76.90(  41)    0   0  |    0   2  |   71.43  161 |   71.40  163 |   71.67  165 |   70.49  188  OVC
 164  Cornell                 =  71.42    5   4   67.64( 320)    0   0  |    0   0  |   71.38  163 |   71.24  166 |   71.92  160 |   71.24  175  IVY
 165  Old Dominion            =  71.37    7   4   70.40( 224)    0   1  |    0   1  |   71.52  159 |   71.54  159 |   70.39  187 |   71.50  166  SUN BELT
 166  Hofstra                 =  71.29    3   8   74.42(  88)    0   1  |    0   2  |   70.97  174 |   71.63  157 |   72.02  159 |   70.69  183  CAA
 167  Georgia Tech            =  71.18    7   5   65.54( 349)    0   1  |    0   1  |   71.14  169 |   71.17  169 |   71.36  168 |   71.76  164  ACC
 168  Loyola Marymount        =  71.17    5   7   69.95( 241)    0   0  |    0   0  |   71.14  168 |   71.12  172 |   71.36  167 |   70.38  189  WCC
 169  Temple                  =  71.15    5   6   70.66( 208)    0   0  |    0   0  |   70.97  175 |   71.22  167 |   71.81  161 |   71.48  168  AMERICAN
 170  Charleston              =  71.15    5   5   71.25( 189)    0   0  |    0   0  |   71.15  167 |   71.18  168 |   71.09  173 |   71.82  162  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 171  UT Martin               =  71.14    5   6   72.01( 170)    0   0  |    0   0  |   71.33  165 |   71.12  170 |   70.33  188 |   69.61  206  OVC
 172  San José State          =  71.09    7   5   68.30( 297)    0   0  |    0   0  |   71.08  170 |   71.08  173 |   71.15  171 |   71.12  178  MOUNTAIN WEST
 173  Idaho                   =  71.07    2   7   73.17( 125)    0   0  |    0   0  |   70.95  176 |   70.98  174 |   71.79  162 |   68.62  221  BIG SKY
 174  Toledo                  =  71.05    6   6   72.04( 168)    0   1  |    0   1  |   71.01  173 |   71.12  171 |   71.07  174 |   72.90  151  MAC
 175  Middle Tennessee        =  71.00    6   5   72.74( 145)    0   2  |    0   2  |   70.90  177 |   70.89  177 |   71.63  166 |   73.13  146  CUSA
 176  Drake                   =  70.95    6   6   69.58( 255)    0   1  |    0   1  |   70.89  178 |   70.96  175 |   71.17  170 |   70.37  190  MVC
 177  Louisiana Tech          =  70.86    7   4   70.05( 237)    0   1  |    0   1  |   70.81  180 |   70.85  178 |   71.07  175 |   73.11  147  SUN BELT
 178  Columbia                =  70.82    8   4   64.65( 359)    0   1  |    0   1  |   71.02  172 |   70.49  183 |   70.61  181 |   71.51  165  IVY
 179  Delaware                =  70.82    6   4   72.81( 138)    0   1  |    0   1  |   70.87  179 |   70.82  179 |   70.56  183 |   70.98  180  CUSA
 180  Bowling Green           =  70.76    5   5   67.85( 312)    0   1  |    0   1  |   70.64  182 |   70.95  176 |   70.94  178 |   70.73  182  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 181  Lamar                   =  70.76    4   5   68.00( 307)    0   0  |    0   0  |   71.04  171 |   70.46  184 |   70.13  190 |   67.83  232  SOUTHLAND
 182  Texas A&M-Corpus Christ =  70.74    3   6   76.89(  42)    0   0  |    0   0  |   70.71  181 |   70.71  180 |   70.92  179 |   70.60  185  SOUTHLAND
 183  Florida International   =  70.56    6   4   70.08( 235)    0   0  |    0   0  |   70.53  183 |   70.41  188 |   70.95  177 |   72.11  157  CUSA
 184  Princeton               =  70.47    6   5   71.98( 171)    0   0  |    0   0  |   70.52  184 |   70.56  181 |   70.11  192 |   70.35  192  IVY
 185  UT Arlington            =  70.42    4   5   73.94( 101)    0   0  |    0   1  |   70.41  187 |   70.43  187 |   70.48  186 |   72.07  158  UAC
 186  East Tennessee State    =  70.41    6   5   68.05( 306)    0   0  |    0   1  |   70.37  188 |   70.43  186 |   70.57  182 |   71.13  177  SOCON
 187  Ohio                    =  70.40    6   3   68.90( 277)    0   0  |    0   1  |   70.45  185 |   70.44  185 |   70.12  191 |   71.41  169  MAC
 188  Cal State Northridge    =  70.31    4   5   71.22( 194)    0   0  |    0   0  |   70.27  189 |   70.26  189 |   70.56  184 |   70.59  186  BIG WEST
 189  Western Michigan        =  70.31    6   3   68.62( 289)    0   0  |    0   0  |   70.44  186 |   70.52  182 |   69.36  200 |   69.89  202  MAC
 190  UAB                     =  70.21    5   7   70.03( 238)    0   0  |    0   0  |   70.17  191 |   70.12  191 |   70.56  185 |   71.27  174  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 191  New Mexico State        =  70.18    2   8   76.08(  54)    0   1  |    0   3  |   70.10  192 |   70.06  193 |   70.77  180 |   67.83  231  CUSA
 192  Pepperdine              =  70.12    7   4   68.09( 303)    0   0  |    0   0  |   70.19  190 |   70.14  190 |   69.79  193 |   69.59  207  WCC
 193  UC Davis                =  70.00    7   4   64.35( 361)    0   0  |    0   0  |   69.76  195 |   70.00  196 |   71.04  176 |   70.16  199  MOUNTAIN WEST
 194  Massachusetts           =  70.00    5   5   69.48( 260)    0   0  |    0   1  |   70.03  193 |   70.05  195 |   69.73  194 |   69.77  203  MAC
 195  UTEP                    =  69.94    6   3   66.69( 334)    0   0  |    0   0  |   70.01  194 |   70.05  194 |   69.40  199 |   69.69  205  MOUNTAIN WEST
 196  Queens University       =  69.79    7   7   75.44(  67)    0   3  |    0   5  |   69.55  197 |   70.10  192 |   70.25  189 |   72.47  155  ATLANTIC SUN
 197  American University     =  69.54    6   6   72.76( 141)    0   0  |    0   1  |   69.62  196 |   69.47  198 |   69.35  201 |   69.35  211  PATRIOT
 198  Boston University       =  69.47    7   4   69.07( 272)    0   0  |    0   0  |   69.51  198 |   69.48  197 |   69.27  202 |   70.30  193  PATRIOT
 199  Mercer                  =  69.29    4   7   76.97(  39)    0   0  |    0   1  |   69.27  201 |   69.26  199 |   69.44  197 |   70.50  187  SOCON
 200  Eastern Michigan        =  69.28    6   4   68.80( 282)    0   0  |    0   0  |   69.36  200 |   69.13  201 |   69.18  206 |   70.18  197  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 201  Buffalo                 =  69.25    3   6   72.81( 139)    0   0  |    0   0  |   69.18  202 |   69.22  200 |   69.62  196 |   68.55  222  MAC
 202  Colgate                 =  69.24    4   6   75.23(  74)    0   1  |    0   1  |   69.48  199 |   68.71  207 |   69.20  205 |   69.29  213  PATRIOT
 203  Northern Illinois       =  68.90    7   4   72.08( 167)    0   0  |    0   1  |   69.17  203 |   68.91  205 |   67.77  229 |   68.89  220  HORIZON
 204  Eastern Washington      =  68.89    2   8   78.98(  28)    0   0  |    0   0  |   68.67  207 |   69.12  202 |   69.41  198 |   70.11  201  BIG SKY
 205  Bethune-Cookman         =  68.89    0  10   85.06(   4)    0   2  |    0   5  |   68.98  204 |   68.93  204 |   68.40  217 |   63.54  301  SWAC
 206  Samford                 =  68.72    4   4   72.12( 165)    0   0  |    0   0  |   68.71  206 |   68.71  206 |   68.77  209 |   70.28  194  SOCON
 207  Denver                  =  68.70    3   9   73.78( 106)    0   1  |    0   1  |   68.77  205 |   68.62  208 |   68.58  211 |   65.94  268  WCC
 208  Howard                  =  68.65    6   6   68.12( 301)    0   0  |    0   0  |   68.53  208 |   68.97  203 |   68.57  212 |   69.73  204  MEAC
 209  Utah Tech               =  68.50    4   6   75.52(  66)    0   1  |    0   1  |   68.34  213 |   68.48  211 |   69.23  203 |   70.36  191  BIG SKY
 210  UC San Diego            =  68.46    3   6   72.74( 144)    0   1  |    0   1  |   68.30  214 |   68.42  212 |   69.22  204 |   70.64  184  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 211  Florida Gulf Coast      =  68.45    3   7   73.06( 130)    0   0  |    0   0  |   68.50  209 |   68.54  209 |   68.05  222 |   66.23  261  ATLANTIC SUN
 212  Merrimack               =  68.45    4   8   70.58( 215)    0   2  |    0   2  |   68.37  212 |   68.40  213 |   68.88  207 |   67.24  245  METRO
 213  Green Bay               =  68.42    4   7   72.67( 146)    0   0  |    0   1  |   68.37  211 |   68.49  210 |   68.47  214 |   68.02  227  HORIZON
 214  Elon                    =  68.34    5   6   72.40( 158)    0   0  |    0   1  |   68.46  210 |   68.38  214 |   67.76  230 |   69.11  217  CAA
 215  Portland                =  68.28    4   7   72.53( 152)    0   0  |    0   0  |   68.23  215 |   68.28  215 |   68.44  215 |   69.50  208  WCC
 216  Houston Christian       =  68.18    6   3   64.06( 363)    0   0  |    0   0  |   68.22  216 |   68.19  216 |   68.00  223 |   67.24  244  SOUTHLAND
 217  Austin Peay             =  68.15    1   7   75.93(  59)    0   0  |    0   0  |   68.11  218 |   68.14  217 |   68.32  220 |   67.43  240  UAC
 218  Tulane                  =  68.14    6   6   65.82( 344)    0   0  |    0   0  |   68.12  217 |   68.06  219 |   68.34  219 |   67.11  247  AMERICAN
 219  Harvard                 =  68.13    1   8   72.44( 157)    0   1  |    0   1  |   68.05  219 |   67.98  224 |   68.76  210 |   66.13  262  IVY
 220  Tarleton State          =  68.07    4   4   71.80( 177)    0   0  |    0   1  |   67.97  223 |   68.13  218 |   68.41  216 |   70.13  200  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 221  Northeastern            =  68.04    5   7   73.67( 109)    0   1  |    0   1  |   68.05  220 |   68.05  220 |   67.97  225 |   67.89  229  CAA
 222  Cal Poly                =  68.02    2   7   78.27(  33)    0   1  |    0   1  |   68.01  222 |   68.04  222 |   67.99  224 |   67.83  230  BIG WEST
 223  Troy                    =  68.01    4   7   70.44( 222)    0   0  |    0   1  |   67.94  224 |   67.93  225 |   68.51  213 |   69.16  216  SUN BELT
 224  Western Carolina        =  68.00    2   6   79.05(  27)    0   1  |    0   3  |   68.03  221 |   68.04  221 |   67.82  227 |   67.52  237  SOCON
 225  Youngstown State        =  67.96    5   6   75.18(  76)    0   0  |    0   3  |   67.90  225 |   68.00  223 |   68.13  221 |   71.32  171  HORIZON
 226  Radford                 =  67.80    3   7   74.85(  80)    0   0  |    0   1  |   67.86  226 |   67.89  226 |   67.37  239 |   67.00  248  BIG SOUTH
 227  Georgia State           =  67.79    4   9   69.23( 267)    0   0  |    0   0  |   67.85  227 |   67.86  228 |   67.38  238 |   62.84  310  SUN BELT
 228  Oral Roberts            =  67.66    4   5   76.91(  40)    0   0  |    0   3  |   67.72  228 |   67.71  230 |   67.34  240 |   68.30  225  SUMMIT
 229  Montana                 =  67.57    3   7   76.09(  53)    0   1  |    0   1  |   67.41  232 |   67.87  227 |   67.73  231 |   69.09  218  BIG SKY
 230  California Baptist      =  67.56    5   6   69.27( 264)    0   0  |    0   0  |   66.98  242 |   67.76  229 |   69.65  195 |   71.32  172  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 231  Northern Arizona        =  67.51    2   7   79.89(  22)    0   1  |    0   3  |   67.61  229 |   67.59  231 |   66.95  245 |   64.92  282  BIG SKY
 232  Drexel                  =  67.45    5   6   70.25( 231)    0   1  |    0   1  |   67.43  231 |   67.45  233 |   67.53  234 |   69.41  210  CAA
 233  Jacksonville State      =  67.44    5   6   69.50( 259)    0   1  |    0   1  |   67.37  233 |   67.43  234 |   67.78  228 |   69.26  214  CUSA
 234  Long Beach State        =  67.39    4   7   75.25(  72)    0   1  |    0   1  |   67.36  234 |   67.37  235 |   67.52  235 |   69.34  212  BIG WEST
 235  Northern Colorado       =  67.37    3   7   74.00(  97)    0   1  |    0   1  |   67.09  240 |   67.23  237 |   68.85  208 |   70.26  195  BIG SKY
 236  North Dakota State      =  67.31    2  11   75.31(  71)    0   0  |    0   1  |   67.12  238 |   67.17  239 |   68.38  218 |   67.36  242  SUMMIT
 237  Chattanooga             =  67.31    5   4   66.40( 337)    0   0  |    0   1  |   67.47  230 |   67.50  232 |   66.30  255 |   66.26  260  SOCON
 238  Evansville              =  67.22    5   5   69.36( 262)    0   0  |    0   0  |   67.30  235 |   67.19  238 |   66.95  246 |   67.15  246  MVC
 239  La Salle                =  67.22    6   5   69.13( 271)    0   1  |    0   1  |   67.14  236 |   67.16  240 |   67.64  232 |   70.17  198  A10
 240  South Alabama           =  67.17    6   6   69.63( 249)    0   0  |    0   1  |   67.10  239 |   67.32  236 |   67.18  241 |   70.20  196  SUN BELT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 241  Monmouth                =  67.01    1  11   76.17(  52)    0   1  |    0   4  |   67.00  241 |   66.95  242 |   67.18  242 |   65.45  273  CAA
 242  UMass Lowell            =  66.99    6   6   70.19( 232)    0   0  |    0   1  |   67.13  237 |   67.14  241 |   66.16  259 |   66.41  257  AM. EAST
 243  Bradley                 =  66.96    2   8   69.60( 251)    0   0  |    0   0  |   66.80  243 |   66.78  244 |   67.96  226 |   67.63  236  MVC
 244  Iona                    =  66.87    6   8   68.06( 305)    0   1  |    0   2  |   66.77  245 |   66.78  243 |   67.44  236 |   66.52  255  METRO
 245  Northwestern State      =  66.83    3   6   77.28(  38)    0   0  |    0   1  |   66.80  244 |   66.75  245 |   67.14  243 |   66.95  250  SOUTHLAND
 246  Indiana State           =  66.83    3   7   69.02( 274)    0   0  |    0   0  |   66.74  246 |   66.72  246 |   67.42  237 |   66.01  267  MVC
 247  Oakland                 =  66.56    1  12   83.76(   9)    0   3  |    0   5  |   66.32  251 |   66.59  247 |   67.56  233 |   67.38  241  HORIZON
 248  Abilene Christian       =  66.55    3   5   72.03( 169)    0   0  |    0   0  |   66.48  247 |   66.47  250 |   66.96  244 |   67.72  234  UAC
 249  Lipscomb                =  66.47    3   9   75.19(  75)    0   1  |    0   4  |   66.45  248 |   66.38  251 |   66.70  250 |   66.90  251  ATLANTIC SUN
 250  UC Riverside            =  66.44    2   7   72.85( 136)    0   0  |    0   0  |   66.45  249 |   66.51  249 |   66.26  256 |   65.49  271  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 251  Charleston Southern     =  66.40    4   7   68.82( 280)    0   0  |    0   1  |   66.37  250 |   66.38  252 |   66.59  253 |   66.10  263  BIG SOUTH
 252  North Dakota            =  66.38    6   6   69.85( 242)    0   0  |    0   0  |   66.28  253 |   66.37  253 |   66.83  249 |   68.32  224  SUMMIT
 253  Southern Miss           =  66.35    4   7   71.24( 192)    0   1  |    0   1  |   66.30  252 |   66.30  254 |   66.63  251 |   67.81  233  SUN BELT
 254  Missouri State          =  66.27    2   6   71.74( 178)    0   1  |    0   1  |   66.01  256 |   66.56  248 |   66.85  248 |   67.49  239  CUSA
 255  Vermont                 =  66.13    3  10   70.50( 217)    0   1  |    0   1  |   66.10  254 |   66.15  255 |   66.20  257 |   64.02  295  AM. EAST
 256  Presbyterian            =  66.10    3   7   73.40( 120)    0   0  |    0   1  |   66.03  255 |   66.02  256 |   66.55  254 |   66.06  266  BIG SOUTH
 257  Bellarmine              =  65.83    5   7   72.88( 134)    0   2  |    0   2  |   65.82  258 |   65.85  261 |   65.81  267 |   67.49  238  ATLANTIC SUN
 258  Dartmouth               =  65.80    3   6   68.60( 290)    0   0  |    0   0  |   65.73  259 |   65.77  262 |   66.14  261 |   64.58  288  IVY
 259  Cal State Bakersfield   =  65.72    4   4   68.68( 286)    0   0  |    0   0  |   65.87  257 |   65.87  259 |   64.82  279 |   64.34  291  BIG WEST
 260  Omaha                   =  65.68    3   7   75.15(  77)    0   3  |    0   3  |   65.47  264 |   65.92  258 |   66.11  264 |   66.61  253  SUMMIT


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 261  Coastal Carolina        =  65.67    5   6   70.46( 219)    0   1  |    0   2  |   65.37  265 |   65.86  260 |   66.59  252 |   67.92  228  SUN BELT
 262  Idaho State             =  65.65    2   8   76.21(  50)    0   1  |    0   1  |   65.51  262 |   66.00  257 |   65.56  273 |   66.07  264  BIG SKY
 263  Wofford                 =  65.63    3   7   71.54( 182)    0   0  |    0   2  |   65.51  263 |   65.61  264 |   66.16  258 |   66.27  259  SOCON
 264  Longwood                =  65.60    5   6   68.82( 281)    0   0  |    0   0  |   65.59  261 |   65.60  265 |   65.61  272 |   66.76  252  BIG SOUTH
 265  Milwaukee               =  65.56    1  11   78.51(  32)    0   1  |    0   3  |   65.60  260 |   65.70  263 |   65.13  278 |   63.44  303  HORIZON
 266  Robert Morris           =  65.55    2   9   73.55( 112)    0   0  |    0   1  |   65.33  266 |   65.32  267 |   66.91  247 |   67.00  249  HORIZON
 267  UNC Asheville           =  65.43    3   8   71.88( 174)    0   0  |    0   0  |   65.31  267 |   65.32  268 |   66.13  262 |   65.88  269  BIG SOUTH
 268  Quinnipiac              =  65.33    3   7   68.10( 302)    0   1  |    0   1  |   65.18  269 |   65.28  269 |   66.08  266 |   65.26  276  METRO
 269  Fairfield               =  65.29    7   4   64.92( 356)    0   0  |    0   0  |   65.04  274 |   65.45  266 |   66.11  263 |   68.92  219  METRO
 270  Marist                  =  65.28    3   6   65.57( 348)    0   0  |    0   0  |   65.16  271 |   65.10  273 |   66.15  260 |   65.49  272  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 271  Georgia Southern        =  65.24    4   9   68.62( 288)    0   0  |    0   0  |   65.17  270 |   65.27  270 |   65.48  275 |   65.41  274  SUN BELT
 272  SIU Edwardsville        =  65.22    3   7   70.80( 203)    0   1  |    0   1  |   65.19  268 |   65.00  274 |   65.78  269 |   65.04  280  OVC
 273  South Dakota            =  65.19    4   8   68.23( 300)    0   1  |    0   1  |   65.09  273 |   65.24  271 |   65.50  274 |   64.74  283  SUMMIT
 274  Winthrop                =  65.08    1  11   72.51( 153)    0   2  |    0   2  |   64.90  276 |   64.95  275 |   66.10  265 |   63.88  296  BIG SOUTH
 275  Lindenwood              =  65.06    2   7   72.54( 151)    0   1  |    0   2  |   65.09  272 |   64.63  281 |   65.69  270 |   64.36  290  OVC
 276  Jacksonville            =  64.90    1   9   79.91(  21)    0   2  |    0   2  |   64.82  278 |   64.94  276 |   65.18  277 |   61.96  322  ATLANTIC SUN
 277  East Carolina           =  64.89    4   8   66.39( 338)    0   0  |    0   0  |   64.93  275 |   64.93  277 |   64.64  282 |   64.11  294  AMERICAN
 278  Long Island University  =  64.87    2  11   76.03(  57)    0   0  |    0   2  |   64.79  279 |   64.78  280 |   65.39  276 |   65.85  270  NEC
 279  IU Indianapolis         =  64.84    5   6   68.97( 275)    0   0  |    0   0  |   64.85  277 |   64.86  278 |   64.73  280 |   65.36  275  HORIZON
 280  LSU New Orleans         =  64.73    1   8   72.84( 137)    0   3  |    0   3  |   64.57  283 |   64.55  284 |   65.78  268 |   64.69  285  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 281  Central Michigan        =  64.70    3   7   73.41( 119)    0   0  |    0   0  |   64.74  280 |   64.84  279 |   64.26  291 |   66.58  254  MAC
 282  East Texas A&M          =  64.62    3   7   77.43(  36)    0   0  |    0   0  |   64.73  281 |   64.49  285 |   64.37  288 |   67.70  235  SOUTHLAND
 283  Northern Kentucky       =  64.61    5   6   68.74( 284)    0   0  |    0   2  |   64.11  289 |   65.20  272 |   65.64  271 |   69.24  215  HORIZON
 284  Grambling               =  64.59    4   6   73.96(  99)    0   2  |    0   3  |   64.61  282 |   64.58  282 |   64.48  285 |   66.38  258  SWAC
 285  Little Rock             =  64.56    3   8   71.58( 181)    0   0  |    0   0  |   64.53  284 |   64.56  283 |   64.65  281 |   63.25  306  UAC
 286  Sacramento State        =  64.46    0   7   74.76(  81)    0   0  |    0   0  |   64.44  286 |   64.43  286 |   64.60  283 |   62.94  308  BIG WEST
 287  North Carolina A&T      =  64.39    4   5   65.52( 350)    0   0  |    0   0  |   64.50  285 |   64.22  287 |   64.25  292 |   64.58  289  CAA
 288  Ball State              =  64.19    2   7   71.29( 188)    0   0  |    0   1  |   64.18  288 |   64.12  288 |   64.37  289 |   63.27  305  MAC
 289  Lehigh                  =  64.18    4   5   66.42( 336)    0   0  |    0   1  |   64.40  287 |   63.61  293 |   64.33  290 |   64.73  284  PATRIOT
 290  SE Louisiana            =  64.06    5   7   77.30(  37)    0   1  |    0   3  |   63.94  292 |   64.11  289 |   64.52  284 |   69.45  209  SOUTHLAND


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 291  Lafayette               =  64.05    3   7   68.74( 285)    0   0  |    0   0  |   64.07  290 |   64.08  290 |   63.89  296 |   61.77  326  PATRIOT
 292  UNC Greensboro          =  63.87    2   8   73.20( 123)    0   0  |    0   2  |   63.87  293 |   63.86  292 |   63.88  297 |   62.17  319  SOCON
 293  Kansas City             =  63.84    5   7   67.32( 327)    0   0  |    0   1  |   64.01  291 |   63.97  291 |   62.92  309 |   61.05  337  SUMMIT
 294  Eastern Kentucky        =  63.60    2   7   71.65( 180)    0   1  |    0   1  |   63.79  294 |   63.25  298 |   63.47  300 |   63.83  297  UAC
 295  Weber State             =  63.51    3   9   75.83(  63)    0   2  |    0   2  |   63.35  297 |   63.34  297 |   64.48  286 |   68.12  226  BIG SKY
 296  Southeast Missouri Stat =  63.49    2   8   73.88( 103)    0   0  |    0   1  |   63.45  296 |   63.37  296 |   63.91  295 |   64.60  287  OVC
 297  Louisiana               =  63.47    1   8   71.65( 179)    0   0  |    0   1  |   63.48  295 |   63.41  294 |   63.58  298 |   60.54  339  SUN BELT
 298  Air Force               =  63.32    6   5   65.42( 351)    0   0  |    0   0  |   63.34  298 |   63.15  300 |   63.58  299 |   64.31  292  MOUNTAIN WEST
 299  Incarnate Word          =  63.17    0  11   80.50(  16)    0   2  |    0   3  |   63.03  301 |   62.96  302 |   64.16  293 |   62.82  312  SOUTHLAND
 300  Purdue Fort Wayne       =  63.12    4   6   67.46( 322)    0   0  |    0   0  |   63.04  300 |   63.18  299 |   63.33  303 |   66.06  265  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 301  Fairleigh Dickinson     =  63.03    6   4   70.68( 205)    0   1  |    0   1  |   62.77  303 |   63.40  295 |   63.45  301 |   67.36  243  NEC
 302  Prairie View A&M        =  63.00    0   8   83.84(   8)    0   1  |    0   4  |   63.05  299 |   63.00  301 |   62.83  311 |   61.58  331  SWAC
 303  Brown                   =  62.94    3   8   65.81( 345)    0   0  |    0   0  |   62.88  302 |   62.87  303 |   63.34  302 |   61.71  327  IVY
 304  UMBC                    =  62.82    4   8   71.17( 196)    0   0  |    0   2  |   62.65  304 |   62.59  306 |   63.99  294 |   66.49  256  AM. EAST
 305  Southern Utah           =  62.74    0  10   76.19(  51)    0   1  |    0   2  |   62.63  305 |   62.68  305 |   63.30  304 |   61.42  333  BIG SKY
 306  Navy                    =  62.63    5   6   65.72( 346)    0   0  |    0   0  |   62.17  311 |   62.71  304 |   64.42  287 |   68.45  223  PATRIOT
 307  Southern                =  62.59    0  10   87.13(   1)    0   3  |    0   5  |   62.44  309 |   62.59  307 |   63.25  305 |   62.88  309  SWAC
 308  Sacred Heart            =  62.58    3   8   67.42( 324)    0   0  |    0   0  |   62.49  308 |   62.53  308 |   63.04  307 |   62.27  317  METRO
 309  North Florida           =  62.52    5   5   69.81( 243)    0   2  |    0   2  |   62.51  306 |   62.52  309 |   62.54  313 |   65.18  279  ATLANTIC SUN
 310  Stetson                 =  62.51    0   9   86.37(   2)    0   1  |    0   4  |   62.50  307 |   62.48  310 |   62.61  312 |   61.88  325  ATLANTIC SUN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 311  Wagner                  =  62.30    1   9   84.55(   6)    0   3  |    0   4  |   62.31  310 |   62.19  311 |   62.44  314 |   62.83  311  NEC
 312  Saint Peter's           =  62.16    2   9   69.26( 265)    0   0  |    0   1  |   62.00  313 |   61.96  314 |   63.22  306 |   62.34  316  METRO
 313  Le Moyne                =  62.14    3   9   70.49( 218)    0   1  |    0   2  |   62.05  312 |   61.98  313 |   62.84  310 |   62.25  318  NEC
 314  Nicholls                =  61.94    1  10   72.49( 156)    0   0  |    0   1  |   61.91  316 |   61.90  316 |   62.19  317 |   63.24  307  SOUTHLAND
 315  The Citadel             =  61.92    3   6   71.49( 183)    0   0  |    0   0  |   61.93  315 |   61.95  315 |   61.85  322 |   61.93  323  SOCON
 316  Bryant                  =  61.90    3   8   72.51( 154)    0   0  |    0   1  |   61.98  314 |   62.02  312 |   61.34  327 |   61.64  329  AM. EAST
 317  Hampton                 =  61.87    1   9   72.11( 166)    0   0  |    0   1  |   61.77  318 |   61.82  319 |   62.38  315 |   61.89  324  CAA
 318  Alabama A&M             =  61.87    3   5   70.89( 200)    0   0  |    0   0  |   61.87  317 |   61.88  317 |   61.81  323 |   63.29  304  SWAC
 319  Stonehill               =  61.65    3   6   74.12(  95)    0   1  |    0   1  |   61.49  321 |   61.71  320 |   62.21  316 |   63.55  299  NEC
 320  Central Connecticut     =  61.55    4   6   69.53( 258)    0   0  |    0   0  |   61.31  323 |   61.86  318 |   62.04  320 |   65.23  277  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 321  Mercyhurst              =  61.49    4   8   73.78( 105)    0   0  |    0   2  |   61.43  322 |   61.33  324 |   62.02  321 |   65.03  281  NEC
 322  North Alabama           =  61.42    2   6   76.27(  49)    0   1  |    0   1  |   61.54  319 |   61.53  322 |   60.69  332 |   61.99  321  UAC
 323  New Hampshire           =  61.34    5   7   68.24( 298)    0   0  |    0   2  |   61.50  320 |   61.30  325 |   60.77  331 |   62.43  314  AM. EAST
 324  Morehead State          =  61.34    3   8   71.25( 191)    0   0  |    0   2  |   61.22  324 |   61.23  326 |   62.06  319 |   63.54  300  OVC
 325  Manhattan               =  61.24    5   7   65.16( 352)    0   1  |    0   2  |   61.14  325 |   60.98  329 |   62.13  318 |   62.39  315  METRO
 326  Southern Indiana        =  61.17    2   9   70.76( 204)    0   2  |    0   2  |   61.14  326 |   61.14  327 |   61.37  325 |   59.36  345  OVC
 327  Bucknell                =  61.12    3   9   73.15( 126)    0   1  |    0   1  |   61.05  327 |   60.99  328 |   61.67  324 |   63.46  302  PATRIOT
 328  Detroit Mercy           =  61.03    1   8   73.73( 107)    0   1  |    0   2  |   60.40  333 |   61.43  323 |   63.01  308 |   65.21  278  HORIZON
 329  Binghamton              =  60.87    6   5   65.69( 347)    0   0  |    0   0  |   60.91  328 |   60.91  330 |   60.59  334 |   62.45  313  AM. EAST
 330  Cleveland State         =  60.86    3   6   72.65( 147)    0   0  |    0   0  |   60.52  332 |   61.55  321 |   61.05  329 |   64.26  293  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 331  Chicago State           =  60.68    4   9   75.81(  64)    0   1  |    0   2  |   60.80  329 |   60.27  334 |   60.98  330 |   64.66  286  NEC
 332  VMI                     =  60.45    4   5   64.52( 360)    0   0  |    0   1  |   60.62  331 |   60.49  331 |   59.68  338 |   58.65  349  SOCON
 333  South Carolina Upstate  =  60.37    3   9   67.44( 323)    0   0  |    0   0  |   60.20  336 |   60.25  335 |   61.34  326 |   61.02  338  BIG SOUTH
 334  Army                    =  60.34    4   7   64.94( 354)    0   1  |    0   1  |   60.37  334 |   60.13  336 |   60.61  333 |   61.11  336  PATRIOT
 335  West Georgia            =  60.34    1   8   74.95(  79)    0   1  |    0   1  |   60.18  337 |   60.31  333 |   61.08  328 |   61.12  335  UAC
 336  UTSA                    =  60.33    4   7   67.65( 319)    0   0  |    0   1  |   60.79  330 |   59.46  339 |   59.98  336 |   62.08  320  AMERICAN
 337  West Florida            =  60.29    1   9   68.60( 291)    0   0  |    0   0  |   60.35  335 |   60.32  332 |   59.96  337 |   57.73  352  ATLANTIC SUN
 338  Texas Southern          =  60.11    0  10   81.03(  13)    0   1  |    0   2  |   60.04  338 |   60.04  337 |   60.52  335 |   58.46  350  SWAC
 339  Maine                   =  59.72    4   9   68.93( 276)    0   0  |    0   0  |   59.78  339 |   59.77  338 |   59.39  340 |   61.28  334  AM. EAST
 340  New Haven               =  59.26    3   7   68.24( 299)    0   0  |    0   0  |   59.31  341 |   59.19  340 |   59.18  341 |   61.42  332  NEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 341  UL Monroe               =  59.20    1  11   78.67(  31)    0   1  |    0   4  |   59.37  340 |   58.90  342 |   59.07  343 |   57.01  357  SUN BELT
 342  Norfolk State           =  58.83    1  11   74.17(  94)    0   0  |    0   1  |   58.58  343 |   58.97  341 |   59.62  339 |   59.39  344  MEAC
 343  South Carolina State    =  58.71    3   9   69.65( 246)    0   0  |    0   0  |   58.74  342 |   58.74  343 |   58.54  346 |   58.87  347  MEAC
 344  Delaware State          =  58.52    3   8   65.85( 342)    0   1  |    0   1  |   58.56  344 |   58.57  344 |   58.26  350 |   57.02  356  MEAC
 345  Eastern Illinois        =  58.35    1  10   77.63(  35)    0   3  |    0   4  |   58.23  346 |   58.25  346 |   59.05  344 |   59.20  346  OVC
 346  Alabama State           =  58.32    2   8   80.33(  17)    0   1  |    0   3  |   58.33  345 |   58.41  345 |   58.13  351 |   63.62  298  SWAC
 347  Loyola Maryland         =  58.15    2   8   67.23( 328)    0   1  |    0   1  |   57.92  348 |   58.12  348 |   59.15  342 |   59.76  341  PATRIOT
 348  Niagara                 =  58.08    4   7   63.53( 364)    0   1  |    0   2  |   58.01  347 |   58.05  349 |   58.45  349 |   59.72  342  METRO
 349  North Carolina Central  =  57.87    0  11   76.73(  43)    0   1  |    0   1  |   57.91  349 |   57.93  350 |   57.59  353 |   54.78  361  MEAC
 350  Mount St. Mary's        =  57.83    3   9   67.74( 315)    0   1  |    0   2  |   57.52  353 |   58.20  347 |   58.45  348 |   61.62  330  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 351  UAlbany                 =  57.74    3  10   66.77( 332)    0   0  |    0   0  |   57.69  350 |   57.66  352 |   58.11  352 |   59.41  343  AM. EAST
 352  Holy Cross              =  57.70    1  10   69.06( 273)    0   0  |    0   1  |   57.44  354 |   57.60  353 |   59.01  345 |   57.55  353  PATRIOT
 353  Western Illinois        =  57.63    1  11   70.84( 202)    0   1  |    0   2  |   57.67  351 |   57.68  351 |   57.36  354 |   53.45  364  OVC
 354  NJIT                    =  57.54    3  11   70.59( 214)    0   0  |    0   1  |   57.35  355 |   57.44  355 |   58.53  347 |   60.39  340  AM. EAST
 355  Jackson State           =  57.48    2   9   83.91(   7)    0   2  |    0   4  |   57.57  352 |   57.53  354 |   56.99  355 |   61.68  328  SWAC
 356  Mississippi Valley Stat =  56.84    0  11   85.44(   3)    0   2  |    0   3  |   56.96  356 |   57.02  356 |   56.01  358 |   50.49  365  SWAC
 357  Coppin State            =  56.81    1  11   78.90(  29)    0   0  |    0   1  |   56.88  357 |   56.91  357 |   56.27  357 |   54.63  362  MEAC
 358  Gardner-Webb            =  56.39    1   9   73.92( 102)    0   2  |    0   3  |   56.40  358 |   56.43  358 |   56.31  356 |   54.12  363  BIG SOUTH
 359  Rider                   =  54.86    2  10   71.15( 197)    0   2  |    0   2  |   54.70  359 |   54.74  360 |   55.73  359 |   57.53  354  METRO
 360  Maryland Eastern Shore  =  54.40    0  13   76.64(  45)    0   0  |    0   1  |   54.36  360 |   54.78  359 |   53.87  363 |   55.70  359  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 18
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.94]                                               [  3.89]       [  3.91]       [  4.18]       [  3.33]
 361  Morgan State            =  54.23    2   8   64.93( 355)    0   0  |    0   0  |   54.14  361 |   54.32  361 |   54.48  360 |   56.83  358  MEAC
 362  Canisius                =  53.19    3   9   66.73( 333)    0   0  |    0   0  |   52.99  362 |   53.21  362 |   53.97  362 |   58.06  351  METRO
 363  Florida A&M             =  52.63    0  11   73.56( 111)    0   0  |    0   1  |   52.37  363 |   52.26  363 |   54.41  361 |   57.16  355  SWAC
 364  Alcorn State            =  50.48    0  12   81.40(  12)    0   2  |    0   3  |   50.16  364 |   50.86  364 |   51.12  364 |   55.65  360  SWAC
 365  Arkansas-Pine Bluff     =  47.04    0  12   84.74(   5)    0   1  |    0   6  |   46.35  365 |   47.73  365 |   48.76  365 |   58.73  348  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         86.69     16   Vanderbilt
   2  BIG 12                      86.41     16   Houston
   3  BIG TEN                     85.51     18   Illinois
   4  BIG EAST                    84.56     11   UConn
   5  ACC                         83.77     18   Duke
   6  PAC-12                      81.70      9   Utah State
   7  A10                         76.24     14   Saint Louis
   8  MOUNTAIN WEST               75.28     10   Grand Canyon
   9  WCC                         74.51     10   Saint Mary's
  10  AMERICAN                    73.12     13   Wichita State
  11  MVC                         72.49     11   Murray State
  12  CUSA                        71.54     10   Sam Houston
  13  MAC                         70.44     12   Akron
  14  BIG WEST                    69.88     12   UC Santa Barbara
  15  CAA                         69.58     13   UNC Wilmington
  16  IVY                         69.23      8   Pennsylvania
  17  SUN BELT                    68.44     14   Arkansas State
  18  SOUTHLAND                   68.30     12   McNeese
  19  BIG SKY                     68.21     11   Montana State
  20  SUMMIT                      67.68      8   St. Thomas
  21  SOCON                       67.41     11   Furman
  22  HORIZON                     66.27     12   Wright State
  23  UAC                         66.23      9   Central Arkansas
  24  BIG SOUTH                   66.03      9   High Point
  25  ATLANTIC SUN                65.09      8   Queens University
  26  OVC                         63.87      9   Tennessee State
  27  PATRIOT                     63.64     10   American University
  28  METRO                       62.66     13   Siena
  29  NEC                         61.89      9   Long Island University
  30  AM. EAST                    61.67      9   UMass Lowell
  31  SWAC                        58.65     12   Bethune-Cookman
  32  MEAC                        58.50      8   Howard
```
