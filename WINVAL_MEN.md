# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-11-30. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 November 30 Monday, 1301 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 58+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +4.6 points
per 40 minutes; pace = 70.3 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Andrej Stojakovic         =  +6.04      247  |   +5.07    1 |   +0.97  524 |  +34.56   15 |  Illinois
   2  Quinn Ellis               =  +5.78      276  |   +2.92   28 |   +2.86   11 |  +25.05  106 |  St. John's (NY)
   3  Sebastian Williams-Adams  =  +5.60      198  |   +3.34   10 |   +2.26   43 |  +38.95    2 |  Vanderbilt
   4  Tyler Tanner              =  +5.58      251  |   +2.39   71 |   +3.19    3 |  +33.87   19 |  Vanderbilt
   5  Thijs De Ridder           =  +5.42      250  |   +3.39    9 |   +2.03   81 |  +28.78   52 |  Virginia
   6  Toni Bryant               =  +5.34      211  |   +2.66   42 |   +2.69   14 |  +38.70    4 |  Missouri
   7  Motiejus Krivas           =  +5.32      241  |   +3.16   19 |   +2.17   54 |  +23.21  153 |  Arizona
   8  Dedan Thomas Jr.          =  +5.29      239  |   +3.25   13 |   +2.05   80 |  +28.42   56 |  Houston
   9  Isaac Asuma               =  +5.18      244  |   +3.19   17 |   +1.99   87 |  +25.13  104 |  Minnesota
  10  Asim Djulovic             =  +5.09      217  |   +3.71    4 |   +1.37  276 |  +24.77  116 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Pryce Sandfort            =  +4.95      212  |   +3.67    5 |   +1.28  320 |  +29.32   48 |  Nebraska
  12  Brady Koehler             =  +4.84      262  |   +3.58    6 |   +1.25  337 |  +22.55  171 |  Notre Dame
  13  Donovan Dent              =  +4.80      293  |   +1.75  221 |   +3.05    7 |  +25.08  105 |  LSU
  14  Ace Glass III             =  +4.78      192  |   +2.62   47 |   +2.16   55 |  +37.34    7 |  Vanderbilt
  15  Jermaine O'Neal Jr.       =  +4.74      142  |   +2.60   52 |   +2.13   58 |  +35.97    9 |  SMU
  16  Simon Majok               =  +4.72      118  |   +1.54  296 |   +3.18    4 |  +34.13   18 |  Nevada
  17  Kael Combs                =  +4.71      124  |   +2.27   89 |   +2.44   26 |  +38.89    3 |  Iowa
  18  Tomislav Ivisic           =  +4.70      192  |   +3.73    3 |   +0.97  518 |  +36.24    8 |  Illinois
  19  Amari Allen               =  +4.66      240  |   +2.60   53 |   +2.06   74 |  +19.32  261 |  Alabama
  20  Zavier Zens               =  +4.62      205  |   +3.21   16 |   +1.42  256 |  +33.70   22 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Urban Klavzar             =  +4.59      183  |   +2.74   35 |   +1.86  118 |  +23.61  141 |  Florida
  22  Sam Lewis                 =  +4.55      262  |   +2.27   88 |   +2.28   40 |  +25.28   98 |  Virginia
  23  Quentin Coleman           =  +4.53      210  |   +4.07    2 |   +0.46 1042 |  +31.33   29 |  Illinois
  24  Alijah Arenas             =  +4.50      258  |   +2.76   34 |   +1.75  142 |  +23.23  152 |  Southern California
  25  Eric Dailey Jr.           =  +4.50      228  |   +2.31   82 |   +2.19   51 |  +27.98   62 |  UCLA
  26  Jaylen Petty              =  +4.44      215  |   +2.15  106 |   +2.29   36 |  +27.82   64 |  UCLA
  27  Cayden Boozer             =  +4.39      141  |   +2.19  102 |   +2.19   50 |  +29.96   42 |  Duke
  28  Ethan Brown               =  +4.34      229  |   +3.23   14 |   +1.11  421 |  +32.20   23 |  Illinois
  29  Austin Goosby             =  +4.32      213  |   +1.23  470 |   +3.10    5 |  +30.59   35 |  Texas
  30  J.P. Estrella             =  +4.29      223  |   +3.53    7 |   +0.75  725 |  +13.53  545 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Rodney Rice               =  +4.28      268  |   +2.01  143 |   +2.27   41 |  +22.87  161 |  Southern California
  32  Tounde Yessoufou          =  +4.27      209  |   +2.05  132 |   +2.22   47 |  +26.08   89 |  St. John's (NY)
  33  Jeremy Dent-Smith         =  +4.23      214  |   +3.08   24 |   +1.16  387 |  +19.56  254 |  Saint Mary's (CA)
  34  Chandler Bing             =  +4.22      203  |   +2.95   27 |   +1.28  319 |  +34.15   16 |  Vanderbilt
  35  Ivan Kharchenkov          =  +4.19      283  |   +2.85   30 |   +1.34  285 |  +17.99  309 |  Arizona
  36  Michael Ruzic             =  +4.19      200  |   +2.08  123 |   +2.11   66 |  +30.18   40 |  LSU
  37  Isaiah Johnson            =  +4.19      224  |   +2.42   67 |   +1.77  138 |  +26.73   80 |  Texas
  38  Thomas Haugh              =  +4.17      252  |   +3.26   12 |   +0.90  581 |  +16.01  397 |  Florida
  39  Jaeden Mustaf             =  +4.17      210  |   +1.62  266 |   +2.55   19 |  +27.75   66 |  Indiana
  40  Tyran Stokes              =  +4.05      185  |   +1.50  325 |   +2.55   20 |  +24.67  118 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Joseph Tugler             =  +4.04      188  |   +2.51   61 |   +1.53  207 |  +27.21   73 |  Houston
  42  Matas Vokietaitis         =  +4.01      205  |   +1.71  237 |   +2.30   34 |  +29.47   47 |  Texas
  43  Shelton Henderson         =  +3.97      267  |   +0.91  679 |   +3.05    6 |  +23.99  127 |  Miami (FL)
  44  Jackson Shelstad          =  +3.92      259  |   +1.81  193 |   +2.10   69 |  +16.55  376 |  Louisville
  45  Jake Hall                 =  +3.90      223  |   +2.10  117 |   +1.80  129 |  +17.97  312 |  New Mexico
  46  Cooper Koch               =  +3.89      166  |   +1.92  165 |   +1.97   93 |  +31.11   31 |  Iowa
  47  Brandon Williams          =  +3.87      150  |   +2.12  113 |   +1.75  140 |  +35.88   10 |  UCLA
  48  Na'jai Hines              =  +3.87      150  |   +2.62   46 |   +1.25  343 |  +28.23   58 |  UConn
  49  Dra Gibbs-Lawhorn         =  +3.85      216  |   +1.83  187 |   +2.02   82 |  +23.31  151 |  Texas Tech
  50  Abdi Bashir Jr.           =  +3.85      207  |   +2.42   66 |   +1.43  251 |  +28.12   60 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Damarion Dennis           =  +3.85      157  |   +0.98  628 |   +2.87   10 |  +29.11   49 |  Texas Tech
  52  Ben Hammond               =  +3.85      218  |   +2.17  104 |   +1.68  162 |  +21.70  191 |  Virginia Tech
  53  Braylon Mullins           =  +3.84      181  |   +2.54   56 |   +1.30  310 |  +23.75  138 |  UConn
  54  Jacob Cofie               =  +3.83      187  |   +1.47  337 |   +2.36   31 |  +26.06   90 |  Southern California
  55  Dovydas Butka             =  +3.79      275  |   +2.20  100 |   +1.60  190 |  +17.02  348 |  Boise St.
  56  Peter Bandelj             =  +3.79      179  |   +1.06  561 |   +2.73   13 |  +21.02  212 |  Nevada
  57  Jalen Shelley             =  +3.79      207  |   +2.69   38 |   +1.10  432 |  +21.03  211 |  Texas A&M
  58  Cruz Davis                =  +3.79      275  |   +0.48 1088 |   +3.31    2 |  +20.82  218 |  Texas Tech
  59  Baye Ndongo               =  +3.76      236  |   +2.09  120 |   +1.67  164 |  +20.69  223 |  Pittsburgh
  60  Mercy Miller              =  +3.73      212  |   +3.18   18 |   +0.55  938 |  +26.25   86 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Tre Singleton             =  +3.73      211  |   +1.23  468 |   +2.50   24 |  +15.91  401 |  Iowa St.
  62  Damon Wilkinson           =  +3.71      136  |   +1.92  166 |   +1.80  132 |  +31.58   27 |  Nebraska
  63  Dallin Hall               =  +3.71      264  |   +3.03   25 |   +0.68  792 |  +24.43  121 |  Utah St.
  64  Ben Henshall              =  +3.67      170  |   +1.75  222 |   +1.92  104 |  +26.09   88 |  Ole Miss
  65  Adonis Ratliff            =  +3.66      166  |   +2.02  140 |   +1.65  170 |  +30.28   39 |  Southern California
  66  Brent Bland               =  +3.66      147  |   +1.98  149 |   +1.68  160 |  +30.07   41 |  Miami (FL)
  67  Caleb Gaskins             =  +3.65      185  |   +1.44  351 |   +2.21   48 |  +31.82   26 |  Miami (FL)
  68  Paul Djobet               =  +3.65      237  |   +2.62   48 |   +1.03  477 |  +25.00  107 |  Texas St.
  69  Adam Clark                =  +3.62      216  |   +1.51  311 |   +2.11   68 |  +22.61  170 |  Ole Miss
  70  Layden Blocker            =  +3.60      181  |   +0.70  871 |   +2.90    8 |  +21.63  196 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Stefan Vaaks              =  +3.57      203  |   +2.43   65 |   +1.14  404 |  +31.25   30 |  Illinois
  72  Anthony Robinson II       =  +3.56      185  |   +1.78  206 |   +1.78  135 |  +27.22   72 |  Florida St.
  73  Jonathan Powell           =  +3.56      292  |   +1.65  251 |   +1.91  107 |  +17.79  321 |  Pittsburgh
  74  Collin Chandler           =  +3.55      241  |   +3.14   20 |   +0.42 1092 |  +18.19  298 |  BYU
  75  Robert Wright III         =  +3.53      123  |   +3.14   21 |   +0.39 1123 |  +29.63   45 |  BYU
  76  Juke Harris               =  +3.53      202  |   +1.14  505 |   +2.39   30 |  +19.37  258 |  Tennessee
  77  Darren Harris             =  +3.53      216  |   +3.29   11 |   +0.24 1330 |  +24.85  113 |  Indiana
  78  Hampton Sanders           =  +3.53      156  |   +2.63   45 |   +0.90  589 |  +23.92  132 |  Columbia
  79  Evan Ipsaro               =  +3.51      145  |   +1.78  204 |   +1.73  147 |  +21.75  189 |  Miami (OH)
  80  Jayden Ross               =  +3.50      203  |   +2.01  142 |   +1.49  229 |  +21.07  210 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Ryder Frost               =  +3.50      111  |   +1.19  491 |   +2.31   33 |  +34.61   14 |  George Washington
  82  Mason Falslev             =  +3.50      256  |   +3.10   23 |   +0.39 1122 |  +24.36  124 |  Utah St.
  83  Chance Mallory            =  +3.49      259  |   +2.82   32 |   +0.68  797 |  +22.50  172 |  Virginia
  84  Brandon Bass Jr.          =  +3.47      124  |   +2.34   78 |   +1.14  405 |  +33.78   20 |  Florida St.
  85  John Mobley Jr.           =  +3.47      253  |   +2.14  107 |   +1.33  291 |  +15.61  417 |  Ohio St.
  86  Warren Keel               =  +3.46      192  |   +2.04  133 |   +1.42  257 |   +9.06  847 |  Radford
  87  Preston Edmead            =  +3.45      242  |   +3.22   15 |   +0.23 1334 |  +22.19  181 |  NC State
  88  Kimani Hamilton           =  +3.45      208  |   +1.62  265 |   +1.83  124 |  +15.25  440 |  Mississippi St.
  89  Joe Philon III            =  +3.45      167  |   +1.90  169 |   +1.55  205 |  +29.83   43 |  UCLA
  90  Dylan Mingo               =  +3.45      193  |   +1.90  171 |   +1.55  204 |  +20.64  224 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Keanu Dawes               =  +3.44      163  |   +1.80  198 |   +1.64  171 |  +23.47  147 |  Kansas
  92  Caleb Holt                =  +3.44      255  |   +2.40   69 |   +1.05  468 |  +17.56  325 |  Arizona
  93  Trevin Jirak              =  +3.44      118  |   +2.81   33 |   +0.63  842 |  +34.89   13 |  Iowa
  94  Trey Kaufman-Renn         =  +3.44      210  |   +0.89  696 |   +2.54   21 |  +20.20  234 |  Kansas
  95  Michael Gray Jr.          =  +3.44      154  |   +1.28  442 |   +2.16   56 |  +19.85  241 |  Wichita St.
  96  David Iweze               =  +3.43       78  |   +1.38  381 |   +2.05   78 |  +38.51    5 |  Cincinnati
  97  Chase McCarty             =  +3.42      150  |   +1.17  498 |   +2.25   44 |  +26.91   79 |  Houston
  98  Cale Jacobsen             =  +3.40      181  |   +0.92  678 |   +2.48   25 |  +24.93  110 |  Nebraska
  99  Delrecco Gillespie        =  +3.39      196  |   +1.89  174 |   +1.50  225 |  +23.90  133 |  Houston
 100  Antwone Woolfolk          =  +3.38      138  |   +1.26  450 |   +2.12   63 |  +21.40  201 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Coen Carr                 =  +3.38      141  |   +1.82  191 |   +1.56  199 |  +23.09  157 |  Michigan St.
 102  Blake Barkley             =  +3.37      151  |   +2.37   74 |   +1.00  497 |  +27.11   76 |  Grand Canyon
 103  Sonny Wilson              =  +3.37      290  |   +2.33   80 |   +1.04  472 |  +13.34  559 |  South Fla.
 104  Brayden Shorter           =  +3.36      206  |   +1.27  448 |   +2.09   70 |  +24.41  122 |  Murray St.
 105  Seth Trimble              =  +3.34      202  |   +2.53   58 |   +0.82  667 |  +15.39  429 |  Louisville
 106  Robert Fields             =  +3.33      198  |   +2.35   77 |   +0.98  510 |  +26.37   83 |  Texas St.
 107  Vincent Iwuchukwu         =  +3.33      196  |   +3.12   22 |   +0.21 1359 |  +18.30  292 |  Georgetown
 108  Luka Bogavac              =  +3.32      111  |   +2.45   63 |   +0.86  619 |  +28.73   55 |  Oklahoma St.
 109  Alex Condon               =  +3.31      225  |   +1.86  181 |   +1.46  245 |  +15.34  433 |  Florida
 110  Xavion Staton             =  +3.31      223  |   +2.66   41 |   +0.65  804 |  +23.33  150 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  DJ Hall                   =  +3.26      231  |   +2.98   26 |   +0.28 1274 |  +23.80  137 |  Texas St.
 112  Patrick Ngongba           =  +3.26      189  |   +1.47  339 |   +1.79  133 |  +19.59  250 |  Duke
 113  Jalil Bethea              =  +3.26      161  |   +1.56  284 |   +1.69  155 |  +22.65  168 |  Pittsburgh
 114  Taylen Kinney             =  +3.22      214  |   +1.57  279 |   +1.65  169 |  +20.63  225 |  Kansas
 115  Tae Simmons               =  +3.21      183  |   +2.37   75 |   +0.85  639 |  +18.05  308 |  San Diego St.
 116  Elijah Perryman           =  +3.19      121  |   +1.92  164 |   +1.27  324 |  +24.99  109 |  Cincinnati
 117  Dante Allen               =  +3.19      243  |   +1.68  244 |   +1.51  219 |  +22.24  178 |  Miami (FL)
 118  Brian Carter Jr.          =  +3.18      200  |   +1.19  492 |   +1.99   86 |  +11.87  653 |  William & Mary
 119  David Punch               =  +3.18      220  |   +2.23   95 |   +0.95  540 |  +25.25  101 |  Texas
 120  Nojus Indrusaitis         =  +3.17      207  |   +1.94  163 |   +1.23  347 |  +15.81  408 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Jason Crowe Jr            =  +3.13      252  |   +1.97  150 |   +1.16  386 |  +28.77   53 |  Missouri
 122  Jamichael Stillwell       =  +3.13      150  |   +1.29  435 |   +1.84  121 |  +23.05  159 |  Texas Tech
 123  Jamichael Davis           =  +3.12      140  |   +2.51   60 |   +0.61  859 |  +22.66  167 |  Rutgers
 124  RJ Smith                  =  +3.11      113  |   +0.68  887 |   +2.43   27 |  +27.59   68 |  UC Santa Barbara
 125  Benjamin Bill             =  +3.10      217  |   +1.96  158 |   +1.14  400 |  +18.44  286 |  St. Bonaventure
 126  Johann Grünloh            =  +3.08      268  |   +1.15  504 |   +1.93  103 |  +21.36  204 |  Virginia
 127  Jeremy Fears Jr.          =  +3.08      206  |   +1.66  248 |   +1.42  255 |  +18.13  302 |  Michigan St.
 128  Jeremiah Wilkinson        =  +3.08      156  |   +0.94  663 |   +2.14   57 |  +23.82  135 |  Arkansas
 129  Braden Huff               =  +3.08      220  |   +2.25   92 |   +0.83  658 |  +14.20  499 |  Gonzaga
 130  Mo Dioubate               =  +3.07      200  |   +1.01  601 |   +2.06   75 |  +24.38  123 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Taj DeGourville           =  +3.07      118  |   +0.85  740 |   +2.22   46 |  +30.74   33 |  Nebraska
 132  Davi Remagen              =  +3.05      177  |   +1.88  176 |   +1.17  375 |  +11.93  647 |  UT Martin
 133  Anthony Felesi            =  +3.03      219  |   +0.74  836 |   +2.29   39 |  +19.36  259 |  Oklahoma St.
 134  Samet Yigitoglu           =  +3.03      159  |   +2.13  109 |   +0.90  582 |  +27.28   71 |  Indiana
 135  Jesse McCulloch           =  +3.03       88  |   +1.73  229 |   +1.30  311 |  +28.31   57 |  Michigan St.
 136  Daniel Freitag            =  +3.03      212  |   +2.26   90 |   +0.76  719 |  +22.22  180 |  Oregon St.
 137  Rylan Griffen             =  +3.02      192  |   +0.84  745 |   +2.18   52 |  +17.29  334 |  Texas A&M
 138  Somto Cyril               =  +3.02      186  |   +0.41 1170 |   +2.61   17 |  +26.41   82 |  Miami (FL)
 139  Josh Hubbard              =  +3.01      265  |   +1.51  312 |   +1.50  222 |  +11.44  681 |  Mississippi St.
 140  Garrett Sundra            =  +3.01      183  |   +1.59  275 |   +1.42  253 |  +15.84  405 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Lucas Morillo             =  +3.00       80  |   +1.76  217 |   +1.24  346 |  +43.80    1 |  Illinois
 142  Ethan Roberts             =  +2.99      229  |   +1.36  390 |   +1.63  175 |  +19.82  242 |  Notre Dame
 143  Aidan Mahaney             =  +2.99      124  |   +2.30   84 |   +0.68  788 |  +25.27  100 |  UC Santa Barbara
 144  Berke Buyuktuncel         =  +2.99      194  |   +1.68  242 |   +1.30  309 |  +29.78   44 |  Vanderbilt
 145  Gavin Hightower           =  +2.99      177  |   -0.67 2401 |   +3.66    1 |  +16.49  378 |  Providence
 146  Solomon Callaghan         =  +2.98      243  |   +2.12  114 |   +0.86  624 |  +24.02  126 |  Utah St.
 147  Kellen Pickett            =  +2.96      220  |   +2.12  111 |   +0.84  643 |  +14.89  455 |  Wright St.
 148  Mantas Juzenas            =  +2.96      280  |   +2.52   59 |   +0.43 1076 |  +15.34  434 |  Saint Mary's (CA)
 149  Josh Clark                =  +2.95      103  |   +1.56  285 |   +1.39  265 |  +27.07   77 |  Marquette
 150  Jacobe Coleman            =  +2.94      188  |   +0.89  701 |   +2.05   76 |   +2.68 1323 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Kevair Kennedy            =  +2.94      254  |   +2.07  126 |   +0.87  614 |  +15.15  442 |  Wake Forest
 152  Elijah Williams           =  +2.93      163  |   +1.83  188 |   +1.11  423 |  +21.67  194 |  Baylor
 153  BJ Davis                  =  +2.93      271  |   +0.76  817 |   +2.17   53 |  +11.11  703 |  Creighton
 154  Wes Enis                  =  +2.93      288  |   +2.41   68 |   +0.52  977 |  +10.88  716 |  Creighton
 155  Isaia Howard              =  +2.90      130  |   +1.64  254 |   +1.26  329 |  +28.88   50 |  Iowa
 156  Jackson Fields            =  +2.90      206  |   +1.94  162 |   +0.96  530 |  +17.85  317 |  Georgia Tech
 157  Tre White                 =  +2.90      229  |   +1.44  354 |   +1.46  242 |  +17.90  315 |  Kansas
 158  Jacob Walker              =  +2.90      208  |   +2.71   37 |   +0.18 1395 |  +19.44  256 |  Oklahoma St.
 159  Trent Pierce              =  +2.90      207  |   +1.74  227 |   +1.16  384 |  +28.78   51 |  Missouri
 160  Koree Cotton              =  +2.90      169  |   +1.09  543 |   +1.81  127 |  +21.09  208 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Jordan Scott              =  +2.89      155  |   +1.39  375 |   +1.50  223 |  +17.94  313 |  Michigan St.
 162  Nikola Kusturica          =  +2.89      230  |   +1.32  414 |   +1.57  198 |  +22.69  166 |  UCLA
 163  Luke Almodovar            =  +2.88      184  |   +2.22   98 |   +0.66  800 |  +11.98  643 |  Memphis
 164  Dior Johnson              =  +2.87      280  |   +1.82  190 |   +1.05  464 |   +7.69  945 |  UCF
 165  Miles Sadler              =  +2.87      198  |   +1.85  183 |   +1.02  481 |  +15.26  439 |  West Virginia
 166  Armelo Boone              =  +2.87      180  |   +0.94  662 |   +1.94  102 |   +6.92  992 |  Western Ky.
 167  Markus Burton             =  +2.87      204  |   +2.23   96 |   +0.64  821 |  +23.35  149 |  Indiana
 168  Gavin Walsh               =  +2.87      219  |   +2.65   43 |   +0.22 1350 |  +13.00  575 |  UNCW
 169  Bryce Lindsay             =  +2.87      194  |   +1.31  421 |   +1.55  201 |  +22.15  182 |  Indiana
 170  Kingston Tosi             =  +2.87      208  |   +1.67  247 |   +1.20  360 |  +23.56  143 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Nasir Meyer               =  +2.86      196  |   +1.23  469 |   +1.63  174 |  +17.97  311 |  Wyoming
 172  Vangelis Zougris          =  +2.86      221  |   +2.87   29 |   -0.01 1639 |  +16.92  355 |  Saint Mary's (CA)
 173  Austin Rapp               =  +2.86      145  |   +1.54  292 |   +1.31  303 |  +21.63  195 |  Wisconsin
 174  Adrien Stevens            =  +2.85      222  |   +1.52  305 |   +1.33  290 |  +13.24  570 |  Marquette
 175  Chase Foster              =  +2.85      219  |   +2.07  127 |   +0.78  701 |  +18.56  282 |  Pittsburgh
 176  Martin Somerville         =  +2.84      139  |   +1.80  199 |   +1.05  470 |  +19.92  239 |  West Virginia
 177  Flory Bidunga             =  +2.83      220  |   +2.55   55 |   +0.28 1277 |  +14.63  472 |  Louisville
 178  Santiago Trouet           =  +2.83      148  |   +1.12  524 |   +1.71  152 |  +25.35   97 |  Ole Miss
 179  Isaiah Denis              =  +2.82      106  |   +1.30  428 |   +1.52  213 |  +23.54  145 |  North Carolina
 180  Zymicah Wilkins           =  +2.81      110  |   +2.61   50 |   +0.20 1371 |  +30.30   38 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Ade Popoola               =  +2.81      187  |   +1.69  239 |   +1.11  422 |  +18.17  301 |  DePaul
 182  Adrian Myers              =  +2.81      181  |   +0.79  802 |   +2.02   83 |  +14.61  474 |  James Madison
 183  MJ Collins                =  +2.80      211  |   +1.53  299 |   +1.27  322 |  +16.85  359 |  Cincinnati
 184  Royce Parham              =  +2.80      226  |   +0.78  804 |   +2.01   84 |  +13.26  568 |  Marquette
 185  William Berg              =  +2.79      226  |   +1.53  298 |   +1.26  335 |  +15.37  430 |  Wichita St.
 186  Lachlan Crate             =  +2.79      160  |   +1.33  403 |   +1.45  247 |  +24.03  125 |  Murray St.
 187  Dimp Pernell              =  +2.77      202  |   +1.42  361 |   +1.35  282 |  +24.99  108 |  Texas St.
 188  Mihailo Petrovic          =  +2.77      148  |   +1.04  574 |   +1.72  149 |  +14.33  491 |  Seton Hall
 189  Chauncey Wiggins          =  +2.77      104  |   +2.01  144 |   +0.76  722 |  +19.58  252 |  Gonzaga
 190  Jasper Johnson            =  +2.76      159  |   +0.93  669 |   +1.84  123 |  +15.80  409 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  JJ Mandaquit              =  +2.76      251  |   +1.43  360 |   +1.33  288 |  +15.01  449 |  Arizona
 192  Sadiq White Jr.           =  +2.75      179  |   +1.20  482 |   +1.55  203 |  +15.46  424 |  Syracuse
 193  John Blackwell            =  +2.75      202  |   +0.93  668 |   +1.82  125 |  +16.60  371 |  Duke
 194  Malik Presley             =  +2.72       93  |   +1.25  458 |   +1.47  239 |  +31.03   32 |  George Mason
 195  François Wibaut           =  +2.72      147  |   +1.12  514 |   +1.60  187 |  +18.58  280 |  Penn St.
 196  Dorian Finister           =  +2.72      162  |   +0.65  917 |   +2.07   73 |  +14.06  508 |  Charlotte
 197  Churchill Abass           =  +2.72      106  |   +2.03  138 |   +0.69  782 |  +16.16  390 |  UCF
 198  Ryan Prather Jr.          =  +2.71      217  |   +0.87  724 |   +1.84  119 |  +13.67  538 |  Iowa St.
 199  Jordan Burks              =  +2.71      183  |   +2.26   91 |   +0.45 1060 |  +19.67  246 |  Oklahoma St.
 200  Javan Buchanan            =  +2.70      134  |   +1.11  533 |   +1.60  188 |  +19.64  248 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Trey Parker               =  +2.70      167  |   +0.84  746 |   +1.86  116 |  +14.92  452 |  Seton Hall
 202  Caden Hinker              =  +2.69      105  |   +2.22   97 |   +0.47 1032 |  +23.58  142 |  Lamar University
 203  Will Hornseth             =  +2.69      207  |   +2.54   57 |   +0.15 1434 |  +25.35   96 |  Utah St.
 204  Jakai Newton              =  +2.69      238  |   +1.12  522 |   +1.57  196 |   +9.59  811 |  UMass Lowell
 205  Rubén Prey                =  +2.68      210  |   +1.63  261 |   +1.05  465 |  +20.26  231 |  St. John's (NY)
 206  DJ Thomas                 =  +2.68      202  |   +0.71  859 |   +1.96   95 |  +18.44  285 |  TCU
 207  Armoni Zeigler            =  +2.68      246  |   +1.10  538 |   +1.57  194 |  +16.43  380 |  Boston College
 208  Kashie Natt               =  +2.66      208  |   +2.08  121 |   +0.58  900 |  +18.19  297 |  Oklahoma St.
 209  Kenny Noland              =  +2.65       88  |   +1.14  507 |   +1.51  218 |  +22.03  184 |  Michigan
 210  Moustapha Thiam           =  +2.65      168  |   +1.65  253 |   +1.00  491 |  +10.52  750 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Jason Rivera-Torres       =  +2.64      167  |   +1.33  411 |   +1.31  302 |  +16.80  363 |  High Point
 212  Eric Dibami               =  +2.64       93  |   +1.46  342 |   +1.18  370 |  +27.80   65 |  UC Santa Barbara
 213  Paul McNeil, Jr.          =  +2.64      251  |   +1.87  179 |   +0.77  711 |  +19.27  264 |  NC State
 214  Dillon Battie             =  +2.63      199  |   +2.07  125 |   +0.56  927 |  +14.13  504 |  Wichita St.
 215  Kyan Evans                =  +2.63      237  |   +1.10  535 |   +1.52  215 |  +18.22  296 |  Minnesota
 216  Rowan Brumbaugh           =  +2.62      144  |   +1.05  569 |   +1.58  193 |  +19.49  255 |  SMU
 217  Elias Rapieque            =  +2.62      132  |   +0.05 1586 |   +2.57   18 |  +12.59  602 |  Loyola Chicago
 218  Damari Wheeler-Thomas     =  +2.62      270  |   +2.28   87 |   +0.33 1209 |  +14.12  505 |  Boise St.
 219  Tyler Tejada              =  +2.61      188  |   +1.35  396 |   +1.25  338 |  +17.22  340 |  Cincinnati
 220  Quentin Jones             =  +2.60      262  |   +1.57  282 |   +1.03  475 |   +7.62  950 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Isiah Harwell             =  +2.60      194  |   +1.84  185 |   +0.76  720 |  +14.30  493 |  Gonzaga
 222  Ty Owens                  =  +2.60      183  |   +1.95  160 |   +0.65  815 |  +13.68  536 |  Tennessee Tech
 223  Zak Smrekar               =  +2.58      237  |   +1.46  343 |   +1.13  411 |  +16.89  356 |  Boston College
 224  Braeden Smith             =  +2.58      264  |   +2.39   72 |   +0.20 1380 |  +17.45  328 |  Notre Dame
 225  Jaylen Crocker-Johnson    =  +2.58      206  |   +2.73   36 |   -0.15 1841 |  +20.05  236 |  Minnesota
 226  Mark Mitchell             =  +2.57      168  |   +2.02  139 |   +0.54  950 |  +31.89   25 |  Missouri
 227  Tate Sage                 =  +2.57      115  |   +1.22  471 |   +1.34  284 |  +31.40   28 |  Iowa
 228  Mason Bendinger           =  +2.56      104  |   +2.00  145 |   +0.56  922 |  +19.87  240 |  Western Mich.
 229  Karson Templin            =  +2.55      190  |   +1.39  372 |   +1.16  382 |  +22.63  169 |  Utah St.
 230  Silas Demary Jr.          =  +2.55      204  |   +1.48  332 |   +1.07  451 |  +17.28  337 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Amari Evans               =  +2.54      163  |   +1.92  167 |   +0.62  845 |  +27.36   70 |  Texas
 232  Chance Gladden            =  +2.54      218  |   +3.49    8 |   -0.96 2722 |  +13.31  561 |  San Diego St.
 233  Braedan Lue               =  +2.53      137  |   +0.76  823 |   +1.77  137 |  +19.92  238 |  Tennessee
 234  Marcus Millender          =  +2.53      212  |   +2.37   73 |   +0.16 1431 |  +13.97  516 |  Georgia
 235  Derek Dixon               =  +2.52      275  |   +1.72  233 |   +0.81  680 |  +13.96  518 |  Arizona
 236  Styles Phipps             =  +2.52      199  |   +1.04  580 |   +1.48  234 |  +14.86  459 |  Nevada
 237  Trent Perry               =  +2.52      204  |   -0.03 1680 |   +2.54   23 |  +24.68  117 |  UCLA
 238  Jayden Reid               =  +2.51      281  |   +1.60  270 |   +0.91  578 |   +7.14  978 |  Memphis
 239  Baraka Okojie             =  +2.51      223  |   +0.38 1203 |   +2.13   60 |  +19.72  245 |  George Mason
 240  Alvaro Folgueiras         =  +2.51      209  |   +1.95  161 |   +0.56  918 |  +14.56  475 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Roman Siulepa             =  +2.48      128  |   +0.53 1025 |   +1.95   97 |  +25.23  102 |  Ole Miss
 242  Obinna Ekezie Jr.         =  +2.48      116  |   +1.40  368 |   +1.08  445 |  +21.36  203 |  Louisville
 243  Thierry Darlan            =  +2.48      177  |   +2.36   76 |   +0.12 1475 |  +12.31  620 |  Santa Clara
 244  Ben Roseborough           =  +2.48      242  |   +2.06  128 |   +0.41 1094 |  +10.56  747 |  Towson
 245  Corey Hadnot II           =  +2.47      128  |   +0.69  881 |   +1.79  134 |  +28.23   59 |  Houston
 246  Bobby Durkin              =  +2.47      208  |   +1.38  384 |   +1.10  431 |  +19.04  270 |  Minnesota
 247  Kalek House               =  +2.46      171  |   +0.52 1041 |   +1.95   98 |  +13.81  525 |  Xavier
 248  Jax Kerr                  =  +2.46      116  |   +1.77  210 |   +0.69  787 |  +17.03  347 |  Saint Louis
 249  Bryson Tiller             =  +2.45      219  |   +1.19  487 |   +1.26  331 |  +27.14   74 |  Missouri
 250  Jordan Ross               =  +2.44      172  |   +1.52  309 |   +0.93  561 |  +14.26  496 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Michael Cooper            =  +2.44      183  |   +0.81  771 |   +1.63  176 |  +13.12  573 |  California
 252  Jared Turner              =  +2.44      170  |   +1.97  151 |   +0.47 1031 |  +11.92  649 |  Old Dominion
 253  Fredrick King             =  +2.43      105  |   +2.03  137 |   +0.40 1112 |  +17.23  339 |  Creighton
 254  Lincoln Williams          =  +2.43      116  |   +2.09  119 |   +0.34 1202 |  +30.65   34 |  Illinois
 255  Jordan Pope               =  +2.43      220  |   +1.89  173 |   +0.54  960 |  +16.66  368 |  Texas A&M
 256  Connor May                =  +2.42      120  |   +0.80  786 |   +1.62  180 |  +12.65  594 |  Yale
 257  Keyshawn Hall             =  +2.42      252  |   +1.73  230 |   +0.69  781 |  +18.63  278 |  St. John's (NY)
 258  Emmanuel Manyuon          =  +2.41      225  |   +0.12 1500 |   +2.29   38 |  +11.91  650 |  Marshall
 259  Brogan Madson             =  +2.41      153  |   +1.97  153 |   +0.44 1067 |  +11.46  679 |  St. Thomas (MN)
 260  Garwey Dual               =  +2.41      137  |   +1.82  189 |   +0.58  888 |  +13.81  524 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Mason Williams            =  +2.41      190  |   +1.36  394 |   +1.05  463 |  +13.97  515 |  Seattle U
 262  Eduardo Klafke            =  +2.41      237  |   +2.68   39 |   -0.28 2010 |  +16.38  381 |  Butler
 263  Lateef Patrick Jr         =  +2.40      222  |   +2.33   79 |   +0.08 1521 |  +11.35  689 |  Fordham
 264  Dez White                 =  +2.40      115  |   +1.50  316 |   +0.90  585 |  +13.29  565 |  Temple
 265  Daniel Culberson          =  +2.40       61  |   +1.26  452 |   +1.14  398 |  +23.64  139 |  CSUN
 266  Andrija Grbovic           =  +2.40      114  |   +1.24  465 |   +1.17  380 |  +22.69  165 |  Oklahoma St.
 267  Isaac Williams            =  +2.40      196  |   +1.10  537 |   +1.30  312 |  +16.97  351 |  Baylor
 268  Kellen Thames             =  +2.40      178  |   +0.78  808 |   +1.62  178 |  +11.37  686 |  Saint Louis
 269  Damarius Owens            =  +2.40      117  |   +1.12  515 |   +1.27  321 |  +20.51  228 |  Marquette
 270  Amadou Seini              =  +2.40      105  |   +0.65  919 |   +1.75  143 |  +22.01  185 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Trent Lincoln             =  +2.40      114  |   +1.07  555 |   +1.33  293 |  +24.82  115 |  TCU
 272  Andrija Jelavic           =  +2.39      187  |   +1.50  318 |   +0.88  603 |  +15.50  419 |  Ohio St.
 273  Tamin Lipsey              =  +2.38      214  |   -0.51 2235 |   +2.89    9 |  +12.94  578 |  Iowa St.
 274  Owen Foxwell              =  +2.38      204  |   +1.20  484 |   +1.18  371 |  +15.66  416 |  Wisconsin
 275  Christian Collins         =  +2.37       65  |   +1.58  278 |   +0.79  688 |  +37.67    6 |  Southern California
 276  Eemeli Yalaho             =  +2.37      128  |   +2.12  112 |   +0.25 1320 |  +23.94  129 |  NC State
 277  Kyler Theophile           =  +2.36      178  |   +1.48  331 |   +0.88  608 |  +11.70  660 |  Kennesaw St.
 278  Uzziah Buntyn             =  +2.36      120  |   +1.73  231 |   +0.63  834 |  +12.25  627 |  NIU
 279  Jacolb Fredson-Cole       =  +2.36      203  |   +1.49  327 |   +0.86  615 |   +9.14  841 |  Georgia St.
 280  Kennard Davis Jr.         =  +2.36      212  |   +1.27  449 |   +1.09  437 |  +26.21   87 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Kory Mincy                =  +2.36      200  |   +1.04  584 |   +1.32  297 |  +17.20  341 |  South Carolina
 282  Dame Sarr                 =  +2.35      180  |   +0.91  680 |   +1.44  250 |  +17.29  335 |  Duke
 283  Kobe McDowell-White       =  +2.35      229  |   +1.77  213 |   +0.58  894 |   +8.33  896 |  Chattanooga
 284  Joey Chammaa              =  +2.34      271  |   +1.31  426 |   +1.04  473 |   +9.66  804 |  San Jose St.
 285  Gavin Ward                =  +2.34      177  |   +1.12  523 |   +1.22  353 |  +10.61  739 |  William & Mary
 286  Jordan Butler             =  +2.34      110  |   +0.81  775 |   +1.53  212 |  +18.56  281 |  Furman
 287  Landen Joseph             =  +2.34      184  |   +0.84  743 |   +1.50  226 |  +11.44  682 |  Dayton
 288  Marcus Scurry             =  +2.34      114  |   +1.33  409 |   +1.01  486 |  +16.06  393 |  SFA
 289  Mike Nwoko                =  +2.33      189  |   +0.93  671 |   +1.40  260 |  +14.78  462 |  Xavier
 290  Kur Teng                  =  +2.32      105  |   +1.71  236 |   +0.61  858 |  +24.87  112 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  JJ Andrews                =  +2.32      141  |   +1.45  345 |   +0.87  612 |  +18.49  284 |  Arkansas
 292  Omari Witherspoon         =  +2.31      171  |   +0.19 1434 |   +2.12   65 |  +20.79  221 |  George Washington
 293  Jackson McAndrew          =  +2.31      162  |   +2.43   64 |   -0.13 1815 |  +15.10  444 |  Creighton
 294  Jack Stanton              =  +2.31      178  |   +1.04  577 |   +1.27  326 |   +8.50  887 |  Princeton
 295  Juslin Bodo Bodo          =  +2.30      122  |   +1.73  228 |   +0.57  914 |  +22.91  160 |  Baylor
 296  Juan Fernández            =  +2.30      167  |   +1.33  407 |   +0.97  522 |  +18.40  289 |  South Carolina
 297  Keitenn Bristow           =  +2.30      146  |   +1.04  571 |   +1.26  334 |  +17.00  350 |  Alabama
 298  Arness Lawson             =  +2.30      167  |   +1.32  417 |   +0.98  512 |  +13.97  517 |  Duquesne
 299  Isaac Carr                =  +2.30      207  |   +0.97  639 |   +1.33  289 |  +14.20  500 |  Wake Forest
 300  Maxim Klitschko           =  +2.29       99  |   +0.76  814 |   +1.53  211 |  +18.50  283 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Darin Smith, Jr.          =  +2.29      134  |   +2.40   70 |   -0.10 1783 |  +19.66  247 |  Rutgers
 302  Kash Polk                 =  +2.29      132  |   +1.51  313 |   +0.78  699 |   +8.14  911 |  Jacksonville St.
 303  Seydou Traore             =  +2.28      129  |   +1.11  529 |   +1.17  377 |  +16.95  354 |  West Virginia
 304  Reed Bailey               =  +2.28      100  |   +0.65  926 |   +1.64  173 |  +25.96   92 |  St. John's (NY)
 305  Austin Herro              =  +2.27      154  |   +1.58  277 |   +0.69  777 |   +8.92  863 |  St. Thomas (MN)
 306  Matt Mayock               =  +2.27      200  |   +1.67  246 |   +0.60  874 |   +9.18  838 |  American
 307  Leroy Blyden Jr.          =  +2.26      230  |   +0.94  660 |   +1.32  300 |  +15.76  411 |  Kansas
 308  Jace Whiting              =  +2.25      156  |   +1.50  321 |   +0.76  724 |  +18.08  305 |  UTEP
 309  Jackson Keith             =  +2.25      175  |   +1.03  588 |   +1.22  356 |  +16.95  353 |  Davidson
 310  Josiah Moseley            =  +2.25      130  |   -0.48 2201 |   +2.73   12 |  +24.85  114 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Narcisse Ngoy             =  +2.25      105  |   +0.18 1450 |   +2.07   72 |  +19.78  243 |  Auburn
 312  Thomas Dowd               =  +2.25      180  |   +0.56  997 |   +1.69  157 |  +13.30  562 |  Auburn
 313  Ian Platteeuw             =  +2.25      194  |   +0.73  848 |   +1.52  217 |  +16.06  395 |  Davidson
 314  Azavier Robinson          =  +2.25      154  |   +2.61   49 |   -0.36 2116 |  +24.46  119 |  UCLA
 315  Peyton Law                =  +2.25      195  |   +0.92  675 |   +1.32  294 |   +9.05  848 |  South Alabama
 316  Ilias Kamardine           =  +2.24      200  |   -0.44 2156 |   +2.68   16 |  +19.42  257 |  Ole Miss
 317  Sananda Fru               =  +2.24      192  |   -0.44 2167 |   +2.68   15 |  +14.45  485 |  Marquette
 318  Joshua Dent               =  +2.24      278  |   +2.25   94 |   -0.01 1641 |  +13.36  557 |  Saint Mary's (CA)
 319  Nikos Chitikoudis         =  +2.24      131  |   -0.03 1686 |   +2.27   42 |  +17.47  326 |  Xavier
 320  Oziyah Sellers            =  +2.23      236  |   +0.85  737 |   +1.38  272 |  +14.50  480 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Acaden Lewis              =  +2.23      299  |   +0.63  938 |   +1.60  189 |  +20.05  235 |  Miami (FL)
 322  Jarin Stevenson           =  +2.22      168  |   +0.49 1066 |   +1.73  146 |  +14.05  510 |  North Carolina
 323  Stas Sivka                =  +2.22      128  |   +1.24  462 |   +0.98  516 |  +14.07  507 |  William & Mary
 324  Jerrin Samuel             =  +2.22       77  |   +0.89  697 |   +1.32  295 |  +23.41  148 |  Furman
 325  Brock Harding             =  +2.22      282  |   +1.61  268 |   +0.60  867 |  +12.80  585 |  TCU
 326  Tyler Betsey              =  +2.22      227  |   +2.10  118 |   +0.12 1474 |  +14.62  473 |  BYU
 327  Roko Prkačin              =  +2.22      207  |   +1.53  301 |   +0.69  786 |  +13.67  537 |  Penn St.
 328  Christian Gurdak          =  +2.21      172  |   +1.90  172 |   +0.31 1235 |  +15.90  402 |  Rutgers
 329  Domen Petrovic            =  +2.21       73  |   +0.34 1262 |   +1.87  110 |  +25.58   94 |  Florida
 330  Tru Washington            =  +2.21      239  |   +0.24 1368 |   +1.96   94 |  +11.68  663 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  ZZ Clark                  =  +2.21      159  |   +1.02  597 |   +1.19  364 |  +10.76  725 |  William & Mary
 332  Nathan De Sousa           =  +2.21      108  |   +2.30   86 |   -0.09 1761 |  +18.23  294 |  Gonzaga
 333  Nordin Kapic              =  +2.20      197  |   +1.05  565 |   +1.15  390 |   +3.73 1254 |  Campbell
 334  George Kimble III         =  +2.20      127  |   +1.05  570 |   +1.16  385 |  +16.48  379 |  Auburn
 335  Jason Schofield           =  +2.19      170  |   +1.50  324 |   +0.69  774 |  +11.04  705 |  Loyola Chicago
 336  Baba Oladotun             =  +2.19      128  |   +0.78  805 |   +1.40  261 |  +15.02  447 |  Maryland
 337  Myles Colvin              =  +2.19      157  |   +1.33  404 |   +0.85  630 |  +17.44  329 |  Cincinnati
 338  Nolan Adekunle            =  +2.18      200  |   +1.47  340 |   +0.72  754 |  +22.35  176 |  Virginia
 339  Qayden Samuels            =  +2.18      157  |   +2.08  124 |   +0.10 1488 |  +16.22  388 |  Alabama
 340  Ege Demir                 =  +2.18      131  |   +1.18  495 |   +1.00  494 |  +15.49  420 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Marcus Spears Jr.         =  +2.16      175  |   +0.87  728 |   +1.29  314 |  +23.95  128 |  Texas
 342  Antwane Daniels           =  +2.15      103  |   +0.21 1410 |   +1.94  100 |  +15.40  428 |  Kennesaw St.
 343  Chase Thompson            =  +2.15      212  |   +1.38  378 |   +0.77  709 |  +10.25  768 |  Clemson
 344  Aaron McGee               =  +2.15      189  |   +1.38  382 |   +0.77  705 |  +12.27  624 |  Arkansas St.
 345  Colin Porter              =  +2.15       97  |   +1.52  308 |   +0.63  836 |  +18.84  276 |  Marquette
 346  Maper Maker               =  +2.15       69  |   +2.18  103 |   -0.03 1680 |  +30.53   36 |  Arkansas
 347  Davante Hackett           =  +2.15      129  |   +1.02  593 |   +1.12  413 |  +17.81  320 |  Tennessee Tech
 348  Josiah Lake II            =  +2.14      269  |   +1.33  405 |   +0.81  672 |  +18.18  300 |  Oregon St.
 349  Isaiah West               =  +2.14      130  |   +0.46 1105 |   +1.68  158 |  +12.04  636 |  Belmont
 350  Cavin Holden              =  +2.14      205  |   +1.77  212 |   +0.37 1152 |   +4.78 1157 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Abass Bodija              =  +2.14      191  |   +0.01 1638 |   +2.13   59 |  +10.67  730 |  Fordham
 352  Mike McNair, Jr.          =  +2.12      184  |   +1.87  177 |   +0.25 1307 |  +10.52  751 |  Maryland
 353  Isaac Garrett             =  +2.12      205  |   +1.77  209 |   +0.35 1181 |  +14.87  457 |  High Point
 354  Sharron Young             =  +2.12      198  |   +0.84  750 |   +1.28  317 |   +2.99 1299 |  Western Ky.
 355  Robert Miller III         =  +2.12      144  |   +1.29  439 |   +0.83  654 |  +23.12  156 |  Miami (FL)
 356  Kaden Gumbs               =  +2.11      183  |   +1.28  440 |   +0.82  661 |  +22.85  162 |  Texas St.
 357  Ousmane Ndiaye            =  +2.11      124  |   +1.78  207 |   +0.33 1213 |  +12.89  582 |  Kentucky
 358  Jake Wilkins              =  +2.11      161  |   +1.49  329 |   +0.62  855 |  +14.09  506 |  California
 359  Mark Morano               =  +2.10      121  |   +0.42 1148 |   +1.68  161 |  +22.82  163 |  Syracuse
 360  Jayden Leverett           =  +2.09       69  |   +1.04  583 |   +1.06  459 |  +35.17   12 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Drew Fielder              =  +2.09      164  |   +2.13  108 |   -0.05 1692 |  +15.44  425 |  Alabama
 362  Jonah Hinton              =  +2.09      201  |   +1.32  412 |   +0.76  716 |  +18.90  273 |  Rhode Island
 363  Tristan Reed              =  +2.09      134  |   +1.54  295 |   +0.55  945 |  +13.76  531 |  Mississippi St.
 364  Andrew Phillips           =  +2.08      120  |   +1.63  260 |   +0.45 1055 |  +23.81  136 |  George Washington
 365  Lefteris Liotopoulos      =  +2.08      129  |   +1.04  585 |   +1.05  467 |  +22.31  177 |  St. John's (NY)
 366  Jahmere Tripp             =  +2.08      181  |   +1.81  195 |   +0.28 1284 |  +19.26  265 |  Rhode Island
 367  Kameron Taylor            =  +2.08      223  |   +1.87  178 |   +0.21 1363 |  +20.93  215 |  Florida St.
 368  Tyler Bike                =  +2.07      248  |   -0.22 1906 |   +2.29   37 |   +5.66 1086 |  New Hampshire
 369  Amani Hansberry           =  +2.07      208  |   +2.64   44 |   -0.57 2346 |  +16.63  369 |  Virginia Tech
 370  Noah Barnett              =  +2.07      211  |   +2.30   85 |   -0.23 1953 |   +4.77 1160 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Jalen Stokes              =  +2.07      201  |   +1.00  608 |   +1.06  456 |   +9.20  833 |  UC Davis
 372  Xzayvier Brown            =  +2.06      182  |   +1.27  445 |   +0.79  689 |  +12.35  618 |  Oklahoma
 373  Arafan Diane              =  +2.06      112  |   +0.65  920 |   +1.41  259 |  +28.74   54 |  Houston
 374  Reid Cason                =  +2.06      108  |   +0.68  886 |   +1.38  271 |  +21.45  200 |  UTEP
 375  Jacob Lanier              =  +2.06      100  |   +1.12  525 |   +0.94  543 |  +27.60   67 |  Nebraska
 376  Rihards Vavers            =  +2.06      248  |   +1.98  147 |   +0.08 1523 |   +6.93  991 |  Memphis
 377  Enel St. Bernard          =  +2.05      175  |   +0.98  627 |   +1.07  452 |   +0.50 1523 |  Sam Houston
 378  Nick Dorn                 =  +2.04      175  |   +0.79  796 |   +1.25  342 |  +22.11  183 |  Miami (FL)
 379  Joel Foxwell              =  +2.04      263  |   +1.19  493 |   +0.85  633 |  +14.70  469 |  Arizona St.
 380  Patton Pinkins            =  +2.04      175  |   +0.55 1008 |   +1.49  231 |  +21.90  187 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Layne Taylor              =  +2.04      286  |   +1.12  519 |   +0.92  572 |   +6.44 1026 |  Arkansas St.
 382  Terry Copeland Jr.        =  +2.03      124  |   +0.41 1162 |   +1.62  183 |  +17.37  330 |  Seton Hall
 383  Blake Harper              =  +2.03      222  |   +1.30  429 |   +0.73  744 |   +7.86  934 |  VCU
 384  Dillan Shaw               =  +2.02      273  |   +1.40  371 |   +0.63  840 |  +14.35  490 |  Arizona St.
 385  Trey Green                =  +2.02      244  |   +1.89  175 |   +0.13 1452 |   +6.67 1006 |  Saint Louis
 386  Mekhi Wallace             =  +2.02       74  |   +1.04  582 |   +0.98  507 |   +5.27 1115 |  A&M-Corpus Christi
 387  Jaxon Prunty              =  +2.02      108  |   +1.21  479 |   +0.81  671 |   +8.64  881 |  Western Caro.
 388  Darius Bivins             =  +2.02      212  |   +1.66  250 |   +0.36 1168 |  +14.37  487 |  Saint Mary's (CA)
 389  Chris Tadjo               =  +2.01      164  |   +0.53 1026 |   +1.48  237 |  +13.91  522 |  Santa Clara
 390  Christian Bliss           =  +2.01      167  |   +0.45 1110 |   +1.56  200 |  +15.08  445 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Mading Kuany              =  +2.01       82  |   +0.82  763 |   +1.18  365 |  +20.83  217 |  Georgia
 392  KJ Lewis                  =  +2.00      175  |   +1.45  344 |   +0.55  937 |  +21.46  199 |  Southern California
 393  Denzel Aberdeen           =  +2.00      213  |   +1.98  148 |   +0.02 1610 |  +12.16  630 |  Florida
 394  Jordan Frison             =  +2.00      201  |   +1.78  205 |   +0.22 1356 |  +13.30  563 |  Wichita St.
 395  Latrell Allmond           =  +2.00      118  |   +0.71  862 |   +1.28  318 |  +23.08  158 |  Oklahoma St.
 396  Caden Wilkins             =  +1.99      169  |   +1.79  202 |   +0.21 1365 |   +9.04  849 |  St. Thomas (MN)
 397  Jahari Long               =  +1.99      233  |   +0.27 1339 |   +1.73  148 |  +12.54  605 |  Wichita St.
 398  Niccolo Moretti           =  +1.99      137  |   +1.37  389 |   +0.63  841 |  +15.79  410 |  Lamar University
 399  BJ Plummer                =  +1.99      163  |   +0.24 1372 |   +1.75  141 |   +0.24 1547 |  North Florida
 400  Divine Ugochukwu          =  +1.99      171  |   +0.33 1269 |   +1.66  167 |  +23.94  130 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Shaun Arnold              =  +1.99      131  |   +0.19 1440 |   +1.80  130 |  +15.16  441 |  Tennessee Tech
 402  Quel'Ron House            =  +1.98      150  |   +1.51  314 |   +0.48 1023 |  +22.43  174 |  Texas St.
 403  Joe Sterling              =  +1.98      114  |   +1.48  333 |   +0.50  996 |  +27.11   75 |  Texas
 404  Kolby King                =  +1.98      124  |   +1.08  545 |   +0.89  597 |  +15.46  423 |  Auburn
 405  Sebastian Rancik          =  +1.98      236  |   +2.10  116 |   -0.13 1820 |  +20.76  222 |  Florida St.
 406  Dylan Darling             =  +1.97      210  |   +0.07 1564 |   +1.90  108 |  +18.23  295 |  Grand Canyon
 407  Promis N'Landu            =  +1.97      126  |   +0.35 1235 |   +1.61  184 |  +24.43  120 |  George Washington
 408  Riley Allenspach          =  +1.96       94  |   +1.77  211 |   +0.20 1379 |  +22.38  175 |  Cincinnati
 409  Nick Janowski             =  +1.96      235  |   +0.60  969 |   +1.37  277 |  +13.81  527 |  Davidson
 410  Parker Gerrits            =  +1.96      166  |   +0.58  986 |   +1.39  269 |  +16.55  375 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Xaivian Lee               =  +1.96      167  |   -0.33 2033 |   +2.30   35 |  +14.15  502 |  Gonzaga
 412  Arden Conyers             =  +1.96      117  |   +0.71  863 |   +1.25  339 |  +15.91  400 |  Charlotte
 413  Christian Hammond         =  +1.96      196  |   +1.68  245 |   +0.28 1272 |  +19.10  269 |  NC State
 414  Jahari Williamson         =  +1.95      180  |   +1.39  373 |   +0.56  921 |   +7.58  953 |  Pepperdine
 415  Joaquim Boumtje Boumtje   =  +1.95      176  |   +0.34 1255 |   +1.61  185 |  +14.26  495 |  Duke
 416  Peyton McCollum           =  +1.94      102  |   +1.53  297 |   +0.41 1095 |  +27.90   63 |  Iowa
 417  Khaden Bennett            =  +1.94      200  |   +1.25  457 |   +0.69  780 |  +15.33  435 |  Wyoming
 418  Emmanuel Kanga            =  +1.94      166  |   +0.43 1132 |   +1.51  220 |  +20.31  229 |  George Mason
 419  Patrick Wessler           =  +1.94      218  |   +2.04  134 |   -0.10 1780 |  +10.58  744 |  UNCW
 420  Christian Jeffrey         =  +1.94      165  |   -0.11 1776 |   +2.05   77 |  +10.51  752 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Brandon Benjamin          =  +1.93      146  |   +0.32 1283 |   +1.62  181 |  +20.31  230 |  Boston College
 422  Zach Philipkoski          =  +1.93      215  |   +1.53  303 |   +0.40 1110 |  +15.74  413 |  St. Bonaventure
 423  PJ Haggerty               =  +1.93      254  |   +0.31 1301 |   +1.62  177 |  +13.52  548 |  Texas A&M
 424  Latrell Davis             =  +1.92      237  |   +2.04  135 |   -0.12 1803 |  +10.99  707 |  San Diego St.
 425  Billy Richmond III        =  +1.92      213  |   +1.08  547 |   +0.84  648 |  +12.82  584 |  Arkansas
 426  Marcus Kell               =  +1.91      179  |   +1.35  398 |   +0.56  916 |  +12.15  631 |  Furman
 427  Brett Decker Jr.          =  +1.91      194  |   +1.50  315 |   +0.41 1104 |  +17.26  338 |  Baylor
 428  Jaylen Harrell            =  +1.91      210  |   +2.25   93 |   -0.34 2090 |   +4.25 1206 |  Washington St.
 429  Braden Pierce             =  +1.90      137  |   +0.22 1401 |   +1.68  159 |  +13.76  528 |  Col. of Charleston
 430  Mackenzie Mgbako          =  +1.90      225  |   +0.63  941 |   +1.27  325 |  +15.47  422 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Braeden Shrewsberry       =  +1.90      251  |   +2.61   51 |   -0.71 2499 |  +14.50  482 |  Notre Dame
 432  Cord Stansberry           =  +1.89       66  |   +1.31  423 |   +0.58  892 |  +34.13   17 |  Missouri
 433  Shane Pendergrass         =  +1.89      120  |   +1.00  612 |   +0.90  587 |  +21.69  192 |  George Mason
 434  Shon Abaev                =  +1.89      190  |   +0.96  644 |   +0.93  553 |  +21.97  186 |  Florida St.
 435  Mekhi Mason               =  +1.89      265  |   +1.45  347 |   +0.44 1064 |   +9.19  837 |  San Jose St.
 436  Tim Ibukunoluwa           =  +1.89      288  |   +1.76  216 |   +0.13 1456 |   +5.03 1139 |  Siena
 437  Aziz Olajuwon             =  +1.89      209  |   +1.36  392 |   +0.53  962 |  +11.50  672 |  Stanford
 438  Adrian Wooley             =  +1.89      238  |   +2.12  110 |   -0.23 1955 |  +12.01  638 |  Louisville
 439  Kamrin Oriol              =  +1.89      114  |   +1.45  350 |   +0.44 1066 |  +14.37  486 |  Akron
 440  Donovan Atwell            =  +1.89      204  |   +0.14 1485 |   +1.75  144 |  +15.49  421 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Logan Carey               =  +1.89      126  |   +1.10  541 |   +0.79  691 |  +13.81  526 |  Saint Joseph's
 442  Yanis Bamba               =  +1.89      142  |   -0.35 2053 |   +2.24   45 |   +4.07 1224 |  Maine
 443  Elisee Assui              =  +1.88      153  |   +0.97  637 |   +0.91  576 |  +21.73  190 |  Florida St.
 444  Miro Little               =  +1.88      112  |   +0.76  820 |   +1.12  416 |  +21.09  207 |  UC Santa Barbara
 445  Beckett Currie            =  +1.88      247  |   +1.14  509 |   +0.74  736 |   +3.03 1293 |  Lafayette
 446  Trevan Leonhardt          =  +1.87      133  |   +2.11  115 |   -0.23 1957 |  +24.92  111 |  Nebraska
 447  Chadlyn Traylor           =  +1.87      170  |   +1.26  451 |   +0.61  861 |  +15.71  414 |  Wright St.
 448  Samis Calderon            =  +1.87      192  |   +0.71  868 |   +1.16  381 |  +13.34  560 |  Butler
 449  Jake Fiegen               =  +1.87      254  |   -0.07 1730 |   +1.94   99 |  +10.87  717 |  Villanova
 450  Preston Squire            =  +1.87      170  |   +0.90  690 |   +0.97  523 |   +8.73  874 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Renars Sondors            =  +1.87      107  |   +1.96  156 |   -0.09 1769 |  +18.05  307 |  Wyoming
 452  Kristian Payne            =  +1.86       77  |   +0.95  654 |   +0.92  574 |  +15.81  407 |  CSU Bakersfield
 453  Ronnie Harrison           =  +1.86      156  |   +0.74  844 |   +1.12  414 |   +6.75 1000 |  Washington St.
 454  Tyler Boston              =  +1.86      235  |   -0.10 1752 |   +1.95   96 |  +11.41  685 |  Seattle U
 455  Braeden Carrington        =  +1.85      191  |   +0.93  666 |   +0.92  567 |  +14.64  470 |  Wisconsin
 456  Rodney Brown Jr.          =  +1.85      122  |   +0.82  764 |   +1.03  476 |  +12.76  587 |  Seton Hall
 457  Jason Jakstys             =  +1.85       75  |   +1.54  293 |   +0.31 1239 |  +35.52   11 |  Illinois
 458  Pharaoh Compton           =  +1.85       98  |   +1.80  200 |   +0.06 1549 |  +15.81  406 |  Oregon
 459  Brooks Bahr               =  +1.85      123  |   +1.08  549 |   +0.77  704 |  +17.85  318 |  BYU
 460  Tylik Weeks               =  +1.85      252  |   +1.00  610 |   +0.85  635 |   +6.38 1032 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Brigham Rogers            =  +1.84      215  |   -0.13 1793 |   +1.97   92 |  +19.02  271 |  Murray St.
 462  Carmelo Pacheco           =  +1.84      159  |   +2.50   62 |   -0.66 2431 |   +7.66  948 |  UCF
 463  Zvonimir Ivisic           =  +1.84      111  |   +0.31 1293 |   +1.53  209 |  +26.58   81 |  Illinois
 464  Jan Vide                  =  +1.84       81  |   +0.72  856 |   +1.12  419 |  +26.04   91 |  Virginia
 465  Efrem Johnson             =  +1.84      116  |   +2.06  131 |   -0.22 1941 |  +19.74  244 |  Virginia Tech
 466  Isaiah Elohim             =  +1.83      157  |   +1.63  262 |   +0.20 1372 |  +18.26  293 |  Virginia Tech
 467  Seven Spurlock            =  +1.83       80  |   +1.48  334 |   +0.36 1171 |  +18.08  306 |  Oregon
 468  Blake Ellwein             =  +1.83       75  |   +0.89  699 |   +0.94  549 |  +17.36  332 |  South Dakota St.
 469  Gabriel Pozzato           =  +1.83      135  |   +1.24  464 |   +0.59  885 |  +17.04  346 |  Xavier
 470  Jakub Nečas               =  +1.82      175  |   +1.37  386 |   +0.45 1053 |  +18.41  288 |  South Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Matthew Willenborg        =  +1.82      147  |   +1.50  317 |   +0.32 1226 |   +8.64  882 |  Cal St. Fullerton
 472  Justin Ray                =  +1.82      198  |   +2.08  122 |   -0.26 1998 |  +13.46  549 |  Wake Forest
 473  Sam Alexis                =  +1.82      136  |   +0.44 1127 |   +1.38  274 |  +20.98  214 |  Indiana
 474  Josh Scovens              =  +1.81      253  |   +0.79  800 |   +1.03  479 |  +12.96  577 |  Davidson
 475  Blue Cain                 =  +1.81      246  |   +1.41  365 |   +0.40 1113 |  +10.57  745 |  Georgia
 476  Caleb Steger              =  +1.80       62  |   +1.11  526 |   +0.69  785 |  +30.50   37 |  Texas St.
 477  KJ Younger                =  +1.80      127  |   +0.45 1111 |   +1.35  283 |  +22.75  164 |  Texas St.
 478  Hudson Greer              =  +1.79      174  |   +0.22 1398 |   +1.57  197 |  +10.78  721 |  Creighton
 479  Dominick Stewart          =  +1.78      235  |   +1.41  363 |   +0.37 1149 |   +7.32  967 |  Richmond
 480  K.J. Windham              =  +1.78      199  |   +1.37  387 |   +0.42 1089 |  +11.00  706 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Christian Brown           =  +1.78       59  |   +0.65  925 |   +1.13  409 |  +33.78   21 |  Ole Miss
 482  Ilija Milijasevic         =  +1.78      183  |   +0.81  772 |   +0.96  526 |  +12.75  588 |  Wright St.
 483  Aiden Sherrell            =  +1.78      204  |   +1.32  413 |   +0.46 1049 |  +21.77  188 |  Indiana
 484  Zayden High               =  +1.78      208  |   +0.82  765 |   +0.96  534 |  +13.60  542 |  South Fla.
 485  Connor Igoe               =  +1.77      205  |   -0.03 1684 |   +1.80  128 |  +13.45  550 |  Columbia
 486  Augustinas Kiudulas       =  +1.77      126  |   -0.35 2050 |   +2.12   62 |  +13.61  541 |  Western Mich.
 487  Gicarri Harris            =  +1.77      178  |   +1.36  393 |   +0.42 1093 |  +12.11  634 |  Purdue
 488  Ryan Jackson, Jr.         =  +1.77       81  |   +0.88  710 |   +0.89  596 |  +21.33  205 |  UTEP
 489  Elijah Jones              =  +1.77      164  |   +0.58  978 |   +1.18  367 |  +19.56  253 |  George Mason
 490  Fedor Zugic               =  +1.76      212  |   +0.62  947 |   +1.14  399 |  +10.62  738 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Luigi Suigo               =  +1.76      177  |   +0.43 1142 |   +1.34  287 |  +10.61  742 |  Villanova
 492  Cooper Bowser             =  +1.76      178  |   -0.11 1769 |   +1.87  111 |  +14.83  460 |  Arkansas
 493  Xavier Edmonds            =  +1.76      209  |   +0.76  816 |   +1.00  496 |  +13.54  544 |  TCU
 494  Darren Buchanan Jr.       =  +1.76      173  |   +1.43  355 |   +0.32 1217 |  +14.55  476 |  Rutgers
 495  Pavle Nikolic             =  +1.76      102  |   -0.35 2055 |   +2.11   67 |  +19.35  260 |  Murray St.
 496  Leonardo Marangon         =  +1.76      123  |   +0.78  806 |   +0.97  519 |  +12.77  586 |  Providence
 497  Brayden Fagbemi           =  +1.75       97  |   +0.31 1289 |   +1.44  249 |  +16.59  372 |  UC Davis
 498  Noah Taitz                =  +1.75      133  |   +0.77  809 |   +0.98  514 |   +1.19 1466 |  Lindenwood
 499  DeWayne Brown II          =  +1.75      210  |   -0.23 1913 |   +1.97   91 |  +12.18  629 |  Tennessee
 500  David Douglas Jr.         =  +1.74      224  |   +2.31   83 |   -0.57 2344 |   +4.34 1196 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Khoi Thurmon              =  +1.74      113  |   +0.36 1228 |   +1.38  273 |  +11.98  644 |  Old Dominion
 502  Colben Landrew            =  +1.74      185  |   +0.90  687 |   +0.83  651 |  +14.77  463 |  UConn
 503  Drew Cooper               =  +1.73      110  |   +1.29  431 |   +0.44 1069 |   +2.64 1329 |  Southeast Mo. St.
 504  Tyler Johnson             =  +1.73      169  |   +0.80  794 |   +0.93  551 |  +16.84  361 |  Virginia Tech
 505  Darrion Williams          =  +1.73      200  |   +0.97  641 |   +0.77  713 |  +15.26  438 |  Texas Tech
 506  Khadim Mboup              =  +1.73      141  |   +0.41 1172 |   +1.33  292 |  +16.30  385 |  BYU
 507  Drayton Jones             =  +1.73      180  |   +1.20  481 |   +0.53  965 |  +16.06  394 |  Butler
 508  Cole Franklin             =  +1.73      162  |   +0.83  756 |   +0.90  586 |   +7.23  971 |  North Texas
 509  Matas Deniusas            =  +1.72      163  |   +1.17  499 |   +0.56  928 |  +19.19  267 |  Rhode Island
 510  Jonathan Barton           =  +1.72      165  |   -0.68 2402 |   +2.40   29 |  +10.53  749 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Dylan Grant               =  +1.72      132  |   -0.14 1805 |   +1.86  114 |  +13.28  566 |  Charlotte
 512  Tavari Johnson            =  +1.72      197  |   +1.32  416 |   +0.40 1121 |   +9.72  797 |  Col. of Charleston
 513  Benjamin Schuch           =  +1.72       70  |   +1.42  362 |   +0.30 1257 |  +28.04   61 |  New Mexico
 514  Franck Kepnang            =  +1.71       76  |   -0.12 1790 |   +1.84  122 |  +15.36  431 |  Kentucky
 515  Viljami Vartiainen        =  +1.71       59  |   +1.62  263 |   +0.08 1511 |  +29.60   46 |  UC Santa Barbara
 516  Jordy Barnes              =  +1.71      197  |   +0.97  638 |   +0.74  737 |   +5.97 1064 |  Utah Valley
 517  Austin Swartz             =  +1.70      259  |   +0.58  982 |   +1.12  417 |   +7.85  935 |  Creighton
 518  Nehemiah Pollard          =  +1.70       65  |   +0.91  682 |   +0.79  692 |  +10.90  713 |  Portland St.
 519  Martin Kheil              =  +1.70      115  |   +0.08 1558 |   +1.62  182 |   +9.67  801 |  Iona
 520  Kayden Mingo              =  +1.70      221  |   +0.76  818 |   +0.93  552 |  +11.99  640 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Trent Mosquera            =  +1.69      190  |   +1.14  508 |   +0.55  936 |  +10.77  722 |  Tennessee Tech
 522  Tyshawn Archie            =  +1.69       90  |   +0.93  670 |   +0.76  717 |  +27.52   69 |  Texas A&M
 523  Rikus Schulte             =  +1.69      115  |   +0.84  752 |   +0.85  627 |  +14.71  467 |  Fordham
 524  Fred Payne                =  +1.68      186  |   +2.66   40 |   -0.98 2750 |  +10.39  761 |  Oregon
 525  Jaland Lowe               =  +1.68      282  |   +1.38  383 |   +0.30 1248 |  +10.61  741 |  Georgetown
 526  Brayden O'Connor          =  +1.68      238  |   -0.37 2077 |   +2.05   79 |  +16.57  373 |  George Mason
 527  Corey Stephenson          =  +1.68      175  |   -0.24 1932 |   +1.92  105 |  +18.84  275 |  Ole Miss
 528  Elyjah Freeman            =  +1.68      188  |   +1.43  359 |   +0.25 1314 |  +22.50  173 |  Texas
 529  Trent Egbiremolen         =  +1.68      293  |   +1.76  214 |   -0.08 1755 |   +4.21 1210 |  Siena
 530  Shane Kirker              =  +1.68      135  |   +1.50  320 |   +0.18 1404 |   +0.43 1530 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  C.J. Cox                  =  +1.68      223  |   +1.97  154 |   -0.29 2036 |  +10.37  762 |  Purdue
 532  Enzo Shahrvin             =  +1.67       58  |   +1.33  410 |   +0.34 1191 |  +23.64  140 |  Purdue
 533  Michael Mora              =  +1.67      158  |   +1.14  506 |   +0.53  963 |  +15.43  426 |  Wyoming
 534  Braden East               =  +1.67       99  |   +1.29  432 |   +0.38 1147 |  +25.17  103 |  Houston
 535  Bol Agu                   =  +1.67      151  |   +0.25 1365 |   +1.42  254 |   +1.84 1407 |  FDU
 536  Kevin Patton Jr.          =  +1.67      140  |   +1.35  395 |   +0.31 1236 |   -0.40 1605 |  Bethune-Cookman
 537  Chris Loofe               =  +1.67      168  |   +0.95  655 |   +0.72  752 |  +11.06  704 |  Tulsa
 538  Dallas Washington         =  +1.67       63  |   +0.52 1044 |   +1.15  394 |  +11.50  673 |  UC Riverside
 539  Miles Byrd                =  +1.67      243  |   +0.18 1447 |   +1.48  235 |   +8.73  875 |  Providence
 540  Chris Howell              =  +1.67      156  |   +1.26  453 |   +0.41 1103 |  +13.66  539 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Legend Smiley             =  +1.66      245  |   +2.19  101 |   -0.53 2305 |  +17.88  316 |  Oregon St.
 542  Jasen Green               =  +1.66      155  |   +1.29  434 |   +0.37 1156 |   +8.94  861 |  Creighton
 543  Anthony Ponga             =  +1.66      151  |   +1.71  235 |   -0.06 1706 |   +6.63 1012 |  Cal St. Fullerton
 544  Eric Mahaffey             =  +1.65      145  |   +1.08  551 |   +0.58  899 |  +14.80  461 |  Cincinnati
 545  Kahmare Holmes            =  +1.65      110  |   +0.84  744 |   +0.81  673 |  +21.55  198 |  DePaul
 546  Kaspar Sepp               =  +1.65      141  |   +1.19  490 |   +0.46 1043 |   +8.29  903 |  Cornell
 547  Braden Hausen             =  +1.65      215  |   +0.34 1261 |   +1.31  306 |  +12.01  637 |  High Point
 548  Jaylen Lawal              =  +1.65      200  |   +0.66  910 |   +0.99  504 |   +9.58  812 |  Tulsa
 549  Chris Johnson             =  +1.64      208  |   +1.41  366 |   +0.24 1331 |  +18.19  299 |  Oregon St.
 550  Malique Ewin              =  +1.64      145  |   +1.59  274 |   +0.05 1563 |  +11.62  665 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Justin Pippen             =  +1.64      217  |   +1.96  155 |   -0.33 2078 |  +11.54  671 |  Ohio St.
 552  Fawaz "Tacko" Ifaola      =  +1.64      114  |   +1.85  182 |   -0.21 1927 |  +12.59  601 |  Fla. Atlantic
 553  Gerard O'Keefe            =  +1.63      205  |   +1.12  520 |   +0.51  988 |  +13.26  567 |  Columbia
 554  Jalen Reece               =  +1.62      119  |   +0.67  899 |   +0.95  541 |  +18.88  274 |  Texas A&M
 555  Tom Koppens               =  +1.61      178  |   +1.48  335 |   +0.14 1445 |   +7.09  983 |  CSU Bakersfield
 556  Jeremiah Jackson          =  +1.61      238  |   +1.39  374 |   +0.22 1348 |   +5.05 1138 |  Southern Ill.
 557  London Jemison            =  +1.61      145  |   +1.74  226 |   -0.13 1818 |  +16.82  362 |  Alabama
 558  Yonatan Levy              =  +1.60      163  |   +0.82  766 |   +0.78  695 |   +8.51  886 |  Chattanooga
 559  Alex Samodurov            =  +1.60       82  |   +0.35 1239 |   +1.24  345 |  +21.39  202 |  North Carolina
 560  Jalen Jackson             =  +1.59      256  |   +1.40  369 |   +0.20 1381 |  +12.92  580 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Zach Bleshoy              =  +1.59      188  |   +1.64  257 |   -0.05 1698 |   +8.31  900 |  Chattanooga
 562  Zaide Lowery              =  +1.59      109  |   -0.50 2227 |   +2.09   71 |  +11.43  683 |  Dayton
 563  Gabe Oldham               =  +1.58      153  |   +0.20 1426 |   +1.39  268 |   +4.74 1165 |  Drake
 564  Jahnathan Lamothe         =  +1.58      162  |   +0.07 1570 |   +1.52  216 |  +10.11  775 |  UNCW
 565  Kameron Foman             =  +1.58      198  |   +1.64  258 |   -0.06 1714 |   -2.61 1824 |  Chicago St.
 566  Lamine Niang              =  +1.58       58  |   +0.15 1476 |   +1.43  252 |  +15.96  398 |  CSUN
 567  Dylan Williamson          =  +1.58      201  |   +0.40 1176 |   +1.18  373 |  +17.10  343 |  Rhode Island
 568  Jalen Cox                 =  +1.57       93  |   +0.09 1548 |   +1.49  233 |  +27.00   78 |  Southern California
 569  Devin Royal               =  +1.57      244  |   +0.67  896 |   +0.90  584 |  +10.31  764 |  Villanova
 570  Eli Herbert               =  +1.57      227  |   +1.55  289 |   +0.02 1606 |   +4.55 1181 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Ben Defty                 =  +1.57      137  |   +0.57  989 |   +1.00  498 |  +19.94  237 |  Arizona St.
 572  Elijah Crawford           =  +1.57      227  |   +0.69  880 |   +0.88  606 |  +10.18  771 |  Villanova
 573  Darrel Yepdo              =  +1.57      162  |   +1.34  400 |   +0.22 1347 |   +4.12 1217 |  Vermont
 574  Dominick Nelson           =  +1.57      196  |   +1.25  459 |   +0.32 1230 |   +5.22 1123 |  Utah Valley
 575  Alex Wilkins              =  +1.56      185  |   +1.29  436 |   +0.27 1289 |   +7.08  985 |  Kentucky
 576  Jevon Porter              =  +1.56      229  |   +1.99  146 |   -0.43 2195 |   +8.50  888 |  LMU (CA)
 577  Hayden Tibbits            =  +1.56      306  |   +1.34  402 |   +0.22 1357 |   +4.76 1162 |  St. Thomas (MN)
 578  Bryce Slay                =  +1.56      259  |   +0.71  861 |   +0.84  642 |   +8.96  858 |  Marshall
 579  Malick Kordel             =  +1.55      112  |   +0.35 1245 |   +1.20  358 |  +19.62  249 |  Minnesota
 580  Gustav Winther            =  +1.55      136  |   +1.39  377 |   +0.16 1420 |   +4.35 1194 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Zacch Wiggins             =  +1.55      219  |   +0.97  635 |   +0.58  902 |   +7.35  962 |  Old Dominion
 582  Jacob Bascom              =  +1.55       80  |   +0.05 1583 |   +1.49  228 |  +10.50  753 |  Central Mich.
 583  Uriyah Rojas              =  +1.54      157  |   +1.45  348 |   +0.10 1496 |  +14.49  483 |  Wyoming
 584  Adam Olsen                =  +1.54      172  |   +0.61  954 |   +0.92  568 |  +10.71  728 |  Auburn
 585  Bradley Floyd             =  +1.54       86  |   -0.59 2313 |   +2.13   61 |   +6.58 1017 |  Austin Peay
 586  Bubu Benjamin             =  +1.53      166  |   +0.87  717 |   +0.65  805 |   +8.93  862 |  Old Dominion
 587  Chris Davis Jr            =  +1.53      258  |   +1.49  330 |   +0.04 1582 |   +9.56  813 |  South Fla.
 588  Benjamin Ahmed            =  +1.52       89  |   +0.91  681 |   +0.61  864 |  +23.51  146 |  Oklahoma St.
 589  Darnell Lloyd IV          =  +1.52      105  |   -0.46 2189 |   +1.99   88 |  +10.89  714 |  Boston U.
 590  Tanner Toolson            =  +1.52      222  |   +2.20   99 |   -0.68 2452 |  +13.53  547 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Curtis Givens III         =  +1.52       93  |   +0.35 1244 |   +1.17  379 |  +17.35  333 |  Ohio St.
 592  Michael Marcus Jr.        =  +1.52       67  |   +0.60  965 |   +0.92  575 |  +26.30   85 |  George Mason
 593  Corneilous Williams       =  +1.52      119  |   +2.59   54 |   -1.07 2818 |   +9.47  816 |  Memphis
 594  Ben Kopetzki              =  +1.51      252  |   +0.62  950 |   +0.90  590 |   +3.73 1255 |  App State
 595  A'lahn Sumler             =  +1.51      250  |   +1.13  513 |   +0.39 1134 |  +14.35  489 |  Pittsburgh
 596  Izan Almansa              =  +1.51      155  |   +0.58  980 |   +0.93  564 |   +9.85  788 |  Gonzaga
 597  Ismaila Diagne            =  +1.51      165  |   +1.14  510 |   +0.37 1153 |   +8.53  885 |  San Francisco
 598  Tayshawn Comer            =  +1.51      190  |   -0.36 2061 |   +1.87  113 |  +10.98  709 |  Washington
 599  CJ O'Hara                 =  +1.51      206  |   +0.55 1006 |   +0.96  532 |  +11.30  691 |  Wright St.
 600  London Praytor            =  +1.51      101  |   +0.25 1367 |   +1.26  330 |   +7.92  928 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  D.J. Wagner               =  +1.51      219  |   +1.13  512 |   +0.38 1145 |   +6.34 1036 |  Maryland
 602  Tunde Vahlberg Fasasi     =  +1.50      182  |   +0.93  673 |   +0.58  901 |  +13.29  564 |  New Mexico
 603  Justin Neely              =  +1.50      134  |   +1.68  243 |   -0.18 1887 |   +7.91  929 |  Colorado
 604  Talis Soulhac             =  +1.50      187  |   +0.37 1216 |   +1.13  410 |  +17.37  331 |  Murray St.
 605  Jaxon Johnson             =  +1.50       94  |   +0.39 1188 |   +1.11  424 |  +11.55  667 |  Utah
 606  Felix Kossaras            =  +1.49      141  |   -0.10 1758 |   +1.59  192 |  +21.68  193 |  George Washington
 607  Arminas Vilkas            =  +1.49      138  |   +1.54  291 |   -0.05 1704 |   +8.96  859 |  UT Martin
 608  Brady Dunlap              =  +1.49      138  |   +0.31 1304 |   +1.18  366 |  +13.34  558 |  Georgia
 609  CJ Shaw                   =  +1.49      130  |   +0.54 1015 |   +0.95  539 |  +18.32  291 |  UC Santa Barbara
 610  Dusty Stromer             =  +1.49      222  |   +1.00  614 |   +0.49 1003 |  +11.24  695 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Gallagher Placide         =  +1.49      163  |   +0.26 1351 |   +1.23  349 |  +14.92  453 |  Wake Forest
 612  AJ Bates                  =  +1.49      102  |   +0.10 1524 |   +1.38  270 |  +23.20  154 |  Utah St.
 613  Ian Jackson               =  +1.48      219  |   +1.20  483 |   +0.28 1278 |  +16.03  396 |  St. John's (NY)
 614  Salim London              =  +1.47      215  |   +0.74  842 |   +0.74  740 |   +6.34 1037 |  UAB
 615  Gavin Sykes               =  +1.47      195  |   +0.41 1165 |   +1.06  457 |  +11.70  659 |  TCU
 616  Parker Robinson           =  +1.47       89  |   +0.59  974 |   +0.88  605 |  +25.62   93 |  Oklahoma St.
 617  Ilia Ermakov              =  +1.47      212  |   +1.28  444 |   +0.19 1390 |  +13.94  520 |  St. Bonaventure
 618  Lino Mark                 =  +1.47      193  |   +1.81  192 |   -0.35 2106 |  +12.42  611 |  Rutgers
 619  Kamai Samuels             =  +1.46      173  |   +1.37  388 |   +0.10 1492 |  +11.13  700 |  Tennessee Tech
 620  Andrea Holden             =  +1.46      181  |   +0.34 1253 |   +1.12  418 |  +12.26  626 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Amarion Dickerson         =  +1.46      142  |   +1.64  255 |   -0.18 1886 |  +16.86  358 |  Grand Canyon
 622  Martin Kalu               =  +1.46      142  |   +1.12  521 |   +0.34 1190 |   +9.60  810 |  Col. of Charleston
 623  Owen Freeman              =  +1.46       96  |   +1.50  326 |   -0.03 1681 |  +14.51  478 |  Auburn
 624  Luke Skaljac              =  +1.46      118  |   +0.87  719 |   +0.59  880 |  +11.54  670 |  Miami (OH)
 625  Jalen Haralson            =  +1.46      117  |   +0.60  968 |   +0.86  620 |  +14.05  511 |  Tennessee
 626  Isak Homelius             =  +1.46      133  |   +1.75  219 |   -0.29 2035 |   -4.25 1951 |  Eastern Wash.
 627  DANIEL.JAMES              =  +1.46       83  |   +0.38 1199 |   +1.07  450 |  +10.09  777 |  Central Conn. St.
 628  King Grace                =  +1.46      131  |   +1.57  280 |   -0.11 1799 |  +11.37  687 |  Mississippi St.
 629  Elijah Fisher             =  +1.46      227  |   +0.99  620 |   +0.47 1029 |   +7.77  939 |  Seton Hall
 630  CJ Worsham                =  +1.46      105  |   +1.11  528 |   +0.34 1193 |   -0.25 1592 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Mason Ritter              =  +1.45      184  |   +1.02  595 |   +0.43 1078 |  +13.91  521 |  Columbia
 632  Kolton Mitchell           =  +1.45      155  |   +1.35  399 |   +0.10 1487 |   +8.68  877 |  Ohio
 633  Willie Piggott Jr         =  +1.45       68  |   +0.35 1243 |   +1.10  428 |   +8.26  906 |  Troy
 634  Edward Onyia              =  +1.45      138  |   +0.35 1248 |   +1.10  429 |   +4.63 1173 |  Marist
 635  Gus Yalden                =  +1.45       78  |   +0.36 1225 |   +1.09  442 |  +12.38  613 |  Vermont
 636  Ernas Valauskas           =  +1.45      100  |   +0.61  959 |   +0.84  647 |  +11.62  664 |  Dartmouth
 637  Marley Zeller             =  +1.45       87  |   +0.51 1046 |   +0.93  554 |   +9.84  789 |  Cal St. Fullerton
 638  Nolan Minessale           =  +1.44      134  |   -0.08 1732 |   +1.52  214 |  +14.36  488 |  Marquette
 639  Jaquay Randolph           =  +1.44      245  |   +1.10  534 |   +0.34 1198 |   -3.28 1879 |  Portland St.
 640  Tyler Perkins             =  +1.44      253  |   -0.42 2141 |   +1.86  117 |   +8.70  876 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Ahmad Nowell              =  +1.44      153  |   +1.21  478 |   +0.23 1339 |   +9.03  852 |  VCU
 642  Teodor Simic              =  +1.44      117  |   +0.35 1251 |   +1.09  436 |  +11.86  654 |  UT Arlington
 643  CJ Brown                  =  +1.44      206  |   +0.85  735 |   +0.58  889 |  +12.55  604 |  High Point
 644  Ryan Zan                  =  +1.43      233  |   -0.55 2272 |   +1.98   89 |   +4.94 1147 |  New Hampshire
 645  Andrew Alekseyenko        =  +1.43      217  |   +0.14 1484 |   +1.28  316 |   +2.41 1355 |  Colgate
 646  Dominik Robinson          =  +1.43      109  |   +1.52  307 |   -0.09 1763 |   +8.42  892 |  Washington St.
 647  Dominic Eason             =  +1.43      104  |   +0.90  686 |   +0.52  972 |  +15.74  412 |  Lamar University
 648  Jerrell Colbert           =  +1.43       69  |   +0.68  889 |   +0.75  733 |  +11.70  661 |  McNeese
 649  Sergej Macura             =  +1.42       73  |   +0.84  749 |   +0.59  883 |  +31.94   24 |  UCLA
 650  Jamier Jones              =  +1.42      158  |   +0.49 1069 |   +0.92  565 |  +23.56  144 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Grayson Grove             =  +1.41      163  |   +1.57  283 |   -0.15 1846 |  +17.01  349 |  Minnesota
 652  Sam Brown                 =  +1.41      230  |   +0.52 1043 |   +0.89  593 |  +12.35  619 |  Davidson
 653  Lenny Anigbata            =  +1.40      203  |   +1.05  568 |   +0.36 1170 |   +6.41 1029 |  Chattanooga
 654  Magoon Gwath              =  +1.40      113  |   +0.37 1220 |   +1.04  474 |  +18.11  304 |  DePaul
 655  Dorian Grosber            =  +1.40      291  |   +1.23  466 |   +0.17 1413 |   -2.74 1836 |  Northeastern
 656  Luke Ertel                =  +1.40      127  |   +0.84  748 |   +0.57  913 |  +13.04  574 |  Purdue
 657  De'Ante Green             =  +1.40      185  |   +0.57  995 |   +0.83  650 |  +11.17  697 |  Tennessee Tech
 658  Aidan Cammann             =  +1.40      132  |   +1.11  531 |   +0.29 1266 |  +15.33  436 |  Stanford
 659  Nikas Stuknys             =  +1.40      101  |   +1.04  576 |   +0.36 1169 |  +10.35  763 |  UT Martin
 660  Jake Holmes               =  +1.40      128  |   +0.84  747 |   +0.56  924 |   +3.72 1256 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Brewer Carruth            =  +1.40       91  |   -0.30 1985 |   +1.70  153 |   +6.59 1016 |  Southern Miss.
 662  Cam Hutson                =  +1.40      121  |   +0.99  617 |   +0.41 1102 |  +10.40  760 |  Saint Louis
 663  Mason Williams            =  +1.40      142  |   +1.47  338 |   -0.07 1737 |   +9.23  832 |  Kentucky
 664  Joshua Dalton             =  +1.40      215  |   +0.85  736 |   +0.55  949 |   -1.23 1693 |  Elon
 665  Ted Neal                  =  +1.40      131  |   +0.33 1273 |   +1.07  454 |   +7.65  949 |  App State
 666  Amare Bynum               =  +1.40      254  |   +1.27  447 |   +0.13 1466 |  +10.21  770 |  Ohio St.
 667  Langston Redfield         =  +1.39       82  |   +0.29 1318 |   +1.09  434 |   +8.27  905 |  UC Irvine
 668  Chandler Jackson          =  +1.39      168  |   +0.88  712 |   +0.51  986 |   -6.13 2109 |  Milwaukee
 669  Josh Ward                 =  +1.38      167  |   +0.80  788 |   +0.58  896 |   +3.15 1282 |  Cal St. Fullerton
 670  Vaughn Weems              =  +1.38      202  |   +0.56  998 |   +0.82  664 |  +10.04  778 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Cooper Campbell           =  +1.38      249  |   +1.43  356 |   -0.05 1701 |   +3.98 1232 |  Liberty
 672  Timothy Bollin            =  +1.38      177  |   -0.12 1786 |   +1.50  224 |   +4.73 1168 |  Brown
 673  Jacob Bannarbie           =  +1.38      169  |   +0.54 1019 |   +0.84  641 |   +8.99  856 |  Providence
 674  Quan Lax                  =  +1.38       80  |   +0.98  630 |   +0.40 1109 |   +3.72 1257 |  North Ala.
 675  Aiden Argabright          =  +1.38      236  |   +0.58  981 |   +0.80  686 |   +6.67 1007 |  Richmond
 676  Kanon Catchings           =  +1.38      224  |   +0.44 1126 |   +0.94  547 |   +8.82  867 |  Georgia
 677  Trevon Payton             =  +1.38      194  |   -0.38 2094 |   +1.76  139 |   +2.96 1305 |  Bradley
 678  Eric Chatfield Jr         =  +1.37       95  |   +1.18  494 |   +0.19 1391 |   +4.36 1193 |  Bryant
 679  Jachai Cantave            =  +1.37       64  |   -0.16 1836 |   +1.54  206 |  +14.51  479 |  New Mexico St.
 680  Ruben Dominguez           =  +1.37      129  |   -1.06 2771 |   +2.43   28 |  +17.60  322 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Jaden Brown               =  +1.37      100  |   -0.11 1773 |   +1.48  236 |  +11.47  678 |  Fairfield
 682  Max Vanlaningham          =  +1.37       97  |   +0.12 1503 |   +1.25  341 |   +2.49 1346 |  Long Beach St.
 683  Victor Payne              =  +1.37      118  |   +0.73  845 |   +0.63  832 |   +4.29 1200 |  Central Conn. St.
 684  Akai Fleming              =  +1.37       79  |   +1.39  376 |   -0.02 1657 |  +19.58  251 |  Cincinnati
 685  Mike James                =  +1.37      234  |   -0.20 1886 |   +1.57  195 |  +10.62  737 |  South Fla.
 686  Makaih Williams           =  +1.37      169  |   +0.89  704 |   +0.48 1022 |  +16.31  384 |  Grand Canyon
 687  Jake Ensminger            =  +1.36      272  |   +0.19 1435 |   +1.18  372 |   +7.92  927 |  Santa Clara
 688  Braden Frager             =  +1.36      196  |   +0.99  619 |   +0.37 1151 |  +19.14  268 |  Nebraska
 689  Caleb Williams            =  +1.36      127  |   +1.05  566 |   +0.31 1238 |  +11.16  698 |  Auburn
 690  Miles Heide               =  +1.36      120  |   +0.14 1486 |   +1.22  354 |  +17.46  327 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Brandon Fussell           =  +1.36       68  |   +0.54 1016 |   +0.82  663 |  +12.83  583 |  Samford
 692  Ben Waller                =  +1.36       98  |   +1.23  467 |   +0.13 1459 |   +6.27 1043 |  UC Riverside
 693  Quante Berry              =  +1.36      118  |   +0.87  723 |   +0.48 1014 |  +13.99  514 |  Lamar University
 694  Gavin Gores               =  +1.35      140  |   +0.20 1423 |   +1.15  391 |  +14.77  464 |  Wyoming
 695  Rob Lee Jr.               =  +1.35      110  |   +0.81  782 |   +0.55  946 |  +12.00  639 |  Western Mich.
 696  RaSheed Jones             =  +1.35      114  |   +0.54 1013 |   +0.81  674 |  +16.32  383 |  Rutgers
 697  Isaiah Watts              =  +1.35      187  |   +0.64  928 |   +0.70  769 |   +4.58 1178 |  UTSA
 698  Tomislav Buljan           =  +1.34      169  |   +1.12  516 |   +0.22 1355 |   +9.26  829 |  Maryland
 699  Lovro Urbiha              =  +1.34      173  |   +0.97  636 |   +0.37 1155 |  +16.34  382 |  George Washington
 700  Will Heimbrodt            =  +1.34      246  |   +0.34 1264 |   +1.00  495 |   +9.92  783 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  William Whorton           =  +1.33       77  |   +0.95  651 |   +0.38 1143 |  +11.99  641 |  Memphis
 702  DeMarcus Surratt          =  +1.33      160  |   +0.79  797 |   +0.54  954 |   -3.54 1902 |  Bellarmine
 703  Ryan Moesch               =  +1.33      195  |   +0.57  993 |   +0.76  721 |   +9.90  784 |  Syracuse
 704  Lase Olalere              =  +1.33      189  |   +0.20 1417 |   +1.12  412 |   +2.32 1362 |  Charleston So.
 705  Naithan George            =  +1.33      247  |   +0.35 1242 |   +0.98  515 |  +14.45  484 |  Pittsburgh
 706  Alex Steen                =  +1.32      133  |   +1.41  364 |   -0.09 1760 |  +21.02  213 |  Florida St.
 707  Luke Jack                 =  +1.32       95  |   -0.04 1698 |   +1.36  280 |   -1.22 1692 |  Lipscomb
 708  Pearson Carmichael        =  +1.32      190  |   +0.32 1280 |   +0.99  503 |  +12.28  623 |  Boise St.
 709  Bubz Alvarez              =  +1.32      113  |   -0.14 1809 |   +1.46  246 |  +13.42  552 |  Houston Christian
 710  LA Pratt                  =  +1.32      242  |   +0.93  672 |   +0.39 1128 |   +6.26 1044 |  Northwestern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Gavin Placide             =  +1.32      241  |   +0.40 1174 |   +0.91  577 |  +10.65  735 |  Wake Forest
 712  Ari Fulton                =  +1.31      218  |   +0.67  900 |   +0.65  819 |  +13.53  546 |  St. Bonaventure
 713  M.J. Wardlow              =  +1.31       67  |   +0.85  738 |   +0.46 1039 |  +16.96  352 |  Lamar University
 714  Anton Bonke               =  +1.31       80  |   +0.77  811 |   +0.54  952 |  +20.24  233 |  Michigan St.
 715  Kyran Tilley              =  +1.31      196  |   +0.24 1381 |   +1.07  449 |   +8.77  872 |  Louisiana Tech
 716  Sam Orme                  =  +1.31      107  |   +0.29 1325 |   +1.02  484 |  +21.33  206 |  Nebraska
 717  Akir Souare               =  +1.31      106  |   +0.25 1356 |   +1.05  461 |  +19.31  262 |  Pittsburgh
 718  Elzie Harrington          =  +1.30      233  |   +0.95  650 |   +0.35 1180 |   +9.65  807 |  San Diego St.
 719  James Scott               =  +1.30      216  |   +1.48  336 |   -0.17 1874 |   +9.83  791 |  Georgia
 720  Elijah Price              =  +1.30      210  |   +0.68  888 |   +0.62  847 |   +9.45  817 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Sebastian Wilkins         =  +1.30      124  |   +0.37 1215 |   +0.93  558 |  +14.50  481 |  Duke
 722  Kaleb Popotte             =  +1.30       62  |   +0.18 1442 |   +1.11  420 |   +3.85 1244 |  Chicago St.
 723  Jakub Szumert             =  +1.30      164  |   +0.38 1206 |   +0.92  569 |  +16.89  357 |  SMU
 724  Troy Plumtree             =  +1.30       66  |   +1.62  264 |   -0.32 2077 |   +6.50 1024 |  Cal Poly
 725  Mervedi Miteo             =  +1.29       75  |   +0.93  664 |   +0.36 1160 |  +20.61  226 |  Rutgers
 726  Josh Irving               =  +1.29      117  |   +0.04 1603 |   +1.26  333 |  +16.76  364 |  Texas A&M
 727  Jaden Henley              =  +1.29      192  |   -0.03 1682 |   +1.32  296 |  +16.57  374 |  Grand Canyon
 728  Jazz Gardner              =  +1.29      124  |   -0.11 1768 |   +1.40  263 |  +15.13  443 |  Saint Mary's (CA)
 729  Jamari McDowell           =  +1.29      165  |   +1.57  281 |   -0.28 2018 |  +12.10  635 |  Wake Forest
 730  Jalen Haynes              =  +1.29      231  |   +1.02  594 |   +0.27 1296 |   +4.43 1186 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Justin Román              =  +1.29      140  |   +0.52 1039 |   +0.77  710 |   +9.39  822 |  FIU
 732  Wesley Yates III          =  +1.29       67  |   +0.82  770 |   +0.47 1030 |  +23.16  155 |  Washington
 733  Tajh Ariza                =  +1.29      102  |   +0.48 1084 |   +0.80  682 |  +11.90  651 |  Oregon
 734  Kamari Jones              =  +1.29       98  |   +0.19 1431 |   +1.09  435 |   +2.02 1390 |  LIU
 735  Elliot Cadeau             =  +1.28      248  |   +0.53 1033 |   +0.76  723 |   +5.50 1097 |  Michigan
 736  Makhan Diouf              =  +1.28      132  |   -0.18 1856 |   +1.46  244 |   +0.92 1485 |  Lindenwood
 737  Jayden Jones              =  +1.28      122  |   +0.43 1145 |   +0.86  625 |   -6.54 2140 |  Tennessee St.
 738  Davion Thompson           =  +1.28      178  |   +1.26  455 |   +0.02 1599 |  +12.53  606 |  Arkansas
 739  Acen Jimenez              =  +1.28       97  |   +0.76  824 |   +0.52  973 |  +11.13  701 |  Dartmouth
 740  Ernest Shelton            =  +1.28      193  |   +1.22  475 |   +0.06 1541 |  +14.88  456 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Nils Cooper               =  +1.28      149  |   -0.06 1719 |   +1.34  286 |   +2.95 1307 |  UC Irvine
 742  Aaron McBride             =  +1.27      192  |   +0.93  665 |   +0.34 1200 |   +8.81  868 |  LMU (CA)
 743  Jean Aranguren            =  +1.27      166  |   +0.74  837 |   +0.52  967 |  +16.70  366 |  George Washington
 744  Riccardo Greppi           =  +1.27      125  |   -0.21 1896 |   +1.48  238 |   -0.33 1598 |  Sam Houston
 745  Davion Hill               =  +1.27      155  |   +1.21  477 |   +0.06 1545 |  +12.66  593 |  San Diego
 746  Joah Chappelle            =  +1.27      139  |   +0.76  821 |   +0.51  992 |   +4.62 1175 |  Tulane
 747  Aleks Alston              =  +1.26      142  |   +0.46 1104 |   +0.81  678 |   +7.90  930 |  UAB
 748  Taylor Bol Bowen          =  +1.26      122  |   +0.88  707 |   +0.38 1139 |  +12.62  598 |  Oregon
 749  Jamari Phillips           =  +1.26      159  |   +0.33 1271 |   +0.93  559 |   +4.98 1144 |  Washington St.
 750  TreVaun Clark             =  +1.26       93  |   +0.28 1331 |   +0.98  511 |  +11.23  696 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Brayden Gross             =  +1.26      133  |   +1.76  215 |   -0.50 2274 |   +3.11 1285 |  NIU
 752  Josh Gatete               =  +1.25      119  |   +1.27  446 |   -0.02 1654 |   +6.23 1045 |  Air Force
 753  Tahj Staveskie            =  +1.25      181  |   -0.15 1823 |   +1.40  262 |   +8.16  910 |  Akron
 754  Ayden Evans               =  +1.25      198  |   +0.31 1302 |   +0.95  542 |   +2.25 1367 |  Maine
 755  Kaden House               =  +1.25      187  |   +0.84  741 |   +0.41 1106 |   +6.18 1049 |  Maryland
 756  CJ Beaumont               =  +1.25       80  |   +0.27 1343 |   +0.98  506 |  +13.95  519 |  Kennesaw St.
 757  Dax Hall                  =  +1.25      129  |   +1.80  197 |   -0.55 2328 |  +15.66  415 |  New Mexico
 758  Dasonte Bowen             =  +1.25      233  |   +1.31  424 |   -0.06 1726 |  +10.41  758 |  Penn St.
 759  Tanner Hayhurst           =  +1.25      132  |   +0.42 1155 |   +0.83  657 |   +9.94  782 |  Western Mich.
 760  Jaylen Washington         =  +1.25      139  |   +0.44 1118 |   +0.80  683 |  +10.57  746 |  Western Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Junior County             =  +1.24      111  |   +0.90  684 |   +0.34 1196 |  +16.63  370 |  UConn
 762  Armandas Bancevicius      =  +1.24       98  |   +0.09 1549 |   +1.16  383 |   +9.37  825 |  UT Martin
 763  Ryan Hunt                 =  +1.24       97  |   +1.31  425 |   -0.07 1733 |  +18.12  303 |  TCU
 764  Rakim Chaney              =  +1.24      201  |   +0.56  999 |   +0.68  791 |   +6.37 1034 |  Valparaiso
 765  Christian Martin          =  +1.24       67  |   +0.68  891 |   +0.56  931 |  +14.27  494 |  Massachusetts
 766  Austin Parks              =  +1.24      136  |   +0.31 1297 |   +0.93  560 |   +6.51 1023 |  Toledo
 767  Caleb Williams            =  +1.23      183  |   +1.01  603 |   +0.23 1345 |  +12.58  603 |  Georgetown
 768  Caleb Embeya              =  +1.23      176  |   +1.16  501 |   +0.07 1527 |   +8.09  913 |  Towson
 769  Justin Begg               =  +1.23      172  |   +0.77  812 |   +0.46 1040 |   -2.43 1806 |  Sam Houston
 770  Darius Ratliff            =  +1.23      178  |   +1.05  567 |   +0.18 1405 |  +20.25  232 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Chance Westry             =  +1.22      137  |   +0.42 1146 |   +0.80  685 |  +13.76  529 |  Xavier
 772  Donovan Criss             =  +1.22      124  |   +0.34 1252 |   +0.88  607 |  +15.85  404 |  UTEP
 773  Ben Bradford              =  +1.22      199  |   +0.74  843 |   +0.49 1009 |   +8.03  919 |  Col. of Charleston
 774  Hunter Harding            =  +1.22      118  |   +1.61  269 |   -0.39 2144 |   +0.11 1561 |  Elon
 775  Kobi Pearson              =  +1.22       68  |   +0.87  725 |   +0.35 1182 |  +15.35  432 |  SFA
 776  Rueben Chinyelu           =  +1.22      184  |   +2.32   81 |   -1.10 2835 |  +10.58  743 |  Florida
 777  TJ Drain                  =  +1.22      110  |   +1.04  578 |   +0.18 1402 |   +7.95  924 |  Liberty
 778  Kamden McGilveary         =  +1.22       63  |   +1.50  323 |   -0.28 2014 |   +1.62 1429 |  Ball St.
 779  Denton Forsythe           =  +1.21       94  |   +0.53 1030 |   +0.68  790 |  +13.86  523 |  Tulsa
 780  Tylen Riley               =  +1.21      155  |   +0.26 1348 |   +0.95  536 |  +11.89  652 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Sam Hughes                =  +1.21      230  |   +1.02  592 |   +0.19 1393 |   +5.11 1132 |  Boston U.
 782  Trevor Mullin             =  +1.21      280  |   +1.32  415 |   -0.11 1795 |   -0.48 1614 |  Yale
 783  Damien Mayo Jr.           =  +1.21      213  |   +1.74  224 |   -0.54 2312 |   +4.94 1146 |  Southern Ill.
 784  Angelo Ciaravino          =  +1.20      235  |   +0.58  979 |   +0.62  850 |   +6.28 1042 |  Northwestern
 785  Billy White III           =  +1.20      163  |   +1.69  240 |   -0.49 2252 |  +10.93  712 |  SMU
 786  Paulius Narvilas          =  +1.20      194  |   +0.80  787 |   +0.40 1118 |   +4.38 1191 |  VMI
 787  Paulius Murauskas         =  +1.20      283  |   +1.40  370 |   -0.19 1904 |  +12.72  589 |  Arizona St.
 788  Davion Hannah             =  +1.20       95  |   +0.12 1510 |   +1.08  444 |  +20.58  227 |  South Carolina
 789  Jayden Harris             =  +1.20      212  |   +0.35 1250 |   +0.85  632 |   +4.91 1149 |  UMass Lowell
 790  Jaydon Young              =  +1.20      107  |   +0.10 1532 |   +1.10  427 |  +14.99  450 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Sekou Konneh              =  +1.20      136  |   +1.01  599 |   +0.18 1398 |  +13.40  554 |  San Diego
 792  Jeremiah Jones            =  +1.19      107  |   +0.61  955 |   +0.58  897 |  +15.01  448 |  Lamar University
 793  Aleksas Bieliauskas       =  +1.19      169  |   +0.15 1478 |   +1.04  471 |  +14.14  503 |  South Carolina
 794  Aginaldo Neto             =  +1.18      285  |   +0.86  732 |   +0.32 1231 |  +10.29  766 |  Boise St.
 795  Maruan Cicic              =  +1.18       85  |   +1.70  238 |   -0.52 2289 |   +1.29 1456 |  Green Bay
 796  Andrew Meadow             =  +1.18      160  |   +1.31  420 |   -0.13 1828 |   +9.36  826 |  Oregon
 797  Luca Vincini              =  +1.18      107  |   -0.01 1663 |   +1.19  363 |  +13.43  551 |  San Diego St.
 798  Cedric Taylor III         =  +1.18      237  |   -0.21 1903 |   +1.39  264 |   +2.02 1389 |  Howard
 799  Nate Pickens              =  +1.18      137  |   +0.50 1058 |   +0.68  796 |  +14.70  468 |  BYU
 800  Rrezon Elezaj             =  +1.18       67  |   +0.32 1279 |   +0.85  631 |  +11.27  692 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Aden Holloway             =  +1.18      173  |   +0.67  897 |   +0.51  991 |  +10.68  729 |  Alabama
 802  Josh Reed                 =  +1.17      223  |   +0.83  757 |   +0.35 1188 |   +9.83  790 |  Penn St.
 803  Kris Parker               =  +1.17      133  |   -0.69 2421 |   +1.86  115 |  +10.89  715 |  Kennesaw St.
 804  Kayde Dotson              =  +1.17       78  |   +0.53 1029 |   +0.64  825 |   +6.92  993 |  UC San Diego
 805  T.O. Barrett              =  +1.17      117  |   -0.75 2496 |   +1.92  106 |  +20.80  219 |  Vanderbilt
 806  Jaylon Dean-Vines         =  +1.17       88  |   +0.52 1035 |   +0.65  818 |   +3.77 1252 |  McNeese
 807  Ven-Allen Lubin           =  +1.17      222  |   +0.53 1024 |   +0.63  835 |  +16.28  387 |  NC State
 808  Isaiah Johnson-Arigu      =  +1.16      208  |   +2.01  141 |   -0.85 2621 |   -0.44 1613 |  UNI
 809  Sir Issac Herron          =  +1.16       78  |   +0.62  945 |   +0.54  956 |   +8.32  897 |  Temple
 810  Jojo McIver               =  +1.16      142  |   -0.10 1760 |   +1.26  332 |   +5.70 1083 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Julien Gomez              =  +1.16       94  |   +0.54 1012 |   +0.61  857 |  +11.92  648 |  Western Mich.
 812  Isaiah Lewis              =  +1.15       91  |   +0.10 1531 |   +1.06  460 |   -0.43 1611 |  A&M-Corpus Christi
 813  Mason Klabo               =  +1.15      148  |   +1.75  218 |   -0.60 2363 |   +2.11 1384 |  Illinois St.
 814  Noah Lewis                =  +1.15       97  |   +0.71  864 |   +0.44 1070 |  +14.06  509 |  Wright St.
 815  Jayden Riley              =  +1.15       63  |   +0.98  624 |   +0.17 1416 |   +2.68 1324 |  SIUE
 816  Money Williams            =  +1.14      161  |   +1.46  341 |   -0.32 2069 |  +12.12  633 |  Boston College
 817  Jaxson Thompson           =  +1.14      240  |   +1.29  437 |   -0.14 1836 |   +2.67 1326 |  Rice
 818  Will Garlock              =  +1.14       99  |   +0.29 1320 |   +0.85  636 |  +13.73  534 |  Wisconsin
 819  Cade Norris               =  +1.14      170  |   +1.11  530 |   +0.03 1591 |   +3.77 1251 |  Samford
 820  Dillon Tingler            =  +1.13      120  |   +0.58  984 |   +0.56  934 |   +5.69 1085 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Mekai Johnson             =  +1.13       79  |   +0.01 1633 |   +1.12  415 |  +12.52  607 |  Saint Joseph's
 822  Tariq Francis             =  +1.13      186  |   +1.45  349 |   -0.31 2063 |  +12.36  617 |  Rutgers
 823  Michael Zanoni            =  +1.13      290  |   +0.96  642 |   +0.16 1419 |   +2.53 1339 |  Penn
 824  Jalen Vazquez             =  +1.13      187  |   +1.00  605 |   +0.12 1469 |   +3.10 1288 |  Lehigh
 825  Cam Miles                 =  +1.12      240  |   +1.38  379 |   -0.26 1987 |   +4.98 1143 |  UNLV
 826  Aaron Bradshaw            =  +1.12      105  |   +0.49 1080 |   +0.63  833 |   -7.25 2202 |  Tennessee St.
 827  Halvine Dzellat           =  +1.12      207  |   +0.59  977 |   +0.53  961 |  +10.10  776 |  Seattle U
 828  Xavier Amos               =  +1.12      109  |   -0.24 1925 |   +1.36  279 |   +9.16  840 |  Loyola Chicago
 829  Luke Wilson               =  +1.12      156  |   +0.40 1183 |   +0.72  751 |  +10.21  769 |  Syracuse
 830  Carl Thompson III         =  +1.12      104  |   +0.81  777 |   +0.31 1245 |   +6.05 1055 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Derwin Hodge              =  +1.11       98  |   +0.67  903 |   +0.45 1056 |   +2.02 1388 |  South Carolina St.
 832  Gregory Dunson Jr         =  +1.11       74  |   +0.64  930 |   +0.47 1028 |  +10.73  727 |  Colorado St.
 833  Kaleb Banks               =  +1.11      122  |   -0.03 1678 |   +1.14  403 |   +8.56  884 |  Tulsa
 834  Jeremiah Anderson         =  +1.11      128  |   +0.55 1007 |   +0.56  919 |   +3.20 1279 |  Merrimack
 835  Trey McKenney             =  +1.11      268  |   +2.06  129 |   -0.95 2708 |   +4.76 1163 |  Michigan
 836  LJ Smith                  =  +1.11      143  |   +0.88  705 |   +0.23 1342 |  +13.26  569 |  Ohio St.
 837  Bruno Alocen              =  +1.11      102  |   +0.18 1453 |   +0.93  556 |   +8.22  908 |  Valparaiso
 838  Barrington Hargress       =  +1.11      232  |   +0.26 1346 |   +0.84  640 |   +2.59 1332 |  Colorado
 839  Miles Rubin               =  +1.10      186  |   +0.16 1471 |   +0.94  545 |  +11.60  666 |  Tennessee
 840  Trey Pearson              =  +1.10       87  |   -0.04 1700 |   +1.14  402 |  +17.05  345 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Rytis Petraitis           =  +1.10       59  |   +0.65  921 |   +0.45 1063 |  +15.87  403 |  New Mexico
 842  KJ LaMonte                =  +1.09      149  |   +0.96  646 |   +0.14 1447 |   -1.81 1750 |  Mercer
 843  Ryan Burbach              =  +1.09       94  |   -0.10 1762 |   +1.20  361 |   +6.82  995 |  Cornell
 844  Isaiah Brown              =  +1.09       66  |   +0.57  990 |   +0.52  976 |   +7.32  966 |  Howard
 845  Isaac Hawkins             =  +1.09      161  |   +1.03  589 |   +0.06 1542 |   +4.53 1182 |  Utah Valley
 846  David Tubek               =  +1.09      170  |   +0.75  829 |   +0.33 1208 |   -4.30 1955 |  USC Upstate
 847  Jaxon Kohler              =  +1.08      186  |   +1.49  328 |   -0.41 2160 |  +12.94  579 |  BYU
 848  Micah Robinson            =  +1.08      284  |   +1.56  288 |   -0.47 2233 |  +10.42  757 |  TCU
 849  Roman Domon               =  +1.08      279  |   +0.51 1051 |   +0.57  904 |  +14.17  501 |  Murray St.
 850  Cameron Lomax             =  +1.08       73  |   +1.05  564 |   +0.03 1595 |  +18.96  272 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Evan Ashe                 =  +1.07      112  |   +0.90  689 |   +0.17 1408 |   +2.60 1330 |  Binghamton
 852  Luka Toews                =  +1.07      178  |   +0.29 1319 |   +0.78  700 |   +9.40  820 |  Furman
 853  Trevon Carter-Givens      =  +1.07       92  |   -0.40 2106 |   +1.47  241 |  +14.00  513 |  Creighton
 854  Will Felton               =  +1.07      144  |   -0.43 2154 |   +1.51  221 |   +7.32  965 |  N.C. A&T
 855  Kole Williams             =  +1.07      118  |   +0.96  649 |   +0.11 1477 |   +0.21 1552 |  Le Moyne
 856  Josiah Moore              =  +1.07      176  |   +0.42 1158 |   +0.65  806 |   +3.77 1249 |  Tulane
 857  Parker Jones              =  +1.07      195  |   +0.89  695 |   +0.17 1407 |   +1.82 1409 |  Colgate
 858  Terrance Arceneaux        =  +1.07      123  |   +0.48 1085 |   +0.58  887 |  +17.59  324 |  George Washington
 859  Caleb Foster              =  +1.06      164  |   +0.49 1068 |   +0.57  910 |   +9.71  800 |  Duke
 860  Dai Dai Ames              =  +1.06      174  |   +0.49 1074 |   +0.57  909 |   +9.88  785 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Noah Meeusen              =  +1.06      163  |   +1.09  542 |   -0.03 1675 |  +11.80  656 |  DePaul
 862  Garrett Johnson           =  +1.06      204  |   +1.60  272 |   -0.54 2309 |   +9.26  830 |  South Fla.
 863  Emmanuel Okorafor         =  +1.06       87  |   +0.72  854 |   +0.34 1201 |  +11.55  669 |  Wichita St.
 864  Jeremy Clayville          =  +1.06       73  |   +0.66  908 |   +0.40 1120 |   +0.47 1525 |  Le Moyne
 865  Jake Wahlin               =  +1.06      174  |   +0.78  807 |   +0.27 1288 |  +12.62  597 |  BYU
 866  Rolyns Aligbe             =  +1.06      132  |   -0.22 1905 |   +1.27  323 |  +13.36  556 |  Xavier
 867  Derin Saran               =  +1.05      237  |   +1.96  157 |   -0.91 2666 |   +5.65 1089 |  Richmond
 868  Torey Alston              =  +1.05      180  |   +1.97  152 |   -0.91 2675 |   +6.65 1010 |  VCU
 869  Jeremiah Davis            =  +1.05      176  |   +1.90  168 |   -0.85 2624 |   +2.16 1378 |  Montana St.
 870  Onyx Nnani                =  +1.05      224  |   -0.04 1696 |   +1.09  439 |   -0.56 1626 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Grant Neal                =  +1.05      137  |   +0.43 1134 |   +0.62  854 |   -4.32 1957 |  Bellarmine
 872  Samuel Hincapie           =  +1.05      220  |   +0.29 1328 |   +0.76  718 |   +2.60 1331 |  North Dakota
 873  Gavin Doty                =  +1.05      188  |   +0.87  720 |   +0.18 1406 |  +12.29  622 |  Syracuse
 874  Jake Davis                =  +1.05       76  |   -0.75 2498 |   +1.80  131 |   +3.15 1283 |  Cal Poly
 875  Jelani Hamilton           =  +1.04      125  |   +1.69  241 |   -0.65 2420 |   +9.45  818 |  Fla. Atlantic
 876  Gediminas Alisas          =  +1.04      121  |   +1.04  572 |   -0.00 1635 |   +7.80  938 |  SFA
 877  Frankquon Sherman         =  +1.04      150  |   +0.25 1362 |   +0.79  690 |  +11.46  680 |  High Point
 878  Danny Carbuccia           =  +1.04      184  |   -0.90 2645 |   +1.94  101 |   +7.59  952 |  Massachusetts
 879  Jamarion Davis-Fleming    =  +1.04       95  |   -0.64 2365 |   +1.67  163 |  +11.36  688 |  Alabama
 880  Eli Shetlar               =  +1.03      154  |   -0.50 2223 |   +1.53  208 |   +5.47 1100 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Okku Federiko             =  +1.03      184  |   +0.16 1470 |   +0.87  613 |   +7.22  975 |  Northwestern
 882  Vice Zanki                =  +1.02       89  |   +0.80  795 |   +0.23 1343 |   +4.42 1188 |  La Salle
 883  Tristan Beckford          =  +1.02      173  |   +1.50  322 |   -0.47 2236 |   +5.27 1116 |  Bowling Green
 884  Montana Wheeler           =  +1.02      112  |   +0.82  767 |   +0.20 1367 |   +5.74 1077 |  Kansas St.
 885  Alex Mack                 =  +1.02      129  |   +0.16 1473 |   +0.86  621 |   -4.32 1956 |  Canisius
 886  Kendall Campbell          =  +1.02      132  |   +1.01  604 |   +0.01 1621 |   +5.72 1080 |  ETSU
 887  Brandon Lee               =  +1.02      181  |   +1.28  441 |   -0.26 1996 |   +9.01  853 |  James Madison
 888  Josiah Parker             =  +1.01      141  |   +0.88  708 |   +0.13 1449 |  +10.30  765 |  Georgetown
 889  Michael Phillips II       =  +1.01       85  |   +0.25 1366 |   +0.77  714 |  +17.91  314 |  Marquette
 890  Nikola Dzepina            =  +1.01      207  |   +0.73  846 |   +0.28 1280 |   +9.11  845 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Seydina N'Diaye           =  +1.01      133  |   +0.03 1618 |   +0.98  508 |   +8.03  918 |  FIU
 892  Lazar Djokovic            =  +1.01      203  |   +0.33 1270 |   +0.68  795 |   +6.28 1041 |  VCU
 893  Jack Karasinski           =  +1.01      154  |   +1.08  548 |   -0.07 1742 |   +6.97  988 |  Northwestern
 894  Austin Maurer             =  +1.01      197  |   -0.65 2375 |   +1.66  166 |   +8.32  899 |  Stanford
 895  Jaidyn Coon               =  +1.01       73  |   +0.45 1114 |   +0.56  926 |  +25.53   95 |  Iowa
 896  Kobi Williams             =  +1.01      172  |   +1.16  502 |   -0.15 1845 |   +7.49  956 |  Tulsa
 897  Taj Au-Duke               =  +1.00      230  |   +0.38 1202 |   +0.62  846 |  +12.30  621 |  St. Bonaventure
 898  Brayden Young             =  +1.00      144  |   -0.69 2415 |   +1.69  156 |   -1.38 1706 |  Northeastern
 899  Alex Dickeson             =  +1.00      195  |   +0.57  994 |   +0.43 1073 |   +4.10 1220 |  Colorado
 900  Fynn Lastring             =  +1.00      110  |   +0.65  923 |   +0.35 1176 |   +7.90  931 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Martin Carrere            =  +1.00       88  |   +0.63  935 |   +0.36 1159 |  +22.24  179 |  Virginia
 902  Kayvaun Mulready          =  +1.00      249  |   +1.53  304 |   -0.53 2306 |   +9.66  805 |  Georgetown
 903  Cooper Schwieger          =  +0.99      106  |   +0.25 1354 |   +0.74  738 |  +20.79  220 |  Florida St.
 904  Kyle Evans                =  +0.99      138  |   +0.02 1627 |   +0.97  521 |  +16.12  392 |  NC State
 905  Jefferson McLamb          =  +0.99      171  |   +0.03 1608 |   +0.96  529 |   -0.03 1576 |  Charleston So.
 906  Mekhi Lowery              =  +0.99      182  |   +0.04 1599 |   +0.95  538 |   +7.72  942 |  UIC
 907  Karim Rtail               =  +0.99      111  |   +1.74  225 |   -0.75 2534 |   +5.03 1140 |  Campbell
 908  Abou Magassa              =  +0.99      127  |   +1.03  587 |   -0.04 1690 |   -0.76 1651 |  UNC Asheville
 909  Sam Wright                =  +0.99      174  |   +0.82  761 |   +0.16 1423 |   +2.45 1352 |  Colgate
 910  Alonzo Dodd               =  +0.99      192  |   +1.24  460 |   -0.26 1990 |   -3.39 1887 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Efeosa Oliogu-Elabor      =  +0.98      173  |   -0.11 1775 |   +1.09  433 |  +16.15  391 |  George Mason
 912  Christian Jones           =  +0.98      160  |   +0.38 1201 |   +0.60  869 |  +13.76  530 |  Murray St.
 913  Jonovan Wilkinson         =  +0.98      166  |   +1.37  385 |   -0.39 2140 |   +5.96 1065 |  St. Thomas (MN)
 914  Arne Osojnik              =  +0.98       75  |   -0.24 1923 |   +1.22  355 |   +2.18 1376 |  Northwestern St.
 915  Jayson Petty              =  +0.98      138  |   +0.10 1533 |   +0.89  601 |   -0.27 1593 |  Central Mich.
 916  Jeremy Foumena            =  +0.98      116  |   +0.66  912 |   +0.32 1223 |   +7.76  940 |  UNLV
 917  Khaman Maker              =  +0.98      126  |   -0.27 1958 |   +1.25  344 |  +10.73  726 |  Marshall
 918  Greg Jones                =  +0.97      180  |   +0.24 1377 |   +0.73  742 |   +4.28 1201 |  American
 919  Amon Dörries              =  +0.97      202  |   +2.16  105 |   -1.19 2889 |   +6.04 1056 |  Richmond
 920  George Natsvlishvili      =  +0.96      102  |   +0.23 1392 |   +0.73  741 |   +5.96 1066 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Kerem Konan               =  +0.96      209  |   +0.35 1234 |   +0.60  870 |   +7.45  959 |  Duquesne
 922  Michael Madueme           =  +0.95      139  |   -0.79 2539 |   +1.74  145 |  +12.46  609 |  Columbia
 923  Victor Okojie             =  +0.95      251  |   +0.50 1061 |   +0.45 1057 |   +4.62 1174 |  UMass Lowell
 924  Jay Tyler                 =  +0.95      153  |   +0.16 1468 |   +0.78  696 |   +6.54 1022 |  Louisiana Tech
 925  Chandler Watts            =  +0.94      107  |   -0.02 1667 |   +0.96  528 |   +1.54 1437 |  Southern Miss.
 926  EJ Horton                 =  +0.94       61  |   -0.29 1972 |   +1.23  350 |  +10.66  733 |  North Texas
 927  Duke Brennan              =  +0.94       73  |   +0.48 1086 |   +0.46 1045 |  +21.09  209 |  Oklahoma
 928  Jameel Morris             =  +0.94      139  |   +0.27 1342 |   +0.68  798 |   -6.08 2103 |  Bethune-Cookman
 929  Jalen Pitre               =  +0.94       87  |   +0.37 1214 |   +0.57  911 |   -0.96 1670 |  Buffalo
 930  Khaafiq Myers             =  +0.94      234  |   +0.32 1286 |   +0.63  844 |   +6.81  996 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Timoty van der Knaap      =  +0.94      133  |   -1.06 2776 |   +2.00   85 |   +1.67 1421 |  Bradley
 932  Dylan Benner              =  +0.94      134  |   +0.03 1614 |   +0.91  579 |   +2.15 1379 |  Army West Point
 933  Reese Miller              =  +0.94      194  |   -0.20 1888 |   +1.14  397 |  +11.73  657 |  UTEP
 934  Rylan Parsley             =  +0.94       66  |   +0.04 1597 |   +0.89  592 |   +8.42  894 |  Fresno St.
 935  Josh Bowman               =  +0.93       87  |   +1.26  454 |   -0.32 2072 |   +9.94  781 |  Chattanooga
 936  Javan Simmons             =  +0.93      175  |   +0.76  815 |   +0.17 1415 |   +4.83 1155 |  Ohio
 937  CJ Jones                  =  +0.93      194  |   -0.14 1811 |   +1.07  447 |   +8.67  878 |  Pacific
 938  Justin Nordin             =  +0.93      100  |   +0.12 1514 |   +0.82  668 |   -2.00 1762 |  Navy
 939  Boden Kapke               =  +0.93      120  |   +0.75  832 |   +0.18 1403 |  +19.23  266 |  Nebraska
 940  Brenen Lorient            =  +0.93      163  |   +1.54  294 |   -0.61 2378 |  +10.15  773 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Todd Brogna               =  +0.93      215  |   +0.19 1437 |   +0.74  735 |   -0.38 1604 |  Merrimack
 942  Jaden Toombs              =  +0.93      205  |   +0.98  631 |   -0.05 1697 |  +12.42  610 |  SMU
 943  Elijah Parker             =  +0.92      110  |   +0.09 1546 |   +0.84  649 |   +1.43 1447 |  Central Conn. St.
 944  Jimmy Oladokun Jr.        =  +0.92      196  |   -0.37 2075 |   +1.29  315 |   +2.47 1349 |  Rice
 945  Ty'Reek Coleman           =  +0.92       97  |   +0.87  729 |   +0.05 1550 |  +23.94  131 |  Iowa
 946  Efe Demirel               =  +0.92      142  |   +0.49 1076 |   +0.43 1079 |  +16.53  377 |  Grand Canyon
 947  Isaiah Howard             =  +0.92      207  |   +0.41 1164 |   +0.51  990 |   -0.22 1589 |  Grambling
 948  Alex Lloyd                =  +0.92       66  |   +0.87  727 |   +0.05 1571 |  +18.36  290 |  Florida
 949  Giannos Xanthopoulos      =  +0.92       82  |   -0.50 2225 |   +1.42  258 |   +5.74 1078 |  New Hampshire
 950  Dallas Gardner            =  +0.91      303  |   +0.61  956 |   +0.30 1251 |   +0.72 1502 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Jacob McFarland           =  +0.91       58  |   +0.64  927 |   +0.27 1295 |  +14.53  477 |  Pacific
 952  Avantae Parker            =  +0.91      168  |   +0.86  731 |   +0.05 1572 |   -3.75 1922 |  Queens (NC)
 953  Nolan Groves              =  +0.91      137  |   -1.44 3009 |   +2.35   32 |  +14.74  465 |  Minnesota
 954  Luke Moore                =  +0.91      170  |   +0.20 1422 |   +0.71  761 |   -0.99 1674 |  Central Ark.
 955  Adriel Nyorha             =  +0.91      239  |   +0.80  785 |   +0.11 1486 |   +7.99  922 |  Pacific
 956  Tom House                 =  +0.91      217  |   +0.84  742 |   +0.07 1537 |   +8.27  904 |  Furman
 957  Marcus Johnson            =  +0.91      163  |   +0.61  960 |   +0.30 1250 |  +11.68  662 |  South Carolina
 958  Thomas Allard             =  +0.91      219  |   +1.04  573 |   -0.14 1831 |  +10.55  748 |  Penn St.
 959  Deron Rippey Jr.          =  +0.90       97  |   -0.57 2291 |   +1.47  240 |  +13.71  535 |  Duke
 960  Peyton Marshall           =  +0.90       71  |   +0.87  714 |   +0.03 1597 |  +12.36  616 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Koren Johnson             =  +0.90       86  |   +0.09 1542 |   +0.81  677 |   +3.21 1278 |  Portland St.
 962  LaDricus Pittman          =  +0.90      184  |   +0.96  648 |   -0.06 1719 |   +2.48 1348 |  Drexel
 963  Bryce Ruglass Dortch      =  +0.89       96  |   +0.05 1582 |   +0.84  645 |  +14.71  466 |  Notre Dame
 964  Grant Randall             =  +0.89      226  |   +0.81  781 |   +0.09 1507 |   +5.33 1111 |  Dayton
 965  Justin Kirby              =  +0.89      145  |   +0.12 1507 |   +0.77  706 |  +10.61  740 |  Miami (OH)
 966  Max Weisbrod              =  +0.89      243  |   +2.84   31 |   -1.95 3161 |   +1.58 1432 |  NIU
 967  Mouhamed Sylla            =  +0.89      127  |   +0.66  906 |   +0.22 1349 |  +10.14  774 |  West Virginia
 968  Braydon Hawthorne         =  +0.89      105  |   +0.98  621 |   -0.10 1772 |   +7.87  933 |  Kentucky
 969  Buddy Hammer Jr.          =  +0.88      109  |   -0.06 1715 |   +0.94  544 |   +8.78  870 |  Akron
 970  Elias Obenyah             =  +0.88       93  |   +0.33 1268 |   +0.55  944 |   +9.99  780 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Derek Rollins             =  +0.88       98  |   +0.56 1000 |   +0.32 1219 |   -1.64 1731 |  Lindenwood
 972  Luke Winkel               =  +0.87      196  |   +0.67  905 |   +0.21 1361 |   +3.05 1291 |  North Dakota
 973  Torian Lee                =  +0.87       64  |   +0.09 1538 |   +0.78  698 |   +5.02 1142 |  UC Irvine
 974  Logan Imes                =  +0.87      172  |   -0.03 1683 |   +0.90  588 |  +10.94  710 |  Notre Dame
 975  Sean Jones                =  +0.87      239  |   -0.15 1816 |   +1.01  485 |   +0.51 1522 |  Toledo
 976  Davis Fogle               =  +0.86      236  |   +0.72  855 |   +0.14 1440 |   +7.74  941 |  Gonzaga
 977  Ali Assran                =  +0.86       72  |   +0.04 1594 |   +0.82  662 |   +0.18 1556 |  Cal Poly
 978  Reece Davidson            =  +0.86       60  |   +0.29 1322 |   +0.57  905 |   +9.80  793 |  Liberty
 979  Christopher Kirkpatrick   =  +0.86      194  |   +0.46 1102 |   +0.40 1116 |   +3.40 1270 |  Princeton
 980  Nick Allen                =  +0.86       64  |   +0.69  882 |   +0.17 1411 |   +5.41 1106 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Kris Keinys               =  +0.86      107  |   +0.39 1191 |   +0.46 1038 |  +10.85  718 |  Houston Christian
 982  Drae Vasser               =  +0.85       80  |   +0.45 1113 |   +0.40 1111 |   +3.97 1233 |  Eastern Ky.
 983  Tre Holloman              =  +0.85      160  |   +1.29  438 |   -0.43 2192 |  +14.20  498 |  Grand Canyon
 984  Xavier McKinney           =  +0.85       91  |   +1.06  560 |   -0.20 1917 |   +1.64 1426 |  Cleveland St.
 985  Cobi Campbell             =  +0.84       88  |   +1.53  302 |   -0.68 2456 |   +6.35 1035 |  Liberty
 986  Jack Benter               =  +0.84      184  |   +1.04  575 |   -0.20 1912 |   +9.82  792 |  Purdue
 987  Desmond Kent Jr.          =  +0.84      107  |   +0.66  911 |   +0.18 1397 |   -5.44 2054 |  A&M-Corpus Christi
 988  Caleb Sanders             =  +0.84      204  |   +1.80  196 |   -0.96 2727 |   +5.48 1099 |  Tennessee Tech
 989  Ishan Sharma              =  +0.84      239  |   +0.34 1259 |   +0.50  999 |   +3.81 1247 |  Saint Louis
 990  Cal Liston                =  +0.84       95  |   +0.37 1213 |   +0.46 1037 |   +5.97 1062 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Jackson Sheffield         =  +0.84       62  |   -0.31 2005 |   +1.15  395 |  +25.28   99 |  Vanderbilt
 992  Myles Blackley            =  +0.83      189  |   -0.88 2631 |   +1.72  151 |   +2.14 1381 |  New Hampshire
 993  Kanaan Carlyle            =  +0.83      227  |   +0.98  626 |   -0.14 1835 |   +4.37 1192 |  Fla. Atlantic
 994  Gavin Ripp                =  +0.83      201  |   +0.60  966 |   +0.23 1336 |   +8.32  898 |  Pacific
 995  Jeremy Elyzee             =  +0.83      202  |   +1.62  267 |   -0.79 2565 |   +5.21 1124 |  UAB
 996  Kruz McClure              =  +0.83      155  |   -0.63 2362 |   +1.46  243 |  +13.14  572 |  DePaul
 997  BJ Ranson                 =  +0.83      224  |   -0.11 1766 |   +0.93  555 |   +6.78  998 |  Saint Joseph's
 998  Ahmere Carson             =  +0.83      183  |   +0.31 1290 |   +0.51  982 |   -3.93 1934 |  Green Bay
 999  Luke Rasmussen            =  +0.82      174  |   -0.07 1728 |   +0.90  591 |   +5.72 1079 |  Marshall
1000  Brett Freeman             =  +0.82      103  |   +0.00 1639 |   +0.82  665 |   +4.27 1204 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Elmarko Jackson           =  +0.82      249  |   +1.32  418 |   -0.49 2264 |   +8.86  865 |  Georgetown
1002  Keyshuan Tillery          =  +0.82      256  |   +0.75  835 |   +0.08 1522 |   +5.70 1084 |  Charlotte
1003  Gabriel Landeira          =  +0.82      106  |   +0.53 1027 |   +0.29 1268 |  +12.61  599 |  Georgetown
1004  Jayden Thomas             =  +0.82       87  |   +0.72  852 |   +0.09 1499 |   +2.22 1372 |  North Dakota
1005  Camden Heide              =  +0.82      171  |   +0.61  953 |   +0.20 1375 |  +11.48  675 |  South Carolina
1006  Aaron Hunkin-Claytor      =  +0.81       59  |   +0.18 1452 |   +0.64  831 |  +23.85  134 |  Southern California
1007  B.J. Edwards              =  +0.81      192  |   +0.94  659 |   -0.13 1821 |   +8.48  889 |  Oklahoma
1008  Sean Logan                =  +0.81      215  |   -0.86 2615 |   +1.67  165 |   +7.08  986 |  Saint Joseph's
1009  Alliou Fall               =  +0.81      126  |   -0.85 2606 |   +1.66  168 |   +5.13 1129 |  Iona
1010  Drew Scharnowski          =  +0.81       59  |   +0.66  913 |   +0.15 1435 |  +11.98  642 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Isaiah Sy                 =  +0.81      168  |   -0.79 2550 |   +1.60  186 |   +9.03  851 |  San Diego St.
1012  Kalu Anya                 =  +0.80      113  |   +0.38 1198 |   +0.42 1086 |  +15.55  418 |  Virginia
1013  Josh Omojafo              =  +0.80      175  |   +0.82  768 |   -0.01 1649 |   +8.42  893 |  South Fla.
1014  Macon Emory               =  +0.80      146  |   +0.35 1247 |   +0.45 1051 |   +8.47  890 |  Tulsa
1015  Dylan James               =  +0.80      159  |   -1.01 2733 |   +1.81  126 |  +17.28  336 |  George Washington
1016  Griffen Goodbary          =  +0.80       62  |   -0.12 1781 |   +0.92  570 |  +10.40  759 |  Drake
1017  Panagiotis Pagonis        =  +0.80      191  |   +0.49 1077 |   +0.31 1242 |   +1.55 1436 |  Drexel
1018  Jay Rodgers               =  +0.80       80  |   +0.11 1516 |   +0.68  789 |  +12.65  595 |  Penn St.
1019  Marcis Ponder             =  +0.80      156  |   +0.87  726 |   -0.07 1748 |  +18.60  279 |  Florida St.
1020  Vernon Collins Jr.        =  +0.80       81  |   +0.18 1448 |   +0.62  856 |   +1.47 1444 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Dwayne Wimbley, Jr.       =  +0.79      190  |   -0.70 2429 |   +1.49  230 |   +6.65 1011 |  Massachusetts
1022  Zach Clemence             =  +0.79      171  |   +1.22  473 |   -0.43 2185 |  +10.77  723 |  Texas A&M
1023  Iyran Francis Jr.         =  +0.79      137  |   +0.74  839 |   +0.05 1560 |   +8.67  879 |  Louisiana Tech
1024  Tyler Behrend             =  +0.79      124  |   +0.67  901 |   +0.12 1473 |  +14.96  451 |  Grand Canyon
1025  Mert Kocagozoglu          =  +0.79       84  |   +1.31  422 |   -0.52 2296 |   -2.83 1844 |  Bucknell
1026  Daniel Jacobsen           =  +0.79      209  |   +0.98  622 |   -0.20 1907 |   +8.91  864 |  Purdue
1027  Chris Riddle              =  +0.79       91  |   +0.92  676 |   -0.14 1832 |   +1.19 1467 |  Toledo
1028  Andrija Vukovic           =  +0.79       74  |   +1.15  503 |   -0.36 2117 |  +19.31  263 |  George Washington
1029  Jason Fontenet II         =  +0.78      187  |   +0.14 1492 |   +0.65  816 |  +14.32  492 |  Rhode Island
1030  Jackson Holt              =  +0.78       97  |   -0.54 2261 |   +1.32  298 |   -0.40 1606 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Carter Bjerke             =  +0.78      252  |   +0.98  623 |   -0.20 1915 |   +4.03 1226 |  St. Thomas (MN)
1032  Kendrick De Luna          =  +0.78       77  |   -0.02 1665 |   +0.80  687 |   +4.73 1167 |  Cal St. Fullerton
1033  Isaac Davis               =  +0.78      166  |   +0.84  751 |   -0.06 1708 |   +3.42 1269 |  Utah Valley
1034  Chaz Watson               =  +0.78      176  |   +0.46 1099 |   +0.32 1233 |   +4.87 1152 |  Arkansas St.
1035  Brandon Garrison          =  +0.78      158  |   +1.56  287 |   -0.78 2557 |  +11.13  699 |  Alabama
1036  Peteris Pinnis            =  +0.77       92  |   +0.06 1572 |   +0.71  763 |  +17.84  319 |  Oregon St.
1037  Chase Martin              =  +0.77      133  |   -0.09 1745 |   +0.86  617 |   +1.88 1405 |  Oral Roberts
1038  Antione West              =  +0.77      194  |   +0.72  851 |   +0.05 1574 |   +8.85  866 |  Purdue
1039  Izaiah Pasha              =  +0.77      160  |   +0.21 1402 |   +0.55  935 |   +8.75  873 |  Duquesne
1040  Dominykas Daubaris        =  +0.77       81  |   +0.36 1222 |   +0.40 1114 |  +15.42  427 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Carlos Medlock Jr.        =  +0.77       87  |   +0.64  932 |   +0.13 1464 |  +15.32  437 |  Michigan St.
1042  LJ Hackman                =  +0.77      145  |   +0.76  822 |   +0.01 1626 |   -0.55 1625 |  Western Ky.
1043  Jack Janicki              =  +0.77      104  |   +0.51 1048 |   +0.26 1303 |  +13.54  543 |  Wisconsin
1044  Curtis Williams Jr.       =  +0.77      183  |   -0.09 1741 |   +0.85  628 |  +10.50  754 |  High Point
1045  Jacob Dar                 =  +0.77      256  |   +0.42 1157 |   +0.35 1183 |   +1.26 1458 |  Rice
1046  Brant Byers               =  +0.76      171  |   -0.22 1907 |   +0.98  509 |   +8.02  920 |  Penn St.
1047  Billy Smith               =  +0.76      163  |   +0.99  616 |   -0.23 1951 |   +1.66 1422 |  IU Indy
1048  Terry McMorris            =  +0.76      121  |   +0.49 1078 |   +0.27 1291 |  +10.47  755 |  San Diego
1049  Tyler Doyle               =  +0.76      266  |   +0.89  700 |   -0.13 1826 |   -8.00 2264 |  Bellarmine
1050  Terrence Brown            =  +0.76      192  |   +0.14 1490 |   +0.62  853 |   +8.08  914 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Bryce Heard               =  +0.76      194  |   +0.00 1640 |   +0.75  726 |   +9.71  799 |  Wichita St.
1052  CHRIS.JONES               =  +0.76       71  |   +0.07 1569 |   +0.69  778 |  +11.48  674 |  Georgia St.
1053  Ben Oosterbaan            =  +0.76      194  |   -0.40 2108 |   +1.15  389 |   +8.21  909 |  San Francisco
1054  Elijah Moore              =  +0.76      133  |   +0.75  827 |   +0.00 1631 |   -0.06 1580 |  McNeese
1055  Leon Bond III             =  +0.75       65  |   -0.19 1874 |   +0.94  546 |   +7.46  958 |  Iowa St.
1056  Jayden Tyler              =  +0.75      102  |   +0.19 1436 |   +0.56  925 |   +0.00 1569 |  Youngstown St.
1057  Teagan Moore              =  +0.74      176  |   +0.05 1584 |   +0.69  779 |   -0.65 1637 |  Western Ky.
1058  Blake Nettles             =  +0.74       90  |   +0.23 1390 |   +0.51  983 |   -5.77 2073 |  Jackson St.
1059  Filip Petkovski           =  +0.74      155  |   +0.75  833 |   -0.01 1643 |   +4.30 1199 |  UT Martin
1060  Matthieu Biembongo        =  +0.74      102  |   -1.24 2900 |   +1.98   90 |   +0.21 1551 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Damarien Yates            =  +0.74       76  |   -0.02 1666 |   +0.75  727 |   -1.59 1725 |  North Ala.
1062  Frederik Erichsen         =  +0.74      221  |   -0.44 2164 |   +1.18  369 |   -0.90 1665 |  Radford
1063  Jayden Pretty             =  +0.74       93  |   +0.02 1623 |   +0.71  758 |   +0.43 1529 |  South Carolina St.
1064  Jackson Hicke             =  +0.74      267  |   -0.58 2300 |   +1.31  301 |   +1.51 1440 |  Princeton
1065  Trap Johnson              =  +0.73      211  |   -0.25 1943 |   +0.99  505 |   +2.07 1386 |  VMI
1066  Mier Panoam               =  +0.73      221  |   +0.90  694 |   -0.16 1855 |   +4.84 1154 |  UT Arlington
1067  Emmanuel Innocenti        =  +0.73      100  |   +0.61  958 |   +0.12 1468 |  +10.28  767 |  Arizona St.
1068  Dominykas Pleta           =  +0.73      135  |   +0.21 1405 |   +0.52  971 |   +9.13  842 |  Iowa St.
1069  Terrell Wright            =  +0.73       95  |   +0.41 1161 |   +0.32 1227 |   -0.53 1621 |  UTRGV
1070  Karter Knox               =  +0.73      197  |   +0.83  758 |   -0.09 1768 |   +7.99  923 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Jaylin Stewart            =  +0.73       83  |   +0.94  656 |   -0.21 1926 |   +4.71 1169 |  SMU
1072  Oscar Goodman             =  +0.73       65  |   +0.43 1137 |   +0.30 1255 |  +12.60  600 |  Michigan
1073  Amaree Abram              =  +0.73      180  |   -0.16 1828 |   +0.89  600 |   +1.58 1431 |  Drexel
1074  DeShawn Harris-Smith      =  +0.73      200  |   +0.30 1313 |   +0.43 1081 |   -2.98 1856 |  Delaware
1075  Ryan Beasley              =  +0.73      238  |   +0.74  841 |   -0.01 1645 |   +7.60  951 |  Washington
1076  Semaj Stampley            =  +0.73      133  |   +1.65  252 |   -0.92 2682 |   +5.53 1095 |  South Dakota St.
1077  Musa Sagnia               =  +0.72       71  |   +0.23 1384 |   +0.49 1007 |  +17.60  323 |  Virginia Tech
1078  Lazerek Houston           =  +0.72      226  |   +1.51  310 |   -0.79 2569 |   +0.90 1489 |  Washington St.
1079  Augusto Cassia            =  +0.72      150  |   -0.97 2699 |   +1.69  154 |  +11.96  645 |  UTEP
1080  Bo Ogden                  =  +0.72       97  |   +0.39 1196 |   +0.33 1207 |  +21.55  197 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Spencer Ahrens            =  +0.72      262  |   +2.03  136 |   -1.31 2958 |   +9.37  824 |  Boise St.
1082  Zander Carter             =  +0.72      253  |   +0.79  799 |   -0.07 1743 |   +2.49 1345 |  Liberty
1083  Zach Halligan             =  +0.72      130  |   -0.29 1979 |   +1.01  488 |   +7.71  943 |  Akron
1084  Clyde Walters             =  +0.71       91  |   -0.11 1774 |   +0.82  659 |  +12.27  625 |  Providence
1085  Dennis Parker, Jr.        =  +0.71      110  |   +1.45  346 |   -0.74 2514 |   +9.20  834 |  Kansas
1086  Parker Friedrichsen       =  +0.71       79  |   +0.20 1427 |   +0.51  981 |  +12.67  592 |  Washington
1087  Antoine Lorick III        =  +0.71      143  |   +0.06 1574 |   +0.65  811 |   -2.57 1823 |  Buffalo
1088  Siebe Ledegen             =  +0.71      163  |   +1.06  557 |   -0.35 2111 |   +5.50 1098 |  Ohio
1089  Fabian Flores             =  +0.71      125  |   -1.17 2857 |   +1.88  109 |  +13.42  553 |  DePaul
1090  Skyy Clark                =  +0.71      267  |   +0.81  779 |   -0.10 1778 |  +15.95  399 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Mohammad Habhab           =  +0.70      148  |   +0.36 1229 |   +0.35 1186 |   +5.13 1128 |  Eastern Mich.
1092  AJ Levine                 =  +0.70       78  |   -0.14 1804 |   +0.84  644 |   +4.09 1221 |  Penn
1093  Phat Phat Brooks          =  +0.70      178  |   +1.19  488 |   -0.49 2256 |   -2.05 1767 |  Central Mich.
1094  Amadou Doumbia            =  +0.70      169  |   -0.10 1763 |   +0.80  684 |   +5.30 1112 |  Arkansas St.
1095  Jayden Dawson             =  +0.70      183  |   -0.02 1669 |   +0.72  755 |   +3.93 1238 |  Loyola Chicago
1096  Kaia Isaac                =  +0.70      144  |   -0.26 1951 |   +0.96  531 |   -1.14 1683 |  Portland
1097  Matt Able                 =  +0.70      182  |   +1.20  486 |   -0.50 2271 |   +8.08  915 |  North Carolina
1098  Kyrone Alexander          =  +0.69      249  |   -0.16 1833 |   +0.86  626 |   +3.57 1263 |  Boston U.
1099  Chendall Weaver           =  +0.69      122  |   +0.96  645 |   -0.26 1995 |  +16.21  389 |  Houston
1100  Jaden Matingou            =  +0.69      109  |   -0.16 1838 |   +0.86  623 |   +5.12 1130 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Malik Reneau              =  +0.69      147  |   +0.62  948 |   +0.07 1529 |  +13.73  533 |  Miami (FL)
1102  Ethan Lin                 =  +0.69      181  |   +1.24  463 |   -0.55 2327 |   +3.29 1275 |  Penn
1103  Tamiel Green              =  +0.69      109  |   +0.88  706 |   -0.20 1906 |   -4.05 1941 |  Northern Ariz.
1104  Oliver Kanden             =  +0.68       98  |   +1.72  232 |   -1.04 2793 |   +3.00 1298 |  Pepperdine
1105  Terrence Hill Jr.         =  +0.68      206  |   -0.94 2675 |   +1.62  179 |   +9.66  803 |  Tennessee
1106  TJ Burch                  =  +0.68      140  |   -0.11 1765 |   +0.78  693 |   +4.00 1228 |  Utah
1107  Tahaad Pettiford          =  +0.67      176  |   +0.95  653 |   -0.27 2007 |   +6.07 1053 |  Auburn
1108  Vincent Neugebauer        =  +0.67      147  |   -0.02 1673 |   +0.69  772 |   +3.52 1266 |  Belmont
1109  Baron Walker              =  +0.67       61  |   +0.17 1464 |   +0.50  994 |  +13.19  571 |  Butler
1110  Maxim Logue               =  +0.67       87  |   -0.30 1990 |   +0.97  520 |   +5.02 1141 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Conrad Luczynski          =  +0.67      131  |   +0.44 1120 |   +0.22 1346 |   -2.27 1787 |  Central Mich.
1112  RJ Johnson                =  +0.67      200  |   +0.15 1481 |   +0.52  974 |   +6.19 1048 |  Mississippi St.
1113  Isaiah Barganier          =  +0.67       78  |   -0.04 1693 |   +0.70  768 |   -7.15 2189 |  Alabama St.
1114  Eetu Heinonen             =  +0.67       65  |   -0.27 1964 |   +0.94  548 |  +14.87  458 |  Davidson
1115  Chuck Bailey III          =  +0.66      144  |   +0.56 1002 |   +0.11 1484 |   -0.36 1601 |  Delaware
1116  Alex Zakheim              =  +0.66       94  |   +0.97  640 |   -0.31 2056 |   +6.58 1018 |  Boston U.
1117  Aidan Rice                =  +0.66      112  |   +0.24 1378 |   +0.42 1087 |   +1.76 1413 |  UC Riverside
1118  Alexander Leeth           =  +0.65      117  |   -0.27 1960 |   +0.92  566 |   +1.40 1449 |  Rice
1119  Antoine Hurns             =  +0.65       77  |   -0.56 2288 |   +1.22  357 |  +11.25  694 |  N.C. A&T
1120  Marqui Worthy             =  +0.65      163  |   +1.11  527 |   -0.46 2224 |   +9.37  823 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Isaiah Brown              =  +0.65      101  |   +0.63  936 |   +0.02 1611 |   +9.07  846 |  Florida
1122  Amael L'Etang             =  +0.65      199  |   +0.18 1445 |   +0.47 1035 |   +5.35 1110 |  Dayton
1123  Ethan Sabec               =  +0.65       78  |   -0.06 1721 |   +0.71  760 |   +6.14 1050 |  Princeton
1124  Ofri Naveh                =  +0.65      208  |   +0.47 1095 |   +0.18 1399 |   +2.19 1375 |  Middle Tenn.
1125  Jovan Milicevic           =  +0.65      201  |   -0.45 2176 |   +1.10  430 |   +8.95  860 |  Xavier
1126  Trent Perry               =  +0.64       94  |   +1.64  256 |   -1.00 2761 |  +10.76  724 |  Kansas
1127  Maximo Adams              =  +0.64      165  |   -0.01 1664 |   +0.65  808 |   +9.00  854 |  North Carolina
1128  Brayden Boe               =  +0.64       87  |   +0.46 1106 |   +0.18 1400 |  +20.85  216 |  Utah St.
1129  Dusan Makitan             =  +0.64      196  |   +1.30  427 |   -0.66 2434 |   +4.73 1166 |  Ohio
1130  Brock Mendoza             =  +0.63       85  |   +0.52 1042 |   +0.11 1478 |   +1.11 1473 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Tajuan Simpkins           =  +0.63      157  |   +1.30  430 |   -0.67 2440 |   +7.26  969 |  Mississippi St.
1132  Cameron Jackson           =  +0.63      132  |   +1.58  276 |   -0.95 2716 |   +1.47 1445 |  Radford
1133  Christian Reeves          =  +0.63       83  |   +1.19  489 |   -0.56 2341 |  +15.05  446 |  Kansas
1134  Cade Phillips             =  +0.62       65  |   -0.19 1869 |   +0.81  675 |  +26.37   84 |  Texas A&M
1135  Shey Eberwein             =  +0.62      133  |   +0.65  922 |   -0.03 1668 |   +1.93 1398 |  UTSA
1136  Gabe Cupps                =  +0.62      174  |   +0.44 1125 |   +0.18 1396 |   +5.71 1081 |  UIC
1137  Armon Almuttar            =  +0.62       76  |   +0.06 1578 |   +0.56  917 |   -2.62 1826 |  Northwestern St.
1138  Jalyn Collingwood         =  +0.62       90  |   +0.33 1278 |   +0.29 1262 |   +9.00  855 |  Mississippi St.
1139  Jemai Lake                =  +0.62      120  |   +0.72  857 |   -0.10 1773 |  +17.06  344 |  Oregon St.
1140  Pop Isaacs                =  +0.62      198  |   +0.50 1063 |   +0.12 1472 |   +8.23  907 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Chike Ndefo               =  +0.62      113  |   -1.92 3147 |   +2.54   22 |   +8.42  891 |  Towson
1142  Ryan Lafferty             =  +0.62       90  |   +0.57  988 |   +0.04 1576 |   -0.93 1669 |  Idaho
1143  Hamad Mousa               =  +0.62      162  |   +1.59  273 |   -0.98 2743 |   -6.46 2133 |  Cal Poly
1144  Xander Pintelon           =  +0.62      119  |   -0.32 2009 |   +0.93  557 |   +8.10  912 |  Wake Forest
1145  TJ Power                  =  +0.61      295  |   +0.16 1475 |   +0.46 1044 |   +0.93 1483 |  Penn
1146  Dallas Thomas             =  +0.61      157  |   +0.83  759 |   -0.21 1925 |   +5.45 1101 |  Clemson
1147  Jevon Hill                =  +0.61      153  |   +1.10  539 |   -0.49 2254 |   +9.53  815 |  San Diego
1148  DaKari Spear              =  +0.61      104  |   -1.51 3042 |   +2.12   64 |  +18.69  277 |  Texas Tech
1149  Gabe Weis                 =  +0.60       84  |   +0.75  828 |   -0.15 1843 |   +1.07 1476 |  Western Ky.
1150  Jordan Clayton            =  +0.60      189  |   +0.30 1306 |   +0.30 1259 |   +5.29 1114 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Jaen Chatman              =  +0.60       60  |   +0.81  780 |   -0.21 1920 |  +16.73  365 |  Rhode Island
1152  Sader Servilus            =  +0.60       64  |   +0.32 1281 |   +0.27 1290 |   +6.75  999 |  Valparaiso
1153  Alex Couto                =  +0.60       59  |   -0.05 1705 |   +0.64  822 |   +5.41 1107 |  Oral Roberts
1154  Ryan Heath                =  +0.60       59  |   +0.50 1059 |   +0.10 1494 |  +12.37  614 |  St. Bonaventure
1155  Jasai Miles               =  +0.60      226  |   +0.36 1223 |   +0.23 1337 |   +5.10 1133 |  LMU (CA)
1156  Tristan Hankins           =  +0.60      223  |   +0.66  909 |   -0.07 1728 |   +4.34 1195 |  UT Arlington
1157  Christian King            =  +0.59      145  |   +0.79  798 |   -0.20 1909 |   +2.03 1387 |  Montana St.
1158  Ethan Kizer               =  +0.59       94  |   +0.27 1340 |   +0.32 1218 |   +4.24 1207 |  South Dakota
1159  Adlan Elamin              =  +0.59       82  |   +0.36 1230 |   +0.23 1338 |  +10.93  711 |  Cincinnati
1160  AJ Clark                  =  +0.58       78  |   +0.33 1272 |   +0.25 1308 |   +3.70 1258 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Josh Ahayere              =  +0.58      183  |   +0.87  730 |   -0.28 2022 |   +0.86 1491 |  Colgate
1162  Finley Bizjack            =  +0.58      181  |   +0.80  784 |   -0.22 1942 |   +8.60  883 |  West Virginia
1163  Boogie Fland              =  +0.58      121  |   +0.31 1294 |   +0.27 1294 |   +3.93 1239 |  Florida
1164  Benny Gealer              =  +0.58      186  |   +0.22 1397 |   +0.36 1166 |   +5.56 1093 |  UIC
1165  Joe Hurlburt              =  +0.58      159  |   +0.81  773 |   -0.23 1959 |   +0.68 1506 |  The Citadel
1166  Louie Semona              =  +0.58       73  |   +0.99  618 |   -0.41 2167 |   +2.53 1338 |  Illinois St.
1167  ROBBIE.AVILA              =  +0.58       70  |   +0.92  677 |   -0.34 2091 |   +2.90 1312 |  TCU
1168  Omaha Biliew              =  +0.57       65  |   +0.68  893 |   -0.10 1784 |  +17.98  310 |  Grand Canyon
1169  Eric Michaels             =  +0.57      160  |   +0.03 1613 |   +0.54  957 |   +3.52 1265 |  American
1170  Lance Waddles             =  +0.57      231  |   +1.50  319 |   -0.93 2695 |   -1.71 1736 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Sayon Keita               =  +0.57      137  |   +1.07  556 |   -0.50 2268 |   +7.21  976 |  North Carolina
1172  Malik Shackleford         =  +0.56       75  |   +0.40 1177 |   +0.16 1425 |   -9.16 2364 |  Coppin St.
1173  Je'Shawn Stevenson        =  +0.56      235  |   +0.88  713 |   -0.31 2064 |   +0.90 1488 |  North Texas
1174  Tristan Gross             =  +0.56      225  |   -0.42 2137 |   +0.98  513 |   -1.42 1709 |  Radford
1175  Milan Momcilovic          =  +0.56      232  |   +0.85  734 |   -0.30 2041 |   +2.76 1317 |  Kentucky
1176  Jah Hatchett              =  +0.56      171  |   +0.42 1147 |   +0.13 1451 |   +4.96 1145 |  Fairfield
1177  Max Green                 =  +0.56      173  |   +0.03 1606 |   +0.52  968 |   +5.95 1067 |  Col. of Charleston
1178  Noah Cleveland            =  +0.56      132  |   +0.03 1620 |   +0.53  964 |   -0.40 1607 |  Illinois St.
1179  Dwayne Pierce             =  +0.56      203  |   +0.57  992 |   -0.01 1648 |   -3.54 1903 |  Grambling
1180  Kiyan Anthony             =  +0.55      162  |   +0.39 1185 |   +0.16 1426 |   +6.89  994 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Anthony Nimani            =  +0.55      165  |   -0.00 1654 |   +0.56  933 |   +3.03 1294 |  Cornell
1182  Marqus Marion             =  +0.55      160  |   -0.17 1848 |   +0.72  746 |   -0.02 1574 |  ETSU
1183  Erik Makke                =  +0.55      134  |   +0.98  625 |   -0.43 2183 |   +4.76 1164 |  SFA
1184  Jordan Smith Jr           =  +0.55      173  |   +0.90  685 |   -0.35 2110 |   +6.68 1005 |  Arkansas
1185  Cayden Vasko              =  +0.55       61  |   +0.28 1333 |   +0.27 1292 |  +11.86  655 |  UCF
1186  Jalen Wilson              =  +0.55      124  |   -0.58 2305 |   +1.13  407 |   -1.27 1696 |  UNI
1187  Colin White               =  +0.55       93  |   +0.21 1415 |   +0.34 1194 |   +6.57 1020 |  Akron
1188  Mookie Cook               =  +0.55      138  |   +0.49 1070 |   +0.05 1554 |   +5.71 1082 |  San Jose St.
1189  Yoav Berman               =  +0.55      208  |   +0.60  963 |   -0.06 1713 |   +5.65 1088 |  Duquesne
1190  Jackson Rasmussen         =  +0.55       76  |   +0.22 1394 |   +0.32 1222 |  +18.43  287 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Charles Johnston          =  +0.54      188  |   +1.81  194 |   -1.27 2940 |   +6.73 1002 |  Furman
1192  Massamba Diop             =  +0.54      155  |   +0.63  937 |   -0.09 1766 |   +9.25  831 |  Gonzaga
1193  Kaden Johnson             =  +0.54      124  |   -0.10 1757 |   +0.64  828 |   +2.59 1333 |  Eastern Mich.
1194  Jaxson Terry              =  +0.54       58  |   +0.30 1311 |   +0.24 1328 |   +5.51 1096 |  Boston U.
1195  Brad Longcor III          =  +0.54      220  |   +0.57  996 |   -0.03 1669 |   +6.41 1028 |  Santa Clara
1196  Issac Williamson          =  +0.54      153  |   -0.84 2592 |   +1.37  275 |   +2.33 1361 |  UNLV
1197  Jean Lafleur              =  +0.54       82  |   +0.31 1288 |   +0.22 1351 |  -12.19 2565 |  ULM
1198  Hudson Mayes              =  +0.53      179  |   +1.40  367 |   -0.87 2639 |   +9.32  827 |  New Mexico
1199  Hudson Franz              =  +0.53      255  |   +0.14 1488 |   +0.39 1125 |   -1.57 1724 |  Maine
1200  Isaiah Malone             =  +0.53      160  |   +0.97  633 |   -0.44 2208 |   +3.11 1287 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Diego Garavaglia          =  +0.53       80  |   +0.67  898 |   -0.14 1834 |  +14.05  512 |  Rutgers
1202  David Fuchs               =  +0.53      138  |   +0.45 1116 |   +0.08 1515 |   +5.76 1075 |  Clemson
1203  Dylan Ducommun            =  +0.53      152  |   +0.05 1592 |   +0.48 1016 |   -4.76 1990 |  Buffalo
1204  Joson Sanon               =  +0.53      130  |   +0.82  769 |   -0.29 2034 |   +9.65  806 |  West Virginia
1205  Will McClendon            =  +0.53      141  |   +0.59  971 |   -0.07 1732 |   +3.91 1241 |  Pepperdine
1206  Madden Collins            =  +0.52      236  |   +1.34  401 |   -0.82 2596 |   +2.73 1319 |  American
1207  Andrew Osasuyi            =  +0.52       83  |   -0.25 1938 |   +0.77  708 |   +9.19  835 |  Georgia
1208  Michael Parrotta          =  +0.52       90  |   -0.12 1787 |   +0.64  824 |   +1.78 1412 |  Quinnipiac
1209  Douglas Langford          =  +0.52      130  |   -0.04 1697 |   +0.56  932 |   +9.87  786 |  Columbia
1210  Chase Walker              =  +0.52      113  |   +1.75  220 |   -1.23 2910 |   +0.70 1504 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  LeJuan Watts              =  +0.52      197  |   +0.74  840 |   -0.22 1943 |   +7.85  936 |  Washington
1212  Petar Majstorovic         =  +0.52      172  |   +1.00  609 |   -0.49 2250 |   +2.64 1328 |  Pepperdine
1213  Anthony Isaac Jr.         =  +0.52      134  |   +0.02 1628 |   +0.50 1001 |   +1.17 1469 |  Purdue Fort Wayne
1214  Jacob Patrick             =  +0.51       62  |   +0.81  776 |   -0.30 2046 |  +12.40  612 |  SMU
1215  Andrew Ball               =  +0.51      126  |   +0.43 1138 |   +0.08 1514 |   +4.13 1214 |  Richmond
1216  Abdullah Ahmed            =  +0.51      111  |   -1.33 2957 |   +1.84  120 |   +6.41 1027 |  Massachusetts
1217  Kylan Howze               =  +0.51      137  |   -0.12 1783 |   +0.63  839 |   +5.91 1070 |  Old Dominion
1218  Jed Miller                =  +0.51      182  |   +0.69  876 |   -0.18 1891 |   +1.07 1477 |  Montana St.
1219  Robert Vaihola            =  +0.51      215  |   +0.45 1109 |   +0.05 1552 |   +7.22  974 |  San Jose St.
1220  Derrion Reid              =  +0.51      190  |   +0.31 1295 |   +0.20 1377 |   +9.11  844 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Tama Isaac                =  +0.51      159  |   -0.52 2244 |   +1.02  482 |   -0.25 1591 |  UC Irvine
1222  Harris Reynolds           =  +0.51       66  |   -0.08 1737 |   +0.59  882 |   +7.94  925 |  Clemson
1223  Taj Manning               =  +0.50      105  |   -0.05 1706 |   +0.55  943 |  +10.66  731 |  Iowa St.
1224  Anton Strelnikov          =  +0.50      114  |   +0.41 1166 |   +0.09 1502 |   +5.24 1119 |  Dartmouth
1225  Nigel James Jr.           =  +0.50      204  |   -1.71 3100 |   +2.21   49 |   +8.05  917 |  Marquette
1226  Bryson Lucas              =  +0.50      214  |   +1.95  159 |   -1.46 3021 |   -2.25 1784 |  FGCU
1227  Dominic Pangonis          =  +0.49      111  |   +0.73  847 |   -0.24 1966 |  +11.55  668 |  Wright St.
1228  Dontae Russo-Nance        =  +0.49       73  |   +0.13 1495 |   +0.36 1165 |  +10.63  736 |  Pepperdine
1229  Julian Adigun             =  +0.49       68  |   +0.03 1607 |   +0.46 1050 |   -0.64 1632 |  Harvard
1230  Isaiah Henry              =  +0.49      215  |   +0.79  803 |   -0.30 2047 |   -8.06 2271 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Chris Mubiru              =  +0.49      132  |   +0.61  952 |   -0.13 1824 |   +8.99  857 |  Houston Christian
1232  Rashaad Davis             =  +0.48      179  |   +0.67  902 |   -0.18 1892 |   -9.48 2393 |  Southern Utah
1233  Brendan Coyle             =  +0.48      249  |   +0.81  774 |   -0.33 2084 |   +1.31 1455 |  Siena
1234  Lucas Toukam              =  +0.48      186  |   +0.08 1561 |   +0.41 1105 |   -7.99 2263 |  Northern Ariz.
1235  Imanuel Zorgvol           =  +0.48      116  |   -0.18 1854 |   +0.66  803 |   -0.67 1638 |  Hofstra
1236  Al Amadou                 =  +0.48       79  |   +1.09  544 |   -0.61 2384 |   -8.14 2279 |  Milwaukee
1237  Braylon Wenger            =  +0.48      228  |   -0.08 1736 |   +0.56  930 |   +4.90 1150 |  Louisiana Tech
1238  Oliver Junker             =  +0.48       67  |   +0.09 1545 |   +0.39 1132 |   -0.53 1624 |  North Dakota St.
1239  Myles Rigsby              =  +0.47      203  |   -0.88 2627 |   +1.35  281 |   +5.53 1094 |  Tulsa
1240  Adrian Shackleton         =  +0.47      160  |   +0.08 1550 |   +0.39 1131 |   +0.31 1538 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  EJ Walker                 =  +0.47      122  |   +0.19 1432 |   +0.28 1287 |   -0.33 1597 |  Western Ky.
1242  Aaron Goldstein           =  +0.47      124  |   +0.98  629 |   -0.51 2281 |   +2.47 1350 |  South Alabama
1243  Isaiah Mbeng              =  +0.46      166  |   +0.43 1141 |   +0.04 1588 |   -2.30 1791 |  Elon
1244  Eric Acker                =  +0.46      244  |   -0.04 1694 |   +0.50  998 |   -7.03 2180 |  Northern Ky.
1245  Rob Dockery               =  +0.46      142  |   -0.04 1695 |   +0.50 1000 |   +4.20 1211 |  La Salle
1246  Baye Fall                 =  +0.46       75  |   -0.08 1739 |   +0.54  953 |   +4.87 1153 |  Fresno St.
1247  Almar Atlason             =  +0.46      146  |   +0.31 1303 |   +0.15 1432 |   +7.88  932 |  Miami (OH)
1248  Julius Thedford           =  +0.46      139  |   +0.56 1001 |   -0.10 1770 |   +2.98 1302 |  Memphis
1249  Cade Kelderman            =  +0.46      259  |   +0.41 1168 |   +0.05 1557 |   -0.10 1583 |  South Dakota
1250  Brian Harris              =  +0.46       88  |   -0.03 1687 |   +0.49 1008 |   -0.92 1667 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Dean Shepherd             =  +0.45       71  |   +0.76  819 |   -0.31 2058 |   +0.57 1513 |  Delaware St.
1252  Kelvin Odih               =  +0.45      133  |   -0.31 2007 |   +0.77  715 |   +4.23 1208 |  Fordham
1253  Isaiah Sutherland         =  +0.45      141  |   +0.48 1082 |   -0.03 1678 |   -4.67 1983 |  Green Bay
1254  Shane Blakeney            =  +0.45      108  |   +0.39 1186 |   +0.06 1543 |  +13.66  540 |  South Carolina
1255  Malachi Richmond          =  +0.45      112  |   +0.25 1363 |   +0.20 1370 |   -9.18 2367 |  Eastern Wash.
1256  Taye Moore                =  +0.45      138  |   -0.70 2442 |   +1.16  388 |   -0.89 1661 |  Western Ill.
1257  Augustus Gerhart          =  +0.45      171  |   -0.02 1675 |   +0.47 1026 |   +2.84 1315 |  Penn
1258  Tristan Burth             =  +0.45      128  |   -0.74 2489 |   +1.19  362 |   -1.98 1761 |  New Haven
1259  Luke Laczkowski           =  +0.44       74  |   +0.09 1541 |   +0.35 1172 |   +7.10  981 |  Saint Louis
1260  Will James, Jr.           =  +0.44      152  |   -0.53 2252 |   +0.97  525 |   +0.27 1544 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Nick Townsend             =  +0.43      282  |   +0.65  924 |   -0.21 1929 |   +7.70  944 |  Stanford
1262  Francis Chukwudebelu      =  +0.43       76  |   -0.13 1792 |   +0.55  939 |   +6.33 1038 |  Santa Clara
1263  Darius Washington III     =  +0.43      183  |   -0.05 1711 |   +0.48 1018 |   -4.58 1979 |  Coastal Carolina
1264  Jack Graham               =  +0.43      205  |   +0.00 1642 |   +0.42 1085 |   -0.77 1652 |  Marist
1265  Keelan Steele             =  +0.43       65  |   +0.68  883 |   -0.26 1992 |   +1.13 1471 |  Mercer
1266  Gasper Kocevar            =  +0.42       77  |   -0.04 1692 |   +0.46 1041 |   +5.22 1120 |  Howard
1267  Jordan Pyke               =  +0.42      218  |   +0.82  762 |   -0.40 2155 |   +6.29 1040 |  Arkansas St.
1268  Morris Ugusuk             =  +0.42      139  |   +1.36  391 |   -0.94 2697 |   +1.98 1394 |  Stony Brook
1269  Kanye Clary               =  +0.42       89  |   +0.07 1568 |   +0.35 1173 |   +3.50 1267 |  Oklahoma St.
1270  Kany Musungay Tchanda     =  +0.42      125  |   +0.92  674 |   -0.51 2277 |   -3.06 1866 |  Longwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Marcus McDonald           =  +0.42      109  |   +0.50 1056 |   -0.08 1754 |   -7.38 2213 |  LSU New Orleans
1272  Jason Clarke Jr.          =  +0.42      118  |   +0.60  964 |   -0.19 1893 |   +1.90 1402 |  IU Indy
1273  Cam McDaniels             =  +0.42      140  |   +0.07 1563 |   +0.34 1192 |  +13.74  532 |  UTEP
1274  Derrick Green             =  +0.42      123  |   -0.81 2567 |   +1.23  351 |   -3.59 1907 |  Coastal Carolina
1275  Jermaine Washington       =  +0.42      193  |   +0.35 1240 |   +0.06 1539 |   -2.94 1851 |  New Mexico St.
1276  Jasiah Jervis             =  +0.42      181  |   -0.30 1983 |   +0.71  757 |  +11.27  693 |  Michigan St.
1277  Tyler Lundblade           =  +0.42      162  |   -1.18 2861 |   +1.59  191 |  +10.99  708 |  Tennessee
1278  Colin Hardrick            =  +0.41      143  |   +0.54 1022 |   -0.12 1804 |   +1.37 1450 |  NIU
1279  Ayden Johnson             =  +0.41      198  |   +0.14 1493 |   +0.28 1282 |   -1.71 1737 |  Merrimack
1280  Evan Sterck               =  +0.41      120  |   -0.08 1731 |   +0.49 1006 |   -7.67 2241 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Blake Forrest             =  +0.41      153  |   +0.06 1575 |   +0.35 1178 |   -0.15 1585 |  Colgate
1282  Johan Munch               =  +0.41      124  |   +0.09 1544 |   +0.32 1224 |   +9.19  836 |  SMU
1283  Ousseynou Sambe           =  +0.41       94  |   -0.24 1933 |   +0.65  812 |   +2.68 1325 |  UT Martin
1284  Chris Morgan              =  +0.41      105  |   +0.69  875 |   -0.29 2029 |   +2.29 1365 |  Purdue Fort Wayne
1285  Alonzo Clawson-Smith      =  +0.41      171  |   +0.55 1005 |   -0.15 1842 |   -6.64 2150 |  Southeast Mo. St.
1286  AT Manyuon                =  +0.41       99  |   -0.43 2151 |   +0.83  653 |  -10.07 2436 |  Jackson St.
1287  Camden Cerese             =  +0.40       64  |   -0.49 2211 |   +0.89  595 |   +0.52 1520 |  Southern Miss.
1288  Krisnan-Cole Ioane        =  +0.40       83  |   -0.20 1881 |   +0.60  868 |   -8.24 2286 |  UIW
1289  Jaylen Smith              =  +0.40      234  |   +0.54 1014 |   -0.14 1833 |   +1.49 1442 |  Kansas City
1290  Ace Buckner               =  +0.39      252  |   +1.72  234 |   -1.32 2962 |   +3.89 1243 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  KC Ibekwe                 =  +0.39      122  |   -0.58 2303 |   +0.98  517 |   -4.92 2009 |  Portland St.
1292  Tyler Mason               =  +0.39      142  |   -0.26 1946 |   +0.65  813 |   -6.50 2135 |  N.C. Central
1293  Jaion Pitt                =  +0.39      205  |   +0.35 1236 |   +0.04 1587 |   +6.70 1003 |  Pacific
1294  Josiah Sanders            =  +0.39       64  |   +0.42 1152 |   -0.03 1676 |   -6.00 2093 |  Montana
1295  Eren Banks                =  +0.39      178  |   +0.29 1324 |   +0.10 1493 |   +0.00 1570 |  App State
1296  Jeff Nwankwo              =  +0.39      195  |   +0.01 1637 |   +0.38 1140 |   -3.28 1878 |  Youngstown St.
1297  Ty Robinson               =  +0.39      149  |   +0.23 1386 |   +0.16 1430 |   -2.66 1831 |  Central Ark.
1298  Cian Medley               =  +0.39      242  |   -0.75 2502 |   +1.14  401 |   +4.13 1216 |  East Carolina
1299  Donovan Williams Jr.      =  +0.39       89  |   +1.06  559 |   -0.68 2445 |  +10.81  719 |  Georgia
1300  Trevon Lewis              =  +0.38       71  |   +0.09 1547 |   +0.30 1258 |  -12.95 2608 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Roor Akhuar               =  +0.38      132  |   -0.61 2338 |   +0.99  500 |   +5.42 1104 |  Fordham
1302  Arrinten Page             =  +0.38      117  |   -0.25 1934 |   +0.63  838 |   +5.18 1127 |  Providence
1303  Markus Maxwell-Grimes     =  +0.38       84  |   +0.62  944 |   -0.24 1973 |   -2.97 1855 |  Mercyhurst
1304  Jarne Elouna Eyenga       =  +0.38      118  |   +1.12  518 |   -0.74 2522 |   -0.19 1587 |  Rice
1305  Jaden Johnson             =  +0.38      164  |   +1.90  170 |   -1.52 3039 |   -0.84 1656 |  La Salle
1306  Saliou Niang              =  +0.38      209  |   +0.50 1062 |   -0.12 1805 |  +14.90  454 |  LSU
1307  Foday Sheriff             =  +0.38      142  |   +1.75  223 |   -1.37 2980 |   -6.48 2134 |  Chicago St.
1308  Isaiah Williams           =  +0.38      111  |   -0.16 1834 |   +0.54  959 |   +7.12  980 |  Wright St.
1309  Xavier Brown              =  +0.37       67  |   +0.04 1601 |   +0.34 1204 |   +7.23  972 |  UNCW
1310  Boden Williams            =  +0.37      213  |   +0.49 1079 |   -0.11 1796 |   -3.24 1875 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Preston Turner            =  +0.37      131  |   -1.49 3030 |   +1.87  112 |   +1.71 1417 |  UTSA
1312  Jaxson Bell               =  +0.37       66  |   -0.07 1726 |   +0.44 1068 |   +6.12 1051 |  Furman
1313  Emondrek Erkins-Ford      =  +0.37      122  |   +0.37 1211 |   -0.00 1634 |   -1.01 1675 |  Western Ky.
1314  Federico Grani            =  +0.37       89  |   -0.03 1679 |   +0.40 1119 |  +12.37  615 |  New Mexico
1315  Trey Miller               =  +0.37      102  |   -0.03 1688 |   +0.40 1117 |   -6.58 2144 |  Alabama St.
1316  CJ Luster                 =  +0.37      198  |   +1.22  472 |   -0.85 2626 |   +5.81 1074 |  UNCW
1317  Melakih Cunningham        =  +0.37      114  |   +0.60  967 |   -0.23 1950 |   +2.99 1301 |  Missouri St.
1318  Cole Certa                =  +0.37      243  |   +0.75  831 |   -0.39 2137 |   +4.13 1215 |  Clemson
1319  Ronald Jessamy            =  +0.36       97  |   -0.04 1704 |   +0.41 1107 |  +16.85  360 |  Texas St.
1320  Maki Johnson              =  +0.36      141  |   +1.01  600 |   -0.66 2428 |   +2.55 1335 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Matai Baptiste            =  +0.35      129  |   +0.40 1181 |   -0.05 1691 |   +4.00 1229 |  Boston U.
1322  Khani Rooths              =  +0.35      156  |   +0.05 1585 |   +0.30 1253 |   +7.55  954 |  Oklahoma
1323  Collin O'Connor           =  +0.35      122  |   +0.22 1396 |   +0.13 1461 |   +1.71 1416 |  Stony Brook
1324  Angelo Brizzi             =  +0.35       59  |   -0.20 1879 |   +0.55  948 |  +12.97  576 |  North Carolina
1325  Rylie Marshall            =  +0.35       82  |   -0.24 1927 |   +0.59  878 |   -2.44 1808 |  Central Ark.
1326  Caden Pierce              =  +0.35      167  |   -0.26 1952 |   +0.61  863 |   +6.65 1009 |  Purdue
1327  Turk Brown                =  +0.35      161  |   +1.33  408 |   -0.98 2749 |   -2.72 1834 |  FGCU
1328  Christophe Pare           =  +0.35       82  |   -0.51 2240 |   +0.86  622 |   -8.31 2296 |  UIW
1329  Nehemiah Lawrence         =  +0.34      103  |   -0.73 2464 |   +1.07  448 |   -8.54 2316 |  Hampton
1330  Jimmie Williams           =  +0.34      152  |   +0.18 1444 |   +0.16 1427 |   +8.65  880 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Malachi Johnson           =  +0.34      166  |   -0.40 2119 |   +0.75  730 |   -8.66 2325 |  Idaho St.
1332  Jadis Jones               =  +0.34       91  |   -0.31 1998 |   +0.65  810 |  +10.65  734 |  Southern California
1333  Tom Stoiber               =  +0.34       61  |   -0.73 2467 |   +1.07  453 |   +9.62  809 |  Davidson
1334  Tahlan Pettway            =  +0.34      229  |   +1.83  186 |   -1.49 3034 |   +5.59 1092 |  UNCW
1335  Martay Barnes             =  +0.34       97  |   +0.38 1200 |   -0.05 1694 |  +16.70  367 |  Florida St.
1336  Aidan McDowell            =  +0.34      191  |   -0.10 1750 |   +0.43 1077 |   -6.04 2099 |  Sam Houston
1337  Tylis Jordan              =  +0.34      265  |   +1.32  419 |   -0.98 2748 |   +9.53  814 |  Georgia Tech
1338  Cam Scott                 =  +0.34      210  |   +1.64  259 |   -1.30 2956 |   -0.03 1575 |  Temple
1339  Evan Chatman              =  +0.33      133  |   -1.38 2983 |   +1.72  150 |  +10.66  732 |  Baylor
1340  Kyle Jorgensen            =  +0.33      195  |   +0.26 1352 |   +0.07 1526 |   +1.81 1411 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Bilal Abdur-Rahman        =  +0.33      102  |   -0.38 2091 |   +0.71  764 |   +2.74 1318 |  Alabama A&M
1342  Rashad King               =  +0.33      289  |   +0.48 1083 |   -0.15 1849 |   -5.06 2021 |  Northeastern
1343  Evan Boisdur              =  +0.33      142  |   +0.50 1057 |   -0.17 1875 |   -2.38 1797 |  Abilene Christian
1344  James Brown               =  +0.33      193  |   +0.43 1135 |   -0.10 1785 |   -0.12 1584 |  Howard
1345  Jaylen Benard             =  +0.33      224  |   +0.24 1376 |   +0.09 1508 |   -0.89 1662 |  Longwood
1346  Semetri (TT) Carr         =  +0.33      134  |   +0.44 1121 |   -0.12 1802 |   +8.07  916 |  California
1347  Chace Holley              =  +0.32      124  |   +0.19 1430 |   +0.13 1457 |   +7.93  926 |  San Diego
1348  Tony Williams             =  +0.32      172  |   -0.05 1708 |   +0.37 1150 |   +4.42 1187 |  Fairfield
1349  Madison Durr              =  +0.32      165  |   +0.21 1408 |   +0.11 1480 |  -10.18 2441 |  Monmouth
1350  Kaan Onat                 =  +0.32      143  |   -0.02 1676 |   +0.35 1189 |   +2.85 1314 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Rory Hawke                =  +0.32       92  |   +1.05  563 |   -0.73 2512 |  +13.40  555 |  Saint Mary's (CA)
1352  Alex Egbuonu              =  +0.32       79  |   +0.33 1267 |   -0.02 1656 |  +11.47  677 |  Marquette
1353  Jorke Aav                 =  +0.32      106  |   -0.62 2349 |   +0.94  550 |   -0.35 1600 |  Longwood
1354  Josiah Cunningham         =  +0.31      129  |   +0.21 1413 |   +0.11 1485 |   +9.72  796 |  Columbia
1355  Kenyon DeMuynck           =  +0.31      153  |   +0.22 1395 |   +0.09 1503 |   -8.92 2351 |  Idaho St.
1356  JRob Croy                 =  +0.31      149  |   +1.24  461 |   -0.93 2689 |  +14.22  497 |  Arizona St.
1357  KiJan Robinson            =  +0.31       73  |   +0.36 1224 |   -0.05 1702 |   +2.51 1342 |  Binghamton
1358  Josh Pickett              =  +0.31      173  |   -0.72 2454 |   +1.03  478 |   -4.84 2001 |  LIU
1359  Lathan Sommerville        =  +0.31      112  |   +0.34 1257 |   -0.03 1677 |   +6.09 1052 |  Washington
1360  Keoni Sacco               =  +0.31       69  |   +1.00  607 |   -0.69 2474 |   +7.68  946 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Dean Hogans               =  +0.31       97  |   +0.31 1300 |   +0.00 1632 |   +1.64 1424 |  American
1362  Jhett Carter              =  +0.31      141  |   +1.66  249 |   -1.36 2972 |   -0.57 1627 |  Wofford
1363  Abdramane Siby            =  +0.31       91  |   +0.64  933 |   -0.33 2086 |  +10.78  720 |  Syracuse
1364  Dillon Watt               =  +0.31      183  |   +0.38 1209 |   -0.07 1735 |   -1.48 1715 |  Army West Point
1365  Carter Hopoi              =  +0.30      183  |   +0.03 1615 |   +0.27 1293 |   +4.65 1171 |  Valparaiso
1366  Del Jones                 =  +0.30       97  |   -0.90 2643 |   +1.20  359 |   +9.04  850 |  Seton Hall
1367  Howie Keene               =  +0.30      174  |   +0.05 1588 |   +0.25 1310 |   +0.13 1559 |  Montana St.
1368  Josiah Sanders            =  +0.30      198  |   -0.79 2544 |   +1.09  441 |   +1.22 1463 |  Colorado
1369  Harrison Beauchamp        =  +0.30      100  |   +0.87  716 |   -0.58 2348 |   -5.52 2061 |  Central Ark.
1370  Mitchell Taylor           =  +0.30      102  |   -0.71 2443 |   +1.01  489 |   -2.31 1792 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Sheridan Sharp            =  +0.30      201  |   -0.81 2564 |   +1.10  426 |   -7.56 2233 |  Nicholls
1372  Kenyon Giles              =  +0.29      227  |   +0.90  693 |   -0.60 2373 |   +8.80  869 |  Wichita St.
1373  Yvens Paul                =  +0.29      100  |   -0.60 2324 |   +0.89  599 |   -2.41 1803 |  Eastern Ky.
1374  Erich Harding             =  +0.29      132  |   -0.88 2628 |   +1.17  378 |   +3.67 1260 |  Marshall
1375  Matija Samar              =  +0.29      131  |   +0.80  791 |   -0.51 2284 |   +3.09 1289 |  Kansas City
1376  Marvin McGhee IV          =  +0.29      101  |   +1.22  474 |   -0.93 2690 |  +11.12  702 |  UC Santa Barbara
1377  Luke Gray                 =  +0.29      170  |   +0.20 1425 |   +0.09 1506 |   -2.95 1852 |  Oral Roberts
1378  Mikehi Williams           =  +0.29      121  |   -0.00 1649 |   +0.29 1269 |   +2.15 1380 |  Cornell
1379  Damarion Bonds            =  +0.28      123  |   +0.42 1154 |   -0.13 1829 |   -8.51 2313 |  Alabama St.
1380  Mathieu Grujicic          =  +0.28      215  |   +0.26 1350 |   +0.02 1603 |   -2.09 1771 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Jurian Dixon              =  +0.28       63  |   +0.58  983 |   -0.30 2045 |  +16.30  386 |  Virginia
1382  Adam Harakow              =  +0.28      120  |   -0.59 2309 |   +0.87  611 |   +6.66 1008 |  Western Mich.
1383  Rashaud Marshall          =  +0.28      115  |   -0.30 1992 |   +0.58  891 |   -0.68 1640 |  Austin Peay
1384  Dellquan Warren           =  +0.28      108  |   +0.81  778 |   -0.53 2307 |   -1.30 1697 |  McNeese
1385  Eric Parnell              =  +0.28      108  |   +0.75  830 |   -0.47 2235 |   +4.66 1170 |  Georgia St.
1386  Stefan Marjanovic         =  +0.27       64  |   -0.32 2010 |   +0.59  875 |   -6.73 2158 |  Monmouth
1387  Kai Rogers                =  +0.27       95  |   +0.13 1496 |   +0.14 1442 |   +6.59 1015 |  Oklahoma
1388  Cooper Noard              =  +0.27      181  |   +0.71  865 |   -0.44 2198 |   +0.55 1515 |  Samford
1389  Victory Onuetu            =  +0.27       88  |   -1.09 2800 |   +1.36  278 |   +9.78  794 |  Wisconsin
1390  Mikah Ballew              =  +0.27      134  |   +0.50 1060 |   -0.23 1948 |   -4.13 1945 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Sean Cusano               =  +0.27      100  |   +0.89  702 |   -0.62 2391 |   +4.07 1223 |  Chattanooga
1392  Jahki Gupton              =  +0.27       84  |   +1.86  180 |   -1.59 3070 |   -8.02 2266 |  Norfolk St.
1393  Alon Michaeli             =  +0.26      115  |   -0.46 2185 |   +0.72  750 |   +1.70 1418 |  Saint Louis
1394  Hank Alvey                =  +0.26      219  |   +0.42 1150 |   -0.16 1857 |   -0.90 1664 |  Lehigh
1395  Cole Cloer                =  +0.26      171  |   -0.15 1821 |   +0.41 1100 |   +7.68  947 |  Alabama
1396  Vladimir Khryapa          =  +0.26       64  |   -0.07 1724 |   +0.32 1221 |   +2.51 1341 |  UT Martin
1397  Roi Behar                 =  +0.26      210  |   -0.20 1876 |   +0.45 1054 |   -2.86 1847 |  Bryant
1398  Jasiah Cannady            =  +0.26      192  |   -0.81 2566 |   +1.07  455 |   +2.70 1321 |  UMass Lowell
1399  Wyatt DeGraaf             =  +0.25       79  |   -0.34 2035 |   +0.59  877 |   +2.55 1336 |  Brown
1400  Ponce James               =  +0.25      178  |   -1.05 2768 |   +1.30  308 |   +2.94 1311 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Triston Wilson            =  +0.25      194  |   +1.01  602 |   -0.76 2538 |   -7.36 2211 |  Presbyterian
1402  Dontrez Williams          =  +0.25      185  |   +0.33 1277 |   -0.08 1751 |   +2.96 1306 |  UNLV
1403  Devin Williams            =  +0.25      138  |   +0.59  973 |   -0.34 2093 |   +4.08 1222 |  Seton Hall
1404  Milhan Charles            =  +0.25      104  |   +0.31 1299 |   -0.06 1717 |   +4.10 1219 |  Fla. Atlantic
1405  Liutauras Lelevicius      =  +0.25      200  |   +0.90  688 |   -0.66 2427 |   +4.15 1212 |  Clemson
1406  Alex Atkinson             =  +0.24      129  |   -1.31 2941 |   +1.55  202 |   +5.07 1135 |  Towson
1407  Michael Belle             =  +0.24      113  |   +0.46 1103 |   -0.22 1936 |   +3.53 1264 |  VCU
1408  Orlando Lovejoy           =  +0.24      206  |   +0.11 1518 |   +0.12 1467 |   -5.16 2030 |  Green Bay
1409  Olivier Rioux             =  +0.24      110  |   -0.31 2004 |   +0.55  947 |   -0.38 1603 |  UC Irvine
1410  Kaden Magwood             =  +0.24       79  |   -0.46 2188 |   +0.70  771 |   +7.10  982 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Cam Thrower               =  +0.24      118  |   +0.31 1298 |   -0.07 1744 |   -3.47 1894 |  Elon
1412  Jaziah Harper             =  +0.24       79  |   +0.42 1159 |   -0.18 1888 |   -5.22 2033 |  North Dakota St.
1413  Brycen Blaine             =  +0.23      218  |   -1.30 2935 |   +1.53  210 |   +3.83 1245 |  East Carolina
1414  Kaseem Watson             =  +0.23      223  |   -0.85 2609 |   +1.09  440 |   +4.12 1218 |  East Carolina
1415  Bailey Nunn               =  +0.23      111  |   -0.01 1662 |   +0.24 1323 |   +2.42 1354 |  Cal St. Fullerton
1416  Devon Pryor               =  +0.23      132  |   +0.06 1573 |   +0.17 1417 |   -3.26 1876 |  UTRGV
1417  Cauã Pacheco              =  +0.23      181  |   -0.20 1880 |   +0.43 1083 |   -3.50 1896 |  Troy
1418  Carl Daughtery Jr.        =  +0.23      174  |   +0.26 1347 |   -0.04 1683 |   +1.65 1423 |  Kansas City
1419  Tyler Jackson             =  +0.23       63  |   +0.47 1090 |   -0.25 1979 |   -9.58 2402 |  Hampton
1420  Jeremiah Cherry           =  +0.23      198  |   +1.04  581 |   -0.81 2589 |   +6.58 1019 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Tre Powell                =  +0.23       86  |   +0.89  703 |   -0.66 2438 |   -8.61 2323 |  Alabama St.
1422  JaVaughn Hannah           =  +0.22      248  |   +0.93  667 |   -0.70 2489 |   +5.12 1131 |  San Jose St.
1423  Jabez Jenkins             =  +0.22      136  |   -0.06 1717 |   +0.28 1275 |   +1.50 1441 |  Belmont
1424  Aliou Maiga               =  +0.22       78  |   +0.38 1207 |   -0.16 1850 |   +6.07 1054 |  Arkansas St.
1425  Malik Mack                =  +0.22      243  |   +0.21 1412 |   +0.01 1615 |   +3.12 1284 |  Providence
1426  Kalen Garry               =  +0.22       73  |   -0.73 2479 |   +0.95  535 |   +1.10 1475 |  South Dakota St.
1427  Nolan Winter              =  +0.22      173  |   +0.33 1274 |   -0.11 1792 |   +9.16  839 |  Wisconsin
1428  Korbin Dixon              =  +0.22       68  |   -0.56 2287 |   +0.78  694 |   -1.13 1682 |  Elon
1429  Bryce Cofield             =  +0.22      197  |   -0.01 1661 |   +0.23 1341 |   +2.49 1347 |  CSU Bakersfield
1430  Justus McNair             =  +0.22      151  |   -0.03 1691 |   +0.25 1316 |   +3.07 1290 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Andre Mills               =  +0.22      166  |   +0.26 1349 |   -0.05 1693 |   +5.25 1117 |  Maryland
1432  Tyler Wagner              =  +0.21       88  |   -0.35 2056 |   +0.57  912 |   +0.52 1519 |  North Dakota
1433  Dallis Dillard            =  +0.21      132  |   +0.53 1028 |   -0.32 2068 |   -0.91 1666 |  Temple
1434  Simeon Wilcher            =  +0.21      176  |   -0.37 2076 |   +0.58  895 |   +6.39 1031 |  Seton Hall
1435  KJ Martin Jr.             =  +0.21      161  |   +1.08  550 |   -0.87 2638 |   +4.88 1151 |  San Jose St.
1436  Jaden Slaughter           =  +0.21      124  |   +0.44 1122 |   -0.23 1958 |   -2.13 1772 |  Sacred Heart
1437  Karl Poom                 =  +0.21      128  |   +0.95  652 |   -0.74 2523 |   -4.94 2011 |  North Dakota St.
1438  Aaron Clark               =  +0.20      173  |   +0.47 1092 |   -0.27 2003 |   -1.80 1749 |  Little Rock
1439  Corey Chest               =  +0.20       62  |   +0.23 1387 |   -0.03 1672 |   -2.39 1801 |  McNeese
1440  Jaden Jackson             =  +0.20      245  |   +0.48 1089 |   -0.28 2008 |   +2.65 1327 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Deke Cooper Jr            =  +0.20       90  |   +0.39 1195 |   -0.19 1899 |   +3.31 1273 |  Army West Point
1442  Kristian Gonzalez         =  +0.20      135  |   -0.23 1919 |   +0.43 1080 |   -3.80 1925 |  Idaho
1443  RJ Jones                  =  +0.20       85  |   -0.10 1751 |   +0.29 1261 |   +0.08 1564 |  Washington St.
1444  Omer Mayer                =  +0.20      106  |   -0.86 2616 |   +1.06  458 |   +6.40 1030 |  Purdue
1445  Isaiah Walter             =  +0.20      191  |   -0.28 1970 |   +0.48 1025 |   +2.10 1385 |  UMass Lowell
1446  Paul Jones III            =  +0.20      161  |   +0.11 1523 |   +0.09 1505 |   +4.77 1159 |  James Madison
1447  Austin Williford          =  +0.19      191  |   -0.63 2363 |   +0.83  656 |   +5.66 1087 |  Saint Joseph's
1448  Conrad Martinez           =  +0.19      110  |   +0.12 1504 |   +0.07 1534 |   +8.78  871 |  High Point
1449  Blake Buchanan            =  +0.19      134  |   -1.07 2787 |   +1.27  327 |   +7.41  960 |  Iowa St.
1450  Logan Duncomb             =  +0.19      211  |   +1.56  286 |   -1.37 2977 |  +12.72  590 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Peyton Smith              =  +0.19      124  |   -0.68 2404 |   +0.86  618 |   +3.81 1248 |  Fairfield
1452  Devyn Martin              =  +0.18       92  |   -0.24 1928 |   +0.43 1082 |   -1.38 1705 |  Lipscomb
1453  Elijah Duval              =  +0.18      142  |   +0.35 1246 |   -0.17 1861 |   +3.02 1296 |  UAB
1454  Camarion Bead             =  +0.18       61  |   +0.25 1364 |   -0.07 1729 |   -4.45 1970 |  Central Ark.
1455  James O'Donnell           =  +0.18       99  |   -0.14 1813 |   +0.32 1216 |   -2.00 1763 |  Portland
1456  Max Alexander             =  +0.18      152  |   +0.21 1411 |   -0.03 1673 |   +6.63 1013 |  Houston Christian
1457  Courtland Muldrew         =  +0.18      103  |   -0.30 1995 |   +0.48 1015 |  +11.94  646 |  Georgia Tech
1458  Mynor Strong              =  +0.18      251  |   -0.28 1968 |   +0.45 1052 |   -1.56 1721 |  Toledo
1459  Kaden Cooper              =  +0.18      124  |   +0.30 1310 |   -0.12 1809 |   +6.45 1025 |  East Carolina
1460  Peter Da Cruz             =  +0.18       94  |   -0.06 1723 |   +0.24 1326 |   -8.52 2314 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Elijah Gertrude           =  +0.18      160  |   +0.39 1190 |   -0.22 1930 |  +12.71  591 |  Virginia
1462  Mantas Kocanas            =  +0.18      100  |   +0.39 1187 |   -0.22 1934 |   +5.97 1063 |  California
1463  DJ Sandi                  =  +0.18       78  |   -1.00 2722 |   +1.18  374 |   +0.99 1481 |  American
1464  Chuck Love III            =  +0.17      132  |   -0.38 2089 |   +0.55  941 |   -3.35 1885 |  Austin Peay
1465  Nyk Lewis                 =  +0.17      207  |   +0.39 1189 |   -0.22 1937 |   +3.92 1240 |  VCU
1466  Ethan Taylor              =  +0.17       81  |   -0.17 1846 |   +0.34 1199 |  +11.30  690 |  Michigan St.
1467  TJ Robinson               =  +0.17      142  |   -0.56 2284 |   +0.73  745 |   -0.84 1657 |  Longwood
1468  TJ Nadeau                 =  +0.17      222  |   +0.19 1441 |   -0.02 1655 |   -0.81 1655 |  Tulane
1469  Elijah Flowers            =  +0.17       80  |   -0.31 2006 |   +0.48 1020 |   -5.57 2064 |  Holy Cross
1470  Jaxson Ford               =  +0.16      110  |   -0.88 2630 |   +1.05  469 |   -5.92 2085 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Trevian Carson            =  +0.16       74  |   -0.92 2660 |   +1.08  443 |   +9.44  819 |  Cincinnati
1472  Jarred Hall               =  +0.16       97  |   +0.62  949 |   -0.46 2217 |   +1.03 1479 |  Middle Tenn.
1473  Filip Borovicanin         =  +0.16      213  |   -0.59 2308 |   +0.75  732 |   +6.97  989 |  Xavier
1474  Jaret Valencia            =  +0.16       69  |   -0.35 2051 |   +0.51  989 |   +4.64 1172 |  Wichita St.
1475  Segun Ezekiel Obe         =  +0.16       61  |   +0.19 1429 |   -0.04 1684 |  -15.43 2756 |  Rider
1476  Alex Constanza            =  +0.15      116  |   +0.79  801 |   -0.63 2410 |   +1.82 1408 |  Pepperdine
1477  Isaiah Chappell           =  +0.15      188  |   +0.07 1571 |   +0.08 1513 |   +3.42 1268 |  UC Davis
1478  Anthony Brown Jr          =  +0.15      124  |   -0.42 2135 |   +0.57  915 |  +17.12  342 |  Vanderbilt
1479  Mike Evbagharu            =  +0.15      117  |   +0.72  853 |   -0.57 2347 |   -7.20 2195 |  North Ala.
1480  B.B. Knight               =  +0.15       83  |   -0.27 1959 |   +0.42 1091 |   -1.52 1719 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Leif Moeller              =  +0.15      195  |   -0.10 1761 |   +0.25 1318 |   +9.65  808 |  UTEP
1482  Marcus Eaves              =  +0.15      127  |   +1.03  586 |   -0.89 2649 |   -7.36 2210 |  Southeast Mo. St.
1483  Jayden Fort               =  +0.15       70  |   +1.52  306 |   -1.38 2981 |   +2.00 1393 |  Charlotte
1484  Edir Ortiz                =  +0.15      130  |   +0.94  658 |   -0.80 2577 |   -0.05 1578 |  Purdue Fort Wayne
1485  Oliver Faubert            =  +0.15       63  |   +0.13 1497 |   +0.02 1613 |   -1.27 1695 |  Maine
1486  Rykan Woo                 =  +0.14       75  |   -0.05 1707 |   +0.19 1389 |   +1.57 1433 |  Brown
1487  Jahvin Carter             =  +0.14      212  |   +0.63  940 |   -0.49 2251 |   +0.22 1549 |  Middle Tenn.
1488  Benicio Leons             =  +0.14       87  |   +0.59  972 |   -0.45 2210 |   -8.52 2315 |  Stonehill
1489  Jalen Kampen              =  +0.14      127  |   +0.76  813 |   -0.62 2396 |   -2.47 1812 |  Central Mich.
1490  Levi Ball                 =  +0.14      176  |   -0.51 2236 |   +0.65  809 |   +4.55 1180 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Bruce Branch III          =  +0.14      227  |   -0.33 2020 |   +0.46 1036 |   +9.40  821 |  BYU
1492  Malchiah Marable          =  +0.14       94  |   -0.48 2206 |   +0.62  852 |   -4.27 1953 |  Central Ark.
1493  Bryce Quinet              =  +0.14      255  |   +0.53 1031 |   -0.39 2145 |   -1.67 1734 |  Evansville
1494  Kyle Waltz                =  +0.14      113  |   +1.02  598 |   -0.88 2648 |   +6.02 1057 |  Miami (OH)
1495  Sasa Ciani                =  +0.14       78  |   +0.08 1559 |   +0.06 1544 |   -4.50 1973 |  Sacramento St.
1496  Chase Konieczny           =  +0.13      223  |   +1.43  357 |   -1.30 2954 |   -3.02 1860 |  FGCU
1497  Vasileious Pourlidas      =  +0.13      100  |   +0.33 1266 |   -0.20 1913 |   +4.48 1183 |  N.C. A&T
1498  Papa Amadou Kante         =  +0.13      115  |   +0.16 1474 |   -0.02 1663 |   -2.27 1788 |  Little Rock
1499  Mikhail Dulkay            =  +0.13       87  |   -0.56 2283 |   +0.69  784 |   -9.44 2386 |  Louisiana
1500  Louis OKeefe              =  +0.13       92  |   -0.86 2618 |   +1.00  499 |   +0.60 1510 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Moussa Konare             =  +0.13      102  |   -0.48 2203 |   +0.61  860 |   -3.12 1870 |  Western Ky.
1502  Harry Bates               =  +0.13      104  |   -1.18 2867 |   +1.31  305 |   -8.28 2293 |  Denver
1503  Jalen Langsy              =  +0.13      305  |   +0.59  976 |   -0.46 2218 |   +0.93 1482 |  South Alabama
1504  Elidjah Savane            =  +0.13      184  |   -0.70 2431 |   +0.83  655 |   +0.01 1568 |  Ga. Southern
1505  Jaden Steppe              =  +0.13      149  |   +0.45 1108 |   -0.33 2081 |   -0.17 1586 |  Montana St.
1506  Anthony Parker            =  +0.13      174  |   -0.53 2259 |   +0.66  802 |   -5.95 2088 |  Delaware St.
1507  Cale Barclay              =  +0.13      132  |   +0.46 1097 |   -0.34 2092 |  -10.41 2456 |  Southern Utah
1508  Sam Walters               =  +0.12      140  |   +0.51 1052 |   -0.38 2131 |   -5.06 2020 |  Troy
1509  Ben Brown                 =  +0.12      108  |   -0.41 2133 |   +0.54  958 |   +4.80 1156 |  Dartmouth
1510  Ivan Juric                =  +0.12      226  |   +0.19 1438 |   -0.06 1725 |   +7.02  987 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Elliot Tulip              =  +0.12       85  |   +0.39 1192 |   -0.27 2002 |   -0.49 1615 |  Southern Miss.
1512  Mateen Rafiq              =  +0.12      154  |   -0.35 2057 |   +0.48 1024 |   +1.26 1459 |  Cornell
1513  Shareef Jackson           =  +0.12      200  |   +0.39 1197 |   -0.27 1999 |   -1.50 1716 |  Lafayette
1514  Reid Ducharme             =  +0.12      228  |   +0.54 1020 |   -0.42 2174 |   +0.91 1487 |  Siena
1515  Kareem Stagg              =  +0.12      169  |   +1.06  558 |   -0.94 2701 |   +5.44 1103 |  Georgia
1516  Isaac Celiscar            =  +0.12      188  |   -0.65 2372 |   +0.77  712 |   +8.29  902 |  Baylor
1517  Arturo Dean               =  +0.12      214  |   +0.47 1096 |   -0.35 2104 |   +0.75 1499 |  UCF
1518  Malick Diallo             =  +0.12      114  |   -0.66 2378 |   +0.77  707 |   +0.80 1494 |  Loyola Chicago
1519  Jaiden Glover-Toscano     =  +0.12      212  |   -0.49 2210 |   +0.60  872 |   +6.22 1046 |  Saint Joseph's
1520  Ty Pence                  =  +0.11      161  |   -0.60 2323 |   +0.71  759 |   +4.47 1184 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Josh Smith                =  +0.11      152  |   +0.40 1178 |   -0.29 2027 |   -6.99 2179 |  Southern Ind.
1522  Tony Duckett              =  +0.11      159  |   +0.17 1465 |   -0.06 1710 |   -1.78 1744 |  UC Riverside
1523  Caden Symons              =  +0.11      194  |   +0.17 1461 |   -0.06 1718 |   -1.62 1730 |  Evansville
1524  Jaylen Fenner             =  +0.11      230  |   -0.41 2126 |   +0.52  978 |   +4.01 1227 |  Louisiana Tech
1525  Kam Craft                 =  +0.11      234  |   +0.75  826 |   -0.65 2418 |   +9.71  798 |  Georgia Tech
1526  Davaughn Hueitt           =  +0.11       61  |   -0.13 1795 |   +0.23 1335 |   +0.12 1560 |  South Alabama
1527  Kordel Jefferson          =  +0.11       58  |   -0.18 1859 |   +0.28 1273 |  +11.48  676 |  Houston
1528  Luka Savanovic            =  +0.10       69  |   +0.63  942 |   -0.52 2294 |   -2.21 1780 |  Campbell
1529  Afan Trnka                =  +0.10      190  |   -0.14 1808 |   +0.24 1322 |   -7.17 2191 |  Southern Ind.
1530  Hayden Johns              =  +0.10      126  |   -0.09 1744 |   +0.19 1392 |   -1.97 1758 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Jayson Peterson           =  +0.10      134  |   -0.42 2143 |   +0.52  975 |   +0.29 1541 |  UTSA
1532  Jibbe Sicking             =  +0.10      166  |   -0.54 2271 |   +0.64  826 |   +0.76 1496 |  Kansas City
1533  Dallas Hobbs              =  +0.10      184  |   +0.12 1511 |   -0.02 1662 |   -1.35 1702 |  Rice
1534  Emanuel Richards          =  +0.09      128  |   -0.21 1897 |   +0.30 1249 |   +2.51 1343 |  Eastern Mich.
1535  Will Shaver               =  +0.09      130  |   +0.05 1589 |   +0.04 1577 |   +0.42 1532 |  Samford
1536  Charlie Dimmock           =  +0.09       73  |   +0.17 1463 |   -0.08 1752 |   -7.54 2232 |  Denver
1537  Justin Johnson            =  +0.09      179  |   -0.73 2473 |   +0.82  660 |   -6.71 2157 |  LIU
1538  Trent Sisley              =  +0.09       87  |   +0.51 1053 |   -0.42 2172 |  +12.48  608 |  Indiana
1539  Tai Turnage               =  +0.09      141  |   +0.47 1094 |   -0.38 2132 |   -2.45 1810 |  Quinnipiac
1540  Riley Jacobs              =  +0.09      199  |   +0.46 1098 |   -0.38 2127 |  -10.63 2472 |  UMBC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Tiefing Diawara           =  +0.09       79  |   +0.96  643 |   -0.87 2641 |   +7.32  968 |  South Fla.
1542  Jaylen Alexander          =  +0.09      130  |   -0.83 2585 |   +0.92  571 |   -1.56 1723 |  Kansas St.
1543  Josiah Shackelford        =  +0.09      187  |   +1.35  397 |   -1.27 2937 |   +2.01 1392 |  Bowling Green
1544  Erwann Bussing            =  +0.09      100  |   -0.30 1982 |   +0.38 1141 |   -0.81 1653 |  UAlbany
1545  Kevon Vanderhorst         =  +0.08      280  |   -1.18 2864 |   +1.26  328 |   -1.98 1760 |  Iona
1546  Hamoudy Mashhour          =  +0.08      126  |   -0.01 1660 |   +0.09 1501 |  -15.32 2752 |  Oakland
1547  Mason Lee                 =  +0.08      161  |   +0.35 1249 |   -0.26 1997 |   -3.29 1880 |  North Florida
1548  Tristian Ford             =  +0.08      243  |   +0.76  825 |   -0.67 2444 |   +2.94 1310 |  Dayton
1549  Mikhail Pocknett          =  +0.08      150  |   -0.15 1825 |   +0.23 1332 |  -13.12 2620 |  Gardner-Webb
1550  Brandon Jennings          =  +0.08      174  |   +1.10  536 |   -1.02 2781 |   +1.97 1396 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Denis Badalau             =  +0.08       85  |   -0.38 2086 |   +0.46 1047 |   +3.31 1274 |  Towson
1552  Krystian Lewis            =  +0.08      274  |   +0.01 1634 |   +0.07 1535 |   -0.21 1588 |  Tulane
1553  Oskar Giltay              =  +0.08      115  |   -0.41 2125 |   +0.49 1012 |   +8.31  901 |  UConn
1554  Preston Fowler            =  +0.08      203  |   +1.03  591 |   -0.95 2713 |   +5.39 1108 |  James Madison
1555  Guillaume Grotzinger      =  +0.08      203  |   -0.25 1942 |   +0.33 1214 |   +1.56 1435 |  Loyola Chicago
1556  Brady MacAdams            =  +0.08       85  |   -0.36 2065 |   +0.44 1071 |   -0.50 1618 |  Marist
1557  Benjamin Thornbrue        =  +0.07      145  |   -0.53 2251 |   +0.60  873 |   -2.53 1817 |  Bradley
1558  Jonas Nichols             =  +0.07       61  |   +0.90  691 |   -0.82 2603 |   +6.37 1033 |  Houston Christian
1559  Alex Cotton               =  +0.07      186  |   -0.65 2373 |   +0.72  753 |   -1.50 1717 |  Howard
1560  David Wilson              =  +0.07      143  |   -0.12 1791 |   +0.19 1385 |   -6.94 2174 |  SIUE


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Joshua Skinner            =  +0.07      105  |   -0.81 2565 |   +0.88  609 |   -6.40 2127 |  LIU
1562  Terron Garrett            =  +0.07      145  |   +0.41 1163 |   -0.34 2100 |   +3.94 1237 |  Valparaiso
1563  Ryan Blount               =  +0.07      133  |   -0.34 2036 |   +0.40 1115 |   -0.93 1668 |  Tulane
1564  Junjie Wang               =  +0.07      163  |   -0.68 2408 |   +0.75  731 |   +3.98 1231 |  Massachusetts
1565  Mike Williams III         =  +0.06       81  |   -0.79 2540 |   +0.85  634 |   +1.52 1439 |  Tulsa
1566  Shane Cherry              =  +0.06      140  |   +0.27 1337 |   -0.20 1918 |   -6.21 2114 |  Mercer
1567  Owen Bronston, Jr.        =  +0.06       85  |   +0.55 1010 |   -0.48 2246 |   -6.02 2095 |  Cleveland St.
1568  Nedas Raupelis            =  +0.06      128  |   +0.24 1369 |   -0.18 1889 |   +9.26  828 |  Rhode Island
1569  Leroy Kelly IV            =  +0.06      205  |   -0.69 2420 |   +0.75  729 |   -1.54 1720 |  Tarleton St.
1570  Samuel Nosakhare          =  +0.06      164  |   +0.05 1590 |   +0.01 1617 |  -11.16 2502 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Jayce Nathaniel           =  +0.06      140  |   +0.01 1635 |   +0.05 1562 |   +2.22 1371 |  UIC
1572  Jaden Tengan              =  +0.05      186  |   +1.29  433 |   -1.24 2917 |   -7.75 2245 |  Long Beach St.
1573  Christopher Parker        =  +0.05      108  |   -1.27 2917 |   +1.32  299 |   -6.23 2117 |  South Carolina St.
1574  Jaden Bailes              =  +0.05      124  |   +0.44 1123 |   -0.39 2143 |   +5.44 1102 |  Seattle U
1575  Danny Delgardo III        =  +0.05      169  |   -0.83 2588 |   +0.88  602 |   +2.37 1360 |  N.C. A&T
1576  Kai Shinholster           =  +0.05       70  |   -0.43 2153 |   +0.48 1017 |   +9.67  802 |  Minnesota
1577  Jabri Fitzpatrick         =  +0.05      150  |   +0.54 1018 |   -0.49 2255 |   +1.60 1430 |  Eastern Mich.
1578  Didier Maleng             =  +0.05       71  |   -0.43 2155 |   +0.48 1019 |   -6.14 2110 |  Southern Ind.
1579  Jonathan Griman           =  +0.05       68  |   -0.08 1733 |   +0.12 1471 |   +1.18 1468 |  Arizona St.
1580  Cade Bennett              =  +0.04      111  |   +1.00  611 |   -0.96 2718 |   -8.28 2291 |  Northern Ariz.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Caden Powell              =  +0.04      142  |   -0.32 2014 |   +0.37 1158 |   +7.34  964 |  Baylor
1582  Davian Williams           =  +0.04      135  |   +0.02 1626 |   +0.02 1604 |  -15.10 2737 |  Prairie View
1583  Jaden Daughtry            =  +0.04      128  |   +0.41 1167 |   -0.37 2119 |   +0.60 1508 |  Stony Brook
1584  Sash Gavalyugov           =  +0.04      227  |   +0.71  869 |   -0.67 2439 |   +4.30 1198 |  Santa Clara
1585  Kendyl Sanders            =  +0.04       71  |   +0.45 1112 |   -0.41 2163 |   +6.01 1058 |  Mississippi St.
1586  Zack Davidson             =  +0.04      137  |   +0.05 1581 |   -0.01 1650 |   +2.42 1353 |  Hawaii
1587  Gavin Headings            =  +0.04       96  |   +0.62  946 |   -0.58 2354 |   -6.08 2102 |  Cleveland St.
1588  Jacob Meyer               =  +0.04      240  |   -0.01 1659 |   +0.05 1570 |   +2.20 1374 |  Georgia St.
1589  Tyus Parrish-Tillman      =  +0.04      175  |   -0.69 2414 |   +0.72  747 |   -1.37 1703 |  UC Riverside
1590  Zyree Collins             =  +0.04      174  |   -0.70 2430 |   +0.74  739 |   -4.14 1946 |  Austin Peay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Elías Pálsson             =  +0.04       74  |   +0.20 1418 |   -0.17 1863 |  -11.06 2499 |  Detroit Mercy
1592  Malachi Palmer            =  +0.04       67  |   -0.31 1999 |   +0.35 1187 |  +11.43  684 |  Minnesota
1593  Kareem Watson             =  +0.04      112  |   -0.27 1965 |   +0.31 1243 |  -16.11 2788 |  Wagner
1594  Mohamed Sankhe            =  +0.04       75  |   -0.93 2666 |   +0.96  527 |   -3.22 1872 |  Washington St.
1595  Kaiden Bailey             =  +0.04       89  |   +0.34 1263 |   -0.30 2049 |  +11.72  658 |  Georgia Tech
1596  Assane Diop               =  +0.03      214  |   +0.71  860 |   -0.68 2451 |   +1.68 1419 |  Kansas City
1597  Kent Jackson              =  +0.03      230  |   -0.54 2264 |   +0.57  906 |   -7.46 2228 |  North Florida
1598  Alessandro Perotti        =  +0.03      120  |   -0.44 2161 |   +0.47 1027 |   -3.03 1862 |  USC Upstate
1599  Clen David Jacob Moore    =  +0.03      112  |   +0.36 1231 |   -0.32 2073 |   -2.28 1789 |  Merrimack
1600  Saxton Simley             =  +0.03       95  |   +0.06 1577 |   -0.02 1666 |   +2.14 1382 |  N.C. A&T


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Mason Blazer              =  +0.03      134  |   +0.34 1256 |   -0.31 2061 |   +2.69 1322 |  FIU
1602  Noah Mendy                =  +0.03      147  |   -0.17 1852 |   +0.20 1368 |   +4.27 1202 |  FIU
1603  O'Marion Harvey           =  +0.03       86  |   +0.22 1399 |   -0.19 1898 |   -8.38 2304 |  Monmouth
1604  Will Feagles              =  +0.03      105  |   +0.65  915 |   -0.63 2399 |   +2.88 1313 |  William & Mary
1605  Zoom Diallo               =  +0.03      185  |   -0.33 2029 |   +0.36 1163 |   +1.53 1438 |  Kentucky
1606  Jaiden Martin             =  +0.03      108  |   +0.27 1338 |   -0.24 1969 |   +0.07 1565 |  Eastern Mich.
1607  Cam Ryans                 =  +0.03      111  |   -0.01 1657 |   +0.03 1590 |   -4.33 1958 |  Austin Peay
1608  Eli Pippins               =  +0.03      140  |   -0.17 1843 |   +0.19 1384 |  -18.88 2912 |  Mississippi Val.
1609  Josh Harris               =  +0.02      178  |   +0.50 1064 |   -0.47 2232 |   +3.96 1235 |  Fla. Atlantic
1610  Ethan Croley              =  +0.02      202  |   +1.44  352 |   -1.42 3006 |   -4.86 2002 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  BJ Ward                   =  +0.02      216  |   +0.05 1587 |   -0.03 1670 |   -1.97 1759 |  ETSU
1612  Tyler Kropp               =  +0.02      141  |   -0.88 2626 |   +0.90  583 |   -0.86 1660 |  Washington St.
1613  JJ Gray                   =  +0.02      118  |   +0.42 1160 |   -0.40 2152 |   -8.91 2347 |  Long Beach St.
1614  Deuce Jones               =  +0.02      186  |   +0.45 1115 |   -0.42 2181 |   +3.02 1295 |  UAB
1615  Larry Johnson             =  +0.01      119  |   +0.10 1528 |   -0.09 1758 |   -3.33 1882 |  McNeese
1616  Brenden Moss              =  +0.01       69  |   -0.03 1690 |   +0.04 1579 |   -5.47 2056 |  Kent St.
1617  Martin Giant              =  +0.01       60  |   +0.70  873 |   -0.69 2466 |   -5.10 2024 |  UNC Greensboro
1618  Filip Malesevic           =  +0.01       78  |   +0.52 1038 |   -0.51 2285 |  +12.89  581 |  Arizona St.
1619  Aleks Szymczyk            =  +0.01       73  |   -0.07 1727 |   +0.08 1519 |   +1.13 1472 |  UC Davis
1620  Cole McCormick            =  +0.01      138  |   -0.01 1656 |   +0.01 1614 |   -5.11 2026 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Kevin Overton             =  +0.01      141  |   -0.69 2418 |   +0.69  773 |   +3.97 1234 |  Auburn
1622  Beau Billingsley          =  +0.01       70  |   -0.68 2410 |   +0.69  776 |  -10.85 2490 |  A&M-Corpus Christi
1623  Ian Inman                 =  +0.01      162  |   -0.27 1961 |   +0.28 1286 |   +1.17 1470 |  Colorado
1624  Niko Bundalo              =  +0.01      101  |   -0.69 2423 |   +0.70  770 |   +1.20 1465 |  UT Arlington
1625  Misha Bednostin           =  +0.00       98  |   -0.52 2248 |   +0.52  970 |   -4.92 2008 |  Lafayette
1626  Elijah Mahi               =  +0.00      195  |   +0.75  834 |   -0.74 2524 |   +4.57 1179 |  Santa Clara
1627  Tianhao (Howie) Wu        =  -0.00       65  |   +0.37 1218 |   -0.37 2122 |  -17.43 2856 |  Mississippi Val.
1628  Tijan Saine Jr.           =  -0.00      198  |   +0.03 1621 |   -0.03 1671 |   +3.23 1276 |  FIU
1629  Shawn Simmons II          =  -0.00       65  |   +0.54 1011 |   -0.55 2321 |   +6.78  997 |  Houston Christian
1630  Marshal Destremau         =  -0.00       75  |   -0.93 2668 |   +0.93  562 |   -9.38 2381 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Wei Lin                   =  -0.00       99  |   +0.62  943 |   -0.63 2401 |   +5.25 1118 |  Oregon
1632  Felipe Minzer             =  -0.01      143  |   -0.85 2603 |   +0.84  646 |   -4.79 1993 |  Austin Peay
1633  Dwayne Aristode           =  -0.01       79  |   +0.69  879 |   -0.70 2477 |   +4.15 1213 |  Oregon
1634  Youssouf Traore           =  -0.01      121  |   +0.40 1175 |   -0.41 2165 |  +10.17  772 |  UTEP
1635  Kennedy Okpara            =  -0.01       70  |   +0.31 1287 |   -0.33 2079 |   -2.21 1778 |  Lipscomb
1636  Ladji Coulibaly           =  -0.01       87  |   -0.16 1829 |   +0.15 1439 |   +5.05 1137 |  Seattle U
1637  Michael Walz              =  -0.01      166  |   -0.13 1802 |   +0.12 1470 |   +3.90 1242 |  Charlotte
1638  Keller Hanson             =  -0.01       63  |   -1.15 2838 |   +1.13  406 |   -2.65 1828 |  NIU
1639  Precious Idiaru           =  -0.02      147  |   +0.39 1193 |   -0.41 2161 |   -2.53 1818 |  IU Indy
1640  Anthony Robinson          =  -0.02      136  |   +1.17  497 |   -1.19 2886 |   +1.57 1434 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Johnny Kinziger           =  -0.02      217  |   +0.88  709 |   -0.90 2657 |   -3.34 1884 |  Illinois St.
1642  Jaquan Womack             =  -0.02      262  |   +0.44 1124 |   -0.46 2223 |   +3.40 1271 |  Towson
1643  Bryce Ford                =  -0.02      110  |   +0.96  647 |   -0.98 2744 |   +9.75  795 |  Arizona St.
1644  Jackson Crawford          =  -0.02      230  |   +0.40 1173 |   -0.43 2187 |   -1.61 1728 |  Charleston So.
1645  Youssouf Singare          =  -0.03      105  |   -1.20 2878 |   +1.17  376 |  -18.83 2908 |  Wagner
1646  Gage Lattimore            =  -0.03      100  |   -0.64 2364 |   +0.61  866 |   +1.20 1464 |  James Madison
1647  Tiger Cuff                =  -0.03       82  |   -0.73 2477 |   +0.70  767 |   +1.88 1404 |  Hawaii
1648  Mister Dean               =  -0.03       67  |   -0.33 2024 |   +0.30 1256 |   -4.83 1998 |  UCF
1649  Noah Feddersen            =  -0.03      201  |   -0.42 2140 |   +0.39 1133 |   -0.01 1573 |  Colorado
1650  Daniel Ogunyemi           =  -0.03      222  |   +0.35 1237 |   -0.38 2134 |   -3.50 1897 |  Yale


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Antonio Dorn              =  -0.03       69  |   +0.02 1622 |   -0.06 1707 |   +9.87  787 |  Wake Forest
1652  Keegan Harvey             =  -0.03      237  |   -1.80 3129 |   +1.77  136 |   -3.34 1883 |  Bryant
1653  Aaron Ekwere              =  -0.03      195  |   +0.11 1520 |   -0.14 1837 |   -1.34 1701 |  The Citadel
1654  Zamoku Weluche-Ume        =  -0.03       88  |   -0.35 2048 |   +0.32 1232 |   +0.42 1531 |  Old Dominion
1655  Kellen Robinson           =  -0.04       88  |   -0.55 2273 |   +0.51  985 |   -5.69 2071 |  Lindenwood
1656  Devin Brown               =  -0.04       75  |   -0.90 2647 |   +0.86  616 |   -0.65 1636 |  Alabama A&M
1657  Lazar Milosevic           =  -0.04      127  |   +0.34 1265 |   -0.38 2130 |   -2.78 1842 |  Longwood
1658  Ray Cuevas                =  -0.05      160  |   -1.44 3008 |   +1.39  266 |   -1.65 1733 |  Brown
1659  Gioacchino Panzini        =  -0.05       70  |   -0.44 2159 |   +0.39 1126 |   +0.57 1514 |  Cornell
1660  Jack Riley                =  -0.05      257  |   +0.24 1379 |   -0.28 2023 |   -5.04 2017 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  EJ Vernon                 =  -0.05      104  |   -0.77 2521 |   +0.72  749 |   +1.92 1399 |  Boston U.
1662  Sammie Yeanay             =  -0.05      147  |   -0.62 2346 |   +0.57  908 |   +7.35  963 |  California
1663  Tyrell Ward               =  -0.05       64  |   -0.25 1941 |   +0.20 1376 |   +3.11 1286 |  VCU
1664  Cam'Ron Fletcher          =  -0.05      144  |   -0.70 2439 |   +0.65  807 |  +10.01  779 |  High Point
1665  Josh Pascarelli           =  -0.05      243  |   +0.49 1071 |   -0.54 2315 |   -0.62 1629 |  Colorado St.
1666  Colton Watson             =  -0.05       74  |   -0.23 1912 |   +0.17 1409 |   -4.83 1997 |  Lehigh
1667  Jase Butler               =  -0.05      259  |   +0.55 1004 |   -0.61 2374 |   -0.76 1649 |  Colorado St.
1668  Kaleb Glenn               =  -0.06      104  |   -1.10 2808 |   +1.05  466 |  +10.45  756 |  Michigan St.
1669  Jose Roberto Tanchyn      =  -0.06      133  |   +0.28 1329 |   -0.34 2097 |   +5.74 1076 |  San Diego
1670  Cole Crissman             =  -0.06       88  |   -0.96 2695 |   +0.91  580 |   -1.85 1754 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Chaze Harris              =  -0.06      147  |   +0.69  878 |   -0.75 2530 |   +1.92 1400 |  Charlotte
1672  Damarion Winston          =  -0.06       77  |   -1.55 3059 |   +1.49  232 |  -11.68 2541 |  A&M-Corpus Christi
1673  AJ Casey                  =  -0.06      106  |   -0.04 1701 |   -0.02 1659 |   +0.86 1490 |  Evansville
1674  Daemon Ely                =  -0.06       80  |   -0.30 1994 |   +0.24 1325 |   -0.89 1663 |  North Dakota
1675  Thomas Bassong            =  -0.06      168  |   -0.19 1873 |   +0.13 1462 |   +4.61 1176 |  Mississippi St.
1676  John Carter               =  -0.06      116  |   -0.78 2530 |   +0.71  756 |   +5.81 1073 |  Davidson
1677  Chad Cook                 =  -0.07       91  |   -1.45 3016 |   +1.39  267 |   +0.00 1571 |  Richmond
1678  Luke Hunger               =  -0.07      144  |   +0.90  692 |   -0.96 2728 |   +7.49  957 |  Boston College
1679  Khalil London             =  -0.07      177  |   +0.31 1291 |   -0.38 2129 |  -16.41 2802 |  ULM
1680  Jordan Pickett            =  -0.07      173  |   -0.37 2079 |   +0.30 1254 |   -8.26 2290 |  SIUE


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Jordan Watford            =  -0.07      198  |   +1.79  201 |   -1.87 3147 |   -8.88 2343 |  Queens (NC)
1682  Louis Hutchinson          =  -0.07      120  |   -0.40 2109 |   +0.32 1215 |  -11.63 2535 |  West Ga.
1683  Roddie Anderson III       =  -0.07      188  |   +0.32 1282 |   -0.39 2151 |   +4.43 1185 |  Seton Hall
1684  Ognjen Stankovic          =  -0.07      206  |   -0.43 2149 |   +0.35 1174 |   -5.05 2019 |  Manhattan
1685  Rashaan Mbemba            =  -0.08      126  |   -0.40 2107 |   +0.32 1225 |   -1.17 1686 |  Colorado St.
1686  Quentin Heady             =  -0.08      132  |   +1.08  546 |   -1.16 2868 |   -9.93 2427 |  Bethune-Cookman
1687  Deywilk Tavarez           =  -0.08       80  |   +0.80  792 |   -0.88 2642 |   -3.93 1933 |  Hofstra
1688  Tyler Mrus                =  -0.08      173  |   +0.14 1487 |   -0.22 1938 |   -1.59 1726 |  The Citadel
1689  Ne'quan Brown             =  -0.08      150  |   +0.16 1472 |   -0.24 1965 |   -4.99 2013 |  Green Bay
1690  Kam Burton                =  -0.08      173  |   +1.55  290 |   -1.63 3085 |   -3.08 1868 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Ryan Sabol                =  -0.08       60  |   +0.03 1610 |   -0.11 1800 |   +7.22  973 |  Providence
1692  Yoav Vitlem               =  -0.08      216  |   -1.08 2788 |   +0.99  501 |   +2.95 1308 |  San Francisco
1693  Vuk Boskovic              =  -0.08      168  |   -0.67 2399 |   +0.59  879 |  -11.42 2514 |  Bethune-Cookman
1694  Tyran Mason               =  -0.08      198  |   -0.67 2392 |   +0.58  893 |   -1.20 1689 |  ETSU
1695  Christian Nitu            =  -0.09       71  |   +0.08 1552 |   -0.17 1869 |   -2.21 1779 |  McNeese
1696  Jaden Ghoreishi           =  -0.09       66  |   -1.04 2759 |   +0.95  537 |   +3.95 1236 |  Colorado St.
1697  KJ Torbert                =  -0.09       60  |   +0.71  870 |   -0.80 2581 |   -0.52 1620 |  Bowling Green
1698  Jerry Ashley Jr.          =  -0.09      194  |   +0.21 1404 |   -0.30 2053 |   -5.32 2041 |  Navy
1699  Jaden Winston             =  -0.09      195  |   -0.35 2049 |   +0.25 1306 |   +5.30 1113 |  Pacific
1700  Darius Adams              =  -0.10      157  |   -0.45 2171 |   +0.35 1184 |  +12.14  632 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Chansey Willis Jr.        =  -0.10      150  |   +0.21 1416 |   -0.30 2050 |   -6.11 2106 |  Kent St.
1702  Kevin Paul Jr.            =  -0.10       88  |   +0.17 1459 |   -0.27 2006 |   +2.20 1373 |  Alabama A&M
1703  Sebastian Akins           =  -0.10      151  |   -0.74 2487 |   +0.64  827 |   -2.39 1802 |  Washington St.
1704  Eli Sancomb               =  -0.10      258  |   +0.69  877 |   -0.79 2575 |   +0.38 1536 |  Liberty
1705  Dalman Alexander          =  -0.10      154  |   -0.09 1747 |   -0.01 1644 |  -10.41 2457 |  Morehead St.
1706  Josh Lowe                 =  -0.10      141  |   -0.13 1799 |   +0.03 1594 |   -5.41 2052 |  Eastern Ky.
1707  Jake DiMichele            =  -0.10      112  |   +0.24 1371 |   -0.35 2105 |   +2.11 1383 |  Duquesne
1708  Isaiah Miranda            =  -0.11       83  |   -0.37 2082 |   +0.27 1297 |  -10.98 2497 |  Grambling
1709  Mari Jordan               =  -0.11      158  |   +0.42 1156 |   -0.53 2300 |  -10.40 2455 |  Bethune-Cookman
1710  Yohann Sissoko            =  -0.11       74  |   -0.62 2356 |   +0.52  979 |   -5.41 2053 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Kajus Kublickas           =  -0.11      195  |   -0.14 1806 |   +0.03 1592 |   -2.62 1825 |  South Dakota
1712  Connor Dubsky             =  -0.11      175  |   +1.12  517 |   -1.23 2909 |   -6.23 2116 |  UNC Asheville
1713  Max Pikaar                =  -0.11      219  |   +0.71  866 |   -0.82 2600 |   +0.73 1501 |  Southern Ill.
1714  Tyler Rolison             =  -0.11      221  |   +0.43 1133 |   -0.55 2319 |  -11.74 2544 |  Southeastern La.
1715  Trey Williams Jr          =  -0.11      131  |   -0.30 1980 |   +0.18 1401 |   +0.93 1484 |  Missouri St.
1716  Makuei Riek               =  -0.11      180  |   -0.95 2681 |   +0.83  652 |   -0.64 1634 |  Evansville
1717  James Graham              =  -0.12      179  |   -0.16 1831 |   +0.04 1578 |   +0.18 1554 |  Alabama A&M
1718  Shaun Wysocki             =  -0.12      184  |   -0.41 2129 |   +0.29 1263 |  -10.03 2433 |  Denver
1719  Riley Kugel               =  -0.12      182  |   +0.42 1151 |   -0.54 2316 |   +1.68 1420 |  UCF
1720  Dante Censori-Hercules    =  -0.12      118  |   -0.44 2158 |   +0.31 1237 |   -4.00 1938 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Jayden Harrington         =  -0.13       77  |   -0.79 2543 |   +0.66  801 |   -4.17 1947 |  Colgate
1722  Babacar Faye              =  -0.13       70  |   -0.57 2295 |   +0.44 1065 |   +1.06 1478 |  Utah
1723  Tyrin Jones               =  -0.13      261  |   +0.80  790 |   -0.93 2686 |   +0.65 1507 |  UNLV
1724  Torrey Brooks Jr          =  -0.13      120  |   -0.52 2241 |   +0.39 1136 |   -8.32 2300 |  Monmouth
1725  Julen Iturbe              =  -0.13      217  |   +0.04 1602 |   -0.17 1866 |   +0.69 1505 |  American
1726  KK Robinson               =  -0.13       96  |   -0.18 1863 |   +0.05 1565 |   -5.88 2081 |  New Mexico St.
1727  Tey Barbour               =  -0.13      210  |   +0.68  884 |   -0.82 2597 |   -5.27 2036 |  Harvard
1728  Jaeden Roberts            =  -0.13      158  |   +0.47 1093 |   -0.61 2380 |   -7.69 2243 |  Western Caro.
1729  BJ Omot                   =  -0.14      150  |   -0.49 2215 |   +0.36 1167 |   -4.81 1995 |  CSUN
1730  Jamal Sumlin              =  -0.14      130  |   +0.12 1505 |   -0.26 1988 |   -6.52 2137 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Dylan Bordon              =  -0.14      242  |   -0.39 2100 |   +0.25 1311 |   +2.97 1303 |  San Francisco
1732  Kachi Nzeh                =  -0.14      166  |   -0.38 2087 |   +0.24 1329 |   -6.04 2098 |  Delaware
1733  Uriah Tenette             =  -0.14      204  |   +0.11 1519 |   -0.25 1984 |   +5.93 1068 |  New Mexico
1734  Declan Wucherpfennig      =  -0.14      224  |   -1.32 2955 |   +1.18  368 |   +2.27 1366 |  Fairfield
1735  Ethan Sage                =  -0.14      110  |   +0.17 1460 |   -0.32 2066 |   +0.11 1562 |  Belmont
1736  Boubacar Djigo            =  -0.14       75  |   -0.21 1892 |   +0.06 1540 |   +4.26 1205 |  Marshall
1737  Jerimiyah Smith           =  -0.14       75  |   -0.41 2127 |   +0.26 1298 |   +2.70 1320 |  UT Arlington
1738  Ndewedo Newbury           =  -0.14      111  |   -0.82 2579 |   +0.68  794 |   +4.92 1148 |  San Francisco
1739  Josh Jones                =  -0.15      141  |   -0.54 2262 |   +0.39 1129 |   +0.30 1540 |  North Dakota
1740  Quintero Barnett          =  -0.15      223  |   -0.36 2059 |   +0.21 1366 |   -0.97 1672 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Justin McBride            =  -0.15       82  |   +0.38 1208 |   -0.52 2299 |   +1.32 1453 |  Kentucky
1742  Amarri Monroe             =  -0.15      134  |   +0.73  850 |   -0.88 2646 |   +5.20 1125 |  Syracuse
1743  Deshaun Jackson Jr.       =  -0.15      180  |   -0.38 2090 |   +0.23 1344 |   -6.44 2128 |  South Carolina St.
1744  Malek Gomma               =  -0.15      122  |   -0.18 1855 |   +0.02 1601 |   +1.63 1427 |  Utah
1745  Jordan Marsh              =  -0.15      106  |   -0.41 2120 |   +0.25 1313 |   +0.76 1498 |  Temple
1746  David Torresani           =  -0.15       80  |   -1.80 3128 |   +1.64  172 |   +7.12  979 |  San Diego St.
1747  Trevor Polite             =  -0.16      146  |   +1.60  271 |   -1.75 3129 |   -2.21 1781 |  NIU
1748  Fallou Diagne             =  -0.16       70  |   +0.53 1034 |   -0.68 2457 |   -4.49 1972 |  Southern Miss.
1749  MJ Williams               =  -0.16      210  |   +0.81  783 |   -0.96 2726 |   -2.90 1849 |  Longwood
1750  Jaden Alexander           =  -0.16      209  |   +0.54 1021 |   -0.70 2476 |   +1.32 1454 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Makhi Leach               =  -0.16      191  |   +1.00  613 |   -1.16 2865 |   +1.75 1414 |  Bowling Green
1752  Joseph Hunter             =  -0.16      103  |   +0.21 1409 |   -0.37 2120 |  -18.63 2895 |  Southern U.
1753  Clayton Parker            =  -0.16      188  |   +2.06  130 |   -2.22 3192 |  -10.81 2485 |  Morehead St.
1754  Solomon Ominu             =  -0.16       88  |   -0.68 2405 |   +0.52  980 |   -9.52 2397 |  LSU New Orleans
1755  Axton Perry               =  -0.16      116  |   +0.87  721 |   -1.03 2788 |   -8.13 2276 |  Southeast Mo. St.
1756  Elhadji Diallo            =  -0.16      112  |   -1.39 2985 |   +1.22  352 |   +0.45 1527 |  UMass Lowell
1757  Trey Harris III           =  -0.16      125  |   +0.52 1040 |   -0.68 2459 |   -0.70 1642 |  Tarleton St.
1758  Jaxon Richardson          =  -0.17      125  |   +0.29 1321 |   -0.46 2220 |   +5.06 1136 |  Alabama
1759  Troy Henderson            =  -0.17       97  |   -0.22 1904 |   +0.05 1567 |   +6.20 1047 |  Tennessee
1760  Kordrick Turner           =  -0.17      127  |   -0.52 2243 |   +0.35 1179 |   -7.24 2199 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Chudi Dioramma            =  -0.17       99  |   +0.12 1506 |   -0.29 2031 |   +1.97 1395 |  CSU Bakersfield
1762  Jack Daugherty            =  -0.17       83  |   -0.21 1900 |   +0.04 1581 |   -2.07 1770 |  NIU
1763  Tim Franks                =  -0.17      219  |   -0.24 1931 |   +0.07 1530 |   +0.51 1521 |  St. Thomas (MN)
1764  Julian Bowie              =  -0.17      138  |   +1.13  511 |   -1.31 2957 |   +5.10 1134 |  Boise St.
1765  Vincent Delano            =  -0.17      153  |   -0.20 1883 |   +0.03 1596 |  -10.45 2464 |  Northern Colo.
1766  Myles Walker              =  -0.17       96  |   -0.17 1841 |   -0.01 1642 |   +0.02 1567 |  Nevada
1767  Filip Brankovic           =  -0.17       85  |   -0.82 2581 |   +0.65  814 |   +5.22 1121 |  High Point
1768  Nate Guerengomba          =  -0.18       67  |   -0.41 2128 |   +0.23 1333 |  -10.81 2486 |  Quinnipiac
1769  Ryan Kalambay             =  -0.18       95  |   -0.81 2571 |   +0.64  830 |   +2.94 1309 |  St. Bonaventure
1770  Nino Carter-Smith         =  -0.18       73  |   +0.33 1276 |   -0.50 2273 |   -4.21 1949 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Logan Woods               =  -0.18      267  |   +0.64  934 |   -0.81 2590 |   -6.90 2170 |  Niagara
1772  Evan Stinson              =  -0.18      129  |   -0.31 1996 |   +0.13 1460 |   +4.31 1197 |  Stanford
1773  Malachi Moreno            =  -0.18      163  |   +1.38  380 |   -1.56 3056 |   +1.43 1448 |  Kentucky
1774  Zach Kinziger             =  -0.18       87  |   +0.30 1305 |   -0.48 2249 |   +6.54 1021 |  Wisconsin
1775  Mason Jones               =  -0.18      150  |   -0.63 2357 |   +0.45 1062 |   -6.67 2152 |  Ball St.
1776  Kaden Tate                =  -0.18      172  |   -1.33 2960 |   +1.15  393 |   -6.24 2118 |  North Dakota St.
1777  Kameron Tinsley           =  -0.18      169  |   +0.34 1260 |   -0.52 2293 |   -2.52 1816 |  IU Indy
1778  Ashley Sims, II           =  -0.18      173  |   +0.20 1420 |   -0.38 2136 |  -12.28 2571 |  Southeastern La.
1779  Lucas Hobin               =  -0.18      205  |   +1.11  532 |   -1.29 2953 |   -2.37 1795 |  Air Force
1780  Mike Broxton jr           =  -0.18       99  |   +0.35 1233 |   -0.54 2311 |   -1.76 1741 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Sebastian Mack            =  -0.19      243  |   +0.50 1054 |   -0.69 2469 |   +0.17 1557 |  UNLV
1782  Aeneas Alexander          =  -0.19      154  |   -0.24 1930 |   +0.06 1547 |   +0.37 1537 |  North Texas
1783  Max Majerle               =  -0.19      143  |   +1.25  456 |   -1.44 3016 |   -9.84 2420 |  Northern Ariz.
1784  Drew Harris               =  -0.19      178  |   +0.02 1624 |   -0.22 1935 |   -1.94 1757 |  Howard
1785  Momo Nkugwa               =  -0.20      170  |   +0.68  885 |   -0.88 2644 |   -3.88 1931 |  Vermont
1786  Juan Cranford, Jr.        =  -0.20      121  |   +0.40 1180 |   -0.60 2362 |   -1.85 1753 |  Bowling Green
1787  Deng Deng                 =  -0.20       69  |   -0.00 1651 |   -0.19 1905 |   -2.42 1804 |  Utah Valley
1788  Josh Ojianwuna            =  -0.20       97  |   +0.43 1139 |   -0.63 2400 |   +5.92 1069 |  Ohio St.
1789  Dace Pleasant             =  -0.20      101  |   -1.43 3004 |   +1.23  348 |   -8.58 2322 |  Omaha
1790  RJ Greer                  =  -0.20      139  |   +0.65  918 |   -0.85 2625 |   -3.74 1921 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Demarion Burch            =  -0.20       70  |   +0.08 1557 |   -0.28 2015 |  -10.42 2459 |  Illinois St.
1792  Ashton Reynolds           =  -0.20      124  |   -0.39 2103 |   +0.19 1387 |   -9.24 2373 |  Central Conn. St.
1793  Hassan Koureissi          =  -0.20      143  |   -0.84 2595 |   +0.64  829 |   +0.84 1492 |  Fordham
1794  Isaiah Buckley            =  -0.20       74  |   -0.83 2589 |   +0.63  837 |   -9.82 2417 |  N.C. Central
1795  Amir Danforth             =  -0.20       69  |   +1.08  554 |   -1.28 2944 |   -6.62 2148 |  North Dakota St.
1796  Pace Prosser              =  -0.20      309  |   +0.99  615 |   -1.20 2894 |   +0.18 1555 |  Siena
1797  Julius Price              =  -0.20      284  |   +0.59  975 |   -0.79 2567 |   +6.00 1059 |  Stanford
1798  Diego Trejo-Delgado       =  -0.21       72  |   -0.29 1974 |   +0.08 1516 |   -9.03 2358 |  Idaho
1799  Justin Bolis              =  -0.21      192  |   +0.86  733 |   -1.07 2813 |   -8.15 2280 |  Omaha
1800  Isaiah Langham            =  -0.21      155  |   -0.10 1759 |   -0.11 1790 |   -1.77 1743 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Eternity Eguagie          =  -0.21      178  |   +0.34 1258 |   -0.55 2324 |   -0.37 1602 |  Rice
1802  Najimi George             =  -0.21       72  |   -0.11 1767 |   -0.10 1776 |   -1.77 1742 |  Samford
1803  Tyler Nelson              =  -0.21      191  |   +1.53  300 |   -1.74 3126 |   +4.06 1225 |  UNCW
1804  Alex Charlotin            =  -0.21       82  |   -0.57 2292 |   +0.36 1164 |   -2.46 1811 |  Marshall
1805  Drew Haffner              =  -0.21       89  |   +0.44 1128 |   -0.65 2421 |   -5.36 2047 |  Abilene Christian
1806  Brice Dessert             =  -0.21      142  |   -0.17 1849 |   -0.04 1687 |  +12.24  628 |  LSU
1807  Caden Harris              =  -0.21       86  |   -0.13 1796 |   -0.09 1756 |  -11.15 2501 |  North Ala.
1808  Pape N'Diaye              =  -0.21       97  |   -0.92 2664 |   +0.71  762 |   -4.12 1944 |  Kansas St.
1809  Kam Williams              =  -0.22       70  |   -1.03 2752 |   +0.81  669 |   -2.31 1793 |  Kentucky
1810  Katrelle Harmon           =  -0.22      182  |   -0.26 1944 |   +0.04 1586 |   +3.18 1281 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Sawyer Dotson             =  -0.22      101  |   -0.31 2002 |   +0.09 1500 |  -12.84 2601 |  Lipscomb
1812  Amani Lyles               =  -0.22       86  |   -0.15 1826 |   -0.07 1734 |   +6.00 1060 |  Cincinnati
1813  Jaylen Thompson           =  -0.22      122  |   -1.03 2754 |   +0.81  676 |   +4.27 1203 |  Pacific
1814  TJ Crumble                =  -0.23       73  |   -1.04 2760 |   +0.82  666 |   -1.56 1722 |  North Texas
1815  Landon Vanderwarker       =  -0.23       69  |   -0.67 2400 |   +0.45 1058 |   -6.93 2172 |  Kent St.
1816  Matthew Hampton           =  -0.23      219  |   -0.30 1988 |   +0.07 1525 |   +2.46 1351 |  Chattanooga
1817  Oliver Spence             =  -0.23       88  |   +0.02 1629 |   -0.25 1978 |   -5.37 2048 |  Morgan St.
1818  Jordan Ellerbee           =  -0.23      138  |   -0.94 2672 |   +0.71  765 |   +6.59 1014 |  Butler
1819  Gerlouis Tokody           =  -0.23       60  |   -0.51 2231 |   +0.28 1283 |  -18.72 2901 |  UMES
1820  Ryan Mela                 =  -0.23      160  |   -0.40 2112 |   +0.17 1414 |   -2.29 1790 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Darryl Simmons II         =  -0.23       75  |   -0.11 1770 |   -0.12 1806 |   +5.36 1109 |  Villanova
1822  Sami Pissis               =  -0.23      179  |   -0.16 1827 |   -0.08 1749 |   -0.30 1595 |  Alabama A&M
1823  Josh Hayes                =  -0.23      122  |   -0.61 2339 |   +0.38 1144 |   -0.98 1673 |  Tarleton St.
1824  Fredy-Salam Sylla         =  -0.24      143  |   -0.33 2030 |   +0.10 1495 |   -8.07 2273 |  Southern Ind.
1825  Amari Jedkins             =  -0.24       64  |   -0.44 2168 |   +0.21 1364 |   -9.97 2429 |  Montana
1826  DJ Shine                  =  -0.24      201  |   -0.31 2000 |   +0.07 1528 |   -4.37 1963 |  West Florida
1827  Curtis Stinson Jr.        =  -0.24      179  |   -0.97 2698 |   +0.73  743 |   -9.18 2366 |  Cleveland St.
1828  Avery Thomas II           =  -0.24      171  |   -0.33 2021 |   +0.08 1512 |   +1.88 1403 |  Kennesaw St.
1829  Henry Sewell              =  -0.24       59  |   +0.19 1439 |   -0.43 2188 |   -6.33 2121 |  Portland
1830  Malik Messina-Moore       =  -0.24      187  |   +1.00  606 |   -1.25 2921 |   -3.43 1889 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Jameel Brown              =  -0.24       95  |   -1.33 2962 |   +1.09  438 |   -6.88 2169 |  Delaware
1832  Connor Teasley            =  -0.24       80  |   +0.15 1479 |   -0.39 2149 |  -15.86 2777 |  Bethune-Cookman
1833  Kai Simpson               =  -0.25      190  |   -0.39 2101 |   +0.15 1438 |   -8.67 2326 |  Northwestern St.
1834  Jon Mekonnen              =  -0.25      196  |   +1.44  353 |   -1.68 3108 |   +0.15 1558 |  South Dakota St.
1835  Stephaun Walker           =  -0.25      159  |   -0.83 2590 |   +0.59  886 |   -0.51 1619 |  Alabama A&M
1836  DeShawn Gory              =  -0.25      250  |   +0.03 1609 |   -0.28 2019 |  +12.64  596 |  Oregon St.
1837  Marvin Christie III       =  -0.25       74  |   -1.03 2748 |   +0.78  703 |   -5.53 2062 |  Jacksonville St.
1838  Sano Rutatika             =  -0.25      143  |   +0.37 1212 |   -0.62 2394 |   -5.34 2046 |  West Florida
1839  Samu Adler                =  -0.25      141  |   -1.75 3109 |   +1.49  227 |   +7.08  984 |  Butler
1840  Rodrigo Farias            =  -0.25      114  |   +0.03 1617 |   -0.28 2020 |   -4.52 1975 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Jaheem Webber             =  -0.25      139  |   -0.38 2092 |   +0.13 1463 |   +0.40 1535 |  Southern Ill.
1842  Jovan Jester Jr.          =  -0.25      146  |   -0.07 1725 |   -0.19 1894 |   -3.36 1886 |  UC Irvine
1843  Bradyn Hubbard            =  -0.25      131  |   +0.40 1182 |   -0.65 2423 |   -3.71 1920 |  Little Rock
1844  Makai Kvamme              =  -0.26      266  |   +0.49 1075 |   -0.75 2527 |   -4.78 1992 |  Western Ill.
1845  Jack Collins              =  -0.26      194  |   -0.39 2098 |   +0.13 1454 |  -11.57 2529 |  Monmouth
1846  Quinn Costello            =  -0.26      191  |   +0.43 1143 |   -0.68 2462 |   +0.23 1548 |  Michigan
1847  Jonathan Moss             =  -0.26      105  |   -0.84 2602 |   +0.59  881 |   -0.73 1646 |  App State
1848  RJ Nance                  =  -0.27      156  |   -1.07 2783 |   +0.81  679 |   -5.13 2028 |  Portland
1849  Frank Oguche              =  -0.27      140  |   +0.64  929 |   -0.91 2670 |   +0.82 1493 |  Charlotte
1850  Tylon Chatman             =  -0.27      189  |   -0.73 2480 |   +0.47 1033 |   -6.11 2105 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Nick Jefferson            =  -0.27      191  |   -0.26 1950 |   -0.01 1640 |   -5.62 2067 |  Hofstra
1852  Tan Yildizoglu            =  -0.27      186  |   -0.10 1764 |   -0.17 1862 |   +0.49 1524 |  Siena
1853  Yaroslav Nikonov          =  -0.27      239  |   +0.21 1414 |   -0.48 2238 |   -7.56 2234 |  Portland St.
1854  Sheek Pearson             =  -0.27       79  |   +0.03 1611 |   -0.30 2048 |   +0.59 1512 |  Saint Louis
1855  Jacobe Whitted            =  -0.27       75  |   -0.15 1820 |   -0.12 1812 |   -8.56 2318 |  North Ala.
1856  Myles Mayfield            =  -0.28      239  |   +0.40 1179 |   -0.68 2446 |   -7.18 2193 |  UNC Asheville
1857  Elton James               =  -0.28      111  |   +0.68  892 |   -0.96 2720 |   -3.31 1881 |  Ga. Southern
1858  Jacob Beccles             =  -0.28      133  |   -0.18 1857 |   -0.10 1786 |   +0.73 1500 |  Cornell
1859  Jake West                 =  -0.28      260  |   +0.40 1184 |   -0.68 2454 |   +2.01 1391 |  Northwestern
1860  Christian Green           =  -0.29      118  |   -1.28 2926 |   +0.99  502 |   -0.72 1645 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Jamie Kaiser, Jr.         =  -0.29      247  |   +0.12 1501 |   -0.41 2164 |   +1.62 1428 |  Richmond
1862  Luca Ace-Nasteski         =  -0.29      102  |   -0.36 2071 |   +0.08 1520 |   -6.61 2147 |  Harvard
1863  Rashaad Williams          =  -0.29      137  |   -0.71 2446 |   +0.43 1084 |   -0.59 1628 |  Ga. Southern
1864  Nick Coval                =  -0.29       85  |   -0.91 2653 |   +0.62  851 |   +3.77 1250 |  Davidson
1865  Malik Abdullahi           =  -0.29      160  |   -0.43 2150 |   +0.14 1446 |   -1.13 1681 |  Princeton
1866  Kavien Jones              =  -0.29       71  |   +0.12 1502 |   -0.41 2166 |  -15.28 2747 |  Tennessee St.
1867  Hudson Ward               =  -0.29      144  |   +0.68  890 |   -0.97 2733 |   -6.06 2100 |  Idaho
1868  Landon Clark              =  -0.29      203  |   +0.12 1512 |   -0.41 2162 |   -1.38 1704 |  Princeton
1869  Andrew Urosevic           =  -0.29       87  |   -0.34 2037 |   +0.05 1575 |   -5.20 2031 |  Lehigh
1870  Gabrielius Jokubauskas    =  -0.29      115  |   -0.00 1652 |   -0.29 2032 |   -9.69 2407 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Jaelyn Lee                =  -0.29      108  |   -0.20 1887 |   -0.09 1762 |  -20.43 2964 |  Prairie View
1872  Ben Shtolzberg            =  -0.30      104  |   +0.33 1275 |   -0.62 2392 |   +8.34  895 |  Murray St.
1873  Osmar Garcia-Araujo       =  -0.30      114  |   -0.30 1993 |   +0.01 1624 |   -3.40 1888 |  Liberty
1874  Babacar Sane              =  -0.30       74  |   +0.03 1612 |   -0.33 2080 |   +7.24  970 |  St. John's (NY)
1875  Malik Ferguson            =  -0.30      145  |   -0.51 2234 |   +0.21 1358 |  -21.01 2985 |  Southern U.
1876  KaiMani Murdock           =  -0.30      116  |   -1.30 2937 |   +1.00  492 |   -5.04 2018 |  Lafayette
1877  Veniamin Abosi            =  -0.30      117  |   -1.43 3005 |   +1.13  408 |   +1.46 1446 |  UC Davis
1878  David Thomas              =  -0.30      218  |   +0.41 1171 |   -0.70 2488 |   +1.81 1410 |  Georgia St.
1879  Owen Kelly                =  -0.30      217  |   -0.59 2315 |   +0.29 1267 |   -2.39 1799 |  Lafayette
1880  Quinton Perkins II        =  -0.30      202  |   +0.53 1032 |   -0.83 2608 |   -8.92 2349 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Brandon McCreesh          =  -0.30      215  |   -0.81 2570 |   +0.51  987 |  -12.80 2598 |  UIW
1882  Ryan Curry                =  -0.31      248  |   -0.24 1929 |   -0.06 1724 |   -4.29 1954 |  Army West Point
1883  Yuto Yamanouchi-Williams  =  -0.31       94  |   -0.70 2433 |   +0.39 1124 |  -11.48 2518 |  Southern Ind.
1884  Edwin Daniel              =  -0.31       71  |   -1.01 2737 |   +0.71  766 |   -1.21 1691 |  SFA
1885  Gabriel Ferreira          =  -0.31      124  |   -1.32 2951 |   +1.01  487 |   -6.56 2142 |  Radford
1886  Tate McCubbin             =  -0.31      153  |   +1.28  443 |   -1.59 3069 |   -5.49 2058 |  UNI
1887  Braelon Green             =  -0.31      157  |   -0.60 2329 |   +0.29 1265 |   +0.25 1545 |  Eastern Mich.
1888  David Simonovic           =  -0.31      177  |   +0.35 1238 |   -0.66 2437 |   -3.03 1863 |  Drexel
1889  Michael Eley              =  -0.32      158  |   -1.09 2801 |   +0.78  702 |  -18.93 2914 |  Prairie View
1890  Jackson Kiss              =  -0.32      148  |   -0.56 2286 |   +0.24 1324 |   +0.00 1572 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Jared Taylor              =  -0.32      117  |   -1.63 3079 |   +1.31  307 |  -10.63 2473 |  Nicholls
1892  Kosy Akametu              =  -0.32      110  |   -0.66 2380 |   +0.34 1195 |   -6.15 2111 |  Iona
1893  Rahmir Barno              =  -0.32      170  |   +0.66  914 |   -0.98 2742 |   -2.00 1764 |  UC San Diego
1894  Takai Simpkins            =  -0.32      222  |   +0.60  961 |   -0.92 2681 |   -8.06 2272 |  Lipscomb
1895  Thomas Zorbas             =  -0.32       80  |   -0.08 1735 |   -0.24 1967 |   -7.25 2203 |  Oral Roberts
1896  Caleb Hollenbeck          =  -0.32      156  |   +0.71  858 |   -1.03 2787 |   +2.16 1377 |  Tennessee Tech
1897  Elijah Brooks             =  -0.32      131  |   -0.04 1703 |   -0.28 2012 |   -4.39 1965 |  FGCU
1898  Rashawn Inglemon          =  -0.33      227  |   +1.06  562 |   -1.38 2988 |   -3.67 1915 |  Campbell
1899  Jeremy Lorenz             =  -0.33      258  |   +0.35 1241 |   -0.68 2447 |   +0.60 1509 |  St. Thomas (MN)
1900  U-Mier Graham             =  -0.33      217  |   -0.50 2222 |   +0.17 1412 |   -2.02 1766 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  TJ Johnson                =  -0.33      229  |   +0.11 1517 |   -0.44 2205 |   -1.42 1707 |  VMI
1902  Tom Beattie               =  -0.33      131  |   +0.60  962 |   -0.93 2693 |   -2.85 1846 |  UC San Diego
1903  Evan Mahaffey             =  -0.33      174  |   -0.91 2656 |   +0.59  884 |   +2.52 1340 |  Akron
1904  Amire Robinson            =  -0.33       76  |   +0.08 1551 |   -0.41 2169 |   -5.67 2070 |  Oral Roberts
1905  Easton Reagan             =  -0.33      112  |   -1.21 2882 |   +0.87  610 |   -1.80 1747 |  UC Riverside
1906  Chris Uwayo Jr            =  -0.33       71  |   -0.32 2013 |   -0.01 1646 |   -4.46 1971 |  UTRGV
1907  Jon Mani                  =  -0.33      157  |   -0.62 2348 |   +0.29 1271 |   -6.53 2138 |  UNC Greensboro
1908  Jalik Dunkley             =  -0.33      145  |   +0.30 1309 |   -0.63 2409 |  -12.24 2567 |  Robert Morris
1909  Yakhya Diop               =  -0.33      152  |   -0.96 2693 |   +0.63  843 |   -5.79 2076 |  Mount St. Mary's
1910  Teshaun Steele            =  -0.34      196  |   -1.18 2866 |   +0.85  638 |   -6.96 2178 |  New Haven


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Tayeshaun Smith           =  -0.34      102  |   -0.15 1818 |   -0.19 1897 |   -9.13 2363 |  Western Caro.
1912  Sir Mohammed              =  -0.34       89  |   -0.50 2221 |   +0.16 1424 |   -6.71 2156 |  Penn
1913  Jalen Harper              =  -0.34       77  |   +0.27 1344 |   -0.61 2375 |   +7.81  937 |  Rhode Island
1914  Raúl Villar               =  -0.35      177  |   +0.29 1326 |   -0.63 2408 |   -7.28 2204 |  Elon
1915  Peter Kramer              =  -0.35      115  |   +0.42 1153 |   -0.77 2546 |   -2.14 1774 |  Lehigh
1916  Tamaje Izuagbe            =  -0.35       98  |   +0.90  683 |   -1.25 2928 |   -1.47 1713 |  Purdue Fort Wayne
1917  Christian Doerr           =  -0.35      192  |   -0.30 1991 |   -0.05 1696 |   +3.57 1262 |  Towson
1918  JT Pettigrew              =  -0.35      170  |   +0.16 1469 |   -0.52 2290 |   +1.90 1401 |  Valparaiso
1919  Timotej Malovec           =  -0.35      130  |   +0.17 1455 |   -0.53 2301 |   -6.11 2107 |  Kansas St.
1920  Treyson Anderson          =  -0.35      143  |   +0.36 1232 |   -0.71 2498 |   +6.30 1039 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Caden Bell                =  -0.36      120  |   -0.23 1916 |   -0.12 1813 |   -8.14 2278 |  UTRGV
1922  Zach Matulu               =  -0.36      151  |   +0.08 1560 |   -0.43 2196 |   -1.84 1751 |  UAlbany
1923  Manasseh Stackhouse       =  -0.36      137  |   +0.46 1101 |   -0.82 2598 |   -2.96 1853 |  IU Indy
1924  Chidi Chiakwelu           =  -0.36      130  |   +0.09 1539 |   -0.45 2215 |   -9.33 2378 |  Presbyterian
1925  Grant Best                =  -0.36      226  |   -0.45 2173 |   +0.09 1509 |   -2.90 1848 |  Air Force
1926  Malik Olafioye            =  -0.36      122  |   -0.36 2072 |   +0.00 1633 |  -10.22 2446 |  Chicago St.
1927  Micah Smith               =  -0.36      117  |   -0.39 2102 |   +0.03 1593 |   -9.91 2426 |  West Ga.
1928  Willan Marie-Anais        =  -0.36      122  |   +0.30 1312 |   -0.66 2436 |   -5.58 2066 |  Abilene Christian
1929  Luke Susko                =  -0.36      128  |   +0.09 1540 |   -0.45 2216 |   -1.10 1679 |  Southern Ill.
1930  Nehemiah Reedus           =  -0.36      106  |   -0.77 2524 |   +0.41 1101 |   -9.76 2412 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Felipe Quinones           =  -0.36      214  |   +0.83  753 |   -1.20 2893 |   +1.22 1462 |  Fla. Atlantic
1932  Kam Sanders               =  -0.37      243  |   +1.16  500 |   -1.53 3042 |   -3.55 1904 |  Air Force
1933  Michelangelo Oberti       =  -0.37      179  |   +0.85  739 |   -1.21 2901 |   +0.20 1553 |  Boston U.
1934  Josiah Sabino             =  -0.37      230  |   -0.34 2041 |   -0.02 1665 |   -6.60 2146 |  Manhattan
1935  Jaquan Johnson            =  -0.37      131  |   +0.12 1513 |   -0.48 2248 |   +2.49 1344 |  Iowa St.
1936  Trey Brown                =  -0.37      169  |   -1.51 3043 |   +1.15  396 |  -10.40 2454 |  N.C. Central
1937  Holden Pierre-Louis       =  -0.37       60  |   -0.89 2637 |   +0.52  966 |  -10.60 2470 |  Quinnipiac
1938  Noah Williams             =  -0.37      158  |   -1.45 3012 |   +1.08  446 |   -4.58 1977 |  Bradley
1939  Miguel Allen              =  -0.37       72  |   -0.32 2012 |   -0.05 1699 |   -0.85 1658 |  Charlotte
1940  Keshawn Fisher            =  -0.37      235  |   +0.98  632 |   -1.34 2971 |   -7.09 2182 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Dezdrick Lindsay          =  -0.37      138  |   +0.07 1566 |   -0.44 2204 |   -4.84 1999 |  Kansas St.
1942  Bangot Dak                =  -0.37      118  |   -0.67 2398 |   +0.30 1252 |  +14.64  471 |  Vanderbilt
1943  Elijah Saunders           =  -0.37       71  |   -0.17 1842 |   -0.21 1919 |   -5.58 2065 |  Providence
1944  Kota Suttle Jr.           =  -0.37      108  |   -0.54 2263 |   +0.16 1421 |   -2.90 1850 |  UNLV
1945  Jonas Boulefaa            =  -0.38      100  |   +0.47 1091 |   -0.85 2623 |   +5.42 1105 |  Murray St.
1946  Binael Basil              =  -0.38       99  |   -0.78 2538 |   +0.41 1099 |  -11.68 2540 |  A&M-Corpus Christi
1947  Tristan Vukotic           =  -0.38       65  |   -0.13 1800 |   -0.24 1975 |   -4.40 1966 |  Rice
1948  Gustav Knudsen            =  -0.38      268  |   -1.00 2719 |   +0.62  848 |   +2.24 1369 |  San Francisco
1949  Ian Imegwu                =  -0.38       74  |   -0.23 1918 |   -0.14 1840 |   -2.65 1829 |  Cornell
1950  Rollie Castineyra         =  -0.38       60  |   -1.04 2758 |   +0.66  799 |   -0.50 1617 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Christian Williams        =  -0.38      159  |   +0.67  894 |   -1.05 2800 |   -1.69 1735 |  Cal St. Fullerton
1952  Jaylen Colon              =  -0.38      262  |   -0.15 1824 |   -0.23 1945 |   -1.30 1698 |  App State
1953  Max Ortega                =  -0.38       61  |   -0.66 2381 |   +0.28 1276 |  -13.16 2622 |  Loyola Maryland
1954  John Bol                  =  -0.38      168  |   -0.95 2688 |   +0.57  903 |   -0.06 1582 |  UCF
1955  Josh Scott                =  -0.38      149  |   -0.26 1947 |   -0.12 1807 |  -10.73 2480 |  Lipscomb
1956  Jamar Livingston          =  -0.38       96  |   -0.72 2455 |   +0.34 1197 |   -8.32 2298 |  Youngstown St.
1957  Marin Petkov              =  -0.38       71  |   -0.61 2332 |   +0.22 1354 |   -2.84 1845 |  Ohio
1958  Ty Davis                  =  -0.38      150  |   +0.87  718 |   -1.26 2934 |   -1.89 1756 |  Samford
1959  Austin Ball               =  -0.39       97  |   -0.80 2560 |   +0.42 1090 |   -7.40 2217 |  Eastern Ky.
1960  Dayton Williams           =  -0.39       77  |   -0.46 2186 |   +0.07 1531 |   -0.53 1622 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Jason Singleton           =  -0.39      163  |   +0.30 1307 |   -0.69 2470 |   -5.23 2035 |  Harvard
1962  JoJo Wallace              =  -0.39      129  |   +0.51 1050 |   -0.90 2656 |   -2.71 1833 |  Sacred Heart
1963  Eddrin Bronson            =  -0.39      147  |   -0.87 2620 |   +0.48 1021 |   -0.81 1654 |  The Citadel
1964  Mikey Williams            =  -0.39       98  |   -1.54 3053 |   +1.15  392 |   -7.62 2236 |  Sacramento St.
1965  Aidan Losiewicz           =  -0.39       89  |   +0.04 1596 |   -0.43 2193 |   -9.43 2385 |  New Haven
1966  Junseok Yeo               =  -0.39      214  |   -1.49 3032 |   +1.10  425 |   +5.60 1091 |  Seattle U
1967  Evan Ramsey               =  -0.39      109  |   -0.44 2170 |   +0.05 1558 |   -8.91 2348 |  Wofford
1968  Jinup Dobuol              =  -0.39       67  |   -0.97 2700 |   +0.58  898 |  -15.15 2743 |  Monmouth
1969  Zach Howell               =  -0.40      197  |   +0.88  711 |   -1.27 2942 |   +0.28 1543 |  Bowling Green
1970  Kevin Kearney             =  -0.40       99  |   -0.03 1689 |   -0.36 2118 |  -10.43 2461 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Jeremiah Johnson          =  -0.40       86  |   -0.18 1865 |   -0.22 1933 |   -0.96 1671 |  Tulsa
1972  Jeremiah Quigley          =  -0.40      260  |   -0.25 1937 |   -0.16 1851 |   -2.53 1819 |  Binghamton
1973  Kwame Evans Jr.           =  -0.40      147  |   -1.19 2869 |   +0.78  697 |   +2.41 1358 |  Villanova
1974  Anthony Thompson          =  -0.40      160  |   -0.46 2183 |   +0.05 1553 |   +6.68 1004 |  Ohio St.
1975  Robert Jennings           =  -0.40       96  |   -0.59 2312 |   +0.19 1394 |   +0.76 1497 |  Maryland
1976  Eian Elmer                =  -0.41      149  |   -1.05 2765 |   +0.64  823 |   +7.52  955 |  Wisconsin
1977  Eze Wali                  =  -0.41      165  |   -0.14 1814 |   -0.26 1994 |   -5.23 2034 |  West Florida
1978  Amari McCottry            =  -0.41      233  |   -1.30 2938 |   +0.89  594 |   -0.68 1639 |  Saint Louis
1979  Jaylin Craine             =  -0.41       66  |   -1.21 2886 |   +0.80  681 |  -22.19 3020 |  Alcorn
1980  David Simon               =  -0.41      118  |   -0.13 1798 |   -0.28 2013 |  -13.54 2643 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Max Langenfeld            =  -0.41      230  |   +0.34 1254 |   -0.75 2535 |   -3.24 1874 |  Evansville
1982  Rene D'Amelio             =  -0.41      105  |   -0.55 2280 |   +0.14 1441 |   -5.99 2092 |  California Baptist
1983  D'Aundre Samuels          =  -0.41      106  |   -0.59 2306 |   +0.17 1410 |   +3.32 1272 |  Houston Christian
1984  JaVar Daniel              =  -0.41       68  |   -0.47 2194 |   +0.05 1551 |   -4.70 1984 |  Tarleton St.
1985  Isaiah Abraham            =  -0.41      210  |   +0.15 1480 |   -0.56 2335 |   -2.55 1820 |  Kansas St.
1986  Jackson Paveletzke        =  -0.41      194  |   +0.38 1204 |   -0.79 2571 |   +1.10 1474 |  Ohio
1987  Amar Hot                  =  -0.41      101  |   +0.44 1130 |   -0.85 2622 |  -11.53 2524 |  East Texas A&M
1988  Isaiah Kalala             =  -0.41       61  |   -0.67 2396 |   +0.26 1304 |   -7.83 2252 |  Longwood
1989  Evan Haywood              =  -0.42      184  |   +0.87  722 |   -1.29 2950 |   -1.01 1676 |  Pepperdine
1990  Ross Candelino            =  -0.42      228  |   +0.61  957 |   -1.03 2784 |   -1.51 1718 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Julius Halaifonua         =  -0.42      178  |   +0.23 1388 |   -0.65 2417 |   +8.01  921 |  Oklahoma St.
1992  Latief Lorenzano-White    =  -0.42      186  |   -0.18 1858 |   -0.24 1970 |   -2.48 1814 |  Drexel
1993  Michael Montano           =  -0.42       72  |   -0.41 2122 |   -0.01 1651 |   -8.87 2338 |  Southern Miss.
1994  Jalen Lyn                 =  -0.42      126  |   +0.43 1131 |   -0.86 2631 |   -5.81 2078 |  Little Rock
1995  Miles Rose                =  -0.42       96  |   +1.08  553 |   -1.50 3035 |   -2.22 1782 |  UAlbany
1996  Linus Holmstrom           =  -0.43      143  |   +0.22 1400 |   -0.64 2416 |   -7.48 2230 |  Youngstown St.
1997  Farouk Muntari            =  -0.43       77  |   -1.13 2820 |   +0.69  775 |   -5.78 2074 |  Delaware St.
1998  Josiah LeGree             =  -0.43      125  |   +0.53 1023 |   -0.97 2731 |   -3.53 1898 |  UTSA
1999  Kingston McKoy            =  -0.43      150  |   -0.96 2690 |   +0.52  969 |   -4.01 1940 |  Colgate
2000  Chase Cormier             =  -0.44      153  |   -0.20 1878 |   -0.24 1963 |   -4.50 1974 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  SIMMMARTEN.SAADI          =  -0.44       71  |   +0.46 1100 |   -0.90 2658 |   -9.04 2359 |  Central Ark.
2002  Jayden Cooper             =  -0.44      140  |   -1.44 3011 |   +1.01  490 |   -5.15 2029 |  ETSU
2003  Dayton Forsythe           =  -0.44       83  |   -0.51 2238 |   +0.08 1524 |   +3.74 1253 |  Oklahoma
2004  Tim Hall Jr.              =  -0.44       91  |   -0.79 2541 |   +0.35 1185 |   -7.44 2222 |  West Florida
2005  Landyn Colyer             =  -0.44      147  |   -0.73 2470 |   +0.29 1264 |   -2.44 1807 |  Middle Tenn.
2006  Trey Campbell             =  -0.44      202  |   -0.68 2411 |   +0.24 1321 |   +0.79 1495 |  Utah
2007  Trey Lewis                =  -0.44      140  |   -0.05 1709 |   -0.39 2142 |   -9.33 2379 |  Ball St.
2008  Chancellor Perkins        =  -0.44       82  |   -0.16 1832 |   -0.28 2024 |   -7.32 2208 |  Grambling
2009  Jack Payne                =  -0.44      215  |   -0.45 2174 |   +0.01 1625 |   -8.87 2341 |  Long Beach St.
2010  Antoine Arnett            =  -0.45       64  |   -0.76 2511 |   +0.32 1229 |   -4.36 1961 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Alexander Lesburt Jr.     =  -0.45      241  |   -0.35 2044 |   -0.10 1777 |   -4.21 1948 |  Merrimack
2012  Davis Kern                =  -0.45      204  |   +0.25 1353 |   -0.70 2486 |   -0.64 1635 |  South Dakota St.
2013  Cameron Holmes            =  -0.45      121  |   +0.23 1385 |   -0.68 2458 |   +4.38 1190 |  Arizona
2014  Stephen Williams          =  -0.45      218  |   +0.80  789 |   -1.25 2929 |   -0.34 1599 |  South Alabama
2015  Zach Trezvant             =  -0.45       60  |   -0.76 2505 |   +0.31 1244 |  -15.97 2782 |  Eastern Wash.
2016  Patrick Tivnan Jr.        =  -0.45       97  |   -0.33 2026 |   -0.12 1811 |   +0.46 1526 |  Dartmouth
2017  Kilian Brockhoff          =  -0.45       74  |   -0.24 1924 |   -0.22 1932 |   -4.77 1991 |  Eastern Mich.
2018  Danilo Jovanovich         =  -0.46      233  |   +0.04 1604 |   -0.49 2261 |  -12.99 2613 |  Milwaukee
2019  John Squire               =  -0.46      197  |   -0.95 2684 |   +0.49 1004 |   -1.09 1678 |  New Hampshire
2020  Pharrel Payne             =  -0.46      197  |   -0.33 2028 |   -0.13 1822 |   +0.29 1542 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Daylon Dickerson          =  -0.46      145  |   +0.10 1530 |   -0.56 2334 |   -5.56 2063 |  West Florida
2022  Alier Maluk               =  -0.46       78  |   -0.36 2062 |   -0.10 1779 |   -6.66 2151 |  McNeese
2023  Brandon Rechsteiner       =  -0.46      262  |   -0.03 1685 |   -0.43 2191 |   -3.80 1926 |  Kansas St.
2024  Melvin Bell Jr.           =  -0.46      220  |   -0.13 1794 |   -0.34 2089 |   -7.46 2226 |  North Dakota St.
2025  Shamiere Green            =  -0.46      202  |   -0.90 2641 |   +0.43 1075 |   -7.14 2187 |  Lindenwood
2026  Lyndell Buckingham Jr.    =  -0.47       77  |   -0.20 1889 |   -0.26 1993 |  -15.34 2753 |  Jacksonville
2027  Mac Wrecke                =  -0.47       70  |   -1.43 3006 |   +0.96  533 |  -13.86 2667 |  Green Bay
2028  Ruey Ruey                 =  -0.48      188  |   -0.30 1986 |   -0.17 1876 |   -7.19 2194 |  Niagara
2029  Josiah Johnson            =  -0.48      121  |   -0.72 2449 |   +0.24 1327 |   -4.96 2012 |  UC Irvine
2030  Jack Smiley               =  -0.48      199  |   -0.23 1917 |   -0.25 1976 |   -1.18 1688 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Roddy Gayle Jr.           =  -0.48      196  |   -0.27 1954 |   -0.21 1924 |   -0.41 1609 |  Michigan
2032  Trey Boyd III             =  -0.48       80  |   -0.42 2144 |   -0.06 1715 |  -12.46 2580 |  Hofstra
2033  Bradey Henige             =  -0.48      171  |   +0.67  904 |   -1.15 2861 |   -2.74 1838 |  Fresno St.
2034  Liam McChesney            =  -0.48      126  |   +0.26 1345 |   -0.75 2529 |   -7.91 2259 |  Manhattan
2035  Desmond Williams          =  -0.49       87  |   -0.42 2146 |   -0.06 1721 |   -1.61 1729 |  South Alabama
2036  Jasraj Gill               =  -0.49      225  |   -0.16 1837 |   -0.32 2071 |   -3.27 1877 |  Lafayette
2037  Lucius Gibson-Savadel     =  -0.49      175  |   -0.47 2199 |   -0.02 1652 |  -19.02 2921 |  UMES
2038  Brian Amuneke             =  -0.49      190  |   +1.10  540 |   -1.59 3067 |   -1.47 1714 |  Fresno St.
2039  Brooklyn Hicks            =  -0.49      145  |   -0.62 2347 |   +0.13 1458 |   -4.73 1988 |  CSUN
2040  Will Mortimore            =  -0.49       87  |   +0.14 1489 |   -0.63 2404 |   -1.15 1684 |  Col. of Charleston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Victor Valdes             =  -0.49      157  |   +0.07 1567 |   -0.56 2339 |   +6.74 1001 |  Georgia Tech
2042  Samuel Dada               =  -0.50      109  |   +0.67  895 |   -1.17 2874 |   -9.06 2360 |  Western Caro.
2043  Anthony Gause             =  -0.50       86  |   -0.10 1754 |   -0.40 2158 |  -22.97 3046 |  Prairie View
2044  Ray Adams                 =  -0.50       89  |   +0.30 1315 |   -0.80 2576 |   +2.37 1359 |  Seattle U
2045  Bennett Basich            =  -0.50      125  |   -0.99 2711 |   +0.49 1011 |   -3.53 1899 |  NIU
2046  Ethan Griffin             =  -0.50       98  |   -0.67 2393 |   +0.17 1418 |  -21.94 3010 |  Alcorn
2047  Stef van Bussel           =  -0.50      150  |   +0.57  987 |   -1.08 2825 |   -2.75 1839 |  South Dakota
2048  ND Okafor                 =  -0.51      120  |   -1.43 3007 |   +0.93  563 |   +2.41 1357 |  Mississippi St.
2049  Jordan Clark              =  -0.51      147  |   -0.77 2516 |   +0.26 1302 |  -13.10 2617 |  Montana
2050  Jadin Collins-Roberts     =  -0.51      204  |   -0.76 2504 |   +0.25 1317 |   -2.16 1775 |  Marist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Drew Steffe               =  -0.51      178  |   -0.16 1835 |   -0.35 2102 |   -8.88 2342 |  Buffalo
2052  CJ Happy                  =  -0.51       90  |   -0.94 2679 |   +0.43 1074 |   -2.66 1830 |  Princeton
2053  Cutter Sisk               =  -0.51      157  |   +0.42 1149 |   -0.93 2694 |   -7.62 2237 |  Wofford
2054  Huascar Cuevas            =  -0.51       63  |   -0.73 2476 |   +0.22 1352 |   -1.87 1755 |  FIU
2055  Jeremiah Jenkins          =  -0.51      242  |   -0.53 2260 |   +0.02 1605 |   -1.85 1752 |  Brown
2056  Tiernan Stynes            =  -0.51      134  |   +0.37 1221 |   -0.88 2645 |   -3.07 1867 |  Cal St. Fullerton
2057  Aiden Disu                =  -0.51      171  |   -1.08 2789 |   +0.56  920 |   -3.05 1864 |  Iona
2058  Xavier Booker             =  -0.51       94  |   -0.46 2182 |   -0.06 1709 |   +3.67 1259 |  UCLA
2059  Michael Collins           =  -0.51       73  |   +0.14 1483 |   -0.66 2429 |   -0.41 1608 |  Lamar University
2060  Chace Watley              =  -0.52      242  |   +0.43 1136 |   -0.95 2706 |   -6.59 2145 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Baboucarr Njie            =  -0.52      130  |   -0.77 2520 |   +0.25 1312 |   -2.25 1785 |  Temple
2062  Jordyn Kee                =  -0.52       92  |   -0.77 2515 |   +0.25 1319 |   -6.55 2141 |  Radford
2063  Tristan Thompson          =  -0.52      179  |   -1.27 2923 |   +0.75  728 |   -9.27 2375 |  Coastal Carolina
2064  MJ Thomas                 =  -0.52      104  |   +0.30 1314 |   -0.82 2599 |   -2.80 1843 |  UNLV
2065  Sebastian Robinson        =  -0.52      117  |   +0.94  661 |   -1.46 3023 |  -12.24 2568 |  A&M-Corpus Christi
2066  Ali Diouf                 =  -0.52       84  |   +0.24 1370 |   -0.77 2545 |   -9.00 2356 |  Quinnipiac
2067  Ethan Marten-Coney        =  -0.53       67  |   -0.54 2270 |   +0.02 1612 |  -14.82 2725 |  Bucknell
2068  Cameron Grant             =  -0.53      179  |   +0.20 1421 |   -0.73 2509 |   -6.78 2161 |  UNC Greensboro
2069  Langston Hackworth        =  -0.53       58  |   -0.16 1830 |   -0.37 2123 |  -14.81 2723 |  Presbyterian
2070  Jackson Cooper            =  -0.53      170  |   -0.40 2118 |   -0.13 1825 |   -4.72 1987 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Bryson Wheatfall          =  -0.53       80  |   -0.87 2622 |   +0.34 1205 |  -12.49 2583 |  A&M-Corpus Christi
2072  Eoin Dillon               =  -0.54      109  |   -0.36 2066 |   -0.17 1879 |   -2.64 1827 |  Belmont
2073  Jonathan Sanderson        =  -0.54      127  |   -0.29 1973 |   -0.25 1982 |   +4.76 1161 |  Notre Dame
2074  Bukky Oboye               =  -0.54      120  |   +0.17 1457 |   -0.71 2501 |   +2.81 1316 |  Auburn
2075  MJ Russell                =  -0.54      122  |   -0.35 2046 |   -0.19 1902 |   -1.11 1680 |  SFA
2076  Bol Dengdit               =  -0.54      161  |   -0.36 2064 |   -0.18 1884 |   -0.05 1579 |  Hawaii
2077  Freddie Dilione V         =  -0.54      153  |   -1.79 3126 |   +1.25  340 |   +5.22 1122 |  Georgia
2078  Isaiah Coleman            =  -0.54      159  |   +0.55 1009 |   -1.09 2833 |   -0.43 1612 |  UTSA
2079  Aaron Gutman              =  -0.54      189  |   -0.59 2318 |   +0.05 1566 |   -4.84 2000 |  Evansville
2080  Trevor Frank              =  -0.54       64  |   -0.80 2563 |   +0.26 1301 |  -11.87 2551 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Thomas Batties II         =  -0.54      220  |   -1.19 2873 |   +0.65  817 |   -6.39 2126 |  Harvard
2082  Quinn Gibson              =  -0.54      152  |   +0.52 1037 |   -1.07 2812 |   -2.39 1798 |  Cornell
2083  Aidan Braccia             =  -0.55       78  |   -0.06 1718 |   -0.49 2253 |   -0.69 1641 |  San Francisco
2084  Chance Puryear            =  -0.55      139  |   -0.11 1772 |   -0.44 2201 |   -5.50 2059 |  Indiana St.
2085  Justin Burns              =  -0.55      126  |   -0.47 2195 |   -0.08 1753 |   +0.54 1516 |  Drake
2086  Trey Beamer               =  -0.55      204  |   -0.48 2205 |   -0.07 1738 |   +1.29 1457 |  FIU
2087  Adam Oumiddoch            =  -0.55      112  |   +0.49 1073 |   -1.04 2798 |   +4.39 1189 |  Villanova
2088  Alex Godley               =  -0.55      153  |   +0.48 1087 |   -1.03 2785 |   -8.03 2268 |  West Florida
2089  JaQualon "JQ" Roberts     =  -0.55       92  |   -0.88 2629 |   +0.33 1212 |   +2.54 1337 |  Davidson
2090  Parker Seithel            =  -0.55       79  |   -0.66 2384 |   +0.11 1482 |  -11.65 2537 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Connor Dow                =  -0.55       87  |   +0.05 1591 |   -0.60 2366 |   -7.42 2218 |  Oral Roberts
2092  Andy Sigiscar             =  -0.55      129  |   -0.78 2534 |   +0.23 1340 |   +1.24 1461 |  LMU (CA)
2093  Quentin Duncan            =  -0.55       96  |   -0.38 2088 |   -0.18 1880 |  -13.80 2664 |  NJIT
2094  Isaiah Manning            =  -0.55      135  |   -0.69 2416 |   +0.13 1455 |   -8.56 2319 |  Western Caro.
2095  Alex Harper               =  -0.56      124  |   -0.02 1668 |   -0.54 2310 |   -5.22 2032 |  Charleston So.
2096  Dragos Lungu              =  -0.56      194  |   +0.43 1140 |   -0.98 2751 |   -1.65 1732 |  Fresno St.
2097  Sentinel Moore            =  -0.56      134  |   -0.10 1753 |   -0.46 2222 |   -5.30 2040 |  Campbell
2098  Larry Hughes II           =  -0.56      122  |   -0.82 2578 |   +0.26 1299 |   -8.87 2340 |  Sacramento St.
2099  Abdou Toure               =  -0.56       85  |   -0.21 1891 |   -0.35 2109 |   +7.17  977 |  Arkansas
2100  PHOENIX.WOODSON           =  -0.56       82  |   -0.17 1847 |   -0.39 2138 |   -7.42 2220 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Samuel Mbingazo           =  -0.56       88  |   -0.21 1901 |   -0.35 2101 |  -14.60 2710 |  Jacksonville
2102  Brennan Miller            =  -0.56      142  |   +0.28 1332 |   -0.84 2612 |   -9.50 2394 |  SIUE
2103  Anquan Boldin Jr.         =  -0.56      136  |   +0.08 1553 |   -0.64 2413 |  -13.21 2625 |  Stonehill
2104  Rickey Bradley            =  -0.56      219  |   -0.53 2255 |   -0.03 1682 |   -2.01 1765 |  VMI
2105  KC Ugwuakazi              =  -0.56      124  |   -0.39 2096 |   -0.18 1881 |  -13.84 2665 |  Robert Morris
2106  Isaac Dye                 =  -0.56      145  |   +0.83  755 |   -1.39 2999 |   -6.16 2112 |  Abilene Christian
2107  Demari Williams           =  -0.57       73  |   +0.17 1454 |   -0.74 2520 |   -3.95 1935 |  UTSA
2108  Kerrington Kiel           =  -0.57      188  |   +0.24 1380 |   -0.80 2584 |   -8.02 2267 |  Troy
2109  Brock Vice                =  -0.57      177  |   +0.66  907 |   -1.23 2908 |   -5.66 2069 |  Kansas St.
2110  Kelvin Amoako             =  -0.57      159  |   -0.20 1882 |   -0.37 2121 |   -7.62 2238 |  Youngstown St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Jeremiah Evans            =  -0.57       70  |   -0.88 2624 |   +0.31 1246 |  -15.29 2749 |  Louisiana
2112  Brandin Cummings          =  -0.57       99  |   +0.50 1065 |   -1.07 2811 |   -6.11 2104 |  Memphis
2113  Semaj Carter              =  -0.57       70  |   -0.32 2016 |   -0.25 1980 |  -15.49 2758 |  Montana
2114  Daniel Rouzan             =  -0.57      137  |   +0.20 1419 |   -0.78 2552 |  -14.21 2685 |  Bethune-Cookman
2115  DeAndre Craig             =  -0.57      187  |   +0.89  698 |   -1.47 3027 |   -1.79 1745 |  Purdue Fort Wayne
2116  Noah Treadwell            =  -0.57      172  |   -0.69 2419 |   +0.11 1476 |   -7.42 2221 |  South Carolina St.
2117  Ogbe Uagboe               =  -0.58       95  |   -0.57 2293 |   -0.01 1636 |  -10.50 2465 |  Cleveland St.
2118  Jordan Gabriel            =  -0.58      158  |   -0.25 1935 |   -0.33 2083 |   -2.76 1840 |  Marist
2119  Kedrick Curtis            =  -0.58      178  |   +1.79  203 |   -2.36 3207 |   -4.79 1994 |  Sacred Heart
2120  Zion Ibekwe               =  -0.58       62  |   -0.40 2113 |   -0.18 1882 |  -14.19 2684 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Japhet Moupadele          =  -0.58      119  |   -0.73 2459 |   +0.15 1436 |   -9.79 2414 |  Youngstown St.
2122  Jamari Piercy             =  -0.58      132  |   -1.40 2988 |   +0.81  670 |  -17.34 2853 |  Coppin St.
2123  Jordan Stiemke            =  -0.58      254  |   +0.24 1375 |   -0.83 2604 |   -6.37 2125 |  Jacksonville St.
2124  Nic Codie                 =  -0.59       90  |   -1.33 2958 |   +0.74  734 |   +2.22 1370 |  SMU
2125  Adante’ Holiman           =  -0.59      170  |   +0.60  970 |   -1.18 2884 |   +1.95 1397 |  Old Dominion
2126  Mathis Courbon            =  -0.59      101  |   -1.00 2726 |   +0.41 1096 |   +5.87 1072 |  Murray St.
2127  Anthony Ruffolo           =  -0.59      266  |   -0.28 1969 |   -0.32 2067 |   -2.51 1815 |  Charleston So.
2128  Zion Stanford             =  -0.59      266  |   -0.49 2213 |   -0.10 1781 |   +2.41 1356 |  Towson
2129  Kenyata Carbon            =  -0.59       88  |   +0.77  810 |   -1.36 2974 |   -9.66 2405 |  Morehead St.
2130  Zion Wilburn              =  -0.60       61  |   -0.17 1839 |   -0.43 2189 |   -1.45 1712 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Gus Etchison              =  -0.60      173  |   +0.36 1227 |   -0.96 2719 |   -4.45 1968 |  IU Indy
2132  Joe Sayler                =  -0.60      234  |   +0.24 1374 |   -0.84 2619 |   -0.72 1644 |  South Dakota St.
2133  Stefanos Spartalis        =  -0.60      214  |   -1.02 2743 |   +0.42 1088 |  -12.90 2604 |  Monmouth
2134  PJ Farmer                 =  -0.60      133  |   +1.02  596 |   -1.62 3079 |   -9.87 2422 |  Southeast Mo. St.
2135  Derek Goodman             =  -0.61      186  |   +0.03 1605 |   -0.64 2412 |  -10.79 2484 |  Mercer
2136  Jordan Rogers             =  -0.61       58  |   -0.57 2290 |   -0.04 1686 |  -15.09 2736 |  Denver
2137  Nate Malosa               =  -0.61      152  |   -1.29 2931 |   +0.68  793 |  -14.74 2720 |  Milwaukee
2138  Desmond Bellot Jr         =  -0.61       70  |   -1.46 3022 |   +0.85  629 |   -4.59 1980 |  Fordham
2139  Seth Amunrud              =  -0.61       73  |   -0.92 2661 |   +0.31 1241 |   -4.38 1964 |  Montana St.
2140  Levi Valdo                =  -0.61      135  |   +0.15 1477 |   -0.76 2542 |   -8.30 2294 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Zsombor Maronka           =  -0.61      101  |   +0.37 1217 |   -0.98 2747 |   +7.36  961 |  St. John's (NY)
2142  Osiris Grady              =  -0.61      101  |   -1.06 2774 |   +0.45 1059 |   -9.51 2396 |  Sacramento St.
2143  Duran Parish              =  -0.61       67  |   -1.24 2895 |   +0.62  849 |  -24.03 3072 |  Southern U.
2144  Jordan Brathwaite         =  -0.62      238  |   -0.67 2389 |   +0.05 1564 |   -6.04 2097 |  Yale
2145  Nas Hart                  =  -0.62      179  |   -0.42 2136 |   -0.20 1916 |   -3.58 1906 |  Quinnipiac
2146  Preston Vandermyde        =  -0.62      115  |   -0.14 1803 |   -0.48 2244 |  -17.47 2858 |  Utah Tech
2147  Ebenezer Ogoh             =  -0.62       64  |   -0.22 1908 |   -0.40 2157 |  -19.33 2933 |  UMES
2148  Jae'Coby Osborne          =  -0.62      213  |   -0.63 2361 |   +0.01 1620 |   -7.12 2186 |  New Mexico St.
2149  Demetrius Lilley          =  -0.62      217  |   +0.14 1482 |   -0.76 2541 |   -2.24 1783 |  Binghamton
2150  Joshua Obiora             =  -0.62      183  |   -0.02 1671 |   -0.60 2368 |   -7.80 2250 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Ethan Simmon              =  -0.62       93  |   -1.11 2811 |   +0.48 1013 |   -3.03 1861 |  Stony Brook
2152  Isaiah Wilks              =  -0.62       98  |   -1.17 2852 |   +0.54  951 |  -14.48 2699 |  Louisiana
2153  Joey Hart                 =  -0.62       58  |   -0.54 2265 |   -0.09 1759 |  -16.56 2808 |  Ball St.
2154  Steele Venters            =  -0.62      161  |   +0.32 1284 |   -0.94 2700 |   +3.66 1261 |  Washington
2155  Andrew Alia               =  -0.63      216  |   +0.36 1226 |   -0.99 2753 |   -2.13 1773 |  Drake
2156  David Bolden              =  -0.63      321  |   -0.51 2232 |   -0.13 1816 |  -11.97 2557 |  NJIT
2157  Lucas Scroggins           =  -0.64      132  |   -0.30 1984 |   -0.34 2096 |   +0.30 1539 |  UIC
2158  Ayuba Bryant Jr.          =  -0.64      178  |   -0.78 2536 |   +0.14 1444 |   -9.67 2406 |  North Florida
2159  Jordyn Buchanan           =  -0.64      125  |   -0.48 2204 |   -0.16 1859 |   -1.61 1727 |  East Carolina
2160  Javon Bennett             =  -0.65       63  |   +0.30 1308 |   -0.95 2710 |   -0.74 1647 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Da'Mori Lytch             =  -0.65      137  |   -0.04 1702 |   -0.60 2372 |   -3.65 1913 |  App State
2162  Damone King               =  -0.65      127  |   -0.80 2553 |   +0.15 1437 |   -7.84 2253 |  Eastern Ky.
2163  Trevor Roe                =  -0.65      245  |   -0.18 1864 |   -0.47 2231 |  -10.97 2495 |  Le Moyne
2164  DaCory Porter             =  -0.65       59  |   +0.09 1535 |   -0.75 2528 |   -3.18 1871 |  Eastern Mich.
2165  Nes Emeneke               =  -0.65       85  |   -0.46 2190 |   -0.19 1900 |   -7.39 2216 |  UC Irvine
2166  Tyler McKinley            =  -0.65       87  |   -0.70 2440 |   +0.05 1568 |   -1.31 1699 |  Charlotte
2167  Chance Trujillo           =  -0.66      186  |   -0.91 2654 |   +0.26 1305 |   -0.42 1610 |  Hawaii
2168  Ryan Agarwal              =  -0.66      192  |   -0.75 2493 |   +0.09 1504 |   -1.03 1677 |  Loyola Chicago
2169  Marcus Banks              =  -0.66      180  |   -0.59 2311 |   -0.07 1740 |   -3.97 1936 |  The Citadel
2170  JaJuan Nicholls           =  -0.66      142  |   -0.96 2694 |   +0.30 1247 |  -14.65 2714 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Makhai Valentine          =  -0.66      167  |   -0.71 2445 |   +0.05 1561 |   +9.12  843 |  George Mason
2172  Jaevian Alston            =  -0.67       74  |   -0.58 2301 |   -0.09 1757 |  -12.38 2578 |  Coastal Carolina
2173  Luka Skoric               =  -0.67      107  |   -0.73 2471 |   +0.07 1536 |   +3.01 1297 |  San Diego St.
2174  Brady Shoulders           =  -0.67      220  |   +0.07 1562 |   -0.74 2519 |   -9.90 2425 |  Mercer
2175  Mambourou Mara            =  -0.67      139  |   -0.17 1853 |   -0.49 2263 |   +3.18 1280 |  Houston Christian
2176  Cole Kirouac              =  -0.67       94  |   -1.06 2775 |   +0.39 1130 |   +3.82 1246 |  Georgia Tech
2177  Eric Mejia                =  -0.67       68  |   -0.56 2289 |   -0.11 1791 |   -5.33 2043 |  Fairfield
2178  Adrame Diongue            =  -0.67      112  |   -0.63 2360 |   -0.04 1688 |  -10.06 2434 |  New Mexico St.
2179  Kaiden Myers              =  -0.67       74  |   -0.30 1989 |   -0.37 2124 |   -6.02 2094 |  Rice
2180  Aiden Derkack             =  -0.67      238  |   -0.21 1899 |   -0.46 2226 |   +1.72 1415 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Charles Barnes            =  -0.68      126  |   +0.06 1579 |   -0.73 2511 |   -7.98 2262 |  UNC Greensboro
2182  Lincoln Goodwin           =  -0.68      191  |   +1.21  476 |   -1.89 3150 |   +0.92 1486 |  Kansas City
2183  Colt Langdon              =  -0.68       85  |   -0.33 2022 |   -0.35 2112 |   -1.44 1710 |  Marshall
2184  Noah Otshudi              =  -0.68      268  |   -1.06 2770 |   +0.37 1148 |   +2.24 1368 |  Marshall
2185  Jordi Rodriguez-Stegemeij =  -0.68       71  |   -0.46 2181 |   -0.23 1946 |   -1.73 1738 |  Charlotte
2186  Armonii Benjamin          =  -0.68       78  |   -0.62 2345 |   -0.07 1731 |  -26.18 3124 |  Southern U.
2187  Tim Walker                =  -0.68      129  |   -0.79 2547 |   +0.11 1483 |   -9.02 2357 |  New Haven
2188  Will Shortt               =  -0.68      132  |   -0.75 2499 |   +0.07 1532 |  -12.12 2563 |  Northern Ky.
2189  Jyi Dawkins               =  -0.68       90  |   +0.10 1526 |   -0.79 2561 |   -9.96 2428 |  Wofford
2190  Jackson Holcombe          =  -0.68      164  |   -1.24 2901 |   +0.56  923 |   -0.50 1616 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Cameron Williams          =  -0.69       79  |   +0.58  985 |   -1.27 2939 |  -10.86 2491 |  Kent St.
2192  Jaden Newell              =  -0.69       70  |   +0.37 1210 |   -1.06 2807 |  -17.74 2867 |  Jacksonville
2193  Isaac Taveras             =  -0.69      231  |   -1.72 3102 |   +1.03  480 |   -3.97 1937 |  Southern Miss.
2194  Sam Donald                =  -0.69      267  |   +0.87  715 |   -1.57 3062 |  -11.58 2531 |  Bellarmine
2195  Jotham Nweke              =  -0.69       95  |   -0.09 1748 |   -0.60 2364 |   +0.24 1546 |  Old Dominion
2196  Will Lovings-Watts        =  -0.69      234  |   +0.37 1219 |   -1.06 2806 |  -11.18 2503 |  Chicago St.
2197  Jaelon Germany            =  -0.69      213  |   -0.80 2555 |   +0.10 1489 |   -8.24 2288 |  Holy Cross
2198  Ralfs Rudusans            =  -0.69      100  |   -0.89 2634 |   +0.19 1388 |   -7.23 2198 |  Lehigh
2199  Ashton Williamson         =  -0.70       95  |   -0.30 1987 |   -0.39 2150 |   -6.68 2153 |  Purdue Fort Wayne
2200  Daniil Glazkov            =  -0.70       95  |   -1.15 2844 |   +0.46 1046 |   -7.59 2235 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Ethan Greenberg           =  -0.70      121  |   +0.17 1462 |   -0.87 2635 |   -7.21 2197 |  Air Force
2202  Oskar Stumer              =  -0.70      141  |   -0.89 2639 |   +0.20 1378 |  -12.46 2581 |  Denver
2203  Justin Houser             =  -0.70      134  |   -0.00 1650 |   -0.70 2481 |   -6.84 2165 |  FGCU
2204  JJ Kelly                  =  -0.70      181  |   -0.48 2207 |   -0.22 1931 |   -2.16 1776 |  UTSA
2205  Isaiah Carroll            =  -0.70       78  |   -0.60 2325 |   -0.10 1774 |   -8.19 2282 |  Penn
2206  Patrick McDonough         =  -0.70       65  |   -0.40 2110 |   -0.30 2052 |   -6.83 2163 |  Army West Point
2207  Jacob Zhu                 =  -0.71      123  |   +0.50 1055 |   -1.21 2899 |  -10.17 2440 |  Western Caro.
2208  Edouard Benoit            =  -0.71      180  |   +0.51 1047 |   -1.22 2904 |   -3.66 1914 |  Lehigh
2209  Clayton Jewell            =  -0.71       93  |   -0.50 2216 |   -0.21 1923 |  -13.95 2669 |  Southeast Mo. St.
2210  Ty Tabales                =  -0.71      155  |   -0.65 2371 |   -0.06 1720 |   -5.93 2086 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  AJ Abrams                 =  -0.71      134  |   -0.40 2111 |   -0.31 2059 |  -22.70 3036 |  Mississippi Val.
2212  Bo Aldridge               =  -0.71      171  |   +0.02 1631 |   -0.73 2507 |  -10.12 2439 |  East Texas A&M
2213  Demar Burton              =  -0.71       94  |   -0.13 1801 |   -0.58 2349 |  -24.90 3095 |  Eastern Ill.
2214  Jacob Huggins             =  -0.71      129  |   -0.27 1966 |   -0.44 2199 |   -3.48 1895 |  Princeton
2215  Aaron Womack III          =  -0.71      124  |   -1.03 2750 |   +0.31 1234 |  -14.84 2727 |  Milwaukee
2216  Zoumana Traore            =  -0.71      157  |   -2.00 3165 |   +1.29  313 |   -8.79 2333 |  New Haven
2217  Peyton Heiss              =  -0.72      137  |   -0.77 2519 |   +0.05 1556 |   -4.45 1969 |  IU Indy
2218  Dalton Scantlebury        =  -0.72      102  |   -0.21 1898 |   -0.51 2275 |   -5.51 2060 |  Penn
2219  Jacob Taylor              =  -0.72      233  |   -1.26 2913 |   +0.54  955 |   -3.60 1908 |  Charleston So.
2220  Kayden Allen              =  -0.72      104  |   -0.30 1981 |   -0.42 2180 |   +3.21 1277 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Bryson Bahl               =  -0.72       63  |   +0.25 1357 |   -0.97 2739 |   -6.88 2167 |  Drake
2222  Leandro Gysel             =  -0.72      188  |   -0.92 2665 |   +0.20 1369 |  -11.49 2521 |  Le Moyne
2223  Alexander Daushvili       =  -0.72      158  |   -0.74 2486 |   +0.02 1608 |   -4.12 1943 |  VMI
2224  Josiah Lawson             =  -0.72      135  |   -0.46 2192 |   -0.26 1989 |   -3.01 1859 |  Howard
2225  Hassan Washington         =  -0.72       95  |   -0.61 2337 |   -0.11 1797 |   -7.92 2261 |  Grambling
2226  Alton Hamilton IV         =  -0.72      194  |   -1.13 2824 |   +0.41 1108 |  -14.29 2688 |  Eastern Wash.
2227  Riley Massey              =  -0.72      241  |   -0.55 2276 |   -0.17 1872 |   -7.45 2224 |  North Dakota St.
2228  AJ Patterson              =  -0.72      105  |   -0.12 1782 |   -0.61 2377 |   -8.57 2321 |  Air Force
2229  Tucker Anderson           =  -0.73       98  |   -0.20 1890 |   -0.52 2291 |   -9.20 2371 |  Central Ark.
2230  Spence Wewe               =  -0.73      109  |   -0.53 2258 |   -0.19 1901 |   -9.59 2404 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Neo Avdalas               =  -0.73      100  |   -0.15 1815 |   -0.58 2353 |   +2.32 1363 |  North Carolina
2232  James Morrow              =  -0.73      104  |   -0.49 2214 |   -0.23 1956 |  -14.45 2695 |  Jacksonville
2233  Brannon Martinsen         =  -0.73       80  |   -0.92 2662 |   +0.19 1382 |   +1.48 1443 |  San Diego
2234  Ziyade Ndancky            =  -0.73      167  |   -0.45 2177 |   -0.28 2009 |  -16.70 2820 |  ULM
2235  Cbo Newton                =  -0.73      103  |   -0.25 1940 |   -0.48 2247 |   -7.29 2206 |  Tennessee Tech
2236  Jamarion Batemon          =  -0.73      171  |   -0.41 2131 |   -0.32 2076 |   +4.22 1209 |  Iowa St.
2237  Zion Sensley              =  -0.73      256  |   -0.22 1910 |   -0.51 2287 |   +1.86 1406 |  LMU (CA)
2238  Oliver Kullamäe           =  -0.74      116  |   +0.12 1509 |   -0.86 2629 |   -0.32 1596 |  San Jose St.
2239  Meechie White             =  -0.74       94  |   -0.44 2163 |   -0.29 2038 |   -7.24 2200 |  Indiana St.
2240  Tuscan Onuoha             =  -0.74       70  |   -0.82 2574 |   +0.08 1517 |  -23.42 3059 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Jake Blackburn            =  -0.74      107  |   -0.58 2304 |   -0.15 1844 |   -5.29 2039 |  Binghamton
2242  Truman Claytor IV         =  -0.74      304  |   -0.99 2714 |   +0.25 1309 |   -2.96 1854 |  Ga. Southern
2243  Eli Wilborn               =  -0.74      119  |   -1.11 2813 |   +0.37 1154 |   -6.74 2159 |  Merrimack
2244  Ryan Abelman              =  -0.74      194  |   +0.97  634 |   -1.71 3118 |  -11.89 2553 |  Northern Ariz.
2245  Brendan Martin            =  -0.74       61  |   -0.72 2450 |   -0.02 1661 |   -7.16 2190 |  Air Force
2246  Ja'Corey Lipkins          =  -0.74      175  |   -0.29 1977 |   -0.45 2214 |   -8.56 2317 |  UNC Asheville
2247  Noah Shelby               =  -0.74      195  |   -0.05 1713 |   -0.69 2464 |   +0.54 1518 |  UT Arlington
2248  Cameron Love              =  -0.74       78  |   +0.23 1391 |   -0.97 2735 |   -3.64 1910 |  Kansas City
2249  Jace Posey                =  -0.74      153  |   +0.21 1407 |   -0.96 2717 |   -7.35 2209 |  UTRGV
2250  Donovan Raymond           =  -0.75       58  |   +0.24 1373 |   -0.99 2752 |  -19.56 2940 |  Western Caro.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Jacob Furphy              =  -0.75       86  |   +0.29 1317 |   -1.04 2794 |   +0.60 1511 |  Boston College
2252  Anthony Smith lll         =  -0.75      233  |   +1.33  406 |   -2.08 3175 |   -8.31 2297 |  Winthrop
2253  Junior Sileu              =  -0.75       72  |   -0.76 2512 |   +0.01 1616 |  -16.10 2787 |  Nicholls
2254  Dhani Miller              =  -0.75      140  |   -0.92 2658 |   +0.16 1422 |   -8.23 2285 |  Kent St.
2255  Alec Anigbata             =  -0.75      167  |   -1.31 2946 |   +0.56  929 |   -0.53 1623 |  Utah
2256  Jaylen Curry              =  -0.76      190  |   -0.70 2427 |   -0.06 1712 |   +6.94  990 |  Virginia Tech
2257  Clem Edomwonyin           =  -0.76      105  |   -0.33 2025 |   -0.43 2182 |   -7.18 2192 |  Drexel
2258  Matthew Zobrist           =  -0.76       84  |   -0.19 1871 |   -0.57 2343 |   -5.83 2080 |  Belmont
2259  Jalin Holland             =  -0.76      163  |   -0.95 2685 |   +0.19 1383 |   -2.44 1809 |  Colorado
2260  Mason Abittan             =  -0.76      184  |   +0.82  760 |   -1.58 3066 |  -13.62 2648 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Cameron Hiatt             =  -0.76      147  |   +0.09 1534 |   -0.86 2630 |   -6.13 2108 |  Dartmouth
2262  Brock Felder              =  -0.76       73  |   +0.94  657 |   -1.70 3113 |  -16.18 2793 |  Weber St.
2263  Chad Moodie               =  -0.76      185  |   -0.22 1909 |   -0.54 2314 |   -2.99 1857 |  App State
2264  Cameron Ward              =  -0.76      136  |   -0.09 1742 |   -0.67 2443 |   +5.62 1090 |  Michigan St.
2265  Jaiun Simon               =  -0.76       80  |   -0.70 2428 |   -0.07 1730 |   -1.45 1711 |  Dayton
2266  Gasper Skorjanc           =  -0.76      194  |   -1.77 3115 |   +1.00  493 |   -9.50 2395 |  East Texas A&M
2267  Tyrese Lacey              =  -0.76      117  |   +0.13 1494 |   -0.90 2655 |   -7.76 2246 |  Little Rock
2268  Roger Fabrega Urpina      =  -0.76      224  |   +0.51 1049 |   -1.27 2943 |   -2.67 1832 |  Fresno St.
2269  Ryder Bradley             =  -0.77      201  |   -0.17 1851 |   -0.59 2359 |  -19.26 2929 |  Oakland
2270  Gregory Lawson            =  -0.77       62  |   -0.57 2294 |   -0.20 1910 |   -6.45 2132 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Liam Koelsch              =  -0.77      111  |   +0.04 1593 |   -0.81 2592 |   -9.55 2398 |  Northeastern
2272  Treysen Eaglestaff        =  -0.77      141  |   +0.44 1117 |   -1.22 2903 |   -6.45 2131 |  UC San Diego
2273  Marcus Whitlock           =  -0.77      136  |   +0.39 1194 |   -1.16 2870 |   -3.82 1927 |  Middle Tenn.
2274  Markus Pastorcic-Straun   =  -0.77      116  |   +0.19 1433 |   -0.96 2729 |   -5.11 2025 |  IU Indy
2275  Cam Gillus                =  -0.77      240  |   -1.38 2984 |   +0.61  862 |   -2.99 1858 |  Howard
2276  Zack Parks                =  -0.77      188  |   -0.47 2196 |   -0.31 2054 |   -3.47 1893 |  North Dakota
2277  Jack Whitbourn            =  -0.78      166  |   -0.03 1681 |   -0.75 2532 |   -0.76 1650 |  Fordham
2278  Duor Duor                 =  -0.78      127  |   -0.94 2673 |   +0.16 1428 |  -11.65 2536 |  N.C. Central
2279  Max Garcia-Plata          =  -0.78       95  |   -0.62 2352 |   -0.16 1852 |  -18.06 2876 |  UIW
2280  Julius Clark              =  -0.78       66  |   -1.00 2724 |   +0.22 1353 |  -14.23 2686 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Abdou Yadd                =  -0.78       69  |   +0.23 1393 |   -1.01 2768 |  -11.92 2554 |  Sacred Heart
2282  Qadir Martin              =  -0.78       98  |   -0.27 1956 |   -0.51 2288 |   -4.43 1967 |  Fairfield
2283  Carson Johnson            =  -0.79      204  |   -1.17 2851 |   +0.38 1142 |  -11.56 2527 |  Denver
2284  Dom Aekins                =  -0.79      194  |   -0.83 2586 |   +0.04 1580 |   -8.44 2306 |  Youngstown St.
2285  Carlos Varela             =  -0.79      171  |   -0.44 2169 |   -0.34 2098 |  -13.11 2618 |  UMBC
2286  Owen Mackay               =  -0.79      184  |   -0.36 2069 |   -0.43 2184 |  -16.66 2815 |  Utah Tech
2287  Sasha Savkov              =  -0.79      176  |   -0.41 2132 |   -0.37 2126 |   -1.21 1690 |  UT Martin
2288  Jayden Williams           =  -0.79      170  |   -0.05 1710 |   -0.74 2517 |   -4.11 1942 |  Ga. Southern
2289  Aleksander Pachucki       =  -0.79      306  |   +0.02 1625 |   -0.81 2595 |  -12.98 2611 |  Bucknell
2290  Ahmad Torrence            =  -0.79       64  |   -0.80 2561 |   +0.01 1623 |  -19.35 2934 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Uchenna Amene             =  -0.80       63  |   -0.67 2387 |   -0.14 1830 |  -10.26 2449 |  Central Mich.
2292  Amar Amkou                =  -0.80      104  |   -1.29 2933 |   +0.49 1002 |   -7.21 2196 |  North Texas
2293  Dusan Eric                =  -0.80       77  |   -0.84 2598 |   +0.04 1585 |  -10.76 2482 |  Manhattan
2294  Steven Solano             =  -0.80       63  |   -0.51 2239 |   -0.29 2033 |  -17.09 2839 |  Delaware
2295  Mason Blackwood           =  -0.81       77  |   -0.48 2208 |   -0.32 2075 |   -3.05 1865 |  St. Bonaventure
2296  EESHER.SINGH.SARAI        =  -0.81       99  |   +0.44 1119 |   -1.25 2924 |  -15.23 2745 |  Winthrop
2297  Davis Molnar              =  -0.81       70  |   -1.69 3094 |   +0.88  604 |   -2.34 1794 |  Furman
2298  Ace Talbert               =  -0.81      142  |   -0.74 2485 |   -0.07 1746 |  -14.07 2678 |  Gardner-Webb
2299  Christian Jones           =  -0.81      109  |   -0.33 2032 |   -0.48 2237 |  -11.46 2516 |  Long Beach St.
2300  Isaac Ondekane            =  -0.81      141  |   +0.20 1424 |   -1.01 2776 |  -12.58 2587 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Jack Medalie              =  -0.81       84  |   -0.37 2080 |   -0.44 2203 |  -16.73 2823 |  Stonehill
2302  Novak Manojlovic          =  -0.81      118  |   -0.57 2296 |   -0.24 1968 |   -9.81 2416 |  Manhattan
2303  Jacob Daniels             =  -0.81      211  |   +0.18 1451 |   -0.99 2756 |   -6.71 2155 |  Wofford
2304  Shay Stephens             =  -0.82      167  |   -0.46 2191 |   -0.35 2108 |   -7.14 2188 |  Western Ill.
2305  Tate Laczkowski           =  -0.82      164  |   -0.52 2247 |   -0.30 2042 |   -7.78 2249 |  Army West Point
2306  Mathok Majok              =  -0.82       99  |   -0.13 1797 |   -0.69 2467 |   -8.90 2345 |  Charleston So.
2307  Samson Reilly             =  -0.82      154  |   +1.21  480 |   -2.03 3169 |   -7.38 2214 |  Sacred Heart
2308  Will Davies               =  -0.82      270  |   +0.74  838 |   -1.57 3063 |   -3.45 1890 |  Vermont
2309  Mateo Esmeraldo           =  -0.83      292  |   +0.27 1335 |   -1.10 2838 |  -10.65 2476 |  Lipscomb
2310  Cristian Sanon            =  -0.83      168  |   -0.73 2481 |   -0.09 1765 |  -11.48 2519 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Corey Caulker             =  -0.83      169  |   -0.24 1921 |   -0.59 2358 |   -0.71 1643 |  FIU
2312  Gage Howard               =  -0.83      105  |   -0.81 2573 |   -0.02 1653 |  -11.81 2548 |  Loyola Maryland
2313  Isaiah Brown              =  -0.83       79  |   +0.17 1466 |   -1.00 2764 |  -17.25 2846 |  North Florida
2314  Jalyke Gaines-Wyatt       =  -0.84      297  |   -0.01 1655 |   -0.83 2609 |   -5.04 2016 |  Southern Miss.
2315  Trevor Best               =  -0.84      198  |   -0.84 2597 |   +0.01 1627 |   +0.41 1534 |  East Carolina
2316  Steven Reynolds III       =  -0.84      117  |   -0.73 2472 |   -0.10 1787 |   -8.56 2320 |  California Baptist
2317  Derek Edmond              =  -0.84      223  |   -0.77 2518 |   -0.07 1747 |   -7.89 2257 |  USC Upstate
2318  Etienne Strothers         =  -0.85      157  |   -0.83 2583 |   -0.02 1664 |  -13.48 2639 |  Hampton
2319  Mason Santiago            =  -0.85       60  |   -1.13 2826 |   +0.28 1279 |  -19.15 2924 |  Saint Peter's
2320  Jalen StClair             =  -0.85       87  |   -0.37 2081 |   -0.48 2241 |  -10.77 2483 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Mooda Gittens             =  -0.85       70  |   +0.80  793 |   -1.65 3093 |  -12.92 2606 |  Sacred Heart
2322  EJ Mosley                 =  -0.85      162  |   -0.15 1817 |   -0.71 2492 |   -3.10 1869 |  Purdue Fort Wayne
2323  Brandon Stores Jr.        =  -0.85      214  |   -0.64 2367 |   -0.21 1928 |  -12.94 2607 |  NJIT
2324  Gio Sanford               =  -0.86      108  |   -0.58 2298 |   -0.28 2017 |  -14.56 2708 |  Southeastern La.
2325  Ore Odutayo               =  -0.86      224  |   -0.52 2242 |   -0.34 2095 |   -4.66 1982 |  Iona
2326  Julius King, Jr.          =  -0.86       59  |   +0.00 1644 |   -0.86 2632 |  -12.01 2559 |  West Florida
2327  Kyle Marshall             =  -0.86      116  |   -0.73 2456 |   -0.13 1827 |  -15.40 2754 |  Bucknell
2328  Jaylan Ouwinga            =  -0.86      220  |   -1.15 2837 |   +0.29 1270 |   -4.37 1962 |  Toledo
2329  Ryan Tolliver             =  -0.86      104  |   -0.70 2426 |   -0.16 1858 |  -16.24 2797 |  Northern Ky.
2330  Ben Ndour                 =  -0.86      156  |   -1.37 2976 |   +0.50  993 |  -19.74 2946 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Lionel Larvadain          =  -0.87      102  |   -1.26 2912 |   +0.39 1127 |  -23.89 3069 |  Southern U.
2332  Chris Walker              =  -0.87      165  |   -0.91 2655 |   +0.05 1573 |  -16.65 2814 |  Norfolk St.
2333  Max Iversen               =  -0.87      269  |   +0.57  991 |   -1.44 3014 |   -7.68 2242 |  North Dakota St.
2334  AJ Dixon                  =  -0.87       62  |   -0.60 2331 |   -0.27 2004 |   -9.75 2410 |  Utah Valley
2335  Samuele Miccoli           =  -0.87      240  |   -0.67 2390 |   -0.21 1921 |   -8.69 2327 |  Niagara
2336  Keyon Kensie Jr.          =  -0.88       67  |   +0.07 1565 |   -0.95 2704 |   -7.47 2229 |  Nevada
2337  McCaden Adams             =  -0.88      203  |   +0.14 1491 |   -1.01 2777 |   -9.56 2400 |  Long Beach St.
2338  Colby Garland             =  -0.88      187  |   -1.01 2735 |   +0.13 1450 |   +3.04 1292 |  Georgia Tech
2339  Jarron Talley             =  -0.88       60  |   -0.56 2285 |   -0.32 2074 |  -21.24 2990 |  North Ala.
2340  Lureon Walker             =  -0.88       66  |   -0.66 2383 |   -0.22 1940 |  -18.85 2910 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Justin Payne              =  -0.88       84  |   -0.53 2254 |   -0.36 2115 |  -17.68 2864 |  Morehead St.
2342  Alex Kazanecki            =  -0.88       67  |   -0.24 1926 |   -0.64 2415 |  -14.29 2689 |  Delaware
2343  DJ Hubbard                =  -0.89      220  |   -1.00 2720 |   +0.11 1479 |   -4.23 1950 |  Charleston So.
2344  Donovan Oday              =  -0.89      234  |   +0.73  849 |   -1.62 3078 |   -6.95 2176 |  Troy
2345  Alfredo Addesa            =  -0.89       77  |   -0.46 2180 |   -0.43 2190 |  -10.64 2475 |  Lehigh
2346  Jael Martin               =  -0.89      129  |   -0.07 1729 |   -0.81 2591 |   -8.24 2287 |  CSUN
2347  Azmar Abdullah            =  -0.89      208  |   -0.78 2532 |   -0.11 1793 |   -0.75 1648 |  Boston U.
2348  Rajan Roberts             =  -0.89      116  |   +0.00 1645 |   -0.89 2650 |   -1.17 1687 |  Valparaiso
2349  Colby Duggan              =  -0.89      147  |   -1.03 2749 |   +0.14 1448 |   +5.98 1061 |  Boston College
2350  Akbar Waheed III          =  -0.89       70  |   -1.09 2802 |   +0.20 1373 |   -1.74 1739 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Christian Henry           =  -0.89      113  |   -0.73 2460 |   -0.17 1860 |  -10.27 2450 |  Kent St.
2352  Jovani Ruff               =  -0.89       95  |   -1.28 2928 |   +0.39 1135 |   -0.85 1659 |  California
2353  Caleb Walker              =  -0.90      231  |   +0.43 1144 |   -1.32 2963 |   -4.86 2003 |  Air Force
2354  Ante Beljan               =  -0.90       70  |   -0.19 1872 |   -0.71 2494 |   -9.86 2421 |  UNC Greensboro
2355  Ty-Laur Johnson           =  -0.90      141  |   -0.72 2451 |   -0.18 1885 |  -17.50 2860 |  Tennessee St.
2356  Abdou Khadre Kébé         =  -0.90      225  |   -0.39 2105 |   -0.51 2280 |   -9.24 2372 |  Mount St. Mary's
2357  Deke Thompson             =  -0.90      183  |   -1.18 2862 |   +0.28 1281 |  -11.58 2530 |  Omaha
2358  Miikka Muurinen           =  -0.91      129  |   -0.42 2145 |   -0.48 2245 |   +4.59 1177 |  Arkansas
2359  Jackson Ball              =  -0.91       62  |   +0.04 1595 |   -0.95 2712 |   -3.53 1900 |  Wisconsin
2360  Ian Smikle                =  -0.91      104  |   +0.20 1428 |   -1.10 2839 |  -10.52 2468 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Stevie Elam               =  -0.91      126  |   -0.00 1653 |   -0.90 2665 |   +0.70 1503 |  Miami (OH)
2362  SAM.SIMMONS               =  -0.91       81  |   +0.25 1361 |   -1.16 2866 |   -7.42 2219 |  Richmond
2363  Trevor Manhertz           =  -0.91       98  |   +0.06 1576 |   -0.97 2732 |   +5.89 1071 |  Indiana
2364  Matt Mbole                =  -0.91       74  |   -0.90 2648 |   -0.01 1638 |   -4.34 1959 |  UAB
2365  Trey Moss                 =  -0.91      140  |   -0.21 1895 |   -0.70 2487 |   -6.81 2162 |  La Salle
2366  Rickey Ballard            =  -0.91      178  |   +0.71  867 |   -1.62 3080 |  -12.83 2599 |  Queens (NC)
2367  All Wright                =  -0.91      243  |   +0.02 1630 |   -0.93 2692 |   +1.25 1460 |  LMU (CA)
2368  Kellen Hampton            =  -0.91       80  |   -0.41 2130 |   -0.50 2272 |   -7.38 2215 |  Hawaii
2369  Hugo Tidare               =  -0.91      203  |   +0.17 1467 |   -1.08 2824 |  -11.56 2528 |  Lipscomb
2370  Samuel Obenjo             =  -0.91      159  |   -1.26 2916 |   +0.35 1177 |  -15.89 2778 |  Robert Morris


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Darius Kane               =  -0.92      155  |   -0.06 1722 |   -0.85 2628 |  -13.52 2641 |  N.C. Central
2372  Leopold Levillain         =  -0.92       67  |   -0.85 2605 |   -0.07 1736 |  -13.26 2628 |  New Mexico St.
2373  Justin Menard             =  -0.92      181  |   +0.28 1330 |   -1.20 2897 |   -3.47 1892 |  Colorado St.
2374  Bryson Wilson             =  -0.92       94  |   -1.23 2893 |   +0.31 1240 |  -15.47 2757 |  Saint Peter's
2375  Doyel Cockrill III        =  -0.92      203  |   -0.59 2320 |   -0.33 2082 |  -10.02 2432 |  Nicholls
2376  Xander Alarie             =  -0.92      109  |   -1.81 3132 |   +0.89  598 |   -4.82 1996 |  Bradley
2377  Jahki Howard              =  -0.93      138  |   +0.62  951 |   -1.54 3050 |   -8.93 2352 |  LIU
2378  Jeremy Nyakundi           =  -0.93       67  |   -0.41 2124 |   -0.52 2292 |  -31.13 3181 |  Ark.-Pine Bluff
2379  Lohan Stephane Djiya      =  -0.93      104  |   -0.93 2671 |   +0.00 1628 |  -17.64 2863 |  Chicago St.
2380  Maksim Brnovic            =  -0.93       88  |   +0.32 1285 |   -1.25 2919 |   -0.30 1594 |  Arizona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Dylan Rowe                =  -0.93       91  |   -0.04 1699 |   -0.89 2652 |   -5.12 2027 |  Missouri St.
2382  Jaden Zimmerman           =  -0.93       98  |   +0.24 1383 |   -1.17 2872 |   +4.78 1158 |  Grand Canyon
2383  Elijah Hayeems            =  -0.93       84  |   -1.30 2936 |   +0.37 1157 |   -6.35 2123 |  Bryant
2384  Xavier Shegog             =  -0.93       67  |   -1.32 2949 |   +0.38 1137 |  -20.56 2967 |  West Ga.
2385  Mason Nicholson           =  -0.93       97  |   +0.10 1527 |   -1.03 2789 |   -4.36 1960 |  Georgia St.
2386  Kyle Grill                =  -0.93      124  |   -1.01 2729 |   +0.07 1533 |   -4.91 2007 |  Bradley
2387  Mason Watkins             =  -0.94      200  |   -1.58 3068 |   +0.64  820 |  -11.39 2511 |  North Florida
2388  Jaiden Haynes             =  -0.94      227  |   -0.81 2568 |   -0.13 1823 |   -8.73 2329 |  Youngstown St.
2389  Cheick Sylla              =  -0.94       70  |   -0.39 2097 |   -0.55 2326 |   -4.58 1978 |  Massachusetts
2390  Dalen Davis               =  -0.94      120  |   -0.76 2509 |   -0.18 1883 |   -5.33 2042 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Duce Paschal              =  -0.94       91  |   -0.78 2537 |   -0.16 1856 |   -9.19 2368 |  Indiana St.
2392  Arop Arop                 =  -0.94       62  |   -0.23 1915 |   -0.71 2502 |  -16.79 2826 |  Nicholls
2393  Jayden Hastings           =  -0.94       61  |   -0.29 1978 |   -0.65 2424 |   -5.38 2049 |  Cincinnati
2394  Connor Sevilla            =  -0.95      140  |   -1.21 2884 |   +0.26 1300 |   +0.54 1517 |  UC Davis
2395  Antonio Shannon           =  -0.95      154  |   +0.00 1648 |   -0.95 2711 |   -8.74 2331 |  Grambling
2396  Thiago Sucatzky           =  -0.95      165  |   -0.08 1738 |   -0.87 2636 |  -19.75 2947 |  Stetson
2397  Nicholas Errica           =  -0.95       72  |   -0.61 2340 |   -0.34 2094 |  -11.59 2533 |  Charleston So.
2398  Chase DeGraffenried       =  -0.95      117  |   -0.66 2382 |   -0.29 2039 |  -14.84 2726 |  Southern Utah
2399  Kam Martin                =  -0.96      157  |   -0.67 2388 |   -0.29 2030 |  -12.76 2594 |  Denver
2400  Nasir Mann                =  -0.96      280  |   +1.85  184 |   -2.81 3224 |  -11.80 2547 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Josh Ibukunoluwa          =  -0.96       77  |   -1.34 2965 |   +0.38 1146 |   -9.59 2403 |  Bradley
2402  Max Gaspa                 =  -0.96      164  |   -1.00 2725 |   +0.04 1584 |   -4.90 2006 |  Bradley
2403  Justin Moore              =  -0.96      198  |   -1.01 2736 |   +0.05 1555 |   -7.46 2227 |  Hofstra
2404  Aaron Bliss               =  -0.96       89  |   +0.10 1525 |   -1.06 2810 |  -20.58 2969 |  Utah Tech
2405  Alex Bruskotter           =  -0.97      118  |   -0.84 2599 |   -0.12 1808 |  -15.66 2768 |  Cleveland St.
2406  AJ Rodriguez              =  -0.97      115  |   -0.85 2607 |   -0.12 1801 |  -23.01 3047 |  Wagner
2407  Cameron Elwer             =  -0.97      134  |   +0.27 1341 |   -1.23 2915 |   +1.36 1451 |  Furman
2408  Abdoulaye Fall            =  -0.97      172  |   -1.54 3050 |   +0.57  907 |   -5.80 2077 |  UAlbany
2409  Hunter Te Ratana          =  -0.97      142  |   -1.17 2854 |   +0.20 1374 |  -15.21 2744 |  Mercyhurst
2410  Heri Bukinga              =  -0.97       63  |   -0.73 2458 |   -0.24 1971 |  -18.99 2919 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Josh Smith                =  -0.97      120  |   -0.47 2197 |   -0.50 2270 |   -2.43 1805 |  Duquesne
2412  Vukasin Todorovic         =  -0.97       70  |   -0.92 2659 |   -0.05 1705 |  -15.41 2755 |  Niagara
2413  Pedro Santos              =  -0.97      104  |   -0.78 2526 |   -0.20 1911 |   -8.45 2307 |  UAlbany
2414  Logan Rodriguez           =  -0.97       61  |   -1.70 3095 |   +0.72  748 |  -15.54 2761 |  Marist
2415  Rashund Washington Jr     =  -0.97      190  |   -0.51 2230 |   -0.47 2230 |   +0.41 1533 |  UIC
2416  Makhi Myles               =  -0.98       99  |   +0.54 1017 |   -1.52 3037 |  -20.91 2980 |  Stetson
2417  Elijah Kelly              =  -0.98      126  |   -1.30 2939 |   +0.32 1228 |   -6.77 2160 |  Longwood
2418  Alec Squires              =  -0.99      133  |   -0.65 2376 |   -0.34 2088 |   -3.22 1873 |  South Dakota St.
2419  Owen Larson               =  -0.99      262  |   -0.94 2674 |   -0.05 1700 |   -1.42 1708 |  Drake
2420  Jaylen Jones              =  -0.99      162  |   +0.31 1292 |   -1.30 2955 |  -14.39 2692 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Nasir Whitlock            =  -0.99      169  |   -0.50 2219 |   -0.49 2262 |   +3.99 1230 |  Georgia Tech
2422  Thomas Ndong              =  -0.99       86  |   -0.56 2281 |   -0.44 2197 |   +2.96 1304 |  Saint Mary's (CA)
2423  Josh Akpovwa              =  -0.99       79  |   -1.27 2920 |   +0.28 1285 |  -25.24 3103 |  Texas Southern
2424  Abijah Franklin           =  -1.00      167  |   -0.40 2117 |   -0.59 2360 |   +1.64 1425 |  Furman
2425  Jeremiah Kwarteng         =  -1.00      162  |   -1.05 2766 |   +0.05 1569 |   -7.88 2254 |  Morgan St.
2426  TJ Coulter                =  -1.00       87  |   -0.32 2015 |   -0.68 2449 |   -1.31 1700 |  Nevada
2427  Ebo Wilson                =  -1.00       69  |   -0.78 2535 |   -0.22 1939 |  -23.02 3048 |  Jackson St.
2428  Nick Petronio             =  -1.00      197  |   -0.45 2172 |   -0.56 2330 |   -8.35 2302 |  Delaware
2429  Ozgur Cengiz              =  -1.01      111  |   -0.61 2334 |   -0.40 2156 |   -5.41 2051 |  Stony Brook
2430  Kaidon Rayfield           =  -1.01      122  |   -1.02 2745 |   +0.01 1622 |  -14.47 2698 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Jayden Thomas             =  -1.01      121  |   +0.65  916 |   -1.66 3101 |  -17.83 2872 |  UIW
2432  Quaran McPherson          =  -1.01      156  |   -0.55 2279 |   -0.46 2219 |  -15.13 2740 |  ULM
2433  Colin Smith               =  -1.01      102  |   -1.46 3019 |   +0.45 1061 |   -4.71 1986 |  Northwestern
2434  Nathan Kirk               =  -1.01       83  |   -0.18 1860 |   -0.84 2613 |   -8.72 2328 |  Iona
2435  Grant Chamberlain         =  -1.02       74  |   +0.01 1636 |   -1.02 2780 |  -24.69 3087 |  ULM
2436  Robbie Long III           =  -1.02      126  |   -0.90 2650 |   -0.11 1798 |  -11.39 2512 |  Loyola Maryland
2437  DeVontes Cobbs            =  -1.02       80  |   -0.12 1779 |   -0.90 2662 |   -7.45 2225 |  Alabama A&M
2438  Sherman Weatherspoon IV   =  -1.02       73  |   -0.51 2229 |   -0.51 2286 |   -7.29 2205 |  Utah Valley
2439  Davis Bynum               =  -1.02      113  |   -0.60 2322 |   -0.42 2178 |  -22.40 3027 |  Prairie View
2440  KJ Garris Jr              =  -1.02      217  |   -0.60 2330 |   -0.41 2170 |  -14.54 2703 |  Robert Morris


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Lance Carr                =  -1.02      183  |   -0.96 2691 |   -0.06 1722 |  -18.29 2884 |  ULM
2442  Clayton Mpiana            =  -1.02       94  |   -0.05 1712 |   -0.97 2734 |  -18.21 2881 |  Montana
2443  Jordan Wright             =  -1.02       59  |   -1.12 2818 |   +0.10 1490 |   -8.03 2269 |  Eastern Mich.
2444  Randall Pettus II         =  -1.02      206  |   -0.34 2043 |   -0.68 2453 |   -9.16 2365 |  Elon
2445  Gavin Lowe                =  -1.02      198  |   -0.09 1740 |   -0.94 2699 |  -15.03 2733 |  Weber St.
2446  Jean Paul Ndong           =  -1.03      107  |   -1.03 2753 |   +0.00 1629 |  -15.29 2750 |  UMBC
2447  Tameron Ferguson          =  -1.03      239  |   -0.23 1920 |   -0.79 2574 |   +2.31 1364 |  Arkansas St.
2448  Ky Pernell                =  -1.03       81  |   +0.12 1498 |   -1.15 2862 |   +5.19 1126 |  Texas St.
2449  Leo Beath                 =  -1.03      180  |   +0.04 1600 |   -1.07 2815 |   -5.33 2045 |  UC San Diego
2450  Elijah Perkins            =  -1.03       80  |   -1.52 3046 |   +0.49 1005 |  -16.69 2819 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Sebastian Hartmann        =  -1.03      166  |   -0.40 2114 |   -0.63 2403 |   -4.56 1976 |  Kansas City
2452  Noah Collier              =  -1.03      166  |   +0.18 1443 |   -1.21 2902 |   -5.01 2014 |  La Salle
2453  Fidel Rotta               =  -1.03      182  |   -0.33 2031 |   -0.70 2484 |  -10.57 2469 |  Niagara
2454  Robert Hinton             =  -1.03      215  |   +0.25 1359 |   -1.28 2947 |   -7.77 2248 |  Harvard
2455  Bobby Montgomery Jr.      =  -1.04      184  |   -1.24 2903 |   +0.21 1362 |   -6.54 2139 |  Binghamton
2456  Carmelo Adkins            =  -1.04      245  |   -0.65 2370 |   -0.39 2146 |   -3.77 1924 |  Rice
2457  Alessio Calamita          =  -1.04       97  |   -0.73 2466 |   -0.31 2060 |   -9.87 2423 |  Indiana St.
2458  Jerquarius Stanback       =  -1.04       60  |   -1.39 2987 |   +0.35 1175 |   -5.63 2068 |  Boise St.
2459  Antoine Shannon           =  -1.04       90  |   -0.75 2495 |   -0.29 2040 |  -12.96 2609 |  Grambling
2460  Redd Thompson Jr.         =  -1.05      230  |   -0.12 1780 |   -0.93 2685 |   -9.20 2370 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Bowyn Beatty              =  -1.05       80  |   -0.67 2397 |   -0.38 2128 |  -12.98 2612 |  La Salle
2462  Javion Guy-King           =  -1.05       86  |   -1.12 2816 |   +0.07 1538 |  -10.67 2477 |  Ball St.
2463  Cameron Wallace           =  -1.05      188  |   -0.15 1819 |   -0.90 2664 |   -6.02 2096 |  Southern Miss.
2464  Bryson Cokley             =  -1.05      188  |   +0.18 1446 |   -1.24 2916 |   -8.85 2337 |  Elon
2465  William Kassi             =  -1.06      101  |   +0.63  939 |   -1.69 3109 |  -23.12 3051 |  Oakland
2466  Kole Hanson               =  -1.06      165  |   -1.01 2730 |   -0.05 1703 |  -10.89 2493 |  Holy Cross
2467  Ricky Liburd              =  -1.06      136  |   +0.08 1555 |   -1.14 2856 |   -3.64 1909 |  Michigan
2468  Isaiah Dorceus            =  -1.06       92  |   -1.15 2845 |   +0.09 1498 |  -18.28 2883 |  Milwaukee
2469  Erik Taylor               =  -1.06      114  |   -0.18 1861 |   -0.88 2647 |  -13.57 2646 |  Presbyterian
2470  Tyler Jones               =  -1.06      280  |   -1.67 3088 |   +0.61  865 |   -3.86 1930 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  BB.WASHINGTON             =  -1.06       85  |   +0.38 1205 |   -1.44 3015 |   -9.57 2401 |  FGCU
2472  Grant Gondrezick II       =  -1.06       68  |   -0.14 1812 |   -0.92 2680 |  -14.56 2705 |  Jacksonville St.
2473  Josh Dixon                =  -1.07      142  |   +1.17  496 |   -2.24 3194 |   -5.97 2089 |  Ga. Southern
2474  Chris Komin               =  -1.07      210  |   +0.49 1072 |   -1.56 3057 |  -12.43 2579 |  Northern Ariz.
2475  Daivion Traylor           =  -1.07      169  |   -0.06 1714 |   -1.01 2774 |   -9.19 2369 |  Western Ill.
2476  Seth Hubbard              =  -1.07      186  |   -0.50 2217 |   -0.57 2345 |  -13.97 2672 |  Hampton
2477  Isaiah Rogers             =  -1.07      120  |   -0.80 2562 |   -0.27 2001 |   +2.99 1300 |  Stanford
2478  DJ Daniel                 =  -1.07       91  |   -0.51 2233 |   -0.56 2337 |  -14.96 2728 |  Gardner-Webb
2479  Will Harper III           =  -1.07       62  |   -1.21 2888 |   +0.14 1443 |   -8.98 2353 |  Richmond
2480  Yaniel Rivera             =  -1.07      149  |   -0.73 2463 |   -0.34 2099 |   -9.42 2384 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Daniel Ntambwe            =  -1.07      104  |   -0.68 2407 |   -0.39 2147 |  -23.35 3056 |  Eastern Ill.
2482  Adrian Petkovic           =  -1.07       71  |   -1.17 2860 |   +0.10 1491 |   -8.99 2355 |  Drexel
2483  Mohamed Diakite           =  -1.07      221  |   +0.08 1556 |   -1.15 2863 |  -10.32 2451 |  East Texas A&M
2484  EJ Ryans                  =  -1.08      210  |   +0.46 1107 |   -1.53 3043 |   -2.57 1822 |  South Dakota St.
2485  Izaiah Day                =  -1.08      101  |   +0.49 1081 |   -1.56 3060 |  -16.85 2831 |  Morehead St.
2486  Ismail Habib              =  -1.08      204  |   -0.44 2165 |   -0.63 2407 |  -13.54 2644 |  UIW
2487  Taj Glover                =  -1.08       69  |   -0.84 2594 |   -0.24 1961 |  -15.03 2734 |  Sacramento St.
2488  Christian Matos           =  -1.08      115  |   +0.03 1619 |   -1.11 2842 |   -4.87 2004 |  Chattanooga
2489  Lukas Bojovic             =  -1.08       69  |   -1.67 3087 |   +0.58  890 |   -1.15 1685 |  Wake Forest
2490  Lucas Lueth               =  -1.09      237  |   -0.48 2202 |   -0.61 2376 |   -3.68 1916 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Isaiah Alexander          =  -1.09      178  |   -0.50 2218 |   -0.59 2356 |   -6.57 2143 |  West Florida
2492  Iverson King              =  -1.09      113  |   +0.25 1358 |   -1.34 2967 |  -12.58 2586 |  Presbyterian
2493  Che Brogan                =  -1.09       60  |   -0.50 2224 |   -0.59 2357 |  -10.71 2479 |  Ohio
2494  Declan Ryan               =  -1.09       64  |   -0.90 2649 |   -0.19 1896 |  -15.01 2732 |  Holy Cross
2495  Dayan Nessah              =  -1.09      172  |   -1.02 2744 |   -0.07 1745 |   -2.07 1769 |  Loyola Chicago
2496  Caleb Middleton           =  -1.09      101  |   -0.10 1749 |   -1.00 2758 |  -13.76 2661 |  Coastal Carolina
2497  K'Jei Parker              =  -1.09      102  |   -1.50 3037 |   +0.41 1097 |  -10.06 2435 |  Ball St.
2498  Jalen Haynes              =  -1.10       89  |   -1.12 2814 |   +0.02 1607 |   -5.89 2082 |  Dayton
2499  Alex Doyle                =  -1.10      132  |   -0.36 2070 |   -0.74 2515 |  -20.96 2983 |  Stetson
2500  Peyton White              =  -1.10      155  |   -0.25 1939 |   -0.85 2627 |   +0.08 1563 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Terry Coner Jr.           =  -1.10      220  |   -0.31 1997 |   -0.80 2579 |   -6.22 2115 |  California Baptist
2502  Marcus Wilson             =  -1.10      123  |   -0.73 2462 |   -0.37 2125 |  -10.70 2478 |  Sacramento St.
2503  Christian Winborne        =  -1.10      154  |   -0.32 2018 |   -0.78 2555 |   -9.83 2418 |  Nicholls
2504  Travis Perry              =  -1.11       95  |   -0.65 2369 |   -0.46 2225 |   -3.71 1919 |  Dayton
2505  Kevin de Kovachich        =  -1.11       73  |   -0.95 2687 |   -0.15 1847 |   -8.74 2330 |  Middle Tenn.
2506  TJ.COPE                   =  -1.11      146  |   -0.55 2277 |   -0.56 2331 |   -8.09 2275 |  Tarleton St.
2507  Jacob Hudson              =  -1.11       76  |   -1.36 2975 |   +0.25 1315 |  -28.60 3158 |  Gardner-Webb
2508  Tycen McDaniels           =  -1.11      130  |   -0.83 2587 |   -0.28 2016 |   -2.47 1813 |  UT Arlington
2509  Dylan Sanders             =  -1.11      141  |   -0.14 1807 |   -0.97 2741 |  -16.94 2832 |  Southern Utah
2510  Aidan Able                =  -1.11      231  |   -0.86 2617 |   -0.25 1981 |  -13.85 2666 |  UMBC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Jasteven Walker           =  -1.12       62  |   -0.46 2179 |   -0.66 2432 |  -22.33 3025 |  Alabama St.
2512  Ousmane Ndour             =  -1.12      132  |   -0.42 2139 |   -0.70 2482 |   -6.70 2154 |  North Texas
2513  Noah Pagotto              =  -1.12      213  |   -0.42 2142 |   -0.70 2479 |  -10.87 2492 |  Northern Ky.
2514  Davee Flowers             =  -1.12      132  |   -0.20 1885 |   -0.92 2678 |  -12.78 2596 |  Western Ill.
2515  Kai McGrew                =  -1.12       58  |   -0.73 2457 |   -0.39 2148 |  -16.46 2805 |  Ball St.
2516  Yohandry Ortiz            =  -1.12       80  |   -0.32 2017 |   -0.80 2582 |  -18.07 2877 |  LSU New Orleans
2517  Josiah Dotzler            =  -1.12      213  |   +0.00 1641 |   -1.13 2851 |   -3.55 1905 |  South Dakota
2518  JJ Chaikovsky             =  -1.12       79  |   -1.05 2769 |   -0.07 1741 |  -14.56 2706 |  Long Beach St.
2519  Jonny Jordan Jr.          =  -1.12      177  |   -0.95 2686 |   -0.17 1873 |  -11.48 2517 |  Omaha
2520  Antoine Almuttar          =  -1.13      178  |   -0.24 1922 |   -0.89 2651 |  -12.31 2572 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Andrej Acimovic           =  -1.13      103  |   -0.43 2147 |   -0.71 2497 |   -5.44 2055 |  Missouri St.
2522  Maurice Vassel            =  -1.14       82  |   -0.80 2559 |   -0.33 2087 |  -19.41 2936 |  N.C. Central
2523  Tayeshawn Cunningham-Pemb =  -1.14      163  |   -0.46 2184 |   -0.68 2448 |   -6.63 2149 |  Quinnipiac
2524  Ahmad Henderson II        =  -1.14      136  |   -1.55 3057 |   +0.41 1098 |   -1.75 1740 |  UIC
2525  Ryan Bewley               =  -1.14      125  |   -0.73 2461 |   -0.41 2168 |  -14.37 2691 |  LIU
2526  Leo Ricketts              =  -1.14      165  |   -0.53 2253 |   -0.62 2386 |  -12.76 2595 |  Loyola Maryland
2527  Vinny Sigona              =  -1.14      132  |   -0.59 2316 |   -0.55 2325 |  -16.66 2816 |  Canisius
2528  Cameron Brown             =  -1.14       95  |   -0.38 2083 |   -0.77 2547 |  -13.37 2634 |  Little Rock
2529  Vophcy Prophete           =  -1.15      118  |   -0.52 2249 |   -0.62 2393 |  -15.55 2763 |  FDU
2530  N'famara Dabo             =  -1.15      221  |   -0.62 2350 |   -0.53 2308 |   -3.64 1911 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Isaiah Sullivan           =  -1.15      147  |   +0.25 1360 |   -1.40 3000 |   -8.76 2332 |  Delaware St.
2532  Assane Mbaye              =  -1.15       94  |   -0.98 2704 |   -0.17 1878 |  -23.49 3061 |  Florida A&M
2533  Dionjahe Thomas           =  -1.15       88  |   -0.61 2336 |   -0.55 2320 |  -16.79 2825 |  Northwestern St.
2534  Robert Davis Jr.          =  -1.15      171  |   +0.44 1129 |   -1.59 3068 |  -11.74 2543 |  Troy
2535  Felipe Patino             =  -1.15      114  |   -0.55 2278 |   -0.60 2367 |  -19.45 2937 |  Stonehill
2536  Ryan Pettis               =  -1.15       97  |   -1.04 2763 |   -0.11 1794 |  -23.35 3057 |  Wagner
2537  Jacob Hogarth             =  -1.16       93  |   -0.66 2386 |   -0.50 2269 |   -6.34 2122 |  James Madison
2538  Wyatt Triestman           =  -1.17      121  |   -1.25 2909 |   +0.09 1510 |   -8.90 2344 |  Maine
2539  Franck Emmou              =  -1.17      212  |   -0.93 2670 |   -0.24 1960 |   -3.90 1932 |  Tarleton St.
2540  Deuce Drake               =  -1.17       89  |   +0.17 1456 |   -1.34 2970 |   -9.35 2380 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Brandon Arnold            =  -1.17      102  |   -1.30 2940 |   +0.13 1453 |   -9.80 2415 |  Marist
2542  Mikkel Tyne               =  -1.17      139  |   -0.47 2193 |   -0.71 2491 |  -10.45 2463 |  Buffalo
2543  Trevion LaBeaux           =  -1.17      109  |   -0.17 1840 |   -1.01 2770 |  -10.22 2447 |  Western Ky.
2544  Vince Dawson III          =  -1.18      179  |   +0.52 1036 |   -1.70 3111 |  -14.06 2677 |  Morehead St.
2545  Ja'Corey Robinson         =  -1.18      159  |   -1.77 3116 |   +0.59  876 |   -9.89 2424 |  Radford
2546  Jacoby Hill               =  -1.18      172  |   -1.20 2877 |   +0.02 1609 |   -0.23 1590 |  Kennesaw St.
2547  Victor Yimga Moukouri     =  -1.18       85  |   -0.09 1746 |   -1.09 2832 |  -12.71 2591 |  Abilene Christian
2548  Tyler Ringgold            =  -1.19      223  |   +0.18 1449 |   -1.37 2978 |   -3.76 1923 |  Tulane
2549  JR Jacobs                 =  -1.19      201  |   -0.95 2682 |   -0.24 1974 |  -12.32 2574 |  FDU
2550  Duane Thompson            =  -1.19      213  |   -0.12 1789 |   -1.07 2820 |   -7.91 2260 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Kjay Bradley              =  -1.19      202  |   -0.69 2417 |   -0.51 2276 |   -1.80 1746 |  CSU Bakersfield
2552  Julian Greer              =  -1.20       73  |   -0.54 2268 |   -0.65 2425 |  -32.47 3193 |  Southern U.
2553  Devon Malcolm             =  -1.20      111  |   -2.64 3220 |   +1.45  248 |   -9.44 2388 |  UC Riverside
2554  Matheo Coffi              =  -1.20      232  |   -0.59 2310 |   -0.61 2385 |  -13.27 2630 |  NJIT
2555  Ras Elijah Godbolt        =  -1.20      109  |   -1.23 2894 |   +0.04 1589 |  -16.15 2791 |  FDU
2556  Stephen Osei              =  -1.20       87  |   -0.84 2601 |   -0.35 2114 |  -22.02 3015 |  Monmouth
2557  Jerry Guerrero            =  -1.20      120  |   +0.08 1554 |   -1.28 2945 |  -14.45 2696 |  Canisius
2558  Karmani Gregory           =  -1.20      202  |   -0.59 2314 |   -0.61 2382 |   -6.52 2136 |  Indiana St.
2559  Gianni Cobb               =  -1.20      171  |   -1.56 3063 |   +0.36 1162 |  -11.45 2515 |  SIUE
2560  Josiah Davis              =  -1.20      173  |   -0.90 2651 |   -0.30 2044 |   -8.32 2299 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Diego Roman               =  -1.20      203  |   -1.22 2890 |   +0.01 1618 |   -2.39 1800 |  South Alabama
2562  Dylan Godfrey             =  -1.20      202  |   +0.00 1646 |   -1.21 2898 |   -5.27 2037 |  Binghamton
2563  Collin Kuhl               =  -1.21      163  |   +0.51 1045 |   -1.72 3122 |  -20.80 2975 |  Stetson
2564  Nedas Cholevinskas        =  -1.21       71  |   -0.68 2412 |   -0.52 2295 |  -14.15 2681 |  Quinnipiac
2565  Tarris Bouie              =  -1.21       83  |   -0.39 2104 |   -0.81 2593 |   +0.43 1528 |  Alabama
2566  Jaxson Whitaker           =  -1.21      162  |   +1.20  485 |   -2.41 3211 |   -9.48 2392 |  Central Mich.
2567  Mobi Ikegwuruka           =  -1.21      116  |   -0.61 2341 |   -0.60 2369 |  -12.00 2558 |  Troy
2568  Landon Williams           =  -1.22      147  |   -0.12 1784 |   -1.10 2837 |   -7.64 2239 |  Dartmouth
2569  Lenni Kunzewitsch         =  -1.22      168  |   +1.03  590 |   -2.25 3197 |   -3.53 1901 |  South Alabama
2570  Caleb Jones               =  -1.22      212  |   +1.78  208 |   -3.00 3228 |  -14.97 2729 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Louis Bond                =  -1.22      274  |   -0.15 1822 |   -1.07 2821 |   -8.41 2305 |  Northeastern
2572  Cole Scherer              =  -1.22      182  |   -1.07 2780 |   -0.15 1848 |  -16.44 2804 |  Eastern Wash.
2573  DaJohn Craig              =  -1.23       94  |   -1.56 3064 |   +0.34 1206 |  -13.30 2631 |  Coastal Carolina
2574  Tyler Weaver              =  -1.23       78  |   -0.49 2212 |   -0.74 2521 |  -10.62 2471 |  Utah Valley
2575  Malek Archie              =  -1.23       95  |   -0.84 2600 |   -0.39 2141 |  -20.98 2984 |  Lindenwood
2576  Jayden Wright             =  -1.23      124  |   -1.04 2757 |   -0.19 1903 |  -24.78 3089 |  Eastern Ill.
2577  Clarence Payia            =  -1.24       96  |   -0.33 2023 |   -0.91 2667 |  -16.81 2827 |  Green Bay
2578  Christian Gibson          =  -1.24      182  |   +0.27 1336 |   -1.51 3036 |  -18.32 2885 |  Utah Tech
2579  Bryan Ndjonga             =  -1.24      147  |   -0.38 2085 |   -0.86 2633 |   -4.93 2010 |  Stony Brook
2580  Shia Francis              =  -1.24       70  |   +0.31 1296 |   -1.55 3052 |  -33.26 3197 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Rich Barron               =  -1.24       94  |   -0.80 2556 |   -0.44 2206 |  -13.17 2623 |  Toledo
2582  Andrej Shoshkikj          =  -1.24      152  |   -0.12 1788 |   -1.12 2849 |   +1.36 1452 |  South Fla.
2583  Roderick Williams Jr      =  -1.24      131  |   -0.52 2245 |   -0.72 2505 |   -6.96 2177 |  South Alabama
2584  Ylan Esso Essis           =  -1.24      161  |   -1.00 2718 |   -0.25 1977 |   -4.74 1989 |  UC Davis
2585  Amir Lindsey              =  -1.24      194  |   -0.70 2425 |   -0.55 2322 |   -0.64 1633 |  Fordham
2586  Kayden Fish               =  -1.25       63  |   -0.46 2187 |   -0.79 2564 |  -12.04 2560 |  Belmont
2587  Narit Chotikavanic        =  -1.25      158  |   -0.64 2368 |   -0.61 2381 |   -2.77 1841 |  SFA
2588  Caden Diggs               =  -1.25       91  |   -0.20 1877 |   -1.05 2801 |  -14.39 2693 |  Troy
2589  Jerrell Barron Jr.        =  -1.25       71  |   -0.61 2335 |   -0.64 2414 |   -8.50 2312 |  Brown
2590  Dre Kindell               =  -1.25      252  |   -0.14 1810 |   -1.11 2844 |   -2.17 1777 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Greyson Uelmen            =  -1.25      241  |   +0.41 1169 |   -1.66 3098 |   -7.25 2201 |  UNI
2592  Jozohn Price              =  -1.25       78  |   -0.42 2134 |   -0.84 2616 |  -20.91 2981 |  N.C. Central
2593  Sean Blake                =  -1.25      152  |   -1.13 2822 |   -0.13 1817 |  -11.58 2532 |  Ball St.
2594  DeAndre Williams          =  -1.26      294  |   -0.56 2282 |   -0.70 2485 |   -7.09 2183 |  Maine
2595  Mike Price                =  -1.26      236  |   +0.28 1334 |   -1.53 3044 |  -13.66 2652 |  Chicago St.
2596  Dan Civello               =  -1.26       97  |   -0.38 2095 |   -0.88 2643 |  -10.82 2487 |  Dartmouth
2597  Amir Taylor               =  -1.26      163  |   -0.97 2697 |   -0.29 2037 |   -3.45 1891 |  Kennesaw St.
2598  Alijah Curry              =  -1.26       59  |   -2.11 3178 |   +0.85  637 |  -21.42 2994 |  Jacksonville St.
2599  Camaren Sparrow           =  -1.26      189  |   -1.63 3078 |   +0.36 1161 |  -18.77 2907 |  Coppin St.
2600  Erik Oliver-Bush          =  -1.27      174  |   -2.52 3212 |   +1.25  336 |   -5.28 2038 |  New Hampshire


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Omer Suljanovic           =  -1.27       85  |   -0.34 2038 |   -0.93 2688 |   -5.82 2079 |  UC Davis
2602  Zyree Brown               =  -1.27       61  |   -0.74 2488 |   -0.53 2304 |  -13.63 2650 |  Kennesaw St.
2603  Riley Fox                 =  -1.27      266  |   -0.74 2491 |   -0.53 2303 |   -5.98 2090 |  Yale
2604  Cooper Kesler             =  -1.28      262  |   -0.48 2209 |   -0.79 2573 |   -5.93 2087 |  Lafayette
2605  Samuel Shoptaw            =  -1.28      146  |   -0.18 1862 |   -1.10 2836 |   -3.83 1929 |  South Alabama
2606  Raphel Laurent            =  -1.28      191  |   -0.63 2359 |   -0.65 2419 |  -10.25 2448 |  Central Conn. St.
2607  Baasil Saunders           =  -1.28      149  |   -2.20 3187 |   +0.92  573 |  -20.42 2963 |  Coppin St.
2608  Dennis Johnson III        =  -1.29      203  |   +0.12 1508 |   -1.41 3002 |  -10.84 2488 |  Portland St.
2609  Darnez Slater             =  -1.29      100  |   -1.84 3138 |   +0.55  940 |  -11.55 2526 |  Montana St.
2610  Lewis Walker              =  -1.29      124  |   +0.24 1382 |   -1.52 3041 |   -2.74 1837 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Justin Jones              =  -1.29      138  |   -1.21 2889 |   -0.08 1750 |  -18.74 2903 |  Norfolk St.
2612  Zion Pipkin               =  -1.29      142  |   -1.33 2961 |   +0.04 1583 |  -13.77 2662 |  Sam Houston
2613  Carey Booth               =  -1.29      239  |   +0.09 1536 |   -1.39 2992 |   -3.65 1912 |  Colorado St.
2614  Justyn Fernandez          =  -1.29      135  |   -1.24 2897 |   -0.06 1711 |   -0.63 1631 |  UAB
2615  Trey Pettigrew            =  -1.30       88  |   -1.25 2907 |   -0.04 1689 |  -12.35 2575 |  Morgan St.
2616  Amare Hereford            =  -1.30      208  |   -0.12 1785 |   -1.18 2879 |  -15.59 2766 |  Milwaukee
2617  Seifeldin Hendawy         =  -1.30      198  |   -0.70 2436 |   -0.59 2361 |   -9.39 2382 |  Winthrop
2618  Will Fowler               =  -1.30      125  |   -1.45 3014 |   +0.15 1433 |  -15.05 2735 |  Canisius
2619  Daeshun Ruffin            =  -1.30      114  |   -1.17 2859 |   -0.12 1810 |  -24.83 3091 |  Jackson St.
2620  De'Undrae Perteete        =  -1.30       92  |   -1.78 3122 |   +0.49 1010 |  -10.64 2474 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Karon Boyd                =  -1.30      237  |   -0.95 2683 |   -0.35 2107 |  -10.42 2460 |  Mercer
2622  Timo George               =  -1.30      158  |   -0.54 2266 |   -0.76 2537 |  -10.21 2445 |  Portland
2623  Yoda Oke                  =  -1.30      137  |   +0.25 1355 |   -1.56 3055 |  -14.51 2700 |  Sam Houston
2624  Kyler D'Augustino         =  -1.30       84  |   -1.02 2742 |   -0.29 2026 |   -8.87 2339 |  Ohio
2625  Dehrio McCaskill          =  -1.30      156  |   -0.40 2115 |   -0.90 2660 |  -12.68 2589 |  SIUE
2626  Cal Furnish               =  -1.30      188  |   -0.28 1971 |   -1.02 2782 |   -8.46 2309 |  Oral Roberts
2627  Kaelen Destin             =  -1.30       62  |   -0.23 1914 |   -1.08 2826 |  -20.88 2979 |  Youngstown St.
2628  Zaxton King               =  -1.31       77  |   -0.88 2632 |   -0.42 2176 |  -13.62 2649 |  Illinois St.
2629  Always Wright             =  -1.31       82  |   +0.11 1522 |   -1.41 3005 |  -15.84 2775 |  UTRGV
2630  ArDarius Grayson          =  -1.31      167  |   +0.55 1003 |   -1.86 3146 |  -17.33 2852 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Dionte Neal               =  -1.31      177  |   -0.60 2328 |   -0.71 2495 |   -9.46 2390 |  UNC Greensboro
2632  Niko Abusara              =  -1.31      120  |   -0.02 1674 |   -1.29 2952 |   -9.98 2430 |  Dartmouth
2633  Kaleb Siler               =  -1.31      129  |   -1.01 2731 |   -0.30 2051 |   -6.19 2113 |  Middle Tenn.
2634  Emil Skytta               =  -1.31      120  |   -1.00 2723 |   -0.31 2062 |  -12.91 2605 |  Portland St.
2635  Hunter Adam               =  -1.31      250  |   -0.34 2042 |   -0.97 2737 |   -7.36 2212 |  Portland
2636  Cameron Johnson           =  -1.32      196  |   -1.43 3003 |   +0.11 1481 |  -12.83 2600 |  Mercyhurst
2637  Tre Norman                =  -1.32      201  |   -0.12 1778 |   -1.20 2895 |  -16.12 2790 |  Milwaukee
2638  David Jevtic              =  -1.32      191  |   -0.54 2269 |   -0.78 2553 |  -13.12 2619 |  FDU
2639  Jayden Teat               =  -1.32      224  |   -0.35 2054 |   -0.97 2730 |  -12.08 2562 |  Le Moyne
2640  Jeromy Davis              =  -1.32      179  |   -0.38 2093 |   -0.94 2698 |   -5.98 2091 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Anthony Igiede            =  -1.32      267  |   -0.01 1658 |   -1.31 2959 |   -6.44 2129 |  Southern Miss.
2642  Miles Goodman             =  -1.32       76  |   -0.36 2068 |   -0.96 2723 |   -8.82 2335 |  UT Arlington
2643  Darius Lopes              =  -1.32      229  |   -1.02 2739 |   -0.31 2057 |   -7.50 2231 |  Maine
2644  Aleix Sempere             =  -1.33       96  |   -1.22 2892 |   -0.11 1788 |  -17.52 2861 |  West Ga.
2645  Jermaurhiyun Anderson     =  -1.33      102  |   -1.54 3049 |   +0.21 1360 |  -13.72 2658 |  UNC Asheville
2646  Mike Williams             =  -1.33      220  |   -1.14 2835 |   -0.19 1895 |  -19.29 2932 |  Jackson St.
2647  Taj Walters               =  -1.33      124  |   -0.27 1962 |   -1.06 2808 |  -11.94 2555 |  Little Rock
2648  Bencao Vungo              =  -1.33      248  |   -1.21 2883 |   -0.13 1819 |  -18.75 2906 |  Texas Southern
2649  Richie Rosa               =  -1.34      120  |   -1.42 3000 |   +0.08 1518 |  -21.35 2992 |  Rider
2650  Joao Panzo                =  -1.34       74  |   -1.24 2896 |   -0.10 1782 |  -13.51 2640 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Casmir Chavis             =  -1.34      213  |   -1.84 3139 |   +0.50  995 |   -4.88 2005 |  North Texas
2652  Leon Horner               =  -1.34      200  |   +0.64  931 |   -1.98 3165 |   -8.07 2274 |  Jacksonville St.
2653  Kenyon Goodin             =  -1.34      234  |   -0.78 2533 |   -0.56 2338 |  -13.68 2654 |  Bellarmine
2654  Bishop Boswell            =  -1.35      152  |   -1.25 2905 |   -0.10 1775 |   -3.70 1918 |  Maryland
2655  Chamberlain Burgess       =  -1.35      128  |   -1.14 2833 |   -0.21 1922 |  -15.65 2767 |  Weber St.
2656  Jamil Miller              =  -1.35      209  |   -1.38 2980 |   +0.02 1600 |  -16.64 2813 |  Eastern Wash.
2657  T.J. Caldwell             =  -1.35      161  |   +0.04 1598 |   -1.39 2997 |   -3.69 1917 |  UAB
2658  Jalen Calloway            =  -1.35      139  |   -0.18 1866 |   -1.17 2876 |  -25.81 3114 |  Eastern Ill.
2659  Jayden Williams           =  -1.35      251  |   -0.92 2657 |   -0.44 2202 |  -14.66 2715 |  Bucknell
2660  Darius Livingston         =  -1.35      221  |   -1.10 2804 |   -0.26 1991 |  -15.52 2760 |  Robert Morris


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Caleb Crawford            =  -1.36      151  |   -0.27 1967 |   -1.08 2829 |   -7.75 2244 |  Maine
2662  Jaylin Payne              =  -1.36       69  |   -0.87 2619 |   -0.49 2259 |   -8.13 2277 |  FIU
2663  Caleb Zhu                 =  -1.36      128  |   -1.20 2879 |   -0.16 1853 |  -11.36 2510 |  Elon
2664  Justin Redmond            =  -1.36      161  |   -0.63 2358 |   -0.73 2510 |  -16.17 2792 |  West Ga.
2665  Horace Simmons Jr.        =  -1.36       60  |   -0.97 2701 |   -0.39 2139 |  -25.97 3120 |  Rider
2666  David Castillo            =  -1.36      201  |   -0.66 2379 |   -0.71 2490 |   -0.04 1577 |  Santa Clara
2667  Ethan Potter              =  -1.36      187  |   -0.60 2326 |   -0.76 2543 |  -19.01 2920 |  Utah Tech
2668  Jahni Summers             =  -1.37      196  |   -0.33 2027 |   -1.03 2790 |   -5.09 2023 |  South Dakota
2669  Mike White                =  -1.37      103  |   -0.74 2482 |   -0.63 2405 |  -22.51 3031 |  ULM
2670  Andrin Njock              =  -1.37       69  |   -1.70 3097 |   +0.34 1203 |  -14.61 2711 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Arterio Morris            =  -1.37      100  |   -0.88 2625 |   -0.49 2257 |  -22.83 3040 |  Tennessee St.
2672  Nehemiah Turner           =  -1.37       72  |   -1.14 2832 |   -0.23 1952 |  -20.63 2971 |  Jacksonville
2673  Cameron Simpson           =  -1.37       79  |   -0.79 2548 |   -0.58 2355 |  -20.86 2978 |  Nicholls
2674  Dylan Faulkner            =  -1.38      206  |   +0.70  874 |   -2.07 3173 |   -0.63 1630 |  Clemson
2675  D'Andre Harrison          =  -1.38      139  |   -0.90 2644 |   -0.48 2239 |  -16.12 2789 |  Loyola Maryland
2676  Delang Muon               =  -1.38      173  |   -0.96 2692 |   -0.42 2179 |   -2.26 1786 |  Arkansas St.
2677  Ashton Williams           =  -1.39       66  |   -0.76 2508 |   -0.62 2398 |  -26.60 3131 |  Florida A&M
2678  Nikola Janicic            =  -1.39       83  |   -0.84 2596 |   -0.55 2318 |   -9.27 2374 |  UT Martin
2679  Bryce Eaton               =  -1.39      198  |   -2.41 3204 |   +1.02  483 |  -13.01 2614 |  Saint Peter's
2680  Eli Greenberg             =  -1.39      116  |   -1.13 2829 |   -0.26 1985 |  -21.70 3002 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Kobe Edwards              =  -1.39       64  |   -0.77 2517 |   -0.62 2395 |  -11.72 2542 |  Col. of Charleston
2682  Gavin Griffiths           =  -1.39      197  |   -0.61 2342 |   -0.78 2558 |   -5.06 2022 |  Temple
2683  Isaiah Griffin            =  -1.40      230  |   -0.80 2551 |   -0.60 2370 |  -18.94 2916 |  UMES
2684  Anderson Diaz             =  -1.40      119  |   -0.22 1911 |   -1.18 2882 |   -1.26 1694 |  Alabama
2685  Evan Morton               =  -1.40      131  |   -0.21 1902 |   -1.19 2890 |  -18.61 2893 |  UMBC
2686  EJ McQuillan              =  -1.41       75  |   -1.36 2972 |   -0.05 1695 |  -14.29 2687 |  Indiana St.
2687  Macarhy Morris            =  -1.41      215  |   -0.42 2138 |   -0.99 2755 |  -15.01 2731 |  Idaho St.
2688  Jayden Joseph             =  -1.41      126  |   -0.90 2646 |   -0.51 2282 |  -21.20 2989 |  Florida A&M
2689  Gavin Welch               =  -1.41      178  |   -0.50 2228 |   -0.91 2672 |  -26.15 3123 |  Eastern Ill.
2690  Xavier Thomas             =  -1.41      193  |   -2.73 3222 |   +1.31  304 |  -13.71 2656 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Courtney Wallace          =  -1.41      215  |   -0.89 2633 |   -0.53 2302 |   -6.94 2175 |  Yale
2692  Ahmed Nedal Abdelrahman   =  -1.41      146  |   -0.36 2060 |   -1.06 2803 |  -20.81 2976 |  Texas Southern
2693  Deshawn Jean-Charles      =  -1.42       78  |   -0.67 2394 |   -0.75 2533 |  -16.01 2783 |  LIU
2694  Justin McCarter           =  -1.42      110  |   -0.73 2478 |   -0.69 2465 |  -12.73 2592 |  Eastern Ky.
2695  Eltramon Smith            =  -1.43      294  |   -0.26 1945 |   -1.17 2877 |   -4.25 1952 |  Ga. Southern
2696  Noah Amenhauser           =  -1.43      132  |   +0.11 1521 |   -1.54 3049 |  -14.68 2716 |  Long Beach St.
2697  Jaylen Robinson           =  -1.43      165  |   -0.09 1743 |   -1.34 2968 |   -5.33 2044 |  Sacred Heart
2698  Wilguens Junior Exacte    =  -1.43      206  |   -0.61 2333 |   -0.83 2605 |  -11.49 2520 |  Mount St. Mary's
2699  Trey Simmons              =  -1.43       89  |   -1.34 2964 |   -0.10 1771 |   -8.85 2336 |  Bowling Green
2700  Joven Dulay               =  -1.44       74  |   +0.49 1067 |   -1.93 3157 |  -21.85 3007 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Bobby Cannon              =  -1.44      135  |   -1.29 2932 |   -0.14 1839 |  -26.63 3134 |  Alcorn
2702  Jaden Smith               =  -1.44       61  |   -0.84 2593 |   -0.60 2371 |  -25.33 3107 |  Ball St.
2703  DeAndre Lewis             =  -1.44      102  |   -0.41 2123 |   -1.04 2791 |   -8.66 2324 |  Purdue Fort Wayne
2704  Damien King               =  -1.44      138  |   -0.75 2500 |   -0.69 2468 |  -17.31 2849 |  Le Moyne
2705  Jalen Carruth             =  -1.45       64  |   +0.29 1323 |   -1.74 3125 |  -12.86 2603 |  Alabama A&M
2706  Chris Lockett Jr.         =  -1.45      256  |   -0.18 1867 |   -1.27 2938 |   -8.26 2289 |  Jacksonville St.
2707  Isaiah Campbell-Finch     =  -1.45       98  |   -0.69 2422 |   -0.76 2539 |   -8.91 2346 |  Samford
2708  Reece Robinson            =  -1.45      145  |   -0.34 2040 |   -1.11 2845 |   -7.88 2255 |  North Texas
2709  Braden Housley            =  -1.46      152  |   -0.62 2353 |   -0.84 2611 |   -5.76 2072 |  Utah Valley
2710  Treyvon Maddox            =  -1.46       82  |   -0.77 2525 |   -0.68 2463 |   -6.90 2171 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Mazi Mosley               =  -1.46      212  |   -1.10 2809 |   -0.35 2113 |   -0.06 1581 |  LMU (CA)
2712  Atuka Bakhtadze           =  -1.46      127  |   -0.76 2507 |   -0.70 2483 |   -7.30 2207 |  Kansas City
2713  Justin Hinds              =  -1.46      109  |   -0.29 1976 |   -1.17 2875 |   -9.40 2383 |  Air Force
2714  Nathan Amoran             =  -1.46      142  |   -1.32 2950 |   -0.14 1838 |  -17.33 2851 |  Idaho St.
2715  Hunter Caldwell           =  -1.46      164  |   -0.97 2696 |   -0.50 2266 |  -15.11 2738 |  Northern Colo.
2716  Josh Holloway             =  -1.46       93  |   -0.36 2063 |   -1.10 2840 |  -11.67 2539 |  Memphis
2717  Kole Grandison            =  -1.46       68  |   -0.21 1893 |   -1.26 2932 |   +1.00 1480 |  Texas St.
2718  Isaac Johnson             =  -1.46      112  |   -1.34 2967 |   -0.13 1814 |  -12.57 2585 |  Manhattan
2719  Aidan Hadaway             =  -1.46       76  |   -2.06 3174 |   +0.60  871 |  -22.28 3022 |  Green Bay
2720  Delyle Williams           =  -1.47      149  |   -0.70 2437 |   -0.76 2540 |  -19.29 2931 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Ace Meeks                 =  -1.47       93  |   -1.44 3010 |   -0.02 1667 |   -6.87 2166 |  James Madison
2722  Jordan Mathews            =  -1.47      106  |   -1.07 2779 |   -0.40 2154 |  -19.54 2939 |  Saint Peter's
2723  Dylan Anderson            =  -1.47       77  |   -0.89 2635 |   -0.58 2350 |  -24.92 3097 |  Northern Ariz.
2724  Kevin Stubblefield Jr     =  -1.47      101  |   -0.83 2591 |   -0.64 2411 |   -7.11 2185 |  Missouri St.
2725  Symon Ghai                =  -1.47       59  |   -0.82 2576 |   -0.65 2422 |  -15.91 2779 |  Northwestern
2726  Geoff Sprouse             =  -1.47      210  |   -0.99 2715 |   -0.48 2242 |  -13.56 2645 |  Mercyhurst
2727  Elijah Garner             =  -1.48      134  |   -0.76 2506 |   -0.72 2504 |  -17.40 2855 |  Idaho St.
2728  Brandon Hardy             =  -1.48      199  |   -0.47 2200 |   -1.01 2773 |   -8.49 2310 |  Grambling
2729  Malachi Brown             =  -1.48      162  |   -0.94 2676 |   -0.54 2317 |  -12.85 2602 |  Western Caro.
2730  Zine Eddine Bedri         =  -1.49      110  |   -0.36 2058 |   -1.13 2854 |   -5.02 2015 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Andrew Hilman             =  -1.49      152  |   -0.70 2424 |   -0.79 2572 |   -2.72 1835 |  San Francisco
2732  Hayden Wood               =  -1.49      159  |   -0.37 2078 |   -1.12 2847 |  -13.48 2638 |  Jacksonville
2733  Justas Stonkus            =  -1.49      171  |   -0.70 2432 |   -0.79 2570 |   -8.20 2283 |  California Baptist
2734  Cam Lowe                  =  -1.49      170  |   +0.70  872 |   -2.19 3189 |  -13.39 2635 |  Wofford
2735  Jamese Jordan             =  -1.50       91  |   -1.04 2756 |   -0.46 2221 |  -22.88 3041 |  Norfolk St.
2736  Jordan Cain               =  -1.50       91  |   -1.59 3072 |   +0.10 1497 |  -14.73 2719 |  Western Ill.
2737  Mike Loughnane            =  -1.50      275  |   -0.31 2001 |   -1.19 2885 |   -9.30 2376 |  Northeastern
2738  Hunter Vaughn             =  -1.50      163  |   -1.62 3077 |   +0.13 1465 |   -9.06 2361 |  Western Ill.
2739  Mykolaus Ivanauskas       =  -1.50       75  |   -0.99 2717 |   -0.51 2279 |  -14.79 2721 |  NIU
2740  Ashton Walker             =  -1.50      172  |   -0.68 2406 |   -0.82 2601 |  -16.28 2800 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Maleek Arington           =  -1.50      162  |   -0.98 2703 |   -0.52 2297 |   +0.06 1566 |  Seattle U
2742  AJ Dent                   =  -1.51      216  |   -2.06 3173 |   +0.55  942 |  -11.67 2538 |  Nicholls
2743  Timeo Pons                =  -1.51      127  |   +0.21 1406 |   -1.72 3120 |  -12.25 2569 |  Abilene Christian
2744  Seth Joba                 =  -1.51      125  |   -0.32 2011 |   -1.19 2887 |  -12.32 2573 |  Idaho
2745  RJ Taylor                 =  -1.51      161  |   -0.26 1949 |   -1.25 2922 |  -23.62 3065 |  Oakland
2746  Bradley Ballinger         =  -1.51       59  |   -0.34 2034 |   -1.17 2878 |  -22.64 3034 |  New Haven
2747  Belal El Shakery          =  -1.51       91  |   -0.02 1672 |   -1.49 3033 |  -27.84 3152 |  Oakland
2748  Khalon Hudson             =  -1.51       66  |   -0.60 2327 |   -0.91 2673 |  -23.17 3053 |  Presbyterian
2749  Arius Alijosius           =  -1.51      189  |   -1.29 2930 |   -0.23 1947 |  -11.41 2513 |  Holy Cross
2750  Abdullah Amzil            =  -1.51      106  |   -1.13 2825 |   -0.38 2135 |  -17.28 2848 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Kaden Brown               =  -1.52      209  |   -1.99 3160 |   +0.47 1034 |  -11.87 2550 |  Southern Ind.
2752  Carson Vis                =  -1.52      252  |   -0.29 1975 |   -1.23 2912 |   -7.82 2251 |  UNI
2753  Sean Morgan               =  -1.52       96  |   -0.73 2474 |   -0.79 2566 |  -25.60 3111 |  Stetson
2754  Andre Wright Jr.          =  -1.53      222  |   -0.40 2116 |   -1.12 2850 |   -8.50 2311 |  Campbell
2755  Carson Schwieger          =  -1.53      147  |   -0.64 2366 |   -0.89 2653 |   -5.48 2057 |  Tulane
2756  Jaden Vance               =  -1.54       61  |   -0.52 2250 |   -1.01 2775 |  -19.80 2949 |  UC San Diego
2757  Marquintez Dixon          =  -1.54       91  |   -1.04 2755 |   -0.50 2267 |  -21.53 2997 |  Alabama St.
2758  Spence Sims               =  -1.54      243  |   -0.06 1720 |   -1.48 3029 |   -7.77 2247 |  Winthrop
2759  Khalil Williams           =  -1.54      190  |   -0.77 2522 |   -0.77 2548 |  -13.13 2621 |  Le Moyne
2760  Drey Carter               =  -1.54       91  |   -0.17 1844 |   -1.38 2982 |  -18.21 2882 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Travis Torain             =  -1.55      214  |   -0.17 1850 |   -1.38 2983 |  -13.23 2627 |  FDU
2762  Cameron McNamee           =  -1.55      156  |   +0.00 1647 |   -1.55 3054 |   -8.05 2270 |  Dartmouth
2763  Dywane Chess              =  -1.55      212  |   -0.77 2514 |   -0.78 2560 |   -6.07 2101 |  Marist
2764  Oswin Erhunmwunse         =  -1.55      121  |   -0.82 2580 |   -0.73 2508 |   -2.56 1821 |  Creighton
2765  Oliver Sassella           =  -1.56       77  |   -1.28 2929 |   -0.28 2011 |  -14.09 2679 |  Iona
2766  DJ Dudley                 =  -1.56      167  |   -1.59 3069 |   +0.03 1598 |  -12.73 2593 |  New Mexico St.
2767  Tafara Gapare             =  -1.56      182  |   -1.86 3140 |   +0.30 1260 |  -19.81 2950 |  Coppin St.
2768  Luke Flynn                =  -1.56      102  |   -0.31 2003 |   -1.25 2926 |  -21.59 2999 |  Wofford
2769  Christian Valarezo        =  -1.57      110  |   +0.30 1316 |   -1.87 3149 |  -13.89 2668 |  West Florida
2770  Keith McKnight            =  -1.58      219  |   -0.79 2546 |   -0.79 2562 |   -7.88 2256 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Trey Patterson            =  -1.58      146  |   -1.58 3067 |   +0.00 1630 |  -16.68 2818 |  Saint Peter's
2772  Fazl Oshodi               =  -1.58      146  |   -1.02 2747 |   -0.56 2329 |   -3.83 1928 |  Marshall
2773  De'Vion Lavergne          =  -1.58      136  |   -1.56 3061 |   -0.02 1660 |  -15.81 2773 |  Louisiana
2774  Mihailo Stijovic          =  -1.59       72  |   -1.78 3120 |   +0.19 1386 |  -30.35 3178 |  Florida A&M
2775  Garrett Shoemaker         =  -1.59      132  |   +0.03 1616 |   -1.62 3077 |  -18.09 2878 |  Southeastern La.
2776  Chris Tshibola            =  -1.60      178  |   -1.42 3001 |   -0.17 1877 |   -7.45 2223 |  Lehigh
2777  Iker Garmendia            =  -1.60       97  |   -1.53 3048 |   -0.06 1727 |  -16.46 2806 |  Elon
2778  Akira Jacobs              =  -1.60      180  |   -0.19 1875 |   -1.40 3001 |   -2.37 1796 |  Fordham
2779  Daquan Davis              =  -1.60      282  |   -1.31 2948 |   -0.29 2025 |  -11.23 2506 |  LIU
2780  Jaden Schutt              =  -1.60      255  |   -0.65 2374 |   -0.95 2714 |   -6.45 2130 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Shadrak Lasu              =  -1.60      146  |   -1.18 2863 |   -0.42 2175 |  -11.50 2522 |  Eastern Ky.
2782  TRE.BLASSINGAME           =  -1.60      163  |   -0.78 2528 |   -0.83 2606 |  -10.52 2467 |  William & Mary
2783  Maguire Mitchell          =  -1.60      195  |   -1.37 2979 |   -0.23 1949 |   -8.20 2284 |  Indiana St.
2784  Dramane Camara            =  -1.60      141  |   -0.90 2642 |   -0.71 2493 |  -20.05 2955 |  Norfolk St.
2785  Austin Goode              =  -1.61      106  |   -1.03 2751 |   -0.58 2351 |  -19.13 2923 |  Cal Poly
2786  Will Gerdes               =  -1.61       88  |   -0.67 2395 |   -0.94 2696 |  -14.99 2730 |  UNI
2787  David Burnett             =  -1.61      225  |   -0.77 2523 |   -0.84 2615 |  -11.19 2504 |  Navy
2788  Victor Ezeh               =  -1.61      150  |   -1.15 2836 |   -0.47 2229 |  -20.57 2968 |  UMES
2789  Marsai Mason              =  -1.61      168  |   -1.99 3161 |   +0.38 1138 |  -13.54 2642 |  Lindenwood
2790  Griffin Barrouk           =  -1.61      188  |   +1.43  358 |   -3.04 3229 |   -8.30 2295 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Alfred Worrell Jr.        =  -1.62      225  |   -1.35 2971 |   -0.27 2000 |   -8.35 2301 |  Morgan St.
2792  Sublime Gbiegba           =  -1.62      109  |   -0.18 1868 |   -1.43 3013 |  -12.28 2570 |  Vermont
2793  LoLo Rudolph              =  -1.62       79  |   -0.92 2663 |   -0.69 2472 |  -21.96 3012 |  Montana
2794  EJ Smith                  =  -1.62      106  |   +0.09 1537 |   -1.71 3115 |  -18.72 2900 |  Presbyterian
2795  Jake Lemelman             =  -1.62      230  |   -0.58 2297 |   -1.04 2796 |  -13.74 2660 |  Mercyhurst
2796  Magnus Entenmann          =  -1.62      161  |   -0.62 2354 |   -1.00 2762 |  -22.47 3029 |  Stetson
2797  Donovan Hunter            =  -1.62      138  |   -0.85 2604 |   -0.78 2551 |  -17.45 2857 |  Southern Ind.
2798  Darrion Baker             =  -1.63      114  |   -1.02 2740 |   -0.61 2383 |  -16.83 2828 |  SIUE
2799  Chip Brunt                =  -1.63       99  |   -1.46 3018 |   -0.17 1870 |  -23.77 3068 |  Jackson St.
2800  Joshua Ingram             =  -1.63      206  |   -0.35 2045 |   -1.29 2948 |   -6.93 2173 |  Lehigh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Bobby Crawford Jr         =  -1.64      105  |   -0.73 2469 |   -0.91 2668 |  -12.97 2610 |  UTRGV
2802  Angel Montas Jr.          =  -1.64      173  |   -0.11 1771 |   -1.53 3047 |  -10.20 2444 |  Toledo
2803  CJ Geathers               =  -1.64      108  |   +1.08  552 |   -2.72 3220 |   -5.79 2075 |  Arkansas St.
2804  Papa Kounta               =  -1.65       67  |   -0.68 2413 |   -0.96 2724 |  -16.04 2785 |  UAlbany
2805  Sebastien Emenalo         =  -1.65      100  |   -1.55 3060 |   -0.09 1764 |  -19.61 2942 |  Loyola Maryland
2806  Christian Jones           =  -1.65      253  |   -0.70 2441 |   -0.94 2703 |   -2.05 1768 |  UMass Lowell
2807  Ben Eisendrath            =  -1.65      206  |   -0.72 2452 |   -0.93 2691 |   -9.46 2391 |  Harvard
2808  Christian Barnes          =  -1.65       87  |   -1.41 2992 |   -0.24 1972 |  -19.28 2930 |  South Carolina St.
2809  Carson Smith              =  -1.65       69  |   +0.12 1515 |   -1.77 3131 |  -24.87 3094 |  North Dakota St.
2810  Keziah Ekissi             =  -1.65      131  |   +0.05 1580 |   -1.71 3116 |   -9.98 2431 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Ezenwa Nwakamma           =  -1.66       80  |   -0.34 2039 |   -1.32 2960 |  -19.95 2953 |  LSU New Orleans
2812  Landren Blocker           =  -1.67       86  |   -0.87 2621 |   -0.80 2580 |  -23.06 3049 |  Southeast Mo. St.
2813  Keon Mitchell             =  -1.67      118  |   -0.98 2707 |   -0.68 2461 |  -20.11 2956 |  Norfolk St.
2814  Iliam Fevry               =  -1.67       96  |   -0.51 2237 |   -1.15 2864 |  -10.38 2453 |  South Dakota
2815  Johann Pautsch            =  -1.67      100  |   -0.85 2611 |   -0.81 2594 |  -19.10 2922 |  Southern Ind.
2816  Martins Kilups            =  -1.67      104  |   -0.25 1936 |   -1.42 3009 |  -16.67 2817 |  Oral Roberts
2817  Christian Alston          =  -1.68       90  |   +0.00 1643 |   -1.68 3106 |  -26.49 3128 |  Tennessee St.
2818  Jamias Ferere             =  -1.68      141  |   +0.83  754 |   -2.51 3215 |  -18.73 2902 |  Gardner-Webb
2819  Tyler Thompson            =  -1.68      144  |   -1.20 2880 |   -0.48 2243 |  -17.81 2871 |  Montana
2820  Mark Lavrenov             =  -1.69      192  |   -1.24 2898 |   -0.45 2212 |  -11.88 2552 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Connor Dick               =  -1.69       70  |   -1.37 2978 |   -0.32 2065 |  -25.70 3112 |  Montana
2822  Jordan Lowery             =  -1.69      135  |   -0.71 2447 |   -0.97 2738 |  -19.78 2948 |  Cleveland St.
2823  Ace Flagg                 =  -1.69      265  |   -1.42 2998 |   -0.27 2005 |   -8.45 2308 |  Maine
2824  Tybo Bailey               =  -1.69      118  |   -1.12 2817 |   -0.57 2342 |  -17.62 2862 |  Southeastern La.
2825  Cade Orness               =  -1.70      107  |   -1.47 3025 |   -0.22 1944 |  -17.14 2841 |  Mount St. Mary's
2826  Daveyon Lydner            =  -1.70       85  |   -0.87 2623 |   -0.82 2602 |  -24.13 3074 |  Coppin St.
2827  Aleksa Ristic             =  -1.70       98  |   -0.74 2484 |   -0.96 2725 |  -12.36 2576 |  Belmont
2828  Davion Cunningham         =  -1.70       80  |   +0.23 1389 |   -1.93 3156 |  -22.89 3042 |  Morehead St.
2829  Adam Tokpah               =  -1.70      140  |   -1.69 3093 |   -0.01 1647 |  -27.12 3141 |  Alcorn
2830  Jalyn Patterson           =  -1.71      214  |   -1.76 3110 |   +0.05 1559 |  -11.21 2505 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  RChaun King               =  -1.71      129  |   -1.54 3051 |   -0.17 1867 |  -27.61 3147 |  Southern U.
2832  Keith Richard             =  -1.71      190  |   -1.48 3026 |   -0.23 1954 |   -8.17 2281 |  Morgan St.
2833  Jah'Likai King            =  -1.71      195  |   +0.09 1543 |   -1.80 3134 |   -8.37 2303 |  Little Rock
2834  David Terrell Jr.         =  -1.71      152  |   -0.59 2317 |   -1.12 2848 |   +2.56 1334 |  SMU
2835  Zion Walker               =  -1.71       75  |   -0.53 2256 |   -1.18 2883 |  -20.27 2960 |  Radford
2836  Anton Safin               =  -1.71       70  |   -0.35 2052 |   -1.36 2973 |  -18.71 2899 |  California Baptist
2837  Anastasios Rozakeas       =  -1.71      105  |   -1.71 3098 |   -0.01 1637 |  -17.20 2843 |  Mount St. Mary's
2838  Carl Parrish              =  -1.71      186  |   +0.10 1529 |   -1.81 3136 |  -13.96 2671 |  Presbyterian
2839  Dan Mukuna                =  -1.71      150  |   -1.52 3045 |   -0.20 1908 |  -17.07 2838 |  A&M-Corpus Christi
2840  Mekhi Fitts               =  -1.71      169  |   -1.55 3056 |   -0.17 1864 |  -12.62 2588 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Travelle Bryson           =  -1.72      113  |   -0.81 2569 |   -0.91 2669 |  -17.37 2854 |  Western Caro.
2842  Danny Young               =  -1.73      135  |   -1.57 3065 |   -0.16 1854 |  -13.95 2670 |  New Haven
2843  Cayden Ward               =  -1.73      138  |   -0.31 2008 |   -1.41 3004 |  -17.71 2865 |  Cal Poly
2844  Chase Rawlins             =  -1.73      160  |   -0.79 2542 |   -0.94 2702 |   -6.36 2124 |  UC Davis
2845  Halon Rawlins             =  -1.73      154  |   -1.45 3015 |   -0.28 2021 |   -4.71 1985 |  Fairfield
2846  Kase Wynott               =  -1.73      169  |   -0.78 2527 |   -0.96 2721 |  -11.51 2523 |  Idaho
2847  Ethan Connery             =  -1.73      162  |   -0.17 1845 |   -1.57 3064 |  -11.24 2507 |  William & Mary
2848  Jayden Mott               =  -1.74      132  |   -1.17 2858 |   -0.56 2340 |  -15.95 2781 |  Central Conn. St.
2849  Luke Jungers              =  -1.74      158  |   -1.32 2953 |   -0.42 2173 |  -10.12 2438 |  Iona
2850  Ewan Steele               =  -1.74       93  |   -1.63 3083 |   -0.11 1789 |  -27.08 3140 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Makoi Mabor Makoi         =  -1.74      176  |   -0.99 2716 |   -0.75 2526 |  -14.70 2718 |  Mercer
2852  James Evans Jr.           =  -1.75       74  |   -1.91 3145 |   +0.16 1429 |  -16.22 2795 |  UC Riverside
2853  Joel Cwik                 =  -1.75      101  |   -1.09 2797 |   -0.66 2430 |  -21.57 2998 |  Winthrop
2854  Keyshawn Mitchell         =  -1.75      197  |   -1.08 2791 |   -0.67 2442 |   -9.75 2411 |  Iona
2855  Jaxson Fugate             =  -1.75       65  |   -0.82 2577 |   -0.93 2687 |  -17.76 2869 |  Southern Ill.
2856  Anthony Breland           =  -1.75       90  |   -1.06 2772 |   -0.69 2473 |  -24.42 3079 |  Southern Utah
2857  Parrish Edmond, Jr.       =  -1.75      114  |   -0.75 2497 |   -1.00 2765 |  -10.98 2496 |  Siena
2858  Darren Williams           =  -1.75      180  |   -1.28 2925 |   -0.48 2240 |   -9.79 2413 |  FGCU
2859  Isaiah Vick               =  -1.75      163  |   -1.78 3119 |   +0.02 1602 |  -13.98 2673 |  Northwestern St.
2860  Phoenix Gill              =  -1.76      131  |   -1.69 3092 |   -0.07 1739 |   -7.04 2181 |  Northwestern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Lucas Sekasi              =  -1.76      237  |   -1.16 2848 |   -0.60 2365 |   -7.90 2258 |  Quinnipiac
2862  Terrence Hampton Jr.      =  -1.76      101  |   -0.58 2302 |   -1.18 2880 |  -21.88 3008 |  Alabama St.
2863  Naas Cunningham           =  -1.76      190  |   -0.79 2545 |   -0.97 2740 |  -11.77 2545 |  Jacksonville St.
2864  Riley Parker              =  -1.76      215  |   -0.10 1755 |   -1.66 3103 |   -9.45 2389 |  Portland
2865  Ibrahim Olajuwon          =  -1.77       62  |   -1.26 2911 |   -0.51 2283 |  -36.10 3208 |  Southern U.
2866  Josh Baldwin              =  -1.77      157  |   -0.70 2434 |   -1.07 2819 |  -11.94 2556 |  William & Mary
2867  Arman Madi                =  -1.78       59  |   -1.16 2849 |   -0.62 2389 |  -23.07 3050 |  Sacramento St.
2868  Villiam Garcia Adsten     =  -1.78      152  |   -2.22 3190 |   +0.44 1072 |  -13.43 2636 |  Maine
2869  Jamai Felt                =  -1.78       74  |   -0.67 2391 |   -1.12 2846 |  -16.75 2824 |  Little Rock
2870  Cornelius Robinson Jr.    =  -1.79      131  |   -1.09 2803 |   -0.69 2475 |  -19.20 2928 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Miles Klapper             =  -1.79      167  |   -1.01 2734 |   -0.78 2556 |  -12.19 2566 |  Idaho
2872  Guzman Vasilic            =  -1.79      148  |   -0.80 2558 |   -0.99 2754 |  -16.70 2822 |  Cal Poly
2873  Zavier Fitch              =  -1.80      121  |   -0.02 1677 |   -1.77 3132 |  -14.65 2713 |  UNC Greensboro
2874  Dom Clay                  =  -1.81      137  |   -2.31 3198 |   +0.50  997 |  -16.03 2784 |  Lindenwood
2875  Chol Machot               =  -1.81       85  |   -1.51 3039 |   -0.31 2055 |   -7.09 2184 |  Georgetown
2876  Collin Tanner             =  -1.81       76  |   -1.41 2994 |   -0.40 2159 |  -13.78 2663 |  Richmond
2877  Jaden Ellis               =  -1.82      101  |   -1.14 2830 |   -0.68 2455 |  -15.80 2771 |  Army West Point
2878  Ayomi Odetoyinbo          =  -1.82       63  |   -1.84 3137 |   +0.01 1619 |  -22.95 3044 |  Colgate
2879  Paul McMillan IV          =  -1.82      161  |   -0.90 2652 |   -0.92 2679 |  -18.34 2886 |  Alabama St.
2880  RJ Smith                  =  -1.83      118  |   -2.52 3213 |   +0.69  783 |  -13.32 2632 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Jonas Zilinskas           =  -1.84      114  |   -0.59 2307 |   -1.25 2925 |  -13.66 2651 |  California Baptist
2882  Campbell Blogg            =  -1.84       71  |   -1.82 3133 |   -0.02 1658 |  -27.49 3144 |  Northern Colo.
2883  Ben Tweedy                =  -1.84      134  |   -1.41 2993 |   -0.43 2186 |  -15.80 2772 |  Manhattan
2884  Jaylen Peterson           =  -1.84      190  |   -0.39 2099 |   -1.45 3020 |  -15.57 2765 |  Presbyterian
2885  JT Rock                   =  -1.84       72  |   -1.04 2761 |   -0.80 2578 |  -19.64 2944 |  Kansas St.
2886  Omer Hamama               =  -1.84       81  |   -0.81 2572 |   -1.03 2783 |  -17.84 2873 |  Eastern Ky.
2887  Harrison Pickett          =  -1.84      121  |   -1.81 3130 |   -0.03 1679 |  -35.12 3205 |  Ark.-Pine Bluff
2888  Drew Fuquay               =  -1.84       98  |   -1.38 2981 |   -0.47 2228 |  -19.68 2945 |  Coastal Carolina
2889  Jovan Ristic              =  -1.85      195  |   -1.41 2995 |   -0.44 2200 |  -17.03 2836 |  UMBC
2890  Jaiden Feroah             =  -1.85      194  |   -0.86 2612 |   -1.00 2759 |  -17.74 2866 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Eli DeLaurier             =  -1.86      106  |   -0.20 1884 |   -1.65 3096 |  -10.19 2442 |  East Carolina
2892  Grant Stubblefield        =  -1.86      228  |   -1.18 2865 |   -0.68 2460 |  -12.79 2597 |  Omaha
2893  Isaac Palmer              =  -1.87       68  |   -0.74 2483 |   -1.13 2853 |  -30.53 3179 |  Idaho St.
2894  Elijah Crispin            =  -1.87      106  |   -2.20 3186 |   +0.33 1211 |  -19.88 2951 |  Bryant
2895  Alphonzo Billups III      =  -1.87      243  |   -0.35 2047 |   -1.52 3040 |   -6.83 2164 |  Longwood
2896  Andrija Radojevic         =  -1.87       85  |   -0.44 2160 |   -1.43 3011 |  -17.47 2859 |  North Dakota
2897  KJ Tenner                 =  -1.87      250  |   -0.68 2409 |   -1.19 2888 |   -4.00 1939 |  UTSA
2898  Bastien Rieber            =  -1.87      251  |   -0.44 2162 |   -1.43 3012 |  -11.84 2549 |  Niagara
2899  Rokas Zilys               =  -1.87      132  |   -0.72 2448 |   -1.16 2867 |  -10.73 2481 |  VMI
2900  Devin Dinkins             =  -1.88       82  |   -1.25 2906 |   -0.63 2406 |  -19.99 2954 |  Delaware


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Brock Scholl              =  -1.88       76  |   -1.27 2924 |   -0.61 2379 |  -24.73 3088 |  Omaha
2902  Jeremiah Hammond          =  -1.88      139  |   -0.47 2198 |   -1.41 3003 |  -17.21 2844 |  Northern Colo.
2903  Latif Diouf               =  -1.89      128  |   -0.65 2377 |   -1.23 2913 |  -14.46 2697 |  Kent St.
2904  Ryan Archey               =  -1.89       90  |   -0.44 2166 |   -1.44 3017 |  -22.32 3024 |  N.C. Central
2905  Yanis Ndjonga             =  -1.89      153  |   -0.98 2708 |   -0.91 2671 |  -17.25 2845 |  Southeastern La.
2906  Max Frazier               =  -1.89      197  |   -1.72 3104 |   -0.17 1871 |  -17.02 2834 |  Hampton
2907  Caleb McAbee              =  -1.89       84  |   -0.98 2706 |   -0.91 2674 |  -19.18 2927 |  Campbell
2908  Brady Loughlin            =  -1.90      224  |   -1.32 2952 |   -0.58 2352 |   -5.89 2084 |  Brown
2909  Aaron Davis               =  -1.91      111  |   -1.97 3154 |   +0.06 1546 |  -22.03 3016 |  Hampton
2910  Casey Jones               =  -1.91       97  |   -1.51 3044 |   -0.40 2153 |  -13.66 2653 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Camden Thompson           =  -1.91      180  |   -0.74 2490 |   -1.17 2873 |  -24.00 3071 |  Oakland
2912  Or Ashkenazi              =  -1.91       79  |   -0.37 2074 |   -1.55 3051 |  -26.83 3136 |  Lipscomb
2913  Jordan Briggs             =  -1.91      139  |   -1.13 2821 |   -0.79 2563 |  -23.70 3067 |  Detroit Mercy
2914  Mark Brown                =  -1.92      174  |   -0.50 2220 |   -1.42 3007 |  -22.11 3019 |  Utah Tech
2915  Dennis Evans              =  -1.92      100  |   -1.15 2843 |   -0.77 2544 |   +0.22 1550 |  Oregon St.
2916  Kobe Butler               =  -1.93       74  |   -1.09 2796 |   -0.84 2620 |  -29.83 3171 |  Jackson St.
2917  Luke Kearney              =  -1.93      139  |   -0.27 1963 |   -1.66 3099 |  -16.62 2812 |  Portland St.
2918  Cham Okey                 =  -1.93      147  |   -1.27 2918 |   -0.67 2441 |  -14.19 2683 |  LSU New Orleans
2919  Jaylen Cross              =  -1.94      176  |   -1.21 2885 |   -0.73 2506 |  -13.37 2633 |  Coastal Carolina
2920  Wyatt Nausadis            =  -1.95      155  |   -2.00 3163 |   +0.06 1548 |   -8.28 2292 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Ollie Engen               =  -1.95      312  |   -1.26 2910 |   -0.69 2471 |   -5.39 2050 |  UAlbany
2922  Alex Chaikin              =  -1.95      106  |   +1.04  579 |   -2.99 3227 |  -14.43 2694 |  UC San Diego
2923  Jonathan Noudjihidi       =  -1.95       72  |   -1.50 3038 |   -0.45 2213 |  -24.95 3098 |  Saint Peter's
2924  John Awoke                =  -1.96      155  |   -0.11 1777 |   -1.85 3142 |  -11.33 2509 |  Morgan St.
2925  Kean Webb                 =  -1.96       68  |   -1.41 2997 |   -0.55 2323 |  -25.14 3102 |  UAlbany
2926  Amont'e Allen-Johnson     =  -1.97      245  |   -0.83 2584 |   -1.14 2858 |  -11.26 2508 |  USC Upstate
2927  Carter Evanson            =  -1.97      207  |   -0.72 2453 |   -1.25 2930 |   -6.88 2168 |  North Dakota
2928  Levi Beckwith             =  -1.97      137  |   -1.05 2764 |   -0.93 2684 |  -25.27 3104 |  UMES
2929  Chandler Davis            =  -1.97      118  |   -0.93 2669 |   -1.04 2797 |  -25.88 3116 |  Florida A&M
2930  Eddie Placer              =  -1.98      158  |   -0.66 2385 |   -1.32 2961 |  -15.85 2776 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Jordan Pennick            =  -1.98      206  |   -0.98 2709 |   -1.00 2763 |   -9.69 2408 |  Navy
2932  Darrae Goodwin            =  -1.99      212  |   -1.29 2934 |   -0.70 2478 |  -17.95 2874 |  UIW
2933  Cam Cole                  =  -1.99      182  |   -2.50 3210 |   +0.51  984 |  -14.69 2717 |  Navy
2934  Hussain Williams          =  -1.99      106  |   -1.55 3055 |   -0.45 2211 |  -24.60 3085 |  Coppin St.
2935  Luke Walsh                =  -2.00       63  |   -0.86 2613 |   -1.14 2857 |  -20.34 2961 |  Southern Ill.
2936  Aris Rodriguez            =  -2.00      138  |   -1.16 2850 |   -0.84 2614 |  -23.18 3054 |  Utah Tech
2937  Thomas Duchamp            =  -2.01      165  |   -1.33 2956 |   -0.68 2450 |  -15.54 2762 |  East Texas A&M
2938  Tajae Jones               =  -2.01       98  |   -1.50 3036 |   -0.51 2278 |  -32.37 3192 |  Wagner
2939  Sidi Gueye                =  -2.01       92  |   -0.36 2067 |   -1.65 3091 |   -9.32 2377 |  Santa Clara
2940  JJ Starling               =  -2.01      162  |   -1.35 2970 |   -0.66 2435 |  -14.58 2709 |  Buffalo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Emmett Marquardt          =  -2.01      194  |   -1.26 2915 |   -0.75 2531 |  -18.84 2909 |  Eastern Wash.
2942  Gideon Ekukwai            =  -2.01       97  |   -1.21 2887 |   -0.80 2583 |  -18.60 2892 |  Delaware St.
2943  Bobby Gardner             =  -2.02      250  |   -1.46 3021 |   -0.56 2336 |  -20.79 2974 |  UMES
2944  Cortez Graham-Howard      =  -2.02       77  |   -1.02 2741 |   -1.01 2769 |  -25.31 3106 |  North Ala.
2945  Nick Richart              =  -2.03       91  |   -1.02 2746 |   -1.00 2767 |  -14.56 2707 |  California Baptist
2946  Ladji Dembele             =  -2.03      132  |   -0.38 2084 |   -1.65 3092 |  -12.48 2582 |  Washington St.
2947  Reece Hagy                =  -2.03       84  |   -1.16 2847 |   -0.87 2640 |  -16.25 2798 |  IU Indy
2948  Deandre Jones             =  -2.03      116  |   -1.74 3107 |   -0.29 2028 |  -22.11 3018 |  Cleveland St.
2949  Fontaine Williams, Jr.    =  -2.03      200  |   -0.94 2677 |   -1.09 2831 |  -16.23 2796 |  Southeast Mo. St.
2950  Rayzhon Bergersen         =  -2.04      140  |   -1.41 2996 |   -0.62 2397 |   -1.80 1748 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Xavier Abreu              =  -2.04      136  |   -0.08 1734 |   -1.96 3162 |   -6.27 2119 |  Col. of Charleston
2952  Kieran Mullen             =  -2.04       98  |   -1.60 3073 |   -0.45 2209 |   -9.44 2387 |  Fla. Atlantic
2953  Khayri Dunn               =  -2.04      157  |   +0.12 1499 |   -2.17 3185 |  -17.05 2837 |  UNC Asheville
2954  Xander Wedlow             =  -2.05      102  |   -1.51 3041 |   -0.54 2313 |  -25.78 3113 |  Texas Southern
2955  Nasir Washington          =  -2.06       61  |   -0.99 2710 |   -1.07 2822 |  -40.19 3221 |  Rider
2956  Ryan Williams             =  -2.06       80  |   -0.43 2148 |   -1.63 3089 |  -24.57 3084 |  Northeastern
2957  Cam Estevez               =  -2.06      127  |   -2.02 3167 |   -0.04 1685 |  -29.06 3162 |  Wagner
2958  Nasir Muhammad            =  -2.06      150  |   -1.89 3144 |   -0.17 1865 |  -10.92 2494 |  Delaware St.
2959  Quincy Allen              =  -2.06      148  |   -0.43 2152 |   -1.63 3087 |  -20.12 2957 |  Southeastern La.
2960  Matar Diop                =  -2.07       74  |   -1.31 2942 |   -0.76 2536 |  -29.85 3172 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Derrian Ford              =  -2.07      200  |   -0.73 2475 |   -1.33 2966 |   -7.65 2240 |  Temple
2962  Donovan Rakotonanahary    =  -2.07      149  |   -0.99 2713 |   -1.08 2827 |  -16.35 2801 |  Northern Ky.
2963  Rontavious Blackshear     =  -2.07       93  |   -1.10 2807 |   -0.97 2736 |  -22.50 3030 |  Niagara
2964  Keenan Garner             =  -2.08      164  |   +0.21 1403 |   -2.29 3202 |  -12.54 2584 |  Central Mich.
2965  Jack Sullivan             =  -2.08      218  |   -1.07 2781 |   -1.01 2771 |   -9.83 2419 |  Yale
2966  Raysean Johnson           =  -2.08      142  |   -1.35 2969 |   -0.73 2513 |  -18.74 2904 |  FDU
2967  Braylon Jackson           =  -2.08       65  |   -1.19 2871 |   -0.90 2659 |  -27.80 3151 |  South Carolina St.
2968  Greg Grays Jr.            =  -2.08       96  |   -0.62 2351 |   -1.46 3026 |  -27.76 3150 |  Detroit Mercy
2969  Kam Wylie                 =  -2.09       81  |   -1.08 2793 |   -1.00 2766 |  -31.32 3182 |  Rider
2970  Michael Wilson Jr.        =  -2.09      277  |   -0.94 2678 |   -1.15 2860 |  -14.17 2682 |  Canisius


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Trey Simpson              =  -2.09      104  |   -1.76 3113 |   -0.33 2085 |  -14.53 2702 |  Kennesaw St.
2972  LeBron Thomas             =  -2.09       78  |   -1.07 2782 |   -1.02 2779 |  -25.57 3110 |  Green Bay
2973  Anthony Finkley           =  -2.10      161  |   -1.17 2855 |   -0.93 2683 |  -10.43 2462 |  La Salle
2974  Luca Soroa Schaller       =  -2.10      287  |   -0.55 2275 |   -1.55 3053 |  -15.78 2770 |  Bucknell
2975  Chuck Hare                =  -2.10      151  |   -0.71 2444 |   -1.39 2993 |  -17.80 2870 |  Holy Cross
2976  Cole Edelen               =  -2.10      111  |   -2.07 3175 |   -0.03 1674 |   -8.92 2350 |  Fairfield
2977  Sayed Sayed               =  -2.11      126  |   -1.93 3148 |   -0.18 1890 |  -24.15 3075 |  Texas Southern
2978  Tanner Thomas             =  -2.11      191  |   -1.40 2989 |   -0.71 2500 |  -12.16 2564 |  Hofstra
2979  Vasean Allette            =  -2.12      229  |   -1.37 2977 |   -0.75 2525 |  -14.13 2680 |  LIU
2980  Kelcy Phipps              =  -2.12      191  |   -1.06 2773 |   -1.06 2805 |  -14.52 2701 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Kedrick Osby              =  -2.12      143  |   -1.20 2881 |   -0.92 2676 |  -18.66 2896 |  LSU New Orleans
2982  Maxime Carrio             =  -2.12       82  |   -1.11 2810 |   -1.02 2778 |  -22.29 3023 |  East Texas A&M
2983  Ace Valentine             =  -2.12      196  |   -0.73 2468 |   -1.39 2998 |  -18.59 2891 |  Robert Morris
2984  Kade Sebastian            =  -2.14       82  |   -1.27 2922 |   -0.87 2634 |  -17.18 2842 |  American
2985  Rich Brisco               =  -2.14      224  |   -1.07 2785 |   -1.06 2809 |  -22.65 3035 |  Rider
2986  Daniel Johnson            =  -2.14      175  |   -0.45 2175 |   -1.69 3110 |  -19.16 2926 |  Bethune-Cookman
2987  Luke Mayberry             =  -2.15      116  |   -1.34 2968 |   -0.81 2588 |  -18.93 2915 |  Navy
2988  Ralph Martino Jr.         =  -2.16      108  |   -1.09 2798 |   -1.07 2823 |  -28.78 3160 |  Florida A&M
2989  Spencer Elliott           =  -2.17       79  |   -1.27 2919 |   -0.90 2663 |  -13.71 2657 |  UNCW
2990  Parby Kabamba             =  -2.17       85  |   -1.12 2819 |   -1.05 2799 |  -18.87 2911 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Aaron Powell              =  -2.18      128  |   -1.13 2827 |   -1.05 2802 |  -21.82 3006 |  Weber St.
2992  Jaxon Olvera              =  -2.19      211  |   -0.70 2435 |   -1.48 3032 |  -10.42 2458 |  Portland
2993  Kevin McCarthy            =  -2.19      161  |   -0.96 2689 |   -1.23 2914 |  -15.13 2741 |  Army West Point
2994  Je'kel Cotton             =  -2.20       88  |   -0.02 1670 |   -2.18 3187 |  -28.87 3161 |  Detroit Mercy
2995  Shaedon Simpson           =  -2.20       75  |   -1.48 3028 |   -0.72 2503 |  -27.67 3148 |  Saint Peter's
2996  Yesan Warren              =  -2.20       80  |   -2.03 3169 |   -0.17 1868 |  -25.97 3119 |  Southern Ind.
2997  Quron Elliott             =  -2.20      141  |   -0.50 2226 |   -1.70 3112 |  -15.83 2774 |  Manhattan
2998  Rex Stirling              =  -2.21       79  |   -1.40 2991 |   -0.80 2585 |  -31.97 3186 |  Jacksonville
2999  Quincy Wadley             =  -2.21       67  |   -0.58 2299 |   -1.63 3083 |  -16.06 2786 |  Oklahoma
3000  Myles Parker              =  -2.21      111  |   -1.59 3071 |   -0.62 2388 |  -13.72 2659 |  Marist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Kyle Morgan               =  -2.21      158  |   -1.05 2767 |   -1.16 2871 |  -15.28 2748 |  Winthrop
3002  Jayden Kelsey             =  -2.22      145  |   -0.76 2503 |   -1.46 3024 |  -12.06 2561 |  Binghamton
3003  Marcus Hall               =  -2.22      245  |   -0.60 2321 |   -1.63 3082 |  -13.01 2615 |  Green Bay
3004  Jamyron Keller            =  -2.23      144  |   -1.73 3106 |   -0.49 2265 |  -17.74 2868 |  Louisiana
3005  Ashton Hardaway           =  -2.23       60  |   -1.76 3114 |   -0.46 2227 |  -33.46 3198 |  Coastal Carolina
3006  DJ Davis                  =  -2.23      126  |   -0.61 2343 |   -1.61 3076 |  -26.29 3125 |  Jackson St.
3007  Mike James                =  -2.23      121  |   -0.86 2614 |   -1.37 2979 |  -25.03 3099 |  Alabama St.
3008  Seth Brown                =  -2.24      180  |   -1.50 3034 |   -0.74 2516 |  -20.19 2959 |  Gardner-Webb
3009  Favour Aire               =  -2.25       80  |   -1.42 3002 |   -0.83 2607 |  -32.91 3195 |  Coppin St.
3010  Titas Sargiunas           =  -2.25      251  |   -1.14 2831 |   -1.11 2843 |  -13.68 2655 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Caleb Cameron             =  -2.26      180  |   -0.32 2019 |   -1.93 3159 |  -27.42 3143 |  Mississippi Val.
3012  Kyrell Shaw               =  -2.26      101  |   -1.10 2806 |   -1.16 2869 |  -24.19 3076 |  Morehead St.
3013  Deondrea Lindsey          =  -2.26      126  |   -1.31 2945 |   -0.95 2709 |  -24.46 3082 |  Tennessee St.
3014  Elijah Mitchell           =  -2.26      196  |   -1.70 3096 |   -0.56 2333 |  -24.84 3092 |  Prairie View
3015  Brendan Johnson           =  -2.26      235  |   -2.00 3164 |   -0.26 1986 |  -20.74 2973 |  Coppin St.
3016  KJ Greene                 =  -2.27      255  |   -1.06 2777 |   -1.20 2896 |   -5.89 2083 |  Tulane
3017  Dante Kearse              =  -2.27      144  |   -0.06 1716 |   -2.21 3191 |  -22.51 3032 |  Queens (NC)
3018  Jordan Skyers             =  -2.27      210  |   -1.08 2790 |   -1.19 2891 |  -19.15 2925 |  Norfolk St.
3019  Phillip Tillman           =  -2.28      251  |   -1.96 3151 |   -0.32 2070 |  -21.07 2986 |  ULM
3020  Ty Bevins                 =  -2.28      239  |   -0.53 2257 |   -1.75 3128 |  -21.81 3005 |  Rider


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Mekhi Connor              =  -2.28      149  |   -1.86 3141 |   -0.42 2171 |  -20.15 2958 |  UIW
3022  Pearse McGuinn            =  -2.28      105  |   -0.27 1955 |   -2.01 3168 |  -25.86 3115 |  Stonehill
3023  Josh Townley-Thomas       =  -2.28      105  |   -1.34 2963 |   -0.95 2705 |  -16.60 2810 |  South Dakota
3024  Logan Threatt             =  -2.29       85  |   -1.46 3020 |   -0.83 2610 |  -26.45 3126 |  Denver
3025  Kendall Blue              =  -2.30      145  |   -0.61 2344 |   -1.68 3107 |   -8.98 2354 |  St. Thomas (MN)
3026  Truman Byrne              =  -2.30      190  |   -0.74 2492 |   -1.56 3059 |  -18.37 2887 |  Lipscomb
3027  Tristen Wilson            =  -2.31      242  |   -2.24 3194 |   -0.06 1723 |  -13.27 2629 |  Holy Cross
3028  Jamie Phillips Jr.        =  -2.31      175  |   +0.17 1458 |   -2.48 3214 |  -18.38 2888 |  Jacksonville
3029  Andre Ngomabie            =  -2.31       68  |   -0.73 2465 |   -1.58 3065 |  -28.20 3155 |  South Carolina St.
3030  Nigel Thomas              =  -2.32      116  |   -1.26 2914 |   -1.06 2804 |  -33.14 3196 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Julius Gizzi              =  -2.33      139  |   -0.59 2319 |   -1.73 3124 |  -21.14 2987 |  Bellarmine
3032  Cam Amboree               =  -2.33      101  |   -1.07 2784 |   -1.26 2931 |  -36.44 3210 |  Southern U.
3033  Jon Carroll               =  -2.33      213  |   -1.24 2902 |   -1.08 2830 |   -6.30 2120 |  Drake
3034  Anthony Arrington, Jr.    =  -2.33      180  |   -1.12 2815 |   -1.21 2900 |  -15.14 2742 |  Mount St. Mary's
3035  Taison Chatman            =  -2.33      118  |   -1.68 3091 |   -0.66 2426 |  -10.85 2489 |  Utah
3036  Zach Kraft                =  -2.33      194  |   -0.80 2552 |   -1.54 3048 |   -8.79 2334 |  North Dakota
3037  Jacob Wassler             =  -2.34      190  |   -0.41 2121 |   -1.93 3158 |  -18.48 2889 |  Bellarmine
3038  Shelton Henton            =  -2.35      125  |   -1.22 2891 |   -1.13 2852 |  -13.47 2637 |  Lafayette
3039  Jacoi Hutchinson          =  -2.35      221  |   -1.40 2990 |   -0.95 2715 |  -13.58 2647 |  Troy
3040  Ethan Blackmon            =  -2.35       75  |   -1.55 3054 |   -0.81 2586 |  -18.70 2897 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Teon Tindal               =  -2.36       96  |   -1.25 2908 |   -1.10 2841 |  -21.71 3003 |  South Carolina St.
3042  Tanner Cuff               =  -2.36      133  |   -1.07 2786 |   -1.28 2946 |   -9.55 2399 |  Hawaii
3043  Jess Esso Essis           =  -2.37      145  |   -2.17 3181 |   -0.20 1914 |  -19.35 2935 |  Cal Poly
3044  Juok Riak                 =  -2.37       85  |   -0.85 2608 |   -1.52 3038 |  -29.56 3169 |  Southern Utah
3045  Petar Ivancic             =  -2.37       94  |   -1.48 3027 |   -0.89 2654 |  -13.20 2624 |  CSU Bakersfield
3046  Sean Van Dorn Jr.         =  -2.38       77  |   -0.19 1870 |   -2.19 3188 |  -43.07 3226 |  Southern U.
3047  Mason Porter-Brown        =  -2.38      118  |   -1.13 2823 |   -1.25 2927 |  -11.54 2525 |  Fla. Atlantic
3048  Chase Dawson              =  -2.38      219  |   +0.02 1632 |   -2.40 3209 |  -17.03 2835 |  Morehead St.
3049  Nate Fouts                =  -2.39      200  |   -1.00 2727 |   -1.39 2991 |  -16.84 2829 |  Canisius
3050  Armani Mighty             =  -2.41       60  |   -1.63 3080 |   -0.78 2554 |  -15.24 2746 |  Pittsburgh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Daniel Michelini-Jackson  =  -2.41      167  |   -1.15 2841 |   -1.26 2935 |  -18.74 2905 |  A&M-Corpus Christi
3052  Jo Van Buggenhout         =  -2.41       92  |   -1.57 3066 |   -0.84 2618 |  -21.73 3004 |  Sacred Heart
3053  John Roland               =  -2.41       84  |   -0.76 2510 |   -1.65 3094 |  -23.90 3070 |  William & Mary
3054  Andre Pasha               =  -2.41      213  |   -1.72 3103 |   -0.70 2480 |  -11.62 2534 |  Bryant
3055  Denver Anglin             =  -2.42      215  |   -0.75 2501 |   -1.66 3100 |  -10.09 2437 |  Merrimack
3056  Jacen Holloway            =  -2.42      235  |   -1.98 3157 |   -0.44 2207 |  -10.20 2443 |  Army West Point
3057  Sean Griffin              =  -2.42      104  |   -1.89 3143 |   -0.52 2298 |  -22.78 3038 |  Navy
3058  Jahmari Hamilton-Brown    =  -2.42      103  |   -1.19 2876 |   -1.23 2905 |  -45.42 3228 |  Ark.-Pine Bluff
3059  James Dyson-Merwe         =  -2.42       61  |   -1.15 2846 |   -1.27 2941 |  -29.08 3163 |  Evansville
3060  Olavi Suutela             =  -2.42       85  |   -0.10 1756 |   -2.33 3205 |  -18.70 2898 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Jah-Mel Bruce             =  -2.43      130  |   -1.36 2974 |   -1.07 2814 |  -20.54 2966 |  Nicholls
3062  Ethan Duncan              =  -2.43      147  |   -1.19 2872 |   -1.24 2918 |  -12.69 2590 |  California Baptist
3063  Augustine Ekwe            =  -2.43      234  |   -1.19 2870 |   -1.25 2923 |  -18.94 2917 |  Weber St.
3064  Andrew Nagy               =  -2.44      165  |   -1.49 3031 |   -0.95 2707 |  -17.14 2840 |  North Dakota St.
3065  Rob Diaz III              =  -2.45      240  |   -0.78 2529 |   -1.67 3104 |  -13.23 2626 |  North Dakota St.
3066  Trenton Walters           =  -2.45       91  |   -1.79 3123 |   -0.66 2433 |  -25.39 3109 |  Niagara
3067  Geon Hutchins             =  -2.45      143  |   -1.83 3136 |   -0.62 2390 |  -14.80 2722 |  UNI
3068  Royal Blue Smith          =  -2.46      122  |   -0.54 2267 |   -1.91 3153 |  -10.51 2466 |  Arkansas St.
3069  Jakai Sanders             =  -2.46      145  |   -0.83 2582 |   -1.63 3084 |  -22.36 3026 |  Monmouth
3070  Jude Haigh                =  -2.47      112  |   -1.08 2795 |   -1.39 2995 |  -23.63 3066 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  John St. Germain III      =  -2.48      131  |   -2.38 3202 |   -0.09 1767 |  -20.63 2970 |  Holy Cross
3072  Chris Fields Jr.          =  -2.49      287  |   -0.68 2403 |   -1.81 3135 |  -23.35 3058 |  Oakland
3073  Adam Boyd                 =  -2.49      138  |   -1.59 3070 |   -0.90 2661 |   -9.07 2362 |  Louisiana Tech
3074  Saxby Sunderland          =  -2.50      194  |   -1.42 2999 |   -1.08 2828 |  -28.01 3153 |  Alcorn
3075  Robert Cowherd            =  -2.51      113  |   -0.80 2554 |   -1.71 3114 |  -29.45 3167 |  ULM
3076  Caden Hawkins             =  -2.53       69  |   -0.76 2513 |   -1.76 3130 |  -23.59 3064 |  Southern Ill.
3077  Miles Webb                =  -2.53      162  |   -0.75 2494 |   -1.78 3133 |  -16.61 2811 |  USC Upstate
3078  Roman Miller              =  -2.53       71  |   -0.79 2549 |   -1.74 3127 |  -37.34 3213 |  Stetson
3079  Ben Pearce                =  -2.53      265  |   -1.76 3112 |   -0.77 2549 |  -11.79 2546 |  Manhattan
3080  Jackson Seastrunk         =  -2.54       86  |   -1.01 2732 |   -1.53 3046 |  -21.43 2995 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Coen Collier              =  -2.54      131  |   -2.16 3180 |   -0.38 2133 |  -18.06 2875 |  USC Upstate
3082  Christian Richardson      =  -2.55      122  |   -1.08 2794 |   -1.46 3025 |  -36.55 3211 |  Alcorn
3083  Jalen Griffith            =  -2.55      117  |   -1.51 3040 |   -1.04 2795 |  -26.66 3135 |  Eastern Wash.
3084  Ty Francis                =  -2.56      226  |   -1.77 3118 |   -0.78 2559 |  -15.50 2759 |  Le Moyne
3085  Devon Arlington           =  -2.56      145  |   -1.55 3058 |   -1.01 2772 |  -23.19 3055 |  Stonehill
3086  Langston Reynolds         =  -2.57      189  |   -2.27 3197 |   -0.30 2043 |  -18.21 2879 |  Northern Colo.
3087  Ibrahima Traore           =  -2.57      170  |   -2.22 3192 |   -0.35 2103 |  -12.37 2577 |  Morgan St.
3088  Josiah Dunham             =  -2.58      130  |   -2.11 3177 |   -0.47 2234 |  -23.43 3060 |  Southern Ind.
3089  Tayshaun Wells            =  -2.59      152  |   -0.94 2680 |   -1.64 3090 |  -23.56 3063 |  Gardner-Webb
3090  Braylon Johnson           =  -2.59      110  |   -0.99 2712 |   -1.60 3072 |  -42.05 3225 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Dylan Warlick             =  -2.60      227  |   -1.31 2943 |   -1.29 2951 |  -20.35 2962 |  Weber St.
3092  Deven Bates               =  -2.60       81  |   -1.34 2966 |   -1.26 2936 |  -20.82 2977 |  Louisiana Tech
3093  Xavier Spencer            =  -2.61      201  |   -1.99 3159 |   -0.62 2387 |  -15.95 2780 |  Lindenwood
3094  John Broom                =  -2.61      248  |   +0.29 1327 |   -2.89 3225 |   -8.01 2265 |  Vermont
3095  Justin Page               =  -2.61      143  |   -0.37 2073 |   -2.24 3196 |  -32.29 3190 |  Southern U.
3096  Jayden Moore              =  -2.61      132  |   -1.63 3084 |   -0.98 2746 |  -15.11 2739 |  North Dakota
3097  Manning Shareef           =  -2.61      130  |   -0.89 2640 |   -1.72 3121 |  -22.96 3045 |  Northern Colo.
3098  Khalil Badru              =  -2.62      143  |   -0.46 2178 |   -2.16 3184 |  -13.98 2674 |  Vermont
3099  Julien Smith              =  -2.62       71  |   -3.08 3229 |   +0.46 1048 |  -29.90 3174 |  Mount St. Mary's
3100  Dyllan Thompson           =  -2.63      110  |   -0.70 2438 |   -1.92 3155 |  -25.99 3121 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Kyle Pock                 =  -2.63       72  |   -1.00 2721 |   -1.63 3086 |  -27.20 3142 |  UNI
3102  Caleb Williams            =  -2.64      153  |   -0.78 2531 |   -1.86 3145 |  -21.61 3000 |  Jacksonville
3103  Trent Edwards             =  -2.65      218  |   -2.98 3225 |   +0.33 1210 |  -11.05 2498 |  Morgan St.
3104  Jason Kimbrough Jr.       =  -2.65      241  |   -1.09 2799 |   -1.56 3058 |  -21.94 3011 |  Texas Southern
3105  Godswill Erheriene        =  -2.65      205  |   -1.27 2921 |   -1.38 2986 |  -19.93 2952 |  UIW
3106  Eddie Cooke III           =  -2.66      134  |   -2.41 3203 |   -0.25 1983 |  -24.31 3078 |  Robert Morris
3107  Luke Soden                =  -2.67      198  |   -0.27 1953 |   -2.40 3210 |  -18.88 2913 |  Bucknell
3108  Trevor Hennig             =  -2.67      165  |   -1.07 2778 |   -1.61 3074 |  -11.10 2500 |  ETSU
3109  Xavier Istomin-Monroe     =  -2.70      132  |   -1.32 2954 |   -1.38 2989 |  -30.06 3177 |  Detroit Mercy
3110  Rocco Lamuno              =  -2.71      244  |   -1.04 2762 |   -1.66 3102 |  -18.21 2880 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Brett Wright              =  -2.72      127  |   -0.44 2157 |   -2.28 3200 |  -20.67 2972 |  Long Beach St.
3112  Kahlil Singleton          =  -2.72      164  |   -1.49 3029 |   -1.23 2911 |  -18.54 2890 |  LSU New Orleans
3113  J.C. Riley Jr.            =  -2.73       79  |   -0.62 2355 |   -2.10 3178 |  -31.88 3185 |  Norfolk St.
3114  Victor Vanderstraeten     =  -2.73      290  |   -1.08 2792 |   -1.65 3095 |  -16.98 2833 |  NJIT
3115  Daniel Thomas             =  -2.73      218  |   -0.89 2638 |   -1.84 3140 |  -15.55 2764 |  UNC Asheville
3116  Sadiku Ibine Ayo          =  -2.74      151  |   -1.15 2840 |   -1.59 3071 |  -14.32 2690 |  Iona
3117  Willie Foster             =  -2.74      222  |   -1.50 3033 |   -1.25 2920 |  -16.18 2794 |  Northern Ky.
3118  Steven Huan               =  -2.74       73  |   -2.50 3209 |   -0.24 1962 |  -34.25 3202 |  UMBC
3119  Josiah Coleman            =  -2.75      192  |   -3.80 3232 |   +1.05  462 |   -9.72 2409 |  New Hampshire
3120  Rocco Awad                =  -2.76      170  |   -2.34 3199 |   -0.42 2177 |  -21.42 2993 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  London Maiden             =  -2.77      171  |   -1.54 3052 |   -1.23 2907 |  -25.11 3101 |  Detroit Mercy
3122  JR Bartelus               =  -2.77      151  |   -2.14 3179 |   -0.63 2402 |  -22.54 3033 |  North Florida
3123  Jaylen Wharton            =  -2.77       97  |   -1.39 2986 |   -1.38 2987 |  -37.58 3214 |  Prairie View
3124  Nikk Williams             =  -2.78      127  |   -1.97 3155 |   -0.81 2587 |  -29.41 3166 |  Jackson St.
3125  Devin Davenport           =  -2.78       96  |   -1.15 2842 |   -1.63 3088 |  -41.44 3224 |  Eastern Ill.
3126  Devin Booker              =  -2.83      152  |   -1.38 2982 |   -1.45 3018 |  -16.56 2809 |  La Salle
3127  Everett Barnes            =  -2.84      116  |   -1.81 3131 |   -1.03 2786 |  -25.90 3117 |  Loyola Maryland
3128  Noah Limol                =  -2.84       79  |   -1.45 3013 |   -1.39 2996 |  -29.52 3168 |  Mount St. Mary's
3129  Cole Farrell              =  -2.85      173  |   -1.98 3158 |   -0.87 2637 |  -19.61 2941 |  Niagara
3130  Chris Arias               =  -2.85      200  |   -0.55 2274 |   -2.30 3203 |  -14.04 2676 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Tory James Jr.            =  -2.86      140  |   -1.66 3086 |   -1.20 2892 |  -32.21 3189 |  Mississippi Val.
3132  Nassim Mashhour           =  -2.87      283  |   -0.85 2610 |   -2.01 3167 |  -24.25 3077 |  Oakland
3133  Deraje Agbaosi            =  -2.87      183  |   -2.44 3206 |   -0.43 2194 |  -19.48 2938 |  Mercyhurst
3134  Nick Jones                =  -2.89       95  |   -1.47 3024 |   -1.42 3008 |  -25.94 3118 |  LSU New Orleans
3135  Gabriel Martinez          =  -2.90      178  |   -1.17 2856 |   -1.73 3123 |  -30.03 3176 |  Mississippi Val.
3136  Josh Pratt                =  -2.90      157  |   -1.91 3146 |   -0.99 2757 |   -4.59 1981 |  Columbia
3137  Jermaine Coleman          =  -2.91      101  |   -1.62 3076 |   -1.29 2949 |  -27.54 3145 |  Youngstown St.
3138  Tyrell Bowles             =  -2.91      198  |   -2.85 3223 |   -0.06 1716 |  -16.70 2821 |  LIU
3139  Aaron Hall                =  -2.91       92  |   -2.17 3184 |   -0.74 2518 |  -37.73 3216 |  Southern U.
3140  Treven Raymon             =  -2.93      106  |   -1.79 3127 |   -1.14 2855 |  -24.90 3096 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Bahsil Laster             =  -2.93      207  |   -1.11 2812 |   -1.82 3138 |  -21.66 3001 |  Norfolk St.
3142  Joshua DeCady             =  -2.93      180  |   -1.60 3074 |   -1.33 2964 |  -13.99 2675 |  Hofstra
3143  Jinwoo Kim                =  -2.95      239  |   -1.47 3023 |   -1.48 3031 |  -14.54 2704 |  Navy
3144  Nathan Ojukwu             =  -2.95      108  |   -0.80 2557 |   -2.15 3183 |  -27.55 3146 |  Northwestern St.
3145  Dorian McMillian          =  -2.97      245  |   -2.19 3185 |   -0.77 2550 |  -22.22 3021 |  Jackson St.
3146  Kaden Rickard             =  -2.98      110  |   -1.50 3035 |   -1.48 3030 |  -13.04 2616 |  Kennesaw St.
3147  Jackson Furman            =  -2.98      167  |   -1.31 2944 |   -1.67 3105 |  -21.93 3009 |  Southeastern La.
3148  Antonio Baker Jr.         =  -2.99       96  |   -1.00 2728 |   -1.99 3166 |  -37.64 3215 |  Florida A&M
3149  Kenneth Chime             =  -2.99      171  |   -0.89 2636 |   -2.11 3179 |  -23.51 3062 |  West Ga.
3150  Tymias Williams           =  -3.00      206  |   -1.13 2828 |   -1.86 3144 |  -28.65 3159 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Ayden Carter              =  -3.00      169  |   -0.27 1957 |   -2.73 3222 |  -25.38 3108 |  Detroit Mercy
3152  Trey Perry                =  -3.03      206  |   -1.77 3117 |   -1.26 2933 |  -16.52 2807 |  Coastal Carolina
3153  Flash Burton              =  -3.04      214  |   -2.25 3195 |   -0.79 2568 |  -21.30 2991 |  UMBC
3154  Darrion Sutton            =  -3.05      140  |   -1.15 2839 |   -1.90 3151 |  -24.42 3080 |  Southeast Mo. St.
3155  Jayme Mitchell Jr.        =  -3.05      147  |   -2.34 3200 |   -0.71 2496 |  -22.81 3039 |  Hampton
3156  Preist Ryan               =  -3.06      261  |   -1.96 3152 |   -1.10 2834 |  -16.25 2799 |  Canisius
3157  Tayvion Tangiora          =  -3.09       72  |   -1.63 3081 |   -1.46 3022 |  -38.26 3217 |  Morehead St.
3158  Tai Hamilton              =  -3.10      100  |   -1.87 3142 |   -1.23 2906 |  -28.37 3157 |  Winthrop
3159  Armari Carraway           =  -3.10       97  |   -1.19 2868 |   -1.91 3152 |  -31.59 3183 |  Chicago St.
3160  Andrew Crawford           =  -3.10      158  |   -2.61 3218 |   -0.49 2260 |  -22.75 3037 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Kaden Stuckey             =  -3.12      109  |   -0.98 2705 |   -2.14 3182 |  -32.69 3194 |  Le Moyne
3162  Drew McKenna              =  -3.14      169  |   -3.46 3230 |   +0.32 1220 |  -14.81 2724 |  New Hampshire
3163  Kehlin Farooq             =  -3.15      206  |   -0.52 2246 |   -2.63 3217 |  -25.30 3105 |  Texas Southern
3164  Dani Pounds               =  -3.15      107  |   -2.23 3193 |   -0.92 2677 |  -26.54 3130 |  Louisiana
3165  Davius Loury              =  -3.16      101  |   -1.71 3099 |   -1.45 3019 |  -32.13 3188 |  Chicago St.
3166  Ken Walker                =  -3.16      107  |   -1.83 3134 |   -1.33 2965 |  -27.76 3149 |  Saint Peter's
3167  Ta'Zir Smith              =  -3.17      153  |   -2.10 3176 |   -1.07 2816 |  -24.86 3093 |  Robert Morris
3168  Alvin Cole                =  -3.18      182  |   -2.62 3219 |   -0.56 2332 |  -26.61 3133 |  UMES
3169  Tanner Vogel              =  -3.18      149  |   -0.93 2667 |   -2.25 3199 |  -35.91 3207 |  Eastern Ill.
3170  Gabe Pickens              =  -3.19       90  |   -0.82 2575 |   -2.37 3208 |  -28.36 3156 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Mark Butler               =  -3.19      215  |   -2.05 3172 |   -1.14 2859 |  -26.60 3132 |  Rider
3172  Chas Lewless              =  -3.20      186  |   -2.21 3188 |   -1.00 2760 |  -22.11 3017 |  West Ga.
3173  Matt Anglo                =  -3.21      131  |   -1.25 2904 |   -1.96 3163 |  -34.41 3203 |  Mississippi Val.
3174  Aidan Richard             =  -3.21      259  |   -2.72 3221 |   -0.49 2258 |  -15.31 2751 |  Holy Cross
3175  Braylhan Thomas           =  -3.24      154  |   -1.67 3090 |   -1.56 3061 |  -32.34 3191 |  Alcorn
3176  Jhace Johnson             =  -3.24      172  |   -1.63 3082 |   -1.61 3075 |  -18.63 2894 |  Central Conn. St.
3177  Taj Bryant                =  -3.26      135  |   -3.01 3226 |   -0.24 1964 |  -33.94 3200 |  Wagner
3178  Cahmai Crosby             =  -3.27      188  |   -1.61 3075 |   -1.66 3097 |  -20.96 2982 |  Omaha
3179  Vince Buzelis             =  -3.30      234  |   -1.36 2973 |   -1.94 3160 |  -10.33 2452 |  South Dakota
3180  Warren Marshall IV        =  -3.30      166  |   -1.83 3135 |   -1.47 3028 |  -29.79 3170 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Khalil Farmer             =  -3.31      242  |   -1.24 2899 |   -2.07 3172 |  -24.80 3090 |  Rider
3182  Lance Stone               =  -3.32      177  |   -0.97 2702 |   -2.35 3206 |  -26.88 3138 |  Detroit Mercy
3183  Brandon Weston            =  -3.32      153  |   -1.94 3150 |   -1.38 2985 |  -17.32 2850 |  Southern Miss.
3184  Calvin Sirmans            =  -3.32      221  |   -1.02 2738 |   -2.31 3204 |  -31.66 3184 |  Alcorn
3185  Jackson Skipper           =  -3.33      151  |   -1.28 2927 |   -2.05 3171 |  -24.66 3086 |  Gardner-Webb
3186  Mario Tatum, Jr.          =  -3.34      259  |   -1.17 2853 |   -2.17 3186 |  -18.95 2918 |  NJIT
3187  Killian Gribben           =  -3.35      143  |   -2.37 3201 |   -0.98 2745 |  -22.00 3014 |  Maine
3188  John Kelly                =  -3.35      194  |   -2.17 3182 |   -1.18 2881 |  -22.90 3043 |  NJIT
3189  Ben Kalonji               =  -3.37      159  |   -2.00 3162 |   -1.37 2976 |  -24.12 3073 |  Chicago St.
3190  Jalen Brown               =  -3.39      115  |   -1.56 3062 |   -1.83 3139 |  -29.36 3165 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Carter Berg-McLean        =  -3.41      181  |   -2.05 3170 |   -1.36 2975 |  -20.53 2965 |  Loyola Maryland
3192  Nicholas McLean           =  -3.42      140  |   -1.31 2947 |   -2.11 3180 |  -26.51 3129 |  Queens (NC)
3193  Elijah Elliott            =  -3.43      169  |   -1.33 2959 |   -2.10 3177 |  -21.47 2996 |  North Florida
3194  B.J. Davis-Ray            =  -3.43      233  |   -2.05 3171 |   -1.38 2990 |  -17.27 2847 |  Northern Ky.
3195  Rayvon Griffith           =  -3.50      155  |   -0.26 1948 |   -3.24 3230 |  -24.48 3083 |  Cleveland St.
3196  Devin Ceaser              =  -3.50      176  |   -2.47 3207 |   -1.04 2792 |  -23.17 3052 |  UMBC
3197  Juaquin Dixon             =  -3.51      140  |   -2.17 3183 |   -1.34 2969 |  -26.91 3139 |  West Ga.
3198  Danny Stephens            =  -3.55      200  |   -2.48 3208 |   -1.07 2817 |  -16.43 2803 |  Western Ill.
3199  Dayjaun Anderson          =  -3.55      295  |   -1.46 3017 |   -2.09 3176 |  -21.97 3013 |  ULM
3200  Trey Thomas               =  -3.56      219  |   -1.71 3101 |   -1.85 3141 |  -29.89 3173 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Saadiq Moore              =  -3.60      151  |   -2.22 3191 |   -1.38 2984 |  -30.81 3180 |  UMES
3202  CJ Smith                  =  -3.60      196  |   -1.79 3124 |   -1.81 3137 |  -39.35 3218 |  Ark.-Pine Bluff
3203  Bryan Akanmu              =  -3.62       68  |   -1.19 2875 |   -2.43 3212 |  -47.02 3230 |  Chicago St.
3204  Tyler Spratt              =  -3.64      208  |   -1.52 3047 |   -2.11 3181 |  -26.46 3127 |  Detroit Mercy
3205  Jalen Tatum               =  -3.65      254  |   -2.26 3196 |   -1.39 2994 |  -36.15 3209 |  Ark.-Pine Bluff
3206  Pavle Stosic              =  -3.72      110  |   -1.64 3085 |   -2.08 3174 |  -34.64 3204 |  FDU
3207  James Jones               =  -3.74      171  |   -2.21 3189 |   -1.53 3045 |  -21.16 2988 |  Central Conn. St.
3208  Patrick O'Brien           =  -3.78      153  |   -2.94 3224 |   -0.84 2617 |  -28.05 3154 |  Bucknell
3209  Bryce Baker               =  -3.80      264  |   -1.14 2834 |   -2.65 3218 |  -26.00 3122 |  Rider
3210  Jai’chaunn Hayes          =  -3.81      196  |   -1.94 3149 |   -1.87 3148 |  -39.83 3220 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Josh Powell               =  -3.82      128  |   -1.97 3156 |   -1.85 3143 |  -39.56 3219 |  Alcorn
3212  Clarence Massamba         =  -3.85      145  |   -2.42 3205 |   -1.43 3010 |  -15.74 2769 |  UC Davis
3213  Grant Whitaker            =  -3.86      115  |   -1.19 2874 |   -2.66 3219 |  -34.23 3201 |  Bellarmine
3214  Jordan Muller             =  -3.94      209  |   -1.96 3153 |   -1.97 3164 |  -14.64 2712 |  California Baptist
3215  Malek Robinson            =  -3.96      216  |   -1.67 3089 |   -2.28 3201 |  -22.41 3028 |  Chicago St.
3216  Ries Naugle               =  -3.99      238  |   -1.74 3108 |   -2.25 3198 |  -16.84 2830 |  USC Upstate
3217  Daniel Dormu              =  -4.03      179  |   -1.79 3125 |   -2.24 3195 |  -33.94 3199 |  Southern U.
3218  Trenton Ruth              =  -4.06      160  |   -2.02 3168 |   -2.03 3170 |  -29.13 3164 |  Stonehill
3219  Jesse Mcintosh            =  -4.07      121  |   -0.21 1894 |   -3.86 3232 |  -26.87 3137 |  William & Mary
3220  Jaden Kempson             =  -4.19      211  |   -2.59 3216 |   -1.60 3073 |  -29.95 3175 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Marqueas Bell             =  -4.22      174  |   -1.78 3121 |   -2.44 3213 |  -25.08 3100 |  Southeast Mo. St.
3222  Jahseem Felton            =  -4.24      135  |   -2.01 3166 |   -2.23 3193 |  -41.13 3223 |  Alcorn
3223  Karris Bilal              =  -4.25      275  |   -2.54 3215 |   -1.71 3117 |  -24.44 3081 |  Texas Southern
3224  Kalli Johnson             =  -4.30      147  |   -1.76 3111 |   -2.55 3216 |  -45.25 3227 |  Ark.-Pine Bluff
3225  Micah Bell                =  -4.31      158  |   -2.60 3217 |   -1.71 3119 |  -35.65 3206 |  Prairie View
3226  Clinton Efinda            =  -4.46      261  |   -1.73 3105 |   -2.74 3223 |  -19.63 2943 |  Canisius
3227  Jaden Miller              =  -4.50      153  |   -1.10 2805 |   -3.40 3231 |  -41.10 3222 |  Eastern Ill.
3228  Ma'Kye Taylor             =  -4.67      196  |   -3.04 3227 |   -1.62 3081 |  -36.62 3212 |  Alcorn
3229  MACALEAB.RICH             =  -4.72      139  |   -2.51 3211 |   -2.21 3190 |  -46.78 3229 |  Ark.-Pine Bluff
3230  Markus Blackwell          =  -4.98       77  |   -3.06 3228 |   -1.91 3154 |  -62.14 3232 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 November 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3231  Daisean Williford         =  -5.25      212  |   -2.53 3214 |   -2.72 3221 |  -32.01 3187 |  Florida A&M
3232  Creed Williamson          =  -6.52      227  |   -3.58 3231 |   -2.94 3226 |  -47.39 3231 |  Ark.-Pine Bluff
```
