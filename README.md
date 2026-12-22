# Sagarin-method college basketball ratings, 2026-27

An independent replica of Jeff Sagarin's men's college basketball ratings, laid out the way his page was. **Not affiliated with or endorsed by Jeff Sagarin**; he stopped publishing after 2022-23. How it works and how good it is:

- [What each rating means and when to use it](docs/RATINGS.md)
- [How it does against Kalshi, Polymarket and the sportsbooks](docs/MARKETS.md)
- [Method, sources, comparison with his published ratings, backtests](docs/METHOD.md)
- [Women's ratings, same method](WOMEN.md)
- [OLRE, Brady West's NCAA tournament rating (expected tournament wins), revived](docs/OLRE.md)
- [Injury adjustment: a team's rating without a player, from the player ratings](docs/INJURY.md)
- Player ratings in the style of WINVAL, the Winston-Sagarin system: [NBA](WINVAL.md) · [men's college](WINVAL_MEN.md) · [women's college](WINVAL_WOMEN.md)

Ratings through 2026-12-21. Regenerate with `python -m sagarin page --markdown > README.md` (Python 3.10+, standard library only).

```
SAGARIN-METHOD COLLEGE BASKETBALL RATINGS 2026-27 - an independent replica

This is NOT Jeff Sagarin's own rating. He stopped publishing after the 2022-23 season; this rebuilds
his method from what he described on his pages, and matches his published finals (2010-11 through
2022-23) at a rank correlation of 0.987 to 0.999. What each column means: docs/RATINGS.md;
against the betting markets: docs/MARKETS.md; method and tests: docs/METHOD.md

Through games of 2026 December 21 Monday.

RATINGS, WON-LOST records and SCHEDULE strengths count only games between the 365 Division I
teams listed here.

TO PREDICT A GAME, subtract the visitor's RATING from the home team's and add the HOME ADVANTAGE
shown above the column (nothing on a neutral floor). For example, a home team rated 85 playing a
visitor rated 80 is favoured by 5 + 3.81 = 8.8 points. The chance of winning is about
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
2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
   1  Illinois                = 103.73   11   1   76.07(  52)    2   1  |    3   1  |  104.27    1 |  103.62    1 |  101.64    1 |   95.02    3  BIG TEN
   2  Houston                 =  96.23   12   1   77.91(  32)    2   1  |    3   1  |   96.44    2 |   96.44    2 |   94.92    4 |   95.04    2  BIG 12
   3  Duke                    =  95.65   11   2   76.14(  48)    3   2  |    3   2  |   95.82    3 |   95.28    4 |   95.61    2 |   95.59    1  ACC
   4  Vanderbilt              =  95.28   13   0   68.62( 293)    0   0  |    1   0  |   95.46    4 |   95.46    3 |   94.15    5 |   92.93    7  SEC
   5  Arizona                 =  95.03   11   2   79.79(  22)    2   2  |    4   2  |   95.07    5 |   94.92    5 |   95.08    3 |   94.68    4  BIG 12
   6  Utah State              =  93.88   11   2   72.53( 150)    1   0  |    2   0  |   94.11    6 |   93.94    6 |   92.76    8 |   87.62   22  PAC-12
   7  UCLA                    =  93.71   11   1   73.20( 122)    2   0  |    2   1  |   94.05    7 |   93.47    7 |   92.71    9 |   89.26   16  BIG TEN
   8  Miami                   =  93.48   11   3   68.38( 297)    1   2  |    3   3  |   93.73    8 |   93.28    9 |   92.83    7 |   86.94   27  ACC
   9  Kansas                  =  93.38   10   2   79.93(  20)    1   2  |    3   2  |   93.67    9 |   93.42    8 |   92.10   11 |   90.45   11  BIG 12
  10  Florida                 =  92.81   11   2   77.30(  35)    2   2  |    2   2  |   92.82   10 |   92.78   10 |   92.85    6 |   93.97    5  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
  11  Nebraska                =  92.63   12   1   71.87( 176)    0   0  |    1   1  |   92.68   11 |   92.69   11 |   92.33   10 |   89.86   13  BIG TEN
  12  Texas                   =  92.37   13   0   68.68( 292)    1   0  |    4   0  |   92.65   12 |   92.14   12 |   91.58   12 |   91.18    8  SEC
  13  St. John's              =  92.09   11   2   75.62(  64)    2   0  |    3   2  |   92.32   13 |   91.98   13 |   91.32   14 |   90.50   10  BIG EAST
  14  UConn                   =  91.84    8   4   79.62(  23)    2   4  |    3   4  |   92.00   14 |   91.92   14 |   90.96   17 |   89.41   14  BIG EAST
  15  Virginia                =  91.79   12   1   73.14( 126)    1   0  |    3   1  |   91.91   15 |   91.80   15 |   91.27   15 |   90.30   12  ACC
  16  BYU                     =  91.45   10   3   75.31(  68)    0   2  |    1   3  |   91.52   16 |   91.52   16 |   91.04   16 |   86.31   32  BIG 12
  17  Iowa State              =  90.94   10   3   70.80( 214)    0   1  |    3   2  |   90.85   19 |   90.87   17 |   91.50   13 |   89.36   15  BIG 12
  18  Gonzaga                 =  90.85    6   5   81.98(  13)    0   3  |    2   5  |   91.06   17 |   90.64   19 |   90.36   19 |   86.53   30  PAC-12
  19  Texas Tech              =  90.67    9   3   73.97( 100)    1   1  |    2   3  |   90.86   18 |   90.74   18 |   89.73   22 |   87.93   21  BIG 12
  20  Michigan State          =  90.45   11   1   75.68(  61)    2   0  |    4   1  |   90.48   20 |   90.52   20 |   90.21   20 |   92.99    6  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
  21  Indiana                 =  90.23   13   0   73.52( 116)    0   0  |    4   0  |   90.43   21 |   90.01   21 |   89.79   21 |   90.66    9  BIG TEN
  22  LSU                     =  89.93   12   0   72.94( 136)    2   0  |    2   0  |   90.17   22 |   89.95   23 |   88.89   23 |   89.21   17  SEC
  23  Michigan                =  89.67    8   5   78.15(  30)    0   2  |    2   3  |   89.37   26 |   89.99   22 |   90.39   18 |   89.11   18  BIG TEN
  24  West Virginia           =  89.21   12   2   72.50( 152)    0   2  |    2   2  |   89.51   23 |   89.03   25 |   88.27   25 |   86.80   28  BIG 12
  25  Ole Miss                =  89.19   11   1   71.41( 192)    1   1  |    2   1  |   89.40   25 |   89.41   24 |   87.89   27 |   86.23   33  SEC
  26  USC                     =  89.05   12   1   74.65(  88)    1   1  |    1   1  |   89.45   24 |   88.90   26 |   87.62   30 |   86.48   31  BIG TEN
  27  Marquette               =  88.89    9   4   72.73( 144)    0   2  |    0   3  |   89.31   27 |   88.48   28 |   87.85   28 |   80.31   71  BIG EAST
  28  Alabama                 =  88.62    8   5   82.53(   9)    1   3  |    1   5  |   88.63   29 |   88.79   27 |   88.25   26 |   87.41   23  SEC
  29  Texas A&M               =  88.41   12   1   68.47( 295)    0   0  |    3   0  |   88.80   28 |   88.04   29 |   87.44   31 |   87.30   24  SEC
  30  Auburn                  =  87.83    8   4   73.61( 113)    0   2  |    0   2  |   87.94   30 |   87.85   30 |   87.31   33 |   82.96   51  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
  31  Tennessee               =  87.55   10   3   75.05(  77)    2   0  |    2   3  |   87.47   32 |   87.66   31 |   87.70   29 |   88.11   20  SEC
  32  Purdue                  =  87.34    8   6   77.25(  36)    0   2  |    1   3  |   87.18   34 |   86.98   35 |   88.66   24 |   83.77   48  BIG TEN
  33  Oklahoma State          =  87.33   10   3   73.72( 105)    0   0  |    1   2  |   87.74   31 |   87.08   33 |   86.06   38 |   82.51   55  BIG 12
  34  Baylor                  =  87.19    8   3   74.81(  81)    0   2  |    1   3  |   87.35   33 |   87.37   32 |   86.18   36 |   84.26   43  BIG 12
  35  Arkansas                =  86.99    8   4   72.87( 139)    0   4  |    0   4  |   86.88   37 |   87.01   34 |   87.38   32 |   86.71   29  SEC
  36  Louisville              =  86.83    9   4   79.47(  24)    2   2  |    4   3  |   86.98   35 |   86.59   38 |   86.63   34 |   88.30   19  ACC
  37  TCU                     =  86.75   10   2   70.64( 221)    1   0  |    2   2  |   86.90   36 |   86.82   36 |   85.97   39 |   85.72   35  BIG 12
  38  Iowa                    =  86.71    9   4   74.78(  82)    0   2  |    2   3  |   86.80   38 |   86.80   37 |   86.16   37 |   85.34   37  BIG TEN
  39  San Diego State         =  86.33    9   2   76.07(  50)    1   2  |    1   2  |   86.45   39 |   86.40   39 |   85.68   42 |   84.76   40  PAC-12
  40  Cincinnati              =  86.27   11   1   71.36( 194)    0   0  |    0   1  |   86.37   40 |   86.36   40 |   85.72   41 |   86.00   34  BIG 12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
  41  Ohio State              =  86.12    7   6   77.49(  33)    1   4  |    1   4  |   86.16   41 |   86.11   41 |   85.97   40 |   82.38   57  BIG TEN
  42  Kentucky                =  85.37    9   3   75.26(  70)    1   2  |    2   2  |   85.42   42 |   84.74   43 |   86.35   35 |   86.96   26  SEC
  43  Saint Mary's            =  85.12    9   4   76.34(  43)    1   1  |    2   2  |   85.35   43 |   85.03   42 |   84.26   44 |   84.48   42  WCC
  44  NC State                =  84.40    9   4   72.36( 160)    0   1  |    2   1  |   84.47   46 |   84.49   45 |   83.93   48 |   83.12   50  ACC
  45  Creighton               =  84.37   10   3   79.88(  21)    3   1  |    5   2  |   84.57   44 |   84.15   49 |   83.95   47 |   85.13   38  BIG EAST
  46  Minnesota               =  84.35    9   4   73.57( 114)    0   2  |    2   2  |   84.56   45 |   84.49   46 |   83.17   54 |   81.58   62  BIG TEN
  47  Syracuse                =  84.29   10   2   66.33( 342)    0   2  |    0   2  |   84.38   47 |   83.90   50 |   84.62   43 |   82.00   60  ACC
  48  Murray State            =  84.09   13   1   67.99( 308)    0   0  |    0   1  |   84.14   49 |   84.24   48 |   83.59   51 |   81.57   63  MVC
  49  Pittsburgh              =  84.06   13   1   71.64( 182)    0   1  |    0   1  |   84.12   50 |   84.65   44 |   82.67   58 |   84.94   39  ACC
  50  Saint Louis             =  83.93    9   4   70.14( 237)    0   0  |    0   1  |   84.28   48 |   83.15   56 |   83.86   49 |   82.66   53  A10


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
  51  North Carolina          =  83.88    9   4   75.13(  74)    0   1  |    1   3  |   83.79   52 |   84.36   47 |   83.36   52 |   84.11   46  ACC
  52  SMU                     =  83.86   11   2   68.90( 285)    0   2  |    1   2  |   84.03   51 |   83.40   53 |   84.00   46 |   85.43   36  ACC
  53  Seton Hall              =  83.70   12   1   71.78( 178)    0   0  |    1   1  |   83.72   53 |   83.68   51 |   83.62   50 |   87.30   25  BIG EAST
  54  Wisconsin               =  83.35    7   5   76.28(  45)    0   0  |    1   3  |   83.26   59 |   83.14   57 |   84.08   45 |   82.64   54  BIG TEN
  55  Virginia Tech           =  83.33   11   3   70.48( 229)    0   2  |    1   3  |   83.42   55 |   83.50   52 |   82.64   59 |   82.83   52  ACC
  56  Wake Forest             =  83.28    9   4   69.18( 274)    0   3  |    0   3  |   83.33   58 |   83.30   55 |   83.03   55 |   79.92   75  ACC
  57  Florida State           =  83.21    9   4   68.91( 283)    0   2  |    0   4  |   83.34   57 |   83.33   54 |   82.46   62 |   80.50   70  ACC
  58  George Washington       =  83.20   11   2   66.96( 329)    1   0  |    1   0  |   83.41   56 |   82.82   62 |   83.00   56 |   80.60   68  A10
  59  Missouri                =  83.07    7   6   75.50(  67)    0   4  |    1   6  |   83.53   54 |   82.84   61 |   81.53   70 |   79.39   81  SEC
  60  Georgia                 =  83.03   10   3   68.83( 287)    0   1  |    0   2  |   83.03   61 |   82.89   60 |   83.29   53 |   84.50   41  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
  61  Grand Canyon            =  82.93   10   2   72.48( 155)    0   1  |    1   2  |   83.05   60 |   82.90   58 |   82.45   63 |   84.04   47  MOUNTAIN WEST
  62  VCU                     =  82.70    9   3   70.63( 224)    0   0  |    0   0  |   82.71   63 |   82.71   64 |   82.59   60 |   82.08   59  A10
  63  Xavier                  =  82.67    9   4   72.06( 165)    0   1  |    1   4  |   82.88   62 |   82.89   59 |   81.35   72 |   79.93   73  BIG EAST
  64  Boise State             =  82.63    8   4   72.83( 142)    0   1  |    0   1  |   82.57   65 |   82.80   63 |   82.58   61 |   79.93   74  PAC-12
  65  Villanova               =  82.61    8   4   76.36(  42)    1   1  |    1   3  |   82.55   66 |   82.59   66 |   82.88   57 |   84.21   45  BIG EAST
  66  New Mexico              =  82.54    9   3   73.31( 118)    1   0  |    2   0  |   82.66   64 |   82.67   65 |   81.78   65 |   83.30   49  MOUNTAIN WEST
  67  DePaul                  =  82.30    8   4   72.81( 143)    0   1  |    1   3  |   82.48   67 |   82.40   68 |   81.29   73 |   79.46   80  BIG EAST
  68  Notre Dame              =  82.28   11   3   71.64( 184)    0   2  |    2   3  |   82.45   68 |   82.42   67 |   81.27   74 |   82.35   58  ACC
  69  Nevada                  =  82.09   10   2   73.08( 128)    0   0  |    1   0  |   82.15   70 |   82.15   69 |   81.69   67 |   82.51   56  MOUNTAIN WEST
  70  Mississippi State       =  82.02    9   4   73.68( 109)    0   0  |    0   1  |   82.25   69 |   82.11   70 |   80.88   76 |   78.54   87  SEC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
  71  Providence              =  81.99    8   5   74.89(  80)    0   3  |    0   4  |   82.13   71 |   81.83   72 |   81.69   68 |   79.76   77  BIG EAST
  72  Wichita State           =  81.85    9   3   71.94( 170)    0   0  |    1   1  |   82.04   72 |   81.85   71 |   81.07   75 |   80.80   65  AMERICAN
  73  California              =  81.82    9   3   69.44( 260)    0   2  |    1   3  |   81.85   73 |   81.80   73 |   81.75   66 |   81.46   64  ACC
  74  Arizona State           =  81.71    9   3   70.11( 238)    0   1  |    0   1  |   81.73   74 |   81.75   74 |   81.56   69 |   80.57   69  BIG 12
  75  Oklahoma                =  81.30    8   4   68.04( 306)    0   0  |    2   2  |   81.03   76 |   81.31   76 |   82.40   64 |   79.90   76  SEC
  76  Santa Clara             =  81.09    9   5   75.14(  72)    0   0  |    0   1  |   81.05   75 |   81.04   78 |   81.37   71 |   81.75   61  WCC
  77  Rutgers                 =  80.83    8   4   69.94( 246)    1   2  |    1   2  |   80.98   77 |   80.95   80 |   79.97   82 |   77.82   95  BIG TEN
  78  High Point              =  80.74   13   1   67.17( 326)    0   1  |    1   1  |   80.75   79 |   81.10   77 |   79.98   81 |   84.24   44  BIG SOUTH
  79  Oregon State            =  80.71   13   1   66.73( 335)    0   0  |    0   0  |   80.92   78 |   80.97   79 |   79.31   89 |   79.97   72  PAC-12
  80  Butler                  =  80.58    8   5   70.65( 220)    0   1  |    0   2  |   80.56   82 |   80.92   81 |   80.06   80 |   77.85   94  BIG EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
  81  Seattle U               =  80.52    9   3   68.20( 304)    0   0  |    0   0  |   80.06   87 |   81.56   75 |   80.56   79 |   75.99  111  WCC
  82  Tulsa                   =  80.45    8   4   70.10( 240)    0   1  |    0   1  |   80.42   83 |   80.31   85 |   80.84   77 |   78.78   85  AMERICAN
  83  Wyoming                 =  80.45    9   3   70.60( 226)    0   0  |    0   0  |   80.66   80 |   80.34   84 |   79.75   86 |   78.74   86  MOUNTAIN WEST
  84  UCF                     =  80.43    7   6   73.00( 132)    0   2  |    0   2  |   80.37   84 |   80.45   83 |   80.61   78 |   77.90   93  BIG 12
  85  Oregon                  =  80.40    7   5   74.36(  92)    0   3  |    0   4  |   80.58   81 |   80.53   82 |   79.37   88 |   77.77   96  BIG TEN
  86  South Florida           =  80.12    8   5   70.97( 208)    0   0  |    1   1  |   80.19   85 |   80.12   86 |   79.84   84 |   78.88   83  AMERICAN
  87  Colorado                =  80.08    6   6   74.22(  95)    0   0  |    0   2  |   80.12   86 |   80.06   87 |   79.92   83 |   76.56  105  BIG 12
  88  Memphis                 =  79.74    7   5   81.72(  14)    1   2  |    2   3  |   80.03   88 |   79.80   88 |   78.39   96 |   79.71   78  AMERICAN
  89  Stanford                =  79.64    9   4   71.14( 201)    0   0  |    0   2  |   79.64   89 |   79.55   89 |   79.83   85 |   79.57   79  ACC
  90  Maryland                =  79.16    6   7   76.07(  51)    0   2  |    1   4  |   79.38   90 |   79.02   90 |   78.46   93 |   74.94  121  BIG TEN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
  91  Washington              =  79.02    6   6   75.29(  69)    0   2  |    0   4  |   78.98   93 |   78.91   93 |   79.38   87 |   78.54   88  BIG TEN
  92  South Carolina          =  78.97   10   2   69.25( 267)    0   0  |    1   1  |   79.09   91 |   79.00   91 |   78.43   94 |   80.60   67  SEC
  93  Texas State             =  78.83   13   2   66.61( 337)    0   1  |    0   1  |   79.06   92 |   78.94   92 |   77.61   99 |   76.89  102  PAC-12
  94  Georgetown              =  78.80    9   4   67.49( 318)    0   2  |    0   2  |   78.85   94 |   78.82   94 |   78.52   91 |   79.04   82  BIG EAST
  95  Davidson                =  78.71   11   2   68.47( 296)    0   0  |    0   0  |   78.79   95 |   78.67   95 |   78.42   95 |   78.27   90  A10
  96  Clemson                 =  78.57    6   7   74.74(  83)    0   1  |    0   4  |   78.44   96 |   78.48   96 |   79.27   90 |   78.25   91  ACC
  97  George Mason            =  78.36   10   2   64.22( 363)    0   0  |    0   0  |   78.40   97 |   78.37   97 |   78.17   97 |   77.45   97  A10
  98  UC Santa Barbara        =  78.18    8   1   67.28( 323)    0   0  |    0   0  |   78.35   98 |   78.31   98 |   77.17  103 |   76.66  103  BIG WEST
  99  Akron                   =  77.94    6   3   69.27( 266)    0   0  |    0   0  |   77.84  100 |   77.85  100 |   78.52   92 |   76.99  101  MAC
 100  Boston College          =  77.82   10   3   66.55( 339)    0   0  |    0   1  |   77.90   99 |   77.85   99 |   77.37  101 |   76.57  104  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 101  Colorado State          =  77.45    9   5   74.01(  99)    0   1  |    0   1  |   77.38  102 |   77.57  101 |   77.57  100 |   78.41   89  PAC-12
 102  McNeese                 =  77.36    9   2   70.10( 241)    0   0  |    0   0  |   77.29  103 |   77.30  104 |   77.78   98 |   80.62   66  SOUTHLAND
 103  Illinois State          =  77.26    6   6   73.53( 115)    0   0  |    0   3  |   77.22  104 |   77.33  103 |   77.31  102 |   75.38  116  MVC
 104  Wright State            =  77.21    7   4   70.67( 217)    0   0  |    0   0  |   77.43  101 |   77.46  102 |   75.82  111 |   74.28  129  HORIZON
 105  Sam Houston             =  77.07    5   6   79.94(  19)    0   1  |    0   2  |   77.18  105 |   77.00  105 |   76.70  106 |   75.93  112  CUSA
 106  UC Irvine               =  76.88    7   3   72.69( 145)    0   0  |    0   0  |   76.84  106 |   76.94  106 |   76.95  104 |   77.15   99  BIG WEST
 107  Miami (OH)              =  76.46    8   2   69.42( 262)    0   0  |    0   0  |   76.47  108 |   76.45  107 |   76.42  108 |   78.79   84  MAC
 108  UNLV                    =  76.36    6   6   76.67(  40)    0   1  |    0   3  |   76.39  109 |   76.35  108 |   76.27  110 |   76.05  110  MOUNTAIN WEST
 109  Western Kentucky        =  76.33    6   4   74.15(  97)    0   1  |    0   1  |   76.53  107 |   76.32  110 |   75.46  113 |   74.80  123  CUSA
 110  UNC Wilmington          =  76.32   10   1   68.33( 299)    0   0  |    0   0  |   76.29  110 |   76.34  109 |   76.38  109 |   78.16   92  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 111  Dayton                  =  76.25    6   7   71.01( 206)    0   0  |    0   1  |   76.10  112 |   76.30  111 |   76.83  105 |   74.08  131  A10
 112  Kansas State            =  76.17    7   6   73.91( 102)    0   2  |    1   3  |   76.19  111 |   75.96  112 |   76.44  107 |   76.54  106  BIG 12
 113  Penn State              =  75.47    9   4   67.73( 312)    0   2  |    0   3  |   75.62  113 |   75.57  113 |   74.68  119 |   76.26  108  BIG TEN
 114  Montana State           =  75.35    4   6   77.44(  34)    0   2  |    0   3  |   75.37  115 |   75.55  114 |   74.90  115 |   73.02  145  BIG SKY
 115  Rhode Island            =  75.20    9   2   65.53( 353)    0   0  |    0   0  |   75.33  116 |   75.15  115 |   74.73  117 |   75.56  115  A10
 116  Saint Joseph's          =  75.12    9   2   65.56( 352)    0   0  |    0   0  |   75.11  117 |   75.10  116 |   75.23  114 |   77.09  100  A10
 117  Tennessee Tech          =  75.06    8   3   71.69( 179)    0   2  |    0   2  |   75.61  114 |   74.28  122 |   74.15  127 |   71.59  167  SOCON
 118  Charlotte               =  75.02   10   2   69.59( 254)    0   0  |    0   0  |   75.09  118 |   75.08  117 |   74.58  120 |   77.29   98  AMERICAN
 119  St. Bonaventure         =  74.63    9   4   66.79( 331)    0   0  |    0   0  |   74.78  119 |   74.71  118 |   73.87  131 |   74.05  132  A10
 120  Belmont                 =  74.61    7   5   71.91( 172)    0   0  |    0   0  |   74.46  121 |   74.45  120 |   75.54  112 |   76.48  107  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 121  Stephen F. Austin       =  74.51    6   5   71.21( 198)    0   0  |    0   0  |   74.47  120 |   74.47  119 |   74.78  116 |   74.95  120  SOUTHLAND
 122  Arkansas State          =  74.26   10   3   66.33( 343)    0   0  |    0   1  |   74.10  124 |   74.41  121 |   74.70  118 |   75.16  117  SUN BELT
 123  Pacific                 =  74.19    7   5   69.57( 256)    0   0  |    0   0  |   74.14  123 |   74.18  123 |   74.43  122 |   73.98  134  WCC
 124  James Madison           =  74.10    8   4   69.61( 251)    0   0  |    0   1  |   74.27  122 |   73.97  125 |   73.64  133 |   72.72  149  SUN BELT
 125  Kennesaw State          =  74.09    7   3   69.01( 280)    0   0  |    0   1  |   74.07  125 |   73.89  126 |   74.54  121 |   74.71  124  CUSA
 126  Northwestern            =  74.06    6   7   74.53(  89)    0   2  |    0   3  |   73.98  127 |   74.08  124 |   74.35  124 |   76.17  109  BIG TEN
 127  St. Thomas              =  73.98    7   7   68.88( 286)    0   0  |    0   1  |   73.96  128 |   73.82  127 |   74.35  125 |   71.27  172  SUMMIT
 128  Cal State Fullerton     =  73.89    6   4   72.93( 137)    0   2  |    0   3  |   74.04  126 |   73.70  130 |   73.65  132 |   73.69  137  BIG WEST
 129  Towson                  =  73.86    6   5   70.63( 222)    0   0  |    0   0  |   73.91  129 |   73.56  135 |   74.21  126 |   72.38  153  CAA
 130  UIC                     =  73.79    8   4   66.75( 334)    0   0  |    0   1  |   73.69  132 |   73.71  129 |   74.38  123 |   74.69  125  MVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 131  Richmond                =  73.76    8   5   69.64( 249)    0   0  |    0   0  |   73.88  130 |   73.69  132 |   73.35  134 |   73.36  141  A10
 132  Liberty                 =  73.70    6   4   71.66( 181)    0   0  |    0   0  |   73.66  134 |   73.66  133 |   73.97  129 |   74.61  126  CUSA
 133  San Diego               =  73.68    8   4   71.67( 180)    0   0  |    0   1  |   73.84  131 |   73.76  128 |   72.85  139 |   74.05  133  WCC
 134  Furman                  =  73.62    9   2   67.05( 328)    0   0  |    0   0  |   73.68  133 |   73.70  131 |   73.20  137 |   74.27  130  SOCON
 135  Southern Illinois       =  73.56    6   5   68.53( 294)    0   0  |    0   0  |   73.50  136 |   73.48  136 |   73.99  128 |   72.05  157  MVC
 136  App State               =  73.55    7   5   73.69( 107)    0   0  |    0   2  |   73.64  135 |   73.60  134 |   73.07  138 |   73.90  136  SUN BELT
 137  Loyola Chicago          =  73.30    7   5   71.35( 195)    0   0  |    0   0  |   73.40  137 |   73.40  137 |   72.66  145 |   71.35  171  A10
 138  Portland State          =  73.29    5   5   76.52(  41)    0   0  |    0   1  |   73.23  139 |   73.37  138 |   73.35  135 |   73.96  135  BIG SKY
 139  Hawai'i                 =  73.18    5   4   69.22( 269)    0   0  |    0   0  |   73.02  141 |   73.14  140 |   73.94  130 |   73.45  140  MOUNTAIN WEST
 140  Central Arkansas        =  73.14    6   4   78.79(  26)    0   2  |    0   4  |   73.25  138 |   73.16  139 |   72.65  146 |   75.88  114  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 141  Fordham                 =  73.00   10   2   65.18( 357)    0   1  |    0   1  |   73.00  142 |   73.10  141 |   72.81  140 |   75.93  113  A10
 142  Old Dominion            =  72.98    8   4   70.44( 230)    0   1  |    0   1  |   73.15  140 |   72.94  143 |   72.31  151 |   72.66  150  SUN BELT
 143  Washington State        =  72.94    4   9   76.30(  44)    0   1  |    0   2  |   72.93  143 |   73.09  142 |   72.68  143 |   71.08  174  PAC-12
 144  San Francisco           =  72.92    8   6   71.59( 186)    0   0  |    0   0  |   72.87  144 |   72.84  144 |   73.24  136 |   74.31  127  WCC
 145  Marshall                =  72.66    6   6   69.22( 270)    0   0  |    0   1  |   72.77  145 |   72.80  145 |   71.91  159 |   69.91  201  SUN BELT
 146  Utah Valley             =  72.52    5   5   72.60( 148)    0   0  |    0   0  |   72.50  147 |   72.50  149 |   72.67  144 |   75.03  119  BIG WEST
 147  North Texas             =  72.51    7   5   69.57( 257)    0   0  |    0   0  |   72.54  146 |   72.56  147 |   72.27  153 |   72.90  146  AMERICAN
 148  William & Mary          =  72.42    5   5   74.69(  86)    0   2  |    0   2  |   72.33  151 |   72.56  148 |   72.52  148 |   73.49  139  CAA
 149  Rice                    =  72.41    7   4   71.64( 183)    0   0  |    0   0  |   72.46  148 |   72.41  151 |   72.20  155 |   72.62  152  AMERICAN
 150  Siena                   =  72.41   10   4   69.86( 247)    0   1  |    0   1  |   72.38  150 |   72.48  150 |   72.36  149 |   74.85  122  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 151  Valparaiso              =  72.39    6   4   68.90( 284)    0   0  |    1   0  |   72.43  149 |   72.33  152 |   72.32  150 |   73.23  142  MVC
 152  Pennsylvania            =  72.28    7   4   68.75( 290)    0   1  |    0   1  |   72.23  152 |   72.23  153 |   72.56  147 |   73.54  138  IVY
 153  Kent State              =  72.27    8   3   70.28( 231)    0   0  |    0   0  |   72.00  153 |   72.63  146 |   72.77  141 |   75.03  118  MAC
 154  Yale                    =  71.95    5   6   73.70( 106)    0   0  |    0   1  |   71.82  154 |   71.85  154 |   72.71  142 |   74.30  128  IVY
 155  Utah                    =  71.79    6   6   69.43( 261)    0   0  |    0   1  |   71.73  156 |   71.73  155 |   72.17  157 |   72.62  151  BIG 12
 156  Tennessee State         =  71.76    4   4   73.63( 112)    0   0  |    0   3  |   71.74  155 |   71.72  156 |   71.92  158 |   70.89  180  OVC
 157  Campbell                =  71.69    6   7   74.04(  98)    0   1  |    0   2  |   71.60  157 |   71.66  158 |   72.18  156 |   71.48  169  CAA
 158  Temple                  =  71.63    6   6   70.92( 209)    0   0  |    0   0  |   71.46  159 |   71.67  157 |   72.28  152 |   72.00  159  AMERICAN
 159  Florida Atlantic        =  71.54    5   6   73.14( 125)    0   0  |    0   0  |   71.57  158 |   71.56  159 |   71.41  166 |   73.04  144  AMERICAN
 160  Stony Brook             =  71.36    7   3   65.91( 348)    0   0  |    0   1  |   71.35  161 |   71.34  160 |   71.46  165 |   71.12  173  CAA


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 161  UT Martin               =  71.25    5   6   72.18( 164)    0   0  |    0   0  |   71.45  160 |   71.23  161 |   70.42  186 |   69.68  207  OVC
 162  Cornell                 =  71.21    5   5   68.13( 305)    0   0  |    0   1  |   71.16  163 |   71.07  165 |   71.66  161 |   70.28  190  IVY
 163  Charleston              =  71.18    5   5   71.33( 196)    0   0  |    0   0  |   71.18  162 |   71.22  162 |   71.14  170 |   71.88  160  CAA
 164  Idaho                   =  71.11    2   7   73.18( 123)    0   0  |    0   0  |   70.98  171 |   71.04  167 |   71.82  160 |   68.68  222  BIG SKY
 165  San José State          =  71.10    7   5   68.28( 301)    0   0  |    0   0  |   71.08  167 |   71.10  164 |   71.17  168 |   71.06  175  MOUNTAIN WEST
 166  Pepperdine              =  71.08    8   4   67.49( 317)    0   0  |    0   0  |   71.13  164 |   71.11  163 |   70.85  176 |   70.13  195  WCC
 167  Florida International   =  71.07    7   4   68.81( 289)    0   0  |    0   0  |   71.06  168 |   70.88  172 |   71.52  163 |   72.31  155  CUSA
 168  Middle Tennessee        =  71.02    6   5   72.84( 141)    0   1  |    0   2  |   70.94  172 |   70.86  174 |   71.66  162 |   73.18  143  CUSA
 169  Texas A&M-Corpus Christ =  71.01    5   6   75.05(  78)    0   0  |    0   0  |   70.99  170 |   70.98  170 |   71.18  167 |   71.80  162  SOUTHLAND
 170  Georgia Tech            =  70.98    7   6   66.48( 340)    0   1  |    0   2  |   70.92  173 |   71.03  168 |   71.16  169 |   71.06  176  ACC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 171  South Dakota State      =  70.98    8   4   67.70( 313)    0   0  |    0   0  |   71.03  169 |   71.00  169 |   70.70  181 |   72.00  158  SUMMIT
 172  Toledo                  =  70.96    6   6   71.93( 171)    0   1  |    0   1  |   70.90  175 |   71.05  166 |   71.07  171 |   72.84  148  MAC
 173  UT Rio Grande Valley    =  70.93    5   6   71.88( 175)    0   0  |    0   0  |   70.83  176 |   70.87  173 |   71.49  164 |   71.78  163  SOUTHLAND
 174  Duquesne                =  70.93    7   5   63.69( 365)    0   0  |    0   0  |   70.90  174 |   70.97  171 |   70.97  174 |   70.58  182  A10
 175  Columbia                =  70.92    8   4   64.85( 359)    0   1  |    0   1  |   71.12  165 |   70.59  182 |   70.66  182 |   71.61  165  IVY
 176  Northern Iowa           =  70.90    4   8   74.22(  94)    0   2  |    0   2  |   70.62  182 |   70.83  176 |   72.24  154 |   72.85  147  MVC
 177  Lamar                   =  70.89    5   6   69.22( 272)    0   0  |    0   0  |   71.11  166 |   70.67  179 |   70.38  187 |   68.36  223  SOUTHLAND
 178  Drake                   =  70.75    6   6   69.27( 265)    0   1  |    0   1  |   70.69  179 |   70.76  177 |   71.00  173 |   70.23  192  MVC
 179  Boston University       =  70.72    8   4   69.00( 281)    0   0  |    0   0  |   70.76  178 |   70.62  181 |   70.73  179 |   71.02  178  PATRIOT
 180  Bowling Green           =  70.70    5   6   69.64( 250)    0   1  |    0   1  |   70.59  183 |   70.83  175 |   70.94  175 |   70.47  184  MAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 181  Delaware                =  70.67    6   5   72.33( 161)    0   1  |    0   1  |   70.77  177 |   70.70  178 |   70.16  191 |   70.06  197  CUSA
 182  Louisiana Tech          =  70.64    7   5   70.24( 233)    0   1  |    0   1  |   70.63  181 |   70.64  180 |   70.73  180 |   72.38  154  SUN BELT
 183  Ohio                    =  70.49    7   3   68.34( 298)    0   0  |    0   1  |   70.55  184 |   70.52  184 |   70.22  190 |   71.88  161  MAC
 184  Colgate                 =  70.49    5   6   74.52(  90)    0   1  |    0   2  |   70.65  180 |   70.07  191 |   70.61  183 |   70.16  194  PATRIOT
 185  Princeton               =  70.43    6   5   71.94( 169)    0   0  |    0   0  |   70.49  185 |   70.49  185 |   70.07  193 |   70.35  189  IVY
 186  East Tennessee State    =  70.41    7   5   67.77( 310)    0   0  |    0   1  |   70.37  187 |   70.39  187 |   70.59  184 |   71.55  168  SOCON
 187  Western Michigan        =  70.34    6   3   68.72( 291)    0   0  |    0   0  |   70.48  186 |   70.57  183 |   69.31  201 |   69.91  200  MAC
 188  Eastern Michigan        =  70.27    6   5   70.56( 227)    0   0  |    0   1  |   70.32  188 |   70.15  189 |   70.28  189 |   70.40  186  MAC
 189  Hofstra                 =  70.22    3   9   72.99( 133)    0   1  |    0   3  |   69.98  193 |   70.47  186 |   70.79  177 |   69.27  212  CAA
 190  UTEP                    =  70.17    7   4   66.67( 336)    0   0  |    0   0  |   70.22  189 |   70.32  188 |   69.66  198 |   69.76  205  MOUNTAIN WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 191  New Mexico State        =  70.16    2   8   76.07(  53)    0   1  |    0   3  |   70.06  191 |   70.06  192 |   70.74  178 |   67.87  228  CUSA
 192  Cal State Northridge    =  70.11    4   5   70.87( 210)    0   0  |    0   0  |   70.06  190 |   70.09  190 |   70.36  188 |   70.37  187  BIG WEST
 193  UAB                     =  70.07    6   7   69.16( 275)    0   0  |    0   0  |   70.02  192 |   69.98  196 |   70.45  185 |   71.60  166  AMERICAN
 194  UC Davis                =  70.01    7   4   64.38( 362)    0   0  |    0   0  |   69.78  196 |   69.99  195 |   71.06  172 |   70.21  193  MOUNTAIN WEST
 195  Massachusetts           =  69.93    6   5   68.26( 302)    0   0  |    0   0  |   69.96  194 |   69.99  194 |   69.71  197 |   70.08  196  MAC
 196  Queens University       =  69.71    8   8   73.24( 120)    0   3  |    0   5  |   69.49  200 |   70.02  193 |   70.12  192 |   71.76  164  ATLANTIC SUN
 197  Mercer                  =  69.66    5   7   76.20(  47)    0   1  |    0   1  |   69.63  199 |   69.65  199 |   69.87  194 |   71.41  170  SOCON
 198  Bethune-Cookman         =  69.64    1  10   84.19(   7)    0   2  |    0   5  |   69.71  197 |   69.69  198 |   69.26  203 |   65.71  266  SWAC
 199  Loyola Marymount        =  69.64    5   8   68.95( 282)    0   0  |    0   0  |   69.68  198 |   69.57  201 |   69.60  199 |   68.95  219  WCC
 200  Fresno State            =  69.63    7   5   66.76( 333)    0   0  |    0   0  |   69.46  201 |   69.90  197 |   69.85  195 |   72.10  156  PAC-12


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 201  Northern Illinois       =  69.57    8   5   72.26( 163)    0   1  |    0   2  |   69.80  195 |   69.62  200 |   68.49  215 |   69.40  209  HORIZON
 202  American University     =  69.33    6   6   72.38( 158)    0   0  |    0   1  |   69.41  202 |   69.26  203 |   69.11  206 |   69.22  213  PATRIOT
 203  Houston Christian       =  69.25    7   3   63.73( 364)    0   0  |    0   0  |   69.26  203 |   69.27  202 |   69.18  205 |   67.94  226  SOUTHLAND
 204  Buffalo                 =  69.18    3   7   72.93( 138)    0   0  |    0   1  |   69.10  204 |   69.14  204 |   69.54  200 |   67.93  227  MAC
 205  Merrimack               =  69.15    5   8   70.10( 239)    0   2  |    0   2  |   69.06  205 |   69.03  206 |   69.77  196 |   67.78  232  METRO
 206  Denver                  =  68.87    4   9   73.36( 117)    0   1  |    0   1  |   68.93  207 |   68.82  208 |   68.71  211 |   66.98  248  WCC
 207  Florida Gulf Coast      =  68.85    4   8   70.76( 215)    0   0  |    0   0  |   68.96  206 |   68.71  209 |   68.65  213 |   65.88  262  ATLANTIC SUN
 208  Eastern Washington      =  68.69    2   8   78.61(  28)    0   0  |    0   0  |   68.45  211 |   68.93  207 |   69.26  202 |   69.84  202  BIG SKY
 209  Elon                    =  68.68    5   6   72.97( 134)    0   0  |    0   1  |   68.81  208 |   68.68  211 |   68.11  223 |   69.27  211  CAA
 210  UT Arlington            =  68.61    4   6   72.42( 156)    0   0  |    0   1  |   68.49  209 |   69.07  205 |   68.27  220 |   70.47  185  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 211  Green Bay               =  68.57    4   8   72.65( 147)    0   0  |    0   1  |   68.49  210 |   68.69  210 |   68.68  212 |   67.48  236  HORIZON
 212  Jacksonville State      =  68.38    6   6   70.54( 228)    0   1  |    0   1  |   68.26  212 |   68.34  213 |   68.96  208 |   70.85  181  CUSA
 213  Portland                =  68.22    4   8   72.51( 151)    0   0  |    0   0  |   68.17  216 |   68.23  214 |   68.44  216 |   68.78  220  WCC
 214  Tulane                  =  68.21    6   6   65.93( 347)    0   0  |    0   0  |   68.20  214 |   68.14  217 |   68.42  217 |   67.26  244  AMERICAN
 215  Northwestern State      =  68.20    4   7   75.11(  76)    0   0  |    0   2  |   68.11  217 |   68.12  219 |   68.73  210 |   67.49  235  SOUTHLAND
 216  Samford                 =  68.19    4   5   71.04( 204)    0   0  |    0   0  |   68.17  215 |   68.17  216 |   68.26  221 |   69.07  216  SOCON
 217  UC San Diego            =  68.17    3   6   72.28( 162)    0   1  |    0   1  |   67.97  220 |   68.12  220 |   69.08  207 |   70.48  183  BIG WEST
 218  Northern Arizona        =  68.13    2   8   82.20(  11)    0   3  |    0   4  |   68.22  213 |   68.19  215 |   67.63  234 |   65.10  281  BIG SKY
 219  Howard                  =  68.11    7   7   68.23( 303)    0   0  |    0   0  |   68.00  219 |   68.43  212 |   68.03  225 |   69.58  208  MEAC
 220  Cal Poly                =  68.10    2   7   78.41(  29)    0   1  |    0   1  |   68.09  218 |   68.13  218 |   68.10  224 |   67.84  230  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 221  North Dakota State      =  67.97    3  11   74.34(  93)    0   0  |    0   1  |   67.75  223 |   67.82  222 |   69.18  204 |   67.72  233  SUMMIT
 222  Georgia State           =  67.89    4   9   69.42( 263)    0   0  |    0   1  |   67.94  221 |   67.98  221 |   67.48  238 |   62.97  309  SUN BELT
 223  Northeastern            =  67.84    5   8   73.66( 110)    0   1  |    0   1  |   67.89  222 |   67.82  223 |   67.67  232 |   67.38  241  CAA
 224  Youngstown State        =  67.75    5   6   74.68(  87)    0   1  |    0   3  |   67.67  225 |   67.81  225 |   67.97  227 |   71.05  177  HORIZON
 225  Utah Tech               =  67.68    4   7   75.94(  57)    0   1  |    0   1  |   67.56  228 |   67.63  227 |   68.29  219 |   69.92  199  BIG SKY
 226  Oral Roberts            =  67.64    4   6   75.77(  59)    0   0  |    0   2  |   67.70  224 |   67.72  226 |   67.22  241 |   67.80  231  SUMMIT
 227  Long Beach State        =  67.63    4   7   75.55(  65)    0   1  |    0   1  |   67.61  226 |   67.60  228 |   67.77  230 |   69.39  210  BIG WEST
 228  Montana                 =  67.57    3   7   76.13(  49)    0   1  |    0   1  |   67.41  231 |   67.82  224 |   67.83  229 |   69.12  215  BIG SKY
 229  Vermont                 =  67.57    4  10   70.08( 243)    0   1  |    0   1  |   67.60  227 |   67.09  238 |   68.35  218 |   64.93  283  AM. EAST
 230  Austin Peay             =  67.48    2   8   73.18( 124)    0   0  |    0   0  |   67.45  230 |   67.48  229 |   67.62  235 |   66.85  252  UAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 231  Harvard                 =  67.34    1   9   71.43( 191)    0   1  |    0   1  |   67.25  233 |   67.24  232 |   67.89  228 |   65.14  279  IVY
 232  Cal State Bakersfield   =  67.34    5   4   69.61( 252)    0   0  |    0   0  |   67.46  229 |   67.47  230 |   66.58  252 |   65.74  265  BIG WEST
 233  Northern Colorado       =  67.32    3   7   73.88( 103)    0   1  |    0   1  |   67.01  237 |   67.18  235 |   68.89  209 |   70.26  191  BIG SKY
 234  La Salle                =  67.28    6   5   69.22( 271)    0   1  |    0   1  |   67.20  234 |   67.23  233 |   67.71  231 |   70.37  188  A10
 235  Evansville              =  67.27    5   5   69.46( 259)    0   0  |    0   0  |   67.36  232 |   67.26  231 |   66.91  244 |   67.13  246  MVC
 236  Drexel                  =  67.13    6   6   69.07( 279)    0   1  |    0   2  |   67.11  235 |   67.14  236 |   67.15  242 |   69.74  206  CAA
 237  Western Carolina        =  67.06    2   7   78.11(  31)    0   1  |    0   1  |   67.03  236 |   67.22  234 |   66.83  245 |   66.79  253  SOCON
 238  Bradley                 =  67.01    2   9   70.15( 236)    0   0  |    0   0  |   66.81  242 |   66.81  243 |   68.25  222 |   66.96  249  MVC
 239  Abilene Christian       =  66.99    4   6   71.20( 199)    0   0  |    0   0  |   66.90  239 |   66.89  241 |   67.54  237 |   67.59  234  UAC
 240  Presbyterian            =  66.93    4   7   73.01( 131)    0   0  |    0   1  |   66.84  241 |   66.75  245 |   67.64  233 |   67.39  240  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 241  Coastal Carolina        =  66.93    6   6   70.63( 223)    0   1  |    0   2  |   66.59  246 |   67.12  237 |   68.02  226 |   69.04  218  SUN BELT
 242  Dartmouth               =  66.86    4   6   67.33( 322)    0   0  |    0   0  |   66.76  243 |   66.81  244 |   67.37  239 |   64.91  284  IVY
 243  Chattanooga             =  66.80    5   5   66.08( 344)    0   0  |    0   1  |   66.97  238 |   66.98  239 |   65.75  263 |   65.52  273  SOCON
 244  Iona                    =  66.79    6   8   68.01( 307)    0   1  |    0   2  |   66.70  244 |   66.68  246 |   67.35  240 |   66.69  256  METRO
 245  Radford                 =  66.78    3   8   75.23(  71)    0   0  |    0   1  |   66.87  240 |   66.91  240 |   66.20  258 |   66.69  255  BIG SOUTH
 246  Bellarmine              =  66.65    6   7   72.95( 135)    0   2  |    0   2  |   66.61  245 |   66.64  248 |   66.82  247 |   68.68  221  ATLANTIC SUN
 247  Troy                    =  66.65    4   8   69.58( 255)    0   0  |    0   1  |   66.58  247 |   66.59  249 |   67.02  243 |   68.06  224  SUN BELT
 248  Tarleton State          =  66.62    5   5   70.67( 218)    0   0  |    0   2  |   66.47  249 |   66.87  242 |   66.76  249 |   69.76  204  UAC
 249  Charleston Southern     =  66.57    4   7   69.32( 264)    0   0  |    0   0  |   66.52  248 |   66.54  250 |   66.83  246 |   66.43  260  BIG SOUTH
 250  California Baptist      =  66.54    5   7   70.82( 213)    0   0  |    0   1  |   66.02  255 |   66.67  247 |   68.53  214 |   70.97  179  BIG WEST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 251  Oakland                 =  66.52    1  12   83.65(   8)    0   2  |    0   5  |   66.26  252 |   66.51  251 |   67.62  236 |   67.43  238  HORIZON
 252  Monmouth                =  66.30    2  12   74.72(  85)    0   1  |    0   2  |   66.26  253 |   66.31  253 |   66.48  254 |   65.62  269  CAA
 253  UC Riverside            =  66.28    2   7   72.49( 153)    0   0  |    0   0  |   66.28  251 |   66.35  252 |   66.13  260 |   65.43  275  BIG WEST
 254  Sacramento State        =  66.28    1   7   74.95(  79)    0   0  |    0   0  |   66.33  250 |   65.87  259 |   66.81  248 |   64.85  288  BIG WEST
 255  Longwood                =  66.12    6   6   67.54( 315)    0   0  |    0   0  |   66.11  254 |   66.11  254 |   66.23  257 |   67.11  247  BIG SOUTH
 256  South Dakota            =  66.06    5   8   67.83( 309)    0   1  |    0   1  |   65.97  256 |   66.03  255 |   66.50  253 |   65.55  272  SUMMIT
 257  Wofford                 =  65.95    4   7   71.49( 188)    0   0  |    0   1  |   65.80  259 |   65.95  257 |   66.62  250 |   67.42  239  SOCON
 258  Indiana State           =  65.92    3   8   70.04( 244)    0   0  |    0   1  |   65.85  258 |   65.84  261 |   66.39  255 |   65.57  270  MVC
 259  Milwaukee               =  65.71    1  12   80.02(  18)    0   2  |    0   4  |   65.75  260 |   65.84  260 |   65.32  269 |   63.29  302  HORIZON
 260  UMass Lowell            =  65.71    6   7   69.59( 253)    0   0  |    0   1  |   65.86  257 |   65.99  256 |   64.54  280 |   65.76  264  AM. EAST


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 261  North Dakota            =  65.59    6   7   70.60( 225)    0   0  |    0   1  |   65.51  261 |   65.64  263 |   65.83  261 |   67.87  229  SUMMIT
 262  South Alabama           =  65.44    6   7   69.19( 273)    0   0  |    0   0  |   65.38  262 |   65.78  262 |   65.04  272 |   69.19  214  SUN BELT
 263  Fairfield               =  65.41    7   4   65.23( 356)    0   0  |    0   0  |   65.18  265 |   65.48  265 |   66.26  256 |   69.04  217  METRO
 264  Lipscomb                =  65.39    3  11   73.12( 127)    0   0  |    0   4  |   65.37  263 |   65.38  266 |   65.47  267 |   64.79  289  ATLANTIC SUN
 265  Northern Kentucky       =  65.32    6   6   69.12( 277)    0   0  |    0   2  |   64.76  276 |   65.92  258 |   66.61  251 |   70.04  198  HORIZON
 266  Omaha                   =  65.28    3   9   73.96( 101)    0   3  |    0   3  |   65.07  266 |   65.53  264 |   65.70  264 |   65.56  271  SUMMIT
 267  Grambling               =  65.17    5   6   73.01( 129)    0   2  |    0   3  |   65.20  264 |   65.15  268 |   65.10  271 |   67.37  242  SWAC
 268  Winthrop                =  65.08    1  11   72.60( 149)    0   2  |    0   2  |   64.86  272 |   65.01  273 |   66.16  259 |   63.88  299  BIG SOUTH
 269  SIU Edwardsville        =  65.03    3   8   70.16( 235)    0   1  |    0   1  |   65.00  269 |   64.85  275 |   65.51  266 |   64.12  296  OVC
 270  East Carolina           =  65.00    4   8   66.57( 338)    0   0  |    0   0  |   65.04  267 |   65.03  270 |   64.81  277 |   64.20  294  AMERICAN


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 271  Southern Miss           =  65.00    4   8   71.15( 200)    0   1  |    0   1  |   64.96  270 |   65.12  269 |   64.92  273 |   67.18  245  SUN BELT
 272  Missouri State          =  65.00    2   7   71.47( 189)    0   1  |    0   1  |   64.76  277 |   65.28  267 |   65.51  265 |   66.67  257  CUSA
 273  IU Indianapolis         =  64.98    5   6   69.23( 268)    0   0  |    0   0  |   65.00  268 |   65.02  272 |   64.83  276 |   65.35  277  HORIZON
 274  Marist                  =  64.87    3   7   67.14( 327)    0   0  |    0   1  |   64.73  278 |   64.70  279 |   65.77  262 |   65.34  278  METRO
 275  Long Island University  =  64.87    2  11   76.01(  54)    0   0  |    0   1  |   64.79  274 |   64.74  278 |   65.45  268 |   65.87  263  NEC
 276  Central Michigan        =  64.86    3   7   73.72( 104)    0   0  |    0   1  |   64.88  271 |   65.02  271 |   64.48  282 |   66.70  254  MAC
 277  Little Rock             =  64.79    3   8   72.04( 166)    0   0  |    0   0  |   64.78  275 |   64.79  277 |   64.85  275 |   63.46  301  UAC
 278  North Florida           =  64.72    6   6   71.89( 174)    0   2  |    0   3  |   64.80  273 |   64.29  282 |   65.19  270 |   66.86  251  ATLANTIC SUN
 279  Georgia Southern        =  64.70    4  10   69.50( 258)    0   0  |    0   0  |   64.61  279 |   64.79  276 |   64.90  274 |   65.36  276  SUN BELT
 280  Idaho State             =  64.63    2   9   75.69(  60)    0   1  |    0   1  |   64.53  281 |   64.90  274 |   64.57  279 |   65.48  274  BIG SKY


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 281  North Carolina A&T      =  64.46    4   5   65.70( 351)    0   0  |    0   0  |   64.55  280 |   64.30  281 |   64.36  286 |   64.60  291  CAA
 282  UNC Greensboro          =  64.26    2   9   73.64( 111)    0   0  |    0   1  |   64.25  283 |   64.27  283 |   64.29  289 |   61.87  325  SOCON
 283  Kansas City             =  64.26    7   7   66.06( 345)    0   0  |    0   1  |   64.40  282 |   64.34  280 |   63.46  299 |   62.72  314  SUMMIT
 284  Louisiana               =  64.23    2   8   71.38( 193)    0   0  |    0   1  |   64.23  284 |   64.17  285 |   64.34  287 |   61.85  326  SUN BELT
 285  SE Louisiana            =  64.17    6   8   75.97(  56)    0   1  |    0   3  |   64.05  285 |   64.18  284 |   64.64  278 |   69.83  203  SOUTHLAND
 286  Lindenwood              =  63.99    2   9   72.48( 154)    0   1  |    0   2  |   64.03  286 |   63.63  291 |   64.46  283 |   63.18  305  OVC
 287  Jacksonville            =  63.94    1  10   81.39(  15)    0   2  |    0   3  |   63.93  287 |   63.99  286 |   63.91  293 |   62.01  324  ATLANTIC SUN
 288  Air Force               =  63.92    7   5   64.60( 360)    0   0  |    0   0  |   63.91  288 |   63.77  289 |   64.25  290 |   64.86  286  MOUNTAIN WEST
 289  Southeast Missouri Stat =  63.79    3   8   73.20( 121)    0   0  |    0   1  |   63.72  289 |   63.65  290 |   64.37  285 |   65.67  267  OVC
 290  Robert Morris           =  63.52    2  10   72.42( 157)    0   0  |    0   1  |   63.19  293 |   63.82  288 |   64.39  284 |   65.63  268  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 291  Lehigh                  =  63.42    4   6   67.42( 319)    0   0  |    0   1  |   63.65  290 |   62.83  300 |   63.50  296 |   64.44  292  PATRIOT
 292  UNC Asheville           =  63.41    3  10   71.11( 203)    0   0  |    0   0  |   63.16  296 |   63.91  287 |   63.56  295 |   64.22  293  BIG SOUTH
 293  East Texas A&M          =  63.32    3   9   75.65(  63)    0   0  |    0   0  |   63.46  291 |   63.19  292 |   62.93  308 |   66.54  259  SOUTHLAND
 294  Weber State             =  63.25    3   9   75.50(  66)    0   2  |    0   2  |   63.07  299 |   63.10  294 |   64.31  288 |   67.95  225  BIG SKY
 295  LSU New Orleans         =  63.24    1  10   72.01( 167)    0   3  |    0   3  |   63.09  298 |   63.07  295 |   64.21  291 |   63.10  307  SOUTHLAND
 296  Ball State              =  63.23    2   8   72.37( 159)    0   0  |    0   0  |   63.22  292 |   63.19  293 |   63.33  302 |   63.13  306  MAC
 297  Morehead State          =  63.18    4   8   70.99( 207)    0   0  |    0   2  |   63.18  294 |   62.48  307 |   64.51  281 |   64.86  287  OVC
 298  Lafayette               =  63.04    3   9   70.85( 212)    0   0  |    0   1  |   63.12  297 |   63.05  296 |   62.67  312 |   61.49  332  PATRIOT
 299  Brown                   =  63.01    3   8   65.98( 346)    0   0  |    0   0  |   62.95  300 |   62.91  298 |   63.49  297 |   61.76  328  IVY
 300  Purdue Fort Wayne       =  62.96    4   6   67.23( 325)    0   0  |    0   0  |   62.86  301 |   63.00  297 |   63.29  304 |   66.01  261  HORIZON


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 301  Eastern Kentucky        =  62.95    2   8   71.50( 187)    0   0  |    0   1  |   63.17  295 |   62.54  305 |   62.76  310 |   63.29  303  UAC
 302  UMBC                    =  62.87    4   8   71.11( 202)    0   0  |    0   2  |   62.67  302 |   62.62  303 |   64.18  292 |   66.64  258  AM. EAST
 303  Southern Utah           =  62.77    0  10   76.22(  46)    0   1  |    0   1  |   62.66  303 |   62.69  302 |   63.41  300 |   61.36  336  BIG SKY
 304  Mercyhurst              =  62.70    5   8   74.72(  84)    0   1  |    0   3  |   62.61  304 |   62.56  304 |   63.39  301 |   66.96  250  NEC
 305  Incarnate Word          =  62.68    1  12   77.19(  38)    0   2  |    0   3  |   62.54  305 |   62.50  306 |   63.60  294 |   62.03  321  SOUTHLAND
 306  Le Moyne                =  62.58    3  10   71.90( 173)    0   1  |    0   2  |   62.47  306 |   62.44  309 |   63.29  303 |   62.23  319  NEC
 307  Fairleigh Dickinson     =  62.39    6   5   72.66( 146)    0   2  |    0   2  |   62.16  309 |   62.76  301 |   62.67  311 |   67.44  237  NEC
 308  Bryant                  =  62.37    4   8   71.47( 190)    0   0  |    0   1  |   62.43  307 |   62.45  308 |   61.97  318 |   62.82  311  AM. EAST
 309  Wagner                  =  62.32    1   9   84.48(   6)    0   3  |    0   4  |   62.31  308 |   62.23  310 |   62.50  314 |   62.94  310  NEC
 310  Quinnipiac              =  62.30    3   9   70.23( 234)    0   2  |    0   2  |   62.09  311 |   62.85  299 |   62.18  316 |   64.61  290  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 311  Nicholls                =  62.15    2  10   71.83( 177)    0   1  |    0   1  |   62.07  312 |   62.08  312 |   62.63  313 |   63.97  298  SOUTHLAND
 312  Stetson                 =  62.12    1  10   82.51(  10)    0   2  |    0   4  |   62.11  310 |   62.11  311 |   62.19  315 |   62.30  318  ATLANTIC SUN
 313  Bucknell                =  62.11    4   9   73.28( 119)    0   1  |    0   1  |   62.00  313 |   61.96  313 |   62.90  309 |   64.91  285  PATRIOT
 314  Saint Peter's           =  62.11    2   9   69.10( 278)    0   0  |    0   0  |   61.93  314 |   61.91  314 |   63.28  305 |   62.33  317  METRO
 315  Manhattan               =  61.99    6   7   65.08( 358)    0   1  |    0   2  |   61.87  315 |   61.75  315 |   62.94  307 |   63.29  304  METRO
 316  Navy                    =  61.72    5   7   65.34( 354)    0   0  |    0   0  |   61.31  318 |   61.72  316 |   63.48  298 |   67.30  243  PATRIOT
 317  Hampton                 =  61.49    2   9   70.08( 242)    0   0  |    0   0  |   61.39  316 |   61.46  319 |   61.98  317 |   62.01  323  CAA
 318  Stonehill               =  61.43    3   7   73.69( 108)    0   1  |    0   1  |   61.28  319 |   61.52  318 |   61.93  319 |   63.05  308  NEC
 319  Alabama A&M             =  61.38    3   6   71.29( 197)    0   0  |    0   0  |   61.38  317 |   61.40  320 |   61.35  326 |   62.77  312  SWAC
 320  Sacred Heart            =  61.27    3   9   67.41( 320)    0   0  |    0   0  |   61.20  322 |   61.24  322 |   61.61  322 |   61.51  331  METRO


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 321  Prairie View A&M        =  61.23    0   9   85.12(   3)    0   2  |    0   4  |   61.20  321 |   61.62  317 |   60.62  327 |   61.43  334  SWAC
 322  Southern Indiana        =  61.22    2   9   70.74( 216)    0   2  |    0   2  |   61.19  323 |   61.18  324 |   61.40  325 |   59.47  343  OVC
 323  North Alabama           =  61.13    3   7   72.87( 140)    0   1  |    0   1  |   61.25  320 |   61.23  323 |   60.43  329 |   62.03  322  UAC
 324  Central Connecticut     =  61.12    4   7   70.03( 245)    0   0  |    0   1  |   60.89  327 |   61.39  321 |   61.61  323 |   64.94  282  NEC
 325  Southern                =  61.12    0  11   86.72(   1)    0   3  |    0   5  |   61.00  325 |   61.17  325 |   61.55  324 |   62.63  315  SWAC
 326  West Georgia            =  61.00    3   8   71.99( 168)    0   1  |    0   1  |   60.83  328 |   60.94  327 |   61.86  320 |   62.76  313  UAC
 327  VMI                     =  60.88    4   6   66.83( 330)    0   0  |    0   0  |   61.04  324 |   60.93  328 |   60.10  333 |   58.74  348  SOCON
 328  Detroit Mercy           =  60.87    1   9   75.99(  55)    0   2  |    0   3  |   60.25  333 |   61.16  326 |   62.97  306 |   65.11  280  HORIZON
 329  New Hampshire           =  60.74    5   8   67.28( 324)    0   0  |    0   1  |   60.92  326 |   60.65  330 |   60.14  331 |   61.47  333  AM. EAST
 330  South Carolina Upstate  =  60.68    3  10   68.82( 288)    0   1  |    0   1  |   60.48  331 |   60.61  332 |   61.70  321 |   60.93  339  BIG SOUTH


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 331  Binghamton              =  60.60    6   5   65.29( 355)    0   0  |    0   0  |   60.64  330 |   60.65  329 |   60.31  330 |   62.42  316  AM. EAST
 332  UTSA                    =  60.29    4   7   67.66( 314)    0   0  |    0   0  |   60.77  329 |   59.38  337 |   59.93  334 |   62.14  320  AMERICAN
 333  Chicago State           =  60.26    4  10   75.13(  73)    0   1  |    0   3  |   60.36  332 |   59.91  334 |   60.45  328 |   64.08  297  NEC
 334  Army                    =  59.96    4   8   66.33( 341)    0   1  |    0   1  |   60.00  334 |   59.78  335 |   60.10  332 |   61.06  338  PATRIOT
 335  Cleveland State         =  59.73    3   7   74.21(  96)    0   0  |    0   1  |   59.45  337 |   60.38  333 |   59.70  335 |   64.18  295  HORIZON
 336  The Citadel             =  59.60    3   8   73.01( 130)    0   0  |    0   0  |   59.38  338 |   60.63  331 |   58.63  346 |   61.56  330  SOCON
 337  West Florida            =  59.57    1  11   67.53( 316)    0   0  |    0   0  |   59.65  335 |   59.59  336 |   59.24  340 |   56.52  358  ATLANTIC SUN
 338  UL Monroe               =  59.34    1  11   78.87(  25)    0   2  |    0   4  |   59.49  336 |   59.08  339 |   59.21  341 |   57.23  354  SUN BELT
 339  Niagara                 =  59.02    5   7   64.56( 361)    0   2  |    0   2  |   58.90  341 |   58.95  342 |   59.66  337 |   61.42  335  METRO
 340  South Carolina State    =  59.01    3  10   70.67( 219)    0   1  |    0   1  |   59.00  340 |   59.10  338 |   58.86  342 |   58.82  347  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 341  Maine                   =  58.98    4  10   68.32( 300)    0   0  |    0   0  |   59.05  339 |   59.05  340 |   58.59  348 |   60.81  340  AM. EAST
 342  Norfolk State           =  58.85    1  11   74.37(  91)    0   0  |    0   1  |   58.61  342 |   58.96  341 |   59.69  336 |   59.42  344  MEAC
 343  Texas Southern          =  58.56    0  11   81.22(  16)    0   1  |    0   4  |   58.49  343 |   58.69  343 |   58.63  347 |   58.10  351  SWAC
 344  Delaware State          =  58.41    3   8   65.73( 350)    0   1  |    0   1  |   58.46  345 |   58.46  344 |   58.12  352 |   57.10  355  MEAC
 345  Jackson State           =  58.41    2  10   84.61(   5)    0   2  |    0   5  |   58.48  344 |   58.39  345 |   58.18  350 |   61.79  327  SWAC
 346  New Haven               =  58.37    3   8   69.66( 248)    0   0  |    0   1  |   58.44  346 |   58.34  346 |   58.14  351 |   61.16  337  NEC
 347  UAlbany                 =  58.25    3  11   67.39( 321)    0   0  |    0   1  |   58.16  347 |   58.24  349 |   58.64  345 |   59.24  345  AM. EAST
 348  Loyola Maryland         =  58.24    2   9   69.14( 276)    0   1  |    0   1  |   58.00  351 |   58.25  348 |   59.27  339 |   59.65  342  PATRIOT
 349  Holy Cross              =  58.18    1  11   70.85( 211)    0   0  |    0   2  |   57.90  352 |   58.11  352 |   59.51  338 |   57.28  353  PATRIOT
 350  Eastern Illinois        =  58.14    1  11   77.22(  37)    0   3  |    0   4  |   58.04  350 |   58.05  353 |   58.78  343 |   59.03  346  OVC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 351  Alabama State           =  58.11    2   8   80.03(  17)    0   0  |    0   3  |   58.10  349 |   58.19  350 |   58.02  353 |   63.47  300  SWAC
 352  Western Illinois        =  58.05    1  11   71.61( 185)    0   1  |    0   3  |   58.10  348 |   58.13  351 |   57.68  354 |   53.68  364  OVC
 353  Mount St. Mary's        =  57.87    3   9   67.76( 311)    0   1  |    0   2  |   57.53  354 |   58.25  347 |   58.66  344 |   61.73  329  METRO
 354  North Carolina Central  =  57.86    0  11   76.70(  39)    0   1  |    0   1  |   57.89  353 |   57.94  354 |   57.58  355 |   54.77  361  MEAC
 355  NJIT                    =  57.36    3  11   70.27( 232)    0   0  |    0   0  |   57.17  356 |   57.26  356 |   58.38  349 |   60.31  341  AM. EAST
 356  Coppin State            =  57.21    1  12   78.79(  27)    0   1  |    0   1  |   57.27  355 |   57.31  355 |   56.79  357 |   54.74  362  MEAC
 357  Gardner-Webb            =  57.07    1  10   75.79(  58)    0   2  |    0   2  |   57.07  357 |   57.08  357 |   57.07  356 |   54.03  363  BIG SOUTH
 358  Mississippi Valley Stat =  56.71    0  11   85.30(   2)    0   2  |    0   3  |   56.85  358 |   56.93  358 |   55.76  358 |   50.47  365  SWAC
 359  Rider                   =  54.76    2  10   71.02( 205)    0   2  |    0   3  |   54.59  359 |   54.65  360 |   55.69  359 |   57.43  352  METRO
 360  Maryland Eastern Shore  =  54.35    0  14   75.67(  62)    0   0  |    0   0  |   54.29  360 |   54.70  359 |   53.95  362 |   55.01  360  MEAC


2026-27 College Basketball (Sagarin-method replica)    Div I games only    through games of 2026 December 21
                                RATING    W   L  SCHEDL(RANK) VS top 25 | VS top 50 |  PREDICTOR   | GOLDEN_MEAN  |   RECENT     |  ELO_CHESS  
                HOME ADVANTAGE=[  3.81]                                               [  3.75]       [  3.82]       [  4.03]       [  3.24]
 361  Morgan State            =  53.91    2   9   65.80( 349)    0   0  |    0   0  |   53.83  361 |   53.95  361 |   54.17  361 |   56.83  357  MEAC
 362  Canisius                =  53.33    3   9   66.78( 332)    0   0  |    0   1  |   53.10  362 |   53.35  362 |   54.23  360 |   58.13  350  METRO
 363  Florida A&M             =  51.41    0  12   75.12(  75)    0   1  |    0   2  |   51.17  363 |   51.08  363 |   53.03  363 |   57.08  356  SWAC
 364  Alcorn State            =  49.35    0  13   82.13(  12)    0   3  |    0   5  |   49.10  364 |   49.67  364 |   49.78  364 |   55.45  359  SWAC
 365  Arkansas-Pine Bluff     =  47.20    0  12   84.99(   4)    0   1  |    0   7  |   46.49  365 |   47.77  365 |   49.16  365 |   58.74  349  SWAC

________________________________________________________________________________________________________________________________________

CONFERENCE AVERAGES 2026-27 (simple average of the members' RATING)

      conference                average  teams   best team
   1  SEC                         87.05     16   Vanderbilt
   2  BIG 12                      86.54     16   Houston
   3  BIG TEN                     85.90     18   Illinois
   4  BIG EAST                    84.53     11   St. John's
   5  ACC                         83.84     18   Duke
   6  PAC-12                      81.47      9   Utah State
   7  A10                         76.17     14   Saint Louis
   8  MOUNTAIN WEST               75.27     10   Grand Canyon
   9  WCC                         74.53     10   Saint Mary's
  10  AMERICAN                    72.99     13   Wichita State
  11  MVC                         72.51     11   Murray State
  12  CUSA                        71.75     10   Sam Houston
  13  MAC                         70.55     12   Akron
  14  BIG WEST                    70.16     12   UC Santa Barbara
  15  CAA                         69.46     13   UNC Wilmington
  16  IVY                         69.25      8   Pennsylvania
  17  SUN BELT                    68.45     14   Arkansas State
  18  BIG SKY                     68.16     11   Montana State
  19  SOUTHLAND                   68.14     12   McNeese
  20  SUMMIT                      67.72      8   St. Thomas
  21  SOCON                       67.41     11   Tennessee Tech
  22  HORIZON                     66.06     12   Wright State
  23  BIG SOUTH                   65.93      9   High Point
  24  UAC                         65.86      9   Central Arkansas
  25  ATLANTIC SUN                65.12      8   Queens University
  26  OVC                         64.05      9   Tennessee State
  27  PATRIOT                     63.72     10   Boston University
  28  METRO                       62.41     13   Siena
  29  NEC                         61.78      9   Long Island University
  30  AM. EAST                    61.61      9   Vermont
  31  MEAC                        58.46      8   Howard
  32  SWAC                        58.19     12   Bethune-Cookman
```
