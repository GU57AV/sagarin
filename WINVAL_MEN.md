# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-31. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 31 Thursday, 2381 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 105+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.4 points
per 40 minutes; pace = 69.7 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Motiejus Krivas           =  +7.73      422  |   +4.61    4 |   +3.12   17 |  +26.11   49 |  Arizona
   2  Tyler Tanner              =  +7.32      440  |   +3.32   32 |   +4.01    3 |  +32.86    8 |  Vanderbilt
   3  Andrej Stojakovic         =  +6.53      371  |   +5.44    1 |   +1.08  633 |  +29.67   24 |  Illinois
   4  Quentin Coleman           =  +6.52      362  |   +5.08    3 |   +1.44  397 |  +29.06   28 |  Illinois
   5  Austin Goosby             =  +6.37      401  |   +2.70  107 |   +3.67    5 |  +29.95   21 |  Texas
   6  Quinn Ellis               =  +6.34      520  |   +3.50   23 |   +2.83   32 |  +17.14  293 |  St. John's (NY)
   7  Caleb Holt                =  +6.31      436  |   +3.67   19 |   +2.64   57 |  +23.22  105 |  Arizona
   8  Pryce Sandfort            =  +6.28      432  |   +5.18    2 |   +1.10  627 |  +26.70   44 |  Nebraska
   9  Dedan Thomas Jr.          =  +6.18      429  |   +3.48   28 |   +2.70   49 |  +23.57   99 |  Houston
  10  Narcisse Ngoy             =  +5.95      231  |   +2.39  162 |   +3.56    9 |  +33.60    5 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Donovan Dent              =  +5.90      488  |   +3.03   54 |   +2.87   31 |  +23.37  102 |  LSU
  12  Brady Koehler             =  +5.87      437  |   +4.02    9 |   +1.85  210 |  +18.44  237 |  Notre Dame
  13  Jaylen Petty              =  +5.84      405  |   +3.09   46 |   +2.75   39 |  +25.69   57 |  UCLA
  14  Ben Henshall              =  +5.84      348  |   +2.88   76 |   +2.96   24 |  +27.73   39 |  Ole Miss
  15  Mason Falslev             =  +5.72      455  |   +3.90   14 |   +1.82  215 |  +25.52   60 |  Utah St.
  16  Dallin Hall               =  +5.71      467  |   +4.15    7 |   +1.56  338 |  +25.17   66 |  Utah St.
  17  Shelton Henderson         =  +5.65      447  |   +1.85  344 |   +3.80    4 |  +25.22   64 |  Miami (FL)
  18  Cayden Boozer             =  +5.65      336  |   +2.83   85 |   +2.82   34 |  +21.99  130 |  Duke
  19  Tre White                 =  +5.61      426  |   +2.88   77 |   +2.73   44 |  +20.49  170 |  Kansas
  20  Adam Clark                =  +5.51      435  |   +3.02   58 |   +2.49   74 |  +24.45   73 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Johann Grünloh            =  +5.47      419  |   +1.99  280 |   +3.47   12 |  +22.61  118 |  Virginia
  22  Zavier Zens               =  +5.45      292  |   +3.66   20 |   +1.79  220 |  +30.20   19 |  Illinois
  23  Nikola Kusturica          =  +5.45      416  |   +2.64  119 |   +2.81   35 |  +24.38   74 |  UCLA
  24  Tomislav Ivisic           =  +5.43      318  |   +3.97   11 |   +1.46  389 |  +31.09   13 |  Illinois
  25  Pavle Nikolic             =  +5.41      230  |   +2.78   96 |   +2.64   59 |  +31.50   12 |  Murray St.
  26  Robert Wright III         =  +5.41      316  |   +3.76   18 |   +1.65  294 |  +24.10   80 |  BYU
  27  Coen Carr                 =  +5.41      308  |   +2.93   69 |   +2.48   77 |  +24.36   75 |  Michigan St.
  28  Tre Singleton             =  +5.37      405  |   +1.79  366 |   +3.58    8 |  +24.50   72 |  Iowa St.
  29  Jermaine O'Neal Jr.       =  +5.32      186  |   +2.60  125 |   +2.72   46 |  +35.49    2 |  SMU
  30  Darren Harris             =  +5.21      392  |   +4.24    6 |   +0.97  704 |  +26.26   48 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Tounde Yessoufou          =  +5.21      419  |   +1.59  449 |   +3.62    6 |  +17.85  261 |  St. John's (NY)
  32  Braden Huff               =  +5.19      376  |   +2.62  121 |   +2.57   64 |  +14.73  406 |  Gonzaga
  33  Jaeden Mustaf             =  +5.19      345  |   +2.59  128 |   +2.60   61 |  +27.21   41 |  Indiana
  34  Brayden Shorter           =  +5.16      344  |   +2.44  152 |   +2.71   47 |  +26.95   43 |  Murray St.
  35  Ethan Brown               =  +5.12      374  |   +2.61  124 |   +2.52   73 |  +27.73   38 |  Illinois
  36  Cale Jacobsen             =  +5.06      366  |   +1.57  465 |   +3.49   10 |  +25.70   56 |  Nebraska
  37  Jeremy Fears Jr.          =  +5.04      409  |   +2.66  116 |   +2.39   83 |  +20.35  177 |  Michigan St.
  38  Kashie Natt               =  +5.02      392  |   +3.50   24 |   +1.51  359 |  +20.98  159 |  Oklahoma St.
  39  Urban Klavzar             =  +4.96      315  |   +3.03   55 |   +1.93  178 |  +23.59   96 |  Florida
  40  Thomas Haugh              =  +4.87      436  |   +3.92   12 |   +0.95  718 |  +18.88  224 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Matas Vokietaitis         =  +4.87      379  |   +2.07  244 |   +2.80   36 |  +27.90   37 |  Texas
  42  Samet Yigitoglu           =  +4.86      279  |   +1.98  288 |   +2.88   30 |  +29.71   23 |  Indiana
  43  Royce Parham              =  +4.84      436  |   +2.53  140 |   +2.31  100 |  +17.41  285 |  Marquette
  44  Joseph Tugler             =  +4.83      350  |   +3.08   48 |   +1.75  240 |  +22.44  121 |  Houston
  45  Brent Bland               =  +4.82      230  |   +2.93   67 |   +1.88  193 |  +32.61    9 |  Miami (FL)
  46  John Mobley Jr.           =  +4.81      489  |   +3.84   17 |   +0.97  701 |  +12.65  520 |  Ohio St.
  47  Tamin Lipsey              =  +4.80      423  |   +0.13 1570 |   +4.68    1 |  +23.91   89 |  Iowa St.
  48  Miles Heide               =  +4.79      270  |   +1.77  374 |   +3.02   19 |  +22.32  124 |  Virginia Tech
  49  Jalil Bethea              =  +4.75      306  |   +2.06  247 |   +2.68   50 |  +23.19  106 |  Pittsburgh
  50  JJ Andrews                =  +4.72      297  |   +1.95  303 |   +2.77   38 |  +21.78  137 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Jalen Cox                 =  +4.72      204  |   +1.56  470 |   +3.16   16 |  +30.78   14 |  Southern California
  52  Isaac Asuma               =  +4.72      413  |   +2.35  164 |   +2.36   88 |  +19.14  213 |  Minnesota
  53  Jayden Ross               =  +4.71      413  |   +2.54  135 |   +2.17  119 |  +17.76  267 |  UConn
  54  Chase Foster              =  +4.70      414  |   +2.94   66 |   +1.76  232 |  +19.82  193 |  Pittsburgh
  55  Kur Teng                  =  +4.70      217  |   +3.49   26 |   +1.21  532 |  +27.95   36 |  Michigan St.
  56  Braylon Mullins           =  +4.69      391  |   +3.39   30 |   +1.30  481 |  +17.84  262 |  UConn
  57  Jake Hall                 =  +4.67      434  |   +2.11  233 |   +2.56   65 |  +12.27  549 |  New Mexico
  58  Cruz Davis                =  +4.66      398  |   +1.05  769 |   +3.61    7 |  +20.29  178 |  Texas Tech
  59  Trevan Leonhardt          =  +4.64      244  |   +2.92   71 |   +1.72  253 |  +33.32    7 |  Nebraska
  60  Tae Simmons               =  +4.62      307  |   +3.24   36 |   +1.38  431 |  +17.43  281 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Caleb Gaskins             =  +4.62      311  |   +1.45  525 |   +3.17   15 |  +30.74   15 |  Miami (FL)
  62  Baba Oladotun             =  +4.59      269  |   +1.65  424 |   +2.94   25 |  +18.16  248 |  Maryland
  63  Jamichael Stillwell       =  +4.57      277  |   +1.84  349 |   +2.74   41 |  +24.09   82 |  Texas Tech
  64  Lovro Urbiha              =  +4.56      377  |   +2.82   87 |   +1.73  247 |  +19.21  211 |  George Washington
  65  Brandon Williams          =  +4.54      227  |   +2.34  167 |   +2.20  111 |  +33.57    6 |  UCLA
  66  Ilias Kamardine           =  +4.53      395  |   +2.04  261 |   +2.49   75 |  +24.11   79 |  Ole Miss
  67  Michael Ruzic             =  +4.52      320  |   +2.85   81 |   +1.66  286 |  +25.35   63 |  LSU
  68  Lincoln Williams          =  +4.52      231  |   +3.87   16 |   +0.64  985 |  +29.53   26 |  Illinois
  69  Thijs De Ridder           =  +4.51      387  |   +2.80   90 |   +1.71  258 |  +22.09  126 |  Virginia
  70  Ryan Moesch               =  +4.50      422  |   +2.15  220 |   +2.35   93 |  +20.01  182 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Jackson McAndrew          =  +4.49      336  |   +3.59   22 |   +0.90  766 |  +13.53  471 |  Creighton
  72  Joe Philon III            =  +4.48      280  |   +2.76  101 |   +1.72  255 |  +28.65   32 |  UCLA
  73  Isaiah Johnson            =  +4.44      415  |   +2.34  166 |   +2.09  132 |  +24.05   83 |  Texas
  74  Junior County             =  +4.40      256  |   +2.32  175 |   +2.08  135 |  +21.09  156 |  UConn
  75  Robert Fields             =  +4.40      326  |   +2.78   92 |   +1.62  301 |  +23.37  101 |  Texas St.
  76  Bryce Lindsay             =  +4.38      336  |   +2.88   75 |   +1.49  372 |  +24.09   81 |  Indiana
  77  John Blackwell            =  +4.34      388  |   +2.43  156 |   +1.90  187 |  +17.81  263 |  Duke
  78  Josh Clark                =  +4.33      205  |   +2.82   86 |   +1.51  364 |  +25.83   52 |  Marquette
  79  JJ Mandaquit              =  +4.32      453  |   +1.80  364 |   +2.52   71 |  +18.73  229 |  Arizona
  80  Amari Allen               =  +4.31      424  |   +2.96   62 |   +1.35  450 |   +7.36  909 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Dovydas Butka             =  +4.30      463  |   +2.11  232 |   +2.19  112 |  +12.84  508 |  Boise St.
  82  Asim Djulovic             =  +4.29      413  |   +2.71  104 |   +1.59  319 |  +12.76  514 |  Butler
  83  Elijah Perryman           =  +4.29      252  |   +2.52  142 |   +1.77  227 |  +25.76   53 |  Cincinnati
  84  Cooper Koch               =  +4.29      359  |   +2.43  158 |   +1.86  204 |  +19.32  208 |  Iowa
  85  Chandler Bing             =  +4.29      353  |   +2.54  136 |   +1.75  242 |  +30.23   18 |  Vanderbilt
  86  Jesse McCulloch           =  +4.28      120  |   +2.52  141 |   +1.76  233 |  +35.12    3 |  Michigan St.
  87  Mo Dioubate               =  +4.28      346  |   +2.65  118 |   +1.63  298 |  +23.96   87 |  LSU
  88  Kevair Kennedy            =  +4.26      462  |   +3.20   39 |   +1.06  652 |  +16.41  325 |  Wake Forest
  89  Tyran Stokes              =  +4.25      314  |   +1.78  367 |   +2.47   78 |  +19.94  186 |  Kansas
  90  Peter Bandelj             =  +4.25      340  |   +1.47  512 |   +2.78   37 |  +17.09  295 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Seydou Traore             =  +4.24      280  |   +2.82   88 |   +1.42  406 |  +23.71   95 |  West Virginia
  92  Jeremy Dent-Smith         =  +4.24      435  |   +3.88   15 |   +0.35 1281 |  +12.59  523 |  Saint Mary's (CA)
  93  Jacob Walker              =  +4.22      379  |   +2.10  234 |   +2.12  127 |  +19.95  184 |  Oklahoma St.
  94  Jordan Scott              =  +4.22      341  |   +1.70  405 |   +2.52   72 |  +19.13  215 |  Michigan St.
  95  Paul Djobet               =  +4.21      398  |   +2.26  192 |   +1.95  172 |  +21.20  154 |  Texas St.
  96  Brandon Benjamin          =  +4.19      284  |   +1.49  504 |   +2.70   48 |  +23.03  110 |  Boston College
  97  Leon Bond III             =  +4.19      242  |   +0.70 1009 |   +3.48   11 |  +26.66   45 |  Iowa St.
  98  Trevin Jirak              =  +4.18      275  |   +2.66  114 |   +1.52  356 |  +22.97  111 |  Iowa
  99  Zak Smrekar               =  +4.16      417  |   +2.50  148 |   +1.65  291 |  +17.21  291 |  Boston College
 100  Martin Somerville         =  +4.13      300  |   +2.77   97 |   +1.36  443 |  +24.21   78 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Alex Condon               =  +4.12      392  |   +2.12  230 |   +2.00  160 |  +19.32  207 |  Florida
 102  Moustapha Thiam           =  +4.11      254  |   +2.56  131 |   +1.55  342 |  +16.43  323 |  Michigan
 103  Gavin Hightower           =  +4.09      255  |   -0.20 1914 |   +4.30    2 |  +17.67  272 |  Providence
 104  Tyler Tejada              =  +4.08      371  |   +2.01  271 |   +2.06  139 |  +20.75  164 |  Cincinnati
 105  Kael Combs                =  +4.08      267  |   +2.91   73 |   +1.17  564 |  +21.57  142 |  Iowa
 106  Corey Hadnot II           =  +4.08      258  |   +1.76  380 |   +2.32   98 |  +25.18   65 |  Houston
 107  Blake Barkley             =  +4.07      283  |   +2.18  215 |   +1.88  194 |  +18.90  223 |  Grand Canyon
 108  Chase McCarty             =  +4.06      252  |   +1.31  591 |   +2.75   40 |  +22.80  113 |  Houston
 109  Latrell Allmond           =  +4.05      222  |   +2.00  276 |   +2.05  146 |  +26.06   50 |  Oklahoma St.
 110  Jalen Shelley             =  +4.05      366  |   +2.66  111 |   +1.38  432 |  +21.87  133 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Somto Cyril               =  +4.04      315  |   +2.25  195 |   +1.79  219 |  +26.96   42 |  Miami (FL)
 112  David Punch               =  +4.03      398  |   +3.29   33 |   +0.75  890 |  +25.07   67 |  Texas
 113  Sam Lewis                 =  +4.01      395  |   +1.98  291 |   +2.04  149 |  +20.85  162 |  Virginia
 114  J.P. Estrella             =  +3.99      338  |   +3.26   35 |   +0.72  909 |  +11.84  570 |  Michigan
 115  Tyler Betsey              =  +3.98      391  |   +2.52  143 |   +1.46  388 |  +17.97  255 |  BYU
 116  Derek Dixon               =  +3.97      467  |   +1.91  313 |   +2.06  141 |  +18.15  249 |  Arizona
 117  Eric Dailey Jr.           =  +3.96      392  |   +1.83  350 |   +2.13  124 |  +22.96  112 |  UCLA
 118  Layden Blocker            =  +3.96      386  |   +1.08  749 |   +2.88   29 |  +15.84  352 |  DePaul
 119  Jacob Cofie               =  +3.94      345  |   +1.42  547 |   +2.53   69 |  +18.83  227 |  Southern California
 120  Thomas Dowd               =  +3.94      348  |   +0.54 1167 |   +3.40   13 |  +21.26  151 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Mike McNair, Jr.          =  +3.94      365  |   +2.23  202 |   +1.71  262 |  +12.41  536 |  Maryland
 122  Chance Mallory            =  +3.93      377  |   +2.88   78 |   +1.05  659 |  +20.45  171 |  Virginia
 123  Tyshawn Archie            =  +3.92      211  |   +1.60  444 |   +2.32   96 |  +31.69   11 |  Texas A&M
 124  Adonis Ratliff            =  +3.92      280  |   +2.18  216 |   +1.74  246 |  +22.04  128 |  Southern California
 125  Ben Hammond               =  +3.91      407  |   +2.21  209 |   +1.71  259 |  +17.05  301 |  Virginia Tech
 126  Keanu Dawes               =  +3.91      307  |   +1.98  287 |   +1.93  176 |  +21.34  147 |  Kansas
 127  Brenen Lorient            =  +3.90      304  |   +2.60  126 |   +1.30  479 |  +20.85  161 |  West Virginia
 128  Alijah Arenas             =  +3.90      447  |   +1.98  292 |   +1.93  177 |  +15.70  358 |  Southern California
 129  DeWayne Brown II          =  +3.88      375  |   +1.22  646 |   +2.66   51 |  +14.76  405 |  Tennessee
 130  Damarion Dennis           =  +3.87      271  |   +0.97  825 |   +2.90   28 |  +25.39   62 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Adrien Stevens            =  +3.87      400  |   +2.66  112 |   +1.21  537 |  +16.52  321 |  Marquette
 132  Arafan Diane              =  +3.87      214  |   +1.96  298 |   +1.91  186 |  +27.53   40 |  Houston
 133  Quentin Jones             =  +3.86      448  |   +3.18   41 |   +0.69  946 |  +13.84  454 |  Saint Louis
 134  Leroy Blyden Jr.          =  +3.85      416  |   +1.21  650 |   +2.64   58 |  +18.19  247 |  Kansas
 135  Trey Kaufman-Renn         =  +3.85      379  |   +1.50  492 |   +2.34   94 |  +19.07  219 |  Kansas
 136  Miles Sadler              =  +3.85      389  |   +2.85   82 |   +1.00  684 |  +19.93  187 |  West Virginia
 137  Aiden Sherrell            =  +3.84      375  |   +2.33  169 |   +1.51  365 |  +25.55   59 |  Indiana
 138  Jamichael Davis           =  +3.83      276  |   +3.04   52 |   +0.80  839 |  +20.40  173 |  Rutgers
 139  Abass Bodija              =  +3.83      317  |   +1.18  672 |   +2.64   53 |  +14.59  414 |  Fordham
 140  Luke Almodovar            =  +3.82      351  |   +3.09   47 |   +0.73  901 |   +9.54  734 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Ace Glass III             =  +3.82      344  |   +2.06  252 |   +1.76  234 |  +30.24   17 |  Vanderbilt
 142  Sadiq White Jr.           =  +3.81      308  |   +1.99  283 |   +1.82  214 |  +20.52  168 |  Syracuse
 143  Jackson Shelstad          =  +3.80      468  |   +1.43  542 |   +2.37   87 |   +9.38  747 |  Louisville
 144  Josh Hubbard              =  +3.79      461  |   +2.22  205 |   +1.57  329 |  +12.44  535 |  Mississippi St.
 145  BJ Davis                  =  +3.79      421  |   +1.41  550 |   +2.38   85 |  +10.50  662 |  Creighton
 146  Brandon Bass Jr.          =  +3.77      283  |   +2.59  127 |   +1.18  560 |  +18.19  245 |  Florida St.
 147  Anthony Robinson II       =  +3.76      291  |   +1.72  393 |   +2.04  148 |  +16.77  312 |  Florida St.
 148  Sebastian Williams-Adams  =  +3.75      334  |   +2.13  224 |   +1.62  300 |  +29.90   22 |  Vanderbilt
 149  Na'jai Hines              =  +3.74      328  |   +2.33  168 |   +1.40  422 |  +17.70  269 |  UConn
 150  Berke Buyuktuncel         =  +3.72      346  |   +2.31  178 |   +1.41  420 |  +29.01   29 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Flory Bidunga             =  +3.72      408  |   +2.51  144 |   +1.21  533 |  +10.07  696 |  Louisville
 152  Skyy Clark                =  +3.72      453  |   +2.92   72 |   +0.80  836 |  +20.68  166 |  LSU
 153  Ivan Kharchenkov          =  +3.72      369  |   +2.72  103 |   +1.00  678 |  +18.05  252 |  Arizona
 154  Chance Gladden            =  +3.72      358  |   +3.43   29 |   +0.28 1373 |  +14.30  427 |  San Diego St.
 155  Santiago Trouet           =  +3.70      274  |   +1.65  423 |   +2.05  144 |  +25.72   55 |  Ole Miss
 156  Joel Foxwell              =  +3.68      481  |   +1.70  401 |   +1.98  163 |  +14.88  399 |  Arizona St.
 157  Jayden Reid               =  +3.67      483  |   +2.18  217 |   +1.49  373 |   +8.42  822 |  Memphis
 158  Benjamin Bill             =  +3.66      334  |   +2.53  138 |   +1.13  591 |  +13.13  489 |  St. Bonaventure
 159  Amadou Seini              =  +3.66      191  |   +1.38  565 |   +2.28  102 |  +27.95   35 |  West Virginia
 160  Isaac Williams            =  +3.65      292  |   +1.52  484 |   +2.13  123 |  +21.37  146 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Juan Fernández            =  +3.65      360  |   +1.54  477 |   +2.10  131 |  +17.06  298 |  South Carolina
 162  Justin Ray                =  +3.65      384  |   +4.48    5 |   -0.83 2506 |  +16.61  318 |  Wake Forest
 163  Isaac Garrett             =  +3.63      320  |   +1.92  310 |   +1.72  256 |  +18.50  232 |  High Point
 164  Davi Remagen              =  +3.63      359  |   +2.29  183 |   +1.34  456 |   +8.65  799 |  UT Martin
 165  Sananda Fru               =  +3.63      347  |   +0.69 1017 |   +2.93   27 |  +18.43  239 |  Marquette
 166  Ryan Prather Jr.          =  +3.63      381  |   +1.65  422 |   +1.98  164 |  +21.23  152 |  Iowa St.
 167  Andrija Jelavic           =  +3.62      365  |   +2.06  254 |   +1.57  334 |  +13.41  477 |  Ohio St.
 168  Chauncey Wiggins          =  +3.60      185  |   +2.55  132 |   +1.05  661 |  +16.77  311 |  Gonzaga
 169  Blake Ellwein             =  +3.60      141  |   +1.68  409 |   +1.92  183 |  +19.84  192 |  South Dakota St.
 170  Kellen Thames             =  +3.60      335  |   +1.84  348 |   +1.76  235 |  +17.05  302 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Baye Ndongo               =  +3.58      408  |   +2.28  186 |   +1.30  478 |  +17.08  296 |  Pittsburgh
 172  Brayden Fagbemi           =  +3.58      174  |   +1.52  486 |   +2.06  140 |  +19.51  201 |  UC Davis
 173  Leonardo Marangon         =  +3.57      210  |   +1.88  327 |   +1.69  272 |  +16.41  327 |  Providence
 174  Mason Williams            =  +3.56      346  |   +1.32  585 |   +2.24  106 |  +13.86  453 |  Seattle U
 175  Javan Buchanan            =  +3.56      241  |   +1.87  334 |   +1.69  270 |  +22.44  120 |  West Virginia
 176  Tyler Boston              =  +3.56      425  |   +0.58 1130 |   +2.98   23 |  +12.91  503 |  Seattle U
 177  Damarius Owens            =  +3.55      250  |   +1.73  392 |   +1.83  213 |  +21.00  158 |  Marquette
 178  Riley Allenspach          =  +3.55      200  |   +2.66  110 |   +0.89  771 |  +26.64   46 |  Cincinnati
 179  Seth Trimble              =  +3.53      246  |   +2.27  187 |   +1.27  499 |  +11.19  614 |  Louisville
 180  Preston Edmead            =  +3.53      455  |   +4.14    8 |   -0.61 2295 |  +13.98  447 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Kyler Theophile           =  +3.53      305  |   +2.02  269 |   +1.51  361 |  +11.03  622 |  Kennesaw St.
 182  Kayden Mingo              =  +3.53      348  |   +2.09  240 |   +1.44  399 |  +17.47  278 |  Baylor
 183  Mark Morano               =  +3.52      308  |   +1.61  438 |   +1.92  184 |  +23.75   94 |  Syracuse
 184  Jason Rivera-Torres       =  +3.52      318  |   +1.14  701 |   +2.38   84 |  +16.34  328 |  High Point
 185  Layne Taylor              =  +3.52      472  |   +2.10  235 |   +1.42  411 |   +9.18  766 |  Arkansas St.
 186  Austin Rapp               =  +3.51      276  |   +1.51  489 |   +2.00  158 |  +13.78  460 |  Wisconsin
 187  Elijah Crawford           =  +3.50      431  |   +1.87  337 |   +1.63  295 |  +11.12  617 |  Villanova
 188  Brian Carter Jr.          =  +3.48      347  |   +2.04  262 |   +1.44  398 |   +8.11  840 |  William & Mary
 189  Dylan Mingo               =  +3.46      295  |   +1.02  792 |   +2.44   80 |  +20.61  167 |  Baylor
 190  David Iweze               =  +3.46      143  |   +2.24  198 |   +1.21  531 |  +30.71   16 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Elijah Williams           =  +3.45      249  |   +2.25  196 |   +1.20  542 |  +22.48  119 |  Baylor
 192  Marcus Scurry             =  +3.44      276  |   +2.84   84 |   +0.60 1025 |  +10.60  651 |  SFA
 193  Simon Majok               =  +3.44      232  |   +1.22  645 |   +2.22  108 |  +19.47  202 |  Nevada
 194  Gavin Walsh               =  +3.44      371  |   +3.12   45 |   +0.32 1329 |  +13.25  481 |  UNCW
 195  Michael Cooper            =  +3.44      387  |   +2.01  272 |   +1.43  404 |  +11.97  563 |  California
 196  Jarin Stevenson           =  +3.43      396  |   +1.77  369 |   +1.66  289 |   +9.47  740 |  North Carolina
 197  DJ Hall                   =  +3.43      387  |   +3.02   57 |   +0.40 1220 |  +19.65  197 |  Texas St.
 198  Drew Cooper               =  +3.42      186  |   +2.12  229 |   +1.29  485 |   +8.01  850 |  Southeast Mo. St.
 199  Blake Harper              =  +3.41      412  |   +2.61  122 |   +0.80  840 |  +12.26  550 |  VCU
 200  Patrick Ngongba           =  +3.40      283  |   +0.68 1035 |   +2.72   45 |  +17.96  256 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Damon Wilkinson           =  +3.39      239  |   +1.45  527 |   +1.94  174 |  +24.35   76 |  Nebraska
 202  Dame Sarr                 =  +3.38      359  |   +0.82  917 |   +2.56   66 |  +17.36  286 |  Duke
 203  Vincent Iwuchukwu         =  +3.37      367  |   +4.01   10 |   -0.64 2326 |  +12.28  548 |  Georgetown
 204  Nick Dorn                 =  +3.35      293  |   +2.13  226 |   +1.22  527 |  +23.94   88 |  Miami (FL)
 205  Fredrick King             =  +3.34      170  |   +2.68  108 |   +0.66  970 |  +15.16  382 |  Creighton
 206  Daniel Culberson          =  +3.34      178  |   +0.69 1019 |   +2.64   54 |  +15.55  363 |  CSUN
 207  Dior Johnson              =  +3.33      457  |   +2.54  137 |   +0.80  842 |   +8.04  845 |  UCF
 208  Tristan Reed              =  +3.33      283  |   +2.10  237 |   +1.24  510 |  +15.00  391 |  Mississippi St.
 209  Jordan Pope               =  +3.33      390  |   +2.61  123 |   +0.71  918 |  +19.89  190 |  Texas A&M
 210  Trent Pierce              =  +3.33      345  |   +2.35  165 |   +0.98  696 |  +14.22  433 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Taj DeGourville           =  +3.32      248  |   +1.77  373 |   +1.55  345 |  +23.03  109 |  Nebraska
 212  Isiah Harwell             =  +3.32      336  |   +2.86   79 |   +0.46 1162 |  +12.66  519 |  Gonzaga
 213  Luka Bogavac              =  +3.30      222  |   +1.34  580 |   +1.97  169 |  +21.22  153 |  Oklahoma St.
 214  Rihards Vavers            =  +3.30      409  |   +2.00  278 |   +1.30  480 |   +9.15  768 |  Memphis
 215  Delrecco Gillespie        =  +3.30      317  |   +1.28  606 |   +2.01  156 |  +19.36  205 |  Houston
 216  Christian Bliss           =  +3.29      308  |   +0.74  988 |   +2.56   67 |  +13.39  478 |  Stanford
 217  Denzel Aberdeen           =  +3.29      388  |   +2.93   68 |   +0.35 1279 |  +17.87  260 |  Florida
 218  Taylen Kinney             =  +3.29      389  |   +2.42  160 |   +0.87  783 |  +17.72  268 |  Kansas
 219  Caleb Williams            =  +3.28      249  |   +2.70  106 |   +0.59 1044 |  +20.03  181 |  Auburn
 220  Chance Westry             =  +3.28      328  |   +1.68  411 |   +1.60  310 |  +12.92  500 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Blue Cain                 =  +3.27      421  |   +1.32  590 |   +1.96  171 |  +15.01  389 |  Georgia
 222  Abdi Bashir Jr.           =  +3.26      328  |   +2.53  139 |   +0.74  895 |  +22.62  117 |  LSU
 223  Tim Ibukunoluwa           =  +3.26      543  |   +1.85  346 |   +1.42  414 |   +7.90  859 |  Siena
 224  Nojus Indrusaitis         =  +3.26      386  |   +2.22  206 |   +1.04  664 |  +12.38  540 |  California
 225  Adam Olsen                =  +3.24      323  |   +1.18  677 |   +2.07  138 |  +19.71  195 |  Auburn
 226  Jaxon Kohler              =  +3.24      330  |   +2.26  193 |   +0.98  694 |  +18.41  240 |  BYU
 227  Nikola Dzepina            =  +3.24      362  |   +1.90  315 |   +1.34  459 |   +8.57  810 |  Washington
 228  Stefan Vaaks              =  +3.23      339  |   +3.36   31 |   -0.12 1781 |  +24.28   77 |  Illinois
 229  Dante Allen               =  +3.23      427  |   +1.64  428 |   +1.59  315 |  +21.58  141 |  Miami (FL)
 230  Tate Sage                 =  +3.22      289  |   +1.46  521 |   +1.77  229 |  +19.08  218 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Markus Burton             =  +3.22      362  |   +2.33  170 |   +0.89  767 |  +23.38  100 |  Indiana
 232  Boden Kapke               =  +3.22      279  |   +2.51  147 |   +0.71  920 |  +25.76   54 |  Nebraska
 233  Aaron McBride             =  +3.22      353  |   +1.04  773 |   +2.17  118 |   +7.58  888 |  LMU (CA)
 234  Damari Wheeler-Thomas     =  +3.22      465  |   +2.57  130 |   +0.65  980 |  +10.92  632 |  Boise St.
 235  Aaron Bradshaw            =  +3.22      259  |   +1.02  788 |   +2.19  113 |  +10.50  660 |  Tennessee St.
 236  Toni Bryant               =  +3.21      360  |   +1.07  757 |   +2.14  121 |  +15.81  354 |  Missouri
 237  Mason Williams            =  +3.20      266  |   +2.55  133 |   +0.65  977 |  +16.19  336 |  Kentucky
 238  Jake Ensminger            =  +3.20      449  |   +1.40  551 |   +1.79  218 |   +7.72  876 |  Santa Clara
 239  Rodney Brown Jr.          =  +3.19      316  |   +1.07  755 |   +2.13  125 |  +11.00  624 |  Seton Hall
 240  Rueben Chinyelu           =  +3.19      343  |   +3.50   25 |   -0.30 1965 |  +19.39  203 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Sam Alexis                =  +3.19      235  |   +2.72  102 |   +0.47 1154 |  +23.82   92 |  Indiana
 242  Collin Chandler           =  +3.19      269  |   +3.62   21 |   -0.43 2093 |  +19.29  209 |  BYU
 243  Wes Enis                  =  +3.18      498  |   +2.45  151 |   +0.73  899 |   +8.49  815 |  Creighton
 244  Jaden Bailes              =  +3.18      286  |   +1.24  631 |   +1.94  173 |  +15.09  385 |  Seattle U
 245  KJ Lewis                  =  +3.18      395  |   +1.49  502 |   +1.69  271 |  +16.82  310 |  Southern California
 246  Jason Schofield           =  +3.17      260  |   +2.27  190 |   +0.90  756 |  +12.80  511 |  Loyola Chicago
 247  Joson Sanon               =  +3.16      307  |   +2.58  129 |   +0.58 1050 |  +21.44  145 |  West Virginia
 248  Anthony Brown Jr          =  +3.16      244  |   +1.43  541 |   +1.73  248 |  +28.80   31 |  Vanderbilt
 249  Isaac Carr                =  +3.16      313  |   +1.59  446 |   +1.56  335 |  +17.06  300 |  Wake Forest
 250  Kolby King                =  +3.16      273  |   +1.82  354 |   +1.33  461 |  +21.00  157 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Karson Templin            =  +3.16      323  |   +2.19  213 |   +0.96  708 |  +23.15  107 |  Utah St.
 252  Sonny Wilson              =  +3.15      555  |   +3.48   27 |   -0.33 1986 |   +7.86  864 |  South Fla.
 253  Latrell Davis             =  +3.15      389  |   +2.42  159 |   +0.72  913 |  +11.65  590 |  San Diego St.
 254  Bryson Howard             =  +3.14      139  |   +1.26  618 |   +1.88  196 |  +25.62   58 |  Duke
 255  Will Hornseth             =  +3.14      365  |   +2.76  100 |   +0.37 1253 |  +23.87   91 |  Utah St.
 256  Alex Steen                =  +3.13      268  |   +2.31  179 |   +0.83  813 |  +17.24  289 |  Florida St.
 257  Brandon Lee               =  +3.13      379  |   +3.07   50 |   +0.06 1588 |  +12.18  556 |  James Madison
 258  Mihailo Petrovic          =  +3.13      262  |   +0.59 1122 |   +2.53   68 |  +11.74  579 |  Seton Hall
 259  Sebastian Wilkins         =  +3.12      231  |   +1.37  568 |   +1.76  237 |  +18.71  230 |  Duke
 260  Ismaila Diagne            =  +3.12      350  |   +1.15  694 |   +1.97  168 |   +7.42  902 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Nikos Chitikoudis         =  +3.11      250  |   +0.88  879 |   +2.23  107 |  +14.91  396 |  Xavier
 262  Jonathan Powell           =  +3.10      498  |   +1.04  780 |   +2.07  137 |  +15.35  375 |  Pittsburgh
 263  Hampton Sanders           =  +3.09      291  |   +2.65  117 |   +0.44 1185 |  +14.00  445 |  Columbia
 264  Mercy Miller              =  +3.09      365  |   +2.81   89 |   +0.28 1368 |  +19.92  188 |  Houston
 265  Nick Janowski             =  +3.09      472  |   +1.50  495 |   +1.59  318 |  +15.18  381 |  Davidson
 266  Kellen Pickett            =  +3.08      401  |   +1.89  322 |   +1.19  552 |  +11.59  594 |  Wright St.
 267  Rodney Rice               =  +3.08      418  |   +1.66  418 |   +1.41  419 |  +14.19  435 |  Southern California
 268  Aaron McGee               =  +3.08      349  |   +1.89  323 |   +1.19  551 |  +12.39  538 |  Arkansas St.
 269  Churchill Abass           =  +3.08      200  |   +2.27  189 |   +0.81  832 |  +13.14  488 |  UCF
 270  Eemeli Yalaho             =  +3.07      201  |   +3.19   40 |   -0.11 1763 |  +19.67  196 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Aidan Mahaney             =  +3.07      304  |   +1.71  396 |   +1.35  448 |  +15.05  387 |  UC Santa Barbara
 272  Solomon Callaghan         =  +3.07      395  |   +1.73  390 |   +1.34  460 |  +21.88  132 |  Utah St.
 273  Kam Williams              =  +3.07      249  |   +0.68 1036 |   +2.39   82 |  +15.31  376 |  Kentucky
 274  Legend Smiley             =  +3.05      420  |   +3.28   34 |   -0.23 1893 |  +15.94  348 |  Oregon St.
 275  Jayden Leverett           =  +3.05      143  |   +1.89  319 |   +1.15  577 |  +34.83    4 |  Vanderbilt
 276  Efeosa Oliogu-Elabor      =  +3.05      319  |   +1.47  511 |   +1.58  325 |  +17.79  265 |  George Mason
 277  Roman Domon               =  +3.05      508  |   +2.23  203 |   +0.82  826 |  +19.14  214 |  Murray St.
 278  Efrem Johnson             =  +3.05      212  |   +2.12  228 |   +0.92  742 |  +18.84  226 |  Virginia Tech
 279  Davion Thompson           =  +3.04      398  |   +2.30  181 |   +0.75  888 |  +14.99  393 |  Arkansas
 280  Hayden Jones              =  +3.03      224  |   +1.07  754 |   +1.96  170 |  +11.27  606 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Christian Jones           =  +3.03      302  |   +2.43  157 |   +0.60 1033 |  +21.73  139 |  Murray St.
 282  Elijah Fisher             =  +3.02      373  |   +1.56  472 |   +1.47  383 |  +10.73  643 |  Seton Hall
 283  Jalen Reece               =  +3.02      187  |   +1.32  586 |   +1.70  265 |  +25.98   51 |  Texas A&M
 284  Silas Demary Jr.          =  +3.02      374  |   +1.97  295 |   +1.05  662 |  +14.56  417 |  UConn
 285  Ofri Naveh                =  +3.02      329  |   +1.95  304 |   +1.07  645 |   +5.82 1061 |  Middle Tenn.
 286  François Wibaut           =  +3.02      223  |   +1.50  496 |   +1.52  358 |  +13.13  490 |  Penn St.
 287  Luigi Suigo               =  +3.01      343  |   +0.65 1061 |   +2.36   90 |  +10.37  674 |  Villanova
 288  DJ Thomas                 =  +3.01      325  |   +0.43 1267 |   +2.58   63 |  +17.06  299 |  TCU
 289  Myles Colvin              =  +3.00      244  |   +1.16  689 |   +1.84  211 |  +20.24  179 |  Cincinnati
 290  Keyshawn Hall             =  +2.99      485  |   +2.08  242 |   +0.91  753 |  +13.54  468 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Christian Hammond         =  +2.99      338  |   +3.04   53 |   -0.04 1696 |  +15.38  372 |  NC State
 292  Edwin Suarez Jr.          =  +2.99      200  |   +2.20  210 |   +0.79  855 |   +9.58  731 |  Temple
 293  Gavin Ward                =  +2.99      321  |   +2.21  208 |   +0.77  866 |   +7.45  899 |  William & Mary
 294  Armoni Zeigler            =  +2.99      432  |   +1.50  491 |   +1.48  377 |  +14.83  402 |  Boston College
 295  Logan Carey               =  +2.98      244  |   +1.13  705 |   +1.85  208 |  +16.03  343 |  Saint Joseph's
 296  Jack Stanton              =  +2.98      334  |   +1.66  420 |   +1.33  465 |   +4.90 1150 |  Princeton
 297  Jaylen Crocker-Johnson    =  +2.98      387  |   +2.44  153 |   +0.54 1084 |  +15.83  353 |  Minnesota
 298  Juke Harris               =  +2.97      327  |   +0.95  831 |   +2.02  154 |  +13.95  449 |  Tennessee
 299  Jasper Johnson            =  +2.97      160  |   +1.00  803 |   +1.97  167 |  +15.68  360 |  Oregon
 300  Brooks Bahr               =  +2.96      195  |   +1.36  573 |   +1.60  309 |  +19.28  210 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Billy Richmond III        =  +2.96      445  |   +1.64  426 |   +1.32  472 |  +14.04  442 |  Arkansas
 302  Cameron Williams          =  +2.96      157  |   +1.62  434 |   +1.33  463 |  +25.42   61 |  Duke
 303  Luke Ertel                =  +2.95      271  |   +2.30  180 |   +0.66  969 |  +10.29  680 |  Purdue
 304  Oziyah Sellers            =  +2.95      427  |   +0.83  914 |   +2.12  129 |  +13.24  482 |  SMU
 305  Christian Gurdak          =  +2.95      299  |   +2.24  201 |   +0.71  923 |  +16.82  309 |  Rutgers
 306  Omari Witherspoon         =  +2.94      363  |   +0.63 1083 |   +2.32   99 |  +17.04  303 |  George Washington
 307  Elijah Mahi               =  +2.94      357  |   +2.16  218 |   +0.78  862 |   +8.65  798 |  Santa Clara
 308  Ben Roseborough           =  +2.94      297  |   +2.10  236 |   +0.84  803 |  +10.22  685 |  Towson
 309  Justin Pippen             =  +2.94      403  |   +2.44  154 |   +0.50 1123 |  +10.78  638 |  Ohio St.
 310  Arminas Vilkas            =  +2.93      299  |   +1.89  320 |   +1.04  663 |   +7.88  863 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Acaden Lewis              =  +2.93      483  |   +1.97  294 |   +0.96  712 |  +21.86  134 |  Miami (FL)
 312  Donovan Atwell            =  +2.93      296  |   +0.64 1068 |   +2.28  103 |  +17.43  279 |  Texas Tech
 313  Dante Censori-Hercules    =  +2.92      212  |   +1.37  569 |   +1.55  344 |   +6.16 1022 |  Portland
 314  Jack Benter               =  +2.92      348  |   +1.99  284 |   +0.93  735 |  +11.68  584 |  Purdue
 315  Kahmare Holmes            =  +2.91      220  |   +1.90  314 |   +1.00  679 |  +19.77  194 |  DePaul
 316  Jordan Butler             =  +2.90      196  |   +1.58  458 |   +1.32  467 |  +15.96  346 |  Furman
 317  Trey McKenney             =  +2.90      473  |   +2.99   59 |   -0.09 1741 |  +10.18  688 |  Michigan
 318  Nolan Adekunle            =  +2.90      314  |   +2.24  199 |   +0.65  975 |  +20.83  163 |  Virginia
 319  Blake Buchanan            =  +2.90      309  |   -0.10 1796 |   +2.99   21 |  +23.30  104 |  Iowa St.
 320  Terrence Hill Jr.         =  +2.89      359  |   +0.25 1450 |   +2.64   55 |  +13.92  450 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Franck Kepnang            =  +2.89      129  |   +0.49 1220 |   +2.40   81 |  +22.01  129 |  Kentucky
 322  ZZ Clark                  =  +2.89      274  |   +1.99  282 |   +0.90  762 |   +8.59  809 |  William & Mary
 323  Michael Gray Jr.          =  +2.88      251  |   +1.09  735 |   +1.78  222 |  +14.12  437 |  Wichita St.
 324  George Kimble III         =  +2.88      268  |   +1.45  526 |   +1.42  407 |  +20.01  183 |  Auburn
 325  Bangot Dak                =  +2.87      225  |   +1.93  308 |   +0.95  719 |  +29.56   25 |  Vanderbilt
 326  ROBBIE.AVILA              =  +2.87      213  |   +1.97  293 |   +0.89  769 |  +18.07  251 |  TCU
 327  Nasir Meyer               =  +2.87      402  |   +1.49  497 |   +1.37  438 |  +12.32  546 |  Wyoming
 328  Christian Collins         =  +2.86      256  |   +1.21  651 |   +1.65  292 |  +17.57  276 |  Southern California
 329  Jalen Stokes              =  +2.85      332  |   +1.67  416 |   +1.18  558 |  +10.78  637 |  UC Davis
 330  Tyler Perkins             =  +2.84      463  |   +0.52 1185 |   +2.32   97 |   +9.25  755 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  London Jemison            =  +2.84      261  |   +3.08   49 |   -0.24 1900 |  +11.64  591 |  Alabama
 332  Tom Koppens               =  +2.84      300  |   +1.88  328 |   +0.96  713 |   +6.30 1006 |  CSU Bakersfield
 333  Armelo Boone              =  +2.84      337  |   +0.65 1060 |   +2.18  115 |   +7.14  934 |  Western Ky.
 334  Vangelis Zougris          =  +2.83      430  |   +2.85   80 |   -0.02 1673 |  +10.98  628 |  Saint Mary's (CA)
 335  Antwone Woolfolk          =  +2.83      271  |   +0.74  985 |   +2.09  134 |  +12.52  530 |  Miami (OH)
 336  Zymicah Wilkins           =  +2.83      213  |   +2.93   70 |   -0.10 1751 |  +19.09  217 |  NC State
 337  Kimani Hamilton           =  +2.83      331  |   +1.22  640 |   +1.61  303 |  +12.98  496 |  Mississippi St.
 338  Cade Phillips             =  +2.83      184  |   +1.63  431 |   +1.20  544 |  +32.03   10 |  Texas A&M
 339  Daniel Freitag            =  +2.83      416  |   +2.95   65 |   -0.13 1785 |  +15.52  364 |  Oregon St.
 340  Luke Wilson               =  +2.82      311  |   +1.42  545 |   +1.40  423 |  +17.81  264 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Kanon Catchings           =  +2.81      393  |   +1.70  407 |   +1.12  608 |  +14.17  436 |  Georgia
 342  Jeremiah Anderson         =  +2.81      268  |   +1.46  518 |   +1.35  453 |   +5.12 1130 |  Merrimack
 343  Darin Smith, Jr.          =  +2.80      236  |   +2.79   91 |   +0.01 1644 |  +18.88  225 |  Rutgers
 344  Corey Stephenson          =  +2.80      365  |   +1.20  656 |   +1.59  317 |  +21.73  138 |  Ole Miss
 345  Garwey Dual               =  +2.79      217  |   +1.38  564 |   +1.41  416 |  +16.04  342 |  Syracuse
 346  Théo Pierre-Justin        =  +2.79      110  |   +1.87  331 |   +0.91  750 |  +29.11   27 |  DePaul
 347  Roko Prkačin              =  +2.78      359  |   +2.51  146 |   +0.27 1386 |   +9.00  778 |  Penn St.
 348  William Berg              =  +2.77      296  |   +1.76  379 |   +1.01  675 |  +12.79  512 |  Wichita St.
 349  Sergej Macura             =  +2.77      105  |   +1.09  736 |   +1.68  278 |  +38.36    1 |  UCLA
 350  Eduardo Klafke            =  +2.76      471  |   +2.32  174 |   +0.44 1186 |   +9.20  761 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Anthony Felesi            =  +2.76      363  |   +0.24 1461 |   +2.53   70 |  +17.94  258 |  Oklahoma St.
 352  Andrija Grbovic           =  +2.75      189  |   +0.75  981 |   +2.00  159 |  +20.92  160 |  Oklahoma St.
 353  Dra Gibbs-Lawhorn         =  +2.75      355  |   +1.62  436 |   +1.13  594 |  +18.36  242 |  Texas Tech
 354  Brad Longcor III          =  +2.75      390  |   +2.06  248 |   +0.68  950 |   +8.44  820 |  Santa Clara
 355  Daniel Jacobsen           =  +2.74      398  |   +2.43  155 |   +0.31 1338 |  +10.06  697 |  Purdue
 356  Promis N'Landu            =  +2.74      268  |   +2.24  200 |   +0.50 1121 |  +19.02  220 |  George Washington
 357  Gustav Winther            =  +2.73      254  |   +1.59  447 |   +1.14  587 |   +5.75 1063 |  Evansville
 358  Ryder Frost               =  +2.73      208  |   +1.12  714 |   +1.60  306 |  +21.56  143 |  George Washington
 359  Azavier Robinson          =  +2.73      254  |   +2.31  177 |   +0.41 1211 |  +24.94   69 |  UCLA
 360  John Carter               =  +2.72      290  |   +0.53 1179 |   +2.19  114 |  +17.24  290 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Marcus Spears Jr.         =  +2.72      309  |   +0.35 1365 |   +2.37   86 |  +24.05   84 |  Texas
 362  Thierry Darlan            =  +2.72      284  |   +3.15   43 |   -0.43 2092 |   +8.44  821 |  Santa Clara
 363  Semaj Stampley            =  +2.72      299  |   +2.76   99 |   -0.05 1700 |   +8.73  793 |  South Dakota St.
 364  Mantas Juzenas            =  +2.70      534  |   +2.78   95 |   -0.08 1732 |   +9.81  719 |  Saint Mary's (CA)
 365  Tre Holloman              =  +2.70      360  |   +1.58  456 |   +1.12  609 |  +11.89  565 |  Grand Canyon
 366  Bobby Durkin              =  +2.70      311  |   +1.99  281 |   +0.71  930 |  +16.44  322 |  Minnesota
 367  Connor May                =  +2.70      175  |   +0.35 1360 |   +2.35   92 |   +6.87  953 |  Yale
 368  Joe Sterling              =  +2.69      188  |   +2.12  231 |   +0.58 1054 |  +28.46   33 |  Texas
 369  Jahda Swann               =  +2.69      116  |   +1.14  700 |   +1.55  346 |  +22.05  127 |  UCF
 370  Xavion Staton             =  +2.69      358  |   +2.96   64 |   -0.27 1932 |  +17.42  283 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Dylan Grant               =  +2.67      272  |   +1.12  722 |   +1.55  341 |  +13.45  473 |  Charlotte
 372  Kaden Gumbs               =  +2.67      245  |   +1.70  406 |   +0.97  700 |  +23.88   90 |  Texas St.
 373  Ian Inman                 =  +2.67      312  |   +1.94  305 |   +0.73  902 |  +12.02  561 |  Colorado
 374  Jamarion Batemon          =  +2.67      315  |   +1.81  356 |   +0.85  792 |  +21.97  131 |  Iowa St.
 375  Luke Moore                =  +2.66      365  |   +0.92  859 |   +1.75  239 |   +1.79 1428 |  Central Ark.
 376  Kyan Evans                =  +2.66      416  |   +2.13  225 |   +0.53 1092 |  +14.70  409 |  Minnesota
 377  Mading Kuany              =  +2.66      140  |   +0.77  969 |   +1.89  191 |  +22.72  116 |  Georgia
 378  Tahaad Pettiford          =  +2.65      322  |   +2.20  212 |   +0.46 1165 |  +17.70  270 |  Auburn
 379  Juslin Bodo Bodo          =  +2.65      185  |   +1.44  529 |   +1.21  538 |  +23.33  103 |  Baylor
 380  Teagan Moore              =  +2.65      376  |   +1.30  599 |   +1.34  454 |   +6.47  992 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Derrion Reid              =  +2.64      375  |   +1.18  675 |   +1.47  387 |  +11.80  573 |  Oklahoma
 382  Jaylen Lawal              =  +2.64      351  |   +0.84  908 |   +1.81  217 |  +11.85  569 |  Tulsa
 383  Rylan Griffen             =  +2.64      354  |   +0.76  979 |   +1.89  192 |  +17.03  304 |  Texas A&M
 384  Keyshuan Tillery          =  +2.64      452  |   +2.21  207 |   +0.43 1203 |   +9.38  748 |  Charlotte
 385  Lateef Patrick Jr         =  +2.64      366  |   +3.16   42 |   -0.52 2186 |  +11.67  586 |  Fordham
 386  Jaden Toombs              =  +2.64      352  |   +2.00  279 |   +0.64  989 |  +14.77  404 |  SMU
 387  RJ Keene                  =  +2.63      189  |   +0.78  956 |   +1.85  207 |  +16.15  337 |  NC State
 388  Kai Shinholster           =  +2.63      212  |   +0.49 1219 |   +2.14  122 |  +17.19  292 |  Minnesota
 389  Dimp Pernell              =  +2.63      323  |   +0.32 1380 |   +2.30  101 |  +21.32  150 |  Texas St.
 390  Antwane Daniels           =  +2.62      185  |   -0.11 1802 |   +2.73   43 |  +12.24  553 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Keitenn Bristow           =  +2.62      147  |   +1.05  770 |   +1.57  328 |  +16.87  308 |  Alabama
 392  Hudson Greer              =  +2.62      282  |   +0.37 1332 |   +2.24  105 |  +10.46  665 |  Creighton
 393  Tariq Francis             =  +2.62      353  |   +1.42  546 |   +1.20  539 |  +14.96  394 |  Rutgers
 394  Evan Chatman              =  +2.61      217  |   +0.15 1554 |   +2.46   79 |  +19.94  185 |  Baylor
 395  Lefteris Liotopoulos      =  +2.61      236  |   +0.84  904 |   +1.77  230 |  +16.09  340 |  St. John's (NY)
 396  Sharron Young             =  +2.60      389  |   +0.70 1015 |   +1.90  188 |   +5.50 1091 |  Western Ky.
 397  Tahj Staveskie            =  +2.60      321  |   +0.72 1001 |   +1.88  195 |  +12.36  543 |  Akron
 398  Braeden Shrewsberry       =  +2.60      431  |   +2.64  120 |   -0.04 1692 |  +12.85  506 |  Notre Dame
 399  Isaiah Denis              =  +2.59      119  |   +1.20  655 |   +1.39  427 |  +19.61  198 |  North Carolina
 400  Felix Kossaras            =  +2.59      339  |   +1.44  534 |   +1.15  583 |  +16.96  305 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Kristian Payne            =  +2.58      138  |   +1.31  596 |   +1.28  496 |  +12.77  513 |  CSU Bakersfield
 402  Xaivian Lee               =  +2.58      295  |   -0.25 1958 |   +2.83   33 |  +12.46  534 |  Gonzaga
 403  Ousmane Ndiaye            =  +2.58      192  |   +2.14  222 |   +0.43 1198 |  +15.02  388 |  Kentucky
 404  James Scott               =  +2.57      354  |   +1.63  432 |   +0.94  723 |  +14.71  408 |  Georgia
 405  Braedan Lue               =  +2.57      201  |   +0.71 1004 |   +1.86  203 |  +16.11  339 |  Tennessee
 406  Jordan Ross               =  +2.57      351  |   +2.01  275 |   +0.56 1063 |  +10.98  629 |  California
 407  Ben Kopetzki              =  +2.57      406  |   +0.89  871 |   +1.67  280 |   +3.80 1252 |  App State
 408  Braden Frager             =  +2.57      409  |   +2.13  227 |   +0.44 1188 |  +21.64  140 |  Nebraska
 409  Jalen Haynes              =  +2.56      428  |   +2.10  239 |   +0.47 1153 |   +6.66  977 |  Southern Ill.
 410  Trent Lincoln             =  +2.56      177  |   +0.83  913 |   +1.73  251 |  +22.79  115 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Deron Rippey Jr.          =  +2.54      160  |   +0.52 1191 |   +2.03  152 |  +22.18  125 |  Duke
 412  Dominick Stewart          =  +2.54      421  |   +1.86  341 |   +0.68  947 |   +7.66  880 |  Richmond
 413  Gabriel Pozzato           =  +2.53      257  |   +1.42  548 |   +1.12  606 |  +14.89  398 |  Xavier
 414  Tyler Johnson             =  +2.53      299  |   +0.92  851 |   +1.61  302 |  +14.62  412 |  Virginia Tech
 415  Mackenzie Mgbako          =  +2.53      386  |   +1.85  345 |   +0.68  951 |  +19.02  221 |  Texas A&M
 416  Josiah Moseley            =  +2.53      180  |   -0.68 2335 |   +3.21   14 |  +24.00   85 |  Texas Tech
 417  Amari Reed                =  +2.53      110  |   +1.80  360 |   +0.73  908 |  +17.88  259 |  SFA
 418  Kingston Tosi             =  +2.53      373  |   +1.44  531 |   +1.08  632 |  +21.17  155 |  Utah St.
 419  Fred Payne                =  +2.53      379  |   +3.04   51 |   -0.51 2181 |   +7.21  927 |  Oregon
 420  Barrington Hargress       =  +2.52      433  |   +1.81  357 |   +0.71  925 |   +8.82  790 |  Colorado


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Mason Klabo               =  +2.51      341  |   +2.66  113 |   -0.15 1807 |   +8.27  828 |  Illinois St.
 422  Alex Samodurov            =  +2.51      145  |   +1.02  786 |   +1.49  374 |  +17.07  297 |  North Carolina
 423  Josh Pascarelli           =  +2.51      451  |   +0.95  834 |   +1.56  336 |   +4.18 1218 |  Colorado St.
 424  Isaiah West               =  +2.51      308  |   -0.48 2172 |   +2.99   22 |   +6.73  969 |  Belmont
 425  Paul McNeil, Jr.          =  +2.51      483  |   +1.86  340 |   +0.64  984 |  +12.05  560 |  NC State
 426  Jaden Henley              =  +2.51      379  |   +0.41 1296 |   +2.09  133 |  +12.84  507 |  Grand Canyon
 427  Sam Hughes                =  +2.50      376  |   +1.47  514 |   +1.03  667 |   +7.52  895 |  Boston U.
 428  Louie Semona              =  +2.50      179  |   +1.51  487 |   +0.99  692 |  +13.70  464 |  Illinois St.
 429  Evan Ipsaro               =  +2.50      327  |   +1.18  680 |   +1.32  468 |  +10.40  670 |  Miami (OH)
 430  Elyjah Freeman            =  +2.50      351  |   +1.60  441 |   +0.90  765 |  +23.76   93 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Kash Polk                 =  +2.49      225  |   +1.44  532 |   +1.05  658 |   +5.95 1043 |  Jacksonville St.
 432  Tru Washington            =  +2.49      445  |   +1.02  789 |   +1.47  385 |   +9.36  751 |  Xavier
 433  JRob Croy                 =  +2.48      264  |   +1.52  483 |   +0.96  715 |  +18.74  228 |  Arizona St.
 434  Alvaro Folgueiras         =  +2.48      363  |   +2.02  268 |   +0.45 1169 |   +9.21  760 |  Louisville
 435  Tanner Toolson            =  +2.48      374  |   +2.78   94 |   -0.30 1967 |  +15.73  356 |  TCU
 436  Spencer Mahoney           =  +2.47      162  |   +1.25  622 |   +1.22  520 |   +5.71 1068 |  Denver
 437  Rowan Brumbaugh           =  +2.47      275  |   +0.79  948 |   +1.67  279 |  +13.45  474 |  SMU
 438  Zoom Diallo               =  +2.46      370  |   +0.99  810 |   +1.47  381 |  +11.76  576 |  Kentucky
 439  Pietro Iannuzzi           =  +2.46      123  |   +0.47 1238 |   +1.99  161 |  +12.35  544 |  CSU Bakersfield
 440  Kalek House               =  +2.46      243  |   +1.16  688 |   +1.29  484 |  +12.17  557 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Mekhi Mason               =  +2.45      427  |   +1.37  566 |   +1.08  634 |   +9.06  773 |  San Jose St.
 442  Brayden O'Connor          =  +2.44      413  |   +0.52 1186 |   +1.92  179 |  +15.00  392 |  George Mason
 443  Jakub Nečas               =  +2.44      326  |   +1.34  576 |   +1.10  626 |  +17.42  284 |  South Carolina
 444  Davis Fogle               =  +2.43      402  |   +1.20  662 |   +1.24  512 |   +9.39  744 |  Gonzaga
 445  Caden Hinker              =  +2.42      345  |   +2.78   93 |   -0.36 2012 |   +7.32  916 |  Lamar University
 446  Jahnathan Lamothe         =  +2.42      289  |   +0.36 1348 |   +2.06  143 |  +11.48  598 |  UNCW
 447  Braden East               =  +2.42      161  |   +0.92  857 |   +1.51  367 |  +23.98   86 |  Houston
 448  Jahari Long               =  +2.41      372  |   +1.47  509 |   +0.94  726 |  +11.94  564 |  Wichita St.
 449  C.J. Cox                  =  +2.41      379  |   +2.97   61 |   -0.55 2227 |  +10.10  694 |  Purdue
 450  Fawaz "Tacko" Ifaola      =  +2.41      246  |   +2.03  266 |   +0.38 1237 |   +5.91 1051 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  T.O. Barrett              =  +2.41      196  |   +0.73  992 |   +1.68  275 |  +28.84   30 |  Vanderbilt
 452  Chris Loofe               =  +2.41      316  |   +1.56  468 |   +0.85  796 |  +12.91  502 |  Tulsa
 453  Robert Miller III         =  +2.41      198  |   +1.16  692 |   +1.25  505 |  +22.80  114 |  Miami (FL)
 454  Joshua Dent               =  +2.40      527  |   +2.41  161 |   -0.01 1660 |   +9.38  749 |  Saint Mary's (CA)
 455  Matthew Willenborg        =  +2.39      317  |   +1.76  378 |   +0.63 1005 |   +7.21  926 |  Cal St. Fullerton
 456  Reed Bailey               =  +2.39      183  |   +0.86  897 |   +1.53  355 |  +16.63  316 |  St. John's (NY)
 457  Alex Dickeson             =  +2.39      388  |   +1.80  362 |   +0.59 1042 |   +9.85  715 |  Colorado
 458  Aleksas Bieliauskas       =  +2.39      326  |   +0.81  929 |   +1.58  324 |  +14.86  400 |  South Carolina
 459  MJ Collins                =  +2.38      379  |   +0.97  824 |   +1.42  412 |  +17.79  266 |  Cincinnati
 460  Austin Herro              =  +2.38      272  |   +1.95  301 |   +0.43 1201 |   +7.56  891 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Parker Gerrits            =  +2.38      322  |   +0.85  900 |   +1.53  354 |  +13.20  484 |  Wyoming
 462  Baraka Okojie             =  +2.38      392  |   +0.34 1368 |   +2.04  147 |  +15.10  384 |  George Mason
 463  Patrick Wessler           =  +2.38      372  |   +1.66  419 |   +0.71  919 |  +11.25  608 |  UNCW
 464  Petar Majstorovic         =  +2.38      390  |   +1.40  552 |   +0.98  699 |   +8.61  805 |  Pepperdine
 465  Jeremiah Wilkinson        =  +2.37      268  |   +0.43 1270 |   +1.94  175 |  +18.93  222 |  Arkansas
 466  Colin Porter              =  +2.37      176  |   +1.29  603 |   +1.08  636 |  +16.00  345 |  Marquette
 467  Miro Little               =  +2.37      275  |   +1.13  704 |   +1.23  514 |  +14.43  422 |  UC Santa Barbara
 468  Nate Pickens              =  +2.36      223  |   +1.15  698 |   +1.22  523 |  +17.65  273 |  BYU
 469  Bruce Branch III          =  +2.36      402  |   -0.57 2251 |   +2.94   26 |  +15.68  359 |  BYU
 470  Derwin Hodge              =  +2.36      229  |   +0.48 1225 |   +1.88  197 |   -0.13 1591 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Jean Aranguren            =  +2.36      348  |   +1.88  329 |   +0.48 1145 |  +16.14  338 |  George Washington
 472  Kyle Jorgensen            =  +2.36      401  |   +1.46  522 |   +0.90  757 |   +5.95 1045 |  Colorado St.
 473  Aden Holloway             =  +2.36      388  |   +1.73  388 |   +0.62 1009 |   +4.58 1176 |  Alabama
 474  Cord Stansberry           =  +2.35      159  |   +1.71  398 |   +0.64  990 |  +13.09  492 |  Missouri
 475  Elzie Harrington          =  +2.35      350  |   +0.93  847 |   +1.43  403 |  +13.02  493 |  San Diego St.
 476  Eric Mahaffey             =  +2.35      220  |   +1.43  540 |   +0.92  739 |  +18.48  233 |  Cincinnati
 477  Micah Robinson            =  +2.35      461  |   +2.01  274 |   +0.34 1297 |  +13.56  467 |  TCU
 478  Riley Kugel               =  +2.35      352  |   +2.00  277 |   +0.34 1296 |   +8.06  844 |  UCF
 479  Jaion Pitt                =  +2.33      412  |   +1.28  609 |   +1.06  654 |   +4.73 1159 |  Pacific
 480  Trey Parker               =  +2.33      313  |   +0.72  995 |   +1.61  305 |   +9.73  724 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  CJ Shaw                   =  +2.32      311  |   +0.64 1071 |   +1.67  281 |  +13.92  451 |  UC Santa Barbara
 482  Josh Scovens              =  +2.31      486  |   +1.34  579 |   +0.97  702 |  +13.99  446 |  Davidson
 483  Kamrin Oriol              =  +2.31      213  |   +2.33  171 |   -0.02 1671 |  +14.33  426 |  Akron
 484  Cooper Bowser             =  +2.31      349  |   +0.15 1546 |   +2.15  120 |  +15.68  361 |  Arkansas
 485  Caleb Williams            =  +2.29      321  |   +1.89  321 |   +0.40 1226 |  +11.07  618 |  Georgetown
 486  Jan Vide                  =  +2.29      122  |   +0.70 1014 |   +1.59  316 |  +24.50   71 |  Virginia
 487  Marcus Johnson            =  +2.28      342  |   +1.93  306 |   +0.35 1290 |  +14.20  434 |  South Carolina
 488  Jax Kerr                  =  +2.28      243  |   +2.33  173 |   -0.05 1698 |  +16.58  319 |  Saint Louis
 489  Khadim Mboup              =  +2.28      251  |   +0.68 1028 |   +1.60  313 |  +16.34  329 |  BYU
 490  Roddy Gayle Jr.           =  +2.28      337  |   +0.42 1286 |   +1.85  206 |   +9.33  753 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Filip Petkovski           =  +2.27      345  |   +1.46  519 |   +0.81  828 |   +5.98 1041 |  UT Martin
 492  Sam Brown                 =  +2.27      452  |   +1.51  488 |   +0.76  885 |  +13.80  458 |  Davidson
 493  Dillon Battie             =  +2.27      339  |   +1.91  312 |   +0.35 1277 |  +11.35  604 |  Wichita St.
 494  Luca Vincini              =  +2.26      162  |   +0.85  902 |   +1.42  410 |  +17.64  274 |  San Diego St.
 495  Amarri Monroe             =  +2.26      328  |   +1.74  385 |   +0.52 1102 |  +16.69  314 |  Syracuse
 496  Brock Harding             =  +2.25      469  |   +1.92  311 |   +0.34 1303 |  +13.53  469 |  TCU
 497  Nolan Minessale           =  +2.25      301  |   +0.54 1173 |   +1.71  257 |  +14.84  401 |  Marquette
 498  PJ Haggerty               =  +2.25      346  |   +0.20 1498 |   +2.05  145 |  +14.30  429 |  Texas A&M
 499  Chris Davis Jr            =  +2.25      493  |   +2.05  257 |   +0.20 1449 |   +7.32  915 |  South Fla.
 500  Terry Copeland Jr.        =  +2.24      227  |   -0.12 1810 |   +2.36   91 |  +11.61  593 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Ahmad Nowell              =  +2.24      281  |   +1.38  562 |   +0.86  785 |  +14.57  416 |  VCU
 502  Justin Kirby              =  +2.23      308  |   +0.63 1084 |   +1.61  304 |  +10.23  684 |  Miami (OH)
 503  Drew Fielder              =  +2.23      318  |   +1.88  324 |   +0.35 1292 |   +6.80  959 |  Alabama
 504  Cooper Campbell           =  +2.23      339  |   +1.85  343 |   +0.37 1251 |  +10.04  702 |  Liberty
 505  Samis Calderon            =  +2.23      335  |   +0.81  931 |   +1.42  409 |   +9.83  716 |  Butler
 506  Efe Demirel               =  +2.22      317  |   +1.11  723 |   +1.11  615 |  +12.31  547 |  Grand Canyon
 507  Colben Landrew            =  +2.22      411  |   +0.99  813 |   +1.23  513 |  +12.49  532 |  UConn
 508  Jerrell Colbert           =  +2.22      168  |   +0.67 1044 |   +1.55  343 |  +14.66  410 |  McNeese
 509  Davion Hannah             =  +2.22      206  |   +0.45 1254 |   +1.77  226 |  +20.44  172 |  South Carolina
 510  Patton Pinkins            =  +2.21      343  |   +0.22 1474 |   +1.99  162 |  +21.33  149 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Brewer Carruth            =  +2.21      137  |   +0.03 1664 |   +2.18  116 |   +4.39 1193 |  Southern Miss.
 512  Jaylen Benard             =  +2.20      414  |   +2.08  243 |   +0.13 1526 |   +2.80 1350 |  Longwood
 513  Justin Begg               =  +2.20      326  |   +1.30  600 |   +0.91  755 |   +1.54 1447 |  Sam Houston
 514  Matas Deniusas            =  +2.20      321  |   +1.27  613 |   +0.93  736 |  +12.14  558 |  Rhode Island
 515  Noah Barnett              =  +2.20      325  |   +2.54  134 |   -0.35 2000 |   +4.02 1238 |  Vermont
 516  Tomislav Buljan           =  +2.19      302  |   +2.16  219 |   +0.03 1621 |  +10.77  640 |  Maryland
 517  Kamai Samuels             =  +2.18      311  |   +3.03   56 |   -0.84 2521 |   +9.44  742 |  Tennessee Tech
 518  Malique Ewin              =  +2.18      298  |   +1.98  289 |   +0.20 1441 |   +7.88  862 |  Oregon
 519  Gicarri Harris            =  +2.18      299  |   +2.98   60 |   -0.79 2470 |  +10.55  656 |  Purdue
 520  Avantae Parker            =  +2.18      390  |   +1.17  683 |   +1.01  674 |   +2.78 1351 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Diego Trejo-Delgado       =  +2.18      206  |   +1.12  719 |   +1.06  648 |   +4.62 1170 |  Idaho
 522  Martin Carrere            =  +2.16      119  |   +1.23  633 |   +0.93  731 |  +28.11   34 |  Virginia
 523  Jacolb Fredson-Cole       =  +2.16      435  |   +2.05  258 |   +0.11 1545 |   +4.87 1153 |  Georgia St.
 524  Garrett Sundra            =  +2.16      339  |   +1.10  730 |   +1.06  650 |  +10.75  641 |  James Madison
 525  Josh Gatete               =  +2.16      271  |   +1.22  644 |   +0.94  727 |   +8.87  788 |  Air Force
 526  Torey Alston              =  +2.16      318  |   +2.68  109 |   -0.52 2202 |  +11.72  581 |  VCU
 527  Denton Forsythe           =  +2.16      182  |   +0.65 1064 |   +1.51  363 |  +16.29  332 |  Tulsa
 528  Malachi Richmond          =  +2.15      240  |   +1.63  433 |   +0.52 1095 |   +0.30 1554 |  Eastern Wash.
 529  Jaquay Randolph           =  +2.15      357  |   +1.49  498 |   +0.66  967 |   +1.22 1470 |  Portland St.
 530  Tajh Ariza                =  +2.15      211  |   +0.47 1241 |   +1.69  273 |   +9.38  746 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Rubén Prey                =  +2.14      404  |   +0.70 1012 |   +1.45  396 |  +12.58  525 |  St. John's (NY)
 532  James Nnaji               =  +2.14      111  |   +0.37 1344 |   +1.78  224 |  +23.08  108 |  George Mason
 533  Warren Keel               =  +2.14      329  |   +1.71  400 |   +0.43 1196 |   -1.36 1711 |  Radford
 534  RJ Johnson                =  +2.14      358  |   +0.43 1277 |   +1.71  261 |  +11.07  619 |  Mississippi St.
 535  Parker Robinson           =  +2.14      170  |   +1.63  429 |   +0.50 1120 |  +21.81  135 |  Oklahoma St.
 536  Gavin Placide             =  +2.13      422  |   +1.12  721 |   +1.02  672 |  +13.89  452 |  Wake Forest
 537  Tristian Ford             =  +2.13      417  |   +2.49  150 |   -0.35 2004 |   +8.61  806 |  Dayton
 538  Karim Rtail               =  +2.13      211  |   +3.14   44 |   -1.00 2647 |   +5.48 1092 |  Campbell
 539  Isaia Howard              =  +2.13      335  |   +1.45  524 |   +0.68  958 |  +14.73  407 |  Iowa
 540  Matt Able                 =  +2.13      399  |   +1.82  355 |   +0.31 1335 |   +7.48  897 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Kevin Patton Jr.          =  +2.13      301  |   +1.58  459 |   +0.55 1077 |   -4.85 2041 |  Bethune-Cookman
 542  Conrad Martinez           =  +2.12      221  |   +0.92  850 |   +1.20  543 |  +16.88  307 |  High Point
 543  Josiah Lake II            =  +2.11      470  |   +1.74  384 |   +0.36 1263 |  +14.11  438 |  Oregon St.
 544  Andrew Phillips           =  +2.11      221  |   +2.25  194 |   -0.15 1809 |  +19.37  204 |  George Washington
 545  DaKari Spear              =  +2.10      184  |   -0.51 2203 |   +2.62   60 |  +24.65   70 |  Texas Tech
 546  Amani Hansberry           =  +2.10      396  |   +1.49  500 |   +0.61 1018 |  +13.44  475 |  Virginia Tech
 547  Kam Craft                 =  +2.10      417  |   +1.42  544 |   +0.68  953 |   +7.45  900 |  Georgia Tech
 548  Dillan Shaw               =  +2.10      474  |   +1.66  421 |   +0.44 1184 |  +12.71  516 |  Arizona St.
 549  Timothy Bollin            =  +2.10      322  |   -0.11 1806 |   +2.21  110 |   +5.94 1046 |  Brown
 550  Paulius Murauskas         =  +2.09      501  |   +1.33  582 |   +0.76  882 |  +12.99  495 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Rashad King               =  +2.09      523  |   +1.32  584 |   +0.77  872 |   -1.59 1734 |  Northeastern
 552  Isaiah Sy                 =  +2.09      269  |   +0.71 1003 |   +1.38  437 |  +11.69  583 |  San Diego St.
 553  Armon Almuttar            =  +2.08      130  |   +0.52 1189 |   +1.56  337 |   +7.10  938 |  Northwestern St.
 554  Tavari Johnson            =  +2.08      399  |   +2.66  115 |   -0.57 2250 |   +5.63 1075 |  Col. of Charleston
 555  Noah Taitz                =  +2.08      153  |   +0.95  835 |   +1.13  590 |   +3.13 1322 |  Lindenwood
 556  Carmelo Pacheco           =  +2.08      268  |   +2.89   74 |   -0.81 2481 |   +7.89  861 |  UCF
 557  Magoon Gwath              =  +2.08      263  |   +0.30 1403 |   +1.77  225 |  +14.43  424 |  DePaul
 558  Alem Fejzic               =  +2.07      106  |   +0.88  878 |   +1.18  555 |   +6.39  998 |  Southern Ind.
 559  Amari Evans               =  +2.07      239  |   +1.77  371 |   +0.29 1357 |  +26.28   47 |  Texas
 560  Joey Chammaa              =  +2.06      428  |   +1.15  697 |   +0.92  748 |   +7.89  860 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Imanuel Zorgvol           =  +2.06      201  |   +0.69 1020 |   +1.37  439 |   +1.43 1454 |  Hofstra
 562  Zaide Lowery              =  +2.06      280  |   +0.74  987 |   +1.33  466 |   +9.15  769 |  Dayton
 563  Bubz Alvarez              =  +2.06      280  |   +1.37  567 |   +0.69  942 |   +7.15  932 |  Houston Christian
 564  Jojo McIver               =  +2.06      330  |   +0.92  849 |   +1.14  588 |   +5.18 1126 |  Colorado St.
 565  Nils Cooper               =  +2.05      334  |   +0.76  976 |   +1.29  483 |   +8.10  841 |  UC Irvine
 566  Naithan George            =  +2.05      458  |   +0.67 1038 |   +1.38  436 |  +14.51  418 |  Pittsburgh
 567  Christian Brown           =  +2.05      105  |   +1.27  614 |   +0.78  864 |  +29.99   20 |  Ole Miss
 568  Iyran Francis Jr.         =  +2.05      288  |   +0.88  881 |   +1.17  569 |   +9.58  729 |  Louisiana Tech
 569  Alex Zakheim              =  +2.04      193  |   +1.01  796 |   +1.03  670 |  +11.80  572 |  Boston U.
 570  Malik Presley             =  +2.04      172  |   +0.80  938 |   +1.24  509 |  +19.53  199 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Arne Osojnik              =  +2.04      147  |   -0.09 1778 |   +2.12  126 |   +6.82  956 |  Northwestern St.
 572  Izzy Miles                =  +2.04      207  |   +1.24  627 |   +0.80  843 |   +4.19 1215 |  Northwestern St.
 573  Chris Howell              =  +2.04      240  |   +2.08  241 |   -0.05 1699 |  +11.67  587 |  New Mexico
 574  Jalen Haralson            =  +2.03      231  |   +2.04  260 |   -0.01 1661 |  +12.92  501 |  Tennessee
 575  Bryson Tiller             =  +2.03      377  |   +1.17  687 |   +0.87  784 |  +11.67  585 |  Missouri
 576  Chaz Watson               =  +2.03      298  |   +1.83  351 |   +0.20 1446 |   +9.24  756 |  Arkansas St.
 577  Andreas Holst             =  +2.03      144  |   +2.28  184 |   -0.25 1910 |   +8.55  811 |  FIU
 578  Jonas Boulefaa            =  +2.03      206  |   +1.58  461 |   +0.46 1168 |  +21.47  144 |  Murray St.
 579  Cole Franklin             =  +2.03      276  |   +0.87  890 |   +1.16  571 |   +5.94 1047 |  North Texas
 580  Sammy Jackson             =  +2.02      120  |   +0.69 1025 |   +1.34  457 |  +23.59   98 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Mike Nwoko                =  +2.02      307  |   -0.10 1797 |   +2.12  128 |  +11.59  595 |  Xavier
 582  Darren Buchanan Jr.       =  +2.02      317  |   +0.61 1096 |   +1.41  421 |  +13.62  466 |  Rutgers
 583  Shon Abaev                =  +2.02      192  |   +1.10  732 |   +0.92  746 |  +21.80  136 |  Florida St.
 584  Davante Hackett           =  +2.02      235  |   +1.80  361 |   +0.21 1435 |  +10.57  653 |  Tennessee Tech
 585  Max Vanlaningham          =  +2.02      113  |   +0.51 1199 |   +1.51  366 |   +5.31 1110 |  Long Beach St.
 586  Xavier Edmonds            =  +2.01      347  |   +1.34  581 |   +0.68  959 |  +15.12  383 |  TCU
 587  Guillaume Grotzinger      =  +2.01      365  |   +0.28 1419 |   +1.73  250 |   +6.92  947 |  Loyola Chicago
 588  Xzayvier Brown            =  +2.01      328  |   +0.30 1404 |   +1.70  263 |   +8.02  848 |  Oklahoma
 589  Kalu Anya                 =  +2.00      175  |   +0.22 1480 |   +1.78  223 |  +20.16  180 |  Virginia
 590  Alex Lloyd                =  +2.00      180  |   +1.98  290 |   +0.03 1629 |  +22.41  122 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  JaQualon "JQ" Roberts     =  +2.00      177  |   +0.94  837 |   +1.06  653 |  +18.59  231 |  Davidson
 592  Niccolo Moretti           =  +2.00      292  |   +1.38  563 |   +0.62 1010 |  +10.57  654 |  Lamar University
 593  Ethan Roberts             =  +2.00      334  |   +1.10  731 |   +0.90  761 |  +14.43  423 |  Notre Dame
 594  Kory Mincy                =  +1.99      392  |   +0.68 1029 |   +1.31  476 |  +14.09  440 |  South Carolina
 595  Tylik Weeks               =  +1.99      425  |   +0.78  957 |   +1.21  534 |   +5.99 1039 |  Memphis
 596  Adrian Myers              =  +1.99      358  |   +1.18  678 |   +0.81  833 |  +10.05  700 |  James Madison
 597  Max Weisbrod              =  +1.98      427  |   +3.91   13 |   -1.93 3127 |   +3.71 1256 |  NIU
 598  Tanner Davis              =  +1.98      137  |   +1.36  572 |   +0.62 1011 |  +11.78  574 |  Utah Valley
 599  Anthony Nimani            =  +1.97      247  |   +0.85  898 |   +1.12  604 |   +5.57 1082 |  Cornell
 600  Caleb Sanders             =  +1.97      353  |   +2.96   63 |   -0.99 2636 |   +6.12 1025 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Mason Bendinger           =  +1.96      200  |   +1.61  439 |   +0.36 1275 |   +8.99  779 |  Western Mich.
 602  Joah Chappelle            =  +1.96      287  |   +0.79  949 |   +1.17  568 |   +5.89 1054 |  Tulane
 603  Jaden Brown               =  +1.95      172  |   +0.44 1256 |   +1.51  362 |   +9.98  706 |  Fairfield
 604  KJ LaMonte                =  +1.94      354  |   +0.79  950 |   +1.15  581 |   -1.67 1748 |  Mercer
 605  Ahmere Carson             =  +1.94      338  |   +0.94  839 |   +1.00  685 |   +0.15 1566 |  Green Bay
 606  Thomas Bassong            =  +1.93      290  |   +1.38  559 |   +0.55 1074 |  +12.67  518 |  Mississippi St.
 607  Ty Owens                  =  +1.93      340  |   +1.23  632 |   +0.69  938 |   +8.61  804 |  Tennessee Tech
 608  Rob Lee Jr.               =  +1.93      258  |   +1.61  440 |   +0.32 1322 |   +6.02 1034 |  Western Mich.
 609  Kai Rogers                =  +1.93      250  |   +0.39 1324 |   +1.54  353 |   +9.39  745 |  Oklahoma
 610  Braeden Smith             =  +1.92      439  |   +1.87  330 |   +0.05 1604 |  +12.56  526 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Darrion Williams          =  +1.92      303  |   +0.82  918 |   +1.10  625 |  +15.45  370 |  Texas Tech
 612  Mekhi Wallace             =  +1.92      154  |   +0.87  885 |   +1.05  656 |   +0.49 1539 |  A&M-Corpus Christi
 613  Adrian Wooley             =  +1.91      424  |   +1.51  490 |   +0.40 1219 |   +7.21  924 |  Louisville
 614  Jared Turner              =  +1.91      374  |   +1.77  370 |   +0.14 1511 |   +7.24  923 |  Old Dominion
 615  Chase Thompson            =  +1.91      388  |   -0.15 1847 |   +2.06  142 |   +3.95 1242 |  Clemson
 616  Malik Reneau              =  +1.91      265  |   +1.44  537 |   +0.47 1149 |  +19.86  191 |  Miami (FL)
 617  Tristan Vukotic           =  +1.91      137  |   +2.03  267 |   -0.12 1779 |  +11.48  600 |  Rice
 618  Zvonimir Ivisic           =  +1.91      161  |   +0.43 1283 |   +1.48  379 |  +23.59   97 |  Illinois
 619  Sekou Konneh              =  +1.89      236  |   +1.92  309 |   -0.02 1680 |  +10.40  671 |  San Diego
 620  Marcus Millender          =  +1.89      391  |   +1.56  466 |   +0.33 1310 |  +13.52  472 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Braydon Hawthorne         =  +1.89      199  |   +0.88  880 |   +1.01  673 |  +13.70  463 |  Kentucky
 622  Drayton Jones             =  +1.89      357  |   +1.68  412 |   +0.22 1434 |   +9.07  772 |  Butler
 623  Qayden Samuels            =  +1.89      310  |   +1.60  443 |   +0.29 1355 |   +5.68 1071 |  Alabama
 624  Khalil London             =  +1.89      314  |   +0.89  870 |   +0.99  688 |   -9.31 2468 |  ULM
 625  Renars Sondors            =  +1.88      213  |   +1.77  375 |   +0.12 1534 |  +11.75  578 |  Wyoming
 626  Styles Phipps             =  +1.88      379  |   +0.92  855 |   +0.96  711 |  +11.87  567 |  Nevada
 627  Anton Bonke               =  +1.88      178  |   -0.20 1908 |   +2.08  136 |  +20.40  174 |  Michigan St.
 628  Amarion Dickerson         =  +1.88      272  |   +1.76  377 |   +0.11 1538 |  +10.83  634 |  Grand Canyon
 629  Riccardo Greppi           =  +1.88      203  |   +0.22 1476 |   +1.65  293 |   +1.76 1431 |  Sam Houston
 630  Kruz McClure              =  +1.87      295  |   -0.23 1942 |   +2.10  130 |  +14.65  411 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Jakai Newton              =  +1.87      364  |   +0.24 1458 |   +1.63  296 |   +2.62 1362 |  UMass Lowell
 632  Antonio Chol              =  +1.87      108  |   +1.07  752 |   +0.80  838 |  +20.70  165 |  UC Santa Barbara
 633  Austin Maurer             =  +1.87      252  |   -0.47 2163 |   +2.33   95 |   +9.02  776 |  Stanford
 634  Kaiden Bailey             =  +1.87      203  |   +0.67 1041 |   +1.19  546 |   +9.90  713 |  Georgia Tech
 635  Okku Federiko             =  +1.86      325  |   +1.07  756 |   +0.80  844 |   +2.45 1379 |  Northwestern
 636  Maxim Klitschko           =  +1.86      186  |   +1.00  801 |   +0.86  789 |   +4.57 1177 |  East Carolina
 637  Halvine Dzellat           =  +1.86      378  |   +0.53 1183 |   +1.33  464 |  +10.48  663 |  Seattle U
 638  Malik Mack                =  +1.86      476  |   +0.93  844 |   +0.93  734 |   +5.38 1102 |  Providence
 639  Kenny Noland              =  +1.85      174  |   -0.12 1812 |   +1.97  166 |  +14.02  443 |  Michigan
 640  Evan Sterck               =  +1.84      260  |   +0.74  989 |   +1.11  616 |   -5.83 2143 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Brogan Madson             =  +1.84      243  |   +1.02  791 |   +0.82  823 |   +7.57  889 |  St. Thomas (MN)
 642  Teodor Simic              =  +1.84      214  |   +0.65 1063 |   +1.19  550 |   +2.37 1385 |  UT Arlington
 643  Jackson Fields            =  +1.84      334  |   +1.77  372 |   +0.06 1589 |   +6.69  975 |  Georgia Tech
 644  Gallagher Placide         =  +1.83      303  |   +1.00  807 |   +0.84  807 |  +15.77  355 |  Wake Forest
 645  Troy Plumtree             =  +1.83      214  |   +2.24  197 |   -0.41 2074 |   -0.07 1587 |  Cal Poly
 646  Ryan Beasley              =  +1.83      428  |   +1.04  778 |   +0.78  859 |   +5.91 1052 |  Washington
 647  Carlos Medlock Jr.        =  +1.82      190  |   +1.60  442 |   +0.22 1422 |  +18.21  244 |  Michigan St.
 648  Caleb Foster              =  +1.82      279  |   +1.78  368 |   +0.04 1613 |  +13.75  462 |  Duke
 649  Jacob Bannarbie           =  +1.82      290  |   +0.60 1111 |   +1.22  522 |   +8.13  838 |  Providence
 650  Anthony Ponga             =  +1.82      311  |   +1.35  574 |   +0.47 1151 |   +5.23 1115 |  Cal St. Fullerton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Trent Mosquera            =  +1.82      387  |   +1.05  772 |   +0.77  868 |   +8.19  835 |  Tennessee Tech
 652  Jonah Butler              =  +1.82      194  |   +1.22  643 |   +0.60 1031 |  +12.37  541 |  Stony Brook
 653  Garret Dutro              =  +1.82      183  |   +1.04  777 |   +0.78  863 |   +2.77 1352 |  Montana
 654  Isaiah Henry              =  +1.82      408  |   +1.13  706 |   +0.68  949 |   +0.27 1555 |  Queens (NC)
 655  RaSheed Jones             =  +1.81      222  |   +1.15  693 |   +0.66  965 |  +14.93  395 |  Rutgers
 656  Siebe Ledegen             =  +1.81      310  |   +1.56  467 |   +0.25 1402 |   +8.69  796 |  Ohio
 657  Kajus Kublickas           =  +1.81      312  |   +0.60 1114 |   +1.21  530 |   +1.32 1461 |  South Dakota
 658  Jonathan Griman           =  +1.81      182  |   +0.14 1557 |   +1.67  285 |  +13.20  485 |  Arizona St.
 659  Trey Pearson              =  +1.80      171  |   +0.57 1135 |   +1.23  516 |  +19.20  212 |  High Point
 660  Owen Freeman              =  +1.80      218  |   +2.50  149 |   -0.70 2389 |  +16.64  315 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Braylon Wenger            =  +1.80      421  |   -0.08 1762 |   +1.88  198 |   +6.84  955 |  Louisiana Tech
 662  Vincent Neugebauer        =  +1.80      313  |   +0.33 1377 |   +1.47  386 |   +4.19 1216 |  Belmont
 663  Money Williams            =  +1.80      336  |   +1.15  699 |   +0.65  979 |  +11.87  568 |  Boston College
 664  Khaafiq Myers             =  +1.80      414  |   +0.40 1308 |   +1.39  425 |  +10.06  698 |  Saint Joseph's
 665  Elliot Cadeau             =  +1.79      454  |   +0.48 1226 |   +1.31  475 |   +9.59  728 |  Michigan
 666  Jahari Williamson         =  +1.79      380  |   +0.98  820 |   +0.81  827 |   +7.54  893 |  Pepperdine
 667  Mervedi Miteo             =  +1.79      112  |   +1.21  647 |   +0.57 1056 |  +21.34  148 |  Rutgers
 668  Brayden Boe               =  +1.78      184  |   +0.78  953 |   +1.00  682 |  +22.40  123 |  Utah St.
 669  CJ Worsham                =  +1.78      217  |   +1.29  602 |   +0.49 1135 |   +0.69 1518 |  A&M-Corpus Christi
 670  Sebastian Rancik          =  +1.78      456  |   +2.15  221 |   -0.37 2021 |  +11.59  596 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Jakub Szumert             =  +1.78      293  |   +0.11 1581 |   +1.67  284 |  +15.28  378 |  SMU
 672  Zach Halligan             =  +1.78      214  |   +0.42 1284 |   +1.35  451 |  +12.38  539 |  Akron
 673  Divine Ugochukwu          =  +1.77      296  |   +0.64 1074 |   +1.14  589 |  +19.33  206 |  LSU
 674  Martin Kalu               =  +1.77      320  |   +1.57  463 |   +0.20 1447 |   +5.17 1129 |  Col. of Charleston
 675  Brady Dunlap              =  +1.77      223  |   +0.66 1051 |   +1.11  618 |  +15.45  369 |  Georgia
 676  Jordan Burks              =  +1.76      268  |   +2.14  223 |   -0.38 2039 |  +15.50  365 |  Oklahoma St.
 677  B.J. Edwards              =  +1.76      385  |   +0.91  864 |   +0.86  788 |   +9.18  765 |  Oklahoma
 678  TJ Drain                  =  +1.76      167  |   +1.90  316 |   -0.14 1797 |  +14.10  439 |  Liberty
 679  Owen Foxwell              =  +1.76      392  |   +0.07 1620 |   +1.69  274 |   +6.64  980 |  Wisconsin
 680  Luka Jovanovic            =  +1.76      117  |   +0.66 1056 |   +1.10  622 |   +7.59  886 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Mark Mitchell             =  +1.75      242  |   +1.58  457 |   +0.17 1476 |  +16.29  333 |  Missouri
 682  Christian Reeves          =  +1.75      123  |   +1.39  558 |   +0.36 1264 |  +19.53  200 |  Kansas
 683  Macon Emory               =  +1.75      252  |   +0.56 1153 |   +1.19  548 |  +11.73  580 |  Tulsa
 684  Goc Malual                =  +1.75      136  |   -1.31 2830 |   +3.06   18 |  +15.00  390 |  Colorado
 685  Dylan Darling             =  +1.75      389  |   -0.01 1695 |   +1.75  238 |  +11.49  597 |  Grand Canyon
 686  Jason Clarke Jr.          =  +1.75      231  |   +0.96  827 |   +0.79  856 |   +5.06 1136 |  IU Indy
 687  Darnell Lloyd IV          =  +1.74      200  |   -0.90 2525 |   +2.64   56 |  +10.11  692 |  Boston U.
 688  Robert Vaihola            =  +1.74      341  |   +0.51 1196 |   +1.23  518 |   +9.76  722 |  San Jose St.
 689  Brayden Gross             =  +1.74      270  |   +1.81  358 |   -0.07 1720 |   +4.24 1211 |  NIU
 690  Aziz Olajuwon             =  +1.74      343  |   +1.11  727 |   +0.63 1004 |   +8.44  819 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Sayerr Senghore           =  +1.74      112  |   +1.26  619 |   +0.48 1146 |   +7.98  853 |  Binghamton
 692  Shaun Arnold              =  +1.73      289  |   +0.61 1104 |   +1.12  601 |   +9.65  727 |  Tennessee Tech
 693  Ben Waller                =  +1.73      250  |   +1.30  598 |   +0.42 1205 |   +0.66 1522 |  UC Riverside
 694  Jason Crowe Jr            =  +1.73      433  |   +0.91  862 |   +0.82  825 |  +10.99  626 |  Missouri
 695  Kameron Taylor            =  +1.73      459  |   +1.93  307 |   -0.21 1872 |  +10.57  655 |  Florida St.
 696  Brigham Rogers            =  +1.72      383  |   +0.10 1591 |   +1.62  299 |  +18.45  235 |  Murray St.
 697  Jovan Milicevic           =  +1.72      369  |   +0.80  945 |   +0.93  737 |  +10.06  699 |  Xavier
 698  Jake Fiegen               =  +1.72      459  |   +0.06 1630 |   +1.66  288 |   +8.37  824 |  Villanova
 699  Arrinten Page             =  +1.72      288  |   +0.22 1478 |   +1.50  371 |   +6.26 1012 |  Providence
 700  Gabe Oldham               =  +1.72      297  |   +0.55 1155 |   +1.16  570 |   +2.53 1373 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Stas Sivka                =  +1.72      239  |   +0.96  828 |   +0.76  884 |   +5.40 1098 |  William & Mary
 702  Khaden Bennett            =  +1.72      377  |   +1.55  475 |   +0.17 1474 |  +10.74  642 |  Wyoming
 703  Trent Perry               =  +1.71      346  |   +0.56 1147 |   +1.15  579 |  +18.19  246 |  UCLA
 704  Jordan Smith Jr           =  +1.71      374  |   +1.86  339 |   -0.15 1817 |  +10.45  666 |  Arkansas
 705  Nigel James Jr.           =  +1.71      331  |   -0.88 2503 |   +2.58   62 |  +16.06  341 |  Marquette
 706  Bubu Benjamin             =  +1.70      385  |   +0.58 1132 |   +1.13  596 |   +6.84  954 |  Old Dominion
 707  Enel St. Bernard          =  +1.70      321  |   +0.55 1160 |   +1.15  580 |   +0.66 1520 |  Sam Houston
 708  Malchiah Marable          =  +1.70      199  |   +0.43 1271 |   +1.27  498 |   +3.28 1307 |  Central Ark.
 709  Brant Byers               =  +1.70      305  |   -0.31 2008 |   +2.01  157 |   +8.02  846 |  Penn St.
 710  Ayden Evans               =  +1.70      279  |   +0.10 1592 |   +1.60  308 |   -0.74 1646 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  M.J. Wardlow              =  +1.70      247  |   +1.76  381 |   -0.06 1715 |   +5.97 1042 |  Lamar University
 712  Andrea Holden             =  +1.69      342  |   +1.60  445 |   +0.10 1560 |  +10.67  645 |  Wright St.
 713  Pharaoh Compton           =  +1.68      161  |   +1.39  557 |   +0.29 1363 |   +6.95  946 |  Oregon
 714  Josiah Sanders            =  +1.68      119  |   +1.09  740 |   +0.59 1037 |   +1.41 1456 |  Montana
 715  Rakim Chaney              =  +1.68      407  |   +0.53 1178 |   +1.14  585 |   +5.67 1072 |  Valparaiso
 716  Peyton Law                =  +1.67      270  |   +0.47 1233 |   +1.20  540 |   +1.75 1432 |  South Alabama
 717  LeJuan Watts              =  +1.67      393  |   +1.67  415 |   +0.00 1655 |   +5.46 1094 |  Washington
 718  Jermaine Washington       =  +1.67      319  |   +0.63 1082 |   +1.04  665 |   -1.53 1728 |  New Mexico St.
 719  Marcus Kell               =  +1.66      337  |   +1.59  448 |   +0.07 1582 |   +8.62  803 |  Furman
 720  Stewart Erhart            =  +1.66      112  |   +0.98  817 |   +0.68  948 |   +7.74  870 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Amare Bynum               =  +1.66      477  |   +2.06  250 |   -0.40 2064 |   +8.61  807 |  Ohio St.
 722  Corneilous Williams       =  +1.66      217  |   +2.84   83 |   -1.19 2784 |   +6.75  968 |  Memphis
 723  Buddy Hammer Jr.          =  +1.65      198  |   +0.53 1176 |   +1.12  602 |  +12.72  515 |  Akron
 724  Cole Cloer                =  +1.65      274  |   +0.80  944 |   +0.86  790 |   +5.75 1064 |  Alabama
 725  Nordin Kapic              =  +1.65      390  |   +1.70  403 |   -0.05 1701 |   -0.63 1640 |  Campbell
 726  DeMarcus Surratt          =  +1.65      265  |   +1.71  397 |   -0.07 1722 |   -0.35 1615 |  Bellarmine
 727  Bruno Alocen              =  +1.64      211  |   +0.73  993 |   +0.91  751 |   +7.82  868 |  Valparaiso
 728  Chadlyn Traylor           =  +1.63      332  |   +1.12  713 |   +0.51 1111 |  +10.93  631 |  Wright St.
 729  Jace Whiting              =  +1.63      262  |   +1.54  480 |   +0.09 1563 |   +9.52  736 |  UTEP
 730  Maxim Logue               =  +1.63      148  |   -0.03 1712 |   +1.66  287 |  +11.03  621 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Malachi Moreno            =  +1.63      369  |   +2.30  182 |   -0.67 2355 |   +9.65  726 |  Kentucky
 732  Jameel Brown              =  +1.62      210  |   +0.12 1573 |   +1.50  368 |   +8.22  833 |  Delaware
 733  AJ Levine                 =  +1.62      176  |   -0.03 1706 |   +1.65  290 |   +5.72 1067 |  Penn
 734  Cavin Holden              =  +1.62      322  |   +1.84  347 |   -0.22 1881 |   +2.42 1382 |  Montana St.
 735  Lino Mark                 =  +1.62      325  |   +1.22  638 |   +0.40 1227 |  +12.49  533 |  Rutgers
 736  CHRIS.JONES               =  +1.62      238  |   +0.92  858 |   +0.70  934 |   +7.18  928 |  Georgia St.
 737  Bryce Slay                =  +1.61      416  |   +1.25  624 |   +0.37 1256 |   +6.91  949 |  Marshall
 738  Trent Perry               =  +1.61      160  |   +2.04  259 |   -0.43 2088 |  +16.75  313 |  Kansas
 739  Jacobe Coleman            =  +1.61      366  |   +0.06 1635 |   +1.56  339 |   -0.29 1611 |  Sam Houston
 740  Griffen Goodbary          =  +1.61      117  |   +0.07 1626 |   +1.54  348 |   +8.90  785 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Elijah Moore              =  +1.61      359  |   +1.55  476 |   +0.07 1584 |   +7.25  919 |  McNeese
 742  Keelan Steele             =  +1.61      163  |   +0.76  972 |   +0.85  801 |   +4.49 1183 |  Mercer
 743  Justin Nordin             =  +1.61      126  |   +0.15 1553 |   +1.46  391 |   +0.96 1493 |  Navy
 744  Jake Wahlin               =  +1.60      307  |   +0.37 1331 |   +1.23  515 |  +14.29  430 |  BYU
 745  Chris Tadjo               =  +1.60      262  |   +0.02 1676 |   +1.58  323 |   +9.16  767 |  Santa Clara
 746  Braden Hausen             =  +1.60      375  |   +0.44 1258 |   +1.16  572 |  +11.23  609 |  High Point
 747  Isaac Celiscar            =  +1.59      277  |   +0.72  997 |   +0.87  780 |  +15.37  374 |  Baylor
 748  Acen Jimenez              =  +1.59      187  |   +1.09  733 |   +0.50 1126 |   +7.58  887 |  Dartmouth
 749  Tyler Jackson             =  +1.59      143  |   +0.56 1149 |   +1.03  668 |   +0.84 1504 |  Hampton
 750  Eric Michaels             =  +1.59      270  |   +0.18 1528 |   +1.41  418 |   +4.17 1221 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Braden Pierce             =  +1.59      282  |   +0.37 1339 |   +1.22  521 |   +6.60  984 |  Col. of Charleston
 752  Ilija Milijasevic         =  +1.59      367  |   +1.22  639 |   +0.36 1261 |   +9.56  732 |  Wright St.
 753  Bilal Abdur-Rahman        =  +1.58      156  |   +0.16 1543 |   +1.42  405 |   +0.78 1509 |  Alabama A&M
 754  Jadis Jones               =  +1.58      250  |   +0.27 1426 |   +1.31  477 |  +12.37  542 |  Southern California
 755  Finley Bizjack            =  +1.56      250  |   +0.28 1425 |   +1.29  491 |  +15.49  366 |  West Virginia
 756  Khoi Thurmon              =  +1.56      223  |   -0.17 1873 |   +1.73  249 |   +8.97  781 |  Old Dominion
 757  Jordan Frison             =  +1.56      326  |   +1.47  510 |   +0.09 1566 |  +10.41  669 |  Wichita St.
 758  Zach Philipkoski          =  +1.55      410  |   +1.18  674 |   +0.37 1248 |   +9.93  711 |  St. Bonaventure
 759  Shane Cherry              =  +1.55      285  |   +1.19  665 |   +0.36 1273 |   -1.15 1693 |  Mercer
 760  Malick Kordel             =  +1.55      214  |   +0.78  958 |   +0.77  869 |  +18.13  250 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Jayden Tyler              =  +1.55      167  |   +0.31 1399 |   +1.24  508 |   -0.24 1604 |  Youngstown St.
 762  Akai Fleming              =  +1.55      113  |   +1.20  661 |   +0.35 1293 |  +20.39  175 |  Cincinnati
 763  Roddie Anderson III       =  +1.54      389  |   +0.02 1678 |   +1.52  357 |   +8.23  832 |  Seton Hall
 764  Kobi Williams             =  +1.54      308  |   +1.67  413 |   -0.13 1794 |  +10.39  672 |  Tulsa
 765  Baron Walker              =  +1.54      159  |   +1.32  587 |   +0.22 1430 |   +9.93  712 |  Butler
 766  Samson Aletan             =  +1.54      111  |   -0.49 2180 |   +2.03  151 |  +13.83  455 |  Providence
 767  Emmanuel Manyuon          =  +1.54      370  |   -0.06 1741 |   +1.60  312 |   +7.36  911 |  Marshall
 768  Courterius Scott          =  +1.54      175  |   -1.20 2758 |   +2.73   42 |   +7.70  878 |  SFA
 769  Kayde Dotson              =  +1.54      213  |   +0.34 1370 |   +1.19  547 |   -0.04 1585 |  UC San Diego
 770  Dallis Dillard            =  +1.53      274  |   +0.76  974 |   +0.78  865 |   +3.56 1273 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Ted Neal                  =  +1.53      216  |   +0.35 1364 |   +1.19  554 |   +5.04 1138 |  App State
 772  Jaylon Dean-Vines         =  +1.53      247  |   +1.24  626 |   +0.29 1365 |   +8.89  787 |  McNeese
 773  Walter Campbell           =  +1.53      171  |   -0.05 1732 |   +1.58  322 |   -5.59 2122 |  LSU New Orleans
 774  Roor Akhuar               =  +1.52      243  |   +0.55 1163 |   +0.98  697 |  +11.40  602 |  Fordham
 775  Jaxon Johnson             =  +1.52      220  |   +0.75  980 |   +0.77  871 |   +6.60  985 |  Utah
 776  Todd Brogna               =  +1.52      314  |   +0.04 1656 |   +1.48  378 |   +0.76 1511 |  Merrimack
 777  Kenyon Giles              =  +1.52      368  |   +2.03  265 |   -0.51 2182 |  +10.96  630 |  Wichita St.
 778  Sean Logan                =  +1.52      382  |   -0.65 2310 |   +2.17  117 |  +10.26  682 |  Saint Joseph's
 779  D.J. Wagner               =  +1.52      367  |   +1.09  734 |   +0.42 1204 |   +8.39  823 |  Maryland
 780  Kendyl Sanders            =  +1.52      140  |   +0.96  830 |   +0.56 1065 |  +16.19  335 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Kachi Nzeh                =  +1.52      310  |   +0.20 1501 |   +1.32  470 |   +4.90 1149 |  Delaware
 782  Antione West              =  +1.51      357  |   +1.27  616 |   +0.24 1408 |   +8.68  797 |  Purdue
 783  Trevor Mullin             =  +1.51      368  |   +1.13  709 |   +0.38 1240 |   -3.07 1857 |  Yale
 784  Jeremiah Davis            =  +1.51      279  |   +2.33  172 |   -0.82 2491 |   +3.00 1332 |  Montana St.
 785  Madden Collins            =  +1.51      417  |   +1.97  296 |   -0.46 2124 |   +1.41 1455 |  American
 786  Cedric Taylor III         =  +1.50      486  |   -0.53 2219 |   +2.04  150 |   +1.99 1418 |  Howard
 787  Dez White                 =  +1.50      235  |   +1.00  804 |   +0.50 1118 |   +5.17 1127 |  Temple
 788  Ace Buckner               =  +1.50      472  |   +1.90  318 |   -0.39 2052 |   +1.63 1443 |  Clemson
 789  Tylen Riley               =  +1.50      240  |   +0.43 1275 |   +1.07  644 |  +13.81  457 |  Cincinnati
 790  Jordy Barnes              =  +1.49      342  |   +0.42 1289 |   +1.07  639 |   +3.36 1297 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Mekhi Lowery              =  +1.49      371  |   +0.56 1148 |   +0.93  730 |   +5.89 1057 |  UIC
 792  Elijah Price              =  +1.49      395  |   +1.73  389 |   -0.24 1901 |  +10.47  664 |  Nevada
 793  Grant Randall             =  +1.49      418  |   +1.49  499 |   -0.00 1657 |   +6.73  971 |  Dayton
 794  Benjamin Ahmed            =  +1.49      169  |   +0.32 1391 |   +1.17  561 |  +18.48  234 |  Oklahoma St.
 795  Gavin Sykes               =  +1.49      312  |   +0.10 1589 |   +1.38  433 |  +12.32  545 |  TCU
 796  Myles Rigsby              =  +1.49      363  |   -0.19 1906 |   +1.68  276 |   +9.89  714 |  Tulsa
 797  Vaughn Weems              =  +1.48      378  |   +1.08  746 |   +0.40 1221 |  +10.32  677 |  Nevada
 798  Jaziah Harper             =  +1.48      231  |   +2.70  105 |   -1.22 2807 |   -0.20 1599 |  North Dakota St.
 799  Maper Maker               =  +1.48      121  |   +2.06  249 |   -0.58 2260 |  +18.40  241 |  Arkansas
 800  Connor Igoe               =  +1.48      389  |   +0.19 1512 |   +1.29  486 |   +7.63  885 |  Columbia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Jasen Green               =  +1.48      231  |   +1.20  663 |   +0.28 1369 |   +7.17  930 |  Creighton
 802  Scottie Hubbard           =  +1.48      147  |   +1.12  720 |   +0.36 1267 |  +11.17  615 |  Old Dominion
 803  Michael Zanoni            =  +1.47      467  |   +1.39  556 |   +0.08 1577 |   +2.53 1371 |  Penn
 804  Tyler Bike                =  +1.47      448  |   +0.25 1452 |   +1.22  524 |   -2.86 1838 |  New Hampshire
 805  Jonathan Sanderson        =  +1.47      222  |   +1.31  593 |   +0.16 1497 |  +11.20  613 |  Notre Dame
 806  Kaden Magwood             =  +1.46      194  |   +1.23  636 |   +0.23 1415 |  +16.02  344 |  Murray St.
 807  Emmanuel Okorafor         =  +1.46      126  |   +0.86  895 |   +0.60 1028 |  +11.98  562 |  Wichita St.
 808  Shane Kirker              =  +1.46      265  |   +1.66  417 |   -0.21 1871 |   -5.55 2117 |  Mercyhurst
 809  Michael Marcus Jr.        =  +1.46      148  |   +1.10  729 |   +0.36 1276 |  +17.98  254 |  George Mason
 810  Derrick Green             =  +1.45      238  |   -1.20 2764 |   +2.66   52 |   +1.30 1463 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Jayden Jones              =  +1.45      247  |   -0.33 2033 |   +1.79  221 |   +3.90 1247 |  Tennessee St.
 812  Boubacar Djigo            =  +1.45      158  |   +0.75  983 |   +0.70  931 |  +10.32  678 |  Marshall
 813  Frankquon Sherman         =  +1.45      256  |   +0.25 1445 |   +1.20  545 |  +12.53  528 |  High Point
 814  Dominykas Daubaris        =  +1.45      188  |   +2.05  256 |   -0.61 2289 |  +12.64  521 |  California
 815  Brooklyn Hicks            =  +1.45      378  |   +0.09 1595 |   +1.35  447 |   +3.29 1306 |  CSUN
 816  Caleb Embeya              =  +1.45      229  |   +1.29  605 |   +0.16 1493 |   +6.31 1005 |  Towson
 817  Cooper Haynes             =  +1.45      125  |   +0.81  926 |   +0.64  997 |   +8.20  834 |  Belmont
 818  Felipe Patino             =  +1.45      273  |   -0.45 2148 |   +1.90  190 |   -3.45 1887 |  Stonehill
 819  Andrew Osasuyi            =  +1.44      141  |   +0.55 1158 |   +0.89  770 |  +16.94  306 |  Georgia
 820  Drew Scharnowski          =  +1.44      106  |   +1.26  617 |   +0.18 1462 |  +18.05  253 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Gage Mayfield             =  +1.44      116  |   +0.18 1526 |   +1.26  500 |  +14.48  419 |  Oklahoma
 822  Jake DiMichele            =  +1.44      279  |   +0.77  967 |   +0.67  962 |   +8.63  801 |  Duquesne
 823  Jeremy Clayville          =  +1.44      143  |   +0.38 1330 |   +1.06  647 |   +0.55 1533 |  Le Moyne
 824  Bo Ogden                  =  +1.44      163  |   -0.48 2175 |   +1.92  180 |  +24.99   68 |  Texas
 825  CJ Brown                  =  +1.43      347  |   +1.06  767 |   +0.38 1242 |  +12.26  552 |  High Point
 826  Brian Harris              =  +1.43      118  |   +0.26 1437 |   +1.17  567 |   +4.41 1190 |  South Carolina St.
 827  Ryan Mela                 =  +1.43      271  |   -0.14 1837 |   +1.57  331 |   +3.25 1311 |  Providence
 828  Will Garlock              =  +1.43      218  |   +0.01 1686 |   +1.42  408 |   +7.15  933 |  Wisconsin
 829  Rikus Schulte             =  +1.43      219  |   +0.53 1182 |   +0.90  758 |  +11.21  612 |  Fordham
 830  Garrett Johnson           =  +1.43      373  |   +1.44  530 |   -0.02 1665 |   +7.41  904 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Milan Momcilovic          =  +1.43      461  |   +1.17  684 |   +0.26 1399 |   +8.63  800 |  Kentucky
 832  Justin Neely              =  +1.42      246  |   +2.10  238 |   -0.67 2361 |   +9.23  757 |  Colorado
 833  Will Heimbrodt            =  +1.42      403  |   -0.04 1722 |   +1.47  384 |  +11.82  571 |  Seattle U
 834  CADE.TYSON                =  +1.42      170  |   +2.07  245 |   -0.65 2328 |  +15.71  357 |  Minnesota
 835  Luke Isaak                =  +1.42      137  |   +0.14 1560 |   +1.28  493 |  +13.16  486 |  UC Irvine
 836  Brice Dessert             =  +1.42      277  |   +0.45 1249 |   +0.97  705 |  +17.96  257 |  LSU
 837  Seydina N'Diaye           =  +1.42      239  |   +0.05 1649 |   +1.37  440 |   +6.30 1007 |  FIU
 838  Brock Mendoza             =  +1.42      153  |   +1.31  594 |   +0.11 1547 |   -0.98 1668 |  Central Mich.
 839  Gerard O'Keefe            =  +1.42      370  |   +1.12  717 |   +0.30 1353 |   +7.71  877 |  Columbia
 840  Aleks Alston              =  +1.42      241  |   +0.98  816 |   +0.44 1192 |   +3.58 1269 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Brett Decker Jr.          =  +1.41      268  |   +1.07  751 |   +0.34 1298 |  +17.43  280 |  Baylor
 842  BJ Ranson                 =  +1.41      399  |   -0.33 2032 |   +1.75  243 |  +10.15  691 |  Saint Joseph's
 843  Pop Isaacs                =  +1.41      381  |   +0.76  975 |   +0.65  978 |   +9.19  763 |  Oklahoma
 844  Jaland Lowe               =  +1.41      529  |   +1.72  394 |   -0.31 1971 |   +6.88  951 |  Georgetown
 845  Alonzo Clawson-Smith      =  +1.41      261  |   +1.13  710 |   +0.28 1377 |   -2.83 1836 |  Southeast Mo. St.
 846  Taylor Bol Bowen          =  +1.41      122  |   +0.93  845 |   +0.48 1148 |  +12.53  529 |  Oregon
 847  Jordan Watford            =  +1.40      485  |   +2.22  204 |   -0.82 2492 |   +0.78 1508 |  Queens (NC)
 848  Zach Kinziger             =  +1.40      200  |   +1.20  658 |   +0.20 1445 |   +9.42  743 |  Wisconsin
 849  Michael Belle             =  +1.40      245  |   +1.27  615 |   +0.13 1521 |  +10.33  676 |  VCU
 850  Derin Saran               =  +1.40      445  |   +2.32  176 |   -0.91 2579 |   +5.69 1070 |  Richmond


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Andrew Alekseyenko        =  +1.40      235  |   +0.60 1109 |   +0.80  841 |   +2.07 1412 |  Colgate
 852  Jonah Hinton              =  +1.40      329  |   +1.29  601 |   +0.10 1553 |  +11.04  620 |  Rhode Island
 853  Tristan Beckford          =  +1.40      290  |   +1.59  451 |   -0.19 1856 |   +3.49 1281 |  Bowling Green
 854  Jaden Matingou            =  +1.39      245  |   +0.50 1211 |   +0.90  764 |   +8.00  851 |  Hawaii
 855  Trey Williams Jr          =  +1.39      167  |   +0.40 1307 |   +0.99  689 |   +2.64 1358 |  Missouri St.
 856  Trent Egbiremolen         =  +1.39      544  |   +1.52  485 |   -0.13 1793 |   +5.22 1118 |  Siena
 857  Aleksa Milenkovic         =  +1.39      167  |   +0.75  984 |   +0.64  993 |   -0.94 1663 |  California Baptist
 858  Kaden Johnson             =  +1.38      218  |   +0.03 1668 |   +1.36  445 |   +4.61 1171 |  Eastern Mich.
 859  Jacob Dar                 =  +1.38      288  |   +0.56 1143 |   +0.82  824 |   +3.34 1299 |  Rice
 860  Abdramane Siby            =  +1.38      195  |   +0.36 1347 |   +1.02  671 |  +18.45  236 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Liutauras Lelevicius      =  +1.38      406  |   +0.98  819 |   +0.41 1217 |   +2.58 1369 |  Clemson
 862  Zayden High               =  +1.38      412  |   +0.85  901 |   +0.53 1088 |   +7.73  873 |  South Fla.
 863  Dusty Stromer             =  +1.38      412  |   +1.04  774 |   +0.34 1305 |   +5.30 1112 |  San Diego
 864  Ben Bradford              =  +1.38      389  |   +0.35 1361 |   +1.03  669 |   +4.35 1201 |  Col. of Charleston
 865  Mikey Williams            =  +1.38      209  |   -0.64 2296 |   +2.02  155 |   -1.30 1708 |  Sacramento St.
 866  Torian Lee                =  +1.38      173  |   +0.44 1255 |   +0.93  732 |  +10.65  647 |  UC Irvine
 867  Cameron Holmes            =  +1.37      246  |   +1.21  653 |   +0.17 1479 |  +15.47  367 |  Arizona
 868  Chuck Bailey III          =  +1.37      314  |   +1.30  597 |   +0.06 1587 |   +6.20 1019 |  Delaware
 869  Darius Adams              =  +1.37      228  |   +0.09 1604 |   +1.28  495 |  +13.66  465 |  NC State
 870  Preston Squire            =  +1.37      272  |   +0.07 1625 |   +1.30  482 |   +4.19 1217 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Caleb Blackwell           =  +1.37      117  |   +1.19  667 |   +0.17 1469 |   +9.10  771 |  Tarleton St.
 872  Elisee Assui              =  +1.37      328  |   +0.69 1022 |   +0.68  957 |  +10.60  650 |  Florida St.
 873  Cam Miles                 =  +1.37      379  |   +1.96  297 |   -0.60 2279 |   +2.16 1400 |  UNLV
 874  Martin Kheil              =  +1.36      198  |   -0.05 1733 |   +1.42  413 |   +5.65 1074 |  Iona
 875  Noah Meeusen              =  +1.36      356  |   +0.91  861 |   +0.45 1174 |  +10.32  679 |  DePaul
 876  Rob Dockery               =  +1.36      289  |   +0.78  961 |   +0.58 1048 |   +0.44 1542 |  La Salle
 877  Brandon Garrison          =  +1.36      292  |   +1.95  302 |   -0.60 2281 |   +5.72 1066 |  Alabama
 878  Jonovan Wilkinson         =  +1.35      182  |   +1.07  753 |   +0.28 1375 |   +7.15  931 |  St. Thomas (MN)
 879  Trevon Lewis              =  +1.35      181  |   +0.67 1046 |   +0.69  945 |  -10.84 2615 |  Texas Southern
 880  Ladji Coulibaly           =  +1.35      158  |   +0.06 1634 |   +1.29  489 |  +13.96  448 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Ty Pence                  =  +1.34      286  |   +0.67 1039 |   +0.67  961 |   +9.97  708 |  Akron
 882  Nolan Winter              =  +1.34      360  |   +0.23 1472 |   +1.11  612 |   +6.21 1018 |  Wisconsin
 883  DeShawn Harris-Smith      =  +1.33      374  |   +0.37 1335 |   +0.96  709 |   +4.06 1234 |  Delaware
 884  Justin Román              =  +1.33      254  |   +0.21 1488 |   +1.12  605 |   +5.94 1048 |  FIU
 885  Miles Rubin               =  +1.33      296  |   +0.54 1166 |   +0.79  852 |  +11.22  611 |  Tennessee
 886  Onyx Nnani                =  +1.33      397  |   +0.23 1468 |   +1.10  624 |   -4.01 1948 |  Bryant
 887  Ven-Allen Lubin           =  +1.33      431  |   +0.69 1021 |   +0.64 1000 |  +10.45  667 |  NC State
 888  Caden Pierce              =  +1.32      323  |   +0.92  856 |   +0.40 1223 |   +7.10  939 |  Purdue
 889  Devin Vanterpool          =  +1.32      200  |   -0.42 2120 |   +1.74  244 |   +5.18 1125 |  Providence
 890  TJ Nadeau                 =  +1.32      384  |   +1.27  611 |   +0.05 1611 |   +2.99 1335 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Kennard Davis Jr.         =  +1.32      358  |   +0.20 1504 |   +1.12  597 |   +9.97  707 |  Missouri
 892  Julien Gomez              =  +1.32      207  |   +0.44 1263 |   +0.88  777 |   +6.04 1032 |  Western Mich.
 893  Tama Isaac                =  +1.31      347  |   +0.63 1080 |   +0.68  955 |   +6.31 1004 |  UC Irvine
 894  Fynn Lastring             =  +1.31      239  |   +0.58 1133 |   +0.73  900 |   +6.98  945 |  New Mexico
 895  Michael Phillips II       =  +1.31      171  |   +0.82  919 |   +0.49 1141 |  +17.68  271 |  Marquette
 896  Kobi Pearson              =  +1.30      188  |   +1.13  708 |   +0.17 1470 |   +6.88  952 |  SFA
 897  Jevon Hill                =  +1.30      263  |   +1.40  553 |   -0.09 1748 |   +7.43  901 |  San Diego
 898  Donovan Criss             =  +1.30      173  |   +0.13 1567 |   +1.17  563 |  +12.70  517 |  UTEP
 899  Aginaldo Neto             =  +1.30      442  |   +1.08  742 |   +0.22 1432 |   +8.33  825 |  Boise St.
 900  Caden Wilkins             =  +1.30      247  |   +1.20  660 |   +0.10 1559 |   +5.36 1104 |  St. Thomas (MN)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Precious Idiaru           =  +1.30      303  |   +2.27  188 |   -0.97 2622 |   +1.76 1430 |  IU Indy
 902  Conrad Luczynski          =  +1.30      132  |   +0.97  823 |   +0.33 1313 |   -2.25 1789 |  Central Mich.
 903  Arden Conyers             =  +1.29      237  |   +0.87  882 |   +0.42 1210 |  +10.55  657 |  Charlotte
 904  Reid Cason                =  +1.29      170  |   +0.50 1206 |   +0.79  857 |  +10.11  693 |  UTEP
 905  Joaquim Boumtje Boumtje   =  +1.29      310  |   -0.07 1751 |   +1.36  446 |  +12.82  509 |  Duke
 906  Harry Bates               =  +1.28      247  |   +0.50 1207 |   +0.79  858 |   +0.01 1578 |  Denver
 907  David Douglas Jr.         =  +1.28      386  |   +1.47  513 |   -0.18 1841 |   +3.25 1310 |  NIU
 908  Jahki Gupton              =  +1.28      194  |   +3.20   38 |   -1.92 3120 |   -4.99 2060 |  Norfolk St.
 909  Aidan Cammann             =  +1.28      231  |   +0.06 1639 |   +1.23  517 |   +9.35  752 |  Stanford
 910  Makaih Williams           =  +1.28      174  |   +0.72  996 |   +0.55 1071 |  +15.86  350 |  Grand Canyon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Jalen Wilson              =  +1.28      190  |   -0.21 1919 |   +1.48  376 |   -2.04 1769 |  UNI
 912  Ade Popoola               =  +1.27      324  |   +0.43 1280 |   +0.85  798 |   +9.50  739 |  DePaul
 913  DeShawn Gory              =  +1.27      448  |   +1.16  690 |   +0.11 1536 |  +13.78  461 |  Oregon St.
 914  Colin White               =  +1.27      146  |   -0.18 1881 |   +1.45  395 |  +11.69  582 |  Akron
 915  Kevin Overton             =  +1.27      247  |   -0.57 2252 |   +1.85  209 |  +14.44  421 |  Auburn
 916  Nolan Groves              =  +1.27      173  |   -1.75 3037 |   +3.02   20 |  +17.25  288 |  Minnesota
 917  BJ Plummer                =  +1.27      321  |   +0.06 1636 |   +1.22  528 |   -2.11 1774 |  North Florida
 918  Quan Lax                  =  +1.27      251  |   +1.22  642 |   +0.05 1602 |   -1.21 1698 |  North Ala.
 919  Yanis Bamba               =  +1.26      181  |   -1.02 2623 |   +2.28  104 |   -2.29 1796 |  Maine
 920  Nils Machowski            =  +1.26      116  |   +0.34 1373 |   +0.92  740 |  +17.63  275 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Cole Certa                =  +1.26      454  |   -0.33 2024 |   +1.58  321 |   +1.55 1446 |  Clemson
 922  Parker Jones              =  +1.25      388  |   +0.72  998 |   +0.53 1089 |   +0.49 1538 |  Colgate
 923  Kerem Konan               =  +1.25      333  |   +0.80  936 |   +0.45 1176 |   +7.84  866 |  Duquesne
 924  Dimitri Clerc             =  +1.25      129  |   +0.41 1295 |   +0.84  809 |   +7.72  874 |  Massachusetts
 925  Eli Herbert               =  +1.25      309  |   +1.59  455 |   -0.33 1987 |   +8.07  842 |  Liberty
 926  Peyton McCollum           =  +1.25      171  |   +1.70  404 |   -0.45 2115 |  +16.62  317 |  Iowa
 927  Eli Shetlar               =  +1.25      281  |   +0.24 1455 |   +1.00  677 |   +3.32 1302 |  Drake
 928  Oskar Giltay              =  +1.25      197  |   +0.09 1602 |   +1.16  576 |  +14.25  432 |  UConn
 929  Tijan Saine Jr.           =  +1.24      405  |   +1.70  402 |   -0.46 2122 |   +3.58 1272 |  FIU
 930  Kaleb Glenn               =  +1.24      188  |   -0.00 1694 |   +1.25  506 |  +16.42  324 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Johan Munch               =  +1.24      213  |   +0.59 1128 |   +0.65  972 |  +11.65  588 |  SMU
 932  Christian King            =  +1.24      255  |   +1.24  628 |   +0.00 1652 |   +3.45 1286 |  Montana St.
 933  Eli Sancomb               =  +1.24      345  |   +1.99  285 |   -0.75 2430 |   +7.91  858 |  Liberty
 934  Cam Scott                 =  +1.24      414  |   +2.28  185 |   -1.04 2680 |   +1.92 1420 |  Temple
 935  Andrew Meadow             =  +1.24      318  |   +1.87  332 |   -0.64 2315 |   +3.93 1243 |  Oregon
 936  Benjamin Schuch           =  +1.24      121  |   +1.12  715 |   +0.11 1540 |  +15.59  362 |  New Mexico
 937  Gabe Weis                 =  +1.24      179  |   +0.82  922 |   +0.42 1208 |   +5.42 1096 |  Western Ky.
 938  Jayden Harris             =  +1.24      284  |   +0.66 1058 |   +0.58 1051 |   +0.25 1557 |  UMass Lowell
 939  Isaac Hawkins             =  +1.23      209  |   +1.44  535 |   -0.20 1869 |   +3.61 1267 |  Utah Valley
 940  Sean Pouedet              =  +1.23      108  |   +0.04 1658 |   +1.19  549 |   +8.13  839 |  CSU Bakersfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Ben Defty                 =  +1.23      248  |   +0.52 1187 |   +0.71  929 |  +14.58  415 |  Arizona St.
 942  Tyus Parrish-Tillman      =  +1.23      217  |   +0.19 1505 |   +1.03  666 |   -0.93 1661 |  UC Riverside
 943  Adriel Nyorha             =  +1.22      468  |   +1.38  561 |   -0.16 1822 |   +3.04 1327 |  Pacific
 944  Shawn Simmons II          =  +1.22      174  |   +0.40 1316 |   +0.82  821 |   +6.00 1038 |  Houston Christian
 945  Brock Vice                =  +1.22      336  |   +1.19  666 |   +0.03 1625 |   +2.93 1341 |  Kansas St.
 946  Lachlan Crate             =  +1.22      274  |   -0.48 2170 |   +1.69  266 |  +17.55  277 |  Murray St.
 947  Mouhamed Sylla            =  +1.21      258  |   +1.06  763 |   +0.15 1500 |  +15.92  349 |  West Virginia
 948  KJ Younger                =  +1.21      215  |   +0.32 1389 |   +0.90  763 |  +14.34  425 |  Texas St.
 949  Kyle Evans                =  +1.21      198  |   +0.10 1593 |   +1.11  610 |  +11.48  599 |  NC State
 950  Jimmy Oladokun Jr.        =  +1.21      329  |   -0.38 2080 |   +1.60  314 |   +4.88 1152 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Pearson Carmichael        =  +1.21      304  |   +0.78  955 |   +0.43 1202 |   +9.12  770 |  Boise St.
 952  Jaden Steppe              =  +1.21      242  |   +0.83  912 |   +0.38 1244 |   +3.31 1303 |  Montana St.
 953  Cam Hutson                =  +1.21      227  |   +0.81  924 |   +0.39 1231 |  +14.44  420 |  Saint Louis
 954  Logan Imes                =  +1.21      298  |   -0.08 1764 |   +1.29  490 |   +9.46  741 |  Notre Dame
 955  Emmanuel Kanga            =  +1.21      189  |   -0.05 1729 |   +1.26  501 |  +16.29  334 |  George Mason
 956  Ethan Elliott             =  +1.21      254  |   +0.23 1471 |   +0.98  695 |   +3.63 1266 |  Northern Ky.
 957  Dominic Eason             =  +1.21      285  |   +0.40 1314 |   +0.81  834 |   +5.66 1073 |  Lamar University
 958  Julius Halaifonua         =  +1.20      299  |   +1.02  790 |   +0.18 1463 |  +14.83  403 |  Oklahoma St.
 959  Dax Hall                  =  +1.20      251  |   +2.37  163 |   -1.17 2768 |  +10.03  704 |  New Mexico
 960  Jemai Lake                =  +1.20      170  |   +0.87  889 |   +0.34 1304 |  +18.43  238 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Braeden Carrington        =  +1.20      378  |   +0.38 1329 |   +0.82  819 |   +6.02 1035 |  Wisconsin
 962  Kaleb Banks               =  +1.20      233  |   +0.44 1265 |   +0.76  878 |   +9.51  738 |  Tulsa
 963  Terrence Brown            =  +1.20      433  |   +0.24 1456 |   +0.95  716 |   +5.43 1095 |  North Carolina
 964  Kent Jackson              =  +1.20      486  |   +0.60 1116 |   +0.60 1029 |   -3.55 1898 |  North Florida
 965  Elmarko Jackson           =  +1.20      455  |   +1.80  363 |   -0.60 2286 |   +7.25  920 |  Georgetown
 966  Zach Clemence             =  +1.20      254  |   +0.60 1118 |   +0.60 1026 |  +14.25  431 |  Texas A&M
 967  Christophe Pare           =  +1.19      156  |   -0.57 2250 |   +1.77  228 |   -7.61 2304 |  UIW
 968  Landen Joseph             =  +1.19      316  |   +0.90  868 |   +0.29 1358 |   +5.57 1083 |  Dayton
 969  Aiden Argabright          =  +1.19      442  |   +1.18  671 |   +0.01 1651 |   +5.52 1089 |  Richmond
 970  Josiah Johnson            =  +1.19      280  |   -0.62 2286 |   +1.81  216 |   +7.73  872 |  UC Irvine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Augustus Gerhart          =  +1.19      290  |   +0.82  920 |   +0.37 1257 |   +3.25 1312 |  Penn
 972  Isaiah Chappell           =  +1.18      315  |   +0.78  960 |   +0.41 1216 |   +7.67  879 |  UC Davis
 973  Lance Waddles             =  +1.18      487  |   +2.19  214 |   -1.01 2649 |   -2.50 1811 |  Campbell
 974  Jahmere Tripp             =  +1.18      290  |   +0.67 1045 |   +0.52 1106 |  +11.01  623 |  Rhode Island
 975  Taj Manning               =  +1.18      189  |   +0.06 1633 |   +1.12  600 |  +20.50  169 |  Iowa St.
 976  Cameron Grant             =  +1.18      367  |   +1.48  508 |   -0.30 1962 |   -3.39 1879 |  UNC Greensboro
 977  Brandon Jennings          =  +1.17      305  |   +1.45  523 |   -0.29 1947 |   +8.72  794 |  VCU
 978  Javan Simmons             =  +1.17      341  |   +1.44  536 |   -0.27 1935 |   +6.60  986 |  Ohio
 979  Ari Fulton                =  +1.17      366  |   +0.51 1202 |   +0.66  966 |  +10.26  683 |  St. Bonaventure
 980  Gabriel Landeira          =  +1.16      180  |   +0.59 1126 |   +0.58 1055 |  +10.28  681 |  Georgetown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Nick Allen                =  +1.16      147  |   +0.27 1428 |   +0.89  773 |   +9.22  759 |  Illinois St.
 982  Caden Powell              =  +1.15      230  |   +0.50 1212 |   +0.66  971 |  +14.07  441 |  Baylor
 983  Kolton Mitchell           =  +1.15      319  |   +1.74  387 |   -0.59 2269 |   +7.40  906 |  Ohio
 984  Johnny Kinziger           =  +1.15      448  |   +1.57  462 |   -0.42 2084 |   +4.12 1226 |  Illinois St.
 985  Keoni Sacco               =  +1.15      127  |   +1.18  679 |   -0.03 1686 |  +15.39  371 |  Saint Joseph's
 986  Jaydon Young              =  +1.15      251  |   +1.40  555 |   -0.25 1907 |   +6.53  990 |  North Carolina
 987  Anthony Thompson          =  +1.14      297  |   +0.55 1157 |   +0.59 1038 |  +12.26  551 |  Ohio St.
 988  Isaiah Johnson-Arigu      =  +1.14      350  |   +1.59  452 |   -0.45 2113 |   -2.97 1849 |  UNI
 989  Elton James               =  +1.14      179  |   +0.58 1131 |   +0.56 1064 |   +2.00 1417 |  Ga. Southern
 990  Kyran Tilley              =  +1.13      417  |   -0.44 2136 |   +1.57  330 |   +6.04 1033 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Katrelle Harmon           =  +1.13      334  |   +0.64 1075 |   +0.49 1133 |   +6.80  960 |  Creighton
 992  Tunde Vahlberg Fasasi     =  +1.13      382  |   +0.40 1306 |   +0.72  912 |   +7.85  865 |  New Mexico
 993  Cade Bennett              =  +1.13      254  |   +1.15  696 |   -0.02 1678 |   -5.05 2063 |  Northern Ariz.
 994  Ariik Mawien              =  +1.12      144  |   +0.99  809 |   +0.13 1519 |   -0.67 1644 |  Northern Colo.
 995  Maki Johnson              =  +1.12      346  |   +3.23   37 |   -2.10 3166 |   +5.33 1108 |  ETSU
 996  Yonatan Levy              =  +1.12      296  |   +0.61 1098 |   +0.51 1110 |   +4.44 1186 |  Chattanooga
 997  Mohammad Habhab           =  +1.12      333  |   -0.03 1708 |   +1.15  578 |   +3.48 1283 |  Eastern Mich.
 998  Mekai Johnson             =  +1.12      163  |   +0.05 1646 |   +1.07  640 |  +10.52  659 |  Saint Joseph's
 999  Gregory Dunson Jr         =  +1.12      185  |   +1.27  612 |   -0.15 1813 |   +4.60 1173 |  Colorado St.
1000  Chendall Weaver           =  +1.12      223  |   +0.59 1120 |   +0.52 1097 |  +15.30  377 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Trevian Carson            =  +1.12      157  |   +0.35 1355 |   +0.76  880 |  +16.41  326 |  Cincinnati
1002  Dasonte Bowen             =  +1.11      415  |   +1.09  739 |   +0.03 1630 |   +5.25 1114 |  Penn St.
1003  Sean Cusano               =  +1.11      184  |   +1.69  408 |   -0.57 2253 |   +6.19 1020 |  Chattanooga
1004  Dylan Williamson          =  +1.11      381  |   +0.59 1121 |   +0.52 1100 |   +9.65  725 |  Rhode Island
1005  Hamad Mousa               =  +1.11      365  |   +1.11  725 |   +0.00 1653 |   -4.99 2059 |  Cal Poly
1006  Keyon Kensie Jr.          =  +1.11      185  |   +0.78  954 |   +0.33 1311 |   +8.99  780 |  Nevada
1007  Cade Norris               =  +1.11      383  |   +1.79  365 |   -0.68 2373 |   -1.08 1683 |  Samford
1008  Mookie Cook               =  +1.11      250  |   +0.66 1053 |   +0.45 1172 |   +7.41  905 |  San Jose St.
1009  Xabi Lopez                =  +1.11      134  |   +1.17  685 |   -0.06 1713 |   +4.11 1227 |  Abilene Christian
1010  CJ O'Hara                 =  +1.11      333  |   +0.76  977 |   +0.35 1282 |   +9.02  775 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Massamba Diop             =  +1.10      283  |   +1.88  326 |   -0.78 2456 |   +9.37  750 |  Gonzaga
1012  Momo Nkugwa               =  +1.10      305  |   +1.23  634 |   -0.13 1788 |   +0.06 1573 |  Vermont
1013  Brandon Rechsteiner       =  +1.10      458  |   +0.80  942 |   +0.30 1343 |   +2.37 1386 |  Kansas St.
1014  RJ Jones                  =  +1.10      192  |   +0.60 1119 |   +0.51 1115 |   +0.46 1540 |  Washington St.
1015  AJ Bates                  =  +1.10      157  |   -0.77 2402 |   +1.87  201 |  +19.89  189 |  Utah St.
1016  Isaiah Brown              =  +1.10      185  |   +0.77  964 |   +0.33 1312 |  +15.21  379 |  Florida
1017  Kiyan Anthony             =  +1.10      298  |   -0.36 2063 |   +1.46  390 |  +15.18  380 |  Syracuse
1018  Dylan Ducommun            =  +1.09      308  |   +0.58 1134 |   +0.52 1101 |   -2.12 1776 |  Buffalo
1019  Terrance Arceneaux        =  +1.09      186  |   +0.60 1113 |   +0.49 1129 |  +16.55  320 |  George Washington
1020  Nedas Raupelis            =  +1.09      234  |   +1.03  784 |   +0.06 1594 |   +8.94  783 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Darrel Yepdo              =  +1.09      163  |   +0.92  852 |   +0.17 1483 |   +4.09 1230 |  Vermont
1022  Hudson Scroggins          =  +1.09      133  |   +1.28  607 |   -0.19 1853 |   +7.93  856 |  Valparaiso
1023  Kris Keinys               =  +1.09      198  |   +0.54 1172 |   +0.55 1076 |   +4.16 1223 |  Houston Christian
1024  Mason Fuentes             =  +1.09      213  |   -0.03 1715 |   +1.12  603 |   -6.43 2193 |  Stetson
1025  Alex Wilkins              =  +1.09      330  |   +1.35  575 |   -0.26 1924 |   +8.25  830 |  Kentucky
1026  Alex Harper               =  +1.08      205  |   +1.02  793 |   +0.06 1590 |   +1.11 1482 |  Charleston So.
1027  Jalen Jackson             =  +1.08      395  |   +1.04  781 |   +0.05 1610 |   +6.64  981 |  Butler
1028  Miles Byrd                =  +1.08      412  |   -0.34 2034 |   +1.41  415 |   +5.73 1065 |  Providence
1029  Denis Badalau             =  +1.08      151  |   -0.32 2016 |   +1.39  426 |   +4.57 1179 |  Towson
1030  Dai Dai Ames              =  +1.08      275  |   +0.02 1680 |   +1.06  649 |   +9.18  764 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Augustinas Kiudulas       =  +1.08      246  |   -0.09 1785 |   +1.17  566 |   +5.53 1088 |  Western Mich.
1032  Chaze Harris              =  +1.07      285  |   +2.02  270 |   -0.94 2601 |   +7.94  855 |  Charlotte
1033  Omarr Smith               =  +1.07      108  |   +0.08 1614 |   +0.99  686 |   +2.59 1367 |  New Mexico St.
1034  Brett Freeman             =  +1.07      141  |   -0.50 2186 |   +1.57  327 |   -1.65 1744 |  Tarleton St.
1035  Ishan Sharma              =  +1.07      410  |   +1.56  471 |   -0.49 2154 |   +9.80  720 |  Saint Louis
1036  Talis Soulhac             =  +1.07      323  |   -0.32 2020 |   +1.39  428 |  +17.32  287 |  Murray St.
1037  Erik Makke                =  +1.07      305  |   +1.96  299 |   -0.89 2556 |   +2.66 1357 |  SFA
1038  Malick Diallo             =  +1.07      196  |   -0.09 1784 |   +1.16  573 |   +3.88 1248 |  Loyola Chicago
1039  Jalin Holland             =  +1.07      326  |   +0.30 1406 |   +0.77  873 |   +7.66  881 |  Colorado
1040  Kavien Jones              =  +1.06      168  |   +0.19 1508 |   +0.87  782 |   +6.22 1016 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Jeremiah Jackson          =  +1.06      406  |   +1.58  460 |   -0.52 2188 |   +4.42 1189 |  Southern Ill.
1042  Sheek Pearson             =  +1.05      133  |   +0.37 1340 |   +0.69  944 |  +15.96  347 |  Saint Louis
1043  Darius Ratliff            =  +1.05      277  |   -0.27 1973 |   +1.32  469 |  +16.32  330 |  Southern California
1044  Chase Walker              =  +1.05      252  |   +2.77   98 |   -1.72 3059 |   +5.89 1055 |  Illinois St.
1045  Matas Buteliauskas        =  +1.05      123  |   -0.52 2212 |   +1.57  333 |   +3.01 1329 |  Buffalo
1046  Bryson Lucas              =  +1.05      393  |   +2.07  246 |   -1.02 2660 |   +0.87 1501 |  FGCU
1047  Cobi Campbell             =  +1.04      154  |   +2.03  264 |   -0.99 2637 |  +12.54  527 |  Liberty
1048  Zach Bleshoy              =  +1.04      332  |   +1.06  759 |   -0.02 1677 |   +4.42 1188 |  Chattanooga
1049  Derek Rollins             =  +1.04      180  |   +0.21 1495 |   +0.84  810 |   -2.88 1840 |  Lindenwood
1050  Cameron Lomax             =  +1.04      120  |   +2.05  255 |   -1.02 2654 |  +15.85  351 |  SMU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Panagiotis Pagonis        =  +1.04      312  |   +0.49 1214 |   +0.55 1080 |   +1.71 1437 |  Drexel
1052  Billy Smith               =  +1.04      344  |   +1.53  482 |   -0.49 2163 |   +2.14 1402 |  IU Indy
1053  Hudson Mayes              =  +1.03      299  |   +1.11  724 |   -0.08 1733 |   +8.23  831 |  New Mexico
1054  Sader Servilus            =  +1.03      207  |   -0.13 1827 |   +1.16  575 |   +7.13  935 |  Valparaiso
1055  Logan Duncomb             =  +1.03      342  |   +1.88  325 |   -0.86 2530 |  +12.98  497 |  Notre Dame
1056  Christian Jeffrey         =  +1.02      266  |   -0.85 2476 |   +1.87  200 |   +5.89 1056 |  Loyola Chicago
1057  London Praytor            =  +1.02      148  |   +0.16 1542 |   +0.86  787 |   +3.05 1326 |  Montana St.
1058  John Bol                  =  +1.02      319  |   +0.23 1469 |   +0.79  848 |   +5.54 1085 |  UCF
1059  Jurian Dixon              =  +1.02      108  |   +0.42 1293 |   +0.60 1021 |  +20.37  176 |  Virginia
1060  Al Amadou                 =  +1.02      108  |   +1.44  533 |   -0.42 2083 |   -8.29 2370 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Preston Fowler            =  +1.01      421  |   +2.06  253 |   -1.04 2675 |   +8.29  826 |  James Madison
1062  Ne'quan Brown             =  +1.01      267  |   +1.90  317 |   -0.89 2553 |   -0.20 1600 |  Green Bay
1063  Jonas Nichols             =  +1.01      172  |   +1.49  503 |   -0.48 2144 |   +4.92 1146 |  Houston Christian
1064  Larry Johnson             =  +1.01      320  |   +1.99  286 |   -0.98 2625 |   +6.45  993 |  McNeese
1065  Vincent Delano            =  +1.01      230  |   +0.93  843 |   +0.08 1574 |   -6.24 2176 |  Northern Colo.
1066  Joe Sayler                =  +1.01      311  |   +1.63  430 |   -0.62 2305 |   +5.21 1121 |  South Dakota St.
1067  Ty-Laur Johnson           =  +1.01      306  |   -0.62 2285 |   +1.63  297 |   +2.60 1365 |  Tennessee St.
1068  Jonathan Barton           =  +1.01      228  |   -0.73 2375 |   +1.74  245 |   +3.97 1241 |  Towson
1069  Tom House                 =  +1.01      385  |   +1.96  300 |   -0.95 2606 |   +7.30  917 |  Furman
1070  Caleb Smith               =  +1.00      144  |   +0.55 1159 |   +0.45 1171 |   +6.70  974 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Hunter Harding            =  +1.00      180  |   +0.69 1024 |   +0.32 1326 |   -1.83 1756 |  Elon
1072  Julius Price              =  +1.00      467  |   +0.26 1442 |   +0.74  892 |   +6.16 1023 |  Stanford
1073  Avery Thomas II           =  +1.00      303  |   -0.08 1759 |   +1.08  637 |   +4.76 1156 |  Kennesaw St.
1074  Dayan Nessah              =  +1.00      316  |   +0.62 1093 |   +0.38 1236 |   +5.83 1060 |  Loyola Chicago
1075  Jaylen Smith              =  +0.99      421  |   +1.04  779 |   -0.05 1697 |   +3.48 1282 |  Kansas City
1076  Stephon Payne III         =  +0.99      107  |   +0.05 1650 |   +0.94  725 |   -0.75 1647 |  New Mexico St.
1077  Triston Wilson            =  +0.99      387  |   +1.21  649 |   -0.22 1891 |   -4.50 2006 |  Presbyterian
1078  Jaiden Glover-Toscano     =  +0.98      368  |   +0.22 1479 |   +0.76  877 |  +10.77  639 |  Saint Joseph's
1079  Jules Isebaert            =  +0.98      127  |   +0.02 1679 |   +0.96  707 |   +0.05 1574 |  UNI
1080  Koren Johnson             =  +0.98      215  |   -0.45 2144 |   +1.43  402 |   +2.36 1387 |  Portland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Josh Bowman               =  +0.98      159  |   +0.72 1000 |   +0.26 1397 |   +6.63  982 |  Chattanooga
1082  Tyrell Ward               =  +0.98      161  |   +0.93  846 |   +0.05 1601 |  +13.01  494 |  VCU
1083  Aaron Goldstein           =  +0.98      125  |   +1.19  668 |   -0.22 1876 |   +2.45 1378 |  South Alabama
1084  Grayson Grove             =  +0.98      212  |   +1.29  604 |   -0.31 1973 |  +10.83  633 |  Minnesota
1085  Ryan Jackson, Jr.         =  +0.98      132  |   +0.62 1094 |   +0.36 1269 |   +9.94  709 |  UTEP
1086  Chace Holley              =  +0.97      220  |   -0.27 1980 |   +1.24  507 |   +4.73 1160 |  San Diego
1087  Bol Agu                   =  +0.97      303  |   -0.38 2075 |   +1.35  452 |   -6.85 2236 |  FDU
1088  Grant Neal                =  +0.97      191  |   +0.56 1152 |   +0.41 1213 |   -2.99 1851 |  Bellarmine
1089  Ian Platteeuw             =  +0.97      375  |   -0.24 1951 |   +1.21  536 |  +11.88  566 |  Davidson
1090  Jordan Clayton            =  +0.96      408  |   +0.77  968 |   +0.19 1451 |   +0.88 1500 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Trevon Payton             =  +0.96      342  |   -0.59 2268 |   +1.55  340 |   -1.07 1680 |  Bradley
1092  Austin Parks              =  +0.96      296  |   +0.00 1691 |   +0.96  714 |   +0.56 1532 |  Toledo
1093  Michael Mora              =  +0.96      254  |   +0.62 1092 |   +0.34 1301 |  +10.03  705 |  Wyoming
1094  Quel'Ron House            =  +0.96      271  |   +1.18  676 |   -0.22 1888 |  +13.12  491 |  Texas St.
1095  Ruben Dominguez           =  +0.96      279  |   -0.17 1879 |   +1.13  593 |  +10.16  689 |  Xavier
1096  Ndewedo Newbury           =  +0.95      260  |   -0.43 2127 |   +1.38  434 |   +4.30 1203 |  San Francisco
1097  Trey Green                =  +0.95      415  |   +1.56  469 |   -0.61 2288 |   +9.53  735 |  Saint Louis
1098  Elijah Duval              =  +0.95      207  |   +1.12  718 |   -0.17 1830 |   +4.07 1233 |  UAB
1099  Koree Cotton              =  +0.95      305  |   -0.56 2242 |   +1.51  360 |  +12.60  522 |  DePaul
1100  Nathan De Sousa           =  +0.95      200  |   +1.49  501 |   -0.54 2212 |   +7.01  944 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Max Pikaar                =  +0.95      368  |   +1.83  352 |   -0.88 2545 |   +4.58 1175 |  Southern Ill.
1102  Clayton Parker            =  +0.95      371  |   +1.85  342 |   -0.91 2571 |   -4.28 1979 |  Morehead St.
1103  Emmanuel Innocenti        =  +0.95      253  |   +0.84  910 |   +0.11 1544 |  +10.22  686 |  Arizona St.
1104  Rickey Ballard            =  +0.95      418  |   +0.84  903 |   +0.10 1551 |   -0.14 1592 |  Queens (NC)
1105  Jaylin Stewart            =  +0.95      113  |   +1.44  528 |   -0.50 2167 |   +6.25 1013 |  SMU
1106  Marqus Marion             =  +0.95      332  |   +0.54 1164 |   +0.40 1222 |   +2.80 1349 |  ETSU
1107  Anquan Boldin Jr.         =  +0.95      275  |   +0.41 1305 |   +0.54 1085 |   -5.68 2133 |  Stonehill
1108  LA Pratt                  =  +0.94      436  |   +1.19  669 |   -0.24 1899 |   -0.42 1621 |  Northwestern
1109  Jayden Dawson             =  +0.94      338  |   +0.53 1180 |   +0.41 1212 |   +4.73 1161 |  Loyola Chicago
1110  Dhani Miller              =  +0.94      316  |   -0.23 1946 |   +1.17  562 |   +3.17 1318 |  Kent St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Matthieu Biembongo        =  +0.94      115  |   -0.94 2566 |   +1.87  199 |   -0.94 1664 |  Western Ill.
1112  Jamal Sumlin              =  +0.93      302  |   +0.66 1057 |   +0.28 1380 |   +2.99 1334 |  Kent St.
1113  Dontrez Williams          =  +0.93      270  |   +0.47 1235 |   +0.46 1158 |   +1.74 1433 |  UNLV
1114  Billy White III           =  +0.92      249  |   +2.01  273 |   -1.08 2714 |  +10.35  675 |  SMU
1115  Donovan Williams Jr.      =  +0.92      151  |   +1.31  592 |   -0.39 2050 |  +17.10  294 |  Georgia
1116  Saliou Niang              =  +0.92      349  |   +1.00  805 |   -0.08 1736 |  +17.43  282 |  LSU
1117  Tristen Guillouette       =  +0.92      160  |   +0.61 1103 |   +0.31 1334 |   +6.43  996 |  FGCU
1118  Jamie Kaiser, Jr.         =  +0.91      442  |   +1.17  682 |   -0.26 1915 |   +4.40 1192 |  Richmond
1119  Maximo Adams              =  +0.91      354  |   -1.00 2612 |   +1.92  185 |   +5.88 1058 |  North Carolina
1120  Benny Gealer              =  +0.91      354  |   +1.40  554 |   -0.49 2152 |   +4.96 1140 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Jackson Holt              =  +0.91      279  |   +0.42 1287 |   +0.49 1138 |   -3.55 1897 |  Eastern Ky.
1122  Ian Jackson               =  +0.91      366  |   +0.27 1435 |   +0.64  995 |  +11.63  592 |  St. John's (NY)
1123  Rene D'Amelio             =  +0.90      215  |   +0.11 1578 |   +0.79  849 |   -2.13 1778 |  California Baptist
1124  Jibbe Sicking             =  +0.90      328  |   -1.08 2666 |   +1.97  165 |   +4.65 1166 |  Kansas City
1125  Kanye Clary               =  +0.89      118  |   +0.29 1414 |   +0.60 1024 |  +10.50  661 |  Oklahoma St.
1126  Dillon Watt               =  +0.89      330  |   +0.93  842 |   -0.04 1695 |   -0.52 1628 |  Army West Point
1127  Austin Swartz             =  +0.89      385  |   +0.37 1338 |   +0.52 1099 |   +6.12 1027 |  Creighton
1128  Baye Fall                 =  +0.89      171  |   +0.28 1424 |   +0.61 1016 |   +1.19 1473 |  Fresno St.
1129  Mason Ritter              =  +0.89      322  |   +1.36  570 |   -0.48 2142 |   +7.36  910 |  Columbia
1130  Ernas Valauskas           =  +0.89      155  |   -0.08 1760 |   +0.97  706 |   +8.01  849 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Moussa Konare             =  +0.89      179  |   +0.01 1683 |   +0.88  778 |   +4.25 1209 |  Western Ky.
1132  Rolyns Aligbe             =  +0.89      215  |   -0.37 2066 |   +1.25  504 |  +10.58  652 |  Xavier
1133  Chansey Willis Jr.        =  +0.89      348  |   +0.27 1431 |   +0.62 1015 |   +2.63 1361 |  Kent St.
1134  Belal Sohaib              =  +0.89      119  |   -0.66 2312 |   +1.54  351 |   +3.71 1257 |  SIUE
1135  Ozgur Cengiz              =  +0.89      252  |   +1.46  517 |   -0.58 2257 |   +5.36 1103 |  Stony Brook
1136  Beau Billingsley          =  +0.88      192  |   -0.22 1929 |   +1.10  621 |   -1.24 1701 |  A&M-Corpus Christi
1137  Cooper Schwieger          =  +0.88      218  |   -0.17 1875 |   +1.05  657 |  +11.77  575 |  Florida St.
1138  Will Felton               =  +0.88      300  |   +0.58 1129 |   +0.30 1346 |   +2.12 1405 |  N.C. A&T
1139  Christian Martin          =  +0.88      131  |   -0.21 1921 |   +1.09  629 |   +5.20 1122 |  Massachusetts
1140  Jonathan Moss             =  +0.88      252  |   -0.41 2105 |   +1.29  492 |   +3.00 1331 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Elidjah Savane            =  +0.88      279  |   -0.38 2078 |   +1.26  502 |   +0.45 1541 |  Ga. Southern
1142  Jackson Williams          =  +0.88      155  |   -0.03 1710 |   +0.91  754 |  +11.37  603 |  Duquesne
1143  Taj Au-Duke               =  +0.87      411  |   +0.05 1641 |   +0.82  822 |   +8.45  818 |  St. Bonaventure
1144  Brayden Young             =  +0.87      261  |   -0.80 2429 |   +1.67  283 |   -1.49 1723 |  Northeastern
1145  Eli Wilborn               =  +0.87      209  |   -1.04 2643 |   +1.92  182 |   +1.14 1478 |  Merrimack
1146  Kaspar Sepp               =  +0.87      294  |   +0.63 1079 |   +0.24 1411 |   +0.26 1556 |  Cornell
1147  Trevon Carter-Givens      =  +0.87      130  |   -0.32 2015 |   +1.19  553 |  +12.90  504 |  Creighton
1148  DJ Hudson                 =  +0.87      160  |   +0.86  894 |   +0.01 1646 |   +7.10  940 |  UIC
1149  Tyler Doyle               =  +0.87      436  |   +0.90  867 |   -0.03 1689 |   -4.40 1996 |  Bellarmine
1150  TreVaun Clark             =  +0.86      126  |   +0.18 1519 |   +0.68  954 |   +0.00 1579 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Olivier Rioux             =  +0.86      238  |   +0.11 1584 |   +0.75  886 |   +6.28 1010 |  UC Irvine
1152  Tiefing Diawara           =  +0.86      155  |   +2.04  263 |   -1.18 2779 |   +7.53  894 |  South Fla.
1153  Cheikh Biteye             =  +0.86      114  |   -0.21 1928 |   +1.07  643 |   -3.94 1942 |  Nicholls
1154  Ege Demir                 =  +0.86      253  |   +0.48 1229 |   +0.38 1241 |   +7.37  908 |  Duquesne
1155  Tyran Mason               =  +0.85      431  |   +0.70 1011 |   +0.15 1501 |   +3.58 1270 |  ETSU
1156  Jamari McDowell           =  +0.85      320  |   +1.67  414 |   -0.82 2490 |  +10.63  648 |  Wake Forest
1157  David Tubek               =  +0.85      294  |   +0.87  888 |   -0.02 1667 |   -7.64 2308 |  USC Upstate
1158  Jalen Pitre               =  +0.85      194  |   +0.41 1303 |   +0.44 1180 |   -1.46 1720 |  Buffalo
1159  Alex Mack                 =  +0.85      214  |   -0.10 1795 |   +0.95  722 |  -10.46 2576 |  Canisius
1160  LJ Hackman                =  +0.85      287  |   +1.55  473 |   -0.71 2395 |   +3.15 1320 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Will McClendon            =  +0.84      329  |   +1.47  515 |   -0.62 2303 |   +6.48  991 |  Pepperdine
1162  Adlan Elamin              =  +0.84      170  |   -0.08 1768 |   +0.92  743 |  +14.89  397 |  Cincinnati
1163  Kai Simpson               =  +0.83      355  |   +0.61 1107 |   +0.23 1419 |   -2.89 1842 |  Northwestern St.
1164  Marley Zeller             =  +0.83      146  |   +0.23 1463 |   +0.60 1032 |   +3.30 1304 |  Cal St. Fullerton
1165  Noah Lewis                =  +0.83      215  |   +0.80  935 |   +0.03 1626 |   +9.93  710 |  Wright St.
1166  Isaiah Elohim             =  +0.83      348  |   +0.54 1168 |   +0.29 1366 |  +11.65  589 |  Virginia Tech
1167  Emmanuel Stephen          =  +0.82      144  |   +0.68 1034 |   +0.15 1508 |   +6.23 1015 |  CSUN
1168  Kole Williams             =  +0.82      248  |   +0.40 1315 |   +0.42 1206 |   -3.86 1931 |  Le Moyne
1169  King Grace                =  +0.82      246  |   +1.57  464 |   -0.75 2432 |   +8.81  791 |  Mississippi St.
1170  BJ Ward                   =  +0.82      440  |   +0.47 1239 |   +0.35 1280 |   +2.68 1355 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Kendall Campbell          =  +0.82      244  |   +0.36 1351 |   +0.46 1163 |   +5.38 1101 |  ETSU
1172  Jamier Jones              =  +0.82      294  |   +0.45 1246 |   +0.36 1265 |   +6.15 1024 |  Missouri
1173  Yoav Vitlem               =  +0.82      423  |   -1.21 2766 |   +2.02  153 |   +3.20 1315 |  San Francisco
1174  TJ Coulter                =  +0.81      199  |   +0.71 1005 |   +0.10 1554 |   +9.56  733 |  Nevada
1175  David Terrell Jr.         =  +0.81      319  |   +0.50 1204 |   +0.31 1341 |  +10.71  644 |  SMU
1176  Anton Strelnikov          =  +0.81      220  |   +0.30 1405 |   +0.51 1114 |   +5.12 1131 |  Dartmouth
1177  Jaxon Prunty              =  +0.81      214  |   +0.59 1127 |   +0.22 1427 |   -2.58 1816 |  Western Caro.
1178  Isaiah Sutherland         =  +0.80      262  |   +0.44 1257 |   +0.36 1266 |   -1.15 1692 |  Green Bay
1179  Alex Couto                =  +0.80      170  |   +0.83  915 |   -0.03 1681 |   -0.90 1659 |  Oral Roberts
1180  Josh Smith                =  +0.80      267  |   +0.89  873 |   -0.09 1743 |   -4.50 2007 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Corey Chest               =  +0.80      129  |   +0.83  916 |   -0.03 1685 |   +4.63 1168 |  McNeese
1182  Martay Barnes             =  +0.80      205  |   -0.12 1811 |   +0.91  749 |   +9.58  730 |  Florida St.
1183  Salim London              =  +0.80      451  |   +0.96  829 |   -0.16 1825 |   +0.94 1494 |  UAB
1184  Devon Pryor               =  +0.80      339  |   -0.20 1916 |   +1.00  681 |   -2.49 1810 |  UTRGV
1185  Tylis Jordan              =  +0.79      446  |   +2.06  251 |   -1.26 2833 |   +4.38 1195 |  Georgia Tech
1186  Dominic Pangonis          =  +0.79      207  |   +0.77  966 |   +0.03 1628 |   +9.79  721 |  Wright St.
1187  Riley Jacobs              =  +0.79      365  |   +0.06 1629 |   +0.73  903 |   -6.25 2179 |  UMBC
1188  Davion Hill               =  +0.79      289  |   +1.71  399 |   -0.92 2581 |   +5.54 1086 |  San Diego
1189  Jayson Petty              =  +0.79      287  |   -0.41 2106 |   +1.20  541 |   -6.54 2204 |  Central Mich.
1190  Lazar Djokovic            =  +0.79      372  |   -0.01 1697 |   +0.80  837 |   +9.20  762 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Je'Shawn Stevenson        =  +0.79      441  |   +0.84  906 |   -0.05 1708 |   +1.86 1424 |  North Texas
1192  Lase Olalere              =  +0.79      286  |   +0.02 1681 |   +0.77  870 |   -0.31 1612 |  Charleston So.
1193  Montana Wheeler           =  +0.79      191  |   +0.66 1055 |   +0.13 1522 |   +4.40 1191 |  Kansas St.
1194  Roman Siulepa             =  +0.79      184  |   -0.60 2274 |   +1.39  429 |  +19.11  216 |  Ole Miss
1195  Kaden House               =  +0.78      250  |   +0.72 1002 |   +0.07 1586 |   +4.82 1154 |  Maryland
1196  Solomon Ominu             =  +0.78      170  |   +0.19 1509 |   +0.59 1046 |   -7.30 2279 |  LSU New Orleans
1197  Morris Ugusuk             =  +0.78      377  |   +1.36  571 |   -0.58 2264 |   +6.05 1030 |  Stony Brook
1198  Dominykas Pleta           =  +0.78      209  |   +0.07 1627 |   +0.71  924 |  +16.29  331 |  Iowa St.
1199  Devin Williams            =  +0.77      269  |   +0.81  930 |   -0.03 1688 |   +6.54  989 |  Seton Hall
1200  Dominik Robinson          =  +0.77      174  |   +0.53 1181 |   +0.24 1407 |   -1.91 1759 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Landon Vanderwarker       =  +0.77      195  |   -0.77 2403 |   +1.54  352 |   +4.55 1181 |  Kent St.
1202  Mason Lee                 =  +0.77      345  |   +0.39 1320 |   +0.38 1239 |   -0.36 1616 |  North Florida
1203  Foday Sheriff             =  +0.77      247  |   +1.46  516 |   -0.69 2383 |   -8.58 2397 |  Chicago St.
1204  Keegan Harvey             =  +0.77      384  |   -0.71 2354 |   +1.48  380 |   -5.32 2095 |  Bryant
1205  Luka Savanovic            =  +0.77      114  |   +0.66 1052 |   +0.11 1548 |   +1.90 1422 |  Campbell
1206  Amon Dörries              =  +0.77      353  |   +1.87  336 |   -1.10 2723 |   +5.08 1135 |  Richmond
1207  Rory Hawke                =  +0.77      112  |   +0.88  876 |   -0.12 1772 |  +12.39  537 |  Saint Mary's (CA)
1208  Freddie Dilione V         =  +0.76      258  |   -1.09 2680 |   +1.86  205 |  +12.58  524 |  Georgia
1209  Jamarion Davis-Fleming    =  +0.76      120  |   -0.63 2289 |   +1.39  430 |   +6.64  978 |  Alabama
1210  Dominick Nelson           =  +0.76      354  |   -0.23 1944 |   +0.99  687 |   +1.45 1453 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Gage Lattimore            =  +0.76      219  |   +0.77  965 |   -0.01 1662 |   +7.03  942 |  James Madison
1212  Karl Poom                 =  +0.76      170  |   +0.91  865 |   -0.15 1811 |   -4.03 1950 |  North Dakota St.
1213  CJ Luster                 =  +0.75      315  |   +2.26  191 |   -1.51 2964 |   +8.45  817 |  UNCW
1214  Jaxson Thompson           =  +0.75      380  |   +1.03  783 |   -0.28 1941 |   +3.46 1285 |  Rice
1215  Kareem Stagg              =  +0.75      287  |   +1.87  333 |   -1.12 2732 |  +11.16  616 |  Georgia
1216  Jaquan Womack             =  +0.75      356  |   +0.45 1251 |   +0.30 1348 |   +3.18 1317 |  Towson
1217  Quintero Barnett          =  +0.75      371  |   +0.04 1662 |   +0.71  921 |   -0.14 1593 |  Middle Tenn.
1218  Jayden Riley              =  +0.75      129  |   -0.15 1852 |   +0.90  759 |   +1.24 1468 |  SIUE
1219  KJ Cochran                =  +0.75      172  |   +1.72  395 |   -0.97 2624 |   +2.42 1383 |  Santa Clara
1220  Decarl Payne              =  +0.74      145  |   +0.17 1534 |   +0.57 1057 |   +7.63  883 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Damarion Winston          =  +0.74      172  |   -1.02 2625 |   +1.76  236 |   -3.02 1854 |  A&M-Corpus Christi
1222  Kameron Foman             =  +0.74      278  |   +0.48 1224 |   +0.25 1400 |   -8.16 2358 |  Chicago St.
1223  Zacch Wiggins             =  +0.74      430  |   +1.24  630 |   -0.50 2171 |   +4.71 1162 |  Old Dominion
1224  Leo Ricketts              =  +0.73      337  |   -0.19 1896 |   +0.92  744 |   -7.71 2314 |  Loyola Maryland
1225  Jason Scott               =  +0.73      112  |   +1.26  620 |   -0.52 2200 |   -3.47 1892 |  Cal Poly
1226  Travis Perry              =  +0.73      206  |   +0.62 1095 |   +0.11 1537 |  +10.03  703 |  Dayton
1227  Q.WILLIAMS                =  +0.73      116  |   -0.19 1897 |   +0.92  747 |   +1.69 1439 |  Coastal Carolina
1228  Frank Oguche              =  +0.73      255  |   +1.17  686 |   -0.44 2105 |   +6.27 1011 |  Charlotte
1229  EJ Horton                 =  +0.73      205  |   -1.64 2995 |   +2.36   89 |   +5.38 1100 |  North Texas
1230  Eric Dibami               =  +0.72      222  |   -0.13 1830 |   +0.85  794 |  +10.43  668 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Kaia Isaac                =  +0.72      270  |   -1.12 2696 |   +1.84  212 |   -2.79 1828 |  Portland
1232  Josh Hayes                =  +0.72      238  |   -0.67 2321 |   +1.38  435 |   +0.85 1502 |  Tarleton St.
1233  Hayden Tibbits            =  +0.71      465  |   +1.48  507 |   -0.76 2441 |   +3.27 1308 |  St. Thomas (MN)
1234  Reese Miller              =  +0.71      298  |   -0.39 2085 |   +1.10  620 |   +6.71  973 |  UTEP
1235  Marin Petkov              =  +0.71      151  |   -0.07 1753 |   +0.78  861 |   +6.10 1028 |  Ohio
1236  Izan Almansa              =  +0.71      266  |   -0.46 2155 |   +1.17  565 |   +6.34 1000 |  Gonzaga
1237  Kristian Gonzalez         =  +0.71      296  |   +0.31 1394 |   +0.39 1233 |   -0.36 1617 |  Idaho
1238  Lathan Sommerville        =  +0.71      240  |   +1.06  766 |   -0.35 2002 |   +3.69 1258 |  Washington
1239  Rytis Petraitis           =  +0.71      172  |   -0.18 1888 |   +0.89  772 |   +7.34  912 |  New Mexico
1240  Davian Williams           =  +0.70      227  |   +0.17 1533 |   +0.53 1090 |  -18.06 3017 |  Prairie View


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Gasper Kocevar            =  +0.70      129  |   -0.03 1709 |   +0.73  897 |   +4.95 1141 |  Howard
1242  LJ Smith                  =  +0.70      237  |   +1.75  383 |   -1.05 2687 |   +9.83  717 |  Ohio St.
1243  Jeremiah Johnson          =  +0.70      234  |   +0.78  959 |   -0.08 1739 |   +7.98  854 |  Tulsa
1244  De'Ante Green             =  +0.70      366  |   +0.64 1070 |   +0.05 1599 |   +7.18  929 |  Tennessee Tech
1245  Chad Cook                 =  +0.70      169  |   -0.99 2605 |   +1.69  267 |   +4.28 1205 |  Richmond
1246  Alier Maluk               =  +0.69      252  |   +1.68  410 |   -0.99 2638 |   +6.61  983 |  McNeese
1247  Daemar Kelly              =  +0.69      118  |   -0.23 1947 |   +0.92  738 |   -4.05 1954 |  Mercyhurst
1248  Oscar Goodman             =  +0.69      141  |   +0.88  877 |   -0.20 1862 |  +12.06  559 |  Michigan
1249  Ben Oosterbaan            =  +0.69      196  |   -0.16 1869 |   +0.85  795 |   +8.15  837 |  San Francisco
1250  Jasiah Jervis             =  +0.68      339  |   -0.08 1767 |   +0.76  881 |  +13.78  459 |  Michigan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Kany Musungay Tchanda     =  +0.68      141  |   +0.91  860 |   -0.24 1897 |   +0.14 1567 |  Longwood
1252  Joshua Dalton             =  +0.67      370  |   +0.87  883 |   -0.20 1863 |   -3.57 1901 |  Elon
1253  Kordrick Turner           =  +0.67      258  |   -0.38 2077 |   +1.05  660 |   -1.84 1757 |  Northwestern St.
1254  Matt Bewley               =  +0.67      124  |   -0.57 2244 |   +1.24  511 |   -7.05 2249 |  LIU
1255  Jovani Ruff               =  +0.67      186  |   -1.54 2947 |   +2.21  109 |   +7.72  875 |  California
1256  Terrence Hayes Jr.        =  +0.67      108  |   +0.30 1409 |   +0.37 1249 |   +8.91  784 |  Wright St.
1257  Julen Iturbe              =  +0.67      368  |   +0.18 1525 |   +0.49 1140 |   +0.99 1489 |  American
1258  Justin Houser             =  +0.66      244  |   -0.05 1725 |   +0.71  922 |   +1.06 1486 |  FGCU
1259  Fabian Flores             =  +0.66      228  |   -0.27 1984 |   +0.94  729 |  +10.54  658 |  DePaul
1260  AJ Storr                  =  +0.66      130  |   +0.51 1201 |   +0.15 1498 |   +1.92 1421 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Nic Codie                 =  +0.66      180  |   -0.79 2427 |   +1.46  392 |   +8.90  786 |  SMU
1262  Bol Dengdit               =  +0.66      284  |   +0.20 1499 |   +0.46 1161 |   +5.34 1106 |  Hawaii
1263  James Morrow              =  +0.66      233  |   +0.17 1537 |   +0.49 1128 |   -8.93 2435 |  Jacksonville
1264  Tajuan Simpkins           =  +0.66      287  |   +1.74  386 |   -1.08 2712 |   +9.00  777 |  Mississippi St.
1265  JT Pettigrew              =  +0.66      347  |   +1.10  728 |   -0.45 2112 |   +4.37 1199 |  Valparaiso
1266  Amadou Doumbia            =  +0.66      260  |   -0.14 1836 |   +0.79  845 |   +6.67  976 |  Arkansas St.
1267  Uriyah Rojas              =  +0.65      330  |   +1.38  560 |   -0.73 2413 |   +8.69  795 |  Wyoming
1268  Jeff Nwankwo              =  +0.65      348  |   +0.04 1659 |   +0.61 1019 |   -2.96 1848 |  Youngstown St.
1269  Makhan Diouf              =  +0.65      161  |   -0.05 1724 |   +0.69  940 |   -2.23 1788 |  Lindenwood
1270  Jeremy Elyzee             =  +0.65      383  |   +1.43  539 |   -0.78 2461 |   +1.25 1466 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Evan Stinson              =  +0.64      224  |   -1.03 2636 |   +1.68  277 |   +3.41 1290 |  Stanford
1272  Micah Smith               =  +0.64      256  |   -0.25 1961 |   +0.89  768 |   -6.45 2195 |  West Ga.
1273  Jon Mekonnen              =  +0.64      337  |   +0.81  925 |   -0.17 1832 |   +2.93 1343 |  South Dakota St.
1274  Jayce Nathaniel           =  +0.64      271  |   +0.16 1544 |   +0.49 1142 |   +3.65 1264 |  UIC
1275  Milhan Charles            =  +0.64      139  |   +0.49 1215 |   +0.15 1503 |   +2.76 1353 |  Fla. Atlantic
1276  Jaxson Ford               =  +0.64      216  |   +0.31 1393 |   +0.32 1317 |   -6.70 2219 |  East Texas A&M
1277  Maksim Brnovic            =  +0.63      229  |   +0.75  982 |   -0.11 1764 |  +13.53  470 |  Arizona
1278  Tim Franks                =  +0.63      328  |   +0.37 1333 |   +0.26 1398 |   +3.18 1316 |  St. Thomas (MN)
1279  Vice Zanki                =  +0.63      125  |   +0.56 1151 |   +0.07 1580 |   -1.63 1741 |  La Salle
1280  Jaxson Terry              =  +0.63      166  |   +0.48 1223 |   +0.15 1505 |   +6.72  972 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Sayon Keita               =  +0.63      303  |   +0.04 1661 |   +0.59 1040 |   +4.56 1180 |  North Carolina
1282  Jayden Thomas             =  +0.62      217  |   -0.28 1989 |   +0.90  760 |   -4.83 2037 |  North Dakota
1283  Antoine Hurns             =  +0.62      213  |   +0.39 1323 |   +0.23 1418 |   +2.66 1356 |  N.C. A&T
1284  Sin'Cere Jones            =  +0.62      110  |   +0.09 1605 |   +0.53 1091 |  +13.83  456 |  Virginia Tech
1285  Michael Walz              =  +0.62      277  |   +0.57 1138 |   +0.05 1607 |   +6.73  970 |  Charlotte
1286  Jaylen Harrell            =  +0.62      397  |   +0.79  946 |   -0.18 1836 |   -4.00 1947 |  Washington St.
1287  Luke Rasmussen            =  +0.61      279  |   -0.11 1809 |   +0.73  906 |   +4.03 1237 |  Marshall
1288  Nes Emeneke               =  +0.61      202  |   +0.07 1628 |   +0.55 1081 |   +6.44  995 |  UC Irvine
1289  Oliver Kanden             =  +0.61      151  |   +1.20  657 |   -0.59 2273 |   +5.20 1124 |  Pepperdine
1290  Takai Simpkins            =  +0.61      415  |   +1.75  382 |   -1.14 2752 |   -5.15 2074 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Boden Williams            =  +0.61      383  |   +0.80  937 |   -0.19 1855 |   -4.80 2034 |  Oral Roberts
1292  Danny Delgardo III        =  +0.61      355  |   +0.34 1374 |   +0.27 1385 |   +0.33 1550 |  N.C. A&T
1293  Nino Carter-Smith         =  +0.61      182  |   +0.63 1081 |   -0.02 1674 |   +2.45 1380 |  NIU
1294  Chidi Chiakwelu           =  +0.61      273  |   +0.32 1387 |   +0.29 1360 |   -3.67 1917 |  Presbyterian
1295  Kobe McDowell-White       =  +0.61      410  |   +1.19  670 |   -0.58 2254 |   +3.03 1328 |  Chattanooga
1296  Dallas Gardner            =  +0.61      488  |   +0.36 1349 |   +0.25 1405 |   -1.19 1696 |  Ga. Southern
1297  Chandler Watts            =  +0.61      172  |   +0.17 1538 |   +0.44 1182 |   -5.08 2065 |  Southern Miss.
1298  Aidan Hadaway             =  +0.61      186  |   -1.10 2682 |   +1.70  264 |   -2.15 1780 |  Green Bay
1299  Fedor Zugic               =  +0.60      310  |   -0.50 2189 |   +1.11  617 |   +4.53 1182 |  Santa Clara
1300  Devin Royal               =  +0.60      406  |   +0.29 1410 |   +0.31 1337 |   +5.90 1053 |  Villanova


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Frederik Erichsen         =  +0.60      248  |   -0.35 2054 |   +0.95  717 |   -3.72 1919 |  Radford
1302  Jabez Jenkins             =  +0.60      311  |   -0.68 2339 |   +1.28  494 |   +2.19 1397 |  Belmont
1303  Akbar Waheed III          =  +0.60      116  |   -0.33 2028 |   +0.93  733 |   +9.28  754 |  St. Bonaventure
1304  Gus Yalden                =  +0.60      152  |   +0.68 1032 |   -0.08 1734 |   +5.59 1077 |  Vermont
1305  Isaac Davis               =  +0.59      262  |   +0.21 1493 |   +0.39 1234 |   +1.85 1425 |  Utah Valley
1306  Christian Alston          =  +0.59      203  |   +1.13  703 |   -0.54 2218 |   +3.26 1309 |  Tennessee St.
1307  Kanaan Carlyle            =  +0.59      441  |   +0.65 1059 |   -0.07 1717 |   -1.06 1679 |  Fla. Atlantic
1308  Dorian Grosber            =  +0.59      501  |   +0.54 1171 |   +0.05 1603 |   -3.12 1866 |  Northeastern
1309  Ayuba Bryant Jr.          =  +0.59      389  |   -0.26 1970 |   +0.85  800 |   -4.18 1968 |  North Florida
1310  Caden Symons              =  +0.58      338  |   +1.04  782 |   -0.45 2119 |   -0.43 1624 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Noah Feddersen            =  +0.58      324  |   -0.64 2299 |   +1.23  519 |   +5.58 1080 |  Colorado
1312  Jaylen Fenner             =  +0.58      446  |   -0.87 2496 |   +1.45  394 |   +4.93 1144 |  Louisiana Tech
1313  Elijah Jones              =  +0.58      243  |   -0.06 1744 |   +0.64  991 |  +13.15  487 |  George Mason
1314  Kevon Vanderhorst         =  +0.58      481  |   -0.74 2380 |   +1.31  474 |   -0.59 1638 |  Iona
1315  Isaiah Abraham            =  +0.57      324  |   +0.13 1571 |   +0.45 1179 |   +3.40 1291 |  Kansas St.
1316  Isaiah Brown              =  +0.57      190  |   -0.04 1721 |   +0.62 1014 |   +2.53 1372 |  Howard
1317  Sage Mateo                =  +0.57      131  |   +0.40 1311 |   +0.17 1472 |   -0.55 1634 |  Cornell
1318  Braelon Green             =  +0.57      317  |   -0.84 2465 |   +1.41  417 |   +2.26 1392 |  Eastern Mich.
1319  Cam Manyawu               =  +0.57      115  |   -0.22 1934 |   +0.79  851 |  +15.38  373 |  Iowa
1320  Nick Townsend             =  +0.57      468  |   +0.23 1465 |   +0.34 1302 |   +5.95 1044 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Reid Ducharme             =  +0.57      434  |   +1.43  538 |   -0.86 2531 |   +4.21 1214 |  Siena
1322  Davis Kemper              =  +0.57      107  |   -0.54 2223 |   +1.11  619 |  +13.22  483 |  Saint Joseph's
1323  Damien Mayo Jr.           =  +0.57      383  |   +0.86  896 |   -0.29 1950 |   +3.77 1254 |  Southern Ill.
1324  Jake Wilkins              =  +0.56      341  |   +0.05 1645 |   +0.51 1107 |   +7.27  918 |  California
1325  Owen Bronston, Jr.        =  +0.56      199  |   -0.12 1814 |   +0.68  960 |   -9.07 2442 |  Cleveland St.
1326  Manie Joses               =  +0.56      163  |   -0.78 2413 |   +1.34  458 |   +4.95 1142 |  Hawaii
1327  BRAXTON.STACKER           =  +0.56      142  |   +0.18 1530 |   +0.38 1238 |   -3.64 1913 |  UNC Greensboro
1328  Antoine Lorick III        =  +0.55      303  |   -0.09 1792 |   +0.65  982 |   -2.81 1831 |  Buffalo
1329  Khaman Maker              =  +0.55      214  |   +0.23 1467 |   +0.32 1319 |   +6.79  962 |  Marshall
1330  Arterio Morris            =  +0.55      242  |   -0.15 1854 |   +0.70  933 |   +3.47 1284 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Jackson Hicke             =  +0.55      446  |   +0.08 1616 |   +0.47 1150 |   -0.70 1645 |  Princeton
1332  Jason Fontenet II         =  +0.54      346  |   +0.43 1281 |   +0.12 1533 |   +8.54  813 |  Rhode Island
1333  Elijah Gertrude           =  +0.54      245  |   -0.12 1817 |   +0.66  964 |  +14.02  444 |  Virginia
1334  Evan Boisdur              =  +0.54      321  |   +0.17 1535 |   +0.37 1252 |   -1.23 1700 |  Abilene Christian
1335  Jackson Keith             =  +0.54      256  |   -0.09 1786 |   +0.63 1001 |  +10.80  635 |  Davidson
1336  Zander Carter             =  +0.53      315  |   +1.01  797 |   -0.47 2141 |   +5.47 1093 |  Liberty
1337  Marcus Jackson            =  +0.53      181  |   -0.20 1912 |   +0.73  896 |   -6.39 2187 |  Mercyhurst
1338  Jaiun Simon               =  +0.53      153  |   +0.18 1523 |   +0.35 1283 |   +9.22  758 |  Dayton
1339  Mike James                =  +0.53      463  |   -0.09 1775 |   +0.62 1013 |   +5.27 1113 |  South Fla.
1340  Korbin Dixon              =  +0.53      124  |   -0.96 2576 |   +1.49  375 |   -0.26 1607 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Christopher Kirkpatrick   =  +0.53      357  |   +1.24  629 |   -0.71 2393 |   -0.15 1594 |  Princeton
1342  Uriah Tenette             =  +0.53      395  |   -0.03 1707 |   +0.56 1069 |   +6.00 1037 |  New Mexico
1343  Dylan Bordon              =  +0.52      484  |   -0.60 2275 |   +1.13  595 |   +2.48 1377 |  San Francisco
1344  Del Jones                 =  +0.52      153  |   -0.69 2346 |   +1.21  529 |   +6.01 1036 |  Seton Hall
1345  Kamden McGilveary         =  +0.52      181  |   +0.49 1216 |   +0.03 1620 |   -5.65 2130 |  Ball St.
1346  Jhett Carter              =  +0.52      259  |   +1.20  659 |   -0.68 2369 |   -0.93 1662 |  Wofford
1347  Xavier Booker             =  +0.52      244  |   +0.40 1310 |   +0.12 1532 |  +12.90  505 |  UCLA
1348  Dusan Makitan             =  +0.52      365  |   +1.48  505 |   -0.97 2620 |   +5.83 1059 |  Ohio
1349  Yaroslav Nikonov          =  +0.52      375  |   +0.65 1066 |   -0.13 1789 |   -2.07 1773 |  Portland St.
1350  K.J. Windham              =  +0.52      317  |   +0.08 1609 |   +0.43 1197 |   +6.79  963 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  McCaden Adams             =  +0.51      383  |   +0.99  808 |   -0.48 2149 |   -4.96 2052 |  Long Beach St.
1352  Obinna Ekezie Jr.         =  +0.51      196  |   +0.05 1648 |   +0.46 1156 |   +5.60 1076 |  Louisville
1353  Grant Best                =  +0.51      422  |   +0.56 1145 |   -0.05 1709 |   +2.56 1370 |  Air Force
1354  Damarien Yates            =  +0.50      158  |   -0.97 2588 |   +1.47  382 |   -3.62 1910 |  North Ala.
1355  Jacob Bascom              =  +0.50      174  |   -0.96 2581 |   +1.46  393 |   -5.53 2115 |  Central Mich.
1356  Preston Turner            =  +0.50      139  |   -1.04 2644 |   +1.54  350 |   -1.49 1724 |  UTSA
1357  Devyn Martin              =  +0.49      115  |   -0.09 1779 |   +0.58 1049 |   +1.72 1436 |  Lipscomb
1358  Samson Reilly             =  +0.49      300  |   +2.20  211 |   -1.70 3057 |   -4.06 1955 |  Sacred Heart
1359  Jake West                 =  +0.49      399  |   +0.86  892 |   -0.37 2019 |   -1.10 1687 |  Northwestern
1360  Brandon Fussell           =  +0.49      180  |   +0.18 1520 |   +0.31 1336 |   -0.54 1632 |  Samford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Sir Issac Herron          =  +0.49      110  |   +0.15 1548 |   +0.34 1300 |   +2.27 1391 |  Temple
1362  Jacob Meyer               =  +0.49      498  |   +0.18 1527 |   +0.31 1331 |   +2.21 1395 |  Georgia St.
1363  James Brown               =  +0.49      366  |   -0.13 1828 |   +0.62 1012 |   +1.33 1459 |  Howard
1364  Tyler Harris              =  +0.49      191  |   -0.18 1883 |   +0.67  963 |   +2.09 1411 |  UNLV
1365  Sam Wright                =  +0.49      331  |   +0.87  884 |   -0.38 2044 |   -0.25 1606 |  Colgate
1366  Josiah Shackelford        =  +0.48      320  |   +1.53  481 |   -1.05 2685 |   +1.48 1451 |  Bowling Green
1367  Armandas Bancevicius      =  +0.48      174  |   +0.34 1375 |   +0.15 1506 |   +1.57 1445 |  UT Martin
1368  Tre Powell                =  +0.48      166  |   +1.32  588 |   -0.84 2511 |  -12.13 2694 |  Alabama St.
1369  Jordan Marsh              =  +0.48      229  |   +0.30 1402 |   +0.18 1468 |   +2.17 1398 |  Temple
1370  Bradyn Hubbard            =  +0.48      289  |   +1.32  589 |   -0.84 2512 |   -4.29 1980 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Jay Rodgers               =  +0.48      108  |   +0.13 1568 |   +0.35 1289 |   +7.21  925 |  Penn St.
1372  Izaiah Day                =  +0.47      180  |   +1.06  765 |   -0.58 2265 |   -5.10 2068 |  Morehead St.
1373  Xander Pintelon           =  +0.47      206  |   -0.03 1705 |   +0.50 1117 |   +9.74  723 |  Wake Forest
1374  Nyk Lewis                 =  +0.47      400  |   +1.06  762 |   -0.59 2270 |   +8.15  836 |  VCU
1375  Brendan Coyle             =  +0.47      467  |   +0.17 1531 |   +0.30 1351 |   +4.16 1222 |  Siena
1376  Isaiah Lewis              =  +0.47      178  |   +0.07 1624 |   +0.40 1225 |   -3.59 1905 |  A&M-Corpus Christi
1377  Langston Redfield         =  +0.47      179  |   +0.32 1388 |   +0.15 1502 |   +4.90 1148 |  UC Irvine
1378  Deywilk Tavarez           =  +0.47      138  |   +1.06  760 |   -0.59 2278 |   -4.34 1988 |  Hofstra
1379  Matai Baptiste            =  +0.47      217  |   +1.28  608 |   -0.81 2486 |   +5.00 1139 |  Boston U.
1380  Boogie Fland              =  +0.47      140  |   -0.27 1975 |   +0.73  898 |   +7.39  907 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Kaseem Watson             =  +0.47      356  |   +0.01 1689 |   +0.46 1160 |   -0.23 1603 |  East Carolina
1382  Mike Broxton jr           =  +0.46      135  |   +1.25  621 |   -0.78 2463 |   -3.50 1893 |  UTSA
1383  Rashaud Marshall          =  +0.46      250  |   -0.38 2081 |   +0.84  804 |   -4.33 1985 |  Austin Peay
1384  Jacob McFarland           =  +0.45      137  |   +0.35 1354 |   +0.10 1555 |   +2.97 1337 |  Pacific
1385  Alton Hamilton IV         =  +0.45      302  |   -0.08 1757 |   +0.53 1093 |   -7.20 2270 |  Eastern Wash.
1386  Tamiel Green              =  +0.45      222  |   -0.14 1843 |   +0.60 1035 |   -6.23 2175 |  Northern Ariz.
1387  Jorke Aav                 =  +0.45      230  |   +0.09 1606 |   +0.36 1260 |   +0.37 1546 |  Longwood
1388  Nikola Janicic            =  +0.45      214  |   -0.84 2466 |   +1.29  487 |   +2.81 1348 |  UT Martin
1389  Shane Blakeney            =  +0.45      149  |   +0.28 1420 |   +0.17 1484 |  +12.22  554 |  South Carolina
1390  Jeremiah Jones            =  +0.45      336  |   +0.95  832 |   -0.50 2172 |   +3.88 1249 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Elias Rapieque            =  +0.45      211  |   -1.13 2702 |   +1.57  326 |   +2.12 1408 |  Loyola Chicago
1392  Noah Cleveland            =  +0.44      272  |   -1.05 2651 |   +1.50  370 |   +3.00 1333 |  Illinois St.
1393  Daniel Ogunyemi           =  +0.44      292  |   +0.50 1210 |   -0.06 1714 |   -5.12 2070 |  Yale
1394  Jabri Fitzpatrick         =  +0.44      283  |   +0.09 1597 |   +0.35 1294 |   +2.12 1407 |  Eastern Mich.
1395  Cale Barclay              =  +0.43      265  |   +0.08 1619 |   +0.36 1268 |   -8.69 2416 |  Southern Utah
1396  Jaheem Webber             =  +0.43      265  |   +0.45 1248 |   -0.02 1668 |   +4.66 1165 |  Southern Ill.
1397  Amir Taylor               =  +0.43      250  |   +0.37 1342 |   +0.06 1591 |   +3.66 1262 |  Kennesaw St.
1398  Camden Heide              =  +0.43      335  |   +1.24  625 |   -0.81 2488 |  +10.38  673 |  South Carolina
1399  Shane Pendergrass         =  +0.43      182  |   +0.60 1108 |   -0.17 1834 |  +12.96  498 |  George Mason
1400  CJ Larry                  =  +0.43      107  |   -0.65 2311 |   +1.08  635 |   +0.71 1516 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Marcus Whitlock           =  +0.42      274  |   +0.94  840 |   -0.51 2183 |   -0.18 1597 |  Middle Tenn.
1402  Jelani Hamilton           =  +0.42      331  |   +1.43  543 |   -1.00 2648 |   -1.56 1731 |  Fla. Atlantic
1403  Jamari Phillips           =  +0.42      336  |   -0.67 2332 |   +1.10  628 |   -3.21 1871 |  Washington St.
1404  Jotham Nweke              =  +0.42      167  |   -0.03 1713 |   +0.45 1170 |   +7.11  936 |  Old Dominion
1405  Shaun Wysocki             =  +0.42      456  |   +1.13  707 |   -0.71 2397 |   -3.39 1880 |  Denver
1406  Matt Mayock               =  +0.42      375  |   +1.08  743 |   -0.66 2353 |   +0.21 1560 |  American
1407  Kam Burton                =  +0.42      307  |   +1.82  353 |   -1.41 2910 |   -3.90 1937 |  La Salle
1408  Gavin Gores               =  +0.42      262  |   -0.39 2090 |   +0.81  831 |   +8.62  802 |  Wyoming
1409  Marqui Worthy             =  +0.41      305  |   +1.48  506 |   -1.07 2698 |   +3.92 1245 |  San Diego
1410  Jayden Pretty             =  +0.41      111  |   +0.01 1687 |   +0.41 1218 |   +0.76 1512 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Ricky Liburd              =  +0.41      263  |   +0.44 1259 |   -0.03 1687 |   +7.24  921 |  Michigan
1412  Aiden Derkack             =  +0.41      427  |   -0.25 1955 |   +0.65  973 |   +5.58 1079 |  Dayton
1413  Marvin Christie III       =  +0.41      141  |   +0.38 1328 |   +0.03 1622 |   -1.24 1703 |  Jacksonville St.
1414  Zion Sensley              =  +0.41      470  |   +0.38 1326 |   +0.02 1632 |   +0.62 1528 |  LMU (CA)
1415  Chris Johnson             =  +0.41      354  |   +1.07  758 |   -0.66 2343 |  +11.76  577 |  Oregon St.
1416  Timotej Malovec           =  +0.41      284  |   +0.84  905 |   -0.44 2102 |   +1.20 1472 |  Kansas St.
1417  Jeremiah Cherry           =  +0.40      322  |   +0.67 1048 |   -0.26 1921 |   +8.07  843 |  San Diego St.
1418  Jeremy Foumena            =  +0.40      178  |   +0.92  853 |   -0.52 2187 |   +0.51 1536 |  UNLV
1419  Chuck Love III            =  +0.40      192  |   -0.10 1799 |   +0.50 1122 |   -5.16 2077 |  Austin Peay
1420  Darnez Slater             =  +0.40      161  |   -0.76 2396 |   +1.16  574 |   -1.00 1671 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Brennan Miller            =  +0.39      283  |   +0.51 1197 |   -0.12 1768 |   -1.98 1766 |  SIUE
1422  Jack Browder              =  +0.39      271  |   +1.08  744 |   -0.69 2382 |   -4.05 1952 |  Campbell
1423  Diego Garavaglia          =  +0.39      122  |   +1.09  741 |   -0.69 2385 |  +15.07  386 |  Rutgers
1424  Isaiah Williams           =  +0.39      178  |   +0.03 1665 |   +0.36 1271 |   +7.05  941 |  Wright St.
1425  Ryan Agarwal              =  +0.39      305  |   +0.08 1612 |   +0.31 1339 |   +3.58 1271 |  Loyola Chicago
1426  Youssouf Singare          =  +0.39      239  |   -2.10 3159 |   +2.48   76 |  -12.77 2731 |  Wagner
1427  Michael Madueme           =  +0.39      177  |   -1.30 2827 |   +1.69  268 |   +6.12 1026 |  Columbia
1428  Sebastian Mack            =  +0.39      302  |   +0.46 1243 |   -0.07 1727 |   -0.28 1610 |  UNLV
1429  Chase Martin              =  +0.38      260  |   +0.41 1299 |   -0.03 1683 |   -3.23 1873 |  Oral Roberts
1430  Ayden Johnson             =  +0.38      380  |   +0.70 1010 |   -0.32 1979 |   -2.45 1807 |  Merrimack


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Timoty van der Knaap      =  +0.38      235  |   -0.96 2585 |   +1.34  455 |   -1.92 1760 |  Bradley
1432  Jaylen Thompson           =  +0.37      268  |   -0.70 2348 |   +1.07  642 |   +1.04 1488 |  Pacific
1433  Caleb Hollenbeck          =  +0.37      246  |   +1.03  785 |   -0.66 2351 |   +5.54 1087 |  Tennessee Tech
1434  Ashton Reynolds           =  +0.36      193  |   -0.27 1986 |   +0.64  996 |   -7.87 2330 |  Central Conn. St.
1435  Peyton Marshall           =  +0.36      164  |   +0.61 1102 |   -0.25 1903 |   +8.02  847 |  Charlotte
1436  Julius Thedford           =  +0.36      220  |   +0.46 1244 |   -0.09 1749 |   +4.27 1207 |  Memphis
1437  Jarne Elouna Eyenga       =  +0.36      157  |   +1.59  450 |   -1.23 2813 |   +0.89 1498 |  Rice
1438  Connor Essegian           =  +0.36      106  |   +0.34 1367 |   +0.02 1637 |  +18.30  243 |  Nebraska
1439  Novak Manojlovic          =  +0.36      135  |   -0.58 2253 |   +0.94  728 |   -3.58 1903 |  Manhattan
1440  Ashley Sims, II           =  +0.36      351  |   -0.78 2411 |   +1.13  592 |   -9.81 2518 |  Southeastern La.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Brock McClure             =  +0.35      134  |   +0.66 1054 |   -0.30 1963 |   +3.81 1251 |  Southern Ill.
1442  David Mirkovic            =  +0.35      106  |   +0.54 1169 |   -0.19 1846 |  +13.41  476 |  Illinois
1443  Martin Giant              =  +0.35      152  |   +0.64 1076 |   -0.29 1946 |   -4.66 2021 |  UNC Greensboro
1444  Luke Winkel               =  +0.35      317  |   +0.12 1575 |   +0.23 1420 |   -4.06 1957 |  North Dakota
1445  Abijah Franklin           =  +0.35      317  |   +0.98  815 |   -0.64 2317 |   +6.32 1003 |  Furman
1446  Andrew Hilman             =  +0.35      374  |   +0.28 1423 |   +0.07 1583 |   +2.16 1399 |  San Francisco
1447  Ognjen Stankovic          =  +0.34      308  |   +0.00 1690 |   +0.34 1299 |   -2.74 1825 |  Manhattan
1448  Nick Petronio             =  +0.33      354  |   +0.72  999 |   -0.39 2045 |   +2.13 1403 |  Delaware
1449  DUG.MCDANIEL              =  +0.33      160  |   -0.26 1966 |   +0.59 1041 |   +2.24 1393 |  Pacific
1450  Luke Jack                 =  +0.33      180  |   -0.13 1832 |   +0.47 1152 |   -4.26 1975 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Junjie Wang               =  +0.33      333  |   -0.78 2415 |   +1.11  614 |   +0.17 1565 |  Massachusetts
1452  Darius Washington III     =  +0.33      351  |   +0.70 1008 |   -0.38 2034 |   -3.60 1906 |  Coastal Carolina
1453  Jalen Vazquez             =  +0.32      289  |   +0.81  934 |   -0.48 2151 |   -2.05 1772 |  Lehigh
1454  Eetu Heinonen             =  +0.32      146  |   -0.09 1777 |   +0.41 1215 |  +13.37  479 |  Davidson
1455  Luke Skaljac              =  +0.32      308  |   +1.00  799 |   -0.68 2377 |   +4.60 1172 |  Miami (OH)
1456  Kayvaun Mulready          =  +0.32      503  |   +1.59  454 |   -1.27 2835 |   +5.98 1040 |  Georgetown
1457  Brady MacAdams            =  +0.32      110  |   -0.39 2088 |   +0.71  927 |   -0.44 1625 |  Marist
1458  Arness Lawson             =  +0.32      205  |   +0.52 1192 |   -0.20 1864 |   +4.57 1178 |  Duquesne
1459  Yoav Berman               =  +0.31      394  |   +0.61 1101 |   -0.29 1955 |   +5.05 1137 |  Duquesne
1460  Caleb Steger              =  +0.31      117  |   +0.64 1072 |   -0.33 1983 |  +11.27  607 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Elhadji Diallo            =  +0.31      156  |   -1.43 2897 |   +1.75  241 |   -0.64 1642 |  UMass Lowell
1462  Tony Williams             =  +0.31      351  |   +0.02 1674 |   +0.29 1364 |   +1.37 1458 |  Fairfield
1463  Kwame Evans Jr.           =  +0.31      307  |   -0.32 2022 |   +0.64  999 |   +5.21 1120 |  Villanova
1464  Troy Henderson            =  +0.31      154  |   +0.35 1362 |   -0.04 1694 |  +10.61  649 |  Tennessee
1465  Issac Williamson          =  +0.30      222  |   -1.28 2803 |   +1.58  320 |   -0.36 1618 |  UNLV
1466  Ryan Blount               =  +0.30      293  |   -0.24 1950 |   +0.54 1082 |   +0.99 1490 |  Tulane
1467  Terrance Ford Jr.         =  +0.30      134  |   -0.40 2096 |   +0.70  935 |   +0.32 1551 |  UNLV
1468  BB.WASHINGTON             =  +0.30      205  |   +0.29 1415 |   +0.01 1647 |   +3.53 1277 |  FGCU
1469  Erich Harding             =  +0.30      194  |   -1.62 2985 |   +1.92  181 |   +2.93 1342 |  Marshall
1470  Dorian Finister           =  +0.30      283  |   -0.33 2027 |   +0.62 1008 |   +5.57 1081 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Curtis Givens III         =  +0.29      178  |   -0.91 2541 |   +1.21  535 |   +6.37  999 |  Ohio St.
1472  Jasai Miles               =  +0.29      425  |   -0.16 1867 |   +0.46 1167 |   +0.73 1515 |  LMU (CA)
1473  Jovan Jester Jr.          =  +0.29      316  |   +0.11 1580 |   +0.18 1466 |   +4.28 1206 |  UC Irvine
1474  Blake Forrest             =  +0.29      322  |   -0.17 1877 |   +0.46 1159 |   -1.06 1678 |  Colgate
1475  Jed Miller                =  +0.29      285  |   +0.51 1200 |   -0.22 1885 |   +0.77 1510 |  Montana St.
1476  Tyler King                =  +0.29      235  |   -1.58 2964 |   +1.86  202 |   +1.40 1457 |  SIUE
1477  Rahmir Barno              =  +0.28      171  |   +1.18  673 |   -0.90 2563 |   -1.99 1767 |  UC San Diego
1478  Trashaun Combs-Pierce     =  +0.28      152  |   -0.23 1939 |   +0.51 1113 |   +1.32 1460 |  Louisiana Tech
1479  Caden Bell                =  +0.28      328  |   +1.04  776 |   -0.76 2437 |   -3.99 1946 |  UTRGV
1480  Alonzo Dodd               =  +0.28      337  |   +1.11  726 |   -0.83 2501 |   -8.85 2427 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Wyatt DeGraaf             =  +0.28      129  |   -0.05 1734 |   +0.33 1307 |   +3.10 1323 |  Brown
1482  Kris Parker               =  +0.28      199  |   -1.08 2669 |   +1.36  444 |   +5.23 1116 |  Kennesaw St.
1483  Christian Doerr           =  +0.27      246  |   -0.60 2272 |   +0.87  781 |   +4.22 1213 |  Towson
1484  Terry McMorris            =  +0.27      238  |   -0.67 2331 |   +0.95  720 |   +2.03 1414 |  San Diego
1485  Dragos Lungu              =  +0.27      407  |   +0.09 1601 |   +0.18 1465 |   -1.65 1745 |  Fresno St.
1486  Luca Ace-Nasteski         =  +0.27      166  |   -0.72 2363 |   +0.99  691 |   -5.81 2141 |  Harvard
1487  MAJOR.FREEMAN             =  +0.27      136  |   -0.56 2240 |   +0.83  815 |  -13.25 2766 |  Texas Southern
1488  Ylan Esso Essis           =  +0.27      293  |   -0.01 1698 |   +0.28 1378 |   +4.38 1196 |  UC Davis
1489  Connor Dubsky             =  +0.27      265  |   +1.41  549 |   -1.15 2757 |   -5.28 2091 |  UNC Asheville
1490  Adam Harakow              =  +0.27      258  |   -0.19 1900 |   +0.46 1164 |   +3.43 1289 |  Western Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Madison Durr              =  +0.26      337  |   -0.58 2262 |   +0.85  799 |   -8.91 2432 |  Monmouth
1492  Stevie Elam               =  +0.26      291  |   +0.32 1381 |   -0.06 1712 |   +4.37 1197 |  Miami (OH)
1493  Carlos Varela             =  +0.26      252  |   -1.31 2829 |   +1.57  332 |   -7.15 2264 |  UMBC
1494  Kyrone Alexander          =  +0.26      439  |   -0.08 1758 |   +0.33 1308 |   +4.05 1235 |  Boston U.
1495  Jacobe Whitted            =  +0.26      226  |   +0.74  990 |   -0.48 2148 |   -3.61 1907 |  North Ala.
1496  Josiah Moore              =  +0.25      370  |   -0.07 1755 |   +0.32 1316 |   +1.67 1440 |  Tulane
1497  Trey Harris III           =  +0.25      190  |   +0.26 1444 |   -0.01 1658 |   -1.90 1758 |  Tarleton St.
1498  Pace Prosser              =  +0.25      583  |   +1.20  654 |   -0.95 2611 |   +3.61 1268 |  Siena
1499  Alliou Fall               =  +0.25      209  |   -0.48 2168 |   +0.72  911 |   -0.58 1637 |  Iona
1500  Elias Obenyah             =  +0.25      182  |   -0.27 1979 |   +0.52 1105 |   +4.38 1194 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Mason Jones               =  +0.25      284  |   -1.52 2936 |   +1.76  231 |   -5.96 2149 |  Ball St.
1502  Sam Orme                  =  +0.24      266  |   -0.14 1839 |   +0.38 1235 |  +14.30  428 |  Nebraska
1503  Nathan Kirk               =  +0.24      239  |   +0.61 1100 |   -0.37 2020 |   -0.52 1629 |  Iona
1504  Kaden Tate                =  +0.24      174  |   -1.48 2919 |   +1.72  254 |   -6.20 2168 |  North Dakota St.
1505  Bryce Heard               =  +0.24      286  |   -0.27 1978 |   +0.51 1112 |   +8.00  852 |  Wichita St.
1506  Malik Messina-Moore       =  +0.24      363  |   +0.81  933 |   -0.56 2244 |   +2.84 1346 |  Illinois St.
1507  Dennis Parker, Jr.        =  +0.24      124  |   +0.79  952 |   -0.55 2220 |   +7.84  867 |  Kansas
1508  Karter Knox               =  +0.24      379  |   +0.34 1366 |   -0.11 1758 |   +2.61 1364 |  Louisville
1509  Makhi Leach               =  +0.24      333  |   +1.50  494 |   -1.26 2832 |   +1.20 1471 |  Bowling Green
1510  Dallas Hobbs              =  +0.23      263  |   -0.40 2097 |   +0.63 1002 |   +0.59 1529 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  William Whorton           =  +0.23      145  |   +0.50 1208 |   -0.27 1928 |   +3.98 1240 |  Memphis
1512  CJ Happy                  =  +0.23      152  |   -0.43 2128 |   +0.66  968 |   -0.04 1584 |  Princeton
1513  Jean Lafleur              =  +0.23      114  |   -0.29 1999 |   +0.52 1098 |  -15.42 2900 |  ULM
1514  Cameron Fens              =  +0.23      146  |   -0.09 1783 |   +0.32 1320 |   +3.51 1279 |  North Carolina
1515  Lazar Milosevic           =  +0.23      268  |   +1.77  376 |   -1.54 2980 |   -0.56 1635 |  Longwood
1516  Lamar Washington          =  +0.23      141  |   -0.78 2412 |   +1.00  680 |   +3.92 1244 |  Boise St.
1517  Julian Bowie              =  +0.23      263  |   +0.90  866 |   -0.68 2367 |   +4.43 1187 |  Boise St.
1518  Jazz Gardner              =  +0.23      153  |   -0.99 2602 |   +1.22  525 |   +6.32 1002 |  Saint Mary's (CA)
1519  Fynn Schott               =  +0.22      185  |   +0.97  821 |   -0.75 2433 |   +1.13 1479 |  Utah
1520  Rashund Washington Jr     =  +0.22      364  |   +0.43 1276 |   -0.21 1874 |   +3.52 1278 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Maruan Cicic              =  +0.22      165  |   +0.69 1023 |   -0.47 2135 |   -3.28 1875 |  Green Bay
1522  RJ Taylor                 =  +0.21      307  |   +0.40 1313 |   -0.18 1844 |  -12.60 2722 |  Oakland
1523  Josh Reed                 =  +0.21      360  |   +0.06 1637 |   +0.16 1495 |   +4.37 1198 |  Penn St.
1524  Aleksa Dimitrijevic       =  +0.21      122  |   -0.11 1803 |   +0.32 1327 |   +7.56  892 |  Tulsa
1525  Antonio Dorn              =  +0.21      116  |   +0.39 1318 |   -0.18 1842 |   +8.84  789 |  Wake Forest
1526  Jay Tyler                 =  +0.21      245  |   +0.36 1352 |   -0.15 1810 |   +2.63 1360 |  Louisiana Tech
1527  Luka Skoric               =  +0.21      192  |   -0.43 2130 |   +0.64  986 |   +6.45  994 |  San Diego St.
1528  Aleix Sempere             =  +0.21      277  |   +0.43 1269 |   -0.22 1887 |   -8.09 2354 |  West Ga.
1529  Oliver Junker             =  +0.21      137  |   +0.08 1618 |   +0.13 1515 |   -4.10 1963 |  North Dakota St.
1530  Lenny Anigbata            =  +0.21      347  |   +0.12 1574 |   +0.08 1573 |   +2.06 1413 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Jaden Alexander           =  +0.21      404  |   +0.40 1309 |   -0.19 1860 |   +0.88 1499 |  CSU Bakersfield
1532  Kase Wynott               =  +0.21      367  |   +0.62 1086 |   -0.42 2080 |   -1.75 1753 |  Idaho
1533  Dayton Forsythe           =  +0.20      177  |   +0.53 1175 |   -0.33 1984 |   +7.64  882 |  Oklahoma
1534  Ben Shtolzberg            =  +0.20      201  |   +0.42 1285 |   -0.22 1889 |  +15.45  368 |  Murray St.
1535  Mujahiid Burton           =  +0.20      121  |   +0.63 1077 |   -0.43 2096 |   -1.95 1764 |  N.C. A&T
1536  Tyrin Jones               =  +0.20      358  |   +0.92  854 |   -0.72 2406 |   -1.22 1699 |  UNLV
1537  Owen Larson               =  +0.20      445  |   -0.15 1856 |   +0.35 1284 |   +0.50 1537 |  Drake
1538  Mikah Ballew              =  +0.20      338  |   +0.35 1363 |   -0.15 1815 |   +0.40 1545 |  CSUN
1539  Connor Dow                =  +0.19      248  |   +0.47 1240 |   -0.27 1934 |   -5.23 2086 |  Oral Roberts
1540  Julian Greer              =  +0.19      113  |   -0.05 1731 |   +0.24 1406 |  -19.31 3061 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Dallas Washington         =  +0.19      234  |   -0.45 2145 |   +0.64  988 |   -5.27 2090 |  UC Riverside
1542  Parker Seithel            =  +0.19      196  |   +0.23 1470 |   -0.04 1691 |   -6.51 2201 |  Lindenwood
1543  Jameel Morris             =  +0.19      277  |   +0.10 1588 |   +0.09 1567 |  -12.01 2686 |  Bethune-Cookman
1544  Jerrin Samuel             =  +0.19      163  |   -0.03 1704 |   +0.22 1428 |   +6.75  967 |  Furman
1545  Josiah Sanders            =  +0.19      369  |   +1.02  794 |   -0.83 2504 |   +5.80 1062 |  Colorado
1546  Dylan Benner              =  +0.19      201  |   +0.03 1673 |   +0.16 1491 |   -2.47 1808 |  Army West Point
1547  Bradley Floyd             =  +0.18      290  |   -0.63 2288 |   +0.81  829 |   -4.11 1964 |  Austin Peay
1548  Iliam Fevry               =  +0.18      242  |   +0.87  886 |   -0.69 2381 |   -1.46 1719 |  South Dakota
1549  Federico Grani            =  +0.18      128  |   -0.12 1822 |   +0.30 1344 |   +8.49  816 |  New Mexico
1550  Dace Pleasant             =  +0.18      248  |   -1.51 2935 |   +1.69  269 |   -7.86 2329 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Jevon Porter              =  +0.18      420  |   +0.70 1013 |   -0.52 2190 |   +0.52 1534 |  LMU (CA)
1552  Cameron Hiatt             =  +0.18      276  |   +0.37 1345 |   -0.19 1850 |   -1.29 1707 |  Dartmouth
1553  Eternity Eguagie          =  +0.18      282  |   +0.79  947 |   -0.62 2300 |   +3.01 1330 |  Rice
1554  Aidan Rice                =  +0.17      284  |   +0.57 1137 |   -0.40 2054 |   -5.53 2112 |  UC Riverside
1555  Justin Moore              =  +0.17      322  |   -0.09 1789 |   +0.27 1391 |   -6.76 2225 |  Hofstra
1556  Curtis Williams Jr.       =  +0.17      299  |   -0.45 2150 |   +0.63 1006 |  +10.16  690 |  High Point
1557  Evan Haywood              =  +0.17      390  |   +1.01  795 |   -0.84 2519 |   +4.62 1169 |  Pepperdine
1558  Pharrel Payne             =  +0.17      388  |   +0.28 1418 |   -0.11 1766 |   +4.94 1143 |  Maryland
1559  Jason Asemota             =  +0.17      110  |   -0.14 1841 |   +0.31 1333 |   +6.79  961 |  UCF
1560  MJ Thomas                 =  +0.17      186  |   +0.31 1395 |   -0.15 1808 |   -0.10 1589 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Mike Price                =  +0.17      318  |   +0.37 1341 |   -0.20 1866 |  -11.10 2634 |  Chicago St.
1562  Oskar Stumer              =  +0.16      364  |   +0.61 1105 |   -0.45 2117 |   -3.66 1916 |  Denver
1563  Jase Butler               =  +0.15      475  |   +1.80  359 |   -1.65 3034 |   +0.66 1521 |  Colorado St.
1564  Connor Teasley            =  +0.15      108  |   -0.12 1815 |   +0.27 1388 |  -12.50 2719 |  Bethune-Cookman
1565  Jaden Daughtry            =  +0.15      301  |   +0.91  863 |   -0.76 2434 |   +4.91 1147 |  Stony Brook
1566  Quentin Duncan            =  +0.15      196  |   -0.59 2266 |   +0.74  893 |   -6.91 2241 |  NJIT
1567  Josh Ward                 =  +0.15      378  |   +0.81  927 |   -0.66 2342 |   +0.83 1506 |  Cal St. Fullerton
1568  Adante’ Holiman           =  +0.15      359  |   +1.54  479 |   -1.40 2904 |   +4.89 1151 |  Old Dominion
1569  Isaiah Malone             =  +0.15      161  |   +0.63 1078 |   -0.49 2157 |   +3.08 1324 |  UCF
1570  Erwann Bussing            =  +0.14      180  |   -0.45 2149 |   +0.60 1030 |   -4.24 1973 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Elijah Garner             =  +0.14      201  |   +0.71 1007 |   -0.56 2239 |   -9.34 2473 |  Idaho St.
1572  Dallas Thomas             =  +0.14      266  |   -1.00 2613 |   +1.15  584 |   +0.63 1523 |  Clemson
1573  Darius Bivins             =  +0.14      392  |   +0.51 1193 |   -0.37 2025 |   +6.04 1031 |  Saint Mary's (CA)
1574  Hank Alvey                =  +0.14      345  |   -0.15 1855 |   +0.30 1354 |   -3.46 1891 |  Lehigh
1575  Quinton Perkins II        =  +0.14      420  |   +0.21 1494 |   -0.07 1719 |   -7.05 2248 |  Mercer
1576  Manasseh Stackhouse       =  +0.14      279  |   -0.18 1890 |   +0.33 1315 |   +1.28 1464 |  IU Indy
1577  Uzziah Buntyn             =  +0.14      247  |   -0.05 1727 |   +0.19 1453 |   +1.65 1441 |  NIU
1578  Giannos Xanthopoulos      =  +0.14      147  |   -0.82 2450 |   +0.96  710 |   -7.16 2267 |  New Hampshire
1579  Elijah Hulsewe            =  +0.14      111  |   +0.42 1292 |   -0.28 1939 |   +5.91 1050 |  UCF
1580  Ose Okojie                =  +0.14      179  |   -0.51 2204 |   +0.65  981 |   +1.73 1435 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Jack Payne                =  +0.14      375  |   -0.06 1743 |   +0.19 1450 |   -5.48 2105 |  Long Beach St.
1582  Elijah Parker             =  +0.13      198  |   +0.12 1576 |   +0.02 1640 |   -5.68 2132 |  Central Conn. St.
1583  Quinn Costello            =  +0.13      307  |   +1.08  748 |   -0.94 2600 |   +6.64  979 |  Michigan
1584  Eric Parnell              =  +0.13      123  |   +0.66 1050 |   -0.53 2211 |   +3.37 1296 |  Georgia St.
1585  Louis OKeefe              =  +0.13      199  |   -0.45 2142 |   +0.58 1052 |   -1.11 1688 |  Princeton
1586  LaDricus Pittman          =  +0.13      339  |   +0.29 1416 |   -0.16 1821 |   -2.36 1801 |  Drexel
1587  David Torresani           =  +0.13      144  |   -1.59 2973 |   +1.72  252 |   +7.78  869 |  San Diego St.
1588  Javon Perry               =  +0.13      135  |   -0.36 2058 |   +0.49 1134 |   +6.82  957 |  Rhode Island
1589  Zsombor Maronka           =  +0.13      120  |   +1.09  738 |   -0.96 2619 |  +10.99  627 |  St. John's (NY)
1590  Jayden Ndjigue            =  +0.12      156  |   -0.56 2243 |   +0.69  943 |   -2.36 1802 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  EJ Vernon                 =  +0.12      213  |   -1.24 2784 |   +1.37  441 |   +5.10 1132 |  Boston U.
1592  Angelo Brizzi             =  +0.12      157  |   +0.62 1085 |   -0.50 2173 |   +5.38 1099 |  North Carolina
1593  Joshua Obiora             =  +0.12      359  |   +0.77  963 |   -0.65 2332 |   -4.62 2018 |  Delaware St.
1594  Caleb Jones               =  +0.12      479  |   +1.87  338 |   -1.75 3071 |   -2.91 1846 |  Queens (NC)
1595  Jimmie Williams           =  +0.12      265  |   +0.39 1319 |   -0.28 1937 |   +6.25 1014 |  Ohio St.
1596  Tayshawn Comer            =  +0.11      290  |   -1.00 2606 |   +1.11  613 |   +3.34 1300 |  Washington
1597  Trap Johnson              =  +0.11      325  |   -0.52 2214 |   +0.64  998 |   -1.67 1747 |  VMI
1598  Phat Phat Brooks          =  +0.11      346  |   +0.80  943 |   -0.69 2378 |   -8.06 2352 |  Central Mich.
1599  Jason Singleton           =  +0.11      285  |   -0.43 2133 |   +0.55 1079 |   -5.49 2108 |  Harvard
1600  Victory Onuetu            =  +0.11      128  |   -1.49 2922 |   +1.60  311 |   +5.10 1133 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Charles Johnston          =  +0.11      363  |   +1.55  474 |   -1.43 2926 |   +5.32 1109 |  Furman
1602  Myles Blackley            =  +0.11      282  |   -0.18 1886 |   +0.29 1361 |   -3.57 1900 |  New Hampshire
1603  Tucker Anderson           =  +0.11      248  |   +0.23 1466 |   -0.12 1777 |   -2.16 1784 |  Central Ark.
1604  Tahlan Pettway            =  +0.11      404  |   +1.19  664 |   -1.08 2715 |   +6.81  958 |  UNCW
1605  Cameron Elwer             =  +0.10      311  |   +0.94  838 |   -0.84 2510 |   +6.22 1017 |  Furman
1606  Isaiah Howard             =  +0.10      383  |   +0.01 1688 |   +0.10 1558 |   -4.10 1962 |  Grambling
1607  Peyton White              =  +0.10      267  |   +0.26 1439 |   -0.16 1818 |   +7.63  884 |  Nevada
1608  Evan Ashe                 =  +0.10      187  |   -0.15 1845 |   +0.25 1403 |   -3.18 1869 |  Binghamton
1609  Elijah Saunders           =  +0.10      177  |   +0.76  971 |   -0.66 2348 |   +3.37 1295 |  Providence
1610  Bryson Wilson             =  +0.10      133  |   -0.41 2110 |   +0.51 1109 |   -4.80 2035 |  Saint Peter's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Terron Garrett            =  +0.10      315  |   +0.29 1413 |   -0.19 1858 |   +4.25 1210 |  Valparaiso
1612  Beckett Currie            =  +0.10      397  |   +0.41 1300 |   -0.31 1975 |   -3.89 1936 |  Lafayette
1613  Jack Whitbourn            =  +0.10      259  |   +0.51 1195 |   -0.42 2078 |   +5.21 1119 |  Fordham
1614  Dwayne Aristode           =  +0.09      235  |   +1.14  702 |   -1.04 2676 |   +2.64 1359 |  Oregon
1615  Latief Lorenzano-White    =  +0.09      387  |   +0.48 1230 |   -0.38 2043 |   -1.73 1752 |  Drexel
1616  Xavier Amos               =  +0.09      166  |   -0.46 2152 |   +0.55 1078 |   +4.11 1229 |  Loyola Chicago
1617  Chandler Jackson          =  +0.08      356  |   +1.13  712 |   -1.04 2677 |  -10.23 2550 |  Milwaukee
1618  Max Garcia-Plata          =  +0.08      158  |   -0.05 1726 |   +0.13 1520 |  -12.16 2697 |  UIW
1619  Heri Bukinga              =  +0.08      146  |   -0.98 2594 |   +1.06  646 |   -8.48 2383 |  Omaha
1620  Josh Goodwin              =  +0.08      157  |   +0.37 1334 |   -0.30 1956 |   -3.56 1899 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Alex Dupre                =  +0.08      174  |   +0.45 1252 |   -0.37 2026 |   -1.24 1702 |  Utah Tech
1622  Ashton Simmons            =  +0.08      122  |   +0.76  978 |   -0.68 2374 |   +2.92 1344 |  SFA
1623  Jaen Chatman              =  +0.08      115  |   +0.53 1184 |   -0.45 2118 |   +6.59  987 |  Rhode Island
1624  Tylon Chatman             =  +0.07      242  |   -0.93 2550 |   +1.00  683 |   -5.08 2064 |  UNC Asheville
1625  Rashawn Tibby             =  +0.07      105  |   -0.05 1728 |   +0.12 1528 |   -4.93 2049 |  Central Conn. St.
1626  Josh Ahayere              =  +0.07      361  |   +0.47 1234 |   -0.41 2067 |   -1.53 1727 |  Colgate
1627  Aliou Maiga               =  +0.07      122  |   +0.14 1562 |   -0.07 1723 |   +7.48  898 |  Arkansas St.
1628  Linus Holmstrom           =  +0.06      301  |   +0.38 1327 |   -0.32 1981 |   -4.60 2015 |  Youngstown St.
1629  Abou Magassa              =  +0.06      168  |   +0.85  899 |   -0.79 2466 |   -6.19 2167 |  UNC Asheville
1630  Isak Homelius             =  +0.06      247  |   +1.23  635 |   -1.17 2772 |   -5.53 2113 |  Eastern Wash.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Martin Minarovjech        =  +0.06      111  |   -0.16 1866 |   +0.22 1425 |   +1.27 1465 |  Lamar University
1632  Josh Irving               =  +0.06      192  |   -0.75 2390 |   +0.81  830 |  +14.59  413 |  Texas A&M
1633  Mitchell Taylor           =  +0.06      275  |   -0.48 2173 |   +0.54 1087 |   -7.41 2286 |  South Carolina St.
1634  Desmond Kent Jr.          =  +0.05      204  |   +0.56 1144 |   -0.51 2180 |   -7.10 2255 |  A&M-Corpus Christi
1635  Will Shaver               =  +0.05      293  |   -0.14 1835 |   +0.19 1454 |   -3.16 1867 |  Samford
1636  Dylan James               =  +0.05      340  |   -1.39 2876 |   +1.44  400 |  +12.80  510 |  George Washington
1637  HARRY.BEAUCHAMP           =  +0.05      129  |   -0.51 2199 |   +0.56 1067 |   -4.86 2042 |  Central Ark.
1638  Tyler Behrend             =  +0.05      196  |   +0.19 1515 |   -0.14 1800 |   +8.50  814 |  Grand Canyon
1639  Tyrone Riley IV           =  +0.05      131  |   +1.54  478 |   -1.50 2957 |   +8.80  792 |  Oregon
1640  Jasraj Gill               =  +0.04      363  |   +0.14 1555 |   -0.10 1753 |   -3.87 1933 |  Lafayette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Jacob Zhu                 =  +0.04      236  |   +0.70 1016 |   -0.65 2338 |   -5.27 2089 |  Western Caro.
1642  Tate McCubbin             =  +0.04      262  |   +1.64  427 |   -1.60 3011 |   -4.08 1960 |  UNI
1643  Tan Yildizoglu            =  +0.04      326  |   -0.71 2357 |   +0.75  887 |   +3.44 1288 |  Siena
1644  Dwayne Pierce             =  +0.04      352  |   +0.47 1236 |   -0.43 2095 |   -5.15 2075 |  Grambling
1645  Josiah Cunningham         =  +0.04      268  |   +0.86  891 |   -0.83 2499 |   +6.29 1009 |  Columbia
1646  Jalen Langsy              =  +0.04      405  |   +0.77  962 |   -0.74 2421 |   -3.11 1864 |  South Alabama
1647  Taye Moore                =  +0.03      205  |   -0.71 2361 |   +0.75  891 |   -7.60 2303 |  Western Ill.
1648  Sasa Ciani                =  +0.03      223  |   -0.70 2350 |   +0.73  904 |   -5.56 2119 |  Sacramento St.
1649  Romari Robinson           =  +0.03      151  |   -0.04 1717 |   +0.07 1585 |   -6.10 2160 |  Sacramento St.
1650  Jacob Hogarth             =  +0.02      198  |   +0.27 1430 |   -0.25 1906 |   +4.36 1200 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Parker Friedrichsen       =  +0.02      171  |   +0.22 1485 |   -0.19 1859 |   +2.92 1345 |  Washington
1652  Mari Jordan               =  +0.02      335  |   -0.32 2023 |   +0.35 1291 |  -11.86 2678 |  Bethune-Cookman
1653  Jacoby Hill               =  +0.02      318  |   -0.70 2352 |   +0.72  910 |   +3.65 1263 |  Kennesaw St.
1654  Jaylen Alexander          =  +0.02      286  |   -1.03 2638 |   +1.05  655 |   +0.37 1547 |  Kansas St.
1655  Courtland Muldrew         =  +0.02      114  |   -0.30 2003 |   +0.32 1325 |  +10.08  695 |  Georgia Tech
1656  Ruey Ruey                 =  +0.02      301  |   +0.42 1291 |   -0.40 2059 |   -1.94 1762 |  Niagara
1657  Lazerek Houston           =  +0.02      423  |   +0.82  921 |   -0.80 2475 |   -4.99 2061 |  Washington St.
1658  Caleb McAbee              =  +0.01      141  |   -0.25 1962 |   +0.26 1396 |   -5.81 2140 |  Campbell
1659  Bryson Bahl               =  +0.01      123  |   +0.13 1569 |   -0.12 1769 |   +0.42 1543 |  Drake
1660  Anthony Smith lll         =  +0.01      334  |   +2.51  145 |   -2.50 3230 |   -7.22 2271 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Carter Bjerke             =  +0.01      388  |   +0.32 1386 |   -0.31 1970 |   +2.81 1347 |  St. Thomas (MN)
1662  Christian Williams        =  +0.01      361  |   +0.37 1336 |   -0.36 2014 |   +1.17 1475 |  Cal St. Fullerton
1663  Quentin Heady             =  +0.01      133  |   +1.34  578 |   -1.34 2868 |   -9.86 2522 |  Bethune-Cookman
1664  Isaiah Mbeng              =  +0.00      246  |   -0.48 2176 |   +0.49 1137 |   -3.63 1911 |  Elon
1665  Josiah Parker             =  +0.00      312  |   +1.06  761 |   -1.06 2695 |   +4.07 1231 |  Georgetown
1666  IJ Ezuma                  =  +0.00      113  |   -1.15 2722 |   +1.15  582 |  -10.98 2628 |  Bethune-Cookman
1667  Jeremy Lorenz             =  +0.00      384  |   +0.56 1142 |   -0.56 2243 |   +2.34 1388 |  St. Thomas (MN)
1668  Ryan Hunt                 =  +0.00      139  |   +0.49 1221 |   -0.49 2153 |  +10.19  687 |  TCU
1669  Jackson Cooper            =  -0.00      361  |   +0.24 1459 |   -0.25 1904 |   -5.41 2102 |  Indiana St.
1670  Josh Harris               =  -0.01      380  |   +0.49 1217 |   -0.50 2164 |   -1.61 1736 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Aidan McDowell            =  -0.01      373  |   -0.17 1871 |   +0.15 1499 |   -3.44 1885 |  Sam Houston
1672  BJ Omot                   =  -0.01      194  |   -0.51 2206 |   +0.50 1119 |   -2.91 1845 |  CSUN
1673  Papa Amadou Kante         =  -0.02      245  |   +0.35 1356 |   -0.37 2023 |   -5.44 2104 |  Little Rock
1674  RJ.YOUNG                  =  -0.02      151  |   -1.00 2611 |   +0.98  693 |   -3.20 1870 |  Central Ark.
1675  Dennis Johnson III        =  -0.02      344  |   +0.81  928 |   -0.83 2502 |   -3.41 1883 |  Portland St.
1676  Cooper Noard              =  -0.02      395  |   +0.80  939 |   -0.82 2496 |   -3.04 1855 |  Samford
1677  Paulius Narvilas          =  -0.03      289  |   +0.41 1301 |   -0.44 2097 |   -1.62 1737 |  VMI
1678  Demar Burton              =  -0.03      205  |   -0.19 1899 |   +0.16 1488 |  -13.36 2771 |  Eastern Ill.
1679  Alexander Daushvili       =  -0.03      270  |   -0.42 2122 |   +0.39 1230 |   -2.61 1818 |  VMI
1680  Jordan Pyke               =  -0.03      363  |   +0.95  833 |   -0.98 2626 |   +6.17 1021 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Zack Davidson             =  -0.03      235  |   -0.00 1692 |   -0.03 1682 |   +4.13 1225 |  Hawaii
1682  Ramel Bethea              =  -0.03      109  |   -0.73 2373 |   +0.70  936 |   -8.45 2382 |  The Citadel
1683  AJ Rodriguez              =  -0.03      191  |   -0.76 2394 |   +0.73  907 |  -14.21 2833 |  Wagner
1684  Will James, Jr.           =  -0.03      313  |   -0.86 2487 |   +0.83  816 |   -3.07 1859 |  Toledo
1685  Benicio Leons             =  -0.04      235  |   +0.19 1516 |   -0.22 1886 |   -7.14 2263 |  Stonehill
1686  Shareef Jackson           =  -0.04      312  |   +0.22 1477 |   -0.26 1918 |   -4.02 1949 |  Lafayette
1687  Jayden Harrington         =  -0.04      200  |   -0.92 2543 |   +0.88  775 |   -1.00 1669 |  Colgate
1688  Ethan Taylor              =  -0.04      158  |   +0.62 1090 |   -0.66 2344 |  +10.66  646 |  Michigan St.
1689  Cole Crissman             =  -0.04      106  |   -0.64 2295 |   +0.60 1034 |   -3.02 1853 |  Ga. Southern
1690  Diing Maiwen              =  -0.04      186  |   -0.61 2278 |   +0.57 1061 |   -9.84 2521 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Trent Middleton Jr.       =  -0.04      238  |   -0.09 1781 |   +0.05 1606 |   -5.38 2100 |  Louisiana
1692  Justin Johnson            =  -0.04      293  |   -0.85 2472 |   +0.80  835 |  -10.51 2580 |  LIU
1693  Max Majerle               =  -0.05      175  |   +1.22  637 |   -1.27 2836 |  -10.29 2556 |  Northern Ariz.
1694  Tate Laczkowski           =  -0.05      305  |   -0.62 2283 |   +0.57 1058 |   -2.89 1841 |  Army West Point
1695  Ty'Reek Coleman           =  -0.05      199  |   -0.13 1826 |   +0.08 1579 |  +11.44  601 |  Iowa
1696  Bradey Henige             =  -0.05      316  |   +0.89  874 |   -0.94 2596 |   -2.82 1834 |  Fresno St.
1697  Alex Egbuonu              =  -0.05      117  |   +0.32 1382 |   -0.37 2029 |  +11.22  610 |  Marquette
1698  Justin McBride            =  -0.05      114  |   +0.41 1302 |   -0.46 2125 |   +5.54 1084 |  Kentucky
1699  Jaeden Roberts            =  -0.06      274  |   +0.10 1586 |   -0.16 1823 |   -6.32 2182 |  Western Caro.
1700  Esyah Pippa-White         =  -0.06      111  |   +0.97  822 |   -1.03 2668 |   +2.95 1338 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Eian Elmer                =  -0.06      235  |   -0.33 2029 |   +0.27 1387 |   +4.76 1157 |  Wisconsin
1702  TK Lawson                 =  -0.06      114  |   -0.23 1938 |   +0.17 1485 |  -22.42 3140 |  Jackson St.
1703  JoJo Wallace              =  -0.06      219  |   +0.22 1482 |   -0.28 1938 |   -2.65 1821 |  Sacred Heart
1704  Eric Chatfield Jr         =  -0.06      190  |   +0.41 1298 |   -0.48 2143 |   -7.74 2317 |  Bryant
1705  Axton Perry               =  -0.07      187  |   +0.60 1115 |   -0.66 2352 |   -5.77 2138 |  Southeast Mo. St.
1706  Tristan Hankins           =  -0.07      402  |   +0.31 1396 |   -0.38 2033 |   -4.31 1982 |  UT Arlington
1707  Abdullah Ahmed            =  -0.07      214  |   -1.74 3032 |   +1.67  282 |   -1.70 1751 |  Massachusetts
1708  Evan Mahaffey             =  -0.07      302  |   -0.27 1981 |   +0.20 1442 |   +6.78  964 |  Akron
1709  Oliver Kullamäe           =  -0.07      186  |   +0.19 1510 |   -0.26 1920 |   +4.69 1164 |  San Jose St.
1710  Ryan Burbach              =  -0.07      200  |   -0.53 2221 |   +0.47 1155 |   -2.29 1794 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Trevor Roe                =  -0.08      409  |   -0.12 1819 |   +0.05 1605 |   -8.61 2401 |  Le Moyne
1712  Brandon Ivery             =  -0.08      124  |   -0.52 2213 |   +0.45 1177 |   -1.63 1739 |  N.C. A&T
1713  Jackson Crawford          =  -0.08      378  |   +0.66 1049 |   -0.74 2424 |   -2.95 1847 |  Charleston So.
1714  Sheridan Sharp            =  -0.08      272  |   -0.64 2298 |   +0.56 1062 |  -10.13 2545 |  Nicholls
1715  Donavin Young             =  -0.08      125  |   -0.25 1957 |   +0.17 1475 |   +1.95 1419 |  Stanford
1716  Alex Atkinson             =  -0.08      166  |   -1.63 2988 |   +1.55  347 |   +2.16 1401 |  Towson
1717  Damon Howard Jr           =  -0.08      121  |   -0.85 2473 |   +0.77  875 |   +5.58 1078 |  Tennessee St.
1718  Treyson Anderson          =  -0.08      250  |   -0.22 1933 |   +0.14 1514 |   +3.30 1305 |  Butler
1719  Robert Jennings           =  -0.08      153  |   -0.76 2398 |   +0.68  952 |   +5.22 1117 |  Maryland
1720  Malik Ferguson            =  -0.08      221  |   -0.50 2191 |   +0.42 1209 |  -18.11 3019 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Jaren Curtis              =  -0.09      143  |   +0.61 1097 |   -0.70 2388 |  -10.54 2585 |  Wagner
1722  Kam Sanders               =  -0.09      460  |   +1.31  595 |   -1.39 2899 |   +1.31 1462 |  Air Force
1723  Luca Soroa Schaller       =  -0.09      445  |   +0.23 1464 |   -0.32 1977 |   -9.62 2503 |  Bucknell
1724  Jayshayne Woodard         =  -0.09      145  |   -0.02 1700 |   -0.07 1726 |   -2.05 1771 |  East Carolina
1725  Elijah Brooks             =  -0.09      247  |   -0.33 2026 |   +0.24 1412 |   -1.35 1710 |  FGCU
1726  Bryson Cokley             =  -0.09      325  |   +1.05  768 |   -1.15 2756 |   -4.48 2003 |  Elon
1727  Ethan Simmon              =  -0.10      241  |   -1.17 2738 |   +1.08  638 |   +4.64 1167 |  Stony Brook
1728  Wei Lin                   =  -0.10      214  |   -0.24 1949 |   +0.14 1509 |   +3.40 1292 |  Oregon
1729  Bryce Quinet              =  -0.10      436  |   +0.37 1343 |   -0.47 2136 |   -1.62 1738 |  Evansville
1730  Peyton Smith              =  -0.10      284  |   -0.32 2021 |   +0.22 1424 |   +0.01 1577 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Jayden Williams           =  -0.10      135  |   +0.22 1483 |   -0.32 1978 |  -19.79 3080 |  Jackson St.
1732  DANIEL.JAMES              =  -0.10      180  |   -0.66 2317 |   +0.56 1068 |   -4.67 2023 |  Central Conn. St.
1733  Krystian Lewis            =  -0.10      494  |   +0.43 1279 |   -0.53 2210 |   +1.15 1477 |  Tulane
1734  Kyle Waltz                =  -0.11      224  |   +0.01 1684 |   -0.13 1783 |   +3.68 1261 |  Miami (OH)
1735  Liam McChesney            =  -0.11      243  |   +0.62 1089 |   -0.73 2416 |   -3.46 1889 |  Manhattan
1736  Paul Jones III            =  -0.11      285  |   -0.55 2229 |   +0.43 1195 |   +4.47 1185 |  James Madison
1737  Colt Langdon              =  -0.11      154  |   +0.07 1621 |   -0.19 1848 |   +2.10 1409 |  Marshall
1738  Jordan Stiemke            =  -0.11      411  |   +0.41 1297 |   -0.53 2204 |   -3.78 1921 |  Jacksonville St.
1739  Samuel Nosakhare          =  -0.12      297  |   +0.15 1550 |   -0.26 1926 |  -13.06 2756 |  Gardner-Webb
1740  Myles Walker              =  -0.12      138  |   -0.49 2181 |   +0.38 1243 |   +3.45 1287 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Keyshawn Mitchell         =  -0.12      365  |   -0.33 2031 |   +0.22 1433 |   -2.32 1798 |  Iona
1742  Ryan Kalambay             =  -0.12      168  |   -1.52 2937 |   +1.40  424 |   +5.20 1123 |  St. Bonaventure
1743  A'lahn Sumler             =  -0.12      374  |   +0.27 1434 |   -0.39 2048 |  +10.05  701 |  Pittsburgh
1744  Kylan Howze               =  -0.12      264  |   -0.43 2124 |   +0.31 1342 |   +4.32 1202 |  Old Dominion
1745  Keshawn Fisher            =  -0.12      389  |   +1.87  335 |   -1.99 3139 |   -8.73 2419 |  Winthrop
1746  Sammie Yeanay             =  -0.13      295  |   -0.40 2104 |   +0.28 1379 |   +7.41  903 |  California
1747  Angelo Ciaravino          =  -0.13      386  |   +0.34 1371 |   -0.47 2132 |   -0.82 1653 |  Northwestern
1748  Isaiah Watts              =  -0.13      290  |   +0.06 1632 |   -0.19 1851 |   -7.28 2278 |  UTSA
1749  Sash Gavalyugov           =  -0.13      229  |   +0.50 1213 |   -0.63 2307 |   +4.27 1208 |  Santa Clara
1750  Eren Banks                =  -0.13      196  |   +0.44 1260 |   -0.57 2249 |   -1.64 1742 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  JR Jacobs                 =  -0.13      395  |   -0.41 2114 |   +0.28 1372 |  -10.53 2582 |  FDU
1752  Treyvon Maddox            =  -0.13      161  |   -0.29 1998 |   +0.16 1492 |   +4.82 1155 |  UNCW
1753  Thomas Batties II         =  -0.13      354  |   -0.85 2480 |   +0.72  915 |   -6.90 2239 |  Harvard
1754  Jaidyn Coon               =  -0.13      131  |   -0.24 1953 |   +0.11 1542 |  +12.50  531 |  Iowa
1755  Gasper Skorjanc           =  -0.13      247  |   -1.84 3069 |   +1.71  260 |   -8.87 2430 |  East Texas A&M
1756  Kamari Jones              =  -0.13      163  |   -0.34 2040 |   +0.21 1440 |  -14.04 2816 |  LIU
1757  Semetri (TT) Carr         =  -0.13      286  |   +0.04 1663 |   -0.17 1833 |   +6.78  965 |  California
1758  Victor Valdes             =  -0.13      349  |   -0.27 1974 |   +0.13 1516 |   +0.22 1559 |  Georgia Tech
1759  Alexander Leeth           =  -0.14      189  |   -0.51 2200 |   +0.37 1247 |   +0.31 1553 |  Rice
1760  Danny Carbuccia           =  -0.14      353  |   -1.28 2805 |   +1.14  586 |   +0.51 1535 |  Massachusetts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Spencer Ahrens            =  -0.14      445  |   +1.34  577 |   -1.49 2951 |   +5.70 1069 |  Boise St.
1762  Colby Duggan              =  -0.14      268  |   -0.73 2372 |   +0.58 1047 |   +8.95  782 |  Boston College
1763  Trevor Polite             =  -0.14      147  |   +1.59  453 |   -1.73 3065 |   -2.20 1785 |  NIU
1764  Kenyon DeMuynck           =  -0.15      264  |   +0.27 1429 |   -0.42 2081 |  -10.27 2554 |  Idaho St.
1765  TJ Crumble                =  -0.15      177  |   -1.36 2860 |   +1.22  526 |   +1.89 1423 |  North Texas
1766  Chris Uwayo Jr            =  -0.15      190  |   -0.98 2593 |   +0.83  811 |   -2.53 1812 |  UTRGV
1767  Vernon Collins Jr.        =  -0.15      144  |   -1.21 2767 |   +1.06  651 |   -6.96 2245 |  UNC Greensboro
1768  Aaron Ekwere              =  -0.15      399  |   -0.56 2236 |   +0.40 1224 |   -9.30 2467 |  The Citadel
1769  Nehemiah Turner           =  -0.16      183  |   -0.27 1976 |   +0.11 1543 |   -9.36 2476 |  Jacksonville
1770  Sawyer Dotson             =  -0.16      199  |   +0.33 1378 |   -0.48 2150 |   -7.50 2291 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  LoLo Rudolph              =  -0.16      137  |   +0.21 1492 |   -0.37 2017 |   -8.00 2347 |  Montana
1772  Jackson Holcombe          =  -0.16      388  |   -0.27 1988 |   +0.12 1535 |   +1.48 1450 |  Utah
1773  Sean Jones                =  -0.16      443  |   +0.22 1484 |   -0.38 2038 |   -3.50 1894 |  Toledo
1774  Amir Lindsey              =  -0.16      351  |   -0.24 1948 |   +0.08 1575 |   +5.91 1049 |  Fordham
1775  Pape N'Diaye              =  -0.16      134  |   -0.99 2596 |   +0.82  818 |   -2.40 1804 |  Kansas St.
1776  Ethan Potter              =  -0.16      392  |   +0.28 1422 |   -0.44 2110 |   -8.00 2348 |  Utah Tech
1777  David Thomas              =  -0.17      443  |   +0.79  951 |   -0.95 2607 |   +1.15 1476 |  Georgia St.
1778  Dellquan Warren           =  -0.17      301  |   +0.12 1577 |   -0.28 1944 |   +4.58 1174 |  McNeese
1779  Jaylen Curry              =  -0.17      319  |   -0.15 1844 |   -0.02 1676 |   +6.90  950 |  Virginia Tech
1780  Declan Wucherpfennig      =  -0.17      357  |   -1.67 3007 |   +1.50  369 |   +2.44 1381 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Justin Bolis              =  -0.17      291  |   +0.29 1412 |   -0.46 2130 |   -8.60 2400 |  Omaha
1782  Charlie Dimmock           =  -0.17      118  |   -0.08 1773 |   -0.09 1744 |   -5.99 2151 |  Denver
1783  Lincoln Goodwin           =  -0.18      377  |   +1.61  437 |   -1.79 3083 |   +3.40 1293 |  Kansas City
1784  Dimitrije Pavlovic        =  -0.18      115  |   -0.32 2018 |   +0.14 1513 |   -5.22 2084 |  Bradley
1785  Eoin Dillon               =  -0.18      260  |   -1.30 2822 |   +1.12  607 |   -1.67 1749 |  Belmont
1786  Cal Liston                =  -0.18      121  |   +0.14 1559 |   -0.32 1980 |   -2.53 1813 |  VMI
1787  Filip Borovicanin         =  -0.19      403  |   -0.79 2425 |   +0.60 1027 |   +5.36 1105 |  Xavier
1788  Amar Amkou                =  -0.19      245  |   -0.99 2597 |   +0.79  846 |   -0.01 1582 |  North Texas
1789  MJ Russell                =  -0.20      281  |   +0.06 1638 |   -0.25 1912 |   +0.05 1575 |  SFA
1790  Ryder Bradley             =  -0.20      384  |   +0.65 1062 |   -0.85 2522 |  -14.15 2826 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Mohamed Sankhe            =  -0.20      181  |   -0.95 2572 |   +0.75  889 |   -6.18 2166 |  Washington St.
1792  Lucas Toukam              =  -0.20      331  |   -0.13 1825 |   -0.08 1728 |   -9.78 2514 |  Northern Ariz.
1793  Josh Townley-Thomas       =  -0.20      221  |   +0.21 1490 |   -0.41 2075 |   -3.10 1863 |  South Dakota
1794  TJ Power                  =  -0.20      465  |   -0.21 1920 |   +0.00 1654 |   -0.24 1605 |  Penn
1795  Delang Muon               =  -0.20      277  |   -0.23 1943 |   +0.03 1624 |   +4.70 1163 |  Arkansas St.
1796  Daylon Dickerson          =  -0.21      306  |   -0.45 2141 |   +0.24 1413 |   -3.84 1929 |  West Florida
1797  Youssouf Traore           =  -0.21      205  |   +1.00  802 |   -1.21 2800 |   +4.93 1145 |  UTEP
1798  Sami Pissis               =  -0.21      259  |   +0.55 1156 |   -0.77 2443 |   -6.39 2188 |  Alabama A&M
1799  Mynor Strong              =  -0.21      446  |   -0.07 1752 |   -0.14 1802 |   -3.33 1878 |  Toledo
1800  Isaac Dye                 =  -0.21      328  |   +0.90  869 |   -1.11 2729 |   -2.82 1832 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Chace Watley              =  -0.21      409  |   +0.50 1203 |   -0.72 2400 |   -5.41 2101 |  Wofford
1802  Collin O'Connor           =  -0.21      123  |   -0.08 1761 |   -0.14 1796 |   +1.70 1438 |  Stony Brook
1803  Cam'Ron Fletcher          =  -0.22      272  |   -0.35 2050 |   +0.13 1518 |  +10.99  625 |  High Point
1804  Luke Gray                 =  -0.22      304  |   -0.03 1703 |   -0.19 1852 |   -6.05 2157 |  Oral Roberts
1805  Makuei Riek               =  -0.22      344  |   -0.81 2436 |   +0.59 1039 |   -0.90 1660 |  Evansville
1806  KC Ibekwe                 =  -0.22      225  |   -1.20 2763 |   +0.99  690 |   -3.91 1940 |  Portland St.
1807  Stefanos Spartalis        =  -0.22      458  |   -0.79 2419 |   +0.57 1060 |   -8.56 2394 |  Monmouth
1808  Aeneas Alexander          =  -0.22      284  |   -0.51 2205 |   +0.29 1356 |   +1.05 1487 |  North Texas
1809  Ethan Lin                 =  -0.22      223  |   +1.08  750 |   -1.30 2851 |   -0.56 1636 |  Penn
1810  Alessio Calamita          =  -0.22      213  |   +0.05 1653 |   -0.27 1930 |   -6.04 2156 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Jalen Haynes              =  -0.22      198  |   +0.43 1282 |   -0.65 2334 |   +4.73 1158 |  Dayton
1812  Tai Turnage               =  -0.23      278  |   +0.36 1353 |   -0.58 2263 |   -7.56 2299 |  Quinnipiac
1813  Ronnie Harrison           =  -0.23      345  |   -0.12 1818 |   -0.11 1760 |   -4.58 2013 |  Washington St.
1814  Jefferson McLamb          =  -0.23      236  |   -0.50 2185 |   +0.27 1389 |   -4.42 1997 |  Charleston So.
1815  Brycen Blaine             =  -0.23      413  |   -0.92 2548 |   +0.69  937 |   -1.53 1729 |  East Carolina
1816  DJ Sandi                  =  -0.23      159  |   -0.91 2537 |   +0.68  956 |   -3.01 1852 |  American
1817  Jacob Beccles             =  -0.23      283  |   -1.15 2721 |   +0.91  752 |   -1.26 1705 |  Cornell
1818  Lucas Lueth               =  -0.23      378  |   +0.25 1447 |   -0.49 2155 |   -0.17 1596 |  Penn
1819  Daniel Rouzan             =  -0.24      138  |   +0.67 1047 |   -0.90 2565 |  -14.10 2820 |  Bethune-Cookman
1820  Spence Wewe               =  -0.24      138  |   -0.08 1771 |   -0.15 1814 |  -10.24 2552 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Myles Mayfield            =  -0.24      387  |   -0.25 1954 |   +0.01 1648 |   -7.54 2294 |  UNC Asheville
1822  Ethan Croley              =  -0.24      314  |   +0.65 1065 |   -0.89 2552 |   -4.07 1959 |  Jacksonville St.
1823  Landon Williams           =  -0.24      266  |   +0.04 1655 |   -0.28 1945 |   -2.04 1770 |  Dartmouth
1824  Cam Thrower               =  -0.24      198  |   -0.17 1870 |   -0.08 1737 |   -4.73 2029 |  Elon
1825  Markus Maxwell-Grimes     =  -0.25      117  |   +0.42 1290 |   -0.66 2350 |  -10.65 2598 |  Mercyhurst
1826  Nate Malosa               =  -0.25      303  |   -1.52 2938 |   +1.27  497 |  -12.99 2748 |  Milwaukee
1827  Bowyn Beatty              =  -0.25      145  |   +0.80  940 |   -1.05 2682 |   -7.90 2336 |  La Salle
1828  Jalen Lyn                 =  -0.25      296  |   +1.01  798 |   -1.26 2827 |   -5.83 2144 |  Little Rock
1829  Marvin McGhee IV          =  -0.25      220  |   +0.39 1325 |   -0.64 2318 |   +7.11  937 |  UC Santa Barbara
1830  Tyler Lundblade           =  -0.25      240  |   -0.75 2392 |   +0.50 1116 |   +7.33  914 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Kedrick Curtis            =  -0.25      386  |   +1.00  806 |   -1.25 2822 |   -5.84 2145 |  Sacred Heart
1832  Yoda Oke                  =  -0.26      305  |   +1.15  695 |   -1.41 2911 |   -4.32 1984 |  Sam Houston
1833  Caleb Zhu                 =  -0.26      149  |   -0.69 2345 |   +0.44 1193 |   -5.22 2083 |  Elon
1834  Douglas Langford          =  -0.26      231  |   -0.12 1816 |   -0.14 1801 |   +4.29 1204 |  Columbia
1835  Nehemiah Lawrence         =  -0.26      107  |   -0.91 2539 |   +0.65  976 |  -12.75 2727 |  Hampton
1836  Hassan Washington         =  -0.26      198  |   -0.45 2143 |   +0.18 1460 |   -4.80 2033 |  Grambling
1837  Jeremiah Jenkins          =  -0.27      410  |   -0.39 2083 |   +0.12 1530 |   +0.08 1571 |  Brown
1838  Samuel Mbingazo           =  -0.27      133  |   -0.08 1766 |   -0.19 1849 |  -12.75 2728 |  Jacksonville
1839  Dalton Scantlebury        =  -0.27      159  |   -0.25 1960 |   -0.02 1670 |   -1.06 1677 |  Penn
1840  Chiante Tramble           =  -0.27      160  |   +0.76  970 |   -1.03 2672 |   -7.14 2261 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Chase Cormier             =  -0.27      260  |   -0.48 2171 |   +0.21 1437 |   -9.42 2481 |  The Citadel
1842  Trevor Manhertz           =  -0.27      162  |   +0.52 1188 |   -0.79 2468 |  +12.92  499 |  Indiana
1843  Noah Treadwell            =  -0.27      304  |   -0.86 2485 |   +0.59 1045 |   -8.82 2423 |  South Carolina St.
1844  Tianhao (Howie) Wu        =  -0.27      159  |   -0.71 2362 |   +0.44 1181 |  -21.88 3129 |  Mississippi Val.
1845  Donovan Oday              =  -0.28      344  |   +0.89  872 |   -1.17 2767 |   -4.25 1974 |  Troy
1846  Assane Diop               =  -0.28      388  |   +0.59 1123 |   -0.87 2536 |   +2.40 1384 |  Kansas City
1847  Michelangelo Oberti       =  -0.28      309  |   +1.25  623 |   -1.53 2976 |   +2.62 1363 |  Boston U.
1848  Mathieu Grujicic          =  -0.28      364  |   +0.05 1642 |   -0.34 1988 |   -6.75 2223 |  Radford
1849  Alessandro Perotti        =  -0.29      208  |   -0.78 2417 |   +0.49 1127 |   -8.67 2414 |  USC Upstate
1850  KaiMani Murdock           =  -0.29      201  |   -1.60 2975 |   +1.32  471 |   -7.13 2260 |  Lafayette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Drew Fuquay               =  -0.29      200  |   -1.38 2874 |   +1.09  630 |   -5.61 2124 |  Coastal Carolina
1852  Dean Shepherd             =  -0.29      156  |   -0.31 2013 |   +0.02 1635 |   -2.81 1830 |  Delaware St.
1853  De'Vion Lavergne          =  -0.29      315  |   -0.62 2281 |   +0.32 1318 |   -6.87 2237 |  Louisiana
1854  Ogbe Uagboe               =  -0.30      197  |   -0.72 2367 |   +0.42 1207 |  -11.08 2632 |  Cleveland St.
1855  Kaleb Popotte             =  -0.30      158  |   -0.85 2470 |   +0.55 1075 |  -15.17 2892 |  Chicago St.
1856  Chad Moodie               =  -0.30      306  |   -0.74 2378 |   +0.44 1189 |   -1.56 1732 |  App State
1857  DJ Dudley                 =  -0.30      283  |   -1.15 2724 |   +0.85  797 |   -7.08 2252 |  New Mexico St.
1858  Alon Michaeli             =  -0.30      155  |   -0.85 2478 |   +0.55 1073 |   +3.55 1274 |  Saint Louis
1859  Khani Rooths              =  -0.30      284  |   -0.93 2558 |   +0.63 1007 |   +5.51 1090 |  Oklahoma
1860  Grant Stubblefield        =  -0.30      301  |   -0.67 2322 |   +0.36 1262 |   -8.22 2362 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  RJ Smith                  =  -0.31      254  |   -1.67 3008 |   +1.37  442 |   +7.56  890 |  UC Santa Barbara
1862  Clayton Jewell            =  -0.31      117  |   -0.39 2091 |   +0.08 1571 |   -6.60 2209 |  Southeast Mo. St.
1863  Marcus Adams Jr.          =  -0.31      153  |   -1.66 3003 |   +1.35  449 |   -0.20 1601 |  Hawaii
1864  Marcis Ponder             =  -0.31      295  |   -0.27 1985 |   -0.04 1693 |   +7.02  943 |  Florida St.
1865  Timo George               =  -0.31      277  |   -0.35 2055 |   +0.04 1615 |   -5.67 2131 |  Portland
1866  RChaun King               =  -0.32      207  |   +0.76  973 |   -1.08 2710 |  -19.56 3071 |  Southern U.
1867  Izaiah Pasha              =  -0.32      246  |   -0.30 2006 |   -0.02 1666 |   +4.05 1236 |  Duquesne
1868  Khalon Hudson             =  -0.32      153  |   -0.13 1829 |   -0.19 1854 |   -7.71 2313 |  Presbyterian
1869  Samuel Obenjo             =  -0.32      287  |   -0.42 2121 |   +0.10 1556 |  -10.92 2621 |  Robert Morris
1870  DeMarco Johnson           =  -0.33      113  |   -0.37 2069 |   +0.04 1614 |   +2.22 1394 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Carter Evanson            =  -0.33      338  |   +0.01 1685 |   -0.34 1992 |   -4.88 2046 |  North Dakota
1872  Chase DeGraffenried       =  -0.33      257  |   -0.49 2178 |   +0.16 1489 |   -8.93 2434 |  Southern Utah
1873  Ilia Ermakov              =  -0.33      387  |   +0.19 1507 |   -0.52 2197 |   +6.76  966 |  St. Bonaventure
1874  Noah Mendy                =  -0.33      295  |   -0.17 1874 |   -0.16 1826 |   +1.52 1448 |  FIU
1875  Kayden Allen              =  -0.33      172  |   +0.06 1631 |   -0.40 2053 |   -0.55 1633 |  Georgia Tech
1876  Demetrius Lilley          =  -0.33      311  |   +0.05 1652 |   -0.38 2040 |   -2.79 1829 |  Binghamton
1877  Kingston McKoy            =  -0.33      345  |   -0.93 2549 |   +0.59 1036 |   -1.98 1765 |  Colgate
1878  Jaden Winston             =  -0.34      201  |   -0.42 2117 |   +0.08 1576 |   +3.55 1275 |  Pacific
1879  Derek Goodman             =  -0.34      399  |   +0.57 1140 |   -0.90 2570 |   -8.23 2363 |  Mercer
1880  Christian Gibson          =  -0.34      383  |   +1.73  391 |   -2.07 3157 |   -7.80 2325 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Roberts Blums             =  -0.34      188  |   +0.04 1654 |   -0.38 2042 |   -0.95 1665 |  Penn St.
1882  Bryce Cofield             =  -0.34      352  |   -0.70 2351 |   +0.36 1270 |   -0.32 1613 |  CSU Bakersfield
1883  Peteris Pinnis            =  -0.34      156  |   +0.43 1274 |   -0.77 2450 |   +9.06  774 |  Oregon St.
1884  Felipe Minzer             =  -0.34      319  |   -1.44 2902 |   +1.10  623 |   -7.91 2338 |  Austin Peay
1885  Bassala Bagayoko          =  -0.34      108  |   -0.51 2195 |   +0.17 1486 |  +13.35  480 |  Texas Tech
1886  Aaron Rowe                =  -0.34      108  |   +0.31 1400 |   -0.65 2333 |   +2.60 1366 |  Missouri
1887  Kareem Thomas             =  -0.34      133  |   -1.68 3009 |   +1.33  462 |   +7.24  922 |  Seton Hall
1888  Brock Felder              =  -0.35      120  |   +1.17  681 |   -1.52 2966 |  -11.56 2655 |  Weber St.
1889  Rodrigo Farias            =  -0.35      128  |   -0.23 1937 |   -0.12 1776 |   -6.92 2242 |  West Florida
1890  Kelvin Amoako             =  -0.35      266  |   -0.08 1769 |   -0.26 1925 |   -6.12 2162 |  Youngstown St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Tanner Hayhurst           =  -0.35      285  |   -1.14 2713 |   +0.79  853 |   +0.84 1503 |  Western Mich.
1892  Evan Ramsey               =  -0.36      233  |   -0.08 1774 |   -0.27 1933 |   -5.33 2097 |  Wofford
1893  Patrick Tivnan Jr.        =  -0.36      188  |   +0.02 1677 |   -0.38 2041 |   +2.00 1415 |  Dartmouth
1894  Seth Joba                 =  -0.36      262  |   +1.28  610 |   -1.63 3028 |   -2.56 1814 |  Idaho
1895  Dan Mukuna                =  -0.36      305  |   -0.13 1824 |   -0.23 1896 |   -6.83 2233 |  A&M-Corpus Christi
1896  Rickey Bradley            =  -0.36      343  |   -0.35 2046 |   -0.01 1663 |   -2.73 1823 |  VMI
1897  Zach Howell               =  -0.36      312  |   +0.60 1110 |   -0.96 2618 |   -0.40 1620 |  Bowling Green
1898  Hayden Wood               =  -0.36      302  |   +0.48 1227 |   -0.84 2520 |  -10.37 2566 |  Jacksonville
1899  Victor Payne              =  -0.36      207  |   +0.09 1600 |   -0.45 2120 |   -6.82 2232 |  Central Conn. St.
1900  Landon Clark              =  -0.36      319  |   +0.18 1518 |   -0.55 2224 |   -2.11 1775 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Cheick Sylla              =  -0.37      111  |   -0.25 1959 |   -0.12 1767 |   -2.89 1843 |  Massachusetts
1902  Almar Atlason             =  -0.37      307  |   +0.69 1026 |   -1.05 2689 |   +3.72 1255 |  Miami (OH)
1903  Filip Brankovic           =  -0.37      149  |   -0.81 2437 |   +0.44 1183 |   +8.60  808 |  High Point
1904  Colton Watson             =  -0.37      128  |   -1.14 2716 |   +0.77  867 |   -6.92 2243 |  Lehigh
1905  Greg Jones                =  -0.37      240  |   +0.51 1194 |   -0.88 2550 |   -2.74 1824 |  American
1906  Lucas Sekasi              =  -0.37      425  |   -0.48 2169 |   +0.10 1552 |   -7.89 2334 |  Quinnipiac
1907  Amari McCottry            =  -0.37      374  |   -0.86 2492 |   +0.49 1132 |   +5.34 1107 |  Saint Louis
1908  Dontae Russo-Nance        =  -0.38      229  |   -1.07 2659 |   +0.69  941 |   +5.31 1111 |  Pepperdine
1909  Anderson Diaz             =  -0.38      210  |   -0.40 2099 |   +0.03 1627 |   +0.59 1530 |  Alabama
1910  Sherman Weatherspoon IV   =  -0.38      152  |   -1.22 2773 |   +0.84  805 |   -0.26 1608 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Eric Acker                =  -0.38      445  |   -0.37 2067 |   -0.01 1664 |   -4.42 1998 |  Northern Ky.
1912  CJ Geathers               =  -0.38      204  |   +1.64  425 |   -2.02 3146 |   +4.14 1224 |  Arkansas St.
1913  Jackson Kiss              =  -0.38      188  |   -0.87 2500 |   +0.49 1130 |   -2.32 1799 |  UNLV
1914  Seven Spurlock            =  -0.38      161  |   +0.34 1372 |   -0.72 2404 |   -0.62 1639 |  Oregon
1915  B.B. Knight               =  -0.38      138  |   -1.24 2780 |   +0.86  791 |   -5.78 2139 |  UTRGV
1916  Carson Johnson            =  -0.38      490  |   +0.11 1579 |   -0.49 2162 |   -4.45 2000 |  Denver
1917  Abdou Toure               =  -0.38      180  |   +0.14 1561 |   -0.52 2189 |  +10.79  636 |  Arkansas
1918  Ali Assran                =  -0.38      186  |   -0.56 2237 |   +0.17 1473 |   -8.05 2351 |  Cal Poly
1919  Krisnan-Cole Ioane        =  -0.38      271  |   -0.59 2265 |   +0.21 1438 |  -13.85 2800 |  UIW
1920  Gabe Cupps                =  -0.39      299  |   -0.08 1772 |   -0.30 1964 |   +2.12 1404 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Alex Doyle                =  -0.39      295  |   +1.06  764 |   -1.45 2934 |  -11.28 2642 |  Stetson
1922  Amire Robinson            =  -0.39      106  |   -0.21 1923 |   -0.18 1839 |   -8.61 2405 |  Oral Roberts
1923  Cauã Pacheco              =  -0.39      304  |   -0.16 1862 |   -0.23 1895 |   -3.98 1944 |  Troy
1924  Hassan Koureissi          =  -0.39      222  |   -1.18 2748 |   +0.79  847 |   +3.08 1325 |  Fordham
1925  Josh Omojafo              =  -0.39      321  |   +0.92  848 |   -1.31 2860 |   +3.50 1280 |  South Fla.
1926  Jaxon Richardson          =  -0.39      176  |   +0.25 1453 |   -0.64 2319 |   +0.24 1558 |  Alabama
1927  Lee Dort                  =  -0.39      164  |   -0.66 2313 |   +0.27 1395 |   +3.36 1298 |  California
1928  Dezdrick Lindsay          =  -0.39      191  |   +0.74  986 |   -1.13 2746 |   -2.16 1782 |  Kansas St.
1929  Ryan Lafferty             =  -0.39      181  |   -1.31 2831 |   +0.92  745 |   -2.82 1833 |  Idaho
1930  Brannon Martinsen         =  -0.39      138  |   -1.34 2844 |   +0.95  721 |   +1.10 1483 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Steele Venters            =  -0.39      300  |   +0.86  893 |   -1.25 2825 |   +2.69 1354 |  Washington
1932  Jaylen Washington         =  -0.39      310  |   -0.83 2458 |   +0.44 1190 |   +1.17 1474 |  Western Mich.
1933  Owen Kelly                =  -0.39      344  |   -0.28 1991 |   -0.11 1765 |   -5.49 2106 |  Lafayette
1934  Amael L'Etang             =  -0.40      354  |   -0.98 2595 |   +0.59 1043 |   +3.79 1253 |  Dayton
1935  Christian Green           =  -0.40      244  |   -0.89 2522 |   +0.50 1124 |   -1.01 1673 |  SFA
1936  Aaron Gutman              =  -0.40      293  |   -0.58 2261 |   +0.18 1464 |   -3.09 1861 |  Evansville
1937  Hamoudy Mashhour          =  -0.40      192  |   +0.41 1304 |   -0.81 2484 |  -15.56 2907 |  Oakland
1938  Austin Goode              =  -0.41      252  |   -0.07 1754 |   -0.34 1990 |   -8.50 2387 |  Cal Poly
1939  Tyler McKinley            =  -0.41      171  |   -0.50 2190 |   +0.09 1564 |   +3.85 1250 |  Charlotte
1940  Hudson Franz              =  -0.41      397  |   -0.58 2259 |   +0.17 1482 |   -7.16 2266 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  David Bolden              =  -0.41      481  |   -0.91 2538 |   +0.50 1125 |   -9.72 2509 |  NJIT
1942  Ben Tweedy                =  -0.42      259  |   -0.07 1756 |   -0.34 1996 |   -4.37 1990 |  Manhattan
1943  Trey Beamer               =  -0.42      398  |   -0.34 2037 |   -0.08 1735 |   +0.70 1517 |  FIU
1944  Abdoulaye Fall            =  -0.42      186  |   -1.36 2855 |   +0.94  724 |   -7.28 2277 |  UAlbany
1945  Kota Suttle Jr.           =  -0.42      128  |   -0.43 2131 |   +0.02 1641 |   -4.35 1989 |  UNLV
1946  Sebastian Akins           =  -0.42      233  |   -0.46 2151 |   +0.04 1617 |   -4.47 2002 |  Washington St.
1947  Turk Brown                =  -0.42      325  |   +0.67 1037 |   -1.10 2720 |   -0.42 1623 |  FGCU
1948  Jaden Johnson             =  -0.42      304  |   +1.08  747 |   -1.50 2961 |   -5.70 2134 |  La Salle
1949  Japhet Moupadele          =  -0.42      212  |   -0.69 2343 |   +0.27 1394 |   -6.67 2218 |  Youngstown St.
1950  Sam Walters               =  -0.43      223  |   +0.22 1475 |   -0.66 2341 |   -4.97 2054 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Marshal Destremau         =  -0.44      118  |   -0.72 2369 |   +0.28 1371 |  -11.82 2673 |  West Ga.
1952  Dylan Sanders             =  -0.44      258  |   +0.04 1657 |   -0.48 2145 |  -11.62 2659 |  Southern Utah
1953  Chris Komin               =  -0.44      387  |   +0.84  907 |   -1.28 2841 |   -9.48 2487 |  Northern Ariz.
1954  Ousmane Ndour             =  -0.44      229  |   -0.27 1982 |   -0.17 1831 |   -0.98 1667 |  North Texas
1955  Jayden Cooper             =  -0.44      274  |   -0.87 2499 |   +0.43 1199 |   -0.85 1655 |  ETSU
1956  BJ Brown                  =  -0.44      105  |   -0.20 1907 |   -0.25 1905 |   -5.43 2103 |  Drexel
1957  Carson Vis                =  -0.44      399  |   -0.15 1853 |   -0.29 1952 |   -6.14 2163 |  UNI
1958  KC Ugwuakazi              =  -0.45      282  |   -1.30 2821 |   +0.85  793 |  -10.35 2564 |  Robert Morris
1959  Trey Patterson            =  -0.45      237  |   -0.07 1749 |   -0.38 2032 |   -6.91 2240 |  Saint Peter's
1960  Isaiah Wilks              =  -0.45      205  |   -0.51 2194 |   +0.06 1593 |   -9.76 2513 |  Louisiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  RJ Nance                  =  -0.45      285  |   -0.84 2467 |   +0.40 1229 |   -4.50 2008 |  Portland
1962  Trey Campbell             =  -0.45      490  |   -0.12 1823 |   -0.32 1982 |   +0.97 1492 |  Utah
1963  Akir Souare               =  -0.45      145  |   -0.50 2183 |   +0.04 1612 |   +6.40  997 |  Pittsburgh
1964  Quincy Wadley             =  -0.45      134  |   +1.12  716 |   -1.57 2994 |   +4.49 1184 |  Oklahoma
1965  Baboucarr Njie            =  -0.45      179  |   +0.16 1540 |   -0.61 2297 |   -0.47 1627 |  Temple
1966  Joshua Osayanrhion        =  -0.45      185  |   -0.34 2042 |   -0.11 1762 |   -4.82 2036 |  Queens (NC)
1967  Mikhail Dulkay            =  -0.45      229  |   -1.64 2993 |   +1.18  556 |   -7.41 2285 |  Louisiana
1968  Dillon Tingler            =  -0.45      229  |   -0.69 2344 |   +0.23 1414 |   -4.68 2025 |  Drexel
1969  Rylan Parsley             =  -0.46      145  |   -0.54 2224 |   +0.09 1568 |   -4.12 1966 |  Fresno St.
1970  Trey Miller               =  -0.46      262  |   -0.75 2391 |   +0.30 1350 |  -15.52 2906 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  EJ Walker                 =  -0.46      256  |   +0.01 1682 |   -0.47 2138 |   +1.25 1467 |  Western Ky.
1972  Alex Constanza            =  -0.46      213  |   +0.64 1073 |   -1.10 2722 |   +3.14 1321 |  Pepperdine
1973  Melian Martinez           =  -0.46      165  |   -0.48 2174 |   +0.02 1633 |  -14.98 2883 |  Bethune-Cookman
1974  Emanuel Richards          =  -0.46      266  |   -0.94 2569 |   +0.48 1143 |   -0.01 1581 |  Eastern Mich.
1975  Mason Nicholson           =  -0.46      173  |   -0.10 1801 |   -0.36 2009 |   -1.54 1730 |  Georgia St.
1976  Max Iversen               =  -0.46      450  |   +1.21  648 |   -1.67 3048 |   -6.21 2172 |  North Dakota St.
1977  Jamar Livingston          =  -0.46      136  |   -1.47 2914 |   +1.01  676 |   -6.79 2227 |  Youngstown St.
1978  Jake Holmes               =  -0.47      214  |   +0.31 1398 |   -0.77 2448 |   -6.90 2238 |  UC San Diego
1979  Colin Hardrick            =  -0.47      246  |   +0.73  994 |   -1.19 2788 |   -1.39 1714 |  NIU
1980  Victor Yimga Moukouri     =  -0.47      161  |   +0.19 1506 |   -0.66 2345 |   -4.69 2027 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Bryce Ruglass Dortch      =  -0.47      174  |   -0.80 2428 |   +0.33 1314 |   +6.30 1008 |  Notre Dame
1982  Andrej Shoshkikj          =  -0.47      238  |   +0.26 1438 |   -0.73 2417 |   +3.63 1265 |  South Fla.
1983  Arturo Dean               =  -0.47      341  |   -0.12 1813 |   -0.35 2007 |   +1.09 1485 |  UCF
1984  Jyi Dawkins               =  -0.47      171  |   -0.19 1894 |   -0.28 1943 |   -7.15 2265 |  Wofford
1985  Will Davies               =  -0.47      419  |   +1.33  583 |   -1.80 3088 |   -1.45 1718 |  Vermont
1986  Liam Koelsch              =  -0.47      161  |   +0.37 1337 |   -0.84 2518 |   -6.52 2203 |  Northeastern
1987  Gavin Lowe                =  -0.48      390  |   +0.05 1644 |   -0.53 2203 |  -12.37 2709 |  Weber St.
1988  Josh Jones                =  -0.48      252  |   -0.68 2341 |   +0.21 1439 |   -5.20 2080 |  North Dakota
1989  Jack Graham               =  -0.48      363  |   -1.02 2626 |   +0.54 1086 |   -6.62 2214 |  Marist
1990  Mert Kocagozoglu          =  -0.48      138  |   +0.53 1177 |   -1.02 2655 |   -9.50 2490 |  Bucknell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Simeon Wilcher            =  -0.48      177  |   -0.39 2093 |   -0.09 1746 |   +6.34 1001 |  Seton Hall
1992  Jaylin Craine             =  -0.49      144  |   -0.18 1889 |   -0.30 1961 |  -27.96 3217 |  Alcorn
1993  Nick Jefferson            =  -0.49      324  |   -0.09 1776 |   -0.40 2057 |   -6.97 2246 |  Hofstra
1994  Kellen Robinson           =  -0.49      209  |   -0.13 1831 |   -0.35 2005 |   -7.94 2341 |  Lindenwood
1995  Tiernan Stynes            =  -0.49      318  |   +1.09  737 |   -1.58 2999 |   +0.63 1526 |  Cal St. Fullerton
1996  Jackson Paveletzke        =  -0.49      375  |   +0.45 1253 |   -0.94 2594 |   +4.00 1239 |  Ohio
1997  MJ Williams               =  -0.49      390  |   +0.81  923 |   -1.31 2855 |   -1.63 1740 |  Longwood
1998  Bryson Wheatfall          =  -0.49      149  |   -0.96 2578 |   +0.46 1157 |   -9.66 2507 |  A&M-Corpus Christi
1999  Levi Ball                 =  -0.49      218  |   -0.63 2292 |   +0.14 1510 |   +3.33 1301 |  Kennesaw St.
2000  Noah Otshudi              =  -0.49      432  |   -0.71 2355 |   +0.21 1436 |   +2.50 1376 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Eli Greenberg             =  -0.49      268  |   -1.37 2865 |   +0.87  779 |   -9.83 2520 |  Stonehill
2002  Christian Henry           =  -0.50      261  |   -0.76 2400 |   +0.27 1390 |   -0.47 1626 |  Kent St.
2003  Mike White                =  -0.50      256  |   +0.44 1266 |   -0.93 2593 |  -15.29 2894 |  ULM
2004  Jordan Pickett            =  -0.50      360  |   -0.82 2445 |   +0.32 1324 |   -4.45 2001 |  SIUE
2005  Timeo Pons                =  -0.50      307  |   +0.73  991 |   -1.24 2816 |   -3.92 1941 |  Abilene Christian
2006  Tristan Thompson          =  -0.50      380  |   -1.05 2648 |   +0.54 1083 |   -5.10 2069 |  Coastal Carolina
2007  Jahvin Carter             =  -0.51      375  |   -0.35 2053 |   -0.16 1820 |   -2.28 1792 |  Middle Tenn.
2008  Chance Trujillo           =  -0.51      341  |   -1.34 2845 |   +0.83  812 |   +2.58 1368 |  Hawaii
2009  Clayton Mpiana            =  -0.51      200  |   +0.17 1536 |   -0.68 2371 |  -10.30 2557 |  Montana
2010  Deng Garang               =  -0.52      159  |   +0.46 1242 |   -0.98 2629 |   +0.63 1524 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Daemon Ely                =  -0.52      152  |   -0.40 2094 |   -0.12 1771 |   -7.89 2335 |  North Dakota
2012  Jared Taylor              =  -0.52      210  |   -1.95 3112 |   +1.44  401 |   -9.93 2532 |  Nicholls
2013  RJ Greer                  =  -0.52      183  |   +0.87  887 |   -1.39 2896 |   -2.83 1835 |  UNC Greensboro
2014  Bailey Nunn               =  -0.52      269  |   -0.53 2218 |   +0.01 1643 |   +0.07 1572 |  Cal St. Fullerton
2015  Duce Paschal              =  -0.52      231  |   -0.26 1968 |   -0.26 1922 |   -7.13 2258 |  Indiana St.
2016  Isaiah Rogers             =  -0.52      170  |   -0.03 1711 |   -0.49 2160 |   +4.18 1220 |  Stanford
2017  Damarion Vann-Kelly       =  -0.52      124  |   +0.35 1357 |   -0.87 2540 |   -1.40 1715 |  Pacific
2018  Dylan Godfrey             =  -0.52      295  |   +0.24 1460 |   -0.76 2440 |   -4.27 1977 |  Binghamton
2019  Pasha Goodarzi            =  -0.52      109  |   +0.03 1670 |   -0.55 2226 |   +5.08 1134 |  San Jose St.
2020  Adrian Shackleton         =  -0.53      207  |   -0.36 2061 |   -0.16 1828 |   -5.56 2118 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Alec Anigbata             =  -0.53      367  |   -1.37 2869 |   +0.84  802 |   +0.13 1568 |  Utah
2022  Tim Hall Jr.              =  -0.53      114  |   -0.92 2545 |   +0.39 1232 |   -9.40 2479 |  West Florida
2023  Cameron Jackson           =  -0.53      239  |   +0.18 1522 |   -0.71 2396 |   -7.06 2251 |  Radford
2024  Maf Ndiaye                =  -0.53      114  |   -0.75 2389 |   +0.22 1426 |   -6.42 2191 |  North Ala.
2025  Ali Diouf                 =  -0.53      114  |   +0.28 1421 |   -0.81 2487 |  -10.94 2623 |  Quinnipiac
2026  Ethan Sage                =  -0.53      235  |   -0.06 1742 |   -0.47 2140 |   -1.39 1713 |  Belmont
2027  Howie Keene               =  -0.53      231  |   -0.64 2297 |   +0.11 1546 |   -2.77 1827 |  Montana St.
2028  Isaac Taveras             =  -0.53      331  |   -1.66 3001 |   +1.12  599 |   -6.78 2226 |  Southern Miss.
2029  Osmar Garcia-Araujo       =  -0.53      145  |   -0.28 1992 |   -0.25 1913 |   +0.62 1527 |  Liberty
2030  Edward Onyia              =  -0.53      256  |   -1.02 2624 |   +0.48 1147 |   -7.78 2322 |  Marist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Jordan Gabriel            =  -0.54      278  |   -0.89 2513 |   +0.35 1285 |   -5.17 2078 |  Marist
2032  Tyler Rolison             =  -0.54      421  |   +0.57 1136 |   -1.11 2727 |  -10.56 2588 |  Southeastern La.
2033  Preston Vandermyde        =  -0.54      180  |   +0.46 1245 |   -1.00 2644 |  -11.77 2669 |  Utah Tech
2034  Andy Stefonowicz          =  -0.54      131  |   +0.18 1524 |   -0.72 2410 |   -9.24 2461 |  North Dakota St.
2035  John Squire               =  -0.54      331  |   -0.41 2116 |   -0.13 1790 |   -4.97 2056 |  New Hampshire
2036  Taj Walters               =  -0.55      233  |   +0.98  818 |   -1.53 2975 |   -8.05 2350 |  Little Rock
2037  Ethan Connery             =  -0.55      287  |   +0.61 1099 |   -1.16 2763 |   -4.93 2051 |  William & Mary
2038  Jake Davis                =  -0.55      198  |   -1.32 2833 |   +0.77  874 |   -7.83 2328 |  Cal Poly
2039  Gabriel Ferreira          =  -0.56      193  |   -0.82 2448 |   +0.27 1392 |   -9.95 2533 |  Radford
2040  JaVaughn Hannah           =  -0.56      352  |   +0.62 1091 |   -1.17 2774 |   +3.69 1259 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Juan Cranford, Jr.        =  -0.56      201  |   +0.44 1264 |   -0.99 2640 |   -3.53 1895 |  Bowling Green
2042  Roger Fabrega Urpina      =  -0.56      392  |   +0.68 1033 |   -1.24 2820 |   -1.51 1726 |  Fresno St.
2043  Sasha Savkov              =  -0.56      376  |   -0.40 2098 |   -0.16 1829 |   +0.74 1514 |  UT Martin
2044  Cade Kelderman            =  -0.57      448  |   +0.11 1582 |   -0.68 2366 |   -3.82 1925 |  South Dakota
2045  Carey Booth               =  -0.57      440  |   +0.51 1198 |   -1.08 2704 |   +0.10 1569 |  Colorado St.
2046  Jordan Ellerbee           =  -0.57      240  |   -0.58 2260 |   +0.01 1642 |   +3.16 1319 |  Butler
2047  Gavin Doty                =  -0.57      190  |   +0.22 1473 |   -0.79 2469 |  +12.19  555 |  Syracuse
2048  Malek Gomma               =  -0.57      149  |   -0.27 1983 |   -0.30 1959 |   -1.07 1681 |  Utah
2049  Ethan Griffin             =  -0.57      112  |   -0.89 2515 |   +0.32 1330 |  -23.94 3166 |  Alcorn
2050  Trent Sisley              =  -0.58      124  |   +0.20 1500 |   -0.77 2452 |  +11.27  605 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Andrew Alia               =  -0.58      356  |   +0.13 1572 |   -0.70 2390 |   -0.80 1652 |  Drake
2052  Josiah Dotzler            =  -0.58      312  |   +0.18 1521 |   -0.76 2438 |   -3.53 1896 |  South Dakota
2053  Austin Williford          =  -0.58      279  |   -1.10 2688 |   +0.52 1096 |   +7.33  913 |  Saint Joseph's
2054  Gavin Ripp                =  -0.58      382  |   -1.01 2619 |   +0.43 1200 |   +0.19 1562 |  Pacific
2055  Tomas Valentiny           =  -0.58      172  |   -1.30 2819 |   +0.72  917 |   +4.18 1219 |  Stony Brook
2056  Cole McCormick            =  -0.58      287  |   +1.02  787 |   -1.61 3018 |   -5.14 2073 |  Central Ark.
2057  Elijah Perkins            =  -0.58      188  |   -0.75 2385 |   +0.16 1487 |   -6.38 2185 |  Saint Peter's
2058  Carl Daughtery Jr.        =  -0.58      238  |   -0.37 2064 |   -0.22 1880 |   -1.48 1722 |  Kansas City
2059  Vuk Boskovic              =  -0.59      340  |   -2.19 3174 |   +1.60  307 |  -13.77 2794 |  Bethune-Cookman
2060  Noah Pagotto              =  -0.59      416  |   -0.67 2329 |   +0.08 1572 |   -3.83 1927 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Riley Massey              =  -0.59      406  |   +0.60 1112 |   -1.19 2789 |   -6.45 2196 |  North Dakota St.
2062  Bryce Ford                =  -0.59      120  |   +0.29 1417 |   -0.88 2542 |   +6.56  988 |  Arizona St.
2063  Zack Parks                =  -0.59      302  |   -0.71 2360 |   +0.12 1531 |   -6.00 2154 |  North Dakota
2064  Mike Williams III         =  -0.60      113  |   -1.20 2760 |   +0.60 1023 |   +2.12 1406 |  Tulsa
2065  Erik Taylor               =  -0.60      266  |   -0.22 1936 |   -0.37 2027 |   -6.61 2212 |  Presbyterian
2066  Pedro Santos              =  -0.60      262  |   -0.15 1848 |   -0.45 2114 |   -9.34 2474 |  UAlbany
2067  Aleksander Pachucki       =  -0.60      460  |   -0.37 2071 |   -0.23 1894 |  -10.60 2592 |  Bucknell
2068  Chase Konieczny           =  -0.61      430  |   +0.80  941 |   -1.40 2908 |   -1.01 1674 |  FGCU
2069  Willan Marie-Anais        =  -0.61      262  |   -0.41 2112 |   -0.19 1857 |   -3.46 1888 |  Abilene Christian
2070  Josh Akpovwa              =  -0.61      146  |   -1.19 2752 |   +0.58 1053 |  -20.51 3101 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  EESHER.SINGH.SARAI        =  -0.61      176  |   +0.45 1250 |   -1.07 2697 |  -13.51 2782 |  Winthrop
2072  James O'Donnell           =  -0.62      232  |   -0.75 2393 |   +0.14 1512 |   -4.32 1983 |  Portland
2073  Jaevian Alston            =  -0.62      137  |   +0.29 1411 |   -0.91 2574 |   -8.39 2376 |  Coastal Carolina
2074  Thomas Zorbas             =  -0.62      149  |   -0.41 2115 |   -0.20 1868 |   -9.51 2492 |  Oral Roberts
2075  Caleb Walker              =  -0.62      458  |   +0.43 1278 |   -1.05 2683 |   +0.81 1507 |  Air Force
2076  Bishop Boswell            =  -0.62      262  |   -0.70 2349 |   +0.07 1581 |   +0.63 1525 |  Maryland
2077  Jah Hatchett              =  -0.63      362  |   -0.91 2533 |   +0.28 1374 |   -0.77 1650 |  Fairfield
2078  Mikehi Williams           =  -0.63      252  |   +0.56 1146 |   -1.19 2787 |   -4.33 1987 |  Cornell
2079  Karmello Branch           =  -0.63      105  |   -0.21 1918 |   -0.42 2085 |  -15.95 2929 |  Bethune-Cookman
2080  Connor Sevilla            =  -0.63      268  |   -0.14 1842 |   -0.49 2158 |   +4.07 1232 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Shey Eberwein             =  -0.63      215  |   +0.27 1433 |   -0.90 2567 |  -10.33 2560 |  UTSA
2082  Kaden Cooper              =  -0.63      236  |   -0.38 2079 |   -0.25 1909 |   -2.40 1805 |  East Carolina
2083  Logan Woods               =  -0.63      418  |   +0.57 1139 |   -1.20 2794 |   -4.18 1969 |  Niagara
2084  Ilja Kurucs               =  -0.64      134  |   -0.20 1915 |   -0.43 2090 |   -3.82 1924 |  Georgia Tech
2085  Jarred Hall               =  -0.64      144  |   +0.44 1261 |   -1.08 2708 |   -3.22 1872 |  Middle Tenn.
2086  Todd Jones Jr.            =  -0.64      171  |   +0.13 1564 |   -0.78 2453 |   -8.49 2386 |  Louisiana
2087  Benjamin Thornbrue        =  -0.64      241  |   -0.61 2277 |   -0.04 1690 |   -5.32 2096 |  Bradley
2088  JJ Chaikovsky             =  -0.64      150  |   +0.21 1489 |   -0.86 2527 |   -7.61 2305 |  Long Beach St.
2089  Mason Blazer              =  -0.65      211  |   -0.12 1821 |   -0.52 2195 |   -0.23 1602 |  FIU
2090  Tristan Burth             =  -0.65      287  |   -0.99 2604 |   +0.35 1288 |  -11.86 2679 |  New Haven


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Kenyata Carbon            =  -0.65      212  |   +0.14 1558 |   -0.79 2465 |   -5.14 2072 |  Morehead St.
2092  Luke Susko                =  -0.65      234  |   -0.99 2601 |   +0.34 1295 |   +0.91 1497 |  Southern Ill.
2093  Noah Williams             =  -0.65      229  |   -1.29 2814 |   +0.64  987 |   -5.58 2121 |  Bradley
2094  Tyler Nelson              =  -0.65      314  |   +0.94  841 |   -1.58 3002 |   +5.17 1128 |  UNCW
2095  Jaden Schutt              =  -0.65      441  |   -0.78 2418 |   +0.13 1523 |   -0.20 1598 |  Kansas St.
2096  Chris Mubiru              =  -0.65      341  |   +0.89  875 |   -1.54 2982 |   -0.16 1595 |  Houston Christian
2097  Aaron Womack III          =  -0.66      309  |   -0.56 2241 |   -0.10 1750 |  -12.96 2746 |  Milwaukee
2098  Taj Glover                =  -0.66      164  |   +0.32 1385 |   -0.98 2627 |   -7.98 2343 |  Sacramento St.
2099  Filip Radaković           =  -0.66      157  |   -1.07 2662 |   +0.41 1214 |   -2.26 1790 |  Lamar University
2100  David Gomez               =  -0.66      120  |   -0.20 1913 |   -0.46 2121 |   +3.23 1313 |  Colorado


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Caden Diggs               =  -0.66      133  |   +0.24 1454 |   -0.90 2569 |   -7.76 2320 |  Troy
2102  Hudson Ward               =  -0.66      293  |   +0.83  911 |   -1.50 2959 |   -4.11 1965 |  Idaho
2103  Christian Nitu            =  -0.66      199  |   -0.68 2336 |   +0.02 1639 |   +1.78 1429 |  McNeese
2104  Max Alexander             =  -0.67      368  |   +0.65 1067 |   -1.31 2858 |   -0.65 1643 |  Houston Christian
2105  Peter Kramer              =  -0.67      152  |   +0.25 1451 |   -0.92 2582 |   -5.63 2128 |  Lehigh
2106  Viktor Alao               =  -0.67      121  |   -0.19 1902 |   -0.48 2147 |  -16.83 2975 |  N.C. Central
2107  Kenneth Francis Jr.       =  -0.67      145  |   +0.67 1043 |   -1.34 2870 |   -2.58 1817 |  Brown
2108  Marcus Overstreet         =  -0.67      111  |   -0.49 2177 |   -0.19 1845 |  -11.84 2676 |  Southern Miss.
2109  Matt Dann                 =  -0.68      157  |   -0.72 2366 |   +0.04 1616 |   -6.56 2207 |  Sam Houston
2110  Ivan Juric                =  -0.68      328  |   +0.49 1218 |   -1.17 2769 |   +0.68 1519 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Jeremiah Evans            =  -0.68      149  |   -1.17 2739 |   +0.49 1131 |   -9.61 2501 |  Louisiana
2112  Frederik Jellum           =  -0.68      114  |   +0.54 1170 |   -1.22 2809 |   -1.05 1676 |  Duquesne
2113  Deke Cooper Jr            =  -0.68      198  |   -0.09 1782 |   -0.59 2276 |   -1.80 1755 |  Army West Point
2114  Luke Flynn                =  -0.69      192  |   +0.13 1565 |   -0.82 2494 |  -10.65 2597 |  Wofford
2115  Andrew Nagy               =  -0.69      305  |   +0.68 1027 |   -1.38 2887 |   -7.69 2311 |  North Dakota St.
2116  Jayden Williams           =  -0.69      194  |   -0.57 2245 |   -0.13 1786 |   -5.09 2066 |  Ga. Southern
2117  Etienne Strothers         =  -0.69      285  |   -1.04 2645 |   +0.35 1287 |   -6.58 2208 |  Hampton
2118  DJ Shine                  =  -0.70      411  |   -0.58 2254 |   -0.12 1773 |   -5.54 2116 |  West Florida
2119  Bennett Basich            =  -0.70      207  |   -0.90 2528 |   +0.20 1444 |   -2.22 1787 |  NIU
2120  Isaiah Kerr               =  -0.70      129  |   +0.48 1222 |   -1.19 2783 |   -1.13 1690 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Ayomi Odetoyinbo          =  -0.70      124  |   -1.63 2987 |   +0.92  741 |   -6.62 2213 |  Colgate
2122  Gus Etchison              =  -0.70      317  |   +0.42 1288 |   -1.12 2738 |   -2.33 1800 |  IU Indy
2123  Kade Sebastian            =  -0.71      205  |   -0.11 1807 |   -0.59 2274 |   -4.33 1986 |  American
2124  Dom Aekins                =  -0.71      365  |   -0.15 1858 |   -0.55 2228 |   -6.55 2206 |  Youngstown St.
2125  Elliot Tulip              =  -0.71      138  |   +0.03 1671 |   -0.73 2418 |   -7.80 2324 |  Southern Miss.
2126  Zaxton King               =  -0.71      183  |   -1.80 3054 |   +1.08  631 |   +0.19 1561 |  Illinois St.
2127  Josiah LeGree             =  -0.71      178  |   -0.00 1693 |   -0.71 2394 |  -10.28 2555 |  UTSA
2128  Emondrek Erkins-Ford      =  -0.71      233  |   -0.60 2276 |   -0.11 1759 |   -0.77 1649 |  Western Ky.
2129  Julius Clark              =  -0.71      161  |   -1.48 2918 |   +0.77  876 |   -7.98 2345 |  North Ala.
2130  Felipe Quinones           =  -0.71      407  |   +1.21  652 |   -1.92 3121 |   -3.07 1860 |  Fla. Atlantic


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Naceiar Kirksey           =  -0.71      112  |   +0.96  826 |   -1.68 3050 |   -0.83 1654 |  CSUN
2132  Ryan Williams             =  -0.72      144  |   +0.18 1529 |   -0.89 2559 |  -10.40 2570 |  Northeastern
2133  Amani Lyles               =  -0.72      133  |   -0.89 2517 |   +0.17 1471 |   +7.50  896 |  Cincinnati
2134  Owen Mackay               =  -0.72      387  |   -0.45 2147 |   -0.27 1931 |   -8.48 2384 |  Utah Tech
2135  Rashawn Inglemon          =  -0.72      490  |   +0.95  836 |   -1.67 3045 |   -5.19 2079 |  Campbell
2136  Zati Loubaki              =  -0.73      152  |   -1.09 2676 |   +0.37 1259 |   -0.27 1609 |  Utah
2137  Levi Valdo                =  -0.73      177  |   +0.08 1608 |   -0.81 2483 |   -9.34 2472 |  UNI
2138  Jamese Jordan             =  -0.73      169  |   -0.82 2449 |   +0.09 1562 |  -13.96 2810 |  Norfolk St.
2139  Mikhail Pocknett          =  -0.73      270  |   -0.30 2000 |   -0.44 2100 |  -15.87 2927 |  Gardner-Webb
2140  Trey Lewis                =  -0.73      305  |   +0.10 1590 |   -0.84 2508 |   -8.75 2421 |  Ball St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Josiah Lawson             =  -0.73      286  |   -0.55 2235 |   -0.18 1837 |   -0.98 1666 |  Howard
2142  Makhi Myles               =  -0.74      237  |   +0.68 1030 |   -1.42 2917 |  -15.02 2886 |  Stetson
2143  Drae Vasser               =  -0.74      207  |   -0.39 2092 |   -0.34 1999 |   -5.16 2076 |  Eastern Ky.
2144  Tayeshaun Smith           =  -0.74      196  |   -1.19 2750 |   +0.45 1178 |   -8.84 2425 |  Western Caro.
2145  Rashaan Mbemba            =  -0.74      230  |   -0.34 2039 |   -0.40 2065 |   -2.85 1837 |  Colorado St.
2146  Richie Rosa               =  -0.74      165  |   -1.09 2679 |   +0.35 1286 |  -14.26 2839 |  Rider
2147  Tyler Mason               =  -0.75      319  |   -1.05 2649 |   +0.30 1345 |  -16.18 2939 |  N.C. Central
2148  Bryan Ndjonga             =  -0.75      334  |   -1.31 2832 |   +0.57 1059 |   +2.99 1336 |  Stony Brook
2149  Jaden Vance               =  -0.75      195  |   +0.84  909 |   -1.59 3003 |   -8.32 2373 |  UC San Diego
2150  Yanis Ndjonga             =  -0.75      355  |   -0.65 2304 |   -0.10 1752 |   -9.89 2524 |  Southeastern La.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Orlando Lovejoy           =  -0.75      326  |   -0.94 2567 |   +0.19 1456 |   -4.97 2055 |  Green Bay
2152  Sentinel Moore            =  -0.75      282  |   -0.44 2135 |   -0.31 1972 |   -6.66 2216 |  Campbell
2153  Jeremiah Quigley          =  -0.75      387  |   +0.02 1675 |   -0.78 2454 |   -3.68 1918 |  Binghamton
2154  KK Robinson               =  -0.76      155  |   -0.35 2051 |   -0.41 2068 |   -9.57 2497 |  New Mexico St.
2155  Lenni Kunzewitsch         =  -0.76      228  |   +1.22  641 |   -1.98 3136 |   -4.10 1961 |  South Alabama
2156  Edwin Daniel              =  -0.76      122  |   -1.52 2941 |   +0.76  879 |   -1.65 1743 |  SFA
2157  AT Manyuon                =  -0.76      241  |   -0.86 2488 |   +0.10 1557 |  -21.25 3118 |  Jackson St.
2158  Anthony Ruffolo           =  -0.76      457  |   -0.02 1702 |   -0.74 2427 |   -3.11 1865 |  Charleston So.
2159  Demari Williams           =  -0.76      116  |   +0.10 1594 |   -0.86 2529 |   -9.16 2450 |  UTSA
2160  Ryan Curry                =  -0.77      421  |   -0.16 1864 |   -0.61 2291 |   -3.86 1930 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Alexander Lesburt Jr.     =  -0.77      421  |   -0.40 2095 |   -0.37 2022 |   -3.07 1856 |  Merrimack
2162  Kelvin Odih               =  -0.77      184  |   -0.72 2365 |   -0.05 1703 |   +1.61 1444 |  Fordham
2163  Ponce James               =  -0.77      320  |   -1.74 3031 |   +0.97  703 |   -1.00 1670 |  N.C. A&T
2164  Cbo Newton                =  -0.77      166  |   -0.30 2004 |   -0.47 2134 |   -2.16 1783 |  Tennessee Tech
2165  Hayden Johns              =  -0.77      195  |   -0.65 2306 |   -0.12 1770 |   -6.52 2202 |  Vermont
2166  Isaiah Sullivan           =  -0.77      300  |   +0.03 1667 |   -0.81 2476 |   -5.97 2150 |  Delaware St.
2167  Brandon Arnold            =  -0.77      137  |   -1.33 2842 |   +0.56 1066 |   -7.58 2300 |  Marist
2168  Nick Coval                =  -0.78      114  |   -1.60 2976 |   +0.83  814 |   +4.23 1212 |  Davidson
2169  Lucas Hobin               =  -0.78      407  |   +1.13  711 |   -1.90 3116 |   +0.58 1531 |  Air Force
2170  Brandon Hall              =  -0.78      108  |   +0.05 1640 |   -0.83 2505 |   -0.63 1641 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Karmani Gregory           =  -0.78      339  |   -1.15 2726 |   +0.37 1254 |   -3.44 1886 |  Indiana St.
2172  Dennis Evans              =  -0.78      196  |   -1.62 2984 |   +0.84  808 |   +7.93  857 |  Oregon St.
2173  Sir Mohammed              =  -0.78      135  |   -0.96 2580 |   +0.18 1467 |   -3.87 1932 |  Penn
2174  Matthew Zobrist           =  -0.79      198  |   +0.05 1643 |   -0.84 2513 |   -3.32 1877 |  Belmont
2175  Jaiden Martin             =  -0.79      208  |   +0.10 1587 |   -0.89 2560 |   -1.51 1725 |  Eastern Mich.
2176  DJ Hubbard                =  -0.79      379  |   -0.90 2524 |   +0.11 1550 |   -3.90 1938 |  Charleston So.
2177  Connor Lyons              =  -0.79      120  |   -1.03 2631 |   +0.24 1409 |  -14.02 2815 |  Bryant
2178  Chike Ndefo               =  -0.79      137  |   -2.69 3234 |   +1.90  189 |   -1.57 1733 |  Towson
2179  Jaylan Ouwinga            =  -0.79      397  |   -0.26 1971 |   -0.53 2208 |   -4.51 2009 |  Toledo
2180  Marcus McDonald           =  -0.79      219  |   -0.18 1884 |   -0.61 2296 |  -14.26 2840 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Terrell Wright            =  -0.79      216  |   -0.99 2598 |   +0.20 1448 |   -7.05 2250 |  UTRGV
2182  Dalen Davis               =  -0.79      152  |   -1.49 2921 |   +0.69  939 |   -5.53 2114 |  Princeton
2183  Josh Lowe                 =  -0.80      277  |   +0.09 1599 |   -0.89 2554 |   -8.24 2365 |  Eastern Ky.
2184  Deng Deng                 =  -0.80      131  |   -1.09 2677 |   +0.29 1362 |   -5.77 2137 |  Utah Valley
2185  Isaiah Vick               =  -0.81      320  |   -1.18 2747 |   +0.38 1245 |   -5.34 2098 |  Northwestern St.
2186  Tolu Samuels              =  -0.81      125  |   -0.15 1860 |   -0.65 2336 |   -1.34 1709 |  NIU
2187  Azmar Abdullah            =  -0.81      363  |   -0.18 1885 |   -0.63 2309 |   +1.46 1452 |  Boston U.
2188  David Wilson              =  -0.81      226  |   -0.98 2590 |   +0.17 1478 |   -6.74 2221 |  SIUE
2189  Ernest Shelton            =  -0.81      279  |   +0.47 1232 |   -1.28 2844 |   +9.82  718 |  Boston College
2190  Colby Garland             =  -0.81      308  |   -0.53 2216 |   -0.28 1942 |   -1.93 1761 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Jack Collins              =  -0.81      453  |   -1.42 2890 |   +0.61 1020 |   -9.18 2454 |  Monmouth
2192  Carl Parrish              =  -0.81      400  |   +0.31 1401 |   -1.12 2730 |   -7.63 2307 |  Presbyterian
2193  Eli DeLaurier             =  -0.81      171  |   -0.16 1868 |   -0.65 2331 |   -4.75 2030 |  East Carolina
2194  Taison Chatman            =  -0.81      357  |   +0.26 1443 |   -1.07 2702 |   -0.07 1588 |  Utah
2195  Dylan Anderson            =  -0.82      149  |   -0.74 2381 |   -0.08 1729 |  -14.27 2841 |  Northern Ariz.
2196  Carter Hopoi              =  -0.82      322  |   -1.43 2894 |   +0.61 1017 |   +2.10 1410 |  Valparaiso
2197  Aiden Disu                =  -0.82      310  |   -1.07 2663 |   +0.25 1401 |   -1.16 1694 |  Iona
2198  Isaiah Kalala             =  -0.82      126  |   -1.10 2685 |   +0.28 1383 |   -6.32 2181 |  Longwood
2199  Alec Squires              =  -0.82      171  |   -0.17 1878 |   -0.65 2327 |   +1.12 1480 |  South Dakota St.
2200  AJ Casey                  =  -0.82      172  |   -0.63 2287 |   -0.20 1861 |   -3.46 1890 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Donovan Rakotonanahary    =  -0.82      231  |   -0.19 1891 |   -0.63 2314 |   -6.06 2158 |  Northern Ky.
2202  Cameron Brown             =  -0.82      170  |   -0.71 2358 |   -0.11 1761 |  -10.18 2547 |  Little Rock
2203  Drew Steffe               =  -0.82      371  |   -0.43 2126 |   -0.40 2058 |   -6.29 2180 |  Buffalo
2204  KiJan Robinson            =  -0.83      180  |   -0.77 2408 |   -0.05 1707 |   -5.63 2126 |  Binghamton
2205  George Natsvlishvili      =  -0.83      222  |   +0.27 1436 |   -1.09 2719 |   -9.49 2489 |  Winthrop
2206  David Fuchs               =  -0.83      248  |   -0.78 2410 |   -0.05 1706 |   -3.07 1858 |  Clemson
2207  KJ Martin Jr.             =  -0.83      256  |   -0.23 1940 |   -0.60 2285 |   +2.20 1396 |  San Jose St.
2208  Fallou Diagne             =  -0.84      122  |   -0.33 2025 |   -0.51 2179 |  -11.68 2660 |  Southern Miss.
2209  Luka Toews                =  -0.84      208  |   -1.20 2765 |   +0.37 1258 |   +3.21 1314 |  Furman
2210  Thomas Allard             =  -0.84      365  |   -0.07 1750 |   -0.77 2446 |   +2.51 1375 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Sebastian Hartmann        =  -0.84      306  |   -0.72 2368 |   -0.12 1778 |   -0.12 1590 |  Kansas City
2212  Andrew Ball               =  -0.84      201  |   -0.12 1820 |   -0.72 2402 |   -0.86 1657 |  Richmond
2213  Gabrielius Jokubauskas    =  -0.84      192  |   +0.07 1623 |   -0.91 2577 |   -7.69 2310 |  Northern Ky.
2214  Zyree Collins             =  -0.84      442  |   -0.72 2370 |   -0.12 1780 |   -6.41 2190 |  Austin Peay
2215  Dionjahe Thomas           =  -0.84      164  |   -0.40 2101 |   -0.44 2106 |   -7.46 2288 |  Northwestern St.
2216  Isaiah Buckley            =  -0.84      145  |   -0.83 2453 |   -0.02 1672 |  -17.08 2985 |  N.C. Central
2217  Bencao Vungo              =  -0.84      381  |   -0.51 2197 |   -0.34 1989 |  -17.67 3006 |  Texas Southern
2218  Josiah Sabino             =  -0.85      401  |   -0.32 2014 |   -0.53 2209 |   -4.39 1991 |  Manhattan
2219  Cameron Ward              =  -0.85      256  |   +0.08 1615 |   -0.93 2588 |   +9.51  737 |  Michigan St.
2220  EJ Ryans                  =  -0.85      385  |   +0.50 1205 |   -1.35 2880 |   +0.34 1549 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Markus Pastorcic-Straun   =  -0.85      205  |   -0.05 1736 |   -0.80 2472 |   -2.38 1803 |  IU Indy
2222  Tey Barbour               =  -0.85      338  |   -0.17 1872 |   -0.68 2376 |   -7.99 2346 |  Harvard
2223  Justus McNair             =  -0.85      245  |   -0.20 1909 |   -0.66 2340 |   -0.77 1648 |  Valparaiso
2224  Caleb Ourigou             =  -0.85      113  |   +0.07 1622 |   -0.93 2589 |   +3.54 1276 |  Arkansas
2225  Ethan Kizer               =  -0.86      114  |   -0.35 2052 |   -0.50 2175 |   -4.66 2022 |  South Dakota
2226  Amare Hereford            =  -0.86      429  |   +0.56 1154 |   -1.41 2912 |  -13.19 2761 |  Milwaukee
2227  Ladji Dembele             =  -0.86      220  |   +0.31 1397 |   -1.16 2764 |   -8.24 2366 |  Washington St.
2228  Xavier Thomas             =  -0.86      300  |   -1.93 3103 |   +1.07  641 |   -8.65 2412 |  Saint Peter's
2229  EJ Smith                  =  -0.86      169  |   +0.56 1150 |   -1.42 2916 |  -10.25 2553 |  Presbyterian
2230  Fredy-Salam Sylla         =  -0.86      223  |   -0.91 2536 |   +0.05 1598 |   -9.66 2506 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Aaron Clark               =  -0.86      365  |   +0.71 1006 |   -1.57 2990 |   -6.95 2244 |  Little Rock
2232  Robert Davis Jr.          =  -0.86      325  |   +0.69 1018 |   -1.56 2987 |   -6.80 2228 |  Troy
2233  Amaree Abram              =  -0.86      397  |   -1.18 2749 |   +0.32 1321 |   -3.61 1909 |  Drexel
2234  Peyton Heiss              =  -0.86      238  |   -0.77 2405 |   -0.09 1747 |   -2.87 1839 |  IU Indy
2235  Anthony Gause             =  -0.87      132  |   +0.15 1549 |   -1.02 2658 |  -28.46 3222 |  Prairie View
2236  Leo Beath                 =  -0.87      327  |   +0.26 1441 |   -1.12 2735 |   -6.33 2183 |  UC San Diego
2237  Chancellor Perkins        =  -0.87      108  |   -0.50 2184 |   -0.37 2024 |  -11.18 2636 |  Grambling
2238  Dre Kindell               =  -0.87      429  |   +0.36 1350 |   -1.23 2812 |   -1.01 1672 |  Drake
2239  Bobby Crawford Jr         =  -0.87      242  |   -0.23 1941 |   -0.64 2321 |   -6.43 2192 |  UTRGV
2240  Louis Hutchinson          =  -0.87      215  |   -0.36 2056 |   -0.51 2184 |  -12.96 2744 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Jayden Hastings           =  -0.87      112  |   -0.67 2324 |   -0.20 1867 |   +3.90 1246 |  Cincinnati
2242  Victor Okojie             =  -0.87      412  |   -0.37 2074 |   -0.50 2168 |   -3.42 1884 |  UMass Lowell
2243  Stefan Marjanovic         =  -0.87      131  |   -1.00 2610 |   +0.13 1524 |  -11.91 2683 |  Monmouth
2244  Cutter Sisk               =  -0.87      179  |   +0.55 1161 |   -1.42 2920 |   -9.25 2463 |  Wofford
2245  Dayton Williams           =  -0.88      116  |   -0.21 1922 |   -0.68 2364 |   -1.08 1684 |  Loyola Chicago
2246  Mikkel Tyne               =  -0.88      275  |   +0.54 1165 |   -1.43 2922 |   -6.08 2159 |  Buffalo
2247  Vukasin Todorovic         =  -0.89      115  |   -1.10 2689 |   +0.22 1431 |   -6.61 2211 |  Niagara
2248  Isaiah Langham            =  -0.89      221  |   +0.05 1651 |   -0.94 2595 |   -3.59 1904 |  Brown
2249  Josh Ojianwuna            =  -0.89      116  |   -0.10 1793 |   -0.79 2471 |   +1.49 1449 |  Ohio St.
2250  Jordan Clark              =  -0.89      312  |   -1.44 2903 |   +0.55 1072 |   -8.97 2439 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Samuel Dada               =  -0.89      229  |   +0.32 1379 |   -1.22 2808 |   -7.87 2332 |  Western Caro.
2252  Jaylen Jones              =  -0.89      248  |   +0.40 1317 |   -1.29 2847 |  -13.95 2809 |  Bethune-Cookman
2253  Amari Jedkins             =  -0.89      132  |   -0.67 2330 |   -0.22 1879 |  -10.40 2569 |  Montana
2254  Jerry Guerrero            =  -0.89      153  |   +0.32 1383 |   -1.21 2801 |  -16.24 2945 |  Canisius
2255  Caleb Cameron             =  -0.89      416  |   -0.37 2065 |   -0.53 2207 |  -24.14 3168 |  Mississippi Val.
2256  Ty Davis                  =  -0.89      324  |   +0.62 1087 |   -1.52 2967 |   -4.86 2043 |  Samford
2257  Jaden Tengan              =  -0.89      346  |   +1.16  691 |   -2.05 3153 |   -8.48 2385 |  Long Beach St.
2258  Jacob Furphy              =  -0.90      138  |   -0.39 2089 |   -0.50 2177 |   +3.37 1294 |  Boston College
2259  Afan Trnka                =  -0.90      247  |   -1.20 2756 |   +0.30 1352 |   -9.07 2445 |  Southern Ind.
2260  Always Wright             =  -0.90      172  |   +0.22 1481 |   -1.12 2731 |   -9.61 2502 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Edir Ortiz                =  -0.90      247  |   -0.22 1935 |   -0.68 2372 |   -8.85 2428 |  Purdue Fort Wayne
2262  Ronald Jessamy            =  -0.90      164  |   -0.56 2239 |   -0.34 1998 |   +8.29  827 |  Texas St.
2263  Shamiere Green            =  -0.90      353  |   -1.79 3050 |   +0.89  774 |   -7.94 2340 |  Lindenwood
2264  Lionel Larvadain          =  -0.90      157  |   -1.66 3002 |   +0.76  883 |  -21.12 3115 |  Southern U.
2265  Melakih Cunningham        =  -0.90      279  |   -0.04 1716 |   -0.87 2537 |   -9.16 2452 |  Missouri St.
2266  Javion Guy-King           =  -0.91      195  |   -1.03 2632 |   +0.12 1529 |   -6.37 2184 |  Ball St.
2267  Augusto Cassia            =  -0.91      236  |   -2.04 3143 |   +1.12  598 |   +2.52 1374 |  UTEP
2268  John Broom                =  -0.91      349  |   +1.50  493 |   -2.42 3221 |   -0.86 1656 |  Vermont
2269  Kevin Gad                 =  -0.92      123  |   +0.17 1532 |   -1.09 2716 |   +0.00 1580 |  Saint Mary's (CA)
2270  Ras Elijah Godbolt        =  -0.92      197  |   -1.64 2994 |   +0.72  914 |  -14.41 2849 |  FDU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Jermaurhiyun Anderson     =  -0.92      127  |   -1.24 2783 |   +0.32 1328 |  -10.11 2544 |  UNC Asheville
2272  Dean Hogans               =  -0.93      148  |   -0.26 1969 |   -0.67 2357 |   -4.96 2053 |  American
2273  Bastien Rieber            =  -0.93      376  |   +0.03 1669 |   -0.96 2612 |   -5.51 2109 |  Niagara
2274  Sean Stewart              =  -0.93      147  |   -0.27 1977 |   -0.66 2347 |   -0.03 1583 |  Oregon
2275  Leon Horner               =  -0.93      315  |   +1.46  520 |   -2.39 3217 |   -5.02 2062 |  Jacksonville St.
2276  Quinn Gibson              =  -0.93      276  |   +1.00  800 |   -1.94 3130 |   -4.49 2005 |  Cornell
2277  D'Aundre Samuels          =  -0.94      287  |   -0.06 1740 |   -0.88 2544 |   -1.80 1754 |  Houston Christian
2278  Brady Shoulders           =  -0.94      440  |   -0.20 1910 |   -0.74 2419 |   -8.83 2424 |  Mercer
2279  Phillip Tillman           =  -0.94      430  |   -0.83 2461 |   -0.10 1755 |  -15.72 2918 |  ULM
2280  Joseph Hunter             =  -0.94      142  |   +0.18 1517 |   -1.12 2733 |  -21.37 3119 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Yuto Yamanouchi-Williams  =  -0.94      166  |   -1.29 2816 |   +0.35 1278 |  -11.83 2675 |  Southern Ind.
2282  Jaylen Colon              =  -0.94      419  |   -0.66 2316 |   -0.28 1940 |   -2.13 1779 |  App State
2283  Colin Smith               =  -0.94      207  |   -0.80 2432 |   -0.14 1804 |   -6.20 2169 |  Northwestern
2284  Christian Jones           =  -0.94      190  |   -1.30 2823 |   +0.36 1274 |   -8.42 2377 |  Long Beach St.
2285  Kevin Paul Jr.            =  -0.94      203  |   +0.15 1545 |   -1.10 2721 |  -11.54 2654 |  Alabama A&M
2286  Isaiah Walter             =  -0.94      350  |   -0.07 1746 |   -0.88 2543 |   -4.05 1953 |  UMass Lowell
2287  Torrey Brooks Jr          =  -0.94      326  |   -0.45 2140 |   -0.50 2166 |   -8.24 2364 |  Monmouth
2288  Jaylen Hunter-Coleman     =  -0.94      154  |   -0.57 2247 |   -0.37 2028 |   -3.89 1935 |  San Francisco
2289  Magnus Entenmann          =  -0.94      408  |   +0.99  811 |   -1.93 3126 |  -14.66 2859 |  Stetson
2290  O'Marion Harvey           =  -0.95      205  |   -0.16 1861 |   -0.79 2467 |  -10.34 2561 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Jaiden Haynes             =  -0.95      390  |   -0.55 2233 |   -0.40 2055 |   -6.40 2189 |  Youngstown St.
2292  Kilian Brockhoff          =  -0.95      137  |   -1.04 2641 |   +0.09 1565 |   -4.39 1994 |  Eastern Mich.
2293  Jack Medalie              =  -0.95      174  |   -1.26 2794 |   +0.31 1332 |  -10.75 2610 |  Stonehill
2294  Alex Bruskotter           =  -0.95      166  |   -0.99 2599 |   +0.04 1619 |  -14.71 2863 |  Cleveland St.
2295  Ante Beljan               =  -0.96      173  |   +0.33 1376 |   -1.29 2848 |   -5.52 2111 |  UNC Greensboro
2296  Clem Edomwonyin           =  -0.96      259  |   -1.14 2717 |   +0.18 1461 |   -4.48 2004 |  Drexel
2297  Regimantas Ciunys         =  -0.96      164  |   -1.61 2978 |   +0.65  983 |  -12.98 2747 |  UMBC
2298  Gavin Griffiths           =  -0.96      408  |   -0.40 2103 |   -0.56 2233 |   -1.70 1750 |  Temple
2299  Nikas Stuknys             =  -0.96      221  |   +0.67 1042 |   -1.63 3026 |   -4.64 2019 |  UT Martin
2300  Terry Coner Jr.           =  -0.96      404  |   -0.04 1720 |   -0.92 2585 |   -7.25 2275 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Hussain Williams          =  -0.96      309  |   -0.89 2523 |   -0.07 1725 |  -13.87 2803 |  Coppin St.
2302  Andrej Acimovic           =  -0.96      254  |   -0.20 1917 |   -0.76 2439 |   -9.91 2530 |  Missouri St.
2303  Chance Puryear            =  -0.97      319  |   +0.22 1486 |   -1.18 2780 |   -7.76 2319 |  Indiana St.
2304  Vince Dawson III          =  -0.97      342  |   +0.61 1106 |   -1.57 2993 |   -7.90 2337 |  Morehead St.
2305  Kyler D'Augustino         =  -0.97      151  |   -1.09 2678 |   +0.13 1527 |   -1.40 1716 |  Ohio
2306  Clen David Jacob Moore    =  -0.97      213  |   +0.32 1390 |   -1.29 2849 |   -6.46 2198 |  Merrimack
2307  Cooper Kesler             =  -0.98      422  |   -0.05 1737 |   -0.93 2587 |   -6.61 2210 |  Lafayette
2308  JJ Gray                   =  -0.98      189  |   +0.43 1272 |   -1.41 2913 |  -11.34 2647 |  Long Beach St.
2309  Josh Baldwin              =  -0.99      305  |   -0.16 1865 |   -0.83 2497 |   -5.22 2085 |  William & Mary
2310  Leif Moeller              =  -0.99      286  |   -0.79 2422 |   -0.20 1865 |   +1.82 1427 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Perry Smith Jr.           =  -0.99      126  |   -0.94 2565 |   -0.05 1702 |  -12.40 2711 |  Delaware St.
2312  Ace Talbert               =  -0.99      251  |   -0.46 2159 |   -0.53 2205 |  -14.73 2864 |  Gardner-Webb
2313  Jack Karasinski           =  -1.00      316  |   -0.04 1718 |   -0.96 2614 |   -3.65 1915 |  Northwestern
2314  Jose Roberto Tanchyn      =  -1.00      253  |   -1.78 3048 |   +0.78  860 |   -1.26 1704 |  San Diego
2315  Tycen McDaniels           =  -1.00      246  |   -0.55 2234 |   -0.45 2111 |   -7.35 2282 |  UT Arlington
2316  Gerlouis Tokody           =  -1.00      119  |   -1.79 3051 |   +0.79  850 |  -24.89 3180 |  UMES
2317  Ralfs Rudusans            =  -1.00      131  |   -0.67 2325 |   -0.33 1985 |   -9.45 2484 |  Lehigh
2318  Jayden Teat               =  -1.01      266  |   -0.46 2156 |   -0.55 2221 |  -10.67 2600 |  Le Moyne
2319  Brandon Stores Jr.        =  -1.01      300  |   -1.46 2910 |   +0.45 1173 |  -11.71 2664 |  NJIT
2320  TJ Burch                  =  -1.01      282  |   -1.28 2800 |   +0.27 1393 |   -1.38 1712 |  Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Kerrington Kiel           =  -1.01      354  |   +0.20 1497 |   -1.21 2802 |   -5.88 2147 |  Troy
2322  Ben Brown                 =  -1.01      190  |   -1.20 2755 |   +0.19 1457 |   +0.42 1544 |  Dartmouth
2323  TJ Robinson               =  -1.01      280  |   -0.10 1800 |   -0.91 2576 |   -3.30 1876 |  Longwood
2324  Ty Robinson               =  -1.01      343  |   -0.18 1887 |   -0.83 2503 |   -5.49 2107 |  Central Ark.
2325  DeVontes Cobbs            =  -1.01      138  |   -0.39 2086 |   -0.63 2306 |  -14.20 2832 |  Alabama A&M
2326  Alex Kazanecki            =  -1.01      122  |   -0.66 2318 |   -0.35 2003 |   -6.22 2174 |  Delaware
2327  Kenyon Aguino             =  -1.02      162  |   -1.13 2707 |   +0.11 1539 |   -9.60 2500 |  Montana
2328  Matija Samar              =  -1.02      222  |   +0.15 1552 |   -1.17 2766 |   -0.42 1622 |  Kansas City
2329  T.J. Caldwell             =  -1.02      274  |   +0.19 1511 |   -1.21 2798 |   -2.48 1809 |  UAB
2330  Jordan Brown              =  -1.02      117  |   -0.50 2188 |   -0.52 2193 |  -12.94 2741 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Jaden Jackson             =  -1.02      414  |   +0.24 1457 |   -1.27 2834 |   +1.84 1426 |  Georgia St.
2332  Kole Hanson               =  -1.03      272  |   -1.08 2670 |   +0.05 1596 |  -12.18 2698 |  Holy Cross
2333  Christopher Parker        =  -1.03      208  |   -2.31 3193 |   +1.29  488 |  -10.16 2546 |  South Carolina St.
2334  Carson Schwieger          =  -1.03      179  |   -0.41 2109 |   -0.62 2301 |   -1.17 1695 |  Tulane
2335  Gioacchino Panzini        =  -1.03      160  |   -0.77 2407 |   -0.26 1916 |   -5.73 2135 |  Cornell
2336  Omer Mayer                =  -1.03      180  |   -1.91 3095 |   +0.88  776 |   -0.39 1619 |  Purdue
2337  Mathis Courbon            =  -1.03      150  |   -1.59 2971 |   +0.55 1070 |   +8.54  812 |  Murray St.
2338  Jordan Brathwaite         =  -1.03      322  |   -1.12 2698 |   +0.09 1569 |   -8.70 2418 |  Yale
2339  Mekhi Connor              =  -1.04      277  |   -1.75 3036 |   +0.71  926 |  -15.47 2904 |  UIW
2340  Jerimiyah Smith           =  -1.04      148  |   -0.52 2210 |   -0.52 2194 |   -8.14 2355 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  EJ Mosley                 =  -1.05      323  |   -0.51 2193 |   -0.54 2216 |   -7.19 2268 |  Purdue Fort Wayne
2342  Rich Barron               =  -1.05      160  |   -0.99 2603 |   -0.06 1710 |  -10.07 2539 |  Toledo
2343  Deuce Drake               =  -1.05      123  |   +0.40 1312 |   -1.45 2936 |   -5.65 2129 |  Temple
2344  Mathok Majok              =  -1.05      141  |   -0.34 2038 |   -0.72 2403 |   -9.33 2470 |  Charleston So.
2345  Jayson Peterson           =  -1.06      217  |   -1.58 2963 |   +0.51 1108 |  -10.31 2559 |  UTSA
2346  Ian Smikle                =  -1.06      178  |   +0.11 1585 |   -1.17 2773 |   -9.49 2488 |  UNI
2347  Jamil Miller              =  -1.07      347  |   -0.51 2196 |   -0.56 2235 |   -9.30 2466 |  Eastern Wash.
2348  Abdou Khadre Kébé         =  -1.07      424  |   -1.00 2614 |   -0.07 1721 |  -10.48 2579 |  Mount St. Mary's
2349  Max Frazier               =  -1.07      321  |   -1.43 2895 |   +0.36 1272 |   -9.47 2485 |  Hampton
2350  Malik Abdullahi           =  -1.07      254  |   -0.74 2379 |   -0.34 1993 |   -4.07 1958 |  Princeton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Deion Ware                =  -1.08      209  |   -0.04 1723 |   -1.03 2669 |  -11.31 2644 |  Louisiana
2352  Dante Kearse              =  -1.08      283  |   -0.09 1787 |   -0.98 2631 |   -6.46 2199 |  Queens (NC)
2353  Kyle Marshall             =  -1.08      134  |   -0.95 2571 |   -0.13 1787 |  -16.08 2936 |  Bucknell
2354  Josh Holloway             =  -1.08      177  |   -1.01 2616 |   -0.08 1730 |   -4.39 1993 |  Memphis
2355  Veniamin Abosi            =  -1.08      197  |   -2.06 3149 |   +0.98  698 |   +0.19 1563 |  UC Davis
2356  Harrison Pickett          =  -1.09      122  |   -1.54 2946 |   +0.45 1175 |  -34.85 3258 |  Ark.-Pine Bluff
2357  Kareem Watson             =  -1.09      252  |   -0.41 2108 |   -0.68 2368 |  -15.05 2888 |  Wagner
2358  Kosy Akametu              =  -1.09      138  |   -0.67 2323 |   -0.42 2082 |  -10.42 2572 |  Iona
2359  Blake Nettles             =  -1.09      202  |   -0.30 2005 |   -0.79 2464 |  -20.55 3103 |  Jackson St.
2360  Jake Blackburn            =  -1.09      149  |   -0.46 2153 |   -0.63 2313 |   -7.33 2281 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Julian Adigun             =  -1.10      109  |   -0.82 2451 |   -0.27 1936 |  -13.96 2812 |  Harvard
2362  Adrame Diongue            =  -1.10      156  |   -1.39 2875 |   +0.28 1367 |  -10.54 2584 |  New Mexico St.
2363  Amar Hot                  =  -1.10      164  |   +0.59 1125 |   -1.69 3054 |  -13.49 2781 |  East Texas A&M
2364  Holden Pierre-Louis       =  -1.10      148  |   -1.15 2723 |   +0.05 1608 |  -15.16 2891 |  Quinnipiac
2365  Hugo Tidare               =  -1.10      324  |   +0.32 1392 |   -1.42 2918 |   -8.61 2403 |  Lipscomb
2366  Davion Cunningham         =  -1.11      119  |   -0.11 1805 |   -1.00 2642 |  -10.61 2595 |  Morehead St.
2367  Jonny Jordan Jr.          =  -1.11      387  |   -0.90 2530 |   -0.21 1870 |  -10.03 2536 |  Omaha
2368  Jalyke Gaines-Wyatt       =  -1.11      467  |   -0.31 2007 |   -0.81 2478 |   -9.07 2446 |  Southern Miss.
2369  Jack Riley                =  -1.11      312  |   -0.82 2440 |   -0.29 1954 |  -10.55 2586 |  Western Ill.
2370  Naas Cunningham           =  -1.11      273  |   -0.53 2215 |   -0.59 2271 |   -6.25 2178 |  Jacksonville St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Xavier McKinney           =  -1.12      199  |   +0.68 1031 |   -1.79 3085 |  -13.30 2769 |  Cleveland St.
2372  Maxime Carrio             =  -1.12      151  |   -0.63 2290 |   -0.49 2156 |  -13.39 2775 |  East Texas A&M
2373  Vasileious Pourlidas      =  -1.12      250  |   +1.08  745 |   -2.20 3187 |   -3.90 1939 |  N.C. A&T
2374  Miles Mitchell            =  -1.12      130  |   -1.49 2928 |   +0.37 1250 |  -16.01 2930 |  Norfolk St.
2375  Ore Odutayo               =  -1.12      287  |   -1.28 2802 |   +0.16 1496 |   -1.95 1763 |  Iona
2376  ArDarius Grayson          =  -1.12      311  |   +0.62 1088 |   -1.74 3068 |  -14.28 2842 |  Weber St.
2377  Musa Sagnia               =  -1.12      147  |   -0.88 2507 |   -0.24 1898 |   +1.63 1442 |  Virginia Tech
2378  Daquan Davis              =  -1.12      396  |   -0.75 2387 |   -0.38 2031 |  -12.67 2725 |  LIU
2379  Ray Adams                 =  -1.13      125  |   -0.19 1893 |   -0.94 2598 |   +2.95 1339 |  Seattle U
2380  Tyler Kropp               =  -1.13      263  |   -1.87 3080 |   +0.74  894 |   -8.36 2374 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Andy Sigiscar             =  -1.13      226  |   -1.14 2718 |   +0.01 1645 |   -3.39 1881 |  LMU (CA)
2382  Lureon Walker             =  -1.13      118  |   -1.36 2853 |   +0.23 1421 |  -14.23 2835 |  Monmouth
2383  Thomas Ndong              =  -1.13      135  |   +0.19 1514 |   -1.32 2862 |   +0.02 1576 |  Saint Mary's (CA)
2384  Joshua Skinner            =  -1.13      264  |   -2.45 3210 |   +1.32  473 |  -16.23 2943 |  LIU
2385  Brenden Moss              =  -1.14      145  |   -1.00 2609 |   -0.13 1795 |   -4.42 1999 |  Kent St.
2386  Cameron Williams          =  -1.14      172  |   -0.25 1963 |   -0.88 2548 |   -3.75 1920 |  Kent St.
2387  Dani Pounds               =  -1.14      206  |   -1.98 3125 |   +0.84  806 |  -10.99 2629 |  Louisiana
2388  Dylan Faulkner            =  -1.14      369  |   +0.08 1607 |   -1.22 2810 |   -0.90 1658 |  Clemson
2389  Chuck Hare                =  -1.14      200  |   -0.51 2198 |   -0.63 2310 |  -14.41 2850 |  Holy Cross
2390  Casmir Chavis             =  -1.14      377  |   -1.45 2904 |   +0.31 1340 |   -1.08 1682 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Truman Claytor IV         =  -1.14      506  |   -1.44 2900 |   +0.30 1347 |   -3.81 1923 |  Ga. Southern
2392  Cameron Love              =  -1.14      143  |   +0.24 1462 |   -1.37 2885 |   -2.76 1826 |  Kansas City
2393  Raúl Villar               =  -1.14      317  |   +0.16 1539 |   -1.31 2856 |   -7.55 2297 |  Elon
2394  Mykolaus Ivanauskas       =  -1.14      161  |   -0.86 2483 |   -0.29 1948 |   -2.98 1850 |  NIU
2395  Ryan Abelman              =  -1.14      367  |   +1.05  771 |   -2.19 3185 |  -10.83 2614 |  Northern Ariz.
2396  Nate Guerengomba          =  -1.15      226  |   -0.02 1701 |   -1.13 2747 |  -14.30 2844 |  Quinnipiac
2397  Caden Harris              =  -1.15      270  |   -0.37 2068 |   -0.78 2460 |  -10.70 2604 |  North Ala.
2398  ND Okafor                 =  -1.15      162  |   -1.44 2899 |   +0.28 1370 |   +2.94 1340 |  Mississippi St.
2399  Miikka Muurinen           =  -1.16      240  |   +0.13 1566 |   -1.29 2846 |   +6.09 1029 |  Arkansas
2400  Donovan Hunter            =  -1.16      213  |   -0.07 1745 |   -1.09 2718 |  -12.80 2732 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Andrew Urosevic           =  -1.16      111  |   -0.42 2119 |   -0.74 2425 |  -11.37 2649 |  Lehigh
2402  Samuel Hincapie           =  -1.16      353  |   -0.05 1735 |   -1.11 2726 |   -7.08 2253 |  North Dakota
2403  Lewis Walker              =  -1.16      171  |   +0.64 1069 |   -1.81 3091 |   +0.94 1495 |  UCF
2404  SAM.SIMMONS               =  -1.17      139  |   -0.45 2146 |   -0.71 2398 |   -4.90 2047 |  Richmond
2405  Xavier Abreu              =  -1.17      306  |   +0.21 1491 |   -1.38 2886 |   -1.02 1675 |  Col. of Charleston
2406  DeAndre Lewis             =  -1.17      176  |   -0.65 2305 |   -0.52 2185 |   -9.03 2440 |  Purdue Fort Wayne
2407  Mayar Wol                 =  -1.17      157  |   -1.04 2640 |   -0.13 1791 |   -0.52 1631 |  Seton Hall
2408  Maurice Vassel            =  -1.17      148  |   -1.40 2882 |   +0.23 1416 |  -19.55 3070 |  N.C. Central
2409  Mier Panoam               =  -1.17      395  |   +0.26 1440 |   -1.43 2924 |   -6.44 2194 |  UT Arlington
2410  Franck Emmou              =  -1.17      347  |   -0.15 1849 |   -1.02 2661 |   -2.20 1786 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Zavier Fitch              =  -1.17      225  |   -0.59 2263 |   -0.59 2266 |  -11.41 2650 |  UNC Greensboro
2412  Jae'Coby Osborne          =  -1.18      330  |   -0.87 2498 |   -0.30 1966 |   -7.98 2344 |  New Mexico St.
2413  Chudi Dioramma            =  -1.18      225  |   -0.73 2376 |   -0.44 2107 |   -2.68 1822 |  CSU Bakersfield
2414  Dalman Alexander          =  -1.18      244  |   -1.57 2961 |   +0.40 1228 |   -9.47 2486 |  Morehead St.
2415  Seifeldin Hendawy         =  -1.18      337  |   -0.15 1850 |   -1.03 2665 |  -10.58 2591 |  Winthrop
2416  Osiris Grady              =  -1.19      284  |   -1.13 2712 |   -0.05 1705 |   -9.14 2449 |  Sacramento St.
2417  Max Langenfeld            =  -1.19      324  |   -0.17 1876 |   -1.02 2653 |   -4.31 1981 |  Evansville
2418  TJ Johnson                =  -1.19      355  |   -0.55 2227 |   -0.64 2322 |   -4.19 1971 |  VMI
2419  Brandon Hardy             =  -1.19      342  |   -0.25 1956 |   -0.94 2599 |   -6.75 2224 |  Grambling
2420  Shadrak Lasu              =  -1.19      236  |   -1.68 3014 |   +0.49 1136 |   -9.33 2471 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Justin Burns              =  -1.19      169  |   -1.13 2706 |   -0.07 1718 |   -1.47 1721 |  Drake
2422  Adam Oumiddoch            =  -1.20      141  |   -0.10 1798 |   -1.10 2724 |   +2.30 1390 |  Villanova
2423  Belal El Shakery          =  -1.20      143  |   -0.03 1714 |   -1.17 2770 |  -19.64 3075 |  Oakland
2424  Da'Mori Lytch             =  -1.20      233  |   -0.08 1763 |   -1.12 2736 |   -4.06 1956 |  App State
2425  Jaylen Peterson           =  -1.21      373  |   -0.68 2338 |   -0.52 2201 |   -9.38 2477 |  Presbyterian
2426  Peter Da Cruz             =  -1.21      180  |   -1.85 3073 |   +0.64  992 |  -10.88 2618 |  Hampton
2427  Hunter Carter             =  -1.21      188  |   -1.13 2710 |   -0.08 1731 |  -11.30 2643 |  Nicholls
2428  Ousseynou Sambe           =  -1.21      172  |   -0.76 2399 |   -0.44 2109 |   -6.00 2153 |  UT Martin
2429  Yohann Sissoko            =  -1.21      127  |   -1.86 3078 |   +0.65  974 |   -8.52 2389 |  Long Beach St.
2430  Justin McCarter           =  -1.21      244  |   -0.27 1987 |   -0.94 2597 |   -9.41 2480 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Karon Boyd                =  -1.22      447  |   -0.47 2164 |   -0.75 2431 |   -7.70 2312 |  Mercer
2432  Jahki Howard              =  -1.22      340  |   +0.60 1117 |   -1.81 3093 |  -14.11 2823 |  LIU
2433  Hunter Te Ratana          =  -1.22      192  |   -1.08 2672 |   -0.14 1799 |  -18.13 3021 |  Mercyhurst
2434  Gediminas Alisas          =  -1.23      249  |   +0.35 1358 |   -1.58 2998 |   -3.41 1882 |  SFA
2435  Jaylon Johnson            =  -1.23      151  |   -1.39 2880 |   +0.17 1481 |  -12.29 2704 |  UNC Asheville
2436  Malachi Johnson           =  -1.23      305  |   -1.01 2618 |   -0.22 1877 |  -12.43 2713 |  Idaho St.
2437  Ben Ndour                 =  -1.23      248  |   -2.48 3218 |   +1.26  503 |  -20.53 3102 |  Florida A&M
2438  Sebastian Robinson        =  -1.23      226  |   +0.39 1322 |   -1.62 3025 |  -10.39 2568 |  A&M-Corpus Christi
2439  Kaidon Rayfield           =  -1.23      173  |   -1.34 2846 |   +0.11 1541 |  -12.49 2716 |  Northern Colo.
2440  Carson Smith              =  -1.23      115  |   +0.30 1407 |   -1.53 2978 |  -14.57 2856 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  JaVar Daniel              =  -1.24      117  |   -0.34 2035 |   -0.90 2566 |  -10.06 2537 |  Tarleton St.
2442  Sam Donald                =  -1.24      421  |   +0.14 1556 |   -1.38 2891 |   -7.62 2306 |  Bellarmine
2443  Ethan Greenberg           =  -1.24      233  |   +0.54 1174 |   -1.78 3079 |   -2.28 1793 |  Air Force
2444  Kenyon Goodin             =  -1.24      390  |   -1.08 2668 |   -0.16 1824 |   -7.74 2318 |  Bellarmine
2445  Sean Blake                =  -1.24      307  |   -1.33 2839 |   +0.08 1570 |   -9.25 2464 |  Ball St.
2446  Ja'Corey Lipkins          =  -1.24      293  |   -1.14 2714 |   -0.10 1757 |   -9.62 2504 |  UNC Asheville
2447  Gage Howard               =  -1.24      144  |   -0.93 2555 |   -0.32 1976 |  -13.93 2808 |  Loyola Maryland
2448  Ian Imegwu                =  -1.25      128  |   -0.51 2202 |   -0.74 2420 |   -8.68 2415 |  Cornell
2449  Ahmad Henderson II        =  -1.25      258  |   -2.43 3207 |   +1.18  557 |   +0.18 1564 |  UIC
2450  Deshaun Jackson Jr.       =  -1.26      341  |   -1.20 2761 |   -0.06 1711 |  -10.07 2538 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Carl Thompson III         =  -1.26      198  |   -0.85 2475 |   -0.41 2073 |   -9.36 2475 |  Purdue Fort Wayne
2452  Casey Jones               =  -1.26      146  |   -0.90 2527 |   -0.36 2013 |   -9.50 2491 |  Washington St.
2453  Jinup Dobuol              =  -1.26      150  |   -1.70 3017 |   +0.44 1187 |  -13.62 2787 |  Monmouth
2454  Kevin Kearney             =  -1.27      133  |   -0.47 2162 |   -0.80 2474 |  -12.85 2734 |  Manhattan
2455  Carmelo Adkins            =  -1.27      370  |   -0.50 2187 |   -0.77 2444 |   -0.78 1651 |  Rice
2456  Jordyn Kee                =  -1.27      172  |   -1.46 2912 |   +0.19 1452 |  -12.11 2692 |  Radford
2457  Kheni Briggs              =  -1.27      137  |   -0.53 2220 |   -0.74 2422 |  -17.52 3000 |  New Haven
2458  Kjay Bradley              =  -1.27      317  |   -0.86 2490 |   -0.41 2072 |   -1.28 1706 |  CSU Bakersfield
2459  Jalen Kampen              =  -1.27      215  |   -0.38 2076 |   -0.90 2561 |  -11.34 2646 |  Central Mich.
2460  Omer Hamama               =  -1.27      170  |   -0.21 1925 |   -1.06 2696 |  -12.20 2699 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Junseok Yeo               =  -1.28      254  |   -1.98 3127 |   +0.70  932 |   +4.11 1228 |  Seattle U
2462  Lyndell Buckingham Jr.    =  -1.28      196  |   -0.07 1747 |   -1.21 2799 |  -17.71 3007 |  Jacksonville
2463  Trey Pettigrew            =  -1.28      170  |   -1.09 2681 |   -0.19 1847 |  -17.84 3012 |  Morgan St.
2464  Hunter Vaughn             =  -1.28      175  |   -1.23 2778 |   -0.05 1704 |   -9.13 2448 |  Western Ill.
2465  Robert Cowherd            =  -1.29      284  |   -0.82 2446 |   -0.46 2127 |  -16.64 2968 |  ULM
2466  Daivion Traylor           =  -1.29      239  |   -0.29 1997 |   -1.00 2641 |  -13.07 2757 |  Western Ill.
2467  Larry Hughes II           =  -1.29      275  |   -1.47 2915 |   +0.19 1458 |  -10.18 2548 |  Sacramento St.
2468  Anthony Isaac Jr.         =  -1.29      283  |   -0.92 2546 |   -0.37 2016 |   -9.07 2443 |  Purdue Fort Wayne
2469  Eric Mejia                =  -1.29      144  |   -0.82 2447 |   -0.47 2133 |   -7.77 2321 |  Fairfield
2470  Cole Scherer              =  -1.29      281  |   -2.00 3132 |   +0.71  928 |  -11.25 2639 |  Eastern Wash.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Drew Haffner              =  -1.29      178  |   -0.15 1859 |   -1.14 2751 |   -6.82 2231 |  Abilene Christian
2472  Mekhi Fitts               =  -1.30      287  |   -1.28 2806 |   -0.02 1669 |   -9.80 2516 |  Grambling
2473  Alex Chaikin              =  -1.30      216  |   +0.81  932 |   -2.11 3167 |   -9.58 2498 |  UC San Diego
2474  Edouard Benoit            =  -1.30      299  |   -0.28 1995 |   -1.02 2657 |   -6.85 2235 |  Lehigh
2475  Anthony Parker            =  -1.30      359  |   -1.30 2826 |   -0.00 1656 |   -8.64 2410 |  Delaware St.
2476  Jalen Harper              =  -1.30      168  |   +0.09 1598 |   -1.40 2902 |   +0.75 1513 |  Rhode Island
2477  Quante Berry              =  -1.30      382  |   +0.59 1124 |   -1.89 3111 |   +0.08 1570 |  Lamar University
2478  Omer Suljanovic           =  -1.31      143  |   +0.11 1583 |   -1.41 2915 |   -2.00 1768 |  UC Davis
2479  Will Shortt               =  -1.31      201  |   -0.86 2484 |   -0.45 2116 |   -9.75 2512 |  Northern Ky.
2480  Samu Adler                =  -1.31      293  |   -1.49 2932 |   +0.18 1459 |   +0.97 1491 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Tyler Thompson            =  -1.31      299  |   -1.05 2647 |   -0.26 1923 |   -9.90 2526 |  Montana
2482  Jace Posey                =  -1.31      361  |   -0.14 1838 |   -1.17 2771 |   -6.49 2200 |  UTRGV
2483  Andre Mills               =  -1.31      252  |   -0.34 2041 |   -0.97 2623 |   +1.10 1484 |  Maryland
2484  Gianni Cobb               =  -1.32      349  |   -1.96 3113 |   +0.64  994 |   -6.18 2165 |  SIUE
2485  Garrett Shoemaker         =  -1.32      310  |   +1.04  775 |   -2.36 3212 |  -12.01 2687 |  Southeastern La.
2486  Niko Abusara              =  -1.32      213  |   -0.32 2017 |   -1.00 2645 |   -6.10 2161 |  Dartmouth
2487  Tanner Cuff               =  -1.32      228  |   -0.67 2327 |   -0.65 2335 |   +0.35 1548 |  Hawaii
2488  Brady Kennison            =  -1.33      126  |   -0.14 1834 |   -1.19 2785 |  -10.69 2603 |  Idaho
2489  Cam Cole                  =  -1.33      334  |   -1.84 3070 |   +0.52 1104 |   -9.22 2460 |  Navy
2490  Binael Basil              =  -1.33      197  |   -1.16 2728 |   -0.18 1835 |  -12.54 2721 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Tristan Gross             =  -1.34      349  |   -1.71 3023 |   +0.37 1246 |  -10.07 2540 |  Radford
2492  Maleek Arington           =  -1.34      242  |   -0.21 1926 |   -1.13 2741 |   +3.68 1260 |  Seattle U
2493  Dawson Baker              =  -1.34      110  |   -1.16 2731 |   -0.18 1843 |   +5.41 1097 |  BYU
2494  Alex Godley               =  -1.34      322  |   -0.31 2012 |   -1.03 2666 |   -8.16 2357 |  West Florida
2495  Villiam Garcia Adsten     =  -1.35      153  |   -1.83 3066 |   +0.49 1139 |  -13.33 2770 |  Maine
2496  Kollin Tolbert            =  -1.35      110  |   -0.72 2364 |   -0.63 2312 |  -19.89 3081 |  East Texas A&M
2497  Kevin McCarthy            =  -1.35      229  |   +0.25 1446 |   -1.60 3015 |  -10.57 2590 |  Army West Point
2498  Ebenezer Ogoh             =  -1.35      118  |   -1.04 2642 |   -0.31 1969 |  -24.43 3174 |  UMES
2499  Austin Ball               =  -1.35      262  |   -1.27 2797 |   -0.08 1738 |   -9.90 2528 |  Eastern Ky.
2500  Alex Cotton               =  -1.35      262  |   -1.58 2967 |   +0.23 1417 |   -4.52 2010 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Anthony Robinson          =  -1.36      318  |   +0.47 1237 |   -1.82 3096 |   +1.73 1434 |  Pepperdine
2502  Nassim Mashhour           =  -1.36      478  |   +0.32 1384 |   -1.68 3049 |  -16.49 2960 |  Oakland
2503  Ray Cuevas                =  -1.36      229  |   -2.90 3250 |   +1.54  349 |   -5.28 2092 |  Brown
2504  Mike Evbagharu            =  -1.36      303  |   -0.15 1846 |   -1.21 2803 |  -10.86 2616 |  North Ala.
2505  Fontaine Williams, Jr.    =  -1.36      357  |   -0.71 2356 |   -0.65 2337 |  -10.10 2542 |  Southeast Mo. St.
2506  Marcus Banks              =  -1.36      349  |   -0.96 2577 |   -0.41 2070 |  -11.47 2652 |  The Citadel
2507  Jacob Taylor              =  -1.37      398  |   -1.47 2916 |   +0.11 1549 |   -4.60 2017 |  Charleston So.
2508  Abdullah Amzil            =  -1.37      212  |   -1.10 2686 |   -0.27 1929 |  -13.61 2786 |  Loyola Maryland
2509  Noah Collier              =  -1.37      310  |   -0.52 2207 |   -0.85 2523 |   -7.13 2259 |  La Salle
2510  Jess Esso Essis           =  -1.37      351  |   -0.83 2459 |   -0.54 2215 |   -9.55 2495 |  Cal Poly


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Dwayne Wimbley, Jr.       =  -1.37      395  |   -1.53 2945 |   +0.16 1490 |   -2.30 1797 |  Massachusetts
2512  Cameron McNamee           =  -1.37      275  |   +0.36 1346 |   -1.74 3067 |   -3.87 1934 |  Dartmouth
2513  De'Undrae Perteete        =  -1.38      240  |   -1.37 2867 |   -0.01 1659 |   -7.82 2327 |  UC Riverside
2514  Kevin de Kovachich        =  -1.38      127  |   -1.13 2709 |   -0.25 1911 |   -9.07 2444 |  Middle Tenn.
2515  Mobi Ikegwuruka           =  -1.38      180  |   -0.34 2044 |   -1.04 2674 |   -9.18 2455 |  Troy
2516  Chip Brunt                =  -1.39      108  |   -1.36 2854 |   -0.03 1684 |  -23.37 3155 |  Jackson St.
2517  Tom Beattie               =  -1.39      209  |   +0.19 1513 |   -1.58 2996 |   -8.56 2395 |  UC San Diego
2518  Will Mortimore            =  -1.39      165  |   +0.15 1547 |   -1.54 2983 |   -5.81 2142 |  Col. of Charleston
2519  Clarence Payia            =  -1.39      115  |   -0.57 2246 |   -0.83 2498 |  -14.22 2834 |  Green Bay
2520  Cam McDaniels             =  -1.39      242  |   -0.36 2060 |   -1.03 2667 |   +2.31 1389 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Junior Sileu              =  -1.40      106  |   -0.83 2457 |   -0.57 2246 |  -19.65 3076 |  Nicholls
2522  CJ Jones                  =  -1.40      430  |   -1.68 3010 |   +0.28 1376 |   -1.21 1697 |  Pacific
2523  Oswin Erhunmwunse         =  -1.40      209  |   -1.03 2630 |   -0.37 2018 |   +0.31 1552 |  Creighton
2524  Rashaad Williams          =  -1.40      291  |   -0.98 2589 |   -0.43 2086 |   -4.39 1992 |  Ga. Southern
2525  Kendrick De Luna          =  -1.40      211  |   -1.46 2908 |   +0.05 1600 |   -3.61 1908 |  Cal St. Fullerton
2526  Christian Jones           =  -1.41      371  |   -0.42 2118 |   -0.99 2633 |   -4.53 2011 |  UMass Lowell
2527  Bukky Oboye               =  -1.41      240  |   +0.09 1596 |   -1.50 2960 |   +6.91  948 |  Auburn
2528  Justin Menard             =  -1.41      248  |   -0.68 2337 |   -0.73 2414 |   -2.27 1791 |  Colorado St.
2529  Patrick McDonough         =  -1.41      105  |   -0.89 2516 |   -0.52 2192 |   -9.90 2529 |  Army West Point
2530  Cam Gillus                =  -1.41      461  |   -2.02 3135 |   +0.60 1022 |   -2.15 1781 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Zach Matulu               =  -1.41      373  |   -0.35 2045 |   -1.07 2701 |   -9.66 2505 |  UAlbany
2532  Makhai Valentine          =  -1.42      331  |   -0.94 2564 |   -0.48 2146 |   +7.74  871 |  George Mason
2533  Dehrio McCaskill          =  -1.42      252  |   -1.07 2658 |   -0.35 2006 |   -7.47 2289 |  SIUE
2534  Makai Kvamme              =  -1.42      357  |   -0.42 2123 |   -1.00 2643 |  -10.76 2612 |  Western Ill.
2535  Baasil Saunders           =  -1.42      315  |   -1.79 3053 |   +0.37 1255 |  -15.35 2898 |  Coppin St.
2536  Collin Kuhl               =  -1.42      286  |   +0.44 1262 |   -1.86 3105 |  -16.54 2963 |  Stetson
2537  Rich Brisco               =  -1.42      326  |   -1.21 2771 |   -0.21 1873 |  -14.93 2877 |  Rider
2538  Jalik Dunkley             =  -1.43      338  |   -0.65 2309 |   -0.77 2449 |  -11.95 2684 |  Robert Morris
2539  Brock Scholl              =  -1.43      164  |   -1.16 2735 |   -0.27 1927 |  -14.83 2869 |  Omaha
2540  Jordan Cain               =  -1.43      111  |   -1.91 3094 |   +0.48 1144 |  -13.81 2797 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Bryce Adams               =  -1.44      132  |   -0.89 2514 |   -0.55 2223 |  -19.52 3067 |  South Carolina St.
2542  Mason Watkins             =  -1.44      379  |   -2.07 3151 |   +0.63 1003 |   -9.29 2465 |  North Florida
2543  Greyson Uelmen            =  -1.44      386  |   -0.19 1892 |   -1.25 2824 |   -7.59 2301 |  UNI
2544  Grayson Bennett           =  -1.44      108  |   +0.34 1369 |   -1.78 3080 |   -4.88 2044 |  Arkansas St.
2545  Braden Housley            =  -1.44      254  |   -0.55 2232 |   -0.89 2557 |   -4.23 1972 |  Utah Valley
2546  Ethan Duncan              =  -1.44      262  |   -0.78 2414 |   -0.67 2356 |   -8.85 2426 |  California Baptist
2547  Treysen Eaglestaff        =  -1.45      201  |   -0.11 1808 |   -1.33 2867 |   -9.42 2483 |  UC San Diego
2548  Rickey Paulding III       =  -1.45      143  |   -1.36 2851 |   -0.09 1745 |   -9.80 2517 |  Drexel
2549  Phoenix Gill              =  -1.45      271  |   -1.20 2759 |   -0.25 1908 |   -6.21 2170 |  Northwestern
2550  Hermann Koffi             =  -1.45      127  |   -0.52 2209 |   -0.93 2591 |   -8.38 2375 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Babacar Sane              =  -1.45      160  |   -0.22 1932 |   -1.23 2815 |   +2.00 1416 |  St. John's (NY)
2552  Aidan Braccia             =  -1.45      133  |   -0.89 2518 |   -0.56 2238 |   -5.22 2082 |  San Francisco
2553  Travis Torain             =  -1.45      404  |   +0.35 1359 |   -1.81 3090 |  -12.48 2715 |  FDU
2554  Isaiah Campbell-Finch     =  -1.45      206  |   -0.65 2303 |   -0.81 2479 |   -7.71 2315 |  Samford
2555  Travelle Bryson           =  -1.46      163  |   -0.44 2138 |   -1.02 2656 |  -13.10 2758 |  Western Caro.
2556  Chamberlain Burgess       =  -1.47      269  |   -1.10 2690 |   -0.36 2015 |  -14.25 2836 |  Weber St.
2557  Kaan Onat                 =  -1.47      193  |   -1.35 2848 |   -0.12 1775 |   -5.13 2071 |  UT Martin
2558  Jerry Ashley Jr.          =  -1.47      297  |   -1.03 2637 |   -0.44 2099 |   -8.70 2417 |  Navy
2559  Andrin Njock              =  -1.47      111  |   -0.90 2529 |   -0.57 2248 |   -9.16 2451 |  App State
2560  Stephen Williams          =  -1.47      334  |   +0.45 1247 |   -1.93 3124 |   -5.59 2123 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Langston Hackworth        =  -1.47      113  |   -0.66 2314 |   -0.82 2489 |  -15.50 2905 |  Presbyterian
2562  Halon Rawlins             =  -1.48      294  |   -0.93 2560 |   -0.54 2219 |   -2.44 1806 |  Fairfield
2563  Will Lovings-Watts        =  -1.48      359  |   +0.56 1141 |   -2.04 3151 |  -13.96 2811 |  Chicago St.
2564  Adrian Petkovic           =  -1.48      186  |   -0.47 2165 |   -1.01 2652 |   -6.46 2197 |  Drexel
2565  Kam Martin                =  -1.48      390  |   -0.30 2001 |   -1.19 2782 |   -6.55 2205 |  Denver
2566  Brandin Cummings          =  -1.48      176  |   -0.43 2125 |   -1.06 2694 |   -4.84 2038 |  Memphis
2567  JT Rock                   =  -1.49      112  |   -0.40 2100 |   -1.09 2717 |   -9.19 2458 |  Kansas St.
2568  Zion Wilburn              =  -1.49      159  |   -0.69 2347 |   -0.80 2473 |   -4.56 2012 |  Georgia St.
2569  Anthony Finkley           =  -1.49      307  |   -1.06 2653 |   -0.44 2101 |   -8.25 2367 |  La Salle
2570  Thomas Duchamp            =  -1.50      246  |   -1.58 2962 |   +0.08 1578 |  -12.93 2740 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Arius Alijosius           =  -1.50      313  |   -1.94 3104 |   +0.44 1191 |  -12.13 2693 |  Holy Cross
2572  Yohandry Ortiz            =  -1.50      157  |   -0.26 1967 |   -1.24 2821 |  -19.16 3056 |  LSU New Orleans
2573  Jaden Newell              =  -1.50      148  |   -0.19 1898 |   -1.31 2859 |  -21.97 3131 |  Jacksonville
2574  Iverson King              =  -1.50      179  |   -0.46 2154 |   -1.04 2678 |  -10.71 2605 |  Presbyterian
2575  Antonio Shannon           =  -1.51      221  |   -0.26 1972 |   -1.24 2818 |   -8.60 2399 |  Grambling
2576  Isaiah Dorceus            =  -1.51      200  |   -0.93 2563 |   -0.57 2252 |  -16.30 2949 |  Milwaukee
2577  Isaiah Manning            =  -1.51      246  |   -1.49 2924 |   -0.02 1675 |   -9.89 2525 |  Western Caro.
2578  Ryan Zan                  =  -1.51      418  |   -0.84 2464 |   -0.67 2358 |   -7.27 2276 |  New Hampshire
2579  Trey Perry                =  -1.51      418  |   -0.83 2455 |   -0.69 2380 |   -7.14 2262 |  Coastal Carolina
2580  Elton Smith               =  -1.51      128  |   -0.89 2511 |   -0.63 2308 |   -8.44 2380 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Leandro Gysel             =  -1.51      309  |   -1.35 2850 |   -0.16 1827 |  -11.80 2671 |  Le Moyne
2582  Jaquan Johnson            =  -1.52      233  |   -0.81 2435 |   -0.71 2392 |   +8.26  829 |  Iowa St.
2583  Najimi George             =  -1.52      137  |   -0.84 2468 |   -0.67 2362 |  -10.38 2567 |  Samford
2584  Teshaun Steele            =  -1.52      407  |   -1.37 2863 |   -0.15 1816 |  -13.47 2779 |  New Haven
2585  Randall Pettus II         =  -1.52      372  |   -0.63 2294 |   -0.89 2555 |   -7.73 2316 |  Elon
2586  Mateo Esmeraldo           =  -1.52      529  |   +0.08 1611 |   -1.60 3017 |   -8.15 2356 |  Lipscomb
2587  Davee Flowers             =  -1.52      166  |   -0.22 1931 |   -1.30 2854 |  -15.61 2909 |  Western Ill.
2588  Jamias Ferere             =  -1.52      220  |   +0.67 1040 |   -2.20 3186 |  -17.17 2988 |  Gardner-Webb
2589  Kaiden Myers              =  -1.53      141  |   -0.46 2158 |   -1.07 2699 |   -4.66 2020 |  Rice
2590  Jaylen Cross              =  -1.53      402  |   -0.01 1696 |   -1.52 2972 |   -6.24 2177 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Jael Martin               =  -1.53      256  |   -0.81 2434 |   -0.72 2409 |   -5.37 2099 |  CSUN
2592  AJ Abrams                 =  -1.53      293  |   -1.19 2753 |   -0.34 1997 |  -26.02 3200 |  Mississippi Val.
2593  Malek Archie              =  -1.53      153  |   -0.89 2521 |   -0.64 2320 |  -18.33 3031 |  Lindenwood
2594  Adam Boyd                 =  -1.53      350  |   -1.12 2700 |   -0.41 2071 |   -0.35 1614 |  Louisiana Tech
2595  Camaren Sparrow           =  -1.54      410  |   -1.58 2966 |   +0.05 1609 |  -14.84 2871 |  Coppin St.
2596  Kyle Pock                 =  -1.54      110  |   -0.82 2443 |   -0.72 2401 |  -12.29 2703 |  UNI
2597  Mohamed Diakite           =  -1.54      421  |   +0.55 1162 |   -2.08 3162 |  -11.68 2662 |  East Texas A&M
2598  Will Feagles              =  -1.54      161  |   -0.07 1748 |   -1.47 2942 |   -4.93 2050 |  William & Mary
2599  N'famara Dabo             =  -1.54      357  |   -1.32 2836 |   -0.21 1875 |   -2.58 1815 |  Brown
2600  Noah Amenhauser           =  -1.54      252  |   -0.14 1840 |   -1.40 2903 |  -10.31 2558 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Tony Duckett              =  -1.54      329  |   -0.20 1911 |   -1.34 2869 |   -6.71 2220 |  UC Riverside
2602  Nehemiah Reedus           =  -1.54      136  |   -1.67 3005 |   +0.13 1525 |  -17.98 3015 |  Delaware St.
2603  PJ Farmer                 =  -1.54      232  |   -0.19 1903 |   -1.35 2878 |   -9.81 2519 |  Southeast Mo. St.
2604  Ashton Walker             =  -1.54      394  |   -1.55 2949 |   +0.01 1649 |  -10.56 2587 |  Monmouth
2605  Justin Payne              =  -1.54      111  |   -1.25 2789 |   -0.29 1949 |  -18.09 3018 |  Morehead St.
2606  Chris Walker              =  -1.54      330  |   -1.16 2730 |   -0.39 2047 |  -15.04 2887 |  Norfolk St.
2607  D'Andre Harrison          =  -1.55      231  |   -0.99 2600 |   -0.56 2242 |  -13.83 2799 |  Loyola Maryland
2608  Brendan Johnson           =  -1.56      506  |   -0.83 2454 |   -0.73 2415 |  -15.43 2901 |  Coppin St.
2609  Semaj Carter              =  -1.56      127  |   -0.86 2489 |   -0.70 2387 |  -16.80 2974 |  Montana
2610  Lance Carr                =  -1.56      285  |   -1.86 3076 |   +0.30 1349 |  -16.92 2977 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Curtis Stinson Jr.        =  -1.56      311  |   -1.01 2622 |   -0.55 2222 |  -14.85 2872 |  Cleveland St.
2612  Malik Johnson             =  -1.56      114  |   -0.51 2201 |   -1.05 2686 |  -17.72 3009 |  Idaho St.
2613  Rajan Roberts             =  -1.56      181  |   -0.22 1930 |   -1.34 2874 |   -1.13 1689 |  Valparaiso
2614  Malachi Brown             =  -1.57      297  |   -1.23 2774 |   -0.34 1995 |   -9.87 2523 |  Western Caro.
2615  Mason Blackwood           =  -1.57      209  |   -1.05 2646 |   -0.52 2199 |   -1.10 1686 |  St. Bonaventure
2616  Andre Ngomabie            =  -1.58      162  |   -1.18 2744 |   -0.40 2060 |  -11.90 2681 |  South Carolina St.
2617  Aidan Able                =  -1.58      402  |   -1.36 2858 |   -0.22 1878 |  -11.96 2685 |  UMBC
2618  Vinny Sigona              =  -1.58      261  |   -0.67 2326 |   -0.91 2572 |  -18.82 3048 |  Canisius
2619  Corey Caulker             =  -1.59      313  |   -0.15 1851 |   -1.43 2925 |   -2.12 1777 |  FIU
2620  Eltramon Smith            =  -1.59      409  |   -0.31 2011 |   -1.27 2838 |   -4.91 2048 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Isaiah Carroll            =  -1.59      153  |   -1.49 2923 |   -0.10 1756 |   -8.64 2409 |  Penn
2622  Landren Blocker           =  -1.59      185  |   -1.37 2864 |   -0.22 1884 |  -14.39 2847 |  Southeast Mo. St.
2623  Jordan Mathews            =  -1.59      181  |   -1.28 2804 |   -0.31 1974 |  -13.48 2780 |  Saint Peter's
2624  Bobby Cannon              =  -1.60      214  |   -0.76 2395 |   -0.84 2509 |  -28.18 3219 |  Alcorn
2625  Saxton Simley             =  -1.60      191  |   -1.23 2775 |   -0.37 2030 |   -6.67 2217 |  N.C. A&T
2626  Antoine Shannon           =  -1.60      152  |   -0.98 2592 |   -0.62 2304 |  -14.43 2851 |  Grambling
2627  Jayden Wright             =  -1.60      268  |   -0.58 2258 |   -1.02 2662 |  -17.43 2999 |  Eastern Ill.
2628  Chol Machot               =  -1.60      172  |   -1.46 2909 |   -0.14 1805 |   -1.66 1746 |  Georgetown
2629  Jaiden Feroah             =  -1.61      391  |   -0.93 2559 |   -0.68 2365 |  -13.45 2778 |  Southern Utah
2630  Armonii Benjamin          =  -1.61      106  |   -0.77 2406 |   -0.84 2507 |  -29.83 3232 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Ryan Bewley               =  -1.61      223  |   -1.11 2692 |   -0.50 2169 |  -17.55 3001 |  LIU
2632  Wyatt Triestman           =  -1.61      154  |   -1.88 3083 |   +0.28 1384 |  -13.24 2765 |  Maine
2633  Brett Wright              =  -1.61      220  |   -0.09 1780 |   -1.52 2968 |  -10.24 2551 |  Long Beach St.
2634  Alfredo Addesa            =  -1.61      116  |   -0.41 2107 |   -1.20 2792 |  -14.96 2882 |  Lehigh
2635  Doyel Cockrill III        =  -1.61      350  |   -1.01 2621 |   -0.60 2283 |  -11.78 2670 |  Nicholls
2636  Christian Barnes          =  -1.61      136  |   -0.85 2482 |   -0.76 2436 |  -18.00 3016 |  South Carolina St.
2637  Matar Diop                =  -1.62      121  |   -1.00 2607 |   -0.62 2302 |  -20.41 3098 |  Lindenwood
2638  T'Johnn Brown             =  -1.62      149  |   -0.85 2481 |   -0.77 2447 |  -11.91 2682 |  UTRGV
2639  Ryan Tolliver             =  -1.62      206  |   -0.85 2469 |   -0.78 2458 |  -10.69 2602 |  Northern Ky.
2640  Stef van Bussel           =  -1.63      242  |   -1.24 2782 |   -0.39 2046 |   -8.02 2349 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Deuce Jones               =  -1.63      381  |   -0.67 2333 |   -0.95 2605 |   -2.90 1844 |  UAB
2642  Eze Wali                  =  -1.63      306  |   -0.28 1990 |   -1.35 2879 |   -7.67 2309 |  West Florida
2643  Logan Threatt             =  -1.63      156  |   -0.55 2231 |   -1.08 2706 |  -11.07 2631 |  Denver
2644  Eddie Placer              =  -1.63      346  |   +0.30 1408 |   -1.93 3125 |   -8.27 2368 |  North Florida
2645  Cam Lowe                  =  -1.63      370  |   +1.62  435 |   -3.25 3270 |   -8.31 2371 |  Wofford
2646  Justin Redmond            =  -1.64      384  |   -0.78 2416 |   -0.86 2528 |  -11.88 2680 |  West Ga.
2647  Daniil Glazkov            =  -1.64      113  |   -1.52 2939 |   -0.12 1774 |  -13.89 2805 |  Vermont
2648  Steven Reynolds III       =  -1.64      243  |   -1.18 2742 |   -0.46 2131 |  -10.95 2625 |  California Baptist
2649  Christian Thompson        =  -1.64      188  |   -1.89 3085 |   +0.25 1404 |  -13.87 2804 |  Missouri St.
2650  Daeshun Ruffin            =  -1.64      270  |   -2.08 3154 |   +0.43 1194 |  -25.29 3189 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Darius Carr               =  -1.65      157  |   -1.49 2929 |   -0.16 1819 |  -12.51 2720 |  UTRGV
2652  Zion Stanford             =  -1.65      348  |   -1.16 2732 |   -0.49 2161 |   -1.15 1691 |  Towson
2653  Deke Thompson             =  -1.65      356  |   -0.92 2544 |   -0.73 2412 |  -11.68 2661 |  Omaha
2654  AJ Patterson              =  -1.65      189  |   -0.96 2586 |   -0.69 2379 |   -4.85 2040 |  Air Force
2655  Martins Kilups            =  -1.65      150  |   +0.08 1617 |   -1.73 3064 |  -14.38 2846 |  Oral Roberts
2656  Rayzhon Bergersen         =  -1.65      172  |   -1.13 2703 |   -0.53 2206 |   +1.12 1481 |  Boise St.
2657  Latif Diouf               =  -1.66      255  |   -0.58 2255 |   -1.08 2707 |   -3.63 1912 |  Kent St.
2658  Griffin Barrouk           =  -1.66      410  |   +0.99  812 |   -2.64 3252 |   -8.63 2407 |  Sacred Heart
2659  Desmond Williams          =  -1.66      124  |   -1.06 2656 |   -0.59 2275 |  -10.60 2593 |  South Alabama
2660  TJ.COPE                   =  -1.66      296  |   -1.43 2896 |   -0.22 1890 |   -7.50 2292 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Kam Wylie                 =  -1.66      164  |   -1.03 2633 |   -0.63 2311 |  -18.17 3024 |  Rider
2662  Jon Mani                  =  -1.67      301  |   -1.81 3059 |   +0.15 1507 |   -9.90 2527 |  UNC Greensboro
2663  Sublime Gbiegba           =  -1.67      200  |   -0.21 1924 |   -1.46 2940 |   -8.97 2438 |  Vermont
2664  RJ Smith                  =  -1.67      194  |   -1.82 3061 |   +0.15 1504 |  -11.21 2638 |  La Salle
2665  Marquintez Dixon          =  -1.67      159  |   -0.91 2531 |   -0.76 2442 |  -21.77 3127 |  Alabama St.
2666  Darryl Simmons II         =  -1.67      122  |   -1.01 2620 |   -0.66 2349 |   -3.57 1902 |  Villanova
2667  Chris Morgan              =  -1.68      203  |   -1.02 2629 |   -0.66 2339 |  -10.91 2620 |  Purdue Fort Wayne
2668  Louis Bond                =  -1.68      489  |   +0.43 1268 |   -2.11 3168 |   -6.38 2186 |  Northeastern
2669  Damarion Bonds            =  -1.68      215  |   -0.93 2562 |   -0.75 2428 |  -20.99 3113 |  Alabama St.
2670  Amont'e Allen-Johnson     =  -1.68      347  |   -0.29 1996 |   -1.39 2897 |  -10.75 2609 |  USC Upstate


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Kade Speckman             =  -1.68      139  |   -1.60 2974 |   -0.09 1742 |  -15.81 2925 |  Indiana St.
2672  Jeremiah Hammond          =  -1.68      237  |   +0.21 1487 |   -1.90 3114 |  -12.96 2742 |  Northern Colo.
2673  Joe Hurlburt              =  -1.68      336  |   -0.09 1790 |   -1.59 3005 |  -13.00 2750 |  The Citadel
2674  Antoine Almuttar          =  -1.69      312  |   -0.60 2273 |   -1.08 2713 |   -8.59 2398 |  Northwestern St.
2675  Marcus Eaves              =  -1.69      218  |   +0.48 1231 |   -2.16 3182 |  -11.73 2665 |  Southeast Mo. St.
2676  Ahmed Nedal Abdelrahman   =  -1.69      194  |   -0.09 1788 |   -1.59 3006 |  -21.87 3128 |  Texas Southern
2677  David Simonovic           =  -1.69      246  |   +0.25 1448 |   -1.94 3131 |   -7.56 2298 |  Drexel
2678  Ismail Habib              =  -1.69      438  |   -1.34 2843 |   -0.36 2010 |  -15.81 2924 |  UIW
2679  Jon Carroll               =  -1.70      382  |   -0.66 2315 |   -1.05 2684 |   -3.10 1862 |  Drake
2680  Jasir Rencher             =  -1.71      118  |   -1.12 2697 |   -0.59 2272 |   -5.63 2127 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Jack Smiley               =  -1.71      359  |   -0.43 2132 |   -1.28 2839 |   -4.40 1995 |  Belmont
2682  Kyle Grill                =  -1.71      155  |   -2.05 3146 |   +0.34 1306 |   -8.52 2390 |  Bradley
2683  Cian Medley               =  -1.71      441  |   -1.28 2808 |   -0.43 2087 |   -4.28 1978 |  East Carolina
2684  Seth Brown                =  -1.71      315  |   -1.59 2970 |   -0.13 1784 |  -17.55 3002 |  Gardner-Webb
2685  Yaniel Rivera             =  -1.71      328  |   -1.74 3030 |   +0.02 1634 |   -6.16 2164 |  Abilene Christian
2686  Cam Ryans                 =  -1.72      368  |   -1.05 2650 |   -0.66 2354 |   -7.59 2302 |  Austin Peay
2687  Malik Olafioye            =  -1.72      162  |   -1.16 2733 |   -0.56 2232 |  -16.34 2951 |  Chicago St.
2688  Christian Winborne        =  -1.72      199  |   -0.37 2073 |   -1.34 2873 |  -12.39 2710 |  Nicholls
2689  Chris Lockett Jr.         =  -1.72      409  |   -0.64 2301 |   -1.08 2705 |   -6.00 2152 |  Jacksonville St.
2690  Jaelon Germany            =  -1.72      351  |   -1.11 2693 |   -0.61 2290 |  -13.12 2759 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Delyle Williams           =  -1.72      247  |   -0.87 2497 |   -0.85 2524 |  -21.71 3125 |  Jackson St.
2692  Robert Hinton             =  -1.72      362  |   -0.52 2208 |   -1.20 2795 |   -9.74 2511 |  Harvard
2693  Mason Porter-Brown        =  -1.72      211  |   -0.91 2535 |   -0.81 2485 |   -7.94 2342 |  Fla. Atlantic
2694  Parby Kabamba             =  -1.72      143  |   -0.60 2271 |   -1.13 2742 |  -14.10 2822 |  Radford
2695  Xander Alarie             =  -1.73      228  |   -1.01 2615 |   -0.72 2405 |   -7.54 2295 |  Bradley
2696  Melvin Bell Jr.           =  -1.73      415  |   +0.41 1294 |   -2.14 3179 |   -8.28 2369 |  North Dakota St.
2697  Kenneth Chime             =  -1.73      384  |   -0.43 2129 |   -1.30 2852 |  -12.88 2736 |  West Ga.
2698  Robbie Long III           =  -1.74      243  |   -1.23 2777 |   -0.50 2176 |  -12.03 2689 |  Loyola Maryland
2699  Easton Reagan             =  -1.74      282  |   -1.80 3055 |   +0.05 1597 |   -8.64 2411 |  UC Riverside
2700  Johann Pautsch            =  -1.75      201  |   -0.31 2010 |   -1.44 2929 |  -14.94 2879 |  Southern Ind.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Eli Pippins               =  -1.75      374  |   -1.49 2926 |   -0.26 1919 |  -25.46 3193 |  Mississippi Val.
2702  Bryce Eaton               =  -1.75      314  |   -1.94 3105 |   +0.19 1455 |   -9.31 2469 |  Saint Peter's
2703  Yvens Paul                =  -1.76      191  |   -0.65 2308 |   -1.11 2725 |  -14.93 2876 |  Eastern Ky.
2704  Michael Montano           =  -1.76      150  |   -0.54 2226 |   -1.21 2805 |  -19.53 3068 |  Southern Miss.
2705  Akira Jacobs              =  -1.76      247  |   -0.19 1895 |   -1.57 2992 |   -0.05 1586 |  Fordham
2706  Ben Eisendrath            =  -1.76      326  |   -0.73 2377 |   -1.03 2663 |   -9.59 2499 |  Harvard
2707  Joshua Ingram             =  -1.76      334  |   -0.37 2070 |   -1.39 2900 |   -7.94 2339 |  Lehigh
2708  Gabrielius Bubnys         =  -1.76      169  |   -0.01 1699 |   -1.75 3072 |   -8.31 2372 |  UT Martin
2709  Duor Duor                 =  -1.76      236  |   -1.18 2746 |   -0.58 2262 |  -18.65 3043 |  N.C. Central
2710  Darius Kane               =  -1.76      262  |   -1.26 2795 |   -0.50 2170 |  -18.99 3054 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Kaleb Siler               =  -1.77      215  |   -1.41 2887 |   -0.35 2008 |   -7.81 2326 |  Middle Tenn.
2712  Courtney Wallace          =  -1.77      287  |   -1.37 2862 |   -0.40 2063 |   -9.38 2478 |  Yale
2713  Miles Klapper             =  -1.77      355  |   +0.50 1209 |   -2.27 3198 |   -5.92 2148 |  Idaho
2714  Wilguens Junior Exacte    =  -1.77      386  |   -0.79 2424 |   -0.98 2630 |  -12.44 2714 |  Mount St. Mary's
2715  KJ Greene                 =  -1.77      463  |   -0.61 2279 |   -1.16 2761 |   -1.60 1735 |  Tulane
2716  Tyler Wagner              =  -1.77      233  |   -0.62 2280 |   -1.16 2759 |  -11.82 2674 |  North Dakota
2717  Redd Thompson Jr.         =  -1.77      437  |   -0.85 2479 |   -0.92 2584 |  -11.73 2667 |  Mount St. Mary's
2718  Mark Brown                =  -1.77      349  |   -0.08 1770 |   -1.69 3056 |  -11.27 2641 |  Utah Tech
2719  Stephen Osei              =  -1.78      131  |   -1.48 2917 |   -0.30 1957 |  -18.92 3051 |  Monmouth
2720  Cam Estevez               =  -1.78      274  |   -1.72 3024 |   -0.06 1716 |  -19.50 3066 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  KHALI.HORTON              =  -1.78      116  |   -0.35 2049 |   -1.44 2927 |  -25.10 3184 |  Morgan St.
2722  Duane Thompson            =  -1.79      326  |   -0.87 2502 |   -0.91 2575 |  -10.56 2589 |  Bryant
2723  Leroy Kelly IV            =  -1.79      368  |   -1.28 2809 |   -0.50 2174 |   -5.75 2136 |  Tarleton St.
2724  Derek Edmond              =  -1.79      366  |   -1.81 3058 |   +0.02 1631 |  -10.82 2613 |  USC Upstate
2725  Jadin Collins-Roberts     =  -1.79      374  |   -2.07 3150 |   +0.28 1381 |   -8.51 2388 |  Marist
2726  Petar Ivancic             =  -1.79      151  |   -1.40 2883 |   -0.39 2049 |   -5.85 2146 |  CSU Bakersfield
2727  Jackson Furman            =  -1.79      363  |   -1.08 2667 |   -0.71 2399 |  -12.76 2730 |  Southeastern La.
2728  Joven Dulay               =  -1.80      147  |   -0.49 2179 |   -1.31 2857 |  -15.69 2917 |  Idaho St.
2729  Luke Soden                =  -1.80      332  |   +0.08 1610 |   -1.88 3108 |  -12.08 2690 |  Bucknell
2730  Jaylen Wharton            =  -1.80      140  |   -0.85 2471 |   -0.95 2603 |  -31.03 3238 |  Prairie View


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  John Awoke                =  -1.80      163  |   -0.32 2019 |   -1.48 2948 |  -13.27 2767 |  Morgan St.
2732  Aaron Sievert             =  -1.80      106  |   -1.23 2776 |   -0.58 2255 |  -13.56 2784 |  Lafayette
2733  Drew Harris               =  -1.80      320  |   -1.43 2893 |   -0.38 2036 |   -4.27 1976 |  Howard
2734  Mike Loughnane            =  -1.80      446  |   -0.15 1857 |   -1.65 3033 |   -6.84 2234 |  Northeastern
2735  Nasir Muhammad            =  -1.81      331  |   -1.55 2948 |   -0.26 1917 |   -8.21 2361 |  Delaware St.
2736  Vasean Allette            =  -1.81      247  |   -0.95 2570 |   -0.86 2532 |  -16.05 2932 |  LIU
2737  Reece Robinson            =  -1.81      205  |   -0.06 1739 |   -1.75 3075 |   -6.64 2215 |  North Texas
2738  K'Jei Parker              =  -1.81      180  |   -1.52 2940 |   -0.29 1953 |   -9.73 2510 |  Ball St.
2739  Sean Griffin              =  -1.82      149  |   -0.75 2386 |   -1.07 2700 |  -14.29 2843 |  Navy
2740  Reece Hagy                =  -1.82      105  |   -1.26 2790 |   -0.56 2237 |  -13.02 2751 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  James Evans Jr.           =  -1.82      128  |   -2.64 3231 |   +0.83  817 |  -15.83 2926 |  UC Riverside
2742  Jordyn Buchanan           =  -1.82      206  |   -1.68 3013 |   -0.14 1803 |   -7.37 2284 |  East Carolina
2743  Brandon McCreesh          =  -1.83      397  |   -1.69 3016 |   -0.14 1798 |  -17.22 2993 |  UIW
2744  Josiah Davis              =  -1.83      350  |   -1.26 2792 |   -0.57 2247 |   -4.68 2024 |  CSUN
2745  Jahni Summers             =  -1.83      355  |   -0.93 2554 |   -0.90 2564 |   -5.62 2125 |  South Dakota
2746  Max Green                 =  -1.83      316  |   -0.87 2501 |   -0.96 2613 |   -2.63 1819 |  Col. of Charleston
2747  Matheo Coffi              =  -1.84      364  |   -1.26 2793 |   -0.57 2251 |  -11.76 2668 |  NJIT
2748  Landyn Colyer             =  -1.84      224  |   -1.89 3086 |   +0.05 1595 |   -8.55 2392 |  Middle Tenn.
2749  Hunter Caldwell           =  -1.84      246  |   -0.65 2302 |   -1.20 2790 |  -12.87 2735 |  Northern Colo.
2750  Fidel Rotta               =  -1.84      260  |   -0.19 1901 |   -1.65 3035 |   -9.25 2462 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Quincy Allen              =  -1.84      347  |   -0.79 2426 |   -1.05 2688 |  -13.37 2772 |  Southeastern La.
2752  Sadiku Ibine Ayo          =  -1.85      230  |   -0.46 2161 |   -1.39 2895 |   -8.54 2391 |  Iona
2753  Isaiah Alexander          =  -1.86      400  |   -0.93 2553 |   -0.93 2590 |   -6.22 2173 |  West Florida
2754  Derrian Ford              =  -1.86      425  |   -0.26 1964 |   -1.60 3012 |   -3.16 1868 |  Temple
2755  Taj Bryant                =  -1.86      289  |   -2.97 3252 |   +1.11  611 |  -17.26 2995 |  Wagner
2756  Jah'Likai King            =  -1.86      418  |   +0.52 1190 |   -2.38 3214 |   -8.61 2402 |  Little Rock
2757  Greg Grays Jr.            =  -1.86      141  |   -0.98 2591 |   -0.88 2547 |  -19.91 3082 |  Detroit Mercy
2758  Jaden Slaughter           =  -1.86      326  |   -0.58 2257 |   -1.28 2842 |  -10.09 2541 |  Sacred Heart
2759  Gustav Knudsen            =  -1.86      307  |   -1.63 2990 |   -0.23 1892 |   -0.52 1630 |  San Francisco
2760  Jasteven Walker           =  -1.86      147  |   -2.03 3140 |   +0.17 1480 |  -23.58 3157 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Andre Wright Jr.          =  -1.86      451  |   -0.89 2520 |   -0.97 2621 |   -7.49 2290 |  Campbell
2762  Aidan Losiewicz           =  -1.87      176  |   -0.47 2166 |   -1.40 2909 |  -17.01 2982 |  New Haven
2763  Jacob Wassler             =  -1.88      337  |   -0.05 1730 |   -1.83 3098 |   -9.19 2456 |  Bellarmine
2764  Zion Pipkin               =  -1.89      273  |   -1.33 2841 |   -0.56 2236 |   -9.08 2447 |  Sam Houston
2765  Jacob Daniels             =  -1.89      377  |   -0.56 2238 |   -1.34 2871 |   -7.31 2280 |  Wofford
2766  Ollie Engen               =  -1.90      534  |   -1.32 2834 |   -0.58 2259 |   -8.61 2406 |  UAlbany
2767  Devin Brown               =  -1.90      176  |   -2.20 3177 |   +0.29 1359 |  -17.91 3014 |  Alabama A&M
2768  Brian Amuneke             =  -1.91      420  |   +0.20 1502 |   -2.10 3165 |   -5.52 2110 |  Fresno St.
2769  Cham Okey                 =  -1.91      313  |   -0.11 1804 |   -1.80 3087 |  -14.45 2852 |  LSU New Orleans
2770  Finley Sheridan           =  -1.91      114  |   -1.78 3047 |   -0.13 1792 |  -24.23 3170 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Thiago Sucatzky           =  -1.91      370  |   -0.08 1765 |   -1.83 3099 |  -17.02 2983 |  Stetson
2772  Jordan Briggs             =  -1.91      224  |   -1.36 2852 |   -0.55 2230 |  -18.48 3038 |  Detroit Mercy
2773  Ky Pernell                =  -1.91      124  |   -0.39 2087 |   -1.52 2971 |   +0.93 1496 |  Texas St.
2774  DaJohn Craig              =  -1.91      153  |   -1.42 2888 |   -0.50 2165 |  -13.44 2777 |  Coastal Carolina
2775  Ezenwa Nwakamma           =  -1.91      212  |   -0.79 2421 |   -1.13 2739 |  -16.52 2962 |  LSU New Orleans
2776  Dylan Veillette           =  -1.91      118  |   -0.71 2359 |   -1.20 2793 |  -16.46 2957 |  Merrimack
2777  Trey Simpson              =  -1.92      185  |   -2.20 3178 |   +0.28 1382 |   -7.53 2293 |  Kennesaw St.
2778  Kevin Stubblefield Jr     =  -1.92      282  |   -2.44 3209 |   +0.52 1103 |  -11.49 2653 |  Missouri St.
2779  Jake Lemelman             =  -1.92      442  |   -0.58 2256 |   -1.34 2875 |  -13.02 2752 |  Mercyhurst
2780  Brady Loughlin            =  -1.92      334  |   -1.49 2931 |   -0.43 2094 |   -3.82 1926 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Meechie White             =  -1.93      268  |   -0.09 1791 |   -1.83 3100 |  -11.59 2657 |  Indiana St.
2782  Anastasios Rozakeas       =  -1.93      161  |   -2.13 3168 |   +0.20 1443 |  -16.93 2978 |  Mount St. Mary's
2783  Raysean Johnson           =  -1.93      143  |   -1.33 2840 |   -0.60 2284 |  -18.60 3040 |  FDU
2784  Maguire Mitchell          =  -1.93      389  |   -1.83 3065 |   -0.10 1754 |   -8.64 2408 |  Indiana St.
2785  Spencer Elliott           =  -1.93      159  |   -1.19 2754 |   -0.74 2423 |   -2.63 1820 |  UNCW
2786  Lucius Gibson-Savadel     =  -1.93      323  |   -2.10 3160 |   +0.17 1477 |  -25.26 3187 |  UMES
2787  Collin Tanner             =  -1.94      141  |   -1.02 2627 |   -0.91 2580 |   -7.11 2257 |  Richmond
2788  Cameron Simpson           =  -1.94      166  |   -1.33 2838 |   -0.61 2298 |  -17.40 2998 |  Nicholls
2789  Cal Furnish               =  -1.94      318  |   -0.82 2441 |   -1.13 2740 |  -10.37 2565 |  Oral Roberts
2790  Dylan Rowe                =  -1.95      213  |   -0.66 2320 |   -1.28 2843 |  -12.29 2705 |  Missouri St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Cole Edelen               =  -1.95      153  |   -1.73 3027 |   -0.22 1882 |   -4.98 2057 |  Fairfield
2792  Ross Candelino            =  -1.95      477  |   -0.46 2157 |   -1.49 2952 |   -5.24 2088 |  Fresno St.
2793  Diego Roman               =  -1.95      267  |   -1.40 2884 |   -0.55 2225 |   -8.17 2359 |  South Alabama
2794  Jalyn Patterson           =  -1.95      352  |   -2.19 3176 |   +0.24 1410 |  -12.16 2696 |  USC Upstate
2795  Marcus Wilson             =  -1.96      311  |   -0.83 2456 |   -1.13 2745 |  -10.67 2599 |  Sacramento St.
2796  Kyrell Shaw               =  -1.96      182  |   -0.39 2084 |   -1.57 2991 |  -14.69 2862 |  Morehead St.
2797  Dan Civello               =  -1.96      170  |   -0.57 2248 |   -1.39 2894 |   -8.92 2433 |  Dartmouth
2798  Trevion LaBeaux           =  -1.96      210  |   -0.16 1863 |   -1.80 3086 |   -5.23 2087 |  Western Ky.
2799  Rashaad Davis             =  -1.96      298  |   -0.28 1994 |   -1.68 3051 |  -15.77 2921 |  Southern Utah
2800  Dylan Warlick             =  -1.96      423  |   -0.36 2059 |   -1.60 3014 |  -15.32 2895 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Gio Sanford               =  -1.96      261  |   -1.62 2986 |   -0.34 1994 |  -14.25 2837 |  Southeastern La.
2802  Roi Behar                 =  -1.96      358  |   -1.35 2849 |   -0.62 2299 |  -10.72 2607 |  Bryant
2803  Lucas Scroggins           =  -1.96      192  |   -1.55 2950 |   -0.42 2076 |   -3.79 1922 |  UIC
2804  Justas Stonkus            =  -1.97      324  |   -0.18 1882 |   -1.79 3082 |   -9.18 2453 |  California Baptist
2805  Andrew Crawford           =  -1.97      309  |   -1.13 2705 |   -0.84 2514 |  -13.00 2749 |  Northern Colo.
2806  Isaac Ondekane            =  -1.97      262  |   -0.79 2420 |   -1.18 2781 |  -14.47 2853 |  Omaha
2807  Misha Bednostin           =  -1.97      162  |   -1.98 3128 |   +0.01 1650 |  -15.08 2889 |  Lafayette
2808  Josh Dixon                =  -1.98      235  |   +0.43 1273 |   -2.41 3218 |   -7.23 2274 |  Ga. Southern
2809  Kaden Rickard             =  -1.98      166  |   -1.06 2654 |   -0.92 2586 |   -4.79 2031 |  Kennesaw St.
2810  Hunter Adam               =  -1.99      446  |   -0.35 2047 |   -1.64 3031 |   -7.20 2269 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Cameron Wallace           =  -1.99      326  |   -0.10 1794 |   -1.90 3112 |  -12.23 2700 |  Southern Miss.
2812  Yesan Warren              =  -1.99      177  |   -1.25 2788 |   -0.74 2426 |  -15.63 2912 |  Southern Ind.
2813  Ty Bevins                 =  -2.00      327  |   -0.33 2030 |   -1.66 3043 |  -16.29 2946 |  Rider
2814  Chris Tshibola            =  -2.00      314  |   -1.44 2898 |   -0.56 2240 |   -8.57 2396 |  Lehigh
2815  Kedrick Osby              =  -2.00      336  |   -1.10 2687 |   -0.90 2562 |  -14.80 2867 |  LSU New Orleans
2816  Trevor Best               =  -2.00      376  |   -1.18 2743 |   -0.82 2495 |   -5.22 2081 |  East Carolina
2817  Josh Pickett              =  -2.01      285  |   -2.22 3182 |   +0.22 1429 |  -15.73 2919 |  LIU
2818  Isaac Johnson             =  -2.01      163  |   -1.36 2859 |   -0.64 2325 |   -9.55 2494 |  Manhattan
2819  Tanner Thomas             =  -2.01      307  |   -1.41 2885 |   -0.60 2287 |  -10.53 2583 |  Hofstra
2820  Parrish Edmond, Jr.       =  -2.01      222  |   +0.15 1551 |   -2.16 3181 |   -4.88 2045 |  Siena


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Terrence Hampton Jr.      =  -2.02      201  |   -1.07 2661 |   -0.95 2602 |  -22.91 3148 |  Alabama St.
2822  Andrija Radojevic         =  -2.02      137  |   -0.49 2182 |   -1.53 2974 |  -17.21 2992 |  North Dakota
2823  Keon Mitchell             =  -2.02      172  |   -1.61 2979 |   -0.42 2077 |  -22.31 3139 |  Norfolk St.
2824  Jacob Huggins             =  -2.02      224  |   -0.88 2506 |   -1.14 2753 |   -7.54 2296 |  Princeton
2825  Chase Dawson              =  -2.02      403  |   -0.28 1993 |   -1.74 3069 |   -9.42 2482 |  Morehead St.
2826  Sidi Gueye                =  -2.02      198  |   -0.13 1833 |   -1.89 3110 |   -4.71 2028 |  Santa Clara
2827  Max Gaspa                 =  -2.02      264  |   -0.86 2493 |   -1.16 2762 |   -7.87 2331 |  Bradley
2828  Luke Hunger               =  -2.03      220  |   +0.04 1660 |   -2.06 3156 |   +0.84 1505 |  Boston College
2829  Dionte Neal               =  -2.03      362  |   -0.18 1880 |   -1.85 3103 |   -8.95 2436 |  UNC Greensboro
2830  Talon Todd                =  -2.03      128  |   -0.37 2072 |   -1.66 3041 |  -13.03 2753 |  Austin Peay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Danilo Jovanovich         =  -2.03      407  |   +0.39 1321 |   -2.43 3222 |  -13.80 2796 |  Milwaukee
2832  Miles Goodman             =  -2.04      145  |   -0.59 2269 |   -1.44 2932 |  -12.92 2738 |  UT Arlington
2833  Jaxon Olvera              =  -2.04      414  |   -1.37 2871 |   -0.67 2359 |   -7.42 2287 |  Portland
2834  Warren Marshall IV        =  -2.04      354  |   -0.46 2160 |   -1.58 2997 |  -17.15 2987 |  Oakland
2835  Trey Moss                 =  -2.04      221  |   +0.09 1603 |   -2.13 3176 |  -11.11 2635 |  La Salle
2836  Nathan Amoran             =  -2.04      270  |   -1.64 2996 |   -0.40 2066 |  -15.00 2885 |  Idaho St.
2837  Jordan Blair              =  -2.05      141  |   -2.21 3181 |   +0.16 1494 |  -16.23 2944 |  Missouri St.
2838  Vophcy Prophete           =  -2.05      256  |   -0.41 2111 |   -1.64 3030 |  -17.20 2991 |  FDU
2839  Abdou Yadd                =  -2.05      267  |   -0.66 2319 |   -1.38 2893 |  -13.04 2754 |  Sacred Heart
2840  Wyatt Nausadis            =  -2.05      287  |   -1.65 2998 |   -0.40 2062 |   -7.11 2256 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Ace Flagg                 =  -2.05      396  |   -1.65 3000 |   -0.40 2061 |  -10.91 2619 |  Maine
2842  Nedas Cholevinskas        =  -2.05      112  |   -1.21 2768 |   -0.84 2517 |  -18.42 3035 |  Quinnipiac
2843  Clayton Everett, Jr       =  -2.05      169  |   -1.91 3092 |   -0.14 1806 |  -17.72 3010 |  South Carolina St.
2844  TRE.BLASSINGAME           =  -2.06      261  |   -1.30 2824 |   -0.76 2435 |   -8.20 2360 |  William & Mary
2845  Cayden Ward               =  -2.07      238  |   +0.27 1427 |   -2.34 3209 |  -14.62 2858 |  Cal Poly
2846  Ty Tabales                =  -2.07      291  |   -0.59 2267 |   -1.47 2945 |  -11.56 2656 |  Bryant
2847  DJ Davis                  =  -2.07      173  |   -0.93 2551 |   -1.14 2754 |  -27.08 3209 |  Jackson St.
2848  Cam Amboree               =  -2.07      219  |   +0.13 1563 |   -2.21 3189 |  -24.95 3181 |  Southern U.
2849  Declan Ryan               =  -2.08      172  |   -0.62 2282 |   -1.46 2938 |  -19.27 3059 |  Holy Cross
2850  Jonas Zilinskas           =  -2.08      168  |   -0.53 2217 |   -1.55 2986 |  -14.95 2881 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Jaylen Robinson           =  -2.09      335  |   -0.83 2460 |   -1.25 2826 |   -9.19 2457 |  Sacred Heart
2852  Justin Jones              =  -2.09      299  |   -1.67 3006 |   -0.42 2079 |  -18.29 3028 |  Norfolk St.
2853  Mark Lavrenov             =  -2.09      244  |   -1.96 3116 |   -0.12 1782 |  -12.63 2723 |  New Mexico St.
2854  Ashton Williamson         =  -2.09      185  |   -1.42 2889 |   -0.67 2360 |  -14.16 2828 |  Purdue Fort Wayne
2855  Kyle Morgan               =  -2.09      250  |   -0.88 2509 |   -1.20 2796 |  -13.91 2806 |  Winthrop
2856  Emmett Marquardt          =  -2.09      341  |   -1.31 2828 |   -0.78 2462 |  -11.08 2633 |  Eastern Wash.
2857  Je'kel Cotton             =  -2.09      142  |   +0.27 1432 |   -2.36 3213 |  -20.62 3106 |  Detroit Mercy
2858  U-Mier Graham             =  -2.09      414  |   -1.63 2989 |   -0.46 2128 |  -10.72 2606 |  UAlbany
2859  Macarhy Morris            =  -2.10      367  |   -0.86 2491 |   -1.24 2817 |  -14.54 2855 |  Idaho St.
2860  Xinyi Li                  =  -2.10      153  |   -1.56 2954 |   -0.54 2214 |  -23.76 3161 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Daniel Johnson            =  -2.10      342  |   -0.52 2211 |   -1.58 3000 |  -17.57 3003 |  Bethune-Cookman
2862  Rokas Zilys               =  -2.11      223  |   -0.51 2192 |   -1.60 3016 |   -9.06 2441 |  VMI
2863  Tyler Ringgold            =  -2.12      331  |   +0.05 1647 |   -2.16 3183 |   -3.97 1943 |  Tulane
2864  Justin Hinds              =  -2.12      182  |   -1.07 2664 |   -1.04 2681 |   -5.31 2094 |  Air Force
2865  Sayed Sayed               =  -2.12      142  |   -2.58 3226 |   +0.46 1166 |  -24.50 3177 |  Texas Southern
2866  Isaiah Brown              =  -2.13      136  |   -0.40 2102 |   -1.72 3063 |  -20.41 3097 |  North Florida
2867  Tre Norman                =  -2.13      384  |   -0.73 2374 |   -1.40 2905 |  -15.66 2915 |  Milwaukee
2868  Michael Eley              =  -2.13      300  |   -1.15 2727 |   -0.98 2628 |  -26.89 3207 |  Prairie View
2869  Jasiah Cannady            =  -2.14      327  |   -1.71 3019 |   -0.43 2089 |   -6.74 2222 |  UMass Lowell
2870  Victor Vanderstraeten     =  -2.15      445  |   -1.16 2729 |   -0.99 2635 |  -12.49 2717 |  NJIT


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Xander Wedlow             =  -2.15      167  |   -1.58 2965 |   -0.57 2245 |  -23.59 3158 |  Texas Southern
2872  Ahmad Torrence            =  -2.15      135  |   -1.60 2977 |   -0.54 2217 |  -21.94 3130 |  Norfolk St.
2873  Luke Jungers              =  -2.15      299  |   -1.50 2933 |   -0.65 2330 |   -7.10 2254 |  Iona
2874  Daniel Ntambwe            =  -2.15      227  |   -1.17 2737 |   -0.98 2632 |  -17.71 3008 |  Eastern Ill.
2875  Myles Parker              =  -2.16      177  |   -1.58 2968 |   -0.58 2258 |  -11.71 2663 |  Marist
2876  Emil Skytta               =  -2.17      172  |   -1.93 3101 |   -0.24 1902 |  -12.09 2691 |  Portland St.
2877  Ace Meeks                 =  -2.18      194  |   -2.02 3137 |   -0.15 1812 |   -2.29 1795 |  James Madison
2878  Miles Rose                =  -2.18      250  |   +0.99  814 |   -3.16 3268 |  -10.95 2626 |  UAlbany
2879  Elijah Kelly              =  -2.18      205  |   -2.15 3171 |   -0.02 1679 |   -8.86 2429 |  Longwood
2880  Jayden Joseph             =  -2.18      174  |   -1.78 3049 |   -0.40 2056 |  -25.04 3182 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  KJ Garris Jr              =  -2.18      301  |   -0.36 2062 |   -1.82 3094 |  -15.80 2922 |  Robert Morris
2882  Kayden Fish               =  -2.19      162  |   -0.81 2439 |   -1.37 2884 |  -10.46 2577 |  Belmont
2883  Rontavious Blackshear     =  -2.19      151  |   -1.30 2820 |   -0.89 2558 |  -15.10 2890 |  Niagara
2884  Dywane Chess              =  -2.19      366  |   -1.44 2901 |   -0.75 2429 |   -9.93 2531 |  Marist
2885  David Burnett             =  -2.19      345  |   -1.07 2660 |   -1.12 2737 |  -10.87 2617 |  Navy
2886  Chandler Thomas           =  -2.19      118  |   -0.64 2300 |   -1.55 2985 |  -26.69 3206 |  N.C. Central
2887  B.J. Davis-Ray            =  -2.20      424  |   -1.74 3029 |   -0.46 2129 |   -6.81 2230 |  Northern Ky.
2888  Mateen Rafiq              =  -2.20      284  |   -0.70 2353 |   -1.50 2958 |   -7.37 2283 |  Cornell
2889  Christian Valarezo        =  -2.20      257  |   -0.26 1965 |   -1.95 3133 |   -9.97 2534 |  West Florida
2890  Cristian Sanon            =  -2.20      359  |   -0.81 2438 |   -1.39 2898 |  -18.39 3032 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Jean Paul Ndong           =  -2.21      141  |   -0.88 2510 |   -1.32 2865 |  -20.35 3096 |  UMBC
2892  Tyrese Lacey              =  -2.21      263  |   -0.81 2433 |   -1.40 2907 |  -11.03 2630 |  Little Rock
2893  Quaran McPherson          =  -2.21      182  |   -1.19 2751 |   -1.02 2659 |  -18.89 3049 |  ULM
2894  Eddie Cooke III           =  -2.21      256  |   -3.39 3269 |   +1.18  559 |  -15.80 2923 |  Robert Morris
2895  Ziyade Ndancky            =  -2.22      225  |   -0.75 2388 |   -1.47 2944 |  -19.06 3055 |  ULM
2896  Justyn Fernandez          =  -2.22      244  |   -1.49 2927 |   -0.73 2411 |   -5.57 2120 |  UAB
2897  Isaiah Griffin            =  -2.22      350  |   -1.16 2736 |   -1.06 2693 |  -23.29 3153 |  UMES
2898  Aleksa Ristic             =  -2.22      197  |   -0.69 2342 |   -1.53 2977 |  -10.47 2578 |  Belmont
2899  Erik Oliver-Bush          =  -2.22      327  |   -3.01 3253 |   +0.79  854 |  -11.25 2640 |  New Hampshire
2900  Darrae Goodwin            =  -2.23      383  |   -1.39 2879 |   -0.84 2516 |  -18.71 3044 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Mike Williams             =  -2.23      390  |   -2.26 3187 |   +0.03 1623 |  -24.76 3179 |  Jackson St.
2902  Atuka Bakhtadze           =  -2.24      206  |   -0.87 2495 |   -1.37 2882 |   -7.22 2273 |  Kansas City
2903  Matthew Hampton           =  -2.24      365  |   -1.29 2817 |   -0.95 2604 |   -1.44 1717 |  Chattanooga
2904  Qadir Martin              =  -2.25      186  |   -0.63 2291 |   -1.62 3024 |   -8.79 2422 |  Fairfield
2905  Gavin Headings            =  -2.25      158  |   -0.75 2383 |   -1.51 2962 |  -19.96 3085 |  Cleveland St.
2906  Josh Ibukunoluwa          =  -2.25      163  |   -1.57 2959 |   -0.68 2375 |  -13.06 2755 |  Bradley
2907  Deshawn Jean-Charles      =  -2.25      258  |   -1.10 2684 |   -1.16 2760 |  -19.40 3065 |  LIU
2908  David Jevtic              =  -2.26      362  |   -0.23 1945 |   -2.03 3147 |  -14.19 2831 |  FDU
2909  Daye Kaba                 =  -2.26      126  |   -0.82 2452 |   -1.44 2928 |  -18.12 3020 |  Wagner
2910  Damone King               =  -2.27      308  |   -1.12 2695 |   -1.15 2758 |  -11.21 2637 |  Eastern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Nasir Mann                =  -2.27      580  |   +0.48 1228 |   -2.74 3257 |   -4.84 2039 |  Queens (NC)
2912  Stephaun Walker           =  -2.27      287  |   -1.36 2857 |   -0.91 2573 |  -13.28 2768 |  Alabama A&M
2913  Tim Walker                =  -2.27      270  |   -1.84 3068 |   -0.43 2091 |  -16.30 2950 |  New Haven
2914  Mambourou Mara            =  -2.28      242  |   -0.54 2222 |   -1.74 3066 |   -4.68 2026 |  Houston Christian
2915  JJ Starling               =  -2.28      352  |   -1.84 3067 |   -0.44 2103 |   -8.61 2404 |  Buffalo
2916  Trey Brown                =  -2.29      292  |   -2.42 3206 |   +0.13 1517 |  -20.26 3093 |  N.C. Central
2917  All Wright                =  -2.29      381  |   -0.68 2334 |   -1.61 3019 |   -3.83 1928 |  LMU (CA)
2918  Charles Barnes            =  -2.29      223  |   -1.09 2674 |   -1.20 2791 |  -12.96 2745 |  UNC Greensboro
2919  Aaron Bliss               =  -2.29      128  |   -0.96 2583 |   -1.33 2866 |  -21.97 3133 |  Utah Tech
2920  Tsvet Sotirov             =  -2.29      137  |   -1.08 2671 |   -1.21 2797 |  -12.50 2718 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Shay Stephens             =  -2.29      255  |   -0.91 2534 |   -1.38 2889 |  -15.33 2896 |  Western Ill.
2922  Gavin Welch               =  -2.30      340  |   -0.85 2477 |   -1.45 2935 |  -19.31 3062 |  Eastern Ill.
2923  Damien King               =  -2.30      219  |   -2.04 3144 |   -0.26 1914 |  -17.14 2986 |  Le Moyne
2924  Mazi Mosley               =  -2.30      392  |   -1.46 2911 |   -0.84 2515 |   -3.64 1914 |  LMU (CA)
2925  Bo Aldridge               =  -2.31      361  |   +0.25 1449 |   -2.56 3238 |  -13.82 2798 |  East Texas A&M
2926  Logan Rodriguez           =  -2.31      116  |   -3.02 3255 |   +0.72  916 |  -23.25 3152 |  Marist
2927  Jack Sullivan             =  -2.31      278  |   -0.79 2423 |   -1.52 2969 |  -11.86 2677 |  Yale
2928  Kaden Brown               =  -2.31      339  |   -2.32 3194 |   +0.02 1638 |  -12.75 2729 |  Southern Ind.
2929  Caleb Crawford            =  -2.31      219  |   -0.80 2430 |   -1.51 2965 |  -12.96 2743 |  Maine
2930  Truman Byrne              =  -2.31      316  |   -0.84 2462 |   -1.48 2947 |  -14.09 2819 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Coen Collier              =  -2.32      187  |   -2.54 3223 |   +0.22 1423 |  -15.65 2913 |  USC Upstate
2932  Will Fowler               =  -2.32      185  |   -1.97 3121 |   -0.36 2011 |  -20.71 3107 |  Canisius
2933  Sean Morgan               =  -2.33      218  |   -0.35 2048 |   -1.98 3137 |  -20.86 3110 |  Stetson
2934  Iker Garmendia            =  -2.33      182  |   -1.61 2980 |   -0.72 2407 |  -13.80 2795 |  Elon
2935  Eddrin Bronson            =  -2.33      300  |   -1.30 2818 |   -1.03 2670 |  -12.92 2739 |  The Citadel
2936  Raphel Laurent            =  -2.33      306  |   -1.15 2725 |   -1.18 2777 |  -12.15 2695 |  Central Conn. St.
2937  Cameron Johnson           =  -2.33      282  |   -2.37 3205 |   +0.04 1618 |  -16.05 2933 |  Mercyhurst
2938  Jayden Thomas             =  -2.33      200  |   -0.96 2579 |   -1.38 2888 |  -20.10 3088 |  UIW
2939  Jamyron Keller            =  -2.34      322  |   -1.74 3033 |   -0.60 2280 |  -10.45 2574 |  Louisiana
2940  Jalen StClair             =  -2.34      160  |   -1.94 3108 |   -0.39 2051 |  -13.74 2793 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  David Simon               =  -2.34      163  |   -1.42 2891 |   -0.92 2583 |  -20.17 3091 |  West Ga.
2942  Keith McKnight            =  -2.34      408  |   -0.59 2270 |   -1.75 3073 |  -11.33 2645 |  Quinnipiac
2943  Camarion Bead             =  -2.35      124  |   -1.17 2741 |   -1.18 2776 |  -18.91 3050 |  Central Ark.
2944  Anthony Breland           =  -2.35      251  |   -0.89 2519 |   -1.46 2937 |  -15.63 2911 |  Southern Utah
2945  Isaiah Coleman            =  -2.35      205  |   -0.34 2043 |   -2.01 3141 |  -12.91 2737 |  UTSA
2946  Guzman Vasilic            =  -2.35      245  |   -1.49 2930 |   -0.86 2533 |  -13.73 2792 |  Cal Poly
2947  Armani Mighty             =  -2.36      110  |   -2.05 3147 |   -0.31 1968 |   -1.08 1685 |  Pittsburgh
2948  Ty Francis                =  -2.36      343  |   -2.45 3211 |   +0.10 1561 |  -12.36 2707 |  Le Moyne
2949  Darrion Baker             =  -2.36      240  |   -1.85 3072 |   -0.51 2178 |  -10.34 2562 |  SIUE
2950  Riley Parker              =  -2.36      392  |   -1.68 3012 |   -0.68 2370 |   -8.66 2413 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Devon Malcolm             =  -2.36      140  |   -3.22 3258 |   +0.86  786 |  -14.91 2875 |  UC Riverside
2952  Fazl Oshodi               =  -2.37      192  |   -1.13 2704 |   -1.24 2819 |   -6.02 2155 |  Marshall
2953  Samuele Miccoli           =  -2.38      381  |   -1.33 2837 |   -1.05 2691 |   -7.22 2272 |  Niagara
2954  Michael Collins           =  -2.38      230  |   -0.77 2404 |   -1.61 3021 |   -6.21 2171 |  Lamar University
2955  Jaxson Whitaker           =  -2.38      318  |   +0.20 1503 |   -2.58 3247 |  -13.65 2789 |  Central Mich.
2956  Jordan Pennick            =  -2.39      379  |   -1.22 2772 |   -1.18 2775 |   -8.42 2378 |  Navy
2957  Michael Parrotta          =  -2.40      179  |   -1.62 2983 |   -0.78 2457 |  -16.97 2979 |  Quinnipiac
2958  Ta'Zir Smith              =  -2.40      340  |   -2.10 3161 |   -0.29 1951 |  -13.86 2802 |  Robert Morris
2959  Keith Richard             =  -2.40      400  |   -1.93 3100 |   -0.47 2139 |  -16.90 2976 |  Morgan St.
2960  Darren Williams           =  -2.40      310  |   -1.94 3107 |   -0.46 2123 |   -7.03 2247 |  FGCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Drey Carter               =  -2.40      291  |   +0.16 1541 |   -2.57 3243 |  -13.24 2764 |  North Ala.
2962  Adam Tokpah               =  -2.41      220  |   -2.23 3183 |   -0.18 1840 |  -31.41 3243 |  Alcorn
2963  Jayden Moore              =  -2.41      260  |   -1.24 2785 |   -1.17 2765 |  -12.43 2712 |  North Dakota
2964  Noah Limol                =  -2.41      158  |   -1.38 2872 |   -1.03 2673 |  -18.73 3045 |  Mount St. Mary's
2965  Jakai Sanders             =  -2.41      248  |   -2.04 3142 |   -0.38 2035 |  -16.80 2973 |  Monmouth
2966  Dom Clay                  =  -2.42      231  |   -2.01 3133 |   -0.41 2069 |  -14.75 2865 |  Lindenwood
2967  Cahmai Crosby             =  -2.42      347  |   -1.47 2913 |   -0.95 2608 |  -14.31 2845 |  Omaha
2968  Jamai Felt                =  -2.42      199  |   -1.29 2811 |   -1.13 2748 |  -13.66 2790 |  Little Rock
2969  Bobby Montgomery Jr.      =  -2.42      254  |   -2.74 3240 |   +0.32 1323 |  -10.22 2549 |  Binghamton
2970  Tayvion Tangiora          =  -2.42      178  |   -1.39 2878 |   -1.03 2671 |  -15.39 2899 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Jordan Skyers             =  -2.43      448  |   -0.68 2340 |   -1.74 3070 |  -16.14 2938 |  Norfolk St.
2972  Kaleb Myers               =  -2.43      120  |   -1.91 3091 |   -0.52 2191 |  -25.23 3185 |  New Hampshire
2973  Favour Aire               =  -2.43      112  |   -1.91 3090 |   -0.52 2196 |  -29.58 3227 |  Coppin St.
2974  Danny Young               =  -2.43      254  |   -1.71 3021 |   -0.72 2408 |  -17.31 2996 |  New Haven
2975  Noah Shelby               =  -2.43      340  |   +0.03 1672 |   -2.46 3224 |   -8.87 2431 |  UT Arlington
2976  Miles Newton              =  -2.43      108  |   -1.29 2812 |   -1.15 2755 |  -16.79 2972 |  Northeastern
2977  Bahsil Laster             =  -2.43      427  |   -1.17 2740 |   -1.26 2831 |  -16.36 2953 |  Norfolk St.
2978  Luke Kearney              =  -2.43      208  |   -0.78 2409 |   -1.66 3039 |  -14.05 2817 |  Portland St.
2979  Sean Van Dorn Jr.         =  -2.44      172  |   +0.03 1666 |   -2.47 3226 |  -28.68 3224 |  Southern U.
2980  Evan Morton               =  -2.44      281  |   -0.72 2371 |   -1.72 3060 |  -14.66 2860 |  UMBC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Khayri Dunn               =  -2.44      229  |   -0.06 1738 |   -2.38 3215 |  -16.05 2934 |  UNC Asheville
2982  Spence Sims               =  -2.44      387  |   -0.19 1904 |   -2.25 3197 |  -11.36 2648 |  Winthrop
2983  SIMMMARTEN.SAADI          =  -2.44      180  |   -0.24 1952 |   -2.20 3188 |  -14.40 2848 |  Central Ark.
2984  AJ Dixon                  =  -2.45      113  |   -1.08 2665 |   -1.37 2883 |  -16.61 2966 |  Utah Valley
2985  Nas Hart                  =  -2.45      281  |   -1.87 3081 |   -0.58 2256 |  -12.25 2701 |  Quinnipiac
2986  Ja'Caiden Cone            =  -2.45      128  |   -0.96 2582 |   -1.50 2954 |  -18.22 3025 |  South Carolina St.
2987  Marsai Mason              =  -2.46      293  |   -2.52 3219 |   +0.06 1592 |  -13.37 2773 |  Lindenwood
2988  Tuscan Onuoha             =  -2.46      113  |   -1.85 3075 |   -0.61 2293 |  -32.56 3250 |  Florida A&M
2989  Ethan Blackmon            =  -2.46      179  |   -1.98 3124 |   -0.49 2159 |   -8.42 2379 |  Louisiana Tech
2990  Jeromy Davis              =  -2.47      306  |   -0.55 2228 |   -1.93 3123 |   -8.08 2353 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Julius Gizzi              =  -2.48      197  |   -1.18 2745 |   -1.30 2850 |  -15.69 2916 |  Bellarmine
2992  Titas Sargiunas           =  -2.48      456  |   -0.89 2512 |   -1.60 3009 |   -9.72 2508 |  Lipscomb
2993  Chris Fields Jr.          =  -2.49      495  |   -0.36 2057 |   -2.13 3174 |  -18.26 3027 |  Oakland
2994  Oliver Spence             =  -2.49      153  |   -1.01 2617 |   -1.48 2950 |  -23.11 3151 |  Morgan St.
2995  Angel Montas Jr.          =  -2.49      318  |   -0.88 2505 |   -1.62 3023 |  -10.34 2563 |  Toledo
2996  Braylon Jackson           =  -2.51      117  |   -1.48 2920 |   -1.03 2664 |  -25.73 3197 |  South Carolina St.
2997  Tybo Bailey               =  -2.51      197  |   -1.37 2870 |   -1.14 2750 |  -16.66 2970 |  Southeastern La.
2998  Jhace Johnson             =  -2.51      246  |   -1.87 3079 |   -0.64 2323 |  -14.67 2861 |  Central Conn. St.
2999  Mooda Gittens             =  -2.51      177  |   -1.20 2757 |   -1.32 2861 |  -16.29 2947 |  Sacred Heart
3000  DeAndre Williams          =  -2.52      437  |   -0.92 2542 |   -1.60 3013 |  -11.73 2666 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Riley Fox                 =  -2.53      356  |   -1.57 2957 |   -0.96 2616 |  -10.41 2571 |  Yale
3002  Assane Mbaye              =  -2.54      179  |   -1.98 3129 |   -0.55 2231 |  -30.12 3235 |  Florida A&M
3003  Rocco Awad                =  -2.54      233  |   -2.87 3246 |   +0.33 1309 |  -17.60 3004 |  NJIT
3004  KJ Tenner                 =  -2.54      373  |   -0.75 2384 |   -1.79 3084 |  -10.42 2573 |  UTSA
3005  Geon Hutchins             =  -2.54      207  |   -2.19 3175 |   -0.35 2001 |  -13.91 2807 |  UNI
3006  Devin Dinkins             =  -2.54      180  |   -1.66 3004 |   -0.88 2541 |   -9.98 2535 |  Delaware
3007  Nigel Thomas              =  -2.55      130  |   -1.74 3034 |   -0.81 2482 |  -36.36 3261 |  Alcorn
3008  Levi Beckwith             =  -2.55      267  |   -1.56 2952 |   -0.99 2639 |  -26.33 3201 |  UMES
3009  Tafara Gapare             =  -2.55      391  |   -2.08 3156 |   -0.47 2137 |  -17.20 2990 |  Coppin St.
3010  Elijah Hernandez          =  -2.56      125  |   -1.95 3109 |   -0.61 2292 |  -41.16 3270 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Devon Arlington           =  -2.56      324  |   -3.29 3263 |   +0.73  905 |  -13.22 2763 |  Stonehill
3012  J.C. Riley Jr.            =  -2.56      107  |   -0.55 2230 |   -2.01 3143 |  -29.48 3226 |  Norfolk St.
3013  Mason Abittan             =  -2.57      318  |   -0.59 2264 |   -1.98 3135 |  -15.76 2920 |  Weber St.
3014  Saxby Sunderland          =  -2.57      267  |   -1.03 2635 |   -1.54 2979 |  -29.09 3225 |  Alcorn
3015  Seth Hubbard              =  -2.57      328  |   -1.45 2907 |   -1.12 2734 |  -11.45 2651 |  Hampton
3016  Kameron Tinsley           =  -2.58      344  |   -1.06 2655 |   -1.52 2970 |   -4.58 2014 |  IU Indy
3017  Quron Elliott             =  -2.58      317  |   -0.19 1905 |   -2.39 3216 |   -7.78 2323 |  Manhattan
3018  Jalen Calloway            =  -2.58      298  |   -0.77 2401 |   -1.81 3092 |  -18.64 3042 |  Eastern Ill.
3019  Jackson Seastrunk         =  -2.58      116  |   -0.93 2557 |   -1.65 3036 |  -18.31 3030 |  Bradley
3020  William Kassi             =  -2.58      192  |   -1.14 2715 |   -1.44 2931 |  -24.24 3171 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Jaden Zimmerman           =  -2.59      162  |   -0.88 2508 |   -1.71 3058 |   -4.19 1970 |  Grand Canyon
3022  Daniel Michelini-Jackson  =  -2.59      338  |   -1.26 2796 |   -1.32 2864 |  -10.98 2627 |  A&M-Corpus Christi
3023  JaJuan Nicholls           =  -2.59      249  |   -1.82 3062 |   -0.77 2445 |  -16.06 2935 |  Southern Utah
3024  John St. Germain III      =  -2.59      166  |   -1.90 3088 |   -0.69 2384 |  -19.58 3072 |  Holy Cross
3025  Clarence Massamba         =  -2.59      271  |   -1.63 2992 |   -0.95 2610 |   -4.13 1967 |  UC Davis
3026  Tai Hamilton              =  -2.61      110  |   -1.96 3115 |   -0.65 2329 |  -23.93 3165 |  Winthrop
3027  Miles Webb                =  -2.62      304  |   -0.67 2328 |   -1.95 3132 |  -14.87 2873 |  USC Upstate
3028  Nick Richart              =  -2.62      154  |   -0.94 2568 |   -1.68 3052 |  -15.66 2914 |  California Baptist
3029  Paul McMillan IV          =  -2.62      271  |   -1.36 2861 |   -1.26 2828 |  -23.32 3154 |  Alabama St.
3030  Julien Smith              =  -2.62      136  |   -2.56 3224 |   -0.07 1724 |  -20.48 3100 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Haki Muhammad II          =  -2.63      121  |   -0.95 2575 |   -1.67 3047 |  -27.19 3211 |  Southeastern La.
3032  Jaden Smith               =  -2.63      188  |   -1.80 3056 |   -0.83 2500 |  -16.99 2981 |  Ball St.
3033  Tymias Williams           =  -2.63      427  |   -1.45 2905 |   -1.18 2778 |  -26.64 3204 |  Mississippi Val.
3034  Will Gerdes               =  -2.63      138  |   -1.13 2711 |   -1.50 2956 |  -19.61 3074 |  UNI
3035  Jalen Griffith            =  -2.64      163  |   -1.75 3040 |   -0.88 2549 |  -20.61 3105 |  Eastern Wash.
3036  Cornelius Robinson Jr.    =  -2.64      201  |   -1.36 2856 |   -1.28 2840 |  -16.49 2959 |  Hampton
3037  Langston Reynolds         =  -2.64      362  |   -0.92 2547 |   -1.72 3061 |  -12.74 2726 |  Northern Colo.
3038  Isaiah Barganier          =  -2.66      155  |   -2.05 3148 |   -0.61 2294 |  -27.85 3215 |  Alabama St.
3039  Pearse McGuinn            =  -2.66      106  |   -0.21 1927 |   -2.45 3223 |  -25.67 3194 |  Stonehill
3040  Sebastien Emenalo         =  -2.67      284  |   -1.61 2982 |   -1.05 2692 |  -16.66 2969 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Nasir Whitlock            =  -2.68      309  |   -0.65 2307 |   -2.03 3148 |   -4.99 2058 |  Georgia Tech
3042  Cole Farrell              =  -2.69      231  |   -1.82 3060 |   -0.87 2539 |  -13.64 2788 |  Niagara
3043  DJ Daniel                 =  -2.69      185  |   -1.23 2779 |   -1.46 2939 |  -19.65 3077 |  Gardner-Webb
3044  Lohan Stephane Djiya      =  -2.69      212  |   -2.05 3145 |   -0.64 2324 |  -21.99 3134 |  Chicago St.
3045  Andrew Austin             =  -2.69      131  |   -1.83 3064 |   -0.86 2535 |  -26.46 3203 |  Eastern Ill.
3046  Christian Matos           =  -2.69      153  |   -1.10 2683 |   -1.60 3008 |  -10.76 2611 |  Chattanooga
3047  Carlos Lopez              =  -2.70      124  |   -0.76 2397 |   -1.93 3128 |  -17.67 3005 |  Hofstra
3048  John Roland               =  -2.70      112  |   -1.28 2807 |   -1.41 2914 |  -24.19 3169 |  William & Mary
3049  Aris Rodriguez            =  -2.71      256  |   -1.45 2906 |   -1.26 2829 |  -15.63 2910 |  Utah Tech
3050  Ryan Pettis               =  -2.71      173  |   -1.76 3041 |   -0.95 2609 |  -24.45 3175 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  London Maiden             =  -2.71      256  |   -2.13 3167 |   -0.59 2267 |  -19.96 3084 |  Detroit Mercy
3052  Tyler Mrus                =  -2.72      355  |   -0.95 2574 |   -1.77 3078 |  -13.99 2814 |  The Citadel
3053  JR Bartelus               =  -2.73      264  |   -2.30 3190 |   -0.44 2098 |  -16.22 2942 |  North Florida
3054  Samuel Shoptaw            =  -2.75      233  |   -1.53 2944 |   -1.21 2804 |  -10.62 2596 |  South Alabama
3055  Jalen Carruth             =  -2.75      135  |   -0.63 2293 |   -2.12 3171 |  -22.82 3144 |  Alabama A&M
3056  Jovan Ristic              =  -2.76      299  |   -2.58 3225 |   -0.18 1838 |  -16.56 2965 |  UMBC
3057  Josh Scott                =  -2.76      309  |   -1.85 3074 |   -0.90 2568 |  -12.37 2708 |  Lipscomb
3058  Jayden Williams           =  -2.76      372  |   -2.54 3222 |   -0.22 1883 |  -14.83 2868 |  Bucknell
3059  Jacoi Hutchinson          =  -2.76      384  |   -1.21 2770 |   -1.55 2984 |   -9.56 2496 |  Troy
3060  Manning Shareef           =  -2.76      190  |   -1.28 2810 |   -1.48 2949 |  -18.30 3029 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Cole Kirouac              =  -2.77      147  |   -2.23 3184 |   -0.54 2213 |   -9.53 2493 |  Georgia Tech
3062  Jaelyn Lee                =  -2.77      206  |   -0.44 2137 |   -2.33 3205 |  -31.46 3244 |  Prairie View
3063  Daniel Thomas             =  -2.77      374  |   -1.38 2873 |   -1.40 2901 |  -12.64 2724 |  UNC Asheville
3064  Ja'Corey Robinson         =  -2.78      300  |   -2.33 3197 |   -0.44 2108 |  -13.98 2813 |  Radford
3065  Jaylin Payne              =  -2.78      110  |   -1.98 3126 |   -0.81 2477 |  -14.14 2825 |  FIU
3066  Jinwoo Kim                =  -2.79      402  |   -1.10 2691 |   -1.69 3053 |  -10.93 2622 |  Navy
3067  Jason Kimbrough Jr.       =  -2.79      348  |   -0.97 2587 |   -1.83 3097 |  -21.70 3124 |  Texas Southern
3068  Marcus Hall               =  -2.80      454  |   -0.34 2036 |   -2.46 3225 |   -7.88 2333 |  Green Bay
3069  Zoumana Traore            =  -2.83      333  |   -3.35 3268 |   +0.53 1094 |  -16.98 2980 |  New Haven
3070  Jamari Piercy             =  -2.83      270  |   -2.31 3191 |   -0.52 2198 |  -20.13 3089 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Yakhya Diop               =  -2.83      286  |   -1.96 3114 |   -0.87 2538 |  -14.26 2838 |  Mount St. Mary's
3072  Narit Chotikavanic        =  -2.83      337  |   -0.93 2561 |   -1.90 3115 |   -4.60 2016 |  SFA
3073  Darius Livingston         =  -2.83      391  |   -1.75 3039 |   -1.08 2711 |  -15.35 2897 |  Robert Morris
3074  Jamie Phillips Jr.        =  -2.84      378  |   -0.31 2009 |   -2.53 3234 |  -16.48 2958 |  Jacksonville
3075  Christian Richardson      =  -2.84      238  |   -1.02 2628 |   -1.82 3095 |  -37.73 3263 |  Alcorn
3076  Niko Bundalo              =  -2.85      214  |   -1.29 2813 |   -1.56 2988 |  -14.98 2884 |  UT Arlington
3077  Trevor Hennig             =  -2.85      248  |   -1.79 3052 |   -1.05 2690 |   -6.80 2229 |  ETSU
3078  Caleb Williams            =  -2.85      277  |   -0.82 2442 |   -2.03 3149 |  -19.60 3073 |  Jacksonville
3079  Aaron Powell              =  -2.86      240  |   -2.08 3155 |   -0.78 2459 |  -18.56 3039 |  Weber St.
3080  James Graham              =  -2.86      338  |   -1.91 3089 |   -0.96 2615 |  -14.10 2821 |  Alabama A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Chase Rawlins             =  -2.87      250  |   -2.28 3189 |   -0.59 2277 |   -5.10 2067 |  UC Davis
3082  Justin Page               =  -2.87      239  |   -0.30 2002 |   -2.57 3246 |  -27.39 3213 |  Southern U.
3083  Tamaje Izuagbe            =  -2.87      182  |   -0.74 2382 |   -2.13 3172 |  -14.16 2827 |  Purdue Fort Wayne
3084  Dyllan Thompson           =  -2.87      183  |   -0.04 1719 |   -2.83 3258 |  -22.01 3135 |  Weber St.
3085  Ewan Steele               =  -2.88      129  |   -2.02 3134 |   -0.86 2534 |  -25.29 3188 |  Stonehill
3086  Ibrahima Traore           =  -2.88      286  |   -1.96 3119 |   -0.91 2578 |  -17.19 2989 |  Morgan St.
3087  Royal Blue Smith          =  -2.88      152  |   -0.86 2486 |   -2.02 3145 |   -9.19 2459 |  Arkansas St.
3088  Tristen Wilson            =  -2.88      401  |   -2.03 3139 |   -0.85 2526 |  -15.26 2893 |  Holy Cross
3089  Davis Kern                =  -2.88      348  |   -0.54 2225 |   -2.34 3210 |   -3.99 1945 |  South Dakota St.
3090  Jah-Mel Bruce             =  -2.89      185  |   -1.29 2815 |   -1.60 3007 |  -20.27 3095 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Anton Safin               =  -2.90      112  |   -1.59 2972 |   -1.30 2853 |  -23.44 3156 |  California Baptist
3092  Jayme Mitchell Jr.        =  -2.90      168  |   -2.60 3227 |   -0.30 1960 |  -18.63 3041 |  Hampton
3093  Ryan Archey               =  -2.90      192  |   -1.56 2951 |   -1.35 2876 |  -23.79 3163 |  N.C. Central
3094  Chris Arias               =  -2.91      325  |   -0.39 2082 |   -2.52 3233 |  -10.45 2575 |  Wofford
3095  Jayden Mott               =  -2.91      174  |   -2.20 3179 |   -0.71 2391 |  -19.95 3083 |  Central Conn. St.
3096  Anthony Igiede            =  -2.91      429  |   -0.41 2113 |   -2.50 3229 |  -12.27 2702 |  Southern Miss.
3097  Jalen Reed                =  -2.91      113  |   -2.03 3141 |   -0.88 2546 |   -8.55 2393 |  Michigan
3098  Bryce James               =  -2.92      108  |   -0.62 2284 |   -2.30 3200 |   -3.26 1874 |  Arizona
3099  Augustine Ekwe            =  -2.92      411  |   -2.34 3198 |   -0.58 2261 |  -16.38 2954 |  Weber St.
3100  Aaron Davis               =  -2.92      200  |   -2.36 3203 |   -0.56 2241 |  -16.66 2971 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Alphonzo Billups III      =  -2.93      412  |   -1.27 2798 |   -1.66 3040 |   -5.30 2093 |  Longwood
3102  Joshua DeCady             =  -2.94      324  |   -1.37 2868 |   -1.56 2989 |  -11.62 2658 |  Hofstra
3103  Davis Bynum               =  -2.94      200  |   -1.80 3057 |   -1.13 2749 |  -31.24 3241 |  Prairie View
3104  Jude Haigh                =  -2.94      150  |   -1.71 3022 |   -1.23 2814 |  -22.98 3149 |  Holy Cross
3105  Stephen Olowoniyi         =  -2.94      106  |   -1.57 2958 |   -1.37 2881 |  -11.82 2672 |  Duquesne
3106  Jackson Skipper           =  -2.96      221  |   -1.37 2866 |   -1.59 3004 |  -21.59 3123 |  Gardner-Webb
3107  Khalil Williams           =  -2.96      326  |   -1.95 3111 |   -1.01 2651 |  -13.85 2801 |  Le Moyne
3108  Khalil Farmer             =  -2.96      359  |   -1.21 2769 |   -1.75 3074 |  -18.22 3026 |  Rider
3109  Jordan Muller             =  -2.97      342  |   -0.96 2584 |   -2.01 3142 |  -10.61 2594 |  California Baptist
3110  Tyler Weaver              =  -2.97      133  |   -1.75 3038 |   -1.22 2811 |  -16.52 2961 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  KyeRon Lindsay-Martin     =  -2.97      202  |   -0.44 2134 |   -2.54 3236 |  -10.74 2608 |  UAB
3112  Aaron Hall                =  -2.98      121  |   -2.35 3199 |   -0.64 2316 |  -34.36 3256 |  Southern U.
3113  Caleb Middleton           =  -2.99      207  |   +0.08 1613 |   -3.07 3267 |  -15.46 2903 |  Coastal Carolina
3114  Ken Walker                =  -3.01      174  |   -1.09 2675 |   -1.92 3122 |  -18.14 3022 |  Saint Peter's
3115  Rocco Lamuno              =  -3.02      379  |   -1.91 3093 |   -1.11 2728 |  -14.59 2857 |  Bucknell
3116  Roman Miller              =  -3.04      175  |   -0.91 2532 |   -2.13 3173 |  -25.26 3186 |  Stetson
3117  Kieran Mullen             =  -3.04      185  |   -1.97 3120 |   -1.07 2703 |  -13.68 2791 |  Fla. Atlantic
3118  Darius Lopes              =  -3.04      365  |   -2.48 3217 |   -0.56 2234 |  -12.84 2733 |  Maine
3119  Tyler Jones               =  -3.05      471  |   -2.97 3251 |   -0.08 1740 |  -10.95 2624 |  UAlbany
3120  Devin Davenport           =  -3.05      154  |   -1.73 3026 |   -1.32 2863 |  -31.09 3240 |  Eastern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  David Castillo            =  -3.06      316  |   -0.90 2526 |   -2.16 3180 |   -4.03 1951 |  Santa Clara
3122  Joel Cwik                 =  -3.06      199  |   -2.08 3152 |   -0.99 2634 |  -22.65 3142 |  Winthrop
3123  Xavier Spencer            =  -3.07      345  |   -2.47 3214 |   -0.60 2282 |  -13.38 2774 |  Lindenwood
3124  Josiah Dunham             =  -3.07      210  |   -1.56 2955 |   -1.51 2963 |  -19.29 3060 |  Southern Ind.
3125  JJ Kelly                  =  -3.08      304  |   -1.41 2886 |   -1.67 3046 |  -14.17 2829 |  UTSA
3126  Bobby Gardner             =  -3.08      375  |   -1.95 3110 |   -1.13 2743 |  -25.92 3199 |  UMES
3127  Tanner Vogel              =  -3.08      247  |   -0.45 2139 |   -2.63 3250 |  -25.67 3196 |  Eastern Ill.
3128  Elijah Crispin            =  -3.09      147  |   -2.72 3237 |   -0.38 2037 |  -24.38 3172 |  Bryant
3129  Arman Madi                =  -3.10      197  |   -2.25 3185 |   -0.85 2525 |  -16.21 2941 |  Sacramento St.
3130  Tameron Ferguson          =  -3.12      406  |   -0.95 2573 |   -2.17 3184 |   +1.22 1469 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Keziah Ekissi             =  -3.15      261  |   -1.53 2943 |   -1.62 3022 |   -8.97 2437 |  CSUN
3132  Tajae Jones               =  -3.15      196  |   -2.11 3162 |   -1.04 2679 |  -25.75 3198 |  Wagner
3133  Teon Tindal               =  -3.15      201  |   -0.93 2556 |   -2.22 3192 |  -21.71 3126 |  South Carolina St.
3134  Sano Rutatika             =  -3.16      281  |   -0.91 2540 |   -2.25 3195 |  -12.32 2706 |  West Florida
3135  Daveyon Lydner            =  -3.17      183  |   -1.65 2999 |   -1.53 2973 |  -22.50 3141 |  Coppin St.
3136  Willie Foster             =  -3.20      261  |   -1.53 2942 |   -1.67 3044 |  -14.50 2854 |  Northern Ky.
3137  Kendall Blue              =  -3.20      204  |   -0.57 2249 |   -2.63 3249 |   -8.74 2420 |  St. Thomas (MN)
3138  Roderick Williams Jr      =  -3.20      169  |   -1.56 2956 |   -1.63 3029 |  -16.56 2964 |  South Alabama
3139  Lance Stone               =  -3.21      295  |   -1.13 2708 |   -2.07 3160 |  -20.45 3099 |  Detroit Mercy
3140  Chas Lewless              =  -3.22      405  |   -1.24 2781 |   -1.98 3138 |  -14.94 2878 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Kobe Edwards              =  -3.25      141  |   -1.59 2969 |   -1.66 3042 |  -15.60 2908 |  Col. of Charleston
3142  Devin Booker              =  -3.25      272  |   -1.82 3063 |   -1.43 2923 |  -14.90 2874 |  La Salle
3143  Deandre Jones             =  -3.27      214  |   -2.46 3212 |   -0.81 2480 |  -23.62 3160 |  Cleveland St.
3144  Kahlil Singleton          =  -3.27      391  |   -1.73 3028 |   -1.54 2981 |  -16.36 2952 |  LSU New Orleans
3145  Xavier Istomin-Monroe     =  -3.30      163  |   -1.39 2877 |   -1.91 3119 |  -29.92 3233 |  Detroit Mercy
3146  Michael Wilson Jr.        =  -3.32      438  |   -1.97 3123 |   -1.34 2872 |  -17.74 3011 |  Canisius
3147  Alex Montes               =  -3.32      174  |   -1.20 2762 |   -2.12 3170 |  -32.68 3251 |  Florida A&M
3148  Anthony Arrington, Jr.    =  -3.33      341  |   -1.26 2791 |   -2.07 3159 |  -16.41 2956 |  Mount St. Mary's
3149  Shaedon Simpson           =  -3.34      129  |   -2.09 3157 |   -1.25 2823 |  -23.87 3164 |  Saint Peter's
3150  Max Ortega                =  -3.34      119  |   -1.92 3098 |   -1.42 2919 |  -27.96 3216 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Jacen Holloway            =  -3.35      388  |   -2.77 3243 |   -0.59 2268 |   -8.45 2381 |  Army West Point
3152  Rex Stirling              =  -3.35      147  |   -1.88 3082 |   -1.47 2946 |  -29.70 3231 |  Jacksonville
3153  Braylhan Thomas           =  -3.36      203  |   -1.86 3077 |   -1.50 2955 |  -35.51 3260 |  Alcorn
3154  Cortez Graham-Howard      =  -3.37      145  |   -2.11 3164 |   -1.26 2830 |  -28.25 3221 |  North Ala.
3155  Camden Thompson           =  -3.38      228  |   -1.16 2734 |   -2.22 3190 |  -25.43 3192 |  Oakland
3156  Matt Anglo                =  -3.38      225  |   -0.85 2474 |   -2.53 3235 |  -32.04 3248 |  Mississippi Val.
3157  Jaden Ellis               =  -3.39      150  |   -2.11 3165 |   -1.27 2837 |  -19.20 3057 |  Army West Point
3158  Nathan Ojukwu             =  -3.39      154  |   -1.15 2720 |   -2.24 3194 |  -21.54 3122 |  Northwestern St.
3159  Grant Whitaker            =  -3.40      167  |   -1.06 2657 |   -2.33 3208 |  -22.74 3143 |  Bellarmine
3160  Nick Jones                =  -3.40      279  |   -1.35 2847 |   -2.05 3154 |  -18.45 3037 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Ayden Carter              =  -3.41      270  |   -0.84 2463 |   -2.57 3245 |  -20.56 3104 |  Detroit Mercy
3162  Ace Valentine             =  -3.41      324  |   -1.05 2652 |   -2.36 3211 |  -17.22 2994 |  Robert Morris
3163  Zine Eddine Bedri         =  -3.41      160  |   -1.00 2608 |   -2.41 3219 |  -10.53 2581 |  San Jose St.
3164  Kehlin Farooq             =  -3.42      267  |   -1.12 2699 |   -2.30 3201 |  -25.33 3190 |  Texas Southern
3165  Ben Kalonji               =  -3.43      237  |   -2.75 3241 |   -0.68 2363 |  -22.11 3137 |  Chicago St.
3166  Makoi Mabor Makoi         =  -3.43      295  |   -1.98 3130 |   -1.45 2933 |  -16.30 2948 |  Mercer
3167  AJ Dent                   =  -3.43      387  |   -3.45 3270 |   +0.02 1636 |  -14.07 2818 |  Nicholls
3168  Kaden Stuckey             =  -3.44      162  |   -1.32 2835 |   -2.11 3169 |  -27.17 3210 |  Le Moyne
3169  Olavi Suutela             =  -3.44      151  |   -0.88 2504 |   -2.56 3240 |  -19.54 3069 |  UC San Diego
3170  Jeremiah Kwarteng         =  -3.49      324  |   -2.36 3201 |   -1.13 2744 |  -20.77 3108 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Tayeshawn Cunningham-Pemb =  -3.49      331  |   -1.57 2960 |   -1.91 3117 |  -14.95 2880 |  Quinnipiac
3172  Tayshaun Wells            =  -3.49      243  |   -2.11 3163 |   -1.38 2890 |  -23.60 3159 |  Gardner-Webb
3173  Danny Stephens            =  -3.50      239  |   -2.61 3229 |   -0.88 2551 |  -16.38 2955 |  Western Ill.
3174  Malek Robinson            =  -3.50      331  |   -2.15 3170 |   -1.35 2877 |  -19.72 3078 |  Chicago St.
3175  Jermaine Coleman          =  -3.52      135  |   -1.94 3106 |   -1.57 2995 |  -27.24 3212 |  Youngstown St.
3176  Rob Diaz III              =  -3.53      355  |   -1.77 3045 |   -1.76 3076 |  -13.18 2760 |  North Dakota St.
3177  Ries Naugle               =  -3.54      382  |   -2.16 3172 |   -1.38 2892 |  -14.13 2824 |  USC Upstate
3178  Andre Pasha               =  -3.56      392  |   -1.91 3096 |   -1.64 3032 |  -13.44 2776 |  Bryant
3179  Kelcy Phipps              =  -3.56      288  |   -1.71 3020 |   -1.85 3104 |  -16.18 2940 |  UNC Asheville
3180  Gabe Pickens              =  -3.56      136  |   -1.76 3042 |   -1.80 3089 |  -23.11 3150 |  New Mexico St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Ralph Martino Jr.         =  -3.56      239  |   -1.42 2892 |   -2.14 3178 |  -31.63 3246 |  Florida A&M
3182  Mario Tatum, Jr.          =  -3.56      406  |   -1.72 3025 |   -1.84 3102 |  -14.78 2866 |  NJIT
3183  Calvin Sirmans            =  -3.57      360  |   -1.25 2787 |   -2.32 3203 |  -33.95 3254 |  Alcorn
3184  Trent Edwards             =  -3.58      400  |   -3.28 3261 |   -0.30 1958 |  -18.40 3033 |  Morgan St.
3185  James Dyson-Merwe         =  -3.58      116  |   -1.92 3099 |   -1.66 3037 |  -24.09 3167 |  Evansville
3186  Keenan Garner             =  -3.58      339  |   -0.86 2494 |   -2.72 3255 |  -15.43 2902 |  Central Mich.
3187  Cade Orness               =  -3.58      175  |   -2.89 3248 |   -0.69 2386 |  -22.86 3146 |  Mount St. Mary's
3188  Braylon Johnson           =  -3.60      195  |   -1.27 2799 |   -2.33 3204 |  -41.35 3271 |  Ark.-Pine Bluff
3189  Marcos Gonzales           =  -3.61      137  |   -0.93 2552 |   -2.69 3253 |  -27.79 3214 |  The Citadel
3190  Deraje Agbaosi            =  -3.61      357  |   -2.54 3221 |   -1.08 2709 |  -17.90 3013 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Tyler Spratt              =  -3.62      328  |   -1.30 2825 |   -2.32 3202 |  -20.96 3111 |  Detroit Mercy
3192  James Jones               =  -3.62      236  |   -3.07 3257 |   -0.55 2229 |  -18.77 3046 |  Central Conn. St.
3193  Jozohn Price              =  -3.63      143  |   -1.12 2701 |   -2.51 3231 |  -32.99 3253 |  N.C. Central
3194  Davius Loury              =  -3.65      192  |   -2.15 3169 |   -1.50 2953 |  -28.16 3218 |  Chicago St.
3195  Darrion Sutton            =  -3.65      255  |   -1.09 2673 |   -2.57 3244 |  -18.82 3047 |  Southeast Mo. St.
3196  Josh Smith                =  -3.66      182  |   -1.11 2694 |   -2.54 3237 |  -10.11 2543 |  Duquesne
3197  Josiah Coleman            =  -3.66      365  |   -4.49 3276 |   +0.82  820 |  -13.57 2785 |  New Hampshire
3198  Dramane Camara            =  -3.67      282  |   -1.70 3018 |   -1.97 3134 |  -21.47 3121 |  Norfolk St.
3199  Caden Hawkins             =  -3.67      106  |   -1.68 3011 |   -1.99 3140 |  -22.89 3147 |  Southern Ill.
3200  Mark Butler               =  -3.68      329  |   -1.63 2991 |   -2.04 3152 |  -21.22 3117 |  Rider


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Tyrell Bowles             =  -3.68      308  |   -3.25 3260 |   -0.44 2104 |  -20.26 3094 |  LIU
3202  Luke Mayberry             =  -3.71      156  |   -2.71 3235 |   -1.00 2646 |  -22.11 3136 |  Navy
3203  Khalil Badru              =  -3.71      232  |   -0.47 2167 |   -3.24 3269 |  -13.20 2762 |  Vermont
3204  Elijah Mitchell           =  -3.72      304  |   -2.44 3208 |   -1.29 2845 |  -30.13 3236 |  Prairie View
3205  DeAndre Craig             =  -3.72      357  |   -0.82 2444 |   -2.91 3261 |  -12.02 2688 |  Purdue Fort Wayne
3206  Jahmari Hamilton-Brown    =  -3.73      157  |   -2.13 3166 |   -1.60 3010 |  -46.20 3274 |  Ark.-Pine Bluff
3207  Daniel Dormu              =  -3.73      259  |   -1.50 2934 |   -2.22 3191 |  -28.48 3223 |  Southern U.
3208  Marqueas Bell             =  -3.73      296  |   -1.39 2881 |   -2.33 3207 |  -16.11 2937 |  Southeast Mo. St.
3209  Nate Fouts                =  -3.73      342  |   -2.27 3188 |   -1.46 2941 |  -21.16 3116 |  Canisius
3210  Jayden Kelsey             =  -3.76      182  |   -1.89 3084 |   -1.88 3106 |  -17.03 2984 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Pavle Stosic              =  -3.76      204  |   -0.80 2431 |   -2.96 3264 |  -25.38 3191 |  FDU
3212  Karris Bilal              =  -3.76      479  |   -2.76 3242 |   -1.01 2650 |  -20.98 3112 |  Texas Southern
3213  Carter Berg-McLean        =  -3.77      381  |   -2.19 3173 |   -1.58 3001 |  -15.94 2928 |  Loyola Maryland
3214  Kean Webb                 =  -3.77      224  |   -2.33 3196 |   -1.44 2930 |  -21.97 3132 |  UAlbany
3215  John Kelly                =  -3.79      280  |   -3.02 3254 |   -0.77 2451 |  -19.40 3064 |  NJIT
3216  Devin Ceaser              =  -3.81      258  |   -3.34 3266 |   -0.46 2126 |  -19.22 3058 |  UMBC
3217  Alfred Worrell Jr.        =  -3.81      401  |   -1.25 2786 |   -2.56 3239 |  -18.99 3053 |  Morgan St.
3218  Aidan Richard             =  -3.82      400  |   -2.89 3247 |   -0.93 2592 |  -16.62 2967 |  Holy Cross
3219  Juaquin Dixon             =  -3.83      205  |   -2.36 3204 |   -1.47 2943 |  -22.83 3145 |  West Ga.
3220  Nicholas McLean           =  -3.84      188  |   -1.74 3035 |   -2.10 3163 |  -19.98 3086 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Juok Riak                 =  -3.84      148  |   -1.28 2801 |   -2.56 3241 |  -29.60 3229 |  Southern Utah
3222  Mike James                =  -3.85      292  |   -1.77 3044 |   -2.08 3161 |  -25.67 3195 |  Alabama St.
3223  Marko Markovic            =  -3.86      131  |   -2.89 3249 |   -0.96 2617 |  -30.34 3237 |  East Texas A&M
3224  Elijah Elliott            =  -3.88      349  |   -1.96 3118 |   -1.91 3118 |  -14.84 2870 |  North Florida
3225  Deondrea Lindsey          =  -3.88      220  |   -2.66 3232 |   -1.21 2806 |  -14.18 2830 |  Tennessee St.
3226  Chandler Davis            =  -3.93      223  |   -2.53 3220 |   -1.40 2906 |  -31.70 3247 |  Florida A&M
3227  Jordan Lowery             =  -3.94      218  |   -1.65 2997 |   -2.29 3199 |  -24.51 3178 |  Cleveland St.
3228  Jahseem Felton            =  -3.96      137  |   -1.89 3087 |   -2.07 3158 |  -41.63 3272 |  Alcorn
3229  Godswill Erheriene        =  -3.98      407  |   -1.85 3071 |   -2.13 3175 |  -20.16 3090 |  UIW
3230  Josh Pratt                =  -3.98      291  |   -1.96 3117 |   -2.02 3144 |   -4.79 2032 |  Columbia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3231  Jalen Brown               =  -3.99      221  |   -2.33 3195 |   -1.66 3038 |  -20.84 3109 |  Montana
3232  Rayvon Griffith           =  -4.00      272  |   +0.20 1496 |   -4.21 3276 |  -23.78 3162 |  Cleveland St.
3233  Jai’chaunn Hayes          =  -4.04      298  |   -1.97 3122 |   -2.06 3155 |  -39.85 3267 |  Ark.-Pine Bluff
3234  Denver Anglin             =  -4.05      393  |   -1.56 2953 |   -2.49 3228 |   -9.79 2515 |  Merrimack
3235  LeBron Thomas             =  -4.05      121  |   -1.91 3097 |   -2.13 3177 |  -26.44 3202 |  Green Bay
3236  Drew McKenna              =  -4.06      287  |   -3.28 3262 |   -0.78 2455 |  -17.37 2997 |  New Hampshire
3237  Vince Buzelis             =  -4.07      388  |   -2.31 3192 |   -1.76 3077 |  -10.67 2601 |  South Dakota
3238  MACALEAB.RICH             =  -4.08      140  |   -2.25 3186 |   -1.84 3101 |  -46.82 3275 |  Ark.-Pine Bluff
3239  Dayjaun Anderson          =  -4.10      497  |   -1.68 3015 |   -2.42 3220 |  -18.95 3052 |  ULM
3240  Tory James Jr.            =  -4.10      300  |   -2.20 3180 |   -1.90 3113 |  -31.63 3245 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3241  Victor Ezeh               =  -4.17      322  |   -3.35 3267 |   -0.82 2493 |  -26.92 3208 |  UMES
3242  Bryan Akanmu              =  -4.19      114  |   -1.14 2719 |   -3.05 3266 |  -40.99 3269 |  Chicago St.
3243  Alvin Cole                =  -4.22      297  |   -2.61 3228 |   -1.61 3020 |  -29.58 3228 |  UMES
3244  Geoff Sprouse             =  -4.22      365  |   -3.03 3256 |   -1.19 2786 |  -18.42 3036 |  Mercyhurst
3245  Zach Kraft                =  -4.26      291  |   -1.61 2981 |   -2.64 3251 |  -16.02 2931 |  North Dakota
3246  Nikk Williams             =  -4.31      254  |   -3.97 3274 |   -0.34 1991 |  -32.89 3252 |  Jackson St.
3247  Gabriel Martinez          =  -4.32      367  |   -1.99 3131 |   -2.33 3206 |  -31.33 3242 |  Mississippi Val.
3248  Trenton Ruth              =  -4.34      304  |   -2.62 3230 |   -1.72 3062 |  -18.40 3034 |  Stonehill
3249  Ben Pearce                =  -4.35      325  |   -2.47 3215 |   -1.88 3107 |  -13.55 2783 |  Manhattan
3250  CJ Smith                  =  -4.38      283  |   -1.77 3046 |   -2.61 3248 |  -39.78 3266 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3251  Patrick O'Brien           =  -4.44      211  |   -3.78 3272 |   -0.66 2346 |  -25.04 3183 |  Bucknell
3252  Shelton Henton            =  -4.45      212  |   -1.93 3102 |   -2.52 3232 |  -18.16 3023 |  Lafayette
3253  Flash Burton              =  -4.46      357  |   -2.36 3202 |   -2.10 3164 |  -19.38 3063 |  UMBC
3254  Markus Blackwell          =  -4.46      137  |   -2.77 3244 |   -1.69 3055 |  -37.28 3262 |  Eastern Ill.
3255  Gideon Ekukwai            =  -4.50      221  |   -1.77 3043 |   -2.73 3256 |  -19.78 3079 |  Delaware St.
3256  Brandon Weston            =  -4.59      275  |   -2.03 3138 |   -2.56 3242 |  -20.19 3092 |  Southern Miss.
3257  Jaden Miller              =  -4.60      208  |   -1.04 2639 |   -3.57 3273 |  -32.17 3249 |  Eastern Ill.
3258  Everett Barnes            =  -4.62      227  |   -2.84 3245 |   -1.78 3081 |  -24.43 3173 |  Loyola Maryland
3259  Micah Bell                =  -4.65      227  |   -2.72 3238 |   -1.93 3129 |  -34.91 3259 |  Prairie View
3260  Dorian McMillian          =  -4.66      460  |   -3.23 3259 |   -1.43 2921 |  -26.69 3205 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3261  Jesse Mcintosh            =  -4.67      203  |   -1.03 2634 |   -3.64 3274 |  -22.28 3138 |  William & Mary
3262  Trey Thomas               =  -4.72      386  |   -2.47 3216 |   -2.25 3196 |  -34.04 3255 |  Alcorn
3263  Armari Carraway           =  -4.79      204  |   -2.08 3153 |   -2.72 3254 |  -29.69 3230 |  Chicago St.
3264  Bryce Baker               =  -4.84      392  |   -1.49 2925 |   -3.35 3271 |  -21.46 3120 |  Rider
3265  Josh Powell               =  -4.90      248  |   -2.02 3136 |   -2.88 3259 |  -40.78 3268 |  Alcorn
3266  Killian Gribben           =  -4.92      228  |   -3.29 3264 |   -1.63 3027 |  -24.50 3176 |  Maine
3267  Preist Ryan               =  -4.92      388  |   -2.68 3233 |   -2.24 3193 |  -20.09 3087 |  Canisius
3268  Daisean Williford         =  -5.05      369  |   -2.09 3158 |   -2.96 3263 |  -29.93 3234 |  Florida A&M
3269  Jalen Tatum               =  -5.18      406  |   -3.30 3265 |   -1.88 3109 |  -38.05 3264 |  Ark.-Pine Bluff
3270  Kalli Johnson             =  -5.34      244  |   -2.35 3200 |   -3.00 3265 |  -43.80 3273 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 31
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3271  Clinton Efinda            =  -5.36      431  |   -2.46 3213 |   -2.90 3260 |  -21.06 3114 |  Canisius
3272  Ma'Kye Taylor             =  -5.65      349  |   -2.71 3236 |   -2.93 3262 |  -38.34 3265 |  Alcorn
3273  Jaden Kempson             =  -5.91      375  |   -3.87 3273 |   -2.03 3150 |  -31.03 3239 |  Florida A&M
3274  Treven Raymon             =  -6.22      237  |   -2.73 3239 |   -3.49 3272 |  -28.24 3220 |  South Carolina St.
3275  Saadiq Moore              =  -6.77      324  |   -4.30 3275 |   -2.47 3227 |  -34.51 3257 |  UMES
3276  Creed Williamson          =  -7.21      324  |   -3.52 3271 |   -3.68 3275 |  -48.05 3276 |  Ark.-Pine Bluff
```
