# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-11-28. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 November 28 Saturday, 1235 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 60+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +4.6 points
per 40 minutes; pace = 70.3 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Andrej Stojakovic         =  +5.99      246  |   +5.05    1 |   +0.94  522 |  +34.58   16 |  Illinois
   2  Quinn Ellis               =  +5.72      276  |   +2.91   25 |   +2.82   11 |  +25.07  109 |  St. John's (NY)
   3  Sebastian Williams-Adams  =  +5.57      198  |   +3.32   11 |   +2.25   42 |  +38.98    2 |  Vanderbilt
   4  Tyler Tanner              =  +5.55      251  |   +2.36   67 |   +3.19    3 |  +33.89   20 |  Vanderbilt
   5  Thijs De Ridder           =  +5.43      250  |   +3.40   10 |   +2.03   74 |  +28.80   56 |  Virginia
   6  Toni Bryant               =  +5.31      211  |   +2.68   45 |   +2.63   16 |  +38.73    4 |  Missouri
   7  Motiejus Krivas           =  +5.25      241  |   +3.14   19 |   +2.12   60 |  +23.22  150 |  Arizona
   8  Isaac Asuma               =  +5.16      244  |   +3.20   16 |   +1.96   85 |  +25.15  107 |  Minnesota
   9  Asim Djulovic             =  +5.08      217  |   +3.75    3 |   +1.32  274 |  +24.78  117 |  Butler
  10  Pryce Sandfort            =  +4.88      212  |   +3.66    5 |   +1.22  328 |  +29.34   51 |  Nebraska


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Donovan Dent              =  +4.88      293  |   +1.79  196 |   +3.09    6 |  +25.10  108 |  LSU
  12  Brady Koehler             =  +4.84      261  |   +3.57    6 |   +1.27  300 |  +22.57  164 |  Notre Dame
  13  Ace Glass III             =  +4.79      192  |   +2.61   51 |   +2.17   51 |  +37.36    7 |  Vanderbilt
  14  Kael Combs                =  +4.76      124  |   +2.29   78 |   +2.47   25 |  +38.92    3 |  Iowa
  15  Jermaine O'Neal Jr.       =  +4.72      142  |   +2.60   53 |   +2.12   59 |  +36.00    9 |  SMU
  16  Simon Majok               =  +4.71      118  |   +1.54  289 |   +3.17    4 |  +34.15   19 |  Nevada
  17  Tomislav Ivisic           =  +4.67      192  |   +3.72    4 |   +0.95  510 |  +36.26    8 |  Illinois
  18  Amari Allen               =  +4.66      240  |   +2.61   52 |   +2.05   72 |  +19.34  259 |  Alabama
  19  Dedan Thomas Jr.          =  +4.61      209  |   +2.71   41 |   +1.90   99 |  +25.50   99 |  Houston
  20  Zavier Zens               =  +4.58      205  |   +3.19   17 |   +1.39  249 |  +33.72   21 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Urban Klavzar             =  +4.56      183  |   +2.74   38 |   +1.82  117 |  +23.63  140 |  Florida
  22  Sam Lewis                 =  +4.55      262  |   +2.28   80 |   +2.27   40 |  +25.30  101 |  Virginia
  23  Eric Dailey Jr.           =  +4.49      228  |   +2.31   73 |   +2.18   48 |  +28.00   63 |  UCLA
  24  Quentin Coleman           =  +4.48      210  |   +4.05    2 |   +0.43 1028 |  +31.35   29 |  Illinois
  25  Alijah Arenas             =  +4.47      257  |   +2.75   35 |   +1.73  136 |  +23.24  149 |  Southern California
  26  Jaylen Petty              =  +4.44      214  |   +2.15   94 |   +2.29   38 |  +27.83   65 |  UCLA
  27  Austin Goosby             =  +4.31      213  |   +1.20  459 |   +3.10    5 |  +30.61   36 |  Texas
  28  Cayden Boozer             =  +4.30      141  |   +2.18   91 |   +2.12   57 |  +29.98   43 |  Duke
  29  Ethan Brown               =  +4.29      229  |   +3.21   15 |   +1.08  419 |  +32.22   23 |  Illinois
  30  Tounde Yessoufou          =  +4.29      209  |   +2.07  116 |   +2.22   45 |  +26.10   92 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  J.P. Estrella             =  +4.25      223  |   +3.54    7 |   +0.71  732 |  +13.54  526 |  Michigan
  32  Jeremy Dent-Smith         =  +4.24      214  |   +3.09   22 |   +1.15  367 |  +19.57  255 |  Saint Mary's (CA)
  33  Michael Ruzic             =  +4.23      199  |   +2.10  112 |   +2.14   53 |  +30.20   41 |  LSU
  34  Rodney Rice               =  +4.23      268  |   +1.99  138 |   +2.24   43 |  +22.88  156 |  Southern California
  35  Chandler Bing             =  +4.20      203  |   +2.92   24 |   +1.28  295 |  +34.17   17 |  Vanderbilt
  36  Jaeden Mustaf             =  +4.17      210  |   +1.62  256 |   +2.55   20 |  +27.76   68 |  Indiana
  37  Isaiah Johnson            =  +4.16      224  |   +2.38   63 |   +1.78  127 |  +26.75   82 |  Texas
  38  Ivan Kharchenkov          =  +4.12      283  |   +2.83   28 |   +1.29  289 |  +18.00  311 |  Arizona
  39  Thomas Haugh              =  +4.09      252  |   +3.26   13 |   +0.82  621 |  +16.02  390 |  Florida
  40  Dallin Hall               =  +4.04      226  |   +3.46    9 |   +0.58  854 |  +29.92   44 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Tyran Stokes              =  +4.01      185  |   +1.47  331 |   +2.55   19 |  +24.68  120 |  Kansas
  42  Matas Vokietaitis         =  +4.00      205  |   +1.69  230 |   +2.31   36 |  +29.49   50 |  Texas
  43  Shelton Henderson         =  +3.97      267  |   +0.91  670 |   +3.06    7 |  +24.01  129 |  Miami (FL)
  44  Cooper Koch               =  +3.93      166  |   +1.94  154 |   +2.00   77 |  +31.14   31 |  Iowa
  45  Luka Bogavac              =  +3.93      106  |   +2.80   31 |   +1.13  376 |  +33.34   22 |  Oklahoma St.
  46  Abdi Bashir Jr.           =  +3.90      207  |   +2.44   61 |   +1.46  225 |  +28.14   61 |  LSU
  47  Brandon Williams          =  +3.88      150  |   +2.12  102 |   +1.76  131 |  +35.91   10 |  UCLA
  48  Ben Hammond               =  +3.84      218  |   +2.18   90 |   +1.65  162 |  +21.72  186 |  Virginia Tech
  49  Damarion Dennis           =  +3.83      156  |   +1.01  605 |   +2.82   10 |  +29.13   52 |  Texas Tech
  50  Jacob Cofie               =  +3.82      187  |   +1.44  341 |   +2.38   29 |  +26.08   93 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Dra Gibbs-Lawhorn         =  +3.80      216  |   +1.83  178 |   +1.97   83 |  +23.32  147 |  Texas Tech
  52  Jalen Shelley             =  +3.79      207  |   +2.70   42 |   +1.08  416 |  +21.05  207 |  Texas A&M
  53  Peter Bandelj             =  +3.78      179  |   +1.06  550 |   +2.72   12 |  +21.04  208 |  Nevada
  54  Baye Ndongo               =  +3.77      236  |   +2.10  109 |   +1.67  157 |  +20.71  218 |  Pittsburgh
  55  Dovydas Butka             =  +3.77      245  |   +1.91  159 |   +1.86  104 |  +16.57  369 |  Boise St.
  56  Cruz Davis                =  +3.74      275  |   +0.50 1049 |   +3.25    2 |  +20.83  213 |  Texas Tech
  57  Tre Singleton             =  +3.72      211  |   +1.21  456 |   +2.51   23 |  +15.92  392 |  Iowa St.
  58  Caleb Gaskins             =  +3.71      185  |   +1.48  327 |   +2.23   44 |  +31.84   26 |  Miami (FL)
  59  Chase McCarty             =  +3.70      150  |   +1.37  374 |   +2.34   34 |  +26.93   81 |  Houston
  60  Brent Bland               =  +3.69      147  |   +2.01  135 |   +1.68  153 |  +30.09   42 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Joseph Tugler             =  +3.67      164  |   +1.97  145 |   +1.70  147 |  +24.78  118 |  Houston
  62  Ben Henshall              =  +3.67      170  |   +1.77  203 |   +1.90  100 |  +26.11   91 |  Ole Miss
  63  Damon Wilkinson           =  +3.66      136  |   +1.91  160 |   +1.76  130 |  +31.60   27 |  Nebraska
  64  Xavion Staton             =  +3.66      191  |   +2.68   43 |   +0.98  497 |  +26.48   85 |  Oregon St.
  65  Wes Enis                  =  +3.65      256  |   +2.60   54 |   +1.05  450 |  +15.85  396 |  Creighton
  66  Layden Blocker            =  +3.61      181  |   +0.72  854 |   +2.89    8 |  +21.65  191 |  DePaul
  67  Adam Clark                =  +3.61      216  |   +1.53  299 |   +2.08   66 |  +22.62  163 |  Ole Miss
  68  Adonis Ratliff            =  +3.61      166  |   +2.00  136 |   +1.61  172 |  +30.30   39 |  Southern California
  69  Jonathan Powell           =  +3.59      292  |   +1.68  235 |   +1.92   97 |  +17.80  319 |  Pittsburgh
  70  Mercy Miller              =  +3.58      184  |   +2.97   23 |   +0.61  826 |  +24.68  121 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Collin Chandler           =  +3.54      241  |   +3.13   20 |   +0.41 1063 |  +18.20  303 |  BYU
  72  Hampton Sanders           =  +3.53      156  |   +2.64   48 |   +0.90  568 |  +23.94  135 |  Columbia
  73  Kingston Tosi             =  +3.53      184  |   +2.05  122 |   +1.48  218 |  +29.55   49 |  Utah St.
  74  Stefan Vaaks              =  +3.53      203  |   +2.41   62 |   +1.11  394 |  +31.28   30 |  Illinois
  75  Darren Harris             =  +3.52      216  |   +3.30   12 |   +0.23 1288 |  +24.86  114 |  Indiana
  76  Juke Harris               =  +3.51      202  |   +1.14  494 |   +2.37   31 |  +19.38  258 |  Tennessee
  77  Robert Wright III         =  +3.50      123  |   +3.17   18 |   +0.34 1153 |  +29.65   48 |  BYU
  78  Chance Mallory            =  +3.50      259  |   +2.83   29 |   +0.67  768 |  +22.52  165 |  Virginia
  79  Evan Ipsaro               =  +3.50      145  |   +1.81  188 |   +1.69  151 |  +21.76  185 |  Miami (OH)
  80  Ryder Frost               =  +3.50      111  |   +1.19  468 |   +2.31   37 |  +34.63   15 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Jake Hall                 =  +3.48      183  |   +2.14   97 |   +1.34  267 |  +20.53  223 |  New Mexico
  82  Mason Falslev             =  +3.47      226  |   +2.88   27 |   +0.59  848 |  +28.17   60 |  Utah St.
  83  Alvaro Folgueiras         =  +3.46      187  |   +2.35   68 |   +1.11  398 |  +17.33  332 |  Louisville
  84  Keanu Dawes               =  +3.46      163  |   +1.78  199 |   +1.68  155 |  +23.49  144 |  Kansas
  85  Dylan Mingo               =  +3.46      193  |   +1.91  158 |   +1.55  192 |  +20.65  219 |  Baylor
  86  Trevin Jirak              =  +3.46      117  |   +2.81   30 |   +0.64  788 |  +34.92   13 |  Iowa
  87  Preston Edmead            =  +3.46      242  |   +3.22   14 |   +0.24 1277 |  +22.20  175 |  NC State
  88  DJ Hall                   =  +3.45      205  |   +2.77   33 |   +0.68  763 |  +23.87  136 |  Texas St.
  89  Joe Philon III            =  +3.45      167  |   +1.90  161 |   +1.55  194 |  +29.85   45 |  UCLA
  90  David Iweze               =  +3.45       78  |   +1.39  364 |   +2.06   71 |  +38.53    5 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Braylon Mullins           =  +3.44      158  |   +2.33   71 |   +1.11  404 |  +18.86  276 |  UConn
  92  Michael Gray Jr.          =  +3.41      139  |   +1.20  462 |   +2.21   46 |  +19.67  247 |  Wichita St.
  93  Kimani Hamilton           =  +3.40      208  |   +1.61  263 |   +1.79  123 |  +15.26  427 |  Mississippi St.
  94  Caleb Holt                =  +3.38      255  |   +2.37   66 |   +1.01  477 |  +17.58  324 |  Arizona
  95  Coen Carr                 =  +3.38      141  |   +1.80  190 |   +1.57  185 |  +23.10  153 |  Michigan St.
  96  Trey Kaufman-Renn         =  +3.37      210  |   +0.87  708 |   +2.50   24 |  +20.21  233 |  Kansas
  97  Brayden Shorter           =  +3.37      179  |   +1.30  408 |   +2.06   70 |  +27.04   79 |  Murray St.
  98  Antwone Woolfolk          =  +3.36      138  |   +1.29  415 |   +2.07   67 |  +21.41  197 |  Miami (OH)
  99  Warren Keel               =  +3.33      167  |   +1.48  324 |   +1.85  107 |   +9.07  823 |  Radford
 100  Cale Jacobsen             =  +3.33      181  |   +0.89  696 |   +2.44   26 |  +24.95  111 |  Nebraska


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Vincent Iwuchukwu         =  +3.33      195  |   +3.13   21 |   +0.20 1322 |  +18.32  297 |  Georgetown
 102  John Mobley Jr.           =  +3.31      218  |   +1.88  168 |   +1.43  234 |  +14.43  474 |  Ohio St.
 103  BJ Davis                  =  +3.29      240  |   +0.94  649 |   +2.35   32 |  +15.40  419 |  Creighton
 104  Jalil Bethea              =  +3.28      161  |   +1.59  266 |   +1.69  149 |  +22.66  161 |  Pittsburgh
 105  Alex Condon               =  +3.25      225  |   +1.87  170 |   +1.38  252 |  +15.35  422 |  Florida
 106  Anthony Robinson II       =  +3.24      160  |   +1.25  434 |   +1.99   79 |  +27.35   74 |  Florida St.
 107  Taylen Kinney             =  +3.22      214  |   +1.56  275 |   +1.66  161 |  +20.64  220 |  Kansas
 108  Dante Allen               =  +3.22      243  |   +1.70  227 |   +1.52  203 |  +22.26  172 |  Miami (FL)
 109  Tae Simmons               =  +3.22      183  |   +2.34   70 |   +0.88  578 |  +18.07  310 |  San Diego St.
 110  David Punch               =  +3.17      220  |   +2.22   88 |   +0.96  508 |  +25.26  104 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Elijah Perryman           =  +3.16      121  |   +1.91  157 |   +1.25  315 |  +25.00  110 |  Cincinnati
 112  Jason Crowe Jr            =  +3.15      251  |   +2.04  126 |   +1.11  402 |  +28.79   57 |  Missouri
 113  Patrick Ngongba           =  +3.14      189  |   +1.43  343 |   +1.71  142 |  +19.61  251 |  Duke
 114  Benjamin Bill             =  +3.13      217  |   +1.99  140 |   +1.14  372 |  +18.45  290 |  St. Bonaventure
 115  Mo Dioubate               =  +3.13      200  |   +1.04  572 |   +2.09   65 |  +24.39  125 |  LSU
 116  Braden Huff               =  +3.12      220  |   +2.27   81 |   +0.85  600 |  +14.21  486 |  Gonzaga
 117  Nojus Indrusaitis         =  +3.12      207  |   +1.94  153 |   +1.18  353 |  +15.82  399 |  California
 118  RJ Smith                  =  +3.11      113  |   +0.68  880 |   +2.43   27 |  +27.61   71 |  UC Santa Barbara
 119  Johann Grünloh            =  +3.09      267  |   +1.15  489 |   +1.94   94 |  +21.37  199 |  Virginia
 120  Davi Remagen              =  +3.09      177  |   +1.90  165 |   +1.19  347 |  +11.93  626 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Jamichael Stillwell       =  +3.08      150  |   +1.30  409 |   +1.78  125 |  +23.07  154 |  Texas Tech
 122  Jeremiah Wilkinson        =  +3.08      156  |   +0.95  646 |   +2.13   55 |  +23.84  137 |  Arkansas
 123  Jamichael Davis           =  +3.07      140  |   +2.57   57 |   +0.50  951 |  +22.67  160 |  Rutgers
 124  Jeremy Fears Jr.          =  +3.06      206  |   +1.64  245 |   +1.42  239 |  +18.14  305 |  Michigan St.
 125  Somto Cyril               =  +3.04      186  |   +0.42 1135 |   +2.62   17 |  +26.42   86 |  Miami (FL)
 126  Rylan Griffen             =  +3.04      192  |   +0.86  721 |   +2.18   49 |  +17.31  333 |  Texas A&M
 127  Jacob Walker              =  +3.03      174  |   +2.74   39 |   +0.30 1200 |  +20.12  235 |  Oklahoma St.
 128  Samet Yigitoglu           =  +3.03      158  |   +2.13  100 |   +0.90  563 |  +27.30   75 |  Indiana
 129  Brandon Bass Jr.          =  +3.03      101  |   +2.15   95 |   +0.88  579 |  +34.84   14 |  Florida St.
 130  Jesse McCulloch           =  +3.02       88  |   +1.73  218 |   +1.28  294 |  +28.33   58 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Ethan Roberts             =  +3.00      229  |   +1.36  381 |   +1.65  163 |  +19.84  242 |  Notre Dame
 132  Paul Djobet               =  +3.00      211  |   +2.14   98 |   +0.86  593 |  +22.64  162 |  Texas St.
 133  Taj DeGourville           =  +3.00      118  |   +0.82  756 |   +2.18   50 |  +30.76   34 |  Nebraska
 134  Aidan Mahaney             =  +2.98      124  |   +2.31   76 |   +0.68  764 |  +25.29  103 |  UC Santa Barbara
 135  Jakai Newton              =  +2.98      211  |   +1.16  485 |   +1.81  118 |  +12.34  599 |  UMass Lowell
 136  Kellen Pickett            =  +2.97      220  |   +2.12  103 |   +0.85  598 |  +14.90  448 |  Wright St.
 137  Mantas Juzenas            =  +2.97      280  |   +2.55   58 |   +0.42 1053 |  +15.35  423 |  Saint Mary's (CA)
 138  Gavin Hightower           =  +2.97      177  |   -0.58 2239 |   +3.54    1 |  +16.50  371 |  Providence
 139  Berke Buyuktuncel         =  +2.97      194  |   +1.66  242 |   +1.31  280 |  +29.80   47 |  Vanderbilt
 140  Lucas Morillo             =  +2.96       80  |   +1.74  210 |   +1.22  329 |  +43.82    1 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Robert Fields             =  +2.96      178  |   +1.92  155 |   +1.04  453 |  +24.48  122 |  Texas St.
 142  Josh Hubbard              =  +2.96      265  |   +1.49  322 |   +1.47  223 |  +11.45  661 |  Mississippi St.
 143  Quentin Jones             =  +2.96      223  |   +1.66  241 |   +1.30  286 |  +10.97  688 |  Saint Louis
 144  Isaia Howard              =  +2.95      130  |   +1.67  239 |   +1.29  293 |  +28.90   54 |  Iowa
 145  Josh Clark                =  +2.94      103  |   +1.57  273 |   +1.37  258 |  +27.09   78 |  Marquette
 146  Elijah Williams           =  +2.94      163  |   +1.84  176 |   +1.10  405 |  +21.68  189 |  Baylor
 147  Will Hornseth             =  +2.94      184  |   +2.78   32 |   +0.16 1390 |  +29.82   46 |  Utah St.
 148  Kevair Kennedy            =  +2.94      253  |   +2.10  107 |   +0.83  610 |  +15.16  431 |  Wake Forest
 149  Karson Templin            =  +2.94      158  |   +1.73  219 |   +1.21  337 |  +29.01   53 |  Utah St.
 150  Blake Barkley             =  +2.93      129  |   +1.90  164 |   +1.03  456 |  +25.23  106 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Trent Pierce              =  +2.91      207  |   +1.79  198 |   +1.12  389 |  +28.80   55 |  Missouri
 152  Koree Cotton              =  +2.91      169  |   +1.11  518 |   +1.79  121 |  +21.10  203 |  DePaul
 153  Jackson Fields            =  +2.90      206  |   +1.95  151 |   +0.95  509 |  +17.86  316 |  Georgia Tech
 154  Chase Foster              =  +2.88      219  |   +2.10  111 |   +0.78  665 |  +18.57  284 |  Pittsburgh
 155  Austin Rapp               =  +2.88      145  |   +1.51  314 |   +1.37  256 |  +21.65  190 |  Wisconsin
 156  Daniel Freitag            =  +2.88      212  |   +2.29   79 |   +0.60  843 |  +22.24  174 |  Oregon St.
 157  Nikola Kusturica          =  +2.88      230  |   +1.32  397 |   +1.56  189 |  +22.70  159 |  UCLA
 158  Brian Carter Jr.          =  +2.87      168  |   +1.12  515 |   +1.76  129 |  +13.38  539 |  William & Mary
 159  Tre White                 =  +2.87      229  |   +1.41  352 |   +1.46  228 |  +17.91  315 |  Kansas
 160  Jordan Scott              =  +2.87      155  |   +1.37  372 |   +1.50  211 |  +17.95  313 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Solomon Callaghan         =  +2.87      211  |   +2.68   44 |   +0.19 1347 |  +27.78   67 |  Utah St.
 162  Markus Burton             =  +2.86      204  |   +2.23   84 |   +0.64  799 |  +23.37  146 |  Indiana
 163  Vangelis Zougris          =  +2.86      221  |   +2.89   26 |   -0.03 1606 |  +16.94  351 |  Saint Mary's (CA)
 164  Bryce Lindsay             =  +2.86      193  |   +1.31  401 |   +1.55  195 |  +22.17  176 |  Indiana
 165  Gavin Walsh               =  +2.86      219  |   +2.64   49 |   +0.22 1299 |  +13.01  559 |  UNCW
 166  Adrien Stevens            =  +2.85      222  |   +1.52  306 |   +1.32  276 |  +13.25  551 |  Marquette
 167  Miles Sadler              =  +2.84      197  |   +1.85  172 |   +0.99  490 |  +15.27  426 |  West Virginia
 168  Chauncey Wiggins          =  +2.84      104  |   +2.06  121 |   +0.78  668 |  +19.59  253 |  Gonzaga
 169  Dior Johnson              =  +2.84      279  |   +1.82  181 |   +1.01  472 |   +7.70  919 |  UCF
 170  Martin Somerville         =  +2.83      139  |   +1.80  189 |   +1.03  464 |  +19.93  240 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Christian Bliss           =  +2.83      156  |   +1.22  450 |   +1.61  173 |  +18.24  301 |  Stanford
 172  Santiago Trouet           =  +2.83      148  |   +1.13  505 |   +1.70  146 |  +25.37  100 |  Ole Miss
 173  Jacobe Coleman            =  +2.83      187  |   +0.84  743 |   +1.99   80 |   +2.68 1298 |  Sam Houston
 174  MJ Collins                =  +2.82      211  |   +1.54  286 |   +1.28  296 |  +16.87  355 |  Cincinnati
 175  Andrija Grbovic           =  +2.81      105  |   +1.53  302 |   +1.29  292 |  +26.15   90 |  Oklahoma St.
 176  Na'jai Hines              =  +2.81      128  |   +2.04  125 |   +0.77  679 |  +20.25  231 |  UConn
 177  Jasper Johnson            =  +2.80      158  |   +0.97  633 |   +1.84  110 |  +15.81  400 |  Oregon
 178  Sonny Wilson              =  +2.80      251  |   +1.99  139 |   +0.81  639 |  +13.34  544 |  South Fla.
 179  Royce Parham              =  +2.80      226  |   +0.79  792 |   +2.01   75 |  +13.27  550 |  Marquette
 180  Armelo Boone              =  +2.79      180  |   +0.97  632 |   +1.83  115 |   +6.92  967 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Ade Popoola               =  +2.79      187  |   +1.70  226 |   +1.08  415 |  +18.18  304 |  DePaul
 182  Zymicah Wilkins           =  +2.79      110  |   +2.58   56 |   +0.20 1320 |  +30.32   38 |  NC State
 183  Mihailo Petrovic          =  +2.78      148  |   +1.07  545 |   +1.71  141 |  +14.34  479 |  Seton Hall
 184  Sadiq White Jr.           =  +2.78      179  |   +1.23  446 |   +1.55  193 |  +15.47  416 |  Syracuse
 185  Isaiah Denis              =  +2.77      106  |   +1.27  426 |   +1.50  212 |  +23.56  143 |  North Carolina
 186  Lachlan Crate             =  +2.77      137  |   +1.21  455 |   +1.56  190 |  +26.54   84 |  Murray St.
 187  Delrecco Gillespie        =  +2.77      171  |   +1.68  232 |   +1.08  417 |  +20.16  234 |  Houston
 188  Jayden Ross               =  +2.73      180  |   +1.36  377 |   +1.37  257 |  +15.05  439 |  UConn
 189  François Wibaut           =  +2.72      147  |   +1.13  499 |   +1.59  178 |  +18.59  282 |  Penn St.
 190  Anthony Felesi            =  +2.72      185  |   +0.77  808 |   +1.95   88 |  +18.36  295 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Jayden Reid               =  +2.71      239  |   +2.01  133 |   +0.71  731 |   +9.03  828 |  Memphis
 192  Churchill Abass           =  +2.71      106  |   +2.02  128 |   +0.69  750 |  +16.17  383 |  UCF
 193  Malik Presley             =  +2.71       93  |   +1.25  438 |   +1.46  227 |  +31.05   33 |  George Mason
 194  JJ Mandaquit              =  +2.70      251  |   +1.41  360 |   +1.30  288 |  +15.02  442 |  Arizona
 195  Trey Parker               =  +2.70      166  |   +0.85  738 |   +1.85  106 |  +14.93  445 |  Seton Hall
 196  Ryan Prather Jr.          =  +2.70      216  |   +0.86  718 |   +1.83  111 |  +13.68  519 |  Iowa St.
 197  Seth Trimble              =  +2.70      169  |   +2.24   83 |   +0.46 1003 |  +13.42  536 |  Louisville
 198  Moustapha Thiam           =  +2.69      168  |   +1.68  231 |   +1.01  476 |  +10.53  727 |  Michigan
 199  Caden Hinker              =  +2.69      105  |   +2.23   86 |   +0.46  998 |  +23.60  141 |  Lamar University
 200  Javan Buchanan            =  +2.69      133  |   +1.11  525 |   +1.58  182 |  +19.65  249 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Armoni Zeigler            =  +2.68      246  |   +1.12  510 |   +1.56  191 |  +16.44  373 |  Boston College
 202  DJ Thomas                 =  +2.67      202  |   +0.73  847 |   +1.94   90 |  +18.45  289 |  TCU
 203  Dorian Finister           =  +2.66      162  |   +0.83  752 |   +1.83  114 |  +14.07  494 |  Charlotte
 204  ZZ Clark                  =  +2.66      133  |   +1.61  264 |   +1.05  448 |  +14.96  444 |  William & Mary
 205  Luke Almodovar            =  +2.65      182  |   +2.10  110 |   +0.54  902 |  +11.44  662 |  Memphis
 206  Kenny Noland              =  +2.64       88  |   +1.15  492 |   +1.50  215 |  +22.05  178 |  Michigan
 207  Adrian Myers              =  +2.64      155  |   +0.79  791 |   +1.85  108 |  +14.75  458 |  James Madison
 208  Rowan Brumbaugh           =  +2.63      144  |   +1.04  569 |   +1.59  179 |  +19.51  256 |  SMU
 209  Jackson McAndrew          =  +2.63      140  |   +2.34   69 |   +0.29 1209 |  +20.94  211 |  Creighton
 210  Rubén Prey                =  +2.63      210  |   +1.63  252 |   +1.00  480 |  +20.27  228 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Eric Dibami               =  +2.63       93  |   +1.46  335 |   +1.17  354 |  +27.81   66 |  UC Santa Barbara
 212  Paul McNeil, Jr.          =  +2.63      250  |   +1.86  171 |   +0.77  684 |  +19.28  264 |  NC State
 213  Garrett Sundra            =  +2.63      157  |   +1.43  344 |   +1.20  343 |  +15.14  435 |  James Madison
 214  Mark Mitchell             =  +2.62      168  |   +2.08  115 |   +0.55  897 |  +31.91   25 |  Missouri
 215  John Blackwell            =  +2.62      202  |   +0.90  689 |   +1.72  137 |  +16.61  365 |  Duke
 216  Kyan Evans                =  +2.62      237  |   +1.12  511 |   +1.50  214 |  +18.23  302 |  Minnesota
 217  Fredrick King             =  +2.62       94  |   +2.31   74 |   +0.31 1179 |  +22.27  171 |  Creighton
 218  Isiah Harwell             =  +2.60      194  |   +1.83  180 |   +0.77  673 |  +14.31  481 |  Gonzaga
 219  Ty Owens                  =  +2.59      183  |   +1.94  152 |   +0.65  780 |  +13.69  517 |  Tennessee Tech
 220  Tyler Tejada              =  +2.59      187  |   +1.34  384 |   +1.25  314 |  +17.24  337 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Ian Platteeuw             =  +2.59      167  |   +0.56  987 |   +2.03   73 |  +20.39  225 |  Davidson
 222  Braeden Smith             =  +2.59      263  |   +2.38   65 |   +0.21 1314 |  +17.46  328 |  Notre Dame
 223  Zak Smrekar               =  +2.58      237  |   +1.46  334 |   +1.12  390 |  +16.90  352 |  Boston College
 224  Jackson Shelstad          =  +2.58      224  |   +1.17  481 |   +1.41  240 |  +13.06  556 |  Louisville
 225  Tate Sage                 =  +2.57      115  |   +1.22  449 |   +1.35  263 |  +31.42   28 |  Iowa
 226  Jason Rivera-Torres       =  +2.57      167  |   +1.31  406 |   +1.26  304 |  +16.81  359 |  High Point
 227  Jaylen Crocker-Johnson    =  +2.57      205  |   +2.74   37 |   -0.17 1804 |  +20.06  238 |  Minnesota
 228  Mason Bendinger           =  +2.57      104  |   +2.01  134 |   +0.56  879 |  +19.89  241 |  Western Mich.
 229  Kashie Natt               =  +2.56      176  |   +1.80  193 |   +0.76  689 |  +17.75  320 |  Oklahoma St.
 230  Jackson Keith             =  +2.55      149  |   +1.31  402 |   +1.23  323 |  +21.52  194 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Amari Evans               =  +2.53      163  |   +1.89  167 |   +0.64  798 |  +27.38   73 |  Texas
 232  Chance Gladden            =  +2.52      218  |   +3.46    8 |   -0.94 2645 |  +13.32  545 |  San Diego St.
 233  Josiah Lake II            =  +2.52      236  |   +1.47  330 |   +1.05  444 |  +20.22  232 |  Oregon St.
 234  Trent Perry               =  +2.52      204  |   -0.03 1640 |   +2.54   21 |  +24.69  119 |  UCLA
 235  Styles Phipps             =  +2.51      199  |   +1.04  570 |   +1.47  222 |  +14.87  452 |  Nevada
 236  Braedan Lue               =  +2.51      137  |   +0.75  822 |   +1.75  132 |  +19.93  239 |  Tennessee
 237  Marcus Millender          =  +2.50      211  |   +2.38   64 |   +0.12 1429 |  +13.98  501 |  Georgia
 238  Dimp Pernell              =  +2.50      184  |   +1.28  423 |   +1.22  327 |  +23.25  148 |  Texas St.
 239  Baraka Okojie             =  +2.49      223  |   +0.40 1148 |   +2.09   64 |  +19.73  246 |  George Mason
 240  Latrell Allmond           =  +2.49      101  |   +1.28  420 |   +1.21  334 |  +27.63   69 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Roman Siulepa             =  +2.49      128  |   +0.55  998 |   +1.94   93 |  +25.25  105 |  Ole Miss
 242  Arness Lawson             =  +2.48      148  |   +1.85  173 |   +0.63  803 |  +13.43  534 |  Duquesne
 243  Kalek House               =  +2.46      171  |   +0.52 1029 |   +1.94   91 |  +13.82  509 |  Xavier
 244  Jared Turner              =  +2.46      170  |   +2.00  137 |   +0.47  993 |  +11.93  628 |  Old Dominion
 245  Elias Rapieque            =  +2.46      114  |   -0.13 1752 |   +2.59   18 |  +13.89  507 |  Loyola Chicago
 246  Bobby Durkin              =  +2.46      207  |   +1.39  366 |   +1.07  431 |  +19.05  271 |  Minnesota
 247  Derek Dixon               =  +2.45      275  |   +1.69  229 |   +0.76  690 |  +13.97  502 |  Arizona
 248  Bryson Tiller             =  +2.45      219  |   +1.22  452 |   +1.23  326 |  +27.16   76 |  Missouri
 249  Jordan Pope               =  +2.44      220  |   +1.91  156 |   +0.53  920 |  +16.67  363 |  Texas A&M
 250  Dez White                 =  +2.44      115  |   +1.52  308 |   +0.92  544 |  +13.30  547 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Jordan Frison             =  +2.44      180  |   +1.80  191 |   +0.63  801 |  +13.94  504 |  Wichita St.
 252  Ben Roseborough           =  +2.43      242  |   +2.07  118 |   +0.36 1121 |  +10.57  724 |  Towson
 253  Thierry Darlan            =  +2.43      177  |   +2.31   75 |   +0.12 1434 |  +12.32  601 |  Santa Clara
 254  Rihards Vavers            =  +2.42      211  |   +2.77   34 |   -0.35 2041 |   +9.24  805 |  Memphis
 255  Garwey Dual               =  +2.42      137  |   +1.84  177 |   +0.58  853 |  +13.82  508 |  Syracuse
 256  Owen Foxwell              =  +2.41      204  |   +1.18  477 |   +1.24  321 |  +15.67  409 |  Wisconsin
 257  Emmanuel Manyuon          =  +2.41      225  |   +0.13 1462 |   +2.28   39 |  +11.91  629 |  Marshall
 258  Lincoln Williams          =  +2.41      116  |   +2.09  113 |   +0.32 1164 |  +30.67   35 |  Illinois
 259  Isaac Williams            =  +2.41      196  |   +1.11  521 |   +1.30  284 |  +16.98  347 |  Baylor
 260  Daniel Culberson          =  +2.41       61  |   +1.27  428 |   +1.14  373 |  +23.66  139 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Joey Chammaa              =  +2.41      271  |   +1.35  383 |   +1.06  438 |   +9.67  781 |  San Jose St.
 262  Mason Williams            =  +2.40      189  |   +1.33  388 |   +1.06  434 |  +13.98  500 |  Seattle U
 263  Damarius Owens            =  +2.40      117  |   +1.14  496 |   +1.26  307 |  +20.52  224 |  Marquette
 264  Brogan Madson             =  +2.39      153  |   +1.98  142 |   +0.41 1066 |  +11.47  657 |  St. Thomas (MN)
 265  Christian Collins         =  +2.39       65  |   +1.56  276 |   +0.83  611 |  +37.70    6 |  Southern California
 266  Amadou Seini              =  +2.39      105  |   +0.65  907 |   +1.74  134 |  +22.02  179 |  West Virginia
 267  Eemeli Yalaho             =  +2.39      128  |   +2.14   96 |   +0.24 1270 |  +23.96  132 |  NC State
 268  Benjamin Ahmed            =  +2.38       82  |   +1.64  250 |   +0.74  699 |  +31.07   32 |  Oklahoma St.
 269  Keyshawn Hall             =  +2.38      251  |   +1.74  216 |   +0.65  782 |  +18.64  281 |  St. John's (NY)
 270  Jordan Ross               =  +2.38      172  |   +1.50  319 |   +0.88  580 |  +14.27  483 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Silas Demary Jr.          =  +2.38      183  |   +1.29  417 |   +1.09  410 |  +12.67  575 |  UConn
 272  Michael Cooper            =  +2.38      183  |   +0.81  771 |   +1.57  187 |  +13.12  555 |  California
 273  Eduardo Klafke            =  +2.38      237  |   +2.72   40 |   -0.35 2042 |  +16.39  374 |  Butler
 274  Kaden Gumbs               =  +2.37      174  |   +1.58  271 |   +0.80  652 |  +22.85  157 |  Texas St.
 275  Kory Mincy                =  +2.36      200  |   +1.06  556 |   +1.30  281 |  +17.21  338 |  South Carolina
 276  Tamin Lipsey              =  +2.36      214  |   -0.52 2184 |   +2.88    9 |  +12.95  561 |  Iowa St.
 277  Kennard Davis Jr.         =  +2.35      212  |   +1.29  416 |   +1.07  433 |  +26.22   89 |  Missouri
 278  Jordan Butler             =  +2.34      110  |   +0.82  760 |   +1.51  205 |  +18.58  283 |  Furman
 279  Uzziah Buntyn             =  +2.34      119  |   +1.75  206 |   +0.58  852 |  +12.26  606 |  NIU
 280  Mike Nwoko                =  +2.33      189  |   +0.94  651 |   +1.40  244 |  +14.79  455 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Jacolb Fredson-Cole       =  +2.33      203  |   +1.52  307 |   +0.81  638 |   +9.15  816 |  Georgia St.
 282  Marcus Scurry             =  +2.33      114  |   +1.33  390 |   +1.01  478 |  +16.07  386 |  SFA
 283  Omari Witherspoon         =  +2.33      171  |   +0.19 1401 |   +2.14   54 |  +20.80  216 |  George Washington
 284  Jack Stanton              =  +2.33      178  |   +1.07  541 |   +1.26  311 |   +8.51  866 |  Princeton
 285  Juan Fernández            =  +2.32      167  |   +1.37  371 |   +0.95  511 |  +18.41  293 |  South Carolina
 286  Trent Lincoln             =  +2.31      114  |   +1.04  581 |   +1.28  297 |  +24.83  116 |  TCU
 287  JJ Andrews                =  +2.31      141  |   +1.46  336 |   +0.86  596 |  +18.50  287 |  Arkansas
 288  Kur Teng                  =  +2.31      105  |   +1.70  228 |   +0.61  823 |  +24.89  113 |  Michigan St.
 289  Juslin Bodo Bodo          =  +2.31      122  |   +1.74  213 |   +0.57  867 |  +22.93  155 |  Baylor
 290  Maxim Klitschko           =  +2.30       99  |   +0.77  812 |   +1.53  198 |  +18.51  286 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Arafan Diane              =  +2.30       97  |   +1.02  598 |   +1.28  299 |  +30.27   40 |  Houston
 292  Keitenn Bristow           =  +2.29      146  |   +1.04  568 |   +1.25  316 |  +17.01  346 |  Alabama
 293  Kobe McDowell-White       =  +2.29      228  |   +1.77  201 |   +0.51  939 |   +8.34  872 |  Chattanooga
 294  Isaac Carr                =  +2.29      207  |   +0.98  616 |   +1.30  282 |  +14.21  487 |  Wake Forest
 295  Kash Polk                 =  +2.27      131  |   +1.51  318 |   +0.77  680 |   +8.15  889 |  Jacksonville St.
 296  Reed Bailey               =  +2.27      100  |   +0.65  913 |   +1.62  170 |  +25.98   95 |  St. John's (NY)
 297  Austin Herro              =  +2.27      154  |   +1.62  259 |   +0.65  781 |   +8.93  837 |  St. Thomas (MN)
 298  Darin Smith, Jr.          =  +2.27      134  |   +2.47   60 |   -0.21 1854 |  +19.67  248 |  Rutgers
 299  Acaden Lewis              =  +2.26      299  |   +0.65  902 |   +1.61  175 |  +20.06  237 |  Miami (FL)
 300  Josiah Moseley            =  +2.26      130  |   -0.45 2106 |   +2.71   13 |  +24.86  115 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Oziyah Sellers            =  +2.26      236  |   +0.85  736 |   +1.41  241 |  +14.51  469 |  SMU
 302  Seydou Traore             =  +2.26      129  |   +1.11  523 |   +1.15  365 |  +16.96  350 |  West Virginia
 303  Narcisse Ngoy             =  +2.25      105  |   +0.19 1403 |   +2.07   69 |  +19.80  244 |  Auburn
 304  Hudson Greer              =  +2.25      157  |   +0.61  935 |   +1.64  165 |  +15.68  408 |  Creighton
 305  Peyton Law                =  +2.25      218  |   +1.14  493 |   +1.11  400 |   +6.96  962 |  South Alabama
 306  Roko Prkačin              =  +2.25      207  |   +1.54  293 |   +0.71  728 |  +13.68  518 |  Penn St.
 307  Azavier Robinson          =  +2.25      154  |   +2.61   50 |   -0.37 2067 |  +24.48  123 |  UCLA
 308  Joshua Dent               =  +2.24      278  |   +2.27   82 |   -0.02 1599 |  +13.37  541 |  Saint Mary's (CA)
 309  Brock Harding             =  +2.24      281  |   +1.64  249 |   +0.60  837 |  +12.81  568 |  TCU
 310  Sananda Fru               =  +2.24      191  |   -0.44 2096 |   +2.67   14 |  +14.46  473 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Jace Whiting              =  +2.24      156  |   +1.46  333 |   +0.78  671 |  +18.10  308 |  UTEP
 312  Leroy Blyden Jr.          =  +2.24      230  |   +0.92  668 |   +1.32  278 |  +15.77  403 |  Kansas
 313  Ilias Kamardine           =  +2.23      200  |   -0.43 2090 |   +2.66   15 |  +19.43  257 |  Ole Miss
 314  Nikos Chitikoudis         =  +2.23      131  |   -0.03 1638 |   +2.26   41 |  +17.48  326 |  Xavier
 315  Dame Sarr                 =  +2.23      180  |   +0.88  701 |   +1.35  264 |  +17.30  334 |  Duke
 316  Thomas Dowd               =  +2.22      180  |   +0.58  970 |   +1.65  164 |  +13.31  546 |  Auburn
 317  Jerrin Samuel             =  +2.22       77  |   +0.90  684 |   +1.32  277 |  +23.42  145 |  Furman
 318  Nathan De Sousa           =  +2.22      108  |   +2.30   77 |   -0.09 1691 |  +18.25  300 |  Gonzaga
 319  Myles Colvin              =  +2.21      157  |   +1.32  394 |   +0.89  573 |  +17.45  329 |  Cincinnati
 320  Tru Washington            =  +2.21      239  |   +0.25 1326 |   +1.96   87 |  +11.69  642 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Obinna Ekezie Jr.         =  +2.21       99  |   +1.55  285 |   +0.66  773 |  +21.01  209 |  Louisville
 322  Nordin Kapic              =  +2.21      197  |   +1.06  553 |   +1.15  366 |   +3.73 1221 |  Campbell
 323  Lateef Patrick Jr         =  +2.20      195  |   +2.02  130 |   +0.19 1349 |  +12.13  615 |  Fordham
 324  Tyler Betsey              =  +2.20      226  |   +2.06  119 |   +0.14 1413 |  +14.63  463 |  BYU
 325  Jason Schofield           =  +2.20      157  |   +1.72  220 |   +0.48  969 |  +12.23  608 |  Loyola Chicago
 326  Domen Petrovic            =  +2.20       73  |   +0.34 1230 |   +1.86  103 |  +25.60   97 |  Florida
 327  Nolan Adekunle            =  +2.19      200  |   +1.47  329 |   +0.71  723 |  +22.36  169 |  Virginia
 328  Qayden Samuels            =  +2.19      157  |   +2.08  114 |   +0.10 1452 |  +16.23  381 |  Alabama
 329  Baba Oladotun             =  +2.19      127  |   +0.80  785 |   +1.39  248 |  +15.03  440 |  Maryland
 330  K.J. Windham              =  +2.18      169  |   +1.97  144 |   +0.21 1315 |  +12.82  567 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  George Kimble III         =  +2.17      127  |   +1.06  549 |   +1.11  396 |  +16.49  372 |  Auburn
 332  Flory Bidunga             =  +2.17      192  |   +1.98  143 |   +0.19 1343 |  +12.14  614 |  Louisville
 333  Jarin Stevenson           =  +2.16      168  |   +0.48 1064 |   +1.68  154 |  +14.06  496 |  North Carolina
 334  Isaiah West               =  +2.16      129  |   +0.45 1099 |   +1.71  143 |  +12.05  619 |  Belmont
 335  Connor May                =  +2.15       96  |   +0.82  757 |   +1.33  271 |  +11.63  643 |  Yale
 336  Maper Maker               =  +2.15       69  |   +2.19   89 |   -0.03 1616 |  +30.55   37 |  Arkansas
 337  Colin Porter              =  +2.15       97  |   +1.53  304 |   +0.62  812 |  +18.85  278 |  Marquette
 338  Davante Hackett           =  +2.15      129  |   +1.02  595 |   +1.13  385 |  +17.82  318 |  Tennessee Tech
 339  William Berg              =  +2.14      203  |   +1.24  443 |   +0.91  550 |  +12.22  609 |  Wichita St.
 340  Marcus Spears Jr.         =  +2.14      174  |   +0.84  741 |   +1.30  285 |  +23.96  131 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Shon Abaev                =  +2.14      190  |   +1.29  412 |   +0.84  601 |  +21.98  180 |  Florida St.
 342  Mark Morano               =  +2.13      121  |   +0.45 1107 |   +1.69  152 |  +22.83  158 |  Syracuse
 343  Robert Miller III         =  +2.13      144  |   +1.30  411 |   +0.83  614 |  +23.14  152 |  Miami (FL)
 344  Mike McNair, Jr.          =  +2.13      184  |   +1.88  169 |   +0.24 1271 |  +10.53  728 |  Maryland
 345  Jordan Burks              =  +2.13      159  |   +1.71  222 |   +0.41 1055 |  +17.19  339 |  Oklahoma St.
 346  Jaxon Prunty              =  +2.12      108  |   +1.41  354 |   +0.71  729 |   +8.65  858 |  Western Caro.
 347  Christian Gurdak          =  +2.12      172  |   +1.96  148 |   +0.16 1385 |  +15.91  393 |  Rutgers
 348  Austin Swartz             =  +2.12      237  |   +0.94  650 |   +1.18  350 |  +11.47  660 |  Creighton
 349  Chase Thompson            =  +2.12      212  |   +1.37  370 |   +0.74  700 |  +10.25  745 |  Clemson
 350  Dillan Shaw               =  +2.11      240  |   +1.62  254 |   +0.49  963 |  +14.09  493 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Ben Kopetzki              =  +2.10      211  |   +0.75  825 |   +1.35  265 |   +6.01 1045 |  App State
 352  Jahmere Tripp             =  +2.10      181  |   +1.85  174 |   +0.25 1262 |  +19.28  265 |  Rhode Island
 353  Jonah Hinton              =  +2.09      201  |   +1.36  376 |   +0.73  709 |  +18.91  274 |  Rhode Island
 354  Nasir Meyer               =  +2.09      173  |   +1.06  558 |   +1.03  460 |  +13.64  521 |  Wyoming
 355  Drew Fielder              =  +2.08      164  |   +2.13   99 |   -0.05 1642 |  +15.45  417 |  Alabama
 356  Jayden Leverett           =  +2.08       69  |   +1.03  583 |   +1.05  449 |  +35.19   12 |  Vanderbilt
 357  Andrew Phillips           =  +2.08      120  |   +1.63  251 |   +0.44 1012 |  +23.83  138 |  George Washington
 358  Tristan Reed              =  +2.08      134  |   +1.54  295 |   +0.54  908 |  +13.76  512 |  Mississippi St.
 359  Nick Dorn                 =  +2.07      175  |   +0.82  763 |   +1.25  312 |  +22.13  177 |  Miami (FL)
 360  Isaac Garrett             =  +2.07      205  |   +1.77  200 |   +0.30 1201 |  +14.88  450 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Lefteris Liotopoulos      =  +2.07      129  |   +1.04  579 |   +1.03  462 |  +22.33  170 |  St. John's (NY)
 362  Ousmane Ndiaye            =  +2.07      124  |   +1.75  207 |   +0.32 1169 |  +12.90  564 |  Kentucky
 363  Jake Wilkins              =  +2.07      160  |   +1.49  323 |   +0.58  858 |  +14.10  492 |  California
 364  Jalen Stokes              =  +2.07      201  |   +1.03  584 |   +1.03  459 |   +9.21  809 |  UC Davis
 365  Sharron Young             =  +2.06      198  |   +0.85  727 |   +1.21  335 |   +3.00 1271 |  Western Ky.
 366  Amani Hansberry           =  +2.06      208  |   +2.66   47 |   -0.60 2312 |  +16.65  364 |  Virginia Tech
 367  Yanis Bamba               =  +2.05      119  |   +0.12 1481 |   +1.94   92 |   +5.23 1098 |  Maine
 368  Victor Payne              =  +2.05       99  |   +1.23  447 |   +0.82  622 |  +11.58  648 |  Central Conn. St.
 369  Xzayvier Brown            =  +2.05      182  |   +1.27  425 |   +0.77  674 |  +12.36  597 |  Oklahoma
 370  Reid Cason                =  +2.04      108  |   +0.67  896 |   +1.38  254 |  +21.46  196 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Patton Pinkins            =  +2.04      175  |   +0.57  976 |   +1.47  220 |  +21.91  181 |  Ole Miss
 372  Amarion Dickerson         =  +2.04      125  |   +1.61  261 |   +0.43 1034 |  +19.81  243 |  Grand Canyon
 373  Pavle Nikolic             =  +2.04       85  |   +0.27 1304 |   +1.77  128 |  +23.99  130 |  Murray St.
 374  Abass Bodija              =  +2.04      172  |   +0.62  931 |   +1.42  236 |  +11.11  681 |  Fordham
 375  Antwane Daniels           =  +2.04      100  |   -0.13 1757 |   +2.17   52 |  +14.25  484 |  Kennesaw St.
 376  Kameron Taylor            =  +2.04      199  |   +1.62  260 |   +0.42 1046 |  +21.07  205 |  Florida St.
 377  Jacob Lanier              =  +2.04      100  |   +1.11  524 |   +0.93  536 |  +27.62   70 |  Nebraska
 378  Caden Wilkins             =  +2.02      169  |   +1.82  184 |   +0.21 1319 |   +9.05  824 |  St. Thomas (MN)
 379  Divine Ugochukwu          =  +2.02      171  |   +0.35 1217 |   +1.67  156 |  +23.95  133 |  LSU
 380  Dillon Battie             =  +2.02      179  |   +1.54  291 |   +0.48  975 |  +10.59  719 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Terry Copeland Jr.        =  +2.01      124  |   +0.40 1153 |   +1.61  171 |  +17.38  331 |  Seton Hall
 382  Gavin Ward                =  +2.01      151  |   +0.62  932 |   +1.40  246 |  +11.47  658 |  William & Mary
 383  Darius Bivins             =  +2.01      212  |   +1.68  237 |   +0.33 1155 |  +14.38  476 |  Saint Mary's (CA)
 384  Blake Harper              =  +2.01      222  |   +1.27  424 |   +0.73  708 |   +7.86  912 |  VCU
 385  Mading Kuany              =  +2.00       82  |   +0.82  754 |   +1.17  356 |  +20.84  212 |  Georgia
 386  BJ Plummer                =  +1.99      163  |   +0.25 1323 |   +1.74  133 |   +0.24 1513 |  North Florida
 387  Mekhi Wallace             =  +1.99       74  |   +1.05  559 |   +0.94  526 |   +5.28 1093 |  A&M-Corpus Christi
 388  Niccolo Moretti           =  +1.99      137  |   +1.37  373 |   +0.62  816 |  +15.80  401 |  Lamar University
 389  Peyton McCollum           =  +1.99      102  |   +1.55  284 |   +0.44 1021 |  +27.92   64 |  Iowa
 390  Chris Tadjo               =  +1.99      164  |   +0.51 1040 |   +1.48  219 |  +13.92  506 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Shaun Arnold              =  +1.98      131  |   +0.18 1414 |   +1.80  120 |  +15.17  430 |  Tennessee Tech
 392  Zach Philipkoski          =  +1.98      215  |   +1.57  272 |   +0.41 1061 |  +15.75  406 |  St. Bonaventure
 393  KJ Lewis                  =  +1.98      175  |   +1.45  338 |   +0.53  929 |  +21.47  195 |  Southern California
 394  Mekhi Mason               =  +1.98      265  |   +1.50  321 |   +0.48  968 |   +9.20  813 |  San Jose St.
 395  Christian Hammond         =  +1.98      195  |   +1.68  233 |   +0.29 1208 |  +19.11  269 |  NC State
 396  Joe Sterling              =  +1.97      114  |   +1.46  337 |   +0.51  943 |  +27.12   77 |  Texas
 397  Kolby King                =  +1.96      124  |   +1.09  530 |   +0.87  590 |  +15.47  415 |  Auburn
 398  Promis N'Landu            =  +1.96      126  |   +0.35 1218 |   +1.61  174 |  +24.45  124 |  George Washington
 399  Brigham Rogers            =  +1.95      193  |   -0.17 1797 |   +2.12   58 |  +20.80  217 |  Murray St.
 400  Jahari Williamson         =  +1.95      180  |   +1.39  363 |   +0.56  885 |   +7.58  925 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Xaivian Lee               =  +1.95      167  |   -0.37 2022 |   +2.32   35 |  +14.16  488 |  Gonzaga
 402  Enel St. Bernard          =  +1.94      174  |   +0.93  658 |   +1.01  475 |   +0.50 1489 |  Sam Houston
 403  Riley Allenspach          =  +1.94       94  |   +1.74  209 |   +0.19 1336 |  +22.39  168 |  Cincinnati
 404  Emmanuel Kanga            =  +1.94      166  |   +0.45 1094 |   +1.48  216 |  +20.33  226 |  George Mason
 405  Brandon Benjamin          =  +1.94      146  |   +0.36 1209 |   +1.58  183 |  +20.32  227 |  Boston College
 406  Denzel Aberdeen           =  +1.93      213  |   +1.99  141 |   -0.05 1646 |  +12.17  611 |  Florida
 407  Patrick Wessler           =  +1.93      218  |   +2.03  127 |   -0.10 1718 |  +10.59  721 |  UNCW
 408  PJ Haggerty               =  +1.93      253  |   +0.32 1246 |   +1.60  176 |  +13.53  529 |  Texas A&M
 409  Brett Decker Jr.          =  +1.93      194  |   +1.52  311 |   +0.41 1064 |  +17.27  336 |  Baylor
 410  Zayden High               =  +1.93      172  |   +0.90  682 |   +1.02  468 |  +16.17  382 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Jake Fiegen               =  +1.92      253  |   -0.03 1652 |   +1.96   86 |  +10.88  696 |  Villanova
 412  Jax Kerr                  =  +1.92      102  |   +1.54  292 |   +0.38 1091 |  +15.90  394 |  Saint Louis
 413  Josh Scovens              =  +1.92      222  |   +0.96  636 |   +0.96  504 |  +15.12  436 |  Davidson
 414  Billy Richmond III        =  +1.92      213  |   +1.10  529 |   +0.82  626 |  +12.83  566 |  Arkansas
 415  Latrell Davis             =  +1.91      237  |   +2.02  131 |   -0.10 1717 |  +11.00  685 |  San Diego St.
 416  Aziz Olajuwon             =  +1.91      190  |   +1.15  490 |   +0.76  685 |  +10.36  741 |  Stanford
 417  Braeden Shrewsberry       =  +1.91      251  |   +2.59   55 |   -0.68 2394 |  +14.51  471 |  Notre Dame
 418  Marcus Kell               =  +1.91      179  |   +1.36  379 |   +0.55  891 |  +12.15  612 |  Furman
 419  Tim Ibukunoluwa           =  +1.91      288  |   +1.79  195 |   +0.11 1440 |   +5.04 1119 |  Siena
 420  Kamrin Oriol              =  +1.90      114  |   +1.48  328 |   +0.43 1031 |  +14.38  475 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Isak Homelius             =  +1.90      117  |   +1.82  187 |   +0.09 1471 |   +1.20 1430 |  Eastern Wash.
 422  Jayden Harris             =  +1.90      198  |   +0.93  652 |   +0.97  503 |   +8.09  895 |  UMass Lowell
 423  Shane Pendergrass         =  +1.90      120  |   +1.02  593 |   +0.87  585 |  +21.70  187 |  George Mason
 424  Tylik Weeks               =  +1.90      219  |   +1.28  422 |   +0.62  818 |   +7.59  924 |  Memphis
 425  Mackenzie Mgbako          =  +1.90      224  |   +0.64  915 |   +1.26  310 |  +15.49  413 |  Texas A&M
 426  Sam Brown                 =  +1.89      199  |   +0.52 1031 |   +1.37  262 |  +16.04  388 |  Davidson
 427  Logan Carey               =  +1.89      126  |   +1.11  517 |   +0.77  672 |  +13.82  510 |  Saint Joseph's
 428  Chadlyn Traylor           =  +1.89      170  |   +1.27  431 |   +0.62  814 |  +15.72  407 |  Wright St.
 429  Martin Kheil              =  +1.89       98  |   +0.26 1314 |   +1.63  169 |  +14.25  485 |  Iona
 430  Kellen Thames             =  +1.88      156  |   +0.81  774 |   +1.08  420 |  +10.94  691 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Kristian Payne            =  +1.88       77  |   +0.97  631 |   +0.91  548 |  +15.82  398 |  CSU Bakersfield
 432  Tyler Boston              =  +1.88      234  |   -0.08 1700 |   +1.97   84 |  +11.42  664 |  Seattle U
 433  Cord Stansberry           =  +1.88       66  |   +1.31  404 |   +0.57  861 |  +34.16   18 |  Missouri
 434  Miro Little               =  +1.88      112  |   +0.76  816 |   +1.12  393 |  +21.11  202 |  UC Santa Barbara
 435  Pharaoh Compton           =  +1.86       98  |   +1.80  192 |   +0.06 1500 |  +15.83  397 |  Oregon
 436  Rodney Brown Jr.          =  +1.86      122  |   +0.83  749 |   +1.03  463 |  +12.77  570 |  Seton Hall
 437  Braeden Carrington        =  +1.86      191  |   +0.91  680 |   +0.96  506 |  +14.65  461 |  Wisconsin
 438  Matthew Willenborg        =  +1.86      147  |   +1.55  281 |   +0.31 1181 |   +8.65  859 |  Cal St. Fullerton
 439  Trey Green                =  +1.86      220  |   +1.74  214 |   +0.12 1430 |   +7.78  915 |  Saint Louis
 440  Corey Hadnot II           =  +1.86      107  |   +0.35 1213 |   +1.50  210 |  +24.31  126 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Efrem Johnson             =  +1.85      115  |   +2.07  117 |   -0.21 1857 |  +19.76  245 |  Virginia Tech
 442  Donovan Atwell            =  +1.85      204  |   +0.15 1442 |   +1.70  148 |  +15.50  412 |  Texas Tech
 443  Seven Spurlock            =  +1.85       80  |   +1.48  325 |   +0.37 1114 |  +18.09  309 |  Oregon
 444  Jakub Nečas               =  +1.85      175  |   +1.41  350 |   +0.43 1025 |  +18.42  292 |  South Carolina
 445  Jan Vide                  =  +1.84       81  |   +0.73  843 |   +1.12  391 |  +26.06   94 |  Virginia
 446  Christian Jeffrey         =  +1.84      151  |   -0.23 1862 |   +2.07   68 |  +11.20  675 |  Loyola Chicago
 447  Brooks Bahr               =  +1.84      123  |   +1.06  554 |   +0.78  666 |  +17.86  317 |  BYU
 448  Trevan Leonhardt          =  +1.84      133  |   +2.11  106 |   -0.27 1932 |  +24.94  112 |  Nebraska
 449  Dylan Grant               =  +1.84      110  |   -0.25 1900 |   +2.09   62 |  +14.16  489 |  Charlotte
 450  Jason Jakstys             =  +1.83       75  |   +1.54  294 |   +0.30 1197 |  +35.55   11 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Joaquim Boumtje Boumtje   =  +1.83      176  |   +0.31 1264 |   +1.53  199 |  +14.27  482 |  Duke
 452  Justin Ray                =  +1.83      197  |   +2.12  105 |   -0.28 1950 |  +13.47  531 |  Wake Forest
 453  Rylan Parsley             =  +1.83       66  |   +0.90  683 |   +0.93  533 |  +18.52  285 |  Fresno St.
 454  Gabriel Pozzato           =  +1.83      135  |   +1.25  435 |   +0.58  855 |  +17.06  343 |  Xavier
 455  Dylan Darling             =  +1.83      184  |   -0.12 1738 |   +1.94   89 |  +16.98  348 |  Grand Canyon
 456  Eli Shetlar               =  +1.82      134  |   +0.13 1463 |   +1.69  150 |  +10.99  687 |  Drake
 457  Preston Squire            =  +1.82      170  |   +0.93  659 |   +0.89  571 |   +8.73  849 |  Bowling Green
 458  KJ Younger                =  +1.82      115  |   +0.70  872 |   +1.11  395 |  +22.51  167 |  Texas St.
 459  Isaiah Elohim             =  +1.81      157  |   +1.64  248 |   +0.17 1368 |  +18.28  298 |  Virginia Tech
 460  Samis Calderon            =  +1.81      192  |   +0.71  864 |   +1.10  409 |  +13.34  543 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Sam Alexis                =  +1.81      136  |   +0.44 1117 |   +1.37  260 |  +21.00  210 |  Indiana
 462  Zvonimir Ivisic           =  +1.81      111  |   +0.29 1276 |   +1.51  207 |  +26.59   83 |  Illinois
 463  Ilija Milijasevic         =  +1.80      183  |   +0.82  768 |   +0.99  489 |  +12.76  571 |  Wright St.
 464  Carmelo Pacheco           =  +1.80      159  |   +2.50   59 |   -0.70 2411 |   +7.67  922 |  UCF
 465  Blue Cain                 =  +1.79      246  |   +1.41  349 |   +0.37 1100 |  +10.58  722 |  Georgia
 466  Connor Igoe               =  +1.78      205  |   -0.02 1630 |   +1.80  119 |  +13.46  532 |  Columbia
 467  Benjamin Schuch           =  +1.78       70  |   +1.41  355 |   +0.37 1104 |  +28.06   62 |  New Mexico
 468  Noah Barnett              =  +1.78      195  |   +1.82  186 |   -0.04 1619 |   +5.38 1089 |  Vermont
 469  Augustinas Kiudulas       =  +1.78      126  |   -0.35 1995 |   +2.12   56 |  +13.62  523 |  Western Mich.
 470  Dominick Stewart          =  +1.78      235  |   +1.41  357 |   +0.37 1107 |   +7.33  941 |  Richmond


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Uriyah Rojas              =  +1.77      132  |   +1.66  240 |   +0.11 1451 |  +13.63  522 |  Wyoming
 472  Gicarri Harris            =  +1.77      178  |   +1.36  380 |   +0.41 1057 |  +12.12  617 |  Purdue
 473  Brayden Fagbemi           =  +1.77       96  |   +0.36 1203 |   +1.40  243 |  +16.61  366 |  UC Davis
 474  Aiden Sherrell            =  +1.76      204  |   +1.32  395 |   +0.44 1015 |  +21.79  184 |  Indiana
 475  Xavier Edmonds            =  +1.76      209  |   +0.78  805 |   +0.99  494 |  +13.54  525 |  TCU
 476  Matt Mayock               =  +1.76      170  |   +1.17  483 |   +0.60  842 |   +5.85 1060 |  American
 477  Cooper Bowser             =  +1.76      178  |   -0.10 1722 |   +1.86  105 |  +14.84  453 |  Arkansas
 478  Leonardo Marangon         =  +1.76      123  |   +0.83  753 |   +0.93  535 |  +12.78  569 |  Providence
 479  Tyler Johnson             =  +1.75      169  |   +0.81  772 |   +0.94  519 |  +16.86  356 |  Virginia Tech
 480  Elijah Jones              =  +1.75      164  |   +0.60  946 |   +1.15  363 |  +19.58  254 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Layne Taylor              =  +1.75      233  |   +0.88  700 |   +0.87  588 |   +6.05 1040 |  Arkansas St.
 482  Chris Howell              =  +1.75      140  |   +0.94  647 |   +0.81  641 |  +15.14  432 |  New Mexico
 483  Fedor Zugic               =  +1.74      212  |   +0.60  945 |   +1.13  377 |  +10.63  715 |  Santa Clara
 484  Khoi Thurmon              =  +1.74      113  |   +0.37 1197 |   +1.37  261 |  +11.99  623 |  Old Dominion
 485  Nick Janowski             =  +1.73      207  |   +0.39 1164 |   +1.35  266 |  +15.09  437 |  Davidson
 486  Ryan Jackson, Jr.         =  +1.73       81  |   +0.80  779 |   +0.93  534 |  +21.35  200 |  UTEP
 487  Legend Smiley             =  +1.73      217  |   +2.12  104 |   -0.38 2081 |  +18.85  279 |  Oregon St.
 488  Matas Deniusas            =  +1.73      163  |   +1.21  457 |   +0.52  935 |  +19.21  267 |  Rhode Island
 489  Sam Wright                =  +1.73      157  |   +1.11  526 |   +0.62  811 |   +4.55 1150 |  Colgate
 490  Elisee Assui              =  +1.73      133  |   +0.67  887 |   +1.05  442 |  +21.90  182 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Luigi Suigo               =  +1.73      177  |   +0.40 1150 |   +1.32  275 |  +10.61  718 |  Villanova
 492  Tyshawn Archie            =  +1.72       90  |   +0.95  644 |   +0.77  677 |  +27.54   72 |  Texas A&M
 493  Fred Payne                =  +1.72      186  |   +2.68   46 |   -0.96 2665 |  +10.40  738 |  Oregon
 494  Drayton Jones             =  +1.72      180  |   +1.24  441 |   +0.48  972 |  +16.07  387 |  Butler
 495  Jordy Barnes              =  +1.72      197  |   +0.98  619 |   +0.74  705 |   +5.97 1051 |  Utah Valley
 496  Jonathan Barton           =  +1.72      165  |   -0.66 2332 |   +2.38   30 |  +10.54  726 |  Towson
 497  Shane Kirker              =  +1.71      135  |   +1.53  300 |   +0.19 1352 |   +0.43 1496 |  Mercyhurst
 498  Cavin Holden              =  +1.71      170  |   +1.32  393 |   +0.39 1085 |   +2.49 1321 |  Montana St.
 499  Khadim Mboup              =  +1.71      141  |   +0.38 1183 |   +1.33  273 |  +16.32  378 |  BYU
 500  Nehemiah Pollard          =  +1.70       65  |   +0.91  672 |   +0.79  659 |  +10.91  694 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Kayden Mingo              =  +1.70      221  |   +0.76  814 |   +0.94  529 |  +12.00  622 |  Baylor
 502  DeWayne Brown II          =  +1.70      209  |   -0.23 1868 |   +1.93   95 |  +12.19  610 |  Tennessee
 503  Darrion Williams          =  +1.69      200  |   +0.99  612 |   +0.70  740 |  +15.28  425 |  Texas Tech
 504  Trent Mosquera            =  +1.69      190  |   +1.13  501 |   +0.56  886 |  +10.77  701 |  Tennessee Tech
 505  Trent Egbiremolen         =  +1.69      292  |   +1.82  185 |   -0.13 1748 |   +4.21 1173 |  Siena
 506  Eric Mahaffey             =  +1.69      145  |   +1.07  538 |   +0.61  821 |  +14.81  454 |  Cincinnati
 507  Darren Buchanan Jr.       =  +1.69      173  |   +1.50  320 |   +0.19 1354 |  +14.56  465 |  Rutgers
 508  Tom Koppens               =  +1.69      178  |   +1.55  279 |   +0.13 1418 |   +7.09  954 |  CSU Bakersfield
 509  Dallas Washington         =  +1.69       63  |   +0.53 1026 |   +1.16  360 |  +11.50  653 |  UC Riverside
 510  Parker Robinson           =  +1.68       85  |   +0.74  836 |   +0.94  520 |  +28.25   59 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Malique Ewin              =  +1.68      145  |   +1.61  265 |   +0.07 1489 |  +11.63  645 |  Oregon
 512  Drew Cooper               =  +1.68       72  |   +0.89  691 |   +0.79  661 |  +10.64  714 |  Southeast Mo. St.
 513  Aaron McGee               =  +1.68      163  |   +1.23  445 |   +0.45 1010 |  +11.55  651 |  Arkansas St.
 514  Jahari Long               =  +1.68      208  |   +0.02 1587 |   +1.66  160 |  +10.03  756 |  Wichita St.
 515  Corey Stephenson          =  +1.68      174  |   -0.23 1872 |   +1.91   98 |  +18.85  277 |  Ole Miss
 516  Jaland Lowe               =  +1.68      281  |   +1.39  368 |   +0.29 1212 |  +10.62  717 |  Georgetown
 517  C.J. Cox                  =  +1.67      223  |   +1.97  146 |   -0.29 1964 |  +10.38  740 |  Purdue
 518  Stas Sivka                =  +1.67      110  |   +0.69  879 |   +0.99  492 |  +13.15  553 |  William & Mary
 519  Anthony Ponga             =  +1.67      151  |   +1.74  212 |   -0.07 1669 |   +6.63  988 |  Cal St. Fullerton
 520  Sebastian Rancik          =  +1.67      209  |   +1.71  225 |   -0.04 1620 |  +20.07  236 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Elyjah Freeman            =  +1.67      187  |   +1.41  358 |   +0.26 1248 |  +22.52  166 |  Texas
 522  Franck Kepnang            =  +1.66       76  |   -0.12 1748 |   +1.79  124 |  +15.37  420 |  Kentucky
 523  Kaspar Sepp               =  +1.66      141  |   +1.20  460 |   +0.46 1000 |   +8.29  878 |  Cornell
 524  Miles Byrd                =  +1.66      243  |   +0.28 1295 |   +1.38  251 |   +8.73  850 |  Providence
 525  Khaden Bennett            =  +1.66      176  |   +1.18  475 |   +0.48  967 |  +12.43  589 |  Wyoming
 526  Kahmare Holmes            =  +1.66      110  |   +0.86  720 |   +0.80  651 |  +21.56  193 |  DePaul
 527  Arden Conyers             =  +1.66       95  |   +0.36 1202 |   +1.29  290 |  +14.76  456 |  Charlotte
 528  Brayden O'Connor          =  +1.64      238  |   -0.36 2004 |   +2.00   76 |  +16.59  367 |  George Mason
 529  David Douglas Jr.         =  +1.64      224  |   +2.23   85 |   -0.59 2297 |   +4.34 1164 |  NIU
 530  Gustav Winther            =  +1.64      116  |   +1.58  269 |   +0.05 1509 |   +4.37 1162 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Ben Defty                 =  +1.64      112  |   +0.69  875 |   +0.95  518 |  +20.83  214 |  Arizona St.
 532  Chris Loofe               =  +1.64      148  |   +0.71  870 |   +0.93  537 |   +9.22  807 |  Tulsa
 533  Jalen Reece               =  +1.63      119  |   +0.69  878 |   +0.95  515 |  +18.89  275 |  Texas A&M
 534  Gerard O'Keefe            =  +1.63      205  |   +1.12  509 |   +0.51  948 |  +13.27  549 |  Columbia
 535  Devin Royal               =  +1.63      244  |   +0.71  868 |   +0.92  541 |  +10.32  743 |  Villanova
 536  Jevon Porter              =  +1.63      228  |   +2.02  129 |   -0.39 2086 |   +8.51  867 |  LMU (CA)
 537  Jeremiah Jackson          =  +1.62      238  |   +1.41  353 |   +0.21 1310 |   +5.05 1118 |  Southern Ill.
 538  Gabe Oldham               =  +1.62      128  |   +0.61  942 |   +1.01  474 |   +7.35  938 |  Drake
 539  Elijah Crawford           =  +1.60      227  |   +0.72  861 |   +0.89  574 |  +10.19  747 |  Villanova
 540  Hayden Tibbits            =  +1.60      306  |   +1.39  365 |   +0.21 1307 |   +4.77 1130 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  London Jemison            =  +1.60      145  |   +1.74  215 |   -0.13 1756 |  +16.83  358 |  Alabama
 542  Braden East               =  +1.60       88  |   +1.24  439 |   +0.35 1131 |  +24.04  128 |  Houston
 543  Dylan Williamson          =  +1.59      201  |   +0.45 1102 |   +1.14  369 |  +17.11  341 |  Rhode Island
 544  Tyler Bike                =  +1.59      212  |   -0.24 1883 |   +1.83  112 |   +3.96 1202 |  New Hampshire
 545  Alex Samodurov            =  +1.59       82  |   +0.34 1223 |   +1.24  317 |  +21.41  198 |  North Carolina
 546  Braden Hausen             =  +1.58      215  |   +0.33 1242 |   +1.26  308 |  +12.02  620 |  High Point
 547  Damari Wheeler-Thomas     =  +1.58      242  |   +1.61  262 |   -0.03 1613 |  +10.83  698 |  Boise St.
 548  CJ Beaumont               =  +1.58       76  |   +0.45 1101 |   +1.13  380 |  +16.32  377 |  Kennesaw St.
 549  Dominick Nelson           =  +1.57      196  |   +1.26  432 |   +0.31 1175 |   +5.22 1101 |  Utah Valley
 550  Eli Herbert               =  +1.57      227  |   +1.55  280 |   +0.02 1554 |   +4.55 1148 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Jacob Bascom              =  +1.57       80  |   +0.07 1529 |   +1.50  213 |  +10.51  729 |  Central Mich.
 552  Yonatan Levy              =  +1.56      163  |   +0.83  750 |   +0.73  710 |   +8.52  865 |  Chattanooga
 553  Jahnathan Lamothe         =  +1.56      162  |   +0.05 1560 |   +1.52  204 |  +10.11  752 |  UNCW
 554  Landen Joseph             =  +1.56      152  |   +0.48 1060 |   +1.08  421 |  +10.49  731 |  Dayton
 555  Bryce Slay                =  +1.56      259  |   +0.72  849 |   +0.84  608 |   +8.97  833 |  Marshall
 556  Zach Bleshoy              =  +1.55      188  |   +1.64  247 |   -0.09 1687 |   +8.32  875 |  Chattanooga
 557  Gavin Sykes               =  +1.55      195  |   +0.47 1079 |   +1.09  414 |  +11.71  639 |  TCU
 558  Roman Domon               =  +1.55      243  |   +0.86  719 |   +0.69  749 |  +16.58  368 |  Murray St.
 559  Izan Almansa              =  +1.55      155  |   +0.65  914 |   +0.91  554 |   +9.86  766 |  Gonzaga
 560  A'lahn Sumler             =  +1.55      250  |   +1.16  487 |   +0.39 1081 |  +14.36  478 |  Pittsburgh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Malick Kordel             =  +1.55      112  |   +0.35 1210 |   +1.19  345 |  +19.64  250 |  Minnesota
 562  Joah Chappelle            =  +1.55      139  |   +0.98  623 |   +0.57  866 |   +4.62 1143 |  Tulane
 563  Jalen Cox                 =  +1.55       93  |   +0.07 1533 |   +1.48  217 |  +27.02   80 |  Southern California
 564  Adrian Wooley             =  +1.55      205  |   +1.90  166 |   -0.35 2040 |  +10.38  739 |  Louisville
 565  Jalen Jackson             =  +1.54      256  |   +1.43  347 |   +0.11 1445 |  +12.93  563 |  Butler
 566  Bradley Floyd             =  +1.54       86  |   -0.55 2211 |   +2.09   63 |   +6.59  993 |  Austin Peay
 567  Zacch Wiggins             =  +1.53      219  |   +0.97  627 |   +0.56  884 |   +7.36  936 |  Old Dominion
 568  Renars Sondors            =  +1.53       94  |   +1.84  175 |   -0.31 1990 |  +14.52  467 |  Wyoming
 569  Tanner Toolson            =  +1.53      222  |   +2.22   87 |   -0.69 2409 |  +13.54  528 |  TCU
 570  Dominik Robinson          =  +1.53      100  |   +1.27  427 |   +0.25 1256 |  +10.08  754 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Kyler Theophile           =  +1.52      156  |   +1.06  552 |   +0.46  995 |   +6.96  963 |  Kennesaw St.
 572  Teodor Simic              =  +1.52      117  |   +0.41 1143 |   +1.11  399 |  +11.87  632 |  UT Arlington
 573  Justin Neely              =  +1.52      134  |   +1.73  217 |   -0.21 1859 |   +7.92  908 |  Colorado
 574  Adam Olsen                =  +1.52      172  |   +0.63  925 |   +0.89  572 |  +10.71  706 |  Auburn
 575  Bol Agu                   =  +1.52      121  |   +0.32 1254 |   +1.20  341 |   -0.02 1539 |  FDU
 576  Lase Olalere              =  +1.51      157  |   -0.05 1669 |   +1.56  188 |   +2.54 1310 |  Charleston So.
 577  CJ O'Hara                 =  +1.51      206  |   +0.56  988 |   +0.96  507 |  +11.31  670 |  Wright St.
 578  Ilia Ermakov              =  +1.51      212  |   +1.32  399 |   +0.19 1337 |  +13.95  503 |  St. Bonaventure
 579  Andrija Jelavic           =  +1.51      163  |   +0.93  654 |   +0.57  860 |  +11.07  683 |  Ohio St.
 580  Darnell Lloyd IV          =  +1.51      105  |   -0.47 2132 |   +1.97   82 |  +10.89  695 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  D.J. Wagner               =  +1.50      219  |   +1.14  495 |   +0.37 1113 |   +6.35 1013 |  Maryland
 582  Bubu Benjamin             =  +1.50      166  |   +0.87  711 |   +0.63  800 |   +8.94  836 |  Old Dominion
 583  Alex Wilkins              =  +1.50      185  |   +1.25  437 |   +0.25 1260 |   +7.09  956 |  Kentucky
 584  Jasen Green               =  +1.50      139  |   +1.29  414 |   +0.21 1311 |  +11.07  682 |  Creighton
 585  Jaxon Johnson             =  +1.50       94  |   +0.37 1195 |   +1.13  378 |  +11.56  649 |  Utah
 586  Michael Marcus Jr.        =  +1.49       67  |   +0.59  957 |   +0.90  555 |  +26.32   88 |  George Mason
 587  Ishan Sharma              =  +1.49      207  |   +0.42 1138 |   +1.08  423 |   +7.57  926 |  Saint Louis
 588  Dusty Stromer             =  +1.49      222  |   +0.98  618 |   +0.51  941 |  +11.25  673 |  San Diego
 589  Felix Kossaras            =  +1.49      141  |   -0.10 1725 |   +1.59  177 |  +21.69  188 |  George Washington
 590  Tunde Vahlberg Fasasi     =  +1.49      156  |   +1.38  369 |   +0.10 1453 |  +15.26  428 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Tyler Perkins             =  +1.49      253  |   -0.39 2041 |   +1.87  101 |   +8.70  853 |  Villanova
 592  Andrea Holden             =  +1.48      181  |   +0.34 1224 |   +1.14  370 |  +12.27  605 |  Wright St.
 593  CJ Shaw                   =  +1.48      130  |   +0.54 1004 |   +0.94  523 |  +18.33  296 |  UC Santa Barbara
 594  Gallagher Placide         =  +1.48      163  |   +0.29 1275 |   +1.19  348 |  +14.93  446 |  Wake Forest
 595  Salim London              =  +1.48      215  |   +0.75  826 |   +0.73  711 |   +6.35 1014 |  UAB
 596  Brady Dunlap              =  +1.48      138  |   +0.30 1265 |   +1.17  355 |  +13.35  542 |  Georgia
 597  Marley Zeller             =  +1.48       87  |   +0.55  992 |   +0.92  540 |   +9.84  767 |  Cal St. Fullerton
 598  Tavari Johnson            =  +1.48      162  |   +1.02  594 |   +0.45 1008 |   +8.60  861 |  Col. of Charleston
 599  William Whorton           =  +1.47       61  |   +0.99  614 |   +0.49  957 |  +16.88  354 |  Memphis
 600  Jaquay Randolph           =  +1.47      245  |   +1.13  506 |   +0.34 1143 |   -3.28 1831 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Arminas Vilkas            =  +1.47      138  |   +1.55  283 |   -0.08 1684 |   +8.97  834 |  UT Martin
 602  Elijah Fisher             =  +1.46      227  |   +1.01  606 |   +0.45 1007 |   +7.77  916 |  Seton Hall
 603  Owen Freeman              =  +1.46       96  |   +1.51  317 |   -0.05 1633 |  +14.52  468 |  Auburn
 604  Willie Piggott Jr         =  +1.46       68  |   +0.35 1215 |   +1.11  403 |   +8.26  881 |  Troy
 605  Mason Ritter              =  +1.46      184  |   +1.03  590 |   +0.43 1029 |  +13.92  505 |  Columbia
 606  Talis Soulhac             =  +1.46      159  |   +0.47 1075 |   +0.99  493 |  +18.92  273 |  Murray St.
 607  Kamai Samuels             =  +1.46      172  |   +1.36  378 |   +0.10 1462 |  +11.14  679 |  Tennessee Tech
 608  Paulius Murauskas         =  +1.46      249  |   +1.52  305 |   -0.07 1670 |  +12.68  574 |  Arizona St.
 609  Jake Holmes               =  +1.45      128  |   +0.85  730 |   +0.60  836 |   +3.72 1222 |  UC San Diego
 610  Ted Neal                  =  +1.45      110  |   +0.26 1317 |   +1.19  344 |   +8.77  847 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Luke Skaljac              =  +1.45      117  |   +0.92  666 |   +0.53  919 |  +11.55  652 |  Miami (OH)
 612  Ian Jackson               =  +1.45      218  |   +1.20  458 |   +0.24 1273 |  +16.04  389 |  St. John's (NY)
 613  Ahmad Nowell              =  +1.44      153  |   +1.19  471 |   +0.26 1250 |   +9.03  827 |  VCU
 614  Nolan Minessale           =  +1.44      134  |   -0.07 1691 |   +1.51  209 |  +14.37  477 |  Marquette
 615  Ronnie Harrison           =  +1.44      125  |   +0.80  780 |   +0.64  794 |   +8.46  870 |  Washington St.
 616  King Grace                =  +1.44      131  |   +1.56  274 |   -0.12 1740 |  +11.37  666 |  Mississippi St.
 617  Timothy Bollin            =  +1.44      177  |   -0.09 1706 |   +1.52  201 |   +4.73 1137 |  Brown
 618  Justin Pippen             =  +1.43      189  |   +2.18   92 |   -0.75 2460 |   +9.69  778 |  Ohio St.
 619  Chris Johnson             =  +1.43      180  |   +1.19  470 |   +0.24 1278 |  +18.47  288 |  Oregon St.
 620  Dominic Eason             =  +1.43      104  |   +0.90  681 |   +0.52  936 |  +15.75  405 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Edward Onyia              =  +1.42      138  |   +0.37 1199 |   +1.06  439 |   +4.63 1142 |  Marist
 622  Sergej Macura             =  +1.42       73  |   +0.84  745 |   +0.58  851 |  +31.96   24 |  UCLA
 623  Dorian Grosber            =  +1.42      290  |   +1.23  444 |   +0.19 1350 |   -2.74 1792 |  Northeastern
 624  CJ Worsham                =  +1.42      105  |   +1.12  514 |   +0.30 1192 |   -0.25 1555 |  A&M-Corpus Christi
 625  Jalen Haralson            =  +1.42      117  |   +0.60  943 |   +0.81  633 |  +14.06  497 |  Tennessee
 626  Josh Ward                 =  +1.42      166  |   +0.85  729 |   +0.57  872 |   +3.15 1254 |  Cal St. Fullerton
 627  Rikus Schulte             =  +1.42      101  |   +0.92  664 |   +0.49  955 |  +15.19  429 |  Fordham
 628  Jaylen Harrell            =  +1.42      180  |   +2.01  132 |   -0.60 2308 |   +4.59 1146 |  Washington St.
 629  Magoon Gwath              =  +1.41      113  |   +0.38 1177 |   +1.03  458 |  +18.12  307 |  DePaul
 630  Grayson Grove             =  +1.41      162  |   +1.58  268 |   -0.17 1802 |  +17.02  345 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Jamier Jones              =  +1.41      158  |   +0.54 1009 |   +0.87  584 |  +23.58  142 |  Missouri
 632  Jamari Phillips           =  +1.41      142  |   +0.23 1348 |   +1.18  351 |   +6.44 1003 |  Washington St.
 633  Ben Waller                =  +1.41       98  |   +1.25  436 |   +0.16 1391 |   +6.28 1020 |  UC Riverside
 634  AJ Bates                  =  +1.40       92  |   +0.16 1434 |   +1.24  320 |  +25.65   96 |  Utah St.
 635  Quel'Ron House            =  +1.40      126  |   +1.14  497 |   +0.27 1244 |  +19.32  262 |  Texas St.
 636  De'Ante Green             =  +1.40      185  |   +0.56  983 |   +0.84  607 |  +11.18  676 |  Tennessee Tech
 637  Langston Redfield         =  +1.40       82  |   +0.30 1267 |   +1.10  408 |   +8.27  880 |  UC Irvine
 638  CJ Brown                  =  +1.39      206  |   +0.86  723 |   +0.54  912 |  +12.56  583 |  High Point
 639  Ismaila Diagne            =  +1.39      151  |   +1.05  562 |   +0.34 1146 |   +8.19  886 |  San Francisco
 640  Jerrell Colbert           =  +1.39       69  |   +0.63  927 |   +0.77  682 |  +11.70  640 |  McNeese


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Lino Mark                 =  +1.39      193  |   +1.90  163 |   -0.51 2225 |  +12.43  592 |  Rutgers
 642  Luke Ertel                =  +1.39      127  |   +0.83  747 |   +0.56  889 |  +13.05  557 |  Purdue
 643  Quan Lax                  =  +1.39       80  |   +0.98  620 |   +0.41 1065 |   +3.72 1223 |  North Ala.
 644  Cooper Campbell           =  +1.38      249  |   +1.43  342 |   -0.05 1645 |   +3.98 1198 |  Liberty
 645  Kolton Mitchell           =  +1.38      155  |   +1.34  387 |   +0.04 1526 |   +8.68  854 |  Ohio
 646  Kevin Patton Jr.          =  +1.38      107  |   +1.33  389 |   +0.04 1518 |   -1.66 1691 |  Bethune-Cookman
 647  Aiden Argabright          =  +1.38      236  |   +0.59  960 |   +0.79  656 |   +6.67  982 |  Richmond
 648  Nikas Stuknys             =  +1.38      101  |   +1.04  574 |   +0.34 1152 |  +10.36  742 |  UT Martin
 649  Will Heimbrodt            =  +1.38      246  |   +0.36 1201 |   +1.01  473 |   +9.93  761 |  Seattle U
 650  Naithan George            =  +1.37      247  |   +0.39 1169 |   +0.99  491 |  +14.46  472 |  Pittsburgh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Ruben Dominguez           =  +1.37      129  |   -1.05 2686 |   +2.42   28 |  +17.62  321 |  Xavier
 652  Joshua Dalton             =  +1.37      214  |   +0.89  699 |   +0.48  966 |   -1.24 1647 |  Elon
 653  Vaughn Weems              =  +1.37      202  |   +0.57  981 |   +0.80  647 |  +10.04  755 |  Nevada
 654  Cooper Schwieger          =  +1.37       93  |   +0.56  985 |   +0.80  646 |  +24.11  127 |  Florida St.
 655  Rob Lee Jr.               =  +1.36      110  |   +0.81  770 |   +0.55  893 |  +12.01  621 |  Western Mich.
 656  Ryan Moesch               =  +1.36      195  |   +0.60  955 |   +0.77  683 |   +9.91  762 |  Syracuse
 657  Max Vanlaningham          =  +1.36       97  |   +0.15 1441 |   +1.21  333 |   +2.49 1319 |  Long Beach St.
 658  Cam Hutson                =  +1.36       99  |   +0.93  657 |   +0.43 1032 |  +12.33  600 |  Saint Louis
 659  Trevon Payton             =  +1.36      194  |   -0.36 2008 |   +1.71  140 |   +2.96 1278 |  Bradley
 660  Kanon Catchings           =  +1.36      224  |   +0.44 1114 |   +0.91  547 |   +8.83  842 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Lenny Anigbata            =  +1.35      203  |   +1.06  557 |   +0.30 1199 |   +6.41 1005 |  Chattanooga
 662  Mason Williams            =  +1.35      142  |   +1.46  332 |   -0.11 1725 |   +9.24  806 |  Kentucky
 663  Lovro Urbiha              =  +1.35      173  |   +0.97  625 |   +0.37 1099 |  +16.36  375 |  George Washington
 664  Quante Berry              =  +1.35      118  |   +0.87  706 |   +0.47  983 |  +14.00  499 |  Lamar University
 665  Miles Heide               =  +1.35      120  |   +0.14 1451 |   +1.20  338 |  +17.47  327 |  Virginia Tech
 666  Akai Fleming              =  +1.35       79  |   +1.40  361 |   -0.05 1639 |  +19.60  252 |  Cincinnati
 667  Jacob Bannarbie           =  +1.35      169  |   +0.58  973 |   +0.77  676 |   +9.00  831 |  Providence
 668  Ari Fulton                =  +1.35      218  |   +0.71  866 |   +0.64  797 |  +13.54  527 |  St. Bonaventure
 669  Akir Souare               =  +1.35      106  |   +0.28 1288 |   +1.06  437 |  +19.32  260 |  Pittsburgh
 670  TreVaun Clark             =  +1.34       92  |   +0.33 1243 |   +1.02  471 |  +11.24  674 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Gus Yalden                =  +1.34       78  |   +0.40 1151 |   +0.94  524 |  +12.38  595 |  Vermont
 672  Brandon Fussell           =  +1.34       68  |   +0.54 1010 |   +0.80  644 |  +12.84  565 |  Samford
 673  Evan Ashe                 =  +1.34       91  |   +1.02  599 |   +0.32 1166 |   +6.35 1011 |  Binghamton
 674  Aaron McBride             =  +1.34      191  |   +0.96  640 |   +0.38 1092 |   +8.82  843 |  LMU (CA)
 675  Tomislav Buljan           =  +1.34      169  |   +1.13  508 |   +0.21 1313 |   +9.27  803 |  Maryland
 676  Caleb Williams            =  +1.33      127  |   +1.06  555 |   +0.28 1234 |  +11.17  677 |  Auburn
 677  DeMarcus Surratt          =  +1.33      160  |   +0.79  787 |   +0.54  914 |   -3.54 1858 |  Bellarmine
 678  Danny Carbuccia           =  +1.33      160  |   -0.50 2167 |   +1.83  113 |   +9.17  814 |  Massachusetts
 679  Gavin Placide             =  +1.33      241  |   +0.40 1155 |   +0.93  532 |  +10.66  711 |  Wake Forest
 680  Joel Foxwell              =  +1.32      236  |   +1.21  454 |   +0.11 1447 |  +12.43  590 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Ayden Evans               =  +1.32      145  |   -0.40 2056 |   +1.72  138 |   +2.98 1272 |  Maine
 682  Jakub Szumert             =  +1.31      164  |   +0.37 1188 |   +0.94  525 |  +16.90  353 |  SMU
 683  Braden Frager             =  +1.31      196  |   +0.98  615 |   +0.33 1160 |  +19.16  268 |  Nebraska
 684  Jazz Gardner              =  +1.31      124  |   -0.08 1703 |   +1.40  245 |  +15.14  434 |  Saint Mary's (CA)
 685  LA Pratt                  =  +1.31      242  |   +0.91  671 |   +0.40 1069 |   +6.27 1021 |  Northwestern
 686  Darrel Yepdo              =  +1.31      162  |   +1.39  367 |   -0.08 1683 |   +4.13 1183 |  Vermont
 687  Tajh Ariza                =  +1.31      102  |   +0.51 1043 |   +0.80  649 |  +11.91  630 |  Oregon
 688  Jake Ensminger            =  +1.31      272  |   +0.14 1454 |   +1.17  357 |   +7.93  907 |  Santa Clara
 689  Anton Bonke               =  +1.31       80  |   +0.75  824 |   +0.55  890 |  +20.25  230 |  Michigan St.
 690  Elzie Harrington          =  +1.30      232  |   +0.92  665 |   +0.38 1090 |   +9.65  784 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Josh Irving               =  +1.30      117  |   +0.05 1552 |   +1.25  313 |  +16.77  360 |  Texas A&M
 692  Justin Román              =  +1.30      140  |   +0.57  978 |   +0.73  707 |   +9.40  794 |  FIU
 693  Troy Plumtree             =  +1.30       66  |   +1.64  244 |   -0.34 2031 |   +6.50 1001 |  Cal Poly
 694  Kameron Foman             =  +1.30      172  |   +1.35  382 |   -0.05 1650 |   -3.37 1844 |  Chicago St.
 695  Jalen Haynes              =  +1.29      230  |   +1.04  577 |   +0.26 1252 |   +4.43 1157 |  Southern Ill.
 696  Elijah Price              =  +1.29      210  |   +0.69  877 |   +0.61  830 |   +9.46  790 |  Nevada
 697  M.J. Wardlow              =  +1.29       67  |   +0.84  742 |   +0.45 1009 |  +16.97  349 |  Lamar University
 698  Kamari Jones              =  +1.29       98  |   +0.20 1385 |   +1.09  411 |   +2.02 1359 |  LIU
 699  Chris Davis Jr            =  +1.29      220  |   +1.31  400 |   -0.03 1607 |   +9.72  775 |  South Fla.
 700  Kyran Tilley              =  +1.29      196  |   +0.25 1324 |   +1.03  457 |   +8.78  846 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Jamari McDowell           =  +1.29      164  |   +1.58  267 |   -0.30 1974 |  +12.11  618 |  Wake Forest
 702  Jean Aranguren            =  +1.28      166  |   +0.76  818 |   +0.53  924 |  +16.71  362 |  George Washington
 703  Dasonte Bowen             =  +1.28      232  |   +1.32  396 |   -0.04 1618 |  +10.42  737 |  Penn St.
 704  Kendall Campbell          =  +1.28      108  |   +0.46 1084 |   +0.82  625 |   +6.38 1008 |  ETSU
 705  Taylor Bol Bowen          =  +1.28      121  |   +0.88  702 |   +0.40 1070 |  +12.63  579 |  Oregon
 706  Tayshawn Comer            =  +1.28      158  |   +0.02 1582 |   +1.26  309 |   +9.70  777 |  Washington
 707  Nils Cooper               =  +1.28      149  |   -0.05 1667 |   +1.33  272 |   +2.96 1279 |  UC Irvine
 708  James Scott               =  +1.28      216  |   +1.48  326 |   -0.20 1847 |   +9.83  769 |  Georgia
 709  Josh Gatete               =  +1.28      119  |   +1.29  418 |   -0.01 1586 |   +6.24 1023 |  Air Force
 710  Davion Thompson           =  +1.28      178  |   +1.27  429 |   +0.01 1568 |  +12.54  585 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Rakim Chaney              =  +1.28      201  |   +0.57  980 |   +0.71  730 |   +6.37 1009 |  Valparaiso
 712  Sebastian Wilkins         =  +1.27      124  |   +0.37 1194 |   +0.91  553 |  +14.51  470 |  Duke
 713  Curtis Givens III         =  +1.27       75  |   +0.19 1409 |   +1.09  413 |  +15.54  411 |  Ohio St.
 714  Tyler Behrend             =  +1.27      113  |   +0.77  813 |   +0.51  949 |  +17.57  325 |  Grand Canyon
 715  Ernest Shelton            =  +1.27      193  |   +1.19  464 |   +0.08 1484 |  +14.89  449 |  Boston College
 716  Luke Jack                 =  +1.27       70  |   +0.35 1216 |   +0.92  546 |   +2.97 1273 |  Lipscomb
 717  RaSheed Jones             =  +1.27      114  |   +0.58  971 |   +0.69  752 |  +16.33  376 |  Rutgers
 718  Mervedi Miteo             =  +1.27       75  |   +0.97  630 |   +0.30 1204 |  +20.62  221 |  Rutgers
 719  Aleks Alston              =  +1.27      142  |   +0.45 1106 |   +0.82  628 |   +7.91  909 |  UAB
 720  Elliot Cadeau             =  +1.26      248  |   +0.54 1002 |   +0.72  717 |   +5.50 1080 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Wesley Yates III          =  +1.26       67  |   +0.73  840 |   +0.53  922 |  +23.18  151 |  Washington
 722  Trevon Carter-Givens      =  +1.26       88  |   -0.25 1893 |   +1.51  208 |  +17.43  330 |  Creighton
 723  Davion Hill               =  +1.26      155  |   +1.19  466 |   +0.07 1495 |  +12.66  576 |  San Diego
 724  Tahj Staveskie            =  +1.26      181  |   -0.12 1742 |   +1.38  253 |   +8.16  887 |  Akron
 725  Andrew Alekseyenko        =  +1.26      187  |   +0.13 1461 |   +1.12  386 |   +1.09 1442 |  Colgate
 726  Armandas Bancevicius      =  +1.26       98  |   +0.10 1496 |   +1.16  361 |   +9.37  797 |  UT Martin
 727  Chaz Watson               =  +1.26      152  |   +0.38 1182 |   +0.88  582 |   +7.30  943 |  Arkansas St.
 728  Ege Demir                 =  +1.25      108  |   +1.04  580 |   +0.22 1297 |   +9.31  800 |  Duquesne
 729  Tanner Hayhurst           =  +1.25      132  |   +0.42 1127 |   +0.83  619 |   +9.95  759 |  Western Mich.
 730  Jeremy Foumena            =  +1.25      111  |   +0.55  999 |   +0.70  735 |   +8.54  863 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Jaylen Washington         =  +1.25      139  |   +0.45 1100 |   +0.80  648 |  +10.57  723 |  Western Mich.
 732  Kaden House               =  +1.25      187  |   +0.86  724 |   +0.39 1078 |   +6.19 1029 |  Maryland
 733  Emmanuel Innocenti        =  +1.24       74  |   +1.18  474 |   +0.05 1510 |  +12.54  584 |  Arizona St.
 734  Makaih Williams           =  +1.24      144  |   +0.54 1007 |   +0.70  741 |  +14.61  464 |  Grand Canyon
 735  Caleb Williams            =  +1.23      183  |   +1.01  602 |   +0.22 1298 |  +12.58  582 |  Georgetown
 736  Elijah Parker             =  +1.23       84  |   +0.33 1240 |   +0.90  558 |   +6.69  980 |  Central Conn. St.
 737  Josh Reed                 =  +1.23      223  |   +0.85  740 |   +0.39 1086 |   +9.84  768 |  Penn St.
 738  Ahmere Carson             =  +1.23      149  |   +0.77  809 |   +0.46 1001 |   -2.95 1804 |  Green Bay
 739  Kayde Dotson              =  +1.23       78  |   +0.55  995 |   +0.68  762 |   +6.92  968 |  UC San Diego
 740  Parker Gerrits            =  +1.23      141  |   +0.20 1391 |   +1.03  461 |  +11.86  634 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Hunter Harding            =  +1.23      118  |   +1.62  257 |   -0.39 2088 |   +0.11 1523 |  Elon
 742  Austin Parks              =  +1.23      135  |   +0.30 1271 |   +0.93  538 |   +6.51  999 |  Toledo
 743  TJ Drain                  =  +1.22      110  |   +1.04  573 |   +0.18 1357 |   +7.95  903 |  Liberty
 744  Brayden Gross             =  +1.22      133  |   +1.71  223 |   -0.49 2206 |   +3.12 1257 |  NIU
 745  Chance Westry             =  +1.22      137  |   +0.43 1122 |   +0.79  658 |  +13.77  511 |  Xavier
 746  Ryan Hunt                 =  +1.22       97  |   +1.31  403 |   -0.09 1695 |  +18.14  306 |  TCU
 747  Nikola Dzepina            =  +1.22      171  |   +1.12  512 |   +0.10 1459 |   +8.99  832 |  Washington
 748  Sam Orme                  =  +1.22      107  |   +0.27 1299 |   +0.95  516 |  +21.34  201 |  Nebraska
 749  Kamden McGilveary         =  +1.22       63  |   +1.52  312 |   -0.30 1973 |   +1.62 1394 |  Ball St.
 750  Sekou Konneh              =  +1.22      135  |   +1.02  600 |   +0.20 1328 |  +13.41  537 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Kobi Pearson              =  +1.21       68  |   +0.87  712 |   +0.35 1137 |  +15.36  421 |  SFA
 752  Donovan Criss             =  +1.21      123  |   +0.34 1231 |   +0.88  581 |  +15.87  395 |  UTEP
 753  Billy White III           =  +1.21      162  |   +1.68  234 |   -0.47 2186 |  +10.93  693 |  SMU
 754  Damien Mayo Jr.           =  +1.21      213  |   +1.77  204 |   -0.56 2270 |   +4.95 1123 |  Southern Ill.
 755  Blake Ellwein             =  +1.21       63  |   +0.31 1261 |   +0.90  564 |  +15.14  433 |  South Dakota St.
 756  Caleb Embeya              =  +1.21      176  |   +1.17  482 |   +0.04 1527 |   +8.09  893 |  Towson
 757  Paulius Narvilas          =  +1.20      194  |   +0.82  762 |   +0.39 1088 |   +4.38 1161 |  VMI
 758  Angelo Ciaravino          =  +1.20      235  |   +0.58  963 |   +0.62  813 |   +6.28 1019 |  Northwestern
 759  Tylen Riley               =  +1.20      154  |   +0.28 1293 |   +0.93  539 |  +11.90  631 |  Cincinnati
 760  Darius Ratliff            =  +1.20      178  |   +1.03  586 |   +0.17 1377 |  +20.27  229 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Emmanuel Okorafor         =  +1.20       79  |   +0.56  986 |   +0.64  795 |  +11.78  636 |  Wichita St.
 762  Andrew Meadow             =  +1.20      160  |   +1.32  398 |   -0.12 1736 |   +9.37  798 |  Oregon
 763  Nate Pickens              =  +1.20      137  |   +0.51 1042 |   +0.69  748 |  +14.71  460 |  BYU
 764  Isaiah Johnson-Arigu      =  +1.20      208  |   +2.05  123 |   -0.85 2563 |   -0.44 1575 |  UNI
 765  Davion Hannah             =  +1.19       95  |   +0.12 1469 |   +1.07  429 |  +20.59  222 |  South Carolina
 766  Luca Vincini              =  +1.19      107  |   -0.02 1635 |   +1.21  332 |  +13.43  533 |  San Diego St.
 767  Sam Hughes                =  +1.19      230  |   +1.02  596 |   +0.17 1374 |   +5.12 1111 |  Boston U.
 768  Brewer Carruth            =  +1.19       91  |   -0.65 2325 |   +1.84  109 |   +6.59  991 |  Southern Miss.
 769  Mason Klabo               =  +1.19      148  |   +1.79  197 |   -0.60 2314 |   +2.11 1355 |  Illinois St.
 770  Aleksas Bieliauskas       =  +1.18      169  |   +0.15 1447 |   +1.03  454 |  +14.15  490 |  South Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Derwin Hodge              =  +1.18       78  |   +0.82  761 |   +0.36 1115 |   +6.78  974 |  South Carolina St.
 772  Jeremiah Jones            =  +1.18      107  |   +0.61  936 |   +0.57  868 |  +15.02  441 |  Lamar University
 773  Riccardo Greppi           =  +1.18      125  |   -0.26 1904 |   +1.44  231 |   -0.33 1564 |  Sam Houston
 774  Jaydon Young              =  +1.17      107  |   +0.10 1497 |   +1.08  424 |  +15.00  443 |  North Carolina
 775  Jelani Hamilton           =  +1.17       92  |   +1.54  290 |   -0.37 2069 |  +14.14  491 |  Fla. Atlantic
 776  Sir Issac Herron          =  +1.16       78  |   +0.62  929 |   +0.54  904 |   +8.33  873 |  Temple
 777  Aden Holloway             =  +1.16      173  |   +0.65  910 |   +0.51  942 |  +10.69  707 |  Alabama
 778  Jojo McIver               =  +1.16      142  |   -0.07 1695 |   +1.23  324 |   +5.71 1069 |  Colorado St.
 779  T.O. Barrett              =  +1.16      117  |   -0.77 2456 |   +1.92   96 |  +20.81  215 |  Vanderbilt
 780  Julien Gomez              =  +1.16       94  |   +0.55 1000 |   +0.61  824 |  +11.93  627 |  Western Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Jalen Vazquez             =  +1.16      187  |   +1.03  591 |   +0.13 1419 |   +3.10 1260 |  Lehigh
 782  Ven-Allen Lubin           =  +1.16      222  |   +0.52 1033 |   +0.64  796 |  +16.29  380 |  NC State
 783  Isaiah Watts              =  +1.15      168  |   +0.61  939 |   +0.54  906 |   +5.81 1062 |  UTSA
 784  Ryan Zan                  =  +1.15      197  |   -0.43 2092 |   +1.58  181 |   +3.62 1231 |  New Hampshire
 785  Billy Smith               =  +1.15      143  |   +1.12  516 |   +0.03 1534 |   +6.66  986 |  IU Indy
 786  Justin Begg               =  +1.15      172  |   +0.73  846 |   +0.42 1039 |   -2.44 1763 |  Sam Houston
 787  Noah Lewis                =  +1.15       96  |   +0.73  848 |   +0.42 1040 |  +14.07  495 |  Wright St.
 788  Martin Kalu               =  +1.15      111  |   +1.05  560 |   +0.09 1467 |   +8.31  876 |  Col. of Charleston
 789  Rueben Chinyelu           =  +1.14      184  |   +2.32   72 |   -1.17 2814 |  +10.59  720 |  Florida
 790  Parker Friedrichsen       =  +1.14       69  |   +0.34 1229 |   +0.81  642 |  +16.85  357 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Halvine Dzellat           =  +1.14      207  |   +0.60  951 |   +0.54  901 |  +10.10  753 |  Seattle U
 792  Money Williams            =  +1.14      161  |   +1.45  340 |   -0.31 1986 |  +12.13  616 |  Boston College
 793  Isaiah Lewis              =  +1.14       90  |   +0.12 1480 |   +1.02  466 |   -0.43 1574 |  A&M-Corpus Christi
 794  Luke Wilson               =  +1.14      156  |   +0.42 1136 |   +0.72  716 |  +10.22  746 |  Syracuse
 795  Garrett Johnson           =  +1.14      169  |   +1.43  345 |   -0.29 1962 |  +10.65  712 |  South Fla.
 796  Aginaldo Neto             =  +1.14      254  |   +0.93  653 |   +0.20 1327 |   +9.08  821 |  Boise St.
 797  Giannos Xanthopoulos      =  +1.13       78  |   -0.15 1777 |   +1.28  298 |   +6.94  965 |  New Hampshire
 798  Beckett Currie            =  +1.13      183  |   +0.58  968 |   +0.55  898 |   -0.25 1556 |  Lafayette
 799  Dax Hall                  =  +1.12      119  |   +2.05  124 |   -0.92 2624 |  +15.78  402 |  New Mexico
 800  Mekai Johnson             =  +1.12       79  |   +0.01 1598 |   +1.12  392 |  +12.52  586 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Bruno Alocen              =  +1.12      102  |   +0.20 1387 |   +0.92  542 |   +8.23  883 |  Valparaiso
 802  Jaylon Dean-Vines         =  +1.11       88  |   +0.47 1080 |   +0.65  785 |   +3.77 1219 |  McNeese
 803  Trevor Mullin             =  +1.11      249  |   +1.45  339 |   -0.34 2025 |   -1.81 1710 |  Yale
 804  Will Garlock              =  +1.11       99  |   +0.28 1287 |   +0.83  618 |  +13.74  515 |  Wisconsin
 805  KJ LaMonte                =  +1.11      149  |   +1.00  610 |   +0.11 1441 |   -1.81 1711 |  Mercer
 806  Carl Thompson III         =  +1.11      104  |   +0.83  751 |   +0.28 1232 |   +6.06 1038 |  Purdue Fort Wayne
 807  Dillon Tingler            =  +1.11      120  |   +0.58  966 |   +0.53  923 |   +5.70 1072 |  Drexel
 808  Orlando Lovejoy           =  +1.11      176  |   +0.76  817 |   +0.35 1136 |   -2.57 1779 |  Green Bay
 809  Barrington Hargress       =  +1.11      232  |   +0.32 1253 |   +0.79  657 |   +2.59 1306 |  Colorado
 810  Gregory Dunson Jr         =  +1.10       74  |   +0.64  918 |   +0.47  990 |  +10.73  705 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Ryan Burbach              =  +1.10       94  |   -0.10 1720 |   +1.20  342 |   +6.83  970 |  Cornell
 812  Jemai Lake                =  +1.10      100  |   +1.06  551 |   +0.04 1521 |  +21.06  206 |  Oregon St.
 813  Jimmie Williams           =  +1.10      137  |   +0.66  900 |   +0.44 1016 |  +11.38  665 |  Ohio St.
 814  Micah Robinson            =  +1.10      284  |   +1.58  270 |   -0.48 2196 |  +10.43  736 |  TCU
 815  Will Felton               =  +1.10      144  |   -0.44 2104 |   +1.54  197 |   +7.33  940 |  N.C. A&T
 816  Trey Pearson              =  +1.10       86  |   -0.03 1646 |   +1.13  383 |  +17.06  342 |  High Point
 817  Isaac Hawkins             =  +1.10      160  |   +1.04  576 |   +0.06 1508 |   +4.54 1151 |  Utah Valley
 818  Aidan Cammann             =  +1.10      119  |   +0.79  793 |   +0.31 1178 |  +13.01  558 |  Stanford
 819  Jaxon Kohler              =  +1.09      186  |   +1.51  315 |   -0.41 2109 |  +12.95  562 |  BYU
 820  Gavin Gores               =  +1.09      126  |   +0.23 1349 |   +0.86  592 |  +11.63  644 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Cade Norris               =  +1.09      170  |   +1.11  520 |   -0.02 1601 |   +3.77 1218 |  Samford
 822  Terrance Arceneaux        =  +1.08      123  |   +0.50 1048 |   +0.59  849 |  +17.61  323 |  George Washington
 823  David Tubek               =  +1.08      170  |   +0.72  857 |   +0.36 1117 |   -4.31 1911 |  USC Upstate
 824  Cole Franklin             =  +1.08      137  |   +0.86  716 |   +0.22 1305 |   +3.91 1211 |  North Texas
 825  Trey McKenney             =  +1.08      267  |   +2.06  120 |   -0.98 2686 |   +4.76 1131 |  Michigan
 826  Christian Jones           =  +1.08      147  |   +0.27 1301 |   +0.81  637 |  +15.48  414 |  Murray St.
 827  Eric Michaels             =  +1.08      144  |   +0.55  994 |   +0.53  925 |   +3.88 1213 |  American
 828  Miles Rubin               =  +1.08      186  |   +0.18 1424 |   +0.90  561 |  +11.61  646 |  Tennessee
 829  Cameron Lomax             =  +1.07       73  |   +1.05  567 |   +0.03 1541 |  +18.97  272 |  SMU
 830  Hayden Johns              =  +1.07      100  |   +0.29 1281 |   +0.78  663 |   +5.56 1079 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Tariq Francis             =  +1.07      185  |   +1.53  297 |   -0.46 2172 |  +12.36  596 |  Rutgers
 832  Gavin Doty                =  +1.07      188  |   +0.90  688 |   +0.17 1367 |  +12.29  603 |  Syracuse
 833  Michael Zanoni            =  +1.07      257  |   +0.85  728 |   +0.22 1304 |   +0.52 1485 |  Penn
 834  Luka Toews                =  +1.07      178  |   +0.31 1259 |   +0.75  694 |   +9.41  792 |  Furman
 835  Imanuel Zorgvol           =  +1.07       82  |   +0.23 1346 |   +0.84  606 |   +2.90 1285 |  Hofstra
 836  Jake Wahlin               =  +1.06      174  |   +0.77  811 |   +0.30 1202 |  +12.63  578 |  BYU
 837  Rolyns Aligbe             =  +1.05      132  |   -0.21 1851 |   +1.26  305 |  +13.37  540 |  Xavier
 838  Noah Meeusen              =  +1.05      162  |   +1.11  527 |   -0.05 1643 |  +11.80  635 |  DePaul
 839  Torey Alston              =  +1.05      180  |   +1.95  150 |   -0.90 2609 |   +6.65  987 |  VCU
 840  Jordan Pyke               =  +1.05      171  |   +0.80  786 |   +0.25 1258 |   +8.84  841 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Corneilous Williams       =  +1.05      112  |   +2.13  101 |   -1.08 2766 |   +7.49  931 |  Memphis
 842  Xavier Amos               =  +1.05       91  |   +0.06 1541 |   +0.99  488 |  +11.02  684 |  Loyola Chicago
 843  Derin Saran               =  +1.04      237  |   +1.96  149 |   -0.91 2619 |   +5.65 1075 |  Richmond
 844  Jamarion Davis-Fleming    =  +1.04       95  |   -0.62 2298 |   +1.66  159 |  +11.37  667 |  Alabama
 845  Grant Neal                =  +1.04      137  |   +0.43 1119 |   +0.61  833 |   -4.32 1913 |  Bellarmine
 846  Montana Wheeler           =  +1.04      112  |   +0.84  746 |   +0.20 1323 |   +5.74 1066 |  Kansas St.
 847  Jimmy Oladokun Jr.        =  +1.04      171  |   -0.36 2006 |   +1.40  247 |   +4.01 1192 |  Rice
 848  Jonovan Wilkinson         =  +1.04      166  |   +1.40  362 |   -0.36 2061 |   +5.97 1052 |  St. Thomas (MN)
 849  Ethan Kizer               =  +1.04       88  |   +0.36 1206 |   +0.68  765 |   +8.72  852 |  South Dakota
 850  Seydina N'Diaye           =  +1.03      133  |   +0.08 1518 |   +0.96  505 |   +8.04  899 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Gediminas Alisas          =  +1.03      121  |   +1.04  571 |   -0.01 1588 |   +7.80  914 |  SFA
 852  Dwayne Wimbley, Jr.       =  +1.03      157  |   -0.11 1733 |   +1.14  371 |   +8.22  884 |  Massachusetts
 853  Taj Au-Duke               =  +1.03      230  |   +0.41 1141 |   +0.62  817 |  +12.31  602 |  St. Bonaventure
 854  Austin Maurer             =  +1.03      174  |   -0.44 2097 |   +1.47  221 |   +7.60  923 |  Stanford
 855  Jaden Henley              =  +1.03      173  |   -0.30 1949 |   +1.33  269 |  +14.54  466 |  Grand Canyon
 856  Okku Federiko             =  +1.03      184  |   +0.16 1435 |   +0.87  589 |   +7.22  949 |  Northwestern
 857  Jake Davis                =  +1.03       76  |   -0.75 2439 |   +1.78  126 |   +3.15 1255 |  Cal Poly
 858  Michael Mora              =  +1.03      137  |   +1.07  544 |   -0.04 1626 |  +10.45  734 |  Wyoming
 859  Jack Karasinski           =  +1.02      154  |   +1.07  543 |   -0.04 1631 |   +6.98  960 |  Northwestern
 860  Jaidyn Coon               =  +1.02       73  |   +0.45 1095 |   +0.57  863 |  +25.54   98 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Brayden Young             =  +1.02      144  |   -0.68 2357 |   +1.70  145 |   -1.38 1664 |  Northeastern
 862  Josiah Parker             =  +1.02      141  |   +0.89  697 |   +0.13 1424 |  +10.31  744 |  Georgetown
 863  Arne Osojnik              =  +1.01       75  |   -0.19 1822 |   +1.20  339 |   +2.18 1349 |  Northwestern St.
 864  Melakih Cunningham        =  +1.01       83  |   +0.87  713 |   +0.15 1402 |   +9.93  760 |  Missouri St.
 865  Alonzo Dodd               =  +1.01      192  |   +1.28  421 |   -0.27 1937 |   -3.39 1845 |  East Texas A&M
 866  Vice Zanki                =  +1.01       89  |   +0.80  782 |   +0.21 1317 |   +4.42 1158 |  La Salle
 867  Michael Phillips II       =  +1.01       85  |   +0.26 1319 |   +0.75  695 |  +17.92  314 |  Marquette
 868  Dai Dai Ames              =  +1.01      174  |   +0.48 1059 |   +0.52  934 |   +9.89  763 |  Tennessee
 869  Dylan Benner              =  +1.01      134  |   +0.08 1519 |   +0.93  530 |   +2.15 1352 |  Army West Point
 870  Frankquon Sherman         =  +1.01      150  |   +0.25 1333 |   +0.76  687 |  +11.47  659 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Kyle Evans                =  +1.00      138  |   +0.03 1580 |   +0.98  498 |  +16.13  385 |  NC State
 872  Alex Dickeson             =  +1.00      195  |   +0.59  956 |   +0.41 1058 |   +4.10 1185 |  Colorado
 873  Jayson Petty              =  +1.00      138  |   +0.10 1490 |   +0.90  565 |   -0.27 1558 |  Central Mich.
 874  Martin Carrere            =  +1.00       88  |   +0.64  916 |   +0.36 1119 |  +22.26  173 |  Virginia
 875  Lazar Djokovic            =  +1.00      203  |   +0.33 1237 |   +0.67  771 |   +6.28 1018 |  VCU
 876  Cedric Taylor III         =  +0.99      200  |   -0.06 1677 |   +1.05  445 |   +3.60 1232 |  Howard
 877  Karim Rtail               =  +0.99      111  |   +1.74  211 |   -0.75 2462 |   +5.03 1120 |  Campbell
 878  Kayvaun Mulready          =  +0.99      249  |   +1.53  296 |   -0.54 2260 |   +9.66  782 |  Georgetown
 879  George Natsvlishvili      =  +0.99      102  |   +0.25 1329 |   +0.74  703 |   +5.96 1053 |  Winthrop
 880  Bubz Alvarez              =  +0.99       96  |   -0.46 2129 |   +1.45  229 |  +11.36  668 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Braden Pierce             =  +0.98      104  |   -0.20 1837 |   +1.18  349 |   +9.22  808 |  Col. of Charleston
 882  Caleb Foster              =  +0.98      164  |   +0.47 1076 |   +0.51  940 |   +9.71  776 |  Duke
 883  Eric Chatfield Jr         =  +0.98       77  |   +0.75  830 |   +0.23 1286 |   -0.46 1577 |  Bryant
 884  Efeosa Oliogu-Elabor      =  +0.98      173  |   -0.10 1721 |   +1.07  425 |  +16.16  384 |  George Mason
 885  Jeremy Clayville          =  +0.98       60  |   +0.53 1023 |   +0.44 1013 |   +0.59 1477 |  Le Moyne
 886  Josh Omojafo              =  +0.97      142  |   +0.97  626 |   +0.00 1577 |  +10.96  689 |  South Fla.
 887  Abou Magassa              =  +0.97      127  |   +1.05  561 |   -0.08 1680 |   -0.76 1607 |  UNC Asheville
 888  Tristan Beckford          =  +0.96      172  |   +1.53  303 |   -0.56 2275 |   +5.27 1094 |  Bowling Green
 889  Ben Bradford              =  +0.96      165  |   +0.67  890 |   +0.29 1216 |   +6.51 1000 |  Col. of Charleston
 890  Amon Dörries              =  +0.96      202  |   +2.16   93 |   -1.20 2829 |   +6.05 1041 |  Richmond


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Thomas Allard             =  +0.96      219  |   +1.07  547 |   -0.11 1721 |  +10.55  725 |  Penn St.
 892  Michael Madueme           =  +0.96      139  |   -0.78 2475 |   +1.74  135 |  +12.47  588 |  Columbia
 893  Khaman Maker              =  +0.96      126  |   -0.28 1930 |   +1.24  319 |  +10.74  704 |  Marshall
 894  Acen Jimenez              =  +0.95       82  |   +0.60  948 |   +0.35 1132 |   +9.32  799 |  Dartmouth
 895  Jalen Pitre               =  +0.95       86  |   +0.38 1184 |   +0.57  862 |   -0.96 1622 |  Buffalo
 896  Jay Tyler                 =  +0.95      153  |   +0.19 1408 |   +0.76  686 |   +6.54  998 |  Louisiana Tech
 897  Kole Williams             =  +0.95       71  |   +1.19  465 |   -0.25 1896 |   +0.38 1503 |  Le Moyne
 898  Victor Okojie             =  +0.95      218  |   +0.24 1337 |   +0.71  727 |   +6.06 1037 |  UMass Lowell
 899  Jaden Toombs              =  +0.94      205  |   +0.97  629 |   -0.03 1612 |  +12.43  591 |  SMU
 900  Timoty van der Knaap      =  +0.93      133  |   -1.05 2685 |   +1.98   81 |   +1.67 1388 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Justin Nordin             =  +0.93      100  |   +0.12 1479 |   +0.82  630 |   -2.00 1723 |  Navy
 902  Luke Moore                =  +0.93      170  |   +0.21 1364 |   +0.72  719 |   -0.99 1626 |  Central Ark.
 903  Ty'Reek Coleman           =  +0.93       96  |   +0.87  715 |   +0.07 1498 |  +23.95  134 |  Iowa
 904  CJ Jones                  =  +0.92      194  |   -0.14 1767 |   +1.07  432 |   +8.68  855 |  Pacific
 905  Duke Brennan              =  +0.92       73  |   +0.47 1071 |   +0.44 1018 |  +21.10  204 |  Oklahoma
 906  Nolan Groves              =  +0.91      137  |   -1.44 2913 |   +2.35   33 |  +14.75  457 |  Minnesota
 907  Koren Johnson             =  +0.91       86  |   +0.10 1489 |   +0.81  640 |   +3.21 1253 |  Portland St.
 908  Josh Bowman               =  +0.91       87  |   +1.25  433 |   -0.34 2026 |   +9.95  758 |  Chattanooga
 909  Dallas Gardner            =  +0.91      303  |   +0.61  937 |   +0.30 1198 |   +0.72 1465 |  Ga. Southern
 910  Buddy Hammer Jr.          =  +0.91      109  |   -0.03 1642 |   +0.94  528 |   +8.79  844 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Tom House                 =  +0.90      217  |   +0.86  725 |   +0.05 1514 |   +8.28  879 |  Furman
 912  Marcus Johnson            =  +0.90      163  |   +0.61  934 |   +0.29 1217 |  +11.69  641 |  South Carolina
 913  Alex Steen                =  +0.90      116  |   +0.87  709 |   +0.03 1536 |  +19.31  263 |  Florida St.
 914  Davis Fogle               =  +0.90      236  |   +0.73  844 |   +0.18 1365 |   +7.74  917 |  Gonzaga
 915  Boden Kapke               =  +0.90      120  |   +0.75  829 |   +0.15 1395 |  +19.24  266 |  Nebraska
 916  Adriel Nyorha             =  +0.90      239  |   +0.80  776 |   +0.10 1461 |   +7.99  902 |  Pacific
 917  Brenen Lorient            =  +0.90      163  |   +1.54  287 |   -0.64 2358 |  +10.15  749 |  West Virginia
 918  Alex Lloyd                =  +0.90       66  |   +0.85  731 |   +0.05 1515 |  +18.37  294 |  Florida
 919  Bryce Ruglass Dortch      =  +0.90       96  |   +0.05 1557 |   +0.85  599 |  +14.72  459 |  Notre Dame
 920  Deron Rippey Jr.          =  +0.90       97  |   -0.57 2227 |   +1.46  224 |  +13.72  516 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Keyshuan Tillery          =  +0.89      225  |   +0.58  967 |   +0.31 1176 |   +5.29 1092 |  Charlotte
 922  Khaafiq Myers             =  +0.89      234  |   +0.32 1250 |   +0.57  865 |   +6.81  972 |  Saint Joseph's
 923  Chandler Jackson          =  +0.88      138  |   +0.85  734 |   +0.03 1537 |   -7.52 2149 |  Milwaukee
 924  Torian Lee                =  +0.88       64  |   +0.10 1498 |   +0.78  667 |   +5.02 1121 |  UC Irvine
 925  Justin Kirby              =  +0.87      145  |   +0.15 1448 |   +0.73  713 |  +10.62  716 |  Miami (OH)
 926  Reese Miller              =  +0.87      194  |   -0.27 1919 |   +1.15  368 |  +11.74  637 |  UTEP
 927  Bryce Heard               =  +0.87      179  |   -0.13 1755 |   +1.00  479 |   +8.72  851 |  Wichita St.
 928  Xavier McKinney           =  +0.87       91  |   +1.09  531 |   -0.22 1867 |   +1.64 1390 |  Cleveland St.
 929  Mier Panoam               =  +0.87      221  |   +0.96  639 |   -0.09 1688 |   +4.84 1126 |  UT Arlington
 930  Logan Imes                =  +0.87      172  |   -0.03 1654 |   +0.90  556 |  +10.95  690 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Isaiah Henry              =  +0.87      195  |   +0.91  675 |   -0.04 1627 |   -4.32 1912 |  Queens (NC)
 932  Jaylen Lawal              =  +0.86      166  |   +0.17 1429 |   +0.69  746 |   +4.82 1128 |  Tulsa
 933  Reece Davidson            =  +0.86       60  |   +0.29 1278 |   +0.57  864 |   +9.80  771 |  Liberty
 934  Mouhamed Sylla            =  +0.86      127  |   +0.67  895 |   +0.19 1335 |  +10.15  750 |  West Virginia
 935  Christopher Kirkpatrick   =  +0.86      194  |   +0.47 1068 |   +0.39 1089 |   +3.41 1244 |  Princeton
 936  Javan Simmons             =  +0.86      175  |   +0.72  855 |   +0.14 1412 |   +4.84 1127 |  Ohio
 937  Sean Jones                =  +0.86      239  |   -0.14 1766 |   +1.00  482 |   +0.51 1488 |  Toledo
 938  Isaiah Sutherland         =  +0.86      117  |   +1.05  564 |   -0.19 1832 |   -2.88 1801 |  Green Bay
 939  Todd Brogna               =  +0.85      157  |   +0.34 1221 |   +0.51  945 |   -0.75 1604 |  Merrimack
 940  Ali Assran                =  +0.85       72  |   +0.06 1543 |   +0.80  654 |   +0.18 1520 |  Cal Poly


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Blake Forrest             =  +0.85      135  |   +0.33 1244 |   +0.53  930 |   +1.02 1448 |  Colgate
 942  LaDricus Pittman          =  +0.85      183  |   +0.96  638 |   -0.11 1723 |   +2.48 1322 |  Drexel
 943  Drae Vasser               =  +0.85       80  |   +0.45 1093 |   +0.39 1076 |   +3.97 1200 |  Eastern Ky.
 944  Cobi Campbell             =  +0.85       88  |   +1.53  298 |   -0.68 2398 |   +6.36 1010 |  Liberty
 945  Braydon Hawthorne         =  +0.85      105  |   +0.96  642 |   -0.11 1724 |   +7.88  911 |  Kentucky
 946  Cal Liston                =  +0.84       95  |   +0.38 1178 |   +0.46  997 |   +5.98 1049 |  VMI
 947  Matthieu Biembongo        =  +0.84       88  |   -1.15 2761 |   +2.00   78 |   +2.05 1357 |  Western Ill.
 948  Jackson Sheffield         =  +0.84       62  |   -0.31 1959 |   +1.15  364 |  +25.29  102 |  Vanderbilt
 949  Jeremy Elyzee             =  +0.84      202  |   +1.62  255 |   -0.78 2494 |   +5.22 1102 |  UAB
 950  Cameron Jackson           =  +0.84      109  |   +1.17  479 |   -0.33 2012 |   +1.78 1379 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Chase Martin              =  +0.84      133  |   -0.06 1682 |   +0.90  560 |   +1.89 1373 |  Oral Roberts
 952  Max Green                 =  +0.84      146  |   +0.29 1283 |   +0.55  894 |   +6.24 1022 |  Col. of Charleston
 953  Jack Benter               =  +0.83      184  |   +1.03  585 |   -0.20 1836 |   +9.82  770 |  Purdue
 954  Camden Heide              =  +0.83      171  |   +0.66  898 |   +0.17 1373 |  +11.48  655 |  South Carolina
 955  Mike James                =  +0.83      215  |   -0.47 2134 |   +1.30  283 |   +9.30  801 |  South Fla.
 956  Jaxson Thompson           =  +0.83      200  |   +0.80  778 |   +0.03 1542 |   +2.96 1277 |  Rice
 957  Denton Forsythe           =  +0.83       76  |   +0.18 1420 |   +0.65  777 |  +10.13  751 |  Tulsa
 958  Gavin Ripp                =  +0.83      201  |   +0.60  950 |   +0.23 1291 |   +8.32  874 |  Pacific
 959  Caleb Sanders             =  +0.82      204  |   +1.79  194 |   -0.97 2679 |   +5.48 1082 |  Tennessee Tech
 960  Elmarko Jackson           =  +0.82      249  |   +1.33  391 |   -0.50 2218 |   +8.87  839 |  Georgetown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Nick Allen                =  +0.82       64  |   +0.67  891 |   +0.15 1399 |   +5.42 1087 |  Illinois St.
 962  Dylan James               =  +0.82      159  |   -1.00 2645 |   +1.82  116 |  +17.29  335 |  George Washington
 963  Gabriel Landeira          =  +0.82      106  |   +0.54 1013 |   +0.28 1223 |  +12.62  580 |  Georgetown
 964  Kruz McClure              =  +0.82      155  |   -0.62 2295 |   +1.44  230 |  +13.15  554 |  DePaul
 965  Isaiah Sy                 =  +0.82      168  |   -0.82 2513 |   +1.63  166 |   +9.04  826 |  San Diego St.
 966  Carter Bjerke             =  +0.82      252  |   +1.02  592 |   -0.21 1855 |   +4.03 1190 |  St. Thomas (MN)
 967  Amadou Doumbia            =  +0.82      127  |   +0.21 1373 |   +0.61  827 |   +6.05 1042 |  Arkansas St.
 968  Luke Rasmussen            =  +0.81      174  |   -0.06 1688 |   +0.87  586 |   +5.73 1067 |  Marshall
 969  Jay Rodgers               =  +0.81       80  |   +0.12 1473 |   +0.69  757 |  +12.66  577 |  Penn St.
 970  BJ Ranson                 =  +0.81      224  |   -0.10 1719 |   +0.90  559 |   +6.78  973 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Jean Lafleur              =  +0.81       71  |   +0.11 1488 |   +0.70  736 |   -9.56 2320 |  ULM
 972  Kalu Anya                 =  +0.81      113  |   +0.39 1167 |   +0.42 1047 |  +15.56  410 |  Virginia
 973  Karl Poom                 =  +0.81      112  |   +1.13  504 |   -0.32 2003 |   +0.00 1533 |  North Dakota St.
 974  Tre Holloman              =  +0.80      137  |   +1.11  519 |   -0.31 1988 |  +13.50  530 |  Grand Canyon
 975  Zach Clemence             =  +0.80      170  |   +1.24  442 |   -0.43 2135 |  +10.77  702 |  Texas A&M
 976  Elliot Tulip              =  +0.80       67  |   +0.78  801 |   +0.02 1551 |   +5.27 1095 |  Southern Miss.
 977  Jefferson McLamb          =  +0.80      151  |   -0.17 1798 |   +0.97  502 |   -1.59 1683 |  Charleston So.
 978  Kanaan Carlyle            =  +0.80      192  |   +0.93  661 |   -0.13 1753 |   +5.38 1088 |  Fla. Atlantic
 979  Vernon Collins Jr.        =  +0.80       81  |   +0.19 1405 |   +0.61  825 |   +1.47 1410 |  UNC Greensboro
 980  B.J. Edwards              =  +0.79      192  |   +0.93  656 |   -0.14 1767 |   +8.48  869 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Desmond Kent Jr.          =  +0.79      107  |   +0.68  883 |   +0.11 1443 |   -5.44 1992 |  A&M-Corpus Christi
 982  Jason Fontenet II         =  +0.79      187  |   +0.18 1413 |   +0.61  834 |  +14.33  480 |  Rhode Island
 983  Skyy Clark                =  +0.79      267  |   +0.85  732 |   -0.06 1654 |  +15.96  391 |  LSU
 984  Brandon Lee               =  +0.79      149  |   +1.03  587 |   -0.24 1890 |   +8.00  901 |  James Madison
 985  Ben Oosterbaan            =  +0.79      194  |   -0.32 1974 |   +1.11  401 |   +8.22  885 |  San Francisco
 986  Andrija Vukovic           =  +0.79       74  |   +1.15  488 |   -0.37 2066 |  +19.32  261 |  George Washington
 987  Isaac Davis               =  +0.79      166  |   +0.85  739 |   -0.06 1658 |   +3.42 1242 |  Utah Valley
 988  Kendrick De Luna          =  +0.79       77  |   -0.01 1617 |   +0.79  655 |   +4.73 1136 |  Cal St. Fullerton
 989  Dominykas Daubaris        =  +0.78       81  |   +0.37 1192 |   +0.41 1056 |  +15.43  418 |  California
 990  Daniel Jacobsen           =  +0.78      209  |   +0.98  617 |   -0.20 1842 |   +8.92  838 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Sean Logan                =  +0.78      215  |   -0.85 2543 |   +1.63  168 |   +7.08  957 |  Saint Joseph's
 992  Jackson Holt              =  +0.78       96  |   -0.54 2193 |   +1.32  279 |   -0.40 1569 |  Eastern Ky.
 993  Filip Petkovski           =  +0.78      155  |   +0.78  797 |   -0.00 1580 |   +4.30 1166 |  UT Martin
 994  Amare Bynum               =  +0.78      221  |   +1.22  451 |   -0.44 2149 |   +7.00  959 |  Ohio St.
 995  Ayden Johnson             =  +0.78      147  |   +0.50 1047 |   +0.28 1231 |   -0.63 1596 |  Merrimack
 996  Caden Symons              =  +0.77      168  |   +0.21 1370 |   +0.56  875 |   -0.45 1576 |  Evansville
 997  Chris Riddle              =  +0.77       91  |   +0.91  674 |   -0.14 1758 |   +1.19 1432 |  Toledo
 998  Zaide Lowery              =  +0.77       69  |   -0.36 2012 |   +1.14  375 |  +11.60  647 |  Dayton
 999  Jayden Tyler              =  +0.77      102  |   +0.22 1360 |   +0.55  892 |   +0.00 1534 |  Youngstown St.
1000  Antione West              =  +0.77      194  |   +0.72  860 |   +0.05 1513 |   +8.86  840 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Brandon Garrison          =  +0.77      158  |   +1.56  278 |   -0.79 2502 |  +11.14  678 |  Alabama
1002  Jack Janicki              =  +0.77      104  |   +0.48 1058 |   +0.28 1222 |  +13.55  524 |  Wisconsin
1003  Leon Bond III             =  +0.77       65  |   -0.21 1850 |   +0.97  500 |   +7.47  933 |  Iowa St.
1004  Iyran Francis Jr.         =  +0.76      137  |   +0.75  823 |   +0.01 1562 |   +8.67  856 |  Louisiana Tech
1005  Terry McMorris            =  +0.76      121  |   +0.48 1057 |   +0.28 1227 |  +10.48  732 |  San Diego
1006  Max Weisbrod              =  +0.76      242  |   +2.74   36 |   -1.98 3080 |   +1.58 1397 |  NIU
1007  Carlos Medlock Jr.        =  +0.76       87  |   +0.63  920 |   +0.13 1422 |  +15.33  424 |  Michigan St.
1008  Panagiotis Pagonis        =  +0.76      191  |   +0.51 1039 |   +0.25 1266 |   +1.55 1401 |  Drexel
1009  Tyler Doyle               =  +0.75      266  |   +0.89  692 |   -0.14 1764 |   -8.01 2181 |  Bellarmine
1010  Blake Nettles             =  +0.75       90  |   +0.22 1350 |   +0.53  926 |   -5.77 2017 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Federico Grani            =  +0.75       71  |   +0.21 1374 |   +0.54  905 |  +19.06  270 |  New Mexico
1012  Jameel Morris             =  +0.75      121  |   +0.22 1357 |   +0.53  917 |   -7.59 2154 |  Bethune-Cookman
1013  Damarien Yates            =  +0.74       76  |   -0.01 1624 |   +0.76  692 |   -1.59 1681 |  North Ala.
1014  Deshaun Jackson Jr.       =  +0.74      157  |   +0.28 1284 |   +0.46 1002 |   -0.96 1621 |  South Carolina St.
1015  AJ Levine                 =  +0.74       78  |   -0.11 1735 |   +0.86  595 |   +4.09 1186 |  Penn
1016  Jaylin Stewart            =  +0.74       82  |   +0.93  660 |   -0.19 1820 |   +4.71 1138 |  SMU
1017  Brant Byers               =  +0.74      171  |   -0.24 1882 |   +0.98  496 |   +8.03  900 |  Penn St.
1018  Tristan Hankins           =  +0.74      223  |   +0.72  852 |   +0.01 1557 |   +4.35 1163 |  UT Arlington
1019  Clyde Walters             =  +0.74       91  |   -0.04 1659 |   +0.78  669 |  +12.28  604 |  Providence
1020  Aidan Rice                =  +0.74      112  |   +0.25 1328 |   +0.49  961 |   +1.76 1380 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Curtis Williams Jr.       =  +0.73      183  |   -0.09 1710 |   +0.82  624 |  +10.50  730 |  High Point
1022  Trap Johnson              =  +0.73      211  |   -0.24 1877 |   +0.97  501 |   +2.07 1356 |  VMI
1023  Makhan Diouf              =  +0.73      111  |   -0.53 2192 |   +1.27  303 |   -3.57 1860 |  Lindenwood
1024  Mohammad Habhab           =  +0.73      148  |   +0.34 1232 |   +0.40 1073 |   +5.14 1107 |  Eastern Mich.
1025  Zach Halligan             =  +0.73      130  |   -0.27 1914 |   +1.00  483 |   +7.71  918 |  Akron
1026  Jackson Hicke             =  +0.73      267  |   -0.56 2224 |   +1.29  291 |   +1.52 1405 |  Princeton
1027  Dominykas Pleta           =  +0.72      135  |   +0.21 1365 |   +0.51  946 |   +9.14  817 |  Iowa St.
1028  Christian King            =  +0.72      145  |   +1.00  608 |   -0.28 1944 |   +2.03 1358 |  Montana St.
1029  DeShawn Harris-Smith      =  +0.72      200  |   +0.31 1262 |   +0.41 1060 |   -2.98 1809 |  Delaware
1030  Noah Taitz                =  +0.72      109  |   -0.10 1717 |   +0.82  632 |   -6.23 2055 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  James Brown               =  +0.72      162  |   +0.55  991 |   +0.17 1383 |   +3.31 1250 |  Howard
1032  Musa Sagnia               =  +0.72       71  |   +0.23 1339 |   +0.49  962 |  +17.61  322 |  Virginia Tech
1033  Zander Carter             =  +0.72      253  |   +0.79  788 |   -0.08 1675 |   +2.49 1318 |  Liberty
1034  Ernas Valauskas           =  +0.71       79  |   +0.32 1247 |   +0.39 1080 |   +8.12  891 |  Dartmouth
1035  Phat Phat Brooks          =  +0.71      178  |   +1.19  469 |   -0.48 2194 |   -2.05 1728 |  Central Mich.
1036  Samuel Hincapie           =  +0.71      195  |   +0.53 1022 |   +0.18 1360 |   +1.71 1384 |  North Dakota
1037  Antoine Lorick III        =  +0.71      143  |   +0.07 1530 |   +0.64  787 |   -2.57 1780 |  Buffalo
1038  Jaden Brown               =  +0.71       85  |   -0.42 2072 |   +1.13  384 |   +6.01 1046 |  Fairfield
1039  Maxim Logue               =  +0.71       84  |   -0.31 1965 |   +1.02  467 |   +6.09 1034 |  Memphis
1040  LJ Hackman                =  +0.71      145  |   +0.77  807 |   -0.07 1666 |   -0.55 1587 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  CHRIS.JONES               =  +0.70       71  |   +0.04 1566 |   +0.66  775 |  +11.49  654 |  Georgia St.
1042  Amaree Abram              =  +0.70      180  |   -0.12 1747 |   +0.82  623 |   +1.58 1396 |  Drexel
1043  Dean Hogans               =  +0.70       94  |   +0.39 1159 |   +0.31 1186 |   +3.40 1246 |  American
1044  Antoine Hurns             =  +0.70       77  |   -0.57 2228 |   +1.27  302 |  +11.26  672 |  N.C. A&T
1045  Fabian Flores             =  +0.70      125  |   -1.16 2767 |   +1.86  102 |  +13.43  535 |  DePaul
1046  Augusto Cassia            =  +0.70      150  |   -0.97 2620 |   +1.67  158 |  +11.97  624 |  UTEP
1047  Bo Ogden                  =  +0.70       97  |   +0.35 1212 |   +0.34 1140 |  +21.57  192 |  Texas
1048  Elijah Moore              =  +0.69      133  |   +0.70  873 |   -0.01 1589 |   -0.06 1546 |  McNeese
1049  Maruan Cicic              =  +0.69       71  |   +1.51  313 |   -0.82 2538 |   -2.51 1775 |  Green Bay
1050  Terrence Brown            =  +0.69      192  |   +0.12 1470 |   +0.57  869 |   +8.09  894 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Vincent Neugebauer        =  +0.69      147  |   -0.03 1644 |   +0.72  721 |   +3.52 1237 |  Belmont
1052  TJ Burch                  =  +0.69      140  |   -0.15 1774 |   +0.83  609 |   +4.00 1194 |  Utah
1053  Jason Clarke Jr.          =  +0.68      104  |   +0.74  837 |   -0.05 1649 |   +6.82  971 |  IU Indy
1054  Jaden Matingou            =  +0.68      109  |   -0.13 1753 |   +0.81  634 |   +5.12 1109 |  Hawaii
1055  Teagan Moore              =  +0.68      176  |   +0.06 1550 |   +0.63  804 |   -0.65 1599 |  Western Ky.
1056  Greg Jones                =  +0.68      165  |   +0.16 1437 |   +0.52  932 |   +1.49 1407 |  American
1057  Eetu Heinonen             =  +0.68       65  |   -0.24 1881 |   +0.92  543 |  +14.88  451 |  Davidson
1058  Conrad Luczynski          =  +0.68      131  |   +0.44 1110 |   +0.24 1279 |   -2.27 1748 |  Central Mich.
1059  Isaiah Barganier          =  +0.68       78  |   -0.04 1655 |   +0.71  725 |   -7.15 2113 |  Alabama St.
1060  Kyrone Alexander          =  +0.68      249  |   -0.16 1795 |   +0.84  604 |   +3.57 1234 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Oscar Goodman             =  +0.67       65  |   +0.42 1132 |   +0.25 1257 |  +12.61  581 |  Michigan
1062  Ofri Naveh                =  +0.67      208  |   +0.53 1024 |   +0.14 1409 |   +2.19 1348 |  Middle Tenn.
1063  Mert Kocagozoglu          =  +0.67       64  |   +1.08  537 |   -0.41 2108 |   -1.10 1631 |  Bucknell
1064  Marqui Worthy             =  +0.67      163  |   +1.12  513 |   -0.45 2158 |   +9.38  796 |  San Diego
1065  Oliver Kanden             =  +0.67       98  |   +1.72  221 |   -1.05 2741 |   +3.00 1270 |  Pepperdine
1066  Mekhi Lowery              =  +0.67      152  |   -0.02 1626 |   +0.68  759 |   +4.76 1133 |  UIC
1067  Jeremiah Davis            =  +0.67      158  |   +1.67  238 |   -1.01 2704 |   -0.47 1578 |  Montana St.
1068  Chandler Watts            =  +0.66       96  |   +0.06 1546 |   +0.61  829 |   +0.53 1484 |  Southern Miss.
1069  London Praytor            =  +0.66       85  |   -0.06 1687 |   +0.73  714 |   +1.38 1414 |  Montana St.
1070  Parker Jones              =  +0.66      166  |   +0.78  798 |   -0.12 1733 |   -0.58 1589 |  Colgate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Chuck Bailey III          =  +0.66      144  |   +0.58  972 |   +0.09 1476 |   -0.36 1566 |  Delaware
1072  Tahaad Pettiford          =  +0.66      176  |   +0.97  634 |   -0.31 1984 |   +6.08 1036 |  Auburn
1073  Matt Able                 =  +0.66      182  |   +1.20  463 |   -0.54 2256 |   +8.08  896 |  North Carolina
1074  Tamiel Green              =  +0.66      109  |   +0.89  695 |   -0.23 1885 |   -4.05 1895 |  Northern Ariz.
1075  Alliou Fall               =  +0.66      126  |   -0.77 2459 |   +1.42  235 |   +5.13 1108 |  Iona
1076  Sheridan Sharp            =  +0.66      174  |   -0.77 2457 |   +1.42  237 |   -3.69 1871 |  Nicholls
1077  Cade Phillips             =  +0.66       65  |   -0.16 1793 |   +0.82  627 |  +26.38   87 |  Texas A&M
1078  Malik Reneau              =  +0.65      147  |   +0.60  953 |   +0.06 1507 |  +13.74  514 |  Miami (FL)
1079  Baron Walker              =  +0.65       61  |   +0.17 1431 |   +0.48  965 |  +13.20  552 |  Butler
1080  Dennis Parker, Jr.        =  +0.65      110  |   +1.43  346 |   -0.78 2492 |   +9.20  810 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Junior County             =  +0.65       97  |   +0.62  930 |   +0.03 1538 |  +10.43  735 |  UConn
1082  Ethan Sabec               =  +0.65       78  |   -0.05 1668 |   +0.70  738 |   +6.14 1031 |  Princeton
1083  Lazerek Houston           =  +0.65      200  |   +1.41  359 |   -0.76 2471 |   +1.38 1415 |  Washington St.
1084  Christian Reeves          =  +0.65       83  |   +1.18  472 |   -0.54 2253 |  +15.06  438 |  Kansas
1085  Armon Almuttar            =  +0.65       76  |   +0.09 1507 |   +0.56  876 |   -2.62 1784 |  Northwestern St.
1086  Jovan Milicevic           =  +0.64      201  |   -0.45 2107 |   +1.09  412 |   +8.95  835 |  Xavier
1087  Trent Perry               =  +0.64       94  |   +1.64  246 |   -1.00 2700 |  +10.77  703 |  Kansas
1088  Brock Mendoza             =  +0.64       84  |   +0.52 1032 |   +0.12 1433 |   +1.11 1438 |  Central Mich.
1089  Kobi Williams             =  +0.64      152  |   +0.93  655 |   -0.30 1967 |   +3.98 1199 |  Tulsa
1090  DaKari Spear              =  +0.64      104  |   -1.45 2922 |   +2.09   61 |  +18.71  280 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Marcis Ponder             =  +0.64      136  |   +0.32 1249 |   +0.32 1172 |  +18.27  299 |  Florida St.
1092  Spencer Ahrens            =  +0.64      235  |   +1.54  288 |   -0.91 2613 |   +7.93  906 |  Boise St.
1093  Chike Ndefo               =  +0.63      113  |   -1.91 3066 |   +2.54   22 |   +8.43  871 |  Towson
1094  Alex Zakheim              =  +0.63       94  |   +0.96  637 |   -0.33 2010 |   +6.58  994 |  Boston U.
1095  Jasai Miles               =  +0.63      226  |   +0.36 1200 |   +0.26 1245 |   +5.10 1114 |  LMU (CA)
1096  Semaj Stampley            =  +0.63      104  |   +1.52  310 |   -0.89 2597 |   +6.59  992 |  South Dakota St.
1097  Terrence Hill Jr.         =  +0.63      206  |   -0.95 2600 |   +1.58  184 |   +9.67  780 |  Tennessee
1098  Jayden Pretty             =  +0.63       93  |   -0.05 1672 |   +0.68  761 |   +0.43 1495 |  South Carolina St.
1099  Isaiah Brown              =  +0.63      101  |   +0.64  917 |   -0.01 1591 |   +9.08  822 |  Florida
1100  Siebe Ledegen             =  +0.62      163  |   +1.04  575 |   -0.42 2111 |   +5.50 1081 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Jaden Steppe              =  +0.62      127  |   +0.38 1179 |   +0.24 1276 |   +1.03 1445 |  Montana St.
1102  Adrian Shackleton         =  +0.62      133  |   +0.08 1513 |   +0.54  910 |   -1.37 1660 |  Tarleton St.
1103  Precious Idiaru           =  +0.62      123  |   +0.91  677 |   -0.29 1956 |   +3.48 1239 |  IU Indy
1104  Jevon Hill                =  +0.62      153  |   +1.09  533 |   -0.47 2190 |   +9.54  788 |  San Diego
1105  Jalyn Collingwood         =  +0.62       90  |   +0.33 1245 |   +0.29 1213 |   +9.00  830 |  Mississippi St.
1106  Ryan Lafferty             =  +0.61       90  |   +0.57  979 |   +0.04 1522 |   -0.93 1620 |  Idaho
1107  RJ Johnson                =  +0.61      200  |   +0.13 1464 |   +0.48  981 |   +6.19 1028 |  Mississippi St.
1108  Joe Hurlburt              =  +0.61      159  |   +0.82  767 |   -0.21 1851 |   +0.68 1468 |  The Citadel
1109  Xander Pintelon           =  +0.61      119  |   -0.29 1942 |   +0.90  562 |   +8.11  892 |  Wake Forest
1110  Aaron Goldstein           =  +0.61      124  |   +1.01  603 |   -0.41 2102 |   +2.47 1323 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Sader Servilus            =  +0.60       64  |   +0.36 1207 |   +0.24 1272 |   +6.75  976 |  Valparaiso
1112  ROBBIE.AVILA              =  +0.60       70  |   +0.93  662 |   -0.33 2004 |   +2.90 1283 |  TCU
1113  Kris Parker               =  +0.60      107  |   -0.59 2261 |   +1.19  346 |   +5.70 1071 |  Kennesaw St.
1114  Pop Isaacs                =  +0.60      197  |   +0.49 1051 |   +0.11 1450 |   +8.24  882 |  Oklahoma
1115  Jaen Chatman              =  +0.60       60  |   +0.82  755 |   -0.23 1879 |  +16.75  361 |  Rhode Island
1116  Griffen Goodbary          =  +0.60       60  |   -0.16 1788 |   +0.75  693 |   +9.38  795 |  Drake
1117  Hamad Mousa               =  +0.60      162  |   +1.63  253 |   -1.03 2727 |   -6.47 2070 |  Cal Poly
1118  Tajuan Simpkins           =  +0.59      157  |   +1.29  413 |   -0.70 2413 |   +7.26  944 |  Mississippi St.
1119  Brayden Boe               =  +0.59       85  |   +0.21 1369 |   +0.38 1094 |  +21.84  183 |  Utah St.
1120  Maximo Adams              =  +0.59      165  |   -0.03 1650 |   +0.62  808 |   +9.00  829 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Omaha Biliew              =  +0.59       65  |   +0.72  850 |   -0.13 1754 |  +17.99  312 |  Grand Canyon
1122  Kiyan Anthony             =  +0.59      162  |   +0.42 1131 |   +0.17 1380 |   +6.90  969 |  Syracuse
1123  Jacob Dar                 =  +0.59      202  |   +0.42 1134 |   +0.17 1376 |   +2.18 1350 |  Rice
1124  Harry Bates               =  +0.59       75  |   -0.58 2245 |   +1.17  358 |   -5.18 1976 |  Denver
1125  Adlan Elamin              =  +0.59       82  |   +0.36 1205 |   +0.23 1290 |  +10.94  692 |  Cincinnati
1126  Colben Landrew            =  +0.59      160  |   +0.27 1296 |   +0.31 1177 |   +5.86 1059 |  UConn
1127  Gabe Weis                 =  +0.59       84  |   +0.78  802 |   -0.19 1829 |   +1.07 1443 |  Western Ky.
1128  Dallas Thomas             =  +0.58      157  |   +0.81  769 |   -0.23 1884 |   +5.45 1084 |  Clemson
1129  Mookie Cook               =  +0.58      138  |   +0.51 1038 |   +0.07 1493 |   +5.71 1068 |  San Jose St.
1130  Lance Waddles             =  +0.58      231  |   +1.53  301 |   -0.95 2651 |   -1.71 1695 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Robert Vaihola            =  +0.58      215  |   +0.51 1044 |   +0.07 1487 |   +7.23  948 |  San Jose St.
1132  Michael Parrotta          =  +0.58       71  |   +0.22 1359 |   +0.36 1122 |   +5.14 1106 |  Quinnipiac
1133  AJ Clark                  =  +0.58       78  |   +0.33 1239 |   +0.25 1267 |   +3.70 1224 |  VMI
1134  Fawaz "Tacko" Ifaola      =  +0.57       89  |   +0.79  789 |   -0.22 1863 |   +8.65  857 |  Fla. Atlantic
1135  Onyx Nnani                =  +0.57      189  |   -0.55 2207 |   +1.12  388 |   -3.86 1887 |  Bryant
1136  Kaia Isaac                =  +0.57      113  |   -0.16 1787 |   +0.72  715 |   +1.73 1382 |  Portland
1137  Anthony Nimani            =  +0.57      164  |   +0.00 1602 |   +0.56  877 |   +3.03 1264 |  Cornell
1138  Noah Cleveland            =  +0.56      132  |   +0.04 1563 |   +0.52  937 |   -0.40 1570 |  Illinois St.
1139  Jeremiah Anderson         =  +0.56      105  |   -0.26 1911 |   +0.83  620 |   +0.01 1532 |  Merrimack
1140  Tai Turnage               =  +0.56      125  |   +0.84  744 |   -0.28 1947 |   +0.44 1493 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Baye Fall                 =  +0.56       87  |   +0.33 1234 |   +0.23 1293 |   +6.93  966 |  Fresno St.
1142  Peteris Pinnis            =  +0.56       84  |   -0.04 1662 |   +0.60  840 |  +17.04  344 |  Oregon St.
1143  Yoav Berman               =  +0.55      184  |   +0.86  722 |   -0.30 1979 |   +3.41 1243 |  Duquesne
1144  Josh Ahayere              =  +0.55      159  |   +0.75  827 |   -0.20 1834 |   -0.29 1559 |  Colgate
1145  Malik Shackleford         =  +0.55       75  |   +0.40 1152 |   +0.15 1397 |   -9.17 2285 |  Coppin St.
1146  Colin White               =  +0.55       92  |   +0.23 1347 |   +0.32 1163 |   +6.57  996 |  Akron
1147  Dusan Makitan             =  +0.55      195  |   +1.28  419 |   -0.73 2446 |   +4.74 1135 |  Ohio
1148  Jordan Smith Jr           =  +0.55      172  |   +0.91  673 |   -0.36 2058 |   +6.68  981 |  Arkansas
1149  Kaden Johnson             =  +0.55      124  |   -0.10 1724 |   +0.65  783 |   +2.59 1307 |  Eastern Mich.
1150  Finley Bizjack            =  +0.55      181  |   +0.80  777 |   -0.26 1914 |   +8.61  860 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Avantae Parker            =  +0.54      158  |   +0.45 1104 |   +0.10 1464 |   -3.36 1841 |  Queens (NC)
1152  Erik Makke                =  +0.54      133  |   +0.98  621 |   -0.44 2141 |   +4.76 1132 |  SFA
1153  Dylan Ducommun            =  +0.54      152  |   +0.06 1542 |   +0.48  977 |   -4.77 1943 |  Buffalo
1154  Alexander Leeth           =  +0.53       98  |   -0.27 1918 |   +0.81  643 |   +1.63 1392 |  Rice
1155  Will McClendon            =  +0.53      141  |   +0.60  949 |   -0.07 1668 |   +3.91 1210 |  Pepperdine
1156  Mitchell Taylor           =  +0.53       86  |   -0.30 1944 |   +0.83  616 |   +2.37 1334 |  South Carolina St.
1157  Charles Johnston          =  +0.53      188  |   +1.83  179 |   -1.30 2884 |   +6.73  978 |  Furman
1158  KaiMani Murdock           =  +0.53       98  |   -0.55 2208 |   +1.08  418 |   -1.18 1642 |  Lafayette
1159  Boogie Fland              =  +0.53      121  |   +0.33 1233 |   +0.19 1338 |   +3.93 1207 |  Florida
1160  Chris Mubiru              =  +0.52      103  |   +0.37 1190 |   +0.15 1396 |   +8.16  888 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Douglas Langford          =  +0.52      130  |   -0.03 1651 |   +0.56  887 |   +9.88  764 |  Columbia
1162  Kany Musungay Tchanda     =  +0.52      125  |   +1.05  565 |   -0.52 2246 |   -3.06 1818 |  Longwood
1163  TJ Power                  =  +0.52      260  |   +0.02 1588 |   +0.50  950 |   -1.39 1665 |  Penn
1164  David Fuchs               =  +0.52      138  |   +0.43 1120 |   +0.09 1472 |   +5.76 1064 |  Clemson
1165  LeJuan Watts              =  +0.52      162  |   +1.07  542 |   -0.55 2265 |   +6.75  975 |  Washington
1166  Myles Blackley            =  +0.52      175  |   -1.12 2725 |   +1.63  167 |   +0.23 1515 |  New Hampshire
1167  Tama Isaac                =  +0.52      158  |   -0.50 2164 |   +1.02  470 |   -0.25 1554 |  UC Irvine
1168  Hudson Mayes              =  +0.52      153  |   +1.76  205 |   -1.24 2856 |  +10.84  697 |  New Mexico
1169  Sayon Keita               =  +0.52      137  |   +1.05  566 |   -0.53 2249 |   +7.22  950 |  North Carolina
1170  Cayden Vasko              =  +0.51       61  |   +0.27 1300 |   +0.24 1269 |  +11.86  633 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Ryan Beasley              =  +0.51      204  |   +0.78  806 |   -0.26 1922 |   +6.21 1026 |  Washington
1172  Andrew Osasuyi            =  +0.51       83  |   -0.25 1891 |   +0.76  688 |   +9.20  811 |  Georgia
1173  Petar Majstorovic         =  +0.51      172  |   +1.01  607 |   -0.49 2210 |   +2.65 1302 |  Pepperdine
1174  Joson Sanon               =  +0.51      130  |   +0.82  764 |   -0.31 1985 |   +9.66  783 |  West Virginia
1175  Isaiah Malone             =  +0.51      160  |   +0.97  635 |   -0.46 2169 |   +3.11 1259 |  UCF
1176  Massamba Diop             =  +0.51      155  |   +0.59  959 |   -0.08 1679 |   +9.26  804 |  Gonzaga
1177  Andrew Ball               =  +0.51      126  |   +0.42 1129 |   +0.08 1478 |   +4.14 1179 |  Richmond
1178  Will Mortimore            =  +0.51       77  |   +0.63  923 |   -0.12 1744 |   +6.15 1030 |  Col. of Charleston
1179  Cam Miles                 =  +0.51      217  |   +0.81  773 |   -0.30 1981 |   +1.86 1374 |  UNLV
1180  Chase Walker              =  +0.51      113  |   +1.77  202 |   -1.26 2867 |   +0.70 1467 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Jaylen Smith              =  +0.50      197  |   +0.46 1083 |   +0.04 1519 |   -0.06 1548 |  Kansas City
1182  Kylan Howze               =  +0.50      137  |   -0.10 1726 |   +0.61  832 |   +5.91 1055 |  Old Dominion
1183  Dontae Russo-Nance        =  +0.50       73  |   +0.14 1458 |   +0.37 1109 |  +10.64  713 |  Pepperdine
1184  Jalen Wilson              =  +0.50      124  |   -0.57 2231 |   +1.07  428 |   -1.27 1649 |  UNI
1185  Louie Semona              =  +0.50       73  |   +0.96  641 |   -0.46 2168 |   +2.53 1312 |  Illinois St.
1186  Jacob Patrick             =  +0.50       62  |   +0.80  783 |   -0.30 1969 |  +12.41  593 |  SMU
1187  Taj Manning               =  +0.50      105  |   -0.06 1678 |   +0.56  880 |  +10.67  708 |  Iowa St.
1188  Diego Garavaglia          =  +0.50       80  |   +0.72  853 |   -0.22 1873 |  +14.06  498 |  Rutgers
1189  Brendan Coyle             =  +0.50      249  |   +0.83  748 |   -0.34 2020 |   +1.31 1422 |  Siena
1190  Taye Moore                =  +0.50      119  |   -0.68 2354 |   +1.18  352 |   +0.66 1469 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Krisnan-Cole Ioane        =  +0.50       71  |   -0.15 1783 |   +0.65  779 |   -5.64 2011 |  UIW
1192  Harris Reynolds           =  +0.50       66  |   -0.08 1701 |   +0.58  857 |   +7.94  904 |  Clemson
1193  Alonzo Clawson-Smith      =  +0.49      121  |   +0.59  958 |   -0.10 1704 |   -3.30 1833 |  Southeast Mo. St.
1194  Dominic Pangonis          =  +0.49      111  |   +0.75  831 |   -0.26 1911 |  +11.56  650 |  Wright St.
1195  Daniel Ogunyemi           =  +0.49      203  |   +0.67  892 |   -0.18 1812 |   -2.83 1797 |  Yale
1196  Grant Randall             =  +0.49      190  |   +0.86  717 |   -0.37 2071 |   +4.95 1122 |  Dayton
1197  Derrion Reid              =  +0.49      189  |   +0.31 1263 |   +0.18 1359 |   +9.11  819 |  Oklahoma
1198  Brad Longcor III          =  +0.49      220  |   +0.52 1028 |   -0.04 1617 |   +6.41 1004 |  Santa Clara
1199  Rashaad Davis             =  +0.49      179  |   +0.68  885 |   -0.19 1826 |   -9.49 2313 |  Southern Utah
1200  Nigel James Jr.           =  +0.49      204  |   -1.71 3015 |   +2.19   47 |   +8.05  898 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Eric Acker                =  +0.48      244  |   +0.00 1603 |   +0.48  974 |   -7.03 2107 |  Northern Ky.
1202  Vuk Boskovic              =  +0.48      156  |   -0.54 2196 |   +1.02  469 |   -9.95 2349 |  Bethune-Cookman
1203  Foday Sheriff             =  +0.48      125  |   +1.62  258 |   -1.14 2793 |   -5.50 1999 |  Chicago St.
1204  Roor Akhuar               =  +0.48      114  |   -0.57 2236 |   +1.05  446 |   +6.66  984 |  Fordham
1205  Milan Momcilovic          =  +0.48      232  |   +0.82  758 |   -0.34 2037 |   +2.76 1291 |  Kentucky
1206  Anthony Isaac Jr.         =  +0.47      134  |   +0.00 1608 |   +0.47  987 |   +1.17 1434 |  Purdue Fort Wayne
1207  Ne'quan Brown             =  +0.47      114  |   +0.45 1097 |   +0.02 1552 |   -3.80 1881 |  Green Bay
1208  Karter Knox               =  +0.46      168  |   +0.78  804 |   -0.31 1996 |   +6.10 1033 |  Louisville
1209  Jackson Rasmussen         =  +0.46       70  |   +0.49 1055 |   -0.02 1600 |  +18.43  291 |  Oregon St.
1210  Braylon Wenger            =  +0.46      228  |   -0.06 1684 |   +0.52  933 |   +4.90 1124 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Isaiah Mbeng              =  +0.46      166  |   +0.45 1090 |   +0.00 1574 |   -2.30 1752 |  Elon
1212  Efe Demirel               =  +0.46      116  |   -0.03 1645 |   +0.49  959 |  +12.40  594 |  Grand Canyon
1213  Will James, Jr.           =  +0.45      152  |   -0.50 2158 |   +0.95  513 |   +0.27 1510 |  Toledo
1214  Augustus Gerhart          =  +0.45      133  |   +0.02 1590 |   +0.44 1022 |   -0.59 1590 |  Penn
1215  Jorke Aav                 =  +0.45       92  |   -0.44 2105 |   +0.89  569 |   -1.73 1696 |  Longwood
1216  Terrell Wright            =  +0.45       84  |   +0.26 1311 |   +0.19 1353 |   -0.14 1550 |  UTRGV
1217  Lucas Toukam              =  +0.45      186  |   +0.06 1544 |   +0.39 1077 |   -7.99 2179 |  Northern Ariz.
1218  TJ Robinson               =  +0.45      118  |   -0.61 2283 |   +1.06  440 |   -2.37 1755 |  Longwood
1219  Rob Dockery               =  +0.45      142  |   -0.03 1647 |   +0.48  982 |   +4.20 1174 |  La Salle
1220  Dean Shepherd             =  +0.45       71  |   +0.77  810 |   -0.32 2002 |   +0.57 1479 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Shane Blakeney            =  +0.44      108  |   +0.37 1191 |   +0.07 1486 |  +13.67  520 |  South Carolina
1222  BJ Ward                   =  +0.44      192  |   +0.22 1352 |   +0.22 1295 |   -1.61 1687 |  ETSU
1223  Trevon Lewis              =  +0.44       62  |   -0.08 1699 |   +0.52  931 |  -12.86 2525 |  Texas Southern
1224  Saliou Niang              =  +0.44      209  |   +0.53 1016 |   -0.09 1694 |  +14.91  447 |  LSU
1225  Christophe Pare           =  +0.44       75  |   -0.21 1848 |   +0.65  778 |   -6.96 2100 |  UIW
1226  Almar Atlason             =  +0.44      146  |   +0.34 1226 |   +0.10 1455 |   +7.89  910 |  Miami (OH)
1227  Keelan Steele             =  +0.44       65  |   +0.72  858 |   -0.27 1942 |   +1.13 1436 |  Mercer
1228  EJ Walker                 =  +0.44      122  |   +0.21 1367 |   +0.23 1289 |   -0.33 1563 |  Western Ky.
1229  Darius Washington III     =  +0.44      183  |   -0.03 1649 |   +0.47  989 |   -4.59 1933 |  Coastal Carolina
1230  Evan Boisdur              =  +0.43      142  |   +0.57  977 |   -0.14 1760 |   -2.38 1757 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Ronald Jessamy            =  +0.43       87  |   +0.39 1160 |   +0.04 1531 |  +16.54  370 |  Texas St.
1232  Izaiah Pasha              =  +0.43      139  |   +0.19 1398 |   +0.24 1280 |   +5.20 1104 |  Duquesne
1233  Boden Williams            =  +0.43      213  |   +0.53 1017 |   -0.11 1722 |   -3.24 1828 |  Oral Roberts
1234  Kris Keinys               =  +0.42       88  |   +0.23 1343 |   +0.19 1334 |   +7.30  942 |  Houston Christian
1235  Ousseynou Sambe           =  +0.42       94  |   -0.23 1875 |   +0.66  774 |   +2.68 1299 |  UT Martin
1236  Aliou Maiga               =  +0.42       73  |   +0.27 1305 |   +0.16 1394 |   +8.14  890 |  Arkansas St.
1237  Marcus Eaves              =  +0.42       98  |   +1.13  502 |   -0.71 2422 |   -2.60 1782 |  Southeast Mo. St.
1238  Jack Graham               =  +0.42      205  |   +0.06 1537 |   +0.36 1116 |   -0.77 1609 |  Marist
1239  Alon Michaeli             =  +0.42      101  |   -0.42 2076 |   +0.84  605 |   +3.95 1205 |  Saint Louis
1240  Tristian Ford             =  +0.42      209  |   +1.19  467 |   -0.77 2482 |   +4.19 1175 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Derrick Green             =  +0.42      123  |   -0.80 2493 |   +1.22  330 |   -3.59 1862 |  Coastal Carolina
1242  Evan Sterck               =  +0.42      120  |   -0.06 1675 |   +0.47  986 |   -7.67 2160 |  Jacksonville
1243  Arrinten Page             =  +0.41      117  |   -0.21 1853 |   +0.62  810 |   +5.18 1105 |  Providence
1244  Johan Munch               =  +0.41      123  |   +0.07 1523 |   +0.34 1150 |   +9.20  812 |  SMU
1245  Francis Chukwudebelu      =  +0.41       76  |   -0.14 1762 |   +0.55  895 |   +6.34 1016 |  Santa Clara
1246  Jibbe Sicking             =  +0.41      158  |   -0.33 1984 |   +0.74  702 |   +1.28 1424 |  Kansas City
1247  Ty Robinson               =  +0.41      149  |   +0.24 1335 |   +0.16 1384 |   -2.66 1790 |  Central Ark.
1248  Kanye Clary               =  +0.41       89  |   +0.07 1522 |   +0.33 1157 |   +3.50 1238 |  Oklahoma St.
1249  KC Ibekwe                 =  +0.41      121  |   -0.57 2233 |   +0.98  499 |   -4.93 1961 |  Portland St.
1250  Matija Samar              =  +0.40      121  |   +0.53 1018 |   -0.13 1750 |   +2.97 1275 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Tyler Lundblade           =  +0.40      162  |   -1.17 2769 |   +1.57  186 |  +10.99  686 |  Tennessee
1252  Jeff Nwankwo              =  +0.40      195  |   +0.05 1551 |   +0.35 1135 |   -3.28 1830 |  Youngstown St.
1253  RJ Jones                  =  +0.40       79  |   +0.15 1445 |   +0.25 1259 |   +2.19 1347 |  Washington St.
1254  Isaiah Howard             =  +0.40      168  |   +0.60  947 |   -0.20 1846 |   -3.36 1840 |  Grambling
1255  Macon Emory               =  +0.40      123  |   -0.00 1613 |   +0.40 1071 |   +4.55 1149 |  Tulsa
1256  Jasiah Jervis             =  +0.40      181  |   -0.32 1966 |   +0.71  726 |  +11.28  671 |  Michigan St.
1257  Trey Miller               =  +0.40      102  |   -0.03 1637 |   +0.42 1042 |   -6.59 2075 |  Alabama St.
1258  Alex Cotton               =  +0.39      155  |   -0.56 2219 |   +0.95  512 |   +1.56 1400 |  Howard
1259  Tyler Mason               =  +0.39      142  |   -0.25 1898 |   +0.64  790 |   -6.51 2071 |  N.C. Central
1260  Markus Maxwell-Grimes     =  +0.39       84  |   +0.63  919 |   -0.24 1894 |   -2.98 1808 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Isaiah Williams           =  +0.38      111  |   -0.16 1792 |   +0.55  900 |   +7.13  953 |  Wright St.
1262  Dillon Watt               =  +0.38      183  |   +0.43 1125 |   -0.05 1634 |   -1.48 1672 |  Army West Point
1263  Jaion Pitt                =  +0.38      205  |   +0.35 1214 |   +0.03 1540 |   +6.70  979 |  Pacific
1264  Benny Gealer              =  +0.38      156  |   +0.26 1320 |   +0.12 1428 |   +2.80 1289 |  UIC
1265  Chris Morgan              =  +0.38      105  |   +0.69  876 |   -0.31 1989 |   +2.29 1339 |  Purdue Fort Wayne
1266  AT Manyuon                =  +0.38       99  |   -0.43 2093 |   +0.81  636 |  -10.08 2356 |  Jackson St.
1267  Cian Medley               =  +0.38      242  |   -0.75 2442 |   +1.13  381 |   +4.13 1182 |  East Carolina
1268  Morris Ugusuk             =  +0.37      139  |   +1.34  386 |   -0.96 2673 |   +1.98 1362 |  Stony Brook
1269  Donovan Williams Jr.      =  +0.37       89  |   +1.07  548 |   -0.69 2408 |  +10.82  699 |  Georgia
1270  Jayden Jones              =  +0.37       93  |   +0.01 1594 |   +0.36 1124 |   -9.88 2347 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Jadis Jones               =  +0.37       91  |   -0.30 1946 |   +0.67  769 |  +10.66  710 |  Southern California
1272  Xavier Brown              =  +0.37       67  |   +0.04 1567 |   +0.32 1165 |   +7.23  946 |  UNCW
1273  Tristan Burth             =  +0.37      128  |   -0.80 2495 |   +1.17  359 |   -1.98 1722 |  New Haven
1274  Bilal Abdur-Rahman        =  +0.36      102  |   -0.35 2001 |   +0.72  720 |   +2.74 1293 |  Alabama A&M
1275  CJ Luster                 =  +0.36      197  |   +1.22  453 |   -0.86 2568 |   +5.81 1061 |  UNCW
1276  Jed Miller                =  +0.36      149  |   +0.26 1315 |   +0.10 1457 |   -1.07 1629 |  Montana St.
1277  Kaden Magwood             =  +0.36       73  |   -0.26 1905 |   +0.62  819 |   +8.74  848 |  Murray St.
1278  Rylie Marshall            =  +0.36       82  |   -0.23 1871 |   +0.59  847 |   -2.44 1765 |  Central Ark.
1279  Ace Buckner               =  +0.36      252  |   +1.68  236 |   -1.32 2891 |   +3.89 1212 |  Clemson
1280  Jaxson Bell               =  +0.35       66  |   -0.05 1674 |   +0.41 1067 |   +6.12 1032 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Jhett Carter              =  +0.35      141  |   +1.71  224 |   -1.35 2904 |   -0.57 1588 |  Wofford
1282  Carter Hopoi              =  +0.35      183  |   +0.03 1579 |   +0.33 1162 |   +4.65 1140 |  Valparaiso
1283  Cole Certa                =  +0.35      243  |   +0.74  839 |   -0.38 2079 |   +4.13 1181 |  Clemson
1284  Jayden Dawson             =  +0.35      154  |   +0.08 1521 |   +0.28 1236 |   +4.13 1180 |  Loyola Chicago
1285  Caden Pierce              =  +0.35      167  |   -0.26 1902 |   +0.61  831 |   +6.66  985 |  Purdue
1286  Rashad King               =  +0.35      289  |   +0.49 1054 |   -0.14 1761 |   -5.06 1970 |  Northeastern
1287  Jaden Johnson             =  +0.35      164  |   +1.90  162 |   -1.55 2981 |   -0.84 1613 |  La Salle
1288  Preston Fowler            =  +0.35      170  |   +0.78  796 |   -0.43 2136 |   +5.91 1056 |  James Madison
1289  Matai Baptiste            =  +0.35      129  |   +0.40 1156 |   -0.05 1641 |   +4.00 1195 |  Boston U.
1290  Emondrek Erkins-Ford      =  +0.35      122  |   +0.39 1168 |   -0.04 1624 |   -1.01 1627 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Cam McDaniels             =  +0.35      140  |   -0.02 1631 |   +0.37 1111 |  +13.75  513 |  UTEP
1292  Jordan Clayton            =  +0.34      155  |   +0.22 1355 |   +0.13 1426 |   +4.65 1141 |  Massachusetts
1293  Khani Rooths              =  +0.34      156  |   +0.05 1554 |   +0.29 1210 |   +7.56  928 |  Oklahoma
1294  Cam Scott                 =  +0.34      210  |   +1.64  243 |   -1.30 2887 |   -0.03 1540 |  Temple
1295  Evan Chatman              =  +0.34      133  |   -1.38 2886 |   +1.72  139 |  +10.67  709 |  Baylor
1296  Myles Rigsby              =  +0.34      185  |   -0.90 2574 |   +1.24  322 |   +2.81 1287 |  Tulsa
1297  Nehemiah Lawrence         =  +0.34       98  |   -0.71 2399 |   +1.05  443 |   -7.77 2164 |  Hampton
1298  LJ Smith                  =  +0.34      123  |   +0.25 1332 |   +0.09 1468 |   +8.52  864 |  Ohio St.
1299  Kyle Jorgensen            =  +0.34      195  |   +0.28 1285 |   +0.05 1512 |   +1.81 1378 |  Colorado St.
1300  Pearson Carmichael        =  +0.33      162  |   -0.02 1634 |   +0.36 1125 |   +7.57  927 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Rashaud Marshall          =  +0.33      115  |   -0.20 1843 |   +0.54  909 |   -0.68 1600 |  Austin Peay
1302  Colin Hardrick            =  +0.33      143  |   +0.47 1073 |   -0.14 1762 |   +1.37 1416 |  NIU
1303  Rory Hawke                =  +0.33       92  |   +1.07  539 |   -0.74 2453 |  +13.41  538 |  Saint Mary's (CA)
1304  Luke Winkel               =  +0.33      171  |   +0.19 1396 |   +0.13 1417 |   +1.21 1429 |  North Dakota
1305  Julian Bowie              =  +0.32      122  |   +1.09  532 |   -0.76 2474 |   +6.35 1012 |  Boise St.
1306  Damarion Bonds            =  +0.32      123  |   +0.43 1124 |   -0.10 1716 |   -8.51 2230 |  Alabama St.
1307  Christopher Parker        =  +0.32       96  |   -0.75 2440 |   +1.07  426 |   -2.51 1774 |  South Carolina St.
1308  Madison Durr              =  +0.32      165  |   +0.20 1381 |   +0.12 1435 |  -10.18 2363 |  Monmouth
1309  Shey Eberwein             =  +0.32      110  |   +0.54 1005 |   -0.22 1869 |   +2.31 1338 |  UTSA
1310  Harrison Beauchamp        =  +0.32      100  |   +0.89  694 |   -0.57 2278 |   -5.53 2002 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Chace Holley              =  +0.32      123  |   +0.18 1422 |   +0.15 1404 |   +7.93  905 |  San Diego
1312  Caden Bell                =  +0.32       96  |   -0.19 1816 |   +0.51  947 |   -2.11 1734 |  UTRGV
1313  Kaan Onat                 =  +0.32      143  |   +0.00 1607 |   +0.32 1173 |   +2.85 1286 |  UT Martin
1314  Abdramane Siby            =  +0.32       90  |   +0.65  906 |   -0.33 2018 |  +10.79  700 |  Syracuse
1315  Tylis Jordan              =  +0.32      265  |   +1.31  405 |   -0.99 2692 |   +9.54  787 |  Georgia Tech
1316  Tahlan Pettway            =  +0.32      229  |   +1.82  182 |   -1.50 2963 |   +5.60 1078 |  UNCW
1317  Kenyon DeMuynck           =  +0.32      153  |   +0.21 1362 |   +0.10 1456 |   -8.93 2272 |  Idaho St.
1318  Josh Ojianwuna            =  +0.32       84  |   +0.67  894 |   -0.35 2046 |   +8.49  868 |  Ohio St.
1319  Josiah Cunningham         =  +0.32      129  |   +0.21 1371 |   +0.11 1449 |   +9.72  773 |  Columbia
1320  Josiah Moore              =  +0.32      148  |   -0.02 1636 |   +0.34 1151 |   -1.79 1704 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Alex Egbuonu              =  +0.31       79  |   +0.34 1225 |   -0.03 1602 |  +11.48  656 |  Marquette
1322  Al Amadou                 =  +0.31       69  |   +0.92  667 |   -0.60 2315 |   -9.31 2297 |  Milwaukee
1323  Jahki Gupton              =  +0.31       84  |   +1.82  183 |   -1.51 2964 |   -8.02 2182 |  Norfolk St.
1324  Deke Cooper Jr            =  +0.31       90  |   +0.47 1078 |   -0.16 1784 |   +3.32 1248 |  Army West Point
1325  Jasiah Cannady            =  +0.30      170  |   -1.03 2663 |   +1.33  270 |   +3.96 1203 |  UMass Lowell
1326  Keoni Sacco               =  +0.30       69  |   +1.01  604 |   -0.71 2424 |   +7.68  920 |  Saint Joseph's
1327  JaVaughn Hannah           =  +0.30      248  |   +0.98  624 |   -0.68 2388 |   +5.12 1110 |  San Jose St.
1328  Luke Gray                 =  +0.30      170  |   +0.22 1354 |   +0.08 1483 |   -2.95 1806 |  Oral Roberts
1329  Del Jones                 =  +0.30       97  |   -0.91 2578 |   +1.21  336 |   +9.05  825 |  Seton Hall
1330  Daemon Ely                =  +0.30       62  |   +0.17 1432 |   +0.13 1421 |   +2.97 1274 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Mikehi Williams           =  +0.30      121  |   +0.01 1601 |   +0.29 1215 |   +2.15 1353 |  Cornell
1332  Semetri (TT) Carr         =  +0.29      133  |   +0.45 1109 |   -0.15 1779 |   +8.07  897 |  California
1333  Hank Alvey                =  +0.29      219  |   +0.45 1105 |   -0.15 1781 |   -0.90 1617 |  Lehigh
1334  Jackson Crawford          =  +0.29      198  |   +0.21 1379 |   +0.09 1474 |   -1.74 1697 |  Charleston So.
1335  Erich Harding             =  +0.29      132  |   -0.87 2560 |   +1.16  362 |   +3.67 1227 |  Marshall
1336  Bryce Quinet              =  +0.29      219  |   +0.38 1181 |   -0.09 1697 |   -2.52 1776 |  Evansville
1337  Adam Harakow              =  +0.29      120  |   -0.58 2250 |   +0.87  587 |   +6.67  983 |  Western Mich.
1338  Josiah Sanders            =  +0.29      198  |   -0.75 2437 |   +1.03  455 |   +1.22 1428 |  Colorado
1339  Marvin McGhee IV          =  +0.28      101  |   +1.22  448 |   -0.94 2642 |  +11.13  680 |  UC Santa Barbara
1340  Yvens Paul                =  +0.28      100  |   -0.60 2266 |   +0.88  577 |   -2.42 1761 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Malachi Johnson           =  +0.28      166  |   -0.41 2060 |   +0.69  751 |   -8.67 2247 |  Idaho St.
1342  Milhan Charles            =  +0.28       94  |   +0.29 1280 |   -0.01 1584 |   +5.11 1112 |  Fla. Atlantic
1343  Jurian Dixon              =  +0.28       63  |   +0.58  962 |   -0.30 1980 |  +16.31  379 |  Virginia
1344  Bryce Cofield             =  +0.28      197  |   +0.06 1538 |   +0.22 1300 |   +2.49 1320 |  CSU Bakersfield
1345  Camden Cerese             =  +0.28       62  |   -0.54 2197 |   +0.82  631 |   -0.03 1541 |  Southern Miss.
1346  Peyton Smith              =  +0.27      116  |   -0.67 2339 |   +0.94  521 |   +2.68 1300 |  Fairfield
1347  Ponce James               =  +0.27      178  |   -1.06 2694 |   +1.34  268 |   +2.94 1281 |  N.C. A&T
1348  Collin O'Connor           =  +0.27      122  |   +0.18 1411 |   +0.09 1470 |   +1.71 1383 |  Stony Brook
1349  Mike Williams III         =  +0.27       77  |   -0.41 2070 |   +0.69  755 |   +1.03 1447 |  Tulsa
1350  Cauã Pacheco              =  +0.27      181  |   -0.15 1776 |   +0.42 1043 |   -3.50 1855 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Vladimir Khryapa          =  +0.27       64  |   -0.05 1663 |   +0.32 1171 |   +2.51 1315 |  UT Martin
1352  Stefan Marjanovic         =  +0.27       64  |   -0.32 1971 |   +0.59  850 |   -6.73 2087 |  Monmouth
1353  Mikah Ballew              =  +0.27      134  |   +0.53 1020 |   -0.27 1926 |   -4.13 1901 |  CSUN
1354  Nolan Winter              =  +0.27      173  |   +0.30 1266 |   -0.04 1623 |   +9.17  815 |  Wisconsin
1355  Cade Kelderman            =  +0.27      224  |   -0.02 1628 |   +0.29 1219 |   +0.57 1478 |  South Dakota
1356  Wyatt DeGraaf             =  +0.26       79  |   -0.33 1988 |   +0.60  838 |   +2.55 1309 |  Brown
1357  Justus McNair             =  +0.26      151  |   -0.03 1653 |   +0.30 1203 |   +3.07 1262 |  Valparaiso
1358  Victory Onuetu            =  +0.26       88  |   -1.12 2724 |   +1.37  255 |   +9.78  772 |  Wisconsin
1359  Gabe Cupps                =  +0.26      150  |   -0.19 1820 |   +0.45 1011 |   +2.41 1332 |  UIC
1360  Jayden Fort               =  +0.26       63  |   +1.41  351 |   -1.16 2803 |   +2.90 1284 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Malachi Richmond          =  +0.26       96  |   +0.07 1524 |   +0.18 1356 |   -8.32 2209 |  Eastern Wash.
1362  Kai Rogers                =  +0.26       95  |   +0.12 1468 |   +0.13 1420 |   +6.60  990 |  Oklahoma
1363  Devin Williams            =  +0.26      138  |   +0.61  933 |   -0.36 2055 |   +4.08 1187 |  Seton Hall
1364  Aidan McDowell            =  +0.25      191  |   -0.13 1758 |   +0.39 1084 |   -6.04 2037 |  Sam Houston
1365  Chancellor Perkins        =  +0.25       71  |   +0.47 1072 |   -0.22 1870 |   -3.31 1836 |  Grambling
1366  Triston Wilson            =  +0.25      194  |   +1.01  601 |   -0.76 2476 |   -7.36 2133 |  Presbyterian
1367  Bailey Nunn               =  +0.25      111  |   +0.02 1586 |   +0.23 1282 |   +2.42 1327 |  Cal St. Fullerton
1368  Cole Cloer                =  +0.25      170  |   -0.15 1780 |   +0.40 1068 |   +7.68  921 |  Alabama
1369  Mathieu Grujicic          =  +0.25      190  |   +0.03 1577 |   +0.22 1301 |   -3.18 1827 |  Radford
1370  Kerem Konan               =  +0.25      186  |   +0.45 1092 |   -0.21 1852 |   +3.01 1268 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Olivier Rioux             =  +0.25      110  |   -0.30 1951 |   +0.55  896 |   -0.38 1568 |  UC Irvine
1372  Josh Pickett              =  +0.24      173  |   -0.76 2451 |   +1.00  481 |   -4.85 1953 |  LIU
1373  Levi Ball                 =  +0.24      154  |   -0.01 1623 |   +0.25 1255 |   +2.63 1303 |  Kennesaw St.
1374  Lathan Sommerville        =  +0.24      112  |   +0.18 1410 |   +0.06 1506 |   +6.09 1035 |  Washington
1375  Eric Parnell              =  +0.24      108  |   +0.75  833 |   -0.51 2222 |   +4.66 1139 |  Georgia St.
1376  Sean Cusano               =  +0.24      100  |   +0.89  693 |   -0.65 2365 |   +4.07 1188 |  Chattanooga
1377  Ashton Reynolds           =  +0.24      108  |   -0.26 1908 |   +0.50  952 |   -5.85 2025 |  Central Conn. St.
1378  Dellquan Warren           =  +0.24      108  |   +0.78  803 |   -0.54 2259 |   -1.30 1650 |  McNeese
1379  Tre Powell                =  +0.24       86  |   +0.89  690 |   -0.66 2373 |   -8.61 2242 |  Alabama St.
1380  Shaun Wysocki             =  +0.24      154  |   +0.18 1419 |   +0.06 1504 |   -8.29 2206 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Lazar Milosevic           =  +0.24      115  |   +0.53 1019 |   -0.30 1970 |   -3.13 1824 |  Longwood
1382  Jabez Jenkins             =  +0.24      136  |   -0.07 1692 |   +0.30 1189 |   +1.50 1406 |  Belmont
1383  Cam Thrower               =  +0.23      118  |   +0.33 1238 |   -0.10 1706 |   -3.48 1852 |  Elon
1384  Michael Belle             =  +0.23      113  |   +0.45 1108 |   -0.22 1861 |   +3.53 1236 |  VCU
1385  Trey Williams Jr          =  +0.23       98  |   -0.20 1830 |   +0.42 1035 |   +4.49 1152 |  Missouri St.
1386  Alex Atkinson             =  +0.23      129  |   -1.30 2845 |   +1.52  200 |   +5.08 1115 |  Towson
1387  Dontrez Williams          =  +0.23      171  |   +0.19 1393 |   +0.03 1535 |   +1.34 1418 |  UNLV
1388  Brycen Blaine             =  +0.22      218  |   -1.30 2847 |   +1.52  202 |   +3.83 1215 |  East Carolina
1389  Korbin Dixon              =  +0.22       68  |   -0.56 2226 |   +0.79  660 |   -1.13 1636 |  Elon
1390  Yoav Vitlem               =  +0.22      188  |   -0.85 2539 |   +1.07  430 |   +3.80 1217 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Kaseem Watson             =  +0.22      223  |   -0.85 2547 |   +1.07  427 |   +4.12 1184 |  East Carolina
1392  Dallis Dillard            =  +0.22      132  |   +0.54 1012 |   -0.32 1998 |   -0.91 1618 |  Temple
1393  Simeon Wilcher            =  +0.22      176  |   -0.34 1994 |   +0.56  878 |   +6.39 1007 |  Seton Hall
1394  Cooper Noard              =  +0.22      181  |   +0.71  863 |   -0.50 2216 |   +0.55 1481 |  Samford
1395  Andre Mills               =  +0.21      166  |   +0.26 1309 |   -0.05 1644 |   +5.25 1096 |  Maryland
1396  Kalen Garry               =  +0.21       73  |   -0.69 2358 |   +0.90  567 |   +1.10 1441 |  South Dakota St.
1397  KJ Martin Jr.             =  +0.21      160  |   +1.09  534 |   -0.88 2588 |   +4.89 1125 |  San Jose St.
1398  Jeremiah Cherry           =  +0.21      198  |   +1.00  609 |   -0.79 2503 |   +6.58  995 |  San Diego St.
1399  Aaron Clark               =  +0.21      172  |   +0.47 1070 |   -0.27 1933 |   -1.80 1708 |  Little Rock
1400  Logan Duncomb             =  +0.21      211  |   +1.56  277 |   -1.35 2908 |  +12.73  572 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Malik Mack                =  +0.20      242  |   +0.27 1303 |   -0.07 1665 |   +3.12 1256 |  Providence
1402  Mike Broxton jr           =  +0.20       87  |   +0.48 1056 |   -0.28 1951 |   +2.70 1295 |  UTSA
1403  Liutauras Lelevicius      =  +0.20      200  |   +0.86  726 |   -0.66 2371 |   +4.15 1176 |  Clemson
1404  Omer Mayer                =  +0.20      106  |   -0.86 2550 |   +1.05  441 |   +6.40 1006 |  Purdue
1405  Camarion Bead             =  +0.19       61  |   +0.26 1318 |   -0.06 1660 |   -4.45 1923 |  Central Ark.
1406  Ethan Lin                 =  +0.19      151  |   +0.78  800 |   -0.59 2299 |   -1.38 1663 |  Penn
1407  Corey Chest               =  +0.19       62  |   +0.23 1341 |   -0.05 1635 |   -2.39 1760 |  McNeese
1408  Marqus Marion             =  +0.18      137  |   -0.37 2024 |   +0.56  881 |   -2.93 1803 |  ETSU
1409  Jaden Slaughter           =  +0.18      123  |   +0.74  838 |   -0.55 2268 |   -2.13 1735 |  Sacred Heart
1410  Elijah Duval              =  +0.18      142  |   +0.35 1220 |   -0.16 1790 |   +3.02 1267 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Blake Buchanan            =  +0.18      134  |   -1.09 2708 |   +1.27  301 |   +7.41  934 |  Iowa St.
1412  JRob Croy                 =  +0.18      137  |   +0.68  881 |   -0.50 2217 |  +13.29  548 |  Arizona St.
1413  Brian Harris              =  +0.18       79  |   -0.01 1621 |   +0.19 1342 |   -1.53 1675 |  South Carolina St.
1414  Tristan Gross             =  +0.18      196  |   -0.51 2175 |   +0.69  747 |   -3.68 1870 |  Radford
1415  Chuck Love III            =  +0.18      132  |   -0.32 1975 |   +0.50  953 |   -3.36 1839 |  Austin Peay
1416  Elijah Gertrude           =  +0.18      160  |   +0.40 1157 |   -0.22 1866 |  +12.72  573 |  Virginia
1417  Trevian Carson            =  +0.18       74  |   -0.89 2569 |   +1.06  435 |   +9.44  791 |  Cincinnati
1418  Conrad Martinez           =  +0.17      110  |   +0.12 1477 |   +0.06 1505 |   +8.78  845 |  High Point
1419  Mynor Strong              =  +0.17      251  |   -0.27 1916 |   +0.44 1017 |   -1.56 1676 |  Toledo
1420  Anton Strelnikov          =  +0.17       90  |   +0.03 1578 |   +0.14 1408 |   +3.54 1235 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Kristian Gonzalez         =  +0.17      135  |   -0.25 1899 |   +0.43 1033 |   -3.80 1882 |  Idaho
1422  Jahvin Carter             =  +0.17      212  |   +0.71  869 |   -0.54 2254 |   +0.22 1516 |  Middle Tenn.
1423  Jayce Nathaniel           =  +0.17      120  |   -0.18 1809 |   +0.35 1127 |   +0.65 1471 |  UIC
1424  Kaden Cooper              =  +0.17      124  |   +0.30 1272 |   -0.13 1752 |   +6.45 1002 |  East Carolina
1425  Courtland Muldrew         =  +0.17      103  |   -0.31 1961 |   +0.48  976 |  +11.95  625 |  Georgia Tech
1426  Jarred Hall               =  +0.17       97  |   +0.65  905 |   -0.49 2207 |   +1.03 1446 |  Middle Tenn.
1427  Frank Oguche              =  +0.17      125  |   +0.55  990 |   -0.39 2084 |   +2.52 1313 |  Charlotte
1428  Josh Smith                =  +0.17      152  |   +0.43 1121 |   -0.27 1927 |   -7.00 2104 |  Southern Ind.
1429  Jaxson Ford               =  +0.17      110  |   -0.87 2562 |   +1.04  452 |   -5.92 2029 |  East Texas A&M
1430  Tony Duckett              =  +0.16      159  |   +0.18 1416 |   -0.02 1597 |   -1.78 1702 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Ivan Juric                =  +0.16      226  |   +0.19 1399 |   -0.03 1605 |   +7.03  958 |  Penn St.
1432  Fynn Lastring             =  +0.16       90  |   +0.38 1180 |   -0.22 1865 |   +3.62 1228 |  New Mexico
1433  Tyler Jackson             =  +0.16       63  |   +0.51 1037 |   -0.35 2049 |   -9.59 2323 |  Hampton
1434  Devyn Martin              =  +0.16       92  |   -0.23 1869 |   +0.39 1079 |   -1.38 1662 |  Lipscomb
1435  Shareef Jackson           =  +0.16      146  |   +0.34 1222 |   -0.18 1817 |   -3.70 1874 |  Lafayette
1436  Afan Trnka                =  +0.16      189  |   -0.07 1697 |   +0.23 1283 |   -7.18 2115 |  Southern Ind.
1437  Dylan Rowe                =  +0.16       72  |   +0.49 1053 |   -0.33 2014 |   +4.28 1167 |  Missouri St.
1438  Ethan Taylor              =  +0.16       81  |   -0.18 1813 |   +0.34 1147 |  +11.31  669 |  Michigan St.
1439  Filip Borovicanin         =  +0.16      213  |   -0.58 2244 |   +0.74  704 |   +6.97  961 |  Xavier
1440  Nyk Lewis                 =  +0.16      207  |   +0.38 1174 |   -0.22 1878 |   +3.92 1208 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Mike Evbagharu            =  +0.16      117  |   +0.73  845 |   -0.57 2281 |   -7.20 2119 |  North Ala.
1442  Devon Pryor               =  +0.16      123  |   -0.14 1764 |   +0.29 1205 |   -1.59 1680 |  UTRGV
1443  David Wilson              =  +0.16      128  |   -0.09 1708 |   +0.24 1274 |   -8.38 2221 |  SIUE
1444  Malchiah Marable          =  +0.15       94  |   -0.47 2135 |   +0.62  807 |   -4.27 1908 |  Central Ark.
1445  Carl Daughtery Jr.        =  +0.15      144  |   +0.44 1118 |   -0.28 1949 |   -0.78 1610 |  Kansas City
1446  Isaiah Chappell           =  +0.15      187  |   +0.09 1503 |   +0.06 1503 |   +3.42 1241 |  UC Davis
1447  Alex Constanza            =  +0.15      116  |   +0.79  790 |   -0.64 2352 |   +1.83 1376 |  Pepperdine
1448  Benicio Leons             =  +0.15       86  |   +0.58  961 |   -0.44 2142 |   -8.53 2231 |  Stonehill
1449  Tyus Parrish-Tillman      =  +0.14      175  |   -0.68 2353 |   +0.83  617 |   -1.37 1659 |  UC Riverside
1450  Jalen Kampen              =  +0.14      127  |   +0.75  821 |   -0.61 2321 |   -2.47 1769 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Ross Candelino            =  +0.14      226  |   +0.87  710 |   -0.73 2439 |   +1.54 1402 |  Fresno St.
1452  Marcus McDonald           =  +0.14       80  |   -0.23 1876 |   +0.38 1098 |  -11.50 2447 |  LSU New Orleans
1453  Davaughn Hueitt           =  +0.14       61  |   -0.11 1737 |   +0.25 1253 |   +0.12 1521 |  South Alabama
1454  Jaden Jackson             =  +0.14      245  |   +0.50 1046 |   -0.36 2060 |   +2.65 1301 |  Georgia St.
1455  Nick Townsend             =  +0.14      260  |   +0.22 1356 |   -0.08 1682 |   +5.77 1063 |  Stanford
1456  Mari Jordan               =  +0.14      137  |   +0.54 1008 |   -0.40 2093 |  -10.55 2389 |  Bethune-Cookman
1457  Aaron Bradshaw            =  +0.14       81  |   -0.25 1895 |   +0.39 1082 |  -11.84 2469 |  Tennessee St.
1458  Louis OKeefe              =  +0.14       92  |   -0.85 2548 |   +0.99  486 |   +0.60 1475 |  Princeton
1459  Rykan Woo                 =  +0.14       75  |   -0.06 1686 |   +0.20 1330 |   +1.57 1398 |  Brown
1460  Anthony Brown Jr          =  +0.14      123  |   -0.42 2079 |   +0.56  882 |  +17.13  340 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Vasileious Pourlidas      =  +0.13      100  |   +0.33 1241 |   -0.19 1827 |   +4.48 1153 |  N.C. A&T
1462  Mateen Rafiq              =  +0.13      154  |   -0.35 1996 |   +0.48  970 |   +1.26 1425 |  Cornell
1463  Austin Williford          =  +0.13      191  |   -0.62 2299 |   +0.76  691 |   +5.66 1074 |  Saint Joseph's
1464  Isaac Celiscar            =  +0.13      188  |   -0.64 2315 |   +0.78  670 |   +8.30  877 |  Baylor
1465  Manasseh Stackhouse       =  +0.13      117  |   +0.78  794 |   -0.65 2363 |   +2.60 1305 |  IU Indy
1466  Kyle Waltz                =  +0.13      113  |   +1.05  563 |   -0.92 2622 |   +6.03 1043 |  Miami (OH)
1467  Papa Amadou Kante         =  +0.13      115  |   +0.15 1449 |   -0.01 1592 |   -2.27 1749 |  Little Rock
1468  Bruce Branch III          =  +0.13      227  |   -0.33 1985 |   +0.46  996 |   +9.40  793 |  BYU
1469  Evan Stinson              =  +0.13      115  |   +0.06 1540 |   +0.07 1490 |   +4.15 1178 |  Stanford
1470  Frederik Erichsen         =  +0.13      192  |   -1.11 2722 |   +1.24  318 |   -3.76 1879 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Elidjah Savane            =  +0.13      183  |   -0.71 2382 |   +0.83  612 |   +0.01 1531 |  Ga. Southern
1472  Mantas Kocanas            =  +0.12      100  |   +0.39 1162 |   -0.27 1931 |   +5.97 1050 |  California
1473  Cale Barclay              =  +0.12      132  |   +0.46 1085 |   -0.34 2022 |  -10.41 2377 |  Southern Utah
1474  Elijah Flowers            =  +0.12       79  |   -0.29 1941 |   +0.42 1052 |   -5.60 2009 |  Holy Cross
1475  Mikhail Dulkay            =  +0.12       87  |   -0.55 2210 |   +0.67  766 |   -9.44 2308 |  Louisiana
1476  Kelvin Odih               =  +0.12      119  |   -0.29 1943 |   +0.42 1051 |   +2.74 1292 |  Fordham
1477  Jonas Boulefaa            =  +0.12       88  |   +0.75  834 |   -0.63 2336 |   +9.48  789 |  Murray St.
1478  Sam Walters               =  +0.12      140  |   +0.51 1041 |   -0.39 2085 |   -5.06 1969 |  Troy
1479  Guillaume Grotzinger      =  +0.12      176  |   +0.00 1606 |   +0.12 1439 |   +2.68 1297 |  Loyola Chicago
1480  Jaiden Glover-Toscano     =  +0.12      212  |   -0.46 2122 |   +0.58  859 |   +6.22 1025 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Amael L'Etang             =  +0.12      169  |   +0.48 1065 |   -0.36 2065 |   +3.92 1209 |  Dayton
1482  Ty Pence                  =  +0.11      160  |   -0.56 2220 |   +0.67  767 |   +4.47 1154 |  Akron
1483  Emanuel Richards          =  +0.11      128  |   -0.24 1879 |   +0.35 1133 |   +2.51 1316 |  Eastern Mich.
1484  Je'Shawn Stevenson        =  +0.11      206  |   +0.92  669 |   -0.81 2524 |   -1.79 1703 |  North Texas
1485  Anthony Parker            =  +0.11      174  |   -0.52 2185 |   +0.63  802 |   -5.95 2030 |  Delaware St.
1486  Brian Amuneke             =  +0.11      184  |   +1.15  491 |   -1.04 2730 |   +1.95 1365 |  Fresno St.
1487  Reid Ducharme             =  +0.11      228  |   +0.55  993 |   -0.44 2148 |   +0.91 1450 |  Siena
1488  Junjie Wang               =  +0.11      134  |   -0.49 2146 |   +0.60  841 |   +4.23 1171 |  Massachusetts
1489  Dallas Hobbs              =  +0.11      144  |   +0.37 1198 |   -0.26 1913 |   -0.49 1579 |  Rice
1490  Jayson Peterson           =  +0.11      108  |   -0.55 2212 |   +0.66  772 |   +2.21 1344 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Terron Garrett            =  +0.11      145  |   +0.40 1149 |   -0.30 1968 |   +3.94 1206 |  Valparaiso
1492  Sasa Ciani                =  +0.11       78  |   +0.07 1527 |   +0.04 1530 |   -4.50 1926 |  Sacramento St.
1493  Roi Behar                 =  +0.11      176  |   -0.76 2446 |   +0.86  591 |   -5.71 2015 |  Bryant
1494  Luka Savanovic            =  +0.11       69  |   +0.63  921 |   -0.52 2243 |   -2.21 1743 |  Campbell
1495  Luca Ace-Nasteski         =  +0.10       83  |   +0.08 1512 |   +0.02 1548 |   -4.29 1909 |  Harvard
1496  Jaylen Fenner             =  +0.10      230  |   -0.38 2033 |   +0.48  964 |   +4.01 1191 |  Louisiana Tech
1497  Martay Barnes             =  +0.10       79  |   +0.17 1426 |   -0.07 1672 |  +15.77  404 |  Florida St.
1498  Leif Moeller              =  +0.10      195  |   -0.15 1771 |   +0.25 1268 |   +9.65  785 |  UTEP
1499  Kareem Stagg              =  +0.10      169  |   +1.07  546 |   -0.97 2674 |   +5.44 1086 |  Georgia
1500  RJ Nance                  =  +0.10      134  |   -0.93 2590 |   +1.03  465 |   -1.81 1709 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Tey Barbour               =  +0.10      190  |   +1.17  480 |   -1.07 2759 |   -4.38 1922 |  Harvard
1502  Gasper Kocevar            =  +0.09       66  |   -0.21 1846 |   +0.30 1195 |   +3.62 1229 |  Howard
1503  Markus Pastorcic-Straun   =  +0.09       98  |   +0.52 1035 |   -0.42 2123 |   +3.33 1247 |  IU Indy
1504  Michael Walz              =  +0.09      145  |   -0.19 1823 |   +0.29 1218 |   +3.45 1240 |  Charlotte
1505  Arturo Dean               =  +0.09      214  |   +0.46 1081 |   -0.37 2068 |   +0.75 1461 |  UCF
1506  Jaylen Alexander          =  +0.09      130  |   -0.82 2519 |   +0.91  549 |   -1.56 1677 |  Kansas St.
1507  Kaleb Banks               =  +0.09      100  |   -0.33 1982 |   +0.42 1036 |   +0.45 1492 |  Tulsa
1508  Paul Jones III            =  +0.09      131  |   -0.09 1707 |   +0.18 1361 |   +4.00 1193 |  James Madison
1509  Kam Craft                 =  +0.09      234  |   +0.74  835 |   -0.66 2372 |   +9.72  774 |  Georgia Tech
1510  Assane Diop               =  +0.09      175  |   +0.41 1142 |   -0.33 2006 |   -0.27 1557 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Louis Hutchinson          =  +0.09      104  |   -0.19 1821 |   +0.28 1237 |  -11.95 2478 |  West Ga.
1512  Jace Posey                =  +0.09      127  |   +0.23 1345 |   -0.14 1768 |   -1.61 1685 |  UTRGV
1513  Riley Jacobs              =  +0.09      199  |   +0.48 1061 |   -0.40 2090 |  -10.64 2394 |  UMBC
1514  Mason Lee                 =  +0.09      161  |   +0.36 1208 |   -0.27 1939 |   -3.30 1832 |  North Florida
1515  Trent Sisley              =  +0.08       87  |   +0.50 1045 |   -0.42 2121 |  +12.48  587 |  Indiana
1516  Brandon Jennings          =  +0.08      174  |   +1.07  540 |   -0.99 2689 |   +1.97 1364 |  VCU
1517  Malick Diallo             =  +0.08       91  |   -0.80 2494 |   +0.88  575 |   +1.92 1367 |  Loyola Chicago
1518  Hamoudy Mashhour          =  +0.08      126  |   -0.02 1627 |   +0.10 1460 |  -15.33 2667 |  Oakland
1519  Sheek Pearson             =  +0.08       68  |   +0.12 1475 |   -0.04 1628 |   +5.47 1083 |  Saint Louis
1520  Avery Thomas II           =  +0.08      146  |   +0.06 1539 |   +0.02 1550 |   +0.27 1509 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Edir Ortiz                =  +0.08      129  |   +0.87  714 |   -0.79 2500 |   -0.05 1544 |  Purdue Fort Wayne
1522  Khalil London             =  +0.08      144  |   +0.55 1001 |   -0.47 2183 |  -16.89 2730 |  ULM
1523  Jaden Bailes              =  +0.08      124  |   +0.46 1082 |   -0.39 2083 |   +5.45 1085 |  Seattle U
1524  Justin Johnson            =  +0.08      179  |   -0.76 2454 |   +0.84  603 |   -6.72 2085 |  LIU
1525  Davian Williams           =  +0.08      135  |   +0.07 1528 |   +0.01 1570 |  -15.11 2652 |  Prairie View
1526  Zack Davidson             =  +0.08      137  |   +0.12 1471 |   -0.05 1637 |   +2.42 1326 |  Hawaii
1527  Joshua Skinner            =  +0.07      105  |   -0.80 2498 |   +0.88  583 |   -6.40 2062 |  LIU
1528  Jonathan Moss             =  +0.07       70  |   -0.67 2342 |   +0.74  698 |   -0.98 1625 |  App State
1529  Danny Delgardo III        =  +0.07      169  |   -0.85 2536 |   +0.92  545 |   +2.37 1335 |  N.C. A&T
1530  Shane Cherry              =  +0.07      140  |   +0.28 1286 |   -0.21 1858 |   -6.21 2053 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Josiah LeGree             =  +0.07      107  |   +0.55  996 |   -0.48 2198 |   +0.80 1455 |  UTSA
1532  Brady MacAdams            =  +0.07       85  |   -0.35 1997 |   +0.42 1049 |   -0.50 1583 |  Marist
1533  Nedas Raupelis            =  +0.07      128  |   +0.26 1306 |   -0.20 1838 |   +9.27  802 |  Rhode Island
1534  Josh Jones                =  +0.07      141  |   -0.46 2131 |   +0.53  918 |   +0.30 1506 |  North Dakota
1535  Abdullah Ahmed            =  +0.07       81  |   -1.39 2896 |   +1.46  226 |   +3.62 1230 |  Massachusetts
1536  Moussa Konare             =  +0.07      102  |   -0.46 2119 |   +0.53  928 |   -3.12 1823 |  Western Ky.
1537  Will Shaver               =  +0.07      130  |   +0.05 1555 |   +0.01 1558 |   +0.42 1498 |  Samford
1538  Charlie Dimmock           =  +0.07       69  |   +0.19 1394 |   -0.13 1749 |   -6.26 2058 |  Denver
1539  Denis Badalau             =  +0.06       85  |   -0.36 2010 |   +0.43 1030 |   +3.32 1249 |  Towson
1540  Kevon Vanderhorst         =  +0.06      246  |   -1.35 2879 |   +1.42  238 |   -0.93 1619 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Jabri Fitzpatrick         =  +0.06      150  |   +0.51 1036 |   -0.45 2161 |   +1.60 1395 |  Eastern Mich.
1542  Benjamin Thornbrue        =  +0.06      145  |   -0.53 2190 |   +0.59  845 |   -2.53 1777 |  Bradley
1543  Gavin Headings            =  +0.06       96  |   +0.65  912 |   -0.59 2302 |   -6.08 2042 |  Cleveland St.
1544  Erwann Bussing            =  +0.06      100  |   -0.31 1958 |   +0.36 1120 |   -0.81 1611 |  UAlbany
1545  Owen Bronston, Jr.        =  +0.05       85  |   +0.53 1015 |   -0.48 2201 |   -6.02 2035 |  Cleveland St.
1546  Tyran Mason               =  +0.05      168  |   -0.60 2274 |   +0.66  776 |   -2.13 1736 |  ETSU
1547  Ian Inman                 =  +0.05      162  |   -0.22 1861 |   +0.28 1230 |   +1.17 1435 |  Colorado
1548  Oskar Giltay              =  +0.05      101  |   -0.63 2309 |   +0.69  754 |   +4.74 1134 |  UConn
1549  Cam Ryans                 =  +0.05      111  |   +0.03 1572 |   +0.02 1555 |   -4.33 1915 |  Austin Peay
1550  Isaiah Miranda            =  +0.05       83  |   -0.50 2155 |   +0.55  899 |  -10.99 2417 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Didier Maleng             =  +0.05       71  |   -0.43 2088 |   +0.48  973 |   -6.15 2046 |  Southern Ind.
1552  Caden Powell              =  +0.05      142  |   -0.32 1969 |   +0.37 1112 |   +7.34  939 |  Baylor
1553  Noah Mendy                =  +0.05      147  |   -0.13 1750 |   +0.18 1366 |   +4.27 1168 |  FIU
1554  Josiah Shackelford        =  +0.05      187  |   +1.36  375 |   -1.32 2890 |   +2.01 1361 |  Bowling Green
1555  Ryan Blount               =  +0.05       99  |   -0.44 2099 |   +0.49  960 |   -5.64 2012 |  Tulane
1556  Kaiden Bailey             =  +0.05       89  |   +0.35 1211 |   -0.31 1983 |  +11.73  638 |  Georgia Tech
1557  Niko Bundalo              =  +0.05      101  |   -0.70 2378 |   +0.75  696 |   +1.20 1431 |  UT Arlington
1558  Alex Harper               =  +0.05       98  |   -0.17 1803 |   +0.22 1296 |   -4.08 1897 |  Charleston So.
1559  Chaze Harris              =  +0.04      122  |   +0.21 1368 |   -0.17 1795 |   +0.79 1457 |  Charlotte
1560  Mikhail Pocknett          =  +0.04      150  |   -0.16 1790 |   +0.21 1318 |  -13.13 2540 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Jaden Tengan              =  +0.04      186  |   +1.30  410 |   -1.26 2864 |   -7.76 2162 |  Long Beach St.
1562  Sebastian Mack            =  +0.04      230  |   +0.57  974 |   -0.53 2250 |   -0.65 1598 |  UNLV
1563  Jaylen Colon              =  +0.04      224  |   -0.04 1658 |   +0.08 1480 |   -0.25 1553 |  App State
1564  Kenyon Giles              =  +0.04      198  |   +0.46 1086 |   -0.42 2112 |   +5.71 1070 |  Wichita St.
1565  Kent Jackson              =  +0.04      230  |   -0.52 2187 |   +0.56  874 |   -7.47 2144 |  North Florida
1566  Zyree Collins             =  +0.04      174  |   -0.64 2311 |   +0.68  760 |   -4.15 1902 |  Austin Peay
1567  Mason Blazer              =  +0.04      134  |   +0.38 1176 |   -0.34 2027 |   +2.69 1296 |  FIU
1568  Kendyl Sanders            =  +0.04       71  |   +0.45 1096 |   -0.41 2107 |   +6.02 1044 |  Mississippi St.
1569  Alex Godley               =  +0.04      130  |   +0.41 1145 |   -0.37 2074 |   -3.47 1850 |  West Florida
1570  Jason Singleton           =  +0.03      138  |   +0.23 1342 |   -0.20 1837 |   -3.85 1886 |  Harvard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Deuce Jones               =  +0.03      186  |   +0.46 1088 |   -0.42 2118 |   +3.02 1266 |  UAB
1572  Momo Nkugwa               =  +0.03      154  |   +0.90  686 |   -0.86 2576 |   -1.96 1721 |  Vermont
1573  Dwayne Aristode           =  +0.03       79  |   +0.72  859 |   -0.68 2397 |   +4.15 1177 |  Oregon
1574  O'Marion Harvey           =  +0.03       86  |   +0.21 1372 |   -0.18 1806 |   -8.38 2220 |  Monmouth
1575  Cade Bennett              =  +0.03      111  |   +1.00  611 |   -0.97 2676 |   -8.28 2205 |  Northern Ariz.
1576  Malachi Palmer            =  +0.03       67  |   -0.31 1964 |   +0.34 1145 |  +11.43  663 |  Minnesota
1577  Elías Pálsson             =  +0.03       74  |   +0.20 1390 |   -0.17 1799 |  -11.07 2423 |  Detroit Mercy
1578  Jaiden Martin             =  +0.03      108  |   +0.28 1294 |   -0.25 1899 |   +0.07 1526 |  Eastern Mich.
1579  Saxton Simley             =  +0.02       94  |   +0.05 1556 |   -0.03 1603 |   +2.14 1354 |  N.C. A&T
1580  Tiger Cuff                =  +0.02       82  |   -0.71 2393 |   +0.74  706 |   +1.89 1372 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Chad Moodie               =  +0.02      161  |   +0.07 1532 |   -0.04 1630 |   +0.02 1528 |  App State
1582  Kevin Overton             =  +0.02      141  |   -0.68 2351 |   +0.70  737 |   +3.97 1201 |  Auburn
1583  Wei Lin                   =  +0.02       99  |   +0.63  924 |   -0.61 2318 |   +5.25 1097 |  Oregon
1584  Kai Shinholster           =  +0.02       70  |   -0.45 2116 |   +0.47  984 |   +9.67  779 |  Minnesota
1585  JJ Gray                   =  +0.02      118  |   +0.43 1126 |   -0.41 2101 |   -8.92 2269 |  Long Beach St.
1586  Cole McCormick            =  +0.02      138  |   -0.00 1612 |   +0.02 1553 |   -5.12 1973 |  Central Ark.
1587  Martin Giant              =  +0.02       60  |   +0.71  871 |   -0.69 2400 |   -5.10 1972 |  UNC Greensboro
1588  Jerry Ashley Jr.          =  +0.02      194  |   +0.28 1292 |   -0.26 1921 |   -5.32 1980 |  Navy
1589  Chendall Weaver           =  +0.02       96  |   +0.91  679 |   -0.89 2598 |   +8.58  862 |  Houston
1590  Ray Cuevas                =  +0.02      160  |   -1.39 2893 |   +1.41  242 |   -1.65 1690 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Samuel Nosakhare          =  +0.01      164  |   +0.04 1571 |   -0.02 1598 |  -11.16 2427 |  Gardner-Webb
1592  Tianhao (Howie) Wu        =  +0.01       65  |   +0.38 1185 |   -0.36 2064 |  -17.44 2754 |  Mississippi Val.
1593  Makuei Riek               =  +0.01      151  |   -1.10 2713 |   +1.11  397 |   -1.60 1684 |  Evansville
1594  Eli Pippins               =  +0.01      140  |   -0.21 1847 |   +0.22 1302 |  -18.89 2809 |  Mississippi Val.
1595  Maki Johnson              =  +0.01      117  |   +0.37 1193 |   -0.36 2056 |   -0.37 1567 |  ETSU
1596  Aleks Szymczyk            =  +0.01       73  |   -0.05 1665 |   +0.05 1511 |   +1.13 1437 |  UC Davis
1597  James O'Donnell           =  +0.00       99  |   -0.20 1832 |   +0.20 1326 |   -2.00 1724 |  Portland
1598  Kareem Watson             =  +0.00      112  |   -0.28 1924 |   +0.28 1226 |  -16.12 2696 |  Wagner
1599  Julius Thedford           =  +0.00      113  |   +0.44 1115 |   -0.44 2146 |   +1.52 1404 |  Memphis
1600  Isaiah Walter             =  -0.00      169  |   -0.52 2183 |   +0.52  938 |   +2.61 1304 |  UMass Lowell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Oskar Stumer              =  -0.00      121  |   -0.02 1632 |   +0.02 1549 |   -8.91 2266 |  Denver
1602  Tijan Saine Jr.           =  -0.00      198  |   +0.09 1508 |   -0.09 1689 |   +3.23 1251 |  FIU
1603  Aaron Ekwere              =  -0.00      195  |   +0.12 1478 |   -0.12 1735 |   -1.34 1655 |  The Citadel
1604  Jacob Meyer               =  -0.00      240  |   +0.01 1593 |   -0.02 1595 |   +2.20 1346 |  Georgia St.
1605  Eren Banks                =  -0.01      178  |   +0.14 1452 |   -0.15 1776 |   +0.00 1535 |  App State
1606  Noah Feddersen            =  -0.01      201  |   -0.37 2023 |   +0.37 1110 |   -0.01 1537 |  Colorado
1607  Devin Brown               =  -0.01       75  |   -0.86 2555 |   +0.85  597 |   -0.65 1597 |  Alabama A&M
1608  Brenden Moss              =  -0.01       69  |   -0.05 1666 |   +0.04 1528 |   -5.48 1994 |  Kent St.
1609  Ladji Coulibaly           =  -0.01       87  |   -0.16 1785 |   +0.15 1403 |   +5.05 1117 |  Seattle U
1610  Anthony Thompson          =  -0.01      137  |   -0.18 1811 |   +0.17 1375 |   +6.34 1015 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Kennedy Okpara            =  -0.01       70  |   +0.34 1228 |   -0.35 2043 |   -2.21 1741 |  Lipscomb
1612  Filip Malesevic           =  -0.01       78  |   +0.55  997 |   -0.56 2274 |  +12.34  598 |  Arizona St.
1613  Madden Collins            =  -0.01      206  |   +0.99  613 |   -1.01 2708 |   -1.20 1643 |  American
1614  Dante Censori-Hercules    =  -0.01      113  |   -0.49 2154 |   +0.48  971 |   -2.08 1730 |  Portland
1615  Gage Lattimore            =  -0.01       91  |   -0.86 2549 |   +0.84  602 |   +1.31 1421 |  James Madison
1616  Anthony Robinson          =  -0.02      136  |   +1.17  478 |   -1.19 2824 |   +1.57 1399 |  Pepperdine
1617  Sash Gavalyugov           =  -0.02      227  |   +0.66  901 |   -0.67 2385 |   +4.31 1165 |  Santa Clara
1618  Jarne Elouna Eyenga       =  -0.02       82  |   +1.03  588 |   -1.05 2736 |   -1.78 1701 |  Rice
1619  Ethan Croley              =  -0.02      202  |   +1.43  348 |   -1.44 2947 |   -4.86 1954 |  Jacksonville St.
1620  Elijah Mahi               =  -0.02      195  |   +0.75  828 |   -0.77 2480 |   +4.57 1147 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Jaret Valencia            =  -0.02       65  |   -0.27 1917 |   +0.25 1264 |   +3.09 1261 |  Wichita St.
1622  Jaden Daughtry            =  -0.02      128  |   +0.38 1172 |   -0.40 2097 |   +0.61 1473 |  Stony Brook
1623  Bryce Ford                =  -0.02      101  |   +0.76  815 |   -0.78 2497 |   +9.08  820 |  Arizona St.
1624  Beau Billingsley          =  -0.02       70  |   -0.67 2335 |   +0.64  789 |  -10.86 2408 |  A&M-Corpus Christi
1625  Hudson Franz              =  -0.02      187  |   -0.92 2585 |   +0.89  570 |   -4.05 1894 |  Maine
1626  Keller Hanson             =  -0.03       63  |   -1.16 2766 |   +1.14  374 |   -2.65 1787 |  NIU
1627  Antonio Dorn              =  -0.03       69  |   +0.06 1536 |   -0.09 1690 |   +9.88  765 |  Wake Forest
1628  Jeremiah Quigley          =  -0.03      222  |   -0.11 1736 |   +0.09 1475 |   -1.13 1634 |  Binghamton
1629  Felipe Minzer             =  -0.03      143  |   -0.82 2510 |   +0.78  664 |   -4.79 1945 |  Austin Peay
1630  Mister Dean               =  -0.03       67  |   -0.32 1972 |   +0.28 1221 |   -4.84 1951 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Zoom Diallo               =  -0.04      185  |   -0.39 2038 |   +0.35 1134 |   +1.53 1403 |  Kentucky
1632  Gioacchino Panzini        =  -0.04       70  |   -0.43 2094 |   +0.39 1075 |   +0.57 1480 |  Cornell
1633  Derek Rollins             =  -0.04       84  |   +0.18 1417 |   -0.22 1871 |  -10.52 2387 |  Lindenwood
1634  Johnny Kinziger           =  -0.04      217  |   +0.90  685 |   -0.94 2646 |   -3.35 1838 |  Illinois St.
1635  JJ Kelly                  =  -0.04      150  |   -0.40 2055 |   +0.36 1123 |   +1.90 1371 |  UTSA
1636  Josh Pascarelli           =  -0.05      243  |   +0.53 1025 |   -0.57 2283 |   -0.62 1593 |  Colorado St.
1637  Colton Watson             =  -0.05       74  |   -0.22 1858 |   +0.17 1371 |   -4.83 1950 |  Lehigh
1638  Jase Butler               =  -0.05      259  |   +0.58  964 |   -0.63 2340 |   -0.76 1606 |  Colorado St.
1639  Sano Rutatika             =  -0.05      120  |   +0.41 1140 |   -0.46 2178 |   -2.09 1733 |  West Florida
1640  Tayeshaun Smith           =  -0.05       84  |   -0.31 1957 |   +0.25 1254 |   -7.09 2109 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Tyrell Ward               =  -0.05       64  |   -0.25 1894 |   +0.20 1329 |   +3.11 1258 |  VCU
1642  Luke Laczkowski           =  -0.05       67  |   -0.05 1664 |   -0.01 1583 |   +2.42 1328 |  Saint Louis
1643  Larry Johnson             =  -0.06      119  |   +0.04 1565 |   -0.10 1708 |   -3.33 1837 |  McNeese
1644  James Graham              =  -0.06      179  |   -0.09 1712 |   +0.03 1533 |   +0.18 1518 |  Alabama A&M
1645  EJ Vernon                 =  -0.06      104  |   -0.77 2464 |   +0.71  722 |   +1.92 1368 |  Boston U.
1646  Tyler Mrus                =  -0.06      173  |   +0.14 1450 |   -0.21 1848 |   -1.59 1682 |  The Citadel
1647  Ryan Sabol                =  -0.06       60  |   +0.11 1483 |   -0.18 1809 |   +7.23  947 |  Providence
1648  DJ Sandi                  =  -0.06       64  |   -1.65 3002 |   +1.59  180 |   -4.20 1903 |  American
1649  Kaleb Glenn               =  -0.06      104  |   -1.11 2723 |   +1.05  447 |  +10.46  733 |  Michigan St.
1650  Jaquan Womack             =  -0.06      262  |   +0.45 1091 |   -0.52 2237 |   +3.40 1245 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Jose Roberto Tanchyn      =  -0.06      133  |   +0.27 1297 |   -0.34 2024 |   +5.74 1065 |  San Diego
1652  Cole Crissman             =  -0.06       88  |   -0.97 2618 |   +0.90  557 |   -1.86 1715 |  Ga. Southern
1653  Luke Hunger               =  -0.07      144  |   +0.89  698 |   -0.95 2660 |   +7.49  932 |  Boston College
1654  Sammie Yeanay             =  -0.07      147  |   -0.60 2277 |   +0.54  913 |   +7.36  937 |  California
1655  B.B. Knight               =  -0.07       83  |   -0.23 1863 |   +0.16 1393 |   -1.52 1674 |  UTRGV
1656  Chad Cook                 =  -0.07       90  |   -1.46 2924 |   +1.39  250 |   +0.00 1536 |  Richmond
1657  Zamoku Weluche-Ume        =  -0.07       88  |   -0.38 2032 |   +0.31 1182 |   +0.42 1497 |  Old Dominion
1658  Josiah Dotzler            =  -0.07      197  |   +0.65  909 |   -0.72 2434 |   +0.47 1491 |  South Dakota
1659  Steele Venters            =  -0.08      132  |   +0.81  775 |   -0.88 2591 |   +4.00 1196 |  Washington
1660  Jaden Alexander           =  -0.08      209  |   +0.63  926 |   -0.70 2416 |   +1.32 1420 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Kevin Paul Jr.            =  -0.08       88  |   +0.19 1397 |   -0.27 1934 |   +2.20 1345 |  Alabama A&M
1662  Samson Reilly             =  -0.08      117  |   +0.85  737 |   -0.93 2628 |   -8.08 2186 |  Sacred Heart
1663  Roddie Anderson III       =  -0.08      188  |   +0.33 1235 |   -0.41 2105 |   +4.44 1156 |  Seton Hall
1664  Jon Mekonnen              =  -0.08      167  |   +0.98  622 |   -1.06 2750 |   +1.10 1440 |  South Dakota St.
1665  Brandin Cummings          =  -0.08       87  |   +0.78  795 |   -0.86 2574 |   -3.14 1826 |  Memphis
1666  Misha Bednostin           =  -0.08       85  |   -0.77 2469 |   +0.69  745 |   -6.20 2052 |  Lafayette
1667  Sawyer Dotson             =  -0.08       81  |   -0.41 2069 |   +0.33 1159 |  -10.94 2413 |  Lipscomb
1668  AJ Casey                  =  -0.08      106  |   +0.08 1515 |   -0.16 1792 |   +0.86 1453 |  Evansville
1669  Rashaan Mbemba            =  -0.09      126  |   -0.39 2049 |   +0.31 1183 |   -1.17 1639 |  Colorado St.
1670  Youssouf Traore           =  -0.09      121  |   +0.31 1258 |   -0.40 2095 |  +10.17  748 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Darius Adams              =  -0.09      157  |   -0.44 2103 |   +0.35 1126 |  +12.15  613 |  NC State
1672  Katrelle Harmon           =  -0.09      158  |   -0.29 1932 |   +0.20 1333 |   +6.23 1024 |  Creighton
1673  Thomas Bassong            =  -0.09      168  |   -0.19 1825 |   +0.10 1454 |   +4.61 1144 |  Mississippi St.
1674  Cam'Ron Fletcher          =  -0.09      144  |   -0.71 2398 |   +0.62  815 |  +10.01  757 |  High Point
1675  Joe Sayler                =  -0.09      201  |   +0.65  911 |   -0.74 2455 |   +0.96 1449 |  South Dakota St.
1676  Youssouf Singare          =  -0.10      105  |   -1.22 2801 |   +1.12  387 |  -18.85 2806 |  Wagner
1677  Jasraj Gill               =  -0.10      166  |   -0.10 1718 |   +0.00 1576 |   -4.76 1942 |  Lafayette
1678  Howie Keene               =  -0.10      141  |   -0.48 2143 |   +0.38 1096 |   -3.49 1854 |  Montana St.
1679  Ognjen Stankovic          =  -0.10      206  |   -0.38 2026 |   +0.28 1229 |   -5.05 1968 |  Manhattan
1680  Jaden Winston             =  -0.10      195  |   -0.35 2000 |   +0.25 1263 |   +5.30 1091 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  KJ Torbert                =  -0.10       60  |   +0.71  865 |   -0.81 2531 |   -0.52 1585 |  Bowling Green
1682  Damarion Winston          =  -0.10       77  |   -1.53 2957 |   +1.43  233 |  -11.69 2460 |  A&M-Corpus Christi
1683  Jaden Ghoreishi           =  -0.10       66  |   -1.03 2665 |   +0.93  531 |   +3.95 1204 |  Colorado St.
1684  Preston Turner            =  -0.11      116  |   -1.65 2999 |   +1.54  196 |   +0.87 1452 |  UTSA
1685  Eli Sancomb               =  -0.11      257  |   +0.69  874 |   -0.80 2519 |   +0.38 1502 |  Liberty
1686  Max Pikaar                =  -0.11      218  |   +0.72  851 |   -0.83 2547 |   +0.73 1464 |  Southern Ill.
1687  Chudi Dioramma            =  -0.11       99  |   +0.18 1415 |   -0.29 1963 |   +1.97 1363 |  CSU Bakersfield
1688  Alton Hamilton IV         =  -0.11      172  |   -0.49 2151 |   +0.38 1093 |  -10.07 2354 |  Eastern Wash.
1689  Babacar Faye              =  -0.11       70  |   -0.59 2257 |   +0.48  979 |   +1.06 1444 |  Utah
1690  Kordrick Turner           =  -0.11      127  |   -0.45 2117 |   +0.34 1144 |   -7.24 2122 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Josh Lowe                 =  -0.11      141  |   -0.13 1754 |   +0.02 1556 |   -5.41 1990 |  Eastern Ky.
1692  Brett Freeman             =  -0.12       86  |   -0.14 1769 |   +0.03 1544 |   -4.32 1914 |  Tarleton St.
1693  Clen David Jacob Moore    =  -0.12       87  |   +0.11 1487 |   -0.23 1880 |   -4.34 1917 |  Merrimack
1694  Jerimiyah Smith           =  -0.12       75  |   -0.39 2044 |   +0.27 1239 |   +2.70 1294 |  UT Arlington
1695  Quintero Barnett          =  -0.12      223  |   -0.29 1931 |   +0.17 1382 |   -0.97 1623 |  Middle Tenn.
1696  Amarri Monroe             =  -0.12      133  |   +0.75  819 |   -0.88 2585 |   +5.20 1103 |  Syracuse
1697  Torrey Brooks Jr          =  -0.12      120  |   -0.53 2189 |   +0.41 1062 |   -8.33 2213 |  Monmouth
1698  Quentin Heady             =  -0.12      107  |   +1.16  486 |   -1.28 2875 |  -12.30 2492 |  Bethune-Cookman
1699  Christian Nitu            =  -0.12       71  |   +0.04 1568 |   -0.16 1791 |   -2.21 1742 |  McNeese
1700  Yohann Sissoko            =  -0.12       74  |   -0.60 2273 |   +0.48  980 |   -5.41 1991 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Jordan Marsh              =  -0.12      106  |   -0.39 2046 |   +0.27 1243 |   +0.76 1459 |  Temple
1702  Riley Kugel               =  -0.13      182  |   +0.42 1133 |   -0.54 2262 |   +1.68 1386 |  UCF
1703  Kam Burton                =  -0.13      172  |   +1.55  282 |   -1.68 3017 |   -3.09 1821 |  La Salle
1704  Leroy Kelly IV            =  -0.13      170  |   -0.59 2256 |   +0.46  999 |   -5.13 1974 |  Tarleton St.
1705  Jack Riley                =  -0.13      221  |   -0.00 1616 |   -0.13 1746 |   -4.46 1924 |  Western Ill.
1706  Ethan Sage                =  -0.13      110  |   +0.16 1433 |   -0.29 1966 |   +0.11 1524 |  Belmont
1707  David Torresani           =  -0.13       80  |   -1.84 3054 |   +1.71  144 |   +7.13  952 |  San Diego St.
1708  Joseph Hunter             =  -0.13      103  |   +0.20 1382 |   -0.33 2019 |  -18.64 2795 |  Southern U.
1709  Christian Winborne        =  -0.13      138  |   +0.20 1380 |   -0.34 2023 |   -3.45 1849 |  Nicholls
1710  Tim Franks                =  -0.13      218  |   -0.23 1865 |   +0.09 1466 |   +0.52 1487 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Max Alexander             =  -0.14      128  |   +0.11 1484 |   -0.25 1901 |   +3.88 1214 |  Houston Christian
1712  Connor Dubsky             =  -0.14      175  |   +1.14  498 |   -1.27 2870 |   -6.23 2056 |  UNC Asheville
1713  Kachi Nzeh                =  -0.14      166  |   -0.36 2005 |   +0.22 1303 |   -6.04 2036 |  Delaware
1714  Isaiah Langham            =  -0.14      154  |   -0.03 1648 |   -0.11 1728 |   -1.77 1700 |  Brown
1715  Eze Wali                  =  -0.14      145  |   -0.08 1704 |   -0.06 1657 |   -2.39 1759 |  West Florida
1716  Boubacar Djigo            =  -0.14       75  |   -0.21 1849 |   +0.06 1499 |   +4.26 1170 |  Marshall
1717  BJ Omot                   =  -0.15      150  |   -0.47 2139 |   +0.33 1161 |   -4.81 1947 |  CSUN
1718  Roger Fabrega Urpina      =  -0.15      219  |   +0.91  676 |   -1.06 2746 |   +0.40 1501 |  Fresno St.
1719  Justin McBride            =  -0.15       82  |   +0.39 1158 |   -0.54 2261 |   +1.32 1419 |  Kentucky
1720  Demarion Burch            =  -0.15       70  |   +0.11 1485 |   -0.26 1917 |  -10.42 2378 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Malek Gomma               =  -0.15      122  |   -0.19 1824 |   +0.04 1520 |   +1.63 1391 |  Utah
1722  Gus Etchison              =  -0.15      145  |   +0.53 1027 |   -0.68 2386 |   -0.04 1543 |  IU Indy
1723  Kellen Robinson           =  -0.15       71  |   -0.33 1983 |   +0.18 1364 |   -8.93 2274 |  Lindenwood
1724  Aaron Womack III          =  -0.15      105  |   -0.99 2633 |   +0.83  613 |  -11.77 2463 |  Milwaukee
1725  Drew Haffner              =  -0.16       88  |   +0.48 1063 |   -0.64 2349 |   -5.36 1983 |  Abilene Christian
1726  Amari McCottry            =  -0.16      203  |   -1.15 2757 |   +1.00  485 |   +1.19 1433 |  Saint Louis
1727  Eternity Eguagie          =  -0.16      159  |   +0.27 1298 |   -0.43 2129 |   +0.34 1504 |  Rice
1728  Issac Williamson          =  -0.16      131  |   -1.20 2791 |   +1.04  451 |   -3.36 1842 |  UNLV
1729  Lucas Hobin               =  -0.16      205  |   +1.13  507 |   -1.29 2876 |   -2.37 1756 |  Air Force
1730  Daylon Dickerson          =  -0.16      122  |   -0.02 1629 |   -0.14 1765 |   -2.15 1739 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Riley Massey              =  -0.16      223  |   -0.10 1727 |   -0.06 1655 |   -4.48 1925 |  North Dakota St.
1732  Brice Dessert             =  -0.17      142  |   -0.12 1741 |   -0.05 1640 |  +12.25  607 |  LSU
1733  Jamal Sumlin              =  -0.17      130  |   +0.10 1492 |   -0.27 1929 |   -6.53 2073 |  Kent St.
1734  Chansey Willis Jr.        =  -0.17      150  |   +0.16 1436 |   -0.33 2005 |   -6.11 2044 |  Kent St.
1735  Ryan Kalambay             =  -0.17       95  |   -0.79 2488 |   +0.62  806 |   +2.95 1280 |  St. Bonaventure
1736  Peter Da Cruz             =  -0.17       83  |   +0.31 1257 |   -0.48 2203 |  -10.11 2358 |  Hampton
1737  Tyler Rolison             =  -0.17      220  |   +0.39 1165 |   -0.56 2276 |  -11.75 2462 |  Southeastern La.
1738  Sami Pissis               =  -0.18      179  |   -0.09 1705 |   -0.09 1693 |   -0.30 1561 |  Alabama A&M
1739  Myles Walker              =  -0.18       96  |   -0.16 1791 |   -0.02 1594 |   +0.02 1530 |  Nevada
1740  Alex Mack                 =  -0.18      106  |   -0.56 2218 |   +0.38 1097 |   -9.86 2344 |  Canisius


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Jah Hatchett              =  -0.18      147  |   +0.30 1270 |   -0.48 2197 |   +0.33 1505 |  Fairfield
1742  Stephen Williams          =  -0.18      218  |   +0.82  765 |   -0.99 2694 |   -0.34 1565 |  South Alabama
1743  Rodrigo Farias            =  -0.18       96  |   -0.01 1618 |   -0.17 1803 |   -2.09 1732 |  West Florida
1744  Fredy-Salam Sylla         =  -0.18      143  |   -0.30 1945 |   +0.12 1438 |   -8.07 2185 |  Southern Ind.
1745  Chase Konieczny           =  -0.18      186  |   +0.71  862 |   -0.90 2605 |   -5.99 2033 |  FGCU
1746  Jaxon Richardson          =  -0.18      125  |   +0.28 1290 |   -0.46 2175 |   +5.07 1116 |  Alabama
1747  Tiefing Diawara           =  -0.18       71  |   +0.75  832 |   -0.93 2631 |   +5.67 1073 |  South Fla.
1748  Vincent Delano            =  -0.18      153  |   -0.19 1826 |   +0.01 1565 |  -10.46 2384 |  Northern Colo.
1749  Bryson Lucas              =  -0.19      184  |   +1.41  356 |   -1.60 2993 |   -6.23 2057 |  FGCU
1750  Keegan Harvey             =  -0.19      209  |   -1.98 3074 |   +1.79  122 |   -5.47 1993 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Kai Simpson               =  -0.19      190  |   -0.33 1980 |   +0.14 1410 |   -8.68 2248 |  Northwestern St.
1752  Mason Jones               =  -0.19      150  |   -0.60 2278 |   +0.41 1054 |   -6.68 2081 |  Ball St.
1753  Pace Prosser              =  -0.19      309  |   +1.04  578 |   -1.23 2847 |   +0.18 1519 |  Siena
1754  Kota Suttle Jr.           =  -0.19      102  |   -0.46 2127 |   +0.27 1241 |   -3.07 1819 |  UNLV
1755  Kameron Tinsley           =  -0.19      145  |   +0.44 1111 |   -0.64 2351 |   +0.12 1522 |  IU Indy
1756  Amani Lyles               =  -0.20       86  |   -0.15 1779 |   -0.04 1632 |   +6.00 1047 |  Cincinnati
1757  Deng Deng                 =  -0.20       69  |   +0.00 1610 |   -0.20 1839 |   -2.42 1762 |  Utah Valley
1758  Elhadji Diallo            =  -0.20       95  |   -1.57 2980 |   +1.37  259 |   +0.81 1454 |  UMass Lowell
1759  Kaden Tate                =  -0.20      165  |   -1.14 2743 |   +0.94  527 |   -4.80 1946 |  North Dakota St.
1760  Filip Brankovic           =  -0.20       85  |   -0.84 2533 |   +0.64  793 |   +5.23 1099 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Troy Henderson            =  -0.20       97  |   -0.21 1852 |   +0.01 1563 |   +6.20 1027 |  Tennessee
1762  Sebastian Akins           =  -0.20      125  |   -0.67 2338 |   +0.47  991 |   -1.58 1679 |  Washington St.
1763  Jermaine Washington       =  -0.20      170  |   -0.01 1619 |   -0.19 1830 |   -7.11 2112 |  New Mexico St.
1764  Leandro Gysel             =  -0.20      148  |   -0.82 2508 |   +0.61  822 |  -11.36 2432 |  Le Moyne
1765  Nino Carter-Smith         =  -0.20       73  |   +0.26 1313 |   -0.46 2176 |   -4.21 1904 |  NIU
1766  Malachi Moreno            =  -0.21      163  |   +1.33  392 |   -1.53 2972 |   +1.43 1413 |  Kentucky
1767  Pape N'Diaye              =  -0.21       97  |   -0.91 2582 |   +0.70  734 |   -4.13 1900 |  Kansas St.
1768  Zach Kinziger             =  -0.21       86  |   +0.29 1282 |   -0.50 2212 |   +6.55  997 |  Wisconsin
1769  Isaiah Buckley            =  -0.21       74  |   -0.83 2526 |   +0.62  809 |   -9.82 2341 |  N.C. Central
1770  Caden Harris              =  -0.21       86  |   -0.13 1751 |   -0.08 1685 |  -11.16 2426 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  RJ Greer                  =  -0.21      139  |   +0.65  903 |   -0.87 2579 |   -3.74 1878 |  UNC Greensboro
1772  Josh Scott                =  -0.21      121  |   -0.14 1761 |   -0.08 1676 |   -8.54 2232 |  Lipscomb
1773  Connor Teasley            =  -0.21       80  |   +0.22 1358 |   -0.43 2130 |  -15.87 2688 |  Bethune-Cookman
1774  Curtis Stinson Jr.        =  -0.22      179  |   -0.93 2593 |   +0.72  718 |   -9.18 2287 |  Cleveland St.
1775  TJ Nadeau                 =  -0.22      200  |   -0.18 1804 |   -0.04 1629 |   -4.24 1906 |  Tulane
1776  Najimi George             =  -0.22       72  |   -0.11 1732 |   -0.11 1727 |   -1.77 1699 |  Samford
1777  Isaac Taveras             =  -0.22      187  |   -0.78 2485 |   +0.57  873 |   -2.84 1798 |  Southern Miss.
1778  Jack Daugherty            =  -0.22       83  |   -0.24 1886 |   +0.02 1546 |   -2.07 1729 |  NIU
1779  Stephaun Walker           =  -0.22      159  |   -0.82 2509 |   +0.60  844 |   -0.51 1584 |  Alabama A&M
1780  Diego Trejo-Delgado       =  -0.22       72  |   -0.29 1939 |   +0.07 1491 |   -9.04 2281 |  Idaho


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Fallou Diagne             =  -0.22       66  |   +0.65  908 |   -0.87 2583 |   -4.35 1919 |  Southern Miss.
1782  Juan Cranford, Jr.        =  -0.22      121  |   +0.43 1123 |   -0.65 2369 |   -1.85 1714 |  Bowling Green
1783  Ashley Sims, II           =  -0.22      173  |   +0.18 1418 |   -0.40 2096 |  -12.29 2491 |  Southeastern La.
1784  Rahmir Barno              =  -0.22      170  |   +0.67  886 |   -0.90 2604 |   -2.00 1725 |  UC San Diego
1785  Ryan Curry                =  -0.22      248  |   -0.18 1810 |   -0.04 1625 |   -4.29 1910 |  Army West Point
1786  Ali Diouf                 =  -0.22       81  |   +0.42 1137 |   -0.64 2353 |   -6.85 2094 |  Quinnipiac
1787  Darryl Simmons II         =  -0.22       75  |   -0.10 1728 |   -0.12 1737 |   +5.36 1090 |  Villanova
1788  Dwayne Pierce             =  -0.22      167  |   +0.60  944 |   -0.83 2543 |   -8.41 2222 |  Grambling
1789  Alex Charlotin            =  -0.23       82  |   -0.57 2237 |   +0.35 1138 |   -2.46 1768 |  Marshall
1790  Jaylen Thompson           =  -0.23      122  |   -1.03 2666 |   +0.80  645 |   +4.27 1169 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Max Majerle               =  -0.23      143  |   +1.27  430 |   -1.49 2962 |   -9.84 2343 |  Northern Ariz.
1792  Makhi Leach               =  -0.23      191  |   +1.03  589 |   -1.26 2861 |   +1.76 1381 |  Bowling Green
1793  Tyler Nelson              =  -0.23      191  |   +1.52  309 |   -1.75 3039 |   +4.06 1189 |  UNCW
1794  Ty Tabales                =  -0.23      146  |   -0.51 2172 |   +0.27 1238 |   -4.90 1959 |  Bryant
1795  Jayden Thomas             =  -0.24       70  |   +0.15 1444 |   -0.39 2082 |   -6.08 2041 |  North Dakota
1796  Ben Shtolzberg            =  -0.24       90  |   +0.30 1274 |   -0.54 2252 |   +9.54  786 |  Murray St.
1797  Isaiah Coleman            =  -0.24      147  |   +0.66  899 |   -0.90 2610 |   +2.26 1340 |  UTSA
1798  Trevor Polite             =  -0.24      146  |   +1.51  316 |   -1.75 3037 |   -2.22 1744 |  NIU
1799  Jameel Brown              =  -0.24       95  |   -1.32 2858 |   +1.08  422 |   -6.89 2096 |  Delaware
1800  Amir Danforth             =  -0.24       60  |   +1.11  522 |   -1.35 2903 |   -6.77 2089 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Makai Kvamme              =  -0.24      236  |   +0.39 1161 |   -0.63 2347 |   -4.07 1896 |  Western Ill.
1802  Dace Pleasant             =  -0.24      101  |   -1.46 2926 |   +1.21  331 |   -8.58 2240 |  Omaha
1803  Yaroslav Nikonov          =  -0.24      239  |   +0.23 1344 |   -0.47 2189 |   -7.56 2152 |  Portland St.
1804  Jovan Jester Jr.          =  -0.25      146  |   -0.05 1670 |   -0.20 1833 |   -3.37 1843 |  UC Irvine
1805  Jordan Pickett            =  -0.25      146  |   -0.61 2287 |   +0.37 1108 |  -11.78 2465 |  SIUE
1806  Jaheem Webber             =  -0.25      139  |   -0.37 2021 |   +0.13 1427 |   +0.40 1500 |  Southern Ill.
1807  Tom Beattie               =  -0.25      131  |   +0.61  938 |   -0.86 2572 |   -2.85 1800 |  UC San Diego
1808  Landon Vanderwarker       =  -0.25       69  |   -0.69 2362 |   +0.44 1019 |   -6.93 2098 |  Kent St.
1809  Ryan Mela                 =  -0.25      160  |   -0.41 2067 |   +0.16 1386 |   -2.29 1751 |  Providence
1810  DeShawn Gory              =  -0.25      214  |   -0.09 1709 |   -0.16 1793 |  +12.99  560 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Tan Yildizoglu            =  -0.25      186  |   -0.07 1689 |   -0.19 1819 |   +0.49 1490 |  Siena
1812  Jack Collins              =  -0.26      193  |   -0.40 2058 |   +0.15 1401 |  -11.58 2453 |  Monmouth
1813  Kajus Kublickas           =  -0.26      195  |   -0.11 1731 |   -0.15 1777 |   -2.62 1783 |  South Dakota
1814  Oliver Spence             =  -0.26       88  |   +0.04 1569 |   -0.30 1972 |   -5.37 1984 |  Morgan St.
1815  Kevin Stubblefield Jr     =  -0.26       66  |   -0.12 1746 |   -0.14 1766 |   +0.65 1470 |  Missouri St.
1816  Yuto Yamanouchi-Williams  =  -0.26       94  |   -0.65 2321 |   +0.39 1087 |  -11.49 2443 |  Southern Ind.
1817  Gustav Knudsen            =  -0.26      230  |   -0.91 2577 |   +0.65  786 |   +2.43 1325 |  San Francisco
1818  Easton Reagan             =  -0.26      112  |   -1.21 2794 |   +0.95  517 |   -1.80 1707 |  UC Riverside
1819  Kam Williams              =  -0.26       70  |   -1.04 2671 |   +0.77  675 |   -2.31 1753 |  Kentucky
1820  Marvin Christie III       =  -0.27       74  |   -1.03 2667 |   +0.77  681 |   -5.53 2004 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Bradyn Hubbard            =  -0.27      131  |   +0.38 1173 |   -0.65 2362 |   -3.72 1877 |  Little Rock
1822  Turk Brown                =  -0.27      132  |   +0.60  954 |   -0.87 2578 |   -7.59 2153 |  FGCU
1823  Malik Messina-Moore       =  -0.27      187  |   +1.02  597 |   -1.29 2877 |   -3.43 1848 |  Illinois St.
1824  Jacobe Whitted            =  -0.27       75  |   -0.15 1772 |   -0.12 1741 |   -8.56 2235 |  North Ala.
1825  Jordan Ellerbee           =  -0.27      138  |   -0.91 2584 |   +0.64  792 |   +6.60  989 |  Butler
1826  David Simon               =  -0.27      104  |   -0.04 1660 |   -0.23 1886 |  -13.91 2588 |  West Ga.
1827  Jacob Beccles             =  -0.27      133  |   -0.17 1800 |   -0.10 1710 |   +0.73 1463 |  Cornell
1828  Tylon Chatman             =  -0.28      189  |   -0.72 2402 |   +0.44 1020 |   -6.11 2043 |  UNC Asheville
1829  Elton James               =  -0.28      111  |   +0.68  882 |   -0.96 2668 |   -3.31 1834 |  Ga. Southern
1830  Matthew Hampton           =  -0.28      218  |   -0.29 1940 |   +0.01 1560 |   +2.46 1324 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Malik Ferguson            =  -0.28      145  |   -0.51 2180 |   +0.23 1281 |  -21.02 2889 |  Southern U.
1832  Landon Clark              =  -0.28      203  |   +0.13 1466 |   -0.41 2104 |   -1.38 1661 |  Princeton
1833  Andrew Urosevic           =  -0.28       86  |   -0.33 1979 |   +0.05 1517 |   -5.20 1977 |  Lehigh
1834  Gabrielius Jokubauskas    =  -0.28      115  |   +0.02 1585 |   -0.30 1978 |   -9.70 2328 |  Northern Ky.
1835  Hudson Ward               =  -0.29      144  |   +0.68  884 |   -0.96 2672 |   -6.07 2039 |  Idaho
1836  Christian Green           =  -0.29      118  |   -1.27 2834 |   +0.98  495 |   -0.73 1602 |  SFA
1837  Braelon Green             =  -0.29      157  |   -0.63 2307 |   +0.35 1139 |   +0.25 1511 |  Eastern Mich.
1838  Rashaad Williams          =  -0.29      137  |   -0.72 2403 |   +0.43 1026 |   -0.59 1592 |  Ga. Southern
1839  Jamie Kaiser, Jr.         =  -0.29      247  |   +0.13 1465 |   -0.42 2116 |   +1.62 1393 |  Richmond
1840  Justin Bolis              =  -0.29      192  |   +0.82  766 |   -1.11 2775 |   -8.15 2193 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Drew Harris               =  -0.29      151  |   -0.07 1693 |   -0.22 1872 |   -0.97 1624 |  Howard
1842  Jake West                 =  -0.29      259  |   +0.38 1186 |   -0.67 2380 |   +2.01 1360 |  Northwestern
1843  Jeremy Lorenz             =  -0.29      258  |   +0.39 1163 |   -0.68 2396 |   +0.60 1474 |  St. Thomas (MN)
1844  Malik Abdullahi           =  -0.29      160  |   -0.41 2068 |   +0.12 1436 |   -1.13 1635 |  Princeton
1845  Josh Harris               =  -0.30      149  |   +0.56  984 |   -0.86 2569 |   +3.67 1226 |  Fla. Atlantic
1846  Sir Mohammed              =  -0.30       89  |   -0.47 2133 |   +0.17 1370 |   -6.72 2084 |  Penn
1847  Veniamin Abosi            =  -0.30      117  |   -1.40 2899 |   +1.10  406 |   +1.46 1412 |  UC Davis
1848  Michael Eley              =  -0.30      158  |   -1.07 2697 |   +0.77  678 |  -18.94 2811 |  Prairie View
1849  Osmar Garcia-Araujo       =  -0.30      114  |   -0.31 1956 |   +0.01 1569 |   -3.40 1846 |  Liberty
1850  Samu Adler                =  -0.30      141  |   -1.73 3024 |   +1.44  232 |   +7.09  955 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Thomas Zorbas             =  -0.30       80  |   -0.06 1683 |   -0.24 1888 |   -7.26 2126 |  Oral Roberts
1852  Anthony Ruffolo           =  -0.30      229  |   -0.49 2148 |   +0.19 1348 |   -2.95 1805 |  Charleston So.
1853  Quinton Perkins II        =  -0.30      202  |   +0.57  975 |   -0.87 2584 |   -8.92 2271 |  Mercer
1854  Myles Mayfield            =  -0.30      239  |   +0.42 1130 |   -0.72 2435 |   -7.19 2117 |  UNC Asheville
1855  Willan Marie-Anais        =  -0.30      122  |   +0.34 1227 |   -0.64 2354 |   -5.59 2008 |  Abilene Christian
1856  Quinn Costello            =  -0.30      191  |   +0.42 1128 |   -0.73 2438 |   +0.23 1514 |  Michigan
1857  Edwin Daniel              =  -0.30       71  |   -1.01 2649 |   +0.71  733 |   -1.22 1645 |  SFA
1858  Evan Mahaffey             =  -0.31      174  |   -0.87 2561 |   +0.57  871 |   +2.52 1314 |  Akron
1859  Tate McCubbin             =  -0.31      153  |   +1.24  440 |   -1.55 2978 |   -5.50 1996 |  UNI
1860  Rashawn Inglemon          =  -0.31      227  |   +1.09  536 |   -1.39 2927 |   -3.67 1868 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Aiden Disu                =  -0.31      141  |   -1.11 2719 |   +0.80  650 |   -0.87 1616 |  Iona
1862  JT Pettigrew              =  -0.31      170  |   +0.17 1428 |   -0.48 2199 |   +1.90 1369 |  Valparaiso
1863  PHOENIX.WOODSON           =  -0.31       76  |   +0.04 1564 |   -0.36 2051 |   -6.99 2103 |  New Mexico St.
1864  TJ Johnson                =  -0.32      229  |   +0.14 1457 |   -0.46 2171 |   -1.42 1667 |  VMI
1865  KK Robinson               =  -0.32       84  |   -0.22 1860 |   -0.10 1711 |   -9.55 2318 |  New Mexico St.
1866  Jaelyn Lee                =  -0.32      108  |   -0.22 1859 |   -0.10 1712 |  -20.44 2863 |  Prairie View
1867  Caleb Hollenbeck          =  -0.33      156  |   +0.71  867 |   -1.03 2726 |   +2.17 1351 |  Tennessee Tech
1868  Jaeden Roberts            =  -0.33      128  |   -0.12 1744 |   -0.21 1849 |   -8.33 2214 |  Western Caro.
1869  Peter Kramer              =  -0.33      115  |   +0.44 1116 |   -0.76 2472 |   -2.15 1738 |  Lehigh
1870  Nasir Mann                =  -0.33      249  |   +1.96  147 |   -2.29 3114 |   -7.78 2166 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Jordan Watford            =  -0.33      198  |   +1.74  208 |   -2.07 3087 |   -8.89 2265 |  Queens (NC)
1872  U-Mier Graham             =  -0.33      217  |   -0.49 2150 |   +0.16 1387 |   -2.02 1727 |  UAlbany
1873  Amire Robinson            =  -0.33       76  |   +0.08 1509 |   -0.42 2110 |   -5.67 2014 |  Oral Roberts
1874  Jon Mani                  =  -0.33      157  |   -0.62 2289 |   +0.28 1220 |   -6.54 2074 |  UNC Greensboro
1875  Max Langenfeld            =  -0.33      192  |   -0.00 1615 |   -0.33 2015 |   -4.98 1964 |  Evansville
1876  Nehemiah Reedus           =  -0.33      106  |   -0.77 2463 |   +0.44 1023 |   -9.77 2335 |  Delaware St.
1877  Daniil Glazkov            =  -0.33       77  |   -0.87 2564 |   +0.54  907 |   -5.21 1978 |  Vermont
1878  Timotej Malovec           =  -0.33      130  |   +0.18 1421 |   -0.51 2229 |   -6.12 2045 |  Kansas St.
1879  Kam Sanders               =  -0.33      243  |   +1.18  473 |   -1.52 2969 |   -3.55 1859 |  Air Force
1880  Jalen Harper              =  -0.34       77  |   +0.28 1289 |   -0.62 2327 |   +7.82  913 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Yakhya Diop               =  -0.34      152  |   -0.96 2616 |   +0.63  805 |   -5.80 2020 |  Mount St. Mary's
1882  Malik Olafioye            =  -0.34      122  |   -0.29 1936 |   -0.05 1651 |  -10.23 2367 |  Chicago St.
1883  Melvin Bell Jr.           =  -0.35      188  |   -0.38 2036 |   +0.04 1529 |   -5.79 2019 |  North Dakota St.
1884  Elias Obenyah             =  -0.35       71  |   -0.64 2314 |   +0.29 1206 |   -1.13 1637 |  Stanford
1885  Kosy Akametu              =  -0.35      110  |   -0.50 2159 |   +0.15 1400 |   -6.16 2048 |  Iona
1886  David Simonovic           =  -0.35      177  |   +0.37 1187 |   -0.73 2436 |   -3.03 1813 |  Drexel
1887  Rene D'Amelio             =  -0.35      105  |   -0.51 2174 |   +0.16 1388 |   -6.00 2034 |  California Baptist
1888  Christian Williams        =  -0.35      159  |   +0.72  856 |   -1.07 2756 |   -1.69 1694 |  Cal St. Fullerton
1889  D'Aundre Samuels          =  -0.35       81  |   -0.72 2405 |   +0.37 1103 |   +1.48 1409 |  Houston Christian
1890  Miguel Allen              =  -0.35       66  |   -0.40 2051 |   +0.05 1516 |   -1.69 1693 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Eddrin Bronson            =  -0.35      147  |   -0.86 2554 |   +0.51  944 |   -0.81 1612 |  The Citadel
1892  Tamaje Izuagbe            =  -0.36       98  |   +0.92  663 |   -1.28 2874 |   -1.47 1671 |  Purdue Fort Wayne
1893  Babacar Sane              =  -0.36       74  |   +0.00 1611 |   -0.36 2052 |   +7.24  945 |  St. John's (NY)
1894  Grant Best                =  -0.36      226  |   -0.45 2111 |   +0.09 1469 |   -2.90 1802 |  Air Force
1895  Jaquan Johnson            =  -0.36      131  |   +0.09 1501 |   -0.45 2164 |   +2.49 1317 |  Iowa St.
1896  Miles Rose                =  -0.36       96  |   +1.13  503 |   -1.49 2960 |   -2.22 1745 |  UAlbany
1897  Junseok Yeo               =  -0.36      214  |   -1.46 2929 |   +1.10  407 |   +5.61 1077 |  Seattle U
1898  Luke Susko                =  -0.36      127  |   +0.10 1493 |   -0.46 2174 |   -1.10 1630 |  Southern Ill.
1899  Chidi Chiakwelu           =  -0.36      130  |   +0.09 1504 |   -0.45 2162 |   -9.33 2300 |  Presbyterian
1900  Isaiah Abraham            =  -0.36      210  |   +0.18 1412 |   -0.55 2264 |   -2.55 1778 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Gabriel Ferreira          =  -0.36      115  |   -1.26 2826 |   +0.90  566 |   -7.80 2168 |  Radford
1902  Dezdrick Lindsay          =  -0.36      138  |   +0.08 1514 |   -0.44 2155 |   -4.84 1952 |  Kansas St.
1903  Christian Doerr           =  -0.36      192  |   -0.29 1933 |   -0.08 1677 |   +3.57 1233 |  Towson
1904  Raúl Villar               =  -0.36      177  |   +0.32 1252 |   -0.68 2395 |   -7.28 2128 |  Elon
1905  Dayton Williams           =  -0.37       65  |   -0.54 2199 |   +0.17 1369 |   -0.02 1538 |  Loyola Chicago
1906  Kwame Evans Jr.           =  -0.37      147  |   -1.16 2762 |   +0.79  662 |   +2.41 1331 |  Villanova
1907  Michelangelo Oberti       =  -0.37      179  |   +0.85  735 |   -1.22 2837 |   +0.20 1517 |  Boston U.
1908  Ian Imegwu                =  -0.37       74  |   -0.23 1864 |   -0.14 1771 |   -2.65 1788 |  Cornell
1909  Amir Lindsey              =  -0.37      172  |   +0.16 1440 |   -0.52 2245 |   +2.54 1311 |  Fordham
1910  Keshawn Fisher            =  -0.37      235  |   +0.97  628 |   -1.34 2899 |   -7.09 2110 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Jordyn Kee                =  -0.37       77  |   -0.96 2613 |   +0.59  846 |   -7.37 2134 |  Radford
1912  Bangot Dak                =  -0.37      117  |   -0.68 2348 |   +0.30 1196 |  +14.65  462 |  Vanderbilt
1913  David Thomas              =  -0.38      218  |   +0.40 1154 |   -0.78 2489 |   +1.81 1377 |  Georgia St.
1914  Jaylin Craine             =  -0.38       66  |   -1.19 2782 |   +0.81  635 |  -22.20 2929 |  Alcorn
1915  Mambourou Mara            =  -0.38      115  |   -0.20 1839 |   -0.18 1811 |   +2.77 1290 |  Houston Christian
1916  Trey Brown                =  -0.38      169  |   -1.51 2950 |   +1.13  379 |  -10.41 2375 |  N.C. Central
1917  Jalik Dunkley             =  -0.38      145  |   +0.25 1331 |   -0.63 2341 |  -12.25 2487 |  Robert Morris
1918  Micah Smith               =  -0.38       91  |   -0.18 1808 |   -0.20 1844 |  -11.97 2479 |  West Ga.
1919  Noah Williams             =  -0.38      158  |   -1.45 2918 |   +1.06  436 |   -4.58 1932 |  Bradley
1920  Eian Elmer                =  -0.39      148  |   -1.07 2701 |   +0.69  756 |   +7.53  930 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Ben Brown                 =  -0.39       90  |   -0.52 2182 |   +0.13 1423 |   +0.90 1451 |  Dartmouth
1922  Kevin Kearney             =  -0.39       99  |   -0.01 1622 |   -0.38 2075 |  -10.43 2380 |  Manhattan
1923  Max Ortega                =  -0.39       61  |   -0.67 2336 |   +0.28 1233 |  -13.17 2542 |  Loyola Maryland
1924  Mike Price                =  -0.39      217  |   +0.73  842 |   -1.12 2785 |  -11.53 2449 |  Chicago St.
1925  Alessandro Perotti        =  -0.39       93  |   -0.60 2269 |   +0.21 1316 |   -8.22 2198 |  USC Upstate
1926  Austin Ball               =  -0.39       97  |   -0.80 2499 |   +0.41 1059 |   -7.40 2139 |  Eastern Ky.
1927  Binael Basil              =  -0.39       99  |   -0.76 2449 |   +0.37 1106 |  -11.68 2459 |  A&M-Corpus Christi
1928  Tyler Wagner              =  -0.39       61  |   -0.60 2279 |   +0.21 1309 |   -4.55 1930 |  North Dakota
1929  Ore Odutayo               =  -0.39      195  |   -0.46 2126 |   +0.07 1496 |   -2.46 1767 |  Iona
1930  Quentin Duncan            =  -0.39       78  |   -0.76 2453 |   +0.37 1105 |  -13.79 2581 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Elijah Saunders           =  -0.40       71  |   -0.17 1801 |   -0.22 1875 |   -5.58 2007 |  Providence
1932  Mac Wrecke                =  -0.40       62  |   -1.08 2707 |   +0.69  758 |  -14.38 2612 |  Green Bay
1933  Jinup Dobuol              =  -0.40       67  |   -0.98 2624 |   +0.58  856 |  -15.16 2657 |  Monmouth
1934  Robert Jennings           =  -0.40       96  |   -0.58 2249 |   +0.18 1355 |   +0.76 1458 |  Maryland
1935  Josiah Sabino             =  -0.40      230  |   -0.30 1953 |   -0.10 1707 |   -6.61 2077 |  Manhattan
1936  Izaiah Day                =  -0.40       87  |   +0.80  784 |   -1.20 2830 |  -14.90 2645 |  Morehead St.
1937  Teshaun Steele            =  -0.40      196  |   -1.23 2809 |   +0.83  615 |   -6.97 2102 |  New Haven
1938  Jamar Livingston          =  -0.40       96  |   -0.72 2406 |   +0.32 1168 |   -8.33 2211 |  Youngstown St.
1939  Aidan Losiewicz           =  -0.41       89  |   +0.03 1581 |   -0.43 2132 |   -9.43 2307 |  New Haven
1940  Zach Matulu               =  -0.41      151  |   +0.03 1574 |   -0.44 2144 |   -1.84 1712 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Treyson Anderson          =  -0.41      143  |   +0.38 1170 |   -0.79 2507 |   +6.31 1017 |  Butler
1942  Uriah Tenette             =  -0.41      172  |   -0.06 1681 |   -0.35 2044 |   +6.05 1039 |  New Mexico
1943  Amar Hot                  =  -0.41      101  |   +0.45 1103 |   -0.86 2570 |  -11.54 2450 |  East Texas A&M
1944  John Bol                  =  -0.41      168  |   -0.95 2599 |   +0.53  916 |   -0.06 1549 |  UCF
1945  Carson Johnson            =  -0.41      168  |   -0.69 2361 |   +0.27 1240 |  -10.45 2383 |  Denver
1946  Marin Petkov              =  -0.42       71  |   -0.61 2282 |   +0.19 1340 |   -2.84 1799 |  Ohio
1947  Evan Ramsey               =  -0.42      109  |   -0.45 2113 |   +0.03 1532 |   -8.92 2270 |  Wofford
1948  Caleb Jones               =  -0.42      178  |   +2.10  108 |   -2.52 3126 |   -9.48 2311 |  Queens (NC)
1949  Ty Davis                  =  -0.42      150  |   +0.88  703 |   -1.30 2882 |   -1.89 1718 |  Samford
1950  Trey Campbell             =  -0.42      202  |   -0.72 2404 |   +0.30 1190 |   +0.79 1456 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Takai Simpkins            =  -0.42      222  |   +0.61  941 |   -1.03 2719 |   -8.07 2184 |  Lipscomb
1952  Grant Chamberlain         =  -0.42       62  |   +0.26 1316 |   -0.68 2387 |  -21.12 2891 |  ULM
1953  Evan Haywood              =  -0.42      184  |   +0.88  705 |   -1.30 2883 |   -1.01 1628 |  Pepperdine
1954  Farouk Muntari            =  -0.42       77  |   -1.12 2729 |   +0.70  739 |   -5.79 2018 |  Delaware St.
1955  Brandon Rechsteiner       =  -0.43      261  |   +0.01 1595 |   -0.44 2138 |   -3.80 1883 |  Kansas St.
1956  Chase Cormier             =  -0.43      153  |   -0.20 1836 |   -0.23 1881 |   -4.51 1927 |  The Citadel
1957  John Squire               =  -0.43      167  |   -0.73 2413 |   +0.30 1191 |   -2.28 1750 |  New Hampshire
1958  Kedrick Curtis            =  -0.43      144  |   +1.13  500 |   -1.56 2985 |   -7.19 2118 |  Sacred Heart
1959  Dayton Forsythe           =  -0.43       83  |   -0.50 2162 |   +0.07 1488 |   +3.74 1220 |  Oklahoma
1960  Mikey Williams            =  -0.43       98  |   -1.56 2967 |   +1.13  382 |   -7.62 2155 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Linus Holmstrom           =  -0.43      143  |   +0.24 1336 |   -0.67 2381 |   -7.48 2146 |  Youngstown St.
1962  SIMMMARTEN.SAADI          =  -0.43       71  |   +0.47 1077 |   -0.90 2607 |   -9.05 2282 |  Central Ark.
1963  Landyn Colyer             =  -0.43      147  |   -0.71 2396 |   +0.28 1225 |   -2.44 1764 |  Middle Tenn.
1964  Etienne Strothers         =  -0.43      129  |   -1.04 2675 |   +0.61  828 |  -10.95 2414 |  Hampton
1965  Jalen Lyn                 =  -0.43      126  |   +0.42 1139 |   -0.85 2557 |   -5.82 2022 |  Little Rock
1966  Isaiah Carroll            =  -0.44       66  |   -0.35 1998 |   -0.09 1699 |   -9.76 2333 |  Penn
1967  Felipe Quinones           =  -0.44      178  |   +0.61  940 |   -1.05 2744 |   +1.47 1411 |  Fla. Atlantic
1968  Jaylen Benard             =  -0.44      189  |   -0.06 1685 |   -0.38 2077 |   -6.16 2050 |  Longwood
1969  MJ Williams               =  -0.45      179  |   +0.58  965 |   -1.03 2720 |   -6.81 2091 |  Longwood
1970  Justin Burns              =  -0.45      115  |   -0.25 1889 |   -0.20 1843 |   +2.22 1343 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Trey Lewis                =  -0.45      140  |   -0.03 1641 |   -0.42 2122 |   -9.34 2301 |  Ball St.
1972  Jalen Langsy              =  -0.45      332  |   +0.41 1144 |   -0.86 2571 |   -1.33 1653 |  South Alabama
1973  Andrej Shoshkikj          =  -0.45      142  |   +0.30 1273 |   -0.75 2464 |   +5.11 1113 |  South Fla.
1974  Jack Payne                =  -0.45      215  |   -0.42 2082 |   -0.03 1611 |   -8.88 2262 |  Long Beach St.
1975  Jack Smiley               =  -0.46      199  |   -0.24 1880 |   -0.22 1864 |   -1.18 1641 |  Belmont
1976  Latief Lorenzano-White    =  -0.46      186  |   -0.14 1770 |   -0.31 1993 |   -2.49 1772 |  Drexel
1977  Pharrel Payne             =  -0.46      197  |   -0.32 1976 |   -0.14 1759 |   +0.29 1507 |  Maryland
1978  Cutter Sisk               =  -0.46      157  |   +0.48 1062 |   -0.94 2648 |   -7.63 2156 |  Wofford
1979  Anthony Gause             =  -0.46       86  |   -0.05 1671 |   -0.41 2103 |  -22.98 2949 |  Prairie View
1980  Zach Howell               =  -0.46      197  |   +0.91  678 |   -1.37 2915 |   +0.28 1508 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Clayton Parker            =  -0.46      128  |   +1.10  528 |   -1.56 2986 |  -14.66 2631 |  Morehead St.
1982  Jared Taylor              =  -0.46       99  |   -1.15 2759 |   +0.69  753 |   -9.80 2339 |  Nicholls
1983  Kilian Brockhoff          =  -0.47       74  |   -0.25 1890 |   -0.22 1868 |   -4.78 1944 |  Eastern Mich.
1984  Lyndell Buckingham Jr.    =  -0.47       77  |   -0.20 1831 |   -0.27 1935 |  -15.35 2668 |  Jacksonville
1985  Krystian Lewis            =  -0.47      240  |   -0.22 1857 |   -0.25 1898 |   -4.23 1905 |  Tulane
1986  Jackson Kiss              =  -0.47      132  |   -0.40 2057 |   -0.07 1662 |   -2.73 1791 |  UNLV
1987  Cameron Wallace           =  -0.47      153  |   +0.29 1277 |   -0.76 2470 |   -4.53 1929 |  Southern Miss.
1988  Chace Watley              =  -0.47      242  |   +0.49 1050 |   -0.96 2671 |   -6.59 2076 |  Wofford
1989  Cameron Holmes            =  -0.47      121  |   +0.22 1351 |   -0.69 2410 |   +4.38 1160 |  Arizona
1990  Patrick Tivnan Jr.        =  -0.47       77  |   -0.44 2095 |   -0.03 1615 |   -0.49 1580 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Jeremiah Jenkins          =  -0.47      242  |   -0.50 2165 |   +0.03 1539 |   -1.85 1713 |  Brown
1992  Hugo Tidare               =  -0.47      176  |   +0.65  904 |   -1.13 2788 |   -8.82 2256 |  Lipscomb
1993  Ndewedo Newbury           =  -0.47       99  |   -1.01 2651 |   +0.54  911 |   +3.03 1265 |  San Francisco
1994  Baboucarr Njie            =  -0.47      129  |   -0.74 2433 |   +0.27 1242 |   -2.25 1747 |  Temple
1995  Josiah Johnson            =  -0.48      121  |   -0.71 2385 |   +0.23 1284 |   -4.97 1963 |  UC Irvine
1996  Ray Adams                 =  -0.48       89  |   +0.32 1251 |   -0.79 2511 |   +2.37 1333 |  Seattle U
1997  Trey Boyd III             =  -0.48       80  |   -0.29 1935 |   -0.19 1823 |  -12.47 2503 |  Hofstra
1998  Aeneas Alexander          =  -0.49      124  |   +0.22 1353 |   -0.71 2421 |   -3.01 1811 |  North Texas
1999  Aiden Derkack             =  -0.49      212  |   -0.13 1759 |   -0.35 2050 |   +2.33 1336 |  Dayton
2000  Peyton Heiss              =  -0.49      125  |   -0.66 2331 |   +0.17 1381 |   -1.36 1657 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Connor Dow                =  -0.49       87  |   +0.10 1491 |   -0.60 2307 |   -7.42 2140 |  Oral Roberts
2002  Brooklyn Hicks            =  -0.49      145  |   -0.60 2271 |   +0.11 1448 |   -4.74 1940 |  CSUN
2003  Drew Steffe               =  -0.49      178  |   -0.15 1775 |   -0.35 2039 |   -8.88 2263 |  Buffalo
2004  Jalen Haynes              =  -0.49       66  |   -0.63 2305 |   +0.13 1415 |   -1.87 1716 |  Dayton
2005  Jackson Paveletzke        =  -0.50      194  |   +0.38 1175 |   -0.88 2587 |   +1.11 1439 |  Ohio
2006  Isaac Dye                 =  -0.50      145  |   +0.88  704 |   -1.38 2919 |   -6.16 2049 |  Abilene Christian
2007  Jaden Zimmerman           =  -0.50       81  |   +0.15 1443 |   -0.65 2370 |   +5.91 1054 |  Grand Canyon
2008  Declan Wucherpfennig      =  -0.50      196  |   -1.20 2790 |   +0.70  742 |   -0.86 1615 |  Fairfield
2009  Bol Dengdit               =  -0.50      161  |   -0.28 1927 |   -0.22 1874 |   -0.05 1545 |  Hawaii
2010  Alier Maluk               =  -0.50       78  |   -0.39 2045 |   -0.11 1730 |   -6.67 2080 |  McNeese


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Dylan Bordon              =  -0.51      210  |   -0.71 2386 |   +0.20 1324 |   +1.90 1370 |  San Francisco
2012  Tiernan Stynes            =  -0.51      134  |   +0.39 1166 |   -0.89 2602 |   -3.08 1820 |  Cal St. Fullerton
2013  JoJo Wallace              =  -0.51       96  |   +0.44 1112 |   -0.95 2657 |   -7.33 2131 |  Sacred Heart
2014  Liam McChesney            =  -0.51      126  |   +0.32 1248 |   -0.83 2546 |   -7.91 2176 |  Manhattan
2015  Roddy Gayle Jr.           =  -0.51      195  |   -0.25 1892 |   -0.26 1919 |   -0.41 1572 |  Michigan
2016  Michael Collins           =  -0.51       73  |   +0.15 1446 |   -0.66 2374 |   -0.41 1571 |  Lamar University
2017  Jalyke Gaines-Wyatt       =  -0.51      255  |   +0.58  969 |   -1.09 2768 |   -4.35 1918 |  Southern Miss.
2018  Jordan Clark              =  -0.51      120  |   -0.68 2356 |   +0.17 1372 |  -12.31 2493 |  Montana
2019  Noah Treadwell            =  -0.51      153  |   -0.58 2243 |   +0.07 1497 |   -5.48 1995 |  South Carolina St.
2020  CJ Happy                  =  -0.51       90  |   -0.94 2594 |   +0.42 1041 |   -2.66 1789 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Xavier Booker             =  -0.52       94  |   -0.46 2120 |   -0.06 1656 |   +3.68 1225 |  UCLA
2022  Tristan Thompson          =  -0.52      179  |   -1.26 2827 |   +0.74  701 |   -9.28 2295 |  Coastal Carolina
2023  Adam Oumiddoch            =  -0.52      112  |   +0.52 1034 |   -1.04 2729 |   +4.39 1159 |  Villanova
2024  Huascar Cuevas            =  -0.52       63  |   -0.73 2415 |   +0.21 1312 |   -1.87 1717 |  FIU
2025  Ethan Marten-Coney        =  -0.52       67  |   -0.54 2202 |   +0.02 1547 |  -14.83 2642 |  Bucknell
2026  ND Okafor                 =  -0.53      120  |   -1.43 2911 |   +0.91  552 |   +2.41 1330 |  Mississippi St.
2027  Ryan Agarwal              =  -0.53      167  |   -0.70 2374 |   +0.18 1363 |   +0.02 1529 |  Loyola Chicago
2028  Eoin Dillon               =  -0.53      109  |   -0.37 2013 |   -0.16 1788 |   -2.64 1785 |  Belmont
2029  Will Davies               =  -0.53      246  |   +0.31 1255 |   -0.84 2552 |   -1.66 1692 |  Vermont
2030  Jordan Brathwaite         =  -0.53      209  |   -0.66 2333 |   +0.13 1416 |   -7.65 2158 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Quinn Gibson              =  -0.53      152  |   +0.53 1014 |   -1.06 2752 |   -2.39 1758 |  Cornell
2032  Bobby Montgomery Jr.      =  -0.53      155  |   -1.07 2699 |   +0.53  915 |   -4.65 1936 |  Binghamton
2033  Cooper Kesler             =  -0.53      199  |   -0.23 1867 |   -0.30 1977 |   -7.01 2105 |  Lafayette
2034  Cameron Grant             =  -0.54      179  |   +0.21 1375 |   -0.74 2454 |   -6.79 2090 |  UNC Greensboro
2035  Jonathan Sanderson        =  -0.54      127  |   -0.29 1937 |   -0.24 1895 |   +4.77 1129 |  Notre Dame
2036  Victor Valdes             =  -0.54      157  |   +0.03 1573 |   -0.57 2285 |   +6.74  977 |  Georgia Tech
2037  MJ Russell                =  -0.54      122  |   -0.34 1991 |   -0.20 1845 |   -1.11 1632 |  SFA
2038  Anquan Boldin Jr.         =  -0.54      135  |   +0.08 1510 |   -0.62 2333 |  -13.22 2547 |  Stonehill
2039  DJ Shine                  =  -0.54      177  |   -0.51 2170 |   -0.03 1614 |   -3.62 1863 |  West Florida
2040  Trevor Frank              =  -0.54       64  |   -0.80 2497 |   +0.26 1247 |  -11.88 2471 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Brandon McCreesh          =  -0.54      184  |   -1.23 2812 |   +0.69  744 |  -12.59 2512 |  UIW
2042  Ethan Griffin             =  -0.54       98  |   -0.71 2391 |   +0.17 1378 |  -21.95 2920 |  Alcorn
2043  Bukky Oboye               =  -0.54      120  |   +0.19 1406 |   -0.73 2442 |   +2.81 1288 |  Auburn
2044  Kerrington Kiel           =  -0.54      188  |   +0.27 1302 |   -0.81 2534 |   -8.03 2183 |  Troy
2045  Rickey Ballard            =  -0.55      155  |   +1.16  484 |   -1.71 3029 |   -8.58 2238 |  Queens (NC)
2046  Sentinel Moore            =  -0.55      134  |   -0.07 1696 |   -0.47 2192 |   -5.31 1979 |  Campbell
2047  Rickey Bradley            =  -0.55      218  |   -0.50 2160 |   -0.05 1636 |   -2.01 1726 |  VMI
2048  Andy Sigiscar             =  -0.55      129  |   -0.77 2470 |   +0.23 1292 |   +1.24 1427 |  LMU (CA)
2049  Jadin Collins-Roberts     =  -0.55      204  |   -0.73 2414 |   +0.18 1358 |   -2.16 1740 |  Marist
2050  Kelvin Amoako             =  -0.55      159  |   -0.16 1794 |   -0.38 2080 |   -7.63 2157 |  Youngstown St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Trey Beamer               =  -0.55      204  |   -0.43 2087 |   -0.12 1738 |   +1.29 1423 |  FIU
2052  Brock Vice                =  -0.55      177  |   +0.67  888 |   -1.23 2843 |   -5.66 2013 |  Kansas St.
2053  Jackson Cooper            =  -0.55      170  |   -0.39 2042 |   -0.16 1794 |   -4.72 1939 |  Indiana St.
2054  Chance Puryear            =  -0.56      139  |   -0.09 1715 |   -0.46 2177 |   -5.50 1997 |  Indiana St.
2055  Tyrin Jones               =  -0.56      240  |   +0.20 1386 |   -0.76 2467 |   -2.14 1737 |  UNLV
2056  KC Ugwuakazi              =  -0.56      124  |   -0.37 2020 |   -0.19 1818 |  -13.85 2585 |  Robert Morris
2057  Justin Houser             =  -0.56      115  |   +0.02 1591 |   -0.57 2284 |   -8.22 2199 |  FGCU
2058  Abdou Toure               =  -0.56       85  |   -0.20 1835 |   -0.36 2053 |   +7.17  951 |  Arkansas
2059  Bryson Wheatfall          =  -0.56       80  |   -0.87 2556 |   +0.31 1185 |  -12.50 2505 |  A&M-Corpus Christi
2060  Freddie Dilione V         =  -0.56      153  |   -1.79 3042 |   +1.23  325 |   +5.22 1100 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Ky Pernell                =  -0.56       72  |   +0.20 1383 |   -0.76 2473 |   +7.55  929 |  Texas St.
2062  Sebastian Robinson        =  -0.56      117  |   +0.95  643 |   -1.52 2970 |  -12.25 2488 |  A&M-Corpus Christi
2063  Samuel Mbingazo           =  -0.56       88  |   -0.21 1854 |   -0.35 2045 |  -14.61 2629 |  Jacksonville
2064  Bennett Basich            =  -0.56      125  |   -1.06 2693 |   +0.50  954 |   -3.53 1856 |  NIU
2065  Ogbe Uagboe               =  -0.57       94  |   -0.55 2209 |   -0.01 1593 |  -10.50 2385 |  Cleveland St.
2066  Tim Hall Jr.              =  -0.57       78  |   -1.05 2684 |   +0.48  978 |   -7.27 2127 |  West Florida
2067  Danilo Jovanovich         =  -0.57      195  |   -0.23 1866 |   -0.34 2035 |  -13.70 2569 |  Milwaukee
2068  Jeremiah Evans            =  -0.57       70  |   -0.88 2566 |   +0.30 1193 |  -15.30 2665 |  Louisiana
2069  Owen Larson               =  -0.58      229  |   -0.50 2168 |   -0.07 1671 |   +0.63 1472 |  Drake
2070  Preston Vandermyde        =  -0.58      115  |   -0.14 1768 |   -0.43 2134 |  -17.48 2757 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Jamari Piercy             =  -0.58      131  |   -1.39 2895 |   +0.82  629 |  -17.35 2750 |  Coppin St.
2072  PJ Farmer                 =  -0.58      101  |   +0.85  733 |   -1.43 2940 |   -8.34 2216 |  Southeast Mo. St.
2073  Jordan Gabriel            =  -0.58      158  |   -0.21 1845 |   -0.38 2076 |   -2.77 1795 |  Marist
2074  Doyel Cockrill III        =  -0.59      189  |   -0.67 2337 |   +0.08 1481 |   -7.40 2136 |  Nicholls
2075  Nic Codie                 =  -0.59       90  |   -1.33 2870 |   +0.75  697 |   +2.22 1342 |  SMU
2076  Levi Valdo                =  -0.59      135  |   +0.18 1423 |   -0.76 2475 |   -8.31 2207 |  UNI
2077  Tyler Kropp               =  -0.59      115  |   -1.15 2753 |   +0.56  888 |   -3.14 1825 |  Washington St.
2078  DeAndre Craig             =  -0.59      187  |   +0.90  687 |   -1.49 2958 |   -1.79 1705 |  Purdue Fort Wayne
2079  Derek Goodman             =  -0.59      186  |   +0.07 1526 |   -0.66 2378 |  -10.79 2404 |  Mercer
2080  Duran Parish              =  -0.59       67  |   -1.24 2814 |   +0.65  784 |  -24.04 2980 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Adante’ Holiman           =  -0.60      170  |   +0.60  952 |   -1.20 2828 |   +1.95 1366 |  Old Dominion
2082  Larry Hughes II           =  -0.60      122  |   -0.83 2524 |   +0.23 1287 |   -8.88 2261 |  Sacramento St.
2083  Max Iversen               =  -0.60      238  |   +0.46 1087 |   -1.06 2747 |   -5.50 1998 |  North Dakota St.
2084  Stefanos Spartalis        =  -0.60      214  |   -1.04 2672 |   +0.44 1024 |  -12.91 2528 |  Monmouth
2085  Trey Harris III           =  -0.60      101  |   +0.19 1395 |   -0.80 2514 |   -5.90 2028 |  Tarleton St.
2086  Japhet Moupadele          =  -0.61      119  |   -0.73 2410 |   +0.12 1431 |   -9.80 2337 |  Youngstown St.
2087  Cam Gillus                =  -0.61      205  |   -0.93 2591 |   +0.32 1170 |   -1.37 1658 |  Howard
2088  Quaran McPherson          =  -0.61      122  |   -0.64 2312 |   +0.03 1543 |  -14.15 2604 |  ULM
2089  Zion Stanford             =  -0.61      265  |   -0.47 2138 |   -0.14 1763 |   +2.42 1329 |  Towson
2090  Logan Woods               =  -0.62      190  |   +0.00 1609 |   -0.62 2330 |  -11.42 2440 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Dalman Alexander          =  -0.62      119  |   -0.33 1986 |   -0.29 1957 |  -14.73 2637 |  Morehead St.
2092  Demetrius Lilley          =  -0.63      186  |   +0.26 1307 |   -0.89 2600 |   -2.09 1731 |  Binghamton
2093  Solomon Ominu             =  -0.63       78  |   -1.04 2680 |   +0.42 1050 |  -13.86 2586 |  LSU New Orleans
2094  Chance Trujillo           =  -0.63      186  |   -0.83 2525 |   +0.20 1321 |   -0.42 1573 |  Hawaii
2095  Wyatt Triestman           =  -0.63       90  |   -0.71 2400 |   +0.08 1479 |   -8.44 2224 |  Maine
2096  Ayuba Bryant Jr.          =  -0.63      178  |   -0.77 2467 |   +0.14 1411 |   -9.68 2327 |  North Florida
2097  Jackson Holcombe          =  -0.64      164  |   -1.25 2820 |   +0.61  820 |   -0.50 1581 |  Utah
2098  Trevor Roe                =  -0.64      176  |   -0.39 2050 |   -0.24 1892 |  -13.85 2584 |  Le Moyne
2099  Michael Montano           =  -0.64       62  |   -0.31 1955 |   -0.33 2017 |  -12.26 2490 |  Southern Miss.
2100  Ethan Simmon              =  -0.64       93  |   -1.13 2739 |   +0.49  956 |   -3.03 1812 |  Stony Brook


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Zsombor Maronka           =  -0.64      101  |   +0.37 1196 |   -1.01 2707 |   +7.36  935 |  St. John's (NY)
2102  Isaiah Wilks              =  -0.64       98  |   -1.17 2770 |   +0.53  927 |  -14.49 2619 |  Louisiana
2103  Noah Shelby               =  -0.64      195  |   +0.01 1596 |   -0.65 2368 |   +0.54 1483 |  UT Arlington
2104  Jordan Stiemke            =  -0.64      254  |   +0.21 1363 |   -0.86 2566 |   -6.38 2061 |  Jacksonville St.
2105  Osiris Grady              =  -0.64      101  |   -1.06 2692 |   +0.42 1048 |   -9.52 2317 |  Sacramento St.
2106  Cole Kirouac              =  -0.64       94  |   -1.02 2655 |   +0.37 1102 |   +3.82 1216 |  Georgia Tech
2107  Jordyn Buchanan           =  -0.64      125  |   -0.48 2141 |   -0.17 1796 |   -1.61 1686 |  East Carolina
2108  Nes Emeneke               =  -0.64       85  |   -0.45 2114 |   -0.19 1831 |   -7.40 2138 |  UC Irvine
2109  Marcus Banks              =  -0.65      180  |   -0.59 2255 |   -0.06 1653 |   -3.97 1893 |  The Citadel
2110  Da'Mori Lytch             =  -0.65      110  |   -0.01 1620 |   -0.64 2350 |   -4.51 1928 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Desmond Bellot Jr         =  -0.65       63  |   -1.12 2734 |   +0.47  985 |   -5.51 2000 |  Fordham
2112  Andrej Acimovic           =  -0.65       74  |   -0.08 1698 |   -0.57 2287 |   -2.75 1794 |  Missouri St.
2113  Zion Wilburn              =  -0.65       61  |   -0.18 1814 |   -0.47 2184 |   -1.45 1670 |  Georgia St.
2114  Luka Skoric               =  -0.66      107  |   -0.76 2445 |   +0.10 1458 |   +3.01 1269 |  San Diego St.
2115  Ruey Ruey                 =  -0.66      131  |   -0.46 2124 |   -0.20 1835 |  -11.91 2474 |  Niagara
2116  Dalton Scantlebury        =  -0.66      102  |   -0.16 1789 |   -0.50 2215 |   -5.51 2001 |  Penn
2117  Demari Williams           =  -0.66       73  |   +0.16 1438 |   -0.81 2535 |   -3.95 1892 |  UTSA
2118  Damone King               =  -0.66      127  |   -0.79 2490 |   +0.14 1414 |   -7.85 2173 |  Eastern Ky.
2119  Patrick McDonough         =  -0.66       65  |   -0.37 2018 |   -0.29 1961 |   -6.83 2093 |  Army West Point
2120  Brady Shoulders           =  -0.66      220  |   +0.12 1482 |   -0.78 2491 |   -9.91 2348 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Ethan Greenberg           =  -0.66      121  |   +0.19 1400 |   -0.85 2562 |   -7.21 2120 |  Air Force
2122  JaJuan Nicholls           =  -0.66      142  |   -0.97 2619 |   +0.31 1184 |  -14.66 2633 |  Southern Utah
2123  Joshua Obiora             =  -0.66      183  |   +0.01 1599 |   -0.67 2384 |   -7.81 2170 |  Delaware St.
2124  Zion Sensley              =  -0.67      256  |   -0.20 1834 |   -0.47 2181 |   +1.86 1375 |  LMU (CA)
2125  Jaevian Alston            =  -0.67       74  |   -0.58 2240 |   -0.09 1698 |  -12.39 2501 |  Coastal Carolina
2126  Tony Williams             =  -0.67      150  |   -0.75 2438 |   +0.08 1482 |   -1.33 1654 |  Fairfield
2127  Owen Kelly                =  -0.67      161  |   -0.71 2392 |   +0.04 1525 |   -6.45 2066 |  Lafayette
2128  Charles Barnes            =  -0.67      126  |   +0.07 1534 |   -0.74 2452 |   -7.99 2178 |  UNC Greensboro
2129  Cheick Sylla              =  -0.67       64  |   -0.27 1921 |   -0.40 2094 |   -2.49 1773 |  Massachusetts
2130  Will Shortt               =  -0.68      132  |   -0.74 2428 |   +0.06 1501 |  -12.12 2485 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Isaiah Alexander          =  -0.68      162  |   -0.57 2234 |   -0.11 1720 |   -3.71 1875 |  West Florida
2132  Edouard Benoit            =  -0.68      180  |   +0.53 1021 |   -1.21 2834 |   -3.66 1867 |  Lehigh
2133  Colt Langdon              =  -0.68       84  |   -0.32 1977 |   -0.36 2057 |   -1.44 1668 |  Marshall
2134  Justin Moore              =  -0.68      143  |   -0.80 2500 |   +0.12 1437 |   -9.79 2336 |  Hofstra
2135  Jaden Newell              =  -0.68       70  |   +0.38 1171 |   -1.07 2755 |  -17.76 2763 |  Jacksonville
2136  Armonii Benjamin          =  -0.69       78  |   -0.61 2285 |   -0.07 1674 |  -26.19 3031 |  Southern U.
2137  Tyler McKinley            =  -0.69       87  |   -0.58 2251 |   -0.10 1714 |   -1.31 1651 |  Charlotte
2138  Ralfs Rudusans            =  -0.69      100  |   -0.88 2567 |   +0.19 1344 |   -7.23 2121 |  Lehigh
2139  Javon Bennett             =  -0.69       63  |   +0.26 1312 |   -0.95 2655 |   -0.74 1603 |  Gonzaga
2140  Amar Amkou                =  -0.69       92  |   -1.18 2775 |   +0.49  958 |   -8.66 2245 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Treysen Eaglestaff        =  -0.69      141  |   +0.45 1089 |   -1.14 2795 |   -6.46 2068 |  UC San Diego
2142  Cole Scherer              =  -0.69      168  |   -0.44 2100 |   -0.25 1908 |  -12.33 2496 |  Eastern Wash.
2143  Mathis Courbon            =  -0.69      101  |   -1.08 2706 |   +0.39 1083 |   +5.88 1058 |  Murray St.
2144  Jotham Nweke              =  -0.69       94  |   -0.09 1714 |   -0.60 2313 |   +0.25 1512 |  Old Dominion
2145  AJ Abrams                 =  -0.69      134  |   -0.42 2073 |   -0.28 1945 |  -22.72 2942 |  Mississippi Val.
2146  Julen Iturbe              =  -0.70      187  |   -0.24 1878 |   -0.46 2170 |   -3.91 1890 |  American
2147  Jyi Dawkins               =  -0.70       90  |   +0.09 1502 |   -0.79 2504 |   -9.97 2351 |  Wofford
2148  Makhai Valentine          =  -0.70      166  |   -0.70 2371 |   +0.00 1578 |   +9.13  818 |  George Mason
2149  Alexander Daushvili       =  -0.70      158  |   -0.71 2394 |   +0.01 1561 |   -4.12 1899 |  VMI
2150  Andrew Alia               =  -0.70      188  |   +0.52 1030 |   -1.22 2839 |   -1.39 1666 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Noah Otshudi              =  -0.70      268  |   -1.05 2687 |   +0.35 1128 |   +2.24 1341 |  Marshall
2152  Nick Coval                =  -0.70       72  |   -1.15 2758 |   +0.45 1006 |   +0.52 1486 |  Davidson
2153  Sam Donald                =  -0.70      267  |   +0.87  707 |   -1.57 2990 |  -11.59 2455 |  Bellarmine
2154  Thomas Batties II         =  -0.70      186  |   -1.12 2733 |   +0.42 1044 |   -7.33 2132 |  Harvard
2155  Cameron Williams          =  -0.71       79  |   +0.56  982 |   -1.28 2872 |  -10.87 2409 |  Kent St.
2156  Tucker Anderson           =  -0.71       98  |   -0.20 1829 |   -0.52 2236 |   -9.21 2292 |  Central Ark.
2157  Daniel Rouzan             =  -0.71      112  |   -0.04 1656 |   -0.68 2389 |  -17.69 2760 |  Bethune-Cookman
2158  Mateo Esmeraldo           =  -0.71      258  |   +0.36 1204 |   -1.07 2760 |   -9.28 2296 |  Lipscomb
2159  Josh Akpovwa              =  -0.71       64  |   -1.07 2698 |   +0.35 1130 |  -26.32 3036 |  Texas Southern
2160  Bo Aldridge               =  -0.72      171  |   +0.03 1576 |   -0.75 2461 |  -10.13 2359 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  DJ Dudley                 =  -0.72      147  |   -0.62 2292 |   -0.10 1709 |  -12.05 2483 |  New Mexico St.
2162  Demar Burton              =  -0.72       94  |   -0.13 1749 |   -0.59 2301 |  -24.91 3005 |  Eastern Ill.
2163  Jacob Huggins             =  -0.72      129  |   -0.27 1912 |   -0.46 2167 |   -3.48 1853 |  Princeton
2164  AJ Patterson              =  -0.72      105  |   -0.12 1739 |   -0.61 2316 |   -8.57 2237 |  Air Force
2165  Kayden Allen              =  -0.72      104  |   -0.28 1928 |   -0.44 2143 |   +3.21 1252 |  Georgia Tech
2166  Oliver Kullamäe           =  -0.72      116  |   +0.14 1456 |   -0.86 2573 |   -0.32 1562 |  San Jose St.
2167  Brannon Martinsen         =  -0.72       80  |   -0.92 2587 |   +0.20 1332 |   +1.49 1408 |  San Diego
2168  Tuscan Onuoha             =  -0.73       63  |   -0.84 2531 |   +0.11 1442 |  -24.06 2981 |  Florida A&M
2169  James Morrow              =  -0.73      104  |   -0.48 2142 |   -0.25 1903 |  -14.46 2616 |  Jacksonville
2170  Jacob Furphy              =  -0.73       86  |   +0.29 1279 |   -1.02 2715 |   +0.60 1476 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Stef van Bussel           =  -0.73      132  |   +0.67  889 |   -1.40 2934 |   -3.04 1814 |  South Dakota
2172  Jacob Daniels             =  -0.73      211  |   +0.26 1322 |   -0.99 2690 |   -6.72 2083 |  Wofford
2173  Julius Halaifonua         =  -0.74      149  |   -0.26 1909 |   -0.47 2193 |   +4.46 1155 |  Oklahoma St.
2174  Alec Anigbata             =  -0.74      167  |   -1.34 2874 |   +0.60  835 |   -0.53 1586 |  Utah
2175  Jaiun Simon               =  -0.74       80  |   -0.71 2397 |   -0.03 1604 |   -1.45 1669 |  Dayton
2176  Will Feagles              =  -0.74       88  |   +0.21 1377 |   -0.94 2650 |   -1.90 1719 |  William & Mary
2177  Tim Walker                =  -0.74      129  |   -0.84 2528 |   +0.10 1463 |   -9.02 2280 |  New Haven
2178  Zoumana Traore            =  -0.74      156  |   -2.04 3084 |   +1.30  287 |   -8.80 2254 |  New Haven
2179  Truman Claytor IV         =  -0.74      304  |   -0.99 2631 |   +0.24 1275 |   -2.96 1807 |  Ga. Southern
2180  Elijah Brooks             =  -0.74      109  |   -0.40 2052 |   -0.35 2038 |   -8.63 2243 |  FGCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Matthew Zobrist           =  -0.75       84  |   -0.20 1828 |   -0.55 2266 |   -5.83 2024 |  Belmont
2182  Meechie White             =  -0.75       94  |   -0.45 2110 |   -0.30 1975 |   -7.24 2123 |  Indiana St.
2183  Marcus Whitlock           =  -0.75      136  |   +0.48 1067 |   -1.23 2842 |   -3.82 1884 |  Middle Tenn.
2184  Cbo Newton                =  -0.75      103  |   -0.26 1907 |   -0.49 2208 |   -7.30 2130 |  Tennessee Tech
2185  Ashton Williamson         =  -0.75       94  |   -0.33 1981 |   -0.42 2120 |   -6.68 2082 |  Purdue Fort Wayne
2186  Jalin Holland             =  -0.75      163  |   -0.91 2580 |   +0.16 1392 |   -2.44 1766 |  Colorado
2187  Gasper Skorjanc           =  -0.75      194  |   -1.74 3026 |   +0.99  487 |   -9.51 2314 |  East Texas A&M
2188  Ryan Abelman              =  -0.75      194  |   +0.95  645 |   -1.71 3027 |  -11.90 2473 |  Northern Ariz.
2189  Brock Felder              =  -0.76       73  |   +0.94  648 |   -1.70 3021 |  -16.19 2699 |  Weber St.
2190  Brendan Martin            =  -0.76       61  |   -0.73 2408 |   -0.03 1609 |   -7.16 2114 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Jamarion Batemon          =  -0.76      170  |   -0.42 2071 |   -0.34 2032 |   +4.22 1172 |  Iowa St.
2192  Clem Edomwonyin           =  -0.76      105  |   -0.31 1960 |   -0.45 2160 |   -7.18 2116 |  Drexel
2193  Ja'Corey Lipkins          =  -0.76      175  |   -0.26 1910 |   -0.49 2211 |   -8.56 2234 |  UNC Asheville
2194  Gregory Lawson            =  -0.76       62  |   -0.57 2230 |   -0.19 1822 |   -6.46 2069 |  Eastern Mich.
2195  Mason Abittan             =  -0.76      184  |   +0.80  781 |   -1.56 2987 |  -13.63 2564 |  Weber St.
2196  Owen Mackay               =  -0.76      184  |   -0.38 2031 |   -0.38 2078 |  -16.67 2715 |  Utah Tech
2197  Dayan Nessah              =  -0.77      150  |   -0.64 2316 |   -0.12 1742 |   -0.16 1551 |  Loyola Chicago
2198  Liam Koelsch              =  -0.77      111  |   +0.04 1570 |   -0.81 2527 |   -9.55 2319 |  Northeastern
2199  CJ Geathers               =  -0.77       74  |   +1.34  385 |   -2.11 3093 |   -3.00 1810 |  Arkansas St.
2200  Julius Clark              =  -0.77       66  |   -1.00 2643 |   +0.22 1294 |  -14.24 2606 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Tate Laczkowski           =  -0.77      164  |   -0.49 2149 |   -0.29 1952 |   -7.79 2167 |  Army West Point
2202  Neo Avdalas               =  -0.78      100  |   -0.14 1765 |   -0.63 2346 |   +2.32 1337 |  North Carolina
2203  Jaylen Curry              =  -0.78      190  |   -0.69 2360 |   -0.09 1692 |   +6.95  964 |  Virginia Tech
2204  Lincoln Goodwin           =  -0.78      158  |   +0.73  841 |   -1.51 2965 |   -1.57 1678 |  Kansas City
2205  Shay Stephens             =  -0.78      137  |   -0.63 2300 |   -0.15 1782 |   -6.44 2065 |  Western Ill.
2206  Jack Whitbourn            =  -0.78      143  |   -0.20 1833 |   -0.58 2292 |   -1.12 1633 |  Fordham
2207  Carlos Varela             =  -0.78      171  |   -0.42 2078 |   -0.36 2059 |  -13.11 2539 |  UMBC
2208  Tyrese Lacey              =  -0.78      117  |   +0.12 1474 |   -0.90 2612 |   -7.76 2163 |  Little Rock
2209  Arterio Morris            =  -0.78       81  |   -0.78 2473 |   -0.00 1582 |  -19.38 2827 |  Tennessee St.
2210  Axton Perry               =  -0.78       87  |   +0.37 1189 |   -1.16 2802 |  -11.01 2419 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Anthony Smith lll         =  -0.78      233  |   +1.30  407 |   -2.09 3091 |   -8.32 2208 |  Winthrop
2212  Hassan Washington         =  -0.79       82  |   -0.34 1993 |   -0.44 2154 |  -11.06 2421 |  Grambling
2213  Uchenna Amene             =  -0.79       63  |   -0.66 2329 |   -0.13 1751 |  -10.27 2369 |  Central Mich.
2214  Cameron Ward              =  -0.79      136  |   -0.11 1730 |   -0.68 2391 |   +5.62 1076 |  Michigan St.
2215  Dhani Miller              =  -0.79      140  |   -0.94 2595 |   +0.15 1398 |   -8.23 2202 |  Kent St.
2216  Duor Duor                 =  -0.79      127  |   -0.93 2592 |   +0.14 1405 |  -11.66 2458 |  N.C. Central
2217  Mason Blackwood           =  -0.79       77  |   -0.46 2128 |   -0.33 2011 |   -3.06 1816 |  St. Bonaventure
2218  Rashund Washington Jr     =  -0.79      165  |   -0.21 1844 |   -0.59 2295 |   -1.23 1646 |  UIC
2219  Dom Aekins                =  -0.79      194  |   -0.80 2496 |   +0.01 1571 |   -8.44 2225 |  Youngstown St.
2220  Jack Medalie              =  -0.79       84  |   -0.38 2027 |   -0.42 2115 |  -16.74 2725 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Gage Howard               =  -0.80      105  |   -0.79 2487 |   -0.01 1587 |  -11.82 2467 |  Loyola Maryland
2222  Jayden Williams           =  -0.80      170  |   -0.04 1661 |   -0.76 2468 |   -4.11 1898 |  Ga. Southern
2223  Timo George               =  -0.80      134  |   -0.01 1625 |   -0.78 2498 |   -6.43 2064 |  Portland
2224  Alexander Lesburt Jr.     =  -0.80      185  |   -0.64 2313 |   -0.16 1787 |   -6.75 2088 |  Merrimack
2225  Hassan Koureissi          =  -0.80      125  |   -1.27 2835 |   +0.47  988 |   -2.58 1781 |  Fordham
2226  Ty-Laur Johnson           =  -0.80      106  |   -0.44 2102 |   -0.36 2062 |  -17.40 2751 |  Tennessee St.
2227  Isaac Ondekane            =  -0.80      141  |   +0.21 1366 |   -1.02 2711 |  -12.59 2511 |  Omaha
2228  Davis Molnar              =  -0.81       70  |   -1.69 3010 |   +0.88  576 |   -2.34 1754 |  Furman
2229  Davis Kern                =  -0.81      177  |   +0.09 1505 |   -0.90 2603 |   -1.64 1689 |  South Dakota St.
2230  Steven Solano             =  -0.81       63  |   -0.51 2176 |   -0.30 1971 |  -17.10 2737 |  Delaware


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Dusan Eric                =  -0.81       77  |   -0.85 2546 |   +0.04 1523 |  -10.77 2402 |  Manhattan
2232  Ryder Bradley             =  -0.81      201  |   -0.19 1819 |   -0.62 2335 |  -19.27 2822 |  Oakland
2233  Jordi Rodriguez-Stegemeij =  -0.82       67  |   -0.76 2455 |   -0.05 1648 |   -3.58 1861 |  Charlotte
2234  Corey Caulker             =  -0.82      169  |   -0.18 1806 |   -0.64 2355 |   -0.71 1601 |  FIU
2235  Nas Hart                  =  -0.82      154  |   -0.30 1947 |   -0.52 2238 |   -3.67 1869 |  Quinnipiac
2236  Cameron Simpson           =  -0.82       63  |   -0.56 2225 |   -0.26 1912 |  -15.23 2659 |  Nicholls
2237  Christian Jones           =  -0.82      109  |   -0.32 1967 |   -0.51 2220 |  -11.47 2441 |  Long Beach St.
2238  Steven Reynolds III       =  -0.82      117  |   -0.71 2384 |   -0.12 1734 |   -8.57 2236 |  California Baptist
2239  Clayton Jewell            =  -0.82       92  |   -0.40 2054 |   -0.42 2127 |  -13.96 2590 |  Southeast Mo. St.
2240  Bradey Henige             =  -0.83      146  |   +0.05 1553 |   -0.88 2586 |   -3.41 1847 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Lucius Gibson-Savadel     =  -0.83      150  |   -0.65 2324 |   -0.18 1810 |  -21.30 2897 |  UMES
2242  Isaiah Brown              =  -0.83       79  |   +0.17 1427 |   -1.00 2703 |  -17.27 2743 |  North Florida
2243  Ace Talbert               =  -0.83      142  |   -0.74 2430 |   -0.09 1696 |  -14.07 2600 |  Gardner-Webb
2244  Trevor Best               =  -0.84      198  |   -0.83 2527 |   -0.00 1579 |   +0.41 1499 |  East Carolina
2245  Rajan Roberts             =  -0.84      115  |   +0.01 1597 |   -0.84 2553 |   -1.17 1640 |  Valparaiso
2246  Sasha Savkov              =  -0.84      176  |   -0.41 2064 |   -0.42 2128 |   -1.21 1644 |  UT Martin
2247  Alec Squires              =  -0.84      121  |   -0.15 1781 |   -0.69 2402 |   -2.23 1746 |  South Dakota St.
2248  Max Garcia-Plata          =  -0.84       90  |   -0.55 2214 |   -0.29 1954 |  -18.27 2779 |  UIW
2249  Jae'Coby Osborne          =  -0.84      183  |   -0.27 1913 |   -0.58 2291 |  -10.73 2400 |  New Mexico St.
2250  Lionel Larvadain          =  -0.84      102  |   -1.26 2832 |   +0.42 1045 |  -23.90 2976 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Davee Flowers             =  -0.85      109  |   -0.37 2017 |   -0.48 2200 |  -11.56 2452 |  Western Ill.
2252  Donovan Oday              =  -0.85      234  |   +0.75  820 |   -1.60 2995 |   -6.96 2101 |  Troy
2253  Cristian Sanon            =  -0.85      168  |   -0.73 2417 |   -0.12 1732 |  -11.49 2444 |  N.C. Central
2254  Jayden Cooper             =  -0.85      122  |   -1.58 2981 |   +0.73  712 |   -8.79 2253 |  ETSU
2255  EJ Mosley                 =  -0.85      162  |   -0.14 1760 |   -0.72 2430 |   -3.10 1822 |  Purdue Fort Wayne
2256  Mason Santiago            =  -0.85       60  |   -1.13 2740 |   +0.28 1228 |  -19.17 2820 |  Saint Peter's
2257  EESHER.SINGH.SARAI        =  -0.85       99  |   +0.41 1147 |   -1.26 2865 |  -15.24 2660 |  Winthrop
2258  All Wright                =  -0.86      242  |   +0.06 1549 |   -0.91 2618 |   +1.25 1426 |  LMU (CA)
2259  Dylan Godfrey             =  -0.86      176  |   +0.08 1516 |   -0.94 2640 |   -3.94 1891 |  Binghamton
2260  Seth Hubbard              =  -0.86      158  |   -0.42 2074 |   -0.44 2151 |  -12.92 2530 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Jaylan Ouwinga            =  -0.86      220  |   -1.14 2744 |   +0.28 1235 |   -4.37 1921 |  Toledo
2262  Novak Manojlovic          =  -0.86      118  |   -0.56 2215 |   -0.31 1982 |   -9.82 2340 |  Manhattan
2263  Colby Garland             =  -0.86      187  |   -0.98 2630 |   +0.12 1432 |   +3.04 1263 |  Georgia Tech
2264  Ryan Tolliver             =  -0.86      104  |   -0.69 2368 |   -0.17 1797 |  -16.25 2702 |  Northern Ky.
2265  BB.WASHINGTON             =  -0.86       68  |   +0.26 1321 |   -1.12 2782 |  -12.02 2481 |  FGCU
2266  Caleb Walker              =  -0.86      230  |   +0.44 1113 |   -1.31 2888 |   -4.86 1956 |  Air Force
2267  Nathan Kirk               =  -0.87       65  |   -0.42 2083 |   -0.44 2147 |   -6.72 2086 |  Iona
2268  Richie Rosa               =  -0.87      108  |   -1.30 2846 |   +0.43 1027 |  -17.06 2734 |  Rider
2269  Jerry Guerrero            =  -0.87      106  |   +0.20 1389 |   -1.06 2753 |  -11.95 2476 |  Canisius
2270  Brandon Stores Jr.        =  -0.87      199  |   -0.73 2409 |   -0.14 1773 |  -13.71 2570 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  AJ Dixon                  =  -0.87       62  |   -0.60 2275 |   -0.27 1936 |   -9.75 2332 |  Utah Valley
2272  Jalen StClair             =  -0.87       86  |   -0.36 2007 |   -0.52 2231 |  -10.78 2403 |  Delaware St.
2273  Keyon Kensie Jr.          =  -0.88       67  |   +0.07 1525 |   -0.95 2654 |   -7.47 2145 |  Nevada
2274  Gio Sanford               =  -0.88      108  |   -0.59 2252 |   -0.29 1958 |  -14.57 2627 |  Southeastern La.
2275  Jarron Talley             =  -0.88       60  |   -0.56 2217 |   -0.32 1999 |  -21.25 2895 |  North Ala.
2276  McCaden Adams             =  -0.88      203  |   +0.16 1439 |   -1.03 2725 |   -9.57 2322 |  Long Beach St.
2277  Jacob Hogarth             =  -0.88       79  |   -0.63 2308 |   -0.25 1902 |   -5.55 2005 |  James Madison
2278  Akbar Waheed III          =  -0.88       70  |   -1.08 2703 |   +0.19 1341 |   -1.74 1698 |  St. Bonaventure
2279  Nate Malosa               =  -0.89      141  |   -1.20 2788 |   +0.31 1180 |  -16.48 2708 |  Milwaukee
2280  Jake Blackburn            =  -0.89      105  |   -0.62 2290 |   -0.27 1938 |   -6.15 2047 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Alfredo Addesa            =  -0.89       77  |   -0.46 2118 |   -0.43 2137 |  -10.65 2396 |  Lehigh
2282  Mathok Majok              =  -0.89       92  |   -0.15 1778 |   -0.74 2450 |  -10.55 2391 |  Charleston So.
2283  Ante Beljan               =  -0.89       70  |   -0.19 1817 |   -0.70 2417 |   -9.86 2345 |  UNC Greensboro
2284  Mason Nicholson           =  -0.89       96  |   +0.10 1494 |   -0.99 2693 |   -4.36 1920 |  Georgia St.
2285  Elijah Hayeems            =  -0.89       66  |   -1.69 3009 |   +0.80  653 |   -9.51 2316 |  Bryant
2286  Kyle Marshall             =  -0.89      116  |   -0.74 2431 |   -0.15 1775 |  -15.41 2669 |  Bucknell
2287  Aleksander Pachucki       =  -0.89      269  |   -0.07 1694 |   -0.82 2539 |  -12.84 2523 |  Bucknell
2288  Lureon Walker             =  -0.89       66  |   -0.66 2334 |   -0.23 1882 |  -18.87 2808 |  Monmouth
2289  Colby Duggan              =  -0.90      147  |   -0.98 2628 |   +0.08 1477 |   +5.98 1048 |  Boston College
2290  Jael Martin               =  -0.90      129  |   -0.06 1679 |   -0.84 2551 |   -8.25 2203 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Azmar Abdullah            =  -0.90      208  |   -0.78 2477 |   -0.12 1739 |   -0.75 1605 |  Boston U.
2292  Abdou Khadre Kébé         =  -0.90      224  |   -0.39 2048 |   -0.51 2227 |   -9.25 2293 |  Mount St. Mary's
2293  Ian Smikle                =  -0.91      104  |   +0.21 1361 |   -1.12 2784 |  -10.53 2388 |  UNI
2294  Alex Kazanecki            =  -0.91       67  |   -0.24 1888 |   -0.66 2376 |  -14.30 2608 |  Delaware
2295  Miikka Muurinen           =  -0.91      129  |   -0.42 2075 |   -0.49 2209 |   +4.59 1145 |  Arkansas
2296  Justin Menard             =  -0.91      181  |   +0.30 1269 |   -1.21 2832 |   -3.47 1851 |  Colorado St.
2297  Matt Mbole                =  -0.91       74  |   -0.91 2579 |   +0.00 1575 |   -4.34 1916 |  UAB
2298  Always Wright             =  -0.91       60  |   -0.36 2002 |   -0.56 2273 |  -13.22 2546 |  UTRGV
2299  SAM.SIMMONS               =  -0.92       81  |   +0.25 1330 |   -1.16 2807 |   -7.43 2141 |  Richmond
2300  Trevor Manhertz           =  -0.92       98  |   +0.06 1548 |   -0.97 2681 |   +5.89 1057 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Julius Price              =  -0.92      255  |   +0.08 1517 |   -1.00 2697 |   +2.91 1282 |  Stanford
2302  Bryson Wilson             =  -0.92       94  |   -1.21 2796 |   +0.29 1207 |  -15.48 2672 |  Saint Peter's
2303  Stevie Elam               =  -0.92      126  |   +0.03 1575 |   -0.95 2659 |   +0.70 1466 |  Miami (OH)
2304  Nick Jefferson            =  -0.92      144  |   -0.95 2597 |   +0.03 1545 |  -11.16 2425 |  Hofstra
2305  Kellen Hampton            =  -0.92       80  |   -0.42 2080 |   -0.50 2213 |   -7.39 2135 |  Hawaii
2306  KJ Tenner                 =  -0.92      216  |   -0.37 2016 |   -0.56 2271 |   -0.19 1552 |  UTSA
2307  Aidan Braccia             =  -0.92       61  |   -0.23 1870 |   -0.69 2407 |   -5.38 1985 |  San Francisco
2308  Jackson Ball              =  -0.92       62  |   +0.01 1592 |   -0.94 2643 |   -3.53 1857 |  Wisconsin
2309  Sebastian Hartmann        =  -0.92      166  |   -0.19 1827 |   -0.73 2444 |   -4.57 1931 |  Kansas City
2310  Maksim Brnovic            =  -0.93       88  |   +0.31 1256 |   -1.24 2852 |   -0.30 1560 |  Arizona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Leo Beath                 =  -0.93      180  |   +0.05 1559 |   -0.97 2680 |   -5.34 1982 |  UC San Diego
2312  Darius Kane               =  -0.93      155  |   -0.06 1676 |   -0.87 2581 |  -13.53 2560 |  N.C. Central
2313  Mason Watkins             =  -0.93      200  |   -1.57 2979 |   +0.64  791 |  -11.40 2436 |  North Florida
2314  Jovani Ruff               =  -0.93       95  |   -1.29 2841 |   +0.36 1118 |   -0.85 1614 |  California
2315  Xavier Shegog             =  -0.93       67  |   -1.33 2863 |   +0.40 1072 |  -20.58 2867 |  West Ga.
2316  Xander Alarie             =  -0.93      109  |   -1.79 3043 |   +0.86  594 |   -4.82 1949 |  Bradley
2317  Jeremy Nyakundi           =  -0.93       67  |   -0.41 2062 |   -0.53 2248 |  -31.15 3086 |  Ark.-Pine Bluff
2318  Alex Bruskotter           =  -0.93      117  |   -0.81 2503 |   -0.13 1747 |  -15.67 2679 |  Cleveland St.
2319  Connor Sevilla            =  -0.93      140  |   -1.16 2765 |   +0.23 1285 |   +0.54 1482 |  UC Davis
2320  Derek Edmond              =  -0.93      193  |   -0.84 2529 |   -0.10 1703 |  -10.17 2361 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Jaiden Haynes             =  -0.93      227  |   -0.78 2471 |   -0.16 1785 |   -8.74 2249 |  Youngstown St.
2322  Trey Moss                 =  -0.94      140  |   -0.20 1841 |   -0.73 2447 |   -6.81 2092 |  La Salle
2323  Jayden Hastings           =  -0.94       61  |   -0.27 1915 |   -0.67 2383 |   -5.38 1986 |  Cincinnati
2324  Pedro Santos              =  -0.94      104  |   -0.75 2435 |   -0.19 1824 |   -8.46 2226 |  UAlbany
2325  Jaelon Germany            =  -0.94      178  |   -1.04 2669 |   +0.10 1465 |  -10.13 2360 |  Holy Cross
2326  Christian Alston          =  -0.94       74  |   +0.47 1074 |   -1.41 2936 |  -21.94 2918 |  Tennessee St.
2327  Kyle Grill                =  -0.94      123  |   -0.99 2632 |   +0.04 1524 |   -4.91 1960 |  Bradley
2328  Will Lovings-Watts        =  -0.94      200  |   -0.04 1657 |   -0.91 2615 |  -12.78 2520 |  Chicago St.
2329  Aaron Bliss               =  -0.95       89  |   +0.10 1499 |   -1.04 2733 |  -20.60 2869 |  Utah Tech
2330  Dalen Davis               =  -0.95      120  |   -0.74 2426 |   -0.21 1850 |   -5.33 1981 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Duce Paschal              =  -0.95       91  |   -0.77 2460 |   -0.18 1813 |   -9.19 2289 |  Indiana St.
2332  Chase DeGraffenried       =  -0.95      117  |   -0.66 2330 |   -0.29 1959 |  -14.85 2643 |  Southern Utah
2333  Ahmad Henderson II        =  -0.95      117  |   -1.25 2819 |   +0.30 1194 |   -3.06 1817 |  UIC
2334  Carmelo Adkins            =  -0.95      196  |   -0.51 2171 |   -0.44 2145 |   -3.27 1829 |  Rice
2335  Samuel Obenjo             =  -0.95      158  |   -1.30 2848 |   +0.34 1141 |  -15.90 2689 |  Robert Morris
2336  Hunter Te Ratana          =  -0.95      142  |   -1.15 2754 |   +0.19 1339 |  -15.22 2658 |  Mercyhurst
2337  Assane Mbaye              =  -0.96       76  |   -0.43 2091 |   -0.53 2247 |  -23.07 2954 |  Florida A&M
2338  Deke Thompson             =  -0.96      183  |   -1.22 2798 |   +0.26 1249 |  -11.58 2454 |  Omaha
2339  Abdoulaye Fall            =  -0.96      172  |   -1.53 2956 |   +0.57  870 |   -5.80 2021 |  UAlbany
2340  Cameron Elwer             =  -0.96      133  |   +0.26 1308 |   -1.23 2846 |   +1.36 1417 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Logan Rodriguez           =  -0.96       61  |   -1.68 3007 |   +0.71  724 |  -15.55 2674 |  Marist
2342  Lucas Scroggins           =  -0.96      115  |   -0.71 2390 |   -0.26 1910 |   -3.88 1889 |  UIC
2343  Ahmed Nedal Abdelrahman   =  -0.97      130  |   +0.02 1584 |   -0.99 2688 |  -19.58 2833 |  Texas Southern
2344  Nicholas Errica           =  -0.97       72  |   -0.55 2205 |   -0.42 2119 |  -11.60 2457 |  Charleston So.
2345  Max Gaspa                 =  -0.97      164  |   -0.98 2627 |   +0.01 1564 |   -4.90 1958 |  Bradley
2346  Andrew Hilman             =  -0.97      117  |   -0.52 2186 |   -0.45 2157 |   -1.91 1720 |  San Francisco
2347  Josh Ibukunoluwa          =  -0.97       77  |   -1.30 2851 |   +0.33 1156 |   -9.59 2324 |  Bradley
2348  Christian Henry           =  -0.97      113  |   -0.78 2480 |   -0.19 1821 |  -10.27 2370 |  Kent St.
2349  Robbie Long III           =  -0.97      126  |   -0.87 2558 |   -0.10 1719 |  -11.40 2437 |  Loyola Maryland
2350  Jayden Harrington         =  -0.98       64  |   -1.14 2751 |   +0.17 1379 |  -14.31 2609 |  Colgate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Heri Bukinga              =  -0.98       63  |   -0.74 2422 |   -0.24 1891 |  -19.00 2815 |  Omaha
2352  Anthony Igiede            =  -0.98      239  |   +0.14 1453 |   -1.12 2783 |   -5.57 2006 |  Southern Miss.
2353  Mike White                =  -0.98       94  |   -0.71 2387 |   -0.27 1940 |  -20.45 2864 |  ULM
2354  Bobby Crawford Jr         =  -0.98       80  |   -0.71 2383 |   -0.27 1943 |   -7.51 2148 |  UTRGV
2355  Jacob Taylor              =  -0.98      214  |   -1.40 2903 |   +0.42 1038 |   -5.03 1967 |  Charleston So.
2356  Kingston McKoy            =  -0.98      129  |   -1.33 2864 |   +0.34 1148 |   -8.65 2244 |  Colgate
2357  Ebo Wilson                =  -0.99       69  |   -0.78 2478 |   -0.21 1853 |  -23.04 2952 |  Jackson St.
2358  Davis Bynum               =  -0.99      113  |   -0.54 2198 |   -0.45 2159 |  -22.42 2937 |  Prairie View
2359  Nasir Whitlock            =  -0.99      169  |   -0.48 2140 |   -0.51 2230 |   +3.99 1197 |  Georgia Tech
2360  Sublime Gbiegba           =  -0.99       95  |   -0.07 1690 |   -0.92 2625 |   -8.23 2200 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Thomas Ndong              =  -0.99       86  |   -0.55 2206 |   -0.44 2153 |   +2.97 1276 |  Saint Mary's (CA)
2362  Makhi Myles               =  -1.00       99  |   +0.54 1011 |   -1.53 2973 |  -20.92 2882 |  Stetson
2363  John Carter               =  -1.00       99  |   -1.15 2760 |   +0.16 1389 |   +0.75 1460 |  Davidson
2364  Josh Baldwin              =  -1.00      128  |   -0.38 2029 |   -0.62 2328 |   -8.34 2215 |  William & Mary
2365  Yaniel Rivera             =  -1.00      148  |   -0.67 2344 |   -0.33 2008 |   -9.43 2306 |  Abilene Christian
2366  DeVontes Cobbs            =  -1.00       80  |   -0.12 1745 |   -0.88 2590 |   -7.46 2143 |  Alabama A&M
2367  Dre Kindell               =  -1.00      226  |   +0.25 1325 |   -1.26 2862 |   -0.50 1582 |  Drake
2368  Abijah Franklin           =  -1.00      167  |   -0.40 2053 |   -0.61 2317 |   +1.64 1389 |  Furman
2369  Jordan Cain               =  -1.00       76  |   -1.43 2910 |   +0.42 1037 |  -11.38 2434 |  Western Ill.
2370  Nick Petronio             =  -1.01      197  |   -0.43 2089 |   -0.57 2288 |   -8.35 2218 |  Delaware


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Jahki Howard              =  -1.01      138  |   +0.54 1003 |   -1.55 2979 |   -8.94 2275 |  LIU
2372  TJ Coulter                =  -1.01       87  |   -0.32 1970 |   -0.69 2405 |   -1.32 1652 |  Nevada
2373  Josh Hayes                =  -1.01       98  |   -0.42 2077 |   -0.59 2298 |   -8.88 2264 |  Tarleton St.
2374  Thiago Sucatzky           =  -1.02      165  |   -0.11 1734 |   -0.91 2614 |  -19.76 2840 |  Stetson
2375  Carson Schwieger          =  -1.02      138  |   +0.14 1460 |   -1.15 2800 |   -5.61 2010 |  Tulane
2376  Sherman Weatherspoon IV   =  -1.02       73  |   -0.50 2161 |   -0.52 2233 |   -7.30 2129 |  Utah Valley
2377  Kaidon Rayfield           =  -1.02      121  |   -1.02 2659 |   +0.00 1573 |  -14.48 2618 |  Northern Colo.
2378  Darnez Slater             =  -1.02       97  |   -1.55 2963 |   +0.53  921 |  -11.06 2420 |  Montana St.
2379  Robert Hinton             =  -1.02      187  |   +0.33 1236 |   -1.35 2907 |   -8.11 2189 |  Harvard
2380  Colin Smith               =  -1.02      102  |   -1.47 2931 |   +0.44 1014 |   -4.72 1938 |  Northwestern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Jean Paul Ndong           =  -1.03      107  |   -1.02 2658 |   -0.00 1581 |  -15.30 2666 |  UMBC
2382  Gavin Lowe                =  -1.03      198  |   -0.09 1716 |   -0.93 2636 |  -15.04 2650 |  Weber St.
2383  Courtney Wallace          =  -1.03      200  |   -0.66 2328 |   -0.37 2072 |   -6.87 2095 |  Yale
2384  EJ Ryans                  =  -1.03      177  |   +0.19 1407 |   -1.22 2836 |   -2.64 1786 |  South Dakota St.
2385  Jeremiah Kwarteng         =  -1.03      162  |   -1.02 2657 |   -0.01 1590 |   -7.88 2174 |  Morgan St.
2386  Terry Coner Jr.           =  -1.03      220  |   -0.24 1884 |   -0.79 2505 |   -6.22 2054 |  California Baptist
2387  Eli Wilborn               =  -1.03       87  |   -1.04 2674 |   +0.01 1572 |  -10.99 2418 |  Merrimack
2388  Elijah Perkins            =  -1.03       80  |   -1.50 2946 |   +0.47  992 |  -16.70 2719 |  Saint Peter's
2389  Christian Valarezo        =  -1.04       88  |   +0.06 1545 |   -1.09 2772 |   -9.19 2288 |  West Florida
2390  Ziyade Ndancky            =  -1.04      147  |   -0.51 2179 |   -0.52 2244 |  -18.44 2787 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Hunter Adam               =  -1.04      223  |   -0.41 2066 |   -0.63 2337 |   -4.86 1955 |  Portland
2392  Jaylen Robinson           =  -1.04      127  |   -0.30 1954 |   -0.73 2448 |   -7.80 2169 |  Sacred Heart
2393  Noah Collier              =  -1.04      166  |   +0.20 1392 |   -1.24 2851 |   -5.02 1965 |  La Salle
2394  Mohamed Diakite           =  -1.04      221  |   +0.12 1472 |   -1.17 2809 |  -10.33 2371 |  East Texas A&M
2395  Ismail Habib              =  -1.05      183  |   -0.73 2418 |   -0.31 1994 |  -12.70 2515 |  UIW
2396  Javion Guy-King           =  -1.05       86  |   -1.12 2732 |   +0.07 1485 |  -10.68 2397 |  Ball St.
2397  Redd Thompson Jr.         =  -1.05      230  |   -0.12 1743 |   -0.93 2630 |   -9.20 2291 |  Mount St. Mary's
2398  Randall Pettus II         =  -1.05      206  |   -0.30 1948 |   -0.75 2459 |   -9.17 2286 |  Elon
2399  AJ Rodriguez              =  -1.05      115  |   -0.87 2557 |   -0.18 1816 |  -23.02 2950 |  Wagner
2400  Alessio Calamita          =  -1.05       97  |   -0.72 2401 |   -0.33 2016 |   -9.88 2346 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Riley Parker              =  -1.05      187  |   -0.00 1614 |   -1.05 2740 |   -5.53 2003 |  Portland
2402  Tyler Jones               =  -1.05      280  |   -1.65 3001 |   +0.60  839 |   -3.86 1888 |  UAlbany
2403  JaQualon "JQ" Roberts     =  -1.05       81  |   -0.78 2482 |   -0.27 1928 |   -1.49 1673 |  Davidson
2404  Ras Elijah Godbolt        =  -1.05      105  |   -1.20 2789 |   +0.14 1406 |  -16.41 2706 |  FDU
2405  Tycen McDaniels           =  -1.05      130  |   -0.82 2522 |   -0.23 1887 |   -2.47 1770 |  UT Arlington
2406  Erik Taylor               =  -1.06      114  |   -0.18 1805 |   -0.88 2594 |  -13.58 2562 |  Presbyterian
2407  Ozgur Cengiz              =  -1.06      111  |   -0.63 2304 |   -0.44 2139 |   -5.41 1988 |  Stony Brook
2408  KJ Garris Jr              =  -1.06      216  |   -0.64 2318 |   -0.42 2117 |  -14.55 2622 |  Robert Morris
2409  Josh Dixon                =  -1.07      142  |   +1.18  476 |   -2.24 3109 |   -5.97 2031 |  Ga. Southern
2410  Will Harper III           =  -1.07       62  |   -1.21 2795 |   +0.14 1407 |   -8.99 2277 |  Richmond


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Antoine Almuttar          =  -1.07      178  |   -0.18 1807 |   -0.89 2599 |  -12.32 2494 |  Northwestern St.
2412  Ricky Liburd              =  -1.07      136  |   +0.08 1511 |   -1.16 2804 |   -3.64 1864 |  Michigan
2413  Adrian Petkovic           =  -1.07       71  |   -1.14 2749 |   +0.07 1494 |   -9.00 2279 |  Drexel
2414  William Kassi             =  -1.08      101  |   +0.62  928 |   -1.70 3024 |  -23.14 2956 |  Oakland
2415  Cameron Hiatt             =  -1.08      117  |   -0.22 1856 |   -0.86 2577 |   -7.75 2161 |  Dartmouth
2416  Parker Seithel            =  -1.08       69  |   -0.82 2521 |   -0.26 1916 |  -19.76 2839 |  Lindenwood
2417  Daniel Ntambwe            =  -1.08      104  |   -0.68 2350 |   -0.40 2098 |  -23.36 2963 |  Eastern Ill.
2418  DJ Daniel                 =  -1.08       90  |   -0.51 2173 |   -0.57 2282 |  -14.97 2646 |  Gardner-Webb
2419  Bowyn Beatty              =  -1.08       80  |   -0.68 2355 |   -0.40 2092 |  -12.99 2533 |  La Salle
2420  Jasteven Walker           =  -1.08       62  |   -0.45 2112 |   -0.63 2343 |  -22.34 2934 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Travis Perry              =  -1.08       94  |   -0.71 2389 |   -0.37 2073 |   -3.72 1876 |  Dayton
2422  Darrion Baker             =  -1.08      101  |   -0.47 2136 |   -0.61 2323 |  -16.59 2713 |  SIUE
2423  Noah Pagotto              =  -1.09      213  |   -0.37 2019 |   -0.72 2429 |  -10.88 2410 |  Northern Ky.
2424  Bryson Cokley             =  -1.09      188  |   +0.21 1376 |   -1.29 2880 |   -8.86 2259 |  Elon
2425  Iverson King              =  -1.09      113  |   +0.25 1327 |   -1.34 2898 |  -12.59 2510 |  Presbyterian
2426  Grant Gondrezick II       =  -1.09       68  |   -0.15 1782 |   -0.93 2638 |  -14.57 2624 |  Jacksonville St.
2427  Leo Ricketts              =  -1.09      165  |   -0.49 2147 |   -0.60 2311 |  -12.77 2519 |  Loyola Maryland
2428  Antoine Shannon           =  -1.09       84  |   -0.59 2260 |   -0.50 2214 |  -15.29 2663 |  Grambling
2429  Lukas Bojovic             =  -1.09       69  |   -1.65 3000 |   +0.56  883 |   -1.15 1638 |  Wake Forest
2430  Taj Glover                =  -1.09       69  |   -0.84 2532 |   -0.25 1900 |  -15.05 2651 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Caleb Middleton           =  -1.09      101  |   -0.09 1713 |   -1.00 2701 |  -13.77 2578 |  Coastal Carolina
2432  Christian Matos           =  -1.09      115  |   +0.02 1589 |   -1.11 2777 |   -4.87 1957 |  Chattanooga
2433  Elijah Kelly              =  -1.10      102  |   -1.39 2892 |   +0.29 1214 |  -11.93 2475 |  Longwood
2434  Jake DiMichele            =  -1.10       98  |   -0.54 2201 |   -0.55 2267 |   -7.02 2106 |  Duquesne
2435  Samuel Dada               =  -1.10       93  |   +0.24 1338 |   -1.33 2894 |  -13.20 2544 |  Western Caro.
2436  K'Jei Parker              =  -1.10      102  |   -1.49 2942 |   +0.40 1074 |  -10.07 2355 |  Ball St.
2437  Che Brogan                =  -1.10       60  |   -0.50 2166 |   -0.59 2306 |  -10.71 2399 |  Ohio
2438  Chris Komin               =  -1.10      210  |   +0.47 1069 |   -1.58 2991 |  -12.43 2502 |  Northern Ariz.
2439  Samuel Shoptaw            =  -1.10      168  |   +0.00 1605 |   -1.11 2773 |   -3.80 1880 |  South Alabama
2440  Dan Civello               =  -1.11       79  |   -0.24 1885 |   -0.86 2575 |  -10.39 2373 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Peyton White              =  -1.11      155  |   -0.24 1887 |   -0.87 2580 |   +0.08 1525 |  Nevada
2442  Dylan Sanders             =  -1.12      141  |   -0.13 1756 |   -0.98 2687 |  -16.95 2732 |  Southern Utah
2443  Kevin de Kovachich        =  -1.12       73  |   -0.97 2622 |   -0.14 1770 |   -8.75 2250 |  Middle Tenn.
2444  JJ Chaikovsky             =  -1.12       79  |   -1.05 2688 |   -0.07 1663 |  -14.57 2625 |  Long Beach St.
2445  Jayden Thomas             =  -1.12       93  |   +0.06 1547 |   -1.18 2817 |  -18.26 2777 |  UIW
2446  N'famara Dabo             =  -1.12      221  |   -0.60 2276 |   -0.52 2240 |   -3.64 1865 |  Brown
2447  Dionjahe Thomas           =  -1.13       88  |   -0.59 2258 |   -0.54 2255 |  -16.81 2727 |  Northwestern St.
2448  Kieran Mullen             =  -1.13       87  |   -0.71 2381 |   -0.42 2125 |   -3.31 1835 |  Fla. Atlantic
2449  Devon Malcolm             =  -1.13      111  |   -2.64 3126 |   +1.51  206 |   -9.45 2309 |  UC Riverside
2450  Ryan Bewley               =  -1.13      125  |   -0.73 2420 |   -0.39 2089 |  -14.38 2611 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Jonny Jordan Jr.          =  -1.13      177  |   -0.96 2609 |   -0.18 1807 |  -11.49 2442 |  Omaha
2452  Jamese Jordan             =  -1.13       80  |   -0.48 2144 |   -0.65 2367 |  -22.07 2925 |  Norfolk St.
2453  Daivion Traylor           =  -1.13      168  |   +0.02 1583 |   -1.15 2799 |   -9.19 2290 |  Western Ill.
2454  Kjay Bradley              =  -1.13      202  |   -0.62 2291 |   -0.52 2234 |   -1.80 1706 |  CSU Bakersfield
2455  Tayeshawn Cunningham-Pemb =  -1.14      163  |   -0.43 2085 |   -0.71 2423 |   -6.64 2079 |  Quinnipiac
2456  Aidan Able                =  -1.14      231  |   -0.86 2551 |   -0.28 1948 |  -13.86 2587 |  UMBC
2457  Felipe Patino             =  -1.14      114  |   -0.56 2216 |   -0.58 2294 |  -19.46 2829 |  Stonehill
2458  Jacob Zhu                 =  -1.14      110  |   +0.05 1558 |   -1.19 2823 |  -13.11 2538 |  Western Caro.
2459  Victor Yimga Moukouri     =  -1.14       85  |   -0.06 1680 |   -1.08 2767 |  -12.72 2516 |  Abilene Christian
2460  Malachi Brown             =  -1.14      133  |   -1.02 2656 |   -0.12 1743 |  -11.89 2472 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Marcus Wilson             =  -1.14      123  |   -0.74 2424 |   -0.40 2099 |  -10.71 2398 |  Sacramento St.
2462  DJ Hubbard                =  -1.15      199  |   -1.09 2712 |   -0.06 1652 |   -6.06 2038 |  Charleston So.
2463  Maurice Vassel            =  -1.15       82  |   -0.81 2504 |   -0.34 2033 |  -19.42 2828 |  N.C. Central
2464  Ashton Williams           =  -1.15       65  |   -0.59 2264 |   -0.56 2272 |  -24.68 2996 |  Florida A&M
2465  Alex Doyle                =  -1.16      132  |   -0.39 2039 |   -0.77 2479 |  -20.98 2887 |  Stetson
2466  Keon Mitchell             =  -1.16      105  |   -0.62 2293 |   -0.54 2258 |  -18.46 2788 |  Norfolk St.
2467  Mikkel Tyne               =  -1.16      139  |   -0.45 2115 |   -0.71 2419 |  -10.45 2382 |  Buffalo
2468  Deuce Drake               =  -1.16       89  |   +0.19 1404 |   -1.35 2902 |   -9.36 2302 |  Temple
2469  Amare Hereford            =  -1.16      177  |   -0.20 1838 |   -0.96 2670 |  -15.86 2687 |  Milwaukee
2470  Kole Grandison            =  -1.17       61  |   -0.05 1673 |   -1.11 2779 |   +1.67 1387 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Cameron Brown             =  -1.17       95  |   -0.39 2047 |   -0.78 2488 |  -13.38 2553 |  Little Rock
2472  Jacob Hudson              =  -1.18       76  |   -1.37 2884 |   +0.20 1331 |  -28.62 3062 |  Gardner-Webb
2473  Robert Davis Jr.          =  -1.18      171  |   +0.45 1098 |   -1.63 3001 |  -11.74 2461 |  Troy
2474  Ryan Pettis               =  -1.18       97  |   -1.05 2682 |   -0.13 1755 |  -23.36 2964 |  Wagner
2475  Jaylen Jones              =  -1.18      135  |   +0.20 1384 |   -1.38 2921 |  -17.77 2765 |  Bethune-Cookman
2476  Josiah Lawson             =  -1.18      117  |   -0.67 2345 |   -0.51 2226 |   -4.82 1948 |  Howard
2477  Brandon Arnold            =  -1.18      102  |   -1.29 2843 |   +0.11 1446 |   -9.80 2338 |  Marist
2478  Reece Robinson            =  -1.19      145  |   -0.39 2040 |   -0.80 2520 |   -7.88 2175 |  North Texas
2479  Kam Martin                =  -1.20      135  |   -0.74 2429 |   -0.45 2163 |  -13.98 2595 |  Denver
2480  Ben Eisendrath            =  -1.20      178  |   -0.55 2213 |   -0.64 2357 |   -8.76 2251 |  Harvard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  MJ Thomas                 =  -1.20       87  |   -0.39 2037 |   -0.81 2533 |  -11.12 2424 |  UNLV
2482  Stephen Osei              =  -1.20       87  |   -0.85 2538 |   -0.35 2048 |  -22.03 2924 |  Monmouth
2483  Mobi Ikegwuruka           =  -1.20      116  |   -0.58 2248 |   -0.62 2326 |  -12.01 2480 |  Troy
2484  Dragos Lungu              =  -1.20      185  |   +0.66  897 |   -1.86 3057 |   -2.47 1771 |  Fresno St.
2485  Andrin Njock              =  -1.20       68  |   -1.51 2952 |   +0.31 1174 |  -12.65 2513 |  App State
2486  Jaxson Whitaker           =  -1.20      162  |   +1.20  461 |   -2.40 3122 |   -9.49 2312 |  Central Mich.
2487  Trevion LaBeaux           =  -1.20      109  |   -0.14 1763 |   -1.07 2754 |  -10.23 2368 |  Western Ky.
2488  Louis Bond                =  -1.21      274  |   -0.15 1773 |   -1.06 2749 |   -8.42 2223 |  Northeastern
2489  Julian Greer              =  -1.21       73  |   -0.54 2194 |   -0.67 2382 |  -32.49 3098 |  Southern U.
2490  Josiah Davis              =  -1.21      173  |   -0.88 2568 |   -0.33 2013 |   -8.33 2212 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Isaiah Sullivan           =  -1.21      147  |   +0.28 1291 |   -1.49 2961 |   -8.77 2252 |  Delaware St.
2492  Karmani Gregory           =  -1.22      202  |   -0.57 2229 |   -0.65 2361 |   -6.52 2072 |  Indiana St.
2493  Christian Gibson          =  -1.22      182  |   +0.23 1340 |   -1.45 2950 |  -18.34 2780 |  Utah Tech
2494  Tarris Bouie              =  -1.22       83  |   -0.39 2043 |   -0.83 2540 |   +0.43 1494 |  Alabama
2495  Roderick Williams Jr      =  -1.22      142  |   -0.58 2242 |   -0.64 2356 |   -8.13 2190 |  South Alabama
2496  Ja'Corey Robinson         =  -1.22      145  |   -1.56 2973 |   +0.34 1149 |  -11.39 2435 |  Radford
2497  Gianni Cobb               =  -1.22      147  |   -1.47 2933 |   +0.25 1261 |  -14.39 2613 |  SIUE
2498  David Bolden              =  -1.23      279  |   -1.35 2880 |   +0.13 1425 |  -14.06 2599 |  NJIT
2499  DaJohn Craig              =  -1.23       94  |   -1.56 2968 |   +0.33 1158 |  -13.31 2549 |  Coastal Carolina
2500  Tyler Weaver              =  -1.23       78  |   -0.48 2145 |   -0.75 2458 |  -10.63 2393 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Vinny Sigona              =  -1.23      131  |   -0.62 2288 |   -0.62 2329 |  -16.67 2716 |  Canisius
2502  Brennan Miller            =  -1.23      117  |   -0.32 1973 |   -0.91 2621 |  -16.70 2720 |  SIUE
2503  Jalyn Patterson           =  -1.23      178  |   -1.58 2982 |   +0.34 1142 |  -12.34 2497 |  USC Upstate
2504  Rich Barron               =  -1.24       94  |   -0.78 2481 |   -0.45 2165 |  -13.18 2543 |  Toledo
2505  Franck Emmou              =  -1.24      175  |   -0.77 2466 |   -0.47 2180 |   -7.40 2137 |  Tarleton St.
2506  Kayden Fish               =  -1.24       63  |   -0.46 2130 |   -0.77 2483 |  -12.05 2482 |  Belmont
2507  Darren Williams           =  -1.24      163  |   -0.77 2461 |   -0.47 2187 |   -9.84 2342 |  FGCU
2508  Shia Francis              =  -1.24       70  |   +0.31 1260 |   -1.55 2982 |  -33.28 3102 |  Eastern Ill.
2509  Clayton Mpiana            =  -1.24       77  |   -0.17 1799 |   -1.07 2762 |  -20.31 2857 |  Montana
2510  Jayden Wright             =  -1.24      124  |   -1.03 2668 |   -0.21 1856 |  -24.80 2999 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Antonio Shannon           =  -1.24      126  |   +0.17 1425 |   -1.42 2938 |  -13.23 2548 |  Grambling
2512  Narit Chotikavanic        =  -1.25      158  |   -0.64 2310 |   -0.61 2322 |   -2.77 1796 |  SFA
2513  De'Undrae Perteete        =  -1.25       92  |   -1.79 3046 |   +0.54  903 |  -10.64 2395 |  UC Riverside
2514  Ylan Esso Essis           =  -1.25      161  |   -0.99 2635 |   -0.26 1920 |   -4.74 1941 |  UC Davis
2515  Lohan Stephane Djiya      =  -1.25       87  |   -1.10 2714 |   -0.15 1780 |  -22.02 2923 |  Chicago St.
2516  DeAndre Williams          =  -1.25      232  |   -1.12 2730 |   -0.13 1757 |   -8.81 2255 |  Maine
2517  Jerrell Barron Jr.        =  -1.26       71  |   -0.62 2297 |   -0.63 2345 |   -8.50 2229 |  Brown
2518  Jozohn Price              =  -1.26       78  |   -0.41 2065 |   -0.84 2554 |  -20.93 2883 |  N.C. Central
2519  Caden Diggs               =  -1.26       91  |   -0.18 1812 |   -1.07 2761 |  -14.40 2614 |  Troy
2520  Jayden Williams           =  -1.26      224  |   -0.70 2377 |   -0.56 2269 |  -14.10 2602 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Sean Blake                =  -1.26      152  |   -1.10 2716 |   -0.16 1783 |  -11.59 2456 |  Ball St.
2522  Lance Carr                =  -1.26      175  |   -1.00 2642 |   -0.26 1924 |  -18.86 2807 |  ULM
2523  Omer Suljanovic           =  -1.26       85  |   -0.33 1978 |   -0.94 2641 |   -5.82 2023 |  UC Davis
2524  Miles Goodman             =  -1.27       76  |   -0.36 2003 |   -0.91 2616 |   -8.82 2257 |  UT Arlington
2525  Collin Kuhl               =  -1.27      163  |   +0.49 1052 |   -1.76 3041 |  -20.82 2877 |  Stetson
2526  Dennis Johnson III        =  -1.27      203  |   +0.14 1459 |   -1.40 2932 |  -10.85 2406 |  Portland St.
2527  Zyree Brown               =  -1.27       61  |   -0.75 2443 |   -0.52 2232 |  -13.64 2566 |  Kennesaw St.
2528  Camaren Sparrow           =  -1.27      189  |   -1.62 2991 |   +0.35 1129 |  -18.79 2804 |  Coppin St.
2529  Greyson Uelmen            =  -1.27      241  |   +0.41 1146 |   -1.68 3016 |   -7.25 2124 |  UNI
2530  Carey Booth               =  -1.28      239  |   +0.12 1476 |   -1.39 2925 |   -3.65 1866 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Akira Jacobs              =  -1.28      167  |   -0.50 2156 |   -0.78 2496 |   -1.36 1656 |  Fordham
2532  Jayden Joseph             =  -1.28      117  |   -0.67 2343 |   -0.61 2320 |  -20.92 2881 |  Florida A&M
2533  Kaleb Siler               =  -1.28      129  |   -0.95 2606 |   -0.33 2009 |   -6.19 2051 |  Middle Tenn.
2534  Ace Meeks                 =  -1.28       78  |   -1.60 2988 |   +0.32 1167 |   -8.21 2197 |  James Madison
2535  Trey Pettigrew            =  -1.28       88  |   -1.25 2818 |   -0.04 1621 |  -12.36 2498 |  Morgan St.
2536  Cal Furnish               =  -1.29      188  |   -0.25 1896 |   -1.04 2728 |   -8.46 2227 |  Oral Roberts
2537  Baasil Saunders           =  -1.29      148  |   -2.20 3099 |   +0.91  551 |  -20.43 2862 |  Coppin St.
2538  Cameron Johnson           =  -1.29      196  |   -1.40 2902 |   +0.11 1444 |  -12.84 2524 |  Mercyhurst
2539  ArDarius Grayson          =  -1.30      166  |   +0.56  989 |   -1.85 3056 |  -17.34 2749 |  Weber St.
2540  Kole Hanson               =  -1.30      143  |   -0.95 2602 |   -0.34 2036 |  -13.16 2541 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Karon Boyd                =  -1.30      237  |   -0.90 2575 |   -0.39 2087 |  -10.43 2379 |  Mercer
2542  Justyn Fernandez          =  -1.30      135  |   -1.23 2811 |   -0.06 1661 |   -0.63 1595 |  UAB
2543  TRE.BLASSINGAME           =  -1.30      136  |   -0.70 2380 |   -0.59 2305 |   -8.54 2233 |  William & Mary
2544  Emil Skytta               =  -1.30      120  |   -0.99 2638 |   -0.31 1987 |  -12.92 2529 |  Portland St.
2545  Cham Okey                 =  -1.30      110  |   -1.39 2894 |   +0.09 1473 |  -13.75 2577 |  LSU New Orleans
2546  Qadir Martin              =  -1.31       84  |   -0.55 2204 |   -0.76 2469 |  -11.41 2439 |  Fairfield
2547  Ben Ndour                 =  -1.31      132  |   -1.49 2940 |   +0.18 1362 |  -22.12 2926 |  Florida A&M
2548  Bryan Ndjonga             =  -1.31      147  |   -0.41 2063 |   -0.90 2608 |   -4.93 1962 |  Stony Brook
2549  Halon Rawlins             =  -1.31      141  |   -0.95 2605 |   -0.36 2054 |   -5.41 1989 |  Fairfield
2550  Mike Williams             =  -1.31      220  |   -1.17 2771 |   -0.14 1774 |  -19.30 2824 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Caleb Crawford            =  -1.31      108  |   -0.38 2030 |   -0.93 2637 |  -10.39 2372 |  Maine
2552  Kaelen Destin             =  -1.31       62  |   -0.23 1873 |   -1.08 2763 |  -20.89 2880 |  Youngstown St.
2553  Dionte Neal               =  -1.32      177  |   -0.61 2281 |   -0.71 2428 |   -9.46 2310 |  UNC Greensboro
2554  Malek Archie              =  -1.32       82  |   -0.74 2423 |   -0.58 2293 |  -25.70 3022 |  Lindenwood
2555  Joao Panzo                =  -1.32       74  |   -1.22 2799 |   -0.10 1715 |  -13.52 2559 |  VMI
2556  Lewis Walker              =  -1.32      124  |   +0.24 1334 |   -1.57 2988 |   -2.74 1793 |  UCF
2557  Seifeldin Hendawy         =  -1.33      198  |   -0.73 2419 |   -0.59 2303 |   -9.39 2303 |  Winthrop
2558  Jeromy Davis              =  -1.33      179  |   -0.38 2028 |   -0.95 2656 |   -5.99 2032 |  Ga. Southern
2559  Ethan Potter              =  -1.33      187  |   -0.62 2296 |   -0.71 2420 |  -19.02 2816 |  Utah Tech
2560  Jermaurhiyun Anderson     =  -1.33      102  |   -1.52 2953 |   +0.19 1351 |  -13.73 2574 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Kyler D'Augustino         =  -1.34       84  |   -0.99 2639 |   -0.34 2028 |   -8.88 2260 |  Ohio
2562  Isaiah Griffin            =  -1.34      200  |   -0.97 2621 |   -0.36 2063 |  -19.79 2843 |  UMES
2563  Nikola Janicic            =  -1.34       83  |   -0.82 2518 |   -0.52 2242 |   -9.28 2294 |  UT Martin
2564  T.J. Caldwell             =  -1.35      161  |   +0.05 1561 |   -1.39 2926 |   -3.69 1872 |  UAB
2565  Kenyon Goodin             =  -1.35      234  |   -0.78 2476 |   -0.57 2279 |  -13.69 2568 |  Bellarmine
2566  Tameron Ferguson          =  -1.35      190  |   -0.16 1784 |   -1.20 2826 |   +0.74 1462 |  Arkansas St.
2567  Arius Alijosius           =  -1.35      162  |   -1.26 2825 |   -0.09 1700 |  -11.84 2468 |  Holy Cross
2568  TJ.COPE                   =  -1.35      124  |   -0.31 1963 |   -1.04 2732 |  -12.93 2531 |  Tarleton St.
2569  Jaylin Payne              =  -1.35       69  |   -0.85 2542 |   -0.51 2219 |   -8.14 2191 |  FIU
2570  Bishop Boswell            =  -1.35      152  |   -1.24 2816 |   -0.11 1729 |   -3.70 1873 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Isaiah Manning            =  -1.36      113  |   -1.24 2817 |   -0.11 1731 |  -13.05 2537 |  Western Caro.
2572  Niko Abusara              =  -1.36      101  |   +0.01 1600 |   -1.36 2912 |  -10.92 2411 |  Dartmouth
2573  D'Andre Harrison          =  -1.36      139  |   -0.89 2570 |   -0.47 2188 |  -16.13 2697 |  Loyola Maryland
2574  Daeshun Ruffin            =  -1.36      114  |   -1.17 2772 |   -0.19 1828 |  -24.84 3000 |  Jackson St.
2575  Taj Walters               =  -1.36      124  |   -0.29 1938 |   -1.07 2757 |  -11.95 2477 |  Little Rock
2576  Aleix Sempere             =  -1.36       65  |   -1.19 2781 |   -0.18 1808 |  -24.55 2991 |  West Ga.
2577  Gavin Griffiths           =  -1.37      197  |   -0.59 2262 |   -0.77 2487 |   -5.07 1971 |  Temple
2578  Chamberlain Burgess       =  -1.37      128  |   -1.16 2763 |   -0.22 1862 |  -15.66 2678 |  Weber St.
2579  Leon Horner               =  -1.37      200  |   +0.63  922 |   -2.00 3081 |   -8.08 2187 |  Jacksonville St.
2580  Nehemiah Turner           =  -1.37       72  |   -1.12 2737 |   -0.25 1897 |  -20.65 2872 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Zaxton King               =  -1.37       77  |   -0.91 2576 |   -0.47 2182 |  -13.63 2565 |  Illinois St.
2582  Erik Oliver-Bush          =  -1.37      147  |   -2.37 3109 |   +1.00  484 |   -7.26 2125 |  New Hampshire
2583  Darius Lopes              =  -1.37      177  |   -1.68 3008 |   +0.30 1187 |  -10.17 2362 |  Maine
2584  Zion Pipkin               =  -1.37      142  |   -1.36 2882 |   -0.02 1596 |  -13.78 2579 |  Sam Houston
2585  Eli Greenberg             =  -1.38      116  |   -1.14 2747 |   -0.24 1889 |  -21.71 2911 |  Stonehill
2586  Bryce Eaton               =  -1.38      198  |   -2.33 3108 |   +0.95  514 |  -13.02 2535 |  Saint Peter's
2587  Jalen Calloway            =  -1.38      139  |   -0.19 1815 |   -1.20 2827 |  -25.82 3024 |  Eastern Ill.
2588  Caleb Zhu                 =  -1.38      128  |   -1.16 2764 |   -0.22 1876 |  -11.37 2433 |  Elon
2589  Landon Williams           =  -1.39      118  |   -0.30 1950 |   -1.09 2769 |   -8.91 2268 |  Dartmouth
2590  Anderson Diaz             =  -1.39      119  |   -0.21 1855 |   -1.18 2820 |   -1.26 1648 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Isaiah Rogers             =  -1.39      107  |   -0.71 2388 |   -0.69 2399 |   -0.77 1608 |  Stanford
2592  Delang Muon               =  -1.39      152  |   -0.60 2268 |   -0.80 2516 |   -3.04 1815 |  Arkansas St.
2593  Evan Morton               =  -1.40      131  |   -0.17 1802 |   -1.22 2838 |  -18.62 2794 |  UMBC
2594  Mazi Mosley               =  -1.40      212  |   -1.08 2704 |   -0.32 2000 |   -0.06 1547 |  LMU (CA)
2595  Damien King               =  -1.40      112  |   -0.75 2436 |   -0.65 2366 |  -20.36 2860 |  Le Moyne
2596  Clarence Payia            =  -1.40       96  |   -0.40 2059 |   -1.00 2699 |  -16.82 2728 |  Green Bay
2597  Jalen Carruth             =  -1.41       64  |   +0.35 1219 |   -1.75 3040 |  -12.87 2526 |  Alabama A&M
2598  Darius Livingston         =  -1.41      221  |   -1.15 2755 |   -0.26 1915 |  -15.53 2673 |  Robert Morris
2599  Xavier Thomas             =  -1.41      193  |   -2.67 3127 |   +1.26  306 |  -13.72 2571 |  Saint Peter's
2600  David Castillo            =  -1.41      201  |   -0.70 2370 |   -0.71 2426 |   -0.04 1542 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Hunter Vaughn             =  -1.41      163  |   -1.48 2938 |   +0.07 1492 |   -8.61 2241 |  Western Ill.
2602  Dylan Faulkner            =  -1.41      206  |   +0.67  893 |   -2.08 3089 |   -0.63 1594 |  Clemson
2603  EJ McQuillan              =  -1.42       75  |   -1.34 2875 |   -0.07 1673 |  -14.30 2607 |  Indiana St.
2604  Noah Amenhauser           =  -1.42      131  |   +0.11 1486 |   -1.53 2971 |  -14.69 2634 |  Long Beach St.
2605  Aaron Gutman              =  -1.42      164  |   -1.27 2836 |   -0.15 1778 |   -9.73 2331 |  Evansville
2606  Jamil Miller              =  -1.42      189  |   -1.23 2810 |   -0.19 1825 |  -15.02 2649 |  Eastern Wash.
2607  Bencao Vungo              =  -1.43      213  |   -0.98 2629 |   -0.44 2150 |  -20.13 2851 |  Texas Southern
2608  Justin McCarter           =  -1.43      110  |   -0.73 2421 |   -0.70 2412 |  -12.73 2517 |  Eastern Ky.
2609  Gavin Welch               =  -1.43      178  |   -0.50 2157 |   -0.93 2634 |  -26.17 3030 |  Eastern Ill.
2610  Cam Lowe                  =  -1.43      170  |   +0.78  799 |   -2.21 3102 |  -13.40 2554 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Yoda Oke                  =  -1.43      137  |   +0.20 1388 |   -1.63 3003 |  -14.52 2620 |  Sam Houston
2612  Wilguens Junior Exacte    =  -1.43      206  |   -0.61 2280 |   -0.83 2542 |  -11.49 2445 |  Mount St. Mary's
2613  Eltramon Smith            =  -1.43      294  |   -0.26 1901 |   -1.18 2818 |   -4.25 1907 |  Ga. Southern
2614  Timeo Pons                =  -1.43      127  |   +0.26 1310 |   -1.70 3023 |  -12.25 2489 |  Abilene Christian
2615  Ethan Connery             =  -1.44      138  |   -0.51 2169 |   -0.93 2632 |   -9.76 2334 |  William & Mary
2616  DeAndre Lewis             =  -1.44      102  |   -0.38 2034 |   -1.05 2743 |   -8.66 2246 |  Purdue Fort Wayne
2617  Justas Stonkus            =  -1.44      171  |   -0.65 2326 |   -0.79 2501 |   -8.20 2195 |  California Baptist
2618  Delyle Williams           =  -1.44      149  |   -0.72 2407 |   -0.72 2432 |  -19.30 2823 |  Jackson St.
2619  Geoff Sprouse             =  -1.44      210  |   -0.96 2615 |   -0.48 2202 |  -13.57 2561 |  Mercyhurst
2620  Travis Torain             =  -1.45      183  |   -0.16 1786 |   -1.29 2879 |  -15.97 2690 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Bobby Cannon              =  -1.45      135  |   -1.31 2853 |   -0.14 1769 |  -26.65 3039 |  Alcorn
2622  Braden Housley            =  -1.45      152  |   -0.61 2286 |   -0.84 2549 |   -5.76 2016 |  Utah Valley
2623  Zine Eddine Bedri         =  -1.45      110  |   -0.34 1989 |   -1.11 2781 |   -5.02 1966 |  San Jose St.
2624  Isaiah Dorceus            =  -1.45       77  |   -1.18 2776 |   -0.27 1941 |  -22.76 2944 |  Milwaukee
2625  Keith McKnight            =  -1.45      187  |   -0.57 2232 |   -0.88 2589 |   -7.50 2147 |  Quinnipiac
2626  Jaden Smith               =  -1.45       61  |   -0.82 2514 |   -0.63 2344 |  -25.34 3016 |  Ball St.
2627  Justin Hinds              =  -1.45      109  |   -0.28 1929 |   -1.17 2808 |   -9.41 2305 |  Air Force
2628  AJ Dent                   =  -1.45      198  |   -1.83 3053 |   +0.37 1101 |   -9.72 2330 |  Nicholls
2629  Lucas Lueth               =  -1.46      205  |   -0.70 2379 |   -0.75 2466 |   -8.01 2180 |  Penn
2630  Kaden Brown               =  -1.46      209  |   -1.92 3069 |   +0.45 1005 |  -11.87 2470 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Nedas Cholevinskas        =  -1.46       63  |   -0.82 2516 |   -0.65 2359 |  -17.44 2755 |  Quinnipiac
2632  Isaac Johnson             =  -1.46      112  |   -1.32 2861 |   -0.14 1772 |  -12.58 2509 |  Manhattan
2633  Deshawn Jean-Charles      =  -1.47       78  |   -0.69 2366 |   -0.77 2485 |  -16.02 2691 |  LIU
2634  Maleek Arington           =  -1.47      162  |   -0.95 2604 |   -0.52 2235 |   +0.06 1527 |  Seattle U
2635  Hunter Caldwell           =  -1.47      164  |   -0.95 2603 |   -0.52 2239 |  -15.12 2654 |  Northern Colo.
2636  Macarhy Morris            =  -1.47      215  |   -0.45 2109 |   -1.02 2718 |  -15.02 2648 |  Idaho St.
2637  Trey Simmons              =  -1.47       89  |   -1.31 2855 |   -0.16 1789 |   -8.85 2258 |  Bowling Green
2638  Treyvon Maddox            =  -1.47       82  |   -0.79 2486 |   -0.69 2401 |   -6.91 2097 |  UNCW
2639  Matheo Coffi              =  -1.48      201  |   -0.74 2432 |   -0.73 2445 |  -15.12 2653 |  NJIT
2640  Isaiah Campbell-Finch     =  -1.48       98  |   -0.68 2349 |   -0.80 2522 |   -8.91 2267 |  Samford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Abdullah Amzil            =  -1.48      106  |   -1.11 2720 |   -0.37 2070 |  -17.30 2746 |  Loyola Maryland
2642  Mike Loughnane            =  -1.48      275  |   -0.31 1962 |   -1.17 2812 |   -9.31 2298 |  Northeastern
2643  Jordan Mathews            =  -1.49      106  |   -1.04 2681 |   -0.44 2152 |  -19.56 2832 |  Saint Peter's
2644  Ousmane Ndour             =  -1.49      115  |   -0.60 2272 |   -0.89 2596 |  -11.25 2430 |  North Texas
2645  Marsai Mason              =  -1.49      141  |   -1.79 3045 |   +0.30 1188 |  -16.72 2723 |  Lindenwood
2646  Hayden Wood               =  -1.49      159  |   -0.35 1999 |   -1.14 2794 |  -13.49 2558 |  Jacksonville
2647  Joven Dulay               =  -1.49       74  |   +0.48 1066 |   -1.97 3076 |  -21.86 2916 |  Idaho St.
2648  Chris Lockett Jr.         =  -1.49      255  |   -0.20 1842 |   -1.29 2878 |   -8.26 2204 |  Jacksonville St.
2649  Dom Clay                  =  -1.50      121  |   -1.74 3027 |   +0.25 1265 |  -17.61 2758 |  Lindenwood
2650  Oswin Erhunmwunse         =  -1.50      110  |   -0.80 2491 |   -0.70 2415 |   -0.59 1591 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Tre Norman                =  -1.50      164  |   -0.47 2137 |   -1.02 2717 |  -17.81 2769 |  Milwaukee
2652  Shamiere Green            =  -1.50      169  |   -1.40 2901 |   -0.10 1705 |  -13.94 2589 |  Lindenwood
2653  Ashton Walker             =  -1.50      172  |   -0.69 2367 |   -0.80 2523 |  -16.29 2703 |  Monmouth
2654  Dramane Camara            =  -1.51      110  |   -0.53 2191 |   -0.98 2683 |  -21.66 2909 |  Norfolk St.
2655  Dylan Anderson            =  -1.51       77  |   -0.91 2581 |   -0.60 2310 |  -24.94 3006 |  Northern Ariz.
2656  Marquintez Dixon          =  -1.51       90  |   -1.03 2661 |   -0.49 2205 |  -21.55 2903 |  Alabama St.
2657  Andre Wright Jr.          =  -1.51      222  |   -0.38 2025 |   -1.14 2790 |   -8.50 2228 |  Campbell
2658  Amir Taylor               =  -1.51      143  |   -0.92 2586 |   -0.59 2304 |   -7.93 2177 |  Kennesaw St.
2659  Jahni Summers             =  -1.51      162  |   -0.63 2306 |   -0.88 2592 |   -5.17 1975 |  South Dakota
2660  Khalon Hudson             =  -1.51       66  |   -0.60 2270 |   -0.91 2620 |  -23.19 2959 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Nathan Amoran             =  -1.52      142  |   -1.33 2872 |   -0.18 1815 |  -17.34 2748 |  Idaho St.
2662  Logan Threatt             =  -1.52       68  |   -0.59 2253 |   -0.93 2633 |  -23.18 2957 |  Denver
2663  Justin Redmond            =  -1.53      123  |   -0.58 2246 |   -0.95 2652 |  -21.22 2894 |  West Ga.
2664  Mykolaus Ivanauskas       =  -1.53       75  |   -1.01 2648 |   -0.52 2241 |  -14.80 2639 |  NIU
2665  Seth Joba                 =  -1.53      125  |   -0.34 1990 |   -1.19 2825 |  -12.32 2495 |  Idaho
2666  Jayden Teat               =  -1.53      166  |   +0.05 1562 |   -1.58 2992 |  -16.58 2712 |  Le Moyne
2667  Rich Brisco               =  -1.53      202  |   -0.74 2425 |   -0.79 2510 |  -17.82 2770 |  Rider
2668  Jaden Vance               =  -1.53       61  |   -0.52 2181 |   -1.02 2714 |  -19.81 2844 |  UC San Diego
2669  Elijah Garner             =  -1.54      134  |   -0.77 2462 |   -0.77 2478 |  -17.41 2752 |  Idaho St.
2670  Drey Carter               =  -1.54       90  |   -0.17 1796 |   -1.37 2918 |  -18.23 2775 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Cameron McNamee           =  -1.54      128  |   -0.10 1723 |   -1.44 2946 |   -8.58 2239 |  Dartmouth
2672  Carson Vis                =  -1.54      251  |   -0.28 1926 |   -1.26 2866 |   -7.83 2171 |  UNI
2673  Sean Morgan               =  -1.54       96  |   -0.74 2427 |   -0.80 2521 |  -25.62 3019 |  Stetson
2674  Belal El Shakery          =  -1.55       90  |   -0.03 1643 |   -1.52 2968 |  -27.86 3056 |  Oakland
2675  Spence Sims               =  -1.56      242  |   -0.08 1702 |   -1.48 2956 |   -7.78 2165 |  Winthrop
2676  Luke Flynn                =  -1.56      102  |   -0.30 1952 |   -1.26 2863 |  -21.60 2906 |  Wofford
2677  Jaden Schutt              =  -1.56      255  |   -0.61 2284 |   -0.95 2653 |   -6.45 2067 |  Kansas St.
2678  Connor Dick               =  -1.57       67  |   -1.23 2805 |   -0.34 2030 |  -24.91 3004 |  Montana
2679  Trey Patterson            =  -1.57      146  |   -1.52 2954 |   -0.05 1638 |  -16.69 2718 |  Saint Peter's
2680  Bobby Gardner             =  -1.57      216  |   -1.50 2947 |   -0.07 1664 |  -20.75 2875 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  David Burnett             =  -1.57      225  |   -0.75 2441 |   -0.82 2537 |  -11.19 2428 |  Navy
2682  Raphel Laurent            =  -1.57      168  |   -0.53 2188 |   -1.05 2737 |  -10.41 2376 |  Central Conn. St.
2683  Brandon Hardy             =  -1.57      159  |   +0.07 1531 |   -1.64 3008 |  -12.12 2484 |  Grambling
2684  Tafara Gapare             =  -1.57      182  |   -1.86 3057 |   +0.28 1224 |  -19.82 2845 |  Coppin St.
2685  Dywane Chess              =  -1.58      211  |   -0.73 2411 |   -0.85 2555 |   -6.08 2040 |  Marist
2686  Sebastien Emenalo         =  -1.58      100  |   -1.50 2944 |   -0.08 1678 |  -19.62 2835 |  Loyola Maryland
2687  Chip Brunt                =  -1.58       99  |   -1.48 2936 |   -0.10 1702 |  -23.78 2975 |  Jackson St.
2688  Fidel Rotta               =  -1.58      137  |   -0.96 2608 |   -0.62 2334 |  -17.24 2741 |  Niagara
2689  RJ Taylor                 =  -1.58      160  |   -0.28 1925 |   -1.30 2886 |  -23.64 2972 |  Oakland
2690  Desmond Williams          =  -1.58      106  |   -0.84 2535 |   -0.74 2456 |   -9.96 2350 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Fazl Oshodi               =  -1.59      146  |   -1.02 2654 |   -0.57 2286 |   -3.83 1885 |  Marshall
2692  Chris Tshibola            =  -1.59      178  |   -1.42 2906 |   -0.17 1805 |   -7.45 2142 |  Lehigh
2693  Jacoby Hill               =  -1.59      139  |   -1.33 2865 |   -0.26 1923 |   -6.62 2078 |  Kennesaw St.
2694  Jake Lemelman             =  -1.59      230  |   -0.54 2200 |   -1.05 2742 |  -13.75 2576 |  Mercyhurst
2695  Joshua Ingram             =  -1.59      205  |   -0.32 1968 |   -1.28 2873 |   -6.94 2099 |  Lehigh
2696  Chandler Davis            =  -1.59      113  |   -0.54 2195 |   -1.05 2745 |  -24.19 2984 |  Florida A&M
2697  De'Vion Lavergne          =  -1.60      136  |   -1.56 2972 |   -0.04 1622 |  -15.82 2683 |  Louisiana
2698  Trey Simpson              =  -1.60      100  |   -1.55 2962 |   -0.05 1647 |  -12.76 2518 |  Kennesaw St.
2699  Mihailo Stijovic          =  -1.61       72  |   -1.80 3047 |   +0.19 1345 |  -30.38 3082 |  Florida A&M
2700  Iker Garmendia            =  -1.61       97  |   -1.50 2945 |   -0.11 1726 |  -16.47 2707 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Donovan Hunter            =  -1.61      138  |   -0.82 2511 |   -0.79 2508 |  -17.46 2756 |  Southern Ind.
2702  Shadrak Lasu              =  -1.61      146  |   -1.18 2779 |   -0.43 2131 |  -11.50 2446 |  Eastern Ky.
2703  Dennis Evans              =  -1.61       89  |   -1.19 2783 |   -0.42 2124 |   +1.68 1385 |  Oregon St.
2704  EJ Smith                  =  -1.62      106  |   +0.09 1500 |   -1.71 3030 |  -18.73 2801 |  Presbyterian
2705  Oliver Sassella           =  -1.62       77  |   -1.22 2800 |   -0.40 2091 |  -14.10 2601 |  Iona
2706  Maguire Mitchell          =  -1.62      195  |   -1.35 2878 |   -0.27 1925 |   -8.20 2196 |  Indiana St.
2707  Garrett Shoemaker         =  -1.62      132  |   +0.00 1604 |   -1.63 3002 |  -18.11 2772 |  Southeastern La.
2708  Casmir Chavis             =  -1.63      181  |   -1.57 2977 |   -0.06 1659 |   -8.23 2201 |  North Texas
2709  Atuka Bakhtadze           =  -1.63      103  |   -1.04 2676 |   -0.59 2300 |  -12.51 2506 |  Kansas City
2710  Angel Montas Jr.          =  -1.64      172  |   -0.09 1711 |   -1.55 2976 |  -10.21 2366 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Austin Goode              =  -1.64      106  |   -1.01 2650 |   -0.63 2342 |  -19.14 2819 |  Cal Poly
2712  Daquan Davis              =  -1.64      282  |   -1.35 2877 |   -0.29 1965 |  -11.24 2429 |  LIU
2713  Will Gerdes               =  -1.64       88  |   -0.67 2346 |   -0.97 2675 |  -15.00 2647 |  UNI
2714  Aidan Hadaway             =  -1.64       68  |   -2.03 3082 |   +0.38 1095 |  -26.04 3029 |  Green Bay
2715  Alfred Worrell Jr.        =  -1.65      224  |   -1.33 2866 |   -0.32 2001 |   -8.35 2217 |  Morgan St.
2716  Keziah Ekissi             =  -1.65      131  |   +0.07 1535 |   -1.72 3031 |   -9.99 2352 |  CSUN
2717  Levi Beckwith             =  -1.65      132  |   -0.85 2537 |   -0.81 2528 |  -23.91 2977 |  UMES
2718  Shelton Henton            =  -1.66       83  |   -0.98 2623 |   -0.68 2393 |  -16.87 2729 |  Lafayette
2719  Johann Pautsch            =  -1.66      100  |   -0.84 2534 |   -0.82 2536 |  -19.11 2818 |  Southern Ind.
2720  Samuele Miccoli           =  -1.66      183  |   -1.72 3020 |   +0.06 1502 |  -14.89 2644 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Luke Jungers              =  -1.66      130  |   -1.56 2970 |   -0.10 1713 |  -10.09 2357 |  Iona
2722  Lenni Kunzewitsch         =  -1.67      180  |   +1.09  535 |   -2.75 3133 |   -6.32 2059 |  South Alabama
2723  RChaun King               =  -1.67      129  |   -1.55 2960 |   -0.13 1745 |  -27.62 3052 |  Southern U.
2724  Zion Walker               =  -1.67       75  |   -0.43 2086 |   -1.24 2857 |  -20.29 2856 |  Radford
2725  Papa Kounta               =  -1.67       67  |   -0.70 2372 |   -0.98 2684 |  -16.05 2693 |  UAlbany
2726  Jordan Lowery             =  -1.68      135  |   -0.71 2395 |   -0.97 2682 |  -19.79 2842 |  Cleveland St.
2727  Aleksa Ristic             =  -1.69       98  |   -0.75 2434 |   -0.94 2649 |  -12.37 2499 |  Belmont
2728  Tyler Thompson            =  -1.69      124  |   -0.96 2611 |   -0.73 2441 |  -18.12 2773 |  Montana
2729  Magnus Entenmann          =  -1.69      161  |   -0.64 2319 |   -1.05 2735 |  -22.48 2938 |  Stetson
2730  Xavier Abreu              =  -1.69      104  |   -0.28 1922 |   -1.42 2937 |   -8.15 2192 |  Col. of Charleston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Alphonzo Billups III      =  -1.69      209  |   -0.51 2177 |   -1.18 2816 |   -9.67 2326 |  Longwood
2732  Adam Tokpah               =  -1.69      140  |   -1.70 3011 |   +0.01 1567 |  -27.14 3044 |  Alcorn
2733  Cade Orness               =  -1.70      107  |   -1.47 2932 |   -0.22 1877 |  -17.15 2738 |  Mount St. Mary's
2734  James Evans Jr.           =  -1.70       74  |   -1.91 3068 |   +0.21 1308 |  -16.23 2701 |  UC Riverside
2735  Tybo Bailey               =  -1.70      118  |   -1.13 2742 |   -0.56 2277 |  -17.63 2759 |  Southeastern La.
2736  Anton Safin               =  -1.70       70  |   -0.33 1987 |   -1.37 2913 |  -18.72 2799 |  California Baptist
2737  Christian Jones           =  -1.70      222  |   -1.07 2696 |   -0.64 2348 |   -1.62 1688 |  UMass Lowell
2738  Daveyon Lydner            =  -1.70       84  |   -0.87 2565 |   -0.83 2541 |  -24.15 2982 |  Coppin St.
2739  Diego Roman               =  -1.70      226  |   -1.45 2921 |   -0.25 1907 |   -4.63 1935 |  South Alabama
2740  Martins Kilups            =  -1.70      104  |   -0.25 1897 |   -1.45 2951 |  -16.68 2717 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Zack Parks                =  -1.71      162  |   -1.12 2728 |   -0.59 2296 |   -7.56 2151 |  North Dakota
2742  Chris Walker              =  -1.71      147  |   -1.48 2934 |   -0.23 1883 |  -21.44 2900 |  Norfolk St.
2743  David Terrell Jr.         =  -1.71      152  |   -0.60 2267 |   -1.11 2778 |   +2.57 1308 |  SMU
2744  Max Frazier               =  -1.71      167  |   -1.90 3062 |   +0.19 1346 |  -16.73 2724 |  Hampton
2745  Mekhi Connor              =  -1.71      133  |   -1.29 2844 |   -0.42 2113 |  -17.43 2753 |  UIW
2746  Carson Smith              =  -1.71       61  |   +0.17 1430 |   -1.88 3062 |  -27.00 3041 |  North Dakota St.
2747  Anastasios Rozakeas       =  -1.71      105  |   -1.71 3013 |   -0.01 1585 |  -17.21 2739 |  Mount St. Mary's
2748  Carl Parrish              =  -1.72      186  |   +0.10 1495 |   -1.82 3048 |  -13.97 2592 |  Presbyterian
2749  Isaiah Vick               =  -1.72      163  |   -1.73 3022 |   +0.01 1566 |  -13.99 2596 |  Northwestern St.
2750  Mason Porter-Brown        =  -1.72      110  |   -0.76 2448 |   -0.96 2669 |   -8.32 2210 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Iliam Fevry               =  -1.72       69  |   -0.70 2375 |   -1.02 2713 |  -12.47 2504 |  South Dakota
2752  Jamias Ferere             =  -1.72      141  |   +0.82  759 |   -2.54 3127 |  -18.74 2802 |  Gardner-Webb
2753  Jah'Likai King            =  -1.72      195  |   +0.08 1520 |   -1.80 3044 |   -8.38 2219 |  Little Rock
2754  Emmett Marquardt          =  -1.72      175  |   -0.85 2545 |   -0.87 2582 |  -16.04 2692 |  Eastern Wash.
2755  Lucas Sekasi              =  -1.72      203  |   -1.01 2646 |   -0.72 2433 |   -7.83 2172 |  Quinnipiac
2756  Adrame Diongue            =  -1.73       92  |   -0.78 2484 |   -0.94 2647 |  -21.29 2896 |  New Mexico St.
2757  Victor Ezeh               =  -1.73      114  |   -1.27 2837 |   -0.45 2166 |  -24.20 2985 |  UMES
2758  Marcus Hall               =  -1.73      212  |   -0.36 2009 |   -1.37 2914 |  -13.02 2536 |  Green Bay
2759  Terrence Hampton Jr.      =  -1.73      101  |   -0.57 2235 |   -1.16 2805 |  -21.89 2917 |  Alabama St.
2760  Makoi Mabor Makoi         =  -1.73      176  |   -0.96 2607 |   -0.78 2490 |  -14.71 2636 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Ewan Steele               =  -1.73       93  |   -1.64 2996 |   -0.09 1701 |  -27.10 3042 |  Stonehill
2762  Spence Wewe               =  -1.73       78  |   -1.48 2937 |   -0.25 1906 |  -22.41 2936 |  Hofstra
2763  Riley Fox                 =  -1.74      236  |   -0.77 2458 |   -0.97 2678 |   -8.93 2273 |  Yale
2764  Villiam Garcia Adsten     =  -1.74      152  |   -1.94 3072 |   +0.20 1325 |  -13.44 2555 |  Maine
2765  Chase Rawlins             =  -1.74      160  |   -0.78 2483 |   -0.95 2662 |   -6.36 2060 |  UC Davis
2766  David Jevtic              =  -1.74      155  |   -0.65 2323 |   -1.09 2771 |  -18.82 2805 |  FDU
2767  Will Fowler               =  -1.74      100  |   -1.76 3032 |   +0.01 1559 |  -18.25 2776 |  Canisius
2768  Jack Sullivan             =  -1.74      202  |   -0.82 2515 |   -0.92 2626 |  -10.04 2353 |  Yale
2769  Parrish Edmond, Jr.       =  -1.74      114  |   -0.70 2376 |   -1.04 2734 |  -10.99 2416 |  Siena
2770  Anthony Breland           =  -1.75       90  |   -1.05 2689 |   -0.69 2406 |  -24.43 2989 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Xander Wedlow             =  -1.75       87  |   -1.26 2831 |   -0.48 2204 |  -26.29 3034 |  Texas Southern
2772  Jaxson Fugate             =  -1.75       65  |   -0.81 2505 |   -0.94 2644 |  -17.77 2766 |  Southern Ill.
2773  LoLo Rudolph              =  -1.75       63  |   -0.67 2341 |   -1.08 2764 |  -24.98 3008 |  Montana
2774  Kase Wynott               =  -1.76      168  |   -0.80 2492 |   -0.96 2666 |  -11.51 2448 |  Idaho
2775  Keith Richard             =  -1.76      190  |   -1.46 2923 |   -0.30 1976 |   -8.18 2194 |  Morgan St.
2776  Cayden Ward               =  -1.76      138  |   -0.27 1920 |   -1.48 2957 |  -17.72 2761 |  Cal Poly
2777  Ibrahim Olajuwon          =  -1.76       62  |   -1.26 2824 |   -0.51 2221 |  -36.12 3114 |  Southern U.
2778  Wyatt Nausadis            =  -1.77      136  |   -1.98 3075 |   +0.22 1306 |  -10.55 2390 |  American
2779  Danny Young               =  -1.77      135  |   -1.60 2985 |   -0.17 1800 |  -13.96 2591 |  New Haven
2780  Paul McMillan IV          =  -1.77      160  |   -0.89 2571 |   -0.88 2593 |  -18.35 2782 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Dan Mukuna                =  -1.78      150  |   -1.49 2941 |   -0.29 1953 |  -17.08 2736 |  A&M-Corpus Christi
2782  Joel Cwik                 =  -1.78      101  |   -1.10 2715 |   -0.68 2390 |  -21.58 2904 |  Winthrop
2783  Darrae Goodwin            =  -1.78      175  |   -1.57 2975 |   -0.21 1860 |  -16.94 2731 |  UIW
2784  Phoenix Gill              =  -1.78      131  |   -1.71 3017 |   -0.07 1667 |   -7.04 2108 |  Northwestern
2785  Josh Townley-Thomas       =  -1.80       97  |   -1.00 2644 |   -0.79 2513 |  -13.79 2582 |  South Dakota
2786  Jamai Felt                =  -1.80       74  |   -0.67 2340 |   -1.13 2786 |  -16.76 2726 |  Little Rock
2787  Jaden Ellis               =  -1.80      101  |   -1.12 2727 |   -0.68 2392 |  -15.81 2681 |  Army West Point
2788  Tristen Wilson            =  -1.81      208  |   -2.14 3096 |   +0.34 1154 |  -13.33 2551 |  Holy Cross
2789  Zavier Fitch              =  -1.81      121  |   -0.02 1633 |   -1.79 3043 |  -14.66 2632 |  UNC Greensboro
2790  Miles Klapper             =  -1.81      167  |   -1.03 2662 |   -0.78 2495 |  -12.20 2486 |  Idaho


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Naas Cunningham           =  -1.81      190  |   -0.82 2512 |   -1.00 2695 |  -11.78 2464 |  Jacksonville St.
2792  Josh Holloway             =  -1.81       75  |   -0.59 2259 |   -1.22 2840 |  -17.30 2747 |  Memphis
2793  Jonas Zilinskas           =  -1.81      114  |   -0.56 2222 |   -1.25 2859 |  -13.67 2567 |  California Baptist
2794  Ace Flagg                 =  -1.81      220  |   -1.65 2998 |   -0.17 1798 |  -10.55 2392 |  Maine
2795  Chol Machot               =  -1.82       85  |   -1.51 2948 |   -0.31 1991 |   -7.09 2111 |  Georgetown
2796  Collin Tanner             =  -1.82       76  |   -1.41 2905 |   -0.40 2100 |  -13.78 2580 |  Richmond
2797  Ben Tweedy                =  -1.82      134  |   -1.38 2888 |   -0.44 2140 |  -15.81 2682 |  Manhattan
2798  Fontaine Williams, Jr.    =  -1.82      138  |   -1.49 2939 |   -0.34 2021 |  -15.47 2671 |  Southeast Mo. St.
2799  Duane Thompson            =  -1.82      184  |   -0.69 2359 |   -1.14 2791 |  -12.81 2522 |  Bryant
2800  JT Rock                   =  -1.83       72  |   -1.04 2670 |   -0.79 2506 |  -19.66 2836 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Guzman Vasilic            =  -1.83      148  |   -0.78 2479 |   -1.05 2738 |  -16.71 2722 |  Cal Poly
2802  Ty Bevins                 =  -1.83      214  |   -0.46 2125 |   -1.37 2916 |  -17.77 2767 |  Rider
2803  Tanner Thomas             =  -1.83      152  |   -1.64 2995 |   -0.20 1840 |  -14.74 2638 |  Hofstra
2804  Jaylen Peterson           =  -1.84      190  |   -0.38 2035 |   -1.46 2952 |  -15.58 2677 |  Presbyterian
2805  Campbell Blogg            =  -1.84       71  |   -1.81 3048 |   -0.03 1610 |  -27.51 3049 |  Northern Colo.
2806  Trenton Walters           =  -1.84       78  |   -1.14 2746 |   -0.70 2418 |  -24.72 2997 |  Niagara
2807  JR Jacobs                 =  -1.84      166  |   -1.23 2806 |   -0.61 2324 |  -18.36 2783 |  FDU
2808  Harrison Pickett          =  -1.84      121  |   -1.81 3049 |   -0.03 1608 |  -35.14 3111 |  Ark.-Pine Bluff
2809  Omer Hamama               =  -1.84       81  |   -0.81 2507 |   -1.03 2724 |  -17.86 2771 |  Eastern Ky.
2810  Drew Fuquay               =  -1.85       98  |   -1.37 2885 |   -0.47 2191 |  -19.69 2837 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Elijah Crispin            =  -1.85      106  |   -2.10 3092 |   +0.26 1251 |  -19.89 2847 |  Bryant
2812  RJ Smith                  =  -1.85      117  |   -2.52 3120 |   +0.67  770 |  -13.33 2550 |  La Salle
2813  Justin Jones              =  -1.85      108  |   -0.94 2596 |   -0.91 2617 |  -23.96 2978 |  Norfolk St.
2814  Jovan Ristic              =  -1.85      195  |   -1.39 2890 |   -0.47 2185 |  -17.04 2733 |  UMBC
2815  Jaiden Feroah             =  -1.86      193  |   -0.85 2544 |   -1.00 2702 |  -17.75 2762 |  Southern Utah
2816  Vophcy Prophete           =  -1.86      100  |   -0.83 2523 |   -1.03 2723 |  -23.47 2968 |  FDU
2817  Andrew Nagy               =  -1.86      150  |   -1.24 2815 |   -0.61 2325 |  -14.38 2610 |  North Dakota St.
2818  Rokas Zilys               =  -1.86      131  |   -0.69 2365 |   -1.17 2810 |  -10.73 2401 |  VMI
2819  Eli DeLaurier             =  -1.86      106  |   -0.20 1840 |   -1.66 3015 |  -10.20 2364 |  East Carolina
2820  Andrija Radojevic         =  -1.87       73  |   -0.44 2098 |   -1.43 2942 |  -20.41 2861 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Jordan Pennick            =  -1.87      206  |   -0.92 2589 |   -0.95 2658 |   -9.70 2329 |  Navy
2822  Brock Scholl              =  -1.88       76  |   -1.28 2838 |   -0.60 2309 |  -24.75 2998 |  Omaha
2823  Alex Chaikin              =  -1.88      106  |   +1.03  582 |   -2.92 3135 |  -14.44 2615 |  UC San Diego
2824  Brady Loughlin            =  -1.88      224  |   -1.31 2854 |   -0.58 2289 |   -5.90 2027 |  Brown
2825  Ryan Archey               =  -1.89       90  |   -0.44 2101 |   -1.45 2948 |  -22.33 2933 |  N.C. Central
2826  Caleb McAbee              =  -1.89       84  |   -0.96 2614 |   -0.93 2629 |  -19.19 2821 |  Campbell
2827  Jeremiah Hammond          =  -1.89      139  |   -0.46 2123 |   -1.43 2941 |  -17.22 2740 |  Northern Colo.
2828  Griffin Barrouk           =  -1.89      151  |   +0.54 1006 |   -2.43 3123 |  -13.44 2556 |  Sacred Heart
2829  Mark Brown                =  -1.89      174  |   -0.51 2178 |   -1.38 2920 |  -22.13 2928 |  Utah Tech
2830  Isaac Palmer              =  -1.90       68  |   -0.77 2465 |   -1.13 2787 |  -30.55 3084 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Devin Dinkins             =  -1.90       82  |   -1.25 2821 |   -0.65 2364 |  -20.00 2849 |  Delaware
2832  Jaxon Olvera              =  -1.91      187  |   -0.50 2163 |   -1.40 2935 |   -8.09 2188 |  Portland
2833  Travelle Bryson           =  -1.91       84  |   -1.33 2871 |   -0.58 2290 |  -20.93 2884 |  Western Caro.
2834  Cole Edelen               =  -1.92      103  |   -1.76 3031 |   -0.16 1786 |  -10.40 2374 |  Fairfield
2835  Cornelius Robinson Jr.    =  -1.92      118  |   -1.66 3003 |   -0.26 1918 |  -20.14 2852 |  Hampton
2836  Luke Kearney              =  -1.92      139  |   -0.26 1906 |   -1.66 3014 |  -16.63 2714 |  Portland St.
2837  Jordan Briggs             =  -1.93      139  |   -1.13 2741 |   -0.79 2509 |  -23.72 2973 |  Detroit Mercy
2838  Kobe Butler               =  -1.93       74  |   -1.07 2700 |   -0.86 2567 |  -29.85 3075 |  Jackson St.
2839  Latif Diouf               =  -1.93      128  |   -0.68 2352 |   -1.25 2858 |  -14.47 2617 |  Kent St.
2840  Deondrea Lindsey          =  -1.93       92  |   -1.18 2780 |   -0.75 2463 |  -25.16 3013 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Christian Barnes          =  -1.93       77  |   -1.61 2989 |   -0.33 2007 |  -22.29 2931 |  South Carolina St.
2842  Yanis Ndjonga             =  -1.93      153  |   -1.01 2653 |   -0.92 2623 |  -17.26 2742 |  Southeastern La.
2843  Jaylen Cross              =  -1.93      176  |   -1.20 2787 |   -0.74 2451 |  -13.38 2552 |  Coastal Carolina
2844  Treven Raymon             =  -1.94       85  |   -0.95 2598 |   -0.99 2691 |  -19.83 2846 |  South Carolina St.
2845  Ollie Engen               =  -1.94      312  |   -1.24 2813 |   -0.70 2414 |   -5.39 1987 |  UAlbany
2846  Josh Smith                =  -1.94      105  |   -1.25 2823 |   -0.69 2403 |  -11.54 2451 |  Duquesne
2847  Khalil Williams           =  -1.94      125  |   -0.97 2617 |   -0.98 2685 |  -20.61 2870 |  Le Moyne
2848  Jonathan Noudjihidi       =  -1.94       72  |   -1.47 2930 |   -0.48 2195 |  -24.96 3007 |  Saint Peter's
2849  Grant Stubblefield        =  -1.95      228  |   -1.22 2797 |   -0.73 2443 |  -12.80 2521 |  Omaha
2850  Kean Webb                 =  -1.95       68  |   -1.40 2904 |   -0.54 2263 |  -25.16 3012 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  John Awoke                =  -1.95      155  |   -0.12 1740 |   -1.84 3052 |  -11.34 2431 |  Morgan St.
2852  Casey Jones               =  -1.95       92  |   -1.60 2987 |   -0.35 2047 |  -14.81 2640 |  Washington St.
2853  Or Ashkenazi              =  -1.96       68  |   -0.62 2294 |   -1.34 2897 |  -28.16 3058 |  Lipscomb
2854  Tyler Ringgold            =  -1.96      194  |   -0.75 2444 |   -1.20 2831 |   -9.51 2315 |  Tulane
2855  Jon Carroll               =  -1.96      183  |   -0.79 2489 |   -1.16 2806 |   -4.70 1937 |  Drake
2856  Carter Evanson            =  -1.96      189  |   -0.59 2254 |   -1.37 2917 |   -7.56 2150 |  North Dakota
2857  Aris Rodriguez            =  -1.97      138  |   -1.17 2774 |   -0.80 2517 |  -23.19 2960 |  Utah Tech
2858  Trevor Hennig             =  -1.97      141  |   -0.63 2301 |   -1.35 2900 |  -10.97 2415 |  ETSU
2859  Aaron Davis               =  -1.97       97  |   -2.26 3105 |   +0.29 1211 |  -23.31 2962 |  Hampton
2860  Eddie Placer              =  -1.98      158  |   -0.65 2327 |   -1.33 2892 |  -15.86 2686 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Camden Thompson           =  -1.99      180  |   -0.76 2447 |   -1.23 2844 |  -24.02 2979 |  Oakland
2862  Parby Kabamba             =  -1.99       79  |   -0.98 2626 |   -1.02 2710 |  -19.35 2825 |  Radford
2863  Luke Walsh                =  -1.99       63  |   -0.85 2541 |   -1.15 2797 |  -20.36 2858 |  Southern Ill.
2864  Jason Kimbrough Jr.       =  -2.00      209  |   -0.70 2369 |   -1.30 2885 |  -21.50 2902 |  Texas Southern
2865  Josiah Coleman            =  -2.00      162  |   -3.20 3137 |   +1.20  340 |   -8.96 2276 |  New Hampshire
2866  Keyshawn Mitchell         =  -2.00      166  |   -1.82 3051 |   -0.18 1814 |  -10.83 2405 |  Iona
2867  JJ Starling               =  -2.00      162  |   -1.34 2873 |   -0.66 2377 |  -14.59 2628 |  Buffalo
2868  Amont'e Allen-Johnson     =  -2.00      209  |   -0.82 2520 |   -1.18 2819 |  -13.97 2593 |  USC Upstate
2869  Thomas Duchamp            =  -2.01      165  |   -1.32 2857 |   -0.69 2404 |  -15.55 2675 |  East Texas A&M
2870  LeBron Thomas             =  -2.01       64  |   -1.23 2807 |   -0.78 2493 |  -29.86 3076 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Hussain Williams          =  -2.01      106  |   -1.55 2965 |   -0.46 2173 |  -24.62 2994 |  Coppin St.
2872  Ladji Dembele             =  -2.01      115  |   -0.37 2015 |   -1.65 3010 |  -12.89 2527 |  Washington St.
2873  Deandre Jones             =  -2.02      116  |   -1.73 3021 |   -0.29 1955 |  -22.12 2927 |  Cleveland St.
2874  Cortez Graham-Howard      =  -2.02       77  |   -1.01 2652 |   -1.01 2705 |  -25.33 3015 |  North Ala.
2875  Sidi Gueye                =  -2.02       92  |   -0.36 2011 |   -1.66 3013 |   -9.32 2299 |  Santa Clara
2876  Ralph Martino Jr.         =  -2.02      106  |   -0.87 2559 |   -1.15 2798 |  -28.30 3059 |  Florida A&M
2877  Reece Hagy                =  -2.02       75  |   -1.30 2849 |   -0.73 2437 |  -15.44 2670 |  IU Indy
2878  Kam Wylie                 =  -2.03       68  |   -1.09 2710 |   -0.94 2639 |  -30.84 3085 |  Rider
2879  Jalen Griffith            =  -2.03      104  |   -1.22 2802 |   -0.81 2529 |  -23.07 2955 |  Eastern Wash.
2880  Teon Tindal               =  -2.03       78  |   -1.08 2702 |   -0.96 2664 |  -20.57 2866 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Nick Richart              =  -2.03       91  |   -1.02 2660 |   -1.01 2709 |  -14.57 2626 |  California Baptist
2882  Andre Pasha               =  -2.04      191  |   -1.84 3055 |   -0.20 1841 |  -12.55 2508 |  Bryant
2883  Donovan Rakotonanahary    =  -2.04      148  |   -0.95 2601 |   -1.09 2770 |  -16.36 2704 |  Northern Ky.
2884  Tajae Jones               =  -2.04       98  |   -1.51 2949 |   -0.53 2251 |  -32.39 3097 |  Wagner
2885  Rontavious Blackshear     =  -2.04       74  |   -1.44 2914 |   -0.61 2319 |  -27.48 3048 |  Niagara
2886  Michael Wilson Jr.        =  -2.05      243  |   -1.09 2709 |   -0.96 2667 |  -13.72 2572 |  Canisius
2887  Gideon Ekukwai            =  -2.05       97  |   -1.20 2792 |   -0.85 2558 |  -18.61 2793 |  Delaware St.
2888  Khayri Dunn               =  -2.05      157  |   +0.14 1455 |   -2.19 3100 |  -17.06 2735 |  UNC Asheville
2889  Cam Cole                  =  -2.05      182  |   -2.52 3119 |   +0.46  994 |  -14.70 2635 |  Navy
2890  John Broom                =  -2.06      228  |   +0.30 1268 |   -2.36 3120 |   -5.89 2026 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Ryan Williams             =  -2.06       80  |   -0.42 2084 |   -1.64 3006 |  -24.59 2993 |  Northeastern
2892  Derrian Ford              =  -2.06      200  |   -0.73 2412 |   -1.34 2896 |   -7.65 2159 |  Temple
2893  Matar Diop                =  -2.07       73  |   -1.36 2881 |   -0.71 2427 |  -31.88 3089 |  Lindenwood
2894  Keenan Garner             =  -2.07      164  |   +0.21 1378 |   -2.28 3113 |  -12.55 2507 |  Central Mich.
2895  Jayden Mott               =  -2.07      113  |   -1.23 2804 |   -0.85 2556 |  -18.26 2778 |  Central Conn. St.
2896  Quincy Allen              =  -2.08      148  |   -0.45 2108 |   -1.64 3005 |  -20.14 2853 |  Southeastern La.
2897  Darrion Sutton            =  -2.09       96  |   -1.29 2842 |   -0.80 2518 |  -20.98 2888 |  Southeast Mo. St.
2898  Luke Mayberry             =  -2.10      116  |   -1.33 2868 |   -0.77 2477 |  -18.94 2812 |  Navy
2899  Vasean Allette            =  -2.10      229  |   -1.38 2889 |   -0.72 2431 |  -14.14 2603 |  LIU
2900  Luca Soroa Schaller       =  -2.10      250  |   -0.56 2223 |   -1.54 2974 |  -15.85 2685 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Rob Diaz III              =  -2.11      213  |   -0.96 2612 |   -1.15 2796 |  -11.41 2438 |  North Dakota St.
2902  Cam Estevez               =  -2.11      127  |   -2.03 3083 |   -0.08 1681 |  -29.08 3067 |  Wagner
2903  Nasir Muhammad            =  -2.11      150  |   -1.86 3058 |   -0.25 1905 |  -10.93 2412 |  Delaware St.
2904  Greg Grays Jr.            =  -2.11       96  |   -0.63 2303 |   -1.49 2959 |  -27.78 3055 |  Detroit Mercy
2905  Anthony Finkley           =  -2.14      161  |   -1.17 2773 |   -0.97 2677 |  -10.43 2381 |  La Salle
2906  Maxime Carrio             =  -2.15       82  |   -1.12 2735 |   -1.03 2721 |  -22.31 2932 |  East Texas A&M
2907  Kelcy Phipps              =  -2.15      191  |   -1.04 2673 |   -1.11 2780 |  -14.53 2621 |  UNC Asheville
2908  Chuck Hare                =  -2.16      151  |   -0.80 2501 |   -1.36 2909 |  -17.81 2768 |  Holy Cross
2909  Dehrio McCaskill          =  -2.17      133  |   -1.32 2856 |   -0.85 2559 |  -20.21 2855 |  SIUE
2910  Dante Kearse              =  -2.18      123  |   +0.09 1506 |   -2.26 3111 |  -20.95 2885 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  DJ Davis                  =  -2.18      125  |   -0.63 2302 |   -1.55 2977 |  -26.30 3035 |  Jackson St.
2912  Coen Collier              =  -2.18      110  |   -1.75 3028 |   -0.43 2133 |  -19.59 2834 |  USC Upstate
2913  Ace Valentine             =  -2.18      196  |   -0.78 2474 |   -1.40 2931 |  -18.60 2792 |  Robert Morris
2914  Mike James                =  -2.18      121  |   -0.85 2540 |   -1.33 2895 |  -25.05 3010 |  Alabama St.
2915  Aaron Powell              =  -2.18      127  |   -1.12 2736 |   -1.06 2751 |  -21.83 2914 |  Weber St.
2916  Spencer Elliott           =  -2.18       79  |   -1.29 2840 |   -0.90 2606 |  -13.72 2573 |  UNCW
2917  Yesan Warren              =  -2.19       80  |   -2.02 3081 |   -0.17 1801 |  -25.99 3027 |  Southern Ind.
2918  Shaedon Simpson           =  -2.20       75  |   -1.46 2928 |   -0.74 2457 |  -27.69 3053 |  Saint Peter's
2919  Braylon Jackson           =  -2.21       63  |   -1.40 2900 |   -0.81 2526 |  -28.52 3061 |  South Carolina St.
2920  Rex Stirling              =  -2.21       79  |   -1.40 2898 |   -0.81 2532 |  -32.00 3093 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Raysean Johnson           =  -2.21      129  |   -1.46 2927 |   -0.75 2465 |  -21.85 2915 |  FDU
2922  Elijah Mitchell           =  -2.21      196  |   -1.65 2997 |   -0.57 2280 |  -24.86 3002 |  Prairie View
2923  Je'kel Cotton             =  -2.22       88  |   -0.03 1639 |   -2.19 3099 |  -28.89 3066 |  Detroit Mercy
2924  Quincy Wadley             =  -2.22       67  |   -0.58 2247 |   -1.64 3007 |  -16.07 2694 |  Oklahoma
2925  Myles Parker              =  -2.23      111  |   -1.57 2976 |   -0.66 2375 |  -13.73 2575 |  Marist
2926  Ashton Hardaway           =  -2.23       60  |   -1.77 3038 |   -0.47 2179 |  -33.48 3104 |  Coastal Carolina
2927  Kyle Morgan               =  -2.23      158  |   -1.06 2691 |   -1.18 2815 |  -15.29 2664 |  Winthrop
2928  Kevin McCarthy            =  -2.23      161  |   -0.99 2636 |   -1.24 2855 |  -15.14 2655 |  Army West Point
2929  KJ Greene                 =  -2.24      225  |   -1.30 2850 |   -0.93 2635 |   -9.05 2283 |  Tulane
2930  Quron Elliott             =  -2.24      141  |   -0.49 2152 |   -1.74 3035 |  -15.84 2684 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Zach Kraft                =  -2.25      175  |   -0.69 2364 |   -1.55 2980 |   -9.67 2325 |  North Dakota
2932  Jamyron Keller            =  -2.25      144  |   -1.74 3025 |   -0.51 2223 |  -17.76 2764 |  Louisiana
2933  Jhace Johnson             =  -2.25      160  |   -1.11 2721 |   -1.14 2792 |  -14.02 2597 |  Central Conn. St.
2934  Favour Aire               =  -2.25       80  |   -1.42 2908 |   -0.83 2544 |  -32.93 3100 |  Coppin St.
2935  Nate Fouts                =  -2.26      177  |   -0.82 2517 |   -1.44 2945 |  -16.09 2695 |  Canisius
2936  Kyrell Shaw               =  -2.26       73  |   -1.22 2803 |   -1.04 2731 |  -30.52 3083 |  Morehead St.
2937  Caleb Cameron             =  -2.27      180  |   -0.34 1992 |   -1.92 3067 |  -27.44 3047 |  Mississippi Val.
2938  Kedrick Osby              =  -2.27      128  |   -1.25 2822 |   -1.02 2712 |  -20.61 2871 |  LSU New Orleans
2939  Brendan Johnson           =  -2.27      235  |   -2.01 3078 |   -0.27 1930 |  -20.76 2876 |  Coppin St.
2940  Kendall Blue              =  -2.28      145  |   -0.58 2241 |   -1.70 3022 |   -8.99 2278 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Titas Sargiunas           =  -2.28      221  |   -1.11 2718 |   -1.17 2813 |  -12.99 2534 |  Lipscomb
2942  Pearse McGuinn            =  -2.28      105  |   -0.28 1923 |   -2.01 3082 |  -25.88 3025 |  Stonehill
2943  Seth Brown                =  -2.29      180  |   -1.51 2951 |   -0.77 2486 |  -20.20 2854 |  Gardner-Webb
2944  Mekhi Fitts               =  -2.30      132  |   -1.44 2917 |   -0.85 2565 |  -19.79 2841 |  Grambling
2945  John Roland               =  -2.30       74  |   -0.46 2121 |   -1.84 3054 |  -23.07 2953 |  William & Mary
2946  Jamie Phillips Jr.        =  -2.31      175  |   +0.19 1402 |   -2.50 3125 |  -18.39 2784 |  Jacksonville
2947  Cam Amboree               =  -2.31      101  |   -1.08 2705 |   -1.23 2848 |  -36.47 3116 |  Southern U.
2948  John St. Germain III      =  -2.32      119  |   -2.06 3088 |   -0.26 1909 |  -20.87 2879 |  Holy Cross
2949  Jacen Holloway            =  -2.32      235  |   -1.90 3060 |   -0.42 2114 |  -10.21 2365 |  Army West Point
2950  Nigel Thomas              =  -2.32      116  |   -1.26 2828 |   -1.06 2748 |  -33.16 3101 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Sayed Sayed               =  -2.32      111  |   -1.91 3067 |   -0.41 2106 |  -27.10 3043 |  Texas Southern
2952  Chase Dawson              =  -2.33      152  |   -0.64 2317 |   -1.69 3018 |  -21.66 2908 |  Morehead St.
2953  Anthony Arrington, Jr.    =  -2.33      180  |   -1.12 2726 |   -1.22 2835 |  -15.15 2656 |  Mount St. Mary's
2954  Julius Gizzi              =  -2.33      139  |   -0.59 2265 |   -1.74 3033 |  -21.16 2892 |  Bellarmine
2955  Taison Chatman            =  -2.33      117  |   -1.71 3014 |   -0.63 2338 |  -10.86 2407 |  Utah
2956  Bastien Rieber            =  -2.34      177  |   -0.98 2625 |   -1.36 2911 |  -18.58 2791 |  Niagara
2957  Olavi Suutela             =  -2.34       85  |   -0.11 1729 |   -2.23 3108 |  -18.71 2798 |  UC San Diego
2958  Petar Ivancic             =  -2.34       94  |   -1.44 2915 |   -0.90 2611 |  -13.21 2545 |  CSU Bakersfield
2959  Jacob Wassler             =  -2.34      190  |   -0.41 2061 |   -1.94 3070 |  -18.49 2789 |  Bellarmine
2960  Tanner Cuff               =  -2.34      133  |   -1.03 2664 |   -1.31 2889 |   -9.56 2321 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Vince Dawson III          =  -2.35      122  |   -0.65 2322 |   -1.70 3025 |  -23.75 2974 |  Morehead St.
2962  Mark Butler               =  -2.35      195  |   -1.52 2955 |   -0.83 2545 |  -21.80 2913 |  Rider
2963  Ethan Blackmon            =  -2.35       75  |   -1.55 2961 |   -0.81 2525 |  -18.71 2797 |  Louisiana Tech
2964  Ty Francis                =  -2.36      166  |   -1.33 2867 |   -1.03 2722 |  -18.72 2800 |  Le Moyne
2965  Rayzhon Bergersen         =  -2.37      116  |   -1.75 3029 |   -0.62 2331 |   -6.43 2063 |  Boise St.
2966  Juok Riak                 =  -2.37       85  |   -0.86 2552 |   -1.51 2967 |  -29.58 3072 |  Southern Utah
2967  Jacoi Hutchinson          =  -2.38      221  |   -1.42 2907 |   -0.96 2663 |  -13.59 2563 |  Troy
2968  Kahlil Singleton          =  -2.38      128  |   -2.07 3090 |   -0.31 1995 |  -20.59 2868 |  LSU New Orleans
2969  Mark Lavrenov             =  -2.39      162  |   -0.99 2640 |   -1.39 2929 |  -18.52 2790 |  New Mexico St.
2970  Armani Mighty             =  -2.39       60  |   -1.61 2990 |   -0.77 2484 |  -15.25 2661 |  Pittsburgh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Ethan Duncan              =  -2.39      147  |   -1.15 2756 |   -1.24 2854 |  -12.69 2514 |  California Baptist
2972  Jude Haigh                =  -2.39      101  |   -1.18 2777 |   -1.21 2833 |  -25.33 3014 |  Holy Cross
2973  Cole Farrell              =  -2.39      135  |   -1.56 2966 |   -0.84 2548 |  -22.80 2946 |  Niagara
2974  Sean Van Dorn Jr.         =  -2.40       77  |   -0.19 1818 |   -2.21 3101 |  -43.10 3132 |  Southern U.
2975  Jahmari Hamilton-Brown    =  -2.41      103  |   -1.18 2778 |   -1.23 2841 |  -45.45 3134 |  Ark.-Pine Bluff
2976  Jess Esso Essis           =  -2.41      145  |   -2.14 3095 |   -0.28 1946 |  -19.36 2826 |  Cal Poly
2977  Augustine Ekwe            =  -2.42      234  |   -1.19 2785 |   -1.23 2845 |  -18.95 2814 |  Weber St.
2978  Jayme Mitchell Jr.        =  -2.43      135  |   -1.76 3036 |   -0.67 2379 |  -20.10 2850 |  Hampton
2979  Kade Sebastian            =  -2.43       73  |   -1.70 3012 |   -0.73 2440 |  -23.52 2969 |  American
2980  Kaden Rickard             =  -2.44       98  |   -1.59 2983 |   -0.85 2560 |  -13.44 2557 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Sean Griffin              =  -2.44      104  |   -1.90 3064 |   -0.54 2257 |  -22.79 2945 |  Navy
2982  Truman Byrne              =  -2.45      162  |   -0.65 2320 |   -1.80 3045 |  -18.94 2813 |  Lipscomb
2983  Jayden Kelsey             =  -2.45      141  |   -0.89 2573 |   -1.55 2983 |  -12.93 2532 |  Binghamton
2984  Jakai Sanders             =  -2.46      145  |   -0.84 2530 |   -1.62 2998 |  -22.37 2935 |  Monmouth
2985  Jo Van Buggenhout         =  -2.48       92  |   -1.37 2883 |   -1.11 2774 |  -21.75 2912 |  Sacred Heart
2986  Daniel Michelini-Jackson  =  -2.48      167  |   -1.12 2738 |   -1.35 2905 |  -18.76 2803 |  A&M-Corpus Christi
2987  Daniel Johnson            =  -2.48      152  |   -0.73 2416 |   -1.75 3038 |  -23.04 2951 |  Bethune-Cookman
2988  Geon Hutchins             =  -2.49      143  |   -1.84 3056 |   -0.65 2360 |  -14.81 2641 |  UNI
2989  Royal Blue Smith          =  -2.49      122  |   -0.56 2221 |   -1.93 3068 |  -10.51 2386 |  Arkansas St.
2990  Jah-Mel Bruce             =  -2.50      112  |   -1.71 3016 |   -0.79 2499 |  -20.72 2874 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Luke Soden                =  -2.52      166  |   -0.26 1903 |   -2.26 3110 |  -19.02 2817 |  Bucknell
2992  Jayden Moore              =  -2.52      116  |   -1.27 2833 |   -1.25 2860 |  -16.53 2709 |  North Dakota
2993  Phillip Tillman           =  -2.52      231  |   -1.90 3061 |   -0.62 2332 |  -21.97 2921 |  ULM
2994  Saxby Sunderland          =  -2.52      194  |   -1.44 2916 |   -1.08 2765 |  -28.03 3057 |  Alcorn
2995  Denver Anglin             =  -2.52      155  |   -0.55 2203 |   -1.98 3079 |  -14.21 2605 |  Merrimack
2996  Caden Hawkins             =  -2.53       69  |   -0.76 2450 |   -1.77 3042 |  -23.61 2971 |  Southern Ill.
2997  Christian Richardson      =  -2.53      121  |   -1.06 2695 |   -1.47 2953 |  -36.57 3117 |  Alcorn
2998  Deven Bates               =  -2.54       81  |   -1.30 2852 |   -1.24 2850 |  -20.84 2878 |  Louisiana Tech
2999  Jackson Seastrunk         =  -2.55       86  |   -1.01 2647 |   -1.54 2975 |  -21.44 2899 |  Bradley
3000  Adam Boyd                 =  -2.55      138  |   -1.60 2984 |   -0.95 2661 |   -9.07 2284 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Roman Miller              =  -2.55       71  |   -0.80 2502 |   -1.75 3036 |  -37.36 3120 |  Stetson
3002  Joshua DeCady             =  -2.56      121  |   -1.76 3037 |   -0.80 2515 |  -19.49 2830 |  Hofstra
3003  Devon Arlington           =  -2.57      145  |   -1.56 2969 |   -1.01 2706 |  -23.21 2961 |  Stonehill
3004  Ben Pearce                =  -2.57      265  |   -1.72 3018 |   -0.85 2561 |  -11.80 2466 |  Manhattan
3005  J.C. Riley Jr.            =  -2.57       79  |   -0.59 2263 |   -1.98 3078 |  -31.90 3090 |  Norfolk St.
3006  Jordan Skyers             =  -2.57      182  |   -1.14 2745 |   -1.44 2943 |  -21.69 2910 |  Norfolk St.
3007  Ibrahima Traore           =  -2.57      170  |   -2.23 3102 |   -0.34 2034 |  -12.38 2500 |  Morgan St.
3008  Josiah Dunham             =  -2.57      129  |   -2.07 3089 |   -0.51 2224 |  -23.44 2967 |  Southern Ind.
3009  Chris Fields Jr.          =  -2.57      287  |   -0.70 2373 |   -1.87 3059 |  -23.37 2965 |  Oakland
3010  Langston Reynolds         =  -2.58      189  |   -2.27 3106 |   -0.32 1997 |  -18.22 2774 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Nick Jones                =  -2.58       81  |   -1.45 2920 |   -1.13 2789 |  -26.22 3033 |  LSU New Orleans
3012  Braylon Johnson           =  -2.59      110  |   -0.99 2634 |   -1.60 2994 |  -42.08 3131 |  Ark.-Pine Bluff
3013  Dylan Warlick             =  -2.59      227  |   -1.32 2859 |   -1.27 2869 |  -20.36 2859 |  Weber St.
3014  Khalil Badru              =  -2.59      128  |   -0.77 2468 |   -1.82 3049 |  -13.98 2594 |  Vermont
3015  Justin Page               =  -2.59      143  |   -0.37 2014 |   -2.23 3107 |  -32.31 3095 |  Southern U.
3016  Dyllan Thompson           =  -2.61      110  |   -0.67 2347 |   -1.93 3069 |  -26.00 3028 |  Weber St.
3017  Godswill Erheriene        =  -2.61      174  |   -1.78 3039 |   -0.84 2550 |  -19.73 2838 |  UIW
3018  Julien Smith              =  -2.62       71  |   -3.08 3136 |   +0.46 1004 |  -29.92 3079 |  Mount St. Mary's
3019  Robert Cowherd            =  -2.63      113  |   -0.81 2506 |   -1.82 3046 |  -29.47 3070 |  ULM
3020  Manning Shareef           =  -2.63      130  |   -0.89 2572 |   -1.74 3034 |  -22.97 2948 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Sadiku Ibine Ayo          =  -2.65      145  |   -0.99 2637 |   -1.65 3011 |  -13.80 2583 |  Iona
3022  Tayshaun Wells            =  -2.65      152  |   -0.96 2610 |   -1.69 3019 |  -23.58 2970 |  Gardner-Webb
3023  Caleb Williams            =  -2.65      153  |   -0.76 2452 |   -1.89 3063 |  -21.62 2907 |  Jacksonville
3024  Eddie Cooke III           =  -2.67      133  |   -2.42 3113 |   -0.25 1904 |  -24.32 2988 |  Robert Morris
3025  Kyle Pock                 =  -2.68       72  |   -1.05 2683 |   -1.63 3004 |  -27.22 3045 |  UNI
3026  Trent Edwards             =  -2.69      218  |   -2.95 3132 |   +0.26 1246 |  -11.06 2422 |  Morgan St.
3027  Kehlin Farooq             =  -2.70      180  |   +0.13 1467 |   -2.83 3134 |  -25.48 3018 |  Texas Southern
3028  Preist Ryan               =  -2.71      226  |   -1.60 2986 |   -1.11 2776 |  -15.26 2662 |  Canisius
3029  Xavier Istomin-Monroe     =  -2.72      132  |   -1.32 2862 |   -1.40 2930 |  -30.08 3081 |  Detroit Mercy
3030  Willie Foster             =  -2.72      222  |   -1.46 2925 |   -1.27 2868 |  -16.19 2700 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Brett Wright              =  -2.73      127  |   -0.42 2081 |   -2.30 3116 |  -20.69 2873 |  Long Beach St.
3032  Kenneth Chime             =  -2.74      152  |   -0.69 2363 |   -2.05 3085 |  -24.57 2992 |  West Ga.
3033  Rocco Lamuno              =  -2.75      229  |   -0.91 2583 |   -1.84 3053 |  -18.40 2786 |  Bucknell
3034  Steven Huan               =  -2.75       73  |   -2.51 3118 |   -0.24 1893 |  -34.28 3108 |  UMBC
3035  JR Bartelus               =  -2.76      151  |   -2.13 3093 |   -0.63 2339 |  -22.56 2939 |  North Florida
3036  Dayjaun Anderson          =  -2.77      259  |   -1.19 2786 |   -1.57 2989 |  -21.16 2893 |  ULM
3037  Victor Vanderstraeten     =  -2.77      255  |   -1.33 2869 |   -1.44 2944 |  -18.39 2785 |  NJIT
3038  Daniel Thomas             =  -2.77      218  |   -0.86 2553 |   -1.91 3065 |  -15.56 2676 |  UNC Asheville
3039  Jaylen Wharton            =  -2.78       97  |   -1.40 2897 |   -1.38 2922 |  -37.61 3121 |  Prairie View
3040  Devin Davenport           =  -2.78       96  |   -1.14 2748 |   -1.64 3009 |  -41.47 3130 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Drew McKenna              =  -2.78      146  |   -3.48 3138 |   +0.70  743 |  -16.14 2698 |  New Hampshire
3042  London Maiden             =  -2.79      171  |   -1.55 2964 |   -1.23 2849 |  -25.13 3011 |  Detroit Mercy
3043  Nikk Williams             =  -2.80      127  |   -1.99 3077 |   -0.81 2530 |  -29.43 3069 |  Jackson St.
3044  Chris Arias               =  -2.80      200  |   -0.49 2153 |   -2.31 3117 |  -14.05 2598 |  Wofford
3045  Everett Barnes            =  -2.81      116  |   -1.79 3040 |   -1.02 2716 |  -25.92 3026 |  Loyola Maryland
3046  Noah Limol                =  -2.84       79  |   -1.45 2919 |   -1.39 2928 |  -29.54 3071 |  Mount St. Mary's
3047  Tory James Jr.            =  -2.86      140  |   -1.67 3006 |   -1.18 2821 |  -32.23 3094 |  Mississippi Val.
3048  Deraje Agbaosi            =  -2.86      183  |   -2.41 3111 |   -0.44 2156 |  -19.49 2831 |  Mercyhurst
3049  Devin Booker              =  -2.86      152  |   -1.39 2891 |   -1.47 2955 |  -16.58 2711 |  La Salle
3050  Aaron Hall                =  -2.89       92  |   -2.18 3098 |   -0.71 2425 |  -37.76 3122 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Jinwoo Kim                =  -2.89      239  |   -1.42 2909 |   -1.47 2954 |  -14.55 2623 |  Navy
3052  Josh Pratt                =  -2.90      157  |   -1.90 3065 |   -1.00 2698 |   -4.60 1934 |  Columbia
3053  Gabriel Martinez          =  -2.90      178  |   -1.20 2793 |   -1.70 3026 |  -30.05 3080 |  Mississippi Val.
3054  Nathan Ojukwu             =  -2.92      108  |   -0.78 2472 |   -2.15 3097 |  -27.57 3051 |  Northwestern St.
3055  Jermaine Coleman          =  -2.93      101  |   -1.63 2993 |   -1.30 2881 |  -27.56 3050 |  Youngstown St.
3056  Nassim Mashhour           =  -2.95      283  |   -0.87 2563 |   -2.07 3088 |  -24.26 2987 |  Oakland
3057  Vince Buzelis             =  -2.95      203  |   -1.56 2974 |   -1.39 2923 |   -9.40 2304 |  South Dakota
3058  Kaden Stuckey             =  -2.98      103  |   -1.11 2717 |   -1.87 3060 |  -33.35 3103 |  Le Moyne
3059  Tyrell Bowles             =  -2.98      198  |   -2.90 3130 |   -0.08 1686 |  -16.71 2721 |  LIU
3060  Dorian McMillian          =  -2.98      245  |   -2.21 3101 |   -0.77 2481 |  -22.23 2930 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Tymias Williams           =  -3.00      205  |   -1.17 2768 |   -1.83 3051 |  -28.67 3064 |  Mississippi Val.
3062  Khalil Farmer             =  -3.00      224  |   -1.04 2677 |   -1.96 3073 |  -21.59 2905 |  Rider
3063  Miles Webb                =  -3.01      137  |   -1.12 2731 |   -1.89 3064 |  -22.58 2941 |  USC Upstate
3064  Antonio Baker Jr.         =  -3.01       65  |   -1.15 2752 |   -1.87 3058 |  -46.38 3135 |  Florida A&M
3065  Davius Loury              =  -3.02       98  |   -1.67 3004 |   -1.35 2901 |  -31.74 3088 |  Chicago St.
3066  Trey Perry                =  -3.03      206  |   -1.76 3034 |   -1.27 2871 |  -16.53 2710 |  Coastal Carolina
3067  Ayden Carter              =  -3.03      169  |   -0.29 1934 |   -2.75 3132 |  -25.40 3017 |  Detroit Mercy
3068  Jackson Furman            =  -3.03      167  |   -1.34 2876 |   -1.69 3020 |  -21.95 2919 |  Southeastern La.
3069  Tayvion Tangiora          =  -3.05       72  |   -1.43 2912 |   -1.62 3000 |  -38.29 3123 |  Morehead St.
3070  Flash Burton              =  -3.06      214  |   -2.26 3104 |   -0.79 2512 |  -21.31 2898 |  UMBC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Rocco Awad                =  -3.09      147  |   -2.74 3128 |   -0.34 2029 |  -25.04 3009 |  NJIT
3072  Armari Carraway           =  -3.10       95  |   -1.04 2679 |   -2.05 3086 |  -31.99 3092 |  Chicago St.
3073  Jalen Brown               =  -3.10       98  |   -1.50 2943 |   -1.60 2996 |  -29.59 3073 |  Montana
3074  Patrick O'Brien           =  -3.10      140  |   -2.79 3129 |   -0.31 1992 |  -25.67 3020 |  Bucknell
3075  Andrew Crawford           =  -3.12      158  |   -2.60 3125 |   -0.51 2228 |  -22.76 2943 |  Northern Colo.
3076  Tai Hamilton              =  -3.14      100  |   -1.90 3059 |   -1.24 2853 |  -28.39 3060 |  Winthrop
3077  Ben Kalonji               =  -3.14      154  |   -1.72 3019 |   -1.42 2939 |  -23.44 2966 |  Chicago St.
3078  Ken Walker                =  -3.15      107  |   -1.79 3041 |   -1.36 2910 |  -27.78 3054 |  Saint Peter's
3079  Ta'Zir Smith              =  -3.16      153  |   -2.09 3091 |   -1.07 2758 |  -24.87 3003 |  Robert Morris
3080  Dani Pounds               =  -3.16      107  |   -2.24 3103 |   -0.93 2627 |  -26.56 3038 |  Louisiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Matt Anglo                =  -3.18      131  |   -1.23 2808 |   -1.95 3072 |  -34.43 3109 |  Mississippi Val.
3082  Aidan Richard             =  -3.20      220  |   -2.30 3107 |   -0.89 2601 |  -17.27 2744 |  Holy Cross
3083  Tanner Vogel              =  -3.20      148  |   -0.92 2588 |   -2.27 3112 |  -35.93 3113 |  Eastern Ill.
3084  Juaquin Dixon             =  -3.22      121  |   -2.04 3085 |   -1.19 2822 |  -28.85 3065 |  West Ga.
3085  Brandon Weston            =  -3.23      132  |   -1.26 2829 |   -1.97 3074 |  -18.91 2810 |  Southern Miss.
3086  Braylhan Thomas           =  -3.23      154  |   -1.67 3005 |   -1.56 2984 |  -32.36 3096 |  Alcorn
3087  Cahmai Crosby             =  -3.28      188  |   -1.63 2992 |   -1.65 3012 |  -20.98 2886 |  Omaha
3088  Chas Lewless              =  -3.30      154  |   -2.41 3112 |   -0.89 2595 |  -26.20 3032 |  West Ga.
3089  Killian Gribben           =  -3.30      143  |   -2.13 3094 |   -1.17 2811 |  -22.01 2922 |  Maine
3090  James Jones               =  -3.30      161  |   -2.15 3097 |   -1.15 2801 |  -18.69 2796 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  John Kelly                =  -3.31      179  |   -2.57 3123 |   -0.74 2449 |  -24.15 2983 |  NJIT
3092  Saadiq Moore              =  -3.32      131  |   -1.99 3076 |   -1.33 2893 |  -31.95 3091 |  UMES
3093  Taj Bryant                =  -3.32      135  |   -3.03 3133 |   -0.29 1960 |  -33.97 3106 |  Wagner
3094  Alvin Cole                =  -3.33      153  |   -2.91 3131 |   -0.42 2126 |  -29.89 3077 |  UMES
3095  Warren Marshall IV        =  -3.33      166  |   -1.82 3052 |   -1.51 2966 |  -29.81 3074 |  Oakland
3096  Pavle Stosic              =  -3.34       98  |   -1.64 2994 |   -1.71 3028 |  -36.65 3119 |  FDU
3097  Calvin Sirmans            =  -3.35      221  |   -1.05 2690 |   -2.30 3115 |  -31.68 3087 |  Alcorn
3098  Lance Stone               =  -3.36      177  |   -1.00 2641 |   -2.36 3121 |  -26.90 3040 |  Detroit Mercy
3099  Carter Berg-McLean        =  -3.36      181  |   -2.01 3079 |   -1.35 2906 |  -20.54 2865 |  Loyola Maryland
3100  Marqueas Bell             =  -3.36      119  |   -1.76 3030 |   -1.61 2997 |  -24.86 3001 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Jackson Skipper           =  -3.37      151  |   -1.28 2839 |   -2.09 3090 |  -24.67 2995 |  Gardner-Webb
3102  Bryce Baker               =  -3.40      239  |   -1.26 2830 |   -2.14 3096 |  -22.56 2940 |  Rider
3103  B.J. Davis-Ray            =  -3.41      232  |   -2.01 3080 |   -1.40 2933 |  -17.28 2745 |  Northern Ky.
3104  Elijah Elliott            =  -3.42      169  |   -1.32 2860 |   -2.10 3092 |  -21.48 2901 |  North Florida
3105  Xavier Spencer            =  -3.45      178  |   -2.60 3124 |   -0.85 2564 |  -22.85 2947 |  Lindenwood
3106  Rayvon Griffith           =  -3.48      155  |   -0.23 1874 |   -3.25 3137 |  -24.49 2990 |  Cleveland St.
3107  Danny Stephens            =  -3.49      183  |   -2.49 3117 |   -1.00 2696 |  -16.40 2705 |  Western Ill.
3108  Devin Ceaser              =  -3.52      176  |   -2.48 3116 |   -1.05 2739 |  -23.19 2958 |  UMBC
3109  Mario Tatum, Jr.          =  -3.53      226  |   -1.48 2935 |   -2.05 3084 |  -21.09 2890 |  NJIT
3110  Bahsil Laster             =  -3.55      178  |   -1.38 2887 |   -2.17 3098 |  -25.76 3023 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  CJ Smith                  =  -3.57      195  |   -1.76 3033 |   -1.82 3047 |  -39.38 3124 |  Ark.-Pine Bluff
3112  Trey Thomas               =  -3.59      219  |   -1.76 3035 |   -1.82 3050 |  -29.91 3078 |  Alcorn
3113  Gabe Pickens              =  -3.59       72  |   -1.04 2678 |   -2.55 3128 |  -40.01 3127 |  New Mexico St.
3114  Jalen Tatum               =  -3.60      254  |   -2.21 3100 |   -1.39 2924 |  -36.18 3115 |  Ark.-Pine Bluff
3115  Bryan Akanmu              =  -3.63       66  |   -1.14 2750 |   -2.49 3124 |  -48.68 3138 |  Chicago St.
3116  Tyler Spratt              =  -3.67      208  |   -1.53 2958 |   -2.13 3095 |  -26.48 3037 |  Detroit Mercy
3117  Nicholas McLean           =  -3.79      135  |   -1.57 2978 |   -2.22 3105 |  -27.43 3046 |  Queens (NC)
3118  Jai’chaunn Hayes          =  -3.80      195  |   -1.92 3070 |   -1.88 3061 |  -39.86 3126 |  Ark.-Pine Bluff
3119  Josh Powell               =  -3.81      127  |   -1.96 3073 |   -1.85 3055 |  -39.59 3125 |  Alcorn
3120  Clarence Massamba         =  -3.85      145  |   -2.40 3110 |   -1.45 2949 |  -15.75 2680 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Grant Whitaker            =  -3.87      115  |   -1.19 2784 |   -2.68 3130 |  -34.26 3107 |  Bellarmine
3122  Jordan Muller             =  -3.87      209  |   -1.90 3063 |   -1.97 3075 |  -14.65 2630 |  California Baptist
3123  Clinton Efinda            =  -3.88      234  |   -1.54 2959 |   -2.34 3119 |  -18.34 2781 |  Canisius
3124  Karris Bilal              =  -3.88      235  |   -1.93 3071 |   -1.95 3071 |  -25.68 3021 |  Texas Southern
3125  Ries Naugle               =  -3.89      203  |   -1.56 2971 |   -2.33 3118 |  -19.92 2848 |  USC Upstate
3126  Malek Robinson            =  -3.95      190  |   -1.82 3050 |   -2.13 3094 |  -24.24 2986 |  Chicago St.
3127  Daniel Dormu              =  -4.01      179  |   -1.79 3044 |   -2.22 3104 |  -33.97 3105 |  Southern U.
3128  Trenton Ruth              =  -4.06      160  |   -2.04 3086 |   -2.02 3083 |  -29.15 3068 |  Stonehill
3129  Jahseem Felton            =  -4.26      135  |   -2.05 3087 |   -2.21 3103 |  -41.16 3129 |  Alcorn
3130  Micah Bell                =  -4.28      158  |   -2.55 3122 |   -1.72 3032 |  -35.67 3112 |  Prairie View


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 28
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Jesse Mcintosh            =  -4.28      110  |   -0.58 2238 |   -3.71 3139 |  -28.64 3063 |  William & Mary
3132  Kalli Johnson             =  -4.29      147  |   -1.73 3023 |   -2.56 3129 |  -45.29 3133 |  Ark.-Pine Bluff
3133  Jaden Kempson             =  -4.43      181  |   -2.46 3114 |   -1.97 3077 |  -32.67 3099 |  Florida A&M
3134  Jaden Miller              =  -4.51      153  |   -1.09 2711 |   -3.42 3138 |  -41.13 3128 |  Eastern Ill.
3135  Ma'Kye Taylor             =  -4.68      195  |   -3.06 3135 |   -1.62 2999 |  -36.64 3118 |  Alcorn
3136  MACALEAB.RICH             =  -4.70      139  |   -2.48 3115 |   -2.22 3106 |  -46.81 3136 |  Ark.-Pine Bluff
3137  Markus Blackwell          =  -4.98       77  |   -3.06 3134 |   -1.92 3066 |  -62.19 3139 |  Eastern Ill.
3138  Daisean Williford         =  -5.25      178  |   -2.53 3121 |   -2.72 3131 |  -34.50 3110 |  Florida A&M
3139  Creed Williamson          =  -6.52      227  |   -3.57 3139 |   -2.94 3136 |  -47.42 3137 |  Ark.-Pine Bluff
```
