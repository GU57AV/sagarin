# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-11-29. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 November 29 Sunday, 1289 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 60+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +4.6 points
per 40 minutes; pace = 70.3 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Andrej Stojakovic         =  +6.01      246  |   +5.06    1 |   +0.95  532 |  +34.56   15 |  Illinois
   2  Quinn Ellis               =  +5.71      276  |   +2.90   28 |   +2.82   11 |  +25.05  105 |  St. John's (NY)
   3  Sebastian Williams-Adams  =  +5.59      198  |   +3.34   10 |   +2.26   43 |  +38.96    2 |  Vanderbilt
   4  Tyler Tanner              =  +5.57      251  |   +2.38   66 |   +3.18    3 |  +33.87   19 |  Vanderbilt
   5  Thijs De Ridder           =  +5.42      250  |   +3.39    9 |   +2.03   80 |  +28.78   50 |  Virginia
   6  Toni Bryant               =  +5.35      211  |   +2.68   40 |   +2.67   16 |  +38.71    4 |  Missouri
   7  Dedan Thomas Jr.          =  +5.29      239  |   +3.24   13 |   +2.04   79 |  +28.42   54 |  Houston
   8  Motiejus Krivas           =  +5.25      241  |   +3.14   21 |   +2.12   66 |  +23.21  148 |  Arizona
   9  Isaac Asuma               =  +5.18      244  |   +3.20   16 |   +1.98   91 |  +25.13  103 |  Minnesota
  10  Asim Djulovic             =  +5.07      217  |   +3.71    4 |   +1.36  271 |  +24.77  115 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Pryce Sandfort            =  +4.91      212  |   +3.66    5 |   +1.25  329 |  +29.32   46 |  Nebraska
  12  Brady Koehler             =  +4.83      262  |   +3.58    6 |   +1.25  325 |  +22.56  166 |  Notre Dame
  13  Donovan Dent              =  +4.79      293  |   +1.73  222 |   +3.06    6 |  +25.08  104 |  LSU
  14  Ace Glass III             =  +4.78      192  |   +2.62   47 |   +2.16   55 |  +37.34    7 |  Vanderbilt
  15  Kael Combs                =  +4.75      124  |   +2.29   86 |   +2.46   26 |  +38.90    3 |  Iowa
  16  Jermaine O'Neal Jr.       =  +4.74      142  |   +2.60   51 |   +2.14   58 |  +35.98    9 |  SMU
  17  Simon Majok               =  +4.72      118  |   +1.54  294 |   +3.18    4 |  +34.13   18 |  Nevada
  18  Tomislav Ivisic           =  +4.68      192  |   +3.73    3 |   +0.96  524 |  +36.24    8 |  Illinois
  19  Amari Allen               =  +4.65      240  |   +2.59   54 |   +2.06   74 |  +19.32  258 |  Alabama
  20  Zavier Zens               =  +4.59      205  |   +3.20   17 |   +1.40  257 |  +33.70   21 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Urban Klavzar             =  +4.59      183  |   +2.74   36 |   +1.85  115 |  +23.61  136 |  Florida
  22  Sam Lewis                 =  +4.55      262  |   +2.27   89 |   +2.28   41 |  +25.28   97 |  Virginia
  23  Quentin Coleman           =  +4.50      210  |   +4.06    2 |   +0.44 1057 |  +31.34   28 |  Illinois
  24  Eric Dailey Jr.           =  +4.49      228  |   +2.31   82 |   +2.18   52 |  +27.98   59 |  UCLA
  25  Alijah Arenas             =  +4.48      258  |   +2.77   34 |   +1.71  148 |  +23.23  147 |  Southern California
  26  Jaylen Petty              =  +4.43      215  |   +2.14  105 |   +2.29   38 |  +27.82   61 |  UCLA
  27  Cayden Boozer             =  +4.33      141  |   +2.17  103 |   +2.15   56 |  +29.96   41 |  Duke
  28  Ethan Brown               =  +4.32      229  |   +3.22   14 |   +1.10  422 |  +32.20   22 |  Illinois
  29  Austin Goosby             =  +4.32      213  |   +1.23  462 |   +3.09    5 |  +30.59   34 |  Texas
  30  Tounde Yessoufou          =  +4.27      209  |   +2.05  131 |   +2.22   48 |  +26.09   88 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Rodney Rice               =  +4.26      268  |   +2.02  139 |   +2.24   46 |  +22.87  156 |  Southern California
  32  J.P. Estrella             =  +4.25      223  |   +3.53    7 |   +0.72  739 |  +13.53  532 |  Michigan
  33  Jeremy Dent-Smith         =  +4.23      214  |   +3.08   24 |   +1.15  379 |  +19.56  252 |  Saint Mary's (CA)
  34  Chandler Bing             =  +4.21      203  |   +2.94   27 |   +1.28  309 |  +34.15   16 |  Vanderbilt
  35  Isaiah Johnson            =  +4.19      224  |   +2.43   61 |   +1.76  133 |  +26.73   78 |  Texas
  36  Michael Ruzic             =  +4.18      200  |   +2.06  125 |   +2.12   64 |  +30.18   39 |  LSU
  37  Thomas Haugh              =  +4.17      252  |   +3.27   12 |   +0.90  576 |  +16.01  394 |  Florida
  38  Jaeden Mustaf             =  +4.17      210  |   +1.62  258 |   +2.55   19 |  +27.75   63 |  Indiana
  39  Ivan Kharchenkov          =  +4.12      283  |   +2.82   31 |   +1.29  297 |  +17.99  307 |  Arizona
  40  Tyran Stokes              =  +4.04      185  |   +1.50  319 |   +2.54   20 |  +24.67  117 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Joseph Tugler             =  +4.04      188  |   +2.51   58 |   +1.53  205 |  +27.21   70 |  Houston
  42  Matas Vokietaitis         =  +4.01      205  |   +1.71  229 |   +2.30   36 |  +29.47   45 |  Texas
  43  Shelton Henderson         =  +3.98      267  |   +0.92  680 |   +3.06    7 |  +23.99  124 |  Miami (FL)
  44  Cooper Koch               =  +3.93      166  |   +1.94  160 |   +1.99   88 |  +31.12   30 |  Iowa
  45  Brandon Williams          =  +3.87      150  |   +2.12  111 |   +1.76  134 |  +35.89   10 |  UCLA
  46  Jake Hall                 =  +3.87      223  |   +2.10  113 |   +1.77  130 |  +17.97  310 |  New Mexico
  47  Ben Hammond               =  +3.85      218  |   +2.17  102 |   +1.67  157 |  +21.71  187 |  Virginia Tech
  48  Abdi Bashir Jr.           =  +3.85      207  |   +2.42   63 |   +1.43  246 |  +28.12   57 |  LSU
  49  Jacob Cofie               =  +3.83      187  |   +1.47  334 |   +2.36   32 |  +26.07   89 |  Southern California
  50  Damarion Dennis           =  +3.81      157  |   +0.96  644 |   +2.85   10 |  +29.11   47 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Dra Gibbs-Lawhorn         =  +3.80      216  |   +1.81  192 |   +1.99   87 |  +23.31  146 |  Texas Tech
  52  Dovydas Butka             =  +3.79      275  |   +2.20   98 |   +1.59  186 |  +17.02  345 |  Boise St.
  53  Jalen Shelley             =  +3.79      207  |   +2.69   38 |   +1.10  427 |  +21.03  205 |  Texas A&M
  54  Peter Bandelj             =  +3.78      179  |   +1.06  557 |   +2.73   12 |  +21.02  206 |  Nevada
  55  Baye Ndongo               =  +3.77      236  |   +2.10  117 |   +1.67  159 |  +20.69  221 |  Pittsburgh
  56  Cruz Davis                =  +3.74      275  |   +0.46 1092 |   +3.28    2 |  +20.82  214 |  Texas Tech
  57  Mercy Miller              =  +3.73      212  |   +3.18   18 |   +0.55  926 |  +26.25   85 |  Houston
  58  Tre Singleton             =  +3.72      211  |   +1.22  465 |   +2.50   24 |  +15.91  397 |  Iowa St.
  59  Caleb Gaskins             =  +3.71      185  |   +1.48  330 |   +2.23   47 |  +31.83   25 |  Miami (FL)
  60  Dallin Hall               =  +3.70      264  |   +3.02   25 |   +0.68  786 |  +24.43  120 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Brent Bland               =  +3.69      147  |   +2.01  142 |   +1.68  155 |  +30.08   40 |  Miami (FL)
  62  Damon Wilkinson           =  +3.68      136  |   +1.91  164 |   +1.77  129 |  +31.58   26 |  Nebraska
  63  Paul Djobet               =  +3.67      237  |   +2.64   44 |   +1.02  475 |  +25.00  106 |  Texas St.
  64  Ben Henshall              =  +3.66      170  |   +1.74  218 |   +1.92  105 |  +26.09   87 |  Ole Miss
  65  Wes Enis                  =  +3.65      256  |   +2.59   53 |   +1.05  459 |  +15.84  401 |  Creighton
  66  Adonis Ratliff            =  +3.64      166  |   +2.03  137 |   +1.61  182 |  +30.28   38 |  Southern California
  67  Layden Blocker            =  +3.61      181  |   +0.71  868 |   +2.90    8 |  +21.63  192 |  DePaul
  68  Adam Clark                =  +3.61      216  |   +1.50  314 |   +2.10   68 |  +22.61  165 |  Ole Miss
  69  Jonathan Powell           =  +3.59      292  |   +1.67  240 |   +1.92  103 |  +17.79  319 |  Pittsburgh
  70  Anthony Robinson II       =  +3.56      185  |   +1.78  202 |   +1.78  127 |  +27.22   69 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Stefan Vaaks              =  +3.55      203  |   +2.42   62 |   +1.12  404 |  +31.26   29 |  Illinois
  72  Hampton Sanders           =  +3.53      156  |   +2.64   46 |   +0.90  585 |  +23.93  130 |  Columbia
  73  Darren Harris             =  +3.53      216  |   +3.29   11 |   +0.24 1314 |  +24.85  112 |  Indiana
  74  Collin Chandler           =  +3.52      241  |   +3.14   19 |   +0.39 1111 |  +18.19  296 |  BYU
  75  Evan Ipsaro               =  +3.51      145  |   +1.80  197 |   +1.71  147 |  +21.75  185 |  Miami (OH)
  76  Juke Harris               =  +3.50      202  |   +1.13  510 |   +2.37   30 |  +19.37  256 |  Tennessee
  77  Ryder Frost               =  +3.50      111  |   +1.19  482 |   +2.31   34 |  +34.61   14 |  George Washington
  78  Chance Mallory            =  +3.49      259  |   +2.82   32 |   +0.67  787 |  +22.51  167 |  Virginia
  79  Mason Falslev             =  +3.49      256  |   +3.10   23 |   +0.39 1107 |  +24.36  122 |  Utah St.
  80  Robert Wright III         =  +3.48      123  |   +3.14   20 |   +0.35 1159 |  +29.63   44 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Alvaro Folgueiras         =  +3.48      187  |   +2.34   74 |   +1.14  390 |  +17.32  332 |  Louisville
  82  Brandon Bass Jr.          =  +3.47      124  |   +2.33   75 |   +1.14  393 |  +33.79   20 |  Florida St.
  83  Preston Edmead            =  +3.46      242  |   +3.22   15 |   +0.24 1305 |  +22.19  177 |  NC State
  84  Trevin Jirak              =  +3.46      118  |   +2.82   33 |   +0.64  824 |  +34.90   13 |  Iowa
  85  Braylon Mullins           =  +3.46      158  |   +2.35   73 |   +1.11  415 |  +18.85  272 |  UConn
  86  Warren Keel               =  +3.45      192  |   +2.04  133 |   +1.41  249 |   +9.06  836 |  Radford
  87  Dylan Mingo               =  +3.45      193  |   +1.90  167 |   +1.55  201 |  +20.64  222 |  Baylor
  88  Joe Philon III            =  +3.45      167  |   +1.90  168 |   +1.55  202 |  +29.83   42 |  UCLA
  89  Kimani Hamilton           =  +3.45      208  |   +1.62  256 |   +1.83  119 |  +15.25  436 |  Mississippi St.
  90  Michael Gray Jr.          =  +3.44      139  |   +1.23  459 |   +2.21   49 |  +19.66  244 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  David Iweze               =  +3.43       78  |   +1.38  375 |   +2.05   77 |  +38.51    5 |  Cincinnati
  92  Keanu Dawes               =  +3.42      163  |   +1.80  196 |   +1.62  172 |  +23.47  142 |  Kansas
  93  Trey Kaufman-Renn         =  +3.42      210  |   +0.90  689 |   +2.52   23 |  +20.20  233 |  Kansas
  94  Chase McCarty             =  +3.41      150  |   +1.16  496 |   +2.25   44 |  +26.91   77 |  Houston
  95  John Mobley Jr.           =  +3.41      253  |   +2.12  112 |   +1.29  299 |  +15.61  414 |  Ohio St.
  96  Antwone Woolfolk          =  +3.38      138  |   +1.28  430 |   +2.10   67 |  +21.40  197 |  Miami (OH)
  97  Delrecco Gillespie        =  +3.38      196  |   +1.89  171 |   +1.50  223 |  +23.90  131 |  Houston
  98  Caleb Holt                =  +3.38      255  |   +2.37   69 |   +1.00  489 |  +17.57  323 |  Arizona
  99  Coen Carr                 =  +3.37      141  |   +1.82  188 |   +1.55  197 |  +23.09  152 |  Michigan St.
 100  Cale Jacobsen             =  +3.37      181  |   +0.90  687 |   +2.47   25 |  +24.93  109 |  Nebraska


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Blake Barkley             =  +3.37      151  |   +2.37   71 |   +1.00  492 |  +27.11   73 |  Grand Canyon
 102  Sonny Wilson              =  +3.36      290  |   +2.33   78 |   +1.03  468 |  +13.34  546 |  South Fla.
 103  Robert Fields             =  +3.36      198  |   +2.38   67 |   +0.98  512 |  +26.37   82 |  Texas St.
 104  Brayden Shorter           =  +3.35      179  |   +1.29  425 |   +2.06   75 |  +27.03   75 |  Murray St.
 105  Vincent Iwuchukwu         =  +3.33      196  |   +3.12   22 |   +0.21 1345 |  +18.31  290 |  Georgetown
 106  Luka Bogavac              =  +3.31      111  |   +2.45   60 |   +0.86  614 |  +28.73   53 |  Oklahoma St.
 107  Alex Condon               =  +3.31      225  |   +1.86  179 |   +1.45  241 |  +15.34  429 |  Florida
 108  Xavion Staton             =  +3.31      223  |   +2.66   41 |   +0.65  804 |  +23.33  145 |  Oregon St.
 109  DJ Hall                   =  +3.30      231  |   +3.02   26 |   +0.28 1258 |  +23.80  134 |  Texas St.
 110  BJ Davis                  =  +3.30      240  |   +0.93  666 |   +2.36   31 |  +15.39  426 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Jalil Bethea              =  +3.28      161  |   +1.59  271 |   +1.70  152 |  +22.65  163 |  Pittsburgh
 112  Dante Allen               =  +3.22      243  |   +1.70  231 |   +1.52  212 |  +22.25  174 |  Miami (FL)
 113  Tae Simmons               =  +3.21      183  |   +2.37   70 |   +0.84  627 |  +18.06  306 |  San Diego St.
 114  Taylen Kinney             =  +3.20      214  |   +1.57  278 |   +1.63  168 |  +20.63  223 |  Kansas
 115  Elijah Perryman           =  +3.19      121  |   +1.92  162 |   +1.27  316 |  +24.99  108 |  Cincinnati
 116  Brian Carter Jr.          =  +3.18      200  |   +1.19  483 |   +1.99   89 |  +11.87  641 |  William & Mary
 117  David Punch               =  +3.18      220  |   +2.23   94 |   +0.95  539 |  +25.25  100 |  Texas
 118  Nojus Indrusaitis         =  +3.17      207  |   +1.94  161 |   +1.23  335 |  +15.81  404 |  California
 119  Patrick Ngongba           =  +3.17      189  |   +1.43  355 |   +1.74  139 |  +19.60  248 |  Duke
 120  Jason Crowe Jr            =  +3.14      252  |   +2.00  144 |   +1.14  396 |  +28.77   51 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Braden Huff               =  +3.12      220  |   +2.29   87 |   +0.83  642 |  +14.20  490 |  Gonzaga
 122  RJ Smith                  =  +3.11      113  |   +0.68  887 |   +2.43   27 |  +27.59   65 |  UC Santa Barbara
 123  Jamichael Davis           =  +3.10      140  |   +2.51   57 |   +0.59  868 |  +22.66  162 |  Rutgers
 124  Benjamin Bill             =  +3.10      217  |   +1.96  155 |   +1.14  391 |  +18.44  284 |  St. Bonaventure
 125  Johann Grünloh            =  +3.09      268  |   +1.15  502 |   +1.94   99 |  +21.36  199 |  Virginia
 126  Jeremiah Wilkinson        =  +3.08      156  |   +0.94  661 |   +2.14   57 |  +23.82  132 |  Arkansas
 127  Jamichael Stillwell       =  +3.07      150  |   +1.27  441 |   +1.80  122 |  +23.06  154 |  Texas Tech
 128  Mo Dioubate               =  +3.07      200  |   +1.00  609 |   +2.06   72 |  +24.38  121 |  LSU
 129  Jeremy Fears Jr.          =  +3.06      206  |   +1.66  248 |   +1.41  251 |  +18.13  300 |  Michigan St.
 130  Davi Remagen              =  +3.05      177  |   +1.88  173 |   +1.17  368 |  +11.93  635 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Somto Cyril               =  +3.05      186  |   +0.42 1137 |   +2.62   17 |  +26.41   81 |  Miami (FL)
 132  Taj DeGourville           =  +3.04      118  |   +0.83  754 |   +2.21   50 |  +30.74   32 |  Nebraska
 133  Anthony Felesi            =  +3.04      219  |   +0.75  834 |   +2.29   40 |  +19.36  257 |  Oklahoma St.
 134  Samet Yigitoglu           =  +3.03      159  |   +2.13  106 |   +0.90  577 |  +27.29   68 |  Indiana
 135  Daniel Freitag            =  +3.02      212  |   +2.26   90 |   +0.76  710 |  +22.22  176 |  Oregon St.
 136  Rylan Griffen             =  +3.02      192  |   +0.84  744 |   +2.18   53 |  +17.29  333 |  Texas A&M
 137  Jesse McCulloch           =  +3.02       88  |   +1.73  225 |   +1.29  300 |  +28.31   55 |  Michigan St.
 138  Josh Hubbard              =  +3.01      265  |   +1.51  309 |   +1.50  222 |  +11.44  668 |  Mississippi St.
 139  Garrett Sundra            =  +3.01      183  |   +1.59  272 |   +1.42  247 |  +15.84  400 |  James Madison
 140  Ethan Roberts             =  +2.99      229  |   +1.37  382 |   +1.63  170 |  +19.82  239 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Aidan Mahaney             =  +2.99      124  |   +2.30   83 |   +0.68  781 |  +25.27   99 |  UC Santa Barbara
 142  Gavin Hightower           =  +2.98      177  |   -0.67 2374 |   +3.66    1 |  +16.49  374 |  Providence
 143  Berke Buyuktuncel         =  +2.98      194  |   +1.68  239 |   +1.30  295 |  +29.79   43 |  Vanderbilt
 144  Solomon Callaghan         =  +2.97      243  |   +2.12  110 |   +0.85  617 |  +24.02  123 |  Utah St.
 145  Lucas Morillo             =  +2.97       80  |   +1.74  216 |   +1.23  337 |  +43.80    1 |  Illinois
 146  Kellen Pickett            =  +2.96      220  |   +2.12  109 |   +0.84  631 |  +14.89  452 |  Wright St.
 147  Isaia Howard              =  +2.96      130  |   +1.67  242 |   +1.29  303 |  +28.88   48 |  Iowa
 148  Mantas Juzenas            =  +2.95      280  |   +2.53   56 |   +0.43 1067 |  +15.34  430 |  Saint Mary's (CA)
 149  Josh Clark                =  +2.95      103  |   +1.57  280 |   +1.38  268 |  +27.08   74 |  Marquette
 150  Elijah Williams           =  +2.94      163  |   +1.83  184 |   +1.11  416 |  +21.67  190 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Kevair Kennedy            =  +2.93      254  |   +2.07  123 |   +0.86  612 |  +15.16  439 |  Wake Forest
 152  Jacobe Coleman            =  +2.93      188  |   +0.88  705 |   +2.05   78 |   +2.68 1307 |  Sam Houston
 153  Luke Almodovar            =  +2.91      184  |   +2.26   92 |   +0.65  802 |  +11.98  631 |  Memphis
 154  Trent Pierce              =  +2.90      207  |   +1.77  208 |   +1.13  400 |  +28.79   49 |  Missouri
 155  Jackson Fields            =  +2.90      206  |   +1.94  158 |   +0.96  527 |  +17.85  315 |  Georgia Tech
 156  Jacob Walker              =  +2.90      208  |   +2.72   37 |   +0.18 1382 |  +19.45  254 |  Oklahoma St.
 157  Koree Cotton              =  +2.90      169  |   +1.09  540 |   +1.81  121 |  +21.09  203 |  DePaul
 158  Tre White                 =  +2.89      229  |   +1.44  349 |   +1.45  243 |  +17.90  313 |  Kansas
 159  Chase Foster              =  +2.88      219  |   +2.10  116 |   +0.79  680 |  +18.56  280 |  Pittsburgh
 160  Nikola Kusturica          =  +2.88      230  |   +1.31  411 |   +1.56  195 |  +22.69  161 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Jordan Scott              =  +2.87      155  |   +1.38  371 |   +1.49  226 |  +17.94  311 |  Michigan St.
 162  Gavin Walsh               =  +2.87      219  |   +2.65   43 |   +0.22 1328 |  +13.00  563 |  UNCW
 163  Austin Rapp               =  +2.87      145  |   +1.54  291 |   +1.33  280 |  +21.63  191 |  Wisconsin
 164  Markus Burton             =  +2.87      204  |   +2.23   95 |   +0.64  822 |  +23.35  144 |  Indiana
 165  Armelo Boone              =  +2.87      180  |   +0.93  663 |   +1.93  101 |   +6.92  977 |  Western Ky.
 166  Miles Sadler              =  +2.87      198  |   +1.84  182 |   +1.02  478 |  +15.26  435 |  West Virginia
 167  Bryce Lindsay             =  +2.86      194  |   +1.31  415 |   +1.55  199 |  +22.16  178 |  Indiana
 168  Kingston Tosi             =  +2.86      208  |   +1.67  244 |   +1.20  352 |  +23.57  138 |  Utah St.
 169  Dior Johnson              =  +2.86      280  |   +1.81  189 |   +1.04  462 |   +7.70  929 |  UCF
 170  Nasir Meyer               =  +2.86      196  |   +1.23  463 |   +1.63  169 |  +17.97  309 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Vangelis Zougris          =  +2.86      221  |   +2.87   29 |   -0.01 1618 |  +16.93  352 |  Saint Mary's (CA)
 172  Adrien Stevens            =  +2.85      222  |   +1.52  303 |   +1.33  281 |  +13.24  557 |  Marquette
 173  Martin Somerville         =  +2.84      139  |   +1.79  199 |   +1.04  465 |  +19.92  237 |  West Virginia
 174  Chauncey Wiggins          =  +2.82      104  |   +2.04  135 |   +0.78  681 |  +19.58  250 |  Gonzaga
 175  Na'jai Hines              =  +2.82      128  |   +2.05  129 |   +0.77  690 |  +20.23  232 |  UConn
 176  Zymicah Wilkins           =  +2.82      110  |   +2.62   48 |   +0.21 1350 |  +30.30   37 |  NC State
 177  Santiago Trouet           =  +2.82      148  |   +1.12  525 |   +1.71  149 |  +25.35   96 |  Ole Miss
 178  Isaiah Denis              =  +2.82      106  |   +1.30  422 |   +1.52  211 |  +23.54  140 |  North Carolina
 179  Ade Popoola               =  +2.81      187  |   +1.70  233 |   +1.11  413 |  +18.17  299 |  DePaul
 180  Adrian Myers              =  +2.80      181  |   +0.78  800 |   +2.02   82 |  +14.61  468 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  MJ Collins                =  +2.80      211  |   +1.53  298 |   +1.27  312 |  +16.86  356 |  Cincinnati
 182  Royce Parham              =  +2.80      226  |   +0.79  796 |   +2.01   83 |  +13.26  555 |  Marquette
 183  Dimp Pernell              =  +2.79      202  |   +1.45  345 |   +1.34  276 |  +24.99  107 |  Texas St.
 184  Mihailo Petrovic          =  +2.77      148  |   +1.05  567 |   +1.72  144 |  +14.33  482 |  Seton Hall
 185  Lachlan Crate             =  +2.77      137  |   +1.21  470 |   +1.56  196 |  +26.52   80 |  Murray St.
 186  Jayden Ross               =  +2.76      180  |   +1.38  376 |   +1.38  263 |  +15.04  443 |  UConn
 187  Jasper Johnson            =  +2.75      159  |   +0.93  676 |   +1.83  118 |  +15.80  405 |  Oregon
 188  Sadiq White Jr.           =  +2.74      179  |   +1.20  477 |   +1.54  203 |  +15.46  422 |  Syracuse
 189  Malik Presley             =  +2.72       93  |   +1.25  449 |   +1.47  237 |  +31.03   31 |  George Mason
 190  François Wibaut           =  +2.72      147  |   +1.12  513 |   +1.60  184 |  +18.58  278 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Dorian Finister           =  +2.72      162  |   +0.66  913 |   +2.06   71 |  +14.06  498 |  Charlotte
 192  Jordan Burks              =  +2.71      183  |   +2.26   91 |   +0.45 1043 |  +19.67  243 |  Oklahoma St.
 193  Churchill Abass           =  +2.71      106  |   +2.02  140 |   +0.69  775 |  +16.16  387 |  UCF
 194  Ryan Prather Jr.          =  +2.70      217  |   +0.87  724 |   +1.84  117 |  +13.67  525 |  Iowa St.
 195  Trey Parker               =  +2.70      167  |   +0.84  740 |   +1.86  113 |  +14.93  449 |  Seton Hall
 196  Javan Buchanan            =  +2.70      133  |   +1.10  533 |   +1.60  185 |  +19.64  246 |  West Virginia
 197  JJ Mandaquit              =  +2.70      251  |   +1.40  363 |   +1.29  296 |  +15.01  446 |  Arizona
 198  Caden Hinker              =  +2.70      105  |   +2.23   96 |   +0.47 1017 |  +23.58  137 |  Lamar University
 199  Moustapha Thiam           =  +2.69      168  |   +1.67  243 |   +1.02  477 |  +10.52  735 |  Michigan
 200  Jakai Newton              =  +2.69      238  |   +1.12  516 |   +1.57  193 |   +9.59  796 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Seth Trimble              =  +2.69      169  |   +2.23   97 |   +0.46 1025 |  +13.41  540 |  Louisville
 202  Will Hornseth             =  +2.69      207  |   +2.54   55 |   +0.15 1422 |  +25.36   95 |  Utah St.
 203  Armoni Zeigler            =  +2.67      246  |   +1.10  532 |   +1.57  190 |  +16.43  376 |  Boston College
 204  DJ Thomas                 =  +2.66      202  |   +0.71  862 |   +1.95   94 |  +18.44  283 |  TCU
 205  Kashie Natt               =  +2.66      208  |   +2.08  120 |   +0.58  885 |  +18.19  295 |  Oklahoma St.
 206  Paul McNeil, Jr.          =  +2.65      250  |   +1.88  174 |   +0.78  689 |  +19.27  261 |  NC State
 207  Kenny Noland              =  +2.65       88  |   +1.14  504 |   +1.51  218 |  +22.03  180 |  Michigan
 208  John Blackwell            =  +2.64      202  |   +0.89  698 |   +1.75  136 |  +16.60  367 |  Duke
 209  Eric Dibami               =  +2.64       93  |   +1.46  337 |   +1.18  364 |  +27.80   62 |  UC Santa Barbara
 210  Rubén Prey                =  +2.63      210  |   +1.61  261 |   +1.02  479 |  +20.26  229 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Jackson McAndrew          =  +2.63      140  |   +2.33   76 |   +0.30 1234 |  +20.93  210 |  Creighton
 212  Kyan Evans                =  +2.63      237  |   +1.12  522 |   +1.51  216 |  +18.22  294 |  Minnesota
 213  Isiah Harwell             =  +2.62      194  |   +1.87  177 |   +0.75  716 |  +14.30  484 |  Gonzaga
 214  Fredrick King             =  +2.62       94  |   +2.30   85 |   +0.31 1210 |  +22.26  173 |  Creighton
 215  Elias Rapieque            =  +2.61      132  |   +0.06 1559 |   +2.56   18 |  +12.59  589 |  Loyola Chicago
 216  Damari Wheeler-Thomas     =  +2.61      270  |   +2.28   88 |   +0.33 1196 |  +14.13  494 |  Boise St.
 217  Tyler Tejada              =  +2.60      188  |   +1.35  390 |   +1.25  326 |  +17.23  337 |  Cincinnati
 218  Rowan Brumbaugh           =  +2.60      144  |   +1.03  587 |   +1.57  191 |  +19.49  253 |  SMU
 219  Jason Rivera-Torres       =  +2.60      167  |   +1.33  400 |   +1.27  310 |  +16.80  360 |  High Point
 220  Ty Owens                  =  +2.60      183  |   +1.95  157 |   +0.65  810 |  +13.68  523 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Quentin Jones             =  +2.60      262  |   +1.56  282 |   +1.03  469 |   +7.62  934 |  Saint Louis
 222  Jaylen Crocker-Johnson    =  +2.58      206  |   +2.74   35 |   -0.15 1819 |  +20.05  235 |  Minnesota
 223  Jackson Shelstad          =  +2.58      224  |   +1.16  497 |   +1.42  248 |  +13.05  561 |  Louisville
 224  Braeden Smith             =  +2.58      264  |   +2.38   65 |   +0.20 1364 |  +17.45  326 |  Notre Dame
 225  Zak Smrekar               =  +2.58      237  |   +1.45  340 |   +1.12  405 |  +16.89  353 |  Boston College
 226  Mark Mitchell             =  +2.58      168  |   +2.05  128 |   +0.53  954 |  +31.89   24 |  Missouri
 227  Tate Sage                 =  +2.57      115  |   +1.23  460 |   +1.35  275 |  +31.40   27 |  Iowa
 228  Mason Bendinger           =  +2.57      104  |   +2.00  143 |   +0.56  905 |  +19.87  238 |  Western Mich.
 229  Karson Templin            =  +2.55      190  |   +1.39  368 |   +1.16  375 |  +22.63  164 |  Utah St.
 230  Amari Evans               =  +2.54      163  |   +1.92  163 |   +0.62  840 |  +27.36   67 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Chance Gladden            =  +2.54      218  |   +3.49    8 |   -0.96 2687 |  +13.31  548 |  San Diego St.
 232  Marcus Millender          =  +2.53      211  |   +2.37   68 |   +0.15 1420 |  +13.97  505 |  Georgia
 233  Styles Phipps             =  +2.52      199  |   +1.04  578 |   +1.48  231 |  +14.86  456 |  Nevada
 234  Braedan Lue               =  +2.52      137  |   +0.75  820 |   +1.76  132 |  +19.92  236 |  Tennessee
 235  Baraka Okojie             =  +2.51      223  |   +0.38 1189 |   +2.13   59 |  +19.72  242 |  George Mason
 236  Trent Perry               =  +2.51      204  |   -0.03 1667 |   +2.54   22 |  +24.68  116 |  UCLA
 237  Ben Roseborough           =  +2.48      242  |   +2.07  124 |   +0.41 1081 |  +10.56  732 |  Towson
 238  Bobby Durkin              =  +2.48      208  |   +1.39  369 |   +1.09  434 |  +19.04  267 |  Minnesota
 239  Roman Siulepa             =  +2.48      128  |   +0.53 1024 |   +1.94   98 |  +25.23  101 |  Ole Miss
 240  Thierry Darlan            =  +2.47      177  |   +2.36   72 |   +0.12 1458 |  +12.31  608 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Corey Hadnot II           =  +2.47      128  |   +0.69  884 |   +1.79  126 |  +28.23   56 |  Houston
 242  Kalek House               =  +2.46      171  |   +0.52 1038 |   +1.94   97 |  +13.81  514 |  Xavier
 243  Jordan Frison             =  +2.46      180  |   +1.83  185 |   +0.64  826 |  +13.93  509 |  Wichita St.
 244  Jax Kerr                  =  +2.46      116  |   +1.77  206 |   +0.68  777 |  +17.04  344 |  Saint Louis
 245  Bryson Tiller             =  +2.45      219  |   +1.20  472 |   +1.25  328 |  +27.15   71 |  Missouri
 246  Jayden Reid               =  +2.45      281  |   +1.60  264 |   +0.85  623 |   +7.14  962 |  Memphis
 247  Derek Dixon               =  +2.45      275  |   +1.69  234 |   +0.76  712 |  +13.97  507 |  Arizona
 248  Jordan Ross               =  +2.44      172  |   +1.51  308 |   +0.93  554 |  +14.26  487 |  California
 249  Jared Turner              =  +2.44      170  |   +1.97  150 |   +0.47 1021 |  +11.92  637 |  Old Dominion
 250  Michael Cooper            =  +2.44      183  |   +0.81  771 |   +1.62  171 |  +13.12  560 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Jordan Pope               =  +2.44      220  |   +1.90  169 |   +0.54  945 |  +16.66  365 |  Texas A&M
 252  Lincoln Williams          =  +2.43      116  |   +2.10  119 |   +0.33 1183 |  +30.65   33 |  Illinois
 253  Connor May                =  +2.42      120  |   +0.80  782 |   +1.62  178 |  +12.65  581 |  Yale
 254  Dez White                 =  +2.41      115  |   +1.51  310 |   +0.91  575 |  +13.29  551 |  Temple
 255  Brogan Madson             =  +2.41      153  |   +1.97  149 |   +0.44 1054 |  +11.46  665 |  St. Thomas (MN)
 256  Emmanuel Manyuon          =  +2.41      225  |   +0.12 1486 |   +2.29   39 |  +11.91  638 |  Marshall
 257  Mason Williams            =  +2.41      190  |   +1.36  386 |   +1.05  460 |  +13.97  504 |  Seattle U
 258  Daniel Culberson          =  +2.41       61  |   +1.27  440 |   +1.14  389 |  +23.65  135 |  CSUN
 259  Lateef Patrick Jr         =  +2.40      222  |   +2.33   77 |   +0.07 1505 |  +11.35  676 |  Fordham
 260  Isaac Williams            =  +2.40      196  |   +1.11  531 |   +1.30  294 |  +16.97  348 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Andrija Grbovic           =  +2.40      114  |   +1.24  456 |   +1.17  372 |  +22.69  160 |  Oklahoma St.
 262  Garwey Dual               =  +2.40      137  |   +1.82  187 |   +0.58  886 |  +13.82  513 |  Syracuse
 263  Damarius Owens            =  +2.40      117  |   +1.13  509 |   +1.26  318 |  +20.51  226 |  Marquette
 264  Kellen Thames             =  +2.39      178  |   +0.77  805 |   +1.62  174 |  +11.37  673 |  Saint Louis
 265  Eduardo Klafke            =  +2.39      237  |   +2.68   39 |   -0.29 1994 |  +16.38  377 |  Butler
 266  Amadou Seini              =  +2.39      105  |   +0.65  923 |   +1.74  138 |  +22.01  181 |  West Virginia
 267  Owen Foxwell              =  +2.39      204  |   +1.20  476 |   +1.19  356 |  +15.66  413 |  Wisconsin
 268  Silas Demary Jr.          =  +2.39      183  |   +1.29  427 |   +1.10  423 |  +12.66  579 |  UConn
 269  Jacolb Fredson-Cole       =  +2.38      203  |   +1.50  320 |   +0.89  594 |   +9.14  829 |  Georgia St.
 270  Christian Collins         =  +2.38       65  |   +1.58  277 |   +0.80  668 |  +37.68    6 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Joey Chammaa              =  +2.38      271  |   +1.32  406 |   +1.06  456 |   +9.66  790 |  San Jose St.
 272  Keyshawn Hall             =  +2.37      252  |   +1.72  227 |   +0.66  798 |  +18.63  276 |  St. John's (NY)
 273  Tamin Lipsey              =  +2.37      214  |   -0.52 2218 |   +2.89    9 |  +12.95  565 |  Iowa St.
 274  Eemeli Yalaho             =  +2.37      128  |   +2.12  108 |   +0.25 1301 |  +23.94  127 |  NC State
 275  Kory Mincy                =  +2.37      200  |   +1.04  571 |   +1.32  283 |  +17.20  338 |  South Carolina
 276  Uzziah Buntyn             =  +2.36      120  |   +1.73  223 |   +0.63  831 |  +12.25  615 |  NIU
 277  Kennard Davis Jr.         =  +2.36      212  |   +1.27  439 |   +1.09  433 |  +26.21   86 |  Missouri
 278  Marcus Scurry             =  +2.34      114  |   +1.33  396 |   +1.01  483 |  +16.06  390 |  SFA
 279  Gavin Ward                =  +2.34      177  |   +1.12  524 |   +1.22  340 |  +10.62  723 |  William & Mary
 280  Jordan Butler             =  +2.34      110  |   +0.81  778 |   +1.53  206 |  +18.56  279 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Mike Nwoko                =  +2.33      189  |   +0.93  671 |   +1.40  252 |  +14.78  459 |  Xavier
 282  Landen Joseph             =  +2.33      184  |   +0.84  745 |   +1.49  225 |  +11.44  669 |  Dayton
 283  Juan Fernández            =  +2.33      167  |   +1.35  389 |   +0.97  514 |  +18.40  287 |  South Carolina
 284  Andrija Jelavic           =  +2.32      187  |   +1.48  329 |   +0.84  630 |  +15.51  416 |  Ohio St.
 285  Kur Teng                  =  +2.32      105  |   +1.71  230 |   +0.61  856 |  +24.88  111 |  Michigan St.
 286  JJ Andrews                =  +2.32      141  |   +1.45  343 |   +0.87  605 |  +18.49  282 |  Arkansas
 287  Arness Lawson             =  +2.31      167  |   +1.32  408 |   +1.00  493 |  +13.97  506 |  Duquesne
 288  Jack Stanton              =  +2.31      178  |   +1.04  570 |   +1.27  315 |   +8.50  877 |  Princeton
 289  Omari Witherspoon         =  +2.31      171  |   +0.19 1411 |   +2.12   65 |  +20.79  218 |  George Washington
 290  Trent Lincoln             =  +2.30      114  |   +1.02  599 |   +1.28  304 |  +24.82  114 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Juslin Bodo Bodo          =  +2.30      122  |   +1.74  220 |   +0.57  901 |  +22.91  155 |  Baylor
 292  Kobe McDowell-White       =  +2.30      229  |   +1.75  214 |   +0.55  927 |   +8.33  884 |  Chattanooga
 293  Maxim Klitschko           =  +2.29       99  |   +0.77  808 |   +1.53  208 |  +18.50  281 |  East Carolina
 294  Keitenn Bristow           =  +2.29      146  |   +1.04  580 |   +1.26  324 |  +17.00  347 |  Alabama
 295  Isaac Carr                =  +2.29      207  |   +0.96  640 |   +1.33  282 |  +14.20  491 |  Wake Forest
 296  Austin Herro              =  +2.29      154  |   +1.60  266 |   +0.69  769 |   +8.92  849 |  St. Thomas (MN)
 297  Kash Polk                 =  +2.28      132  |   +1.51  311 |   +0.77  691 |   +8.14  900 |  Jacksonville St.
 298  Reed Bailey               =  +2.28      100  |   +0.65  926 |   +1.63  167 |  +25.96   91 |  St. John's (NY)
 299  Seydou Traore             =  +2.28      129  |   +1.11  530 |   +1.17  370 |  +16.95  351 |  West Virginia
 300  Acaden Lewis              =  +2.27      299  |   +0.66  908 |   +1.61  181 |  +20.05  234 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Matt Mayock               =  +2.27      200  |   +1.67  241 |   +0.59  867 |   +9.18  826 |  American
 302  Darin Smith, Jr.          =  +2.26      134  |   +2.40   64 |   -0.14 1802 |  +19.66  245 |  Rutgers
 303  Dame Sarr                 =  +2.25      180  |   +0.88  710 |   +1.38  265 |  +17.29  334 |  Duke
 304  Jace Whiting              =  +2.25      156  |   +1.48  327 |   +0.77  699 |  +18.09  303 |  UTEP
 305  Jackson Keith             =  +2.25      175  |   +1.04  582 |   +1.21  345 |  +16.96  350 |  Davidson
 306  Josiah Moseley            =  +2.25      130  |   -0.48 2176 |   +2.73   13 |  +24.85  113 |  Texas Tech
 307  Hudson Greer              =  +2.25      157  |   +0.60  961 |   +1.65  165 |  +15.67  411 |  Creighton
 308  Azavier Robinson          =  +2.24      154  |   +2.61   49 |   -0.36 2088 |  +24.46  118 |  UCLA
 309  Narcisse Ngoy             =  +2.24      105  |   +0.18 1426 |   +2.06   73 |  +19.79  240 |  Auburn
 310  Sananda Fru               =  +2.24      192  |   -0.44 2132 |   +2.68   14 |  +14.45  477 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Ian Platteeuw             =  +2.24      194  |   +0.73  845 |   +1.51  215 |  +16.06  392 |  Davidson
 312  Joshua Dent               =  +2.24      278  |   +2.25   93 |   -0.01 1620 |  +13.36  544 |  Saint Mary's (CA)
 313  Nathan De Sousa           =  +2.24      108  |   +2.32   79 |   -0.09 1732 |  +18.24  292 |  Gonzaga
 314  Nikos Chitikoudis         =  +2.24      131  |   -0.03 1663 |   +2.26   42 |  +17.47  324 |  Xavier
 315  Leroy Blyden Jr.          =  +2.23      230  |   +0.94  658 |   +1.29  298 |  +15.76  407 |  Kansas
 316  Peyton Law                =  +2.23      218  |   +1.12  521 |   +1.11  412 |   +6.96  973 |  South Alabama
 317  Brock Harding             =  +2.23      282  |   +1.62  257 |   +0.61  855 |  +12.80  571 |  TCU
 318  Oziyah Sellers            =  +2.23      236  |   +0.85  734 |   +1.38  262 |  +14.50  472 |  SMU
 319  Ilias Kamardine           =  +2.23      200  |   -0.44 2136 |   +2.67   15 |  +19.42  255 |  Ole Miss
 320  Obinna Ekezie Jr.         =  +2.22       99  |   +1.52  306 |   +0.70  761 |  +21.00  208 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Jarin Stevenson           =  +2.22      168  |   +0.49 1057 |   +1.73  143 |  +14.05  500 |  North Carolina
 322  Jerrin Samuel             =  +2.22       77  |   +0.89  697 |   +1.33  279 |  +23.41  143 |  Furman
 323  Stas Sivka                =  +2.22      128  |   +1.24  454 |   +0.98  511 |  +14.07  497 |  William & Mary
 324  Domen Petrovic            =  +2.21       73  |   +0.34 1245 |   +1.87  109 |  +25.58   93 |  Florida
 325  Tru Washington            =  +2.21      239  |   +0.25 1352 |   +1.96   93 |  +11.68  651 |  Xavier
 326  Thomas Dowd               =  +2.21      180  |   +0.56  992 |   +1.65  164 |  +13.30  549 |  Auburn
 327  ZZ Clark                  =  +2.21      159  |   +1.02  598 |   +1.19  357 |  +10.76  709 |  William & Mary
 328  Roko Prkačin              =  +2.21      207  |   +1.52  302 |   +0.68  780 |  +13.67  524 |  Penn St.
 329  Nordin Kapic              =  +2.21      197  |   +1.05  560 |   +1.15  380 |   +3.73 1238 |  Campbell
 330  Tyler Betsey              =  +2.20      227  |   +2.10  118 |   +0.10 1473 |  +14.62  467 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Qayden Samuels            =  +2.19      157  |   +2.08  121 |   +0.11 1464 |  +16.22  385 |  Alabama
 332  Christian Gurdak          =  +2.19      172  |   +1.91  165 |   +0.28 1252 |  +15.90  398 |  Rutgers
 333  Ege Demir                 =  +2.19      131  |   +1.17  491 |   +1.02  480 |  +15.49  417 |  Duquesne
 334  Baba Oladotun             =  +2.19      128  |   +0.79  799 |   +1.40  253 |  +15.03  444 |  Maryland
 335  Nolan Adekunle            =  +2.19      200  |   +1.47  335 |   +0.72  745 |  +22.35  171 |  Virginia
 336  Myles Colvin              =  +2.18      157  |   +1.33  395 |   +0.85  624 |  +17.44  327 |  Cincinnati
 337  William Berg              =  +2.18      203  |   +1.27  436 |   +0.91  570 |  +12.21  617 |  Wichita St.
 338  Jason Schofield           =  +2.17      170  |   +1.50  317 |   +0.67  790 |  +11.04  693 |  Loyola Chicago
 339  George Kimble III         =  +2.17      127  |   +1.05  559 |   +1.11  414 |  +16.48  375 |  Auburn
 340  Flory Bidunga             =  +2.16      192  |   +1.98  147 |   +0.18 1387 |  +12.13  622 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Marcus Spears Jr.         =  +2.16      174  |   +0.87  720 |   +1.29  301 |  +23.95  126 |  Texas
 342  Colin Porter              =  +2.15       97  |   +1.52  304 |   +0.63  838 |  +18.84  274 |  Marquette
 343  Aaron McGee               =  +2.15      189  |   +1.38  377 |   +0.77  693 |  +12.28  612 |  Arkansas St.
 344  Maper Maker               =  +2.15       69  |   +2.18  101 |   -0.03 1657 |  +30.53   35 |  Arkansas
 345  Davante Hackett           =  +2.15      129  |   +1.02  594 |   +1.12  406 |  +17.81  318 |  Tennessee Tech
 346  Chase Thompson            =  +2.14      212  |   +1.38  373 |   +0.76  703 |  +10.25  754 |  Clemson
 347  Isaiah West               =  +2.14      130  |   +0.46 1094 |   +1.69  154 |  +12.04  626 |  Belmont
 348  Josiah Lake II            =  +2.14      269  |   +1.33  398 |   +0.81  662 |  +18.18  298 |  Oregon St.
 349  Abass Bodija              =  +2.14      191  |   +0.01 1619 |   +2.13   60 |  +10.67  714 |  Fordham
 350  Kaden Gumbs               =  +2.13      183  |   +1.32  405 |   +0.82  655 |  +22.85  157 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Robert Miller III         =  +2.13      144  |   +1.30  420 |   +0.83  641 |  +23.13  151 |  Miami (FL)
 352  Tyler Bike                =  +2.13      248  |   -0.18 1832 |   +2.30   35 |   +5.66 1077 |  New Hampshire
 353  Mike McNair, Jr.          =  +2.12      184  |   +1.87  175 |   +0.25 1298 |  +10.52  736 |  Maryland
 354  Sharron Young             =  +2.12      198  |   +0.84  746 |   +1.28  307 |   +2.99 1284 |  Western Ky.
 355  Austin Swartz             =  +2.12      237  |   +0.92  679 |   +1.19  353 |  +11.46  667 |  Creighton
 356  Jake Wilkins              =  +2.11      161  |   +1.49  325 |   +0.62  847 |  +14.09  495 |  California
 357  Mark Morano               =  +2.10      121  |   +0.42 1140 |   +1.68  156 |  +22.82  158 |  Syracuse
 358  Dillan Shaw               =  +2.10      241  |   +1.59  270 |   +0.51  973 |  +14.08  496 |  Arizona St.
 359  Ousmane Ndiaye            =  +2.10      124  |   +1.78  205 |   +0.32 1202 |  +12.89  568 |  Kentucky
 360  Jayden Leverett           =  +2.09       69  |   +1.04  583 |   +1.06  457 |  +35.17   12 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Jonah Hinton              =  +2.09      201  |   +1.32  401 |   +0.76  709 |  +18.90  270 |  Rhode Island
 362  Tristan Reed              =  +2.08      134  |   +1.54  293 |   +0.55  933 |  +13.76  518 |  Mississippi St.
 363  Andrew Phillips           =  +2.08      120  |   +1.64  252 |   +0.45 1040 |  +23.81  133 |  George Washington
 364  Drew Fielder              =  +2.08      164  |   +2.13  107 |   -0.04 1666 |  +15.44  423 |  Alabama
 365  Isaac Garrett             =  +2.08      205  |   +1.78  204 |   +0.30 1225 |  +14.87  454 |  High Point
 366  Jahmere Tripp             =  +2.08      181  |   +1.81  191 |   +0.27 1268 |  +19.26  262 |  Rhode Island
 367  Lefteris Liotopoulos      =  +2.08      129  |   +1.03  588 |   +1.04  464 |  +22.31  172 |  St. John's (NY)
 368  Nick Dorn                 =  +2.08      175  |   +0.82  766 |   +1.26  322 |  +22.11  179 |  Miami (FL)
 369  Kameron Taylor            =  +2.07      223  |   +1.87  176 |   +0.20 1353 |  +20.93  211 |  Florida St.
 370  Amani Hansberry           =  +2.07      208  |   +2.64   45 |   -0.58 2324 |  +16.64  366 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Noah Barnett              =  +2.07      211  |   +2.30   84 |   -0.23 1927 |   +4.77 1144 |  Vermont
 372  Dillon Battie             =  +2.06      179  |   +1.58  276 |   +0.48 1002 |  +10.59  727 |  Wichita St.
 373  Arafan Diane              =  +2.06      112  |   +0.65  921 |   +1.41  250 |  +28.74   52 |  Houston
 374  Jalen Stokes              =  +2.06      201  |   +1.00  612 |   +1.06  458 |   +9.21  821 |  UC Davis
 375  Xzayvier Brown            =  +2.05      182  |   +1.27  437 |   +0.78  687 |  +12.35  605 |  Oklahoma
 376  Reid Cason                =  +2.04      108  |   +0.66  905 |   +1.38  264 |  +21.45  196 |  UTEP
 377  Antwane Daniels           =  +2.04      100  |   -0.14 1785 |   +2.18   54 |  +14.24  488 |  Kennesaw St.
 378  Terry Copeland Jr.        =  +2.03      124  |   +0.42 1152 |   +1.62  176 |  +17.37  329 |  Seton Hall
 379  Enel St. Bernard          =  +2.03      174  |   +0.97  639 |   +1.07  449 |   +0.50 1507 |  Sam Houston
 380  Layne Taylor              =  +2.03      286  |   +1.12  517 |   +0.91  573 |   +6.44 1010 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Patton Pinkins            =  +2.03      175  |   +0.55 1004 |   +1.48  230 |  +21.90  183 |  Ole Miss
 382  Pavle Nikolic             =  +2.02       85  |   +0.27 1322 |   +1.75  135 |  +23.98  125 |  Murray St.
 383  Trey Green                =  +2.02      244  |   +1.89  172 |   +0.14 1434 |   +6.67  989 |  Saint Louis
 384  Jaxon Prunty              =  +2.02      108  |   +1.21  471 |   +0.81  656 |   +8.64  869 |  Western Caro.
 385  Mekhi Wallace             =  +2.02       74  |   +1.05  562 |   +0.97  516 |   +5.27 1103 |  A&M-Corpus Christi
 386  Jacob Lanier              =  +2.02      100  |   +1.10  536 |   +0.92  567 |  +27.60   64 |  Nebraska
 387  Darius Bivins             =  +2.02      212  |   +1.66  247 |   +0.36 1150 |  +14.37  479 |  Saint Mary's (CA)
 388  Blake Harper              =  +2.02      222  |   +1.29  426 |   +0.73  736 |   +7.86  920 |  VCU
 389  Chris Tadjo               =  +2.01      164  |   +0.53 1026 |   +1.48  234 |  +13.91  511 |  Santa Clara
 390  Caden Wilkins             =  +2.01      169  |   +1.80  195 |   +0.21 1351 |   +9.04  837 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  KJ Lewis                  =  +2.01      175  |   +1.46  339 |   +0.55  923 |  +21.46  195 |  Southern California
 392  Mading Kuany              =  +2.01       82  |   +0.82  761 |   +1.18  361 |  +20.83  213 |  Georgia
 393  Denzel Aberdeen           =  +2.00      213  |   +1.99  146 |   +0.01 1591 |  +12.16  619 |  Florida
 394  Rihards Vavers            =  +2.00      248  |   +1.98  148 |   +0.02 1584 |   +6.93  976 |  Memphis
 395  Niccolo Moretti           =  +2.00      137  |   +1.37  379 |   +0.63  834 |  +15.79  406 |  Lamar University
 396  Quel'Ron House            =  +2.00      150  |   +1.52  307 |   +0.48 1010 |  +22.43  169 |  Texas St.
 397  Latrell Allmond           =  +2.00      118  |   +0.71  856 |   +1.28  306 |  +23.08  153 |  Oklahoma St.
 398  BJ Plummer                =  +1.99      163  |   +0.25 1353 |   +1.75  137 |   +0.24 1533 |  North Florida
 399  Shaun Arnold              =  +1.99      131  |   +0.19 1418 |   +1.80  124 |  +15.16  438 |  Tennessee Tech
 400  Christian Bliss           =  +1.98      167  |   +0.45 1101 |   +1.53  207 |  +15.08  441 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Peyton McCollum           =  +1.98      102  |   +1.55  288 |   +0.43 1061 |  +27.90   60 |  Iowa
 402  Christian Hammond         =  +1.98      196  |   +1.69  236 |   +0.30 1239 |  +19.10  266 |  NC State
 403  Joe Sterling              =  +1.98      114  |   +1.48  328 |   +0.50  984 |  +27.11   72 |  Texas
 404  Divine Ugochukwu          =  +1.98      171  |   +0.32 1264 |   +1.65  162 |  +23.94  128 |  LSU
 405  Xaivian Lee               =  +1.97      167  |   -0.32 1990 |   +2.29   37 |  +14.15  492 |  Gonzaga
 406  Sebastian Rancik          =  +1.97      236  |   +2.10  114 |   -0.13 1794 |  +20.76  220 |  Florida St.
 407  Promis N'Landu            =  +1.97      126  |   +0.35 1221 |   +1.61  180 |  +24.43  119 |  George Washington
 408  Nick Janowski             =  +1.97      235  |   +0.59  967 |   +1.37  269 |  +13.81  516 |  Davidson
 409  Dylan Darling             =  +1.96      210  |   +0.07 1543 |   +1.90  106 |  +18.23  293 |  Grand Canyon
 410  Riley Allenspach          =  +1.96       94  |   +1.77  207 |   +0.19 1367 |  +22.38  170 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Parker Gerrits            =  +1.96      166  |   +0.58  982 |   +1.38  260 |  +16.55  372 |  Wyoming
 412  Arden Conyers             =  +1.96      117  |   +0.71  860 |   +1.24  332 |  +15.91  396 |  Charlotte
 413  Jahari Williamson         =  +1.95      180  |   +1.39  367 |   +0.56  911 |   +7.58  937 |  Pepperdine
 414  Mekhi Mason               =  +1.95      265  |   +1.46  336 |   +0.48 1000 |   +9.19  825 |  San Jose St.
 415  Emmanuel Kanga            =  +1.94      166  |   +0.43 1122 |   +1.51  219 |  +20.31  227 |  George Mason
 416  Patrick Wessler           =  +1.94      218  |   +2.04  132 |   -0.10 1747 |  +10.58  729 |  UNCW
 417  Kolby King                =  +1.94      124  |   +1.08  548 |   +0.87  606 |  +15.47  421 |  Auburn
 418  Khaden Bennett            =  +1.94      200  |   +1.25  446 |   +0.69  776 |  +15.34  431 |  Wyoming
 419  Brigham Rogers            =  +1.94      193  |   -0.19 1842 |   +2.12   63 |  +20.79  219 |  Murray St.
 420  PJ Haggerty               =  +1.93      254  |   +0.31 1279 |   +1.62  173 |  +13.52  535 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Brandon Benjamin          =  +1.93      146  |   +0.32 1273 |   +1.62  177 |  +20.31  228 |  Boston College
 422  Zach Philipkoski          =  +1.93      215  |   +1.53  301 |   +0.40 1090 |  +15.74  409 |  St. Bonaventure
 423  Jake Fiegen               =  +1.93      254  |   -0.04 1676 |   +1.96   92 |  +10.87  703 |  Villanova
 424  Christian Jeffrey         =  +1.93      165  |   -0.11 1740 |   +2.03   81 |  +10.51  737 |  Loyola Chicago
 425  Latrell Davis             =  +1.92      237  |   +2.04  136 |   -0.12 1776 |  +10.99  695 |  San Diego St.
 426  Billy Richmond III        =  +1.92      213  |   +1.08  544 |   +0.84  637 |  +12.82  570 |  Arkansas
 427  Marcus Kell               =  +1.92      179  |   +1.35  391 |   +0.57  894 |  +12.15  620 |  Furman
 428  Brett Decker Jr.          =  +1.91      194  |   +1.51  312 |   +0.41 1085 |  +17.26  336 |  Baylor
 429  Mackenzie Mgbako          =  +1.90      225  |   +0.63  938 |   +1.27  313 |  +15.48  419 |  Texas A&M
 430  Beckett Currie            =  +1.90      247  |   +1.15  500 |   +0.75  718 |   +3.03 1278 |  Lafayette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Shane Pendergrass         =  +1.90      120  |   +1.00  615 |   +0.90  580 |  +21.69  188 |  George Mason
 432  Cord Stansberry           =  +1.90       66  |   +1.32  409 |   +0.58  883 |  +34.14   17 |  Missouri
 433  Braeden Shrewsberry       =  +1.90      251  |   +2.60   50 |   -0.71 2464 |  +14.50  474 |  Notre Dame
 434  Shon Abaev                =  +1.89      190  |   +0.96  645 |   +0.93  545 |  +21.97  182 |  Florida St.
 435  Tim Ibukunoluwa           =  +1.89      288  |   +1.76  211 |   +0.13 1446 |   +5.03 1126 |  Siena
 436  Kamrin Oriol              =  +1.89      114  |   +1.45  344 |   +0.44 1050 |  +14.37  478 |  Akron
 437  Yanis Bamba               =  +1.89      142  |   -0.35 2030 |   +2.24   45 |   +4.07 1208 |  Maine
 438  Logan Carey               =  +1.88      126  |   +1.10  537 |   +0.79  679 |  +13.81  515 |  Saint Joseph's
 439  Miro Little               =  +1.88      112  |   +0.76  814 |   +1.12  409 |  +21.09  202 |  UC Santa Barbara
 440  Elisee Assui              =  +1.88      153  |   +0.97  635 |   +0.91  572 |  +21.74  186 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Chadlyn Traylor           =  +1.87      170  |   +1.26  443 |   +0.61  858 |  +15.71  410 |  Wright St.
 442  Preston Squire            =  +1.87      170  |   +0.90  688 |   +0.97  518 |   +8.73  860 |  Bowling Green
 443  Renars Sondors            =  +1.87      107  |   +1.96  154 |   -0.10 1741 |  +18.06  305 |  Wyoming
 444  Samis Calderon            =  +1.86      192  |   +0.71  867 |   +1.16  377 |  +13.34  547 |  Butler
 445  Aziz Olajuwon             =  +1.86      209  |   +1.36  384 |   +0.50  978 |  +11.50  659 |  Stanford
 446  Kristian Payne            =  +1.86       77  |   +0.95  653 |   +0.91  571 |  +15.81  403 |  CSU Bakersfield
 447  Rodney Brown Jr.          =  +1.86      122  |   +0.83  756 |   +1.03  470 |  +12.77  573 |  Seton Hall
 448  Braeden Carrington        =  +1.86      191  |   +0.93  662 |   +0.92  562 |  +14.65  465 |  Wisconsin
 449  Tyler Boston              =  +1.86      235  |   -0.09 1725 |   +1.95   95 |  +11.42  672 |  Seattle U
 450  Joaquim Boumtje Boumtje   =  +1.85      176  |   +0.30 1292 |   +1.55  198 |  +14.26  486 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Matthew Willenborg        =  +1.85      147  |   +1.54  295 |   +0.32 1203 |   +8.64  870 |  Cal St. Fullerton
 452  Donovan Atwell            =  +1.85      204  |   +0.13 1477 |   +1.72  145 |  +15.49  418 |  Texas Tech
 453  Jakub Nečas               =  +1.85      175  |   +1.40  365 |   +0.45 1037 |  +18.41  286 |  South Carolina
 454  Pharaoh Compton           =  +1.84       98  |   +1.79  200 |   +0.05 1536 |  +15.82  402 |  Oregon
 455  Jason Jakstys             =  +1.84       75  |   +1.54  292 |   +0.30 1228 |  +35.53   11 |  Illinois
 456  Brooks Bahr               =  +1.84      123  |   +1.08  550 |   +0.77  702 |  +17.85  316 |  BYU
 457  Trevan Leonhardt          =  +1.84      133  |   +2.10  115 |   -0.26 1956 |  +24.92  110 |  Nebraska
 458  Jan Vide                  =  +1.84       81  |   +0.72  853 |   +1.12  410 |  +26.04   90 |  Virginia
 459  Efrem Johnson             =  +1.84      116  |   +2.06  127 |   -0.22 1909 |  +19.75  241 |  Virginia Tech
 460  Isaiah Elohim             =  +1.83      157  |   +1.63  253 |   +0.20 1357 |  +18.26  291 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Blake Ellwein             =  +1.83       75  |   +0.88  703 |   +0.95  534 |  +17.36  330 |  South Dakota St.
 462  Gabriel Pozzato           =  +1.83      135  |   +1.24  453 |   +0.58  875 |  +17.05  343 |  Xavier
 463  Zvonimir Ivisic           =  +1.83      111  |   +0.30 1294 |   +1.52  210 |  +26.58   79 |  Illinois
 464  Seven Spurlock            =  +1.82       80  |   +1.47  333 |   +0.35 1158 |  +18.08  304 |  Oregon
 465  Carmelo Pacheco           =  +1.82      159  |   +2.48   59 |   -0.67 2409 |   +7.66  932 |  UCF
 466  Drew Cooper               =  +1.82       98  |   +1.07  551 |   +0.74  725 |   +6.54 1005 |  Southeast Mo. St.
 467  Sam Alexis                =  +1.81      136  |   +0.44 1118 |   +1.38  267 |  +20.98  209 |  Indiana
 468  Josh Scovens              =  +1.81      253  |   +0.78  802 |   +1.03  473 |  +12.97  564 |  Davidson
 469  Justin Ray                =  +1.81      198  |   +2.08  122 |   -0.27 1968 |  +13.47  536 |  Wake Forest
 470  Caleb Steger              =  +1.81       62  |   +1.12  514 |   +0.69  773 |  +30.51   36 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Blue Cain                 =  +1.81      246  |   +1.41  359 |   +0.40 1095 |  +10.57  730 |  Georgia
 472  KJ Younger                =  +1.80      127  |   +0.46 1093 |   +1.34  277 |  +22.75  159 |  Texas St.
 473  Dominick Stewart          =  +1.79      235  |   +1.41  357 |   +0.37 1132 |   +7.32  950 |  Richmond
 474  K.J. Windham              =  +1.78      199  |   +1.36  383 |   +0.42 1077 |  +11.00  694 |  James Madison
 475  Augustinas Kiudulas       =  +1.78      126  |   -0.35 2029 |   +2.13   61 |  +13.61  528 |  Western Mich.
 476  Ilija Milijasevic         =  +1.78      183  |   +0.81  772 |   +0.96  521 |  +12.75  574 |  Wright St.
 477  Tylik Weeks               =  +1.78      252  |   +0.99  617 |   +0.78  684 |   +6.38 1017 |  Memphis
 478  Connor Igoe               =  +1.78      205  |   -0.03 1659 |   +1.80  123 |  +13.45  537 |  Columbia
 479  Aiden Sherrell            =  +1.78      204  |   +1.32  402 |   +0.45 1036 |  +21.77  184 |  Indiana
 480  Zayden High               =  +1.77      208  |   +0.82  763 |   +0.95  531 |  +13.60  529 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Ryan Jackson, Jr.         =  +1.77       81  |   +0.87  717 |   +0.90  582 |  +21.33  200 |  UTEP
 482  Gicarri Harris            =  +1.77      178  |   +1.36  387 |   +0.42 1078 |  +12.12  624 |  Purdue
 483  Elijah Jones              =  +1.77      164  |   +0.59  975 |   +1.19  359 |  +19.57  251 |  George Mason
 484  Fedor Zugic               =  +1.76      212  |   +0.62  946 |   +1.14  388 |  +10.62  722 |  Santa Clara
 485  Cooper Bowser             =  +1.76      178  |   -0.11 1749 |   +1.87  111 |  +14.84  457 |  Arkansas
 486  Brayden Fagbemi           =  +1.76       96  |   +0.31 1276 |   +1.44  244 |  +16.60  368 |  UC Davis
 487  Leonardo Marangon         =  +1.75      123  |   +0.78  801 |   +0.97  517 |  +12.77  572 |  Providence
 488  Xavier Edmonds            =  +1.75      209  |   +0.75  822 |   +1.00  491 |  +13.54  531 |  TCU
 489  David Douglas Jr.         =  +1.74      224  |   +2.31   81 |   -0.57 2319 |   +4.34 1181 |  NIU
 490  Khoi Thurmon              =  +1.74      113  |   +0.36 1210 |   +1.38  266 |  +11.98  632 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Tyler Johnson             =  +1.73      169  |   +0.80  788 |   +0.93  548 |  +16.85  358 |  Virginia Tech
 492  Darren Buchanan Jr.       =  +1.73      173  |   +1.44  348 |   +0.29 1247 |  +14.55  469 |  Rutgers
 493  Jonathan Barton           =  +1.73      165  |   -0.67 2369 |   +2.40   29 |  +10.53  734 |  Towson
 494  Benjamin Schuch           =  +1.73       70  |   +1.42  356 |   +0.30 1223 |  +28.04   58 |  New Mexico
 495  Matas Deniusas            =  +1.72      163  |   +1.17  492 |   +0.56  919 |  +19.20  264 |  Rhode Island
 496  Dylan Grant               =  +1.72      132  |   -0.14 1783 |   +1.86  114 |  +13.29  552 |  Charlotte
 497  Rylan Parsley             =  +1.72       78  |   +0.54 1014 |   +1.18  360 |  +15.21  437 |  Fresno St.
 498  Luigi Suigo               =  +1.72      177  |   +0.40 1161 |   +1.32  286 |  +10.61  726 |  Villanova
 499  Drayton Jones             =  +1.72      180  |   +1.20  474 |   +0.52  963 |  +16.06  391 |  Butler
 500  Jahari Long               =  +1.72      208  |   +0.05 1565 |   +1.67  160 |  +10.02  766 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Cole Franklin             =  +1.71      162  |   +0.82  769 |   +0.90  581 |   +7.23  955 |  North Texas
 502  Jordy Barnes              =  +1.71      197  |   +0.97  631 |   +0.74  728 |   +5.97 1053 |  Utah Valley
 503  Cavin Holden              =  +1.71      170  |   +1.31  412 |   +0.39 1104 |   +2.49 1330 |  Montana St.
 504  Khadim Mboup              =  +1.70      141  |   +0.40 1169 |   +1.31  292 |  +16.31  382 |  BYU
 505  Kayden Mingo              =  +1.70      221  |   +0.76  811 |   +0.93  547 |  +11.99  629 |  Baylor
 506  Nehemiah Pollard          =  +1.70       65  |   +0.91  684 |   +0.79  678 |  +10.90  701 |  Portland St.
 507  DeWayne Brown II          =  +1.70      209  |   -0.25 1913 |   +1.95   96 |  +12.18  618 |  Tennessee
 508  Martin Kheil              =  +1.69      115  |   +0.08 1533 |   +1.62  179 |   +9.67  787 |  Iona
 509  Tyshawn Archie            =  +1.69       90  |   +0.93  672 |   +0.76  704 |  +27.53   66 |  Texas A&M
 510  Trent Mosquera            =  +1.69      190  |   +1.14  503 |   +0.55  922 |  +10.77  706 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Rikus Schulte             =  +1.69      115  |   +0.83  749 |   +0.85  621 |  +14.71  463 |  Fordham
 512  Jaland Lowe               =  +1.68      282  |   +1.38  374 |   +0.30 1224 |  +10.61  725 |  Georgetown
 513  Shane Kirker              =  +1.68      135  |   +1.50  315 |   +0.18 1389 |   +0.43 1515 |  Mercyhurst
 514  Kevin Patton Jr.          =  +1.68      140  |   +1.37  381 |   +0.32 1208 |   -0.40 1584 |  Bethune-Cookman
 515  Dallas Washington         =  +1.68       63  |   +0.52 1040 |   +1.16  373 |  +11.50  660 |  UC Riverside
 516  Brayden O'Connor          =  +1.68      238  |   -0.37 2049 |   +2.05   76 |  +16.58  369 |  George Mason
 517  Elyjah Freeman            =  +1.68      188  |   +1.43  353 |   +0.25 1296 |  +22.50  168 |  Texas
 518  Darrion Williams          =  +1.68      200  |   +0.94  659 |   +0.74  731 |  +15.27  434 |  Texas Tech
 519  C.J. Cox                  =  +1.67      223  |   +1.97  151 |   -0.29 2002 |  +10.37  749 |  Purdue
 520  Fred Payne                =  +1.67      186  |   +2.65   42 |   -0.98 2711 |  +10.40  747 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Trent Egbiremolen         =  +1.67      293  |   +1.76  210 |   -0.09 1735 |   +4.21 1194 |  Siena
 522  Chris Loofe               =  +1.67      168  |   +0.95  651 |   +0.72  743 |  +11.07  692 |  Tulsa
 523  Franck Kepnang            =  +1.67       76  |   -0.12 1764 |   +1.79  125 |  +15.36  427 |  Kentucky
 524  Corey Stephenson          =  +1.67      174  |   -0.25 1911 |   +1.92  104 |  +18.84  273 |  Ole Miss
 525  Michael Mora              =  +1.67      158  |   +1.14  505 |   +0.53  951 |  +15.43  424 |  Wyoming
 526  Anthony Ponga             =  +1.67      151  |   +1.73  224 |   -0.06 1691 |   +6.63  995 |  Cal St. Fullerton
 527  Braden East               =  +1.67       99  |   +1.29  423 |   +0.37 1133 |  +25.17  102 |  Houston
 528  Legend Smiley             =  +1.66      245  |   +2.19  100 |   -0.53 2280 |  +17.88  314 |  Oregon St.
 529  Miles Byrd                =  +1.65      243  |   +0.18 1434 |   +1.48  236 |   +8.73  861 |  Providence
 530  Eric Mahaffey             =  +1.65      145  |   +1.08  546 |   +0.58  888 |  +14.80  458 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Kaspar Sepp               =  +1.65      141  |   +1.19  481 |   +0.46 1028 |   +8.29  891 |  Cornell
 532  Jaylen Lawal              =  +1.65      200  |   +0.66  906 |   +0.99  502 |   +9.58  797 |  Tulsa
 533  Kahmare Holmes            =  +1.65      110  |   +0.84  741 |   +0.81  663 |  +21.55  194 |  DePaul
 534  Chris Howell              =  +1.64      156  |   +1.26  444 |   +0.38 1123 |  +13.66  526 |  New Mexico
 535  Chris Johnson             =  +1.64      208  |   +1.41  361 |   +0.23 1316 |  +18.19  297 |  Oregon St.
 536  Gustav Winther            =  +1.64      116  |   +1.60  265 |   +0.04 1564 |   +4.36 1178 |  Evansville
 537  Malique Ewin              =  +1.64      145  |   +1.58  273 |   +0.05 1538 |  +11.62  653 |  Oregon
 538  Fawaz "Tacko" Ifaola      =  +1.64      114  |   +1.85  180 |   -0.22 1896 |  +12.59  588 |  Fla. Atlantic
 539  Ben Defty                 =  +1.63      112  |   +0.66  912 |   +0.97  515 |  +20.82  215 |  Arizona St.
 540  Gerard O'Keefe            =  +1.63      205  |   +1.12  518 |   +0.51  972 |  +13.26  554 |  Columbia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Devin Royal               =  +1.63      244  |   +0.71  869 |   +0.92  564 |  +10.31  751 |  Villanova
 542  Jeremiah Jackson          =  +1.62      238  |   +1.39  366 |   +0.23 1322 |   +5.05 1125 |  Southern Ill.
 543  Jalen Reece               =  +1.62      119  |   +0.67  896 |   +0.95  538 |  +18.88  271 |  Texas A&M
 544  Tom Koppens               =  +1.62      178  |   +1.49  324 |   +0.13 1449 |   +7.09  966 |  CSU Bakersfield
 545  Braden Hausen             =  +1.61      215  |   +0.34 1250 |   +1.27  311 |  +12.01  627 |  High Point
 546  Elijah Crawford           =  +1.61      227  |   +0.71  858 |   +0.89  589 |  +10.18  757 |  Villanova
 547  Gabe Oldham               =  +1.61      153  |   +0.21 1396 |   +1.40  256 |   +4.74 1149 |  Drake
 548  London Jemison            =  +1.60      145  |   +1.73  221 |   -0.13 1792 |  +16.82  359 |  Alabama
 549  Alex Samodurov            =  +1.59       82  |   +0.35 1226 |   +1.24  333 |  +21.40  198 |  North Carolina
 550  Jalen Jackson             =  +1.59      256  |   +1.40  364 |   +0.19 1379 |  +12.92  567 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Jahnathan Lamothe         =  +1.58      162  |   +0.07 1547 |   +1.52  214 |  +10.11  761 |  UNCW
 552  Jalen Cox                 =  +1.58       93  |   +0.09 1525 |   +1.49  227 |  +27.00   76 |  Southern California
 553  CJ Beaumont               =  +1.58       76  |   +0.45 1109 |   +1.13  399 |  +16.31  380 |  Kennesaw St.
 554  Yonatan Levy              =  +1.58      163  |   +0.81  775 |   +0.77  701 |   +8.51  876 |  Chattanooga
 555  Hayden Tibbits            =  +1.58      306  |   +1.36  385 |   +0.22 1339 |   +4.76 1146 |  St. Thomas (MN)
 556  Justin Pippen             =  +1.58      217  |   +1.94  159 |   -0.37 2092 |  +11.54  658 |  Ohio St.
 557  Zaide Lowery              =  +1.58      109  |   -0.51 2210 |   +2.09   70 |  +11.44  670 |  Dayton
 558  Dylan Williamson          =  +1.57      201  |   +0.40 1160 |   +1.17  369 |  +17.10  340 |  Rhode Island
 559  Eli Herbert               =  +1.57      227  |   +1.55  287 |   +0.02 1582 |   +4.55 1165 |  Liberty
 560  Dominick Nelson           =  +1.57      196  |   +1.25  447 |   +0.32 1205 |   +5.22 1110 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Darrel Yepdo              =  +1.57      162  |   +1.34  392 |   +0.22 1329 |   +4.12 1201 |  Vermont
 562  Zach Bleshoy              =  +1.56      188  |   +1.63  254 |   -0.07 1716 |   +8.31  888 |  Chattanooga
 563  Bryce Slay                =  +1.56      259  |   +0.71  857 |   +0.84  629 |   +8.97  845 |  Marshall
 564  Malick Kordel             =  +1.56      112  |   +0.36 1218 |   +1.20  350 |  +19.63  247 |  Minnesota
 565  Jevon Porter              =  +1.55      229  |   +1.99  145 |   -0.44 2169 |   +8.50  878 |  LMU (CA)
 566  Zacch Wiggins             =  +1.55      219  |   +0.97  630 |   +0.57  890 |   +7.35  946 |  Old Dominion
 567  Adrian Wooley             =  +1.55      205  |   +1.89  170 |   -0.34 2064 |  +10.37  748 |  Louisville
 568  Jacob Bascom              =  +1.55       80  |   +0.05 1561 |   +1.49  224 |  +10.50  738 |  Central Mich.
 569  A'lahn Sumler             =  +1.55      250  |   +1.15  499 |   +0.39 1102 |  +14.35  481 |  Pittsburgh
 570  Roman Domon               =  +1.54      243  |   +0.85  736 |   +0.70  766 |  +16.57  370 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Gavin Sykes               =  +1.54      195  |   +0.45 1106 |   +1.09  429 |  +11.71  648 |  TCU
 572  Dominik Robinson          =  +1.54      100  |   +1.26  442 |   +0.28 1264 |  +10.07  764 |  Washington St.
 573  Alex Wilkins              =  +1.54      185  |   +1.29  424 |   +0.25 1300 |   +7.08  968 |  Kentucky
 574  Bradley Floyd             =  +1.54       86  |   -0.55 2246 |   +2.09   69 |   +6.59  999 |  Austin Peay
 575  Uriyah Rojas              =  +1.54      157  |   +1.45  347 |   +0.09 1480 |  +14.49  475 |  Wyoming
 576  Izan Almansa              =  +1.53      155  |   +0.61  954 |   +0.92  566 |   +9.85  777 |  Gonzaga
 577  Bubu Benjamin             =  +1.53      166  |   +0.88  711 |   +0.65  801 |   +8.93  848 |  Old Dominion
 578  Darnell Lloyd IV          =  +1.52      105  |   -0.46 2160 |   +1.99   90 |  +10.89  702 |  Boston U.
 579  Benjamin Ahmed            =  +1.52       89  |   +0.91  682 |   +0.61  857 |  +23.51  141 |  Oklahoma St.
 580  Chris Davis Jr            =  +1.52      258  |   +1.49  326 |   +0.04 1565 |   +9.56  798 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Kyler Theophile           =  +1.52      156  |   +1.05  564 |   +0.47 1014 |   +6.95  974 |  Kennesaw St.
 582  Bol Agu                   =  +1.52      122  |   +0.26 1331 |   +1.26  321 |   -0.02 1555 |  FDU
 583  Michael Marcus Jr.        =  +1.52       67  |   +0.60  959 |   +0.91  569 |  +26.30   84 |  George Mason
 584  Tanner Toolson            =  +1.52      222  |   +2.20   99 |   -0.68 2429 |  +13.53  534 |  TCU
 585  Ben Kopetzki              =  +1.51      252  |   +0.62  950 |   +0.89  591 |   +3.73 1239 |  App State
 586  Adam Olsen                =  +1.51      172  |   +0.62  949 |   +0.89  592 |  +10.71  712 |  Auburn
 587  CJ O'Hara                 =  +1.51      206  |   +0.55 1000 |   +0.96  529 |  +11.30  679 |  Wright St.
 588  Tayshawn Comer            =  +1.50      190  |   -0.36 2037 |   +1.86  112 |  +10.98  697 |  Washington
 589  Jasen Green               =  +1.50      139  |   +1.28  431 |   +0.22 1333 |  +11.07  691 |  Creighton
 590  Ismaila Diagne            =  +1.50      165  |   +1.14  506 |   +0.36 1142 |   +8.53  874 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Justin Neely              =  +1.50      134  |   +1.68  237 |   -0.18 1859 |   +7.91  915 |  Colorado
 592  Dusty Stromer             =  +1.50      222  |   +1.01  605 |   +0.49  990 |  +11.24  683 |  San Diego
 593  Curtis Givens III         =  +1.50       93  |   +0.35 1235 |   +1.15  381 |  +17.35  331 |  Ohio St.
 594  D.J. Wagner               =  +1.50      219  |   +1.12  511 |   +0.37 1130 |   +6.35 1021 |  Maryland
 595  Jaxon Johnson             =  +1.50       94  |   +0.39 1175 |   +1.10  417 |  +11.55  655 |  Utah
 596  Corneilous Williams       =  +1.50      119  |   +2.60   52 |   -1.10 2796 |   +9.47  803 |  Memphis
 597  Felix Kossaras            =  +1.49      141  |   -0.10 1729 |   +1.59  187 |  +21.68  189 |  George Washington
 598  Tunde Vahlberg Fasasi     =  +1.49      182  |   +0.93  669 |   +0.56  910 |  +13.29  550 |  New Mexico
 599  Tyler Perkins             =  +1.49      253  |   -0.39 2074 |   +1.88  107 |   +8.70  864 |  Villanova
 600  Arminas Vilkas            =  +1.49      138  |   +1.55  290 |   -0.06 1684 |   +8.96  846 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Ronnie Harrison           =  +1.49      126  |   +0.85  733 |   +0.64  827 |   +8.46  881 |  Washington St.
 602  CJ Shaw                   =  +1.49      130  |   +0.54 1010 |   +0.95  537 |  +18.32  289 |  UC Santa Barbara
 603  Brady Dunlap              =  +1.49      138  |   +0.31 1286 |   +1.18  362 |  +13.34  545 |  Georgia
 604  AJ Bates                  =  +1.49      102  |   +0.11 1502 |   +1.38  261 |  +23.20  149 |  Utah St.
 605  Ryan Zan                  =  +1.48      233  |   -0.51 2208 |   +1.99   86 |   +4.94 1132 |  New Hampshire
 606  Teodor Simic              =  +1.48      117  |   +0.39 1177 |   +1.09  430 |  +11.86  642 |  UT Arlington
 607  Gallagher Placide         =  +1.48      163  |   +0.26 1337 |   +1.23  338 |  +14.92  450 |  Wake Forest
 608  Salim London              =  +1.47      215  |   +0.73  842 |   +0.74  729 |   +6.34 1022 |  UAB
 609  Jaylen Harrell            =  +1.47      180  |   +2.05  130 |   -0.58 2326 |   +4.58 1162 |  Washington St.
 610  Marley Zeller             =  +1.47       87  |   +0.54 1011 |   +0.93  550 |   +9.84  778 |  Cal St. Fullerton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Parker Robinson           =  +1.47       89  |   +0.59  974 |   +0.88  600 |  +25.62   92 |  Oklahoma St.
 612  Ilia Ermakov              =  +1.47      212  |   +1.28  434 |   +0.19 1376 |  +13.94  508 |  St. Bonaventure
 613  DANIEL.JAMES              =  +1.47       83  |   +0.39 1180 |   +1.08  442 |  +10.09  763 |  Central Conn. St.
 614  Amarion Dickerson         =  +1.46      142  |   +1.64  250 |   -0.18 1858 |  +16.86  355 |  Grand Canyon
 615  Kamai Samuels             =  +1.46      172  |   +1.37  380 |   +0.10 1476 |  +11.13  688 |  Tennessee Tech
 616  Andrea Holden             =  +1.46      181  |   +0.34 1236 |   +1.12  411 |  +12.26  614 |  Wright St.
 617  Luke Skaljac              =  +1.46      118  |   +0.90  691 |   +0.57  904 |  +11.55  657 |  Miami (OH)
 618  Elijah Fisher             =  +1.46      227  |   +0.99  620 |   +0.47 1020 |   +7.77  924 |  Seton Hall
 619  King Grace                =  +1.46      131  |   +1.57  279 |   -0.12 1770 |  +11.37  674 |  Mississippi St.
 620  Paulius Murauskas         =  +1.45      249  |   +1.49  322 |   -0.04 1663 |  +12.67  578 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Mason Ritter              =  +1.45      184  |   +1.02  596 |   +0.43 1063 |  +13.91  510 |  Columbia
 622  CJ Worsham                =  +1.45      105  |   +1.12  512 |   +0.33 1188 |   -0.25 1571 |  A&M-Corpus Christi
 623  Talis Soulhac             =  +1.45      159  |   +0.46 1096 |   +1.00  494 |  +18.91  269 |  Murray St.
 624  Edward Onyia              =  +1.45      138  |   +0.35 1227 |   +1.10  420 |   +4.63 1157 |  Marist
 625  Willie Piggott Jr         =  +1.45       68  |   +0.35 1228 |   +1.10  419 |   +8.26  894 |  Troy
 626  Jaquay Randolph           =  +1.45      245  |   +1.11  528 |   +0.34 1176 |   -3.28 1853 |  Portland St.
 627  Ernas Valauskas           =  +1.45      100  |   +0.61  956 |   +0.84  633 |  +11.62  652 |  Dartmouth
 628  Nolan Minessale           =  +1.45      134  |   -0.07 1707 |   +1.52  213 |  +14.36  480 |  Marquette
 629  Gus Yalden                =  +1.44       78  |   +0.36 1212 |   +1.08  439 |  +12.38  601 |  Vermont
 630  Lino Mark                 =  +1.44      193  |   +1.82  186 |   -0.38 2103 |  +12.42  599 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Owen Freeman              =  +1.44       96  |   +1.49  323 |   -0.05 1678 |  +14.51  470 |  Auburn
 632  Isak Homelius             =  +1.44      133  |   +1.74  219 |   -0.30 2016 |   -4.25 1928 |  Eastern Wash.
 633  Dominic Eason             =  +1.44      104  |   +0.91  683 |   +0.53  953 |  +15.74  408 |  Lamar University
 634  Ahmad Nowell              =  +1.43      153  |   +1.20  475 |   +0.23 1323 |   +9.03  840 |  VCU
 635  Ian Jackson               =  +1.43      219  |   +1.18  486 |   +0.25 1299 |  +16.03  393 |  St. John's (NY)
 636  Jamari Phillips           =  +1.43      142  |   +0.24 1359 |   +1.19  355 |   +6.44 1011 |  Washington St.
 637  Tavari Johnson            =  +1.43      162  |   +1.03  584 |   +0.39 1103 |   +8.59  872 |  Col. of Charleston
 638  Andrew Alekseyenko        =  +1.43      217  |   +0.14 1463 |   +1.28  305 |   +2.41 1338 |  Colgate
 639  Jerrell Colbert           =  +1.42       69  |   +0.68  889 |   +0.74  724 |  +11.70  649 |  McNeese
 640  Kolton Mitchell           =  +1.42      155  |   +1.33  399 |   +0.09 1482 |   +8.68  865 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Jalen Haralson            =  +1.42      117  |   +0.58  977 |   +0.84  635 |  +14.05  501 |  Tennessee
 642  Jamier Jones              =  +1.42      158  |   +0.53 1031 |   +0.89  587 |  +23.57  139 |  Missouri
 643  Sergej Macura             =  +1.42       73  |   +0.83  750 |   +0.59  873 |  +31.94   23 |  UCLA
 644  Grayson Grove             =  +1.42      163  |   +1.58  274 |   -0.16 1830 |  +17.01  346 |  Minnesota
 645  Jake Holmes               =  +1.42      128  |   +0.84  737 |   +0.57  892 |   +3.72 1240 |  UC San Diego
 646  Josh Ward                 =  +1.41      167  |   +0.83  751 |   +0.58  889 |   +3.15 1266 |  Cal St. Fullerton
 647  Ben Waller                =  +1.41       98  |   +1.23  458 |   +0.18 1396 |   +6.27 1028 |  UC Riverside
 648  Dorian Grosber            =  +1.41      291  |   +1.24  457 |   +0.17 1402 |   -2.74 1815 |  Northeastern
 649  Magoon Gwath              =  +1.41      113  |   +0.37 1204 |   +1.04  467 |  +18.11  302 |  DePaul
 650  Sam Brown                 =  +1.41      230  |   +0.51 1043 |   +0.89  588 |  +12.35  606 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Brewer Carruth            =  +1.41       91  |   -0.30 1960 |   +1.70  150 |   +6.59  998 |  Southern Miss.
 652  De'Ante Green             =  +1.40      185  |   +0.57  985 |   +0.83  638 |  +11.17  685 |  Tennessee Tech
 653  Nikas Stuknys             =  +1.40      101  |   +1.04  573 |   +0.36 1147 |  +10.35  750 |  UT Martin
 654  CJ Brown                  =  +1.40      206  |   +0.85  732 |   +0.55  930 |  +12.55  591 |  High Point
 655  Luke Ertel                =  +1.40      127  |   +0.84  747 |   +0.56  906 |  +13.04  562 |  Purdue
 656  Ted Neal                  =  +1.40      131  |   +0.33 1257 |   +1.07  450 |   +7.65  933 |  App State
 657  Joshua Dalton             =  +1.40      215  |   +0.85  731 |   +0.54  935 |   -1.23 1676 |  Elon
 658  Cam Hutson                =  +1.39      121  |   +0.99  622 |   +0.41 1086 |  +10.40  746 |  Saint Louis
 659  Aidan Cammann             =  +1.39      132  |   +1.10  534 |   +0.29 1246 |  +15.33  432 |  Stanford
 660  Langston Redfield         =  +1.39       82  |   +0.30 1301 |   +1.09  428 |   +8.27  893 |  UC Irvine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Chandler Jackson          =  +1.39      168  |   +0.88  709 |   +0.51  969 |   -6.13 2082 |  Milwaukee
 662  Timothy Bollin            =  +1.39      177  |   -0.12 1765 |   +1.50  221 |   +4.73 1153 |  Brown
 663  Quan Lax                  =  +1.38       80  |   +0.98  629 |   +0.41 1088 |   +3.72 1241 |  North Ala.
 664  Cooper Campbell           =  +1.38      249  |   +1.43  352 |   -0.05 1681 |   +3.98 1216 |  Liberty
 665  Vaughn Weems              =  +1.38      202  |   +0.56  993 |   +0.82  652 |  +10.04  765 |  Nevada
 666  Aiden Argabright          =  +1.38      236  |   +0.58  976 |   +0.80  673 |   +6.67  990 |  Richmond
 667  Victor Payne              =  +1.38      118  |   +0.74  840 |   +0.64  828 |   +4.29 1185 |  Central Conn. St.
 668  Naithan George            =  +1.38      247  |   +0.39 1184 |   +0.99  501 |  +14.45  476 |  Pittsburgh
 669  Kanon Catchings           =  +1.37      224  |   +0.44 1117 |   +0.94  544 |   +8.82  853 |  Georgia
 670  Jaden Brown               =  +1.37      100  |   -0.11 1745 |   +1.48  232 |  +11.47  664 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Eric Chatfield Jr         =  +1.37       95  |   +1.19  485 |   +0.19 1377 |   +4.36 1179 |  Bryant
 672  Ruben Dominguez           =  +1.37      129  |   -1.05 2729 |   +2.43   28 |  +17.61  320 |  Xavier
 673  Jacob Bannarbie           =  +1.37      169  |   +0.53 1023 |   +0.84  634 |   +8.99  844 |  Providence
 674  Mason Williams            =  +1.37      142  |   +1.48  332 |   -0.10 1755 |   +9.23  819 |  Kentucky
 675  Lenny Anigbata            =  +1.37      203  |   +1.03  585 |   +0.34 1182 |   +6.41 1014 |  Chattanooga
 676  Akai Fleming              =  +1.37       79  |   +1.39  370 |   -0.02 1636 |  +19.58  249 |  Cincinnati
 677  Jachai Cantave            =  +1.37       64  |   -0.16 1814 |   +1.53  204 |  +14.51  471 |  New Mexico St.
 678  Mike James                =  +1.37      234  |   -0.20 1859 |   +1.57  192 |  +10.63  721 |  South Fla.
 679  Trevon Payton             =  +1.37      194  |   -0.36 2041 |   +1.73  141 |   +2.96 1289 |  Bradley
 680  Makaih Williams           =  +1.36      169  |   +0.89  699 |   +0.48 1009 |  +16.31  381 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Miles Heide               =  +1.36      120  |   +0.14 1466 |   +1.22  341 |  +17.46  325 |  Virginia Tech
 682  Evan Ashe                 =  +1.36       91  |   +1.02  597 |   +0.34 1177 |   +6.35 1020 |  Binghamton
 683  Jake Ensminger            =  +1.36      272  |   +0.19 1419 |   +1.17  367 |   +7.92  914 |  Santa Clara
 684  Quante Berry              =  +1.36      118  |   +0.87  715 |   +0.48 1001 |  +14.00  503 |  Lamar University
 685  Isaiah Watts              =  +1.36      187  |   +0.64  934 |   +0.72  744 |   +4.58 1163 |  UTSA
 686  Rob Lee Jr.               =  +1.36      110  |   +0.81  780 |   +0.55  925 |  +12.00  628 |  Western Mich.
 687  Max Vanlaningham          =  +1.35       97  |   +0.14 1465 |   +1.21  346 |   +2.49 1328 |  Long Beach St.
 688  Gavin Gores               =  +1.35      140  |   +0.20 1404 |   +1.15  384 |  +14.77  460 |  Wyoming
 689  Brandon Fussell           =  +1.35       68  |   +0.54 1015 |   +0.81  664 |  +12.83  569 |  Samford
 690  Akir Souare               =  +1.34      106  |   +0.28 1316 |   +1.06  451 |  +19.31  259 |  Pittsburgh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Braden Frager             =  +1.34      196  |   +0.99  623 |   +0.36 1149 |  +19.14  265 |  Nebraska
 692  Lovro Urbiha              =  +1.34      173  |   +0.97  632 |   +0.36 1139 |  +16.35  378 |  George Washington
 693  Will Heimbrodt            =  +1.34      246  |   +0.34 1242 |   +1.00  496 |   +9.92  772 |  Seattle U
 694  Tomislav Buljan           =  +1.33      169  |   +1.12  520 |   +0.21 1342 |   +9.27  816 |  Maryland
 695  DeMarcus Surratt          =  +1.33      160  |   +0.79  794 |   +0.54  936 |   -3.54 1877 |  Bellarmine
 696  RaSheed Jones             =  +1.33      114  |   +0.54 1007 |   +0.79  677 |  +16.32  379 |  Rutgers
 697  Lase Olalere              =  +1.33      189  |   +0.21 1402 |   +1.12  407 |   +2.32 1344 |  Charleston So.
 698  Ryan Moesch               =  +1.33      195  |   +0.57  989 |   +0.76  711 |   +9.90  773 |  Syracuse
 699  Amare Bynum               =  +1.33      254  |   +1.25  452 |   +0.08 1499 |  +10.21  756 |  Ohio St.
 700  LA Pratt                  =  +1.32      242  |   +0.93  664 |   +0.39 1109 |   +6.26 1029 |  Northwestern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Alex Steen                =  +1.32      133  |   +1.41  362 |   -0.09 1729 |  +21.02  207 |  Florida St.
 702  Luke Jack                 =  +1.32       95  |   -0.03 1672 |   +1.35  274 |   -1.22 1675 |  Lipscomb
 703  Ari Fulton                =  +1.32      218  |   +0.67  897 |   +0.64  815 |  +13.53  533 |  St. Bonaventure
 704  Caleb Williams            =  +1.32      127  |   +1.04  576 |   +0.28 1265 |  +11.16  686 |  Auburn
 705  TreVaun Clark             =  +1.32       93  |   +0.33 1254 |   +0.98  508 |  +11.23  684 |  UT Arlington
 706  Pearson Carmichael        =  +1.31      190  |   +0.32 1267 |   +0.99  503 |  +12.28  611 |  Boise St.
 707  Kyran Tilley              =  +1.31      196  |   +0.24 1361 |   +1.07  447 |   +8.78  857 |  Louisiana Tech
 708  Gavin Placide             =  +1.31      241  |   +0.40 1167 |   +0.91  574 |  +10.65  719 |  Wake Forest
 709  Joel Foxwell              =  +1.30      237  |   +1.18  487 |   +0.12 1455 |  +12.42  597 |  Arizona St.
 710  Anton Bonke               =  +1.30       80  |   +0.77  809 |   +0.54  940 |  +20.24  231 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Elzie Harrington          =  +1.30      233  |   +0.95  649 |   +0.35 1162 |   +9.65  793 |  San Diego St.
 712  James Scott               =  +1.30      216  |   +1.48  331 |   -0.17 1849 |   +9.83  780 |  Georgia
 713  M.J. Wardlow              =  +1.30       67  |   +0.84  739 |   +0.46 1029 |  +16.96  349 |  Lamar University
 714  Elijah Price              =  +1.30      210  |   +0.68  888 |   +0.62  846 |   +9.45  804 |  Nevada
 715  Jakub Szumert             =  +1.30      164  |   +0.37 1196 |   +0.92  560 |  +16.89  354 |  SMU
 716  Jalen Haynes              =  +1.30      231  |   +1.03  592 |   +0.27 1273 |   +4.43 1171 |  Southern Ill.
 717  Troy Plumtree             =  +1.30       66  |   +1.61  260 |   -0.32 2040 |   +6.50 1008 |  Cal Poly
 718  Jayden Jones              =  +1.29      122  |   +0.43 1130 |   +0.86  608 |   -6.54 2113 |  Tennessee St.
 719  Josh Irving               =  +1.29      117  |   +0.04 1580 |   +1.26  323 |  +16.76  361 |  Texas A&M
 720  Jaden Henley              =  +1.29      192  |   -0.03 1662 |   +1.32  284 |  +16.57  371 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Jazz Gardner              =  +1.29      124  |   -0.11 1746 |   +1.40  255 |  +15.13  440 |  Saint Mary's (CA)
 722  Sebastian Wilkins         =  +1.29      124  |   +0.37 1206 |   +0.92  563 |  +14.50  473 |  Duke
 723  Wesley Yates III          =  +1.29       67  |   +0.82  768 |   +0.47 1018 |  +23.17  150 |  Washington
 724  Elliot Cadeau             =  +1.29      248  |   +0.54 1012 |   +0.75  719 |   +5.50 1087 |  Michigan
 725  Justin Román              =  +1.29      140  |   +0.52 1037 |   +0.76  706 |   +9.39  809 |  FIU
 726  William Whorton           =  +1.29       77  |   +0.94  657 |   +0.34 1175 |  +11.99  630 |  Memphis
 727  Kamari Jones              =  +1.29       98  |   +0.19 1410 |   +1.09  431 |   +2.02 1373 |  LIU
 728  Jamari McDowell           =  +1.28      165  |   +1.57  281 |   -0.28 1987 |  +12.10  625 |  Wake Forest
 729  Acen Jimenez              =  +1.28       97  |   +0.76  817 |   +0.52  959 |  +11.13  689 |  Dartmouth
 730  Tajh Ariza                =  +1.28      102  |   +0.48 1071 |   +0.80  671 |  +11.90  639 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Mervedi Miteo             =  +1.28       75  |   +0.93  668 |   +0.35 1164 |  +20.61  224 |  Rutgers
 732  Davion Thompson           =  +1.28      178  |   +1.26  445 |   +0.02 1579 |  +12.53  593 |  Arkansas
 733  Nils Cooper               =  +1.28      149  |   -0.06 1692 |   +1.34  278 |   +2.95 1290 |  UC Irvine
 734  Ernest Shelton            =  +1.27      193  |   +1.21  469 |   +0.06 1524 |  +14.88  453 |  Boston College
 735  Davion Hill               =  +1.27      155  |   +1.22  468 |   +0.06 1534 |  +12.66  580 |  San Diego
 736  Jean Aranguren            =  +1.27      166  |   +0.75  832 |   +0.52  958 |  +16.70  363 |  George Washington
 737  Sam Orme                  =  +1.27      107  |   +0.28 1318 |   +0.99  500 |  +21.33  201 |  Nebraska
 738  Joah Chappelle            =  +1.27      139  |   +0.76  812 |   +0.50  975 |   +4.62 1159 |  Tulane
 739  Aleks Alston              =  +1.27      142  |   +0.45 1103 |   +0.82  653 |   +7.90  916 |  UAB
 740  Aaron McBride             =  +1.26      192  |   +0.93  670 |   +0.33 1187 |   +8.81  854 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Josh Gatete               =  +1.26      119  |   +1.28  435 |   -0.01 1622 |   +6.23 1031 |  Air Force
 742  Taylor Bol Bowen          =  +1.26      122  |   +0.87  714 |   +0.38 1116 |  +12.62  585 |  Oregon
 743  Brayden Gross             =  +1.26      133  |   +1.76  209 |   -0.50 2245 |   +3.11 1269 |  NIU
 744  Trevon Carter-Givens      =  +1.26       88  |   -0.25 1918 |   +1.51  217 |  +17.42  328 |  Creighton
 745  Ayden Evans               =  +1.26      198  |   +0.31 1282 |   +0.95  536 |   +2.25 1350 |  Maine
 746  Tanner Hayhurst           =  +1.25      132  |   +0.42 1146 |   +0.83  639 |   +9.94  770 |  Western Mich.
 747  Tahj Staveskie            =  +1.25      181  |   -0.15 1798 |   +1.40  254 |   +8.16  898 |  Akron
 748  Jaylen Washington         =  +1.25      139  |   +0.45 1107 |   +0.80  667 |  +10.57  731 |  Western Mich.
 749  Dax Hall                  =  +1.25      129  |   +1.81  194 |   -0.56 2304 |  +15.66  412 |  New Mexico
 750  Riccardo Greppi           =  +1.25      125  |   -0.22 1885 |   +1.47  238 |   -0.33 1577 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Armandas Bancevicius      =  +1.25       98  |   +0.09 1527 |   +1.16  376 |   +9.37  812 |  UT Martin
 752  Kaden House               =  +1.24      187  |   +0.84  738 |   +0.40 1094 |   +6.19 1036 |  Maryland
 753  Rakim Chaney              =  +1.24      201  |   +0.57  987 |   +0.67  789 |   +6.37 1018 |  Valparaiso
 754  Dasonte Bowen             =  +1.24      233  |   +1.31  416 |   -0.07 1700 |  +10.41  744 |  Penn St.
 755  Kameron Foman             =  +1.24      172  |   +1.32  407 |   -0.08 1723 |   -3.37 1862 |  Chicago St.
 756  Caleb Williams            =  +1.24      183  |   +1.01  603 |   +0.23 1325 |  +12.58  590 |  Georgetown
 757  Austin Parks              =  +1.24      135  |   +0.31 1280 |   +0.93  553 |   +6.51 1006 |  Toledo
 758  Caleb Embeya              =  +1.24      176  |   +1.16  494 |   +0.07 1507 |   +8.09  902 |  Towson
 759  Christian Martin          =  +1.24       67  |   +0.68  890 |   +0.56  915 |  +14.28  485 |  Massachusetts
 760  Emmanuel Innocenti        =  +1.23       74  |   +1.18  488 |   +0.05 1544 |  +12.53  592 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Chance Westry             =  +1.22      137  |   +0.43 1132 |   +0.80  672 |  +13.76  517 |  Xavier
 762  Donovan Criss             =  +1.22      124  |   +0.34 1243 |   +0.88  597 |  +15.86  399 |  UTEP
 763  Hunter Harding            =  +1.22      118  |   +1.61  262 |   -0.39 2113 |   +0.11 1544 |  Elon
 764  Jeremy Foumena            =  +1.22      111  |   +0.55  998 |   +0.67  792 |   +8.53  875 |  UNLV
 765  TJ Drain                  =  +1.22      110  |   +1.04  575 |   +0.18 1386 |   +7.95  911 |  Liberty
 766  Kobi Pearson              =  +1.22       68  |   +0.87  718 |   +0.35 1163 |  +15.35  428 |  SFA
 767  Denton Forsythe           =  +1.22       94  |   +0.54 1018 |   +0.68  778 |  +13.86  512 |  Tulsa
 768  Rueben Chinyelu           =  +1.22      184  |   +2.32   80 |   -1.10 2795 |  +10.58  728 |  Florida
 769  Darius Ratliff            =  +1.22      178  |   +1.06  558 |   +0.17 1409 |  +20.26  230 |  Southern California
 770  Ryan Hunt                 =  +1.22       97  |   +1.30  418 |   -0.08 1726 |  +18.13  301 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Kamden McGilveary         =  +1.22       63  |   +1.50  318 |   -0.28 1984 |   +1.62 1412 |  Ball St.
 772  Sam Hughes                =  +1.21      230  |   +1.03  591 |   +0.19 1380 |   +5.11 1119 |  Boston U.
 773  Trevor Mullin             =  +1.21      280  |   +1.32  404 |   -0.11 1758 |   -0.48 1596 |  Yale
 774  Damien Mayo Jr.           =  +1.21      213  |   +1.75  215 |   -0.53 2281 |   +4.94 1131 |  Southern Ill.
 775  Angelo Ciaravino          =  +1.21      235  |   +0.59  968 |   +0.62  843 |   +6.28 1027 |  Northwestern
 776  Tylen Riley               =  +1.21      155  |   +0.26 1333 |   +0.95  533 |  +11.89  640 |  Cincinnati
 777  Sekou Konneh              =  +1.21      135  |   +1.02  595 |   +0.18 1383 |  +13.40  541 |  San Diego
 778  Kayde Dotson              =  +1.21       78  |   +0.54 1016 |   +0.67  791 |   +6.92  978 |  UC San Diego
 779  Emmanuel Okorafor         =  +1.21       79  |   +0.57  988 |   +0.64  825 |  +11.77  645 |  Wichita St.
 780  Justin Begg               =  +1.21      172  |   +0.75  825 |   +0.46 1032 |   -2.44 1787 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Jayden Harris             =  +1.20      212  |   +0.35 1230 |   +0.85  625 |   +4.91 1134 |  UMass Lowell
 782  Davion Hannah             =  +1.20       95  |   +0.12 1483 |   +1.08  443 |  +20.58  225 |  South Carolina
 783  Paulius Narvilas          =  +1.20      194  |   +0.80  783 |   +0.40 1099 |   +4.38 1176 |  VMI
 784  Jaydon Young              =  +1.20      107  |   +0.10 1509 |   +1.10  424 |  +14.99  447 |  North Carolina
 785  Jeremiah Jones            =  +1.19      107  |   +0.61  953 |   +0.58  884 |  +15.01  445 |  Lamar University
 786  Aleksas Bieliauskas       =  +1.19      169  |   +0.14 1461 |   +1.05  461 |  +14.14  493 |  South Carolina
 787  Billy White III           =  +1.19      163  |   +1.68  238 |   -0.49 2229 |  +10.93  700 |  SMU
 788  Ven-Allen Lubin           =  +1.18      222  |   +0.54 1008 |   +0.64  821 |  +16.28  384 |  NC State
 789  Luca Vincini              =  +1.18      107  |   -0.01 1640 |   +1.19  354 |  +13.43  538 |  San Diego St.
 790  Aginaldo Neto             =  +1.18      285  |   +0.87  728 |   +0.31 1209 |  +10.29  753 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Maruan Cicic              =  +1.18       85  |   +1.70  232 |   -0.52 2259 |   +1.29 1444 |  Green Bay
 792  Rrezon Elezaj             =  +1.18       67  |   +0.32 1265 |   +0.85  622 |  +11.28  680 |  App State
 793  Andrew Meadow             =  +1.17      160  |   +1.31  417 |   -0.13 1795 |   +9.36  813 |  Oregon
 794  Jaylon Dean-Vines         =  +1.17       88  |   +0.53 1032 |   +0.65  812 |   +3.77 1236 |  McNeese
 795  Aden Holloway             =  +1.17      173  |   +0.66  914 |   +0.51  968 |  +10.68  713 |  Alabama
 796  Isaiah Lewis              =  +1.17       91  |   +0.11 1500 |   +1.06  455 |   -0.43 1590 |  A&M-Corpus Christi
 797  T.O. Barrett              =  +1.17      117  |   -0.75 2475 |   +1.92  102 |  +20.80  216 |  Vanderbilt
 798  Josh Reed                 =  +1.16      223  |   +0.82  762 |   +0.34 1172 |   +9.83  779 |  Penn St.
 799  Julien Gomez              =  +1.16       94  |   +0.55 1005 |   +0.62  849 |  +11.92  636 |  Western Mich.
 800  Will Garlock              =  +1.16       99  |   +0.30 1298 |   +0.86  613 |  +13.73  521 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Nate Pickens              =  +1.16      137  |   +0.49 1060 |   +0.67  793 |  +14.70  464 |  BYU
 802  Sir Issac Herron          =  +1.16       78  |   +0.62  948 |   +0.54  939 |   +8.32  885 |  Temple
 803  Isaiah Johnson-Arigu      =  +1.15      208  |   +2.01  141 |   -0.86 2600 |   -0.44 1592 |  UNI
 804  Mason Klabo               =  +1.15      148  |   +1.75  212 |   -0.60 2344 |   +2.11 1367 |  Illinois St.
 805  Jalen Vazquez             =  +1.15      187  |   +1.02  600 |   +0.13 1437 |   +3.10 1272 |  Lehigh
 806  Noah Lewis                =  +1.15       96  |   +0.71  863 |   +0.44 1053 |  +14.06  499 |  Wright St.
 807  Jayden Riley              =  +1.15       63  |   +0.98  628 |   +0.17 1403 |   +2.68 1308 |  SIUE
 808  Jojo McIver               =  +1.14      142  |   -0.10 1727 |   +1.24  334 |   +5.70 1072 |  Colorado St.
 809  Michael Zanoni            =  +1.14      290  |   +0.96  647 |   +0.18 1385 |   +2.53 1322 |  Penn
 810  Jaxson Thompson           =  +1.14      240  |   +1.28  429 |   -0.15 1808 |   +2.67 1310 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Martin Kalu               =  +1.14      111  |   +1.05  563 |   +0.09 1490 |   +8.30  889 |  Col. of Charleston
 812  Carl Thompson III         =  +1.14      104  |   +0.83  753 |   +0.30 1226 |   +6.06 1044 |  Purdue Fort Wayne
 813  Dillon Tingler            =  +1.14      120  |   +0.58  979 |   +0.55  921 |   +5.69 1076 |  Drexel
 814  Aaron Bradshaw            =  +1.13      105  |   +0.49 1063 |   +0.64  817 |   -7.25 2171 |  Tennessee St.
 815  Mekai Johnson             =  +1.13       79  |   +0.01 1616 |   +1.12  408 |  +12.52  594 |  Saint Joseph's
 816  Money Williams            =  +1.13      161  |   +1.46  338 |   -0.33 2047 |  +12.12  623 |  Boston College
 817  Xavier Amos               =  +1.12      109  |   -0.24 1898 |   +1.36  272 |   +9.16  828 |  Loyola Chicago
 818  Halvine Dzellat           =  +1.12      207  |   +0.59  972 |   +0.53  949 |  +10.10  762 |  Seattle U
 819  LJ Smith                  =  +1.11      143  |   +0.89  700 |   +0.23 1324 |  +13.26  556 |  Ohio St.
 820  Derwin Hodge              =  +1.11       98  |   +0.68  893 |   +0.44 1051 |   +2.02 1372 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Kaleb Banks               =  +1.11      122  |   -0.02 1656 |   +1.14  395 |   +8.56  873 |  Tulsa
 822  Jeremiah Anderson         =  +1.11      128  |   +0.55  999 |   +0.56  908 |   +3.20 1265 |  Merrimack
 823  Gregory Dunson Jr         =  +1.11       74  |   +0.65  927 |   +0.46 1023 |  +10.73  711 |  Colorado St.
 824  Bruno Alocen              =  +1.11      102  |   +0.18 1421 |   +0.93  558 |   +8.22  896 |  Valparaiso
 825  Luke Wilson               =  +1.11      156  |   +0.39 1172 |   +0.72  747 |  +10.21  755 |  Syracuse
 826  Barrington Hargress       =  +1.11      232  |   +0.26 1327 |   +0.84  628 |   +2.59 1315 |  Colorado
 827  Eli Shetlar               =  +1.11      154  |   -0.46 2159 |   +1.57  194 |   +5.47 1090 |  Drake
 828  Tariq Francis             =  +1.10      186  |   +1.45  341 |   -0.35 2071 |  +12.36  604 |  Rutgers
 829  Micah Robinson            =  +1.10      284  |   +1.56  283 |   -0.46 2193 |  +10.42  743 |  TCU
 830  Kole Williams             =  +1.10      118  |   +0.97  633 |   +0.12 1451 |   +0.21 1537 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Ryan Burbach              =  +1.10       94  |   -0.10 1732 |   +1.20  351 |   +6.82  980 |  Cornell
 832  KJ LaMonte                =  +1.10      149  |   +0.96  643 |   +0.14 1435 |   -1.81 1731 |  Mercer
 833  Cade Norris               =  +1.09      170  |   +1.11  526 |   -0.02 1631 |   +3.77 1235 |  Samford
 834  Trey Pearson              =  +1.09       87  |   -0.04 1680 |   +1.13  398 |  +17.05  342 |  High Point
 835  Isaac Hawkins             =  +1.09      161  |   +1.03  586 |   +0.06 1527 |   +4.53 1166 |  Utah Valley
 836  Trey McKenney             =  +1.09      268  |   +2.06  126 |   -0.97 2705 |   +4.76 1147 |  Michigan
 837  David Tubek               =  +1.08      170  |   +0.75  826 |   +0.33 1186 |   -4.30 1932 |  USC Upstate
 838  Miles Rubin               =  +1.08      186  |   +0.15 1453 |   +0.93  556 |  +11.61  654 |  Tennessee
 839  Cedric Taylor III         =  +1.07      200  |   -0.00 1631 |   +1.07  446 |   +3.60 1247 |  Howard
 840  Josiah Moore              =  +1.07      176  |   +0.42 1147 |   +0.65  803 |   +3.77 1233 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Will Felton               =  +1.07      144  |   -0.43 2126 |   +1.50  220 |   +7.32  949 |  N.C. A&T
 842  Luka Toews                =  +1.07      178  |   +0.29 1304 |   +0.78  688 |   +9.40  807 |  Furman
 843  Terrance Arceneaux        =  +1.07      123  |   +0.49 1070 |   +0.58  879 |  +17.59  322 |  George Washington
 844  Jaxon Kohler              =  +1.07      186  |   +1.49  321 |   -0.43 2152 |  +12.94  566 |  BYU
 845  Cameron Lomax             =  +1.07       73  |   +1.05  568 |   +0.02 1577 |  +18.96  268 |  SMU
 846  Parker Jones              =  +1.07      195  |   +0.90  693 |   +0.17 1399 |   +1.82 1391 |  Colgate
 847  Noah Meeusen              =  +1.07      163  |   +1.09  539 |   -0.03 1650 |  +11.80  644 |  DePaul
 848  Christian Jones           =  +1.06      147  |   +0.27 1324 |   +0.79  674 |  +15.47  420 |  Murray St.
 849  Jeremy Clayville          =  +1.06       73  |   +0.66  907 |   +0.40 1097 |   +0.47 1509 |  Le Moyne
 850  Garrett Johnson           =  +1.06      204  |   +1.60  268 |   -0.54 2285 |   +9.26  817 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Rolyns Aligbe             =  +1.06      132  |   -0.21 1873 |   +1.27  314 |  +13.36  543 |  Xavier
 852  Derin Saran               =  +1.05      237  |   +1.96  153 |   -0.91 2640 |   +5.65 1080 |  Richmond
 853  Grant Neal                =  +1.05      137  |   +0.43 1124 |   +0.62  851 |   -4.32 1934 |  Bellarmine
 854  Torey Alston              =  +1.05      180  |   +1.96  152 |   -0.92 2649 |   +6.65  993 |  VCU
 855  Samuel Hincapie           =  +1.05      220  |   +0.28 1317 |   +0.77  697 |   +2.60 1314 |  North Dakota
 856  Onyx Nnani                =  +1.05      224  |   -0.04 1677 |   +1.08  438 |   -0.56 1607 |  Bryant
 857  Gavin Doty                =  +1.04      188  |   +0.87  719 |   +0.17 1401 |  +12.29  610 |  Syracuse
 858  Gediminas Alisas          =  +1.04      121  |   +1.05  566 |   -0.00 1614 |   +7.80  923 |  SFA
 859  Jamarion Davis-Fleming    =  +1.04       95  |   -0.63 2325 |   +1.67  158 |  +11.36  675 |  Alabama
 860  Montana Wheeler           =  +1.04      112  |   +0.83  755 |   +0.22 1340 |   +5.74 1066 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Jelani Hamilton           =  +1.04      125  |   +1.69  235 |   -0.65 2396 |   +9.45  805 |  Fla. Atlantic
 862  Danny Carbuccia           =  +1.04      184  |   -0.90 2617 |   +1.93  100 |   +7.59  936 |  Massachusetts
 863  Jake Wahlin               =  +1.03      174  |   +0.78  804 |   +0.26 1286 |  +12.62  584 |  BYU
 864  Okku Federiko             =  +1.03      184  |   +0.17 1448 |   +0.87  604 |   +7.22  959 |  Northwestern
 865  Jack Karasinski           =  +1.03      154  |   +1.09  538 |   -0.06 1695 |   +6.98  971 |  Northwestern
 866  Vice Zanki                =  +1.03       89  |   +0.80  787 |   +0.23 1327 |   +4.42 1173 |  La Salle
 867  Jaidyn Coon               =  +1.02       73  |   +0.46 1097 |   +0.57  900 |  +25.53   94 |  Iowa
 868  Tristan Beckford          =  +1.02      172  |   +1.50  316 |   -0.48 2207 |   +5.27 1104 |  Bowling Green
 869  Alex Mack                 =  +1.02      129  |   +0.17 1443 |   +0.85  619 |   -4.32 1933 |  Canisius
 870  Josiah Parker             =  +1.02      141  |   +0.88  701 |   +0.14 1432 |  +10.30  752 |  Georgetown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Ethan Kizer               =  +1.02       89  |   +0.36 1209 |   +0.66  799 |   +8.71  863 |  South Dakota
 872  Jake Davis                =  +1.02       76  |   -0.76 2477 |   +1.77  128 |   +3.15 1267 |  Cal Poly
 873  Dai Dai Ames              =  +1.02      174  |   +0.47 1076 |   +0.54  938 |   +9.88  774 |  Tennessee
 874  Brandon Lee               =  +1.01      181  |   +1.28  432 |   -0.26 1966 |   +9.01  841 |  James Madison
 875  Kendall Campbell          =  +1.01      132  |   +1.00  607 |   +0.01 1598 |   +5.72 1069 |  ETSU
 876  Michael Phillips II       =  +1.01       85  |   +0.26 1336 |   +0.75  714 |  +17.91  312 |  Marquette
 877  Kobi Williams             =  +1.01      172  |   +1.16  495 |   -0.15 1817 |   +7.49  940 |  Tulsa
 878  Nikola Dzepina            =  +1.01      207  |   +0.73  843 |   +0.28 1261 |   +9.11  833 |  Washington
 879  Seydina N'Diaye           =  +1.01      133  |   +0.03 1595 |   +0.98  509 |   +8.04  907 |  FIU
 880  Alex Dickeson             =  +1.01      195  |   +0.57  986 |   +0.44 1058 |   +4.10 1204 |  Colorado


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Caleb Foster              =  +1.01      164  |   +0.47 1081 |   +0.54  941 |   +9.71  786 |  Duke
 882  Kyle Evans                =  +1.00      138  |   +0.02 1599 |   +0.98  507 |  +16.12  389 |  NC State
 883  Brayden Young             =  +1.00      144  |   -0.68 2387 |   +1.69  153 |   -1.38 1691 |  Northeastern
 884  Taj Au-Duke               =  +1.00      230  |   +0.38 1186 |   +0.62  844 |  +12.30  609 |  St. Bonaventure
 885  Lazar Djokovic            =  +1.00      203  |   +0.33 1259 |   +0.67  788 |   +6.28 1026 |  VCU
 886  Frankquon Sherman         =  +1.00      150  |   +0.24 1362 |   +0.76  705 |  +11.46  666 |  High Point
 887  Kayvaun Mulready          =  +1.00      249  |   +1.53  300 |   -0.53 2274 |   +9.66  791 |  Georgetown
 888  Martin Carrere            =  +1.00       88  |   +0.63  937 |   +0.36 1141 |  +22.25  175 |  Virginia
 889  Jonovan Wilkinson         =  +1.00      166  |   +1.38  372 |   -0.39 2108 |   +5.96 1054 |  St. Thomas (MN)
 890  Karim Rtail               =  +0.99      111  |   +1.74  217 |   -0.75 2497 |   +5.03 1127 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Cooper Schwieger          =  +0.99      106  |   +0.25 1350 |   +0.74  723 |  +20.79  217 |  Florida St.
 892  Mekhi Lowery              =  +0.99      182  |   +0.05 1571 |   +0.94  540 |   +7.72  926 |  UIC
 893  Jefferson McLamb          =  +0.99      171  |   +0.03 1585 |   +0.96  526 |   -0.03 1558 |  Charleston So.
 894  Abou Magassa              =  +0.99      127  |   +1.03  589 |   -0.05 1670 |   -0.76 1633 |  UNC Asheville
 895  Melakih Cunningham        =  +0.99       83  |   +0.89  695 |   +0.10 1475 |   +9.93  771 |  Missouri St.
 896  Jayson Petty              =  +0.99      138  |   +0.10 1510 |   +0.89  593 |   -0.27 1572 |  Central Mich.
 897  Efeosa Oliogu-Elabor      =  +0.99      173  |   -0.11 1752 |   +1.10  426 |  +16.15  388 |  George Mason
 898  Sam Wright                =  +0.99      174  |   +0.82  758 |   +0.16 1414 |   +2.45 1335 |  Colgate
 899  Dylan Benner              =  +0.98      134  |   +0.05 1560 |   +0.93  555 |   +2.15 1362 |  Army West Point
 900  Arne Osojnik              =  +0.98       75  |   -0.24 1901 |   +1.22  344 |   +2.18 1360 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Austin Maurer             =  +0.98      197  |   -0.64 2335 |   +1.62  175 |   +8.32  887 |  Stanford
 902  Khaman Maker              =  +0.98      126  |   -0.27 1940 |   +1.25  330 |  +10.73  710 |  Marshall
 903  Bubz Alvarez              =  +0.97       96  |   -0.48 2177 |   +1.45  242 |  +11.35  677 |  Houston Christian
 904  Greg Jones                =  +0.97      180  |   +0.24 1358 |   +0.73  733 |   +4.28 1187 |  American
 905  Amon Dörries              =  +0.97      202  |   +2.16  104 |   -1.19 2850 |   +6.04 1045 |  Richmond
 906  Alonzo Dodd               =  +0.97      192  |   +1.24  455 |   -0.27 1978 |   -3.39 1863 |  East Texas A&M
 907  Kerem Konan               =  +0.97      209  |   +0.35 1229 |   +0.62  848 |   +7.45  943 |  Duquesne
 908  Fynn Lastring             =  +0.96      110  |   +0.65  919 |   +0.31 1215 |   +7.90  917 |  New Mexico
 909  Jameel Morris             =  +0.96      139  |   +0.28 1315 |   +0.68  785 |   -6.08 2076 |  Bethune-Cookman
 910  Giannos Xanthopoulos      =  +0.96       82  |   -0.47 2170 |   +1.43  245 |   +5.74 1067 |  New Hampshire


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  George Natsvlishvili      =  +0.96      102  |   +0.22 1383 |   +0.74  730 |   +5.96 1055 |  Winthrop
 912  EJ Horton                 =  +0.95       61  |   -0.28 1948 |   +1.23  336 |  +10.66  717 |  North Texas
 913  Justin Nordin             =  +0.95      100  |   +0.13 1475 |   +0.82  646 |   -2.00 1742 |  Navy
 914  Michael Madueme           =  +0.95      139  |   -0.78 2505 |   +1.74  140 |  +12.46  596 |  Columbia
 915  Jay Tyler                 =  +0.95      153  |   +0.17 1446 |   +0.78  686 |   +6.54 1004 |  Louisiana Tech
 916  Victor Okojie             =  +0.95      251  |   +0.50 1052 |   +0.45 1041 |   +4.62 1158 |  UMass Lowell
 917  Braden Pierce             =  +0.95      104  |   -0.19 1848 |   +1.14  394 |   +9.22  820 |  Col. of Charleston
 918  Jalen Pitre               =  +0.95       87  |   +0.37 1198 |   +0.57  893 |   -0.96 1651 |  Buffalo
 919  Timoty van der Knaap      =  +0.94      133  |   -1.05 2728 |   +2.00   84 |   +1.67 1404 |  Bradley
 920  Chandler Watts            =  +0.94      107  |   -0.02 1645 |   +0.96  523 |   +1.54 1421 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Khaafiq Myers             =  +0.94      234  |   +0.32 1274 |   +0.62  841 |   +6.81  981 |  Saint Joseph's
 922  Todd Brogna               =  +0.93      215  |   +0.19 1413 |   +0.74  726 |   -0.38 1583 |  Merrimack
 923  Reese Miller              =  +0.93      194  |   -0.22 1882 |   +1.15  385 |  +11.73  646 |  UTEP
 924  Ty'Reek Coleman           =  +0.93       96  |   +0.87  723 |   +0.06 1525 |  +23.94  129 |  Iowa
 925  Elijah Parker             =  +0.93      110  |   +0.09 1522 |   +0.84  636 |   +1.43 1432 |  Central Conn. St.
 926  Boden Kapke               =  +0.93      120  |   +0.75  831 |   +0.18 1393 |  +19.23  263 |  Nebraska
 927  Brenen Lorient            =  +0.92      163  |   +1.54  296 |   -0.61 2362 |  +10.15  759 |  West Virginia
 928  CJ Jones                  =  +0.92      194  |   -0.15 1791 |   +1.07  448 |   +8.67  866 |  Pacific
 929  Efe Demirel               =  +0.92      142  |   +0.49 1065 |   +0.43 1062 |  +16.54  373 |  Grand Canyon
 930  Isaiah Howard             =  +0.92      207  |   +0.41 1153 |   +0.50  976 |   -0.22 1569 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Luke Moore                =  +0.92      170  |   +0.21 1393 |   +0.71  750 |   -0.99 1656 |  Central Ark.
 932  Jimmy Oladokun Jr.        =  +0.92      196  |   -0.37 2048 |   +1.29  302 |   +2.47 1332 |  Rice
 933  Jaden Toombs              =  +0.92      205  |   +0.97  634 |   -0.05 1677 |  +12.42  598 |  SMU
 934  Davis Fogle               =  +0.92      236  |   +0.77  807 |   +0.15 1421 |   +7.74  925 |  Gonzaga
 935  Nolan Groves              =  +0.92      137  |   -1.43 2962 |   +2.35   33 |  +14.74  461 |  Minnesota
 936  Duke Brennan              =  +0.92       73  |   +0.47 1078 |   +0.44 1047 |  +21.09  204 |  Oklahoma
 937  Alex Lloyd                =  +0.92       66  |   +0.87  722 |   +0.05 1552 |  +18.36  288 |  Florida
 938  Josh Bowman               =  +0.91       87  |   +1.25  450 |   -0.34 2056 |   +9.94  769 |  Chattanooga
 939  Dallas Gardner            =  +0.91      303  |   +0.62  947 |   +0.29 1244 |   +0.72 1484 |  Ga. Southern
 940  Deron Rippey Jr.          =  +0.91       97  |   -0.57 2256 |   +1.48  235 |  +13.71  522 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Marcus Johnson            =  +0.91      163  |   +0.61  958 |   +0.30 1230 |  +11.68  650 |  South Carolina
 942  Avantae Parker            =  +0.91      168  |   +0.87  727 |   +0.04 1557 |   -3.75 1897 |  Queens (NC)
 943  Koren Johnson             =  +0.91       86  |   +0.10 1511 |   +0.81  660 |   +3.21 1264 |  Portland St.
 944  Tom House                 =  +0.91      217  |   +0.84  743 |   +0.07 1517 |   +8.27  892 |  Furman
 945  Ben Bradford              =  +0.91      165  |   +0.69  880 |   +0.22 1334 |   +6.51 1007 |  Col. of Charleston
 946  Javan Simmons             =  +0.90      175  |   +0.75  835 |   +0.16 1415 |   +4.83 1139 |  Ohio
 947  Adriel Nyorha             =  +0.90      239  |   +0.80  789 |   +0.10 1471 |   +7.99  910 |  Pacific
 948  Peyton Marshall           =  +0.90       71  |   +0.88  712 |   +0.02 1575 |  +12.36  603 |  Charlotte
 949  Thomas Allard             =  +0.90      219  |   +1.04  579 |   -0.14 1803 |  +10.55  733 |  Penn St.
 950  LaDricus Pittman          =  +0.90      184  |   +0.96  642 |   -0.06 1697 |   +2.48 1331 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Bryce Heard               =  +0.89      179  |   -0.11 1758 |   +1.01  484 |   +8.72  862 |  Wichita St.
 952  Justin Kirby              =  +0.89      145  |   +0.14 1464 |   +0.75  717 |  +10.61  724 |  Miami (OH)
 953  Max Weisbrod              =  +0.89      243  |   +2.85   30 |   -1.95 3121 |   +1.58 1415 |  NIU
 954  Bryce Ruglass Dortch      =  +0.89       96  |   +0.05 1562 |   +0.84  632 |  +14.72  462 |  Notre Dame
 955  Buddy Hammer Jr.          =  +0.88      109  |   -0.06 1689 |   +0.94  541 |   +8.78  855 |  Akron
 956  Grant Randall             =  +0.88      226  |   +0.80  785 |   +0.08 1496 |   +5.33 1099 |  Dayton
 957  Mouhamed Sylla            =  +0.88      127  |   +0.66  910 |   +0.22 1331 |  +10.14  760 |  West Virginia
 958  Luke Winkel               =  +0.88      196  |   +0.66  904 |   +0.21 1344 |   +3.05 1276 |  North Dakota
 959  Torian Lee                =  +0.87       64  |   +0.09 1518 |   +0.78  683 |   +5.02 1129 |  UC Irvine
 960  Myles Blackley            =  +0.87      189  |   -0.86 2577 |   +1.73  142 |   +2.14 1364 |  New Hampshire


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Braydon Hawthorne         =  +0.87      105  |   +0.98  624 |   -0.11 1767 |   +7.88  919 |  Kentucky
 962  Logan Imes                =  +0.87      172  |   -0.03 1668 |   +0.90  583 |  +10.94  698 |  Notre Dame
 963  Sean Jones                =  +0.87      239  |   -0.14 1788 |   +1.01  482 |   +0.51 1506 |  Toledo
 964  Reece Davidson            =  +0.86       60  |   +0.29 1305 |   +0.57  895 |   +9.80  782 |  Liberty
 965  Nick Allen                =  +0.86       64  |   +0.69  879 |   +0.17 1400 |   +5.42 1095 |  Illinois St.
 966  Christopher Kirkpatrick   =  +0.86      194  |   +0.46 1090 |   +0.40 1098 |   +3.40 1256 |  Princeton
 967  Drae Vasser               =  +0.86       80  |   +0.45 1099 |   +0.40 1091 |   +3.97 1217 |  Eastern Ky.
 968  Tre Holloman              =  +0.85      160  |   +1.29  428 |   -0.43 2162 |  +14.20  489 |  Grand Canyon
 969  Elias Obenyah             =  +0.85       93  |   +0.34 1252 |   +0.51  964 |  +10.00  768 |  Stanford
 970  Xavier McKinney           =  +0.85       91  |   +1.06  556 |   -0.21 1890 |   +1.64 1409 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Cobi Campbell             =  +0.85       88  |   +1.53  299 |   -0.68 2431 |   +6.35 1019 |  Liberty
 972  Ali Assran                =  +0.85       72  |   +0.04 1575 |   +0.81  666 |   +0.18 1541 |  Cal Poly
 973  Griffen Goodbary          =  +0.84       62  |   -0.10 1728 |   +0.94  542 |  +10.40  745 |  Drake
 974  Camden Heide              =  +0.84      171  |   +0.64  930 |   +0.20 1361 |  +11.48  662 |  South Carolina
 975  Caleb Sanders             =  +0.84      204  |   +1.81  193 |   -0.97 2700 |   +5.48 1089 |  Tennessee Tech
 976  Chase Martin              =  +0.84      133  |   -0.06 1699 |   +0.90  578 |   +1.88 1387 |  Oral Roberts
 977  Jack Benter               =  +0.84      184  |   +1.04  574 |   -0.20 1886 |   +9.82  781 |  Purdue
 978  Matthieu Biembongo        =  +0.84       88  |   -1.16 2811 |   +2.00   85 |   +2.05 1370 |  Western Ill.
 979  Jackson Sheffield         =  +0.84       62  |   -0.31 1980 |   +1.15  386 |  +25.28   98 |  Vanderbilt
 980  Ishan Sharma              =  +0.83      239  |   +0.33 1255 |   +0.50  980 |   +3.81 1231 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Brett Freeman             =  +0.83      103  |   +0.01 1617 |   +0.82  647 |   +4.27 1190 |  Tarleton St.
 982  Cal Liston                =  +0.83       95  |   +0.37 1202 |   +0.46 1026 |   +5.97 1051 |  VMI
 983  Kanaan Carlyle            =  +0.83      227  |   +0.98  627 |   -0.15 1809 |   +4.37 1177 |  Fla. Atlantic
 984  Desmond Kent Jr.          =  +0.83      107  |   +0.67  903 |   +0.17 1405 |   -5.44 2029 |  A&M-Corpus Christi
 985  Elmarko Jackson           =  +0.83      249  |   +1.32  403 |   -0.49 2228 |   +8.86  851 |  Georgetown
 986  Jeremy Elyzee             =  +0.83      202  |   +1.61  263 |   -0.78 2526 |   +5.21 1111 |  UAB
 987  Kruz McClure              =  +0.83      155  |   -0.63 2328 |   +1.46  240 |  +13.14  559 |  DePaul
 988  Gavin Ripp                =  +0.83      201  |   +0.60  964 |   +0.23 1320 |   +8.32  886 |  Pacific
 989  Ahmere Carson             =  +0.82      183  |   +0.31 1277 |   +0.51  970 |   -3.93 1909 |  Green Bay
 990  Gabriel Landeira          =  +0.82      106  |   +0.53 1021 |   +0.29 1248 |  +12.61  586 |  Georgetown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  BJ Ranson                 =  +0.82      224  |   -0.11 1743 |   +0.93  551 |   +6.78  982 |  Saint Joseph's
 992  Keyshuan Tillery          =  +0.82      256  |   +0.75  828 |   +0.07 1511 |   +5.70 1074 |  Charlotte
 993  Luke Rasmussen            =  +0.82      174  |   -0.08 1711 |   +0.89  590 |   +5.73 1068 |  Marshall
 994  Jayden Thomas             =  +0.82       87  |   +0.73  848 |   +0.09 1485 |   +2.22 1355 |  North Dakota
 995  Kalu Anya                 =  +0.81      113  |   +0.39 1183 |   +0.42 1075 |  +15.55  415 |  Virginia
 996  Macon Emory               =  +0.81      146  |   +0.35 1225 |   +0.45 1035 |   +8.48  880 |  Tulsa
 997  Isaiah Sy                 =  +0.81      168  |   -0.79 2516 |   +1.60  183 |   +9.03  839 |  San Diego St.
 998  Sean Logan                =  +0.80      215  |   -0.86 2581 |   +1.66  161 |   +7.08  969 |  Saint Joseph's
 999  Josh Omojafo              =  +0.80      174  |   +0.82  765 |   -0.02 1632 |   +8.42  883 |  South Fla.
1000  Dylan James               =  +0.80      159  |   -1.01 2688 |   +1.81  120 |  +17.28  335 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Izaiah Pasha              =  +0.80      160  |   +0.23 1374 |   +0.57  891 |   +8.75  858 |  Duquesne
1002  Panagiotis Pagonis        =  +0.80      191  |   +0.49 1062 |   +0.31 1219 |   +1.55 1420 |  Drexel
1003  Carter Bjerke             =  +0.80      252  |   +1.00  614 |   -0.20 1885 |   +4.03 1210 |  St. Thomas (MN)
1004  Mier Panoam               =  +0.80      221  |   +0.96  646 |   -0.16 1827 |   +4.84 1138 |  UT Arlington
1005  Vernon Collins Jr.        =  +0.80       81  |   +0.18 1425 |   +0.62  850 |   +1.47 1429 |  UNC Greensboro
1006  Zach Clemence             =  +0.79      170  |   +1.22  466 |   -0.43 2154 |  +10.77  707 |  Texas A&M
1007  Jay Rodgers               =  +0.79       80  |   +0.11 1495 |   +0.68  782 |  +12.65  582 |  Penn St.
1008  Marcis Ponder             =  +0.79      156  |   +0.87  721 |   -0.08 1721 |  +18.60  277 |  Florida St.
1009  B.J. Edwards              =  +0.79      192  |   +0.93  673 |   -0.14 1800 |   +8.48  879 |  Oklahoma
1010  Dwayne Wimbley, Jr.       =  +0.79      190  |   -0.70 2403 |   +1.49  228 |   +6.65  994 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Iyran Francis Jr.         =  +0.79      137  |   +0.74  838 |   +0.05 1549 |   +8.67  867 |  Louisiana Tech
1012  Alliou Fall               =  +0.79      126  |   -0.86 2579 |   +1.65  163 |   +5.13 1116 |  Iona
1013  Mert Kocagozoglu          =  +0.79       84  |   +1.31  414 |   -0.52 2268 |   -2.83 1822 |  Bucknell
1014  Tyler Behrend             =  +0.79      124  |   +0.67  900 |   +0.12 1456 |  +14.96  448 |  Grand Canyon
1015  Andrija Vukovic           =  +0.79       74  |   +1.15  501 |   -0.36 2087 |  +19.31  260 |  George Washington
1016  Max Green                 =  +0.79      146  |   +0.29 1303 |   +0.49  986 |   +6.23 1030 |  Col. of Charleston
1017  Isaac Davis               =  +0.78      166  |   +0.84  742 |   -0.06 1685 |   +3.42 1255 |  Utah Valley
1018  Chris Riddle              =  +0.78       91  |   +0.92  681 |   -0.14 1801 |   +1.19 1454 |  Toledo
1019  Daniel Jacobsen           =  +0.78      209  |   +0.98  625 |   -0.20 1879 |   +8.92  850 |  Purdue
1020  Jackson Holt              =  +0.78       96  |   -0.54 2230 |   +1.32  285 |   -0.40 1585 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Jason Fontenet II         =  +0.78      187  |   +0.14 1467 |   +0.64  816 |  +14.32  483 |  Rhode Island
1022  Kendrick De Luna          =  +0.78       77  |   -0.01 1638 |   +0.79  675 |   +4.73 1152 |  Cal St. Fullerton
1023  Chaz Watson               =  +0.78      176  |   +0.46 1084 |   +0.31 1213 |   +4.87 1137 |  Arkansas St.
1024  Peteris Pinnis            =  +0.77       92  |   +0.07 1550 |   +0.71  756 |  +17.84  317 |  Oregon St.
1025  CHRIS.JONES               =  +0.77       71  |   +0.07 1549 |   +0.70  758 |  +11.48  661 |  Georgia St.
1026  Terry McMorris            =  +0.77      121  |   +0.50 1053 |   +0.27 1271 |  +10.48  740 |  San Diego
1027  Caden Symons              =  +0.77      168  |   +0.22 1378 |   +0.55  931 |   -0.45 1593 |  Evansville
1028  Antione West              =  +0.77      194  |   +0.72  852 |   +0.05 1553 |   +8.85  852 |  Purdue
1029  Jack Janicki              =  +0.77      104  |   +0.51 1046 |   +0.26 1282 |  +13.54  530 |  Wisconsin
1030  Dominykas Daubaris        =  +0.77       81  |   +0.37 1207 |   +0.40 1089 |  +15.42  425 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Brandon Garrison          =  +0.77      158  |   +1.55  289 |   -0.78 2523 |  +11.13  687 |  Alabama
1032  Jacob Dar                 =  +0.76      256  |   +0.42 1149 |   +0.35 1167 |   +1.26 1446 |  Rice
1033  Carlos Medlock Jr.        =  +0.76       87  |   +0.64  932 |   +0.12 1454 |  +15.32  433 |  Michigan St.
1034  Tyler Doyle               =  +0.76      266  |   +0.89  694 |   -0.13 1789 |   -8.01 2234 |  Bellarmine
1035  Brant Byers               =  +0.76      171  |   -0.22 1887 |   +0.98  505 |   +8.03  908 |  Penn St.
1036  LJ Hackman                =  +0.76      145  |   +0.76  816 |   +0.00 1606 |   -0.55 1606 |  Western Ky.
1037  Ben Oosterbaan            =  +0.76      194  |   -0.40 2086 |   +1.16  374 |   +8.21  897 |  San Francisco
1038  James Brown               =  +0.76      162  |   +0.59  973 |   +0.17 1398 |   +3.31 1260 |  Howard
1039  Elijah Moore              =  +0.76      133  |   +0.76  818 |   +0.00 1608 |   -0.06 1562 |  McNeese
1040  Billy Smith               =  +0.76      163  |   +0.99  618 |   -0.23 1925 |   +1.66 1405 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Terrence Brown            =  +0.75      192  |   +0.14 1468 |   +0.61  852 |   +8.08  903 |  North Carolina
1042  Semaj Stampley            =  +0.75      133  |   +1.64  251 |   -0.89 2622 |   +5.53 1086 |  South Dakota St.
1043  Jayden Tyler              =  +0.75      102  |   +0.19 1416 |   +0.56  913 |   +0.00 1551 |  Youngstown St.
1044  Leon Bond III             =  +0.74       65  |   -0.19 1851 |   +0.94  543 |   +7.46  942 |  Iowa St.
1045  Jayden Pretty             =  +0.74       93  |   +0.03 1590 |   +0.71  749 |   +0.43 1514 |  South Carolina St.
1046  Filip Petkovski           =  +0.74      155  |   +0.75  824 |   -0.01 1621 |   +4.30 1184 |  UT Martin
1047  Damarien Yates            =  +0.74       76  |   -0.01 1644 |   +0.75  715 |   -1.59 1709 |  North Ala.
1048  Teagan Moore              =  +0.74      176  |   +0.05 1563 |   +0.69  771 |   -0.65 1619 |  Western Ky.
1049  Blake Nettles             =  +0.74       90  |   +0.23 1370 |   +0.51  971 |   -5.77 2047 |  Jackson St.
1050  Curtis Williams Jr.       =  +0.74      183  |   -0.08 1715 |   +0.82  649 |  +10.50  739 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Frederik Erichsen         =  +0.73      221  |   -0.44 2140 |   +1.18  365 |   -0.91 1646 |  Radford
1052  Amaree Abram              =  +0.73      180  |   -0.15 1800 |   +0.88  596 |   +1.58 1414 |  Drexel
1053  Trap Johnson              =  +0.73      211  |   -0.25 1919 |   +0.98  506 |   +2.07 1369 |  VMI
1054  Jackson Hicke             =  +0.73      267  |   -0.58 2266 |   +1.31  289 |   +1.51 1424 |  Princeton
1055  Dominykas Pleta           =  +0.73      135  |   +0.21 1391 |   +0.52  961 |   +9.14  830 |  Iowa St.
1056  Makhan Diouf              =  +0.73      111  |   -0.54 2236 |   +1.27  317 |   -3.57 1880 |  Lindenwood
1057  DeShawn Harris-Smith      =  +0.72      200  |   +0.30 1300 |   +0.43 1068 |   -2.98 1833 |  Delaware
1058  Augusto Cassia            =  +0.72      150  |   -0.98 2666 |   +1.70  151 |  +11.96  633 |  UTEP
1059  Ryan Beasley              =  +0.72      238  |   +0.74  841 |   -0.02 1626 |   +7.60  935 |  Washington
1060  Musa Sagnia               =  +0.72       71  |   +0.23 1367 |   +0.49  995 |  +17.60  321 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Spencer Ahrens            =  +0.72      262  |   +2.03  138 |   -1.31 2919 |   +9.37  811 |  Boise St.
1062  Zander Carter             =  +0.72      253  |   +0.79  795 |   -0.07 1714 |   +2.49 1327 |  Liberty
1063  Bo Ogden                  =  +0.72       97  |   +0.39 1181 |   +0.33 1194 |  +21.56  193 |  Texas
1064  Noah Taitz                =  +0.72      109  |   -0.10 1735 |   +0.82  651 |   -6.23 2090 |  Lindenwood
1065  Christian King            =  +0.72      145  |   +0.99  621 |   -0.27 1977 |   +2.03 1371 |  Montana St.
1066  Zach Halligan             =  +0.72      130  |   -0.29 1954 |   +1.01  486 |   +7.71  927 |  Akron
1067  AJ Levine                 =  +0.72       78  |   -0.15 1795 |   +0.86  607 |   +4.09 1205 |  Penn
1068  Clyde Walters             =  +0.71       91  |   -0.11 1751 |   +0.82  648 |  +12.27  613 |  Providence
1069  Antoine Lorick III        =  +0.71      143  |   +0.06 1553 |   +0.65  805 |   -2.57 1803 |  Buffalo
1070  Jaylin Stewart            =  +0.71       83  |   +0.93  667 |   -0.22 1910 |   +4.71 1154 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Parker Friedrichsen       =  +0.71       79  |   +0.20 1408 |   +0.51  967 |  +12.67  577 |  Washington
1072  Phat Phat Brooks          =  +0.71      178  |   +1.19  480 |   -0.49 2219 |   -2.05 1747 |  Central Mich.
1073  Fabian Flores             =  +0.71      125  |   -1.17 2817 |   +1.88  108 |  +13.42  539 |  DePaul
1074  Skyy Clark                =  +0.70      267  |   +0.79  792 |   -0.09 1736 |  +15.96  395 |  LSU
1075  Mohammad Habhab           =  +0.70      148  |   +0.35 1232 |   +0.35 1154 |   +5.13 1115 |  Eastern Mich.
1076  Oscar Goodman             =  +0.70       65  |   +0.42 1144 |   +0.28 1260 |  +12.60  587 |  Michigan
1077  Aidan Rice                =  +0.70      112  |   +0.24 1356 |   +0.46 1031 |   +1.76 1395 |  UC Riverside
1078  Kyrone Alexander          =  +0.70      249  |   -0.16 1807 |   +0.85  618 |   +3.57 1249 |  Boston U.
1079  Kaia Isaac                =  +0.70      144  |   -0.26 1931 |   +0.96  522 |   -1.14 1667 |  Portland
1080  Amadou Doumbia            =  +0.70      169  |   -0.10 1736 |   +0.80  670 |   +5.30 1100 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Matt Able                 =  +0.69      182  |   +1.20  479 |   -0.50 2242 |   +8.08  904 |  North Carolina
1082  Lazerek Houston           =  +0.69      200  |   +1.45  342 |   -0.76 2505 |   +1.38 1436 |  Washington St.
1083  Jaden Matingou            =  +0.69      109  |   -0.17 1827 |   +0.86  611 |   +5.12 1117 |  Hawaii
1084  Chendall Weaver           =  +0.69      122  |   +0.96  648 |   -0.27 1967 |  +16.21  386 |  Houston
1085  Dennis Parker, Jr.        =  +0.69      110  |   +1.45  346 |   -0.76 2502 |   +9.20  822 |  Kansas
1086  Ethan Lin                 =  +0.69      181  |   +1.25  451 |   -0.56 2308 |   +3.29 1261 |  Penn
1087  Siebe Ledegen             =  +0.68      163  |   +1.05  565 |   -0.37 2089 |   +5.50 1088 |  Ohio
1088  Oliver Kanden             =  +0.68       98  |   +1.72  226 |   -1.04 2762 |   +3.00 1283 |  Pepperdine
1089  Isaiah Barganier          =  +0.68       78  |   -0.03 1670 |   +0.71  755 |   -7.15 2158 |  Alabama St.
1090  Jayden Dawson             =  +0.68      183  |   -0.01 1643 |   +0.69  768 |   +3.93 1222 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Vincent Neugebauer        =  +0.67      147  |   -0.02 1653 |   +0.70  764 |   +3.52 1252 |  Belmont
1092  Ofri Naveh                =  +0.67      208  |   +0.51 1045 |   +0.17 1408 |   +2.19 1359 |  Middle Tenn.
1093  Conrad Luczynski          =  +0.67      131  |   +0.44 1111 |   +0.23 1321 |   -2.27 1770 |  Central Mich.
1094  Eetu Heinonen             =  +0.67       65  |   -0.28 1950 |   +0.95  530 |  +14.87  455 |  Davidson
1095  TJ Burch                  =  +0.67      140  |   -0.11 1754 |   +0.78  682 |   +4.00 1212 |  Utah
1096  Baron Walker              =  +0.67       61  |   +0.17 1449 |   +0.50  979 |  +13.20  558 |  Butler
1097  Junior County             =  +0.67       97  |   +0.63  942 |   +0.04 1561 |  +10.42  742 |  UConn
1098  Chuck Bailey III          =  +0.67      144  |   +0.56  994 |   +0.11 1465 |   -0.36 1580 |  Delaware
1099  RJ Johnson                =  +0.67      200  |   +0.15 1455 |   +0.52  962 |   +6.19 1035 |  Mississippi St.
1100  Tristan Hankins           =  +0.66      223  |   +0.73  849 |   -0.06 1694 |   +4.34 1180 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  London Praytor            =  +0.66       85  |   -0.06 1704 |   +0.73  735 |   +1.38 1435 |  Montana St.
1102  Jeremiah Davis            =  +0.66      158  |   +1.66  246 |   -1.00 2729 |   -0.47 1595 |  Montana St.
1103  Alex Zakheim              =  +0.66       94  |   +0.97  636 |   -0.31 2026 |   +6.58 1000 |  Boston U.
1104  Tamiel Green              =  +0.66      109  |   +0.89  696 |   -0.23 1917 |   -4.05 1917 |  Northern Ariz.
1105  Marqui Worthy             =  +0.66      163  |   +1.12  519 |   -0.46 2191 |   +9.37  810 |  San Diego
1106  Maxim Logue               =  +0.66       87  |   -0.31 1972 |   +0.96  520 |   +5.02 1128 |  Memphis
1107  Malik Reneau              =  +0.66      147  |   +0.60  962 |   +0.06 1526 |  +13.73  520 |  Miami (FL)
1108  Antoine Hurns             =  +0.66       77  |   -0.56 2253 |   +1.22  342 |  +11.25  682 |  N.C. A&T
1109  Alexander Leeth           =  +0.65      117  |   -0.27 1942 |   +0.92  561 |   +1.40 1434 |  Rice
1110  Isaiah Brown              =  +0.65      101  |   +0.63  936 |   +0.02 1589 |   +9.07  835 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Jovan Milicevic           =  +0.65      201  |   -0.45 2148 |   +1.10  425 |   +8.95  847 |  Xavier
1112  Ethan Sabec               =  +0.65       78  |   -0.06 1700 |   +0.71  753 |   +6.14 1038 |  Princeton
1113  Amael L'Etang             =  +0.64      199  |   +0.18 1427 |   +0.46 1024 |   +5.36 1098 |  Dayton
1114  Tahaad Pettiford          =  +0.64      176  |   +0.95  655 |   -0.31 2027 |   +6.08 1042 |  Auburn
1115  Maximo Adams              =  +0.64      165  |   -0.01 1641 |   +0.65  808 |   +9.00  842 |  North Carolina
1116  Armon Almuttar            =  +0.64       76  |   +0.07 1548 |   +0.57  899 |   -2.62 1805 |  Northwestern St.
1117  Brayden Boe               =  +0.64       87  |   +0.46 1095 |   +0.18 1392 |  +20.85  212 |  Utah St.
1118  Shey Eberwein             =  +0.63      133  |   +0.66  911 |   -0.03 1651 |   +1.93 1381 |  UTSA
1119  Brock Mendoza             =  +0.63       85  |   +0.52 1039 |   +0.11 1459 |   +1.11 1459 |  Central Mich.
1120  Tajuan Simpkins           =  +0.63      157  |   +1.30  421 |   -0.67 2412 |   +7.26  953 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Cade Phillips             =  +0.63       65  |   -0.18 1839 |   +0.81  659 |  +26.37   83 |  Texas A&M
1122  Gabe Cupps                =  +0.63      174  |   +0.45 1104 |   +0.18 1390 |   +5.71 1070 |  UIC
1123  Terrence Hill Jr.         =  +0.63      206  |   -0.96 2654 |   +1.59  188 |   +9.66  789 |  Tennessee
1124  Trent Perry               =  +0.62       94  |   +1.65  249 |   -1.02 2746 |  +10.76  708 |  Kansas
1125  Jevon Hill                =  +0.62      153  |   +1.11  527 |   -0.49 2223 |   +9.53  801 |  San Diego
1126  Cameron Jackson           =  +0.62      132  |   +1.58  275 |   -0.96 2686 |   +1.47 1430 |  Radford
1127  DaKari Spear              =  +0.62      104  |   -1.50 2995 |   +2.13   62 |  +18.69  275 |  Texas Tech
1128  TJ Power                  =  +0.62      295  |   +0.15 1459 |   +0.47 1012 |   +0.93 1468 |  Penn
1129  Chike Ndefo               =  +0.62      113  |   -1.92 3110 |   +2.54   21 |   +8.42  882 |  Towson
1130  Jalyn Collingwood         =  +0.62       90  |   +0.33 1262 |   +0.29 1242 |   +9.00  843 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Christian Reeves          =  +0.62       83  |   +1.19  484 |   -0.57 2318 |  +15.05  442 |  Kansas
1132  Jaden Steppe              =  +0.62      127  |   +0.37 1200 |   +0.25 1302 |   +1.03 1464 |  Montana St.
1133  Jemai Lake                =  +0.62      120  |   +0.72  854 |   -0.10 1743 |  +17.06  341 |  Oregon St.
1134  Xander Pintelon           =  +0.61      119  |   -0.32 1985 |   +0.93  549 |   +8.10  901 |  Wake Forest
1135  Aaron Goldstein           =  +0.61      124  |   +1.01  602 |   -0.40 2122 |   +2.47 1333 |  South Alabama
1136  Dallas Thomas             =  +0.61      157  |   +0.83  757 |   -0.22 1897 |   +5.45 1091 |  Clemson
1137  Sader Servilus            =  +0.61       64  |   +0.34 1238 |   +0.26 1279 |   +6.75  983 |  Valparaiso
1138  ROBBIE.AVILA              =  +0.61       70  |   +0.93  665 |   -0.33 2049 |   +2.90 1295 |  TCU
1139  Ryan Lafferty             =  +0.61       90  |   +0.57  990 |   +0.04 1563 |   -0.93 1650 |  Idaho
1140  Colben Landrew            =  +0.60      160  |   +0.29 1309 |   +0.32 1206 |   +5.86 1061 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Dusan Makitan             =  +0.60      196  |   +1.28  433 |   -0.68 2416 |   +4.73 1151 |  Ohio
1142  Gabe Weis                 =  +0.60       84  |   +0.75  823 |   -0.15 1814 |   +1.07 1462 |  Western Ky.
1143  Jaen Chatman              =  +0.60       60  |   +0.81  777 |   -0.21 1891 |  +16.74  362 |  Rhode Island
1144  Pop Isaacs                =  +0.60      198  |   +0.49 1064 |   +0.11 1468 |   +8.23  895 |  Oklahoma
1145  Hamad Mousa               =  +0.60      162  |   +1.60  269 |   -1.00 2726 |   -6.46 2108 |  Cal Poly
1146  Jordan Clayton            =  +0.60      189  |   +0.30 1290 |   +0.29 1241 |   +5.30 1102 |  Massachusetts
1147  Kris Parker               =  +0.60      107  |   -0.60 2294 |   +1.20  349 |   +5.70 1075 |  Kennesaw St.
1148  Adlan Elamin              =  +0.59       82  |   +0.36 1217 |   +0.23 1318 |  +10.93  699 |  Cincinnati
1149  Jasai Miles               =  +0.59      226  |   +0.36 1219 |   +0.23 1319 |   +5.10 1120 |  LMU (CA)
1150  Boogie Fland              =  +0.58      121  |   +0.31 1278 |   +0.27 1272 |   +3.93 1223 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  AJ Clark                  =  +0.58       78  |   +0.33 1258 |   +0.25 1289 |   +3.70 1242 |  VMI
1152  Josh Ahayere              =  +0.58      183  |   +0.87  725 |   -0.28 1992 |   +0.86 1473 |  Colgate
1153  Louie Semona              =  +0.58       73  |   +0.99  619 |   -0.41 2138 |   +2.53 1321 |  Illinois St.
1154  Marcus Eaves              =  +0.58      106  |   +1.04  572 |   -0.47 2197 |   -2.07 1751 |  Southeast Mo. St.
1155  Benny Gealer              =  +0.57      186  |   +0.22 1379 |   +0.35 1155 |   +5.56 1084 |  UIC
1156  Joe Hurlburt              =  +0.57      159  |   +0.81  776 |   -0.24 1928 |   +0.68 1488 |  The Citadel
1157  Finley Bizjack            =  +0.57      181  |   +0.80  786 |   -0.23 1914 |   +8.61  871 |  West Virginia
1158  Omaha Biliew              =  +0.57       65  |   +0.68  892 |   -0.10 1754 |  +17.98  308 |  Grand Canyon
1159  Lance Waddles             =  +0.57      231  |   +1.51  313 |   -0.93 2666 |   -1.71 1717 |  Campbell
1160  Eric Michaels             =  +0.57      160  |   +0.03 1589 |   +0.54  942 |   +3.52 1251 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Mookie Cook               =  +0.57      138  |   +0.50 1056 |   +0.07 1506 |   +5.71 1071 |  San Jose St.
1162  Sayon Keita               =  +0.56      137  |   +1.07  552 |   -0.50 2239 |   +7.22  960 |  North Carolina
1163  Malik Shackleford         =  +0.56       75  |   +0.40 1162 |   +0.16 1413 |   -9.16 2334 |  Coppin St.
1164  Jah Hatchett              =  +0.56      170  |   +0.43 1133 |   +0.13 1438 |   +4.96 1130 |  Fairfield
1165  Dwayne Pierce             =  +0.56      203  |   +0.57  983 |   -0.01 1623 |   -3.54 1878 |  Grambling
1166  Noah Cleveland            =  +0.56      132  |   +0.03 1594 |   +0.53  950 |   -0.40 1586 |  Illinois St.
1167  Anthony Nimani            =  +0.56      165  |   -0.00 1628 |   +0.56  916 |   +3.03 1279 |  Cornell
1168  Tristan Gross             =  +0.56      225  |   -0.42 2111 |   +0.97  513 |   -1.42 1694 |  Radford
1169  Erik Makke                =  +0.56      133  |   +0.98  626 |   -0.43 2153 |   +4.76 1148 |  SFA
1170  Robert Vaihola            =  +0.55      215  |   +0.47 1080 |   +0.08 1493 |   +7.22  958 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Jordan Smith Jr           =  +0.55      172  |   +0.90  685 |   -0.35 2081 |   +6.68  988 |  Arkansas
1172  Kiyan Anthony             =  +0.55      162  |   +0.39 1178 |   +0.16 1418 |   +6.89  979 |  Syracuse
1173  Colin White               =  +0.55       93  |   +0.21 1397 |   +0.34 1174 |   +6.57 1002 |  Akron
1174  Je'Shawn Stevenson        =  +0.55      235  |   +0.86  729 |   -0.32 2038 |   +0.90 1471 |  North Texas
1175  Charles Johnston          =  +0.54      188  |   +1.81  190 |   -1.27 2894 |   +6.73  985 |  Furman
1176  Marqus Marion             =  +0.54      160  |   -0.18 1833 |   +0.72  740 |   -0.02 1556 |  ETSU
1177  Massamba Diop             =  +0.54      155  |   +0.65  918 |   -0.11 1759 |   +9.25  818 |  Gonzaga
1178  Yoav Berman               =  +0.54      208  |   +0.59  966 |   -0.05 1679 |   +5.65 1079 |  Duquesne
1179  Jackson Rasmussen         =  +0.54       76  |   +0.22 1380 |   +0.32 1200 |  +18.44  285 |  Oregon St.
1180  Kaden Johnson             =  +0.54      124  |   -0.10 1733 |   +0.64  819 |   +2.59 1316 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Hudson Franz              =  +0.54      255  |   +0.14 1462 |   +0.40 1100 |   -1.57 1706 |  Maine
1182  Anthony Isaac Jr.         =  +0.54      134  |   +0.05 1572 |   +0.49  992 |   +1.17 1455 |  Purdue Fort Wayne
1183  Jean Lafleur              =  +0.54       82  |   +0.32 1270 |   +0.21 1341 |  -12.19 2535 |  ULM
1184  Brad Longcor III          =  +0.54      220  |   +0.57  991 |   -0.03 1654 |   +6.41 1013 |  Santa Clara
1185  Dylan Ducommun            =  +0.53      152  |   +0.05 1567 |   +0.49  996 |   -4.76 1969 |  Buffalo
1186  Cayden Vasko              =  +0.53       61  |   +0.26 1329 |   +0.27 1274 |  +11.86  643 |  UCF
1187  Jalen Wilson              =  +0.53      124  |   -0.60 2288 |   +1.13  402 |   -1.27 1679 |  UNI
1188  Will McClendon            =  +0.53      141  |   +0.60  965 |   -0.07 1706 |   +3.91 1225 |  Pepperdine
1189  Madden Collins            =  +0.52      236  |   +1.34  393 |   -0.82 2565 |   +2.73 1303 |  American
1190  David Fuchs               =  +0.52      138  |   +0.44 1115 |   +0.08 1498 |   +5.76 1064 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Milan Momcilovic          =  +0.52      232  |   +0.86  730 |   -0.34 2057 |   +2.76 1301 |  Kentucky
1192  Joson Sanon               =  +0.52      130  |   +0.82  770 |   -0.29 2010 |   +9.65  792 |  West Virginia
1193  Andrew Osasuyi            =  +0.52       83  |   -0.25 1909 |   +0.77  695 |   +9.20  823 |  Georgia
1194  Douglas Langford          =  +0.52      130  |   -0.04 1675 |   +0.56  917 |   +9.88  775 |  Columbia
1195  Michael Parrotta          =  +0.52       90  |   -0.12 1768 |   +0.64  823 |   +1.78 1394 |  Quinnipiac
1196  Hudson Mayes              =  +0.52      179  |   +1.41  360 |   -0.89 2620 |   +9.32  814 |  New Mexico
1197  Isaiah Malone             =  +0.52      160  |   +0.97  638 |   -0.45 2181 |   +3.11 1271 |  UCF
1198  Chase Walker              =  +0.52      113  |   +1.75  213 |   -1.23 2872 |   +0.70 1486 |  Illinois St.
1199  Diego Garavaglia          =  +0.52       80  |   +0.67  898 |   -0.15 1818 |  +14.05  502 |  Rutgers
1200  Petar Majstorovic         =  +0.52      172  |   +1.00  608 |   -0.49 2220 |   +2.64 1312 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  LeJuan Watts              =  +0.51      197  |   +0.74  839 |   -0.23 1912 |   +7.85  921 |  Washington
1202  Andrew Ball               =  +0.51      126  |   +0.43 1127 |   +0.08 1497 |   +4.13 1198 |  Richmond
1203  Kylan Howze               =  +0.51      137  |   -0.12 1760 |   +0.63  837 |   +5.91 1058 |  Old Dominion
1204  Abdullah Ahmed            =  +0.51      111  |   -1.33 2917 |   +1.84  116 |   +6.42 1012 |  Massachusetts
1205  Tama Isaac                =  +0.51      159  |   -0.52 2216 |   +1.02  476 |   -0.25 1570 |  UC Irvine
1206  Cam Miles                 =  +0.51      217  |   +0.80  781 |   -0.30 2014 |   +1.86 1388 |  UNLV
1207  Anton Strelnikov          =  +0.50      114  |   +0.41 1154 |   +0.09 1483 |   +5.24 1107 |  Dartmouth
1208  Harris Reynolds           =  +0.50       66  |   -0.08 1713 |   +0.58  878 |   +7.94  912 |  Clemson
1209  Taj Manning               =  +0.50      105  |   -0.05 1686 |   +0.55  932 |  +10.67  715 |  Iowa St.
1210  Bryson Lucas              =  +0.50      214  |   +1.96  156 |   -1.46 2985 |   -2.25 1767 |  FGCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Taye Moore                =  +0.50      119  |   -0.69 2395 |   +1.19  358 |   +0.65 1489 |  Western Ill.
1212  Dontae Russo-Nance        =  +0.49       73  |   +0.13 1473 |   +0.36 1143 |  +10.63  720 |  Pepperdine
1213  Nigel James Jr.           =  +0.49      204  |   -1.71 3061 |   +2.20   51 |   +8.05  906 |  Marquette
1214  Jacob Patrick             =  +0.49       62  |   +0.80  790 |   -0.31 2025 |  +12.40  600 |  SMU
1215  Dominic Pangonis          =  +0.49      111  |   +0.73  844 |   -0.24 1936 |  +11.55  656 |  Wright St.
1216  Julian Adigun             =  +0.49       68  |   +0.03 1586 |   +0.45 1034 |   -0.64 1614 |  Harvard
1217  Derrion Reid              =  +0.49      190  |   +0.30 1291 |   +0.18 1381 |   +9.11  832 |  Oklahoma
1218  Chris Mubiru              =  +0.49      103  |   +0.34 1246 |   +0.15 1424 |   +8.15  899 |  Houston Christian
1219  Isaiah Henry              =  +0.48      215  |   +0.79  798 |   -0.30 2021 |   -8.06 2240 |  Queens (NC)
1220  Eric Acker                =  +0.48      244  |   -0.01 1639 |   +0.49  991 |   -7.03 2152 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Jaylen Smith              =  +0.48      234  |   +0.61  957 |   -0.13 1787 |   +1.49 1426 |  Kansas City
1222  Rashaad Davis             =  +0.48      179  |   +0.67  902 |   -0.19 1866 |   -9.48 2364 |  Southern Utah
1223  Imanuel Zorgvol           =  +0.48      116  |   -0.18 1831 |   +0.66  796 |   -0.67 1620 |  Hofstra
1224  Brendan Coyle             =  +0.48      249  |   +0.81  774 |   -0.33 2052 |   +1.31 1443 |  Siena
1225  Adrian Shackleton         =  +0.48      160  |   +0.09 1524 |   +0.39 1108 |   +0.31 1523 |  Tarleton St.
1226  Oliver Junker             =  +0.48       67  |   +0.09 1520 |   +0.39 1110 |   -0.53 1605 |  North Dakota St.
1227  Myles Rigsby              =  +0.48      203  |   -0.87 2595 |   +1.35  273 |   +5.53 1085 |  Tulsa
1228  Al Amadou                 =  +0.48       79  |   +1.09  543 |   -0.61 2361 |   -8.14 2247 |  Milwaukee
1229  Braylon Wenger            =  +0.48      228  |   -0.08 1712 |   +0.56  920 |   +4.90 1135 |  Louisiana Tech
1230  Will Mortimore            =  +0.48       77  |   +0.63  939 |   -0.16 1823 |   +6.14 1037 |  Col. of Charleston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Brian Harris              =  +0.47       88  |   -0.01 1642 |   +0.49  997 |   -0.92 1648 |  South Carolina St.
1232  EJ Walker                 =  +0.46      122  |   +0.19 1412 |   +0.27 1269 |   -0.33 1576 |  Western Ky.
1233  Terrell Wright            =  +0.46       84  |   +0.25 1344 |   +0.21 1347 |   -0.14 1565 |  UTRGV
1234  Isaiah Sutherland         =  +0.46      141  |   +0.49 1066 |   -0.03 1649 |   -4.67 1962 |  Green Bay
1235  Alex Cotton               =  +0.46      155  |   -0.50 2195 |   +0.96  525 |   +1.56 1419 |  Howard
1236  Foday Sheriff             =  +0.46      125  |   +1.62  259 |   -1.16 2823 |   -5.50 2034 |  Chicago St.
1237  Isaiah Mbeng              =  +0.46      166  |   +0.43 1134 |   +0.03 1567 |   -2.30 1774 |  Elon
1238  Rob Dockery               =  +0.46      142  |   -0.04 1674 |   +0.49  985 |   +4.20 1195 |  La Salle
1239  Karter Knox               =  +0.46      168  |   +0.77  806 |   -0.31 2035 |   +6.10 1040 |  Louisville
1240  Almar Atlason             =  +0.46      146  |   +0.32 1269 |   +0.14 1433 |   +7.89  918 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Boden Williams            =  +0.46      213  |   +0.52 1035 |   -0.07 1702 |   -3.24 1850 |  Oral Roberts
1242  Lucas Toukam              =  +0.46      186  |   +0.07 1539 |   +0.38 1122 |   -7.99 2233 |  Northern Ariz.
1243  Dean Shepherd             =  +0.45       71  |   +0.76  815 |   -0.31 2028 |   +0.57 1497 |  Delaware St.
1244  Kelvin Odih               =  +0.45      133  |   -0.31 1981 |   +0.76  707 |   +4.23 1192 |  Fordham
1245  Augustus Gerhart          =  +0.45      171  |   -0.02 1654 |   +0.47 1016 |   +2.84 1298 |  Penn
1246  Shane Blakeney            =  +0.45      108  |   +0.38 1190 |   +0.07 1514 |  +13.66  527 |  South Carolina
1247  Luke Laczkowski           =  +0.45       74  |   +0.09 1519 |   +0.35 1151 |   +7.10  965 |  Saint Louis
1248  Will James, Jr.           =  +0.44      152  |   -0.53 2222 |   +0.97  519 |   +0.27 1530 |  Toledo
1249  Jack Graham               =  +0.43      205  |   +0.01 1618 |   +0.43 1069 |   -0.77 1635 |  Marist
1250  Malachi Richmond          =  +0.43      112  |   +0.25 1342 |   +0.18 1388 |   -9.18 2337 |  Eastern Wash.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Francis Chukwudebelu      =  +0.43       76  |   -0.13 1774 |   +0.55  924 |   +6.33 1023 |  Santa Clara
1252  Darius Washington III     =  +0.43      183  |   -0.04 1682 |   +0.47 1019 |   -4.58 1956 |  Coastal Carolina
1253  Keelan Steele             =  +0.43       65  |   +0.68  886 |   -0.26 1960 |   +1.13 1457 |  Mercer
1254  Evan Boisdur              =  +0.42      142  |   +0.56  996 |   -0.13 1793 |   -2.38 1780 |  Abilene Christian
1255  Kanye Clary               =  +0.42       89  |   +0.07 1546 |   +0.35 1152 |   +3.50 1253 |  Oklahoma St.
1256  Jordan Pyke               =  +0.42      218  |   +0.82  760 |   -0.40 2124 |   +6.29 1025 |  Arkansas St.
1257  RJ Jones                  =  +0.42       79  |   +0.15 1457 |   +0.27 1270 |   +2.19 1358 |  Washington St.
1258  Kany Musungay Tchanda     =  +0.42      125  |   +0.93  675 |   -0.51 2250 |   -3.06 1842 |  Longwood
1259  Evan Sterck               =  +0.42      120  |   -0.07 1709 |   +0.49  993 |   -7.67 2209 |  Jacksonville
1260  Chris Morgan              =  +0.42      105  |   +0.71  865 |   -0.29 2009 |   +2.29 1348 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Colin Hardrick            =  +0.42      143  |   +0.54 1017 |   -0.12 1777 |   +1.37 1437 |  NIU
1262  Jason Clarke Jr.          =  +0.42      118  |   +0.60  960 |   -0.19 1868 |   +1.90 1385 |  IU Indy
1263  Marcus McDonald           =  +0.42      109  |   +0.50 1050 |   -0.09 1733 |   -7.38 2180 |  LSU New Orleans
1264  Ayden Johnson             =  +0.42      198  |   +0.14 1469 |   +0.28 1263 |   -1.71 1718 |  Merrimack
1265  Derrick Green             =  +0.41      123  |   -0.80 2529 |   +1.22  343 |   -3.59 1882 |  Coastal Carolina
1266  Nick Townsend             =  +0.41      282  |   +0.65  924 |   -0.23 1926 |   +7.70  928 |  Stanford
1267  Cam McDaniels             =  +0.41      140  |   +0.06 1556 |   +0.35 1153 |  +13.74  519 |  UTEP
1268  Jermaine Washington       =  +0.41      193  |   +0.35 1223 |   +0.06 1532 |   -2.94 1828 |  New Mexico St.
1269  Blake Forrest             =  +0.41      153  |   +0.06 1554 |   +0.35 1161 |   -0.15 1566 |  Colgate
1270  Tyler Lundblade           =  +0.41      162  |   -1.18 2823 |   +1.59  189 |  +10.99  696 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Camden Cerese             =  +0.41       64  |   -0.49 2189 |   +0.90  584 |   +0.52 1504 |  Southern Miss.
1272  Ousseynou Sambe           =  +0.41       94  |   -0.24 1906 |   +0.65  807 |   +2.68 1309 |  UT Martin
1273  AT Manyuon                =  +0.41       99  |   -0.43 2119 |   +0.83  640 |  -10.07 2408 |  Jackson St.
1274  Krisnan-Cole Ioane        =  +0.40       83  |   -0.20 1852 |   +0.60  864 |   -8.24 2255 |  UIW
1275  Trey Miller               =  +0.40      102  |   -0.03 1664 |   +0.43 1065 |   -6.58 2117 |  Alabama St.
1276  Kris Keinys               =  +0.40       88  |   +0.21 1398 |   +0.19 1374 |   +7.30  952 |  Houston Christian
1277  Jasiah Jervis             =  +0.40      181  |   -0.30 1969 |   +0.70  759 |  +11.27  681 |  Michigan St.
1278  Alonzo Clawson-Smith      =  +0.40      146  |   +0.55 1002 |   -0.15 1816 |   -4.49 1949 |  Southeast Mo. St.
1279  KC Ibekwe                 =  +0.40      122  |   -0.58 2265 |   +0.98  510 |   -4.93 1987 |  Portland St.
1280  Trevon Lewis              =  +0.39       71  |   +0.09 1523 |   +0.30 1227 |  -12.96 2581 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Ty Robinson               =  +0.39      149  |   +0.24 1363 |   +0.16 1419 |   -2.66 1810 |  Central Ark.
1282  Julius Thedford           =  +0.39      139  |   +0.54 1009 |   -0.15 1815 |   +2.98 1286 |  Memphis
1283  Tyler Mason               =  +0.39      142  |   -0.26 1924 |   +0.65  809 |   -6.50 2109 |  N.C. Central
1284  Johan Munch               =  +0.39      124  |   +0.08 1536 |   +0.31 1214 |   +9.19  824 |  SMU
1285  Ace Buckner               =  +0.39      252  |   +1.71  228 |   -1.33 2924 |   +3.89 1227 |  Clemson
1286  Markus Maxwell-Grimes     =  +0.39       84  |   +0.63  943 |   -0.24 1934 |   -2.97 1832 |  Mercyhurst
1287  Cian Medley               =  +0.39      242  |   -0.75 2472 |   +1.14  392 |   +4.13 1200 |  East Carolina
1288  Eren Banks                =  +0.38      178  |   +0.29 1308 |   +0.09 1479 |   +0.00 1552 |  App State
1289  Jeff Nwankwo              =  +0.38      195  |   +0.01 1620 |   +0.38 1126 |   -3.28 1852 |  Youngstown St.
1290  Roor Akhuar               =  +0.38      132  |   -0.61 2300 |   +0.99  499 |   +5.42 1094 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Donovan Williams Jr.      =  +0.38       89  |   +1.06  554 |   -0.68 2418 |  +10.81  704 |  Georgia
1292  Jaden Johnson             =  +0.38      164  |   +1.90  166 |   -1.52 3002 |   -0.84 1639 |  La Salle
1293  Jaion Pitt                =  +0.38      205  |   +0.35 1234 |   +0.03 1566 |   +6.70  986 |  Pacific
1294  Tristan Burth             =  +0.38      128  |   -0.78 2498 |   +1.16  378 |   -1.98 1741 |  New Haven
1295  Jarne Elouna Eyenga       =  +0.38      118  |   +1.12  515 |   -0.74 2491 |   -0.19 1567 |  Rice
1296  Saliou Niang              =  +0.38      209  |   +0.49 1068 |   -0.11 1765 |  +14.90  451 |  LSU
1297  Arrinten Page             =  +0.38      117  |   -0.25 1912 |   +0.63  836 |   +5.18 1114 |  Providence
1298  Preston Turner            =  +0.38      131  |   -1.49 2990 |   +1.87  110 |   +1.71 1400 |  UTSA
1299  Federico Grani            =  +0.38       89  |   -0.03 1660 |   +0.40 1093 |  +12.37  602 |  New Mexico
1300  Xavier Brown              =  +0.38       67  |   +0.04 1578 |   +0.34 1181 |   +7.23  956 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Dillon Watt               =  +0.37      183  |   +0.42 1150 |   -0.04 1665 |   -1.48 1699 |  Army West Point
1302  Morris Ugusuk             =  +0.37      139  |   +1.34  394 |   -0.96 2693 |   +1.98 1377 |  Stony Brook
1303  Isaiah Williams           =  +0.37      111  |   -0.16 1811 |   +0.54  946 |   +7.12  964 |  Wright St.
1304  Jaxson Bell               =  +0.37       66  |   -0.07 1705 |   +0.44 1049 |   +6.12 1039 |  Furman
1305  CJ Luster                 =  +0.37      198  |   +1.22  464 |   -0.85 2594 |   +5.81 1063 |  UNCW
1306  Emondrek Erkins-Ford      =  +0.37      122  |   +0.37 1197 |   -0.00 1613 |   -1.01 1657 |  Western Ky.
1307  Ronald Jessamy            =  +0.36       97  |   -0.04 1681 |   +0.41 1087 |  +16.85  357 |  Texas St.
1308  Jed Miller                =  +0.36      149  |   +0.25 1338 |   +0.11 1466 |   -1.07 1660 |  Montana St.
1309  Kaden Magwood             =  +0.36       73  |   -0.27 1937 |   +0.62  839 |   +8.73  859 |  Murray St.
1310  Cole Certa                =  +0.36      243  |   +0.75  829 |   -0.39 2116 |   +4.13 1199 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Matai Baptiste            =  +0.35      129  |   +0.40 1164 |   -0.05 1669 |   +4.00 1213 |  Boston U.
1312  Maki Johnson              =  +0.35      141  |   +1.01  604 |   -0.66 2400 |   +2.55 1318 |  ETSU
1313  Rylie Marshall            =  +0.35       82  |   -0.24 1899 |   +0.59  872 |   -2.44 1789 |  Central Ark.
1314  Caden Pierce              =  +0.35      167  |   -0.26 1930 |   +0.61  853 |   +6.65  992 |  Purdue
1315  Nehemiah Lawrence         =  +0.35      103  |   -0.73 2436 |   +1.08  444 |   -8.54 2285 |  Hampton
1316  Turk Brown                =  +0.35      161  |   +1.33  397 |   -0.98 2716 |   -2.72 1812 |  FGCU
1317  Christophe Pare           =  +0.34       82  |   -0.51 2211 |   +0.86  616 |   -8.31 2265 |  UIW
1318  Malachi Johnson           =  +0.34      166  |   -0.40 2088 |   +0.74  722 |   -8.67 2295 |  Idaho St.
1319  Tom Stoiber               =  +0.34       61  |   -0.73 2445 |   +1.08  445 |   +9.62  795 |  Davidson
1320  Tahlan Pettway            =  +0.34      229  |   +1.84  183 |   -1.50 2996 |   +5.59 1083 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Khani Rooths              =  +0.34      156  |   +0.05 1568 |   +0.29 1243 |   +7.55  938 |  Oklahoma
1322  Rashaud Marshall          =  +0.34      115  |   -0.20 1863 |   +0.54  937 |   -0.68 1622 |  Austin Peay
1323  Evan Chatman              =  +0.34      133  |   -1.38 2938 |   +1.72  146 |  +10.66  716 |  Baylor
1324  Jadis Jones               =  +0.34       91  |   -0.31 1973 |   +0.64  820 |  +10.66  718 |  Southern California
1325  Martay Barnes             =  +0.33       97  |   +0.38 1191 |   -0.05 1668 |  +16.70  364 |  Florida St.
1326  Chace Holley              =  +0.33      124  |   +0.20 1403 |   +0.13 1447 |   +7.93  913 |  San Diego
1327  Rashad King               =  +0.33      289  |   +0.49 1069 |   -0.16 1821 |   -5.06 1999 |  Northeastern
1328  Tylis Jordan              =  +0.33      265  |   +1.32  410 |   -0.98 2717 |   +9.53  800 |  Georgia Tech
1329  Luke Gray                 =  +0.33      170  |   +0.22 1382 |   +0.11 1461 |   -2.95 1829 |  Oral Roberts
1330  Bilal Abdur-Rahman        =  +0.33      102  |   -0.38 2061 |   +0.71  757 |   +2.74 1302 |  Alabama A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Tony Williams             =  +0.33      172  |   -0.05 1685 |   +0.37 1129 |   +4.42 1172 |  Fairfield
1332  Semetri (TT) Carr         =  +0.33      133  |   +0.44 1112 |   -0.12 1772 |   +8.07  905 |  California
1333  Jaylen Benard             =  +0.32      224  |   +0.24 1357 |   +0.08 1495 |   -0.89 1643 |  Longwood
1334  Kaan Onat                 =  +0.32      143  |   -0.02 1652 |   +0.34 1169 |   +2.85 1297 |  UT Martin
1335  Damarion Bonds            =  +0.32      123  |   +0.42 1141 |   -0.10 1746 |   -8.51 2282 |  Alabama St.
1336  Cam Scott                 =  +0.32      210  |   +1.63  255 |   -1.31 2918 |   -0.03 1557 |  Temple
1337  Madison Durr              =  +0.32      165  |   +0.21 1390 |   +0.11 1462 |  -10.18 2413 |  Monmouth
1338  Caden Bell                =  +0.32       96  |   -0.20 1860 |   +0.52  960 |   -2.11 1754 |  UTRGV
1339  Alex Egbuonu              =  +0.32       79  |   +0.34 1244 |   -0.02 1637 |  +11.47  663 |  Marquette
1340  Rory Hawke                =  +0.32       92  |   +1.05  561 |   -0.74 2484 |  +13.40  542 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Kenyon DeMuynck           =  +0.32      153  |   +0.23 1371 |   +0.09 1491 |   -8.92 2321 |  Idaho St.
1342  Josiah Cunningham         =  +0.32      129  |   +0.21 1392 |   +0.11 1469 |   +9.72  784 |  Columbia
1343  Jorke Aav                 =  +0.32      106  |   -0.62 2314 |   +0.93  546 |   -0.35 1579 |  Longwood
1344  Aidan McDowell            =  +0.31      191  |   -0.11 1756 |   +0.42 1071 |   -6.04 2072 |  Sam Houston
1345  Josh Pickett              =  +0.31      173  |   -0.72 2424 |   +1.03  472 |   -4.84 1979 |  LIU
1346  Baye Fall                 =  +0.31      101  |   -0.06 1696 |   +0.37 1134 |   +4.79 1141 |  Fresno St.
1347  Kyle Jorgensen            =  +0.31      195  |   +0.26 1332 |   +0.05 1547 |   +1.81 1393 |  Colorado St.
1348  Mitchell Taylor           =  +0.31      102  |   -0.70 2400 |   +1.00  490 |   -2.31 1775 |  South Carolina St.
1349  Dean Hogans               =  +0.31       97  |   +0.31 1285 |   +0.00 1610 |   +1.64 1407 |  American
1350  Jhett Carter              =  +0.31      141  |   +1.66  245 |   -1.36 2935 |   -0.57 1608 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Keoni Sacco               =  +0.31       69  |   +1.00  610 |   -0.70 2446 |   +7.68  930 |  Saint Joseph's
1352  Lathan Sommerville        =  +0.31      112  |   +0.34 1247 |   -0.03 1658 |   +6.09 1041 |  Washington
1353  Carter Hopoi              =  +0.31      183  |   +0.04 1577 |   +0.27 1277 |   +4.65 1156 |  Valparaiso
1354  Abdramane Siby            =  +0.31       91  |   +0.64  931 |   -0.33 2053 |  +10.79  705 |  Syracuse
1355  Del Jones                 =  +0.31       97  |   -0.90 2615 |   +1.20  348 |   +9.04  838 |  Seton Hall
1356  Eric Parnell              =  +0.30      108  |   +0.75  830 |   -0.44 2178 |   +4.66 1155 |  Georgia St.
1357  Harrison Beauchamp        =  +0.30      100  |   +0.88  707 |   -0.57 2323 |   -5.52 2036 |  Central Ark.
1358  Matija Samar              =  +0.30      131  |   +0.80  784 |   -0.50 2235 |   +3.09 1274 |  Kansas City
1359  Carl Daughtery Jr.        =  +0.30      174  |   +0.33 1263 |   -0.02 1643 |   +1.65 1406 |  Kansas City
1360  Josiah Sanders            =  +0.30      198  |   -0.79 2508 |   +1.09  435 |   +1.22 1451 |  Colorado


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Sheridan Sharp            =  +0.30      201  |   -0.80 2528 |   +1.10  418 |   -7.56 2201 |  Nicholls
1362  Yvens Paul                =  +0.29      100  |   -0.60 2282 |   +0.89  595 |   -2.41 1784 |  Eastern Ky.
1363  Mikehi Williams           =  +0.29      121  |   +0.00 1625 |   +0.29 1249 |   +2.15 1363 |  Cornell
1364  Hank Alvey                =  +0.29      219  |   +0.44 1119 |   -0.15 1811 |   -0.90 1645 |  Lehigh
1365  Brian Amuneke             =  +0.29      219  |   +1.56  284 |   -1.27 2899 |   +2.31 1347 |  Fresno St.
1366  Marvin McGhee IV          =  +0.29      101  |   +1.22  467 |   -0.93 2663 |  +11.12  690 |  UC Santa Barbara
1367  Jimmie Williams           =  +0.29      152  |   +0.16 1450 |   +0.12 1453 |   +8.65  868 |  Ohio St.
1368  Adam Harakow              =  +0.28      120  |   -0.59 2272 |   +0.87  603 |   +6.66  991 |  Western Mich.
1369  Erich Harding             =  +0.28      132  |   -0.88 2600 |   +1.17  371 |   +3.67 1244 |  Marshall
1370  Dellquan Warren           =  +0.28      108  |   +0.81  773 |   -0.53 2279 |   -1.30 1680 |  McNeese


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Jurian Dixon              =  +0.28       63  |   +0.58  981 |   -0.30 2013 |  +16.30  383 |  Virginia
1372  Bryce Quinet              =  +0.28      219  |   +0.40 1166 |   -0.12 1774 |   -2.52 1797 |  Evansville
1373  Mathieu Grujicic          =  +0.28      215  |   +0.26 1334 |   +0.02 1583 |   -2.09 1753 |  Radford
1374  Deke Cooper Jr            =  +0.28       90  |   +0.43 1121 |   -0.16 1826 |   +3.31 1258 |  Army West Point
1375  JaVaughn Hannah           =  +0.27      248  |   +0.95  656 |   -0.67 2413 |   +5.12 1118 |  San Jose St.
1376  Stefan Marjanovic         =  +0.27       64  |   -0.32 1986 |   +0.59  869 |   -6.73 2131 |  Monmouth
1377  Victory Onuetu            =  +0.27       88  |   -1.09 2761 |   +1.36  270 |   +9.78  783 |  Wisconsin
1378  Collin O'Connor           =  +0.27      122  |   +0.18 1422 |   +0.09 1488 |   +1.71 1399 |  Stony Brook
1379  Jahki Gupton              =  +0.27       84  |   +1.86  178 |   -1.59 3030 |   -8.02 2236 |  Norfolk St.
1380  Mikah Ballew              =  +0.27      134  |   +0.53 1033 |   -0.26 1961 |   -4.13 1922 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Alon Michaeli             =  +0.27      115  |   -0.46 2158 |   +0.72  738 |   +1.70 1401 |  Saint Louis
1382  Jasiah Cannady            =  +0.26      192  |   -0.81 2535 |   +1.06  452 |   +2.70 1305 |  UMass Lowell
1383  Wyatt DeGraaf             =  +0.26       79  |   -0.33 2010 |   +0.59  870 |   +2.55 1319 |  Brown
1384  Vladimir Khryapa          =  +0.26       64  |   -0.06 1703 |   +0.32 1199 |   +2.51 1324 |  UT Martin
1385  Ross Candelino            =  +0.26      261  |   +1.14  508 |   -0.88 2612 |   +1.74 1397 |  Fresno St.
1386  Kai Rogers                =  +0.25       95  |   +0.12 1482 |   +0.13 1443 |   +6.59  997 |  Oklahoma
1387  Roi Behar                 =  +0.25      210  |   -0.20 1854 |   +0.45 1039 |   -2.86 1825 |  Bryant
1388  Triston Wilson            =  +0.25      194  |   +1.02  601 |   -0.76 2507 |   -7.36 2178 |  Presbyterian
1389  Cole Cloer                =  +0.25      170  |   -0.16 1805 |   +0.41 1084 |   +7.68  931 |  Alabama
1390  Ponce James               =  +0.25      178  |   -1.05 2727 |   +1.30  293 |   +2.94 1294 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Sean Cusano               =  +0.25      100  |   +0.88  702 |   -0.63 2380 |   +4.07 1207 |  Chattanooga
1392  Devin Williams            =  +0.25      138  |   +0.59  969 |   -0.34 2063 |   +4.08 1206 |  Seton Hall
1393  Bailey Nunn               =  +0.25      111  |   +0.00 1623 |   +0.24 1307 |   +2.42 1337 |  Cal St. Fullerton
1394  Milhan Charles            =  +0.25      104  |   +0.31 1283 |   -0.06 1693 |   +4.10 1203 |  Fla. Atlantic
1395  Alex Atkinson             =  +0.25      129  |   -1.31 2901 |   +1.55  200 |   +5.07 1122 |  Towson
1396  Liutauras Lelevicius      =  +0.24      200  |   +0.90  686 |   -0.66 2406 |   +4.15 1196 |  Clemson
1397  Orlando Lovejoy           =  +0.24      206  |   +0.12 1491 |   +0.13 1450 |   -5.16 2006 |  Green Bay
1398  Jaziah Harper             =  +0.24       79  |   +0.42 1145 |   -0.18 1855 |   -5.22 2010 |  North Dakota St.
1399  Olivier Rioux             =  +0.24      110  |   -0.31 1976 |   +0.55  928 |   -0.38 1582 |  UC Irvine
1400  Levi Ball                 =  +0.24      154  |   -0.03 1661 |   +0.26 1278 |   +2.62 1313 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Tre Powell                =  +0.23       86  |   +0.90  690 |   -0.66 2408 |   -8.61 2293 |  Alabama St.
1402  Cam Thrower               =  +0.23      118  |   +0.31 1284 |   -0.07 1715 |   -3.47 1869 |  Elon
1403  Michael Belle             =  +0.23      113  |   +0.45 1098 |   -0.22 1903 |   +3.53 1250 |  VCU
1404  Brycen Blaine             =  +0.23      218  |   -1.29 2893 |   +1.53  209 |   +3.83 1229 |  East Carolina
1405  Jaden Jackson             =  +0.23      245  |   +0.48 1072 |   -0.25 1943 |   +2.65 1311 |  Georgia St.
1406  Kaseem Watson             =  +0.23      223  |   -0.85 2572 |   +1.08  441 |   +4.12 1202 |  East Carolina
1407  Jabez Jenkins             =  +0.23      136  |   -0.06 1691 |   +0.29 1250 |   +1.50 1425 |  Belmont
1408  Tyler Jackson             =  +0.23       63  |   +0.48 1074 |   -0.25 1945 |   -9.58 2374 |  Hampton
1409  Nolan Winter              =  +0.23      173  |   +0.33 1256 |   -0.10 1753 |   +9.16  827 |  Wisconsin
1410  Kalen Garry               =  +0.23       73  |   -0.72 2430 |   +0.95  535 |   +1.10 1461 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Cauã Pacheco              =  +0.22      181  |   -0.20 1856 |   +0.42 1073 |   -3.50 1872 |  Troy
1412  Cade Kelderman            =  +0.22      224  |   -0.02 1648 |   +0.24 1306 |   +0.57 1496 |  South Dakota
1413  Cooper Noard              =  +0.22      181  |   +0.71  859 |   -0.49 2225 |   +0.55 1499 |  Samford
1414  Jeremiah Cherry           =  +0.22      198  |   +1.04  581 |   -0.81 2559 |   +6.58 1001 |  San Diego St.
1415  Aliou Maiga               =  +0.22       78  |   +0.38 1193 |   -0.16 1822 |   +6.07 1043 |  Arkansas St.
1416  Dallis Dillard            =  +0.22      132  |   +0.53 1020 |   -0.32 2039 |   -0.91 1647 |  Temple
1417  Justus McNair             =  +0.22      151  |   -0.03 1666 |   +0.25 1303 |   +3.07 1275 |  Valparaiso
1418  Korbin Dixon              =  +0.22       68  |   -0.56 2255 |   +0.78  685 |   -1.13 1666 |  Elon
1419  Simeon Wilcher            =  +0.21      176  |   -0.37 2045 |   +0.58  882 |   +6.39 1016 |  Seton Hall
1420  Jaden Slaughter           =  +0.21      124  |   +0.45 1105 |   -0.23 1923 |   -2.13 1755 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Tyler Wagner              =  +0.21       88  |   -0.35 2031 |   +0.57  903 |   +0.52 1503 |  North Dakota
1422  Bryce Cofield             =  +0.21      197  |   -0.00 1633 |   +0.22 1337 |   +2.49 1329 |  CSU Bakersfield
1423  Devyn Martin              =  +0.21       92  |   -0.22 1878 |   +0.43 1070 |   -1.38 1690 |  Lipscomb
1424  Karl Poom                 =  +0.21      128  |   +0.95  652 |   -0.74 2492 |   -4.94 1989 |  North Dakota St.
1425  Andre Mills               =  +0.21      166  |   +0.26 1335 |   -0.05 1682 |   +5.25 1105 |  Maryland
1426  Trey Williams Jr          =  +0.21       98  |   -0.17 1824 |   +0.38 1127 |   +4.49 1167 |  Missouri St.
1427  Malik Mack                =  +0.21      243  |   +0.20 1406 |   +0.00 1604 |   +3.12 1268 |  Providence
1428  Aaron Clark               =  +0.21      172  |   +0.48 1073 |   -0.27 1976 |   -1.80 1730 |  Little Rock
1429  Corey Chest               =  +0.20       62  |   +0.23 1368 |   -0.03 1647 |   -2.39 1783 |  McNeese
1430  Dontrez Williams          =  +0.20      171  |   +0.20 1409 |   +0.00 1605 |   +1.34 1440 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Omer Mayer                =  +0.20      106  |   -0.86 2583 |   +1.06  454 |   +6.40 1015 |  Purdue
1432  Isaiah Walter             =  +0.20      191  |   -0.28 1947 |   +0.47 1013 |   +2.10 1368 |  UMass Lowell
1433  KJ Martin Jr.             =  +0.20      161  |   +1.08  545 |   -0.88 2618 |   +4.88 1136 |  San Jose St.
1434  Paul Jones III            =  +0.19      161  |   +0.10 1503 |   +0.09 1486 |   +4.77 1143 |  James Madison
1435  Peyton Smith              =  +0.19      124  |   -0.67 2371 |   +0.86  609 |   +3.81 1232 |  Fairfield
1436  Austin Williford          =  +0.19      191  |   -0.64 2331 |   +0.83  644 |   +5.66 1078 |  Saint Joseph's
1437  James O'Donnell           =  +0.19       99  |   -0.14 1786 |   +0.33 1192 |   -2.00 1743 |  Portland
1438  Logan Duncomb             =  +0.19      211  |   +1.56  285 |   -1.37 2940 |  +12.72  575 |  Notre Dame
1439  Blake Buchanan            =  +0.18      134  |   -1.08 2752 |   +1.26  319 |   +7.41  944 |  Iowa St.
1440  Elijah Duval              =  +0.18      142  |   +0.34 1240 |   -0.16 1824 |   +3.02 1281 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Chuck Love III            =  +0.18      132  |   -0.32 1992 |   +0.50  977 |   -3.35 1859 |  Austin Peay
1442  Camarion Bead             =  +0.18       61  |   +0.25 1348 |   -0.07 1701 |   -4.45 1946 |  Central Ark.
1443  JRob Croy                 =  +0.18      137  |   +0.65  916 |   -0.47 2202 |  +13.28  553 |  Arizona St.
1444  Conrad Martinez           =  +0.18      110  |   +0.11 1493 |   +0.07 1515 |   +8.78  856 |  High Point
1445  Peter Da Cruz             =  +0.18       94  |   -0.06 1698 |   +0.24 1308 |   -8.52 2283 |  Hampton
1446  Courtland Muldrew         =  +0.18      103  |   -0.30 1967 |   +0.48 1003 |  +11.94  634 |  Georgia Tech
1447  Elijah Gertrude           =  +0.18      160  |   +0.39 1174 |   -0.22 1895 |  +12.71  576 |  Virginia
1448  Mynor Strong              =  +0.18      251  |   -0.27 1944 |   +0.45 1038 |   -1.56 1703 |  Toledo
1449  Kaden Cooper              =  +0.18      124  |   +0.30 1293 |   -0.12 1784 |   +6.45 1009 |  East Carolina
1450  Devon Pryor               =  +0.18      123  |   -0.15 1804 |   +0.33 1189 |   -1.59 1708 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Mantas Kocanas            =  +0.18      100  |   +0.39 1173 |   -0.22 1899 |   +5.97 1052 |  California
1452  DJ Sandi                  =  +0.17       78  |   -1.00 2684 |   +1.17  366 |   +0.99 1467 |  American
1453  Jahvin Carter             =  +0.17      212  |   +0.68  891 |   -0.51 2247 |   +0.22 1535 |  Middle Tenn.
1454  TJ Nadeau                 =  +0.17      222  |   +0.19 1415 |   -0.02 1634 |   -0.81 1638 |  Tulane
1455  Jarred Hall               =  +0.17       97  |   +0.64  929 |   -0.47 2200 |   +1.03 1465 |  Middle Tenn.
1456  TJ Robinson               =  +0.17      142  |   -0.56 2249 |   +0.72  737 |   -0.84 1640 |  Longwood
1457  Kristian Gonzalez         =  +0.17      135  |   -0.26 1922 |   +0.42 1072 |   -3.80 1901 |  Idaho
1458  Elijah Flowers            =  +0.17       80  |   -0.31 1978 |   +0.48 1007 |   -5.57 2039 |  Holy Cross
1459  Ethan Taylor              =  +0.17       81  |   -0.17 1822 |   +0.34 1179 |  +11.31  678 |  Michigan St.
1460  Nyk Lewis                 =  +0.17      207  |   +0.39 1182 |   -0.22 1907 |   +3.92 1224 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Trevian Carson            =  +0.16       74  |   -0.92 2629 |   +1.08  440 |   +9.44  806 |  Cincinnati
1462  Filip Borovicanin         =  +0.16      213  |   -0.58 2270 |   +0.74  721 |   +6.97  972 |  Xavier
1463  Jaxson Ford               =  +0.16      110  |   -0.88 2598 |   +1.04  466 |   -5.92 2059 |  East Texas A&M
1464  Alex Constanza            =  +0.15      116  |   +0.79  797 |   -0.64 2384 |   +1.82 1390 |  Pepperdine
1465  Tony Duckett              =  +0.15      159  |   +0.17 1442 |   -0.02 1633 |   -1.78 1725 |  UC Riverside
1466  Davaughn Hueitt           =  +0.15       61  |   -0.11 1750 |   +0.26 1283 |   +0.12 1543 |  South Alabama
1467  Oliver Faubert            =  +0.15       63  |   +0.13 1476 |   +0.02 1581 |   -1.27 1678 |  Maine
1468  Mike Evbagharu            =  +0.15      117  |   +0.72  851 |   -0.57 2322 |   -7.20 2164 |  North Ala.
1469  Rykan Woo                 =  +0.15       75  |   -0.05 1684 |   +0.19 1371 |   +1.57 1416 |  Brown
1470  Dylan Rowe                =  +0.15       72  |   +0.51 1047 |   -0.36 2085 |   +4.28 1186 |  Missouri St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Jayden Fort               =  +0.15       70  |   +1.52  305 |   -1.38 2945 |   +2.00 1376 |  Charlotte
1472  Anthony Brown Jr          =  +0.14      124  |   -0.42 2113 |   +0.56  907 |  +17.12  339 |  Vanderbilt
1473  Jalen Kampen              =  +0.14      127  |   +0.76  810 |   -0.62 2366 |   -2.47 1793 |  Central Mich.
1474  Benicio Leons             =  +0.14       87  |   +0.59  970 |   -0.45 2180 |   -8.52 2284 |  Stonehill
1475  Isaiah Chappell           =  +0.14      188  |   +0.06 1551 |   +0.08 1502 |   +3.42 1254 |  UC Davis
1476  Malchiah Marable          =  +0.14       94  |   -0.48 2174 |   +0.62  845 |   -4.27 1930 |  Central Ark.
1477  Shareef Jackson           =  +0.14      200  |   +0.40 1170 |   -0.26 1957 |   -1.50 1700 |  Lafayette
1478  Chase Konieczny           =  +0.14      223  |   +1.43  351 |   -1.30 2915 |   -3.02 1835 |  FGCU
1479  Vasileious Pourlidas      =  +0.13      100  |   +0.33 1253 |   -0.20 1884 |   +4.48 1168 |  N.C. A&T
1480  Louis OKeefe              =  +0.13       92  |   -0.86 2582 |   +1.00  495 |   +0.60 1493 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Sasa Ciani                =  +0.13       78  |   +0.08 1537 |   +0.06 1530 |   -4.50 1950 |  Sacramento St.
1482  Edir Ortiz                =  +0.13      130  |   +0.93  674 |   -0.79 2541 |   -0.05 1560 |  Purdue Fort Wayne
1483  Papa Amadou Kante         =  +0.13      115  |   +0.16 1452 |   -0.02 1642 |   -2.27 1771 |  Little Rock
1484  Leif Moeller              =  +0.13      195  |   -0.12 1770 |   +0.25 1290 |   +9.65  794 |  UTEP
1485  Kyle Waltz                =  +0.13      113  |   +1.03  590 |   -0.90 2631 |   +6.02 1046 |  Miami (OH)
1486  Mikhail Dulkay            =  +0.13       87  |   -0.56 2251 |   +0.69  772 |   -9.44 2357 |  Louisiana
1487  Harry Bates               =  +0.13      104  |   -1.18 2825 |   +1.31  288 |   -8.28 2262 |  Denver
1488  Anthony Parker            =  +0.13      174  |   -0.53 2228 |   +0.66  797 |   -5.95 2062 |  Delaware St.
1489  Moussa Konare             =  +0.13      102  |   -0.48 2181 |   +0.61  859 |   -3.12 1847 |  Western Ky.
1490  Elidjah Savane            =  +0.13      184  |   -0.70 2408 |   +0.83  643 |   +0.01 1550 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Ben Brown                 =  +0.13      108  |   -0.41 2106 |   +0.54  943 |   +4.80 1140 |  Dartmouth
1492  Isaac Celiscar            =  +0.12      188  |   -0.64 2338 |   +0.77  696 |   +8.29  890 |  Baylor
1493  Mateen Rafiq              =  +0.12      154  |   -0.35 2032 |   +0.48 1011 |   +1.26 1447 |  Cornell
1494  Elliot Tulip              =  +0.12       85  |   +0.39 1176 |   -0.27 1973 |   -0.49 1597 |  Southern Miss.
1495  Sam Walters               =  +0.12      140  |   +0.51 1049 |   -0.38 2107 |   -5.06 1998 |  Troy
1496  Cale Barclay              =  +0.12      132  |   +0.46 1087 |   -0.34 2059 |  -10.41 2426 |  Southern Utah
1497  Bruce Branch III          =  +0.12      227  |   -0.32 1991 |   +0.44 1052 |   +9.40  808 |  BYU
1498  Kareem Stagg              =  +0.12      169  |   +1.06  553 |   -0.94 2672 |   +5.44 1093 |  Georgia
1499  Reid Ducharme             =  +0.12      228  |   +0.54 1013 |   -0.42 2145 |   +0.91 1470 |  Siena
1500  Josh Smith                =  +0.11      152  |   +0.41 1158 |   -0.29 2003 |   -6.99 2151 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Ty Pence                  =  +0.11      161  |   -0.60 2280 |   +0.71  752 |   +4.47 1169 |  Akron
1502  Malick Diallo             =  +0.11      114  |   -0.65 2343 |   +0.76  708 |   +0.80 1476 |  Loyola Chicago
1503  Jaiden Glover-Toscano     =  +0.11      212  |   -0.48 2184 |   +0.60  866 |   +6.22 1033 |  Saint Joseph's
1504  Jibbe Sicking             =  +0.11      166  |   -0.54 2237 |   +0.65  800 |   +0.76 1478 |  Kansas City
1505  Ivan Juric                =  +0.11      226  |   +0.18 1429 |   -0.07 1704 |   +7.02  970 |  Penn St.
1506  Afan Trnka                =  +0.11      190  |   -0.10 1739 |   +0.21 1343 |   -7.17 2160 |  Southern Ind.
1507  Jaylen Fenner             =  +0.11      230  |   -0.41 2095 |   +0.51  966 |   +4.01 1211 |  Louisiana Tech
1508  Luka Savanovic            =  +0.11       69  |   +0.63  941 |   -0.52 2263 |   -2.21 1764 |  Campbell
1509  Arturo Dean               =  +0.11      214  |   +0.46 1088 |   -0.35 2080 |   +0.75 1481 |  UCF
1510  Jonas Boulefaa            =  +0.11       88  |   +0.74  836 |   -0.64 2386 |   +9.47  802 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Jace Posey                =  +0.10      128  |   +0.21 1399 |   -0.10 1749 |   -1.61 1712 |  UTRGV
1512  Kam Craft                 =  +0.10      234  |   +0.76  819 |   -0.65 2397 |   +9.72  785 |  Georgia Tech
1513  Jayson Peterson           =  +0.10      133  |   -0.42 2116 |   +0.53  952 |   +0.29 1526 |  UTSA
1514  Hayden Johns              =  +0.10      126  |   -0.09 1719 |   +0.19 1378 |   -1.97 1738 |  Vermont
1515  Justin Johnson            =  +0.09      179  |   -0.73 2446 |   +0.82  645 |   -6.71 2130 |  LIU
1516  Jaylen Alexander          =  +0.09      130  |   -0.83 2555 |   +0.92  565 |   -1.56 1705 |  Kansas St.
1517  Charlie Dimmock           =  +0.09       73  |   +0.17 1441 |   -0.08 1725 |   -7.54 2200 |  Denver
1518  Dallas Hobbs              =  +0.09      184  |   +0.12 1490 |   -0.03 1645 |   -1.35 1686 |  Rice
1519  Davian Williams           =  +0.09      135  |   +0.08 1534 |   +0.01 1595 |  -15.10 2704 |  Prairie View
1520  Tai Turnage               =  +0.09      141  |   +0.47 1077 |   -0.38 2106 |   -2.45 1791 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Riley Jacobs              =  +0.09      199  |   +0.47 1082 |   -0.38 2101 |  -10.63 2443 |  UMBC
1522  Trent Sisley              =  +0.09       87  |   +0.51 1048 |   -0.42 2142 |  +12.48  595 |  Indiana
1523  Assane Diop               =  +0.09      214  |   +0.76  813 |   -0.67 2415 |   +1.68 1402 |  Kansas City
1524  Josiah Shackelford        =  +0.09      187  |   +1.35  388 |   -1.27 2896 |   +2.01 1375 |  Bowling Green
1525  Tiefing Diawara           =  +0.09       79  |   +0.96  641 |   -0.88 2609 |   +7.32  951 |  South Fla.
1526  Tyus Parrish-Tillman      =  +0.09      175  |   -0.68 2384 |   +0.77  698 |   -1.37 1688 |  UC Riverside
1527  Emanuel Richards          =  +0.08      128  |   -0.22 1886 |   +0.31 1220 |   +2.51 1325 |  Eastern Mich.
1528  Gasper Kocevar            =  +0.08       66  |   -0.21 1875 |   +0.30 1237 |   +3.62 1246 |  Howard
1529  Erwann Bussing            =  +0.08      100  |   -0.30 1963 |   +0.38 1120 |   -0.81 1636 |  UAlbany
1530  Avery Thomas II           =  +0.08      146  |   +0.05 1564 |   +0.03 1570 |   +0.27 1529 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Denis Badalau             =  +0.08       85  |   -0.38 2059 |   +0.46 1033 |   +3.31 1259 |  Towson
1532  Brady MacAdams            =  +0.08       85  |   -0.36 2036 |   +0.44 1055 |   -0.50 1600 |  Marist
1533  Mason Lee                 =  +0.08      161  |   +0.35 1233 |   -0.27 1970 |   -3.29 1854 |  North Florida
1534  Krystian Lewis            =  +0.08      274  |   +0.01 1613 |   +0.07 1519 |   -0.21 1568 |  Tulane
1535  Tristian Ford             =  +0.08      243  |   +0.75  821 |   -0.68 2420 |   +2.94 1293 |  Dayton
1536  Benjamin Thornbrue        =  +0.08      145  |   -0.53 2221 |   +0.60  863 |   -2.53 1799 |  Bradley
1537  Jacob Meyer               =  +0.07      240  |   -0.01 1637 |   +0.08 1494 |   +2.20 1357 |  Georgia St.
1538  Leroy Kelly IV            =  +0.07      205  |   -0.68 2383 |   +0.75  713 |   -1.54 1702 |  Tarleton St.
1539  Preston Fowler            =  +0.07      203  |   +1.02  593 |   -0.95 2679 |   +5.39 1096 |  James Madison
1540  Brandon Jennings          =  +0.07      174  |   +1.10  535 |   -1.03 2751 |   +1.97 1379 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  David Wilson              =  +0.07      143  |   -0.12 1773 |   +0.20 1363 |   -6.94 2147 |  SIUE
1542  Terron Garrett            =  +0.07      145  |   +0.42 1138 |   -0.35 2077 |   +3.94 1221 |  Valparaiso
1543  Joshua Skinner            =  +0.07      105  |   -0.81 2534 |   +0.88  602 |   -6.40 2101 |  LIU
1544  Hamoudy Mashhour          =  +0.07      126  |   -0.02 1655 |   +0.09 1481 |  -15.32 2719 |  Oakland
1545  Owen Bronston, Jr.        =  +0.07       85  |   +0.55 1003 |   -0.48 2215 |   -6.02 2068 |  Cleveland St.
1546  Shane Cherry              =  +0.06      140  |   +0.27 1323 |   -0.20 1888 |   -6.21 2088 |  Mercer
1547  Guillaume Grotzinger      =  +0.06      203  |   -0.25 1907 |   +0.31 1216 |   +1.56 1418 |  Loyola Chicago
1548  Mike Williams III         =  +0.06       81  |   -0.79 2506 |   +0.85  626 |   +1.52 1423 |  Tulsa
1549  Ryan Blount               =  +0.06      133  |   -0.34 2015 |   +0.40 1092 |   -0.93 1649 |  Tulane
1550  Oskar Giltay              =  +0.06      101  |   -0.63 2321 |   +0.69  767 |   +4.74 1150 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Will Shaver               =  +0.06      130  |   +0.05 1566 |   +0.01 1593 |   +0.42 1517 |  Samford
1552  Junjie Wang               =  +0.06      163  |   -0.68 2385 |   +0.74  720 |   +3.98 1215 |  Massachusetts
1553  Nedas Raupelis            =  +0.06      128  |   +0.25 1354 |   -0.18 1864 |   +9.27  815 |  Rhode Island
1554  Kenyon Giles              =  +0.06      198  |   +0.46 1085 |   -0.41 2130 |   +5.70 1073 |  Wichita St.
1555  Kevon Vanderhorst         =  +0.06      280  |   -1.19 2832 |   +1.25  327 |   -1.98 1740 |  Iona
1556  Jayce Nathaniel           =  +0.06      140  |   +0.00 1624 |   +0.05 1537 |   +2.22 1354 |  UIC
1557  Jaden Bailes              =  +0.05      124  |   +0.44 1113 |   -0.39 2115 |   +5.45 1092 |  Seattle U
1558  Cam Ryans                 =  +0.05      111  |   +0.04 1583 |   +0.02 1585 |   -4.33 1935 |  Austin Peay
1559  Christopher Parker        =  +0.05      108  |   -1.26 2872 |   +1.31  290 |   -6.23 2092 |  South Carolina St.
1560  Danny Delgardo III        =  +0.05      169  |   -0.83 2556 |   +0.88  598 |   +2.37 1343 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Mikhail Pocknett          =  +0.05      150  |   -0.16 1812 |   +0.21 1348 |  -13.12 2589 |  Gardner-Webb
1562  Caden Powell              =  +0.05      142  |   -0.32 1987 |   +0.37 1137 |   +7.34  948 |  Baylor
1563  Kai Shinholster           =  +0.05       70  |   -0.44 2129 |   +0.48 1004 |   +9.67  788 |  Minnesota
1564  Didier Maleng             =  +0.05       71  |   -0.43 2125 |   +0.48 1005 |   -6.14 2083 |  Southern Ind.
1565  Sebastian Mack            =  +0.05      230  |   +0.58  978 |   -0.54 2282 |   -0.65 1618 |  UNLV
1566  Zyree Collins             =  +0.05      174  |   -0.64 2333 |   +0.69  774 |   -4.15 1923 |  Austin Peay
1567  Jaden Tengan              =  +0.04      186  |   +1.30  419 |   -1.26 2893 |   -7.75 2213 |  Long Beach St.
1568  Kendyl Sanders            =  +0.04       71  |   +0.45 1100 |   -0.41 2135 |   +6.01 1047 |  Mississippi St.
1569  Malachi Palmer            =  +0.04       67  |   -0.31 1970 |   +0.35 1168 |  +11.43  671 |  Minnesota
1570  Jabri Fitzpatrick         =  +0.04      150  |   +0.53 1029 |   -0.49 2222 |   +1.60 1413 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Gavin Headings            =  +0.04       96  |   +0.62  945 |   -0.58 2330 |   -6.08 2075 |  Cleveland St.
1572  Elías Pálsson             =  +0.04       74  |   +0.21 1400 |   -0.17 1838 |  -11.07 2471 |  Detroit Mercy
1573  Kaiden Bailey             =  +0.04       89  |   +0.34 1241 |   -0.30 2020 |  +11.72  647 |  Georgia Tech
1574  Sash Gavalyugov           =  +0.04      227  |   +0.71  866 |   -0.67 2414 |   +4.30 1183 |  Santa Clara
1575  Kent Jackson              =  +0.04      230  |   -0.54 2229 |   +0.57  897 |   -7.46 2195 |  North Florida
1576  Clen David Jacob Moore    =  +0.03      112  |   +0.36 1216 |   -0.32 2042 |   -2.28 1772 |  Merrimack
1577  Zack Davidson             =  +0.03      137  |   +0.05 1569 |   -0.02 1624 |   +2.42 1336 |  Hawaii
1578  Cade Bennett              =  +0.03      111  |   +1.00  611 |   -0.97 2703 |   -8.28 2260 |  Northern Ariz.
1579  Saxton Simley             =  +0.03       95  |   +0.06 1557 |   -0.03 1646 |   +2.14 1365 |  N.C. A&T
1580  Alessandro Perotti        =  +0.03      120  |   -0.44 2135 |   +0.47 1015 |   -3.03 1837 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  O'Marion Harvey           =  +0.03       86  |   +0.22 1381 |   -0.19 1871 |   -8.38 2273 |  Monmouth
1582  Mason Blazer              =  +0.03      134  |   +0.34 1237 |   -0.31 2033 |   +2.69 1306 |  FIU
1583  Jaiden Martin             =  +0.03      108  |   +0.27 1321 |   -0.24 1938 |   +0.07 1547 |  Eastern Mich.
1584  Will Feagles              =  +0.03      105  |   +0.65  915 |   -0.63 2371 |   +2.88 1296 |  William & Mary
1585  Noah Mendy                =  +0.03      147  |   -0.17 1826 |   +0.20 1359 |   +4.27 1188 |  FIU
1586  Josh Harris               =  +0.02      178  |   +0.50 1054 |   -0.48 2204 |   +3.96 1219 |  Fla. Atlantic
1587  Deuce Jones               =  +0.02      186  |   +0.44 1116 |   -0.42 2141 |   +3.02 1280 |  UAB
1588  Eli Pippins               =  +0.02      140  |   -0.17 1821 |   +0.19 1373 |  -18.88 2873 |  Mississippi Val.
1589  Samuel Nosakhare          =  +0.02      164  |   +0.04 1581 |   -0.02 1629 |  -11.16 2475 |  Gardner-Webb
1590  JJ Gray                   =  +0.02      118  |   +0.42 1148 |   -0.40 2126 |   -8.91 2317 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Larry Johnson             =  +0.02      119  |   +0.10 1506 |   -0.09 1731 |   -3.33 1856 |  McNeese
1592  Makuei Riek               =  +0.01      151  |   -1.08 2750 |   +1.09  432 |   -1.60 1711 |  Evansville
1593  BJ Ward                   =  +0.01      216  |   +0.04 1576 |   -0.03 1648 |   -1.97 1739 |  ETSU
1594  Cole McCormick            =  +0.01      138  |   -0.00 1632 |   +0.01 1592 |   -5.11 2003 |  Central Ark.
1595  Kennedy Okpara            =  +0.01       70  |   +0.34 1239 |   -0.33 2050 |   -2.21 1762 |  Lipscomb
1596  Jeremiah Quigley          =  +0.01      222  |   -0.08 1714 |   +0.09 1477 |   -1.13 1664 |  Binghamton
1597  Ian Inman                 =  +0.01      162  |   -0.26 1934 |   +0.28 1259 |   +1.17 1456 |  Colorado
1598  Brenden Moss              =  +0.01       69  |   -0.03 1671 |   +0.04 1555 |   -5.47 2030 |  Kent St.
1599  Martin Giant              =  +0.01       60  |   +0.70  872 |   -0.69 2440 |   -5.10 2001 |  UNC Greensboro
1600  Ethan Croley              =  +0.01      202  |   +1.43  350 |   -1.43 2971 |   -4.86 1980 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Beau Billingsley          =  +0.01       70  |   -0.67 2368 |   +0.68  783 |  -10.85 2461 |  A&M-Corpus Christi
1602  Zoom Diallo               =  +0.01      185  |   -0.33 2011 |   +0.34 1173 |   +1.53 1422 |  Kentucky
1603  Misha Bednostin           =  +0.01       98  |   -0.52 2217 |   +0.52  955 |   -4.92 1986 |  Lafayette
1604  Kevin Overton             =  +0.01      141  |   -0.69 2396 |   +0.70  763 |   +3.97 1218 |  Auburn
1605  Aleks Szymczyk            =  +0.01       73  |   -0.07 1706 |   +0.07 1504 |   +1.13 1458 |  UC Davis
1606  Kareem Watson             =  +0.01      112  |   -0.28 1949 |   +0.28 1255 |  -16.11 2749 |  Wagner
1607  Niko Bundalo              =  +0.00      101  |   -0.70 2401 |   +0.70  762 |   +1.20 1453 |  UT Arlington
1608  Elijah Mahi               =  -0.00      195  |   +0.74  837 |   -0.75 2494 |   +4.57 1164 |  Santa Clara
1609  Tianhao (Howie) Wu        =  -0.00       65  |   +0.37 1203 |   -0.37 2095 |  -17.43 2815 |  Mississippi Val.
1610  Marshal Destremau         =  -0.00       75  |   -0.93 2635 |   +0.93  557 |   -9.38 2351 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Tijan Saine Jr.           =  -0.01      198  |   +0.03 1596 |   -0.03 1659 |   +3.23 1262 |  FIU
1612  Jaret Valencia            =  -0.01       65  |   -0.26 1923 |   +0.25 1294 |   +3.09 1273 |  Wichita St.
1613  Youssouf Traore           =  -0.01      121  |   +0.40 1171 |   -0.40 2127 |  +10.17  758 |  UTEP
1614  Ladji Coulibaly           =  -0.01       87  |   -0.16 1806 |   +0.14 1425 |   +5.05 1124 |  Seattle U
1615  Wei Lin                   =  -0.01       99  |   +0.62  952 |   -0.63 2374 |   +5.25 1106 |  Oregon
1616  Keller Hanson             =  -0.01       63  |   -1.15 2800 |   +1.13  397 |   -2.65 1807 |  NIU
1617  Michael Walz              =  -0.01      166  |   -0.13 1782 |   +0.12 1457 |   +3.90 1226 |  Charlotte
1618  Dwayne Aristode           =  -0.02       79  |   +0.69  883 |   -0.70 2457 |   +4.15 1197 |  Oregon
1619  Jaquan Womack             =  -0.02      262  |   +0.45 1108 |   -0.46 2192 |   +3.40 1257 |  Towson
1620  Anthony Robinson          =  -0.02      136  |   +1.17  490 |   -1.19 2847 |   +1.57 1417 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Johnny Kinziger           =  -0.02      217  |   +0.88  704 |   -0.90 2633 |   -3.35 1858 |  Illinois St.
1622  Precious Idiaru           =  -0.02      147  |   +0.39 1179 |   -0.41 2133 |   -2.53 1800 |  IU Indy
1623  Jaden Daughtry            =  -0.02      128  |   +0.38 1185 |   -0.40 2128 |   +0.61 1491 |  Stony Brook
1624  Filip Malesevic           =  -0.02       78  |   +0.53 1022 |   -0.56 2303 |  +12.34  607 |  Arizona St.
1625  Tiger Cuff                =  -0.02       82  |   -0.73 2450 |   +0.71  751 |   +1.88 1386 |  Hawaii
1626  Felipe Minzer             =  -0.03      143  |   -0.82 2543 |   +0.79  676 |   -4.79 1971 |  Austin Peay
1627  Mister Dean               =  -0.03       67  |   -0.33 1998 |   +0.30 1235 |   -4.83 1977 |  UCF
1628  Daniel Ogunyemi           =  -0.03      222  |   +0.35 1231 |   -0.38 2099 |   -3.50 1873 |  Yale
1629  Jackson Crawford          =  -0.03      230  |   +0.41 1157 |   -0.43 2160 |   -1.61 1714 |  Charleston So.
1630  Noah Feddersen            =  -0.03      201  |   -0.41 2109 |   +0.39 1112 |   -0.01 1554 |  Colorado


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Bryce Ford                =  -0.03      101  |   +0.75  827 |   -0.78 2519 |   +9.08  834 |  Arizona St.
1632  Gage Lattimore            =  -0.03      100  |   -0.64 2332 |   +0.61  860 |   +1.20 1452 |  James Madison
1633  Zamoku Weluche-Ume        =  -0.03       88  |   -0.35 2027 |   +0.32 1207 |   +0.42 1516 |  Old Dominion
1634  Antonio Dorn              =  -0.03       69  |   +0.02 1598 |   -0.06 1687 |   +9.87  776 |  Wake Forest
1635  Keegan Harvey             =  -0.04      237  |   -1.80 3092 |   +1.77  131 |   -3.34 1857 |  Bryant
1636  Aaron Ekwere              =  -0.04      195  |   +0.11 1498 |   -0.15 1807 |   -1.34 1685 |  The Citadel
1637  Jerry Ashley Jr.          =  -0.04      194  |   +0.25 1349 |   -0.29 1997 |   -5.32 2016 |  Navy
1638  Devin Brown               =  -0.04       75  |   -0.90 2618 |   +0.86  615 |   -0.65 1617 |  Alabama A&M
1639  Ray Cuevas                =  -0.04      160  |   -1.43 2965 |   +1.39  258 |   -1.65 1715 |  Brown
1640  Derek Rollins             =  -0.04       84  |   +0.18 1433 |   -0.22 1900 |  -10.52 2437 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  B.B. Knight               =  -0.04       83  |   -0.24 1900 |   +0.20 1362 |   -1.52 1701 |  UTRGV
1642  Colton Watson             =  -0.04       74  |   -0.22 1883 |   +0.18 1394 |   -4.83 1976 |  Lehigh
1643  Gioacchino Panzini        =  -0.04       70  |   -0.44 2127 |   +0.39 1105 |   +0.57 1498 |  Cornell
1644  Lazar Milosevic           =  -0.04      127  |   +0.34 1248 |   -0.38 2105 |   -2.78 1821 |  Longwood
1645  Vuk Boskovic              =  -0.05      168  |   -0.65 2344 |   +0.60  861 |  -11.42 2487 |  Bethune-Cookman
1646  EJ Vernon                 =  -0.05      104  |   -0.77 2489 |   +0.72  742 |   +1.92 1382 |  Boston U.
1647  Sammie Yeanay             =  -0.05      147  |   -0.62 2311 |   +0.57  898 |   +7.35  947 |  California
1648  Jose Roberto Tanchyn      =  -0.05      133  |   +0.29 1302 |   -0.35 2069 |   +5.74 1065 |  San Diego
1649  Tyrell Ward               =  -0.05       64  |   -0.25 1917 |   +0.20 1360 |   +3.11 1270 |  VCU
1650  Kaleb Glenn               =  -0.06      104  |   -1.11 2769 |   +1.04  463 |  +10.45  741 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Daemon Ely                =  -0.06       80  |   -0.30 1966 |   +0.24 1309 |   -0.89 1644 |  North Dakota
1652  Chaze Harris              =  -0.06      147  |   +0.69  878 |   -0.75 2499 |   +1.92 1383 |  Charlotte
1653  Thomas Bassong            =  -0.06      168  |   -0.19 1844 |   +0.12 1452 |   +4.61 1160 |  Mississippi St.
1654  Cole Crissman             =  -0.06       88  |   -0.96 2655 |   +0.90  579 |   -1.85 1735 |  Ga. Southern
1655  John Carter               =  -0.06      116  |   -0.78 2500 |   +0.71  748 |   +5.82 1062 |  Davidson
1656  Chad Cook                 =  -0.07       91  |   -1.45 2973 |   +1.39  259 |   +0.00 1553 |  Richmond
1657  Damarion Winston          =  -0.07       77  |   -1.55 3019 |   +1.48  233 |  -11.68 2514 |  A&M-Corpus Christi
1658  Ognjen Stankovic          =  -0.07      206  |   -0.43 2118 |   +0.36 1148 |   -5.05 1997 |  Manhattan
1659  Luke Hunger               =  -0.07      144  |   +0.90  692 |   -0.97 2697 |   +7.49  941 |  Boston College
1660  Roddie Anderson III       =  -0.07      188  |   +0.32 1266 |   -0.39 2117 |   +4.43 1170 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Khalil London             =  -0.07      177  |   +0.32 1271 |   -0.39 2111 |  -16.41 2763 |  ULM
1662  Quentin Heady             =  -0.07      132  |   +1.09  542 |   -1.16 2829 |   -9.93 2399 |  Bethune-Cookman
1663  Jase Butler               =  -0.07      259  |   +0.55  997 |   -0.63 2375 |   -0.76 1631 |  Colorado St.
1664  Louis Hutchinson          =  -0.07      120  |   -0.40 2084 |   +0.32 1198 |  -11.63 2509 |  West Ga.
1665  Jordan Pickett            =  -0.07      173  |   -0.37 2055 |   +0.30 1232 |   -8.26 2259 |  SIUE
1666  Cam'Ron Fletcher          =  -0.08      144  |   -0.72 2427 |   +0.64  818 |  +10.01  767 |  High Point
1667  Jordan Watford            =  -0.08      198  |   +1.80  198 |   -1.87 3109 |   -8.88 2313 |  Queens (NC)
1668  Yoav Vitlem               =  -0.08      216  |   -1.08 2749 |   +1.00  497 |   +2.95 1291 |  San Francisco
1669  Josh Pascarelli           =  -0.08      243  |   +0.49 1061 |   -0.57 2320 |   -0.62 1611 |  Colorado St.
1670  Kam Burton                =  -0.08      172  |   +1.55  286 |   -1.63 3044 |   -3.08 1845 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Ne'quan Brown             =  -0.08      150  |   +0.16 1451 |   -0.24 1935 |   -4.99 1992 |  Green Bay
1672  Ryan Sabol                =  -0.08       60  |   +0.03 1587 |   -0.12 1771 |   +7.22  957 |  Providence
1673  Tyler Mrus                =  -0.09      173  |   +0.14 1471 |   -0.22 1906 |   -1.59 1710 |  The Citadel
1674  AJ Casey                  =  -0.09      106  |   +0.07 1545 |   -0.15 1820 |   +0.86 1472 |  Evansville
1675  Christian Nitu            =  -0.09       71  |   +0.09 1528 |   -0.17 1847 |   -2.21 1763 |  McNeese
1676  Mari Jordan               =  -0.09      158  |   +0.43 1126 |   -0.52 2257 |  -10.40 2425 |  Bethune-Cookman
1677  Deywilk Tavarez           =  -0.09       80  |   +0.80  791 |   -0.88 2616 |   -3.93 1908 |  Hofstra
1678  Tyran Mason               =  -0.09      198  |   -0.67 2366 |   +0.58  880 |   -1.20 1672 |  ETSU
1679  Darius Adams              =  -0.09      157  |   -0.44 2141 |   +0.35 1156 |  +12.14  621 |  NC State
1680  Youssouf Singare          =  -0.09      105  |   -1.22 2847 |   +1.13  403 |  -18.83 2869 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Katrelle Harmon           =  -0.09      158  |   -0.30 1959 |   +0.20 1354 |   +6.23 1032 |  Creighton
1682  Rashaan Mbemba            =  -0.09      126  |   -0.40 2087 |   +0.31 1222 |   -1.17 1669 |  Colorado St.
1683  Jake DiMichele            =  -0.10      112  |   +0.25 1351 |   -0.34 2065 |   +2.11 1366 |  Duquesne
1684  KJ Torbert                =  -0.10       60  |   +0.70  870 |   -0.80 2547 |   -0.52 1602 |  Bowling Green
1685  Chansey Willis Jr.        =  -0.10      150  |   +0.21 1395 |   -0.31 2022 |   -6.11 2079 |  Kent St.
1686  Kevin Paul Jr.            =  -0.10       88  |   +0.17 1437 |   -0.27 1979 |   +2.20 1356 |  Alabama A&M
1687  Howie Keene               =  -0.10      141  |   -0.49 2185 |   +0.38 1117 |   -3.48 1871 |  Montana St.
1688  Jaden Winston             =  -0.10      195  |   -0.35 2034 |   +0.25 1291 |   +5.30 1101 |  Pacific
1689  Josh Lowe                 =  -0.10      141  |   -0.13 1780 |   +0.03 1571 |   -5.41 2027 |  Eastern Ky.
1690  Eli Sancomb               =  -0.10      258  |   +0.69  876 |   -0.80 2545 |   +0.38 1521 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Max Pikaar                =  -0.11      219  |   +0.71  861 |   -0.82 2563 |   +0.73 1483 |  Southern Ill.
1692  Jaden Ghoreishi           =  -0.11       66  |   -1.04 2717 |   +0.93  552 |   +3.95 1220 |  Colorado St.
1693  Isaiah Miranda            =  -0.11       83  |   -0.38 2058 |   +0.27 1276 |  -10.99 2468 |  Grambling
1694  Connor Dubsky             =  -0.11      175  |   +1.12  523 |   -1.23 2871 |   -6.23 2091 |  UNC Asheville
1695  Shaun Wysocki             =  -0.11      184  |   -0.40 2092 |   +0.29 1245 |  -10.03 2405 |  Denver
1696  James Graham              =  -0.12      179  |   -0.16 1808 |   +0.04 1559 |   +0.18 1539 |  Alabama A&M
1697  Quintero Barnett          =  -0.12      223  |   -0.31 1979 |   +0.19 1368 |   -0.97 1653 |  Middle Tenn.
1698  Dante Censori-Hercules    =  -0.12      118  |   -0.44 2130 |   +0.31 1212 |   -4.00 1914 |  Portland
1699  Riley Kugel               =  -0.12      182  |   +0.42 1142 |   -0.55 2291 |   +1.68 1403 |  UCF
1700  Jerimiyah Smith           =  -0.13       75  |   -0.39 2082 |   +0.27 1275 |   +2.70 1304 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Yohann Sissoko            =  -0.13       74  |   -0.61 2304 |   +0.48  998 |   -5.41 2028 |  Long Beach St.
1702  Torrey Brooks Jr          =  -0.13      120  |   -0.51 2213 |   +0.39 1114 |   -8.32 2269 |  Monmouth
1703  Josiah Dotzler            =  -0.13      197  |   +0.65  920 |   -0.78 2520 |   +0.47 1510 |  South Dakota
1704  Jayden Harrington         =  -0.13       77  |   -0.79 2512 |   +0.66  795 |   -4.17 1924 |  Colgate
1705  Babacar Faye              =  -0.13       70  |   -0.57 2261 |   +0.44 1048 |   +1.06 1463 |  Utah
1706  Julen Iturbe              =  -0.13      217  |   +0.04 1579 |   -0.17 1843 |   +0.69 1487 |  American
1707  Dylan Bordon              =  -0.13      242  |   -0.39 2078 |   +0.26 1285 |   +2.97 1287 |  San Francisco
1708  Tyler Rolison             =  -0.13      221  |   +0.42 1151 |   -0.55 2296 |  -11.74 2516 |  Southeastern La.
1709  KK Robinson               =  -0.13       96  |   -0.18 1834 |   +0.05 1548 |   -5.88 2055 |  New Mexico St.
1710  Tey Barbour               =  -0.13      210  |   +0.69  881 |   -0.82 2567 |   -5.27 2013 |  Harvard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Dalman Alexander          =  -0.13      154  |   -0.10 1734 |   -0.03 1656 |  -10.41 2427 |  Morehead St.
1712  Jaeden Roberts            =  -0.13      158  |   +0.47 1075 |   -0.61 2360 |   -7.69 2211 |  Western Caro.
1713  Jamal Sumlin              =  -0.14      130  |   +0.12 1484 |   -0.26 1958 |   -6.52 2111 |  Kent St.
1714  Declan Wucherpfennig      =  -0.14      224  |   -1.32 2913 |   +1.18  363 |   +2.27 1349 |  Fairfield
1715  Ethan Sage                =  -0.14      110  |   +0.17 1438 |   -0.32 2037 |   +0.11 1545 |  Belmont
1716  Ndewedo Newbury           =  -0.14      111  |   -0.83 2550 |   +0.68  779 |   +4.92 1133 |  San Francisco
1717  BJ Omot                   =  -0.14      150  |   -0.48 2173 |   +0.33 1184 |   -4.81 1973 |  CSUN
1718  Boubacar Djigo            =  -0.14       75  |   -0.21 1869 |   +0.06 1521 |   +4.26 1191 |  Marshall
1719  Kachi Nzeh                =  -0.15      166  |   -0.38 2066 |   +0.23 1315 |   -6.04 2071 |  Delaware
1720  Josh Jones                =  -0.15      141  |   -0.54 2231 |   +0.39 1106 |   +0.30 1525 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Justin McBride            =  -0.15       82  |   +0.37 1199 |   -0.52 2264 |   +1.32 1441 |  Kentucky
1722  Kordrick Turner           =  -0.15      127  |   -0.51 2202 |   +0.36 1146 |   -7.24 2168 |  Northwestern St.
1723  Jack Riley                =  -0.15      221  |   -0.03 1665 |   -0.12 1778 |   -4.46 1947 |  Western Ill.
1724  Deshaun Jackson Jr.       =  -0.15      180  |   -0.37 2047 |   +0.22 1338 |   -6.44 2103 |  South Carolina St.
1725  Amarri Monroe             =  -0.15      133  |   +0.73  847 |   -0.88 2613 |   +5.20 1112 |  Syracuse
1726  David Torresani           =  -0.15       80  |   -1.80 3090 |   +1.64  166 |   +7.13  963 |  San Diego St.
1727  Joseph Hunter             =  -0.15      103  |   +0.21 1388 |   -0.37 2091 |  -18.63 2856 |  Southern U.
1728  Drew Haffner              =  -0.15       89  |   +0.47 1079 |   -0.62 2368 |   -5.36 2022 |  Abilene Christian
1729  Fallou Diagne             =  -0.15       70  |   +0.53 1030 |   -0.68 2427 |   -4.49 1948 |  Southern Miss.
1730  Trevor Polite             =  -0.15      146  |   +1.60  267 |   -1.75 3090 |   -2.22 1765 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Sebastian Akins           =  -0.16      125  |   -0.63 2329 |   +0.48 1008 |   -1.58 1707 |  Washington St.
1732  Kellen Robinson           =  -0.16       71  |   -0.33 2012 |   +0.18 1395 |   -8.92 2322 |  Lindenwood
1733  Malek Gomma               =  -0.16      122  |   -0.18 1835 |   +0.02 1576 |   +1.63 1410 |  Utah
1734  Makhi Leach               =  -0.16      191  |   +1.00  613 |   -1.16 2826 |   +1.75 1396 |  Bowling Green
1735  MJ Williams               =  -0.16      209  |   +0.81  779 |   -0.97 2699 |   -2.90 1827 |  Longwood
1736  Jaden Alexander           =  -0.16      209  |   +0.55 1001 |   -0.71 2466 |   +1.32 1442 |  CSU Bakersfield
1737  Jordan Marsh              =  -0.16      106  |   -0.41 2100 |   +0.25 1295 |   +0.76 1480 |  Temple
1738  Trey Harris III           =  -0.16      125  |   +0.52 1036 |   -0.68 2432 |   -0.70 1624 |  Tarleton St.
1739  Solomon Ominu             =  -0.16       88  |   -0.67 2373 |   +0.51  965 |   -9.52 2369 |  LSU New Orleans
1740  Elhadji Diallo            =  -0.16      112  |   -1.39 2939 |   +1.22  339 |   +0.45 1512 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Uriah Tenette             =  -0.17      204  |   +0.12 1489 |   -0.29 1993 |   +5.93 1056 |  New Mexico
1742  Chudi Dioramma            =  -0.17       99  |   +0.13 1474 |   -0.30 2015 |   +1.97 1378 |  CSU Bakersfield
1743  Malachi Moreno            =  -0.17      163  |   +1.37  378 |   -1.54 3011 |   +1.43 1433 |  Kentucky
1744  Jaxon Richardson          =  -0.17      125  |   +0.29 1312 |   -0.46 2188 |   +5.07 1123 |  Alabama
1745  Julian Bowie              =  -0.17      138  |   +1.14  507 |   -1.31 2916 |   +5.10 1121 |  Boise St.
1746  Jack Daugherty            =  -0.17       83  |   -0.21 1871 |   +0.04 1558 |   -2.07 1750 |  NIU
1747  Logan Woods               =  -0.17      267  |   +0.64  933 |   -0.81 2558 |   -6.90 2143 |  Niagara
1748  Tim Franks                =  -0.17      219  |   -0.24 1904 |   +0.07 1509 |   +0.51 1505 |  St. Thomas (MN)
1749  Evan Stinson              =  -0.17      129  |   -0.30 1965 |   +0.13 1444 |   +4.31 1182 |  Stanford
1750  Max Alexander             =  -0.17      128  |   +0.08 1530 |   -0.25 1948 |   +3.88 1228 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Stephen Williams          =  -0.17      218  |   +0.83  752 |   -1.00 2733 |   -0.34 1578 |  South Alabama
1752  Zach Kinziger             =  -0.17       87  |   +0.31 1288 |   -0.48 2212 |   +6.55 1003 |  Wisconsin
1753  Myles Walker              =  -0.18       96  |   -0.17 1815 |   -0.01 1619 |   +0.02 1549 |  Nevada
1754  Ryan Kalambay             =  -0.18       95  |   -0.81 2541 |   +0.64  830 |   +2.95 1292 |  St. Bonaventure
1755  Nate Guerengomba          =  -0.18       67  |   -0.41 2099 |   +0.23 1317 |  -10.81 2457 |  Quinnipiac
1756  Nino Carter-Smith         =  -0.18       73  |   +0.33 1260 |   -0.50 2244 |   -4.21 1926 |  NIU
1757  Mike Broxton jr           =  -0.18       99  |   +0.35 1224 |   -0.53 2278 |   -1.76 1722 |  UTSA
1758  Issac Williamson          =  -0.18      131  |   -1.19 2834 |   +1.01  481 |   -3.36 1860 |  UNLV
1759  Kaden Tate                =  -0.18      172  |   -1.33 2918 |   +1.15  382 |   -6.24 2093 |  North Dakota St.
1760  Mason Jones               =  -0.18      150  |   -0.63 2318 |   +0.44 1045 |   -6.67 2125 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Lucas Hobin               =  -0.18      205  |   +1.11  529 |   -1.29 2909 |   -2.37 1778 |  Air Force
1762  Troy Henderson            =  -0.18       97  |   -0.22 1884 |   +0.04 1560 |   +6.20 1034 |  Tennessee
1763  Kameron Tinsley           =  -0.18      169  |   +0.34 1249 |   -0.52 2266 |   -2.52 1798 |  IU Indy
1764  Kota Suttle Jr.           =  -0.19      102  |   -0.46 2164 |   +0.28 1257 |   -3.07 1843 |  UNLV
1765  Vincent Delano            =  -0.19      153  |   -0.21 1868 |   +0.02 1580 |  -10.45 2434 |  Northern Colo.
1766  Filip Brankovic           =  -0.19       85  |   -0.84 2559 |   +0.65  806 |   +5.22 1108 |  High Point
1767  Ashley Sims, II           =  -0.19      173  |   +0.20 1407 |   -0.39 2109 |  -12.29 2541 |  Southeastern La.
1768  Momo Nkugwa               =  -0.20      170  |   +0.68  885 |   -0.88 2614 |   -3.88 1906 |  Vermont
1769  Deng Deng                 =  -0.20       69  |   -0.00 1629 |   -0.20 1877 |   -2.42 1785 |  Utah Valley
1770  Juan Cranford, Jr.        =  -0.20      121  |   +0.40 1163 |   -0.60 2341 |   -1.85 1734 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Aeneas Alexander          =  -0.20      154  |   -0.25 1921 |   +0.06 1529 |   +0.37 1522 |  North Texas
1772  Demarion Burch            =  -0.20       70  |   +0.08 1532 |   -0.28 1982 |  -10.42 2429 |  Illinois St.
1773  Clayton Parker            =  -0.20      188  |   +2.04  134 |   -2.24 3155 |  -10.81 2456 |  Morehead St.
1774  Amir Danforth             =  -0.20       69  |   +1.08  547 |   -1.28 2903 |   -6.62 2122 |  North Dakota St.
1775  Ashton Reynolds           =  -0.20      124  |   -0.39 2079 |   +0.19 1375 |   -9.24 2343 |  Central Conn. St.
1776  Hassan Koureissi          =  -0.20      143  |   -0.84 2561 |   +0.64  829 |   +0.84 1474 |  Fordham
1777  Pape N'Diaye              =  -0.20       97  |   -0.92 2630 |   +0.72  746 |   -4.12 1921 |  Kansas St.
1778  RJ Greer                  =  -0.20      139  |   +0.65  922 |   -0.85 2596 |   -3.74 1896 |  UNC Greensboro
1779  Josh Ojianwuna            =  -0.20       97  |   +0.42 1139 |   -0.63 2377 |   +5.92 1057 |  Ohio St.
1780  Isaiah Buckley            =  -0.21       74  |   -0.83 2558 |   +0.63  833 |   -9.82 2390 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Pace Prosser              =  -0.21      309  |   +1.00  616 |   -1.20 2857 |   +0.18 1540 |  Siena
1782  Isaiah Langham            =  -0.21      155  |   -0.10 1730 |   -0.11 1764 |   -1.77 1724 |  Brown
1783  Tyler Nelson              =  -0.21      191  |   +1.53  297 |   -1.74 3088 |   +4.06 1209 |  UNCW
1784  Brice Dessert             =  -0.21      142  |   -0.17 1823 |   -0.04 1661 |  +12.24  616 |  LSU
1785  Caden Harris              =  -0.21       86  |   -0.13 1776 |   -0.08 1728 |  -11.16 2474 |  North Ala.
1786  Alex Charlotin            =  -0.21       82  |   -0.57 2260 |   +0.36 1145 |   -2.46 1792 |  Marshall
1787  Eternity Eguagie          =  -0.21      178  |   +0.34 1251 |   -0.55 2300 |   -0.37 1581 |  Rice
1788  Najimi George             =  -0.22       72  |   -0.11 1744 |   -0.11 1760 |   -1.77 1723 |  Samford
1789  Kai Simpson               =  -0.22      190  |   -0.38 2065 |   +0.16 1417 |   -8.68 2296 |  Northwestern St.
1790  Josh Hayes                =  -0.22      122  |   -0.61 2299 |   +0.38 1121 |   -0.98 1655 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Diego Trejo-Delgado       =  -0.22       72  |   -0.30 1958 |   +0.07 1508 |   -9.03 2329 |  Idaho
1792  Amani Lyles               =  -0.22       86  |   -0.15 1802 |   -0.07 1707 |   +6.00 1049 |  Cincinnati
1793  Darryl Simmons II         =  -0.22       75  |   -0.11 1741 |   -0.12 1775 |   +5.36 1097 |  Villanova
1794  Landon Vanderwarker       =  -0.23       69  |   -0.67 2370 |   +0.45 1042 |   -6.93 2145 |  Kent St.
1795  Oliver Spence             =  -0.23       88  |   +0.02 1601 |   -0.25 1944 |   -5.37 2023 |  Morgan St.
1796  Jaylen Thompson           =  -0.23      122  |   -1.04 2712 |   +0.81  665 |   +4.27 1189 |  Pacific
1797  Sawyer Dotson             =  -0.23      101  |   -0.32 1988 |   +0.09 1484 |  -12.84 2572 |  Lipscomb
1798  Max Majerle               =  -0.23      143  |   +1.27  438 |   -1.50 2997 |   -9.84 2393 |  Northern Ariz.
1799  TJ Crumble                =  -0.23       73  |   -1.05 2726 |   +0.82  650 |   -1.56 1704 |  North Texas
1800  Gerlouis Tokody           =  -0.23       60  |   -0.51 2204 |   +0.28 1266 |  -18.72 2862 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Sami Pissis               =  -0.23      179  |   -0.15 1803 |   -0.08 1724 |   -0.30 1574 |  Alabama A&M
1802  Drew Harris               =  -0.23      151  |   -0.04 1673 |   -0.20 1880 |   -0.97 1654 |  Howard
1803  Julius Price              =  -0.23      284  |   +0.59  971 |   -0.82 2570 |   +6.01 1048 |  Stanford
1804  Jordan Ellerbee           =  -0.24      138  |   -0.94 2638 |   +0.70  760 |   +6.60  996 |  Butler
1805  Curtis Stinson Jr.        =  -0.24      179  |   -0.97 2660 |   +0.73  734 |   -9.18 2336 |  Cleveland St.
1806  Fredy-Salam Sylla         =  -0.24      143  |   -0.33 2005 |   +0.09 1487 |   -8.07 2242 |  Southern Ind.
1807  Ryan Curry                =  -0.24      248  |   -0.20 1865 |   -0.04 1662 |   -4.29 1931 |  Army West Point
1808  Malik Messina-Moore       =  -0.24      187  |   +1.01  606 |   -1.25 2882 |   -3.43 1865 |  Illinois St.
1809  Ryan Mela                 =  -0.25      160  |   -0.41 2101 |   +0.16 1410 |   -2.29 1773 |  Providence
1810  Jon Mekonnen              =  -0.25      196  |   +1.41  358 |   -1.66 3055 |   +0.15 1542 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Stephaun Walker           =  -0.25      159  |   -0.83 2557 |   +0.58  876 |   -0.51 1601 |  Alabama A&M
1812  Jaheem Webber             =  -0.25      139  |   -0.38 2063 |   +0.13 1445 |   +0.40 1520 |  Southern Ill.
1813  Jovan Jester Jr.          =  -0.25      146  |   -0.06 1702 |   -0.19 1869 |   -3.36 1861 |  UC Irvine
1814  Jameel Brown              =  -0.25       95  |   -1.34 2924 |   +1.09  437 |   -6.89 2142 |  Delaware
1815  Dace Pleasant             =  -0.25      101  |   -1.46 2977 |   +1.21  347 |   -8.58 2291 |  Omaha
1816  Kam Williams              =  -0.25       70  |   -1.02 2699 |   +0.77  700 |   -2.31 1776 |  Kentucky
1817  Marvin Christie III       =  -0.25       74  |   -1.02 2702 |   +0.77  692 |   -5.53 2037 |  Jacksonville St.
1818  Ben Shtolzberg            =  -0.25       90  |   +0.29 1311 |   -0.54 2286 |   +9.53  799 |  Murray St.
1819  Connor Teasley            =  -0.25       80  |   +0.14 1460 |   -0.40 2119 |  -15.86 2740 |  Bethune-Cookman
1820  DeShawn Gory              =  -0.25      250  |   +0.03 1588 |   -0.28 1988 |  +12.64  583 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Bradyn Hubbard            =  -0.25      131  |   +0.40 1165 |   -0.65 2398 |   -3.72 1895 |  Little Rock
1822  Nick Jefferson            =  -0.25      191  |   -0.25 1920 |   -0.00 1612 |   -5.62 2042 |  Hofstra
1823  Jonathan Moss             =  -0.26      105  |   -0.84 2568 |   +0.59  874 |   -0.73 1628 |  App State
1824  RJ Nance                  =  -0.26      156  |   -1.07 2746 |   +0.81  657 |   -5.13 2004 |  Portland
1825  Matthew Hampton           =  -0.26      219  |   -0.31 1982 |   +0.05 1539 |   +2.46 1334 |  Chattanooga
1826  Jack Collins              =  -0.26      194  |   -0.39 2076 |   +0.13 1448 |  -11.57 2503 |  Monmouth
1827  Samu Adler                =  -0.26      141  |   -1.75 3073 |   +1.49  229 |   +7.08  967 |  Butler
1828  DJ Shine                  =  -0.26      201  |   -0.33 2007 |   +0.07 1512 |   -4.37 1940 |  West Florida
1829  Yaroslav Nikonov          =  -0.26      239  |   +0.21 1389 |   -0.48 2205 |   -7.56 2202 |  Portland St.
1830  Frank Oguche              =  -0.26      140  |   +0.65  925 |   -0.91 2646 |   +0.82 1475 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Quinn Costello            =  -0.27      191  |   +0.42 1136 |   -0.69 2442 |   +0.23 1534 |  Michigan
1832  Sano Rutatika             =  -0.27      143  |   +0.36 1215 |   -0.63 2370 |   -5.34 2021 |  West Florida
1833  Makai Kvamme              =  -0.27      236  |   +0.37 1201 |   -0.64 2389 |   -4.06 1918 |  Western Ill.
1834  Tylon Chatman             =  -0.27      189  |   -0.74 2457 |   +0.47 1022 |   -6.11 2078 |  UNC Asheville
1835  Tan Yildizoglu            =  -0.27      186  |   -0.10 1738 |   -0.17 1837 |   +0.49 1508 |  Siena
1836  Sheek Pearson             =  -0.27       79  |   +0.03 1591 |   -0.30 2018 |   +0.59 1495 |  Saint Louis
1837  Jacobe Whitted            =  -0.27       75  |   -0.15 1796 |   -0.12 1779 |   -8.56 2287 |  North Ala.
1838  Kavien Jones              =  -0.27       71  |   +0.13 1478 |   -0.40 2123 |  -15.28 2714 |  Tennessee St.
1839  Gabrielius Jokubauskas    =  -0.27      115  |   +0.02 1607 |   -0.29 2004 |   -9.69 2379 |  Northern Ky.
1840  Elton James               =  -0.28      111  |   +0.69  882 |   -0.96 2690 |   -3.31 1855 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Rodrigo Farias            =  -0.28      114  |   +0.01 1615 |   -0.29 1996 |   -4.53 1952 |  West Florida
1842  Jake West                 =  -0.28      260  |   +0.40 1159 |   -0.68 2425 |   +2.01 1374 |  Northwestern
1843  Christian Green           =  -0.28      118  |   -1.27 2882 |   +1.00  498 |   -0.72 1627 |  SFA
1844  Thomas Zorbas             =  -0.28       80  |   -0.06 1693 |   -0.22 1898 |   -7.26 2172 |  Oral Roberts
1845  Jacob Beccles             =  -0.28      133  |   -0.17 1829 |   -0.11 1757 |   +0.73 1482 |  Cornell
1846  Andrew Urosevic           =  -0.28       87  |   -0.33 2004 |   +0.05 1545 |   -5.20 2008 |  Lehigh
1847  Rashaad Williams          =  -0.28      137  |   -0.72 2420 |   +0.43 1059 |   -0.59 1610 |  Ga. Southern
1848  Myles Mayfield            =  -0.28      239  |   +0.40 1168 |   -0.68 2421 |   -7.18 2162 |  UNC Asheville
1849  Rahmir Barno              =  -0.28      170  |   +0.66  909 |   -0.95 2673 |   -2.00 1744 |  UC San Diego
1850  Takai Simpkins            =  -0.28      222  |   +0.64  928 |   -0.93 2654 |   -8.07 2241 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Owen Kelly                =  -0.29      217  |   -0.58 2267 |   +0.30 1238 |   -2.39 1782 |  Lafayette
1852  Jamie Kaiser, Jr.         =  -0.29      247  |   +0.13 1479 |   -0.41 2136 |   +1.62 1411 |  Richmond
1853  Kevin Stubblefield Jr     =  -0.29       66  |   -0.10 1737 |   -0.18 1863 |   +0.65 1490 |  Missouri St.
1854  Luca Ace-Nasteski         =  -0.29      102  |   -0.36 2043 |   +0.08 1503 |   -6.61 2120 |  Harvard
1855  David Thomas              =  -0.29      218  |   +0.41 1155 |   -0.70 2452 |   +1.81 1392 |  Georgia St.
1856  KaiMani Murdock           =  -0.29      116  |   -1.29 2894 |   +1.00  488 |   -5.04 1996 |  Lafayette
1857  Michael Eley              =  -0.29      158  |   -1.06 2736 |   +0.77  694 |  -18.93 2875 |  Prairie View
1858  Landon Clark              =  -0.29      203  |   +0.12 1487 |   -0.41 2134 |   -1.38 1689 |  Princeton
1859  Malik Abdullahi           =  -0.29      160  |   -0.43 2121 |   +0.14 1436 |   -1.13 1665 |  Princeton
1860  Hudson Ward               =  -0.29      144  |   +0.67  894 |   -0.97 2704 |   -6.06 2073 |  Idaho


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Malik Ferguson            =  -0.30      145  |   -0.51 2203 |   +0.21 1346 |  -21.01 2946 |  Southern U.
1862  Yuto Yamanouchi-Williams  =  -0.30       94  |   -0.67 2364 |   +0.38 1128 |  -11.48 2491 |  Southern Ind.
1863  Osmar Garcia-Araujo       =  -0.30      114  |   -0.31 1971 |   +0.01 1602 |   -3.40 1864 |  Liberty
1864  Justin Bolis              =  -0.30      192  |   +0.82  767 |   -1.11 2802 |   -8.15 2249 |  Omaha
1865  Veniamin Abosi            =  -0.30      117  |   -1.43 2959 |   +1.13  401 |   +1.46 1431 |  UC Davis
1866  Nick Coval                =  -0.30       85  |   -0.91 2625 |   +0.61  854 |   +3.77 1234 |  Davidson
1867  Brandon McCreesh          =  -0.30      215  |   -0.80 2524 |   +0.50  982 |  -12.80 2569 |  UIW
1868  Kajus Kublickas           =  -0.30      195  |   -0.11 1742 |   -0.19 1875 |   -2.62 1804 |  South Dakota
1869  Edwin Daniel              =  -0.30       71  |   -1.01 2690 |   +0.71  754 |   -1.21 1674 |  SFA
1870  Quinton Perkins II        =  -0.30      202  |   +0.53 1028 |   -0.83 2579 |   -8.92 2319 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Willan Marie-Anais        =  -0.31      122  |   +0.33 1261 |   -0.63 2379 |   -5.58 2041 |  Abilene Christian
1872  Gabriel Ferreira          =  -0.31      124  |   -1.32 2910 |   +1.01  485 |   -6.56 2115 |  Radford
1873  Jeremy Lorenz             =  -0.31      258  |   +0.37 1205 |   -0.68 2422 |   +0.60 1492 |  St. Thomas (MN)
1874  David Simonovic           =  -0.31      177  |   +0.36 1220 |   -0.67 2410 |   -3.03 1838 |  Drexel
1875  Jaelyn Lee                =  -0.31      108  |   -0.22 1889 |   -0.09 1734 |  -20.43 2925 |  Prairie View
1876  Jared Taylor              =  -0.31      117  |   -1.62 3040 |   +1.31  291 |  -10.64 2444 |  Nicholls
1877  Kosy Akametu              =  -0.32      110  |   -0.66 2347 |   +0.34 1171 |   -6.15 2085 |  Iona
1878  Amire Robinson            =  -0.32       76  |   +0.09 1526 |   -0.40 2129 |   -5.67 2045 |  Oral Roberts
1879  Tom Beattie               =  -0.32      131  |   +0.61  955 |   -0.93 2656 |   -2.85 1824 |  UC San Diego
1880  Braelon Green             =  -0.32      157  |   -0.62 2309 |   +0.30 1236 |   +0.25 1531 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Elijah Brooks             =  -0.32      131  |   -0.04 1679 |   -0.28 1980 |   -4.39 1941 |  FGCU
1882  U-Mier Graham             =  -0.32      217  |   -0.49 2186 |   +0.17 1407 |   -2.02 1746 |  UAlbany
1883  Caleb Hollenbeck          =  -0.32      156  |   +0.72  855 |   -1.04 2758 |   +2.16 1361 |  Tennessee Tech
1884  Easton Reagan             =  -0.32      112  |   -1.20 2835 |   +0.88  601 |   -1.80 1728 |  UC Riverside
1885  Rashawn Inglemon          =  -0.32      227  |   +1.06  555 |   -1.38 2947 |   -3.67 1890 |  Campbell
1886  Evan Mahaffey             =  -0.33      174  |   -0.91 2623 |   +0.58  877 |   +2.52 1323 |  Akron
1887  Timotej Malovec           =  -0.33      130  |   +0.18 1430 |   -0.51 2251 |   -6.12 2080 |  Kansas St.
1888  Yakhya Diop               =  -0.33      152  |   -0.96 2649 |   +0.63  835 |   -5.79 2050 |  Mount St. Mary's
1889  Sir Mohammed              =  -0.33       89  |   -0.51 2209 |   +0.18 1391 |   -6.71 2129 |  Penn
1890  Tamaje Izuagbe            =  -0.33       98  |   +0.92  677 |   -1.26 2889 |   -1.47 1698 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  TJ Johnson                =  -0.33      229  |   +0.11 1496 |   -0.44 2177 |   -1.42 1692 |  VMI
1892  Babacar Sane              =  -0.33       74  |   +0.02 1609 |   -0.35 2073 |   +7.24  954 |  St. John's (NY)
1893  Peter Kramer              =  -0.33      115  |   +0.43 1131 |   -0.76 2506 |   -2.14 1758 |  Lehigh
1894  Tayeshaun Smith           =  -0.34      102  |   -0.15 1792 |   -0.19 1870 |   -9.14 2333 |  Western Caro.
1895  Jon Mani                  =  -0.34      157  |   -0.62 2315 |   +0.28 1253 |   -6.53 2112 |  UNC Greensboro
1896  Jalik Dunkley             =  -0.34      145  |   +0.30 1296 |   -0.64 2385 |  -12.24 2537 |  Robert Morris
1897  Jalen Harper              =  -0.34       77  |   +0.27 1325 |   -0.61 2359 |   +7.81  922 |  Rhode Island
1898  Raúl Villar               =  -0.34      177  |   +0.29 1307 |   -0.63 2382 |   -7.28 2173 |  Elon
1899  JT Pettigrew              =  -0.35      170  |   +0.18 1431 |   -0.53 2270 |   +1.90 1384 |  Valparaiso
1900  Christian Doerr           =  -0.35      192  |   -0.30 1964 |   -0.05 1673 |   +3.57 1248 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Max Langenfeld            =  -0.35      192  |   +0.02 1605 |   -0.37 2093 |   -4.97 1991 |  Evansville
1902  Nehemiah Reedus           =  -0.35      106  |   -0.77 2486 |   +0.41 1080 |   -9.76 2385 |  Delaware St.
1903  Christian Williams        =  -0.36      159  |   +0.70  871 |   -1.06 2771 |   -1.69 1716 |  Cal St. Fullerton
1904  Josiah Sabino             =  -0.36      230  |   -0.34 2018 |   -0.02 1635 |   -6.60 2119 |  Manhattan
1905  Grant Best                =  -0.36      226  |   -0.45 2145 |   +0.09 1489 |   -2.90 1826 |  Air Force
1906  Zach Matulu               =  -0.36      151  |   +0.07 1540 |   -0.43 2159 |   -1.84 1732 |  UAlbany
1907  Chidi Chiakwelu           =  -0.36      130  |   +0.09 1514 |   -0.45 2185 |   -9.33 2348 |  Presbyterian
1908  Kam Sanders               =  -0.36      243  |   +1.17  493 |   -1.53 3004 |   -3.55 1879 |  Air Force
1909  Manasseh Stackhouse       =  -0.36      137  |   +0.46 1091 |   -0.82 2568 |   -2.96 1830 |  IU Indy
1910  Tate McCubbin             =  -0.36      153  |   +1.25  448 |   -1.61 3037 |   -5.49 2032 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Noah Williams             =  -0.36      158  |   -1.45 2970 |   +1.09  436 |   -4.58 1954 |  Bradley
1912  Kwame Evans Jr.           =  -0.36      147  |   -1.16 2813 |   +0.80  669 |   +2.41 1341 |  Villanova
1913  Dezdrick Lindsay          =  -0.36      138  |   +0.07 1542 |   -0.43 2161 |   -4.84 1978 |  Kansas St.
1914  Luke Susko                =  -0.36      128  |   +0.09 1517 |   -0.46 2187 |   -1.10 1662 |  Southern Ill.
1915  Micah Smith               =  -0.36      117  |   -0.39 2075 |   +0.03 1572 |   -9.91 2398 |  West Ga.
1916  Binael Basil              =  -0.36       99  |   -0.77 2494 |   +0.41 1083 |  -11.68 2513 |  A&M-Corpus Christi
1917  Michelangelo Oberti       =  -0.36      179  |   +0.85  735 |   -1.21 2862 |   +0.20 1538 |  Boston U.
1918  Miguel Allen              =  -0.37       72  |   -0.32 1984 |   -0.05 1674 |   -0.85 1641 |  Charlotte
1919  Treyson Anderson          =  -0.37      143  |   +0.35 1222 |   -0.72 2474 |   +6.30 1024 |  Butler
1920  Isaiah Abraham            =  -0.37      210  |   +0.17 1440 |   -0.54 2283 |   -2.55 1801 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Felipe Quinones           =  -0.37      214  |   +0.83  748 |   -1.20 2856 |   +1.22 1450 |  Fla. Atlantic
1922  Trey Brown                =  -0.37      169  |   -1.51 3003 |   +1.14  387 |  -10.40 2424 |  N.C. Central
1923  Holden Pierre-Louis       =  -0.37       60  |   -0.89 2610 |   +0.52  956 |  -10.61 2441 |  Quinnipiac
1924  Gustav Knudsen            =  -0.37      268  |   -1.00 2681 |   +0.63  832 |   +2.24 1352 |  San Francisco
1925  Bangot Dak                =  -0.37      118  |   -0.67 2375 |   +0.30 1231 |  +14.64  466 |  Vanderbilt
1926  Jaquan Johnson            =  -0.38      131  |   +0.11 1494 |   -0.49 2221 |   +2.49 1326 |  Iowa St.
1927  Ian Imegwu                =  -0.38       74  |   -0.23 1894 |   -0.15 1806 |   -2.65 1808 |  Cornell
1928  Tristan Vukotic           =  -0.38       65  |   -0.13 1781 |   -0.24 1942 |   -4.40 1942 |  Rice
1929  Rollie Castineyra         =  -0.38       60  |   -1.04 2719 |   +0.66  794 |   -0.50 1599 |  Massachusetts
1930  D'Aundre Samuels          =  -0.38       81  |   -0.75 2470 |   +0.37 1135 |   +1.48 1428 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Jaylen Colon              =  -0.38      262  |   -0.15 1799 |   -0.23 1918 |   -1.30 1681 |  App State
1932  Elijah Saunders           =  -0.38       71  |   -0.17 1825 |   -0.21 1893 |   -5.58 2040 |  Providence
1933  John Bol                  =  -0.38      168  |   -0.95 2647 |   +0.57  896 |   -0.06 1564 |  UCF
1934  Jamar Livingston          =  -0.39       96  |   -0.72 2429 |   +0.34 1178 |   -8.32 2267 |  Youngstown St.
1935  JoJo Wallace              =  -0.39      129  |   +0.51 1044 |   -0.89 2623 |   -2.71 1811 |  Sacred Heart
1936  Marin Petkov              =  -0.39       71  |   -0.60 2298 |   +0.22 1335 |   -2.84 1823 |  Ohio
1937  Josh Scott                =  -0.39      149  |   -0.26 1926 |   -0.12 1782 |  -10.73 2451 |  Lipscomb
1938  Dayton Williams           =  -0.39       77  |   -0.45 2154 |   +0.07 1513 |   -0.53 1603 |  Loyola Chicago
1939  Austin Ball               =  -0.39       97  |   -0.80 2530 |   +0.42 1076 |   -7.40 2184 |  Eastern Ky.
1940  Eddrin Bronson            =  -0.39      147  |   -0.87 2585 |   +0.48 1006 |   -0.81 1637 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Jason Singleton           =  -0.39      163  |   +0.31 1287 |   -0.69 2443 |   -5.23 2012 |  Harvard
1942  Max Ortega                =  -0.39       61  |   -0.67 2359 |   +0.28 1256 |  -13.16 2591 |  Loyola Maryland
1943  Malik Olafioye            =  -0.39      122  |   -0.33 2008 |   -0.06 1686 |  -10.22 2418 |  Chicago St.
1944  Junseok Yeo               =  -0.39      214  |   -1.49 2988 |   +1.10  421 |   +5.60 1082 |  Seattle U
1945  Kevin Kearney             =  -0.39       99  |   -0.03 1669 |   -0.36 2086 |  -10.43 2431 |  Manhattan
1946  Keshawn Fisher            =  -0.39      235  |   +0.95  650 |   -1.35 2931 |   -7.09 2154 |  Winthrop
1947  Jaylin Craine             =  -0.39       66  |   -1.21 2840 |   +0.81  658 |  -22.19 2982 |  Alcorn
1948  Mikey Williams            =  -0.39       98  |   -1.54 3015 |   +1.15  383 |   -7.62 2204 |  Sacramento St.
1949  Zach Howell               =  -0.39      197  |   +0.88  706 |   -1.27 2901 |   +0.28 1528 |  Bowling Green
1950  Jinup Dobuol              =  -0.40       67  |   -0.97 2663 |   +0.58  887 |  -15.15 2710 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Evan Ramsey               =  -0.40      109  |   -0.45 2144 |   +0.05 1546 |   -8.92 2318 |  Wofford
1952  Eian Elmer                =  -0.40      149  |   -1.05 2724 |   +0.65  811 |   +7.53  939 |  Wisconsin
1953  Jeremiah Johnson          =  -0.40       86  |   -0.18 1838 |   -0.22 1902 |   -0.96 1652 |  Tulsa
1954  Robert Jennings           =  -0.40       96  |   -0.59 2273 |   +0.18 1384 |   +0.76 1479 |  Maryland
1955  JaVar Daniel              =  -0.41       68  |   -0.46 2162 |   +0.06 1533 |   -4.70 1963 |  Tarleton St.
1956  David Simon               =  -0.41      118  |   -0.13 1779 |   -0.28 1983 |  -13.54 2613 |  West Ga.
1957  Rene D'Amelio             =  -0.41      105  |   -0.55 2241 |   +0.14 1431 |   -5.99 2066 |  California Baptist
1958  Eze Wali                  =  -0.41      165  |   -0.15 1794 |   -0.26 1964 |   -5.23 2011 |  West Florida
1959  Aidan Losiewicz           =  -0.41       89  |   +0.03 1593 |   -0.44 2170 |   -9.43 2356 |  New Haven
1960  Mambourou Mara            =  -0.41      116  |   -0.23 1891 |   -0.18 1862 |   +2.77 1300 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Teshaun Steele            =  -0.41      196  |   -1.22 2850 |   +0.81  661 |   -6.96 2150 |  New Haven
1962  Amari McCottry            =  -0.41      233  |   -1.31 2902 |   +0.89  586 |   -0.68 1621 |  Saint Louis
1963  Ty Davis                  =  -0.41      150  |   +0.88  708 |   -1.29 2912 |   -1.89 1737 |  Samford
1964  Isaiah Kalala             =  -0.41       61  |   -0.67 2363 |   +0.26 1287 |   -7.83 2220 |  Longwood
1965  Miles Rose                =  -0.41       96  |   +1.09  541 |   -1.50 2999 |   -2.22 1766 |  UAlbany
1966  Evan Haywood              =  -0.42      184  |   +0.87  716 |   -1.29 2910 |   -1.01 1658 |  Pepperdine
1967  Julius Halaifonua         =  -0.42      178  |   +0.23 1369 |   -0.65 2392 |   +8.01  909 |  Oklahoma St.
1968  Latief Lorenzano-White    =  -0.42      186  |   -0.17 1828 |   -0.24 1940 |   -2.48 1795 |  Drexel
1969  Amar Hot                  =  -0.42      101  |   +0.43 1125 |   -0.85 2595 |  -11.53 2498 |  East Texas A&M
1970  Michael Montano           =  -0.42       72  |   -0.41 2096 |   -0.02 1627 |   -8.87 2308 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Brandon Rechsteiner       =  -0.42      262  |   -0.01 1636 |   -0.42 2140 |   -3.80 1902 |  Kansas St.
1972  Jalen Lyn                 =  -0.43      126  |   +0.44 1120 |   -0.86 2603 |   -5.82 2052 |  Little Rock
1973  Farouk Muntari            =  -0.43       77  |   -1.12 2781 |   +0.70  765 |   -5.78 2048 |  Delaware St.
1974  Josiah LeGree             =  -0.43      125  |   +0.53 1025 |   -0.96 2691 |   -3.53 1874 |  UTSA
1975  Dayton Forsythe           =  -0.43       83  |   -0.51 2207 |   +0.08 1501 |   +3.74 1237 |  Oklahoma
1976  Kingston McKoy            =  -0.43      150  |   -0.96 2648 |   +0.52  957 |   -4.01 1916 |  Colgate
1977  Linus Holmstrom           =  -0.43      143  |   +0.21 1385 |   -0.65 2394 |   -7.48 2197 |  Youngstown St.
1978  Anthony Thompson          =  -0.43      160  |   -0.47 2165 |   +0.03 1568 |   +6.68  987 |  Ohio St.
1979  Connor Dow                =  -0.43       87  |   +0.10 1504 |   -0.54 2284 |   -7.42 2185 |  Oral Roberts
1980  SIMMMARTEN.SAADI          =  -0.44       71  |   +0.46 1086 |   -0.90 2630 |   -9.04 2330 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Landyn Colyer             =  -0.44      147  |   -0.72 2426 |   +0.28 1254 |   -2.44 1788 |  Middle Tenn.
1982  Mike Price                =  -0.44      217  |   +0.69  875 |   -1.13 2816 |  -11.52 2497 |  Chicago St.
1983  Trey Lewis                =  -0.44      140  |   -0.05 1688 |   -0.39 2112 |   -9.33 2349 |  Ball St.
1984  Chase Cormier             =  -0.44      153  |   -0.20 1862 |   -0.24 1933 |   -4.50 1951 |  The Citadel
1985  Jayden Cooper             =  -0.44      140  |   -1.45 2972 |   +1.01  487 |   -5.15 2005 |  ETSU
1986  Davis Kern                =  -0.44      204  |   +0.24 1360 |   -0.68 2428 |   -0.64 1616 |  South Dakota St.
1987  Chancellor Perkins        =  -0.44       82  |   -0.16 1809 |   -0.28 1990 |   -7.32 2177 |  Grambling
1988  Alexander Lesburt Jr.     =  -0.44      241  |   -0.34 2020 |   -0.10 1745 |   -4.21 1925 |  Merrimack
1989  Antoine Arnett            =  -0.44       64  |   -0.76 2483 |   +0.32 1201 |   -4.36 1938 |  IU Indy
1990  John Squire               =  -0.45      197  |   -0.94 2640 |   +0.49  989 |   -1.09 1661 |  New Hampshire


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Jackson Paveletzke        =  -0.45      194  |   +0.36 1213 |   -0.81 2554 |   +1.11 1460 |  Ohio
1992  Trey Campbell             =  -0.45      202  |   -0.69 2393 |   +0.24 1310 |   +0.79 1477 |  Utah
1993  Tim Hall Jr.              =  -0.45       91  |   -0.80 2520 |   +0.35 1165 |   -7.44 2189 |  West Florida
1994  Jalen Langsy              =  -0.45      332  |   +0.41 1156 |   -0.86 2602 |   -1.33 1684 |  South Alabama
1995  Daylon Dickerson          =  -0.45      145  |   +0.11 1499 |   -0.56 2309 |   -5.56 2038 |  West Florida
1996  Patrick Tivnan Jr.        =  -0.45       97  |   -0.33 2002 |   -0.12 1783 |   +0.46 1511 |  Dartmouth
1997  Danilo Jovanovich         =  -0.46      233  |   +0.04 1582 |   -0.49 2227 |  -12.99 2585 |  Milwaukee
1998  Alier Maluk               =  -0.46       78  |   -0.36 2035 |   -0.10 1748 |   -6.66 2124 |  McNeese
1999  Jackson Kiss              =  -0.46      132  |   -0.41 2103 |   -0.05 1680 |   -2.73 1814 |  UNLV
2000  Melvin Bell Jr.           =  -0.46      220  |   -0.13 1775 |   -0.34 2058 |   -7.46 2193 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Jack Payne                =  -0.46      215  |   -0.44 2128 |   -0.03 1652 |   -8.87 2311 |  Long Beach St.
2002  Lyndell Buckingham Jr.    =  -0.46       77  |   -0.20 1864 |   -0.26 1962 |  -15.35 2720 |  Jacksonville
2003  Anthony Gause             =  -0.46       86  |   -0.06 1701 |   -0.40 2125 |  -22.97 3009 |  Prairie View
2004  Pharrel Payne             =  -0.46      197  |   -0.33 2009 |   -0.13 1796 |   +0.29 1527 |  Maryland
2005  Jasraj Gill               =  -0.47      225  |   -0.15 1801 |   -0.31 2034 |   -3.27 1851 |  Lafayette
2006  Kilian Brockhoff          =  -0.47       74  |   -0.25 1910 |   -0.22 1901 |   -4.78 1970 |  Eastern Mich.
2007  Zach Trezvant             =  -0.47       60  |   -0.76 2479 |   +0.29 1240 |  -15.97 2744 |  Eastern Wash.
2008  Ruey Ruey                 =  -0.47      188  |   -0.30 1962 |   -0.17 1845 |   -7.19 2163 |  Niagara
2009  Cameron Holmes            =  -0.47      121  |   +0.23 1372 |   -0.70 2449 |   +4.38 1175 |  Arizona
2010  Jack Smiley               =  -0.47      199  |   -0.23 1893 |   -0.24 1939 |   -1.18 1671 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Mac Wrecke                =  -0.47       70  |   -1.43 2963 |   +0.96  528 |  -13.86 2636 |  Green Bay
2012  Josiah Johnson            =  -0.48      121  |   -0.72 2422 |   +0.24 1311 |   -4.96 1990 |  UC Irvine
2013  Liam McChesney            =  -0.48      126  |   +0.27 1326 |   -0.75 2496 |   -7.91 2228 |  Manhattan
2014  Trey Boyd III             =  -0.49       80  |   -0.42 2114 |   -0.07 1699 |  -12.46 2550 |  Hofstra
2015  Lucius Gibson-Savadel     =  -0.49      174  |   -0.47 2169 |   -0.02 1630 |  -19.02 2882 |  UMES
2016  Brooklyn Hicks            =  -0.49      145  |   -0.60 2291 |   +0.11 1467 |   -4.73 1967 |  CSUN
2017  Jordan Clark              =  -0.49      120  |   -0.67 2361 |   +0.17 1397 |  -12.30 2542 |  Montana
2018  Samuel Dada               =  -0.50      109  |   +0.67  895 |   -1.17 2833 |   -9.06 2331 |  Western Caro.
2019  Victor Valdes             =  -0.50      157  |   +0.07 1544 |   -0.57 2313 |   +6.74  984 |  Georgia Tech
2020  Ray Adams                 =  -0.50       89  |   +0.30 1297 |   -0.80 2546 |   +2.37 1342 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Bennett Basich            =  -0.50      125  |   -0.98 2670 |   +0.48  999 |   -3.53 1875 |  NIU
2022  Roddy Gayle Jr.           =  -0.50      196  |   -0.26 1929 |   -0.24 1932 |   -0.41 1588 |  Michigan
2023  Drew Steffe               =  -0.50      178  |   -0.16 1810 |   -0.34 2062 |   -8.88 2312 |  Buffalo
2024  Jadin Collins-Roberts     =  -0.50      204  |   -0.75 2473 |   +0.25 1292 |   -2.16 1759 |  Marist
2025  Isaac Dye                 =  -0.50      145  |   +0.87  726 |   -1.37 2939 |   -6.16 2086 |  Abilene Christian
2026  Jeremiah Jenkins          =  -0.50      242  |   -0.53 2225 |   +0.02 1574 |   -1.85 1733 |  Brown
2027  Ethan Griffin             =  -0.50       98  |   -0.67 2372 |   +0.17 1404 |  -21.94 2971 |  Alcorn
2028  ND Okafor                 =  -0.51      120  |   -1.43 2964 |   +0.92  559 |   +2.41 1340 |  Mississippi St.
2029  Bobby Montgomery Jr.      =  -0.51      155  |   -1.04 2718 |   +0.53  947 |   -4.65 1960 |  Binghamton
2030  Michael Collins           =  -0.51       73  |   +0.15 1456 |   -0.66 2401 |   -0.41 1587 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Tiernan Stynes            =  -0.51      134  |   +0.37 1194 |   -0.88 2619 |   -3.07 1844 |  Cal St. Fullerton
2032  Huascar Cuevas            =  -0.51       63  |   -0.73 2448 |   +0.22 1332 |   -1.87 1736 |  FIU
2033  Justin Burns              =  -0.51      126  |   -0.44 2134 |   -0.07 1718 |   +0.54 1500 |  Drake
2034  Cutter Sisk               =  -0.51      157  |   +0.42 1143 |   -0.93 2665 |   -7.62 2205 |  Wofford
2035  CJ Happy                  =  -0.51       90  |   -0.94 2642 |   +0.43 1064 |   -2.66 1809 |  Princeton
2036  Xavier Booker             =  -0.52       94  |   -0.46 2156 |   -0.06 1688 |   +3.67 1243 |  UCLA
2037  Adam Oumiddoch            =  -0.52      112  |   +0.51 1042 |   -1.03 2755 |   +4.39 1174 |  Villanova
2038  PJ Farmer                 =  -0.52      115  |   +1.16  498 |   -1.68 3065 |   -7.91 2227 |  Southeast Mo. St.
2039  Baboucarr Njie            =  -0.52      130  |   -0.77 2492 |   +0.25 1293 |   -2.25 1768 |  Temple
2040  Chace Watley              =  -0.52      242  |   +0.43 1128 |   -0.95 2680 |   -6.59 2118 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Jordyn Kee                =  -0.52       92  |   -0.77 2488 |   +0.24 1304 |   -6.55 2114 |  Radford
2042  Ali Diouf                 =  -0.52       84  |   +0.24 1355 |   -0.77 2514 |   -9.00 2327 |  Quinnipiac
2043  Bryson Wheatfall          =  -0.52       80  |   -0.87 2591 |   +0.35 1166 |  -12.50 2553 |  A&M-Corpus Christi
2044  Ethan Marten-Coney        =  -0.53       67  |   -0.54 2239 |   +0.02 1590 |  -14.82 2693 |  Bucknell
2045  Tristan Thompson          =  -0.53      179  |   -1.27 2879 |   +0.74  727 |   -9.27 2345 |  Coastal Carolina
2046  Aiden Disu                =  -0.53      171  |   -1.09 2759 |   +0.56  918 |   -3.05 1840 |  Iona
2047  Cameron Grant             =  -0.53      179  |   +0.20 1405 |   -0.73 2481 |   -6.79 2134 |  UNC Greensboro
2048  Jackson Cooper            =  -0.53      170  |   -0.40 2091 |   -0.13 1790 |   -4.72 1966 |  Indiana St.
2049  MJ Russell                =  -0.53      122  |   -0.34 2019 |   -0.19 1874 |   -1.11 1663 |  SFA
2050  Isaiah Coleman            =  -0.53      159  |   +0.54 1006 |   -1.08 2786 |   -0.43 1591 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Eoin Dillon               =  -0.54      109  |   -0.36 2039 |   -0.18 1850 |   -2.64 1806 |  Belmont
2052  Sebastian Robinson        =  -0.54      117  |   +0.95  654 |   -1.49 2993 |  -12.24 2538 |  A&M-Corpus Christi
2053  Jonathan Sanderson        =  -0.54      127  |   -0.29 1951 |   -0.25 1946 |   +4.76 1145 |  Notre Dame
2054  Quinn Gibson              =  -0.54      152  |   +0.53 1034 |   -1.07 2776 |   -2.39 1781 |  Cornell
2055  Thomas Batties II         =  -0.54      220  |   -1.19 2827 |   +0.65  813 |   -6.39 2100 |  Harvard
2056  Freddie Dilione V         =  -0.54      153  |   -1.79 3088 |   +1.25  331 |   +5.22 1109 |  Georgia
2057  Daniel Rouzan             =  -0.54      137  |   +0.22 1376 |   -0.77 2513 |  -14.21 2655 |  Bethune-Cookman
2058  Trevor Frank              =  -0.54       64  |   -0.81 2532 |   +0.26 1284 |  -11.88 2523 |  Portland St.
2059  DeAndre Craig             =  -0.55      187  |   +0.92  678 |   -1.47 2988 |   -1.79 1726 |  Purdue Fort Wayne
2060  Chance Puryear            =  -0.55      139  |   -0.11 1747 |   -0.44 2168 |   -5.50 2033 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Cam Gillus                =  -0.55      206  |   -0.87 2593 |   +0.32 1197 |   -1.37 1687 |  Howard
2062  Aidan Braccia             =  -0.55       78  |   -0.06 1695 |   -0.49 2224 |   -0.69 1623 |  San Francisco
2063  Brock Vice                =  -0.55      177  |   +0.67  899 |   -1.22 2865 |   -5.66 2044 |  Kansas St.
2064  Bol Dengdit               =  -0.55      161  |   -0.37 2054 |   -0.18 1853 |   -0.05 1561 |  Hawaii
2065  Isaiah Manning            =  -0.55      135  |   -0.69 2389 |   +0.13 1439 |   -8.56 2288 |  Western Caro.
2066  Sentinel Moore            =  -0.56      134  |   -0.09 1724 |   -0.46 2190 |   -5.30 2015 |  Campbell
2067  Quentin Duncan            =  -0.56       96  |   -0.38 2064 |   -0.18 1852 |  -13.80 2633 |  NJIT
2068  Trey Beamer               =  -0.56      204  |   -0.48 2178 |   -0.08 1720 |   +1.29 1445 |  FIU
2069  JaQualon "JQ" Roberts     =  -0.56       92  |   -0.89 2605 |   +0.33 1193 |   +2.54 1320 |  Davidson
2070  Anquan Boldin Jr.         =  -0.56      135  |   +0.08 1529 |   -0.64 2390 |  -13.21 2595 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Tyrin Jones               =  -0.56      240  |   +0.21 1394 |   -0.77 2508 |   -2.14 1757 |  UNLV
2072  Samuel Mbingazo           =  -0.56       88  |   -0.21 1872 |   -0.35 2070 |  -14.60 2679 |  Jacksonville
2073  Abdou Toure               =  -0.56       85  |   -0.20 1867 |   -0.35 2079 |   +7.17  961 |  Arkansas
2074  Demari Williams           =  -0.56       73  |   +0.17 1436 |   -0.73 2480 |   -3.95 1911 |  UTSA
2075  PHOENIX.WOODSON           =  -0.56       82  |   -0.17 1820 |   -0.39 2110 |   -7.42 2187 |  New Mexico St.
2076  Alex Harper               =  -0.56      124  |   -0.02 1646 |   -0.54 2287 |   -5.22 2009 |  Charleston So.
2077  Andy Sigiscar             =  -0.56      129  |   -0.79 2507 |   +0.23 1326 |   +1.24 1449 |  LMU (CA)
2078  Larry Hughes II           =  -0.56      122  |   -0.82 2547 |   +0.26 1280 |   -8.87 2310 |  Sacramento St.
2079  Brennan Miller            =  -0.56      142  |   +0.28 1319 |   -0.84 2588 |   -9.50 2365 |  SIUE
2080  Alex Godley               =  -0.57      153  |   +0.46 1083 |   -1.03 2752 |   -8.03 2238 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Rickey Bradley            =  -0.57      219  |   -0.53 2226 |   -0.04 1660 |   -2.01 1745 |  VMI
2082  KC Ugwuakazi              =  -0.57      124  |   -0.39 2069 |   -0.18 1861 |  -13.84 2634 |  Robert Morris
2083  Bukky Oboye               =  -0.57      120  |   +0.17 1444 |   -0.74 2485 |   +2.81 1299 |  Auburn
2084  Kerrington Kiel           =  -0.57      188  |   +0.23 1365 |   -0.80 2551 |   -8.02 2237 |  Troy
2085  Jordan Gabriel            =  -0.57      158  |   -0.24 1905 |   -0.33 2046 |   -2.76 1819 |  Marist
2086  Jeremiah Evans            =  -0.57       70  |   -0.88 2596 |   +0.31 1221 |  -15.29 2716 |  Louisiana
2087  Noah Treadwell            =  -0.57      172  |   -0.67 2367 |   +0.10 1472 |   -7.42 2188 |  South Carolina St.
2088  Kelvin Amoako             =  -0.57      159  |   -0.20 1857 |   -0.37 2096 |   -7.62 2206 |  Youngstown St.
2089  Ogbe Uagboe               =  -0.58       95  |   -0.57 2258 |   -0.01 1617 |  -10.50 2435 |  Cleveland St.
2090  Jamari Piercy             =  -0.58      132  |   -1.39 2941 |   +0.82  654 |  -17.34 2812 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Kedrick Curtis            =  -0.58      178  |   +1.78  201 |   -2.36 3165 |   -4.79 1972 |  Sacred Heart
2092  Andrew Alia               =  -0.58      216  |   +0.38 1188 |   -0.96 2688 |   -2.13 1756 |  Drake
2093  Kenyata Carbon            =  -0.58       88  |   +0.78  803 |   -1.36 2936 |   -9.66 2377 |  Morehead St.
2094  Zion Ibekwe               =  -0.58       62  |   -0.40 2090 |   -0.18 1857 |  -14.19 2654 |  Hampton
2095  Japhet Moupadele          =  -0.58      119  |   -0.73 2437 |   +0.14 1426 |   -9.79 2387 |  Youngstown St.
2096  Tyler Kropp               =  -0.58      115  |   -1.15 2799 |   +0.56  909 |   -3.14 1848 |  Washington St.
2097  Adante’ Holiman           =  -0.59      170  |   +0.60  963 |   -1.18 2843 |   +1.95 1380 |  Old Dominion
2098  Zion Stanford             =  -0.59      266  |   -0.49 2187 |   -0.10 1751 |   +2.41 1339 |  Towson
2099  Anthony Ruffolo           =  -0.60      266  |   -0.28 1946 |   -0.32 2043 |   -2.51 1796 |  Charleston So.
2100  Preston Vandermyde        =  -0.60      115  |   -0.12 1767 |   -0.48 2210 |  -17.47 2817 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Gus Etchison              =  -0.60      173  |   +0.36 1214 |   -0.96 2685 |   -4.45 1944 |  IU Indy
2102  Nic Codie                 =  -0.60       90  |   -1.33 2920 |   +0.73  732 |   +2.22 1353 |  SMU
2103  Joe Sayler                =  -0.60      234  |   +0.21 1386 |   -0.81 2560 |   -0.72 1626 |  South Dakota St.
2104  Trevor Roe                =  -0.60      245  |   -0.15 1793 |   -0.45 2186 |  -10.97 2466 |  Le Moyne
2105  Stefanos Spartalis        =  -0.60      214  |   -1.02 2698 |   +0.41 1079 |  -12.90 2576 |  Monmouth
2106  Derek Goodman             =  -0.61      186  |   +0.03 1584 |   -0.64 2387 |  -10.79 2455 |  Mercer
2107  Brandin Cummings          =  -0.61       99  |   +0.49 1067 |   -1.10 2793 |   -6.11 2077 |  Memphis
2108  Nate Malosa               =  -0.61      152  |   -1.29 2890 |   +0.68  784 |  -14.74 2688 |  Milwaukee
2109  Zion Wilburn              =  -0.61       61  |   -0.17 1816 |   -0.44 2174 |   -1.45 1697 |  Georgia St.
2110  Axton Perry               =  -0.61      103  |   +0.64  935 |   -1.24 2879 |   -9.51 2367 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Desmond Bellot Jr         =  -0.61       70  |   -1.46 2978 |   +0.85  620 |   -4.59 1957 |  Fordham
2112  Duran Parish              =  -0.61       67  |   -1.23 2854 |   +0.62  842 |  -24.03 3034 |  Southern U.
2113  Jordan Brathwaite         =  -0.61      238  |   -0.67 2360 |   +0.06 1531 |   -6.04 2070 |  Yale
2114  Jordan Stiemke            =  -0.61      254  |   +0.23 1375 |   -0.84 2584 |   -6.37 2099 |  Jacksonville St.
2115  Osiris Grady              =  -0.61      101  |   -1.06 2734 |   +0.44 1044 |   -9.51 2368 |  Sacramento St.
2116  Nas Hart                  =  -0.62      179  |   -0.41 2107 |   -0.20 1887 |   -3.58 1881 |  Quinnipiac
2117  Levi Valdo                =  -0.62      135  |   +0.15 1454 |   -0.77 2512 |   -8.30 2263 |  UNI
2118  Ebenezer Ogoh             =  -0.62       64  |   -0.22 1880 |   -0.40 2121 |  -19.33 2894 |  UMES
2119  Jae'Coby Osborne          =  -0.62      213  |   -0.63 2323 |   +0.01 1601 |   -7.12 2157 |  New Mexico St.
2120  Joshua Obiora             =  -0.62      183  |   -0.02 1647 |   -0.60 2347 |   -7.80 2218 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Isaiah Wilks              =  -0.63       98  |   -1.17 2816 |   +0.54  934 |  -14.49 2669 |  Louisiana
2122  Steele Venters            =  -0.63      161  |   +0.31 1275 |   -0.94 2671 |   +3.66 1245 |  Washington
2123  Ayuba Bryant Jr.          =  -0.64      178  |   -0.78 2502 |   +0.14 1429 |   -9.67 2378 |  North Florida
2124  Ethan Simmon              =  -0.64       93  |   -1.13 2787 |   +0.49  994 |   -3.03 1836 |  Stony Brook
2125  Zsombor Maronka           =  -0.64      101  |   +0.36 1211 |   -1.00 2725 |   +7.36  945 |  St. John's (NY)
2126  Lucas Scroggins           =  -0.64      132  |   -0.29 1957 |   -0.35 2068 |   +0.30 1524 |  UIC
2127  Jordyn Buchanan           =  -0.64      125  |   -0.48 2175 |   -0.17 1834 |   -1.61 1713 |  East Carolina
2128  Damone King               =  -0.65      127  |   -0.80 2519 |   +0.15 1423 |   -7.84 2221 |  Eastern Ky.
2129  Da'Mori Lytch             =  -0.65      137  |   -0.04 1683 |   -0.61 2353 |   -3.65 1888 |  App State
2130  Nes Emeneke               =  -0.65       85  |   -0.46 2161 |   -0.19 1872 |   -7.40 2183 |  UC Irvine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Tyler McKinley            =  -0.65       87  |   -0.70 2407 |   +0.05 1550 |   -1.31 1682 |  Charlotte
2132  David Bolden              =  -0.65      321  |   -0.51 2215 |   -0.14 1805 |  -11.97 2529 |  NJIT
2133  Makhai Valentine          =  -0.66      167  |   -0.71 2416 |   +0.05 1540 |   +9.12  831 |  George Mason
2134  JaJuan Nicholls           =  -0.66      142  |   -0.96 2657 |   +0.30 1229 |  -14.65 2683 |  Southern Utah
2135  Javon Bennett             =  -0.66       63  |   +0.30 1289 |   -0.97 2701 |   -0.74 1629 |  Gonzaga
2136  Luka Skoric               =  -0.66      107  |   -0.73 2441 |   +0.07 1516 |   +3.01 1282 |  San Diego St.
2137  Marcus Banks              =  -0.67      180  |   -0.59 2277 |   -0.07 1713 |   -3.97 1912 |  The Citadel
2138  Brady Shoulders           =  -0.67      220  |   +0.08 1538 |   -0.74 2490 |   -9.90 2397 |  Mercer
2139  Patrick McDonough         =  -0.67       65  |   -0.38 2062 |   -0.29 2001 |   -6.83 2136 |  Army West Point
2140  Jaevian Alston            =  -0.67       74  |   -0.57 2263 |   -0.09 1740 |  -12.38 2548 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Chance Trujillo           =  -0.67      186  |   -0.92 2632 |   +0.25 1288 |   -0.42 1589 |  Hawaii
2142  Andrej Acimovic           =  -0.67       74  |   -0.05 1687 |   -0.62 2365 |   -2.75 1818 |  Missouri St.
2143  Demetrius Lilley          =  -0.67      186  |   +0.22 1384 |   -0.89 2621 |   -2.09 1752 |  Binghamton
2144  Eric Mejia                =  -0.67       68  |   -0.56 2252 |   -0.11 1763 |   -5.33 2018 |  Fairfield
2145  Noah Shelby               =  -0.67      195  |   +0.01 1612 |   -0.68 2434 |   +0.54 1502 |  UT Arlington
2146  Adrame Diongue            =  -0.67      112  |   -0.63 2320 |   -0.05 1667 |  -10.06 2406 |  New Mexico St.
2147  Ashton Williamson         =  -0.67       95  |   -0.27 1945 |   -0.40 2120 |   -6.68 2126 |  Purdue Fort Wayne
2148  Cole Kirouac              =  -0.67       94  |   -1.06 2737 |   +0.39 1113 |   +3.82 1230 |  Georgia Tech
2149  Roger Fabrega Urpina      =  -0.68      251  |   +0.69  877 |   -1.37 2938 |   -0.77 1634 |  Fresno St.
2150  Will Shortt               =  -0.68      132  |   -0.75 2465 |   +0.07 1510 |  -12.12 2533 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Lincoln Goodwin           =  -0.68      191  |   +1.23  461 |   -1.90 3111 |   +0.92 1469 |  Kansas City
2152  Kaiden Myers              =  -0.68       74  |   -0.30 1968 |   -0.37 2097 |   -6.02 2067 |  Rice
2153  Ryan Agarwal              =  -0.68      192  |   -0.74 2460 |   +0.07 1518 |   -1.03 1659 |  Loyola Chicago
2154  Charles Barnes            =  -0.68      126  |   +0.06 1558 |   -0.74 2483 |   -7.99 2232 |  UNC Greensboro
2155  Jordi Rodriguez-Stegemeij =  -0.68       71  |   -0.45 2153 |   -0.23 1913 |   -1.73 1719 |  Charlotte
2156  Edouard Benoit            =  -0.68      180  |   +0.53 1027 |   -1.21 2859 |   -3.66 1889 |  Lehigh
2157  Colt Langdon              =  -0.68       85  |   -0.33 1997 |   -0.35 2082 |   -1.44 1695 |  Marshall
2158  Dragos Lungu              =  -0.68      218  |   +0.73  850 |   -1.41 2964 |   -0.45 1594 |  Fresno St.
2159  Aiden Derkack             =  -0.68      238  |   -0.21 1876 |   -0.47 2196 |   +1.72 1398 |  Dayton
2160  Isaac Taveras             =  -0.68      231  |   -1.71 3062 |   +1.03  471 |   -3.97 1913 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Noah Otshudi              =  -0.69      268  |   -1.06 2732 |   +0.37 1131 |   +2.24 1351 |  Marshall
2162  Armonii Benjamin          =  -0.69       78  |   -0.62 2308 |   -0.07 1710 |  -26.18 3085 |  Southern U.
2163  Cameron Williams          =  -0.69       79  |   +0.58  980 |   -1.27 2895 |  -10.86 2462 |  Kent St.
2164  Jaden Newell              =  -0.69       70  |   +0.38 1192 |   -1.06 2772 |  -17.75 2826 |  Jacksonville
2165  Ralfs Rudusans            =  -0.69      100  |   -0.88 2601 |   +0.19 1366 |   -7.23 2167 |  Lehigh
2166  Jyi Dawkins               =  -0.69       90  |   +0.10 1507 |   -0.79 2538 |   -9.96 2401 |  Wofford
2167  Leandro Gysel             =  -0.69      188  |   -0.89 2609 |   +0.20 1355 |  -11.49 2494 |  Le Moyne
2168  Jaelon Germany            =  -0.69      213  |   -0.79 2518 |   +0.11 1470 |   -8.24 2257 |  Holy Cross
2169  Mathis Courbon            =  -0.69      101  |   -1.07 2739 |   +0.38 1124 |   +5.87 1060 |  Murray St.
2170  Sam Donald                =  -0.69      267  |   +0.87  713 |   -1.56 3020 |  -11.58 2505 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  JJ Kelly                  =  -0.69      181  |   -0.48 2179 |   -0.21 1894 |   -2.17 1760 |  UTSA
2172  Jotham Nweke              =  -0.69       95  |   -0.09 1721 |   -0.60 2343 |   +0.24 1532 |  Old Dominion
2173  Jackson Holcombe          =  -0.69      164  |   -1.25 2867 |   +0.56  912 |   -0.50 1598 |  Utah
2174  Oskar Stumer              =  -0.69      141  |   -0.89 2608 |   +0.20 1365 |  -12.46 2551 |  Denver
2175  Ethan Greenberg           =  -0.69      121  |   +0.17 1439 |   -0.87 2604 |   -7.21 2166 |  Air Force
2176  Daniil Glazkov            =  -0.70       95  |   -1.15 2804 |   +0.46 1030 |   -7.59 2203 |  Vermont
2177  Justin Houser             =  -0.70      134  |   +0.00 1627 |   -0.70 2455 |   -6.84 2138 |  FGCU
2178  Isaiah Carroll            =  -0.70       78  |   -0.60 2286 |   -0.10 1752 |   -8.19 2251 |  Penn
2179  Bryson Bahl               =  -0.70       63  |   +0.26 1328 |   -0.97 2696 |   -6.88 2140 |  Drake
2180  Cameron Love              =  -0.70       78  |   +0.25 1340 |   -0.96 2684 |   -3.64 1885 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Jacob Zhu                 =  -0.71      123  |   +0.50 1051 |   -1.21 2860 |  -10.17 2412 |  Western Caro.
2182  Ty Tabales                =  -0.71      155  |   -0.64 2339 |   -0.06 1696 |   -5.93 2060 |  Bryant
2183  Demar Burton              =  -0.71       94  |   -0.13 1778 |   -0.58 2327 |  -24.90 3059 |  Eastern Ill.
2184  AJ Abrams                 =  -0.71      134  |   -0.40 2089 |   -0.31 2030 |  -22.70 2998 |  Mississippi Val.
2185  Dalton Scantlebury        =  -0.71      102  |   -0.22 1877 |   -0.50 2234 |   -5.51 2035 |  Penn
2186  Aaron Womack III          =  -0.71      124  |   -1.03 2705 |   +0.31 1211 |  -14.84 2695 |  Milwaukee
2187  Tuscan Onuoha             =  -0.72       63  |   -0.86 2578 |   +0.14 1428 |  -24.05 3035 |  Florida A&M
2188  Jacob Huggins             =  -0.72      129  |   -0.27 1943 |   -0.44 2172 |   -3.48 1870 |  Princeton
2189  Jacob Taylor              =  -0.72      233  |   -1.26 2871 |   +0.54  944 |   -3.60 1883 |  Charleston So.
2190  Alexander Daushvili       =  -0.72      158  |   -0.74 2458 |   +0.02 1587 |   -4.12 1920 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Riley Massey              =  -0.72      241  |   -0.55 2244 |   -0.17 1841 |   -7.45 2191 |  North Dakota St.
2192  Peyton Heiss              =  -0.72      137  |   -0.77 2490 |   +0.05 1542 |   -4.45 1945 |  IU Indy
2193  Tucker Anderson           =  -0.72       98  |   -0.20 1861 |   -0.52 2262 |   -9.20 2341 |  Central Ark.
2194  James Morrow              =  -0.72      104  |   -0.49 2192 |   -0.23 1921 |  -14.45 2665 |  Jacksonville
2195  Kayden Allen              =  -0.72      104  |   -0.30 1961 |   -0.43 2150 |   +3.21 1263 |  Georgia Tech
2196  Hassan Washington         =  -0.72       95  |   -0.61 2301 |   -0.11 1769 |   -7.92 2230 |  Grambling
2197  AJ Patterson              =  -0.72      105  |   -0.12 1761 |   -0.61 2356 |   -8.57 2290 |  Air Force
2198  Brannon Martinsen         =  -0.72       80  |   -0.92 2628 |   +0.19 1372 |   +1.48 1427 |  San Diego
2199  Bo Aldridge               =  -0.73      171  |   +0.01 1610 |   -0.74 2487 |  -10.12 2411 |  East Texas A&M
2200  Neo Avdalas               =  -0.73      100  |   -0.15 1789 |   -0.58 2329 |   +2.32 1345 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Spence Wewe               =  -0.73      109  |   -0.53 2223 |   -0.20 1883 |   -9.59 2376 |  Hofstra
2202  Oliver Kullamäe           =  -0.73      116  |   +0.13 1480 |   -0.86 2597 |   -0.32 1575 |  San Jose St.
2203  Tim Walker                =  -0.73      129  |   -0.81 2539 |   +0.08 1500 |   -9.02 2328 |  New Haven
2204  Cbo Newton                =  -0.73      103  |   -0.25 1914 |   -0.48 2217 |   -7.29 2175 |  Tennessee Tech
2205  Meechie White             =  -0.73       94  |   -0.44 2137 |   -0.29 2006 |   -7.24 2169 |  Indiana St.
2206  Eli Wilborn               =  -0.74      119  |   -1.11 2770 |   +0.37 1136 |   -6.74 2132 |  Merrimack
2207  Ziyade Ndancky            =  -0.74      167  |   -0.45 2143 |   -0.29 2008 |  -16.70 2777 |  ULM
2208  Alton Hamilton IV         =  -0.74      194  |   -1.12 2780 |   +0.38 1118 |  -14.29 2658 |  Eastern Wash.
2209  Jacob Furphy              =  -0.74       86  |   +0.30 1299 |   -1.04 2761 |   +0.60 1494 |  Boston College
2210  Treysen Eaglestaff        =  -0.74      141  |   +0.44 1110 |   -1.19 2845 |   -6.45 2106 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Ja'Corey Lipkins          =  -0.74      175  |   -0.29 1953 |   -0.45 2183 |   -8.56 2286 |  UNC Asheville
2212  Jamarion Batemon          =  -0.74      170  |   -0.41 2110 |   -0.33 2048 |   +4.22 1193 |  Iowa St.
2213  Brendan Martin            =  -0.74       61  |   -0.72 2425 |   -0.02 1641 |   -7.16 2159 |  Air Force
2214  Zoumana Traore            =  -0.74      157  |   -2.02 3126 |   +1.28  308 |   -8.79 2303 |  New Haven
2215  Truman Claytor IV         =  -0.74      304  |   -0.98 2669 |   +0.24 1313 |   -2.96 1831 |  Ga. Southern
2216  Stef van Bussel           =  -0.74      132  |   +0.67  901 |   -1.41 2966 |   -3.03 1839 |  South Dakota
2217  Marcus Whitlock           =  -0.75      136  |   +0.44 1114 |   -1.19 2848 |   -3.82 1903 |  Middle Tenn.
2218  Zion Sensley              =  -0.75      256  |   -0.23 1895 |   -0.52 2256 |   +1.86 1389 |  LMU (CA)
2219  Ryan Abelman              =  -0.75      194  |   +0.97  637 |   -1.72 3079 |  -11.89 2525 |  Northern Ariz.
2220  Junior Sileu              =  -0.75       72  |   -0.76 2482 |   +0.01 1594 |  -16.11 2748 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Dhani Miller              =  -0.75      140  |   -0.91 2626 |   +0.16 1412 |   -8.23 2254 |  Kent St.
2222  Clem Edomwonyin           =  -0.75      105  |   -0.33 2001 |   -0.43 2151 |   -7.18 2161 |  Drexel
2223  Matthew Zobrist           =  -0.75       84  |   -0.19 1843 |   -0.57 2317 |   -5.83 2054 |  Belmont
2224  Jaylen Curry              =  -0.76      190  |   -0.70 2398 |   -0.06 1689 |   +6.94  975 |  Virginia Tech
2225  Mason Abittan             =  -0.76      184  |   +0.82  759 |   -1.58 3026 |  -13.62 2618 |  Weber St.
2226  Cameron Hiatt             =  -0.76      147  |   +0.10 1512 |   -0.86 2599 |   -6.13 2081 |  Dartmouth
2227  Jalin Holland             =  -0.76      163  |   -0.95 2646 |   +0.19 1370 |   -2.44 1790 |  Colorado
2228  Brock Felder              =  -0.76       73  |   +0.94  660 |   -1.70 3076 |  -16.18 2753 |  Weber St.
2229  Alec Anigbata             =  -0.76      167  |   -1.32 2911 |   +0.56  914 |   -0.53 1604 |  Utah
2230  Jaiun Simon               =  -0.76       80  |   -0.70 2399 |   -0.07 1705 |   -1.45 1696 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Tyrese Lacey              =  -0.76      117  |   +0.13 1472 |   -0.90 2625 |   -7.76 2214 |  Little Rock
2232  Gregory Lawson            =  -0.76       62  |   -0.57 2257 |   -0.20 1878 |   -6.45 2107 |  Eastern Mich.
2233  Chad Moodie               =  -0.76      185  |   -0.22 1881 |   -0.55 2289 |   -2.99 1834 |  App State
2234  Anthony Smith lll         =  -0.77      233  |   +1.31  413 |   -2.08 3133 |   -8.31 2266 |  Winthrop
2235  Liam Koelsch              =  -0.77      111  |   +0.05 1570 |   -0.82 2562 |   -9.55 2370 |  Northeastern
2236  Max Garcia-Plata          =  -0.77       95  |   -0.62 2310 |   -0.16 1825 |  -18.07 2836 |  UIW
2237  Owen Mackay               =  -0.78      184  |   -0.35 2028 |   -0.43 2156 |  -16.66 2772 |  Utah Tech
2238  Jack Whitbourn            =  -0.78      166  |   -0.02 1657 |   -0.75 2498 |   -0.76 1632 |  Fordham
2239  Cameron Ward              =  -0.78      136  |   -0.09 1726 |   -0.68 2424 |   +5.62 1081 |  Michigan St.
2240  Zack Parks                =  -0.78      188  |   -0.47 2167 |   -0.31 2024 |   -3.47 1868 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Markus Pastorcic-Straun   =  -0.78      116  |   +0.19 1414 |   -0.97 2698 |   -5.11 2002 |  IU Indy
2242  Ryder Bradley             =  -0.78      201  |   -0.19 1841 |   -0.59 2336 |  -19.26 2890 |  Oakland
2243  Julius Clark              =  -0.78       66  |   -1.00 2683 |   +0.22 1330 |  -14.23 2656 |  North Ala.
2244  Duor Duor                 =  -0.78      127  |   -0.94 2637 |   +0.16 1416 |  -11.65 2510 |  N.C. Central
2245  Qadir Martin              =  -0.78       98  |   -0.26 1932 |   -0.52 2255 |   -4.44 1943 |  Fairfield
2246  Tate Laczkowski           =  -0.78      164  |   -0.50 2196 |   -0.28 1989 |   -7.79 2217 |  Army West Point
2247  Carson Johnson            =  -0.78      204  |   -1.16 2812 |   +0.38 1125 |  -11.56 2501 |  Denver
2248  Gasper Skorjanc           =  -0.78      194  |   -1.77 3081 |   +0.99  504 |   -9.50 2366 |  East Texas A&M
2249  Abdou Yadd                =  -0.78       69  |   +0.22 1377 |   -1.01 2737 |  -11.92 2526 |  Sacred Heart
2250  Sasha Savkov              =  -0.79      176  |   -0.41 2105 |   -0.38 2100 |   -1.21 1673 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Carlos Varela             =  -0.79      171  |   -0.44 2139 |   -0.35 2067 |  -13.11 2588 |  UMBC
2252  Amar Amkou                =  -0.79      104  |   -1.28 2889 |   +0.49  988 |   -7.21 2165 |  North Texas
2253  Shay Stephens             =  -0.79      137  |   -0.64 2336 |   -0.15 1813 |   -6.43 2102 |  Western Ill.
2254  Dom Aekins                =  -0.79      194  |   -0.83 2553 |   +0.04 1562 |   -8.44 2275 |  Youngstown St.
2255  Ahmad Torrence            =  -0.79       64  |   -0.80 2527 |   +0.01 1597 |  -19.35 2895 |  Norfolk St.
2256  Gage Howard               =  -0.79      105  |   -0.79 2509 |   -0.01 1616 |  -11.81 2520 |  Loyola Maryland
2257  Aleksander Pachucki       =  -0.79      306  |   +0.03 1597 |   -0.82 2566 |  -12.98 2583 |  Bucknell
2258  Dusan Eric                =  -0.80       77  |   -0.84 2564 |   +0.04 1556 |  -10.76 2453 |  Manhattan
2259  Jayden Williams           =  -0.80      170  |   -0.04 1678 |   -0.76 2503 |   -4.11 1919 |  Ga. Southern
2260  Uchenna Amene             =  -0.80       63  |   -0.67 2357 |   -0.13 1799 |  -10.27 2421 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Steven Solano             =  -0.80       63  |   -0.51 2212 |   -0.29 2007 |  -17.09 2798 |  Delaware
2262  Mason Blackwood           =  -0.81       77  |   -0.48 2180 |   -0.32 2044 |   -3.05 1841 |  St. Bonaventure
2263  Mateo Esmeraldo           =  -0.81      292  |   +0.30 1295 |   -1.11 2799 |  -10.65 2447 |  Lipscomb
2264  Jack Medalie              =  -0.81       84  |   -0.37 2051 |   -0.44 2167 |  -16.73 2781 |  Stonehill
2265  Bradey Henige             =  -0.81      171  |   +0.36 1208 |   -1.17 2839 |   -2.74 1817 |  Fresno St.
2266  Davis Molnar              =  -0.81       70  |   -1.69 3056 |   +0.88  599 |   -2.34 1777 |  Furman
2267  Isaac Ondekane            =  -0.82      141  |   +0.21 1401 |   -1.02 2745 |  -12.58 2557 |  Omaha
2268  Jacob Daniels             =  -0.82      211  |   +0.18 1432 |   -0.99 2719 |   -6.71 2128 |  Wofford
2269  Novak Manojlovic          =  -0.82      118  |   -0.57 2262 |   -0.24 1937 |   -9.81 2389 |  Manhattan
2270  Dylan Godfrey             =  -0.82      176  |   +0.11 1492 |   -0.93 2662 |   -3.94 1910 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Mathok Majok              =  -0.82       99  |   -0.13 1777 |   -0.69 2441 |   -8.90 2315 |  Charleston So.
2272  Will Davies               =  -0.82      270  |   +0.75  833 |   -1.57 3024 |   -3.45 1866 |  Vermont
2273  Samson Reilly             =  -0.82      154  |   +1.20  473 |   -2.03 3128 |   -7.38 2181 |  Sacred Heart
2274  EESHER.SINGH.SARAI        =  -0.83       99  |   +0.43 1135 |   -1.25 2884 |  -15.23 2712 |  Winthrop
2275  Jalyke Gaines-Wyatt       =  -0.83      297  |   -0.00 1634 |   -0.82 2574 |   -5.04 1995 |  Southern Miss.
2276  Corey Caulker             =  -0.83      169  |   -0.23 1896 |   -0.60 2339 |   -0.71 1625 |  FIU
2277  Ace Talbert               =  -0.83      142  |   -0.74 2461 |   -0.09 1730 |  -14.07 2648 |  Gardner-Webb
2278  Cristian Sanon            =  -0.83      168  |   -0.74 2456 |   -0.09 1739 |  -11.48 2492 |  N.C. Central
2279  Christian Jones           =  -0.83      109  |   -0.33 2003 |   -0.50 2241 |  -11.46 2489 |  Long Beach St.
2280  EJ Mosley                 =  -0.83      162  |   -0.12 1771 |   -0.71 2468 |   -3.10 1846 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Isaiah Brown              =  -0.83       79  |   +0.17 1447 |   -1.00 2728 |  -17.26 2805 |  North Florida
2282  Clayton Jewell            =  -0.83       93  |   -0.48 2183 |   -0.35 2075 |  -13.95 2639 |  Southeast Mo. St.
2283  Trevor Best               =  -0.84      198  |   -0.84 2563 |   +0.00 1607 |   +0.41 1519 |  East Carolina
2284  Steven Reynolds III       =  -0.84      117  |   -0.73 2439 |   -0.11 1768 |   -8.56 2289 |  California Baptist
2285  Derek Edmond              =  -0.84      223  |   -0.77 2491 |   -0.07 1712 |   -7.89 2225 |  USC Upstate
2286  Etienne Strothers         =  -0.85      157  |   -0.82 2549 |   -0.02 1640 |  -13.48 2610 |  Hampton
2287  Jalen StClair             =  -0.85       87  |   -0.37 2052 |   -0.48 2211 |  -10.77 2454 |  Delaware St.
2288  Mason Santiago            =  -0.85       60  |   -1.13 2786 |   +0.28 1262 |  -19.16 2885 |  Saint Peter's
2289  Gio Sanford               =  -0.85      108  |   -0.57 2259 |   -0.28 1985 |  -14.56 2677 |  Southeastern La.
2290  Davee Flowers             =  -0.85      109  |   -0.38 2060 |   -0.48 2206 |  -11.56 2500 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Kyle Marshall             =  -0.86      116  |   -0.73 2431 |   -0.13 1798 |  -15.40 2721 |  Bucknell
2292  Richie Rosa               =  -0.86      108  |   -1.28 2888 |   +0.42 1074 |  -17.05 2795 |  Rider
2293  Mooda Gittens             =  -0.86       70  |   +0.79  793 |   -1.65 3052 |  -12.92 2578 |  Sacred Heart
2294  Jaylan Ouwinga            =  -0.86      220  |   -1.15 2798 |   +0.28 1251 |   -4.37 1939 |  Toledo
2295  Lionel Larvadain          =  -0.86      102  |   -1.26 2868 |   +0.39 1101 |  -23.89 3031 |  Southern U.
2296  Chris Walker              =  -0.86      165  |   -0.91 2621 |   +0.05 1551 |  -16.65 2771 |  Norfolk St.
2297  Ryan Tolliver             =  -0.86      104  |   -0.70 2409 |   -0.16 1831 |  -16.24 2756 |  Northern Ky.
2298  Max Iversen               =  -0.87      269  |   +0.57  984 |   -1.44 2977 |   -7.68 2210 |  North Dakota St.
2299  Samuele Miccoli           =  -0.87      240  |   -0.66 2352 |   -0.21 1889 |   -8.69 2297 |  Niagara
2300  Ore Odutayo               =  -0.87      224  |   -0.52 2220 |   -0.35 2072 |   -4.66 1961 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  AJ Dixon                  =  -0.87       62  |   -0.60 2292 |   -0.27 1972 |   -9.75 2383 |  Utah Valley
2302  Brandon Stores Jr.        =  -0.87      214  |   -0.65 2341 |   -0.23 1915 |  -12.94 2580 |  NJIT
2303  Jarron Talley             =  -0.88       60  |   -0.56 2250 |   -0.32 2041 |  -21.24 2950 |  North Ala.
2304  Keyon Kensie Jr.          =  -0.88       67  |   +0.07 1541 |   -0.95 2676 |   -7.47 2196 |  Nevada
2305  Ty-Laur Johnson           =  -0.88      141  |   -0.71 2415 |   -0.17 1836 |  -17.50 2819 |  Tennessee St.
2306  Rajan Roberts             =  -0.88      116  |   +0.02 1603 |   -0.90 2635 |   -1.17 1670 |  Valparaiso
2307  Alfredo Addesa            =  -0.88       77  |   -0.45 2151 |   -0.43 2158 |  -10.65 2446 |  Lehigh
2308  Colby Garland             =  -0.88      187  |   -1.02 2696 |   +0.13 1442 |   +3.04 1277 |  Georgia Tech
2309  Jackson Ball              =  -0.89       62  |   +0.04 1573 |   -0.93 2660 |   -3.53 1876 |  Wisconsin
2310  Azmar Abdullah            =  -0.89      208  |   -0.78 2497 |   -0.11 1766 |   -0.75 1630 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  McCaden Adams             =  -0.89      203  |   +0.15 1458 |   -1.03 2754 |   -9.56 2372 |  Long Beach St.
2312  Lureon Walker             =  -0.89       66  |   -0.66 2355 |   -0.22 1908 |  -18.85 2871 |  Monmouth
2313  DJ Hubbard                =  -0.89      220  |   -1.00 2680 |   +0.11 1463 |   -4.23 1927 |  Charleston So.
2314  Alex Kazanecki            =  -0.89       67  |   -0.24 1903 |   -0.65 2395 |  -14.29 2659 |  Delaware
2315  Donovan Oday              =  -0.89      234  |   +0.73  846 |   -1.62 3040 |   -6.95 2149 |  Troy
2316  Akbar Waheed III          =  -0.89       70  |   -1.09 2764 |   +0.20 1356 |   -1.74 1720 |  St. Bonaventure
2317  Caleb Walker              =  -0.89      231  |   +0.43 1129 |   -1.32 2922 |   -4.86 1981 |  Air Force
2318  Christian Henry           =  -0.89      113  |   -0.73 2433 |   -0.17 1835 |  -10.27 2422 |  Kent St.
2319  Abdou Khadre Kébé         =  -0.89      225  |   -0.39 2073 |   -0.51 2246 |   -9.24 2342 |  Mount St. Mary's
2320  Colby Duggan              =  -0.89      147  |   -1.03 2704 |   +0.13 1440 |   +5.98 1050 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Jovani Ruff               =  -0.90       95  |   -1.28 2885 |   +0.38 1115 |   -0.85 1642 |  California
2322  Jael Martin               =  -0.90      129  |   -0.06 1697 |   -0.84 2583 |   -8.24 2256 |  CSUN
2323  Owen Larson               =  -0.90      262  |   -0.88 2597 |   -0.02 1625 |   -1.42 1693 |  Drake
2324  Mason Nicholson           =  -0.90       96  |   +0.10 1505 |   -1.00 2727 |   -4.36 1937 |  Georgia St.
2325  Hugo Tidare               =  -0.90      203  |   +0.18 1423 |   -1.08 2791 |  -11.56 2502 |  Lipscomb
2326  Ante Beljan               =  -0.90       70  |   -0.19 1847 |   -0.71 2467 |   -9.86 2394 |  UNC Greensboro
2327  Justin Payne              =  -0.91       84  |   -0.54 2232 |   -0.37 2090 |  -17.69 2823 |  Morehead St.
2328  Miikka Muurinen           =  -0.91      129  |   -0.42 2115 |   -0.48 2216 |   +4.59 1161 |  Arkansas
2329  Always Wright             =  -0.91       60  |   -0.36 2040 |   -0.54 2288 |  -13.21 2594 |  UTRGV
2330  Matt Mbole                =  -0.91       74  |   -0.91 2620 |   +0.00 1611 |   -4.34 1936 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  SAM.SIMMONS               =  -0.91       81  |   +0.25 1346 |   -1.16 2825 |   -7.42 2186 |  Richmond
2332  Trey Moss                 =  -0.91      140  |   -0.20 1866 |   -0.70 2458 |   -6.81 2135 |  La Salle
2333  Trevor Manhertz           =  -0.91       98  |   +0.06 1555 |   -0.97 2706 |   +5.89 1059 |  Indiana
2334  Stevie Elam               =  -0.91      126  |   +0.02 1608 |   -0.93 2655 |   +0.70 1485 |  Miami (OH)
2335  Samuel Obenjo             =  -0.91      159  |   -1.26 2874 |   +0.35 1157 |  -15.89 2741 |  Robert Morris
2336  Darius Kane               =  -0.92      155  |   -0.06 1694 |   -0.86 2601 |  -13.53 2612 |  N.C. Central
2337  Rickey Ballard            =  -0.92      178  |   +0.71  864 |   -1.63 3041 |  -12.83 2570 |  Queens (NC)
2338  All Wright                =  -0.92      243  |   +0.02 1602 |   -0.94 2669 |   +1.25 1448 |  LMU (CA)
2339  Leopold Levillain         =  -0.92       67  |   -0.85 2570 |   -0.07 1708 |  -13.26 2597 |  New Mexico St.
2340  Bryson Wilson             =  -0.92       94  |   -1.23 2853 |   +0.31 1217 |  -15.47 2723 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Doyel Cockrill III        =  -0.92      203  |   -0.59 2274 |   -0.33 2051 |  -10.02 2404 |  Nicholls
2342  Jake Blackburn            =  -0.92      105  |   -0.65 2345 |   -0.27 1975 |   -6.15 2084 |  Binghamton
2343  Maksim Brnovic            =  -0.93       88  |   +0.32 1272 |   -1.24 2878 |   -0.30 1573 |  Arizona
2344  Jahki Howard              =  -0.93      138  |   +0.62  951 |   -1.54 3012 |   -8.93 2323 |  LIU
2345  Xander Alarie             =  -0.93      109  |   -1.79 3089 |   +0.86  610 |   -4.82 1975 |  Bradley
2346  Ian Smikle                =  -0.93      104  |   +0.19 1417 |   -1.12 2805 |  -10.53 2439 |  UNI
2347  Jeremy Nyakundi           =  -0.93       67  |   -0.41 2098 |   -0.52 2265 |  -31.13 3138 |  Ark.-Pine Bluff
2348  Justin Menard             =  -0.93      181  |   +0.28 1314 |   -1.21 2864 |   -3.47 1867 |  Colorado St.
2349  Kellen Hampton            =  -0.93       80  |   -0.43 2123 |   -0.50 2243 |   -7.38 2182 |  Hawaii
2350  Xavier Shegog             =  -0.93       67  |   -1.32 2909 |   +0.38 1119 |  -20.57 2928 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Mason Watkins             =  -0.93      200  |   -1.58 3028 |   +0.65  814 |  -11.39 2484 |  North Florida
2352  Elijah Hayeems            =  -0.93       84  |   -1.30 2896 |   +0.36 1140 |   -6.35 2097 |  Bryant
2353  Jaden Zimmerman           =  -0.93       98  |   +0.23 1366 |   -1.17 2831 |   +4.78 1142 |  Grand Canyon
2354  Cheick Sylla              =  -0.94       70  |   -0.39 2070 |   -0.55 2301 |   -4.58 1955 |  Massachusetts
2355  Connor Sevilla            =  -0.94      140  |   -1.20 2839 |   +0.26 1281 |   +0.54 1501 |  UC Davis
2356  Kyle Grill                =  -0.94      124  |   -0.99 2673 |   +0.04 1554 |   -4.91 1985 |  Bradley
2357  Duce Paschal              =  -0.94       91  |   -0.78 2504 |   -0.16 1828 |   -9.19 2338 |  Indiana St.
2358  Jaiden Haynes             =  -0.94      227  |   -0.81 2538 |   -0.13 1797 |   -8.73 2299 |  Youngstown St.
2359  Arop Arop                 =  -0.95       62  |   -0.23 1892 |   -0.72 2472 |  -16.80 2784 |  Nicholls
2360  Jayden Hastings           =  -0.95       61  |   -0.29 1955 |   -0.65 2399 |   -5.38 2024 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Justin Moore              =  -0.95      198  |   -1.01 2687 |   +0.06 1523 |   -7.46 2194 |  Hofstra
2362  Antonio Shannon           =  -0.95      154  |   +0.00 1626 |   -0.95 2678 |   -8.74 2301 |  Grambling
2363  Dalen Davis               =  -0.95      120  |   -0.76 2485 |   -0.19 1865 |   -5.33 2017 |  Princeton
2364  Nicholas Errica           =  -0.95       72  |   -0.61 2303 |   -0.34 2060 |  -11.59 2507 |  Charleston So.
2365  Kam Martin                =  -0.95      157  |   -0.66 2351 |   -0.29 2005 |  -12.76 2565 |  Denver
2366  Aaron Bliss               =  -0.96       89  |   +0.11 1497 |   -1.07 2775 |  -20.58 2930 |  Utah Tech
2367  Chase DeGraffenried       =  -0.96      117  |   -0.66 2353 |   -0.29 2011 |  -14.84 2694 |  Southern Utah
2368  Abdoulaye Fall            =  -0.96      172  |   -1.53 3007 |   +0.57  902 |   -5.80 2051 |  UAlbany
2369  Nasir Mann                =  -0.96      280  |   +1.85  181 |   -2.81 3181 |  -11.80 2519 |  Queens (NC)
2370  Davis Bynum               =  -0.96      113  |   -0.53 2227 |   -0.43 2164 |  -22.41 2989 |  Prairie View


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Cameron Elwer             =  -0.97      133  |   +0.26 1330 |   -1.23 2868 |   +1.36 1438 |  Furman
2372  Jaylen Jones              =  -0.97      162  |   +0.32 1268 |   -1.29 2907 |  -14.39 2662 |  Bethune-Cookman
2373  Pedro Santos              =  -0.97      104  |   -0.77 2487 |   -0.20 1882 |   -8.45 2276 |  UAlbany
2374  Alex Bruskotter           =  -0.97      118  |   -0.84 2566 |   -0.12 1781 |  -15.66 2732 |  Cleveland St.
2375  Assane Mbaye              =  -0.97       76  |   -0.45 2146 |   -0.52 2261 |  -23.05 3012 |  Florida A&M
2376  Robbie Long III           =  -0.97      126  |   -0.87 2588 |   -0.10 1744 |  -11.39 2485 |  Loyola Maryland
2377  Max Gaspa                 =  -0.97      164  |   -0.98 2672 |   +0.02 1586 |   -4.90 1984 |  Bradley
2378  Hunter Te Ratana          =  -0.97      142  |   -1.17 2815 |   +0.20 1358 |  -15.21 2711 |  Mercyhurst
2379  Vukasin Todorovic         =  -0.97       70  |   -0.92 2627 |   -0.05 1683 |  -15.41 2722 |  Niagara
2380  Josh Smith                =  -0.97      120  |   -0.47 2172 |   -0.50 2236 |   -2.43 1786 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Bobby Crawford Jr         =  -0.97       80  |   -0.71 2418 |   -0.26 1959 |   -7.51 2199 |  UTRGV
2382  Logan Rodriguez           =  -0.97       61  |   -1.70 3057 |   +0.72  741 |  -15.54 2726 |  Marist
2383  Makhi Myles               =  -0.98       99  |   +0.54 1019 |   -1.51 3000 |  -20.91 2942 |  Stetson
2384  Josh Ibukunoluwa          =  -0.98       77  |   -1.32 2914 |   +0.34 1170 |   -9.59 2375 |  Bradley
2385  Rashund Washington Jr     =  -0.98      190  |   -0.50 2198 |   -0.48 2208 |   +0.41 1518 |  UIC
2386  Deke Thompson             =  -0.98      183  |   -1.22 2846 |   +0.24 1312 |  -11.58 2504 |  Omaha
2387  Will Lovings-Watts        =  -0.98      200  |   -0.07 1710 |   -0.91 2641 |  -12.78 2567 |  Chicago St.
2388  Elijah Kelly              =  -0.98      126  |   -1.30 2898 |   +0.32 1204 |   -6.77 2133 |  Longwood
2389  Josh Akpovwa              =  -0.99       79  |   -1.26 2876 |   +0.28 1267 |  -25.24 3067 |  Texas Southern
2390  Heri Bukinga              =  -0.99       63  |   -0.74 2453 |   -0.25 1951 |  -18.99 2880 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Leo Beath                 =  -0.99      180  |   +0.04 1574 |   -1.03 2757 |   -5.33 2020 |  UC San Diego
2392  Thomas Ndong              =  -0.99       86  |   -0.55 2248 |   -0.44 2166 |   +2.96 1288 |  Saint Mary's (CA)
2393  Thiago Sucatzky           =  -0.99      165  |   -0.11 1753 |   -0.88 2617 |  -19.75 2907 |  Stetson
2394  Jeremiah Kwarteng         =  -0.99      162  |   -1.04 2721 |   +0.05 1541 |   -7.88 2222 |  Morgan St.
2395  Sebastian Hartmann        =  -0.99      166  |   -0.39 2077 |   -0.60 2350 |   -4.56 1953 |  Kansas City
2396  Nasir Whitlock            =  -0.99      169  |   -0.50 2199 |   -0.50 2232 |   +3.99 1214 |  Georgia Tech
2397  Abijah Franklin           =  -1.00      167  |   -0.41 2094 |   -0.59 2337 |   +1.64 1408 |  Furman
2398  Jordan Cain               =  -1.00       76  |   -1.43 2961 |   +0.43 1066 |  -11.38 2483 |  Western Ill.
2399  Ebo Wilson                =  -1.00       69  |   -0.78 2503 |   -0.22 1905 |  -23.02 3011 |  Jackson St.
2400  TJ Coulter                =  -1.00       87  |   -0.32 1994 |   -0.68 2430 |   -1.31 1683 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Yaniel Rivera             =  -1.01      149  |   -0.69 2394 |   -0.31 2036 |   -9.42 2355 |  Abilene Christian
2402  Nick Petronio             =  -1.01      197  |   -0.45 2147 |   -0.56 2307 |   -8.35 2271 |  Delaware
2403  Jayden Thomas             =  -1.01      121  |   +0.65  917 |   -1.66 3058 |  -17.83 2832 |  UIW
2404  Elijah Perkins            =  -1.01       80  |   -1.51 3001 |   +0.50  981 |  -16.69 2776 |  Saint Peter's
2405  Alec Squires              =  -1.01      133  |   -0.68 2377 |   -0.33 2054 |   -3.22 1849 |  South Dakota St.
2406  Quaran McPherson          =  -1.01      156  |   -0.54 2235 |   -0.47 2203 |  -15.13 2707 |  ULM
2407  Colin Smith               =  -1.02      102  |   -1.46 2976 |   +0.44 1046 |   -4.71 1965 |  Northwestern
2408  Sherman Weatherspoon IV   =  -1.02       73  |   -0.50 2201 |   -0.51 2254 |   -7.29 2174 |  Utah Valley
2409  DeVontes Cobbs            =  -1.02       80  |   -0.12 1763 |   -0.90 2634 |   -7.45 2192 |  Alabama A&M
2410  Kaidon Rayfield           =  -1.02      122  |   -1.03 2707 |   +0.01 1599 |  -14.47 2668 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Ky Pernell                =  -1.02       81  |   +0.14 1470 |   -1.16 2824 |   +5.19 1113 |  Texas St.
2412  Grant Chamberlain         =  -1.02       74  |   +0.01 1614 |   -1.03 2756 |  -24.69 3051 |  ULM
2413  Nathan Kirk               =  -1.02       83  |   -0.18 1837 |   -0.84 2587 |   -8.72 2298 |  Iona
2414  KJ Garris Jr              =  -1.02      217  |   -0.60 2296 |   -0.42 2144 |  -14.54 2672 |  Robert Morris
2415  Gavin Lowe                =  -1.02      198  |   -0.08 1717 |   -0.94 2667 |  -15.03 2701 |  Weber St.
2416  Darnez Slater             =  -1.02       97  |   -1.56 3020 |   +0.53  948 |  -11.05 2469 |  Montana St.
2417  Noah Collier              =  -1.03      166  |   +0.19 1420 |   -1.21 2863 |   -5.01 1993 |  La Salle
2418  Randall Pettus II         =  -1.03      206  |   -0.34 2022 |   -0.68 2433 |   -9.17 2335 |  Elon
2419  Lance Carr                =  -1.03      183  |   -0.96 2650 |   -0.07 1709 |  -18.29 2844 |  ULM
2420  Fidel Rotta               =  -1.03      182  |   -0.33 2006 |   -0.70 2453 |  -10.57 2440 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Jean Paul Ndong           =  -1.03      107  |   -1.03 2710 |   +0.00 1609 |  -15.29 2717 |  UMBC
2422  Tameron Ferguson          =  -1.03      239  |   -0.23 1897 |   -0.80 2544 |   +2.31 1346 |  Arkansas St.
2423  Robert Hinton             =  -1.03      215  |   +0.25 1339 |   -1.29 2904 |   -7.77 2216 |  Harvard
2424  EJ Ryans                  =  -1.04      210  |   +0.45 1102 |   -1.49 2995 |   -2.57 1802 |  South Dakota St.
2425  Redd Thompson Jr.         =  -1.04      230  |   -0.11 1757 |   -0.93 2652 |   -9.20 2340 |  Mount St. Mary's
2426  Alessio Calamita          =  -1.04       97  |   -0.73 2440 |   -0.31 2029 |   -9.87 2395 |  Indiana St.
2427  Carmelo Adkins            =  -1.04      245  |   -0.65 2342 |   -0.39 2118 |   -3.77 1899 |  Rice
2428  Antoine Shannon           =  -1.04       90  |   -0.75 2466 |   -0.30 2012 |  -12.96 2582 |  Grambling
2429  AJ Rodriguez              =  -1.05      115  |   -0.87 2589 |   -0.18 1851 |  -23.01 3010 |  Wagner
2430  Jerquarius Stanback       =  -1.05       60  |   -1.40 2943 |   +0.35 1160 |   -5.63 2043 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Bowyn Beatty              =  -1.05       80  |   -0.67 2365 |   -0.38 2102 |  -12.98 2584 |  La Salle
2432  Javion Guy-King           =  -1.05       86  |   -1.12 2776 |   +0.07 1520 |  -10.68 2448 |  Ball St.
2433  Kole Hanson               =  -1.05      165  |   -1.00 2686 |   -0.05 1676 |  -10.89 2464 |  Holy Cross
2434  Tyler Jones               =  -1.05      280  |   -1.65 3048 |   +0.60  862 |   -3.86 1905 |  UAlbany
2435  Cameron Wallace           =  -1.05      188  |   -0.15 1797 |   -0.90 2638 |   -6.03 2069 |  Southern Miss.
2436  Ras Elijah Godbolt        =  -1.05      105  |   -1.22 2851 |   +0.17 1406 |  -16.40 2762 |  FDU
2437  Bryson Cokley             =  -1.06      188  |   +0.18 1424 |   -1.24 2875 |   -8.85 2307 |  Elon
2438  Erik Taylor               =  -1.06      114  |   -0.18 1830 |   -0.88 2615 |  -13.58 2616 |  Presbyterian
2439  BB.WASHINGTON             =  -1.06       85  |   +0.38 1187 |   -1.44 2978 |   -9.57 2373 |  FGCU
2440  Isaiah Dorceus            =  -1.06       92  |   -1.15 2806 |   +0.09 1478 |  -18.28 2843 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Grant Gondrezick II       =  -1.06       68  |   -0.14 1784 |   -0.92 2651 |  -14.56 2674 |  Jacksonville St.
2442  Ozgur Cengiz              =  -1.06      111  |   -0.63 2322 |   -0.43 2163 |   -5.41 2026 |  Stony Brook
2443  William Kassi             =  -1.06      101  |   +0.62  944 |   -1.69 3071 |  -23.12 3013 |  Oakland
2444  Josh Dixon                =  -1.06      142  |   +1.18  489 |   -2.24 3154 |   -5.97 2063 |  Ga. Southern
2445  Seth Hubbard              =  -1.06      186  |   -0.49 2193 |   -0.57 2321 |  -13.98 2642 |  Hampton
2446  Daniel Ntambwe            =  -1.07      104  |   -0.68 2379 |   -0.39 2114 |  -23.35 3018 |  Eastern Ill.
2447  Will Harper III           =  -1.07       62  |   -1.21 2842 |   +0.14 1430 |   -8.98 2324 |  Richmond
2448  Ricky Liburd              =  -1.07      136  |   +0.08 1535 |   -1.15 2821 |   -3.64 1884 |  Michigan
2449  Adrian Petkovic           =  -1.07       71  |   -1.17 2820 |   +0.10 1474 |   -8.99 2326 |  Drexel
2450  DJ Daniel                 =  -1.08       91  |   -0.51 2206 |   -0.57 2314 |  -14.96 2696 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Ismail Habib              =  -1.08      204  |   -0.43 2122 |   -0.65 2393 |  -13.54 2614 |  UIW
2452  Jasteven Walker           =  -1.08       62  |   -0.45 2149 |   -0.62 2369 |  -22.33 2987 |  Alabama St.
2453  Isaiah Rogers             =  -1.08      120  |   -0.81 2536 |   -0.27 1974 |   +2.99 1285 |  Stanford
2454  Leo Ricketts              =  -1.08      165  |   -0.48 2182 |   -0.60 2340 |  -12.77 2566 |  Loyola Maryland
2455  Taj Glover                =  -1.08       69  |   -0.84 2565 |   -0.24 1930 |  -15.04 2702 |  Sacramento St.
2456  Parker Seithel            =  -1.08       69  |   -0.82 2548 |   -0.26 1954 |  -19.74 2906 |  Lindenwood
2457  Mohamed Diakite           =  -1.08      221  |   +0.08 1531 |   -1.16 2830 |  -10.32 2423 |  East Texas A&M
2458  Lukas Bojovic             =  -1.08       69  |   -1.67 3050 |   +0.58  881 |   -1.15 1668 |  Wake Forest
2459  Che Brogan                =  -1.09       60  |   -0.50 2194 |   -0.59 2335 |  -10.71 2450 |  Ohio
2460  Declan Ryan               =  -1.09       64  |   -0.90 2619 |   -0.19 1867 |  -15.01 2700 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Iverson King              =  -1.09      113  |   +0.25 1343 |   -1.34 2927 |  -12.58 2556 |  Presbyterian
2462  Lucas Lueth               =  -1.09      237  |   -0.49 2190 |   -0.60 2342 |   -3.68 1891 |  Penn
2463  Chris Komin               =  -1.09      210  |   +0.49 1059 |   -1.58 3027 |  -12.43 2549 |  Northern Ariz.
2464  K'Jei Parker              =  -1.09      102  |   -1.50 2994 |   +0.41 1082 |  -10.06 2407 |  Ball St.
2465  Caleb Middleton           =  -1.10      101  |   -0.09 1723 |   -1.00 2731 |  -13.77 2629 |  Coastal Carolina
2466  Isaiah Alexander          =  -1.10      178  |   -0.51 2205 |   -0.59 2333 |   -6.57 2116 |  West Florida
2467  TJ.COPE                   =  -1.10      146  |   -0.55 2242 |   -0.55 2299 |   -8.10 2244 |  Tarleton St.
2468  Dayan Nessah              =  -1.10      172  |   -1.01 2694 |   -0.08 1727 |   -2.07 1749 |  Loyola Chicago
2469  Tycen McDaniels           =  -1.10      130  |   -0.82 2546 |   -0.28 1981 |   -2.47 1794 |  UT Arlington
2470  Noah Pagotto              =  -1.10      213  |   -0.39 2083 |   -0.71 2460 |  -10.87 2463 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Antoine Almuttar          =  -1.10      178  |   -0.22 1888 |   -0.88 2611 |  -12.31 2543 |  Northwestern St.
2472  Christian Winborne        =  -1.10      154  |   -0.32 1993 |   -0.78 2522 |   -9.83 2391 |  Nicholls
2473  Peyton White              =  -1.10      155  |   -0.25 1908 |   -0.86 2598 |   +0.08 1546 |  Nevada
2474  Jalen Haynes              =  -1.10       89  |   -1.12 2779 |   +0.02 1588 |   -5.89 2056 |  Dayton
2475  Terry Coner Jr.           =  -1.10      220  |   -0.29 1956 |   -0.81 2555 |   -6.22 2089 |  California Baptist
2476  Christian Matos           =  -1.10      115  |   +0.02 1604 |   -1.12 2813 |   -4.87 1982 |  Chattanooga
2477  Marcus Wilson             =  -1.11      123  |   -0.73 2443 |   -0.37 2098 |  -10.70 2449 |  Sacramento St.
2478  Travis Perry              =  -1.11       95  |   -0.64 2337 |   -0.46 2194 |   -3.71 1894 |  Dayton
2479  Samuel Shoptaw            =  -1.11      169  |   +0.01 1611 |   -1.12 2808 |   -3.80 1900 |  South Alabama
2480  Ousmane Ndour             =  -1.11      132  |   -0.42 2112 |   -0.70 2448 |   -6.70 2127 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Kevin de Kovachich        =  -1.12       73  |   -0.97 2659 |   -0.15 1812 |   -8.74 2300 |  Middle Tenn.
2482  Dylan Sanders             =  -1.12      141  |   -0.14 1787 |   -0.98 2710 |  -16.94 2790 |  Southern Utah
2483  Aidan Able                =  -1.12      231  |   -0.86 2584 |   -0.26 1952 |  -13.85 2635 |  UMBC
2484  JJ Chaikovsky             =  -1.12       79  |   -1.06 2730 |   -0.07 1698 |  -14.56 2675 |  Long Beach St.
2485  Yohandry Ortiz            =  -1.13       80  |   -0.32 1995 |   -0.80 2550 |  -18.07 2837 |  LSU New Orleans
2486  Izaiah Day                =  -1.13      101  |   +0.46 1089 |   -1.59 3029 |  -16.85 2789 |  Morehead St.
2487  Dionjahe Thomas           =  -1.13       88  |   -0.60 2293 |   -0.53 2277 |  -16.80 2783 |  Northwestern St.
2488  Maurice Vassel            =  -1.14       82  |   -0.80 2525 |   -0.34 2055 |  -19.41 2897 |  N.C. Central
2489  Tayeshawn Cunningham-Pemb =  -1.14      163  |   -0.46 2155 |   -0.68 2423 |   -6.63 2123 |  Quinnipiac
2490  Ryan Bewley               =  -1.14      125  |   -0.73 2432 |   -0.41 2137 |  -14.37 2661 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Alex Doyle                =  -1.14      132  |   -0.39 2071 |   -0.75 2500 |  -20.96 2945 |  Stetson
2492  Ahmad Henderson II        =  -1.14      136  |   -1.54 3013 |   +0.40 1096 |   -1.75 1721 |  UIC
2493  Daivion Traylor           =  -1.14      169  |   +0.02 1606 |   -1.16 2827 |   -9.19 2339 |  Western Ill.
2494  Victor Yimga Moukouri     =  -1.14       85  |   -0.07 1708 |   -1.07 2780 |  -12.71 2561 |  Abilene Christian
2495  Vinny Sigona              =  -1.14      132  |   -0.60 2284 |   -0.55 2293 |  -16.67 2773 |  Canisius
2496  Jonny Jordan Jr.          =  -1.14      177  |   -0.96 2656 |   -0.18 1860 |  -11.48 2490 |  Omaha
2497  N'famara Dabo             =  -1.15      221  |   -0.62 2307 |   -0.53 2275 |   -3.64 1886 |  Brown
2498  Cameron Brown             =  -1.15       95  |   -0.38 2056 |   -0.77 2517 |  -13.37 2604 |  Little Rock
2499  Isaiah Sullivan           =  -1.15      147  |   +0.25 1345 |   -1.40 2962 |   -8.77 2302 |  Delaware St.
2500  Franck Emmou              =  -1.15      212  |   -0.92 2631 |   -0.23 1922 |   -3.90 1907 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Felipe Patino             =  -1.15      114  |   -0.55 2247 |   -0.60 2345 |  -19.45 2898 |  Stonehill
2502  Robert Davis Jr.          =  -1.15      171  |   +0.43 1123 |   -1.59 3028 |  -11.74 2515 |  Troy
2503  Josiah Lawson             =  -1.16      117  |   -0.66 2354 |   -0.50 2237 |   -4.82 1974 |  Howard
2504  Jacob Hogarth             =  -1.16       93  |   -0.66 2356 |   -0.50 2238 |   -6.34 2096 |  James Madison
2505  Wyatt Triestman           =  -1.17      121  |   -1.25 2865 |   +0.09 1492 |   -8.90 2314 |  Maine
2506  Brandon Arnold            =  -1.17      102  |   -1.30 2899 |   +0.13 1441 |   -9.80 2388 |  Marist
2507  Mikkel Tyne               =  -1.17      139  |   -0.46 2163 |   -0.70 2459 |  -10.45 2433 |  Buffalo
2508  Devon Malcolm             =  -1.17      111  |   -2.64 3177 |   +1.47  239 |   -9.44 2359 |  UC Riverside
2509  Dre Kindell               =  -1.17      252  |   -0.09 1722 |   -1.08 2788 |   -2.17 1761 |  Drake
2510  Jacob Hudson              =  -1.17       76  |   -1.38 2936 |   +0.20 1352 |  -28.60 3118 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Trevion LaBeaux           =  -1.18      109  |   -0.17 1817 |   -1.01 2738 |  -10.22 2419 |  Western Ky.
2512  Ryan Pettis               =  -1.18       97  |   -1.05 2722 |   -0.13 1791 |  -23.35 3019 |  Wagner
2513  Ashton Williams           =  -1.18       65  |   -0.63 2327 |   -0.55 2294 |  -24.67 3050 |  Florida A&M
2514  Ja'Corey Robinson         =  -1.18      159  |   -1.77 3079 |   +0.59  871 |   -9.89 2396 |  Radford
2515  Deuce Drake               =  -1.18       89  |   +0.17 1445 |   -1.35 2933 |   -9.36 2350 |  Temple
2516  Tyler Ringgold            =  -1.19      223  |   +0.18 1428 |   -1.37 2941 |   -3.76 1898 |  Tulane
2517  Kjay Bradley              =  -1.19      202  |   -0.68 2376 |   -0.52 2260 |   -1.80 1727 |  CSU Bakersfield
2518  Duane Thompson            =  -1.20      213  |   -0.12 1772 |   -1.07 2783 |   -7.91 2229 |  Bryant
2519  Jerry Guerrero            =  -1.20      120  |   +0.09 1521 |   -1.29 2905 |  -14.46 2666 |  Canisius
2520  Karmani Gregory           =  -1.20      202  |   -0.59 2275 |   -0.61 2358 |   -6.52 2110 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Julian Greer              =  -1.20       73  |   -0.54 2238 |   -0.66 2403 |  -32.47 3149 |  Southern U.
2522  Stephen Osei              =  -1.20       87  |   -0.85 2569 |   -0.36 2083 |  -22.02 2976 |  Monmouth
2523  Gianni Cobb               =  -1.20      171  |   -1.56 3024 |   +0.36 1144 |  -11.46 2488 |  SIUE
2524  Vince Dawson III          =  -1.20      179  |   +0.51 1041 |   -1.72 3081 |  -14.06 2647 |  Morehead St.
2525  Nedas Cholevinskas        =  -1.21       71  |   -0.68 2386 |   -0.52 2267 |  -14.15 2651 |  Quinnipiac
2526  Josiah Davis              =  -1.21      173  |   -0.88 2603 |   -0.33 2045 |   -8.32 2268 |  CSUN
2527  Tarris Bouie              =  -1.21       83  |   -0.39 2081 |   -0.82 2561 |   +0.43 1513 |  Alabama
2528  Jaxson Whitaker           =  -1.21      162  |   +1.20  478 |   -2.41 3168 |   -9.48 2363 |  Central Mich.
2529  Matheo Coffi              =  -1.21      232  |   -0.59 2276 |   -0.62 2367 |  -13.28 2599 |  NJIT
2530  Landon Williams           =  -1.21      147  |   -0.12 1762 |   -1.10 2794 |   -7.64 2207 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  MJ Thomas                 =  -1.21       87  |   -0.39 2080 |   -0.82 2571 |  -11.11 2473 |  UNLV
2532  Mobi Ikegwuruka           =  -1.22      116  |   -0.61 2305 |   -0.60 2346 |  -12.00 2530 |  Troy
2533  Louis Bond                =  -1.22      274  |   -0.15 1790 |   -1.07 2782 |   -8.41 2274 |  Northeastern
2534  Christian Gibson          =  -1.22      182  |   +0.28 1313 |   -1.50 2998 |  -18.33 2845 |  Utah Tech
2535  Caleb Jones               =  -1.22      211  |   +1.78  203 |   -3.00 3185 |  -14.97 2697 |  Queens (NC)
2536  Tyler Weaver              =  -1.23       78  |   -0.49 2188 |   -0.74 2489 |  -10.62 2442 |  Utah Valley
2537  DaJohn Craig              =  -1.23       94  |   -1.56 3022 |   +0.33 1191 |  -13.30 2600 |  Coastal Carolina
2538  Jayden Wright             =  -1.23      124  |   -1.04 2715 |   -0.20 1876 |  -24.78 3053 |  Eastern Ill.
2539  Roderick Williams Jr      =  -1.23      142  |   -0.60 2287 |   -0.64 2383 |   -8.12 2245 |  South Alabama
2540  Clarence Payia            =  -1.24       96  |   -0.33 1999 |   -0.91 2642 |  -16.81 2785 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Collin Kuhl               =  -1.24      163  |   +0.49 1058 |   -1.73 3085 |  -20.80 2936 |  Stetson
2542  Shia Francis              =  -1.24       70  |   +0.31 1281 |   -1.55 3016 |  -33.26 3154 |  Eastern Ill.
2543  Rich Barron               =  -1.24       94  |   -0.80 2522 |   -0.44 2176 |  -13.17 2592 |  Toledo
2544  Cal Furnish               =  -1.24      188  |   -0.25 1915 |   -0.99 2718 |   -8.46 2278 |  Oral Roberts
2545  Clayton Mpiana            =  -1.24       77  |   -0.16 1813 |   -1.08 2787 |  -20.30 2921 |  Montana
2546  Narit Chotikavanic        =  -1.24      158  |   -0.63 2330 |   -0.61 2355 |   -2.77 1820 |  SFA
2547  Lohan Stephane Djiya      =  -1.24       87  |   -1.12 2777 |   -0.13 1786 |  -22.01 2975 |  Chicago St.
2548  Andrej Shoshkikj          =  -1.24      152  |   -0.12 1769 |   -1.12 2812 |   +1.36 1439 |  South Fla.
2549  Erik Oliver-Bush          =  -1.24      174  |   -2.50 3165 |   +1.26  320 |   -5.28 2014 |  New Hampshire
2550  Kayden Fish               =  -1.24       63  |   -0.46 2157 |   -0.79 2531 |  -12.04 2531 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Jerrell Barron Jr.        =  -1.25       71  |   -0.60 2297 |   -0.64 2388 |   -8.50 2281 |  Brown
2552  Amir Lindsey              =  -1.25      194  |   -0.70 2402 |   -0.55 2297 |   -0.64 1615 |  Fordham
2553  DeAndre Williams          =  -1.25      294  |   -0.55 2245 |   -0.70 2451 |   -7.09 2155 |  Maine
2554  Ylan Esso Essis           =  -1.25      161  |   -0.99 2679 |   -0.25 1950 |   -4.74 1968 |  UC Davis
2555  Caden Diggs               =  -1.25       91  |   -0.20 1853 |   -1.06 2768 |  -14.39 2663 |  Troy
2556  Jozohn Price              =  -1.25       78  |   -0.41 2108 |   -0.84 2586 |  -20.92 2943 |  N.C. Central
2557  Sean Blake                =  -1.25      152  |   -1.13 2784 |   -0.13 1788 |  -11.59 2506 |  Ball St.
2558  Dan Civello               =  -1.26       97  |   -0.38 2067 |   -0.88 2610 |  -10.82 2458 |  Dartmouth
2559  Camaren Sparrow           =  -1.26      189  |   -1.62 3039 |   +0.36 1138 |  -18.77 2867 |  Coppin St.
2560  Cooper Kesler             =  -1.26      262  |   -0.47 2171 |   -0.79 2529 |   -5.93 2061 |  Lafayette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Omer Suljanovic           =  -1.27       85  |   -0.34 2014 |   -0.93 2661 |   -5.82 2053 |  UC Davis
2562  Riley Fox                 =  -1.27      266  |   -0.75 2467 |   -0.52 2258 |   -5.98 2064 |  Yale
2563  Cole Scherer              =  -1.27      182  |   -1.07 2745 |   -0.20 1881 |  -16.44 2764 |  Eastern Wash.
2564  Raphel Laurent            =  -1.27      191  |   -0.62 2317 |   -0.65 2391 |  -10.25 2420 |  Central Conn. St.
2565  Zyree Brown               =  -1.27       61  |   -0.76 2478 |   -0.51 2253 |  -13.63 2620 |  Kennesaw St.
2566  Baasil Saunders           =  -1.28      149  |   -2.19 3143 |   +0.92  568 |  -20.42 2924 |  Coppin St.
2567  Dennis Johnson III        =  -1.28      203  |   +0.12 1481 |   -1.40 2963 |  -10.84 2459 |  Portland St.
2568  Jayden Teat               =  -1.28      224  |   -0.31 1977 |   -0.97 2709 |  -12.08 2532 |  Le Moyne
2569  Kaleb Siler               =  -1.29      129  |   -0.97 2665 |   -0.31 2032 |   -6.19 2087 |  Middle Tenn.
2570  De'Undrae Perteete        =  -1.29       92  |   -1.78 3084 |   +0.50  983 |  -10.64 2445 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Justin Jones              =  -1.29      138  |   -1.21 2841 |   -0.08 1722 |  -18.74 2864 |  Norfolk St.
2572  Trey Pettigrew            =  -1.29       88  |   -1.25 2861 |   -0.04 1664 |  -12.36 2545 |  Morgan St.
2573  Will Fowler               =  -1.29      125  |   -1.43 2966 |   +0.14 1427 |  -15.05 2703 |  Canisius
2574  Amare Hereford            =  -1.29      208  |   -0.12 1766 |   -1.18 2840 |  -15.59 2730 |  Milwaukee
2575  Justyn Fernandez          =  -1.30      135  |   -1.25 2860 |   -0.05 1675 |   -0.63 1613 |  UAB
2576  Jayden Joseph             =  -1.30      117  |   -0.70 2413 |   -0.59 2338 |  -20.91 2941 |  Florida A&M
2577  Timo George               =  -1.30      158  |   -0.54 2233 |   -0.76 2504 |  -10.21 2417 |  Portland
2578  Zion Pipkin               =  -1.30      142  |   -1.33 2921 |   +0.03 1569 |  -13.77 2630 |  Sam Houston
2579  Miles Goodman             =  -1.30       76  |   -0.34 2013 |   -0.96 2695 |   -8.82 2305 |  UT Arlington
2580  Daeshun Ruffin            =  -1.30      114  |   -1.18 2821 |   -0.12 1785 |  -24.83 3054 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Karon Boyd                =  -1.30      237  |   -0.95 2645 |   -0.35 2078 |  -10.42 2430 |  Mercer
2582  Lewis Walker              =  -1.30      124  |   +0.23 1373 |   -1.53 3005 |   -2.74 1816 |  UCF
2583  Dehrio McCaskill          =  -1.30      156  |   -0.40 2093 |   -0.90 2632 |  -12.68 2559 |  SIUE
2584  Cameron Johnson           =  -1.31      196  |   -1.42 2956 |   +0.11 1460 |  -12.83 2571 |  Mercyhurst
2585  Zaxton King               =  -1.31       77  |   -0.88 2602 |   -0.42 2148 |  -13.63 2619 |  Illinois St.
2586  Carey Booth               =  -1.31      239  |   +0.09 1513 |   -1.40 2961 |   -3.65 1887 |  Colorado St.
2587  Bryan Ndjonga             =  -1.31      147  |   -0.41 2102 |   -0.90 2628 |   -4.93 1988 |  Stony Brook
2588  Kaelen Destin             =  -1.31       62  |   -0.23 1890 |   -1.08 2789 |  -20.88 2940 |  Youngstown St.
2589  Greyson Uelmen            =  -1.31      241  |   +0.37 1195 |   -1.68 3068 |   -7.25 2170 |  UNI
2590  ArDarius Grayson          =  -1.31      167  |   +0.56  995 |   -1.87 3106 |  -17.33 2811 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Niko Abusara              =  -1.31      120  |   -0.02 1649 |   -1.29 2908 |   -9.98 2402 |  Dartmouth
2592  Kyler D'Augustino         =  -1.31       84  |   -1.02 2700 |   -0.29 2000 |   -8.87 2309 |  Ohio
2593  Bencao Vungo              =  -1.31      248  |   -1.19 2833 |   -0.12 1773 |  -18.75 2866 |  Texas Southern
2594  Emil Skytta               =  -1.31      120  |   -1.00 2685 |   -0.31 2031 |  -12.91 2577 |  Portland St.
2595  Hunter Adam               =  -1.31      250  |   -0.34 2021 |   -0.97 2702 |   -7.36 2179 |  Portland
2596  Dionte Neal               =  -1.31      177  |   -0.60 2295 |   -0.71 2470 |   -9.46 2361 |  UNC Greensboro
2597  Anthony Igiede            =  -1.31      267  |   -0.01 1635 |   -1.31 2917 |   -6.45 2104 |  Southern Miss.
2598  Tre Norman                =  -1.32      201  |   -0.11 1759 |   -1.20 2855 |  -16.12 2751 |  Milwaukee
2599  Malek Archie              =  -1.32       83  |   -0.74 2454 |   -0.58 2328 |  -25.68 3076 |  Lindenwood
2600  Darius Lopes              =  -1.32      229  |   -1.01 2692 |   -0.30 2019 |   -7.50 2198 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Seifeldin Hendawy         =  -1.32      198  |   -0.73 2435 |   -0.59 2334 |   -9.39 2352 |  Winthrop
2602  Yoda Oke                  =  -1.32      137  |   +0.25 1347 |   -1.57 3022 |  -14.51 2670 |  Sam Houston
2603  Jermaurhiyun Anderson     =  -1.33      102  |   -1.53 3011 |   +0.21 1349 |  -13.72 2626 |  UNC Asheville
2604  Aleix Sempere             =  -1.33       96  |   -1.22 2848 |   -0.11 1762 |  -17.52 2820 |  West Ga.
2605  Jeromy Davis              =  -1.33      179  |   -0.38 2057 |   -0.95 2682 |   -5.98 2065 |  Ga. Southern
2606  Mike Williams             =  -1.33      220  |   -1.14 2796 |   -0.19 1873 |  -19.29 2893 |  Jackson St.
2607  Taj Walters               =  -1.33      124  |   -0.27 1939 |   -1.07 2774 |  -11.94 2527 |  Little Rock
2608  Ben Ndour                 =  -1.34      132  |   -1.53 3008 |   +0.19 1369 |  -22.11 2979 |  Florida A&M
2609  Joao Panzo                =  -1.34       74  |   -1.24 2857 |   -0.10 1750 |  -13.51 2611 |  VMI
2610  Kenyon Goodin             =  -1.34      234  |   -0.78 2501 |   -0.56 2310 |  -13.68 2622 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Casmir Chavis             =  -1.35      213  |   -1.85 3101 |   +0.51  974 |   -4.88 1983 |  North Texas
2612  Ethan Potter              =  -1.35      187  |   -0.58 2268 |   -0.77 2509 |  -19.01 2881 |  Utah Tech
2613  Chamberlain Burgess       =  -1.35      128  |   -1.14 2795 |   -0.21 1892 |  -15.65 2731 |  Weber St.
2614  Caleb Crawford            =  -1.35      151  |   -0.27 1941 |   -1.08 2790 |   -7.75 2212 |  Maine
2615  D'Andre Harrison          =  -1.35      139  |   -0.88 2599 |   -0.47 2199 |  -16.12 2750 |  Loyola Maryland
2616  Bishop Boswell            =  -1.35      152  |   -1.25 2862 |   -0.10 1756 |   -3.70 1893 |  Maryland
2617  Jayden Williams           =  -1.36      251  |   -0.91 2624 |   -0.44 2173 |  -14.66 2684 |  Bucknell
2618  Jalen Calloway            =  -1.36      139  |   -0.18 1840 |   -1.17 2836 |  -25.81 3078 |  Eastern Ill.
2619  T.J. Caldwell             =  -1.36      161  |   +0.03 1592 |   -1.39 2951 |   -3.69 1892 |  UAB
2620  Darius Livingston         =  -1.36      221  |   -1.10 2766 |   -0.26 1963 |  -15.52 2725 |  Robert Morris


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Justin Redmond            =  -1.36      161  |   -0.63 2319 |   -0.73 2482 |  -16.17 2752 |  West Ga.
2622  Arterio Morris            =  -1.36      100  |   -0.87 2594 |   -0.49 2218 |  -22.83 3003 |  Tennessee St.
2623  Caleb Zhu                 =  -1.36      128  |   -1.20 2836 |   -0.16 1829 |  -11.36 2482 |  Elon
2624  Jaylin Payne              =  -1.36       69  |   -0.87 2587 |   -0.49 2230 |   -8.13 2246 |  FIU
2625  Leon Horner               =  -1.36      200  |   +0.63  940 |   -1.99 3125 |   -8.07 2243 |  Jacksonville St.
2626  Bryce Eaton               =  -1.37      198  |   -2.39 3159 |   +1.03  474 |  -13.01 2586 |  Saint Peter's
2627  David Castillo            =  -1.37      201  |   -0.66 2348 |   -0.71 2463 |   -0.04 1559 |  Santa Clara
2628  Andrin Njock              =  -1.37       69  |   -1.70 3058 |   +0.34 1180 |  -14.61 2680 |  App State
2629  Nehemiah Turner           =  -1.37       72  |   -1.14 2793 |   -0.23 1920 |  -20.63 2932 |  Jacksonville
2630  Cameron Simpson           =  -1.37       79  |   -0.79 2514 |   -0.58 2331 |  -20.86 2939 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Mike White                =  -1.38      103  |   -0.74 2459 |   -0.63 2378 |  -22.52 2992 |  ULM
2632  Dylan Faulkner            =  -1.38      206  |   +0.70  874 |   -2.08 3131 |   -0.63 1612 |  Clemson
2633  Delang Muon               =  -1.39      173  |   -0.96 2652 |   -0.43 2149 |   -2.26 1769 |  Arkansas St.
2634  Nikola Janicic            =  -1.39       83  |   -0.84 2562 |   -0.55 2292 |   -9.27 2344 |  UT Martin
2635  Eli Greenberg             =  -1.39      116  |   -1.13 2790 |   -0.26 1955 |  -21.70 2962 |  Stonehill
2636  Atuka Bakhtadze           =  -1.39      127  |   -0.71 2417 |   -0.68 2419 |   -7.30 2176 |  Kansas City
2637  Anderson Diaz             =  -1.39      119  |   -0.22 1879 |   -1.17 2838 |   -1.26 1677 |  Alabama
2638  Jamil Miller              =  -1.39      209  |   -1.38 2934 |   -0.02 1628 |  -16.64 2770 |  Eastern Wash.
2639  Isaiah Griffin            =  -1.40      230  |   -0.79 2517 |   -0.60 2352 |  -18.94 2877 |  UMES
2640  Gavin Griffiths           =  -1.40      197  |   -0.61 2306 |   -0.78 2525 |   -5.07 2000 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Xavier Thomas             =  -1.40      193  |   -2.72 3179 |   +1.32  287 |  -13.71 2624 |  Saint Peter's
2642  EJ McQuillan              =  -1.40       75  |   -1.36 2930 |   -0.05 1671 |  -14.29 2657 |  Indiana St.
2643  Macarhy Morris            =  -1.41      215  |   -0.41 2104 |   -1.00 2722 |  -15.01 2699 |  Idaho St.
2644  Evan Morton               =  -1.41      131  |   -0.21 1874 |   -1.19 2851 |  -18.61 2854 |  UMBC
2645  Ahmed Nedal Abdelrahman   =  -1.41      146  |   -0.35 2033 |   -1.06 2769 |  -20.82 2937 |  Texas Southern
2646  Courtney Wallace          =  -1.41      215  |   -0.88 2604 |   -0.53 2272 |   -6.94 2148 |  Yale
2647  Gavin Welch               =  -1.41      178  |   -0.50 2200 |   -0.91 2644 |  -26.15 3084 |  Eastern Ill.
2648  Damien King               =  -1.42      138  |   -0.72 2428 |   -0.70 2450 |  -17.32 2808 |  Le Moyne
2649  Travis Torain             =  -1.42      183  |   -0.19 1845 |   -1.23 2870 |  -15.97 2743 |  FDU
2650  Justin McCarter           =  -1.42      110  |   -0.73 2447 |   -0.69 2438 |  -12.73 2562 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Deshawn Jean-Charles      =  -1.42       78  |   -0.67 2362 |   -0.75 2501 |  -16.01 2745 |  LIU
2652  Noah Amenhauser           =  -1.42      132  |   +0.11 1501 |   -1.53 3006 |  -14.68 2685 |  Long Beach St.
2653  DeAndre Lewis             =  -1.43      102  |   -0.39 2072 |   -1.04 2759 |   -8.66 2294 |  Purdue Fort Wayne
2654  Wilguens Junior Exacte    =  -1.43      206  |   -0.60 2290 |   -0.82 2575 |  -11.49 2493 |  Mount St. Mary's
2655  Jaylen Robinson           =  -1.43      165  |   -0.09 1718 |   -1.34 2929 |   -5.33 2019 |  Sacred Heart
2656  Aaron Gutman              =  -1.43      165  |   -1.25 2863 |   -0.18 1856 |   -9.73 2382 |  Evansville
2657  Joven Dulay               =  -1.43       74  |   +0.50 1055 |   -1.93 3118 |  -21.85 2968 |  Idaho St.
2658  Trey Simmons              =  -1.43       89  |   -1.34 2925 |   -0.10 1742 |   -8.85 2306 |  Bowling Green
2659  Eltramon Smith            =  -1.43      294  |   -0.25 1916 |   -1.18 2842 |   -4.25 1929 |  Ga. Southern
2660  Bobby Cannon              =  -1.44      135  |   -1.30 2895 |   -0.14 1804 |  -26.63 3093 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Timeo Pons                =  -1.44      127  |   +0.25 1341 |   -1.69 3072 |  -12.25 2539 |  Abilene Christian
2662  Hunter Vaughn             =  -1.44      163  |   -1.50 2993 |   +0.06 1522 |   -8.60 2292 |  Western Ill.
2663  Jaden Smith               =  -1.44       61  |   -0.84 2560 |   -0.60 2349 |  -25.33 3071 |  Ball St.
2664  Jalen Carruth             =  -1.45       64  |   +0.29 1306 |   -1.74 3087 |  -12.86 2574 |  Alabama A&M
2665  Kole Grandison            =  -1.45       68  |   -0.19 1850 |   -1.26 2891 |   +1.00 1466 |  Texas St.
2666  Braden Housley            =  -1.45      152  |   -0.62 2312 |   -0.84 2582 |   -5.76 2046 |  Utah Valley
2667  Treyvon Maddox            =  -1.46       82  |   -0.77 2493 |   -0.69 2436 |   -6.90 2144 |  UNCW
2668  Justin Hinds              =  -1.46      109  |   -0.29 1952 |   -1.17 2835 |   -9.40 2354 |  Air Force
2669  Aidan Hadaway             =  -1.46       76  |   -2.06 3132 |   +0.60  865 |  -22.28 2984 |  Green Bay
2670  Nathan Amoran             =  -1.46      142  |   -1.31 2906 |   -0.15 1810 |  -17.33 2810 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Isaac Johnson             =  -1.46      112  |   -1.34 2926 |   -0.12 1780 |  -12.57 2555 |  Manhattan
2672  Delyle Williams           =  -1.46      149  |   -0.70 2404 |   -0.77 2510 |  -19.29 2892 |  Jackson St.
2673  Geoff Sprouse             =  -1.47      210  |   -0.98 2671 |   -0.48 2214 |  -13.56 2615 |  Mercyhurst
2674  Mazi Mosley               =  -1.47      212  |   -1.11 2772 |   -0.36 2084 |   -0.06 1563 |  LMU (CA)
2675  Ace Meeks                 =  -1.47       93  |   -1.44 2967 |   -0.02 1644 |   -6.87 2139 |  James Madison
2676  Zine Eddine Bedri         =  -1.47      110  |   -0.35 2026 |   -1.12 2811 |   -5.02 1994 |  San Jose St.
2677  Josh Holloway             =  -1.47       93  |   -0.37 2050 |   -1.10 2797 |  -11.67 2512 |  Memphis
2678  Hunter Caldwell           =  -1.47      164  |   -0.97 2658 |   -0.51 2248 |  -15.11 2705 |  Northern Colo.
2679  Chris Lockett Jr.         =  -1.47      256  |   -0.20 1855 |   -1.28 2902 |   -8.26 2258 |  Jacksonville St.
2680  Abdullah Amzil            =  -1.48      106  |   -1.11 2771 |   -0.37 2094 |  -17.29 2807 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Elijah Garner             =  -1.48      134  |   -0.75 2476 |   -0.72 2477 |  -17.40 2814 |  Idaho St.
2682  Jordan Mathews            =  -1.48      106  |   -1.07 2748 |   -0.41 2132 |  -19.54 2900 |  Saint Peter's
2683  Andrew Hilman             =  -1.48      152  |   -0.69 2397 |   -0.79 2535 |   -2.72 1813 |  San Francisco
2684  Brandon Hardy             =  -1.48      199  |   -0.47 2168 |   -1.01 2740 |   -8.49 2279 |  Grambling
2685  Isaiah Campbell-Finch     =  -1.48       98  |   -0.68 2380 |   -0.80 2552 |   -8.91 2316 |  Samford
2686  Hayden Wood               =  -1.48      159  |   -0.37 2046 |   -1.12 2804 |  -13.48 2609 |  Jacksonville
2687  Reece Robinson            =  -1.48      145  |   -0.36 2042 |   -1.12 2809 |   -7.88 2223 |  North Texas
2688  Malachi Brown             =  -1.48      162  |   -0.94 2639 |   -0.55 2290 |  -12.85 2573 |  Western Caro.
2689  Oswin Erhunmwunse         =  -1.49      110  |   -0.80 2531 |   -0.68 2435 |   -0.59 1609 |  Creighton
2690  Justas Stonkus            =  -1.49      171  |   -0.69 2390 |   -0.80 2548 |   -8.20 2252 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Dylan Anderson            =  -1.49       77  |   -0.89 2606 |   -0.60 2351 |  -24.92 3061 |  Northern Ariz.
2692  Marsai Mason              =  -1.49      141  |   -1.80 3091 |   +0.31 1218 |  -16.71 2780 |  Lindenwood
2693  Jamese Jordan             =  -1.49       91  |   -1.04 2713 |   -0.46 2189 |  -22.89 3004 |  Norfolk St.
2694  Cam Lowe                  =  -1.49      170  |   +0.70  873 |   -2.19 3148 |  -13.39 2605 |  Wofford
2695  Mike Loughnane            =  -1.50      275  |   -0.31 1975 |   -1.19 2849 |   -9.31 2346 |  Northeastern
2696  Mykolaus Ivanauskas       =  -1.50       75  |   -0.99 2676 |   -0.51 2249 |  -14.79 2689 |  NIU
2697  Maleek Arington           =  -1.50      162  |   -0.97 2664 |   -0.53 2269 |   +0.06 1548 |  Seattle U
2698  Dom Clay                  =  -1.50      121  |   -1.75 3072 |   +0.25 1297 |  -17.60 2821 |  Lindenwood
2699  Shamiere Green            =  -1.50      169  |   -1.41 2951 |   -0.09 1738 |  -13.93 2638 |  Lindenwood
2700  Ashton Walker             =  -1.50      172  |   -0.68 2382 |   -0.82 2573 |  -16.28 2759 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  AJ Dent                   =  -1.50      216  |   -2.05 3131 |   +0.55  929 |  -11.67 2511 |  Nicholls
2702  Arius Alijosius           =  -1.51      189  |   -1.28 2887 |   -0.23 1911 |  -11.42 2486 |  Holy Cross
2703  Belal El Shakery          =  -1.51       91  |   -0.02 1651 |   -1.49 2994 |  -27.84 3111 |  Oakland
2704  Marquintez Dixon          =  -1.51       91  |   -1.03 2711 |   -0.48 2209 |  -21.54 2956 |  Alabama St.
2705  Khalon Hudson             =  -1.51       66  |   -0.60 2289 |   -0.91 2645 |  -23.18 3015 |  Presbyterian
2706  Kaden Brown               =  -1.51      209  |   -1.95 3115 |   +0.44 1056 |  -11.87 2522 |  Southern Ind.
2707  Khalil Williams           =  -1.52      190  |   -0.73 2444 |   -0.78 2528 |  -13.13 2590 |  Le Moyne
2708  RJ Taylor                 =  -1.52      161  |   -0.26 1927 |   -1.25 2887 |  -23.63 3027 |  Oakland
2709  Amir Taylor               =  -1.52      143  |   -0.94 2636 |   -0.58 2332 |   -7.93 2231 |  Kennesaw St.
2710  Andre Wright Jr.          =  -1.52      222  |   -0.40 2085 |   -1.12 2810 |   -8.50 2280 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Rich Brisco               =  -1.53      202  |   -0.73 2449 |   -0.79 2540 |  -17.81 2831 |  Rider
2712  Jahni Summers             =  -1.53      162  |   -0.63 2326 |   -0.90 2626 |   -5.17 2007 |  South Dakota
2713  Seth Joba                 =  -1.53      125  |   -0.34 2016 |   -1.19 2852 |  -12.32 2544 |  Idaho
2714  Carson Schwieger          =  -1.54      147  |   -0.64 2334 |   -0.90 2624 |   -5.48 2031 |  Tulane
2715  Jaden Vance               =  -1.54       61  |   -0.52 2219 |   -1.01 2742 |  -19.80 2909 |  UC San Diego
2716  Sean Morgan               =  -1.54       96  |   -0.74 2462 |   -0.80 2542 |  -25.60 3075 |  Stetson
2717  Drey Carter               =  -1.54       91  |   -0.17 1818 |   -1.38 2944 |  -18.22 2842 |  North Ala.
2718  Dywane Chess              =  -1.54      211  |   -0.76 2480 |   -0.78 2524 |   -6.07 2074 |  Marist
2719  Cameron McNamee           =  -1.55      156  |   +0.00 1622 |   -1.55 3018 |   -8.05 2239 |  Dartmouth
2720  Tafara Gapare             =  -1.55      182  |   -1.85 3102 |   +0.30 1233 |  -19.81 2910 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Jaden Schutt              =  -1.56      255  |   -0.63 2324 |   -0.93 2657 |   -6.45 2105 |  Kansas St.
2722  David Burnett             =  -1.56      225  |   -0.74 2455 |   -0.82 2569 |  -11.19 2476 |  Navy
2723  Connor Dick               =  -1.56       67  |   -1.22 2845 |   -0.34 2061 |  -24.90 3058 |  Montana
2724  Fontaine Williams, Jr.    =  -1.56      171  |   -1.01 2691 |   -0.55 2295 |  -13.36 2602 |  Southeast Mo. St.
2725  Trey Patterson            =  -1.56      146  |   -1.57 3026 |   +0.01 1600 |  -16.68 2775 |  Saint Peter's
2726  DJ Dudley                 =  -1.56      167  |   -1.58 3029 |   +0.02 1578 |  -12.73 2563 |  New Mexico St.
2727  Spence Sims               =  -1.56      243  |   -0.08 1716 |   -1.48 2991 |   -7.77 2215 |  Winthrop
2728  Luke Flynn                =  -1.57      102  |   -0.31 1983 |   -1.25 2886 |  -21.59 2959 |  Wofford
2729  Keith McKnight            =  -1.58      219  |   -0.79 2510 |   -0.79 2536 |   -7.88 2224 |  Quinnipiac
2730  Sebastien Emenalo         =  -1.58      100  |   -1.51 2996 |   -0.07 1711 |  -19.61 2902 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Carson Vis                =  -1.58      252  |   -0.32 1989 |   -1.26 2892 |   -7.82 2219 |  UNI
2732  Oliver Sassella           =  -1.58       77  |   -1.29 2892 |   -0.29 1999 |  -14.09 2649 |  Iona
2733  Chris Tshibola            =  -1.58      178  |   -1.41 2954 |   -0.17 1840 |   -7.45 2190 |  Lehigh
2734  De'Vion Lavergne          =  -1.58      136  |   -1.56 3021 |   -0.02 1639 |  -15.81 2737 |  Louisiana
2735  Fazl Oshodi               =  -1.58      146  |   -1.03 2703 |   -0.56 2306 |   -3.83 1904 |  Marshall
2736  Jacoby Hill               =  -1.59      139  |   -1.33 2919 |   -0.26 1953 |   -6.61 2121 |  Kennesaw St.
2737  Desmond Williams          =  -1.59      106  |   -0.87 2590 |   -0.72 2476 |   -9.95 2400 |  South Alabama
2738  Daquan Davis              =  -1.59      282  |   -1.31 2904 |   -0.28 1991 |  -11.23 2478 |  LIU
2739  Garrett Shoemaker         =  -1.60      132  |   +0.02 1600 |   -1.62 3039 |  -18.10 2838 |  Southeastern La.
2740  Akira Jacobs              =  -1.60      180  |   -0.19 1849 |   -1.41 2965 |   -2.37 1779 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Joshua Ingram             =  -1.60      206  |   -0.33 2000 |   -1.27 2898 |   -6.93 2146 |  Lehigh
2742  Christian Valarezo        =  -1.60      110  |   +0.28 1320 |   -1.87 3108 |  -13.89 2637 |  West Florida
2743  Maguire Mitchell          =  -1.60      195  |   -1.37 2933 |   -0.23 1916 |   -8.20 2253 |  Indiana St.
2744  Dramane Camara            =  -1.60      141  |   -0.89 2612 |   -0.71 2465 |  -20.05 2915 |  Norfolk St.
2745  Iker Garmendia            =  -1.60       97  |   -1.53 3009 |   -0.07 1703 |  -16.46 2765 |  Elon
2746  Shadrak Lasu              =  -1.60      146  |   -1.18 2824 |   -0.42 2146 |  -11.50 2495 |  Eastern Ky.
2747  TRE.BLASSINGAME           =  -1.60      163  |   -0.77 2495 |   -0.83 2577 |  -10.52 2438 |  William & Mary
2748  Mihailo Stijovic          =  -1.60       72  |   -1.82 3096 |   +0.22 1336 |  -30.36 3134 |  Florida A&M
2749  Jake Lemelman             =  -1.61      230  |   -0.56 2254 |   -1.04 2763 |  -13.74 2628 |  Mercyhurst
2750  Landren Blocker           =  -1.61       73  |   -0.89 2611 |   -0.72 2473 |  -22.68 2997 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Alfred Worrell Jr.        =  -1.61      225  |   -1.35 2927 |   -0.26 1965 |   -8.35 2270 |  Morgan St.
2752  Trey Simpson              =  -1.61      100  |   -1.56 3023 |   -0.05 1672 |  -12.76 2564 |  Kennesaw St.
2753  Chandler Davis            =  -1.61      113  |   -0.60 2283 |   -1.01 2741 |  -24.18 3038 |  Florida A&M
2754  Victor Ezeh               =  -1.61      150  |   -1.14 2797 |   -0.47 2198 |  -20.57 2929 |  UMES
2755  Griffin Barrouk           =  -1.61      188  |   +1.43  354 |   -3.04 3186 |   -8.30 2264 |  Sacred Heart
2756  Sublime Gbiegba           =  -1.62      109  |   -0.18 1836 |   -1.43 2976 |  -12.29 2540 |  Vermont
2757  Donovan Hunter            =  -1.62      138  |   -0.83 2552 |   -0.79 2534 |  -17.45 2816 |  Southern Ind.
2758  EJ Smith                  =  -1.62      106  |   +0.09 1515 |   -1.71 3077 |  -18.72 2861 |  Presbyterian
2759  Darrion Baker             =  -1.63      114  |   -1.02 2697 |   -0.61 2357 |  -16.84 2786 |  SIUE
2760  Chip Brunt                =  -1.63       99  |   -1.46 2974 |   -0.17 1846 |  -23.77 3030 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Austin Goode              =  -1.63      106  |   -1.03 2706 |   -0.61 2354 |  -19.13 2884 |  Cal Poly
2762  Will Gerdes               =  -1.64       88  |   -0.69 2392 |   -0.95 2675 |  -14.99 2698 |  UNI
2763  Christian Barnes          =  -1.64       87  |   -1.40 2944 |   -0.24 1941 |  -19.28 2891 |  South Carolina St.
2764  Papa Kounta               =  -1.64       67  |   -0.68 2378 |   -0.96 2694 |  -16.04 2746 |  UAlbany
2765  Angel Montas Jr.          =  -1.64      172  |   -0.11 1748 |   -1.54 3010 |  -10.20 2416 |  Toledo
2766  CJ Geathers               =  -1.65      108  |   +1.08  549 |   -2.72 3177 |   -5.79 2049 |  Arkansas St.
2767  Christian Jones           =  -1.65      253  |   -0.70 2406 |   -0.95 2674 |   -2.05 1748 |  UMass Lowell
2768  Carson Smith              =  -1.65       69  |   +0.12 1488 |   -1.77 3092 |  -24.87 3057 |  North Dakota St.
2769  Ben Eisendrath            =  -1.65      206  |   -0.72 2423 |   -0.93 2664 |   -9.46 2362 |  Harvard
2770  Keziah Ekissi             =  -1.65      131  |   +0.06 1552 |   -1.71 3078 |   -9.98 2403 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Ezenwa Nwakamma           =  -1.66       80  |   -0.34 2017 |   -1.32 2921 |  -19.95 2913 |  LSU New Orleans
2772  Martins Kilups            =  -1.66      104  |   -0.24 1902 |   -1.42 2968 |  -16.67 2774 |  Oral Roberts
2773  Keon Mitchell             =  -1.67      118  |   -0.98 2668 |   -0.69 2437 |  -20.11 2916 |  Norfolk St.
2774  Magnus Entenmann          =  -1.67      161  |   -0.65 2340 |   -1.03 2749 |  -22.47 2990 |  Stetson
2775  Tyler Thompson            =  -1.67      124  |   -0.94 2643 |   -0.73 2478 |  -18.11 2839 |  Montana
2776  Johann Pautsch            =  -1.67      100  |   -0.85 2573 |   -0.82 2564 |  -19.10 2883 |  Southern Ind.
2777  Diego Roman               =  -1.67      226  |   -1.41 2947 |   -0.27 1969 |   -4.63 1959 |  South Alabama
2778  Christian Alston          =  -1.67       90  |   +0.00 1621 |   -1.68 3066 |  -26.49 3089 |  Tennessee St.
2779  Ace Flagg                 =  -1.68      265  |   -1.41 2953 |   -0.27 1971 |   -8.46 2277 |  Maine
2780  Adam Tokpah               =  -1.68      140  |   -1.69 3054 |   +0.01 1603 |  -27.12 3100 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Jordan Lowery             =  -1.69      135  |   -0.71 2419 |   -0.97 2707 |  -19.78 2908 |  Cleveland St.
2782  Mark Lavrenov             =  -1.69      192  |   -1.23 2855 |   -0.45 2184 |  -11.88 2524 |  New Mexico St.
2783  Davion Cunningham         =  -1.69       80  |   +0.23 1364 |   -1.92 3115 |  -22.89 3005 |  Morehead St.
2784  Cade Orness               =  -1.69      107  |   -1.47 2982 |   -0.22 1904 |  -17.14 2800 |  Mount St. Mary's
2785  Lenni Kunzewitsch         =  -1.69      180  |   +1.05  569 |   -2.74 3179 |   -6.32 2095 |  South Alabama
2786  Daveyon Lydner            =  -1.70       85  |   -0.87 2592 |   -0.82 2572 |  -24.13 3036 |  Coppin St.
2787  Aleksa Ristic             =  -1.70       98  |   -0.74 2452 |   -0.96 2689 |  -12.36 2546 |  Belmont
2788  RChaun King               =  -1.70      129  |   -1.53 3010 |   -0.17 1833 |  -27.61 3106 |  Southern U.
2789  Tybo Bailey               =  -1.70      118  |   -1.13 2792 |   -0.57 2315 |  -17.62 2822 |  Southeastern La.
2790  Keith Richard             =  -1.70      190  |   -1.47 2981 |   -0.23 1919 |   -8.17 2250 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Jalyn Patterson           =  -1.71      214  |   -1.76 3075 |   +0.05 1543 |  -11.21 2477 |  USC Upstate
2792  Anastasios Rozakeas       =  -1.71      105  |   -1.70 3059 |   -0.00 1615 |  -17.20 2802 |  Mount St. Mary's
2793  Jah'Likai King            =  -1.71      195  |   +0.09 1516 |   -1.80 3095 |   -8.37 2272 |  Little Rock
2794  David Terrell Jr.         =  -1.71      152  |   -0.60 2281 |   -1.12 2803 |   +2.56 1317 |  SMU
2795  Anton Safin               =  -1.71       70  |   -0.35 2025 |   -1.37 2937 |  -18.71 2860 |  California Baptist
2796  Carl Parrish              =  -1.71      186  |   +0.10 1508 |   -1.81 3097 |  -13.96 2641 |  Presbyterian
2797  Zion Walker               =  -1.71       75  |   -0.53 2224 |   -1.18 2844 |  -20.27 2920 |  Radford
2798  Mekhi Fitts               =  -1.71      169  |   -1.55 3016 |   -0.17 1839 |  -12.62 2558 |  Grambling
2799  Jamias Ferere             =  -1.71      141  |   +0.82  764 |   -2.54 3172 |  -18.73 2863 |  Gardner-Webb
2800  Xavier Abreu              =  -1.71      104  |   -0.26 1933 |   -1.45 2983 |   -8.15 2248 |  Col. of Charleston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Terrence Hampton Jr.      =  -1.72      101  |   -0.58 2264 |   -1.14 2820 |  -21.88 2969 |  Alabama St.
2802  Travelle Bryson           =  -1.72      113  |   -0.81 2540 |   -0.91 2643 |  -17.38 2813 |  Western Caro.
2803  Iliam Fevry               =  -1.73       69  |   -0.70 2412 |   -1.02 2748 |  -12.47 2552 |  South Dakota
2804  David Jevtic              =  -1.73      155  |   -0.68 2381 |   -1.05 2765 |  -18.80 2868 |  FDU
2805  Halon Rawlins             =  -1.73      154  |   -1.45 2971 |   -0.28 1986 |   -4.71 1964 |  Fairfield
2806  Jayden Mott               =  -1.74      132  |   -1.17 2818 |   -0.56 2312 |  -15.95 2742 |  Central Conn. St.
2807  Ethan Connery             =  -1.74      162  |   -0.17 1819 |   -1.57 3023 |  -11.24 2479 |  William & Mary
2808  LoLo Rudolph              =  -1.74       63  |   -0.66 2350 |   -1.08 2784 |  -24.96 3063 |  Montana
2809  Luke Jungers              =  -1.74      158  |   -1.32 2912 |   -0.42 2143 |  -10.12 2410 |  Iona
2810  Ewan Steele               =  -1.74       93  |   -1.63 3042 |   -0.11 1761 |  -27.09 3099 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Makoi Mabor Makoi         =  -1.74      176  |   -0.99 2677 |   -0.75 2495 |  -14.70 2687 |  Mercer
2812  Chase Rawlins             =  -1.74      160  |   -0.79 2511 |   -0.95 2681 |   -6.36 2098 |  UC Davis
2813  James Evans Jr.           =  -1.74       74  |   -1.90 3107 |   +0.16 1411 |  -16.22 2755 |  UC Riverside
2814  Dan Mukuna                =  -1.74      150  |   -1.51 2997 |   -0.23 1924 |  -17.07 2797 |  A&M-Corpus Christi
2815  Isaiah Vick               =  -1.74      163  |   -1.77 3078 |   +0.02 1573 |  -13.98 2643 |  Northwestern St.
2816  Jaxson Fugate             =  -1.75       65  |   -0.82 2545 |   -0.93 2653 |  -17.76 2828 |  Southern Ill.
2817  Cayden Ward               =  -1.75      138  |   -0.31 1974 |   -1.44 2979 |  -17.71 2824 |  Cal Poly
2818  Darren Williams           =  -1.75      180  |   -1.27 2883 |   -0.48 2213 |   -9.79 2386 |  FGCU
2819  Anthony Breland           =  -1.75       90  |   -1.06 2731 |   -0.70 2445 |  -24.42 3043 |  Southern Utah
2820  Joel Cwik                 =  -1.75      101  |   -1.09 2762 |   -0.66 2407 |  -21.57 2957 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Parrish Edmond, Jr.       =  -1.75      114  |   -0.75 2469 |   -1.00 2734 |  -10.99 2467 |  Siena
2822  Keyshawn Mitchell         =  -1.76      197  |   -1.08 2754 |   -0.68 2417 |   -9.75 2384 |  Iona
2823  Lucas Sekasi              =  -1.76      237  |   -1.16 2808 |   -0.60 2348 |   -7.90 2226 |  Quinnipiac
2824  Kase Wynott               =  -1.76      169  |   -0.80 2521 |   -0.96 2692 |  -11.51 2496 |  Idaho
2825  Riley Parker              =  -1.76      215  |   -0.10 1731 |   -1.66 3059 |   -9.45 2360 |  Portland
2826  Phoenix Gill              =  -1.77      131  |   -1.69 3055 |   -0.08 1719 |   -7.04 2153 |  Northwestern
2827  Danny Young               =  -1.77      135  |   -1.59 3030 |   -0.18 1854 |  -13.95 2640 |  New Haven
2828  Ibrahim Olajuwon          =  -1.77       62  |   -1.26 2869 |   -0.51 2252 |  -36.10 3165 |  Southern U.
2829  Paul McMillan IV          =  -1.77      161  |   -0.90 2614 |   -0.87 2608 |  -18.34 2846 |  Alabama St.
2830  Josh Baldwin              =  -1.77      157  |   -0.70 2405 |   -1.07 2781 |  -11.94 2528 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Jamai Felt                =  -1.78       74  |   -0.67 2358 |   -1.12 2806 |  -16.75 2782 |  Little Rock
2832  Villiam Garcia Adsten     =  -1.79      152  |   -2.22 3147 |   +0.43 1060 |  -13.43 2606 |  Maine
2833  Cornelius Robinson Jr.    =  -1.79      131  |   -1.09 2763 |   -0.69 2444 |  -19.20 2889 |  Hampton
2834  Naas Cunningham           =  -1.79      190  |   -0.81 2537 |   -0.98 2714 |  -11.77 2517 |  Jacksonville St.
2835  Zavier Fitch              =  -1.80      121  |   -0.02 1658 |   -1.78 3093 |  -14.65 2682 |  UNC Greensboro
2836  Chol Machot               =  -1.81       85  |   -1.51 2998 |   -0.31 2023 |   -7.09 2156 |  Georgetown
2837  Collin Tanner             =  -1.82       76  |   -1.41 2950 |   -0.41 2131 |  -13.78 2631 |  Richmond
2838  Miles Klapper             =  -1.82      167  |   -1.03 2709 |   -0.79 2533 |  -12.19 2536 |  Idaho
2839  Jaden Ellis               =  -1.82      101  |   -1.14 2794 |   -0.68 2426 |  -15.80 2735 |  Army West Point
2840  Guzman Vasilic            =  -1.82      148  |   -0.80 2526 |   -1.02 2744 |  -16.70 2779 |  Cal Poly


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  JT Rock                   =  -1.82       72  |   -1.04 2716 |   -0.79 2532 |  -19.65 2904 |  Kansas St.
2842  Ty Bevins                 =  -1.82      214  |   -0.45 2150 |   -1.37 2942 |  -17.76 2829 |  Rider
2843  Josh Townley-Thomas       =  -1.83       97  |   -0.99 2678 |   -0.83 2581 |  -13.79 2632 |  South Dakota
2844  Ayomi Odetoyinbo          =  -1.83       63  |   -1.84 3098 |   +0.01 1596 |  -22.95 3007 |  Colgate
2845  JR Jacobs                 =  -1.83      166  |   -1.27 2881 |   -0.56 2302 |  -18.35 2847 |  FDU
2846  RJ Smith                  =  -1.83      118  |   -2.52 3168 |   +0.69  770 |  -13.32 2601 |  La Salle
2847  Ben Tweedy                =  -1.83      134  |   -1.41 2948 |   -0.42 2147 |  -15.81 2736 |  Manhattan
2848  Jaylen Peterson           =  -1.83      190  |   -0.39 2068 |   -1.45 2982 |  -15.57 2729 |  Presbyterian
2849  Campbell Blogg            =  -1.84       71  |   -1.81 3094 |   -0.02 1638 |  -27.50 3103 |  Northern Colo.
2850  Jonas Zilinskas           =  -1.84      114  |   -0.59 2271 |   -1.25 2883 |  -13.66 2621 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Omer Hamama               =  -1.84       81  |   -0.81 2542 |   -1.03 2750 |  -17.85 2833 |  Eastern Ky.
2852  Vophcy Prophete           =  -1.85      100  |   -0.84 2567 |   -1.00 2732 |  -23.45 3023 |  FDU
2853  Harrison Pickett          =  -1.85      121  |   -1.82 3095 |   -0.03 1655 |  -35.12 3162 |  Ark.-Pine Bluff
2854  Drew Fuquay               =  -1.85       98  |   -1.38 2935 |   -0.47 2201 |  -19.68 2905 |  Coastal Carolina
2855  Jovan Ristic              =  -1.85      195  |   -1.41 2952 |   -0.44 2171 |  -17.03 2794 |  UMBC
2856  Eli DeLaurier             =  -1.85      106  |   -0.20 1858 |   -1.66 3054 |  -10.19 2414 |  East Carolina
2857  Jaiden Feroah             =  -1.86      194  |   -0.86 2580 |   -1.00 2723 |  -17.74 2825 |  Southern Utah
2858  KJ Tenner                 =  -1.86      250  |   -0.69 2391 |   -1.17 2837 |   -4.00 1915 |  UTSA
2859  Isaac Palmer              =  -1.87       68  |   -0.73 2451 |   -1.13 2815 |  -30.53 3135 |  Idaho St.
2860  Bastien Rieber            =  -1.87      251  |   -0.44 2131 |   -1.43 2973 |  -11.84 2521 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Elijah Crispin            =  -1.87      106  |   -2.20 3144 |   +0.33 1190 |  -19.88 2911 |  Bryant
2862  Alphonzo Billups III      =  -1.87      243  |   -0.34 2024 |   -1.53 3003 |   -6.83 2137 |  Longwood
2863  Andrija Radojevic         =  -1.87       85  |   -0.44 2138 |   -1.43 2974 |  -17.47 2818 |  North Dakota
2864  Rokas Zilys               =  -1.88      132  |   -0.72 2421 |   -1.16 2828 |  -10.73 2452 |  VMI
2865  Devin Dinkins             =  -1.89       82  |   -1.25 2866 |   -0.63 2381 |  -19.99 2914 |  Delaware
2866  Jeremiah Hammond          =  -1.89      139  |   -0.47 2166 |   -1.42 2967 |  -17.21 2803 |  Northern Colo.
2867  Latif Diouf               =  -1.89      128  |   -0.65 2346 |   -1.23 2873 |  -14.47 2667 |  Kent St.
2868  Ryan Archey               =  -1.89       90  |   -0.44 2142 |   -1.44 2980 |  -22.32 2986 |  N.C. Central
2869  Brock Scholl              =  -1.89       76  |   -1.28 2884 |   -0.61 2363 |  -24.73 3052 |  Omaha
2870  Max Frazier               =  -1.89      197  |   -1.72 3064 |   -0.17 1842 |  -17.02 2792 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Brady Loughlin            =  -1.89      224  |   -1.32 2908 |   -0.58 2325 |   -5.89 2058 |  Brown
2872  Caleb McAbee              =  -1.89       84  |   -0.98 2667 |   -0.92 2647 |  -19.18 2888 |  Campbell
2873  Yanis Ndjonga             =  -1.90      153  |   -0.99 2675 |   -0.91 2639 |  -17.25 2804 |  Southeastern La.
2874  Aaron Davis               =  -1.91      111  |   -1.96 3118 |   +0.06 1528 |  -22.03 2977 |  Hampton
2875  Mark Brown                =  -1.91      174  |   -0.49 2191 |   -1.42 2970 |  -22.12 2981 |  Utah Tech
2876  Jordan Briggs             =  -1.91      139  |   -1.13 2783 |   -0.79 2537 |  -23.71 3029 |  Detroit Mercy
2877  Dennis Evans              =  -1.92      100  |   -1.15 2805 |   -0.77 2515 |   +0.22 1536 |  Oregon St.
2878  Jordan Pennick            =  -1.92      206  |   -0.94 2641 |   -0.98 2712 |   -9.69 2380 |  Navy
2879  Or Ashkenazi              =  -1.92       79  |   -0.37 2053 |   -1.55 3015 |  -26.83 3095 |  Lipscomb
2880  Camden Thompson           =  -1.92      180  |   -0.75 2471 |   -1.17 2834 |  -24.01 3033 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Alex Chaikin              =  -1.93      106  |   +1.04  577 |   -2.97 3184 |  -14.43 2664 |  UC San Diego
2882  Luke Kearney              =  -1.93      139  |   -0.27 1938 |   -1.66 3057 |  -16.62 2769 |  Portland St.
2883  Cham Okey                 =  -1.93      147  |   -1.26 2875 |   -0.67 2411 |  -14.19 2653 |  LSU New Orleans
2884  Kobe Butler               =  -1.93       74  |   -1.09 2758 |   -0.85 2592 |  -29.83 3129 |  Jackson St.
2885  Jonathan Noudjihidi       =  -1.93       72  |   -1.49 2989 |   -0.44 2175 |  -24.95 3062 |  Saint Peter's
2886  Ollie Engen               =  -1.94      312  |   -1.24 2858 |   -0.70 2447 |   -5.39 2025 |  UAlbany
2887  Jaylen Cross              =  -1.94      176  |   -1.20 2838 |   -0.74 2488 |  -13.37 2603 |  Coastal Carolina
2888  Wyatt Nausadis            =  -1.95      155  |   -2.00 3123 |   +0.05 1535 |   -8.28 2261 |  American
2889  Grant Stubblefield        =  -1.95      228  |   -1.22 2852 |   -0.73 2479 |  -12.79 2568 |  Omaha
2890  Kean Webb                 =  -1.96       68  |   -1.41 2949 |   -0.55 2298 |  -25.15 3066 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Casey Jones               =  -1.96       92  |   -1.61 3036 |   -0.35 2076 |  -14.80 2690 |  Washington St.
2892  John Awoke                =  -1.96      155  |   -0.11 1755 |   -1.85 3104 |  -11.33 2481 |  Morgan St.
2893  Amont'e Allen-Johnson     =  -1.97      245  |   -0.83 2554 |   -1.14 2819 |  -11.26 2480 |  USC Upstate
2894  Carter Evanson            =  -1.98      207  |   -0.73 2434 |   -1.25 2881 |   -6.88 2141 |  North Dakota
2895  Levi Beckwith             =  -1.98      137  |   -1.05 2725 |   -0.93 2659 |  -25.27 3068 |  UMES
2896  Eddie Placer              =  -1.98      158  |   -0.66 2349 |   -1.32 2920 |  -15.85 2739 |  North Florida
2897  Aris Rodriguez            =  -1.99      138  |   -1.15 2802 |   -0.84 2585 |  -23.18 3016 |  Utah Tech
2898  Darrae Goodwin            =  -1.99      212  |   -1.28 2886 |   -0.71 2461 |  -17.95 2834 |  UIW
2899  Ladji Dembele             =  -1.99      116  |   -0.34 2023 |   -1.64 3049 |  -12.89 2575 |  Washington St.
2900  Hussain Williams          =  -1.99      106  |   -1.55 3017 |   -0.45 2182 |  -24.61 3048 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Luke Walsh                =  -1.99       63  |   -0.86 2576 |   -1.14 2817 |  -20.35 2922 |  Southern Ill.
2902  JJ Starling               =  -2.01      162  |   -1.35 2928 |   -0.66 2404 |  -14.58 2678 |  Buffalo
2903  Sidi Gueye                =  -2.01       92  |   -0.36 2038 |   -1.65 3050 |   -9.32 2347 |  Santa Clara
2904  Gideon Ekukwai            =  -2.02       97  |   -1.21 2843 |   -0.80 2549 |  -18.60 2853 |  Delaware St.
2905  Kam Wylie                 =  -2.02       68  |   -1.08 2755 |   -0.94 2668 |  -30.82 3137 |  Rider
2906  Cortez Graham-Howard      =  -2.02       77  |   -1.02 2695 |   -1.01 2736 |  -25.32 3070 |  North Ala.
2907  Thomas Duchamp            =  -2.02      165  |   -1.33 2922 |   -0.69 2439 |  -15.54 2727 |  East Texas A&M
2908  Bobby Gardner             =  -2.03      250  |   -1.46 2979 |   -0.56 2311 |  -20.79 2935 |  UMES
2909  Ralph Martino Jr.         =  -2.03      106  |   -0.91 2622 |   -1.12 2807 |  -28.28 3115 |  Florida A&M
2910  Deandre Jones             =  -2.03      116  |   -1.74 3068 |   -0.29 1998 |  -22.11 2980 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Reece Hagy                =  -2.03       84  |   -1.16 2809 |   -0.87 2607 |  -16.25 2757 |  IU Indy
2912  Nick Richart              =  -2.03       91  |   -1.02 2701 |   -1.00 2735 |  -14.56 2676 |  California Baptist
2913  Cam Cole                  =  -2.03      182  |   -2.53 3170 |   +0.49  987 |  -14.69 2686 |  Navy
2914  Xander Wedlow             =  -2.04      102  |   -1.51 2999 |   -0.53 2276 |  -25.78 3077 |  Texas Southern
2915  Tajae Jones               =  -2.04       98  |   -1.51 3002 |   -0.53 2273 |  -32.38 3148 |  Wagner
2916  Rayzhon Bergersen         =  -2.04      140  |   -1.41 2955 |   -0.63 2372 |   -1.80 1729 |  Boise St.
2917  Kieran Mullen             =  -2.04       98  |   -1.60 3034 |   -0.45 2179 |   -9.44 2358 |  Fla. Atlantic
2918  Khayri Dunn               =  -2.05      157  |   +0.12 1485 |   -2.17 3145 |  -17.05 2796 |  UNC Asheville
2919  Donovan Rakotonanahary    =  -2.05      149  |   -0.96 2653 |   -1.09 2792 |  -16.35 2760 |  Northern Ky.
2920  Nasir Muhammad            =  -2.05      150  |   -1.89 3105 |   -0.16 1832 |  -10.92 2465 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Ryan Williams             =  -2.06       80  |   -0.42 2117 |   -1.63 3046 |  -24.58 3047 |  Northeastern
2922  Emmett Marquardt          =  -2.06      194  |   -1.26 2877 |   -0.80 2543 |  -18.84 2870 |  Eastern Wash.
2923  Matar Diop                =  -2.07       73  |   -1.36 2929 |   -0.71 2469 |  -31.86 3141 |  Lindenwood
2924  Rontavious Blackshear     =  -2.07       93  |   -1.10 2767 |   -0.97 2708 |  -22.50 2991 |  Niagara
2925  Quincy Allen              =  -2.07      148  |   -0.44 2133 |   -1.63 3043 |  -20.13 2917 |  Southeastern La.
2926  Keenan Garner             =  -2.07      164  |   +0.21 1387 |   -2.29 3159 |  -12.54 2554 |  Central Mich.
2927  Jack Sullivan             =  -2.07      218  |   -1.07 2747 |   -1.00 2730 |   -9.83 2392 |  Yale
2928  Michael Wilson Jr.        =  -2.08      277  |   -0.93 2634 |   -1.15 2822 |  -14.17 2652 |  Canisius
2929  Luke Mayberry             =  -2.08      116  |   -1.30 2897 |   -0.78 2527 |  -18.93 2876 |  Navy
2930  Greg Grays Jr.            =  -2.08       96  |   -0.62 2313 |   -1.47 2987 |  -27.77 3109 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Derrian Ford              =  -2.09      200  |   -0.75 2464 |   -1.34 2928 |   -7.65 2208 |  Temple
2932  Braylon Jackson           =  -2.09       65  |   -1.19 2829 |   -0.90 2627 |  -27.80 3110 |  South Carolina St.
2933  Sayed Sayed               =  -2.09      126  |   -1.92 3109 |   -0.17 1848 |  -24.15 3037 |  Texas Southern
2934  LeBron Thomas             =  -2.09       78  |   -1.07 2740 |   -1.02 2747 |  -25.57 3074 |  Green Bay
2935  Chuck Hare                =  -2.10      151  |   -0.71 2414 |   -1.39 2950 |  -17.80 2830 |  Holy Cross
2936  Luca Soroa Schaller       =  -2.10      287  |   -0.55 2240 |   -1.55 3017 |  -15.78 2734 |  Bucknell
2937  Anthony Finkley           =  -2.10      161  |   -1.17 2814 |   -0.93 2658 |  -10.43 2432 |  La Salle
2938  Cole Edelen               =  -2.10      111  |   -2.07 3133 |   -0.03 1653 |   -8.92 2320 |  Fairfield
2939  Daniel Johnson            =  -2.10      174  |   -0.43 2120 |   -1.68 3064 |  -19.16 2887 |  Bethune-Cookman
2940  Cam Estevez               =  -2.11      127  |   -2.03 3129 |   -0.07 1717 |  -29.06 3121 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Tanner Thomas             =  -2.11      191  |   -1.39 2942 |   -0.71 2471 |  -12.16 2534 |  Hofstra
2942  Vasean Allette            =  -2.11      229  |   -1.37 2932 |   -0.74 2493 |  -14.13 2650 |  LIU
2943  Kelcy Phipps              =  -2.12      191  |   -1.06 2733 |   -1.06 2770 |  -14.52 2671 |  UNC Asheville
2944  Kedrick Osby              =  -2.12      143  |   -1.20 2837 |   -0.92 2650 |  -18.66 2857 |  LSU New Orleans
2945  Ace Valentine             =  -2.12      196  |   -0.73 2438 |   -1.39 2957 |  -18.59 2852 |  Robert Morris
2946  Kade Sebastian            =  -2.14       82  |   -1.27 2880 |   -0.87 2605 |  -17.19 2801 |  American
2947  Maxime Carrio             =  -2.15       82  |   -1.12 2778 |   -1.03 2753 |  -22.29 2985 |  East Texas A&M
2948  Spencer Elliott           =  -2.17       79  |   -1.27 2878 |   -0.90 2637 |  -13.71 2625 |  UNCW
2949  Parby Kabamba             =  -2.18       85  |   -1.12 2782 |   -1.05 2766 |  -18.87 2872 |  Radford
2950  Mike James                =  -2.18      121  |   -0.85 2571 |   -1.33 2925 |  -25.03 3064 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Aaron Powell              =  -2.18      128  |   -1.13 2788 |   -1.05 2767 |  -21.82 2966 |  Weber St.
2952  Jaxon Olvera              =  -2.19      211  |   -0.70 2410 |   -1.48 2992 |  -10.42 2428 |  Portland
2953  Raysean Johnson           =  -2.19      130  |   -1.49 2986 |   -0.70 2456 |  -21.83 2967 |  FDU
2954  Je'kel Cotton             =  -2.20       88  |   -0.02 1650 |   -2.18 3146 |  -28.87 3120 |  Detroit Mercy
2955  Quron Elliott             =  -2.20      141  |   -0.50 2197 |   -1.70 3075 |  -15.83 2738 |  Manhattan
2956  Yesan Warren              =  -2.20       80  |   -2.03 3130 |   -0.17 1844 |  -25.97 3082 |  Southern Ind.
2957  Rex Stirling              =  -2.21       79  |   -1.40 2945 |   -0.80 2553 |  -31.98 3144 |  Jacksonville
2958  Myles Parker              =  -2.21      111  |   -1.59 3031 |   -0.62 2364 |  -13.72 2627 |  Marist
2959  Shaedon Simpson           =  -2.21       75  |   -1.48 2985 |   -0.72 2475 |  -27.68 3107 |  Saint Peter's
2960  Elijah Mitchell           =  -2.21      196  |   -1.65 3046 |   -0.57 2316 |  -24.85 3055 |  Prairie View


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Kevin McCarthy            =  -2.21      161  |   -0.97 2662 |   -1.24 2877 |  -15.13 2708 |  Army West Point
2962  Quincy Wadley             =  -2.22       67  |   -0.58 2269 |   -1.64 3048 |  -16.06 2747 |  Oklahoma
2963  Marcus Hall               =  -2.22      245  |   -0.59 2278 |   -1.63 3042 |  -13.01 2587 |  Green Bay
2964  Titas Sargiunas           =  -2.22      251  |   -1.11 2773 |   -1.11 2801 |  -13.68 2623 |  Lipscomb
2965  DJ Davis                  =  -2.23      126  |   -0.61 2302 |   -1.62 3038 |  -26.29 3086 |  Jackson St.
2966  Jamyron Keller            =  -2.23      144  |   -1.73 3067 |   -0.49 2231 |  -17.75 2827 |  Louisiana
2967  Kyle Morgan               =  -2.23      158  |   -1.06 2735 |   -1.17 2832 |  -15.28 2715 |  Winthrop
2968  Ashton Hardaway           =  -2.23       60  |   -1.77 3080 |   -0.46 2195 |  -33.46 3155 |  Coastal Carolina
2969  Deondrea Lindsey          =  -2.24      126  |   -1.30 2900 |   -0.94 2670 |  -24.46 3045 |  Tennessee St.
2970  Favour Aire               =  -2.25       80  |   -1.42 2957 |   -0.83 2578 |  -32.91 3152 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Brendan Johnson           =  -2.25      235  |   -2.00 3122 |   -0.25 1947 |  -20.74 2934 |  Coppin St.
2972  Caleb Cameron             =  -2.26      180  |   -0.32 1996 |   -1.94 3119 |  -27.42 3102 |  Mississippi Val.
2973  Jordan Skyers             =  -2.27      210  |   -1.07 2742 |   -1.20 2853 |  -19.16 2886 |  Norfolk St.
2974  KJ Greene                 =  -2.27      255  |   -1.06 2738 |   -1.21 2858 |   -5.89 2057 |  Tulane
2975  Dante Kearse              =  -2.27      144  |   -0.06 1690 |   -2.21 3150 |  -22.52 2993 |  Queens (NC)
2976  Mekhi Connor              =  -2.27      149  |   -1.85 3100 |   -0.43 2157 |  -20.15 2918 |  UIW
2977  Jon Carroll               =  -2.28      213  |   -1.21 2844 |   -1.06 2773 |   -6.30 2094 |  Drake
2978  Seth Brown                =  -2.28      180  |   -1.51 3000 |   -0.77 2516 |  -20.19 2919 |  Gardner-Webb
2979  Pearse McGuinn            =  -2.28      105  |   -0.27 1935 |   -2.01 3126 |  -25.87 3079 |  Stonehill
2980  Kendall Blue              =  -2.28      145  |   -0.60 2285 |   -1.68 3070 |   -8.98 2325 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Logan Threatt             =  -2.29       85  |   -1.46 2975 |   -0.83 2580 |  -26.46 3087 |  Denver
2982  Kyrell Shaw               =  -2.29      101  |   -1.11 2775 |   -1.18 2841 |  -24.19 3039 |  Morehead St.
2983  Tristen Wilson            =  -2.30      242  |   -2.24 3152 |   -0.06 1692 |  -13.27 2598 |  Holy Cross
2984  Phillip Tillman           =  -2.30      250  |   -1.95 3117 |   -0.35 2074 |  -21.07 2947 |  ULM
2985  Jamie Phillips Jr.        =  -2.30      175  |   +0.18 1435 |   -2.48 3170 |  -18.38 2849 |  Jacksonville
2986  Andre Ngomabie            =  -2.31       68  |   -0.73 2442 |   -1.58 3025 |  -28.21 3114 |  South Carolina St.
2987  Nigel Thomas              =  -2.31      116  |   -1.26 2873 |   -1.05 2764 |  -33.14 3153 |  Alcorn
2988  Truman Byrne              =  -2.31      190  |   -0.74 2463 |   -1.57 3021 |  -18.37 2848 |  Lipscomb
2989  Anthony Arrington, Jr.    =  -2.32      180  |   -1.11 2774 |   -1.21 2861 |  -15.14 2709 |  Mount St. Mary's
2990  Julius Gizzi              =  -2.33      139  |   -0.59 2279 |   -1.73 3086 |  -21.14 2948 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Cam Amboree               =  -2.33      101  |   -1.07 2744 |   -1.25 2888 |  -36.45 3167 |  Southern U.
2992  Zach Kraft                =  -2.33      194  |   -0.80 2523 |   -1.53 3009 |   -8.79 2304 |  North Dakota
2993  Jacob Wassler             =  -2.34      190  |   -0.41 2097 |   -1.93 3117 |  -18.48 2850 |  Bellarmine
2994  Taison Chatman            =  -2.34      118  |   -1.68 3052 |   -0.66 2402 |  -10.85 2460 |  Utah
2995  Teon Tindal               =  -2.34       96  |   -1.24 2856 |   -1.11 2798 |  -21.72 2963 |  South Carolina St.
2996  Jacen Holloway            =  -2.34      235  |   -1.93 3112 |   -0.42 2139 |  -10.20 2415 |  Army West Point
2997  Shelton Henton            =  -2.35      125  |   -1.22 2849 |   -1.13 2814 |  -13.48 2608 |  Lafayette
2998  Mark Butler               =  -2.35      195  |   -1.52 3006 |   -0.83 2576 |  -21.79 2965 |  Rider
2999  Ethan Blackmon            =  -2.35       75  |   -1.54 3014 |   -0.81 2557 |  -18.70 2858 |  Louisiana Tech
3000  Jacoi Hutchinson          =  -2.36      221  |   -1.40 2946 |   -0.95 2683 |  -13.58 2617 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Juok Riak                 =  -2.37       85  |   -0.85 2575 |   -1.52 3001 |  -29.56 3126 |  Southern Utah
3002  Petar Ivancic             =  -2.37       94  |   -1.48 2984 |   -0.90 2629 |  -13.20 2593 |  CSU Bakersfield
3003  Mason Porter-Brown        =  -2.38      118  |   -1.13 2785 |   -1.25 2885 |  -11.54 2499 |  Fla. Atlantic
3004  Tanner Cuff               =  -2.39      133  |   -1.09 2760 |   -1.30 2914 |   -9.55 2371 |  Hawaii
3005  Sean Van Dorn Jr.         =  -2.39       77  |   -0.19 1846 |   -2.20 3149 |  -43.08 3182 |  Southern U.
3006  Nate Fouts                =  -2.39      200  |   -1.00 2682 |   -1.39 2953 |  -16.84 2787 |  Canisius
3007  Armani Mighty             =  -2.39       60  |   -1.62 3037 |   -0.77 2518 |  -15.24 2713 |  Pittsburgh
3008  Jayden Kelsey             =  -2.40      141  |   -0.85 2574 |   -1.55 3014 |  -12.92 2579 |  Binghamton
3009  Jess Esso Essis           =  -2.41      145  |   -2.17 3138 |   -0.24 1929 |  -19.35 2896 |  Cal Poly
3010  Jo Van Buggenhout         =  -2.41       92  |   -1.57 3025 |   -0.84 2589 |  -21.73 2964 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Jahmari Hamilton-Brown    =  -2.41      103  |   -1.19 2831 |   -1.22 2866 |  -45.42 3184 |  Ark.-Pine Bluff
3012  John Roland               =  -2.41       84  |   -0.76 2481 |   -1.65 3051 |  -23.90 3032 |  William & Mary
3013  Olavi Suutela             =  -2.41       85  |   -0.09 1720 |   -2.32 3163 |  -18.70 2859 |  UC San Diego
3014  Denver Anglin             =  -2.42      215  |   -0.75 2474 |   -1.66 3060 |  -10.09 2409 |  Merrimack
3015  Andre Pasha               =  -2.42      213  |   -1.72 3063 |   -0.70 2454 |  -11.62 2508 |  Bryant
3016  Sean Griffin              =  -2.43      104  |   -1.90 3106 |   -0.53 2271 |  -22.78 3000 |  Navy
3017  Chase Dawson              =  -2.43      219  |   -0.00 1630 |   -2.43 3169 |  -17.03 2793 |  Morehead St.
3018  Jah-Mel Bruce             =  -2.43      130  |   -1.36 2931 |   -1.07 2778 |  -20.54 2927 |  Nicholls
3019  Daniel Michelini-Jackson  =  -2.43      167  |   -1.13 2791 |   -1.29 2913 |  -18.74 2865 |  A&M-Corpus Christi
3020  Ethan Duncan              =  -2.43      147  |   -1.19 2828 |   -1.24 2876 |  -12.69 2560 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Augustine Ekwe            =  -2.43      234  |   -1.18 2826 |   -1.25 2880 |  -18.94 2878 |  Weber St.
3022  Kaden Rickard             =  -2.44       98  |   -1.60 3033 |   -0.84 2591 |  -13.44 2607 |  Kennesaw St.
3023  Andrew Nagy               =  -2.44      165  |   -1.49 2991 |   -0.95 2677 |  -17.14 2799 |  North Dakota St.
3024  Rob Diaz III              =  -2.45      240  |   -0.78 2499 |   -1.67 3062 |  -13.23 2596 |  North Dakota St.
3025  Trenton Walters           =  -2.45       91  |   -1.79 3087 |   -0.66 2405 |  -25.39 3073 |  Niagara
3026  Royal Blue Smith          =  -2.46      122  |   -0.54 2234 |   -1.92 3113 |  -10.51 2436 |  Arkansas St.
3027  Jakai Sanders             =  -2.46      145  |   -0.83 2551 |   -1.63 3045 |  -22.36 2988 |  Monmouth
3028  Jude Haigh                =  -2.47      112  |   -1.08 2756 |   -1.39 2952 |  -23.63 3028 |  Holy Cross
3029  John St. Germain III      =  -2.47      131  |   -2.38 3158 |   -0.09 1737 |  -20.63 2931 |  Holy Cross
3030  Geon Hutchins             =  -2.48      143  |   -1.85 3103 |   -0.63 2376 |  -14.80 2691 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Adam Boyd                 =  -2.49      138  |   -1.59 3032 |   -0.90 2636 |   -9.07 2332 |  Louisiana Tech
3032  Saxby Sunderland          =  -2.50      194  |   -1.43 2958 |   -1.07 2777 |  -28.01 3112 |  Alcorn
3033  Chris Fields Jr.          =  -2.50      287  |   -0.68 2388 |   -1.81 3099 |  -23.35 3020 |  Oakland
3034  Darrion Sutton            =  -2.50      114  |   -1.07 2743 |   -1.43 2972 |  -21.51 2955 |  Southeast Mo. St.
3035  Robert Cowherd            =  -2.51      113  |   -0.79 2515 |   -1.72 3080 |  -29.45 3124 |  ULM
3036  Ben Pearce                =  -2.53      265  |   -1.76 3076 |   -0.77 2511 |  -11.79 2518 |  Manhattan
3037  Caden Hawkins             =  -2.53       69  |   -0.76 2484 |   -1.76 3091 |  -23.59 3026 |  Southern Ill.
3038  Christian Richardson      =  -2.54      122  |   -1.08 2751 |   -1.46 2984 |  -36.55 3168 |  Alcorn
3039  Miles Webb                =  -2.54      162  |   -0.75 2468 |   -1.79 3094 |  -16.61 2768 |  USC Upstate
3040  Ty Francis                =  -2.54      226  |   -1.75 3074 |   -0.79 2530 |  -15.50 2724 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Jackson Seastrunk         =  -2.54       86  |   -1.01 2689 |   -1.53 3007 |  -21.43 2953 |  Bradley
3042  Coen Collier              =  -2.54      131  |   -2.16 3137 |   -0.38 2104 |  -18.06 2835 |  USC Upstate
3043  Roman Miller              =  -2.55       71  |   -0.81 2533 |   -1.74 3089 |  -37.34 3171 |  Stetson
3044  Devon Arlington           =  -2.56      145  |   -1.55 3018 |   -1.01 2739 |  -23.20 3017 |  Stonehill
3045  Ibrahima Traore           =  -2.56      170  |   -2.22 3148 |   -0.34 2066 |  -12.37 2547 |  Morgan St.
3046  Josiah Dunham             =  -2.57      130  |   -2.08 3134 |   -0.50 2233 |  -23.43 3022 |  Southern Ind.
3047  Langston Reynolds         =  -2.58      189  |   -2.28 3154 |   -0.30 2017 |  -18.21 2840 |  Northern Colo.
3048  Braylon Johnson           =  -2.58      110  |   -0.99 2674 |   -1.60 3031 |  -42.05 3181 |  Ark.-Pine Bluff
3049  Jalen Griffith            =  -2.59      117  |   -1.51 3004 |   -1.08 2785 |  -26.66 3094 |  Eastern Wash.
3050  Dylan Warlick             =  -2.59      227  |   -1.31 2903 |   -1.29 2906 |  -20.35 2923 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Deven Bates               =  -2.60       81  |   -1.33 2923 |   -1.27 2897 |  -20.83 2938 |  Louisiana Tech
3052  John Broom                =  -2.61      248  |   +0.29 1310 |   -2.90 3182 |   -8.01 2235 |  Vermont
3053  Justin Page               =  -2.61      143  |   -0.36 2044 |   -2.25 3156 |  -32.29 3146 |  Southern U.
3054  Jayden Moore              =  -2.62      132  |   -1.64 3044 |   -0.98 2713 |  -15.11 2706 |  North Dakota
3055  Khalil Badru              =  -2.62      143  |   -0.45 2152 |   -2.17 3144 |  -13.98 2644 |  Vermont
3056  Julien Smith              =  -2.62       71  |   -3.08 3186 |   +0.46 1027 |  -29.90 3131 |  Mount St. Mary's
3057  Jason Kimbrough Jr.       =  -2.62      241  |   -1.08 2753 |   -1.54 3013 |  -21.94 2972 |  Texas Southern
3058  Manning Shareef           =  -2.62      130  |   -0.90 2616 |   -1.73 3083 |  -22.96 3008 |  Northern Colo.
3059  Dyllan Thompson           =  -2.63      110  |   -0.70 2411 |   -1.93 3116 |  -25.99 3083 |  Weber St.
3060  Caleb Williams            =  -2.64      153  |   -0.77 2496 |   -1.86 3105 |  -21.61 2960 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Trent Edwards             =  -2.64      218  |   -2.97 3182 |   +0.33 1185 |  -11.06 2470 |  Morgan St.
3062  Tayshaun Wells            =  -2.64      152  |   -0.96 2651 |   -1.68 3067 |  -23.57 3025 |  Gardner-Webb
3063  Godswill Erheriene        =  -2.65      205  |   -1.26 2870 |   -1.39 2954 |  -19.93 2912 |  UIW
3064  Eddie Cooke III           =  -2.66      133  |   -2.41 3160 |   -0.25 1949 |  -24.31 3042 |  Robert Morris
3065  Luke Soden                =  -2.67      198  |   -0.26 1928 |   -2.41 3167 |  -18.88 2874 |  Bucknell
3066  Trevor Hennig             =  -2.68      165  |   -1.07 2741 |   -1.61 3035 |  -11.11 2472 |  ETSU
3067  Kyle Pock                 =  -2.70       72  |   -1.05 2723 |   -1.65 3053 |  -27.21 3101 |  UNI
3068  Xavier Istomin-Monroe     =  -2.70      132  |   -1.32 2915 |   -1.38 2948 |  -30.07 3133 |  Detroit Mercy
3069  Rocco Lamuno              =  -2.71      244  |   -1.04 2720 |   -1.67 3061 |  -18.21 2841 |  Bucknell
3070  Josiah Coleman            =  -2.71      192  |   -3.77 3189 |   +1.06  453 |   -9.72 2381 |  New Hampshire


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  J.C. Riley Jr.            =  -2.72       79  |   -0.62 2316 |   -2.10 3135 |  -31.88 3142 |  Norfolk St.
3072  Kahlil Singleton          =  -2.72      164  |   -1.49 2987 |   -1.24 2874 |  -18.54 2851 |  LSU New Orleans
3073  Willie Foster             =  -2.73      222  |   -1.47 2983 |   -1.26 2890 |  -16.18 2754 |  Northern Ky.
3074  Daniel Thomas             =  -2.74      218  |   -0.89 2613 |   -1.84 3102 |  -15.55 2728 |  UNC Asheville
3075  Brett Wright              =  -2.74      127  |   -0.43 2124 |   -2.31 3162 |  -20.67 2933 |  Long Beach St.
3076  Victor Vanderstraeten     =  -2.74      290  |   -1.08 2757 |   -1.66 3056 |  -16.98 2791 |  NJIT
3077  Steven Huan               =  -2.74       73  |   -2.50 3166 |   -0.24 1931 |  -34.26 3159 |  UMBC
3078  Sadiku Ibine Ayo          =  -2.75      151  |   -1.15 2803 |   -1.60 3032 |  -14.32 2660 |  Iona
3079  Rocco Awad                =  -2.76      170  |   -2.33 3155 |   -0.43 2155 |  -21.42 2952 |  NJIT
3080  JR Bartelus               =  -2.77      151  |   -2.14 3136 |   -0.63 2373 |  -22.54 2994 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  London Maiden             =  -2.77      171  |   -1.54 3012 |   -1.23 2869 |  -25.12 3065 |  Detroit Mercy
3082  Jaylen Wharton            =  -2.77       97  |   -1.39 2940 |   -1.38 2949 |  -37.59 3172 |  Prairie View
3083  Nikk Williams             =  -2.78      127  |   -1.97 3120 |   -0.81 2556 |  -29.41 3123 |  Jackson St.
3084  Devin Davenport           =  -2.78       96  |   -1.15 2801 |   -1.63 3047 |  -41.45 3180 |  Eastern Ill.
3085  Everett Barnes            =  -2.80      116  |   -1.78 3085 |   -1.02 2743 |  -25.90 3080 |  Loyola Maryland
3086  Devin Booker              =  -2.82      152  |   -1.38 2937 |   -1.45 2981 |  -16.57 2767 |  La Salle
3087  Noah Limol                =  -2.84       79  |   -1.45 2969 |   -1.39 2955 |  -29.52 3125 |  Mount St. Mary's
3088  Cole Farrell              =  -2.84      173  |   -1.98 3121 |   -0.87 2606 |  -19.61 2901 |  Niagara
3089  Chris Arias               =  -2.86      200  |   -0.55 2243 |   -2.31 3161 |  -14.04 2646 |  Wofford
3090  Tory James Jr.            =  -2.86      140  |   -1.66 3049 |   -1.20 2854 |  -32.21 3145 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Deraje Agbaosi            =  -2.86      183  |   -2.43 3162 |   -0.43 2165 |  -19.48 2899 |  Mercyhurst
3092  Nassim Mashhour           =  -2.88      283  |   -0.87 2586 |   -2.01 3127 |  -24.25 3041 |  Oakland
3093  Nick Jones                =  -2.89       95  |   -1.46 2980 |   -1.42 2969 |  -25.94 3081 |  LSU New Orleans
3094  Jinwoo Kim                =  -2.89      239  |   -1.43 2960 |   -1.46 2986 |  -14.54 2673 |  Navy
3095  Josh Pratt                =  -2.90      157  |   -1.91 3108 |   -1.00 2721 |   -4.59 1958 |  Columbia
3096  Gabriel Martinez          =  -2.90      178  |   -1.17 2819 |   -1.73 3084 |  -30.04 3132 |  Mississippi Val.
3097  Tyrell Bowles             =  -2.91      198  |   -2.85 3180 |   -0.06 1690 |  -16.70 2778 |  LIU
3098  Aaron Hall                =  -2.91       92  |   -2.17 3139 |   -0.74 2486 |  -37.73 3173 |  Southern U.
3099  Jermaine Coleman          =  -2.91      101  |   -1.62 3038 |   -1.29 2911 |  -27.54 3104 |  Youngstown St.
3100  Treven Raymon             =  -2.92      106  |   -1.78 3083 |   -1.14 2818 |  -24.90 3060 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Bahsil Laster             =  -2.92      207  |   -1.10 2768 |   -1.82 3100 |  -21.66 2961 |  Norfolk St.
3102  Nathan Ojukwu             =  -2.93      108  |   -0.79 2513 |   -2.14 3141 |  -27.55 3105 |  Northwestern St.
3103  Joshua DeCady             =  -2.93      180  |   -1.60 3035 |   -1.33 2926 |  -13.99 2645 |  Hofstra
3104  Vince Buzelis             =  -2.96      203  |   -1.57 3027 |   -1.40 2959 |   -9.39 2353 |  South Dakota
3105  Antonio Baker Jr.         =  -2.97       65  |   -1.16 2810 |   -1.81 3096 |  -46.36 3185 |  Florida A&M
3106  Dorian McMillian          =  -2.97      245  |   -2.19 3142 |   -0.78 2521 |  -22.22 2983 |  Jackson St.
3107  Jackson Furman            =  -2.99      167  |   -1.31 2907 |   -1.67 3063 |  -21.94 2970 |  Southeastern La.
3108  Kenneth Chime             =  -3.00      170  |   -0.89 2607 |   -2.11 3136 |  -23.51 3024 |  West Ga.
3109  Tymias Williams           =  -3.00      206  |   -1.13 2789 |   -1.87 3107 |  -28.65 3119 |  Mississippi Val.
3110  Khalil Farmer             =  -3.00      224  |   -1.03 2708 |   -1.97 3123 |  -21.58 2958 |  Rider


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Ayden Carter              =  -3.00      169  |   -0.27 1936 |   -2.73 3178 |  -25.38 3072 |  Detroit Mercy
3112  Davius Loury              =  -3.03       98  |   -1.68 3053 |   -1.35 2934 |  -31.72 3140 |  Chicago St.
3113  Trey Perry                =  -3.04      206  |   -1.77 3077 |   -1.27 2900 |  -16.52 2766 |  Coastal Carolina
3114  Flash Burton              =  -3.04      214  |   -2.25 3153 |   -0.79 2539 |  -21.30 2951 |  UMBC
3115  Jayme Mitchell Jr.        =  -3.04      147  |   -2.34 3156 |   -0.71 2462 |  -22.81 3001 |  Hampton
3116  Preist Ryan               =  -3.05      261  |   -1.94 3113 |   -1.11 2800 |  -16.25 2758 |  Canisius
3117  Armari Carraway           =  -3.10       95  |   -1.04 2714 |   -2.06 3130 |  -31.97 3143 |  Chicago St.
3118  Kaden Stuckey             =  -3.10      109  |   -0.95 2644 |   -2.15 3143 |  -32.70 3151 |  Le Moyne
3119  Jalen Brown               =  -3.10       98  |   -1.50 2992 |   -1.60 3033 |  -29.57 3127 |  Montana
3120  Tai Hamilton              =  -3.10      100  |   -1.87 3104 |   -1.23 2867 |  -28.37 3117 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Andrew Crawford           =  -3.12      158  |   -2.62 3175 |   -0.50 2240 |  -22.75 2999 |  Northern Colo.
3122  Drew McKenna              =  -3.12      169  |   -3.45 3187 |   +0.33 1195 |  -14.82 2692 |  New Hampshire
3123  Tayvion Tangiora          =  -3.13       72  |   -1.65 3047 |   -1.48 2989 |  -38.27 3174 |  Morehead St.
3124  Ken Walker                =  -3.14      107  |   -1.81 3093 |   -1.33 2923 |  -27.77 3108 |  Saint Peter's
3125  Ben Kalonji               =  -3.14      154  |   -1.75 3071 |   -1.40 2960 |  -23.42 3021 |  Chicago St.
3126  Kehlin Farooq             =  -3.15      206  |   -0.51 2214 |   -2.63 3174 |  -25.30 3069 |  Texas Southern
3127  Dani Pounds               =  -3.15      107  |   -2.24 3151 |   -0.92 2648 |  -26.54 3091 |  Louisiana
3128  Ta'Zir Smith              =  -3.18      153  |   -2.10 3135 |   -1.07 2779 |  -24.86 3056 |  Robert Morris
3129  Alvin Cole                =  -3.18      182  |   -2.62 3176 |   -0.56 2305 |  -26.61 3092 |  UMES
3130  Tanner Vogel              =  -3.18      149  |   -0.93 2633 |   -2.26 3158 |  -35.91 3164 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Gabe Pickens              =  -3.19       90  |   -0.82 2544 |   -2.37 3166 |  -28.36 3116 |  New Mexico St.
3132  Chas Lewless              =  -3.20      186  |   -2.20 3145 |   -1.00 2724 |  -22.11 2978 |  West Ga.
3133  Aidan Richard             =  -3.21      259  |   -2.72 3178 |   -0.49 2226 |  -15.31 2718 |  Holy Cross
3134  Matt Anglo                =  -3.21      131  |   -1.25 2859 |   -1.97 3122 |  -34.41 3160 |  Mississippi Val.
3135  Braylhan Thomas           =  -3.22      154  |   -1.67 3051 |   -1.55 3019 |  -32.34 3147 |  Alcorn
3136  Jhace Johnson             =  -3.24      172  |   -1.63 3041 |   -1.61 3034 |  -18.63 2855 |  Central Conn. St.
3137  Warren Marshall IV        =  -3.30      166  |   -1.83 3097 |   -1.48 2990 |  -29.80 3128 |  Oakland
3138  Calvin Sirmans            =  -3.31      221  |   -1.01 2693 |   -2.29 3160 |  -31.66 3139 |  Alcorn
3139  Cahmai Crosby             =  -3.31      188  |   -1.63 3043 |   -1.68 3069 |  -20.96 2944 |  Omaha
3140  Brandon Weston            =  -3.32      153  |   -1.94 3114 |   -1.37 2943 |  -17.32 2809 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Taj Bryant                =  -3.32      135  |   -3.03 3183 |   -0.29 1995 |  -33.95 3157 |  Wagner
3142  Lance Stone               =  -3.32      177  |   -0.97 2661 |   -2.35 3164 |  -26.88 3097 |  Detroit Mercy
3143  Pavle Stosic              =  -3.33       98  |   -1.64 3045 |   -1.69 3073 |  -36.63 3170 |  FDU
3144  Killian Gribben           =  -3.35      143  |   -2.37 3157 |   -0.98 2715 |  -22.00 2974 |  Maine
3145  Carter Berg-McLean        =  -3.35      181  |   -2.00 3124 |   -1.35 2932 |  -20.53 2926 |  Loyola Maryland
3146  John Kelly                =  -3.36      194  |   -2.17 3140 |   -1.19 2846 |  -22.90 3006 |  NJIT
3147  Mario Tatum, Jr.          =  -3.36      259  |   -1.18 2822 |   -2.19 3147 |  -18.95 2879 |  NJIT
3148  Jackson Skipper           =  -3.37      151  |   -1.29 2891 |   -2.08 3132 |  -24.66 3049 |  Gardner-Webb
3149  Bryce Baker               =  -3.39      239  |   -1.25 2864 |   -2.15 3142 |  -22.55 2995 |  Rider
3150  B.J. Davis-Ray            =  -3.42      233  |   -2.02 3128 |   -1.39 2958 |  -17.27 2806 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Nicholas McLean           =  -3.42      140  |   -1.31 2905 |   -2.11 3137 |  -26.51 3090 |  Queens (NC)
3152  Elijah Elliott            =  -3.42      169  |   -1.33 2916 |   -2.10 3134 |  -21.47 2954 |  North Florida
3153  Xavier Spencer            =  -3.45      178  |   -2.60 3174 |   -0.85 2593 |  -22.83 3002 |  Lindenwood
3154  Rayvon Griffith           =  -3.50      155  |   -0.26 1925 |   -3.24 3187 |  -24.48 3046 |  Cleveland St.
3155  Devin Ceaser              =  -3.50      176  |   -2.46 3163 |   -1.04 2760 |  -23.17 3014 |  UMBC
3156  Danny Stephens            =  -3.50      183  |   -2.51 3167 |   -1.00 2720 |  -16.39 2761 |  Western Ill.
3157  Juaquin Dixon             =  -3.52      140  |   -2.17 3141 |   -1.34 2930 |  -26.91 3098 |  West Ga.
3158  Trey Thomas               =  -3.54      219  |   -1.72 3065 |   -1.82 3101 |  -29.90 3130 |  Alcorn
3159  Dayjaun Anderson          =  -3.57      295  |   -1.45 2968 |   -2.12 3139 |  -21.97 2973 |  ULM
3160  CJ Smith                  =  -3.59      196  |   -1.78 3082 |   -1.81 3098 |  -39.35 3175 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Saadiq Moore              =  -3.60      151  |   -2.22 3149 |   -1.38 2946 |  -30.81 3136 |  UMES
3162  Jalen Tatum               =  -3.62      254  |   -2.23 3150 |   -1.39 2956 |  -36.15 3166 |  Ark.-Pine Bluff
3163  Tyler Spratt              =  -3.64      208  |   -1.52 3005 |   -2.12 3138 |  -26.46 3088 |  Detroit Mercy
3164  Bryan Akanmu              =  -3.65       66  |   -1.16 2807 |   -2.49 3171 |  -48.65 3188 |  Chicago St.
3165  Marqueas Bell             =  -3.68      154  |   -1.73 3066 |   -1.95 3120 |  -22.61 2996 |  Southeast Mo. St.
3166  James Jones               =  -3.74      170  |   -2.21 3146 |   -1.53 3008 |  -21.17 2949 |  Central Conn. St.
3167  Patrick O'Brien           =  -3.78      153  |   -2.94 3181 |   -0.84 2590 |  -28.05 3113 |  Bucknell
3168  Jai’chaunn Hayes          =  -3.80      196  |   -1.92 3111 |   -1.88 3110 |  -39.83 3177 |  Ark.-Pine Bluff
3169  Josh Powell               =  -3.81      128  |   -1.97 3119 |   -1.85 3103 |  -39.57 3176 |  Alcorn
3170  Clarence Massamba         =  -3.85      145  |   -2.42 3161 |   -1.43 2975 |  -15.75 2733 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Grant Whitaker            =  -3.86      115  |   -1.19 2830 |   -2.67 3176 |  -34.24 3158 |  Bellarmine
3172  Jordan Muller             =  -3.93      209  |   -1.95 3116 |   -1.98 3124 |  -14.64 2681 |  California Baptist
3173  Malek Robinson            =  -3.97      190  |   -1.85 3099 |   -2.13 3140 |  -24.23 3040 |  Chicago St.
3174  Ries Naugle               =  -4.00      238  |   -1.74 3069 |   -2.25 3157 |  -16.84 2788 |  USC Upstate
3175  Daniel Dormu              =  -4.03      179  |   -1.79 3086 |   -2.24 3153 |  -33.95 3156 |  Southern U.
3176  Trenton Ruth              =  -4.06      160  |   -2.02 3127 |   -2.03 3129 |  -29.13 3122 |  Stonehill
3177  Jesse Mcintosh            =  -4.07      121  |   -0.21 1870 |   -3.86 3189 |  -26.87 3096 |  William & Mary
3178  Karris Bilal              =  -4.23      275  |   -2.53 3171 |   -1.70 3074 |  -24.44 3044 |  Texas Southern
3179  Jahseem Felton            =  -4.24      135  |   -2.02 3125 |   -2.22 3151 |  -41.14 3179 |  Alcorn
3180  Micah Bell                =  -4.28      158  |   -2.56 3172 |   -1.72 3082 |  -35.65 3163 |  Prairie View


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 29
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Kalli Johnson             =  -4.30      147  |   -1.74 3070 |   -2.55 3173 |  -45.26 3183 |  Ark.-Pine Bluff
3182  Jaden Kempson             =  -4.44      181  |   -2.52 3169 |   -1.92 3114 |  -32.65 3150 |  Florida A&M
3183  Clinton Efinda            =  -4.46      261  |   -1.71 3060 |   -2.75 3180 |  -19.63 2903 |  Canisius
3184  Jaden Miller              =  -4.49      153  |   -1.10 2765 |   -3.40 3188 |  -41.10 3178 |  Eastern Ill.
3185  Ma'Kye Taylor             =  -4.66      196  |   -3.04 3184 |   -1.61 3036 |  -36.62 3169 |  Alcorn
3186  MACALEAB.RICH             =  -4.71      139  |   -2.49 3164 |   -2.22 3152 |  -46.79 3186 |  Ark.-Pine Bluff
3187  Markus Blackwell          =  -4.97       77  |   -3.06 3185 |   -1.91 3112 |  -62.15 3189 |  Eastern Ill.
3188  Daisean Williford         =  -5.26      178  |   -2.59 3173 |   -2.66 3175 |  -34.48 3161 |  Florida A&M
3189  Creed Williamson          =  -6.52      227  |   -3.58 3188 |   -2.94 3183 |  -47.40 3187 |  Ark.-Pine Bluff
```
