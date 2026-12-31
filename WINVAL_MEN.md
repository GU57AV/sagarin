# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-30. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 30 Wednesday, 2340 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 105+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.6 points
per 40 minutes; pace = 69.7 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Motiejus Krivas           =  +7.70      422  |   +4.59    4 |   +3.11   18 |  +26.11   50 |  Arizona
   2  Tyler Tanner              =  +7.35      440  |   +3.32   31 |   +4.03    3 |  +32.87    8 |  Vanderbilt
   3  Andrej Stojakovic         =  +6.57      371  |   +5.46    1 |   +1.11  597 |  +29.67   25 |  Illinois
   4  Quentin Coleman           =  +6.49      362  |   +5.05    3 |   +1.45  398 |  +29.06   29 |  Illinois
   5  Austin Goosby             =  +6.37      401  |   +2.70  105 |   +3.67    5 |  +29.95   21 |  Texas
   6  Quinn Ellis               =  +6.31      520  |   +3.49   22 |   +2.83   32 |  +17.14  293 |  St. John's (NY)
   7  Caleb Holt                =  +6.29      436  |   +3.66   20 |   +2.63   55 |  +23.22  105 |  Arizona
   8  Pryce Sandfort            =  +6.26      432  |   +5.18    2 |   +1.08  626 |  +26.71   45 |  Nebraska
   9  Dedan Thomas Jr.          =  +6.14      429  |   +3.45   27 |   +2.70   47 |  +23.57   99 |  Houston
  10  Narcisse Ngoy             =  +5.91      231  |   +2.36  160 |   +3.55    9 |  +33.60    5 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Brady Koehler             =  +5.85      437  |   +4.01    9 |   +1.84  211 |  +18.44  242 |  Notre Dame
  12  Jaylen Petty              =  +5.84      405  |   +3.08   47 |   +2.76   39 |  +25.69   57 |  UCLA
  13  Ben Henshall              =  +5.82      348  |   +2.88   76 |   +2.94   26 |  +27.73   40 |  Ole Miss
  14  Donovan Dent              =  +5.80      488  |   +2.99   59 |   +2.81   35 |  +23.37  102 |  LSU
  15  Dallin Hall               =  +5.72      467  |   +4.15    7 |   +1.57  336 |  +25.17   66 |  Utah St.
  16  Mason Falslev             =  +5.70      455  |   +3.90   14 |   +1.81  220 |  +25.52   60 |  Utah St.
  17  Cayden Boozer             =  +5.65      336  |   +2.84   81 |   +2.82   34 |  +21.99  131 |  Duke
  18  Shelton Henderson         =  +5.61      447  |   +1.82  343 |   +3.79    4 |  +25.22   64 |  Miami (FL)
  19  Tre White                 =  +5.58      426  |   +2.87   78 |   +2.71   44 |  +20.49  172 |  Kansas
  20  Johann Grünloh            =  +5.49      419  |   +2.02  263 |   +3.47   10 |  +22.61  119 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Adam Clark                =  +5.48      435  |   +3.00   55 |   +2.48   74 |  +24.45   73 |  Ole Miss
  22  Tomislav Ivisic           =  +5.47      318  |   +3.99   11 |   +1.48  383 |  +31.09   13 |  Illinois
  23  Zavier Zens               =  +5.46      292  |   +3.67   19 |   +1.80  222 |  +30.20   19 |  Illinois
  24  Nikola Kusturica          =  +5.43      416  |   +2.61  119 |   +2.82   33 |  +24.38   74 |  UCLA
  25  Robert Wright III         =  +5.43      316  |   +3.76   18 |   +1.66  286 |  +24.10   80 |  BYU
  26  Pavle Nikolic             =  +5.41      230  |   +2.77   94 |   +2.64   53 |  +31.50   12 |  Murray St.
  27  Coen Carr                 =  +5.37      308  |   +2.91   71 |   +2.46   76 |  +24.36   75 |  Michigan St.
  28  Tre Singleton             =  +5.34      405  |   +1.77  363 |   +3.57    8 |  +24.50   72 |  Iowa St.
  29  Royce Parham              =  +5.31      398  |   +2.69  106 |   +2.63   56 |  +20.69  167 |  Marquette
  30  Jermaine O'Neal Jr.       =  +5.29      186  |   +2.60  123 |   +2.69   48 |  +35.49    2 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Darren Harris             =  +5.19      392  |   +4.22    6 |   +0.97  690 |  +26.26   49 |  Indiana
  32  Tounde Yessoufou          =  +5.19      419  |   +1.58  451 |   +3.61    7 |  +17.85  266 |  St. John's (NY)
  33  Jaeden Mustaf             =  +5.19      345  |   +2.58  126 |   +2.61   60 |  +27.21   42 |  Indiana
  34  Ethan Brown               =  +5.15      374  |   +2.61  120 |   +2.54   65 |  +27.73   39 |  Illinois
  35  Brayden Shorter           =  +5.14      344  |   +2.43  153 |   +2.71   45 |  +26.95   44 |  Murray St.
  36  Cale Jacobsen             =  +5.02      366  |   +1.56  458 |   +3.46   12 |  +25.70   56 |  Nebraska
  37  Jeremy Fears Jr.          =  +5.01      409  |   +2.64  116 |   +2.37   83 |  +20.35  179 |  Michigan St.
  38  Kashie Natt               =  +4.98      392  |   +3.48   25 |   +1.50  373 |  +20.98  160 |  Oklahoma St.
  39  Urban Klavzar             =  +4.92      315  |   +3.01   54 |   +1.91  183 |  +23.59   96 |  Florida
  40  Matas Vokietaitis         =  +4.86      379  |   +2.07  242 |   +2.79   36 |  +27.90   38 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Samet Yigitoglu           =  +4.85      279  |   +1.97  290 |   +2.88   29 |  +29.71   24 |  Indiana
  42  Thomas Haugh              =  +4.84      436  |   +3.90   13 |   +0.94  719 |  +18.88  229 |  Florida
  43  Josh Clark                =  +4.82      192  |   +2.98   60 |   +1.84  212 |  +29.94   22 |  Marquette
  44  John Mobley Jr.           =  +4.81      489  |   +3.84   17 |   +0.98  686 |  +12.65  520 |  Ohio St.
  45  Joseph Tugler             =  +4.81      350  |   +3.06   49 |   +1.75  246 |  +22.44  122 |  Houston
  46  Miles Heide               =  +4.78      270  |   +1.76  366 |   +3.02   20 |  +22.32  125 |  Virginia Tech
  47  Brent Bland               =  +4.78      230  |   +2.91   72 |   +1.87  197 |  +32.61    9 |  Miami (FL)
  48  Tamin Lipsey              =  +4.77      423  |   +0.10 1579 |   +4.67    1 |  +23.91   89 |  Iowa St.
  49  Jalil Bethea              =  +4.72      306  |   +2.06  252 |   +2.66   49 |  +23.19  106 |  Pittsburgh
  50  Asim Djulovic             =  +4.71      391  |   +2.99   57 |   +1.72  259 |  +14.72  409 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  JJ Andrews                =  +4.71      297  |   +1.94  299 |   +2.77   37 |  +21.78  138 |  Arkansas
  52  Isaac Asuma               =  +4.70      413  |   +2.34  163 |   +2.36   85 |  +19.14  218 |  Minnesota
  53  Kur Teng                  =  +4.68      217  |   +3.48   23 |   +1.20  532 |  +27.95   37 |  Michigan St.
  54  Jalen Cox                 =  +4.68      204  |   +1.53  480 |   +3.15   17 |  +30.79   14 |  Southern California
  55  Chase Foster              =  +4.68      414  |   +2.93   65 |   +1.74  248 |  +19.83  195 |  Pittsburgh
  56  Braylon Mullins           =  +4.66      365  |   +3.44   28 |   +1.22  520 |  +18.23  248 |  UConn
  57  Braden Huff               =  +4.66      346  |   +2.51  140 |   +2.15  120 |  +12.42  536 |  Gonzaga
  58  Jake Hall                 =  +4.66      434  |   +2.09  237 |   +2.57   61 |  +12.27  547 |  New Mexico
  59  Cruz Davis                =  +4.65      398  |   +1.04  764 |   +3.61    6 |  +20.29  180 |  Texas Tech
  60  Trevan Leonhardt          =  +4.64      244  |   +2.92   69 |   +1.72  258 |  +33.32    7 |  Nebraska


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Tae Simmons               =  +4.64      307  |   +3.25   36 |   +1.38  432 |  +17.43  282 |  San Diego St.
  62  Baba Oladotun             =  +4.58      269  |   +1.64  413 |   +2.94   27 |  +18.16  253 |  Maryland
  63  Caleb Gaskins             =  +4.58      311  |   +1.42  537 |   +3.15   16 |  +30.74   15 |  Miami (FL)
  64  Brandon Williams          =  +4.57      227  |   +2.32  167 |   +2.25  107 |  +33.57    6 |  UCLA
  65  Jamichael Stillwell       =  +4.56      277  |   +1.83  340 |   +2.73   42 |  +24.09   82 |  Texas Tech
  66  Lovro Urbiha              =  +4.56      377  |   +2.81   87 |   +1.75  241 |  +19.21  216 |  George Washington
  67  Thijs De Ridder           =  +4.52      387  |   +2.81   88 |   +1.71  266 |  +22.09  127 |  Virginia
  68  Ilias Kamardine           =  +4.50      395  |   +2.02  266 |   +2.49   72 |  +24.11   79 |  Ole Miss
  69  Joe Philon III            =  +4.50      280  |   +2.75   98 |   +1.75  247 |  +28.65   33 |  UCLA
  70  Ryan Moesch               =  +4.49      422  |   +2.15  216 |   +2.34   92 |  +20.01  184 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Lincoln Williams          =  +4.49      231  |   +3.85   16 |   +0.65  970 |  +29.53   27 |  Illinois
  72  Michael Ruzic             =  +4.46      320  |   +2.83   84 |   +1.63  303 |  +25.35   63 |  LSU
  73  Jayden Ross               =  +4.42      383  |   +2.16  215 |   +2.27  104 |  +17.83  267 |  UConn
  74  Isaiah Johnson            =  +4.41      415  |   +2.33  164 |   +2.08  137 |  +24.05   83 |  Texas
  75  Bryce Lindsay             =  +4.37      336  |   +2.88   77 |   +1.49  378 |  +24.09   81 |  Indiana
  76  Robert Fields             =  +4.35      326  |   +2.77   95 |   +1.57  331 |  +23.38  101 |  Texas St.
  77  John Blackwell            =  +4.32      388  |   +2.42  155 |   +1.90  185 |  +17.81  268 |  Duke
  78  JJ Mandaquit              =  +4.30      453  |   +1.79  353 |   +2.51   70 |  +18.74  234 |  Arizona
  79  Chandler Bing             =  +4.30      353  |   +2.54  135 |   +1.76  238 |  +30.24   18 |  Vanderbilt
  80  Dovydas Butka             =  +4.29      463  |   +2.10  233 |   +2.19  115 |  +12.84  512 |  Boise St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Jesse McCulloch           =  +4.29      120  |   +2.52  136 |   +1.76  233 |  +35.12    3 |  Michigan St.
  82  Elijah Perryman           =  +4.27      252  |   +2.50  143 |   +1.77  232 |  +25.76   53 |  Cincinnati
  83  Amari Allen               =  +4.26      424  |   +2.96   61 |   +1.30  474 |   +7.36  915 |  Alabama
  84  Cooper Koch               =  +4.26      359  |   +2.41  157 |   +1.84  208 |  +19.32  211 |  Iowa
  85  Kevair Kennedy            =  +4.24      462  |   +3.19   40 |   +1.05  642 |  +16.41  324 |  Wake Forest
  86  Peter Bandelj             =  +4.23      340  |   +1.47  512 |   +2.77   38 |  +17.09  295 |  Nevada
  87  Tyran Stokes              =  +4.22      314  |   +1.76  367 |   +2.46   75 |  +19.94  188 |  Kansas
  88  Seydou Traore             =  +4.22      280  |   +2.80   89 |   +1.42  412 |  +23.71   95 |  West Virginia
  89  Jeremy Dent-Smith         =  +4.22      435  |   +3.88   15 |   +0.34 1274 |  +12.59  525 |  Saint Mary's (CA)
  90  Mo Dioubate               =  +4.22      346  |   +2.63  117 |   +1.59  318 |  +23.96   87 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Jacob Walker              =  +4.20      379  |   +2.09  236 |   +2.11  129 |  +19.95  186 |  Oklahoma St.
  92  Brandon Benjamin          =  +4.20      284  |   +1.50  494 |   +2.70   46 |  +23.03  110 |  Boston College
  93  Jordan Scott              =  +4.18      341  |   +1.68  401 |   +2.50   71 |  +19.13  220 |  Michigan St.
  94  Trevin Jirak              =  +4.16      275  |   +2.65  114 |   +1.51  361 |  +22.97  111 |  Iowa
  95  Zak Smrekar               =  +4.16      417  |   +2.51  138 |   +1.65  294 |  +17.21  291 |  Boston College
  96  Paul Djobet               =  +4.14      398  |   +2.25  188 |   +1.89  189 |  +21.20  157 |  Texas St.
  97  Leon Bond III             =  +4.14      242  |   +0.67 1031 |   +3.47   11 |  +26.66   46 |  Iowa St.
  98  Adrien Stevens            =  +4.11      367  |   +2.67  110 |   +1.44  400 |  +19.22  215 |  Marquette
  99  Martin Somerville         =  +4.11      300  |   +2.75  100 |   +1.35  448 |  +24.21   78 |  West Virginia
 100  Alex Condon               =  +4.09      392  |   +2.10  235 |   +1.98  161 |  +19.32  210 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Moustapha Thiam           =  +4.08      254  |   +2.57  128 |   +1.51  367 |  +16.43  322 |  Michigan
 102  Sananda Fru               =  +4.08      326  |   +0.91  852 |   +3.17   15 |  +21.26  153 |  Marquette
 103  Gavin Hightower           =  +4.07      255  |   -0.22 1916 |   +4.29    2 |  +17.67  274 |  Providence
 104  Tyler Tejada              =  +4.05      371  |   +2.00  272 |   +2.05  142 |  +20.75  166 |  Cincinnati
 105  Kael Combs                =  +4.05      267  |   +2.89   74 |   +1.16  561 |  +21.57  144 |  Iowa
 106  Corey Hadnot II           =  +4.04      258  |   +1.73  379 |   +2.31   98 |  +25.18   65 |  Houston
 107  Blake Barkley             =  +4.04      283  |   +2.16  214 |   +1.88  193 |  +18.90  228 |  Grand Canyon
 108  Chase McCarty             =  +4.04      252  |   +1.30  598 |   +2.74   41 |  +22.80  113 |  Houston
 109  Latrell Allmond           =  +4.03      222  |   +1.99  281 |   +2.04  147 |  +26.06   51 |  Oklahoma St.
 110  Jalen Shelley             =  +4.03      366  |   +2.65  113 |   +1.38  438 |  +21.87  134 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Sam Lewis                 =  +4.02      395  |   +1.99  276 |   +2.03  150 |  +20.85  164 |  Virginia
 112  David Punch               =  +4.02      398  |   +3.28   32 |   +0.74  887 |  +25.07   67 |  Texas
 113  Tyler Betsey              =  +4.01      391  |   +2.52  137 |   +1.49  381 |  +17.97  260 |  BYU
 114  Somto Cyril               =  +4.00      315  |   +2.22  199 |   +1.78  224 |  +26.96   43 |  Miami (FL)
 115  J.P. Estrella             =  +3.97      338  |   +3.27   34 |   +0.70  916 |  +11.84  565 |  Michigan
 116  Chance Mallory            =  +3.96      377  |   +2.91   73 |   +1.05  643 |  +20.45  173 |  Virginia
 117  Derek Dixon               =  +3.94      467  |   +1.89  318 |   +2.06  141 |  +18.15  254 |  Arizona
 118  Eric Dailey Jr.           =  +3.94      392  |   +1.80  352 |   +2.14  122 |  +22.96  112 |  UCLA
 119  Jacob Cofie               =  +3.93      345  |   +1.41  544 |   +2.52   68 |  +18.83  232 |  Southern California
 120  Mike McNair, Jr.          =  +3.92      365  |   +2.22  200 |   +1.70  270 |  +12.41  537 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Thomas Dowd               =  +3.92      348  |   +0.52 1169 |   +3.40   13 |  +21.26  154 |  Auburn
 122  Layden Blocker            =  +3.92      386  |   +1.05  751 |   +2.86   30 |  +15.84  351 |  DePaul
 123  Adonis Ratliff            =  +3.91      280  |   +2.19  206 |   +1.72  255 |  +22.04  129 |  Southern California
 124  Alijah Arenas             =  +3.91      447  |   +1.99  282 |   +1.92  180 |  +15.70  357 |  Southern California
 125  Ben Hammond               =  +3.90      407  |   +2.19  205 |   +1.71  267 |  +17.05  301 |  Virginia Tech
 126  Keanu Dawes               =  +3.90      307  |   +1.97  288 |   +1.92  179 |  +21.35  149 |  Kansas
 127  Brenen Lorient            =  +3.88      304  |   +2.58  125 |   +1.30  482 |  +20.85  163 |  West Virginia
 128  DeWayne Brown II          =  +3.87      375  |   +1.22  640 |   +2.65   50 |  +14.76  407 |  Tennessee
 129  Tyshawn Archie            =  +3.87      211  |   +1.55  466 |   +2.32   97 |  +31.69   11 |  Texas A&M
 130  Damarion Dennis           =  +3.85      271  |   +0.96  814 |   +2.90   28 |  +25.39   62 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Arafan Diane              =  +3.84      214  |   +1.94  298 |   +1.90  186 |  +27.53   41 |  Houston
 132  Leroy Blyden Jr.          =  +3.83      416  |   +1.20  653 |   +2.63   54 |  +18.19  252 |  Kansas
 133  Ace Glass III             =  +3.83      344  |   +2.06  251 |   +1.77  229 |  +30.24   17 |  Vanderbilt
 134  Abass Bodija              =  +3.83      317  |   +1.18  664 |   +2.64   52 |  +14.59  416 |  Fordham
 135  Aiden Sherrell            =  +3.83      375  |   +2.32  168 |   +1.51  369 |  +25.55   59 |  Indiana
 136  Jamichael Davis           =  +3.82      276  |   +3.02   51 |   +0.79  836 |  +20.40  175 |  Rutgers
 137  Sadiq White Jr.           =  +3.81      308  |   +1.99  277 |   +1.82  218 |  +20.52  170 |  Syracuse
 138  Trey Kaufman-Renn         =  +3.81      379  |   +1.49  506 |   +2.33   94 |  +19.07  224 |  Kansas
 139  Quentin Jones             =  +3.81      448  |   +3.16   43 |   +0.66  953 |  +13.84  454 |  Saint Louis
 140  Miles Sadler              =  +3.81      389  |   +2.82   86 |   +0.99  679 |  +19.93  189 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Luke Almodovar            =  +3.81      351  |   +3.08   46 |   +0.72  900 |   +9.54  730 |  Memphis
 142  Jackson McAndrew          =  +3.80      304  |   +3.28   33 |   +0.53 1078 |  +12.93  503 |  Creighton
 143  Josh Hubbard              =  +3.79      461  |   +2.23  196 |   +1.56  341 |  +12.44  535 |  Mississippi St.
 144  Jackson Shelstad          =  +3.78      468  |   +1.42  541 |   +2.36   84 |   +9.38  744 |  Louisville
 145  Sebastian Williams-Adams  =  +3.77      334  |   +2.13  219 |   +1.64  299 |  +29.90   23 |  Vanderbilt
 146  Junior County             =  +3.76      225  |   +2.11  232 |   +1.66  291 |  +20.96  161 |  UConn
 147  Anthony Robinson II       =  +3.75      291  |   +1.71  387 |   +2.04  149 |  +16.77  312 |  Florida St.
 148  Berke Buyuktuncel         =  +3.74      346  |   +2.32  169 |   +1.42  409 |  +29.01   30 |  Vanderbilt
 149  Chance Gladden            =  +3.74      358  |   +3.45   26 |   +0.29 1345 |  +14.30  430 |  San Diego St.
 150  Brandon Bass Jr.          =  +3.73      283  |   +2.56  130 |   +1.17  552 |  +18.20  250 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Flory Bidunga             =  +3.70      408  |   +2.50  142 |   +1.20  533 |  +10.07  692 |  Louisville
 152  Benjamin Bill             =  +3.69      334  |   +2.55  132 |   +1.14  575 |  +13.13  490 |  St. Bonaventure
 153  Ivan Kharchenkov          =  +3.67      369  |   +2.67  109 |   +1.00  667 |  +18.05  257 |  Arizona
 154  Santiago Trouet           =  +3.67      274  |   +1.63  420 |   +2.04  146 |  +25.72   55 |  Ole Miss
 155  Joel Foxwell              =  +3.66      481  |   +1.70  391 |   +1.96  169 |  +14.88  402 |  Arizona St.
 156  Jayden Reid               =  +3.65      483  |   +2.17  213 |   +1.48  386 |   +8.42  820 |  Memphis
 157  Skyy Clark                =  +3.65      453  |   +2.88   75 |   +0.76  865 |  +20.68  168 |  LSU
 158  Amadou Seini              =  +3.64      191  |   +1.36  567 |   +2.28  102 |  +27.95   36 |  West Virginia
 159  Isaac Garrett             =  +3.63      320  |   +1.92  305 |   +1.71  263 |  +18.50  237 |  High Point
 160  Justin Ray                =  +3.62      384  |   +4.46    5 |   -0.84 2505 |  +16.61  318 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Andrija Jelavic           =  +3.62      365  |   +2.05  253 |   +1.56  339 |  +13.41  479 |  Ohio St.
 162  Isaac Williams            =  +3.62      292  |   +1.51  492 |   +2.11  128 |  +21.37  148 |  Baylor
 163  Blake Ellwein             =  +3.62      141  |   +1.67  404 |   +1.94  172 |  +19.84  194 |  South Dakota St.
 164  Davi Remagen              =  +3.61      359  |   +2.30  173 |   +1.31  471 |   +8.65  799 |  UT Martin
 165  Juan Fernández            =  +3.60      360  |   +1.52  484 |   +2.08  136 |  +17.06  298 |  South Carolina
 166  Ryan Prather Jr.          =  +3.60      381  |   +1.63  416 |   +1.97  163 |  +21.23  155 |  Iowa St.
 167  Baye Ndongo               =  +3.58      408  |   +2.28  177 |   +1.30  480 |  +17.08  296 |  Pittsburgh
 168  Leonardo Marangon         =  +3.57      210  |   +1.88  322 |   +1.70  273 |  +16.41  326 |  Providence
 169  Tyler Boston              =  +3.57      425  |   +0.58 1120 |   +2.99   23 |  +12.91  508 |  Seattle U
 170  Brayden Fagbemi           =  +3.56      174  |   +1.49  500 |   +2.07  138 |  +19.51  203 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Mason Williams            =  +3.56      346  |   +1.31  592 |   +2.25  108 |  +13.86  453 |  Seattle U
 172  Kellen Thames             =  +3.55      335  |   +1.81  347 |   +1.73  251 |  +17.05  302 |  Saint Louis
 173  Riley Allenspach          =  +3.54      200  |   +2.66  112 |   +0.89  762 |  +26.64   47 |  Cincinnati
 174  Mark Morano               =  +3.54      308  |   +1.62  427 |   +1.92  182 |  +23.75   94 |  Syracuse
 175  Javan Buchanan            =  +3.53      241  |   +1.85  333 |   +1.68  280 |  +22.44  121 |  West Virginia
 176  Austin Rapp               =  +3.53      276  |   +1.54  477 |   +1.99  160 |  +13.78  460 |  Wisconsin
 177  Jason Rivera-Torres       =  +3.51      318  |   +1.13  693 |   +2.38   81 |  +16.34  327 |  High Point
 178  Preston Edmead            =  +3.50      455  |   +4.13    8 |   -0.63 2293 |  +13.98  448 |  NC State
 179  Kayden Mingo              =  +3.49      348  |   +2.07  240 |   +1.42  416 |  +17.47  279 |  Baylor
 180  BJ Davis                  =  +3.49      391  |   +0.98  804 |   +2.51   69 |  +10.15  686 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Elijah Crawford           =  +3.49      431  |   +1.86  331 |   +1.63  301 |  +11.12  612 |  Villanova
 182  Seth Trimble              =  +3.48      246  |   +2.26  187 |   +1.23  512 |  +11.19  609 |  Louisville
 183  Simon Majok               =  +3.45      232  |   +1.23  633 |   +2.22  110 |  +19.47  204 |  Nevada
 184  Michael Cooper            =  +3.45      387  |   +2.02  265 |   +1.44  403 |  +11.97  559 |  California
 185  Marcus Scurry             =  +3.45      276  |   +2.83   85 |   +0.62  994 |  +10.60  649 |  SFA
 186  David Iweze               =  +3.43      143  |   +2.23  194 |   +1.20  530 |  +30.71   16 |  Cincinnati
 187  Chauncey Wiggins          =  +3.42      165  |   +2.20  204 |   +1.22  516 |  +15.64  361 |  Gonzaga
 188  Jarin Stevenson           =  +3.42      396  |   +1.77  364 |   +1.65  293 |   +9.47  738 |  North Carolina
 189  Dylan Mingo               =  +3.42      295  |   +1.01  779 |   +2.41   78 |  +20.61  169 |  Baylor
 190  Elijah Williams           =  +3.41      249  |   +2.24  190 |   +1.18  550 |  +22.48  120 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Blake Harper              =  +3.41      412  |   +2.61  121 |   +0.80  828 |  +12.26  548 |  VCU
 192  Kyler Theophile           =  +3.40      281  |   +2.24  191 |   +1.17  556 |  +11.73  575 |  Kennesaw St.
 193  Patrick Ngongba           =  +3.39      283  |   +0.68 1027 |   +2.72   43 |  +17.96  261 |  Duke
 194  Damon Wilkinson           =  +3.39      239  |   +1.45  520 |   +1.94  175 |  +24.35   76 |  Nebraska
 195  DJ Hall                   =  +3.38      387  |   +3.02   53 |   +0.36 1240 |  +19.65  199 |  Texas St.
 196  Gavin Walsh               =  +3.37      340  |   +3.21   39 |   +0.17 1466 |  +13.52  473 |  UNCW
 197  Dame Sarr                 =  +3.37      359  |   +0.82  900 |   +2.55   63 |  +17.36  286 |  Duke
 198  Tristan Reed              =  +3.34      283  |   +2.11  229 |   +1.23  507 |  +15.00  391 |  Mississippi St.
 199  William Berg              =  +3.34      270  |   +1.62  424 |   +1.72  260 |  +14.93  397 |  Wichita St.
 200  Vincent Iwuchukwu         =  +3.34      367  |   +3.99   10 |   -0.65 2332 |  +12.28  546 |  Georgetown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Damarius Owens            =  +3.33      232  |   +1.23  635 |   +2.10  130 |  +22.63  117 |  Marquette
 202  Nick Dorn                 =  +3.32      293  |   +2.11  226 |   +1.21  525 |  +23.94   88 |  Miami (FL)
 203  Trent Pierce              =  +3.32      345  |   +2.35  161 |   +0.97  689 |  +14.23  435 |  Missouri
 204  Brandon Lee               =  +3.32      348  |   +2.85   80 |   +0.47 1132 |  +13.04  495 |  James Madison
 205  Jordan Pope               =  +3.30      390  |   +2.60  124 |   +0.71  910 |  +19.89  192 |  Texas A&M
 206  Luka Bogavac              =  +3.29      222  |   +1.33  584 |   +1.96  167 |  +21.22  156 |  Oklahoma St.
 207  Dior Johnson              =  +3.28      457  |   +2.51  139 |   +0.77  858 |   +8.04  845 |  UCF
 208  Tim Ibukunoluwa           =  +3.28      543  |   +1.85  334 |   +1.43  408 |   +7.90  859 |  Siena
 209  Taj DeGourville           =  +3.28      248  |   +1.76  368 |   +1.52  360 |  +23.03  109 |  Nebraska
 210  Rihards Vavers            =  +3.28      409  |   +1.99  279 |   +1.29  483 |   +9.15  764 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Caleb Williams            =  +3.27      249  |   +2.68  107 |   +0.59 1024 |  +20.03  183 |  Auburn
 212  Nojus Indrusaitis         =  +3.27      386  |   +2.23  197 |   +1.04  650 |  +12.38  540 |  California
 213  Christian Bliss           =  +3.27      308  |   +0.72  990 |   +2.55   64 |  +13.39  480 |  Stanford
 214  Taylen Kinney             =  +3.26      389  |   +2.40  158 |   +0.87  776 |  +17.72  272 |  Kansas
 215  Delrecco Gillespie        =  +3.26      317  |   +1.26  613 |   +2.00  157 |  +19.36  208 |  Houston
 216  Jaxon Kohler              =  +3.26      330  |   +2.27  183 |   +0.99  681 |  +18.41  244 |  BYU
 217  Denzel Aberdeen           =  +3.25      388  |   +2.91   70 |   +0.34 1276 |  +17.87  265 |  Florida
 218  Stefan Vaaks              =  +3.25      339  |   +3.36   30 |   -0.11 1755 |  +24.28   77 |  Illinois
 219  Blue Cain                 =  +3.24      421  |   +1.28  607 |   +1.96  170 |  +15.01  389 |  Georgia
 220  Adam Olsen                =  +3.23      323  |   +1.17  675 |   +2.06  140 |  +19.71  197 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Chance Westry             =  +3.23      328  |   +1.68  402 |   +1.55  345 |  +12.92  505 |  Xavier
 222  Na'jai Hines              =  +3.23      304  |   +2.50  144 |   +0.73  895 |  +17.00  305 |  UConn
 223  Silas Demary Jr.          =  +3.23      374  |   +2.06  245 |   +1.16  559 |  +14.56  420 |  UConn
 224  Nikola Dzepina            =  +3.23      362  |   +1.90  313 |   +1.33  464 |   +8.57  810 |  Washington
 225  Markus Burton             =  +3.22      362  |   +2.32  166 |   +0.90  750 |  +23.38  100 |  Indiana
 226  Isiah Harwell             =  +3.21      315  |   +2.74  101 |   +0.47 1134 |  +10.97  626 |  Gonzaga
 227  Tate Sage                 =  +3.21      289  |   +1.45  521 |   +1.76  234 |  +19.08  223 |  Iowa
 228  Damari Wheeler-Thomas     =  +3.21      465  |   +2.57  127 |   +0.64  976 |  +10.92  628 |  Boise St.
 229  Toni Bryant               =  +3.21      360  |   +1.07  739 |   +2.14  124 |  +15.81  353 |  Missouri
 230  Daniel Culberson          =  +3.20      161  |   +0.92  840 |   +2.29  100 |  +15.17  382 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Boden Kapke               =  +3.20      279  |   +2.50  146 |   +0.70  917 |  +25.76   54 |  Nebraska
 232  Dante Allen               =  +3.19      427  |   +1.61  431 |   +1.58  329 |  +21.58  143 |  Miami (FL)
 233  Jake Ensminger            =  +3.19      449  |   +1.41  542 |   +1.78  228 |   +7.72  879 |  Santa Clara
 234  Rodney Brown Jr.          =  +3.19      316  |   +1.07  743 |   +2.12  127 |  +11.00  620 |  Seton Hall
 235  Mason Williams            =  +3.19      266  |   +2.55  131 |   +0.63  979 |  +16.19  335 |  Kentucky
 236  Abdi Bashir Jr.           =  +3.18      328  |   +2.49  147 |   +0.69  924 |  +22.62  118 |  LSU
 237  Michael Gray Jr.          =  +3.18      227  |   +0.85  883 |   +2.33   93 |  +15.58  363 |  Wichita St.
 238  Sam Alexis                =  +3.18      235  |   +2.71  103 |   +0.46 1137 |  +23.82   92 |  Indiana
 239  Anthony Brown Jr          =  +3.18      244  |   +1.43  536 |   +1.75  245 |  +28.80   32 |  Vanderbilt
 240  Aaron McBride             =  +3.17      353  |   +1.02  773 |   +2.15  119 |   +7.58  893 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Jason Schofield           =  +3.17      260  |   +2.27  181 |   +0.90  748 |  +12.80  515 |  Loyola Chicago
 242  Latrell Davis             =  +3.17      389  |   +2.44  151 |   +0.72  896 |  +11.65  586 |  San Diego St.
 243  Rueben Chinyelu           =  +3.16      343  |   +3.48   24 |   -0.32 1968 |  +19.39  205 |  Florida
 244  KJ Lewis                  =  +3.16      395  |   +1.48  509 |   +1.68  281 |  +16.82  311 |  Southern California
 245  Jaden Bailes              =  +3.15      286  |   +1.22  637 |   +1.93  176 |  +15.09  385 |  Seattle U
 246  Collin Chandler           =  +3.14      269  |   +3.59   21 |   -0.44 2098 |  +19.29  212 |  BYU
 247  Isaac Carr                =  +3.14      313  |   +1.59  445 |   +1.56  343 |  +17.06  300 |  Wake Forest
 248  Kolby King                =  +3.14      273  |   +1.81  349 |   +1.33  461 |  +21.00  159 |  Auburn
 249  Layne Taylor              =  +3.14      434  |   +1.52  486 |   +1.62  304 |   +9.90  708 |  Arkansas St.
 250  Karson Templin            =  +3.14      323  |   +2.18  210 |   +0.96  698 |  +23.15  107 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Drew Cooper               =  +3.13      172  |   +1.70  390 |   +1.43  405 |   +5.72 1059 |  Southeast Mo. St.
 252  Joson Sanon               =  +3.13      307  |   +2.55  133 |   +0.57 1038 |  +21.44  147 |  West Virginia
 253  Mihailo Petrovic          =  +3.12      262  |   +0.59 1110 |   +2.54   66 |  +11.74  574 |  Seton Hall
 254  Bryson Howard             =  +3.12      139  |   +1.25  625 |   +1.87  198 |  +25.63   58 |  Duke
 255  Sebastian Wilkins         =  +3.12      231  |   +1.37  566 |   +1.75  243 |  +18.71  235 |  Duke
 256  Will Hornseth             =  +3.12      365  |   +2.76   97 |   +0.36 1241 |  +23.87   91 |  Utah St.
 257  Nikos Chitikoudis         =  +3.11      250  |   +0.89  864 |   +2.22  111 |  +14.91  399 |  Xavier
 258  Ismaila Diagne            =  +3.11      350  |   +1.14  690 |   +1.97  165 |   +7.42  908 |  San Francisco
 259  Hampton Sanders           =  +3.11      291  |   +2.65  115 |   +0.45 1149 |  +14.00  446 |  Columbia
 260  Rodney Rice               =  +3.10      418  |   +1.70  396 |   +1.41  419 |  +14.19  437 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Kellen Pickett            =  +3.10      401  |   +1.90  310 |   +1.20  531 |  +11.59  591 |  Wright St.
 262  Alex Steen                =  +3.10      268  |   +2.28  178 |   +0.82  809 |  +17.24  289 |  Florida St.
 263  Kam Williams              =  +3.08      249  |   +0.70 1010 |   +2.39   80 |  +15.31  376 |  Kentucky
 264  Jonathan Powell           =  +3.08      498  |   +1.03  766 |   +2.05  144 |  +15.35  375 |  Pittsburgh
 265  Sonny Wilson              =  +3.08      555  |   +3.43   29 |   -0.35 1998 |   +7.86  864 |  South Fla.
 266  Solomon Callaghan         =  +3.08      395  |   +1.74  375 |   +1.33  457 |  +21.88  133 |  Utah St.
 267  Mercy Miller              =  +3.06      365  |   +2.78   92 |   +0.28 1349 |  +19.92  190 |  Houston
 268  Nick Janowski             =  +3.06      472  |   +1.49  503 |   +1.57  334 |  +15.18  381 |  Davidson
 269  Churchill Abass           =  +3.05      200  |   +2.27  184 |   +0.79  844 |  +13.14  489 |  UCF
 270  Jayden Leverett           =  +3.05      143  |   +1.89  317 |   +1.16  558 |  +34.83    4 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Davion Thompson           =  +3.05      398  |   +2.29  175 |   +0.76  868 |  +14.99  394 |  Arkansas
 272  Efeosa Oliogu-Elabor      =  +3.04      319  |   +1.46  515 |   +1.58  325 |  +17.79  270 |  George Mason
 273  Eemeli Yalaho             =  +3.04      201  |   +3.18   41 |   -0.14 1791 |  +19.67  198 |  NC State
 274  Efrem Johnson             =  +3.04      212  |   +2.12  224 |   +0.92  731 |  +18.84  231 |  Virginia Tech
 275  Legend Smiley             =  +3.04      420  |   +3.27   35 |   -0.23 1882 |  +15.94  347 |  Oregon St.
 276  Hayden Jones              =  +3.04      224  |   +1.08  732 |   +1.96  168 |  +11.27  603 |  Wisconsin
 277  Tom Koppens               =  +3.03      273  |   +2.19  207 |   +0.84  796 |   +8.50  813 |  CSU Bakersfield
 278  Armelo Boone              =  +3.02      309  |   +0.83  896 |   +2.20  114 |   +8.02  848 |  Western Ky.
 279  Roman Domon               =  +3.02      508  |   +2.21  201 |   +0.81  823 |  +19.14  219 |  Murray St.
 280  Elijah Fisher             =  +3.02      373  |   +1.55  468 |   +1.47  390 |  +10.73  641 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Christian Jones           =  +3.01      302  |   +2.42  154 |   +0.59 1026 |  +21.73  140 |  Murray St.
 282  Jalen Reece               =  +3.01      187  |   +1.31  591 |   +1.69  277 |  +25.99   52 |  Texas A&M
 283  François Wibaut           =  +3.00      223  |   +1.49  502 |   +1.51  363 |  +13.13  491 |  Penn St.
 284  Luigi Suigo               =  +3.00      343  |   +0.64 1058 |   +2.36   86 |  +10.37  669 |  Villanova
 285  Jack Stanton              =  +3.00      334  |   +1.67  409 |   +1.33  462 |   +4.90 1142 |  Princeton
 286  Edwin Suarez Jr.          =  +2.99      200  |   +2.21  202 |   +0.78  845 |   +9.58  727 |  Temple
 287  Armoni Zeigler            =  +2.99      432  |   +1.51  491 |   +1.48  387 |  +14.83  404 |  Boston College
 288  Myles Colvin              =  +2.98      244  |   +1.15  687 |   +1.83  215 |  +20.24  181 |  Cincinnati
 289  DJ Thomas                 =  +2.98      325  |   +0.42 1278 |   +2.56   62 |  +17.06  299 |  TCU
 290  Keyshawn Hall             =  +2.98      485  |   +2.07  243 |   +0.91  737 |  +13.54  470 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Logan Carey               =  +2.97      244  |   +1.12  703 |   +1.85  206 |  +16.03  342 |  Saint Joseph's
 292  Jaylen Crocker-Johnson    =  +2.96      387  |   +2.43  152 |   +0.53 1072 |  +15.83  352 |  Minnesota
 293  Christian Hammond         =  +2.96      338  |   +3.02   52 |   -0.06 1709 |  +15.38  372 |  NC State
 294  Dante Censori-Hercules    =  +2.96      212  |   +1.37  565 |   +1.59  317 |   +6.16 1014 |  Portland
 295  Billy Richmond III        =  +2.96      445  |   +1.63  419 |   +1.33  460 |  +14.04  443 |  Arkansas
 296  Brooks Bahr               =  +2.96      195  |   +1.36  568 |   +1.60  313 |  +19.28  213 |  BYU
 297  Cameron Williams          =  +2.95      157  |   +1.62  423 |   +1.33  463 |  +25.42   61 |  Duke
 298  Ben Roseborough           =  +2.95      297  |   +2.11  230 |   +0.84  794 |  +10.22  679 |  Towson
 299  Luke Ertel                =  +2.95      271  |   +2.30  174 |   +0.65  958 |  +10.29  674 |  Purdue
 300  Juke Harris               =  +2.95      327  |   +0.94  821 |   +2.01  155 |  +13.95  450 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Jasper Johnson            =  +2.95      160  |   +1.01  782 |   +1.94  173 |  +15.68  359 |  Oregon
 302  Omari Witherspoon         =  +2.95      363  |   +0.62 1080 |   +2.33   95 |  +17.04  303 |  George Washington
 303  Elijah Mahi               =  +2.94      357  |   +2.14  218 |   +0.80  829 |   +8.65  798 |  Santa Clara
 304  Arminas Vilkas            =  +2.94      299  |   +1.90  312 |   +1.04  651 |   +7.88  863 |  UT Martin
 305  Christian Gurdak          =  +2.94      299  |   +2.23  193 |   +0.70  911 |  +16.82  310 |  Rutgers
 306  Aaron McGee               =  +2.93      322  |   +1.44  529 |   +1.49  376 |  +13.69  465 |  Arkansas St.
 307  Justin Pippen             =  +2.92      403  |   +2.44  150 |   +0.48 1127 |  +10.78  637 |  Ohio St.
 308  Oziyah Sellers            =  +2.92      427  |   +0.82  901 |   +2.10  132 |  +13.24  483 |  SMU
 309  Donovan Atwell            =  +2.91      296  |   +0.64 1066 |   +2.28  103 |  +17.43  280 |  Texas Tech
 310  Nolan Adekunle            =  +2.91      314  |   +2.27  185 |   +0.64  974 |  +20.83  165 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Ben Kopetzki              =  +2.90      374  |   +1.07  741 |   +1.84  213 |   +4.99 1133 |  App State
 312  Jack Benter               =  +2.90      348  |   +1.97  293 |   +0.94  720 |  +11.68  580 |  Purdue
 313  Franck Kepnang            =  +2.90      129  |   +0.51 1187 |   +2.39   79 |  +22.01  130 |  Kentucky
 314  Nasir Meyer               =  +2.89      402  |   +1.51  490 |   +1.38  431 |  +12.32  544 |  Wyoming
 315  Trey McKenney             =  +2.89      473  |   +3.00   56 |   -0.11 1752 |  +10.18  682 |  Michigan
 316  Acaden Lewis              =  +2.89      483  |   +1.94  300 |   +0.95  710 |  +21.86  135 |  Miami (FL)
 317  Jordan Butler             =  +2.88      196  |   +1.58  450 |   +1.30  479 |  +15.96  344 |  Furman
 318  Eduardo Klafke            =  +2.88      439  |   +2.60  122 |   +0.28 1356 |  +10.70  643 |  Butler
 319  Kahmare Holmes            =  +2.88      220  |   +1.89  316 |   +0.99  682 |  +19.77  196 |  DePaul
 320  Bangot Dak                =  +2.87      225  |   +1.92  306 |   +0.95  699 |  +29.56   26 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  George Kimble III         =  +2.86      268  |   +1.44  527 |   +1.42  411 |  +20.01  185 |  Auburn
 322  Terrence Hill Jr.         =  +2.85      359  |   +0.23 1459 |   +2.62   57 |  +13.92  451 |  Tennessee
 323  ROBBIE.AVILA              =  +2.85      213  |   +1.97  292 |   +0.88  766 |  +18.08  256 |  TCU
 324  Blake Buchanan            =  +2.85      309  |   -0.13 1828 |   +2.98   24 |  +23.30  104 |  Iowa St.
 325  Antwone Woolfolk          =  +2.84      271  |   +0.74  974 |   +2.10  131 |  +12.52  532 |  Miami (OH)
 326  Luke Wilson               =  +2.84      311  |   +1.44  528 |   +1.40  423 |  +17.81  269 |  Syracuse
 327  Xaivian Lee               =  +2.84      275  |   -0.02 1706 |   +2.86   31 |  +11.51  594 |  Gonzaga
 328  Jalen Stokes              =  +2.84      332  |   +1.65  411 |   +1.19  540 |  +10.78  636 |  UC Davis
 329  Christian Collins         =  +2.84      256  |   +1.19  661 |   +1.65  295 |  +17.57  277 |  Southern California
 330  Tyler Perkins             =  +2.83      463  |   +0.52 1176 |   +2.32   96 |   +9.25  754 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Daniel Freitag            =  +2.83      416  |   +2.95   62 |   -0.12 1773 |  +15.52  364 |  Oregon St.
 332  Garwey Dual               =  +2.82      217  |   +1.41  543 |   +1.41  417 |  +16.04  341 |  Syracuse
 333  Zymicah Wilkins           =  +2.82      213  |   +2.92   68 |   -0.10 1746 |  +19.09  222 |  NC State
 334  Jeremiah Anderson         =  +2.82      268  |   +1.47  513 |   +1.35  449 |   +5.12 1122 |  Merrimack
 335  London Jemison            =  +2.82      261  |   +3.07   48 |   -0.25 1902 |  +11.64  587 |  Alabama
 336  Nolan Minessale           =  +2.81      264  |   +0.46 1227 |   +2.35   90 |  +19.38  206 |  Marquette
 337  Brian Carter Jr.          =  +2.81      320  |   +1.54  471 |   +1.27  494 |   +5.46 1088 |  William & Mary
 338  Kimani Hamilton           =  +2.81      331  |   +1.21  644 |   +1.60  314 |  +12.98  500 |  Mississippi St.
 339  Aidan Mahaney             =  +2.81      274  |   +1.64  414 |   +1.17  555 |  +14.96  396 |  UC Santa Barbara
 340  Vangelis Zougris          =  +2.79      430  |   +2.83   83 |   -0.04 1686 |  +10.98  624 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Cade Phillips             =  +2.79      184  |   +1.60  435 |   +1.19  543 |  +32.03   10 |  Texas A&M
 342  Kanon Catchings           =  +2.79      393  |   +1.67  405 |   +1.12  591 |  +14.17  438 |  Georgia
 343  Sergej Macura             =  +2.79      105  |   +1.08  734 |   +1.71  265 |  +38.36    1 |  UCLA
 344  Darin Smith, Jr.          =  +2.79      236  |   +2.78   91 |   +0.00 1636 |  +18.88  230 |  Rutgers
 345  Corey Stephenson          =  +2.78      365  |   +1.20  656 |   +1.59  320 |  +21.74  139 |  Ole Miss
 346  Dylan Grant               =  +2.78      254  |   +1.08  735 |   +1.70  271 |  +15.00  393 |  Charlotte
 347  Théo Pierre-Justin        =  +2.77      110  |   +1.86  327 |   +0.90  740 |  +29.11   28 |  DePaul
 348  Roko Prkačin              =  +2.77      359  |   +2.50  145 |   +0.27 1368 |   +9.00  774 |  Penn St.
 349  Anthony Felesi            =  +2.75      363  |   +0.23 1460 |   +2.52   67 |  +17.94  263 |  Oklahoma St.
 350  Andrija Grbovic           =  +2.74      189  |   +0.74  977 |   +2.00  158 |  +20.92  162 |  Oklahoma St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Dra Gibbs-Lawhorn         =  +2.73      355  |   +1.61  433 |   +1.13  588 |  +18.36  246 |  Texas Tech
 352  Gustav Winther            =  +2.73      254  |   +1.58  449 |   +1.14  573 |   +5.75 1055 |  Evansville
 353  Promis N'Landu            =  +2.72      268  |   +2.23  195 |   +0.50 1111 |  +19.02  225 |  George Washington
 354  Brad Longcor III          =  +2.72      390  |   +2.06  247 |   +0.66  951 |   +8.44  818 |  Santa Clara
 355  Azavier Robinson          =  +2.72      254  |   +2.29  176 |   +0.44 1164 |  +24.94   69 |  UCLA
 356  Aaron Bradshaw            =  +2.72      228  |   +1.05  752 |   +1.66  287 |   +8.78  791 |  Tennessee St.
 357  Semaj Stampley            =  +2.71      299  |   +2.74  102 |   -0.03 1676 |   +8.73  792 |  South Dakota St.
 358  Ryder Frost               =  +2.71      208  |   +1.11  710 |   +1.60  311 |  +21.56  145 |  George Washington
 359  Marcus Spears Jr.         =  +2.71      309  |   +0.34 1350 |   +2.37   82 |  +24.05   84 |  Texas
 360  Daniel Jacobsen           =  +2.70      398  |   +2.41  156 |   +0.29 1340 |  +10.06  693 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Thierry Darlan            =  +2.70      284  |   +3.16   42 |   -0.46 2122 |   +8.44  819 |  Santa Clara
 362  John Carter               =  +2.70      290  |   +0.53 1166 |   +2.17  116 |  +17.24  290 |  Davidson
 363  Connor May                =  +2.69      175  |   +0.34 1355 |   +2.35   89 |   +6.87  954 |  Yale
 364  Bobby Durkin              =  +2.69      311  |   +1.99  280 |   +0.70  913 |  +16.44  321 |  Minnesota
 365  Xavion Staton             =  +2.68      358  |   +2.95   63 |   -0.27 1917 |  +17.42  284 |  Oregon St.
 366  Joe Sterling              =  +2.68      188  |   +2.11  225 |   +0.57 1044 |  +28.46   34 |  Texas
 367  Mantas Juzenas            =  +2.67      534  |   +2.75   99 |   -0.08 1730 |   +9.81  714 |  Saint Mary's (CA)
 368  Tre Holloman              =  +2.67      360  |   +1.56  459 |   +1.11  599 |  +11.89  560 |  Grand Canyon
 369  Ian Inman                 =  +2.67      312  |   +1.92  302 |   +0.74  878 |  +12.02  558 |  Colorado
 370  Jahda Swann               =  +2.66      116  |   +1.12  704 |   +1.54  352 |  +22.05  128 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Wes Enis                  =  +2.66      462  |   +2.04  258 |   +0.62  991 |   +7.81  870 |  Creighton
 372  Kaden Gumbs               =  +2.66      245  |   +1.69  399 |   +0.96  693 |  +23.88   90 |  Texas St.
 373  Jamarion Batemon          =  +2.65      315  |   +1.80  351 |   +0.85  786 |  +21.97  132 |  Iowa St.
 374  Kyan Evans                =  +2.65      416  |   +2.12  222 |   +0.52 1082 |  +14.70  411 |  Minnesota
 375  Mading Kuany              =  +2.64      140  |   +0.75  972 |   +1.89  190 |  +22.72  116 |  Georgia
 376  Tahaad Pettiford          =  +2.64      322  |   +2.18  209 |   +0.46 1148 |  +17.70  273 |  Auburn
 377  Lateef Patrick Jr         =  +2.63      366  |   +3.15   44 |   -0.52 2179 |  +11.67  582 |  Fordham
 378  Juslin Bodo Bodo          =  +2.63      185  |   +1.44  531 |   +1.20  535 |  +23.33  103 |  Baylor
 379  Fredrick King             =  +2.63      152  |   +2.11  231 |   +0.53 1080 |  +13.21  485 |  Creighton
 380  RJ Keene                  =  +2.63      189  |   +0.78  945 |   +1.85  205 |  +16.15  336 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Tahj Staveskie            =  +2.62      321  |   +0.73  982 |   +1.88  194 |  +12.36  542 |  Akron
 382  Keitenn Bristow           =  +2.61      147  |   +1.05  756 |   +1.57  335 |  +16.87  309 |  Alabama
 383  Kai Shinholster           =  +2.61      212  |   +0.48 1213 |   +2.13  126 |  +17.19  292 |  Minnesota
 384  Jaylen Lawal              =  +2.61      351  |   +0.81  905 |   +1.80  221 |  +11.85  564 |  Tulsa
 385  Rylan Griffen             =  +2.61      354  |   +0.73  983 |   +1.88  196 |  +17.03  304 |  Texas A&M
 386  Derrion Reid              =  +2.61      375  |   +1.16  684 |   +1.46  394 |  +11.80  568 |  Oklahoma
 387  Jaden Toombs              =  +2.60      352  |   +1.98  283 |   +0.62  993 |  +14.77  406 |  SMU
 388  Sharron Young             =  +2.60      360  |   +0.78  942 |   +1.82  217 |   +5.83 1050 |  Western Ky.
 389  Tariq Francis             =  +2.60      353  |   +1.41  545 |   +1.19  537 |  +14.96  395 |  Rutgers
 390  Lefteris Liotopoulos      =  +2.59      236  |   +0.83  894 |   +1.76  237 |  +16.09  339 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Evan Chatman              =  +2.58      217  |   +0.14 1548 |   +2.45   77 |  +19.94  187 |  Baylor
 392  Gavin Ward                =  +2.58      298  |   +1.73  380 |   +0.86  782 |   +5.24 1110 |  William & Mary
 393  Braeden Shrewsberry       =  +2.58      431  |   +2.63  118 |   -0.05 1693 |  +12.85  510 |  Notre Dame
 394  Felix Kossaras            =  +2.58      339  |   +1.43  535 |   +1.15  570 |  +16.96  306 |  George Washington
 395  Jordan Ross               =  +2.58      351  |   +2.00  270 |   +0.58 1037 |  +10.98  625 |  California
 396  Dimp Pernell              =  +2.58      323  |   +0.31 1381 |   +2.26  105 |  +21.32  152 |  Texas St.
 397  Isaiah Denis              =  +2.57      119  |   +1.20  655 |   +1.38  436 |  +19.61  200 |  North Carolina
 398  Ousmane Ndiaye            =  +2.56      192  |   +2.13  220 |   +0.42 1176 |  +15.02  388 |  Kentucky
 399  James Scott               =  +2.56      354  |   +1.60  434 |   +0.95  707 |  +14.71  410 |  Georgia
 400  Kristian Payne            =  +2.55      129  |   +1.00  788 |   +1.56  342 |  +14.58  418 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Jalen Haynes              =  +2.55      428  |   +2.08  239 |   +0.46 1138 |   +6.66  973 |  Southern Ill.
 402  Mason Klabo               =  +2.54      341  |   +2.67  111 |   -0.12 1777 |   +8.27  828 |  Illinois St.
 403  Dominick Stewart          =  +2.54      421  |   +1.86  330 |   +0.68  928 |   +7.66  886 |  Richmond
 404  Sam Hughes                =  +2.54      376  |   +1.49  501 |   +1.05  639 |   +7.52  900 |  Boston U.
 405  Amari Reed                =  +2.54      110  |   +1.82  344 |   +0.72  897 |  +17.88  264 |  SFA
 406  Braedan Lue               =  +2.54      201  |   +0.69 1013 |   +1.84  210 |  +16.11  338 |  Tennessee
 407  Deron Rippey Jr.          =  +2.53      160  |   +0.52 1175 |   +2.02  153 |  +22.18  126 |  Duke
 408  Braden Frager             =  +2.53      409  |   +2.12  223 |   +0.42 1182 |  +21.64  141 |  Nebraska
 409  Trent Lincoln             =  +2.53      177  |   +0.81  904 |   +1.72  261 |  +22.79  115 |  TCU
 410  Kingston Tosi             =  +2.53      373  |   +1.45  519 |   +1.08  625 |  +21.17  158 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Fred Payne                =  +2.52      379  |   +3.03   50 |   -0.51 2166 |   +7.21  931 |  Oregon
 412  Jared Turner              =  +2.52      351  |   +2.22  198 |   +0.30 1327 |   +8.40  821 |  Old Dominion
 413  Josiah Moseley            =  +2.52      180  |   -0.69 2327 |   +3.21   14 |  +24.00   85 |  Texas Tech
 414  Mackenzie Mgbako          =  +2.51      386  |   +1.84  337 |   +0.67  935 |  +19.02  226 |  Texas A&M
 415  Tyler Johnson             =  +2.51      299  |   +0.90  854 |   +1.61  306 |  +14.62  414 |  Virginia Tech
 416  Evan Ipsaro               =  +2.51      327  |   +1.18  669 |   +1.33  459 |  +10.40  664 |  Miami (OH)
 417  Gabriel Pozzato           =  +2.51      257  |   +1.41  550 |   +1.10  610 |  +14.89  401 |  Xavier
 418  Barrington Hargress       =  +2.50      433  |   +1.78  359 |   +0.72  901 |   +8.82  788 |  Colorado
 419  Teagan Moore              =  +2.50      340  |   +1.26  612 |   +1.24  505 |   +6.78  961 |  Western Ky.
 420  Isaiah West               =  +2.50      308  |   -0.49 2178 |   +2.99   22 |   +6.73  966 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Louie Semona              =  +2.49      179  |   +1.50  497 |   +0.99  675 |  +13.70  464 |  Illinois St.
 422  Alex Samodurov            =  +2.49      145  |   +1.01  776 |   +1.48  388 |  +17.07  297 |  North Carolina
 423  Elyjah Freeman            =  +2.49      351  |   +1.60  440 |   +0.89  757 |  +23.76   93 |  Texas
 424  Jaden Henley              =  +2.48      379  |   +0.39 1313 |   +2.09  134 |  +12.84  511 |  Grand Canyon
 425  Spencer Mahoney           =  +2.48      162  |   +1.26  620 |   +1.22  521 |   +5.71 1062 |  Denver
 426  Paul McNeil, Jr.          =  +2.48      483  |   +1.85  335 |   +0.63  985 |  +12.05  557 |  NC State
 427  Kalek House               =  +2.48      243  |   +1.17  678 |   +1.31  472 |  +12.17  554 |  Xavier
 428  Keyshuan Tillery          =  +2.46      417  |   +2.11  227 |   +0.35 1257 |  +10.17  683 |  Charlotte
 429  Miro Little               =  +2.46      252  |   +0.87  875 |   +1.60  316 |  +15.08  386 |  UC Santa Barbara
 430  Josh Pascarelli           =  +2.46      451  |   +0.92  834 |   +1.54  353 |   +4.18 1211 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  JRob Croy                 =  +2.46      264  |   +1.51  488 |   +0.95  711 |  +18.74  233 |  Arizona St.
 432  Zoom Diallo               =  +2.45      370  |   +0.99  792 |   +1.46  393 |  +11.76  571 |  Kentucky
 433  Jahari Long               =  +2.45      343  |   +1.39  556 |   +1.06  632 |  +12.59  524 |  Wichita St.
 434  Tru Washington            =  +2.45      445  |   +1.01  775 |   +1.44  402 |   +9.36  746 |  Xavier
 435  Tanner Toolson            =  +2.45      374  |   +2.77   93 |   -0.32 1970 |  +15.73  355 |  TCU
 436  Alvaro Folgueiras         =  +2.45      363  |   +2.01  268 |   +0.44 1161 |   +9.21  758 |  Louisville
 437  Caden Hinker              =  +2.45      345  |   +2.78   90 |   -0.34 1985 |   +7.32  922 |  Lamar University
 438  T.O. Barrett              =  +2.44      196  |   +0.74  976 |   +1.70  274 |  +28.84   31 |  Vanderbilt
 439  Rowan Brumbaugh           =  +2.44      275  |   +0.78  946 |   +1.66  290 |  +13.45  476 |  SMU
 440  Brayden O'Connor          =  +2.43      413  |   +0.51 1184 |   +1.92  181 |  +15.00  392 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Petar Majstorovic         =  +2.43      390  |   +1.41  546 |   +1.02  659 |   +8.61  805 |  Pepperdine
 442  Braden East               =  +2.41      161  |   +0.90  857 |   +1.51  366 |  +23.98   86 |  Houston
 443  Parker Gerrits            =  +2.41      322  |   +0.88  869 |   +1.54  354 |  +13.20  486 |  Wyoming
 444  Antwane Daniels           =  +2.40      162  |   +0.26 1423 |   +2.14  123 |  +13.02  496 |  Kennesaw St.
 445  ZZ Clark                  =  +2.40      253  |   +1.45  517 |   +0.94  713 |   +6.16 1013 |  William & Mary
 446  Mekhi Mason               =  +2.39      427  |   +1.34  579 |   +1.06  637 |   +9.06  769 |  San Jose St.
 447  Bruce Branch III          =  +2.39      402  |   -0.56 2230 |   +2.95   25 |  +15.68  358 |  BYU
 448  Matthew Willenborg        =  +2.39      284  |   +1.56  457 |   +0.83  806 |   +8.32  826 |  Cal St. Fullerton
 449  Robert Miller III         =  +2.39      198  |   +1.14  691 |   +1.25  501 |  +22.80  114 |  Miami (FL)
 450  Jakub Nečas               =  +2.39      326  |   +1.32  589 |   +1.07  630 |  +17.42  285 |  South Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Chris Loofe               =  +2.38      316  |   +1.54  475 |   +0.85  788 |  +12.91  507 |  Tulsa
 452  Reed Bailey               =  +2.38      183  |   +0.85  886 |   +1.53  357 |  +16.63  316 |  St. John's (NY)
 453  Jeremiah Wilkinson        =  +2.37      268  |   +0.42 1282 |   +1.95  171 |  +18.93  227 |  Arkansas
 454  Derwin Hodge              =  +2.37      229  |   +0.48 1212 |   +1.89  192 |   -0.13 1583 |  South Carolina St.
 455  Aleksas Bieliauskas       =  +2.37      326  |   +0.80  920 |   +1.57  333 |  +14.86  403 |  South Carolina
 456  Baraka Okojie             =  +2.37      392  |   +0.33 1365 |   +2.04  148 |  +15.10  384 |  George Mason
 457  Joshua Dent               =  +2.36      527  |   +2.39  159 |   -0.02 1673 |   +9.38  745 |  Saint Mary's (CA)
 458  Ofri Naveh                =  +2.36      299  |   +1.59  446 |   +0.77  856 |   +4.52 1175 |  Middle Tenn.
 459  Alex Dickeson             =  +2.36      388  |   +1.77  365 |   +0.59 1016 |   +9.85  710 |  Colorado
 460  Jean Aranguren            =  +2.36      348  |   +1.87  326 |   +0.49 1112 |  +16.14  337 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  C.J. Cox                  =  +2.36      379  |   +2.93   66 |   -0.58 2232 |  +10.10  690 |  Purdue
 462  MJ Collins                =  +2.35      379  |   +0.95  819 |   +1.41  421 |  +17.79  271 |  Cincinnati
 463  Cord Stansberry           =  +2.35      159  |   +1.71  388 |   +0.64  973 |  +13.09  493 |  Missouri
 464  Nate Pickens              =  +2.35      223  |   +1.14  692 |   +1.22  522 |  +17.65  275 |  BYU
 465  Jaion Pitt                =  +2.35      412  |   +1.26  615 |   +1.09  618 |   +4.73 1151 |  Pacific
 466  Aden Holloway             =  +2.35      388  |   +1.70  393 |   +0.65  962 |   +4.58 1166 |  Alabama
 467  Justin Begg               =  +2.35      293  |   +1.44  532 |   +0.91  735 |   +1.98 1403 |  Sam Houston
 468  Elzie Harrington          =  +2.35      350  |   +0.93  831 |   +1.42  414 |  +13.02  497 |  San Diego St.
 469  Eric Mahaffey             =  +2.34      220  |   +1.42  539 |   +0.92  732 |  +18.48  238 |  Cincinnati
 470  Austin Herro              =  +2.34      272  |   +1.95  297 |   +0.38 1207 |   +7.56  895 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Pietro Iannuzzi           =  +2.32      112  |   +0.49 1200 |   +1.83  216 |  +13.61  468 |  CSU Bakersfield
 472  Trey Parker               =  +2.32      313  |   +0.72  989 |   +1.60  309 |   +9.73  720 |  Seton Hall
 473  Kyle Jorgensen            =  +2.32      401  |   +1.45  523 |   +0.87  769 |   +5.95 1037 |  Colorado St.
 474  Kamrin Oriol              =  +2.32      213  |   +2.33  165 |   -0.02 1661 |  +14.33  429 |  Akron
 475  Cooper Bowser             =  +2.32      349  |   +0.15 1534 |   +2.17  118 |  +15.68  360 |  Arkansas
 476  Micah Robinson            =  +2.31      461  |   +1.99  275 |   +0.32 1301 |  +13.56  469 |  TCU
 477  Riley Kugel               =  +2.31      352  |   +1.99  278 |   +0.32 1294 |   +8.06  844 |  UCF
 478  Hudson Greer              =  +2.30      261  |   -0.05 1740 |   +2.36   87 |   +9.80  715 |  Creighton
 479  Colin Porter              =  +2.29      153  |   +1.35  571 |   +0.94  717 |  +19.22  214 |  Marquette
 480  Jan Vide                  =  +2.29      122  |   +0.70 1003 |   +1.59  321 |  +24.50   71 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Colben Landrew            =  +2.29      388  |   +0.94  824 |   +1.35  454 |  +12.63  522 |  UConn
 482  Khadim Mboup              =  +2.29      251  |   +0.69 1017 |   +1.60  310 |  +16.34  328 |  BYU
 483  Josh Scovens              =  +2.29      486  |   +1.33  582 |   +0.96  697 |  +13.99  447 |  Davidson
 484  Jacobe Coleman            =  +2.27      336  |   +0.43 1265 |   +1.84  209 |   +1.13 1463 |  Sam Houston
 485  PJ Haggerty               =  +2.27      346  |   +0.23 1462 |   +2.05  145 |  +14.30  432 |  Texas A&M
 486  Luca Vincini              =  +2.27      162  |   +0.85  884 |   +1.42  413 |  +17.64  276 |  San Diego St.
 487  Roddy Gayle Jr.           =  +2.27      337  |   +0.43 1267 |   +1.84  214 |   +9.33  749 |  Michigan
 488  Caleb Williams            =  +2.26      321  |   +1.87  323 |   +0.39 1201 |  +11.07  614 |  Georgetown
 489  Filip Petkovski           =  +2.26      345  |   +1.44  526 |   +0.82  813 |   +5.98 1034 |  UT Martin
 490  Amarri Monroe             =  +2.26      328  |   +1.74  373 |   +0.52 1090 |  +16.69  314 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Garrett Sundra            =  +2.26      321  |   +1.19  657 |   +1.07  631 |  +11.13  611 |  James Madison
 492  Jax Kerr                  =  +2.26      243  |   +2.32  170 |   -0.06 1704 |  +16.58  319 |  Saint Louis
 493  Marcus Johnson            =  +2.26      342  |   +1.92  303 |   +0.34 1281 |  +14.20  436 |  South Carolina
 494  Cavin Holden              =  +2.25      290  |   +2.06  249 |   +0.19 1440 |   +3.67 1255 |  Montana St.
 495  Justin Kirby              =  +2.25      308  |   +0.62 1084 |   +1.63  300 |  +10.23  678 |  Miami (OH)
 496  Jaylen Benard             =  +2.25      414  |   +2.11  228 |   +0.14 1504 |   +2.80 1337 |  Longwood
 497  Jonah Butler              =  +2.24      176  |   +1.53  481 |   +0.72  905 |  +14.54  421 |  Stony Brook
 498  Dillon Battie             =  +2.24      318  |   +2.26  186 |   -0.02 1671 |  +11.79  569 |  Wichita St.
 499  Terry Copeland Jr.        =  +2.24      227  |   -0.12 1809 |   +2.36   88 |  +11.61  589 |  Seton Hall
 500  Noah Barnett              =  +2.23      325  |   +2.56  129 |   -0.33 1979 |   +4.02 1230 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Sam Brown                 =  +2.23      452  |   +1.50  496 |   +0.73  889 |  +13.80  458 |  Davidson
 502  Ahmad Nowell              =  +2.23      281  |   +1.37  564 |   +0.85  784 |  +14.57  419 |  VCU
 503  Cooper Campbell           =  +2.22      339  |   +1.85  336 |   +0.37 1224 |  +10.04  697 |  Liberty
 504  Efe Demirel               =  +2.22      317  |   +1.12  707 |   +1.10  608 |  +12.31  545 |  Grand Canyon
 505  Drew Fielder              =  +2.22      318  |   +1.89  314 |   +0.32 1292 |   +6.80  958 |  Alabama
 506  Matas Deniusas            =  +2.22      321  |   +1.28  606 |   +0.93  723 |  +12.14  555 |  Rhode Island
 507  Chris Davis Jr            =  +2.21      493  |   +2.03  261 |   +0.18 1451 |   +7.32  921 |  South Fla.
 508  Brock Harding             =  +2.21      469  |   +1.90  308 |   +0.31 1311 |  +13.53  471 |  TCU
 509  Jerrell Colbert           =  +2.21      168  |   +0.69 1015 |   +1.52  359 |  +14.66  412 |  McNeese
 510  Davion Hannah             =  +2.20      206  |   +0.44 1259 |   +1.76  235 |  +20.44  174 |  South Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Patton Pinkins            =  +2.19      343  |   +0.21 1481 |   +1.98  162 |  +21.33  151 |  Ole Miss
 512  Luke Moore                =  +2.19      333  |   +0.97  807 |   +1.22  519 |   +1.01 1475 |  Central Ark.
 513  Warren Keel               =  +2.19      329  |   +1.73  381 |   +0.46 1140 |   -1.36 1693 |  Radford
 514  Malique Ewin              =  +2.18      298  |   +1.97  286 |   +0.20 1429 |   +7.88  862 |  Oregon
 515  Tomislav Buljan           =  +2.18      302  |   +2.15  217 |   +0.03 1612 |  +10.77  639 |  Maryland
 516  Karim Rtail               =  +2.17      211  |   +3.15   45 |   -0.98 2617 |   +5.48 1086 |  Campbell
 517  Martin Carrere            =  +2.17      119  |   +1.24  632 |   +0.93  724 |  +28.11   35 |  Virginia
 518  Patrick Wessler           =  +2.17      342  |   +1.67  407 |   +0.50 1105 |  +11.09  613 |  UNCW
 519  Josh Gatete               =  +2.17      271  |   +1.22  641 |   +0.95  708 |   +8.87  785 |  Air Force
 520  Kamai Samuels             =  +2.17      311  |   +2.99   58 |   -0.82 2488 |   +9.44  740 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Torey Alston              =  +2.15      318  |   +2.68  108 |   -0.53 2185 |  +11.72  577 |  VCU
 522  James Nnaji               =  +2.15      111  |   +0.37 1333 |   +1.78  223 |  +23.08  108 |  George Mason
 523  Samis Calderon            =  +2.14      322  |   +0.64 1065 |   +1.51  368 |  +10.58  651 |  Butler
 524  RJ Johnson                =  +2.14      358  |   +0.44 1254 |   +1.70  272 |  +11.07  615 |  Mississippi St.
 525  Tajh Ariza                =  +2.14      211  |   +0.46 1228 |   +1.67  284 |   +9.38  743 |  Oregon
 526  Kevin Patton Jr.          =  +2.14      301  |   +1.60  439 |   +0.54 1069 |   -4.85 2021 |  Bethune-Cookman
 527  Denton Forsythe           =  +2.13      182  |   +0.64 1064 |   +1.50  375 |  +16.29  331 |  Tulsa
 528  Tristian Ford             =  +2.13      417  |   +2.48  149 |   -0.35 2004 |   +8.61  806 |  Dayton
 529  Gicarri Harris            =  +2.13      299  |   +2.95   64 |   -0.82 2487 |  +10.55  655 |  Purdue
 530  Rubén Prey                =  +2.12      404  |   +0.68 1020 |   +1.44  401 |  +12.58  527 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Gavin Placide             =  +2.12      422  |   +1.11  714 |   +1.02  661 |  +13.89  452 |  Wake Forest
 532  Matt Able                 =  +2.12      399  |   +1.82  345 |   +0.30 1318 |   +7.48  903 |  North Carolina
 533  Parker Robinson           =  +2.12      170  |   +1.62  430 |   +0.50 1108 |  +21.81  136 |  Oklahoma St.
 534  Timothy Bollin            =  +2.11      322  |   -0.11 1802 |   +2.22  109 |   +5.94 1038 |  Brown
 535  Isaia Howard              =  +2.11      335  |   +1.45  524 |   +0.66  949 |  +14.73  408 |  Iowa
 536  Conrad Martinez           =  +2.10      221  |   +0.91  842 |   +1.19  541 |  +16.88  308 |  High Point
 537  Josiah Lake II            =  +2.10      470  |   +1.73  378 |   +0.37 1231 |  +14.11  439 |  Oregon St.
 538  Armon Almuttar            =  +2.10      130  |   +0.52 1173 |   +1.58  328 |   +7.10  938 |  Northwestern St.
 539  Max Weisbrod              =  +2.10      427  |   +3.98   12 |   -1.88 3103 |   +3.71 1249 |  NIU
 540  Andrew Phillips           =  +2.09      221  |   +2.24  192 |   -0.14 1800 |  +19.37  207 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Kam Craft                 =  +2.09      417  |   +1.40  551 |   +0.69  922 |   +7.45  905 |  Georgia Tech
 542  DaKari Spear              =  +2.09      184  |   -0.52 2200 |   +2.61   59 |  +24.65   70 |  Texas Tech
 543  Isaiah Sy                 =  +2.09      269  |   +0.72  987 |   +1.37  441 |  +11.69  579 |  San Diego St.
 544  Amani Hansberry           =  +2.09      396  |   +1.48  510 |   +0.61 1003 |  +13.44  477 |  Virginia Tech
 545  DeMarcus Surratt          =  +2.08      246  |   +1.90  309 |   +0.18 1445 |   +1.21 1456 |  Bellarmine
 546  Malachi Richmond          =  +2.08      219  |   +1.30  599 |   +0.78  846 |   -0.97 1653 |  Eastern Wash.
 547  Anthony Ponga             =  +2.08      282  |   +1.57  455 |   +0.51 1094 |   +6.85  955 |  Cal St. Fullerton
 548  Bubz Alvarez              =  +2.08      280  |   +1.38  560 |   +0.70  918 |   +7.15  934 |  Houston Christian
 549  Imanuel Zorgvol           =  +2.08      201  |   +0.70 1008 |   +1.38  434 |   +1.43 1441 |  Hofstra
 550  Jordan Watford            =  +2.08      457  |   +2.55  134 |   -0.47 2131 |   +1.02 1473 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Dillan Shaw               =  +2.07      474  |   +1.64  412 |   +0.43 1174 |  +12.71  517 |  Arizona St.
 552  Jahnathan Lamothe         =  +2.06      262  |   +0.22 1477 |   +1.85  207 |  +10.85  631 |  UNCW
 553  Amari Evans               =  +2.06      239  |   +1.77  361 |   +0.29 1344 |  +26.28   48 |  Texas
 554  Alex Zakheim              =  +2.06      193  |   +1.02  774 |   +1.04  649 |  +11.80  567 |  Boston U.
 555  Max Vanlaningham          =  +2.06      113  |   +0.45 1239 |   +1.61  307 |   +5.31 1102 |  Long Beach St.
 556  Paulius Murauskas         =  +2.06      501  |   +1.32  587 |   +0.73  888 |  +12.99  499 |  Arizona St.
 557  Zaide Lowery              =  +2.05      280  |   +0.73  981 |   +1.32  470 |   +9.15  765 |  Dayton
 558  Noah Taitz                =  +2.05      153  |   +0.92  839 |   +1.13  583 |   +3.13 1309 |  Lindenwood
 559  Izzy Miles                =  +2.04      207  |   +1.26  623 |   +0.79  839 |   +4.19 1207 |  Northwestern St.
 560  Magoon Gwath              =  +2.04      263  |   +0.28 1410 |   +1.76  236 |  +14.43  427 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Chris Howell              =  +2.04      240  |   +2.07  241 |   -0.04 1684 |  +11.67  583 |  New Mexico
 562  Jojo McIver               =  +2.04      330  |   +0.90  855 |   +1.13  584 |   +5.18 1120 |  Colorado St.
 563  Arne Osojnik              =  +2.03      147  |   -0.12 1805 |   +2.15  121 |   +6.82  956 |  Northwestern St.
 564  Enel St. Bernard          =  +2.03      290  |   +0.98  801 |   +1.05  638 |   +1.46 1439 |  Sam Houston
 565  Carmelo Pacheco           =  +2.03      268  |   +2.87   79 |   -0.84 2496 |   +7.89  861 |  UCF
 566  Christian Brown           =  +2.03      105  |   +1.26  618 |   +0.77  860 |  +29.99   20 |  Ole Miss
 567  Malik Presley             =  +2.03      172  |   +0.79  922 |   +1.23  510 |  +19.53  201 |  George Mason
 568  Jonas Boulefaa            =  +2.03      206  |   +1.57  454 |   +0.45 1150 |  +21.47  146 |  Murray St.
 569  Naithan George            =  +2.02      458  |   +0.66 1039 |   +1.36  443 |  +14.51  422 |  Pittsburgh
 570  Bryson Tiller             =  +2.02      377  |   +1.16  682 |   +0.86  780 |  +11.67  581 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Davante Hackett           =  +2.02      235  |   +1.78  356 |   +0.23 1398 |  +10.57  652 |  Tennessee Tech
 572  Ben Waller                =  +2.02      214  |   +1.99  274 |   +0.02 1615 |   +1.53 1431 |  UC Riverside
 573  Emmanuel Manyuon          =  +2.02      339  |   -0.24 1939 |   +2.26  106 |   +8.38  823 |  Marshall
 574  Sammy Jackson             =  +2.01      120  |   +0.68 1022 |   +1.33  458 |  +23.59   98 |  VCU
 575  Joey Chammaa              =  +2.01      428  |   +1.10  719 |   +0.91  736 |   +7.89  860 |  San Jose St.
 576  Niccolo Moretti           =  +2.00      292  |   +1.36  570 |   +0.65  965 |  +10.57  653 |  Lamar University
 577  Darren Buchanan Jr.       =  +2.00      317  |   +0.60 1097 |   +1.40  425 |  +13.62  467 |  Rutgers
 578  Ethan Roberts             =  +2.00      334  |   +1.10  718 |   +0.90  742 |  +14.43  426 |  Notre Dame
 579  Mason Bendinger           =  +2.00      200  |   +1.62  428 |   +0.38 1219 |   +8.99  775 |  Western Mich.
 580  Guillaume Grotzinger      =  +2.00      365  |   +0.28 1406 |   +1.72  262 |   +6.92  949 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Kalu Anya                 =  +2.00      175  |   +0.22 1475 |   +1.78  225 |  +20.16  182 |  Virginia
 582  Mike Nwoko                =  +2.00      307  |   -0.10 1793 |   +2.10  133 |  +11.59  592 |  Xavier
 583  JaQualon "JQ" Roberts     =  +2.00      177  |   +0.95  818 |   +1.05  644 |  +18.59  236 |  Davidson
 584  Xavier Edmonds            =  +1.99      346  |   +1.33  586 |   +0.67  941 |  +15.12  383 |  TCU
 585  Alex Lloyd                =  +1.99      180  |   +1.97  287 |   +0.02 1617 |  +22.41  123 |  Florida
 586  Jalen Haralson            =  +1.98      231  |   +2.01  269 |   -0.03 1675 |  +12.92  506 |  Tennessee
 587  Shon Abaev                =  +1.98      192  |   +1.09  727 |   +0.89  759 |  +21.80  137 |  Florida St.
 588  Tylik Weeks               =  +1.97      425  |   +0.77  953 |   +1.20  534 |   +5.99 1031 |  Memphis
 589  Caleb Sanders             =  +1.97      353  |   +2.93   67 |   -0.97 2604 |   +6.12 1017 |  Tennessee Tech
 590  Ahmere Carson             =  +1.95      338  |   +0.95  817 |   +1.01  664 |   +0.15 1555 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Jaden Brown               =  +1.95      172  |   +0.44 1252 |   +1.51  365 |   +9.98  701 |  Fairfield
 592  Xzayvier Brown            =  +1.95      328  |   +0.26 1436 |   +1.70  275 |   +8.02  849 |  Oklahoma
 593  Kory Mincy                =  +1.95      392  |   +0.66 1047 |   +1.29  484 |  +14.09  441 |  South Carolina
 594  Rob Lee Jr.               =  +1.95      258  |   +1.60  436 |   +0.34 1271 |   +6.02 1024 |  Western Mich.
 595  CJ Shaw                   =  +1.94      279  |   +0.58 1115 |   +1.36  446 |  +13.49  475 |  UC Santa Barbara
 596  KJ LaMonte                =  +1.94      354  |   +0.79  931 |   +1.15  563 |   -1.67 1728 |  Mercer
 597  Tristan Vukotic           =  +1.94      137  |   +2.04  257 |   -0.10 1748 |  +11.48  597 |  Rice
 598  Mekhi Wallace             =  +1.93      154  |   +0.88  867 |   +1.05  640 |   +0.49 1531 |  A&M-Corpus Christi
 599  Josiah Sanders            =  +1.93      117  |   +1.31  595 |   +0.63  987 |   +2.75 1340 |  Montana
 600  Joah Chappelle            =  +1.92      287  |   +0.78  947 |   +1.15  571 |   +5.89 1043 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Ty Owens                  =  +1.92      340  |   +1.21  646 |   +0.71  908 |   +8.61  804 |  Tennessee Tech
 602  Kai Rogers                =  +1.92      250  |   +0.39 1321 |   +1.53  356 |   +9.39  742 |  Oklahoma
 603  Thomas Bassong            =  +1.91      290  |   +1.37  563 |   +0.54 1068 |  +12.67  519 |  Mississippi St.
 604  Braeden Smith             =  +1.91      439  |   +1.87  325 |   +0.04 1596 |  +12.56  528 |  Notre Dame
 605  Darrion Williams          =  +1.91      303  |   +0.82  902 |   +1.10  613 |  +15.45  370 |  Texas Tech
 606  Zvonimir Ivisic           =  +1.90      161  |   +0.42 1287 |   +1.48  385 |  +23.59   97 |  Illinois
 607  Jacolb Fredson-Cole       =  +1.89      403  |   +1.97  289 |   -0.08 1723 |   +3.55 1268 |  Georgia St.
 608  Sekou Konneh              =  +1.89      236  |   +1.91  307 |   -0.02 1660 |  +10.40  665 |  San Diego
 609  Adrian Wooley             =  +1.89      424  |   +1.50  495 |   +0.39 1200 |   +7.21  929 |  Louisville
 610  Braydon Hawthorne         =  +1.89      199  |   +0.89  862 |   +1.00  671 |  +13.70  463 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Renars Sondors            =  +1.89      213  |   +1.77  360 |   +0.12 1525 |  +11.75  573 |  Wyoming
 612  Chase Thompson            =  +1.89      388  |   -0.16 1853 |   +2.05  143 |   +3.95 1234 |  Clemson
 613  Malik Reneau              =  +1.89      265  |   +1.42  540 |   +0.47 1136 |  +19.86  193 |  Miami (FL)
 614  Jakai Newton              =  +1.89      364  |   +0.25 1446 |   +1.64  298 |   +2.62 1349 |  UMass Lowell
 615  Austin Maurer             =  +1.88      252  |   -0.47 2161 |   +2.35   91 |   +9.02  772 |  Stanford
 616  Qayden Samuels            =  +1.87      310  |   +1.60  438 |   +0.28 1358 |   +5.68 1066 |  Alabama
 617  Maxim Klitschko           =  +1.87      186  |   +1.01  781 |   +0.87  775 |   +4.57 1168 |  East Carolina
 618  Styles Phipps             =  +1.87      379  |   +0.92  838 |   +0.95  705 |  +11.87  562 |  Nevada
 619  Bryce Slay                =  +1.87      388  |   +1.21  643 |   +0.66  954 |   +7.50  902 |  Marshall
 620  Fawaz "Tacko" Ifaola      =  +1.87      221  |   +1.84  338 |   +0.03 1607 |   +4.36 1193 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Halvine Dzellat           =  +1.86      378  |   +0.51 1181 |   +1.35  452 |  +10.48  659 |  Seattle U
 622  Okku Federiko             =  +1.86      325  |   +1.07  736 |   +0.79  841 |   +2.45 1367 |  Northwestern
 623  Kajus Kublickas           =  +1.86      312  |   +0.63 1072 |   +1.23  514 |   +1.32 1446 |  South Dakota
 624  Amarion Dickerson         =  +1.86      272  |   +1.75  372 |   +0.11 1532 |  +10.83  633 |  Grand Canyon
 625  Kaiden Bailey             =  +1.85      203  |   +0.66 1043 |   +1.19  538 |   +9.90  707 |  Georgia Tech
 626  Anton Bonke               =  +1.85      178  |   -0.21 1905 |   +2.06  139 |  +20.40  176 |  Michigan St.
 627  Marcus Millender          =  +1.85      391  |   +1.52  482 |   +0.33 1288 |  +13.52  474 |  Georgia
 628  Brogan Madson             =  +1.85      243  |   +1.02  772 |   +0.83  804 |   +7.57  894 |  St. Thomas (MN)
 629  Davis Fogle               =  +1.85      371  |   +0.80  919 |   +1.05  641 |   +6.62  980 |  Gonzaga
 630  Malik Mack                =  +1.85      476  |   +0.92  837 |   +0.93  727 |   +5.38 1095 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Kenny Noland              =  +1.85      174  |   -0.12 1813 |   +1.97  164 |  +14.02  444 |  Michigan
 632  Jahari Williamson         =  +1.85      380  |   +0.98  803 |   +0.87  774 |   +7.54  898 |  Pepperdine
 633  Ryan Beasley              =  +1.84      428  |   +1.06  747 |   +0.78  853 |   +5.91 1041 |  Washington
 634  Kruz McClure              =  +1.84      295  |   -0.25 1956 |   +2.09  135 |  +14.65  413 |  DePaul
 635  Koren Johnson             =  +1.83      189  |   -0.05 1739 |   +1.89  191 |   +6.30 1003 |  Portland St.
 636  Jackson Fields            =  +1.83      334  |   +1.76  369 |   +0.07 1573 |   +6.69  970 |  Georgia Tech
 637  Tavari Johnson            =  +1.83      371  |   +2.18  211 |   -0.35 1996 |   +4.16 1214 |  Col. of Charleston
 638  Nils Cooper               =  +1.82      313  |   +0.92  841 |   +0.91  739 |   +8.23  833 |  UC Irvine
 639  Jacob Bannarbie           =  +1.82      290  |   +0.60 1103 |   +1.22  517 |   +8.13  840 |  Providence
 640  Kash Polk                 =  +1.82      198  |   +1.15  686 |   +0.67  944 |   +4.19 1210 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Trent Mosquera            =  +1.82      387  |   +1.03  767 |   +0.79  833 |   +8.19  836 |  Tennessee Tech
 642  Gallagher Placide         =  +1.81      303  |   +0.99  795 |   +0.83  805 |  +15.77  354 |  Wake Forest
 643  Xabi Lopez                =  +1.81      123  |   +1.61  432 |   +0.21 1422 |   +8.57  809 |  Abilene Christian
 644  Caleb Foster              =  +1.81      279  |   +1.78  358 |   +0.03 1606 |  +13.75  462 |  Duke
 645  CJ Worsham                =  +1.81      217  |   +1.31  593 |   +0.50 1110 |   +0.69 1506 |  A&M-Corpus Christi
 646  Siebe Ledegen             =  +1.80      310  |   +1.57  456 |   +0.24 1393 |   +8.69  795 |  Ohio
 647  Zach Halligan             =  +1.80      214  |   +0.44 1251 |   +1.36  447 |  +12.38  539 |  Akron
 648  Vincent Neugebauer        =  +1.80      313  |   +0.32 1370 |   +1.48  389 |   +4.19 1208 |  Belmont
 649  RaSheed Jones             =  +1.80      222  |   +1.14  689 |   +0.65  957 |  +14.93  398 |  Rutgers
 650  Nordin Kapic              =  +1.79      363  |   +1.74  376 |   +0.05 1589 |   -0.08 1579 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Owen Freeman              =  +1.79      218  |   +2.49  148 |   -0.70 2380 |  +16.64  315 |  Auburn
 652  Carlos Medlock Jr.        =  +1.79      190  |   +1.59  447 |   +0.20 1427 |  +18.21  249 |  Michigan St.
 653  Money Williams            =  +1.79      336  |   +1.16  683 |   +0.63  980 |  +11.87  563 |  Boston College
 654  Khaafiq Myers             =  +1.79      414  |   +0.41 1301 |   +1.38  430 |  +10.06  694 |  Saint Joseph's
 655  Jayden Jones              =  +1.79      219  |   -0.35 2038 |   +2.13  125 |   +4.58 1167 |  Tennessee St.
 656  Rashad King               =  +1.79      484  |   +0.94  823 |   +0.84  791 |   -0.75 1633 |  Northeastern
 657  Trey Pearson              =  +1.78      171  |   +0.58 1123 |   +1.21  528 |  +19.20  217 |  High Point
 658  Mervedi Miteo             =  +1.78      112  |   +1.21  645 |   +0.57 1043 |  +21.34  150 |  Rutgers
 659  Brayden Boe               =  +1.78      184  |   +0.78  938 |   +1.00  673 |  +22.40  124 |  Utah St.
 660  Elliot Cadeau             =  +1.77      454  |   +0.49 1206 |   +1.29  485 |   +9.59  725 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Justin Román              =  +1.77      227  |   +0.45 1248 |   +1.33  465 |   +7.55  897 |  FIU
 662  Owen Foxwell              =  +1.77      392  |   +0.10 1582 |   +1.67  283 |   +6.64  977 |  Wisconsin
 663  Darnell Lloyd IV          =  +1.77      200  |   -0.88 2497 |   +2.65   51 |  +10.11  688 |  Boston U.
 664  Cole Franklin             =  +1.77      252  |   +0.77  952 |   +1.00  668 |   +6.35  998 |  North Texas
 665  Jonathan Griman           =  +1.77      182  |   +0.13 1556 |   +1.64  297 |  +13.20  487 |  Arizona St.
 666  TJ Drain                  =  +1.76      167  |   +1.90  311 |   -0.14 1792 |  +14.10  440 |  Liberty
 667  Jakub Szumert             =  +1.76      293  |   +0.11 1572 |   +1.65  292 |  +15.28  378 |  SMU
 668  Brayden Gross             =  +1.75      270  |   +1.82  346 |   -0.06 1710 |   +4.24 1202 |  NIU
 669  Sayerr Senghore           =  +1.75      112  |   +1.26  614 |   +0.49 1115 |   +7.98  852 |  Binghamton
 670  Christian Reeves          =  +1.75      123  |   +1.39  559 |   +0.37 1237 |  +19.53  202 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Jordan Burks              =  +1.75      268  |   +2.13  221 |   -0.38 2031 |  +15.50  365 |  Oklahoma St.
 672  Goc Malual                =  +1.75      136  |   -1.33 2832 |   +3.08   19 |  +15.00  390 |  Colorado
 673  Jason Clarke Jr.          =  +1.74      231  |   +0.96  812 |   +0.78  852 |   +5.06 1128 |  IU Indy
 674  Brady Dunlap              =  +1.74      223  |   +0.64 1063 |   +1.10  606 |  +15.45  369 |  Georgia
 675  Braden Pierce             =  +1.74      259  |   +0.43 1263 |   +1.31  473 |   +6.10 1019 |  Col. of Charleston
 676  Macon Emory               =  +1.73      252  |   +0.54 1151 |   +1.19  539 |  +11.73  576 |  Tulsa
 677  Divine Ugochukwu          =  +1.73      296  |   +0.63 1074 |   +1.10  604 |  +19.33  209 |  LSU
 678  Khaden Bennett            =  +1.73      377  |   +1.55  464 |   +0.18 1454 |  +10.75  640 |  Wyoming
 679  Jordan Smith Jr           =  +1.73      374  |   +1.86  328 |   -0.13 1785 |  +10.45  661 |  Arkansas
 680  Jovan Milicevic           =  +1.73      369  |   +0.80  913 |   +0.92  730 |  +10.06  695 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  B.J. Edwards              =  +1.73      385  |   +0.87  871 |   +0.85  785 |   +9.18  762 |  Oklahoma
 682  Panagiotis Pagonis        =  +1.72      285  |   +0.79  927 |   +0.93  722 |   +4.66 1155 |  Drexel
 683  Arrinten Page             =  +1.72      288  |   +0.22 1472 |   +1.50  372 |   +6.26 1006 |  Providence
 684  Robert Vaihola            =  +1.72      341  |   +0.49 1198 |   +1.22  518 |   +9.76  718 |  San Jose St.
 685  Aziz Olajuwon             =  +1.72      343  |   +1.10  722 |   +0.62  995 |   +8.44  817 |  Stanford
 686  Mark Mitchell             =  +1.71      242  |   +1.56  461 |   +0.16 1480 |  +16.29  332 |  Missouri
 687  Shaun Arnold              =  +1.71      289  |   +0.59 1106 |   +1.12  590 |   +9.65  724 |  Tennessee Tech
 688  Sebastian Rancik          =  +1.71      456  |   +2.10  234 |   -0.39 2046 |  +11.59  593 |  Florida St.
 689  Jason Crowe Jr            =  +1.71      433  |   +0.91  850 |   +0.81  824 |  +10.99  622 |  Missouri
 690  Ayden Evans               =  +1.71      279  |   +0.11 1573 |   +1.61  308 |   -0.74 1632 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Dylan Darling             =  +1.71      389  |   -0.04 1718 |   +1.75  244 |  +11.49  595 |  Grand Canyon
 692  Trent Perry               =  +1.71      346  |   +0.57 1127 |   +1.13  582 |  +18.19  251 |  UCLA
 693  LeJuan Watts              =  +1.70      393  |   +1.70  392 |   +0.00 1635 |   +5.46 1089 |  Washington
 694  Andrea Holden             =  +1.70      342  |   +1.60  437 |   +0.10 1542 |  +10.67  644 |  Wright St.
 695  Jake Fiegen               =  +1.70      459  |   +0.05 1631 |   +1.65  296 |   +8.37  824 |  Villanova
 696  M.J. Wardlow              =  +1.70      247  |   +1.76  370 |   -0.06 1703 |   +5.97 1035 |  Lamar University
 697  Drayton Jones             =  +1.70      334  |   +1.54  472 |   +0.16 1478 |   +9.82  712 |  Butler
 698  Avantae Parker            =  +1.70      367  |   +0.84  889 |   +0.86  779 |   +1.01 1474 |  Queens (NC)
 699  Brigham Rogers            =  +1.69      383  |   +0.08 1600 |   +1.61  305 |  +18.45  240 |  Murray St.
 700  Brant Byers               =  +1.68      305  |   -0.32 2010 |   +2.00  156 |   +8.02  846 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Brewer Carruth            =  +1.68      111  |   -0.10 1790 |   +1.78  227 |   +4.33 1194 |  Southern Miss.
 702  Pharaoh Compton           =  +1.68      161  |   +1.40  553 |   +0.28 1347 |   +6.95  948 |  Oregon
 703  Stewart Erhart            =  +1.67      112  |   +0.98  797 |   +0.69  926 |   +7.74  873 |  Green Bay
 704  Rakim Chaney              =  +1.67      407  |   +0.53 1156 |   +1.14  580 |   +5.67 1067 |  Valparaiso
 705  Andreas Holst             =  +1.67      139  |   +2.02  264 |   -0.35 1999 |   +6.59  984 |  FIU
 706  Dorian Grosber            =  +1.67      474  |   +1.06  745 |   +0.61 1005 |   -0.72 1631 |  Northeastern
 707  Kameron Taylor            =  +1.66      459  |   +1.89  315 |   -0.23 1877 |  +10.57  654 |  Florida St.
 708  Buddy Hammer Jr.          =  +1.66      198  |   +0.54 1154 |   +1.13  586 |  +12.72  516 |  Akron
 709  Tama Isaac                =  +1.66      321  |   +0.91  849 |   +0.75  874 |   +7.45  906 |  UC Irvine
 710  Gabe Oldham               =  +1.66      297  |   +0.54 1150 |   +1.12  592 |   +2.53 1359 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Amare Bynum               =  +1.66      477  |   +2.06  248 |   -0.40 2063 |   +8.61  807 |  Ohio St.
 712  Michael Phillips II       =  +1.66      158  |   +0.93  828 |   +0.72  898 |  +21.63  142 |  Marquette
 713  Corneilous Williams       =  +1.64      217  |   +2.84   82 |   -1.19 2778 |   +6.75  965 |  Memphis
 714  Marcus Kell               =  +1.64      337  |   +1.60  441 |   +0.04 1594 |   +8.62  803 |  Furman
 715  Riccardo Greppi           =  +1.64      203  |   +0.05 1638 |   +1.59  319 |   +1.76 1416 |  Sam Houston
 716  AJ Levine                 =  +1.63      176  |   -0.03 1716 |   +1.66  285 |   +5.72 1061 |  Penn
 717  Teodor Simic              =  +1.63      196  |   +0.68 1029 |   +0.95  704 |   +2.01 1398 |  UT Arlington
 718  Chadlyn Traylor           =  +1.63      332  |   +1.12  700 |   +0.50 1102 |  +10.93  627 |  Wright St.
 719  Bruno Alocen              =  +1.63      211  |   +0.73  985 |   +0.90  744 |   +7.82  869 |  Valparaiso
 720  Maxim Logue               =  +1.62      148  |   -0.04 1717 |   +1.66  289 |  +11.03  617 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Cole Cloer                =  +1.62      274  |   +0.79  929 |   +0.83  802 |   +5.75 1056 |  Alabama
 722  Jameel Brown              =  +1.62      210  |   +0.13 1554 |   +1.49  377 |   +8.22  834 |  Delaware
 723  Justin Nordin             =  +1.62      126  |   +0.16 1525 |   +1.46  392 |   +0.96 1481 |  Navy
 724  Ilija Milijasevic         =  +1.62      367  |   +1.24  631 |   +0.38 1218 |   +9.56  728 |  Wright St.
 725  Jake Wahlin               =  +1.62      307  |   +0.38 1323 |   +1.24  506 |  +14.29  433 |  BYU
 726  Jace Whiting              =  +1.62      262  |   +1.55  470 |   +0.07 1575 |   +9.52  733 |  UTEP
 727  Malachi Moreno            =  +1.61      369  |   +2.27  180 |   -0.66 2338 |   +9.65  723 |  Kentucky
 728  Acen Jimenez              =  +1.61      187  |   +1.11  713 |   +0.51 1100 |   +7.58  892 |  Dartmouth
 729  Elijah Moore              =  +1.61      359  |   +1.56  462 |   +0.05 1587 |   +7.25  925 |  McNeese
 730  Kaspar Sepp               =  +1.61      272  |   +0.95  820 |   +0.66  947 |   +4.82 1146 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Oskar Giltay              =  +1.61      186  |   -0.12 1814 |   +1.73  253 |  +15.95  346 |  UConn
 732  Tyler Jackson             =  +1.60      143  |   +0.56 1134 |   +1.04  647 |   +0.84 1494 |  Hampton
 733  Eric Michaels             =  +1.60      270  |   +0.20 1499 |   +1.41  420 |   +4.17 1213 |  American
 734  Griffen Goodbary          =  +1.60      117  |   +0.06 1624 |   +1.54  347 |   +8.90  782 |  Drake
 735  Jaquay Randolph           =  +1.60      322  |   +1.35  573 |   +0.25 1385 |   +0.49 1530 |  Portland St.
 736  Trent Perry               =  +1.60      160  |   +2.04  259 |   -0.44 2093 |  +16.75  313 |  Kansas
 737  Derrick Green             =  +1.60      225  |   -1.02 2609 |   +2.62   58 |   +2.97 1322 |  Coastal Carolina
 738  Chaz Watson               =  +1.60      278  |   +1.17  671 |   +0.42 1175 |   +9.27  753 |  Arkansas St.
 739  Lino Mark                 =  +1.60      325  |   +1.21  647 |   +0.39 1203 |  +12.49  534 |  Rutgers
 740  Keelan Steele             =  +1.59      163  |   +0.76  959 |   +0.83  801 |   +4.49 1177 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Braden Hausen             =  +1.59      375  |   +0.44 1257 |   +1.16  562 |  +11.23  605 |  High Point
 742  Chris Tadjo               =  +1.59      262  |   +0.04 1646 |   +1.55  344 |   +9.16  763 |  Santa Clara
 743  Bilal Abdur-Rahman        =  +1.58      156  |   +0.16 1526 |   +1.43  406 |   +0.78 1498 |  Alabama A&M
 744  Jadis Jones               =  +1.57      250  |   +0.27 1418 |   +1.30  475 |  +12.37  541 |  Southern California
 745  Anthony Nimani            =  +1.57      247  |   +0.78  940 |   +0.79  834 |   +5.57 1076 |  Cornell
 746  Dallis Dillard            =  +1.56      274  |   +0.76  957 |   +0.80  831 |   +3.56 1264 |  Temple
 747  Isaac Celiscar            =  +1.56      277  |   +0.71  998 |   +0.85  787 |  +15.37  374 |  Baylor
 748  Shane Cherry              =  +1.56      285  |   +1.21  652 |   +0.35 1255 |   -1.15 1679 |  Mercer
 749  Zach Philipkoski          =  +1.56      410  |   +1.19  660 |   +0.37 1234 |   +9.93  706 |  St. Bonaventure
 750  Finley Bizjack            =  +1.56      250  |   +0.28 1409 |   +1.28  491 |  +15.49  366 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Courterius Scott          =  +1.56      175  |   -1.19 2751 |   +2.75   40 |   +7.70  881 |  SFA
 752  Trevor Mullin             =  +1.55      368  |   +1.15  685 |   +0.40 1195 |   -3.07 1846 |  Yale
 753  Todd Brogna               =  +1.55      314  |   +0.05 1632 |   +1.50  374 |   +0.76 1499 |  Merrimack
 754  Jayden Tyler              =  +1.55      167  |   +0.31 1379 |   +1.23  509 |   -0.24 1593 |  Youngstown St.
 755  Jaxon Johnson             =  +1.55      220  |   +0.77  954 |   +0.78  854 |   +6.60  982 |  Utah
 756  Isaiah Henry              =  +1.54      386  |   +1.16  680 |   +0.38 1215 |   -1.08 1670 |  Queens (NC)
 757  Tanner Davis              =  +1.54      113  |   +1.03  768 |   +0.52 1089 |   +9.29  750 |  Utah Valley
 758  Walter Campbell           =  +1.54      171  |   -0.04 1729 |   +1.59  323 |   -5.59 2099 |  LSU New Orleans
 759  Malick Kordel             =  +1.54      214  |   +0.77  949 |   +0.77  861 |  +18.13  255 |  Minnesota
 760  Kenyon Giles              =  +1.53      348  |   +1.73  382 |   -0.19 1849 |  +11.60  590 |  Wichita St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Samson Aletan             =  +1.53      111  |   -0.50 2180 |   +2.03  151 |  +13.84  455 |  Providence
 762  Adrian Myers              =  +1.53      327  |   +0.66 1046 |   +0.87  772 |   +9.52  732 |  James Madison
 763  Akai Fleming              =  +1.53      113  |   +1.18  667 |   +0.35 1265 |  +20.39  177 |  Cincinnati
 764  Kachi Nzeh                =  +1.53      310  |   +0.22 1469 |   +1.30  477 |   +4.90 1141 |  Delaware
 765  Roddie Anderson III       =  +1.52      389  |   +0.01 1676 |   +1.51  364 |   +8.23  832 |  Seton Hall
 766  Jaylon Dean-Vines         =  +1.52      247  |   +1.25  627 |   +0.28 1359 |   +8.89  784 |  McNeese
 767  Kobi Williams             =  +1.52      308  |   +1.65  410 |   -0.13 1782 |  +10.39  667 |  Tulsa
 768  Kendyl Sanders            =  +1.52      140  |   +0.96  813 |   +0.56 1051 |  +16.19  334 |  Mississippi St.
 769  Roor Akhuar               =  +1.52      243  |   +0.54 1149 |   +0.98  687 |  +11.40  599 |  Fordham
 770  Madden Collins            =  +1.52      417  |   +1.98  285 |   -0.46 2120 |   +1.41 1442 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Martin Kalu               =  +1.52      297  |   +1.52  483 |   -0.01 1648 |   +3.55 1266 |  Col. of Charleston
 772  Dez White                 =  +1.52      235  |   +1.00  791 |   +0.52 1086 |   +5.17 1121 |  Temple
 773  Sean Logan                =  +1.51      382  |   -0.66 2299 |   +2.17  117 |  +10.26  676 |  Saint Joseph's
 774  D.J. Wagner               =  +1.50      367  |   +1.08  728 |   +0.42 1179 |   +8.39  822 |  Maryland
 775  Jermaine Washington       =  +1.49      285  |   +0.35 1342 |   +1.14  574 |   -1.71 1733 |  New Mexico St.
 776  Tyler Bike                =  +1.49      448  |   +0.26 1425 |   +1.23  513 |   -2.86 1827 |  New Hampshire
 777  Connor Igoe               =  +1.49      389  |   +0.19 1507 |   +1.30  476 |   +7.63  891 |  Columbia
 778  Maper Maker               =  +1.49      121  |   +2.06  244 |   -0.58 2234 |  +18.40  245 |  Arkansas
 779  Shane Kirker              =  +1.49      265  |   +1.68  400 |   -0.20 1854 |   -5.55 2094 |  Mercyhurst
 780  Antione West              =  +1.49      357  |   +1.24  629 |   +0.24 1391 |   +8.68  796 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Ace Buckner               =  +1.48      472  |   +1.88  319 |   -0.40 2059 |   +1.63 1425 |  Clemson
 782  Tylen Riley               =  +1.48      240  |   +0.42 1277 |   +1.06  635 |  +13.81  457 |  Cincinnati
 783  Cedric Taylor III         =  +1.48      486  |   -0.54 2213 |   +2.02  152 |   +1.99 1401 |  Howard
 784  Austin Swartz             =  +1.48      373  |   +0.70 1006 |   +0.78  850 |   +6.95  947 |  Creighton
 785  Mekhi Lowery              =  +1.48      371  |   +0.55 1139 |   +0.93  728 |   +5.89 1046 |  UIC
 786  Benjamin Ahmed            =  +1.48      169  |   +0.31 1384 |   +1.17  554 |  +18.48  239 |  Oklahoma St.
 787  Felipe Patino             =  +1.48      273  |   -0.44 2137 |   +1.91  184 |   -3.45 1881 |  Stonehill
 788  Michael Zanoni            =  +1.47      467  |   +1.40  552 |   +0.08 1564 |   +2.53 1357 |  Penn
 789  Grant Randall             =  +1.47      418  |   +1.48  507 |   -0.01 1656 |   +6.73  967 |  Dayton
 790  Will Garlock              =  +1.47      218  |   +0.04 1647 |   +1.43  407 |   +7.15  935 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Vaughn Weems              =  +1.46      378  |   +1.07  744 |   +0.40 1197 |  +10.32  672 |  Nevada
 792  Dominykas Daubaris        =  +1.46      188  |   +2.06  246 |   -0.60 2272 |  +12.64  521 |  California
 793  Kaden Magwood             =  +1.46      194  |   +1.23  634 |   +0.23 1400 |  +16.02  343 |  Murray St.
 794  Myles Rigsby              =  +1.46      363  |   -0.22 1915 |   +1.68  282 |   +9.89  709 |  Tulsa
 795  Kavien Jones              =  +1.46      160  |   +0.28 1407 |   +1.18  547 |   +7.77  872 |  Tennessee St.
 796  Elijah Price              =  +1.46      395  |   +1.71  385 |   -0.26 1908 |  +10.47  660 |  Nevada
 797  Caleb Embeya              =  +1.46      229  |   +1.30  601 |   +0.16 1479 |   +6.31 1002 |  Towson
 798  Michael Marcus Jr.        =  +1.45      148  |   +1.10  721 |   +0.36 1251 |  +17.98  259 |  George Mason
 799  Jaziah Harper             =  +1.45      231  |   +2.70  104 |   -1.25 2812 |   -0.20 1589 |  North Dakota St.
 800  Jonathan Sanderson        =  +1.45      222  |   +1.30  597 |   +0.15 1486 |  +11.20  608 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Jeremy Clayville          =  +1.45      143  |   +0.38 1324 |   +1.06  633 |   +0.55 1521 |  Le Moyne
 802  Gavin Sykes               =  +1.45      312  |   +0.08 1595 |   +1.36  445 |  +12.32  543 |  TCU
 803  Bo Ogden                  =  +1.44      163  |   -0.49 2175 |   +1.93  178 |  +24.99   68 |  Texas
 804  Jacob Dar                 =  +1.44      288  |   +0.61 1093 |   +0.83  803 |   +3.34 1291 |  Rice
 805  Andrew Alekseyenko        =  +1.44      235  |   +0.63 1071 |   +0.80  826 |   +2.07 1395 |  Colgate
 806  Gage Mayfield             =  +1.43      116  |   +0.17 1518 |   +1.26  495 |  +14.48  423 |  Oklahoma
 807  Frankquon Sherman         =  +1.43      256  |   +0.25 1440 |   +1.18  546 |  +12.53  530 |  High Point
 808  Drew Scharnowski          =  +1.43      106  |   +1.25  626 |   +0.18 1448 |  +18.05  258 |  Duke
 809  Jaden Matingou            =  +1.43      245  |   +0.50 1194 |   +0.93  721 |   +8.00  851 |  Hawaii
 810  Ryan Mela                 =  +1.43      271  |   -0.14 1840 |   +1.57  330 |   +3.25 1297 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Gerard O'Keefe            =  +1.43      370  |   +1.11  709 |   +0.31 1309 |   +7.71  880 |  Columbia
 812  CJ Brown                  =  +1.42      346  |   +1.05  754 |   +0.37 1227 |  +12.26  550 |  High Point
 813  Cooper Haynes             =  +1.42      125  |   +0.80  917 |   +0.62  990 |   +8.20  835 |  Belmont
 814  Brock Mendoza             =  +1.42      153  |   +1.30  596 |   +0.11 1527 |   -0.98 1656 |  Central Mich.
 815  Zach Kinziger             =  +1.42      200  |   +1.22  642 |   +0.20 1434 |   +9.42  741 |  Wisconsin
 816  Milan Momcilovic          =  +1.42      461  |   +1.17  674 |   +0.24 1389 |   +8.63  800 |  Kentucky
 817  Jake DiMichele            =  +1.42      279  |   +0.75  970 |   +0.66  945 |   +8.63  801 |  Duquesne
 818  Justin Neely              =  +1.42      246  |   +2.09  238 |   -0.67 2350 |   +9.23  755 |  Colorado
 819  Andrew Osasuyi            =  +1.41      141  |   +0.53 1163 |   +0.89  764 |  +16.94  307 |  Georgia
 820  Rikus Schulte             =  +1.41      219  |   +0.52 1179 |   +0.90  747 |  +11.21  607 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Derin Saran               =  +1.41      445  |   +2.32  171 |   -0.90 2560 |   +5.69 1064 |  Richmond
 822  Will Heimbrodt            =  +1.41      403  |   -0.08 1763 |   +1.49  380 |  +11.82  566 |  Seattle U
 823  Brian Harris              =  +1.41      118  |   +0.26 1437 |   +1.15  565 |   +4.41 1184 |  South Carolina St.
 824  Khalil London             =  +1.41      287  |   +0.74  978 |   +0.67  939 |  -10.30 2522 |  ULM
 825  BJ Ranson                 =  +1.40      399  |   -0.33 2023 |   +1.74  250 |  +10.15  687 |  Saint Joseph's
 826  CADE.TYSON                =  +1.40      170  |   +2.06  250 |   -0.66 2335 |  +15.71  356 |  Minnesota
 827  Kaden Johnson             =  +1.40      218  |   +0.04 1654 |   +1.37  442 |   +4.61 1160 |  Eastern Mich.
 828  Taylor Bol Bowen          =  +1.40      122  |   +0.93  830 |   +0.47 1131 |  +12.53  531 |  Oregon
 829  Dusty Stromer             =  +1.40      412  |   +1.03  765 |   +0.37 1230 |   +5.30 1104 |  San Diego
 830  David Douglas Jr.         =  +1.40      386  |   +1.53  478 |   -0.13 1783 |   +3.25 1296 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Trent Egbiremolen         =  +1.40      544  |   +1.52  485 |   -0.12 1775 |   +5.22 1112 |  Siena
 832  Tristan Beckford          =  +1.39      290  |   +1.59  442 |   -0.20 1852 |   +3.49 1276 |  Bowling Green
 833  Brett Decker Jr.          =  +1.39      268  |   +1.07  742 |   +0.32 1296 |  +17.43  281 |  Baylor
 834  Michael Belle             =  +1.39      245  |   +1.26  616 |   +0.12 1516 |  +10.33  671 |  VCU
 835  Pop Isaacs                =  +1.38      381  |   +0.74  980 |   +0.65  968 |   +9.19  760 |  Oklahoma
 836  Jonovan Wilkinson         =  +1.38      182  |   +1.08  731 |   +0.30 1321 |   +7.15  933 |  St. Thomas (MN)
 837  Abdramane Siby            =  +1.38      195  |   +0.36 1336 |   +1.02  660 |  +18.45  241 |  Syracuse
 838  Kyran Tilley              =  +1.38      388  |   -0.61 2270 |   +2.00  159 |   +5.88 1047 |  Louisiana Tech
 839  Peyton Law                =  +1.38      246  |   +0.20 1484 |   +1.17  553 |   +1.44 1440 |  South Alabama
 840  Brice Dessert             =  +1.37      277  |   +0.43 1262 |   +0.94  715 |  +17.96  262 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Rob Dockery               =  +1.37      289  |   +0.79  933 |   +0.59 1028 |   +0.44 1533 |  La Salle
 842  Garrett Johnson           =  +1.37      373  |   +1.39  558 |   -0.02 1665 |   +7.41  910 |  South Fla.
 843  Liutauras Lelevicius      =  +1.37      406  |   +0.97  808 |   +0.40 1192 |   +2.58 1355 |  Clemson
 844  Jordan Frison             =  +1.37      302  |   +1.50  498 |   -0.13 1778 |  +10.45  663 |  Wichita St.
 845  Jaland Lowe               =  +1.37      529  |   +1.69  397 |   -0.33 1975 |   +6.88  952 |  Georgetown
 846  Baron Walker              =  +1.37      144  |   +1.31  594 |   +0.06 1585 |  +11.02  618 |  Butler
 847  Aleks Alston              =  +1.36      241  |   +0.95  815 |   +0.41 1185 |   +3.58 1261 |  UAB
 848  Preston Squire            =  +1.36      272  |   +0.08 1601 |   +1.29  486 |   +4.19 1209 |  Bowling Green
 849  Martin Kheil              =  +1.36      198  |   -0.06 1743 |   +1.42  415 |   +5.65 1070 |  Iona
 850  Jasen Green               =  +1.36      220  |   +1.22  639 |   +0.14 1501 |   +6.47  991 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Gage Lattimore            =  +1.36      195  |   +0.22 1470 |   +1.14  576 |   +9.48  737 |  James Madison
 852  Ty Pence                  =  +1.36      286  |   +0.68 1019 |   +0.68  932 |   +9.97  703 |  Akron
 853  Jonah Hinton              =  +1.36      329  |   +1.26  621 |   +0.10 1545 |  +11.04  616 |  Rhode Island
 854  Avery Thomas II           =  +1.35      265  |   +0.26 1431 |   +1.09  614 |   +6.65  974 |  Kennesaw St.
 855  Evan Sterck               =  +1.35      233  |   +0.46 1232 |   +0.89  758 |   -8.90 2405 |  Jacksonville
 856  Zacch Wiggins             =  +1.35      412  |   +1.17  677 |   +0.18 1449 |   +5.69 1065 |  Old Dominion
 857  Trevon Lewis              =  +1.35      181  |   +0.67 1034 |   +0.68  930 |  -10.84 2579 |  Texas Southern
 858  Chuck Bailey III          =  +1.35      314  |   +1.33  581 |   +0.02 1624 |   +6.20 1011 |  Delaware
 859  Harry Bates               =  +1.34      247  |   +0.53 1159 |   +0.81  819 |   +0.01 1569 |  Denver
 860  Nolan Winter              =  +1.34      360  |   +0.24 1452 |   +1.10  607 |   +6.21 1010 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Julien Gomez              =  +1.34      207  |   +0.45 1244 |   +0.89  755 |   +6.04 1023 |  Western Mich.
 862  DeShawn Harris-Smith      =  +1.34      374  |   +0.39 1317 |   +0.95  709 |   +4.06 1226 |  Delaware
 863  Noah Meeusen              =  +1.34      356  |   +0.90  860 |   +0.44 1162 |  +10.32  673 |  DePaul
 864  Cameron Holmes            =  +1.34      246  |   +1.17  673 |   +0.16 1474 |  +15.47  367 |  Arizona
 865  Elisee Assui              =  +1.33      328  |   +0.66 1045 |   +0.67  940 |  +10.60  648 |  Florida St.
 866  Cam Miles                 =  +1.33      379  |   +1.93  301 |   -0.60 2263 |   +2.16 1385 |  UNLV
 867  Ladji Coulibaly           =  +1.33      158  |   +0.05 1630 |   +1.28  492 |  +13.96  449 |  Seattle U
 868  Troy Plumtree             =  +1.33      189  |   +2.17  212 |   -0.84 2503 |   -1.97 1747 |  Cal Poly
 869  Darius Adams              =  +1.33      228  |   +0.07 1610 |   +1.26  498 |  +13.66  466 |  NC State
 870  Miles Rubin               =  +1.33      296  |   +0.55 1146 |   +0.78  849 |  +11.22  606 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Bubu Benjamin             =  +1.33      353  |   +0.49 1207 |   +0.84  795 |   +5.99 1030 |  Old Dominion
 872  Onyx Nnani                =  +1.33      397  |   +0.23 1463 |   +1.10  609 |   -4.01 1940 |  Bryant
 873  Diego Trejo-Delgado       =  +1.32      181  |   +0.81  908 |   +0.51 1092 |   -0.10 1581 |  Idaho
 874  Conrad Luczynski          =  +1.32      132  |   +0.98  800 |   +0.34 1268 |   -2.25 1775 |  Central Mich.
 875  Devin Vanterpool          =  +1.32      200  |   -0.43 2131 |   +1.75  240 |   +5.18 1119 |  Providence
 876  Jaden Steppe              =  +1.32      216  |   +1.29  603 |   +0.03 1608 |   +3.52 1271 |  Montana St.
 877  Jevon Hill                =  +1.32      263  |   +1.39  554 |   -0.07 1720 |   +7.43  907 |  San Diego
 878  Brandon Garrison          =  +1.32      292  |   +1.95  296 |   -0.64 2310 |   +5.72 1060 |  Alabama
 879  Fynn Lastring             =  +1.32      239  |   +0.58 1114 |   +0.73  890 |   +6.98  946 |  New Mexico
 880  Kennard Davis Jr.         =  +1.31      358  |   +0.20 1490 |   +1.11  596 |   +9.97  702 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Aginaldo Neto             =  +1.31      442  |   +1.09  723 |   +0.22 1416 |   +8.33  825 |  Boise St.
 882  Jahki Gupton              =  +1.31      194  |   +3.23   38 |   -1.92 3111 |   -4.99 2037 |  Norfolk St.
 883  Precious Idiaru           =  +1.31      303  |   +2.27  182 |   -0.96 2603 |   +1.76 1415 |  IU Indy
 884  Caleb Blackwell           =  +1.31      117  |   +1.12  702 |   +0.18 1444 |   +9.10  768 |  Tarleton St.
 885  Zayden High               =  +1.30      412  |   +0.80  921 |   +0.51 1099 |   +7.73  876 |  South Fla.
 886  Ted Neal                  =  +1.30      208  |   +0.31 1387 |   +1.00  672 |   +5.02 1130 |  App State
 887  Kobi Pearson              =  +1.30      188  |   +1.13  697 |   +0.17 1459 |   +6.88  953 |  SFA
 888  Ven-Allen Lubin           =  +1.30      431  |   +0.67 1032 |   +0.63  986 |  +10.45  662 |  NC State
 889  BJ Plummer                =  +1.29      292  |   +0.10 1581 |   +1.20  536 |   -2.61 1808 |  North Florida
 890  Parker Jones              =  +1.29      388  |   +0.75  969 |   +0.54 1067 |   +0.49 1528 |  Colgate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Nigel James Jr.           =  +1.29      331  |   -0.91 2532 |   +2.21  112 |  +16.06  340 |  Marquette
 892  Caden Wilkins             =  +1.28      247  |   +1.20  654 |   +0.08 1560 |   +5.36 1096 |  St. Thomas (MN)
 893  Donovan Criss             =  +1.28      173  |   +0.14 1549 |   +1.15  569 |  +12.70  518 |  UTEP
 894  Jalen Wilson              =  +1.28      190  |   -0.20 1900 |   +1.48  382 |   -2.04 1753 |  UNI
 895  Aidan Cammann             =  +1.28      231  |   +0.05 1641 |   +1.23  511 |   +9.35  747 |  Stanford
 896  Colin White               =  +1.28      146  |   -0.17 1863 |   +1.45  396 |  +11.69  578 |  Akron
 897  Caden Pierce              =  +1.28      323  |   +0.90  861 |   +0.38 1214 |   +7.10  939 |  Purdue
 898  Yanis Bamba               =  +1.28      181  |   -1.01 2597 |   +2.28  101 |   -2.29 1782 |  Maine
 899  TJ Nadeau                 =  +1.27      383  |   +1.25  624 |   +0.02 1616 |   +2.99 1321 |  Tulane
 900  Reid Cason                =  +1.27      170  |   +0.51 1186 |   +0.76  864 |  +10.11  689 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Kevin Overton             =  +1.27      247  |   -0.58 2248 |   +1.85  204 |  +14.44  425 |  Auburn
 902  DeShawn Gory              =  +1.27      448  |   +1.15  688 |   +0.12 1519 |  +13.78  461 |  Oregon St.
 903  Joaquim Boumtje Boumtje   =  +1.27      310  |   -0.07 1758 |   +1.34  455 |  +12.82  513 |  Duke
 904  Malchiah Marable          =  +1.26      179  |   +0.37 1332 |   +0.90  745 |   +1.62 1426 |  Central Ark.
 905  Adriel Nyorha             =  +1.26      468  |   +1.38  561 |   -0.11 1763 |   +3.04 1314 |  Pacific
 906  Nolan Groves              =  +1.26      173  |   -1.75 3031 |   +3.02   21 |  +17.25  288 |  Minnesota
 907  Dominic Eason             =  +1.25      285  |   +0.41 1292 |   +0.85  789 |   +5.66 1069 |  Lamar University
 908  Jayden Harris             =  +1.25      284  |   +0.66 1038 |   +0.59 1023 |   +0.25 1542 |  UMass Lowell
 909  Eli Herbert               =  +1.25      309  |   +1.58  452 |   -0.33 1980 |   +8.07  842 |  Liberty
 910  Dimitri Clerc             =  +1.25      129  |   +0.41 1291 |   +0.84  799 |   +7.72  877 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Benjamin Schuch           =  +1.25      121  |   +1.12  705 |   +0.13 1515 |  +15.59  362 |  New Mexico
 912  Tijan Saine Jr.           =  +1.25      371  |   +1.46  516 |   -0.21 1864 |   +3.49 1275 |  FIU
 913  Aleksa Milenkovic         =  +1.24      142  |   +0.79  934 |   +0.46 1143 |   -0.28 1597 |  California Baptist
 914  Ade Popoola               =  +1.24      324  |   +0.41 1296 |   +0.83  800 |   +9.50  736 |  DePaul
 915  Kerem Konan               =  +1.24      333  |   +0.79  923 |   +0.45 1156 |   +7.84  866 |  Duquesne
 916  Eli Shetlar               =  +1.24      281  |   +0.23 1458 |   +1.01  662 |   +3.32 1293 |  Drake
 917  Makaih Williams           =  +1.24      174  |   +0.68 1026 |   +0.56 1050 |  +15.86  349 |  Grand Canyon
 918  Nathan De Sousa           =  +1.24      187  |   +1.71  386 |   -0.48 2137 |   +6.63  979 |  Gonzaga
 919  Eli Sancomb               =  +1.24      345  |   +1.98  284 |   -0.75 2417 |   +7.91  858 |  Liberty
 920  Cole Certa                =  +1.24      454  |   -0.34 2028 |   +1.57  332 |   +1.55 1429 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Kaleb Glenn               =  +1.23      188  |   -0.01 1696 |   +1.24  502 |  +16.42  323 |  Michigan St.
 922  Peyton McCollum           =  +1.23      171  |   +1.70  395 |   -0.46 2123 |  +16.62  317 |  Iowa
 923  Stas Sivka                =  +1.23      216  |   +0.70 1005 |   +0.53 1074 |   +2.69 1342 |  William & Mary
 924  Ethan Elliott             =  +1.23      254  |   +0.24 1456 |   +0.99  676 |   +3.63 1259 |  Northern Ky.
 925  Olivier Rioux             =  +1.22      220  |   +0.51 1189 |   +0.72  904 |   +8.14  839 |  UC Irvine
 926  Cam Scott                 =  +1.22      414  |   +2.28  179 |   -1.05 2680 |   +1.92 1406 |  Temple
 927  Jimmy Oladokun Jr.        =  +1.22      329  |   -0.38 2072 |   +1.60  312 |   +4.88 1144 |  Rice
 928  Shawn Simmons II          =  +1.22      174  |   +0.40 1305 |   +0.82  811 |   +6.00 1029 |  Houston Christian
 929  Braeden Carrington        =  +1.22      378  |   +0.40 1302 |   +0.82  815 |   +6.02 1025 |  Wisconsin
 930  Garret Dutro              =  +1.22      159  |   +0.67 1037 |   +0.55 1054 |   -0.55 1617 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Andrew Meadow             =  +1.22      318  |   +1.87  324 |   -0.65 2328 |   +3.93 1235 |  Oregon
 932  Iyran Francis Jr.         =  +1.21      264  |   +0.46 1233 |   +0.75  870 |   +6.99  945 |  Louisiana Tech
 933  Ben Defty                 =  +1.21      248  |   +0.52 1170 |   +0.69  925 |  +14.58  417 |  Arizona St.
 934  Johan Munch               =  +1.21      213  |   +0.57 1125 |   +0.64  977 |  +11.65  584 |  SMU
 935  Lachlan Crate             =  +1.21      274  |   -0.48 2170 |   +1.69  279 |  +17.55  278 |  Murray St.
 936  Pearson Carmichael        =  +1.21      304  |   +0.79  935 |   +0.42 1177 |   +9.12  766 |  Boise St.
 937  Cameron Grant             =  +1.21      367  |   +1.49  505 |   -0.28 1932 |   -3.39 1872 |  UNC Greensboro
 938  Christophe Pare           =  +1.20      156  |   -0.57 2239 |   +1.77  230 |   -7.61 2289 |  UIW
 939  Kyle Evans                =  +1.19      198  |   +0.09 1589 |   +1.10  605 |  +11.48  596 |  NC State
 940  Logan Imes                =  +1.19      298  |   -0.09 1774 |   +1.28  488 |   +9.46  739 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Mouhamed Sylla            =  +1.19      258  |   +1.05  758 |   +0.15 1489 |  +15.92  348 |  West Virginia
 942  Emmanuel Kanga            =  +1.19      189  |   -0.06 1745 |   +1.25  500 |  +16.29  333 |  George Mason
 943  Augustus Gerhart          =  +1.19      290  |   +0.82  898 |   +0.37 1239 |   +3.25 1298 |  Penn
 944  Kristian Gonzalez         =  +1.19      267  |   +0.60 1102 |   +0.59 1021 |   -0.55 1616 |  Idaho
 945  Jemai Lake                =  +1.19      170  |   +0.86  879 |   +0.33 1289 |  +18.43  243 |  Oregon St.
 946  Zach Clemence             =  +1.19      254  |   +0.58 1116 |   +0.60 1006 |  +14.25  434 |  Texas A&M
 947  Jahmere Tripp             =  +1.19      290  |   +0.67 1035 |   +0.52 1088 |  +11.01  619 |  Rhode Island
 948  Brock Vice                =  +1.18      336  |   +1.18  665 |   +0.00 1640 |   +2.93 1327 |  Kansas St.
 949  Aiden Argabright          =  +1.18      442  |   +1.19  659 |   -0.01 1649 |   +5.52 1083 |  Richmond
 950  Ari Fulton                =  +1.18      366  |   +0.52 1174 |   +0.66  946 |  +10.26  677 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Jonathan Moss             =  +1.18      216  |   -0.35 2041 |   +1.53  358 |   +3.90 1238 |  App State
 952  Landen Joseph             =  +1.18      316  |   +0.90  859 |   +0.28 1348 |   +5.57 1077 |  Dayton
 953  Terrence Brown            =  +1.18      433  |   +0.24 1453 |   +0.94  712 |   +5.43 1090 |  North Carolina
 954  Johnny Kinziger           =  +1.18      448  |   +1.59  444 |   -0.41 2066 |   +4.12 1218 |  Illinois St.
 955  Nick Allen                =  +1.18      147  |   +0.29 1399 |   +0.89  752 |   +9.22  757 |  Illinois St.
 956  Julius Halaifonua         =  +1.18      299  |   +1.01  780 |   +0.17 1461 |  +14.83  405 |  Oklahoma St.
 957  Scottie Hubbard           =  +1.18      135  |   +1.00  790 |   +0.18 1452 |   +9.68  721 |  Old Dominion
 958  Kaleb Banks               =  +1.17      233  |   +0.42 1280 |   +0.75  873 |   +9.51  735 |  Tulsa
 959  KJ Younger                =  +1.17      215  |   +0.30 1392 |   +0.87  771 |  +14.34  428 |  Texas St.
 960  Brandon Jennings          =  +1.17      305  |   +1.45  518 |   -0.29 1937 |   +8.72  793 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Elmarko Jackson           =  +1.16      455  |   +1.78  357 |   -0.62 2288 |   +7.25  926 |  Georgetown
 962  Javan Simmons             =  +1.16      341  |   +1.45  525 |   -0.28 1931 |   +6.60  983 |  Ohio
 963  Dax Hall                  =  +1.16      251  |   +2.34  162 |   -1.18 2765 |  +10.03  699 |  New Mexico
 964  Taj Manning               =  +1.16      189  |   +0.05 1640 |   +1.11  593 |  +20.50  171 |  Iowa St.
 965  Preston Fowler            =  +1.16      385  |   +1.77  362 |   -0.61 2281 |   +8.86  786 |  James Madison
 966  Tyler Doyle               =  +1.16      401  |   +1.10  720 |   +0.06 1579 |   -3.89 1927 |  Bellarmine
 967  Mikey Williams            =  +1.15      209  |   -0.78 2414 |   +1.94  174 |   -1.30 1691 |  Sacramento St.
 968  Mohammad Habhab           =  +1.15      333  |   -0.01 1699 |   +1.17  557 |   +3.48 1278 |  Eastern Mich.
 969  Kent Jackson              =  +1.15      448  |   +0.64 1059 |   +0.51 1093 |   -4.40 1981 |  North Florida
 970  Cam Hutson                =  +1.15      227  |   +0.79  928 |   +0.36 1243 |  +14.44  424 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Gabriel Landeira          =  +1.15      180  |   +0.58 1119 |   +0.57 1041 |  +10.28  675 |  Georgetown
 972  Momo Nkugwa               =  +1.15      305  |   +1.26  617 |   -0.11 1758 |   +0.06 1561 |  Vermont
 973  Isaiah Chappell           =  +1.15      315  |   +0.75  973 |   +0.40 1194 |   +7.67  884 |  UC Davis
 974  Kolton Mitchell           =  +1.15      319  |   +1.74  374 |   -0.60 2259 |   +7.40  912 |  Ohio
 975  Isaiah Johnson-Arigu      =  +1.15      350  |   +1.58  448 |   -0.44 2096 |   -2.97 1836 |  UNI
 976  Cade Bennett              =  +1.14      221  |   +1.28  609 |   -0.14 1789 |   -7.07 2232 |  Northern Ariz.
 977  Keoni Sacco               =  +1.14      127  |   +1.18  670 |   -0.03 1683 |  +15.39  371 |  Saint Joseph's
 978  Anthony Thompson          =  +1.14      297  |   +0.55 1143 |   +0.59 1019 |  +12.26  549 |  Ohio St.
 979  Jaydon Young              =  +1.13      251  |   +1.39  557 |   -0.26 1906 |   +6.53  989 |  North Carolina
 980  Maki Johnson              =  +1.13      346  |   +3.23   37 |   -2.10 3148 |   +5.33 1100 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Dylan Ducommun            =  +1.13      308  |   +0.60 1100 |   +0.53 1077 |   -2.12 1762 |  Buffalo
 982  CHRIS.JONES               =  +1.13      215  |   +0.47 1224 |   +0.66  952 |   +4.56 1171 |  Georgia St.
 983  Cade Norris               =  +1.12      383  |   +1.80  350 |   -0.68 2358 |   -1.08 1667 |  Samford
 984  Gregory Dunson Jr         =  +1.12      185  |   +1.27  611 |   -0.14 1798 |   +4.60 1162 |  Colorado St.
 985  Dylan Williamson          =  +1.12      381  |   +0.61 1096 |   +0.52 1087 |   +9.65  722 |  Rhode Island
 986  CJ Luster                 =  +1.12      295  |   +2.31  172 |   -1.19 2777 |   +9.28  751 |  UNCW
 987  Caden Powell              =  +1.12      230  |   +0.48 1211 |   +0.64  975 |  +14.07  442 |  Baylor
 988  Emmanuel Okorafor         =  +1.12      114  |   +0.83  895 |   +0.29 1336 |  +10.39  666 |  Wichita St.
 989  Mekai Johnson             =  +1.12      163  |   +0.06 1626 |   +1.06  634 |  +10.52  657 |  Saint Joseph's
 990  Jeremiah Davis            =  +1.12      251  |   +2.24  189 |   -1.12 2729 |   +1.91 1408 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  CJ O'Hara                 =  +1.12      333  |   +0.76  963 |   +0.36 1249 |   +9.03  771 |  Wright St.
 992  Alex Harper               =  +1.12      205  |   +1.06  750 |   +0.06 1581 |   +1.11 1467 |  Charleston So.
 993  RJ Jones                  =  +1.11      192  |   +0.60 1101 |   +0.51 1091 |   +0.46 1532 |  Washington St.
 994  London Praytor            =  +1.11      134  |   -0.02 1703 |   +1.13  585 |   +3.30 1294 |  Montana St.
 995  Yonatan Levy              =  +1.11      296  |   +0.61 1090 |   +0.50 1104 |   +4.44 1180 |  Chattanooga
 996  Tunde Vahlberg Fasasi     =  +1.11      382  |   +0.39 1319 |   +0.72  902 |   +7.85  865 |  New Mexico
 997  Nedas Raupelis            =  +1.10      234  |   +1.04  762 |   +0.06 1578 |   +8.94  780 |  Rhode Island
 998  Brett Freeman             =  +1.10      141  |   -0.48 2171 |   +1.58  324 |   -1.65 1724 |  Tarleton St.
 999  Augustinas Kiudulas       =  +1.10      246  |   -0.09 1773 |   +1.19  542 |   +5.53 1082 |  Western Mich.
1000  Chaze Harris              =  +1.10      261  |   +2.05  255 |   -0.95 2596 |   +8.99  777 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Torian Lee                =  +1.10      158  |   +0.22 1474 |   +0.88  767 |   +9.11  767 |  UC Irvine
1002  AJ Bates                  =  +1.10      157  |   -0.76 2388 |   +1.86  202 |  +19.89  191 |  Utah St.
1003  Sean Cusano               =  +1.10      184  |   +1.68  403 |   -0.58 2241 |   +6.19 1012 |  Chattanooga
1004  Terrance Arceneaux        =  +1.10      186  |   +0.60 1104 |   +0.50 1107 |  +16.55  320 |  George Washington
1005  Darrel Yepdo              =  +1.10      163  |   +0.92  833 |   +0.17 1458 |   +4.09 1222 |  Vermont
1006  Kris Keinys               =  +1.10      198  |   +0.55 1145 |   +0.55 1055 |   +4.16 1216 |  Houston Christian
1007  Chendall Weaver           =  +1.10      223  |   +0.58 1113 |   +0.51 1095 |  +15.30  377 |  Houston
1008  Dasonte Bowen             =  +1.09      415  |   +1.08  733 |   +0.02 1623 |   +5.25 1109 |  Penn St.
1009  Mason Fuentes             =  +1.09      213  |   -0.04 1726 |   +1.14  581 |   -6.43 2171 |  Stetson
1010  Keyon Kensie Jr.          =  +1.09      185  |   +0.77  948 |   +0.32 1300 |   +8.99  776 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Trevian Carson            =  +1.09      157  |   +0.34 1356 |   +0.75  871 |  +16.41  325 |  Cincinnati
1012  Hudson Scroggins          =  +1.09      133  |   +1.28  608 |   -0.19 1847 |   +7.93  855 |  Valparaiso
1013  Lance Waddles             =  +1.09      449  |   +2.05  254 |   -0.97 2605 |   -2.26 1778 |  Campbell
1014  Brooklyn Hicks            =  +1.09      342  |   +0.13 1550 |   +0.95  706 |   +1.99 1402 |  CSUN
1015  Isaiah Brown              =  +1.08      185  |   +0.76  956 |   +0.32 1297 |  +15.21  379 |  Florida
1016  Denis Badalau             =  +1.08      151  |   -0.31 2002 |   +1.39  427 |   +4.57 1170 |  Towson
1017  Aaron Goldstein           =  +1.08      125  |   +1.29  604 |   -0.21 1866 |   +2.45 1365 |  South Alabama
1018  Kiyan Anthony             =  +1.08      298  |   -0.37 2067 |   +1.45  395 |  +15.18  380 |  Syracuse
1019  Tyus Parrish-Tillman      =  +1.07      217  |   -0.06 1749 |   +1.14  579 |   -0.93 1647 |  UC Riverside
1020  Mookie Cook               =  +1.07      250  |   +0.62 1082 |   +0.46 1145 |   +7.41  911 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Alex Wilkins              =  +1.07      330  |   +1.35  575 |   -0.27 1921 |   +8.25  830 |  Kentucky
1022  Hunter Harding            =  +1.07      173  |   +0.91  843 |   +0.16 1476 |   -0.93 1648 |  Elon
1023  Chase Walker              =  +1.07      252  |   +2.77   96 |   -1.70 3040 |   +5.89 1044 |  Illinois St.
1024  Miles Byrd                =  +1.07      412  |   -0.34 2034 |   +1.41  418 |   +5.73 1057 |  Providence
1025  Erik Makke                =  +1.07      305  |   +1.96  295 |   -0.89 2548 |   +2.66 1346 |  SFA
1026  Micah Smith               =  +1.06      235  |   +0.20 1493 |   +0.86  778 |   -5.53 2090 |  West Ga.
1027  Luke Isaak                =  +1.06      127  |   +0.06 1619 |   +1.00  674 |  +11.30  601 |  UC Irvine
1028  Malick Diallo             =  +1.06      196  |   -0.09 1778 |   +1.15  568 |   +3.88 1240 |  Loyola Chicago
1029  Jalin Holland             =  +1.05      326  |   +0.28 1408 |   +0.77  857 |   +7.66  887 |  Colorado
1030  Jalen Jackson             =  +1.05      368  |   +0.85  882 |   +0.20 1432 |   +7.67  885 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Talis Soulhac             =  +1.05      323  |   -0.33 2025 |   +1.39  429 |  +17.33  287 |  Murray St.
1032  Derek Rollins             =  +1.05      180  |   +0.20 1485 |   +0.84  790 |   -2.88 1829 |  Lindenwood
1033  Dai Dai Ames              =  +1.05      275  |   +0.01 1678 |   +1.04  648 |   +9.18  761 |  Tennessee
1034  Brandon Rechsteiner       =  +1.05      458  |   +0.79  930 |   +0.26 1379 |   +2.37 1373 |  Kansas St.
1035  Matas Buteliauskas        =  +1.04      123  |   -0.52 2201 |   +1.56  338 |   +3.01 1317 |  Buffalo
1036  Jason Scott               =  +1.04      106  |   +1.72  384 |   -0.68 2364 |   -2.20 1771 |  Cal Poly
1037  Jeremiah Jackson          =  +1.04      406  |   +1.56  460 |   -0.52 2182 |   +4.42 1183 |  Southern Ill.
1038  Sheek Pearson             =  +1.04      133  |   +0.36 1335 |   +0.67  934 |  +15.96  345 |  Saint Louis
1039  Sader Servilus            =  +1.04      207  |   -0.12 1818 |   +1.16  560 |   +7.13  936 |  Valparaiso
1040  Brayden Young             =  +1.04      246  |   -0.74 2374 |   +1.78  226 |   +0.03 1564 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Cobi Campbell             =  +1.03      154  |   +2.03  262 |   -0.99 2629 |  +12.54  529 |  Liberty
1042  Jurian Dixon              =  +1.03      108  |   +0.43 1271 |   +0.61 1004 |  +20.37  178 |  Virginia
1043  Billy Smith               =  +1.03      344  |   +1.54  474 |   -0.51 2162 |   +2.14 1387 |  IU Indy
1044  Cameron Lomax             =  +1.03      120  |   +2.05  256 |   -1.02 2646 |  +15.85  350 |  SMU
1045  Ne'quan Brown             =  +1.03      267  |   +1.92  304 |   -0.89 2544 |   -0.20 1590 |  Green Bay
1046  Braylon Wenger            =  +1.03      390  |   -0.35 2037 |   +1.37  439 |   +5.02 1131 |  Louisiana Tech
1047  Christian King            =  +1.03      218  |   +1.11  712 |   -0.08 1725 |   +2.60 1352 |  Montana St.
1048  Zach Bleshoy              =  +1.03      332  |   +1.06  749 |   -0.03 1680 |   +4.42 1182 |  Chattanooga
1049  Ishan Sharma              =  +1.02      410  |   +1.54  476 |   -0.51 2171 |   +9.80  716 |  Saint Louis
1050  Jonas Nichols             =  +1.02      172  |   +1.49  499 |   -0.47 2130 |   +4.92 1140 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Khoi Thurmon              =  +1.02      199  |   -0.13 1822 |   +1.15  567 |   +6.68  971 |  Old Dominion
1052  Al Amadou                 =  +1.02      108  |   +1.44  530 |   -0.42 2076 |   -8.29 2345 |  Milwaukee
1053  Darius Ratliff            =  +1.02      277  |   -0.28 1982 |   +1.30  478 |  +16.32  329 |  Southern California
1054  Logan Duncomb             =  +1.02      342  |   +1.88  321 |   -0.86 2521 |  +12.98  501 |  Notre Dame
1055  EJ Horton                 =  +1.02      189  |   -1.28 2802 |   +2.30   99 |   +7.33  918 |  North Texas
1056  Christian Jeffrey         =  +1.02      266  |   -0.85 2474 |   +1.87  199 |   +5.89 1045 |  Loyola Chicago
1057  Hudson Mayes              =  +1.02      299  |   +1.13  698 |   -0.11 1753 |   +8.23  831 |  New Mexico
1058  Triston Wilson            =  +1.02      387  |   +1.22  636 |   -0.21 1863 |   -4.50 1991 |  Presbyterian
1059  Joe Sayler                =  +1.01      311  |   +1.63  417 |   -0.62 2287 |   +5.21 1115 |  South Dakota St.
1060  Jonathan Barton           =  +1.01      228  |   -0.72 2358 |   +1.73  252 |   +3.97 1233 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Arden Conyers             =  +1.00      216  |   +0.80  918 |   +0.20 1430 |  +10.92  629 |  Charlotte
1062  Tom House                 =  +1.00      385  |   +1.96  294 |   -0.96 2600 |   +7.30  923 |  Furman
1063  Larry Johnson             =  +1.00      320  |   +2.00  271 |   -1.00 2632 |   +6.45  992 |  McNeese
1064  Tamiel Green              =  +1.00      197  |   -0.01 1694 |   +1.01  663 |   -6.18 2141 |  Northern Ariz.
1065  Julius Price              =  +1.00      467  |   +0.25 1443 |   +0.75  872 |   +6.16 1015 |  Stanford
1066  Moussa Konare             =  +0.99      179  |   -0.01 1691 |   +1.00  670 |   +4.25 1200 |  Western Ky.
1067  Anquan Boldin Jr.         =  +0.99      275  |   +0.44 1255 |   +0.55 1056 |   -5.68 2109 |  Stonehill
1068  Boubacar Djigo            =  +0.99      142  |   +0.32 1368 |   +0.66  948 |   +8.67  797 |  Marshall
1069  Michael Mora              =  +0.98      254  |   +0.63 1069 |   +0.35 1262 |  +10.03  700 |  Wyoming
1070  Chace Holley              =  +0.98      220  |   -0.28 1979 |   +1.26  496 |   +4.73 1152 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  John Bol                  =  +0.98      319  |   +0.20 1494 |   +0.78  847 |   +5.54 1079 |  UCF
1072  Bol Agu                   =  +0.98      303  |   -0.37 2064 |   +1.35  450 |   -6.85 2213 |  FDU
1073  Damon Howard Jr           =  +0.98      108  |   -0.40 2089 |   +1.38  437 |  +12.20  552 |  Tennessee St.
1074  Jaiden Glover-Toscano     =  +0.98      368  |   +0.21 1483 |   +0.77  859 |  +10.77  638 |  Saint Joseph's
1075  Austin Parks              =  +0.98      296  |   +0.02 1672 |   +0.96  695 |   +0.56 1520 |  Toledo
1076  Dayan Nessah              =  +0.97      316  |   +0.61 1095 |   +0.37 1232 |   +5.83 1051 |  Loyola Chicago
1077  Ryan Jackson, Jr.         =  +0.97      132  |   +0.64 1061 |   +0.33 1282 |   +9.94  704 |  UTEP
1078  Tyrell Ward               =  +0.97      161  |   +0.92  835 |   +0.05 1590 |  +13.01  498 |  VCU
1079  Grayson Grove             =  +0.97      212  |   +1.29  605 |   -0.31 1966 |  +10.83  632 |  Minnesota
1080  Clayton Parker            =  +0.97      371  |   +1.86  332 |   -0.89 2539 |   -4.28 1967 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Jules Isebaert            =  +0.97      127  |   +0.01 1677 |   +0.96  694 |   +0.05 1562 |  UNI
1082  Trevon Carter-Givens      =  +0.97      129  |   -0.38 2070 |   +1.35  453 |  +13.05  494 |  Creighton
1083  Josh Bowman               =  +0.97      159  |   +0.71  995 |   +0.26 1377 |   +6.63  978 |  Chattanooga
1084  Matthieu Biembongo        =  +0.96      115  |   -0.92 2538 |   +1.88  195 |   -0.94 1650 |  Western Ill.
1085  Marqus Marion             =  +0.96      332  |   +0.55 1144 |   +0.41 1183 |   +2.80 1336 |  ETSU
1086  Katrelle Harmon           =  +0.96      305  |   +0.61 1086 |   +0.34 1269 |   +6.37  996 |  Creighton
1087  Trevon Payton             =  +0.95      342  |   -0.58 2249 |   +1.54  355 |   -1.07 1665 |  Bradley
1088  Morris Ugusuk             =  +0.95      344  |   +1.53  479 |   -0.58 2245 |   +6.39  995 |  Stony Brook
1089  Max Pikaar                =  +0.95      368  |   +1.82  342 |   -0.88 2532 |   +4.58 1164 |  Southern Ill.
1090  Ndewedo Newbury           =  +0.95      260  |   -0.42 2124 |   +1.37  440 |   +4.30 1195 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Ben Bradford              =  +0.94      354  |   +0.05 1637 |   +0.89  751 |   +2.43 1370 |  Col. of Charleston
1092  LA Pratt                  =  +0.94      436  |   +1.19  663 |   -0.24 1888 |   -0.42 1603 |  Northwestern
1093  Dhani Miller              =  +0.94      316  |   -0.23 1933 |   +1.18  551 |   +3.17 1307 |  Kent St.
1094  Trey Green                =  +0.94      415  |   +1.55  465 |   -0.61 2284 |   +9.53  731 |  Saint Louis
1095  Jordan Clayton            =  +0.94      408  |   +0.76  966 |   +0.18 1446 |   +0.88 1489 |  Massachusetts
1096  Elijah Duval              =  +0.94      207  |   +1.11  716 |   -0.17 1823 |   +4.07 1225 |  UAB
1097  Jamal Sumlin              =  +0.93      302  |   +0.65 1055 |   +0.28 1350 |   +2.99 1320 |  Kent St.
1098  Ian Platteeuw             =  +0.93      375  |   -0.25 1957 |   +1.18  544 |  +11.88  561 |  Davidson
1099  Jayden Dawson             =  +0.93      338  |   +0.53 1161 |   +0.40 1198 |   +4.73 1153 |  Loyola Chicago
1100  Jaylen Smith              =  +0.93      421  |   +1.03  770 |   -0.10 1743 |   +3.48 1277 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Quel'Ron House            =  +0.92      271  |   +1.17  672 |   -0.25 1898 |  +13.12  492 |  Texas St.
1102  Jordy Barnes              =  +0.92      311  |   +0.03 1655 |   +0.89  760 |   +1.00 1476 |  Utah Valley
1103  Koree Cotton              =  +0.92      305  |   -0.58 2246 |   +1.50  370 |  +12.60  523 |  DePaul
1104  Jamie Kaiser, Jr.         =  +0.92      442  |   +1.17  676 |   -0.25 1894 |   +4.40 1186 |  Richmond
1105  Ruben Dominguez           =  +0.92      279  |   -0.18 1866 |   +1.10  611 |  +10.16  684 |  Xavier
1106  Ernas Valauskas           =  +0.92      155  |   -0.06 1747 |   +0.98  685 |   +8.01  850 |  Dartmouth
1107  Jaylin Stewart            =  +0.92      113  |   +1.44  534 |   -0.52 2177 |   +6.25 1007 |  SMU
1108  Marley Zeller             =  +0.92      142  |   +0.32 1371 |   +0.59 1018 |   +4.52 1176 |  Cal St. Fullerton
1109  Dontrez Williams          =  +0.92      270  |   +0.46 1235 |   +0.46 1141 |   +1.74 1417 |  UNLV
1110  Grant Neal                =  +0.91      180  |   +0.33 1366 |   +0.59 1027 |   -2.99 1838 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  David Tubek               =  +0.91      294  |   +0.91  844 |   -0.00 1641 |   -7.64 2292 |  USC Upstate
1112  Dillon Watt               =  +0.91      330  |   +0.94  826 |   -0.03 1678 |   -0.52 1610 |  Army West Point
1113  Chansey Willis Jr.        =  +0.90      348  |   +0.26 1432 |   +0.65  971 |   +2.63 1348 |  Kent St.
1114  Maximo Adams              =  +0.90      354  |   -0.99 2590 |   +1.90  187 |   +5.88 1048 |  North Carolina
1115  Jibbe Sicking             =  +0.90      328  |   -1.06 2653 |   +1.97  166 |   +4.65 1157 |  Kansas City
1116  Benny Gealer              =  +0.90      354  |   +1.39  555 |   -0.49 2150 |   +4.96 1134 |  UIC
1117  Jaylen Fenner             =  +0.90      421  |   -0.73 2359 |   +1.63  302 |   +4.73 1149 |  Louisiana Tech
1118  Kanye Clary               =  +0.90      118  |   +0.29 1398 |   +0.61 1001 |  +10.50  658 |  Oklahoma St.
1119  Mason Ritter              =  +0.90      322  |   +1.36  569 |   -0.46 2119 |   +7.36  916 |  Columbia
1120  Emmanuel Innocenti        =  +0.90      253  |   +0.83  892 |   +0.06 1577 |  +10.22  680 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Amadou Doumbia            =  +0.89      249  |   +0.07 1607 |   +0.82  810 |   +7.92  857 |  Arkansas St.
1122  Beau Billingsley          =  +0.89      192  |   -0.21 1910 |   +1.10  603 |   -1.24 1686 |  A&M-Corpus Christi
1123  Vincent Delano            =  +0.89      230  |   +0.91  845 |   -0.02 1664 |   -6.24 2151 |  Northern Colo.
1124  Eli Wilborn               =  +0.89      209  |   -1.03 2621 |   +1.93  177 |   +1.14 1462 |  Merrimack
1125  Ozgur Cengiz              =  +0.89      229  |   +1.67  408 |   -0.78 2452 |   +5.39 1092 |  Stony Brook
1126  Billy White III           =  +0.89      249  |   +2.00  273 |   -1.10 2713 |  +10.35  670 |  SMU
1127  Belal Sohaib              =  +0.89      119  |   -0.65 2295 |   +1.54  348 |   +3.71 1250 |  SIUE
1128  Cale Barclay              =  +0.89      238  |   +0.40 1306 |   +0.49 1113 |   -7.69 2293 |  Southern Utah
1129  Donovan Williams Jr.      =  +0.89      151  |   +1.28  610 |   -0.39 2042 |  +17.10  294 |  Georgia
1130  Ian Jackson               =  +0.89      366  |   +0.25 1439 |   +0.63  982 |  +11.63  588 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Cheikh Biteye             =  +0.88      114  |   -0.21 1906 |   +1.09  621 |   -3.94 1935 |  Nicholls
1132  Taj Au-Duke               =  +0.88      411  |   +0.06 1621 |   +0.81  816 |   +8.45  816 |  St. Bonaventure
1133  Baye Fall                 =  +0.88      171  |   +0.25 1438 |   +0.62  992 |   +1.19 1459 |  Fresno St.
1134  Christian Martin          =  +0.87      131  |   -0.21 1912 |   +1.09  617 |   +5.20 1116 |  Massachusetts
1135  Isaac Hawkins             =  +0.87      181  |   +0.96  809 |   -0.09 1737 |   +1.25 1452 |  Utah Valley
1136  Khaman Maker              =  +0.87      192  |   +0.20 1489 |   +0.67  937 |   +7.93  854 |  Marshall
1137  Saliou Niang              =  +0.87      349  |   +0.98  799 |   -0.11 1757 |  +17.43  283 |  LSU
1138  Rolyns Aligbe             =  +0.87      215  |   -0.37 2068 |   +1.24  503 |  +10.58  650 |  Xavier
1139  Aidan McDowell            =  +0.86      342  |   +0.32 1377 |   +0.55 1063 |   -1.89 1738 |  Sam Houston
1140  Kai Simpson               =  +0.86      355  |   +0.60 1099 |   +0.26 1373 |   -2.89 1831 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Tyran Mason               =  +0.86      431  |   +0.71  999 |   +0.15 1483 |   +3.58 1262 |  ETSU
1142  DJ Hudson                 =  +0.86      160  |   +0.85  880 |   +0.01 1632 |   +7.10  940 |  UIC
1143  Jackson Williams          =  +0.86      155  |   -0.04 1728 |   +0.90  741 |  +11.37  600 |  Duquesne
1144  Alex Mack                 =  +0.86      214  |   -0.09 1785 |   +0.95  703 |  -10.46 2538 |  Canisius
1145  Cooper Schwieger          =  +0.86      218  |   -0.19 1880 |   +1.05  645 |  +11.77  570 |  Florida St.
1146  Jamari McDowell           =  +0.85      320  |   +1.67  406 |   -0.82 2486 |  +10.63  646 |  Wake Forest
1147  Langston Redfield         =  +0.85      169  |   +0.82  903 |   +0.03 1604 |   +7.09  941 |  UC Irvine
1148  Tiefing Diawara           =  +0.85      155  |   +2.02  267 |   -1.17 2761 |   +7.53  899 |  South Fla.
1149  Joshua Dalton             =  +0.85      342  |   +0.87  874 |   -0.02 1670 |   -3.01 1840 |  Elon
1150  Will McClendon            =  +0.84      329  |   +1.45  522 |   -0.60 2275 |   +6.48  990 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Frank Oguche              =  +0.84      234  |   +1.12  706 |   -0.28 1930 |   +7.69  882 |  Charlotte
1152  Dominick Nelson           =  +0.84      319  |   -0.18 1870 |   +1.03  654 |   +0.49 1529 |  Utah Valley
1153  Kole Williams             =  +0.84      248  |   +0.41 1295 |   +0.43 1167 |   -3.86 1921 |  Le Moyne
1154  Jalen Pitre               =  +0.84      194  |   +0.39 1316 |   +0.45 1154 |   -1.46 1703 |  Buffalo
1155  Ege Demir                 =  +0.84      253  |   +0.46 1229 |   +0.37 1225 |   +7.37  914 |  Duquesne
1156  Noah Lewis                =  +0.84      215  |   +0.81  910 |   +0.03 1610 |   +9.93  705 |  Wright St.
1157  Devon Pryor               =  +0.84      339  |   -0.19 1876 |   +1.02  657 |   -2.49 1801 |  UTRGV
1158  Anton Strelnikov          =  +0.83      220  |   +0.31 1382 |   +0.52 1081 |   +5.12 1123 |  Dartmouth
1159  BJ Ward                   =  +0.83      440  |   +0.47 1221 |   +0.36 1242 |   +2.68 1344 |  ETSU
1160  Kayde Dotson              =  +0.83      176  |   -0.19 1882 |   +1.02  655 |   -2.55 1804 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Eric Dibami               =  +0.82      202  |   -0.07 1757 |   +0.89  756 |  +10.87  630 |  UC Santa Barbara
1162  Jackson Holt              =  +0.82      241  |   +0.56 1132 |   +0.25 1381 |   -4.10 1951 |  Eastern Ky.
1163  Kendall Campbell          =  +0.82      244  |   +0.36 1338 |   +0.46 1144 |   +5.38 1094 |  ETSU
1164  Lase Olalere              =  +0.82      286  |   +0.05 1634 |   +0.77  862 |   -0.31 1599 |  Charleston So.
1165  King Grace                =  +0.82      246  |   +1.58  453 |   -0.76 2435 |   +8.81  789 |  Mississippi St.
1166  Alex Couto                =  +0.82      170  |   +0.83  893 |   -0.01 1659 |   -0.90 1645 |  Oral Roberts
1167  Isaiah Sutherland         =  +0.81      262  |   +0.44 1253 |   +0.37 1226 |   -1.15 1678 |  Green Bay
1168  Corey Chest               =  +0.81      129  |   +0.84  891 |   -0.02 1669 |   +4.63 1158 |  McNeese
1169  Jayson Petty              =  +0.81      287  |   -0.40 2088 |   +1.21  524 |   -6.54 2182 |  Central Mich.
1170  Adlan Elamin              =  +0.81      170  |   -0.10 1795 |   +0.91  734 |  +14.89  400 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Jamier Jones              =  +0.81      294  |   +0.46 1236 |   +0.35 1253 |   +6.15 1016 |  Missouri
1172  Isaiah Elohim             =  +0.81      348  |   +0.53 1165 |   +0.28 1352 |  +11.65  585 |  Virginia Tech
1173  Riley Jacobs              =  +0.81      365  |   +0.07 1614 |   +0.74  884 |   -6.25 2152 |  UMBC
1174  Jaxon Prunty              =  +0.81      214  |   +0.58 1118 |   +0.22 1406 |   -2.58 1806 |  Western Caro.
1175  Luka Savanovic            =  +0.80      114  |   +0.68 1023 |   +0.12 1518 |   +1.90 1409 |  Campbell
1176  TJ Coulter                =  +0.80      199  |   +0.71  993 |   +0.09 1555 |   +9.56  729 |  Nevada
1177  Roman Siulepa             =  +0.80      184  |   -0.61 2266 |   +1.41  422 |  +19.11  221 |  Ole Miss
1178  Martay Barnes             =  +0.80      205  |   -0.12 1812 |   +0.92  733 |   +9.58  726 |  Florida St.
1179  Chandler Watts            =  +0.79      163  |   +0.53 1164 |   +0.26 1369 |   -3.85 1919 |  Southern Miss.
1180  Davion Hill               =  +0.79      289  |   +1.70  394 |   -0.90 2558 |   +5.54 1080 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Hamad Mousa               =  +0.79      322  |   +1.17  679 |   -0.37 2027 |   -6.52 2181 |  Cal Poly
1182  Tristen Guillouette       =  +0.79      139  |   +0.78  943 |   +0.02 1626 |   +7.13  937 |  FGCU
1183  Dominykas Pleta           =  +0.79      209  |   +0.08 1602 |   +0.71  907 |  +16.29  330 |  Iowa St.
1184  Foday Sheriff             =  +0.79      247  |   +1.47  511 |   -0.68 2367 |   -8.58 2367 |  Chicago St.
1185  Jovan Jester Jr.          =  +0.79      298  |   +0.59 1111 |   +0.20 1436 |   +5.72 1058 |  UC Irvine
1186  Dominic Pangonis          =  +0.78      207  |   +0.76  955 |   +0.02 1620 |   +9.79  717 |  Wright St.
1187  David Terrell Jr.         =  +0.78      319  |   +0.49 1197 |   +0.29 1343 |  +10.71  642 |  SMU
1188  Landon Vanderwarker       =  +0.78      195  |   -0.76 2386 |   +1.54  346 |   +4.55 1173 |  Kent St.
1189  Solomon Ominu             =  +0.78      170  |   +0.19 1502 |   +0.59 1025 |   -7.30 2261 |  LSU New Orleans
1190  Tylis Jordan              =  +0.78      446  |   +2.03  260 |   -1.25 2816 |   +4.38 1188 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Kaden House               =  +0.78      250  |   +0.71 1000 |   +0.07 1574 |   +4.82 1147 |  Maryland
1192  Dorian Finister           =  +0.78      264  |   -0.24 1940 |   +1.02  658 |   +7.68  883 |  Charlotte
1193  Keegan Harvey             =  +0.77      383  |   -0.71 2344 |   +1.48  384 |   -5.32 2070 |  Bryant
1194  Lazar Djokovic            =  +0.77      372  |   -0.02 1705 |   +0.79  838 |   +9.20  759 |  VCU
1195  Yoav Vitlem               =  +0.77      423  |   -1.24 2780 |   +2.01  154 |   +3.20 1304 |  San Francisco
1196  Devin Williams            =  +0.77      269  |   +0.80  916 |   -0.03 1681 |   +6.54  988 |  Seton Hall
1197  Christian Williams        =  +0.77      319  |   +0.68 1018 |   +0.08 1559 |   +3.22 1301 |  Cal St. Fullerton
1198  Jaxson Thompson           =  +0.77      380  |   +1.04  760 |   -0.28 1929 |   +3.46 1279 |  Rice
1199  Amon Dörries              =  +0.76      353  |   +1.86  329 |   -1.10 2711 |   +5.08 1127 |  Richmond
1200  Lathan Sommerville        =  +0.76      240  |   +1.11  711 |   -0.35 1994 |   +3.69 1251 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Bryson Lucas              =  +0.76      359  |   +2.18  208 |   -1.42 2915 |   +0.49 1527 |  FGCU
1202  Jaquan Womack             =  +0.76      356  |   +0.46 1234 |   +0.30 1325 |   +3.18 1306 |  Towson
1203  Karl Poom                 =  +0.76      170  |   +0.91  851 |   -0.15 1806 |   -4.03 1942 |  North Dakota St.
1204  Kameron Foman             =  +0.76      278  |   +0.49 1204 |   +0.27 1367 |   -8.16 2338 |  Chicago St.
1205  KJ Cochran                =  +0.76      172  |   +1.72  383 |   -0.97 2606 |   +2.42 1371 |  Santa Clara
1206  Jamarion Davis-Fleming    =  +0.75      120  |   -0.61 2267 |   +1.36  444 |   +6.64  975 |  Alabama
1207  Davian Williams           =  +0.75      227  |   +0.21 1482 |   +0.54 1065 |  -18.06 2994 |  Prairie View
1208  Jayden Riley              =  +0.75      129  |   -0.16 1849 |   +0.91  738 |   +1.24 1454 |  SIUE
1209  Leo Ricketts              =  +0.75      337  |   -0.19 1873 |   +0.93  725 |   -7.71 2300 |  Loyola Maryland
1210  Damarion Winston          =  +0.74      172  |   -1.01 2604 |   +1.76  239 |   -3.02 1842 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Dominik Robinson          =  +0.74      174  |   +0.52 1168 |   +0.22 1412 |   -1.91 1740 |  Washington St.
1212  Decarl Payne              =  +0.74      145  |   +0.16 1521 |   +0.58 1030 |   +7.63  889 |  ETSU
1213  Rory Hawke                =  +0.74      112  |   +0.86  876 |   -0.12 1774 |  +12.39  538 |  Saint Mary's (CA)
1214  Salim London              =  +0.74      451  |   +0.91  847 |   -0.17 1827 |   +0.94 1482 |  UAB
1215  Montana Wheeler           =  +0.73      191  |   +0.64 1057 |   +0.09 1551 |   +4.40 1185 |  Kansas St.
1216  Ariik Mawien              =  +0.73      113  |   +0.70 1007 |   +0.04 1600 |   -1.92 1741 |  Northern Colo.
1217  Michael Walz              =  +0.73      254  |   +0.79  924 |   -0.06 1711 |   +7.84  868 |  Charlotte
1218  Marin Petkov              =  +0.73      151  |   -0.06 1752 |   +0.79  837 |   +6.10 1020 |  Ohio
1219  Kaia Isaac                =  +0.72      270  |   -1.10 2679 |   +1.82  219 |   -2.79 1817 |  Portland
1220  Travis Perry              =  +0.72      206  |   +0.61 1089 |   +0.11 1528 |  +10.03  698 |  Dayton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Kareem Stagg              =  +0.72      287  |   +1.84  339 |   -1.12 2722 |  +11.16  610 |  Georgia
1222  Sasa Ciani                =  +0.72      194  |   -0.25 1943 |   +0.97  691 |   -3.08 1850 |  Sacramento St.
1223  Gasper Kocevar            =  +0.72      129  |   -0.03 1708 |   +0.74  880 |   +4.95 1135 |  Howard
1224  Freddie Dilione V         =  +0.72      258  |   -1.15 2719 |   +1.86  200 |  +12.58  526 |  Georgia
1225  TreVaun Clark             =  +0.71      126  |   +0.06 1623 |   +0.65  956 |   +0.00 1570 |  UT Arlington
1226  Quan Lax                  =  +0.71      223  |   +0.75  971 |   -0.04 1688 |   -3.71 1906 |  North Ala.
1227  LJ Smith                  =  +0.71      237  |   +1.75  371 |   -1.04 2671 |   +9.83  711 |  Ohio St.
1228  Demar Burton              =  +0.71      188  |   +0.32 1367 |   +0.38 1209 |  -10.72 2569 |  Eastern Ill.
1229  Daemar Kelly              =  +0.71      118  |   -0.23 1935 |   +0.94  716 |   -4.05 1946 |  Mercyhurst
1230  Reese Miller              =  +0.71      298  |   -0.37 2057 |   +1.07  628 |   +6.71  969 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Rytis Petraitis           =  +0.70      172  |   -0.19 1889 |   +0.89  753 |   +7.34  917 |  New Mexico
1232  Kordrick Turner           =  +0.70      258  |   -0.38 2074 |   +1.08  624 |   -1.84 1736 |  Northwestern St.
1233  Chad Cook                 =  +0.69      169  |   -1.00 2592 |   +1.69  276 |   +4.28 1197 |  Richmond
1234  De'Ante Green             =  +0.69      366  |   +0.62 1079 |   +0.07 1571 |   +7.18  932 |  Tennessee Tech
1235  Alier Maluk               =  +0.69      252  |   +1.69  398 |   -1.00 2636 |   +6.61  981 |  McNeese
1236  Terrence Hayes Jr.        =  +0.69      108  |   +0.31 1386 |   +0.38 1206 |   +8.91  781 |  Wright St.
1237  Hayden Tibbits            =  +0.69      465  |   +1.48  508 |   -0.80 2459 |   +3.27 1295 |  St. Thomas (MN)
1238  Oliver Kanden             =  +0.69      151  |   +1.24  630 |   -0.56 2208 |   +5.20 1118 |  Pepperdine
1239  Josh Hayes                =  +0.69      237  |   -0.70 2340 |   +1.39  428 |   +0.85 1492 |  Tarleton St.
1240  Evan Boisdur              =  +0.69      291  |   +0.35 1347 |   +0.34 1277 |   -0.52 1612 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Kany Musungay Tchanda     =  +0.68      141  |   +0.91  853 |   -0.22 1874 |   +0.14 1556 |  Longwood
1242  Jaxson Ford               =  +0.68      216  |   +0.34 1354 |   +0.35 1264 |   -6.70 2198 |  East Texas A&M
1243  Bol Dengdit               =  +0.68      284  |   +0.19 1503 |   +0.49 1116 |   +5.34 1098 |  Hawaii
1244  Julen Iturbe              =  +0.68      368  |   +0.19 1501 |   +0.48 1123 |   +0.99 1478 |  American
1245  Matt Bewley               =  +0.68      124  |   -0.56 2228 |   +1.23  508 |   -7.05 2229 |  LIU
1246  Elton James               =  +0.67      169  |   +0.49 1199 |   +0.18 1453 |   -0.51 1609 |  Ga. Southern
1247  Uriyah Rojas              =  +0.67      330  |   +1.41  549 |   -0.74 2410 |   +8.69  794 |  Wyoming
1248  Jovani Ruff               =  +0.67      186  |   -1.54 2934 |   +2.20  113 |   +7.72  878 |  California
1249  Massamba Diop             =  +0.67      262  |   +1.34  577 |   -0.67 2353 |   +6.55  987 |  Gonzaga
1250  Jeremiah Johnson          =  +0.67      234  |   +0.76  961 |   -0.10 1740 |   +7.98  853 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Will Felton               =  +0.67      275  |   +0.35 1343 |   +0.31 1308 |   +0.86 1490 |  N.C. A&T
1252  Jon Mekonnen              =  +0.66      337  |   +0.80  914 |   -0.15 1802 |   +2.93 1328 |  South Dakota St.
1253  Oscar Goodman             =  +0.66      141  |   +0.87  873 |   -0.21 1867 |  +12.06  556 |  Michigan
1254  Mason Lee                 =  +0.66      314  |   +0.43 1266 |   +0.22 1408 |   -1.15 1680 |  North Florida
1255  Jeff Nwankwo              =  +0.66      348  |   +0.06 1625 |   +0.60 1013 |   -2.96 1835 |  Youngstown St.
1256  Fabian Flores             =  +0.66      228  |   -0.27 1970 |   +0.93  729 |  +10.54  656 |  DePaul
1257  Milhan Charles            =  +0.65      139  |   +0.54 1147 |   +0.11 1531 |   +2.76 1338 |  Fla. Atlantic
1258  Jasiah Jervis             =  +0.65      339  |   -0.10 1786 |   +0.75  876 |  +13.78  459 |  Michigan St.
1259  Evan Stinson              =  +0.65      224  |   -1.04 2628 |   +1.69  278 |   +3.41 1283 |  Stanford
1260  Nic Codie                 =  +0.64      180  |   -0.80 2428 |   +1.45  397 |   +8.90  783 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Gus Yalden                =  +0.64      152  |   +0.71  996 |   -0.07 1717 |   +5.59 1073 |  Vermont
1262  JT Pettigrew              =  +0.64      346  |   +1.10  717 |   -0.46 2115 |   +4.37 1192 |  Valparaiso
1263  Nino Carter-Smith         =  +0.64      182  |   +0.65 1056 |   -0.00 1646 |   +2.45 1368 |  NIU
1264  Ty-Laur Johnson           =  +0.64      266  |   -0.85 2473 |   +1.49  379 |   +0.59 1516 |  Tennessee St.
1265  Jayce Nathaniel           =  +0.64      271  |   +0.16 1527 |   +0.48 1121 |   +3.65 1257 |  UIC
1266  Rene D'Amelio             =  +0.64      193  |   -0.12 1806 |   +0.76  869 |   -2.37 1792 |  California Baptist
1267  Tajuan Simpkins           =  +0.64      287  |   +1.74  377 |   -1.10 2706 |   +9.00  773 |  Mississippi St.
1268  Vice Zanki                =  +0.64      125  |   +0.56 1136 |   +0.08 1562 |   -1.63 1722 |  La Salle
1269  Ben Oosterbaan            =  +0.64      196  |   -0.19 1875 |   +0.82  808 |   +8.15  838 |  San Francisco
1270  Jaylen Harrell            =  +0.64      397  |   +0.81  906 |   -0.17 1830 |   -4.00 1939 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Kris Parker               =  +0.64      181  |   -1.11 2687 |   +1.74  249 |   +7.73  875 |  Kennesaw St.
1272  Tucker Anderson           =  +0.63      224  |   +0.48 1217 |   +0.16 1481 |   -0.59 1624 |  Central Ark.
1273  AJ Storr                  =  +0.63      130  |   +0.47 1223 |   +0.16 1470 |   +1.92 1407 |  UNLV
1274  Makhan Diouf              =  +0.63      161  |   -0.06 1746 |   +0.69  923 |   -2.23 1774 |  Lindenwood
1275  Jaxson Terry              =  +0.63      166  |   +0.48 1216 |   +0.15 1485 |   +6.72  968 |  Boston U.
1276  Seydina N'Diaye           =  +0.63      227  |   -0.51 2192 |   +1.14  578 |   +3.82 1244 |  FIU
1277  Chidi Chiakwelu           =  +0.63      273  |   +0.32 1369 |   +0.30 1319 |   -3.67 1903 |  Presbyterian
1278  Josh Smith                =  +0.63      251  |   +0.94  827 |   -0.31 1965 |   -4.61 2001 |  Southern Ind.
1279  Trey Williams Jr          =  +0.62      132  |   +0.37 1334 |   +0.26 1376 |   +0.92 1485 |  Missouri St.
1280  Boden Williams            =  +0.62      383  |   +0.78  937 |   -0.16 1818 |   -4.80 2015 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Tim Franks                =  +0.62      328  |   +0.39 1320 |   +0.23 1396 |   +3.18 1305 |  St. Thomas (MN)
1282  Akbar Waheed III          =  +0.62      116  |   -0.32 2009 |   +0.94  718 |   +9.28  752 |  St. Bonaventure
1283  Fedor Zugic               =  +0.62      310  |   -0.49 2176 |   +1.11  602 |   +4.53 1174 |  Santa Clara
1284  Maksim Brnovic            =  +0.62      229  |   +0.73  984 |   -0.11 1764 |  +13.53  472 |  Arizona
1285  Jayden Thomas             =  +0.62      217  |   -0.28 1983 |   +0.90  743 |   -4.83 2018 |  North Dakota
1286  Sayon Keita               =  +0.61      303  |   +0.03 1656 |   +0.58 1035 |   +4.56 1172 |  North Carolina
1287  Luke Rasmussen            =  +0.61      267  |   +0.06 1616 |   +0.55 1060 |   +4.22 1204 |  Marshall
1288  Aidan Hadaway             =  +0.61      186  |   -1.10 2684 |   +1.71  264 |   -2.15 1764 |  Green Bay
1289  Elidjah Savane            =  +0.61      261  |   -0.79 2416 |   +1.40  424 |   -0.75 1634 |  Ga. Southern
1290  Sin'Cere Jones            =  +0.61      110  |   +0.08 1596 |   +0.53 1079 |  +13.83  456 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Jeremy Elyzee             =  +0.61      383  |   +1.41  547 |   -0.80 2462 |   +1.25 1451 |  UAB
1292  Kobe McDowell-White       =  +0.60      410  |   +1.18  666 |   -0.58 2243 |   +3.03 1315 |  Chattanooga
1293  Kevon Vanderhorst         =  +0.59      481  |   -0.73 2361 |   +1.32  469 |   -0.59 1623 |  Iona
1294  Frederik Erichsen         =  +0.59      248  |   -0.36 2051 |   +0.95  701 |   -3.72 1907 |  Radford
1295  Jake Wilkins              =  +0.59      341  |   +0.07 1611 |   +0.52 1083 |   +7.27  924 |  California
1296  Devin Royal               =  +0.59      406  |   +0.28 1401 |   +0.31 1316 |   +5.90 1042 |  Villanova
1297  Rashaud Marshall          =  +0.59      242  |   -0.40 2097 |   +0.99  677 |   -3.64 1899 |  Austin Peay
1298  Antoine Lorick III        =  +0.59      303  |   -0.06 1748 |   +0.65  964 |   -2.81 1821 |  Buffalo
1299  Noah Feddersen            =  +0.59      324  |   -0.64 2280 |   +1.22  515 |   +5.58 1075 |  Colorado
1300  Reid Ducharme             =  +0.59      434  |   +1.44  533 |   -0.85 2510 |   +4.21 1206 |  Siena


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Braelon Green             =  +0.58      317  |   -0.84 2470 |   +1.42  410 |   +2.26 1378 |  Eastern Mich.
1302  Jackson Hicke             =  +0.58      446  |   +0.09 1588 |   +0.49 1119 |   -0.70 1630 |  Princeton
1303  LJ Hackman                =  +0.57      271  |   +1.33  585 |   -0.75 2424 |   +2.45 1366 |  Western Ky.
1304  Korbin Dixon              =  +0.57      118  |   -0.69 2329 |   +1.26  497 |   +0.01 1567 |  Elon
1305  Owen Bronston, Jr.        =  +0.57      199  |   -0.10 1797 |   +0.67  936 |   -9.07 2416 |  Cleveland St.
1306  Christopher Kirkpatrick   =  +0.57      357  |   +1.26  622 |   -0.69 2369 |   -0.15 1584 |  Princeton
1307  Elijah Jones              =  +0.57      243  |   -0.08 1764 |   +0.64  972 |  +13.15  488 |  George Mason
1308  Elijah Gertrude           =  +0.56      245  |   -0.11 1801 |   +0.67  938 |  +14.02  445 |  Virginia
1309  Caden Symons              =  +0.56      338  |   +1.01  777 |   -0.45 2104 |   -0.43 1605 |  Evansville
1310  Cam Manyawu               =  +0.56      115  |   -0.23 1931 |   +0.79  843 |  +15.38  373 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Davis Kemper              =  +0.56      107  |   -0.55 2224 |   +1.11  600 |  +13.22  484 |  Saint Joseph's
1312  Nick Townsend             =  +0.55      468  |   +0.21 1479 |   +0.34 1273 |   +5.95 1036 |  Stanford
1313  Jabez Jenkins             =  +0.55      311  |   -0.72 2357 |   +1.27  493 |   +2.19 1381 |  Belmont
1314  Marcus Jackson            =  +0.55      181  |   -0.20 1893 |   +0.74  879 |   -6.39 2166 |  Mercyhurst
1315  Jason Fontenet II         =  +0.55      346  |   +0.43 1260 |   +0.11 1530 |   +8.54  812 |  Rhode Island
1316  Manie Joses               =  +0.54      163  |   -0.81 2433 |   +1.35  451 |   +4.95 1136 |  Hawaii
1317  Uriah Tenette             =  +0.54      395  |   -0.03 1711 |   +0.57 1042 |   +6.00 1028 |  New Mexico
1318  Isaiah Brown              =  +0.54      190  |   -0.06 1744 |   +0.60 1015 |   +2.53 1358 |  Howard
1319  Damien Mayo Jr.           =  +0.54      383  |   +0.84  890 |   -0.30 1951 |   +3.77 1247 |  Southern Ill.
1320  BRAXTON.STACKER           =  +0.54      142  |   +0.17 1519 |   +0.37 1233 |   -3.64 1898 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Alton Hamilton IV         =  +0.54      302  |   +0.09 1585 |   +0.44 1159 |   -7.20 2251 |  Eastern Wash.
1322  Jaiun Simon               =  +0.53      153  |   +0.18 1511 |   +0.35 1256 |   +9.22  756 |  Dayton
1323  Sam Wright                =  +0.53      331  |   +0.91  848 |   -0.38 2032 |   -0.25 1595 |  Colgate
1324  Zander Carter             =  +0.53      315  |   +1.00  784 |   -0.47 2132 |   +5.47 1087 |  Liberty
1325  Kamden McGilveary         =  +0.53      181  |   +0.50 1195 |   +0.03 1603 |   -5.65 2105 |  Ball St.
1326  Isaiah Abraham            =  +0.53      324  |   +0.12 1567 |   +0.41 1190 |   +3.40 1284 |  Kansas St.
1327  Jaden Alexander           =  +0.52      367  |   +0.70 1004 |   -0.18 1833 |   +2.83 1333 |  CSU Bakersfield
1328  Grant Best                =  +0.52      422  |   +0.56 1137 |   -0.04 1685 |   +2.56 1356 |  Air Force
1329  Del Jones                 =  +0.52      153  |   -0.69 2331 |   +1.21  523 |   +6.01 1027 |  Seton Hall
1330  Samson Reilly             =  +0.52      300  |   +2.21  203 |   -1.69 3035 |   -4.06 1947 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Izan Almansa              =  +0.52      238  |   -0.78 2411 |   +1.30  481 |   +3.88 1243 |  Gonzaga
1332  Jackson Keith             =  +0.52      256  |   -0.10 1791 |   +0.61  999 |  +10.80  634 |  Davidson
1333  Jake West                 =  +0.52      399  |   +0.87  870 |   -0.36 2014 |   -1.10 1672 |  Northwestern
1334  Jed Miller                =  +0.51      246  |   +0.62 1081 |   -0.11 1754 |   +0.90 1487 |  Montana St.
1335  Dylan Bordon              =  +0.51      484  |   -0.61 2265 |   +1.11  594 |   +2.48 1363 |  San Francisco
1336  Jhett Carter              =  +0.51      259  |   +1.19  662 |   -0.68 2361 |   -0.93 1649 |  Wofford
1337  Jacob Bascom              =  +0.51      174  |   -0.95 2559 |   +1.46  391 |   -5.53 2093 |  Central Mich.
1338  Sage Mateo                =  +0.51      112  |   +0.27 1417 |   +0.23 1399 |   +2.51 1361 |  Cornell
1339  Brandon Fussell           =  +0.51      180  |   +0.19 1504 |   +0.31 1306 |   -0.54 1615 |  Samford
1340  Dusan Makitan             =  +0.50      365  |   +1.49  504 |   -0.99 2623 |   +5.83 1049 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Tre Powell                =  +0.50      166  |   +1.34  578 |   -0.84 2494 |  -12.13 2664 |  Alabama St.
1342  Gabe Weis                 =  +0.50      150  |   +0.29 1394 |   +0.21 1425 |   +2.76 1339 |  Western Ky.
1343  Obinna Ekezie Jr.         =  +0.50      196  |   +0.04 1643 |   +0.45 1153 |   +5.60 1071 |  Louisville
1344  Brendan Coyle             =  +0.49      467  |   +0.19 1509 |   +0.31 1314 |   +4.16 1215 |  Siena
1345  Preston Turner            =  +0.49      139  |   -1.05 2637 |   +1.54  351 |   -1.49 1707 |  UTSA
1346  Justin Houser             =  +0.49      226  |   -0.14 1831 |   +0.63  984 |   +0.60 1515 |  FGCU
1347  Noah Cleveland            =  +0.49      272  |   -1.02 2612 |   +1.51  362 |   +3.00 1319 |  Illinois St.
1348  Matai Baptiste            =  +0.49      217  |   +1.30  602 |   -0.81 2472 |   +5.00 1132 |  Boston U.
1349  Jorke Aav                 =  +0.49      230  |   +0.11 1569 |   +0.38 1222 |   +0.37 1536 |  Longwood
1350  Shaun Wysocki             =  +0.48      456  |   +1.16  681 |   -0.68 2365 |   -3.39 1873 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Xander Pintelon           =  +0.48      206  |   -0.02 1707 |   +0.51 1101 |   +9.74  719 |  Wake Forest
1352  Isaiah Lewis              =  +0.48      178  |   +0.08 1598 |   +0.40 1196 |   -3.59 1894 |  A&M-Corpus Christi
1353  Xavier Booker             =  +0.48      244  |   +0.39 1311 |   +0.09 1556 |  +12.90  509 |  UCLA
1354  Kanaan Carlyle            =  +0.48      406  |   +0.68 1025 |   -0.20 1853 |   -1.55 1713 |  Fla. Atlantic
1355  Adante’ Holiman           =  +0.48      327  |   +1.97  291 |   -1.49 2941 |   +5.25 1108 |  Old Dominion
1356  Josiah Shackelford        =  +0.48      320  |   +1.54  473 |   -1.06 2686 |   +1.48 1436 |  Bowling Green
1357  Sir Issac Herron          =  +0.48      110  |   +0.15 1539 |   +0.33 1287 |   +2.27 1377 |  Temple
1358  Josiah Johnson            =  +0.47      256  |   -1.07 2655 |   +1.54  349 |   +5.48 1085 |  UC Irvine
1359  James Brown               =  +0.47      366  |   -0.13 1826 |   +0.60 1010 |   +1.33 1445 |  Howard
1360  Deywilk Tavarez           =  +0.47      138  |   +1.06  746 |   -0.59 2257 |   -4.34 1973 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Bradyn Hubbard            =  +0.47      289  |   +1.32  590 |   -0.85 2509 |   -4.29 1969 |  Little Rock
1362  Jordan Marsh              =  +0.47      229  |   +0.30 1391 |   +0.17 1464 |   +2.17 1383 |  Temple
1363  Jay Rodgers               =  +0.47      108  |   +0.12 1561 |   +0.34 1267 |   +7.21  930 |  Penn St.
1364  Tyler Harris              =  +0.47      191  |   -0.20 1901 |   +0.67  942 |   +2.09 1394 |  UNLV
1365  Jeremiah Jones            =  +0.47      336  |   +0.95  816 |   -0.48 2142 |   +3.88 1241 |  Lamar University
1366  Bryce Heard               =  +0.47      269  |   -0.16 1854 |   +0.63  983 |   +8.96  778 |  Wichita St.
1367  Alonzo Clawson-Smith      =  +0.47      236  |   +0.71  994 |   -0.25 1891 |   -7.53 2280 |  Southeast Mo. St.
1368  Daniel Ogunyemi           =  +0.46      292  |   +0.51 1180 |   -0.05 1698 |   -5.12 2047 |  Yale
1369  Jacob McFarland           =  +0.46      137  |   +0.36 1339 |   +0.10 1539 |   +2.97 1323 |  Pacific
1370  Josh Goodwin              =  +0.46      132  |   +0.20 1487 |   +0.26 1375 |   -0.56 1621 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  James Morrow              =  +0.46      213  |   -0.00 1688 |   +0.46 1139 |  -11.09 2599 |  Jacksonville
1372  Nyk Lewis                 =  +0.46      400  |   +1.05  753 |   -0.59 2255 |   +8.15  837 |  VCU
1373  Armandas Bancevicius      =  +0.46      174  |   +0.33 1361 |   +0.13 1510 |   +1.57 1428 |  UT Martin
1374  Mike James                =  +0.46      463  |   -0.14 1832 |   +0.60 1014 |   +5.27 1107 |  South Fla.
1375  Mike Broxton jr           =  +0.46      135  |   +1.25  628 |   -0.79 2457 |   -3.50 1885 |  UTSA
1376  Elias Rapieque            =  +0.45      211  |   -1.11 2689 |   +1.56  337 |   +2.12 1392 |  Loyola Chicago
1377  Axton Perry               =  +0.45      178  |   +0.69 1016 |   -0.23 1879 |   -5.22 2056 |  Southeast Mo. St.
1378  Izaiah Day                =  +0.45      180  |   +1.05  759 |   -0.59 2258 |   -5.10 2046 |  Morehead St.
1379  Quintero Barnett          =  +0.45      342  |   -0.14 1836 |   +0.59 1022 |   -0.96 1652 |  Middle Tenn.
1380  Shane Blakeney            =  +0.45      149  |   +0.28 1405 |   +0.17 1465 |  +12.22  551 |  South Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Jabri Fitzpatrick         =  +0.45      283  |   +0.09 1592 |   +0.36 1244 |   +2.12 1391 |  Eastern Mich.
1382  Gavin Gores               =  +0.44      262  |   -0.37 2062 |   +0.81  820 |   +8.62  802 |  Wyoming
1383  Antoine Hurns             =  +0.44      191  |   +0.33 1359 |   +0.10 1538 |   +1.50 1433 |  N.C. A&T
1384  Rahmir Barno              =  +0.44      171  |   +1.30  600 |   -0.86 2516 |   -1.99 1750 |  UC San Diego
1385  Max Majerle               =  +0.43      163  |   +1.33  583 |   -0.90 2551 |   -9.87 2488 |  Northern Ariz.
1386  Matt Mayock               =  +0.43      375  |   +1.09  726 |   -0.66 2339 |   +0.21 1545 |  American
1387  Kam Burton                =  +0.43      307  |   +1.82  341 |   -1.40 2895 |   -3.90 1931 |  La Salle
1388  Boogie Fland              =  +0.43      140  |   -0.29 1991 |   +0.72  903 |   +7.39  913 |  Florida
1389  Jamari Phillips           =  +0.42      336  |   -0.66 2305 |   +1.08  623 |   -3.21 1860 |  Washington St.
1390  Nikola Janicic            =  +0.42      214  |   -0.86 2488 |   +1.28  489 |   +2.81 1335 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Marqui Worthy             =  +0.41      305  |   +1.47  514 |   -1.05 2679 |   +3.92 1237 |  San Diego
1392  Jaheem Webber             =  +0.41      265  |   +0.43 1268 |   -0.02 1662 |   +4.66 1156 |  Southern Ill.
1393  Peyton Marshall           =  +0.41      147  |   +0.42 1276 |   -0.01 1655 |   +9.34  748 |  Charlotte
1394  Jeremiah Cherry           =  +0.41      322  |   +0.68 1024 |   -0.27 1916 |   +8.07  843 |  San Diego St.
1395  Shane Pendergrass         =  +0.41      182  |   +0.59 1108 |   -0.18 1835 |  +12.96  502 |  George Mason
1396  CJ Larry                  =  +0.41      107  |   -0.67 2313 |   +1.08  627 |   +0.71 1505 |  Northwestern St.
1397  Isaiah Williams           =  +0.41      178  |   +0.04 1649 |   +0.37 1235 |   +7.05  942 |  Wright St.
1398  Michael Madueme           =  +0.41      177  |   -1.30 2810 |   +1.70  269 |   +6.12 1018 |  Columbia
1399  Dallas Gardner            =  +0.40      460  |   +0.39 1315 |   +0.01 1628 |   -1.96 1746 |  Ga. Southern
1400  Ayden Johnson             =  +0.40      380  |   +0.71  997 |   -0.31 1958 |   -2.45 1797 |  Merrimack


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Brennan Miller            =  +0.40      283  |   +0.51 1191 |   -0.10 1749 |   -1.98 1749 |  SIUE
1402  Marvin Christie III       =  +0.40      121  |   +0.26 1427 |   +0.14 1505 |   -1.46 1704 |  Jacksonville St.
1403  Youssouf Singare          =  +0.40      239  |   -2.09 3145 |   +2.48   73 |  -12.77 2697 |  Wagner
1404  Aiden Derkack             =  +0.39      427  |   -0.25 1954 |   +0.65  969 |   +5.58 1074 |  Dayton
1405  Timotej Malovec           =  +0.39      284  |   +0.85  881 |   -0.46 2118 |   +1.20 1458 |  Kansas St.
1406  Chris Johnson             =  +0.39      354  |   +1.05  755 |   -0.66 2337 |  +11.76  572 |  Oregon St.
1407  Kaseem Watson             =  +0.39      356  |   -0.04 1723 |   +0.44 1163 |   -0.23 1592 |  East Carolina
1408  Jacob Meyer               =  +0.39      465  |   +0.10 1574 |   +0.29 1341 |   +0.99 1477 |  Georgia St.
1409  Jarne Elouna Eyenga       =  +0.39      157  |   +1.62  429 |   -1.23 2798 |   +0.89 1488 |  Rice
1410  Jaylen Thompson           =  +0.39      268  |   -0.71 2343 |   +1.09  615 |   +1.04 1471 |  Pacific


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Ashton Reynolds           =  +0.38      193  |   -0.26 1966 |   +0.65  963 |   -7.87 2314 |  Central Conn. St.
1412  Ryan Agarwal              =  +0.38      305  |   +0.09 1591 |   +0.29 1334 |   +3.58 1263 |  Loyola Chicago
1413  Camden Heide              =  +0.38      335  |   +1.22  638 |   -0.84 2497 |  +10.38  668 |  South Carolina
1414  Ashley Sims, II           =  +0.38      351  |   -0.76 2391 |   +1.15  572 |   -9.81 2479 |  Southeastern La.
1415  Jeremy Foumena            =  +0.38      178  |   +0.90  858 |   -0.52 2180 |   +0.51 1525 |  UNLV
1416  Ricky Liburd              =  +0.38      263  |   +0.43 1270 |   -0.05 1695 |   +7.24  927 |  Michigan
1417  Diego Garavaglia          =  +0.38      122  |   +1.08  730 |   -0.70 2378 |  +15.07  387 |  Rutgers
1418  Chase Martin              =  +0.38      260  |   +0.40 1307 |   -0.02 1667 |   -3.23 1862 |  Oral Roberts
1419  Jayden Pretty             =  +0.38      111  |   -0.01 1692 |   +0.38 1210 |   +0.76 1500 |  South Carolina St.
1420  Timoty van der Knaap      =  +0.37      235  |   -0.96 2568 |   +1.34  456 |   -1.92 1742 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Sebastian Mack            =  +0.37      302  |   +0.46 1230 |   -0.09 1732 |   -0.28 1598 |  UNLV
1422  Ognjen Stankovic          =  +0.37      308  |   +0.02 1674 |   +0.36 1252 |   -2.74 1815 |  Manhattan
1423  Novak Manojlovic          =  +0.37      135  |   -0.57 2242 |   +0.94  714 |   -3.58 1892 |  Manhattan
1424  Zion Sensley              =  +0.37      470  |   +0.35 1344 |   +0.02 1622 |   +0.62 1514 |  LMU (CA)
1425  Martin Giant              =  +0.36      152  |   +0.63 1067 |   -0.28 1928 |   -4.66 2005 |  UNC Greensboro
1426  Connor Essegian           =  +0.36      106  |   +0.34 1353 |   +0.02 1619 |  +18.30  247 |  Nebraska
1427  Nick Petronio             =  +0.36      354  |   +0.74  975 |   -0.39 2036 |   +2.13 1388 |  Delaware
1428  Caleb Hollenbeck          =  +0.35      246  |   +1.01  778 |   -0.65 2333 |   +5.54 1081 |  Tennessee Tech
1429  Damarien Yates            =  +0.35      150  |   -0.69 2332 |   +1.05  646 |   -5.27 2063 |  North Ala.
1430  Je'Shawn Stevenson        =  +0.35      406  |   +0.42 1288 |   -0.07 1715 |   +1.84 1411 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Brock McClure             =  +0.35      134  |   +0.66 1049 |   -0.31 1960 |   +3.81 1245 |  Southern Ill.
1432  Luke Winkel               =  +0.35      317  |   +0.12 1564 |   +0.23 1405 |   -4.06 1948 |  North Dakota
1433  DUG.MCDANIEL              =  +0.35      160  |   -0.24 1941 |   +0.59 1020 |   +2.24 1379 |  Pacific
1434  Julius Thedford           =  +0.34      220  |   +0.45 1249 |   -0.10 1751 |   +4.27 1198 |  Memphis
1435  Rickey Ballard            =  +0.34      392  |   +0.30 1390 |   +0.04 1599 |   -2.20 1770 |  Queens (NC)
1436  Yaroslav Nikonov          =  +0.33      335  |   +0.69 1014 |   -0.36 2013 |   -2.33 1788 |  Portland St.
1437  Andrew Hilman             =  +0.33      374  |   +0.27 1413 |   +0.06 1586 |   +2.16 1384 |  San Francisco
1438  Abijah Franklin           =  +0.33      317  |   +0.98  802 |   -0.65 2324 |   +6.32 1001 |  Furman
1439  Tony Williams             =  +0.33      351  |   +0.03 1659 |   +0.30 1332 |   +1.37 1444 |  Fairfield
1440  Caden Bell                =  +0.32      328  |   +1.07  737 |   -0.75 2418 |   -3.99 1938 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Brady MacAdams            =  +0.32      110  |   -0.39 2080 |   +0.71  909 |   -0.44 1606 |  Marist
1442  Blake Forrest             =  +0.32      322  |   -0.15 1843 |   +0.47 1135 |   -1.06 1664 |  Colgate
1443  Elhadji Diallo            =  +0.32      156  |   -1.43 2882 |   +1.75  242 |   -0.64 1627 |  UMass Lowell
1444  Jaden Daughtry            =  +0.32      279  |   +0.77  951 |   -0.45 2110 |   +5.30 1106 |  Stony Brook
1445  Chuck Love III            =  +0.31      191  |   +0.05 1633 |   +0.26 1371 |   -5.19 2054 |  Austin Peay
1446  Eetu Heinonen             =  +0.31      146  |   -0.09 1781 |   +0.41 1191 |  +13.37  481 |  Davidson
1447  Jalen Vazquez             =  +0.31      289  |   +0.81  912 |   -0.49 2153 |   -2.05 1756 |  Lehigh
1448  Troy Henderson            =  +0.31      154  |   +0.36 1341 |   -0.04 1691 |  +10.61  647 |  Tennessee
1449  David Mirkovic            =  +0.31      106  |   +0.52 1178 |   -0.21 1859 |  +13.41  478 |  Illinois
1450  Junjie Wang               =  +0.31      333  |   -0.79 2419 |   +1.10  612 |   +0.17 1553 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Caleb Steger              =  +0.31      117  |   +0.64 1062 |   -0.33 1981 |  +11.27  604 |  Texas St.
1452  Romari Robinson           =  +0.31      130  |   +0.28 1404 |   +0.02 1614 |   -4.91 2027 |  Sacramento St.
1453  Amir Taylor               =  +0.30      250  |   +0.18 1514 |   +0.13 1513 |   +3.66 1256 |  Kennesaw St.
1454  Kyrone Alexander          =  +0.30      439  |   -0.05 1732 |   +0.35 1261 |   +4.05 1227 |  Boston U.
1455  Arness Lawson             =  +0.30      205  |   +0.51 1190 |   -0.20 1857 |   +4.57 1169 |  Duquesne
1456  Kwame Evans Jr.           =  +0.30      307  |   -0.33 2022 |   +0.63  981 |   +5.21 1114 |  Villanova
1457  Curtis Givens III         =  +0.30      178  |   -0.91 2528 |   +1.21  526 |   +6.37  997 |  Ohio St.
1458  Tahlan Pettway            =  +0.30      368  |   +1.11  715 |   -0.81 2473 |   +7.03  943 |  UNCW
1459  Luke Skaljac              =  +0.30      308  |   +1.00  785 |   -0.70 2381 |   +4.60 1161 |  Miami (OH)
1460  Jack Browder              =  +0.29      232  |   +1.04  763 |   -0.75 2416 |   -3.73 1908 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Ryan Blount               =  +0.29      293  |   -0.25 1952 |   +0.54 1066 |   +0.99 1479 |  Tulane
1462  Issac Williamson          =  +0.29      222  |   -1.29 2805 |   +1.58  326 |   -0.36 1600 |  UNLV
1463  Yoav Berman               =  +0.29      394  |   +0.59 1107 |   -0.30 1954 |   +5.05 1129 |  Duquesne
1464  Caleb Smith               =  +0.29      131  |   -0.08 1762 |   +0.37 1238 |   +2.48 1364 |  CSUN
1465  Bradley Floyd             =  +0.29      259  |   -0.74 2372 |   +1.03  653 |   -3.25 1863 |  Austin Peay
1466  Adam Harakow              =  +0.29      258  |   -0.19 1877 |   +0.48 1129 |   +3.43 1282 |  Western Mich.
1467  Wyatt DeGraaf             =  +0.29      129  |   -0.05 1738 |   +0.34 1279 |   +3.10 1311 |  Brown
1468  Malik Messina-Moore       =  +0.29      363  |   +0.84  888 |   -0.55 2205 |   +2.84 1332 |  Illinois St.
1469  Alonzo Dodd               =  +0.28      337  |   +1.13  699 |   -0.84 2502 |   -8.85 2400 |  East Texas A&M
1470  Stevie Elam               =  +0.28      291  |   +0.33 1363 |   -0.04 1692 |   +4.37 1190 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Isaac Davis               =  +0.28      237  |   +0.25 1445 |   +0.03 1602 |   -0.16 1585 |  Utah Valley
1472  Terrance Ford Jr.         =  +0.28      134  |   -0.42 2118 |   +0.70  914 |   +0.32 1540 |  UNLV
1473  Tyler King                =  +0.28      235  |   -1.58 2954 |   +1.86  203 |   +1.40 1443 |  SIUE
1474  Jelani Hamilton           =  +0.28      298  |   +1.19  658 |   -0.91 2567 |   -2.28 1781 |  Fla. Atlantic
1475  Ylan Esso Essis           =  +0.28      293  |   -0.02 1701 |   +0.29 1335 |   +4.38 1189 |  UC Davis
1476  Treyson Anderson          =  +0.28      238  |   +0.02 1668 |   +0.26 1378 |   +5.30 1105 |  Butler
1477  Christian Doerr           =  +0.28      246  |   -0.59 2256 |   +0.87  773 |   +4.22 1205 |  Towson
1478  MAJOR.FREEMAN             =  +0.28      136  |   -0.55 2222 |   +0.83  807 |  -13.25 2734 |  Texas Southern
1479  Carlos Varela             =  +0.28      252  |   -1.30 2816 |   +1.58  327 |   -7.15 2243 |  UMBC
1480  Connor Dubsky             =  +0.27      265  |   +1.42  538 |   -1.15 2740 |   -5.28 2065 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Kayvaun Mulready          =  +0.27      503  |   +1.56  463 |   -1.28 2834 |   +5.98 1033 |  Georgetown
1482  Luca Ace-Nasteski         =  +0.27      166  |   -0.72 2354 |   +0.99  680 |   -5.81 2116 |  Harvard
1483  Pace Prosser              =  +0.27      583  |   +1.21  649 |   -0.94 2583 |   +3.61 1260 |  Siena
1484  Mason Jones               =  +0.27      284  |   -1.50 2919 |   +1.77  231 |   -5.96 2123 |  Ball St.
1485  DeMarco Johnson           =  +0.27      106  |   +0.10 1584 |   +0.17 1462 |   +5.79 1053 |  Marshall
1486  Eren Banks                =  +0.27      180  |   +0.37 1329 |   -0.10 1747 |   +0.00 1571 |  App State
1487  Matt Dann                 =  +0.26      138  |   -0.19 1884 |   +0.46 1147 |   -3.10 1852 |  Sam Houston
1488  Nathan Kirk               =  +0.26      239  |   +0.62 1078 |   -0.36 2011 |   -0.52 1611 |  Iona
1489  Terry McMorris            =  +0.26      237  |   -0.69 2328 |   +0.95  702 |   +2.03 1397 |  San Diego
1490  Dallas Hobbs              =  +0.26      263  |   -0.37 2063 |   +0.63  978 |   +0.59 1517 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Alliou Fall               =  +0.26      209  |   -0.47 2164 |   +0.73  892 |   -0.58 1622 |  Iona
1492  Uzziah Buntyn             =  +0.26      247  |   +0.02 1671 |   +0.24 1394 |   +1.65 1422 |  NIU
1493  Trey Harris III           =  +0.25      190  |   +0.25 1444 |   +0.00 1634 |   -1.90 1739 |  Tarleton St.
1494  Lazar Milosevic           =  +0.25      268  |   +1.79  354 |   -1.54 2966 |   -0.56 1619 |  Longwood
1495  Kaden Tate                =  +0.25      174  |   -1.47 2900 |   +1.72  256 |   -6.20 2144 |  North Dakota St.
1496  Jasai Miles               =  +0.25      425  |   -0.20 1897 |   +0.45 1157 |   +0.73 1504 |  LMU (CA)
1497  CJ Happy                  =  +0.25      152  |   -0.42 2116 |   +0.67  943 |   -0.04 1575 |  Princeton
1498  Erich Harding             =  +0.25      181  |   -1.61 2974 |   +1.86  201 |   +2.69 1343 |  Marshall
1499  Bryce Cofield             =  +0.24      315  |   -0.38 2073 |   +0.62  988 |   +2.18 1382 |  CSU Bakersfield
1500  Dennis Parker, Jr.        =  +0.24      124  |   +0.78  939 |   -0.54 2197 |   +7.84  867 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Fynn Schott               =  +0.24      185  |   +0.99  796 |   -0.75 2419 |   +1.13 1464 |  Utah
1502  Makhi Leach               =  +0.24      333  |   +1.50  493 |   -1.27 2824 |   +1.20 1457 |  Bowling Green
1503  RJ Taylor                 =  +0.24      307  |   +0.41 1297 |   -0.17 1824 |  -12.60 2689 |  Oakland
1504  Evan Haywood              =  +0.24      390  |   +1.02  771 |   -0.79 2454 |   +4.62 1159 |  Pepperdine
1505  Josiah Moore              =  +0.23      370  |   -0.08 1761 |   +0.31 1312 |   +1.67 1421 |  Tulane
1506  Elias Obenyah             =  +0.23      182  |   -0.27 1968 |   +0.50 1103 |   +4.38 1187 |  Stanford
1507  Sam Orme                  =  +0.23      266  |   -0.14 1839 |   +0.38 1223 |  +14.30  431 |  Nebraska
1508  Julian Bowie              =  +0.23      263  |   +0.92  836 |   -0.69 2371 |   +4.43 1181 |  Boise St.
1509  Dragos Lungu              =  +0.23      407  |   +0.05 1636 |   +0.18 1450 |   -1.65 1725 |  Fresno St.
1510  Maruan Cicic              =  +0.23      165  |   +0.70 1011 |   -0.47 2125 |   -3.28 1866 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Christian Alston          =  +0.23      186  |   +1.21  651 |   -0.98 2618 |   +0.75 1502 |  Tennessee St.
1512  Lamar Washington          =  +0.23      141  |   -0.77 2393 |   +0.99  678 |   +3.92 1236 |  Boise St.
1513  Cameron Fens              =  +0.22      146  |   -0.09 1782 |   +0.31 1307 |   +3.51 1272 |  North Carolina
1514  Dace Pleasant             =  +0.22      248  |   -1.50 2920 |   +1.72  254 |   -7.86 2313 |  Omaha
1515  William Whorton           =  +0.22      145  |   +0.49 1203 |   -0.27 1926 |   +3.98 1232 |  Memphis
1516  Cameron Hiatt             =  +0.22      276  |   +0.38 1325 |   -0.17 1820 |   -1.29 1690 |  Dartmouth
1517  Luka Skoric               =  +0.22      192  |   -0.43 2135 |   +0.65  966 |   +6.45  993 |  San Diego St.
1518  Karter Knox               =  +0.22      379  |   +0.33 1358 |   -0.12 1769 |   +2.61 1351 |  Louisville
1519  Tiernan Stynes            =  +0.21      277  |   +1.38  562 |   -1.16 2755 |   +2.66 1345 |  Cal St. Fullerton
1520  Rashund Washington Jr     =  +0.21      364  |   +0.43 1274 |   -0.22 1870 |   +3.52 1270 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Tyrin Jones               =  +0.21      358  |   +0.93  829 |   -0.72 2394 |   -1.22 1685 |  UNLV
1522  Oskar Stumer              =  +0.21      364  |   +0.63 1076 |   -0.42 2075 |   -3.66 1902 |  Denver
1523  Antonio Dorn              =  +0.21      116  |   +0.39 1312 |   -0.18 1838 |   +8.84  787 |  Wake Forest
1524  Julian Greer              =  +0.21      113  |   -0.05 1730 |   +0.25 1382 |  -19.31 3037 |  Southern U.
1525  Jameel Morris             =  +0.21      277  |   +0.12 1562 |   +0.08 1558 |  -12.01 2655 |  Bethune-Cookman
1526  Parker Seithel            =  +0.20      196  |   +0.23 1461 |   -0.03 1674 |   -6.51 2179 |  Lindenwood
1527  Lenny Anigbata            =  +0.20      347  |   +0.12 1563 |   +0.07 1568 |   +2.06 1396 |  Chattanooga
1528  Dylan Benner              =  +0.20      201  |   +0.03 1658 |   +0.17 1469 |   -2.47 1798 |  Army West Point
1529  Aleksa Dimitrijevic       =  +0.19      122  |   -0.11 1804 |   +0.31 1315 |   +7.56  896 |  Tulsa
1530  Mike Price                =  +0.19      318  |   +0.38 1322 |   -0.19 1844 |  -11.10 2600 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Jazz Gardner              =  +0.19      153  |   -1.01 2603 |   +1.20  529 |   +6.32 1000 |  Saint Mary's (CA)
1532  Josh Ward                 =  +0.19      344  |   +0.55 1141 |   -0.36 2015 |   +1.48 1437 |  Cal St. Fullerton
1533  Eternity Eguagie          =  +0.19      282  |   +0.79  926 |   -0.60 2270 |   +3.01 1318 |  Rice
1534  Josh Reed                 =  +0.19      360  |   +0.04 1650 |   +0.15 1490 |   +4.37 1191 |  Penn St.
1535  Justin Moore              =  +0.18      322  |   -0.09 1777 |   +0.27 1361 |   -6.76 2204 |  Hofstra
1536  Emmanuel Stephen          =  +0.18      118  |   +0.75  968 |   -0.57 2228 |   +1.86 1410 |  CSUN
1537  Connor Teasley            =  +0.18      108  |   -0.10 1792 |   +0.28 1357 |  -12.50 2684 |  Bethune-Cookman
1538  Iliam Fevry               =  +0.18      242  |   +0.85  885 |   -0.67 2351 |   -1.46 1702 |  South Dakota
1539  K.J. Windham              =  +0.18      292  |   +0.20 1497 |   -0.02 1666 |   +5.99 1032 |  James Madison
1540  Ben Shtolzberg            =  +0.18      201  |   +0.41 1294 |   -0.23 1880 |  +15.45  368 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Elijah Garner             =  +0.18      201  |   +0.74  979 |   -0.56 2215 |   -9.34 2440 |  Idaho St.
1542  Dayton Forsythe           =  +0.17      177  |   +0.51 1185 |   -0.34 1984 |   +7.64  888 |  Oklahoma
1543  Jaden Tengan              =  +0.17      334  |   +1.64  415 |   -1.46 2930 |   -6.49 2177 |  Long Beach St.
1544  Oliver Junker             =  +0.17      137  |   +0.07 1615 |   +0.10 1537 |   -4.10 1953 |  North Dakota St.
1545  Curtis Williams Jr.       =  +0.17      299  |   -0.46 2148 |   +0.62  989 |  +10.16  685 |  High Point
1546  Josiah Sanders            =  +0.16      369  |   +0.98  798 |   -0.82 2482 |   +5.80 1052 |  Colorado
1547  Jerrin Samuel             =  +0.16      163  |   -0.03 1710 |   +0.19 1439 |   +6.75  964 |  Furman
1548  Isaiah Mbeng              =  +0.16      228  |   -0.41 2101 |   +0.57 1040 |   -3.25 1864 |  Elon
1549  Connor Dow                =  +0.16      248  |   +0.45 1245 |   -0.28 1933 |   -5.23 2060 |  Oral Roberts
1550  Federico Grani            =  +0.16      128  |   -0.14 1830 |   +0.30 1330 |   +8.49  815 |  New Mexico


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Jevon Porter              =  +0.16      420  |   +0.68 1030 |   -0.52 2173 |   +0.52 1523 |  LMU (CA)
1552  Quentin Duncan            =  +0.16      196  |   -0.59 2255 |   +0.75  877 |   -6.91 2217 |  NJIT
1553  Eric Parnell              =  +0.16      123  |   +0.66 1050 |   -0.50 2158 |   +3.37 1289 |  Georgia St.
1554  Pharrel Payne             =  +0.16      388  |   +0.27 1416 |   -0.12 1766 |   +4.94 1137 |  Maryland
1555  Elijah Parker             =  +0.15      198  |   +0.13 1558 |   +0.03 1611 |   -5.68 2108 |  Central Conn. St.
1556  EJ Vernon                 =  +0.15      213  |   -1.23 2772 |   +1.38  433 |   +5.10 1124 |  Boston U.
1557  Erwann Bussing            =  +0.15      180  |   -0.45 2145 |   +0.60 1009 |   -4.24 1962 |  UAlbany
1558  Quinton Perkins II        =  +0.15      420  |   +0.21 1478 |   -0.07 1714 |   -7.05 2228 |  Mercer
1559  Giannos Xanthopoulos      =  +0.15      147  |   -0.82 2441 |   +0.96  692 |   -7.16 2246 |  New Hampshire
1560  Hank Alvey                =  +0.15      345  |   -0.15 1842 |   +0.29 1337 |   -3.46 1884 |  Lehigh


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Owen Larson               =  +0.15      445  |   -0.17 1858 |   +0.31 1304 |   +0.50 1526 |  Drake
1562  Tayshawn Comer            =  +0.14      290  |   -0.98 2581 |   +1.13  587 |   +3.34 1292 |  Washington
1563  Isaiah Malone             =  +0.14      161  |   +0.63 1075 |   -0.48 2144 |   +3.08 1312 |  UCF
1564  Jason Singleton           =  +0.14      285  |   -0.41 2107 |   +0.56 1053 |   -5.49 2086 |  Harvard
1565  Jason Asemota             =  +0.14      110  |   -0.16 1851 |   +0.30 1323 |   +6.80  959 |  UCF
1566  Darius Washington III     =  +0.14      323  |   +0.32 1378 |   -0.17 1831 |   -3.31 1868 |  Coastal Carolina
1567  Jayden Ndjigue            =  +0.14      156  |   -0.55 2226 |   +0.69  920 |   -2.36 1791 |  Massachusetts
1568  Louis OKeefe              =  +0.14      199  |   -0.43 2128 |   +0.57 1045 |   -1.11 1673 |  Princeton
1569  MJ Thomas                 =  +0.14      186  |   +0.29 1396 |   -0.15 1810 |   -0.10 1580 |  UNLV
1570  Marvin McGhee IV          =  +0.13      196  |   +0.71  992 |   -0.58 2242 |   +8.09  841 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  BB.WASHINGTON             =  +0.13      193  |   -0.00 1690 |   +0.14 1506 |   +2.92 1331 |  FGCU
1572  Manasseh Stackhouse       =  +0.13      279  |   -0.18 1869 |   +0.32 1303 |   +1.28 1449 |  IU Indy
1573  Myles Blackley            =  +0.13      282  |   -0.17 1859 |   +0.30 1326 |   -3.57 1890 |  New Hampshire
1574  David Torresani           =  +0.13      144  |   -1.59 2960 |   +1.72  257 |   +7.78  871 |  San Diego St.
1575  Javon Perry               =  +0.13      135  |   -0.35 2044 |   +0.48 1125 |   +6.82  957 |  Rhode Island
1576  Phat Phat Brooks          =  +0.13      346  |   +0.80  915 |   -0.68 2357 |   -8.06 2335 |  Central Mich.
1577  Dallas Thomas             =  +0.13      266  |   -1.01 2599 |   +1.14  577 |   +0.63 1510 |  Clemson
1578  Isaiah Howard             =  +0.13      383  |   +0.02 1669 |   +0.11 1536 |   -4.10 1952 |  Grambling
1579  Jimmie Williams           =  +0.12      265  |   +0.40 1308 |   -0.27 1925 |   +6.25 1008 |  Ohio St.
1580  Drew Fuquay               =  +0.12      193  |   -1.05 2641 |   +1.18  549 |   -3.14 1856 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Bryson Wilson             =  +0.12      133  |   -0.41 2100 |   +0.53 1076 |   -4.80 2016 |  Saint Peter's
1582  Tristan Thompson          =  +0.12      347  |   -0.62 2274 |   +0.74  882 |   -3.06 1844 |  Coastal Carolina
1583  Evan Ashe                 =  +0.12      187  |   -0.14 1837 |   +0.26 1374 |   -3.18 1859 |  Binghamton
1584  Josh Ahayere              =  +0.12      361  |   +0.51 1188 |   -0.39 2041 |   -1.53 1710 |  Colgate
1585  Angelo Brizzi             =  +0.12      157  |   +0.62 1077 |   -0.50 2161 |   +5.38 1093 |  North Carolina
1586  Isaiah Wilks              =  +0.12      179  |   -0.22 1922 |   +0.34 1275 |   -8.52 2362 |  Louisiana
1587  Victory Onuetu            =  +0.12      128  |   -1.48 2902 |   +1.60  315 |   +5.10 1125 |  Wisconsin
1588  Zsombor Maronka           =  +0.12      120  |   +1.08  729 |   -0.96 2601 |  +10.99  623 |  St. John's (NY)
1589  Trap Johnson              =  +0.12      325  |   -0.53 2204 |   +0.65  967 |   -1.67 1727 |  VMI
1590  Charles Johnston          =  +0.12      363  |   +1.55  467 |   -1.43 2920 |   +5.32 1101 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Jase Butler               =  +0.12      475  |   +1.79  355 |   -1.67 3032 |   +0.66 1508 |  Colorado St.
1592  Luke Jack                 =  +0.11      164  |   -0.49 2177 |   +0.60 1008 |   -6.19 2143 |  Lipscomb
1593  Elijah Saunders           =  +0.11      177  |   +0.76  958 |   -0.65 2320 |   +3.37 1288 |  Providence
1594  Beckett Currie            =  +0.11      397  |   +0.42 1289 |   -0.30 1955 |   -3.89 1929 |  Lafayette
1595  Elijah Hulsewe            =  +0.11      111  |   +0.40 1303 |   -0.29 1943 |   +5.91 1040 |  UCF
1596  Quinn Costello            =  +0.11      307  |   +1.09  725 |   -0.98 2620 |   +6.64  976 |  Michigan
1597  Darius Bivins             =  +0.11      392  |   +0.49 1202 |   -0.38 2035 |   +6.04 1022 |  Saint Mary's (CA)
1598  Dwayne Aristode           =  +0.11      235  |   +1.13  694 |   -1.03 2653 |   +2.64 1347 |  Oregon
1599  Jack Whitbourn            =  +0.10      259  |   +0.52 1177 |   -0.42 2073 |   +5.21 1113 |  Fordham
1600  Chandler Jackson          =  +0.10      356  |   +1.13  695 |   -1.04 2660 |  -10.23 2515 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Jacoby Hill               =  +0.10      280  |   -0.41 2108 |   +0.51 1096 |   +4.58 1165 |  Kennesaw St.
1602  Joshua Obiora             =  +0.10      359  |   +0.76  962 |   -0.66 2345 |   -4.62 2002 |  Delaware St.
1603  Mikehi Williams           =  +0.09      231  |   +0.57 1130 |   -0.47 2133 |   -0.06 1577 |  Cornell
1604  Terron Garrett            =  +0.09      315  |   +0.29 1395 |   -0.20 1855 |   +4.25 1201 |  Valparaiso
1605  Brandon Ivery             =  +0.09      124  |   -0.43 2132 |   +0.52 1085 |   -1.63 1720 |  N.C. A&T
1606  Ashton Simmons            =  +0.09      122  |   +0.76  965 |   -0.67 2348 |   +2.92 1329 |  SFA
1607  Dillon Tingler            =  +0.09      206  |   -0.69 2330 |   +0.78  851 |   -2.13 1763 |  Drexel
1608  Cameron Elwer             =  +0.09      311  |   +0.94  825 |   -0.85 2512 |   +6.22 1009 |  Furman
1609  Ose Okojie                =  +0.09      179  |   -0.53 2206 |   +0.62  997 |   +1.73 1419 |  Howard
1610  Xavier Amos               =  +0.08      166  |   -0.46 2158 |   +0.55 1062 |   +4.11 1220 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Rashawn Tibby             =  +0.08      105  |   -0.05 1734 |   +0.13 1511 |   -4.93 2028 |  Central Conn. St.
1612  Max Garcia-Plata          =  +0.08      158  |   -0.05 1735 |   +0.13 1514 |  -12.16 2667 |  UIW
1613  Owen Mackay               =  +0.08      358  |   -0.01 1700 |   +0.09 1554 |   -6.59 2187 |  Utah Tech
1614  Linus Holmstrom           =  +0.07      301  |   +0.39 1318 |   -0.31 1963 |   -4.60 1998 |  Youngstown St.
1615  Peyton White              =  +0.07      267  |   +0.24 1449 |   -0.17 1826 |   +7.63  890 |  Nevada
1616  Tylon Chatman             =  +0.07      242  |   -0.93 2544 |   +1.00  669 |   -5.08 2042 |  UNC Asheville
1617  Jaen Chatman              =  +0.07      115  |   +0.52 1172 |   -0.45 2108 |   +6.59  985 |  Rhode Island
1618  Desmond Kent Jr.          =  +0.07      204  |   +0.58 1121 |   -0.51 2170 |   -7.10 2235 |  A&M-Corpus Christi
1619  Martin Minarovjech        =  +0.07      111  |   -0.16 1856 |   +0.23 1401 |   +1.27 1450 |  Lamar University
1620  Heri Bukinga              =  +0.07      146  |   -0.99 2589 |   +1.06  636 |   -8.48 2360 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Jasraj Gill               =  +0.06      363  |   +0.15 1529 |   -0.09 1734 |   -3.87 1925 |  Lafayette
1622  Jacob Zhu                 =  +0.06      236  |   +0.71 1002 |   -0.64 2316 |   -5.27 2062 |  Western Caro.
1623  Mitchell Taylor           =  +0.06      275  |   -0.48 2173 |   +0.55 1064 |   -7.41 2269 |  South Carolina St.
1624  Will Shaver               =  +0.06      293  |   -0.13 1827 |   +0.19 1438 |   -3.16 1857 |  Samford
1625  Tyrone Riley IV           =  +0.06      131  |   +1.55  469 |   -1.49 2939 |   +8.80  790 |  Oregon
1626  Colt Langdon              =  +0.06      149  |   +0.27 1411 |   -0.22 1869 |   +3.24 1299 |  Marshall
1627  Aliou Maiga               =  +0.06      122  |   +0.24 1447 |   -0.19 1841 |   +7.48  904 |  Arkansas St.
1628  Dylan James               =  +0.06      340  |   -1.39 2863 |   +1.44  399 |  +12.81  514 |  George Washington
1629  Dwayne Pierce             =  +0.06      352  |   +0.48 1215 |   -0.43 2082 |   -5.15 2051 |  Grambling
1630  Tan Yildizoglu            =  +0.05      326  |   -0.70 2341 |   +0.76  867 |   +3.44 1281 |  Siena


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Drae Vasser               =  +0.05      186  |   +0.42 1275 |   -0.37 2024 |   -2.79 1818 |  Eastern Ky.
1632  Parker Friedrichsen       =  +0.05      171  |   +0.24 1448 |   -0.19 1845 |   +2.92 1330 |  Washington
1633  Abou Magassa              =  +0.05      168  |   +0.85  887 |   -0.80 2461 |   -6.19 2142 |  UNC Asheville
1634  LaDricus Pittman          =  +0.05      339  |   +0.40 1304 |   -0.35 2005 |   -2.36 1790 |  Drexel
1635  Adrame Diongue            =  +0.05      143  |   -1.04 2630 |   +1.09  619 |   -5.35 2077 |  New Mexico St.
1636  Josiah Cunningham         =  +0.04      268  |   +0.86  877 |   -0.82 2480 |   +6.29 1005 |  Columbia
1637  Tate McCubbin             =  +0.04      262  |   +1.63  418 |   -1.59 2987 |   -4.08 1950 |  UNI
1638  Josh Irving               =  +0.04      192  |   -0.77 2395 |   +0.81  822 |  +14.59  415 |  Texas A&M
1639  Taye Moore                =  +0.04      205  |   -0.70 2335 |   +0.74  883 |   -7.60 2288 |  Western Ill.
1640  Mari Jordan               =  +0.03      335  |   -0.31 2000 |   +0.34 1272 |  -11.86 2646 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Jordan Ellerbee           =  +0.03      230  |   -0.39 2079 |   +0.42 1180 |   +5.76 1054 |  Butler
1642  Trent Middleton Jr.       =  +0.02      216  |   -0.01 1693 |   +0.03 1605 |   -5.39 2080 |  Louisiana
1643  Madison Durr              =  +0.02      314  |   -0.52 2195 |   +0.54 1071 |   -9.80 2478 |  Monmouth
1644  Ruey Ruey                 =  +0.02      301  |   +0.42 1286 |   -0.40 2055 |   -1.94 1744 |  Niagara
1645  Anthony Smith lll         =  +0.02      334  |   +2.51  141 |   -2.49 3210 |   -7.22 2253 |  Winthrop
1646  Tyler Behrend             =  +0.02      196  |   +0.15 1530 |   -0.14 1790 |   +8.50  814 |  Grand Canyon
1647  Aidan Rice                =  +0.01      284  |   +0.26 1422 |   -0.25 1895 |   -5.53 2091 |  UC Riverside
1648  Bryson Bahl               =  +0.01      123  |   +0.13 1553 |   -0.12 1767 |   +0.42 1534 |  Drake
1649  IJ Ezuma                  =  +0.01      113  |   -1.14 2709 |   +1.15  566 |  -10.98 2594 |  Bethune-Cookman
1650  Lazerek Houston           =  +0.01      423  |   +0.82  897 |   -0.81 2476 |   -4.99 2038 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Quentin Heady             =  +0.01      133  |   +1.34  576 |   -1.33 2862 |   -9.86 2485 |  Bethune-Cookman
1652  Aleix Sempere             =  +0.01      244  |   +0.26 1429 |   -0.25 1901 |   -8.86 2403 |  West Ga.
1653  Jackson Cooper            =  +0.00      361  |   +0.24 1451 |   -0.24 1884 |   -5.41 2082 |  Indiana St.
1654  Courtland Muldrew         =  +0.00      114  |   -0.30 1998 |   +0.30 1320 |  +10.08  691 |  Georgia Tech
1655  Jeremy Lorenz             =  +0.00      384  |   +0.57 1126 |   -0.57 2227 |   +2.34 1374 |  St. Thomas (MN)
1656  Carter Bjerke             =  -0.00      388  |   +0.33 1360 |   -0.33 1982 |   +2.81 1334 |  St. Thomas (MN)
1657  Dallas Washington         =  -0.00      208  |   -0.26 1964 |   +0.26 1372 |   -6.27 2154 |  UC Riverside
1658  Paul Jones III            =  -0.00      272  |   -0.38 2076 |   +0.38 1208 |   +4.92 1139 |  James Madison
1659  McCaden Adams             =  -0.00      353  |   +1.00  789 |   -1.00 2635 |   -5.90 2122 |  Long Beach St.
1660  Jaylen Alexander          =  -0.00      286  |   -1.04 2625 |   +1.04  652 |   +0.37 1537 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Ryan Hunt                 =  -0.00      139  |   +0.49 1205 |   -0.49 2151 |  +10.19  681 |  TCU
1662  Ethan Simmon              =  -0.00      229  |   -1.01 2598 |   +1.00  666 |   +4.89 1143 |  Stony Brook
1663  BJ Omot                   =  -0.01      180  |   -0.33 2015 |   +0.32 1298 |   -3.80 1913 |  CSUN
1664  Cooper Noard              =  -0.01      395  |   +0.81  909 |   -0.82 2484 |   -3.04 1843 |  Samford
1665  Tristan Hankins           =  -0.01      366  |   +0.54 1153 |   -0.55 2204 |   -3.86 1923 |  UT Arlington
1666  Ethan Croley              =  -0.01      293  |   +0.88  866 |   -0.90 2552 |   -3.70 1905 |  Jacksonville St.
1667  Paulius Narvilas          =  -0.01      289  |   +0.41 1299 |   -0.42 2080 |   -1.62 1717 |  VMI
1668  Benicio Leons             =  -0.02      235  |   +0.20 1491 |   -0.22 1873 |   -7.14 2242 |  Stonehill
1669  Jayden Harrington         =  -0.02      200  |   -0.91 2527 |   +0.89  761 |   -1.00 1657 |  Colgate
1670  AJ Rodriguez              =  -0.02      191  |   -0.75 2377 |   +0.73  894 |  -14.21 2807 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Cole McCormick            =  -0.02      268  |   +1.41  548 |   -1.43 2918 |   -3.74 1910 |  Central Ark.
1672  Danny Delgardo III        =  -0.02      322  |   +0.02 1670 |   -0.04 1690 |   -1.63 1719 |  N.C. A&T
1673  Ramel Bethea              =  -0.02      109  |   -0.73 2360 |   +0.70  912 |   -8.45 2358 |  The Citadel
1674  Alexander Daushvili       =  -0.03      270  |   -0.43 2127 |   +0.40 1193 |   -2.61 1809 |  VMI
1675  Eian Elmer                =  -0.03      235  |   -0.30 1996 |   +0.27 1362 |   +4.76 1148 |  Wisconsin
1676  Josiah Parker             =  -0.03      312  |   +1.04  761 |   -1.07 2693 |   +4.07 1223 |  Georgetown
1677  Shareef Jackson           =  -0.03      312  |   +0.22 1466 |   -0.25 1900 |   -4.02 1941 |  Lafayette
1678  Zack Davidson             =  -0.03      235  |   +0.00 1679 |   -0.03 1682 |   +4.13 1217 |  Hawaii
1679  Diing Maiwen              =  -0.03      186  |   -0.60 2263 |   +0.57 1039 |   -9.84 2483 |  FDU
1680  Justin Johnson            =  -0.03      293  |   -0.83 2460 |   +0.80  827 |  -10.51 2543 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Will James, Jr.           =  -0.03      313  |   -0.85 2476 |   +0.82  812 |   -3.07 1848 |  Toledo
1682  Tate Laczkowski           =  -0.04      305  |   -0.62 2272 |   +0.58 1034 |   -2.89 1830 |  Army West Point
1683  Jaeden Roberts            =  -0.04      274  |   +0.11 1571 |   -0.14 1801 |   -6.32 2158 |  Western Caro.
1684  Papa Amadou Kante         =  -0.04      245  |   +0.33 1357 |   -0.37 2026 |   -5.44 2083 |  Little Rock
1685  David Thomas              =  -0.04      414  |   +0.76  960 |   -0.80 2468 |   +0.18 1550 |  Georgia St.
1686  Kylan Howze               =  -0.05      246  |   -0.46 2151 |   +0.41 1186 |   +4.48 1179 |  Old Dominion
1687  Luca Soroa Schaller       =  -0.05      445  |   +0.25 1441 |   -0.30 1952 |   -9.62 2464 |  Bucknell
1688  Evan Mahaffey             =  -0.05      302  |   -0.26 1959 |   +0.21 1418 |   +6.78  960 |  Akron
1689  Lucas Toukam              =  -0.05      310  |   +0.29 1397 |   -0.34 1986 |  -10.95 2589 |  Northern Ariz.
1690  Jacob Beccles             =  -0.05      265  |   -1.05 2643 |   +1.00  665 |   +1.52 1432 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Eric Chatfield Jr         =  -0.05      190  |   +0.42 1284 |   -0.47 2127 |   -7.74 2304 |  Bryant
1692  Isaac Dye                 =  -0.05      298  |   +1.18  668 |   -1.23 2800 |   -2.26 1777 |  Abilene Christian
1693  Oliver Kullamäe           =  -0.06      186  |   +0.17 1516 |   -0.23 1876 |   +4.69 1154 |  San Jose St.
1694  Esyah Pippa-White         =  -0.06      111  |   +0.97  806 |   -1.03 2655 |   +2.95 1324 |  Houston Christian
1695  Jaren Curtis              =  -0.06      143  |   +0.63 1070 |   -0.69 2373 |  -10.54 2549 |  Wagner
1696  Kam Sanders               =  -0.06      460  |   +1.32  588 |   -1.38 2883 |   +1.31 1447 |  Air Force
1697  Liam Koelsch              =  -0.06      157  |   +0.64 1060 |   -0.70 2377 |   -3.91 1933 |  Northeastern
1698  Ty'Reek Coleman           =  -0.06      199  |   -0.13 1821 |   +0.07 1576 |  +11.44  598 |  Iowa
1699  Bryson Cokley             =  -0.06      298  |   +0.98  805 |   -1.04 2661 |   -4.29 1968 |  Elon
1700  Emondrek Erkins-Ford      =  -0.06      215  |   -0.19 1885 |   +0.13 1512 |   +1.22 1455 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Cole Crissman             =  -0.06      106  |   -0.64 2284 |   +0.58 1036 |   -3.02 1841 |  Ga. Southern
1702  Felipe Minzer             =  -0.06      283  |   -1.27 2795 |   +1.21  527 |   -7.22 2252 |  Austin Peay
1703  Trevor Roe                =  -0.07      409  |   -0.11 1803 |   +0.05 1592 |   -8.61 2373 |  Le Moyne
1704  Jayshayne Woodard         =  -0.07      145  |   +0.00 1686 |   -0.07 1716 |   -2.05 1755 |  East Carolina
1705  Jackson Crawford          =  -0.07      378  |   +0.66 1041 |   -0.73 2401 |   -2.95 1834 |  Charleston So.
1706  Ayuba Bryant Jr.          =  -0.07      359  |   -0.43 2125 |   +0.36 1246 |   -6.35 2160 |  North Florida
1707  RJ Smith                  =  -0.07      235  |   -1.15 2723 |   +1.09  620 |   +8.02  847 |  UC Santa Barbara
1708  Justin McBride            =  -0.07      114  |   +0.42 1283 |   -0.49 2146 |   +5.55 1078 |  Kentucky
1709  Isak Homelius             =  -0.07      217  |   +0.53 1162 |   -0.60 2266 |   -7.70 2298 |  Eastern Wash.
1710  JoJo Wallace              =  -0.07      219  |   +0.22 1476 |   -0.29 1935 |   -2.65 1811 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Malik Ferguson            =  -0.07      221  |   -0.50 2182 |   +0.43 1173 |  -18.11 2996 |  Southern U.
1712  Jean Lafleur              =  -0.07      110  |   -0.42 2120 |   +0.35 1259 |  -17.79 2987 |  ULM
1713  Ethan Taylor              =  -0.07      158  |   +0.61 1091 |   -0.68 2363 |  +10.66  645 |  Michigan St.
1714  Bradey Henige             =  -0.08      316  |   +0.87  872 |   -0.95 2592 |   -2.82 1822 |  Fresno St.
1715  Chad Moodie               =  -0.08      283  |   -0.25 1955 |   +0.18 1455 |   -0.84 1640 |  App State
1716  Liam McChesney            =  -0.08      243  |   +0.63 1068 |   -0.71 2387 |   -3.46 1882 |  Manhattan
1717  Alex Atkinson             =  -0.08      166  |   -1.62 2976 |   +1.54  350 |   +2.16 1386 |  Towson
1718  TK Lawson                 =  -0.08      114  |   -0.23 1926 |   +0.14 1494 |  -22.42 3121 |  Jackson St.
1719  Abdullah Ahmed            =  -0.08      214  |   -1.74 3027 |   +1.66  288 |   -1.70 1732 |  Massachusetts
1720  Thomas Batties II         =  -0.08      354  |   -0.82 2446 |   +0.74  885 |   -6.90 2215 |  Harvard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  KK Robinson               =  -0.08      133  |   -0.23 1927 |   +0.14 1498 |   -7.28 2258 |  New Mexico St.
1722  DANIEL.JAMES              =  -0.09      180  |   -0.65 2297 |   +0.56 1047 |   -4.67 2007 |  Central Conn. St.
1723  Peyton Smith              =  -0.09      284  |   -0.32 2008 |   +0.23 1404 |   +0.01 1568 |  Fairfield
1724  Robert Jennings           =  -0.09      153  |   -0.77 2399 |   +0.68  931 |   +5.22 1111 |  Maryland
1725  Sheridan Sharp            =  -0.09      272  |   -0.64 2282 |   +0.55 1061 |  -10.13 2509 |  Nicholls
1726  Caleb Jones               =  -0.09      448  |   +1.63  422 |   -1.72 3050 |   -4.46 1988 |  Queens (NC)
1727  Keshawn Fisher            =  -0.10      389  |   +1.88  320 |   -1.98 3125 |   -8.73 2390 |  Winthrop
1728  Kyle Waltz                =  -0.10      224  |   +0.02 1664 |   -0.12 1771 |   +3.68 1254 |  Miami (OH)
1729  Gasper Skorjanc           =  -0.10      247  |   -1.80 3046 |   +1.70  268 |   -8.87 2404 |  East Texas A&M
1730  Sawyer Dotson             =  -0.10      192  |   -0.03 1714 |   -0.07 1713 |   -7.73 2303 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Takai Simpkins            =  -0.10      383  |   +1.71  389 |   -1.81 3076 |   -7.44 2272 |  Lipscomb
1732  Donavin Young             =  -0.10      125  |   -0.25 1947 |   +0.15 1487 |   +1.95 1405 |  Stanford
1733  Jayden Williams           =  -0.10      135  |   +0.22 1468 |   -0.33 1973 |  -19.79 3057 |  Jackson St.
1734  Keyshawn Mitchell         =  -0.10      365  |   -0.33 2014 |   +0.22 1409 |   -2.32 1785 |  Iona
1735  Jacob Hogarth             =  -0.11      180  |   -0.03 1712 |   -0.08 1722 |   +4.10 1221 |  James Madison
1736  JR Jacobs                 =  -0.11      395  |   -0.41 2099 |   +0.30 1328 |  -10.53 2545 |  FDU
1737  Sammie Yeanay             =  -0.11      295  |   -0.39 2086 |   +0.29 1342 |   +7.41  909 |  California
1738  Wei Lin                   =  -0.11      214  |   -0.25 1944 |   +0.14 1502 |   +3.40 1285 |  Oregon
1739  Kenyon DeMuynck           =  -0.11      264  |   +0.30 1389 |   -0.41 2067 |  -10.27 2520 |  Idaho St.
1740  Ryan Kalambay             =  -0.11      168  |   -1.50 2921 |   +1.40  426 |   +5.20 1117 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Angelo Ciaravino          =  -0.11      386  |   +0.35 1345 |   -0.46 2114 |   -0.82 1639 |  Northwestern
1742  Seth Joba                 =  -0.11      238  |   +1.51  489 |   -1.62 3007 |   -3.43 1878 |  Idaho
1743  Bryce Quinet              =  -0.11      436  |   +0.35 1346 |   -0.46 2121 |   -1.62 1718 |  Evansville
1744  Semetri (TT) Carr         =  -0.11      286  |   +0.04 1648 |   -0.16 1811 |   +6.78  962 |  California
1745  A'lahn Sumler             =  -0.11      374  |   +0.27 1415 |   -0.39 2038 |  +10.05  696 |  Pittsburgh
1746  Samuel Nosakhare          =  -0.12      297  |   +0.15 1540 |   -0.27 1914 |  -13.06 2722 |  Gardner-Webb
1747  Trevor Polite             =  -0.13      147  |   +1.59  443 |   -1.72 3048 |   -2.20 1768 |  NIU
1748  Howie Keene               =  -0.13      215  |   -0.28 1977 |   +0.15 1484 |   -2.08 1758 |  Montana St.
1749  Vernon Collins Jr.        =  -0.13      144  |   -1.20 2756 |   +1.07  629 |   -6.96 2224 |  UNC Greensboro
1750  Colby Duggan              =  -0.13      268  |   -0.71 2350 |   +0.58 1031 |   +8.95  779 |  Boston College


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Kamari Jones              =  -0.13      163  |   -0.34 2033 |   +0.21 1419 |  -14.04 2791 |  LIU
1752  Myles Walker              =  -0.13      138  |   -0.52 2194 |   +0.38 1212 |   +3.45 1280 |  Nevada
1753  Chris Uwayo Jr            =  -0.13      190  |   -0.98 2577 |   +0.84  792 |   -2.53 1802 |  UTRGV
1754  Jackson Holcombe          =  -0.13      388  |   -0.28 1974 |   +0.14 1492 |   +1.48 1435 |  Utah
1755  Nes Emeneke               =  -0.13      182  |   -0.19 1890 |   +0.06 1580 |   +3.22 1302 |  UC Irvine
1756  Justin Bolis              =  -0.14      291  |   +0.30 1388 |   -0.44 2095 |   -8.60 2372 |  Omaha
1757  Sean Jones                =  -0.14      443  |   +0.24 1450 |   -0.38 2033 |   -3.50 1886 |  Toledo
1758  Victor Valdes             =  -0.14      349  |   -0.29 1987 |   +0.15 1491 |   +0.22 1544 |  Georgia Tech
1759  Spencer Ahrens            =  -0.14      445  |   +1.35  574 |   -1.49 2943 |   +5.70 1063 |  Boise St.
1760  Isaiah Watts              =  -0.14      290  |   +0.06 1618 |   -0.21 1861 |   -7.28 2259 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Aaron Ekwere              =  -0.14      399  |   -0.55 2225 |   +0.41 1188 |   -9.30 2436 |  The Citadel
1762  Krystian Lewis            =  -0.14      494  |   +0.41 1290 |   -0.56 2209 |   +1.15 1461 |  Tulane
1763  Alexander Leeth           =  -0.15      189  |   -0.51 2187 |   +0.36 1245 |   +0.31 1541 |  Rice
1764  CJ Geathers               =  -0.15      187  |   +1.81  348 |   -1.96 3123 |   +6.02 1026 |  Arkansas St.
1765  Tyler McKinley            =  -0.15      158  |   -0.30 1997 |   +0.15 1482 |   +5.67 1068 |  Charlotte
1766  Jaidyn Coon               =  -0.15      131  |   -0.26 1958 |   +0.11 1534 |  +12.50  533 |  Iowa
1767  Samuel Mbingazo           =  -0.15      133  |   -0.07 1756 |   -0.08 1728 |  -12.75 2695 |  Jacksonville
1768  Victor Yimga Moukouri     =  -0.15      154  |   +0.37 1328 |   -0.52 2184 |   -3.08 1849 |  Abilene Christian
1769  Joshua Osayanrhion        =  -0.15      177  |   -0.24 1936 |   +0.08 1557 |   -4.39 1979 |  Queens (NC)
1770  Sash Gavalyugov           =  -0.16      229  |   +0.50 1196 |   -0.65 2325 |   +4.27 1199 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Eoin Dillon               =  -0.16      260  |   -1.27 2796 |   +1.11  595 |   -1.67 1729 |  Belmont
1772  Jack Payne                =  -0.16      345  |   -0.00 1687 |   -0.16 1816 |   -6.16 2138 |  Long Beach St.
1773  Caleb McAbee              =  -0.16      130  |   -0.39 2083 |   +0.23 1403 |   -6.60 2188 |  Campbell
1774  Sam Walters               =  -0.16      223  |   +0.44 1256 |   -0.60 2268 |   -4.97 2031 |  Troy
1775  Marcus Whitlock           =  -0.17      245  |   +0.78  944 |   -0.94 2586 |   -2.32 1787 |  Middle Tenn.
1776  Danny Carbuccia           =  -0.17      353  |   -1.30 2811 |   +1.13  589 |   +0.51 1524 |  Massachusetts
1777  Declan Wucherpfennig      =  -0.17      357  |   -1.67 2997 |   +1.50  371 |   +2.44 1369 |  Fairfield
1778  Jaylen Curry              =  -0.17      319  |   -0.15 1846 |   -0.02 1668 |   +6.90  951 |  Virginia Tech
1779  Jordan Stiemke            =  -0.17      379  |   +0.47 1222 |   -0.64 2317 |   -4.10 1954 |  Jacksonville St.
1780  Dellquan Warren           =  -0.17      301  |   +0.13 1559 |   -0.30 1953 |   +4.58 1163 |  McNeese


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  MJ Russell                =  -0.18      281  |   +0.05 1629 |   -0.23 1878 |   +0.05 1563 |  SFA
1782  Youssouf Traore           =  -0.18      205  |   +1.03  769 |   -1.20 2783 |   +4.93 1138 |  UTEP
1783  Cal Liston                =  -0.18      121  |   +0.14 1547 |   -0.32 1967 |   -2.53 1803 |  VMI
1784  Amir Lindsey              =  -0.18      351  |   -0.25 1951 |   +0.07 1570 |   +5.91 1039 |  Fordham
1785  Ethan Potter              =  -0.18      360  |   +0.11 1570 |   -0.29 1941 |   -7.62 2290 |  Utah Tech
1786  Dimitrije Pavlovic        =  -0.18      115  |   -0.32 2006 |   +0.14 1503 |   -5.22 2059 |  Bradley
1787  Lincoln Goodwin           =  -0.18      377  |   +1.62  425 |   -1.80 3075 |   +3.40 1286 |  Kansas City
1788  Charlie Dimmock           =  -0.18      118  |   -0.09 1780 |   -0.09 1736 |   -5.99 2125 |  Denver
1789  Mohamed Sankhe            =  -0.18      181  |   -0.94 2550 |   +0.76  866 |   -6.18 2140 |  Washington St.
1790  Mynor Strong              =  -0.19      446  |   -0.04 1724 |   -0.15 1803 |   -3.33 1870 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Jake Davis                =  -0.19      169  |   -1.06 2650 |   +0.87  770 |   -7.77 2306 |  Cal Poly
1792  Ryder Bradley             =  -0.19      384  |   +0.65 1053 |   -0.84 2500 |  -14.15 2801 |  Oakland
1793  Ousmane Ndour             =  -0.19      216  |   -0.33 2019 |   +0.13 1507 |   +0.03 1565 |  North Texas
1794  Jotham Nweke              =  -0.19      146  |   +0.06 1617 |   -0.26 1905 |   +3.50 1273 |  Old Dominion
1795  Pape N'Diaye              =  -0.19      134  |   -0.98 2582 |   +0.79  835 |   -2.40 1794 |  Kansas St.
1796  Bailey Nunn               =  -0.20      238  |   -0.32 2005 |   +0.12 1520 |   +1.25 1453 |  Cal St. Fullerton
1797  TJ Power                  =  -0.20      465  |   -0.20 1899 |   -0.00 1645 |   -0.24 1594 |  Penn
1798  Landon Williams           =  -0.21      266  |   +0.05 1628 |   -0.26 1911 |   -2.04 1754 |  Dartmouth
1799  Luke Gray                 =  -0.21      304  |   -0.04 1721 |   -0.17 1825 |   -6.05 2129 |  Oral Roberts
1800  Cam Thrower               =  -0.21      180  |   -0.25 1945 |   +0.04 1601 |   -4.97 2033 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Ronnie Harrison           =  -0.21      345  |   -0.10 1789 |   -0.12 1768 |   -4.58 1996 |  Washington St.
1802  Ali Assran                =  -0.21      179  |   -0.52 2197 |   +0.31 1317 |   -8.10 2337 |  Cal Poly
1803  Mikah Ballew              =  -0.22      301  |   +0.22 1471 |   -0.44 2094 |   -1.56 1714 |  CSUN
1804  Alessio Calamita          =  -0.22      213  |   +0.05 1639 |   -0.26 1910 |   -6.04 2128 |  Indiana St.
1805  Ethan Lin                 =  -0.22      223  |   +1.09  724 |   -1.31 2847 |   -0.56 1620 |  Penn
1806  Markus Maxwell-Grimes     =  -0.22      117  |   +0.43 1264 |   -0.65 2327 |  -10.65 2562 |  Mercyhurst
1807  DJ Sandi                  =  -0.22      159  |   -0.90 2525 |   +0.68  927 |   -3.01 1839 |  American
1808  Brycen Blaine             =  -0.22      413  |   -0.91 2535 |   +0.69  921 |   -1.53 1712 |  East Carolina
1809  Sami Pissis               =  -0.22      259  |   +0.53 1155 |   -0.76 2429 |   -6.39 2167 |  Alabama A&M
1810  Chace Watley              =  -0.22      409  |   +0.50 1193 |   -0.72 2392 |   -5.41 2081 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Tai Turnage               =  -0.22      278  |   +0.36 1340 |   -0.58 2244 |   -7.56 2285 |  Quinnipiac
1812  Josh Townley-Thomas       =  -0.22      221  |   +0.19 1506 |   -0.41 2071 |   -3.10 1854 |  South Dakota
1813  Bowyn Beatty              =  -0.23      145  |   +0.81  907 |   -1.04 2663 |   -7.90 2321 |  La Salle
1814  Lucas Lueth               =  -0.23      378  |   +0.26 1433 |   -0.49 2147 |   -0.17 1587 |  Penn
1815  Jefferson McLamb          =  -0.23      236  |   -0.47 2166 |   +0.24 1388 |   -4.42 1983 |  Charleston So.
1816  Jalen Haynes              =  -0.23      198  |   +0.42 1279 |   -0.66 2334 |   +4.73 1150 |  Dayton
1817  Cam'Ron Fletcher          =  -0.23      272  |   -0.35 2043 |   +0.12 1522 |  +10.99  621 |  High Point
1818  Nehemiah Lawrence         =  -0.23      107  |   -0.89 2510 |   +0.66  950 |  -12.75 2694 |  Hampton
1819  Makuei Riek               =  -0.23      344  |   -0.83 2458 |   +0.60 1012 |   -0.90 1646 |  Evansville
1820  Nate Malosa               =  -0.23      303  |   -1.51 2922 |   +1.28  490 |  -12.99 2716 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Myles Mayfield            =  -0.24      387  |   -0.24 1938 |   +0.00 1638 |   -7.54 2281 |  UNC Asheville
1822  Filip Borovicanin         =  -0.24      403  |   -0.79 2422 |   +0.56 1052 |   +5.36 1097 |  Xavier
1823  Jeremiah Jenkins          =  -0.24      410  |   -0.38 2071 |   +0.14 1495 |   +0.08 1560 |  Brown
1824  Mathieu Grujicic          =  -0.24      364  |   +0.07 1606 |   -0.31 1964 |   -6.75 2202 |  Radford
1825  Douglas Langford          =  -0.24      231  |   -0.11 1800 |   -0.14 1786 |   +4.29 1196 |  Columbia
1826  Daniel Rouzan             =  -0.24      138  |   +0.66 1042 |   -0.91 2564 |  -14.10 2794 |  Bethune-Cookman
1827  Spence Wewe               =  -0.25      138  |   -0.09 1776 |   -0.16 1813 |  -10.24 2516 |  Hofstra
1828  Michelangelo Oberti       =  -0.25      309  |   +1.26  619 |   -1.51 2952 |   +2.62 1350 |  Boston U.
1829  Mikhail Dulkay            =  -0.25      215  |   -1.41 2872 |   +1.15  564 |   -7.12 2238 |  Louisiana
1830  Kedrick Curtis            =  -0.26      386  |   +1.00  787 |   -1.25 2814 |   -5.84 2119 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Noah Treadwell            =  -0.26      304  |   -0.84 2472 |   +0.58 1029 |   -8.82 2395 |  South Carolina St.
1832  Trey Beamer               =  -0.26      365  |   -0.28 1981 |   +0.02 1613 |   +0.65 1509 |  FIU
1833  Trevor Manhertz           =  -0.26      162  |   +0.52 1167 |   -0.79 2453 |  +12.92  504 |  Indiana
1834  Chase Cormier             =  -0.27      260  |   -0.48 2172 |   +0.22 1415 |   -9.42 2446 |  The Citadel
1835  Kaleb Popotte             =  -0.27      158  |   -0.83 2456 |   +0.56 1049 |  -15.17 2865 |  Chicago St.
1836  KaiMani Murdock           =  -0.27      201  |   -1.59 2961 |   +1.32  468 |   -7.13 2241 |  Lafayette
1837  Hassan Washington         =  -0.27      198  |   -0.46 2150 |   +0.19 1442 |   -4.80 2014 |  Grambling
1838  Jay Tyler                 =  -0.27      225  |   -0.04 1722 |   -0.23 1881 |   +0.54 1522 |  Louisiana Tech
1839  Dalton Scantlebury        =  -0.27      159  |   -0.25 1948 |   -0.02 1672 |   -1.06 1663 |  Penn
1840  Josh Lowe                 =  -0.28      266  |   +0.55 1142 |   -0.82 2489 |   -7.35 2265 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Jacobe Whitted            =  -0.28      201  |   +0.46 1237 |   -0.73 2407 |   -6.46 2174 |  North Ala.
1842  Jalen Langsy              =  -0.28      370  |   +0.48 1219 |   -0.76 2428 |   -3.61 1895 |  South Alabama
1843  Jalen Lyn                 =  -0.28      296  |   +0.96  810 |   -1.24 2811 |   -5.83 2118 |  Little Rock
1844  Collin O'Connor           =  -0.28      123  |   -0.15 1844 |   -0.13 1780 |   +1.70 1420 |  Stony Brook
1845  Alessandro Perotti        =  -0.28      208  |   -0.79 2420 |   +0.51 1097 |   -8.67 2384 |  USC Upstate
1846  Kingston McKoy            =  -0.28      345  |   -0.90 2513 |   +0.62  998 |   -1.98 1748 |  Colgate
1847  Tianhao (Howie) Wu        =  -0.29      159  |   -0.72 2355 |   +0.43 1169 |  -21.88 3111 |  Mississippi Val.
1848  Tyler Lundblade           =  -0.29      240  |   -0.77 2403 |   +0.48 1124 |   +7.33  920 |  Tennessee
1849  Timo George               =  -0.29      277  |   -0.37 2059 |   +0.08 1567 |   -5.67 2107 |  Portland
1850  Fallou Diagne             =  -0.29      119  |   -0.07 1755 |   -0.22 1875 |   -8.30 2346 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Ogbe Uagboe               =  -0.29      197  |   -0.72 2356 |   +0.43 1171 |  -11.08 2598 |  Cleveland St.
1852  Elijah Brooks             =  -0.29      224  |   -0.43 2126 |   +0.13 1508 |   -1.89 1737 |  FGCU
1853  Carson Johnson            =  -0.30      490  |   +0.15 1531 |   -0.45 2109 |   -4.45 1986 |  Denver
1854  Marcus Adams Jr.          =  -0.30      153  |   -1.68 3000 |   +1.38  435 |   -0.20 1591 |  Hawaii
1855  RChaun King               =  -0.30      207  |   +0.77  950 |   -1.07 2695 |  -19.56 3045 |  Southern U.
1856  Khalon Hudson             =  -0.30      153  |   -0.12 1811 |   -0.18 1836 |   -7.71 2299 |  Presbyterian
1857  Ilia Ermakov              =  -0.31      387  |   +0.21 1480 |   -0.52 2176 |   +6.76  963 |  St. Bonaventure
1858  Alon Michaeli             =  -0.31      155  |   -0.86 2484 |   +0.55 1058 |   +3.55 1265 |  Saint Louis
1859  Samuel Obenjo             =  -0.31      287  |   -0.42 2111 |   +0.11 1535 |  -10.92 2586 |  Robert Morris
1860  Jordan Pyke               =  -0.31      337  |   +0.45 1241 |   -0.76 2433 |   +6.66  972 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Demetrius Lilley          =  -0.31      311  |   +0.05 1627 |   -0.37 2022 |   -2.79 1819 |  Binghamton
1862  Sentinel Moore            =  -0.31      260  |   -0.33 2020 |   +0.02 1621 |   -5.56 2095 |  Campbell
1863  Assane Diop               =  -0.32      388  |   +0.59 1109 |   -0.91 2563 |   +2.40 1372 |  Kansas City
1864  Dean Shepherd             =  -0.32      156  |   -0.33 2017 |   +0.01 1630 |   -2.81 1820 |  Delaware St.
1865  Rodrigo Farias            =  -0.32      128  |   -0.27 1969 |   -0.05 1699 |   -6.92 2218 |  West Florida
1866  Preston Vandermyde        =  -0.32      170  |   +0.43 1272 |   -0.75 2420 |  -10.54 2547 |  Utah Tech
1867  Tanner Hayhurst           =  -0.33      285  |   -1.14 2710 |   +0.81  818 |   +0.84 1493 |  Western Mich.
1868  Derek Goodman             =  -0.33      399  |   +0.57 1129 |   -0.90 2556 |   -8.23 2341 |  Mercer
1869  Izaiah Pasha              =  -0.33      246  |   -0.31 2004 |   -0.02 1663 |   +4.05 1228 |  Duquesne
1870  Almar Atlason             =  -0.33      307  |   +0.71 1001 |   -1.04 2664 |   +3.72 1248 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Patrick Tivnan Jr.        =  -0.33      188  |   +0.03 1657 |   -0.37 2021 |   +2.00 1399 |  Dartmouth
1872  Grant Stubblefield        =  -0.34      301  |   -0.68 2321 |   +0.34 1266 |   -8.22 2340 |  Omaha
1873  Kelvin Amoako             =  -0.34      266  |   -0.06 1751 |   -0.27 1923 |   -6.12 2134 |  Youngstown St.
1874  Carter Evanson            =  -0.34      338  |   +0.00 1680 |   -0.34 1987 |   -4.88 2024 |  North Dakota
1875  Marshal Destremau         =  -0.34      115  |   -0.69 2326 |   +0.35 1263 |  -11.48 2619 |  West Ga.
1876  Dan Mukuna                =  -0.34      305  |   -0.10 1788 |   -0.24 1887 |   -6.83 2211 |  A&M-Corpus Christi
1877  Aaron Rowe                =  -0.34      108  |   +0.31 1385 |   -0.65 2322 |   +2.60 1353 |  Missouri
1878  Peteris Pinnis            =  -0.34      156  |   +0.43 1273 |   -0.77 2443 |   +9.06  770 |  Oregon St.
1879  Khani Rooths              =  -0.34      284  |   -0.96 2567 |   +0.62  996 |   +5.51 1084 |  Oklahoma
1880  Evan Ramsey               =  -0.34      233  |   -0.07 1760 |   -0.27 1920 |   -5.33 2072 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Kayden Allen              =  -0.35      172  |   +0.06 1622 |   -0.41 2065 |   -0.55 1618 |  Georgia Tech
1882  Landon Clark              =  -0.35      319  |   +0.19 1505 |   -0.54 2194 |   -2.11 1761 |  Princeton
1883  Jaden Winston             =  -0.35      201  |   -0.45 2141 |   +0.10 1541 |   +3.55 1267 |  Pacific
1884  Victor Payne              =  -0.35      207  |   +0.10 1580 |   -0.45 2106 |   -6.82 2210 |  Central Conn. St.
1885  Eric Acker                =  -0.35      445  |   -0.36 2050 |   +0.01 1633 |   -4.42 1984 |  Northern Ky.
1886  Treyvon Maddox            =  -0.35      150  |   -0.44 2139 |   +0.09 1552 |   +3.88 1242 |  UNCW
1887  HARRY.BEAUCHAMP           =  -0.35      111  |   -0.41 2102 |   +0.06 1584 |   -8.07 2336 |  Central Ark.
1888  Roberts Blums             =  -0.35      188  |   +0.04 1653 |   -0.39 2040 |   -0.95 1651 |  Penn St.
1889  Rickey Bradley            =  -0.35      343  |   -0.35 2039 |   -0.00 1644 |   -2.73 1813 |  VMI
1890  Alex Doyle                =  -0.35      295  |   +1.06  748 |   -1.41 2906 |  -11.28 2607 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Bassala Bagayoko          =  -0.35      108  |   -0.51 2193 |   +0.16 1473 |  +13.35  482 |  Texas Tech
1892  Christian Gibson          =  -0.36      351  |   +1.62  426 |   -1.98 3124 |   -7.41 2270 |  Utah Tech
1893  Kareem Thomas             =  -0.36      133  |   -1.68 3004 |   +1.33  466 |   +7.24  928 |  Seton Hall
1894  Ryan Burbach              =  -0.36      186  |   -0.57 2238 |   +0.21 1420 |   -1.40 1698 |  Cornell
1895  Lucas Sekasi              =  -0.36      425  |   -0.47 2167 |   +0.11 1529 |   -7.89 2319 |  Quinnipiac
1896  Gavin Lowe                =  -0.37      361  |   +0.19 1500 |   -0.56 2214 |  -12.37 2674 |  Weber St.
1897  B.B. Knight               =  -0.37      138  |   -1.24 2782 |   +0.87  768 |   -5.78 2115 |  UTRGV
1898  Zach Howell               =  -0.37      312  |   +0.61 1094 |   -0.97 2611 |   -0.40 1602 |  Bowling Green
1899  Steele Venters            =  -0.37      300  |   +0.89  865 |   -1.26 2817 |   +2.69 1341 |  Washington
1900  Jaylen Washington         =  -0.37      310  |   -0.82 2450 |   +0.45 1152 |   +1.17 1460 |  Western Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Marcis Ponder             =  -0.37      295  |   -0.31 2003 |   -0.06 1707 |   +7.02  944 |  Florida St.
1902  Greg Jones                =  -0.37      240  |   +0.52 1171 |   -0.90 2549 |   -2.74 1814 |  American
1903  Sebastian Akins           =  -0.37      233  |   -0.45 2142 |   +0.08 1566 |   -4.47 1989 |  Washington St.
1904  Christian Green           =  -0.38      244  |   -0.90 2523 |   +0.53 1073 |   -1.01 1659 |  SFA
1905  Filip Brankovic           =  -0.38      149  |   -0.81 2437 |   +0.43 1165 |   +8.60  808 |  High Point
1906  Lee Dort                  =  -0.38      164  |   -0.64 2286 |   +0.26 1370 |   +3.36 1290 |  California
1907  Cheick Sylla              =  -0.38      111  |   -0.26 1961 |   -0.12 1770 |   -2.89 1832 |  Massachusetts
1908  Trashaun Combs-Pierce     =  -0.38      137  |   -0.65 2292 |   +0.27 1365 |   -2.63 1810 |  Louisiana Tech
1909  David Bolden              =  -0.38      481  |   -0.89 2507 |   +0.51 1098 |   -9.72 2469 |  NJIT
1910  Colin Hardrick            =  -0.38      246  |   +0.78  936 |   -1.17 2759 |   -1.39 1696 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Colton Watson             =  -0.38      128  |   -1.16 2727 |   +0.78  855 |   -6.92 2219 |  Lehigh
1912  Jaxon Richardson          =  -0.38      176  |   +0.22 1467 |   -0.61 2277 |   +0.24 1543 |  Alabama
1913  Jackson Kiss              =  -0.38      188  |   -0.87 2491 |   +0.49 1120 |   -2.32 1786 |  UNLV
1914  Abdou Toure               =  -0.38      180  |   +0.13 1552 |   -0.52 2175 |  +10.79  635 |  Arkansas
1915  Amari McCottry            =  -0.38      374  |   -0.87 2490 |   +0.48 1122 |   +5.34 1099 |  Saint Louis
1916  Hassan Koureissi          =  -0.39      222  |   -1.18 2739 |   +0.79  832 |   +3.08 1313 |  Fordham
1917  Anderson Diaz             =  -0.39      210  |   -0.41 2110 |   +0.03 1609 |   +0.59 1518 |  Alabama
1918  Amire Robinson            =  -0.39      106  |   -0.21 1911 |   -0.17 1829 |   -8.61 2376 |  Oral Roberts
1919  Seven Spurlock            =  -0.39      161  |   +0.34 1349 |   -0.73 2399 |   -0.62 1625 |  Oregon
1920  Krisnan-Cole Ioane        =  -0.39      271  |   -0.59 2254 |   +0.20 1428 |  -13.85 2772 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Owen Kelly                =  -0.39      344  |   -0.28 1976 |   -0.11 1756 |   -5.49 2085 |  Lafayette
1922  Hudson Franz              =  -0.39      397  |   -0.57 2236 |   +0.17 1456 |   -7.16 2245 |  Maine
1923  Brannon Martinsen         =  -0.39      138  |   -1.35 2841 |   +0.96  696 |   +1.10 1468 |  San Diego
1924  Hamoudy Mashhour          =  -0.39      192  |   +0.41 1298 |   -0.80 2463 |  -15.56 2881 |  Oakland
1925  RJ.YOUNG                  =  -0.39      135  |   -1.14 2707 |   +0.74  881 |   -5.66 2106 |  Central Ark.
1926  Ben Tweedy                =  -0.40      259  |   -0.07 1754 |   -0.33 1976 |   -4.37 1975 |  Manhattan
1927  Gabe Cupps                =  -0.40      299  |   -0.09 1779 |   -0.30 1956 |   +2.12 1389 |  UIC
1928  Yoda Oke                  =  -0.40      277  |   +1.00  786 |   -1.40 2897 |   -5.16 2052 |  Sam Houston
1929  Dennis Johnson III        =  -0.40      306  |   +0.72  991 |   -1.11 2719 |   -4.25 1963 |  Portland St.
1930  Dontae Russo-Nance        =  -0.41      229  |   -1.10 2681 |   +0.69  919 |   +5.31 1103 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Abdoulaye Fall            =  -0.41      186  |   -1.36 2845 |   +0.95  700 |   -7.28 2257 |  UAlbany
1932  Mujahiid Burton           =  -0.41      107  |   +0.17 1517 |   -0.58 2239 |   -6.35 2161 |  N.C. A&T
1933  Tyler Nelson              =  -0.41      283  |   +1.21  650 |   -1.62 3005 |   +5.60 1072 |  UNCW
1934  Josh Harris               =  -0.41      344  |   +0.45 1240 |   -0.86 2518 |   -2.83 1824 |  Fla. Atlantic
1935  Amael L'Etang             =  -0.41      354  |   -0.99 2587 |   +0.58 1033 |   +3.79 1246 |  Dayton
1936  Alex Constanza            =  -0.41      213  |   +0.65 1051 |   -1.06 2688 |   +3.14 1308 |  Pepperdine
1937  Aaron Gutman              =  -0.41      293  |   -0.60 2262 |   +0.19 1441 |   -3.09 1851 |  Evansville
1938  Josh Omojafo              =  -0.41      321  |   +0.91  846 |   -1.32 2855 |   +3.50 1274 |  South Fla.
1939  Japhet Moupadele          =  -0.41      212  |   -0.68 2322 |   +0.27 1366 |   -6.67 2196 |  Youngstown St.
1940  Mason Blazer              =  -0.42      207  |   +0.02 1663 |   -0.44 2100 |   +0.16 1554 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Timeo Pons                =  -0.42      270  |   +0.81  911 |   -1.23 2795 |   -4.03 1944 |  Abilene Christian
1942  RJ Nance                  =  -0.42      285  |   -0.85 2475 |   +0.43 1170 |   -4.50 1992 |  Portland
1943  Trey Campbell             =  -0.42      490  |   -0.12 1816 |   -0.30 1950 |   +0.97 1480 |  Utah
1944  Chiante Tramble           =  -0.42      128  |   +0.76  964 |   -1.18 2771 |   -8.34 2350 |  Northern Colo.
1945  Brock Felder              =  -0.43      120  |   +1.12  701 |   -1.55 2971 |  -11.56 2622 |  Weber St.
1946  Will Davies               =  -0.43      419  |   +1.35  572 |   -1.78 3067 |   -1.45 1701 |  Vermont
1947  Jaden Johnson             =  -0.43      304  |   +1.07  738 |   -1.50 2948 |   -5.70 2111 |  La Salle
1948  Levi Ball                 =  -0.43      209  |   -0.81 2431 |   +0.38 1216 |   +4.03 1229 |  Kennesaw St.
1949  Trey Patterson            =  -0.43      237  |   -0.07 1753 |   -0.37 2023 |   -6.91 2216 |  Saint Peter's
1950  Trey Miller               =  -0.43      262  |   -0.75 2379 |   +0.32 1302 |  -15.52 2879 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Dezdrick Lindsay          =  -0.43      191  |   +0.72  988 |   -1.15 2742 |   -2.16 1766 |  Kansas St.
1952  Kota Suttle Jr.           =  -0.44      128  |   -0.43 2134 |   -0.00 1647 |   -4.35 1974 |  UNLV
1953  Jayden Cooper             =  -0.44      274  |   -0.87 2493 |   +0.43 1166 |   -0.85 1641 |  ETSU
1954  Turk Brown                =  -0.44      309  |   +0.78  941 |   -1.22 2792 |   -0.68 1629 |  FGCU
1955  Latief Lorenzano-White    =  -0.44      362  |   -0.04 1719 |   -0.40 2062 |   -2.07 1757 |  Drexel
1956  Carson Vis                =  -0.45      399  |   -0.16 1852 |   -0.29 1938 |   -6.14 2136 |  UNI
1957  KC Ugwuakazi              =  -0.45      282  |   -1.30 2817 |   +0.85  783 |  -10.35 2528 |  Robert Morris
1958  Ryan Lafferty             =  -0.45      163  |   -0.80 2427 |   +0.35 1260 |   -5.33 2073 |  Idaho
1959  Akir Souare               =  -0.45      145  |   -0.50 2183 |   +0.04 1593 |   +6.40  994 |  Pittsburgh
1960  KC Ibekwe                 =  -0.45      207  |   -1.44 2884 |   +0.98  683 |   -4.83 2017 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Melian Martinez           =  -0.46      165  |   -0.46 2152 |   +0.00 1637 |  -14.98 2854 |  Bethune-Cookman
1962  Quincy Wadley             =  -0.46      134  |   +1.12  708 |   -1.58 2983 |   +4.49 1178 |  Oklahoma
1963  Arterio Morris            =  -0.46      210  |   -0.56 2233 |   +0.10 1543 |   -0.97 1654 |  Tennessee St.
1964  Jack Graham               =  -0.46      363  |   -1.01 2605 |   +0.55 1057 |   -6.62 2194 |  Marist
1965  Baboucarr Njie            =  -0.47      179  |   +0.16 1524 |   -0.62 2292 |   -0.47 1608 |  Temple
1966  Max Iversen               =  -0.47      450  |   +1.21  648 |   -1.68 3034 |   -6.21 2149 |  North Dakota St.
1967  Alex Dupre                =  -0.47      154  |   +0.00 1685 |   -0.47 2129 |   -2.71 1812 |  Utah Tech
1968  Josh Jones                =  -0.47      252  |   -0.68 2319 |   +0.21 1421 |   -5.20 2055 |  North Dakota
1969  MJ Williams               =  -0.47      390  |   +0.82  899 |   -1.29 2840 |   -1.63 1721 |  Longwood
1970  Jamar Livingston          =  -0.47      136  |   -1.45 2894 |   +0.98  684 |   -6.79 2207 |  Youngstown St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Dylan Sanders             =  -0.47      226  |   -0.20 1896 |   -0.27 1927 |  -12.47 2681 |  Southern Utah
1972  Jyi Dawkins               =  -0.47      171  |   -0.19 1878 |   -0.29 1936 |   -7.15 2244 |  Wofford
1973  Emanuel Richards          =  -0.47      266  |   -0.97 2574 |   +0.50 1109 |   -0.01 1573 |  Eastern Mich.
1974  Jaylin Craine             =  -0.48      144  |   -0.19 1874 |   -0.29 1944 |  -27.96 3198 |  Alcorn
1975  Bryce Ruglass Dortch      =  -0.48      174  |   -0.80 2425 |   +0.32 1293 |   +6.30 1004 |  Notre Dame
1976  Marcus Overstreet         =  -0.48      109  |   -0.42 2115 |   -0.06 1706 |  -10.61 2558 |  Southern Miss.
1977  Rylan Parsley             =  -0.48      145  |   -0.56 2229 |   +0.08 1561 |   -4.12 1955 |  Fresno St.
1978  Simeon Wilcher            =  -0.48      177  |   -0.39 2085 |   -0.08 1729 |   +6.34  999 |  Seton Hall
1979  Mert Kocagozoglu          =  -0.48      138  |   +0.53 1160 |   -1.01 2642 |   -9.50 2457 |  Bucknell
1980  Eli Greenberg             =  -0.48      268  |   -1.37 2853 |   +0.89  763 |   -9.83 2482 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  RJ Greer                  =  -0.49      183  |   +0.89  863 |   -1.38 2881 |   -2.83 1823 |  UNC Greensboro
1982  Nick Jefferson            =  -0.49      324  |   -0.09 1775 |   -0.40 2053 |   -6.97 2225 |  Hofstra
1983  Andrej Shoshkikj          =  -0.49      238  |   +0.27 1419 |   -0.75 2427 |   +3.63 1258 |  South Fla.
1984  TJ Crumble                =  -0.49      165  |   -1.30 2814 |   +0.81  817 |   +0.81 1496 |  North Texas
1985  Kellen Robinson           =  -0.49      209  |   -0.14 1838 |   -0.35 1993 |   -7.94 2326 |  Lindenwood
1986  Tim Hall Jr.              =  -0.49      114  |   -0.96 2562 |   +0.47 1133 |   -9.40 2445 |  West Florida
1987  Chance Trujillo           =  -0.49      341  |   -1.35 2838 |   +0.86  781 |   +2.58 1354 |  Hawaii
1988  Damarion Vann-Kelly       =  -0.49      124  |   +0.37 1330 |   -0.86 2519 |   -1.40 1697 |  Pacific
1989  Christian Henry           =  -0.50      261  |   -0.77 2402 |   +0.28 1360 |   -0.47 1607 |  Kent St.
1990  Cameron Jackson           =  -0.50      239  |   +0.20 1496 |   -0.69 2374 |   -7.06 2231 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Dylan Godfrey             =  -0.50      295  |   +0.25 1442 |   -0.75 2421 |   -4.27 1965 |  Binghamton
1992  Duce Paschal              =  -0.50      231  |   -0.25 1950 |   -0.25 1892 |   -7.13 2239 |  Indiana St.
1993  Lance Carr                =  -0.50      266  |   -1.52 2927 |   +1.02  656 |  -14.37 2817 |  ULM
1994  Jordan Pickett            =  -0.50      360  |   -0.83 2463 |   +0.33 1284 |   -4.45 1987 |  SIUE
1995  Jackson Paveletzke        =  -0.50      375  |   +0.45 1246 |   -0.95 2588 |   +4.00 1231 |  Ohio
1996  Fredy-Salam Sylla         =  -0.50      211  |   -0.67 2312 |   +0.17 1468 |   -8.32 2349 |  Southern Ind.
1997  Isaac Taveras             =  -0.50      311  |   -1.74 3025 |   +1.24  504 |   -6.33 2159 |  Southern Miss.
1998  Arturo Dean               =  -0.50      341  |   -0.12 1815 |   -0.38 2034 |   +1.09 1470 |  UCF
1999  Deion Ware                =  -0.50      178  |   +0.23 1457 |   -0.73 2406 |  -10.42 2535 |  Louisiana
2000  Bryson Wheatfall          =  -0.50      149  |   -0.96 2563 |   +0.46 1146 |   -9.66 2467 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Adrian Shackleton         =  -0.51      207  |   -0.35 2048 |   -0.15 1809 |   -5.56 2096 |  Tarleton St.
2002  Austin Goode              =  -0.51      233  |   -0.12 1808 |   -0.39 2044 |   -9.87 2486 |  Cal Poly
2003  Will Feagles              =  -0.51      155  |   +0.51 1182 |   -1.02 2647 |   -2.10 1759 |  William & Mary
2004  Ty Robinson               =  -0.51      314  |   +0.09 1593 |   -0.60 2265 |   -4.72 2010 |  Central Ark.
2005  Daemon Ely                =  -0.51      152  |   -0.40 2095 |   -0.11 1761 |   -7.89 2320 |  North Dakota
2006  Jared Taylor              =  -0.51      210  |   -1.95 3103 |   +1.43  404 |   -9.93 2495 |  Nicholls
2007  Tyler Rolison             =  -0.52      421  |   +0.58 1122 |   -1.10 2707 |  -10.56 2551 |  Southeastern La.
2008  Aeneas Alexander          =  -0.52      259  |   -0.74 2373 |   +0.22 1407 |   +1.03 1472 |  North Texas
2009  Deng Deng                 =  -0.52      118  |   -0.76 2390 |   +0.24 1390 |   -5.44 2084 |  Utah Valley
2010  Isaiah Rogers             =  -0.52      170  |   -0.04 1720 |   -0.48 2141 |   +4.18 1212 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Ali Diouf                 =  -0.52      114  |   +0.28 1403 |   -0.80 2469 |  -10.94 2588 |  Quinnipiac
2012  Delang Muon               =  -0.52      251  |   -0.58 2247 |   +0.06 1582 |   +4.85 1145 |  Arkansas St.
2013  Edward Onyia              =  -0.52      256  |   -1.01 2602 |   +0.49 1118 |   -7.78 2309 |  Marist
2014  Jordan Gabriel            =  -0.53      278  |   -0.88 2500 |   +0.36 1247 |   -5.17 2053 |  Marist
2015  John Squire               =  -0.53      331  |   -0.41 2098 |   -0.12 1776 |   -4.97 2034 |  New Hampshire
2016  Gavin Doty                =  -0.53      190  |   +0.26 1424 |   -0.79 2458 |  +12.19  553 |  Syracuse
2017  Cade Kelderman            =  -0.53      448  |   +0.12 1566 |   -0.65 2321 |   -3.82 1915 |  South Dakota
2018  Osmar Garcia-Araujo       =  -0.53      145  |   -0.28 1980 |   -0.25 1893 |   +0.62 1513 |  Liberty
2019  Alec Anigbata             =  -0.53      367  |   -1.40 2868 |   +0.86  777 |   +0.13 1557 |  Utah
2020  Gabriel Ferreira          =  -0.53      193  |   -0.81 2436 |   +0.28 1355 |   -9.95 2496 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Deng Garang               =  -0.54      159  |   +0.45 1242 |   -0.98 2622 |   +0.63 1511 |  Illinois St.
2022  DJ Dudley                 =  -0.54      249  |   -1.35 2836 |   +0.81  821 |   -8.03 2333 |  New Mexico St.
2023  Quinn Gibson              =  -0.54      255  |   +0.86  878 |   -1.40 2898 |   -1.11 1674 |  Cornell
2024  Josiah Dotzler            =  -0.55      312  |   +0.20 1488 |   -0.75 2426 |   -3.53 1888 |  South Dakota
2025  Jarred Hall               =  -0.55      144  |   +0.44 1250 |   -1.00 2633 |   -3.22 1861 |  Middle Tenn.
2026  Pedro Santos              =  -0.55      262  |   -0.12 1810 |   -0.44 2091 |   -9.34 2441 |  UAlbany
2027  Amari Jedkins             =  -0.55      120  |   -0.47 2162 |   -0.09 1731 |  -10.41 2532 |  Montana
2028  Taj Walters               =  -0.56      233  |   +0.96  811 |   -1.53 2960 |   -8.05 2334 |  Little Rock
2029  Jaylen Colon              =  -0.57      391  |   -0.43 2130 |   -0.14 1788 |   -1.27 1688 |  App State
2030  James O'Donnell           =  -0.57      232  |   -0.76 2389 |   +0.20 1437 |   -4.32 1971 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  LoLo Rudolph              =  -0.57      132  |   -0.21 1907 |   -0.36 2012 |  -10.69 2565 |  Montana
2032  Ethan Sage                =  -0.57      235  |   -0.08 1765 |   -0.49 2149 |   -1.39 1695 |  Belmont
2033  Noah Pagotto              =  -0.57      416  |   -0.66 2307 |   +0.10 1549 |   -3.83 1917 |  Northern Ky.
2034  Malek Gomma               =  -0.57      149  |   -0.28 1984 |   -0.29 1939 |   -1.07 1666 |  Utah
2035  Ethan Griffin             =  -0.57      112  |   -0.88 2498 |   +0.31 1313 |  -23.94 3146 |  Alcorn
2036  Trent Sisley              =  -0.57      124  |   +0.20 1492 |   -0.77 2446 |  +11.27  602 |  Indiana
2037  Andy Stefonowicz          =  -0.57      131  |   +0.16 1523 |   -0.73 2403 |   -9.24 2429 |  North Dakota St.
2038  Riley Massey              =  -0.57      406  |   +0.62 1083 |   -1.19 2775 |   -6.45 2172 |  North Dakota St.
2039  Juan Cranford, Jr.        =  -0.57      201  |   +0.45 1243 |   -1.02 2648 |   -3.53 1887 |  Bowling Green
2040  Aleksander Pachucki       =  -0.58      460  |   -0.36 2052 |   -0.22 1868 |  -10.60 2557 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Chase DeGraffenried       =  -0.58      230  |   -0.66 2300 |   +0.08 1565 |  -10.14 2510 |  Southern Utah
2042  Erik Taylor               =  -0.58      266  |   -0.22 1919 |   -0.36 2020 |   -6.61 2191 |  Presbyterian
2043  Jahvin Carter             =  -0.58      344  |   -0.23 1925 |   -0.36 2008 |   -2.84 1825 |  Middle Tenn.
2044  Elijah Perkins            =  -0.58      188  |   -0.75 2375 |   +0.16 1471 |   -6.38 2164 |  Saint Peter's
2045  Austin Williford          =  -0.59      279  |   -1.09 2667 |   +0.50 1106 |   +7.33  919 |  Saint Joseph's
2046  Taj Glover                =  -0.59      138  |   +0.09 1594 |   -0.67 2355 |   -7.78 2308 |  Sacramento St.
2047  Vuk Boskovic              =  -0.59      340  |   -2.18 3159 |   +1.59  322 |  -13.77 2767 |  Bethune-Cookman
2048  Gavin Ripp                =  -0.59      382  |   -1.04 2623 |   +0.45 1158 |   +0.19 1548 |  Pacific
2049  Jake Holmes               =  -0.59      195  |   -0.01 1697 |   -0.58 2248 |   -8.36 2351 |  UC San Diego
2050  Caleb Walker              =  -0.59      458  |   +0.44 1258 |   -1.03 2656 |   +0.81 1497 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Zack Parks                =  -0.59      302  |   -0.71 2347 |   +0.12 1524 |   -6.00 2127 |  North Dakota
2052  Felipe Quinones           =  -0.60      386  |   +1.07  740 |   -1.66 3028 |   -3.34 1871 |  Fla. Atlantic
2053  Ryan Williams             =  -0.60      133  |   +0.34 1348 |   -0.94 2584 |   -9.48 2454 |  Northeastern
2054  JaVaughn Hannah           =  -0.60      352  |   +0.60 1098 |   -1.20 2784 |   +3.69 1252 |  San Jose St.
2055  Roger Fabrega Urpina      =  -0.60      392  |   +0.66 1044 |   -1.26 2821 |   -1.51 1709 |  Fresno St.
2056  Sam Donald                =  -0.60      390  |   +0.59 1105 |   -1.19 2779 |   -6.69 2197 |  Bellarmine
2057  Mike Williams III         =  -0.60      113  |   -1.20 2761 |   +0.60 1007 |   +2.12 1390 |  Tulsa
2058  Sasha Savkov              =  -0.61      376  |   -0.41 2103 |   -0.20 1851 |   +0.74 1503 |  UT Martin
2059  Josh Akpovwa              =  -0.61      146  |   -1.19 2748 |   +0.58 1032 |  -20.51 3077 |  Texas Southern
2060  Thomas Zorbas             =  -0.61      149  |   -0.42 2114 |   -0.19 1846 |   -9.51 2459 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  EESHER.SINGH.SARAI        =  -0.61      176  |   +0.46 1231 |   -1.07 2694 |  -13.51 2749 |  Winthrop
2062  Bryce Ford                =  -0.61      120  |   +0.27 1420 |   -0.88 2533 |   +6.56  986 |  Arizona St.
2063  Bryan Ndjonga             =  -0.61      305  |   -1.04 2627 |   +0.43 1172 |   +3.01 1316 |  Stony Brook
2064  Jah Hatchett              =  -0.61      362  |   -0.90 2521 |   +0.29 1338 |   -0.77 1636 |  Fairfield
2065  Gioacchino Panzini        =  -0.62      144  |   -0.96 2565 |   +0.34 1270 |   -2.21 1772 |  Cornell
2066  Darnez Slater             =  -0.62      144  |   -1.22 2771 |   +0.61 1002 |   -6.38 2165 |  Montana St.
2067  Carey Booth               =  -0.62      440  |   +0.48 1210 |   -1.10 2714 |   +0.10 1558 |  Colorado St.
2068  Pasha Goodarzi            =  -0.62      109  |   +0.01 1675 |   -0.64 2311 |   +5.08 1126 |  San Jose St.
2069  Karmello Branch           =  -0.63      105  |   -0.18 1868 |   -0.44 2101 |  -15.95 2896 |  Bethune-Cookman
2070  Donovan Oday              =  -0.63      307  |   +0.79  932 |   -1.42 2911 |   -5.28 2064 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Logan Woods               =  -0.63      418  |   +0.57 1131 |   -1.20 2781 |   -4.18 1957 |  Niagara
2072  Aaron Womack III          =  -0.63      309  |   -0.55 2221 |   -0.08 1727 |  -12.96 2712 |  Milwaukee
2073  Kaden Cooper              =  -0.63      236  |   -0.38 2069 |   -0.26 1904 |   -2.40 1795 |  East Carolina
2074  Bishop Boswell            =  -0.63      262  |   -0.70 2339 |   +0.07 1569 |   +0.63 1512 |  Maryland
2075  Bennett Basich            =  -0.63      207  |   -0.85 2480 |   +0.22 1411 |   -2.22 1773 |  NIU
2076  Ilja Kurucs               =  -0.63      134  |   -0.20 1903 |   -0.43 2086 |   -3.82 1914 |  Georgia Tech
2077  Christian Jones           =  -0.63      184  |   -1.04 2631 |   +0.41 1187 |   -7.19 2248 |  Long Beach St.
2078  Kenyata Carbon            =  -0.63      212  |   +0.14 1542 |   -0.78 2451 |   -5.14 2049 |  Morehead St.
2079  Kase Wynott               =  -0.63      334  |   -0.01 1695 |   -0.63 2295 |   -4.89 2025 |  Idaho
2080  Mike White                =  -0.64      227  |   +0.48 1208 |   -1.12 2726 |  -16.06 2904 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Connor Sevilla            =  -0.64      268  |   -0.15 1845 |   -0.49 2148 |   +4.07 1224 |  UC Davis
2082  Tristan Burth             =  -0.64      287  |   -1.00 2591 |   +0.36 1248 |  -11.86 2647 |  New Haven
2083  Louis Hutchinson          =  -0.64      204  |   -0.14 1833 |   -0.50 2160 |  -12.54 2688 |  West Ga.
2084  Shey Eberwein             =  -0.64      215  |   +0.27 1414 |   -0.92 2572 |  -10.33 2524 |  UTSA
2085  Noah Williams             =  -0.64      229  |   -1.30 2812 |   +0.65  959 |   -5.58 2098 |  Bradley
2086  EJ Walker                 =  -0.65      230  |   +0.22 1465 |   -0.87 2526 |   +0.85 1491 |  Western Ky.
2087  Benjamin Thornbrue        =  -0.65      241  |   -0.60 2264 |   -0.04 1689 |   -5.32 2071 |  Bradley
2088  Cauã Pacheco              =  -0.65      283  |   -0.34 2030 |   -0.31 1961 |   -5.15 2050 |  Troy
2089  Peter Kramer              =  -0.65      152  |   +0.26 1428 |   -0.91 2568 |   -5.63 2103 |  Lehigh
2090  Filip Radaković           =  -0.65      157  |   -1.07 2654 |   +0.41 1184 |   -2.26 1776 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Andrew Alia               =  -0.65      356  |   +0.10 1575 |   -0.76 2430 |   -0.80 1638 |  Drake
2092  Chris Mubiru              =  -0.66      341  |   +0.88  868 |   -1.54 2965 |   -0.16 1586 |  Houston Christian
2093  Kenneth Francis Jr.       =  -0.66      145  |   +0.66 1040 |   -1.32 2852 |   -2.58 1807 |  Brown
2094  Luke Flynn                =  -0.66      192  |   +0.15 1528 |   -0.81 2477 |  -10.65 2561 |  Wofford
2095  Amar Amkou                =  -0.66      229  |   -1.44 2888 |   +0.78  848 |   -1.03 1661 |  North Texas
2096  Carl Daughtery Jr.        =  -0.66      238  |   -0.39 2081 |   -0.27 1919 |   -1.48 1706 |  Kansas City
2097  Max Alexander             =  -0.66      368  |   +0.65 1054 |   -1.31 2846 |   -0.65 1628 |  Houston Christian
2098  Mier Panoam               =  -0.66      363  |   +0.70 1009 |   -1.36 2871 |   -5.34 2075 |  UT Arlington
2099  Ponce James               =  -0.66      287  |   -1.56 2942 |   +0.89  754 |   -1.53 1711 |  N.C. A&T
2100  Deke Cooper Jr            =  -0.67      198  |   -0.08 1770 |   -0.58 2251 |   -1.80 1735 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Andrew Nagy               =  -0.67      305  |   +0.69 1012 |   -1.36 2874 |   -7.69 2296 |  North Dakota St.
2102  Viktor Alao               =  -0.67      121  |   -0.19 1886 |   -0.48 2138 |  -16.83 2945 |  N.C. Central
2103  Christian Nitu            =  -0.67      199  |   -0.67 2316 |   -0.00 1642 |   +1.78 1413 |  McNeese
2104  David Gomez               =  -0.68      120  |   -0.22 1923 |   -0.46 2113 |   +3.23 1300 |  Colorado
2105  Luke Susko                =  -0.68      234  |   -1.01 2596 |   +0.33 1290 |   +0.91 1486 |  Southern Ill.
2106  Elliot Tulip              =  -0.68      128  |   -0.25 1942 |   -0.44 2089 |   -6.94 2220 |  Southern Miss.
2107  Amaree Abram              =  -0.68      369  |   -1.16 2726 |   +0.48 1128 |   -2.48 1800 |  Drexel
2108  Dom Aekins                =  -0.68      365  |   -0.14 1834 |   -0.54 2199 |   -6.55 2185 |  Youngstown St.
2109  Ayomi Odetoyinbo          =  -0.68      124  |   -1.61 2975 |   +0.93  726 |   -6.62 2192 |  Colgate
2110  Jaden Jackson             =  -0.68      389  |   +0.37 1327 |   -1.06 2683 |   +1.65 1423 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Kade Sebastian            =  -0.69      205  |   -0.10 1796 |   -0.58 2249 |   -4.33 1972 |  American
2112  DJ Shine                  =  -0.69      370  |   -0.34 2036 |   -0.34 1990 |   -6.27 2155 |  West Florida
2113  Jayden Williams           =  -0.69      194  |   -0.54 2218 |   -0.15 1804 |   -5.09 2044 |  Ga. Southern
2114  Ivan Juric                =  -0.69      328  |   +0.48 1214 |   -1.17 2762 |   +0.68 1507 |  Penn St.
2115  Etienne Strothers         =  -0.69      285  |   -1.05 2633 |   +0.35 1254 |   -6.58 2186 |  Hampton
2116  Frederik Jellum           =  -0.69      114  |   +0.53 1157 |   -1.23 2794 |   -1.05 1662 |  Duquesne
2117  Cole Scherer              =  -0.69      268  |   -1.37 2851 |   +0.68  933 |  -10.58 2555 |  Eastern Wash.
2118  Chase Konieczny           =  -0.69      397  |   +0.93  832 |   -1.62 3009 |   -1.21 1683 |  FGCU
2119  Jaden Schutt              =  -0.70      441  |   -0.79 2421 |   +0.09 1553 |   -0.20 1588 |  Kansas St.
2120  Zaxton King               =  -0.71      183  |   -1.79 3040 |   +1.08  622 |   +0.19 1547 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Gus Etchison              =  -0.71      317  |   +0.42 1281 |   -1.13 2736 |   -2.33 1789 |  IU Indy
2122  Jordan Clark              =  -0.71      276  |   -1.33 2828 |   +0.61 1000 |  -10.61 2559 |  Montana
2123  Makhi Myles               =  -0.71      237  |   +0.68 1021 |   -1.39 2893 |  -15.02 2858 |  Stetson
2124  Zyree Collins             =  -0.72      415  |   -0.99 2584 |   +0.27 1363 |   -5.78 2114 |  Austin Peay
2125  Trey Lewis                =  -0.72      305  |   +0.10 1578 |   -0.82 2485 |   -8.75 2392 |  Ball St.
2126  Isaiah Kerr               =  -0.72      129  |   +0.46 1226 |   -1.18 2768 |   -1.13 1676 |  Hawaii
2127  Zati Loubaki              =  -0.72      152  |   -1.10 2678 |   +0.38 1220 |   -0.27 1596 |  Utah
2128  Todd Jones Jr.            =  -0.72      157  |   +0.14 1543 |   -0.86 2520 |   -9.23 2427 |  Louisiana
2129  Rashawn Inglemon          =  -0.72      450  |   +0.94  822 |   -1.66 3026 |   -5.03 2040 |  Campbell
2130  Jeremiah Quigley          =  -0.72      387  |   +0.04 1651 |   -0.76 2434 |   -3.68 1904 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Chudi Dioramma            =  -0.73      193  |   -0.35 2045 |   -0.38 2029 |   +0.21 1546 |  CSU Bakersfield
2132  Yanis Ndjonga             =  -0.73      355  |   -0.64 2283 |   -0.09 1733 |   -9.89 2489 |  Southeastern La.
2133  Tyler Mason               =  -0.73      319  |   -1.04 2629 |   +0.31 1310 |  -16.18 2910 |  N.C. Central
2134  Levi Valdo                =  -0.73      177  |   +0.08 1603 |   -0.81 2475 |   -9.34 2439 |  UNI
2135  Josiah LeGree             =  -0.73      178  |   -0.00 1689 |   -0.73 2402 |  -10.28 2521 |  UTSA
2136  Jamese Jordan             =  -0.73      169  |   -0.81 2432 |   +0.08 1563 |  -13.96 2782 |  Norfolk St.
2137  Josiah Lawson             =  -0.73      286  |   -0.55 2227 |   -0.18 1832 |   -0.98 1655 |  Howard
2138  Amani Lyles               =  -0.73      133  |   -0.90 2517 |   +0.17 1463 |   +7.50  901 |  Cincinnati
2139  Tayeshaun Smith           =  -0.73      196  |   -1.19 2746 |   +0.45 1151 |   -8.84 2398 |  Western Caro.
2140  Mikhail Pocknett          =  -0.73      270  |   -0.29 1992 |   -0.44 2099 |  -15.87 2894 |  Gardner-Webb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Kaidon Rayfield           =  -0.74      163  |   -1.12 2698 |   +0.39 1204 |  -10.54 2548 |  Northern Colo.
2142  Alexander Lesburt Jr.     =  -0.74      421  |   -0.38 2077 |   -0.35 2001 |   -3.07 1845 |  Merrimack
2143  Richie Rosa               =  -0.74      165  |   -1.09 2672 |   +0.35 1258 |  -14.26 2811 |  Rider
2144  Jeremiah Evans            =  -0.74      128  |   -1.31 2818 |   +0.56 1048 |  -10.84 2578 |  Louisiana
2145  Orlando Lovejoy           =  -0.74      326  |   -0.96 2564 |   +0.21 1417 |   -4.97 2032 |  Green Bay
2146  Edwin Daniel              =  -0.74      122  |   -1.53 2933 |   +0.79  840 |   -1.65 1723 |  SFA
2147  Anthony Ruffolo           =  -0.75      457  |   -0.02 1704 |   -0.73 2396 |   -3.11 1855 |  Charleston So.
2148  Dalen Davis               =  -0.75      152  |   -1.46 2898 |   +0.71  906 |   -5.53 2092 |  Princeton
2149  Lucas Hobin               =  -0.75      407  |   +1.13  696 |   -1.88 3104 |   +0.58 1519 |  Air Force
2150  Tolu Samuels              =  -0.75      125  |   -0.12 1807 |   -0.63 2303 |   -1.34 1692 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Ryan Curry                =  -0.75      421  |   -0.15 1848 |   -0.60 2260 |   -3.86 1920 |  Army West Point
2152  Jaiden Martin             =  -0.75      208  |   +0.13 1551 |   -0.89 2540 |   -1.51 1708 |  Eastern Mich.
2153  Kelvin Odih               =  -0.76      184  |   -0.71 2349 |   -0.05 1694 |   +1.61 1427 |  Fordham
2154  Cbo Newton                =  -0.76      166  |   -0.29 1994 |   -0.46 2124 |   -2.16 1767 |  Tennessee Tech
2155  AT Manyuon                =  -0.76      241  |   -0.86 2485 |   +0.10 1548 |  -21.25 3096 |  Jackson St.
2156  Noah Otshudi              =  -0.76      403  |   -1.05 2639 |   +0.29 1339 |   +1.98 1404 |  Marshall
2157  Karmani Gregory           =  -0.76      339  |   -1.15 2721 |   +0.39 1202 |   -3.44 1879 |  Indiana St.
2158  Hayden Johns              =  -0.76      195  |   -0.65 2296 |   -0.11 1759 |   -6.52 2180 |  Vermont
2159  Azmar Abdullah            =  -0.76      363  |   -0.15 1847 |   -0.61 2282 |   +1.46 1438 |  Boston U.
2160  Terrell Wright            =  -0.76      216  |   -0.97 2572 |   +0.21 1424 |   -7.05 2230 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Noah Mendy                =  -0.76      275  |   -0.60 2260 |   -0.17 1822 |   +0.17 1552 |  FIU
2162  Stefanos Spartalis        =  -0.77      431  |   -1.09 2665 |   +0.32 1295 |   -9.83 2481 |  Monmouth
2163  Jaylan Ouwinga            =  -0.77      397  |   -0.24 1937 |   -0.53 2188 |   -4.51 1993 |  Toledo
2164  Brandon Arnold            =  -0.77      137  |   -1.33 2831 |   +0.56 1046 |   -7.58 2286 |  Marist
2165  Hudson Ward               =  -0.77      262  |   +0.49 1201 |   -1.26 2822 |   -6.26 2153 |  Idaho
2166  Taison Chatman            =  -0.78      357  |   +0.26 1426 |   -1.04 2662 |   -0.07 1578 |  Utah
2167  Rashaan Mbemba            =  -0.78      230  |   -0.37 2065 |   -0.40 2061 |   -2.85 1826 |  Colorado St.
2168  Nick Coval                =  -0.78      114  |   -1.59 2962 |   +0.82  814 |   +4.23 1203 |  Davidson
2169  Carl Parrish              =  -0.78      400  |   +0.32 1374 |   -1.10 2705 |   -7.63 2291 |  Presbyterian
2170  Ashton Walker             =  -0.78      374  |   -1.17 2732 |   +0.39 1205 |   -9.74 2472 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Demari Williams           =  -0.78      116  |   +0.09 1587 |   -0.87 2528 |   -9.16 2422 |  UTSA
2172  DJ Hubbard                =  -0.78      379  |   -0.90 2522 |   +0.12 1517 |   -3.90 1932 |  Charleston So.
2173  Stefan Marjanovic         =  -0.78      131  |   -0.98 2579 |   +0.20 1433 |  -11.91 2651 |  Monmouth
2174  Isaiah Vick               =  -0.78      320  |   -1.19 2749 |   +0.41 1189 |   -5.34 2076 |  Northwestern St.
2175  Connor Lyons              =  -0.78      120  |   -1.03 2615 |   +0.25 1387 |  -14.02 2790 |  Bryant
2176  Drew Steffe               =  -0.79      371  |   -0.40 2087 |   -0.39 2045 |   -6.29 2156 |  Buffalo
2177  Chike Ndefo               =  -0.79      137  |   -2.68 3214 |   +1.89  188 |   -1.57 1715 |  Towson
2178  Brandon Hall              =  -0.79      108  |   +0.05 1642 |   -0.83 2493 |   -0.63 1626 |  Duquesne
2179  Dennis Evans              =  -0.79      196  |   -1.63 2980 |   +0.84  797 |   +7.93  856 |  Oregon St.
2180  Sir Mohammed              =  -0.79      135  |   -0.97 2571 |   +0.17 1457 |   -3.87 1924 |  Penn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Marcus McDonald           =  -0.80      219  |   -0.20 1895 |   -0.60 2267 |  -14.26 2812 |  LSU New Orleans
2182  Isaiah Sullivan           =  -0.80      300  |   +0.02 1666 |   -0.82 2483 |   -5.97 2124 |  Delaware St.
2183  O'Marion Harvey           =  -0.80      194  |   -0.12 1817 |   -0.67 2354 |  -10.34 2527 |  Monmouth
2184  Raúl Villar               =  -0.80      299  |   +0.43 1261 |   -1.23 2799 |   -6.62 2193 |  Elon
2185  KiJan Robinson            =  -0.80      180  |   -0.76 2392 |   -0.04 1687 |   -5.63 2101 |  Binghamton
2186  Donovan Rakotonanahary    =  -0.81      231  |   -0.17 1862 |   -0.63 2302 |   -6.06 2130 |  Northern Ky.
2187  George Natsvlishvili      =  -0.81      222  |   +0.28 1400 |   -1.09 2701 |   -9.49 2456 |  Winthrop
2188  David Wilson              =  -0.81      226  |   -0.99 2586 |   +0.18 1447 |   -6.74 2199 |  SIUE
2189  Ernest Shelton            =  -0.81      279  |   +0.47 1220 |   -1.29 2835 |   +9.82  713 |  Boston College
2190  Eli DeLaurier             =  -0.81      171  |   -0.16 1850 |   -0.65 2331 |   -4.75 2011 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Isaiah Kalala             =  -0.81      126  |   -1.09 2675 |   +0.28 1351 |   -6.32 2157 |  Longwood
2192  Alec Squires              =  -0.82      171  |   -0.18 1865 |   -0.64 2315 |   +1.12 1465 |  South Dakota St.
2193  Cameron Brown             =  -0.82      170  |   -0.72 2353 |   -0.10 1744 |  -10.18 2512 |  Little Rock
2194  Tey Barbour               =  -0.82      338  |   -0.15 1841 |   -0.67 2356 |   -7.99 2329 |  Harvard
2195  Luka Toews                =  -0.82      208  |   -1.19 2752 |   +0.37 1228 |   +3.21 1303 |  Furman
2196  Matthew Zobrist           =  -0.82      198  |   +0.02 1667 |   -0.85 2506 |   -3.32 1869 |  Belmont
2197  Ethan Kizer               =  -0.82      114  |   -0.33 2018 |   -0.50 2156 |   -4.66 2006 |  South Dakota
2198  Jaevian Alston            =  -0.82      132  |   +0.09 1590 |   -0.91 2570 |   -9.03 2414 |  Coastal Carolina
2199  Josiah Sabino             =  -0.82      401  |   -0.31 2001 |   -0.52 2178 |   -4.39 1977 |  Manhattan
2200  Aiden Disu                =  -0.83      310  |   -1.08 2659 |   +0.25 1384 |   -1.16 1681 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Gabrielius Jokubauskas    =  -0.83      192  |   +0.08 1604 |   -0.91 2561 |   -7.69 2294 |  Northern Ky.
2202  Isaiah Buckley            =  -0.83      145  |   -0.82 2442 |   -0.01 1658 |  -17.08 2957 |  N.C. Central
2203  Carter Hopoi              =  -0.83      322  |   -1.43 2878 |   +0.60 1011 |   +2.10 1393 |  Valparaiso
2204  AJ Casey                  =  -0.83      172  |   -0.64 2287 |   -0.19 1843 |   -3.46 1883 |  Evansville
2205  EJ Ryans                  =  -0.84      385  |   +0.48 1218 |   -1.31 2849 |   +0.34 1539 |  South Dakota St.
2206  Xavier Thomas             =  -0.84      300  |   -1.92 3090 |   +1.09  616 |   -8.65 2382 |  Saint Peter's
2207  David Fuchs               =  -0.84      248  |   -0.78 2412 |   -0.05 1701 |   -3.07 1847 |  Clemson
2208  Amare Hereford            =  -0.84      429  |   +0.56 1133 |   -1.40 2899 |  -13.19 2730 |  Milwaukee
2209  Colby Garland             =  -0.84      308  |   -0.54 2216 |   -0.30 1949 |   -1.93 1743 |  Georgia Tech
2210  Dionjahe Thomas           =  -0.85      164  |   -0.41 2106 |   -0.44 2092 |   -7.46 2275 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Chancellor Perkins        =  -0.85      108  |   -0.49 2174 |   -0.36 2016 |  -11.18 2603 |  Grambling
2212  Julius Clark              =  -0.85      148  |   -1.18 2738 |   +0.33 1286 |   -9.92 2493 |  North Ala.
2213  Andrew Ball               =  -0.85      201  |   -0.13 1829 |   -0.71 2388 |   -0.86 1643 |  Richmond
2214  Bencao Vungo              =  -0.85      381  |   -0.51 2186 |   -0.34 1991 |  -17.67 2983 |  Texas Southern
2215  Ladji Dembele             =  -0.85      220  |   +0.31 1380 |   -1.17 2760 |   -8.24 2342 |  Washington St.
2216  Markus Pastorcic-Straun   =  -0.85      205  |   -0.05 1737 |   -0.80 2467 |   -2.38 1793 |  IU Indy
2217  Justus McNair             =  -0.85      245  |   -0.19 1887 |   -0.66 2342 |   -0.77 1635 |  Valparaiso
2218  Caleb Ourigou             =  -0.86      113  |   +0.07 1612 |   -0.92 2578 |   +3.54 1269 |  Arkansas
2219  Edir Ortiz                =  -0.86      247  |   -0.20 1902 |   -0.65 2330 |   -8.85 2401 |  Purdue Fort Wayne
2220  Isaiah Langham            =  -0.86      221  |   +0.06 1620 |   -0.92 2574 |   -3.59 1893 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Thomas Allard             =  -0.86      365  |   -0.08 1768 |   -0.77 2447 |   +2.51 1362 |  Penn St.
2222  Peyton Heiss              =  -0.86      238  |   -0.77 2400 |   -0.09 1735 |   -2.87 1828 |  IU Indy
2223  Victor Okojie             =  -0.86      412  |   -0.37 2060 |   -0.49 2152 |   -3.42 1877 |  UMass Lowell
2224  Bobby Crawford Jr         =  -0.86      242  |   -0.22 1924 |   -0.64 2313 |   -6.43 2170 |  UTRGV
2225  Anthony Gause             =  -0.86      132  |   +0.15 1538 |   -1.01 2643 |  -28.46 3202 |  Prairie View
2226  Mikkel Tyne               =  -0.86      275  |   +0.56 1138 |   -1.42 2913 |   -6.08 2131 |  Buffalo
2227  Cameron Ward              =  -0.86      256  |   +0.07 1609 |   -0.93 2581 |   +9.51  734 |  Michigan St.
2228  EJ Smith                  =  -0.86      169  |   +0.56 1135 |   -1.42 2914 |  -10.25 2517 |  Presbyterian
2229  Sherman Weatherspoon IV   =  -0.87      132  |   -1.17 2735 |   +0.30 1324 |   -3.94 1934 |  Utah Valley
2230  Da'Mori Lytch             =  -0.87      202  |   -0.21 1914 |   -0.65 2329 |   -3.45 1880 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Sebastian Hartmann        =  -0.87      306  |   -0.74 2368 |   -0.13 1784 |   -0.12 1582 |  Kansas City
2232  Always Wright             =  -0.87      172  |   +0.24 1454 |   -1.11 2717 |   -9.61 2463 |  UTRGV
2233  Vukasin Todorovic         =  -0.88      115  |   -1.10 2685 |   +0.22 1413 |   -6.61 2190 |  Niagara
2234  Dayton Williams           =  -0.88      116  |   -0.21 1904 |   -0.68 2359 |   -1.08 1668 |  Loyola Chicago
2235  Ty Davis                  =  -0.88      324  |   +0.63 1073 |   -1.51 2953 |   -4.86 2022 |  Samford
2236  Josh Ojianwuna            =  -0.88      116  |   -0.08 1767 |   -0.80 2466 |   +1.49 1434 |  Ohio St.
2237  Jayden Hastings           =  -0.88      112  |   -0.68 2320 |   -0.21 1860 |   +3.90 1239 |  Cincinnati
2238  Samuel Dada               =  -0.89      229  |   +0.32 1375 |   -1.21 2785 |   -7.87 2317 |  Western Caro.
2239  Jerry Guerrero            =  -0.89      153  |   +0.32 1372 |   -1.21 2787 |  -16.24 2913 |  Canisius
2240  Afan Trnka                =  -0.89      230  |   -1.27 2798 |   +0.38 1213 |   -9.03 2413 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  John Broom                =  -0.89      349  |   +1.52  487 |   -2.41 3197 |   -0.86 1642 |  Vermont
2242  Lionel Larvadain          =  -0.89      157  |   -1.66 2993 |   +0.77  863 |  -21.12 3093 |  Southern U.
2243  Ras Elijah Godbolt        =  -0.89      197  |   -1.62 2977 |   +0.73  891 |  -14.41 2820 |  FDU
2244  Kendrick De Luna          =  -0.89      186  |   -1.06 2644 |   +0.16 1472 |   -1.70 1731 |  Cal St. Fullerton
2245  Jacob Furphy              =  -0.90      138  |   -0.39 2078 |   -0.51 2163 |   +3.37 1287 |  Boston College
2246  Aaron Clark               =  -0.90      365  |   +0.68 1028 |   -1.57 2979 |   -6.95 2222 |  Little Rock
2247  Caleb Cameron             =  -0.90      416  |   -0.36 2053 |   -0.54 2191 |  -24.14 3148 |  Mississippi Val.
2248  Kevin de Kovachich        =  -0.90      117  |   -0.74 2371 |   -0.16 1812 |   -6.46 2176 |  Middle Tenn.
2249  Braden Housley            =  -0.90      242  |   -0.19 1881 |   -0.71 2385 |   -3.61 1896 |  Utah Valley
2250  Clem Edomwonyin           =  -0.90      246  |   -0.89 2503 |   -0.01 1657 |   -3.89 1930 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  KJ Martin Jr.             =  -0.90      256  |   -0.26 1965 |   -0.64 2312 |   +2.20 1380 |  San Jose St.
2252  Shamiere Green            =  -0.90      353  |   -1.80 3048 |   +0.90  749 |   -7.94 2325 |  Lindenwood
2253  Cutter Sisk               =  -0.91      179  |   +0.53 1158 |   -1.44 2925 |   -9.25 2432 |  Wofford
2254  Magnus Entenmann          =  -0.91      408  |   +0.99  794 |   -1.90 3107 |  -14.66 2833 |  Stetson
2255  JJ Chaikovsky             =  -0.91      139  |   +0.07 1608 |   -0.98 2619 |   -9.03 2410 |  Long Beach St.
2256  Jaylen Jones              =  -0.91      248  |   +0.39 1314 |   -1.30 2844 |  -13.95 2781 |  Bethune-Cookman
2257  Javion Guy-King           =  -0.91      195  |   -1.03 2616 |   +0.12 1523 |   -6.37 2162 |  Ball St.
2258  Jermaurhiyun Anderson     =  -0.91      127  |   -1.24 2783 |   +0.33 1291 |  -10.11 2508 |  UNC Asheville
2259  Kevin Gad                 =  -0.92      123  |   +0.18 1513 |   -1.10 2704 |   +0.00 1572 |  Saint Mary's (CA)
2260  Dean Hogans               =  -0.92      148  |   -0.25 1949 |   -0.67 2347 |   -4.96 2030 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Ronald Jessamy            =  -0.92      164  |   -0.56 2232 |   -0.36 2010 |   +8.29  827 |  Texas St.
2262  D'Aundre Samuels          =  -0.92      287  |   -0.05 1733 |   -0.87 2529 |   -1.80 1734 |  Houston Christian
2263  Caden Diggs               =  -0.92      120  |   +0.26 1435 |   -1.18 2763 |  -10.03 2500 |  Troy
2264  Augusto Cassia            =  -0.92      236  |   -2.03 3130 |   +1.11  598 |   +2.52 1360 |  UTEP
2265  Sean Stewart              =  -0.92      147  |   -0.26 1960 |   -0.66 2344 |   -0.03 1574 |  Oregon
2266  Chris Komin               =  -0.92      350  |   +0.65 1052 |   -1.57 2980 |  -12.30 2672 |  Northern Ariz.
2267  De'Vion Lavergne          =  -0.92      289  |   -1.24 2779 |   +0.31 1305 |   -8.59 2369 |  Louisiana
2268  Bastien Rieber            =  -0.92      376  |   +0.03 1661 |   -0.95 2595 |   -5.51 2087 |  Niagara
2269  Dre Kindell               =  -0.93      429  |   +0.34 1352 |   -1.27 2825 |   -1.01 1658 |  Drake
2270  Jerimiyah Smith           =  -0.93      139  |   -0.33 2016 |   -0.60 2269 |   -7.46 2274 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Jack Medalie              =  -0.93      174  |   -1.25 2786 |   +0.32 1299 |  -10.75 2573 |  Stonehill
2272  Jaiden Haynes             =  -0.93      390  |   -0.53 2205 |   -0.40 2056 |   -6.40 2169 |  Youngstown St.
2273  Isaiah Walter             =  -0.93      350  |   -0.06 1750 |   -0.87 2525 |   -4.05 1945 |  UMass Lowell
2274  Terry Coner Jr.           =  -0.93      371  |   +0.15 1533 |   -1.08 2699 |   -7.01 2227 |  California Baptist
2275  Joseph Hunter             =  -0.93      142  |   +0.19 1508 |   -1.12 2724 |  -21.37 3098 |  Southern U.
2276  Brady Shoulders           =  -0.93      440  |   -0.19 1888 |   -0.74 2412 |   -8.83 2397 |  Mercer
2277  Kilian Brockhoff          =  -0.94      137  |   -1.03 2619 |   +0.10 1547 |   -4.39 1980 |  Eastern Mich.
2278  Hussain Williams          =  -0.94      309  |   -0.85 2481 |   -0.08 1726 |  -13.87 2775 |  Coppin St.
2279  Jaylen Hunter-Coleman     =  -0.94      154  |   -0.56 2231 |   -0.38 2030 |   -3.89 1928 |  San Francisco
2280  Vince Dawson III          =  -0.94      342  |   +0.61 1087 |   -1.55 2972 |   -7.90 2322 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Rickey Paulding III       =  -0.95      130  |   -1.05 2634 |   +0.10 1544 |   -7.39 2268 |  Drexel
2282  Alex Bruskotter           =  -0.95      166  |   -1.01 2595 |   +0.06 1583 |  -14.71 2837 |  Cleveland St.
2283  Regimantas Ciunys         =  -0.95      164  |   -1.60 2968 |   +0.65  960 |  -12.98 2715 |  UMBC
2284  Cooper Kesler             =  -0.95      422  |   -0.04 1725 |   -0.91 2566 |   -6.61 2189 |  Lafayette
2285  Colin Smith               =  -0.95      207  |   -0.81 2438 |   -0.14 1795 |   -6.20 2145 |  Northwestern
2286  Kenyon Goodin             =  -0.95      363  |   -0.74 2367 |   -0.22 1872 |   -7.29 2260 |  Bellarmine
2287  Kevin Paul Jr.            =  -0.95      203  |   +0.14 1545 |   -1.09 2703 |  -11.54 2621 |  Alabama A&M
2288  Lureon Walker             =  -0.96      115  |   -1.18 2742 |   +0.22 1410 |  -13.62 2760 |  Monmouth
2289  Clen David Jacob Moore    =  -0.96      213  |   +0.32 1373 |   -1.28 2833 |   -6.46 2173 |  Merrimack
2290  Ante Beljan               =  -0.96      173  |   +0.33 1362 |   -1.29 2841 |   -5.52 2089 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Chance Puryear            =  -0.97      319  |   +0.22 1473 |   -1.19 2774 |   -7.76 2305 |  Indiana St.
2292  Kyler D'Augustino         =  -0.97      151  |   -1.09 2670 |   +0.12 1521 |   -1.40 1699 |  Ohio
2293  Brandon Stores Jr.        =  -0.98      300  |   -1.44 2886 |   +0.46 1142 |  -11.71 2632 |  NJIT
2294  Nikas Stuknys             =  -0.98      221  |   +0.67 1036 |   -1.65 3019 |   -4.64 2003 |  UT Martin
2295  Ethan Connery             =  -0.98      261  |   +0.43 1269 |   -1.41 2905 |   -7.82 2312 |  William & Mary
2296  Gavin Griffiths           =  -0.98      408  |   -0.41 2104 |   -0.57 2226 |   -1.70 1730 |  Temple
2297  Jack Karasinski           =  -0.98      316  |   -0.02 1702 |   -0.97 2607 |   -3.65 1901 |  Northwestern
2298  Ben Brown                 =  -0.99      190  |   -1.18 2743 |   +0.20 1435 |   +0.42 1535 |  Dartmouth
2299  Randall Pettus II         =  -0.99      342  |   -0.38 2075 |   -0.60 2274 |   -6.74 2201 |  Elon
2300  Jose Roberto Tanchyn      =  -0.99      253  |   -1.79 3044 |   +0.81  825 |   -1.26 1687 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  ArDarius Grayson          =  -0.99      294  |   +0.61 1088 |   -1.60 2996 |  -14.00 2787 |  Weber St.
2302  Perry Smith Jr.           =  -0.99      126  |   -0.94 2548 |   -0.05 1700 |  -12.40 2677 |  Delaware St.
2303  Phillip Tillman           =  -0.99      396  |   -0.89 2508 |   -0.10 1745 |  -16.04 2900 |  ULM
2304  Ralfs Rudusans            =  -0.99      131  |   -0.67 2311 |   -0.32 1972 |   -9.45 2451 |  Lehigh
2305  Ace Talbert               =  -0.99      251  |   -0.46 2154 |   -0.53 2189 |  -14.74 2838 |  Gardner-Webb
2306  Lenni Kunzewitsch         =  -0.99      214  |   +0.90  856 |   -1.90 3106 |   -5.08 2043 |  South Alabama
2307  Yuto Yamanouchi-Williams  =  -0.99      166  |   -1.37 2854 |   +0.38 1221 |  -11.83 2644 |  Southern Ind.
2308  Donovan Hunter            =  -0.99      193  |   +0.12 1565 |   -1.12 2721 |  -12.89 2701 |  Southern Ind.
2309  Jordan Brathwaite         =  -1.00      322  |   -1.10 2680 |   +0.10 1540 |   -8.70 2388 |  Yale
2310  Caleb Zhu                 =  -1.00      136  |   -1.14 2715 |   +0.14 1499 |   -9.26 2435 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Leon Horner               =  -1.00      315  |   +1.33  580 |   -2.33 3188 |   -5.02 2039 |  Jacksonville St.
2312  TJ Robinson               =  -1.00      280  |   -0.09 1771 |   -0.92 2573 |   -3.30 1867 |  Longwood
2313  Gerlouis Tokody           =  -1.00      119  |   -1.79 3042 |   +0.79  842 |  -24.90 3161 |  UMES
2314  JJ Gray                   =  -1.00      189  |   +0.33 1364 |   -1.33 2861 |  -11.34 2611 |  Long Beach St.
2315  TJ Burch                  =  -1.00      282  |   -1.27 2800 |   +0.27 1364 |   -1.38 1694 |  Utah
2316  Leif Moeller              =  -1.01      286  |   -0.77 2398 |   -0.24 1883 |   +1.82 1412 |  UTEP
2317  Jack Collins              =  -1.01      425  |   -1.48 2906 |   +0.47 1130 |   -9.99 2498 |  Monmouth
2318  Oswin Erhunmwunse         =  -1.01      192  |   -0.70 2338 |   -0.31 1962 |   +1.54 1430 |  Creighton
2319  Kole Hanson               =  -1.01      272  |   -1.06 2648 |   +0.04 1595 |  -12.18 2668 |  Holy Cross
2320  Matija Samar              =  -1.02      222  |   +0.16 1522 |   -1.18 2769 |   -0.42 1604 |  Kansas City


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Alex Kazanecki            =  -1.02      122  |   -0.67 2315 |   -0.35 2000 |   -6.22 2150 |  Delaware
2322  Osiris Grady              =  -1.02      262  |   -0.63 2276 |   -0.40 2052 |   -8.70 2386 |  Sacramento St.
2323  Jayden Teat               =  -1.02      266  |   -0.46 2153 |   -0.56 2216 |  -10.67 2563 |  Le Moyne
2324  Christopher Parker        =  -1.03      208  |   -2.31 3179 |   +1.28  487 |  -10.16 2511 |  South Carolina St.
2325  Rich Barron               =  -1.03      160  |   -0.97 2575 |   -0.06 1702 |  -10.07 2503 |  Toledo
2326  Mathok Majok              =  -1.03      141  |   -0.32 2011 |   -0.71 2384 |   -9.33 2438 |  Charleston So.
2327  DeVontes Cobbs            =  -1.03      138  |   -0.40 2090 |   -0.64 2307 |  -14.20 2806 |  Alabama A&M
2328  Mathis Courbon            =  -1.04      150  |   -1.58 2957 |   +0.55 1059 |   +8.54  811 |  Murray St.
2329  Mason Nicholson           =  -1.04      154  |   -0.28 1973 |   -0.76 2438 |   -6.14 2137 |  Georgia St.
2330  Hugo Tidare               =  -1.04      304  |   +0.45 1238 |   -1.50 2946 |   -9.24 2428 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Willan Marie-Anais        =  -1.04      231  |   -0.52 2199 |   -0.52 2183 |   -4.96 2029 |  Abilene Christian
2332  Mekhi Connor              =  -1.04      277  |   -1.75 3028 |   +0.70  915 |  -15.47 2875 |  UIW
2333  EJ Mosley                 =  -1.05      323  |   -0.50 2184 |   -0.54 2200 |   -7.19 2247 |  Purdue Fort Wayne
2334  Max Frazier               =  -1.05      321  |   -1.42 2875 |   +0.38 1217 |   -9.47 2452 |  Hampton
2335  Alex Godley               =  -1.05      311  |   +0.03 1662 |   -1.08 2696 |   -7.71 2301 |  West Florida
2336  Eltramon Smith            =  -1.05      386  |   -0.18 1864 |   -0.88 2536 |   -4.48 1990 |  Ga. Southern
2337  Jae'Coby Osborne          =  -1.06      299  |   -0.89 2511 |   -0.16 1817 |   -7.87 2315 |  New Mexico St.
2338  Ian Smikle                =  -1.06      178  |   +0.10 1576 |   -1.16 2753 |   -9.49 2455 |  UNI
2339  Abdou Khadre Kébé         =  -1.06      424  |   -0.99 2588 |   -0.07 1718 |  -10.48 2542 |  Mount St. Mary's
2340  Jack Riley                =  -1.06      312  |   -0.79 2418 |   -0.27 1924 |  -10.55 2550 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Carson Schwieger          =  -1.06      179  |   -0.42 2122 |   -0.64 2309 |   -1.17 1682 |  Tulane
2342  Malik Abdullahi           =  -1.06      254  |   -0.73 2365 |   -0.33 1977 |   -4.07 1949 |  Princeton
2343  Mykolaus Ivanauskas       =  -1.07      161  |   -0.81 2440 |   -0.25 1899 |   -2.98 1837 |  NIU
2344  Jalyke Gaines-Wyatt       =  -1.07      442  |   -0.29 1993 |   -0.78 2450 |   -8.59 2370 |  Southern Miss.
2345  Jonny Jordan Jr.          =  -1.07      387  |   -0.89 2509 |   -0.18 1834 |  -10.03 2499 |  Omaha
2346  Julian Adigun             =  -1.07      109  |   -0.81 2430 |   -0.27 1912 |  -13.96 2784 |  Harvard
2347  Blake Nettles             =  -1.07      202  |   -0.29 1989 |   -0.79 2455 |  -20.55 3079 |  Jackson St.
2348  Kosy Akametu              =  -1.07      138  |   -0.66 2304 |   -0.41 2069 |  -10.42 2534 |  Iona
2349  Nehemiah Turner           =  -1.07      154  |   -0.73 2362 |   -0.35 1992 |  -16.07 2905 |  Jacksonville
2350  Kyle Marshall             =  -1.08      134  |   -0.96 2560 |   -0.12 1772 |  -16.08 2906 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Davion Cunningham         =  -1.08      119  |   -0.10 1794 |   -0.97 2610 |  -10.61 2560 |  Morehead St.
2352  Jake Blackburn            =  -1.08      149  |   -0.45 2143 |   -0.63 2294 |   -7.33 2264 |  Binghamton
2353  Kareem Watson             =  -1.08      252  |   -0.40 2094 |   -0.68 2360 |  -15.05 2860 |  Wagner
2354  Holden Pierre-Louis       =  -1.08      148  |   -1.13 2703 |   +0.05 1588 |  -15.16 2864 |  Quinnipiac
2355  Jayson Peterson           =  -1.08      217  |   -1.57 2946 |   +0.49 1114 |  -10.31 2523 |  UTSA
2356  Deuce Drake               =  -1.08      123  |   +0.39 1310 |   -1.48 2933 |   -5.65 2104 |  Temple
2357  Easton Reagan             =  -1.09      246  |   -1.32 2826 |   +0.24 1392 |   -7.96 2327 |  UC Riverside
2358  Harrison Pickett          =  -1.09      122  |   -1.52 2925 |   +0.43 1168 |  -34.85 3238 |  Ark.-Pine Bluff
2359  Veniamin Abosi            =  -1.09      197  |   -2.06 3137 |   +0.97  688 |   +0.19 1549 |  UC Davis
2360  T.J. Caldwell             =  -1.09      274  |   +0.15 1537 |   -1.24 2802 |   -2.48 1799 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Robert Davis Jr.          =  -1.09      293  |   +0.51 1183 |   -1.60 2997 |   -8.02 2332 |  Troy
2362  Josh Holloway             =  -1.09      177  |   -1.01 2600 |   -0.08 1724 |   -4.39 1978 |  Memphis
2363  Omer Mayer                =  -1.09      180  |   -1.94 3097 |   +0.84  793 |   -0.39 1601 |  Purdue
2364  Miles Mitchell            =  -1.10      130  |   -1.48 2904 |   +0.38 1211 |  -16.01 2898 |  Norfolk St.
2365  Daquan Davis              =  -1.10      396  |   -0.74 2369 |   -0.36 2017 |  -12.67 2691 |  LIU
2366  Dani Pounds               =  -1.10      199  |   -1.99 3119 |   +0.88  765 |  -10.98 2593 |  Louisiana
2367  Daylon Dickerson          =  -1.10      278  |   -0.65 2288 |   -0.46 2116 |   -6.96 2223 |  West Florida
2368  Maxime Carrio             =  -1.11      151  |   -0.63 2278 |   -0.48 2135 |  -13.39 2742 |  East Texas A&M
2369  Joshua Skinner            =  -1.11      264  |   -2.44 3191 |   +1.33  467 |  -16.23 2912 |  LIU
2370  Melakih Cunningham        =  -1.11      253  |   -0.22 1918 |   -0.90 2553 |  -10.92 2585 |  Missouri St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Tyler Kropp               =  -1.12      263  |   -1.86 3069 |   +0.75  875 |   -8.36 2352 |  Washington St.
2372  Amar Hot                  =  -1.12      164  |   +0.58 1124 |   -1.69 3037 |  -13.49 2747 |  East Texas A&M
2373  Noah Amenhauser           =  -1.12      231  |   +0.41 1300 |   -1.53 2961 |   -9.43 2449 |  Long Beach St.
2374  Truman Claytor IV         =  -1.12      478  |   -1.43 2876 |   +0.30 1322 |   -4.38 1976 |  Ga. Southern
2375  Nate Guerengomba          =  -1.12      226  |   +0.00 1684 |   -1.13 2733 |  -14.30 2815 |  Quinnipiac
2376  Ore Odutayo               =  -1.13      287  |   -1.28 2804 |   +0.16 1477 |   -1.95 1745 |  Iona
2377  Cameron Williams          =  -1.13      172  |   -0.25 1953 |   -0.87 2530 |   -3.75 1911 |  Kent St.
2378  Tyler Thompson            =  -1.13      265  |   -0.87 2494 |   -0.25 1903 |  -11.67 2627 |  Montana
2379  Xavier McKinney           =  -1.13      199  |   +0.66 1048 |   -1.79 3069 |  -13.30 2737 |  Cleveland St.
2380  Musa Sagnia               =  -1.13      147  |   -0.89 2506 |   -0.24 1885 |   +1.63 1424 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Adrian Petkovic           =  -1.13      155  |   -0.78 2406 |   -0.35 2002 |   -3.86 1922 |  Drexel
2382  Josh Baldwin              =  -1.13      277  |   -0.13 1824 |   -1.00 2638 |   -7.52 2278 |  William & Mary
2383  Brenden Moss              =  -1.13      145  |   -1.00 2593 |   -0.13 1781 |   -4.42 1985 |  Kent St.
2384  Thomas Ndong              =  -1.14      135  |   +0.18 1510 |   -1.32 2851 |   +0.02 1566 |  Saint Mary's (CA)
2385  Louis Bond                =  -1.14      463  |   +0.79  925 |   -1.93 3119 |   -4.76 2012 |  Northeastern
2386  Ray Adams                 =  -1.14      125  |   -0.22 1917 |   -0.92 2579 |   +2.95 1325 |  Seattle U
2387  Zavier Fitch              =  -1.14      225  |   -0.58 2245 |   -0.56 2217 |  -11.41 2615 |  UNC Greensboro
2388  Leo Beath                 =  -1.14      289  |   +0.17 1515 |   -1.32 2850 |   -7.93 2323 |  UC San Diego
2389  DeAndre Lewis             =  -1.14      176  |   -0.63 2277 |   -0.52 2174 |   -9.03 2412 |  Purdue Fort Wayne
2390  Chuck Hare                =  -1.14      200  |   -0.52 2198 |   -0.62 2291 |  -14.41 2821 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Andy Sigiscar             =  -1.14      226  |   -1.16 2729 |   +0.02 1625 |   -3.39 1874 |  LMU (CA)
2392  Malachi Johnson           =  -1.15      305  |   -0.95 2555 |   -0.20 1850 |  -12.43 2679 |  Idaho St.
2393  Dalman Alexander          =  -1.15      244  |   -1.57 2947 |   +0.42 1178 |   -9.47 2453 |  Morehead St.
2394  Cameron Love              =  -1.15      143  |   +0.24 1455 |   -1.39 2888 |   -2.76 1816 |  Kansas City
2395  Andrew Urosevic           =  -1.15      111  |   -0.42 2121 |   -0.73 2400 |  -11.37 2613 |  Lehigh
2396  Dylan Faulkner            =  -1.15      369  |   +0.07 1605 |   -1.23 2797 |   -0.90 1644 |  Clemson
2397  Seifeldin Hendawy         =  -1.16      337  |   -0.13 1825 |   -1.03 2652 |  -10.58 2556 |  Winthrop
2398  SAM.SIMMONS               =  -1.16      139  |   -0.46 2159 |   -0.69 2375 |   -4.90 2026 |  Richmond
2399  Miikka Muurinen           =  -1.16      240  |   +0.12 1560 |   -1.28 2832 |   +6.09 1021 |  Arkansas
2400  Mateo Esmeraldo           =  -1.16      491  |   +0.26 1434 |   -1.42 2910 |   -8.80 2394 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Maurice Vassel            =  -1.16      148  |   -1.39 2867 |   +0.23 1397 |  -19.55 3044 |  N.C. Central
2402  Brandon Hardy             =  -1.16      342  |   -0.23 1930 |   -0.93 2580 |   -6.75 2203 |  Grambling
2403  ND Okafor                 =  -1.17      162  |   -1.44 2890 |   +0.28 1353 |   +2.94 1326 |  Mississippi St.
2404  Samuel Hincapie           =  -1.17      353  |   -0.05 1742 |   -1.11 2718 |   -7.08 2233 |  North Dakota
2405  Max Langenfeld            =  -1.17      324  |   -0.16 1855 |   -1.00 2639 |   -4.31 1970 |  Evansville
2406  Mayar Wol                 =  -1.17      157  |   -1.04 2626 |   -0.13 1779 |   -0.52 1614 |  Seton Hall
2407  Miles Goodman             =  -1.18      124  |   -0.23 1928 |   -0.95 2589 |   -9.20 2425 |  UT Arlington
2408  Kaleb Siler               =  -1.18      206  |   -1.08 2663 |   -0.10 1741 |   -5.83 2117 |  Middle Tenn.
2409  Hunter Carter             =  -1.18      188  |   -1.13 2702 |   -0.05 1696 |  -11.30 2608 |  Nicholls
2410  Landyn Colyer             =  -1.18      218  |   -1.43 2880 |   +0.25 1383 |   -6.20 2146 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  TJ Johnson                =  -1.18      355  |   -0.55 2223 |   -0.63 2297 |   -4.19 1959 |  VMI
2412  Jaylen Peterson           =  -1.18      373  |   -0.67 2314 |   -0.51 2169 |   -9.38 2443 |  Presbyterian
2413  Casmir Chavis             =  -1.19      354  |   -1.87 3071 |   +0.68  929 |   -1.02 1660 |  North Texas
2414  Jaden Newell              =  -1.19      138  |   +0.14 1546 |   -1.33 2857 |  -22.37 3120 |  Jacksonville
2415  Belal El Shakery          =  -1.19      143  |   -0.03 1709 |   -1.16 2747 |  -19.64 3048 |  Oakland
2416  Franck Emmou              =  -1.19      347  |   -0.20 1894 |   -0.99 2630 |   -2.20 1769 |  Tarleton St.
2417  Jahki Howard              =  -1.19      340  |   +0.62 1085 |   -1.81 3077 |  -14.12 2798 |  LIU
2418  Tomas Valentiny           =  -1.19      153  |   -1.71 3018 |   +0.52 1084 |   +1.29 1448 |  Stony Brook
2419  Justin Burns              =  -1.19      169  |   -1.14 2706 |   -0.06 1705 |   -1.47 1705 |  Drake
2420  Hunter Te Ratana          =  -1.20      192  |   -1.05 2640 |   -0.14 1799 |  -18.13 2999 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Peter Da Cruz             =  -1.20      180  |   -1.85 3064 |   +0.65  961 |  -10.88 2582 |  Hampton
2422  Sebastian Robinson        =  -1.21      226  |   +0.42 1285 |   -1.62 3011 |  -10.39 2531 |  A&M-Corpus Christi
2423  Adam Oumiddoch            =  -1.21      141  |   -0.11 1799 |   -1.10 2712 |   +2.30 1376 |  Villanova
2424  Johann Pautsch            =  -1.21      174  |   -0.17 1861 |   -1.04 2667 |  -13.55 2751 |  Southern Ind.
2425  Stephen Osei              =  -1.21      125  |   -1.10 2683 |   -0.11 1760 |  -16.64 2939 |  Monmouth
2426  Kerrington Kiel           =  -1.21      327  |   -0.09 1772 |   -1.13 2734 |   -6.95 2221 |  Troy
2427  Jaylon Johnson            =  -1.21      151  |   -1.37 2856 |   +0.16 1475 |  -12.29 2671 |  UNC Asheville
2428  Karon Boyd                =  -1.21      447  |   -0.45 2146 |   -0.76 2437 |   -7.70 2297 |  Mercer
2429  Kenyon Aguino             =  -1.22      130  |   -1.21 2763 |   -0.01 1651 |  -14.10 2796 |  Montana
2430  Treysen Eaglestaff        =  -1.22      201  |   +0.02 1673 |   -1.23 2801 |   -9.42 2448 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Lewis Walker              =  -1.22      171  |   +0.61 1092 |   -1.83 3085 |   +0.94 1483 |  UCF
2432  Hayden Wood               =  -1.22      266  |   +0.14 1541 |   -1.37 2875 |  -14.49 2825 |  Jacksonville
2433  Gage Howard               =  -1.23      144  |   -0.92 2539 |   -0.30 1957 |  -13.93 2780 |  Loyola Maryland
2434  Tony Duckett              =  -1.23      295  |   -0.23 1934 |   -1.00 2634 |   -6.65 2195 |  UC Riverside
2435  Carson Smith              =  -1.23      115  |   +0.29 1393 |   -1.52 2958 |  -14.57 2829 |  North Dakota St.
2436  Ben Ndour                 =  -1.23      248  |   -2.49 3198 |   +1.26  499 |  -20.53 3078 |  Florida A&M
2437  Jaylen Cross              =  -1.23      369  |   -0.18 1871 |   -1.05 2676 |   -5.06 2041 |  Coastal Carolina
2438  Ethan Greenberg           =  -1.23      233  |   +0.54 1152 |   -1.77 3063 |   -2.28 1780 |  Air Force
2439  Ja'Corey Lipkins          =  -1.23      293  |   -1.14 2704 |   -0.10 1742 |   -9.62 2465 |  UNC Asheville
2440  Sean Blake                =  -1.24      307  |   -1.33 2830 |   +0.09 1550 |   -9.25 2433 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Ousseynou Sambe           =  -1.24      172  |   -0.76 2387 |   -0.48 2139 |   -6.00 2126 |  UT Martin
2442  Carmelo Adkins            =  -1.24      370  |   -0.48 2169 |   -0.77 2442 |   -0.78 1637 |  Rice
2443  Deshaun Jackson Jr.       =  -1.25      341  |   -1.19 2745 |   -0.06 1708 |  -10.07 2502 |  South Carolina St.
2444  JaVar Daniel              =  -1.25      117  |   -0.36 2055 |   -0.88 2538 |  -10.06 2501 |  Tarleton St.
2445  Jordyn Kee                =  -1.25      172  |   -1.45 2893 |   +0.21 1426 |  -12.11 2662 |  Radford
2446  Gediminas Alisas          =  -1.25      249  |   +0.34 1351 |   -1.59 2988 |   -3.41 1876 |  SFA
2447  Carl Thompson III         =  -1.25      198  |   -0.84 2469 |   -0.41 2068 |   -9.36 2442 |  Purdue Fort Wayne
2448  Ahmad Henderson II        =  -1.25      258  |   -2.43 3190 |   +1.18  545 |   +0.18 1551 |  UIC
2449  Hunter Vaughn             =  -1.25      175  |   -1.22 2769 |   -0.03 1679 |   -9.13 2420 |  Western Ill.
2450  Trey Pettigrew            =  -1.25      170  |   -1.07 2656 |   -0.18 1837 |  -17.84 2988 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Jalen Kampen              =  -1.26      215  |   -0.37 2066 |   -0.88 2537 |  -11.34 2610 |  Central Mich.
2452  Kevin Kearney             =  -1.26      133  |   -0.46 2156 |   -0.80 2460 |  -12.85 2700 |  Manhattan
2453  Casey Jones               =  -1.26      146  |   -0.91 2529 |   -0.36 2009 |   -9.50 2458 |  Washington St.
2454  Kheni Briggs              =  -1.27      137  |   -0.53 2208 |   -0.73 2404 |  -17.52 2976 |  New Haven
2455  Anthony Isaac Jr.         =  -1.27      283  |   -0.91 2531 |   -0.36 2018 |   -9.07 2417 |  Purdue Fort Wayne
2456  Robert Cowherd            =  -1.27      257  |   -0.54 2215 |   -0.74 2408 |  -17.13 2958 |  ULM
2457  Shadrak Lasu              =  -1.28      196  |   -1.39 2865 |   +0.11 1526 |  -11.21 2604 |  Eastern Ky.
2458  Jace Posey                =  -1.28      361  |   -0.13 1820 |   -1.15 2741 |   -6.49 2178 |  UTRGV
2459  Quante Berry              =  -1.28      382  |   +0.59 1112 |   -1.86 3095 |   +0.08 1559 |  Lamar University
2460  Mekhi Fitts               =  -1.28      287  |   -1.27 2794 |   -0.01 1650 |   -9.80 2477 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Eric Mejia                =  -1.28      144  |   -0.82 2443 |   -0.46 2117 |   -7.77 2307 |  Fairfield
2462  Jalen Harper              =  -1.28      168  |   +0.11 1568 |   -1.40 2894 |   +0.75 1501 |  Rhode Island
2463  Mark Brown                =  -1.28      320  |   +0.00 1681 |   -1.29 2836 |  -10.08 2505 |  Utah Tech
2464  Jael Martin               =  -1.29      242  |   -1.02 2610 |   -0.27 1913 |   -5.37 2078 |  CSUN
2465  Talon Todd                =  -1.29      117  |   +0.28 1402 |   -1.57 2978 |   -9.14 2421 |  Austin Peay
2466  Niko Abusara              =  -1.29      213  |   -0.31 1999 |   -0.99 2625 |   -6.10 2132 |  Dartmouth
2467  Will Shortt               =  -1.30      201  |   -0.86 2483 |   -0.44 2102 |   -9.75 2474 |  Northern Ky.
2468  Torrey Brooks Jr          =  -1.30      297  |   -0.67 2309 |   -0.64 2304 |   -9.43 2450 |  Monmouth
2469  Garrett Shoemaker         =  -1.30      310  |   +1.05  757 |   -2.35 3190 |  -12.01 2656 |  Southeastern La.
2470  Drew Haffner              =  -1.31      163  |   -0.14 1835 |   -1.17 2758 |   -7.20 2249 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Dawson Baker              =  -1.31      110  |   -1.14 2714 |   -0.17 1821 |   +5.41 1091 |  BYU
2472  Daivion Traylor           =  -1.31      239  |   -0.32 2007 |   -0.99 2627 |  -13.07 2723 |  Western Ill.
2473  Gianni Cobb               =  -1.31      349  |   -1.97 3110 |   +0.66  955 |   -6.18 2139 |  SIUE
2474  Anthony Robinson          =  -1.31      318  |   +0.47 1225 |   -1.78 3066 |   +1.73 1418 |  Pepperdine
2475  Edouard Benoit            =  -1.31      299  |   -0.28 1978 |   -1.03 2657 |   -6.85 2212 |  Lehigh
2476  Kollin Tolbert            =  -1.31      110  |   -0.70 2333 |   -0.62 2289 |  -19.89 3058 |  East Texas A&M
2477  Junseok Yeo               =  -1.32      254  |   -2.05 3134 |   +0.73  893 |   +4.11 1219 |  Seattle U
2478  Anthony Parker            =  -1.32      359  |   -1.31 2819 |   -0.01 1652 |   -8.64 2381 |  Delaware St.
2479  Omer Suljanovic           =  -1.32      143  |   +0.09 1586 |   -1.41 2908 |   -2.00 1751 |  UC Davis
2480  Ray Cuevas                =  -1.32      229  |   -2.89 3229 |   +1.56  340 |   -5.28 2066 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Tanner Cuff               =  -1.33      228  |   -0.68 2324 |   -0.64 2318 |   +0.35 1538 |  Hawaii
2482  Binael Basil              =  -1.33      197  |   -1.14 2712 |   -0.19 1842 |  -12.54 2687 |  A&M-Corpus Christi
2483  Cam Cole                  =  -1.33      334  |   -1.86 3066 |   +0.53 1075 |   -9.22 2426 |  Navy
2484  Andre Mills               =  -1.33      252  |   -0.35 2047 |   -0.98 2614 |   +1.10 1469 |  Maryland
2485  Jinup Dobuol              =  -1.33      145  |   -1.73 3021 |   +0.39 1199 |  -14.39 2819 |  Monmouth
2486  Kevin McCarthy            =  -1.34      229  |   +0.26 1430 |   -1.59 2993 |  -10.57 2553 |  Army West Point
2487  Villiam Garcia Adsten     =  -1.34      153  |   -1.82 3055 |   +0.48 1126 |  -13.33 2738 |  Maine
2488  Cameron McNamee           =  -1.34      275  |   +0.38 1326 |   -1.72 3049 |   -3.87 1926 |  Dartmouth
2489  Nassim Mashhour           =  -1.34      478  |   +0.32 1376 |   -1.66 3025 |  -16.49 2931 |  Oakland
2490  Tristan Gross             =  -1.35      349  |   -1.72 3019 |   +0.37 1229 |  -10.07 2504 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Jacob Taylor              =  -1.35      398  |   -1.48 2905 |   +0.13 1509 |   -4.60 2000 |  Charleston So.
2492  Alex Cotton               =  -1.35      262  |   -1.57 2945 |   +0.22 1414 |   -4.52 1994 |  Howard
2493  Marcus Banks              =  -1.35      349  |   -0.96 2561 |   -0.40 2051 |  -11.47 2618 |  The Citadel
2494  Abdullah Amzil            =  -1.35      212  |   -1.09 2676 |   -0.26 1907 |  -13.61 2759 |  Loyola Maryland
2495  Ebenezer Ogoh             =  -1.35      118  |   -1.05 2636 |   -0.31 1959 |  -24.43 3153 |  UMES
2496  Chip Brunt                =  -1.36      108  |   -1.35 2837 |   -0.01 1653 |  -23.37 3135 |  Jackson St.
2497  Cam McDaniels             =  -1.36      242  |   -0.34 2026 |   -1.02 2649 |   +2.31 1375 |  UTEP
2498  TRE.BLASSINGAME           =  -1.36      240  |   -1.20 2757 |   -0.16 1814 |   -8.01 2330 |  William & Mary
2499  Noah Collier              =  -1.36      310  |   -0.52 2196 |   -0.84 2501 |   -7.13 2240 |  La Salle
2500  Dante Kearse              =  -1.36      266  |   -0.01 1698 |   -1.35 2868 |   -8.41 2354 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Maleek Arington           =  -1.37      242  |   -0.21 1909 |   -1.16 2744 |   +3.68 1253 |  Seattle U
2502  Samu Adler                =  -1.37      273  |   -1.38 2861 |   +0.01 1629 |   +1.77 1414 |  Butler
2503  Zach Matulu               =  -1.39      373  |   -0.32 2012 |   -1.06 2689 |   -9.66 2466 |  UAlbany
2504  Christian Jones           =  -1.39      371  |   -0.41 2109 |   -0.98 2613 |   -4.53 1995 |  UMass Lowell
2505  Bukky Oboye               =  -1.39      240  |   +0.10 1577 |   -1.49 2944 |   +6.91  950 |  Auburn
2506  PJ Farmer                 =  -1.39      215  |   -0.05 1741 |   -1.34 2866 |  -11.42 2616 |  Southeast Mo. St.
2507  Dwayne Wimbley, Jr.       =  -1.40      395  |   -1.55 2937 |   +0.15 1488 |   -2.30 1784 |  Massachusetts
2508  Justin McCarter           =  -1.40      221  |   -0.51 2188 |   -0.89 2545 |  -10.57 2554 |  Eastern Ky.
2509  Clarence Payia            =  -1.40      115  |   -0.59 2258 |   -0.80 2471 |  -14.22 2808 |  Green Bay
2510  Baasil Saunders           =  -1.40      315  |   -1.76 3032 |   +0.36 1250 |  -15.35 2870 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  CJ Jones                  =  -1.40      430  |   -1.70 3010 |   +0.30 1331 |   -1.21 1684 |  Pacific
2512  Makai Kvamme              =  -1.40      357  |   -0.42 2113 |   -0.98 2621 |  -10.76 2575 |  Western Ill.
2513  Patrick McDonough         =  -1.40      105  |   -0.89 2505 |   -0.52 2172 |   -9.91 2492 |  Army West Point
2514  Steven Reynolds III       =  -1.40      222  |   -1.16 2731 |   -0.24 1886 |  -10.27 2518 |  California Baptist
2515  Saxton Simley             =  -1.41      177  |   -1.05 2638 |   -0.36 2006 |   -7.00 2226 |  N.C. A&T
2516  Chamberlain Burgess       =  -1.41      244  |   -0.82 2449 |   -0.59 2252 |  -14.57 2830 |  Weber St.
2517  Junior Sileu              =  -1.41      106  |   -0.84 2465 |   -0.57 2224 |  -19.65 3049 |  Nicholls
2518  Bryce Adams               =  -1.41      132  |   -0.86 2489 |   -0.55 2201 |  -19.52 3043 |  South Carolina St.
2519  Thomas Duchamp            =  -1.42      246  |   -1.52 2928 |   +0.11 1533 |  -12.93 2706 |  East Texas A&M
2520  Rich Brisco               =  -1.42      326  |   -1.21 2764 |   -0.20 1858 |  -14.93 2851 |  Rider


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Jordan Cain               =  -1.42      111  |   -1.91 3082 |   +0.49 1117 |  -13.81 2769 |  Western Ill.
2522  Collin Kuhl               =  -1.42      286  |   +0.45 1247 |   -1.86 3096 |  -16.54 2934 |  Stetson
2523  Jalik Dunkley             =  -1.42      338  |   -0.65 2294 |   -0.77 2445 |  -11.95 2652 |  Robert Morris
2524  Dehrio McCaskill          =  -1.42      252  |   -1.08 2662 |   -0.34 1988 |   -7.47 2276 |  SIUE
2525  Travis Torain             =  -1.42      404  |   +0.37 1331 |   -1.79 3071 |  -12.48 2682 |  FDU
2526  Brock Scholl              =  -1.42      164  |   -1.16 2728 |   -0.26 1909 |  -14.83 2845 |  Omaha
2527  Eddie Placer              =  -1.42      328  |   +0.18 1512 |   -1.60 2995 |   -8.71 2389 |  North Florida
2528  Kam Martin                =  -1.42      390  |   -0.26 1963 |   -1.16 2750 |   -6.55 2183 |  Denver
2529  Makhai Valentine          =  -1.42      331  |   -0.95 2553 |   -0.48 2136 |   +7.74  874 |  George Mason
2530  Cam Gillus                =  -1.43      461  |   -2.02 3124 |   +0.59 1017 |   -2.15 1765 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Tom Beattie               =  -1.43      184  |   +0.05 1635 |   -1.48 2934 |   -9.76 2475 |  UC San Diego
2532  Travelle Bryson           =  -1.44      163  |   -0.43 2133 |   -1.01 2641 |  -13.10 2724 |  Western Caro.
2533  Will Lovings-Watts        =  -1.44      359  |   +0.58 1117 |   -2.02 3133 |  -13.96 2783 |  Chicago St.
2534  Greyson Uelmen            =  -1.44      386  |   -0.20 1898 |   -1.24 2810 |   -7.59 2287 |  UNI
2535  Justin Menard             =  -1.44      248  |   -0.70 2336 |   -0.74 2414 |   -2.27 1779 |  Colorado St.
2536  Ryan Abelman              =  -1.44      332  |   +0.72  986 |   -2.16 3162 |  -13.55 2752 |  Northern Ariz.
2537  Jamil Miller              =  -1.45      313  |   -0.87 2495 |   -0.57 2225 |  -11.96 2654 |  Eastern Wash.
2538  Isaiah Campbell-Finch     =  -1.45      206  |   -0.65 2290 |   -0.80 2464 |   -7.71 2302 |  Samford
2539  Phoenix Gill              =  -1.45      271  |   -1.20 2758 |   -0.25 1890 |   -6.21 2147 |  Northwestern
2540  De'Undrae Perteete        =  -1.45      198  |   -1.03 2617 |   -0.42 2077 |   -9.82 2480 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Langston Hackworth        =  -1.46      113  |   -0.65 2293 |   -0.81 2474 |  -15.50 2878 |  Presbyterian
2542  Halon Rawlins             =  -1.46      294  |   -0.93 2545 |   -0.54 2192 |   -2.44 1796 |  Fairfield
2543  Aidan Braccia             =  -1.47      133  |   -0.90 2514 |   -0.57 2220 |   -5.22 2058 |  San Francisco
2544  Mason Watkins             =  -1.47      352  |   -1.80 3050 |   +0.34 1280 |  -10.46 2540 |  North Florida
2545  Jayden Wright             =  -1.47      255  |   -0.74 2370 |   -0.73 2398 |  -16.61 2936 |  Eastern Ill.
2546  Babacar Sane              =  -1.47      160  |   -0.23 1929 |   -1.24 2806 |   +2.00 1400 |  St. John's (NY)
2547  Jerry Ashley Jr.          =  -1.47      297  |   -1.03 2620 |   -0.43 2087 |   -8.70 2387 |  Navy
2548  Arius Alijosius           =  -1.47      313  |   -1.91 3086 |   +0.44 1160 |  -12.13 2663 |  Holy Cross
2549  Yaniel Rivera             =  -1.47      292  |   -1.47 2901 |   +0.00 1639 |   -6.12 2133 |  Abilene Christian
2550  Rashaad Williams          =  -1.48      275  |   -1.09 2669 |   -0.39 2037 |   -5.37 2079 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Xavier Abreu              =  -1.48      276  |   -0.28 1972 |   -1.20 2782 |   -3.40 1875 |  Col. of Charleston
2552  Mohamed Diakite           =  -1.48      421  |   +0.57 1128 |   -2.05 3138 |  -11.68 2629 |  East Texas A&M
2553  Trey Perry                =  -1.48      386  |   -0.92 2541 |   -0.56 2210 |   -6.40 2168 |  Coastal Carolina
2554  Kaan Onat                 =  -1.48      193  |   -1.34 2833 |   -0.14 1794 |   -5.13 2048 |  UT Martin
2555  Antonio Shannon           =  -1.48      221  |   -0.25 1946 |   -1.24 2805 |   -8.60 2371 |  Grambling
2556  Ryan Zan                  =  -1.48      418  |   -0.83 2453 |   -0.66 2336 |   -7.27 2256 |  New Hampshire
2557  Anthony Finkley           =  -1.49      307  |   -1.06 2647 |   -0.43 2084 |   -8.25 2343 |  La Salle
2558  Hermann Koffi             =  -1.49      119  |   -0.65 2291 |   -0.84 2495 |   -8.67 2385 |  App State
2559  Isaiah Dorceus            =  -1.49      200  |   -0.92 2542 |   -0.56 2218 |  -16.30 2919 |  Milwaukee
2560  Brandin Cummings          =  -1.49      176  |   -0.43 2129 |   -1.06 2685 |   -4.84 2019 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Chris Lockett Jr.         =  -1.49      384  |   -0.28 1986 |   -1.21 2788 |   -5.86 2121 |  Jacksonville St.
2562  Iverson King              =  -1.49      179  |   -0.46 2147 |   -1.04 2665 |  -10.71 2567 |  Presbyterian
2563  Malik Johnson             =  -1.50      114  |   -0.47 2165 |   -1.03 2654 |  -17.72 2984 |  Idaho St.
2564  Isaiah Manning            =  -1.50      246  |   -1.49 2912 |   -0.01 1654 |   -9.89 2490 |  Western Caro.
2565  Lyndell Buckingham Jr.    =  -1.50      183  |   -0.29 1988 |   -1.21 2789 |  -20.61 3083 |  Jacksonville
2566  Davee Flowers             =  -1.51      166  |   -0.22 1920 |   -1.29 2839 |  -15.61 2882 |  Western Ill.
2567  Teshaun Steele            =  -1.51      407  |   -1.37 2849 |   -0.14 1796 |  -13.47 2745 |  New Haven
2568  Nehemiah Reedus           =  -1.51      136  |   -1.65 2990 |   +0.14 1497 |  -17.98 2991 |  Delaware St.
2569  Leandro Gysel             =  -1.51      309  |   -1.34 2834 |   -0.16 1819 |  -11.80 2641 |  Le Moyne
2570  Elton Smith               =  -1.51      128  |   -0.89 2504 |   -0.62 2290 |   -8.44 2356 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Najimi George             =  -1.51      137  |   -0.84 2468 |   -0.67 2352 |  -10.38 2530 |  Samford
2572  N'famara Dabo             =  -1.51      357  |   -1.32 2825 |   -0.19 1848 |   -2.58 1805 |  Brown
2573  Michael Montano           =  -1.52      148  |   -0.42 2123 |   -1.09 2702 |  -18.27 3006 |  Southern Miss.
2574  Reece Robinson            =  -1.52      181  |   +0.00 1682 |   -1.52 2956 |   -5.33 2074 |  North Texas
2575  Justin Payne              =  -1.52      111  |   -1.25 2788 |   -0.27 1918 |  -18.09 2995 |  Morehead St.
2576  Camaren Sparrow           =  -1.52      410  |   -1.57 2944 |   +0.05 1591 |  -14.84 2846 |  Coppin St.
2577  Dylan Anderson            =  -1.52      127  |   -0.75 2383 |   -0.77 2440 |  -21.67 3104 |  Northern Ariz.
2578  Fontaine Williams, Jr.    =  -1.52      332  |   -1.07 2657 |   -0.45 2107 |  -12.72 2693 |  Southeast Mo. St.
2579  Jamias Ferere             =  -1.52      220  |   +0.67 1033 |   -2.19 3166 |  -17.17 2961 |  Gardner-Webb
2580  Yohandry Ortiz            =  -1.53      157  |   -0.28 1985 |   -1.24 2809 |  -19.16 3033 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Brendan Johnson           =  -1.53      506  |   -0.79 2423 |   -0.73 2405 |  -15.43 2873 |  Coppin St.
2582  Chris Walker              =  -1.53      330  |   -1.14 2705 |   -0.40 2050 |  -15.04 2859 |  Norfolk St.
2583  Jaquan Johnson            =  -1.53      233  |   -0.82 2447 |   -0.71 2389 |   +8.26  829 |  Iowa St.
2584  Naas Cunningham           =  -1.53      254  |   -0.60 2261 |   -0.94 2582 |   -7.69 2295 |  Jacksonville St.
2585  Malek Archie              =  -1.54      153  |   -0.90 2524 |   -0.63 2301 |  -18.33 3009 |  Lindenwood
2586  AJ Abrams                 =  -1.54      293  |   -1.19 2750 |   -0.34 1989 |  -26.02 3181 |  Mississippi Val.
2587  Larry Hughes II           =  -1.54      275  |   -1.68 3001 |   +0.14 1496 |  -10.18 2513 |  Sacramento St.
2588  D'Andre Harrison          =  -1.54      231  |   -0.99 2583 |   -0.55 2207 |  -13.83 2771 |  Loyola Maryland
2589  Kaiden Myers              =  -1.54      141  |   -0.46 2155 |   -1.08 2697 |   -4.66 2004 |  Rice
2590  JT Rock                   =  -1.54      112  |   -0.42 2119 |   -1.12 2731 |   -9.19 2424 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Mateen Rafiq              =  -1.54      263  |   -0.36 2054 |   -1.18 2770 |   -3.55 1889 |  Cornell
2592  Kyle Pock                 =  -1.55      110  |   -0.82 2445 |   -0.73 2395 |  -12.29 2670 |  UNI
2593  Malachi Brown             =  -1.55      297  |   -1.23 2774 |   -0.32 1971 |   -9.87 2487 |  Western Caro.
2594  Mobi Ikegwuruka           =  -1.55      165  |   -0.39 2084 |   -1.16 2748 |  -10.77 2576 |  Troy
2595  Rajan Roberts             =  -1.55      181  |   -0.21 1908 |   -1.34 2867 |   -1.13 1675 |  Valparaiso
2596  Tycen McDaniels           =  -1.56      228  |   -0.78 2408 |   -0.78 2449 |   -9.03 2411 |  UT Arlington
2597  Curtis Stinson Jr.        =  -1.56      311  |   -1.04 2622 |   -0.53 2187 |  -14.85 2847 |  Cleveland St.
2598  Aidan Able                =  -1.57      402  |   -1.36 2844 |   -0.21 1862 |  -11.96 2653 |  UMBC
2599  Vinny Sigona              =  -1.57      261  |   -0.67 2310 |   -0.90 2554 |  -18.82 3026 |  Canisius
2600  Jordan Mathews            =  -1.57      181  |   -1.27 2799 |   -0.30 1948 |  -13.48 2746 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Ethan Duncan              =  -1.57      241  |   -0.68 2318 |   -0.89 2547 |   -8.99 2409 |  California Baptist
2602  Gavin Welch               =  -1.57      319  |   -0.54 2219 |   -1.03 2658 |  -17.61 2981 |  Eastern Ill.
2603  Yesan Warren              =  -1.58      157  |   -1.16 2725 |   -0.43 2083 |  -14.74 2839 |  Southern Ind.
2604  Antoine Shannon           =  -1.58      152  |   -0.97 2576 |   -0.61 2280 |  -14.43 2822 |  Grambling
2605  Ian Imegwu                =  -1.59      121  |   -0.68 2323 |   -0.90 2559 |   -9.26 2434 |  Cornell
2606  Wyatt Triestman           =  -1.59      154  |   -1.86 3070 |   +0.28 1354 |  -13.24 2733 |  Maine
2607  Vasileious Pourlidas      =  -1.59      217  |   +0.75  967 |   -2.34 3189 |   -6.55 2184 |  N.C. A&T
2608  Mason Blackwood           =  -1.59      209  |   -1.05 2642 |   -0.53 2190 |   -1.10 1671 |  St. Bonaventure
2609  Bobby Cannon              =  -1.59      214  |   -0.78 2405 |   -0.81 2478 |  -28.18 3200 |  Alcorn
2610  Stef van Bussel           =  -1.59      242  |   -1.22 2767 |   -0.37 2028 |   -8.02 2331 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Andre Ngomabie            =  -1.59      162  |   -1.18 2744 |   -0.41 2064 |  -11.90 2649 |  South Carolina St.
2612  T'Johnn Brown             =  -1.59      149  |   -0.84 2467 |   -0.75 2422 |  -11.91 2650 |  UTRGV
2613  Logan Threatt             =  -1.59      156  |   -0.53 2209 |   -1.06 2684 |  -11.07 2597 |  Denver
2614  Isaiah Carroll            =  -1.59      153  |   -1.50 2918 |   -0.09 1739 |   -8.64 2380 |  Penn
2615  Matar Diop                =  -1.60      121  |   -0.99 2585 |   -0.61 2278 |  -20.41 3074 |  Lindenwood
2616  Ryan Bewley               =  -1.60      223  |   -1.11 2690 |   -0.49 2145 |  -17.55 2977 |  LIU
2617  Armonii Benjamin          =  -1.60      106  |   -0.77 2396 |   -0.83 2490 |  -29.83 3212 |  Southern U.
2618  Christian Barnes          =  -1.60      136  |   -0.83 2461 |   -0.77 2441 |  -18.00 2992 |  South Carolina St.
2619  Ryan Tolliver             =  -1.60      206  |   -0.84 2471 |   -0.76 2436 |  -10.69 2566 |  Northern Ky.
2620  Will Mortimore            =  -1.61      152  |   +0.20 1495 |   -1.80 3074 |   -8.47 2359 |  Col. of Charleston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Omer Hamama               =  -1.61      162  |   -0.37 2056 |   -1.24 2807 |  -14.29 2813 |  Eastern Ky.
2622  Marcus Wilson             =  -1.61      277  |   -0.75 2381 |   -0.86 2515 |  -10.27 2519 |  Sacramento St.
2623  Cam Lowe                  =  -1.62      370  |   +1.63  421 |   -3.25 3251 |   -8.31 2347 |  Wofford
2624  Alfredo Addesa            =  -1.62      116  |   -0.41 2105 |   -1.21 2786 |  -14.96 2853 |  Lehigh
2625  Chol Machot               =  -1.62      172  |   -1.47 2899 |   -0.15 1808 |   -1.66 1726 |  Georgetown
2626  Doyel Cockrill III        =  -1.63      350  |   -1.01 2601 |   -0.62 2286 |  -11.78 2640 |  Nicholls
2627  Deke Thompson             =  -1.63      356  |   -0.92 2540 |   -0.71 2382 |  -11.68 2628 |  Omaha
2628  Clayton Mpiana            =  -1.63      177  |   -0.53 2207 |   -1.10 2709 |  -16.65 2940 |  Montana
2629  Daniil Glazkov            =  -1.63      113  |   -1.52 2926 |   -0.11 1762 |  -13.89 2776 |  Vermont
2630  Rashaad Davis             =  -1.63      295  |   +0.02 1665 |   -1.66 3022 |  -15.08 2861 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Jon Mani                  =  -1.63      301  |   -1.80 3049 |   +0.17 1467 |   -9.90 2491 |  UNC Greensboro
2632  Rayzhon Bergersen         =  -1.64      172  |   -1.12 2700 |   -0.51 2168 |   +1.12 1466 |  Boise St.
2633  Yvens Paul                =  -1.64      188  |   -0.66 2306 |   -0.97 2609 |  -14.98 2855 |  Eastern Ky.
2634  Darius Carr               =  -1.64      157  |   -1.48 2903 |   -0.16 1815 |  -12.52 2685 |  UTRGV
2635  AJ Patterson              =  -1.64      189  |   -0.97 2573 |   -0.67 2349 |   -4.85 2020 |  Air Force
2636  Jess Esso Essis           =  -1.64      312  |   -0.82 2451 |   -0.82 2481 |  -11.51 2620 |  Cal Poly
2637  Amont'e Allen-Johnson     =  -1.64      347  |   -0.27 1967 |   -1.38 2880 |  -10.75 2572 |  USC Upstate
2638  Martins Kilups            =  -1.64      150  |   +0.07 1613 |   -1.71 3044 |  -14.38 2818 |  Oral Roberts
2639  Sublime Gbiegba           =  -1.65      200  |   -0.19 1892 |   -1.45 2928 |   -8.97 2408 |  Vermont
2640  Zion Stanford             =  -1.65      348  |   -1.15 2720 |   -0.50 2157 |   -1.15 1677 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Brady Kennison            =  -1.65      110  |   -0.35 2046 |   -1.30 2843 |  -16.28 2915 |  Idaho
2642  Griffin Barrouk           =  -1.65      410  |   +0.99  793 |   -2.64 3229 |   -8.63 2378 |  Sacred Heart
2643  Latif Diouf               =  -1.65      255  |   -0.58 2251 |   -1.07 2691 |   -3.63 1897 |  Kent St.
2644  RJ Smith                  =  -1.66      194  |   -1.80 3047 |   +0.14 1493 |  -11.21 2605 |  La Salle
2645  Marquintez Dixon          =  -1.66      159  |   -0.90 2519 |   -0.75 2425 |  -21.77 3108 |  Alabama St.
2646  Daeshun Ruffin            =  -1.66      270  |   -2.08 3142 |   +0.42 1181 |  -25.29 3171 |  Jackson St.
2647  Kam Wylie                 =  -1.66      164  |   -1.03 2618 |   -0.63 2298 |  -18.17 3002 |  Rider
2648  Jeremiah Hammond          =  -1.66      211  |   +0.15 1532 |   -1.82 3082 |  -13.50 2748 |  Northern Colo.
2649  Antoine Almuttar          =  -1.67      312  |   -0.61 2269 |   -1.05 2682 |   -8.59 2368 |  Northwestern St.
2650  Stephen Williams          =  -1.67      303  |   +0.14 1544 |   -1.81 3078 |   -6.13 2135 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Jaden Vance               =  -1.67      161  |   +0.13 1555 |   -1.80 3073 |  -13.60 2758 |  UC San Diego
2652  Mike Evbagharu            =  -1.67      276  |   -0.27 1971 |   -1.40 2896 |  -13.11 2725 |  North Ala.
2653  Kade Speckman             =  -1.67      139  |   -1.60 2964 |   -0.07 1719 |  -15.81 2892 |  Indiana St.
2654  Damarion Bonds            =  -1.67      215  |   -0.93 2546 |   -0.74 2409 |  -20.99 3091 |  Alabama St.
2655  TJ.COPE                   =  -1.67      296  |   -1.46 2896 |   -0.21 1865 |   -7.50 2277 |  Tarleton St.
2656  Joe Hurlburt              =  -1.68      336  |   -0.10 1787 |   -1.58 2984 |  -13.00 2717 |  The Citadel
2657  Darryl Simmons II         =  -1.68      122  |   -1.01 2606 |   -0.67 2346 |   -3.57 1891 |  Villanova
2658  Chris Morgan              =  -1.68      203  |   -1.02 2611 |   -0.66 2340 |  -10.91 2584 |  Purdue Fort Wayne
2659  Caden Harris              =  -1.68      241  |   -0.84 2466 |   -0.85 2507 |  -13.66 2763 |  North Ala.
2660  Jasir Rencher             =  -1.69      118  |   -1.09 2674 |   -0.59 2256 |   -5.63 2102 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Robert Hinton             =  -1.69      362  |   -0.50 2181 |   -1.19 2776 |   -9.74 2471 |  Harvard
2662  Hunter Caldwell           =  -1.69      230  |   -0.51 2191 |   -1.18 2766 |  -12.69 2692 |  Northern Colo.
2663  Jaelon Germany            =  -1.69      351  |   -1.09 2668 |   -0.60 2271 |  -13.12 2728 |  Holy Cross
2664  Ismail Habib              =  -1.69      438  |   -1.33 2829 |   -0.36 2019 |  -15.81 2891 |  UIW
2665  Justin Redmond            =  -1.69      344  |   -0.54 2211 |   -1.16 2745 |  -12.54 2686 |  West Ga.
2666  Kjay Bradley              =  -1.69      317  |   -1.19 2747 |   -0.51 2164 |   -1.28 1689 |  CSU Bakersfield
2667  Deuce Jones               =  -1.70      381  |   -0.71 2346 |   -0.99 2628 |   -2.90 1833 |  UAB
2668  Spencer Elliott           =  -1.70      149  |   -1.14 2716 |   -0.56 2211 |   -2.03 1752 |  UNCW
2669  Jack Smiley               =  -1.70      359  |   -0.44 2138 |   -1.26 2819 |   -4.40 1982 |  Belmont
2670  Parby Kabamba             =  -1.70      143  |   -0.59 2252 |   -1.12 2723 |  -14.10 2797 |  Radford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Ahmed Nedal Abdelrahman   =  -1.71      194  |   -0.10 1798 |   -1.60 2998 |  -21.87 3110 |  Texas Southern
2672  Delyle Williams           =  -1.71      247  |   -0.86 2482 |   -0.85 2511 |  -21.71 3106 |  Jackson St.
2673  Kyle Grill                =  -1.71      155  |   -2.04 3133 |   +0.33 1285 |   -8.52 2363 |  Bradley
2674  SIMMMARTEN.SAADI          =  -1.71      167  |   -0.08 1769 |   -1.63 3013 |  -11.88 2648 |  Central Ark.
2675  Marcus Eaves              =  -1.71      204  |   +0.54 1148 |   -2.26 3176 |  -14.10 2793 |  Southeast Mo. St.
2676  Malik Olafioye            =  -1.72      162  |   -1.17 2734 |   -0.55 2202 |  -16.34 2921 |  Chicago St.
2677  Semaj Carter              =  -1.72      118  |   -1.12 2695 |   -0.60 2261 |  -19.68 3051 |  Montana
2678  Trey Simpson              =  -1.72      151  |   -1.58 2953 |   -0.14 1797 |   -7.96 2328 |  Kennesaw St.
2679  Ben Eisendrath            =  -1.72      326  |   -0.71 2342 |   -1.01 2644 |   -9.59 2462 |  Harvard
2680  Bryce Eaton               =  -1.72      314  |   -1.93 3092 |   +0.21 1423 |   -9.31 2437 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Fazl Oshodi               =  -1.72      179  |   -0.66 2301 |   -1.06 2687 |   -4.22 1961 |  Marshall
2682  Seth Brown                =  -1.72      315  |   -1.59 2958 |   -0.14 1787 |  -17.55 2978 |  Gardner-Webb
2683  Miles Klapper             =  -1.73      331  |   +0.04 1645 |   -1.77 3062 |   -7.45 2273 |  Idaho
2684  Joven Dulay               =  -1.73      147  |   -0.45 2140 |   -1.28 2830 |  -15.69 2885 |  Idaho St.
2685  Robbie Long III           =  -1.73      243  |   -1.23 2776 |   -0.50 2159 |  -12.03 2658 |  Loyola Maryland
2686  Kenneth Chime             =  -1.73      344  |   -0.34 2032 |   -1.39 2891 |  -13.58 2757 |  West Ga.
2687  Cian Medley               =  -1.74      441  |   -1.29 2808 |   -0.45 2103 |   -4.28 1966 |  East Carolina
2688  Melvin Bell Jr.           =  -1.74      415  |   +0.41 1293 |   -2.15 3160 |   -8.28 2344 |  North Dakota St.
2689  Courtney Wallace          =  -1.74      287  |   -1.35 2843 |   -0.39 2043 |   -9.38 2444 |  Yale
2690  Jon Carroll               =  -1.74      382  |   -0.66 2303 |   -1.08 2698 |   -3.10 1853 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Darius Kane               =  -1.74      262  |   -1.25 2790 |   -0.49 2154 |  -18.99 3030 |  N.C. Central
2692  Duor Duor                 =  -1.75      236  |   -1.17 2736 |   -0.57 2222 |  -18.65 3020 |  N.C. Central
2693  Xander Alarie             =  -1.75      228  |   -1.01 2594 |   -0.74 2413 |   -7.54 2283 |  Bradley
2694  Camarion Bead             =  -1.75      117  |   -0.98 2580 |   -0.77 2444 |  -16.00 2897 |  Central Ark.
2695  Isaiah Alexander          =  -1.75      363  |   -0.75 2382 |   -1.00 2637 |   -6.79 2206 |  West Florida
2696  Derek Edmond              =  -1.75      366  |   -1.79 3045 |   +0.04 1598 |  -10.82 2577 |  USC Upstate
2697  Wilguens Junior Exacte    =  -1.76      386  |   -0.78 2407 |   -0.98 2612 |  -12.44 2680 |  Mount St. Mary's
2698  Redd Thompson Jr.         =  -1.76      437  |   -0.83 2462 |   -0.92 2577 |  -11.73 2636 |  Mount St. Mary's
2699  Akira Jacobs              =  -1.76      247  |   -0.18 1872 |   -1.57 2977 |   -0.05 1576 |  Fordham
2700  Cam Estevez               =  -1.76      274  |   -1.71 3017 |   -0.05 1697 |  -19.50 3042 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Eli Pippins               =  -1.76      374  |   -1.49 2914 |   -0.27 1922 |  -25.46 3175 |  Mississippi Val.
2702  Jalen Calloway            =  -1.76      281  |   -0.48 2168 |   -1.29 2837 |  -16.26 2914 |  Eastern Ill.
2703  Jackson Furman            =  -1.76      363  |   -1.06 2652 |   -0.70 2379 |  -12.76 2696 |  Southeastern La.
2704  Tyler Wagner              =  -1.76      233  |   -0.62 2273 |   -1.14 2738 |  -11.82 2643 |  North Dakota
2705  Luke Soden                =  -1.77      332  |   +0.10 1583 |   -1.87 3097 |  -12.08 2659 |  Bucknell
2706  Gabrielius Bubnys         =  -1.77      169  |   -0.03 1713 |   -1.74 3056 |   -8.31 2348 |  UT Martin
2707  KHALI.HORTON              =  -1.77      116  |   -0.34 2035 |   -1.43 2917 |  -25.10 3166 |  Morgan St.
2708  Christian Winborne        =  -1.77      199  |   -0.39 2082 |   -1.38 2886 |  -12.39 2676 |  Nicholls
2709  Joshua Ingram             =  -1.77      334  |   -0.37 2061 |   -1.41 2903 |   -7.94 2324 |  Lehigh
2710  Jaylen Wharton            =  -1.78      140  |   -0.83 2452 |   -0.95 2590 |  -31.03 3218 |  Prairie View


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  KJ Greene                 =  -1.78      463  |   -0.61 2271 |   -1.16 2752 |   -1.60 1716 |  Tulane
2712  Jordan Blair              =  -1.78      139  |   -2.14 3155 |   +0.37 1236 |  -16.17 2909 |  Missouri St.
2713  Jadin Collins-Roberts     =  -1.78      374  |   -2.06 3140 |   +0.29 1346 |   -8.51 2361 |  Marist
2714  Duane Thompson            =  -1.78      326  |   -0.87 2492 |   -0.91 2565 |  -10.57 2552 |  Bryant
2715  John Awoke                =  -1.78      163  |   -0.30 1995 |   -1.48 2935 |  -13.27 2735 |  Morgan St.
2716  Leroy Kelly IV            =  -1.79      368  |   -1.32 2822 |   -0.47 2128 |   -5.75 2112 |  Tarleton St.
2717  Andrej Acimovic           =  -1.79      219  |   -0.56 2234 |   -1.22 2793 |  -13.67 2765 |  Missouri St.
2718  Max Green                 =  -1.79      296  |   -0.95 2551 |   -0.84 2498 |   -3.73 1909 |  Col. of Charleston
2719  Reece Hagy                =  -1.80      105  |   -1.25 2791 |   -0.55 2203 |  -13.02 2718 |  IU Indy
2720  Aaron Sievert             =  -1.80      106  |   -1.23 2773 |   -0.58 2237 |  -13.56 2755 |  Lafayette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  K'Jei Parker              =  -1.81      180  |   -1.52 2924 |   -0.29 1946 |   -9.73 2470 |  Ball St.
2722  Matheo Coffi              =  -1.81      364  |   -1.25 2785 |   -0.57 2219 |  -11.76 2639 |  NJIT
2723  Vasean Allette            =  -1.81      247  |   -0.95 2557 |   -0.86 2517 |  -16.05 2901 |  LIU
2724  Sean Griffin              =  -1.82      149  |   -0.77 2397 |   -1.05 2673 |  -14.29 2814 |  Navy
2725  Jordyn Buchanan           =  -1.82      206  |   -1.67 2996 |   -0.15 1807 |   -7.37 2267 |  East Carolina
2726  Quincy Allen              =  -1.82      347  |   -0.78 2409 |   -1.04 2666 |  -13.37 2739 |  Southeastern La.
2727  Nasir Muhammad            =  -1.82      331  |   -1.56 2941 |   -0.27 1915 |   -8.21 2339 |  Delaware St.
2728  Drew Harris               =  -1.83      320  |   -1.43 2881 |   -0.39 2049 |   -4.27 1964 |  Howard
2729  Zion Wilburn              =  -1.83      153  |   -0.91 2537 |   -0.91 2569 |   -6.86 2214 |  Georgia St.
2730  Jahni Summers             =  -1.83      355  |   -0.94 2547 |   -0.89 2543 |   -5.62 2100 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Brandon McCreesh          =  -1.83      397  |   -1.69 3006 |   -0.14 1793 |  -17.22 2968 |  UIW
2732  Noah Shelby               =  -1.83      314  |   +0.08 1597 |   -1.92 3112 |   -7.35 2266 |  UT Arlington
2733  Sadiku Ibine Ayo          =  -1.83      230  |   -0.46 2149 |   -1.38 2879 |   -8.54 2364 |  Iona
2734  Fidel Rotta               =  -1.83      260  |   -0.19 1879 |   -1.65 3018 |   -9.25 2431 |  Niagara
2735  Andrew Crawford           =  -1.84      275  |   -0.97 2569 |   -0.87 2527 |  -13.41 2743 |  Northern Colo.
2736  David Simonovic           =  -1.84      226  |   -0.17 1857 |   -1.67 3033 |   -7.53 2279 |  Drexel
2737  Ollie Engen               =  -1.84      534  |   -1.28 2803 |   -0.56 2213 |   -8.61 2377 |  UAlbany
2738  Jaden Slaughter           =  -1.85      326  |   -0.57 2243 |   -1.27 2828 |  -10.09 2506 |  Sacred Heart
2739  Jasteven Walker           =  -1.85      147  |   -2.02 3127 |   +0.17 1460 |  -23.58 3137 |  Alabama St.
2740  Greg Grays Jr.            =  -1.85      141  |   -0.98 2578 |   -0.87 2531 |  -19.91 3059 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Jacob Wassler             =  -1.86      306  |   -0.05 1736 |   -1.81 3080 |   -9.75 2473 |  Bellarmine
2742  Taj Bryant                =  -1.87      289  |   -2.98 3231 |   +1.11  601 |  -17.26 2970 |  Wagner
2743  Aidan Losiewicz           =  -1.87      176  |   -0.47 2160 |   -1.40 2900 |  -17.01 2953 |  New Haven
2744  Eze Wali                  =  -1.87      286  |   -0.03 1715 |   -1.84 3091 |   -8.85 2399 |  West Florida
2745  Jake Lemelman             =  -1.87      442  |   -0.54 2217 |   -1.33 2860 |  -13.02 2719 |  Mercyhurst
2746  Derrian Ford              =  -1.88      425  |   -0.26 1962 |   -1.61 3003 |   -3.16 1858 |  Temple
2747  Cam Ryans                 =  -1.88      334  |   -1.24 2781 |   -0.64 2305 |   -7.54 2282 |  Austin Peay
2748  Dylan Warlick             =  -1.88      387  |   -0.33 2021 |   -1.55 2970 |  -15.74 2887 |  Weber St.
2749  Jordan Briggs             =  -1.89      224  |   -1.35 2839 |   -0.54 2195 |  -18.48 3017 |  Detroit Mercy
2750  Finley Sheridan           =  -1.89      114  |   -1.78 3037 |   -0.11 1765 |  -24.23 3149 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Jah'Likai King            =  -1.89      418  |   +0.50 1192 |   -2.40 3196 |   -8.61 2374 |  Little Rock
2752  Thiago Sucatzky           =  -1.89      370  |   -0.08 1766 |   -1.81 3081 |  -17.02 2954 |  Stetson
2753  Mason Porter-Brown        =  -1.89      199  |   -1.09 2671 |   -0.80 2465 |   -9.24 2430 |  Fla. Atlantic
2754  Raysean Johnson           =  -1.90      143  |   -1.32 2821 |   -0.58 2246 |  -18.60 3018 |  FDU
2755  DaJohn Craig              =  -1.90      150  |   -1.18 2741 |   -0.72 2391 |  -12.95 2707 |  Coastal Carolina
2756  Devin Brown               =  -1.90      176  |   -2.20 3167 |   +0.30 1333 |  -17.91 2990 |  Alabama A&M
2757  Dylan Veillette           =  -1.90      118  |   -0.71 2345 |   -1.20 2780 |  -16.46 2928 |  Merrimack
2758  Lucius Gibson-Savadel     =  -1.91      323  |   -2.09 3146 |   +0.19 1443 |  -25.26 3169 |  UMES
2759  Brady Loughlin            =  -1.91      334  |   -1.49 2913 |   -0.42 2078 |   -3.82 1916 |  Brown
2760  Anastasios Rozakeas       =  -1.91      161  |   -2.11 3153 |   +0.20 1431 |  -16.93 2948 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Cham Okey                 =  -1.91      313  |   -0.12 1819 |   -1.79 3070 |  -14.45 2823 |  LSU New Orleans
2762  Gustav Knudsen            =  -1.91      307  |   -1.66 2994 |   -0.25 1896 |   -0.52 1613 |  San Francisco
2763  Emil Skytta               =  -1.92      155  |   -1.63 2978 |   -0.29 1945 |  -12.09 2661 |  Portland St.
2764  Meechie White             =  -1.92      268  |   -0.09 1783 |   -1.83 3088 |  -11.59 2625 |  Indiana St.
2765  Aaron Bliss               =  -1.92      124  |   -0.63 2279 |   -1.29 2838 |  -19.69 3053 |  Utah Tech
2766  Ezenwa Nwakamma           =  -1.92      212  |   -0.81 2434 |   -1.11 2720 |  -16.52 2933 |  LSU New Orleans
2767  Brian Amuneke             =  -1.93      420  |   +0.16 1520 |   -2.09 3146 |   -5.52 2088 |  Fresno St.
2768  Maguire Mitchell          =  -1.93      389  |   -1.83 3057 |   -0.09 1738 |   -8.64 2379 |  Indiana St.
2769  Cameron Simpson           =  -1.93      166  |   -1.32 2823 |   -0.61 2279 |  -17.40 2974 |  Nicholls
2770  Cameron Wallace           =  -1.93      298  |   -0.21 1913 |   -1.71 3045 |  -11.74 2637 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Josiah Davis              =  -1.93      325  |   -1.54 2935 |   -0.39 2039 |   -5.78 2113 |  CSUN
2772  Ethan Blackmon            =  -1.93      166  |   -1.94 3099 |   +0.01 1631 |   -7.32 2263 |  Louisiana Tech
2773  Jalyn Patterson           =  -1.93      352  |   -2.19 3163 |   +0.26 1380 |  -12.16 2666 |  USC Upstate
2774  Jacob Daniels             =  -1.93      377  |   -0.57 2240 |   -1.36 2873 |   -7.31 2262 |  Wofford
2775  Cal Furnish               =  -1.93      318  |   -0.83 2457 |   -1.10 2710 |  -10.37 2529 |  Oral Roberts
2776  Dan Civello               =  -1.94      170  |   -0.56 2235 |   -1.37 2878 |   -8.92 2406 |  Dartmouth
2777  Gio Sanford               =  -1.94      261  |   -1.61 2972 |   -0.33 1974 |  -14.25 2809 |  Southeastern La.
2778  James Evans Jr.           =  -1.94      112  |   -2.19 3161 |   +0.25 1386 |  -18.93 3028 |  UC Riverside
2779  Isaac Ondekane            =  -1.94      262  |   -0.78 2413 |   -1.16 2749 |  -14.47 2824 |  Omaha
2780  Ky Pernell                =  -1.94      124  |   -0.40 2093 |   -1.55 2968 |   +0.93 1484 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Cole Edelen               =  -1.95      153  |   -1.73 3023 |   -0.22 1871 |   -4.98 2035 |  Fairfield
2782  Collin Tanner             =  -1.95      141  |   -1.03 2614 |   -0.92 2576 |   -7.11 2237 |  Richmond
2783  Misha Bednostin           =  -1.96      162  |   -1.97 3114 |   +0.01 1627 |  -15.08 2862 |  Lafayette
2784  Kevin Stubblefield Jr     =  -1.96      251  |   -2.26 3174 |   +0.30 1329 |  -12.91 2703 |  Missouri St.
2785  Lucas Scroggins           =  -1.96      192  |   -1.55 2936 |   -0.42 2074 |   -3.79 1912 |  UIC
2786  Hunter Adam               =  -1.96      446  |   -0.37 2058 |   -1.60 2994 |   -7.20 2250 |  Portland
2787  Roi Behar                 =  -1.97      358  |   -1.35 2842 |   -0.61 2283 |  -10.72 2570 |  Bryant
2788  JaJuan Nicholls           =  -1.97      219  |   -1.39 2864 |   -0.58 2240 |  -15.32 2867 |  Southern Utah
2789  Kyrell Shaw               =  -1.97      182  |   -0.40 2092 |   -1.58 2982 |  -14.69 2836 |  Morehead St.
2790  Petar Ivancic             =  -1.98      143  |   -1.50 2917 |   -0.48 2143 |   -6.46 2175 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Kedrick Osby              =  -1.98      336  |   -1.10 2677 |   -0.89 2542 |  -14.80 2843 |  LSU New Orleans
2792  Ty Bevins                 =  -1.99      327  |   -0.32 2013 |   -1.66 3024 |  -16.29 2916 |  Rider
2793  Nathan Amoran             =  -1.99      270  |   -1.60 2965 |   -0.39 2048 |  -15.00 2857 |  Idaho St.
2794  Josh Pickett              =  -1.99      285  |   -2.22 3168 |   +0.23 1402 |  -15.73 2886 |  LIU
2795  Chase Dawson              =  -1.99      403  |   -0.28 1975 |   -1.71 3046 |   -9.42 2447 |  Morehead St.
2796  Tsvet Sotirov             =  -1.99      117  |   -0.89 2501 |   -1.11 2715 |  -14.01 2789 |  Ga. Southern
2797  Ross Candelino            =  -1.99      477  |   -0.51 2189 |   -1.49 2938 |   -5.24 2061 |  Fresno St.
2798  Adam Boyd                 =  -2.00      314  |   -1.66 2995 |   -0.33 1983 |   -2.29 1783 |  Louisiana Tech
2799  Jacob Huggins             =  -2.00      224  |   -0.86 2487 |   -1.13 2737 |   -7.54 2284 |  Princeton
2800  Dionte Neal               =  -2.00      362  |   -0.17 1860 |   -1.83 3086 |   -8.95 2407 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Isaac Johnson             =  -2.00      163  |   -1.36 2846 |   -0.64 2308 |   -9.55 2461 |  Manhattan
2802  Tanner Thomas             =  -2.00      307  |   -1.40 2871 |   -0.60 2264 |  -10.53 2546 |  Hofstra
2803  Terrence Hampton Jr.      =  -2.00      201  |   -1.06 2649 |   -0.94 2585 |  -22.91 3128 |  Alabama St.
2804  Parrish Edmond, Jr.       =  -2.01      222  |   +0.15 1536 |   -2.15 3161 |   -4.88 2023 |  Siena
2805  Sidi Gueye                =  -2.01      198  |   -0.13 1823 |   -1.88 3101 |   -4.71 2009 |  Santa Clara
2806  Trevor Best               =  -2.01      376  |   -1.18 2740 |   -0.83 2491 |   -5.22 2057 |  East Carolina
2807  Chris Tshibola            =  -2.01      314  |   -1.44 2887 |   -0.57 2229 |   -8.57 2366 |  Lehigh
2808  Danilo Jovanovich         =  -2.02      407  |   +0.39 1309 |   -2.42 3200 |  -13.80 2768 |  Milwaukee
2809  Jaxon Olvera              =  -2.02      414  |   -1.39 2866 |   -0.63 2300 |   -7.42 2271 |  Portland
2810  Andrija Radojevic         =  -2.02      137  |   -0.49 2179 |   -1.53 2962 |  -17.21 2967 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Ace Flagg                 =  -2.03      396  |   -1.63 2981 |   -0.40 2057 |  -10.91 2583 |  Maine
2812  Warren Marshall IV        =  -2.03      354  |   -0.46 2157 |   -1.57 2974 |  -17.15 2960 |  Oakland
2813  Vophcy Prophete           =  -2.03      256  |   -0.40 2096 |   -1.63 3012 |  -17.20 2966 |  FDU
2814  Keon Mitchell             =  -2.03      172  |   -1.59 2963 |   -0.44 2090 |  -22.31 3119 |  Norfolk St.
2815  Macarhy Morris            =  -2.03      367  |   -0.82 2444 |   -1.22 2790 |  -14.54 2828 |  Idaho St.
2816  Wyatt Nausadis            =  -2.04      287  |   -1.64 2984 |   -0.40 2058 |   -7.11 2236 |  American
2817  DJ Davis                  =  -2.04      173  |   -0.91 2536 |   -1.12 2728 |  -27.08 3190 |  Jackson St.
2818  Max Gaspa                 =  -2.04      264  |   -0.86 2486 |   -1.18 2764 |   -7.87 2316 |  Bradley
2819  Trevion LaBeaux           =  -2.04      199  |   +0.13 1557 |   -2.17 3163 |   -5.68 2110 |  Western Ky.
2820  Trey Moss                 =  -2.04      221  |   +0.08 1599 |   -2.12 3155 |  -11.11 2601 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Luke Hunger               =  -2.04      220  |   +0.03 1660 |   -2.07 3143 |   +0.84 1495 |  Boston College
2822  Clayton Everett, Jr       =  -2.04      169  |   -1.89 3080 |   -0.15 1805 |  -17.72 2985 |  South Carolina St.
2823  Abdou Yadd                =  -2.04      267  |   -0.65 2298 |   -1.39 2890 |  -13.04 2720 |  Sacred Heart
2824  Austin Ball               =  -2.05      231  |   -1.70 3012 |   -0.35 1997 |  -12.98 2714 |  Eastern Ky.
2825  Cam Amboree               =  -2.05      219  |   +0.15 1535 |   -2.20 3168 |  -24.95 3162 |  Southern U.
2826  U-Mier Graham             =  -2.05      414  |   -1.60 2966 |   -0.45 2111 |  -10.72 2568 |  UAlbany
2827  Andre Wright Jr.          =  -2.05      428  |   -0.73 2363 |   -1.32 2854 |   -7.80 2311 |  Campbell
2828  Nedas Cholevinskas        =  -2.05      112  |   -1.21 2766 |   -0.84 2499 |  -18.42 3014 |  Quinnipiac
2829  Justin Jones              =  -2.06      299  |   -1.64 2986 |   -0.41 2072 |  -18.29 3007 |  Norfolk St.
2830  Xinyi Li                  =  -2.06      153  |   -1.53 2932 |   -0.53 2186 |  -23.76 3141 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Declan Ryan               =  -2.06      172  |   -0.61 2268 |   -1.45 2927 |  -19.27 3036 |  Holy Cross
2832  Truman Byrne              =  -2.06      300  |   -0.70 2337 |   -1.36 2872 |  -14.64 2832 |  Lipscomb
2833  Ty Tabales                =  -2.06      291  |   -0.60 2259 |   -1.47 2931 |  -11.56 2623 |  Bryant
2834  Mike Loughnane            =  -2.07      418  |   -0.57 2241 |   -1.49 2945 |   -6.37 2163 |  Northeastern
2835  Isaiah Brown              =  -2.07      136  |   -0.42 2112 |   -1.65 3021 |  -20.41 3073 |  North Florida
2836  Landren Blocker           =  -2.07      165  |   -1.49 2911 |   -0.59 2253 |  -19.68 3052 |  Southeast Mo. St.
2837  Kaden Brown               =  -2.08      301  |   -1.97 3112 |   -0.10 1750 |  -12.77 2698 |  Southern Ind.
2838  Michael Eley              =  -2.08      300  |   -1.11 2688 |   -0.97 2608 |  -26.89 3188 |  Prairie View
2839  Desmond Williams          =  -2.08      114  |   -1.40 2870 |   -0.68 2366 |  -13.56 2754 |  South Alabama
2840  Je'kel Cotton             =  -2.08      142  |   +0.27 1412 |   -2.36 3192 |  -20.62 3084 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  David Simon               =  -2.08      157  |   -1.17 2733 |   -0.91 2571 |  -19.46 3041 |  West Ga.
2842  Christian Thompson        =  -2.09      161  |   -1.84 3058 |   -0.25 1897 |  -17.18 2962 |  Missouri St.
2843  Jaylen Robinson           =  -2.09      335  |   -0.83 2459 |   -1.25 2815 |   -9.19 2423 |  Sacred Heart
2844  Kyle Morgan               =  -2.09      250  |   -0.88 2496 |   -1.22 2791 |  -13.91 2777 |  Winthrop
2845  Daniel Johnson            =  -2.10      342  |   -0.50 2185 |   -1.59 2991 |  -17.57 2979 |  Bethune-Cookman
2846  Tre Norman                =  -2.10      384  |   -0.72 2351 |   -1.38 2884 |  -15.66 2884 |  Milwaukee
2847  Darren Williams           =  -2.10      287  |   -1.67 2998 |   -0.43 2085 |   -6.76 2205 |  FGCU
2848  Diego Roman               =  -2.11      237  |   -1.64 2985 |   -0.47 2134 |   -8.82 2396 |  South Alabama
2849  Rokas Zilys               =  -2.11      223  |   -0.51 2190 |   -1.60 2999 |   -9.06 2415 |  VMI
2850  Alex Chaikin              =  -2.11      188  |   +0.55 1140 |   -2.66 3232 |  -13.91 2779 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Ashton Williamson         =  -2.11      185  |   -1.43 2879 |   -0.68 2368 |  -14.16 2803 |  Purdue Fort Wayne
2852  Emmett Marquardt          =  -2.12      309  |   -1.36 2847 |   -0.75 2423 |  -13.12 2727 |  Eastern Wash.
2853  Victor Vanderstraeten     =  -2.12      445  |   -1.14 2718 |   -0.98 2615 |  -12.50 2683 |  NJIT
2854  Jasiah Cannady            =  -2.13      327  |   -1.70 3014 |   -0.42 2081 |   -6.74 2200 |  UMass Lowell
2855  Justin Hinds              =  -2.13      182  |   -1.07 2658 |   -1.05 2681 |   -5.31 2069 |  Air Force
2856  Luke Jungers              =  -2.13      299  |   -1.49 2915 |   -0.64 2314 |   -7.10 2234 |  Iona
2857  Sayed Sayed               =  -2.13      142  |   -2.58 3209 |   +0.45 1155 |  -24.50 3157 |  Texas Southern
2858  Cayden Ward               =  -2.14      209  |   +0.22 1464 |   -2.37 3193 |  -17.19 2964 |  Cal Poly
2859  Ahmad Torrence            =  -2.14      135  |   -1.60 2969 |   -0.54 2193 |  -21.94 3112 |  Norfolk St.
2860  Ace Meeks                 =  -2.15      191  |   -1.85 3065 |   -0.30 1947 |   -2.11 1760 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Xander Wedlow             =  -2.15      167  |   -1.58 2952 |   -0.57 2223 |  -23.59 3138 |  Texas Southern
2862  KJ Garris Jr              =  -2.15      301  |   -0.34 2029 |   -1.81 3079 |  -15.80 2889 |  Robert Morris
2863  Kaden Rickard             =  -2.15      157  |   -1.10 2682 |   -1.05 2674 |   -5.28 2067 |  Kennesaw St.
2864  Mark Lavrenov             =  -2.15      242  |   -1.96 3108 |   -0.19 1840 |  -12.09 2660 |  New Mexico St.
2865  Niko Bundalo              =  -2.16      195  |   -0.90 2516 |   -1.25 2813 |  -12.96 2708 |  UT Arlington
2866  Miles Rose                =  -2.16      250  |   +1.00  783 |   -3.16 3249 |  -10.95 2591 |  UAlbany
2867  Tyler Ringgold            =  -2.16      331  |   +0.04 1652 |   -2.19 3167 |   -3.97 1936 |  Tulane
2868  Myles Parker              =  -2.16      177  |   -1.58 2956 |   -0.58 2230 |  -11.71 2631 |  Marist
2869  Quaran McPherson          =  -2.17      182  |   -1.20 2759 |   -0.96 2602 |  -18.89 3027 |  ULM
2870  Josh Dixon                =  -2.17      230  |   +0.36 1337 |   -2.53 3216 |   -8.40 2353 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Dywane Chess              =  -2.17      366  |   -1.43 2883 |   -0.74 2411 |   -9.93 2494 |  Marist
2872  Elijah Kelly              =  -2.18      205  |   -2.14 3157 |   -0.03 1677 |   -8.86 2402 |  Longwood
2873  B.J. Davis-Ray            =  -2.18      424  |   -1.73 3022 |   -0.45 2105 |   -6.81 2209 |  Northern Ky.
2874  David Burnett             =  -2.18      345  |   -1.06 2645 |   -1.12 2725 |  -10.87 2581 |  Navy
2875  Nasir Mann                =  -2.18      550  |   +0.48 1209 |   -2.66 3230 |   -5.85 2120 |  Queens (NC)
2876  Jayden Joseph             =  -2.18      174  |   -1.79 3039 |   -0.39 2047 |  -25.04 3164 |  Florida A&M
2877  Rontavious Blackshear     =  -2.18      151  |   -1.30 2813 |   -0.89 2541 |  -15.10 2863 |  Niagara
2878  Cristian Sanon            =  -2.19      359  |   -0.80 2429 |   -1.38 2885 |  -18.39 3011 |  N.C. Central
2879  Chandler Thomas           =  -2.19      118  |   -0.64 2285 |   -1.55 2969 |  -26.69 3187 |  N.C. Central
2880  Isaiah Griffin            =  -2.19      350  |   -1.15 2724 |   -1.04 2668 |  -23.29 3133 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Erik Oliver-Bush          =  -2.20      327  |   -3.00 3233 |   +0.80  830 |  -11.25 2606 |  New Hampshire
2882  Jean Paul Ndong           =  -2.20      141  |   -0.88 2499 |   -1.32 2853 |  -20.35 3072 |  UMBC
2883  Kayden Fish               =  -2.21      162  |   -0.82 2448 |   -1.39 2889 |  -10.46 2539 |  Belmont
2884  Eddie Cooke III           =  -2.21      256  |   -3.39 3250 |   +1.18  548 |  -15.80 2890 |  Robert Morris
2885  Tyrese Lacey              =  -2.22      263  |   -0.80 2426 |   -1.41 2909 |  -11.03 2596 |  Little Rock
2886  Ziyade Ndancky            =  -2.22      225  |   -0.78 2410 |   -1.44 2924 |  -19.06 3032 |  ULM
2887  Corey Caulker             =  -2.22      293  |   -0.43 2136 |   -1.79 3072 |   -4.21 1960 |  FIU
2888  Darrae Goodwin            =  -2.23      383  |   -1.38 2862 |   -0.84 2504 |  -18.71 3021 |  UIW
2889  David Jevtic              =  -2.23      362  |   -0.22 1921 |   -2.01 3130 |  -14.19 2805 |  FDU
2890  Justyn Fernandez          =  -2.23      244  |   -1.51 2923 |   -0.71 2390 |   -5.57 2097 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Mike Williams             =  -2.23      390  |   -2.25 3173 |   +0.02 1618 |  -24.76 3160 |  Jackson St.
2892  Mason Abittan             =  -2.23      295  |   -0.54 2210 |   -1.70 3039 |  -15.49 2877 |  Weber St.
2893  Anthony Breland           =  -2.24      213  |   -1.08 2661 |   -1.16 2746 |  -16.98 2951 |  Southern Utah
2894  Qadir Martin              =  -2.24      186  |   -0.63 2275 |   -1.61 3002 |   -8.79 2393 |  Fairfield
2895  Aleksa Ristic             =  -2.24      197  |   -0.71 2348 |   -1.53 2963 |  -10.47 2541 |  Belmont
2896  Daye Kaba                 =  -2.25      126  |   -0.81 2439 |   -1.43 2921 |  -18.12 2998 |  Wagner
2897  Iker Garmendia            =  -2.25      176  |   -1.53 2930 |   -0.72 2393 |  -13.11 2726 |  Elon
2898  Matthew Hampton           =  -2.25      365  |   -1.29 2807 |   -0.96 2599 |   -1.44 1700 |  Chattanooga
2899  JJ Starling               =  -2.25      352  |   -1.82 3054 |   -0.43 2088 |   -8.61 2375 |  Buffalo
2900  Deshawn Jean-Charles      =  -2.25      258  |   -1.09 2673 |   -1.16 2751 |  -19.40 3040 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Zion Pipkin               =  -2.25      250  |   -1.57 2951 |   -0.68 2362 |  -10.86 2580 |  Sam Houston
2902  Bo Aldridge               =  -2.26      361  |   +0.27 1421 |   -2.52 3214 |  -13.82 2770 |  East Texas A&M
2903  Dylan Rowe                =  -2.26      194  |   -0.83 2455 |   -1.43 2916 |  -14.99 2856 |  Missouri St.
2904  Gavin Headings            =  -2.26      158  |   -0.76 2385 |   -1.50 2949 |  -19.96 3063 |  Cleveland St.
2905  Atuka Bakhtadze           =  -2.26      206  |   -0.85 2478 |   -1.41 2902 |   -7.22 2255 |  Kansas City
2906  Tim Walker                =  -2.26      270  |   -1.84 3059 |   -0.42 2079 |  -16.30 2920 |  New Haven
2907  Justas Stonkus            =  -2.26      297  |   -0.34 2027 |   -1.93 3114 |   -9.85 2484 |  California Baptist
2908  Trey Brown                =  -2.27      292  |   -2.41 3189 |   +0.14 1500 |  -20.26 3069 |  N.C. Central
2909  Damone King               =  -2.27      271  |   -0.91 2534 |   -1.35 2869 |  -12.38 2675 |  Eastern Ky.
2910  Charles Barnes            =  -2.27      223  |   -1.09 2666 |   -1.18 2767 |  -12.96 2711 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Shay Stephens             =  -2.27      255  |   -0.90 2518 |   -1.37 2877 |  -15.33 2868 |  Western Ill.
2912  Christian Valarezo        =  -2.28      233  |   -0.54 2212 |   -1.74 3057 |  -11.38 2614 |  West Florida
2913  Jack Sullivan             =  -2.28      278  |   -0.77 2401 |   -1.51 2951 |  -11.86 2645 |  Yale
2914  Stephaun Walker           =  -2.28      287  |   -1.38 2858 |   -0.90 2557 |  -13.28 2736 |  Alabama A&M
2915  Josh Ibukunoluwa          =  -2.28      163  |   -1.57 2948 |   -0.71 2383 |  -13.06 2721 |  Bradley
2916  Coen Collier              =  -2.28      187  |   -2.52 3201 |   +0.23 1395 |  -15.65 2883 |  USC Upstate
2917  Mambourou Mara            =  -2.28      242  |   -0.55 2220 |   -1.74 3055 |   -4.68 2008 |  Houston Christian
2918  Damien King               =  -2.28      219  |   -2.04 3131 |   -0.25 1889 |  -17.14 2959 |  Le Moyne
2919  Caleb Crawford            =  -2.29      219  |   -0.79 2417 |   -1.50 2947 |  -12.96 2710 |  Maine
2920  Logan Rodriguez           =  -2.30      116  |   -3.02 3236 |   +0.72  899 |  -23.25 3132 |  Marist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Tameron Ferguson          =  -2.30      392  |   -0.09 1784 |   -2.21 3169 |   +3.12 1310 |  Arkansas St.
2922  Raphel Laurent            =  -2.30      306  |   -1.14 2708 |   -1.17 2756 |  -12.15 2665 |  Central Conn. St.
2923  Cameron Johnson           =  -2.30      282  |   -2.35 3185 |   +0.04 1597 |  -16.05 2902 |  Mercyhurst
2924  Jayden Thomas             =  -2.31      200  |   -0.95 2552 |   -1.37 2876 |  -20.10 3066 |  UIW
2925  Will Fowler               =  -2.32      185  |   -1.96 3109 |   -0.35 2003 |  -20.71 3086 |  Canisius
2926  Eddrin Bronson            =  -2.32      300  |   -1.30 2815 |   -1.02 2651 |  -12.92 2705 |  The Citadel
2927  Keith McKnight            =  -2.33      408  |   -0.59 2257 |   -1.74 3054 |  -11.33 2609 |  Quinnipiac
2928  Sean Morgan               =  -2.33      218  |   -0.35 2042 |   -1.98 3126 |  -20.86 3088 |  Stetson
2929  AJ Dixon                  =  -2.33      113  |   -1.04 2624 |   -1.29 2842 |  -16.61 2937 |  Utah Valley
2930  Mazi Mosley               =  -2.34      392  |   -1.48 2907 |   -0.86 2523 |   -3.64 1900 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Jalen StClair             =  -2.35      160  |   -1.95 3104 |   -0.40 2054 |  -13.74 2766 |  Delaware St.
2932  Ty Francis                =  -2.35      343  |   -2.45 3192 |   +0.10 1546 |  -12.36 2673 |  Le Moyne
2933  Isaiah Coleman            =  -2.35      205  |   -0.35 2040 |   -2.00 3129 |  -12.92 2704 |  UTSA
2934  Andrew Austin             =  -2.35      114  |   -1.77 3035 |   -0.58 2250 |  -26.41 3183 |  Eastern Ill.
2935  Riley Parker              =  -2.35      392  |   -1.69 3009 |   -0.66 2341 |   -8.66 2383 |  Portland
2936  Drey Carter               =  -2.35      266  |   -0.04 1727 |   -2.31 3183 |  -14.77 2841 |  North Ala.
2937  Darrion Baker             =  -2.36      240  |   -1.86 3068 |   -0.50 2155 |  -10.34 2525 |  SIUE
2938  Michael Collins           =  -2.36      230  |   -0.77 2404 |   -1.59 2986 |   -6.21 2148 |  Lamar University
2939  Nick Richart              =  -2.36      146  |   -0.75 2380 |   -1.61 3001 |  -14.49 2826 |  California Baptist
2940  Jaxson Whitaker           =  -2.36      318  |   +0.20 1486 |   -2.57 3225 |  -13.65 2762 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Jonas Zilinskas           =  -2.37      155  |   -0.53 2202 |   -1.84 3092 |  -16.46 2929 |  California Baptist
2942  Samuele Miccoli           =  -2.37      381  |   -1.33 2827 |   -1.05 2675 |   -7.22 2254 |  Niagara
2943  Armani Mighty             =  -2.37      110  |   -2.06 3138 |   -0.32 1969 |   -1.08 1669 |  Pittsburgh
2944  Jordan Skyers             =  -2.39      448  |   -0.66 2302 |   -1.73 3052 |  -16.14 2908 |  Norfolk St.
2945  Michael Parrotta          =  -2.39      179  |   -1.61 2970 |   -0.78 2448 |  -16.97 2949 |  Quinnipiac
2946  All Wright                =  -2.39      381  |   -0.73 2366 |   -1.66 3023 |   -3.83 1918 |  LMU (CA)
2947  Jordan Pennick            =  -2.40      379  |   -1.23 2778 |   -1.16 2754 |   -8.42 2355 |  Navy
2948  Bobby Montgomery Jr.      =  -2.40      254  |   -2.73 3221 |   +0.33 1283 |  -10.22 2514 |  Binghamton
2949  Kaleb Myers               =  -2.40      120  |   -1.89 3078 |   -0.51 2165 |  -25.23 3167 |  New Hampshire
2950  Ta'Zir Smith              =  -2.40      340  |   -2.11 3151 |   -0.29 1940 |  -13.86 2774 |  Robert Morris


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Bahsil Laster             =  -2.40      427  |   -1.14 2713 |   -1.26 2818 |  -16.36 2923 |  Norfolk St.
2952  Cahmai Crosby             =  -2.41      346  |   -1.46 2897 |   -0.95 2591 |  -14.31 2816 |  Omaha
2953  Keith Richard             =  -2.41      400  |   -1.94 3101 |   -0.47 2126 |  -16.90 2946 |  Morgan St.
2954  Jayden Moore              =  -2.41      260  |   -1.25 2784 |   -1.17 2757 |  -12.43 2678 |  North Dakota
2955  Adam Tokpah               =  -2.41      220  |   -2.23 3169 |   -0.19 1839 |  -31.41 3222 |  Alcorn
2956  Sean Van Dorn Jr.         =  -2.42      172  |   +0.04 1644 |   -2.46 3207 |  -28.68 3204 |  Southern U.
2957  Manning Shareef           =  -2.42      180  |   -1.11 2691 |   -1.30 2845 |  -17.34 2972 |  Northern Colo.
2958  Noah Limol                =  -2.42      158  |   -1.38 2860 |   -1.04 2659 |  -18.73 3022 |  Mount St. Mary's
2959  Danny Young               =  -2.42      254  |   -1.71 3015 |   -0.71 2386 |  -17.31 2971 |  New Haven
2960  Jamai Felt                =  -2.42      199  |   -1.28 2801 |   -1.14 2739 |  -13.66 2764 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Dom Clay                  =  -2.42      231  |   -2.02 3125 |   -0.40 2060 |  -14.75 2840 |  Lindenwood
2962  Devon Malcolm             =  -2.42      140  |   -3.32 3246 |   +0.90  746 |  -14.91 2850 |  UC Riverside
2963  Khayri Dunn               =  -2.42      229  |   -0.05 1731 |   -2.38 3194 |  -16.05 2903 |  UNC Asheville
2964  Evan Morton               =  -2.43      281  |   -0.72 2352 |   -1.71 3043 |  -14.66 2834 |  UMBC
2965  Favour Aire               =  -2.43      112  |   -1.91 3083 |   -0.52 2181 |  -29.58 3208 |  Coppin St.
2966  Daniel Ntambwe            =  -2.43      201  |   -1.45 2891 |   -0.99 2626 |  -19.00 3031 |  Eastern Ill.
2967  Jaiden Feroah             =  -2.43      359  |   -1.83 3056 |   -0.61 2276 |  -15.56 2880 |  Southern Utah
2968  Julius Gizzi              =  -2.45      183  |   -1.17 2737 |   -1.27 2829 |  -16.39 2926 |  Bellarmine
2969  Spence Sims               =  -2.45      387  |   -0.19 1891 |   -2.26 3177 |  -11.36 2612 |  Winthrop
2970  Ja'Caiden Cone            =  -2.46      128  |   -0.95 2558 |   -1.50 2950 |  -18.22 3003 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Brett Wright              =  -2.46      211  |   -0.53 2203 |   -1.93 3116 |  -12.97 2713 |  Long Beach St.
2972  Tayvion Tangiora          =  -2.46      178  |   -1.41 2874 |   -1.05 2672 |  -15.39 2871 |  Morehead St.
2973  Tuscan Onuoha             =  -2.46      113  |   -1.85 3063 |   -0.62 2285 |  -32.56 3228 |  Florida A&M
2974  Nas Hart                  =  -2.46      281  |   -1.89 3076 |   -0.58 2236 |  -12.25 2669 |  Quinnipiac
2975  Luke Kearney              =  -2.47      184  |   -0.59 2253 |   -1.88 3102 |  -15.48 2876 |  Portland St.
2976  Marsai Mason              =  -2.47      293  |   -2.54 3204 |   +0.07 1572 |  -13.37 2740 |  Lindenwood
2977  Jeromy Davis              =  -2.47      289  |   -0.70 2334 |   -1.77 3065 |   -9.09 2418 |  Ga. Southern
2978  Chris Fields Jr.          =  -2.47      495  |   -0.35 2049 |   -2.12 3154 |  -18.26 3005 |  Oakland
2979  Angel Montas Jr.          =  -2.48      318  |   -0.85 2477 |   -1.62 3010 |  -10.34 2526 |  Toledo
2980  Josh Scott                =  -2.48      290  |   -1.60 2967 |   -0.88 2535 |  -12.91 2702 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Elijah Hernandez          =  -2.48      125  |   -1.91 3084 |   -0.58 2235 |  -41.16 3250 |  Ark.-Pine Bluff
2982  Arman Madi                =  -2.49      164  |   -1.89 3079 |   -0.60 2262 |  -15.81 2893 |  Sacramento St.
2983  Jhace Johnson             =  -2.49      246  |   -1.86 3067 |   -0.63 2299 |  -14.67 2835 |  Central Conn. St.
2984  Caleb Middleton           =  -2.50      190  |   +0.31 1383 |   -2.80 3239 |  -14.01 2788 |  Coastal Carolina
2985  DeAndre Williams          =  -2.50      437  |   -0.91 2526 |   -1.59 2989 |  -11.73 2635 |  Maine
2986  Tybo Bailey               =  -2.50      197  |   -1.37 2855 |   -1.13 2735 |  -16.66 2942 |  Southeastern La.
2987  Oliver Spence             =  -2.50      153  |   -1.02 2608 |   -1.48 2937 |  -23.11 3130 |  Morgan St.
2988  Riley Fox                 =  -2.51      356  |   -1.56 2943 |   -0.95 2587 |  -10.41 2533 |  Yale
2989  Mooda Gittens             =  -2.51      177  |   -1.20 2755 |   -1.31 2848 |  -16.30 2917 |  Sacred Heart
2990  Rocco Awad                =  -2.51      233  |   -2.85 3226 |   +0.34 1278 |  -17.60 2980 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Devon Arlington           =  -2.52      324  |   -3.25 3243 |   +0.74  886 |  -13.22 2732 |  Stonehill
2992  Levi Beckwith             =  -2.53      267  |   -1.55 2939 |   -0.98 2616 |  -26.33 3182 |  UMES
2993  Braylon Jackson           =  -2.53      117  |   -1.49 2909 |   -1.04 2669 |  -25.73 3178 |  South Carolina St.
2994  John Roland               =  -2.53      110  |   -1.21 2762 |   -1.33 2859 |  -23.22 3131 |  William & Mary
2995  Geon Hutchins             =  -2.54      207  |   -2.19 3165 |   -0.35 1995 |  -13.91 2778 |  UNI
2996  Tafara Gapare             =  -2.54      391  |   -2.06 3139 |   -0.48 2140 |  -17.20 2965 |  Coppin St.
2997  JR Bartelus               =  -2.54      246  |   -2.19 3162 |   -0.36 2007 |  -17.04 2956 |  North Florida
2998  Devin Dinkins             =  -2.55      180  |   -1.66 2992 |   -0.90 2550 |   -9.98 2497 |  Delaware
2999  J.C. Riley Jr.            =  -2.55      107  |   -0.54 2214 |   -2.01 3131 |  -29.48 3207 |  Norfolk St.
3000  Nigel Thomas              =  -2.55      130  |   -1.74 3024 |   -0.82 2479 |  -36.36 3241 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Daniel Michelini-Jackson  =  -2.56      338  |   -1.23 2775 |   -1.33 2858 |  -10.98 2592 |  A&M-Corpus Christi
3002  Seth Hubbard              =  -2.56      328  |   -1.45 2892 |   -1.11 2716 |  -11.45 2617 |  Hampton
3003  Assane Mbaye              =  -2.56      179  |   -1.99 3118 |   -0.57 2221 |  -30.12 3215 |  Florida A&M
3004  Aaron Powell              =  -2.57      226  |   -1.84 3060 |   -0.73 2397 |  -18.12 2997 |  Weber St.
3005  KJ Tenner                 =  -2.57      373  |   -0.75 2376 |   -1.82 3083 |  -10.42 2536 |  UTSA
3006  Jamyron Keller            =  -2.58      290  |   -1.99 3120 |   -0.58 2247 |  -11.72 2634 |  Louisiana
3007  William Kassi             =  -2.58      192  |   -1.14 2711 |   -1.44 2923 |  -24.24 3150 |  Oakland
3008  Quron Elliott             =  -2.58      317  |   -0.19 1883 |   -2.39 3195 |   -7.78 2310 |  Manhattan
3009  Kameron Tinsley           =  -2.58      344  |   -1.06 2651 |   -1.52 2954 |   -4.58 1997 |  IU Indy
3010  Jordan Muller             =  -2.58      332  |   -0.64 2281 |   -1.94 3121 |   -9.71 2468 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Saxby Sunderland          =  -2.59      267  |   -1.04 2632 |   -1.54 2967 |  -29.09 3206 |  Alcorn
3012  Jalen Griffith            =  -2.59      163  |   -1.69 3008 |   -0.90 2555 |  -20.61 3082 |  Eastern Wash.
3013  Jackson Seastrunk         =  -2.59      116  |   -0.93 2543 |   -1.67 3031 |  -18.31 3008 |  Bradley
3014  Clarence Massamba         =  -2.59      271  |   -1.64 2987 |   -0.95 2594 |   -4.13 1956 |  UC Davis
3015  John St. Germain III      =  -2.60      166  |   -1.91 3081 |   -0.69 2372 |  -19.58 3046 |  Holy Cross
3016  Guzman Vasilic            =  -2.60      218  |   -1.12 2693 |   -1.48 2936 |  -16.37 2924 |  Cal Poly
3017  Haki Muhammad II          =  -2.60      121  |   -0.94 2549 |   -1.66 3027 |  -27.19 3192 |  Southeastern La.
3018  Jaden Zimmerman           =  -2.61      162  |   -0.90 2520 |   -1.70 3041 |   -4.19 1958 |  Grand Canyon
3019  Cornelius Robinson Jr.    =  -2.61      201  |   -1.35 2835 |   -1.26 2820 |  -16.49 2930 |  Hampton
3020  Tai Hamilton              =  -2.61      110  |   -1.97 3111 |   -0.64 2319 |  -23.93 3145 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Miles Webb                =  -2.61      304  |   -0.68 2325 |   -1.93 3115 |  -14.87 2848 |  USC Upstate
3022  Dyllan Thompson           =  -2.61      172  |   -0.07 1759 |   -2.54 3220 |  -21.63 3103 |  Weber St.
3023  Julien Smith              =  -2.62      136  |   -2.55 3205 |   -0.07 1712 |  -20.48 3076 |  Mount St. Mary's
3024  Paul McMillan IV          =  -2.62      271  |   -1.38 2859 |   -1.24 2803 |  -23.32 3134 |  Alabama St.
3025  Caleb Williams            =  -2.62      272  |   -0.75 2378 |   -1.87 3100 |  -20.03 3064 |  Jacksonville
3026  Tymias Williams           =  -2.62      427  |   -1.44 2885 |   -1.18 2773 |  -26.64 3185 |  Mississippi Val.
3027  Pearse McGuinn            =  -2.64      106  |   -0.18 1867 |   -2.46 3205 |  -25.67 3176 |  Stonehill
3028  Jaden Smith               =  -2.64      188  |   -1.80 3051 |   -0.83 2492 |  -16.99 2952 |  Ball St.
3029  Will Gerdes               =  -2.64      138  |   -1.14 2717 |   -1.49 2942 |  -19.62 3047 |  UNI
3030  Jakai Sanders             =  -2.64      237  |   -1.99 3117 |   -0.65 2326 |  -18.06 2993 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Isaiah Barganier          =  -2.65      155  |   -2.05 3135 |   -0.60 2273 |  -27.85 3196 |  Alabama St.
3032  Titas Sargiunas           =  -2.65      427  |   -0.96 2566 |   -1.69 3036 |  -11.02 2595 |  Lipscomb
3033  Sebastien Emenalo         =  -2.66      284  |   -1.61 2973 |   -1.05 2677 |  -16.66 2941 |  Loyola Maryland
3034  Tanner Vogel              =  -2.66      233  |   -0.23 1932 |   -2.43 3203 |  -24.45 3154 |  Eastern Ill.
3035  Lohan Stephane Djiya      =  -2.67      212  |   -2.03 3129 |   -0.64 2306 |  -21.99 3114 |  Chicago St.
3036  Kieran Mullen             =  -2.68      173  |   -1.93 3095 |   -0.74 2415 |  -12.96 2709 |  Fla. Atlantic
3037  Cole Farrell              =  -2.68      231  |   -1.81 3053 |   -0.87 2524 |  -13.64 2761 |  Niagara
3038  Samuel Shoptaw            =  -2.68      207  |   -1.53 2931 |   -1.15 2743 |  -11.18 2602 |  South Alabama
3039  London Maiden             =  -2.69      256  |   -2.11 3150 |   -0.58 2233 |  -19.96 3062 |  Detroit Mercy
3040  Ryan Pettis               =  -2.70      173  |   -1.75 3029 |   -0.95 2598 |  -24.45 3155 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Carlos Lopez              =  -2.70      124  |   -0.77 2394 |   -1.93 3120 |  -17.67 2982 |  Hofstra
3042  Nasir Whitlock            =  -2.70      309  |   -0.67 2317 |   -2.03 3135 |   -4.99 2036 |  Georgia Tech
3043  DJ Daniel                 =  -2.70      185  |   -1.23 2777 |   -1.47 2932 |  -19.66 3050 |  Gardner-Webb
3044  Tyler Mrus                =  -2.71      355  |   -0.95 2554 |   -1.76 3059 |  -13.99 2786 |  The Citadel
3045  Christian Matos           =  -2.71      153  |   -1.10 2686 |   -1.61 3000 |  -10.76 2574 |  Chattanooga
3046  Ja'Corey Robinson         =  -2.71      300  |   -2.30 3178 |   -0.41 2070 |  -13.98 2785 |  Radford
3047  Jayden Williams           =  -2.73      372  |   -2.53 3203 |   -0.20 1856 |  -14.83 2844 |  Bucknell
3048  Aris Rodriguez            =  -2.73      236  |   -1.20 2754 |   -1.53 2964 |  -15.75 2888 |  Utah Tech
3049  Sano Rutatika             =  -2.73      268  |   -0.58 2250 |   -2.15 3159 |  -11.70 2630 |  West Florida
3050  Jovan Ristic              =  -2.74      299  |   -2.57 3206 |   -0.17 1828 |  -16.56 2935 |  UMBC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Jamie Phillips Jr.        =  -2.74      348  |   +0.00 1683 |   -2.75 3237 |  -18.34 3010 |  Jacksonville
3052  Jaelyn Lee                =  -2.74      206  |   -0.42 2117 |   -2.33 3187 |  -31.46 3223 |  Prairie View
3053  Anthony Igiede            =  -2.76      405  |   -0.33 2024 |   -2.42 3202 |  -11.72 2633 |  Southern Miss.
3054  Jalen Carruth             =  -2.76      135  |   -0.65 2289 |   -2.12 3153 |  -22.82 3125 |  Alabama A&M
3055  Daniel Thomas             =  -2.77      374  |   -1.37 2850 |   -1.40 2901 |  -12.64 2690 |  UNC Asheville
3056  Cole Kirouac              =  -2.78      147  |   -2.24 3171 |   -0.54 2198 |   -9.53 2460 |  Georgia Tech
3057  Augustine Ekwe            =  -2.78      378  |   -2.02 3126 |   -0.76 2431 |  -16.66 2943 |  Weber St.
3058  Jaylin Payne              =  -2.78      110  |   -1.94 3098 |   -0.85 2508 |  -14.14 2800 |  FIU
3059  Tyler Weaver              =  -2.78      133  |   -1.70 3013 |   -1.09 2700 |  -16.52 2932 |  Utah Valley
3060  Marcus Hall               =  -2.78      454  |   -0.34 2031 |   -2.44 3204 |   -7.88 2318 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Jinwoo Kim                =  -2.79      402  |   -1.12 2694 |   -1.67 3030 |  -10.93 2587 |  Navy
3062  Langston Reynolds         =  -2.79      328  |   -1.08 2660 |   -1.71 3042 |  -13.54 2750 |  Northern Colo.
3063  Darius Livingston         =  -2.79      391  |   -1.73 3020 |   -1.07 2690 |  -15.35 2869 |  Robert Morris
3064  Jason Kimbrough Jr.       =  -2.80      348  |   -0.97 2570 |   -1.83 3090 |  -21.70 3105 |  Texas Southern
3065  Yakhya Diop               =  -2.81      286  |   -1.93 3094 |   -0.88 2534 |  -14.26 2810 |  Mount St. Mary's
3066  Zoumana Traore            =  -2.82      333  |   -3.35 3249 |   +0.54 1070 |  -16.98 2950 |  New Haven
3067  Jamari Piercy             =  -2.83      270  |   -2.32 3182 |   -0.51 2167 |  -20.13 3067 |  Coppin St.
3068  Keziah Ekissi             =  -2.83      244  |   -1.21 2765 |   -1.62 3008 |   -9.12 2419 |  CSUN
3069  Trevor Hennig             =  -2.84      248  |   -1.79 3038 |   -1.05 2678 |   -6.80 2208 |  ETSU
3070  Christian Richardson      =  -2.84      237  |   -1.01 2607 |   -1.83 3089 |  -37.73 3243 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Ibrahima Traore           =  -2.85      286  |   -1.94 3100 |   -0.91 2562 |  -17.19 2963 |  Morgan St.
3072  Justin Page               =  -2.85      239  |   -0.29 1990 |   -2.56 3223 |  -27.39 3194 |  Southern U.
3073  Tristen Wilson            =  -2.86      401  |   -2.01 3121 |   -0.85 2513 |  -15.26 2866 |  Holy Cross
3074  Tamaje Izuagbe            =  -2.86      182  |   -0.73 2364 |   -2.13 3157 |  -14.16 2802 |  Purdue Fort Wayne
3075  Ewan Steele               =  -2.86      129  |   -2.01 3122 |   -0.86 2514 |  -25.29 3170 |  Stonehill
3076  Narit Chotikavanic        =  -2.87      337  |   -0.95 2556 |   -1.91 3110 |   -4.60 1999 |  SFA
3077  Jayme Mitchell Jr.        =  -2.87      168  |   -2.58 3208 |   -0.28 1934 |  -18.63 3019 |  Hampton
3078  Chase Rawlins             =  -2.87      250  |   -2.28 3176 |   -0.59 2254 |   -5.10 2045 |  UC Davis
3079  Ryan Archey               =  -2.89      192  |   -1.55 2940 |   -1.34 2865 |  -23.79 3143 |  N.C. Central
3080  James Graham              =  -2.89      338  |   -1.94 3096 |   -0.95 2597 |  -14.10 2795 |  Alabama A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Davis Kern                =  -2.89      348  |   -0.57 2237 |   -2.32 3186 |   -3.99 1937 |  South Dakota St.
3082  Jayden Mott               =  -2.89      174  |   -2.19 3166 |   -0.70 2376 |  -19.95 3061 |  Central Conn. St.
3083  Alphonzo Billups III      =  -2.90      412  |   -1.26 2793 |   -1.64 3016 |   -5.30 2068 |  Longwood
3084  Josiah Dunham             =  -2.90      200  |   -1.58 2955 |   -1.32 2856 |  -18.81 3025 |  Southern Ind.
3085  Jude Haigh                =  -2.91      150  |   -1.68 3003 |   -1.23 2796 |  -22.98 3129 |  Holy Cross
3086  Davis Bynum               =  -2.91      200  |   -1.79 3041 |   -1.12 2727 |  -31.24 3220 |  Prairie View
3087  Jah-Mel Bruce             =  -2.91      185  |   -1.30 2809 |   -1.62 3004 |  -20.27 3071 |  Nicholls
3088  Aaron Davis               =  -2.91      200  |   -2.36 3187 |   -0.55 2206 |  -16.66 2944 |  Hampton
3089  Jalen Reed                =  -2.93      113  |   -2.04 3132 |   -0.89 2546 |   -8.55 2365 |  Michigan
3090  Chris Arias               =  -2.93      325  |   -0.40 2091 |   -2.54 3217 |  -10.46 2537 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Joshua DeCady             =  -2.94      324  |   -1.37 2857 |   -1.56 2973 |  -11.62 2626 |  Hofstra
3092  Khalil Williams           =  -2.95      326  |   -1.94 3102 |   -1.00 2640 |  -13.85 2773 |  Le Moyne
3093  Anton Safin               =  -2.95      112  |   -1.68 3002 |   -1.27 2827 |  -23.44 3136 |  California Baptist
3094  Khalil Farmer             =  -2.95      359  |   -1.20 2760 |   -1.74 3058 |  -18.22 3004 |  Rider
3095  Stephen Olowoniyi         =  -2.95      106  |   -1.57 2950 |   -1.38 2882 |  -11.82 2642 |  Duquesne
3096  Bryce James               =  -2.95      108  |   -0.66 2308 |   -2.29 3179 |   -3.26 1865 |  Arizona
3097  Jackson Skipper           =  -2.95      221  |   -1.37 2852 |   -1.58 2985 |  -21.59 3102 |  Gardner-Webb
3098  Aaron Hall                =  -2.97      121  |   -2.34 3183 |   -0.63 2296 |  -34.36 3236 |  Southern U.
3099  Rocco Lamuno              =  -2.99      379  |   -1.89 3077 |   -1.10 2708 |  -14.59 2831 |  Bucknell
3100  Roman Miller              =  -3.00      175  |   -0.90 2512 |   -2.10 3149 |  -25.26 3168 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Ken Walker                =  -3.01      174  |   -1.09 2664 |   -1.92 3113 |  -18.14 3000 |  Saint Peter's
3102  KyeRon Lindsay-Martin     =  -3.01      202  |   -0.47 2163 |   -2.54 3218 |  -10.74 2571 |  UAB
3103  Cortez Graham-Howard      =  -3.02      136  |   -1.59 2959 |   -1.43 2919 |  -28.79 3205 |  North Ala.
3104  Darius Lopes              =  -3.03      365  |   -2.47 3197 |   -0.56 2212 |  -12.84 2699 |  Maine
3105  Joel Cwik                 =  -3.04      199  |   -2.06 3136 |   -0.99 2624 |  -22.65 3124 |  Winthrop
3106  Xavier Spencer            =  -3.05      345  |   -2.47 3196 |   -0.58 2238 |  -13.38 2741 |  Lindenwood
3107  Tyler Jones               =  -3.06      471  |   -2.99 3232 |   -0.07 1721 |  -10.95 2590 |  UAlbany
3108  David Castillo            =  -3.07      316  |   -0.89 2502 |   -2.19 3165 |   -4.03 1943 |  Santa Clara
3109  Bobby Gardner             =  -3.07      375  |   -1.95 3105 |   -1.12 2730 |  -25.92 3180 |  UMES
3110  Elijah Crispin            =  -3.09      147  |   -2.71 3217 |   -0.37 2025 |  -24.38 3151 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  JJ Kelly                  =  -3.09      304  |   -1.40 2869 |   -1.69 3038 |  -14.17 2804 |  UTSA
3112  Gabe Pickens              =  -3.10      121  |   -1.48 2908 |   -1.62 3006 |  -22.44 3122 |  New Mexico St.
3113  Teon Tindal               =  -3.14      201  |   -0.91 2530 |   -2.23 3173 |  -21.71 3107 |  South Carolina St.
3114  Tajae Jones               =  -3.15      196  |   -2.11 3148 |   -1.04 2670 |  -25.75 3179 |  Wagner
3115  Daveyon Lydner            =  -3.16      183  |   -1.64 2988 |   -1.52 2955 |  -22.50 3123 |  Coppin St.
3116  Lance Stone               =  -3.19      295  |   -1.12 2696 |   -2.07 3141 |  -20.45 3075 |  Detroit Mercy
3117  Willie Foster             =  -3.19      261  |   -1.52 2929 |   -1.67 3029 |  -14.50 2827 |  Northern Ky.
3118  Kendall Blue              =  -3.22      204  |   -0.58 2244 |   -2.64 3228 |   -8.74 2391 |  St. Thomas (MN)
3119  Devin Booker              =  -3.22      272  |   -1.81 3052 |   -1.42 2912 |  -14.90 2849 |  La Salle
3120  Roderick Williams Jr      =  -3.22      164  |   -1.44 2889 |   -1.78 3068 |  -17.50 2975 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Deandre Jones             =  -3.25      214  |   -2.46 3194 |   -0.79 2456 |  -23.62 3140 |  Cleveland St.
3122  Xavier Istomin-Monroe     =  -3.27      163  |   -1.36 2848 |   -1.91 3108 |  -29.92 3213 |  Detroit Mercy
3123  Kahlil Singleton          =  -3.27      391  |   -1.75 3030 |   -1.53 2959 |  -16.36 2922 |  LSU New Orleans
3124  Michael Wilson Jr.        =  -3.31      438  |   -1.97 3113 |   -1.34 2863 |  -17.74 2986 |  Canisius
3125  Shaedon Simpson           =  -3.32      129  |   -2.08 3143 |   -1.24 2804 |  -23.87 3144 |  Saint Peter's
3126  Anthony Arrington, Jr.    =  -3.32      341  |   -1.25 2792 |   -2.07 3142 |  -16.41 2927 |  Mount St. Mary's
3127  Max Ortega                =  -3.33      119  |   -1.92 3087 |   -1.41 2907 |  -27.96 3197 |  Loyola Maryland
3128  Alex Montes               =  -3.33      174  |   -1.22 2768 |   -2.11 3151 |  -32.68 3229 |  Florida A&M
3129  Jacen Holloway            =  -3.34      388  |   -2.76 3224 |   -0.58 2231 |   -8.45 2357 |  Army West Point
3130  Matt Anglo                =  -3.34      225  |   -0.84 2464 |   -2.51 3212 |  -32.04 3227 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Royal Blue Smith          =  -3.35      139  |   -1.27 2797 |   -2.08 3144 |  -11.76 2638 |  Arkansas St.
3132  Jacoi Hutchinson          =  -3.36      353  |   -1.63 2982 |   -1.72 3051 |  -11.59 2624 |  Troy
3133  Olavi Suutela             =  -3.36      146  |   -0.90 2515 |   -2.46 3208 |  -20.59 3081 |  UC San Diego
3134  Braylhan Thomas           =  -3.37      203  |   -1.85 3062 |   -1.52 2957 |  -35.51 3240 |  Alcorn
3135  Jaden Ellis               =  -3.38      150  |   -2.11 3152 |   -1.27 2826 |  -19.20 3034 |  Army West Point
3136  Camden Thompson           =  -3.39      228  |   -1.16 2730 |   -2.22 3172 |  -25.43 3174 |  Oakland
3137  Ayden Carter              =  -3.39      270  |   -0.83 2454 |   -2.56 3224 |  -20.56 3080 |  Detroit Mercy
3138  Nathan Ojukwu             =  -3.39      154  |   -1.15 2722 |   -2.24 3175 |  -21.54 3101 |  Northwestern St.
3139  Ben Kalonji               =  -3.39      237  |   -2.73 3222 |   -0.66 2343 |  -22.11 3116 |  Chicago St.
3140  Nick Jones                =  -3.40      279  |   -1.35 2840 |   -2.05 3137 |  -18.45 3016 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Ace Valentine             =  -3.40      324  |   -1.05 2635 |   -2.35 3191 |  -17.22 2969 |  Robert Morris
3142  Devin Davenport           =  -3.40      144  |   -1.76 3034 |   -1.64 3017 |  -33.57 3232 |  Eastern Ill.
3143  Kobe Edwards              =  -3.41      128  |   -1.64 2983 |   -1.77 3061 |  -18.74 3023 |  Col. of Charleston
3144  Chas Lewless              =  -3.41      365  |   -1.41 2873 |   -2.00 3128 |  -16.13 2907 |  West Ga.
3145  Makoi Mabor Makoi         =  -3.42      295  |   -1.98 3115 |   -1.45 2926 |  -16.30 2918 |  Mercer
3146  Kehlin Farooq             =  -3.43      267  |   -1.13 2701 |   -2.30 3180 |  -25.33 3172 |  Texas Southern
3147  Kaden Stuckey             =  -3.43      162  |   -1.32 2824 |   -2.11 3150 |  -27.17 3191 |  Le Moyne
3148  Danny Stephens            =  -3.44      239  |   -2.58 3207 |   -0.86 2522 |  -16.38 2925 |  Western Ill.
3149  Zine Eddine Bedri         =  -3.44      160  |   -1.03 2613 |   -2.42 3201 |  -10.53 2544 |  San Jose St.
3150  AJ Dent                   =  -3.46      387  |   -3.45 3251 |   -0.00 1643 |  -14.07 2792 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Grant Whitaker            =  -3.46      151  |   -1.06 2646 |   -2.41 3198 |  -24.96 3163 |  Bellarmine
3152  Jeremiah Kwarteng         =  -3.47      324  |   -2.35 3184 |   -1.13 2732 |  -20.77 3087 |  Morgan St.
3153  Malek Robinson            =  -3.47      331  |   -2.14 3154 |   -1.34 2864 |  -19.72 3055 |  Chicago St.
3154  Tayeshawn Cunningham-Pemb =  -3.48      331  |   -1.57 2949 |   -1.91 3109 |  -14.95 2852 |  Quinnipiac
3155  Tayshaun Wells            =  -3.49      243  |   -2.11 3149 |   -1.38 2887 |  -23.60 3139 |  Gardner-Webb
3156  Jalen Brown               =  -3.50      200  |   -2.23 3170 |   -1.26 2823 |  -21.81 3109 |  Montana
3157  Jermaine Coleman          =  -3.50      135  |   -1.93 3091 |   -1.58 2981 |  -27.24 3193 |  Youngstown St.
3158  Ries Naugle               =  -3.51      382  |   -2.15 3158 |   -1.36 2870 |  -14.13 2799 |  USC Upstate
3159  Mario Tatum, Jr.          =  -3.53      406  |   -1.71 3016 |   -1.82 3084 |  -14.78 2842 |  NJIT
3160  Trent Edwards             =  -3.54      400  |   -3.25 3242 |   -0.29 1942 |  -18.40 3012 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Andre Pasha               =  -3.55      392  |   -1.91 3085 |   -1.64 3015 |  -13.44 2744 |  Bryant
3162  Rob Diaz III              =  -3.55      355  |   -1.79 3043 |   -1.76 3060 |  -13.18 2729 |  North Dakota St.
3163  Kelcy Phipps              =  -3.56      288  |   -1.70 3011 |   -1.86 3094 |  -16.18 2911 |  UNC Asheville
3164  Ralph Martino Jr.         =  -3.56      239  |   -1.43 2877 |   -2.13 3156 |  -31.63 3225 |  Florida A&M
3165  Keenan Garner             =  -3.56      339  |   -0.85 2479 |   -2.70 3235 |  -15.43 2874 |  Central Mich.
3166  Braylon Johnson           =  -3.56      195  |   -1.25 2787 |   -2.31 3182 |  -41.35 3251 |  Ark.-Pine Bluff
3167  Cade Orness               =  -3.57      175  |   -2.88 3228 |   -0.69 2370 |  -22.86 3126 |  Mount St. Mary's
3168  James Dyson-Merwe         =  -3.57      116  |   -1.92 3089 |   -1.65 3020 |  -24.09 3147 |  Evansville
3169  Calvin Sirmans            =  -3.57      360  |   -1.25 2789 |   -2.32 3184 |  -33.95 3234 |  Alcorn
3170  Deraje Agbaosi            =  -3.58      357  |   -2.51 3200 |   -1.07 2692 |  -17.90 2989 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Marcos Gonzales           =  -3.60      137  |   -0.91 2533 |   -2.68 3233 |  -27.79 3195 |  The Citadel
3172  Tyler Spratt              =  -3.60      328  |   -1.29 2806 |   -2.31 3181 |  -20.96 3089 |  Detroit Mercy
3173  James Jones               =  -3.60      236  |   -3.06 3237 |   -0.54 2196 |  -18.77 3024 |  Central Conn. St.
3174  Jozohn Price              =  -3.62      143  |   -1.12 2692 |   -2.50 3211 |  -32.99 3231 |  N.C. Central
3175  Josiah Coleman            =  -3.63      365  |   -4.47 3257 |   +0.84  798 |  -13.57 2756 |  New Hampshire
3176  Davius Loury              =  -3.63      192  |   -2.14 3156 |   -1.49 2940 |  -28.16 3199 |  Chicago St.
3177  Dramane Camara            =  -3.64      282  |   -1.69 3007 |   -1.96 3122 |  -21.47 3100 |  Norfolk St.
3178  Mark Butler               =  -3.66      329  |   -1.63 2979 |   -2.03 3136 |  -21.22 3095 |  Rider
3179  Josh Smith                =  -3.67      182  |   -1.12 2699 |   -2.55 3221 |  -10.11 2507 |  Duquesne
3180  Caden Hawkins             =  -3.68      106  |   -1.69 3005 |   -1.99 3127 |  -22.89 3127 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Khalil Badru              =  -3.68      232  |   -0.45 2144 |   -3.23 3250 |  -13.20 2731 |  Vermont
3182  Elijah Mitchell           =  -3.68      304  |   -2.40 3188 |   -1.28 2831 |  -30.13 3216 |  Prairie View
3183  Tyrell Bowles             =  -3.68      308  |   -3.24 3240 |   -0.44 2097 |  -20.26 3070 |  LIU
3184  Deondrea Lindsey          =  -3.69      203  |   -2.66 3212 |   -1.02 2650 |  -15.39 2872 |  Tennessee St.
3185  Luke Mayberry             =  -3.69      156  |   -2.69 3216 |   -1.00 2631 |  -22.11 3115 |  Navy
3186  Jahmari Hamilton-Brown    =  -3.70      157  |   -2.10 3147 |   -1.59 2990 |  -46.20 3255 |  Ark.-Pine Bluff
3187  Daniel Dormu              =  -3.71      259  |   -1.50 2916 |   -2.21 3170 |  -28.48 3203 |  Southern U.
3188  Nate Fouts                =  -3.72      342  |   -2.27 3175 |   -1.46 2929 |  -21.16 3094 |  Canisius
3189  DeAndre Craig             =  -3.72      357  |   -0.81 2435 |   -2.91 3243 |  -12.02 2657 |  Purdue Fort Wayne
3190  Pavle Stosic              =  -3.73      204  |   -0.78 2415 |   -2.95 3245 |  -25.38 3173 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Kean Webb                 =  -3.75      224  |   -2.31 3181 |   -1.44 2922 |  -21.97 3113 |  UAlbany
3192  Jayden Kelsey             =  -3.75      182  |   -1.88 3073 |   -1.87 3099 |  -17.03 2955 |  Binghamton
3193  Carter Berg-McLean        =  -3.75      381  |   -2.18 3160 |   -1.57 2976 |  -15.94 2895 |  Loyola Maryland
3194  John Kelly                =  -3.76      280  |   -3.00 3234 |   -0.76 2432 |  -19.40 3039 |  NJIT
3195  Karris Bilal              =  -3.77      479  |   -2.75 3223 |   -1.02 2645 |  -20.98 3090 |  Texas Southern
3196  Alfred Worrell Jr.        =  -3.78      401  |   -1.22 2770 |   -2.56 3222 |  -18.99 3029 |  Morgan St.
3197  Devin Ceaser              =  -3.79      258  |   -3.34 3247 |   -0.45 2112 |  -19.22 3035 |  UMBC
3198  Rex Stirling              =  -3.80      128  |   -1.87 3072 |   -1.93 3118 |  -36.60 3242 |  Jacksonville
3199  Aidan Richard             =  -3.81      400  |   -2.89 3230 |   -0.92 2575 |  -16.62 2938 |  Holy Cross
3200  Marko Markovic            =  -3.82      131  |   -2.87 3227 |   -0.95 2593 |  -30.34 3217 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Mike James                =  -3.83      292  |   -1.77 3036 |   -2.05 3139 |  -25.67 3177 |  Alabama St.
3202  Darrion Sutton            =  -3.85      237  |   -1.31 2820 |   -2.54 3219 |  -22.30 3118 |  Southeast Mo. St.
3203  Juok Riak                 =  -3.86      148  |   -1.20 2753 |   -2.66 3231 |  -29.60 3210 |  Southern Utah
3204  Nicholas McLean           =  -3.87      182  |   -1.46 2895 |   -2.41 3199 |  -21.33 3097 |  Queens (NC)
3205  Chandler Davis            =  -3.92      223  |   -2.53 3202 |   -1.39 2892 |  -31.70 3226 |  Florida A&M
3206  Jordan Lowery             =  -3.93      218  |   -1.65 2989 |   -2.28 3178 |  -24.51 3158 |  Cleveland St.
3207  Juaquin Dixon             =  -3.97      187  |   -2.72 3220 |   -1.24 2808 |  -24.64 3159 |  West Ga.
3208  Jahseem Felton            =  -3.97      137  |   -1.89 3075 |   -2.08 3145 |  -41.63 3252 |  Alcorn
3209  Josh Pratt                =  -3.98      291  |   -1.96 3106 |   -2.02 3132 |   -4.79 2013 |  Columbia
3210  Godswill Erheriene        =  -3.98      407  |   -1.84 3061 |   -2.14 3158 |  -20.16 3068 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Rayvon Griffith           =  -3.99      272  |   +0.20 1498 |   -4.19 3257 |  -23.78 3142 |  Cleveland St.
3212  Denver Anglin             =  -4.02      393  |   -1.55 2938 |   -2.48 3209 |   -9.79 2476 |  Merrimack
3213  Jai’chaunn Hayes          =  -4.02      298  |   -1.96 3107 |   -2.06 3140 |  -39.85 3247 |  Ark.-Pine Bluff
3214  Vince Buzelis             =  -4.03      388  |   -2.29 3177 |   -1.74 3053 |  -10.67 2564 |  South Dakota
3215  Drew McKenna              =  -4.03      287  |   -3.27 3244 |   -0.77 2439 |  -17.37 2973 |  New Hampshire
3216  LeBron Thomas             =  -4.04      121  |   -1.93 3093 |   -2.12 3152 |  -26.44 3184 |  Green Bay
3217  Tory James Jr.            =  -4.08      300  |   -2.19 3164 |   -1.89 3105 |  -31.63 3224 |  Mississippi Val.
3218  MACALEAB.RICH             =  -4.08      140  |   -2.25 3172 |   -1.83 3087 |  -46.82 3256 |  Ark.-Pine Bluff
3219  Jesse Mcintosh            =  -4.11      189  |   -0.76 2384 |   -3.35 3253 |  -22.20 3117 |  William & Mary
3220  Victor Ezeh               =  -4.15      322  |   -3.34 3248 |   -0.80 2470 |  -26.92 3189 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Bryan Akanmu              =  -4.16      114  |   -1.12 2697 |   -3.04 3248 |  -40.99 3249 |  Chicago St.
3222  Alvin Cole                =  -4.19      297  |   -2.60 3211 |   -1.59 2992 |  -29.58 3209 |  UMES
3223  Geoff Sprouse             =  -4.20      365  |   -3.01 3235 |   -1.18 2772 |  -18.42 3015 |  Mercyhurst
3224  Elijah Elliott            =  -4.21      325  |   -2.03 3128 |   -2.18 3164 |  -16.92 2947 |  North Florida
3225  Zach Kraft                =  -4.25      291  |   -1.61 2971 |   -2.64 3227 |  -16.02 2899 |  North Dakota
3226  Nikk Williams             =  -4.30      254  |   -3.97 3255 |   -0.33 1978 |  -32.90 3230 |  Jackson St.
3227  Trenton Ruth              =  -4.30      304  |   -2.59 3210 |   -1.71 3047 |  -18.40 3013 |  Stonehill
3228  Gabriel Martinez          =  -4.31      367  |   -1.99 3116 |   -2.32 3185 |  -31.33 3221 |  Mississippi Val.
3229  CJ Smith                  =  -4.33      283  |   -1.74 3026 |   -2.59 3226 |  -39.78 3246 |  Ark.-Pine Bluff
3230  Ben Pearce                =  -4.33      325  |   -2.47 3195 |   -1.87 3098 |  -13.55 2753 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3231  Jaden Miller              =  -4.34      183  |   -0.80 2424 |   -3.55 3255 |  -33.66 3233 |  Eastern Ill.
3232  Brandon Weston            =  -4.41      258  |   -1.88 3074 |   -2.53 3215 |  -19.72 3054 |  Southern Miss.
3233  Patrick O'Brien           =  -4.43      211  |   -3.78 3253 |   -0.65 2323 |  -25.04 3165 |  Bucknell
3234  Shelton Henton            =  -4.43      212  |   -1.92 3088 |   -2.51 3213 |  -18.16 3001 |  Lafayette
3235  Dayjaun Anderson          =  -4.43      462  |   -1.68 2999 |   -2.76 3238 |  -19.91 3060 |  ULM
3236  Flash Burton              =  -4.44      357  |   -2.35 3186 |   -2.09 3147 |  -19.38 3038 |  UMBC
3237  Marqueas Bell             =  -4.48      274  |   -1.65 2991 |   -2.83 3240 |  -20.68 3085 |  Southeast Mo. St.
3238  Gideon Ekukwai            =  -4.49      221  |   -1.76 3033 |   -2.73 3236 |  -19.78 3056 |  Delaware St.
3239  Micah Bell                =  -4.60      227  |   -2.67 3213 |   -1.93 3117 |  -34.91 3239 |  Prairie View
3240  Everett Barnes            =  -4.61      227  |   -2.84 3225 |   -1.77 3064 |  -24.43 3152 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3241  Dorian McMillian          =  -4.63      460  |   -3.22 3238 |   -1.41 2904 |  -26.69 3186 |  Jackson St.
3242  Trey Thomas               =  -4.71      386  |   -2.49 3199 |   -2.22 3171 |  -34.04 3235 |  Alcorn
3243  Armari Carraway           =  -4.78      204  |   -2.07 3141 |   -2.70 3234 |  -29.69 3211 |  Chicago St.
3244  Markus Blackwell          =  -4.80      112  |   -3.23 3239 |   -1.57 2975 |  -45.88 3254 |  Eastern Ill.
3245  Bryce Baker               =  -4.83      392  |   -1.49 2910 |   -3.34 3252 |  -21.46 3099 |  Rider
3246  Killian Gribben           =  -4.91      228  |   -3.27 3245 |   -1.63 3014 |  -24.50 3156 |  Maine
3247  Josh Powell               =  -4.91      248  |   -2.02 3123 |   -2.89 3241 |  -40.78 3248 |  Alcorn
3248  Preist Ryan               =  -4.92      388  |   -2.68 3215 |   -2.23 3174 |  -20.09 3065 |  Canisius
3249  Daisean Williford         =  -5.05      369  |   -2.09 3144 |   -2.97 3247 |  -29.93 3214 |  Florida A&M
3250  Jalen Tatum               =  -5.11      406  |   -3.25 3241 |   -1.86 3093 |  -38.05 3244 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 30
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3251  Kalli Johnson             =  -5.27      244  |   -2.31 3180 |   -2.96 3246 |  -43.80 3253 |  Ark.-Pine Bluff
3252  Clinton Efinda            =  -5.35      431  |   -2.46 3193 |   -2.90 3242 |  -21.06 3092 |  Canisius
3253  Ma'Kye Taylor             =  -5.66      349  |   -2.72 3219 |   -2.94 3244 |  -38.34 3245 |  Alcorn
3254  Jaden Kempson             =  -5.91      375  |   -3.88 3254 |   -2.03 3134 |  -31.03 3219 |  Florida A&M
3255  Treven Raymon             =  -6.23      237  |   -2.72 3218 |   -3.51 3254 |  -28.24 3201 |  South Carolina St.
3256  Saadiq Moore              =  -6.76      324  |   -4.30 3256 |   -2.46 3206 |  -34.51 3237 |  UMES
3257  Creed Williamson          =  -7.24      324  |   -3.53 3252 |   -3.71 3256 |  -48.05 3257 |  Ark.-Pine Bluff
```
