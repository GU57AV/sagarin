# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-11-27. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 November 27 Friday, 1184 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 56+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +5.0 points
per 40 minutes; pace = 70.4 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Andrej Stojakovic         =  +5.96      246  |   +5.03    1 |   +0.93  524 |  +34.62   14 |  Illinois
   2  Quinn Ellis               =  +5.68      275  |   +2.90   24 |   +2.78   11 |  +25.10  111 |  St. John's (NY)
   3  Sebastian Williams-Adams  =  +5.56      197  |   +3.31   12 |   +2.25   39 |  +39.03    2 |  Vanderbilt
   4  Tyler Tanner              =  +5.52      251  |   +2.34   67 |   +3.18    4 |  +33.93   18 |  Vanderbilt
   5  Isaac Asuma               =  +5.49      212  |   +3.66    5 |   +1.83  106 |  +30.66   36 |  Minnesota
   6  Thijs De Ridder           =  +5.41      249  |   +3.39   11 |   +2.02   71 |  +28.83   56 |  Virginia
   7  Toni Bryant               =  +5.28      211  |   +2.66   41 |   +2.61   16 |  +38.77    3 |  Missouri
   8  Motiejus Krivas           =  +5.21      241  |   +3.09   20 |   +2.12   55 |  +23.25  152 |  Arizona
   9  Asim Djulovic             =  +5.03      217  |   +3.74    3 |   +1.30  280 |  +24.81  119 |  Butler
  10  Donovan Dent              =  +4.84      292  |   +1.77  194 |   +3.07    6 |  +25.13  110 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Pryce Sandfort            =  +4.81      211  |   +3.63    6 |   +1.18  344 |  +29.38   52 |  Nebraska
  12  Ace Glass III             =  +4.76      192  |   +2.60   48 |   +2.17   46 |  +37.41    6 |  Vanderbilt
  13  Simon Majok               =  +4.70      118  |   +1.49  307 |   +3.21    3 |  +34.19   17 |  Nevada
  14  Jermaine O'Neal Jr.       =  +4.67      142  |   +2.60   47 |   +2.07   65 |  +36.04    8 |  SMU
  15  Tomislav Ivisic           =  +4.63      192  |   +3.70    4 |   +0.94  516 |  +36.30    7 |  Illinois
  16  Amari Allen               =  +4.59      239  |   +2.59   49 |   +2.01   74 |  +19.36  265 |  Alabama
  17  Zavier Zens               =  +4.55      205  |   +3.17   16 |   +1.38  249 |  +33.76   20 |  Illinois
  18  Dedan Thomas Jr.          =  +4.53      209  |   +2.67   40 |   +1.87   97 |  +25.53  100 |  Houston
  19  Sam Lewis                 =  +4.53      262  |   +2.27   79 |   +2.26   37 |  +25.32  102 |  Virginia
  20  Urban Klavzar             =  +4.51      183  |   +2.71   35 |   +1.81  114 |  +23.65  143 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Quentin Coleman           =  +4.47      210  |   +4.04    2 |   +0.42 1031 |  +31.39   29 |  Illinois
  22  Eric Dailey Jr.           =  +4.41      228  |   +2.31   72 |   +2.10   61 |  +28.03   64 |  UCLA
  23  Alijah Arenas             =  +4.41      257  |   +2.67   39 |   +1.73  131 |  +23.27  151 |  Southern California
  24  Jaylen Petty              =  +4.39      214  |   +2.17   89 |   +2.22   40 |  +27.87   65 |  UCLA
  25  Cayden Boozer             =  +4.30      141  |   +2.16   91 |   +2.14   50 |  +30.01   43 |  Duke
  26  Austin Goosby             =  +4.26      213  |   +1.17  466 |   +3.09    5 |  +30.64   37 |  Texas
  27  Ethan Brown               =  +4.25      229  |   +3.19   15 |   +1.06  427 |  +32.26   24 |  Illinois
  28  Tounde Yessoufou          =  +4.25      208  |   +2.06  113 |   +2.19   41 |  +26.13   93 |  St. John's (NY)
  29  Jeremy Dent-Smith         =  +4.21      214  |   +3.08   21 |   +1.13  373 |  +19.59  260 |  Saint Mary's (CA)
  30  Michael Ruzic             =  +4.21      199  |   +2.08  108 |   +2.13   53 |  +30.23   41 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  J.P. Estrella             =  +4.21      223  |   +3.52    8 |   +0.68  745 |  +13.56  542 |  Michigan
  32  Brady Koehler             =  +4.20      234  |   +3.59    7 |   +0.61  827 |  +21.01  217 |  Notre Dame
  33  Chandler Bing             =  +4.19      202  |   +2.91   23 |   +1.28  290 |  +34.21   15 |  Vanderbilt
  34  Rodney Rice               =  +4.16      268  |   +1.91  151 |   +2.25   38 |  +22.91  159 |  Southern California
  35  Jaeden Mustaf             =  +4.10      210  |   +1.58  261 |   +2.53   19 |  +27.80   68 |  Indiana
  36  Isaiah Johnson            =  +4.10      224  |   +2.35   66 |   +1.76  127 |  +26.78   83 |  Texas
  37  Ivan Kharchenkov          =  +4.07      282  |   +2.77   30 |   +1.30  278 |  +18.02  318 |  Arizona
  38  Thomas Haugh              =  +4.03      252  |   +3.22   14 |   +0.81  619 |  +16.04  401 |  Florida
  39  Dallin Hall               =  +3.98      226  |   +3.42   10 |   +0.56  879 |  +29.96   44 |  Utah St.
  40  Matas Vokietaitis         =  +3.97      205  |   +1.65  232 |   +2.32   33 |  +29.52   51 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Tyran Stokes              =  +3.96      184  |   +1.44  326 |   +2.52   20 |  +24.71  122 |  Kansas
  42  Luka Bogavac              =  +3.93      106  |   +2.79   28 |   +1.14  369 |  +33.38   22 |  Oklahoma St.
  43  Kael Combs                =  +3.91      107  |   +1.90  152 |   +2.01   73 |  +33.56   21 |  Iowa
  44  Abdi Bashir Jr.           =  +3.88      206  |   +2.42   59 |   +1.45  218 |  +28.17   62 |  LSU
  45  Brandon Williams          =  +3.83      150  |   +2.16   93 |   +1.68  144 |  +35.95    9 |  UCLA
  46  Shelton Henderson         =  +3.82      266  |   +0.87  687 |   +2.95    7 |  +24.04  133 |  Miami (FL)
  47  Ben Hammond               =  +3.82      218  |   +2.19   86 |   +1.63  161 |  +21.74  191 |  Virginia Tech
  48  Damarion Dennis           =  +3.81      156  |   +0.97  609 |   +2.83   10 |  +29.16   53 |  Texas Tech
  49  Dra Gibbs-Lawhorn         =  +3.78      216  |   +1.80  185 |   +1.98   75 |  +23.35  149 |  Texas Tech
  50  Jalen Shelley             =  +3.76      207  |   +2.69   38 |   +1.07  419 |  +21.07  213 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Peter Bandelj             =  +3.76      178  |   +1.01  582 |   +2.75   12 |  +21.06  214 |  Nevada
  52  Jacob Cofie               =  +3.76      186  |   +1.37  359 |   +2.39   28 |  +26.11   94 |  Southern California
  53  Baye Ndongo               =  +3.73      236  |   +2.09  107 |   +1.65  155 |  +20.73  226 |  Pittsburgh
  54  Cruz Davis                =  +3.70      274  |   +0.45 1107 |   +3.26    2 |  +20.86  220 |  Texas Tech
  55  Tre Singleton             =  +3.70      211  |   +1.19  448 |   +2.51   21 |  +15.93  404 |  Iowa St.
  56  Chase McCarty             =  +3.68      150  |   +1.35  366 |   +2.32   32 |  +26.96   82 |  Houston
  57  Xavion Staton             =  +3.65      190  |   +2.69   37 |   +0.96  504 |  +26.51   87 |  Oregon St.
  58  Damon Wilkinson           =  +3.63      136  |   +1.89  159 |   +1.74  129 |  +31.64   28 |  Nebraska
  59  Ben Henshall              =  +3.63      169  |   +1.75  200 |   +1.88   95 |  +26.14   92 |  Ole Miss
  60  Joseph Tugler             =  +3.61      164  |   +1.94  145 |   +1.68  146 |  +24.81  120 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Brent Bland               =  +3.60      147  |   +1.98  135 |   +1.62  165 |  +30.13   42 |  Miami (FL)
  62  Adonis Ratliff            =  +3.60      166  |   +1.97  137 |   +1.63  162 |  +30.34   39 |  Southern California
  63  Wes Enis                  =  +3.60      256  |   +2.57   51 |   +1.02  457 |  +15.87  408 |  Creighton
  64  Layden Blocker            =  +3.58      181  |   +0.70  847 |   +2.88    8 |  +21.67  196 |  DePaul
  65  Adam Clark                =  +3.57      215  |   +1.51  299 |   +2.07   66 |  +22.65  166 |  Ole Miss
  66  Evan Ipsaro               =  +3.57      144  |   +1.82  180 |   +1.75  128 |  +21.79  190 |  Miami (OH)
  67  Caleb Gaskins             =  +3.53      184  |   +1.42  336 |   +2.11   58 |  +31.88   27 |  Miami (FL)
  68  Jonathan Powell           =  +3.53      292  |   +1.65  233 |   +1.89   94 |  +17.82  325 |  Pittsburgh
  69  Kingston Tosi             =  +3.50      184  |   +2.01  127 |   +1.49  201 |  +29.58   50 |  Utah St.
  70  Collin Chandler           =  +3.50      241  |   +3.12   18 |   +0.39 1074 |  +18.22  309 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Ryder Frost               =  +3.50      111  |   +1.19  449 |   +2.31   35 |  +34.67   13 |  George Washington
  72  Mercy Miller              =  +3.50      184  |   +2.93   22 |   +0.58  864 |  +24.70  123 |  Houston
  73  Robert Wright III         =  +3.48      123  |   +3.14   17 |   +0.34 1131 |  +29.68   48 |  BYU
  74  Stefan Vaaks              =  +3.48      203  |   +2.39   61 |   +1.09  402 |  +31.31   31 |  Illinois
  75  Chance Mallory            =  +3.48      259  |   +2.82   27 |   +0.66  777 |  +22.54  167 |  Virginia
  76  Juke Harris               =  +3.47      202  |   +1.12  489 |   +2.35   30 |  +19.41  263 |  Tennessee
  77  DJ Hall                   =  +3.46      205  |   +2.77   29 |   +0.68  748 |  +23.90  137 |  Texas St.
  78  Darren Harris             =  +3.46      215  |   +3.26   13 |   +0.20 1332 |  +24.89  116 |  Indiana
  79  David Iweze               =  +3.45       78  |   +1.38  356 |   +2.07   64 |  +38.58    4 |  Cincinnati
  80  Jake Hall                 =  +3.44      182  |   +2.04  120 |   +1.40  237 |  +20.56  231 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Dylan Mingo               =  +3.43      193  |   +1.89  158 |   +1.54  185 |  +20.68  227 |  Baylor
  82  Keanu Dawes               =  +3.42      163  |   +1.76  195 |   +1.66  153 |  +23.51  147 |  Kansas
  83  Antwone Woolfolk          =  +3.42      138  |   +1.30  384 |   +2.12   57 |  +21.43  203 |  Miami (OH)
  84  Alvaro Folgueiras         =  +3.41      187  |   +2.32   71 |   +1.09  401 |  +17.35  339 |  Louisville
  85  Braylon Mullins           =  +3.41      158  |   +2.33   69 |   +1.08  409 |  +18.88  282 |  UConn
  86  Joe Philon III            =  +3.40      167  |   +1.92  150 |   +1.48  207 |  +29.89   45 |  UCLA
  87  Gavin Walsh               =  +3.40      197  |   +2.52   55 |   +0.89  560 |  +15.68  421 |  UNCW
  88  Mason Falslev             =  +3.40      225  |   +2.84   26 |   +0.57  875 |  +28.20   61 |  Utah St.
  89  Dovydas Butka             =  +3.40      211  |   +1.63  242 |   +1.77  122 |  +16.16  396 |  Boise St.
  90  Michael Gray Jr.          =  +3.38      138  |   +1.19  455 |   +2.19   42 |  +19.69  254 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Coen Carr                 =  +3.36      141  |   +1.78  192 |   +1.58  174 |  +23.13  155 |  Michigan St.
  92  Brayden Shorter           =  +3.34      179  |   +1.30  389 |   +2.05   67 |  +27.07   80 |  Murray St.
  93  Caleb Holt                =  +3.34      255  |   +2.32   70 |   +1.02  465 |  +17.60  332 |  Arizona
  94  Kimani Hamilton           =  +3.33      207  |   +1.56  268 |   +1.77  123 |  +15.28  438 |  Mississippi St.
  95  Trey Kaufman-Renn         =  +3.32      209  |   +0.85  706 |   +2.47   22 |  +20.24  241 |  Kansas
  96  Vincent Iwuchukwu         =  +3.30      195  |   +3.10   19 |   +0.21 1320 |  +18.34  304 |  Georgetown
  97  John Mobley Jr.           =  +3.27      218  |   +1.86  169 |   +1.41  234 |  +14.45  490 |  Ohio St.
  98  Cale Jacobsen             =  +3.27      181  |   +0.86  701 |   +2.41   26 |  +24.97  113 |  Nebraska
  99  Jalil Bethea              =  +3.25      161  |   +1.57  264 |   +1.68  145 |  +22.69  164 |  Pittsburgh
 100  BJ Davis                  =  +3.25      239  |   +0.91  658 |   +2.34   31 |  +15.42  430 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Anthony Robinson II       =  +3.23      160  |   +1.26  412 |   +1.97   78 |  +27.38   75 |  Florida St.
 102  Cooper Koch               =  +3.22      140  |   +1.87  164 |   +1.34  261 |  +26.74   84 |  Iowa
 103  Alex Condon               =  +3.21      224  |   +1.83  176 |   +1.38  248 |  +15.37  433 |  Florida
 104  Tae Simmons               =  +3.21      183  |   +2.35   65 |   +0.86  580 |  +18.09  316 |  San Diego St.
 105  Jaylen Crocker-Johnson    =  +3.19      183  |   +2.74   33 |   +0.45  998 |  +25.64   98 |  Minnesota
 106  Taylen Kinney             =  +3.16      213  |   +1.54  278 |   +1.62  166 |  +20.67  228 |  Kansas
 107  Davi Remagen              =  +3.16      177  |   +1.95  142 |   +1.21  323 |  +11.95  642 |  UT Martin
 108  Elijah Perryman           =  +3.15      120  |   +1.89  156 |   +1.26  300 |  +25.03  112 |  Cincinnati
 109  David Punch               =  +3.14      220  |   +2.19   87 |   +0.95  508 |  +25.29  105 |  Texas
 110  Patrick Ngongba           =  +3.13      189  |   +1.41  342 |   +1.72  136 |  +19.63  257 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Benjamin Bill             =  +3.12      217  |   +1.98  133 |   +1.14  364 |  +18.47  297 |  St. Bonaventure
 112  Jason Crowe Jr            =  +3.11      251  |   +2.02  126 |   +1.09  400 |  +28.82   57 |  Missouri
 113  Mo Dioubate               =  +3.11      200  |   +1.02  572 |   +2.08   62 |  +24.42  127 |  LSU
 114  RJ Smith                  =  +3.10      113  |   +0.74  812 |   +2.36   29 |  +27.64   72 |  UC Santa Barbara
 115  Dante Allen               =  +3.10      243  |   +1.65  234 |   +1.46  214 |  +22.29  175 |  Miami (FL)
 116  Kyan Evans                =  +3.09      209  |   +1.29  395 |   +1.80  116 |  +22.98  157 |  Minnesota
 117  Hampton Sanders           =  +3.08      128  |   +1.59  255 |   +1.48  204 |  +24.37  129 |  Columbia
 118  Braden Huff               =  +3.07      219  |   +2.25   80 |   +0.82  610 |  +14.22  500 |  Gonzaga
 119  Jeremiah Wilkinson        =  +3.06      156  |   +0.91  654 |   +2.15   47 |  +23.86  139 |  Arkansas
 120  Jamichael Stillwell       =  +3.06      149  |   +1.27  410 |   +1.79  117 |  +23.10  156 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Johann Grünloh            =  +3.05      267  |   +1.13  483 |   +1.92   87 |  +21.40  205 |  Virginia
 122  Jacob Walker              =  +3.05      173  |   +2.73   34 |   +0.31 1178 |  +20.15  243 |  Oklahoma St.
 123  Jeremy Fears Jr.          =  +3.04      205  |   +1.62  246 |   +1.41  233 |  +18.16  311 |  Michigan St.
 124  Jamichael Davis           =  +3.03      140  |   +2.53   54 |   +0.50  944 |  +22.70  163 |  Rutgers
 125  Rylan Griffen             =  +3.02      192  |   +0.85  708 |   +2.17   45 |  +17.32  340 |  Texas A&M
 126  Jesse McCulloch           =  +3.01       88  |   +1.72  210 |   +1.29  283 |  +28.36   59 |  Michigan St.
 127  Preston Edmead            =  +3.01      213  |   +2.46   57 |   +0.55  892 |  +20.83  223 |  NC State
 128  Paul Djobet               =  +3.00      211  |   +2.09  104 |   +0.91  541 |  +22.67  165 |  Texas St.
 129  Brandon Bass Jr.          =  +3.00      101  |   +2.15   94 |   +0.85  590 |  +34.88   12 |  Florida St.
 130  Kellen Pickett            =  +2.98      220  |   +2.11  101 |   +0.87  570 |  +14.91  458 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Samet Yigitoglu           =  +2.98      158  |   +2.11  100 |   +0.87  574 |  +27.33   76 |  Indiana
 132  Aidan Mahaney             =  +2.98      124  |   +2.38   62 |   +0.60  835 |  +25.31  104 |  UC Santa Barbara
 133  Jackson Fields            =  +2.97      181  |   +1.89  157 |   +1.07  414 |  +17.79  326 |  Georgia Tech
 134  Quentin Jones             =  +2.95      222  |   +1.71  212 |   +1.24  307 |  +10.98  702 |  Saint Louis
 135  Robert Fields             =  +2.95      178  |   +1.89  160 |   +1.07  422 |  +24.51  124 |  Texas St.
 136  Mantas Juzenas            =  +2.95      280  |   +2.56   52 |   +0.39 1067 |  +15.37  434 |  Saint Mary's (CA)
 137  Taj DeGourville           =  +2.95      118  |   +0.80  758 |   +2.15   49 |  +30.79   33 |  Nebraska
 138  Berke Buyuktuncel         =  +2.94      194  |   +1.64  236 |   +1.30  279 |  +29.84   47 |  Vanderbilt
 139  Kevair Kennedy            =  +2.93      253  |   +2.10  102 |   +0.82  612 |  +15.18  441 |  Wake Forest
 140  Somto Cyril               =  +2.92      186  |   +0.38 1181 |   +2.54   18 |  +26.45   88 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Lucas Morillo             =  +2.92       80  |   +1.72  209 |   +1.20  328 |  +43.88    1 |  Illinois
 142  Gavin Hightower           =  +2.92      177  |   -0.60 2293 |   +3.52    1 |  +16.52  380 |  Providence
 143  Trevin Jirak              =  +2.92      102  |   +2.58   50 |   +0.34 1142 |  +30.76   34 |  Iowa
 144  Elijah Williams           =  +2.91      163  |   +1.82  181 |   +1.09  403 |  +21.71  194 |  Baylor
 145  Blake Barkley             =  +2.91      129  |   +1.89  162 |   +1.02  455 |  +25.26  108 |  Grand Canyon
 146  Josh Clark                =  +2.91      103  |   +1.53  283 |   +1.37  251 |  +27.12   79 |  Marquette
 147  Josh Hubbard              =  +2.89      265  |   +1.44  323 |   +1.44  219 |  +11.46  674 |  Mississippi St.
 148  Will Hornseth             =  +2.88      184  |   +2.75   32 |   +0.14 1429 |  +29.85   46 |  Utah St.
 149  Koree Cotton              =  +2.88      169  |   +1.10  508 |   +1.78  118 |  +21.13  209 |  DePaul
 150  Brian Carter Jr.          =  +2.88      168  |   +1.12  493 |   +1.76  124 |  +13.39  554 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Daniel Freitag            =  +2.88      212  |   +2.30   74 |   +0.58  859 |  +22.26  177 |  Oregon St.
 152  Karson Templin            =  +2.87      157  |   +1.72  211 |   +1.15  354 |  +29.04   54 |  Utah St.
 153  Trent Pierce              =  +2.87      206  |   +1.77  193 |   +1.11  392 |  +28.84   55 |  Missouri
 154  Jason Rivera-Torres       =  +2.86      147  |   +1.18  459 |   +1.67  147 |  +19.06  275 |  High Point
 155  Jordan Scott              =  +2.86      155  |   +1.34  371 |   +1.51  193 |  +17.97  320 |  Michigan St.
 156  Vangelis Zougris          =  +2.84      221  |   +2.89   25 |   -0.06 1658 |  +16.96  360 |  Saint Mary's (CA)
 157  MJ Collins                =  +2.84      211  |   +1.52  289 |   +1.32  272 |  +16.89  364 |  Cincinnati
 158  Chase Foster              =  +2.83      219  |   +2.07  110 |   +0.76  666 |  +18.59  291 |  Pittsburgh
 159  Austin Rapp               =  +2.83      145  |   +1.49  305 |   +1.33  266 |  +21.67  195 |  Wisconsin
 160  Adrien Stevens            =  +2.83      222  |   +1.50  300 |   +1.32  270 |  +13.26  565 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Nikola Kusturica          =  +2.83      230  |   +1.34  373 |   +1.48  203 |  +22.73  162 |  UCLA
 162  Chauncey Wiggins          =  +2.82      104  |   +2.05  115 |   +0.77  652 |  +19.62  259 |  Gonzaga
 163  Jacobe Coleman            =  +2.82      187  |   +0.86  695 |   +1.96   79 |   +2.69 1301 |  Sam Houston
 164  Tre White                 =  +2.82      229  |   +1.39  349 |   +1.43  228 |  +17.93  322 |  Kansas
 165  Miles Sadler              =  +2.81      197  |   +1.84  175 |   +0.98  488 |  +15.28  437 |  West Virginia
 166  Martin Somerville         =  +2.81      139  |   +1.79  187 |   +1.02  462 |  +19.95  248 |  West Virginia
 167  Andrija Grbovic           =  +2.81      105  |   +1.52  288 |   +1.29  285 |  +26.18   91 |  Oklahoma St.
 168  Trey Parker               =  +2.80      137  |   +0.67  878 |   +2.13   52 |  +17.16  348 |  Seton Hall
 169  Solomon Callaghan         =  +2.80      211  |   +2.64   45 |   +0.16 1395 |  +27.82   67 |  Utah St.
 170  Markus Burton             =  +2.80      204  |   +2.19   85 |   +0.60  832 |  +23.39  148 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Santiago Trouet           =  +2.80      148  |   +1.10  501 |   +1.69  143 |  +25.40  101 |  Ole Miss
 172  Dior Johnson              =  +2.80      279  |   +1.82  182 |   +0.98  486 |   +7.71  916 |  UCF
 173  Braeden Smith             =  +2.79      235  |   +2.64   44 |   +0.14 1420 |  +17.79  327 |  Notre Dame
 174  Christian Bliss           =  +2.78      156  |   +1.21  440 |   +1.57  177 |  +18.26  308 |  Stanford
 175  Jasper Johnson            =  +2.78      158  |   +0.95  623 |   +1.83  107 |  +15.83  410 |  Oregon
 176  Na'jai Hines              =  +2.78      128  |   +2.04  121 |   +0.74  690 |  +20.27  239 |  UConn
 177  Bryce Lindsay             =  +2.78      193  |   +1.26  415 |   +1.52  189 |  +22.20  179 |  Indiana
 178  Armelo Boone              =  +2.77      180  |   +0.95  624 |   +1.82  111 |   +6.93  967 |  Western Ky.
 179  Royce Parham              =  +2.77      226  |   +0.76  798 |   +2.01   72 |  +13.29  564 |  Marquette
 180  Sadiq White Jr.           =  +2.76      178  |   +1.20  445 |   +1.56  180 |  +15.49  428 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Malik Presley             =  +2.76       77  |   +1.67  224 |   +1.09  404 |  +33.22   23 |  George Mason
 182  Lachlan Crate             =  +2.74      137  |   +1.22  431 |   +1.52  188 |  +26.57   86 |  Murray St.
 183  Ade Popoola               =  +2.74      187  |   +1.68  220 |   +1.06  428 |  +18.20  310 |  DePaul
 184  Caden Hinker              =  +2.73      105  |   +2.22   82 |   +0.51  940 |  +23.62  144 |  Lamar University
 185  Victor Payne              =  +2.73       79  |   +1.93  149 |   +0.80  624 |  +18.94  278 |  Central Conn. St.
 186  Isaiah Denis              =  +2.73      105  |   +1.25  420 |   +1.48  206 |  +23.58  146 |  North Carolina
 187  Sonny Wilson              =  +2.73      251  |   +1.95  141 |   +0.77  650 |  +13.36  559 |  South Fla.
 188  Anthony Felesi            =  +2.72      185  |   +0.76  794 |   +1.95   80 |  +18.38  302 |  Oklahoma St.
 189  Churchill Abass           =  +2.71      106  |   +2.03  123 |   +0.68  746 |  +16.19  395 |  UCF
 190  Delrecco Gillespie        =  +2.71      171  |   +1.65  229 |   +1.06  430 |  +20.19  242 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Jayden Ross               =  +2.69      180  |   +1.35  367 |   +1.34  262 |  +15.07  450 |  UConn
 192  François Wibaut           =  +2.68      147  |   +1.11  499 |   +1.57  179 |  +18.61  290 |  Penn St.
 193  Jayden Reid               =  +2.68      238  |   +1.99  131 |   +0.69  740 |   +9.04  832 |  Memphis
 194  Seth Trimble              =  +2.68      169  |   +2.22   83 |   +0.45 1001 |  +13.44  552 |  Louisville
 195  Javan Buchanan            =  +2.67      133  |   +1.10  509 |   +1.57  176 |  +19.67  256 |  West Virginia
 196  Ryan Prather Jr.          =  +2.67      216  |   +0.84  713 |   +1.83  108 |  +13.69  534 |  Iowa St.
 197  JJ Mandaquit              =  +2.67      250  |   +1.36  363 |   +1.31  274 |  +15.03  453 |  Arizona
 198  Moustapha Thiam           =  +2.67      168  |   +1.67  221 |   +0.99  481 |  +10.54  734 |  Michigan
 199  ZZ Clark                  =  +2.67      133  |   +1.61  249 |   +1.06  432 |  +14.97  455 |  William & Mary
 200  Dorian Finister           =  +2.66      162  |   +0.82  747 |   +1.84  104 |  +14.09  509 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Armoni Zeigler            =  +2.66      246  |   +1.11  497 |   +1.55  181 |  +16.46  382 |  Boston College
 202  Rowan Brumbaugh           =  +2.65      143  |   +1.06  533 |   +1.59  171 |  +19.53  261 |  SMU
 203  Mason Bendinger           =  +2.63      104  |   +2.04  119 |   +0.59  847 |  +19.91  250 |  Western Mich.
 204  DJ Thomas                 =  +2.63      202  |   +0.71  843 |   +1.92   88 |  +18.48  296 |  TCU
 205  Luke Almodovar            =  +2.63      182  |   +2.09  103 |   +0.53  914 |  +11.45  676 |  Memphis
 206  Adrian Myers              =  +2.63      155  |   +0.79  762 |   +1.83  105 |  +14.76  470 |  James Madison
 207  Eric Dibami               =  +2.63       93  |   +1.52  291 |   +1.11  391 |  +27.85   66 |  UC Santa Barbara
 208  Kenny Noland              =  +2.62       88  |   +1.13  479 |   +1.49  202 |  +22.07  182 |  Michigan
 209  Garrett Sundra            =  +2.62      157  |   +1.44  328 |   +1.19  338 |  +15.15  444 |  James Madison
 210  Rubén Prey                =  +2.61      210  |   +1.63  243 |   +0.98  484 |  +20.29  236 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Ian Platteeuw             =  +2.60      167  |   +0.52 1033 |   +2.08   63 |  +20.41  233 |  Davidson
 212  Jakai Newton              =  +2.60      181  |   +0.89  675 |   +1.71  137 |  +12.62  598 |  UMass Lowell
 213  John Blackwell            =  +2.60      202  |   +0.87  689 |   +1.73  132 |  +16.63  375 |  Duke
 214  Tyler Tejada              =  +2.59      187  |   +1.32  378 |   +1.27  292 |  +17.26  345 |  Cincinnati
 215  Mark Mitchell             =  +2.59      168  |   +2.06  112 |   +0.53  918 |  +31.94   26 |  Missouri
 216  Zymicah Wilkins           =  +2.58       90  |   +1.94  146 |   +0.65  788 |  +31.38   30 |  NC State
 217  Jackson McAndrew          =  +2.58      140  |   +2.31   73 |   +0.27 1242 |  +20.97  218 |  Creighton
 218  Kashie Natt               =  +2.57      175  |   +1.79  188 |   +0.78  639 |  +17.77  328 |  Oklahoma St.
 219  Austin Herro              =  +2.56      135  |   +1.73  208 |   +0.84  600 |  +11.41  677 |  St. Thomas (MN)
 220  Zak Smrekar               =  +2.56      236  |   +1.45  322 |   +1.11  385 |  +16.92  361 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Isiah Harwell             =  +2.56      194  |   +1.81  184 |   +0.75  672 |  +14.33  496 |  Gonzaga
 222  Fredrick King             =  +2.56       93  |   +2.28   77 |   +0.28 1225 |  +22.30  174 |  Creighton
 223  Jackson Keith             =  +2.54      149  |   +1.28  402 |   +1.26  297 |  +21.54  200 |  Davidson
 224  Jackson Shelstad          =  +2.54      224  |   +1.14  474 |   +1.40  240 |  +13.07  572 |  Louisville
 225  Mason Williams            =  +2.54      160  |   +1.43  333 |   +1.11  386 |  +16.83  368 |  Seattle U
 226  Christian Hammond         =  +2.52      181  |   +1.89  161 |   +0.63  800 |  +20.36  234 |  NC State
 227  Chance Gladden            =  +2.51      217  |   +3.48    9 |   -0.97 2675 |  +13.33  560 |  San Diego St.
 228  Terry Copeland Jr.        =  +2.51      107  |   +0.60  960 |   +1.91   91 |  +22.46  170 |  Seton Hall
 229  Styles Phipps             =  +2.51      198  |   +1.00  588 |   +1.51  196 |  +14.89  461 |  Nevada
 230  Dimp Pernell              =  +2.50      184  |   +1.25  416 |   +1.25  303 |  +23.28  150 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Marcus Millender          =  +2.50      211  |   +2.41   60 |   +0.09 1484 |  +13.99  515 |  Georgia
 232  Josiah Lake II            =  +2.50      236  |   +1.47  315 |   +1.03  451 |  +20.24  240 |  Oregon St.
 233  Jared Turner              =  +2.50      169  |   +2.01  128 |   +0.49  961 |  +11.94  644 |  Old Dominion
 234  Ethan Roberts             =  +2.49      207  |   +1.56  266 |   +0.93  520 |  +18.03  317 |  Notre Dame
 235  Latrell Allmond           =  +2.49      101  |   +1.27  405 |   +1.21  320 |  +27.66   70 |  Oklahoma St.
 236  Isaia Howard              =  +2.48      110  |   +1.29  393 |   +1.19  336 |  +24.40  128 |  Iowa
 237  Trent Perry               =  +2.47      204  |   +0.01 1594 |   +2.46   23 |  +24.72  121 |  UCLA
 238  Amari Evans               =  +2.47      163  |   +1.87  166 |   +0.60  837 |  +27.41   74 |  Texas
 239  Arness Lawson             =  +2.46      147  |   +1.87  167 |   +0.60  840 |  +13.45  550 |  Duquesne
 240  Dez White                 =  +2.46      115  |   +1.52  292 |   +0.95  511 |  +13.31  562 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Mihailo Petrovic          =  +2.46      125  |   +0.65  899 |   +1.81  113 |  +13.80  524 |  Seton Hall
 242  Isaac Garrett             =  +2.46      169  |   +1.39  353 |   +1.07  415 |  +17.50  335 |  High Point
 243  Roman Siulepa             =  +2.46      128  |   +0.53 1029 |   +1.93   85 |  +25.28  107 |  Ole Miss
 244  Braedan Lue               =  +2.45      136  |   +0.72  828 |   +1.73  133 |  +19.96  247 |  Tennessee
 245  Bobby Durkin              =  +2.45      186  |   +1.64  237 |   +0.81  621 |  +22.09  181 |  Minnesota
 246  Daniel Culberson          =  +2.44       61  |   +1.30  387 |   +1.14  370 |  +23.69  141 |  CSUN
 247  Elias Rapieque            =  +2.43      114  |   -0.16 1788 |   +2.59   17 |  +13.91  521 |  Loyola Chicago
 248  Garwey Dual               =  +2.41      137  |   +1.81  183 |   +0.60  843 |  +13.84  522 |  Syracuse
 249  Kalek House               =  +2.41      170  |   +0.49 1066 |   +1.92   90 |  +13.84  523 |  Xavier
 250  Bryson Tiller             =  +2.41      219  |   +1.19  453 |   +1.22  317 |  +27.19   77 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Jordan Pope               =  +2.41      219  |   +1.90  155 |   +0.51  941 |  +16.69  373 |  Texas A&M
 252  Derek Dixon               =  +2.41      274  |   +1.65  231 |   +0.76  670 |  +13.99  516 |  Arizona
 253  Jordan Frison             =  +2.39      180  |   +1.79  191 |   +0.61  829 |  +13.95  518 |  Wichita St.
 254  Marcus Scurry             =  +2.39      113  |   +1.35  370 |   +1.05  440 |  +16.09  397 |  SFA
 255  Lincoln Williams          =  +2.39      116  |   +2.08  109 |   +0.31 1177 |  +30.70   35 |  Illinois
 256  Kaden Gumbs               =  +2.38      174  |   +1.55  271 |   +0.84  601 |  +22.88  160 |  Texas St.
 257  Rihards Vavers            =  +2.38      211  |   +2.75   31 |   -0.37 2079 |   +9.25  810 |  Memphis
 258  Isaac Williams            =  +2.38      196  |   +1.09  516 |   +1.28  286 |  +17.00  355 |  Baylor
 259  Benjamin Ahmed            =  +2.38       82  |   +1.62  245 |   +0.75  678 |  +31.10   32 |  Oklahoma St.
 260  Christian Collins         =  +2.37       65  |   +1.54  275 |   +0.84  602 |  +37.74    5 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Amadou Seini              =  +2.37      105  |   +0.64  906 |   +1.73  130 |  +22.05  184 |  West Virginia
 262  Damarius Owens            =  +2.37      117  |   +1.11  500 |   +1.27  295 |  +20.54  232 |  Marquette
 263  Uzziah Buntyn             =  +2.37       91  |   +1.59  256 |   +0.78  636 |  +13.24  567 |  NIU
 264  Owen Foxwell              =  +2.37      204  |   +1.16  468 |   +1.21  321 |  +15.69  420 |  Wisconsin
 265  Silas Demary Jr.          =  +2.35      182  |   +1.28  398 |   +1.07  417 |  +12.68  591 |  UConn
 266  Keyshawn Hall             =  +2.35      251  |   +1.74  202 |   +0.61  830 |  +18.66  289 |  St. John's (NY)
 267  Jacolb Fredson-Cole       =  +2.34      203  |   +1.53  287 |   +0.82  615 |   +9.16  823 |  Georgia St.
 268  Omari Witherspoon         =  +2.34      171  |   +0.22 1359 |   +2.12   56 |  +20.82  224 |  George Washington
 269  Caden Wilkins             =  +2.34      148  |   +1.66  226 |   +0.68  752 |  +11.22  687 |  St. Thomas (MN)
 270  Tamin Lipsey              =  +2.33      214  |   -0.54 2209 |   +2.87    9 |  +12.97  577 |  Iowa St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Kory Mincy                =  +2.33      200  |   +1.09  519 |   +1.25  305 |  +17.23  346 |  South Carolina
 272  Kennard Davis Jr.         =  +2.32      212  |   +1.27  404 |   +1.05  438 |  +26.25   90 |  Missouri
 273  Maxim Klitschko           =  +2.32       99  |   +0.77  787 |   +1.55  182 |  +18.54  293 |  East Carolina
 274  Eduardo Klafke            =  +2.32      236  |   +2.71   36 |   -0.39 2089 |  +16.41  383 |  Butler
 275  Gerard O'Keefe            =  +2.30      167  |   +0.92  651 |   +1.38  245 |  +17.00  356 |  Columbia
 276  Juan Fernández            =  +2.30      167  |   +1.40  346 |   +0.90  549 |  +18.43  300 |  South Carolina
 277  JJ Andrews                =  +2.30      141  |   +1.43  329 |   +0.86  579 |  +18.52  294 |  Arkansas
 278  Kur Teng                  =  +2.29      105  |   +1.68  218 |   +0.61  825 |  +24.92  115 |  Michigan St.
 279  Trent Lincoln             =  +2.29      114  |   +1.02  573 |   +1.27  296 |  +24.86  118 |  TCU
 280  Juslin Bodo Bodo          =  +2.29      122  |   +1.73  204 |   +0.56  882 |  +22.95  158 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Isaac Carr                =  +2.28      206  |   +0.99  594 |   +1.29  281 |  +14.22  501 |  Wake Forest
 282  Reed Bailey               =  +2.27      100  |   +0.64  907 |   +1.63  163 |  +26.01   96 |  St. John's (NY)
 283  Mike Nwoko                =  +2.27      189  |   +0.89  674 |   +1.38  250 |  +14.81  465 |  Xavier
 284  Kash Polk                 =  +2.27      131  |   +1.50  301 |   +0.77  658 |   +8.16  884 |  Jacksonville St.
 285  Ty Owens                  =  +2.26      150  |   +2.00  129 |   +0.26 1256 |  +12.43  607 |  Tennessee Tech
 286  Arafan Diane              =  +2.26       97  |   +1.00  589 |   +1.26  299 |  +30.31   40 |  Houston
 287  Ben Roseborough           =  +2.25      213  |   +1.99  132 |   +0.27 1250 |  +10.67  722 |  Towson
 288  Josiah Moseley            =  +2.24      130  |   -0.47 2135 |   +2.71   13 |  +24.89  117 |  Texas Tech
 289  Seydou Traore             =  +2.24      129  |   +1.10  504 |   +1.14  367 |  +16.98  359 |  West Virginia
 290  Jace Whiting              =  +2.24      155  |   +1.46  317 |   +0.78  642 |  +18.12  314 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Keitenn Bristow           =  +2.24      146  |   +1.02  581 |   +1.22  316 |  +17.03  354 |  Alabama
 292  Darin Smith, Jr.          =  +2.23      134  |   +2.45   58 |   -0.22 1875 |  +19.69  255 |  Rutgers
 293  Rodney Brown Jr.          =  +2.23      114  |   +0.98  601 |   +1.25  302 |  +15.81  412 |  Seton Hall
 294  Nikos Chitikoudis         =  +2.23      131  |   -0.03 1646 |   +2.26   36 |  +17.50  334 |  Xavier
 295  Dame Sarr                 =  +2.23      180  |   +0.87  690 |   +1.36  255 |  +17.32  341 |  Duke
 296  Hudson Greer              =  +2.23      157  |   +0.59  967 |   +1.63  158 |  +15.70  419 |  Creighton
 297  Nordin Kapic              =  +2.22      196  |   +1.07  522 |   +1.15  358 |   +3.74 1217 |  Campbell
 298  Myles Colvin              =  +2.22      157  |   +1.31  381 |   +0.92  533 |  +17.47  337 |  Cincinnati
 299  Narcisse Ngoy             =  +2.22      105  |   +0.18 1415 |   +2.05   68 |  +19.82  252 |  Auburn
 300  Joshua Dent               =  +2.22      278  |   +2.27   78 |   -0.05 1651 |  +13.39  556 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Oziyah Sellers            =  +2.21      236  |   +0.85  704 |   +1.36  258 |  +14.53  483 |  SMU
 302  Kobe McDowell-White       =  +2.21      201  |   +1.58  259 |   +0.62  808 |   +6.30 1014 |  Chattanooga
 303  Tyler Boston              =  +2.21      205  |   +0.23 1351 |   +1.98   77 |  +14.21  502 |  Seattle U
 304  Sananda Fru               =  +2.20      191  |   -0.47 2145 |   +2.67   14 |  +14.48  488 |  Marquette
 305  Nathan De Sousa           =  +2.20      108  |   +2.30   75 |   -0.10 1712 |  +18.27  307 |  Gonzaga
 306  Roko Prkačin              =  +2.20      207  |   +1.51  296 |   +0.69  742 |  +13.69  533 |  Penn St.
 307  Ilias Kamardine           =  +2.20      199  |   -0.45 2121 |   +2.65   15 |  +19.45  262 |  Ole Miss
 308  Obinna Ekezie Jr.         =  +2.19       99  |   +1.53  282 |   +0.66  782 |  +21.04  215 |  Louisville
 309  Isaiah West               =  +2.19      129  |   +0.46 1091 |   +1.73  134 |  +12.07  634 |  Belmont
 310  Azavier Robinson          =  +2.19      154  |   +2.61   46 |   -0.42 2132 |  +24.50  125 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Connor Igoe               =  +2.19      173  |   +0.05 1549 |   +2.13   51 |  +16.24  392 |  Columbia
 312  Baba Oladotun             =  +2.18      127  |   +0.78  770 |   +1.40  242 |  +15.05  451 |  Maryland
 313  Thomas Dowd               =  +2.18      180  |   +0.55 1012 |   +1.63  160 |  +13.32  561 |  Auburn
 314  Tyler Betsey              =  +2.18      226  |   +2.06  111 |   +0.12 1461 |  +14.65  474 |  BYU
 315  Leroy Blyden Jr.          =  +2.18      229  |   +0.90  667 |   +1.28  288 |  +15.79  414 |  Kansas
 316  Brock Harding             =  +2.18      281  |   +1.61  250 |   +0.57  871 |  +12.82  585 |  TCU
 317  K.J. Windham              =  +2.18      169  |   +1.98  134 |   +0.20 1337 |  +12.84  583 |  James Madison
 318  Domen Petrovic            =  +2.17       73  |   +0.32 1237 |   +1.85  102 |  +25.63   99 |  Florida
 319  Nolan Adekunle            =  +2.16      199  |   +1.46  318 |   +0.70  726 |  +22.39  172 |  Virginia
 320  Lateef Patrick Jr         =  +2.16      195  |   +1.99  130 |   +0.17 1388 |  +12.14  629 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Jason Schofield           =  +2.15      157  |   +1.71  213 |   +0.45 1002 |  +12.24  623 |  Loyola Chicago
 322  Jordy Barnes              =  +2.15      165  |   +1.39  351 |   +0.76  662 |   +9.31  804 |  Utah Valley
 323  George Kimble III         =  +2.15      127  |   +1.05  554 |   +1.10  395 |  +16.51  381 |  Auburn
 324  Connor May                =  +2.14       96  |   +0.82  745 |   +1.33  268 |  +11.64  658 |  Yale
 325  Colin Porter              =  +2.14       97  |   +1.51  295 |   +0.63  801 |  +18.88  284 |  Marquette
 326  Maper Maker               =  +2.14       69  |   +2.18   88 |   -0.04 1625 |  +30.58   38 |  Arkansas
 327  Qayden Samuels            =  +2.14      157  |   +2.06  114 |   +0.08 1493 |  +16.25  391 |  Alabama
 328  Warren Keel               =  +2.13      142  |   +0.84  715 |   +1.29  282 |   +2.51 1317 |  Radford
 329  Flory Bidunga             =  +2.13      192  |   +1.96  139 |   +0.18 1374 |  +12.15  628 |  Louisville
 330  Matthew Willenborg        =  +2.13      114  |   +1.53  285 |   +0.60  836 |   +7.88  903 |  Cal St. Fullerton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Jordan Burks              =  +2.13      159  |   +1.70  215 |   +0.43 1025 |  +17.21  347 |  Oklahoma St.
 332  Tru Washington            =  +2.13      239  |   +0.20 1385 |   +1.93   86 |  +11.70  657 |  Xavier
 333  Jarin Stevenson           =  +2.13      168  |   +0.47 1083 |   +1.65  154 |  +14.08  511 |  North Carolina
 334  Jack Stanton              =  +2.12      139  |   +1.03  571 |   +1.10  397 |   +9.71  786 |  Princeton
 335  Jayden Harris             =  +2.12      168  |   +1.23  428 |   +0.89  555 |   +9.98  768 |  UMass Lowell
 336  Ben Kopetzki              =  +2.12      211  |   +0.78  777 |   +1.34  265 |   +6.01 1044 |  App State
 337  Mark Morano               =  +2.11      121  |   +0.41 1142 |   +1.70  141 |  +22.86  161 |  Syracuse
 338  Jaxon Prunty              =  +2.11      108  |   +1.41  341 |   +0.70  729 |   +8.66  861 |  Western Caro.
 339  Brogan Madson             =  +2.11      126  |   +2.05  116 |   +0.06 1521 |  +12.36  615 |  St. Thomas (MN)
 340  Emmanuel Manyuon          =  +2.11      199  |   +0.07 1531 |   +2.04   69 |   +9.23  814 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  William Berg              =  +2.10      202  |   +1.22  432 |   +0.88  567 |  +12.24  624 |  Wichita St.
 342  Mike McNair, Jr.          =  +2.10      184  |   +1.86  168 |   +0.23 1296 |  +10.54  735 |  Maryland
 343  Shon Abaev                =  +2.09      190  |   +1.27  407 |   +0.82  614 |  +22.01  185 |  Florida St.
 344  Jayden Leverett           =  +2.09       68  |   +1.05  557 |   +1.05  439 |  +35.23   11 |  Vanderbilt
 345  Marcus Spears Jr.         =  +2.09      174  |   +0.82  738 |   +1.27  294 |  +23.99  135 |  Texas
 346  Jahmere Tripp             =  +2.09      181  |   +1.85  171 |   +0.24 1285 |  +19.30  270 |  Rhode Island
 347  Christian Gurdak          =  +2.09      172  |   +1.93  147 |   +0.16 1404 |  +15.93  405 |  Rutgers
 348  Jonah Hinton              =  +2.08      200  |   +1.36  362 |   +0.72  710 |  +18.93  280 |  Rhode Island
 349  Nasir Meyer               =  +2.08      173  |   +1.04  559 |   +1.04  446 |  +13.65  536 |  Wyoming
 350  Paul McNeil, Jr.          =  +2.08      219  |   +0.95  626 |   +1.13  375 |  +17.27  344 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Acaden Lewis              =  +2.08      298  |   +0.60  964 |   +1.48  209 |  +20.09  245 |  Miami (FL)
 352  Nojus Indrusaitis         =  +2.07      181  |   +1.43  331 |   +0.64  791 |  +13.65  538 |  California
 353  Yanis Bamba               =  +2.07      118  |   +0.13 1465 |   +1.94   82 |   +5.23 1097 |  Maine
 354  Chase Thompson            =  +2.07      211  |   +1.37  360 |   +0.70  723 |  +10.27  753 |  Clemson
 355  Tristan Reed              =  +2.07      134  |   +1.53  284 |   +0.54  910 |  +13.78  526 |  Mississippi St.
 356  Andrew Phillips           =  +2.07      120  |   +1.63  241 |   +0.44 1018 |  +23.86  140 |  George Washington
 357  Robert Miller III         =  +2.06      143  |   +1.28  397 |   +0.77  649 |  +23.17  154 |  Miami (FL)
 358  Dillan Shaw               =  +2.05      240  |   +1.60  251 |   +0.45 1000 |  +14.11  508 |  Arizona St.
 359  Emmanuel Kanga            =  +2.05      153  |   +0.54 1017 |   +1.51  194 |  +19.91  249 |  George Mason
 360  Sharron Young             =  +2.05      197  |   +0.86  700 |   +1.19  331 |   +3.00 1271 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Lefteris Liotopoulos      =  +2.05      129  |   +1.04  561 |   +1.01  469 |  +22.35  173 |  St. John's (NY)
 362  Jalen Stokes              =  +2.05      201  |   +1.05  553 |   +1.00  472 |   +9.22  815 |  UC Davis
 363  Amani Hansberry           =  +2.05      208  |   +2.65   43 |   -0.60 2345 |  +16.67  374 |  Virginia Tech
 364  Niccolo Moretti           =  +2.04      137  |   +1.37  361 |   +0.68  755 |  +15.82  411 |  Lamar University
 365  Drew Fielder              =  +2.03      164  |   +2.11   98 |   -0.08 1691 |  +15.47  429 |  Alabama
 366  Austin Swartz             =  +2.03      237  |   +0.89  671 |   +1.14  365 |  +11.48  673 |  Creighton
 367  Braden Hausen             =  +2.03      186  |   +0.41 1143 |   +1.63  164 |  +14.20  503 |  High Point
 368  Reid Cason                =  +2.03      108  |   +0.66  885 |   +1.37  252 |  +21.49  202 |  UTEP
 369  Mason Ritter              =  +2.02      148  |   +0.69  859 |   +1.33  267 |  +17.83  324 |  Columbia
 370  Amarion Dickerson         =  +2.02      125  |   +1.60  252 |   +0.42 1037 |  +19.84  251 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Hayden Tibbits            =  +2.02      268  |   +1.62  248 |   +0.40 1060 |   +6.36 1008 |  St. Thomas (MN)
 372  Mekhi Wallace             =  +2.02       74  |   +1.07  528 |   +0.94  513 |   +5.28 1091 |  A&M-Corpus Christi
 373  Pavle Nikolic             =  +2.01       85  |   +0.25 1321 |   +1.76  126 |  +24.02  134 |  Murray St.
 374  Gavin Ward                =  +2.01      151  |   +0.61  944 |   +1.40  236 |  +11.48  672 |  William & Mary
 375  Jacob Lanier              =  +2.01      100  |   +1.10  513 |   +0.91  535 |  +27.65   71 |  Nebraska
 376  Mading Kuany              =  +2.00       82  |   +0.84  723 |   +1.17  350 |  +20.87  219 |  Georgia
 377  Patton Pinkins            =  +2.00      175  |   +0.55 1014 |   +1.45  217 |  +21.94  186 |  Ole Miss
 378  Peyton Law                =  +2.00      183  |   +0.88  683 |   +1.12  379 |   +6.96  962 |  South Alabama
 379  Abass Bodija              =  +2.00      172  |   +0.60  955 |   +1.39  243 |  +11.13  693 |  Fordham
 380  Jalen Haynes              =  +2.00      201  |   +1.26  414 |   +0.74  693 |   +6.70  981 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Peyton McCollum           =  +1.99       88  |   +1.21  439 |   +0.78  641 |  +27.80   69 |  Iowa
 382  Antwane Daniels           =  +1.99       99  |   -0.16 1789 |   +2.15   48 |  +14.27  498 |  Kennesaw St.
 383  Divine Ugochukwu          =  +1.99      170  |   +0.33 1225 |   +1.66  151 |  +23.98  136 |  LSU
 384  Ousmane Ndiaye            =  +1.98      124  |   +1.67  222 |   +0.31 1180 |  +12.91  580 |  Kentucky
 385  Blake Harper              =  +1.98      221  |   +1.24  422 |   +0.75  683 |   +7.87  904 |  VCU
 386  Darius Bivins             =  +1.98      212  |   +1.67  223 |   +0.31 1188 |  +14.40  492 |  Saint Mary's (CA)
 387  Xzayvier Brown            =  +1.98      182  |   +1.24  423 |   +0.74  689 |  +12.37  613 |  Oklahoma
 388  Dillon Battie             =  +1.97      179  |   +1.54  281 |   +0.44 1020 |  +10.61  729 |  Wichita St.
 389  Kameron Taylor            =  +1.97      199  |   +1.60  253 |   +0.37 1090 |  +21.10  211 |  Florida St.
 390  Promis N'Landu            =  +1.97      126  |   +0.36 1191 |   +1.61  170 |  +24.48  126 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Zach Philipkoski          =  +1.97      215  |   +1.56  269 |   +0.41 1043 |  +15.76  417 |  St. Bonaventure
 392  Nick Dorn                 =  +1.97      175  |   +0.78  774 |   +1.18  339 |  +22.15  180 |  Miami (FL)
 393  Isak Homelius             =  +1.96      116  |   +1.85  172 |   +0.11 1468 |   +1.21 1419 |  Eastern Wash.
 394  Riley Allenspach          =  +1.94       94  |   +1.73  205 |   +0.22 1312 |  +22.42  171 |  Cincinnati
 395  Eemeli Yalaho             =  +1.94      116  |   +1.90  153 |   +0.04 1550 |  +21.63  197 |  NC State
 396  Kolby King                =  +1.94      124  |   +1.06  532 |   +0.87  571 |  +15.49  427 |  Auburn
 397  Jevon Porter              =  +1.92      195  |   +2.02  125 |   -0.10 1714 |  +12.04  635 |  LMU (CA)
 398  Brigham Rogers            =  +1.92      193  |   -0.18 1818 |   +2.10   60 |  +20.82  225 |  Murray St.
 399  Joe Sterling              =  +1.92      114  |   +1.43  332 |   +0.49  958 |  +27.16   78 |  Texas
 400  Xaivian Lee               =  +1.92      167  |   -0.39 2048 |   +2.31   34 |  +14.18  504 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Will Heimbrodt            =  +1.92      205  |   +0.53 1028 |   +1.39  244 |  +13.24  566 |  Seattle U
 402  Josh Scovens              =  +1.92      222  |   +0.92  646 |   +1.00  473 |  +15.14  445 |  Davidson
 403  Enel St. Bernard          =  +1.91      174  |   +0.96  617 |   +0.95  506 |   +0.51 1485 |  Sam Houston
 404  Brandon Benjamin          =  +1.91      145  |   +0.34 1207 |   +1.57  178 |  +20.34  235 |  Boston College
 405  KJ Lewis                  =  +1.91      175  |   +1.37  357 |   +0.54  909 |  +21.50  201 |  Southern California
 406  Kamrin Oriol              =  +1.91      113  |   +1.47  314 |   +0.44 1012 |  +14.40  491 |  Akron
 407  Jax Kerr                  =  +1.91      102  |   +1.54  276 |   +0.37 1086 |  +15.92  406 |  Saint Louis
 408  Joey Chammaa              =  +1.91      237  |   +1.12  486 |   +0.79  635 |   +9.16  822 |  San Jose St.
 409  Tim Ibukunoluwa           =  +1.90      250  |   +1.42  340 |   +0.49  966 |   +6.24 1022 |  Siena
 410  Latrell Davis             =  +1.90      237  |   +2.03  124 |   -0.13 1751 |  +11.01  700 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Zayden High               =  +1.90      172  |   +0.90  664 |   +1.00  479 |  +16.19  394 |  South Fla.
 412  Sam Brown                 =  +1.89      199  |   +0.47 1082 |   +1.42  232 |  +16.06  399 |  Davidson
 413  Denzel Aberdeen           =  +1.89      213  |   +1.96  140 |   -0.06 1666 |  +12.18  627 |  Florida
 414  Billy Richmond III        =  +1.89      213  |   +1.06  539 |   +0.83  607 |  +12.84  582 |  Arkansas
 415  Brett Decker Jr.          =  +1.89      194  |   +1.50  303 |   +0.39 1063 |  +17.29  343 |  Baylor
 416  PJ Haggerty               =  +1.89      253  |   +0.31 1250 |   +1.58  173 |  +13.54  545 |  Texas A&M
 417  Braeden Shrewsberry       =  +1.89      251  |   +2.33   68 |   -0.45 2172 |  +14.52  485 |  Notre Dame
 418  Kellen Thames             =  +1.88      156  |   +0.84  719 |   +1.04  443 |  +10.95  704 |  Saint Louis
 419  Aziz Olajuwon             =  +1.88      190  |   +1.13  484 |   +0.75  675 |  +10.37  747 |  Stanford
 420  Noah Barnett              =  +1.88      169  |   +1.88  163 |   +0.01 1589 |   +7.43  933 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Martin Kheil              =  +1.88       97  |   +0.25 1330 |   +1.63  159 |  +14.27  499 |  Iona
 422  Miro Little               =  +1.88      112  |   +0.82  734 |   +1.05  436 |  +21.13  208 |  UC Santa Barbara
 423  Cord Stansberry           =  +1.87       66  |   +1.29  392 |   +0.58  863 |  +34.20   16 |  Missouri
 424  Mackenzie Mgbako          =  +1.86      224  |   +0.62  930 |   +1.24  308 |  +15.50  425 |  Texas A&M
 425  Tylik Weeks               =  +1.86      219  |   +1.26  413 |   +0.60  841 |   +7.60  922 |  Memphis
 426  Dylan Grant               =  +1.85      109  |   -0.27 1928 |   +2.13   54 |  +14.17  505 |  Charlotte
 427  Pharaoh Compton           =  +1.85       98  |   +1.79  189 |   +0.06 1526 |  +15.84  409 |  Oregon
 428  Tom Koppens               =  +1.85      159  |   +1.35  365 |   +0.49  957 |   +8.71  856 |  CSU Bakersfield
 429  Efrem Johnson             =  +1.84      115  |   +2.09  106 |   -0.24 1910 |  +19.78  253 |  Virginia Tech
 430  Augustinas Kiudulas       =  +1.84      126  |   -0.32 1977 |   +2.17   44 |  +13.63  539 |  Western Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Trey Green                =  +1.84      220  |   +1.75  199 |   +0.09 1488 |   +7.79  911 |  Saint Louis
 432  Chadlyn Traylor           =  +1.84      169  |   +1.25  418 |   +0.59  852 |  +15.74  418 |  Wright St.
 433  Seven Spurlock            =  +1.84       80  |   +1.48  312 |   +0.36 1106 |  +18.11  315 |  Oregon
 434  Jake Fiegen               =  +1.84      253  |   -0.11 1734 |   +1.94   83 |  +10.89  708 |  Villanova
 435  Preston Squire            =  +1.83      169  |   +0.94  633 |   +0.89  556 |   +8.74  850 |  Bowling Green
 436  Jan Vide                  =  +1.82       81  |   +0.72  837 |   +1.11  389 |  +26.09   95 |  Virginia
 437  Justin Ray                =  +1.82      197  |   +2.11   99 |   -0.29 1980 |  +13.49  547 |  Wake Forest
 438  Ilija Milijasevic         =  +1.82      182  |   +0.82  740 |   +1.00  475 |  +12.77  587 |  Wright St.
 439  Jordan Butler             =  +1.82       82  |   +0.70  854 |   +1.12  380 |  +18.69  288 |  Furman
 440  Donovan Atwell            =  +1.82      204  |   +0.14 1453 |   +1.67  148 |  +15.52  424 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Brooks Bahr               =  +1.82      123  |   +1.05  548 |   +0.76  665 |  +17.88  323 |  BYU
 442  Jakub Nečas               =  +1.81      175  |   +1.43  334 |   +0.39 1072 |  +18.45  299 |  South Carolina
 443  Joaquim Boumtje Boumtje   =  +1.81      176  |   +0.28 1271 |   +1.53  186 |  +14.29  497 |  Duke
 444  Isaiah Elohim             =  +1.81      157  |   +1.62  244 |   +0.19 1348 |  +18.30  305 |  Virginia Tech
 445  Braeden Carrington        =  +1.81      190  |   +0.90  666 |   +0.92  532 |  +14.67  472 |  Wisconsin
 446  KJ Younger                =  +1.81      115  |   +0.68  870 |   +1.13  372 |  +22.54  169 |  Texas St.
 447  Corey Hadnot II           =  +1.80      107  |   +0.32 1240 |   +1.48  205 |  +24.34  130 |  Houston
 448  Zvonimir Ivisic           =  +1.80      111  |   +0.29 1265 |   +1.51  195 |  +26.62   85 |  Illinois
 449  Jonathan Barton           =  +1.80      138  |   -0.64 2324 |   +2.44   24 |  +12.02  637 |  Towson
 450  Jason Jakstys             =  +1.80       75  |   +1.52  293 |   +0.28 1228 |  +35.59   10 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Dylan Darling             =  +1.79      184  |   -0.14 1762 |   +1.93   84 |  +17.00  357 |  Grand Canyon
 452  Kristian Payne            =  +1.79       68  |   +0.82  732 |   +0.97  497 |  +16.40  384 |  CSU Bakersfield
 453  Tate Sage                 =  +1.79       94  |   +0.95  627 |   +0.84  595 |  +25.23  109 |  Iowa
 454  Grayson Grove             =  +1.79      146  |   +1.63  240 |   +0.16 1400 |  +21.71  193 |  Minnesota
 455  Trevan Leonhardt          =  +1.79      133  |   +2.09  105 |   -0.30 1986 |  +24.97  114 |  Nebraska
 456  Christian Jeffrey         =  +1.79      151  |   -0.24 1894 |   +2.03   70 |  +11.21  688 |  Loyola Chicago
 457  Blue Cain                 =  +1.78      246  |   +1.44  324 |   +0.34 1138 |  +10.59  731 |  Georgia
 458  Carmelo Pacheco           =  +1.78      159  |   +2.48   56 |   -0.71 2443 |   +7.68  919 |  UCF
 459  Baraka Okojie             =  +1.78      201  |   +0.28 1276 |   +1.50  199 |  +16.73  372 |  George Mason
 460  Layne Taylor              =  +1.77      233  |   +0.88  679 |   +0.89  557 |   +6.06 1039 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Rylan Parsley             =  +1.77       66  |   +0.86  702 |   +0.91  534 |  +18.54  292 |  Fresno St.
 462  Logan Carey               =  +1.77      107  |   +0.75  807 |   +1.02  456 |  +14.63  476 |  Saint Joseph's
 463  Uriyah Rojas              =  +1.77      132  |   +1.66  228 |   +0.11 1464 |  +13.65  537 |  Wyoming
 464  Gabriel Pozzato           =  +1.77      135  |   +1.21  441 |   +0.56  885 |  +17.08  352 |  Xavier
 465  Samis Calderon            =  +1.76      192  |   +0.68  862 |   +1.08  407 |  +13.36  558 |  Butler
 466  Christian Brown           =  +1.76       59  |   +0.66  892 |   +1.10  394 |  +33.84   19 |  Ole Miss
 467  Cavin Holden              =  +1.76      170  |   +1.39  352 |   +0.37 1087 |   +2.49 1323 |  Montana St.
 468  Benjamin Schuch           =  +1.76       70  |   +1.35  369 |   +0.41 1044 |  +28.09   63 |  New Mexico
 469  Brayden Fagbemi           =  +1.76       96  |   +0.39 1167 |   +1.37  254 |  +16.63  376 |  UC Davis
 470  Sam Alexis                =  +1.76      136  |   +0.40 1157 |   +1.36  256 |  +21.02  216 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Tyler Johnson             =  +1.75      168  |   +0.82  733 |   +0.93  523 |  +16.87  365 |  Virginia Tech
 472  Khoi Thurmon              =  +1.75      113  |   +0.37 1186 |   +1.38  247 |  +12.00  640 |  Old Dominion
 473  Luigi Suigo               =  +1.75      177  |   +0.40 1145 |   +1.34  263 |  +10.63  728 |  Villanova
 474  Nick Janowski             =  +1.74      207  |   +0.35 1205 |   +1.40  239 |  +15.10  448 |  Davidson
 475  Cooper Bowser             =  +1.74      178  |   -0.13 1758 |   +1.87   96 |  +14.86  462 |  Arkansas
 476  Ryan Jackson, Jr.         =  +1.74       80  |   +0.81  755 |   +0.93  519 |  +21.37  206 |  UTEP
 477  Shane Kirker              =  +1.74      134  |   +1.54  277 |   +0.20 1335 |   +0.43 1493 |  Mercyhurst
 478  Michael Cooper            =  +1.73      157  |   +0.66  893 |   +1.08  410 |  +12.22  625 |  California
 479  Gicarri Harris            =  +1.73      178  |   +1.33  375 |   +0.40 1059 |  +12.14  631 |  Purdue
 480  Leonardo Marangon         =  +1.73      123  |   +0.81  748 |   +0.91  536 |  +12.79  586 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Legend Smiley             =  +1.72      217  |   +2.12   97 |   -0.40 2103 |  +18.87  285 |  Oregon St.
 482  Kaspar Sepp               =  +1.72      140  |   +1.29  391 |   +0.43 1030 |   +8.30  877 |  Cornell
 483  Matas Deniusas            =  +1.72      163  |   +1.20  443 |   +0.51  938 |  +19.23  272 |  Rhode Island
 484  Xavier Edmonds            =  +1.71      209  |   +0.75  808 |   +0.96  501 |  +13.56  541 |  TCU
 485  Dylan Benner              =  +1.71      118  |   +0.50 1049 |   +1.21  324 |   +4.80 1131 |  Army West Point
 486  Jackson Holt              =  +1.70       70  |   +0.26 1307 |   +1.44  220 |  +10.84  710 |  Eastern Ky.
 487  Patrick Wessler           =  +1.70      187  |   +1.80  186 |   -0.10 1716 |  +10.83  712 |  UNCW
 488  Marcus Kell               =  +1.70      141  |   +1.03  570 |   +0.67  767 |  +13.48  548 |  Furman
 489  Fred Payne                =  +1.70      186  |   +2.66   42 |   -0.97 2678 |  +10.41  743 |  Oregon
 490  Chris Howell              =  +1.69      140  |   +0.82  742 |   +0.87  569 |  +15.16  442 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Eric Mahaffey             =  +1.69      144  |   +1.06  542 |   +0.63  797 |  +14.83  463 |  Cincinnati
 492  Jake Wilkins              =  +1.69      134  |   +1.24  421 |   +0.45 1003 |  +14.49  486 |  California
 493  Tyshawn Archie            =  +1.69       90  |   +0.93  634 |   +0.75  673 |  +27.57   73 |  Texas A&M
 494  Khadim Mboup              =  +1.68      141  |   +0.38 1182 |   +1.31  275 |  +16.33  389 |  BYU
 495  Aaron McGee               =  +1.68      163  |   +1.23  426 |   +0.45  999 |  +11.57  665 |  Arkansas St.
 496  Anthony Ponga             =  +1.68      115  |   +1.51  298 |   +0.17 1376 |   +3.71 1219 |  Cal St. Fullerton
 497  Drew Cooper               =  +1.68       72  |   +0.89  676 |   +0.79  632 |  +10.65  725 |  Southeast Mo. St.
 498  Jordan Ross               =  +1.68      148  |   +1.13  482 |   +0.55  893 |  +12.76  588 |  California
 499  Viljami Vartiainen        =  +1.68       59  |   +1.62  247 |   +0.06 1528 |  +29.65   49 |  UC Santa Barbara
 500  Stas Sivka                =  +1.68      110  |   +0.68  863 |   +0.99  482 |  +13.17  569 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Arden Conyers             =  +1.67       95  |   +0.33 1219 |   +1.34  264 |  +14.78  468 |  Charlotte
 502  Aiden Sherrell            =  +1.67      204  |   +1.25  417 |   +0.42 1039 |  +21.81  189 |  Indiana
 503  Drayton Jones             =  +1.66      179  |   +1.22  437 |   +0.45 1007 |  +16.09  398 |  Butler
 504  Malique Ewin              =  +1.66      144  |   +1.59  254 |   +0.07 1514 |  +11.64  660 |  Oregon
 505  Halvine Dzellat           =  +1.66      170  |   +0.91  656 |   +0.75  676 |  +13.93  520 |  Seattle U
 506  Dusty Stromer             =  +1.66      194  |   +1.10  511 |   +0.56  876 |  +11.84  650 |  San Diego
 507  Elisee Assui              =  +1.66      132  |   +0.66  883 |   +1.00  474 |  +21.92  187 |  Florida St.
 508  Kayden Mingo              =  +1.66      221  |   +0.74  811 |   +0.92  531 |  +12.01  638 |  Baylor
 509  Darrion Williams          =  +1.66      199  |   +0.99  596 |   +0.67  761 |  +15.29  436 |  Texas Tech
 510  Khaden Bennett            =  +1.66      175  |   +1.17  467 |   +0.49  959 |  +12.45  603 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Eli Herbert               =  +1.65      194  |   +1.31  379 |   +0.34 1132 |   +6.35 1011 |  Liberty
 512  Enzo Shahrvin             =  +1.65       58  |   +1.32  377 |   +0.33 1154 |  +23.68  142 |  Purdue
 513  Darren Buchanan Jr.       =  +1.65      172  |   +1.47  313 |   +0.18 1365 |  +14.58  478 |  Rutgers
 514  DeWayne Brown II          =  +1.65      209  |   -0.25 1901 |   +1.90   93 |  +12.20  626 |  Tennessee
 515  Parker Robinson           =  +1.65       85  |   +0.72  836 |   +0.93  517 |  +28.28   60 |  Oklahoma St.
 516  Corey Stephenson          =  +1.65      174  |   -0.25 1911 |   +1.90   92 |  +18.88  283 |  Ole Miss
 517  Shaun Arnold              =  +1.64      107  |   +0.46 1094 |   +1.19  335 |  +13.93  519 |  Tennessee Tech
 518  Elyjah Freeman            =  +1.64      187  |   +1.38  355 |   +0.27 1251 |  +22.54  168 |  Texas
 519  Gustav Winther            =  +1.64      116  |   +1.59  257 |   +0.06 1527 |   +4.37 1164 |  Evansville
 520  Dallas Washington         =  +1.64       63  |   +0.49 1064 |   +1.15  360 |  +11.52  668 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  C.J. Cox                  =  +1.64      223  |   +1.94  144 |   -0.30 1989 |  +10.39  746 |  Purdue
 522  Jaland Lowe               =  +1.64      281  |   +1.34  372 |   +0.29 1202 |  +10.63  727 |  Georgetown
 523  Davante Hackett           =  +1.63      108  |   +1.22  434 |   +0.41 1042 |  +16.22  393 |  Tennessee Tech
 524  Kahmare Holmes            =  +1.63      109  |   +0.84  717 |   +0.79  634 |  +21.59  199 |  DePaul
 525  Edward Onyia              =  +1.63      111  |   +0.63  919 |   +1.00  476 |  +11.12  694 |  Marist
 526  Charles Johnston          =  +1.62      165  |   +2.35   64 |   -0.73 2467 |  +12.09  633 |  Furman
 527  Jahari Long               =  +1.62      207  |   -0.00 1603 |   +1.62  167 |  +10.04  766 |  Wichita St.
 528  Chris Loofe               =  +1.62      148  |   +0.70  851 |   +0.92  530 |   +9.23  812 |  Tulsa
 529  Franck Kepnang            =  +1.61       76  |   -0.15 1772 |   +1.76  125 |  +15.38  431 |  Kentucky
 530  Miles Byrd                =  +1.61      243  |   +0.25 1322 |   +1.36  257 |   +8.74  851 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Ben Defty                 =  +1.61      112  |   +0.68  871 |   +0.93  521 |  +20.85  221 |  Arizona St.
 532  Jalen Reece               =  +1.61      119  |   +0.67  876 |   +0.93  518 |  +18.91  281 |  Texas A&M
 533  Lamine Niang              =  +1.60       58  |   +0.18 1414 |   +1.42  231 |  +15.99  402 |  CSUN
 534  Tyler Bike                =  +1.60      212  |   -0.27 1921 |   +1.87   98 |   +3.96 1200 |  New Hampshire
 535  Thierry Darlan            =  +1.60      159  |   +1.97  136 |   -0.37 2078 |   +8.10  889 |  Santa Clara
 536  Sebastian Rancik          =  +1.60      209  |   +1.68  217 |   -0.09 1698 |  +20.09  244 |  Florida St.
 537  Joshua Dalton             =  +1.59      188  |   +0.28 1283 |   +1.31  273 |   +2.39 1332 |  Elon
 538  David Douglas Jr.         =  +1.59      194  |   +2.23   81 |   -0.64 2382 |   +3.46 1239 |  NIU
 539  Dylan Williamson          =  +1.58      201  |   +0.45 1097 |   +1.13  374 |  +17.13  350 |  Rhode Island
 540  Jacob Bascom              =  +1.58       80  |   +0.06 1538 |   +1.52  190 |  +10.52  736 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Bol Agu                   =  +1.57      121  |   +0.34 1209 |   +1.23  313 |   -0.02 1540 |  FDU
 542  Zacch Wiggins             =  +1.56      219  |   +0.98  602 |   +0.58  854 |   +7.37  937 |  Old Dominion
 543  London Jemison            =  +1.56      145  |   +1.73  206 |   -0.17 1811 |  +16.85  367 |  Alabama
 544  CJ Beaumont               =  +1.56       76  |   +0.44 1118 |   +1.12  382 |  +16.34  388 |  Kennesaw St.
 545  Jahari Williamson         =  +1.55      150  |   +0.83  729 |   +0.73  703 |   +6.02 1043 |  Pepperdine
 546  Alex Samodurov            =  +1.55       82  |   +0.34 1215 |   +1.21  319 |  +21.43  204 |  North Carolina
 547  Luke Skaljac              =  +1.55      117  |   +0.94  632 |   +0.62  820 |  +11.57  666 |  Miami (OH)
 548  Braden East               =  +1.55       88  |   +1.22  436 |   +0.33 1147 |  +24.07  132 |  Houston
 549  Joah Chappelle            =  +1.55      139  |   +0.98  603 |   +0.57  867 |   +4.63 1146 |  Tulane
 550  Lase Olalere              =  +1.55      157  |   -0.03 1640 |   +1.57  175 |   +2.55 1312 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Renars Sondors            =  +1.55       94  |   +1.84  173 |   -0.30 1985 |  +14.54  481 |  Wyoming
 552  Devin Royal               =  +1.54      244  |   +0.64  905 |   +0.90  545 |  +10.33  750 |  Villanova
 553  Darnell Lloyd IV          =  +1.54      105  |   -0.44 2107 |   +1.98   76 |  +10.91  707 |  Boston U.
 554  Elijah Crawford           =  +1.54      227  |   +0.67  874 |   +0.86  578 |  +10.20  755 |  Villanova
 555  Sam Wright                =  +1.53      132  |   +1.01  584 |   +0.53  924 |   +3.02 1268 |  Colgate
 556  Jalen Cox                 =  +1.53       93  |   +0.05 1553 |   +1.48  208 |  +27.05   81 |  Southern California
 557  Shane Pendergrass         =  +1.53      107  |   +0.73  820 |   +0.80  628 |  +19.37  264 |  George Mason
 558  Bubu Benjamin             =  +1.53      165  |   +0.87  686 |   +0.65  784 |   +8.95  840 |  Old Dominion
 559  Teodor Simic              =  +1.53      117  |   +0.41 1139 |   +1.11  384 |  +11.88  647 |  UT Arlington
 560  Izan Almansa              =  +1.53      155  |   +0.63  922 |   +0.90  553 |   +9.87  776 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Trevon Payton             =  +1.52      164  |   +0.02 1586 |   +1.50  197 |   +3.77 1214 |  Bradley
 562  Arminas Vilkas            =  +1.52      138  |   +1.57  262 |   -0.05 1655 |   +8.98  837 |  UT Martin
 563  CJ O'Hara                 =  +1.52      206  |   +0.55 1010 |   +0.97  498 |  +11.32  683 |  Wright St.
 564  Austin Parks              =  +1.51      117  |   +0.98  599 |   +0.53  920 |  +10.34  749 |  Toledo
 565  Dominik Robinson          =  +1.51      100  |   +1.28  401 |   +0.23 1288 |  +10.09  762 |  Washington St.
 566  Adrian Wooley             =  +1.51      205  |   +1.87  165 |   -0.36 2073 |  +10.39  745 |  Louisville
 567  Felix Kossaras            =  +1.51      140  |   -0.08 1699 |   +1.58  172 |  +21.72  192 |  George Washington
 568  Gavin Sykes               =  +1.50      195  |   +0.44 1120 |   +1.07  421 |  +11.73  655 |  TCU
 569  A'lahn Sumler             =  +1.50      249  |   +1.13  478 |   +0.37 1093 |  +14.38  494 |  Pittsburgh
 570  Landen Joseph             =  +1.50      152  |   +0.49 1074 |   +1.02  467 |  +10.51  737 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Justin Neely              =  +1.50      134  |   +1.73  207 |   -0.22 1883 |   +7.93  898 |  Colorado
 572  Isaac Hawkins             =  +1.50      138  |   +0.79  766 |   +0.71  718 |   +7.70  917 |  Utah Valley
 573  Ilia Ermakov              =  +1.49      211  |   +1.30  388 |   +0.20 1341 |  +13.97  517 |  St. Bonaventure
 574  Jaxon Johnson             =  +1.49       93  |   +0.37 1188 |   +1.12  377 |  +11.57  663 |  Utah
 575  Roman Domon               =  +1.49      243  |   +0.88  682 |   +0.61  828 |  +16.60  377 |  Murray St.
 576  Tanner Toolson            =  +1.48      222  |   +2.20   84 |   -0.72 2462 |  +13.55  544 |  TCU
 577  Jalen Jackson             =  +1.48      256  |   +1.40  345 |   +0.08 1498 |  +12.95  579 |  Butler
 578  Fedor Zugic               =  +1.48      188  |   +1.04  560 |   +0.44 1015 |   +8.58  865 |  Santa Clara
 579  Ishan Sharma              =  +1.48      206  |   +0.46 1093 |   +1.02  459 |   +7.58  923 |  Saint Louis
 580  Andrija Jelavic           =  +1.48      163  |   +0.92  645 |   +0.56  880 |  +11.08  696 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  CJ Shaw                   =  +1.48      130  |   +0.61  941 |   +0.87  576 |  +18.35  303 |  UC Santa Barbara
 582  Adam Olsen                =  +1.48      172  |   +0.60  963 |   +0.88  564 |  +10.73  717 |  Auburn
 583  CJ Worsham                =  +1.48      105  |   +1.13  480 |   +0.34 1133 |   -0.25 1553 |  A&M-Corpus Christi
 584  Andrea Holden             =  +1.47      180  |   +0.32 1232 |   +1.15  359 |  +12.28  621 |  Wright St.
 585  D.J. Wagner               =  +1.47      219  |   +1.12  491 |   +0.35 1118 |   +6.36 1009 |  Maryland
 586  Kyler Theophile           =  +1.47      155  |   +1.03  567 |   +0.44 1019 |   +6.97  961 |  Kennesaw St.
 587  Dominic Eason             =  +1.47      104  |   +0.90  665 |   +0.57  869 |  +15.77  416 |  Lamar University
 588  Dorian Grosber            =  +1.47      290  |   +1.23  425 |   +0.24 1282 |   -2.74 1787 |  Northeastern
 589  Salim London              =  +1.47      215  |   +0.72  823 |   +0.74  688 |   +6.36 1010 |  UAB
 590  Brady Dunlap              =  +1.46      138  |   +0.30 1252 |   +1.16  351 |  +13.37  557 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Carter Bjerke             =  +1.46      220  |   +1.56  267 |   -0.10 1715 |   +6.50 1000 |  St. Thomas (MN)
 592  Ven-Allen Lubin           =  +1.46      196  |   +0.61  947 |   +0.85  586 |  +16.36  386 |  NC State
 593  Tavari Johnson            =  +1.46      162  |   +1.03  569 |   +0.43 1027 |   +8.61  863 |  Col. of Charleston
 594  Ted Neal                  =  +1.46      109  |   +0.27 1293 |   +1.19  334 |   +8.78  848 |  App State
 595  Gallagher Placide         =  +1.46      163  |   +0.28 1269 |   +1.17  347 |  +14.94  456 |  Wake Forest
 596  William Whorton           =  +1.46       61  |   +0.98  604 |   +0.48  977 |  +16.90  363 |  Memphis
 597  Tunde Vahlberg Fasasi     =  +1.45      156  |   +1.29  396 |   +0.17 1389 |  +15.27  439 |  New Mexico
 598  Jasen Green               =  +1.45      138  |   +1.26  411 |   +0.19 1355 |  +11.08  695 |  Creighton
 599  Kevin Patton Jr.          =  +1.44      107  |   +1.39  348 |   +0.05 1537 |   -1.66 1695 |  Bethune-Cookman
 600  Owen Freeman              =  +1.44       95  |   +1.49  309 |   -0.05 1649 |  +14.54  482 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Brayden O'Connor          =  +1.44      211  |   -0.33 1986 |   +1.77  121 |  +15.10  447 |  George Mason
 602  Trent Egbiremolen         =  +1.43      253  |   +1.49  310 |   -0.05 1657 |   +4.85 1126 |  Siena
 603  Ahmad Nowell              =  +1.43      153  |   +1.18  462 |   +0.25 1264 |   +9.04  831 |  VCU
 604  Chris Johnson             =  +1.43      180  |   +1.20  447 |   +0.23 1295 |  +18.49  295 |  Oregon St.
 605  Ronnie Harrison           =  +1.43      125  |   +0.78  785 |   +0.65  786 |   +8.47  872 |  Washington St.
 606  Tyler Perkins             =  +1.42      252  |   -0.44 2112 |   +1.86   99 |   +8.71  855 |  Villanova
 607  Rikus Schulte             =  +1.42      101  |   +0.89  669 |   +0.53  923 |  +15.20  440 |  Fordham
 608  Jaylen Harrell            =  +1.42      180  |   +2.05  117 |   -0.63 2372 |   +4.59 1150 |  Washington St.
 609  Justin Pippen             =  +1.42      189  |   +2.17   90 |   -0.75 2491 |   +9.70  787 |  Ohio St.
 610  Nolan Minessale           =  +1.42      134  |   -0.10 1726 |   +1.51  191 |  +14.38  493 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Nikas Stuknys             =  +1.41      101  |   +1.06  546 |   +0.36 1113 |  +10.37  748 |  UT Martin
 612  Talis Soulhac             =  +1.41      159  |   +0.47 1086 |   +0.94  514 |  +18.94  279 |  Murray St.
 613  Quel'Ron House            =  +1.41      126  |   +1.14  475 |   +0.27 1246 |  +19.34  268 |  Texas St.
 614  Aaron McBride             =  +1.41      164  |   +0.64  913 |   +0.78  644 |  +11.17  690 |  LMU (CA)
 615  Sekou Konneh              =  +1.41      120  |   +0.91  652 |   +0.50  954 |  +14.78  469 |  San Diego
 616  Timoty van der Knaap      =  +1.40      121  |   -0.24 1893 |   +1.64  156 |   +4.57 1151 |  Bradley
 617  Ian Jackson               =  +1.40      218  |   +1.20  446 |   +0.20 1331 |  +16.06  400 |  St. John's (NY)
 618  Rob Lee Jr.               =  +1.40      110  |   +0.82  743 |   +0.58  857 |  +12.03  636 |  Western Mich.
 619  Paulius Murauskas         =  +1.39      249  |   +1.49  304 |   -0.10 1720 |  +12.69  590 |  Arizona St.
 620  Jaylon Dean-Vines         =  +1.39       74  |   +0.79  765 |   +0.60  833 |   +5.65 1070 |  McNeese


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Max Vanlaningham          =  +1.39       97  |   +0.16 1425 |   +1.23  312 |   +2.49 1322 |  Long Beach St.
 622  Evan Ashe                 =  +1.39       91  |   +1.07  529 |   +0.32 1168 |   +6.36 1007 |  Binghamton
 623  Quan Lax                  =  +1.39       80  |   +0.98  606 |   +0.42 1041 |   +3.73 1218 |  North Ala.
 624  Ismaila Diagne            =  +1.39      151  |   +1.06  536 |   +0.33 1159 |   +8.20  881 |  San Francisco
 625  Quante Berry              =  +1.39      118  |   +0.87  691 |   +0.52  926 |  +14.02  514 |  Lamar University
 626  Sergej Macura             =  +1.39       73  |   +0.84  716 |   +0.55  894 |  +32.00   25 |  UCLA
 627  DeMarcus Surratt          =  +1.39      160  |   +0.82  746 |   +0.57  866 |   -3.55 1845 |  Bellarmine
 628  Dominick Stewart          =  +1.39      199  |   +0.80  760 |   +0.59  849 |   +5.95 1051 |  Richmond
 629  Jamari Phillips           =  +1.38      142  |   +0.20 1379 |   +1.18  342 |   +6.45 1002 |  Washington St.
 630  Magoon Gwath              =  +1.38      113  |   +0.36 1189 |   +1.02  463 |  +18.14  313 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  AJ Bates                  =  +1.38       92  |   +0.15 1447 |   +1.23  311 |  +25.68   97 |  Utah St.
 632  Nik Khamenia              =  +1.38       58  |   +0.13 1463 |   +1.25  304 |  +28.43   58 |  UConn
 633  Kolton Mitchell           =  +1.38      155  |   +1.31  380 |   +0.07 1515 |   +8.69  857 |  Ohio
 634  King Grace                =  +1.38      130  |   +1.51  294 |   -0.14 1764 |  +11.39  679 |  Mississippi St.
 635  Willie Piggott Jr         =  +1.38       66  |   +0.40 1151 |   +0.97  489 |   +9.20  819 |  Troy
 636  Michael Marcus Jr.        =  +1.37       60  |   +0.68  867 |   +0.69  731 |  +25.29  106 |  George Mason
 637  Chris Tadjo               =  +1.37      146  |   +0.17 1422 |   +1.21  325 |  +10.40  744 |  Santa Clara
 638  Gabe Oldham               =  +1.37      105  |   +0.23 1352 |   +1.15  361 |   +6.52  997 |  Drake
 639  Jamier Jones              =  +1.37      157  |   +0.51 1045 |   +0.86  582 |  +23.61  145 |  Missouri
 640  Vaughn Weems              =  +1.37      202  |   +0.53 1030 |   +0.84  596 |  +10.05  764 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Kanon Catchings           =  +1.37      224  |   +0.48 1078 |   +0.89  558 |   +8.84  845 |  Georgia
 642  Luke Ertel                =  +1.36      127  |   +0.82  736 |   +0.54  905 |  +13.07  573 |  Purdue
 643  Lovro Urbiha              =  +1.36      173  |   +1.00  587 |   +0.36 1111 |  +16.37  385 |  George Washington
 644  Alex Wilkins              =  +1.36      185  |   +1.14  473 |   +0.22 1310 |   +7.09  956 |  Kentucky
 645  TreVaun Clark             =  +1.36       92  |   +0.33 1221 |   +1.03  452 |  +11.25  686 |  UT Arlington
 646  Cam Hutson                =  +1.36       99  |   +0.97  614 |   +0.39 1065 |  +12.35  616 |  Saint Louis
 647  Dominick Nelson           =  +1.35      170  |   +1.05  556 |   +0.31 1184 |   +5.83 1058 |  Utah Valley
 648  Jalen Haralson            =  +1.35      116  |   +0.58  978 |   +0.76  661 |  +14.08  512 |  Tennessee
 649  Ruben Dominguez           =  +1.34      129  |   -1.07 2721 |   +2.42   25 |  +17.64  329 |  Xavier
 650  Cooper Campbell           =  +1.34      214  |   +1.33  376 |   +0.01 1578 |   +5.21 1102 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Lino Mark                 =  +1.34      192  |   +1.86  170 |   -0.51 2243 |  +12.44  606 |  Rutgers
 652  Ben Waller                =  +1.34       97  |   +1.22  433 |   +0.12 1458 |   +6.28 1017 |  UC Riverside
 653  Danny Carbuccia           =  +1.34      160  |   -0.52 2195 |   +1.86  100 |   +9.18  820 |  Massachusetts
 654  Ryan Moesch               =  +1.34      195  |   +0.56 1003 |   +0.78  643 |   +9.92  771 |  Syracuse
 655  Miles Heide               =  +1.33      120  |   +0.13 1461 |   +1.20  326 |  +17.49  336 |  Virginia Tech
 656  Akai Fleming              =  +1.33       79  |   +1.37  358 |   -0.04 1629 |  +19.62  258 |  Cincinnati
 657  Brandon Fussell           =  +1.33       68  |   +0.53 1027 |   +0.80  627 |  +12.86  581 |  Samford
 658  Logan Imes                =  +1.33      147  |   +0.34 1208 |   +0.99  483 |  +11.56  667 |  Notre Dame
 659  Ari Fulton                =  +1.33      218  |   +0.69  858 |   +0.64  794 |  +13.55  543 |  St. Bonaventure
 660  Gavin Placide             =  +1.33      240  |   +0.41 1144 |   +0.92  526 |  +10.67  723 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Armandas Bancevicius      =  +1.33       98  |   +0.14 1460 |   +1.19  333 |   +9.38  800 |  UT Martin
 662  Cooper Schwieger          =  +1.32       93  |   +0.55 1008 |   +0.77  654 |  +24.13  131 |  Florida St.
 663  Tanner Hayhurst           =  +1.32      132  |   +0.45 1098 |   +0.87  577 |   +9.96  769 |  Western Mich.
 664  Jalen Pitre               =  +1.31       64  |   +0.64  904 |   +0.67  759 |   +3.74 1216 |  Buffalo
 665  M.J. Wardlow              =  +1.31       67  |   +0.84  718 |   +0.47  980 |  +16.99  358 |  Lamar University
 666  Gus Yalden                =  +1.31       78  |   +0.34 1214 |   +0.97  491 |  +12.40  610 |  Vermont
 667  Yonatan Levy              =  +1.31      141  |   +0.78  784 |   +0.53  917 |   +5.57 1073 |  Chattanooga
 668  Jaylen Washington         =  +1.31      139  |   +0.46 1090 |   +0.84  592 |  +10.59  732 |  Western Mich.
 669  Jacob Bannarbie           =  +1.31      168  |   +0.55 1009 |   +0.76  671 |   +9.01  835 |  Providence
 670  LA Pratt                  =  +1.31      242  |   +0.93  640 |   +0.38 1082 |   +6.27 1018 |  Northwestern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  CJ Brown                  =  +1.31      171  |   +0.18 1413 |   +1.13  376 |  +13.11  571 |  High Point
 672  Tomislav Buljan           =  +1.31      168  |   +1.11  496 |   +0.19 1344 |   +9.28  808 |  Maryland
 673  Jazz Gardner              =  +1.30      124  |   -0.08 1698 |   +1.38  246 |  +15.16  443 |  Saint Mary's (CA)
 674  Kamari Jones              =  +1.30       97  |   +0.24 1341 |   +1.06  424 |   +2.02 1356 |  LIU
 675  Caleb Williams            =  +1.30      127  |   +1.04  558 |   +0.26 1261 |  +11.18  689 |  Auburn
 676  Akir Souare               =  +1.30      106  |   +0.25 1317 |   +1.05  442 |  +19.35  266 |  Pittsburgh
 677  TJ Drain                  =  +1.30       94  |   +1.12  485 |   +0.17 1378 |  +10.00  767 |  Liberty
 678  Naithan George            =  +1.29      246  |   +0.34 1213 |   +0.95  505 |  +14.48  487 |  Pittsburgh
 679  Tahj Staveskie            =  +1.29      181  |   -0.14 1765 |   +1.43  224 |   +8.17  882 |  Akron
 680  Elijah Price              =  +1.29      210  |   +0.65  901 |   +0.64  793 |   +9.47  795 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Jean Aranguren            =  +1.29      165  |   +0.77  786 |   +0.52  930 |  +16.73  371 |  George Washington
 682  Tajh Ariza                =  +1.29      102  |   +0.50 1062 |   +0.80  629 |  +11.92  645 |  Oregon
 683  Ayden Evans               =  +1.29      144  |   -0.41 2079 |   +1.70  140 |   +2.99 1273 |  Maine
 684  Justin Román              =  +1.29      140  |   +0.56  999 |   +0.73  700 |   +9.41  799 |  FIU
 685  Elzie Harrington          =  +1.29      232  |   +0.92  644 |   +0.37 1094 |   +9.67  791 |  San Diego St.
 686  Mekhi Mason               =  +1.29      233  |   +1.42  338 |   -0.13 1757 |   +7.90  901 |  San Jose St.
 687  Jakub Szumert             =  +1.29      164  |   +0.38 1176 |   +0.91  540 |  +16.92  362 |  SMU
 688  Anton Bonke               =  +1.29       80  |   +0.74  814 |   +0.55  901 |  +20.27  238 |  Michigan St.
 689  Ahmere Carson             =  +1.28      149  |   +0.77  790 |   +0.51  939 |   -2.96 1799 |  Green Bay
 690  Josh Irving               =  +1.28      117  |   +0.04 1564 |   +1.24  309 |  +16.79  369 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Jamari McDowell           =  +1.28      164  |   +1.58  260 |   -0.31 1992 |  +12.12  632 |  Wake Forest
 692  Kayde Dotson              =  +1.27       64  |   +0.44 1114 |   +0.83  603 |   +7.68  920 |  UC San Diego
 693  Sam Hughes                =  +1.27      229  |   +1.09  515 |   +0.18 1372 |   +5.12 1111 |  Boston U.
 694  James Scott               =  +1.27      216  |   +1.51  297 |   -0.24 1908 |   +9.85  778 |  Georgia
 695  Luke Jack                 =  +1.27       70  |   +0.35 1196 |   +0.92  529 |   +2.98 1274 |  Lipscomb
 696  Taylor Bol Bowen          =  +1.26      121  |   +0.87  685 |   +0.39 1064 |  +12.64  595 |  Oregon
 697  Isaiah Mbeng              =  +1.26      144  |   +0.78  780 |   +0.49  968 |   +4.32 1167 |  Elon
 698  Ege Demir                 =  +1.26      108  |   +1.07  524 |   +0.19 1346 |   +9.32  803 |  Duquesne
 699  Joel Foxwell              =  +1.26      236  |   +1.18  457 |   +0.08 1497 |  +12.45  604 |  Arizona St.
 700  Tayshawn Comer            =  +1.26      158  |   -0.02 1627 |   +1.28  289 |   +9.72  785 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Chaz Watson               =  +1.26      151  |   +0.38 1177 |   +0.88  562 |   +7.31  941 |  Arkansas St.
 702  Troy Plumtree             =  +1.26       66  |   +1.56  265 |   -0.30 1988 |   +6.51  999 |  Cal Poly
 703  Mekai Johnson             =  +1.26       70  |   +0.09 1507 |   +1.17  349 |  +14.79  466 |  Saint Joseph's
 704  Kyran Tilley              =  +1.26      196  |   +0.24 1336 |   +1.02  466 |   +8.79  847 |  Louisiana Tech
 705  Ernest Shelton            =  +1.26      192  |   +1.19  454 |   +0.07 1518 |  +14.91  459 |  Boston College
 706  Sebastian Wilkins         =  +1.25      124  |   +0.34 1206 |   +0.91  539 |  +14.53  484 |  Duke
 707  Bruno Alocen              =  +1.25       92  |   +0.31 1245 |   +0.94  515 |   +9.12  826 |  Valparaiso
 708  Curtis Givens III         =  +1.25       75  |   +0.18 1408 |   +1.07  416 |  +15.56  423 |  Ohio St.
 709  Elijah Jones              =  +1.25      145  |   +0.58  982 |   +0.67  760 |  +16.55  379 |  George Mason
 710  Davion Thompson           =  +1.25      178  |   +1.23  424 |   +0.02 1573 |  +12.55  601 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Tyler Behrend             =  +1.25      113  |   +0.75  805 |   +0.49  955 |  +17.59  333 |  Grand Canyon
 712  Aleks Alston              =  +1.24      142  |   +0.42 1134 |   +0.82  611 |   +7.92  899 |  UAB
 713  Braden Frager             =  +1.24      196  |   +0.96  622 |   +0.29 1216 |  +19.18  273 |  Nebraska
 714  Mervedi Miteo             =  +1.24       75  |   +0.96  621 |   +0.29 1218 |  +20.65  229 |  Rutgers
 715  Carl Thompson III         =  +1.24       92  |   +1.12  488 |   +0.12 1459 |   +6.44 1003 |  Purdue Fort Wayne
 716  Trevon Carter-Givens      =  +1.24       88  |   -0.26 1920 |   +1.50  198 |  +17.45  338 |  Creighton
 717  Mason Williams            =  +1.24      142  |   +1.36  364 |   -0.12 1745 |   +9.25  811 |  Kentucky
 718  Wesley Yates III          =  +1.24       67  |   +0.68  861 |   +0.55  888 |  +23.21  153 |  Washington
 719  RaSheed Jones             =  +1.24      114  |   +0.56 1002 |   +0.68  754 |  +16.35  387 |  Rutgers
 720  Mason Klabo               =  +1.24      148  |   +1.82  179 |   -0.59 2325 |   +2.11 1351 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Davion Hill               =  +1.23      136  |   +1.12  494 |   +0.12 1456 |  +12.67  593 |  San Diego
 722  Kendall Campbell          =  +1.23      108  |   +0.44 1111 |   +0.79  633 |   +6.39 1006 |  ETSU
 723  Julien Gomez              =  +1.23       94  |   +0.57  985 |   +0.66  780 |  +11.94  643 |  Western Mich.
 724  Zach Bleshoy              =  +1.23      159  |   +1.46  319 |   -0.23 1885 |   +5.00 1120 |  Chattanooga
 725  Bradley Floyd             =  +1.23       65  |   -0.23 1878 |   +1.46  216 |   +7.75  914 |  Austin Peay
 726  Parker Gerrits            =  +1.23      141  |   +0.19 1400 |   +1.04  448 |  +11.88  649 |  Wyoming
 727  Emmanuel Innocenti        =  +1.23       74  |   +1.17  464 |   +0.06 1532 |  +12.55  600 |  Arizona St.
 728  Elijah Fisher             =  +1.23      197  |   +0.91  659 |   +0.32 1172 |   +7.52  927 |  Seton Hall
 729  Darrel Yepdo              =  +1.22      162  |   +1.27  408 |   -0.04 1638 |   +4.13 1186 |  Vermont
 730  Jeremiah Jones            =  +1.22      107  |   +0.60  958 |   +0.62  811 |  +15.04  452 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Kobi Pearson              =  +1.22       68  |   +0.86  694 |   +0.36 1110 |  +15.38  432 |  SFA
 732  Timothy Bollin            =  +1.22      160  |   -0.05 1666 |   +1.27  293 |   +4.49 1156 |  Brown
 733  Luka Toews                =  +1.22      159  |   +0.50 1053 |   +0.72  711 |  +11.28  685 |  Furman
 734  Chris Davis Jr            =  +1.22      220  |   +1.28  403 |   -0.06 1661 |   +9.73  783 |  South Fla.
 735  Makaih Williams           =  +1.22      144  |   +0.52 1032 |   +0.69  735 |  +14.63  475 |  Grand Canyon
 736  Dasonte Bowen             =  +1.22      232  |   +1.28  399 |   -0.07 1671 |  +10.43  742 |  Penn St.
 737  Brayden Gross             =  +1.22      132  |   +1.69  216 |   -0.48 2209 |   +3.12 1257 |  NIU
 738  Tylen Riley               =  +1.22      154  |   +0.24 1334 |   +0.97  493 |  +11.92  646 |  Cincinnati
 739  Kaden House               =  +1.22      187  |   +0.84  720 |   +0.38 1085 |   +6.20 1028 |  Maryland
 740  Elliot Cadeau             =  +1.21      247  |   +0.52 1034 |   +0.69  734 |   +5.51 1076 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Donovan Criss             =  +1.21      123  |   +0.33 1220 |   +0.88  565 |  +15.88  407 |  UTEP
 742  Jeremy Foumena            =  +1.21      111  |   +0.49 1072 |   +0.72  709 |   +8.55  867 |  UNLV
 743  Brewer Carruth            =  +1.21       91  |   -0.64 2325 |   +1.85  103 |   +6.60  991 |  Southern Miss.
 744  Christopher Kirkpatrick   =  +1.21      165  |   +0.85  710 |   +0.36 1100 |   +4.94 1123 |  Princeton
 745  Nikola Dzepina            =  +1.20      171  |   +1.07  527 |   +0.13 1439 |   +9.00  836 |  Washington
 746  Caleb Williams            =  +1.20      182  |   +0.98  605 |   +0.22 1305 |  +12.60  599 |  Georgetown
 747  Ryan Hunt                 =  +1.20       97  |   +1.30  385 |   -0.10 1717 |  +18.16  312 |  TCU
 748  Nolan Groves              =  +1.20      120  |   -0.75 2448 |   +1.94   81 |  +19.02  276 |  Minnesota
 749  Derwin Hodge              =  +1.19       78  |   +0.78  769 |   +0.41 1048 |   +6.79  977 |  South Carolina St.
 750  Riccardo Greppi           =  +1.19      124  |   -0.24 1888 |   +1.43  225 |   -0.33 1564 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Angelo Ciaravino          =  +1.19      235  |   +0.59  973 |   +0.60  831 |   +6.29 1016 |  Northwestern
 752  Jahnathan Lamothe         =  +1.19      138  |   +0.04 1567 |   +1.15  355 |   +9.81  780 |  UNCW
 753  Orlando Lovejoy           =  +1.19      176  |   +0.76  795 |   +0.43 1029 |   -2.57 1777 |  Green Bay
 754  Isaiah Lewis              =  +1.19       90  |   +0.12 1476 |   +1.07  418 |   -0.43 1577 |  A&M-Corpus Christi
 755  Billy White III           =  +1.18      162  |   +1.68  219 |   -0.50 2229 |  +10.95  706 |  SMU
 756  Andrew Meadow             =  +1.18      160  |   +1.31  382 |   -0.13 1754 |   +9.38  801 |  Oregon
 757  Luca Vincini              =  +1.18      107  |   -0.02 1632 |   +1.20  327 |  +13.45  549 |  San Diego St.
 758  Sir Issac Herron          =  +1.18       78  |   +0.63  925 |   +0.55  889 |   +8.34  873 |  Temple
 759  LaDricus Pittman          =  +1.18      159  |   +1.15  470 |   +0.02 1567 |   +3.83 1209 |  Drexel
 760  Chance Westry             =  +1.17      136  |   +0.40 1154 |   +0.77  645 |  +13.78  525 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Aginaldo Neto             =  +1.17      228  |   +0.91  653 |   +0.26 1259 |   +8.57  866 |  Boise St.
 762  Nate Pickens              =  +1.17      137  |   +0.50 1054 |   +0.67  763 |  +14.73  471 |  BYU
 763  Darius Ratliff            =  +1.17      178  |   +0.99  598 |   +0.19 1357 |  +20.29  237 |  Southern California
 764  Ryan Zan                  =  +1.17      197  |   -0.45 2118 |   +1.62  168 |   +3.62 1229 |  New Hampshire
 765  Billy Smith               =  +1.17      143  |   +1.12  495 |   +0.06 1533 |   +6.66  986 |  IU Indy
 766  Emmanuel Okorafor         =  +1.17       79  |   +0.56 1006 |   +0.61  822 |  +11.79  653 |  Wichita St.
 767  Victor Okojie             =  +1.17      191  |   +0.42 1133 |   +0.75  682 |   +7.12  954 |  UMass Lowell
 768  Josh Reed                 =  +1.16      223  |   +0.81  752 |   +0.35 1115 |   +9.85  777 |  Penn St.
 769  Justin Begg               =  +1.16      171  |   +0.76  797 |   +0.40 1058 |   -2.44 1761 |  Sam Houston
 770  Davion Hannah             =  +1.16       95  |   +0.12 1470 |   +1.03  450 |  +20.61  230 |  South Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Sam Orme                  =  +1.16      107  |   +0.25 1327 |   +0.91  538 |  +21.37  207 |  Nebraska
 772  Justin Nordin             =  +1.16       94  |   +0.44 1115 |   +0.72  713 |   -0.91 1625 |  Navy
 773  Jalen Vazquez             =  +1.16      158  |   +0.61  950 |   +0.55  890 |   +4.34 1166 |  Lehigh
 774  Noah Lewis                =  +1.15       96  |   +0.72  835 |   +0.44 1016 |  +14.08  510 |  Wright St.
 775  Aleksas Bieliauskas       =  +1.15      169  |   +0.16 1440 |   +1.00  478 |  +14.16  506 |  South Carolina
 776  Michael Madueme           =  +1.15      124  |   -0.63 2314 |   +1.78  120 |  +14.59  477 |  Columbia
 777  Jojo McIver               =  +1.15      142  |   -0.06 1676 |   +1.21  322 |   +5.71 1066 |  Colorado St.
 778  T.O. Barrett              =  +1.15      117  |   -0.77 2480 |   +1.92   89 |  +20.83  222 |  Vanderbilt
 779  Tom House                 =  +1.14      185  |   +1.02  580 |   +0.13 1445 |  +10.18  757 |  Furman
 780  Will Felton               =  +1.14      117  |   +0.05 1546 |   +1.09  405 |   +6.17 1029 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Isaiah Watts              =  +1.14      168  |   +0.60  959 |   +0.54  908 |   +5.81 1060 |  UTSA
 782  Martin Kalu               =  +1.14      111  |   +1.06  547 |   +0.08 1495 |   +8.31  875 |  Col. of Charleston
 783  Jelani Hamilton           =  +1.14       91  |   +1.52  290 |   -0.38 2088 |  +14.16  507 |  Fla. Atlantic
 784  Malick Kordel             =  +1.13      100  |   +0.25 1329 |   +0.89  559 |  +20.02  246 |  Minnesota
 785  Luke Wilson               =  +1.13      156  |   +0.39 1165 |   +0.74  687 |  +10.23  754 |  Syracuse
 786  Rakim Chaney              =  +1.13      163  |   +0.67  880 |   +0.47  993 |   +5.37 1087 |  Valparaiso
 787  KJ LaMonte                =  +1.13      149  |   +1.02  575 |   +0.11 1469 |   -1.82 1713 |  Mercer
 788  Parker Friedrichsen       =  +1.13       69  |   +0.32 1238 |   +0.81  617 |  +16.87  366 |  Washington
 789  Trevor Mullin             =  +1.13      249  |   +1.45  321 |   -0.32 2013 |   -1.81 1712 |  Yale
 790  Ryan Burbach              =  +1.13       94  |   -0.05 1665 |   +1.18  343 |   +6.83  974 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Giannos Xanthopoulos      =  +1.12       78  |   -0.17 1799 |   +1.29  284 |   +6.95  964 |  New Hampshire
 792  Paulius Narvilas          =  +1.12      166  |   +0.46 1092 |   +0.67  766 |   +6.06 1038 |  VMI
 793  Money Williams            =  +1.12      161  |   +1.44  327 |   -0.31 2002 |  +12.14  630 |  Boston College
 794  David Tubek               =  +1.12      170  |   +0.75  804 |   +0.37 1097 |   -4.31 1902 |  USC Upstate
 795  Eric Michaels             =  +1.12      126  |   +0.61  948 |   +0.51  942 |   +4.73 1141 |  American
 796  Jaydon Young              =  +1.12      107  |   +0.08 1521 |   +1.04  449 |  +15.02  454 |  North Carolina
 797  Beckett Currie            =  +1.11      183  |   +0.58  974 |   +0.53  921 |   -0.26 1554 |  Lafayette
 798  Aden Holloway             =  +1.11      172  |   +0.64  903 |   +0.47  992 |  +10.70  718 |  Alabama
 799  Damien Mayo Jr.           =  +1.11      180  |   +1.46  320 |   -0.35 2048 |   +4.67 1143 |  Southern Ill.
 800  Rueben Chinyelu           =  +1.10      184  |   +2.29   76 |   -1.19 2820 |  +10.60  730 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Jimmie Williams           =  +1.10      137  |   +0.66  888 |   +0.45 1010 |  +11.39  678 |  Ohio St.
 802  Gavin Gores               =  +1.09      126  |   +0.22 1355 |   +0.87  572 |  +11.64  659 |  Wyoming
 803  Isaac Davis               =  +1.09      133  |   +1.06  537 |   +0.03 1565 |   +6.10 1035 |  Utah Valley
 804  Will Garlock              =  +1.09       99  |   +0.28 1279 |   +0.81  620 |  +13.75  531 |  Wisconsin
 805  Garrett Johnson           =  +1.09      169  |   +1.40  344 |   -0.31 2005 |  +10.66  724 |  South Fla.
 806  Barrington Hargress       =  +1.09      232  |   +0.31 1242 |   +0.77  651 |   +2.60 1308 |  Colorado
 807  Gediminas Alisas          =  +1.08      121  |   +1.06  541 |   +0.02 1566 |   +7.81  909 |  SFA
 808  Isaiah Johnson-Arigu      =  +1.08      175  |   +2.36   63 |   -1.27 2867 |   -2.51 1772 |  UNI
 809  Eric Chatfield Jr         =  +1.08       77  |   +0.77  791 |   +0.32 1175 |   -0.46 1579 |  Bryant
 810  Terrance Arceneaux        =  +1.08      122  |   +0.50 1058 |   +0.58  856 |  +17.63  331 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Dax Hall                  =  +1.08      119  |   +1.94  143 |   -0.87 2592 |  +15.80  413 |  New Mexico
 812  Cade Norris               =  +1.08      169  |   +1.12  492 |   -0.04 1640 |   +3.78 1213 |  Samford
 813  Grant Neal                =  +1.07      137  |   +0.45 1105 |   +0.63  802 |   -4.32 1904 |  Bellarmine
 814  Jemai Lake                =  +1.07      100  |   +1.06  545 |   +0.02 1576 |  +21.08  212 |  Oregon St.
 815  Langston Redfield         =  +1.07       61  |   +0.38 1179 |   +0.69  732 |   +7.86  905 |  UC Irvine
 816  Marley Zeller             =  +1.07       73  |   +0.33 1224 |   +0.74  692 |   +4.97 1121 |  Cal St. Fullerton
 817  Jimmy Oladokun Jr.        =  +1.07      170  |   -0.33 1988 |   +1.40  235 |   +4.01 1191 |  Rice
 818  Jack Graham               =  +1.07      176  |   +0.54 1019 |   +0.52  925 |   +4.80 1132 |  Marist
 819  Jaxon Kohler              =  +1.07      186  |   +1.49  306 |   -0.43 2140 |  +12.96  578 |  BYU
 820  Aidan Cammann             =  +1.07      119  |   +0.78  776 |   +0.28 1220 |  +13.03  574 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Gregory Dunson Jr         =  +1.06       74  |   +0.61  943 |   +0.45 1009 |  +10.75  716 |  Colorado St.
 822  Colin Hardrick            =  +1.05      117  |   +0.80  761 |   +0.26 1260 |   +3.81 1210 |  NIU
 823  Cameron Lomax             =  +1.05       72  |   +1.04  563 |   +0.01 1582 |  +18.99  277 |  SMU
 824  Jordan Pyke               =  +1.05      171  |   +0.79  763 |   +0.25 1265 |   +8.85  844 |  Arkansas St.
 825  Imanuel Zorgvol           =  +1.05       82  |   +0.21 1375 |   +0.84  598 |   +2.90 1283 |  Hofstra
 826  Derin Saran               =  +1.05      206  |   +1.83  177 |   -0.79 2526 |   +5.49 1078 |  Richmond
 827  Jonovan Wilkinson         =  +1.05      165  |   +1.39  350 |   -0.34 2035 |   +5.97 1049 |  St. Thomas (MN)
 828  Jaden Alexander           =  +1.05      180  |   +1.63  239 |   -0.59 2321 |   +5.08 1114 |  CSU Bakersfield
 829  Jake Davis                =  +1.05       76  |   -0.76 2467 |   +1.81  115 |   +3.15 1255 |  Cal Poly
 830  Gavin Doty                =  +1.04      188  |   +0.85  703 |   +0.19 1350 |  +12.31  619 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Jayson Petty              =  +1.04      138  |   +0.10 1501 |   +0.94  512 |   -0.27 1556 |  Central Mich.
 832  Ray Cuevas                =  +1.04      138  |   -0.78 2494 |   +1.82  110 |   +3.31 1250 |  Brown
 833  Micah Robinson            =  +1.04      284  |   +1.55  272 |   -0.51 2236 |  +10.44  741 |  TCU
 834  Okku Federiko             =  +1.04      184  |   +0.19 1402 |   +0.85  587 |   +7.23  947 |  Northwestern
 835  Christian Jones           =  +1.04      147  |   +0.26 1302 |   +0.77  648 |  +15.50  426 |  Murray St.
 836  Jake Wahlin               =  +1.04      173  |   +0.76  793 |   +0.27 1241 |  +12.65  594 |  BYU
 837  Lenny Anigbata            =  +1.04      177  |   +1.06  540 |   -0.03 1614 |   +3.25 1252 |  Chattanooga
 838  Xavier Amos               =  +1.04       91  |   +0.06 1537 |   +0.97  494 |  +11.03  697 |  Loyola Chicago
 839  Dwayne Wimbley, Jr.       =  +1.03      157  |   -0.13 1749 |   +1.16  353 |   +8.23  879 |  Massachusetts
 840  Brayden Young             =  +1.03      143  |   -0.69 2385 |   +1.72  135 |   -1.39 1669 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Michael Mora              =  +1.03      137  |   +1.06  534 |   -0.03 1621 |  +10.46  739 |  Wyoming
 842  Ethan Kizer               =  +1.03       88  |   +0.38 1174 |   +0.65  785 |   +8.73  854 |  South Dakota
 843  Christian Martin          =  +1.03       58  |   +0.78  782 |   +0.25 1270 |  +13.77  528 |  Massachusetts
 844  Corneilous Williams       =  +1.03      112  |   +2.12   96 |   -1.09 2764 |   +7.50  928 |  Memphis
 845  Jack Karasinski           =  +1.03      153  |   +1.10  502 |   -0.07 1681 |   +6.99  959 |  Northwestern
 846  Cedric Taylor III         =  +1.03      199  |   -0.03 1648 |   +1.06  426 |   +3.61 1230 |  Howard
 847  Karl Poom                 =  +1.03      101  |   +0.99  593 |   +0.04 1551 |   +2.09 1352 |  North Dakota St.
 848  Trey McKenney             =  +1.03      267  |   +2.04  118 |   -1.01 2708 |   +4.77 1135 |  Michigan
 849  Seydina N'Diaye           =  +1.03      133  |   +0.07 1529 |   +0.95  509 |   +8.05  893 |  FIU
 850  Torey Alston              =  +1.02      179  |   +1.93  148 |   -0.90 2618 |   +6.66  987 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Semetri (TT) Carr         =  +1.02      120  |   +0.83  724 |   +0.19 1347 |  +12.34  617 |  California
 852  Bubz Alvarez              =  +1.02       95  |   -0.44 2108 |   +1.46  213 |  +11.37  681 |  Houston Christian
 853  Jamarion Davis-Fleming    =  +1.02       95  |   -0.65 2335 |   +1.67  149 |  +11.38  680 |  Alabama
 854  Tariq Francis             =  +1.02      185  |   +1.49  308 |   -0.47 2203 |  +12.38  612 |  Rutgers
 855  Rolyns Aligbe             =  +1.02      132  |   -0.23 1883 |   +1.25  301 |  +13.39  555 |  Xavier
 856  Hunter Harding            =  +1.02      103  |   +1.22  438 |   -0.20 1852 |   +1.55 1394 |  Elon
 857  Noah Meeusen              =  +1.02      162  |   +1.09  518 |   -0.07 1675 |  +11.82  651 |  DePaul
 858  Montana Wheeler           =  +1.01      111  |   +0.83  730 |   +0.19 1354 |   +5.75 1064 |  Kansas St.
 859  Logan Duncomb             =  +1.01      188  |   +2.14   95 |   -1.13 2787 |  +14.78  467 |  Notre Dame
 860  Trap Johnson              =  +1.01      186  |   -0.09 1712 |   +1.10  396 |   +4.52 1153 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Michael Zanoni            =  +1.01      257  |   +0.80  756 |   +0.21 1323 |   +0.52 1481 |  Penn
 862  Taj Au-Duke               =  +1.01      230  |   +0.39 1161 |   +0.62  816 |  +12.32  618 |  St. Bonaventure
 863  Trey Pearson              =  +1.01       81  |   -0.30 1953 |   +1.31  276 |  +17.08  351 |  High Point
 864  Acen Jimenez              =  +1.01       82  |   +0.60  961 |   +0.41 1050 |   +9.33  802 |  Dartmouth
 865  George Natsvlishvili      =  +1.01      102  |   +0.25 1326 |   +0.76  669 |   +5.97 1050 |  Winthrop
 866  Arne Osojnik              =  +1.01       75  |   -0.19 1834 |   +1.20  329 |   +2.19 1347 |  Northwestern St.
 867  Jaden Henley              =  +1.00      173  |   -0.32 1974 |   +1.32  269 |  +14.56  479 |  Grand Canyon
 868  Vice Zanki                =  +1.00       89  |   +0.80  759 |   +0.20 1329 |   +4.43 1160 |  La Salle
 869  Miles Rubin               =  +1.00      186  |   +0.14 1455 |   +0.85  585 |  +11.63  661 |  Tennessee
 870  Karim Rtail               =  +1.00      111  |   +1.73  203 |   -0.74 2475 |   +5.04 1118 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Josiah Parker             =  +0.99      141  |   +0.86  696 |   +0.12 1447 |  +10.32  752 |  Georgetown
 872  Aiden Argabright          =  +0.98      202  |   +0.19 1399 |   +0.79  630 |   +5.22 1101 |  Richmond
 873  Martin Carrere            =  +0.98       88  |   +0.62  928 |   +0.36 1109 |  +22.28  176 |  Virginia
 874  Trent Mosquera            =  +0.98      161  |   +0.68  868 |   +0.30 1192 |   +6.92  968 |  Tennessee Tech
 875  Alex Dickeson             =  +0.98      195  |   +0.59  970 |   +0.39 1069 |   +4.10 1188 |  Colorado
 876  Michael Phillips II       =  +0.98       85  |   +0.23 1350 |   +0.75  679 |  +17.94  321 |  Marquette
 877  Austin Maurer             =  +0.97      174  |   -0.46 2130 |   +1.43  223 |   +7.61  921 |  Stanford
 878  Matt Mayock               =  +0.97      142  |   +0.91  661 |   +0.06 1519 |   +3.62 1227 |  American
 879  Caleb Foster              =  +0.97      164  |   +0.45 1100 |   +0.52  932 |   +9.73  784 |  Duke
 880  Tristan Beckford          =  +0.96      172  |   +1.54  279 |   -0.57 2304 |   +5.28 1092 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Braden Pierce             =  +0.96      104  |   -0.21 1852 |   +1.17  348 |   +9.23  813 |  Col. of Charleston
 882  Lazar Djokovic            =  +0.96      202  |   +0.29 1263 |   +0.67  758 |   +6.29 1015 |  VCU
 883  Josh Ahayere              =  +0.96      128  |   +1.14  477 |   -0.17 1816 |   +0.28 1507 |  Colgate
 884  Abou Magassa              =  +0.96      111  |   +0.72  827 |   +0.24 1286 |   -1.76 1704 |  UNC Asheville
 885  Melakih Cunningham        =  +0.96       83  |   +0.85  707 |   +0.11 1470 |   +9.94  770 |  Missouri St.
 886  Jeremy Clayville          =  +0.96       60  |   +0.53 1031 |   +0.43 1024 |   +0.60 1470 |  Le Moyne
 887  CJ Jones                  =  +0.95      194  |   -0.16 1783 |   +1.11  388 |   +8.69  858 |  Pacific
 888  Justin Kirby              =  +0.95      144  |   +0.16 1435 |   +0.79  631 |  +10.63  726 |  Miami (OH)
 889  Dallas Gardner            =  +0.95      268  |   +0.29 1262 |   +0.66  778 |   +1.56 1392 |  Ga. Southern
 890  Dai Dai Ames              =  +0.95      174  |   +0.46 1095 |   +0.49  956 |   +9.90  773 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Del Jones                 =  +0.95       86  |   -0.42 2084 |   +1.37  253 |  +14.82  464 |  Seton Hall
 892  Amon Dörries              =  +0.95      178  |   +1.96  138 |   -1.01 2711 |   +5.83 1059 |  Richmond
 893  Kayvaun Mulready          =  +0.95      249  |   +1.48  311 |   -0.54 2269 |   +9.67  789 |  Georgetown
 894  Ben Bradford              =  +0.94      165  |   +0.68  864 |   +0.26 1255 |   +6.52  998 |  Col. of Charleston
 895  Jay Tyler                 =  +0.94      153  |   +0.18 1416 |   +0.77  657 |   +6.55  996 |  Louisiana Tech
 896  Adriel Nyorha             =  +0.94      239  |   +0.77  788 |   +0.17 1383 |   +8.00  896 |  Pacific
 897  Kole Williams             =  +0.93       71  |   +1.19  456 |   -0.26 1928 |   +0.38 1498 |  Le Moyne
 898  Josh Omojafo              =  +0.93      142  |   +0.93  635 |   -0.00 1592 |  +10.97  703 |  South Fla.
 899  Isaiah Henry              =  +0.93      195  |   +0.97  608 |   -0.04 1641 |   -4.32 1903 |  Queens (NC)
 900  Duke Brennan              =  +0.93       73  |   +0.48 1077 |   +0.45 1005 |  +21.12  210 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Jacob McFarland           =  +0.92       58  |   +0.64  911 |   +0.29 1215 |  +14.55  480 |  Pacific
 902  Buddy Hammer Jr.          =  +0.92      109  |   -0.03 1647 |   +0.96  503 |   +8.80  846 |  Akron
 903  Panagiotis Pagonis        =  +0.92      172  |   +0.67  875 |   +0.25 1277 |   +2.05 1353 |  Drexel
 904  Chandler Jackson          =  +0.92      138  |   +0.87  688 |   +0.05 1542 |   -7.53 2137 |  Milwaukee
 905  Kaden Tate                =  +0.92      146  |   -0.90 2599 |   +1.82  109 |   +0.51 1483 |  North Dakota St.
 906  Sean Jones                =  +0.92      201  |   -0.03 1650 |   +0.95  510 |   +2.40 1331 |  Toledo
 907  Isaiah Sutherland         =  +0.91      117  |   +1.07  523 |   -0.16 1805 |   -2.88 1795 |  Green Bay
 908  Jeremiah Jackson          =  +0.91      209  |   +1.07  525 |   -0.16 1806 |   +3.04 1263 |  Southern Ill.
 909  Jalen Wilson              =  +0.91      101  |   -0.19 1830 |   +1.10  399 |   -0.75 1609 |  UNI
 910  Semaj Stampley            =  +0.90       86  |   +1.70  214 |   -0.80 2533 |  +10.12  761 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Luke Moore                =  +0.90      170  |   +0.24 1338 |   +0.67  765 |   -0.99 1636 |  Central Ark.
 912  Jake Ensminger            =  +0.90      243  |   +0.28 1275 |   +0.62  812 |   +5.59 1072 |  Santa Clara
 913  Thomas Allard             =  +0.90      219  |   +1.03  566 |   -0.14 1763 |  +10.56  733 |  Penn St.
 914  Ethan Sabec               =  +0.90       76  |   +0.12 1475 |   +0.78  640 |   +7.82  908 |  Princeton
 915  Mier Panoam               =  +0.90      221  |   +0.97  613 |   -0.07 1678 |   +4.85 1125 |  UT Arlington
 916  Josiah Cunningham         =  +0.89      106  |   +0.16 1441 |   +0.73  697 |  +12.82  584 |  Columbia
 917  Eli Shetlar               =  +0.89      116  |   +0.11 1485 |   +0.78  638 |   +6.41 1004 |  Drake
 918  Keyshuan Tillery          =  +0.89      225  |   +0.56 1001 |   +0.33 1161 |   +5.29 1090 |  Charlotte
 919  Tamiel Green              =  +0.89       84  |   +1.64  235 |   -0.76 2494 |   -3.21 1821 |  Northern Ariz.
 920  Jaxson Thompson           =  +0.89      200  |   +0.84  722 |   +0.05 1543 |   +2.97 1278 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Jaden Toombs              =  +0.88      205  |   +0.97  610 |   -0.09 1700 |  +12.44  605 |  SMU
 922  Xavier McKinney           =  +0.88       91  |   +1.10  512 |   -0.21 1870 |   +1.64 1387 |  Cleveland St.
 923  Deron Rippey Jr.          =  +0.88       97  |   -0.59 2265 |   +1.47  212 |  +13.74  532 |  Duke
 924  Caleb Embeya              =  +0.88      147  |   +0.95  625 |   -0.07 1683 |   +7.22  949 |  Towson
 925  Kamai Samuels             =  +0.88      141  |   +1.46  316 |   -0.59 2320 |   +8.55  868 |  Tennessee Tech
 926  Brenen Lorient            =  +0.88      163  |   +1.53  286 |   -0.65 2393 |  +10.16  758 |  West Virginia
 927  Andrew Ball               =  +0.88      110  |   +0.55 1015 |   +0.33 1156 |   +6.24 1023 |  Richmond
 928  Jaquay Randolph           =  +0.87      208  |   +0.57  990 |   +0.30 1191 |   -5.39 1973 |  Portland St.
 929  Marcus Johnson            =  +0.87      163  |   +0.63  915 |   +0.24 1283 |  +11.70  656 |  South Carolina
 930  Todd Brogna               =  +0.87      157  |   +0.32 1241 |   +0.55  887 |   -0.75 1610 |  Merrimack


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Alonzo Dodd               =  +0.87      175  |   +1.16  469 |   -0.29 1979 |   -1.44 1673 |  East Texas A&M
 932  Gavin Ripp                =  +0.87      201  |   +0.57  986 |   +0.29 1208 |   +8.33  874 |  Pacific
 933  Alex Lloyd                =  +0.87       66  |   +0.84  721 |   +0.03 1560 |  +18.39  301 |  Florida
 934  Reese Miller              =  +0.86      194  |   -0.28 1933 |   +1.14  368 |  +11.75  654 |  UTEP
 935  Javan Simmons             =  +0.86      174  |   +0.70  852 |   +0.17 1391 |   +4.84 1127 |  Ohio
 936  Alex Steen                =  +0.86      116  |   +0.87  693 |   -0.00 1594 |  +19.33  269 |  Florida St.
 937  Chris Riddle              =  +0.85       86  |   +1.00  590 |   -0.15 1779 |   +2.21 1341 |  Toledo
 938  Davis Fogle               =  +0.85      236  |   +0.70  849 |   +0.15 1410 |   +7.75  913 |  Gonzaga
 939  Ali Assran                =  +0.85       72  |   +0.03 1576 |   +0.83  608 |   +0.18 1518 |  Cal Poly
 940  Nick Allen                =  +0.85       64  |   +0.70  855 |   +0.15 1405 |   +5.42 1084 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Tyler Doyle               =  +0.85      265  |   +0.94  630 |   -0.09 1704 |   -8.02 2173 |  Bellarmine
 942  Filip Petkovski           =  +0.85      155  |   +0.83  726 |   +0.02 1574 |   +4.31 1170 |  UT Martin
 943  Dylan James               =  +0.85      159  |   -0.97 2644 |   +1.81  112 |  +17.31  342 |  George Washington
 944  Vernon Collins Jr.        =  +0.85       81  |   +0.27 1291 |   +0.58  861 |   +1.48 1400 |  UNC Greensboro
 945  Mouhamed Sylla            =  +0.84      126  |   +0.66  891 |   +0.19 1356 |  +10.16  759 |  West Virginia
 946  Jaylen Lawal              =  +0.84      166  |   +0.16 1436 |   +0.68  749 |   +4.82 1129 |  Tulsa
 947  Chase Martin              =  +0.84      133  |   -0.06 1679 |   +0.90  542 |   +1.89 1367 |  Oral Roberts
 948  Hayden Johns              =  +0.84       71  |   +0.61  942 |   +0.23 1300 |   +7.21  950 |  Vermont
 949  Boden Kapke               =  +0.84      120  |   +0.73  821 |   +0.11 1466 |  +19.27  271 |  Nebraska
 950  Madison Durr              =  +0.84      143  |   +0.36 1190 |   +0.47  985 |   -8.37 2211 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Jefferson McLamb          =  +0.83      151  |   -0.16 1793 |   +1.00  477 |   -1.60 1690 |  Charleston So.
 952  Desmond Kent Jr.          =  +0.83      107  |   +0.68  860 |   +0.15 1415 |   -5.45 1980 |  A&M-Corpus Christi
 953  Jackson Sheffield         =  +0.83       62  |   -0.31 1966 |   +1.14  363 |  +25.32  103 |  Vanderbilt
 954  Collin O'Connor           =  +0.82      110  |   +0.66  882 |   +0.16 1396 |   +4.48 1158 |  Stony Brook
 955  Jameel Morris             =  +0.82      121  |   +0.26 1297 |   +0.56  883 |   -7.60 2146 |  Bethune-Cookman
 956  Denton Forsythe           =  +0.82       76  |   +0.17 1418 |   +0.65  787 |  +10.15  760 |  Tulsa
 957  Jeremy Elyzee             =  +0.82      202  |   +1.59  258 |   -0.76 2499 |   +5.22 1100 |  UAB
 958  Bryce Heard               =  +0.82      179  |   -0.15 1777 |   +0.97  496 |   +8.73  853 |  Wichita St.
 959  Elliot Tulip              =  +0.81       67  |   +0.78  775 |   +0.03 1554 |   +5.27 1093 |  Southern Miss.
 960  Camden Heide              =  +0.81      171  |   +0.70  853 |   +0.12 1457 |  +11.50  670 |  South Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Amadou Doumbia            =  +0.81      127  |   +0.20 1389 |   +0.62  817 |   +6.05 1040 |  Arkansas St.
 962  Jean Lafleur              =  +0.81       71  |   +0.11 1487 |   +0.71  721 |   -9.57 2308 |  ULM
 963  Andrew Alekseyenko        =  +0.81      157  |   +0.12 1473 |   +0.69  737 |   -1.75 1703 |  Colgate
 964  Max Green                 =  +0.81      146  |   +0.28 1281 |   +0.53  919 |   +6.25 1020 |  Col. of Charleston
 965  Ayden Johnson             =  +0.80      147  |   +0.47 1087 |   +0.33 1157 |   -0.63 1599 |  Merrimack
 966  Gabriel Landeira          =  +0.80      106  |   +0.51 1040 |   +0.28 1223 |  +12.64  596 |  Georgetown
 967  Caden Symons              =  +0.80      168  |   +0.21 1369 |   +0.59  851 |   -0.45 1578 |  Evansville
 968  Efeosa Oliogu-Elabor      =  +0.80      155  |   -0.35 2002 |   +1.14  366 |  +14.46  489 |  George Mason
 969  Isaiah Sy                 =  +0.79      168  |   -0.82 2538 |   +1.62  169 |   +9.05  830 |  San Diego St.
 970  Jason Fontenet II         =  +0.79      187  |   +0.19 1396 |   +0.60  838 |  +14.35  495 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Ty'Reek Coleman           =  +0.79       81  |   +0.62  934 |   +0.17 1377 |  +22.06  183 |  Iowa
 972  Jay Rodgers               =  +0.79       80  |   +0.12 1478 |   +0.68  753 |  +12.67  592 |  Penn St.
 973  Frankquon Sherman         =  +0.79      134  |   +0.15 1450 |   +0.64  792 |  +11.02  699 |  High Point
 974  B.J. Edwards              =  +0.79      192  |   +0.93  638 |   -0.14 1771 |   +8.49  871 |  Oklahoma
 975  Jack Benter               =  +0.79      184  |   +1.00  586 |   -0.22 1874 |   +9.83  779 |  Purdue
 976  Kruz McClure              =  +0.79      155  |   -0.64 2330 |   +1.43  226 |  +13.17  570 |  DePaul
 977  Andrija Vukovic           =  +0.78       74  |   +1.15  471 |   -0.37 2076 |  +19.34  267 |  George Washington
 978  Brandon Lee               =  +0.78      149  |   +1.03  568 |   -0.25 1922 |   +8.00  895 |  James Madison
 979  Braydon Hawthorne         =  +0.78      105  |   +0.92  647 |   -0.14 1766 |   +7.89  902 |  Kentucky
 980  Blake Nettles             =  +0.78       90  |   +0.24 1343 |   +0.54  904 |   -5.78 2013 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Zach Clemence             =  +0.78      170  |   +1.23  429 |   -0.45 2169 |  +10.79  714 |  Texas A&M
 982  Max Weisbrod              =  +0.78      211  |   +2.55   53 |   -1.78 3051 |   +0.64 1465 |  NIU
 983  Makhan Diouf              =  +0.78      111  |   -0.54 2216 |   +1.32  271 |   -3.57 1846 |  Lindenwood
 984  Ben Oosterbaan            =  +0.78      194  |   -0.32 1972 |   +1.10  398 |   +8.23  880 |  San Francisco
 985  Tre Holloman              =  +0.77      136  |   +1.10  510 |   -0.32 2014 |  +13.52  546 |  Grand Canyon
 986  Drew Scharnowski          =  +0.77       59  |   +0.65  898 |   +0.12 1454 |  +12.01  639 |  Duke
 987  Ernas Valauskas           =  +0.77       79  |   +0.32 1235 |   +0.45 1004 |   +8.13  886 |  Dartmouth
 988  Zaide Lowery              =  +0.77       69  |   -0.38 2041 |   +1.15  357 |  +11.62  662 |  Dayton
 989  Kanaan Carlyle            =  +0.77      192  |   +0.91  657 |   -0.14 1772 |   +5.39 1086 |  Fla. Atlantic
 990  Elmarko Jackson           =  +0.77      249  |   +1.27  406 |   -0.50 2230 |   +8.88  842 |  Georgetown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Curtis Williams Jr.       =  +0.77      160  |   -0.26 1912 |   +1.02  454 |  +11.02  698 |  High Point
 992  Kalu Anya                 =  +0.77      113  |   +0.36 1192 |   +0.41 1045 |  +15.58  422 |  Virginia
 993  Mike James                =  +0.76      215  |   -0.51 2184 |   +1.27  291 |   +9.31  805 |  South Fla.
 994  Tristan Hankins           =  +0.76      222  |   +0.73  817 |   +0.03 1558 |   +4.35 1165 |  UT Arlington
 995  Aaron Hunkin-Claytor      =  +0.76       59  |   +0.17 1423 |   +0.59  846 |  +23.90  138 |  Southern California
 996  Jayden Tyler              =  +0.76      102  |   +0.21 1371 |   +0.54  903 |   +0.00 1532 |  Youngstown St.
 997  Zach Halligan             =  +0.75      130  |   -0.27 1929 |   +1.03  453 |   +7.72  915 |  Akron
 998  Kyrone Alexander          =  +0.75      249  |   -0.08 1696 |   +0.83  605 |   +3.57 1231 |  Boston U.
 999  James Brown               =  +0.75      161  |   +0.57  988 |   +0.18 1368 |   +3.31 1248 |  Howard
1000  Leon Bond III             =  +0.75       65  |   -0.22 1866 |   +0.97  495 |   +7.47  930 |  Iowa St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Iyran Francis Jr.         =  +0.75      137  |   +0.75  809 |   +0.00 1590 |   +8.68  859 |  Louisiana Tech
1002  Skyy Clark                =  +0.75      267  |   +0.83  731 |   -0.07 1682 |  +15.98  403 |  LSU
1003  Amare Bynum               =  +0.75      221  |   +1.20  444 |   -0.45 2179 |   +7.00  958 |  Ohio St.
1004  Jaidyn Coon               =  +0.75       61  |   +0.46 1096 |   +0.30 1200 |  +22.26  178 |  Iowa
1005  Deshaun Jackson Jr.       =  +0.75      157  |   +0.28 1273 |   +0.47  986 |   -0.96 1630 |  South Carolina St.
1006  Chuck Bailey III          =  +0.75      143  |   +0.61  945 |   +0.14 1423 |   -0.36 1567 |  Delaware
1007  Damarien Yates            =  +0.75       76  |   -0.02 1625 |   +0.76  660 |   -1.59 1689 |  North Ala.
1008  Noah Taitz                =  +0.75      109  |   -0.09 1718 |   +0.84  597 |   -6.24 2046 |  Lindenwood
1009  AJ Levine                 =  +0.75       78  |   -0.15 1779 |   +0.90  551 |   +4.10 1189 |  Penn
1010  Samuel Hincapie           =  +0.74      195  |   +0.54 1021 |   +0.20 1327 |   +1.71 1379 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Daniel Jacobsen           =  +0.74      209  |   +0.95  628 |   -0.21 1864 |   +8.93  841 |  Purdue
1012  Jack Janicki              =  +0.74      103  |   +0.47 1081 |   +0.26 1253 |  +13.57  540 |  Wisconsin
1013  Jake Holmes               =  +0.74      100  |   +0.66  886 |   +0.08 1501 |   -0.97 1631 |  UC San Diego
1014  Carlos Medlock Jr.        =  +0.74       87  |   +0.61  940 |   +0.13 1446 |  +15.35  435 |  Michigan St.
1015  Phat Phat Brooks          =  +0.74      178  |   +1.18  460 |   -0.44 2158 |   -2.05 1730 |  Central Mich.
1016  Mohammad Habhab           =  +0.73      148  |   +0.33 1228 |   +0.41 1047 |   +5.14 1108 |  Eastern Mich.
1017  Terry McMorris            =  +0.73      107  |   +0.41 1138 |   +0.32 1170 |  +10.33  751 |  San Diego
1018  Antione West              =  +0.73      194  |   +0.69  857 |   +0.04 1549 |   +8.87  843 |  Purdue
1019  Aidan Rice                =  +0.73      112  |   +0.26 1312 |   +0.47  984 |   +1.76 1374 |  UC Riverside
1020  BJ Plummer                =  +0.73      135  |   -0.67 2365 |   +1.40  238 |   -4.51 1915 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Robert Vaihola            =  +0.73      194  |   +0.47 1085 |   +0.25 1266 |   +8.05  892 |  San Jose St.
1022  Federico Grani            =  +0.72       70  |   +0.16 1442 |   +0.57  874 |  +19.08  274 |  New Mexico
1023  Musa Sagnia               =  +0.72       71  |   +0.23 1347 |   +0.49  962 |  +17.63  330 |  Virginia Tech
1024  Christian King            =  +0.72      145  |   +0.99  597 |   -0.27 1943 |   +2.03 1355 |  Montana St.
1025  Brandon Garrison          =  +0.72      158  |   +1.54  274 |   -0.82 2558 |  +11.15  691 |  Alabama
1026  Conrad Luczynski          =  +0.72      131  |   +0.44 1108 |   +0.27 1243 |   -2.27 1750 |  Central Mich.
1027  Jeremiah Davis            =  +0.72      158  |   +1.74  201 |   -1.03 2724 |   -0.47 1580 |  Montana St.
1028  Maruan Cicic              =  +0.71       71  |   +1.50  302 |   -0.79 2528 |   -2.52 1773 |  Green Bay
1029  Clyde Walters             =  +0.71       91  |   -0.05 1667 |   +0.77  659 |  +12.30  620 |  Providence
1030  Luke Rasmussen            =  +0.71      167  |   -0.05 1668 |   +0.76  664 |   +3.34 1244 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Vincent Neugebauer        =  +0.71      147  |   -0.02 1629 |   +0.73  701 |   +3.52 1234 |  Belmont
1032  Jaden Brown               =  +0.71       85  |   -0.43 2100 |   +1.14  371 |   +6.01 1045 |  Fairfield
1033  Anthony Robinson          =  +0.71      110  |   +0.94  629 |   -0.24 1905 |   +4.27 1174 |  Pepperdine
1034  Dominykas Pleta           =  +0.70      135  |   +0.20 1382 |   +0.50  946 |   +9.15  824 |  Iowa St.
1035  CHRIS.JONES               =  +0.70       70  |   +0.04 1563 |   +0.66  773 |  +11.50  669 |  Georgia St.
1036  LJ Hackman                =  +0.70      145  |   +0.74  815 |   -0.04 1634 |   -0.55 1590 |  Western Ky.
1037  Jaylin Stewart            =  +0.70       82  |   +0.89  672 |   -0.19 1849 |   +4.71 1142 |  SMU
1038  Jason Clarke Jr.          =  +0.70      104  |   +0.74  816 |   -0.04 1633 |   +6.82  976 |  IU Indy
1039  Maxim Logue               =  +0.70       84  |   -0.32 1970 |   +1.02  468 |   +6.10 1033 |  Memphis
1040  Jevon Hill                =  +0.70      141  |   +0.97  611 |   -0.28 1958 |  +10.05  765 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Brant Byers               =  +0.69      170  |   -0.27 1923 |   +0.96  502 |   +8.04  894 |  Penn St.
1042  Josh Gatete               =  +0.69       95  |   +0.88  681 |   -0.19 1837 |   +1.74 1377 |  Air Force
1043  Augusto Cassia            =  +0.69      150  |   -0.97 2650 |   +1.67  150 |  +11.98  641 |  UTEP
1044  Aaron Goldstein           =  +0.69      124  |   +1.02  579 |   -0.33 2020 |   +2.47 1324 |  South Alabama
1045  Malik Reneau              =  +0.69      147  |   +0.63  918 |   +0.06 1525 |  +13.75  530 |  Miami (FL)
1046  Josh Ward                 =  +0.69      140  |   +0.53 1026 |   +0.16 1403 |   -2.23 1748 |  Cal St. Fullerton
1047  Ofri Naveh                =  +0.69      208  |   +0.56  995 |   +0.12 1450 |   +2.20 1346 |  Middle Tenn.
1048  London Praytor            =  +0.69       85  |   -0.01 1621 |   +0.70  728 |   +1.38 1408 |  Montana St.
1049  Drae Vasser               =  +0.69       80  |   +0.29 1267 |   +0.40 1061 |   +3.98 1198 |  Eastern Ky.
1050  TJ Burch                  =  +0.68      140  |   -0.16 1790 |   +0.84  594 |   +4.01 1193 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Wyatt DeGraaf             =  +0.68       67  |   -0.09 1713 |   +0.77  647 |   +7.79  910 |  Brown
1052  Jaden Matingou            =  +0.68      109  |   -0.13 1759 |   +0.82  616 |   +5.13 1110 |  Hawaii
1053  Chandler Watts            =  +0.68       96  |   +0.06 1544 |   +0.63  805 |   +0.53 1480 |  Southern Miss.
1054  Mert Kocagozoglu          =  +0.68       64  |   +1.10  507 |   -0.42 2131 |   -1.10 1640 |  Bucknell
1055  Jaelyn Lee                =  +0.68       74  |   -0.00 1604 |   +0.68  750 |   -8.58 2231 |  Prairie View
1056  Sheridan Sharp            =  +0.67      174  |   -0.76 2466 |   +1.44  222 |   -3.69 1858 |  Nicholls
1057  Jaxson Bell               =  +0.67       57  |   +0.26 1306 |   +0.41 1046 |   +9.91  772 |  Furman
1058  Teagan Moore              =  +0.67      176  |   +0.05 1551 |   +0.62  814 |   -0.66 1603 |  Western Ky.
1059  Fabian Flores             =  +0.67      125  |   -1.18 2799 |   +1.85  101 |  +13.44  551 |  DePaul
1060  Dean Hogans               =  +0.67       85  |   +0.30 1256 |   +0.37 1095 |   +4.17 1179 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Eetu Heinonen             =  +0.66       65  |   -0.26 1914 |   +0.92  528 |  +14.90  460 |  Davidson
1062  Ryan Lafferty             =  +0.66       90  |   +0.56 1004 |   +0.11 1471 |   -0.93 1629 |  Idaho
1063  Oscar Goodman             =  +0.66       65  |   +0.42 1136 |   +0.24 1280 |  +12.62  597 |  Michigan
1064  De'Ante Green             =  +0.66      154  |   +0.61  952 |   +0.05 1535 |   +7.40  935 |  Tennessee Tech
1065  Alex Zakheim              =  +0.66       94  |   +0.97  607 |   -0.32 2008 |   +6.59  992 |  Boston U.
1066  Bo Ogden                  =  +0.66       97  |   +0.33 1227 |   +0.33 1152 |  +21.59  198 |  Texas
1067  Sader Servilus            =  +0.66       64  |   +0.35 1201 |   +0.31 1186 |   +6.76  979 |  Valparaiso
1068  Rashaud Marshall          =  +0.66       88  |   -0.35 2008 |   +1.01  471 |   +2.74 1295 |  Austin Peay
1069  Lazerek Houston           =  +0.65      200  |   +1.44  325 |   -0.79 2527 |   +1.38 1409 |  Washington St.
1070  KC Ibekwe                 =  +0.65      106  |   -0.52 2194 |   +1.17  346 |   -4.17 1893 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Alliou Fall               =  +0.65      126  |   -0.77 2481 |   +1.43  229 |   +5.14 1109 |  Iona
1072  Armon Almuttar            =  +0.65       76  |   +0.08 1513 |   +0.57  873 |   -2.63 1782 |  Northwestern St.
1073  Marqui Worthy             =  +0.65      142  |   +0.81  750 |   -0.16 1797 |   +9.07  829 |  San Diego
1074  Mekhi Lowery              =  +0.65      152  |   -0.06 1682 |   +0.72  712 |   +4.76 1137 |  UIC
1075  Keoni Sacco               =  +0.65       63  |   +1.07  526 |   -0.43 2137 |  +11.46  675 |  Saint Joseph's
1076  Brock Mendoza             =  +0.64       84  |   +0.51 1044 |   +0.13 1437 |   +1.11 1427 |  Central Mich.
1077  Isaiah Barganier          =  +0.64       78  |   -0.06 1680 |   +0.71  719 |   -7.16 2104 |  Alabama St.
1078  Greg Jones                =  +0.64      142  |   +0.59  968 |   +0.05 1538 |   +1.75 1376 |  American
1079  Cole Franklin             =  +0.64      118  |   +0.60  965 |   +0.04 1546 |   +3.81 1211 |  North Texas
1080  Alex Couto                =  +0.64       59  |   -0.03 1642 |   +0.66  771 |   +5.42 1085 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Precious Idiaru           =  +0.63      123  |   +0.90  662 |   -0.27 1947 |   +3.49 1238 |  IU Indy
1082  Bailey Nunn               =  +0.63       83  |   -0.00 1610 |   +0.64  795 |   +0.59 1471 |  Cal St. Fullerton
1083  Jaden Steppe              =  +0.63      127  |   +0.40 1159 |   +0.24 1287 |   +1.04 1438 |  Montana St.
1084  Jacob Dar                 =  +0.63      202  |   +0.45 1102 |   +0.18 1367 |   +2.18 1348 |  Rice
1085  Baron Walker              =  +0.63       61  |   +0.15 1445 |   +0.47  981 |  +13.22  568 |  Butler
1086  Anthony Nimani            =  +0.63      164  |   +0.11 1480 |   +0.51  934 |   +3.03 1264 |  Cornell
1087  Dennis Parker, Jr.        =  +0.63      109  |   +1.42  339 |   -0.79 2531 |   +9.21  816 |  Kansas
1088  Trent Perry               =  +0.63       93  |   +1.64  238 |   -1.01 2710 |  +10.78  715 |  Kansas
1089  Cade Phillips             =  +0.62       65  |   -0.18 1820 |   +0.81  623 |  +26.41   89 |  Texas A&M
1090  Terrence Brown            =  +0.62      192  |   +0.10 1502 |   +0.53  922 |   +8.10  888 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Siebe Ledegen             =  +0.62      163  |   +1.01  583 |   -0.38 2087 |   +5.51 1077 |  Ohio
1092  Tahaad Pettiford          =  +0.62      175  |   +0.93  639 |   -0.31 1996 |   +6.09 1036 |  Auburn
1093  Tai Turnage               =  +0.62      125  |   +0.83  727 |   -0.21 1861 |   +0.44 1490 |  Quinnipiac
1094  Kam Craft                 =  +0.62      201  |   +0.86  697 |   -0.24 1906 |   +9.77  782 |  Georgia Tech
1095  Christian Reeves          =  +0.62       83  |   +1.17  463 |   -0.55 2281 |  +15.08  449 |  Kansas
1096  Jayden Pretty             =  +0.62       93  |   -0.05 1664 |   +0.67  768 |   +0.43 1492 |  South Carolina St.
1097  Josh Bowman               =  +0.61       74  |   +1.02  574 |   -0.41 2116 |   +6.26 1019 |  Chattanooga
1098  Kobi Williams             =  +0.61      151  |   +0.93  643 |   -0.31 2000 |   +3.99 1197 |  Tulsa
1099  DaKari Spear              =  +0.61      103  |   -1.50 2965 |   +2.11   59 |  +18.73  287 |  Texas Tech
1100  Parker Jones              =  +0.61      137  |   +0.99  595 |   -0.38 2083 |   -2.42 1759 |  Colgate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Matt Able                 =  +0.61      182  |   +1.17  465 |   -0.56 2293 |   +8.09  890 |  North Carolina
1102  Ryan Heath                =  +0.61       59  |   +0.52 1038 |   +0.09 1482 |  +12.40  611 |  St. Bonaventure
1103  Jaxson Terry              =  +0.61       58  |   +0.39 1164 |   +0.22 1313 |   +5.52 1075 |  Boston U.
1104  Lance Waddles             =  +0.60      230  |   +1.55  270 |   -0.94 2655 |   -1.71 1699 |  Campbell
1105  Antoine Lorick III        =  +0.60      107  |   +0.22 1365 |   +0.39 1076 |   -1.97 1725 |  Buffalo
1106  Harry Bates               =  +0.60       75  |   -0.58 2256 |   +1.18  340 |   -5.19 1964 |  Denver
1107  Pop Isaacs                =  +0.60      197  |   +0.49 1063 |   +0.11 1472 |   +8.25  878 |  Oklahoma
1108  Isaiah Brown              =  +0.60      101  |   +0.61  939 |   -0.01 1605 |   +9.09  828 |  Florida
1109  Junior County             =  +0.60       97  |   +0.60  957 |   -0.01 1596 |  +10.44  740 |  UConn
1110  Austin Williford          =  +0.60      181  |   -0.60 2282 |   +1.19  332 |   +6.63  988 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Xander Pintelon           =  +0.59      118  |   -0.31 1959 |   +0.90  547 |   +8.12  887 |  Wake Forest
1112  Adrian Shackleton         =  +0.59      133  |   +0.12 1477 |   +0.48  978 |   -1.37 1666 |  Tarleton St.
1113  CJ Luster                 =  +0.59      172  |   +1.04  564 |   -0.44 2161 |   +6.84  972 |  UNCW
1114  Marcis Ponder             =  +0.59      136  |   +0.31 1249 |   +0.28 1221 |  +18.30  306 |  Florida St.
1115  Hamad Mousa               =  +0.59      162  |   +1.57  263 |   -0.98 2685 |   -6.47 2061 |  Cal Poly
1116  Jaen Chatman              =  +0.59       60  |   +0.82  737 |   -0.23 1896 |  +16.76  370 |  Rhode Island
1117  Adlan Elamin              =  +0.59       82  |   +0.34 1210 |   +0.25 1276 |  +10.95  705 |  Cincinnati
1118  Onyx Nnani                =  +0.59      189  |   -0.52 2199 |   +1.11  390 |   -3.87 1876 |  Bryant
1119  Jasai Miles               =  +0.58      191  |   +0.57  987 |   +0.01 1583 |   +6.91  969 |  LMU (CA)
1120  Gabe Weis                 =  +0.57       84  |   +0.76  799 |   -0.18 1831 |   +1.07 1433 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Noah Cleveland            =  +0.57      132  |   +0.04 1568 |   +0.54  912 |   -0.40 1572 |  Illinois St.
1122  Jalyn Collingwood         =  +0.57       90  |   +0.30 1258 |   +0.28 1236 |   +9.01  834 |  Mississippi St.
1123  Elijah Moore              =  +0.57      104  |   +0.93  641 |   -0.36 2065 |   -2.04 1729 |  McNeese
1124  Jeremiah Anderson         =  +0.57      105  |   -0.28 1936 |   +0.85  589 |   +0.01 1531 |  Merrimack
1125  Omaha Biliew              =  +0.57       65  |   +0.71  839 |   -0.15 1780 |  +18.02  319 |  Grand Canyon
1126  Avantae Parker            =  +0.57      158  |   +0.48 1079 |   +0.09 1485 |   -3.36 1833 |  Queens (NC)
1127  RJ Johnson                =  +0.57      200  |   +0.10 1496 |   +0.47  990 |   +6.20 1027 |  Mississippi St.
1128  Chace Holley              =  +0.57      107  |   +0.23 1346 |   +0.33 1146 |   +8.73  852 |  San Diego
1129  Kaden Johnson             =  +0.57      124  |   -0.10 1725 |   +0.66  772 |   +2.59 1309 |  Eastern Mich.
1130  Kiyan Anthony             =  +0.57      161  |   +0.39 1162 |   +0.17 1379 |   +6.91  970 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Vuk Boskovic              =  +0.57      156  |   -0.47 2150 |   +1.04  445 |   -9.96 2334 |  Bethune-Cookman
1132  Kaia Isaac                =  +0.57      113  |   -0.16 1795 |   +0.73  702 |   +1.73 1378 |  Portland
1133  ROBBIE.AVILA              =  +0.56       70  |   +0.90  663 |   -0.34 2031 |   +2.90 1281 |  TCU
1134  Terrence Hill Jr.         =  +0.56      206  |   -0.98 2651 |   +1.54  183 |   +9.68  788 |  Tennessee
1135  Chris Mubiru              =  +0.56      103  |   +0.40 1155 |   +0.16 1393 |   +8.17  883 |  Houston Christian
1136  Brayden Boe               =  +0.56       85  |   +0.20 1383 |   +0.36 1101 |  +21.87  188 |  Utah St.
1137  Colin White               =  +0.56       92  |   +0.22 1362 |   +0.35 1126 |   +6.58  994 |  Akron
1138  Malik Shackleford         =  +0.56       74  |   +0.38 1180 |   +0.18 1360 |   -9.18 2279 |  Coppin St.
1139  Erik Makke                =  +0.56      133  |   +0.98  600 |   -0.42 2136 |   +4.77 1136 |  SFA
1140  Fawaz "Tacko" Ifaola      =  +0.56       89  |   +0.78  781 |   -0.22 1880 |   +8.66  860 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Erich Harding             =  +0.56      122  |   -0.44 2106 |   +1.00  480 |   +3.31 1249 |  Marshall
1142  Yoav Berman               =  +0.55      184  |   +0.92  650 |   -0.36 2071 |   +3.42 1242 |  Duquesne
1143  Peteris Pinnis            =  +0.55       84  |   -0.03 1649 |   +0.59  850 |  +17.06  353 |  Oregon St.
1144  Alexander Leeth           =  +0.55       98  |   -0.26 1916 |   +0.81  618 |   +1.63 1389 |  Rice
1145  Colben Landrew            =  +0.55      160  |   +0.27 1290 |   +0.28 1222 |   +5.87 1057 |  UConn
1146  Michael Parrotta          =  +0.55       71  |   +0.21 1374 |   +0.34 1135 |   +5.15 1107 |  Quinnipiac
1147  Jovan Milicevic           =  +0.55      201  |   -0.51 2182 |   +1.05  435 |   +8.96  839 |  Xavier
1148  Dusan Makitan             =  +0.54      195  |   +1.25  419 |   -0.71 2445 |   +4.74 1140 |  Ohio
1149  Julian Bowie              =  +0.54       98  |   +0.96  619 |   -0.41 2125 |   +7.47  931 |  Boise St.
1150  Myles Blackley            =  +0.54      174  |   -1.12 2752 |   +1.66  152 |   +0.23 1513 |  New Hampshire


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Malachi Palmer            =  +0.54       59  |   -0.21 1850 |   +0.75  680 |  +18.84  286 |  Minnesota
1152  Dominykas Daubaris        =  +0.54       67  |   +0.37 1187 |   +0.17 1380 |  +15.11  446 |  California
1153  KaiMani Murdock           =  +0.54       97  |   -0.54 2217 |   +1.08  406 |   -1.18 1652 |  Lafayette
1154  Kris Parker               =  +0.54      107  |   -0.63 2312 |   +1.16  352 |   +5.71 1068 |  Kennesaw St.
1155  Dallas Thomas             =  +0.54      157  |   +0.81  751 |   -0.27 1953 |   +5.46 1082 |  Clemson
1156  Mitchell Taylor           =  +0.53       86  |   -0.37 2026 |   +0.90  543 |   +2.37 1333 |  South Carolina St.
1157  Isaiah Walter             =  +0.53      145  |   +0.11 1479 |   +0.42 1040 |   +5.23 1098 |  UMass Lowell
1158  Chase Walker              =  +0.53      113  |   +1.79  190 |   -1.26 2863 |   +0.70 1459 |  Illinois St.
1159  Matthieu Biembongo        =  +0.53       74  |   -1.18 2798 |   +1.71  138 |   -0.80 1616 |  Western Ill.
1160  Rashaad Davis             =  +0.52      178  |   +0.71  838 |   -0.19 1841 |   -9.50 2300 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Kylan Howze               =  +0.52      136  |   -0.10 1721 |   +0.62  813 |   +5.92 1053 |  Old Dominion
1162  Ne'quan Brown             =  +0.52      114  |   +0.44 1121 |   +0.09 1490 |   -3.81 1870 |  Green Bay
1163  Finley Bizjack            =  +0.52      180  |   +0.79  768 |   -0.27 1941 |   +8.62  862 |  West Virginia
1164  Alonzo Clawson-Smith      =  +0.52      120  |   +0.61  951 |   -0.09 1697 |   -3.31 1827 |  Southeast Mo. St.
1165  Krisnan-Cole Ioane        =  +0.52       71  |   -0.15 1773 |   +0.66  770 |   -5.64 2004 |  UIW
1166  Jordan Smith Jr           =  +0.52      172  |   +0.88  680 |   -0.36 2075 |   +6.69  982 |  Arkansas
1167  Daniel Ogunyemi           =  +0.51      203  |   +0.67  877 |   -0.16 1800 |   -2.83 1792 |  Yale
1168  Boogie Fland              =  +0.51      121  |   +0.31 1243 |   +0.20 1340 |   +3.94 1203 |  Florida
1169  Andrew Osasuyi            =  +0.51       83  |   -0.25 1895 |   +0.75  677 |   +9.21  817 |  Georgia
1170  Baye Fall                 =  +0.51       87  |   +0.30 1253 |   +0.21 1325 |   +6.93  966 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Maximo Adams              =  +0.51      165  |   -0.08 1697 |   +0.58  853 |   +9.01  833 |  North Carolina
1172  Zander Carter             =  +0.50      221  |   +0.57  992 |   -0.06 1670 |   +2.84 1286 |  Liberty
1173  Eric Acker                =  +0.50      244  |   +0.03 1577 |   +0.48  974 |   -7.04 2097 |  Northern Ky.
1174  Elidjah Savane            =  +0.50      168  |   -0.48 2153 |   +0.98  485 |   +2.16 1349 |  Ga. Southern
1175  Tajuan Simpkins           =  +0.50      157  |   +1.22  435 |   -0.72 2461 |   +7.27  942 |  Mississippi St.
1176  Derrion Reid              =  +0.50      189  |   +0.31 1246 |   +0.19 1353 |   +9.12  825 |  Oklahoma
1177  Cayden Vasko              =  +0.50       61  |   +0.27 1292 |   +0.23 1302 |  +11.88  648 |  UCF
1178  LeJuan Watts              =  +0.49      162  |   +1.02  576 |   -0.53 2258 |   +6.76  978 |  Washington
1179  Almar Atlason             =  +0.49      146  |   +0.36 1194 |   +0.14 1426 |   +7.90  900 |  Miami (OH)
1180  Joson Sanon               =  +0.49      130  |   +0.81  753 |   -0.31 2004 |   +9.67  790 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Will Mortimore            =  +0.49       76  |   +0.64  914 |   -0.14 1775 |   +6.16 1031 |  Col. of Charleston
1182  Jaylen Smith              =  +0.49      197  |   +0.45 1099 |   +0.04 1547 |   -0.06 1545 |  Kansas City
1183  Kany Musungay Tchanda     =  +0.49      125  |   +1.05  549 |   -0.56 2295 |   -3.07 1808 |  Longwood
1184  Bryce Cofield             =  +0.49      160  |   +0.71  842 |   -0.22 1881 |   +3.28 1251 |  CSU Bakersfield
1185  David Fuchs               =  +0.48      138  |   +0.43 1124 |   +0.05 1540 |   +5.77 1063 |  Clemson
1186  Taj Manning               =  +0.48      105  |   -0.07 1685 |   +0.55  891 |  +10.68  719 |  Iowa St.
1187  Ousseynou Sambe           =  +0.48       94  |   -0.20 1836 |   +0.67  757 |   +2.69 1302 |  UT Martin
1188  Cauã Pacheco              =  +0.48      160  |   -0.04 1655 |   +0.52  929 |   -0.97 1632 |  Troy
1189  Ryan Beasley              =  +0.47      204  |   +0.72  825 |   -0.25 1921 |   +6.22 1025 |  Washington
1190  Massamba Diop             =  +0.47      155  |   +0.57  989 |   -0.10 1713 |   +9.27  809 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Damari Wheeler-Thomas     =  +0.47      206  |   +0.96  618 |   -0.49 2216 |   +7.45  932 |  Boise St.
1192  Louie Semona              =  +0.47       72  |   +0.92  648 |   -0.44 2168 |   +2.53 1314 |  Illinois St.
1193  Isaiah Malone             =  +0.47      159  |   +0.96  616 |   -0.49 2220 |   +3.11 1259 |  UCF
1194  Joe Hurlburt              =  +0.47      127  |   +0.17 1424 |   +0.30 1190 |   +2.82 1287 |  The Citadel
1195  Tyler Mason               =  +0.47      116  |   -0.03 1639 |   +0.50  952 |   -7.25 2109 |  N.C. Central
1196  Diego Garavaglia          =  +0.47       80  |   +0.70  850 |   -0.23 1895 |  +14.08  513 |  Rutgers
1197  Christophe Pare           =  +0.47       74  |   -0.20 1838 |   +0.67  764 |   -6.96 2090 |  UIW
1198  Hudson Mayes              =  +0.47      153  |   +1.66  227 |   -1.19 2818 |  +10.85  709 |  New Mexico
1199  Sayon Keita               =  +0.47      137  |   +1.02  577 |   -0.55 2284 |   +7.23  948 |  North Carolina
1200  TJ Power                  =  +0.47      260  |   -0.03 1644 |   +0.50  951 |   -1.39 1670 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Carter Hopoi              =  +0.47      151  |   +0.06 1540 |   +0.40 1054 |   +4.31 1169 |  Valparaiso
1202  Kris Keinys               =  +0.47       88  |   +0.26 1315 |   +0.21 1319 |   +7.31  940 |  Houston Christian
1203  Jacob Patrick             =  +0.47       62  |   +0.79  764 |   -0.33 2016 |  +12.42  608 |  SMU
1204  Dominic Pangonis          =  +0.46      111  |   +0.71  845 |   -0.24 1909 |  +11.57  664 |  Wright St.
1205  Kanye Clary               =  +0.46       89  |   +0.08 1514 |   +0.38 1081 |   +3.50 1236 |  Oklahoma St.
1206  Anthony Isaac Jr.         =  +0.46      116  |   -0.09 1706 |   +0.55  898 |   +0.00 1533 |  Purdue Fort Wayne
1207  Elijah Parker             =  +0.46       71  |   +0.16 1431 |   +0.30 1199 |   +0.12 1520 |  Central Conn. St.
1208  Elijah Mahi               =  +0.46      171  |   +0.99  592 |   -0.53 2268 |   +4.77 1134 |  Santa Clara
1209  Trevon Lewis              =  +0.46       62  |   -0.07 1694 |   +0.53  915 |  -12.87 2510 |  Texas Southern
1210  Foday Sheriff             =  +0.46      107  |   +1.76  197 |   -1.30 2881 |   -5.87 2020 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Harris Reynolds           =  +0.46       66  |   -0.07 1684 |   +0.52  927 |   +7.95  897 |  Clemson
1212  Blake Forrest             =  +0.46      121  |   -0.02 1633 |   +0.48  973 |   -2.18 1742 |  Colgate
1213  Evan Boisdur              =  +0.46      142  |   +0.58  976 |   -0.13 1755 |   -2.38 1756 |  Abilene Christian
1214  Roor Akhuar               =  +0.45      113  |   -0.59 2264 |   +1.04  444 |   +6.66  984 |  Fordham
1215  Kameron Foman             =  +0.45      150  |   +0.97  615 |   -0.51 2242 |   -7.34 2117 |  Chicago St.
1216  Colton Watson             =  +0.45       62  |   -0.18 1814 |   +0.63  799 |   -0.01 1537 |  Lehigh
1217  Jackson Rasmussen         =  +0.45       70  |   +0.49 1071 |   -0.03 1623 |  +18.45  298 |  Oregon St.
1218  Sam Walters               =  +0.45      126  |   +0.68  866 |   -0.23 1894 |   -1.55 1681 |  Troy
1219  Ronald Jessamy            =  +0.45       87  |   +0.41 1141 |   +0.04 1548 |  +16.56  378 |  Texas St.
1220  Boden Williams            =  +0.45      212  |   +0.54 1023 |   -0.09 1702 |   -3.25 1823 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Alex Charlotin            =  +0.45       75  |   -0.43 2092 |   +0.87  568 |   +1.04 1436 |  Marshall
1222  TJ Robinson               =  +0.45      118  |   -0.57 2246 |   +1.02  464 |   -2.37 1755 |  Longwood
1223  Nigel James Jr.           =  +0.45      203  |   -1.74 3042 |   +2.19   43 |   +8.06  891 |  Marquette
1224  Keelan Steele             =  +0.45       65  |   +0.72  826 |   -0.28 1960 |   +1.13 1425 |  Mercer
1225  Douglas Langford          =  +0.45      117  |   -0.18 1811 |   +0.62  809 |   +9.88  775 |  Columbia
1226  Shane Blakeney            =  +0.45      107  |   +0.40 1160 |   +0.05 1539 |  +13.68  535 |  South Carolina
1227  Pearson Carmichael        =  +0.44      140  |   +0.38 1173 |   +0.06 1523 |   +7.33  939 |  Boise St.
1228  EJ Walker                 =  +0.44      122  |   +0.23 1345 |   +0.21 1324 |   -0.33 1563 |  Western Ky.
1229  Jorke Aav                 =  +0.44       91  |   -0.43 2089 |   +0.87  575 |   -1.73 1700 |  Longwood
1230  Efe Demirel               =  +0.44      116  |   -0.05 1660 |   +0.49  967 |  +12.41  609 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Marcus Eaves              =  +0.44       98  |   +1.14  472 |   -0.70 2442 |   -2.60 1780 |  Southeast Mo. St.
1232  Chike Ndefo               =  +0.43      103  |   -1.98 3088 |   +2.41   27 |   +7.84  906 |  Towson
1233  Braylon Wenger            =  +0.43      227  |   -0.07 1692 |   +0.50  948 |   +4.91 1124 |  Louisiana Tech
1234  Max Majerle               =  +0.43      125  |   +1.76  198 |   -1.32 2893 |   -8.15 2185 |  Northern Ariz.
1235  Cam Miles                 =  +0.43      217  |   +0.72  833 |   -0.29 1974 |   +1.86 1368 |  UNLV
1236  Terrell Wright            =  +0.43       84  |   +0.26 1299 |   +0.17 1392 |   -0.14 1548 |  UTRGV
1237  Karter Knox               =  +0.43      167  |   +0.76  801 |   -0.33 2019 |   +6.11 1032 |  Louisville
1238  Grant Randall             =  +0.43      190  |   +0.86  699 |   -0.43 2153 |   +4.95 1122 |  Dayton
1239  Izaiah Pasha              =  +0.43      139  |   +0.25 1325 |   +0.18 1371 |   +5.20 1104 |  Duquesne
1240  Khaman Maker              =  +0.42      105  |   -0.73 2429 |   +1.15  356 |   +5.18 1106 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Augustus Gerhart          =  +0.42      133  |   -0.00 1607 |   +0.42 1032 |   -0.59 1592 |  Penn
1242  Alex Cotton               =  +0.42      155  |   -0.54 2218 |   +0.97  500 |   +1.56 1393 |  Howard
1243  Aliou Maiga               =  +0.42       73  |   +0.26 1308 |   +0.16 1394 |   +8.15  885 |  Arkansas St.
1244  Alon Michaeli             =  +0.42      101  |   -0.39 2046 |   +0.81  622 |   +3.95 1202 |  Saint Louis
1245  Rob Dockery               =  +0.42      142  |   -0.05 1663 |   +0.47  988 |   +4.21 1177 |  La Salle
1246  Jaion Pitt                =  +0.42      205  |   +0.34 1218 |   +0.08 1500 |   +6.71  980 |  Pacific
1247  Cian Medley               =  +0.41      242  |   -0.73 2430 |   +1.14  362 |   +4.13 1185 |  East Carolina
1248  Saliou Niang              =  +0.41      209  |   +0.51 1041 |   -0.10 1722 |  +14.93  457 |  LSU
1249  Justus McNair             =  +0.41      127  |   +0.24 1335 |   +0.17 1381 |   +2.99 1272 |  Valparaiso
1250  AT Manyuon                =  +0.41       99  |   -0.42 2082 |   +0.82  613 |  -10.09 2339 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Isaiah Howard             =  +0.40      168  |   +0.60  954 |   -0.20 1857 |   -3.36 1832 |  Grambling
1252  Isaiah Williams           =  +0.40      111  |   -0.17 1801 |   +0.57  872 |   +7.13  953 |  Wright St.
1253  Gabriel Ferreira          =  +0.40      110  |   -0.84 2563 |   +1.25  306 |   -4.84 1938 |  Radford
1254  Ty Robinson               =  +0.40      149  |   +0.27 1289 |   +0.13 1436 |   -2.67 1785 |  Central Ark.
1255  Markus Maxwell-Grimes     =  +0.40       84  |   +0.63  921 |   -0.23 1898 |   -2.98 1802 |  Mercyhurst
1256  RJ Jones                  =  +0.39       78  |   +0.16 1432 |   +0.23 1293 |   +2.20 1345 |  Washington St.
1257  Rashad King               =  +0.39      288  |   +0.48 1076 |   -0.09 1703 |   -5.07 1953 |  Northeastern
1258  Evan Sterck               =  +0.39      120  |   -0.08 1695 |   +0.47  989 |   -7.68 2154 |  Jacksonville
1259  Kaan Onat                 =  +0.39      143  |   +0.04 1566 |   +0.36 1114 |   +2.86 1285 |  UT Martin
1260  Dillon Watt               =  +0.39      154  |   +0.49 1067 |   -0.10 1719 |   -3.83 1874 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Arrinten Page             =  +0.39      117  |   -0.22 1864 |   +0.61  826 |   +5.19 1105 |  Providence
1262  BJ Ward                   =  +0.39      192  |   +0.21 1373 |   +0.18 1366 |   -1.62 1694 |  ETSU
1263  Brady MacAdams            =  +0.39       78  |   -0.04 1659 |   +0.43 1022 |   +4.60 1148 |  Marist
1264  Tristan Burth             =  +0.39      128  |   -0.79 2497 |   +1.17  345 |   -1.98 1726 |  New Haven
1265  Jed Miller                =  +0.39      149  |   +0.33 1230 |   +0.06 1520 |   -1.07 1638 |  Montana St.
1266  Matija Samar              =  +0.39      121  |   +0.52 1035 |   -0.13 1759 |   +2.97 1276 |  Kansas City
1267  Johan Munch               =  +0.38      123  |   +0.08 1525 |   +0.31 1183 |   +9.21  818 |  SMU
1268  Davian Williams           =  +0.38      113  |   -0.11 1740 |   +0.50  950 |  -10.28 2352 |  Prairie View
1269  Jibbe Sicking             =  +0.38      158  |   -0.36 2017 |   +0.74  691 |   +1.28 1415 |  Kansas City
1270  Jayden Jones              =  +0.38       93  |   +0.01 1593 |   +0.37 1098 |   -9.89 2332 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Macon Emory               =  +0.38      122  |   -0.01 1614 |   +0.38 1077 |   +4.56 1152 |  Tulsa
1272  Benny Gealer              =  +0.38      156  |   +0.22 1361 |   +0.16 1399 |   +2.81 1290 |  UIC
1273  Kordel Jefferson          =  +0.37       57  |   +0.00 1600 |   +0.37 1091 |  +13.78  527 |  Houston
1274  Yvens Paul                =  +0.37       76  |   -0.32 1967 |   +0.69  738 |   +0.53 1479 |  Eastern Ky.
1275  Jeff Nwankwo              =  +0.37      195  |   +0.04 1569 |   +0.34 1140 |   -3.28 1825 |  Youngstown St.
1276  Xavier Brown              =  +0.37       67  |   +0.10 1493 |   +0.27 1248 |   +7.24  945 |  UNCW
1277  Jasiah Jervis             =  +0.37      181  |   -0.34 1997 |   +0.71  717 |  +11.29  684 |  Michigan St.
1278  Kenyon DeMuynck           =  +0.37      153  |   +0.25 1331 |   +0.12 1451 |   -8.94 2266 |  Idaho St.
1279  Tristian Ford             =  +0.37      209  |   +1.19  452 |   -0.82 2562 |   +4.20 1178 |  Dayton
1280  Donovan Williams Jr.      =  +0.36       89  |   +1.07  530 |   -0.71 2447 |  +10.83  711 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Rylie Marshall            =  +0.36       82  |   -0.22 1861 |   +0.58  858 |   -2.44 1764 |  Central Ark.
1282  Jordan Clayton            =  +0.36      155  |   +0.22 1366 |   +0.15 1417 |   +4.65 1145 |  Massachusetts
1283  Tahlan Pettway            =  +0.36      195  |   +1.83  178 |   -1.47 2950 |   +6.16 1030 |  UNCW
1284  Khani Rooths              =  +0.36      156  |   +0.06 1541 |   +0.30 1198 |   +7.56  924 |  Oklahoma
1285  Cam Scott                 =  +0.36      210  |   +1.65  230 |   -1.29 2874 |   -0.03 1541 |  Temple
1286  Bryce Slay                =  +0.36      231  |   -0.08 1702 |   +0.44 1017 |   +3.64 1224 |  Marshall
1287  Trey Miller               =  +0.36      102  |   -0.06 1678 |   +0.42 1036 |   -6.59 2067 |  Alabama St.
1288  Bilal Abdur-Rahman        =  +0.36      102  |   -0.36 2016 |   +0.71  716 |   +2.74 1294 |  Alabama A&M
1289  Matai Baptiste            =  +0.36      129  |   +0.40 1150 |   -0.05 1643 |   +4.00 1194 |  Boston U.
1290  Adam Harakow              =  +0.36      120  |   -0.57 2245 |   +0.92  525 |   +6.68  983 |  Western Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Tyler Lundblade           =  +0.36      161  |   -1.18 2796 |   +1.54  184 |  +11.01  701 |  Tennessee
1292  Mikah Ballew              =  +0.35      134  |   +0.59  971 |   -0.23 1901 |   -4.13 1891 |  CSUN
1293  Harrison Beauchamp        =  +0.35       99  |   +0.89  670 |   -0.54 2271 |   -5.53 1993 |  Central Ark.
1294  Deke Cooper Jr            =  +0.35       67  |   +0.17 1421 |   +0.18 1364 |   +0.70 1460 |  Army West Point
1295  Luke Winkel               =  +0.35      171  |   +0.20 1384 |   +0.15 1412 |   +1.21 1418 |  North Dakota
1296  Mikehi Williams           =  +0.34      120  |   +0.07 1534 |   +0.28 1235 |   +2.15 1350 |  Cornell
1297  Emondrek Erkins-Ford      =  +0.34      122  |   +0.40 1153 |   -0.06 1664 |   -1.01 1637 |  Western Ky.
1298  Tiernan Stynes            =  +0.34       99  |   +0.60  956 |   -0.27 1939 |   -4.18 1894 |  Cal St. Fullerton
1299  Rory Hawke                =  +0.34       92  |   +1.10  506 |   -0.76 2498 |  +13.42  553 |  Saint Mary's (CA)
1300  Preston Fowler            =  +0.33      170  |   +0.78  771 |   -0.45 2177 |   +5.92 1054 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Jaden Johnson             =  +0.33      163  |   +1.90  154 |   -1.56 2994 |   -0.84 1620 |  La Salle
1302  Cam McDaniels             =  +0.33      140  |   -0.02 1634 |   +0.35 1119 |  +13.77  529 |  UTEP
1303  Kaden Magwood             =  +0.33       73  |   -0.25 1910 |   +0.58  855 |   +8.75  849 |  Murray St.
1304  Milan Momcilovic          =  +0.33      231  |   +0.71  841 |   -0.39 2090 |   +2.77 1292 |  Kentucky
1305  Josiah Johnson            =  +0.33      106  |   -0.75 2453 |   +1.08  411 |   -0.37 1568 |  UC Irvine
1306  LJ Smith                  =  +0.33      123  |   +0.25 1323 |   +0.08 1507 |   +8.53  869 |  Ohio St.
1307  Jadis Jones               =  +0.33       91  |   -0.34 1991 |   +0.66  774 |  +10.67  721 |  Southern California
1308  Kyle Jorgensen            =  +0.32      194  |   +0.30 1257 |   +0.03 1564 |   +1.81 1372 |  Colorado St.
1309  Christopher Parker        =  +0.32       96  |   -0.76 2459 |   +1.08  412 |   -2.51 1771 |  South Carolina St.
1310  Caden Pierce              =  +0.32      167  |   -0.29 1944 |   +0.61  824 |   +6.66  985 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Mynor Strong              =  +0.32      215  |   -0.09 1703 |   +0.41 1053 |   +0.05 1526 |  Toledo
1312  Ponce James               =  +0.32      141  |   -0.74 2441 |   +1.05  433 |   +0.85 1446 |  N.C. A&T
1313  Josiah Moore              =  +0.32      148  |   -0.02 1624 |   +0.33 1149 |   -1.79 1708 |  Tulane
1314  Al Amadou                 =  +0.32       69  |   +0.91  655 |   -0.60 2331 |   -9.32 2287 |  Milwaukee
1315  Josh Ojianwuna            =  +0.32       84  |   +0.66  881 |   -0.35 2045 |   +8.50  870 |  Ohio St.
1316  Kyle Evans                =  +0.32      123  |   -0.27 1932 |   +0.59  848 |  +11.80  652 |  NC State
1317  Luke Gray                 =  +0.31      170  |   +0.22 1354 |   +0.09 1483 |   -2.96 1801 |  Oral Roberts
1318  Bo Aldridge               =  +0.31      152  |   +0.59  972 |   -0.27 1951 |   -4.01 1883 |  East Texas A&M
1319  Evan Chatman              =  +0.31      133  |   -1.39 2916 |   +1.71  139 |  +10.68  720 |  Baylor
1320  Jhett Carter              =  +0.31      106  |   +1.43  330 |   -1.12 2782 |   +1.04 1437 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Brad Longcor III          =  +0.31      202  |   +0.44 1122 |   -0.13 1749 |   +4.39 1163 |  Santa Clara
1322  Myles Rigsby              =  +0.31      185  |   -0.91 2602 |   +1.22  315 |   +2.82 1288 |  Tulsa
1323  Ace Buckner               =  +0.31      251  |   +1.67  225 |   -1.36 2910 |   +3.90 1206 |  Clemson
1324  Petar Majstorovic         =  +0.31      143  |   +0.82  739 |   -0.51 2240 |   +0.69 1461 |  Pepperdine
1325  Bryce Quinet              =  +0.31      219  |   +0.38 1178 |   -0.07 1679 |   -2.52 1775 |  Evansville
1326  Angelo Brizzi             =  +0.30       59  |   -0.21 1855 |   +0.52  933 |  +12.99  576 |  North Carolina
1327  Jackson Crawford          =  +0.30      197  |   +0.23 1353 |   +0.08 1505 |   -1.74 1701 |  Charleston So.
1328  Jahki Gupton              =  +0.30       84  |   +1.84  174 |   -1.54 2984 |   -8.03 2174 |  Norfolk St.
1329  Daemon Ely                =  +0.30       62  |   +0.17 1420 |   +0.13 1434 |   +2.97 1275 |  North Dakota
1330  Shey Eberwein             =  +0.30      110  |   +0.55 1011 |   -0.25 1919 |   +2.31 1337 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Damarion Bonds            =  +0.30      122  |   +0.40 1147 |   -0.10 1726 |   -8.52 2225 |  Alabama St.
1332  Caden Bell                =  +0.30       96  |   -0.19 1829 |   +0.49  965 |   -2.11 1736 |  UTRGV
1333  Cam Thrower               =  +0.30      113  |   +0.65  902 |   -0.35 2046 |   -1.86 1718 |  Elon
1334  Cole Certa                =  +0.30      242  |   +0.73  819 |   -0.43 2147 |   +4.14 1184 |  Clemson
1335  Alex Egbuonu              =  +0.30       79  |   +0.32 1234 |   -0.03 1613 |  +11.49  671 |  Marquette
1336  Malachi Johnson           =  +0.30      166  |   -0.39 2049 |   +0.69  743 |   -8.68 2238 |  Idaho St.
1337  Jayden Dawson             =  +0.30      154  |   +0.05 1554 |   +0.25 1274 |   +4.14 1183 |  Loyola Chicago
1338  Vladimir Khryapa          =  +0.29       64  |   -0.04 1652 |   +0.33 1153 |   +2.51 1318 |  UT Martin
1339  Josh Lowe                 =  +0.29      111  |   +0.07 1532 |   +0.22 1307 |   -1.83 1714 |  Eastern Ky.
1340  Malachi Richmond          =  +0.29       96  |   +0.09 1506 |   +0.20 1333 |   -8.33 2203 |  Eastern Wash.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Alex Atkinson             =  +0.29      120  |   -1.35 2891 |   +1.64  157 |   +5.46 1081 |  Towson
1342  Abdramane Siby            =  +0.29       90  |   +0.63  917 |   -0.34 2036 |  +10.80  713 |  Syracuse
1343  Jackson Hicke             =  +0.29      229  |   -0.78 2486 |   +1.06  425 |   +0.35 1499 |  Princeton
1344  Christian Williams        =  +0.29      122  |   +0.57  994 |   -0.28 1965 |   -3.60 1848 |  Cal St. Fullerton
1345  Camden Cerese             =  +0.28       62  |   -0.54 2214 |   +0.83  609 |   -0.03 1542 |  Southern Miss.
1346  Oliver Kanden             =  +0.28       92  |   +1.23  427 |   -0.95 2661 |   -0.09 1547 |  Pepperdine
1347  Marvin McGhee IV          =  +0.28      101  |   +1.28  400 |   -1.00 2703 |  +11.14  692 |  UC Santa Barbara
1348  Sammie Yeanay             =  +0.27      128  |   +0.06 1545 |   +0.22 1314 |   +9.30  806 |  California
1349  Mantas Kocanas            =  +0.27      100  |   +0.40 1148 |   -0.13 1758 |   +5.98 1048 |  California
1350  Jayden Fort               =  +0.27       63  |   +1.42  335 |   -1.16 2802 |   +2.90 1282 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Cade Kelderman            =  +0.26      224  |   -0.02 1628 |   +0.28 1226 |   +0.57 1473 |  South Dakota
1352  Josiah Sanders            =  +0.26      197  |   -0.76 2464 |   +1.02  461 |   +1.23 1417 |  Colorado
1353  Milhan Charles            =  +0.26       94  |   +0.28 1282 |   -0.02 1606 |   +5.12 1112 |  Fla. Atlantic
1354  Mike Williams III         =  +0.26       77  |   -0.42 2086 |   +0.68  747 |   +1.04 1440 |  Tulsa
1355  Shaun Wysocki             =  +0.26      154  |   +0.19 1406 |   +0.07 1510 |   -8.30 2200 |  Denver
1356  Kai Rogers                =  +0.26       95  |   +0.13 1468 |   +0.13 1435 |   +6.60  990 |  Oklahoma
1357  Benjamin Thornbrue        =  +0.26      137  |   -0.37 2030 |   +0.63  798 |   -1.18 1650 |  Bradley
1358  Cal Liston                =  +0.26       76  |   -0.07 1691 |   +0.33 1160 |   +3.69 1220 |  VMI
1359  Peyton Smith              =  +0.26      116  |   -0.72 2412 |   +0.97  492 |   +2.68 1303 |  Fairfield
1360  Afan Trnka                =  +0.26      167  |   -0.22 1860 |   +0.47  982 |   -8.41 2215 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Nils Cooper               =  +0.26      116  |   -0.39 2055 |   +0.65  789 |   -1.42 1671 |  UC Irvine
1362  Jabez Jenkins             =  +0.25      136  |   -0.05 1669 |   +0.31 1189 |   +1.50 1398 |  Belmont
1363  Jurian Dixon              =  +0.25       63  |   +0.56  996 |   -0.31 1998 |  +16.33  390 |  Virginia
1364  Aidan McDowell            =  +0.25      191  |   -0.10 1724 |   +0.35 1122 |   -6.05 2027 |  Sam Houston
1365  Matt Dann                 =  +0.25       57  |   +0.10 1491 |   +0.15 1416 |   -7.41 2123 |  Sam Houston
1366  Jack Daugherty            =  +0.25       74  |   -0.20 1843 |   +0.45 1008 |   +0.29 1503 |  NIU
1367  Gabe Cupps                =  +0.25      149  |   -0.23 1880 |   +0.48  975 |   +2.41 1330 |  UIC
1368  Lazar Milosevic           =  +0.24      115  |   +0.54 1025 |   -0.29 1978 |   -3.14 1813 |  Longwood
1369  Dallis Dillard            =  +0.24      132  |   +0.57  991 |   -0.33 2018 |   -0.91 1626 |  Temple
1370  Nolan Winter              =  +0.24      172  |   +0.30 1259 |   -0.05 1654 |   +9.18  821 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Josh Pickett              =  +0.24      173  |   -0.73 2440 |   +0.97  490 |   -4.85 1941 |  LIU
1372  Anton Strelnikov          =  +0.24       90  |   +0.03 1574 |   +0.21 1318 |   +3.54 1232 |  Dartmouth
1373  Eric Parnell              =  +0.24      108  |   +0.74  813 |   -0.50 2233 |   +4.67 1144 |  Georgia St.
1374  Brycen Blaine             =  +0.24      217  |   -1.29 2862 |   +1.53  187 |   +3.83 1208 |  East Carolina
1375  Kerem Konan               =  +0.24      186  |   +0.50 1059 |   -0.26 1930 |   +3.01 1269 |  Duquesne
1376  Chancellor Perkins        =  +0.24       71  |   +0.46 1089 |   -0.23 1890 |   -3.31 1829 |  Grambling
1377  Lathan Sommerville        =  +0.24      112  |   +0.15 1444 |   +0.08 1496 |   +6.10 1034 |  Washington
1378  Dylan Ducommun            =  +0.23      125  |   -0.14 1767 |   +0.37 1088 |   -5.81 2014 |  Buffalo
1379  Eli Sancomb               =  +0.23      228  |   +0.93  636 |   -0.70 2441 |   +1.82 1370 |  Liberty
1380  Sash Gavalyugov           =  +0.22      227  |   +0.61  938 |   -0.39 2097 |   +4.31 1168 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Jaden Slaughter           =  +0.22      123  |   +0.72  831 |   -0.50 2225 |   -2.13 1737 |  Sacred Heart
1382  Will James, Jr.           =  +0.22      125  |   -0.41 2072 |   +0.63  796 |   +0.63 1466 |  Toledo
1383  Victory Onuetu            =  +0.22       88  |   -1.13 2763 |   +1.35  260 |   +9.79  781 |  Wisconsin
1384  Je'Shawn Stevenson        =  +0.22      171  |   +0.69  856 |   -0.47 2206 |   +0.46 1487 |  North Texas
1385  Yoav Vitlem               =  +0.22      188  |   -0.83 2551 |   +1.05  437 |   +3.80 1212 |  San Francisco
1386  Dillon Tingler            =  +0.22       99  |   +0.57  993 |   -0.35 2047 |   +0.93 1441 |  Drexel
1387  Levi Ball                 =  +0.21      153  |   -0.03 1641 |   +0.24 1281 |   +2.63 1306 |  Kennesaw St.
1388  Mateen Rafiq              =  +0.21      153  |   -0.25 1905 |   +0.46  994 |   +1.26 1416 |  Cornell
1389  Camarion Bead             =  +0.21       61  |   +0.28 1274 |   -0.07 1673 |   -4.46 1913 |  Central Ark.
1390  Mari Jordan               =  +0.21      136  |   +0.62  926 |   -0.41 2123 |  -10.56 2371 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Michael Belle             =  +0.21      113  |   +0.43 1131 |   -0.22 1873 |   +3.54 1233 |  VCU
1392  Kristian Gonzalez         =  +0.21      135  |   -0.27 1925 |   +0.48  976 |   -3.81 1871 |  Idaho
1393  Kaseem Watson             =  +0.21      223  |   -0.86 2574 |   +1.07  420 |   +4.12 1187 |  East Carolina
1394  Madden Collins            =  +0.21      176  |   +1.09  514 |   -0.89 2609 |   -0.54 1589 |  American
1395  Cole Cloer                =  +0.21      170  |   -0.17 1798 |   +0.37 1092 |   +7.69  918 |  Alabama
1396  Jayce Nathaniel           =  +0.20      120  |   -0.18 1812 |   +0.38 1084 |   +0.65 1464 |  UIC
1397  Will McClendon            =  +0.20      118  |   +0.26 1309 |   -0.06 1663 |   +1.66 1386 |  Pepperdine
1398  Cooper Noard              =  +0.20      181  |   +0.72  830 |   -0.52 2251 |   +0.55 1475 |  Samford
1399  Jon Mekonnen              =  +0.20      132  |   +0.82  744 |   -0.62 2361 |   +3.20 1254 |  South Dakota St.
1400  Jeremiah Cherry           =  +0.20      197  |   +1.01  585 |   -0.81 2546 |   +6.59  993 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Tre Powell                =  +0.20       86  |   +0.86  698 |   -0.67 2404 |   -8.62 2236 |  Alabama St.
1402  Conrad Martinez           =  +0.19       89  |   -0.12 1745 |   +0.31 1176 |   +8.97  838 |  High Point
1403  Larry Johnson             =  +0.19       95  |   +0.44 1112 |   -0.25 1917 |   -3.79 1869 |  McNeese
1404  Caleb Sanders             =  +0.19      173  |   +1.30  386 |   -1.11 2775 |   +1.35 1410 |  Tennessee Tech
1405  Mike Broxton jr           =  +0.19       87  |   +0.51 1042 |   -0.33 2017 |   +2.70 1298 |  UTSA
1406  Jarred Hall               =  +0.19       97  |   +0.68  865 |   -0.49 2223 |   +1.04 1439 |  Middle Tenn.
1407  Jahvin Carter             =  +0.19      212  |   +0.73  818 |   -0.54 2272 |   +0.22 1514 |  Middle Tenn.
1408  Kyle Waltz                =  +0.19      113  |   +1.06  543 |   -0.87 2596 |   +6.03 1041 |  Miami (OH)
1409  David Wilson              =  +0.18      128  |   -0.07 1690 |   +0.25 1271 |   -8.39 2213 |  SIUE
1410  Nehemiah Lawrence         =  +0.18       93  |   -0.75 2451 |   +0.93  522 |   -7.73 2155 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Mikhail Pocknett          =  +0.18      139  |   +0.30 1255 |   -0.12 1746 |  -14.73 2620 |  Gardner-Webb
1412  Ethan Lin                 =  +0.18      151  |   +0.78  773 |   -0.60 2344 |   -1.39 1668 |  Penn
1413  Brian Harris              =  +0.18       79  |   -0.07 1689 |   +0.25 1279 |   -1.53 1678 |  South Carolina St.
1414  Latief Lorenzano-White    =  +0.18      168  |   +0.10 1494 |   +0.07 1512 |   -0.64 1600 |  Drexel
1415  Omer Mayer                =  +0.17      106  |   -0.88 2584 |   +1.05  434 |   +6.41 1005 |  Purdue
1416  Elijah Duval              =  +0.17      142  |   +0.31 1247 |   -0.14 1767 |   +3.03 1267 |  UAB
1417  Dontrez Williams          =  +0.17      171  |   +0.14 1452 |   +0.03 1557 |   +1.34 1411 |  UNLV
1418  Andre Mills               =  +0.17      166  |   +0.24 1337 |   -0.07 1672 |   +5.26 1094 |  Maryland
1419  Sean Logan                =  +0.17      182  |   -1.22 2825 |   +1.40  241 |   +5.06 1116 |  Saint Joseph's
1420  Trey Williams Jr          =  +0.17       97  |   -0.22 1865 |   +0.39 1068 |   +4.49 1155 |  Missouri St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Hank Alvey                =  +0.17      189  |   +0.09 1505 |   +0.08 1508 |   -0.84 1619 |  Lehigh
1422  Devon Pryor               =  +0.17      123  |   -0.11 1737 |   +0.28 1227 |   -1.59 1688 |  UTRGV
1423  Trashaun Combs-Pierce     =  +0.17       57  |   +0.02 1584 |   +0.15 1413 |   -0.73 1607 |  Louisiana Tech
1424  Roi Behar                 =  +0.17      176  |   -0.73 2433 |   +0.90  550 |   -5.71 2010 |  Bryant
1425  Marcus McDonald           =  +0.17       80  |   -0.22 1867 |   +0.39 1075 |  -11.52 2426 |  LSU New Orleans
1426  Trevian Carson            =  +0.17       74  |   -0.91 2600 |   +1.07  413 |   +9.45  796 |  Cincinnati
1427  Riley Jacobs              =  +0.16      199  |   +0.50 1048 |   -0.34 2033 |  -10.65 2377 |  UMBC
1428  Kaden Cooper              =  +0.16      124  |   +0.26 1301 |   -0.10 1718 |   +6.46 1001 |  East Carolina
1429  Mike Evbagharu            =  +0.16      116  |   +0.72  824 |   -0.56 2294 |   -7.21 2106 |  North Ala.
1430  Blake Buchanan            =  +0.16      134  |   -1.10 2733 |   +1.26  298 |   +7.42  934 |  Iowa St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Cale Barclay              =  +0.16      132  |   +0.52 1037 |   -0.36 2062 |  -10.42 2359 |  Southern Utah
1432  Jamie Kaiser, Jr.         =  +0.16      215  |   -0.09 1704 |   +0.25 1278 |   +2.03 1354 |  Richmond
1433  Aaron Clark               =  +0.16      172  |   +0.50 1056 |   -0.34 2034 |   -1.80 1710 |  Little Rock
1434  Frank Oguche              =  +0.16      125  |   +0.56 1005 |   -0.40 2101 |   +2.52 1315 |  Charlotte
1435  Joe Sayler                =  +0.16      165  |   +0.62  937 |   -0.46 2188 |   +2.65 1305 |  South Dakota St.
1436  Khaafiq Myers             =  +0.15      203  |   -0.10 1729 |   +0.25 1267 |   +4.51 1154 |  Saint Joseph's
1437  Malik Mack                =  +0.15      242  |   +0.25 1333 |   -0.09 1706 |   +3.13 1256 |  Providence
1438  Davaughn Hueitt           =  +0.15       61  |   -0.13 1748 |   +0.28 1232 |   +0.12 1519 |  South Alabama
1439  BJ Ranson                 =  +0.15      194  |   -0.35 2003 |   +0.50  949 |   +4.75 1138 |  Saint Joseph's
1440  Jasiah Cannady            =  +0.15      141  |   -1.34 2888 |   +1.49  200 |   +3.33 1247 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Jalen Kampen              =  +0.15      127  |   +0.76  800 |   -0.61 2350 |   -2.47 1767 |  Central Mich.
1442  Shareef Jackson           =  +0.15      145  |   +0.35 1202 |   -0.20 1854 |   -3.71 1862 |  Lafayette
1443  Liutauras Lelevicius      =  +0.15      200  |   +0.85  711 |   -0.70 2436 |   +4.16 1180 |  Clemson
1444  Carl Daughtery Jr.        =  +0.15      144  |   +0.45 1106 |   -0.30 1983 |   -0.78 1614 |  Kansas City
1445  Fynn Lastring             =  +0.15       90  |   +0.34 1217 |   -0.19 1839 |   +3.63 1225 |  New Mexico
1446  Anthony Parker            =  +0.15      144  |   -0.46 2123 |   +0.60  834 |   -4.95 1947 |  Delaware St.
1447  Ethan Taylor              =  +0.15       81  |   -0.20 1839 |   +0.34 1129 |  +11.33  682 |  Michigan St.
1448  Malchiah Marable          =  +0.15       93  |   -0.45 2122 |   +0.60  839 |   -4.28 1900 |  Central Ark.
1449  Ty Pence                  =  +0.14      160  |   -0.58 2260 |   +0.72  706 |   +4.48 1157 |  Akron
1450  Kalen Garry               =  +0.14       73  |   -0.70 2393 |   +0.84  593 |   +1.10 1429 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Edir Ortiz                =  +0.14      100  |   +0.25 1318 |   -0.11 1732 |   -1.67 1696 |  Purdue Fort Wayne
1452  Manasseh Stackhouse       =  +0.14      117  |   +0.78  778 |   -0.64 2379 |   +2.60 1307 |  IU Indy
1453  Aaron Bradshaw            =  +0.14       81  |   -0.25 1908 |   +0.40 1062 |  -11.86 2447 |  Tennessee St.
1454  Saxton Simley             =  +0.14       81  |   -0.18 1824 |   +0.32 1165 |   +1.45 1403 |  N.C. A&T
1455  Elijah Gertrude           =  +0.14      159  |   +0.37 1183 |   -0.23 1900 |  +12.73  589 |  Virginia
1456  Jaden Jackson             =  +0.14      244  |   +0.50 1060 |   -0.36 2063 |   +2.66 1304 |  Georgia St.
1457  Marqus Marion             =  +0.14      137  |   -0.37 2033 |   +0.51  936 |   -2.94 1797 |  ETSU
1458  Tey Barbour               =  +0.14      190  |   +1.18  461 |   -1.04 2729 |   -4.39 1911 |  Harvard
1459  Dallas Hobbs              =  +0.14      143  |   +0.38 1172 |   -0.25 1915 |   -0.49 1582 |  Rice
1460  JRob Croy                 =  +0.13      137  |   +0.67  879 |   -0.53 2267 |  +13.30  563 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Max Iversen               =  +0.13      211  |   +0.49 1070 |   -0.35 2060 |   -3.17 1816 |  North Dakota St.
1462  Rykan Woo                 =  +0.13       74  |   -0.02 1631 |   +0.15 1411 |   +1.57 1391 |  Brown
1463  David Simonovic           =  +0.13      162  |   +0.62  933 |   -0.49 2221 |   -1.55 1682 |  Drexel
1464  Gasper Kocevar            =  +0.13       66  |   -0.18 1821 |   +0.31 1187 |   +3.63 1226 |  Howard
1465  Dylan Rowe                =  +0.12       72  |   +0.48 1080 |   -0.35 2056 |   +4.29 1171 |  Missouri St.
1466  Nyk Lewis                 =  +0.12      207  |   +0.34 1216 |   -0.21 1872 |   +3.93 1204 |  VCU
1467  Papa Amadou Kante         =  +0.12      115  |   +0.15 1448 |   -0.03 1615 |   -2.27 1751 |  Little Rock
1468  Elijah Flowers            =  +0.12       79  |   -0.29 1948 |   +0.42 1038 |   -5.61 2001 |  Holy Cross
1469  Shane Cherry              =  +0.12      140  |   +0.35 1199 |   -0.23 1891 |   -6.22 2044 |  Mercer
1470  RJ Nance                  =  +0.12      134  |   -0.92 2612 |   +1.04  447 |   -1.81 1711 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Junjie Wang               =  +0.12      134  |   -0.49 2172 |   +0.61  823 |   +4.24 1175 |  Massachusetts
1472  Danny Delgardo III        =  +0.12      138  |   -0.57 2244 |   +0.69  741 |   +0.29 1504 |  N.C. A&T
1473  Isaiah Chappell           =  +0.12      187  |   +0.08 1520 |   +0.04 1552 |   +3.43 1241 |  UC Davis
1474  Anthony Brown Jr          =  +0.12      123  |   -0.43 2101 |   +0.55  897 |  +17.15  349 |  Vanderbilt
1475  Jacob Huggins             =  +0.12      123  |   +0.26 1298 |   -0.15 1786 |   +0.24 1511 |  Princeton
1476  Xander Alarie             =  +0.11       85  |   -1.24 2835 |   +1.36  259 |   +0.54 1478 |  Bradley
1477  Jace Posey                =  +0.11      127  |   +0.26 1314 |   -0.14 1777 |   -1.61 1692 |  UTRGV
1478  Khalil London             =  +0.11      144  |   +0.56  998 |   -0.45 2176 |  -16.91 2716 |  ULM
1479  Deng Deng                 =  +0.11       62  |   +0.49 1069 |   -0.38 2084 |   +1.20 1420 |  Utah Valley
1480  Cobi Campbell             =  +0.11       72  |   +1.08  521 |   -0.97 2676 |   +1.41 1407 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Markus Pastorcic-Straun   =  +0.11       97  |   +0.52 1039 |   -0.41 2113 |   +3.33 1246 |  IU Indy
1482  Luca Ace-Nasteski         =  +0.11       83  |   +0.08 1524 |   +0.03 1555 |   -4.29 1901 |  Harvard
1483  Max Pikaar                =  +0.11      185  |   +0.77  789 |   -0.66 2400 |   +1.09 1430 |  Southern Ill.
1484  Filip Borovicanin         =  +0.11      213  |   -0.62 2306 |   +0.73  704 |   +6.98  960 |  Xavier
1485  Ivan Juric                =  +0.11      226  |   +0.16 1433 |   -0.05 1656 |   +7.04  957 |  Penn St.
1486  Hamoudy Mashhour          =  +0.11      126  |   -0.02 1626 |   +0.12 1453 |  -15.35 2647 |  Oakland
1487  Dellquan Warren           =  +0.11       81  |   +1.03  565 |   -0.93 2643 |   -4.06 1886 |  McNeese
1488  Jack Collins              =  +0.10      167  |   -0.30 1955 |   +0.41 1051 |  -11.06 2404 |  Monmouth
1489  Tony Duckett              =  +0.10      159  |   +0.18 1410 |   -0.08 1690 |   -1.78 1707 |  UC Riverside
1490  Torrey Brooks Jr          =  +0.10      103  |   -0.40 2066 |   +0.51  943 |   -7.73 2156 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Bruce Branch III          =  +0.10      227  |   -0.34 2000 |   +0.44 1011 |   +9.41  798 |  BYU
1492  Joshua Skinner            =  +0.10      105  |   -0.79 2499 |   +0.89  561 |   -6.41 2055 |  LIU
1493  Isaac Celiscar            =  +0.10      188  |   -0.66 2350 |   +0.76  668 |   +8.31  876 |  Baylor
1494  Josh Jones                =  +0.10      141  |   -0.45 2120 |   +0.55  895 |   +0.30 1502 |  North Dakota
1495  Alex Constanza            =  +0.10       97  |   +0.67  873 |   -0.58 2309 |   +0.51 1484 |  Pepperdine
1496  Justin Johnson            =  +0.09      178  |   -0.76 2470 |   +0.86  583 |   -6.72 2073 |  LIU
1497  Kelvin Odih               =  +0.09      118  |   -0.31 1963 |   +0.40 1057 |   +2.75 1293 |  Fordham
1498  Michael Walz              =  +0.09      144  |   -0.20 1846 |   +0.30 1201 |   +3.46 1240 |  Charlotte
1499  Taye Moore                =  +0.09       90  |   -0.89 2590 |   +0.98  487 |   -1.25 1656 |  Western Ill.
1500  Devyn Martin              =  +0.09       92  |   -0.27 1930 |   +0.36 1099 |   -1.38 1667 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  KJ Martin Jr.             =  +0.09      138  |   +0.67  872 |   -0.59 2322 |   +4.81 1130 |  San Jose St.
1502  Luka Savanovic            =  +0.09       69  |   +0.64  910 |   -0.55 2276 |   -2.22 1744 |  Campbell
1503  Niko Bundalo              =  +0.09      101  |   -0.68 2376 |   +0.77  653 |   +1.20 1421 |  UT Arlington
1504  Alex Harper               =  +0.09       98  |   -0.16 1794 |   +0.25 1275 |   -4.09 1888 |  Charleston So.
1505  Roddie Anderson III       =  +0.09      157  |   +0.29 1261 |   -0.21 1863 |   +4.83 1128 |  Seton Hall
1506  Kaleb Banks               =  +0.09      100  |   -0.34 1992 |   +0.42 1033 |   +0.45 1489 |  Tulsa
1507  Tyus Parrish-Tillman      =  +0.08      174  |   -0.69 2384 |   +0.77  646 |   -1.37 1665 |  UC Riverside
1508  Cole Crissman             =  +0.08       78  |   -0.66 2351 |   +0.74  686 |   -0.56 1591 |  Ga. Southern
1509  Jonas Boulefaa            =  +0.08       88  |   +0.76  796 |   -0.68 2420 |   +9.49  794 |  Murray St.
1510  Kevon Vanderhorst         =  +0.08      246  |   -1.36 2899 |   +1.44  221 |   -0.93 1628 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Jonathan Moss             =  +0.08       70  |   -0.66 2359 |   +0.74  684 |   -0.98 1635 |  App State
1512  Emanuel Richards          =  +0.08      128  |   -0.25 1904 |   +0.33 1155 |   +2.51 1319 |  Eastern Mich.
1513  Michael Eley              =  +0.08      140  |   -0.65 2338 |   +0.73  705 |  -14.58 2608 |  Prairie View
1514  Leif Moeller              =  +0.08      195  |   -0.16 1784 |   +0.23 1291 |   +9.66  792 |  UTEP
1515  Jaylen Fenner             =  +0.08      230  |   -0.39 2051 |   +0.47  991 |   +4.02 1190 |  Louisiana Tech
1516  Kareem Stagg              =  +0.07      169  |   +1.06  535 |   -0.99 2691 |   +5.45 1083 |  Georgia
1517  Jaquan Womack             =  +0.07      233  |   +0.50 1052 |   -0.43 2143 |   +3.50 1237 |  Towson
1518  James O'Donnell           =  +0.07       99  |   -0.16 1785 |   +0.23 1297 |   -2.00 1727 |  Portland
1519  Jaylen Alexander          =  +0.07      130  |   -0.83 2548 |   +0.90  546 |   -1.56 1683 |  Kansas St.
1520  Gavin Headings            =  +0.07       96  |   +0.66  890 |   -0.58 2315 |   -6.09 2032 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Courtland Muldrew         =  +0.07       87  |   -0.47 2140 |   +0.54  907 |  +10.07  763 |  Georgia Tech
1522  Charlie Dimmock           =  +0.07       68  |   +0.20 1394 |   -0.12 1748 |   -6.27 2049 |  Denver
1523  Amael L'Etang             =  +0.07      169  |   +0.47 1088 |   -0.40 2104 |   +3.92 1205 |  Dayton
1524  Abdullah Ahmed            =  +0.07       81  |   -1.40 2919 |   +1.47  211 |   +3.62 1228 |  Massachusetts
1525  Alex Godley               =  +0.07      130  |   +0.43 1123 |   -0.36 2074 |   -3.47 1840 |  West Florida
1526  Owen Bronston, Jr.        =  +0.07       85  |   +0.54 1018 |   -0.47 2205 |   -6.03 2026 |  Cleveland St.
1527  Evan Stinson              =  +0.07      115  |   +0.04 1558 |   +0.03 1561 |   +4.15 1182 |  Stanford
1528  Jaden Tengan              =  +0.07      186  |   +1.31  383 |   -1.24 2847 |   -7.77 2158 |  Long Beach St.
1529  Jayson Peterson           =  +0.07      108  |   -0.57 2250 |   +0.64  790 |   +2.21 1342 |  UTSA
1530  Paul Jones III            =  +0.07      131  |   -0.09 1714 |   +0.16 1398 |   +4.01 1192 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Martay Barnes             =  +0.07       79  |   +0.18 1417 |   -0.11 1730 |  +15.79  415 |  Florida St.
1532  Zack Davidson             =  +0.07      137  |   +0.12 1471 |   -0.06 1659 |   +2.43 1326 |  Hawaii
1533  Jaiden Martin             =  +0.07      107  |   +0.28 1270 |   -0.22 1878 |   +0.07 1524 |  Eastern Mich.
1534  Nedas Raupelis            =  +0.07      128  |   +0.27 1285 |   -0.21 1865 |   +9.28  807 |  Rhode Island
1535  Sheek Pearson             =  +0.07       68  |   +0.11 1488 |   -0.04 1639 |   +5.47 1080 |  Saint Louis
1536  Moussa Konare             =  +0.07      101  |   -0.47 2151 |   +0.54  906 |   -3.12 1812 |  Western Ky.
1537  Cameron Jackson           =  +0.06       86  |   +0.41 1140 |   -0.35 2041 |   -7.07 2099 |  Radford
1538  JaVaughn Hannah           =  +0.06      217  |   +0.59  969 |   -0.53 2256 |   +4.78 1133 |  San Jose St.
1539  Jerry Ashley Jr.          =  +0.06      165  |   +0.64  909 |   -0.57 2305 |   -5.70 2009 |  Navy
1540  Arturo Dean               =  +0.06      214  |   +0.45 1103 |   -0.39 2092 |   +0.75 1455 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Guillaume Grotzinger      =  +0.06      175  |   -0.01 1622 |   +0.08 1506 |   +2.69 1300 |  Loyola Chicago
1542  Brandon Jennings          =  +0.06      174  |   +1.05  555 |   -0.98 2686 |   +1.97 1359 |  VCU
1543  Vasileious Pourlidas      =  +0.06       72  |   +0.05 1552 |   +0.01 1581 |   +1.69 1382 |  N.C. A&T
1544  Louis Hutchinson          =  +0.06      104  |   -0.21 1857 |   +0.27 1239 |  -11.96 2454 |  West Ga.
1545  Jabri Fitzpatrick         =  +0.06      150  |   +0.51 1046 |   -0.45 2171 |   +1.60 1390 |  Eastern Mich.
1546  Jason Singleton           =  +0.06      138  |   +0.24 1344 |   -0.18 1817 |   -3.86 1875 |  Harvard
1547  Sherman Weatherspoon IV   =  +0.06       61  |   +0.10 1503 |   -0.04 1627 |   +3.05 1261 |  Utah Valley
1548  Jaylen Colon              =  +0.06      223  |   -0.01 1619 |   +0.07 1513 |   -0.25 1552 |  App State
1549  Malick Diallo             =  +0.06       91  |   -0.82 2537 |   +0.88  563 |   +1.92 1362 |  Loyola Chicago
1550  Nick Townsend             =  +0.06      259  |   +0.20 1393 |   -0.14 1770 |   +5.78 1062 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Isaiah Miranda            =  +0.06       83  |   -0.49 2161 |   +0.54  902 |  -11.00 2399 |  Grambling
1552  Josiah LeGree             =  +0.06      107  |   +0.58  984 |   -0.52 2252 |   +0.80 1448 |  UTSA
1553  Ryan Blount               =  +0.06       99  |   -0.43 2090 |   +0.48  971 |   -5.65 2005 |  Tulane
1554  Morris Ugusuk             =  +0.05      109  |   +1.29  390 |   -1.24 2850 |   -0.37 1570 |  Stony Brook
1555  Frederik Erichsen         =  +0.05      168  |   -0.84 2564 |   +0.90  552 |   -6.66 2071 |  Radford
1556  Assane Diop               =  +0.05      174  |   +0.39 1168 |   -0.34 2029 |   -0.27 1555 |  Kansas City
1557  Josiah Shackelford        =  +0.05      186  |   +1.38  354 |   -1.33 2895 |   +2.01 1358 |  Bowling Green
1558  Chaze Harris              =  +0.05      122  |   +0.20 1380 |   -0.15 1789 |   +0.79 1450 |  Charlotte
1559  JJ Gray                   =  +0.05      118  |   +0.43 1126 |   -0.38 2085 |   -8.93 2264 |  Long Beach St.
1560  Sean Cusano               =  +0.05       85  |   +0.64  912 |   -0.59 2319 |   +0.78 1451 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Triston Wilson            =  +0.05      165  |   +0.58  980 |   -0.53 2266 |   -9.64 2311 |  Presbyterian
1562  Eli Pippins               =  +0.05      140  |   -0.18 1815 |   +0.22 1306 |  -18.91 2798 |  Mississippi Val.
1563  Trent Sisley              =  +0.05       87  |   +0.48 1075 |   -0.44 2156 |  +12.50  602 |  Indiana
1564  Erwann Bussing            =  +0.04      100  |   -0.30 1956 |   +0.35 1124 |   -0.81 1617 |  UAlbany
1565  Chad Moodie               =  +0.04      161  |   +0.09 1509 |   -0.05 1646 |   +0.02 1527 |  App State
1566  Will Shaver               =  +0.04      130  |   +0.05 1547 |   -0.02 1607 |   +0.42 1495 |  Samford
1567  Dante Censori-Hercules    =  +0.04      113  |   -0.47 2141 |   +0.50  947 |   -2.08 1731 |  Portland
1568  DeShawn Harris-Smith      =  +0.04      165  |   -0.09 1715 |   +0.13 1444 |   -5.58 1998 |  Delaware
1569  Ian Inman                 =  +0.04      162  |   -0.22 1875 |   +0.26 1258 |   +1.17 1424 |  Colorado
1570  Francis Chukwudebelu      =  +0.03       73  |   -0.31 1962 |   +0.34 1128 |   +2.73 1296 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Tianhao (Howie) Wu        =  +0.03       65  |   +0.39 1169 |   -0.35 2057 |  -17.46 2742 |  Mississippi Val.
1572  Mike Price                =  +0.03      197  |   +1.34  374 |   -1.31 2885 |  -11.54 2428 |  Chicago St.
1573  Tiger Cuff                =  +0.03       82  |   -0.70 2397 |   +0.74  695 |   +1.89 1366 |  Hawaii
1574  Bryce Ruglass Dortch      =  +0.03       84  |   -0.39 2056 |   +0.43 1026 |   +7.24  944 |  Notre Dame
1575  Elías Pálsson             =  +0.03       74  |   +0.20 1387 |   -0.17 1808 |  -11.08 2407 |  Detroit Mercy
1576  Brenden Moss              =  +0.03       69  |   -0.02 1635 |   +0.06 1531 |   -5.48 1982 |  Kent St.
1577  Noah Mendy                =  +0.03      147  |   -0.14 1761 |   +0.17 1390 |   +4.28 1172 |  FIU
1578  Mason Blazer              =  +0.03      134  |   +0.37 1184 |   -0.34 2038 |   +2.70 1299 |  FIU
1579  Caden Powell              =  +0.02      142  |   -0.33 1984 |   +0.35 1117 |   +7.35  938 |  Baylor
1580  Oskar Giltay              =  +0.02      101  |   -0.64 2334 |   +0.67  769 |   +4.75 1139 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Brian Amuneke             =  +0.02      184  |   +1.10  503 |   -1.08 2759 |   +1.96 1360 |  Fresno St.
1582  Ryan Curry                =  +0.02      219  |   -0.27 1927 |   +0.29 1209 |   -5.41 1977 |  Army West Point
1583  Dwayne Aristode           =  +0.02       79  |   +0.71  844 |   -0.69 2428 |   +4.16 1181 |  Oregon
1584  Johnny Kinziger           =  +0.02      217  |   +0.94  631 |   -0.92 2632 |   -3.35 1830 |  Illinois St.
1585  Oskar Stumer              =  +0.02      121  |   -0.01 1623 |   +0.04 1553 |   -8.92 2261 |  Denver
1586  Darius Washington III     =  +0.02      157  |   -0.29 1943 |   +0.31 1182 |   -7.61 2147 |  Coastal Carolina
1587  Martin Giant              =  +0.02       60  |   +0.71  840 |   -0.69 2434 |   -5.11 1955 |  UNC Greensboro
1588  Aleks Szymczyk            =  +0.02       72  |   -0.03 1637 |   +0.04 1545 |   +1.13 1426 |  UC Davis
1589  Eren Banks                =  +0.02      178  |   +0.16 1426 |   -0.15 1785 |   +0.00 1534 |  App State
1590  Cole McCormick            =  +0.01      138  |   +0.02 1579 |   -0.01 1599 |   -5.12 1956 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Ross Candelino            =  +0.01      226  |   +0.79  767 |   -0.77 2508 |   +1.54 1395 |  Fresno St.
1592  Kendyl Sanders            =  +0.01       71  |   +0.43 1129 |   -0.41 2122 |   +6.02 1042 |  Mississippi St.
1593  Aeneas Alexander          =  +0.01      100  |   +0.44 1117 |   -0.43 2141 |   +1.08 1432 |  North Texas
1594  Makuei Riek               =  +0.01      151  |   -1.11 2745 |   +1.12  378 |   -1.60 1691 |  Evansville
1595  Avery Thomas II           =  +0.01      146  |   +0.02 1582 |   -0.01 1604 |   +0.27 1508 |  Kennesaw St.
1596  Jaden Bailes              =  +0.01       95  |   -0.12 1744 |   +0.13 1443 |   +5.47 1079 |  Seattle U
1597  Gioacchino Panzini        =  +0.01       70  |   -0.38 2035 |   +0.38 1078 |   +0.57 1474 |  Cornell
1598  Zach White                =  +0.01       58  |   -0.33 1981 |   +0.33 1148 |   +6.24 1021 |  San Diego St.
1599  Wei Lin                   =  +0.01       99  |   +0.62  936 |   -0.61 2357 |   +5.26 1095 |  Oregon
1600  Kareem Watson             =  +0.01      112  |   -0.27 1922 |   +0.27 1244 |  -16.14 2675 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Beau Billingsley          =  +0.00       70  |   -0.65 2345 |   +0.66  781 |  -10.87 2390 |  A&M-Corpus Christi
1602  Tyran Mason               =  +0.00      168  |   -0.61 2300 |   +0.61  821 |   -2.13 1738 |  ETSU
1603  JJ Kelly                  =  +0.00      150  |   -0.38 2038 |   +0.38 1083 |   +1.90 1365 |  UTSA
1604  Jacob Meyer               =  -0.00      240  |   +0.01 1598 |   -0.01 1601 |   +2.20 1344 |  Georgia St.
1605  Anthony Thompson          =  -0.00      137  |   -0.18 1823 |   +0.18 1370 |   +6.35 1012 |  Ohio St.
1606  Jarne Elouna Eyenga       =  -0.00       82  |   +1.04  562 |   -1.04 2732 |   -1.78 1706 |  Rice
1607  Deuce Jones               =  -0.01      186  |   +0.39 1166 |   -0.40 2102 |   +3.03 1266 |  UAB
1608  Simeon Wilcher            =  -0.01      151  |   -0.66 2356 |   +0.66  783 |   +5.54 1074 |  Seton Hall
1609  Chad Cook                 =  -0.01       88  |   -1.43 2934 |   +1.43  227 |   +0.46 1488 |  Richmond
1610  Kevin Overton             =  -0.01      141  |   -0.71 2405 |   +0.70  724 |   +3.98 1199 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Derek Rollins             =  -0.01       84  |   +0.20 1391 |   -0.21 1862 |  -10.53 2368 |  Lindenwood
1612  Jaxson Ford               =  -0.01       92  |   -0.76 2461 |   +0.75  681 |   -4.42 1912 |  East Texas A&M
1613  Devin Brown               =  -0.01       75  |   -0.87 2578 |   +0.86  584 |   -0.65 1601 |  Alabama A&M
1614  Tijan Saine Jr.           =  -0.01      198  |   +0.08 1519 |   -0.09 1705 |   +3.24 1253 |  FIU
1615  Chidi Chiakwelu           =  -0.01      115  |   +0.26 1303 |   -0.27 1950 |   -8.58 2230 |  Presbyterian
1616  Ethan Simmon              =  -0.01       68  |   -1.12 2755 |   +1.11  387 |   -0.32 1561 |  Stony Brook
1617  Jeremiah Quigley          =  -0.01      222  |   -0.09 1708 |   +0.07 1511 |   -1.13 1644 |  Binghamton
1618  Trey Brown                =  -0.02      145  |   -1.12 2758 |   +1.10  393 |  -10.19 2346 |  N.C. Central
1619  Chendall Weaver           =  -0.02       96  |   +0.89  673 |   -0.91 2624 |   +8.59  864 |  Houston
1620  Korbin Dixon              =  -0.02       66  |   -0.38 2039 |   +0.36 1108 |   -1.84 1715 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Isaiah Buckley            =  -0.02       57  |   -1.14 2777 |   +1.12  381 |   -9.72 2315 |  N.C. Central
1622  Jaiden Glover-Toscano     =  -0.02      180  |   -0.64 2326 |   +0.62  815 |   +5.79 1061 |  Saint Joseph's
1623  Sebastian Mack            =  -0.02      229  |   +0.49 1065 |   -0.52 2246 |   -0.66 1602 |  UNLV
1624  Kenyon Giles              =  -0.02      197  |   +0.43 1125 |   -0.46 2184 |   +5.71 1067 |  Wichita St.
1625  EJ Vernon                 =  -0.02      103  |   -0.73 2428 |   +0.70  722 |   +1.92 1363 |  Boston U.
1626  B.B. Knight               =  -0.03       83  |   -0.19 1832 |   +0.17 1386 |   -1.52 1677 |  UTRGV
1627  Noah Feddersen            =  -0.03      200  |   -0.38 2036 |   +0.35 1120 |   -0.01 1536 |  Colorado
1628  Brendan Coyle             =  -0.03      213  |   +0.32 1233 |   -0.35 2052 |   +0.61 1467 |  Siena
1629  Gage Lattimore            =  -0.03       91  |   -0.86 2572 |   +0.83  606 |   +1.31 1413 |  James Madison
1630  Ethan Croley              =  -0.03      201  |   +1.42  337 |   -1.45 2948 |   -4.86 1943 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Sano Rutatika             =  -0.03      120  |   +0.43 1127 |   -0.46 2193 |   -2.10 1735 |  West Florida
1632  Andrew Urosevic           =  -0.03       83  |   -0.27 1926 |   +0.24 1284 |   -3.42 1836 |  Lehigh
1633  Maki Johnson              =  -0.03      117  |   +0.33 1226 |   -0.36 2069 |   -0.37 1569 |  ETSU
1634  Julius Thedford           =  -0.03      113  |   +0.42 1132 |   -0.46 2187 |   +1.52 1397 |  Memphis
1635  Kennedy Okpara            =  -0.04       70  |   +0.33 1231 |   -0.36 2070 |   -2.21 1743 |  Lipscomb
1636  Peter Da Cruz             =  -0.04       67  |   -0.00 1608 |   -0.03 1624 |   -8.92 2260 |  Hampton
1637  Mister Dean               =  -0.04       67  |   -0.32 1975 |   +0.29 1219 |   -4.84 1939 |  UCF
1638  Terron Garrett            =  -0.04      113  |   +0.55 1007 |   -0.60 2333 |   +1.82 1369 |  Valparaiso
1639  Filip Malesevic           =  -0.04       78  |   +0.54 1020 |   -0.58 2313 |  +12.36  614 |  Arizona St.
1640  Osmar Garcia-Araujo       =  -0.04       98  |   -0.17 1809 |   +0.13 1441 |   -1.53 1679 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Tristan Gross             =  -0.04      165  |   -0.76 2463 |   +0.71  715 |   -7.51 2134 |  Radford
1642  Stephen Williams          =  -0.04      217  |   +0.91  660 |   -0.95 2660 |   -0.34 1565 |  South Alabama
1643  Tayeshaun Smith           =  -0.05       84  |   -0.30 1954 |   +0.26 1262 |   -7.10 2100 |  Western Caro.
1644  Jaret Valencia            =  -0.05       65  |   -0.28 1934 |   +0.23 1298 |   +3.09 1260 |  Wichita St.
1645  Antonio Dorn              =  -0.05       69  |   +0.05 1556 |   -0.09 1709 |   +9.89  774 |  Wake Forest
1646  Hudson Franz              =  -0.05      187  |   -0.93 2620 |   +0.88  566 |   -4.05 1885 |  Maine
1647  Josh Pascarelli           =  -0.05      243  |   +0.56 1000 |   -0.61 2354 |   -0.62 1596 |  Colorado St.
1648  Bryce Ford                =  -0.05      101  |   +0.75  806 |   -0.80 2535 |   +9.09  827 |  Arizona St.
1649  Tan Yildizoglu            =  -0.05      169  |   +0.12 1474 |   -0.17 1813 |   +1.70 1381 |  Siena
1650  Mookie Cook               =  -0.05      118  |   +0.63  923 |   -0.68 2421 |   +2.33 1335 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Luke Laczkowski           =  -0.05       67  |   -0.04 1657 |   -0.01 1603 |   +2.42 1327 |  Saint Louis
1652  Alton Hamilton IV         =  -0.06      172  |   -0.46 2131 |   +0.41 1052 |  -10.08 2338 |  Eastern Wash.
1653  Tyrell Ward               =  -0.06       64  |   -0.26 1913 |   +0.20 1334 |   +3.11 1258 |  VCU
1654  Josh Smith                =  -0.06      128  |   +0.43 1128 |   -0.49 2218 |  -10.15 2343 |  Southern Ind.
1655  Mathieu Grujicic          =  -0.06      166  |   -0.33 1982 |   +0.27 1247 |   -7.02 2093 |  Radford
1656  AJ Casey                  =  -0.06      105  |   +0.08 1522 |   -0.14 1765 |   +0.86 1445 |  Evansville
1657  Tristan Thompson          =  -0.06      157  |   -0.60 2286 |   +0.54  913 |   -8.70 2240 |  Coastal Carolina
1658  Zamoku Weluche-Ume        =  -0.06       88  |   -0.39 2047 |   +0.32 1169 |   +0.42 1494 |  Old Dominion
1659  Howie Keene               =  -0.06      141  |   -0.43 2096 |   +0.37 1096 |   -3.49 1842 |  Montana St.
1660  Sawyer Dotson             =  -0.06       81  |   -0.40 2060 |   +0.33 1145 |  -10.96 2395 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Jaden Winston             =  -0.06      194  |   -0.37 2024 |   +0.30 1194 |   +5.31 1089 |  Pacific
1662  Jase Butler               =  -0.07      258  |   +0.60  962 |   -0.67 2405 |   -0.76 1612 |  Colorado St.
1663  Quentin Heady             =  -0.07      107  |   +1.21  442 |   -1.28 2868 |  -12.32 2472 |  Bethune-Cookman
1664  Samson Reilly             =  -0.07      117  |   +0.85  709 |   -0.92 2628 |   -8.08 2178 |  Sacred Heart
1665  James Graham              =  -0.07      179  |   -0.10 1728 |   +0.03 1556 |   +0.18 1517 |  Alabama A&M
1666  Fola Sodipo               =  -0.07       56  |   +0.76  803 |   -0.83 2565 |   -7.54 2138 |  Western Caro.
1667  Damarion Winston          =  -0.07       76  |   -1.53 2974 |   +1.46  215 |  -11.70 2437 |  A&M-Corpus Christi
1668  Jaden Daughtry            =  -0.07       98  |   +0.40 1156 |   -0.47 2204 |   -0.79 1615 |  Stony Brook
1669  Steele Venters            =  -0.07      132  |   +0.78  772 |   -0.85 2582 |   +4.00 1195 |  Washington
1670  Yaroslav Nikonov          =  -0.07      205  |   +0.04 1561 |   -0.11 1737 |   -7.99 2170 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Luke Hunger               =  -0.07      144  |   +0.88  678 |   -0.96 2667 |   +7.50  929 |  Boston College
1672  Demarion Burch            =  -0.08       70  |   +0.17 1419 |   -0.25 1914 |  -10.44 2360 |  Illinois St.
1673  Kaleb Glenn               =  -0.08      103  |   -1.14 2775 |   +1.06  429 |  +10.47  738 |  Michigan St.
1674  Misha Bednostin           =  -0.08       85  |   -0.77 2476 |   +0.69  739 |   -6.21 2042 |  Lafayette
1675  Ryan Sabol                =  -0.08       60  |   +0.11 1486 |   -0.19 1840 |   +7.24  946 |  Providence
1676  Pace Prosser              =  -0.08      267  |   +1.00  591 |   -1.08 2758 |   +1.07 1434 |  Siena
1677  Chansey Willis Jr.        =  -0.08      150  |   +0.19 1397 |   -0.28 1957 |   -6.12 2033 |  Kent St.
1678  Quintero Barnett          =  -0.08      223  |   -0.24 1889 |   +0.15 1408 |   -0.97 1633 |  Middle Tenn.
1679  Kevin Paul Jr.            =  -0.09       88  |   +0.19 1403 |   -0.27 1952 |   +2.20 1343 |  Alabama A&M
1680  Brandin Cummings          =  -0.09       87  |   +0.78  779 |   -0.87 2593 |   -3.14 1815 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Spencer Ahrens            =  -0.09      203  |   +0.87  692 |   -0.95 2663 |   +5.04 1119 |  Boise St.
1682  Louis OKeefe              =  -0.09       70  |   -0.79 2501 |   +0.70  727 |   -1.53 1680 |  Princeton
1683  Jamal Sumlin              =  -0.09      130  |   +0.14 1451 |   -0.23 1897 |   -6.53 2064 |  Kent St.
1684  Youssouf Traore           =  -0.09      120  |   +0.32 1239 |   -0.41 2115 |  +10.19  756 |  UTEP
1685  Josiah Dotzler            =  -0.09      196  |   +0.63  920 |   -0.72 2463 |   +0.47 1486 |  South Dakota
1686  Ethan Sage                =  -0.09      110  |   +0.18 1412 |   -0.27 1948 |   +0.11 1522 |  Belmont
1687  Max Alexander             =  -0.09      128  |   +0.16 1439 |   -0.25 1920 |   +3.88 1207 |  Houston Christian
1688  Isaiah Langham            =  -0.10      132  |   +0.10 1500 |   -0.19 1847 |   -1.16 1647 |  Brown
1689  Joseph Hunter             =  -0.10      103  |   +0.22 1357 |   -0.32 2011 |  -18.67 2787 |  Southern U.
1690  Clen David Jacob Moore    =  -0.10       87  |   +0.10 1497 |   -0.20 1855 |   -4.35 1907 |  Merrimack


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Cutter Sisk               =  -0.10      133  |   +0.61  949 |   -0.71 2449 |   -6.16 2037 |  Wofford
1692  Eternity Eguagie          =  -0.10      159  |   +0.30 1251 |   -0.41 2118 |   +0.34 1500 |  Rice
1693  Jordan Marsh              =  -0.10      106  |   -0.40 2059 |   +0.29 1205 |   +0.76 1453 |  Temple
1694  Youssouf Singare          =  -0.11      105  |   -1.22 2824 |   +1.12  383 |  -18.87 2796 |  Wagner
1695  Yohann Sissoko            =  -0.11       74  |   -0.59 2276 |   +0.48  969 |   -5.42 1979 |  Long Beach St.
1696  Justin Hinds              =  -0.11       88  |   +0.45 1101 |   -0.56 2292 |   -3.46 1839 |  Air Force
1697  Kellen Robinson           =  -0.11       71  |   -0.33 1980 |   +0.22 1311 |   -8.94 2268 |  Lindenwood
1698  Lucas Hobin               =  -0.11      178  |   +1.05  551 |   -1.16 2805 |   -3.63 1850 |  Air Force
1699  Jasraj Gill               =  -0.11      166  |   -0.09 1716 |   -0.02 1608 |   -4.76 1933 |  Lafayette
1700  Kordrick Turner           =  -0.11      127  |   -0.46 2132 |   +0.35 1123 |   -7.25 2108 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Rashaan Mbemba            =  -0.12      126  |   -0.39 2057 |   +0.28 1230 |   -1.17 1648 |  Colorado St.
1702  Eze Wali                  =  -0.12      144  |   -0.07 1687 |   -0.05 1650 |   -2.39 1758 |  West Florida
1703  Chudi Dioramma            =  -0.12       85  |   +0.81  749 |   -0.93 2644 |   +1.71 1380 |  CSU Bakersfield
1704  Jonathan Griman           =  -0.12       57  |   -0.20 1844 |   +0.08 1494 |   -2.88 1796 |  Arizona St.
1705  Etienne Strothers         =  -0.12      106  |   -0.78 2491 |   +0.66  775 |   -9.35 2289 |  Hampton
1706  Tom Beattie               =  -0.12       99  |   +0.70  848 |   -0.82 2561 |   -3.96 1880 |  UC San Diego
1707  Preston Turner            =  -0.12      116  |   -1.63 3014 |   +1.51  192 |   +0.87 1443 |  UTSA
1708  Drew Haffner              =  -0.12       88  |   +0.50 1051 |   -0.63 2368 |   -5.36 1969 |  Abilene Christian
1709  Babacar Faye              =  -0.12       70  |   -0.59 2275 |   +0.47  987 |   +1.06 1435 |  Utah
1710  Reid Ducharme             =  -0.13      200  |   +0.09 1510 |   -0.21 1871 |   +0.81 1447 |  Siena


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Jerimiyah Smith           =  -0.13       75  |   -0.40 2058 |   +0.27 1245 |   +2.71 1297 |  UT Arlington
1712  Evan Haywood              =  -0.13      154  |   +0.50 1057 |   -0.63 2369 |   -1.43 1672 |  Pepperdine
1713  Zoom Diallo               =  -0.13      184  |   -0.44 2109 |   +0.31 1179 |   +1.54 1396 |  Kentucky
1714  Abijah Franklin           =  -0.13      145  |   -0.11 1736 |   -0.02 1609 |   +5.73 1065 |  Furman
1715  KJ Torbert                =  -0.13       60  |   +0.71  846 |   -0.84 2571 |   -0.52 1587 |  Bowling Green
1716  Christian Winborne        =  -0.13      138  |   +0.20 1392 |   -0.33 2021 |   -3.45 1838 |  Nicholls
1717  BJ Omot                   =  -0.13      149  |   -0.46 2127 |   +0.32 1164 |   -4.82 1936 |  CSUN
1718  Daylon Dickerson          =  -0.14      122  |   -0.01 1615 |   -0.13 1750 |   -2.15 1740 |  West Florida
1719  Tyler Rolison             =  -0.14      220  |   +0.42 1135 |   -0.55 2282 |  -11.76 2438 |  Southeastern La.
1720  Jaden Ghoreishi           =  -0.14       66  |   -1.04 2698 |   +0.90  548 |   +3.96 1201 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Amaree Abram              =  -0.14      145  |   -0.47 2144 |   +0.33 1151 |   -2.44 1760 |  Drexel
1722  Gus Etchison              =  -0.14      144  |   +0.52 1036 |   -0.66 2396 |   -0.04 1543 |  IU Indy
1723  Ebenezer Ogoh             =  -0.14       57  |   -0.07 1686 |   -0.07 1677 |  -15.29 2643 |  UMES
1724  Amarri Monroe             =  -0.14      133  |   +0.73  822 |   -0.87 2594 |   +5.20 1103 |  Syracuse
1725  David Torresani           =  -0.14       80  |   -1.84 3066 |   +1.69  142 |   +7.14  952 |  San Diego St.
1726  Leroy Kelly IV            =  -0.14      169  |   -0.53 2206 |   +0.39 1071 |   -5.14 1958 |  Tarleton St.
1727  Brett Freeman             =  -0.14       86  |   -0.12 1741 |   -0.03 1617 |   -4.33 1905 |  Tarleton St.
1728  Kam Burton                =  -0.14      172  |   +1.54  273 |   -1.69 3034 |   -3.09 1810 |  La Salle
1729  Ralfs Rudusans            =  -0.15       87  |   -0.89 2593 |   +0.74  685 |   -3.69 1855 |  Lehigh
1730  Myles Walker              =  -0.15       96  |   -0.17 1806 |   +0.02 1570 |   +0.02 1529 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Amari McCottry            =  -0.15      203  |   -1.11 2743 |   +0.95  507 |   +1.19 1422 |  Saint Louis
1732  Riley Kugel               =  -0.15      182  |   +0.42 1137 |   -0.57 2301 |   +1.68 1384 |  UCF
1733  Aaron Womack III          =  -0.16      105  |   -1.01 2681 |   +0.85  588 |  -11.78 2439 |  Milwaukee
1734  Thomas Bassong            =  -0.16      167  |   -0.25 1900 |   +0.09 1486 |   +4.62 1147 |  Mississippi St.
1735  Ali Diouf                 =  -0.16       81  |   +0.43 1130 |   -0.58 2318 |   -6.86 2084 |  Quinnipiac
1736  Yuto Yamanouchi-Williams  =  -0.16       92  |   -0.49 2168 |   +0.33 1158 |  -10.85 2388 |  Southern Ind.
1737  RJ Greer                  =  -0.16      139  |   +0.78  783 |   -0.94 2653 |   -3.75 1867 |  UNC Greensboro
1738  Denis Badalau             =  -0.17       64  |   -0.78 2493 |   +0.62  818 |   +0.87 1444 |  Towson
1739  Chris Morgan              =  -0.17       85  |   -0.09 1707 |   -0.08 1693 |   -2.94 1798 |  Purdue Fort Wayne
1740  Malik Olafioye            =  -0.17      122  |   -0.30 1957 |   +0.13 1432 |  -10.24 2348 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Keegan Harvey             =  -0.17      209  |   -1.95 3083 |   +1.78  119 |   -5.48 1981 |  Bryant
1742  Chase Konieczny           =  -0.17      186  |   +0.72  832 |   -0.89 2610 |   -6.00 2024 |  FGCU
1743  Katrelle Harmon           =  -0.17      158  |   -0.33 1985 |   +0.16 1401 |   +6.24 1024 |  Creighton
1744  Bryson Lucas              =  -0.17      184  |   +1.41  343 |   -1.59 3001 |   -6.24 2047 |  FGCU
1745  Diego Trejo-Delgado       =  -0.18       72  |   -0.30 1952 |   +0.12 1455 |   -9.05 2274 |  Idaho
1746  Kameron Tinsley           =  -0.18      145  |   +0.44 1116 |   -0.62 2360 |   +0.12 1521 |  IU Indy
1747  Rodrigo Farias            =  -0.18       95  |   -0.01 1612 |   -0.17 1814 |   -2.09 1734 |  West Florida
1748  Kai Simpson               =  -0.18      190  |   -0.33 1987 |   +0.15 1406 |   -8.69 2239 |  Northwestern St.
1749  Alex Mack                 =  -0.18      105  |   -0.56 2237 |   +0.38 1079 |   -9.87 2329 |  Canisius
1750  Malek Gomma               =  -0.18      122  |   -0.20 1837 |   +0.02 1572 |   +1.64 1388 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Devin Williams            =  -0.18      113  |   +0.21 1378 |   -0.39 2093 |   +1.08 1431 |  Seton Hall
1752  Issac Williamson          =  -0.18      130  |   -1.19 2802 |   +1.01  470 |   -3.37 1834 |  UNLV
1753  Jah Hatchett              =  -0.18      147  |   +0.27 1284 |   -0.46 2183 |   +0.33 1501 |  Fairfield
1754  Rickey Bradley            =  -0.18      189  |   -0.54 2212 |   +0.36 1104 |   +0.22 1515 |  VMI
1755  Nino Carter-Smith         =  -0.18       73  |   +0.27 1296 |   -0.45 2173 |   -4.22 1897 |  NIU
1756  Ryan Kalambay             =  -0.18       95  |   -0.81 2521 |   +0.62  807 |   +2.95 1279 |  St. Bonaventure
1757  Curtis Stinson Jr.        =  -0.19      179  |   -0.92 2616 |   +0.73  698 |   -9.19 2280 |  Cleveland St.
1758  Ashley Sims, II           =  -0.19      173  |   +0.20 1386 |   -0.39 2091 |  -12.31 2471 |  Southeastern La.
1759  Sami Pissis               =  -0.19      179  |   -0.09 1719 |   -0.09 1710 |   -0.30 1560 |  Alabama A&M
1760  Brice Dessert             =  -0.19      142  |   -0.13 1755 |   -0.06 1660 |  +12.26  622 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Preston Vandermyde        =  -0.19       95  |   -0.05 1662 |   -0.14 1768 |  -15.17 2636 |  Utah Tech
1762  Amani Lyles               =  -0.19       86  |   -0.15 1776 |   -0.04 1632 |   +6.01 1046 |  Cincinnati
1763  Jermaine Washington       =  -0.19      170  |   -0.04 1654 |   -0.15 1792 |   -7.12 2103 |  New Mexico St.
1764  Didier Maleng             =  -0.19       57  |   -0.82 2534 |   +0.63  804 |  -11.85 2445 |  Southern Ind.
1765  Connor Teasley            =  -0.19       80  |   +0.22 1363 |   -0.41 2119 |  -15.89 2664 |  Bethune-Cookman
1766  Dwayne Pierce             =  -0.20      167  |   +0.62  932 |   -0.82 2557 |   -8.42 2216 |  Grambling
1767  JT Pettigrew              =  -0.20      140  |   +0.44 1109 |   -0.65 2387 |   +1.18 1423 |  Valparaiso
1768  Jack Riley                =  -0.20      190  |   +0.00 1601 |   -0.21 1859 |   -5.40 1974 |  Western Ill.
1769  Sebastian Akins           =  -0.20      125  |   -0.65 2340 |   +0.45 1006 |   -1.59 1687 |  Washington St.
1770  Peter Kramer              =  -0.20      109  |   +0.65  895 |   -0.86 2583 |   -1.57 1685 |  Lehigh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Tiefing Diawara           =  -0.20       70  |   +0.74  810 |   -0.95 2658 |   +5.68 1069 |  South Fla.
1772  Caden Harris              =  -0.20       86  |   -0.13 1752 |   -0.07 1684 |  -11.17 2412 |  North Ala.
1773  Fallou Diagne             =  -0.20       66  |   +0.66  887 |   -0.86 2589 |   -4.36 1909 |  Southern Miss.
1774  Amar Amkou                =  -0.20       78  |   -1.27 2849 |   +1.06  423 |   -3.76 1868 |  North Texas
1775  Derrick Green             =  -0.21      104  |   -1.10 2738 |   +0.90  554 |   -8.46 2220 |  Coastal Carolina
1776  Luke Susko                =  -0.21      106  |   +0.05 1550 |   -0.26 1929 |   -0.92 1627 |  Southern Ill.
1777  Juan Cranford, Jr.        =  -0.21      121  |   +0.44 1110 |   -0.65 2391 |   -1.85 1717 |  Bowling Green
1778  Justin McBride            =  -0.21       82  |   +0.35 1204 |   -0.55 2283 |   +1.32 1412 |  Kentucky
1779  Jayden Thomas             =  -0.21       70  |   +0.15 1443 |   -0.36 2072 |   -6.09 2031 |  North Dakota
1780  TJ Nadeau                 =  -0.21      200  |   -0.17 1803 |   -0.04 1636 |   -4.24 1899 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Junseok Yeo               =  -0.21      176  |   -1.39 2913 |   +1.18  341 |   +6.83  975 |  Seattle U
1782  Tate McCubbin             =  -0.21      153  |   +1.10  505 |   -1.31 2886 |   -5.50 1987 |  UNI
1783  Aaron Ekwere              =  -0.21      159  |   -0.10 1730 |   -0.11 1733 |   -0.21 1551 |  The Citadel
1784  Jordan Pickett            =  -0.21      145  |   -0.59 2273 |   +0.38 1080 |  -11.80 2441 |  SIUE
1785  Kota Suttle Jr.           =  -0.21      102  |   -0.50 2179 |   +0.29 1214 |   -3.08 1809 |  UNLV
1786  Noah Williams             =  -0.21      153  |   -1.27 2851 |   +1.06  431 |   -3.20 1820 |  Bradley
1787  O'Marion Harvey           =  -0.22       70  |   -0.10 1723 |   -0.12 1744 |  -12.02 2457 |  Monmouth
1788  Jacob Beccles             =  -0.22      132  |   -0.07 1693 |   -0.14 1774 |   +0.73 1457 |  Cornell
1789  Josh Scott                =  -0.22      121  |   -0.14 1766 |   -0.07 1686 |   -8.55 2226 |  Lipscomb
1790  Drew Steffe               =  -0.22      143  |   +0.07 1535 |   -0.29 1973 |   -8.25 2197 |  Buffalo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Landon Vanderwarker       =  -0.22       69  |   -0.68 2371 |   +0.46  996 |   -6.94 2089 |  Kent St.
1792  Jaxon Richardson          =  -0.22      125  |   +0.26 1304 |   -0.48 2212 |   +5.07 1115 |  Alabama
1793  Malik Messina-Moore       =  -0.22      187  |   +1.05  550 |   -1.27 2865 |   -3.44 1837 |  Illinois St.
1794  Christian Green           =  -0.22      118  |   -1.24 2836 |   +1.02  458 |   -0.73 1606 |  SFA
1795  Felipe Minzer             =  -0.22      109  |   -0.96 2637 |   +0.73  699 |   -5.99 2023 |  Austin Peay
1796  Tylis Jordan              =  -0.22      237  |   +0.76  792 |   -0.99 2690 |   +6.89  971 |  Georgia Tech
1797  Isaac Taveras             =  -0.22      187  |   -0.80 2511 |   +0.57  865 |   -2.84 1793 |  Southern Miss.
1798  Makhi Leach               =  -0.22      190  |   +1.05  552 |   -1.27 2866 |   +1.76 1375 |  Bowling Green
1799  Pape N'Diaye              =  -0.22       97  |   -0.92 2605 |   +0.69  736 |   -4.13 1890 |  Kansas St.
1800  Jaylen Thompson           =  -0.23      122  |   -1.06 2711 |   +0.83  604 |   +4.28 1173 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Stephaun Walker           =  -0.23      159  |   -0.82 2536 |   +0.59  845 |   -0.52 1586 |  Alabama A&M
1802  Filip Brankovic           =  -0.23       80  |   -0.66 2360 |   +0.44 1021 |   +5.05 1117 |  High Point
1803  Trevor Polite             =  -0.23      145  |   +1.54  280 |   -1.77 3050 |   -2.22 1745 |  NIU
1804  Najimi George             =  -0.23       72  |   -0.10 1731 |   -0.13 1756 |   -1.77 1705 |  Samford
1805  Malik Ferguson            =  -0.24      144  |   -0.49 2162 |   +0.25 1269 |  -21.05 2883 |  Southern U.
1806  Quinton Perkins II        =  -0.24      202  |   +0.64  908 |   -0.88 2598 |   -8.93 2265 |  Mercer
1807  Kaiden Bailey             =  -0.24       65  |   +0.24 1339 |   -0.48 2208 |   +6.83  973 |  Georgia Tech
1808  Hudson Ward               =  -0.24      144  |   +0.66  884 |   -0.90 2615 |   -6.07 2030 |  Idaho
1809  Dace Pleasant             =  -0.24      101  |   -1.46 2948 |   +1.21  318 |   -8.59 2235 |  Omaha
1810  Zach Kinziger             =  -0.24       86  |   +0.27 1287 |   -0.51 2244 |   +6.56  995 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Darryl Simmons II         =  -0.24       75  |   -0.13 1753 |   -0.11 1739 |   +5.36 1088 |  Villanova
1812  Turk Brown                =  -0.25      132  |   +0.61  953 |   -0.85 2581 |   -7.60 2145 |  FGCU
1813  Kajus Kublickas           =  -0.25      195  |   -0.10 1732 |   -0.15 1784 |   -2.62 1781 |  South Dakota
1814  Ty Tabales                =  -0.26      146  |   -0.48 2158 |   +0.23 1301 |   -4.91 1946 |  Bryant
1815  Ladji Coulibaly           =  -0.26       80  |   -0.55 2225 |   +0.29 1206 |   +3.52 1235 |  Seattle U
1816  Julen Iturbe              =  -0.26      157  |   +0.05 1557 |   -0.31 1997 |   -2.58 1778 |  American
1817  Leandro Gysel             =  -0.26      148  |   -0.83 2558 |   +0.57  870 |  -11.37 2419 |  Le Moyne
1818  Tim Franks                =  -0.26      201  |   +0.08 1515 |   -0.35 2043 |   -0.02 1539 |  St. Thomas (MN)
1819  Jacobe Whitted            =  -0.27       75  |   -0.15 1778 |   -0.11 1738 |   -8.57 2228 |  North Ala.
1820  Alexander Daushvili       =  -0.27      146  |   -0.41 2069 |   +0.14 1421 |   -1.68 1697 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Stefanos Spartalis        =  -0.27      187  |   -0.94 2629 |   +0.67  756 |  -12.63 2494 |  Monmouth
1822  Ben Shtolzberg            =  -0.27       90  |   +0.29 1264 |   -0.56 2290 |   +9.55  793 |  Murray St.
1823  Nasir Mann                =  -0.27      249  |   +2.03  122 |   -2.30 3118 |   -7.79 2162 |  Queens (NC)
1824  Isaiah Coleman            =  -0.27      147  |   +0.65  897 |   -0.92 2634 |   +2.26 1339 |  UTSA
1825  Eddrin Bronson            =  -0.27      146  |   -0.48 2152 |   +0.21 1322 |   -0.81 1618 |  The Citadel
1826  Chuck Love III            =  -0.27      103  |   -0.55 2226 |   +0.28 1231 |   -5.51 1989 |  Austin Peay
1827  Troy Henderson            =  -0.27       97  |   -0.25 1902 |   -0.02 1611 |   +6.21 1026 |  Tennessee
1828  Drew Harris               =  -0.27      151  |   -0.06 1672 |   -0.22 1876 |   -0.97 1634 |  Howard
1829  Roger Fabrega Urpina      =  -0.28      219  |   +0.83  725 |   -1.11 2770 |   +0.40 1497 |  Fresno St.
1830  Gabrielius Jokubauskas    =  -0.28      115  |   +0.02 1583 |   -0.30 1984 |   -9.71 2314 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Edwin Daniel              =  -0.28       71  |   -1.00 2673 |   +0.72  708 |   -1.22 1654 |  SFA
1832  Ryan Mela                 =  -0.28      160  |   -0.42 2087 |   +0.15 1419 |   -2.29 1753 |  Providence
1833  Kam Williams              =  -0.28       70  |   -1.04 2700 |   +0.76  667 |   -2.32 1754 |  Kentucky
1834  Evan Mahaffey             =  -0.28      173  |   -0.89 2595 |   +0.62  819 |   +2.52 1316 |  Akron
1835  Shadrak Lasu              =  -0.28      112  |   -0.13 1754 |   -0.15 1787 |   -4.64 1924 |  Eastern Ky.
1836  Marvin Christie III       =  -0.28       74  |   -1.04 2704 |   +0.76  663 |   -5.54 1995 |  Jacksonville St.
1837  DeShawn Gory              =  -0.28      214  |   -0.09 1710 |   -0.19 1845 |  +13.00  575 |  Oregon St.
1838  Jon Mani                  =  -0.28      157  |   -0.52 2192 |   +0.23 1289 |   -6.54 2065 |  UNC Greensboro
1839  Sir Mohammed              =  -0.28       89  |   -0.50 2178 |   +0.22 1308 |   -6.72 2072 |  Penn
1840  Kachi Nzeh                =  -0.28      132  |   -0.49 2163 |   +0.20 1326 |   -7.62 2149 |  Delaware


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Anthony Ruffolo           =  -0.28      228  |   -0.47 2139 |   +0.18 1362 |   -2.96 1800 |  Charleston So.
1842  PHOENIX.WOODSON           =  -0.28       76  |   +0.03 1575 |   -0.31 1999 |   -6.99 2092 |  New Mexico St.
1843  Thomas Zorbas             =  -0.28       80  |   -0.06 1673 |   -0.23 1893 |   -7.27 2112 |  Oral Roberts
1844  Daniil Glazkov            =  -0.29       68  |   -0.98 2657 |   +0.70  730 |   -5.28 1966 |  Vermont
1845  Willan Marie-Anais        =  -0.29      122  |   +0.35 1200 |   -0.64 2378 |   -5.59 2000 |  Abilene Christian
1846  Braelon Green             =  -0.29      157  |   -0.64 2331 |   +0.35 1116 |   +0.25 1509 |  Eastern Mich.
1847  David Simon               =  -0.29      103  |   -0.05 1661 |   -0.24 1911 |  -13.92 2574 |  West Ga.
1848  Jalik Dunkley             =  -0.29      115  |   +0.76  802 |   -1.05 2737 |  -12.99 2517 |  Robert Morris
1849  Jake West                 =  -0.29      259  |   +0.40 1158 |   -0.69 2433 |   +2.02 1357 |  Northwestern
1850  Rashawn Inglemon          =  -0.30      227  |   +1.11  498 |   -1.41 2933 |   -3.67 1853 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Bradyn Hubbard            =  -0.30      130  |   +0.39 1170 |   -0.68 2424 |   -3.72 1866 |  Little Rock
1852  Justin Bolis              =  -0.30      192  |   +0.82  741 |   -1.12 2777 |   -8.16 2187 |  Omaha
1853  Jordan Watford            =  -0.30      198  |   +1.76  196 |   -2.06 3096 |   -8.90 2257 |  Queens (NC)
1854  Veniamin Abosi            =  -0.30      117  |   -1.38 2908 |   +1.08  408 |   +1.47 1402 |  UC Davis
1855  Ashton Williamson         =  -0.31       73  |   -0.08 1700 |   -0.23 1888 |   -6.94 2088 |  Purdue Fort Wayne
1856  Yakhya Diop               =  -0.31      124  |   -0.67 2361 |   +0.36 1102 |   -6.78 2078 |  Mount St. Mary's
1857  Rashaad Williams          =  -0.31      103  |   -0.58 2253 |   +0.27 1249 |   +0.02 1530 |  Ga. Southern
1858  Michelangelo Oberti       =  -0.31      179  |   +0.93  637 |   -1.24 2849 |   +0.20 1516 |  Boston U.
1859  Cam'Ron Fletcher          =  -0.31      119  |   -0.87 2580 |   +0.56  878 |   +9.43  797 |  High Point
1860  Gustav Knudsen            =  -0.31      230  |   -0.93 2626 |   +0.62  806 |   +2.43 1325 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Jordan Ellerbee           =  -0.31      138  |   -0.94 2627 |   +0.63  803 |   +6.61  989 |  Butler
1862  Aiden Disu                =  -0.31      141  |   -1.11 2749 |   +0.80  625 |   -0.87 1622 |  Iona
1863  Max Ortega                =  -0.31       61  |   -0.63 2318 |   +0.32 1171 |  -13.19 2527 |  Loyola Maryland
1864  Kevin Stubblefield Jr     =  -0.31       66  |   -0.14 1768 |   -0.17 1815 |   +0.65 1463 |  Missouri St.
1865  Andy Sigiscar             =  -0.31      121  |   -0.56 2241 |   +0.25 1273 |   +3.66 1223 |  LMU (CA)
1866  Oliver Spence             =  -0.31       82  |   -0.14 1760 |   -0.18 1823 |   -4.86 1942 |  Morgan St.
1867  Max Langenfeld            =  -0.32      192  |   -0.00 1605 |   -0.31 2003 |   -4.98 1949 |  Evansville
1868  Grant Best                =  -0.32      192  |   -0.37 2029 |   +0.06 1529 |   -4.46 1914 |  Air Force
1869  Riley Massey              =  -0.32      197  |   -0.37 2032 |   +0.06 1530 |   -4.64 1925 |  North Dakota St.
1870  D'Aundre Samuels          =  -0.32       81  |   -0.69 2389 |   +0.37 1089 |   +1.48 1399 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Jaeden Roberts            =  -0.32      128  |   -0.11 1739 |   -0.21 1867 |   -8.34 2208 |  Western Caro.
1872  KK Robinson               =  -0.32       84  |   -0.23 1881 |   -0.09 1708 |   -9.56 2306 |  New Mexico St.
1873  Amire Robinson            =  -0.32       76  |   +0.09 1511 |   -0.41 2124 |   -5.68 2008 |  Oral Roberts
1874  Samu Adler                =  -0.32      141  |   -1.75 3045 |   +1.43  230 |   +7.10  955 |  Butler
1875  Ben Brown                 =  -0.33       90  |   -0.53 2203 |   +0.20 1328 |   +0.90 1442 |  Dartmouth
1876  Elias Obenyah             =  -0.33       71  |   -0.61 2295 |   +0.28 1229 |   -1.14 1645 |  Stanford
1877  Malachi Moreno            =  -0.33      163  |   +1.22  430 |   -1.55 2990 |   +1.43 1404 |  Kentucky
1878  Josh Harris               =  -0.33      149  |   +0.54 1022 |   -0.87 2595 |   +3.67 1222 |  Fla. Atlantic
1879  Colt Langdon              =  -0.33       79  |   -0.38 2042 |   +0.05 1541 |   -0.49 1583 |  Marshall
1880  Seth Hubbard              =  -0.34      128  |   -0.43 2099 |   +0.10 1479 |  -10.62 2375 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Mohamed Diakite           =  -0.34      197  |   +0.44 1119 |   -0.78 2513 |   -6.32 2051 |  East Texas A&M
1882  Owen Mackay               =  -0.34      154  |   +0.11 1489 |   -0.44 2166 |  -14.74 2621 |  Utah Tech
1883  Miles Rose                =  -0.34       95  |   +1.14  476 |   -1.48 2954 |   -2.22 1746 |  UAlbany
1884  Binael Basil              =  -0.34       99  |   -0.76 2469 |   +0.42 1034 |  -11.70 2436 |  A&M-Corpus Christi
1885  Ian Imegwu                =  -0.35       74  |   -0.19 1831 |   -0.15 1793 |   -2.65 1784 |  Cornell
1886  Quinn Costello            =  -0.35      191  |   +0.40 1149 |   -0.75 2486 |   +0.23 1512 |  Michigan
1887  Caleb Hollenbeck          =  -0.35      137  |   +1.06  544 |   -1.40 2932 |   +0.58 1472 |  Tennessee Tech
1888  Mambourou Mara            =  -0.35      115  |   -0.17 1800 |   -0.18 1827 |   +2.77 1291 |  Houston Christian
1889  Amir Lindsey              =  -0.35      172  |   +0.15 1446 |   -0.50 2227 |   +2.54 1313 |  Fordham
1890  Benicio Leons             =  -0.35       60  |   +0.55 1013 |   -0.90 2613 |   -8.22 2192 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Kosy Akametu              =  -0.35      110  |   -0.51 2186 |   +0.16 1397 |   -6.16 2038 |  Iona
1892  U-Mier Graham             =  -0.35      217  |   -0.49 2160 |   +0.13 1431 |   -2.02 1728 |  UAlbany
1893  Jalen Harper              =  -0.35       76  |   +0.27 1286 |   -0.63 2367 |   +7.83  907 |  Rhode Island
1894  Tyler Wagner              =  -0.36       61  |   -0.59 2269 |   +0.23 1290 |   -4.55 1919 |  North Dakota
1895  Mason Lee                 =  -0.36      138  |   -0.15 1771 |   -0.21 1869 |   -5.24 1965 |  North Florida
1896  Ethan Greenberg           =  -0.36      110  |   +0.11 1484 |   -0.47 2201 |   -7.23 2107 |  Air Force
1897  Nehemiah Reedus           =  -0.36      106  |   -0.92 2611 |   +0.56  884 |   -9.78 2323 |  Delaware St.
1898  Timotej Malovec           =  -0.36      130  |   +0.16 1438 |   -0.52 2250 |   -6.13 2034 |  Kansas St.
1899  Tate Laczkowski           =  -0.36      146  |   -0.10 1727 |   -0.26 1934 |   -8.18 2189 |  Army West Point
1900  Teshaun Steele            =  -0.36      196  |   -1.21 2815 |   +0.85  591 |   -6.98 2091 |  New Haven


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Babacar Sane              =  -0.37       74  |   -0.01 1616 |   -0.36 2067 |   +7.25  943 |  St. John's (NY)
1902  Caleb Jones               =  -0.37      178  |   +2.16   92 |   -2.53 3135 |   -9.49 2298 |  Queens (NC)
1903  Mac Wrecke                =  -0.37       62  |   -1.08 2725 |   +0.71  720 |  -14.40 2600 |  Green Bay
1904  Brandon Arnold            =  -0.38       78  |   -0.83 2557 |   +0.46  997 |   -0.59 1594 |  Marist
1905  Chase Cormier             =  -0.38      115  |   -0.68 2370 |   +0.30 1197 |   -2.09 1732 |  The Citadel
1906  Cameron Love              =  -0.38       58  |   +0.24 1340 |   -0.61 2359 |   -4.58 1922 |  Kansas City
1907  Ore Odutayo               =  -0.38      195  |   -0.46 2125 |   +0.08 1503 |   -2.46 1766 |  Iona
1908  David Thomas              =  -0.38      217  |   +0.39 1163 |   -0.77 2505 |   +1.81 1371 |  Georgia St.
1909  Bangot Dak                =  -0.38      117  |   -0.67 2364 |   +0.29 1203 |  +14.66  473 |  Vanderbilt
1910  Clayton Parker            =  -0.38      128  |   +1.19  451 |   -1.57 2999 |  -14.67 2614 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Kedrick Curtis            =  -0.38      143  |   +1.12  487 |   -1.50 2964 |   -7.20 2105 |  Sacred Heart
1912  Jaquan Johnson            =  -0.38      130  |   +0.08 1517 |   -0.46 2194 |   +2.50 1321 |  Iowa St.
1913  Zyree Collins             =  -0.38      127  |   -0.93 2619 |   +0.55  899 |   -5.73 2012 |  Austin Peay
1914  Miguel Allen              =  -0.38       66  |   -0.39 2050 |   +0.01 1585 |   -1.69 1698 |  Charlotte
1915  Zion Sensley              =  -0.38      231  |   -0.03 1643 |   -0.35 2051 |   +4.00 1196 |  LMU (CA)
1916  Linus Holmstrom           =  -0.38      143  |   +0.26 1300 |   -0.65 2388 |   -7.49 2133 |  Youngstown St.
1917  SAM.SIMMONS               =  -0.38       72  |   +0.08 1523 |   -0.46 2192 |   -3.96 1882 |  Richmond
1918  Rene D'Amelio             =  -0.38      105  |   -0.52 2189 |   +0.13 1438 |   -6.00 2025 |  California Baptist
1919  Jeremiah Evans            =  -0.38       66  |   -0.62 2304 |   +0.23 1294 |  -13.86 2566 |  Louisiana
1920  Dezdrick Lindsay          =  -0.39      138  |   +0.07 1528 |   -0.46 2191 |   -4.85 1940 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Easton Reagan             =  -0.39      112  |   -1.26 2846 |   +0.87  573 |   -1.80 1709 |  UC Riverside
1922  Dayton Williams           =  -0.39       65  |   -0.54 2215 |   +0.16 1402 |   -0.02 1538 |  Loyola Chicago
1923  Jordan Gabriel            =  -0.39      147  |   -0.13 1756 |   -0.26 1926 |   +0.00 1535 |  Marist
1924  Izaiah Day                =  -0.39       87  |   +0.82  735 |   -1.21 2828 |  -14.92 2628 |  Morehead St.
1925  Aidan Losiewicz           =  -0.39       89  |   +0.03 1570 |   -0.42 2133 |   -9.44 2294 |  New Haven
1926  Vincent Delano            =  -0.39      130  |   -0.62 2309 |   +0.23 1292 |  -10.76 2382 |  Northern Colo.
1927  Keshawn Fisher            =  -0.39      235  |   +0.97  612 |   -1.36 2911 |   -7.10 2101 |  Winthrop
1928  Carson Johnson            =  -0.39      168  |   -0.68 2374 |   +0.29 1211 |  -10.47 2363 |  Denver
1929  Ashton Reynolds           =  -0.39      100  |   -0.47 2149 |   +0.08 1504 |  -10.27 2350 |  Central Conn. St.
1930  Christian Doerr           =  -0.40      181  |   -0.22 1862 |   -0.18 1821 |   +3.34 1245 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Cam Ryans                 =  -0.40       65  |   -0.23 1879 |   -0.17 1807 |   -6.79 2080 |  Austin Peay
1932  Jaheem Webber             =  -0.40      118  |   -0.53 2204 |   +0.13 1433 |   -1.29 1658 |  Southern Ill.
1933  Alessandro Perotti        =  -0.40       93  |   -0.62 2303 |   +0.22 1309 |   -8.23 2194 |  USC Upstate
1934  Dayton Forsythe           =  -0.40       83  |   -0.49 2166 |   +0.09 1489 |   +3.75 1215 |  Oklahoma
1935  Tyler Nelson              =  -0.40      159  |   +1.27  409 |   -1.67 3027 |   +3.36 1243 |  UNCW
1936  John Squire               =  -0.40      167  |   -0.74 2444 |   +0.34 1143 |   -2.29 1752 |  New Hampshire
1937  Gasper Skorjanc           =  -0.40      168  |   -1.63 3011 |   +1.22  314 |   -6.21 2043 |  East Texas A&M
1938  Elijah Saunders           =  -0.41       71  |   -0.18 1822 |   -0.23 1892 |   -5.59 1999 |  Providence
1939  Grant Chamberlain         =  -0.41       62  |   +0.26 1305 |   -0.67 2410 |  -21.14 2885 |  ULM
1940  Makai Kvamme              =  -0.41      210  |   +0.28 1280 |   -0.69 2430 |   -5.15 1961 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Olivier Rioux             =  -0.41       84  |   -0.34 1994 |   -0.07 1685 |   -5.49 1984 |  UC Irvine
1942  Isaiah Abraham            =  -0.41      210  |   +0.16 1427 |   -0.58 2306 |   -2.55 1776 |  Kansas St.
1943  Donovan Oday              =  -0.41      206  |   +0.84  714 |   -1.26 2861 |   -4.03 1884 |  Troy
1944  Eian Elmer                =  -0.41      148  |   -1.08 2727 |   +0.67  762 |   +7.54  926 |  Wisconsin
1945  Randall Pettus II         =  -0.41      176  |   -0.58 2262 |   +0.17 1382 |   -4.77 1934 |  Elon
1946  Patrick Tivnan Jr.        =  -0.41       76  |   -0.44 2110 |   +0.03 1562 |   -0.49 1584 |  Dartmouth
1947  Melvin Bell Jr.           =  -0.42      172  |   -0.50 2176 |   +0.08 1491 |   -5.66 2006 |  North Dakota St.
1948  Robert Jennings           =  -0.42       96  |   -0.59 2271 |   +0.18 1375 |   +0.76 1452 |  Maryland
1949  Marin Petkov              =  -0.42       71  |   -0.60 2287 |   +0.18 1361 |   -2.84 1794 |  Ohio
1950  Tyler Mrus                =  -0.42      133  |   -0.55 2221 |   +0.13 1442 |   -0.60 1595 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Jack Smiley               =  -0.42      199  |   -0.23 1877 |   -0.19 1850 |   -1.18 1649 |  Belmont
1952  Landyn Colyer             =  -0.42      147  |   -0.70 2392 |   +0.28 1237 |   -2.44 1762 |  Middle Tenn.
1953  Nes Emeneke               =  -0.43       68  |   -0.93 2621 |   +0.50  945 |   -5.49 1985 |  UC Irvine
1954  Kwame Evans Jr.           =  -0.43      147  |   -1.19 2806 |   +0.77  656 |   +2.42 1329 |  Villanova
1955  Zion Stanford             =  -0.43      233  |   -0.32 1976 |   -0.10 1725 |   +2.57 1311 |  Towson
1956  Jack Payne                =  -0.43      215  |   -0.42 2081 |   -0.01 1598 |   -8.89 2254 |  Long Beach St.
1957  Samuel Nosakhare          =  -0.43      130  |   -0.55 2227 |   +0.12 1452 |  -17.44 2740 |  Gardner-Webb
1958  John Bol                  =  -0.43      167  |   -0.95 2636 |   +0.52  928 |   -0.06 1546 |  UCF
1959  Ty Davis                  =  -0.43      149  |   +0.89  677 |   -1.32 2891 |   -1.89 1721 |  Samford
1960  Myles Mayfield            =  -0.44      198  |   +0.13 1467 |   -0.57 2299 |  -10.12 2341 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Fredy-Salam Sylla         =  -0.44      127  |   -0.54 2211 |   +0.10 1473 |  -11.01 2401 |  Southern Ind.
1962  SIMMMARTEN.SAADI          =  -0.44       71  |   +0.50 1055 |   -0.94 2652 |   -9.06 2275 |  Central Ark.
1963  Hugo Tidare               =  -0.44      176  |   +0.68  869 |   -1.12 2780 |   -8.83 2248 |  Lipscomb
1964  Uriah Tenette             =  -0.44      172  |   -0.15 1770 |   -0.30 1982 |   +6.06 1037 |  New Mexico
1965  Treyson Anderson          =  -0.44      143  |   +0.37 1185 |   -0.82 2552 |   +6.31 1013 |  Butler
1966  TJ Johnson                =  -0.45      197  |   -0.41 2073 |   -0.03 1622 |   -0.41 1574 |  VMI
1967  Cbo Newton                =  -0.45      103  |   -0.19 1833 |   -0.26 1927 |   -7.31 2115 |  Tennessee Tech
1968  Jose Roberto Tanchyn      =  -0.45      113  |   -0.00 1606 |   -0.45 2170 |   +2.51 1320 |  San Diego
1969  Chace Watley              =  -0.45      200  |   +0.30 1254 |   -0.75 2489 |   -6.50 2062 |  Wofford
1970  Quentin Duncan            =  -0.45       78  |   -0.78 2495 |   +0.33 1144 |  -13.80 2563 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Cameron Wallace           =  -0.45      153  |   +0.29 1266 |   -0.74 2480 |   -4.53 1917 |  Southern Miss.
1972  Trey Campbell             =  -0.45      201  |   -0.73 2431 |   +0.28 1233 |   +0.79 1449 |  Utah
1973  Baboucarr Njie            =  -0.46      129  |   -0.75 2450 |   +0.29 1212 |   -2.25 1749 |  Temple
1974  Kilian Brockhoff          =  -0.46       74  |   -0.25 1897 |   -0.21 1866 |   -4.78 1935 |  Eastern Mich.
1975  Micah Smith               =  -0.46       91  |   -0.23 1885 |   -0.22 1882 |  -11.99 2455 |  West Ga.
1976  Jared Taylor              =  -0.46       99  |   -1.14 2778 |   +0.68  744 |   -9.81 2327 |  Nicholls
1977  Takai Simpkins            =  -0.46      222  |   +0.58  977 |   -1.04 2731 |   -8.08 2177 |  Lipscomb
1978  Zach Matulu               =  -0.46      151  |   +0.03 1578 |   -0.48 2215 |   -1.84 1716 |  UAlbany
1979  JoJo Wallace              =  -0.46       96  |   +0.44 1113 |   -0.90 2614 |   -7.34 2116 |  Sacred Heart
1980  Mikhail Dulkay            =  -0.46       62  |   -0.57 2251 |   +0.11 1465 |  -18.03 2761 |  Louisiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Connor Dubsky             =  -0.46      146  |   +1.06  538 |   -1.52 2978 |   -9.80 2324 |  UNC Asheville
1982  Jaylen Benard             =  -0.46      189  |   -0.03 1645 |   -0.43 2150 |   -6.17 2040 |  Longwood
1983  Jordan Clark              =  -0.46      120  |   -0.66 2352 |   +0.20 1338 |  -12.32 2473 |  Montana
1984  Jamar Livingston          =  -0.46       96  |   -0.75 2457 |   +0.29 1213 |   -8.33 2205 |  Youngstown St.
1985  Lyndell Buckingham Jr.    =  -0.46       77  |   -0.20 1842 |   -0.27 1940 |  -15.37 2648 |  Jacksonville
1986  Mikey Williams            =  -0.47       98  |   -1.51 2967 |   +1.05  441 |   -7.63 2150 |  Sacramento St.
1987  Krystian Lewis            =  -0.47      240  |   -0.21 1859 |   -0.25 1924 |   -4.23 1898 |  Tulane
1988  Felipe Quinones           =  -0.47      177  |   +0.60  966 |   -1.06 2746 |   +1.48 1401 |  Fla. Atlantic
1989  Zach Howell               =  -0.47      197  |   +0.92  649 |   -1.39 2926 |   +0.28 1506 |  Bowling Green
1990  Keller Hanson             =  -0.47       60  |   -1.27 2852 |   +0.80  626 |   -7.46 2128 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Peyton Heiss              =  -0.47      125  |   -0.66 2355 |   +0.19 1345 |   -1.36 1663 |  IU Indy
1992  Ndewedo Newbury           =  -0.47       99  |   -1.02 2688 |   +0.55  900 |   +3.03 1265 |  San Francisco
1993  Cameron Grant             =  -0.47      179  |   +0.31 1244 |   -0.79 2530 |   -6.80 2081 |  UNC Greensboro
1994  Michael Collins           =  -0.48       73  |   +0.16 1437 |   -0.63 2374 |   -0.41 1573 |  Lamar University
1995  Tamaje Izuagbe            =  -0.48       78  |   +1.07  531 |   -1.55 2987 |   -4.68 1928 |  Purdue Fort Wayne
1996  Brandon Rechsteiner       =  -0.48      261  |   -0.01 1620 |   -0.46 2199 |   -3.81 1872 |  Kansas St.
1997  ArDarius Grayson          =  -0.48      149  |   +0.80  757 |   -1.28 2871 |  -14.37 2598 |  Weber St.
1998  Jalen Lyn                 =  -0.48      126  |   +0.45 1104 |   -0.93 2637 |   -5.83 2016 |  Little Rock
1999  Trey Boyd III             =  -0.48       80  |   -0.30 1951 |   -0.18 1830 |  -12.48 2480 |  Hofstra
2000  Isaiah Carroll            =  -0.48       66  |   -0.34 2001 |   -0.14 1762 |   -9.77 2320 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Isaac Dye                 =  -0.48      145  |   +0.89  668 |   -1.38 2917 |   -6.17 2039 |  Abilene Christian
2002  Logan Woods               =  -0.48      190  |   +0.05 1548 |   -0.53 2265 |  -11.43 2423 |  Niagara
2003  Joshua Obiora             =  -0.48      147  |   +0.10 1498 |   -0.58 2311 |   -6.46 2059 |  Delaware St.
2004  Mohamed Sankhe            =  -0.48       59  |   -0.82 2545 |   +0.34 1130 |   -7.43 2126 |  Washington St.
2005  Will Davies               =  -0.48      216  |   +0.72  829 |   -1.21 2826 |   -1.08 1639 |  Vermont
2006  Quinn Gibson              =  -0.49      152  |   +0.62  929 |   -1.11 2771 |   -2.39 1757 |  Cornell
2007  Bobby Montgomery Jr.      =  -0.49      155  |   -1.04 2703 |   +0.56  886 |   -4.66 1926 |  Binghamton
2008  Brock Felder              =  -0.49       66  |   +1.02  578 |   -1.51 2969 |  -13.86 2567 |  Weber St.
2009  Jalyke Gaines-Wyatt       =  -0.49      254  |   +0.58  983 |   -1.07 2748 |   -4.35 1908 |  Southern Miss.
2010  DeAndre Craig             =  -0.49      149  |   +0.58  975 |   -1.08 2754 |   -3.69 1857 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Pharrel Payne             =  -0.49      197  |   -0.35 2004 |   -0.15 1782 |   +0.29 1505 |  Maryland
2012  Connor Dow                =  -0.49       87  |   +0.10 1495 |   -0.60 2336 |   -7.43 2125 |  Oral Roberts
2013  MJ Williams               =  -0.50      179  |   +0.58  979 |   -1.08 2757 |   -6.81 2082 |  Longwood
2014  Jordan Brathwaite         =  -0.50      208  |   -0.64 2323 |   +0.14 1424 |   -7.65 2152 |  Yale
2015  Andrej Shoshkikj          =  -0.50      142  |   +0.28 1278 |   -0.78 2514 |   +5.12 1113 |  South Fla.
2016  Declan Wucherpfennig      =  -0.50      195  |   -1.24 2832 |   +0.74  694 |   -0.86 1621 |  Fairfield
2017  MJ Russell                =  -0.50      122  |   -0.33 1978 |   -0.18 1818 |   -1.11 1641 |  SFA
2018  Jackson Paveletzke        =  -0.50      194  |   +0.35 1195 |   -0.85 2580 |   +1.11 1428 |  Ohio
2019  Brooklyn Hicks            =  -0.51      145  |   -0.59 2280 |   +0.09 1487 |   -4.74 1931 |  CSUN
2020  Jackson Kiss              =  -0.51      132  |   -0.44 2104 |   -0.07 1680 |   -2.73 1786 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Kjay Bradley              =  -0.51      167  |   +0.21 1377 |   -0.72 2456 |   -0.35 1566 |  CSU Bakersfield
2022  Alfredo Addesa            =  -0.51       69  |   -0.41 2075 |   -0.10 1711 |   -7.62 2148 |  Lehigh
2023  Max Gaspa                 =  -0.51      136  |   -0.47 2142 |   -0.04 1635 |   -4.13 1889 |  Bradley
2024  Cameron Holmes            =  -0.51      121  |   +0.18 1411 |   -0.69 2431 |   +4.39 1162 |  Arizona
2025  Jalen Haynes              =  -0.51       66  |   -0.63 2315 |   +0.12 1460 |   -1.87 1719 |  Dayton
2026  Bol Dengdit               =  -0.51      161  |   -0.28 1940 |   -0.23 1889 |   -0.05 1544 |  Hawaii
2027  Duor Duor                 =  -0.51      108  |   -0.80 2517 |   +0.29 1207 |  -11.86 2448 |  N.C. Central
2028  Sentinel Moore            =  -0.51      134  |   -0.07 1688 |   -0.44 2163 |   -5.31 1967 |  Campbell
2029  Cole Kirouac              =  -0.51       74  |   -0.46 2134 |   -0.05 1647 |   +0.60 1468 |  Georgia Tech
2030  Felipe Patino             =  -0.51      102  |   -0.35 2012 |   -0.16 1799 |  -15.78 2658 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Julian Adigun             =  -0.51       57  |   -0.12 1746 |   -0.39 2096 |  -11.28 2416 |  Harvard
2032  Bryson Wheatfall          =  -0.51       80  |   -0.86 2575 |   +0.35 1125 |  -12.52 2482 |  A&M-Corpus Christi
2033  Tama Isaac                =  -0.51      126  |   -0.70 2398 |   +0.19 1351 |   -5.14 1959 |  UC Irvine
2034  Xavier Booker             =  -0.52       94  |   -0.46 2133 |   -0.05 1652 |   +3.68 1221 |  UCLA
2035  DJ Shine                  =  -0.52      177  |   -0.49 2167 |   -0.03 1616 |   -3.62 1849 |  West Florida
2036  Mason Fuentes             =  -0.52       57  |   -0.82 2540 |   +0.30 1195 |  -20.20 2844 |  Stetson
2037  Farouk Muntari            =  -0.52       72  |   -1.00 2675 |   +0.48  972 |   -6.14 2035 |  Delaware St.
2038  Eoin Dillon               =  -0.52      109  |   -0.37 2025 |   -0.15 1795 |   -2.64 1783 |  Belmont
2039  Brandon McCreesh          =  -0.52      184  |   -1.25 2839 |   +0.72  707 |  -12.61 2490 |  UIW
2040  Jaden Zimmerman           =  -0.52       81  |   +0.14 1457 |   -0.66 2403 |   +5.92 1052 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Sebastian Robinson        =  -0.53      117  |   +0.96  620 |   -1.48 2956 |  -12.26 2466 |  A&M-Corpus Christi
2042  Huascar Cuevas            =  -0.53       63  |   -0.73 2437 |   +0.21 1321 |   -1.87 1720 |  FIU
2043  Rickey Ballard            =  -0.53      155  |   +1.19  450 |   -1.72 3044 |   -8.59 2233 |  Queens (NC)
2044  Arop Arop                 =  -0.53       59  |   -0.02 1630 |   -0.51 2234 |  -10.74 2380 |  Nicholls
2045  Ray Adams                 =  -0.53       78  |   +0.19 1395 |   -0.72 2466 |   +2.27 1338 |  Seattle U
2046  Isaiah Wilks              =  -0.53       72  |   -0.82 2539 |   +0.29 1204 |  -17.61 2748 |  Louisiana
2047  Noah Treadwell            =  -0.53      153  |   -0.60 2294 |   +0.07 1509 |   -5.48 1983 |  South Carolina St.
2048  Ethan Marten-Coney        =  -0.53       67  |   -0.53 2202 |   -0.01 1595 |  -14.84 2625 |  Bucknell
2049  ND Okafor                 =  -0.54      120  |   -1.44 2937 |   +0.90  544 |   +2.42 1328 |  Mississippi St.
2050  Victor Valdes             =  -0.54      142  |   +0.22 1358 |   -0.76 2497 |   +5.25 1096 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Anquan Boldin Jr.         =  -0.54      118  |   +0.11 1482 |   -0.65 2394 |  -12.14 2463 |  Stonehill
2052  Danilo Jovanovich         =  -0.54      195  |   -0.22 1874 |   -0.32 2012 |  -13.72 2553 |  Milwaukee
2053  Roddy Gayle Jr.           =  -0.54      195  |   -0.26 1919 |   -0.28 1961 |   -0.41 1575 |  Michigan
2054  Caleb Zhu                 =  -0.54      107  |   -0.82 2531 |   +0.27 1240 |   -4.53 1918 |  Elon
2055  Jamari Piercy             =  -0.55      131  |   -1.41 2926 |   +0.86  581 |  -17.37 2737 |  Coppin St.
2056  Cooper Kesler             =  -0.55      199  |   -0.22 1873 |   -0.32 2015 |   -7.02 2094 |  Lafayette
2057  Aiden Derkack             =  -0.55      212  |   -0.14 1764 |   -0.41 2114 |   +2.33 1334 |  Dayton
2058  Derek Goodman             =  -0.55      186  |   +0.11 1481 |   -0.66 2397 |  -10.81 2386 |  Mercer
2059  Dylan Bordon              =  -0.55      210  |   -0.74 2447 |   +0.20 1339 |   +1.90 1364 |  San Francisco
2060  Seth Amunrud              =  -0.55       59  |   -0.82 2541 |   +0.27 1238 |   -6.06 2028 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Justin Houser             =  -0.55      115  |   +0.02 1585 |   -0.57 2302 |   -8.23 2195 |  FGCU
2062  Adante’ Holiman           =  -0.55      169  |   +0.61  946 |   -1.16 2803 |   +1.95 1361 |  Old Dominion
2063  Demar Burton              =  -0.55       66  |   -0.26 1917 |   -0.29 1977 |  -30.40 3079 |  Eastern Ill.
2064  Tim Hall Jr.              =  -0.55       78  |   -1.04 2697 |   +0.48  970 |   -7.27 2114 |  West Florida
2065  Austin Ball               =  -0.55       67  |   -0.69 2387 |   +0.14 1427 |   -8.31 2201 |  Eastern Ky.
2066  Ogbe Uagboe               =  -0.56       94  |   -0.55 2222 |   -0.01 1597 |  -10.52 2365 |  Cleveland St.
2067  Erik Taylor               =  -0.56       95  |   -0.21 1849 |   -0.35 2049 |  -12.69 2496 |  Presbyterian
2068  Ruey Ruey                 =  -0.56      131  |   -0.41 2077 |   -0.14 1776 |  -11.92 2450 |  Niagara
2069  Malik Abdullahi           =  -0.56      138  |   -0.50 2180 |   -0.05 1653 |   -2.81 1791 |  Princeton
2070  Ky Pernell                =  -0.56       72  |   +0.20 1388 |   -0.76 2495 |   +7.56  925 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  PJ Farmer                 =  -0.56      101  |   +0.85  705 |   -1.41 2938 |   -8.35 2210 |  Southeast Mo. St.
2072  Trey Beamer               =  -0.56      204  |   -0.44 2105 |   -0.13 1753 |   +1.30 1414 |  FIU
2073  Adam Oumiddoch            =  -0.56      112  |   +0.50 1061 |   -1.06 2744 |   +4.40 1161 |  Villanova
2074  Matthew Hampton           =  -0.56      191  |   -0.36 2020 |   -0.20 1858 |   -0.90 1624 |  Chattanooga
2075  Alec Squires              =  -0.57       95  |   +0.31 1248 |   -0.88 2599 |   -0.30 1558 |  South Dakota St.
2076  Cam Gillus                =  -0.57      205  |   -0.90 2598 |   +0.34 1141 |   -1.37 1664 |  Howard
2077  Samuel Mbingazo           =  -0.57       88  |   -0.22 1871 |   -0.35 2042 |  -14.63 2612 |  Jacksonville
2078  Bukky Oboye               =  -0.57      120  |   +0.16 1429 |   -0.73 2472 |   +2.81 1289 |  Auburn
2079  Doyel Cockrill III        =  -0.57      189  |   -0.67 2362 |   +0.10 1480 |   -7.40 2121 |  Nicholls
2080  Chance Puryear            =  -0.57      138  |   -0.10 1722 |   -0.48 2207 |   -5.51 1988 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Duran Parish              =  -0.58       67  |   -1.23 2829 |   +0.66  779 |  -24.07 2970 |  Southern U.
2082  Raúl Villar               =  -0.58      153  |   -0.13 1751 |   -0.45 2175 |   -6.28 2050 |  Elon
2083  Abdou Toure               =  -0.58       85  |   -0.22 1872 |   -0.36 2066 |   +7.18  951 |  Arkansas
2084  Sam Donald                =  -0.58      267  |   +0.93  642 |   -1.51 2968 |  -11.60 2434 |  Bellarmine
2085  Larry Hughes II           =  -0.58       96  |   -1.10 2732 |   +0.52  931 |  -10.55 2369 |  Sacramento St.
2086  Jackson Cooper            =  -0.58      169  |   -0.40 2062 |   -0.18 1826 |   -4.72 1930 |  Indiana St.
2087  Kelvin Amoako             =  -0.58      159  |   -0.18 1817 |   -0.40 2111 |   -7.64 2151 |  Youngstown St.
2088  Brock Vice                =  -0.59      176  |   +0.65  894 |   -1.24 2852 |   -5.67 2007 |  Kansas St.
2089  Ryan Agarwal              =  -0.59      167  |   -0.71 2407 |   +0.12 1448 |   +0.02 1528 |  Loyola Chicago
2090  Jordan Cain               =  -0.59       71  |   -1.21 2814 |   +0.62  810 |   -8.17 2188 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Dalman Alexander          =  -0.59      119  |   -0.29 1942 |   -0.30 1987 |  -14.75 2622 |  Morehead St.
2092  Mason Watkins             =  -0.59      177  |   -1.78 3053 |   +1.19  330 |  -10.89 2392 |  North Florida
2093  Justin Burns              =  -0.59      100  |   -0.57 2243 |   -0.02 1610 |   +0.69 1462 |  Drake
2094  Owen Larson               =  -0.59      202  |   -0.59 2267 |   -0.00 1593 |   -0.28 1557 |  Drake
2095  Tyler Kropp               =  -0.59      115  |   -1.13 2764 |   +0.54  911 |   -3.14 1814 |  Washington St.
2096  Truman Claytor IV         =  -0.59      282  |   -0.98 2656 |   +0.39 1066 |   -2.23 1747 |  Ga. Southern
2097  Bryson Cokley             =  -0.59      168  |   -0.20 1840 |   -0.40 2100 |   -5.19 1963 |  Elon
2098  Freddie Dilione V         =  -0.59      153  |   -1.78 3052 |   +1.19  337 |   +5.23 1099 |  Georgia
2099  Brady Shoulders           =  -0.59      219  |   +0.19 1398 |   -0.79 2525 |   -9.92 2333 |  Mercer
2100  Jacob Daniels             =  -0.60      174  |   +0.18 1407 |   -0.78 2515 |   -6.26 2048 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  AJ Clark                  =  -0.60       58  |   -0.51 2185 |   -0.09 1699 |   -5.52 1992 |  VMI
2102  AJ Patterson              =  -0.60      105  |   -0.05 1670 |   -0.55 2274 |   -8.58 2232 |  Air Force
2103  Japhet Moupadele          =  -0.60      118  |   -0.73 2425 |   +0.12 1449 |   -9.81 2326 |  Youngstown St.
2104  Jack Medalie              =  -0.61       67  |   -0.16 1797 |   -0.44 2159 |  -13.72 2554 |  Stonehill
2105  Solomon Ominu             =  -0.61       78  |   -1.03 2692 |   +0.43 1028 |  -13.87 2569 |  LSU New Orleans
2106  Ja'Corey Lipkins          =  -0.61      149  |   -0.47 2147 |   -0.14 1761 |  -10.55 2370 |  UNC Asheville
2107  Jordyn Buchanan           =  -0.61      125  |   -0.45 2117 |   -0.16 1801 |   -1.61 1693 |  East Carolina
2108  Trey Lewis                =  -0.61      112  |   -0.06 1675 |   -0.55 2286 |  -12.31 2470 |  Ball St.
2109  Trey Harris III           =  -0.61      101  |   +0.23 1348 |   -0.84 2575 |   -5.91 2021 |  Tarleton St.
2110  Tyrin Jones               =  -0.62      239  |   +0.13 1464 |   -0.75 2490 |   -2.14 1739 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Michael Montano           =  -0.62       62  |   -0.29 1947 |   -0.33 2023 |  -12.27 2468 |  Southern Miss.
2112  Dusan Eric                =  -0.63       77  |   -0.72 2423 |   +0.10 1477 |  -10.78 2384 |  Manhattan
2113  Kingston McKoy            =  -0.63      106  |   -0.78 2490 |   +0.15 1407 |   -9.47 2296 |  Colgate
2114  Quaran McPherson          =  -0.63      122  |   -0.65 2341 |   +0.02 1569 |  -14.17 2591 |  ULM
2115  Jaevian Alston            =  -0.63       59  |   -0.35 2013 |   -0.28 1956 |  -16.24 2682 |  Coastal Carolina
2116  Da'Mori Lytch             =  -0.63      109  |   +0.01 1591 |   -0.64 2384 |   -4.51 1916 |  App State
2117  JaJuan Nicholls           =  -0.63      142  |   -0.95 2634 |   +0.32 1174 |  -14.68 2616 |  Southern Utah
2118  Demetrius Lilley          =  -0.63      186  |   +0.29 1268 |   -0.92 2635 |   -2.09 1733 |  Binghamton
2119  DaCory Porter             =  -0.64       59  |   +0.08 1516 |   -0.72 2460 |   -3.18 1818 |  Eastern Mich.
2120  Amar Hot                  =  -0.64      101  |   +0.34 1212 |   -0.98 2682 |  -11.55 2430 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Thomas Batties II         =  -0.64      186  |   -1.11 2744 |   +0.47  983 |   -7.34 2118 |  Harvard
2122  Noah Shelby               =  -0.64      195  |   +0.01 1596 |   -0.65 2390 |   +0.54 1477 |  UT Arlington
2123  Jozohn Price              =  -0.64       72  |   -0.20 1845 |   -0.44 2155 |  -16.20 2678 |  N.C. Central
2124  Momo Nkugwa               =  -0.64      136  |   +0.51 1043 |   -1.15 2798 |   -4.89 1945 |  Vermont
2125  Alier Maluk               =  -0.64       58  |   -0.09 1709 |   -0.55 2280 |  -11.55 2429 |  McNeese
2126  Bennett Basich            =  -0.64      108  |   -0.60 2288 |   -0.04 1637 |   -5.50 1986 |  NIU
2127  Cole Scherer              =  -0.64      168  |   -0.41 2068 |   -0.23 1899 |  -12.34 2476 |  Eastern Wash.
2128  Evan Ramsey               =  -0.64       92  |   -0.70 2399 |   +0.06 1524 |  -10.99 2398 |  Wofford
2129  Chance Trujillo           =  -0.64      186  |   -0.84 2562 |   +0.19 1342 |   -0.42 1576 |  Hawaii
2130  Jordan Stiemke            =  -0.64      253  |   +0.21 1368 |   -0.86 2586 |   -6.38 2054 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Zion Wilburn              =  -0.65       61  |   -0.18 1825 |   -0.46 2195 |   -1.46 1675 |  Georgia St.
2132  Landon Clark              =  -0.65      172  |   -0.06 1677 |   -0.59 2323 |   -3.30 1826 |  Princeton
2133  Anthony Gause             =  -0.65       86  |   -0.13 1757 |   -0.52 2248 |  -23.01 2942 |  Prairie View
2134  Davis Kern                =  -0.66      145  |   +0.21 1376 |   -0.86 2590 |   -0.90 1623 |  South Dakota St.
2135  Isaiah Alexander          =  -0.66      162  |   -0.55 2233 |   -0.10 1727 |   -3.71 1863 |  West Florida
2136  Jordyn Kee                =  -0.66       68  |   -0.89 2588 |   +0.23 1304 |  -12.99 2518 |  Radford
2137  Nic Codie                 =  -0.66       90  |   -1.35 2895 |   +0.69  733 |   +2.23 1340 |  SMU
2138  AJ Abrams                 =  -0.66      134  |   -0.39 2054 |   -0.27 1945 |  -22.74 2935 |  Mississippi Val.
2139  Desmond Bellot Jr         =  -0.66       63  |   -1.12 2753 |   +0.46  995 |   -5.52 1990 |  Fordham
2140  Jackson Holcombe          =  -0.66      163  |   -1.26 2844 |   +0.60  844 |   -0.50 1585 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Cade Bennett              =  -0.66       83  |   +0.83  728 |   -1.49 2959 |  -15.77 2656 |  Northern Ariz.
2142  Cameron Williams          =  -0.66       78  |   +0.58  981 |   -1.24 2854 |  -10.88 2391 |  Kent St.
2143  Tristan Vukotic           =  -0.67       57  |   -0.25 1906 |   -0.41 2126 |   -7.83 2164 |  Rice
2144  Armonii Benjamin          =  -0.67       78  |   -0.61 2297 |   -0.06 1667 |  -26.22 3026 |  Southern U.
2145  Trevor Roe                =  -0.67      176  |   -0.40 2063 |   -0.27 1942 |  -13.86 2568 |  Le Moyne
2146  Demari Williams           =  -0.67       73  |   +0.16 1428 |   -0.83 2570 |   -3.96 1881 |  UTSA
2147  Lucas Toukam              =  -0.67      151  |   -0.07 1683 |   -0.60 2346 |  -14.34 2597 |  Northern Ariz.
2148  Dalton Scantlebury        =  -0.67      102  |   -0.17 1808 |   -0.50 2226 |   -5.52 1991 |  Penn
2149  Jeremiah Jenkins          =  -0.67      206  |   -0.48 2154 |   -0.19 1846 |   -2.16 1741 |  Brown
2150  Luka Skoric               =  -0.67      107  |   -0.76 2462 |   +0.08 1492 |   +3.01 1270 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Zsombor Maronka           =  -0.67      101  |   +0.36 1193 |   -1.03 2725 |   +7.37  936 |  St. John's (NY)
2152  Wyatt Triestman           =  -0.68       90  |   -0.74 2446 |   +0.07 1516 |   -8.45 2218 |  Maine
2153  Will Shortt               =  -0.68      132  |   -0.74 2442 |   +0.06 1522 |  -12.14 2462 |  Northern Ky.
2154  Kaiden Myers              =  -0.68       59  |   -0.33 1983 |   -0.35 2044 |   -6.77 2077 |  Rice
2155  Charles Barnes            =  -0.68      126  |   +0.09 1508 |   -0.77 2502 |   -8.00 2171 |  UNC Greensboro
2156  Owen Kelly                =  -0.68      161  |   -0.71 2401 |   +0.03 1563 |   -6.46 2057 |  Lafayette
2157  Cheick Sylla              =  -0.68       64  |   -0.28 1935 |   -0.40 2110 |   -2.49 1770 |  Massachusetts
2158  Jotham Nweke              =  -0.68       94  |   -0.09 1717 |   -0.59 2326 |   +0.25 1510 |  Old Dominion
2159  Tony Williams             =  -0.68      150  |   -0.79 2505 |   +0.11 1467 |   -1.34 1661 |  Fairfield
2160  Kevin Kearney             =  -0.68       81  |   -0.23 1876 |   -0.46 2189 |  -16.21 2680 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Nick Coval                =  -0.68       72  |   -1.17 2789 |   +0.49  964 |   +0.52 1482 |  Davidson
2162  Levi Valdo                =  -0.69      128  |   +0.23 1349 |   -0.92 2629 |   -9.76 2318 |  UNI
2163  Jaden Newell              =  -0.69       70  |   +0.38 1175 |   -1.07 2749 |  -17.78 2754 |  Jacksonville
2164  Richie Rosa               =  -0.69      108  |   -1.25 2842 |   +0.56  877 |  -17.08 2724 |  Rider
2165  Jeremy Lorenz             =  -0.69      230  |   +0.06 1542 |   -0.75 2485 |   -0.48 1581 |  St. Thomas (MN)
2166  CJ Happy                  =  -0.69       79  |   -1.20 2811 |   +0.51  935 |   -5.02 1951 |  Princeton
2167  Samuel Obenjo             =  -0.69      148  |   -0.83 2549 |   +0.13 1430 |  -15.17 2635 |  Robert Morris
2168  Andrej Acimovic           =  -0.70       74  |   -0.09 1705 |   -0.61 2353 |   -2.75 1789 |  Missouri St.
2169  Daniel Rouzan             =  -0.70      112  |   +0.01 1595 |   -0.71 2448 |  -17.71 2751 |  Bethune-Cookman
2170  Josh Akpovwa              =  -0.70       64  |   -1.06 2714 |   +0.36 1103 |  -26.35 3031 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Jalen Langsy              =  -0.70      293  |   +0.27 1288 |   -0.97 2680 |   -2.44 1763 |  South Alabama
2172  Tyler McKinley            =  -0.70       87  |   -0.60 2292 |   -0.10 1721 |   -1.31 1659 |  Charlotte
2173  Jaylan Ouwinga            =  -0.71      188  |   -1.07 2718 |   +0.36 1107 |   -3.18 1817 |  Toledo
2174  Dhani Miller              =  -0.71      140  |   -0.92 2618 |   +0.21 1316 |   -8.24 2196 |  Kent St.
2175  Tyler Weaver              =  -0.71       72  |   -0.09 1711 |   -0.62 2364 |   -5.85 2019 |  Utah Valley
2176  Cameron Elwer             =  -0.71      102  |   +0.15 1449 |   -0.86 2587 |   +1.41 1406 |  Furman
2177  Justin Moore              =  -0.71      143  |   -0.85 2566 |   +0.14 1428 |   -9.80 2325 |  Hofstra
2178  Javon Bennett             =  -0.71       63  |   +0.25 1324 |   -0.96 2672 |   -0.74 1608 |  Gonzaga
2179  Jeremiah Kwarteng         =  -0.72      148  |   -0.98 2653 |   +0.26 1252 |   -5.37 1970 |  Morgan St.
2180  Julius Halaifonua         =  -0.72      149  |   -0.25 1909 |   -0.46 2197 |   +4.46 1159 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Zoumana Traore            =  -0.72      156  |   -2.02 3094 |   +1.30  277 |   -8.81 2246 |  New Haven
2182  DJ Dudley                 =  -0.72      146  |   -0.62 2305 |   -0.10 1724 |  -12.06 2460 |  New Mexico St.
2183  Tucker Anderson           =  -0.72       98  |   -0.17 1807 |   -0.55 2275 |   -9.22 2284 |  Central Ark.
2184  Stef van Bussel           =  -0.72      132  |   +0.66  889 |   -1.38 2920 |   -3.04 1804 |  South Dakota
2185  Mateo Esmeraldo           =  -0.73      258  |   +0.35 1197 |   -1.08 2755 |   -9.30 2286 |  Lipscomb
2186  Tim Walker                =  -0.73      128  |   -0.83 2547 |   +0.10 1476 |   -9.03 2273 |  New Haven
2187  Jacob Furphy              =  -0.73       86  |   +0.29 1260 |   -1.02 2719 |   +0.60 1469 |  Boston College
2188  Matthew Zobrist           =  -0.73       84  |   -0.19 1835 |   -0.53 2264 |   -5.84 2018 |  Belmont
2189  Tuscan Onuoha             =  -0.73       63  |   -0.85 2568 |   +0.11 1462 |  -24.09 2971 |  Florida A&M
2190  Justin McCarter           =  -0.74       90  |   -0.36 2019 |   -0.37 2080 |   -8.41 2214 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Will Feagles              =  -0.74       88  |   +0.20 1381 |   -0.94 2651 |   -1.91 1722 |  William & Mary
2192  Davee Flowers             =  -0.74      109  |   -0.38 2045 |   -0.36 2061 |  -11.58 2432 |  Western Ill.
2193  Marcus Whitlock           =  -0.74      136  |   +0.49 1068 |   -1.23 2841 |   -3.83 1873 |  Middle Tenn.
2194  James Morrow              =  -0.74      104  |   -0.49 2164 |   -0.25 1923 |  -14.48 2604 |  Jacksonville
2195  Carlos Varela             =  -0.74      170  |   -0.40 2065 |   -0.34 2032 |  -13.13 2525 |  UMBC
2196  Mathis Courbon            =  -0.74      101  |   -1.09 2729 |   +0.35 1127 |   +5.88 1056 |  Murray St.
2197  Elijah Brooks             =  -0.75      109  |   -0.40 2064 |   -0.35 2040 |   -8.64 2237 |  FGCU
2198  Meechie White             =  -0.75       94  |   -0.45 2119 |   -0.30 1990 |   -7.25 2110 |  Indiana St.
2199  Gage Howard               =  -0.75      105  |   -0.77 2483 |   +0.02 1568 |  -11.83 2444 |  Loyola Maryland
2200  CJ Geathers               =  -0.76       74  |   +1.35  368 |   -2.11 3099 |   -3.00 1803 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Gregory Lawson            =  -0.76       62  |   -0.58 2252 |   -0.18 1832 |   -6.47 2060 |  Eastern Mich.
2202  Cristian Sanon            =  -0.76      131  |   -0.99 2662 |   +0.23 1299 |  -13.70 2551 |  N.C. Central
2203  Axton Perry               =  -0.76       87  |   +0.39 1171 |   -1.15 2796 |  -11.02 2402 |  Southeast Mo. St.
2204  Jaiun Simon               =  -0.76       80  |   -0.72 2422 |   -0.04 1631 |   -1.45 1674 |  Dayton
2205  Liam Koelsch              =  -0.76      111  |   +0.05 1555 |   -0.81 2548 |   -9.57 2307 |  Northeastern
2206  Sasha Savkov              =  -0.76      176  |   -0.37 2023 |   -0.40 2107 |   -1.21 1653 |  UT Martin
2207  Uchenna Amene             =  -0.77       63  |   -0.65 2344 |   -0.11 1736 |  -10.28 2351 |  Central Mich.
2208  Tylon Chatman             =  -0.77      163  |   -0.49 2159 |   -0.28 1963 |   -9.77 2322 |  UNC Asheville
2209  Colby Garland             =  -0.77      186  |   -0.92 2604 |   +0.15 1414 |   +3.04 1262 |  Georgia Tech
2210  Elhadji Diallo            =  -0.77       84  |   -1.51 2966 |   +0.74  696 |   -3.71 1861 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Jalin Holland             =  -0.77      163  |   -0.92 2610 |   +0.15 1418 |   -2.45 1765 |  Colorado
2212  Alec Anigbata             =  -0.77      167  |   -1.34 2886 |   +0.57  868 |   -0.53 1588 |  Utah
2213  Davis Molnar              =  -0.77       65  |   -1.54 2979 |   +0.77  655 |   -2.52 1774 |  Furman
2214  Alexander Lesburt Jr.     =  -0.77      185  |   -0.67 2363 |   -0.11 1728 |   -6.76 2076 |  Merrimack
2215  Elton James               =  -0.77       83  |   +0.22 1356 |   -1.00 2698 |   -7.27 2113 |  Ga. Southern
2216  Abdou Khadre Kébé         =  -0.78      192  |   +0.04 1565 |   -0.81 2551 |   -9.76 2319 |  Mount St. Mary's
2217  Nas Hart                  =  -0.78      153  |   -0.29 1946 |   -0.48 2214 |   -3.67 1854 |  Quinnipiac
2218  Arterio Morris            =  -0.78       80  |   -0.78 2488 |   +0.00 1591 |  -19.40 2813 |  Tennessee St.
2219  Ethan Griffin             =  -0.78       93  |   -1.27 2847 |   +0.49  963 |  -23.97 2966 |  Alcorn
2220  Julius Clark              =  -0.78       66  |   -1.01 2677 |   +0.23 1303 |  -14.25 2595 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Jayden Williams           =  -0.78      164  |   +0.25 1319 |   -1.03 2727 |   -3.69 1856 |  Ga. Southern
2222  Noah Otshudi              =  -0.78      248  |   -0.73 2436 |   -0.05 1644 |   -0.32 1562 |  Marshall
2223  Hassan Washington         =  -0.78       82  |   -0.34 1989 |   -0.44 2167 |  -11.07 2406 |  Grambling
2224  Jamarion Batemon          =  -0.78      170  |   -0.43 2094 |   -0.35 2055 |   +4.23 1176 |  Iowa St.
2225  Lucius Gibson-Savadel     =  -0.78      150  |   -0.60 2291 |   -0.18 1822 |  -21.32 2893 |  UMES
2226  Timo George               =  -0.79      134  |   -0.01 1618 |   -0.78 2511 |   -6.44 2056 |  Portland
2227  Mason Santiago            =  -0.79       60  |   -1.07 2716 |   +0.28 1234 |  -19.19 2806 |  Saint Peter's
2228  Dom Aekins                =  -0.79      194  |   -0.80 2512 |   +0.01 1586 |   -8.45 2219 |  Youngstown St.
2229  Tyrese Lacey              =  -0.79      117  |   +0.14 1456 |   -0.93 2647 |   -7.77 2160 |  Little Rock
2230  Lionel Larvadain          =  -0.80      102  |   -1.24 2831 |   +0.44 1014 |  -23.93 2964 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Mason Blackwood           =  -0.80       77  |   -0.47 2138 |   -0.33 2024 |   -3.06 1806 |  St. Bonaventure
2232  Isaac Ondekane            =  -0.80      141  |   +0.22 1360 |   -1.01 2714 |  -12.60 2488 |  Omaha
2233  Dayan Nessah              =  -0.80      150  |   -0.64 2322 |   -0.16 1798 |   -0.16 1549 |  Loyola Chicago
2234  Jaylen Curry              =  -0.80      190  |   -0.69 2386 |   -0.11 1731 |   +6.95  963 |  Virginia Tech
2235  EJ Mosley                 =  -0.80      129  |   -0.21 1858 |   -0.58 2317 |   -5.40 1976 |  Purdue Fort Wayne
2236  Cameron Ward              =  -0.80      136  |   -0.13 1750 |   -0.67 2412 |   +5.63 1071 |  Michigan St.
2237  Caden Diggs               =  -0.80       85  |   -0.06 1681 |   -0.74 2473 |  -10.29 2354 |  Troy
2238  Damone King               =  -0.80      100  |   -0.62 2311 |   -0.18 1819 |   -7.92 2168 |  Eastern Ky.
2239  Ty-Laur Johnson           =  -0.80      105  |   -0.45 2114 |   -0.36 2064 |  -17.42 2738 |  Tennessee St.
2240  Nick Petronio             =  -0.80      163  |   -0.34 1999 |   -0.46 2185 |   -8.91 2259 |  Delaware


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Eli Rice                  =  -0.80       57  |   -0.97 2646 |   +0.17 1385 |  -12.78 2502 |  Middle Tenn.
2242  Christian Jones           =  -0.80      109  |   -0.31 1964 |   -0.49 2222 |  -11.48 2424 |  Long Beach St.
2243  Ryder Bradley             =  -0.80      201  |   -0.20 1841 |   -0.61 2348 |  -19.30 2808 |  Oakland
2244  Lincoln Goodwin           =  -0.81      158  |   +0.72  834 |   -1.52 2979 |   -1.57 1684 |  Kansas City
2245  Mason Jones               =  -0.81      126  |   -0.79 2506 |   -0.01 1602 |  -11.14 2410 |  Ball St.
2246  Neo Avdalas               =  -0.81       99  |   -0.15 1780 |   -0.66 2395 |   +2.33 1336 |  North Carolina
2247  Clayton Jewell            =  -0.81       92  |   -0.39 2052 |   -0.42 2130 |  -13.97 2577 |  Southeast Mo. St.
2248  Trevor Best               =  -0.81      198  |   -0.81 2528 |   +0.01 1588 |   +0.41 1496 |  East Carolina
2249  Rashund Washington Jr     =  -0.81      165  |   -0.26 1915 |   -0.55 2277 |   -1.23 1655 |  UIC
2250  Maurice Vassel            =  -0.81       70  |   -1.09 2731 |   +0.28 1224 |  -18.52 2780 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Julius King, Jr.          =  -0.81       57  |   +0.02 1588 |   -0.83 2566 |  -10.41 2358 |  West Florida
2252  Nasir Whitlock            =  -0.81      150  |   -0.42 2085 |   -0.39 2095 |   +2.86 1284 |  Georgia Tech
2253  Edouard Benoit            =  -0.81      156  |   +0.40 1146 |   -1.22 2832 |   -4.22 1896 |  Lehigh
2254  Darius Adams              =  -0.82      143  |   -1.00 2671 |   +0.18 1363 |   +7.77  912 |  NC State
2255  Dennis Johnson III        =  -0.82      173  |   +0.14 1458 |   -0.96 2665 |  -10.51 2364 |  Portland St.
2256  Corey Caulker             =  -0.82      169  |   -0.18 1813 |   -0.64 2381 |   -0.71 1605 |  FIU
2257  Jack Whitbourn            =  -0.82      143  |   -0.20 1847 |   -0.62 2362 |   -1.12 1642 |  Fordham
2258  Cameron Simpson           =  -0.82       63  |   -0.56 2239 |   -0.26 1932 |  -15.25 2638 |  Nicholls
2259  Jae'Coby Osborne          =  -0.82      182  |   -0.29 1945 |   -0.53 2261 |  -10.74 2381 |  New Mexico St.
2260  Anthony Smith lll         =  -0.82      233  |   +1.29  394 |   -2.12 3101 |   -8.32 2202 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Max Garcia-Plata          =  -0.83       90  |   -0.55 2230 |   -0.27 1949 |  -18.30 2769 |  UIW
2262  Makhai Valentine          =  -0.83      144  |   -0.56 2235 |   -0.27 1944 |   +6.94  965 |  George Mason
2263  Jaylin Craine             =  -0.83       57  |   -1.01 2676 |   +0.18 1369 |  -29.22 3064 |  Alcorn
2264  Kam Sanders               =  -0.83      208  |   +1.13  481 |   -1.96 3084 |   -6.86 2085 |  Air Force
2265  Isaiah Brown              =  -0.83       64  |   -0.16 1796 |   -0.67 2408 |  -18.36 2770 |  North Florida
2266  Kerrington Kiel           =  -0.83      159  |   +0.33 1229 |   -1.16 2801 |   -7.57 2141 |  Troy
2267  Jordi Rodriguez-Stegemeij =  -0.84       67  |   -0.76 2468 |   -0.08 1692 |   -3.58 1847 |  Charlotte
2268  Treysen Eaglestaff        =  -0.84      124  |   +0.65  896 |   -1.49 2961 |   -8.90 2258 |  UC San Diego
2269  Ryan Tolliver             =  -0.84      103  |   -0.69 2388 |   -0.15 1790 |  -16.27 2684 |  Northern Ky.
2270  Nathan Kirk               =  -0.85       65  |   -0.41 2070 |   -0.44 2154 |   -6.73 2074 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Azmar Abdullah            =  -0.85      208  |   -0.71 2406 |   -0.13 1760 |   -0.75 1611 |  Boston U.
2272  Hassan Koureissi          =  -0.85      125  |   -1.29 2861 |   +0.44 1013 |   -2.58 1779 |  Fordham
2273  McCaden Adams             =  -0.85      203  |   +0.16 1434 |   -1.01 2713 |   -9.58 2310 |  Long Beach St.
2274  Hunter Vaughn             =  -0.85      147  |   -1.01 2678 |   +0.15 1409 |   -6.79 2079 |  Western Ill.
2275  Dylan Godfrey             =  -0.86      176  |   +0.07 1530 |   -0.93 2640 |   -3.94 1879 |  Binghamton
2276  Jarron Talley             =  -0.86       60  |   -0.55 2232 |   -0.31 1993 |  -21.28 2890 |  North Ala.
2277  Brandon Stores Jr.        =  -0.86      198  |   -0.72 2413 |   -0.14 1778 |  -13.73 2556 |  NJIT
2278  Keyon Kensie Jr.          =  -0.86       66  |   +0.07 1533 |   -0.93 2646 |   -7.48 2132 |  Nevada
2279  Stevie Elam               =  -0.86      126  |   +0.04 1559 |   -0.90 2621 |   +0.70 1458 |  Miami (OH)
2280  Gio Sanford               =  -0.86      108  |   -0.58 2255 |   -0.28 1971 |  -14.59 2611 |  Southeastern La.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  BB.WASHINGTON             =  -0.86       68  |   +0.26 1311 |   -1.12 2783 |  -12.04 2458 |  FGCU
2282  KC Ugwuakazi              =  -0.87       95  |   -0.52 2190 |   -0.35 2054 |  -18.02 2760 |  Robert Morris
2283  Aaron Bliss               =  -0.87       83  |   -0.21 1853 |   -0.66 2399 |  -19.63 2824 |  Utah Tech
2284  Mathok Majok              =  -0.87       92  |   -0.14 1769 |   -0.73 2468 |  -10.56 2372 |  Charleston So.
2285  Josh Dixon                =  -0.88      125  |   +1.09  520 |   -1.96 3085 |   -4.96 1948 |  Ga. Southern
2286  Jerry Guerrero            =  -0.88      106  |   +0.19 1405 |   -1.06 2747 |  -11.96 2452 |  Canisius
2287  Caleb Middleton           =  -0.88       90  |   -0.04 1656 |   -0.84 2572 |  -14.07 2582 |  Coastal Carolina
2288  Christian Matos           =  -0.88       97  |   +0.35 1203 |   -1.23 2842 |   -7.46 2127 |  Chattanooga
2289  Bryson Wilson             =  -0.88       94  |   -1.17 2791 |   +0.29 1210 |  -15.49 2654 |  Saint Peter's
2290  Nate Malosa               =  -0.88      141  |   -1.21 2812 |   +0.32 1167 |  -16.50 2692 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Jayden Cooper             =  -0.88      122  |   -1.57 2992 |   +0.68  751 |   -8.80 2245 |  ETSU
2292  EESHER.SINGH.SARAI        =  -0.89       99  |   +0.40 1152 |   -1.29 2873 |  -15.26 2639 |  Winthrop
2293  Steven Reynolds III       =  -0.89      117  |   -0.70 2400 |   -0.18 1829 |   -8.58 2229 |  California Baptist
2294  Cam Lowe                  =  -0.89      140  |   +0.62  927 |   -1.51 2972 |  -12.54 2484 |  Wofford
2295  Jake Blackburn            =  -0.89      105  |   -0.64 2327 |   -0.25 1918 |   -6.16 2036 |  Binghamton
2296  Kent Jackson              =  -0.89      197  |   -1.39 2911 |   +0.50  953 |  -10.57 2374 |  North Florida
2297  Raphel Laurent            =  -0.89      142  |   +0.21 1372 |   -1.10 2768 |   -9.51 2301 |  Central Conn. St.
2298  Dywane Chess              =  -0.89      182  |   -0.24 1892 |   -0.65 2392 |   -1.13 1643 |  Marist
2299  Aleksander Pachucki       =  -0.89      268  |   -0.01 1613 |   -0.89 2608 |  -12.85 2507 |  Bucknell
2300  Mason Nicholson           =  -0.90       96  |   +0.10 1504 |   -0.99 2694 |   -4.37 1910 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Pedro Santos              =  -0.90      104  |   -0.73 2426 |   -0.17 1812 |   -8.47 2221 |  UAlbany
2302  Isaiah Sullivan           =  -0.90      122  |   +0.50 1050 |   -1.40 2931 |   -6.60 2068 |  Delaware St.
2303  Sebastian Hartmann        =  -0.90      165  |   -0.17 1802 |   -0.73 2470 |   -4.57 1920 |  Kansas City
2304  Jacob Hogarth             =  -0.90       78  |   -0.63 2320 |   -0.26 1935 |   -5.56 1996 |  James Madison
2305  Robbie Long III           =  -0.90      126  |   -0.83 2553 |   -0.07 1676 |  -11.41 2421 |  Loyola Maryland
2306  Ante Beljan               =  -0.90       70  |   -0.16 1791 |   -0.74 2482 |   -9.87 2330 |  UNC Greensboro
2307  Akbar Waheed III          =  -0.90       70  |   -1.09 2730 |   +0.19 1352 |   -1.74 1702 |  St. Bonaventure
2308  DJ Daniel                 =  -0.91       67  |   -0.24 1890 |   -0.67 2407 |  -20.31 2848 |  Gardner-Webb
2309  Kyle Marshall             =  -0.91      116  |   -0.71 2410 |   -0.19 1842 |  -15.43 2649 |  Bucknell
2310  Carmelo Adkins            =  -0.91      195  |   -0.48 2156 |   -0.43 2144 |   -3.27 1824 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Bradey Henige             =  -0.91      146  |   +0.00 1602 |   -0.92 2630 |   -3.42 1835 |  Fresno St.
2312  Alex Bruskotter           =  -0.91      117  |   -0.80 2510 |   -0.12 1742 |  -15.69 2655 |  Cleveland St.
2313  Colby Duggan              =  -0.91      147  |   -0.99 2666 |   +0.08 1502 |   +5.99 1047 |  Boston College
2314  Chase DeGraffenried       =  -0.91      117  |   -0.62 2310 |   -0.29 1976 |  -14.87 2626 |  Southern Utah
2315  Jeremy Nyakundi           =  -0.91       67  |   -0.40 2061 |   -0.52 2245 |  -31.19 3086 |  Ark.-Pine Bluff
2316  Jadin Collins-Roberts     =  -0.91      184  |   -0.52 2193 |   -0.40 2106 |   -0.68 1604 |  Marist
2317  Jael Martin               =  -0.92      129  |   -0.06 1674 |   -0.86 2585 |   -8.26 2198 |  CSUN
2318  Aidan Braccia             =  -0.92       61  |   -0.23 1882 |   -0.68 2423 |   -5.38 1971 |  San Francisco
2319  Elijah Hayeems            =  -0.92       66  |   -1.67 3022 |   +0.75  674 |   -9.52 2304 |  Bryant
2320  Christian Gibson          =  -0.92      155  |   +0.63  924 |   -1.54 2986 |  -16.93 2718 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Hunter Te Ratana          =  -0.92      142  |   -1.13 2768 |   +0.21 1317 |  -15.24 2637 |  Mercyhurst
2322  Matt Mbole                =  -0.92       74  |   -0.93 2624 |   +0.02 1577 |   -4.35 1906 |  UAB
2323  Derek Edmond              =  -0.92      193  |   -0.83 2552 |   -0.09 1701 |  -10.18 2344 |  USC Upstate
2324  Jameel Brown              =  -0.92       72  |   -1.70 3029 |   +0.78  637 |  -14.08 2584 |  Delaware
2325  Christian Henry           =  -0.92      113  |   -0.77 2473 |   -0.15 1794 |  -10.28 2353 |  Kent St.
2326  Cade Orness               =  -0.92       95  |   -1.28 2859 |   +0.36 1105 |  -13.45 2537 |  Mount St. Mary's
2327  Justin Menard             =  -0.92      180  |   +0.32 1236 |   -1.24 2855 |   -3.47 1841 |  Colorado St.
2328  Xavier Shegog             =  -0.92       67  |   -1.33 2882 |   +0.40 1056 |  -20.60 2860 |  West Ga.
2329  Always Wright             =  -0.93       60  |   -0.36 2015 |   -0.57 2300 |  -13.23 2530 |  UTRGV
2330  Jaelon Germany            =  -0.93      177  |   -1.03 2690 |   +0.10 1475 |  -10.15 2342 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Dalen Davis               =  -0.93      120  |   -0.73 2435 |   -0.20 1853 |   -5.34 1968 |  Princeton
2332  Brannon Martinsen         =  -0.93       64  |   -0.71 2408 |   -0.22 1877 |   -3.72 1865 |  San Diego
2333  Kellen Hampton            =  -0.93       80  |   -0.43 2098 |   -0.50 2228 |   -7.40 2120 |  Hawaii
2334  Miikka Muurinen           =  -0.93      129  |   -0.45 2116 |   -0.49 2217 |   +4.60 1149 |  Arkansas
2335  Ognjen Stankovic          =  -0.93      174  |   -0.99 2659 |   +0.05 1534 |  -11.05 2403 |  Manhattan
2336  Abdoulaye Fall            =  -0.93      171  |   -1.51 2970 |   +0.58  860 |   -5.81 2015 |  UAlbany
2337  Nick Jefferson            =  -0.94      143  |   -0.98 2654 |   +0.04 1544 |  -11.17 2411 |  Hofstra
2338  Christian Alston          =  -0.94       74  |   +0.47 1084 |   -1.41 2936 |  -21.96 2912 |  Tennessee St.
2339  Jackson Ball              =  -0.94       62  |   +0.01 1599 |   -0.95 2659 |   -3.54 1844 |  Wisconsin
2340  Assane Mbaye              =  -0.95       76  |   -0.43 2091 |   -0.52 2249 |  -23.09 2948 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Jayden Hastings           =  -0.95       61  |   -0.28 1937 |   -0.67 2406 |   -5.39 1972 |  Cincinnati
2342  Jaiden Haynes             =  -0.95      227  |   -0.79 2498 |   -0.16 1802 |   -8.75 2241 |  Youngstown St.
2343  Sublime Gbiegba           =  -0.95       75  |   +0.09 1512 |   -1.04 2730 |   -8.94 2269 |  Vermont
2344  Maksim Brnovic            =  -0.95       88  |   +0.28 1272 |   -1.23 2844 |   -0.30 1559 |  Arizona
2345  Jonathan Sanderson        =  -0.95      106  |   -0.50 2173 |   -0.46 2186 |   -0.38 1571 |  Notre Dame
2346  Ryan Abelman              =  -0.95      156  |   +1.39  347 |   -2.35 3125 |  -15.48 2652 |  Northern Ariz.
2347  KJ Tenner                 =  -0.96      216  |   -0.35 2010 |   -0.60 2343 |   -0.19 1550 |  UTSA
2348  Yaniel Rivera             =  -0.96      148  |   -0.64 2328 |   -0.32 2006 |   -9.44 2293 |  Abilene Christian
2349  Trey Moss                 =  -0.96      140  |   -0.21 1856 |   -0.74 2481 |   -6.82 2083 |  La Salle
2350  Wilguens Junior Exacte    =  -0.96      175  |   -0.51 2188 |   -0.44 2164 |  -11.24 2414 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Ahmed Nedal Abdelrahman   =  -0.96      130  |   +0.02 1581 |   -0.98 2687 |  -19.61 2822 |  Texas Southern
2352  Ahmad Henderson II        =  -0.96      117  |   -1.30 2868 |   +0.34 1136 |   -3.06 1807 |  UIC
2353  Doyle Brown               =  -0.96       57  |   -0.77 2478 |   -0.19 1843 |  -21.73 2906 |  Northwestern St.
2354  Deke Thompson             =  -0.96      183  |   -1.22 2820 |   +0.25 1268 |  -11.60 2433 |  Omaha
2355  Bobby Crawford Jr         =  -0.96       80  |   -0.68 2375 |   -0.28 1967 |   -7.52 2136 |  UTRGV
2356  Josiah Sabino             =  -0.96      200  |   -0.68 2373 |   -0.28 1969 |  -11.41 2420 |  Manhattan
2357  Trevor Frank              =  -0.97       58  |   -0.93 2625 |   -0.03 1620 |  -18.63 2785 |  Portland St.
2358  Mike White                =  -0.97       94  |   -0.70 2394 |   -0.27 1938 |  -20.48 2856 |  ULM
2359  Kaidon Rayfield           =  -0.97       95  |   -0.68 2372 |   -0.29 1975 |  -14.24 2594 |  Northern Colo.
2360  Jacob Taylor              =  -0.97      214  |   -1.39 2912 |   +0.42 1035 |   -5.04 1952 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Keith Richard             =  -0.97      165  |   -1.33 2878 |   +0.36 1112 |   -4.59 1923 |  Morgan St.
2362  Duce Paschal              =  -0.97       91  |   -0.78 2487 |   -0.19 1844 |   -9.20 2282 |  Indiana St.
2363  Heri Bukinga              =  -0.97       63  |   -0.73 2432 |   -0.24 1907 |  -19.02 2801 |  Omaha
2364  Andrew Hilman             =  -0.97      117  |   -0.52 2191 |   -0.45 2180 |   -1.91 1723 |  San Francisco
2365  Ebo Wilson                =  -0.97       69  |   -0.77 2479 |   -0.20 1856 |  -23.06 2946 |  Jackson St.
2366  Makhi Myles               =  -0.97       99  |   +0.55 1016 |   -1.52 2975 |  -20.95 2876 |  Stetson
2367  Lucas Scroggins           =  -0.97      115  |   -0.75 2449 |   -0.23 1887 |   -3.88 1878 |  UIC
2368  Hunter Adam               =  -0.97      222  |   -0.38 2040 |   -0.59 2329 |   -4.86 1944 |  Portland
2369  Anthony Igiede            =  -0.97      238  |   +0.13 1466 |   -1.10 2769 |   -5.58 1997 |  Southern Miss.
2370  Connor Sevilla            =  -0.98      140  |   -1.16 2783 |   +0.19 1358 |   +0.54 1476 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Thiago Sucatzky           =  -0.98      165  |   -0.09 1720 |   -0.88 2606 |  -19.79 2831 |  Stetson
2372  Trevor Manhertz           =  -0.98       98  |   +0.01 1592 |   -0.99 2692 |   +5.90 1055 |  Indiana
2373  Jean Paul Ndong           =  -0.98      107  |   -0.99 2665 |   +0.01 1579 |  -15.32 2646 |  UMBC
2374  Josh Baldwin              =  -0.98      128  |   -0.37 2027 |   -0.61 2355 |   -8.35 2209 |  William & Mary
2375  Ras Elijah Godbolt        =  -0.99      105  |   -1.16 2784 |   +0.18 1373 |  -16.43 2689 |  FDU
2376  Nicholas Errica           =  -0.99       72  |   -0.56 2236 |   -0.43 2142 |  -11.61 2435 |  Charleston So.
2377  Marcus Wilson             =  -0.99       97  |   -1.07 2719 |   +0.08 1499 |  -11.99 2456 |  Sacramento St.
2378  Riley Parker              =  -0.99      187  |   +0.03 1573 |   -1.02 2716 |   -5.54 1994 |  Portland
2379  Marcus Banks              =  -0.99      137  |   -1.33 2879 |   +0.34 1139 |   -3.53 1843 |  The Citadel
2380  Robert Hinton             =  -0.99      187  |   +0.33 1222 |   -1.32 2892 |   -8.12 2183 |  Harvard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Dre Kindell               =  -0.99      195  |   -0.19 1827 |   -0.81 2544 |   -1.58 1686 |  Drake
2382  Thomas Ndong              =  -1.00       86  |   -0.54 2210 |   -0.46 2182 |   +2.97 1277 |  Saint Mary's (CA)
2383  John Carter               =  -1.00       99  |   -1.18 2795 |   +0.18 1359 |   +0.75 1454 |  Davidson
2384  Leo Ricketts              =  -1.00      165  |   -0.44 2111 |   -0.55 2285 |  -12.79 2504 |  Loyola Maryland
2385  Cameron Hiatt             =  -1.00      117  |   -0.22 1863 |   -0.78 2518 |   -7.76 2157 |  Dartmouth
2386  Junior Sileu              =  -1.00       56  |   -1.41 2924 |   +0.40 1055 |  -17.06 2723 |  Nicholls
2387  Shay Stephens             =  -1.00      111  |   -0.81 2519 |   -0.20 1851 |   -8.99 2272 |  Western Ill.
2388  Greyson Uelmen            =  -1.00      209  |   +0.81  754 |   -1.81 3057 |   -8.89 2255 |  UNI
2389  Darnez Slater             =  -1.00       97  |   -1.54 2978 |   +0.53  916 |  -11.07 2405 |  Montana St.
2390  Jaylen Robinson           =  -1.01      127  |   -0.32 1971 |   -0.69 2425 |   -7.81 2163 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  TJ Coulter                =  -1.01       87  |   -0.34 1993 |   -0.67 2414 |   -1.32 1660 |  Nevada
2392  Julius Price              =  -1.01      254  |   +0.04 1560 |   -1.05 2739 |   +2.91 1280 |  Stanford
2393  DeVontes Cobbs            =  -1.01       80  |   -0.13 1747 |   -0.88 2607 |   -7.47 2129 |  Alabama A&M
2394  Samuel Shoptaw            =  -1.01      147  |   -0.46 2124 |   -0.56 2291 |   -4.58 1921 |  South Alabama
2395  Courtney Wallace          =  -1.02      200  |   -0.66 2357 |   -0.35 2058 |   -6.88 2087 |  Yale
2396  Jeromy Davis              =  -1.02      159  |   -0.31 1960 |   -0.71 2452 |   -4.66 1927 |  Ga. Southern
2397  Elijah Perkins            =  -1.02       80  |   -1.49 2963 |   +0.47  979 |  -16.72 2702 |  Saint Peter's
2398  Ozgur Cengiz              =  -1.02       84  |   -0.58 2258 |   -0.44 2157 |   -8.11 2182 |  Stony Brook
2399  Colin Smith               =  -1.02      101  |   -1.46 2947 |   +0.43 1023 |   -4.72 1929 |  Northwestern
2400  Christian Valarezo        =  -1.03       88  |   +0.06 1539 |   -1.09 2762 |   -9.20 2281 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Jordan Wright             =  -1.03       59  |   -1.14 2776 |   +0.11 1463 |   -8.04 2175 |  Eastern Mich.
2402  Eli Wilborn               =  -1.03       87  |   -1.06 2712 |   +0.03 1559 |  -11.01 2400 |  Merrimack
2403  Ziyade Ndancky            =  -1.04      147  |   -0.51 2187 |   -0.52 2254 |  -18.46 2777 |  ULM
2404  Ismail Habib              =  -1.04      183  |   -0.76 2458 |   -0.28 1964 |  -12.72 2498 |  UIW
2405  Carson Schwieger          =  -1.04      138  |   +0.13 1469 |   -1.16 2808 |   -5.62 2003 |  Tulane
2406  K'Jei Parker              =  -1.04       76  |   -1.55 2985 |   +0.51  937 |  -12.61 2489 |  Ball St.
2407  Jahki Howard              =  -1.04      138  |   +0.56  997 |   -1.60 3005 |   -8.95 2270 |  LIU
2408  Jalen StClair             =  -1.04       67  |   -0.36 2014 |   -0.69 2426 |  -12.61 2492 |  Delaware St.
2409  AJ Rodriguez              =  -1.04      115  |   -0.86 2576 |   -0.18 1825 |  -23.05 2944 |  Wagner
2410  Tycen McDaniels           =  -1.04      130  |   -0.82 2533 |   -0.23 1886 |   -2.48 1768 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Daivion Traylor           =  -1.05      168  |   -0.06 1671 |   -0.99 2693 |   -9.21 2283 |  Western Ill.
2412  Josh Hayes                =  -1.05       98  |   -0.41 2067 |   -0.64 2383 |   -8.89 2256 |  Tarleton St.
2413  Aidan Able                =  -1.05      230  |   -0.83 2556 |   -0.22 1879 |  -13.88 2570 |  UMBC
2414  Wyatt Nausadis            =  -1.06      118  |   -1.62 3006 |   +0.56  881 |   -7.77 2159 |  American
2415  Parker Seithel            =  -1.06       69  |   -0.82 2543 |   -0.24 1904 |  -19.78 2830 |  Lindenwood
2416  All Wright                =  -1.06      209  |   -0.15 1775 |   -0.91 2625 |   +1.81 1373 |  LMU (CA)
2417  Alessio Calamita          =  -1.06       97  |   -0.72 2419 |   -0.34 2030 |   -9.89 2331 |  Indiana St.
2418  Darrion Baker             =  -1.06      101  |   -0.46 2128 |   -0.60 2347 |  -16.61 2698 |  SIUE
2419  Tyler Jones               =  -1.06      279  |   -1.64 3017 |   +0.58  862 |   -3.87 1877 |  UAlbany
2420  William Kassi             =  -1.06      101  |   +0.62  931 |   -1.68 3033 |  -23.16 2950 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Noah Pagotto              =  -1.07      213  |   -0.34 1998 |   -0.72 2464 |  -10.89 2393 |  Northern Ky.
2422  Antoine Almuttar          =  -1.07      178  |   -0.19 1828 |   -0.88 2600 |  -12.33 2474 |  Northwestern St.
2423  Dan Civello               =  -1.07       79  |   -0.24 1891 |   -0.82 2563 |  -10.41 2356 |  Dartmouth
2424  Noah Collier              =  -1.07      166  |   +0.18 1409 |   -1.25 2857 |   -5.02 1950 |  La Salle
2425  JaQualon "JQ" Roberts     =  -1.07       81  |   -0.80 2516 |   -0.27 1936 |   -1.49 1676 |  Davidson
2426  Rahmir Barno              =  -1.07      137  |   +0.21 1370 |   -1.28 2870 |   -7.43 2124 |  UC San Diego
2427  Terry Coner Jr.           =  -1.07      220  |   -0.25 1896 |   -0.83 2564 |   -6.23 2045 |  California Baptist
2428  Kaden Brown               =  -1.07      184  |   -1.36 2900 |   +0.29 1217 |  -12.62 2493 |  Southern Ind.
2429  KJ Garris Jr              =  -1.08      181  |   -0.22 1868 |   -0.86 2584 |  -15.85 2660 |  Robert Morris
2430  Dylan Sanders             =  -1.08      141  |   -0.08 1701 |   -1.00 2702 |  -16.97 2720 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Jayden Thomas             =  -1.08       93  |   +0.08 1518 |   -1.16 2806 |  -18.28 2768 |  UIW
2432  Bowyn Beatty              =  -1.09       80  |   -0.69 2379 |   -0.40 2108 |  -13.00 2519 |  La Salle
2433  Antoine Shannon           =  -1.09       84  |   -0.59 2277 |   -0.49 2224 |  -15.31 2644 |  Grambling
2434  Jacob Hudson              =  -1.09       76  |   -1.30 2869 |   +0.21 1315 |  -28.65 3057 |  Gardner-Webb
2435  Eli Greenberg             =  -1.09       97  |   -0.88 2586 |   -0.21 1860 |  -20.64 2865 |  Stonehill
2436  Peyton White              =  -1.09      155  |   -0.25 1907 |   -0.84 2573 |   +0.08 1523 |  Nevada
2437  Alfred Worrell Jr.        =  -1.09      197  |   -1.35 2893 |   +0.26 1263 |   -5.62 2002 |  Morgan St.
2438  Grant Gondrezick II       =  -1.10       68  |   -0.16 1792 |   -0.94 2648 |  -14.58 2607 |  Jacksonville St.
2439  Kyle Grill                =  -1.10      101  |   -0.81 2524 |   -0.29 1972 |   -7.56 2140 |  Bradley
2440  Jasteven Walker           =  -1.10       62  |   -0.47 2136 |   -0.63 2373 |  -22.37 2927 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Ryan Bewley               =  -1.10      125  |   -0.71 2404 |   -0.39 2094 |  -14.40 2599 |  LIU
2442  Kevin de Kovachich        =  -1.10       73  |   -0.95 2632 |   -0.15 1788 |   -8.76 2242 |  Middle Tenn.
2443  Che Brogan                =  -1.10       60  |   -0.50 2181 |   -0.60 2335 |  -10.73 2379 |  Ohio
2444  Tayeshawn Cunningham-Pemb =  -1.10      163  |   -0.43 2097 |   -0.67 2413 |   -6.64 2070 |  Quinnipiac
2445  Samuel Dada               =  -1.10       93  |   +0.24 1342 |   -1.34 2900 |  -13.21 2529 |  Western Caro.
2446  Ricky Liburd              =  -1.10      136  |   +0.07 1536 |   -1.17 2811 |   -3.64 1851 |  Michigan
2447  Ousmane Ndour             =  -1.10      102  |   -0.35 2009 |   -0.75 2492 |   -8.34 2207 |  North Texas
2448  Ashton Walker             =  -1.11      151  |   -0.58 2261 |   -0.52 2255 |  -15.91 2665 |  Monmouth
2449  Victor Yimga Moukouri     =  -1.11       85  |   -0.04 1653 |   -1.07 2751 |  -12.73 2500 |  Abilene Christian
2450  Donovan Hunter            =  -1.11      126  |   -0.47 2148 |   -0.64 2377 |  -16.53 2693 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Jake DiMichele            =  -1.11       98  |   -0.53 2200 |   -0.58 2312 |   -7.03 2095 |  Duquesne
2452  Drew Fuquay               =  -1.11       89  |   -1.12 2750 |   +0.01 1587 |  -16.28 2685 |  Coastal Carolina
2453  Travis Perry              =  -1.11       94  |   -0.72 2415 |   -0.39 2098 |   -3.72 1864 |  Dayton
2454  Lukas Bojovic             =  -1.12       69  |   -1.66 3021 |   +0.55  896 |   -1.15 1646 |  Wake Forest
2455  Alex Doyle                =  -1.12      132  |   -0.37 2028 |   -0.75 2484 |  -21.00 2880 |  Stetson
2456  Reece Robinson            =  -1.12      130  |   -0.21 1851 |   -0.91 2626 |   -6.57 2066 |  North Texas
2457  Dionjahe Thomas           =  -1.12       88  |   -0.59 2270 |   -0.53 2259 |  -16.82 2713 |  Northwestern St.
2458  Caleb Walker              =  -1.12      193  |   +0.26 1313 |   -1.38 2921 |   -7.90 2167 |  Air Force
2459  Osiris Grady              =  -1.12       80  |   -1.45 2946 |   +0.33 1150 |  -15.05 2632 |  Sacramento St.
2460  JJ Chaikovsky             =  -1.12       79  |   -1.05 2710 |   -0.07 1674 |  -14.59 2609 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  DJ Hubbard                =  -1.13      199  |   -1.07 2717 |   -0.06 1665 |   -6.07 2029 |  Charleston So.
2462  Jaylen Jones              =  -1.13      135  |   +0.26 1316 |   -1.38 2924 |  -17.79 2755 |  Bethune-Cookman
2463  DeAndre Lewis             =  -1.13       88  |   -0.12 1743 |   -1.01 2712 |   -8.86 2251 |  Purdue Fort Wayne
2464  Elijah Kelly              =  -1.13      102  |   -1.38 2909 |   +0.25 1272 |  -11.94 2451 |  Longwood
2465  Jonny Jordan Jr.          =  -1.13      177  |   -0.95 2635 |   -0.18 1824 |  -11.50 2425 |  Omaha
2466  Jamese Jordan             =  -1.13       80  |   -0.45 2115 |   -0.69 2427 |  -22.10 2919 |  Norfolk St.
2467  Jacob Zhu                 =  -1.13      110  |   +0.06 1543 |   -1.19 2821 |  -13.13 2524 |  Western Caro.
2468  Jyi Dawkins               =  -1.14       83  |   +0.02 1587 |   -1.16 2800 |  -13.66 2547 |  Wofford
2469  Collin Tanner             =  -1.14       67  |   -1.04 2696 |   -0.10 1723 |   -9.52 2302 |  Richmond
2470  Malachi Brown             =  -1.14      133  |   -1.02 2686 |   -0.12 1747 |  -11.91 2449 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Ashton Williams           =  -1.14       65  |   -0.59 2274 |   -0.55 2278 |  -24.71 2988 |  Florida A&M
2472  Rajan Roberts             =  -1.14       97  |   -0.26 1918 |   -0.88 2603 |   -5.14 1960 |  Valparaiso
2473  Kieran Mullen             =  -1.15       87  |   -0.72 2418 |   -0.43 2149 |   -3.31 1828 |  Fla. Atlantic
2474  Amare Hereford            =  -1.15      177  |   -0.21 1854 |   -0.94 2654 |  -15.88 2663 |  Milwaukee
2475  Josiah Lawson             =  -1.16      117  |   -0.65 2336 |   -0.51 2238 |   -4.82 1937 |  Howard
2476  Robert Davis Jr.          =  -1.16      151  |   +0.33 1223 |   -1.49 2958 |  -10.62 2376 |  Troy
2477  Deuce Drake               =  -1.16       89  |   +0.19 1401 |   -1.35 2905 |   -9.37 2290 |  Temple
2478  Javion Guy-King           =  -1.16       70  |   -1.14 2773 |   -0.02 1612 |  -14.08 2583 |  Ball St.
2479  Keon Mitchell             =  -1.16      105  |   -0.60 2290 |   -0.56 2298 |  -18.48 2778 |  Norfolk St.
2480  Kole Grandison            =  -1.17       61  |   -0.04 1658 |   -1.12 2781 |   +1.68 1385 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Cameron Brown             =  -1.17       95  |   -0.38 2037 |   -0.79 2529 |  -13.40 2536 |  Little Rock
2482  Louis Bond                =  -1.17      273  |   -0.16 1787 |   -1.01 2706 |   -8.43 2217 |  Northeastern
2483  Devon Malcolm             =  -1.17      111  |   -2.64 3136 |   +1.48  210 |   -9.46 2295 |  UC Riverside
2484  Julian Greer              =  -1.17       73  |   -0.52 2197 |   -0.65 2389 |  -32.53 3099 |  Southern U.
2485  Ben Eisendrath            =  -1.17      178  |   -0.55 2228 |   -0.62 2365 |   -8.77 2243 |  Harvard
2486  Rich Barron               =  -1.17       84  |   -0.73 2434 |   -0.44 2162 |  -12.87 2509 |  Toledo
2487  Jaxson Whitaker           =  -1.18      162  |   +1.18  458 |   -2.36 3126 |   -9.50 2299 |  Central Mich.
2488  Kam Martin                =  -1.18      134  |   -0.74 2443 |   -0.44 2165 |  -14.00 2580 |  Denver
2489  Ryan Pettis               =  -1.19       97  |   -1.04 2699 |   -0.15 1781 |  -23.39 2954 |  Wagner
2490  Shia Francis              =  -1.19       70  |   +0.35 1198 |   -1.54 2983 |  -33.32 3105 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Luke Walsh                =  -1.19       57  |   -0.46 2126 |   -0.74 2474 |  -13.35 2534 |  Southern Ill.
2492  Gianni Cobb               =  -1.19      147  |   -1.45 2944 |   +0.26 1257 |  -14.40 2601 |  SIUE
2493  Andrin Njock              =  -1.19       68  |   -1.51 2968 |   +0.32 1173 |  -12.67 2495 |  App State
2494  Redd Thompson Jr.         =  -1.19      196  |   -0.01 1617 |   -1.18 2815 |  -10.79 2385 |  Mount St. Mary's
2495  Narit Chotikavanic        =  -1.20      158  |   -0.62 2307 |   -0.58 2308 |   -2.77 1790 |  SFA
2496  Thomas Duchamp            =  -1.20      138  |   -0.92 2608 |   -0.28 1966 |  -11.37 2417 |  East Texas A&M
2497  Brennan Miller            =  -1.20      116  |   -0.30 1950 |   -0.90 2617 |  -16.72 2703 |  SIUE
2498  Jovan Jester Jr.          =  -1.20      111  |   -0.16 1786 |   -1.05 2734 |   -9.09 2278 |  UC Irvine
2499  Andrew Alia               =  -1.21      168  |   +0.27 1294 |   -1.47 2952 |   -4.15 1892 |  Drake
2500  Jalyn Patterson           =  -1.21      178  |   -1.55 2986 |   +0.34 1137 |  -12.35 2477 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Trevion LaBeaux           =  -1.21      109  |   -0.16 1782 |   -1.06 2743 |  -10.24 2349 |  Western Ky.
2502  Kayden Fish               =  -1.21       63  |   -0.46 2129 |   -0.76 2496 |  -12.06 2459 |  Belmont
2503  Clayton Mpiana            =  -1.22       77  |   -0.15 1781 |   -1.06 2745 |  -20.33 2850 |  Montana
2504  Ethan Potter              =  -1.22      157  |   -0.14 1763 |   -1.08 2756 |  -18.62 2784 |  Utah Tech
2505  Jovani Ruff               =  -1.22       87  |   -1.32 2875 |   +0.10 1474 |   -3.22 1822 |  California
2506  Eltramon Smith            =  -1.22      269  |   -0.62 2308 |   -0.60 2338 |   -3.35 1831 |  Ga. Southern
2507  Vinny Sigona              =  -1.22      131  |   -0.61 2301 |   -0.61 2349 |  -16.69 2699 |  Canisius
2508  Antonio Shannon           =  -1.22      126  |   +0.19 1404 |   -1.41 2935 |  -13.24 2531 |  Grambling
2509  Jerrell Barron Jr.        =  -1.22       70  |   -0.59 2279 |   -0.63 2370 |   -8.51 2224 |  Brown
2510  MJ Thomas                 =  -1.22       87  |   -0.41 2076 |   -0.81 2550 |  -11.13 2408 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Collin Kuhl               =  -1.23      163  |   +0.51 1047 |   -1.73 3046 |  -20.84 2871 |  Stetson
2512  EJ Ryans                  =  -1.23      152  |   +0.01 1590 |   -1.24 2853 |   -3.10 1811 |  South Dakota St.
2513  Camaren Sparrow           =  -1.23      189  |   -1.64 3015 |   +0.41 1049 |  -18.81 2794 |  Coppin St.
2514  Darren Williams           =  -1.23      163  |   -0.77 2475 |   -0.46 2196 |   -9.85 2328 |  FGCU
2515  Josiah Davis              =  -1.23      173  |   -0.87 2581 |   -0.36 2068 |   -8.34 2206 |  CSUN
2516  Johann Pautsch            =  -1.23       83  |   -0.43 2088 |   -0.81 2547 |  -20.34 2852 |  Southern Ind.
2517  Omer Hamama               =  -1.24       60  |   -0.41 2071 |   -0.83 2568 |  -14.08 2585 |  Eastern Ky.
2518  Ayuba Bryant Jr.          =  -1.24      151  |   -1.34 2887 |   +0.10 1478 |  -12.96 2516 |  North Florida
2519  Karmani Gregory           =  -1.24      202  |   -0.58 2259 |   -0.66 2401 |   -6.53 2063 |  Indiana St.
2520  Ylan Esso Essis           =  -1.24      161  |   -0.97 2645 |   -0.27 1954 |   -4.75 1932 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Karon Boyd                =  -1.25      236  |   -0.84 2565 |   -0.40 2112 |  -10.44 2361 |  Mercer
2522  Miles Goodman             =  -1.25       76  |   -0.35 2007 |   -0.90 2619 |   -8.83 2249 |  UT Arlington
2523  Mike Williams             =  -1.25      219  |   -1.14 2774 |   -0.12 1743 |  -19.33 2811 |  Jackson St.
2524  Mazi Mosley               =  -1.26      191  |   -0.98 2652 |   -0.28 1955 |   +1.42 1405 |  LMU (CA)
2525  N'famara Dabo             =  -1.26      191  |   -0.64 2333 |   -0.61 2358 |   -4.19 1895 |  Brown
2526  Lance Carr                =  -1.26      175  |   -0.99 2669 |   -0.26 1933 |  -18.89 2797 |  ULM
2527  Jayden Williams           =  -1.26      224  |   -0.66 2349 |   -0.60 2337 |  -14.12 2589 |  Bucknell
2528  Kenyon Goodin             =  -1.26      234  |   -0.75 2452 |   -0.51 2239 |  -13.70 2550 |  Bellarmine
2529  Jayden Joseph             =  -1.26      116  |   -0.66 2358 |   -0.60 2334 |  -20.94 2875 |  Florida A&M
2530  Tarris Bouie              =  -1.26       83  |   -0.41 2078 |   -0.85 2578 |   +0.43 1491 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Zyree Brown               =  -1.26       61  |   -0.75 2454 |   -0.51 2237 |  -13.66 2545 |  Kennesaw St.
2532  Dionte Neal               =  -1.26      177  |   -0.49 2170 |   -0.77 2504 |   -9.47 2297 |  UNC Greensboro
2533  Cameron Johnson           =  -1.26      196  |   -1.40 2920 |   +0.14 1422 |  -12.86 2508 |  Mercyhurst
2534  D'Andre Harrison          =  -1.26      139  |   -0.83 2559 |   -0.43 2146 |  -16.15 2676 |  Loyola Maryland
2535  Treyvon Maddox            =  -1.26       69  |   -0.56 2240 |   -0.70 2439 |   -6.35 2052 |  UNCW
2536  Mykolaus Ivanauskas       =  -1.27       61  |   -0.82 2542 |   -0.44 2160 |  -17.50 2745 |  NIU
2537  Jermaurhiyun Anderson     =  -1.27      102  |   -1.40 2918 |   +0.13 1440 |  -13.74 2559 |  UNC Asheville
2538  Cornelius Robinson Jr.    =  -1.27      100  |   -1.22 2821 |   -0.05 1645 |  -17.26 2728 |  Hampton
2539  Franck Emmou              =  -1.27      175  |   -0.72 2411 |   -0.55 2279 |   -7.41 2122 |  Tarleton St.
2540  Baasil Saunders           =  -1.27      148  |   -2.18 3109 |   +0.91  537 |  -20.45 2855 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Davis Bynum               =  -1.27      113  |   -0.65 2337 |   -0.62 2366 |  -22.44 2931 |  Prairie View
2542  Cal Furnish               =  -1.27      188  |   -0.25 1899 |   -1.03 2723 |   -8.47 2222 |  Oral Roberts
2543  Emil Skytta               =  -1.27      109  |   -0.77 2477 |   -0.50 2232 |  -13.95 2575 |  Portland St.
2544  Braden Housley            =  -1.28      126  |   -0.61 2299 |   -0.66 2402 |   -5.73 2011 |  Utah Valley
2545  Niko Abusara              =  -1.28      101  |   +0.01 1597 |   -1.28 2872 |  -10.93 2394 |  Dartmouth
2546  DeAndre Williams          =  -1.28      231  |   -1.13 2766 |   -0.15 1783 |   -8.82 2247 |  Maine
2547  Akira Jacobs              =  -1.28      167  |   -0.50 2177 |   -0.78 2516 |   -1.36 1662 |  Fordham
2548  Alex Chaikin              =  -1.28       92  |   +1.12  490 |   -2.40 3130 |  -12.60 2487 |  UC San Diego
2549  Stephen Osei              =  -1.28       87  |   -0.85 2569 |   -0.43 2148 |  -22.06 2917 |  Monmouth
2550  Dragos Lungu              =  -1.29      185  |   +0.62  935 |   -1.91 3076 |   -2.48 1769 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Isaiah Griffin            =  -1.29      200  |   -0.94 2630 |   -0.34 2037 |  -19.81 2834 |  UMES
2552  Cham Okey                 =  -1.29      110  |   -1.38 2910 |   +0.09 1481 |  -13.77 2561 |  LSU New Orleans
2553  Will Harper III           =  -1.29       59  |   -1.13 2761 |   -0.16 1804 |  -12.25 2465 |  Richmond
2554  Carey Booth               =  -1.29      239  |   +0.14 1454 |   -1.43 2942 |   -3.66 1852 |  Colorado St.
2555  Kole Hanson               =  -1.29      143  |   -0.96 2639 |   -0.33 2027 |  -13.18 2526 |  Holy Cross
2556  Omer Suljanovic           =  -1.29       85  |   -0.33 1979 |   -0.96 2673 |   -5.83 2017 |  UC Davis
2557  De'Undrae Perteete        =  -1.29       92  |   -1.78 3055 |   +0.49  960 |  -10.66 2378 |  UC Riverside
2558  Kaleb Siler               =  -1.29      129  |   -0.96 2640 |   -0.33 2025 |   -6.20 2041 |  Middle Tenn.
2559  Ben Ndour                 =  -1.29      132  |   -1.49 2959 |   +0.19 1343 |  -22.15 2922 |  Florida A&M
2560  TRE.BLASSINGAME           =  -1.30      136  |   -0.71 2402 |   -0.59 2327 |   -8.55 2227 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Mason Abittan             =  -1.30      144  |   +0.25 1320 |   -1.55 2988 |  -15.87 2662 |  Weber St.
2562  Malek Archie              =  -1.30       82  |   -0.71 2409 |   -0.58 2314 |  -25.73 3015 |  Lindenwood
2563  Ace Meeks                 =  -1.30       78  |   -1.61 3003 |   +0.31 1185 |   -8.22 2193 |  James Madison
2564  Nikola Janicic            =  -1.30       83  |   -0.79 2503 |   -0.51 2235 |   -9.29 2285 |  UT Martin
2565  Jaylen Cross              =  -1.30      151  |   -1.03 2691 |   -0.27 1946 |  -12.94 2514 |  Coastal Carolina
2566  Alijah Curry              =  -1.30       59  |   -2.14 3103 |   +0.84  599 |  -21.46 2896 |  Jacksonville St.
2567  Qadir Martin              =  -1.30       84  |   -0.55 2229 |   -0.75 2487 |  -11.42 2422 |  Fairfield
2568  Landon Williams           =  -1.30      118  |   -0.31 1958 |   -1.00 2700 |   -8.92 2263 |  Dartmouth
2569  David Bolden              =  -1.30      278  |   -1.37 2903 |   +0.07 1517 |  -14.08 2586 |  NJIT
2570  Bryce Eaton               =  -1.31      198  |   -2.28 3116 |   +0.97  499 |  -13.03 2521 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Justyn Fernandez          =  -1.31      135  |   -1.28 2857 |   -0.03 1619 |   -0.63 1598 |  UAB
2572  Aaron Davis               =  -1.32       85  |   -1.62 3007 |   +0.30 1196 |  -19.53 2818 |  Hampton
2573  Arius Alijosius           =  -1.32      162  |   -1.23 2830 |   -0.08 1695 |  -11.85 2446 |  Holy Cross
2574  Caleb Crawford            =  -1.32      108  |   -0.38 2043 |   -0.94 2649 |  -10.40 2355 |  Maine
2575  Darius Kane               =  -1.32      140  |   -0.19 1826 |   -1.14 2790 |  -16.13 2674 |  N.C. Central
2576  Halon Rawlins             =  -1.32      141  |   -0.99 2660 |   -0.34 2028 |   -5.42 1978 |  Fairfield
2577  Seifeldin Hendawy         =  -1.33      198  |   -0.73 2438 |   -0.60 2332 |   -9.40 2291 |  Winthrop
2578  Daeshun Ruffin            =  -1.33      114  |   -1.15 2779 |   -0.18 1820 |  -24.87 2992 |  Jackson St.
2579  Miles Newton              =  -1.33       58  |   -0.88 2583 |   -0.45 2181 |  -17.19 2727 |  Northeastern
2580  Kaelen Destin             =  -1.33       62  |   -0.24 1887 |   -1.10 2766 |  -20.92 2874 |  Youngstown St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Ryan Archey               =  -1.33       71  |   -0.53 2205 |   -0.80 2542 |  -22.08 2918 |  N.C. Central
2582  Xavier Thomas             =  -1.34      193  |   -2.62 3135 |   +1.28  287 |  -13.73 2557 |  Saint Peter's
2583  Kyler D'Augustino         =  -1.34       84  |   -0.99 2661 |   -0.35 2053 |   -8.89 2253 |  Ohio
2584  Lewis Walker              =  -1.34      124  |   +0.25 1328 |   -1.59 3004 |   -2.75 1788 |  UCF
2585  Tameron Ferguson          =  -1.35      190  |   -0.17 1804 |   -1.18 2812 |   +0.74 1456 |  Arkansas St.
2586  Dylan Anderson            =  -1.35       77  |   -0.99 2667 |   -0.35 2059 |  -24.97 2996 |  Northern Ariz.
2587  Trey Pettigrew            =  -1.35       74  |   -1.36 2901 |   +0.01 1580 |  -13.72 2555 |  Morgan St.
2588  Khalon Hudson             =  -1.35       56  |   -0.47 2143 |   -0.88 2605 |  -25.60 3011 |  Presbyterian
2589  Erik Oliver-Bush          =  -1.35      147  |   -2.37 3123 |   +1.02  460 |   -7.27 2111 |  New Hampshire
2590  Jayme Mitchell Jr.        =  -1.36      107  |   -1.32 2876 |   -0.04 1626 |  -15.98 2667 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  TJ.COPE                   =  -1.36      124  |   -0.27 1931 |   -1.08 2760 |  -12.94 2513 |  Tarleton St.
2592  T.J. Caldwell             =  -1.36      161  |   +0.03 1572 |   -1.39 2927 |   -3.70 1859 |  UAB
2593  Kayden Allen              =  -1.36       84  |   -0.81 2518 |   -0.56 2289 |   -5.12 1957 |  Georgia Tech
2594  Clarence Payia            =  -1.36       96  |   -0.39 2053 |   -0.97 2679 |  -16.84 2714 |  Green Bay
2595  Isaiah Manning            =  -1.36      113  |   -1.25 2840 |   -0.11 1735 |  -13.06 2523 |  Western Caro.
2596  Travis Torain             =  -1.36      183  |   -0.12 1742 |   -1.25 2856 |  -15.99 2668 |  FDU
2597  Gavin Griffiths           =  -1.36      196  |   -0.60 2284 |   -0.77 2501 |   -5.07 1954 |  Temple
2598  Zaxton King               =  -1.36       76  |   -0.90 2597 |   -0.46 2198 |  -13.65 2544 |  Illinois St.
2599  Leon Horner               =  -1.36      199  |   +0.63  916 |   -2.00 3091 |   -8.09 2179 |  Jacksonville St.
2600  Jamil Miller              =  -1.37      189  |   -1.20 2809 |   -0.17 1809 |  -15.04 2631 |  Eastern Wash.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Isaac Johnson             =  -1.37      109  |   -1.18 2794 |   -0.19 1835 |  -13.91 2572 |  Manhattan
2602  Jaylin Payne              =  -1.37       68  |   -0.86 2571 |   -0.51 2241 |   -8.15 2184 |  FIU
2603  Darius Lopes              =  -1.37      177  |   -1.68 3024 |   +0.31 1181 |  -10.18 2345 |  Maine
2604  Gavin Lowe                =  -1.37      163  |   -0.49 2165 |   -0.88 2602 |  -16.92 2717 |  Weber St.
2605  Keith McKnight            =  -1.37      187  |   -0.57 2248 |   -0.80 2537 |   -7.51 2135 |  Quinnipiac
2606  Taj Walters               =  -1.38      124  |   -0.25 1903 |   -1.13 2785 |  -11.96 2453 |  Little Rock
2607  Luke Kearney              =  -1.38      132  |   +0.25 1332 |   -1.62 3012 |  -15.27 2641 |  Portland St.
2608  Delang Muon               =  -1.38      152  |   -0.61 2298 |   -0.78 2512 |   -3.04 1805 |  Arkansas St.
2609  Nehemiah Turner           =  -1.39       72  |   -1.13 2772 |   -0.25 1925 |  -20.67 2866 |  Jacksonville
2610  Bishop Boswell            =  -1.39      151  |   -1.26 2845 |   -0.13 1752 |   -3.71 1860 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Darius Livingston         =  -1.39      189  |   -0.88 2587 |   -0.50 2231 |  -16.73 2706 |  Robert Morris
2612  Joao Panzo                =  -1.39       65  |   -1.40 2921 |   +0.02 1575 |  -14.73 2619 |  VMI
2613  Novak Manojlovic          =  -1.39      102  |   -0.79 2496 |   -0.61 2352 |  -16.81 2712 |  Manhattan
2614  Jordan Mathews            =  -1.39      106  |   -0.97 2648 |   -0.42 2135 |  -19.58 2821 |  Saint Peter's
2615  Bryan Ndjonga             =  -1.39      117  |   -0.43 2103 |   -0.96 2668 |   -7.48 2131 |  Stony Brook
2616  Jaden Ellis               =  -1.40       95  |   -0.80 2509 |   -0.60 2340 |  -14.21 2592 |  Army West Point
2617  Iker Garmendia            =  -1.40       88  |   -0.96 2641 |   -0.43 2151 |  -13.68 2548 |  Elon
2618  Zion Pipkin               =  -1.40      142  |   -1.35 2894 |   -0.05 1642 |  -13.79 2562 |  Sam Houston
2619  Delyle Williams           =  -1.40      149  |   -0.70 2395 |   -0.70 2435 |  -19.32 2810 |  Jackson St.
2620  Mobi Ikegwuruka           =  -1.40      107  |   -0.36 2022 |   -1.03 2728 |  -12.28 2469 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Aaron Gutman              =  -1.41      164  |   -1.27 2853 |   -0.14 1769 |   -9.74 2317 |  Evansville
2622  Timeo Pons                =  -1.41      126  |   +0.28 1277 |   -1.69 3037 |  -12.27 2467 |  Abilene Christian
2623  Geoff Sprouse             =  -1.41      210  |   -0.96 2642 |   -0.45 2174 |  -13.59 2543 |  Mercyhurst
2624  Noah Amenhauser           =  -1.41      131  |   +0.11 1483 |   -1.52 2980 |  -14.71 2617 |  Long Beach St.
2625  Bencao Vungo              =  -1.41      213  |   -0.98 2655 |   -0.43 2152 |  -20.16 2842 |  Texas Southern
2626  Jalen Carruth             =  -1.42       64  |   +0.34 1211 |   -1.76 3048 |  -12.88 2511 |  Alabama A&M
2627  Aleix Sempere             =  -1.42       65  |   -1.24 2833 |   -0.18 1828 |  -24.57 2983 |  West Ga.
2628  Justas Stonkus            =  -1.42      170  |   -0.67 2367 |   -0.75 2488 |   -8.21 2190 |  California Baptist
2629  Evan Morton               =  -1.42      131  |   -0.18 1810 |   -1.25 2858 |  -18.65 2786 |  UMBC
2630  Ja'Corey Robinson         =  -1.43      122  |   -1.48 2957 |   +0.05 1536 |  -16.47 2690 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Chris Komin               =  -1.43      171  |   +0.88  684 |   -2.30 3119 |  -16.37 2687 |  Northern Ariz.
2632  Damien King               =  -1.43      111  |   -0.76 2460 |   -0.68 2418 |  -20.39 2853 |  Le Moyne
2633  Anderson Diaz             =  -1.43      119  |   -0.23 1884 |   -1.20 2823 |   -1.27 1657 |  Alabama
2634  Macarhy Morris            =  -1.43      215  |   -0.42 2083 |   -1.01 2709 |  -15.03 2630 |  Idaho St.
2635  Ethan Connery             =  -1.43      138  |   -0.51 2183 |   -0.93 2636 |   -9.77 2321 |  William & Mary
2636  Andrew Nagy               =  -1.43      142  |   -1.13 2769 |   -0.30 1991 |  -12.35 2478 |  North Dakota St.
2637  Ben Tweedy                =  -1.43      134  |   -1.12 2756 |   -0.31 2001 |  -15.83 2659 |  Manhattan
2638  Abdullah Amzil            =  -1.44      106  |   -1.09 2728 |   -0.35 2050 |  -17.32 2733 |  Loyola Maryland
2639  AJ Dent                   =  -1.44      198  |   -1.83 3064 |   +0.39 1070 |   -9.73 2316 |  Nicholls
2640  Matheo Coffi              =  -1.44      201  |   -0.73 2427 |   -0.71 2453 |  -15.13 2633 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  EJ McQuillan              =  -1.44       75  |   -1.35 2897 |   -0.09 1696 |  -14.31 2596 |  Indiana St.
2642  Dom Clay                  =  -1.44      120  |   -1.74 3043 |   +0.30 1193 |  -17.63 2749 |  Lindenwood
2643  Isaiah Rogers             =  -1.44      107  |   -0.72 2424 |   -0.72 2459 |   -0.77 1613 |  Stanford
2644  Marsai Mason              =  -1.44      141  |   -1.79 3056 |   +0.35 1121 |  -16.74 2707 |  Lindenwood
2645  Mike Loughnane            =  -1.45      274  |   -0.32 1969 |   -1.13 2784 |   -9.32 2288 |  Northeastern
2646  Isaiah Dorceus            =  -1.45       77  |   -1.19 2800 |   -0.26 1931 |  -22.79 2936 |  Milwaukee
2647  Shamiere Green            =  -1.45      169  |   -1.41 2927 |   -0.04 1628 |  -13.96 2576 |  Lindenwood
2648  Jeremiah Johnson          =  -1.45       59  |   -0.92 2607 |   -0.53 2260 |  -18.21 2765 |  Tulsa
2649  John Broom                =  -1.45      208  |   +0.85  712 |   -2.29 3117 |   -4.06 1887 |  Vermont
2650  Jaxson Fugate             =  -1.45       61  |   -0.38 2034 |   -1.07 2753 |  -15.47 2651 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Cameron McNamee           =  -1.45      128  |   -0.10 1733 |   -1.35 2906 |   -8.59 2234 |  Dartmouth
2652  Ian Smikle                =  -1.45       89  |   +0.10 1499 |   -1.55 2989 |  -17.55 2747 |  UNI
2653  Yoda Oke                  =  -1.46      137  |   +0.22 1364 |   -1.67 3028 |  -14.53 2606 |  Sam Houston
2654  Dylan Faulkner            =  -1.46      205  |   +0.65  900 |   -2.11 3098 |   -0.63 1597 |  Clemson
2655  Trey Simmons              =  -1.46       89  |   -1.30 2866 |   -0.16 1796 |   -8.87 2252 |  Bowling Green
2656  Nedas Cholevinskas        =  -1.46       63  |   -0.81 2525 |   -0.65 2386 |  -17.46 2743 |  Quinnipiac
2657  Cam Cole                  =  -1.46      172  |   -2.16 3106 |   +0.70  725 |  -13.71 2552 |  Navy
2658  Lucas Lueth               =  -1.47      205  |   -0.72 2417 |   -0.75 2493 |   -8.02 2172 |  Penn
2659  Symon Ghai                =  -1.48       59  |   -0.82 2532 |   -0.66 2398 |  -15.94 2666 |  Northwestern
2660  Joven Dulay               =  -1.48       74  |   +0.49 1073 |   -1.97 3088 |  -21.89 2909 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Deshawn Jean-Charles      =  -1.49       78  |   -0.68 2377 |   -0.80 2538 |  -16.04 2669 |  LIU
2662  Andre Wright Jr.          =  -1.49      221  |   -0.35 2006 |   -1.14 2789 |   -8.51 2223 |  Campbell
2663  Tre Norman                =  -1.49      164  |   -0.49 2169 |   -1.00 2699 |  -17.83 2757 |  Milwaukee
2664  Seth Joba                 =  -1.49      124  |   -0.35 2011 |   -1.14 2791 |  -12.34 2475 |  Idaho
2665  John Awoke                =  -1.49      130  |   -0.00 1609 |   -1.49 2960 |   -9.53 2305 |  Morgan St.
2666  Fidel Rotta               =  -1.50      137  |   -0.92 2613 |   -0.58 2307 |  -17.26 2729 |  Niagara
2667  Chris Lockett Jr.         =  -1.50      255  |   -0.20 1848 |   -1.29 2876 |   -8.27 2199 |  Jacksonville St.
2668  Dramane Camara            =  -1.50      110  |   -0.49 2171 |   -1.01 2707 |  -21.68 2903 |  Norfolk St.
2669  Bradley Ballinger         =  -1.50       59  |   -0.34 1996 |   -1.16 2807 |  -22.68 2934 |  New Haven
2670  Trey Patterson            =  -1.50      146  |   -1.48 2956 |   -0.03 1618 |  -16.71 2701 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Bobby Gardner             =  -1.51      216  |   -1.45 2942 |   -0.06 1668 |  -20.78 2869 |  UMES
2672  Isaiah Campbell-Finch     =  -1.51       98  |   -0.68 2369 |   -0.83 2569 |   -8.92 2262 |  Samford
2673  Elijah Mitchell           =  -1.51      172  |   -1.46 2949 |   -0.05 1648 |  -20.64 2864 |  Prairie View
2674  Caleb Thomas              =  -1.51       57  |   -0.69 2382 |   -0.82 2560 |  -20.34 2851 |  Lehigh
2675  Logan Threatt             =  -1.52       68  |   -0.59 2266 |   -0.93 2639 |  -23.20 2951 |  Denver
2676  Marquintez Dixon          =  -1.52       90  |   -1.04 2702 |   -0.48 2210 |  -21.57 2899 |  Alabama St.
2677  Lenni Kunzewitsch         =  -1.52      161  |   +1.09  517 |   -2.61 3138 |   -6.87 2086 |  South Alabama
2678  Nathan Amoran             =  -1.52      142  |   -1.33 2883 |   -0.19 1838 |  -17.36 2735 |  Idaho St.
2679  Sean Morgan               =  -1.52       96  |   -0.73 2439 |   -0.79 2524 |  -25.65 3012 |  Stetson
2680  Oswin Erhunmwunse         =  -1.52      109  |   -0.81 2526 |   -0.71 2451 |   -0.59 1593 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Mikkel Tyne               =  -1.52      105  |   -0.43 2093 |   -1.10 2765 |  -13.88 2571 |  Buffalo
2682  Hayden Wood               =  -1.53      159  |   -0.38 2044 |   -1.15 2795 |  -13.50 2541 |  Jacksonville
2683  Myles Parker              =  -1.53      100  |   -1.16 2781 |   -0.37 2081 |   -7.58 2144 |  Marist
2684  Drey Carter               =  -1.54       90  |   -0.17 1805 |   -1.37 2913 |  -18.25 2766 |  North Ala.
2685  Belal El Shakery          =  -1.54       90  |   -0.02 1636 |   -1.52 2974 |  -27.89 3048 |  Oakland
2686  Tafara Gapare             =  -1.54      182  |   -1.87 3069 |   +0.32 1163 |  -19.85 2835 |  Coppin St.
2687  Jahni Summers             =  -1.54      162  |   -0.64 2332 |   -0.90 2616 |   -5.18 1962 |  South Dakota
2688  Connor Dick               =  -1.54       67  |   -1.21 2817 |   -0.33 2022 |  -24.94 2995 |  Montana
2689  Samuele Miccoli           =  -1.55      182  |   -1.68 3025 |   +0.14 1425 |  -14.91 2627 |  Niagara
2690  EJ Smith                  =  -1.55       97  |   +0.26 1310 |   -1.81 3055 |  -20.26 2847 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Jayden Teat               =  -1.55      165  |   +0.04 1562 |   -1.59 3003 |  -16.60 2697 |  Le Moyne
2692  Elijah Garner             =  -1.55      134  |   -0.77 2472 |   -0.78 2523 |  -17.43 2739 |  Idaho St.
2693  Chip Brunt                =  -1.55       99  |   -1.47 2952 |   -0.08 1694 |  -23.81 2962 |  Jackson St.
2694  Zion Walker               =  -1.55       75  |   -0.36 2021 |   -1.19 2819 |  -20.31 2849 |  Radford
2695  Jake Lemelman             =  -1.55      230  |   -0.53 2207 |   -1.02 2720 |  -13.76 2560 |  Mercyhurst
2696  Amir Taylor               =  -1.55      142  |   -0.95 2631 |   -0.61 2351 |   -7.94 2169 |  Kennesaw St.
2697  Christian Jones           =  -1.56      187  |   -0.89 2592 |   -0.67 2415 |   -1.92 1724 |  UMass Lowell
2698  Brandon Hardy             =  -1.56      159  |   +0.08 1526 |   -1.64 3015 |  -12.14 2461 |  Grambling
2699  Jhace Johnson             =  -1.57      134  |   -0.54 2220 |   -1.02 2718 |  -13.66 2546 |  Central Conn. St.
2700  Will Lovings-Watts        =  -1.58      170  |   -0.04 1651 |   -1.54 2985 |  -17.01 2721 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Justin Redmond            =  -1.58      123  |   -0.65 2339 |   -0.93 2645 |  -21.25 2888 |  West Ga.
2702  Carson Vis                =  -1.58      217  |   +0.12 1472 |   -1.70 3040 |  -10.53 2367 |  UNI
2703  Chandler Davis            =  -1.58      113  |   -0.54 2208 |   -1.05 2735 |  -24.22 2975 |  Florida A&M
2704  De'Vion Lavergne          =  -1.59      109  |   -1.01 2684 |   -0.57 2303 |  -18.76 2792 |  Louisiana
2705  Daniel Ntambwe            =  -1.59       84  |   -0.69 2378 |   -0.90 2620 |  -30.75 3083 |  Eastern Ill.
2706  Rob Diaz III              =  -1.59      191  |   -0.99 2664 |   -0.60 2339 |  -10.01 2336 |  North Dakota St.
2707  RJ Taylor                 =  -1.59      160  |   -0.30 1949 |   -1.30 2878 |  -23.67 2958 |  Oakland
2708  Luke Flynn                =  -1.59      102  |   -0.22 1870 |   -1.37 2915 |  -22.14 2921 |  Wofford
2709  Mihailo Stijovic          =  -1.59       72  |   -1.79 3057 |   +0.20 1330 |  -30.41 3080 |  Florida A&M
2710  Lohan Stephane Djiya      =  -1.60       68  |   -0.99 2668 |   -0.60 2341 |  -29.94 3075 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Daquan Davis              =  -1.60      281  |   -1.29 2863 |   -0.31 1995 |  -11.25 2415 |  LIU
2712  Garrett Shoemaker         =  -1.61      132  |   +0.01 1589 |   -1.62 3009 |  -18.13 2763 |  Southeastern La.
2713  Sebastien Emenalo         =  -1.61      100  |   -1.55 2980 |   -0.06 1669 |  -19.64 2825 |  Loyola Maryland
2714  Jaden Schutt              =  -1.61      255  |   -0.63 2319 |   -0.98 2683 |   -6.46 2058 |  Kansas St.
2715  Spence Sims               =  -1.61      242  |   -0.11 1735 |   -1.51 2970 |   -7.79 2161 |  Winthrop
2716  Dennis Evans              =  -1.61       89  |   -1.19 2805 |   -0.42 2134 |   +1.68 1383 |  Oregon St.
2717  Levi Beckwith             =  -1.61      132  |   -0.81 2520 |   -0.81 2545 |  -23.94 2965 |  UMES
2718  Trey Simpson              =  -1.62      100  |   -1.56 2989 |   -0.06 1662 |  -12.78 2503 |  Kennesaw St.
2719  Brady Kennison            =  -1.62       57  |   -0.56 2238 |   -1.05 2741 |  -25.83 3019 |  Idaho
2720  Atuka Bakhtadze           =  -1.62      103  |   -1.03 2693 |   -0.59 2324 |  -12.52 2483 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Oliver Sassella           =  -1.63       76  |   -1.23 2827 |   -0.40 2105 |  -14.12 2588 |  Iona
2722  Joshua Ingram             =  -1.63      171  |   -0.64 2329 |   -0.98 2689 |   -7.39 2119 |  Lehigh
2723  Aidan Hadaway             =  -1.63       68  |   -2.02 3091 |   +0.39 1073 |  -26.07 3023 |  Green Bay
2724  Jayden Mott               =  -1.64      104  |   -0.97 2643 |   -0.67 2409 |  -16.79 2710 |  Central Conn. St.
2725  David Castillo            =  -1.64      179  |   -0.59 2263 |   -1.05 2742 |   -3.19 1819 |  Santa Clara
2726  Luke Jungers              =  -1.64      130  |   -1.55 2981 |   -0.09 1707 |  -10.10 2340 |  Iona
2727  Jacoby Hill               =  -1.64      139  |   -1.36 2898 |   -0.28 1970 |   -6.62 2069 |  Kennesaw St.
2728  Tyler Thompson            =  -1.64      124  |   -0.94 2628 |   -0.71 2444 |  -18.14 2764 |  Montana
2729  Marcus Hall               =  -1.65      211  |   -0.35 2005 |   -1.30 2879 |  -13.03 2522 |  Green Bay
2730  JJ Starling               =  -1.65      136  |   -1.46 2950 |   -0.19 1836 |  -14.46 2602 |  Buffalo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Campbell Blogg            =  -1.65       62  |   -1.97 3085 |   +0.33 1162 |  -27.68 3043 |  Northern Colo.
2732  Shelton Henton            =  -1.65       83  |   -0.97 2647 |   -0.68 2419 |  -16.89 2715 |  Lafayette
2733  Maguire Mitchell          =  -1.65      195  |   -1.37 2902 |   -0.28 1968 |   -8.21 2191 |  Indiana St.
2734  Austin Goode              =  -1.65      105  |   -1.06 2713 |   -0.59 2328 |  -19.17 2805 |  Cal Poly
2735  Lucas Sekasi              =  -1.65      203  |   -1.01 2680 |   -0.64 2380 |   -7.84 2165 |  Quinnipiac
2736  Ibrahima Traore           =  -1.65      140  |   -1.84 3067 |   +0.19 1349 |   -8.79 2244 |  Morgan St.
2737  RChaun King               =  -1.65      129  |   -1.54 2976 |   -0.12 1741 |  -27.66 3042 |  Southern U.
2738  Bobby Cannon              =  -1.65      113  |   -1.28 2856 |   -0.37 2077 |  -30.35 3078 |  Alcorn
2739  Magnus Entenmann          =  -1.66      161  |   -0.63 2317 |   -1.02 2722 |  -22.51 2932 |  Stetson
2740  Jordan Lowery             =  -1.66      135  |   -0.70 2396 |   -0.96 2671 |  -19.81 2833 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  DaJohn Craig              =  -1.66       83  |   -1.55 2983 |   -0.12 1740 |  -19.16 2804 |  Coastal Carolina
2742  David Jevtic              =  -1.67      155  |   -0.61 2302 |   -1.05 2740 |  -18.84 2795 |  FDU
2743  Casmir Chavis             =  -1.67      155  |   -1.83 3065 |   +0.17 1387 |   -7.47 2130 |  North Texas
2744  Aleksa Ristic             =  -1.67       98  |   -0.74 2445 |   -0.93 2641 |  -12.38 2479 |  Belmont
2745  Devin Dinkins             =  -1.67       65  |   -1.18 2797 |   -0.49 2219 |  -21.70 2904 |  Delaware
2746  Emmett Marquardt          =  -1.67      175  |   -0.82 2535 |   -0.85 2579 |  -16.06 2670 |  Eastern Wash.
2747  Makoi Mabor Makoi         =  -1.67      176  |   -0.89 2594 |   -0.78 2520 |  -14.72 2618 |  Mercer
2748  Jalen Calloway            =  -1.67      104  |   -0.32 1973 |   -1.35 2907 |  -33.97 3110 |  Eastern Ill.
2749  Tybo Bailey               =  -1.68      118  |   -1.11 2748 |   -0.56 2296 |  -17.65 2750 |  Southeastern La.
2750  Carl Parrish              =  -1.68      157  |   -0.11 1738 |   -1.57 2995 |  -16.50 2691 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Daveyon Lydner            =  -1.68       84  |   -0.88 2585 |   -0.80 2540 |  -24.17 2973 |  Coppin St.
2752  Zack Parks                =  -1.69      161  |   -1.12 2759 |   -0.56 2297 |   -7.57 2143 |  North Dakota
2753  Martins Kilups            =  -1.69      104  |   -0.25 1898 |   -1.44 2944 |  -16.70 2700 |  Oral Roberts
2754  Kase Wynott               =  -1.69      168  |   -0.81 2529 |   -0.88 2597 |  -11.53 2427 |  Idaho
2755  Keziah Ekissi             =  -1.69      130  |   +0.07 1527 |   -1.76 3049 |  -10.00 2335 |  CSUN
2756  Chris Walker              =  -1.69      147  |   -1.43 2932 |   -0.27 1937 |  -21.47 2897 |  Norfolk St.
2757  Victor Ezeh               =  -1.70      114  |   -1.25 2841 |   -0.45 2178 |  -24.23 2976 |  UMES
2758  James Evans Jr.           =  -1.70       74  |   -1.90 3072 |   +0.20 1336 |  -16.25 2683 |  UC Riverside
2759  Jayden Wright             =  -1.70      100  |   -1.24 2838 |   -0.46 2190 |  -32.28 3095 |  Eastern Ill.
2760  Xavier Abreu              =  -1.71      104  |   -0.27 1924 |   -1.44 2945 |   -8.16 2186 |  Col. of Charleston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Trent Edwards             =  -1.71      194  |   -2.31 3121 |   +0.60  842 |   -7.04 2096 |  Morgan St.
2762  Dan Mukuna                =  -1.71      150  |   -1.49 2961 |   -0.22 1884 |  -17.10 2725 |  A&M-Corpus Christi
2763  Leo Beath                 =  -1.71      146  |   -0.28 1938 |   -1.43 2941 |  -10.98 2396 |  UC San Diego
2764  Isaiah Vick               =  -1.72      163  |   -1.74 3038 |   +0.02 1571 |  -14.00 2581 |  Northwestern St.
2765  Yesan Warren              =  -1.72       64  |   -1.68 3027 |   -0.04 1630 |  -28.03 3049 |  Southern Ind.
2766  Adrame Diongue            =  -1.72       92  |   -0.80 2508 |   -0.93 2638 |  -21.32 2892 |  New Mexico St.
2767  Anthony Breland           =  -1.72       90  |   -1.03 2689 |   -0.70 2437 |  -24.46 2980 |  Southern Utah
2768  Ibrahim Olajuwon          =  -1.72       62  |   -1.24 2837 |   -0.48 2213 |  -36.16 3120 |  Southern U.
2769  LoLo Rudolph              =  -1.73       63  |   -0.66 2348 |   -1.07 2752 |  -25.01 2998 |  Montana
2770  Alphonzo Billups III      =  -1.73      208  |   -0.50 2174 |   -1.23 2843 |   -9.68 2313 |  Longwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Anton Safin               =  -1.73       70  |   -0.34 1990 |   -1.40 2928 |  -18.74 2789 |  California Baptist
2772  Riley Fox                 =  -1.73      236  |   -0.78 2484 |   -0.96 2664 |   -8.94 2267 |  Yale
2773  Mark Brown                =  -1.73      143  |   -0.29 1941 |   -1.45 2947 |  -22.43 2929 |  Utah Tech
2774  Mason Porter-Brown        =  -1.73      110  |   -0.77 2474 |   -0.97 2674 |   -8.33 2204 |  Fla. Atlantic
2775  Jack Sullivan             =  -1.73      201  |   -0.83 2546 |   -0.91 2623 |  -10.05 2337 |  Yale
2776  Spence Wewe               =  -1.74       78  |   -1.49 2962 |   -0.25 1913 |  -22.44 2930 |  Hofstra
2777  Mekhi Connor              =  -1.74      133  |   -1.34 2889 |   -0.39 2099 |  -17.45 2741 |  UIW
2778  Iliam Fevry               =  -1.74       69  |   -0.69 2390 |   -1.04 2733 |  -12.49 2481 |  South Dakota
2779  David Terrell Jr.         =  -1.74      152  |   -0.59 2272 |   -1.15 2797 |   +2.57 1310 |  SMU
2780  Papa Kounta               =  -1.74       67  |   -0.72 2416 |   -1.02 2721 |  -16.07 2671 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Chase Rawlins             =  -1.74      160  |   -0.78 2489 |   -0.96 2669 |   -6.37 2053 |  UC Davis
2782  Danny Young               =  -1.74      135  |   -1.58 2996 |   -0.16 1803 |  -13.98 2578 |  New Haven
2783  Xander Wedlow             =  -1.75       87  |   -1.27 2848 |   -0.48 2211 |  -26.32 3029 |  Texas Southern
2784  Sean Blake                =  -1.75      123  |   -1.47 2955 |   -0.28 1962 |  -16.58 2695 |  Ball St.
2785  Spencer Elliott           =  -1.75       73  |   -1.12 2751 |   -0.63 2376 |  -11.14 2409 |  UNCW
2786  Terrence Hampton Jr.      =  -1.75      101  |   -0.59 2278 |   -1.16 2804 |  -21.92 2910 |  Alabama St.
2787  Miles Klapper             =  -1.76      167  |   -1.04 2701 |   -0.72 2457 |  -12.21 2464 |  Idaho
2788  Will Fowler               =  -1.76      100  |   -1.77 3047 |   +0.01 1584 |  -18.27 2767 |  Canisius
2789  Cayden Ward               =  -1.76      138  |   -0.32 1968 |   -1.44 2943 |  -17.74 2752 |  Cal Poly
2790  Sidi Gueye                =  -1.76       74  |   +0.10 1492 |   -1.86 3065 |  -12.61 2491 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Hunter Caldwell           =  -1.76      138  |   -1.51 2971 |   -0.25 1916 |  -16.76 2708 |  Northern Colo.
2792  Clem Edomwonyin           =  -1.77       82  |   -0.65 2343 |   -1.12 2778 |  -18.11 2762 |  Drexel
2793  Darrae Goodwin            =  -1.77      174  |   -1.58 2998 |   -0.18 1833 |  -16.96 2719 |  UIW
2794  Duane Thompson            =  -1.77      184  |   -0.66 2347 |   -1.11 2774 |  -12.83 2506 |  Bryant
2795  Will Gerdes               =  -1.77       78  |   -0.52 2198 |   -1.25 2859 |  -19.30 2809 |  UNI
2796  Maleek Arington           =  -1.78      161  |   -1.07 2724 |   -0.70 2438 |   +0.06 1525 |  Seattle U
2797  Liam McChesney            =  -1.78       95  |   -0.52 2196 |   -1.26 2862 |  -21.03 2882 |  Manhattan
2798  Trenton Walters           =  -1.78       78  |   -1.10 2739 |   -0.68 2417 |  -24.74 2989 |  Niagara
2799  Joel Cwik                 =  -1.78      101  |   -1.10 2736 |   -0.68 2422 |  -21.60 2900 |  Winthrop
2800  Villiam Garcia Adsten     =  -1.78      151  |   -1.95 3084 |   +0.17 1384 |  -13.45 2538 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Tristen Wilson            =  -1.78      207  |   -2.13 3102 |   +0.34 1134 |  -13.35 2533 |  Holy Cross
2802  Jah'Likai King            =  -1.79      195  |   +0.11 1490 |   -1.89 3073 |   -8.38 2212 |  Little Rock
2803  Fontaine Williams, Jr.    =  -1.79      138  |   -1.47 2954 |   -0.32 2009 |  -15.49 2653 |  Southeast Mo. St.
2804  Ace Flagg                 =  -1.79      220  |   -1.64 3016 |   -0.15 1791 |  -10.57 2373 |  Maine
2805  JR Jacobs                 =  -1.79      165  |   -1.21 2813 |   -0.58 2316 |  -18.38 2773 |  FDU
2806  Zavier Fitch              =  -1.79      121  |   +0.02 1580 |   -1.82 3058 |  -14.68 2615 |  UNC Greensboro
2807  Paul McMillan IV          =  -1.80      160  |   -0.92 2614 |   -0.88 2601 |  -18.37 2772 |  Alabama St.
2808  Jovan Ristic              =  -1.80      195  |   -1.37 2904 |   -0.43 2139 |  -17.06 2722 |  UMBC
2809  Naas Cunningham           =  -1.80      190  |   -0.81 2523 |   -0.99 2695 |  -11.80 2440 |  Jacksonville St.
2810  Ace Valentine             =  -1.80      190  |   -0.72 2414 |   -1.09 2761 |  -17.51 2746 |  Robert Morris


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Ace Talbert               =  -1.80      115  |   -1.29 2860 |   -0.52 2247 |  -24.04 2968 |  Gardner-Webb
2812  Phoenix Gill              =  -1.81      130  |   -1.73 3035 |   -0.08 1689 |   -7.05 2098 |  Northwestern
2813  Oliver Kullamäe           =  -1.81       93  |   -0.00 1611 |   -1.80 3053 |   -8.07 2176 |  San Jose St.
2814  Jamai Felt                =  -1.81       74  |   -0.66 2353 |   -1.15 2794 |  -16.78 2709 |  Little Rock
2815  Josh Townley-Thomas       =  -1.81       97  |   -1.00 2670 |   -0.82 2553 |  -13.81 2564 |  South Dakota
2816  Jaiden Feroah             =  -1.81      193  |   -0.80 2507 |   -1.02 2715 |  -17.77 2753 |  Southern Utah
2817  Harrison Pickett          =  -1.81      120  |   -1.80 3059 |   -0.01 1600 |  -35.18 3119 |  Ark.-Pine Bluff
2818  Chris Tshibola            =  -1.82      148  |   -2.14 3105 |   +0.32 1166 |   -8.85 2250 |  Lehigh
2819  Josh Holloway             =  -1.82       75  |   -0.60 2281 |   -1.23 2839 |  -17.32 2734 |  Memphis
2820  Adam Tokpah               =  -1.82      119  |   -1.44 2941 |   -0.38 2086 |  -29.92 3074 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Guzman Vasilic            =  -1.83      148  |   -0.83 2554 |   -1.00 2697 |  -16.73 2705 |  Cal Poly
2822  Anastasios Rozakeas       =  -1.83       91  |   -1.42 2929 |   -0.41 2117 |  -19.73 2827 |  Mount St. Mary's
2823  Vophcy Prophete           =  -1.83      100  |   -0.82 2530 |   -1.02 2717 |  -23.49 2957 |  FDU
2824  Fazl Oshodi               =  -1.84      128  |   -1.31 2872 |   -0.53 2257 |   -8.10 2180 |  Marshall
2825  Elijah Crispin            =  -1.84      105  |   -2.10 3100 |   +0.26 1254 |  -19.91 2839 |  Bryant
2826  Justin Jones              =  -1.84      108  |   -0.91 2601 |   -0.93 2642 |  -23.99 2967 |  Norfolk St.
2827  Julien Smith              =  -1.84       65  |   -2.76 3138 |   +0.92  527 |  -24.38 2979 |  Mount St. Mary's
2828  Chol Machot               =  -1.84       85  |   -1.52 2972 |   -0.32 2007 |   -7.10 2102 |  Georgetown
2829  Eli DeLaurier             =  -1.84      105  |   -0.18 1819 |   -1.66 3022 |  -10.21 2347 |  East Carolina
2830  Jaxon Olvera              =  -1.85      187  |   -0.47 2146 |   -1.38 2918 |   -8.10 2181 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  JT Rock                   =  -1.85       72  |   -1.05 2707 |   -0.80 2534 |  -19.68 2826 |  Kansas St.
2832  Max Frazier               =  -1.85      149  |   -1.74 3039 |   -0.11 1734 |  -17.15 2726 |  Hampton
2833  Parby Kabamba             =  -1.85       66  |   -1.04 2695 |   -0.82 2555 |  -24.11 2972 |  Radford
2834  Griffin Barrouk           =  -1.85      151  |   +0.54 1024 |   -2.39 3128 |  -13.46 2539 |  Sacred Heart
2835  Andrija Radojevic         =  -1.85       73  |   -0.44 2113 |   -1.41 2937 |  -20.43 2854 |  North Dakota
2836  Jonas Zilinskas           =  -1.86      114  |   -0.55 2231 |   -1.31 2884 |  -13.68 2549 |  California Baptist
2837  Tanner Thomas             =  -1.86      152  |   -1.68 3023 |   -0.19 1834 |  -14.76 2623 |  Hofstra
2838  Landren Blocker           =  -1.87       59  |   -0.92 2606 |   -0.95 2662 |  -28.34 3052 |  Southeast Mo. St.
2839  Olavi Suutela             =  -1.87       82  |   +0.03 1571 |   -1.90 3075 |  -16.24 2681 |  UC San Diego
2840  Chamberlain Burgess       =  -1.87      109  |   -1.40 2922 |   -0.47 2200 |  -19.06 2803 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  RJ Smith                  =  -1.87      117  |   -2.53 3131 |   +0.66  776 |  -13.35 2532 |  La Salle
2842  Diego Roman               =  -1.87      204  |   -1.20 2808 |   -0.67 2411 |   -5.93 2022 |  South Alabama
2843  Latif Diouf               =  -1.87      128  |   -0.66 2354 |   -1.21 2829 |  -14.49 2605 |  Kent St.
2844  Gideon Ekukwai            =  -1.88       87  |   -1.05 2706 |   -0.83 2567 |  -17.91 2758 |  Delaware St.
2845  Brock Scholl              =  -1.88       76  |   -1.28 2854 |   -0.60 2342 |  -24.77 2990 |  Omaha
2846  Angel Montas Jr.          =  -1.88      148  |   -0.48 2157 |   -1.40 2929 |  -11.37 2418 |  Toledo
2847  Isaac Palmer              =  -1.89       68  |   -0.78 2485 |   -1.12 2779 |  -30.59 3082 |  Idaho St.
2848  Caleb McAbee              =  -1.90       84  |   -0.95 2633 |   -0.95 2656 |  -19.22 2807 |  Campbell
2849  Jordan Briggs             =  -1.90      138  |   -1.13 2770 |   -0.77 2506 |  -23.75 2959 |  Detroit Mercy
2850  Kam Wylie                 =  -1.90       64  |   -1.11 2740 |   -0.80 2536 |  -31.51 3088 |  Rider


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Christian Barnes          =  -1.91       77  |   -1.59 2999 |   -0.32 2010 |  -22.31 2925 |  South Carolina St.
2852  Kobe Butler               =  -1.91       74  |   -1.06 2715 |   -0.85 2577 |  -29.88 3071 |  Jackson St.
2853  Travelle Bryson           =  -1.91       84  |   -1.33 2884 |   -0.58 2310 |  -20.96 2877 |  Western Caro.
2854  Yanis Ndjonga             =  -1.92      153  |   -1.00 2672 |   -0.92 2631 |  -17.28 2730 |  Southeastern La.
2855  Or Ashkenazi              =  -1.92       68  |   -0.60 2289 |   -1.32 2890 |  -28.19 3050 |  Lipscomb
2856  Cole Edelen               =  -1.92      103  |   -1.78 3051 |   -0.14 1773 |  -10.41 2357 |  Fairfield
2857  Josh Pratt                =  -1.93      134  |   -1.41 2925 |   -0.52 2253 |   -1.18 1651 |  Columbia
2858  Treven Raymon             =  -1.93       85  |   -1.01 2683 |   -0.92 2627 |  -19.85 2837 |  South Carolina St.
2859  Khalil Williams           =  -1.93      124  |   -0.96 2638 |   -0.97 2681 |  -20.63 2862 |  Le Moyne
2860  Deondrea Lindsey          =  -1.93       92  |   -1.19 2801 |   -0.74 2483 |  -25.19 3003 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Jonathan Noudjihidi       =  -1.93       72  |   -1.47 2951 |   -0.47 2202 |  -24.99 2997 |  Saint Peter's
2862  Kean Webb                 =  -1.93       68  |   -1.40 2917 |   -0.54 2270 |  -25.19 3002 |  UAlbany
2863  Carter Evanson            =  -1.93      189  |   -0.59 2268 |   -1.35 2904 |   -7.57 2142 |  North Dakota
2864  Josh Smith                =  -1.95      105  |   -1.23 2828 |   -0.71 2455 |  -11.55 2431 |  Duquesne
2865  Ollie Engen               =  -1.95      311  |   -1.23 2826 |   -0.72 2465 |   -5.40 1975 |  UAlbany
2866  Grant Stubblefield        =  -1.95      228  |   -1.21 2818 |   -0.74 2478 |  -12.81 2505 |  Omaha
2867  Desmond Williams          =  -1.96       89  |   -0.54 2219 |   -1.41 2939 |  -14.47 2603 |  South Alabama
2868  Casey Jones               =  -1.96       92  |   -1.58 2997 |   -0.38 2082 |  -14.82 2624 |  Washington St.
2869  Tyler Ringgold            =  -1.96      194  |   -0.75 2456 |   -1.20 2825 |   -9.52 2303 |  Tulane
2870  Roderick Williams Jr      =  -1.96      118  |   -0.66 2346 |   -1.30 2882 |  -14.12 2587 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Iverson King              =  -1.97       95  |   -0.31 1965 |   -1.66 3023 |  -21.25 2889 |  Presbyterian
2872  Josiah Coleman            =  -1.98      162  |   -3.21 3145 |   +1.24  310 |   -8.97 2271 |  New Hampshire
2873  Amont'e Allen-Johnson     =  -1.98      209  |   -0.80 2514 |   -1.18 2813 |  -13.98 2579 |  USC Upstate
2874  Hussain Williams          =  -1.98      105  |   -1.56 2990 |   -0.42 2128 |  -24.65 2987 |  Coppin St.
2875  Camden Karel              =  -1.98       57  |   -0.15 1774 |   -1.84 3060 |  -19.85 2836 |  Bowling Green
2876  Adrian Petkovic           =  -1.99       57  |   -1.44 2939 |   -0.54 2273 |  -21.95 2911 |  Drexel
2877  Jason Kimbrough Jr.       =  -1.99      208  |   -0.70 2391 |   -1.29 2875 |  -21.52 2898 |  Texas Southern
2878  Keyshawn Mitchell         =  -1.99      166  |   -1.82 3063 |   -0.17 1810 |  -10.85 2387 |  Iona
2879  David Burnett             =  -1.99      195  |   -0.75 2455 |   -1.24 2845 |  -13.91 2573 |  Navy
2880  LeBron Thomas             =  -1.99       64  |   -1.22 2822 |   -0.77 2509 |  -29.90 3072 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Deandre Jones             =  -2.00      116  |   -1.72 3034 |   -0.28 1959 |  -22.15 2923 |  Cleveland St.
2882  Rontavious Blackshear     =  -2.00       74  |   -1.40 2923 |   -0.59 2330 |  -27.51 3039 |  Niagara
2883  Trevor Hennig             =  -2.00      141  |   -0.63 2316 |   -1.37 2914 |  -10.99 2397 |  ETSU
2884  Ralph Martino Jr.         =  -2.00      106  |   -0.86 2573 |   -1.14 2793 |  -28.33 3051 |  Florida A&M
2885  Andre Pasha               =  -2.01      191  |   -1.82 3062 |   -0.19 1848 |  -12.57 2486 |  Bryant
2886  Ladji Dembele             =  -2.01      115  |   -0.34 1995 |   -1.67 3029 |  -12.91 2512 |  Washington St.
2887  Camden Thompson           =  -2.01      180  |   -0.79 2500 |   -1.23 2838 |  -24.05 2969 |  Oakland
2888  Jalen Griffith            =  -2.02      104  |   -1.21 2816 |   -0.80 2539 |  -23.10 2949 |  Eastern Wash.
2889  Cortez Graham-Howard      =  -2.02       77  |   -1.02 2687 |   -1.00 2701 |  -25.36 3005 |  North Ala.
2890  Teon Tindal               =  -2.02       78  |   -1.11 2747 |   -0.90 2622 |  -20.59 2858 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Reece Hagy                =  -2.02       75  |   -1.30 2870 |   -0.72 2458 |  -15.46 2650 |  IU Indy
2892  Donovan Rakotonanahary    =  -2.02      148  |   -0.92 2617 |   -1.10 2767 |  -16.38 2688 |  Northern Ky.
2893  Jaylen Peterson           =  -2.03      165  |   -0.69 2380 |   -1.34 2901 |  -18.75 2791 |  Presbyterian
2894  Ryan Williams             =  -2.04       80  |   -0.41 2080 |   -1.62 3010 |  -24.62 2985 |  Northeastern
2895  Parrish Edmond, Jr.       =  -2.04       98  |   -0.81 2527 |   -1.22 2837 |  -13.20 2528 |  Siena
2896  Vasean Allette            =  -2.04      229  |   -1.35 2896 |   -0.69 2432 |  -14.16 2590 |  LIU
2897  Tajae Jones               =  -2.04       98  |   -1.51 2969 |   -0.53 2262 |  -32.43 3098 |  Wagner
2898  Keenan Garner             =  -2.04      164  |   +0.20 1390 |   -2.24 3113 |  -12.56 2485 |  Central Mich.
2899  Matar Diop                =  -2.05       73  |   -1.35 2890 |   -0.71 2446 |  -31.92 3090 |  Lindenwood
2900  Nick Richart              =  -2.06       91  |   -1.01 2679 |   -1.05 2736 |  -14.59 2610 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Derrian Ford              =  -2.06      199  |   -0.72 2421 |   -1.34 2897 |   -7.66 2153 |  Temple
2902  Quincy Allen              =  -2.06      147  |   -0.43 2102 |   -1.63 3014 |  -20.16 2843 |  Southeastern La.
2903  Michael Wilson Jr.        =  -2.06      242  |   -1.11 2741 |   -0.96 2666 |  -13.73 2558 |  Canisius
2904  Rayzhon Bergersen         =  -2.06       99  |   -1.42 2928 |   -0.64 2385 |   -6.74 2075 |  Boise St.
2905  Darrion Sutton            =  -2.07       95  |   -1.28 2858 |   -0.78 2521 |  -21.00 2881 |  Southeast Mo. St.
2906  Jamias Ferere             =  -2.07      117  |   +0.27 1295 |   -2.34 3122 |  -25.76 3016 |  Gardner-Webb
2907  Petar Ivancic             =  -2.08       75  |   -0.84 2560 |   -1.24 2851 |  -14.93 2629 |  CSU Bakersfield
2908  Manning Shareef           =  -2.08      113  |   -0.87 2582 |   -1.21 2827 |  -21.28 2891 |  Northern Colo.
2909  Jacoi Hutchinson          =  -2.08      190  |   -1.38 2907 |   -0.70 2440 |  -11.81 2443 |  Troy
2910  Luca Soroa Schaller       =  -2.09      250  |   -0.53 2201 |   -1.56 2992 |  -15.87 2661 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Cam Estevez               =  -2.10      127  |   -2.03 3095 |   -0.08 1688 |  -29.11 3063 |  Wagner
2912  Carson Smith              =  -2.11       57  |   +0.21 1367 |   -2.32 3120 |  -33.45 3107 |  North Dakota St.
2913  Greg Grays Jr.            =  -2.11       95  |   -0.63 2313 |   -1.48 2957 |  -27.82 3046 |  Detroit Mercy
2914  Dani Pounds               =  -2.11       90  |   -1.44 2936 |   -0.67 2416 |  -23.05 2943 |  Louisiana
2915  Dante Kearse              =  -2.13      122  |   +0.14 1459 |   -2.26 3114 |  -20.97 2878 |  Queens (NC)
2916  Chuck Hare                =  -2.14      151  |   -0.79 2504 |   -1.34 2903 |  -17.83 2756 |  Holy Cross
2917  Gavin Welch               =  -2.14      147  |   -0.76 2465 |   -1.38 2923 |  -33.20 3104 |  Eastern Ill.
2918  Dehrio McCaskill          =  -2.14      133  |   -1.30 2864 |   -0.85 2576 |  -20.23 2846 |  SIUE
2919  DJ Davis                  =  -2.14      125  |   -0.61 2296 |   -1.54 2982 |  -26.33 3030 |  Jackson St.
2920  Coen Collier              =  -2.15      110  |   -1.74 3040 |   -0.41 2121 |  -19.62 2823 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Shaedon Simpson           =  -2.17       75  |   -1.42 2931 |   -0.74 2479 |  -27.72 3044 |  Saint Peter's
2922  Jacen Holloway            =  -2.17      204  |   -1.55 2988 |   -0.62 2363 |  -12.77 2501 |  Army West Point
2923  Anthony Finkley           =  -2.18      161  |   -1.19 2804 |   -0.98 2688 |  -10.45 2362 |  La Salle
2924  Raysean Johnson           =  -2.19      129  |   -1.45 2943 |   -0.74 2476 |  -21.87 2908 |  FDU
2925  Rex Stirling              =  -2.20       79  |   -1.39 2914 |   -0.81 2543 |  -32.03 3093 |  Jacksonville
2926  Dyllan Thompson           =  -2.20      102  |   -0.69 2381 |   -1.51 2973 |  -24.94 2994 |  Weber St.
2927  Nasir Muhammad            =  -2.20      125  |   -1.31 2871 |   -0.90 2611 |  -11.18 2413 |  Delaware St.
2928  Aris Rodriguez            =  -2.21      117  |   -0.81 2522 |   -1.40 2930 |  -25.48 3009 |  Utah Tech
2929  Jeremiah Hammond          =  -2.21      113  |   -0.54 2213 |   -1.67 3025 |  -19.47 2815 |  Northern Colo.
2930  Ashton Hardaway           =  -2.21       60  |   -1.78 3054 |   -0.43 2138 |  -33.52 3108 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Zach Kraft                =  -2.21      175  |   -0.69 2383 |   -1.52 2977 |   -9.68 2312 |  North Dakota
2932  Kendall Blue              =  -2.21      119  |   -0.55 2224 |   -1.66 3024 |  -10.76 2383 |  St. Thomas (MN)
2933  Braylon Jackson           =  -2.22       63  |   -1.38 2905 |   -0.84 2574 |  -28.56 3055 |  South Carolina St.
2934  Je'kel Cotton             =  -2.22       88  |   -0.03 1638 |   -2.19 3106 |  -28.92 3062 |  Detroit Mercy
2935  Caleb Cameron             =  -2.22      179  |   -0.31 1961 |   -1.91 3078 |  -27.47 3038 |  Mississippi Val.
2936  Noah Limol                =  -2.22       74  |   -1.18 2792 |   -1.05 2738 |  -25.44 3008 |  Mount St. Mary's
2937  Brendan Johnson           =  -2.23      235  |   -2.02 3092 |   -0.21 1868 |  -20.78 2870 |  Coppin St.
2938  Ewan Steele               =  -2.23       83  |   -1.60 3001 |   -0.63 2371 |  -31.47 3087 |  Stonehill
2939  Bastien Rieber            =  -2.23      176  |   -0.92 2615 |   -1.31 2888 |  -18.60 2783 |  Niagara
2940  Rich Brisco               =  -2.23      167  |   -1.08 2726 |   -1.15 2799 |  -22.91 2940 |  Rider


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Kyrell Shaw               =  -2.23       73  |   -1.20 2810 |   -1.03 2726 |  -30.56 3081 |  Morehead St.
2942  Favour Aire               =  -2.23       80  |   -1.43 2933 |   -0.80 2541 |  -32.97 3103 |  Coppin St.
2943  KJ Greene                 =  -2.24      224  |   -1.30 2865 |   -0.94 2650 |   -9.06 2276 |  Tulane
2944  Mike James                =  -2.24      121  |   -0.89 2591 |   -1.35 2908 |  -25.08 3000 |  Alabama St.
2945  Quincy Wadley             =  -2.25       67  |   -0.60 2283 |   -1.65 3018 |  -16.08 2672 |  Oklahoma
2946  Zine Eddine Bedri         =  -2.25       94  |   -0.55 2223 |   -1.70 3039 |  -11.80 2442 |  San Jose St.
2947  Kedrick Osby              =  -2.25      128  |   -1.24 2834 |   -1.01 2705 |  -20.64 2863 |  LSU New Orleans
2948  Kyle Morgan               =  -2.25      158  |   -1.07 2720 |   -1.18 2816 |  -15.31 2645 |  Winthrop
2949  Jacob Wassler             =  -2.25      190  |   -0.37 2031 |   -1.88 3070 |  -18.51 2779 |  Bellarmine
2950  Chase Dawson              =  -2.26      152  |   -0.57 2247 |   -1.69 3035 |  -21.68 2902 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Khalil Badru              =  -2.26      116  |   -0.64 2321 |   -1.62 3011 |  -13.35 2535 |  Vermont
2952  Vince Dawson III          =  -2.27      122  |   -0.56 2234 |   -1.71 3042 |  -23.77 2960 |  Morehead St.
2953  Titas Sargiunas           =  -2.27      220  |   -1.11 2742 |   -1.17 2809 |  -13.00 2520 |  Lipscomb
2954  Pearse McGuinn            =  -2.28      104  |   -0.43 2095 |   -1.85 3063 |  -25.78 3017 |  Stonehill
2955  Julius Gizzi              =  -2.28      139  |   -0.57 2242 |   -1.71 3041 |  -21.18 2886 |  Bellarmine
2956  Nate Fouts                =  -2.28      176  |   -0.84 2561 |   -1.44 2946 |  -16.11 2673 |  Canisius
2957  Geon Hutchins             =  -2.28      112  |   -1.55 2987 |   -0.73 2471 |  -20.01 2841 |  UNI
2958  Cam Amboree               =  -2.29      101  |   -1.07 2723 |   -1.21 2830 |  -36.51 3123 |  Southern U.
2959  Jaylen Wharton            =  -2.30       87  |   -0.92 2609 |   -1.38 2919 |  -33.64 3109 |  Prairie View
2960  John St. Germain III      =  -2.30      119  |   -2.05 3097 |   -0.25 1912 |  -20.89 2873 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Rokas Zilys               =  -2.30      112  |   -1.59 3000 |   -0.71 2450 |  -13.54 2542 |  VMI
2962  Christian Richardson      =  -2.30      100  |   -0.67 2368 |   -1.63 3013 |  -38.54 3129 |  Alcorn
2963  Mekhi Fitts               =  -2.30      132  |   -1.44 2940 |   -0.86 2588 |  -19.81 2832 |  Grambling
2964  Maxime Carrio             =  -2.31       82  |   -1.20 2807 |   -1.11 2772 |  -22.33 2926 |  East Texas A&M
2965  John Roland               =  -2.31       74  |   -0.47 2137 |   -1.84 3061 |  -23.09 2947 |  William & Mary
2966  Kelcy Phipps              =  -2.31      156  |   -1.49 2960 |   -0.82 2559 |  -19.44 2814 |  UNC Asheville
2967  Sayed Sayed               =  -2.32      111  |   -1.91 3077 |   -0.41 2120 |  -27.13 3035 |  Texas Southern
2968  Jamie Phillips Jr.        =  -2.34      174  |   +0.16 1430 |   -2.50 3133 |  -18.41 2774 |  Jacksonville
2969  Cole Farrell              =  -2.34      135  |   -1.57 2994 |   -0.78 2510 |  -22.82 2937 |  Niagara
2970  Juok Riak                 =  -2.35       85  |   -0.82 2544 |   -1.52 2976 |  -29.62 3067 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Tanner Cuff               =  -2.35      133  |   -1.03 2694 |   -1.31 2889 |   -9.57 2309 |  Hawaii
2972  Taison Chatman            =  -2.35      117  |   -1.72 3033 |   -0.63 2375 |  -10.87 2389 |  Utah
2973  Jordan Pennick            =  -2.36      176  |   -0.83 2555 |   -1.53 2981 |  -12.72 2499 |  Navy
2974  Kahlil Singleton          =  -2.36      128  |   -2.06 3098 |   -0.31 1994 |  -20.61 2861 |  LSU New Orleans
2975  Ethan Blackmon            =  -2.37       75  |   -1.55 2984 |   -0.82 2554 |  -18.73 2788 |  Louisiana Tech
2976  Jude Haigh                =  -2.37      101  |   -1.16 2785 |   -1.20 2824 |  -25.36 3004 |  Holy Cross
2977  Khayri Dunn               =  -2.37      146  |   -0.48 2155 |   -1.89 3074 |  -20.22 2845 |  UNC Asheville
2978  Mark Lavrenov             =  -2.38      162  |   -1.00 2674 |   -1.37 2916 |  -18.54 2782 |  New Mexico St.
2979  Sean Van Dorn Jr.         =  -2.38       77  |   -0.18 1816 |   -2.20 3108 |  -43.15 3140 |  Southern U.
2980  Kevin McCarthy            =  -2.38      161  |   -1.16 2782 |   -1.22 2835 |  -15.16 2634 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Jahmari Hamilton-Brown    =  -2.39      103  |   -1.17 2787 |   -1.22 2834 |  -45.50 3142 |  Ark.-Pine Bluff
2982  Jon Carroll               =  -2.40      167  |   -0.83 2550 |   -1.57 2997 |   -7.56 2139 |  Drake
2983  Jess Esso Essis           =  -2.40      144  |   -2.17 3107 |   -0.23 1902 |  -19.38 2812 |  Cal Poly
2984  Aaron Powell              =  -2.41      101  |   -1.32 2874 |   -1.09 2763 |  -24.64 2986 |  Weber St.
2985  Daniel Michelini-Jackson  =  -2.41      167  |   -1.11 2746 |   -1.30 2880 |  -18.78 2793 |  A&M-Corpus Christi
2986  Armani Mighty             =  -2.41       60  |   -1.63 3012 |   -0.78 2519 |  -15.27 2640 |  Pittsburgh
2987  Tayshaun Wells            =  -2.42      134  |   -1.05 2709 |   -1.37 2912 |  -26.11 3024 |  Gardner-Webb
2988  Ty Francis                =  -2.42      166  |   -1.35 2892 |   -1.07 2750 |  -18.74 2790 |  Le Moyne
2989  Daniel Johnson            =  -2.42      151  |   -0.67 2366 |   -1.74 3047 |  -23.06 2945 |  Bethune-Cookman
2990  Brady Loughlin            =  -2.42      198  |   -1.73 3037 |   -0.69 2429 |   -7.87 2166 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Ethan Duncan              =  -2.43      147  |   -1.13 2765 |   -1.31 2883 |  -12.71 2497 |  California Baptist
2992  Nigel Thomas              =  -2.43      101  |   -0.87 2577 |   -1.57 2998 |  -36.37 3122 |  Alcorn
2993  Eddie Placer              =  -2.44      136  |   -0.93 2622 |   -1.51 2967 |  -19.58 2820 |  North Florida
2994  Devon Arlington           =  -2.44      117  |   -1.10 2737 |   -1.34 2898 |  -23.33 2953 |  Stonehill
2995  Jayden Kelsey             =  -2.44      140  |   -0.89 2589 |   -1.56 2991 |  -12.95 2515 |  Binghamton
2996  Eddie Cooke III           =  -2.45      119  |   -2.34 3122 |   -0.11 1729 |  -24.83 2991 |  Robert Morris
2997  Truman Byrne              =  -2.45      161  |   -0.65 2342 |   -1.80 3054 |  -18.96 2800 |  Lipscomb
2998  Kaden Rickard             =  -2.47       98  |   -1.61 3002 |   -0.87 2591 |  -13.46 2540 |  Kennesaw St.
2999  Seth Brown                =  -2.47      159  |   -1.69 3028 |   -0.78 2522 |  -24.36 2978 |  Gardner-Webb
3000  Sean Griffin              =  -2.48       99  |   -1.94 3082 |   -0.53 2263 |  -24.51 2981 |  Navy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Jah-Mel Bruce             =  -2.49      112  |   -1.72 3032 |   -0.77 2503 |  -20.75 2868 |  Nicholls
3002  Jo Van Buggenhout         =  -2.49       92  |   -1.38 2906 |   -1.11 2773 |  -21.77 2907 |  Sacred Heart
3003  Jayden Moore              =  -2.49      116  |   -1.27 2850 |   -1.22 2833 |  -16.55 2694 |  North Dakota
3004  Royal Blue Smith          =  -2.50      122  |   -0.58 2257 |   -1.92 3079 |  -10.53 2366 |  Arkansas St.
3005  Phillip Tillman           =  -2.51      231  |   -1.89 3070 |   -0.61 2356 |  -21.99 2914 |  ULM
3006  Denver Anglin             =  -2.51      155  |   -0.57 2249 |   -1.93 3081 |  -14.23 2593 |  Merrimack
3007  Luke Soden                =  -2.52      166  |   -0.24 1886 |   -2.28 3115 |  -19.04 2802 |  Bucknell
3008  Deven Bates               =  -2.52       80  |   -1.30 2867 |   -1.22 2836 |  -20.86 2872 |  Louisiana Tech
3009  Roman Miller              =  -2.53       71  |   -0.80 2513 |   -1.73 3045 |  -37.40 3126 |  Stetson
3010  Jakai Sanders             =  -2.55      124  |   -1.05 2705 |   -1.50 2965 |  -25.43 3007 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Jamyron Keller            =  -2.55      118  |   -1.63 3013 |   -0.92 2633 |  -22.00 2915 |  Louisiana
3012  J.C. Riley Jr.            =  -2.55       79  |   -0.60 2285 |   -1.96 3083 |  -31.93 3091 |  Norfolk St.
3013  Anthony Arrington, Jr.    =  -2.56      157  |   -1.13 2771 |   -1.43 2940 |  -17.92 2759 |  Mount St. Mary's
3014  Braylon Johnson           =  -2.56      110  |   -0.97 2649 |   -1.59 3002 |  -42.13 3139 |  Ark.-Pine Bluff
3015  Justin Page               =  -2.56      142  |   -0.36 2018 |   -2.20 3109 |  -32.35 3096 |  Southern U.
3016  Chris Fields Jr.          =  -2.57      286  |   -0.72 2420 |   -1.84 3062 |  -23.39 2955 |  Oakland
3017  Jordan Skyers             =  -2.57      182  |   -1.07 2722 |   -1.50 2962 |  -21.72 2905 |  Norfolk St.
3018  Nick Jones                =  -2.59       81  |   -1.45 2945 |   -1.13 2788 |  -26.25 3028 |  LSU New Orleans
3019  Joshua DeCady             =  -2.59      121  |   -1.81 3061 |   -0.78 2517 |  -19.51 2816 |  Hofstra
3020  Adam Boyd                 =  -2.59      138  |   -1.61 3004 |   -0.98 2684 |   -9.08 2277 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Robert Cowherd            =  -2.61      113  |   -0.80 2515 |   -1.81 3056 |  -29.51 3066 |  ULM
3022  Godswill Erheriene        =  -2.61      174  |   -1.80 3058 |   -0.81 2549 |  -19.75 2828 |  UIW
3023  Sadiku Ibine Ayo          =  -2.64      145  |   -0.99 2663 |   -1.64 3016 |  -13.82 2565 |  Iona
3024  JR Bartelus               =  -2.65      131  |   -2.22 3112 |   -0.43 2145 |  -23.82 2963 |  North Florida
3025  Luke Mayberry             =  -2.65       94  |   -1.33 2880 |   -1.32 2894 |  -26.35 3032 |  Navy
3026  Caden Hawkins             =  -2.65       58  |   -0.79 2502 |   -1.86 3064 |  -29.70 3069 |  Southern Ill.
3027  Josiah Dunham             =  -2.66      129  |   -2.11 3101 |   -0.55 2287 |  -23.47 2956 |  Southern Ind.
3028  Devin Davenport           =  -2.66       95  |   -1.01 2682 |   -1.65 3019 |  -41.19 3136 |  Eastern Ill.
3029  Caleb Williams            =  -2.67      153  |   -0.78 2492 |   -1.89 3072 |  -21.65 2901 |  Jacksonville
3030  Kehlin Farooq             =  -2.68      180  |   +0.13 1462 |   -2.82 3143 |  -25.51 3010 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Kyle Pock                 =  -2.69       72  |   -1.12 2760 |   -1.56 2993 |  -27.25 3036 |  UNI
3032  Ty Bevins                 =  -2.69      184  |   -0.71 2403 |   -1.98 3089 |  -22.90 2939 |  Rider
3033  Xavier Istomin-Monroe     =  -2.70      132  |   -1.32 2873 |   -1.38 2922 |  -30.12 3077 |  Detroit Mercy
3034  Brett Wright              =  -2.70      127  |   -0.41 2074 |   -2.29 3116 |  -20.71 2867 |  Long Beach St.
3035  Andrew Crawford           =  -2.71      141  |   -2.31 3120 |   -0.40 2109 |  -22.14 2920 |  Northern Colo.
3036  Willie Foster             =  -2.71      222  |   -1.44 2935 |   -1.28 2869 |  -16.21 2679 |  Northern Ky.
3037  Steven Huan               =  -2.73       73  |   -2.49 3130 |   -0.23 1903 |  -34.31 3114 |  UMBC
3038  Dylan Warlick             =  -2.73      186  |   -1.47 2953 |   -1.27 2864 |  -22.37 2928 |  Weber St.
3039  Preist Ryan               =  -2.74      225  |   -1.63 3009 |   -1.11 2776 |  -15.27 2642 |  Canisius
3040  Drew McKenna              =  -2.75      146  |   -3.47 3146 |   +0.72  714 |  -16.16 2677 |  New Hampshire


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Rocco Lamuno              =  -2.75      228  |   -0.87 2579 |   -1.89 3071 |  -18.42 2776 |  Bucknell
3042  Everett Barnes            =  -2.76      116  |   -1.76 3046 |   -0.99 2696 |  -25.95 3021 |  Loyola Maryland
3043  Dayjaun Anderson          =  -2.76      259  |   -1.19 2803 |   -1.57 2996 |  -21.18 2887 |  ULM
3044  Jackson Seastrunk         =  -2.77       81  |   -1.12 2757 |   -1.65 3017 |  -23.80 2961 |  Bradley
3045  Nikk Williams             =  -2.77      126  |   -1.97 3086 |   -0.80 2532 |  -29.46 3065 |  Jackson St.
3046  London Maiden             =  -2.78      171  |   -1.55 2982 |   -1.23 2840 |  -25.16 3001 |  Detroit Mercy
3047  Quron Elliott             =  -2.80      120  |   -0.93 2623 |   -1.86 3066 |  -22.98 2941 |  Manhattan
3048  Augustine Ekwe            =  -2.81      195  |   -1.58 2995 |   -1.24 2848 |  -21.42 2895 |  Weber St.
3049  Kenneth Chime             =  -2.81      152  |   -0.76 2471 |   -2.05 3094 |  -24.60 2984 |  West Ga.
3050  Victor Vanderstraeten     =  -2.82      254  |   -1.34 2885 |   -1.48 2955 |  -18.42 2775 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Tory James Jr.            =  -2.82      140  |   -1.65 3020 |   -1.17 2810 |  -32.26 3094 |  Mississippi Val.
3052  Langston Reynolds         =  -2.83      159  |   -2.27 3115 |   -0.55 2288 |  -19.88 2838 |  Northern Colo.
3053  Deraje Agbaosi            =  -2.83      182  |   -2.41 3125 |   -0.42 2129 |  -19.52 2817 |  Mercyhurst
3054  Elijah Elliott            =  -2.86      149  |   -1.25 2843 |   -1.61 3008 |  -20.60 2859 |  North Florida
3055  Gabriel Martinez          =  -2.87      178  |   -1.17 2788 |   -1.69 3038 |  -30.09 3076 |  Mississippi Val.
3056  Devin Booker              =  -2.87      152  |   -1.39 2915 |   -1.48 2953 |  -16.60 2696 |  La Salle
3057  Saxby Sunderland          =  -2.89      168  |   -1.94 3081 |   -0.95 2657 |  -31.01 3085 |  Alcorn
3058  Aaron Hall                =  -2.89       92  |   -2.18 3108 |   -0.71 2454 |  -37.80 3127 |  Southern U.
3059  Daniel Thomas             =  -2.90      193  |   -0.85 2567 |   -2.05 3093 |  -18.53 2781 |  UNC Asheville
3060  Davius Loury              =  -2.90       98  |   -1.72 3031 |   -1.19 2817 |  -31.78 3089 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Nathan Ojukwu             =  -2.91      108  |   -0.77 2482 |   -2.13 3103 |  -27.60 3041 |  Northwestern St.
3062  Dorian McMillian          =  -2.92      244  |   -2.18 3110 |   -0.74 2477 |  -22.26 2924 |  Jackson St.
3063  James Jones               =  -2.95      140  |   -1.81 3060 |   -1.14 2792 |  -19.77 2829 |  Central Conn. St.
3064  Tymias Williams           =  -2.95      205  |   -1.13 2762 |   -1.82 3059 |  -28.70 3059 |  Mississippi Val.
3065  Vince Buzelis             =  -2.95      203  |   -1.57 2993 |   -1.38 2925 |   -9.41 2292 |  South Dakota
3066  Nassim Mashhour           =  -2.95      282  |   -0.90 2596 |   -2.05 3095 |  -24.29 2977 |  Oakland
3067  Jermaine Coleman          =  -2.95      101  |   -1.64 3019 |   -1.31 2887 |  -27.59 3040 |  Youngstown St.
3068  Flash Burton              =  -2.96      214  |   -2.23 3113 |   -0.73 2469 |  -21.34 2894 |  UMBC
3069  Tyrell Bowles             =  -2.96      198  |   -2.89 3141 |   -0.08 1687 |  -16.73 2704 |  LIU
3070  Kaden Stuckey             =  -2.97      103  |   -1.10 2735 |   -1.87 3068 |  -33.39 3106 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Miles Webb                =  -3.01      137  |   -1.10 2734 |   -1.91 3077 |  -22.60 2933 |  USC Upstate
3072  Jackson Furman            =  -3.01      167  |   -1.33 2881 |   -1.68 3032 |  -21.97 2913 |  Southeastern La.
3073  Ayden Carter              =  -3.03      168  |   -0.28 1939 |   -2.75 3141 |  -25.43 3006 |  Detroit Mercy
3074  Tayvion Tangiora          =  -3.03       72  |   -1.42 2930 |   -1.61 3007 |  -38.33 3128 |  Morehead St.
3075  Ta'Zir Smith              =  -3.04      122  |   -1.91 3074 |   -1.13 2786 |  -28.42 3054 |  Robert Morris
3076  Antonio Baker Jr.         =  -3.04       65  |   -1.17 2786 |   -1.88 3069 |  -46.44 3143 |  Florida A&M
3077  Tanner Vogel              =  -3.04      124  |   -0.86 2570 |   -2.19 3104 |  -40.80 3135 |  Eastern Ill.
3078  Danny Stephens            =  -3.06      157  |   -2.28 3118 |   -0.77 2507 |  -16.80 2711 |  Western Ill.
3079  Jalen Brown               =  -3.07       97  |   -1.48 2958 |   -1.59 3000 |  -29.62 3068 |  Montana
3080  Kade Sebastian            =  -3.08       57  |   -2.08 3099 |   -1.01 2704 |  -36.77 3125 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Rocco Awad                =  -3.08      147  |   -2.74 3137 |   -0.34 2039 |  -25.07 2999 |  NJIT
3082  Patrick O'Brien           =  -3.10      140  |   -2.77 3139 |   -0.33 2026 |  -25.70 3013 |  Bucknell
3083  Ken Walker                =  -3.11      107  |   -1.77 3050 |   -1.34 2899 |  -27.81 3045 |  Saint Peter's
3084  Ben Kalonji               =  -3.11      138  |   -1.44 2938 |   -1.67 3030 |  -26.12 3025 |  Chicago St.
3085  Armari Carraway           =  -3.13       89  |   -1.02 2685 |   -2.11 3100 |  -34.80 3117 |  Chicago St.
3086  Matt Anglo                =  -3.14      131  |   -1.22 2819 |   -1.93 3080 |  -34.47 3115 |  Mississippi Val.
3087  Mark Butler               =  -3.15      165  |   -1.91 3076 |   -1.24 2846 |  -27.85 3047 |  Rider
3088  Aidan Richard             =  -3.17      220  |   -2.29 3119 |   -0.88 2604 |  -17.29 2731 |  Holy Cross
3089  Tai Hamilton              =  -3.17       99  |   -1.91 3078 |   -1.26 2860 |  -28.42 3053 |  Winthrop
3090  Calvin Sirmans            =  -3.19      192  |   -1.15 2780 |   -2.03 3092 |  -32.92 3102 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Trey Thomas               =  -3.20      182  |   -1.73 3036 |   -1.47 2951 |  -30.88 3084 |  Alcorn
3092  Juaquin Dixon             =  -3.23      120  |   -2.03 3096 |   -1.19 2822 |  -28.89 3061 |  West Ga.
3093  Ben Pearce                =  -3.24      229  |   -2.28 3117 |   -0.97 2677 |  -17.46 2744 |  Manhattan
3094  Brandon Weston            =  -3.25      132  |   -1.28 2855 |   -1.97 3087 |  -18.93 2799 |  Southern Miss.
3095  Chris Arias               =  -3.26      182  |   -0.50 2175 |   -2.76 3142 |  -16.34 2686 |  Wofford
3096  Carter Berg-McLean        =  -3.27      181  |   -1.97 3087 |   -1.30 2877 |  -20.57 2857 |  Loyola Maryland
3097  Trey Perry                =  -3.27      180  |   -1.77 3048 |   -1.50 2966 |  -19.55 2819 |  Coastal Carolina
3098  Saadiq Moore              =  -3.28      131  |   -1.94 3080 |   -1.34 2902 |  -31.99 3092 |  UMES
3099  Cahmai Crosby             =  -3.29      188  |   -1.63 3010 |   -1.66 3021 |  -21.00 2879 |  Omaha
3100  Alvin Cole                =  -3.30      153  |   -2.88 3140 |   -0.41 2127 |  -29.92 3073 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Pavle Stosic              =  -3.31       98  |   -1.62 3008 |   -1.69 3036 |  -36.70 3124 |  FDU
3102  Jinwoo Kim                =  -3.32      214  |   -1.64 3018 |   -1.68 3031 |  -17.36 2736 |  Navy
3103  Killian Gribben           =  -3.32      143  |   -2.14 3104 |   -1.18 2814 |  -22.04 2916 |  Maine
3104  Josh Powell               =  -3.33      118  |   -1.99 3090 |   -1.34 2896 |  -38.94 3131 |  Alcorn
3105  Taj Bryant                =  -3.33      135  |   -3.04 3144 |   -0.30 1981 |  -34.01 3112 |  Wagner
3106  Braylhan Thomas           =  -3.34      138  |   -1.68 3026 |   -1.65 3020 |  -34.82 3118 |  Alcorn
3107  Marqueas Bell             =  -3.35      119  |   -1.74 3044 |   -1.60 3006 |  -24.89 2993 |  Southeast Mo. St.
3108  John Kelly                =  -3.35      179  |   -2.58 3133 |   -0.77 2500 |  -24.18 2974 |  NJIT
3109  Lance Stone               =  -3.35      176  |   -0.98 2658 |   -2.36 3127 |  -26.93 3034 |  Detroit Mercy
3110  Warren Marshall IV        =  -3.35      165  |   -1.85 3068 |   -1.50 2963 |  -29.85 3070 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Chas Lewless              =  -3.39      154  |   -2.49 3129 |   -0.90 2612 |  -26.23 3027 |  West Ga.
3112  Devin Ceaser              =  -3.39      176  |   -2.43 3126 |   -0.96 2670 |  -23.21 2952 |  UMBC
3113  B.J. Davis-Ray            =  -3.39      232  |   -1.99 3089 |   -1.41 2934 |  -17.30 2732 |  Northern Ky.
3114  Xavier Spencer            =  -3.41      177  |   -2.59 3134 |   -0.82 2556 |  -22.87 2938 |  Lindenwood
3115  Khalil Farmer             =  -3.44      189  |   -1.12 2754 |   -2.32 3121 |  -25.99 3022 |  Rider
3116  Rayvon Griffith           =  -3.46      155  |   -0.22 1869 |   -3.24 3146 |  -24.52 2982 |  Cleveland St.
3117  Micah Bell                =  -3.49      125  |   -2.27 3114 |   -1.22 2831 |  -32.87 3101 |  Prairie View
3118  CJ Smith                  =  -3.54      195  |   -1.74 3041 |   -1.79 3052 |  -39.42 3132 |  Ark.-Pine Bluff
3119  Bryce Baker               =  -3.54      205  |   -1.13 2767 |   -2.41 3131 |  -25.93 3020 |  Rider
3120  Bahsil Laster             =  -3.55      178  |   -1.32 2877 |   -2.22 3111 |  -25.79 3018 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Jalen Tatum               =  -3.55      254  |   -2.20 3111 |   -1.35 2909 |  -36.22 3121 |  Ark.-Pine Bluff
3122  Bryan Akanmu              =  -3.56       66  |   -1.17 2790 |   -2.39 3129 |  -48.73 3146 |  Chicago St.
3123  Gabe Pickens              =  -3.58       72  |   -1.05 2708 |   -2.53 3134 |  -40.05 3134 |  New Mexico St.
3124  Mario Tatum, Jr.          =  -3.58      225  |   -1.49 2964 |   -2.09 3097 |  -21.12 2884 |  NJIT
3125  Jackson Skipper           =  -3.62      123  |   -1.91 3075 |   -1.71 3043 |  -32.40 3097 |  Gardner-Webb
3126  Tyler Spratt              =  -3.64      208  |   -1.53 2973 |   -2.12 3102 |  -26.51 3033 |  Detroit Mercy
3127  Trenton Ruth              =  -3.68      131  |   -1.22 2823 |   -2.46 3132 |  -28.84 3060 |  Stonehill
3128  Nicholas McLean           =  -3.75      135  |   -1.54 2977 |   -2.21 3110 |  -27.46 3037 |  Queens (NC)
3129  Jai’chaunn Hayes          =  -3.76      195  |   -1.90 3071 |   -1.86 3067 |  -39.90 3133 |  Ark.-Pine Bluff
3130  Grant Whitaker            =  -3.84      115  |   -1.18 2793 |   -2.66 3139 |  -34.30 3113 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Clarence Massamba         =  -3.86      145  |   -2.40 3124 |   -1.46 2949 |  -15.77 2657 |  UC Davis
3132  Ries Naugle               =  -3.87      203  |   -1.53 2975 |   -2.34 3124 |  -19.94 2840 |  USC Upstate
3133  Karris Bilal              =  -3.88      235  |   -1.94 3079 |   -1.94 3082 |  -25.71 3014 |  Texas Southern
3134  Clinton Efinda            =  -3.90      234  |   -1.56 2991 |   -2.34 3123 |  -18.37 2771 |  Canisius
3135  Jordan Muller             =  -3.90      209  |   -1.91 3073 |   -2.00 3090 |  -14.66 2613 |  California Baptist
3136  Daniel Dormu              =  -3.96      179  |   -1.77 3049 |   -2.19 3105 |  -34.00 3111 |  Southern U.
3137  Jaden Miller              =  -3.98      141  |   -0.91 2603 |   -3.07 3145 |  -41.51 3138 |  Eastern Ill.
3138  Malek Robinson            =  -4.17      163  |   -1.61 3005 |   -2.56 3137 |  -28.56 3056 |  Chicago St.
3139  Jahseem Felton            =  -4.25      135  |   -2.02 3093 |   -2.23 3112 |  -41.21 3137 |  Alcorn
3140  Kalli Johnson             =  -4.26      147  |   -1.71 3030 |   -2.55 3136 |  -45.34 3141 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 27
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Jesse Mcintosh            =  -4.28      109  |   -0.58 2254 |   -3.71 3147 |  -28.68 3058 |  William & Mary
3142  Markus Blackwell          =  -4.42       72  |   -2.91 3142 |   -1.51 2971 |  -60.40 3147 |  Eastern Ill.
3143  Jaden Kempson             =  -4.42      181  |   -2.46 3127 |   -1.96 3086 |  -32.70 3100 |  Florida A&M
3144  Ma'Kye Taylor             =  -4.64      169  |   -2.97 3143 |   -1.67 3026 |  -38.87 3130 |  Alcorn
3145  MACALEAB.RICH             =  -4.67      139  |   -2.47 3128 |   -2.20 3107 |  -46.87 3144 |  Ark.-Pine Bluff
3146  Daisean Williford         =  -5.25      178  |   -2.53 3132 |   -2.72 3140 |  -34.54 3116 |  Florida A&M
3147  Creed Williamson          =  -6.48      226  |   -3.56 3147 |   -2.92 3144 |  -47.48 3145 |  Ark.-Pine Bluff
```
