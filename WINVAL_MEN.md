# WINVAL-style Men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-11-26. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 November 26 Thursday, 1135 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 56+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +9.7 points
per 40 minutes; pace = 70.5 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Andrej Stojakovic         =  +5.32      217  |   +4.84    1 |   +0.48  948 |  +33.85   16 |  Illinois
   2  Isaac Asuma               =  +5.25      212  |   +3.53    4 |   +1.73  113 |  +30.70   40 |  Minnesota
   3  Toni Bryant               =  +5.07      175  |   +2.86   20 |   +2.22   25 |  +39.61    2 |  Missouri
   4  Thijs De Ridder           =  +4.99      212  |   +2.98   10 |   +2.01   48 |  +32.02   27 |  Virginia
   5  Motiejus Krivas           =  +4.90      240  |   +2.93   17 |   +1.98   53 |  +23.28  166 |  Arizona
   6  Quinn Ellis               =  +4.85      236  |   +2.48   41 |   +2.37   18 |  +27.57   83 |  St. John's (NY)
   7  Tyler Tanner              =  +4.71      226  |   +1.65  205 |   +3.06    4 |  +31.62   31 |  Vanderbilt
   8  Tomislav Ivisic           =  +4.65      167  |   +3.61    3 |   +1.03  406 |  +38.23    4 |  Illinois
   9  Simon Majok               =  +4.49      118  |   +1.37  324 |   +3.12    3 |  +34.23   14 |  Nevada
  10  Quentin Coleman           =  +4.47      184  |   +3.96    2 |   +0.51  910 |  +32.02   28 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Donovan Dent              =  +4.45      292  |   +1.57  232 |   +2.88    6 |  +25.16  124 |  LSU
  12  Pryce Sandfort            =  +4.31      211  |   +3.41    5 |   +0.90  502 |  +29.41   60 |  Nebraska
  13  Zavier Zens               =  +4.30      177  |   +2.59   32 |   +1.70  117 |  +34.45   13 |  Illinois
  14  Amari Allen               =  +4.29      205  |   +2.34   57 |   +1.95   60 |  +24.06  145 |  Alabama
  15  Jermaine O'Neal Jr.       =  +4.28      142  |   +2.43   48 |   +1.85   77 |  +36.08    8 |  SMU
  16  Sebastian Williams-Adams  =  +4.22      172  |   +2.55   36 |   +1.67  123 |  +34.58   12 |  Vanderbilt
  17  Alijah Arenas             =  +4.14      257  |   +2.52   37 |   +1.62  132 |  +23.30  165 |  Southern California
  18  Urban Klavzar             =  +4.14      182  |   +2.55   35 |   +1.59  142 |  +23.68  156 |  Florida
  19  Austin Goosby             =  +4.08      190  |   +1.40  315 |   +2.68    9 |  +33.72   18 |  Texas
  20  Jaylen Petty              =  +4.04      188  |   +2.22   70 |   +1.81   86 |  +29.66   54 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Cayden Boozer             =  +3.96      141  |   +2.00   96 |   +1.97   57 |  +30.05   46 |  Duke
  22  Sam Lewis                 =  +3.93      226  |   +2.15   77 |   +1.77  102 |  +27.05   94 |  Virginia
  23  Michael Ruzic             =  +3.91      199  |   +1.93  107 |   +1.97   54 |  +30.27   44 |  LSU
  24  Rodney Rice               =  +3.86      267  |   +1.73  174 |   +2.13   32 |  +22.94  179 |  Southern California
  25  Brady Koehler             =  +3.85      234  |   +3.40    6 |   +0.45  983 |  +21.03  236 |  Notre Dame
  26  Kael Combs                =  +3.81      107  |   +1.85  134 |   +1.96   58 |  +33.60   19 |  Iowa
  27  Dedan Thomas Jr.          =  +3.80      189  |   +2.64   28 |   +1.16  317 |  +22.97  178 |  Houston
  28  Gavin Walsh               =  +3.80      169  |   +2.45   44 |   +1.34  225 |  +18.10  341 |  UNCW
  29  Tyran Stokes              =  +3.79      156  |   +1.65  203 |   +2.13   31 |  +27.33   88 |  Kansas
  30  Luka Bogavac              =  +3.74      106  |   +2.70   25 |   +1.04  401 |  +33.42   20 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Ivan Kharchenkov          =  +3.73      282  |   +2.60   31 |   +1.13  337 |  +18.04  343 |  Arizona
  32  Thomas Haugh              =  +3.66      251  |   +3.05    8 |   +0.61  788 |  +16.06  423 |  Florida
  33  Jacob Cofie               =  +3.65      186  |   +1.31  354 |   +2.34   21 |  +26.14  105 |  Southern California
  34  Somto Cyril               =  +3.64      168  |   +0.70  808 |   +2.94    5 |  +32.84   23 |  Miami (FL)
  35  Evan Ipsaro               =  +3.64      144  |   +1.87  129 |   +1.78  101 |  +21.81  209 |  Miami (OH)
  36  Jaeden Mustaf             =  +3.64      192  |   +1.53  254 |   +2.11   37 |  +26.69   98 |  Indiana
  37  Eric Dailey Jr.           =  +3.62      194  |   +1.87  125 |   +1.75  106 |  +29.62   58 |  UCLA
  38  Asim Djulovic             =  +3.62      194  |   +2.88   19 |   +0.74  647 |  +20.46  253 |  Butler
  39  Joe Philon III            =  +3.62      149  |   +2.11   85 |   +1.51  163 |  +34.69   11 |  UCLA
  40  Jalen Shelley             =  +3.60      178  |   +2.71   24 |   +0.90  501 |  +24.81  129 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Abdi Bashir Jr.           =  +3.58      206  |   +2.28   65 |   +1.30  245 |  +28.21   74 |  LSU
  42  Antwone Woolfolk          =  +3.55      138  |   +1.37  326 |   +2.18   29 |  +21.46  223 |  Miami (OH)
  43  Jeremy Dent-Smith         =  +3.51      176  |   +2.97   12 |   +0.55  856 |  +24.08  144 |  Saint Mary's (CA)
  44  Tre Singleton             =  +3.50      175  |   +1.04  519 |   +2.46   16 |  +20.78  245 |  Iowa St.
  45  Peter Bandelj             =  +3.48      178  |   +0.83  677 |   +2.65   10 |  +21.09  233 |  Nevada
  46  Brandon Williams          =  +3.48      141  |   +2.00   97 |   +1.48  172 |  +36.75    7 |  UCLA
  47  Dallin Hall               =  +3.48      226  |   +3.16    7 |   +0.31 1154 |  +30.00   47 |  Utah St.
  48  Davi Remagen              =  +3.47      177  |   +2.11   84 |   +1.36  217 |  +11.96  674 |  UT Martin
  49  Chance Mallory            =  +3.45      223  |   +2.68   27 |   +0.77  624 |  +25.47  118 |  Virginia
  50  Hayden Tibbits            =  +3.44      237  |   +2.35   54 |   +1.09  364 |  +10.44  772 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Tounde Yessoufou          =  +3.43      170  |   +1.55  241 |   +1.88   67 |  +29.10   64 |  St. John's (NY)
  52  Ace Glass III             =  +3.41      169  |   +1.80  154 |   +1.61  137 |  +33.00   22 |  Vanderbilt
  53  Dylan Mingo               =  +3.40      168  |   +2.05   90 |   +1.35  223 |  +26.03  107 |  Baylor
  54  Wes Enis                  =  +3.39      211  |   +2.34   55 |   +1.04  391 |  +18.83  315 |  Creighton
  55  Ethan Brown               =  +3.37      196  |   +2.76   22 |   +0.62  783 |  +30.86   35 |  Illinois
  56  Baye Ndongo               =  +3.33      235  |   +1.87  128 |   +1.47  178 |  +20.76  246 |  Pittsburgh
  57  Jake Hall                 =  +3.32      182  |   +1.96  100 |   +1.36  218 |  +20.58  250 |  New Mexico
  58  Vincent Iwuchukwu         =  +3.31      172  |   +2.98   11 |   +0.33 1134 |  +23.18  173 |  Georgetown
  59  Damon Wilkinson           =  +3.31      135  |   +1.74  169 |   +1.56  150 |  +31.68   30 |  Nebraska
  60  Ben Henshall              =  +3.30      169  |   +1.58  228 |   +1.72  114 |  +26.17  104 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Chandler Bing             =  +3.29      178  |   +2.23   69 |   +1.06  385 |  +30.75   39 |  Vanderbilt
  62  Layden Blocker            =  +3.28      180  |   +0.54  973 |   +2.74    7 |  +21.70  213 |  DePaul
  63  Cruz Davis                =  +3.27      241  |   +0.15 1426 |   +3.12    2 |  +23.74  153 |  Texas Tech
  64  Isaiah Johnson            =  +3.25      185  |   +2.33   59 |   +0.93  482 |  +29.03   66 |  Texas
  65  Adonis Ratliff            =  +3.24      165  |   +1.76  165 |   +1.47  176 |  +30.37   43 |  Southern California
  66  David Iweze               =  +3.23       78  |   +1.25  393 |   +1.99   51 |  +38.63    3 |  Cincinnati
  67  Xavion Staton             =  +3.23      190  |   +2.49   40 |   +0.74  648 |  +26.55  100 |  Oregon St.
  68  Armelo Boone              =  +3.22      145  |   +0.74  765 |   +2.48   15 |  +15.97  430 |  Western Ky.
  69  Dra Gibbs-Lawhorn         =  +3.20      184  |   +1.02  530 |   +2.18   26 |  +26.27  102 |  Texas Tech
  70  Juke Harris               =  +3.20      178  |   +0.52  995 |   +2.69    8 |  +24.34  138 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Brayden Shorter           =  +3.20      178  |   +1.22  410 |   +1.98   52 |  +27.11   92 |  Murray St.
  72  Adam Clark                =  +3.19      215  |   +1.31  352 |   +1.87   70 |  +22.68  186 |  Ole Miss
  73  Coen Carr                 =  +3.18      141  |   +1.70  181 |   +1.48  173 |  +23.16  174 |  Michigan St.
  74  Braylon Mullins           =  +3.16      158  |   +2.22   71 |   +0.94  467 |  +18.90  309 |  UConn
  75  Darren Harris             =  +3.16      199  |   +2.82   21 |   +0.34 1116 |  +24.17  140 |  Indiana
  76  Kellen Pickett            =  +3.16      220  |   +2.20   74 |   +0.95  455 |  +14.93  477 |  Wright St.
  77  Braden Huff               =  +3.15      177  |   +2.08   88 |   +1.07  376 |  +19.82  278 |  Gonzaga
  78  Jacobe Coleman            =  +3.11      187  |   +1.03  522 |   +2.08   38 |   +2.69 1304 |  Sam Houston
  79  Mercy Miller              =  +3.11      159  |   +2.70   26 |   +0.42 1027 |  +22.82  182 |  Houston
  80  Robert Wright III         =  +3.11      123  |   +2.95   14 |   +0.16 1352 |  +29.72   52 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Chase McCarty             =  +3.10      137  |   +1.29  368 |   +1.81   89 |  +24.19  139 |  Houston
  82  Ryder Frost               =  +3.08       95  |   +1.29  367 |   +1.79   95 |  +33.77   17 |  George Washington
  83  Caleb Gaskins             =  +3.07      184  |   +1.26  385 |   +1.81   85 |  +31.92   29 |  Miami (FL)
  84  Collin Chandler           =  +3.07      240  |   +2.89   18 |   +0.17 1333 |  +18.25  335 |  BYU
  85  Caleb Holt                =  +3.06      254  |   +2.18   76 |   +0.88  517 |  +17.62  362 |  Arizona
  86  DJ Hall                   =  +3.06      178  |   +2.36   52 |   +0.70  699 |  +24.46  133 |  Texas St.
  87  Kingston Tosi             =  +3.05      183  |   +1.78  159 |   +1.27  262 |  +29.62   57 |  Utah St.
  88  Brent Bland               =  +3.05      126  |   +1.58  229 |   +1.47  179 |  +32.52   24 |  Miami (FL)
  89  Mason Bendinger           =  +3.04      104  |   +2.25   68 |   +0.80  596 |  +19.93  272 |  Western Mich.
  90  Hampton Sanders           =  +3.04      128  |   +1.56  234 |   +1.48  174 |  +24.40  137 |  Columbia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Jonathan Powell           =  +3.04      291  |   +1.37  323 |   +1.67  124 |  +17.84  353 |  Pittsburgh
  92  Cooper Koch               =  +3.03      140  |   +1.77  161 |   +1.26  270 |  +26.77   97 |  Iowa
  93  Caden Hinker              =  +3.01      105  |   +2.36   53 |   +0.65  749 |  +23.65  157 |  Lamar University
  94  Xaivian Lee               =  +3.01      141  |   +0.97  563 |   +2.04   44 |  +23.52  161 |  Gonzaga
  95  Michael Gray Jr.          =  +3.01      119  |   +0.73  781 |   +2.28   23 |  +21.18  228 |  Wichita St.
  96  J.P. Estrella             =  +3.00      199  |   +3.05    9 |   -0.05 1629 |   +9.71  819 |  Michigan
  97  Damarion Dennis           =  +2.99      149  |   +0.87  640 |   +2.11   35 |  +28.78   68 |  Texas Tech
  98  Jaylen Crocker-Johnson    =  +2.97      182  |   +2.62   30 |   +0.36 1095 |  +25.68  113 |  Minnesota
  99  David Punch               =  +2.97      186  |   +1.93  106 |   +1.04  403 |  +29.22   62 |  Texas
 100  Brian Carter Jr.          =  +2.97      168  |   +1.15  444 |   +1.81   87 |  +13.41  581 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Kimani Hamilton           =  +2.94      177  |   +1.81  149 |   +1.13  336 |  +17.51  365 |  Mississippi St.
 102  Jesse McCulloch           =  +2.94       88  |   +1.69  184 |   +1.25  276 |  +28.40   70 |  Michigan St.
 103  Chauncey Wiggins          =  +2.92       68  |   +1.83  143 |   +1.09  365 |  +31.59   32 |  Gonzaga
 104  Kyan Evans                =  +2.91      209  |   +1.19  419 |   +1.72  115 |  +23.01  177 |  Minnesota
 105  Jalil Bethea              =  +2.91      160  |   +1.38  321 |   +1.53  159 |  +22.72  185 |  Pittsburgh
 106  Caden Wilkins             =  +2.90      132  |   +2.01   93 |   +0.89  506 |  +14.34  517 |  St. Thomas (MN)
 107  Benjamin Bill             =  +2.90      216  |   +1.87  126 |   +1.03  407 |  +18.50  323 |  St. Bonaventure
 108  Uzziah Buntyn             =  +2.90       91  |   +1.86  131 |   +1.04  394 |  +13.26  591 |  NIU
 109  Victor Payne              =  +2.90       79  |   +2.01   95 |   +0.90  504 |  +18.96  304 |  Central Conn. St.
 110  Alex Condon               =  +2.89      224  |   +1.68  189 |   +1.21  290 |  +15.39  452 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Anthony Robinson II       =  +2.89      160  |   +1.09  480 |   +1.80   90 |  +27.42   85 |  Florida St.
 112  Tae Simmons               =  +2.89      152  |   +1.91  117 |   +0.98  440 |  +22.03  198 |  San Diego St.
 113  Mo Dioubate               =  +2.88      199  |   +0.90  608 |   +1.97   55 |  +24.45  134 |  LSU
 114  Cale Jacobsen             =  +2.86      180  |   +0.68  825 |   +2.18   30 |  +25.01  126 |  Nebraska
 115  Mason Falslev             =  +2.85      225  |   +2.55   34 |   +0.29 1171 |  +28.24   73 |  Utah St.
 116  Jacob Walker              =  +2.85      173  |   +2.64   29 |   +0.21 1272 |  +20.17  266 |  Oklahoma St.
 117  Brogan Madson             =  +2.84      102  |   +2.31   61 |   +0.53  872 |  +18.43  328 |  St. Thomas (MN)
 118  Paul Djobet               =  +2.84      182  |   +1.92  111 |   +0.91  494 |  +24.49  131 |  Texas St.
 119  Amari Evans               =  +2.82      149  |   +2.19   75 |   +0.64  764 |  +32.03   26 |  Texas
 120  Trey Kaufman-Renn         =  +2.81      180  |   +0.82  689 |   +1.99   50 |  +20.37  258 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Brandon Bass Jr.          =  +2.81      100  |   +2.05   89 |   +0.75  637 |  +34.93    9 |  Florida St.
 122  Trevin Jirak              =  +2.79      102  |   +2.51   39 |   +0.28 1188 |  +30.80   37 |  Iowa
 123  Patrick Ngongba           =  +2.77      189  |   +1.23  403 |   +1.54  157 |  +19.65  283 |  Duke
 124  Shelton Henderson         =  +2.77      226  |   +0.28 1248 |   +2.48   13 |  +25.66  114 |  Miami (FL)
 125  Taylen Kinney             =  +2.76      181  |   +1.70  179 |   +1.06  386 |  +21.50  222 |  Kansas
 126  Jeremiah Wilkinson        =  +2.76      156  |   +0.75  748 |   +2.01   47 |  +23.89  150 |  Arkansas
 127  ZZ Clark                  =  +2.76      133  |   +1.66  195 |   +1.09  362 |  +14.99  474 |  William & Mary
 128  Jason Rivera-Torres       =  +2.73      147  |   +1.12  460 |   +1.60  140 |  +19.08  301 |  High Point
 129  Vangelis Zougris          =  +2.73      192  |   +2.95   13 |   -0.23 1878 |  +21.84  207 |  Saint Mary's (CA)
 130  Jeremy Fears Jr.          =  +2.72      205  |   +1.47  281 |   +1.25  272 |  +18.19  337 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Josh Hubbard              =  +2.72      229  |   +1.59  227 |   +1.14  334 |  +13.82  551 |  Mississippi St.
 132  Taj DeGourville           =  +2.71      118  |   +0.69  816 |   +2.02   45 |  +30.83   36 |  Nebraska
 133  Jamichael Davis           =  +2.71      139  |   +2.37   51 |   +0.34 1121 |  +22.73  184 |  Rutgers
 134  Jackson McAndrew          =  +2.70      122  |   +2.13   79 |   +0.57  831 |  +25.76  111 |  Creighton
 135  Josh Clark                =  +2.68       94  |   +1.43  298 |   +1.25  271 |  +29.66   55 |  Marquette
 136  Carter Bjerke             =  +2.68      194  |   +2.32   60 |   +0.36 1094 |  +10.91  736 |  St. Thomas (MN)
 137  BJ Davis                  =  +2.68      196  |   +0.56  958 |   +2.12   34 |  +16.99  389 |  Creighton
 138  Lucas Morillo             =  +2.68       75  |   +1.54  247 |   +1.14  333 |  +44.98    1 |  Illinois
 139  John Mobley Jr.           =  +2.67      218  |   +1.58  231 |   +1.10  361 |  +14.47  511 |  Ohio St.
 140  Ben Hammond               =  +2.67      189  |   +1.50  266 |   +1.17  311 |  +21.45  224 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Nordin Kapic              =  +2.67      196  |   +1.31  355 |   +1.36  219 |   +3.74 1219 |  Campbell
 142  Trey Parker               =  +2.66      136  |   +0.60  915 |   +2.07   40 |  +17.18  376 |  Seton Hall
 143  Koree Cotton              =  +2.66      169  |   +0.96  568 |   +1.70  119 |  +21.15  229 |  DePaul
 144  Mason Williams            =  +2.66      160  |   +1.49  271 |   +1.17  314 |  +16.85  396 |  Seattle U
 145  Kennard Davis Jr.         =  +2.66      189  |   +1.69  188 |   +0.97  443 |  +27.33   87 |  Missouri
 146  Stefan Vaaks              =  +2.65      172  |   +1.40  311 |   +1.24  277 |  +30.08   45 |  Illinois
 147  Garrett Sundra            =  +2.65      157  |   +1.46  286 |   +1.19  300 |  +15.17  464 |  James Madison
 148  Blake Barkley             =  +2.64      129  |   +1.75  166 |   +0.88  514 |  +25.29  122 |  Grand Canyon
 149  Alvaro Folgueiras         =  +2.64      161  |   +1.42  306 |   +1.21  289 |  +16.04  425 |  Louisville
 150  Joseph Tugler             =  +2.63      143  |   +1.31  351 |   +1.32  235 |  +20.01  270 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Jordan Scott              =  +2.63      155  |   +1.23  402 |   +1.39  210 |  +17.99  349 |  Michigan St.
 152  Dante Allen               =  +2.62      202  |   +1.20  416 |   +1.42  200 |  +25.16  125 |  Miami (FL)
 153  Dorian Finister           =  +2.62      161  |   +0.80  705 |   +1.82   81 |  +14.10  532 |  Charlotte
 154  Andrija Grbovic           =  +2.61      105  |   +1.43  301 |   +1.19  302 |  +26.21  103 |  Oklahoma St.
 155  Quentin Jones             =  +2.61      222  |   +1.50  268 |   +1.11  347 |  +10.99  731 |  Saint Louis
 156  Johann Grünloh            =  +2.61      245  |   +0.98  554 |   +1.63  130 |  +21.98  200 |  Virginia
 157  Adrian Myers              =  +2.61      154  |   +0.79  718 |   +1.82   82 |  +14.78  488 |  James Madison
 158  Preston Edmead            =  +2.60      212  |   +2.26   66 |   +0.33 1136 |  +20.86  240 |  NC State
 159  Matas Vokietaitis         =  +2.59      173  |   +1.33  345 |   +1.26  268 |  +29.64   56 |  Texas
 160  Elijah Williams           =  +2.58      140  |   +1.69  183 |   +0.89  512 |  +26.13  106 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Lachlan Crate             =  +2.58      137  |   +1.14  452 |   +1.44  186 |  +26.60   99 |  Murray St.
 162  Matthew Willenborg        =  +2.58      114  |   +1.79  156 |   +0.79  607 |   +7.89  930 |  Cal St. Fullerton
 163  Mantas Juzenas            =  +2.57      245  |   +2.34   56 |   +0.23 1249 |  +19.09  300 |  Saint Mary's (CA)
 164  Jason Crowe Jr            =  +2.56      219  |   +1.66  198 |   +0.90  499 |  +27.25   89 |  Missouri
 165  Sonny Wilson              =  +2.56      250  |   +1.88  124 |   +0.69  704 |  +13.38  583 |  South Fla.
 166  Warren Keel               =  +2.56      117  |   +1.11  464 |   +1.44  187 |   +4.75 1138 |  Radford
 167  Jacolb Fredson-Cole       =  +2.55      203  |   +1.63  213 |   +0.92  491 |   +9.17  857 |  Georgia St.
 168  Daniel Culberson          =  +2.55       61  |   +1.35  337 |   +1.19  299 |  +23.72  154 |  CSUN
 169  Anthony Felesi            =  +2.54      184  |   +0.68  831 |   +1.86   74 |  +18.41  332 |  Oklahoma St.
 170  Berke Buyuktuncel         =  +2.54      177  |   +1.45  290 |   +1.09  363 |  +27.99   76 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Na'jai Hines              =  +2.53      127  |   +1.92  114 |   +0.61  787 |  +20.30  262 |  UConn
 172  Austin Herro              =  +2.53      117  |   +1.84  137 |   +0.69  702 |  +11.54  699 |  St. Thomas (MN)
 173  Myles Colvin              =  +2.53      144  |   +1.70  182 |   +0.83  561 |  +20.78  244 |  Cincinnati
 174  Karson Templin            =  +2.52      157  |   +1.54  248 |   +0.98  434 |  +29.08   65 |  Utah St.
 175  Colin Porter              =  +2.52       77  |   +1.50  263 |   +1.02  416 |  +27.38   86 |  Marquette
 176  Santiago Trouet           =  +2.51      148  |   +0.96  569 |   +1.55  152 |  +25.43  119 |  Ole Miss
 177  Malik Presley             =  +2.51       77  |   +1.54  244 |   +0.97  444 |  +33.26   21 |  George Mason
 178  Dez White                 =  +2.51      114  |   +1.55  243 |   +0.96  449 |  +13.33  588 |  Temple
 179  Martin Somerville         =  +2.50      123  |   +1.50  265 |   +1.00  424 |  +20.53  251 |  West Virginia
 180  Jamichael Stillwell       =  +2.50      135  |   +0.54  971 |   +1.96   59 |  +24.47  132 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Elias Rapieque            =  +2.49      114  |   -0.14 1771 |   +2.63   12 |  +13.92  542 |  Loyola Chicago
 182  Jackson Fields            =  +2.49      181  |   +1.64  211 |   +0.86  545 |  +17.81  354 |  Georgia Tech
 183  Chase Foster              =  +2.49      218  |   +1.89  121 |   +0.60  796 |  +18.62  319 |  Pittsburgh
 184  Isaac Williams            =  +2.47      167  |   +0.83  675 |   +1.64  126 |  +23.27  167 |  Baylor
 185  Ian Platteeuw             =  +2.47      167  |   +0.43 1069 |   +2.04   43 |  +20.44  254 |  Davidson
 186  Jalen Stokes              =  +2.47      178  |   +0.73  772 |   +1.73  112 |  +13.96  539 |  UC Davis
 187  Daniel Freitag            =  +2.46      212  |   +2.09   87 |   +0.37 1081 |  +22.29  190 |  Oregon St.
 188  Kobe McDowell-White       =  +2.46      201  |   +1.68  190 |   +0.78  615 |   +6.31 1020 |  Chattanooga
 189  Mading Kuany              =  +2.46       69  |   +1.15  447 |   +1.31  239 |  +29.95   48 |  Georgia
 190  Christian Bliss           =  +2.46      156  |   +1.05  508 |   +1.41  203 |  +18.28  334 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  RJ Smith                  =  +2.45       86  |   +0.88  635 |   +1.56  149 |  +27.69   81 |  UC Santa Barbara
 192  Gavin Hightower           =  +2.44      177  |   -0.83 2545 |   +3.28    1 |  +16.54  406 |  Providence
 193  Austin Rapp               =  +2.44      145  |   +1.30  358 |   +1.14  328 |  +21.70  212 |  Wisconsin
 194  Rowan Brumbaugh           =  +2.44      143  |   +0.97  566 |   +1.47  175 |  +19.55  284 |  SMU
 195  Juslin Bodo Bodo          =  +2.44      107  |   +2.13   80 |   +0.31 1157 |  +29.39   61 |  Baylor
 196  Braeden Smith             =  +2.43      234  |   +2.44   45 |   -0.01 1583 |  +17.81  356 |  Notre Dame
 197  Isaia Howard              =  +2.43      110  |   +1.27  383 |   +1.16  320 |  +24.43  136 |  Iowa
 198  Will Hornseth             =  +2.43      183  |   +2.52   38 |   -0.09 1681 |  +29.89   49 |  Utah St.
 199  Baba Oladotun             =  +2.43      108  |   +0.68  828 |   +1.74  108 |  +21.51  220 |  Maryland
 200  Jackson Keith             =  +2.43      148  |   +1.21  412 |   +1.22  287 |  +21.57  218 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Mihailo Petrovic          =  +2.42      125  |   +0.63  882 |   +1.79   97 |  +13.82  550 |  Seton Hall
 202  Isaiah Denis              =  +2.40       90  |   +0.98  552 |   +1.42  201 |  +28.95   67 |  North Carolina
 203  JJ Mandaquit              =  +2.39      250  |   +1.22  407 |   +1.17  313 |  +15.05  471 |  Arizona
 204  Jaxon Prunty              =  +2.39      108  |   +1.57  233 |   +0.82  583 |   +8.67  891 |  Western Caro.
 205  Delrecco Gillespie        =  +2.38      160  |   +1.80  153 |   +0.58  821 |  +18.42  329 |  Houston
 206  Kashie Natt               =  +2.38      175  |   +1.70  180 |   +0.68  714 |  +17.79  359 |  Oklahoma St.
 207  Niccolo Moretti           =  +2.38      137  |   +1.53  250 |   +0.85  551 |  +15.84  434 |  Lamar University
 208  Marcus Scurry             =  +2.38      113  |   +1.34  341 |   +1.04  400 |  +16.11  420 |  SFA
 209  Sadiq White Jr.           =  +2.38      178  |   +1.00  542 |   +1.38  213 |  +15.51  449 |  Syracuse
 210  Rihards Vavers            =  +2.37      184  |   +2.34   58 |   +0.03 1515 |  +12.40  640 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Zymicah Wilkins           =  +2.37       90  |   +1.83  142 |   +0.54  867 |  +31.42   33 |  NC State
 212  Ty Owens                  =  +2.37      150  |   +2.04   91 |   +0.32 1142 |  +12.44  634 |  Tennessee Tech
 213  Ryan Prather Jr.          =  +2.37      183  |   +0.52  986 |   +1.84   79 |  +17.05  383 |  Iowa St.
 214  Armoni Zeigler            =  +2.36      217  |   +1.07  490 |   +1.29  251 |  +19.38  287 |  Boston College
 215  Markus Burton             =  +2.35      181  |   +2.22   72 |   +0.13 1381 |  +22.16  193 |  Indiana
 216  Adrien Stevens            =  +2.34      186  |   +1.08  487 |   +1.26  266 |  +14.53  506 |  Marquette
 217  Aidan Mahaney             =  +2.33      100  |   +2.25   67 |   +0.08 1459 |  +23.87  151 |  UC Santa Barbara
 218  Marcus Spears Jr.         =  +2.33      156  |   +1.27  374 |   +1.06  387 |  +28.33   71 |  Texas
 219  Ade Popoola               =  +2.33      187  |   +1.46  284 |   +0.86  540 |  +18.23  336 |  DePaul
 220  Kevair Kennedy            =  +2.32      219  |   +1.65  207 |   +0.68  724 |  +16.66  401 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Jordy Barnes              =  +2.32      165  |   +1.48  278 |   +0.85  552 |   +9.33  838 |  Utah Valley
 222  Gerard O'Keefe            =  +2.31      167  |   +0.91  597 |   +1.40  207 |  +17.02  385 |  Columbia
 223  Bobby Durkin              =  +2.31      186  |   +1.56  236 |   +0.75  643 |  +22.11  195 |  Minnesota
 224  Jayden Ross               =  +2.30      180  |   +1.16  440 |   +1.14  329 |  +15.09  469 |  UConn
 225  Mekhi Wallace             =  +2.29       74  |   +1.21  411 |   +1.08  373 |   +5.29 1095 |  A&M-Corpus Christi
 226  Jakai Newton              =  +2.29      150  |   +0.65  858 |   +1.63  129 |  +11.26  715 |  UMass Lowell
 227  Solomon Callaghan         =  +2.28      211  |   +2.38   50 |   -0.10 1694 |  +27.85   77 |  Utah St.
 228  Amani Hansberry           =  +2.28      185  |   +2.73   23 |   -0.45 2165 |  +19.82  279 |  Virginia Tech
 229  Jace Whiting              =  +2.28      155  |   +1.48  273 |   +0.79  599 |  +18.14  340 |  UTEP
 230  Isak Homelius             =  +2.27      116  |   +2.01   94 |   +0.26 1205 |   +1.21 1419 |  Eastern Wash.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Arness Lawson             =  +2.27      147  |   +1.77  162 |   +0.50  916 |  +13.46  577 |  Duquesne
 232  Latrell Allmond           =  +2.27      101  |   +1.16  436 |   +1.10  355 |  +27.70   79 |  Oklahoma St.
 233  Styles Phipps             =  +2.26      198  |   +0.81  692 |   +1.45  184 |  +14.91  479 |  Nevada
 234  Augustinas Kiudulas       =  +2.26      126  |   -0.12 1749 |   +2.38   17 |  +13.65  566 |  Western Mich.
 235  Trent Pierce              =  +2.26      183  |   +1.41  310 |   +0.85  553 |  +26.89   96 |  Missouri
 236  Royce Parham              =  +2.25      195  |   +0.65  862 |   +1.60  138 |  +14.14  529 |  Marquette
 237  David Douglas Jr.         =  +2.25      194  |   +2.57   33 |   -0.32 2009 |   +3.47 1248 |  NIU
 238  Maxim Klitschko           =  +2.25       99  |   +0.74  767 |   +1.51  162 |  +18.56  320 |  East Carolina
 239  Connor Igoe               =  +2.24      173  |   +0.06 1529 |   +2.18   27 |  +16.26  416 |  Columbia
 240  Terry Copeland Jr.        =  +2.23      107  |   +0.46 1043 |   +1.78   99 |  +22.49  187 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Sharron Young             =  +2.23      164  |   +1.05  507 |   +1.18  304 |   +9.49  827 |  Western Ky.
 242  Azavier Robinson          =  +2.23      127  |   +2.44   46 |   -0.20 1842 |  +29.45   59 |  UCLA
 243  Leroy Blyden Jr.          =  +2.23      204  |   +1.00  540 |   +1.23  280 |  +17.31  369 |  Kansas
 244  Kaden Gumbs               =  +2.23      151  |   +1.29  362 |   +0.94  470 |  +23.82  152 |  Texas St.
 245  Elijah Perryman           =  +2.23      100  |   +1.40  314 |   +0.83  567 |  +23.49  162 |  Cincinnati
 246  Robert Fields             =  +2.23      156  |   +1.10  472 |   +1.13  339 |  +23.56  160 |  Texas St.
 247  Kalek House               =  +2.22      142  |   +0.37 1145 |   +1.86   76 |  +19.15  298 |  Xavier
 248  Jackson Shelstad          =  +2.22      192  |   +1.07  493 |   +1.15  324 |  +12.75  617 |  Louisville
 249  Braedan Lue               =  +2.22      124  |   +0.88  633 |   +1.33  229 |  +24.15  142 |  Tennessee
 250  Samet Yigitoglu           =  +2.22      141  |   +1.85  133 |   +0.36 1085 |  +24.72  130 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  John Blackwell            =  +2.21      201  |   +0.68  838 |   +1.54  156 |  +16.65  402 |  Duke
 252  Sananda Fru               =  +2.20      155  |   -0.43 2099 |   +2.63   11 |  +18.67  318 |  Marquette
 253  Garwey Dual               =  +2.20      137  |   +1.69  186 |   +0.51  905 |  +13.86  547 |  Syracuse
 254  Miles Sadler              =  +2.20      169  |   +1.17  429 |   +1.03  408 |  +15.24  460 |  West Virginia
 255  Christian Hammond         =  +2.20      181  |   +1.73  173 |   +0.47  963 |  +20.38  257 |  NC State
 256  Isaac Garrett             =  +2.19      169  |   +1.24  396 |   +0.95  456 |  +17.52  364 |  High Point
 257  Roman Siulepa             =  +2.19      128  |   +0.39 1117 |   +1.80   92 |  +25.31  121 |  Ole Miss
 258  Nikos Chitikoudis         =  +2.18      115  |   -0.10 1722 |   +2.28   24 |  +22.38  189 |  Xavier
 259  Benjamin Ahmed            =  +2.18       81  |   +1.53  257 |   +0.65  754 |  +31.14   34 |  Oklahoma St.
 260  Tristan Reed              =  +2.17      114  |   +1.62  218 |   +0.55  848 |  +17.26  371 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Christian Collins         =  +2.17       64  |   +1.45  292 |   +0.72  671 |  +37.79    5 |  Southern California
 262  Jared Turner              =  +2.17      142  |   +1.65  208 |   +0.52  891 |  +13.92  543 |  Old Dominion
 263  Trent Lincoln             =  +2.17      100  |   +0.55  968 |   +1.62  133 |  +27.47   84 |  TCU
 264  Ethan Roberts             =  +2.16      206  |   +1.37  327 |   +0.79  600 |  +18.05  342 |  Notre Dame
 265  Tre White                 =  +2.16      196  |   +1.20  418 |   +0.96  450 |  +17.43  366 |  Kansas
 266  Tom Koppens               =  +2.16      158  |   +1.48  279 |   +0.68  715 |   +8.72  887 |  CSU Bakersfield
 267  Jasper Johnson            =  +2.15      127  |   +0.38 1127 |   +1.78  100 |  +16.04  424 |  Oregon
 268  Rylan Griffen             =  +2.15      161  |   +0.35 1164 |   +1.80   93 |  +18.14  339 |  Texas A&M
 269  Patrick Wessler           =  +2.15      161  |   +1.83  141 |   +0.32 1152 |  +12.86  607 |  UNCW
 270  Rodney Brown Jr.          =  +2.15      114  |   +0.94  585 |   +1.20  292 |  +15.83  437 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Silas Demary Jr.          =  +2.14      182  |   +1.18  423 |   +0.95  457 |  +12.70  619 |  UConn
 272  Joshua Dent               =  +2.13      239  |   +2.47   42 |   -0.34 2040 |  +17.80  358 |  Saint Mary's (CA)
 273  Josiah Moseley            =  +2.13      106  |   -0.23 1867 |   +2.36   19 |  +30.42   42 |  Texas Tech
 274  K.J. Windham              =  +2.12      169  |   +1.95  103 |   +0.17 1335 |  +12.86  609 |  James Madison
 275  Damarius Owens            =  +2.12      100  |   +0.58  944 |   +1.54  154 |  +23.22  170 |  Marquette
 276  Bryson Tiller             =  +2.11      190  |   +0.85  661 |   +1.26  267 |  +25.88  108 |  Missouri
 277  Anthony Ponga             =  +2.11      114  |   +1.73  175 |   +0.38 1071 |   +3.71 1222 |  Cal St. Fullerton
 278  Isaiah West               =  +2.10      129  |   +0.42 1081 |   +1.68  121 |  +12.08  667 |  Belmont
 279  Tyler Bike                =  +2.10      212  |   -0.02 1633 |   +2.12   33 |   +3.97 1199 |  New Hampshire
 280  Dimp Pernell              =  +2.10      162  |   +0.99  549 |   +1.10  358 |  +23.15  175 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Enel St. Bernard          =  +2.09      174  |   +1.07  491 |   +1.02  412 |   +0.51 1480 |  Sam Houston
 282  Keanu Dawes               =  +2.08      138  |   +1.22  406 |   +0.86  542 |  +20.47  252 |  Kansas
 283  Rubén Prey                =  +2.08      188  |   +1.62  217 |   +0.46  972 |  +21.77  210 |  St. John's (NY)
 284  Noah Barnett              =  +2.08      147  |   +1.84  139 |   +0.24 1237 |   +9.92  804 |  Vermont
 285  Nolan Adekunle            =  +2.07      187  |   +1.65  204 |   +0.42 1023 |  +24.12  143 |  Virginia
 286  Derek Dixon               =  +2.07      274  |   +1.48  275 |   +0.59  809 |  +14.01  537 |  Arizona
 287  Amadou Seini              =  +2.07       93  |   +0.79  716 |   +1.28  255 |  +22.73  183 |  West Virginia
 288  Josiah Lake II            =  +2.06      236  |   +1.25  391 |   +0.81  590 |  +20.27  263 |  Oregon St.
 289  Ernest Shelton            =  +2.06      176  |   +1.36  336 |   +0.70  697 |  +20.40  256 |  Boston College
 290  Connor May                =  +2.05       96  |   +0.78  722 |   +1.28  259 |  +11.66  690 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Jason Schofield           =  +2.05      157  |   +1.63  214 |   +0.42 1025 |  +12.26  657 |  Loyola Chicago
 292  Nasir Meyer               =  +2.05      173  |   +1.03  523 |   +1.01  421 |  +13.67  563 |  Wyoming
 293  Keitenn Bristow           =  +2.05      126  |   +0.95  581 |   +1.10  359 |  +21.63  216 |  Alabama
 294  KJ Younger                =  +2.05      102  |   +0.84  672 |   +1.21  291 |  +27.17   91 |  Texas St.
 295  Lateef Patrick Jr         =  +2.05      194  |   +1.92  112 |   +0.13 1394 |  +12.16  664 |  Fordham
 296  Ben Kopetzki              =  +2.04      211  |   +0.74  761 |   +1.30  242 |   +6.02 1046 |  App State
 297  Tim Ibukunoluwa           =  +2.04      250  |   +1.50  269 |   +0.55  855 |   +6.25 1026 |  Siena
 298  Abass Bodija              =  +2.04      172  |   +0.61  904 |   +1.43  189 |  +11.14  721 |  Fordham
 299  Reed Bailey               =  +2.04       84  |   +0.14 1435 |   +1.90   64 |  +29.89   50 |  St. John's (NY)
 300  Kash Polk                 =  +2.04      116  |   +1.08  484 |   +0.96  454 |   +8.86  877 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Kristian Payne            =  +2.03       68  |   +0.93  591 |   +1.11  353 |  +16.43  409 |  CSU Bakersfield
 302  Gavin Ward                =  +2.02      151  |   +0.61  901 |   +1.41  202 |  +11.50  703 |  William & Mary
 303  Cavin Holden              =  +2.02      170  |   +1.52  258 |   +0.49  925 |   +2.49 1322 |  Montana St.
 304  Kanon Catchings           =  +2.02      184  |   +1.09  481 |   +0.93  477 |  +13.79  554 |  Georgia
 305  Shane Kirker              =  +2.02      134  |   +1.67  191 |   +0.35 1110 |   +0.43 1488 |  Mercyhurst
 306  JJ Andrews                =  +2.01      141  |   +1.28  371 |   +0.73  662 |  +18.55  321 |  Arkansas
 307  Jayden Reid               =  +2.01      196  |   +1.83  144 |   +0.19 1309 |  +10.68  753 |  Memphis
 308  Arafan Diane              =  +2.01       78  |   +0.76  735 |   +1.25  273 |  +30.78   38 |  Houston
 309  Kur Teng                  =  +2.01      105  |   +1.54  245 |   +0.47  959 |  +24.95  128 |  Michigan St.
 310  Tyler Boston              =  +2.01      205  |   +0.13 1450 |   +1.88   68 |  +14.23  524 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Maper Maker               =  +2.00       69  |   +2.12   81 |   -0.12 1721 |  +30.62   41 |  Arkansas
 312  Orlando Lovejoy           =  +2.00      176  |   +1.16  442 |   +0.84  557 |   -2.58 1750 |  Green Bay
 313  Marcus Millender          =  +2.00      211  |   +2.10   86 |   -0.10 1707 |  +14.01  536 |  Georgia
 314  Tyler Tejada              =  +1.99      163  |   +1.07  497 |   +0.93  481 |  +17.14  378 |  Cincinnati
 315  Domen Petrovic            =  +1.99       73  |   +0.24 1306 |   +1.74  107 |  +25.66  115 |  Florida
 316  Dovydas Butka             =  +1.98      175  |   +0.75  751 |   +1.23  282 |  +13.72  560 |  Boise St.
 317  Jalen Haynes              =  +1.97      200  |   +1.24  397 |   +0.74  657 |   +6.71  993 |  Southern Ill.
 318  Jackson Holt              =  +1.97       70  |   +0.40 1102 |   +1.57  147 |  +10.85  740 |  Eastern Ky.
 319  Churchill Abass           =  +1.97       85  |   +1.78  157 |   +0.19 1311 |  +14.61  498 |  UCF
 320  Dylan Grant               =  +1.97      109  |   -0.22 1854 |   +2.18   28 |  +14.19  526 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Peyton Law                =  +1.96      160  |   +0.60  907 |   +1.36  221 |   +9.50  826 |  South Alabama
 322  Mason Ritter              =  +1.96      148  |   +0.65  856 |   +1.31  240 |  +17.86  352 |  Columbia
 323  Juan Fernández            =  +1.96      167  |   +1.23  400 |   +0.73  664 |  +18.46  327 |  South Carolina
 324  Kayden Mingo              =  +1.95      186  |   +0.68  822 |   +1.27  261 |  +18.01  347 |  Baylor
 325  Luke Almodovar            =  +1.95      146  |   +1.67  193 |   +0.29 1181 |  +12.37  646 |  Memphis
 326  Andrew Phillips           =  +1.95      102  |   +1.84  136 |   +0.11 1413 |  +23.22  171 |  George Washington
 327  Darin Smith, Jr.          =  +1.95      133  |   +2.31   62 |   -0.36 2068 |  +19.72  282 |  Rutgers
 328  Jordan Burks              =  +1.95      159  |   +1.61  220 |   +0.34 1129 |  +17.24  374 |  Oklahoma St.
 329  Reid Cason                =  +1.94      108  |   +0.62  893 |   +1.32  232 |  +21.51  221 |  UTEP
 330  Mark Mitchell             =  +1.94      141  |   +1.91  115 |   +0.02 1528 |  +29.18   63 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Emmanuel Manyuon          =  +1.93      199  |   -0.02 1637 |   +1.95   61 |   +9.24  847 |  Marshall
 332  Kory Mincy                =  +1.93      199  |   +0.89  631 |   +1.04  396 |  +17.26  372 |  South Carolina
 333  Fredrick King             =  +1.93       68  |   +1.93  109 |   +0.00 1561 |  +25.47  117 |  Creighton
 334  Blake Harper              =  +1.93      221  |   +1.21  413 |   +0.72  679 |   +7.88  931 |  VCU
 335  Javan Buchanan            =  +1.92      116  |   +0.81  696 |   +1.11  345 |  +18.02  346 |  West Virginia
 336  CJ Worsham                =  +1.92      105  |   +1.36  334 |   +0.56  843 |   -0.25 1547 |  A&M-Corpus Christi
 337  Chance Gladden            =  +1.92      191  |   +2.93   16 |   -1.01 2700 |  +14.34  518 |  San Diego St.
 338  Seydou Traore             =  +1.92      118  |   +0.99  550 |   +0.93  483 |  +16.86  395 |  West Virginia
 339  Kendall Campbell          =  +1.92       81  |   +0.71  796 |   +1.20  293 |  +13.36  585 |  ETSU
 340  Narcisse Ngoy             =  +1.92      105  |   +0.03 1577 |   +1.89   66 |  +19.84  277 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Latrell Davis             =  +1.91      203  |   +1.63  215 |   +0.28 1185 |  +14.24  523 |  San Diego St.
 342  Zak Smrekar               =  +1.91      218  |   +1.23  399 |   +0.67  725 |  +17.81  357 |  Boston College
 343  Dame Sarr                 =  +1.90      180  |   +0.69  812 |   +1.20  294 |  +17.35  367 |  Duke
 344  Layne Taylor              =  +1.90      232  |   +0.96  572 |   +0.94  472 |   +6.06 1042 |  Arkansas St.
 345  Jasen Green               =  +1.90      124  |   +1.65  206 |   +0.25 1229 |  +14.97  475 |  Creighton
 346  Malique Ewin              =  +1.90      136  |   +1.66  196 |   +0.23 1248 |  +13.73  559 |  Oregon
 347  Marcus Kell               =  +1.90      141  |   +1.12  461 |   +0.78  617 |  +13.50  576 |  Furman
 348  Jordan Butler             =  +1.89       81  |   +0.72  785 |   +1.17  309 |  +18.72  317 |  Furman
 349  Dallas Washington         =  +1.89       63  |   +0.62  888 |   +1.27  264 |  +11.53  700 |  UC Riverside
 350  Kamrin Oriol              =  +1.89      113  |   +1.46  285 |   +0.43 1008 |  +14.42  513 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Jarin Stevenson           =  +1.88      150  |   +0.35 1169 |   +1.53  158 |  +17.93  350 |  North Carolina
 352  Bol Agu                   =  +1.88      121  |   +0.51 1005 |   +1.37  214 |   -0.02 1531 |  FDU
 353  Ben Roseborough           =  +1.87      183  |   +1.71  178 |   +0.16 1351 |  +10.66  755 |  Towson
 354  Dylan Benner              =  +1.87      118  |   +0.59  928 |   +1.29  252 |   +4.81 1129 |  Army West Point
 355  George Kimble III         =  +1.87      127  |   +0.91  602 |   +0.96  451 |  +16.53  407 |  Auburn
 356  Ilias Kamardine           =  +1.87      199  |   -0.62 2319 |   +2.48   14 |  +19.48  285 |  Ole Miss
 357  Owen Foxwell              =  +1.87      203  |   +0.91  607 |   +0.96  453 |  +15.71  444 |  Wisconsin
 358  Brandon Benjamin          =  +1.86      134  |   +0.26 1275 |   +1.59  143 |  +23.23  169 |  Boston College
 359  Donovan Atwell            =  +1.85      174  |   -0.06 1684 |   +1.92   63 |  +19.32  291 |  Texas Tech
 360  Ilija Milijasevic         =  +1.85      182  |   +0.83  679 |   +1.02  411 |  +12.79  615 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Antwane Daniels           =  +1.85       99  |   -0.22 1864 |   +2.08   39 |  +14.28  521 |  Kennesaw St.
 362  Emmanuel Kanga            =  +1.85      153  |   +0.43 1062 |   +1.42  199 |  +19.94  271 |  George Mason
 363  Pavle Nikolic             =  +1.85       85  |   +0.17 1396 |   +1.68  120 |  +24.05  146 |  Murray St.
 364  Braden Hausen             =  +1.85      186  |   +0.30 1226 |   +1.55  153 |  +14.21  525 |  High Point
 365  Arminas Vilkas            =  +1.85      138  |   +1.74  171 |   +0.11 1409 |   +8.99  870 |  UT Martin
 366  Brett Decker Jr.          =  +1.85      172  |   +1.29  365 |   +0.56  840 |  +21.93  203 |  Baylor
 367  Grant Neal                =  +1.85      120  |   +0.65  864 |   +1.20  297 |   +2.36 1333 |  Bellarmine
 368  Kaspar Sepp               =  +1.84      140  |   +1.34  342 |   +0.50  919 |   +8.31  906 |  Cornell
 369  MJ Collins                =  +1.83      185  |   +0.68  823 |   +1.14  327 |  +16.00  429 |  Cincinnati
 370  Tyler Betsey              =  +1.83      226  |   +1.89  120 |   -0.06 1650 |  +14.67  494 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Charles Johnston          =  +1.83      165  |   +2.43   47 |   -0.61 2339 |  +12.11  666 |  Furman
 372  Martin Kheil              =  +1.82       97  |   +0.22 1330 |   +1.60  139 |  +14.28  522 |  Iona
 373  Jordan Pope               =  +1.81      189  |   +1.42  307 |   +0.39 1057 |  +18.42  330 |  Texas A&M
 374  Yanis Bamba               =  +1.81      111  |   -0.01 1620 |   +1.82   84 |   +2.00 1360 |  Maine
 375  Tanner Hayhurst           =  +1.81      132  |   +0.70  810 |   +1.11  349 |   +9.97  799 |  Western Mich.
 376  Jax Kerr                  =  +1.81      102  |   +1.46  283 |   +0.34 1117 |  +15.94  432 |  Saint Louis
 377  Ahmere Carson             =  +1.80      149  |   +1.02  529 |   +0.78  616 |   -2.96 1772 |  Green Bay
 378  Tyler Doyle               =  +1.80      243  |   +1.47  282 |   +0.33 1133 |   -4.14 1860 |  Bellarmine
 379  Ryan Jackson, Jr.         =  +1.80       80  |   +0.83  676 |   +0.97  446 |  +21.40  225 |  UTEP
 380  Khoi Thurmon              =  +1.80       96  |   +0.38 1129 |   +1.42  198 |  +15.83  436 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Brigham Rogers            =  +1.80      192  |   -0.25 1889 |   +2.05   42 |  +20.85  242 |  Murray St.
 382  Peyton McCollum           =  +1.78       87  |   +1.09  478 |   +0.69  707 |  +27.83   78 |  Iowa
 383  Uriyah Rojas              =  +1.78      132  |   +1.67  192 |   +0.11 1412 |  +13.66  564 |  Wyoming
 384  Efrem Johnson             =  +1.78      104  |   +2.11   83 |   -0.34 2038 |  +22.14  194 |  Virginia Tech
 385  Arden Conyers             =  +1.78       94  |   +0.39 1120 |   +1.39  211 |  +14.80  486 |  Charlotte
 386  Mike McNair, Jr.          =  +1.77      157  |   +1.53  251 |   +0.24 1242 |  +13.34  587 |  Maryland
 387  Christian Gurdak          =  +1.77      171  |   +1.76  164 |   +0.01 1556 |  +15.95  431 |  Rutgers
 388  Jevon Porter              =  +1.76      194  |   +1.95  102 |   -0.19 1837 |  +12.05  669 |  LMU (CA)
 389  Joe Sterling              =  +1.76      104  |   +1.58  230 |   +0.18 1316 |  +29.88   51 |  Texas
 390  Tru Washington            =  +1.76      205  |   -0.06 1677 |   +1.82   83 |  +15.38  453 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Dior Johnson              =  +1.76      242  |   +1.56  237 |   +0.20 1288 |   +6.75  991 |  UCF
 392  Jalen Reece               =  +1.76      108  |   +0.45 1045 |   +1.30  241 |  +23.39  163 |  Texas A&M
 393  Jahmere Tripp             =  +1.76      180  |   +1.69  187 |   +0.07 1467 |  +19.32  292 |  Rhode Island
 394  Obinna Ekezie Jr.         =  +1.75       86  |   +1.53  255 |   +0.22 1263 |  +20.23  264 |  Louisville
 395  Isaac Carr                =  +1.75      175  |   +1.00  539 |   +0.74  651 |  +15.81  440 |  Wake Forest
 396  Tylik Weeks               =  +1.75      182  |   +1.50  264 |   +0.25 1231 |  +10.59  764 |  Memphis
 397  Luke Skaljac              =  +1.74      117  |   +1.03  528 |   +0.72  677 |  +11.58  697 |  Miami (OH)
 398  Dominic Eason             =  +1.74      104  |   +1.04  521 |   +0.71  690 |  +15.79  441 |  Lamar University
 399  Rob Lee Jr.               =  +1.74      110  |   +0.98  553 |   +0.76  632 |  +12.04  670 |  Western Mich.
 400  Oziyah Sellers            =  +1.74      236  |   +0.63  877 |   +1.10  354 |  +14.54  503 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Gustav Winther            =  +1.73      115  |   +1.65  202 |   +0.08 1449 |   +4.38 1161 |  Evansville
 402  Cord Stansberry           =  +1.73       58  |   +0.94  587 |   +0.80  598 |  +34.77   10 |  Missouri
 403  Thomas Dowd               =  +1.73      180  |   +0.34 1189 |   +1.40  208 |  +13.34  586 |  Auburn
 404  Nikola Kusturica          =  +1.73      202  |   +0.79  715 |   +0.95  463 |  +21.91  204 |  UCLA
 405  Amarion Dickerson         =  +1.73      125  |   +1.45  288 |   +0.28 1197 |  +19.86  276 |  Grand Canyon
 406  Stas Sivka                =  +1.73      110  |   +0.70  807 |   +1.02  410 |  +13.19  592 |  William & Mary
 407  Kevin Patton Jr.          =  +1.73      107  |   +1.52  259 |   +0.20 1286 |   -1.66 1671 |  Bethune-Cookman
 408  Braden East               =  +1.73       73  |   +1.22  408 |   +0.51  914 |  +26.98   95 |  Houston
 409  Preston Squire            =  +1.73      146  |   +1.07  496 |   +0.66  742 |  +13.08  598 |  Bowling Green
 410  Sam Brown                 =  +1.72      199  |   +0.36 1151 |   +1.36  220 |  +16.08  422 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Will Heimbrodt            =  +1.72      205  |   +0.44 1059 |   +1.29  254 |  +13.26  590 |  Seattle U
 412  Viljami Vartiainen        =  +1.72       59  |   +1.53  249 |   +0.18 1319 |  +29.69   53 |  UC Santa Barbara
 413  KJ Lewis                  =  +1.71      175  |   +1.27  375 |   +0.44 1004 |  +21.53  219 |  Southern California
 414  Darius Bivins             =  +1.71      175  |   +1.82  146 |   -0.11 1720 |  +19.32  293 |  Saint Mary's (CA)
 415  Tamin Lipsey              =  +1.71      184  |   -0.63 2341 |   +2.34   20 |  +14.88  482 |  Iowa St.
 416  Jacob Bascom              =  +1.70       80  |   +0.12 1452 |   +1.58  146 |  +10.53  766 |  Central Mich.
 417  Isaac Hawkins             =  +1.70      138  |   +0.89  617 |   +0.81  591 |   +7.71  941 |  Utah Valley
 418  Jaylen Washington         =  +1.70      139  |   +0.66  851 |   +1.04  399 |  +10.60  762 |  Western Mich.
 419  Jonah Hinton              =  +1.70      200  |   +1.18  425 |   +0.52  893 |  +18.96  306 |  Rhode Island
 420  Edward Onyia              =  +1.70      111  |   +0.64  868 |   +1.06  383 |  +11.14  722 |  Marist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Eemeli Yalaho             =  +1.70      116  |   +1.78  158 |   -0.08 1673 |  +21.66  215 |  NC State
 422  Jacob Lanier              =  +1.70      100  |   +0.95  579 |   +0.74  646 |  +27.69   80 |  Nebraska
 423  William Berg              =  +1.69      168  |   +1.40  313 |   +0.29 1176 |  +13.81  552 |  Wichita St.
 424  Aaron McGee               =  +1.69      162  |   +1.23  404 |   +0.46  969 |  +11.58  696 |  Arkansas St.
 425  Christian Jeffrey         =  +1.69      150  |   -0.31 1951 |   +2.00   49 |  +11.23  718 |  Loyola Chicago
 426  Aziz Olajuwon             =  +1.69      190  |   +1.04  520 |   +0.65  751 |  +10.39  779 |  Stanford
 427  Jason Jakstys             =  +1.69       68  |   +1.37  325 |   +0.32 1148 |  +37.68    6 |  Illinois
 428  Lamine Niang              =  +1.68       58  |   +0.23 1320 |   +1.46  180 |  +16.01  427 |  CSUN
 429  Josh Scovens              =  +1.68      221  |   +0.78  723 |   +0.91  496 |  +15.16  465 |  Davidson
 430  Paul McNeil, Jr.          =  +1.68      218  |   +0.76  743 |   +0.92  487 |  +17.29  370 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Mark Morano               =  +1.68      121  |   +0.19 1362 |   +1.49  169 |  +22.89  181 |  Syracuse
 432  Renars Sondors            =  +1.68       94  |   +1.92  110 |   -0.25 1903 |  +14.56  501 |  Wyoming
 433  Nikas Stuknys             =  +1.68      101  |   +1.19  420 |   +0.49  927 |  +10.38  780 |  UT Martin
 434  Jack Stanton              =  +1.68      110  |   +0.73  773 |   +0.94  468 |  +10.88  738 |  Princeton
 435  Divine Ugochukwu          =  +1.67      170  |   +0.18 1375 |   +1.49  168 |  +24.01  147 |  LSU
 436  Tate Sage                 =  +1.67       94  |   +0.89  626 |   +0.78  618 |  +25.26  123 |  Iowa
 437  Brayden Gross             =  +1.67      132  |   +1.93  108 |   -0.26 1933 |   +3.12 1262 |  NIU
 438  Promis N'Landu            =  +1.66      104  |   +0.67  842 |   +0.99  428 |  +23.36  164 |  George Washington
 439  DJ Thomas                 =  +1.66      177  |   +0.02 1581 |   +1.64  128 |  +17.20  375 |  TCU
 440  Dillan Shaw               =  +1.66      240  |   +1.39  318 |   +0.27 1204 |  +14.13  530 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Kellen Thames             =  +1.65      156  |   +0.69  819 |   +0.96  448 |  +10.97  733 |  Saint Louis
 442  Mike Nwoko                =  +1.65      167  |   +0.74  763 |   +0.91  495 |  +17.25  373 |  Xavier
 443  Max Vanlaningham          =  +1.65       96  |   +0.30 1235 |   +1.35  224 |   +2.50 1321 |  Long Beach St.
 444  Kolby King                =  +1.65      124  |   +0.92  595 |   +0.73  668 |  +15.51  448 |  Auburn
 445  Julien Gomez              =  +1.65       94  |   +0.79  714 |   +0.86  543 |  +11.96  675 |  Western Mich.
 446  Tavari Johnson            =  +1.65      162  |   +1.12  459 |   +0.52  887 |   +8.62  893 |  Col. of Charleston
 447  Corey Hadnot II           =  +1.65       92  |   +0.03 1567 |   +1.61  136 |  +24.44  135 |  Houston
 448  Zach Philipkoski          =  +1.65      215  |   +1.39  316 |   +0.25 1224 |  +15.78  442 |  St. Bonaventure
 449  Quante Berry              =  +1.64      118  |   +0.99  551 |   +0.65  746 |  +14.04  535 |  Lamar University
 450  Xzayvier Brown            =  +1.64      182  |   +1.06  501 |   +0.58  822 |  +12.39  644 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Drew Cooper               =  +1.64       72  |   +0.87  642 |   +0.77  621 |  +10.66  756 |  Southeast Mo. St.
 452  Shaun Arnold              =  +1.64      107  |   +0.46 1035 |   +1.17  308 |  +13.95  540 |  Tennessee Tech
 453  Shon Abaev                =  +1.64      190  |   +1.04  517 |   +0.60  806 |  +22.04  197 |  Florida St.
 454  Grayson Grove             =  +1.64      146  |   +1.55  240 |   +0.09 1439 |  +21.74  211 |  Minnesota
 455  Joshua Dalton             =  +1.64      188  |   +0.30 1225 |   +1.33  228 |   +2.39 1330 |  Elon
 456  Eric Dibami               =  +1.64       75  |   +1.48  276 |   +0.16 1353 |  +21.86  206 |  UC Santa Barbara
 457  Blue Cain                 =  +1.63      211  |   +1.44  293 |   +0.19 1305 |  +13.44  579 |  Georgia
 458  Austin Parks              =  +1.63      117  |   +1.04  515 |   +0.59  813 |  +10.35  783 |  Toledo
 459  Patton Pinkins            =  +1.63      175  |   +0.36 1155 |   +1.27  263 |  +21.96  201 |  Ole Miss
 460  Chris Howell              =  +1.63      139  |   +0.76  739 |   +0.87  534 |  +15.18  463 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Sam Wright                =  +1.63      111  |   +1.27  381 |   +0.36 1090 |   -1.44 1652 |  Colgate
 462  Ryan Zan                  =  +1.62      197  |   -0.23 1868 |   +1.85   78 |   +3.63 1234 |  New Hampshire
 463  Khaden Bennett            =  +1.62      175  |   +1.16  438 |   +0.46  970 |  +12.46  630 |  Wyoming
 464  Jaylon Dean-Vines         =  +1.62       74  |   +0.91  601 |   +0.71  688 |   +5.66 1072 |  McNeese
 465  Keyshawn Hall             =  +1.61      212  |   +1.43  300 |   +0.18 1315 |  +20.22  265 |  St. John's (NY)
 466  Lincoln Williams          =  +1.61       97  |   +1.53  256 |   +0.08 1441 |  +27.25   90 |  Illinois
 467  Zayden High               =  +1.61      172  |   +0.75  746 |   +0.86  547 |  +16.21  418 |  South Fla.
 468  François Wibaut           =  +1.60      130  |   +0.76  742 |   +0.84  558 |  +17.03  384 |  Penn St.
 469  Benjamin Schuch           =  +1.60       70  |   +1.28  372 |   +0.32 1144 |  +28.13   75 |  New Mexico
 470  Logan Carey               =  +1.60      107  |   +0.65  859 |   +0.95  464 |  +14.65  496 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Ian Jackson               =  +1.60      186  |   +1.43  299 |   +0.17 1342 |  +19.88  274 |  St. John's (NY)
 472  Darnell Lloyd IV          =  +1.59      104  |   -0.43 2098 |   +2.02   46 |  +10.92  735 |  Boston U.
 473  Riley Allenspach          =  +1.59       89  |   +1.60  221 |   -0.01 1582 |  +21.05  234 |  Cincinnati
 474  Drew Fielder              =  +1.59      144  |   +2.04   92 |   -0.45 2172 |  +17.78  360 |  Alabama
 475  DeMarcus Surratt          =  +1.59      140  |   +0.70  809 |   +0.89  511 |   -0.96 1614 |  Bellarmine
 476  Evan Ashe                 =  +1.59       91  |   +1.11  466 |   +0.47  956 |   +6.37 1013 |  Binghamton
 477  Halvine Dzellat           =  +1.58      170  |   +0.87  647 |   +0.72  678 |  +13.94  541 |  Seattle U
 478  Brayden Fagbemi           =  +1.58       96  |   +0.37 1144 |   +1.22  285 |  +16.65  403 |  UC Davis
 479  Christian Brown           =  +1.58       59  |   +0.57  953 |   +1.02  418 |  +33.89   15 |  Ole Miss
 480  Ray Cuevas                =  +1.58      138  |   -0.53 2211 |   +2.11   36 |   +3.31 1255 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Chase Thompson            =  +1.58      211  |   +1.10  474 |   +0.48  947 |  +10.28  786 |  Clemson
 482  Trey Green                =  +1.58      220  |   +1.59  225 |   -0.01 1579 |   +7.80  937 |  Saint Louis
 483  CJ O'Hara                 =  +1.57      206  |   +0.58  940 |   +1.00  427 |  +11.33  711 |  Wright St.
 484  Izan Almansa              =  +1.57      123  |   +0.58  931 |   +0.99  432 |  +13.88  546 |  Gonzaga
 485  Kaden House               =  +1.57      162  |   +1.07  494 |   +0.50  922 |  +11.09  726 |  Maryland
 486  DeWayne Brown II          =  +1.57      181  |   -0.30 1945 |   +1.87   71 |  +16.98  390 |  Tennessee
 487  Jahari Williamson         =  +1.57      150  |   +0.81  698 |   +0.76  630 |   +6.03 1045 |  Pepperdine
 488  Isaiah Lewis              =  +1.57       90  |   +0.33 1202 |   +1.24  278 |   -0.43 1568 |  A&M-Corpus Christi
 489  Dominick Nelson           =  +1.57      169  |   +1.16  441 |   +0.41 1033 |   +5.84 1057 |  Utah Valley
 490  Denzel Aberdeen           =  +1.57      213  |   +1.80  151 |   -0.24 1893 |  +12.20  663 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  David Tubek               =  +1.57      169  |   +0.98  556 |   +0.59  817 |   -4.32 1873 |  USC Upstate
 492  Trevon Payton             =  +1.56      163  |   +0.07 1518 |   +1.48  171 |   +3.77 1216 |  Bradley
 493  Seth Trimble              =  +1.55      146  |   +1.48  274 |   +0.07 1468 |   +9.03  866 |  Louisville
 494  Brooks Bahr               =  +1.55      123  |   +0.92  596 |   +0.63  768 |  +17.90  351 |  BYU
 495  Nojus Indrusaitis         =  +1.55      181  |   +1.14  450 |   +0.41 1039 |  +13.66  565 |  California
 496  Ben Waller                =  +1.54       97  |   +1.35  339 |   +0.19 1302 |   +6.29 1022 |  UC Riverside
 497  Joah Chappelle            =  +1.54      139  |   +1.00  546 |   +0.54  859 |   +4.64 1146 |  Tulane
 498  Nick Janowski             =  +1.54      206  |   +0.22 1334 |   +1.32  231 |  +15.12  468 |  Davidson
 499  Quan Lax                  =  +1.54       79  |   +1.06  500 |   +0.48  953 |   +3.73 1220 |  North Ala.
 500  Joey Chammaa              =  +1.54      237  |   +0.94  583 |   +0.60  807 |   +9.17  856 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Flory Bidunga             =  +1.53      165  |   +1.55  242 |   -0.01 1586 |  +10.44  774 |  Louisville
 502  Acaden Lewis              =  +1.53      265  |   +0.22 1329 |   +1.31  238 |  +21.99  199 |  Miami (FL)
 503  Isaiah Elohim             =  +1.53      138  |   +1.51  261 |   +0.02 1541 |  +19.87  275 |  Virginia Tech
 504  Max Weisbrod              =  +1.53      211  |   +2.94   15 |   -1.41 2927 |   +0.64 1462 |  NIU
 505  Enzo Shahrvin             =  +1.52       58  |   +1.27  379 |   +0.26 1219 |  +23.71  155 |  Purdue
 506  Armandas Bancevicius      =  +1.52       98  |   +0.23 1323 |   +1.29  249 |   +9.40  834 |  UT Martin
 507  Luke Jack                 =  +1.52       70  |   +0.48 1023 |   +1.04  397 |   +2.98 1275 |  Lipscomb
 508  Billy Richmond III        =  +1.51      213  |   +0.85  659 |   +0.66  733 |  +12.86  608 |  Arkansas
 509  Jamarion Davis-Fleming    =  +1.51       79  |   -0.36 2022 |   +1.87   73 |  +19.77  280 |  Alabama
 510  Isiah Harwell             =  +1.51      170  |   +1.43  295 |   +0.08 1456 |  +14.38  515 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Ousmane Ndiaye            =  +1.51      116  |   +1.53  252 |   -0.03 1605 |  +13.37  584 |  Kentucky
 512  Carl Thompson III         =  +1.50       92  |   +1.25  392 |   +0.25 1221 |   +6.45 1011 |  Purdue Fort Wayne
 513  D.J. Wagner               =  +1.50      189  |   +1.10  477 |   +0.41 1036 |   +9.67  821 |  Maryland
 514  Braeden Shrewsberry       =  +1.50      250  |   +2.12   82 |   -0.61 2344 |  +14.54  505 |  Notre Dame
 515  Kameron Taylor            =  +1.50      199  |   +1.36  335 |   +0.14 1371 |  +21.12  231 |  Florida St.
 516  Kenny Noland              =  +1.50       67  |   +0.42 1083 |   +1.08  368 |  +16.78  398 |  Michigan
 517  Jordan Frison             =  +1.50      151  |   +1.34  343 |   +0.16 1349 |  +13.68  562 |  Wichita St.
 518  Eric Chatfield Jr         =  +1.49       77  |   +0.97  564 |   +0.52  885 |   -0.46 1570 |  Bryant
 519  Roko Prkačin              =  +1.49      187  |   +1.03  525 |   +0.46  973 |  +13.59  570 |  Penn St.
 520  Jaden Alexander           =  +1.49      180  |   +1.81  148 |   -0.32 2014 |   +5.09 1114 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Trevon Carter-Givens      =  +1.49       83  |   -0.25 1892 |   +1.74  110 |  +20.42  255 |  Creighton
 522  Timoty van der Knaap      =  +1.48      121  |   -0.19 1829 |   +1.67  122 |   +4.57 1149 |  Bradley
 523  Josh Reed                 =  +1.48      200  |   +0.98  559 |   +0.50  918 |  +13.17  594 |  Penn St.
 524  Dusty Stromer             =  +1.47      193  |   +1.00  543 |   +0.47  955 |  +11.86  682 |  San Diego
 525  Mackenzie Mgbako          =  +1.47      193  |   +0.52  988 |   +0.95  458 |  +17.81  355 |  Texas A&M
 526  Leonardo Marangon         =  +1.47      123  |   +0.69  820 |   +0.78  612 |  +12.81  614 |  Providence
 527  Teodor Simic              =  +1.47      117  |   +0.39 1115 |   +1.08  371 |  +11.90  679 |  UT Arlington
 528  Thierry Darlan            =  +1.47      159  |   +1.90  118 |   -0.44 2154 |   +8.11  919 |  Santa Clara
 529  Chadlyn Traylor           =  +1.47      169  |   +1.07  498 |   +0.40 1046 |  +15.76  443 |  Wright St.
 530  TreVaun Clark             =  +1.47       92  |   +0.38 1125 |   +1.09  367 |  +11.27  714 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Lase Olalere              =  +1.46      134  |   -0.08 1700 |   +1.54  155 |   +0.59 1466 |  Charleston So.
 532  Zach Bleshoy              =  +1.46      159  |   +1.55  238 |   -0.09 1687 |   +5.01 1118 |  Chattanooga
 533  CJ Beaumont               =  +1.46       76  |   +0.40 1108 |   +1.06  380 |  +16.36  412 |  Kennesaw St.
 534  Jeremiah Jones            =  +1.46      107  |   +0.71  799 |   +0.75  642 |  +15.06  470 |  Lamar University
 535  Trevan Leonhardt          =  +1.46      133  |   +1.95  101 |   -0.50 2214 |  +25.00  127 |  Nebraska
 536  Mason Klabo               =  +1.46      148  |   +1.92  113 |   -0.46 2184 |   +2.12 1353 |  Illinois St.
 537  Timothy Bollin            =  +1.46      160  |   +0.05 1546 |   +1.40  204 |   +4.49 1155 |  Brown
 538  Zacch Wiggins             =  +1.45      189  |   +1.09  479 |   +0.36 1086 |   +9.14  858 |  Old Dominion
 539  Davante Hackett           =  +1.45      108  |   +1.14  451 |   +0.32 1149 |  +16.25  417 |  Tennessee Tech
 540  Cooper Bowser             =  +1.45      177  |   -0.28 1926 |   +1.74  111 |  +14.88  481 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Darrel Yepdo              =  +1.45      145  |   +1.48  277 |   -0.03 1608 |   +5.45 1085 |  Vermont
 542  Jayden Harris             =  +1.44      141  |   +0.74  764 |   +0.71  691 |   +5.67 1070 |  UMass Lowell
 543  Gallagher Placide         =  +1.44      137  |   +0.60  918 |   +0.85  554 |  +18.90  311 |  Wake Forest
 544  Andrea Holden             =  +1.44      180  |   +0.31 1218 |   +1.13  335 |  +12.30  652 |  Wright St.
 545  Eric Michaels             =  +1.44      102  |   +0.72  786 |   +0.72  675 |   +6.16 1034 |  American
 546  Kolton Mitchell           =  +1.44      155  |   +1.35  340 |   +0.09 1437 |   +8.71  888 |  Ohio
 547  Cedric Taylor III         =  +1.43      199  |   +0.16 1415 |   +1.28  257 |   +3.61 1235 |  Howard
 548  Trent Egbiremolen         =  +1.43      253  |   +1.50  267 |   -0.06 1651 |   +4.85 1123 |  Siena
 549  Dominick Stewart          =  +1.43      199  |   +0.83  680 |   +0.60  803 |   +5.96 1049 |  Richmond
 550  M.J. Wardlow              =  +1.43       67  |   +0.89  619 |   +0.54  870 |  +17.01  387 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Dylan Darling             =  +1.42      183  |   -0.32 1976 |   +1.75  105 |  +17.02  386 |  Grand Canyon
 552  Will Felton               =  +1.42      117  |   +0.19 1363 |   +1.23  279 |   +6.18 1032 |  N.C. A&T
 553  Derwin Hodge              =  +1.42       78  |   +0.89  622 |   +0.53  881 |   +6.80  984 |  South Carolina St.
 554  Jefferson McLamb          =  +1.42      134  |   +0.17 1387 |   +1.25  275 |   -1.50 1657 |  Charleston So.
 555  Brandon Fussell           =  +1.42       68  |   +0.58  941 |   +0.84  559 |  +12.87  606 |  Samford
 556  Riccardo Greppi           =  +1.42      124  |   -0.13 1766 |   +1.55  151 |   -0.33 1556 |  Sam Houston
 557  Jonovan Wilkinson         =  +1.42      156  |   +1.74  170 |   -0.33 2020 |   +7.04  969 |  St. Thomas (MN)
 558  Brock Harding             =  +1.41      251  |   +1.26  384 |   +0.15 1357 |  +12.28  655 |  TCU
 559  Justin Begg               =  +1.41      171  |   +0.90  611 |   +0.51  902 |   -2.44 1736 |  Sam Houston
 560  Baraka Okojie             =  +1.41      201  |   +0.09 1499 |   +1.32  233 |  +16.75  399 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Seven Spurlock            =  +1.41       57  |   +1.17  432 |   +0.24 1241 |  +19.74  281 |  Oregon
 562  Tahj Staveskie            =  +1.41      181  |   -0.07 1699 |   +1.48  170 |   +8.18  913 |  Akron
 563  Jakub Nečas               =  +1.41      175  |   +1.23  405 |   +0.18 1318 |  +18.47  326 |  South Carolina
 564  Luca Vincini              =  +1.41      101  |   +0.19 1368 |   +1.22  286 |  +17.09  380 |  San Diego St.
 565  Jaland Lowe               =  +1.41      244  |   +1.29  361 |   +0.11 1405 |  +14.51  507 |  Georgetown
 566  Ben Defty                 =  +1.40      112  |   +0.57  948 |   +0.83  566 |  +20.88  238 |  Arizona St.
 567  Luka Toews                =  +1.40      159  |   +0.57  950 |   +0.83  571 |  +11.29  713 |  Furman
 568  Ted Neal                  =  +1.40      109  |   +0.25 1298 |   +1.15  325 |   +8.79  881 |  App State
 569  Matas Deniusas            =  +1.40      162  |   +1.05  511 |   +0.35 1108 |  +19.25  295 |  Rhode Island
 570  Brewer Carruth            =  +1.40       91  |   -0.54 2227 |   +1.93   62 |   +6.61 1002 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Quel'Ron House            =  +1.39      111  |   +1.19  422 |   +0.21 1275 |  +21.69  214 |  Texas St.
 572  Joaquim Boumtje Boumtje   =  +1.39      176  |   +0.08 1513 |   +1.31  237 |  +14.31  519 |  Duke
 573  KJ LaMonte                =  +1.39      149  |   +1.16  439 |   +0.23 1246 |   -1.82 1687 |  Mercer
 574  Khadim Mboup              =  +1.39      140  |   +0.22 1326 |   +1.17  315 |  +16.36  414 |  BYU
 575  Isaiah Sutherland         =  +1.39      117  |   +1.31  356 |   +0.08 1447 |   -2.88 1768 |  Green Bay
 576  Trent Perry               =  +1.39      188  |   -0.42 2095 |   +1.81   88 |  +23.12  176 |  UCLA
 577  Giannos Xanthopoulos      =  +1.39       78  |   -0.04 1661 |   +1.42  197 |   +6.95  972 |  New Hampshire
 578  Luigi Suigo               =  +1.39      148  |   +0.86  655 |   +0.53  877 |  +15.56  446 |  Villanova
 579  Gicarri Harris            =  +1.39      177  |   +1.15  448 |   +0.24 1240 |  +12.15  665 |  Purdue
 580  Yonatan Levy              =  +1.38      141  |   +0.80  706 |   +0.58  824 |   +5.58 1076 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Justin Ray                =  +1.37      168  |   +1.80  152 |   -0.43 2145 |  +15.00  473 |  Wake Forest
 582  Jayson Petty              =  +1.37      138  |   +0.27 1272 |   +1.10  356 |   -0.27 1550 |  Central Mich.
 583  Colin Hardrick            =  +1.37      117  |   +0.97  567 |   +0.41 1038 |   +3.82 1213 |  NIU
 584  Fred Payne                =  +1.37      156  |   +2.42   49 |   -1.05 2724 |  +10.69  751 |  Oregon
 585  Jaydon Young              =  +1.37       88  |   +0.21 1349 |   +1.16  318 |  +23.64  158 |  North Carolina
 586  Deshaun Jackson Jr.       =  +1.37      157  |   +0.59  925 |   +0.78  614 |   -0.96 1613 |  South Carolina St.
 587  Jalen Pitre               =  +1.37       64  |   +0.67  844 |   +0.70  696 |   +3.74 1218 |  Buffalo
 588  Dillon Battie             =  +1.36      144  |   +1.53  253 |   -0.17 1813 |  +11.05  727 |  Wichita St.
 589  Parker Robinson           =  +1.36       85  |   +0.57  952 |   +0.79  603 |  +28.32   72 |  Oklahoma St.
 590  Jaquay Randolph           =  +1.36      208  |   +0.79  711 |   +0.57  834 |   -5.40 1946 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  PJ Haggerty               =  +1.35      220  |   -0.09 1709 |   +1.44  185 |  +14.90  480 |  Texas A&M
 592  Chaz Watson               =  +1.35      151  |   +0.43 1065 |   +0.92  486 |   +7.32  957 |  Arkansas St.
 593  Corey Stephenson          =  +1.35      174  |   -0.41 2071 |   +1.76  104 |  +18.90  310 |  Ole Miss
 594  Teagan Moore              =  +1.35      155  |   -0.02 1640 |   +1.37  215 |   +5.95 1050 |  Western Ky.
 595  Chris Loofe               =  +1.35      148  |   +0.60  910 |   +0.75  644 |   +9.24  845 |  Tulsa
 596  Ronald Jessamy            =  +1.35       76  |   +1.29  360 |   +0.06 1486 |  +25.77  110 |  Texas St.
 597  Tom House                 =  +1.35      184  |   +1.10  475 |   +0.25 1228 |  +10.19  789 |  Furman
 598  Dominik Robinson          =  +1.35       89  |   +1.38  319 |   -0.03 1614 |  +10.04  797 |  Washington St.
 599  Bryce Lindsay             =  +1.34      168  |   +0.95  575 |   +0.39 1061 |  +17.68  361 |  Indiana
 600  Kahmare Holmes            =  +1.34      109  |   +0.68  833 |   +0.66  736 |  +21.61  217 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Marley Zeller             =  +1.34       73  |   +0.47 1028 |   +0.87  535 |   +4.97 1120 |  Cal St. Fullerton
 602  BJ Ward                   =  +1.34      160  |   +0.61  903 |   +0.73  667 |   +1.84 1371 |  ETSU
 603  Braeden Carrington        =  +1.33      190  |   +0.65  860 |   +0.68  713 |  +14.69  493 |  Wisconsin
 604  Alex Samodurov            =  +1.33       73  |   +0.38 1133 |   +0.95  460 |  +25.59  116 |  North Carolina
 605  Rakim Chaney              =  +1.32      162  |   +0.76  740 |   +0.56  837 |   +5.38 1089 |  Valparaiso
 606  Shane Pendergrass         =  +1.32      107  |   +0.61  896 |   +0.71  685 |  +19.39  286 |  George Mason
 607  Omari Witherspoon         =  +1.32      147  |   -0.10 1730 |   +1.43  195 |  +15.26  458 |  George Washington
 608  Nolan Minessale           =  +1.32      117  |   -0.19 1823 |   +1.51  167 |  +16.75  400 |  Marquette
 609  Tyshawn Archie            =  +1.32       89  |   +0.76  737 |   +0.56  841 |  +27.61   82 |  Texas A&M
 610  Bruno Alocen              =  +1.32       92  |   +0.34 1178 |   +0.98  442 |   +9.14  860 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Sam Hughes                =  +1.32      229  |   +1.11  465 |   +0.20 1282 |   +5.13 1110 |  Boston U.
 612  Willie Piggott Jr         =  +1.32       66  |   +0.37 1140 |   +0.94  466 |   +9.21  851 |  Troy
 613  James Scott               =  +1.31      190  |   +1.59  224 |   -0.27 1950 |  +12.63  623 |  Georgia
 614  Josh Irving               =  +1.31      104  |   +0.11 1467 |   +1.20  298 |  +20.86  241 |  Texas A&M
 615  Kamari Jones              =  +1.31       97  |   +0.25 1295 |   +1.06  384 |   +2.03 1359 |  LIU
 616  Darren Buchanan Jr.       =  +1.31      172  |   +1.29  364 |   +0.02 1536 |  +14.59  499 |  Rutgers
 617  Michael Zanoni            =  +1.30      227  |   +0.87  645 |   +0.44  997 |   +1.67 1385 |  Penn
 618  Troy Plumtree             =  +1.30       66  |   +1.59  226 |   -0.28 1961 |   +6.52 1009 |  Cal Poly
 619  Jake Davis                =  +1.30       76  |   -0.66 2370 |   +1.97   56 |   +3.16 1260 |  Cal Poly
 620  Ahmad Nowell              =  +1.30      153  |   +1.11  468 |   +0.19 1304 |   +9.06  865 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Salim London              =  +1.30      215  |   +0.63  884 |   +0.67  730 |   +6.36 1015 |  UAB
 622  Ryan Burbach              =  +1.29       94  |   -0.00 1618 |   +1.30  247 |   +6.84  981 |  Cornell
 623  Isaiah Johnson-Arigu      =  +1.29      175  |   +2.46   43 |   -1.16 2794 |   -2.52 1746 |  UNI
 624  Legend Smiley             =  +1.29      217  |   +1.91  116 |   -0.62 2357 |  +18.89  312 |  Oregon St.
 625  Talis Soulhac             =  +1.29      158  |   +0.41 1098 |   +0.88  516 |  +18.96  305 |  Murray St.
 626  Isaac Davis               =  +1.29      133  |   +1.17  434 |   +0.12 1397 |   +6.10 1038 |  Utah Valley
 627  Jamier Jones              =  +1.29      145  |   +0.41 1086 |   +0.87  531 |  +23.90  149 |  Missouri
 628  Sekou Konneh              =  +1.28      120  |   +0.85  660 |   +0.43 1006 |  +14.80  487 |  San Diego
 629  Moustapha Thiam           =  +1.28      143  |   +0.73  775 |   +0.55  852 |   +4.08 1185 |  Michigan
 630  Aaron McBride             =  +1.28      164  |   +0.58  943 |   +0.71  686 |  +11.18  720 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Zvonimir Ivisic           =  +1.28       95  |   -0.12 1746 |   +1.40  205 |  +23.19  172 |  Illinois
 632  Kyler Theophile           =  +1.28      155  |   +0.94  584 |   +0.34 1115 |   +6.97  971 |  Kennesaw St.
 633  Billy Smith               =  +1.28      142  |   +1.15  443 |   +0.13 1391 |   +6.67  998 |  IU Indy
 634  Elisee Assui              =  +1.28      132  |   +0.47 1026 |   +0.80  592 |  +21.95  202 |  Florida St.
 635  Lefteris Liotopoulos      =  +1.27      115  |   +0.49 1014 |   +0.78  611 |  +21.83  208 |  St. John's (NY)
 636  Jalen Haralson            =  +1.27       96  |   +0.40 1110 |   +0.88  525 |  +20.31  260 |  Tennessee
 637  Bradley Floyd             =  +1.27       64  |   -0.24 1875 |   +1.51  166 |   +7.76  939 |  Austin Peay
 638  Alex Wilkins              =  +1.27      157  |   +1.25  387 |   +0.02 1534 |   +9.88  808 |  Kentucky
 639  Michael Cooper            =  +1.27      157  |   +0.40 1100 |   +0.87  533 |  +12.23  660 |  California
 640  Jay Tyler                 =  +1.27      137  |   +0.53  980 |   +0.74  649 |   +9.66  822 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Jake Wilkins              =  +1.27      134  |   +1.01  538 |   +0.26 1209 |  +14.50  508 |  California
 642  Jalen Cox                 =  +1.27       93  |   -0.07 1694 |   +1.34  226 |  +27.08   93 |  Southern California
 643  Roman Domon               =  +1.27      242  |   +0.77  734 |   +0.50  920 |  +16.62  404 |  Murray St.
 644  Michael Phillips II       =  +1.27       81  |   +0.45 1049 |   +0.82  576 |  +22.90  180 |  Marquette
 645  Elzie Harrington          =  +1.27      200  |   +0.64  866 |   +0.62  772 |  +12.44  635 |  San Diego St.
 646  Justin Neely              =  +1.26      133  |   +1.62  216 |   -0.36 2070 |   +7.94  926 |  Colorado
 647  Trevor Mullin             =  +1.26      249  |   +1.50  262 |   -0.24 1891 |   -1.81 1686 |  Yale
 648  Tunde Vahlberg Fasasi     =  +1.26      156  |   +1.19  421 |   +0.08 1458 |  +15.29  456 |  New Mexico
 649  Miro Little               =  +1.26       88  |   +0.93  592 |   +0.33 1132 |  +18.94  307 |  UC Santa Barbara
 650  Isaiah Henry              =  +1.25      194  |   +1.13  454 |   +0.12 1396 |   -4.33 1875 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Parker Gerrits            =  +1.25      141  |   +0.20 1353 |   +1.05  390 |  +11.89  681 |  Wyoming
 652  Isaiah Mbeng              =  +1.25      144  |   +0.77  729 |   +0.48  952 |   +4.33 1163 |  Elon
 653  Ronnie Harrison           =  +1.25      100  |   +0.72  788 |   +0.53  876 |   +7.36  953 |  Washington St.
 654  Dorian Grosber            =  +1.25      253  |   +1.56  235 |   -0.31 1999 |   -3.79 1834 |  Northeastern
 655  Brady Dunlap              =  +1.25      116  |   +0.06 1533 |   +1.19  301 |  +15.84  435 |  Georgia
 656  Jack Graham               =  +1.25      176  |   +0.60  917 |   +0.65  753 |   +4.81 1130 |  Marist
 657  Mekai Johnson             =  +1.24       70  |   +0.08 1516 |   +1.17  316 |  +14.81  484 |  Saint Joseph's
 658  Tomislav Buljan           =  +1.24      150  |   +1.06  499 |   +0.18 1323 |  +12.50  629 |  Maryland
 659  Drayton Jones             =  +1.24      161  |   +0.90  616 |   +0.35 1112 |  +13.65  567 |  Butler
 660  Jordan Ross               =  +1.24      148  |   +0.88  636 |   +0.36 1092 |  +12.78  616 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  LaDricus Pittman          =  +1.24      159  |   +1.18  428 |   +0.06 1477 |   +3.84 1211 |  Drexel
 662  Cade Norris               =  +1.24      169  |   +1.20  415 |   +0.04 1511 |   +3.78 1215 |  Samford
 663  Luke Moore                =  +1.24      169  |   +0.42 1080 |   +0.82  579 |   -1.00 1620 |  Central Ark.
 664  Rolyns Aligbe             =  +1.24      117  |   -0.55 2235 |   +1.78   98 |  +19.23  296 |  Xavier
 665  Sergej Macura             =  +1.23       73  |   +0.75  757 |   +0.49  929 |  +32.04   25 |  UCLA
 666  Maki Johnson              =  +1.23       91  |   +1.24  398 |   -0.01 1574 |   +8.37  902 |  ETSU
 667  C.J. Cox                  =  +1.23      222  |   +1.73  172 |   -0.51 2224 |  +10.40  778 |  Purdue
 668  Noah Lewis                =  +1.22       96  |   +0.75  754 |   +0.48  954 |  +14.10  533 |  Wright St.
 669  Jaxon Johnson             =  +1.22       93  |   +0.23 1316 |   +0.99  431 |  +11.59  694 |  Utah
 670  Dylan Williamson          =  +1.22      201  |   +0.27 1264 |   +0.94  469 |  +17.15  377 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Ilia Ermakov              =  +1.21      211  |   +1.15  445 |   +0.06 1479 |  +13.99  538 |  St. Bonaventure
 672  Donovan Criss             =  +1.21      123  |   +0.33 1203 |   +0.88  515 |  +15.90  433 |  UTEP
 673  Ruben Dominguez           =  +1.21      119  |   -1.11 2732 |   +2.32   22 |  +21.04  235 |  Xavier
 674  Gabriel Pozzato           =  +1.20      116  |   +0.76  736 |   +0.44  993 |  +20.11  268 |  Xavier
 675  Desmond Kent Jr.          =  +1.20      107  |   +0.87  646 |   +0.34 1128 |   -5.46 1953 |  A&M-Corpus Christi
 676  A'lahn Sumler             =  +1.20      249  |   +0.98  558 |   +0.22 1259 |  +14.40  514 |  Pittsburgh
 677  Tylen Riley               =  +1.20      141  |   +0.26 1280 |   +0.94  473 |  +14.75  489 |  Cincinnati
 678  Austin Swartz             =  +1.20      195  |   +0.69  821 |   +0.51  911 |  +11.92  678 |  Creighton
 679  Michael Marcus Jr.        =  +1.19       60  |   +0.59  926 |   +0.60  797 |  +25.32  120 |  George Mason
 680  Nik Khamenia              =  +1.19       58  |   +0.05 1544 |   +1.14  331 |  +28.47   69 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Owen Freeman              =  +1.19       95  |   +1.36  331 |   -0.17 1816 |  +14.56  502 |  Auburn
 682  London Jemison            =  +1.19      145  |   +1.60  222 |   -0.41 2120 |  +16.87  394 |  Alabama
 683  Makhan Diouf              =  +1.18      111  |   -0.35 1998 |   +1.53  160 |   -3.58 1813 |  Lindenwood
 684  Michael Madueme           =  +1.18      124  |   -0.62 2318 |   +1.80   91 |  +14.61  497 |  Columbia
 685  Kobi Pearson              =  +1.18       68  |   +0.84  669 |   +0.34 1114 |  +15.40  451 |  SFA
 686  Justin Nordin             =  +1.18       81  |   +0.28 1255 |   +0.90  503 |   -0.01 1529 |  Navy
 687  Alonzo Dodd               =  +1.17      175  |   +1.32  349 |   -0.14 1773 |   -1.44 1651 |  East Texas A&M
 688  Emmanuel Okorafor         =  +1.17       71  |   +0.34 1179 |   +0.83  570 |  +14.13  531 |  Wichita St.
 689  Sam Alexis                =  +1.17      117  |   +0.24 1308 |   +0.93  476 |  +18.93  308 |  Indiana
 690  Sir Issac Herron          =  +1.17       78  |   +0.63  886 |   +0.54  864 |   +8.35  903 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Tamiel Green              =  +1.17       84  |   +1.79  155 |   -0.62 2353 |   -3.21 1788 |  Northern Ariz.
 692  Fedor Zugic               =  +1.17      188  |   +0.89  629 |   +0.28 1195 |   +8.59  895 |  Santa Clara
 693  Blake Nettles             =  +1.17       89  |   +0.45 1048 |   +0.72  681 |   -5.79 1983 |  Jackson St.
 694  Josh Ward                 =  +1.16      140  |   +0.79  710 |   +0.37 1076 |   -2.23 1723 |  Cal St. Fullerton
 695  CJ Luster                 =  +1.16      147  |   +1.37  328 |   -0.21 1850 |   +8.79  880 |  UNCW
 696  Lance Waddles             =  +1.16      230  |   +1.84  135 |   -0.68 2421 |   -1.71 1675 |  Campbell
 697  Sean Jones                =  +1.16      201  |   +0.08 1514 |   +1.08  374 |   +2.40 1329 |  Toledo
 698  Magoon Gwath              =  +1.16      112  |   +0.25 1297 |   +0.91  497 |  +18.17  338 |  DePaul
 699  Bubu Benjamin             =  +1.15      137  |   +0.63  875 |   +0.52  897 |  +10.44  773 |  Old Dominion
 700  Money Williams            =  +1.15      128  |   +1.42  308 |   -0.27 1939 |  +18.48  324 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Emmanuel Innocenti        =  +1.15       73  |   +1.13  458 |   +0.02 1522 |  +12.57  626 |  Arizona St.
 702  Jake Fiegen               =  +1.15      225  |   +0.04 1556 |   +1.11  351 |  +13.55  573 |  Villanova
 703  Tristan Beckford          =  +1.15      149  |   +1.43  302 |   -0.28 1952 |  +10.76  744 |  Bowling Green
 704  Corneilous Williams       =  +1.15      104  |   +2.30   63 |   -1.15 2785 |  +10.53  767 |  Memphis
 705  TJ Drain                  =  +1.15       79  |   +1.00  547 |   +0.15 1360 |   +9.90  806 |  Liberty
 706  Chris Davis Jr            =  +1.15      220  |   +1.24  395 |   -0.09 1682 |   +9.74  815 |  South Fla.
 707  Paulius Narvilas          =  +1.14      166  |   +0.47 1032 |   +0.68  722 |   +6.07 1041 |  VMI
 708  Vaughn Weems              =  +1.14      201  |   +0.35 1170 |   +0.79  601 |  +10.07  795 |  Nevada
 709  Curtis Givens III         =  +1.14       75  |   +0.12 1459 |   +1.02  409 |  +15.58  445 |  Ohio St.
 710  Acen Jimenez              =  +1.14       82  |   +0.67  845 |   +0.47  958 |   +9.34  836 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Cam Hutson                =  +1.14       98  |   +0.85  665 |   +0.29 1172 |  +12.36  647 |  Saint Louis
 712  Gus Yalden                =  +1.14       77  |   +0.33 1199 |   +0.81  589 |  +12.41  638 |  Vermont
 713  Chris Tadjo               =  +1.14      146  |   +0.04 1564 |   +1.10  360 |  +10.41  776 |  Santa Clara
 714  Hunter Harding            =  +1.14      103  |   +1.28  373 |   -0.14 1765 |   +1.55 1397 |  Elon
 715  Lenny Anigbata            =  +1.13      177  |   +1.08  485 |   +0.06 1485 |   +3.26 1257 |  Chattanooga
 716  Martin Kalu               =  +1.13      111  |   +1.06  506 |   +0.08 1452 |   +8.33  904 |  Col. of Charleston
 717  Cooper Schwieger          =  +1.13       93  |   +0.46 1042 |   +0.67  729 |  +24.17  141 |  Florida St.
 718  Gavin Gores               =  +1.13      126  |   +0.25 1299 |   +0.88  518 |  +11.66  691 |  Wyoming
 719  King Grace                =  +1.13      130  |   +1.25  389 |   -0.12 1736 |  +11.40  707 |  Mississippi St.
 720  Karim Rtail               =  +1.13      111  |   +1.81  150 |   -0.68 2415 |   +5.04 1117 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Ben Bradford              =  +1.13      165  |   +0.77  724 |   +0.35 1098 |   +6.53 1008 |  Col. of Charleston
 722  Andrija Jelavic           =  +1.13      163  |   +0.74  760 |   +0.38 1068 |  +11.09  725 |  Ohio St.
 723  Justin Román              =  +1.13      139  |   +0.48 1024 |   +0.65  750 |   +9.42  833 |  FIU
 724  Darrion Williams          =  +1.12      164  |   +0.48 1020 |   +0.64  758 |  +17.31  368 |  Texas Tech
 725  Ege Demir                 =  +1.12      108  |   +1.00  541 |   +0.12 1398 |   +9.34  837 |  Duquesne
 726  Rikus Schulte             =  +1.12      100  |   +0.73  779 |   +0.39 1056 |  +15.22  461 |  Fordham
 727  Karl Poom                 =  +1.12       89  |   +1.29  363 |   -0.17 1814 |   +1.96 1364 |  North Dakota St.
 728  Jimmy Oladokun Jr.        =  +1.12      170  |   -0.31 1959 |   +1.43  191 |   +4.02 1188 |  Rice
 729  Madison Durr              =  +1.12      143  |   +0.52  997 |   +0.60  800 |   -8.38 2169 |  Monmouth
 730  Trent Mosquera            =  +1.11      161  |   +0.73  778 |   +0.39 1066 |   +6.93  974 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Iyran Francis Jr.         =  +1.11      126  |   +0.71  802 |   +0.40 1041 |  +12.95  603 |  Louisiana Tech
 732  Ayden Evans               =  +1.11      117  |   -0.53 2213 |   +1.64  127 |   +0.57 1470 |  Maine
 733  James Brown               =  +1.11      161  |   +0.75  750 |   +0.35 1097 |   +3.32 1253 |  Howard
 734  Kayde Dotson              =  +1.10       64  |   +0.37 1136 |   +0.73  663 |   +7.69  942 |  UC San Diego
 735  Bubz Alvarez              =  +1.10       95  |   -0.41 2072 |   +1.51  165 |  +11.38  708 |  Houston Christian
 736  Trap Johnson              =  +1.10      186  |   -0.04 1666 |   +1.15  326 |   +4.53 1153 |  VMI
 737  T.O. Barrett              =  +1.10      117  |   -0.76 2467 |   +1.86   75 |  +20.86  239 |  Vanderbilt
 738  Jameel Morris             =  +1.10      121  |   +0.43 1063 |   +0.67  731 |   -7.61 2106 |  Bethune-Cookman
 739  Luke Ertel                =  +1.10      127  |   +0.69  814 |   +0.41 1037 |  +13.08  597 |  Purdue
 740  CJ Brown                  =  +1.10      171  |   +0.06 1531 |   +1.04  402 |  +13.12  595 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Sebastian Rancik          =  +1.10      209  |   +1.43  297 |   -0.33 2029 |  +20.12  267 |  Florida St.
 742  Michael Mora              =  +1.10      137  |   +1.11  469 |   -0.01 1585 |  +10.48  770 |  Wyoming
 743  Xavier Amos               =  +1.09       91  |   +0.09 1490 |   +1.00  426 |  +11.05  728 |  Loyola Chicago
 744  Tyler Johnson             =  +1.09      146  |   +0.37 1143 |   +0.72  673 |  +17.06  382 |  Virginia Tech
 745  Filip Petkovski           =  +1.09      154  |   +0.95  577 |   +0.14 1375 |   +4.31 1168 |  UT Martin
 746  Derin Saran               =  +1.09      206  |   +1.87  127 |   -0.78 2509 |   +5.50 1081 |  Richmond
 747  Ismaila Diagne            =  +1.09      151  |   +0.89  621 |   +0.19 1301 |   +8.21  911 |  San Francisco
 748  Dallas Gardner            =  +1.09      268  |   +0.35 1171 |   +0.74  658 |   +1.57 1395 |  Ga. Southern
 749  Jazz Gardner              =  +1.08      111  |   -0.03 1653 |   +1.12  342 |  +18.82  316 |  Saint Mary's (CA)
 750  Hudson Greer              =  +1.08      140  |   +0.40 1104 |   +0.68  711 |  +13.11  596 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Davion Hill               =  +1.08      135  |   +1.04  518 |   +0.04 1504 |  +12.68  620 |  San Diego
 752  Ishan Sharma              =  +1.08      206  |   +0.24 1307 |   +0.84  556 |   +7.59  945 |  Saint Louis
 753  Anton Bonke               =  +1.08       80  |   +0.64  871 |   +0.44  988 |  +20.30  261 |  Michigan St.
 754  Conrad Luczynski          =  +1.08      131  |   +0.63  879 |   +0.45  984 |   -2.28 1725 |  Central Mich.
 755  Landen Joseph             =  +1.08      152  |   +0.28 1250 |   +0.80  597 |  +10.52  768 |  Dayton
 756  Chris Riddle              =  +1.08       86  |   +1.11  470 |   -0.03 1606 |   +2.22 1342 |  Toledo
 757  Ven-Allen Lubin           =  +1.08      196  |   +0.42 1079 |   +0.66  743 |  +16.38  410 |  NC State
 758  Jordan Pyke               =  +1.08      171  |   +0.82  690 |   +0.26 1216 |   +8.87  876 |  Arkansas St.
 759  Chandler Jackson          =  +1.08      138  |   +0.95  578 |   +0.13 1392 |   -7.54 2097 |  Milwaukee
 760  Collin O'Connor           =  +1.08      110  |   +0.77  728 |   +0.30 1163 |   +4.48 1157 |  Stony Brook


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Nolan Groves              =  +1.08      119  |   -0.80 2522 |   +1.88   69 |  +19.05  302 |  Minnesota
 762  RJ Johnson                =  +1.08      173  |   +0.53  985 |   +0.55  854 |   +9.97  800 |  Mississippi St.
 763  Gediminas Alisas          =  +1.07      121  |   +1.05  510 |   +0.02 1531 |   +7.82  935 |  SFA
 764  Braden Pierce             =  +1.07      104  |   -0.16 1793 |   +1.23  281 |   +9.24  846 |  Col. of Charleston
 765  Logan Imes                =  +1.06      147  |   +0.20 1359 |   +0.86  538 |  +11.58  698 |  Notre Dame
 766  Elijah Fisher             =  +1.06      197  |   +0.82  684 |   +0.24 1243 |   +7.53  949 |  Seton Hall
 767  Adam Olsen                =  +1.06      172  |   +0.40 1109 |   +0.66  732 |  +10.74  747 |  Auburn
 768  Damien Mayo Jr.           =  +1.06      180  |   +1.42  305 |   -0.36 2074 |   +4.68 1142 |  Southern Ill.
 769  Chris Johnson             =  +1.06      179  |   +1.01  537 |   +0.04 1505 |  +18.51  322 |  Oregon St.
 770  Cooper Campbell           =  +1.06      181  |   +1.22  409 |   -0.16 1802 |   +4.53 1152 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Jaylen Harrell            =  +1.05      153  |   +1.86  130 |   -0.81 2532 |   +2.28 1338 |  Washington St.
 772  Abou Magassa              =  +1.05      111  |   +0.77  725 |   +0.28 1198 |   -1.76 1678 |  UNC Asheville
 773  Adrian Wooley             =  +1.05      178  |   +1.66  197 |   -0.61 2347 |   +8.98  871 |  Louisville
 774  Akir Souare               =  +1.05      106  |   +0.11 1462 |   +0.93  475 |  +19.37  288 |  Pittsburgh
 775  Malik Reneau              =  +1.05      122  |   +0.82  687 |   +0.23 1258 |  +18.87  313 |  Miami (FL)
 776  Mervedi Miteo             =  +1.05       75  |   +0.86  656 |   +0.19 1307 |  +20.67  247 |  Rutgers
 777  Justin Kirby              =  +1.04      144  |   +0.21 1345 |   +0.83  560 |  +10.64  758 |  Miami (OH)
 778  Miles Byrd                =  +1.04      242  |   -0.03 1657 |   +1.08  375 |   +8.75  884 |  Providence
 779  AJ Bates                  =  +1.04       92  |   -0.02 1636 |   +1.06  381 |  +25.71  112 |  Utah St.
 780  Brayden O'Connor          =  +1.04      211  |   -0.55 2234 |   +1.59  144 |  +15.12  467 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Elijah Price              =  +1.04      210  |   +0.44 1054 |   +0.60  808 |   +9.48  828 |  Nevada
 782  Mier Panoam               =  +1.04      220  |   +1.05  512 |   -0.01 1577 |   +4.86 1122 |  UT Arlington
 783  Ali Assran                =  +1.03       72  |   +0.11 1476 |   +0.93  479 |   +0.18 1505 |  Cal Poly
 784  Danny Carbuccia           =  +1.03      159  |   -0.68 2388 |   +1.71  116 |   +9.19  854 |  Massachusetts
 785  Jan Vide                  =  +1.03       64  |   +0.13 1449 |   +0.90  498 |  +25.80  109 |  Virginia
 786  Ari Fulton                =  +1.03      217  |   +0.54  970 |   +0.49  933 |  +13.57  572 |  St. Bonaventure
 787  Nick Dorn                 =  +1.03      156  |   +0.38 1132 |   +0.65  748 |  +21.27  227 |  Miami (FL)
 788  Ne'quan Brown             =  +1.03      114  |   +0.69  818 |   +0.34 1122 |   -3.81 1838 |  Green Bay
 789  Jalen Wilson              =  +1.03      100  |   -0.13 1767 |   +1.16  319 |   -0.75 1594 |  UNI
 790  Eric Mahaffey             =  +1.02      127  |   +0.72  792 |   +0.31 1158 |  +13.38  582 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Aden Holloway             =  +1.02      140  |   +0.77  732 |   +0.25 1222 |  +15.26  457 |  Alabama
 792  Eli Shetlar               =  +1.02       93  |   -0.03 1644 |   +1.04  393 |  +12.84  611 |  Drake
 793  Tyler Perkins             =  +1.02      216  |   -0.41 2079 |   +1.43  192 |  +12.40  641 |  Villanova
 794  Malick Kordel             =  +1.01      100  |   +0.19 1369 |   +0.82  574 |  +20.05  269 |  Minnesota
 795  Caleb Williams            =  +1.01      167  |   +0.84  667 |   +0.17 1330 |  +15.45  450 |  Georgetown
 796  Elyjah Freeman            =  +1.01      161  |   +0.80  708 |   +0.22 1266 |  +23.62  159 |  Texas
 797  Elijah Jones              =  +1.01      145  |   +0.44 1053 |   +0.56  836 |  +16.57  405 |  George Mason
 798  Garrett Johnson           =  +1.01      169  |   +1.37  329 |   -0.36 2071 |  +10.68  754 |  South Fla.
 799  George Natsvlishvili      =  +1.01      102  |   +0.24 1309 |   +0.77  625 |   +5.97 1048 |  Winthrop
 800  Vernon Collins Jr.        =  +1.00       81  |   +0.34 1180 |   +0.66  735 |   +1.48 1400 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Josiah Cunningham         =  +1.00      106  |   +0.20 1352 |   +0.80  593 |  +12.84  612 |  Columbia
 802  Phat Phat Brooks          =  +1.00      178  |   +1.31  353 |   -0.31 1994 |   -2.05 1704 |  Central Mich.
 803  Javan Simmons             =  +1.00      174  |   +0.78  721 |   +0.22 1262 |   +4.85 1124 |  Ohio
 804  Jeremy Foumena            =  +1.00      110  |   +0.37 1137 |   +0.62  775 |   +8.56  896 |  UNLV
 805  Langston Redfield         =  +0.99       60  |   +0.34 1190 |   +0.65  747 |   +7.87  932 |  UC Irvine
 806  Elliot Tulip              =  +0.98       67  |   +0.87  649 |   +0.12 1404 |   +5.28 1096 |  Southern Miss.
 807  Xavier McKinney           =  +0.98       91  |   +1.14  449 |   -0.16 1801 |   +1.65 1387 |  Cleveland St.
 808  Maruan Cicic              =  +0.98       71  |   +1.64  210 |   -0.66 2393 |   -2.52 1747 |  Green Bay
 809  Christopher Kirkpatrick   =  +0.98      138  |   +0.41 1096 |   +0.57  829 |   +6.58 1006 |  Princeton
 810  Tyler Behrend             =  +0.98      113  |   +0.62  892 |   +0.36 1087 |  +17.61  363 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Bailey Nunn               =  +0.98       83  |   +0.19 1373 |   +0.79  606 |   +0.59 1467 |  Cal St. Fullerton
 812  Mikah Ballew              =  +0.98      133  |   +0.89  627 |   +0.08 1442 |   -4.14 1861 |  CSUN
 813  Buddy Hammer Jr.          =  +0.98      109  |   -0.01 1621 |   +0.98  437 |   +8.81  879 |  Akron
 814  Tajh Ariza                =  +0.97       85  |   +0.14 1437 |   +0.83  564 |  +12.27  656 |  Oregon
 815  Paulius Murauskas         =  +0.97      248  |   +1.27  376 |   -0.30 1987 |  +12.71  618 |  Arizona St.
 816  Arne Osojnik              =  +0.97       75  |   -0.21 1850 |   +1.18  306 |   +2.19 1348 |  Northwestern St.
 817  Vice Zanki                =  +0.97       77  |   +0.68  839 |   +0.29 1173 |   +4.07 1187 |  La Salle
 818  Jean Aranguren            =  +0.97      143  |   +0.58  936 |   +0.39 1062 |  +13.51  575 |  George Washington
 819  Isaiah Watts              =  +0.97      167  |   +0.52  989 |   +0.44  989 |   +5.82 1059 |  UTSA
 820  Max Green                 =  +0.97      146  |   +0.36 1153 |   +0.61  794 |   +6.25 1025 |  Col. of Charleston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Lino Mark                 =  +0.96      192  |   +1.66  199 |   -0.69 2430 |  +12.46  633 |  Rutgers
 822  Dai Dai Ames              =  +0.96      147  |   +0.09 1501 |   +0.88  526 |  +14.72  492 |  Tennessee
 823  Parker Friedrichsen       =  +0.96       69  |   +0.24 1310 |   +0.73  669 |  +16.89  393 |  Washington
 824  Jay Rodgers               =  +0.96       70  |   +0.35 1167 |   +0.61  790 |  +18.00  348 |  Penn St.
 825  Caleb Williams            =  +0.96      127  |   +0.88  637 |   +0.08 1454 |  +11.20  719 |  Auburn
 826  Aleks Alston              =  +0.96      142  |   +0.26 1282 |   +0.70  698 |   +7.93  927 |  UAB
 827  Jahari Long               =  +0.96      174  |   -0.13 1758 |   +1.09  366 |  +10.59  763 |  Wichita St.
 828  Noah Taitz                =  +0.95      108  |   +0.03 1569 |   +0.92  490 |   -6.25 2017 |  Lindenwood
 829  Mekhi Mason               =  +0.95      233  |   +1.27  380 |   -0.32 2003 |   +7.91  929 |  San Jose St.
 830  Imanuel Zorgvol           =  +0.95       67  |   +0.27 1265 |   +0.68  721 |   +5.35 1092 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  TJ Power                  =  +0.95      226  |   +0.40 1112 |   +0.55  846 |   +0.01 1522 |  Penn
 832  Makaih Williams           =  +0.95      144  |   +0.39 1118 |   +0.56  839 |  +14.65  495 |  Grand Canyon
 833  Myles Blackley            =  +0.95      174  |   -0.92 2614 |   +1.87   72 |   +0.23 1499 |  New Hampshire
 834  Andrew Ball               =  +0.95      110  |   +0.60  912 |   +0.35 1109 |   +6.25 1028 |  Richmond
 835  RaSheed Jones             =  +0.95      114  |   +0.41 1095 |   +0.54  866 |  +16.37  411 |  Rutgers
 836  Tayshawn Comer            =  +0.94      158  |   -0.17 1808 |   +1.12  343 |   +9.73  817 |  Washington
 837  Jakub Szumert             =  +0.94      163  |   +0.22 1336 |   +0.73  665 |  +16.94  392 |  SMU
 838  Jaxson Thompson           =  +0.94      200  |   +0.86  651 |   +0.07 1463 |   +2.97 1279 |  Rice
 839  Justin Pippen             =  +0.94      189  |   +1.94  105 |   -1.00 2692 |   +9.71  818 |  Ohio St.
 840  Torey Alston              =  +0.93      179  |   +1.89  119 |   -0.96 2665 |   +6.67  999 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Chandler Watts            =  +0.93       96  |   +0.17 1383 |   +0.76  635 |   +0.53 1477 |  Southern Miss.
 842  Hamad Mousa               =  +0.93      161  |   +1.72  176 |   -0.79 2517 |   -6.48 2029 |  Cal Poly
 843  Devin Royal               =  +0.93      221  |   +0.17 1384 |   +0.75  636 |  +12.08  668 |  Villanova
 844  Bryce Heard               =  +0.93      162  |   +0.22 1339 |   +0.71  683 |  +10.90  737 |  Wichita St.
 845  Vuk Boskovic              =  +0.93      156  |   -0.28 1914 |   +1.20  295 |   -9.97 2295 |  Bethune-Cookman
 846  Tyler Mason               =  +0.93      116  |   +0.18 1374 |   +0.74  650 |   -7.26 2073 |  N.C. Central
 847  Robert Miller III         =  +0.92      123  |   +0.53  982 |   +0.39 1055 |  +20.90  237 |  Miami (FL)
 848  Wesley Yates III          =  +0.92       67  |   +0.53  981 |   +0.39 1058 |  +23.24  168 |  Washington
 849  Adrian Shackleton         =  +0.92      133  |   +0.28 1251 |   +0.64  762 |   -1.38 1646 |  Tarleton St.
 850  Seydina N'Diaye           =  +0.92      133  |   +0.01 1594 |   +0.90  500 |   +8.06  921 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  LA Pratt                  =  +0.92      210  |   +0.81  694 |   +0.10 1419 |   +7.24  963 |  Northwestern
 852  Ryan Moesch               =  +0.91      194  |   +0.33 1191 |   +0.58  826 |   +9.93  802 |  Syracuse
 853  Amon Dörries              =  +0.91      178  |   +1.95  104 |   -1.03 2710 |   +5.84 1058 |  Richmond
 854  Jamari Phillips           =  +0.91      122  |   -0.01 1626 |   +0.92  489 |   +4.53 1151 |  Washington St.
 855  Jaden Brown               =  +0.91       68  |   -0.39 2053 |   +1.30  246 |   +5.11 1113 |  Fairfield
 856  Jeremiah Jackson          =  +0.91      208  |   +1.07  495 |   -0.16 1793 |   +3.04 1267 |  Southern Ill.
 857  EJ Walker                 =  +0.91       99  |   +0.30 1231 |   +0.61  786 |   +8.88  874 |  Western Ky.
 858  Gavin Placide             =  +0.91      198  |   +0.29 1242 |   +0.62  782 |  +12.30  653 |  Wake Forest
 859  Tristan Hankins           =  +0.91      222  |   +0.81  697 |   +0.10 1428 |   +4.36 1162 |  UT Arlington
 860  Jacob Bannarbie           =  +0.90      168  |   +0.36 1156 |   +0.54  858 |   +9.02  867 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Jayden Pretty             =  +0.90       93  |   +0.09 1498 |   +0.81  585 |   +0.43 1487 |  South Carolina St.
 862  Aiden Argabright          =  +0.90      201  |   +0.14 1432 |   +0.76  631 |   +5.22 1101 |  Richmond
 863  Aidan Rice                =  +0.90      112  |   +0.37 1146 |   +0.54  869 |   +1.77 1376 |  UC Riverside
 864  Ethan Kizer               =  +0.90       88  |   +0.32 1214 |   +0.59  820 |   +8.74  886 |  South Dakota
 865  Sam Orme                  =  +0.90      107  |   +0.13 1445 |   +0.77  627 |  +21.39  226 |  Nebraska
 866  Beckett Currie            =  +0.90      154  |   +0.61  897 |   +0.28 1187 |   -5.77 1982 |  Lafayette
 867  Elijah Crawford           =  +0.90      198  |   +0.28 1259 |   +0.62  779 |  +12.93  604 |  Villanova
 868  Semaj Stampley            =  +0.90       86  |   +1.69  185 |   -0.80 2521 |  +10.13  793 |  South Dakota St.
 869  Jaelyn Lee                =  +0.89       74  |   +0.10 1487 |   +0.79  605 |   -8.59 2188 |  Prairie View
 870  Augustus Gerhart          =  +0.89      109  |   +0.06 1528 |   +0.83  573 |   +1.48 1402 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Damarien Yates            =  +0.89       76  |   +0.07 1522 |   +0.82  575 |   -1.59 1665 |  North Ala.
 872  Cameron Jackson           =  +0.89       77  |   +0.86  652 |   +0.03 1519 |   -2.71 1758 |  Radford
 873  Jeremiah Davis            =  +0.89      157  |   +1.84  140 |   -0.95 2654 |   -0.47 1571 |  Montana St.
 874  Nick Allen                =  +0.88       64  |   +0.71  801 |   +0.18 1324 |   +5.43 1086 |  Illinois St.
 875  Adriel Nyorha             =  +0.88      212  |   +0.36 1147 |   +0.52  892 |   +6.79  986 |  Pacific
 876  Luke Rasmussen            =  +0.88      167  |   +0.04 1558 |   +0.84  555 |   +3.35 1251 |  Marshall
 877  Samuel Hincapie           =  +0.88      195  |   +0.60  906 |   +0.28 1194 |   +1.72 1379 |  North Dakota
 878  Isaiah Barganier          =  +0.88       78  |   +0.07 1523 |   +0.81  587 |   -7.17 2068 |  Alabama St.
 879  KC Ibekwe                 =  +0.88      106  |   -0.42 2089 |   +1.30  244 |   -4.17 1862 |  Portland St.
 880  Davion Thompson           =  +0.88      178  |   +1.03  524 |   -0.15 1784 |  +12.57  627 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Christian Martin          =  +0.88       58  |   +0.72  787 |   +0.16 1348 |  +13.79  555 |  Massachusetts
 882  Ernas Valauskas           =  +0.88       79  |   +0.38 1126 |   +0.50  921 |   +8.14  917 |  Dartmouth
 883  Drae Vasser               =  +0.88       80  |   +0.39 1116 |   +0.49  936 |   +3.98 1196 |  Eastern Ky.
 884  Sebastian Wilkins         =  +0.88      124  |   +0.17 1391 |   +0.71  687 |  +14.54  504 |  Duke
 885  Keyshuan Tillery          =  +0.88      225  |   +0.56  959 |   +0.32 1153 |   +5.30 1094 |  Charlotte
 886  Davion Hannah             =  +0.87       95  |   -0.02 1630 |   +0.89  509 |  +20.64  248 |  South Carolina
 887  Dax Hall                  =  +0.86      119  |   +1.84  138 |   -0.97 2677 |  +15.82  438 |  New Mexico
 888  Sheridan Sharp            =  +0.86      173  |   -0.67 2371 |   +1.53  161 |   -3.70 1824 |  Nicholls
 889  Joel Foxwell              =  +0.86      236  |   +0.97  565 |   -0.11 1711 |  +12.46  631 |  Arizona St.
 890  Emondrek Erkins-Ford      =  +0.86      102  |   +0.56  957 |   +0.30 1168 |   +7.39  952 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Caden Symons              =  +0.86      167  |   +0.25 1290 |   +0.61  793 |   -0.45 1569 |  Evansville
 892  Luke Gray                 =  +0.86      149  |   +0.42 1084 |   +0.44  990 |   -3.34 1795 |  Oral Roberts
 893  Nate Pickens              =  +0.86      137  |   +0.34 1185 |   +0.52  894 |  +14.75  491 |  BYU
 894  Jimmie Williams           =  +0.86      136  |   +0.53  984 |   +0.33 1138 |  +11.41  706 |  Ohio St.
 895  Kaden Tate                =  +0.86      123  |   -0.51 2189 |   +1.36  216 |   +0.02 1520 |  North Dakota St.
 896  Gregory Dunson Jr         =  +0.85       74  |   +0.51 1004 |   +0.34 1113 |  +10.76  745 |  Colorado St.
 897  Nikola Dzepina            =  +0.85      171  |   +0.90  610 |   -0.05 1632 |   +9.02  868 |  Washington
 898  Jojo McIver               =  +0.85      142  |   -0.22 1857 |   +1.07  379 |   +5.72 1065 |  Colorado St.
 899  Tai Turnage               =  +0.85      125  |   +0.96  574 |   -0.11 1718 |   +0.44 1485 |  Quinnipiac
 900  Jamari McDowell           =  +0.85      137  |   +0.89  624 |   -0.05 1627 |  +13.59  569 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Jaxson Bell               =  +0.85       57  |   +0.33 1200 |   +0.52  898 |   +9.92  803 |  Furman
 902  Taylor Bol Bowen          =  +0.85      101  |   +0.87  648 |   -0.02 1600 |  +12.40  642 |  Oregon
 903  Max Majerle               =  +0.84      125  |   +1.97   99 |   -1.12 2767 |   -8.16 2145 |  Northern Ariz.
 904  LJ Hackman                =  +0.84      120  |   +0.76  741 |   +0.08 1443 |   +5.37 1090 |  Western Ky.
 905  Luke Wilson               =  +0.84      156  |   +0.24 1314 |   +0.61  792 |  +10.24  787 |  Syracuse
 906  Naithan George            =  +0.84      246  |   +0.10 1481 |   +0.74  653 |  +14.49  509 |  Pittsburgh
 907  Cameron Lomax             =  +0.84       72  |   +0.93  588 |   -0.09 1685 |  +19.02  303 |  SMU
 908  Christian Jones           =  +0.84      147  |   +0.16 1409 |   +0.68  720 |  +15.52  447 |  Murray St.
 909  Jahnathan Lamothe         =  +0.83      116  |   +0.19 1364 |   +0.64  759 |   +7.60  944 |  UNCW
 910  Zach Halligan             =  +0.83      130  |   -0.23 1871 |   +1.07  378 |   +7.73  940 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Billy White III           =  +0.83      162  |   +1.51  260 |   -0.68 2420 |  +10.96  734 |  SMU
 912  Dennis Parker, Jr.        =  +0.83      106  |   +1.44  294 |   -0.61 2337 |  +11.81  686 |  Kansas
 913  Will Garlock              =  +0.83       99  |   +0.14 1434 |   +0.69  709 |  +13.77  557 |  Wisconsin
 914  CJ Jones                  =  +0.83      165  |   -0.31 1962 |   +1.14  330 |   +7.29  958 |  Pacific
 915  Lazar Djokovic            =  +0.83      202  |   +0.22 1331 |   +0.61  791 |   +6.30 1021 |  VCU
 916  Qayden Samuels            =  +0.83      133  |   +1.11  463 |   -0.29 1970 |  +15.22  462 |  Alabama
 917  Ethan Sabec               =  +0.83       64  |   -0.16 1791 |   +0.98  438 |  +10.14  792 |  Princeton
 918  Anthony Isaac Jr.         =  +0.82      116  |   +0.09 1500 |   +0.74  660 |   +0.00 1523 |  Purdue Fort Wayne
 919  Barrington Hargress       =  +0.82      231  |   +0.21 1351 |   +0.62  780 |   +2.60 1310 |  Colorado
 920  Jean Lafleur              =  +0.82       71  |   +0.12 1451 |   +0.70  700 |   -9.58 2266 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Brandon Lee               =  +0.82      149  |   +1.05  513 |   -0.23 1870 |   +8.01  923 |  James Madison
 922  Aleksas Bieliauskas       =  +0.82      169  |   -0.01 1623 |   +0.83  572 |  +14.18  527 |  South Carolina
 923  Jalen Jackson             =  +0.82      234  |   +1.07  492 |   -0.26 1923 |  +10.02  798 |  Butler
 924  Panagiotis Pagonis        =  +0.81      171  |   +0.61  895 |   +0.19 1297 |   +2.05 1356 |  Drexel
 925  Elijah Moore              =  +0.81      104  |   +1.06  502 |   -0.25 1920 |   -2.04 1703 |  McNeese
 926  Rashaad Davis             =  +0.80      178  |   +0.84  673 |   -0.03 1616 |   -9.51 2258 |  Southern Utah
 927  Bryce Cofield             =  +0.80      160  |   +0.83  682 |   -0.03 1603 |   +3.29 1256 |  CSU Bakersfield
 928  Aidan Cammann             =  +0.80      119  |   +0.66  855 |   +0.15 1366 |  +13.05  599 |  Stanford
 929  Harry Bates               =  +0.80       75  |   -0.50 2177 |   +1.30  243 |   -5.19 1932 |  Denver
 930  Chance Westry             =  +0.80      123  |   +0.20 1357 |   +0.60  798 |  +16.31  415 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Reese Miller              =  +0.80      194  |   -0.31 1963 |   +1.11  344 |  +11.76  687 |  UTEP
 932  Akai Fleming              =  +0.80       66  |   +1.09  483 |   -0.29 1968 |  +19.88  273 |  Cincinnati
 933  Josiah Parker             =  +0.80      120  |   +0.87  643 |   -0.07 1657 |  +14.46  512 |  Georgetown
 934  Rueben Chinyelu           =  +0.79      184  |   +2.15   78 |   -1.35 2893 |  +10.62  761 |  Florida
 935  Jack Karasinski           =  +0.79      120  |   +1.35  338 |   -0.56 2282 |   +7.35  954 |  Northwestern
 936  Del Jones                 =  +0.79       86  |   -0.50 2179 |   +1.29  250 |  +14.84  483 |  Seton Hall
 937  AJ Levine                 =  +0.79       78  |   -0.09 1710 |   +0.88  524 |   +4.10 1184 |  Penn
 938  Musa Sagnia               =  +0.79       57  |   +0.07 1527 |   +0.72  674 |  +22.39  188 |  Virginia Tech
 939  CHRIS.JONES               =  +0.79       70  |   +0.08 1510 |   +0.70  692 |  +11.52  701 |  Georgia St.
 940  Afan Trnka                =  +0.79      166  |   +0.04 1561 |   +0.75  645 |   -8.42 2173 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Braden Frager             =  +0.78      196  |   +0.77  731 |   +0.01 1545 |  +19.20  297 |  Nebraska
 942  Alex Zakheim              =  +0.78       94  |   +1.02  533 |   -0.24 1892 |   +6.60 1003 |  Boston U.
 943  Will Davies               =  +0.78      187  |   +1.13  456 |   -0.35 2057 |   +3.72 1221 |  Vermont
 944  Andrija Vukovic           =  +0.78       73  |   +1.13  457 |   -0.35 2058 |  +19.37  289 |  George Washington
 945  Miles Heide               =  +0.78      102  |   +0.05 1553 |   +0.73  661 |  +16.94  391 |  Virginia Tech
 946  Kameron Foman             =  +0.78      150  |   +1.11  467 |   -0.33 2031 |   -7.35 2081 |  Chicago St.
 947  Noah Meeusen              =  +0.78      162  |   +0.95  576 |   -0.18 1822 |  +11.83  684 |  DePaul
 948  Davian Williams           =  +0.77      113  |   +0.07 1521 |   +0.70  693 |  -10.30 2314 |  Prairie View
 949  Armon Almuttar            =  +0.77       76  |   +0.14 1439 |   +0.63  765 |   -2.63 1754 |  Northwestern St.
 950  Jemai Lake                =  +0.77      100  |   +0.91  604 |   -0.14 1760 |  +21.11  232 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Darius Ratliff            =  +0.77      177  |   +0.79  713 |   -0.02 1593 |  +20.32  259 |  Southern California
 952  Mohammad Habhab           =  +0.77      148  |   +0.35 1175 |   +0.42 1020 |   +5.15 1107 |  Eastern Mich.
 953  Josh Gatete               =  +0.77       95  |   +0.93  589 |   -0.16 1806 |   +1.74 1377 |  Air Force
 954  Eli Herbert               =  +0.76      161  |   +1.01  535 |   -0.25 1909 |   +3.66 1227 |  Liberty
 955  Antoine Lorick III        =  +0.76      107  |   +0.30 1234 |   +0.47  961 |   -1.97 1699 |  Buffalo
 956  Gavin Sykes               =  +0.76      168  |   -0.10 1728 |   +0.86  546 |  +10.71  750 |  TCU
 957  Trey Pearson              =  +0.75       81  |   -0.43 2101 |   +1.19  303 |  +17.10  379 |  High Point
 958  Kaan Onat                 =  +0.75      143  |   +0.21 1341 |   +0.54  865 |   +2.86 1288 |  UT Martin
 959  Alonzo Clawson-Smith      =  +0.75      120  |   +0.72  790 |   +0.03 1512 |   -3.31 1792 |  Southeast Mo. St.
 960  Amadou Doumbia            =  +0.75      127  |   +0.17 1389 |   +0.58  823 |   +6.06 1043 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  London Praytor            =  +0.75       85  |   +0.02 1589 |   +0.74  659 |   +1.38 1407 |  Montana St.
 962  Josh Omojafo              =  +0.75      141  |   +0.84  666 |   -0.09 1683 |  +10.99  732 |  South Fla.
 963  Jelani Hamilton           =  +0.75       91  |   +1.32  348 |   -0.57 2299 |  +14.17  528 |  Fla. Atlantic
 964  AT Manyuon                =  +0.75       99  |   -0.27 1908 |   +1.02  415 |  -10.10 2302 |  Jackson St.
 965  Austin Maurer             =  +0.75      173  |   -0.57 2268 |   +1.32  234 |   +7.62  943 |  Stanford
 966  Anthony Nimani            =  +0.75      164  |   +0.15 1417 |   +0.59  811 |   +3.03 1268 |  Cornell
 967  Kayvaun Mulready          =  +0.75      222  |   +1.61  219 |   -0.87 2590 |  +12.82  613 |  Georgetown
 968  Martin Carrere            =  +0.74       86  |   +0.32 1213 |   +0.43 1014 |  +22.26  192 |  Virginia
 969  Zaide Lowery              =  +0.74       69  |   -0.43 2102 |   +1.17  312 |  +11.63  692 |  Dayton
 970  Adam Harakow              =  +0.74      120  |   -0.38 2041 |   +1.12  341 |   +6.68  995 |  Western Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Etienne Strothers         =  +0.74       79  |   -0.33 1982 |   +1.07  377 |   -4.29 1871 |  Hampton
 972  Malik Shackleford         =  +0.74       74  |   +0.48 1021 |   +0.26 1210 |   -9.19 2239 |  Coppin St.
 973  Jayden Tyler              =  +0.73      102  |   +0.20 1354 |   +0.53  873 |   +0.00 1524 |  Youngstown St.
 974  Jason Clarke Jr.          =  +0.73      104  |   +0.75  752 |   -0.02 1597 |   +6.83  983 |  IU Indy
 975  Terrence Hill Jr.         =  +0.73      178  |   -0.89 2586 |   +1.61  134 |  +15.01  472 |  Tennessee
 976  Christian King            =  +0.73      145  |   +0.99  548 |   -0.27 1938 |   +2.04 1358 |  Montana St.
 977  Josh Bowman               =  +0.73       74  |   +1.07  489 |   -0.35 2053 |   +6.27 1024 |  Chattanooga
 978  Avantae Parker            =  +0.73      158  |   +0.55  966 |   +0.18 1328 |   -3.37 1799 |  Queens (NC)
 979  Brock Mendoza             =  +0.73       84  |   +0.55  964 |   +0.17 1332 |   +1.11 1426 |  Central Mich.
 980  Onyx Nnani                =  +0.72      189  |   -0.45 2119 |   +1.18  307 |   -3.87 1842 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Blake Forrest             =  +0.72      101  |   +0.61  898 |   +0.11 1410 |   -6.09 2001 |  Colgate
 982  Ponce James               =  +0.72      141  |   -0.53 2218 |   +1.26  269 |   +0.85 1447 |  N.C. A&T
 983  Kyrone Alexander          =  +0.72      249  |   -0.11 1737 |   +0.83  563 |   +3.58 1239 |  Boston U.
 984  Ethan Lin                 =  +0.72      114  |   +1.10  473 |   -0.38 2094 |   +1.70 1381 |  Penn
 985  Christian Williams        =  +0.72      122  |   +0.79  709 |   -0.07 1656 |   -3.61 1816 |  Cal St. Fullerton
 986  Jalen Vazquez             =  +0.72      141  |   +0.70  806 |   +0.01 1544 |   +6.79  985 |  Lehigh
 987  Mitchell Taylor           =  +0.72       85  |   -0.28 1913 |   +0.99  429 |   +2.37 1331 |  South Carolina St.
 988  Victor Okojie             =  +0.72      154  |   +0.40 1111 |   +0.32 1146 |   +4.15 1177 |  UMass Lowell
 989  Sader Servilus            =  +0.71       64  |   +0.38 1131 |   +0.34 1125 |   +6.77  988 |  Valparaiso
 990  Ty Robinson               =  +0.71      149  |   +0.44 1058 |   +0.28 1196 |   -2.67 1757 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Damarion Bonds            =  +0.71      122  |   +0.66  853 |   +0.06 1484 |   -8.53 2181 |  Alabama St.
 992  Micah Robinson            =  +0.71      251  |   +1.24  394 |   -0.53 2255 |  +10.65  757 |  TCU
 993  Christophe Pare           =  +0.71       74  |   -0.07 1686 |   +0.78  619 |   -6.97 2057 |  UIW
 994  Alliou Fall               =  +0.71      125  |   -0.74 2454 |   +1.45  181 |   +5.15 1108 |  Iona
 995  Duke Brennan              =  +0.71       73  |   +0.36 1149 |   +0.35 1107 |  +21.15  230 |  Oklahoma
 996  Trey Miller               =  +0.71      102  |   +0.16 1410 |   +0.55  850 |   -6.60 2036 |  Alabama St.
 997  Dwayne Wimbley, Jr.       =  +0.71      157  |   -0.29 1939 |   +1.00  425 |   +8.24  908 |  Massachusetts
 998  Logan Duncomb             =  +0.71      187  |   +1.98   98 |   -1.27 2853 |  +14.80  485 |  Notre Dame
 999  Jaxon Kohler              =  +0.71      186  |   +1.31  350 |   -0.61 2340 |  +12.98  602 |  BYU
1000  Chris Mubiru              =  +0.71      103  |   +0.47 1033 |   +0.24 1236 |   +8.18  914 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Jake Wahlin               =  +0.70      173  |   +0.59  921 |   +0.11 1411 |  +12.66  621 |  BYU
1002  Krisnan-Cole Ioane        =  +0.70       71  |   -0.05 1671 |   +0.75  639 |   -5.65 1976 |  UIW
1003  Trevon Lewis              =  +0.70       62  |   +0.05 1554 |   +0.66  741 |  -12.89 2469 |  Texas Southern
1004  Xander Pintelon           =  +0.70      101  |   -0.09 1714 |   +0.79  602 |  +11.12  723 |  Wake Forest
1005  Kamai Samuels             =  +0.70      141  |   +1.39  317 |   -0.69 2429 |   +8.56  897 |  Tennessee Tech
1006  Mouhamed Sylla            =  +0.70      113  |   +0.52  994 |   +0.18 1320 |  +10.63  760 |  West Virginia
1007  Trent Perry               =  +0.70       90  |   +1.66  200 |   -0.96 2669 |  +12.60  624 |  Kansas
1008  Taj Au-Duke               =  +0.69      230  |   +0.24 1311 |   +0.46  975 |  +12.34  649 |  St. Bonaventure
1009  Miles Rubin               =  +0.69      165  |   -0.14 1774 |   +0.83  568 |  +15.25  459 |  Tennessee
1010  Matthieu Biembongo        =  +0.69       74  |   -1.11 2728 |   +1.79   94 |   -0.80 1600 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Lazerek Houston           =  +0.69      168  |   +1.55  239 |   -0.86 2582 |   -0.27 1549 |  Washington St.
1012  Josh Lowe                 =  +0.69      111  |   +0.28 1260 |   +0.41 1031 |   -1.84 1689 |  Eastern Ky.
1013  Tiernan Stynes            =  +0.69       99  |   +0.80  707 |   -0.11 1713 |   -4.18 1863 |  Cal St. Fullerton
1014  Alexander Leeth           =  +0.69       98  |   -0.19 1835 |   +0.88  521 |   +1.63 1389 |  Rice
1015  Kaden Johnson             =  +0.69      123  |   -0.03 1652 |   +0.72  680 |   +2.59 1311 |  Eastern Mich.
1016  Dean Hogans               =  +0.68       74  |   +0.09 1496 |   +0.59  815 |   +5.32 1093 |  American
1017  Kany Musungay Tchanda     =  +0.68      125  |   +1.15  446 |   -0.47 2190 |   -3.07 1779 |  Longwood
1018  Tahlan Pettway            =  +0.68      163  |   +1.78  160 |   -1.10 2753 |   +6.75  990 |  UNCW
1019  Noah Cleveland            =  +0.68      132  |   +0.08 1517 |   +0.60  802 |   -0.40 1563 |  Illinois St.
1020  Foday Sheriff             =  +0.67      106  |   +1.89  122 |   -1.21 2824 |   -5.88 1990 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Daniel Ogunyemi           =  +0.67      202  |   +0.75  753 |   -0.08 1659 |   -2.84 1764 |  Yale
1022  Kyran Tilley              =  +0.67      165  |   -0.22 1859 |   +0.89  508 |  +10.43  775 |  Louisiana Tech
1023  Chase Martin              =  +0.67      109  |   -0.15 1781 |   +0.82  580 |   -1.05 1622 |  Oral Roberts
1024  Jaden Steppe              =  +0.67      127  |   +0.42 1082 |   +0.25 1226 |   +1.04 1436 |  Montana St.
1025  Precious Idiaru           =  +0.67      123  |   +0.91  598 |   -0.25 1904 |   +3.49 1246 |  IU Indy
1026  Chuck Bailey III          =  +0.66      143  |   +0.57  946 |   +0.09 1436 |   -0.36 1559 |  Delaware
1027  Oscar Goodman             =  +0.66       65  |   +0.43 1061 |   +0.23 1257 |  +12.64  622 |  Michigan
1028  Christopher Parker        =  +0.66       96  |   -0.59 2282 |   +1.25  274 |   -2.51 1745 |  South Carolina St.
1029  Ryan Lafferty             =  +0.66       72  |   +0.89  632 |   -0.23 1874 |   +1.03 1439 |  Idaho
1030  Alex Cotton               =  +0.66      155  |   -0.42 2094 |   +1.08  369 |   +1.56 1396 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Semetri (TT) Carr         =  +0.65      119  |   +0.63  878 |   +0.02 1529 |  +12.36  648 |  California
1032  Jaden Henley              =  +0.65      173  |   -0.50 2181 |   +1.16  323 |  +14.58  500 |  Grand Canyon
1033  Elijah Parker             =  +0.65       71  |   +0.25 1294 |   +0.40 1043 |   +0.12 1508 |  Central Conn. St.
1034  Vladimir Khryapa          =  +0.65       64  |   +0.14 1438 |   +0.51  904 |   +2.52 1318 |  UT Martin
1035  Denton Forsythe           =  +0.65       75  |   +0.11 1471 |   +0.54  861 |  +10.16  791 |  Tulsa
1036  Augusto Cassia            =  +0.65      150  |   -1.00 2667 |   +1.65  125 |  +12.00  672 |  UTEP
1037  Tariq Francis             =  +0.65      185  |   +1.30  357 |   -0.65 2383 |  +12.40  643 |  Rutgers
1038  Alex Dickeson             =  +0.65      195  |   +0.43 1071 |   +0.22 1265 |   +4.11 1182 |  Colorado
1039  Wyatt DeGraaf             =  +0.65       67  |   -0.12 1750 |   +0.77  626 |   +7.80  936 |  Brown
1040  Jake Holmes               =  +0.64      100  |   +0.62  887 |   +0.02 1527 |   -0.97 1615 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Samis Calderon            =  +0.64      173  |   -0.02 1632 |   +0.66  734 |   +8.12  918 |  Butler
1042  Vincent Neugebauer        =  +0.64      146  |   -0.06 1680 |   +0.70  694 |   +3.53 1243 |  Belmont
1043  Jacob Dar                 =  +0.64      201  |   +0.46 1040 |   +0.18 1312 |   +2.18 1349 |  Rice
1044  Tyler Nelson              =  +0.64      139  |   +1.72  177 |   -1.08 2748 |   +6.90  977 |  UNCW
1045  Anthony Parker            =  +0.64      144  |   -0.19 1830 |   +0.83  565 |   -4.96 1917 |  Delaware St.
1046  Elliot Cadeau             =  +0.64      221  |   +0.11 1463 |   +0.53  882 |   +3.11 1264 |  Michigan
1047  De'Ante Green             =  +0.64      154  |   +0.60  908 |   +0.03 1513 |   +7.41  950 |  Tennessee Tech
1048  Siebe Ledegen             =  +0.63      163  |   +1.02  531 |   -0.39 2104 |   +5.51 1080 |  Ohio
1049  Jayden Jones              =  +0.63       93  |   +0.15 1429 |   +0.49  940 |   -9.91 2293 |  Tennessee St.
1050  Nathan De Sousa           =  +0.63       85  |   +0.89  623 |   -0.26 1929 |  +12.24  659 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Almar Atlason             =  +0.63      146  |   +0.43 1067 |   +0.20 1293 |   +7.91  928 |  Miami (OH)
1052  Eduardo Klafke            =  +0.63      212  |   +1.76  163 |   -1.13 2776 |  +10.74  746 |  Butler
1053  Gabe Oldham               =  +0.63       83  |   +0.14 1433 |   +0.49  938 |   +6.32 1019 |  Drake
1054  CJ Shaw                   =  +0.63      103  |   +0.63  883 |   -0.00 1564 |  +14.30  520 |  UC Santa Barbara
1055  Ryan Heath                =  +0.63       59  |   +0.52  987 |   +0.10 1418 |  +12.41  639 |  St. Bonaventure
1056  Mike James                =  +0.63      215  |   -0.58 2275 |   +1.20  296 |   +9.33  839 |  South Fla.
1057  TJ Robinson               =  +0.63      118  |   -0.48 2156 |   +1.11  348 |   -2.37 1731 |  Longwood
1058  Zach Clemence             =  +0.63      157  |   +1.25  388 |   -0.63 2361 |  +11.98  673 |  Texas A&M
1059  Caden Bell                =  +0.63       96  |   -0.01 1628 |   +0.64  761 |   -2.12 1711 |  UTRGV
1060  Yvens Paul                =  +0.62       76  |   -0.19 1828 |   +0.81  586 |   +0.53 1476 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Terrance Arceneaux        =  +0.62      108  |   +0.52  996 |   +0.11 1415 |  +13.62  568 |  George Washington
1062  Ousseynou Sambe           =  +0.62       94  |   -0.13 1757 |   +0.75  641 |   +2.69 1305 |  UT Martin
1063  Alex Charlotin            =  +0.62       75  |   -0.34 1987 |   +0.96  452 |   +1.04 1434 |  Marshall
1064  Kris Keinys               =  +0.62       88  |   +0.33 1197 |   +0.29 1177 |   +7.32  956 |  Houston Christian
1065  Shaun Wysocki             =  +0.62      154  |   +0.34 1184 |   +0.28 1191 |   -8.31 2159 |  Denver
1066  Matt Mayock               =  +0.62      116  |   +0.72  793 |   -0.10 1695 |   +1.59 1392 |  American
1067  Kaia Isaac                =  +0.62      113  |   -0.14 1772 |   +0.75  638 |   +1.74 1378 |  Portland
1068  Drew Scharnowski          =  +0.62       58  |   +0.58  938 |   +0.04 1508 |  +12.02  671 |  Duke
1069  BJ Plummer                =  +0.61      135  |   -0.72 2430 |   +1.34  227 |   -4.52 1889 |  North Florida
1070  Brayden Young             =  +0.61      118  |   -0.72 2423 |   +1.33  230 |   -3.38 1801 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Milan Momcilovic          =  +0.61      194  |   +0.96  571 |   -0.35 2055 |   +6.20 1031 |  Kentucky
1072  Jaylen Smith              =  +0.61      197  |   +0.51 1003 |   +0.10 1425 |   -0.06 1536 |  Kansas City
1073  Andrew Osasuyi            =  +0.61       72  |   -0.24 1884 |   +0.86  548 |  +12.85  610 |  Georgia
1074  Chase Walker              =  +0.61      113  |   +1.82  145 |   -1.21 2823 |   +0.70 1458 |  Illinois St.
1075  Greg Jones                =  +0.61      120  |   +0.61  902 |   -0.00 1565 |   +0.88 1444 |  American
1076  Elmarko Jackson           =  +0.61      213  |   +1.21  414 |   -0.60 2330 |  +13.01  601 |  Georgetown
1077  Ty'Reek Coleman           =  +0.61       81  |   +0.52  998 |   +0.09 1435 |  +22.09  196 |  Iowa
1078  Mynor Strong              =  +0.60      215  |   +0.05 1545 |   +0.55  851 |   +0.05 1515 |  Toledo
1079  Marqui Worthy             =  +0.60      142  |   +0.78  719 |   -0.18 1826 |   +9.08  864 |  San Diego
1080  Tyler Lundblade           =  +0.60      151  |   -1.01 2675 |   +1.61  135 |  +16.02  426 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Jaylen Lawal              =  +0.60      166  |   +0.06 1541 |   +0.54  863 |   +4.83 1127 |  Tulsa
1082  Kenyon DeMuynck           =  +0.60      152  |   +0.36 1152 |   +0.24 1244 |   -8.95 2222 |  Idaho St.
1083  Ofri Naveh                =  +0.60      207  |   +0.51 1000 |   +0.08 1448 |   +2.20 1347 |  Middle Tenn.
1084  Aaron Hunkin-Claytor      =  +0.60       59  |   +0.09 1503 |   +0.51  907 |  +23.93  148 |  Southern California
1085  Jorke Aav                 =  +0.60       91  |   -0.35 2011 |   +0.94  465 |   -1.73 1676 |  Longwood
1086  Ryan Hunt                 =  +0.60       83  |   +0.88  634 |   -0.29 1969 |  +16.18  419 |  TCU
1087  Mikhail Pocknett          =  +0.59      139  |   +0.50 1011 |   +0.09 1433 |  -14.75 2579 |  Gardner-Webb
1088  Jack Daugherty            =  +0.59       73  |   -0.04 1665 |   +0.63  767 |   +0.29 1495 |  NIU
1089  Kylan Howze               =  +0.59      111  |   +0.10 1486 |   +0.49  934 |   +9.79  812 |  Old Dominion
1090  Jaxson Terry              =  +0.59       58  |   +0.40 1101 |   +0.18 1313 |   +5.53 1079 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Anthony Robinson          =  +0.58      110  |   +0.85  657 |   -0.27 1945 |   +4.28 1170 |  Pepperdine
1092  Caleb Foster              =  +0.58      163  |   +0.26 1281 |   +0.32 1145 |   +9.74  816 |  Duke
1093  Joe Hurlburt              =  +0.58      127  |   +0.23 1319 |   +0.35 1100 |   +2.82 1289 |  The Citadel
1094  Jaidyn Coon               =  +0.58       61  |   +0.36 1157 |   +0.22 1264 |  +22.29  191 |  Iowa
1095  Hudson Franz              =  +0.58      155  |   -0.87 2576 |   +1.45  183 |   -4.12 1858 |  Maine
1096  Isaiah Howard             =  +0.58      168  |   +0.67  840 |   -0.10 1693 |   -3.37 1798 |  Grambling
1097  Jevon Hill                =  +0.58      141  |   +0.91  605 |   -0.33 2025 |  +10.07  796 |  San Diego
1098  Colin White               =  +0.58       92  |   +0.22 1332 |   +0.36 1093 |   +6.59 1005 |  Akron
1099  Baye Fall                 =  +0.57       61  |   +0.23 1325 |   +0.35 1103 |   +7.95  925 |  Fresno St.
1100  Carter Hopoi              =  +0.57      151  |   +0.11 1468 |   +0.46  966 |   +4.32 1166 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Madden Collins            =  +0.57      144  |   +1.63  212 |   -1.06 2736 |   -0.14 1539 |  American
1102  Dusan Makitan             =  +0.57      195  |   +1.27  378 |   -0.70 2434 |   +4.75 1139 |  Ohio
1103  Bo Aldridge               =  +0.57      152  |   +0.71  795 |   -0.14 1772 |   -4.02 1851 |  East Texas A&M
1104  Jeremy Elyzee             =  +0.57      202  |   +1.45  291 |   -0.88 2599 |   +5.23 1100 |  UAB
1105  Trey Brown                =  +0.57      145  |   -0.85 2558 |   +1.42  196 |  -10.21 2308 |  N.C. Central
1106  Eetu Heinonen             =  +0.57       65  |   -0.32 1968 |   +0.89  513 |  +14.91  478 |  Davidson
1107  Marcus Johnson            =  +0.57      163  |   +0.49 1017 |   +0.08 1446 |  +11.72  689 |  South Carolina
1108  Jasai Miles               =  +0.57      191  |   +0.58  945 |   -0.01 1575 |   +6.92  975 |  LMU (CA)
1109  Alex Godley               =  +0.57      130  |   +0.69  813 |   -0.13 1742 |   -3.48 1807 |  West Florida
1110  Rashaud Marshall          =  +0.57       87  |   -0.42 2091 |   +0.98  435 |   +2.75 1298 |  Austin Peay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Jaylin Stewart            =  +0.56       82  |   +0.83  681 |   -0.27 1943 |   +4.72 1141 |  SMU
1112  Boden Kapke               =  +0.56      120  |   +0.61  899 |   -0.05 1637 |  +19.29  294 |  Nebraska
1113  Federico Grani            =  +0.56       70  |   +0.08 1515 |   +0.48  944 |  +19.11  299 |  New Mexico
1114  Mari Jordan               =  +0.56      136  |   +0.81  693 |   -0.25 1918 |  -10.57 2331 |  Bethune-Cookman
1115  Alex Steen                =  +0.56      115  |   +0.71  798 |   -0.15 1781 |  +19.35  290 |  Florida St.
1116  Malachi Richmond          =  +0.56       96  |   +0.23 1315 |   +0.33 1141 |   -8.34 2162 |  Eastern Wash.
1117  Louis OKeefe              =  +0.56       60  |   -0.24 1878 |   +0.80  595 |   +5.39 1088 |  Princeton
1118  Brenen Lorient            =  +0.56      137  |   +0.91  600 |   -0.35 2062 |  +10.34  784 |  West Virginia
1119  Dillon Watt               =  +0.56      154  |   +0.57  947 |   -0.02 1594 |   -3.84 1840 |  Army West Point
1120  Jake Ensminger            =  +0.55      243  |   +0.10 1488 |   +0.45  976 |   +5.59 1075 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Eric Acker                =  +0.55      243  |   +0.05 1543 |   +0.50  924 |   -7.05 2063 |  Northern Ky.
1122  Keoni Sacco               =  +0.55       63  |   +1.02  534 |   -0.47 2189 |  +11.47  704 |  Saint Joseph's
1123  Okku Federiko             =  +0.55      155  |   +0.03 1576 |   +0.52  895 |   +7.34  955 |  Northwestern
1124  Curtis Williams Jr.       =  +0.55      159  |   -0.38 2038 |   +0.92  484 |  +11.04  729 |  High Point
1125  Josh Ahayere              =  +0.55      106  |   +0.87  644 |   -0.32 2010 |   -7.29 2078 |  Colgate
1126  Jaret Valencia            =  +0.55       60  |   -0.08 1704 |   +0.63  769 |   +9.92  805 |  Wichita St.
1127  Jibbe Sicking             =  +0.54      158  |   -0.27 1912 |   +0.82  581 |   +1.28 1414 |  Kansas City
1128  Rylie Marshall            =  +0.54       82  |   -0.12 1745 |   +0.66  737 |   -2.44 1738 |  Central Ark.
1129  Gasper Kocevar            =  +0.54       66  |   +0.02 1588 |   +0.52  884 |   +3.63 1231 |  Howard
1130  Markus Maxwell-Grimes     =  +0.54       84  |   +0.71  800 |   -0.17 1812 |   -2.98 1773 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Isaiah Williams           =  +0.54      111  |   -0.09 1711 |   +0.63  771 |   +7.14  966 |  Wright St.
1132  Jalyn Collingwood         =  +0.54       74  |   +0.31 1216 |   +0.23 1255 |  +12.52  628 |  Mississippi St.
1133  Efeosa Oliogu-Elabor      =  +0.54      154  |   -0.48 2149 |   +1.01  419 |  +14.48  510 |  George Mason
1134  Terry McMorris            =  +0.53      107  |   +0.32 1211 |   +0.22 1268 |  +10.34  785 |  San Diego
1135  Kanye Clary               =  +0.53       89  |   +0.13 1442 |   +0.40 1045 |   +3.51 1245 |  Oklahoma St.
1136  Gabriel Landeira          =  +0.53       95  |   +0.29 1246 |   +0.24 1233 |  +15.33  455 |  Georgetown
1137  Marcus Eaves              =  +0.53       98  |   +1.18  424 |   -0.65 2384 |   -2.61 1752 |  Southeast Mo. St.
1138  Frankquon Sherman         =  +0.53      134  |   -0.00 1616 |   +0.53  874 |  +11.03  730 |  High Point
1139  Evan Boisdur              =  +0.53      142  |   +0.65  863 |   -0.12 1728 |   -2.39 1732 |  Abilene Christian
1140  David Wilson              =  +0.53      127  |   +0.10 1484 |   +0.43 1012 |   -8.40 2171 |  SIUE


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Douglas Langford          =  +0.53      117  |   -0.15 1783 |   +0.68  723 |   +9.90  807 |  Columbia
1142  Aiden Sherrell            =  +0.53      180  |   +0.90  612 |   -0.37 2083 |  +18.04  344 |  Indiana
1143  Will Mortimore            =  +0.53       76  |   +0.65  857 |   -0.13 1746 |   +6.16 1033 |  Col. of Charleston
1144  Justus McNair             =  +0.52      127  |   +0.30 1237 |   +0.23 1251 |   +3.00 1274 |  Valparaiso
1145  Jack Collins              =  +0.52      166  |   -0.10 1724 |   +0.62  778 |  -11.07 2362 |  Monmouth
1146  Deron Rippey Jr.          =  +0.52       97  |   -0.76 2481 |   +1.29  253 |  +13.75  558 |  Duke
1147  Erich Harding             =  +0.52      121  |   -0.45 2118 |   +0.97  445 |   +3.31 1254 |  Marshall
1148  Deke Cooper Jr            =  +0.52       67  |   +0.26 1287 |   +0.26 1207 |   +0.70 1459 |  Army West Point
1149  Boogie Fland              =  +0.51      121  |   +0.30 1227 |   +0.21 1271 |   +3.94 1202 |  Florida
1150  Kruz McClure              =  +0.51      154  |   -0.81 2524 |   +1.32  236 |  +13.18  593 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Isaiah Sy                 =  +0.51      151  |   -0.67 2379 |   +1.18  305 |  +10.35  782 |  San Diego St.
1152  Gavin Doty                =  +0.51      188  |   +0.58  935 |   -0.07 1655 |  +12.32  650 |  Syracuse
1153  Isaac Celiscar            =  +0.51      167  |   -0.59 2288 |   +1.10  357 |  +13.89  545 |  Baylor
1154  Felix Kossaras            =  +0.51      116  |   -0.79 2507 |   +1.30  248 |  +16.36  413 |  George Washington
1155  Christian Reeves          =  +0.51       74  |   +1.13  453 |   -0.63 2362 |  +16.51  408 |  Kansas
1156  Mekhi Lowery              =  +0.51      152  |   -0.14 1775 |   +0.65  755 |   +4.77 1135 |  UIC
1157  Andrew Urosevic           =  +0.51       68  |   +0.16 1405 |   +0.35 1111 |   +4.01 1189 |  Lehigh
1158  Shane Cherry              =  +0.50      139  |   +0.54  969 |   -0.04 1623 |   -6.23 2015 |  Mercer
1159  Elidjah Savane            =  +0.50      167  |   -0.48 2148 |   +0.98  441 |   +2.16 1350 |  Ga. Southern
1160  Tre Powell                =  +0.50       85  |   +1.03  527 |   -0.53 2258 |   -8.64 2193 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Terrell Wright            =  +0.50       83  |   +0.32 1205 |   +0.18 1325 |   -0.14 1538 |  UTRGV
1162  Joseph Hunter             =  +0.50       95  |   +0.30 1233 |   +0.20 1284 |  -15.52 2615 |  Southern U.
1163  Montana Wheeler           =  +0.50      104  |   +0.41 1085 |   +0.08 1444 |   +6.37 1014 |  Kansas St.
1164  Brady MacAdams            =  +0.49       78  |   -0.02 1635 |   +0.51  901 |   +4.60 1147 |  Marist
1165  Mikehi Williams           =  +0.49      120  |   +0.13 1444 |   +0.36 1088 |   +2.15 1352 |  Cornell
1166  Taj Manning               =  +0.49       95  |   +0.20 1355 |   +0.29 1175 |  +13.89  544 |  Iowa St.
1167  Al Amadou                 =  +0.49       69  |   +1.00  544 |   -0.51 2232 |   -9.33 2247 |  Milwaukee
1168  Erik Makke                =  +0.49      133  |   +0.95  580 |   -0.46 2181 |   +4.77 1134 |  SFA
1169  Alex Lloyd                =  +0.49       66  |   +0.68  837 |   -0.19 1836 |  +18.42  331 |  Florida
1170  Danny Delgardo III        =  +0.49      138  |   -0.39 2050 |   +0.87  530 |   +0.29 1496 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Mason Williams            =  +0.48      112  |   +0.98  555 |   -0.50 2215 |   +9.42  832 |  Kentucky
1172  Camden Heide              =  +0.48      171  |   +0.53  976 |   -0.05 1636 |  +11.51  702 |  South Carolina
1173  Carlos Medlock Jr.        =  +0.48       87  |   +0.48 1019 |   -0.00 1566 |  +15.37  454 |  Michigan St.
1174  Donovan Williams Jr.      =  +0.48       72  |   +1.17  433 |   -0.69 2424 |  +16.99  388 |  Georgia
1175  Niko Bundalo              =  +0.48      101  |   -0.49 2163 |   +0.97  447 |   +1.20 1421 |  UT Arlington
1176  Angelo Ciaravino          =  +0.48      200  |   +0.48 1018 |   -0.01 1573 |   +6.25 1027 |  Northwestern
1177  Jason Fontenet II         =  +0.48      186  |   +0.04 1562 |   +0.44  996 |  +14.36  516 |  Rhode Island
1178  Terrence Brown            =  +0.47      171  |   +0.11 1473 |   +0.37 1082 |  +11.95  677 |  North Carolina
1179  Mike Price                =  +0.47      197  |   +1.54  246 |   -1.07 2739 |  -11.55 2382 |  Chicago St.
1180  Jack Janicki              =  +0.47      103  |   +0.36 1160 |   +0.12 1403 |  +13.59  571 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Aidan McDowell            =  +0.47      191  |   +0.04 1563 |   +0.44 1003 |   -6.05 1999 |  Sam Houston
1182  Pharaoh Compton           =  +0.47       73  |   +1.06  504 |   -0.59 2320 |   +8.61  894 |  Oregon
1183  Isaiah Malone             =  +0.47      154  |   +0.76  745 |   -0.28 1962 |   +3.70 1223 |  UCF
1184  ROBBIE.AVILA              =  +0.47       70  |   +0.89  628 |   -0.42 2131 |   +2.91 1284 |  TCU
1185  Malachi Johnson           =  +0.47      165  |   -0.30 1940 |   +0.76  628 |   -8.69 2195 |  Idaho St.
1186  Cam Thrower               =  +0.47      113  |   +0.73  774 |   -0.27 1940 |   -1.86 1693 |  Elon
1187  Keelan Steele             =  +0.47       65  |   +0.74  770 |   -0.27 1946 |   +1.13 1425 |  Mercer
1188  Jaden Toombs              =  +0.46      205  |   +0.77  727 |   -0.31 1992 |  +12.46  632 |  SMU
1189  Tre Holloman              =  +0.46      136  |   +0.94  586 |   -0.48 2196 |  +13.54  574 |  Grand Canyon
1190  Kanaan Carlyle            =  +0.46      192  |   +0.76  744 |   -0.29 1977 |   +5.39 1087 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Hank Alvey                =  +0.46      166  |   +0.67  846 |   -0.21 1847 |   +4.10 1183 |  Lehigh
1192  Michael Eley              =  +0.46      140  |   -0.46 2124 |   +0.92  492 |  -14.60 2566 |  Prairie View
1193  Xavier Brown              =  +0.46       67  |   +0.15 1416 |   +0.30 1161 |   +7.25  961 |  UNCW
1194  Jaion Pitt                =  +0.46      177  |   +0.58  937 |   -0.12 1726 |   +5.27 1097 |  Pacific
1195  Boden Williams            =  +0.46      180  |   +0.36 1148 |   +0.09 1431 |   -6.49 2030 |  Oral Roberts
1196  Chike Ndefo               =  +0.46       96  |   -1.60 2980 |   +2.05   41 |   +8.02  922 |  Towson
1197  Caleb Embeya              =  +0.46      127  |   +0.84  668 |   -0.38 2099 |   +5.54 1078 |  Towson
1198  Isaiah Chappell           =  +0.46      164  |   +0.06 1537 |   +0.40 1051 |   +8.32  905 |  UC Davis
1199  Marcus McDonald           =  +0.45       80  |   -0.07 1688 |   +0.52  888 |  -11.53 2381 |  LSU New Orleans
1200  Sam Donald                =  +0.45      240  |   +1.45  289 |   -1.00 2691 |   -7.68 2113 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Lazar Milosevic           =  +0.45      115  |   +0.64  869 |   -0.19 1834 |   -3.14 1782 |  Longwood
1202  Zach Howell               =  +0.45      167  |   +1.88  123 |   -1.43 2935 |   +7.57  947 |  Bowling Green
1203  Camarion Bead             =  +0.45       61  |   +0.40 1106 |   +0.05 1495 |   -4.47 1887 |  Central Ark.
1204  Jed Miller                =  +0.44      149  |   +0.35 1165 |   +0.09 1438 |   -1.08 1623 |  Montana St.
1205  Harrison Beauchamp        =  +0.44       99  |   +0.94  582 |   -0.50 2222 |   -5.54 1965 |  Central Ark.
1206  Jasiah Cannady            =  +0.44      114  |   -0.67 2380 |   +1.11  350 |   +3.48 1247 |  UMass Lowell
1207  Torrey Brooks Jr          =  +0.43      103  |   -0.25 1894 |   +0.69  706 |   -7.74 2117 |  Monmouth
1208  Malachi Palmer            =  +0.43       59  |   -0.25 1893 |   +0.69  708 |  +18.87  314 |  Minnesota
1209  Jaen Chatman              =  +0.43       60  |   +0.74  758 |   -0.32 2007 |  +16.79  397 |  Rhode Island
1210  Chace Holley              =  +0.43      107  |   +0.16 1403 |   +0.27 1203 |   +8.75  885 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Khalil London             =  +0.42      144  |   +0.74  769 |   -0.31 1997 |  -16.93 2679 |  ULM
1212  Larry Johnson             =  +0.42       95  |   +0.56  955 |   -0.14 1771 |   -3.80 1835 |  McNeese
1213  Jackson Crawford          =  +0.42      170  |   +0.21 1342 |   +0.21 1278 |   -2.50 1744 |  Charleston So.
1214  Marvin McGhee IV          =  +0.42       85  |   +1.66  194 |   -1.25 2840 |  +11.12  724 |  UC Santa Barbara
1215  Fabian Flores             =  +0.42      125  |   -1.32 2871 |   +1.74  109 |  +13.46  578 |  DePaul
1216  Matai Baptiste            =  +0.42      129  |   +0.41 1090 |   +0.01 1558 |   +4.01 1192 |  Boston U.
1217  Riley Jacobs              =  +0.41      174  |   +0.43 1073 |   -0.01 1588 |   -8.03 2133 |  UMBC
1218  Louie Semona              =  +0.41       72  |   +0.89  620 |   -0.48 2201 |   +2.54 1315 |  Illinois St.
1219  Clyde Walters             =  +0.41       91  |   -0.21 1851 |   +0.62  774 |  +12.31  651 |  Providence
1220  Matt Able                 =  +0.41      157  |   +0.88  638 |   -0.47 2193 |  +11.95  676 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Brant Byers               =  +0.41      142  |   -0.12 1751 |   +0.53  880 |   +9.38  835 |  Penn St.
1222  Pearson Carmichael        =  +0.41      126  |   +0.44 1060 |   -0.03 1612 |   +8.19  912 |  Boise St.
1223  B.J. Edwards              =  +0.40      192  |   +0.74  771 |   -0.33 2026 |   +8.51  901 |  Oklahoma
1224  Skyy Clark                =  +0.40      266  |   +0.65  865 |   -0.24 1899 |  +16.00  428 |  LSU
1225  Luke Winkel               =  +0.40      171  |   +0.23 1321 |   +0.18 1326 |   +1.21 1418 |  North Dakota
1226  Gabe Weis                 =  +0.40       66  |   +0.43 1068 |   -0.03 1609 |   +6.15 1035 |  Western Ky.
1227  Davis Fogle               =  +0.40      190  |   +0.33 1195 |   +0.07 1470 |  +10.41  777 |  Gonzaga
1228  Eli Pippins               =  +0.40      140  |   +0.01 1606 |   +0.39 1054 |  -18.94 2757 |  Mississippi Val.
1229  Kareem Stagg              =  +0.40      141  |   +1.29  369 |   -0.89 2602 |   +9.21  850 |  Georgia
1230  Kobi Williams             =  +0.40      151  |   +0.83  678 |   -0.44 2149 |   +3.99 1195 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Kareem Watson             =  +0.40      112  |   -0.07 1687 |   +0.46  965 |  -16.16 2637 |  Wagner
1232  Dylan Ducommun            =  +0.39      125  |   -0.05 1675 |   +0.45  985 |   -5.82 1985 |  Buffalo
1233  Makhi Leach               =  +0.39      170  |   +1.49  270 |   -1.10 2755 |   +7.40  951 |  Bowling Green
1234  Cale Barclay              =  +0.39      131  |   +0.62  889 |   -0.23 1880 |  -10.44 2319 |  Southern Utah
1235  Peteris Pinnis            =  +0.39       84  |   -0.12 1744 |   +0.51  915 |  +17.09  381 |  Oregon St.
1236  Jayden Fort               =  +0.39       62  |   +1.49  272 |   -1.10 2754 |   +2.91 1286 |  Charlotte
1237  Zander Carter             =  +0.39      192  |   +0.49 1016 |   -0.10 1698 |   +2.21 1343 |  Liberty
1238  Edir Ortiz                =  +0.39      100  |   +0.37 1139 |   +0.01 1543 |   -1.67 1672 |  Purdue Fort Wayne
1239  Isaiah Brown              =  +0.39      100  |   +0.52  991 |   -0.13 1758 |   +9.10  863 |  Florida
1240  Cade Phillips             =  +0.38       65  |   -0.29 1934 |   +0.67  726 |  +26.45  101 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Roor Akhuar               =  +0.38      113  |   -0.64 2342 |   +1.02  414 |   +6.67  996 |  Fordham
1242  Malchiah Marable          =  +0.38       93  |   -0.34 1991 |   +0.72  672 |   -4.28 1870 |  Central Ark.
1243  Jaden Matingou            =  +0.38      109  |   -0.30 1943 |   +0.68  718 |   +5.14 1109 |  Hawaii
1244  Jack Benter               =  +0.38      184  |   +0.80  703 |   -0.42 2126 |   +9.85  809 |  Purdue
1245  Evan Chatman              =  +0.38      123  |   -1.22 2812 |   +1.60  141 |  +14.75  490 |  Baylor
1246  Blake Buchanan            =  +0.38      123  |   -0.70 2411 |   +1.08  372 |  +10.74  748 |  Iowa St.
1247  Michael Parrotta          =  +0.38       71  |   +0.15 1428 |   +0.23 1250 |   +5.15 1106 |  Quinnipiac
1248  Oliver Kanden             =  +0.38       92  |   +1.25  390 |   -0.88 2597 |   -0.09 1537 |  Pepperdine
1249  Dallis Dillard            =  +0.38      132  |   +0.63  876 |   -0.26 1925 |   -0.91 1608 |  Temple
1250  TJ Burch                  =  +0.38      139  |   -0.31 1949 |   +0.68  712 |   +4.01 1191 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Cayden Vasko              =  +0.38       61  |   +0.20 1360 |   +0.18 1321 |  +11.89  680 |  UCF
1252  Camden Cerese             =  +0.37       62  |   -0.50 2180 |   +0.87  528 |   -0.03 1533 |  Southern Miss.
1253  Jeremiah Anderson         =  +0.37       94  |   -0.29 1928 |   +0.66  739 |   -3.39 1802 |  Merrimack
1254  Aliou Maiga               =  +0.37       73  |   +0.24 1304 |   +0.13 1386 |   +8.16  915 |  Arkansas St.
1255  Antione West              =  +0.37      193  |   +0.51 1006 |   -0.14 1764 |   +8.88  875 |  Purdue
1256  Mateen Rafiq              =  +0.37      153  |   -0.17 1812 |   +0.54  860 |   +1.26 1415 |  Cornell
1257  Roi Behar                 =  +0.37      176  |   -0.61 2317 |   +0.98  433 |   -5.72 1979 |  Bryant
1258  Petar Majstorovic         =  +0.37      143  |   +0.82  685 |   -0.45 2171 |   +0.69 1460 |  Pepperdine
1259  Fawaz "Tacko" Ifaola      =  +0.37       89  |   +0.68  826 |   -0.32 2005 |   +8.67  890 |  Fla. Atlantic
1260  Aaron Clark               =  +0.37      172  |   +0.60  911 |   -0.23 1887 |   -1.81 1684 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Tristan Burth             =  +0.37      128  |   -0.80 2514 |   +1.16  322 |   -1.99 1700 |  New Haven
1262  Brian Harris              =  +0.37       79  |   +0.03 1579 |   +0.34 1123 |   -1.53 1659 |  South Carolina St.
1263  JJ Gray                   =  +0.36      118  |   +0.58  942 |   -0.21 1854 |   -8.94 2220 |  Long Beach St.
1264  Carmelo Pacheco           =  +0.36      130  |   +1.75  167 |   -1.39 2912 |   +3.59 1237 |  UCF
1265  Alton Hamilton IV         =  +0.36      172  |   -0.26 1899 |   +0.61  785 |  -10.09 2301 |  Eastern Wash.
1266  Hudson Mayes              =  +0.36      152  |   +1.59  223 |   -1.24 2831 |  +10.86  739 |  New Mexico
1267  Gavin Ripp                =  +0.36      171  |   -0.08 1702 |   +0.44 1005 |   +5.60 1074 |  Pacific
1268  Cauã Pacheco              =  +0.35      160  |   -0.10 1731 |   +0.46  974 |   -0.97 1616 |  Troy
1269  Jeremiah Quigley          =  +0.35      222  |   +0.05 1548 |   +0.30 1165 |   -1.13 1628 |  Binghamton
1270  Morris Ugusuk             =  +0.35      108  |   +1.42  303 |   -1.07 2741 |   -0.37 1561 |  Stony Brook


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Matija Samar              =  +0.35      121  |   +0.50 1012 |   -0.15 1777 |   +2.98 1278 |  Kansas City
1272  Bryce Quinet              =  +0.35      218  |   +0.41 1089 |   -0.06 1648 |   -2.53 1749 |  Evansville
1273  Josiah Shackelford        =  +0.35      170  |   +1.34  344 |   -0.99 2686 |   +5.73 1064 |  Bowling Green
1274  Matt Dann                 =  +0.35       57  |   +0.17 1394 |   +0.18 1317 |   -7.42 2087 |  Sam Houston
1275  Daemon Ely                =  +0.35       62  |   +0.19 1366 |   +0.16 1354 |   +2.98 1277 |  North Dakota
1276  Taye Moore                =  +0.35       90  |   -0.76 2475 |   +1.11  352 |   -1.25 1638 |  Western Ill.
1277  Omaha Biliew              =  +0.35       65  |   +0.60  909 |   -0.25 1916 |  +18.04  345 |  Grand Canyon
1278  Dominykas Daubaris        =  +0.34       67  |   +0.28 1258 |   +0.07 1471 |  +15.13  466 |  California
1279  Oskar Stumer              =  +0.34      121  |   +0.13 1448 |   +0.21 1270 |   -8.93 2217 |  Denver
1280  Khaman Maker              =  +0.34      105  |   -0.77 2488 |   +1.11  346 |   +5.19 1105 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Aaron Bradshaw            =  +0.34       81  |   -0.15 1785 |   +0.49  930 |  -11.87 2399 |  Tennessee St.
1282  Kenyon Giles              =  +0.34      169  |   +0.82  688 |   -0.48 2204 |   +9.30  841 |  Wichita St.
1283  Kevon Vanderhorst         =  +0.34      245  |   -1.23 2818 |   +1.57  148 |   -0.93 1610 |  Iona
1284  Cooper Noard              =  +0.33      180  |   +0.80  702 |   -0.46 2185 |   +0.55 1472 |  Samford
1285  Daniel Jacobsen           =  +0.33      209  |   +0.72  784 |   -0.39 2106 |   +8.94  873 |  Purdue
1286  Mike Evbagharu            =  +0.33      116  |   +0.84  671 |   -0.50 2221 |   -7.22 2070 |  North Ala.
1287  Jabez Jenkins             =  +0.33      136  |   -0.01 1622 |   +0.34 1120 |   +1.50 1398 |  Belmont
1288  Yaroslav Nikonov          =  +0.33      205  |   +0.22 1327 |   +0.11 1414 |   -8.00 2131 |  Portland St.
1289  Tim Franks                =  +0.33      178  |   +0.32 1204 |   +0.01 1557 |   +1.33 1411 |  St. Thomas (MN)
1290  Aaron Goldstein           =  +0.33      124  |   +0.86  654 |   -0.53 2261 |   +2.48 1323 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Caleb Sanders             =  +0.33      173  |   +1.36  330 |   -1.04 2712 |   +1.35 1408 |  Tennessee Tech
1292  Josiah Moore              =  +0.33      148  |   +0.01 1599 |   +0.32 1150 |   -1.79 1682 |  Tulane
1293  Tajuan Simpkins           =  +0.33      133  |   +1.47  280 |   -1.15 2781 |   +9.20  853 |  Mississippi St.
1294  Dominic Pangonis          =  +0.33      111  |   +0.64  872 |   -0.31 1996 |  +11.58  695 |  Wright St.
1295  Colben Landrew            =  +0.32      160  |   +0.15 1422 |   +0.17 1336 |   +5.88 1056 |  UConn
1296  Anton Strelnikov          =  +0.32       90  |   +0.07 1520 |   +0.25 1225 |   +3.55 1241 |  Dartmouth
1297  Massamba Diop             =  +0.32      139  |   +0.67  848 |   -0.34 2049 |  +11.76  688 |  Gonzaga
1298  Leroy Kelly IV            =  +0.32      169  |   -0.30 1941 |   +0.62  781 |   -5.15 1926 |  Tarleton St.
1299  Kaden Magwood             =  +0.32       73  |   -0.26 1900 |   +0.58  825 |   +8.76  882 |  Murray St.
1300  Ben Oosterbaan            =  +0.32      194  |   -0.57 2263 |   +0.89  510 |   +8.24  910 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Cam Scott                 =  +0.32      210  |   +1.64  209 |   -1.32 2881 |   -0.03 1532 |  Temple
1302  Cole Franklin             =  +0.32      102  |   +0.27 1269 |   +0.04 1503 |   +4.08 1186 |  North Texas
1303  Tyler Rolison             =  +0.32      220  |   +0.64  867 |   -0.33 2022 |  -11.78 2391 |  Southeastern La.
1304  Cole McCormick            =  +0.32      138  |   +0.18 1378 |   +0.14 1377 |   -5.13 1924 |  Central Ark.
1305  DaKari Spear              =  +0.31       91  |   -1.58 2978 |   +1.90   65 |  +20.85  243 |  Texas Tech
1306  Jaden Jackson             =  +0.31      244  |   +0.58  930 |   -0.27 1944 |   +2.66 1306 |  Georgia St.
1307  Jalen Kampen              =  +0.31      127  |   +0.84  670 |   -0.52 2249 |   -2.48 1741 |  Central Mich.
1308  Sawyer Dotson             =  +0.31       81  |   -0.21 1845 |   +0.52  889 |  -10.97 2354 |  Lipscomb
1309  Eric Parnell              =  +0.31      108  |   +0.80  699 |   -0.49 2210 |   +4.68 1143 |  Georgia St.
1310  Jamal Sumlin              =  +0.31      129  |   +0.36 1159 |   -0.05 1628 |   -6.54 2033 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Benjamin Thornbrue        =  +0.31      136  |   -0.31 1955 |   +0.62  776 |   -1.18 1633 |  Bradley
1312  Kalu Anya                 =  +0.31       92  |   +0.18 1380 |   +0.13 1383 |  +16.10  421 |  Virginia
1313  Moussa Konare             =  +0.31       80  |   -0.63 2335 |   +0.94  471 |   +3.90 1206 |  Western Ky.
1314  Parker Jones              =  +0.31      115  |   +0.73  777 |   -0.42 2134 |   -9.78 2280 |  Colgate
1315  Jeff Nwankwo              =  +0.31      195  |   +0.00 1614 |   +0.30 1162 |   -3.29 1791 |  Youngstown St.
1316  Bilal Abdur-Rahman        =  +0.30      102  |   -0.38 2048 |   +0.69  703 |   +2.75 1297 |  Alabama A&M
1317  Adlan Elamin              =  +0.30       75  |   +0.13 1443 |   +0.17 1339 |  +11.25  717 |  Cincinnati
1318  Isaiah Langham            =  +0.30      131  |   +0.31 1219 |   -0.01 1578 |   -1.16 1630 |  Brown
1319  Jadis Jones               =  +0.30       91  |   -0.35 1999 |   +0.65  757 |  +10.69  752 |  Southern California
1320  Joshua Skinner            =  +0.30      105  |   -0.68 2395 |   +0.98  436 |   -6.42 2025 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Kris Parker               =  +0.30      106  |   -0.75 2460 |   +1.04  392 |   +5.71 1066 |  Kennesaw St.
1322  Yoav Berman               =  +0.30      184  |   +0.78  720 |   -0.48 2202 |   +3.42 1250 |  Duquesne
1323  Benny Gealer              =  +0.30      156  |   +0.17 1393 |   +0.13 1390 |   +2.81 1292 |  UIC
1324  Louis Hutchinson          =  +0.29      104  |   -0.10 1719 |   +0.39 1059 |  -11.98 2407 |  West Ga.
1325  Christian Doerr           =  +0.29      173  |   +0.30 1229 |   -0.01 1580 |   +5.35 1091 |  Towson
1326  Alon Michaeli             =  +0.29      101  |   -0.49 2165 |   +0.78  613 |   +3.96 1201 |  Saint Louis
1327  Austin Williford          =  +0.29      181  |   -0.74 2459 |   +1.03  404 |   +6.64 1000 |  Saint Joseph's
1328  Dellquan Warren           =  +0.29       81  |   +1.13  455 |   -0.84 2564 |   -4.07 1854 |  McNeese
1329  Amare Bynum               =  +0.29      220  |   +0.97  561 |   -0.69 2423 |   +7.01  970 |  Ohio St.
1330  Sano Rutatika             =  +0.29      120  |   +0.60  920 |   -0.31 1995 |   -2.10 1710 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Braylon Wenger            =  +0.28      192  |   -0.37 2032 |   +0.66  744 |   +7.27  959 |  Louisiana Tech
1332  Will James, Jr.           =  +0.28      125  |   -0.38 2040 |   +0.66  740 |   +0.63 1463 |  Toledo
1333  Johnny Kinziger           =  +0.28      217  |   +1.04  516 |   -0.76 2490 |   -3.36 1796 |  Illinois St.
1334  Robert Vaihola            =  +0.28      193  |   +0.25 1289 |   +0.02 1526 |   +8.06  920 |  San Jose St.
1335  Saxton Simley             =  +0.27       81  |   -0.12 1753 |   +0.40 1050 |   +1.45 1403 |  N.C. A&T
1336  Junior County             =  +0.27       97  |   +0.45 1051 |   -0.17 1818 |  +10.45  771 |  UConn
1337  Brenden Moss              =  +0.27       69  |   +0.11 1474 |   +0.17 1345 |   -5.49 1955 |  Kent St.
1338  Jonathan Barton           =  +0.27      113  |   -1.42 2923 |   +1.70  118 |   +6.10 1037 |  Towson
1339  Beau Billingsley          =  +0.27       70  |   -0.52 2199 |   +0.79  608 |  -10.89 2349 |  A&M-Corpus Christi
1340  Sam Walters               =  +0.27      125  |   +0.58  932 |   -0.32 2008 |   -1.55 1661 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Xavier Edmonds            =  +0.27      187  |   +0.32 1206 |   -0.06 1642 |  +10.18  790 |  TCU
1342  Jaden Tengan              =  +0.26      186  |   +1.41  309 |   -1.15 2784 |   -7.78 2119 |  Long Beach St.
1343  Isaiah Buckley            =  +0.26       56  |   -1.01 2678 |   +1.28  258 |   -9.73 2274 |  N.C. Central
1344  Preston Fowler            =  +0.26      169  |   +0.74  759 |   -0.48 2200 |   +5.92 1052 |  James Madison
1345  RJ Greer                  =  +0.26      139  |   +1.01  536 |   -0.75 2482 |   -3.75 1833 |  UNC Greensboro
1346  Hamoudy Mashhour          =  +0.26      112  |   +0.10 1479 |   +0.16 1356 |  -13.96 2535 |  Oakland
1347  Luka Savanovic            =  +0.26       69  |   +0.73  776 |   -0.47 2194 |   -2.22 1719 |  Campbell
1348  Logan Woods               =  +0.26      166  |   +0.43 1076 |   -0.17 1808 |   -8.96 2225 |  Niagara
1349  Fynn Lastring             =  +0.26       90  |   +0.36 1154 |   -0.10 1701 |   +3.63 1230 |  New Mexico
1350  Harris Reynolds           =  +0.26       66  |   -0.16 1798 |   +0.42 1026 |   +7.96  924 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Jackson Rasmussen         =  +0.26       70  |   +0.39 1121 |   -0.13 1751 |  +18.48  325 |  Oregon St.
1352  Devon Pryor               =  +0.25      123  |   -0.05 1672 |   +0.30 1164 |   -1.59 1664 |  UTRGV
1353  Evan Sterck               =  +0.25      120  |   -0.17 1811 |   +0.43 1018 |   -7.69 2115 |  Jacksonville
1354  Diego Garavaglia          =  +0.25       79  |   +0.59  923 |   -0.34 2042 |  +14.10  534 |  Rutgers
1355  Gavin Headings            =  +0.25       96  |   +0.74  768 |   -0.49 2206 |   -6.10 2003 |  Cleveland St.
1356  Marcis Ponder             =  +0.25      136  |   +0.14 1440 |   +0.11 1406 |  +18.32  333 |  Florida St.
1357  Kyle Waltz                =  +0.25      113  |   +1.10  476 |   -0.85 2569 |   +6.04 1044 |  Miami (OH)
1358  Jaiden Martin             =  +0.25      107  |   +0.37 1138 |   -0.12 1731 |   +0.07 1513 |  Eastern Mich.
1359  Jacob Patrick             =  +0.25       62  |   +0.68  824 |   -0.44 2153 |  +12.44  636 |  SMU
1360  David Fuchs               =  +0.25      138  |   +0.32 1210 |   -0.07 1658 |   +5.78 1062 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Amire Robinson            =  +0.25       68  |   +0.21 1348 |   +0.04 1509 |   -2.80 1763 |  Oral Roberts
1362  Eze Wali                  =  +0.24      144  |   +0.12 1460 |   +0.13 1388 |   -2.40 1734 |  West Florida
1363  Josiah Johnson            =  +0.24      106  |   -0.80 2516 |   +1.04  398 |   -0.37 1560 |  UC Irvine
1364  Owen Bronston, Jr.        =  +0.24       85  |   +0.63  881 |   -0.39 2110 |   -6.04 1998 |  Cleveland St.
1365  Tyran Mason               =  +0.24      135  |   -0.74 2457 |   +0.98  439 |   -1.48 1655 |  ETSU
1366  Arturo Dean               =  +0.24      183  |   +0.75  749 |   -0.51 2237 |   +2.00 1361 |  UCF
1367  Alex Atkinson             =  +0.24      103  |   -1.38 2901 |   +1.62  131 |   +5.68 1069 |  Towson
1368  Izaiah Pasha              =  +0.24      139  |   +0.16 1406 |   +0.08 1453 |   +5.21 1103 |  Duquesne
1369  Joe Sayler                =  +0.24      164  |   +0.66  850 |   -0.42 2135 |   +2.66 1307 |  South Dakota St.
1370  Demarion Burch            =  +0.24       70  |   +0.29 1245 |   -0.05 1633 |  -10.45 2321 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Sebastian Akins           =  +0.24      109  |   -0.36 2025 |   +0.60  804 |   +0.00 1525 |  Washington St.
1372  Youssouf Singare          =  +0.23      105  |   -1.05 2700 |   +1.28  256 |  -18.89 2755 |  Wagner
1373  Jayce Nathaniel           =  +0.23      120  |   -0.18 1815 |   +0.41 1035 |   +0.65 1461 |  UIC
1374  Tony Duckett              =  +0.23      159  |   +0.26 1274 |   -0.03 1618 |   -1.78 1681 |  UC Riverside
1375  Jahki Gupton              =  +0.23       84  |   +1.81  147 |   -1.58 2984 |   -8.04 2134 |  Norfolk St.
1376  Jordan Smith Jr           =  +0.23      172  |   +0.72  789 |   -0.49 2211 |   +6.70  994 |  Arkansas
1377  Deng Deng                 =  +0.23       62  |   +0.55  967 |   -0.32 2016 |   +1.20 1420 |  Utah Valley
1378  Ashley Sims, II           =  +0.22      173  |   +0.41 1094 |   -0.18 1830 |  -12.32 2424 |  Southeastern La.
1379  Trevian Carson            =  +0.22       70  |   -0.78 2501 |   +1.01  423 |  +12.87  605 |  Cincinnati
1380  Derek Rollins             =  +0.22       83  |   +0.33 1201 |   -0.10 1704 |  -10.55 2328 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Quentin Heady             =  +0.22      106  |   +1.38  320 |   -1.15 2788 |  -12.33 2425 |  Bethune-Cookman
1382  Jordan Pickett            =  +0.22      145  |   -0.38 2046 |   +0.60  801 |  -11.81 2393 |  SIUE
1383  Adante’ Holiman           =  +0.22      143  |   +0.82  686 |   -0.61 2336 |   +6.28 1023 |  Old Dominion
1384  Dallas Hobbs              =  +0.22      143  |   +0.42 1078 |   -0.21 1848 |   -0.49 1572 |  Rice
1385  Cade Kelderman            =  +0.22      223  |   -0.04 1667 |   +0.26 1214 |   +0.57 1469 |  South Dakota
1386  Efe Demirel               =  +0.22      115  |   -0.16 1795 |   +0.38 1074 |  +12.43  637 |  Grand Canyon
1387  Justin Moore              =  +0.21      116  |   -0.24 1879 |   +0.45  977 |   -3.80 1836 |  Hofstra
1388  Ryan Curry                =  +0.21      219  |   -0.18 1813 |   +0.39 1063 |   -5.42 1951 |  Army West Point
1389  Macon Emory               =  +0.21      122  |   -0.07 1697 |   +0.29 1183 |   +4.56 1150 |  Tulsa
1390  Papa Amadou Kante         =  +0.21      115  |   +0.20 1358 |   +0.01 1542 |   -2.28 1726 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Alex Egbuonu              =  +0.21       78  |   +0.22 1335 |   -0.01 1572 |  +12.21  661 |  Marquette
1392  Brayden Boe               =  +0.21       85  |   +0.02 1586 |   +0.19 1303 |  +21.90  205 |  Utah St.
1393  Jamie Kaiser, Jr.         =  +0.21      214  |   -0.06 1682 |   +0.27 1201 |   +2.04 1357 |  Richmond
1394  Tahaad Pettiford          =  +0.21      175  |   +0.74  766 |   -0.53 2257 |   +6.09 1039 |  Auburn
1395  Chansey Willis Jr.        =  +0.21      150  |   +0.35 1172 |   -0.14 1768 |   -6.13 2004 |  Kent St.
1396  Latief Lorenzano-White    =  +0.21      168  |   +0.10 1480 |   +0.10 1423 |   -0.64 1585 |  Drexel
1397  Mathieu Grujicic          =  +0.20      136  |   +0.00 1613 |   +0.20 1289 |   -7.39 2083 |  Radford
1398  Jon Mekonnen              =  +0.20      132  |   +0.83  683 |   -0.62 2356 |   +3.21 1259 |  South Dakota St.
1399  Pop Isaacs                =  +0.20      197  |   +0.29 1239 |   -0.09 1674 |   +8.26  907 |  Oklahoma
1400  Jacob Meyer               =  +0.20      240  |   +0.11 1470 |   +0.09 1430 |   +2.21 1346 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Markus Pastorcic-Straun   =  +0.20       97  |   +0.56  962 |   -0.35 2065 |   +3.34 1252 |  IU Indy
1402  Tianhao (Howie) Wu        =  +0.20       65  |   +0.47 1025 |   -0.27 1947 |  -17.49 2703 |  Mississippi Val.
1403  Kellen Robinson           =  +0.20       71  |   -0.17 1806 |   +0.37 1077 |   -8.95 2224 |  Lindenwood
1404  Manasseh Stackhouse       =  +0.20      117  |   +0.80  704 |   -0.60 2325 |   +2.60 1309 |  IU Indy
1405  Sayon Keita               =  +0.20      116  |   +0.32 1207 |   -0.12 1735 |  +10.54  765 |  North Carolina
1406  Kalen Garry               =  +0.20       73  |   -0.66 2362 |   +0.85  550 |   +1.10 1429 |  South Dakota St.
1407  Bryce Slay                =  +0.20      230  |   -0.15 1790 |   +0.35 1099 |   +3.65 1228 |  Marshall
1408  Isaiah Miranda            =  +0.19       83  |   -0.46 2127 |   +0.65  756 |  -11.02 2358 |  Grambling
1409  Cal Liston                =  +0.19       76  |   -0.10 1721 |   +0.29 1184 |   +3.70 1224 |  VMI
1410  Chaze Harris              =  +0.19      122  |   +0.28 1257 |   -0.09 1678 |   +0.79 1451 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Edouard Benoit            =  +0.19      141  |   +0.97  560 |   -0.79 2513 |   +3.58 1238 |  Lehigh
1412  Jhett Carter              =  +0.19      106  |   +1.36  332 |   -1.17 2805 |   +1.04 1435 |  Wofford
1413  Tey Barbour               =  +0.19      189  |   +1.16  435 |   -0.98 2681 |   -4.40 1882 |  Harvard
1414  Curtis Stinson Jr.        =  +0.19      178  |   -0.74 2447 |   +0.92  488 |   -9.21 2240 |  Cleveland St.
1415  Frank Oguche              =  +0.19      125  |   +0.57  951 |   -0.38 2097 |   +2.53 1316 |  Charlotte
1416  Trevor Polite             =  +0.18      145  |   +1.75  168 |   -1.56 2978 |   -2.22 1720 |  NIU
1417  Vasileious Pourlidas      =  +0.18       72  |   +0.11 1472 |   +0.08 1457 |   +1.69 1383 |  N.C. A&T
1418  Jaden Slaughter           =  +0.18      123  |   +0.72  791 |   -0.53 2262 |   -2.13 1712 |  Sacred Heart
1419  Rashawn Inglemon          =  +0.18      227  |   +1.36  333 |   -1.18 2807 |   -3.68 1820 |  Campbell
1420  Charlie Dimmock           =  +0.18       68  |   +0.24 1312 |   -0.06 1639 |   -6.28 2021 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Jarred Hall               =  +0.18       97  |   +0.67  847 |   -0.49 2205 |   +1.04 1437 |  Middle Tenn.
1422  Triston Wilson            =  +0.18      165  |   +0.63  885 |   -0.45 2161 |   -9.65 2270 |  Presbyterian
1423  Malik Olafioye            =  +0.18      121  |   -0.15 1787 |   +0.33 1131 |  -10.25 2310 |  Chicago St.
1424  Jaylen Alexander          =  +0.18      116  |   -0.50 2182 |   +0.68  710 |   +2.37 1332 |  Kansas St.
1425  Dallas Thomas             =  +0.18      157  |   +0.62  891 |   -0.44 2147 |   +5.47 1084 |  Clemson
1426  David Simonovic           =  +0.18      162  |   +0.63  874 |   -0.46 2176 |   -1.55 1662 |  Drexel
1427  Elías Pálsson             =  +0.18       74  |   +0.28 1261 |   -0.10 1696 |  -11.10 2365 |  Detroit Mercy
1428  Jahvin Carter             =  +0.18      212  |   +0.71  804 |   -0.53 2254 |   +0.22 1500 |  Middle Tenn.
1429  Damarion Winston          =  +0.18       76  |   -1.41 2912 |   +1.58  145 |  -11.72 2390 |  A&M-Corpus Christi
1430  Jovan Milicevic           =  +0.18      175  |   -0.56 2258 |   +0.74  652 |  +11.85  683 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Kiyan Anthony             =  +0.18      161  |   +0.19 1372 |   -0.01 1584 |   +6.92  976 |  Syracuse
1432  Jaden Daughtry            =  +0.17       98  |   +0.51 1001 |   -0.34 2041 |   -0.79 1599 |  Stony Brook
1433  Jack Riley                =  +0.17      190  |   +0.19 1361 |   -0.02 1598 |   -5.40 1947 |  Western Ill.
1434  BJ Omot                   =  +0.17      149  |   -0.31 1957 |   +0.48  942 |   -4.82 1910 |  CSUN
1435  Josh Smith                =  +0.17      128  |   +0.53  979 |   -0.36 2067 |  -10.17 2306 |  Southern Ind.
1436  Aleks Szymczyk            =  +0.17       66  |   +0.04 1566 |   +0.14 1378 |   +3.63 1229 |  UC Davis
1437  Josh Jones                =  +0.17      140  |   -0.42 2088 |   +0.59  818 |   +0.30 1494 |  North Dakota
1438  Jonathan Moss             =  +0.17       70  |   -0.63 2333 |   +0.79  604 |   -0.98 1619 |  App State
1439  Ethan Simmon              =  +0.17       68  |   -1.05 2699 |   +1.22  288 |   -0.32 1554 |  Stony Brook
1440  Ali Diouf                 =  +0.16       81  |   +0.59  927 |   -0.42 2136 |   -6.87 2051 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Ty Pence                  =  +0.16      160  |   -0.57 2273 |   +0.74  655 |   +4.48 1156 |  Akron
1442  Misha Bednostin           =  +0.16       72  |   -0.37 2035 |   +0.54  868 |   -9.52 2260 |  Lafayette
1443  RJ Nance                  =  +0.16      133  |   -0.90 2595 |   +1.06  382 |   -1.81 1685 |  Portland
1444  Shane Blakeney            =  +0.16      107  |   +0.25 1292 |   -0.09 1684 |  +13.70  561 |  South Carolina
1445  Nehemiah Reedus           =  +0.16      106  |   -0.63 2337 |   +0.79  609 |   -9.79 2283 |  Delaware St.
1446  Zamoku Weluche-Ume        =  +0.15       87  |   -0.27 1910 |   +0.42 1021 |   +0.42 1489 |  Old Dominion
1447  Gabe Cupps                =  +0.15      149  |   -0.29 1930 |   +0.44  994 |   +2.41 1327 |  UIC
1448  Justin Johnson            =  +0.15      178  |   -0.73 2440 |   +0.88  519 |   -6.73 2042 |  LIU
1449  Dwayne Pierce             =  +0.15      167  |   +0.76  738 |   -0.61 2345 |   -8.44 2175 |  Grambling
1450  Dillon Tingler            =  +0.15       98  |   +0.53  978 |   -0.38 2096 |   +0.93 1442 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Tate McCubbin             =  +0.15      153  |   +1.27  377 |   -1.12 2768 |   -5.51 1960 |  UNI
1452  LeJuan Watts              =  +0.15      162  |   +0.85  663 |   -0.70 2441 |   +6.77  987 |  Washington
1453  Nils Cooper               =  +0.14      115  |   -0.45 2122 |   +0.60  805 |   -1.42 1649 |  UC Irvine
1454  Samson Reilly             =  +0.14      117  |   +0.97  562 |   -0.83 2554 |   -8.09 2138 |  Sacred Heart
1455  Arrinten Page             =  +0.14      117  |   -0.34 1997 |   +0.49  935 |   +5.19 1104 |  Providence
1456  Sean Cusano               =  +0.14       85  |   +0.68  835 |   -0.54 2267 |   +0.78 1452 |  Chattanooga
1457  Dasonte Bowen             =  +0.14      203  |   +0.83  674 |   -0.69 2431 |   +9.58  823 |  Penn St.
1458  Chudi Dioramma            =  +0.14       85  |   +0.93  594 |   -0.78 2510 |   +1.71 1380 |  CSU Bakersfield
1459  Dominykas Pleta           =  +0.14      104  |   -0.35 2006 |   +0.48  941 |  +11.59  693 |  Iowa St.
1460  Jordan Clayton            =  +0.14      154  |   +0.11 1469 |   +0.03 1518 |   +4.66 1144 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Peter Kramer              =  +0.14       98  |   +0.85  662 |   -0.71 2449 |   +3.57 1240 |  Lehigh
1462  Tyus Parrish-Tillman      =  +0.14      174  |   -0.64 2343 |   +0.77  623 |   -1.37 1645 |  UC Riverside
1463  Michael Belle             =  +0.13      113  |   +0.38 1123 |   -0.25 1910 |   +3.54 1242 |  VCU
1464  Saliou Niang              =  +0.13      208  |   +0.37 1141 |   -0.24 1894 |  +14.95  476 |  LSU
1465  Chris Morgan              =  +0.13       85  |   +0.06 1532 |   +0.07 1465 |   -2.94 1771 |  Purdue Fort Wayne
1466  Luca Ace-Nasteski         =  +0.13       83  |   +0.09 1504 |   +0.05 1500 |   -4.30 1872 |  Harvard
1467  Jaxson Ford               =  +0.13       92  |   -0.69 2402 |   +0.82  578 |   -4.43 1885 |  East Texas A&M
1468  Trey McKenney             =  +0.13      240  |   +1.29  366 |   -1.16 2791 |   +1.34 1410 |  Michigan
1469  Josh Pickett              =  +0.13      173  |   -0.76 2479 |   +0.89  507 |   -4.86 1912 |  LIU
1470  Jace Posey                =  +0.13      127  |   +0.29 1244 |   -0.16 1798 |   -1.61 1667 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Cam McDaniels             =  +0.13      139  |   -0.13 1760 |   +0.26 1220 |  +13.78  556 |  UTEP
1472  Isaiah Walter             =  +0.12      128  |   -0.18 1821 |   +0.31 1160 |   +1.26 1416 |  UMass Lowell
1473  Finley Bizjack            =  +0.12      155  |   +0.90  615 |   -0.77 2501 |   +8.24  909 |  West Virginia
1474  Chancellor Perkins        =  +0.12       71  |   +0.40 1107 |   -0.28 1951 |   -3.32 1794 |  Grambling
1475  Cian Medley               =  +0.12      241  |   -0.87 2574 |   +0.99  430 |   +4.14 1180 |  East Carolina
1476  Jerry Ashley Jr.          =  +0.12      153  |   +0.34 1181 |   -0.22 1869 |   -4.36 1879 |  Navy
1477  Daylon Dickerson          =  +0.12      122  |   +0.11 1466 |   +0.01 1559 |   -2.16 1715 |  West Florida
1478  Stefanos Spartalis        =  +0.12      187  |   -0.75 2464 |   +0.87  536 |  -12.64 2453 |  Monmouth
1479  Kai Simpson               =  +0.11      189  |   -0.18 1822 |   +0.30 1169 |   -8.70 2197 |  Northwestern St.
1480  Kyle Evans                =  +0.11      123  |   -0.37 2033 |   +0.49  937 |  +11.82  685 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Kam Craft                 =  +0.11      200  |   +0.58  933 |   -0.47 2191 |   +9.78  813 |  Georgia Tech
1482  Kelvin Odih               =  +0.11      118  |   -0.32 1973 |   +0.43 1010 |   +2.75 1296 |  Fordham
1483  Elijah Duval              =  +0.11      142  |   +0.27 1266 |   -0.16 1804 |   +3.03 1271 |  UAB
1484  Elijah Flowers            =  +0.11       79  |   -0.31 1947 |   +0.41 1029 |   -5.61 1973 |  Holy Cross
1485  Gioacchino Panzini        =  +0.11       70  |   -0.34 1990 |   +0.45  987 |   +0.57 1471 |  Cornell
1486  Carl Daughtery Jr.        =  +0.11      144  |   +0.43 1066 |   -0.32 2018 |   -0.78 1598 |  Kansas City
1487  Josh Ojianwuna            =  +0.11       83  |   +0.56  961 |   -0.45 2168 |   +8.51  900 |  Ohio St.
1488  Jon Mani                  =  +0.11      157  |   -0.35 2001 |   +0.45  980 |   -6.55 2034 |  UNC Greensboro
1489  Brendan Coyle             =  +0.10      213  |   +0.41 1093 |   -0.31 1991 |   +0.61 1464 |  Siena
1490  Derrion Reid              =  +0.10      189  |   +0.10 1477 |   -0.00 1569 |   +9.14  859 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Andrew Alekseyenko        =  +0.10      130  |   -0.55 2252 |   +0.65  745 |  -10.77 2339 |  Colgate
1492  Shey Eberwein             =  +0.10      110  |   +0.45 1047 |   -0.35 2064 |   +2.31 1337 |  UTSA
1493  Mike Williams III         =  +0.10       77  |   -0.50 2172 |   +0.59  810 |   +1.04 1438 |  Tulsa
1494  Will Shaver               =  +0.10      130  |   +0.08 1506 |   +0.01 1547 |   +0.42 1490 |  Samford
1495  James O'Donnell           =  +0.09       99  |   -0.15 1780 |   +0.24 1235 |   -2.00 1701 |  Portland
1496  Rob Dockery               =  +0.09      111  |   -0.31 1958 |   +0.40 1040 |   +4.31 1167 |  La Salle
1497  Mike Broxton jr           =  +0.09       87  |   +0.46 1038 |   -0.37 2086 |   +2.70 1301 |  UTSA
1498  Brett Freeman             =  +0.09       85  |   +0.01 1601 |   +0.08 1450 |   -4.33 1876 |  Tarleton St.
1499  Assane Diop               =  +0.09      174  |   +0.41 1097 |   -0.32 2006 |   -0.27 1548 |  Kansas City
1500  Jason Singleton           =  +0.09      138  |   +0.21 1344 |   -0.12 1732 |   -3.86 1841 |  Harvard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Martin Giant              =  +0.09       60  |   +0.73  780 |   -0.64 2372 |   -5.11 1923 |  UNC Greensboro
1502  Kai Rogers                =  +0.08       95  |   +0.04 1560 |   +0.05 1502 |   +6.61 1001 |  Oklahoma
1503  Mohamed Diakite           =  +0.08      197  |   +0.65  861 |   -0.57 2292 |   -6.32 2023 |  East Texas A&M
1504  Ryan Blount               =  +0.08       99  |   -0.41 2076 |   +0.49  928 |   -5.65 1977 |  Tulane
1505  Jarne Elouna Eyenga       =  +0.08       82  |   +1.09  482 |   -1.00 2694 |   -1.78 1680 |  Rice
1506  Aginaldo Neto             =  +0.08      190  |   +0.17 1382 |   -0.10 1689 |   +6.33 1017 |  Boise St.
1507  Alex Constanza            =  +0.08       96  |   +0.66  854 |   -0.58 2304 |   +0.51 1479 |  Pepperdine
1508  Nasir Mann                =  +0.08      249  |   +2.20   73 |   -2.13 3072 |   -7.80 2122 |  Queens (NC)
1509  Melvin Bell Jr.           =  +0.08      146  |   -0.49 2167 |   +0.57  830 |   -4.56 1894 |  North Dakota St.
1510  Michael Walz              =  +0.07      144  |   -0.22 1856 |   +0.29 1179 |   +3.46 1249 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Dante Censori-Hercules    =  +0.07      113  |   -0.45 2120 |   +0.52  883 |   -2.08 1705 |  Portland
1512  Momo Nkugwa               =  +0.07      117  |   +0.90  613 |   -0.83 2551 |   -1.55 1660 |  Vermont
1513  DeShawn Harris-Smith      =  +0.07      165  |   -0.07 1695 |   +0.14 1369 |   -5.59 1970 |  Delaware
1514  Max Alexander             =  +0.07      127  |   +0.24 1313 |   -0.16 1805 |   +3.89 1209 |  Houston Christian
1515  Howie Keene               =  +0.07      141  |   -0.36 2020 |   +0.43 1011 |   -3.49 1809 |  Montana St.
1516  Tayeshaun Smith           =  +0.07       83  |   -0.24 1881 |   +0.31 1156 |   -7.11 2064 |  Western Caro.
1517  Chidi Chiakwelu           =  +0.06      115  |   +0.29 1243 |   -0.23 1873 |   -8.59 2187 |  Presbyterian
1518  Lovro Urbiha              =  +0.06      149  |   +0.33 1196 |   -0.27 1941 |   +9.11  861 |  George Washington
1519  Trent Sisley              =  +0.06       72  |   +0.35 1163 |   -0.29 1976 |  +13.79  553 |  Indiana
1520  Yuto Yamanouchi-Williams  =  +0.06       92  |   -0.39 2054 |   +0.45  979 |  -10.87 2347 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Sherman Weatherspoon IV   =  +0.06       61  |   +0.09 1492 |   -0.03 1619 |   +3.05 1265 |  Utah Valley
1522  Dylan James               =  +0.06      134  |   -1.71 3006 |   +1.76  103 |  +12.25  658 |  George Washington
1523  Myles Rigsby              =  +0.06      184  |   -1.02 2686 |   +1.08  370 |   +2.82 1290 |  Tulsa
1524  Jasiah Jervis             =  +0.06      180  |   -0.49 2164 |   +0.55  857 |  +11.30  712 |  Michigan St.
1525  Jabri Fitzpatrick         =  +0.06      150  |   +0.51 1009 |   -0.45 2169 |   +1.60 1391 |  Eastern Mich.
1526  Johan Munch               =  +0.05      123  |   -0.08 1701 |   +0.13 1380 |   +9.22  848 |  SMU
1527  Cole Crissman             =  +0.05       77  |   -0.68 2396 |   +0.74  654 |   -0.56 1578 |  Ga. Southern
1528  Shadrak Lasu              =  +0.05      112  |   +0.04 1557 |   +0.01 1551 |   -4.65 1899 |  Eastern Ky.
1529  Rykan Woo                 =  +0.05       74  |   -0.09 1707 |   +0.14 1376 |   +1.57 1394 |  Brown
1530  Ryan Beasley              =  +0.05      204  |   +0.51 1002 |   -0.46 2182 |   +6.23 1030 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Fola Sodipo               =  +0.05       56  |   +0.82  691 |   -0.77 2495 |   -7.55 2098 |  Western Caro.
1532  Didier Maleng             =  +0.05       57  |   -0.70 2412 |   +0.75  640 |  -11.86 2397 |  Southern Ind.
1533  Binael Basil              =  +0.04       99  |   -0.55 2241 |   +0.59  812 |  -11.71 2389 |  A&M-Corpus Christi
1534  Drew Harris               =  +0.04      150  |   +0.08 1512 |   -0.04 1622 |   -0.98 1618 |  Howard
1535  Tanner Toolson            =  +0.04      191  |   +1.42  304 |   -1.38 2908 |  +10.83  741 |  TCU
1536  Trey Williams Jr          =  +0.04       67  |   -0.38 2036 |   +0.42 1028 |  +10.79  743 |  Missouri St.
1537  Caden Powell              =  +0.04      122  |   -0.79 2513 |   +0.83  562 |  +11.45  705 |  Baylor
1538  Milhan Charles            =  +0.04       94  |   +0.17 1399 |   -0.13 1745 |   +5.13 1111 |  Fla. Atlantic
1539  Katrelle Harmon           =  +0.03      142  |   -0.35 2003 |   +0.38 1070 |   +9.25  844 |  Creighton
1540  Isaiah Abraham            =  +0.03      189  |   +0.06 1530 |   -0.03 1611 |   +2.80 1293 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Max Pikaar                =  +0.03      184  |   +0.72  782 |   -0.70 2432 |   +1.09 1430 |  Southern Ill.
1542  Antonio Dorn              =  +0.03       60  |   +0.16 1404 |   -0.13 1752 |  +13.84  549 |  Wake Forest
1543  Quinton Perkins II        =  +0.03      202  |   +0.79  717 |   -0.76 2487 |   -8.94 2221 |  Mercer
1544  Jaylen Colon              =  +0.02      223  |   -0.03 1648 |   +0.05 1491 |   -0.25 1546 |  App State
1545  Jayden Dawson             =  +0.02      154  |   -0.11 1741 |   +0.14 1374 |   +4.14 1178 |  Loyola Chicago
1546  Trey Boyd III             =  +0.02       71  |   -0.11 1740 |   +0.13 1379 |   -7.86 2126 |  Hofstra
1547  Connor Teasley            =  +0.02       79  |   +0.35 1174 |   -0.32 2017 |  -15.91 2626 |  Bethune-Cookman
1548  Brandon Jennings          =  +0.02      173  |   +1.03  526 |   -1.01 2698 |   +1.97 1363 |  VCU
1549  Levi Ball                 =  +0.02      153  |   -0.12 1755 |   +0.15 1364 |   +2.63 1308 |  Kennesaw St.
1550  Chad Moodie               =  +0.02      161  |   +0.06 1535 |   -0.04 1624 |   +0.02 1517 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Nyk Lewis                 =  +0.02      207  |   +0.28 1256 |   -0.26 1928 |   +3.93 1203 |  VCU
1552  Chad Cook                 =  +0.02       87  |   -1.41 2914 |   +1.43  193 |   +0.46 1482 |  Richmond
1553  Khani Rooths              =  +0.02      156  |   -0.11 1738 |   +0.13 1387 |   +7.57  946 |  Oklahoma
1554  Abdullah Ahmed            =  +0.02       81  |   -1.43 2928 |   +1.45  182 |   +3.63 1233 |  Massachusetts
1555  Drew Steffe               =  +0.01      142  |   +0.19 1365 |   -0.18 1820 |   -8.26 2157 |  Buffalo
1556  Reid Ducharme             =  +0.01      200  |   +0.15 1418 |   -0.14 1767 |   +0.81 1448 |  Siena
1557  Devin Brown               =  +0.01       75  |   -0.86 2563 |   +0.87  532 |   -0.65 1586 |  Alabama A&M
1558  Dace Pleasant             =  +0.01       78  |   -1.11 2729 |   +1.12  340 |   -9.02 2229 |  Omaha
1559  Elijah Gertrude           =  +0.01      137  |   +0.12 1458 |   -0.10 1706 |  +13.84  548 |  Virginia
1560  Nino Carter-Smith         =  +0.01       73  |   +0.38 1130 |   -0.37 2077 |   -4.23 1865 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Cutter Sisk               =  +0.01      133  |   +0.68  827 |   -0.67 2404 |   -6.16 2008 |  Wofford
1562  Mister Dean               =  +0.01       62  |   -0.48 2152 |   +0.49  926 |   -5.25 1935 |  UCF
1563  Erwann Bussing            =  +0.01      100  |   -0.32 1969 |   +0.33 1139 |   -0.81 1601 |  UAlbany
1564  Aaron Womack III          =  +0.01      105  |   -0.92 2612 |   +0.93  478 |  -11.80 2392 |  Milwaukee
1565  Ebenezer Ogoh             =  +0.01       57  |   +0.00 1612 |   +0.01 1555 |  -15.31 2603 |  UMES
1566  KJ Martin Jr.             =  +0.01      138  |   +0.62  890 |   -0.61 2346 |   +4.82 1128 |  San Jose St.
1567  Guillaume Grotzinger      =  +0.01      175  |   -0.06 1679 |   +0.07 1473 |   +2.69 1303 |  Loyola Chicago
1568  Cameron Grant             =  +0.00      179  |   +0.54  975 |   -0.53 2259 |   -6.81 2048 |  UNC Greensboro
1569  Pace Prosser              =  +0.00      267  |   +1.05  509 |   -1.04 2721 |   +1.07 1432 |  Siena
1570  O'Marion Harvey           =  +0.00       70  |   +0.00 1607 |   +0.00 1562 |  -12.03 2410 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Caden Pierce              =  +0.00      166  |   -0.46 2130 |   +0.46  967 |   +6.67  997 |  Purdue
1572  Jordan Clark              =  +0.00      120  |   -0.41 2078 |   +0.41 1032 |  -12.34 2427 |  Montana
1573  Malick Diallo             =  +0.00       91  |   -0.85 2556 |   +0.85  549 |   +1.92 1365 |  Loyola Chicago
1574  Ruey Ruey                 =  +0.00      112  |   -0.12 1754 |   +0.13 1393 |   -8.55 2182 |  Niagara
1575  Korbin Dixon              =  -0.00       66  |   -0.37 2031 |   +0.37 1080 |   -1.84 1691 |  Elon
1576  Drew Haffner              =  -0.00       88  |   +0.58  934 |   -0.58 2314 |   -5.37 1943 |  Abilene Christian
1577  Jaden Johnson             =  -0.00      142  |   +1.30  359 |   -1.30 2871 |   -2.72 1759 |  La Salle
1578  Terron Garrett            =  -0.00      113  |   +0.57  949 |   -0.58 2302 |   +1.82 1372 |  Valparaiso
1579  Rory Hawke                =  -0.00       92  |   +0.86  653 |   -0.87 2588 |  +13.44  580 |  Saint Mary's (CA)
1580  Paul Jones III            =  -0.01      131  |   -0.13 1759 |   +0.12 1399 |   +4.01 1190 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Eren Banks                =  -0.01      178  |   +0.15 1423 |   -0.16 1803 |   +0.00 1526 |  App State
1582  Carson Johnson            =  -0.02      168  |   -0.52 2201 |   +0.51  913 |  -10.48 2323 |  Denver
1583  Conrad Martinez           =  -0.02       89  |   -0.24 1885 |   +0.23 1252 |   +8.98  872 |  High Point
1584  BJ Ranson                 =  -0.02      194  |   -0.44 2112 |   +0.43 1013 |   +4.76 1136 |  Saint Joseph's
1585  Fallou Diagne             =  -0.02       66  |   +0.75  747 |   -0.77 2499 |   -4.36 1880 |  Southern Miss.
1586  Oliver Spence             =  -0.02       82  |   +0.00 1611 |   -0.02 1599 |   -4.87 1913 |  Morgan St.
1587  Gabriel Ferreira          =  -0.02       89  |   -0.90 2597 |   +0.88  520 |   -8.70 2196 |  Radford
1588  Jaxon Richardson          =  -0.02      110  |   +0.23 1317 |   -0.25 1912 |   +9.28  843 |  Alabama
1589  Samuel Nosakhare          =  -0.02      130  |   -0.37 2030 |   +0.35 1106 |  -17.47 2700 |  Gardner-Webb
1590  Brad Longcor III          =  -0.02      202  |   +0.27 1268 |   -0.29 1979 |   +4.39 1160 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Kaden Cooper              =  -0.02      123  |   +0.16 1401 |   -0.18 1831 |   +6.47 1010 |  East Carolina
1592  Jordan Stiemke            =  -0.02      219  |   +0.54  972 |   -0.56 2286 |   -5.00 1920 |  Jacksonville St.
1593  Jayson Peterson           =  -0.02      108  |   -0.62 2328 |   +0.60  799 |   +2.21 1344 |  UTSA
1594  Kjay Bradley              =  -0.02      166  |   +0.40 1099 |   -0.43 2142 |   -0.35 1558 |  CSU Bakersfield
1595  Noah Treadwell            =  -0.02      153  |   -0.35 2013 |   +0.33 1137 |   -5.49 1956 |  South Carolina St.
1596  EJ Vernon                 =  -0.02      103  |   -0.73 2439 |   +0.71  689 |   +1.92 1366 |  Boston U.
1597  Amaree Abram              =  -0.03      145  |   -0.41 2073 |   +0.38 1069 |   -2.44 1735 |  Drexel
1598  Preston Vandermyde        =  -0.03       95  |   +0.03 1573 |   -0.06 1646 |  -15.19 2595 |  Utah Tech
1599  Ethan Taylor              =  -0.03       81  |   -0.29 1929 |   +0.26 1212 |  +11.34  710 |  Michigan St.
1600  Dezdrick Lindsay          =  -0.03      110  |   +0.03 1575 |   -0.06 1643 |   +1.01 1440 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Brycen Blaine             =  -0.03      217  |   -1.42 2919 |   +1.39  212 |   +3.84 1210 |  East Carolina
1602  Rodrigo Farias            =  -0.03       95  |   +0.08 1511 |   -0.11 1715 |   -2.10 1709 |  West Florida
1603  Davaughn Hueitt           =  -0.03       61  |   -0.22 1860 |   +0.19 1306 |   +0.12 1507 |  South Alabama
1604  Sheek Pearson             =  -0.03       68  |   +0.06 1534 |   -0.09 1675 |   +5.48 1083 |  Saint Louis
1605  Darius Washington III     =  -0.03      157  |   -0.32 1965 |   +0.29 1182 |   -7.62 2107 |  Coastal Carolina
1606  Caden Harris              =  -0.03       86  |   -0.01 1625 |   -0.02 1596 |  -11.19 2368 |  North Ala.
1607  Thomas Allard             =  -0.03      188  |   +0.90  609 |   -0.93 2632 |  +10.64  759 |  Penn St.
1608  Josiah Sanders            =  -0.03      197  |   -0.90 2593 |   +0.87  537 |   +1.23 1417 |  Colorado
1609  Julen Iturbe              =  -0.03      126  |   +0.48 1022 |   -0.51 2227 |   -3.57 1812 |  American
1610  Jayden Thomas             =  -0.03       70  |   +0.25 1302 |   -0.28 1953 |   -6.10 2002 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Owen Mackay               =  -0.03      154  |   +0.26 1276 |   -0.29 1981 |  -14.76 2581 |  Utah Tech
1612  Luke Hunger               =  -0.03      121  |   +0.96  570 |   -1.00 2687 |  +11.35  709 |  Boston College
1613  Felipe Minzer             =  -0.03      109  |   -0.90 2592 |   +0.86  541 |   -6.00 1994 |  Austin Peay
1614  Landon Vanderwarker       =  -0.03       69  |   -0.59 2286 |   +0.56  845 |   -6.95 2056 |  Kent St.
1615  Amar Amkou                =  -0.04       67  |   -1.08 2713 |   +1.04  395 |   -0.87 1605 |  North Texas
1616  DeAndre Craig             =  -0.04      149  |   +0.80  700 |   -0.84 2563 |   -3.70 1823 |  Purdue Fort Wayne
1617  Lathan Sommerville        =  -0.04      112  |   +0.02 1590 |   -0.05 1638 |   +6.11 1036 |  Washington
1618  Damari Wheeler-Thomas     =  -0.04      179  |   +0.77  726 |   -0.81 2536 |   +6.24 1029 |  Boise St.
1619  Josh Scott                =  -0.04      121  |   -0.06 1676 |   +0.02 1539 |   -8.56 2183 |  Lipscomb
1620  Kerem Konan               =  -0.04      186  |   +0.35 1176 |   -0.39 2105 |   +3.02 1272 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Kordrick Turner           =  -0.04      127  |   -0.44 2114 |   +0.40 1047 |   -7.26 2072 |  Northwestern St.
1622  Xander Alarie             =  -0.04       85  |   -1.32 2869 |   +1.28  260 |   +0.54 1475 |  Bradley
1623  Jaeden Roberts            =  -0.04      127  |   +0.04 1559 |   -0.08 1671 |   -8.35 2166 |  Western Caro.
1624  Victory Onuetu            =  -0.05       88  |   -1.27 2842 |   +1.22  283 |   +9.81  810 |  Wisconsin
1625  Kaleb Banks               =  -0.05      100  |   -0.40 2067 |   +0.36 1096 |   +0.45 1483 |  Tulsa
1626  Rickey Bradley            =  -0.05      189  |   -0.47 2144 |   +0.43 1017 |   +0.22 1501 |  VMI
1627  Hudson Ward               =  -0.05      130  |   +0.91  606 |   -0.96 2664 |   -4.89 1915 |  Idaho
1628  Mantas Kocanas            =  -0.05      100  |   +0.22 1337 |   -0.27 1936 |   +5.99 1047 |  California
1629  Bryson Lucas              =  -0.05      183  |   +1.46  287 |   -1.51 2960 |   -6.25 2018 |  FGCU
1630  Malik Messina-Moore       =  -0.05      187  |   +1.12  462 |   -1.17 2797 |   -3.44 1804 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Abdramane Siby            =  -0.05       90  |   +0.46 1034 |   -0.52 2238 |  +10.82  742 |  Syracuse
1632  Hugo Tidare               =  -0.05      175  |   +0.87  641 |   -0.92 2625 |   -8.84 2205 |  Lipscomb
1633  Yohann Sissoko            =  -0.05       74  |   -0.56 2255 |   +0.50  917 |   -5.43 1952 |  Long Beach St.
1634  Elhadji Diallo            =  -0.06       71  |   -0.86 2560 |   +0.80  594 |   +0.20 1502 |  UMass Lowell
1635  Khaafiq Myers             =  -0.06      203  |   -0.21 1842 |   +0.15 1359 |   +4.51 1154 |  Saint Joseph's
1636  Joson Sanon               =  -0.06      109  |   +0.47 1027 |   -0.53 2253 |   +7.87  933 |  West Virginia
1637  Duor Duor                 =  -0.06      108  |   -0.59 2284 |   +0.53  879 |  -11.88 2400 |  N.C. Central
1638  Dwayne Aristode           =  -0.06       79  |   +0.70  805 |   -0.77 2492 |   +4.16 1175 |  Oregon
1639  Omer Mayer                =  -0.07      106  |   -1.01 2676 |   +0.95  461 |   +6.42 1012 |  Purdue
1640  Marqus Marion             =  -0.07      121  |   -0.25 1897 |   +0.19 1308 |   -4.03 1852 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Cam Miles                 =  -0.07      217  |   +0.45 1044 |   -0.52 2244 |   +1.87 1370 |  UNLV
1642  Gage Lattimore            =  -0.07       91  |   -0.88 2580 |   +0.81  584 |   +1.31 1412 |  James Madison
1643  Turk Brown                =  -0.07      132  |   +0.68  836 |   -0.74 2476 |   -7.61 2104 |  FGCU
1644  Max Ortega                =  -0.07       60  |   -0.51 2190 |   +0.44  992 |  -13.20 2485 |  Loyola Maryland
1645  Gasper Skorjanc           =  -0.07      168  |   -1.46 2939 |   +1.39  209 |   -6.22 2014 |  East Texas A&M
1646  Myles Mayfield            =  -0.07      198  |   +0.31 1221 |   -0.38 2093 |  -10.14 2304 |  UNC Asheville
1647  Sean Logan                =  -0.07      182  |   -1.34 2878 |   +1.27  265 |   +5.07 1115 |  Saint Joseph's
1648  Cam Gillus                =  -0.07      205  |   -0.66 2369 |   +0.59  814 |   -1.37 1644 |  Howard
1649  Luke Laczkowski           =  -0.07       67  |   -0.08 1706 |   +0.01 1546 |   +2.42 1326 |  Saint Louis
1650  Jonas Boulefaa            =  -0.07       88  |   +0.68  830 |   -0.75 2485 |   +9.50  825 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Chase Konieczny           =  -0.08      186  |   +0.75  756 |   -0.82 2548 |   -6.01 1995 |  FGCU
1652  Grant Randall             =  -0.08      190  |   +0.60  916 |   -0.67 2408 |   +4.96 1121 |  Dayton
1653  Sebastian Robinson        =  -0.08      117  |   +1.17  431 |   -1.25 2843 |  -12.28 2419 |  A&M-Corpus Christi
1654  Junjie Wang               =  -0.08      134  |   -0.60 2294 |   +0.52  886 |   +4.24 1171 |  Massachusetts
1655  KaiMani Murdock           =  -0.08       82  |   -0.66 2363 |   +0.58  827 |  -10.72 2335 |  Lafayette
1656  Clayton Parker            =  -0.08      127  |   +1.37  322 |   -1.45 2941 |  -14.69 2573 |  Morehead St.
1657  Andre Mills               =  -0.08      159  |   +0.21 1343 |   -0.29 1975 |   +6.74  992 |  Maryland
1658  Josiah LeGree             =  -0.08      107  |   +0.52  990 |   -0.60 2332 |   +0.80 1449 |  UTSA
1659  Frederik Erichsen         =  -0.08      135  |   -0.76 2477 |   +0.68  719 |   -8.87 2207 |  Radford
1660  Chendall Weaver           =  -0.08       80  |   +0.72  783 |   -0.81 2530 |   +4.80 1131 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Ethan Croley              =  -0.08      177  |   +1.17  430 |   -1.26 2847 |   -4.45 1886 |  Jacksonville St.
1662  Jalik Dunkley             =  -0.09      115  |   +0.87  650 |   -0.95 2658 |  -13.00 2476 |  Robert Morris
1663  Nigel James Jr.           =  -0.09      169  |   -1.93 3051 |   +1.84   80 |   +8.55  898 |  Marquette
1664  Veniamin Abosi            =  -0.09      100  |   -1.25 2827 |   +1.16  321 |   +5.70 1067 |  UC Davis
1665  Alexander Daushvili       =  -0.09      146  |   -0.32 1977 |   +0.23 1245 |   -1.68 1673 |  VMI
1666  Abijah Franklin           =  -0.09      145  |   -0.10 1723 |   +0.01 1550 |   +5.73 1063 |  Furman
1667  Karter Knox               =  -0.09      139  |   +0.40 1105 |   -0.49 2207 |   +3.89 1207 |  Louisville
1668  Ore Odutayo               =  -0.09      195  |   -0.32 1971 |   +0.23 1256 |   -2.46 1740 |  Iona
1669  Will McClendon            =  -0.09      118  |   +0.07 1526 |   -0.16 1797 |   +1.66 1386 |  Pepperdine
1670  Mason Blazer              =  -0.09      133  |   +0.31 1217 |   -0.40 2114 |   +2.70 1302 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Max Iversen               =  -0.09      174  |   +0.55  965 |   -0.65 2379 |   -5.20 1933 |  North Dakota St.
1672  Jaden Bailes              =  -0.10       95  |   -0.17 1804 |   +0.07 1461 |   +5.48 1082 |  Seattle U
1673  Andrew Meadow             =  -0.10      126  |   +0.67  841 |   -0.77 2497 |   +4.99 1119 |  Oregon
1674  Tristan Thompson          =  -0.10      156  |   -0.61 2316 |   +0.52  899 |   -8.71 2198 |  Coastal Carolina
1675  Martay Barnes             =  -0.10       79  |   +0.09 1491 |   -0.19 1839 |  +15.81  439 |  Florida St.
1676  Sammie Yeanay             =  -0.10      128  |   -0.15 1788 |   +0.05 1489 |   +9.32  840 |  California
1677  John Squire               =  -0.10      167  |   -0.59 2285 |   +0.49  931 |   -2.29 1727 |  New Hampshire
1678  Tristan Gross             =  -0.10      144  |   -0.62 2324 |   +0.52  896 |   -9.16 2237 |  Radford
1679  Quintero Barnett          =  -0.10      223  |   -0.26 1905 |   +0.16 1347 |   -0.97 1617 |  Middle Tenn.
1680  Caleb Jones               =  -0.10      177  |   +2.29   64 |   -2.40 3091 |   -9.50 2256 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Leif Moeller              =  -0.10      194  |   -0.25 1890 |   +0.15 1362 |   +9.68  820 |  UTEP
1682  Eddrin Bronson            =  -0.11      146  |   -0.40 2060 |   +0.29 1174 |   -0.81 1602 |  The Citadel
1683  Miles Rose                =  -0.11       95  |   +1.26  386 |   -1.36 2897 |   -2.22 1721 |  UAlbany
1684  Rashaad Williams          =  -0.11      102  |   -0.46 2125 |   +0.35 1102 |   +0.02 1521 |  Ga. Southern
1685  Kameron Tinsley           =  -0.11      145  |   +0.46 1036 |   -0.57 2294 |   +0.12 1509 |  IU Indy
1686  David Simon               =  -0.11      103  |   +0.05 1549 |   -0.16 1790 |  -13.94 2534 |  West Ga.
1687  Wei Lin                   =  -0.11       99  |   +0.59  922 |   -0.70 2436 |   +5.27 1098 |  Oregon
1688  Juan Cranford, Jr.        =  -0.11      101  |   +0.69  815 |   -0.80 2525 |   +0.97 1441 |  Bowling Green
1689  Lucas Hobin               =  -0.11      178  |   +1.06  505 |   -1.17 2800 |   -3.63 1818 |  Air Force
1690  Makuei Riek               =  -0.11      150  |   -1.14 2758 |   +1.03  405 |   -1.60 1666 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Roddie Anderson III       =  -0.11      157  |   +0.19 1370 |   -0.30 1986 |   +4.83 1125 |  Seton Hall
1692  Jotham Nweke              =  -0.11       88  |   +0.17 1386 |   -0.29 1965 |   +4.32 1164 |  Old Dominion
1693  Tan Yildizoglu            =  -0.11      169  |   +0.09 1495 |   -0.21 1846 |   +1.70 1382 |  Siena
1694  LJ Smith                  =  -0.11      123  |   +0.03 1568 |   -0.15 1776 |   +8.54  899 |  Ohio St.
1695  Darryl Simmons II         =  -0.11       64  |   +0.15 1427 |   -0.26 1930 |  +12.59  625 |  Villanova
1696  Eternity Eguagie          =  -0.11      158  |   +0.30 1230 |   -0.41 2123 |   +0.34 1493 |  Rice
1697  Devyn Martin              =  -0.12       92  |   -0.38 2037 |   +0.26 1211 |   -1.39 1647 |  Lipscomb
1698  Justin Hinds              =  -0.12       87  |   +0.46 1039 |   -0.58 2305 |   -3.46 1806 |  Air Force
1699  Jordan Watford            =  -0.12      198  |   +1.85  132 |   -1.97 3055 |   -8.91 2214 |  Queens (NC)
1700  Linus Holmstrom           =  -0.12      143  |   +0.39 1114 |   -0.51 2235 |   -7.50 2094 |  Youngstown St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  TJ Nadeau                 =  -0.12      199  |   -0.11 1733 |   -0.01 1589 |   -4.25 1869 |  Tulane
1702  Tijan Saine Jr.           =  -0.12      198  |   +0.03 1571 |   -0.15 1786 |   +3.24 1258 |  FIU
1703  Tyrell Ward               =  -0.12       64  |   -0.29 1933 |   +0.17 1341 |   +3.12 1263 |  VCU
1704  Filip Borovicanin         =  -0.12      185  |   -0.65 2361 |   +0.53  875 |   +9.96  801 |  Xavier
1705  Jaylen Fenner             =  -0.13      197  |   -0.56 2257 |   +0.44  998 |   +5.89 1055 |  Louisiana Tech
1706  Ethan Sage                =  -0.13      110  |   +0.17 1398 |   -0.29 1974 |   +0.11 1511 |  Belmont
1707  SIMMMARTEN.SAADI          =  -0.13       71  |   +0.66  852 |   -0.79 2511 |   -9.07 2232 |  Central Ark.
1708  Kaseem Watson             =  -0.13      222  |   -1.02 2684 |   +0.89  505 |   +4.13 1181 |  East Carolina
1709  Christian Winborne        =  -0.13      138  |   +0.21 1346 |   -0.34 2039 |   -3.45 1805 |  Nicholls
1710  Nehemiah Lawrence         =  -0.13       89  |   -0.96 2633 |   +0.83  569 |  -10.77 2340 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Tristian Ford             =  -0.13      209  |   +0.91  599 |   -1.04 2718 |   +4.20 1172 |  Dayton
1712  Kyle Jorgensen            =  -0.13      194  |   +0.05 1551 |   -0.18 1821 |   +1.81 1374 |  Colorado St.
1713  Youssouf Traore           =  -0.13      120  |   +0.29 1238 |   -0.42 2132 |  +10.20  788 |  UTEP
1714  PHOENIX.WOODSON           =  -0.13       76  |   +0.11 1475 |   -0.24 1890 |   -7.00 2059 |  New Mexico St.
1715  Keegan Harvey             =  -0.13      209  |   -1.92 3050 |   +1.79   96 |   -5.49 1954 |  Bryant
1716  Kennedy Okpara            =  -0.13       70  |   +0.28 1263 |   -0.41 2119 |   -2.21 1718 |  Lipscomb
1717  Avery Thomas II           =  -0.13      146  |   -0.03 1656 |   -0.10 1699 |   +0.27 1497 |  Kennesaw St.
1718  James Graham              =  -0.13      179  |   -0.13 1763 |   -0.00 1567 |   +0.18 1504 |  Alabama A&M
1719  Brady Shoulders           =  -0.13      219  |   +0.44 1055 |   -0.58 2307 |   -9.93 2294 |  Mercer
1720  DJ Shine                  =  -0.14      177  |   -0.28 1921 |   +0.14 1367 |   -3.63 1817 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Josiah Dotzler            =  -0.14      196  |   +0.61  905 |   -0.75 2479 |   +0.47 1481 |  South Dakota
1722  Emanuel Richards          =  -0.14      128  |   -0.36 2019 |   +0.22 1267 |   +2.51 1319 |  Eastern Mich.
1723  Gus Etchison              =  -0.14      144  |   +0.51 1008 |   -0.65 2380 |   -0.04 1534 |  IU Indy
1724  Evan Haywood              =  -0.14      154  |   +0.44 1057 |   -0.58 2312 |   -1.44 1650 |  Pepperdine
1725  Kendyl Sanders            =  -0.14       66  |   +0.25 1291 |   -0.40 2112 |   +7.16  965 |  Mississippi St.
1726  Cornelius Robinson Jr.    =  -0.14       75  |   -0.58 2278 |   +0.44  995 |  -12.37 2432 |  Hampton
1727  Joshua Obiora             =  -0.14      146  |   +0.28 1247 |   -0.43 2143 |   -6.47 2027 |  Delaware St.
1728  Yoav Vitlem               =  -0.14      188  |   -1.02 2682 |   +0.88  527 |   +3.81 1214 |  San Francisco
1729  Bobby Montgomery Jr.      =  -0.14      155  |   -0.90 2601 |   +0.76  633 |   -4.67 1900 |  Binghamton
1730  Bryce Ruglass Dortch      =  -0.15       84  |   -0.48 2155 |   +0.34 1126 |   +7.25  960 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Maximo Adams              =  -0.15      142  |   -0.57 2266 |   +0.42 1019 |  +11.25  716 |  North Carolina
1732  Jacobe Whitted            =  -0.15       75  |   -0.09 1708 |   -0.06 1647 |   -8.58 2185 |  North Ala.
1733  Kevin Paul Jr.            =  -0.15       88  |   +0.16 1407 |   -0.31 1993 |   +2.21 1345 |  Alabama A&M
1734  Nedas Raupelis            =  -0.15      127  |   +0.17 1397 |   -0.32 2004 |   +9.29  842 |  Rhode Island
1735  JT Pettigrew              =  -0.15      139  |   +0.47 1031 |   -0.62 2354 |   +1.18 1423 |  Valparaiso
1736  Aaron Ekwere              =  -0.15      159  |   -0.07 1692 |   -0.08 1668 |   -0.21 1544 |  The Citadel
1737  Sentinel Moore            =  -0.15      134  |   +0.13 1446 |   -0.28 1960 |   -5.32 1939 |  Campbell
1738  Ashton Reynolds           =  -0.16      100  |   -0.35 2016 |   +0.19 1300 |  -10.28 2312 |  Central Conn. St.
1739  Leandro Gysel             =  -0.16      129  |   -0.36 2021 |   +0.20 1292 |  -12.67 2454 |  Le Moyne
1740  Mac Wrecke                =  -0.16       62  |   -0.98 2647 |   +0.82  582 |  -14.42 2560 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Sash Gavalyugov           =  -0.16      226  |   +0.41 1087 |   -0.57 2297 |   +4.32 1165 |  Santa Clara
1742  Peyton Smith              =  -0.16       94  |   -1.18 2791 |   +1.02  413 |   -4.08 1855 |  Fairfield
1743  Vincent Delano            =  -0.16      130  |   -0.51 2192 |   +0.35 1105 |  -10.77 2341 |  Northern Colo.
1744  Rashad King               =  -0.16      252  |   +0.51 1007 |   -0.67 2407 |   -7.13 2067 |  Northeastern
1745  Chuck Love III            =  -0.17      102  |   -0.52 2205 |   +0.36 1091 |   -5.52 1962 |  Austin Peay
1746  Courtland Muldrew         =  -0.17       87  |   -0.60 2302 |   +0.44  999 |  +10.09  794 |  Georgia Tech
1747  Jonathan Griman           =  -0.17       57  |   -0.24 1876 |   +0.07 1466 |   -2.89 1769 |  Arizona St.
1748  JRob Croy                 =  -0.17      137  |   +0.52  993 |   -0.68 2419 |  +13.32  589 |  Arizona St.
1749  Adam Oumiddoch            =  -0.17      102  |   +0.71  803 |   -0.87 2594 |  +10.36  781 |  Villanova
1750  Elijah Mahi               =  -0.17      171  |   +0.70  811 |   -0.87 2587 |   +4.78 1133 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Brandon Garrison          =  -0.17      140  |   +0.85  664 |   -1.02 2701 |  +10.72  749 |  Alabama
1752  Oskar Giltay              =  -0.17      101  |   -0.74 2446 |   +0.57  835 |   +4.75 1137 |  UConn
1753  Fredy-Salam Sylla         =  -0.17      127  |   -0.41 2085 |   +0.24 1232 |  -11.02 2359 |  Southern Ind.
1754  Nolan Winter              =  -0.17      172  |   +0.09 1502 |   -0.26 1927 |   +9.19  855 |  Wisconsin
1755  MJ Williams               =  -0.17      178  |   +0.75  755 |   -0.92 2622 |   -6.82 2049 |  Longwood
1756  Lucas Toukam              =  -0.17      150  |   +0.18 1376 |   -0.35 2063 |  -14.36 2557 |  Northern Ariz.
1757  Brandon McCreesh          =  -0.18      184  |   -1.06 2701 |   +0.88  523 |  -12.62 2449 |  UIW
1758  Carlos Varela             =  -0.18      153  |   +0.20 1356 |   -0.37 2088 |   -9.64 2269 |  UMBC
1759  Christian Green           =  -0.18      118  |   -1.23 2817 |   +1.05  388 |   -0.73 1591 |  SFA
1760  Jaylen Benard             =  -0.18      188  |   +0.11 1461 |   -0.30 1984 |   -6.18 2011 |  Longwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Dontrez Williams          =  -0.18      171  |   -0.05 1669 |   -0.14 1763 |   +1.35 1409 |  UNLV
1762  D'Aundre Samuels          =  -0.18       81  |   -0.63 2331 |   +0.44  991 |   +1.48 1399 |  Houston Christian
1763  Eli Wilborn               =  -0.18       79  |   -0.81 2526 |   +0.62  773 |   -6.59 2035 |  Merrimack
1764  Todd Brogna               =  -0.19      128  |   -0.47 2138 |   +0.28 1189 |   -8.43 2174 |  Merrimack
1765  Ace Buckner               =  -0.19      251  |   +1.40  312 |   -1.59 2987 |   +3.90 1205 |  Clemson
1766  Cole Cloer                =  -0.19      151  |   -0.40 2066 |   +0.21 1269 |   +9.77  814 |  Alabama
1767  Alex Mack                 =  -0.19      105  |   -0.58 2276 |   +0.39 1067 |   -9.88 2290 |  Canisius
1768  Cole Certa                =  -0.19      242  |   +0.47 1030 |   -0.66 2398 |   +4.14 1179 |  Clemson
1769  Farouk Muntari            =  -0.19       72  |   -0.80 2519 |   +0.61  789 |   -6.15 2006 |  Delaware St.
1770  Pape N'Diaye              =  -0.20       89  |   -0.65 2352 |   +0.45  982 |   -0.84 1603 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Noah Mendy                =  -0.20      147  |   -0.25 1887 |   +0.05 1498 |   +4.28 1169 |  FIU
1772  Jacob Beccles             =  -0.20      132  |   -0.06 1685 |   -0.13 1754 |   +0.73 1456 |  Cornell
1773  Evan Mahaffey             =  -0.20      173  |   -0.86 2562 |   +0.66  738 |   +2.53 1317 |  Akron
1774  Bryson Wheatfall          =  -0.20       80  |   -0.69 2399 |   +0.49  932 |  -12.53 2441 |  A&M-Corpus Christi
1775  Tate Laczkowski           =  -0.20      146  |   -0.02 1638 |   -0.18 1823 |   -8.20 2148 |  Army West Point
1776  Kajus Kublickas           =  -0.20      194  |   -0.07 1698 |   -0.12 1739 |   -2.63 1753 |  South Dakota
1777  Makai Kvamme              =  -0.20      209  |   +0.39 1119 |   -0.59 2318 |   -5.16 1929 |  Western Ill.
1778  Francis Chukwudebelu      =  -0.20       73  |   -0.43 2096 |   +0.22 1260 |   +2.73 1299 |  Santa Clara
1779  Gabrielius Jokubauskas    =  -0.20      114  |   +0.07 1524 |   -0.27 1942 |   -9.72 2273 |  Northern Ky.
1780  Jalyke Gaines-Wyatt       =  -0.20      254  |   +0.74  762 |   -0.94 2650 |   -4.36 1878 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Bo Ogden                  =  -0.20       81  |   -0.19 1834 |   -0.01 1576 |  +20.60  249 |  Texas
1782  Jermaine Washington       =  -0.20      169  |   -0.02 1631 |   -0.19 1833 |   -7.13 2066 |  New Mexico St.
1783  Simeon Wilcher            =  -0.21      150  |   -0.76 2474 |   +0.55  853 |   +5.55 1077 |  Seton Hall
1784  Michael Collins           =  -0.21       73  |   +0.28 1253 |   -0.49 2208 |   -0.41 1564 |  Lamar University
1785  Jalen Lyn                 =  -0.21      125  |   +0.58  929 |   -0.80 2520 |   -5.83 1987 |  Little Rock
1786  Landon Clark              =  -0.21      150  |   +0.40 1103 |   -0.61 2349 |   -1.40 1648 |  Princeton
1787  Ivan Juric                =  -0.21      199  |   +0.17 1390 |   -0.38 2102 |   +8.15  916 |  Penn St.
1788  Max Langenfeld            =  -0.22      191  |   +0.06 1536 |   -0.27 1949 |   -4.99 1919 |  Evansville
1789  Edwin Daniel              =  -0.22       71  |   -0.97 2641 |   +0.76  634 |   -1.22 1636 |  SFA
1790  Daniil Glazkov            =  -0.22       68  |   -0.92 2607 |   +0.70  695 |   -5.28 1936 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Tyler Wagner              =  -0.22       60  |   -0.52 2202 |   +0.31 1159 |   -4.56 1893 |  North Dakota
1792  Keshawn Fisher            =  -0.22      234  |   +1.08  486 |   -1.29 2870 |   -7.11 2065 |  Winthrop
1793  Bradyn Hubbard            =  -0.22      130  |   +0.43 1075 |   -0.64 2376 |   -3.73 1830 |  Little Rock
1794  Jasraj Gill               =  -0.22      140  |   -0.32 1974 |   +0.10 1426 |  -10.83 2345 |  Lafayette
1795  Sir Mohammed              =  -0.22       89  |   -0.42 2086 |   +0.19 1298 |   -6.73 2041 |  Penn
1796  JJ Kelly                  =  -0.22      150  |   -0.49 2159 |   +0.26 1206 |   +1.90 1368 |  UTSA
1797  Jordan Marsh              =  -0.22      106  |   -0.45 2116 |   +0.22 1261 |   +0.76 1453 |  Temple
1798  Najimi George             =  -0.22       72  |   -0.09 1713 |   -0.13 1757 |   -1.77 1679 |  Samford
1799  AJ Casey                  =  -0.22      105  |   -0.01 1624 |   -0.21 1855 |   +0.86 1446 |  Evansville
1800  Jalen Langsy              =  -0.23      266  |   +0.35 1166 |   -0.58 2310 |   +0.04 1516 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Ashton Williamson         =  -0.23       73  |   -0.04 1662 |   -0.19 1835 |   -6.94 2055 |  Purdue Fort Wayne
1802  Mookie Cook               =  -0.23      118  |   +0.56  963 |   -0.78 2508 |   +2.34 1335 |  San Jose St.
1803  Filip Malesevic           =  -0.23       77  |   +0.45 1046 |   -0.68 2417 |  +12.37  645 |  Arizona St.
1804  Derek Goodman             =  -0.23      186  |   +0.28 1254 |   -0.51 2231 |  -10.82 2344 |  Mercer
1805  Kedrick Curtis            =  -0.23      143  |   +1.20  417 |   -1.43 2936 |   -7.21 2069 |  Sacred Heart
1806  Teshaun Steele            =  -0.23      196  |   -1.16 2777 |   +0.93  480 |   -6.99 2058 |  New Haven
1807  Ethan Greenberg           =  -0.23      110  |   +0.17 1385 |   -0.41 2115 |   -7.24 2071 |  Air Force
1808  Cameron Love              =  -0.23       58  |   +0.31 1215 |   -0.55 2278 |   -4.59 1896 |  Kansas City
1809  Evan Stinson              =  -0.23      115  |   -0.11 1736 |   -0.12 1733 |   +4.16 1176 |  Stanford
1810  Keller Hanson             =  -0.24       60  |   -1.15 2765 |   +0.91  493 |   -7.47 2090 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Sami Pissis               =  -0.24      178  |   -0.12 1748 |   -0.12 1722 |   -0.30 1553 |  Alabama A&M
1812  Mambourou Mara            =  -0.24      115  |   -0.11 1739 |   -0.13 1741 |   +2.78 1295 |  Houston Christian
1813  Malik Ferguson            =  -0.24      133  |   -0.28 1924 |   +0.05 1501 |  -21.33 2849 |  Southern U.
1814  Connor Dubsky             =  -0.24      146  |   +1.18  427 |   -1.42 2928 |   -9.81 2284 |  UNC Asheville
1815  Stephaun Walker           =  -0.24      158  |   -0.83 2536 |   +0.59  816 |   -0.52 1576 |  Alabama A&M
1816  Jerimiyah Smith           =  -0.24       75  |   -0.44 2107 |   +0.20 1291 |   +2.71 1300 |  UT Arlington
1817  Julian Bowie              =  -0.24       68  |   +0.30 1223 |   -0.54 2273 |   +2.08 1355 |  Boise St.
1818  Cole Scherer              =  -0.24      168  |   -0.21 1849 |   -0.03 1613 |  -12.36 2429 |  Eastern Wash.
1819  Danilo Jovanovich         =  -0.24      195  |   -0.07 1693 |   -0.17 1811 |  -13.73 2513 |  Milwaukee
1820  Tamaje Izuagbe            =  -0.24       78  |   +1.18  426 |   -1.42 2930 |   -4.69 1902 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Derrick Green             =  -0.24      104  |   -1.12 2742 |   +0.88  522 |   -8.47 2177 |  Coastal Carolina
1822  Cbo Newton                =  -0.25      103  |   -0.10 1726 |   -0.14 1774 |   -7.31 2079 |  Tennessee Tech
1823  Cristian Sanon            =  -0.25      131  |   -0.76 2480 |   +0.51  903 |  -13.72 2512 |  N.C. Central
1824  Devin Williams            =  -0.25      113  |   +0.17 1388 |   -0.42 2129 |   +1.09 1431 |  Seton Hall
1825  Noah Williams             =  -0.25      153  |   -1.26 2836 |   +1.01  422 |   -3.21 1787 |  Bradley
1826  Jordan Gabriel            =  -0.25      147  |   -0.10 1729 |   -0.15 1779 |   +0.00 1527 |  Marist
1827  Zyree Collins             =  -0.25      127  |   -0.90 2594 |   +0.64  760 |   -5.74 1981 |  Austin Peay
1828  Kosy Akametu              =  -0.25      110  |   -0.46 2126 |   +0.20 1287 |   -6.17 2009 |  Iona
1829  B.B. Knight               =  -0.25       83  |   -0.28 1920 |   +0.03 1517 |   -1.52 1658 |  UTRGV
1830  Jack Payne                =  -0.26      215  |   -0.32 1975 |   +0.06 1475 |   -8.90 2210 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Thomas Bassong            =  -0.26      147  |   -0.62 2325 |   +0.36 1089 |   +6.59 1004 |  Mississippi St.
1832  Ian Inman                 =  -0.26      162  |   -0.36 2027 |   +0.10 1421 |   +1.17 1424 |  Colorado
1833  JaVaughn Hannah           =  -0.26      217  |   +0.44 1056 |   -0.70 2442 |   +4.78 1132 |  San Jose St.
1834  Ryan Sabol                =  -0.26       60  |   +0.03 1578 |   -0.29 1971 |   +7.25  962 |  Providence
1835  Kenyon Goodin             =  -0.26      216  |   -0.15 1789 |   -0.11 1712 |   -9.87 2289 |  Bellarmine
1836  Seth Hubbard              =  -0.26       97  |   -0.05 1674 |   -0.21 1852 |  -12.80 2463 |  Hampton
1837  Jordan Brathwaite         =  -0.26      208  |   -0.55 2246 |   +0.29 1180 |   -7.66 2111 |  Yale
1838  Aidan Losiewicz           =  -0.27       89  |   +0.08 1507 |   -0.35 2059 |   -9.46 2253 |  New Haven
1839  Jacob Huggins             =  -0.27      113  |   +0.03 1572 |   -0.30 1985 |   -1.84 1690 |  Princeton
1840  Declan Wucherpfennig      =  -0.27      170  |   -1.20 2807 |   +0.93  474 |   -3.87 1843 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Jamarion Batemon          =  -0.27      152  |   -0.18 1817 |   -0.09 1679 |   +8.70  889 |  Iowa St.
1842  Quinn Gibson              =  -0.27      152  |   +0.71  797 |   -0.98 2683 |   -2.39 1733 |  Cornell
1843  Luke Susko                =  -0.27      106  |   +0.01 1600 |   -0.28 1958 |   -0.92 1609 |  Southern Ill.
1844  Cameron Wallace           =  -0.27      152  |   +0.38 1124 |   -0.65 2385 |   -4.54 1891 |  Southern Miss.
1845  Preston Turner            =  -0.27      116  |   -1.71 3007 |   +1.43  188 |   +0.87 1445 |  UTSA
1846  Tom Beattie               =  -0.27       99  |   +0.63  880 |   -0.91 2618 |   -3.96 1847 |  UC San Diego
1847  Takai Simpkins            =  -0.27      221  |   +0.68  834 |   -0.95 2662 |   -8.09 2137 |  Lipscomb
1848  Bennett Basich            =  -0.28      108  |   -0.40 2068 |   +0.13 1389 |   -5.51 1959 |  NIU
1849  David Thomas              =  -0.28      217  |   +0.43 1072 |   -0.70 2443 |   +1.82 1373 |  Georgia St.
1850  Chase Cormier             =  -0.28      114  |   -0.63 2334 |   +0.35 1104 |   -2.09 1706 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Isaac Taveras             =  -0.28      186  |   -0.82 2531 |   +0.53  871 |   -2.85 1766 |  Southern Miss.
1852  Armonii Benjamin          =  -0.28       65  |   -0.44 2109 |   +0.16 1355 |  -22.85 2903 |  Southern U.
1853  Timotej Malovec           =  -0.28      114  |   -0.12 1752 |   -0.16 1799 |   -3.19 1785 |  Kansas St.
1854  Eli Sancomb               =  -0.28      196  |   +0.96  573 |   -1.24 2839 |   -0.18 1541 |  Liberty
1855  Quinn Costello            =  -0.28      168  |   +0.56  956 |   -0.85 2571 |   -0.73 1592 |  Michigan
1856  Myles Walker              =  -0.29       96  |   -0.28 1923 |   -0.01 1570 |   +0.02 1519 |  Nevada
1857  Noah Feddersen            =  -0.29      200  |   -0.49 2160 |   +0.20 1294 |   -0.01 1528 |  Colorado
1858  Bryce Ford                =  -0.29      101  |   +0.64  873 |   -0.93 2626 |   +9.11  862 |  Arizona St.
1859  Roddy Gayle Jr.           =  -0.29      195  |   -0.06 1683 |   -0.23 1875 |   -0.42 1566 |  Michigan
1860  Julius Thedford           =  -0.29       89  |   -0.01 1629 |   -0.28 1955 |   +3.83 1212 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Liutauras Lelevicius      =  -0.29      200  |   +0.60  913 |   -0.89 2604 |   +4.16 1174 |  Clemson
1862  Izaiah Day                =  -0.29       87  |   +0.89  625 |   -1.19 2812 |  -14.94 2586 |  Morehead St.
1863  Braelon Green             =  -0.30      157  |   -0.65 2353 |   +0.35 1101 |   +0.25 1498 |  Eastern Mich.
1864  Grant Chamberlain         =  -0.30       62  |   +0.32 1212 |   -0.62 2351 |  -21.17 2843 |  ULM
1865  Malik Mack                =  -0.30      242  |   +0.01 1595 |   -0.31 2000 |   +3.13 1261 |  Providence
1866  Jeremiah Cherry           =  -0.30      168  |   +0.52  992 |   -0.82 2544 |   +7.13  967 |  San Diego St.
1867  Ty Tabales                =  -0.30      146  |   -0.50 2184 |   +0.20 1290 |   -4.91 1916 |  Bryant
1868  Mason Fuentes             =  -0.30       57  |   -0.70 2414 |   +0.40 1044 |  -20.23 2800 |  Stetson
1869  Kaleb Glenn               =  -0.30      103  |   -1.25 2830 |   +0.95  462 |  +10.48  769 |  Michigan St.
1870  Ladji Coulibaly           =  -0.30       79  |   -0.57 2265 |   +0.27 1202 |   +3.52 1244 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  SAM.SIMMONS               =  -0.31       72  |   +0.14 1436 |   -0.45 2160 |   -3.97 1849 |  Richmond
1872  Steele Venters            =  -0.31      131  |   +0.67  849 |   -0.97 2675 |   +4.01 1193 |  Washington
1873  Demar Burton              =  -0.31       66  |   -0.15 1782 |   -0.16 1794 |  -30.44 3041 |  Eastern Ill.
1874  Chace Watley              =  -0.31      199  |   +0.39 1113 |   -0.70 2438 |   -6.51 2031 |  Wofford
1875  Samuel Obenjo             =  -0.31      148  |   -0.63 2338 |   +0.32 1143 |  -15.19 2594 |  Robert Morris
1876  JoJo Wallace              =  -0.31       96  |   +0.53  977 |   -0.84 2565 |   -7.35 2080 |  Sacred Heart
1877  Duran Parish              =  -0.31       62  |   -1.05 2698 |   +0.74  656 |  -22.01 2874 |  Southern U.
1878  Jacob Furphy              =  -0.31       71  |   +0.60  919 |   -0.91 2620 |   +5.67 1071 |  Boston College
1879  Riley Massey              =  -0.31      162  |   -0.40 2064 |   +0.09 1440 |   -6.19 2012 |  North Dakota St.
1880  John Broom                =  -0.31      180  |   +1.27  382 |   -1.58 2982 |   -0.19 1543 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Willan Marie-Anais        =  -0.32      121  |   +0.34 1183 |   -0.66 2391 |   -5.60 1972 |  Abilene Christian
1882  Isaiah Wilks              =  -0.32       72  |   -0.71 2422 |   +0.40 1048 |  -17.64 2709 |  Louisiana
1883  Thomas Zorbas             =  -0.32       67  |   -0.07 1691 |   -0.24 1902 |  -12.36 2430 |  Oral Roberts
1884  Jamari Piercy             =  -0.32      131  |   -1.33 2874 |   +1.01  420 |  -17.39 2696 |  Coppin St.
1885  Caleb Hollenbeck          =  -0.32      137  |   +1.08  488 |   -1.39 2915 |   +0.58 1468 |  Tennessee Tech
1886  Braydon Hawthorne         =  -0.32       91  |   +0.33 1192 |   -0.65 2381 |   +3.89 1208 |  Kentucky
1887  Ian Imegwu                =  -0.32       74  |   -0.18 1819 |   -0.14 1766 |   -2.66 1756 |  Cornell
1888  Jaylen Thompson           =  -0.32      110  |   -1.00 2665 |   +0.68  717 |   +2.54 1314 |  Pacific
1889  Anthony Thompson          =  -0.32      137  |   -0.34 1994 |   +0.02 1525 |   +6.36 1016 |  Ohio St.
1890  Ben Brown                 =  -0.32       90  |   -0.52 2204 |   +0.20 1285 |   +0.90 1443 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Daniel Rouzan             =  -0.32      112  |   +0.23 1322 |   -0.55 2277 |  -17.73 2713 |  Bethune-Cookman
1892  Amael L'Etang             =  -0.32      169  |   +0.25 1296 |   -0.57 2296 |   +3.93 1204 |  Dayton
1893  Babacar Faye              =  -0.32       70  |   -0.69 2406 |   +0.37 1078 |   +1.06 1433 |  Utah
1894  Maxim Logue               =  -0.33       72  |   -0.53 2220 |   +0.21 1277 |   -0.69 1589 |  Memphis
1895  Austin Ball               =  -0.33       67  |   -0.57 2267 |   +0.25 1230 |   -8.32 2160 |  Eastern Ky.
1896  Elias Obenyah             =  -0.33       71  |   -0.61 2306 |   +0.28 1193 |   -1.14 1629 |  Stanford
1897  RJ Jones                  =  -0.33       67  |   +0.28 1262 |   -0.60 2333 |   -4.41 1883 |  Washington St.
1898  Tiger Cuff                =  -0.33       82  |   -0.88 2584 |   +0.56  844 |   +1.89 1369 |  Hawaii
1899  TJ Johnson                =  -0.33      197  |   -0.35 2002 |   +0.02 1537 |   -0.41 1565 |  VMI
1900  AJ Abrams                 =  -0.33      134  |   -0.23 1865 |   -0.11 1710 |  -22.77 2901 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Patrick Tivnan Jr.        =  -0.33       76  |   -0.40 2065 |   +0.07 1469 |   -0.49 1574 |  Dartmouth
1902  Yakhya Diop               =  -0.33      123  |   -0.70 2410 |   +0.37 1084 |   -6.79 2045 |  Mount St. Mary's
1903  Tim Hall Jr.              =  -0.33       78  |   -0.92 2611 |   +0.59  819 |   -7.28 2077 |  West Florida
1904  Zoom Diallo               =  -0.34      166  |   -0.18 1816 |   -0.16 1792 |   +2.95 1281 |  Kentucky
1905  CJ Happy                  =  -0.34       66  |   -0.67 2386 |   +0.34 1127 |   -0.59 1580 |  Princeton
1906  U-Mier Graham             =  -0.34      216  |   -0.46 2132 |   +0.12 1395 |   -2.02 1702 |  UAlbany
1907  Amar Hot                  =  -0.34      101  |   +0.49 1015 |   -0.83 2557 |  -11.56 2384 |  East Texas A&M
1908  Ryan Kalambay             =  -0.34       95  |   -0.89 2591 |   +0.55  847 |   +2.95 1280 |  St. Bonaventure
1909  Jeremiah Evans            =  -0.34       66  |   -0.60 2291 |   +0.25 1223 |  -13.87 2528 |  Louisiana
1910  Bruce Branch III          =  -0.35      227  |   -0.57 2272 |   +0.23 1253 |   +9.43  831 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Zack Davidson             =  -0.35      136  |   -0.09 1716 |   -0.25 1919 |   +2.43 1325 |  Hawaii
1912  Rickey Ballard            =  -0.35      155  |   +1.28  370 |   -1.63 2999 |   -8.60 2190 |  Queens (NC)
1913  Tiefing Diawara           =  -0.35       70  |   +0.67  843 |   -1.02 2703 |   +5.68 1068 |  South Fla.
1914  Mateo Esmeraldo           =  -0.35      257  |   +0.54  974 |   -0.89 2601 |   -9.31 2246 |  Lipscomb
1915  JaJuan Nicholls           =  -0.35      142  |   -0.83 2539 |   +0.48  946 |  -14.70 2575 |  Southern Utah
1916  Isaiah Alexander          =  -0.35      162  |   -0.39 2052 |   +0.04 1510 |   -3.72 1827 |  West Florida
1917  Ja'Corey Lipkins          =  -0.35      149  |   -0.35 2004 |   -0.00 1568 |  -10.57 2330 |  UNC Asheville
1918  Thomas Batties II         =  -0.35      186  |   -1.02 2685 |   +0.67  727 |   -7.35 2082 |  Harvard
1919  Solomon Ominu             =  -0.35       78  |   -0.89 2590 |   +0.54  862 |  -13.89 2530 |  LSU New Orleans
1920  Treyson Anderson          =  -0.35      142  |   +0.47 1029 |   -0.82 2545 |   +6.32 1018 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Ty Davis                  =  -0.35      149  |   +0.93  590 |   -1.28 2860 |   -1.89 1696 |  Samford
1922  Ben Shtolzberg            =  -0.36       89  |   +0.24 1305 |   -0.60 2327 |   +9.56  824 |  Murray St.
1923  Grant Best                =  -0.36      192  |   -0.38 2045 |   +0.03 1520 |   -4.47 1888 |  Air Force
1924  Jah Hatchett              =  -0.36      129  |   -0.02 1642 |   -0.33 2030 |   -4.00 1850 |  Fairfield
1925  Kachi Nzeh                =  -0.36      131  |   -0.53 2209 |   +0.17 1337 |   -7.63 2108 |  Delaware
1926  Jackson Hicke             =  -0.36      201  |   -1.22 2813 |   +0.86  539 |   -1.00 1621 |  Princeton
1927  Randall Pettus II         =  -0.36      176  |   -0.56 2259 |   +0.20 1281 |   -4.77 1905 |  Elon
1928  Micah Smith               =  -0.36       91  |   -0.19 1825 |   -0.17 1817 |  -12.00 2408 |  West Ga.
1929  Justin McBride            =  -0.36       79  |   +0.10 1489 |   -0.46 2180 |   +2.16 1351 |  Kentucky
1930  Jozohn Price              =  -0.37       72  |   -0.07 1690 |   -0.30 1982 |  -16.22 2640 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Je'Shawn Stevenson        =  -0.37      134  |   +0.26 1284 |   -0.63 2358 |   +0.11 1510 |  North Texas
1932  Aiden Disu                =  -0.37      140  |   -1.15 2764 |   +0.78  610 |   -0.87 1604 |  Iona
1933  Brandon Arnold            =  -0.37       77  |   -0.85 2552 |   +0.48  949 |   -0.59 1579 |  Marist
1934  Cade Bennett              =  -0.37       83  |   +0.98  557 |   -1.35 2889 |  -15.79 2620 |  Northern Ariz.
1935  Michelangelo Oberti       =  -0.37      178  |   +0.90  614 |   -1.27 2854 |   +0.20 1503 |  Boston U.
1936  Felipe Patino             =  -0.37      102  |   -0.29 1935 |   -0.08 1664 |  -15.80 2621 |  Stonehill
1937  David Torresani           =  -0.37       76  |   -1.84 3039 |   +1.47  177 |   +6.89  979 |  San Diego St.
1938  Raúl Villar               =  -0.37      153  |   -0.03 1651 |   -0.34 2046 |   -6.29 2022 |  Elon
1939  Jared Taylor              =  -0.38       98  |   -1.10 2725 |   +0.72  676 |   -9.83 2286 |  Nicholls
1940  Jeremiah Jenkins          =  -0.38      205  |   -0.35 2017 |   -0.03 1607 |   -2.17 1716 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Filip Brankovic           =  -0.38       80  |   -0.76 2472 |   +0.38 1073 |   +5.06 1116 |  High Point
1942  Cam Lowe                  =  -0.38      140  |   +0.89  618 |   -1.28 2859 |  -12.55 2443 |  Wofford
1943  KK Robinson               =  -0.38       84  |   -0.26 1902 |   -0.12 1738 |   -9.57 2265 |  New Mexico St.
1944  Mikhail Dulkay            =  -0.39       62  |   -0.53 2221 |   +0.15 1361 |  -18.06 2723 |  Louisiana
1945  Matthew Hampton           =  -0.39      190  |   -0.31 1948 |   -0.08 1667 |   -0.90 1607 |  Chattanooga
1946  Dalman Alexander          =  -0.39      119  |   -0.16 1799 |   -0.22 1868 |  -14.77 2582 |  Morehead St.
1947  Kilian Brockhoff          =  -0.39       74  |   -0.21 1847 |   -0.18 1824 |   -4.79 1908 |  Eastern Mich.
1948  Lucius Gibson-Savadel     =  -0.39      150  |   -0.40 2069 |   +0.02 1540 |  -21.35 2851 |  UMES
1949  Brooklyn Hicks            =  -0.39      145  |   -0.54 2231 |   +0.15 1358 |   -4.75 1904 |  CSUN
1950  Brice Dessert             =  -0.39      141  |   -0.24 1873 |   -0.16 1796 |  +12.28  654 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Jaquan Womack             =  -0.40      203  |   -0.02 1643 |   -0.37 2090 |   +1.61 1390 |  Towson
1952  Kota Suttle Jr.           =  -0.40      102  |   -0.60 2300 |   +0.20 1283 |   -3.08 1780 |  UNLV
1953  EJ Mosley                 =  -0.40      129  |   -0.02 1634 |   -0.38 2095 |   -5.41 1949 |  Purdue Fort Wayne
1954  Rashaan Mbemba            =  -0.40      125  |   -0.54 2230 |   +0.14 1370 |   -1.17 1631 |  Colorado St.
1955  Trey Harris III           =  -0.40      101  |   +0.34 1187 |   -0.74 2471 |   -5.91 1992 |  Tarleton St.
1956  Jaiden Glover-Toscano     =  -0.40      180  |   -0.83 2542 |   +0.43 1016 |   +5.80 1060 |  Saint Joseph's
1957  Kevin Overton             =  -0.41      141  |   -0.90 2602 |   +0.50  923 |   +3.98 1198 |  Auburn
1958  Cam Ryans                 =  -0.41       65  |   -0.24 1877 |   -0.17 1810 |   -6.80 2047 |  Austin Peay
1959  Peyton Heiss              =  -0.41      125  |   -0.64 2348 |   +0.23 1247 |   -1.37 1643 |  IU Indy
1960  Amari McCottry            =  -0.41      203  |   -1.27 2843 |   +0.86  544 |   +1.19 1422 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  PJ Farmer                 =  -0.41      100  |   +0.93  593 |   -1.34 2886 |   -8.36 2168 |  Southeast Mo. St.
1962  Jeremiah Kwarteng         =  -0.41      148  |   -0.83 2537 |   +0.42 1024 |   -5.38 1944 |  Morgan St.
1963  Jordan Cain               =  -0.41       71  |   -1.12 2741 |   +0.71  682 |   -8.18 2147 |  Western Ill.
1964  Lyndell Buckingham Jr.    =  -0.41       77  |   -0.19 1831 |   -0.22 1863 |  -15.39 2606 |  Jacksonville
1965  Andy Sigiscar             =  -0.42      121  |   -0.61 2312 |   +0.20 1296 |   +3.67 1226 |  LMU (CA)
1966  Trey Lewis                =  -0.42      112  |   +0.03 1570 |   -0.45 2164 |  -12.32 2423 |  Ball St.
1967  Jaden Ghoreishi           =  -0.42       66  |   -1.19 2799 |   +0.77  622 |   +3.96 1200 |  Colorado St.
1968  Justin McCarter           =  -0.42       90  |   -0.20 1840 |   -0.22 1866 |   -8.42 2172 |  Eastern Ky.
1969  Truman Claytor IV         =  -0.42      282  |   -0.91 2604 |   +0.48  943 |   -2.23 1722 |  Ga. Southern
1970  Keith Richard             =  -0.43      165  |   -1.06 2704 |   +0.64  763 |   -4.59 1897 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Marvin Christie III       =  -0.43       67  |   -1.13 2746 |   +0.71  684 |   -6.15 2005 |  Jacksonville St.
1972  Ryan Abelman              =  -0.43      156  |   +1.66  201 |   -2.08 3065 |  -15.50 2611 |  Northern Ariz.
1973  Jaheem Webber             =  -0.43      118  |   -0.55 2237 |   +0.12 1402 |   -1.29 1639 |  Southern Ill.
1974  Nick Townsend             =  -0.43      259  |   -0.05 1670 |   -0.38 2100 |   +5.79 1061 |  Stanford
1975  Ryan Mela                 =  -0.43      159  |   -0.49 2169 |   +0.06 1476 |   -2.30 1728 |  Providence
1976  Tyler Mrus                =  -0.43      133  |   -0.55 2250 |   +0.12 1401 |   -0.60 1581 |  The Citadel
1977  Dhani Miller              =  -0.44      140  |   -0.78 2498 |   +0.34 1118 |   -8.25 2156 |  Kent St.
1978  Demetrius Lilley          =  -0.44      186  |   +0.32 1208 |   -0.76 2488 |   -2.09 1707 |  Binghamton
1979  Kaiden Bailey             =  -0.44       65  |   +0.13 1441 |   -0.57 2298 |   +6.84  980 |  Georgia Tech
1980  Marin Petkov              =  -0.44       71  |   -0.61 2314 |   +0.17 1331 |   -2.85 1767 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Shareef Jackson           =  -0.44      124  |   -0.20 1841 |   -0.23 1886 |  -11.71 2388 |  Lafayette
1982  Stephen Williams          =  -0.44      217  |   +0.80  701 |   -1.24 2834 |   -0.34 1557 |  South Alabama
1983  Ogbe Uagboe               =  -0.44       94  |   -0.50 2185 |   +0.06 1474 |  -10.53 2325 |  Cleveland St.
1984  Rene D'Amelio             =  -0.44      105  |   -0.54 2232 |   +0.10 1422 |   -6.01 1996 |  California Baptist
1985  Colt Langdon              =  -0.44       79  |   -0.44 2105 |   -0.01 1571 |   -0.49 1573 |  Marshall
1986  Babacar Sane              =  -0.45       71  |   -0.11 1732 |   -0.34 2043 |   +9.21  852 |  St. John's (NY)
1987  Kwame Evans Jr.           =  -0.45      123  |   -1.06 2703 |   +0.61  784 |   +6.76  989 |  Villanova
1988  Quentin Duncan            =  -0.45       78  |   -0.79 2506 |   +0.34 1124 |  -13.82 2524 |  NJIT
1989  Dayton Williams           =  -0.45       65  |   -0.56 2256 |   +0.11 1407 |   -0.02 1530 |  Loyola Chicago
1990  Caleb Zhu                 =  -0.45      106  |   -0.78 2495 |   +0.33 1140 |   -4.54 1892 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Alex Harper               =  -0.45       70  |   -0.50 2170 |   +0.04 1506 |  -12.52 2440 |  Charleston So.
1992  Landyn Colyer             =  -0.46      147  |   -0.73 2433 |   +0.27 1200 |   -2.44 1737 |  Middle Tenn.
1993  Tyler Kropp               =  -0.46       97  |   -0.85 2557 |   +0.40 1053 |   -4.11 1857 |  Washington St.
1994  Roger Fabrega Urpina      =  -0.46      191  |   +0.59  924 |   -1.05 2725 |   -1.65 1669 |  Fresno St.
1995  Jackson Paveletzke        =  -0.46      194  |   +0.38 1134 |   -0.84 2559 |   +1.11 1427 |  Ohio
1996  Charles Barnes            =  -0.46      126  |   +0.17 1381 |   -0.64 2369 |   -8.01 2132 |  UNC Greensboro
1997  MJ Russell                =  -0.46      122  |   -0.31 1950 |   -0.15 1785 |   -1.11 1625 |  SFA
1998  Jaylan Ouwinga            =  -0.46      188  |   -0.94 2624 |   +0.48  950 |   -3.19 1783 |  Toledo
1999  Troy Henderson            =  -0.46       88  |   -0.24 1886 |   -0.22 1860 |   +8.64  892 |  Tennessee
2000  Sebastian Mack            =  -0.46      229  |   +0.26 1278 |   -0.73 2456 |   -0.66 1587 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Sasha Savkov              =  -0.46      176  |   -0.21 1852 |   -0.25 1911 |   -1.21 1635 |  UT Martin
2002  Erik Taylor               =  -0.46       94  |   -0.17 1803 |   -0.30 1983 |  -12.71 2456 |  Presbyterian
2003  Issac Williamson          =  -0.47      130  |   -1.34 2880 |   +0.87  529 |   -3.37 1800 |  UNLV
2004  Julian Adigun             =  -0.47       57  |   -0.13 1764 |   -0.34 2034 |  -11.29 2374 |  Harvard
2005  Jake West                 =  -0.47      222  |   +0.50 1010 |   -0.97 2674 |   +2.91 1285 |  Northwestern
2006  Osmar Garcia-Araujo       =  -0.47       80  |   -0.24 1874 |   -0.23 1885 |   -5.97 1993 |  Liberty
2007  Robert Jennings           =  -0.47       76  |   -0.61 2305 |   +0.13 1382 |   +4.18 1173 |  Maryland
2008  Kristian Gonzalez         =  -0.47      104  |   -0.54 2228 |   +0.07 1472 |   -5.31 1938 |  Idaho
2009  Junseok Yeo               =  -0.47      175  |   -1.52 2958 |   +1.05  389 |   +6.84  982 |  Seattle U
2010  Larry Hughes II           =  -0.47       96  |   -1.03 2693 |   +0.56  842 |  -10.56 2329 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Cameron Williams          =  -0.47       78  |   +0.68  829 |   -1.16 2789 |  -10.89 2350 |  Kent St.
2012  Tucker Anderson           =  -0.48       98  |   -0.04 1663 |   -0.44 2155 |   -9.23 2244 |  Central Ark.
2013  Richie Rosa               =  -0.48      108  |   -1.15 2762 |   +0.67  728 |  -17.10 2686 |  Rider
2014  Amarri Monroe             =  -0.48      133  |   +0.56  960 |   -1.04 2714 |   +5.21 1102 |  Syracuse
2015  ArDarius Grayson          =  -0.48      149  |   +0.81  695 |   -1.29 2867 |  -14.39 2558 |  Weber St.
2016  Kevin Kearney             =  -0.48       81  |   -0.11 1734 |   -0.37 2087 |  -16.23 2642 |  Manhattan
2017  Doyel Cockrill III        =  -0.48      189  |   -0.62 2321 |   +0.14 1373 |   -7.41 2085 |  Nicholls
2018  Mikey Williams            =  -0.48       98  |   -1.50 2952 |   +1.02  417 |   -7.64 2109 |  Sacramento St.
2019  Anthony Gause             =  -0.48       86  |   -0.03 1658 |   -0.45 2163 |  -23.04 2909 |  Prairie View
2020  Nick Jefferson            =  -0.48      119  |   -1.01 2670 |   +0.52  890 |   -8.74 2199 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Brock Vice                =  -0.48      152  |   +0.37 1142 |   -0.85 2577 |   -2.10 1708 |  Kansas St.
2022  Michael Montano           =  -0.49       62  |   -0.23 1869 |   -0.26 1921 |  -12.28 2421 |  Southern Miss.
2023  Alessandro Perotti        =  -0.49       93  |   -0.66 2368 |   +0.17 1329 |   -8.24 2154 |  USC Upstate
2024  Isaac Dye                 =  -0.49      145  |   +0.91  603 |   -1.40 2918 |   -6.18 2010 |  Abilene Christian
2025  Elijah Saunders           =  -0.49       71  |   -0.22 1863 |   -0.27 1937 |   -5.60 1971 |  Providence
2026  Jack Smiley               =  -0.49      198  |   -0.26 1904 |   -0.23 1879 |   -1.18 1632 |  Belmont
2027  Arop Arop                 =  -0.49       59  |   +0.00 1610 |   -0.50 2213 |  -10.75 2337 |  Nicholls
2028  Brandin Cummings          =  -0.50       79  |   +0.87  639 |   -1.37 2903 |   -4.80 1909 |  Memphis
2029  Easton Reagan             =  -0.50      112  |   -1.31 2858 |   +0.81  588 |   -1.80 1683 |  UC Riverside
2030  Japhet Moupadele          =  -0.50      118  |   -0.67 2378 |   +0.17 1334 |   -9.82 2285 |  Youngstown St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Jacob Daniels             =  -0.50      173  |   +0.24 1303 |   -0.74 2467 |   -6.27 2019 |  Wofford
2032  Thiago Sucatzky           =  -0.50      164  |   +0.16 1412 |   -0.66 2390 |  -19.81 2788 |  Stetson
2033  Jeremy Nyakundi           =  -0.50       64  |   -0.46 2131 |   -0.04 1625 |  -29.86 3031 |  Ark.-Pine Bluff
2034  Hunter Te Ratana          =  -0.50      142  |   -0.94 2621 |   +0.44 1000 |  -15.25 2597 |  Mercyhurst
2035  Krystian Lewis            =  -0.50      240  |   -0.22 1861 |   -0.28 1959 |   -4.24 1867 |  Tulane
2036  Ralfs Rudusans            =  -0.51       69  |   -0.68 2389 |   +0.17 1340 |   -4.08 1856 |  Lehigh
2037  Justin Houser             =  -0.51      115  |   +0.03 1574 |   -0.54 2270 |   -8.24 2155 |  FGCU
2038  Ayden Johnson             =  -0.51      119  |   -0.53 2219 |   +0.02 1532 |   -9.14 2236 |  Merrimack
2039  Damone King               =  -0.52      100  |   -0.48 2150 |   -0.03 1620 |   -7.93 2129 |  Eastern Ky.
2040  Uriah Tenette             =  -0.52      171  |   -0.21 1846 |   -0.31 1990 |   +6.07 1040 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Malek Gomma               =  -0.52      122  |   -0.36 2026 |   -0.15 1783 |   +1.64 1388 |  Utah
2042  Isaiah Coleman            =  -0.52      146  |   +0.53  983 |   -1.05 2722 |   +2.27 1340 |  UTSA
2043  Tyler Weaver              =  -0.52       72  |   +0.01 1602 |   -0.53 2256 |   -5.86 1989 |  Utah Valley
2044  Nes Emeneke               =  -0.52       68  |   -0.98 2653 |   +0.46  968 |   -5.50 1958 |  UC Irvine
2045  Josh Pascarelli           =  -0.52      242  |   +0.30 1232 |   -0.82 2542 |   -0.62 1582 |  Colorado St.
2046  Jurian Dixon              =  -0.52       59  |   +0.11 1465 |   -0.64 2368 |  +12.20  662 |  Virginia
2047  Dennis Johnson III        =  -0.52      173  |   +0.26 1277 |   -0.79 2512 |  -10.52 2324 |  Portland St.
2048  Baboucarr Njie            =  -0.52      129  |   -0.77 2489 |   +0.25 1227 |   -2.26 1724 |  Temple
2049  Alier Maluk               =  -0.52       58  |   -0.03 1645 |   -0.50 2216 |  -11.56 2383 |  McNeese
2050  Aeneas Alexander          =  -0.52       72  |   +0.22 1333 |   -0.74 2474 |   -1.10 1624 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Brandon Stores Jr.        =  -0.52      198  |   -0.54 2222 |   +0.01 1549 |  -13.74 2516 |  NJIT
2052  Levi Valdo                =  -0.53      127  |   +0.30 1224 |   -0.83 2556 |   -9.77 2278 |  UNI
2053  Maurice Vassel            =  -0.53       70  |   -0.96 2637 |   +0.44 1002 |  -18.54 2741 |  N.C. Central
2054  Bryson Cokley             =  -0.53      167  |   -0.16 1801 |   -0.37 2078 |   -5.19 1931 |  Elon
2055  Deuce Jones               =  -0.53      186  |   +0.11 1464 |   -0.64 2374 |   +3.03 1270 |  UAB
2056  AJ Patterson              =  -0.53      104  |   -0.01 1627 |   -0.52 2242 |   -8.59 2189 |  Air Force
2057  Zion Sensley              =  -0.53      231  |   -0.10 1718 |   -0.44 2151 |   +4.00 1194 |  LMU (CA)
2058  Jaevian Alston            =  -0.53       59  |   -0.31 1952 |   -0.23 1872 |  -16.26 2644 |  Coastal Carolina
2059  Ethan Griffin             =  -0.53       93  |   -1.14 2752 |   +0.61  795 |  -24.00 2929 |  Alcorn
2060  Kaden Brown               =  -0.53      184  |   -1.10 2722 |   +0.56  838 |  -12.64 2452 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Brock Felder              =  -0.54       66  |   +1.00  545 |   -1.54 2968 |  -13.87 2529 |  Weber St.
2062  Samuel Mbingazo           =  -0.54       88  |   -0.22 1855 |   -0.32 2015 |  -14.64 2570 |  Jacksonville
2063  Jase Butler               =  -0.54      258  |   +0.34 1177 |   -0.88 2600 |   -0.76 1596 |  Colorado St.
2064  Olivier Rioux             =  -0.54       83  |   -0.40 2061 |   -0.14 1770 |   -5.49 1957 |  UC Irvine
2065  Zach Matulu               =  -0.54      150  |   +0.00 1608 |   -0.54 2275 |   -1.84 1692 |  UAlbany
2066  Mason Watkins             =  -0.54      177  |   -1.76 3021 |   +1.22  284 |  -10.90 2351 |  North Florida
2067  Davee Flowers             =  -0.54      109  |   -0.28 1916 |   -0.26 1932 |  -11.59 2386 |  Western Ill.
2068  Max Garcia-Plata          =  -0.55       90  |   -0.40 2058 |   -0.15 1778 |  -18.32 2732 |  UIW
2069  Axton Perry               =  -0.55       87  |   +0.49 1013 |   -1.04 2716 |  -11.03 2360 |  Southeast Mo. St.
2070  Ky Pernell                =  -0.55       59  |   -0.00 1617 |   -0.54 2272 |   +8.99  869 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Evan Ramsey               =  -0.55       92  |   -0.64 2349 |   +0.09 1432 |  -11.00 2356 |  Wofford
2072  Zach Kinziger             =  -0.55       86  |   +0.10 1478 |   -0.66 2392 |   +6.56 1007 |  Wisconsin
2073  Julius King, Jr.          =  -0.55       57  |   +0.16 1402 |   -0.72 2451 |  -10.43 2318 |  West Florida
2074  Lucas Lueth               =  -0.56      180  |   -0.10 1727 |   -0.46 2175 |   -5.55 1967 |  Penn
2075  Arterio Morris            =  -0.56       80  |   -0.66 2366 |   +0.10 1424 |  -19.42 2771 |  Tennessee St.
2076  Jose Roberto Tanchyn      =  -0.56      113  |   -0.06 1681 |   -0.50 2220 |   +2.51 1320 |  San Diego
2077  ND Okafor                 =  -0.56      102  |   -1.18 2792 |   +0.62  777 |   +3.98 1197 |  Mississippi St.
2078  Dalton Scantlebury        =  -0.56       93  |   +0.05 1552 |   -0.61 2341 |   -4.32 1874 |  Penn
2079  Jarron Talley             =  -0.56       60  |   -0.38 2047 |   -0.18 1825 |  -21.31 2847 |  North Ala.
2080  Ethan Marten-Coney        =  -0.56       67  |   -0.48 2154 |   -0.08 1669 |  -14.86 2584 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Ty-Laur Johnson           =  -0.56      105  |   -0.32 1966 |   -0.25 1908 |  -17.44 2698 |  Tennessee St.
2082  Kam Burton                =  -0.57      139  |   +1.06  503 |   -1.63 2997 |   -6.27 2020 |  La Salle
2083  Tylon Chatman             =  -0.57      163  |   -0.39 2056 |   -0.17 1815 |   -9.79 2282 |  UNC Asheville
2084  Davis Kern                =  -0.57      145  |   +0.26 1285 |   -0.83 2553 |   -0.90 1606 |  South Dakota St.
2085  Jayme Mitchell Jr.        =  -0.57       85  |   -1.06 2702 |   +0.49  939 |  -13.99 2538 |  Hampton
2086  Seth Amunrud              =  -0.57       59  |   -0.83 2550 |   +0.26 1208 |   -6.07 2000 |  Montana St.
2087  Josh Akpovwa              =  -0.57       64  |   -1.00 2669 |   +0.43 1009 |  -26.38 2990 |  Texas Southern
2088  Uchenna Amene             =  -0.58       63  |   -0.55 2249 |   -0.02 1601 |  -10.30 2313 |  Central Mich.
2089  Raphel Laurent            =  -0.58      142  |   +0.36 1158 |   -0.93 2631 |   -9.52 2259 |  Central Conn. St.
2090  Jalen Harper              =  -0.58       76  |   +0.16 1400 |   -0.74 2468 |   +7.84  934 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Nathan Kirk               =  -0.58       65  |   -0.29 1932 |   -0.29 1967 |   -6.74 2043 |  Iona
2092  Max Gaspa                 =  -0.58      136  |   -0.47 2143 |   -0.10 1709 |   -4.13 1859 |  Bradley
2093  Mason Lee                 =  -0.58      138  |   -0.27 1906 |   -0.31 1998 |   -5.25 1934 |  North Florida
2094  Mike Williams             =  -0.58      219  |   -0.81 2525 |   +0.23 1254 |  -19.35 2769 |  Jackson St.
2095  Trevion LaBeaux           =  -0.58       94  |   +0.16 1411 |   -0.74 2465 |   -2.85 1765 |  Western Ky.
2096  Gage Howard               =  -0.58      104  |   -0.69 2403 |   +0.11 1416 |  -11.85 2396 |  Loyola Maryland
2097  AJ Clark                  =  -0.58       58  |   -0.50 2186 |   -0.08 1662 |   -5.53 1964 |  VMI
2098  Zion Wilburn              =  -0.59       61  |   -0.17 1802 |   -0.42 2128 |   -1.46 1654 |  Georgia St.
2099  Dylan Godfrey             =  -0.59      175  |   +0.18 1379 |   -0.77 2494 |   -3.95 1846 |  Binghamton
2100  Anquan Boldin Jr.         =  -0.59      118  |   +0.06 1539 |   -0.64 2377 |  -12.15 2416 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Jack Medalie              =  -0.59       67  |   -0.17 1807 |   -0.42 2127 |  -13.74 2514 |  Stonehill
2102  CJ Geathers               =  -0.59       74  |   +1.43  296 |   -2.03 3061 |   -3.01 1774 |  Arkansas St.
2103  Miguel Allen              =  -0.59       66  |   -0.49 2162 |   -0.10 1708 |   -1.69 1674 |  Charlotte
2104  Huascar Cuevas            =  -0.60       63  |   -0.77 2484 |   +0.17 1338 |   -1.87 1695 |  FIU
2105  Christian Gibson          =  -0.60      155  |   +0.79  712 |   -1.39 2913 |  -16.95 2681 |  Utah Tech
2106  Dayton Forsythe           =  -0.60       83  |   -0.59 2287 |   -0.01 1581 |   +3.75 1217 |  Oklahoma
2107  Benicio Leons             =  -0.60       60  |   +0.41 1092 |   -1.01 2699 |   -8.23 2152 |  Stonehill
2108  Jaylin Craine             =  -0.61       57  |   -0.89 2587 |   +0.28 1190 |  -29.26 3024 |  Alcorn
2109  Josiah Sabino             =  -0.61      199  |   -0.47 2141 |   -0.14 1762 |  -11.43 2378 |  Manhattan
2110  Kelvin Amoako             =  -0.61      159  |   -0.20 1838 |   -0.41 2122 |   -7.65 2110 |  Youngstown St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Ognjen Stankovic          =  -0.61      173  |   -0.82 2532 |   +0.21 1274 |  -11.07 2361 |  Manhattan
2112  Clayton Jewell            =  -0.61       92  |   -0.30 1942 |   -0.32 2002 |  -13.99 2539 |  Southeast Mo. St.
2113  Hassan Washington         =  -0.61       82  |   -0.27 1909 |   -0.34 2050 |  -11.09 2364 |  Grambling
2114  Ray Adams                 =  -0.62       78  |   +0.16 1414 |   -0.77 2500 |   +2.27 1339 |  Seattle U
2115  Connor Dow                =  -0.62       57  |   -0.29 1938 |   -0.32 2019 |  -18.23 2727 |  Oral Roberts
2116  Tuscan Onuoha             =  -0.62       63  |   -0.78 2505 |   +0.16 1346 |  -24.12 2933 |  Florida A&M
2117  Ousmane Ndour             =  -0.62       85  |   +0.26 1288 |   -0.88 2595 |   -4.43 1884 |  North Texas
2118  Desmond Bellot Jr         =  -0.62       63  |   -1.10 2727 |   +0.48  945 |   -5.53 1963 |  Fordham
2119  Nate Malosa               =  -0.62      141  |   -1.08 2711 |   +0.45  978 |  -16.52 2657 |  Milwaukee
2120  KC Ugwuakazi              =  -0.63       95  |   -0.39 2055 |   -0.23 1883 |  -18.04 2722 |  Robert Morris


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Alex Bruskotter           =  -0.63      117  |   -0.67 2376 |   +0.04 1507 |  -15.71 2618 |  Cleveland St.
2122  AJ Rodriguez              =  -0.63      114  |   -0.65 2358 |   +0.02 1524 |  -23.08 2911 |  Wagner
2123  Alec Squires              =  -0.63       95  |   +0.27 1270 |   -0.90 2613 |   -0.30 1551 |  South Dakota St.
2124  Gio Sanford               =  -0.63      108  |   -0.46 2133 |   -0.17 1809 |  -14.61 2569 |  Southeastern La.
2125  Dalen Davis               =  -0.64      120  |   -0.57 2274 |   -0.06 1649 |   -5.34 1941 |  Princeton
2126  Amani Lyles               =  -0.64       77  |   -0.35 2015 |   -0.28 1963 |   +3.61 1236 |  Cincinnati
2127  Anthony Ruffolo           =  -0.64      191  |   -0.67 2374 |   +0.03 1516 |   -5.42 1950 |  Charleston So.
2128  Zoumana Traore            =  -0.64      156  |   -2.00 3061 |   +1.36  222 |   -8.82 2204 |  New Haven
2129  Zsombor Maronka           =  -0.65       96  |   +0.43 1064 |   -1.08 2746 |   +9.80  811 |  St. John's (NY)
2130  Cameron Elwer             =  -0.65      102  |   +0.18 1377 |   -0.83 2555 |   +1.41 1406 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Tyrese Lacey              =  -0.65      117  |   +0.22 1340 |   -0.86 2586 |   -7.78 2120 |  Little Rock
2132  Tristan Vukotic           =  -0.65       56  |   -0.24 1883 |   -0.41 2117 |   -7.84 2124 |  Rice
2133  Tim Walker                =  -0.65      128  |   -0.80 2515 |   +0.15 1365 |   -9.04 2231 |  New Haven
2134  Kam Sanders               =  -0.65      208  |   +1.23  401 |   -1.88 3042 |   -6.87 2052 |  Air Force
2135  Jamar Livingston          =  -0.65       96  |   -0.85 2553 |   +0.20 1295 |   -8.35 2164 |  Youngstown St.
2136  Jaquan Johnson            =  -0.65      112  |   -0.18 1814 |   -0.48 2197 |   +3.63 1232 |  Iowa St.
2137  Ryan Tolliver             =  -0.65      103  |   -0.59 2281 |   -0.07 1653 |  -16.29 2646 |  Northern Ky.
2138  Jaden Newell              =  -0.65       70  |   +0.38 1122 |   -1.04 2717 |  -17.80 2716 |  Jacksonville
2139  Jalen Haynes              =  -0.66       66  |   -0.72 2425 |   +0.06 1478 |   -1.87 1694 |  Dayton
2140  Chance Puryear            =  -0.66      138  |   -0.15 1779 |   -0.51 2229 |   -5.51 1961 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Da'Mori Lytch             =  -0.66      109  |   -0.02 1641 |   -0.64 2370 |   -4.52 1890 |  App State
2142  Noah Shelby               =  -0.66      194  |   +0.02 1587 |   -0.68 2412 |   +0.54 1474 |  UT Arlington
2143  Christian Jones           =  -0.66      108  |   -0.23 1872 |   -0.43 2141 |  -11.50 2380 |  Long Beach St.
2144  Amir Lindsey              =  -0.66      172  |   -0.03 1654 |   -0.63 2363 |   +2.55 1313 |  Fordham
2145  Eoin Dillon               =  -0.66      108  |   -0.44 2108 |   -0.22 1867 |   -2.65 1755 |  Belmont
2146  Elton James               =  -0.66       83  |   +0.27 1267 |   -0.94 2637 |   -7.28 2076 |  Ga. Southern
2147  Jaylen Curry              =  -0.66      165  |   -0.61 2307 |   -0.06 1640 |   +8.75  883 |  Virginia Tech
2148  Justin Burns              =  -0.66       84  |   -0.54 2229 |   -0.12 1737 |   +4.64 1145 |  Drake
2149  Bradey Henige             =  -0.66      146  |   +0.26 1286 |   -0.92 2623 |   -3.42 1803 |  Fresno St.
2150  Will Shortt               =  -0.67      131  |   -0.73 2436 |   +0.06 1480 |  -12.15 2415 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Owen Kelly                =  -0.67      133  |   -0.74 2451 |   +0.07 1464 |  -12.61 2446 |  Lafayette
2152  Dusan Eric                =  -0.67       77  |   -0.72 2427 |   +0.05 1497 |  -10.79 2342 |  Manhattan
2153  Tama Isaac                =  -0.67      125  |   -0.78 2504 |   +0.11 1408 |   -5.15 1927 |  UC Irvine
2154  Cam'Ron Fletcher          =  -0.67      119  |   -1.09 2717 |   +0.41 1030 |   +9.44  830 |  High Point
2155  Makhi Myles               =  -0.68       98  |   +0.69  817 |   -1.37 2902 |  -20.97 2835 |  Stetson
2156  Ismail Habib              =  -0.68      182  |   -0.57 2262 |   -0.11 1719 |  -12.73 2458 |  UIW
2157  Samu Adler                =  -0.68      127  |   -2.08 3069 |   +1.40  206 |   +4.73 1140 |  Butler
2158  Xavier Booker             =  -0.68       67  |   -0.59 2290 |   -0.09 1676 |   +1.11 1428 |  UCLA
2159  Donovan Hunter            =  -0.68      126  |   -0.28 1915 |   -0.41 2116 |  -16.55 2659 |  Southern Ind.
2160  Christian Alston          =  -0.69       74  |   +0.61  894 |   -1.30 2872 |  -21.99 2872 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  McCaden Adams             =  -0.69      203  |   +0.25 1293 |   -0.94 2647 |   -9.59 2268 |  Long Beach St.
2162  Jae'Coby Osborne          =  -0.69      182  |   -0.23 1870 |   -0.46 2178 |  -10.76 2338 |  New Mexico St.
2163  Ras Elijah Godbolt        =  -0.69      104  |   -0.99 2659 |   +0.30 1167 |  -16.45 2654 |  FDU
2164  Mason Jones               =  -0.69      125  |   -0.74 2452 |   +0.05 1499 |  -11.15 2367 |  Ball St.
2165  Ahmed Nedal Abdelrahman   =  -0.69      130  |   +0.15 1425 |   -0.84 2566 |  -19.63 2779 |  Texas Southern
2166  Gregory Lawson            =  -0.69       62  |   -0.54 2224 |   -0.16 1791 |   -6.47 2028 |  Eastern Mich.
2167  Jackson Cooper            =  -0.69      169  |   -0.46 2129 |   -0.24 1889 |   -4.73 1903 |  Indiana St.
2168  DJ Dudley                 =  -0.70      146  |   -0.61 2304 |   -0.09 1677 |  -12.08 2413 |  New Mexico St.
2169  Cole Kirouac              =  -0.70       73  |   -0.57 2269 |   -0.12 1734 |   +0.60 1465 |  Georgia Tech
2170  Mason Santiago            =  -0.70       60  |   -1.01 2677 |   +0.32 1151 |  -19.21 2764 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Aaron Bliss               =  -0.70       83  |   -0.12 1747 |   -0.58 2308 |  -19.66 2781 |  Utah Tech
2172  Chase DeGraffenried       =  -0.70      117  |   -0.52 2200 |   -0.18 1819 |  -14.89 2585 |  Southern Utah
2173  Cameron Holmes            =  -0.70      121  |   +0.09 1497 |   -0.79 2515 |   +4.39 1159 |  Arizona
2174  DaCory Porter             =  -0.70       59  |   +0.05 1547 |   -0.75 2484 |   -3.19 1784 |  Eastern Mich.
2175  Brandon Rechsteiner       =  -0.70      235  |   -0.16 1796 |   -0.54 2269 |   -0.95 1612 |  Kansas St.
2176  Josh Harris               =  -0.70      149  |   +0.35 1168 |   -1.05 2729 |   +3.68 1225 |  Fla. Atlantic
2177  Hassan Koureissi          =  -0.71      125  |   -1.23 2821 |   +0.53  878 |   -2.59 1751 |  Fordham
2178  Dom Aekins                =  -0.71      193  |   -0.76 2473 |   +0.05 1494 |   -8.47 2176 |  Youngstown St.
2179  Matthew Zobrist           =  -0.71       84  |   -0.19 1824 |   -0.52 2243 |   -5.84 1988 |  Belmont
2180  Alex Doyle                =  -0.71      132  |   -0.16 1792 |   -0.55 2280 |  -21.03 2838 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Jordyn Buchanan           =  -0.71      125  |   -0.49 2166 |   -0.22 1858 |   -1.61 1668 |  East Carolina
2182  Xavier Shegog             =  -0.71       67  |   -1.22 2811 |   +0.51  912 |  -20.63 2816 |  West Ga.
2183  Assane Mbaye              =  -0.71       76  |   -0.30 1944 |   -0.41 2118 |  -23.12 2915 |  Florida A&M
2184  Kaiden Myers              =  -0.71       59  |   -0.35 2008 |   -0.37 2079 |   -6.78 2044 |  Rice
2185  Jaden Winston             =  -0.72      170  |   -0.59 2283 |   -0.13 1744 |   +1.59 1393 |  Pacific
2186  Clen David Jacob Moore    =  -0.72       71  |   -0.04 1668 |   -0.67 2405 |  -13.80 2522 |  Merrimack
2187  Josiah Lawson             =  -0.72      117  |   -0.43 2097 |   -0.29 1972 |   -4.83 1911 |  Howard
2188  Christian Matos           =  -0.72       97  |   +0.43 1074 |   -1.15 2780 |   -7.47 2089 |  Chattanooga
2189  Robbie Long III           =  -0.72      126  |   -0.74 2453 |   +0.02 1533 |  -11.43 2379 |  Loyola Maryland
2190  Owen Larson               =  -0.72      169  |   -0.67 2381 |   -0.05 1634 |   +2.98 1276 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  KJ Garris Jr              =  -0.72      180  |   -0.03 1659 |   -0.69 2422 |  -15.87 2623 |  Robert Morris
2192  Ebo Wilson                =  -0.72       69  |   -0.64 2347 |   -0.08 1663 |  -23.09 2913 |  Jackson St.
2193  Timo George               =  -0.72      134  |   +0.02 1585 |   -0.74 2469 |   -6.45 2026 |  Portland
2194  Jake Blackburn            =  -0.72      105  |   -0.57 2261 |   -0.16 1789 |   -6.16 2007 |  Binghamton
2195  Trey Beamer               =  -0.72      204  |   -0.52 2195 |   -0.21 1849 |   +1.30 1413 |  FIU
2196  Will Feagles              =  -0.73       87  |   +0.21 1347 |   -0.94 2635 |   -1.91 1697 |  William & Mary
2197  Pedro Santos              =  -0.73      104  |   -0.64 2350 |   -0.08 1670 |   -8.48 2178 |  UAlbany
2198  Christian Valarezo        =  -0.73       88  |   +0.22 1328 |   -0.95 2657 |   -9.21 2241 |  West Florida
2199  DeShawn Gory              =  -0.73      213  |   -0.31 1953 |   -0.42 2130 |  +13.02  600 |  Oregon St.
2200  Isaiah Sullivan           =  -0.73      122  |   +0.60  914 |   -1.33 2884 |   -6.61 2037 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Abdou Khadre Kébé         =  -0.73      192  |   +0.04 1565 |   -0.77 2498 |   -9.78 2279 |  Mount St. Mary's
2202  Hunter Vaughn             =  -0.73      147  |   -0.94 2626 |   +0.21 1273 |   -6.80 2046 |  Western Ill.
2203  Donovan Oday              =  -0.74      206  |   +0.68  832 |   -1.42 2929 |   -4.03 1853 |  Troy
2204  Ndewedo Newbury           =  -0.74       99  |   -1.16 2772 |   +0.42 1022 |   +3.03 1269 |  San Francisco
2205  Julius Clark              =  -0.74       66  |   -0.98 2648 |   +0.24 1238 |  -14.27 2554 |  North Ala.
2206  Nick Coval                =  -0.74       72  |   -1.21 2808 |   +0.47  957 |   +0.52 1478 |  Davidson
2207  Felipe Quinones           =  -0.74      177  |   +0.46 1041 |   -1.20 2815 |   +1.48 1401 |  Fla. Atlantic
2208  Sebastian Hartmann        =  -0.74      165  |   -0.08 1703 |   -0.66 2396 |   -4.58 1895 |  Kansas City
2209  Collin Kuhl               =  -0.74      162  |   +0.77  733 |   -1.51 2961 |  -20.87 2828 |  Stetson
2210  Jayden Thomas             =  -0.74       93  |   +0.26 1279 |   -1.01 2695 |  -18.30 2731 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Anderson Diaz             =  -0.74      102  |   -0.14 1777 |   -0.60 2329 |   +5.89 1054 |  Alabama
2212  Alfred Worrell Jr.        =  -0.75      197  |   -1.18 2787 |   +0.43 1007 |   -5.63 1974 |  Morgan St.
2213  Elijah Brooks             =  -0.75      109  |   -0.41 2080 |   -0.33 2032 |   -8.65 2194 |  FGCU
2214  Jean Paul Ndong           =  -0.75       97  |   -0.65 2355 |   -0.10 1692 |  -12.37 2433 |  UMBC
2215  Andrej Shoshkikj          =  -0.75      141  |   +0.16 1413 |   -0.90 2612 |   +5.12 1112 |  South Fla.
2216  Cooper Kesler             =  -0.75      172  |   -0.53 2210 |   -0.22 1861 |  -13.04 2478 |  Lafayette
2217  Doyle Brown               =  -0.75       57  |   -0.67 2372 |   -0.08 1665 |  -21.75 2865 |  Northwestern St.
2218  Lionel Larvadain          =  -0.75       83  |   -0.86 2561 |   +0.10 1417 |  -25.98 2978 |  Southern U.
2219  Jaden Zimmerman           =  -0.75       81  |   +0.02 1580 |   -0.78 2503 |   +5.93 1051 |  Grand Canyon
2220  Jaylen Jones              =  -0.75      135  |   +0.46 1037 |   -1.21 2826 |  -17.81 2717 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Derek Edmond              =  -0.75      192  |   -0.76 2468 |   +0.00 1560 |  -10.20 2307 |  USC Upstate
2222  Stevie Elam               =  -0.75      125  |   +0.10 1485 |   -0.85 2575 |   +0.70 1457 |  Miami (OH)
2223  Ashton Walker             =  -0.75      150  |   -0.40 2062 |   -0.36 2066 |  -15.94 2627 |  Monmouth
2224  Jack Whitbourn            =  -0.75      142  |   -0.18 1820 |   -0.57 2301 |   -1.12 1626 |  Fordham
2225  Jalyn Patterson           =  -0.76      178  |   -1.33 2875 |   +0.58  828 |  -12.37 2431 |  USC Upstate
2226  Aaron Davis               =  -0.76       76  |   -0.88 2578 |   +0.12 1400 |  -17.39 2697 |  Hampton
2227  Meechie White             =  -0.76       94  |   -0.45 2123 |   -0.30 1988 |   -7.26 2074 |  Indiana St.
2228  Noah Otshudi              =  -0.76      248  |   -0.71 2418 |   -0.05 1635 |   -0.32 1555 |  Marshall
2229  Liam Koelsch              =  -0.76       98  |   +0.26 1283 |   -1.02 2706 |   -9.98 2296 |  Northeastern
2230  Tyler Jones               =  -0.76      279  |   -1.49 2949 |   +0.73  666 |   -3.87 1844 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Nick Petronio             =  -0.76      162  |   -0.33 1979 |   -0.44 2150 |   -8.92 2216 |  Delaware
2232  Christian Henry           =  -0.76      113  |   -0.69 2400 |   -0.08 1661 |  -10.30 2315 |  Kent St.
2233  Ante Beljan               =  -0.77       70  |   -0.09 1717 |   -0.67 2406 |   -9.89 2291 |  UNC Greensboro
2234  Louis Bond                =  -0.77      240  |   +0.15 1424 |   -0.92 2621 |   -8.61 2192 |  Northeastern
2235  Leo Ricketts              =  -0.77      165  |   -0.33 1984 |   -0.43 2146 |  -12.80 2464 |  Loyola Maryland
2236  James Morrow              =  -0.77      104  |   -0.52 2196 |   -0.25 1913 |  -14.50 2563 |  Jacksonville
2237  DJ Daniel                 =  -0.77       67  |   -0.17 1805 |   -0.60 2331 |  -20.33 2804 |  Gardner-Webb
2238  Carmelo Adkins            =  -0.77      195  |   -0.41 2084 |   -0.36 2069 |   -3.28 1790 |  Rice
2239  Mason Nicholson           =  -0.77       96  |   +0.17 1395 |   -0.94 2643 |   -4.37 1881 |  Georgia St.
2240  Davis Molnar              =  -0.77       65  |   -1.55 2965 |   +0.77  620 |   -2.52 1748 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Gustav Knudsen            =  -0.77      230  |   -1.18 2795 |   +0.41 1034 |   +2.43 1324 |  San Francisco
2242  Abdoulaye Fall            =  -0.78      171  |   -1.42 2922 |   +0.65  752 |   -5.82 1986 |  UAlbany
2243  Bastien Rieber            =  -0.78      150  |   -0.54 2223 |   -0.24 1897 |  -13.83 2526 |  Niagara
2244  Anthony Smith lll         =  -0.78      232  |   +1.33  347 |   -2.11 3069 |   -8.34 2161 |  Winthrop
2245  Darrion Baker             =  -0.78      101  |   -0.31 1961 |   -0.46 2186 |  -16.63 2662 |  SIUE
2246  Demari Williams           =  -0.78       73  |   +0.12 1453 |   -0.90 2611 |   -3.96 1848 |  UTSA
2247  Jael Martin               =  -0.78      129  |   -0.00 1619 |   -0.78 2504 |   -8.27 2158 |  CSUN
2248  Abdou Toure               =  -0.78       85  |   -0.33 1980 |   -0.46 2177 |   +7.19  964 |  Arkansas
2249  Kerrington Kiel           =  -0.79      158  |   +0.35 1173 |   -1.13 2777 |   -7.58 2100 |  Troy
2250  Andre Wright Jr.          =  -0.79      221  |   +0.01 1592 |   -0.80 2524 |   -8.52 2179 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Isaiah Griffin            =  -0.79      199  |   -0.70 2408 |   -0.09 1680 |  -19.84 2791 |  UMES
2252  Dionte Neal               =  -0.79      177  |   -0.28 1917 |   -0.51 2230 |   -9.49 2255 |  UNC Greensboro
2253  Mike White                =  -0.79       94  |   -0.61 2311 |   -0.18 1827 |  -20.50 2811 |  ULM
2254  Ross Candelino            =  -0.79      193  |   +0.19 1371 |   -0.98 2684 |   -2.34 1730 |  Fresno St.
2255  Trevor Frank              =  -0.79       58  |   -0.85 2551 |   +0.05 1490 |  -18.66 2746 |  Portland St.
2256  Ryan Bewley               =  -0.80      125  |   -0.55 2247 |   -0.24 1900 |  -14.42 2559 |  LIU
2257  Antoine Almuttar          =  -0.80      178  |   -0.06 1678 |   -0.74 2466 |  -12.35 2428 |  Northwestern St.
2258  Jayden Williams           =  -0.80      164  |   +0.25 1300 |   -1.04 2720 |   -3.70 1822 |  Ga. Southern
2259  Dre Kindell               =  -0.80      173  |   -0.28 1918 |   -0.52 2241 |   +2.41 1328 |  Drake
2260  Josh Baldwin              =  -0.80      128  |   -0.29 1931 |   -0.51 2233 |   -8.36 2167 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Stef van Bussel           =  -0.80      132  |   +0.61  900 |   -1.41 2926 |   -3.04 1775 |  South Dakota
2262  Malik Abdullahi           =  -0.80      116  |   -0.67 2375 |   -0.13 1759 |   -3.71 1826 |  Princeton
2263  Kaidon Rayfield           =  -0.80       95  |   -0.60 2292 |   -0.20 1845 |  -14.26 2553 |  Northern Colo.
2264  Pharrel Payne             =  -0.80      172  |   -0.60 2295 |   -0.20 1843 |   +1.99 1362 |  Maryland
2265  Cameron Simpson           =  -0.80       63  |   -0.55 2240 |   -0.26 1924 |  -15.27 2598 |  Nicholls
2266  Yaniel Rivera             =  -0.80      148  |   -0.55 2244 |   -0.25 1917 |   -9.45 2252 |  Abilene Christian
2267  Marcus Hall               =  -0.81      211  |   +0.07 1525 |   -0.87 2592 |  -13.05 2480 |  Green Bay
2268  Marcus Whitlock           =  -0.81      136  |   +0.45 1052 |   -1.25 2844 |   -3.83 1839 |  Middle Tenn.
2269  Bryson Wilson             =  -0.81       94  |   -1.14 2759 |   +0.33 1130 |  -15.51 2614 |  Saint Peter's
2270  Eli Rice                  =  -0.81       56  |   -0.99 2657 |   +0.18 1322 |  -12.80 2461 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Elijah Perkins            =  -0.81       80  |   -1.38 2899 |   +0.57  833 |  -16.74 2666 |  Saint Peter's
2272  Sublime Gbiegba           =  -0.81       68  |   +0.34 1188 |   -1.15 2786 |   -6.38 2024 |  Vermont
2273  Darius Kane               =  -0.82      140  |   +0.06 1540 |   -0.87 2593 |  -16.15 2636 |  N.C. Central
2274  Lincoln Goodwin           =  -0.82      157  |   +0.71  794 |   -1.53 2966 |   -1.57 1663 |  Kansas City
2275  Tyler McKinley            =  -0.82       87  |   -0.66 2365 |   -0.16 1795 |   -1.32 1640 |  Charlotte
2276  Jeromy Davis              =  -0.82      158  |   -0.21 1844 |   -0.61 2342 |   -4.67 1901 |  Ga. Southern
2277  Ozgur Cengiz              =  -0.82       83  |   -0.50 2173 |   -0.32 2012 |   -8.12 2142 |  Stony Brook
2278  Cheick Sylla              =  -0.82       64  |   -0.34 1995 |   -0.48 2199 |   -2.49 1743 |  Massachusetts
2279  Darnez Slater             =  -0.82       97  |   -1.45 2934 |   +0.63  770 |  -11.09 2363 |  Montana St.
2280  Tylis Jordan              =  -0.82      237  |   +0.43 1070 |   -1.25 2846 |   +6.90  978 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Andrew Alia               =  -0.83      134  |   +0.36 1162 |   -1.18 2809 |   -0.24 1545 |  Drake
2282  Always Wright             =  -0.83       60  |   -0.29 1936 |   -0.54 2265 |  -13.25 2488 |  UTRGV
2283  Anthony Igiede            =  -0.83      238  |   +0.22 1338 |   -1.04 2719 |   -5.59 1969 |  Southern Miss.
2284  Isaiah Brown              =  -0.83       64  |   -0.16 1800 |   -0.67 2402 |  -18.38 2733 |  North Florida
2285  Eli Greenberg             =  -0.83       97  |   -0.74 2445 |   -0.10 1697 |  -20.67 2820 |  Stonehill
2286  Mathok Majok              =  -0.83       75  |   -0.13 1761 |   -0.70 2439 |  -13.44 2495 |  Charleston So.
2287  Ryan Agarwal              =  -0.83      166  |   -0.85 2559 |   +0.02 1530 |   +0.02 1518 |  Loyola Chicago
2288  Anthony Brown Jr          =  -0.83       97  |   -0.86 2564 |   +0.03 1521 |   +9.46  829 |  Vanderbilt
2289  Cameron Hiatt             =  -0.83      117  |   -0.13 1762 |   -0.70 2440 |   -7.77 2118 |  Dartmouth
2290  Julius Halaifonua         =  -0.84      149  |   -0.31 1954 |   -0.52 2251 |   +4.47 1158 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Cade Orness               =  -0.84       94  |   -1.24 2823 |   +0.40 1042 |  -13.47 2496 |  Mount St. Mary's
2292  Wilguens Junior Exacte    =  -0.84      175  |   -0.47 2136 |   -0.37 2084 |  -11.25 2371 |  Mount St. Mary's
2293  Baasil Saunders           =  -0.84      148  |   -1.98 3058 |   +1.14  332 |  -20.48 2810 |  Coppin St.
2294  Greyson Uelmen            =  -0.84      208  |   +0.89  630 |   -1.73 3019 |   -8.91 2211 |  UNI
2295  Jaiden Haynes             =  -0.84      227  |   -0.73 2443 |   -0.10 1705 |   -8.76 2200 |  Youngstown St.
2296  Luka Skoric               =  -0.84      106  |   -0.78 2500 |   -0.06 1644 |   +3.02 1273 |  San Diego St.
2297  Jordan Ellerbee           =  -0.84      121  |   -1.10 2724 |   +0.26 1218 |   +2.93 1282 |  Butler
2298  Jackson Kiss              =  -0.84      132  |   -0.61 2308 |   -0.23 1881 |   -2.73 1760 |  UNLV
2299  Cam Amboree               =  -0.84       77  |   -0.76 2469 |   -0.08 1672 |  -26.55 2993 |  Southern U.
2300  Karon Boyd                =  -0.84      236  |   -0.63 2332 |   -0.22 1859 |  -10.45 2322 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Corey Caulker             =  -0.84      169  |   -0.19 1827 |   -0.65 2387 |   -0.71 1590 |  FIU
2302  EESHER.SINGH.SARAI        =  -0.84       98  |   +0.45 1050 |   -1.29 2869 |  -15.28 2599 |  Winthrop
2303  Gianni Cobb               =  -0.85      147  |   -1.29 2850 |   +0.44 1001 |  -14.42 2561 |  SIUE
2304  Camaren Sparrow           =  -0.85      189  |   -1.49 2947 |   +0.63  766 |  -18.83 2752 |  Coppin St.
2305  Shay Stephens             =  -0.85      111  |   -0.73 2437 |   -0.13 1740 |   -9.00 2228 |  Western Ill.
2306  Leon Horner               =  -0.85      172  |   +0.85  658 |   -1.71 3015 |   -6.67 2040 |  Jacksonville St.
2307  Ryan Pettis               =  -0.85       97  |   -0.86 2566 |   +0.01 1554 |  -23.42 2919 |  Wagner
2308  DeAndre Lewis             =  -0.86       88  |   +0.01 1591 |   -0.87 2591 |   -8.87 2208 |  Purdue Fort Wayne
2309  Dywane Chess              =  -0.86      182  |   -0.25 1891 |   -0.60 2335 |   -1.13 1627 |  Marist
2310  Dylan Sanders             =  -0.86      141  |   +0.01 1605 |   -0.86 2583 |  -17.00 2683 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Ben Ndour                 =  -0.86      132  |   -1.25 2831 |   +0.40 1052 |  -22.18 2884 |  Florida A&M
2312  Chris Komin               =  -0.86      171  |   +1.16  437 |   -2.02 3060 |  -16.39 2651 |  Northern Ariz.
2313  BB.WASHINGTON             =  -0.86       68  |   +0.27 1271 |   -1.13 2772 |  -12.05 2411 |  FGCU
2314  Josh Dixon                =  -0.86      125  |   +1.10  471 |   -1.97 3053 |   -4.97 1918 |  Ga. Southern
2315  Khalil Badru              =  -0.86       98  |   -0.11 1742 |   -0.75 2483 |   -6.02 1997 |  Vermont
2316  Malachi Moreno            =  -0.87      163  |   +0.77  730 |   -1.64 3002 |   +1.43 1404 |  Kentucky
2317  Nicholas Errica           =  -0.87       72  |   -0.50 2175 |   -0.37 2081 |  -11.63 2387 |  Charleston So.
2318  Eian Elmer                =  -0.87      148  |   -1.32 2867 |   +0.45  986 |   +7.55  948 |  Wisconsin
2319  Ryder Bradley             =  -0.87      180  |   +0.08 1509 |   -0.95 2656 |  -18.67 2747 |  Oakland
2320  Freddie Dilione V         =  -0.87      124  |   -1.57 2973 |   +0.70  701 |   +7.11  968 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Alfredo Addesa            =  -0.87       59  |   -0.55 2245 |   -0.32 2013 |   -9.02 2230 |  Lehigh
2322  Caleb Middleton           =  -0.88       90  |   -0.04 1664 |   -0.84 2561 |  -14.09 2544 |  Coastal Carolina
2323  Junior Sileu              =  -0.88       56  |   -1.35 2882 |   +0.47  962 |  -17.09 2685 |  Nicholls
2324  Mason Blackwood           =  -0.88       77  |   -0.51 2188 |   -0.37 2089 |   -3.06 1777 |  St. Bonaventure
2325  Colin Smith               =  -0.88       96  |   -1.40 2905 |   +0.52  900 |   -1.66 1670 |  Northwestern
2326  Delyle Williams           =  -0.88      149  |   -0.46 2135 |   -0.42 2125 |  -19.35 2768 |  Jackson St.
2327  Jeremy Lorenz             =  -0.88      206  |   +0.01 1593 |   -0.90 2607 |   -1.82 1688 |  St. Thomas (MN)
2328  Jayden Cooper             =  -0.88      110  |   -1.70 3005 |   +0.82  577 |   -9.42 2251 |  ETSU
2329  Aidan Able                =  -0.88      206  |   -0.52 2198 |   -0.36 2073 |  -12.22 2417 |  UMBC
2330  Jadin Collins-Roberts     =  -0.89      184  |   -0.54 2225 |   -0.35 2054 |   -0.68 1588 |  Marist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Marcus Banks              =  -0.89      137  |   -1.27 2846 |   +0.39 1065 |   -3.54 1810 |  The Citadel
2332  Jaxson Whitaker           =  -0.89      161  |   +1.33  346 |   -2.22 3082 |   -9.51 2257 |  Central Mich.
2333  Parker Seithel            =  -0.89       69  |   -0.72 2432 |   -0.16 1800 |  -19.80 2787 |  Lindenwood
2334  Nas Hart                  =  -0.89      153  |   -0.33 1983 |   -0.56 2283 |   -3.68 1821 |  Quinnipiac
2335  Wyatt Triestman           =  -0.89       78  |   -1.15 2768 |   +0.26 1215 |  -12.33 2426 |  Maine
2336  Noah Collier              =  -0.90      133  |   +0.17 1392 |   -1.07 2740 |   -5.29 1937 |  La Salle
2337  Brennan Miller            =  -0.90      116  |   -0.15 1786 |   -0.75 2478 |  -16.74 2667 |  SIUE
2338  Courtney Wallace          =  -0.90      200  |   -0.60 2303 |   -0.29 1978 |   -6.89 2053 |  Yale
2339  Quaran McPherson          =  -0.90      121  |   -0.78 2496 |   -0.12 1727 |  -14.18 2551 |  ULM
2340  Jalen StClair             =  -0.90       67  |   -0.28 1925 |   -0.61 2350 |  -12.63 2451 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Malachi Brown             =  -0.90      133  |   -0.88 2583 |   -0.02 1591 |  -11.92 2402 |  Western Caro.
2342  Nic Codie                 =  -0.90       90  |   -1.47 2942 |   +0.57  832 |   +2.23 1341 |  SMU
2343  Franck Emmou              =  -0.90      175  |   -0.53 2214 |   -0.37 2082 |   -7.42 2086 |  Tarleton St.
2344  David Bolden              =  -0.90      278  |   -1.16 2776 |   +0.26 1213 |  -14.10 2548 |  NJIT
2345  Bukky Oboye               =  -0.90      120  |   +0.00 1615 |   -0.90 2616 |   +2.82 1291 |  Auburn
2346  Thomas Duchamp            =  -0.90      137  |   -0.77 2486 |   -0.13 1753 |  -11.38 2376 |  East Texas A&M
2347  Azmar Abdullah            =  -0.90      208  |   -0.75 2465 |   -0.15 1782 |   -0.75 1595 |  Boston U.
2348  Dionjahe Thomas           =  -0.91       87  |   -0.48 2151 |   -0.42 2137 |  -16.85 2677 |  Northwestern St.
2349  Amare Hereford            =  -0.91      177  |   -0.08 1705 |   -0.82 2547 |  -15.90 2625 |  Milwaukee
2350  Kyle Marshall             =  -0.91      116  |   -0.68 2392 |   -0.23 1882 |  -15.45 2607 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Jayden Joseph             =  -0.91      116  |   -0.49 2161 |   -0.42 2133 |  -20.97 2834 |  Florida A&M
2352  Vinny Sigona              =  -0.91      131  |   -0.47 2145 |   -0.44 2152 |  -16.72 2663 |  Canisius
2353  Victor Valdes             =  -0.91      141  |   +0.02 1583 |   -0.94 2638 |   +5.25 1099 |  Georgia Tech
2354  Marcus Wilson             =  -0.92       97  |   -1.02 2683 |   +0.10 1427 |  -12.00 2409 |  Sacramento St.
2355  Jamil Miller              =  -0.92      188  |   -0.98 2650 |   +0.06 1483 |  -15.06 2589 |  Eastern Wash.
2356  Clayton Mpiana            =  -0.92       77  |   +0.01 1596 |   -0.94 2634 |  -20.36 2806 |  Montana
2357  Ethan Potter              =  -0.92      157  |   +0.01 1597 |   -0.94 2633 |  -18.64 2745 |  Utah Tech
2358  Jasteven Walker           =  -0.92       62  |   -0.35 2010 |   -0.58 2306 |  -22.40 2890 |  Alabama St.
2359  Samuel Dada               =  -0.93       93  |   +0.33 1194 |   -1.26 2849 |  -13.23 2487 |  Western Caro.
2360  Mathis Courbon            =  -0.93      101  |   -1.18 2793 |   +0.26 1217 |   +5.89 1053 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Robert Hinton             =  -0.93      186  |   +0.33 1198 |   -1.26 2848 |   -8.13 2143 |  Harvard
2362  Daivion Traylor           =  -0.93      168  |   +0.00 1609 |   -0.93 2630 |   -9.22 2243 |  Western Ill.
2363  Rashund Washington Jr     =  -0.93      164  |   -0.33 1981 |   -0.60 2328 |   -1.23 1637 |  UIC
2364  Chris Lockett Jr.         =  -0.93      227  |   +0.28 1252 |   -1.21 2822 |   -6.83 2050 |  Jacksonville St.
2365  Clarence Payia            =  -0.93       96  |   -0.18 1818 |   -0.76 2486 |  -16.87 2678 |  Green Bay
2366  Lewis Walker              =  -0.94      116  |   +0.37 1135 |   -1.31 2876 |   +0.45 1484 |  UCF
2367  Dan Civello               =  -0.94       79  |   -0.17 1810 |   -0.76 2491 |  -10.42 2317 |  Dartmouth
2368  Desmond Williams          =  -0.94       70  |   -0.14 1768 |   -0.81 2529 |   -5.33 1940 |  South Alabama
2369  Tycen McDaniels           =  -0.94      130  |   -0.76 2470 |   -0.19 1832 |   -2.48 1742 |  UT Arlington
2370  Josh Hayes                =  -0.94       98  |   -0.35 2009 |   -0.59 2324 |   -8.91 2212 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Colby Duggan              =  -0.94      121  |   -1.03 2689 |   +0.08 1445 |   +9.22  849 |  Boston College
2372  Cameron Johnson           =  -0.95      196  |   -1.25 2833 |   +0.31 1155 |  -12.87 2467 |  Mercyhurst
2373  Tanner Thomas             =  -0.95      127  |   -1.09 2718 |   +0.14 1368 |  -10.09 2300 |  Hofstra
2374  Jacob Hogarth             =  -0.95       78  |   -0.67 2384 |   -0.28 1956 |   -5.57 1968 |  James Madison
2375  Antonio Shannon           =  -0.95      125  |   +0.30 1236 |   -1.25 2841 |  -13.26 2489 |  Grambling
2376  Trey Moss                 =  -0.95      119  |   -0.20 1837 |   -0.75 2481 |   -7.73 2116 |  La Salle
2377  Caleb Crawford            =  -0.95       91  |   -0.60 2298 |   -0.35 2061 |  -11.89 2401 |  Maine
2378  Caden Diggs               =  -0.95       85  |   -0.14 1769 |   -0.82 2540 |  -10.30 2316 |  Troy
2379  Shamiere Green            =  -0.95      169  |   -1.16 2771 |   +0.20 1280 |  -13.97 2537 |  Lindenwood
2380  Riley Parker              =  -0.96      187  |   +0.04 1555 |   -1.00 2689 |   -5.54 1966 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Jaiun Simon               =  -0.96       80  |   -0.83 2540 |   -0.13 1748 |   -1.46 1653 |  Dayton
2382  Dayan Nessah              =  -0.96      150  |   -0.73 2441 |   -0.23 1876 |   -0.16 1540 |  Loyola Chicago
2383  Victor Yimga Moukouri     =  -0.96       85  |   +0.05 1550 |   -1.01 2697 |  -12.75 2459 |  Abilene Christian
2384  Trevor Roe                =  -0.96      142  |   -0.98 2645 |   +0.02 1538 |  -18.86 2753 |  Le Moyne
2385  Jacob Zhu                 =  -0.97      110  |   +0.15 1430 |   -1.11 2758 |  -13.14 2482 |  Western Caro.
2386  Ashton Williams           =  -0.97       64  |   -0.50 2183 |   -0.46 2183 |  -24.74 2947 |  Florida A&M
2387  Jameel Brown              =  -0.97       72  |   -1.73 3014 |   +0.76  629 |  -14.10 2546 |  Delaware
2388  Bobby Gardner             =  -0.97      215  |   -1.17 2783 |   +0.21 1276 |  -20.80 2826 |  UMES
2389  Elijah Kelly              =  -0.97      102  |   -1.30 2856 |   +0.33 1135 |  -11.96 2404 |  Longwood
2390  Hunter Adam               =  -0.97      222  |   -0.38 2044 |   -0.59 2319 |   -4.87 1914 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Keyon Kensie Jr.          =  -0.97       66  |   -0.02 1639 |   -0.95 2653 |   -7.49 2093 |  Nevada
2392  Reece Robinson            =  -0.97      109  |   -0.07 1689 |   -0.90 2610 |   -5.37 1942 |  North Texas
2393  Brian Amuneke             =  -0.97      156  |   +0.51  999 |   -1.49 2950 |   -2.74 1761 |  Fresno St.
2394  Spencer Ahrens            =  -0.97      165  |   +0.34 1182 |   -1.31 2879 |   +2.11 1354 |  Boise St.
2395  Josiah Davis              =  -0.97      173  |   -0.75 2466 |   -0.22 1864 |   -8.35 2165 |  CSUN
2396  Jaylen Robinson           =  -0.98      127  |   -0.28 1922 |   -0.69 2428 |   -7.82 2123 |  Sacred Heart
2397  Dylan Bordon              =  -0.98      210  |   -0.98 2646 |   -0.00 1563 |   +1.90 1367 |  San Francisco
2398  Davis Bynum               =  -0.98      112  |   -0.50 2176 |   -0.48 2198 |  -22.47 2893 |  Prairie View
2399  Jacob Hudson              =  -0.98       75  |   -1.26 2837 |   +0.28 1186 |  -28.68 3017 |  Gardner-Webb
2400  Lukas Bojovic             =  -0.98       59  |   -1.44 2933 |   +0.46  971 |   +2.78 1294 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Bol Dengdit               =  -0.98      161  |   -0.54 2226 |   -0.45 2159 |   -0.05 1535 |  Hawaii
2402  Trey Campbell             =  -0.99      201  |   -1.00 2662 |   +0.01 1553 |   +0.80 1450 |  Utah
2403  TJ.COPE                   =  -0.99      124  |   -0.09 1712 |   -0.90 2609 |  -12.96 2472 |  Tarleton St.
2404  Jerry Guerrero            =  -0.99      106  |   +0.12 1455 |   -1.11 2759 |  -11.98 2405 |  Canisius
2405  Kevin de Kovachich        =  -0.99       73  |   -0.89 2589 |   -0.10 1700 |   -8.77 2201 |  Middle Tenn.
2406  Cameron Brown             =  -1.00       95  |   -0.28 1919 |   -0.71 2447 |  -13.41 2494 |  Little Rock
2407  Jaelon Germany            =  -1.00      177  |   -1.07 2707 |   +0.08 1460 |  -10.16 2305 |  Holy Cross
2408  Cameron Ward              =  -1.00      135  |   -0.22 1862 |   -0.78 2505 |   +5.64 1073 |  Michigan St.
2409  Darius Livingston         =  -1.00      188  |   -0.69 2398 |   -0.31 2001 |  -16.75 2670 |  Robert Morris
2410  Ziyade Ndancky            =  -1.00      147  |   -0.50 2187 |   -0.50 2217 |  -18.48 2739 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Travis Torain             =  -1.00      183  |   +0.08 1508 |   -1.09 2750 |  -16.01 2629 |  FDU
2412  Kam Martin                =  -1.01      134  |   -0.67 2383 |   -0.34 2037 |  -14.01 2542 |  Denver
2413  Duce Paschal              =  -1.01       91  |   -0.80 2521 |   -0.20 1844 |   -9.22 2242 |  Indiana St.
2414  Ylan Esso Essis           =  -1.01      132  |   -0.78 2503 |   -0.23 1871 |   -2.15 1714 |  UC Davis
2415  Bryce Eaton               =  -1.01      198  |   -2.14 3074 |   +1.13  338 |  -13.05 2479 |  Saint Peter's
2416  Jalin Holland             =  -1.01      162  |   -1.02 2679 |   +0.01 1552 |   -2.45 1739 |  Colorado
2417  Geoff Sprouse             =  -1.01      209  |   -0.77 2491 |   -0.24 1895 |  -13.61 2503 |  Mercyhurst
2418  Jamese Jordan             =  -1.02       80  |   -0.40 2057 |   -0.62 2355 |  -22.12 2881 |  Norfolk St.
2419  Luke Flynn                =  -1.02      102  |   +0.10 1483 |   -1.12 2766 |  -22.17 2883 |  Wofford
2420  D'Andre Harrison          =  -1.02      138  |   -0.72 2424 |   -0.31 1989 |  -16.17 2638 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Bobby Crawford Jr         =  -1.02       80  |   -0.70 2409 |   -0.33 2021 |   -7.53 2096 |  UTRGV
2422  Braden Housley            =  -1.03      125  |   -0.48 2157 |   -0.54 2271 |   -5.74 1980 |  Utah Valley
2423  Damien King               =  -1.03      107  |   -0.44 2115 |   -0.58 2313 |  -19.72 2783 |  Le Moyne
2424  Macarhy Morris            =  -1.03      215  |   -0.21 1848 |   -0.82 2543 |  -15.05 2588 |  Idaho St.
2425  Bencao Vungo              =  -1.03      212  |   -0.78 2493 |   -0.26 1922 |  -20.18 2798 |  Texas Southern
2426  Antoine Shannon           =  -1.03       84  |   -0.58 2277 |   -0.45 2173 |  -15.33 2604 |  Grambling
2427  Rich Barron               =  -1.03       84  |   -0.66 2367 |   -0.37 2085 |  -12.89 2468 |  Toledo
2428  Taj Walters               =  -1.03      124  |   -0.07 1696 |   -0.96 2667 |  -11.98 2406 |  Little Rock
2429  Johann Pautsch            =  -1.04       83  |   -0.34 1985 |   -0.70 2437 |  -20.37 2808 |  Southern Ind.
2430  Max Frazier               =  -1.04      120  |   -1.01 2671 |   -0.03 1615 |  -16.35 2649 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Elijah Hayeems            =  -1.04       66  |   -1.72 3012 |   +0.68  716 |   -9.53 2263 |  Bryant
2432  Mykolaus Ivanauskas       =  -1.04       60  |   -0.71 2416 |   -0.33 2028 |  -17.53 2706 |  NIU
2433  Evan Morton               =  -1.04      105  |   -0.15 1784 |   -0.89 2603 |  -15.24 2596 |  UMBC
2434  Kent Jackson              =  -1.04      197  |   -1.46 2940 |   +0.43 1015 |  -10.58 2332 |  North Florida
2435  Osiris Grady              =  -1.04       80  |   -1.41 2911 |   +0.37 1083 |  -15.07 2590 |  Sacramento St.
2436  Caleb Walker              =  -1.04      192  |   +0.30 1228 |   -1.34 2887 |   -7.91 2128 |  Air Force
2437  Elijah Mitchell           =  -1.04      172  |   -1.23 2814 |   +0.18 1314 |  -20.67 2819 |  Prairie View
2438  Thomas Ndong              =  -1.04       82  |   -0.52 2197 |   -0.52 2246 |   +4.83 1126 |  Saint Mary's (CA)
2439  Brannon Martinsen         =  -1.04       64  |   -0.77 2482 |   -0.28 1954 |   -3.73 1829 |  San Diego
2440  Erik Oliver-Bush          =  -1.04      147  |   -2.22 3082 |   +1.17  310 |   -7.27 2075 |  New Hampshire


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  K'Jei Parker              =  -1.04       76  |   -1.55 2967 |   +0.51  909 |  -12.62 2448 |  Ball St.
2442  Aiden Derkack             =  -1.04      211  |   -0.41 2082 |   -0.63 2365 |   +2.34 1334 |  Dayton
2443  Lucas Scroggins           =  -1.05      114  |   -0.79 2512 |   -0.25 1914 |   -3.89 1845 |  UIC
2444  Javon Bennett             =  -1.05       63  |   +0.08 1505 |   -1.13 2775 |   -0.74 1593 |  Gonzaga
2445  N'famara Dabo             =  -1.05      191  |   -0.55 2251 |   -0.49 2212 |   -4.20 1864 |  Brown
2446  DeVontes Cobbs            =  -1.05       80  |   -0.14 1778 |   -0.90 2615 |   -7.48 2091 |  Alabama A&M
2447  Daeshun Ruffin            =  -1.05      114  |   -1.02 2680 |   -0.03 1610 |  -24.90 2950 |  Jackson St.
2448  Jordan Mathews            =  -1.05      106  |   -0.80 2518 |   -0.25 1906 |  -19.60 2777 |  Saint Peter's
2449  Niko Abusara              =  -1.05      100  |   +0.13 1447 |   -1.18 2808 |  -10.95 2353 |  Dartmouth
2450  Trevor Best               =  -1.05      198  |   -0.93 2619 |   -0.12 1725 |   +0.41 1491 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Cal Furnish               =  -1.06      162  |   -0.03 1647 |   -1.03 2707 |  -11.26 2372 |  Oral Roberts
2452  Noah Pagotto              =  -1.06      212  |   -0.34 1988 |   -0.72 2455 |  -10.91 2352 |  Northern Ky.
2453  Drew Fuquay               =  -1.06       89  |   -1.08 2712 |   +0.02 1535 |  -16.31 2647 |  Coastal Carolina
2454  Tayeshawn Cunningham-Pemb =  -1.06      162  |   -0.38 2049 |   -0.68 2411 |   -6.65 2039 |  Quinnipiac
2455  Ahmad Henderson II        =  -1.06      117  |   -1.37 2890 |   +0.30 1166 |   -3.07 1778 |  UIC
2456  Treysen Eaglestaff        =  -1.06      124  |   +0.56  954 |   -1.63 2998 |   -8.92 2215 |  UC San Diego
2457  Jordi Rodriguez-Stegemeij =  -1.06       67  |   -0.87 2575 |   -0.19 1838 |   -3.58 1815 |  Charlotte
2458  Xavier Thomas             =  -1.07      193  |   -2.49 3092 |   +1.43  190 |  -13.75 2517 |  Saint Peter's
2459  Steven Reynolds III       =  -1.07      117  |   -0.80 2517 |   -0.27 1935 |   -8.59 2186 |  California Baptist
2460  Devon Malcolm             =  -1.07      110  |   -2.58 3094 |   +1.51  164 |   -9.47 2254 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Cham Okey                 =  -1.07      110  |   -1.27 2841 |   +0.19 1299 |  -13.79 2521 |  LSU New Orleans
2462  Matheo Coffi              =  -1.07      200  |   -0.53 2212 |   -0.54 2274 |  -15.15 2592 |  NJIT
2463  Tyrin Jones               =  -1.07      239  |   -0.11 1735 |   -0.96 2671 |   -2.14 1713 |  UNLV
2464  Matt Mbole                =  -1.08       74  |   -1.02 2681 |   -0.06 1641 |   -4.35 1877 |  UAB
2465  Andrin Njock              =  -1.08       68  |   -1.45 2935 |   +0.38 1072 |  -12.69 2455 |  App State
2466  Ryan Archey               =  -1.08       71  |   -0.41 2083 |   -0.67 2401 |  -22.11 2880 |  N.C. Central
2467  Ben Eisendrath            =  -1.08      177  |   -0.55 2238 |   -0.53 2260 |   -8.78 2202 |  Harvard
2468  Zion Stanford             =  -1.08      203  |   -0.83 2544 |   -0.25 1905 |   +0.39 1492 |  Towson
2469  Jackson Ball              =  -1.09       62  |   -0.05 1673 |   -1.04 2715 |   -3.54 1811 |  Wisconsin
2470  Dom Clay                  =  -1.09      120  |   -1.56 2969 |   +0.47  960 |  -17.65 2710 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Rajan Roberts             =  -1.09       97  |   -0.24 1880 |   -0.85 2574 |   -5.15 1928 |  Valparaiso
2472  Marsai Mason              =  -1.10      140  |   -1.61 2983 |   +0.51  908 |  -16.76 2671 |  Lindenwood
2473  Maksim Brnovic            =  -1.10       87  |   +0.21 1350 |   -1.30 2873 |   -0.30 1552 |  Arizona
2474  Omer Hamama               =  -1.10       60  |   -0.34 1989 |   -0.77 2493 |  -14.10 2547 |  Eastern Ky.
2475  Redd Thompson Jr.         =  -1.10      196  |   +0.01 1598 |   -1.11 2760 |  -10.80 2343 |  Mount St. Mary's
2476  Akbar Waheed III          =  -1.10       70  |   -1.19 2796 |   +0.08 1451 |   -1.75 1677 |  St. Bonaventure
2477  Aidan Braccia             =  -1.11       61  |   -0.34 1992 |   -0.77 2496 |   -5.39 1945 |  San Francisco
2478  Bryan Ndjonga             =  -1.11      117  |   -0.32 1967 |   -0.79 2518 |   -7.49 2092 |  Stony Brook
2479  Collin Tanner             =  -1.11       67  |   -1.01 2672 |   -0.10 1703 |   -9.53 2261 |  Richmond
2480  Jackson Holcombe          =  -1.12      163  |   -1.49 2946 |   +0.37 1079 |   -0.50 1575 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Malek Archie              =  -1.12       82  |   -0.61 2309 |   -0.51 2225 |  -25.76 2973 |  Lindenwood
2482  Kellen Hampton            =  -1.12       80  |   -0.55 2239 |   -0.57 2300 |   -7.41 2084 |  Hawaii
2483  Cole Farrell              =  -1.12      114  |   -1.03 2690 |   -0.10 1691 |  -19.33 2767 |  Niagara
2484  Nikola Janicic            =  -1.13       83  |   -0.70 2413 |   -0.43 2138 |   -9.30 2245 |  UT Martin
2485  Eltramon Smith            =  -1.13      268  |   -0.58 2280 |   -0.55 2276 |   -3.36 1797 |  Ga. Southern
2486  Darren Williams           =  -1.13      163  |   -0.74 2455 |   -0.39 2109 |   -9.86 2288 |  FGCU
2487  Jordan Wright             =  -1.13       59  |   -1.19 2801 |   +0.06 1481 |   -8.05 2135 |  Eastern Mich.
2488  Che Brogan                =  -1.14       60  |   -0.52 2206 |   -0.61 2343 |  -10.74 2336 |  Ohio
2489  Makhai Valentine          =  -1.14      144  |   -0.73 2435 |   -0.41 2121 |   +6.95  973 |  George Mason
2490  Luke Walsh                =  -1.14       57  |   -0.44 2106 |   -0.70 2444 |  -13.37 2492 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Justin Redmond            =  -1.14      123  |   -0.43 2100 |   -0.71 2446 |  -21.27 2845 |  West Ga.
2492  DJ Hubbard                =  -1.14      184  |   -1.01 2674 |   -0.13 1755 |   -8.11 2139 |  Charleston So.
2493  Lenni Kunzewitsch         =  -1.15      149  |   +1.02  532 |   -2.16 3079 |   -3.80 1837 |  South Alabama
2494  Trey Patterson            =  -1.15      146  |   -1.31 2857 |   +0.16 1350 |  -16.73 2665 |  Saint Peter's
2495  Dylan Anderson            =  -1.15       77  |   -0.90 2596 |   -0.25 1907 |  -25.00 2954 |  Northern Ariz.
2496  Khalil Williams           =  -1.15       94  |   -0.99 2661 |   -0.16 1788 |  -22.93 2906 |  Le Moyne
2497  Jake Lemelman             =  -1.15      229  |   -0.35 2007 |   -0.81 2528 |  -13.78 2520 |  Mercyhurst
2498  Kyle Grill                =  -1.15      101  |   -0.81 2527 |   -0.34 2052 |   -7.57 2099 |  Bradley
2499  Javion Guy-King           =  -1.15       70  |   -1.14 2750 |   -0.02 1592 |  -14.09 2545 |  Ball St.
2500  Landon Williams           =  -1.16      118  |   -0.23 1866 |   -0.93 2628 |   -8.93 2219 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Darius Adams              =  -1.16      143  |   -1.17 2782 |   +0.01 1548 |   +7.78  938 |  NC State
2502  EJ Ryans                  =  -1.16      152  |   +0.06 1538 |   -1.22 2827 |   -3.11 1781 |  South Dakota St.
2503  Keon Mitchell             =  -1.16      105  |   -0.60 2297 |   -0.56 2287 |  -18.50 2740 |  Norfolk St.
2504  Tafara Gapare             =  -1.16      182  |   -1.71 3010 |   +0.55  849 |  -19.87 2792 |  Coppin St.
2505  Luke Kearney              =  -1.16      132  |   +0.34 1186 |   -1.50 2959 |  -15.29 2601 |  Portland St.
2506  Jyi Dawkins               =  -1.16       83  |   +0.01 1603 |   -1.17 2799 |  -13.68 2508 |  Wofford
2507  All Wright                =  -1.16      209  |   -0.19 1833 |   -0.97 2673 |   +1.81 1375 |  LMU (CA)
2508  Keith McKnight            =  -1.16      187  |   -0.45 2117 |   -0.72 2453 |   -7.52 2095 |  Quinnipiac
2509  Miles Goodman             =  -1.17       76  |   -0.31 1956 |   -0.85 2576 |   -8.84 2206 |  UT Arlington
2510  Shia Francis              =  -1.17       70  |   +0.38 1128 |   -1.55 2971 |  -33.36 3067 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Emil Skytta               =  -1.17      109  |   -0.73 2434 |   -0.44 2157 |  -13.97 2536 |  Portland St.
2512  Alessio Calamita          =  -1.17       97  |   -0.77 2487 |   -0.40 2113 |   -9.90 2292 |  Indiana St.
2513  Mike Loughnane            =  -1.17      247  |   -0.36 2023 |   -0.81 2535 |   -9.85 2287 |  Northeastern
2514  Jhace Johnson             =  -1.17      134  |   -0.35 2012 |   -0.82 2546 |  -13.68 2507 |  Central Conn. St.
2515  Samuel Shoptaw            =  -1.18      124  |   -0.68 2390 |   -0.50 2218 |   -4.78 1906 |  South Alabama
2516  Narit Chotikavanic        =  -1.18      157  |   -0.61 2313 |   -0.57 2289 |   -2.78 1762 |  SFA
2517  Jonathan Sanderson        =  -1.18      106  |   -0.61 2310 |   -0.57 2293 |   -0.38 1562 |  Notre Dame
2518  Cole Edelen               =  -1.18       92  |   -1.55 2966 |   +0.37 1075 |   -9.13 2235 |  Fairfield
2519  Bangot Dak                =  -1.18      100  |   -0.96 2636 |   -0.21 1856 |   +8.81  878 |  Vanderbilt
2520  Zyree Brown               =  -1.18       61  |   -0.71 2419 |   -0.47 2192 |  -13.67 2506 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Robert Davis Jr.          =  -1.18      150  |   +0.32 1209 |   -1.50 2957 |  -10.64 2333 |  Troy
2522  Ja'Corey Robinson         =  -1.18       93  |   -1.17 2780 |   -0.01 1590 |  -20.63 2815 |  Radford
2523  Will Lovings-Watts        =  -1.19      169  |   +0.14 1431 |   -1.33 2883 |  -17.03 2684 |  Chicago St.
2524  Zion Pipkin               =  -1.19      142  |   -1.24 2822 |   +0.05 1493 |  -13.81 2523 |  Sam Houston
2525  Kingston McKoy            =  -1.19       86  |   -1.37 2896 |   +0.19 1310 |  -20.92 2832 |  Colgate
2526  Tyler Thompson            =  -1.19      124  |   -0.69 2401 |   -0.50 2219 |  -18.17 2726 |  Montana
2527  Justin Bolis              =  -1.19      166  |   -0.24 1882 |   -0.95 2652 |  -13.51 2500 |  Omaha
2528  Chip Brunt                =  -1.19       99  |   -1.29 2854 |   +0.10 1420 |  -23.84 2925 |  Jackson St.
2529  Chance Trujillo           =  -1.19      186  |   -1.13 2747 |   -0.06 1645 |   -0.42 1567 |  Hawaii
2530  Dan Mukuna                =  -1.19      150  |   -1.25 2829 |   +0.06 1487 |  -17.12 2687 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Miikka Muurinen           =  -1.20      129  |   -0.59 2289 |   -0.60 2334 |   +4.60 1148 |  Arkansas
2532  Stephen Osei              =  -1.20       87  |   -0.80 2520 |   -0.40 2111 |  -22.09 2879 |  Monmouth
2533  Samuele Miccoli           =  -1.20      157  |   -1.44 2932 |   +0.24 1239 |  -14.76 2580 |  Niagara
2534  Tre Norman                =  -1.20      164  |   -0.35 2014 |   -0.85 2572 |  -17.86 2719 |  Milwaukee
2535  RChaun King               =  -1.20      115  |   -1.38 2898 |   +0.18 1327 |  -26.15 2984 |  Southern U.
2536  Seifeldin Hendawy         =  -1.21      198  |   -0.67 2373 |   -0.54 2268 |   -9.42 2249 |  Winthrop
2537  William Kassi             =  -1.21       91  |   +0.26 1273 |   -1.48 2948 |  -24.07 2931 |  Oakland
2538  JJ Chaikovsky             =  -1.21       79  |   -1.09 2719 |   -0.12 1729 |  -14.60 2567 |  Long Beach St.
2539  Isaiah Dorceus            =  -1.21       77  |   -1.07 2710 |   -0.14 1769 |  -22.82 2902 |  Milwaukee
2540  Darius Lopes              =  -1.22      140  |   -1.94 3056 |   +0.72  670 |  -13.70 2510 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Marquintez Dixon          =  -1.22       90  |   -0.87 2573 |   -0.35 2060 |  -21.60 2855 |  Alabama St.
2542  JaQualon "JQ" Roberts     =  -1.22       81  |   -0.88 2579 |   -0.34 2044 |   -1.50 1656 |  Davidson
2543  Khalon Hudson             =  -1.22       56  |   -0.42 2090 |   -0.80 2523 |  -25.63 2970 |  Presbyterian
2544  Abdullah Amzil            =  -1.22      106  |   -0.98 2651 |   -0.24 1896 |  -17.34 2692 |  Loyola Maryland
2545  Alec Anigbata             =  -1.22      167  |   -1.56 2971 |   +0.34 1119 |   -0.53 1577 |  Utah
2546  Isaac Johnson             =  -1.22      109  |   -1.09 2721 |   -0.13 1749 |  -13.93 2532 |  Manhattan
2547  Magnus Entenmann          =  -1.22      161  |   -0.41 2074 |   -0.81 2539 |  -22.54 2894 |  Stetson
2548  RJ Taylor                 =  -1.23      147  |   -0.49 2168 |   -0.73 2460 |  -21.96 2870 |  Oakland
2549  Joshua DeCady             =  -1.23       93  |   -1.13 2749 |   -0.10 1688 |  -12.87 2466 |  Hofstra
2550  TJ Coulter                =  -1.23       87  |   -0.47 2142 |   -0.76 2489 |   -1.32 1641 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Andrew Hilman             =  -1.23      117  |   -0.65 2359 |   -0.58 2309 |   -1.92 1698 |  San Francisco
2552  Jaden Ellis               =  -1.24       95  |   -0.72 2429 |   -0.52 2239 |  -14.23 2552 |  Army West Point
2553  Jermaurhiyun Anderson     =  -1.24      102  |   -1.39 2902 |   +0.15 1363 |  -13.76 2519 |  UNC Asheville
2554  TRE.BLASSINGAME           =  -1.24      136  |   -0.67 2377 |   -0.57 2295 |   -8.56 2184 |  William & Mary
2555  Ben Tweedy                =  -1.24      134  |   -0.99 2654 |   -0.25 1915 |  -15.85 2622 |  Manhattan
2556  Nasir Whitlock            =  -1.24      150  |   -0.65 2357 |   -0.59 2322 |   +2.87 1287 |  Georgia Tech
2557  Kayden Fish               =  -1.24       62  |   -0.47 2139 |   -0.78 2502 |  -12.08 2412 |  Belmont
2558  Lance Carr                =  -1.25      175  |   -0.98 2652 |   -0.26 1934 |  -18.91 2756 |  ULM
2559  Martins Kilups            =  -1.25       95  |   -0.19 1826 |   -1.06 2737 |  -17.73 2712 |  Oral Roberts
2560  Isaiah Manning            =  -1.25      113  |   -1.18 2788 |   -0.08 1660 |  -13.08 2481 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  John Carter               =  -1.25       99  |   -1.31 2862 |   +0.06 1482 |   +0.75 1454 |  Davidson
2562  Neo Avdalas               =  -1.26       99  |   -0.32 1964 |   -0.94 2646 |   +2.33 1336 |  North Carolina
2563  Ayuba Bryant Jr.          =  -1.26      151  |   -1.35 2886 |   +0.09 1434 |  -12.98 2475 |  North Florida
2564  Levi Beckwith             =  -1.26      132  |   -0.63 2340 |   -0.63 2359 |  -23.97 2928 |  UMES
2565  Carson Schwieger          =  -1.26      137  |   +0.02 1584 |   -1.28 2861 |   -5.63 1975 |  Tulane
2566  Colby Garland             =  -1.26      186  |   -1.20 2803 |   -0.06 1652 |   +3.04 1266 |  Georgia Tech
2567  Sean Morgan               =  -1.26       96  |   -0.60 2301 |   -0.66 2399 |  -25.68 2971 |  Stetson
2568  Jacob Taylor              =  -1.26      179  |   -1.56 2970 |   +0.30 1170 |   -7.61 2105 |  Charleston So.
2569  Emmett Marquardt          =  -1.27      175  |   -0.62 2326 |   -0.65 2386 |  -16.08 2631 |  Eastern Wash.
2570  Luke Jungers              =  -1.28      130  |   -1.38 2897 |   +0.10 1429 |  -10.12 2303 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Deuce Drake               =  -1.28       89  |   +0.12 1454 |   -1.41 2921 |   -9.38 2248 |  Temple
2572  Julius Gizzi              =  -1.28      124  |   -0.28 1927 |   -1.00 2690 |  -15.77 2619 |  Bellarmine
2573  Trey Pettigrew            =  -1.29       73  |   -1.34 2879 |   +0.05 1496 |  -13.74 2515 |  Morgan St.
2574  Jake DiMichele            =  -1.29       98  |   -0.62 2327 |   -0.66 2400 |   -7.03 2061 |  Duquesne
2575  Kaelen Destin             =  -1.29       62  |   -0.21 1843 |   -1.08 2747 |  -20.94 2833 |  Youngstown St.
2576  Justyn Fernandez          =  -1.29      135  |   -1.26 2839 |   -0.02 1602 |   -0.63 1584 |  UAB
2577  Connor Dick               =  -1.29       67  |   -1.07 2709 |   -0.22 1857 |  -24.97 2953 |  Montana
2578  AJ Dent                   =  -1.29      198  |   -1.74 3017 |   +0.45  981 |   -9.74 2275 |  Nicholls
2579  Yoda Oke                  =  -1.29      137  |   +0.31 1220 |   -1.60 2992 |  -14.55 2565 |  Sam Houston
2580  Trey Simmons              =  -1.29       84  |   -1.25 2828 |   -0.05 1630 |   -7.03 2060 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Belal El Shakery          =  -1.29       81  |   -0.13 1765 |   -1.16 2793 |  -26.79 2994 |  Oakland
2582  Joven Dulay               =  -1.30       74  |   +0.58  939 |   -1.88 3041 |  -21.92 2868 |  Idaho St.
2583  Qadir Martin              =  -1.31       75  |   -0.57 2271 |   -0.73 2461 |  -16.54 2658 |  Fairfield
2584  Lohan Stephane Djiya      =  -1.31       68  |   -0.86 2567 |   -0.45 2158 |  -29.98 3036 |  Chicago St.
2585  Joao Panzo                =  -1.31       65  |   -1.36 2889 |   +0.05 1492 |  -14.75 2578 |  VMI
2586  Ace Flagg                 =  -1.31      186  |   -1.39 2904 |   +0.08 1455 |  -12.44 2436 |  Maine
2587  Naas Cunningham           =  -1.31      165  |   -0.25 1896 |   -1.06 2731 |  -11.36 2375 |  Jacksonville St.
2588  Fidel Rotta               =  -1.31      118  |   -0.99 2660 |   -0.32 2011 |  -17.32 2690 |  Niagara
2589  Cameron McNamee           =  -1.32      128  |   -0.03 1650 |   -1.29 2863 |   -8.60 2191 |  Dartmouth
2590  Jaylen Cross              =  -1.32      151  |   -1.03 2692 |   -0.29 1966 |  -12.96 2473 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Paul McMillan IV          =  -1.32      160  |   -0.63 2336 |   -0.69 2426 |  -18.39 2735 |  Alabama St.
2592  Aleix Sempere             =  -1.32       65  |   -1.19 2797 |   -0.13 1747 |  -24.61 2942 |  West Ga.
2593  Will Harper III           =  -1.32       59  |   -1.15 2767 |   -0.17 1807 |  -12.26 2418 |  Richmond
2594  JT Rock                   =  -1.32       58  |   -0.73 2442 |   -0.59 2323 |  -13.39 2493 |  Kansas St.
2595  Deke Thompson             =  -1.33      154  |   -1.46 2936 |   +0.13 1384 |  -16.09 2633 |  Omaha
2596  Bobby Cannon              =  -1.33      113  |   -1.13 2745 |   -0.20 1841 |  -30.39 3040 |  Alcorn
2597  Rob Diaz III              =  -1.33      160  |   -0.79 2511 |   -0.53 2264 |  -11.96 2403 |  North Dakota St.
2598  De'Undrae Perteete        =  -1.33       92  |   -1.80 3030 |   +0.47  964 |  -10.67 2334 |  UC Riverside
2599  Justin Menard             =  -1.33      180  |   +0.09 1494 |   -1.42 2933 |   -3.48 1808 |  Colorado St.
2600  Makoi Mabor Makoi         =  -1.33      176  |   -0.72 2426 |   -0.62 2352 |  -14.74 2577 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Garrett Shoemaker         =  -1.33      132  |   +0.15 1419 |   -1.49 2952 |  -18.15 2725 |  Southeastern La.
2602  Dramane Camara            =  -1.34      110  |   -0.40 2059 |   -0.94 2642 |  -21.71 2861 |  Norfolk St.
2603  Bowyn Beatty              =  -1.34       69  |   -0.75 2463 |   -0.59 2321 |  -17.37 2694 |  La Salle
2604  Justin Page               =  -1.34      124  |   -0.14 1773 |   -1.20 2819 |  -26.48 2991 |  Southern U.
2605  Ace Meeks                 =  -1.34       78  |   -1.63 2993 |   +0.29 1178 |   -8.23 2153 |  James Madison
2606  Zaxton King               =  -1.35       76  |   -0.89 2588 |   -0.45 2174 |  -13.67 2504 |  Illinois St.
2607  Timeo Pons                =  -1.35      126  |   +0.33 1193 |   -1.68 3010 |  -12.28 2420 |  Abilene Christian
2608  KJ Tenner                 =  -1.35      216  |   -0.56 2253 |   -0.79 2519 |   -0.19 1542 |  UTSA
2609  Jayden Mott               =  -1.35      104  |   -0.83 2538 |   -0.52 2247 |  -16.81 2674 |  Central Conn. St.
2610  Ethan Connery             =  -1.35      138  |   -0.48 2146 |   -0.88 2596 |   -9.78 2281 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Riley Kugel               =  -1.35      143  |   -0.03 1655 |   -1.32 2880 |   -2.32 1729 |  UCF
2612  Liam McChesney            =  -1.35       95  |   -0.29 1937 |   -1.06 2734 |  -21.06 2841 |  Manhattan
2613  Trevor Hennig             =  -1.35      108  |   -0.32 1972 |   -1.04 2711 |  -11.01 2357 |  ETSU
2614  Novak Manojlovic          =  -1.35      102  |   -0.79 2508 |   -0.57 2291 |  -16.84 2676 |  Manhattan
2615  Travis Perry              =  -1.36       94  |   -0.86 2570 |   -0.49 2209 |   -3.72 1828 |  Dayton
2616  Carson Vis                =  -1.36      216  |   +0.23 1318 |   -1.59 2985 |  -10.54 2327 |  UNI
2617  Karmani Gregory           =  -1.36      202  |   -0.64 2346 |   -0.72 2452 |   -6.54 2032 |  Indiana St.
2618  John Awoke                =  -1.36      130  |   +0.05 1542 |   -1.41 2925 |   -9.54 2264 |  Morgan St.
2619  Tony Williams             =  -1.36      123  |   -1.23 2819 |   -0.13 1743 |   -9.76 2277 |  Fairfield
2620  David Jevtic              =  -1.37      155  |   -0.44 2111 |   -0.92 2624 |  -18.86 2754 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Akira Jacobs              =  -1.37      166  |   -0.56 2254 |   -0.81 2533 |   -1.36 1642 |  Fordham
2622  Arius Alijosius           =  -1.37      162  |   -1.26 2834 |   -0.11 1714 |  -11.87 2398 |  Holy Cross
2623  Aleksander Pachucki       =  -1.37      234  |   -0.31 1960 |   -1.05 2730 |  -15.11 2591 |  Bucknell
2624  Mazi Mosley               =  -1.37      190  |   -1.02 2688 |   -0.34 2045 |   +1.42 1405 |  LMU (CA)
2625  Connor Sevilla            =  -1.37      139  |   -1.26 2840 |   -0.10 1702 |   +0.54 1473 |  UC Davis
2626  Trenton Walters           =  -1.37       67  |   -0.93 2617 |   -0.44 2156 |  -22.70 2899 |  Niagara
2627  Jordan Lowery             =  -1.37      135  |   -0.57 2264 |   -0.80 2526 |  -19.84 2790 |  Cleveland St.
2628  Kyler D'Augustino         =  -1.37       84  |   -1.01 2673 |   -0.36 2075 |   -8.90 2209 |  Ohio
2629  Jayden Williams           =  -1.37      199  |   -0.43 2103 |   -0.94 2640 |  -15.62 2616 |  Bucknell
2630  Ace Valentine             =  -1.38      190  |   -0.50 2171 |   -0.88 2598 |  -17.54 2707 |  Robert Morris


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Jovan Jester Jr.          =  -1.38      111  |   -0.25 1888 |   -1.13 2771 |   -9.10 2234 |  UC Irvine
2632  Nathan Amoran             =  -1.38      142  |   -1.25 2832 |   -0.12 1730 |  -17.38 2695 |  Idaho St.
2633  Dragos Lungu              =  -1.38      161  |   +0.19 1367 |   -1.57 2979 |   -4.23 1866 |  Fresno St.
2634  Iker Garmendia            =  -1.38       87  |   -0.96 2635 |   -0.42 2124 |  -13.69 2509 |  Elon
2635  Jaxson Fugate             =  -1.38       61  |   -0.34 1996 |   -1.03 2709 |  -15.49 2610 |  Southern Ill.
2636  Terry Coner Jr.           =  -1.38      219  |   -0.41 2070 |   -0.98 2680 |   -6.24 2016 |  California Baptist
2637  Daquan Davis              =  -1.38      281  |   -1.16 2770 |   -0.23 1877 |  -11.27 2373 |  LIU
2638  Darrae Goodwin            =  -1.38      174  |   -1.37 2893 |   -0.01 1587 |  -16.98 2682 |  UIW
2639  DeAndre Williams          =  -1.38      192  |   -1.34 2877 |   -0.05 1631 |  -12.49 2438 |  Maine
2640  Jahki Howard              =  -1.39      137  |   +0.43 1077 |   -1.81 3033 |   -8.96 2226 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Spence Wewe               =  -1.39       71  |   -1.15 2763 |   -0.24 1888 |  -18.56 2743 |  Hofstra
2642  Peyton White              =  -1.39      154  |   -0.44 2110 |   -0.95 2651 |   +0.08 1512 |  Nevada
2643  Rahmir Barno              =  -1.39      137  |   +0.07 1519 |   -1.46 2943 |   -7.44 2088 |  UC San Diego
2644  Aidan Hadaway             =  -1.39       68  |   -1.90 3047 |   +0.51  906 |  -26.10 2982 |  Green Bay
2645  Tybo Bailey               =  -1.40      118  |   -0.98 2644 |   -0.43 2139 |  -17.67 2711 |  Southeastern La.
2646  Kieran Mullen             =  -1.40       87  |   -0.85 2554 |   -0.55 2279 |   -3.32 1793 |  Fla. Atlantic
2647  Tameron Ferguson          =  -1.40      190  |   -0.20 1839 |   -1.20 2818 |   +0.74 1455 |  Arkansas St.
2648  Logan Threatt             =  -1.40       68  |   -0.54 2233 |   -0.86 2580 |  -23.23 2917 |  Denver
2649  Chris Walker              =  -1.41      147  |   -1.29 2852 |   -0.11 1717 |  -21.50 2853 |  Norfolk St.
2650  Nedas Cholevinskas        =  -1.41       62  |   -0.78 2502 |   -0.63 2360 |  -17.49 2704 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  RJ Smith                  =  -1.41      102  |   -1.80 3031 |   +0.39 1064 |  -12.38 2434 |  La Salle
2652  Delang Muon               =  -1.42      152  |   -0.62 2329 |   -0.79 2516 |   -3.05 1776 |  Arkansas St.
2653  Aaron Gutman              =  -1.42      164  |   -1.27 2844 |   -0.15 1775 |   -9.75 2276 |  Evansville
2654  Julius Price              =  -1.42      254  |   -0.16 1794 |   -1.26 2850 |   +2.91 1283 |  Stanford
2655  Gavin Lowe                =  -1.42      163  |   -0.52 2193 |   -0.90 2614 |  -16.94 2680 |  Weber St.
2656  Ian Smikle                =  -1.42       89  |   +0.12 1457 |   -1.54 2967 |  -17.57 2708 |  UNI
2657  Atuka Bakhtadze           =  -1.42      103  |   -0.94 2620 |   -0.48 2203 |  -12.54 2442 |  Kansas City
2658  Sebastien Emenalo         =  -1.43      100  |   -1.46 2937 |   +0.03 1514 |  -19.67 2782 |  Loyola Maryland
2659  Kaleb Siler               =  -1.43      129  |   -1.04 2695 |   -0.39 2107 |   -6.21 2013 |  Middle Tenn.
2660  MJ Thomas                 =  -1.43       87  |   -0.53 2207 |   -0.90 2617 |  -11.15 2366 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Halon Rawlins             =  -1.43      125  |   -1.31 2859 |   -0.12 1724 |  -10.03 2298 |  Fairfield
2662  Gavin Griffiths           =  -1.43      196  |   -0.62 2322 |   -0.81 2538 |   -5.08 1922 |  Temple
2663  Chandler Davis            =  -1.43      113  |   -0.46 2128 |   -0.97 2678 |  -24.25 2936 |  Florida A&M
2664  Brandon Hardy             =  -1.43      159  |   +0.12 1456 |   -1.55 2973 |  -12.15 2414 |  Grambling
2665  Mihailo Stijovic          =  -1.43       72  |   -1.71 3009 |   +0.28 1192 |  -30.45 3042 |  Florida A&M
2666  Austin Goode              =  -1.44      105  |   -0.97 2639 |   -0.47 2188 |  -19.19 2763 |  Cal Poly
2667  Harrison Pickett          =  -1.44      120  |   -1.61 2982 |   +0.17 1343 |  -35.23 3078 |  Ark.-Pine Bluff
2668  Zion Walker               =  -1.44       75  |   -0.37 2028 |   -1.07 2742 |  -20.34 2805 |  Radford
2669  Mark Brown                =  -1.44      143  |   -0.14 1770 |   -1.30 2874 |  -22.46 2892 |  Utah Tech
2670  EJ Smith                  =  -1.44       97  |   +0.29 1241 |   -1.73 3020 |  -20.29 2803 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Chris Tshibola            =  -1.44      128  |   -1.83 3038 |   +0.39 1060 |   -3.73 1832 |  Lehigh
2672  Daveyon Lydner            =  -1.45       84  |   -0.76 2471 |   -0.69 2425 |  -24.21 2934 |  Coppin St.
2673  Mikkel Tyne               =  -1.45      104  |   -0.39 2051 |   -1.06 2733 |  -13.90 2531 |  Buffalo
2674  Bradley Ballinger         =  -1.45       59  |   -0.32 1970 |   -1.13 2773 |  -22.71 2900 |  New Haven
2675  Isaac Ondekane            =  -1.45      113  |   +0.23 1324 |   -1.67 3009 |  -20.73 2823 |  Omaha
2676  Elijah Garner             =  -1.45      134  |   -0.71 2415 |   -0.74 2473 |  -17.45 2699 |  Idaho St.
2677  Noah Amenhauser           =  -1.45      131  |   +0.10 1482 |   -1.55 2974 |  -14.73 2576 |  Long Beach St.
2678  Jeremiah Johnson          =  -1.45       59  |   -0.95 2628 |   -0.50 2223 |  -18.23 2728 |  Tulsa
2679  Drey Carter               =  -1.45       90  |   -0.10 1725 |   -1.35 2892 |  -18.27 2729 |  North Ala.
2680  Nehemiah Turner           =  -1.45       72  |   -1.18 2789 |   -0.27 1948 |  -20.70 2822 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  JJ Starling               =  -1.45      135  |   -1.36 2887 |   -0.09 1686 |  -14.48 2562 |  Buffalo
2682  Alex Chaikin              =  -1.45       92  |   +1.04  514 |   -2.50 3094 |  -12.62 2447 |  UC San Diego
2683  Christian Barnes          =  -1.46       77  |   -1.36 2888 |   -0.10 1690 |  -22.34 2887 |  South Carolina St.
2684  Victor Ezeh               =  -1.46      114  |   -1.13 2743 |   -0.33 2023 |  -24.26 2937 |  UMES
2685  Terrence Hampton Jr.      =  -1.46      101  |   -0.41 2081 |   -1.05 2723 |  -21.94 2869 |  Alabama St.
2686  Cayden Ward               =  -1.46      137  |   -0.17 1809 |   -1.29 2866 |  -17.76 2714 |  Cal Poly
2687  Miles Klapper             =  -1.47      138  |   -0.66 2364 |   -0.81 2534 |  -11.21 2370 |  Idaho
2688  Ace Talbert               =  -1.47      115  |   -1.13 2748 |   -0.33 2027 |  -24.07 2932 |  Gardner-Webb
2689  Carl Parrish              =  -1.47      157  |   -0.03 1649 |   -1.44 2939 |  -16.52 2656 |  Presbyterian
2690  Phoenix Gill              =  -1.47      119  |   -1.18 2786 |   -0.29 1980 |   -3.73 1831 |  Northwestern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Jerrell Barron Jr.        =  -1.47       70  |   -0.73 2444 |   -0.74 2463 |   -8.53 2180 |  Brown
2692  Omer Suljanovic           =  -1.47       76  |   -0.62 2323 |   -0.86 2579 |   -5.66 1978 |  UC Davis
2693  Andrew Nagy               =  -1.48      128  |   -1.11 2734 |   -0.36 2072 |  -14.69 2572 |  North Dakota St.
2694  LoLo Rudolph              =  -1.48       63  |   -0.53 2208 |   -0.95 2655 |  -25.04 2956 |  Montana
2695  Zavier Fitch              =  -1.48      121  |   +0.16 1408 |   -1.64 3000 |  -14.70 2574 |  UNC Greensboro
2696  Jaiden Feroah             =  -1.48      193  |   -0.65 2360 |   -0.82 2549 |  -17.80 2715 |  Southern Utah
2697  Jonny Jordan Jr.          =  -1.48      147  |   -1.25 2826 |   -0.23 1884 |  -16.01 2628 |  Omaha
2698  Alphonzo Billups III      =  -1.48      208  |   -0.37 2029 |   -1.11 2761 |   -9.70 2272 |  Longwood
2699  Mason Abittan             =  -1.48      144  |   +0.15 1420 |   -1.64 3001 |  -15.89 2624 |  Weber St.
2700  Lucas Sekasi              =  -1.49      203  |   -0.90 2600 |   -0.59 2316 |   -7.85 2125 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  EJ McQuillan              =  -1.49       75  |   -1.37 2895 |   -0.12 1723 |  -14.33 2555 |  Indiana St.
2702  Duane Thompson            =  -1.49      184  |   -0.52 2194 |   -0.98 2679 |  -12.84 2465 |  Bryant
2703  JR Jacobs                 =  -1.49      165  |   -1.04 2697 |   -0.45 2162 |  -18.41 2736 |  FDU
2704  Isaiah Vick               =  -1.49      163  |   -1.63 2992 |   +0.14 1372 |  -14.02 2543 |  Northwestern St.
2705  Jayden Teat               =  -1.50      127  |   -0.53 2216 |   -0.96 2670 |  -21.66 2858 |  Le Moyne
2706  Ibrahima Traore           =  -1.50      139  |   -1.77 3025 |   +0.27 1199 |   -8.80 2203 |  Morgan St.
2707  Anthony Breland           =  -1.50       90  |   -0.92 2613 |   -0.58 2303 |  -24.49 2940 |  Southern Utah
2708  Jayden Wright             =  -1.50      100  |   -1.15 2766 |   -0.35 2056 |  -32.32 3058 |  Eastern Ill.
2709  Campbell Blogg            =  -1.50       62  |   -1.90 3046 |   +0.40 1049 |  -27.71 3002 |  Northern Colo.
2710  David Burnett             =  -1.50      167  |   -0.91 2603 |   -0.60 2326 |  -12.47 2437 |  Navy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Mobi Ikegwuruka           =  -1.51      107  |   -0.42 2092 |   -1.09 2751 |  -12.30 2422 |  Troy
2712  Guzman Vasilic            =  -1.51      148  |   -0.70 2407 |   -0.81 2537 |  -16.75 2669 |  Cal Poly
2713  Adam Tokpah               =  -1.51      119  |   -1.30 2855 |   -0.21 1853 |  -29.96 3035 |  Alcorn
2714  Jovani Ruff               =  -1.51       87  |   -1.48 2943 |   -0.03 1617 |   -3.22 1789 |  California
2715  Jah'Likai King            =  -1.51      195  |   +0.25 1301 |   -1.76 3024 |   -8.40 2170 |  Little Rock
2716  Jaylin Payne              =  -1.52       68  |   -0.93 2618 |   -0.59 2317 |   -8.16 2144 |  FIU
2717  Trent Edwards             =  -1.52      194  |   -2.21 3081 |   +0.69  705 |   -7.04 2062 |  Morgan St.
2718  Kole Hanson               =  -1.53      142  |   -1.09 2720 |   -0.44 2148 |  -13.19 2484 |  Holy Cross
2719  Jalen Carruth             =  -1.53       64  |   +0.29 1240 |   -1.82 3034 |  -12.90 2470 |  Alabama A&M
2720  Daniel Ntambwe            =  -1.54       84  |   -0.67 2385 |   -0.87 2589 |  -30.79 3046 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  De'Vion Lavergne          =  -1.55      109  |   -1.00 2663 |   -0.55 2281 |  -18.79 2750 |  Louisiana
2722  Keziah Ekissi             =  -1.55      130  |   +0.15 1421 |   -1.70 3013 |  -10.01 2297 |  CSUN
2723  Wyatt Nausadis            =  -1.56       97  |   -1.40 2910 |   -0.16 1787 |  -13.67 2505 |  American
2724  Isaiah Campbell-Finch     =  -1.56       98  |   -0.71 2417 |   -0.85 2578 |   -8.93 2218 |  Samford
2725  Yesan Warren              =  -1.56       64  |   -1.62 2989 |   +0.05 1488 |  -28.07 3009 |  Southern Ind.
2726  Hunter Caldwell           =  -1.57      138  |   -1.42 2920 |   -0.15 1780 |  -16.78 2672 |  Northern Colo.
2727  Diego Roman               =  -1.57      181  |   -1.12 2735 |   -0.45 2170 |   -3.58 1814 |  South Alabama
2728  Trey Simpson              =  -1.57      100  |   -1.53 2961 |   -0.04 1626 |  -12.80 2462 |  Kennesaw St.
2729  Bishop Boswell            =  -1.58      129  |   -1.24 2824 |   -0.34 2035 |   -2.18 1717 |  Maryland
2730  Vasean Allette            =  -1.58      229  |   -1.12 2740 |   -0.46 2179 |  -14.18 2550 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Oswin Erhunmwunse         =  -1.58       91  |   -0.64 2345 |   -0.94 2648 |   +0.16 1506 |  Creighton
2732  Fontaine Williams, Jr.    =  -1.58      138  |   -1.37 2894 |   -0.21 1851 |  -15.51 2613 |  Southeast Mo. St.
2733  Myles Parker              =  -1.58      100  |   -1.19 2798 |   -0.39 2108 |   -7.59 2103 |  Marist
2734  T.J. Caldwell             =  -1.58      161  |   -0.10 1720 |   -1.49 2951 |   -3.70 1825 |  UAB
2735  Isaac Palmer              =  -1.59       68  |   -0.62 2330 |   -0.97 2672 |  -30.63 3045 |  Idaho St.
2736  Zack Parks                =  -1.59      161  |   -1.08 2716 |   -0.51 2236 |   -7.58 2102 |  North Dakota
2737  Villiam Garcia Adsten     =  -1.60      151  |   -1.76 3022 |   +0.17 1344 |  -13.47 2497 |  Maine
2738  Latif Diouf               =  -1.60      128  |   -0.51 2191 |   -1.09 2752 |  -14.51 2564 |  Kent St.
2739  Xavier Abreu              =  -1.61      104  |   -0.22 1853 |   -1.39 2914 |   -8.17 2146 |  Col. of Charleston
2740  Josiah Coleman            =  -1.61      162  |   -3.04 3102 |   +1.43  194 |   -8.98 2227 |  New Hampshire


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Mekhi Connor              =  -1.61      133  |   -1.25 2825 |   -0.36 2076 |  -17.47 2701 |  UIW
2742  Amont'e Allen-Johnson     =  -1.62      209  |   -0.61 2315 |   -1.00 2693 |  -14.00 2541 |  USC Upstate
2743  Joshua Ingram             =  -1.62      149  |   -0.26 1901 |   -1.36 2896 |   -4.25 1868 |  Lehigh
2744  Or Ashkenazi              =  -1.62       68  |   -0.45 2121 |   -1.17 2798 |  -28.23 3010 |  Lipscomb
2745  Justas Stonkus            =  -1.62      170  |   -0.78 2497 |   -0.84 2567 |   -8.22 2150 |  California Baptist
2746  Vophcy Prophete           =  -1.62      100  |   -0.69 2405 |   -0.93 2629 |  -23.52 2921 |  FDU
2747  Jalen Calloway            =  -1.63      104  |   -0.26 1903 |   -1.37 2901 |  -34.01 3071 |  Eastern Ill.
2748  Aleksa Ristic             =  -1.63       98  |   -0.72 2428 |   -0.91 2619 |  -12.40 2435 |  Belmont
2749  Ricky Liburd              =  -1.63      115  |   -0.36 2024 |   -1.27 2856 |   -8.91 2213 |  Michigan
2750  Deshawn Jean-Charles      =  -1.64       78  |   -0.74 2449 |   -0.90 2608 |  -16.06 2630 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Kayden Allen              =  -1.64       84  |   -0.96 2634 |   -0.68 2414 |   -5.13 1925 |  Georgia Tech
2752  Treven Raymon             =  -1.64       85  |   -0.86 2569 |   -0.78 2507 |  -19.88 2793 |  South Carolina St.
2753  Caleb McAbee              =  -1.64       84  |   -0.82 2533 |   -0.82 2541 |  -19.24 2765 |  Campbell
2754  Gideon Ekukwai            =  -1.65       87  |   -0.92 2610 |   -0.73 2457 |  -17.93 2720 |  Delaware St.
2755  Kobe Butler               =  -1.65       73  |   -0.92 2608 |   -0.73 2459 |  -29.92 3032 |  Jackson St.
2756  Jordan Briggs             =  -1.65      138  |   -1.00 2668 |   -0.64 2378 |  -23.78 2922 |  Detroit Mercy
2757  Will Gerdes               =  -1.65       77  |   -0.46 2134 |   -1.18 2810 |  -19.33 2766 |  UNI
2758  Amir Taylor               =  -1.65      142  |   -1.00 2666 |   -0.65 2382 |   -7.95 2130 |  Kennesaw St.
2759  John Bol                  =  -1.65      129  |   -1.31 2865 |   -0.34 2036 |   -5.05 1921 |  UCF
2760  Jack Sullivan             =  -1.65      201  |   -0.80 2523 |   -0.85 2570 |  -10.06 2299 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Sean Blake                =  -1.65      123  |   -1.43 2929 |   -0.22 1865 |  -16.60 2661 |  Ball St.
2762  Kendall Blue              =  -1.65      104  |   -0.25 1895 |   -1.40 2920 |   -9.17 2238 |  St. Thomas (MN)
2763  Yanis Ndjonga             =  -1.66      152  |   -0.87 2572 |   -0.79 2514 |  -17.31 2688 |  Southeastern La.
2764  Xander Wedlow             =  -1.66       87  |   -1.21 2809 |   -0.45 2166 |  -26.36 2988 |  Texas Southern
2765  Casmir Chavis             =  -1.66      128  |   -1.48 2944 |   -0.18 1829 |   -6.91 2054 |  North Texas
2766  Oliver Sassella           =  -1.66       76  |   -1.23 2820 |   -0.43 2144 |  -14.13 2549 |  Iona
2767  Riley Fox                 =  -1.66      235  |   -0.74 2450 |   -0.93 2627 |   -8.95 2223 |  Yale
2768  Angel Montas Jr.          =  -1.67      148  |   -0.38 2039 |   -1.29 2868 |  -11.38 2377 |  Toledo
2769  Seth Joba                 =  -1.67       98  |   -0.44 2113 |   -1.23 2829 |  -13.17 2483 |  Idaho
2770  Justin Jones              =  -1.67      108  |   -0.83 2541 |   -0.84 2562 |  -24.02 2930 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  James Evans Jr.           =  -1.67       73  |   -1.88 3043 |   +0.21 1279 |  -16.27 2645 |  UC Riverside
2772  Tarris Bouie              =  -1.67       83  |   -0.60 2293 |   -1.08 2744 |   +0.43 1486 |  Alabama
2773  Brock Scholl              =  -1.68       68  |   -0.83 2548 |   -0.84 2568 |  -25.98 2979 |  Omaha
2774  Teon Tindal               =  -1.68       78  |   -0.94 2622 |   -0.74 2464 |  -20.62 2813 |  South Carolina St.
2775  Cam Estevez               =  -1.68      127  |   -1.81 3036 |   +0.13 1385 |  -29.15 3023 |  Wagner
2776  Jason Kimbrough Jr.       =  -1.68      208  |   -0.53 2215 |   -1.15 2787 |  -21.55 2854 |  Texas Southern
2777  Alexander Lesburt Jr.     =  -1.69      156  |   -1.17 2779 |   -0.52 2248 |  -13.93 2533 |  Merrimack
2778  Brendan Johnson           =  -1.69      234  |   -1.77 3023 |   +0.07 1462 |  -20.81 2827 |  Coppin St.
2779  Joel Cwik                 =  -1.69      101  |   -1.03 2694 |   -0.66 2395 |  -21.63 2856 |  Winthrop
2780  Griffin Barrouk           =  -1.69      150  |   +0.64  870 |   -2.33 3088 |  -13.48 2498 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Elijah Crispin            =  -1.70      105  |   -2.02 3065 |   +0.32 1147 |  -19.94 2795 |  Bryant
2782  Danny Young               =  -1.70      135  |   -1.57 2975 |   -0.13 1750 |  -13.99 2540 |  New Haven
2783  DaJohn Craig              =  -1.70       83  |   -1.57 2974 |   -0.13 1756 |  -19.18 2762 |  Coastal Carolina
2784  Christian Jones           =  -1.71      152  |   -0.99 2658 |   -0.72 2450 |   -5.81 1984 |  UMass Lowell
2785  Ibrahim Olajuwon          =  -1.71       60  |   -1.14 2755 |   -0.56 2288 |  -36.75 3082 |  Southern U.
2786  DJ Davis                  =  -1.71      125  |   -0.38 2042 |   -1.33 2882 |  -26.37 2989 |  Jackson St.
2787  Hussain Williams          =  -1.71      105  |   -1.42 2918 |   -0.29 1973 |  -24.68 2946 |  Coppin St.
2788  Ollie Engen               =  -1.71      311  |   -1.10 2723 |   -0.61 2348 |   -5.41 1948 |  UAlbany
2789  Isaiah Rogers             =  -1.71      106  |   -0.85 2555 |   -0.86 2581 |   -0.77 1597 |  Stanford
2790  Trevor Manhertz           =  -1.71       78  |   -0.55 2248 |   -1.16 2792 |   -0.95 1611 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Devin Dinkins             =  -1.71       64  |   -1.19 2800 |   -0.52 2245 |  -21.73 2862 |  Delaware
2792  Jaylen Peterson           =  -1.71      165  |   -0.55 2243 |   -1.16 2795 |  -18.77 2749 |  Presbyterian
2793  Spence Sims               =  -1.72      242  |   -0.16 1797 |   -1.56 2976 |   -7.80 2121 |  Winthrop
2794  Andrija Radojevic         =  -1.72       73  |   -0.38 2043 |   -1.34 2888 |  -20.46 2809 |  North Dakota
2795  Deandre Jones             =  -1.72      115  |   -1.59 2979 |   -0.14 1761 |  -22.18 2885 |  Cleveland St.
2796  Hayden Wood               =  -1.72      159  |   -0.48 2158 |   -1.24 2835 |  -13.52 2501 |  Jacksonville
2797  Quincy Allen              =  -1.73      147  |   -0.27 1907 |   -1.47 2945 |  -20.19 2799 |  Southeastern La.
2798  Ryan Williams             =  -1.74       79  |   -0.33 1978 |   -1.41 2923 |  -24.65 2944 |  Northeastern
2799  Tajae Jones               =  -1.74       98  |   -1.35 2885 |   -0.39 2103 |  -32.47 3060 |  Wagner
2800  Keenan Garner             =  -1.74      164  |   +0.36 1161 |   -2.09 3067 |  -12.58 2444 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Caleb Thomas              =  -1.74       57  |   -0.87 2577 |   -0.86 2585 |  -20.37 2807 |  Lehigh
2802  Deondrea Lindsey          =  -1.74       92  |   -1.08 2715 |   -0.66 2394 |  -25.22 2962 |  Tennessee St.
2803  Jamias Ferere             =  -1.74      117  |   +0.41 1091 |   -2.15 3078 |  -25.79 2974 |  Gardner-Webb
2804  Maguire Mitchell          =  -1.74      195  |   -1.41 2917 |   -0.33 2024 |   -8.22 2151 |  Indiana St.
2805  Adrame Diongue            =  -1.75       92  |   -0.79 2509 |   -0.95 2663 |  -21.35 2850 |  New Mexico St.
2806  Chase Rawlins             =  -1.75      132  |   -1.12 2738 |   -0.63 2364 |   -4.79 1907 |  UC Davis
2807  Jamai Felt                =  -1.75       74  |   -0.63 2339 |   -1.12 2763 |  -16.80 2673 |  Little Rock
2808  Carey Booth               =  -1.76      239  |   -0.11 1743 |   -1.65 3006 |   -3.66 1819 |  Colorado St.
2809  LeBron Thomas             =  -1.77       64  |   -1.11 2730 |   -0.66 2397 |  -29.94 3033 |  Green Bay
2810  Travelle Bryson           =  -1.77       84  |   -1.26 2838 |   -0.51 2226 |  -20.99 2836 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Kam Wylie                 =  -1.77       64  |   -1.03 2691 |   -0.74 2470 |  -31.55 3051 |  Rider
2812  Jonathan Noudjihidi       =  -1.77       72  |   -1.40 2907 |   -0.37 2091 |  -25.03 2955 |  Saint Peter's
2813  Camden Thompson           =  -1.77      152  |   -0.42 2093 |   -1.35 2891 |  -22.05 2877 |  Oakland
2814  Josh Townley-Thomas       =  -1.78       97  |   -0.97 2643 |   -0.80 2522 |  -13.83 2525 |  South Dakota
2815  Dante Kearse              =  -1.78      122  |   +0.30 1222 |   -2.08 3066 |  -21.00 2837 |  Queens (NC)
2816  Clem Edomwonyin           =  -1.78       81  |   -0.65 2356 |   -1.13 2774 |  -18.13 2724 |  Drexel
2817  Carson Smith              =  -1.78       56  |   +0.36 1150 |   -2.14 3077 |  -33.49 3068 |  North Dakota St.
2818  Jacob Wassler             =  -1.79      171  |   -0.14 1776 |   -1.64 3005 |  -16.35 2648 |  Bellarmine
2819  Jalen Griffith            =  -1.79      104  |   -1.10 2726 |   -0.69 2427 |  -23.13 2916 |  Eastern Wash.
2820  Kean Webb                 =  -1.79       68  |   -1.33 2872 |   -0.46 2187 |  -25.22 2961 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Anastasios Rozakeas       =  -1.79       91  |   -1.41 2913 |   -0.38 2101 |  -19.75 2784 |  Mount St. Mary's
2822  Papa Kounta               =  -1.80       67  |   -0.74 2458 |   -1.05 2726 |  -16.09 2632 |  UAlbany
2823  Dennis Evans              =  -1.80       89  |   -1.28 2848 |   -0.51 2234 |   +1.69 1384 |  Oregon St.
2824  Carter Evanson            =  -1.80      189  |   -0.52 2203 |   -1.27 2857 |   -7.58 2101 |  North Dakota
2825  Keyshawn Mitchell         =  -1.80      166  |   -1.73 3015 |   -0.07 1654 |  -10.86 2346 |  Iona
2826  Caleb Cameron             =  -1.80      179  |   -0.09 1715 |   -1.71 3017 |  -27.50 2999 |  Mississippi Val.
2827  Andre Pasha               =  -1.81      191  |   -1.69 3001 |   -0.11 1716 |  -12.59 2445 |  Bryant
2828  Daniel Michelini-Jackson  =  -1.81      167  |   -0.82 2530 |   -1.00 2688 |  -18.80 2751 |  A&M-Corpus Christi
2829  Rontavious Blackshear     =  -1.81       58  |   -0.86 2565 |   -0.95 2661 |  -30.22 3039 |  Niagara
2830  Casey Jones               =  -1.82       80  |   -1.15 2769 |   -0.67 2403 |  -16.50 2655 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Dehrio McCaskill          =  -1.83      133  |   -1.14 2753 |   -0.68 2418 |  -20.26 2802 |  SIUE
2832  Will Fowler               =  -1.83      100  |   -1.81 3035 |   -0.02 1595 |  -18.29 2730 |  Canisius
2833  Jahni Summers             =  -1.83      161  |   -0.79 2510 |   -1.04 2713 |   -5.18 1930 |  South Dakota
2834  Julien Smith              =  -1.83       64  |   -2.75 3096 |   +0.92  485 |  -24.42 2939 |  Mount St. Mary's
2835  Ralph Martino Jr.         =  -1.83      106  |   -0.78 2499 |   -1.05 2727 |  -28.37 3011 |  Florida A&M
2836  Landren Blocker           =  -1.84       59  |   -0.90 2598 |   -0.94 2641 |  -28.38 3012 |  Southeast Mo. St.
2837  Jacoby Hill               =  -1.84      139  |   -1.46 2938 |   -0.38 2098 |   -6.63 2038 |  Kennesaw St.
2838  Jacen Holloway            =  -1.85      203  |   -1.40 2906 |   -0.45 2167 |  -12.79 2460 |  Army West Point
2839  Mason Porter-Brown        =  -1.85      110  |   -0.83 2535 |   -1.02 2705 |   -8.34 2163 |  Fla. Atlantic
2840  Anton Safin               =  -1.85       70  |   -0.40 2063 |   -1.45 2942 |  -18.77 2748 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Jaxon Olvera              =  -1.86      187  |   -0.48 2147 |   -1.38 2909 |   -8.11 2141 |  Portland
2842  Chase Dawson              =  -1.86      152  |   -0.34 1986 |   -1.53 2965 |  -21.71 2860 |  Morehead St.
2843  Jovan Ristic              =  -1.87      175  |   -1.61 2988 |   -0.26 1926 |  -16.72 2664 |  UMBC
2844  Manning Shareef           =  -1.88      112  |   -0.77 2490 |   -1.11 2756 |  -21.31 2848 |  Northern Colo.
2845  Cortez Graham-Howard      =  -1.88       77  |   -0.92 2615 |   -0.96 2666 |  -25.39 2964 |  North Ala.
2846  Iliam Fevry               =  -1.89       69  |   -0.76 2476 |   -1.13 2769 |  -12.50 2439 |  South Dakota
2847  Dylan Faulkner            =  -1.89      205  |   +0.41 1088 |   -2.30 3085 |   -0.63 1583 |  Clemson
2848  Spencer Elliott           =  -1.89       64  |   -0.95 2631 |   -0.94 2639 |  -15.48 2609 |  UNCW
2849  Coen Collier              =  -1.89      110  |   -1.61 2987 |   -0.28 1957 |  -19.64 2780 |  USC Upstate
2850  Treyvon Maddox            =  -1.89       57  |   -0.50 2178 |   -1.39 2916 |  -15.50 2612 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Vince Dawson III          =  -1.90      122  |   -0.35 2000 |   -1.56 2977 |  -23.80 2923 |  Morehead St.
2852  Sidi Gueye                =  -1.91       73  |   +0.02 1582 |   -1.94 3049 |  -12.62 2450 |  Santa Clara
2853  Matar Diop                =  -1.91       73  |   -1.27 2847 |   -0.64 2371 |  -31.96 3053 |  Lindenwood
2854  Fazl Oshodi               =  -1.91      128  |   -1.35 2884 |   -0.57 2290 |   -8.11 2140 |  Marshall
2855  Darrion Sutton            =  -1.92       95  |   -1.21 2810 |   -0.71 2445 |  -21.03 2839 |  Southeast Mo. St.
2856  Eli DeLaurier             =  -1.92      105  |   -0.22 1858 |   -1.71 3016 |  -10.22 2309 |  East Carolina
2857  Jon Carroll               =  -1.93      144  |   -0.67 2387 |   -1.25 2845 |   -2.90 1770 |  Drake
2858  Kedrick Osby              =  -1.93      128  |   -1.07 2706 |   -0.86 2584 |  -20.66 2818 |  LSU New Orleans
2859  Greg Grays Jr.            =  -1.94       95  |   -0.55 2236 |   -1.40 2919 |  -27.85 3006 |  Detroit Mercy
2860  Roderick Williams Jr      =  -1.95      107  |   -0.56 2260 |   -1.38 2910 |  -13.31 2490 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Josh Pratt                =  -1.95      134  |   -1.43 2925 |   -0.52 2240 |   -1.19 1634 |  Columbia
2862  Mike James                =  -1.95      121  |   -0.72 2431 |   -1.23 2830 |  -25.11 2958 |  Alabama St.
2863  Donovan Rakotonanahary    =  -1.96      148  |   -0.88 2581 |   -1.07 2743 |  -16.40 2652 |  Northern Ky.
2864  David Castillo            =  -1.96      178  |   -0.76 2478 |   -1.20 2816 |   -3.20 1786 |  Santa Clara
2865  Josh Holloway             =  -1.96       75  |   -0.69 2404 |   -1.27 2855 |  -17.34 2693 |  Memphis
2866  Chol Machot               =  -1.97       81  |   -1.49 2951 |   -0.47 2195 |   -5.91 1991 |  Georgetown
2867  Kelcy Phipps              =  -1.97      156  |   -1.32 2866 |   -0.65 2388 |  -19.46 2772 |  UNC Asheville
2868  Aris Rodriguez            =  -1.97      117  |   -0.69 2397 |   -1.29 2864 |  -25.52 2968 |  Utah Tech
2869  Parrish Edmond, Jr.       =  -1.98       98  |   -0.77 2483 |   -1.21 2820 |  -13.21 2486 |  Siena
2870  Petar Ivancic             =  -1.98       75  |   -0.81 2528 |   -1.17 2796 |  -14.95 2587 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Olavi Suutela             =  -1.98       82  |   -0.03 1646 |   -1.95 3050 |  -16.26 2643 |  UC San Diego
2872  Maleek Arington           =  -1.98      161  |   -1.18 2785 |   -0.81 2531 |   +0.06 1514 |  Seattle U
2873  Cam Cole                  =  -1.99      159  |   -2.46 3091 |   +0.48  951 |  -14.77 2583 |  Navy
2874  Titas Sargiunas           =  -2.00      220  |   -0.98 2649 |   -1.02 2704 |  -13.02 2477 |  Lipscomb
2875  Ladji Dembele             =  -2.00      100  |   -0.20 1836 |   -1.80 3031 |  -15.64 2617 |  Washington St.
2876  Raysean Johnson           =  -2.00      129  |   -1.35 2883 |   -0.66 2389 |  -21.90 2867 |  FDU
2877  Rich Brisco               =  -2.00      167  |   -0.95 2629 |   -1.05 2728 |  -22.94 2907 |  Rider
2878  Jordan Pennick            =  -2.00      157  |   -0.83 2543 |   -1.17 2803 |  -10.44 2320 |  Navy
2879  Iverson King              =  -2.01       95  |   -0.35 2005 |   -1.66 3008 |  -21.28 2846 |  Presbyterian
2880  Tyler Ringgold            =  -2.01      193  |   -0.77 2485 |   -1.24 2837 |   -9.53 2262 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Leo Beath                 =  -2.01      146  |   -0.41 2077 |   -1.60 2993 |  -10.99 2355 |  UC San Diego
2882  Nasir Muhammad            =  -2.02      125  |   -1.17 2778 |   -0.85 2573 |  -11.20 2369 |  Delaware St.
2883  Tristen Wilson            =  -2.02      207  |   -2.26 3085 |   +0.24 1234 |  -13.37 2491 |  Holy Cross
2884  Braylon Jackson           =  -2.02       63  |   -1.27 2845 |   -0.75 2477 |  -28.59 3015 |  South Carolina St.
2885  Daniel Johnson            =  -2.02      151  |   -0.44 2104 |   -1.59 2986 |  -23.09 2912 |  Bethune-Cookman
2886  Reece Hagy                =  -2.03       75  |   -1.31 2864 |   -0.71 2448 |  -15.48 2608 |  IU Indy
2887  Nassim Mashhour           =  -2.03      261  |   -0.27 1911 |   -1.76 3023 |  -21.73 2863 |  Oakland
2888  Rex Stirling              =  -2.03       79  |   -1.33 2876 |   -0.70 2435 |  -32.07 3056 |  Jacksonville
2889  Ewan Steele               =  -2.03       83  |   -1.51 2955 |   -0.52 2250 |  -31.51 3050 |  Stonehill
2890  Khayri Dunn               =  -2.04      146  |   -0.31 1946 |   -1.74 3021 |  -20.24 2801 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Jonas Zilinskas           =  -2.04      114  |   -0.65 2354 |   -1.40 2917 |  -13.70 2511 |  California Baptist
2892  Favour Aire               =  -2.04       80  |   -1.32 2870 |   -0.72 2454 |  -33.01 3065 |  Coppin St.
2893  Gavin Welch               =  -2.05      147  |   -0.68 2393 |   -1.36 2899 |  -33.24 3066 |  Eastern Ill.
2894  Oliver Kullamäe           =  -2.05       93  |   -0.13 1756 |   -1.92 3047 |   -8.08 2136 |  San Jose St.
2895  Kaden Stuckey             =  -2.05       87  |   -0.36 2018 |   -1.69 3012 |  -34.15 3073 |  Le Moyne
2896  Kase Wynott               =  -2.05      137  |   -0.86 2568 |   -1.19 2811 |  -12.93 2471 |  Idaho
2897  Chris Fields Jr.          =  -2.06      256  |   -0.37 2034 |   -1.69 3011 |  -21.65 2857 |  Oakland
2898  Jess Esso Essis           =  -2.06      144  |   -2.02 3066 |   -0.04 1621 |  -19.41 2770 |  Cal Poly
2899  Chamberlain Burgess       =  -2.06      109  |   -1.50 2953 |   -0.56 2284 |  -19.08 2761 |  Weber St.
2900  Jeremiah Hammond          =  -2.07      113  |   -0.47 2140 |   -1.60 2990 |  -19.49 2773 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Shaedon Simpson           =  -2.07       75  |   -1.39 2903 |   -0.68 2413 |  -27.76 3004 |  Saint Peter's
2902  Kyrell Shaw               =  -2.07       73  |   -1.12 2736 |   -0.95 2660 |  -30.59 3044 |  Morehead St.
2903  Seth Brown                =  -2.08      159  |   -1.52 2956 |   -0.56 2285 |  -24.39 2938 |  Gardner-Webb
2904  Truman Byrne              =  -2.08      161  |   -0.47 2137 |   -1.62 2996 |  -18.99 2760 |  Lipscomb
2905  Josh Smith                =  -2.09      104  |   -1.31 2861 |   -0.78 2506 |  -11.57 2385 |  Duquesne
2906  Luke Mayberry             =  -2.09       70  |   -1.49 2948 |   -0.61 2338 |  -27.97 3008 |  Navy
2907  Ashton Hardaway           =  -2.10       60  |   -1.72 3013 |   -0.38 2092 |  -33.56 3069 |  Coastal Carolina
2908  Jaylen Wharton            =  -2.10       87  |   -0.81 2529 |   -1.29 2865 |  -33.68 3070 |  Prairie View
2909  Michael Wilson Jr.        =  -2.11      242  |   -1.14 2756 |   -0.96 2668 |  -13.75 2518 |  Canisius
2910  Derrian Ford              =  -2.11      199  |   -0.74 2448 |   -1.37 2904 |   -7.67 2112 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Jayden Kelsey             =  -2.11      140  |   -0.75 2461 |   -1.36 2900 |  -12.96 2474 |  Binghamton
2912  Tayshaun Wells            =  -2.12      134  |   -0.92 2609 |   -1.20 2817 |  -26.15 2983 |  Gardner-Webb
2913  Anthony Finkley           =  -2.12      144  |   -0.74 2456 |   -1.38 2907 |  -10.26 2311 |  La Salle
2914  Dorian McMillian          =  -2.13      244  |   -1.78 3027 |   -0.34 2048 |  -22.29 2886 |  Jackson St.
2915  David Terrell Jr.         =  -2.13      152  |   -0.78 2494 |   -1.36 2894 |   +2.57 1312 |  SMU
2916  Zach Kraft                =  -2.14      175  |   -0.64 2351 |   -1.49 2954 |   -9.70 2271 |  North Dakota
2917  Juok Riak                 =  -2.14       85  |   -0.73 2438 |   -1.41 2922 |  -29.65 3028 |  Southern Utah
2918  Mekhi Fitts               =  -2.15      132  |   -1.41 2915 |   -0.74 2462 |  -19.83 2789 |  Grambling
2919  Kahlil Singleton          =  -2.15      128  |   -1.93 3052 |   -0.22 1862 |  -20.64 2817 |  LSU New Orleans
2920  Jaden Schutt              =  -2.16      224  |   -0.92 2606 |   -1.24 2836 |   -4.64 1898 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Je'kel Cotton             =  -2.16       88  |   +0.01 1604 |   -2.17 3080 |  -28.96 3022 |  Detroit Mercy
2922  Dani Pounds               =  -2.16       90  |   -1.47 2941 |   -0.70 2433 |  -23.08 2910 |  Louisiana
2923  Rokas Zilys               =  -2.17      112  |   -1.53 2960 |   -0.64 2375 |  -13.56 2502 |  VMI
2924  Dyllan Thompson           =  -2.18      102  |   -0.68 2391 |   -1.50 2956 |  -24.97 2952 |  Weber St.
2925  Eddie Cooke III           =  -2.18      119  |   -2.20 3079 |   +0.02 1523 |  -24.86 2949 |  Robert Morris
2926  Nigel Thomas              =  -2.18      100  |   -0.71 2421 |   -1.47 2944 |  -36.41 3079 |  Alcorn
2927  Chuck Hare                =  -2.18      150  |   -0.83 2547 |   -1.35 2890 |  -17.85 2718 |  Holy Cross
2928  Geon Hutchins             =  -2.18      112  |   -1.50 2954 |   -0.68 2416 |  -20.03 2797 |  UNI
2929  Christian Richardson      =  -2.18      100  |   -0.60 2299 |   -1.58 2983 |  -38.59 3086 |  Alcorn
2930  Sayed Sayed               =  -2.19      110  |   -1.85 3040 |   -0.33 2033 |  -27.17 2996 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Shelton Henton            =  -2.19       66  |   -0.94 2625 |   -1.25 2842 |  -30.55 3043 |  Lafayette
2932  Noah Limol                =  -2.19       74  |   -1.18 2784 |   -1.02 2702 |  -25.47 2967 |  Mount St. Mary's
2933  Adrian Petkovic           =  -2.20       56  |   -1.56 2968 |   -0.64 2373 |  -21.98 2871 |  Drexel
2934  Kyle Morgan               =  -2.20      157  |   -1.02 2687 |   -1.17 2804 |  -15.33 2605 |  Winthrop
2935  Pearse McGuinn            =  -2.21      104  |   -0.41 2075 |   -1.81 3032 |  -25.82 2975 |  Stonehill
2936  Maxime Carrio             =  -2.23       82  |   -1.17 2781 |   -1.07 2738 |  -22.36 2889 |  East Texas A&M
2937  Jude Haigh                =  -2.24      101  |   -1.11 2733 |   -1.13 2770 |  -25.39 2963 |  Holy Cross
2938  Luca Soroa Schaller       =  -2.25      207  |   -0.60 2296 |   -1.65 3007 |  -18.96 2759 |  Bucknell
2939  Mark Lavrenov             =  -2.26      161  |   -0.95 2630 |   -1.31 2877 |  -18.56 2744 |  New Mexico St.
2940  Nick Richart              =  -2.27       91  |   -1.12 2739 |   -1.15 2783 |  -14.61 2568 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Josiah Dunham             =  -2.28      129  |   -1.94 3055 |   -0.34 2047 |  -23.50 2920 |  Southern Ind.
2942  Drew McKenna              =  -2.29      146  |   -3.24 3103 |   +0.95  459 |  -16.18 2639 |  New Hampshire
2943  Steven Huan               =  -2.29       68  |   -2.11 3073 |   -0.18 1828 |  -30.82 3047 |  UMBC
2944  Roman Miller              =  -2.29       71  |   -0.68 2394 |   -1.61 2995 |  -37.45 3083 |  Stetson
2945  Jakai Sanders             =  -2.30      124  |   -0.93 2616 |   -1.37 2905 |  -25.46 2966 |  Monmouth
2946  Jayden Moore              =  -2.30      116  |   -1.18 2790 |   -1.12 2764 |  -16.57 2660 |  North Dakota
2947  Godswill Erheriene        =  -2.30      174  |   -1.63 2991 |   -0.67 2409 |  -19.78 2785 |  UIW
2948  Rayzhon Bergersen         =  -2.31       88  |   -1.57 2972 |   -0.74 2475 |   -8.20 2149 |  Boise St.
2949  KJ Greene                 =  -2.31      224  |   -1.33 2873 |   -0.98 2685 |   -9.07 2233 |  Tulane
2950  Kevin McCarthy            =  -2.32      160  |   -1.13 2744 |   -1.19 2813 |  -15.18 2593 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Ty Francis                =  -2.32      127  |   -1.49 2950 |   -0.83 2558 |  -23.91 2927 |  Le Moyne
2952  Phillip Tillman           =  -2.34      230  |   -1.80 3032 |   -0.53 2263 |  -22.02 2875 |  ULM
2953  Flash Burton              =  -2.35      188  |   -2.01 3062 |   -0.34 2051 |  -19.61 2778 |  UMBC
2954  Brady Loughlin            =  -2.35      198  |   -1.72 3011 |   -0.63 2367 |   -7.88 2127 |  Brown
2955  John St. Germain III      =  -2.35      119  |   -2.09 3070 |   -0.26 1931 |  -20.92 2831 |  Holy Cross
2956  Jacoi Hutchinson          =  -2.36      189  |   -1.52 2957 |   -0.84 2560 |  -11.82 2395 |  Troy
2957  Nate Fouts                =  -2.36      176  |   -0.89 2585 |   -1.47 2947 |  -16.13 2635 |  Canisius
2958  John Roland               =  -2.36       74  |   -0.48 2153 |   -1.88 3040 |  -23.12 2914 |  William & Mary
2959  J.C. Riley Jr.            =  -2.36       79  |   -0.50 2174 |   -1.86 3037 |  -31.98 3054 |  Norfolk St.
2960  Nikk Williams             =  -2.37      126  |   -1.78 3028 |   -0.58 2315 |  -29.50 3025 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Daniel Dormu              =  -2.37      151  |   -1.06 2705 |   -1.31 2875 |  -29.60 3027 |  Southern U.
2962  Deven Bates               =  -2.37       80  |   -1.20 2805 |   -1.17 2802 |  -20.89 2829 |  Louisiana Tech
2963  Brett Wright              =  -2.38      127  |   -0.25 1898 |   -2.13 3073 |  -20.74 2824 |  Long Beach St.
2964  Xavier Istomin-Monroe     =  -2.38      131  |   -1.16 2775 |   -1.23 2828 |  -30.16 3038 |  Detroit Mercy
2965  Zine Eddine Bedri         =  -2.39       94  |   -0.62 2320 |   -1.77 3028 |  -11.81 2394 |  San Jose St.
2966  Quincy Wadley             =  -2.39       67  |   -0.67 2382 |   -1.72 3018 |  -16.11 2634 |  Oklahoma
2967  Jo Van Buggenhout         =  -2.39       92  |   -1.32 2868 |   -1.08 2745 |  -21.80 2866 |  Sacred Heart
2968  Jordan Skyers             =  -2.40      182  |   -0.97 2642 |   -1.42 2931 |  -21.75 2864 |  Norfolk St.
2969  Kehlin Farooq             =  -2.40      180  |   +0.28 1249 |   -2.68 3098 |  -25.54 2969 |  Texas Southern
2970  Jah-Mel Bruce             =  -2.41      112  |   -1.68 2997 |   -0.73 2458 |  -20.77 2825 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Sean Griffin              =  -2.41       87  |   -1.90 3045 |   -0.51 2228 |  -25.20 2960 |  Navy
2972  Jamie Phillips Jr.        =  -2.43      174  |   +0.09 1493 |   -2.52 3095 |  -18.44 2737 |  Jacksonville
2973  Kenneth Chime             =  -2.44      152  |   -0.57 2270 |   -1.87 3038 |  -24.63 2943 |  West Ga.
2974  Ty Bevins                 =  -2.44      184  |   -0.55 2242 |   -1.89 3043 |  -22.93 2905 |  Rider
2975  Robert Cowherd            =  -2.45      112  |   -0.71 2420 |   -1.74 3022 |  -29.54 3026 |  ULM
2976  Sadiku Ibine Ayo          =  -2.46      145  |   -0.90 2599 |   -1.55 2975 |  -13.84 2527 |  Iona
2977  Victor Vanderstraeten     =  -2.46      254  |   -1.15 2761 |   -1.31 2878 |  -18.44 2738 |  NJIT
2978  Gabriel Martinez          =  -2.46      178  |   -0.97 2638 |   -1.50 2955 |  -30.13 3037 |  Mississippi Val.
2979  Anthony Arrington, Jr.    =  -2.47      156  |   -1.11 2731 |   -1.36 2898 |  -17.95 2721 |  Mount St. Mary's
2980  Patrick O'Brien           =  -2.47      128  |   -1.94 3054 |   -0.54 2266 |  -24.79 2948 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Tymias Williams           =  -2.47      205  |   -0.88 2582 |   -1.59 2989 |  -28.74 3019 |  Mississippi Val.
2982  Andrew Crawford           =  -2.48      141  |   -2.19 3078 |   -0.28 1964 |  -22.17 2882 |  Northern Colo.
2983  Deraje Agbaosi            =  -2.48      182  |   -2.24 3083 |   -0.24 1898 |  -19.54 2774 |  Mercyhurst
2984  Aaron Hall                =  -2.48       79  |   -1.54 2964 |   -0.94 2645 |  -37.65 3084 |  Southern U.
2985  Tory James Jr.            =  -2.49      139  |   -1.48 2945 |   -1.01 2696 |  -32.31 3057 |  Mississippi Val.
2986  Eddie Placer              =  -2.50      135  |   -0.95 2632 |   -1.55 2972 |  -19.60 2776 |  North Florida
2987  Aaron Powell              =  -2.50      101  |   -1.37 2892 |   -1.14 2778 |  -24.67 2945 |  Weber St.
2988  Armani Mighty             =  -2.51       60  |   -1.68 2998 |   -0.83 2550 |  -15.29 2600 |  Pittsburgh
2989  Devin Davenport           =  -2.51       95  |   -0.94 2623 |   -1.57 2980 |  -41.24 3092 |  Eastern Ill.
2990  Luke Soden                =  -2.52      134  |   -0.34 1993 |   -2.18 3081 |  -22.69 2898 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  JR Bartelus               =  -2.53      131  |   -2.16 3076 |   -0.37 2080 |  -23.85 2926 |  North Florida
2992  Adam Boyd                 =  -2.54      103  |   -2.01 3063 |   -0.53 2252 |   -7.68 2114 |  Louisiana Tech
2993  Nick Jones                =  -2.54       81  |   -1.43 2926 |   -1.11 2757 |  -26.28 2987 |  LSU New Orleans
2994  James Jones               =  -2.54      140  |   -1.61 2984 |   -0.94 2636 |  -19.79 2786 |  Central Conn. St.
2995  London Maiden             =  -2.54      171  |   -1.43 2924 |   -1.11 2762 |  -25.19 2959 |  Detroit Mercy
2996  Nathan Ojukwu             =  -2.55      108  |   -0.58 2279 |   -1.96 3052 |  -27.63 3001 |  Northwestern St.
2997  Everett Barnes            =  -2.57      115  |   -1.67 2994 |   -0.89 2605 |  -25.98 2980 |  Loyola Maryland
2998  Langston Reynolds         =  -2.57      159  |   -2.15 3075 |   -0.43 2140 |  -19.91 2794 |  Northern Colo.
2999  Devon Arlington           =  -2.59      117  |   -1.20 2804 |   -1.39 2911 |  -23.36 2918 |  Stonehill
3000  Grant Stubblefield        =  -2.60      197  |   -1.53 2963 |   -1.06 2735 |  -17.48 2702 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Kaden Rickard             =  -2.62       98  |   -1.68 2996 |   -0.94 2649 |  -13.48 2499 |  Kennesaw St.
3002  Ethan Blackmon            =  -2.63       70  |   -1.41 2916 |   -1.21 2825 |  -21.05 2840 |  Louisiana Tech
3003  Ben Kalonji               =  -2.63      138  |   -1.19 2802 |   -1.44 2938 |  -26.15 2985 |  Chicago St.
3004  Saxby Sunderland          =  -2.63      167  |   -1.81 3034 |   -0.83 2552 |  -31.05 3049 |  Alcorn
3005  Royal Blue Smith          =  -2.64      121  |   -0.64 2344 |   -2.00 3057 |  -10.54 2326 |  Arkansas St.
3006  Davius Loury              =  -2.67       98  |   -1.61 2985 |   -1.06 2732 |  -31.82 3052 |  Chicago St.
3007  Jackson Furman            =  -2.67      166  |   -1.16 2773 |   -1.51 2962 |  -22.00 2873 |  Southeastern La.
3008  Dylan Warlick             =  -2.67      186  |   -1.43 2927 |   -1.24 2832 |  -22.40 2891 |  Weber St.
3009  Jamyron Keller            =  -2.68      118  |   -1.70 3002 |   -0.98 2682 |  -22.02 2876 |  Louisiana
3010  Dayjaun Anderson          =  -2.68      259  |   -1.14 2757 |   -1.54 2969 |  -21.21 2844 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Ethan Duncan              =  -2.69      147  |   -1.26 2835 |   -1.43 2934 |  -12.73 2457 |  California Baptist
3012  Taison Chatman            =  -2.69      117  |   -1.88 3044 |   -0.80 2527 |  -10.88 2348 |  Utah
3013  Tanner Cuff               =  -2.69      133  |   -1.23 2816 |   -1.47 2946 |   -9.58 2267 |  Hawaii
3014  Ta'Zir Smith              =  -2.71      122  |   -1.74 3016 |   -0.97 2676 |  -28.46 3014 |  Robert Morris
3015  Willie Foster             =  -2.72      221  |   -1.44 2930 |   -1.28 2862 |  -16.23 2641 |  Northern Ky.
3016  Caden Hawkins             =  -2.73       58  |   -0.83 2549 |   -1.89 3044 |  -29.74 3030 |  Southern Ill.
3017  Jalen Brown               =  -2.73       97  |   -1.29 2853 |   -1.43 2937 |  -29.66 3029 |  Montana
3018  Ben Pearce                =  -2.73      229  |   -1.99 3060 |   -0.74 2472 |  -17.49 2705 |  Manhattan
3019  Caleb Williams            =  -2.74      152  |   -0.83 2546 |   -1.90 3045 |  -21.68 2859 |  Jacksonville
3020  Daniel Thomas             =  -2.74      192  |   -0.77 2492 |   -1.97 3054 |  -18.55 2742 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Miles Webb                =  -2.74      136  |   -0.97 2640 |   -1.77 3027 |  -22.63 2896 |  USC Upstate
3022  Kyle Pock                 =  -2.76       72  |   -1.16 2774 |   -1.60 2991 |  -27.29 2997 |  UNI
3023  Rocco Awad                =  -2.76      147  |   -2.57 3093 |   -0.19 1840 |  -25.10 2957 |  NJIT
3024  Devin Ceaser              =  -2.77      161  |   -1.88 3042 |   -0.90 2606 |  -20.89 2830 |  UMBC
3025  Tyrell Bowles             =  -2.78      198  |   -2.76 3097 |   -0.03 1604 |  -16.75 2668 |  LIU
3026  Calvin Sirmans            =  -2.79      192  |   -0.94 2627 |   -1.84 3036 |  -32.96 3063 |  Alcorn
3027  Tayvion Tangiora          =  -2.81       72  |   -1.29 2851 |   -1.52 2964 |  -38.38 3085 |  Morehead St.
3028  Augustine Ekwe            =  -2.82      194  |   -1.58 2976 |   -1.24 2833 |  -21.45 2852 |  Weber St.
3029  Jackson Seastrunk         =  -2.85       81  |   -1.14 2754 |   -1.70 3014 |  -23.83 2924 |  Bradley
3030  Danny Stephens            =  -2.85      157  |   -2.17 3077 |   -0.68 2410 |  -16.82 2675 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Ayden Carter              =  -2.86      168  |   -0.19 1832 |   -2.67 3097 |  -25.46 2965 |  Detroit Mercy
3032  Jermaine Coleman          =  -2.86      101  |   -1.60 2981 |   -1.26 2852 |  -27.62 3000 |  Youngstown St.
3033  Matt Anglo                =  -2.87      131  |   -1.07 2708 |   -1.80 3030 |  -34.52 3074 |  Mississippi Val.
3034  Mark Butler               =  -2.87      165  |   -1.75 3018 |   -1.12 2765 |  -27.88 3007 |  Rider
3035  Tanner Vogel              =  -2.88      124  |   -0.75 2462 |   -2.13 3074 |  -40.86 3091 |  Eastern Ill.
3036  Preist Ryan               =  -2.88      225  |   -1.71 3008 |   -1.17 2801 |  -15.29 2602 |  Canisius
3037  Warren Marshall IV        =  -2.89      159  |   -1.70 3003 |   -1.19 2814 |  -27.74 3003 |  Oakland
3038  Taj Bryant                =  -2.89      135  |   -2.81 3098 |   -0.08 1666 |  -34.05 3072 |  Wagner
3039  Josh Powell               =  -2.91      118  |   -1.77 3024 |   -1.15 2782 |  -38.99 3088 |  Alcorn
3040  Armari Carraway           =  -2.91       89  |   -0.91 2605 |   -2.00 3058 |  -34.84 3076 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Braylhan Thomas           =  -2.92      138  |   -1.44 2931 |   -1.48 2949 |  -34.87 3077 |  Alcorn
3042  Braylon Johnson           =  -2.92       83  |   -1.68 2995 |   -1.24 2838 |  -48.84 3101 |  Ark.-Pine Bluff
3043  Elijah Elliott            =  -2.92      149  |   -1.29 2849 |   -1.64 3004 |  -20.63 2814 |  North Florida
3044  Jinwoo Kim                =  -2.94      193  |   -1.58 2977 |   -1.36 2895 |  -16.41 2653 |  Navy
3045  Saadiq Moore              =  -2.94      131  |   -1.77 3026 |   -1.18 2806 |  -32.03 3055 |  UMES
3046  Ken Walker                =  -2.95      107  |   -1.69 2999 |   -1.26 2851 |  -27.85 3005 |  Saint Peter's
3047  Trey Thomas               =  -2.96      182  |   -1.62 2990 |   -1.33 2885 |  -30.92 3048 |  Alcorn
3048  Alvin Cole                =  -2.96      152  |   -2.71 3095 |   -0.24 1901 |  -29.96 3034 |  UMES
3049  Carter Berg-McLean        =  -2.96      180  |   -1.82 3037 |   -1.14 2779 |  -20.59 2812 |  Loyola Maryland
3050  John Kelly                =  -2.97      178  |   -2.39 3090 |   -0.58 2311 |  -24.21 2935 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Kalli Johnson             =  -2.97      127  |   -1.15 2760 |   -1.82 3035 |  -42.04 3095 |  Ark.-Pine Bluff
3052  Jahmari Hamilton-Brown    =  -2.97       77  |   -1.52 2959 |   -1.45 2940 |  -54.59 3102 |  Ark.-Pine Bluff
3053  Juaquin Dixon             =  -2.99      120  |   -1.91 3048 |   -1.08 2749 |  -28.92 3021 |  West Ga.
3054  Antonio Baker Jr.         =  -2.99       64  |   -1.12 2737 |   -1.87 3039 |  -46.50 3098 |  Florida A&M
3055  Quron Elliott             =  -3.00      120  |   -1.04 2696 |   -1.96 3051 |  -23.01 2908 |  Manhattan
3056  CJ Smith                  =  -3.01      169  |   -1.40 2909 |   -1.60 2994 |  -39.34 3089 |  Ark.-Pine Bluff
3057  Xavier Spencer            =  -3.01      177  |   -2.38 3089 |   -0.63 2366 |  -22.90 2904 |  Lindenwood
3058  Cahmai Crosby             =  -3.02      177  |   -1.08 2714 |   -1.94 3048 |  -22.35 2888 |  Omaha
3059  Rayvon Griffith           =  -3.05      154  |   -0.04 1660 |   -3.02 3101 |  -24.55 2941 |  Cleveland St.
3060  Devin Booker              =  -3.06      128  |   -2.11 3072 |   -0.95 2659 |  -20.67 2821 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Chas Lewless              =  -3.08      154  |   -2.33 3086 |   -0.75 2480 |  -26.27 2986 |  West Ga.
3062  Micah Bell                =  -3.11      125  |   -2.08 3068 |   -1.03 2708 |  -32.91 3062 |  Prairie View
3063  Lance Stone               =  -3.12      176  |   -0.87 2571 |   -2.25 3083 |  -26.96 2995 |  Detroit Mercy
3064  Chris Arias               =  -3.12      181  |   -0.42 2087 |   -2.70 3099 |  -16.36 2650 |  Wofford
3065  Pavle Stosic              =  -3.17       98  |   -1.53 2962 |   -1.64 3003 |  -36.74 3081 |  FDU
3066  Jalen Tatum               =  -3.17      215  |   -2.02 3064 |   -1.16 2790 |  -36.54 3080 |  Ark.-Pine Bluff
3067  Tai Hamilton              =  -3.18       99  |   -1.91 3049 |   -1.27 2858 |  -28.45 3013 |  Winthrop
3068  Killian Gribben           =  -3.19      143  |   -1.98 3059 |   -1.21 2821 |  -22.07 2878 |  Maine
3069  Vince Buzelis             =  -3.20      203  |   -1.70 3004 |   -1.50 2958 |   -9.42 2250 |  South Dakota
3070  Mario Tatum, Jr.          =  -3.22      225  |   -1.31 2860 |   -1.91 3046 |  -21.15 2842 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Marqueas Bell             =  -3.23      119  |   -1.69 3000 |   -1.54 2970 |  -24.92 2951 |  Southeast Mo. St.
3072  Khalil Farmer             =  -3.24      189  |   -0.99 2655 |   -2.25 3084 |  -26.03 2981 |  Rider
3073  Trey Perry                =  -3.27      180  |   -1.75 3019 |   -1.51 2963 |  -19.58 2775 |  Coastal Carolina
3074  Rocco Lamuno              =  -3.28      195  |   -1.79 3029 |   -1.49 2953 |  -22.63 2897 |  Bucknell
3075  Bryce Baker               =  -3.30      205  |   -0.99 2656 |   -2.31 3087 |  -25.96 2977 |  Rider
3076  Bahsil Laster             =  -3.31      178  |   -1.20 2806 |   -2.11 3070 |  -25.83 2976 |  Norfolk St.
3077  B.J. Davis-Ray            =  -3.32      232  |   -1.94 3053 |   -1.38 2906 |  -17.32 2691 |  Northern Ky.
3078  Aidan Richard             =  -3.32      220  |   -2.38 3088 |   -0.94 2644 |  -17.31 2689 |  Holy Cross
3079  Denver Anglin             =  -3.32      130  |   -1.18 2794 |   -2.14 3076 |  -22.56 2895 |  Merrimack
3080  Tyler Spratt              =  -3.36      207  |   -1.38 2900 |   -1.98 3056 |  -26.54 2992 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Brandon Weston            =  -3.39      131  |   -1.34 2881 |   -2.04 3063 |  -18.95 2758 |  Southern Miss.
3082  Jackson Skipper           =  -3.40      123  |   -1.80 3033 |   -1.59 2988 |  -32.44 3059 |  Gardner-Webb
3083  Nicholas McLean           =  -3.40      135  |   -1.37 2891 |   -2.04 3062 |  -27.50 2998 |  Queens (NC)
3084  Ries Naugle               =  -3.43      203  |   -1.31 2863 |   -2.11 3071 |  -19.97 2796 |  USC Upstate
3085  Bryan Akanmu              =  -3.44       66  |   -1.14 2751 |   -2.30 3086 |  -48.80 3100 |  Chicago St.
3086  Gabe Pickens              =  -3.45       72  |   -1.00 2664 |   -2.45 3093 |  -40.11 3090 |  New Mexico St.
3087  Grant Whitaker            =  -3.50      101  |   -1.40 2908 |   -2.10 3068 |  -32.99 3064 |  Bellarmine
3088  Karris Bilal              =  -3.53      235  |   -1.76 3020 |   -1.77 3026 |  -25.75 2972 |  Texas Southern
3089  Clarence Massamba         =  -3.63      123  |   -2.20 3080 |   -1.42 2932 |  -14.36 2556 |  UC Davis
3090  Trenton Ruth              =  -3.68      131  |   -1.23 2815 |   -2.45 3092 |  -28.88 3020 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  MACALEAB.RICH             =  -3.73      134  |   -1.97 3057 |   -1.77 3025 |  -44.53 3097 |  Ark.-Pine Bluff
3092  Malek Robinson            =  -3.77      163  |   -1.42 2921 |   -2.35 3089 |  -28.60 3016 |  Chicago St.
3093  Jaden Miller              =  -3.87      141  |   -0.83 2534 |   -3.04 3102 |  -41.56 3094 |  Eastern Ill.
3094  Jahseem Felton            =  -3.94      135  |   -1.86 3041 |   -2.07 3064 |  -41.26 3093 |  Alcorn
3095  Clinton Efinda            =  -3.98      233  |   -1.61 2986 |   -2.36 3090 |  -18.39 2734 |  Canisius
3096  Jaden Kempson             =  -4.04      180  |   -2.26 3084 |   -1.78 3029 |  -32.75 3061 |  Florida A&M
3097  Jai’chaunn Hayes          =  -4.09      168  |   -2.09 3071 |   -2.00 3059 |  -43.65 3096 |  Ark.-Pine Bluff
3098  Jordan Muller             =  -4.18      209  |   -2.05 3067 |   -2.14 3075 |  -14.68 2571 |  California Baptist
3099  Jesse Mcintosh            =  -4.21      109  |   -0.53 2217 |   -3.67 3103 |  -28.71 3018 |  William & Mary
3100  Markus Blackwell          =  -4.23       72  |   -2.82 3099 |   -1.41 2924 |  -60.48 3103 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 26
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Ma'Kye Taylor             =  -4.40      169  |   -2.83 3100 |   -1.57 2981 |  -38.92 3087 |  Alcorn
3102  Daisean Williford         =  -4.95      177  |   -2.36 3087 |   -2.59 3096 |  -34.59 3075 |  Florida A&M
3103  Creed Williamson          =  -5.69      196  |   -2.93 3101 |   -2.76 3100 |  -48.03 3099 |  Ark.-Pine Bluff
```
