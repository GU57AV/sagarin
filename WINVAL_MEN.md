# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-21. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 21 Monday, 2146 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 99+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.6 points
per 40 minutes; pace = 69.8 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Motiejus Krivas           =  +7.33      396  |   +4.42    4 |   +2.91   23 |  +24.45   68 |  Arizona
   2  Tyler Tanner              =  +7.24      413  |   +3.21   36 |   +4.03    3 |  +31.86    8 |  Vanderbilt
   3  Pryce Sandfort            =  +6.69      408  |   +5.34    1 |   +1.35  426 |  +26.05   43 |  Nebraska
   4  Quinn Ellis               =  +6.54      447  |   +3.50   20 |   +3.04   19 |  +20.99  149 |  St. John's (NY)
   5  Austin Goosby             =  +6.40      376  |   +2.61   99 |   +3.79    5 |  +30.13   13 |  Texas
   6  Dedan Thomas Jr.          =  +6.26      405  |   +3.33   29 |   +2.93   22 |  +22.92  100 |  Houston
   7  Quentin Coleman           =  +6.15      329  |   +4.89    3 |   +1.25  478 |  +29.05   18 |  Illinois
   8  Andrej Stojakovic         =  +5.93      339  |   +5.25    2 |   +0.68  891 |  +29.05   19 |  Illinois
   9  Mason Falslev             =  +5.84      422  |   +4.26    5 |   +1.58  306 |  +25.64   50 |  Utah St.
  10  Caleb Holt                =  +5.77      406  |   +3.35   27 |   +2.42   64 |  +21.18  139 |  Arizona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Shelton Henderson         =  +5.77      417  |   +1.65  372 |   +4.12    2 |  +26.59   41 |  Miami (FL)
  12  Donovan Dent              =  +5.68      425  |   +2.96   56 |   +2.72   37 |  +23.22   94 |  LSU
  13  Brady Koehler             =  +5.61      408  |   +4.14    7 |   +1.48  357 |  +18.24  228 |  Notre Dame
  14  Dallin Hall               =  +5.59      435  |   +4.18    6 |   +1.41  395 |  +24.82   59 |  Utah St.
  15  Cayden Boozer             =  +5.55      308  |   +2.65   92 |   +2.90   24 |  +22.81  105 |  Duke
  16  Brayden Shorter           =  +5.48      309  |   +2.81   76 |   +2.67   45 |  +28.45   24 |  Murray St.
  17  Tomislav Ivisic           =  +5.45      289  |   +3.94   11 |   +1.51  338 |  +31.90    7 |  Illinois
  18  Jaeden Mustaf             =  +5.44      341  |   +2.75   84 |   +2.69   43 |  +27.22   34 |  Indiana
  19  Tounde Yessoufou          =  +5.42      350  |   +1.87  286 |   +3.56    8 |  +22.51  110 |  St. John's (NY)
  20  Robert Wright III         =  +5.24      290  |   +3.75   14 |   +1.49  348 |  +23.22   92 |  BYU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Johann Grünloh            =  +5.24      388  |   +1.79  319 |   +3.45    9 |  +22.98   98 |  Virginia
  22  Jaylen Petty              =  +5.21      340  |   +3.00   51 |   +2.21  102 |  +25.74   47 |  UCLA
  23  Ben Henshall              =  +5.08      299  |   +2.79   81 |   +2.30   85 |  +25.17   55 |  Ole Miss
  24  Darren Harris             =  +5.08      357  |   +4.06    8 |   +1.02  630 |  +25.73   48 |  Indiana
  25  Royce Parham              =  +5.05      361  |   +2.55  111 |   +2.50   58 |  +21.79  125 |  Marquette
  26  Brent Bland               =  +4.98      225  |   +3.04   48 |   +1.94  159 |  +33.68    4 |  Miami (FL)
  27  Zavier Zens               =  +4.95      277  |   +3.47   21 |   +1.48  354 |  +29.33   17 |  Illinois
  28  Cruz Davis                =  +4.94      398  |   +1.49  449 |   +3.44   10 |  +20.31  166 |  Texas Tech
  29  Brandon Williams          =  +4.87      205  |   +2.92   63 |   +1.95  157 |  +35.17    2 |  UCLA
  30  Lincoln Williams          =  +4.86      207  |   +3.81   12 |   +1.05  609 |  +31.73    9 |  Illinois


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Jeremy Dent-Smith         =  +4.82      367  |   +3.70   17 |   +1.12  572 |  +13.80  431 |  Saint Mary's (CA)
  32  Nikola Kusturica          =  +4.82      352  |   +2.43  136 |   +2.38   69 |  +24.18   71 |  UCLA
  33  Michael Ruzic             =  +4.80      283  |   +2.54  115 |   +2.26   94 |  +27.13   35 |  LSU
  34  Asim Djulovic             =  +4.79      368  |   +3.34   28 |   +1.45  368 |  +16.44  297 |  Butler
  35  Ethan Brown               =  +4.73      345  |   +2.54  116 |   +2.20  104 |  +27.39   33 |  Illinois
  36  Urban Klavzar             =  +4.73      301  |   +2.82   74 |   +1.91  165 |  +22.08  117 |  Florida
  37  Jalil Bethea              =  +4.73      305  |   +2.08  219 |   +2.65   47 |  +23.22   93 |  Pittsburgh
  38  Thijs De Ridder           =  +4.70      355  |   +2.88   67 |   +1.82  194 |  +23.30   88 |  Virginia
  39  Chase Foster              =  +4.70      413  |   +2.94   60 |   +1.77  209 |  +19.85  173 |  Pittsburgh
  40  Adam Clark                =  +4.70      384  |   +2.70   87 |   +2.00  137 |  +21.67  129 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  Miles Heide               =  +4.68      244  |   +1.53  426 |   +3.14   14 |  +24.35   69 |  Virginia Tech
  42  Tre White                 =  +4.60      369  |   +2.34  154 |   +2.26   95 |  +17.41  256 |  Kansas
  43  Joseph Tugler             =  +4.58      330  |   +2.85   70 |   +1.73  226 |  +21.12  142 |  Houston
  44  John Mobley Jr.           =  +4.57      426  |   +3.71   16 |   +0.86  746 |  +10.93  622 |  Ohio St.
  45  Braden Huff               =  +4.55      346  |   +2.45  133 |   +2.10  120 |  +12.43  510 |  Gonzaga
  46  David Punch               =  +4.52      369  |   +3.42   24 |   +1.11  580 |  +25.85   46 |  Texas
  47  Joe Philon III            =  +4.47      248  |   +2.55  112 |   +1.92  162 |  +29.44   16 |  UCLA
  48  Narcisse Ngoy             =  +4.47      191  |   +1.36  527 |   +3.11   18 |  +27.71   31 |  Auburn
  49  Thomas Haugh              =  +4.46      411  |   +3.80   13 |   +0.67  910 |  +17.03  269 |  Florida
  50  Alijah Arenas             =  +4.46      421  |   +2.26  173 |   +2.20  103 |  +17.82  242 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Caleb Gaskins             =  +4.45      294  |   +1.15  654 |   +3.30   12 |  +31.44   10 |  Miami (FL)
  52  Jake Hall                 =  +4.45      399  |   +2.30  162 |   +2.15  111 |  +12.24  529 |  New Mexico
  53  Josh Clark                =  +4.43      182  |   +3.01   50 |   +1.42  390 |  +29.64   15 |  Marquette
  54  Jordan Scott              =  +4.42      296  |   +1.91  271 |   +2.51   57 |  +16.85  282 |  Michigan St.
  55  Jermaine O'Neal Jr.       =  +4.42      166  |   +2.43  138 |   +1.99  140 |  +33.73    3 |  SMU
  56  JJ Andrews                =  +4.42      245  |   +2.02  241 |   +2.40   66 |  +21.01  146 |  Arkansas
  57  Cale Jacobsen             =  +4.41      346  |   +1.06  707 |   +3.35   11 |  +23.06   97 |  Nebraska
  58  Matas Vokietaitis         =  +4.40      350  |   +1.60  395 |   +2.80   32 |  +27.03   37 |  Texas
  59  Tre Singleton             =  +4.39      375  |   +1.28  579 |   +3.12   17 |  +21.23  137 |  Iowa St.
  60  Amari Allen               =  +4.38      423  |   +2.89   65 |   +1.49  351 |   +7.37  911 |  Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Baba Oladotun             =  +4.35      239  |   +1.49  453 |   +2.86   27 |  +17.59  252 |  Maryland
  62  Robert Fields             =  +4.35      325  |   +2.77   83 |   +1.58  308 |  +23.40   86 |  Texas St.
  63  Kevair Kennedy            =  +4.34      423  |   +3.23   33 |   +1.11  577 |  +16.39  300 |  Wake Forest
  64  Ryan Moesch               =  +4.34      352  |   +2.28  164 |   +2.06  125 |  +20.90  151 |  Syracuse
  65  Jamichael Stillwell       =  +4.31      256  |   +1.37  520 |   +2.95   21 |  +22.47  112 |  Texas Tech
  66  Samet Yigitoglu           =  +4.31      256  |   +1.71  343 |   +2.59   51 |  +27.97   30 |  Indiana
  67  Isaiah Johnson            =  +4.29      386  |   +2.27  168 |   +2.02  133 |  +23.69   81 |  Texas
  68  Jeremy Fears Jr.          =  +4.28      353  |   +1.99  252 |   +2.29   87 |  +16.46  296 |  Michigan St.
  69  Isaac Asuma               =  +4.28      382  |   +1.99  253 |   +2.29   89 |  +17.53  254 |  Minnesota
  70  Lovro Urbiha              =  +4.27      340  |   +2.35  149 |   +1.92  164 |  +20.31  165 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Trevan Leonhardt          =  +4.27      227  |   +2.64   93 |   +1.63  283 |  +31.01   11 |  Nebraska
  72  Kashie Natt               =  +4.27      371  |   +3.24   32 |   +1.03  621 |  +18.51  215 |  Oklahoma St.
  73  J.P. Estrella             =  +4.27      337  |   +3.41   25 |   +0.86  741 |  +11.85  560 |  Michigan
  74  Adrien Stevens            =  +4.26      336  |   +2.50  122 |   +1.76  212 |  +20.87  153 |  Marquette
  75  Ryan Prather Jr.          =  +4.26      380  |   +2.04  231 |   +2.22  101 |  +21.25  136 |  Iowa St.
  76  Dovydas Butka             =  +4.24      394  |   +2.18  192 |   +2.06  123 |  +14.47  404 |  Boise St.
  77  Zak Smrekar               =  +4.22      390  |   +2.55  113 |   +1.67  256 |  +17.78  244 |  Boston College
  78  Coen Carr                 =  +4.21      263  |   +1.97  257 |   +2.24   98 |  +19.58  183 |  Michigan St.
  79  Tyran Stokes              =  +4.20      286  |   +2.04  234 |   +2.16  109 |  +18.81  204 |  Kansas
  80  Sananda Fru               =  +4.19      301  |   +0.51 1146 |   +3.68    6 |  +22.86  102 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Sebastian Williams-Adams  =  +4.19      312  |   +2.36  148 |   +1.83  193 |  +29.76   14 |  Vanderbilt
  82  Brandon Benjamin          =  +4.18      258  |   +1.68  356 |   +2.50   59 |  +23.92   75 |  Boston College
  83  Tyler Tejada              =  +4.17      317  |   +2.21  186 |   +1.96  151 |  +20.47  163 |  Cincinnati
  84  Seydou Traore             =  +4.17      280  |   +2.81   78 |   +1.36  419 |  +23.74   79 |  West Virginia
  85  Sam Lewis                 =  +4.17      364  |   +1.81  311 |   +2.35   73 |  +21.88  121 |  Virginia
  86  Chandler Bing             =  +4.16      329  |   +2.52  118 |   +1.64  280 |  +28.87   21 |  Vanderbilt
  87  Eric Dailey Jr.           =  +4.16      327  |   +1.88  281 |   +2.28   91 |  +23.85   77 |  UCLA
  88  Braylon Mullins           =  +4.16      334  |   +3.28   30 |   +0.87  732 |  +16.80  285 |  UConn
  89  Adonis Ratliff            =  +4.16      240  |   +2.56  108 |   +1.59  300 |  +24.52   65 |  Southern California
  90  Paul Djobet               =  +4.14      397  |   +2.23  181 |   +1.91  168 |  +21.22  138 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Martin Somerville         =  +4.10      299  |   +2.79   80 |   +1.31  450 |  +24.24   70 |  West Virginia
  92  Tamin Lipsey              =  +4.09      389  |   -0.39 2091 |   +4.48    1 |  +21.26  135 |  Iowa St.
  93  Leroy Blyden Jr.          =  +4.03      359  |   +1.14  661 |   +2.90   25 |  +16.99  274 |  Kansas
  94  Trey Kaufman-Renn         =  +4.03      327  |   +1.23  608 |   +2.80   31 |  +17.85  241 |  Kansas
  95  Elijah Perryman           =  +4.02      213  |   +2.70   88 |   +1.32  445 |  +25.31   52 |  Cincinnati
  96  Tae Simmons               =  +4.02      253  |   +3.15   40 |   +0.88  729 |  +18.36  223 |  San Diego St.
  97  Ben Hammond               =  +4.00      380  |   +2.35  150 |   +1.65  267 |  +18.43  221 |  Virginia Tech
  98  Peter Bandelj             =  +3.99      315  |   +1.52  442 |   +2.47   60 |  +15.54  354 |  Nevada
  99  Jacob Cofie               =  +3.98      288  |   +1.11  675 |   +2.87   26 |  +21.77  126 |  Southern California
 100  Trevin Jirak              =  +3.98      256  |   +2.83   73 |   +1.15  547 |  +21.65  130 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Layden Blocker            =  +3.97      335  |   +0.96  785 |   +3.01   20 |  +15.66  346 |  DePaul
 102  Bryce Lindsay             =  +3.96      312  |   +2.86   69 |   +1.10  582 |  +22.81  104 |  Indiana
 103  Sadiq White Jr.           =  +3.95      285  |   +2.05  228 |   +1.90  171 |  +21.84  123 |  Syracuse
 104  Nojus Indrusaitis         =  +3.94      324  |   +2.99   53 |   +0.95  684 |  +15.92  332 |  California
 105  Santiago Trouet           =  +3.93      254  |   +1.67  359 |   +2.26   96 |  +25.09   56 |  Ole Miss
 106  Cooper Koch               =  +3.92      339  |   +2.23  180 |   +1.69  249 |  +17.78  245 |  Iowa
 107  Moustapha Thiam           =  +3.92      230  |   +2.57  107 |   +1.35  425 |  +15.17  373 |  Michigan
 108  Stefan Vaaks              =  +3.92      312  |   +3.44   23 |   +0.48 1106 |  +26.02   44 |  Illinois
 109  Flory Bidunga             =  +3.90      375  |   +2.60  101 |   +1.30  457 |  +11.24  600 |  Louisville
 110  Tyshawn Archie            =  +3.90      191  |   +1.57  410 |   +2.33   79 |  +32.02    6 |  Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  JJ Mandaquit              =  +3.88      429  |   +1.56  417 |   +2.32   82 |  +16.88  280 |  Arizona
 112  Damarion Dennis           =  +3.88      248  |   +1.18  637 |   +2.69   41 |  +24.62   63 |  Texas Tech
 113  Kam Williams              =  +3.86      198  |   +1.16  651 |   +2.70   40 |  +16.81  283 |  Kentucky
 114  Simon Majok               =  +3.84      213  |   +1.39  512 |   +2.46   61 |  +20.27  167 |  Nevada
 115  Somto Cyril               =  +3.82      288  |   +1.95  263 |   +1.87  183 |  +28.04   28 |  Miami (FL)
 116  Tyler Boston              =  +3.81      353  |   +0.25 1423 |   +3.56    7 |  +17.22  260 |  Seattle U
 117  John Blackwell            =  +3.81      365  |   +2.02  238 |   +1.79  202 |  +17.30  258 |  Duke
 118  Mason Williams            =  +3.78      288  |   +2.09  213 |   +1.69  248 |  +18.50  216 |  Seattle U
 119  Brenen Lorient            =  +3.78      303  |   +2.53  117 |   +1.25  480 |  +20.88  152 |  West Virginia
 120  Jackson Shelstad          =  +3.76      428  |   +1.24  598 |   +2.53   54 |  +10.20  672 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Jackson McAndrew          =  +3.76      271  |   +3.46   22 |   +0.30 1301 |  +15.13  376 |  Creighton
 122  Miles Sadler              =  +3.76      388  |   +2.81   77 |   +0.94  690 |  +19.95  171 |  West Virginia
 123  Abdi Bashir Jr.           =  +3.75      292  |   +2.77   82 |   +0.98  667 |  +24.66   62 |  LSU
 124  Mihailo Petrovic          =  +3.75      222  |   +1.04  725 |   +2.71   39 |  +16.96  276 |  Seton Hall
 125  Gavin Hightower           =  +3.74      235  |   -0.23 1936 |   +3.98    4 |  +17.67  251 |  Providence
 126  Hampton Sanders           =  +3.74      268  |   +2.95   57 |   +0.79  791 |  +16.29  309 |  Columbia
 127  Keanu Dawes               =  +3.74      255  |   +1.87  285 |   +1.87  181 |  +19.89  172 |  Kansas
 128  Kael Combs                =  +3.73      251  |   +2.63   95 |   +1.10  585 |  +19.79  174 |  Iowa
 129  Jayden Ross               =  +3.72      354  |   +1.68  354 |   +2.03  129 |  +16.06  323 |  UConn
 130  Jayden Leverett           =  +3.72      129  |   +2.01  244 |   +1.71  239 |  +38.74    1 |  Vanderbilt


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Davi Remagen              =  +3.71      316  |   +2.52  119 |   +1.19  520 |   +9.35  750 |  UT Martin
 132  Jacob Walker              =  +3.71      359  |   +2.00  250 |   +1.71  236 |  +17.70  247 |  Oklahoma St.
 133  Silas Demary Jr.          =  +3.71      374  |   +2.32  157 |   +1.39  401 |  +14.58  399 |  UConn
 134  Mo Dioubate               =  +3.68      299  |   +2.36  146 |   +1.31  448 |  +22.78  107 |  LSU
 135  Chance Mallory            =  +3.67      346  |   +2.97   54 |   +0.71  871 |  +20.57  158 |  Virginia
 136  Isaac Garrett             =  +3.66      319  |   +1.94  268 |   +1.72  228 |  +18.53  214 |  High Point
 137  Derek Dixon               =  +3.64      432  |   +1.86  289 |   +1.78  205 |  +16.44  298 |  Arizona
 138  Jalen Shelley             =  +3.64      339  |   +2.55  114 |   +1.10  587 |  +19.58  184 |  Texas A&M
 139  Mike McNair, Jr.          =  +3.63      341  |   +2.27  170 |   +1.37  415 |  +11.30  595 |  Maryland
 140  Pavle Nikolic             =  +3.62      190  |   +1.50  447 |   +2.13  116 |  +26.98   38 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Vincent Iwuchukwu         =  +3.62      316  |   +3.71   15 |   -0.09 1734 |  +16.67  288 |  Georgetown
 142  Amadou Seini              =  +3.61      191  |   +1.37  518 |   +2.24   99 |  +27.99   29 |  West Virginia
 143  Baye Ndongo               =  +3.60      408  |   +2.27  167 |   +1.33  439 |  +17.10  264 |  Pittsburgh
 144  Alex Condon               =  +3.60      364  |   +1.90  272 |   +1.70  243 |  +17.02  272 |  Florida
 145  Jalen Cox                 =  +3.60      163  |   +1.08  698 |   +2.52   56 |  +30.86   12 |  Southern California
 146  Aiden Sherrell            =  +3.59      349  |   +2.10  212 |   +1.50  346 |  +24.50   67 |  Indiana
 147  Ace Glass III             =  +3.59      315  |   +2.02  240 |   +1.57  317 |  +28.45   25 |  Vanderbilt
 148  Seth Trimble              =  +3.59      246  |   +2.39  143 |   +1.20  511 |  +11.20  602 |  Louisville
 149  Leon Bond III             =  +3.58      229  |   +0.46 1203 |   +3.12   16 |  +23.74   80 |  Iowa St.
 150  Brayden Fagbemi           =  +3.58      140  |   +0.95  792 |   +2.62   49 |  +26.82   39 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Daniel Freitag            =  +3.57      383  |   +3.10   43 |   +0.47 1115 |  +18.27  226 |  Oregon St.
 152  Josh Hubbard              =  +3.56      425  |   +2.06  225 |   +1.50  344 |  +11.38  590 |  Mississippi St.
 153  Blake Ellwein             =  +3.56      129  |   +1.74  334 |   +1.81  196 |  +22.89  101 |  South Dakota St.
 154  Joel Foxwell              =  +3.55      409  |   +1.67  362 |   +1.88  179 |  +14.71  388 |  Arizona St.
 155  Jason Rivera-Torres       =  +3.55      318  |   +1.14  656 |   +2.40   67 |  +16.36  301 |  High Point
 156  Abass Bodija              =  +3.54      282  |   +1.18  636 |   +2.36   71 |  +15.00  381 |  Fordham
 157  Chase McCarty             =  +3.54      232  |   +0.88  841 |   +2.66   46 |  +20.85  154 |  Houston
 158  Elijah Williams           =  +3.52      221  |   +2.50  124 |   +1.02  628 |  +20.55  160 |  Baylor
 159  Blake Barkley             =  +3.50      260  |   +2.02  237 |   +1.48  355 |  +16.13  318 |  Grand Canyon
 160  DeWayne Brown II          =  +3.48      343  |   +1.05  713 |   +2.43   63 |  +13.42  460 |  Tennessee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Dame Sarr                 =  +3.48      340  |   +1.13  664 |   +2.35   74 |  +17.89  239 |  Duke
 162  Kur Teng                  =  +3.48      179  |   +2.64   94 |   +0.84  756 |  +23.30   89 |  Michigan St.
 163  BJ Davis                  =  +3.48      362  |   +0.88  845 |   +2.60   50 |  +11.54  579 |  Creighton
 164  David Iweze               =  +3.47      117  |   +2.35  151 |   +1.13  564 |  +32.34    5 |  Cincinnati
 165  Thomas Dowd               =  +3.47      303  |   +0.25 1421 |   +3.22   13 |  +17.70  248 |  Auburn
 166  Benjamin Bill             =  +3.47      303  |   +2.47  130 |   +1.00  645 |  +13.17  471 |  St. Bonaventure
 167  Keyshawn Hall             =  +3.46      415  |   +2.34  153 |   +1.12  574 |  +17.39  257 |  St. John's (NY)
 168  Trent Pierce              =  +3.45      327  |   +2.20  188 |   +1.25  483 |  +13.65  442 |  Missouri
 169  Javan Buchanan            =  +3.45      241  |   +1.80  315 |   +1.65  272 |  +22.47  111 |  West Virginia
 170  Gavin Walsh               =  +3.43      340  |   +3.23   34 |   +0.20 1400 |  +13.53  447 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Rodney Brown Jr.          =  +3.43      263  |   +1.07  704 |   +2.37   70 |  +15.38  367 |  Seton Hall
 172  Tim Ibukunoluwa           =  +3.43      502  |   +2.01  242 |   +1.42  392 |   +8.26  835 |  Siena
 173  Ivan Kharchenkov          =  +3.43      351  |   +2.44  134 |   +0.98  663 |  +16.20  314 |  Arizona
 174  Sam Alexis                =  +3.42      219  |   +2.82   75 |   +0.60  967 |  +24.50   66 |  Indiana
 175  Ilias Kamardine           =  +3.41      342  |   +1.19  627 |   +2.22  100 |  +20.60  157 |  Ole Miss
 176  Delrecco Gillespie        =  +3.41      298  |   +1.27  584 |   +2.15  110 |  +19.14  194 |  Houston
 177  Damarius Owens            =  +3.40      208  |   +1.35  537 |   +2.06  122 |  +24.78   60 |  Marquette
 178  Chauncey Wiggins          =  +3.40      164  |   +2.17  194 |   +1.23  492 |  +15.66  345 |  Gonzaga
 179  Isaac Williams            =  +3.40      266  |   +1.49  455 |   +1.91  169 |  +18.21  230 |  Baylor
 180  Quentin Jones             =  +3.39      414  |   +2.86   68 |   +0.53 1039 |  +14.72  387 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Leonardo Marangon         =  +3.39      202  |   +1.48  461 |   +1.91  167 |  +15.85  338 |  Providence
 182  Luka Bogavac              =  +3.39      198  |   +1.34  542 |   +2.05  127 |  +21.85  122 |  Oklahoma St.
 183  DJ Hall                   =  +3.38      387  |   +3.01   49 |   +0.37 1205 |  +19.67  177 |  Texas St.
 184  Kyler Theophile           =  +3.38      280  |   +2.23  182 |   +1.16  538 |  +11.74  568 |  Kennesaw St.
 185  Nikos Chitikoudis         =  +3.35      213  |   +0.96  788 |   +2.39   68 |  +17.82  243 |  Xavier
 186  Patrick Ngongba           =  +3.35      282  |   +0.70  975 |   +2.65   48 |  +17.99  236 |  Duke
 187  Toni Bryant               =  +3.35      336  |   +1.38  517 |   +1.97  149 |  +15.39  366 |  Missouri
 188  William Berg              =  +3.34      270  |   +1.63  380 |   +1.71  234 |  +14.95  384 |  Wichita St.
 189  Chance Gladden            =  +3.34      303  |   +3.27   31 |   +0.06 1570 |  +14.08  419 |  San Diego St.
 190  Armelo Boone              =  +3.34      282  |   +0.98  775 |   +2.36   72 |   +8.92  788 |  Western Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Justin Ray                =  +3.34      348  |   +3.97   10 |   -0.64 2303 |  +15.93  330 |  Wake Forest
 192  Berke Buyuktuncel         =  +3.33      319  |   +2.04  232 |   +1.29  459 |  +26.73   40 |  Vanderbilt
 193  Latrell Allmond           =  +3.32      205  |   +1.73  338 |   +1.59  297 |  +23.39   87 |  Oklahoma St.
 194  Collin Chandler           =  +3.32      268  |   +3.57   19 |   -0.25 1899 |  +19.31  191 |  BYU
 195  Jamichael Davis           =  +3.31      252  |   +2.40  140 |   +0.91  707 |  +17.10  265 |  Rutgers
 196  Bryson Howard             =  +3.30      131  |   +1.42  495 |   +1.89  177 |  +27.08   36 |  Duke
 197  Preston Edmead            =  +3.30      397  |   +3.98    9 |   -0.68 2345 |  +14.04  420 |  NC State
 198  Blake Harper              =  +3.29      348  |   +2.34  152 |   +0.95  687 |  +12.34  515 |  VCU
 199  Christian Bliss           =  +3.27      264  |   +0.99  761 |   +2.28   90 |  +15.49  361 |  Stanford
 200  Brandon Bass Jr.          =  +3.27      238  |   +2.62   97 |   +0.65  928 |  +18.60  208 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  Mason Williams            =  +3.25      230  |   +2.40  141 |   +0.85  750 |  +15.67  343 |  Kentucky
 202  Mercy Miller              =  +3.24      343  |   +2.72   85 |   +0.52 1055 |  +19.47  189 |  Houston
 203  MJ Collins                =  +3.23      328  |   +1.65  371 |   +1.58  311 |  +18.43  220 |  Cincinnati
 204  Anthony Brown Jr          =  +3.23      223  |   +1.21  620 |   +2.02  134 |  +28.56   23 |  Vanderbilt
 205  Kellen Pickett            =  +3.22      346  |   +2.36  147 |   +0.86  743 |  +12.69  499 |  Wright St.
 206  Michael Gray Jr.          =  +3.22      227  |   +0.87  850 |   +2.35   75 |  +15.60  349 |  Wichita St.
 207  Layne Taylor              =  +3.21      434  |   +1.53  429 |   +1.68  253 |   +9.91  704 |  Arkansas St.
 208  Garwey Dual               =  +3.21      204  |   +1.98  254 |   +1.23  493 |  +17.21  261 |  Syracuse
 209  Corey Hadnot II           =  +3.20      240  |   +1.32  558 |   +1.88  178 |  +22.03  118 |  Houston
 210  Aidan Mahaney             =  +3.20      242  |   +1.95  265 |   +1.25  482 |  +18.40  222 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Jalen Stokes              =  +3.16      305  |   +1.52  438 |   +1.64  278 |  +13.41  461 |  UC Davis
 212  Nick Dorn                 =  +3.16      278  |   +1.57  408 |   +1.58  305 |  +24.14   73 |  Miami (FL)
 213  Taj DeGourville           =  +3.16      230  |   +1.58  404 |   +1.58  313 |  +21.91  120 |  Nebraska
 214  Armoni Zeigler            =  +3.15      401  |   +1.52  436 |   +1.63  282 |  +15.46  363 |  Boston College
 215  Gustav Winther            =  +3.14      203  |   +2.08  215 |   +1.06  602 |  +10.34  666 |  Evansville
 216  RJ Keene                  =  +3.13      162  |   +1.46  475 |   +1.68  254 |  +19.55  185 |  NC State
 217  Arafan Diane              =  +3.13      191  |   +1.19  632 |   +1.95  158 |  +24.54   64 |  Houston
 218  Jonathan Powell           =  +3.13      497  |   +1.03  730 |   +2.10  121 |  +15.37  368 |  Pittsburgh
 219  DJ Thomas                 =  +3.13      286  |   +0.38 1289 |   +2.75   34 |  +18.10  234 |  TCU
 220  Brandon Lee               =  +3.13      318  |   +3.04   47 |   +0.08 1542 |  +12.26  527 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Christian Collins         =  +3.12      213  |   +1.62  383 |   +1.50  343 |  +20.56  159 |  Southern California
 222  Damon Wilkinson           =  +3.12      224  |   +1.40  505 |   +1.72  227 |  +22.92   99 |  Nebraska
 223  Drew Cooper               =  +3.12      171  |   +1.71  348 |   +1.41  394 |   +5.73 1060 |  Southeast Mo. St.
 224  Adam Olsen                =  +3.12      280  |   +1.41  498 |   +1.71  240 |  +17.22  259 |  Auburn
 225  Joson Sanon               =  +3.12      307  |   +2.56  109 |   +0.56 1009 |  +21.46  131 |  West Virginia
 226  Karson Templin            =  +3.11      304  |   +2.61  100 |   +0.50 1072 |  +22.72  108 |  Utah St.
 227  Tom Koppens               =  +3.11      246  |   +2.52  120 |   +0.59  976 |   +9.72  725 |  CSU Bakersfield
 228  Isiah Harwell             =  +3.11      314  |   +2.68   90 |   +0.42 1159 |  +10.99  619 |  Gonzaga
 229  Jason Schofield           =  +3.09      235  |   +2.32  159 |   +0.77  813 |  +14.16  417 |  Loyola Chicago
 230  Junior County             =  +3.08      196  |   +1.53  434 |   +1.56  319 |  +18.91  200 |  UConn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Dante Allen               =  +3.08      396  |   +1.61  389 |   +1.47  359 |  +22.25  116 |  Miami (FL)
 232  Rylan Griffen             =  +3.08      329  |   +0.57 1099 |   +2.52   55 |  +16.64  290 |  Texas A&M
 233  Connor May                =  +3.07      162  |   +0.66 1017 |   +2.41   65 |   +9.65  728 |  Yale
 234  Damari Wheeler-Thomas     =  +3.07      395  |   +2.63   96 |   +0.44 1137 |  +12.27  526 |  Boise St.
 235  Luke Wilson               =  +3.06      261  |   +1.63  378 |   +1.43  384 |  +20.12  170 |  Syracuse
 236  Juke Harris               =  +3.06      309  |   +0.80  906 |   +2.25   97 |  +13.96  423 |  Tennessee
 237  François Wibaut           =  +3.04      212  |   +1.61  387 |   +1.43  383 |  +14.21  416 |  Penn St.
 238  Rodney Rice               =  +3.04      380  |   +1.52  441 |   +1.52  336 |  +15.95  326 |  Southern California
 239  Isaac Carr                =  +3.03      286  |   +1.29  573 |   +1.75  216 |  +16.72  287 |  Wake Forest
 240  KJ Lewis                  =  +3.03      327  |   +1.22  614 |   +1.81  198 |  +18.56  212 |  Southern California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Braedan Lue               =  +3.02      189  |   +1.00  747 |   +2.01  136 |  +17.95  237 |  Tennessee
 242  Zymicah Wilkins           =  +3.01      196  |   +3.22   35 |   -0.21 1851 |  +19.71  175 |  NC State
 243  Blue Cain                 =  +3.00      394  |   +1.17  643 |   +1.83  192 |  +13.29  467 |  Georgia
 244  Sebastian Wilkins         =  +3.00      215  |   +1.14  659 |   +1.86  186 |  +18.80  205 |  Duke
 245  Nasir Meyer               =  +3.00      370  |   +1.43  489 |   +1.57  316 |  +13.71  436 |  Wyoming
 246  Kimani Hamilton           =  +3.00      309  |   +1.33  546 |   +1.66  262 |  +12.75  493 |  Mississippi St.
 247  Jordan Ross               =  +2.99      311  |   +2.38  145 |   +0.61  958 |  +13.68  441 |  California
 248  Jalen Reece               =  +2.99      166  |   +1.33  550 |   +1.66  266 |  +26.00   45 |  Texas A&M
 249  Tyler Betsey              =  +2.99      369  |   +1.83  307 |   +1.16  535 |  +15.48  362 |  BYU
 250  Riley Allenspach          =  +2.99      161  |   +2.42  139 |   +0.57 1001 |  +24.84   58 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Aaron McGee               =  +2.98      322  |   +1.49  456 |   +1.49  350 |  +13.71  438 |  Arkansas St.
 252  Juan Fernández            =  +2.97      321  |   +1.08  692 |   +1.88  180 |  +13.34  464 |  South Carolina
 253  Taylen Kinney             =  +2.96      338  |   +2.06  224 |   +0.90  717 |  +15.30  369 |  Kansas
 254  Efrem Johnson             =  +2.96      211  |   +2.13  204 |   +0.83  767 |  +18.86  202 |  Virginia Tech
 255  Ryder Frost               =  +2.95      198  |   +1.35  528 |   +1.60  294 |  +23.26   90 |  George Washington
 256  Kellen Thames             =  +2.95      305  |   +1.41  499 |   +1.54  328 |  +17.69  250 |  Saint Louis
 257  Jaden Bailes              =  +2.95      233  |   +0.62 1044 |   +2.33   81 |  +18.59  211 |  Seattle U
 258  Chance Westry             =  +2.94      258  |   +1.22  609 |   +1.72  230 |  +15.03  379 |  Xavier
 259  Ismaila Diagne            =  +2.94      319  |   +0.96  784 |   +1.98  146 |   +6.40 1000 |  San Francisco
 260  Alex Samodurov            =  +2.94      140  |   +1.35  531 |   +1.59  302 |  +19.49  186 |  North Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Tomislav Buljan           =  +2.94      285  |   +2.49  127 |   +0.45 1131 |  +11.94  551 |  Maryland
 262  Anthony Robinson II       =  +2.92      260  |   +1.53  428 |   +1.39  403 |  +16.11  319 |  Florida St.
 263  Elijah Crawford           =  +2.91      359  |   +1.49  450 |   +1.42  389 |   +9.88  707 |  Villanova
 264  Tate Sage                 =  +2.91      272  |   +1.26  586 |   +1.65  270 |  +17.46  255 |  Iowa
 265  Jack Stanton              =  +2.91      269  |   +2.17  193 |   +0.73  850 |   +7.38  909 |  Princeton
 266  Brian Carter Jr.          =  +2.90      291  |   +1.51  443 |   +1.39  400 |   +5.19 1111 |  William & Mary
 267  Brooks Bahr               =  +2.89      182  |   +1.30  563 |   +1.59  301 |  +18.91  199 |  BYU
 268  Brock Harding             =  +2.89      404  |   +2.30  160 |   +0.59  980 |  +14.64  394 |  TCU
 269  Semaj Stampley            =  +2.89      270  |   +2.90   64 |   -0.00 1646 |  +11.90  557 |  South Dakota St.
 270  Derrion Reid              =  +2.88      325  |   +1.08  690 |   +1.80  201 |  +14.59  398 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Luke Almodovar            =  +2.88      293  |   +2.45  132 |   +0.43 1156 |   +4.62 1161 |  Memphis
 272  Kayden Mingo              =  +2.87      323  |   +1.79  318 |   +1.08  595 |  +13.61  444 |  Baylor
 273  Mackenzie Mgbako          =  +2.87      362  |   +1.85  293 |   +1.01  635 |  +18.16  233 |  Texas A&M
 274  Dylan Mingo               =  +2.87      263  |   +0.95  797 |   +1.92  163 |  +16.72  286 |  Baylor
 275  Nolan Adekunle            =  +2.86      296  |   +1.83  302 |   +1.03  624 |  +21.14  141 |  Virginia
 276  Na'jai Hines              =  +2.86      275  |   +2.27  169 |   +0.59  974 |  +15.63  348 |  UConn
 277  Nick Janowski             =  +2.86      399  |   +1.29  571 |   +1.57  315 |  +14.62  397 |  Davidson
 278  Ben Kopetzki              =  +2.85      374  |   +1.02  737 |   +1.83  191 |   +4.99 1125 |  App State
 279  Boden Kapke               =  +2.85      260  |   +2.14  200 |   +0.71  868 |  +23.19   95 |  Nebraska
 280  Jayden Reid               =  +2.84      422  |   +1.45  477 |   +1.39  399 |   +4.72 1147 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Tristan Reed              =  +2.84      254  |   +1.58  406 |   +1.27  469 |  +13.13  474 |  Mississippi St.
 282  Jarin Stevenson           =  +2.84      357  |   +1.58  403 |   +1.26  474 |   +8.03  853 |  North Carolina
 283  Luke Ertel                =  +2.83      239  |   +2.18  191 |   +0.65  932 |  +11.46  587 |  Purdue
 284  Solomon Callaghan         =  +2.83      367  |   +1.71  349 |   +1.12  567 |  +21.08  145 |  Utah St.
 285  Jaylen Crocker-Johnson    =  +2.83      365  |   +2.49  125 |   +0.33 1257 |  +14.49  402 |  Minnesota
 286  Miro Little               =  +2.81      223  |   +1.17  644 |   +1.64  276 |  +18.47  217 |  UC Santa Barbara
 287  Jasper Johnson            =  +2.81      160  |   +1.01  746 |   +1.80  200 |  +15.70  342 |  Oregon
 288  Jeremiah Anderson         =  +2.81      249  |   +1.48  463 |   +1.33  437 |   +5.02 1122 |  Merrimack
 289  Eduardo Klafke            =  +2.81      401  |   +2.50  123 |   +0.31 1286 |  +12.29  521 |  Butler
 290  Felix Kossaras            =  +2.80      300  |   +1.09  686 |   +1.71  233 |  +19.47  187 |  George Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Elyjah Freeman            =  +2.79      325  |   +1.64  374 |   +1.15  544 |  +24.17   72 |  Texas
 292  Eemeli Yalaho             =  +2.79      177  |   +2.89   66 |   -0.10 1738 |  +19.44  190 |  NC State
 293  Acaden Lewis              =  +2.79      452  |   +1.80  314 |   +0.99  654 |  +22.42  113 |  Miami (FL)
 294  Latrell Davis             =  +2.78      325  |   +2.26  176 |   +0.53 1049 |  +12.14  540 |  San Diego St.
 295  Fred Payne                =  +2.78      349  |   +2.99   52 |   -0.21 1860 |   +9.92  702 |  Oregon
 296  Isaiah West               =  +2.78      278  |   +0.04 1626 |   +2.73   36 |   +8.48  819 |  Belmont
 297  Kahmare Holmes            =  +2.77      209  |   +1.90  274 |   +0.88  731 |  +18.18  232 |  DePaul
 298  Kyan Evans                =  +2.77      393  |   +1.87  283 |   +0.90  716 |  +13.92  425 |  Minnesota
 299  Dra Gibbs-Lawhorn         =  +2.77      326  |   +1.11  677 |   +1.66  263 |  +17.04  268 |  Texas Tech
 300  Xaivian Lee               =  +2.76      274  |   -0.09 1767 |   +2.84   28 |  +11.52  581 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Antwone Woolfolk          =  +2.76      252  |   +0.80  903 |   +1.95  154 |  +12.35  514 |  Miami (OH)
 302  Marcus Scurry             =  +2.76      252  |   +2.32  158 |   +0.44 1145 |   +9.26  763 |  SFA
 303  Mark Morano               =  +2.75      251  |   +1.39  508 |   +1.36  418 |  +23.52   83 |  Syracuse
 304  Sonny Wilson              =  +2.75      478  |   +3.17   38 |   -0.41 2075 |   +8.86  793 |  South Fla.
 305  Markus Burton             =  +2.75      332  |   +1.98  255 |   +0.77  810 |  +21.70  128 |  Indiana
 306  Vangelis Zougris          =  +2.75      374  |   +2.81   79 |   -0.06 1703 |  +10.61  642 |  Saint Mary's (CA)
 307  Omari Witherspoon         =  +2.75      323  |   +0.29 1371 |   +2.45   62 |  +18.45  219 |  George Washington
 308  Jaxon Kohler              =  +2.74      311  |   +2.22  185 |   +0.52 1054 |  +16.59  293 |  BYU
 309  Andrija Grbovic           =  +2.73      166  |   +0.98  774 |   +1.76  215 |  +21.42  132 |  Oklahoma St.
 310  Denzel Aberdeen           =  +2.73      368  |   +2.59  102 |   +0.14 1457 |  +15.55  352 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Aaron Bradshaw            =  +2.72      227  |   +1.05  715 |   +1.67  259 |   +8.79  798 |  Tennessee St.
 312  London Jemison            =  +2.72      246  |   +3.06   45 |   -0.34 1994 |  +10.99  618 |  Alabama
 313  Bruce Branch III          =  +2.72      379  |   -0.06 1734 |   +2.78   33 |  +15.54  353 |  BYU
 314  Divine Ugochukwu          =  +2.71      258  |   +0.70  978 |   +2.02  135 |  +22.28  115 |  LSU
 315  Myles Colvin              =  +2.71      217  |   +1.07  703 |   +1.65  269 |  +19.05  197 |  Cincinnati
 316  Amarri Monroe             =  +2.71      270  |   +2.25  178 |   +0.47 1114 |  +18.94  198 |  Syracuse
 317  Malik Presley             =  +2.70      150  |   +1.19  630 |   +1.51  340 |  +23.23   91 |  George Mason
 318  Tahj Staveskie            =  +2.69      285  |   +0.66 1021 |   +2.03  130 |  +12.79  492 |  Akron
 319  Jordan Butler             =  +2.69      174  |   +1.61  391 |   +1.08  596 |  +16.96  275 |  Furman
 320  Legend Smiley             =  +2.68      382  |   +2.94   61 |   -0.25 1897 |  +17.03  270 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Kyle Jorgensen            =  +2.68      384  |   +1.54  422 |   +1.14  554 |   +7.24  927 |  Colorado St.
 322  Ahmad Nowell              =  +2.68      241  |   +1.87  287 |   +0.81  782 |  +15.92  333 |  VCU
 323  Petar Majstorovic         =  +2.68      353  |   +1.71  345 |   +0.96  676 |  +10.18  674 |  Pepperdine
 324  Elijah Fisher             =  +2.68      329  |   +1.42  493 |   +1.25  477 |  +12.19  533 |  Seton Hall
 325  Jean Aranguren            =  +2.67      331  |   +2.03  236 |   +0.65  933 |  +17.57  253 |  George Washington
 326  Churchill Abass           =  +2.67      182  |   +2.13  203 |   +0.54 1033 |  +10.74  631 |  UCF
 327  Garrett Sundra            =  +2.67      301  |   +1.48  459 |   +1.19  519 |  +11.74  569 |  James Madison
 328  Rowan Brumbaugh           =  +2.66      257  |   +0.87  847 |   +1.79  203 |  +13.83  427 |  SMU
 329  Kaden Gumbs               =  +2.66      245  |   +1.67  363 |   +0.99  650 |  +23.91   76 |  Texas St.
 330  Jake Ensminger            =  +2.66      385  |   +0.71  973 |   +1.95  155 |   +8.89  791 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Sharron Young             =  +2.66      318  |   +0.76  930 |   +1.89  173 |   +5.85 1052 |  Western Ky.
 332  Pop Isaacs                =  +2.66      325  |   +1.43  485 |   +1.22  501 |  +13.83  428 |  Oklahoma
 333  Cameron Williams          =  +2.65      137  |   +1.43  484 |   +1.22  502 |  +25.72   49 |  Duke
 334  T.O. Barrett              =  +2.65      178  |   +0.53 1129 |   +2.12  117 |  +28.74   22 |  Vanderbilt
 335  Skyy Clark                =  +2.65      394  |   +2.24  179 |   +0.41 1174 |  +18.67  207 |  LSU
 336  Jordan Pope               =  +2.65      366  |   +2.07  221 |   +0.58  988 |  +17.05  267 |  Texas A&M
 337  Rueben Chinyelu           =  +2.64      318  |   +3.39   26 |   -0.75 2411 |  +16.92  277 |  Florida
 338  James Scott               =  +2.64      336  |   +1.90  273 |   +0.74  843 |  +13.71  437 |  Georgia
 339  Jack Benter               =  +2.64      317  |   +1.84  300 |   +0.80  787 |  +12.40  511 |  Purdue
 340  Kingston Tosi             =  +2.64      344  |   +1.52  439 |   +1.12  576 |  +21.11  143 |  Utah St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Wes Enis                  =  +2.63      426  |   +2.05  229 |   +0.58  985 |   +9.13  772 |  Creighton
 342  Azavier Robinson          =  +2.63      216  |   +2.58  104 |   +0.05 1587 |  +25.29   53 |  UCLA
 343  Bangot Dak                =  +2.63      205  |   +1.62  384 |   +1.01  632 |  +28.14   27 |  Vanderbilt
 344  Derwin Hodge              =  +2.63      215  |   +0.68  998 |   +1.95  156 |   +2.63 1337 |  South Carolina St.
 345  Patton Pinkins            =  +2.63      299  |   +0.76  933 |   +1.87  184 |  +20.83  155 |  Ole Miss
 346  Terry Copeland Jr.        =  +2.62      192  |   -0.05 1722 |   +2.68   44 |  +16.22  313 |  Seton Hall
 347  Andrija Jelavic           =  +2.62      315  |   +1.62  385 |   +1.01  639 |  +10.06  690 |  Ohio St.
 348  Mading Kuany              =  +2.62      129  |   +0.98  771 |   +1.64  279 |  +21.95  119 |  Georgia
 349  Keitenn Bristow           =  +2.62      147  |   +1.04  720 |   +1.58  309 |  +16.89  279 |  Alabama
 350  Ben Roseborough           =  +2.62      297  |   +1.85  295 |   +0.77  816 |  +10.23  671 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Dimp Pernell              =  +2.61      322  |   +0.32 1336 |   +2.29   88 |  +21.35  134 |  Texas St.
 352  Isaiah Denis              =  +2.61      119  |   +1.17  647 |   +1.44  375 |  +19.63  179 |  North Carolina
 353  Xavion Staton             =  +2.61      331  |   +2.62   98 |   -0.01 1652 |  +18.85  203 |  Oregon St.
 354  Luigi Suigo               =  +2.61      294  |   +0.91  823 |   +1.70  245 |   +9.12  774 |  Villanova
 355  Davion Thompson           =  +2.60      337  |   +2.11  209 |   +0.48 1097 |  +13.13  475 |  Arkansas
 356  Will Hornseth             =  +2.59      339  |   +2.32  156 |   +0.27 1333 |  +22.52  109 |  Utah St.
 357  C.J. Cox                  =  +2.59      353  |   +3.05   46 |   -0.46 2118 |  +11.19  605 |  Purdue
 358  Tariq Francis             =  +2.58      331  |   +1.78  322 |   +0.80  783 |  +13.07  480 |  Rutgers
 359  Darin Smith, Jr.          =  +2.58      223  |   +2.43  137 |   +0.15 1454 |  +16.57  294 |  Rutgers
 360  Roko Prkačin              =  +2.58      330  |   +2.47  131 |   +0.12 1497 |   +9.90  705 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Daniel Jacobsen           =  +2.58      364  |   +2.47  128 |   +0.11 1506 |  +10.68  637 |  Purdue
 362  Brad Longcor III          =  +2.57      340  |   +2.20  187 |   +0.37 1212 |   +9.92  703 |  Santa Clara
 363  Josh Pascarelli           =  +2.55      427  |   +0.93  808 |   +1.62  288 |   +5.07 1118 |  Colorado St.
 364  Malique Ewin              =  +2.54      280  |   +2.22  184 |   +0.33 1268 |  +10.67  638 |  Oregon
 365  Rihards Vavers            =  +2.53      353  |   +1.65  369 |   +0.88  728 |   +5.53 1083 |  Memphis
 366  Jacob Bannarbie           =  +2.53      263  |   +1.22  613 |   +1.31  451 |  +10.61  643 |  Providence
 367  Thierry Darlan            =  +2.53      248  |   +3.14   41 |   -0.61 2280 |  +10.17  675 |  Santa Clara
 368  Jakub Nečas               =  +2.53      289  |   +0.99  757 |   +1.53  332 |  +15.54  355 |  South Carolina
 369  Caden Hinker              =  +2.52      314  |   +2.68   91 |   -0.16 1802 |   +9.39  745 |  Lamar University
 370  Mekhi Wallace             =  +2.51      134  |   +1.06  706 |   +1.45  374 |   +6.83  953 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Gavin Ward                =  +2.51      268  |   +1.60  397 |   +0.91  709 |   +4.51 1178 |  William & Mary
 372  Christian Gurdak          =  +2.50      275  |   +2.15  198 |   +0.36 1224 |  +13.79  432 |  Rutgers
 373  Daniel Culberson          =  +2.50      133  |   +0.88  844 |   +1.62  287 |  +12.68  500 |  CSUN
 374  Dillan Shaw               =  +2.50      413  |   +1.66  367 |   +0.84  760 |  +13.07  478 |  Arizona St.
 375  Keyshuan Tillery          =  +2.49      386  |   +1.87  288 |   +0.62  952 |   +9.77  715 |  Charlotte
 376  Josiah Moseley            =  +2.49      176  |   -0.64 2299 |   +3.13   15 |  +23.74   78 |  Texas Tech
 377  Nolan Minessale           =  +2.48      230  |   +0.37 1292 |   +2.11  118 |  +20.32  164 |  Marquette
 378  Nikola Dzepina            =  +2.48      356  |   +1.46  470 |   +1.02  631 |   +6.12 1025 |  Washington
 379  Marcus Spears Jr.         =  +2.48      288  |   +0.48 1171 |   +2.00  138 |  +23.14   96 |  Texas
 380  Fredrick King             =  +2.48      152  |   +1.97  258 |   +0.51 1062 |  +13.23  468 |  Creighton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Warren Keel               =  +2.47      277  |   +2.10  210 |   +0.37 1206 |   -0.18 1601 |  Radford
 382  Rubén Prey                =  +2.47      356  |   +0.76  934 |   +1.71  232 |  +15.86  336 |  St. John's (NY)
 383  Alex Lloyd                =  +2.47      162  |   +2.47  129 |   +0.00 1639 |  +24.69   61 |  Florida
 384  Jahari Long               =  +2.47      343  |   +1.40  504 |   +1.07  599 |  +12.61  501 |  Wichita St.
 385  Trent Lincoln             =  +2.47      158  |   +0.63 1037 |   +1.83  190 |  +23.52   84 |  TCU
 386  Lateef Patrick Jr         =  +2.47      331  |   +3.10   44 |   -0.63 2298 |  +11.90  554 |  Fordham
 387  Tru Washington            =  +2.45      370  |   +0.76  938 |   +1.70  246 |  +11.04  612 |  Xavier
 388  Corey Stephenson          =  +2.44      321  |   +0.79  911 |   +1.65  271 |  +19.12  196 |  Ole Miss
 389  Josiah Lake II            =  +2.44      429  |   +2.01  243 |   +0.43 1157 |  +16.15  316 |  Oregon St.
 390  Chris Loofe               =  +2.44      288  |   +0.99  759 |   +1.45  373 |  +14.01  421 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Colin Porter              =  +2.44      138  |   +1.38  513 |   +1.05  605 |  +21.75  127 |  Marquette
 392  Malachi Moreno            =  +2.44      313  |   +2.93   62 |   -0.50 2161 |   +9.76  719 |  Kentucky
 393  George Kimble III         =  +2.44      219  |   +1.09  684 |   +1.35  427 |  +16.14  317 |  Auburn
 394  Michael Cooper            =  +2.44      329  |   +1.66  364 |   +0.77  811 |  +11.29  596 |  California
 395  Chase Thompson            =  +2.43      348  |   +0.14 1541 |   +2.30   86 |   +5.53 1082 |  Clemson
 396  Torey Alston              =  +2.43      281  |   +2.95   58 |   -0.52 2178 |  +13.16  472 |  VCU
 397  Evan Ipsaro               =  +2.42      295  |   +1.37  521 |   +1.06  604 |  +10.44  657 |  Miami (OH)
 398  Kristian Payne            =  +2.42      123  |   +0.86  862 |   +1.56  320 |  +14.27  414 |  CSU Bakersfield
 399  Blake Buchanan            =  +2.42      286  |   -0.41 2102 |   +2.83   30 |  +21.10  144 |  Iowa St.
 400  Parker Gerrits            =  +2.41      302  |   +0.71  971 |   +1.70  242 |  +14.24  415 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Dominick Stewart          =  +2.41      395  |   +1.63  379 |   +0.78  801 |   +8.76  799 |  Richmond
 402  Oziyah Sellers            =  +2.41      395  |   +0.67 1013 |   +1.74  219 |  +11.90  556 |  SMU
 403  Dior Johnson              =  +2.40      427  |   +2.05  227 |   +0.35 1234 |   +5.46 1091 |  UCF
 404  Antwane Daniels           =  +2.40      162  |   +0.26 1406 |   +2.14  114 |  +13.04  481 |  Kennesaw St.
 405  Robert Miller III         =  +2.40      198  |   +1.27  583 |   +1.13  563 |  +22.82  103 |  Miami (FL)
 406  Rakim Chaney              =  +2.40      344  |   +0.49 1158 |   +1.90  170 |   +7.42  906 |  Valparaiso
 407  Kalek House               =  +2.39      243  |   +1.11  673 |   +1.28  465 |  +12.18  536 |  Xavier
 408  Kolby King                =  +2.39      225  |   +1.54  421 |   +0.85  752 |  +15.92  331 |  Auburn
 409  Sam Hughes                =  +2.39      351  |   +1.11  676 |   +1.28  467 |   +7.35  914 |  Boston U.
 410  Matthew Willenborg        =  +2.38      284  |   +1.56  415 |   +0.82  772 |   +8.33  828 |  Cal St. Fullerton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Austin Rapp               =  +2.38      239  |   +1.41  500 |   +0.98  665 |   +9.80  714 |  Wisconsin
 412  Anthony Felesi            =  +2.38      348  |   +0.24 1436 |   +2.14  113 |  +15.94  328 |  Oklahoma St.
 413  Cord Stansberry           =  +2.38      140  |   +1.61  388 |   +0.77  817 |  +11.66  573 |  Missouri
 414  Promis N'Landu            =  +2.38      239  |   +1.84  301 |   +0.54 1025 |  +19.65  178 |  George Washington
 415  Justin Begg               =  +2.38      293  |   +1.42  491 |   +0.95  683 |   +1.99 1394 |  Sam Houston
 416  Tyler Perkins             =  +2.37      391  |   +0.39 1263 |   +1.98  144 |   +7.89  866 |  Villanova
 417  Carmelo Pacheco           =  +2.37      258  |   +3.12   42 |   -0.76 2421 |   +7.91  864 |  UCF
 418  Billy Richmond III        =  +2.37      375  |   +1.42  497 |   +0.95  685 |  +11.84  561 |  Arkansas
 419  Bobby Durkin              =  +2.36      294  |   +1.69  351 |   +0.67  904 |  +14.64  393 |  Minnesota
 420  Kamrin Oriol              =  +2.36      187  |   +2.26  174 |   +0.10 1514 |  +15.26  370 |  Akron


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Trey McKenney             =  +2.36      440  |   +2.51  121 |   -0.15 1795 |   +8.59  811 |  Michigan
 422  Jalen Haynes              =  +2.36      358  |   +1.97  256 |   +0.39 1190 |   +9.32  753 |  Southern Ill.
 423  Caleb Williams            =  +2.36      210  |   +1.78  323 |   +0.57  994 |  +15.11  377 |  Auburn
 424  Donovan Atwell            =  +2.35      267  |   +0.03 1641 |   +2.33   80 |  +14.39  408 |  Texas Tech
 425  Shaun Arnold              =  +2.35      221  |   +0.91  819 |   +1.44  380 |  +12.29  523 |  Tennessee Tech
 426  Jaden Toombs              =  +2.35      328  |   +2.04  233 |   +0.31 1282 |  +13.74  435 |  SMU
 427  Dylan Grant               =  +2.34      235  |   +0.57 1094 |   +1.77  208 |  +13.80  430 |  Charlotte
 428  Trey Parker               =  +2.32      279  |   +0.28 1388 |   +2.04  128 |  +12.31  519 |  Seton Hall
 429  Austin Herro              =  +2.32      250  |   +1.83  304 |   +0.49 1095 |   +9.19  768 |  St. Thomas (MN)
 430  Tylik Weeks               =  +2.32      376  |   +1.10  681 |   +1.21  505 |   +4.13 1212 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Ofri Naveh                =  +2.32      300  |   +1.52  437 |   +0.80  788 |   +4.23 1203 |  Middle Tenn.
 432  Ty Owens                  =  +2.32      285  |   +1.53  433 |   +0.79  793 |   +9.76  717 |  Tennessee Tech
 433  Khadim Mboup              =  +2.30      234  |   +0.61 1061 |   +1.69  247 |  +15.99  324 |  BYU
 434  Jordan Burks              =  +2.30      268  |   +2.29  163 |   +0.01 1629 |  +15.52  357 |  Oklahoma St.
 435  Kanon Catchings           =  +2.30      363  |   +1.08  694 |   +1.22  503 |  +12.02  547 |  Georgia
 436  Bubz Alvarez              =  +2.29      244  |   +1.30  564 |   +0.99  652 |  +12.29  522 |  Houston Christian
 437  Alvaro Folgueiras         =  +2.29      333  |   +1.78  321 |   +0.50 1076 |   +9.60  730 |  Louisville
 438  Jan Vide                  =  +2.28      117  |   +0.52 1134 |   +1.76  214 |  +25.19   54 |  Virginia
 439  Jeremiah Wilkinson        =  +2.28      220  |   +0.74  948 |   +1.54  327 |  +18.29  224 |  Arkansas
 440  Juslin Bodo Bodo          =  +2.27      165  |   +1.54  420 |   +0.73  852 |  +19.59  182 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Jacobe Coleman            =  +2.27      336  |   +0.41 1250 |   +1.86  185 |   +1.13 1471 |  Sam Houston
 442  Jax Kerr                  =  +2.27      210  |   +2.27  171 |   -0.00 1642 |  +19.62  181 |  Saint Louis
 443  Jahari Williamson         =  +2.27      358  |   +0.69  992 |   +1.58  310 |   +9.01  782 |  Pepperdine
 444  Lefteris Liotopoulos      =  +2.27      202  |   +0.91  826 |   +1.36  423 |  +17.99  235 |  St. John's (NY)
 445  Logan Carey               =  +2.26      205  |   +0.99  764 |   +1.27  468 |  +15.03  380 |  Saint Joseph's
 446  Dillon Battie             =  +2.26      317  |   +2.30  161 |   -0.05 1686 |  +11.80  564 |  Wichita St.
 447  Jaxon Johnson             =  +2.26      181  |   +1.00  750 |   +1.25  481 |   +9.83  711 |  Utah
 448  Tyler Johnson             =  +2.25      286  |   +0.71  969 |   +1.54  325 |  +14.85  385 |  Virginia Tech
 449  Mantas Juzenas            =  +2.25      458  |   +2.14  199 |   +0.11 1503 |   +8.91  789 |  Saint Mary's (CA)
 450  Jaylen Lawal              =  +2.25      323  |   +0.30 1370 |   +1.95  153 |  +12.00  549 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Jonah Butler              =  +2.25      154  |   +1.46  467 |   +0.78  800 |  +16.35  303 |  Stony Brook
 452  Braden East               =  +2.25      151  |   +0.89  835 |   +1.35  424 |  +22.79  106 |  Houston
 453  ZZ Clark                  =  +2.25      226  |   +1.39  507 |   +0.85  751 |   +5.28 1100 |  William & Mary
 454  Jaden Henley              =  +2.24      350  |   +0.14 1540 |   +2.11  119 |  +10.47  652 |  Grand Canyon
 455  Tahaad Pettiford          =  +2.24      274  |   +1.99  251 |   +0.25 1358 |  +14.38  410 |  Auburn
 456  Cavin Holden              =  +2.24      290  |   +2.07  222 |   +0.17 1434 |   +3.68 1250 |  Montana St.
 457  Cade Phillips             =  +2.24      169  |   +1.01  745 |   +1.23  497 |  +28.95   20 |  Texas A&M
 458  Gallagher Placide         =  +2.24      271  |   +1.35  530 |   +0.89  721 |  +16.59  292 |  Wake Forest
 459  BJ Plummer                =  +2.24      262  |   +0.30 1367 |   +1.93  160 |   +2.13 1380 |  North Florida
 460  B.J. Edwards              =  +2.23      331  |   +1.44  483 |   +0.80  786 |  +12.30  520 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Efe Demirel               =  +2.23      297  |   +0.89  837 |   +1.34  429 |  +10.60  644 |  Grand Canyon
 462  Noah Barnett              =  +2.23      325  |   +2.58  105 |   -0.35 2005 |   +4.03 1223 |  Vermont
 463  Jerrell Colbert           =  +2.23      168  |   +0.72  964 |   +1.51  341 |  +14.68  391 |  McNeese
 464  Jacob Patrick             =  +2.22      101  |   +1.34  543 |   +0.89  722 |  +23.46   85 |  SMU
 465  Patrick Wessler           =  +2.22      341  |   +1.69  352 |   +0.53 1042 |  +11.10  611 |  UNCW
 466  Qayden Samuels            =  +2.22      284  |   +2.00  245 |   +0.21 1394 |   +5.62 1071 |  Alabama
 467  Louie Semona              =  +2.21      165  |   +1.46  471 |   +0.75  831 |  +12.19  535 |  Illinois St.
 468  Jayden Thomas             =  +2.21      193  |   +0.59 1077 |   +1.62  286 |   +3.90 1234 |  North Dakota
 469  Joe Sterling              =  +2.21      173  |   +1.60  396 |   +0.61  962 |  +26.38   42 |  Texas
 470  Jared Turner              =  +2.20      317  |   +1.96  259 |   +0.24 1371 |   +7.93  862 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Caleb Williams            =  +2.20      268  |   +1.44  482 |   +0.76  824 |  +14.50  401 |  Georgetown
 472  Martin Carrere            =  +2.20      119  |   +1.25  589 |   +0.94  691 |  +28.15   26 |  Virginia
 473  Luke Moore                =  +2.19      300  |   +1.04  718 |   +1.15  542 |   +0.73 1521 |  Central Ark.
 474  Micah Robinson            =  +2.19      397  |   +2.12  205 |   +0.07 1552 |  +13.46  458 |  TCU
 475  Cam Hutson                =  +2.19      217  |   +1.47  465 |   +0.73  858 |  +18.60  210 |  Saint Louis
 476  Christian Hammond         =  +2.19      300  |   +2.11  208 |   +0.07 1557 |  +13.53  448 |  NC State
 477  Ethan Roberts             =  +2.18      333  |   +0.93  805 |   +1.25  485 |  +14.45  407 |  Notre Dame
 478  Parker Robinson           =  +2.18      157  |   +1.76  329 |   +0.42 1161 |  +22.31  114 |  Oklahoma St.
 479  Kenny Noland              =  +2.18      161  |   +0.41 1245 |   +1.77  207 |  +15.16  374 |  Michigan
 480  Shon Abaev                =  +2.18      191  |   +0.99  760 |   +1.19  517 |  +21.83  124 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Baraka Okojie             =  +2.17      337  |   -0.00 1666 |   +2.17  107 |  +14.39  409 |  George Mason
 482  Amani Hansberry           =  +2.17      360  |   +1.72  342 |   +0.45 1134 |  +14.97  383 |  Virginia Tech
 483  Tavari Johnson            =  +2.17      335  |   +2.12  206 |   +0.05 1594 |   +5.55 1080 |  Col. of Charleston
 484  Barrington Hargress       =  +2.16      384  |   +1.86  291 |   +0.30 1298 |   +6.51  985 |  Colorado
 485  Gabriel Pozzato           =  +2.15      212  |   +1.60  394 |   +0.55 1019 |  +16.34  304 |  Xavier
 486  Braeden Shrewsberry       =  +2.15      401  |   +2.44  135 |   -0.29 1945 |  +11.90  555 |  Notre Dame
 487  Gicarri Harris            =  +2.14      281  |   +2.85   71 |   -0.71 2370 |  +11.22  601 |  Purdue
 488  Arminas Vilkas            =  +2.14      246  |   +1.36  522 |   +0.78  807 |   +7.38  910 |  UT Martin
 489  Conrad Martinez           =  +2.13      221  |   +0.97  782 |   +1.17  529 |  +16.90  278 |  High Point
 490  Mason Klabo               =  +2.13      307  |   +2.72   86 |   -0.59 2250 |   +6.75  957 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Josh Scovens              =  +2.13      418  |   +1.00  752 |   +1.13  561 |  +13.20  470 |  Davidson
 492  Chris Howell              =  +2.13      236  |   +1.86  292 |   +0.27 1331 |  +11.54  580 |  New Mexico
 493  Terrence Hill Jr.         =  +2.12      325  |   -0.15 1844 |   +2.27   92 |  +11.58  576 |  Tennessee
 494  Matas Deniusas            =  +2.12      266  |   +1.09  685 |   +1.04  618 |  +14.73  386 |  Rhode Island
 495  Chris Tadjo               =  +2.12      233  |   +0.88  843 |   +1.24  489 |  +12.01  548 |  Santa Clara
 496  ROBBIE.AVILA              =  +2.12      159  |   +1.50  448 |   +0.62  951 |  +16.08  321 |  TCU
 497  RJ Johnson                =  +2.12      327  |   +0.63 1040 |   +1.49  353 |  +10.15  677 |  Mississippi St.
 498  Kamai Samuels             =  +2.11      266  |   +2.70   89 |   -0.59 2252 |  +10.04  691 |  Tennessee Tech
 499  Karim Rtail               =  +2.10      210  |   +3.17   39 |   -1.07 2673 |   +5.48 1087 |  Campbell
 500  Drayton Jones             =  +2.09      315  |   +1.54  424 |   +0.55 1013 |  +12.05  544 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Kevin Patton Jr.          =  +2.09      248  |   +1.78  325 |   +0.31 1279 |   -2.64 1822 |  Bethune-Cookman
 502  Zoom Diallo               =  +2.09      314  |   +0.68 1000 |   +1.41  396 |   +9.55  735 |  Kentucky
 503  Jahnathan Lamothe         =  +2.09      262  |   +0.24 1434 |   +1.85  188 |  +10.86  624 |  UNCW
 504  Dorian Grosber            =  +2.09      451  |   +1.42  494 |   +0.67  903 |   +0.66 1526 |  Northeastern
 505  Colben Landrew            =  +2.08      358  |   +0.90  833 |   +1.18  527 |  +11.43  588 |  UConn
 506  Trent Perry               =  +2.08      309  |   +0.36 1306 |   +1.72  229 |  +19.62  180 |  UCLA
 507  Jordan Smith Jr           =  +2.08      339  |   +2.00  249 |   +0.08 1545 |  +10.24  670 |  Arkansas
 508  Anthony Ponga             =  +2.07      281  |   +1.56  414 |   +0.51 1068 |   +6.85  952 |  Cal St. Fullerton
 509  Samis Calderon            =  +2.07      298  |   +0.11 1554 |   +1.96  152 |  +11.81  563 |  Butler
 510  DeMarcus Surratt          =  +2.07      246  |   +1.89  275 |   +0.17 1433 |   +1.22 1461 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Justin Pippen             =  +2.07      344  |   +2.22  183 |   -0.16 1800 |   +7.03  944 |  Ohio St.
 512  Kalu Anya                 =  +2.06      168  |   +0.44 1220 |   +1.62  289 |  +21.01  147 |  Virginia
 513  Emmanuel Manyuon          =  +2.05      338  |   -0.21 1910 |   +2.26   93 |   +8.39  825 |  Marshall
 514  Sekou Konneh              =  +2.05      223  |   +1.88  280 |   +0.18 1431 |  +12.15  539 |  San Diego
 515  Caleb Embeya              =  +2.05      211  |   +1.56  412 |   +0.49 1092 |  +10.43  659 |  Towson
 516  Naithan George            =  +2.05      458  |   +0.67 1012 |   +1.38  405 |  +14.53  400 |  Pittsburgh
 517  Isaia Howard              =  +2.04      307  |   +1.46  474 |   +0.58  983 |  +13.31  465 |  Iowa
 518  Aden Holloway             =  +2.03      352  |   +1.70  350 |   +0.33 1259 |   +2.85 1317 |  Alabama
 519  Zach Halligan             =  +2.03      193  |   +0.57 1097 |   +1.46  365 |  +13.49  454 |  Akron
 520  Enel St. Bernard          =  +2.03      289  |   +0.97  777 |   +1.05  606 |   +1.46 1444 |  Sam Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  Edwin Suarez Jr.          =  +2.03      150  |   +2.08  214 |   -0.06 1696 |   +8.13  845 |  Temple
 522  Jordan Watford            =  +2.03      456  |   +2.49  126 |   -0.46 2123 |   +1.02 1487 |  Queens (NC)
 523  CJ Shaw                   =  +2.02      246  |   +0.58 1084 |   +1.44  379 |  +15.93  329 |  UC Santa Barbara
 524  Magoon Gwath              =  +2.02      233  |   +0.31 1355 |   +1.71  237 |  +13.76  434 |  DePaul
 525  Tristan Vukotic           =  +2.02      122  |   +1.67  358 |   +0.34 1244 |  +13.51  451 |  Rice
 526  Joah Chappelle            =  +2.01      230  |   +0.68 1004 |   +1.33  434 |   +7.84  873 |  Tulane
 527  Sebastian Rancik          =  +2.01      419  |   +2.00  247 |   +0.01 1631 |  +11.98  550 |  Florida St.
 528  Noah Taitz                =  +2.00      153  |   +0.87  856 |   +1.13  559 |   +3.14 1298 |  Lindenwood
 529  Hayden Jones              =  +2.00      171  |   +0.63 1039 |   +1.37  411 |   +5.85 1049 |  Wisconsin
 530  Alex Zakheim              =  +2.00      181  |   +0.90  827 |   +1.10  589 |  +11.71  571 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Tajh Ariza                =  +2.00      211  |   +0.44 1219 |   +1.55  321 |   +9.39  746 |  Oregon
 532  Reed Bailey               =  +2.00      148  |   +0.92  814 |   +1.08  597 |  +19.24  192 |  St. John's (NY)
 533  Kendyl Sanders            =  +2.00      127  |   +1.33  547 |   +0.66  914 |  +18.20  231 |  Mississippi St.
 534  Joshua Dent               =  +2.00      450  |   +2.03  235 |   -0.03 1677 |   +8.48  818 |  Saint Mary's (CA)
 535  Sayerr Senghore           =  +2.00       99  |   +1.81  312 |   +0.19 1422 |  +13.53  450 |  Binghamton
 536  Imanuel Zorgvol           =  +2.00      201  |   +0.68 1001 |   +1.32  447 |   +1.43 1447 |  Hofstra
 537  Mason Bendinger           =  +2.00      177  |   +1.84  299 |   +0.15 1450 |  +11.75  567 |  Western Mich.
 538  Deron Rippey Jr.          =  +1.99      146  |   +0.25 1414 |   +1.74  220 |  +20.48  162 |  Duke
 539  Drew Fielder              =  +1.99      289  |   +2.13  201 |   -0.14 1788 |   +5.22 1105 |  Alabama
 540  JRob Croy                 =  +1.99      225  |   +1.94  269 |   +0.05 1586 |  +17.90  238 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Isaiah Sy                 =  +1.99      218  |   +0.29 1378 |   +1.70  244 |  +12.72  495 |  San Diego St.
 542  Max Weisbrod              =  +1.98      399  |   +3.63   18 |   -1.64 3017 |   +3.58 1256 |  NIU
 543  Adrian Wooley             =  +1.97      392  |   +1.66  368 |   +0.32 1274 |   +7.79  877 |  Louisville
 544  CJ Worsham                =  +1.97      205  |   +1.43  490 |   +0.54 1024 |   +3.27 1288 |  A&M-Corpus Christi
 545  Paul McNeil, Jr.          =  +1.97      422  |   +1.63  381 |   +0.34 1243 |  +11.12  609 |  NC State
 546  Jamarion Batemon          =  +1.97      283  |   +1.56  416 |   +0.41 1170 |  +18.53  213 |  Iowa St.
 547  Xavier Edmonds            =  +1.97      295  |   +1.30  567 |   +0.67  907 |  +15.19  372 |  TCU
 548  Roor Akhuar               =  +1.96      219  |   +0.78  918 |   +1.19  521 |  +13.38  463 |  Fordham
 549  Mike Nwoko                =  +1.96      296  |   +0.44 1221 |   +1.52  337 |  +11.87  558 |  Xavier
 550  Maper Maker               =  +1.95      108  |   +2.38  144 |   -0.43 2087 |  +21.17  140 |  Arkansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Elijah Mahi               =  +1.95      309  |   +1.49  457 |   +0.47 1120 |   +8.20  840 |  Santa Clara
 552  Tre Holloman              =  +1.95      328  |   +1.11  672 |   +0.84  762 |   +8.29  832 |  Grand Canyon
 553  Ilija Milijasevic         =  +1.95      313  |   +1.33  552 |   +0.62  953 |  +11.12  610 |  Wright St.
 554  Austin Swartz             =  +1.95      357  |   +1.16  652 |   +0.79  792 |   +8.72  800 |  Creighton
 555  Kaspar Sepp               =  +1.94      249  |   +1.07  699 |   +0.87  737 |   +7.34  916 |  Cornell
 556  Josh Gatete               =  +1.94      244  |   +1.46  472 |   +0.48 1098 |   +9.13  773 |  Air Force
 557  Josiah Sanders            =  +1.94      117  |   +1.30  566 |   +0.64  939 |   +2.75 1326 |  Montana
 558  Paulius Murauskas         =  +1.94      426  |   +1.27  581 |   +0.67  912 |  +12.50  507 |  Arizona St.
 559  Jaylen Benard             =  +1.94      386  |   +1.83  303 |   +0.11 1509 |   +3.01 1306 |  Longwood
 560  Alex Steen                =  +1.93      217  |   +2.12  207 |   -0.18 1826 |  +15.66  344 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Braden Frager             =  +1.93      382  |   +1.62  382 |   +0.31 1288 |  +18.88  201 |  Nebraska
 562  Niccolo Moretti           =  +1.93      292  |   +1.66  366 |   +0.26 1344 |  +10.58  647 |  Lamar University
 563  Zvonimir Ivisic           =  +1.92      145  |   +0.43 1232 |   +1.49  349 |  +23.98   74 |  Illinois
 564  Khaden Bennett            =  +1.92      347  |   +1.65  370 |   +0.26 1343 |  +12.10  543 |  Wyoming
 565  Bubu Benjamin             =  +1.92      320  |   +0.59 1074 |   +1.32  444 |   +7.24  924 |  Old Dominion
 566  Bryce Slay                =  +1.91      388  |   +1.26  588 |   +0.66  921 |   +7.51  900 |  Marshall
 567  Aginaldo Neto             =  +1.91      407  |   +1.28  578 |   +0.63  946 |   +9.93  700 |  Boise St.
 568  Jalen Haralson            =  +1.90      219  |   +1.87  284 |   +0.03 1605 |  +12.21  530 |  Tennessee
 569  Hudson Greer              =  +1.90      237  |   -0.08 1762 |   +1.98  143 |  +10.11  680 |  Creighton
 570  Kai Shinholster           =  +1.90      194  |   +0.42 1239 |   +1.48  356 |  +13.64  443 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Franck Kepnang            =  +1.90      111  |   -0.28 1990 |   +2.18  106 |  +15.92  334 |  Kentucky
 572  Myles Rigsby              =  +1.90      336  |   -0.09 1771 |   +1.98  142 |  +11.42  589 |  Tulsa
 573  Owen Foxwell              =  +1.90      350  |   +0.54 1116 |   +1.36  422 |   +5.72 1061 |  Wisconsin
 574  Derin Saran               =  +1.89      413  |   +2.57  106 |   -0.69 2354 |   +7.87  867 |  Richmond
 575  Jasen Green               =  +1.89      206  |   +1.32  556 |   +0.57  997 |   +9.22  767 |  Creighton
 576  Ayden Evans               =  +1.89      264  |   +0.23 1449 |   +1.66  265 |   +0.15 1572 |  Maine
 577  Elzie Harrington          =  +1.88      321  |   +0.98  773 |   +0.90  710 |  +10.68  636 |  San Diego St.
 578  Gavin Placide             =  +1.88      388  |   +1.10  683 |   +0.78  798 |  +13.08  477 |  Wake Forest
 579  Malik Reneau              =  +1.88      242  |   +1.39  511 |   +0.49 1089 |  +20.96  150 |  Miami (FL)
 580  Amari Evans               =  +1.88      224  |   +1.79  320 |   +0.09 1525 |  +25.52   51 |  Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Cole Franklin             =  +1.88      252  |   +0.85  874 |   +1.03  623 |   +6.53  982 |  North Texas
 582  Koren Johnson             =  +1.88      189  |   -0.02 1685 |   +1.89  175 |   +6.31 1009 |  Portland St.
 583  Jadis Jones               =  +1.87      192  |   +0.06 1608 |   +1.81  197 |  +15.41  365 |  Southern California
 584  Jakai Newton              =  +1.87      364  |   +0.20 1472 |   +1.67  260 |   +2.62 1338 |  UMass Lowell
 585  Jacob Lanier              =  +1.87      101  |   +0.99  766 |   +0.88  727 |  +27.43   32 |  Nebraska
 586  Davante Hackett           =  +1.87      211  |   +1.40  502 |   +0.47 1117 |  +10.42  661 |  Tennessee Tech
 587  Justin Kirby              =  +1.86      279  |   +0.58 1082 |   +1.28  464 |   +9.56  734 |  Miami (OH)
 588  Roman Domon               =  +1.86      437  |   +1.36  524 |   +0.50 1075 |  +17.69  249 |  Murray St.
 589  Martin Kheil              =  +1.86      187  |   +0.13 1548 |   +1.74  222 |   +8.11  846 |  Iona
 590  Keoni Sacco               =  +1.86      115  |   +1.57  409 |   +0.29 1306 |  +20.12  169 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Efeosa Oliogu-Elabor      =  +1.86      268  |   +0.86  866 |   +1.00  644 |  +15.07  378 |  George Mason
 592  Evan Chatman              =  +1.86      201  |   -0.44 2121 |   +2.30   84 |  +15.15  375 |  Baylor
 593  Tristian Ford             =  +1.86      355  |   +2.97   55 |   -1.11 2695 |   +7.24  925 |  Dayton
 594  Luca Vincini              =  +1.85      139  |   +0.94  799 |   +0.91  705 |  +16.30  308 |  San Diego St.
 595  Jaden Brown               =  +1.85      135  |   +0.19 1484 |   +1.66  264 |  +12.70  498 |  Fairfield
 596  Xabi Lopez                =  +1.84      123  |   +1.64  376 |   +0.21 1395 |   +8.58  813 |  Abilene Christian
 597  Fawaz "Tacko" Ifaola      =  +1.84      220  |   +1.85  296 |   -0.00 1645 |   +4.37 1187 |  Fla. Atlantic
 598  Jake Fiegen               =  +1.84      381  |   +0.00 1658 |   +1.84  189 |   +7.99  856 |  Villanova
 599  Mark Mitchell             =  +1.84      242  |   +1.54  423 |   +0.30 1295 |  +16.31  306 |  Missouri
 600  Jonah Hinton              =  +1.84      301  |   +1.46  466 |   +0.37 1203 |  +13.92  424 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Kash Polk                 =  +1.83      198  |   +1.18  640 |   +0.65  924 |   +4.19 1207 |  Jacksonville St.
 602  Kajus Kublickas           =  +1.83      295  |   +0.57 1092 |   +1.26  473 |   +2.74 1327 |  South Dakota
 603  Rikus Schulte             =  +1.83      197  |   +0.64 1033 |   +1.19  518 |  +13.69  440 |  Fordham
 604  Jacolb Fredson-Cole       =  +1.83      403  |   +1.95  264 |   -0.12 1771 |   +3.55 1261 |  Georgia St.
 605  Brogan Madson             =  +1.83      225  |   +1.07  701 |   +0.76  827 |   +9.23  766 |  St. Thomas (MN)
 606  Michael Phillips II       =  +1.83      144  |   +0.72  960 |   +1.10  584 |  +23.65   82 |  Marquette
 607  Cooper Bowser             =  +1.82      300  |   +0.23 1448 |   +1.59  298 |  +13.50  453 |  Arkansas
 608  Zach Bleshoy              =  +1.82      281  |   +1.58  405 |   +0.24 1369 |   +7.38  908 |  Chattanooga
 609  Aleksas Bieliauskas       =  +1.82      290  |   +0.43 1233 |   +1.39  398 |  +10.98  620 |  South Carolina
 610  Trey Pearson              =  +1.82      171  |   +0.62 1045 |   +1.20  515 |  +19.23  193 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Marcus Millender          =  +1.82      364  |   +1.21  619 |   +0.61  965 |  +12.11  542 |  Georgia
 612  Braydon Hawthorne         =  +1.81      176  |   +0.98  769 |   +0.83  766 |  +12.55  503 |  Kentucky
 613  Austin Maurer             =  +1.81      252  |   -0.75 2388 |   +2.56   52 |   +9.19  769 |  Stanford
 614  Nordin Kapic              =  +1.81      342  |   +1.72  341 |   +0.08 1537 |   +1.19 1466 |  Campbell
 615  Jackson Fields            =  +1.81      289  |   +1.63  377 |   +0.17 1436 |   +8.00  854 |  Georgia Tech
 616  Aaron McBride             =  +1.81      303  |   +0.38 1277 |   +1.42  386 |   +5.22 1104 |  LMU (CA)
 617  Gavin Sykes               =  +1.80      278  |   +0.35 1309 |   +1.45  370 |  +13.51  452 |  TCU
 618  Darrion Williams          =  +1.80      275  |   +0.78  920 |   +1.03  626 |  +13.39  462 |  Texas Tech
 619  Denton Forsythe           =  +1.80      170  |   +0.54 1117 |   +1.26  472 |  +16.28  310 |  Tulsa
 620  Courterius Scott          =  +1.80      163  |   -0.92 2520 |   +2.71   38 |   +8.96  786 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Teagan Moore              =  +1.80      311  |   +0.82  887 |   +0.97  670 |   +5.12 1115 |  Western Ky.
 622  Bryson Tiller             =  +1.79      351  |   +1.08  697 |   +0.72  866 |  +10.04  692 |  Missouri
 623  Andrew Phillips           =  +1.79      205  |   +1.74  335 |   +0.05 1592 |  +19.13  195 |  George Washington
 624  Martin Kalu               =  +1.79      266  |   +1.43  486 |   +0.35 1228 |   +5.00 1124 |  Col. of Charleston
 625  Nate Pickens              =  +1.79      214  |   +0.80  904 |   +0.98  662 |  +15.44  364 |  BYU
 626  Austin Parks              =  +1.78      270  |   +0.67 1009 |   +1.11  579 |   +4.60 1164 |  Toledo
 627  Justin Román              =  +1.78      227  |   +0.46 1201 |   +1.32  446 |   +7.56  895 |  FIU
 628  Andrew Meadow             =  +1.78      288  |   +1.89  277 |   -0.11 1751 |   +7.60  892 |  Oregon
 629  Matt Able                 =  +1.77      369  |   +2.26  175 |   -0.48 2144 |   +6.11 1027 |  North Carolina
 630  Joey Chammaa              =  +1.77      396  |   +0.99  762 |   +0.78  797 |   +6.72  960 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Martay Barnes             =  +1.77      178  |   +0.61 1053 |   +1.16  537 |  +14.28  413 |  Florida St.
 632  Fedor Zugic               =  +1.77      262  |   +0.13 1547 |   +1.65  274 |   +9.45  741 |  Santa Clara
 633  Jayden Jones              =  +1.76      219  |   -0.37 2072 |   +2.13  115 |   +4.58 1168 |  Tennessee St.
 634  Cooper Campbell           =  +1.75      312  |   +1.67  360 |   +0.08 1543 |   +6.56  974 |  Liberty
 635  Alex Couto                =  +1.75      150  |   +1.36  526 |   +0.40 1181 |   +5.15 1112 |  Oral Roberts
 636  Spencer Mahoney           =  +1.75      141  |   +0.85  871 |   +0.90  712 |   +3.99 1224 |  Denver
 637  Kam Craft                 =  +1.75      359  |   +1.33  545 |   +0.42 1164 |   +8.11  847 |  Georgia Tech
 638  Zaide Lowery              =  +1.75      248  |   -0.06 1735 |   +1.81  199 |   +7.90  865 |  Dayton
 639  Max Vanlaningham          =  +1.74      112  |   +0.21 1466 |   +1.54  331 |   +3.94 1228 |  Long Beach St.
 640  Acen Jimenez              =  +1.74      173  |   +1.11  674 |   +0.63  944 |   +8.65  807 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Davis Fogle               =  +1.74      371  |   +0.74  950 |   +1.01  642 |   +6.63  967 |  Gonzaga
 642  Braden Pierce             =  +1.73      229  |   +0.36 1300 |   +1.37  412 |   +7.22  929 |  Col. of Charleston
 643  Trent Mosquera            =  +1.73      317  |   +1.30  561 |   +0.43 1155 |   +8.00  855 |  Tennessee Tech
 644  Owen Freeman              =  +1.73      177  |   +2.13  202 |   -0.40 2061 |  +14.49  403 |  Auburn
 645  Jonas Nichols             =  +1.73      136  |   +1.71  346 |   +0.02 1626 |  +14.46  405 |  Houston Christian
 646  Money Williams            =  +1.73      308  |   +1.26  587 |   +0.47 1107 |  +11.78  565 |  Boston College
 647  Panagiotis Pagonis        =  +1.72      252  |   +0.69  987 |   +1.03  622 |   +4.32 1193 |  Drexel
 648  Tyrell Ward               =  +1.72      128  |   +1.28  575 |   +0.44 1146 |  +17.76  246 |  VCU
 649  Ahmere Carson             =  +1.72      318  |   +1.13  662 |   +0.59  981 |   +0.47 1552 |  Green Bay
 650  TJ Drain                  =  +1.72      150  |   +1.83  305 |   -0.11 1758 |  +11.47  586 |  Liberty


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Trey Green                =  +1.72      384  |   +2.08  216 |   -0.37 2020 |  +12.17  537 |  Saint Louis
 652  Jason Crowe Jr            =  +1.71      405  |   +1.18  642 |   +0.54 1031 |   +9.76  718 |  Missouri
 653  Sader Servilus            =  +1.71      148  |   +0.06 1605 |   +1.65  268 |  +11.36  591 |  Valparaiso
 654  Roddy Gayle Jr.           =  +1.71      316  |   +0.24 1433 |   +1.47  360 |   +7.45  903 |  Michigan
 655  Jeremiah Jackson          =  +1.71      350  |   +1.87  282 |   -0.16 1807 |   +7.87  869 |  Southern Ill.
 656  Jojo McIver               =  +1.70      304  |   +0.71  968 |   +0.99  659 |   +5.47 1090 |  Colorado St.
 657  Brant Byers               =  +1.70      283  |   -0.27 1977 |   +1.97  148 |   +9.08  779 |  Penn St.
 658  Harry Bates               =  +1.70      235  |   +0.56 1101 |   +1.14  555 |   +1.05 1485 |  Denver
 659  Jameel Brown              =  +1.70      209  |   +0.19 1481 |   +1.51  342 |   +8.23  836 |  Delaware
 660  Caleb Sanders             =  +1.69      352  |   +2.83   72 |   -1.14 2715 |   +6.13 1023 |  Tennessee Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Jimmy Oladokun Jr.        =  +1.69      270  |   +0.39 1262 |   +1.30  458 |   +6.56  973 |  Rice
 662  Vincent Neugebauer        =  +1.69      293  |   +0.24 1429 |   +1.45  372 |   +4.76 1143 |  Belmont
 663  Jovan Milicevic           =  +1.69      338  |   +0.31 1356 |   +1.38  407 |  +10.89  623 |  Xavier
 664  AJ Levine                 =  +1.68      139  |   +0.15 1522 |   +1.53  334 |   +9.83  710 |  Penn
 665  Ben Waller                =  +1.68      189  |   +1.93  270 |   -0.26 1903 |   +4.33 1192 |  UC Riverside
 666  Izzy Miles                =  +1.67      183  |   +1.14  660 |   +0.53 1040 |   +3.61 1254 |  Northwestern St.
 667  Marcus Kell               =  +1.67      286  |   +1.79  317 |   -0.12 1769 |  +10.01  694 |  Furman
 668  Jace Whiting              =  +1.67      262  |   +1.59  398 |   +0.07 1555 |   +9.53  738 |  UTEP
 669  Oskar Giltay              =  +1.66      179  |   -0.10 1787 |   +1.76  211 |  +15.66  347 |  UConn
 670  Ben Defty                 =  +1.66      216  |   +0.33 1327 |   +1.33  438 |  +16.36  302 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Anton Bonke               =  +1.66      153  |   -0.05 1718 |   +1.71  231 |  +17.03  271 |  Michigan St.
 672  Connor Igoe               =  +1.66      355  |   +0.08 1588 |   +1.58  312 |   +7.91  863 |  Columbia
 673  Jayden Tyler              =  +1.66      160  |   +0.45 1209 |   +1.21  507 |   +0.50 1547 |  Youngstown St.
 674  Shawn Simmons II          =  +1.65      126  |   +0.82  888 |   +0.83  764 |  +17.18  262 |  Houston Christian
 675  Kevin Overton             =  +1.65      246  |   -0.40 2094 |   +2.05  126 |  +14.45  406 |  Auburn
 676  Andreas Holst             =  +1.65      138  |   +2.00  248 |   -0.34 2001 |   +6.60  970 |  FIU
 677  Justin Nordin             =  +1.65      126  |   +0.21 1465 |   +1.44  376 |   +0.96 1496 |  Navy
 678  Renars Sondors            =  +1.65      197  |   +1.71  347 |   -0.06 1695 |  +12.12  541 |  Wyoming
 679  Brewer Carruth            =  +1.65      111  |   -0.11 1806 |   +1.76  213 |   +4.33 1191 |  Southern Miss.
 680  Eric Michaels             =  +1.65      238  |   +0.42 1243 |   +1.23  495 |   +4.39 1185 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Elijah Moore              =  +1.64      358  |   +1.61  392 |   +0.04 1600 |   +7.26  923 |  McNeese
 682  Michael Zanoni            =  +1.64      406  |   +1.33  549 |   +0.31 1276 |   +4.79 1139 |  Penn
 683  Avantae Parker            =  +1.64      367  |   +0.82  892 |   +0.82  771 |   +1.01 1488 |  Queens (NC)
 684  Chaz Watson               =  +1.64      277  |   +1.18  641 |   +0.46 1123 |   +9.28  759 |  Arkansas St.
 685  Xzayvier Brown            =  +1.64      274  |   +0.20 1476 |   +1.44  377 |   +8.87  792 |  Oklahoma
 686  Riccardo Greppi           =  +1.64      203  |   +0.03 1638 |   +1.61  291 |   +1.76 1417 |  Sam Houston
 687  Riley Kugel               =  +1.64      322  |   +1.75  332 |   -0.12 1766 |   +5.25 1102 |  UCF
 688  Brooklyn Hicks            =  +1.63      303  |   +0.48 1169 |   +1.15  546 |   +2.38 1363 |  CSUN
 689  Taj Manning               =  +1.63      180  |   +0.29 1379 |   +1.34  432 |  +21.38  133 |  Iowa St.
 690  Adrian Myers              =  +1.62      303  |   +0.60 1071 |   +1.03  625 |   +9.26  765 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Dez White                 =  +1.62      199  |   +1.04  719 |   +0.57  992 |   +6.05 1031 |  Temple
 692  Tyler Jackson             =  +1.61      143  |   +0.59 1076 |   +1.02  629 |   +0.84 1506 |  Hampton
 693  Maxim Logue               =  +1.61      106  |   +0.46 1202 |   +1.15  543 |   +7.06  940 |  Memphis
 694  Miles Rubin               =  +1.60      272  |   +0.61 1059 |   +1.00  648 |  +11.31  594 |  Tennessee
 695  Christian Jones           =  +1.60      255  |   +1.37  519 |   +0.23 1379 |  +17.87  240 |  Murray St.
 696  Cam Scott                 =  +1.60      354  |   +2.56  110 |   -0.95 2585 |   +2.49 1351 |  Temple
 697  Kenyon Giles              =  +1.60      348  |   +1.77  326 |   -0.17 1815 |  +11.61  575 |  Wichita St.
 698  Teodor Simic              =  +1.60      196  |   +0.66 1020 |   +0.94  689 |   +2.01 1391 |  UT Arlington
 699  Filip Petkovski           =  +1.60      281  |   +0.74  951 |   +0.86  742 |   +5.56 1079 |  UT Martin
 700  Tanner Davis              =  +1.60      113  |   +1.09  688 |   +0.51 1063 |   +9.30  755 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Elisee Assui              =  +1.60      277  |   +0.90  832 |   +0.69  882 |  +12.37  513 |  Florida St.
 702  Andrea Holden             =  +1.59      293  |   +1.19  626 |   +0.40 1176 |  +11.02  614 |  Wright St.
 703  Jonathan Barton           =  +1.59      209  |   -0.60 2257 |   +2.19  105 |   +8.14  844 |  Towson
 704  Alex Dickeson             =  +1.59      338  |   +1.11  678 |   +0.48 1101 |   +6.71  961 |  Colorado
 705  Jevon Hill                =  +1.59      244  |   +1.58  400 |   +0.00 1637 |   +9.00  784 |  San Diego
 706  Arne Osojnik              =  +1.58      130  |   -0.30 2015 |   +1.89  176 |   +5.85 1050 |  Northwestern St.
 707  Yanis Bamba               =  +1.58      169  |   -0.75 2390 |   +2.33   78 |   -0.34 1615 |  Maine
 708  Braden Hausen             =  +1.58      375  |   +0.44 1222 |   +1.14  553 |  +11.24  599 |  High Point
 709  Jaquay Randolph           =  +1.57      321  |   +1.35  538 |   +0.23 1380 |   +0.49 1550 |  Portland St.
 710  Keyon Kensie Jr.          =  +1.57      170  |   +0.91  825 |   +0.67  911 |  +10.45  656 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Chris Davis Jr            =  +1.57      421  |   +1.33  548 |   +0.24 1362 |   +7.65  887 |  South Fla.
 712  Walter Campbell           =  +1.57      136  |   +0.33 1326 |   +1.24  490 |   -0.27 1607 |  LSU New Orleans
 713  Cameron Holmes            =  +1.57      220  |   +1.48  464 |   +0.09 1522 |  +15.56  351 |  Arizona
 714  Davion Hannah             =  +1.57      171  |   -0.08 1756 |   +1.65  273 |  +16.40  299 |  South Carolina
 715  Ladji Coulibaly           =  +1.56      146  |   +0.42 1241 |   +1.14  549 |  +17.01  273 |  Seattle U
 716  Darnell Lloyd IV          =  +1.56      182  |   -0.97 2563 |   +2.53   53 |   +9.54  736 |  Boston U.
 717  PJ Haggerty               =  +1.56      323  |   -0.03 1703 |   +1.59  296 |  +10.97  621 |  Texas A&M
 718  Mekhi Mason               =  +1.56      397  |   +0.87  849 |   +0.69  888 |   +6.93  949 |  San Jose St.
 719  Kachi Nzeh                =  +1.56      309  |   +0.22 1455 |   +1.34  433 |   +4.90 1134 |  Delaware
 720  Jalen Jackson             =  +1.55      336  |   +1.19  631 |   +0.37 1211 |  +10.09  685 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Trent Perry               =  +1.55      133  |   +2.17  195 |   -0.62 2287 |  +15.75  340 |  Kansas
 722  Jake Wilkins              =  +1.55      288  |   +0.99  763 |   +0.56 1008 |  +10.85  625 |  California
 723  Jaylon Dean-Vines         =  +1.54      247  |   +1.27  582 |   +0.27 1336 |   +8.90  790 |  McNeese
 724  Kaleb Banks               =  +1.54      207  |   +0.58 1086 |   +0.96  681 |  +11.86  559 |  Tulsa
 725  Dante Censori-Hercules    =  +1.54      190  |   +0.40 1259 |   +1.14  551 |   +1.33 1453 |  Portland
 726  Gabe Oldham               =  +1.54      252  |   +0.37 1294 |   +1.17  528 |   +2.83 1319 |  Drake
 727  Malachi Richmond          =  +1.53      196  |   +1.04  723 |   +0.50 1080 |   -2.73 1832 |  Eastern Wash.
 728  Onyx Nnani                =  +1.53      336  |   +0.28 1390 |   +1.25  486 |   -1.89 1739 |  Bryant
 729  Bruno Alocen              =  +1.53      176  |   +0.34 1312 |   +1.18  524 |   +8.58  814 |  Valparaiso
 730  Davion Hill               =  +1.52      262  |   +2.10  211 |   -0.57 2235 |   +8.44  823 |  San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Anthony Pacciarelli       =  +1.52       99  |   +0.47 1181 |   +1.05  610 |   +9.26  764 |  Manhattan
 732  Chadlyn Traylor           =  +1.52      276  |   +0.97  781 |   +0.55 1010 |  +11.84  562 |  Wright St.
 733  Alex Mack                 =  +1.52      207  |   +0.24 1430 |   +1.28  466 |   -7.53 2282 |  Canisius
 734  Kendall Campbell          =  +1.51      215  |   +0.72  965 |   +0.80  785 |   +7.81  875 |  ETSU
 735  Ian Inman                 =  +1.51      264  |   +1.22  612 |   +0.29 1304 |   +7.51  899 |  Colorado
 736  Curtis Givens III         =  +1.51      164  |   -0.17 1867 |   +1.68  252 |  +10.13  678 |  Ohio St.
 737  Christian Jeffrey         =  +1.51      254  |   -0.55 2217 |   +2.06  124 |   +8.07  851 |  Loyola Chicago
 738  Todd Brogna               =  +1.51      280  |   -0.03 1704 |   +1.54  326 |   +0.13 1574 |  Merrimack
 739  Grant Randall             =  +1.51      365  |   +1.73  340 |   -0.22 1869 |   +5.96 1040 |  Dayton
 740  Cedric Taylor III         =  +1.50      485  |   -0.48 2158 |   +1.99  141 |   +1.99 1392 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Rashad King               =  +1.50      453  |   +0.82  891 |   +0.68  892 |   -0.18 1600 |  Northeastern
 742  Maxim Klitschko           =  +1.50      164  |   +0.77  926 |   +0.73  851 |   +5.69 1065 |  East Carolina
 743  Emmanuel Kanga            =  +1.50      189  |   +0.25 1413 |   +1.24  487 |  +16.31  307 |  George Mason
 744  Braeden Smith             =  +1.50      409  |   +1.89  276 |   -0.39 2054 |  +11.70  572 |  Notre Dame
 745  Caden Wilkins             =  +1.50      233  |   +1.39  510 |   +0.10 1512 |   +7.21  930 |  St. Thomas (MN)
 746  Talis Soulhac             =  +1.49      288  |   +0.11 1560 |   +1.38  404 |  +18.73  206 |  Murray St.
 747  Ian Platteeuw             =  +1.49      317  |   -0.22 1916 |   +1.70  241 |  +12.72  494 |  Davidson
 748  Makaih Williams           =  +1.49      173  |   +0.85  870 |   +0.64  938 |  +15.88  335 |  Grand Canyon
 749  Brayden Gross             =  +1.48      244  |   +1.33  551 |   +0.15 1452 |   +3.38 1278 |  NIU
 750  Kent Jackson              =  +1.47      419  |   +0.56 1103 |   +0.92  702 |   -2.13 1771 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Shane Kirker              =  +1.47      265  |   +1.68  353 |   -0.21 1858 |   -5.55 2101 |  Mercyhurst
 752  Darren Buchanan Jr.       =  +1.47      295  |   +0.31 1359 |   +1.17  531 |  +10.44  658 |  Rutgers
 753  Isaiah Henry              =  +1.47      386  |   +1.16  650 |   +0.31 1278 |   -1.09 1670 |  Queens (NC)
 754  Jeremy Clayville          =  +1.47      143  |   +0.38 1286 |   +1.09  590 |   +0.55 1540 |  Le Moyne
 755  Arden Conyers             =  +1.47      198  |   +0.92  813 |   +0.54 1021 |  +12.38  512 |  Charlotte
 756  Kobi Williams             =  +1.46      284  |   +1.81  313 |   -0.34 2000 |  +11.14  607 |  Tulsa
 757  Finley Bizjack            =  +1.46      250  |   +0.24 1441 |   +1.23  494 |  +15.51  359 |  West Virginia
 758  Styles Phipps             =  +1.46      350  |   +0.80  905 |   +0.66  919 |   +9.58  732 |  Nevada
 759  Ousmane Ndiaye            =  +1.46      174  |   +1.38  515 |   +0.08 1550 |  +10.11  682 |  Kentucky
 760  Kavien Jones              =  +1.45      160  |   +0.26 1412 |   +1.20  513 |   +7.78  878 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Robert Vaihola            =  +1.45      320  |   +0.29 1381 |   +1.16  534 |   +8.28  833 |  San Jose St.
 762  Bo Ogden                  =  +1.45      148  |   -0.00 1672 |   +1.45  367 |  +24.96   57 |  Texas
 763  Tama Isaac                =  +1.45      304  |   +0.69  986 |   +0.75  828 |   +5.35 1097 |  UC Irvine
 764  Caleb Foster              =  +1.45      260  |   +1.31  559 |   +0.13 1473 |  +12.89  489 |  Duke
 765  Alex Wilkins              =  +1.45      287  |   +1.68  357 |   -0.23 1884 |   +7.41  907 |  Kentucky
 766  CJ Brown                  =  +1.44      346  |   +1.05  716 |   +0.39 1188 |  +12.27  525 |  High Point
 767  Brayden O'Connor          =  +1.44      356  |   -0.16 1851 |   +1.59  299 |  +12.81  491 |  George Mason
 768  Jermaine Washington       =  +1.44      284  |   +0.39 1270 |   +1.05  613 |   -1.71 1726 |  New Mexico St.
 769  Jordan Frison             =  +1.44      302  |   +1.54  425 |   -0.10 1742 |  +10.46  654 |  Wichita St.
 770  Macon Emory               =  +1.44      235  |   +0.33 1328 |   +1.10  581 |  +11.74  570 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Okku Federiko             =  +1.44      308  |   +0.75  945 |   +0.68  889 |   +0.21 1567 |  Northwestern
 772  Ian Jackson               =  +1.43      346  |   +0.52 1139 |   +0.91  703 |  +14.62  396 |  St. John's (NY)
 773  Rob Dockery               =  +1.43      236  |   +0.23 1446 |   +1.20  514 |   +4.38 1186 |  La Salle
 774  Elliot Cadeau             =  +1.43      421  |   +0.50 1152 |   +0.92  700 |   +8.07  850 |  Michigan
 775  Zacch Wiggins             =  +1.42      376  |   +1.14  657 |   +0.28 1317 |   +5.81 1054 |  Old Dominion
 776  Trent Egbiremolen         =  +1.42      518  |   +1.50  446 |   -0.08 1716 |   +5.11 1116 |  Siena
 777  Bol Agu                   =  +1.42      253  |   -0.17 1869 |   +1.59  295 |   -2.22 1784 |  FDU
 778  Diego Trejo-Delgado       =  +1.42      163  |   +0.98  772 |   +0.44 1144 |   +2.09 1385 |  Idaho
 779  Kory Mincy                =  +1.42      345  |   +0.05 1619 |   +1.37  410 |  +10.34  665 |  South Carolina
 780  Nolan Groves              =  +1.42      160  |   -1.43 2862 |   +2.84   29 |  +17.13  263 |  Minnesota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  DeShawn Harris-Smith      =  +1.42      374  |   +0.41 1253 |   +1.01  637 |   +4.06 1219 |  Delaware
 782  TJ Nadeau                 =  +1.42      327  |   +0.87  851 |   +0.54 1022 |   +4.05 1220 |  Tulane
 783  Rob Lee Jr.               =  +1.42      225  |   +1.01  742 |   +0.40 1177 |   +7.62  890 |  Western Mich.
 784  Brice Dessert             =  +1.42      229  |   +1.05  714 |   +0.36 1217 |  +16.81  284 |  LSU
 785  Jimmie Williams           =  +1.41      244  |   +1.28  576 |   +0.13 1471 |   +8.43  824 |  Ohio St.
 786  Tyler Bike                =  +1.41      398  |   +0.09 1583 |   +1.33  441 |   -0.71 1641 |  New Hampshire
 787  Peyton Law                =  +1.41      245  |   +0.23 1447 |   +1.18  526 |   +1.45 1445 |  South Alabama
 788  Lino Mark                 =  +1.41      303  |   +1.49  452 |   -0.08 1721 |   +9.96  696 |  Rutgers
 789  Frankquon Sherman         =  +1.41      255  |   +0.25 1415 |   +1.15  540 |  +12.55  502 |  High Point
 790  Jaland Lowe               =  +1.41      457  |   +1.53  427 |   -0.13 1775 |   +9.74  723 |  Georgetown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Denis Badalau             =  +1.41      129  |   +0.02 1643 |   +1.38  406 |   +9.33  752 |  Towson
 792  Kai Rogers                =  +1.41      214  |   +0.04 1624 |   +1.36  417 |  +10.45  655 |  Oklahoma
 793  Jalen Wilson              =  +1.40      180  |   -0.27 1978 |   +1.67  255 |   -1.72 1728 |  UNI
 794  Malick Kordel             =  +1.40      193  |   +0.48 1178 |   +0.92  697 |  +16.56  295 |  Minnesota
 795  Corneilous Williams       =  +1.40      196  |   +2.16  197 |   -0.76 2422 |   +4.13 1213 |  Memphis
 796  Elmarko Jackson           =  +1.40      423  |   +2.25  177 |   -0.85 2508 |   +9.82  712 |  Georgetown
 797  Pearson Carmichael        =  +1.40      267  |   +0.45 1212 |   +0.95  686 |  +10.59  645 |  Boise St.
 798  Jakub Szumert             =  +1.40      275  |   -0.03 1697 |   +1.42  385 |  +13.83  429 |  SMU
 799  Pharaoh Compton           =  +1.39      148  |   +1.34  544 |   +0.06 1581 |   +7.60  893 |  Oregon
 800  Tanner Toolson            =  +1.39      314  |   +1.78  324 |   -0.39 2048 |  +13.70  439 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Jake Wahlin               =  +1.39      289  |   +0.34 1319 |   +1.05  608 |  +13.09  476 |  BYU
 802  Ade Popoola               =  +1.39      303  |   +0.65 1024 |   +0.74  839 |   +9.11  776 |  DePaul
 803  Chase Walker              =  +1.39      234  |   +2.94   59 |   -1.55 2971 |   +5.90 1044 |  Illinois St.
 804  Noah Meeusen              =  +1.39      302  |   +1.20  624 |   +0.19 1417 |   +8.84  795 |  DePaul
 805  Christian Reeves          =  +1.39      109  |   +1.25  590 |   +0.13 1478 |  +16.63  291 |  Kansas
 806  Nils Cooper               =  +1.39      298  |   +0.68  997 |   +0.70  875 |   +5.69 1066 |  UC Irvine
 807  Thomas Bassong            =  +1.38      266  |   +0.86  867 |   +0.53 1045 |  +10.43  660 |  Mississippi St.
 808  Tristan Beckford          =  +1.38      290  |   +1.60  393 |   -0.22 1868 |   +3.49 1265 |  Bowling Green
 809  Morris Ugusuk             =  +1.38      301  |   +1.84  297 |   -0.46 2120 |   +8.36  827 |  Stony Brook
 810  Ari Fulton                =  +1.38      341  |   +0.39 1266 |   +0.99  658 |  +10.55  649 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Chuck Bailey III          =  +1.38      314  |   +1.32  557 |   +0.06 1577 |   +6.20 1018 |  Delaware
 812  Kaden Johnson             =  +1.38      218  |   +0.01 1655 |   +1.37  413 |   +4.43 1182 |  Eastern Mich.
 813  Brady Dunlap              =  +1.38      208  |   +0.34 1314 |   +1.03  620 |  +12.72  496 |  Georgia
 814  Isaiah Brown              =  +1.38      169  |   +1.12  665 |   +0.25 1353 |  +15.54  356 |  Florida
 815  Guillaume Grotzinger      =  +1.38      325  |   -0.30 2009 |   +1.67  257 |   +6.76  955 |  Loyola Chicago
 816  Aziz Olajuwon             =  +1.38      298  |   +1.34  539 |   +0.03 1608 |   +9.03  781 |  Stanford
 817  Keelan Steele             =  +1.37      131  |   +0.56 1105 |   +0.82  776 |   +4.67 1151 |  Mercer
 818  Manie Joses               =  +1.37      148  |   -0.31 2026 |   +1.68  251 |   +8.09  848 |  Hawaii
 819  Preston Squire            =  +1.37      272  |   +0.09 1576 |   +1.28  463 |   +4.20 1206 |  Bowling Green
 820  Ryan Beasley              =  +1.37      401  |   +0.90  828 |   +0.47 1116 |   +4.03 1222 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Hayden Tibbits            =  +1.37      435  |   +1.96  260 |   -0.59 2251 |   +5.58 1075 |  St. Thomas (MN)
 822  Ernas Valauskas           =  +1.36      133  |   +0.44 1223 |   +0.92  699 |  +10.57  648 |  Dartmouth
 823  Jahmere Tripp             =  +1.36      244  |   +1.03  726 |   +0.33 1267 |  +13.31  466 |  Rhode Island
 824  Mekhi Lowery              =  +1.36      338  |   +0.39 1273 |   +0.97  672 |   +8.56  815 |  UIC
 825  Dusty Stromer             =  +1.36      376  |   +1.08  691 |   +0.27 1330 |   +5.93 1042 |  San Diego
 826  Jaiden Glover-Toscano     =  +1.35      336  |   +0.24 1438 |   +1.12  575 |  +10.73  632 |  Saint Joseph's
 827  Brian Harris              =  +1.35      117  |   +0.31 1345 |   +1.04  616 |   +4.41 1183 |  South Carolina St.
 828  Antione West              =  +1.35      343  |   +1.06  710 |   +0.30 1300 |   +8.71  802 |  Purdue
 829  Benjamin Ahmed            =  +1.35      151  |   +0.13 1545 |   +1.22  500 |  +18.25  227 |  Oklahoma St.
 830  Logan Imes                =  +1.35      272  |   +0.48 1174 |   +0.87  738 |   +9.85  709 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Donovan Criss             =  +1.34      173  |   +0.16 1515 |   +1.18  525 |  +12.71  497 |  UTEP
 832  Zach Philipkoski          =  +1.34      378  |   +1.36  525 |   -0.02 1668 |   +9.59  731 |  St. Bonaventure
 833  Ryan Mela                 =  +1.33      237  |   +0.24 1439 |   +1.10  586 |   +3.36 1280 |  Providence
 834  Brigham Rogers            =  +1.33      330  |   -0.07 1749 |   +1.40  397 |  +18.28  225 |  Murray St.
 835  Anthony Nimani            =  +1.33      246  |   +0.59 1073 |   +0.74  849 |   +5.58 1074 |  Cornell
 836  Jaden Steppe              =  +1.33      215  |   +1.31  560 |   +0.02 1623 |   +3.53 1262 |  Montana St.
 837  Bilal Abdur-Rahman        =  +1.33      156  |   -0.01 1679 |   +1.34  430 |   +0.78 1515 |  Alabama A&M
 838  Avery Thomas II           =  +1.33      265  |   +0.24 1426 |   +1.08  593 |   +6.66  964 |  Kennesaw St.
 839  Roman Siulepa             =  +1.32      156  |   -0.13 1827 |   +1.45  366 |  +19.47  188 |  Ole Miss
 840  Griffen Goodbary          =  +1.32      106  |   +0.32 1333 |   +0.99  649 |   +8.39  826 |  Drake


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Augustinas Kiudulas       =  +1.32      221  |   -0.18 1874 |   +1.50  347 |   +8.51  817 |  Western Mich.
 842  Andrew Alekseyenko        =  +1.32      235  |   +0.30 1366 |   +1.01  634 |   +1.22 1460 |  Colgate
 843  Aiden Argabright          =  +1.31      406  |   +0.94  804 |   +0.37 1202 |   +7.28  921 |  Richmond
 844  Justin Neely              =  +1.31      213  |   +1.80  316 |   -0.49 2155 |   +7.34  920 |  Colorado
 845  DaKari Spear              =  +1.30      163  |   -1.44 2871 |   +2.74   35 |  +20.63  156 |  Texas Tech
 846  Jonas Boulefaa            =  +1.30      176  |   +1.23  600 |   +0.07 1568 |  +18.60  209 |  Murray St.
 847  Jaion Pitt                =  +1.30      352  |   +0.66 1019 |   +0.64  936 |   +4.96 1130 |  Pacific
 848  Will Heimbrodt            =  +1.30      354  |   -0.18 1875 |   +1.47  361 |  +13.00  482 |  Seattle U
 849  Landen Joseph             =  +1.30      316  |   +0.78  917 |   +0.52 1056 |   +5.57 1076 |  Dayton
 850  Evan Sterck               =  +1.30      233  |   +0.46 1194 |   +0.83  763 |   -8.91 2412 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Cam Miles                 =  +1.29      344  |   +1.51  444 |   -0.22 1863 |   +1.80 1413 |  UNLV
 852  Braylon Wenger            =  +1.29      360  |   -0.18 1883 |   +1.48  358 |   +4.66 1154 |  Louisiana Tech
 853  Taylor Bol Bowen          =  +1.29      122  |   +0.94  802 |   +0.36 1226 |  +12.54  504 |  Oregon
 854  Lachlan Crate             =  +1.29      246  |   +0.08 1593 |   +1.21  504 |  +18.21  229 |  Murray St.
 855  Jayden Harris             =  +1.29      283  |   +0.69  989 |   +0.60  968 |   +0.25 1565 |  UMass Lowell
 856  Eric Dibami               =  +1.29      179  |   +0.30 1369 |   +0.99  656 |  +14.70  389 |  UC Santa Barbara
 857  LJ Smith                  =  +1.29      210  |   +2.06  226 |   -0.77 2436 |  +10.30  667 |  Ohio St.
 858  Zayden High               =  +1.29      350  |   +0.47 1186 |   +0.82  774 |   +9.26  762 |  South Fla.
 859  Marcus Johnson            =  +1.29      292  |   +1.15  653 |   +0.14 1469 |   +8.93  787 |  South Carolina
 860  Eric Mahaffey             =  +1.28      179  |   +0.51 1142 |   +0.77  812 |  +13.54  446 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  Lase Olalere              =  +1.28      234  |   -0.01 1674 |   +1.29  460 |   +2.55 1347 |  Charleston So.
 862  Damarion Winston          =  +1.28      159  |   -0.69 2342 |   +1.97  150 |   +1.26 1457 |  A&M-Corpus Christi
 863  Siebe Ledegen             =  +1.28      280  |   +0.99  756 |   +0.29 1315 |   +6.33 1008 |  Ohio
 864  Jamie Kaiser, Jr.         =  +1.28      404  |   +1.20  623 |   +0.08 1540 |   +6.53  981 |  Richmond
 865  Cooper Haynes             =  +1.28      125  |   +0.71  970 |   +0.57  998 |   +8.21  838 |  Belmont
 866  Nick Townsend             =  +1.28      413  |   +0.51 1144 |   +0.77  818 |   +8.09  849 |  Stanford
 867  Iyran Francis Jr.         =  +1.28      246  |   +0.61 1062 |   +0.67  901 |   +6.51  987 |  Louisiana Tech
 868  Ted Neal                  =  +1.27      208  |   +0.29 1376 |   +0.98  660 |   +5.03 1121 |  App State
 869  Garrett Johnson           =  +1.27      339  |   +1.76  328 |   -0.49 2153 |   +7.75  880 |  South Fla.
 870  Nigel James Jr.           =  +1.27      331  |   -0.71 2355 |   +1.98  145 |  +16.08  320 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Amarion Dickerson         =  +1.27      247  |   +1.53  430 |   -0.26 1907 |   +7.55  896 |  Grand Canyon
 872  Isaiah Elohim             =  +1.27      315  |   +0.63 1042 |   +0.65  934 |  +13.99  422 |  Virginia Tech
 873  TJ Coulter                =  +1.27      187  |   +0.97  780 |   +0.30 1291 |  +11.20  603 |  Nevada
 874  Jaxson Thompson           =  +1.26      317  |   +1.59  399 |   -0.33 1980 |   +4.64 1157 |  Rice
 875  CJ O'Hara                 =  +1.26      306  |   +0.86  864 |   +0.41 1173 |   +9.18  770 |  Wright St.
 876  Reid Cason                =  +1.26      170  |   +0.51 1148 |   +0.75  833 |  +10.12  679 |  UTEP
 877  Halvine Dzellat           =  +1.26      308  |   -0.10 1792 |   +1.36  420 |  +12.99  483 |  Seattle U
 878  David Douglas Jr.         =  +1.26      358  |   +1.28  574 |   -0.03 1673 |   +2.85 1318 |  NIU
 879  Braeden Carrington        =  +1.25      337  |   +0.37 1293 |   +0.88  724 |   +4.74 1144 |  Wisconsin
 880  Drew Scharnowski          =  +1.25      100  |   +1.17  648 |   +0.08 1538 |  +17.09  266 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Amare Bynum               =  +1.25      417  |   +1.86  290 |   -0.61 2279 |   +5.90 1045 |  Ohio St.
 882  Isaiah Chappell           =  +1.25      288  |   +0.76  940 |   +0.49 1093 |   +9.77  716 |  UC Davis
 883  Dylan Darling             =  +1.24      361  |   -0.27 1974 |   +1.51  339 |   +8.82  797 |  Grand Canyon
 884  Goc Malual                =  +1.24      107  |   -1.45 2879 |   +2.69   42 |  +11.34  593 |  Colorado
 885  Jayce Nathaniel           =  +1.24      247  |   +0.58 1087 |   +0.66  915 |   +8.21  839 |  UIC
 886  Mohammad Habhab           =  +1.24      333  |   +0.07 1594 |   +1.17  530 |   +3.48 1267 |  Eastern Mich.
 887  Dominic Eason             =  +1.24      284  |   +0.77  921 |   +0.47 1119 |   +5.67 1068 |  Lamar University
 888  Benjamin Schuch           =  +1.24      113  |   +1.25  591 |   -0.02 1664 |  +16.16  315 |  New Mexico
 889  Zander Carter             =  +1.24      314  |   +1.38  516 |   -0.14 1784 |   +5.48 1088 |  Liberty
 890  Decarl Payne              =  +1.23      134  |   +0.33 1330 |   +0.91  708 |  +10.40  663 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Jake DiMichele            =  +1.23      254  |   +0.87  853 |   +0.36 1216 |  +10.11  681 |  Duquesne
 892  Jonathan Sanderson        =  +1.23      204  |   +1.18  639 |   +0.05 1588 |  +10.79  628 |  Notre Dame
 893  Cole Cloer                =  +1.23      261  |   +0.58 1085 |   +0.65  930 |   +4.07 1218 |  Alabama
 894  Terrence Brown            =  +1.23      396  |   +0.26 1405 |   +0.97  675 |   +4.72 1146 |  North Carolina
 895  Brayden Boe               =  +1.23      170  |   +0.60 1065 |   +0.63  948 |  +20.50  161 |  Utah St.
 896  Jonovan Wilkinson         =  +1.23      182  |   +0.90  834 |   +0.33 1262 |   +7.16  933 |  St. Thomas (MN)
 897  Dylan Ducommun            =  +1.23      286  |   +0.83  881 |   +0.39 1186 |   -1.60 1715 |  Buffalo
 898  Brandon Jennings          =  +1.23      276  |   +1.52  435 |   -0.30 1953 |   +9.96  697 |  VCU
 899  Tijan Saine Jr.           =  +1.23      370  |   +1.45  476 |   -0.23 1875 |   +3.50 1264 |  FIU
 900  LA Pratt                  =  +1.22      414  |   +0.98  767 |   +0.24 1373 |   -1.32 1687 |  Northwestern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Koree Cotton              =  +1.22      278  |   -0.08 1766 |   +1.31  453 |  +11.94  552 |  DePaul
 902  Brock Mendoza             =  +1.21      152  |   +1.19  625 |   +0.02 1621 |   -0.98 1660 |  Central Mich.
 903  Shane Pendergrass         =  +1.21      159  |   +0.57 1090 |   +0.64  937 |  +16.32  305 |  George Mason
 904  Garret Dutro              =  +1.21      158  |   +0.68  995 |   +0.53 1046 |   -0.55 1632 |  Montana
 905  Gregory Dunson Jr         =  +1.21      176  |   +1.35  534 |   -0.14 1781 |   +5.50 1086 |  Colorado St.
 906  Aleks Alston              =  +1.21      223  |   +0.73  956 |   +0.48 1099 |   +3.02 1304 |  UAB
 907  Derrick Green             =  +1.21      207  |   -1.10 2660 |   +2.31   83 |   +2.25 1370 |  Coastal Carolina
 908  Hudson Mayes              =  +1.21      272  |   +1.34  540 |   -0.14 1782 |   +8.59  812 |  New Mexico
 909  Khoi Thurmon              =  +1.20      185  |   -0.25 1954 |   +1.45  369 |   +7.35  915 |  Old Dominion
 910  Aleksa Milenkovic         =  +1.20      142  |   +0.81  900 |   +0.39 1184 |   -0.28 1608 |  California Baptist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Jayson Petty              =  +1.20      262  |   +0.03 1636 |   +1.16  533 |   -3.35 1886 |  Central Mich.
 912  Eli Shetlar               =  +1.20      239  |   +0.21 1469 |   +0.99  657 |   +3.94 1229 |  Drake
 913  Ege Demir                 =  +1.19      226  |   +0.52 1136 |   +0.68  897 |  +10.35  664 |  Duquesne
 914  Tylen Riley               =  +1.19      212  |   +0.19 1486 |   +1.00  643 |  +12.25  528 |  Cincinnati
 915  Ace Buckner               =  +1.19      410  |   +1.17  645 |   +0.02 1617 |   +1.61 1432 |  Clemson
 916  Jonathan Moss             =  +1.19      215  |   -0.38 2082 |   +1.57  314 |   +3.91 1231 |  App State
 917  Eetu Heinonen             =  +1.19      130  |   -0.02 1687 |   +1.21  508 |  +16.67  289 |  Davidson
 918  Jalin Holland             =  +1.19      283  |   +0.06 1607 |   +1.12  566 |   +6.27 1014 |  Colorado
 919  Brandon Rechsteiner       =  +1.19      427  |   +0.75  943 |   +0.43 1154 |   +1.89 1405 |  Kansas St.
 920  Khalil London             =  +1.19      264  |   +0.72  963 |   +0.47 1118 |  -10.73 2559 |  ULM


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  Sammy Jackson             =  +1.18      100  |   -0.35 2060 |   +1.54  329 |  +19.68  176 |  VCU
 922  Milan Momcilovic          =  +1.18      393  |   +1.18  635 |   -0.00 1641 |   +6.38 1002 |  Kentucky
 923  Jemai Lake                =  +1.18      170  |   +0.94  800 |   +0.24 1366 |  +18.46  218 |  Oregon St.
 924  Jalen Pitre               =  +1.18      184  |   +0.64 1032 |   +0.54 1026 |   -0.07 1586 |  Buffalo
 925  CJ Luster                 =  +1.17      295  |   +2.32  155 |   -1.15 2718 |   +9.29  758 |  UNCW
 926  Kaiden Bailey             =  +1.17      165  |   +0.29 1384 |   +0.89  720 |   +9.51  739 |  Georgia Tech
 927  Nathan De Sousa           =  +1.17      187  |   +1.67  361 |   -0.50 2165 |   +6.64  966 |  Gonzaga
 928  LeJuan Watts              =  +1.17      360  |   +1.46  473 |   -0.29 1938 |   +3.36 1281 |  Washington
 929  Moussa Konare             =  +1.17      159  |   -0.08 1765 |   +1.25  479 |   +4.77 1141 |  Western Ky.
 930  Matas Buteliauskas        =  +1.17      120  |   -0.43 2115 |   +1.60  293 |   +3.71 1248 |  Buffalo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  KJ Younger                =  +1.17      215  |   +0.29 1372 |   +0.87  736 |  +14.36  411 |  Texas St.
 932  Grayson Grove             =  +1.17      212  |   +1.42  492 |   -0.26 1905 |  +10.84  626 |  Minnesota
 933  Conrad Luczynski          =  +1.16      132  |   +0.86  865 |   +0.31 1289 |   -2.25 1790 |  Central Mich.
 934  AJ Bates                  =  +1.16      143  |   -0.20 1902 |   +1.36  416 |  +20.16  168 |  Utah St.
 935  Jack Janicki              =  +1.16      104  |   +0.72  961 |   +0.44 1148 |  +13.46  457 |  Wisconsin
 936  Nedas Raupelis            =  +1.15      201  |   +1.01  744 |   +0.14 1460 |  +10.63  641 |  Rhode Island
 937  KJ LaMonte                =  +1.15      299  |   +0.67 1006 |   +0.48 1102 |   -3.02 1860 |  Mercer
 938  Peyton McCollum           =  +1.15      155  |   +1.76  330 |   -0.62 2284 |  +15.51  358 |  Iowa
 939  Ethan Elliott             =  +1.14      221  |   +0.24 1427 |   +0.90  715 |   +3.82 1240 |  Northern Ky.
 940  Timothy Bollin            =  +1.14      255  |   -0.10 1790 |   +1.24  488 |   +2.37 1364 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Sam Brown                 =  +1.14      383  |   +0.49 1157 |   +0.65  929 |  +11.49  585 |  Davidson
 942  Jaden Daughtry            =  +1.14      252  |   +1.10  680 |   +0.04 1599 |   +8.27  834 |  Stony Brook
 943  Shane Cherry              =  +1.14      239  |   +1.05  711 |   +0.09 1534 |   -1.82 1734 |  Mercer
 944  Mervedi Miteo             =  +1.14      100  |   +0.81  894 |   +0.33 1266 |  +15.25  371 |  Rutgers
 945  Mouhamed Sylla            =  +1.14      258  |   +1.04  724 |   +0.10 1515 |  +15.94  327 |  West Virginia
 946  Emmanuel Okorafor         =  +1.14      113  |   +0.83  884 |   +0.31 1285 |  +10.40  662 |  Wichita St.
 947  Dylan Williamson          =  +1.14      326  |   +0.64 1031 |   +0.50 1079 |  +11.17  606 |  Rhode Island
 948  Jordan Clayton            =  +1.13      367  |   +0.69  983 |   +0.44 1142 |   +2.18 1374 |  Massachusetts
 949  Elijah Jones              =  +1.13      231  |   +0.17 1502 |   +0.96  680 |  +13.87  426 |  George Mason
 950  Jaden Matingou            =  +1.13      212  |   +0.29 1377 |   +0.84  758 |   +6.60  971 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Gage Lattimore            =  +1.13      174  |   +0.19 1480 |   +0.94  694 |   +7.81  876 |  James Madison
 952  Miles Byrd                =  +1.13      374  |   -0.50 2175 |   +1.63  281 |   +6.10 1028 |  Providence
 953  Johan Munch               =  +1.13      200  |   +0.52 1138 |   +0.61  959 |  +11.26  598 |  SMU
 954  Dasonte Bowen             =  +1.12      384  |   +1.36  523 |   -0.24 1888 |   +6.21 1017 |  Penn St.
 955  London Praytor            =  +1.12      134  |   +0.00 1659 |   +1.12  571 |   +3.30 1285 |  Montana St.
 956  CHRIS.JONES               =  +1.12      215  |   +0.45 1211 |   +0.67  898 |   +4.57 1170 |  Georgia St.
 957  Cameron Lomax             =  +1.12      117  |   +2.00  246 |   -0.88 2539 |  +16.07  322 |  SMU
 958  Momo Nkugwa               =  +1.12      305  |   +1.23  605 |   -0.11 1762 |   -0.09 1590 |  Vermont
 959  Jeremiah Davis            =  +1.11      250  |   +2.26  172 |   -1.15 2720 |   +1.92 1403 |  Montana St.
 960  Jon Mekonnen              =  +1.11      304  |   +1.32  555 |   -0.22 1861 |   +6.12 1024 |  South Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Cade Bennett              =  +1.11      220  |   +1.27  585 |   -0.16 1801 |   -7.08 2234 |  Northern Ariz.
 962  Darrel Yepdo              =  +1.11      163  |   +0.93  811 |   +0.18 1428 |   +4.10 1215 |  Vermont
 963  Triston Wilson            =  +1.10      348  |   +1.33  553 |   -0.22 1870 |   -2.91 1846 |  Presbyterian
 964  Kobi Pearson              =  +1.10      160  |   +0.73  952 |   +0.37 1208 |   +6.35 1006 |  SFA
 965  Jaquan Womack             =  +1.10      327  |   +0.63 1036 |   +0.46 1121 |   +5.90 1046 |  Towson
 966  Nolan Winter              =  +1.10      310  |   +0.19 1488 |   +0.91  704 |   +4.25 1200 |  Wisconsin
 967  Kobe McDowell-White       =  +1.10      348  |   +1.03  733 |   +0.07 1562 |   +4.65 1156 |  Chattanooga
 968  John Carter               =  +1.09      233  |   -0.78 2410 |   +1.87  182 |  +12.32  518 |  Davidson
 969  Jaziah Harper             =  +1.09      209  |   +2.28  166 |   -1.19 2755 |   -0.68 1639 |  North Dakota St.
 970  DeShawn Gory              =  +1.09      417  |   +0.85  869 |   +0.24 1365 |  +14.65  392 |  Oregon St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  Tyler Doyle               =  +1.09      401  |   +1.04  721 |   +0.05 1596 |   -3.89 1944 |  Bellarmine
 972  Clayton Parker            =  +1.09      335  |   +1.95  261 |   -0.87 2530 |   -2.99 1852 |  Morehead St.
 973  Devin Vanterpool          =  +1.09      153  |   -0.27 1982 |   +1.36  421 |   +6.01 1035 |  Providence
 974  M.J. Wardlow              =  +1.09      217  |   +1.06  709 |   +0.03 1610 |   +6.14 1022 |  Lamar University
 975  Ndewedo Newbury           =  +1.08      260  |   -0.26 1966 |   +1.34  428 |   +4.30 1195 |  San Francisco
 976  Giannos Xanthopoulos      =  +1.08      109  |   -0.70 2352 |   +1.78  206 |   +2.12 1382 |  New Hampshire
 977  Billy White III           =  +1.08      242  |   +2.28  165 |   -1.20 2767 |  +10.46  653 |  SMU
 978  EJ Horton                 =  +1.08      189  |   -1.26 2767 |   +2.34   77 |   +7.34  919 |  North Texas
 979  Kruz McClure              =  +1.07      245  |   -0.96 2554 |   +2.03  131 |  +11.58  577 |  DePaul
 980  BJ Ranson                 =  +1.07      337  |   -0.08 1763 |   +1.16  539 |   +9.53  737 |  Saint Joseph's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Jackson Keith             =  +1.07      239  |   +0.62 1052 |   +0.46 1127 |  +12.05  545 |  Davidson
 982  RJ Smith                  =  +1.07      203  |   -0.31 2024 |   +1.38  408 |  +13.22  469 |  UC Santa Barbara
 983  Derek Rollins             =  +1.07      159  |   +0.31 1344 |   +0.75  832 |   -2.25 1788 |  Lindenwood
 984  Trevor Mullin             =  +1.07      344  |   +0.82  889 |   +0.24 1360 |   -3.31 1880 |  Yale
 985  Jacob Dar                 =  +1.06      288  |   +0.25 1424 |   +0.82  775 |   +3.35 1282 |  Rice
 986  Malick Diallo             =  +1.06      182  |   -0.37 2069 |   +1.43  382 |   +4.68 1149 |  Loyola Chicago
 987  Jeremiah Cherry           =  +1.06      281  |   +0.81  897 |   +0.25 1355 |   +9.12  775 |  San Diego St.
 988  Micah Smith               =  +1.06      234  |   +0.22 1456 |   +0.84  759 |   -5.53 2099 |  West Ga.
 989  Chaze Harris              =  +1.05      243  |   +1.88  279 |   -0.83 2487 |   +8.23  837 |  Charlotte
 990  Al Amadou                 =  +1.04      108  |   +1.54  419 |   -0.50 2166 |   -8.30 2354 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Jeremy Foumena            =  +1.04      159  |   +0.70  979 |   +0.34 1249 |   +3.14 1299 |  UNLV
 992  Mikey Williams            =  +1.04      174  |   -0.78 2415 |   +1.82  195 |   -1.35 1691 |  Sacramento St.
 993  Joaquim Boumtje Boumtje   =  +1.03      281  |   -0.11 1801 |   +1.14  548 |  +12.46  508 |  Duke
 994  Michael Mora              =  +1.03      234  |   +0.64 1035 |   +0.40 1180 |  +11.19  604 |  Wyoming
 995  Javan Simmons             =  +1.03      310  |   +1.10  682 |   -0.07 1709 |   +5.10 1117 |  Ohio
 996  Malchiah Marable          =  +1.03      156  |   +0.16 1512 |   +0.87  734 |   +0.05 1579 |  Central Ark.
 997  Dominik Robinson          =  +1.03      149  |   +0.54 1113 |   +0.49 1085 |   +0.46 1554 |  Washington St.
 998  Kyran Tilley              =  +1.03      360  |   -0.60 2252 |   +1.63  285 |   +4.55 1174 |  Louisiana Tech
 999  Kanye Clary               =  +1.03      118  |   +0.32 1335 |   +0.70  873 |  +10.51  650 |  Oklahoma St.
1000  Kameron Taylor            =  +1.03      392  |   +1.85  294 |   -0.82 2485 |  +10.24  669 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  D.J. Wagner               =  +1.02      336  |   +0.96  789 |   +0.07 1564 |   +6.38 1003 |  Maryland
1002  Adriel Nyorha             =  +1.02      394  |   +1.10  679 |   -0.08 1724 |   +4.73 1145 |  Pacific
1003  Ryan Jackson, Jr.         =  +1.02      132  |   +0.68  999 |   +0.34 1245 |   +9.95  699 |  UTEP
1004  Larry Johnson             =  +1.02      320  |   +2.05  230 |   -1.03 2644 |   +6.46  991 |  McNeese
1005  Brett Freeman             =  +1.02      140  |   -0.51 2179 |   +1.52  335 |   -1.65 1718 |  Tarleton St.
1006  Damon Howard Jr           =  +1.02      107  |   -0.40 2097 |   +1.42  388 |  +12.21  531 |  Tennessee St.
1007  Joshua Dalton             =  +1.01      311  |   +0.84  878 |   +0.17 1437 |   -2.53 1813 |  Elon
1008  Preston Fowler            =  +1.01      356  |   +1.83  306 |   -0.81 2477 |   +7.87  868 |  James Madison
1009  Boubacar Djigo            =  +1.01      142  |   +0.34 1323 |   +0.67  900 |   +8.68  805 |  Marshall
1010  Kolton Mitchell           =  +1.01      293  |   +1.35  529 |   -0.34 1997 |   +5.83 1053 |  Ohio


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  DJ Hudson                 =  +1.01      140  |   +0.87  854 |   +0.14 1466 |  +11.49  584 |  UIC
1012  Parker Jones              =  +1.01      329  |   +0.99  758 |   +0.02 1625 |   -0.78 1646 |  Colgate
1013  Lee Dort                  =  +1.01      118  |   +1.08  696 |   -0.07 1712 |  +11.58  578 |  California
1014  Khaafiq Myers             =  +1.01      344  |   +0.33 1329 |   +0.67  899 |   +8.71  801 |  Saint Joseph's
1015  Solomon Ominu             =  +1.00      168  |   +0.24 1431 |   +0.76  823 |   -5.72 2120 |  LSU New Orleans
1016  Matthieu Biembongo        =  +1.00      115  |   -0.89 2503 |   +1.90  172 |   -0.95 1655 |  Western Ill.
1017  Carlos Medlock Jr.        =  +1.00      154  |   +1.23  602 |   -0.23 1883 |  +12.88  490 |  Michigan St.
1018  Will Garlock              =  +1.00      192  |   +0.18 1493 |   +0.82  779 |   +3.98 1225 |  Wisconsin
1019  Anthony Thompson          =  +1.00      234  |   +0.49 1159 |   +0.51 1067 |   +9.57  733 |  Ohio St.
1020  Aaron Goldstein           =  +1.00      125  |   +1.29  569 |   -0.29 1942 |   +2.45 1355 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  Jaydon Young              =  +1.00      226  |   +1.46  468 |   -0.47 2127 |   +6.40  999 |  North Carolina
1022  Jamal Sumlin              =  +0.99      302  |   +0.69  985 |   +0.30 1296 |   +3.00 1307 |  Kent St.
1023  Chris Johnson             =  +0.99      326  |   +1.53  431 |   -0.54 2200 |  +14.31  412 |  Oregon St.
1024  Terrance Arceneaux        =  +0.99      173  |   +0.48 1170 |   +0.51 1060 |  +16.86  281 |  George Washington
1025  Amon Dörries              =  +0.99      334  |   +2.20  189 |   -1.20 2764 |   +6.83  954 |  Richmond
1026  Jason Clarke Jr.          =  +0.99      176  |   +0.49 1155 |   +0.50 1078 |   +1.41 1449 |  IU Indy
1027  Jordy Barnes              =  +0.99      310  |   +0.09 1578 |   +0.90  711 |   +1.00 1489 |  Utah Valley
1028  Dhani Miller              =  +0.99      315  |   -0.21 1911 |   +1.20  510 |   +3.18 1294 |  Kent St.
1029  Lance Waddles             =  +0.98      420  |   +1.95  262 |   -0.97 2599 |   -1.07 1668 |  Campbell
1030  Brock Vice                =  +0.98      313  |   +1.15  655 |   -0.17 1811 |   +1.84 1409 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Logan Duncomb             =  +0.98      335  |   +1.81  310 |   -0.84 2490 |  +12.33  517 |  Notre Dame
1032  Christian King            =  +0.98      217  |   +1.12  670 |   -0.14 1786 |   +2.60 1340 |  Montana St.
1033  Chansey Willis Jr.        =  +0.97      347  |   +0.31 1364 |   +0.67  905 |   +2.63 1335 |  Kent St.
1034  RJ Jones                  =  +0.97      170  |   +0.15 1518 |   +0.82  777 |   +1.20 1465 |  Washington St.
1035  RaSheed Jones             =  +0.97      203  |   +0.76  941 |   +0.21 1392 |   +9.75  720 |  Rutgers
1036  Sasa Ciani                =  +0.97      161  |   -0.04 1709 |   +1.01  636 |   -1.98 1754 |  Sacramento St.
1037  Trevon Carter-Givens      =  +0.96      127  |   -0.34 2049 |   +1.30  455 |  +13.53  449 |  Creighton
1038  Mister Dean               =  +0.96      104  |   +0.95  791 |   +0.01 1630 |   +3.79 1243 |  UCF
1039  Kaleb Glenn               =  +0.96      160  |   -0.09 1770 |   +1.05  611 |  +12.95  484 |  Michigan St.
1040  King Grace                =  +0.96      246  |   +1.73  337 |   -0.77 2439 |   +8.82  796 |  Mississippi St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Peyton Marshall           =  +0.96      136  |   +0.69  984 |   +0.26 1341 |  +11.77  566 |  Charlotte
1042  Kerem Konan               =  +0.96      332  |   +0.68 1002 |   +0.28 1320 |   +7.85  870 |  Duquesne
1043  Tamiel Green              =  +0.96      197  |   -0.02 1686 |   +0.98  668 |   -6.19 2160 |  Northern Ariz.
1044  Kaden House               =  +0.95      250  |   +0.72  962 |   +0.23 1377 |   +4.82 1138 |  Maryland
1045  Erik Makke                =  +0.95      272  |   +1.71  344 |   -0.76 2425 |   +2.48 1353 |  SFA
1046  Brandon Garrison          =  +0.95      269  |   +2.07  220 |   -1.12 2700 |   +3.83 1239 |  Alabama
1047  Abdramane Siby            =  +0.95      170  |   +0.48 1167 |   +0.47 1113 |  +16.24  312 |  Syracuse
1048  Sheek Pearson             =  +0.95      133  |   +0.34 1318 |   +0.61  960 |  +15.97  325 |  Saint Louis
1049  Dontrez Williams          =  +0.95      256  |   +0.45 1214 |   +0.50 1074 |   +1.99 1393 |  UNLV
1050  Jeremiah Jones            =  +0.95      305  |   +0.70  980 |   +0.25 1356 |   +6.61  969 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Jaylen Smith              =  +0.95      421  |   +1.02  740 |   -0.07 1710 |   +3.49 1266 |  Kansas City
1052  Arrinten Page             =  +0.94      231  |   +0.02 1648 |   +0.92  698 |   +5.75 1059 |  Providence
1053  Baron Walker              =  +0.94      128  |   +0.87  858 |   +0.07 1553 |  +10.71  634 |  Butler
1054  Cheikh Biteye             =  +0.94      113  |   -0.18 1881 |   +1.12  573 |   -3.94 1950 |  Nicholls
1055  Katrelle Harmon           =  +0.94      278  |   +1.00  748 |   -0.07 1706 |   +7.60  891 |  Creighton
1056  Neiko Mundey              =  +0.94      103  |   +0.19 1479 |   +0.74  837 |  +21.00  148 |  Texas A&M
1057  Gabe Weis                 =  +0.94      129  |   +0.70  977 |   +0.24 1374 |   +4.45 1181 |  Western Ky.
1058  Timotej Malovec           =  +0.94      260  |   +1.23  599 |   -0.30 1950 |   +1.78 1415 |  Kansas St.
1059  Brett Decker Jr.          =  +0.94      244  |   +0.95  796 |   -0.01 1656 |  +13.54  445 |  Baylor
1060  Jamari McDowell           =  +0.93      301  |   +1.94  267 |   -1.01 2626 |  +10.50  651 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Yonatan Levy              =  +0.93      244  |   +0.39 1272 |   +0.54 1023 |   +5.22 1106 |  Chattanooga
1062  Jaylin Stewart            =  +0.93      113  |   +1.40  501 |   -0.48 2134 |   +6.26 1016 |  SMU
1063  Kristian Gonzalez         =  +0.92      242  |   +0.62 1051 |   +0.31 1283 |   +0.23 1566 |  Idaho
1064  Colin White               =  +0.92      136  |   -0.24 1948 |   +1.17  532 |   +9.68  727 |  Akron
1065  Kennard Davis Jr.         =  +0.92      333  |   +0.23 1443 |   +0.69  886 |   +7.84  872 |  Missouri
1066  Amadou Doumbia            =  +0.92      248  |   +0.08 1590 |   +0.84  757 |   +7.93  861 |  Arkansas St.
1067  Jibbe Sicking             =  +0.92      327  |   -1.07 2636 |   +1.99  139 |   +4.65 1155 |  Kansas City
1068  Jeremiah Johnson          =  +0.92      204  |   +0.56 1100 |   +0.35 1229 |   +9.74  722 |  Tulsa
1069  Troy Henderson            =  +0.92      138  |   +0.81  901 |   +0.11 1504 |  +12.51  506 |  Tennessee
1070  Olivier Rioux             =  +0.91      204  |   +0.53 1121 |   +0.38 1196 |   +5.25 1103 |  UC Irvine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Gabriel Landeira          =  +0.91      159  |   +0.62 1046 |   +0.29 1303 |  +11.62  574 |  Georgetown
1072  Quel'Ron House            =  +0.91      271  |   +1.19  629 |   -0.27 1927 |  +13.14  473 |  Texas St.
1073  Devin Royal               =  +0.91      371  |   +0.24 1432 |   +0.67  902 |   +6.46  992 |  Villanova
1074  Adlan Elamin              =  +0.91      146  |   +0.25 1416 |   +0.66  918 |  +13.48  455 |  Cincinnati
1075  Khaman Maker              =  +0.91      192  |   +0.22 1461 |   +0.69  885 |   +7.94  860 |  Marshall
1076  Tyus Parrish-Tillman      =  +0.90      217  |   -0.21 1906 |   +1.11  578 |   -0.93 1654 |  UC Riverside
1077  Marley Zeller             =  +0.90      142  |   +0.31 1354 |   +0.59  975 |   +4.52 1176 |  Cal St. Fullerton
1078  Elias Rapieque            =  +0.90      196  |   -1.25 2763 |   +2.14  112 |   +4.57 1171 |  Loyola Chicago
1079  Jerrin Samuel             =  +0.89      142  |   -0.02 1692 |   +0.92  701 |  +10.77  630 |  Furman
1080  Mike James                =  +0.89      394  |   -0.34 2045 |   +1.23  499 |   +7.12  938 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Uriyah Rojas              =  +0.89      305  |   +1.61  386 |   -0.72 2388 |  +10.06  689 |  Wyoming
1082  Michael Belle             =  +0.89      213  |   +0.60 1069 |   +0.29 1307 |   +8.05  852 |  VCU
1083  Johnny Kinziger           =  +0.89      420  |   +1.45  478 |   -0.56 2222 |   +2.56 1344 |  Illinois St.
1084  Isaiah Johnson-Arigu      =  +0.89      321  |   +1.73  336 |   -0.85 2504 |   -4.14 1971 |  UNI
1085  Dominick Nelson           =  +0.88      318  |   -0.15 1845 |   +1.03  619 |   +0.49 1549 |  Utah Valley
1086  Dallis Dillard            =  +0.88      221  |   +0.76  931 |   +0.12 1488 |   +1.86 1408 |  Temple
1087  Mookie Cook               =  +0.88      224  |   +0.81  898 |   +0.07 1559 |   +6.01 1036 |  San Jose St.
1088  Jonathan Griman           =  +0.88      135  |   +0.39 1268 |   +0.49 1091 |   +7.69  884 |  Arizona St.
1089  Grant Neal                =  +0.88      180  |   +0.33 1332 |   +0.55 1014 |   -2.99 1854 |  Bellarmine
1090  Billy Smith               =  +0.88      307  |   +1.48  462 |   -0.60 2265 |   +0.84 1507 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  David Tubek               =  +0.88      294  |   +0.95  790 |   -0.08 1714 |   -7.65 2295 |  USC Upstate
1092  Zach Kinziger             =  +0.87      162  |   +0.79  915 |   +0.09 1536 |   +5.20 1110 |  Wisconsin
1093  Vincent Delano            =  +0.87      230  |   +0.89  836 |   -0.02 1666 |   -6.24 2166 |  Northern Colo.
1094  Roddie Anderson III       =  +0.87      331  |   -0.04 1713 |   +0.91  706 |   +9.43  743 |  Seton Hall
1095  Armon Almuttar            =  +0.87      116  |   -0.13 1822 |   +1.00  646 |   +1.05 1484 |  Northwestern St.
1096  Yoav Vitlem               =  +0.87      398  |   -1.31 2795 |   +2.17  108 |   +2.59 1342 |  San Francisco
1097  EJ Vernon                 =  +0.87      193  |   -0.84 2470 |   +1.71  238 |   +7.27  922 |  Boston U.
1098  Julien Gomez              =  +0.87      184  |   +0.43 1234 |   +0.44 1141 |   +7.03  943 |  Western Mich.
1099  Caden Powell              =  +0.86      215  |   +0.33 1331 |   +0.54 1034 |  +10.59  646 |  Baylor
1100  Isaac Hawkins             =  +0.86      181  |   +0.97  776 |   -0.11 1753 |   +1.25 1458 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Kris Keinys               =  +0.86      151  |   +0.80  902 |   +0.06 1576 |   +9.93  701 |  Houston Christian
1102  Julius Thedford           =  +0.86      192  |   +0.73  957 |   +0.13 1474 |   +4.25 1199 |  Memphis
1103  Kole Williams             =  +0.86      247  |   +0.39 1269 |   +0.47 1111 |   -3.86 1942 |  Le Moyne
1104  Isaiah Sutherland         =  +0.86      238  |   +0.48 1179 |   +0.38 1193 |   -0.74 1642 |  Green Bay
1105  Fynn Lastring             =  +0.85      217  |   +0.40 1258 |   +0.45 1129 |   +5.43 1093 |  New Mexico
1106  Rolyns Aligbe             =  +0.85      181  |   -0.38 2074 |   +1.23  496 |  +12.15  538 |  Xavier
1107  Aidan McDowell            =  +0.85      342  |   +0.29 1380 |   +0.56 1004 |   -1.90 1741 |  Sam Houston
1108  Will Felton               =  +0.85      246  |   +0.02 1647 |   +0.83  765 |   +2.92 1313 |  N.C. A&T
1109  Ty Pence                  =  +0.85      254  |   +0.36 1298 |   +0.48 1096 |   +8.70  804 |  Akron
1110  Cade Norris               =  +0.84      317  |   +1.44  480 |   -0.60 2268 |   -0.16 1598 |  Samford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Josh Bowman               =  +0.84      137  |   +1.03  731 |   -0.19 1831 |   +7.34  917 |  Chattanooga
1112  Benny Gealer              =  +0.84      325  |   +1.23  607 |   -0.39 2047 |   +7.49  901 |  UIC
1113  Cameron Grant             =  +0.84      336  |   +1.43  487 |   -0.59 2255 |   -5.62 2110 |  UNC Greensboro
1114  Nick Allen                =  +0.84      131  |   +0.27 1399 |   +0.56 1002 |   +6.98  946 |  Illinois St.
1115  Ven-Allen Lubin           =  +0.83      382  |   +0.51 1145 |   +0.32 1272 |   +9.37  747 |  NC State
1116  Madden Collins            =  +0.83      357  |   +1.73  339 |   -0.90 2551 |   +0.30 1562 |  American
1117  Devin Williams            =  +0.83      235  |   +0.92  815 |   -0.09 1732 |   +8.85  794 |  Seton Hall
1118  Kayde Dotson              =  +0.83      149  |   +0.12 1551 |   +0.71  872 |   -1.13 1675 |  UC San Diego
1119  Devon Pryor               =  +0.82      314  |   -0.04 1705 |   +0.86  744 |   -1.42 1694 |  UTRGV
1120  Jayden Dawson             =  +0.82      297  |   +0.34 1316 |   +0.48 1103 |   +5.51 1084 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Vaughn Weems              =  +0.82      348  |   +0.81  896 |   +0.01 1633 |   +7.54  897 |  Nevada
1122  Dai Dai Ames              =  +0.82      256  |   -0.00 1671 |   +0.82  773 |   +7.96  858 |  Tennessee
1123  Sin'Cere Jones            =  +0.82      101  |   -0.06 1730 |   +0.87  735 |  +16.28  311 |  Virginia Tech
1124  Eli Sancomb               =  +0.82      319  |   +1.66  365 |   -0.85 2505 |   +4.47 1179 |  Liberty
1125  HARRY.BEAUCHAMP           =  +0.81       99  |   -0.09 1777 |   +0.90  713 |   -1.52 1707 |  Central Ark.
1126  Precious Idiaru           =  +0.81      255  |   +1.49  454 |   -0.68 2347 |   -0.25 1606 |  IU Indy
1127  Landon Vanderwarker       =  +0.81      195  |   -0.74 2386 |   +1.55  322 |   +4.55 1173 |  Kent St.
1128  Michael Marcus Jr.        =  +0.81      110  |   +0.95  794 |   -0.14 1787 |  +15.71  341 |  George Mason
1129  Marqus Marion             =  +0.80      269  |   +0.31 1352 |   +0.49 1081 |   +2.63 1336 |  ETSU
1130  Oliver Kanden             =  +0.80      150  |   +1.35  532 |   -0.55 2209 |   +5.76 1057 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Jayden Riley              =  +0.80      121  |   -0.20 1904 |   +1.00  647 |   +0.99 1491 |  SIUE
1132  Beau Billingsley          =  +0.80      182  |   -0.29 2003 |   +1.09  591 |   +0.44 1556 |  A&M-Corpus Christi
1133  Malik Mack                =  +0.80      401  |   +0.42 1235 |   +0.37 1204 |   +4.57 1169 |  Providence
1134  Jackson Holt              =  +0.79      240  |   +0.59 1079 |   +0.21 1396 |   -4.11 1964 |  Eastern Ky.
1135  Kaia Isaac                =  +0.79      265  |   -0.88 2495 |   +1.67  258 |   -3.00 1856 |  Portland
1136  Lazar Milosevic           =  +0.79      240  |   +2.08  217 |   -1.29 2822 |   +1.75 1418 |  Longwood
1137  Corey Chest               =  +0.79      129  |   +0.86  860 |   -0.07 1708 |   +4.63 1158 |  McNeese
1138  Ishan Sharma              =  +0.79      375  |   +1.23  601 |   -0.44 2106 |  +10.72  633 |  Saint Louis
1139  Kaden Magwood             =  +0.79      157  |   +0.47 1185 |   +0.32 1273 |  +12.92  487 |  Murray St.
1140  Kamari Jones              =  +0.78      111  |   +0.22 1458 |   +0.57  999 |   -3.70 1930 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Tristen Guillouette       =  +0.78      139  |   +0.79  909 |   -0.01 1657 |   +7.14  936 |  FGCU
1142  Cale Barclay              =  +0.78      211  |   +0.45 1216 |   +0.33 1254 |   -7.96 2329 |  Southern Utah
1143  Adam Harakow              =  +0.78      237  |   +0.05 1612 |   +0.73  859 |   +6.44  993 |  Western Mich.
1144  Javon Perry               =  +0.78      101  |   +0.41 1249 |   +0.37 1209 |  +13.45  459 |  Rhode Island
1145  Reese Miller              =  +0.78      297  |   -0.33 2037 |   +1.10  583 |   +6.72  959 |  UTEP
1146  Gerard O'Keefe            =  +0.77      340  |   +0.96  787 |   -0.19 1829 |   +6.28 1012 |  Columbia
1147  Maksim Brnovic            =  +0.77      205  |   +0.97  778 |   -0.20 1837 |  +12.92  488 |  Arizona
1148  Christopher Kirkpatrick   =  +0.77      289  |   +0.93  809 |   -0.16 1797 |   +1.94 1401 |  Princeton
1149  Max Pikaar                =  +0.77      327  |   +1.57  407 |   -0.80 2466 |   +6.08 1029 |  Southern Ill.
1150  Hudson Scroggins          =  +0.77      103  |   +0.74  946 |   +0.03 1611 |   +7.15  935 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Cameron Fens              =  +0.77      134  |   +0.21 1467 |   +0.56 1005 |   +5.92 1043 |  North Carolina
1152  Ansar Osman               =  +0.77      102  |   +0.20 1471 |   +0.57 1000 |   -1.84 1736 |  North Ala.
1153  Elias Obenyah             =  +0.77      162  |   +0.07 1601 |   +0.70  879 |   +7.65  888 |  Stanford
1154  Julius Price              =  +0.76      414  |   +0.61 1054 |   +0.14 1456 |   +6.94  948 |  Stanford
1155  Antoine Lorick III        =  +0.76      272  |   +0.12 1552 |   +0.64  941 |   -1.97 1753 |  Buffalo
1156  Maki Johnson              =  +0.75      289  |   +2.40  142 |   -1.64 3015 |   +4.86 1135 |  ETSU
1157  Elijah Price              =  +0.75      363  |   +1.39  509 |   -0.64 2301 |   +7.68  886 |  Nevada
1158  Christophe Pare           =  +0.75      136  |   -0.79 2422 |   +1.54  324 |   -7.62 2292 |  UIW
1159  Joe Sayler                =  +0.75      311  |   +1.46  469 |   -0.71 2375 |   +5.21 1107 |  South Dakota St.
1160  Cole Certa                =  +0.75      399  |   -0.22 1921 |   +0.97  671 |   +0.96 1495 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Anton Strelnikov          =  +0.75      195  |   +0.31 1361 |   +0.44 1136 |   +4.93 1133 |  Dartmouth
1162  Andrew Osasuyi            =  +0.75      125  |   +0.10 1571 |   +0.65  927 |  +12.02  546 |  Georgia
1163  Ozgur Cengiz              =  +0.75      196  |   +1.52  440 |   -0.77 2433 |   +5.98 1038 |  Stony Brook
1164  Alier Maluk               =  +0.75      252  |   +1.74  333 |   -0.99 2615 |   +6.62  968 |  McNeese
1165  Ruben Dominguez           =  +0.75      229  |   -0.48 2153 |   +1.23  498 |  +11.34  592 |  Xavier
1166  Oliver Junker             =  +0.74      121  |   +0.50 1151 |   +0.24 1370 |   +0.00 1581 |  North Dakota St.
1167  Kayvaun Mulready          =  +0.74      432  |   +1.61  390 |   -0.87 2529 |   +9.28  760 |  Georgetown
1168  Arness Lawson             =  +0.74      188  |   +0.57 1098 |   +0.18 1432 |   +7.75  881 |  Duquesne
1169  Ariik Mawien              =  +0.74      113  |   +0.69  991 |   +0.05 1589 |   -1.92 1744 |  Northern Colo.
1170  Hunter Harding            =  +0.74      160  |   +0.94  798 |   -0.21 1847 |   -2.07 1767 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Christian Williams        =  +0.74      318  |   +0.65 1026 |   +0.09 1535 |   +3.23 1291 |  Cal St. Fullerton
1172  Gasper Kocevar            =  +0.73      128  |   -0.04 1710 |   +0.77  815 |   +4.96 1129 |  Howard
1173  John Bol                  =  +0.73      297  |   +0.05 1613 |   +0.68  896 |   +3.57 1257 |  UCF
1174  JaQualon "JQ" Roberts     =  +0.73      156  |   +0.28 1392 |   +0.45 1132 |  +12.19  534 |  Davidson
1175  Langston Redfield         =  +0.73      161  |   +0.61 1055 |   +0.12 1496 |   +4.97 1127 |  UC Irvine
1176  Elijah Duval              =  +0.72      202  |   +0.90  830 |   -0.18 1823 |   +3.21 1292 |  UAB
1177  Tunde Vahlberg Fasasi     =  +0.72      356  |   +0.45 1208 |   +0.27 1334 |   +7.06  939 |  New Mexico
1178  Darius Washington III     =  +0.72      301  |   +0.53 1122 |   +0.18 1424 |   -1.31 1686 |  Coastal Carolina
1179  Luka Savanovic            =  +0.72      114  |   +0.67 1014 |   +0.05 1591 |   +1.90 1404 |  Campbell
1180  Cam Manyawu               =  +0.72      103  |   -0.38 2081 |   +1.10  588 |  +15.50  360 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Salim London              =  +0.71      415  |   +0.64 1030 |   +0.07 1556 |   +0.95 1497 |  UAB
1182  Marqui Worthy             =  +0.71      283  |   +1.44  481 |   -0.73 2395 |   +5.37 1095 |  San Diego
1183  Milhan Charles            =  +0.71      139  |   +0.57 1095 |   +0.14 1464 |   +2.77 1325 |  Fla. Atlantic
1184  Ben Bradford              =  +0.71      324  |   -0.07 1751 |   +0.78  802 |   +2.56 1346 |  Col. of Charleston
1185  Quan Lax                  =  +0.71      222  |   +0.79  914 |   -0.08 1725 |   -3.71 1934 |  North Ala.
1186  Ryan Blount               =  +0.70      244  |   +0.45 1215 |   +0.26 1351 |   +3.16 1295 |  Tulane
1187  Luke Gray                 =  +0.70      280  |   +0.39 1260 |   +0.31 1284 |   -3.23 1874 |  Oral Roberts
1188  Evan Boisdur              =  +0.70      291  |   +0.38 1288 |   +0.33 1265 |   -0.52 1630 |  Abilene Christian
1189  Parker Friedrichsen       =  +0.70      150  |   +0.49 1166 |   +0.22 1389 |   +5.20 1109 |  Washington
1190  Jeremy Elyzee             =  +0.70      358  |   +1.30  565 |   -0.60 2267 |   +1.55 1438 |  UAB


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Sam Wright                =  +0.70      282  |   +0.81  895 |   -0.11 1759 |   -0.40 1621 |  Colgate
1192  TreVaun Clark             =  +0.70      126  |   +0.04 1625 |   +0.66  920 |   +0.00 1582 |  UT Arlington
1193  Josh Reed                 =  +0.70      334  |   +0.27 1397 |   +0.42 1158 |   +6.30 1010 |  Penn St.
1194  Owen Bronston, Jr.        =  +0.70      177  |   -0.18 1888 |   +0.88  726 |   -7.72 2303 |  Cleveland St.
1195  Augustus Gerhart          =  +0.70      243  |   +0.49 1156 |   +0.20 1401 |   +4.18 1209 |  Penn
1196  Rene D'Amelio             =  +0.70      193  |   -0.08 1764 |   +0.78  804 |   -2.16 1775 |  California Baptist
1197  Marcis Ponder             =  +0.69      265  |   +0.67 1007 |   +0.02 1622 |  +10.63  640 |  Florida St.
1198  Mason Fuentes             =  +0.69      178  |   -0.06 1729 |   +0.75  834 |   -8.41 2361 |  Stetson
1199  Dimitri Clerc             =  +0.69      112  |   -0.00 1664 |   +0.69  884 |   +6.34 1007 |  Massachusetts
1200  Elijah Gertrude           =  +0.69      232  |   -0.13 1820 |   +0.82  780 |  +14.63  395 |  Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Dax Hall                  =  +0.69      232  |   +2.08  218 |   -1.39 2879 |   +8.65  806 |  New Mexico
1202  Caden Pierce              =  +0.68      294  |   +0.54 1110 |   +0.14 1463 |   +6.41  997 |  Purdue
1203  Eoin Dillon               =  +0.68      226  |   -0.55 2219 |   +1.24  491 |   +1.07 1480 |  Belmont
1204  Jaxson Ford               =  +0.68      198  |   +0.14 1532 |   +0.54 1035 |   -5.29 2075 |  East Texas A&M
1205  Bryson Lucas              =  +0.68      359  |   +2.16  196 |   -1.48 2931 |   +0.49 1548 |  FGCU
1206  Akbar Waheed III          =  +0.68      109  |   -0.46 2134 |   +1.13  556 |   +9.95  698 |  St. Bonaventure
1207  Oscar Goodman             =  +0.68      129  |   +0.69  988 |   -0.01 1663 |  +11.94  553 |  Michigan
1208  Korbin Dixon              =  +0.68      108  |   -0.46 2131 |   +1.13  560 |   +0.73 1520 |  Elon
1209  Marin Petkov              =  +0.68      140  |   +0.14 1539 |   +0.54 1032 |   +5.15 1113 |  Ohio
1210  Brennan Miller            =  +0.67      257  |   +0.88  842 |   -0.21 1855 |   -2.18 1776 |  SIUE


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Riley Jacobs              =  +0.67      330  |   -0.04 1711 |   +0.71  870 |   -5.81 2130 |  UMBC
1212  Liutauras Lelevicius      =  +0.67      341  |   +0.61 1058 |   +0.06 1578 |   +2.04 1389 |  Clemson
1213  Aidan Hadaway             =  +0.67      162  |   -0.80 2434 |   +1.47  362 |   -1.24 1683 |  Green Bay
1214  Daemar Kelly              =  +0.67      117  |   -0.22 1927 |   +0.89  718 |   -4.06 1961 |  Mercyhurst
1215  David Terrell Jr.         =  +0.67      291  |   +0.39 1261 |   +0.27 1332 |   +9.81  713 |  SMU
1216  Sean Logan                =  +0.66      321  |   -1.12 2685 |   +1.79  204 |   +8.47  820 |  Saint Joseph's
1217  Jamarion Davis-Fleming    =  +0.66      104  |   -0.89 2499 |   +1.55  323 |   +5.76 1058 |  Alabama
1218  Demar Burton              =  +0.66      188  |   +0.32 1338 |   +0.34 1252 |  -10.73 2560 |  Eastern Ill.
1219  Ronnie Harrison           =  +0.66      291  |   +0.53 1120 |   +0.12 1486 |   -1.99 1757 |  Washington St.
1220  Caden Symons              =  +0.66      289  |   +0.82  886 |   -0.17 1810 |   +1.56 1437 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Chendall Weaver           =  +0.66      209  |   +0.20 1478 |   +0.46 1122 |  +13.07  479 |  Houston
1222  Elton James               =  +0.66      169  |   +0.49 1164 |   +0.17 1438 |   -0.51 1628 |  Ga. Southern
1223  Ben Oosterbaan            =  +0.66      196  |   -0.18 1887 |   +0.84  761 |   +8.16  841 |  San Francisco
1224  Jaylen Thompson           =  +0.66      226  |   -0.68 2331 |   +1.33  436 |   +3.90 1233 |  Pacific
1225  Izaiah Day                =  +0.65      165  |   +1.22  611 |   -0.57 2230 |   -3.52 1907 |  Morehead St.
1226  Lathan Sommerville        =  +0.65      215  |   +1.24  597 |   -0.59 2248 |   +2.35 1365 |  Washington
1227  Dillon Watt               =  +0.65      303  |   +0.59 1078 |   +0.07 1569 |   -2.68 1825 |  Army West Point
1228  Kris Parker               =  +0.65      181  |   -1.08 2638 |   +1.73  225 |   +7.74  882 |  Kennesaw St.
1229  Sir Issac Herron          =  +0.65      108  |   +0.11 1556 |   +0.54 1030 |   +2.71 1329 |  Temple
1230  Julen Iturbe              =  +0.65      310  |   +0.47 1187 |   +0.18 1426 |   +1.06 1481 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Isaiah Lewis              =  +0.65      163  |   -0.10 1784 |   +0.75  836 |   -0.98 1659 |  A&M-Corpus Christi
1232  Jaheem Webber             =  +0.65      226  |   +0.38 1283 |   +0.27 1339 |   +7.36  913 |  Southern Ill.
1233  Jahki Gupton              =  +0.64      172  |   +3.20   37 |   -2.55 3192 |   -7.79 2311 |  Norfolk St.
1234  Will James, Jr.           =  +0.64      289  |   -0.29 1998 |   +0.93  695 |   +0.27 1563 |  Toledo
1235  Foday Sheriff             =  +0.64      210  |   +1.30  562 |   -0.66 2328 |   -7.03 2229 |  Chicago St.
1236  Dylan James               =  +0.64      317  |   -1.00 2583 |   +1.64  275 |  +15.00  382 |  George Washington
1237  Joshua Obiora             =  +0.64      340  |   +1.12  669 |   -0.48 2137 |   -1.34 1689 |  Delaware St.
1238  Noah Lewis                =  +0.64      179  |   +0.52 1133 |   +0.12 1494 |   +9.75  721 |  Wright St.
1239  Chidi Chiakwelu           =  +0.64      252  |   +0.20 1477 |   +0.44 1138 |   -2.75 1835 |  Presbyterian
1240  Trevon Payton             =  +0.64      316  |   -0.99 2575 |   +1.63  284 |   -2.05 1766 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Sam Orme                  =  +0.64      252  |   +0.11 1562 |   +0.53 1044 |  +14.15  418 |  Nebraska
1242  Luke Skaljac              =  +0.64      278  |   +1.12  668 |   -0.48 2141 |   +5.32 1098 |  Miami (OH)
1243  Yoav Berman               =  +0.64      363  |   +0.65 1025 |   -0.01 1660 |   +7.23  928 |  Duquesne
1244  Del Jones                 =  +0.63      123  |   -0.98 2569 |   +1.61  290 |   +9.74  724 |  Seton Hall
1245  Ben Shtolzberg            =  +0.63      179  |   +0.84  880 |   -0.20 1846 |  +15.82  339 |  Murray St.
1246  Mike Broxton jr           =  +0.63      129  |   +1.39  506 |   -0.77 2427 |   -0.91 1653 |  UTSA
1247  Dominykas Daubaris        =  +0.63      155  |   +1.24  592 |   -0.61 2281 |  +11.00  617 |  California
1248  Ali Assran                =  +0.63      152  |   -0.34 2048 |   +0.96  677 |   -4.88 2036 |  Cal Poly
1249  Buddy Hammer Jr.          =  +0.63      170  |   -0.05 1721 |   +0.68  893 |   +9.17  771 |  Akron
1250  Saliou Niang              =  +0.63      295  |   +0.53 1123 |   +0.09 1521 |  +15.86  337 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Seydina N'Diaye           =  +0.63      226  |   -0.50 2176 |   +1.13  562 |   +3.82 1241 |  FIU
1252  Stas Sivka                =  +0.62      192  |   +0.40 1256 |   +0.22 1387 |   +0.11 1575 |  William & Mary
1253  Maruan Cicic              =  +0.62      153  |   +0.91  820 |   -0.29 1943 |   -0.63 1634 |  Green Bay
1254  Donovan Williams Jr.      =  +0.62      138  |   +1.28  580 |   -0.66 2323 |  +14.70  390 |  Georgia
1255  Josiah Cunningham         =  +0.62      246  |   +0.96  786 |   -0.34 1998 |   +7.99  857 |  Columbia
1256  Ylan Esso Essis           =  +0.62      274  |   -0.09 1772 |   +0.70  874 |   +6.27 1013 |  UC Davis
1257  Trey Williams Jr          =  +0.62      131  |   +0.33 1325 |   +0.28 1316 |   +0.93 1500 |  Missouri St.
1258  Scottie Hubbard           =  +0.62      119  |   +0.51 1150 |   +0.11 1505 |   +6.64  965 |  Old Dominion
1259  Dayan Nessah              =  +0.61      280  |   +0.13 1549 |   +0.49 1094 |   +5.95 1041 |  Loyola Chicago
1260  Will Shaver               =  +0.61      243  |   -0.10 1789 |   +0.71  869 |   -0.33 1614 |  Samford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Gus Yalden                =  +0.61      152  |   +0.70  982 |   -0.09 1728 |   +5.29 1099 |  Vermont
1262  Emmanuel Stephen          =  +0.61      101  |   +0.85  872 |   -0.24 1889 |   +2.92 1314 |  CSUN
1263  Rashaud Marshall          =  +0.61      242  |   -0.36 2063 |   +0.97  673 |   -3.64 1923 |  Austin Peay
1264  Brayden Young             =  +0.61      230  |   -0.88 2498 |   +1.49  352 |   -0.31 1611 |  Northeastern
1265  Elidjah Savane            =  +0.61      261  |   -0.78 2414 |   +1.39  402 |   -0.75 1645 |  Ga. Southern
1266  Adante’ Holiman           =  +0.60      295  |   +1.82  308 |   -1.21 2775 |   +5.47 1089 |  Old Dominion
1267  Darius Adams              =  +0.60      198  |   -0.52 2190 |   +1.12  570 |  +11.51  582 |  NC State
1268  Jay Rodgers               =  +0.60      101  |   +0.17 1505 |   +0.43 1152 |   +9.32  754 |  Penn St.
1269  KJ Cochran                =  +0.60      115  |   +1.24  594 |   -0.64 2302 |   +4.54 1175 |  Santa Clara
1270  Shane Blakeney            =  +0.60      129  |   +0.54 1114 |   +0.06 1571 |  +11.03  613 |  South Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Jacob Bascom              =  +0.60      147  |   -0.87 2489 |   +1.46  364 |   -2.18 1777 |  Central Mich.
1272  Luke Rasmussen            =  +0.60      267  |   +0.08 1586 |   +0.51 1059 |   +4.22 1204 |  Marshall
1273  Maximo Adams              =  +0.59      323  |   -1.17 2718 |   +1.76  210 |   +4.59 1165 |  North Carolina
1274  Damien Mayo Jr.           =  +0.59      325  |   +0.39 1265 |   +0.20 1404 |   +6.38 1001 |  Southern Ill.
1275  Fabian Flores             =  +0.59      193  |   -0.53 2200 |   +1.12  565 |   +9.10  777 |  DePaul
1276  Kareem Stagg              =  +0.59      268  |   +1.88  278 |   -1.29 2824 |   +9.70  726 |  Georgia
1277  Tianhao (Howie) Wu        =  +0.59      129  |   +0.19 1490 |   +0.41 1172 |  -15.26 2853 |  Mississippi Val.
1278  Isaiah Brown              =  +0.59      190  |   +0.01 1651 |   +0.58  987 |   +2.53 1349 |  Howard
1279  Jasraj Gill               =  +0.59      331  |   +0.53 1125 |   +0.06 1580 |   -3.64 1922 |  Lafayette
1280  Brandon Fussell           =  +0.59      148  |   +0.39 1271 |   +0.20 1408 |   +1.29 1456 |  Samford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Kany Musungay Tchanda     =  +0.59      136  |   +0.79  910 |   -0.21 1848 |   +0.41 1558 |  Longwood
1282  Hank Alvey                =  +0.59      290  |   -0.10 1783 |   +0.68  890 |   -0.39 1619 |  Lehigh
1283  Aidan Cammann             =  +0.59      184  |   +0.39 1276 |   +0.20 1407 |   +9.30  756 |  Stanford
1284  Braelon Green             =  +0.58      317  |   -0.84 2463 |   +1.42  387 |   +2.14 1378 |  Eastern Mich.
1285  Trevon Lewis              =  +0.58      157  |   -0.01 1673 |   +0.59  979 |  -15.25 2850 |  Texas Southern
1286  Jalen Vazquez             =  +0.58      254  |   +1.03  729 |   -0.45 2110 |   +0.76 1517 |  Lehigh
1287  Nic Codie                 =  +0.58      161  |   -0.72 2366 |   +1.30  454 |   +8.45  821 |  SMU
1288  Torian Lee                =  +0.58      135  |   +0.16 1514 |   +0.42 1162 |   +4.77 1140 |  UC Irvine
1289  Montana Wheeler           =  +0.57      178  |   +0.82  890 |   -0.24 1891 |   +3.42 1275 |  Kansas St.
1290  Massamba Diop             =  +0.57      262  |   +1.29  572 |   -0.71 2377 |   +6.56  976 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Dallas Washington         =  +0.57      177  |   +0.29 1382 |   +0.29 1310 |   -0.35 1616 |  UC Riverside
1292  Uriah Tenette             =  +0.57      368  |   +0.22 1454 |   +0.35 1236 |   +5.86 1048 |  New Mexico
1293  Tyler Harris              =  +0.57      156  |   -0.73 2377 |   +1.30  456 |   +1.54 1439 |  UNLV
1294  Alton Hamilton IV         =  +0.56      302  |   +0.03 1642 |   +0.54 1028 |   -7.21 2249 |  Eastern Wash.
1295  Jamari Phillips           =  +0.56      275  |   -0.18 1886 |   +0.75  835 |   -1.64 1717 |  Washington St.
1296  Taj Au-Duke               =  +0.56      380  |   -0.18 1873 |   +0.74  845 |   +7.78  879 |  St. Bonaventure
1297  Matt Bewley               =  +0.56      124  |   -0.64 2301 |   +1.20  509 |   -7.06 2231 |  LIU
1298  Alliou Fall               =  +0.56      197  |   -0.45 2125 |   +1.01  638 |   +0.81 1511 |  Iona
1299  Diing Maiwen              =  +0.56      148  |   -0.26 1963 |   +0.82  781 |   -3.98 1953 |  FDU
1300  Gavin Gores               =  +0.56      234  |   -0.21 1909 |   +0.77  819 |  +10.02  693 |  Wyoming


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Bryce Heard               =  +0.56      269  |   -0.11 1800 |   +0.67  908 |   +8.97  785 |  Wichita St.
1302  Caden Bell                =  +0.56      300  |   +1.08  695 |   -0.52 2179 |   -2.22 1785 |  UTRGV
1303  Myles Walker              =  +0.55      131  |   -0.19 1889 |   +0.74  840 |   +6.41  996 |  Nevada
1304  Samson Reilly             =  +0.55      289  |   +2.19  190 |   -1.64 3011 |   -3.06 1862 |  Sacred Heart
1305  Mason Ritter              =  +0.55      289  |   +1.02  741 |   -0.47 2125 |   +6.26 1015 |  Columbia
1306  Christian Doerr           =  +0.55      231  |   -0.15 1843 |   +0.70  880 |   +6.58  972 |  Towson
1307  Ty-Laur Johnson           =  +0.55      266  |   -0.90 2506 |   +1.45  371 |   +0.59 1536 |  Tennessee St.
1308  Marcus Jackson            =  +0.55      181  |   -0.18 1880 |   +0.73  855 |   -6.39 2177 |  Mercyhurst
1309  Eli Herbert               =  +0.55      283  |   +1.48  458 |   -0.94 2572 |   +3.93 1230 |  Liberty
1310  Axton Perry               =  +0.54      178  |   +0.69  994 |   -0.15 1790 |   -4.96 2045 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Josh Smith                =  +0.54      250  |   +0.95  795 |   -0.41 2068 |   -4.62 2014 |  Southern Ind.
1312  Kai Simpson               =  +0.54      325  |   +0.51 1149 |   +0.03 1607 |   -3.36 1887 |  Northwestern St.
1313  Christian Martin          =  +0.54      127  |   -0.34 2051 |   +0.88  730 |   +4.12 1214 |  Massachusetts
1314  Jorke Aav                 =  +0.54      206  |   -0.18 1878 |   +0.72  864 |   +1.20 1463 |  Longwood
1315  Tajuan Simpkins           =  +0.54      262  |   +1.49  451 |   -0.96 2587 |   +7.69  885 |  Mississippi St.
1316  Trevian Carson            =  +0.53      131  |   -0.02 1682 |   +0.55 1015 |  +12.93  486 |  Cincinnati
1317  Kameron Foman             =  +0.53      278  |   +0.44 1227 |   +0.09 1520 |   -8.17 2347 |  Chicago St.
1318  Jed Miller                =  +0.53      246  |   +0.64 1028 |   -0.11 1757 |   +0.90 1503 |  Montana St.
1319  Nate Malosa               =  +0.53      284  |   -1.22 2746 |   +1.75  218 |  -12.45 2677 |  Milwaukee
1320  BJ Ward                   =  +0.53      368  |   +0.46 1197 |   +0.07 1566 |   +2.19 1373 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Isaac Celiscar            =  +0.52      258  |   -0.04 1708 |   +0.56 1003 |   +9.88  708 |  Baylor
1322  Isaiah Mbeng              =  +0.52      214  |   +0.18 1497 |   +0.34 1240 |   -2.00 1758 |  Elon
1323  Makhan Diouf              =  +0.52      161  |   -0.18 1879 |   +0.70  878 |   -2.23 1786 |  Lindenwood
1324  Bradyn Hubbard            =  +0.52      243  |   +1.24  595 |   -0.72 2384 |   -2.69 1826 |  Little Rock
1325  Alonzo Clawson-Smith      =  +0.52      236  |   +0.71  967 |   -0.20 1838 |   -7.34 2263 |  Southeast Mo. St.
1326  Jordan Marsh              =  +0.52      201  |   +0.39 1267 |   +0.12 1483 |   +2.35 1366 |  Temple
1327  Dallas Hobbs              =  +0.52      221  |   +0.18 1494 |   +0.33 1256 |   +1.09 1478 |  Rice
1328  Frederik Erichsen         =  +0.51      247  |   -0.45 2129 |   +0.97  674 |   -3.72 1936 |  Radford
1329  CADE.TYSON                =  +0.51      144  |   +1.19  628 |   -0.67 2343 |  +10.10  683 |  Minnesota
1330  Jabez Jenkins             =  +0.51      288  |   -0.78 2409 |   +1.29  461 |   +2.78 1322 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  De'Ante Green             =  +0.51      304  |   +0.53 1126 |   -0.02 1667 |   +6.56  977 |  Tennessee Tech
1332  Jaxson Terry              =  +0.51      140  |   +0.61 1057 |   -0.10 1740 |   +5.72 1062 |  Boston U.
1333  Caleb Hollenbeck          =  +0.51      213  |   +1.03  727 |   -0.52 2177 |   +6.42  995 |  Tennessee Tech
1334  Justin Houser             =  +0.51      225  |   -0.12 1815 |   +0.63  943 |   +0.60 1535 |  FGCU
1335  Will McClendon            =  +0.51      296  |   +1.23  606 |   -0.72 2383 |   +6.55  978 |  Pepperdine
1336  Cooper Schwieger          =  +0.51      167  |   -0.14 1840 |   +0.65  925 |  +12.53  505 |  Florida St.
1337  Kamden McGilveary         =  +0.50      181  |   +0.48 1168 |   +0.02 1615 |   -5.66 2114 |  Ball St.
1338  Kam Burton                =  +0.50      257  |   +1.84  298 |   -1.34 2851 |   -1.02 1665 |  La Salle
1339  Jack Browder              =  +0.50      193  |   +1.03  728 |   -0.53 2190 |   -0.03 1584 |  Campbell
1340  Orlando Lovejoy           =  +0.50      299  |   -0.01 1676 |   +0.51 1061 |   -1.41 1693 |  Green Bay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Luke Winkel               =  +0.50      295  |   +0.37 1290 |   +0.13 1482 |   -2.33 1798 |  North Dakota
1342  Josiah Moore              =  +0.50      303  |   -0.27 1979 |   +0.77  809 |   +3.14 1297 |  Tulane
1343  Noah Feddersen            =  +0.50      291  |   -0.64 2290 |   +1.13  558 |   +3.47 1271 |  Colorado
1344  Amael L'Etang             =  +0.50      310  |   -0.16 1858 |   +0.66  917 |   +4.63 1159 |  Dayton
1345  Emmanuel Innocenti        =  +0.50      195  |   +0.50 1153 |   -0.01 1650 |   +7.71  883 |  Arizona St.
1346  Trey Harris III           =  +0.49      185  |   +0.36 1305 |   +0.14 1468 |   -0.88 1650 |  Tarleton St.
1347  Rytis Petraitis           =  +0.49      154  |   -0.10 1795 |   +0.60  969 |   +6.43  994 |  New Mexico
1348  Leo Ricketts              =  +0.49      301  |   -0.28 1986 |   +0.77  814 |   -8.50 2373 |  Loyola Maryland
1349  Xander Pintelon           =  +0.49      200  |   -0.25 1952 |   +0.74  847 |   +9.63  729 |  Wake Forest
1350  Tom House                 =  +0.48      325  |   +1.23  603 |   -0.75 2412 |   +7.43  905 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Jaden Tengan              =  +0.48      322  |   +2.02  239 |   -1.54 2961 |   -5.78 2125 |  Long Beach St.
1352  Deywilk Tavarez           =  +0.48      138  |   +1.09  687 |   -0.61 2276 |   -4.35 1988 |  Hofstra
1353  Jayden Williams           =  +0.48      111  |   +0.17 1509 |   +0.31 1275 |  -15.17 2847 |  Jackson St.
1354  Josh Goodwin              =  +0.48      116  |   +0.14 1533 |   +0.33 1255 |   +1.08 1479 |  Northeastern
1355  Carter Bjerke             =  +0.48      364  |   +0.76  942 |   -0.28 1931 |   +4.93 1132 |  St. Thomas (MN)
1356  Jayden Johnson            =  +0.47      100  |   +1.21  617 |   -0.74 2405 |   +1.68 1426 |  Bowling Green
1357  JT Pettigrew              =  +0.47      281  |   +0.70  981 |   -0.22 1867 |   +4.24 1201 |  Valparaiso
1358  Chandler Watts            =  +0.47      158  |   +0.43 1231 |   +0.04 1598 |   -4.73 2021 |  Southern Miss.
1359  Tyler King                =  +0.47      199  |   -1.50 2913 |   +1.97  147 |   +0.63 1530 |  SIUE
1360  Karl Poom                 =  +0.47      166  |   +1.00  749 |   -0.53 2199 |   -4.60 2013 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Kevon Vanderhorst         =  +0.47      448  |   -0.66 2306 |   +1.12  569 |   -0.63 1635 |  Iona
1362  Jabri Fitzpatrick         =  +0.47      282  |   +0.13 1544 |   +0.34 1253 |   +2.12 1381 |  Eastern Mich.
1363  Kareem Thomas             =  +0.47      121  |   -1.56 2942 |   +2.03  132 |  +13.48  456 |  Seton Hall
1364  James Brown               =  +0.46      365  |   -0.08 1760 |   +0.54 1020 |   +1.33 1452 |  Howard
1365  Darius Ratliff            =  +0.46      252  |   -0.24 1942 |   +0.70  877 |  +15.59  350 |  Southern California
1366  Luke Isaak                =  +0.46      109  |   -0.05 1720 |   +0.51 1058 |   +6.19 1019 |  UC Irvine
1367  Izan Almansa              =  +0.46      238  |   -0.80 2433 |   +1.26  471 |   +3.88 1236 |  Gonzaga
1368  Papa Amadou Kante         =  +0.46      211  |   +0.80  908 |   -0.34 1993 |   -2.04 1765 |  Little Rock
1369  Blake Forrest             =  +0.46      268  |   -0.07 1750 |   +0.53 1038 |   -1.57 1714 |  Colgate
1370  Anquan Boldin Jr.         =  +0.46      225  |   +0.52 1137 |   -0.06 1692 |   -7.10 2235 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Ne'quan Brown             =  +0.46      254  |   +1.45  479 |   -0.99 2611 |   -1.02 1663 |  Green Bay
1372  Josiah Shackelford        =  +0.45      319  |   +1.56  418 |   -1.10 2693 |   +1.48 1441 |  Bowling Green
1373  Kanaan Carlyle            =  +0.45      405  |   +0.69  993 |   -0.24 1887 |   -1.55 1711 |  Fla. Atlantic
1374  Landon Clark              =  +0.45      274  |   +0.53 1124 |   -0.08 1722 |   +0.67 1525 |  Princeton
1375  Tiefing Diawara           =  +0.45      142  |   +1.76  331 |   -1.31 2838 |   +6.54  979 |  South Fla.
1376  TJ Power                  =  +0.45      401  |   +0.43 1230 |   +0.01 1628 |   +2.41 1359 |  Penn
1377  Nyk Lewis                 =  +0.45      343  |   +1.12  671 |   -0.67 2336 |   +7.52  898 |  VCU
1378  Xavier Amos               =  +0.45      159  |   -0.28 1985 |   +0.73  860 |   +6.29 1011 |  Loyola Chicago
1379  Jeff Nwankwo              =  +0.44      315  |   -0.22 1926 |   +0.67  909 |   -3.41 1891 |  Youngstown St.
1380  Quintero Barnett          =  +0.44      342  |   -0.14 1833 |   +0.58  984 |   -1.09 1671 |  Middle Tenn.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Jaiun Simon               =  +0.44      129  |   -0.21 1907 |   +0.65  931 |   +7.83  874 |  Dayton
1382  Nino Carter-Smith         =  +0.44      156  |   +0.17 1507 |   +0.27 1329 |   +1.57 1434 |  NIU
1383  Danny Carbuccia           =  +0.44      319  |   -1.14 2698 |   +1.58  307 |   +2.70 1330 |  Massachusetts
1384  Je'Shawn Stevenson        =  +0.44      406  |   +0.46 1192 |   -0.02 1671 |   +1.84 1410 |  North Texas
1385  Abdullah Ahmed            =  +0.43      197  |   -1.48 2899 |   +1.91  166 |   +0.98 1492 |  Massachusetts
1386  Nick Petronio             =  +0.43      354  |   +0.76  939 |   -0.32 1978 |   +2.13 1379 |  Delaware
1387  Romari Robinson           =  +0.43      123  |   +0.32 1341 |   +0.12 1499 |   -3.57 1913 |  Sacramento St.
1388  Jamier Jones              =  +0.43      279  |   +0.41 1246 |   +0.02 1618 |   +4.08 1217 |  Missouri
1389  Dorian Finister           =  +0.43      241  |   -0.56 2226 |   +0.99  655 |   +5.79 1056 |  Charlotte
1390  Ognjen Stankovic          =  +0.43      307  |   +0.06 1603 |   +0.36 1218 |   -2.74 1834 |  Manhattan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Armandas Bancevicius      =  +0.42      142  |   +0.25 1418 |   +0.17 1435 |   +2.27 1369 |  UT Martin
1392  James Morrow              =  +0.42      213  |   -0.01 1680 |   +0.44 1150 |  -11.10 2587 |  Jacksonville
1393  Owen Larson               =  +0.42      379  |   -0.09 1778 |   +0.51 1069 |   +1.21 1462 |  Drake
1394  Uzziah Buntyn             =  +0.41      231  |   +0.28 1393 |   +0.13 1475 |   +2.11 1383 |  NIU
1395  Harrison Beauchamp        =  +0.41      100  |   +0.64 1027 |   -0.23 1881 |   -5.49 2093 |  Central Ark.
1396  Tim Franks                =  +0.41      303  |   +0.31 1362 |   +0.11 1511 |   +3.94 1227 |  St. Thomas (MN)
1397  Will Occomy               =  +0.41       99  |   -1.18 2724 |   +1.59  304 |   -3.43 1894 |  Robert Morris
1398  Evan Stinson              =  +0.41      194  |   -0.90 2507 |   +1.31  449 |   +4.56 1172 |  Stanford
1399  Dwayne Aristode           =  +0.41      210  |   +1.16  649 |   -0.75 2415 |   +5.69 1067 |  Oregon
1400  Jaylen Fenner             =  +0.41      392  |   -0.66 2307 |   +1.06  601 |   +3.16 1296 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Spencer Ahrens            =  +0.41      375  |   +1.43  488 |   -1.02 2640 |   +7.44  904 |  Boise St.
1402  Boogie Fland              =  +0.40      122  |   +0.06 1604 |   +0.34 1248 |   +3.90 1232 |  Florida
1403  Mari Jordan               =  +0.40      270  |   -0.55 2220 |   +0.96  682 |   -9.95 2501 |  Bethune-Cookman
1404  Dontae Russo-Nance        =  +0.40      213  |   -0.67 2328 |   +1.07  598 |   +8.71  803 |  Pepperdine
1405  Federico Grani            =  +0.40      125  |   +0.04 1623 |   +0.36 1225 |   +9.30  757 |  New Mexico
1406  Terrance Ford Jr.         =  +0.40      109  |   -1.16 2714 |   +1.56  318 |   -0.06 1585 |  UNLV
1407  Cobi Campbell             =  +0.40      127  |   +1.58  401 |   -1.19 2754 |   +6.04 1032 |  Liberty
1408  Dallas Gardner            =  +0.40      460  |   +0.40 1255 |   -0.01 1649 |   -1.96 1751 |  Ga. Southern
1409  Jaylen Harrell            =  +0.40      338  |   +1.40  503 |   -1.00 2624 |   -3.74 1937 |  Washington St.
1410  Ryan Agarwal              =  +0.40      270  |   -0.16 1859 |   +0.56 1006 |   +4.32 1194 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Ethan Lin                 =  +0.40      202  |   +1.17  646 |   -0.77 2434 |   +2.77 1324 |  Penn
1412  Tyran Mason               =  +0.39      359  |   +0.11 1561 |   +0.29 1314 |   +2.94 1310 |  ETSU
1413  Dayton Forsythe           =  +0.39      158  |   +0.50 1154 |   -0.11 1747 |   +9.90  706 |  Oklahoma
1414  Jevon Porter              =  +0.39      368  |   +0.77  927 |   -0.38 2038 |   +0.89 1504 |  LMU (CA)
1415  Paulius Narvilas          =  +0.39      275  |   +0.75  944 |   -0.36 2018 |   -0.43 1624 |  VMI
1416  Isaiah Malone             =  +0.39      161  |   +0.73  958 |   -0.34 1995 |   +3.09 1301 |  UCF
1417  Chad Cook                 =  +0.38      153  |   -1.34 2820 |   +1.73  224 |   +4.18 1208 |  Richmond
1418  Damarien Yates            =  +0.38      150  |   -0.64 2302 |   +1.03  627 |   -5.28 2071 |  North Ala.
1419  Martin Giant              =  +0.38      148  |   +0.91  824 |   -0.53 2196 |   -5.06 2054 |  UNC Greensboro
1420  Youssouf Singare          =  +0.38      219  |   -1.52 2918 |   +1.89  174 |  -14.60 2817 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Kyle Evans                =  +0.38      159  |   -0.45 2128 |   +0.83  770 |   +9.01  783 |  NC State
1422  Joshua Skinner            =  +0.37      205  |   -1.55 2936 |   +1.93  161 |   -8.60 2383 |  LIU
1423  Tristan Thompson          =  +0.37      319  |   -0.78 2411 |   +1.15  545 |   -2.12 1769 |  Coastal Carolina
1424  Ashton Reynolds           =  +0.36      193  |   -0.33 2041 |   +0.69  881 |   -7.88 2321 |  Central Conn. St.
1425  Marvin Christie III       =  +0.35      121  |   +0.27 1402 |   +0.09 1531 |   -1.46 1698 |  Jacksonville St.
1426  Jackson Williams          =  +0.35      140  |   -0.09 1780 |   +0.45 1135 |  +10.81  627 |  Duquesne
1427  Victory Onuetu            =  +0.35      114  |   -1.29 2787 |   +1.64  277 |   +5.41 1094 |  Wisconsin
1428  Jaylen Alexander          =  +0.35      263  |   -1.09 2654 |   +1.44  378 |   +0.56 1539 |  Kansas St.
1429  Rahmir Barno              =  +0.35      171  |   +1.24  596 |   -0.89 2547 |   -1.99 1755 |  UC San Diego
1430  Jazz Gardner              =  +0.34      149  |   -0.70 2351 |   +1.04  615 |   +7.01  945 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Dillon Tingler            =  +0.34      201  |   -0.66 2320 |   +1.01  641 |   -1.40 1692 |  Drexel
1432  Angelo Brizzi             =  +0.34      146  |   +0.68  996 |   -0.34 1996 |   +6.36 1004 |  North Carolina
1433  Paul Jones III            =  +0.34      250  |   -0.20 1900 |   +0.54 1036 |   +5.05 1120 |  James Madison
1434  Novak Manojlovic          =  +0.34      134  |   -0.54 2211 |   +0.88  725 |   -3.58 1915 |  Manhattan
1435  Tony Williams             =  +0.34      294  |   +0.16 1511 |   +0.18 1430 |   +2.05 1388 |  Fairfield
1436  Keegan Harvey             =  +0.34      336  |   -0.86 2483 |   +1.20  512 |   -4.40 1995 |  Bryant
1437  Kordrick Turner           =  +0.33      230  |   -0.44 2122 |   +0.77  808 |   -2.57 1817 |  Northwestern St.
1438  Tahlan Pettway            =  +0.33      368  |   +1.12  666 |   -0.79 2451 |   +7.04  942 |  UNCW
1439  Jacob Meyer               =  +0.33      464  |   +0.07 1602 |   +0.26 1342 |   +0.99 1490 |  Georgia St.
1440  Tayshawn Comer            =  +0.33      267  |   -0.81 2442 |   +1.14  552 |   +2.59 1343 |  Washington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Rashund Washington Jr     =  +0.33      332  |   +0.36 1297 |   -0.03 1678 |   +6.50  988 |  UIC
1442  Mikehi Williams           =  +0.33      208  |   +0.65 1023 |   -0.32 1973 |   +2.42 1356 |  Cornell
1443  Max Majerle               =  +0.33      163  |   +1.32  554 |   -0.99 2618 |   -9.89 2494 |  Northern Ariz.
1444  Jules Isebaert            =  +0.32      108  |   -0.56 2228 |   +0.89  719 |   -3.70 1929 |  UNI
1445  Yaroslav Nikonov          =  +0.32      335  |   +0.70  976 |   -0.38 2037 |   -2.33 1799 |  Portland St.
1446  Matai Baptiste            =  +0.32      206  |   +1.18  634 |   -0.86 2525 |   +4.28 1196 |  Boston U.
1447  Elhadji Diallo            =  +0.32      156  |   -1.43 2864 |   +1.75  217 |   -0.64 1637 |  UMass Lowell
1448  Elijah Saunders           =  +0.32      164  |   +0.92  817 |   -0.60 2263 |   +3.87 1238 |  Providence
1449  Isaiah Williams           =  +0.32      156  |   +0.09 1577 |   +0.23 1381 |   +6.52  984 |  Wright St.
1450  Chuck Love III            =  +0.32      191  |   +0.04 1628 |   +0.28 1325 |   -5.19 2066 |  Austin Peay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Charles Johnston          =  +0.32      299  |   +1.07  702 |   -0.75 2417 |   +6.76  956 |  Furman
1452  Rickey Ballard            =  +0.31      391  |   +0.31 1353 |   +0.00 1635 |   -2.20 1782 |  Queens (NC)
1453  Eli Wilborn               =  +0.31      194  |   -1.37 2839 |   +1.68  250 |   -1.66 1719 |  Merrimack
1454  Kiyan Anthony             =  +0.31      248  |   -0.62 2278 |   +0.93  696 |  +12.28  524 |  Syracuse
1455  Isaac Davis               =  +0.30      236  |   +0.28 1391 |   +0.02 1614 |   -0.16 1596 |  Utah Valley
1456  Kylan Howze               =  +0.30      233  |   -0.18 1877 |   +0.48 1100 |   +5.59 1073 |  Old Dominion
1457  Bradey Henige             =  +0.30      289  |   +0.91  821 |   -0.61 2282 |   +0.06 1578 |  Fresno St.
1458  Jovan Jester Jr.          =  +0.30      280  |   +0.40 1254 |   -0.10 1744 |   +2.81 1320 |  UC Irvine
1459  Amir Taylor               =  +0.30      250  |   +0.19 1487 |   +0.11 1500 |   +3.67 1251 |  Kennesaw St.
1460  Jason Fontenet II         =  +0.30      299  |   +0.42 1237 |   -0.12 1772 |   +9.09  778 |  Rhode Island


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Troy Plumtree             =  +0.30      163  |   +2.06  223 |   -1.77 3049 |   -5.44 2088 |  Cal Poly
1462  Jayden Pretty             =  +0.30      111  |   +0.02 1646 |   +0.28 1324 |   +0.76 1516 |  South Carolina St.
1463  DeMarco Johnson           =  +0.29      106  |   +0.12 1550 |   +0.17 1440 |   +5.80 1055 |  Marshall
1464  Austin Williford          =  +0.29      248  |   -0.96 2551 |   +1.25  484 |   +9.37  748 |  Saint Joseph's
1465  Dominykas Pleta           =  +0.29      192  |   -0.29 2004 |   +0.59  982 |  +12.33  516 |  Iowa St.
1466  Josh Omojafo              =  +0.29      278  |   +1.07  700 |   -0.78 2443 |   +5.85 1051 |  South Fla.
1467  Antonio Dorn              =  +0.29      113  |   +0.23 1445 |   +0.05 1585 |   +9.06  780 |  Wake Forest
1468  Connor Dubsky             =  +0.29      264  |   +1.42  496 |   -1.13 2708 |   -5.29 2073 |  UNC Asheville
1469  Terry McMorris            =  +0.29      224  |   -0.75 2391 |   +1.04  617 |   +1.79 1414 |  San Diego
1470  Dennis Parker, Jr.        =  +0.29      124  |   +0.85  876 |   -0.56 2221 |   +7.85  871 |  Kansas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Bradley Floyd             =  +0.28      258  |   -0.72 2367 |   +1.01  640 |   -3.25 1876 |  Austin Peay
1472  Michael Walz              =  +0.28      232  |   +0.20 1470 |   +0.07 1558 |   +5.63 1070 |  Charlotte
1473  Brendan Coyle             =  +0.28      429  |   +0.23 1452 |   +0.05 1595 |   +3.69 1249 |  Siena
1474  Kaseem Watson             =  +0.27      330  |   +0.04 1630 |   +0.23 1378 |   +0.58 1538 |  East Carolina
1475  Aleksa Dimitrijevic       =  +0.27      113  |   +0.17 1508 |   +0.10 1513 |   +8.54  816 |  Tulsa
1476  Davian Williams           =  +0.27      226  |   +0.01 1656 |   +0.26 1349 |  -18.08 2975 |  Prairie View
1477  Mekai Johnson             =  +0.27      127  |   -0.56 2224 |   +0.83  768 |   +7.18  932 |  Saint Joseph's
1478  Iliam Fevry               =  +0.27      217  |   +0.93  807 |   -0.66 2331 |   +0.98 1494 |  South Dakota
1479  Travis Perry              =  +0.26      149  |   +0.37 1291 |   -0.11 1754 |   +7.04  941 |  Dayton
1480  Isaiah Wilks              =  +0.26      156  |   -0.58 2236 |   +0.84  755 |   -5.84 2132 |  Louisiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Benicio Leons             =  +0.26      213  |   -0.12 1810 |   +0.38 1200 |   -6.56 2189 |  Stonehill
1482  Justin McBride            =  +0.26      110  |   +0.45 1204 |   -0.19 1836 |   +7.15  934 |  Kentucky
1483  Caleb Steger              =  +0.26      117  |   +0.60 1063 |   -0.35 2003 |  +11.28  597 |  Texas St.
1484  Eian Elmer                =  +0.26      221  |   -0.34 2046 |   +0.59  977 |   +4.52 1177 |  Wisconsin
1485  Matt Dann                 =  +0.26      138  |   -0.20 1905 |   +0.46 1125 |   -3.10 1869 |  Sam Houston
1486  Oskar Stumer              =  +0.26      339  |   +0.69  990 |   -0.43 2095 |   -3.68 1927 |  Denver
1487  Chace Holley              =  +0.25      200  |   -0.52 2196 |   +0.78  805 |   +2.42 1357 |  San Diego
1488  Josh Ahayere              =  +0.25      308  |   +0.58 1088 |   -0.33 1979 |   -2.19 1779 |  Colgate
1489  Eternity Eguagie          =  +0.25      242  |   +1.22  610 |   -0.97 2597 |   +3.56 1259 |  Rice
1490  Marcus Adams Jr.          =  +0.25      142  |   -1.22 2747 |   +1.47  363 |   +1.71 1420 |  Hawaii


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Alexander Leeth           =  +0.25      153  |   -0.28 1992 |   +0.53 1043 |   +1.18 1467 |  Rice
1492  Preston Turner            =  +0.25      139  |   -1.12 2676 |   +1.37  414 |   -1.49 1703 |  UTSA
1493  Hamad Mousa               =  +0.25      287  |   +0.92  812 |   -0.68 2346 |   -8.01 2333 |  Cal Poly
1494  Cameron Hiatt             =  +0.25      253  |   +0.78  919 |   -0.53 2194 |   -1.13 1674 |  Dartmouth
1495  Timoty van der Knaap      =  +0.24      219  |   -0.91 2518 |   +1.15  541 |   -2.80 1838 |  Bradley
1496  Makhi Leach               =  +0.23      332  |   +1.53  432 |   -1.30 2831 |   +1.20 1464 |  Bowling Green
1497  Bryce Quinet              =  +0.23      366  |   +0.76  936 |   -0.53 2186 |   +0.48 1551 |  Evansville
1498  Julius Halaifonua         =  +0.23      280  |   +0.67 1008 |   -0.44 2104 |  +11.14  608 |  Oklahoma St.
1499  Nathan Kirk               =  +0.23      214  |   +0.67 1010 |   -0.44 2103 |   -0.38 1618 |  Iona
1500  Christian Alston          =  +0.23      185  |   +1.22  615 |   -0.99 2612 |   +0.75 1518 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Jaxon Prunty              =  +0.23      159  |   -0.01 1675 |   +0.24 1375 |   -6.46 2182 |  Western Caro.
1502  Kyrone Alexander          =  +0.23      404  |   +0.01 1650 |   +0.22 1390 |   +3.72 1247 |  Boston U.
1503  Sean Cusano               =  +0.23      150  |   +0.93  806 |   -0.71 2371 |   +3.58 1255 |  Chattanooga
1504  Dusan Makitan             =  +0.22      332  |   +1.03  732 |   -0.80 2467 |   +3.96 1226 |  Ohio
1505  Ryan Hunt                 =  +0.22      136  |   +0.54 1111 |   -0.32 1971 |  +11.50  583 |  TCU
1506  Isaiah Abraham            =  +0.22      303  |   +0.07 1598 |   +0.15 1451 |   +1.94 1402 |  Kansas St.
1507  Pace Prosser              =  +0.22      537  |   +1.24  593 |   -1.02 2636 |   +3.47 1269 |  Siena
1508  Cameron Elwer             =  +0.22      256  |   +0.63 1041 |   -0.41 2070 |   +7.63  889 |  Furman
1509  Riley Massey              =  +0.22      386  |   +0.85  875 |   -0.63 2294 |   -4.71 2020 |  North Dakota St.
1510  Erich Harding             =  +0.22      181  |   -1.63 2970 |   +1.85  187 |   +2.69 1331 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Elijah Garner             =  +0.21      201  |   +0.77  922 |   -0.56 2226 |   -9.35 2449 |  Idaho St.
1512  Tylis Jordan              =  +0.21      392  |   +1.48  460 |   -1.27 2806 |   +4.25 1198 |  Georgia Tech
1513  Jackson Hicke             =  +0.21      369  |   -0.15 1842 |   +0.35 1227 |   +0.01 1580 |  Princeton
1514  Ponce James               =  +0.21      258  |   -1.38 2841 |   +1.59  303 |   +1.88 1407 |  N.C. A&T
1515  Gavin Ripp                =  +0.20      337  |   +0.07 1597 |   +0.13 1472 |   +3.76 1245 |  Pacific
1516  Ashley Sims, II           =  +0.20      322  |   -0.42 2112 |   +0.63  947 |   -9.96 2503 |  Southeastern La.
1517  Dean Shepherd             =  +0.20      149  |   -0.02 1691 |   +0.23 1385 |   +0.83 1509 |  Delaware St.
1518  Brady MacAdams            =  +0.20      108  |   -0.51 2184 |   +0.72  865 |   -1.54 1708 |  Marist
1519  Tiernan Stynes            =  +0.20      276  |   +1.38  514 |   -1.18 2743 |   +2.66 1333 |  Cal St. Fullerton
1520  Marvin McGhee IV          =  +0.20      177  |   +0.97  779 |   -0.77 2428 |  +10.06  688 |  UC Santa Barbara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Chudi Dioramma            =  +0.20      182  |   +0.10 1567 |   +0.10 1517 |   +3.74 1246 |  CSU Bakersfield
1522  Aidan Rice                =  +0.20      250  |   +0.41 1248 |   -0.21 1859 |   -1.82 1733 |  UC Riverside
1523  K.J. Windham              =  +0.20      292  |   +0.15 1527 |   +0.05 1590 |   +5.99 1037 |  James Madison
1524  Curtis Williams Jr.       =  +0.20      299  |   -0.44 2119 |   +0.63  942 |  +10.17  676 |  High Point
1525  Mason Jones               =  +0.20      284  |   -1.54 2928 |   +1.74  221 |   -5.97 2138 |  Ball St.
1526  Sebastian Mack            =  +0.20      302  |   +0.45 1206 |   -0.26 1902 |   -0.28 1610 |  UNLV
1527  Jasai Miles               =  +0.19      377  |   -0.25 1953 |   +0.44 1139 |   +0.52 1546 |  LMU (CA)
1528  Julian Greer              =  +0.19      113  |   -0.05 1716 |   +0.24 1359 |  -19.33 3011 |  Southern U.
1529  Darius Bivins             =  +0.19      331  |   +0.57 1093 |   -0.38 2032 |   +5.21 1108 |  Saint Mary's (CA)
1530  Tucker Anderson           =  +0.19      195  |   +0.29 1386 |   -0.09 1736 |   -3.25 1875 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Jelani Hamilton           =  +0.19      298  |   +1.18  633 |   -0.99 2617 |   -2.28 1796 |  Fla. Atlantic
1532  Ricky Liburd              =  +0.19      240  |   +0.31 1351 |   -0.12 1768 |   +5.57 1077 |  Michigan
1533  Zach Clemence             =  +0.19      234  |   +0.05 1618 |   +0.14 1462 |   +9.49  740 |  Texas A&M
1534  Josh Ward                 =  +0.19      344  |   +0.54 1109 |   -0.36 2012 |   +1.48 1442 |  Cal St. Fullerton
1535  Antoine Hurns             =  +0.19      168  |   -0.14 1836 |   +0.33 1260 |   +2.15 1376 |  N.C. A&T
1536  Martin Minarovjech        =  +0.19      103  |   -0.21 1912 |   +0.40 1182 |   +2.86 1316 |  Lamar University
1537  Dylan Bordon              =  +0.19      449  |   -0.81 2440 |   +0.99  651 |   +1.16 1469 |  San Francisco
1538  Matt Mayock               =  +0.18      309  |   +1.00  755 |   -0.81 2476 |   -0.14 1594 |  American
1539  Eric Parnell              =  +0.18      123  |   +0.67 1011 |   -0.49 2154 |   +3.37 1279 |  Georgia St.
1540  Evan Ashe                 =  +0.18      174  |   -0.06 1736 |   +0.24 1376 |   -1.15 1678 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  BRAXTON.STACKER           =  +0.18      113  |   +0.10 1572 |   +0.08 1549 |   -9.16 2428 |  UNC Greensboro
1542  Reid Ducharme             =  +0.17      397  |   +1.22  616 |   -1.04 2657 |   +3.42 1274 |  Siena
1543  Eren Banks                =  +0.17      179  |   +0.38 1284 |   -0.21 1850 |   +0.00 1583 |  App State
1544  Jhett Carter              =  +0.17      223  |   +0.61 1060 |   -0.44 2098 |   -1.86 1737 |  Wofford
1545  Jaden Alexander           =  +0.17      330  |   +0.46 1190 |   -0.30 1948 |   +2.64 1334 |  CSU Bakersfield
1546  Daniel Ogunyemi           =  +0.17      268  |   +0.39 1275 |   -0.22 1865 |   -5.15 2061 |  Yale
1547  Josiah Sanders            =  +0.17      329  |   +0.78  916 |   -0.62 2285 |   +3.88 1237 |  Colorado
1548  Frank Oguche              =  +0.17      216  |   +0.58 1083 |   -0.42 2078 |   +4.61 1163 |  Charlotte
1549  Tre Powell                =  +0.16      142  |   +0.98  770 |   -0.82 2480 |  -13.86 2769 |  Alabama St.
1550  David Torresani           =  +0.16      111  |   -1.37 2838 |   +1.54  330 |   +9.36  749 |  San Diego St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Issac Williamson          =  +0.16      204  |   -1.15 2706 |   +1.31  452 |   -1.17 1679 |  UNLV
1552  Louis OKeefe              =  +0.16      146  |   -0.82 2446 |   +0.98  666 |   +0.80 1513 |  Princeton
1553  Chike Ndefo               =  +0.16      123  |   -2.18 3141 |   +2.34   76 |   +5.53 1081 |  Towson
1554  Evan Haywood              =  +0.16      365  |   +0.87  857 |   -0.71 2373 |   +4.97 1128 |  Pepperdine
1555  Tanner Hayhurst           =  +0.16      252  |   -0.92 2525 |   +1.08  594 |   +4.13 1211 |  Western Mich.
1556  Lazar Djokovic            =  +0.16      323  |   -0.26 1965 |   +0.41 1165 |   +7.13  937 |  VCU
1557  Kayden Allen              =  +0.15      153  |   +0.53 1127 |   -0.38 2033 |   +1.95 1400 |  Georgia Tech
1558  Jayden Ndjigue            =  +0.15      132  |   -0.69 2343 |   +0.84  754 |   -1.25 1684 |  Massachusetts
1559  Cal Liston                =  +0.15      118  |   +0.35 1310 |   -0.20 1843 |   -0.19 1602 |  VMI
1560  Chandler Jackson          =  +0.15      318  |   +1.00  751 |   -0.85 2511 |  -11.96 2648 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Kaden Tate                =  +0.15      173  |   -1.59 2949 |   +1.73  223 |   -6.20 2164 |  North Dakota St.
1562  Justus McNair             =  +0.15      218  |   +0.34 1313 |   -0.20 1841 |   +2.08 1386 |  Valparaiso
1563  Brock McClure             =  +0.15      109  |   +0.87  848 |   -0.73 2392 |   +5.98 1039 |  Southern Ill.
1564  BB.WASHINGTON             =  +0.14      193  |   +0.03 1640 |   +0.12 1492 |   +2.93 1312 |  FGCU
1565  Belal Sohaib              =  +0.14      100  |   -1.07 2629 |   +1.21  506 |   -1.93 1745 |  SIUE
1566  Bryson Wilson             =  +0.14      133  |   -0.39 2085 |   +0.53 1047 |   -4.81 2028 |  Saint Peter's
1567  Ose Okojie                =  +0.14      178  |   -0.48 2154 |   +0.62  956 |   +1.73 1419 |  Howard
1568  Heri Bukinga              =  +0.14      126  |   -1.15 2710 |   +1.29  462 |   -7.98 2332 |  Omaha
1569  Andrew Hilman             =  +0.14      341  |   -0.02 1688 |   +0.15 1448 |   +0.61 1532 |  San Francisco
1570  Obinna Ekezie Jr.         =  +0.13      180  |   -0.17 1865 |   +0.31 1290 |   +4.77 1142 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Colton Watson             =  +0.13      108  |   -0.52 2193 |   +0.65  922 |   -2.59 1820 |  Lehigh
1572  Isaiah Watts              =  +0.13      260  |   -0.11 1802 |   +0.24 1368 |   -3.65 1924 |  UTSA
1573  Kaleb Popotte             =  +0.13      106  |   -0.72 2361 |   +0.85  753 |  -10.64 2551 |  Chicago St.
1574  Josh Irving               =  +0.13      177  |   -0.73 2369 |   +0.86  748 |  +13.78  433 |  Texas A&M
1575  Douglas Langford          =  +0.12      221  |   +0.18 1495 |   -0.06 1691 |   +5.71 1063 |  Columbia
1576  Tyler Lundblade           =  +0.12      226  |   -0.59 2247 |   +0.72  867 |   +8.15  842 |  Tennessee
1577  Roberts Blums             =  +0.12      157  |   +0.45 1207 |   -0.33 1981 |   +1.61 1430 |  Penn St.
1578  Izaiah Pasha              =  +0.12      241  |   -0.15 1847 |   +0.27 1337 |   +6.14 1021 |  Duquesne
1579  Luke Jack                 =  +0.11      164  |   -0.49 2168 |   +0.61  964 |   -6.20 2163 |  Lipscomb
1580  Isaiah Howard             =  +0.11      382  |   -0.00 1669 |   +0.12 1495 |   -4.11 1965 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Taj Glover                =  +0.11      124  |   +0.03 1637 |   +0.08 1539 |   -4.18 1975 |  Sacramento St.
1582  Sammie Yeanay             =  +0.11      252  |   -0.21 1914 |   +0.32 1269 |   +9.45  742 |  California
1583  Vice Zanki                =  +0.11      105  |   +0.17 1500 |   -0.06 1705 |   -2.72 1831 |  La Salle
1584  Elijah Parker             =  +0.11      198  |   +0.07 1596 |   +0.03 1603 |   -5.68 2117 |  Central Conn. St.
1585  Ruey Ruey                 =  +0.10      301  |   +0.46 1198 |   -0.35 2009 |   -1.94 1747 |  Niagara
1586  Zion Ibekwe               =  +0.10      104  |   +0.51 1141 |   -0.41 2073 |   -2.72 1830 |  Hampton
1587  Baboucarr Njie            =  +0.10      166  |   +0.11 1559 |   -0.01 1653 |   +1.11 1473 |  Temple
1588  Jarne Elouna Eyenga       =  +0.10      146  |   +1.34  541 |   -1.24 2786 |   -0.31 1613 |  Rice
1589  Ashton Simmons            =  +0.10      122  |   +0.77  928 |   -0.67 2333 |   +2.93 1311 |  SFA
1590  KC Ugwuakazi              =  +0.10      248  |   -1.09 2653 |   +1.19  516 |   -8.87 2408 |  Robert Morris


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  RJ.YOUNG                  =  +0.10      121  |   -0.69 2348 |   +0.79  790 |   -3.63 1921 |  Central Ark.
1592  Jack Payne                =  +0.09      313  |   -0.11 1797 |   +0.20 1410 |   -6.31 2171 |  Long Beach St.
1593  Justin Moore              =  +0.09      321  |   -0.11 1803 |   +0.20 1405 |   -6.77 2204 |  Hofstra
1594  Sean Jones                =  +0.09      409  |   +0.31 1346 |   -0.22 1872 |   -1.56 1712 |  Toledo
1595  Drae Vasser               =  +0.09      186  |   +0.45 1210 |   -0.36 2017 |   -2.80 1837 |  Eastern Ky.
1596  Ryan Burbach              =  +0.08      169  |   -0.28 1993 |   +0.36 1215 |   +1.56 1436 |  Cornell
1597  Jacoby Hill               =  +0.08      280  |   -0.43 2114 |   +0.51 1066 |   +4.59 1167 |  Kennesaw St.
1598  Ernest Shelton            =  +0.08      268  |   +0.94  803 |   -0.86 2521 |  +12.45  509 |  Boston College
1599  Aliou Maiga               =  +0.07      122  |   +0.27 1403 |   -0.19 1833 |   +7.48  902 |  Arkansas St.
1600  Rashawn Tibby             =  +0.07      105  |   -0.06 1726 |   +0.13 1480 |   -4.93 2042 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Ayden Johnson             =  +0.07      353  |   +0.29 1374 |   -0.22 1864 |   -3.54 1911 |  Merrimack
1602  Josiah Parker             =  +0.07      260  |   +0.92  816 |   -0.84 2502 |   +6.96  947 |  Georgetown
1603  William Whorton           =  +0.07      121  |   +0.45 1217 |   -0.37 2030 |   +0.67 1524 |  Memphis
1604  Lenny Anigbata            =  +0.07      291  |   +0.05 1615 |   +0.02 1620 |   +2.60 1339 |  Chattanooga
1605  James O'Donnell           =  +0.07      201  |   -0.42 2107 |   +0.49 1090 |   -2.98 1851 |  Portland
1606  Ramel Bethea              =  +0.07       99  |   -0.62 2275 |   +0.69  887 |   -7.72 2302 |  The Citadel
1607  Mikah Ballew              =  +0.07      271  |   +0.32 1337 |   -0.25 1901 |   -1.54 1709 |  CSUN
1608  Jackson Holcombe          =  +0.07      337  |   -0.66 2319 |   +0.73  854 |   +1.44 1446 |  Utah
1609  Abijah Franklin           =  +0.07      273  |   +0.74  947 |   -0.67 2342 |   +6.56  975 |  Furman
1610  Grant Best                =  +0.07      385  |   -0.13 1824 |   +0.20 1411 |   +1.98 1397 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Anthony Smith lll         =  +0.06      334  |   +2.58  103 |   -2.51 3190 |   -7.23 2251 |  Winthrop
1612  Melian Martinez           =  +0.06      137  |   -0.27 1973 |   +0.33 1263 |  -11.38 2609 |  Bethune-Cookman
1613  Bol Dengdit               =  +0.06      262  |   -0.28 1996 |   +0.35 1239 |   +3.20 1293 |  Hawaii
1614  Alonzo Dodd               =  +0.06      310  |   +0.86  863 |   -0.80 2458 |   -7.93 2325 |  East Texas A&M
1615  Edward Onyia              =  +0.06      191  |   -0.61 2266 |   +0.67  906 |   -4.34 1987 |  Marist
1616  Tylon Chatman             =  +0.06      242  |   -0.93 2529 |   +0.98  664 |   -5.09 2057 |  UNC Asheville
1617  Owen Mackay               =  +0.05      358  |   -0.06 1731 |   +0.11 1502 |   -6.60 2193 |  Utah Tech
1618  Abou Magassa              =  +0.05      168  |   +0.84  879 |   -0.78 2444 |   -6.19 2162 |  UNC Asheville
1619  Colt Langdon              =  +0.05      149  |   +0.28 1394 |   -0.23 1878 |   +3.24 1290 |  Marshall
1620  Bryce Ruglass Dortch      =  +0.05      152  |   -0.14 1839 |   +0.19 1420 |   +8.33  829 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  LJ Hackman                =  +0.05      236  |   +1.05  712 |   -1.01 2627 |   +0.46 1553 |  Western Ky.
1622  Blake Nettles             =  +0.05      164  |   +0.09 1579 |   -0.04 1685 |  -14.61 2818 |  Jackson St.
1623  Taye Moore                =  +0.04      205  |   -0.69 2347 |   +0.74  846 |   -7.61 2289 |  Western Ill.
1624  Dwayne Pierce             =  +0.04      351  |   +0.46 1189 |   -0.42 2085 |   -5.16 2064 |  Grambling
1625  Michelangelo Oberti       =  +0.04      286  |   +1.35  533 |   -1.31 2840 |   +2.98 1308 |  Boston U.
1626  Adrame Diongue            =  +0.03      143  |   -1.05 2620 |   +1.09  592 |   -5.35 2080 |  New Mexico St.
1627  Nes Emeneke               =  +0.03      173  |   -0.27 1975 |   +0.30 1299 |   +1.98 1396 |  UC Irvine
1628  Michael Madueme           =  +0.03      174  |   -1.47 2892 |   +1.50  345 |   +4.17 1210 |  Columbia
1629  Felipe Patino             =  +0.03      223  |   -0.72 2362 |   +0.74  838 |   -7.66 2298 |  Stonehill
1630  BJ Omot                   =  +0.03      176  |   -0.30 2010 |   +0.32 1270 |   -3.43 1895 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Madison Durr              =  +0.03      314  |   -0.54 2212 |   +0.57  996 |   -9.81 2488 |  Monmouth
1632  Courtland Muldrew         =  +0.03      114  |   -0.25 1962 |   +0.28 1318 |  +10.09  684 |  Georgia Tech
1633  Anthony Isaac Jr.         =  +0.02      237  |   -0.09 1782 |   +0.12 1493 |   -4.22 1981 |  Purdue Fort Wayne
1634  Wyatt DeGraaf             =  +0.02      107  |   +0.10 1568 |   -0.08 1719 |   -0.44 1625 |  Brown
1635  Dalton Scantlebury        =  +0.02      146  |   -0.07 1743 |   +0.09 1532 |   +2.17 1375 |  Penn
1636  RJ Nance                  =  +0.02      267  |   -0.85 2480 |   +0.87  733 |   -3.90 1945 |  Portland
1637  Connor Teasley            =  +0.02      108  |   -0.19 1891 |   +0.21 1397 |  -12.51 2679 |  Bethune-Cookman
1638  Jake West                 =  +0.02      372  |   +0.73  953 |   -0.71 2374 |   -3.66 1925 |  Northwestern
1639  Trap Johnson              =  +0.01      293  |   -0.61 2267 |   +0.62  950 |   -1.55 1710 |  VMI
1640  Zsombor Maronka           =  +0.01      119  |   +1.02  738 |   -1.01 2629 |  +11.00  616 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  Shaun Wysocki             =  +0.01      422  |   +0.83  883 |   -0.82 2481 |   -4.15 1972 |  Denver
1642  Derek Goodman             =  +0.01      333  |   +0.71  972 |   -0.70 2365 |   -7.82 2315 |  Mercer
1643  Ty'Reek Coleman           =  +0.01      183  |   +0.08 1591 |   -0.07 1707 |  +10.70  635 |  Iowa
1644  Parker Seithel            =  +0.01      171  |   +0.13 1546 |   -0.12 1764 |   -7.02 2228 |  Lindenwood
1645  Alon Michaeli             =  +0.01      146  |   -0.52 2194 |   +0.53 1041 |   +5.70 1064 |  Saint Louis
1646  Jeremy Lorenz             =  +0.01      358  |   +0.86  859 |   -0.86 2513 |   +3.48 1268 |  St. Thomas (MN)
1647  Liam McChesney            =  +0.01      242  |   +0.70  974 |   -0.69 2363 |   -3.47 1900 |  Manhattan
1648  Gasper Skorjanc           =  +0.01      247  |   -1.66 2985 |   +1.67  261 |   -8.88 2410 |  East Texas A&M
1649  Dragos Lungu              =  +0.00      351  |   +0.21 1464 |   -0.21 1856 |   -0.24 1604 |  Fresno St.
1650  Hamoudy Mashhour          =  -0.00      172  |   +0.52 1135 |   -0.52 2176 |  -13.98 2779 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Kevin Paul Jr.            =  -0.00      177  |   +0.63 1038 |   -0.64 2299 |   -5.04 2053 |  Alabama A&M
1652  DJ Sandi                  =  -0.01      134  |   -0.73 2376 |   +0.72  861 |   -1.49 1702 |  American
1653  Bowyn Beatty              =  -0.01      119  |   +0.42 1240 |   -0.43 2090 |   -3.74 1938 |  La Salle
1654  Alex Atkinson             =  -0.01      158  |   -1.72 3008 |   +1.71  235 |   +3.52 1263 |  Towson
1655  Ryan Zan                  =  -0.01      363  |   -0.32 2033 |   +0.31 1281 |   -2.43 1804 |  New Hampshire
1656  Evan Mahaffey             =  -0.01      271  |   -0.51 2180 |   +0.49 1087 |   +6.51  986 |  Akron
1657  Christian Green           =  -0.02      233  |   -0.56 2223 |   +0.55 1018 |   +0.32 1561 |  SFA
1658  Jaylen Jones              =  -0.02      206  |   +1.09  689 |   -1.10 2692 |   -9.94 2498 |  Bethune-Cookman
1659  Ethan Croley              =  -0.02      292  |   +0.90  831 |   -0.92 2558 |   -3.71 1932 |  Jacksonville St.
1660  Dallas Thomas             =  -0.02      250  |   -0.77 2406 |   +0.75  830 |   +0.53 1544 |  Clemson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Tomas Valentiny           =  -0.02      136  |   -0.57 2232 |   +0.55 1016 |   +7.37  912 |  Stony Brook
1662  Julian Bowie              =  -0.02      220  |   +0.83  882 |   -0.85 2509 |   +4.40 1184 |  Boise St.
1663  Cooper Noard              =  -0.02      331  |   +1.06  708 |   -1.08 2682 |   -1.90 1742 |  Samford
1664  RJ Greer                  =  -0.02      153  |   +0.76  932 |   -0.78 2447 |   -3.50 1905 |  UNC Greensboro
1665  Mason Lee                 =  -0.02      304  |   +0.33 1324 |   -0.36 2014 |   -1.46 1697 |  North Florida
1666  Aleix Sempere             =  -0.02      244  |   +0.25 1419 |   -0.27 1925 |   -8.88 2409 |  West Ga.
1667  Jaren Curtis              =  -0.03      123  |   +0.54 1115 |   -0.56 2227 |  -13.25 2733 |  Wagner
1668  Jean Lafleur              =  -0.03      110  |   -0.38 2075 |   +0.35 1238 |  -17.82 2966 |  ULM
1669  Jotham Nweke              =  -0.03      138  |   +0.05 1611 |   -0.08 1726 |   +4.24 1202 |  Old Dominion
1670  Tyrin Jones               =  -0.03      357  |   +0.94  801 |   -0.97 2596 |   -1.22 1682 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Jacob McFarland           =  -0.03      113  |   -0.11 1807 |   +0.08 1544 |   +2.14 1377 |  Pacific
1672  Filip Borovicanin         =  -0.03      348  |   -0.06 1738 |   +0.03 1609 |   +6.53  980 |  Xavier
1673  Brycen Blaine             =  -0.04      390  |   -0.79 2421 |   +0.75  829 |   -0.41 1622 |  East Carolina
1674  Tan Yildizoglu            =  -0.04      303  |   -0.59 2246 |   +0.55 1011 |   +3.30 1287 |  Siena
1675  Oliver Kullamäe           =  -0.04      184  |   +0.34 1321 |   -0.38 2035 |   +4.09 1216 |  San Jose St.
1676  Ogbe Uagboe               =  -0.04      192  |   -0.57 2235 |   +0.53 1037 |   -9.52 2465 |  Cleveland St.
1677  Beckett Currie            =  -0.04      368  |   +0.34 1315 |   -0.39 2042 |   -4.89 2037 |  Lafayette
1678  Keshawn Fisher            =  -0.04      388  |   +1.95  266 |   -1.99 3116 |   -8.74 2395 |  Winthrop
1679  Isaac Dye                 =  -0.04      298  |   +1.21  618 |   -1.26 2797 |   -2.27 1791 |  Abilene Christian
1680  Kyle Waltz                =  -0.04      207  |   +0.34 1320 |   -0.38 2041 |   +3.39 1277 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Justin Bolis              =  -0.05      277  |   +0.16 1516 |   -0.20 1844 |   -8.05 2339 |  Omaha
1682  A'lahn Sumler             =  -0.05      374  |   +0.28 1396 |   -0.32 1972 |  +10.06  687 |  Pittsburgh
1683  Ayuba Bryant Jr.          =  -0.05      331  |   -0.67 2323 |   +0.62  955 |   -4.55 2010 |  North Florida
1684  Felipe Minzer             =  -0.05      283  |   -1.23 2756 |   +1.18  522 |   -7.22 2250 |  Austin Peay
1685  Frederik Jellum           =  -0.05      104  |   +0.79  912 |   -0.84 2498 |   +4.67 1152 |  Duquesne
1686  Tristan Hankins           =  -0.05      365  |   +0.53 1131 |   -0.58 2239 |   -3.87 1943 |  UT Arlington
1687  Krisnan-Cole Ioane        =  -0.05      248  |   -0.61 2270 |   +0.56 1007 |  -11.11 2589 |  UIW
1688  Diego Garavaglia          =  -0.06      108  |   +0.87  855 |   -0.93 2564 |   +9.97  695 |  Rutgers
1689  Chance Trujillo           =  -0.06      309  |   -1.11 2673 |   +1.06  603 |   +2.46 1354 |  Hawaii
1690  Cole Crissman             =  -0.06      105  |   -0.63 2289 |   +0.57  991 |   -3.02 1859 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  Jordan Ellerbee           =  -0.06      225  |   -0.50 2172 |   +0.44 1143 |   +5.56 1078 |  Butler
1692  Mike Price                =  -0.06      317  |   +0.38 1287 |   -0.44 2100 |  -11.11 2588 |  Chicago St.
1693  Jayden Harrington         =  -0.06      155  |   -1.05 2610 |   +0.98  661 |   -2.84 1842 |  Colgate
1694  LaDricus Pittman          =  -0.06      338  |   +0.46 1195 |   -0.52 2180 |   -2.36 1801 |  Drexel
1695  Peyton White              =  -0.07      247  |   +0.24 1442 |   -0.30 1957 |   +6.48  990 |  Nevada
1696  Camden Heide              =  -0.07      292  |   +0.51 1140 |   -0.59 2246 |   +6.06 1030 |  South Carolina
1697  MJ Williams               =  -0.07      359  |   +1.29  570 |   -1.36 2860 |   -0.31 1612 |  Longwood
1698  Wei Lin                   =  -0.07      198  |   -0.27 1984 |   +0.20 1403 |   +5.07 1119 |  Oregon
1699  Trevor Roe                =  -0.08      409  |   -0.14 1835 |   +0.07 1565 |   -8.62 2385 |  Le Moyne
1700  Trevor Polite             =  -0.08      147  |   +1.76  327 |   -1.84 3069 |   -2.20 1781 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Mitchell Taylor           =  -0.08      254  |   -0.94 2540 |   +0.87  740 |   -6.15 2155 |  South Carolina St.
1702  Landon Williams           =  -0.08      243  |   +0.53 1128 |   -0.61 2278 |   -1.75 1729 |  Dartmouth
1703  Chris Uwayo Jr            =  -0.08      175  |   -0.82 2452 |   +0.74  844 |   -1.15 1677 |  UTRGV
1704  Linus Holmstrom           =  -0.09      281  |   +0.10 1565 |   -0.19 1832 |   -4.96 2044 |  Youngstown St.
1705  Sawyer Dotson             =  -0.09      192  |   -0.03 1700 |   -0.06 1697 |   -7.74 2304 |  Lipscomb
1706  JoJo Wallace              =  -0.09      219  |   +0.22 1457 |   -0.31 1963 |   -2.66 1824 |  Sacred Heart
1707  Arturo Dean               =  -0.09      336  |   +0.11 1555 |   -0.21 1849 |   +1.10 1476 |  UCF
1708  Kota Suttle Jr.           =  -0.10      125  |   -0.17 1862 |   +0.07 1554 |   -2.19 1780 |  UNLV
1709  KiJan Robinson            =  -0.10      158  |   -0.41 2098 |   +0.31 1280 |   -0.08 1588 |  Binghamton
1710  Howie Keene               =  -0.10      214  |   -0.26 1968 |   +0.16 1443 |   -2.08 1768 |  Montana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  David Thomas              =  -0.10      414  |   +0.76  937 |   -0.86 2515 |   +0.18 1568 |  Georgia St.
1712  Cam Thrower               =  -0.10      166  |   +0.03 1635 |   -0.13 1778 |   -4.43 1998 |  Elon
1713  Malik Abdullahi           =  -0.10      216  |   -0.37 2073 |   +0.27 1338 |   -0.61 1633 |  Princeton
1714  Jefferson McLamb          =  -0.10      218  |   -0.02 1683 |   -0.09 1729 |   -3.70 1931 |  Charleston So.
1715  Desmond Kent Jr.          =  -0.11      190  |   +0.20 1474 |   -0.30 1962 |   -5.97 2141 |  A&M-Corpus Christi
1716  Connor Sevilla            =  -0.11      232  |   -0.11 1805 |   -0.00 1643 |   +7.96  859 |  UC Davis
1717  Anthony Ruffolo           =  -0.11      384  |   +0.23 1450 |   -0.34 1999 |   -1.01 1662 |  Charleston So.
1718  Mantas Kocanas            =  -0.11      103  |   +0.05 1616 |   -0.16 1808 |   +5.00 1123 |  California
1719  DANIEL.JAMES              =  -0.11      180  |   -0.64 2300 |   +0.53 1048 |   -4.67 2016 |  Central Conn. St.
1720  CJ Geathers               =  -0.12      187  |   +1.82  309 |   -1.93 3101 |   +6.03 1033 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Jake Holmes               =  -0.12      178  |   +0.56 1104 |   -0.67 2341 |   -6.02 2146 |  UC San Diego
1722  Caleb McAbee              =  -0.12      115  |   -0.31 2023 |   +0.19 1421 |   -4.92 2039 |  Campbell
1723  Makuei Riek               =  -0.12      289  |   -0.62 2280 |   +0.50 1071 |   +0.88 1505 |  Evansville
1724  Jalen Lyn                 =  -0.12      256  |   +1.03  735 |   -1.15 2716 |   -4.30 1986 |  Little Rock
1725  Max Garcia-Plata          =  -0.12      138  |   -0.24 1950 |   +0.12 1485 |  -11.35 2605 |  UIW
1726  Malik Ferguson            =  -0.12      221  |   -0.58 2237 |   +0.46 1124 |  -18.13 2976 |  Southern U.
1727  Declan Wucherpfennig      =  -0.12      288  |   -1.45 2878 |   +1.33  442 |   +3.43 1272 |  Fairfield
1728  Kade Sebastian            =  -0.12      146  |   +0.36 1304 |   -0.48 2138 |   -3.01 1857 |  American
1729  Jeremiah Jenkins          =  -0.12      342  |   -0.19 1893 |   +0.07 1567 |   -1.68 1722 |  Brown
1730  Jase Butler               =  -0.12      445  |   +1.57  411 |   -1.69 3031 |   +0.98 1493 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Elijah Hulsewe            =  -0.13      101  |   +0.42 1244 |   -0.54 2202 |   +3.30 1286 |  UCF
1732  Zati Loubaki              =  -0.13      124  |   -0.73 2380 |   +0.61  963 |   +2.25 1371 |  Utah
1733  KK Robinson               =  -0.13      132  |   -0.22 1920 |   +0.09 1527 |   -7.28 2259 |  New Mexico St.
1734  Dellquan Warren           =  -0.13      300  |   +0.17 1499 |   -0.30 1958 |   +4.59 1166 |  McNeese
1735  Phat Phat Brooks          =  -0.13      321  |   +0.60 1064 |   -0.73 2398 |   -7.03 2230 |  Central Mich.
1736  Caleb Jones               =  -0.13      448  |   +1.64  375 |   -1.77 3050 |   -4.47 2002 |  Queens (NC)
1737  Samuel Mbingazo           =  -0.13      132  |   -0.06 1728 |   -0.07 1713 |  -12.76 2699 |  Jacksonville
1738  Quentin Duncan            =  -0.13      169  |   -0.49 2162 |   +0.36 1221 |   -8.52 2375 |  NJIT
1739  Ryan Kalambay             =  -0.13      160  |   -1.39 2844 |   +1.26  475 |   +4.98 1126 |  St. Bonaventure
1740  Youssouf Traore           =  -0.13      205  |   +1.04  717 |   -1.18 2742 |   +4.93 1131 |  UTEP


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Victor Yimga Moukouri     =  -0.14      154  |   +0.38 1280 |   -0.52 2175 |   -3.08 1864 |  Abilene Christian
1742  Cameron Jackson           =  -0.14      198  |   +0.46 1196 |   -0.60 2259 |   -5.67 2115 |  Radford
1743  Sayon Keita               =  -0.14      271  |   -0.12 1816 |   -0.01 1658 |   +1.69 1425 |  North Carolina
1744  Sheridan Sharp            =  -0.14      272  |   -0.66 2321 |   +0.52 1050 |  -10.14 2519 |  Nicholls
1745  Lucas Toukam              =  -0.14      310  |   +0.25 1420 |   -0.39 2046 |  -10.96 2582 |  Northern Ariz.
1746  Chad Moodie               =  -0.14      283  |   -0.28 1994 |   +0.14 1459 |   -0.84 1648 |  App State
1747  Amire Robinson            =  -0.14      105  |   -0.09 1768 |   -0.05 1690 |   -7.18 2243 |  Oral Roberts
1748  Sentinel Moore            =  -0.15      234  |   -0.49 2160 |   +0.34 1242 |   -3.76 1939 |  Campbell
1749  Trey Campbell             =  -0.15      412  |   -0.00 1662 |   -0.14 1789 |   +1.05 1483 |  Utah
1750  Chris Mubiru              =  -0.15      283  |   +1.18  638 |   -1.33 2848 |   +5.45 1092 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Andy Sigiscar             =  -0.15      201  |   -0.91 2514 |   +0.76  822 |   -0.20 1603 |  LMU (CA)
1752  Luke Susko                =  -0.15      205  |   -0.24 1943 |   +0.09 1529 |   +4.37 1188 |  Southern Ill.
1753  Justin Johnson            =  -0.15      293  |   -1.00 2585 |   +0.85  749 |  -10.52 2535 |  LIU
1754  Kenyon DeMuynck           =  -0.15      264  |   +0.29 1385 |   -0.44 2099 |  -10.28 2525 |  Idaho St.
1755  Lincoln Goodwin           =  -0.15      377  |   +1.64  373 |   -1.80 3059 |   +3.40 1276 |  Kansas City
1756  Jaden Johnson             =  -0.16      257  |   +1.35  536 |   -1.50 2937 |   -2.56 1816 |  La Salle
1757  Carlos Varela             =  -0.16      247  |   -1.15 2704 |   +0.99  653 |   -7.13 2238 |  UMBC
1758  Brandon Ivery             =  -0.16      113  |   -0.64 2293 |   +0.48 1104 |   -1.71 1727 |  N.C. A&T
1759  Luca Ace-Nasteski         =  -0.16      149  |   -0.94 2542 |   +0.78  796 |   -8.38 2360 |  Harvard
1760  Kaden Cooper              =  -0.16      212  |   -0.29 2005 |   +0.13 1476 |   +0.74 1519 |  East Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Sam Walters               =  -0.17      222  |   +0.47 1180 |   -0.64 2307 |   -4.97 2047 |  Troy
1762  Jovani Ruff               =  -0.17      155  |   -1.70 2997 |   +1.53  333 |   +4.86 1136 |  California
1763  Sasha Savkov              =  -0.17      329  |   -0.47 2150 |   +0.30 1292 |   +1.62 1429 |  UT Martin
1764  Luca Soroa Schaller       =  -0.17      418  |   -0.01 1677 |   -0.16 1798 |   -9.08 2421 |  Bucknell
1765  Keyshawn Mitchell         =  -0.17      336  |   -0.14 1834 |   -0.03 1675 |   -2.50 1809 |  Iona
1766  Erwann Bussing            =  -0.17      158  |   -0.52 2195 |   +0.35 1230 |   -5.35 2079 |  UAlbany
1767  Ethan Taylor              =  -0.17      144  |   +0.60 1066 |   -0.77 2437 |   +7.20  931 |  Michigan St.
1768  EJ Walker                 =  -0.17      210  |   +0.62 1049 |   -0.79 2452 |   +1.69 1424 |  Western Ky.
1769  Joshua Osayanrhion        =  -0.17      177  |   -0.23 1932 |   +0.05 1583 |   -4.40 1996 |  Queens (NC)
1770  Takai Simpkins            =  -0.18      383  |   +1.68  355 |   -1.86 3076 |   -7.44 2271 |  Lipscomb


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Khani Rooths              =  -0.18      260  |   -0.96 2558 |   +0.79  794 |   +7.56  894 |  Oklahoma
1772  Cade Kelderman            =  -0.18      420  |   +0.45 1218 |   -0.63 2292 |   -1.68 1721 |  South Dakota
1773  Chase Cormier             =  -0.18      251  |   -0.42 2108 |   +0.24 1364 |   -9.11 2424 |  The Citadel
1774  Daemon Ely                =  -0.18      142  |   -0.27 1976 |   +0.09 1528 |   -4.50 2005 |  North Dakota
1775  Bryson Wheatfall          =  -0.18      134  |   -0.73 2378 |   +0.55 1012 |   -5.65 2111 |  A&M-Corpus Christi
1776  Josh Hayes                =  -0.18      212  |   -1.32 2808 |   +1.14  550 |   -2.85 1843 |  Tarleton St.
1777  Amari McCottry            =  -0.18      337  |   -0.86 2484 |   +0.68  894 |   +6.87  950 |  Saint Louis
1778  Jacob Beccles             =  -0.18      239  |   -0.79 2419 |   +0.60  966 |   +2.68 1332 |  Cornell
1779  Ty Robinson               =  -0.18      280  |   +0.46 1200 |   -0.64 2305 |   -4.86 2034 |  Central Ark.
1780  Cam'Ron Fletcher          =  -0.18      272  |   -0.30 2019 |   +0.12 1489 |  +11.01  615 |  High Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Jordan Stiemke            =  -0.19      379  |   +0.47 1183 |   -0.66 2330 |   -4.11 1966 |  Jacksonville St.
1782  Noah Cleveland            =  -0.19      244  |   -1.26 2768 |   +1.07  600 |   -0.10 1591 |  Illinois St.
1783  Kelvin Amoako             =  -0.19      246  |   -0.11 1808 |   -0.08 1720 |   -5.72 2122 |  Youngstown St.
1784  Rodrigo Farias            =  -0.20      127  |   -0.24 1949 |   +0.05 1597 |   -6.92 2222 |  West Florida
1785  Amir Lindsey              =  -0.20      314  |   -0.11 1804 |   -0.09 1727 |   +6.11 1026 |  Fordham
1786  Dezdrick Lindsay          =  -0.20      175  |   +0.64 1029 |   -0.84 2495 |   -2.36 1802 |  Kansas St.
1787  Marcus Whitlock           =  -0.20      245  |   +0.73  955 |   -0.93 2565 |   -2.50 1810 |  Middle Tenn.
1788  Trashaun Combs-Pierce     =  -0.20      117  |   -0.79 2423 |   +0.59  972 |   -4.13 1969 |  Louisiana Tech
1789  Jameel Morris             =  -0.20      225  |   -0.47 2144 |   +0.26 1347 |  -12.43 2674 |  Bethune-Cookman
1790  Jaidyn Coon               =  -0.20      118  |   -0.18 1885 |   -0.02 1670 |  +10.79  629 |  Iowa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Quinn Costello            =  -0.20      283  |   +1.02  739 |   -1.22 2779 |   +4.69 1148 |  Michigan
1792  Jaeden Roberts            =  -0.21      227  |   +0.31 1357 |   -0.52 2173 |   -8.72 2394 |  Western Caro.
1793  Luka Skoric               =  -0.21      156  |   -0.99 2577 |   +0.78  803 |   +5.63 1069 |  San Diego St.
1794  Jay Tyler                 =  -0.21      225  |   -0.05 1725 |   -0.16 1796 |   +0.54 1543 |  Louisiana Tech
1795  Emondrek Erkins-Ford      =  -0.21      191  |   -0.14 1829 |   -0.08 1715 |   -0.09 1589 |  Western Ky.
1796  Stevie Elam               =  -0.21      269  |   +0.14 1536 |   -0.35 2008 |   +2.91 1315 |  Miami (OH)
1797  Ethan Potter              =  -0.21      359  |   +0.05 1620 |   -0.26 1912 |   -7.63 2293 |  Utah Tech
1798  Terron Garrett            =  -0.21      267  |   +0.24 1437 |   -0.45 2114 |   +3.64 1253 |  Valparaiso
1799  Alex Charlotin            =  -0.22      100  |   -0.50 2173 |   +0.29 1311 |   -1.99 1756 |  Marshall
1800  Nikola Janicic            =  -0.22      190  |   -0.96 2550 |   +0.74  842 |   +0.65 1529 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Almar Atlason             =  -0.22      278  |   +0.87  852 |   -1.09 2687 |   +3.81 1242 |  Miami (OH)
1802  Ousmane Ndour             =  -0.22      216  |   -0.37 2070 |   +0.15 1455 |   -0.16 1597 |  North Texas
1803  Quentin Heady             =  -0.22      132  |   +1.23  604 |   -1.45 2919 |   -9.87 2492 |  Bethune-Cookman
1804  Chace Watley              =  -0.23      349  |   +0.38 1285 |   -0.60 2271 |   -5.81 2129 |  Wofford
1805  Demetrius Lilley          =  -0.23      290  |   +0.15 1531 |   -0.37 2028 |   -0.52 1629 |  Binghamton
1806  Marcus McDonald           =  -0.23      188  |   -0.05 1723 |   -0.17 1817 |  -10.67 2553 |  LSU New Orleans
1807  Bailey Nunn               =  -0.23      238  |   -0.32 2032 |   +0.09 1523 |   +1.25 1459 |  Cal St. Fullerton
1808  Edwin Daniel              =  -0.23      119  |   -1.28 2782 |   +1.05  607 |   +1.33 1451 |  SFA
1809  Ryan Lafferty             =  -0.23      153  |   -0.48 2152 |   +0.25 1357 |   -3.55 1912 |  Idaho
1810  Tolu Samuels              =  -0.23      115  |   +0.20 1475 |   -0.43 2089 |   +2.03 1390 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Dace Pleasant             =  -0.23      225  |   -1.55 2935 |   +1.32  443 |   -9.05 2419 |  Omaha
1812  Ilja Kurucs               =  -0.23      116  |   +0.19 1482 |   -0.42 2080 |   -1.34 1688 |  Georgia Tech
1813  Ahmad Henderson II        =  -0.23      240  |   -1.64 2974 |   +1.41  393 |   +5.37 1096 |  UIC
1814  Markus Maxwell-Grimes     =  -0.23      117  |   +0.42 1238 |   -0.65 2322 |  -10.66 2552 |  Mercyhurst
1815  Aaron Rowe                =  -0.23       99  |   +0.27 1401 |   -0.50 2163 |   +1.67 1427 |  Missouri
1816  Lazerek Houston           =  -0.23      360  |   +0.98  768 |   -1.22 2777 |   -4.77 2023 |  Washington St.
1817  Myles Mayfield            =  -0.24      386  |   -0.26 1964 |   +0.02 1619 |   -7.55 2284 |  UNC Asheville
1818  Junjie Wang               =  -0.24      306  |   -0.97 2562 |   +0.73  853 |   -0.07 1587 |  Massachusetts
1819  Nehemiah Lawrence         =  -0.24      107  |   -0.86 2485 |   +0.62  954 |  -12.76 2698 |  Hampton
1820  Charlie Dimmock           =  -0.24      114  |   -0.13 1818 |   -0.11 1761 |   -6.96 2224 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  MJ Thomas                 =  -0.24      162  |   +0.16 1513 |   -0.40 2062 |   -2.56 1815 |  UNLV
1822  Fallou Diagne             =  -0.24      109  |   -0.05 1719 |   -0.19 1834 |   -6.52 2185 |  Southern Miss.
1823  Karter Knox               =  -0.25      346  |   -0.19 1890 |   -0.06 1694 |   +1.97 1399 |  Louisville
1824  Jaylen Washington         =  -0.25      274  |   -0.84 2467 |   +0.59  978 |   +3.66 1252 |  Western Mich.
1825  Cbo Newton                =  -0.25      118  |   -0.42 2106 |   +0.17 1439 |   -3.03 1861 |  Tennessee Tech
1826  Jack Graham               =  -0.25      298  |   -0.73 2371 |   +0.48 1105 |   -4.70 2019 |  Marist
1827  Colby Duggan              =  -0.26      255  |   -0.75 2394 |   +0.49 1082 |   +8.63  808 |  Boston College
1828  Marcus Overstreet         =  -0.26      101  |   -0.32 2031 |   +0.06 1574 |   -8.29 2353 |  Southern Miss.
1829  Jordan Pyke               =  -0.26      336  |   +0.46 1199 |   -0.72 2381 |   +6.67  962 |  Arkansas St.
1830  Spence Wewe               =  -0.26      138  |   -0.10 1785 |   -0.16 1804 |  -10.25 2522 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Alex Harper               =  -0.26      167  |   +0.31 1347 |   -0.57 2234 |   -2.46 1806 |  Charleston So.
1832  Jacobe Whitted            =  -0.26      201  |   +0.49 1160 |   -0.75 2416 |   -6.47 2183 |  North Ala.
1833  Peteris Pinnis            =  -0.26      154  |   +0.48 1177 |   -0.74 2403 |  +10.25  668 |  Oregon St.
1834  Pharrel Payne             =  -0.26      356  |   +0.26 1409 |   -0.52 2182 |   +2.78 1323 |  Maryland
1835  TJ Burch                  =  -0.26      249  |   -0.42 2110 |   +0.16 1447 |   +0.26 1564 |  Utah
1836  Maf Ndiaye                =  -0.26      101  |   -0.49 2164 |   +0.23 1382 |   -5.99 2144 |  North Ala.
1837  Mert Kocagozoglu          =  -0.27      134  |   +0.81  899 |   -1.08 2681 |   -7.98 2331 |  Bucknell
1838  Patrick Tivnan Jr.        =  -0.27      170  |   +0.05 1622 |   -0.31 1966 |   +1.97 1398 |  Dartmouth
1839  Gioacchino Panzini        =  -0.27      133  |   -0.66 2315 |   +0.39 1187 |   +0.90 1502 |  Cornell
1840  JaVaughn Hannah           =  -0.27      333  |   +0.64 1034 |   -0.91 2553 |   +3.43 1273 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Mohamed Sankhe            =  -0.27      151  |   -0.64 2295 |   +0.37 1210 |   -5.02 2052 |  Washington St.
1842  Boden Williams            =  -0.27      352  |   +0.44 1229 |   -0.71 2372 |   -5.68 2118 |  Oral Roberts
1843  Colin Hardrick            =  -0.27      232  |   +0.76  935 |   -1.03 2648 |   -1.03 1667 |  NIU
1844  Chase Martin              =  -0.27      237  |   -0.22 1928 |   -0.05 1688 |   -4.19 1978 |  Oral Roberts
1845  Samuel Nosakhare          =  -0.28      271  |   +0.09 1581 |   -0.36 2016 |  -12.81 2705 |  Gardner-Webb
1846  Deke Cooper Jr            =  -0.28      184  |   +0.24 1428 |   -0.52 2172 |   -1.94 1748 |  Army West Point
1847  Victor Valdes             =  -0.28      306  |   -0.14 1831 |   -0.14 1785 |   +0.08 1577 |  Georgia Tech
1848  Drew Fuquay               =  -0.28      180  |   -1.01 2589 |   +0.73  857 |   -4.69 2018 |  Coastal Carolina
1849  Owen Kelly                =  -0.28      344  |   -0.22 1923 |   -0.06 1699 |   -5.49 2094 |  Lafayette
1850  Hassan Washington         =  -0.28      198  |   -0.47 2151 |   +0.19 1415 |   -4.81 2026 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Jayshayne Woodard         =  -0.28      137  |   -0.00 1670 |   -0.28 1930 |   -2.45 1805 |  East Carolina
1852  Aleksander Pachucki       =  -0.28      432  |   +0.03 1632 |   -0.32 1970 |   -9.43 2459 |  Bucknell
1853  Jacob Zhu                 =  -0.28      189  |   +0.32 1339 |   -0.61 2274 |   -8.20 2348 |  Western Caro.
1854  Khalon Hudson             =  -0.28      136  |   -0.09 1774 |   -0.20 1839 |   -5.99 2142 |  Presbyterian
1855  Zack Davidson             =  -0.28      204  |   -0.22 1922 |   -0.06 1704 |   +2.19 1372 |  Hawaii
1856  Assane Diop               =  -0.29      387  |   +0.60 1067 |   -0.89 2544 |   +2.41 1360 |  Kansas City
1857  Peyton Smith              =  -0.29      234  |   -0.56 2230 |   +0.27 1328 |   -0.17 1599 |  Fairfield
1858  Jalen Langsy              =  -0.29      369  |   +0.51 1147 |   -0.80 2463 |   -3.61 1917 |  South Alabama
1859  Trey Beamer               =  -0.29      364  |   -0.30 2013 |   +0.01 1634 |   +0.66 1527 |  FIU
1860  AJ Abrams                 =  -0.29      247  |   -0.63 2285 |   +0.34 1250 |  -21.09 3063 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Mynor Strong              =  -0.29      417  |   -0.33 2038 |   +0.03 1604 |   -1.97 1752 |  Toledo
1862  Seven Spurlock            =  -0.30      154  |   +0.32 1334 |   -0.62 2290 |   +0.61 1533 |  Oregon
1863  Sash Gavalyugov           =  -0.30      229  |   +0.46 1193 |   -0.76 2424 |   +4.28 1197 |  Santa Clara
1864  Malik Messina-Moore       =  -0.30      332  |   +0.53 1119 |   -0.83 2489 |   +0.43 1557 |  Illinois St.
1865  Tyrone Riley IV           =  -0.30      102  |   +1.13  663 |   -1.43 2903 |  +12.93  485 |  Oregon
1866  Lucas Lueth               =  -0.30      329  |   +0.49 1161 |   -0.79 2454 |   +0.55 1541 |  Penn
1867  RChaun King               =  -0.30      206  |   +0.72  966 |   -1.02 2638 |  -19.59 3022 |  Southern U.
1868  Ilia Ermakov              =  -0.31      358  |   +0.26 1411 |   -0.56 2224 |   +6.52  983 |  St. Bonaventure
1869  Josiah Johnson            =  -0.31      226  |   -1.09 2649 |   +0.78  799 |   +1.06 1482 |  UC Irvine
1870  Timo George               =  -0.31      258  |   -0.21 1915 |   -0.10 1737 |   -6.08 2148 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Benjamin Thornbrue        =  -0.31      236  |   -0.38 2077 |   +0.07 1560 |   -4.75 2022 |  Bradley
1872  Josh Lowe                 =  -0.31      266  |   +0.55 1106 |   -0.86 2523 |   -7.35 2264 |  Eastern Ky.
1873  AJ Casey                  =  -0.31      127  |   -0.41 2099 |   +0.10 1516 |   +0.36 1560 |  Evansville
1874  Jake Davis                =  -0.31      154  |   -1.27 2773 |   +0.96  679 |   -8.78 2398 |  Cal Poly
1875  MJ Russell                =  -0.31      259  |   +0.11 1557 |   -0.42 2081 |   -0.38 1617 |  SFA
1876  Xavier Booker             =  -0.31      193  |   -0.14 1832 |   -0.17 1813 |   +9.28  761 |  UCLA
1877  Gavin Doty                =  -0.31      189  |   +0.24 1435 |   -0.55 2212 |  +12.21  532 |  Syracuse
1878  Osiris Grady              =  -0.32      229  |   -0.60 2263 |   +0.29 1312 |   -7.33 2262 |  Sacramento St.
1879  Alessandro Perotti        =  -0.32      208  |   -0.77 2407 |   +0.45 1130 |   -8.68 2391 |  USC Upstate
1880  Elijah Brooks             =  -0.32      224  |   -0.42 2104 |   +0.10 1518 |   -1.89 1740 |  FGCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Quinn Gibson              =  -0.32      233  |   +0.88  840 |   -1.20 2766 |   +0.65 1528 |  Cornell
1882  Fynn Schott               =  -0.32      138  |   +0.95  793 |   -1.27 2807 |   -2.27 1792 |  Utah
1883  Jasiah Jervis             =  -0.32      293  |   -0.83 2460 |   +0.51 1064 |   +8.31  830 |  Michigan St.
1884  Caleb Walker              =  -0.32      421  |   +0.59 1072 |   -0.92 2557 |   +1.17 1468 |  Air Force
1885  Dylan Benner              =  -0.32      192  |   -0.15 1850 |   -0.17 1812 |   -5.49 2092 |  Army West Point
1886  B.B. Knight               =  -0.32      115  |   -1.05 2617 |   +0.73  856 |   -3.45 1897 |  UTRGV
1887  Jackson Cooper            =  -0.32      317  |   -0.21 1913 |   -0.11 1760 |   -5.30 2076 |  Indiana St.
1888  Cole McCormick            =  -0.33      241  |   +1.01  743 |   -1.34 2852 |   -5.47 2090 |  Central Ark.
1889  Kwame Evans Jr.           =  -0.33      252  |   -0.59 2248 |   +0.26 1346 |   +2.09 1384 |  Villanova
1890  Marshal Destremau         =  -0.34      115  |   -0.69 2341 |   +0.35 1237 |  -11.50 2615 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Tyler Behrend             =  -0.34      172  |   +0.31 1350 |   -0.65 2316 |   +4.68 1150 |  Grand Canyon
1892  Greg Jones                =  -0.34      240  |   +0.36 1302 |   -0.70 2364 |   -2.74 1833 |  American
1893  Tey Barbour               =  -0.34      296  |   -0.07 1746 |   -0.27 1926 |   -7.89 2323 |  Harvard
1894  Treyvon Maddox            =  -0.35      150  |   -0.43 2116 |   +0.09 1530 |   +3.88 1235 |  UNCW
1895  Preston Vandermyde        =  -0.35      170  |   +0.38 1278 |   -0.73 2396 |  -10.55 2537 |  Utah Tech
1896  Gabe Cupps                =  -0.36      273  |   -0.21 1908 |   -0.15 1792 |   +4.66 1153 |  UIC
1897  Jackson Paveletzke        =  -0.36      340  |   +0.22 1459 |   -0.57 2233 |   +2.73 1328 |  Ohio
1898  Jah Hatchett              =  -0.36      302  |   -0.56 2222 |   +0.20 1402 |   +0.14 1573 |  Fairfield
1899  Jaden Winston             =  -0.36      201  |   -0.44 2120 |   +0.08 1541 |   +3.55 1260 |  Pacific
1900  Dominic Pangonis          =  -0.36      159  |   +0.35 1308 |   -0.71 2376 |   +6.17 1020 |  Wright St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  CJ Happy                  =  -0.36      122  |   -0.62 2273 |   +0.26 1350 |   -1.70 1724 |  Princeton
1902  Kareem Watson             =  -0.37      231  |   -0.39 2087 |   +0.02 1616 |  -14.88 2831 |  Wagner
1903  Bryce Cofield             =  -0.37      280  |   -0.94 2538 |   +0.58  990 |   +1.31 1454 |  CSU Bakersfield
1904  Daniel Rouzan             =  -0.37      138  |   +0.66 1018 |   -1.02 2641 |  -14.12 2786 |  Bethune-Cookman
1905  Aaron Clark               =  -0.37      315  |   +0.37 1296 |   -0.74 2402 |   -4.77 2024 |  Little Rock
1906  Victor Payne              =  -0.37      207  |   +0.09 1574 |   -0.46 2119 |   -6.83 2210 |  Central Conn. St.
1907  Tim Hall Jr.              =  -0.37      114  |   -0.91 2517 |   +0.54 1027 |   -9.41 2457 |  West Florida
1908  Treyson Anderson          =  -0.37      215  |   -0.23 1929 |   -0.15 1791 |   +4.21 1205 |  Butler
1909  Gavin Lowe                =  -0.37      360  |   +0.15 1519 |   -0.53 2189 |  -12.39 2669 |  Weber St.
1910  Sebastian Akins           =  -0.38      233  |   -0.62 2272 |   +0.24 1372 |   -4.47 2003 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Ben Tweedy                =  -0.38      259  |   -0.05 1724 |   -0.32 1975 |   -4.37 1990 |  Manhattan
1912  Filip Brankovic           =  -0.38      149  |   -0.81 2444 |   +0.44 1149 |   +8.62  810 |  High Point
1913  Yoda Oke                  =  -0.38      277  |   +1.02  736 |   -1.40 2883 |   -5.17 2065 |  Sam Houston
1914  Shareef Jackson           =  -0.38      293  |   -0.12 1813 |   -0.26 1911 |   -5.60 2108 |  Lafayette
1915  Jacob Hogarth             =  -0.38      164  |   -0.19 1898 |   -0.19 1830 |   +1.60 1433 |  James Madison
1916  Tate McCubbin             =  -0.38      233  |   +1.28  577 |   -1.66 3024 |   -6.09 2149 |  UNI
1917  Dennis Johnson III        =  -0.38      305  |   +0.77  924 |   -1.15 2724 |   -4.26 1984 |  Portland St.
1918  Collin O'Connor           =  -0.38      123  |   -0.20 1903 |   -0.18 1828 |   +1.70 1422 |  Stony Brook
1919  Ethan Simmon              =  -0.39      199  |   -1.72 3013 |   +1.34  431 |   +4.63 1160 |  Stony Brook
1920  Mayar Wol                 =  -0.39      126  |   -1.02 2597 |   +0.63  945 |   +5.87 1047 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Trey Miller               =  -0.39      228  |   -0.69 2346 |   +0.30 1294 |  -15.90 2884 |  Alabama St.
1922  Kole Grandison            =  -0.39      100  |   +0.19 1489 |   -0.58 2237 |  +10.67  639 |  Texas St.
1923  Jaylen Curry              =  -0.40      300  |   -0.35 2061 |   -0.04 1683 |   +7.34  918 |  Virginia Tech
1924  Christian Gibson          =  -0.40      351  |   +1.56  413 |   -1.96 3111 |   -7.42 2270 |  Utah Tech
1925  Connor Dow                =  -0.40      213  |   +0.44 1224 |   -0.84 2491 |   -5.51 2095 |  Oral Roberts
1926  Max Alexander             =  -0.40      299  |   +0.92  818 |   -1.32 2843 |   +4.36 1189 |  Houston Christian
1927  Zach Howell               =  -0.40      311  |   +0.60 1070 |   -1.00 2622 |   -0.40 1620 |  Bowling Green
1928  Mason Blazer              =  -0.41      207  |   +0.04 1629 |   -0.45 2107 |   +0.16 1571 |  FIU
1929  Liam Koelsch              =  -0.41      152  |   +0.45 1213 |   -0.85 2512 |   -4.52 2007 |  Northeastern
1930  Tyler Nelson              =  -0.41      283  |   +1.20  621 |   -1.61 2996 |   +5.60 1072 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  Vernon Collins Jr.        =  -0.41      133  |   -1.53 2923 |   +1.12  568 |   -9.59 2472 |  UNC Greensboro
1932  Eric Chatfield Jr         =  -0.41      190  |   +0.24 1440 |   -0.65 2312 |   -7.75 2305 |  Bryant
1933  Danny Delgardo III        =  -0.41      291  |   -0.49 2159 |   +0.08 1547 |   -1.11 1673 |  N.C. A&T
1934  Brock Felder              =  -0.41      120  |   +1.12  667 |   -1.53 2957 |  -11.57 2621 |  Weber St.
1935  Quinton Perkins II        =  -0.41      357  |   -0.10 1794 |   -0.31 1964 |   -8.07 2343 |  Mercer
1936  Levi Ball                 =  -0.41      209  |   -0.82 2448 |   +0.40 1175 |   +4.04 1221 |  Kennesaw St.
1937  Aiden Derkack             =  -0.41      364  |   -0.58 2238 |   +0.17 1442 |   +2.80 1321 |  Dayton
1938  Grant Stubblefield        =  -0.42      302  |   -0.76 2398 |   +0.34 1247 |   -8.22 2349 |  Omaha
1939  Deion Ware                =  -0.42      158  |   +0.07 1599 |   -0.48 2146 |   -8.36 2359 |  Louisiana
1940  Nikas Stuknys             =  -0.42      187  |   +0.36 1299 |   -0.78 2445 |   -1.70 1723 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  Luka Toews                =  -0.42      204  |   -0.80 2426 |   +0.38 1198 |   +4.45 1180 |  Furman
1942  Xavier McKinney           =  -0.42      175  |   +0.90  829 |   -1.32 2847 |  -10.10 2513 |  Cleveland St.
1943  Josh Harris               =  -0.42      344  |   +0.47 1188 |   -0.89 2543 |   -2.83 1841 |  Fla. Atlantic
1944  Chiante Tramble           =  -0.42      128  |   +0.73  954 |   -1.15 2725 |   -8.35 2358 |  Northern Colo.
1945  Abdoulaye Fall            =  -0.42      186  |   -1.39 2843 |   +0.96  678 |   -7.28 2258 |  UAlbany
1946  Ousseynou Sambe           =  -0.43      149  |   -0.60 2261 |   +0.18 1429 |   -2.54 1814 |  UT Martin
1947  Freddie Dilione V         =  -0.43      232  |   -2.03 3112 |   +1.61  292 |   +7.24  926 |  Georgia
1948  Trent Middleton Jr.       =  -0.43      189  |   -0.80 2428 |   +0.37 1207 |   -4.43 2000 |  Louisiana
1949  TJ Robinson               =  -0.43      260  |   +0.03 1639 |   -0.46 2115 |   -1.45 1696 |  Longwood
1950  Arterio Morris            =  -0.43      209  |   -0.55 2218 |   +0.12 1498 |   -0.97 1656 |  Tennessee St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  DJ Hubbard                =  -0.44      315  |   -1.10 2663 |   +0.67  913 |   -2.18 1778 |  Charleston So.
1952  Amaree Abram              =  -0.44      336  |   -1.11 2674 |   +0.68  895 |   -3.09 1865 |  Drexel
1953  McCaden Adams             =  -0.44      336  |   +0.31 1343 |   -0.75 2413 |   -6.92 2221 |  Long Beach St.
1954  Alex Dupre                =  -0.44      154  |   +0.04 1631 |   -0.48 2133 |   -2.71 1829 |  Utah Tech
1955  Clen David Jacob Moore    =  -0.44      197  |   +0.77  923 |   -1.21 2770 |   -4.98 2049 |  Merrimack
1956  Eric Acker                =  -0.44      405  |   -0.40 2096 |   -0.04 1680 |   -4.94 2043 |  Northern Ky.
1957  Lucas Hobin               =  -0.44      368  |   +1.00  754 |   -1.44 2912 |   +1.10 1475 |  Air Force
1958  Simeon Wilcher            =  -0.45      177  |   -0.40 2093 |   -0.05 1689 |   +6.35 1005 |  Seton Hall
1959  Bennett Basich            =  -0.45      195  |   -0.63 2288 |   +0.19 1423 |   -1.52 1706 |  NIU
1960  Josh Townley-Thomas       =  -0.45      206  |   -0.00 1668 |   -0.45 2108 |   -2.58 1819 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  Trey Patterson            =  -0.45      237  |   -0.05 1715 |   -0.40 2063 |   -6.91 2219 |  Saint Peter's
1962  Kedrick Curtis            =  -0.45      359  |   +0.99  765 |   -1.44 2907 |   -4.81 2027 |  Sacred Heart
1963  Brannon Martinsen         =  -0.45      126  |   -1.39 2846 |   +0.94  692 |   +0.59 1537 |  San Diego
1964  Eyal Harel                =  -0.45      104  |   +0.02 1649 |   -0.47 2129 |  -13.18 2730 |  Idaho St.
1965  Trent Sisley              =  -0.45      106  |   +0.19 1485 |   -0.64 2310 |  +10.20  673 |  Indiana
1966  Akir Souare               =  -0.46      145  |   -0.52 2188 |   +0.06 1579 |   +6.41  998 |  Pittsburgh
1967  Ali Diouf                 =  -0.46      112  |   +0.37 1295 |   -0.82 2483 |  -10.74 2562 |  Quinnipiac
1968  Ethan Kizer               =  -0.46      110  |   -0.09 1776 |   -0.37 2024 |   -1.91 1743 |  South Dakota
1969  Baye Fall                 =  -0.46      140  |   -0.19 1892 |   -0.27 1923 |   -3.06 1863 |  Fresno St.
1970  Rickey Bradley            =  -0.46      310  |   -0.54 2204 |   +0.08 1551 |   -2.87 1844 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Jackson Kiss              =  -0.47      187  |   -0.90 2505 |   +0.43 1151 |   -2.32 1797 |  UNLV
1972  Angelo Ciaravino          =  -0.47      361  |   -0.08 1761 |   -0.39 2044 |   -3.10 1867 |  Northwestern
1973  Isaiah Langham            =  -0.47      200  |   +0.06 1609 |   -0.53 2187 |   -3.58 1914 |  Brown
1974  Timeo Pons                =  -0.47      270  |   +0.80  907 |   -1.27 2809 |   -4.04 1958 |  Abilene Christian
1975  Myles Blackley            =  -0.47      259  |   -0.59 2249 |   +0.12 1491 |   -4.82 2029 |  New Hampshire
1976  Cheick Sylla              =  -0.48      108  |   -0.35 2054 |   -0.13 1776 |   -3.34 1883 |  Massachusetts
1977  Osmar Garcia-Araujo       =  -0.48      132  |   -0.48 2155 |   +0.00 1638 |   -2.25 1789 |  Liberty
1978  Jaylin Craine             =  -0.48      127  |   -0.38 2078 |   -0.10 1739 |  -27.22 3160 |  Alcorn
1979  TJ Crumble                =  -0.48      164  |   -1.30 2793 |   +0.82  778 |   +0.81 1512 |  North Texas
1980  Dimitrije Pavlovic        =  -0.48      103  |   -0.46 2136 |   -0.02 1665 |   -7.42 2267 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Aaron Ekwere              =  -0.48      363  |   -0.79 2420 |   +0.31 1287 |   -9.78 2485 |  The Citadel
1982  Carson Johnson            =  -0.48      454  |   +0.00 1660 |   -0.48 2142 |   -4.80 2025 |  Denver
1983  KC Ibekwe                 =  -0.48      207  |   -1.43 2866 |   +0.95  688 |   -4.83 2031 |  Portland St.
1984  Aeneas Alexander          =  -0.48      259  |   -0.73 2379 |   +0.25 1354 |   +1.03 1486 |  North Texas
1985  Abdou Toure               =  -0.48      142  |   -0.02 1693 |   -0.46 2117 |   +8.62  809 |  Arkansas
1986  Ras Elijah Godbolt        =  -0.49      168  |   -0.98 2574 |   +0.50 1077 |  -11.28 2602 |  FDU
1987  JR Jacobs                 =  -0.49      332  |   -0.31 2021 |   -0.18 1825 |   -8.65 2388 |  FDU
1988  Bryson Cokley             =  -0.49      268  |   +0.57 1096 |   -1.06 2667 |   -5.53 2098 |  Elon
1989  Taj Walters               =  -0.49      209  |   +1.04  722 |   -1.53 2955 |   -6.45 2181 |  Little Rock
1990  Deng Garang               =  -0.49      143  |   +0.44 1225 |   -0.93 2566 |   -0.47 1626 |  Illinois St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Mikhail Dulkay            =  -0.49      203  |   -1.32 2805 |   +0.83  769 |   -7.15 2242 |  Louisiana
1992  Noah Pagotto              =  -0.49      380  |   -0.55 2216 |   +0.06 1582 |   -4.09 1962 |  Northern Ky.
1993  Will Davies               =  -0.50      419  |   +1.30  568 |   -1.80 3058 |   -1.56 1713 |  Vermont
1994  Turk Brown                =  -0.50      309  |   +0.76  929 |   -1.26 2800 |   -0.69 1640 |  FGCU
1995  Christian Henry           =  -0.50      261  |   -0.78 2408 |   +0.28 1321 |   -0.47 1627 |  Kent St.
1996  Jyi Dawkins               =  -0.50      140  |   -0.14 1838 |   -0.36 2013 |   -7.46 2273 |  Wofford
1997  Kenyata Carbon            =  -0.50      189  |   +0.15 1525 |   -0.65 2320 |   -3.50 1903 |  Morehead St.
1998  Peter Kramer              =  -0.50      125  |   +0.04 1627 |   -0.55 2207 |   -3.10 1868 |  Lehigh
1999  Logan Woods               =  -0.51      418  |   +0.62 1047 |   -1.13 2706 |   -4.19 1976 |  Niagara
2000  Noah Treadwell            =  -0.51      282  |   -0.84 2466 |   +0.33 1258 |   -7.95 2328 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Isak Homelius             =  -0.51      186  |   +0.66 1016 |   -1.17 2737 |  -10.13 2517 |  Eastern Wash.
2002  Anderson Diaz             =  -0.51      180  |   -0.37 2071 |   -0.14 1783 |   -1.80 1731 |  Alabama
2003  Tristan Burth             =  -0.51      266  |   -0.96 2552 |   +0.45 1133 |   -9.21 2434 |  New Haven
2004  Jarred Hall               =  -0.51      144  |   +0.47 1184 |   -0.98 2606 |   -3.23 1872 |  Middle Tenn.
2005  Emanuel Richards          =  -0.51      266  |   -1.00 2587 |   +0.49 1084 |   -0.16 1595 |  Eastern Mich.
2006  Nick Jefferson            =  -0.51      323  |   -0.09 1773 |   -0.42 2083 |   -6.98 2226 |  Hofstra
2007  Deng Deng                 =  -0.51      117  |   -0.76 2397 |   +0.24 1361 |   -5.45 2089 |  Utah Valley
2008  Will Feagles              =  -0.51      144  |   +0.28 1395 |   -0.79 2449 |   -3.09 1866 |  William & Mary
2009  Mikhail Pocknett          =  -0.51      252  |   +0.15 1521 |   -0.67 2334 |  -14.79 2827 |  Gardner-Webb
2010  Delang Muon               =  -0.51      251  |   -0.58 2239 |   +0.07 1563 |   +4.86 1137 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Tyler Wagner              =  -0.52      211  |   -0.36 2066 |   -0.15 1794 |   -5.65 2112 |  North Dakota
2012  Carmelo Adkins            =  -0.52      327  |   -0.23 1935 |   -0.29 1937 |   +0.73 1522 |  Rice
2013  Jared Taylor              =  -0.52      210  |   -1.96 3090 |   +1.44  381 |   -9.94 2499 |  Nicholls
2014  Jamar Livingston          =  -0.52      125  |   -1.50 2907 |   +0.97  669 |   -7.40 2266 |  Youngstown St.
2015  Deshaun Jackson Jr.       =  -0.52      321  |   -0.92 2526 |   +0.40 1178 |   -7.11 2236 |  South Carolina St.
2016  Shey Eberwein             =  -0.52      194  |   -0.14 1837 |   -0.38 2039 |   -7.50 2278 |  UTSA
2017  Todd Jones Jr.            =  -0.53      133  |   -0.15 1848 |   -0.37 2029 |   -5.74 2124 |  Louisiana
2018  Tai Turnage               =  -0.54      262  |   +0.31 1365 |   -0.84 2499 |   -9.29 2444 |  Quinnipiac
2019  Hassan Koureissi          =  -0.54      199  |   -1.55 2932 |   +1.01  633 |   +2.39 1362 |  Fordham
2020  Trevor Manhertz           =  -0.54      141  |   +0.61 1056 |   -1.15 2722 |  +10.07  686 |  Indiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Quincy Wadley             =  -0.54      124  |   +0.89  838 |   -1.43 2898 |   +5.12 1114 |  Oklahoma
2022  Dan Mukuna                =  -0.54      288  |   -0.29 1997 |   -0.25 1896 |   -5.56 2102 |  A&M-Corpus Christi
2023  Tyler Rolison             =  -0.54      420  |   +0.29 1375 |   -0.83 2488 |  -10.58 2542 |  Southeastern La.
2024  Clem Edomwonyin           =  -0.54      222  |   -0.87 2491 |   +0.33 1264 |   -4.14 1970 |  Drexel
2025  Seth Joba                 =  -0.55      222  |   +0.83  885 |   -1.37 2867 |   -3.92 1947 |  Idaho
2026  Austin Goode              =  -0.55      203  |   -0.54 2206 |   -0.01 1654 |  -10.76 2564 |  Cal Poly
2027  Makhai Valentine          =  -0.55      280  |   -0.63 2282 |   +0.08 1548 |   +8.44  822 |  George Mason
2028  Dayton Williams           =  -0.55      114  |   -0.02 1689 |   -0.53 2185 |   +0.92 1501 |  Loyola Chicago
2029  AJ Rodriguez              =  -0.55      167  |   -1.02 2595 |   +0.47 1110 |  -19.39 3016 |  Wagner
2030  Ryan Williams             =  -0.55      122  |   +0.25 1417 |   -0.80 2464 |   -8.69 2393 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  Bobby Crawford Jr         =  -0.55      218  |   +0.10 1563 |   -0.66 2324 |   -4.20 1979 |  UTRGV
2032  Julian Adigun             =  -0.55      106  |   -0.67 2326 |   +0.12 1490 |  -11.70 2633 |  Harvard
2033  Isaiah Carroll            =  -0.56      123  |   -1.17 2722 |   +0.62  957 |   -2.28 1795 |  Penn
2034  Isaiah Vick               =  -0.56      296  |   -1.14 2696 |   +0.58  986 |   -4.84 2032 |  Northwestern St.
2035  Fredy-Salam Sylla         =  -0.56      210  |   -0.68 2337 |   +0.12 1487 |   -8.33 2357 |  Southern Ind.
2036  Tyler McKinley            =  -0.57      146  |   -0.46 2140 |   -0.11 1748 |   +2.56 1345 |  Charlotte
2037  Sir Mohammed              =  -0.57      119  |   -0.64 2296 |   +0.07 1561 |   -2.70 1828 |  Penn
2038  Amari Jedkins             =  -0.57      120  |   -0.47 2143 |   -0.11 1752 |  -10.42 2530 |  Montana
2039  Matt Mbole                =  -0.58       99  |   -1.21 2741 |   +0.64  940 |   -2.01 1761 |  UAB
2040  Roi Behar                 =  -0.58      313  |   -0.50 2170 |   -0.08 1717 |   -6.64 2195 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Randall Pettus II         =  -0.58      311  |   -0.13 1821 |   -0.45 2109 |   -6.11 2151 |  Elon
2042  Dean Hogans               =  -0.58      138  |   -0.28 1995 |   -0.30 1951 |   -3.53 1908 |  American
2043  Cutter Sisk               =  -0.58      158  |   +0.58 1089 |   -1.16 2729 |   -7.57 2287 |  Wofford
2044  Mekhi Connor              =  -0.58      236  |   -1.28 2778 |   +0.69  883 |  -12.35 2666 |  UIW
2045  Pape N'Diaye              =  -0.59      127  |   -1.19 2734 |   +0.61  961 |   -5.06 2055 |  Kansas St.
2046  Donovan Oday              =  -0.59      307  |   +0.84  877 |   -1.43 2902 |   -5.28 2072 |  Troy
2047  EESHER.SINGH.SARAI        =  -0.59      175  |   +0.49 1165 |   -1.08 2680 |  -13.53 2743 |  Winthrop
2048  Karon Boyd                =  -0.59      374  |   -0.49 2161 |   -0.10 1743 |   -6.89 2217 |  Mercer
2049  Elijah Perkins            =  -0.59      188  |   -0.73 2375 |   +0.14 1461 |   -6.39 2175 |  Saint Peter's
2050  Nehemiah Reedus           =  -0.59      107  |   -1.00 2586 |   +0.41 1167 |   -9.70 2478 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Malek Gomma               =  -0.59      140  |   -0.34 2052 |   -0.25 1900 |   -1.42 1695 |  Utah
2052  Jason Singleton           =  -0.60      230  |   +0.10 1564 |   -0.70 2366 |   -8.24 2350 |  Harvard
2053  Rashawn Inglemon          =  -0.60      416  |   +1.03  734 |   -1.62 3006 |   -3.49 1902 |  Campbell
2054  Andrew Ball               =  -0.60      191  |   -0.11 1798 |   -0.49 2159 |   +0.55 1542 |  Richmond
2055  Japhet Moupadele          =  -0.60      197  |   -0.74 2381 |   +0.14 1465 |   -7.76 2307 |  Youngstown St.
2056  Ethan Griffin             =  -0.60      112  |   -0.89 2502 |   +0.29 1302 |  -23.96 3117 |  Alcorn
2057  Aidan Able                =  -0.60      345  |   -1.39 2845 |   +0.79  789 |   -8.85 2405 |  UMBC
2058  Azmar Abdullah            =  -0.60      332  |   -0.19 1897 |   -0.41 2069 |   +1.36 1450 |  Boston U.
2059  Carl Daughtery Jr.        =  -0.60      237  |   -0.38 2079 |   -0.22 1871 |   -1.48 1701 |  Kansas City
2060  Markus Pastorcic-Straun   =  -0.61      166  |   +0.07 1600 |   -0.67 2344 |   -3.67 1926 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Elliot Tulip              =  -0.61      116  |   -0.19 1894 |   -0.42 2077 |   -4.56 2011 |  Southern Miss.
2062  Adrian Shackleton         =  -0.61      207  |   -0.38 2080 |   -0.23 1877 |   -5.57 2104 |  Tarleton St.
2063  LoLo Rudolph              =  -0.61      131  |   -0.22 1918 |   -0.39 2052 |  -10.70 2557 |  Montana
2064  Amar Amkou                =  -0.61      229  |   -1.41 2854 |   +0.80  784 |   -1.03 1666 |  North Texas
2065  Isaac Taveras             =  -0.61      310  |   -1.77 3025 |   +1.16  536 |   -6.34 2173 |  Southern Miss.
2066  Juan Cranford, Jr.        =  -0.61      201  |   +0.44 1228 |   -1.05 2664 |   -3.54 1909 |  Bowling Green
2067  Jaylen Colon              =  -0.61      390  |   -0.45 2130 |   -0.16 1803 |   -1.27 1685 |  App State
2068  Latief Lorenzano-White    =  -0.61      329  |   -0.18 1882 |   -0.43 2093 |   -3.50 1904 |  Drexel
2069  DJ Dudley                 =  -0.61      249  |   -1.40 2850 |   +0.79  795 |   -8.04 2336 |  New Mexico St.
2070  Pedro Santos              =  -0.62      262  |   -0.15 1846 |   -0.47 2124 |   -9.36 2451 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Peyton Heiss              =  -0.62      237  |   -0.61 2264 |   -0.01 1662 |   -2.88 1845 |  IU Indy
2072  Christian Jones           =  -0.62      170  |   -1.09 2656 |   +0.47 1109 |   -7.52 2280 |  Long Beach St.
2073  Donovan Rakotonanahary    =  -0.63      223  |   -0.30 2017 |   -0.32 1974 |   -5.79 2128 |  Northern Ky.
2074  Tayeshaun Smith           =  -0.63      164  |   -0.96 2557 |   +0.33 1261 |  -10.63 2549 |  Western Caro.
2075  Tyler Mason               =  -0.63      299  |   -1.40 2848 |   +0.77  820 |  -14.84 2829 |  N.C. Central
2076  Colin Smith               =  -0.63      201  |   -0.82 2449 |   +0.18 1425 |   -5.97 2139 |  Northwestern
2077  Tate Laczkowski           =  -0.64      276  |   -1.01 2593 |   +0.38 1199 |   -6.10 2150 |  Army West Point
2078  Jahvin Carter             =  -0.64      344  |   -0.28 1991 |   -0.35 2011 |   -2.96 1850 |  Middle Tenn.
2079  Amani Lyles               =  -0.64      117  |   -0.99 2579 |   +0.35 1231 |   +6.86  951 |  Cincinnati
2080  Ethan Sage                =  -0.64      224  |   -0.16 1854 |   -0.49 2148 |   -1.10 1672 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Yanis Ndjonga             =  -0.64      321  |   -0.29 2001 |   -0.35 2007 |   -9.58 2470 |  Southeastern La.
2082  Jaxon Richardson          =  -0.64      162  |   -0.06 1733 |   -0.59 2249 |   -1.82 1732 |  Alabama
2083  Felipe Quinones           =  -0.65      385  |   +1.06  705 |   -1.72 3036 |   -3.34 1884 |  Fla. Atlantic
2084  Adam Oumiddoch            =  -0.65      114  |   +0.31 1360 |   -0.96 2589 |   +3.26 1289 |  Villanova
2085  Darnez Slater             =  -0.65      144  |   -1.23 2754 |   +0.58  989 |   -6.39 2176 |  Montana St.
2086  Louis Hutchinson          =  -0.65      203  |   -0.13 1819 |   -0.53 2184 |  -12.56 2683 |  West Ga.
2087  Levi Valdo                =  -0.65      177  |   +0.09 1585 |   -0.74 2407 |   -9.35 2448 |  UNI
2088  Kelvin Odih               =  -0.66      184  |   -0.66 2305 |   -0.00 1644 |   +1.61 1431 |  Fordham
2089  Sam Donald                =  -0.66      390  |   +0.55 1107 |   -1.21 2771 |   -6.70 2197 |  Bellarmine
2090  Jack Whitbourn            =  -0.66      231  |   +0.32 1342 |   -0.97 2601 |   +3.07 1302 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Deke Thompson             =  -0.66      335  |   -0.44 2117 |   -0.22 1873 |   -9.56 2468 |  Omaha
2092  Aiden Disu                =  -0.66      293  |   -0.86 2487 |   +0.21 1399 |   -0.82 1647 |  Iona
2093  KJ Martin Jr.             =  -0.66      235  |   -0.02 1690 |   -0.64 2306 |   +1.71 1421 |  San Jose St.
2094  Mathieu Grujicic          =  -0.66      306  |   -0.23 1937 |   -0.43 2092 |   -7.64 2294 |  Radford
2095  Krystian Lewis            =  -0.66      423  |   -0.12 1812 |   -0.55 2208 |   +0.78 1514 |  Tulane
2096  Hudson Franz              =  -0.67      367  |   -0.61 2268 |   -0.06 1698 |   -7.20 2245 |  Maine
2097  Ryder Bradley             =  -0.67      329  |   +0.49 1163 |   -1.16 2728 |  -15.33 2855 |  Oakland
2098  Kevin Gad                 =  -0.67      107  |   +0.57 1091 |   -1.24 2791 |   +0.44 1555 |  Saint Mary's (CA)
2099  Mason Watkins             =  -0.67      327  |   -1.13 2691 |   +0.46 1126 |   -7.11 2237 |  North Florida
2100  Kam Sanders               =  -0.67      416  |   +0.97  783 |   -1.64 3014 |   +0.38 1559 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  Jayden Williams           =  -0.68      193  |   -0.54 2210 |   -0.13 1779 |   -5.09 2059 |  Ga. Southern
2102  Zaxton King               =  -0.68      167  |   -1.55 2930 |   +0.87  739 |   -0.98 1657 |  Illinois St.
2103  Carter Evanson            =  -0.68      321  |   -0.07 1752 |   -0.60 2272 |   -4.02 1955 |  North Dakota
2104  Semetri (TT) Carr         =  -0.68      242  |   -0.08 1759 |   -0.60 2264 |   +5.51 1085 |  California
2105  Mathis Courbon            =  -0.68      128  |   -0.92 2527 |   +0.24 1363 |   +9.35  751 |  Murray St.
2106  JaVar Daniel              =  -0.68      110  |   -0.01 1681 |   -0.67 2337 |   -7.07 2232 |  Tarleton St.
2107  Alex Egbuonu              =  -0.68      105  |   -0.00 1667 |   -0.68 2351 |   +9.42  744 |  Marquette
2108  Will Lovings-Watts        =  -0.69      317  |   +0.65 1022 |   -1.34 2850 |  -11.32 2604 |  Chicago St.
2109  Caleb Smith               =  -0.69      109  |   -0.53 2199 |   -0.16 1799 |   -5.12 2060 |  CSUN
2110  Cameron Brown             =  -0.69      139  |   -0.16 1852 |   -0.53 2191 |   -8.46 2367 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Dylan Godfrey             =  -0.69      272  |   -0.00 1661 |   -0.69 2356 |   -2.59 1821 |  Binghamton
2112  Christian Nitu            =  -0.69      199  |   -0.65 2304 |   -0.04 1682 |   +1.78 1416 |  McNeese
2113  Jerry Guerrero            =  -0.69      137  |   +0.46 1191 |   -1.16 2727 |  -13.85 2767 |  Canisius
2114  Cauã Pacheco              =  -0.69      283  |   -0.35 2056 |   -0.35 2002 |   -5.16 2062 |  Troy
2115  Clayton Jewell            =  -0.69      101  |   -0.60 2254 |   -0.09 1733 |  -12.41 2672 |  Southeast Mo. St.
2116  Jaiden Martin             =  -0.69      208  |   +0.18 1491 |   -0.88 2537 |   -1.51 1705 |  Eastern Mich.
2117  Jeremiah Evans            =  -0.69      122  |   -1.08 2642 |   +0.39 1192 |  -10.10 2514 |  Louisiana
2118  Jordan Clark              =  -0.69      275  |   -1.29 2790 |   +0.59  973 |  -10.62 2547 |  Montana
2119  KJ Torbert                =  -0.70      100  |   +0.85  868 |   -1.55 2964 |   -5.62 2109 |  Bowling Green
2120  Ashton Walker             =  -0.70      373  |   -1.15 2708 |   +0.45 1128 |   -9.75 2482 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Etienne Strothers         =  -0.70      285  |   -1.03 2604 |   +0.34 1251 |   -6.59 2192 |  Hampton
2122  Noah Williams             =  -0.70      201  |   -1.56 2939 |   +0.86  747 |   -6.18 2159 |  Bradley
2123  Dom Aekins                =  -0.70      330  |   -0.30 2011 |   -0.41 2067 |   -6.89 2215 |  Youngstown St.
2124  Binael Basil              =  -0.70      174  |   -1.17 2721 |   +0.47 1112 |   -8.06 2341 |  A&M-Corpus Christi
2125  Alex Doyle                =  -0.70      236  |   +0.74  949 |   -1.44 2911 |  -13.70 2762 |  Stetson
2126  Kase Wynott               =  -0.70      308  |   +0.10 1569 |   -0.81 2468 |   -4.16 1973 |  Idaho
2127  Gabrielius Jokubauskas    =  -0.70      174  |   +0.44 1226 |   -1.14 2714 |   -7.81 2313 |  Northern Ky.
2128  Zyree Collins             =  -0.71      414  |   -0.95 2544 |   +0.24 1367 |   -5.79 2127 |  Austin Peay
2129  Mateen Rafiq              =  -0.71      245  |   -0.06 1727 |   -0.65 2318 |   -0.24 1605 |  Cornell
2130  Mier Panoam               =  -0.71      363  |   +0.68 1003 |   -1.39 2876 |   -5.35 2078 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  Filip Radaković           =  -0.72      142  |   -1.10 2658 |   +0.38 1194 |   -1.95 1750 |  Lamar University
2132  EJ Smith                  =  -0.72      157  |   +0.42 1236 |   -1.14 2713 |   -8.50 2372 |  Presbyterian
2133  Chase DeGraffenried       =  -0.72      209  |   -0.80 2435 |   +0.09 1533 |  -10.94 2579 |  Southern Utah
2134  Stefanos Spartalis        =  -0.72      431  |   -1.09 2645 |   +0.36 1214 |   -9.84 2490 |  Monmouth
2135  Jacob Taylor              =  -0.72      340  |   -1.07 2630 |   +0.34 1241 |   -2.47 1807 |  Charleston So.
2136  Drew Steffe               =  -0.73      336  |   -0.16 1853 |   -0.57 2232 |   -6.01 2145 |  Buffalo
2137  Josiah Lawson             =  -0.73      285  |   -0.53 2201 |   -0.19 1835 |   -0.98 1658 |  Howard
2138  Duce Paschal              =  -0.73      207  |   -0.47 2149 |   -0.26 1908 |   -6.78 2207 |  Indiana St.
2139  Carey Booth               =  -0.73      408  |   +0.41 1247 |   -1.14 2712 |   +0.60 1534 |  Colorado St.
2140  Chris Morgan              =  -0.73      179  |   -0.33 2043 |   -0.39 2055 |   -6.56 2188 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Chase Konieczny           =  -0.73      397  |   +0.93  810 |   -1.66 3026 |   -1.21 1681 |  FGCU
2142  Gediminas Alisas          =  -0.73      237  |   +0.73  959 |   -1.46 2921 |   -1.83 1735 |  SFA
2143  Maurice Vassel            =  -0.73      132  |   -1.09 2655 |   +0.36 1222 |  -16.10 2897 |  N.C. Central
2144  Kaidon Rayfield           =  -0.73      163  |   -1.12 2684 |   +0.39 1189 |  -10.56 2538 |  Northern Colo.
2145  Chance Puryear            =  -0.74      262  |   +0.54 1112 |   -1.28 2814 |   -6.71 2198 |  Indiana St.
2146  Ben Brown                 =  -0.74      176  |   -1.10 2657 |   +0.36 1220 |   +1.14 1470 |  Dartmouth
2147  Bryce Ford                =  -0.74      117  |   +0.34 1322 |   -1.08 2677 |   +6.01 1034 |  Arizona St.
2148  Josh Jones                =  -0.74      232  |   -0.82 2451 |   +0.08 1546 |   -4.44 2001 |  North Dakota
2149  Josiah Dotzler            =  -0.74      312  |   +0.01 1653 |   -0.75 2419 |   -3.54 1910 |  South Dakota
2150  Jaden Jackson             =  -0.75      388  |   +0.36 1301 |   -1.11 2694 |   +1.65 1428 |  Georgia St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  Lance Carr                =  -0.75      251  |   -1.65 2978 |   +0.90  714 |  -15.25 2851 |  ULM
2152  JJ Chaikovsky             =  -0.75      125  |   -0.27 1983 |   -0.48 2135 |   -9.20 2432 |  Long Beach St.
2153  Aaron Gutman              =  -0.75      265  |   -0.64 2298 |   -0.11 1755 |   -2.83 1840 |  Evansville
2154  Jalen Harper              =  -0.75      130  |   +0.45 1205 |   -1.20 2769 |   +3.47 1270 |  Rhode Island
2155  Vince Dawson III          =  -0.76      310  |   +0.79  913 |   -1.55 2966 |   -6.79 2208 |  Morehead St.
2156  Ray Cuevas                =  -0.76      208  |   -2.18 3139 |   +1.42  391 |   -4.90 2038 |  Brown
2157  Sami Pissis               =  -0.76      258  |   +0.18 1492 |   -0.94 2577 |   -6.40 2179 |  Alabama A&M
2158  Isaiah Buckley            =  -0.76      121  |   -0.92 2524 |   +0.16 1445 |  -15.52 2867 |  N.C. Central
2159  Mambourou Mara            =  -0.76      215  |   +0.03 1633 |   -0.80 2456 |   +3.02 1305 |  Houston Christian
2160  Noah Otshudi              =  -0.76      403  |   -1.05 2622 |   +0.29 1305 |   +1.99 1395 |  Marshall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Mike Williams III         =  -0.76      108  |   -1.06 2627 |   +0.30 1297 |   +1.48 1443 |  Tulsa
2162  Lucas Sekasi              =  -0.76      392  |   -0.59 2241 |   -0.18 1821 |   -9.64 2475 |  Quinnipiac
2163  Stefan Marjanovic         =  -0.76      131  |   -0.99 2576 |   +0.23 1384 |  -11.93 2646 |  Monmouth
2164  Jack Medalie              =  -0.77      140  |   -1.03 2602 |   +0.26 1345 |  -11.65 2627 |  Stonehill
2165  Jayson Peterson           =  -0.77      202  |   -1.15 2707 |   +0.38 1195 |   -7.13 2239 |  UTSA
2166  Robert Jennings           =  -0.77      139  |   -0.97 2566 |   +0.20 1406 |   +0.52 1545 |  Maryland
2167  Kellen Robinson           =  -0.77      176  |   -0.30 2014 |   -0.47 2131 |   -9.23 2436 |  Lindenwood
2168  Noah Mendy                =  -0.77      275  |   -0.60 2253 |   -0.18 1822 |   +0.17 1570 |  FIU
2169  Isaiah Manning            =  -0.78      199  |   -1.13 2688 |   +0.35 1232 |  -10.02 2508 |  Western Caro.
2170  O'Marion Harvey           =  -0.78      193  |   -0.13 1826 |   -0.65 2317 |  -10.35 2527 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Vasileious Pourlidas      =  -0.78      196  |   +0.88  846 |   -1.66 3027 |   -2.94 1849 |  N.C. A&T
2172  Trey Lewis                =  -0.78      305  |   +0.07 1595 |   -0.86 2517 |   -8.76 2397 |  Ball St.
2173  Isaiah Sullivan           =  -0.79      284  |   +0.15 1523 |   -0.94 2573 |   -3.92 1946 |  Delaware St.
2174  Erik Taylor               =  -0.79      245  |   -0.23 1939 |   -0.55 2215 |   -6.54 2187 |  Presbyterian
2175  George Natsvlishvili      =  -0.79      221  |   +0.28 1389 |   -1.07 2676 |   -9.50 2462 |  Winthrop
2176  Jordan Pickett            =  -0.79      322  |   -0.93 2532 |   +0.14 1467 |   -6.59 2191 |  SIUE
2177  Neo Avdalas               =  -0.79      100  |   -0.11 1799 |   -0.68 2353 |   +2.31 1368 |  North Carolina
2178  Bryce Adams               =  -0.79      114  |   -0.58 2240 |   -0.21 1853 |  -15.13 2845 |  South Carolina St.
2179  Kheni Briggs              =  -0.79      114  |   -0.32 2030 |   -0.48 2136 |  -12.95 2715 |  New Haven
2180  Iverson King              =  -0.80      169  |   -0.09 1779 |   -0.70 2368 |   -7.45 2272 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Brandon Stores Jr.        =  -0.80      286  |   -1.34 2816 |   +0.54 1029 |  -11.56 2620 |  NJIT
2182  Sherman Weatherspoon IV   =  -0.80      132  |   -1.15 2703 |   +0.35 1233 |   -3.94 1949 |  Utah Valley
2183  Alex Godley               =  -0.80      280  |   +0.27 1398 |   -1.07 2675 |   -7.25 2255 |  West Florida
2184  TJ Johnson                =  -0.80      324  |   -0.52 2189 |   -0.29 1936 |   -3.47 1899 |  VMI
2185  Dionjahe Thomas           =  -0.81      153  |   -0.53 2198 |   -0.28 1932 |   -7.53 2281 |  Northwestern St.
2186  Josiah Sabino             =  -0.81      401  |   -0.28 1987 |   -0.53 2195 |   -4.39 1994 |  Manhattan
2187  Jaevian Alston            =  -0.81      120  |   -0.07 1744 |   -0.74 2408 |   -8.24 2351 |  Coastal Carolina
2188  Josiah LeGree             =  -0.81      160  |   +0.31 1349 |   -1.12 2703 |   -8.48 2370 |  UTSA
2189  Justin Burns              =  -0.81      146  |   -0.45 2126 |   -0.36 2019 |   -0.12 1592 |  Drake
2190  Vukasin Todorovic         =  -0.82      115  |   -1.08 2643 |   +0.26 1348 |   -6.61 2194 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Hayden Johns              =  -0.82      195  |   -0.73 2370 |   -0.09 1731 |   -6.52 2186 |  Vermont
2192  EJ Ryans                  =  -0.82      356  |   +0.39 1264 |   -1.21 2774 |   +2.05 1387 |  South Dakota St.
2193  Samuel Obenjo             =  -0.82      257  |   -0.71 2359 |   -0.11 1750 |  -12.77 2700 |  Robert Morris
2194  Brady Shoulders           =  -0.82      376  |   -0.26 1969 |   -0.56 2220 |   -8.97 2415 |  Mercer
2195  Julius Clark              =  -0.83      148  |   -1.15 2701 |   +0.32 1271 |   -9.93 2497 |  North Ala.
2196  Evan Ramsey               =  -0.83      195  |   -0.34 2053 |   -0.48 2145 |   -7.55 2286 |  Wofford
2197  David Bolden              =  -0.83      454  |   -1.33 2812 |   +0.50 1073 |  -10.84 2572 |  NJIT
2198  Cole Scherer              =  -0.83      243  |   -1.11 2664 |   +0.27 1327 |  -11.70 2632 |  Eastern Wash.
2199  CJ Jones                  =  -0.83      372  |   -1.34 2819 |   +0.51 1065 |   +1.29 1455 |  Pacific
2200  Chancellor Perkins        =  -0.84      107  |   -0.47 2148 |   -0.37 2021 |  -11.19 2595 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Dre Kindell               =  -0.84      365  |   +0.48 1175 |   -1.31 2842 |   -0.75 1644 |  Drake
2202  Nick Coval                =  -0.84      111  |   -1.47 2889 |   +0.63  949 |   +2.54 1348 |  Davidson
2203  Regimantas Ciunys         =  -0.85      122  |   -1.44 2875 |   +0.60  970 |  -11.84 2642 |  UMBC
2204  Hudson Ward               =  -0.85      236  |   +0.58 1080 |   -1.43 2901 |   -5.30 2077 |  Idaho
2205  Victor Okojie             =  -0.85      411  |   -0.36 2065 |   -0.49 2150 |   -3.42 1893 |  UMass Lowell
2206  Jackson Crawford          =  -0.85      312  |   -0.19 1896 |   -0.66 2329 |   -3.42 1892 |  Charleston So.
2207  Kole Hanson               =  -0.86      254  |   -1.13 2693 |   +0.28 1326 |  -11.81 2639 |  Holy Cross
2208  Kosy Akametu              =  -0.86      124  |   -0.73 2368 |   -0.13 1777 |   -9.36 2452 |  Iona
2209  Thomas Allard             =  -0.86      337  |   +0.38 1281 |   -1.24 2787 |   +3.34 1283 |  Penn St.
2210  Jeremiah Quigley          =  -0.86      366  |   -0.11 1809 |   -0.75 2410 |   -2.24 1787 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Ian Imegwu                =  -0.86      115  |   -0.33 2044 |   -0.53 2188 |   -4.16 1974 |  Cornell
2212  Xavier Thomas             =  -0.86      300  |   -1.91 3074 |   +1.05  614 |   -8.66 2389 |  Saint Peter's
2213  Augusto Cassia            =  -0.86      235  |   -2.00 3099 |   +1.13  557 |   +2.53 1350 |  UTEP
2214  Alexander Daushvili       =  -0.87      241  |   -1.24 2761 |   +0.37 1201 |   -4.69 2017 |  VMI
2215  Andrew Alia               =  -0.87      301  |   +0.32 1340 |   -1.19 2756 |   -1.35 1690 |  Drake
2216  Sebastian Hartmann        =  -0.87      306  |   -0.77 2404 |   -0.10 1746 |   -0.13 1593 |  Kansas City
2217  Dalen Davis               =  -0.87      152  |   -1.52 2917 |   +0.64  935 |   -5.54 2100 |  Princeton
2218  Da'Mori Lytch             =  -0.88      202  |   -0.23 1931 |   -0.65 2313 |   -3.45 1896 |  App State
2219  Dylan Sanders             =  -0.88      209  |   -0.03 1701 |   -0.85 2506 |  -14.24 2795 |  Southern Utah
2220  Terrell Wright            =  -0.88      201  |   -1.07 2634 |   +0.19 1418 |   -6.78 2206 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Ivan Juric                =  -0.88      327  |   +0.22 1460 |   -1.10 2690 |   +0.68 1523 |  Penn St.
2222  Eli Greenberg             =  -0.88      218  |   -1.28 2780 |   +0.40 1183 |  -11.52 2616 |  Stonehill
2223  Afan Trnka                =  -0.89      230  |   -1.27 2774 |   +0.39 1191 |   -9.04 2418 |  Southern Ind.
2224  Bastien Rieber            =  -0.89      376  |   +0.05 1610 |   -0.94 2576 |   -5.52 2097 |  Niagara
2225  ND Okafor                 =  -0.89      156  |   -1.25 2766 |   +0.37 1213 |   +3.57 1258 |  Mississippi St.
2226  Thomas Batties II         =  -0.89      309  |   -1.41 2855 |   +0.52 1052 |   -9.57 2469 |  Harvard
2227  Brian Amuneke             =  -0.89      352  |   +1.20  622 |   -2.09 3132 |   -2.03 1762 |  Fresno St.
2228  Kendrick De Luna          =  -0.89      186  |   -1.05 2616 |   +0.16 1444 |   -1.70 1725 |  Cal St. Fullerton
2229  Terry Coner Jr.           =  -0.89      371  |   +0.21 1463 |   -1.10 2691 |   -6.90 2218 |  California Baptist
2230  Braden Housley            =  -0.89      242  |   -0.17 1868 |   -0.72 2382 |   -3.62 1918 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Shamiere Green            =  -0.89      317  |   -1.65 2977 |   +0.76  826 |   -7.70 2301 |  Lindenwood
2232  Ty Davis                  =  -0.89      268  |   +0.59 1075 |   -1.49 2932 |   -4.03 1956 |  Samford
2233  Josh Ojianwuna            =  -0.90      116  |   -0.13 1817 |   -0.77 2438 |   +1.49 1440 |  Ohio St.
2234  Matthew Zobrist           =  -0.90      183  |   +0.14 1534 |   -1.04 2659 |   -3.40 1890 |  Belmont
2235  John Broom                =  -0.90      349  |   +1.51  445 |   -2.41 3178 |   -0.99 1661 |  Vermont
2236  Lionel Larvadain          =  -0.90      157  |   -1.68 2991 |   +0.78  806 |  -21.14 3065 |  Southern U.
2237  Kilian Brockhoff          =  -0.90      136  |   -1.01 2590 |   +0.11 1508 |   -4.40 1997 |  Eastern Mich.
2238  John Squire               =  -0.90      313  |   -0.66 2313 |   -0.24 1892 |   -4.88 2035 |  New Hampshire
2239  Isaiah Rogers             =  -0.90      143  |   -0.64 2291 |   -0.27 1920 |   +3.33 1284 |  Stanford
2240  Alex Bruskotter           =  -0.91      162  |   -1.01 2592 |   +0.11 1510 |  -14.15 2789 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Louis Bond                =  -0.91      432  |   +1.08  693 |   -1.99 3114 |   -3.69 1928 |  Northeastern
2242  Lureon Walker             =  -0.91      115  |   -1.16 2716 |   +0.26 1352 |  -13.64 2757 |  Monmouth
2243  Javion Guy-King           =  -0.91      195  |   -1.04 2605 |   +0.13 1481 |   -6.38 2174 |  Ball St.
2244  Carson Vis                =  -0.91      371  |   -0.10 1791 |   -0.81 2474 |   -7.81 2314 |  UNI
2245  AT Manyuon                =  -0.91      216  |   -0.91 2509 |   -0.00 1648 |  -21.11 3064 |  Jackson St.
2246  Kyler D'Augustino         =  -0.91      141  |   -1.13 2687 |   +0.21 1393 |   -2.14 1773 |  Ohio
2247  Brandon Hall              =  -0.91      107  |   +0.01 1652 |   -0.92 2563 |   -0.63 1636 |  Duquesne
2248  Raúl Villar               =  -0.91      268  |   +0.13 1543 |   -1.04 2658 |   -7.21 2248 |  Elon
2249  Alec Squires              =  -0.91      171  |   -0.23 1930 |   -0.69 2357 |   +1.12 1472 |  South Dakota St.
2250  Amare Hereford            =  -0.91      400  |   +0.15 1524 |   -1.07 2672 |  -14.77 2825 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Maleek Arington           =  -0.92      199  |   -0.47 2145 |   -0.45 2111 |   +6.67  963 |  Seattle U
2252  Jake Blackburn            =  -0.92      134  |   -0.39 2089 |   -0.53 2192 |   -4.01 1954 |  Binghamton
2253  Alessio Calamita          =  -0.92      177  |   -0.57 2234 |   -0.35 2004 |   -7.48 2276 |  Indiana St.
2254  Kevin de Kovachich        =  -0.92      117  |   -0.71 2357 |   -0.21 1854 |   -6.47 2184 |  Middle Tenn.
2255  Alexander Lesburt Jr.     =  -0.92      388  |   -0.46 2135 |   -0.46 2122 |   -4.05 1959 |  Merrimack
2256  Demari Williams           =  -0.93      107  |   +0.10 1570 |   -1.03 2643 |   -8.48 2369 |  UTSA
2257  Jordyn Kee                =  -0.93      132  |   -1.09 2646 |   +0.16 1446 |  -11.48 2614 |  Radford
2258  Belal El Shakery          =  -0.93      135  |   +0.15 1520 |   -1.08 2685 |  -19.33 3012 |  Oakland
2259  Josh Akpovwa              =  -0.93      136  |   -1.37 2833 |   +0.44 1147 |  -23.52 3109 |  Texas Southern
2260  Jaiden Haynes             =  -0.93      356  |   -0.51 2182 |   -0.43 2086 |   -6.69 2196 |  Youngstown St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Carl Parrish              =  -0.94      362  |   +0.08 1592 |   -1.01 2632 |   -6.88 2214 |  Presbyterian
2262  Eli DeLaurier             =  -0.94      168  |   -0.08 1757 |   -0.86 2520 |   -4.83 2030 |  East Carolina
2263  DJ Shine                  =  -0.94      333  |   -0.63 2286 |   -0.30 1959 |   -6.84 2212 |  West Florida
2264  Ethan Connery             =  -0.94      238  |   +0.48 1173 |   -1.42 2893 |   -8.75 2396 |  William & Mary
2265  Caden Diggs               =  -0.94      120  |   +0.26 1408 |   -1.20 2765 |  -10.04 2510 |  Troy
2266  Isaiah Walter             =  -0.94      350  |   -0.07 1742 |   -0.88 2536 |   -4.06 1960 |  UMass Lowell
2267  Jermaurhiyun Anderson     =  -0.94      127  |   -1.22 2751 |   +0.28 1322 |  -10.13 2516 |  UNC Asheville
2268  Dennis Evans              =  -0.95      181  |   -1.37 2832 |   +0.42 1160 |   +8.15  843 |  Oregon St.
2269  Connor Lyons              =  -0.95      100  |   -1.50 2908 |   +0.55 1017 |  -13.58 2751 |  Bryant
2270  Colby Garland             =  -0.95      308  |   -0.49 2163 |   -0.46 2116 |   -1.94 1746 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  Dwayne Wimbley, Jr.       =  -0.95      360  |   -1.47 2890 |   +0.52 1051 |   -0.84 1649 |  Massachusetts
2272  Jack Collins              =  -0.95      424  |   -1.47 2891 |   +0.52 1053 |  -10.00 2506 |  Monmouth
2273  Jerimiyah Smith           =  -0.95      139  |   -0.35 2057 |   -0.60 2269 |   -7.47 2274 |  UT Arlington
2274  Isaiah Kalala             =  -0.96      117  |   -1.27 2771 |   +0.31 1277 |   -7.20 2246 |  Longwood
2275  Ronald Jessamy            =  -0.96      164  |   -0.59 2243 |   -0.37 2023 |   +8.30  831 |  Texas St.
2276  Deuce Drake               =  -0.96      123  |   +0.41 1252 |   -1.36 2862 |   -5.65 2113 |  Temple
2277  Anthony Robinson          =  -0.96      286  |   +0.77  925 |   -1.72 3037 |   +3.03 1303 |  Pepperdine
2278  Dalman Alexander          =  -0.96      229  |   -1.36 2825 |   +0.39 1185 |   -8.53 2377 |  Morehead St.
2279  Zack Parks                =  -0.97      280  |   -0.99 2580 |   +0.03 1613 |   -5.06 2056 |  North Dakota
2280  Tony Duckett              =  -0.97      274  |   -0.16 1856 |   -0.81 2470 |   -4.24 1983 |  UC Riverside


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Joseph Hunter             =  -0.97      142  |   +0.16 1510 |   -1.13 2710 |  -21.39 3070 |  Southern U.
2282  Jaylen Hunter-Coleman     =  -0.97      142  |   -0.39 2086 |   -0.58 2242 |   -5.37 2082 |  San Francisco
2283  Jack Riley                =  -0.97      312  |   -0.71 2358 |   -0.26 1904 |  -10.56 2540 |  Western Ill.
2284  Matija Samar              =  -0.97      221  |   +0.18 1498 |   -1.15 2723 |   -0.42 1623 |  Kansas City
2285  Niko Abusara              =  -0.97      197  |   +0.09 1584 |   -1.06 2668 |   -4.93 2041 |  Dartmouth
2286  Donovan Hunter            =  -0.97      193  |   +0.14 1538 |   -1.11 2699 |  -12.90 2710 |  Southern Ind.
2287  Lenni Kunzewitsch         =  -0.98      214  |   +0.91  822 |   -1.89 3087 |   -5.09 2058 |  South Alabama
2288  Eli Pippins               =  -0.98      297  |   -0.80 2427 |   -0.18 1827 |  -22.40 3086 |  Mississippi Val.
2289  Jordan Briggs             =  -0.98      214  |   -0.69 2349 |   -0.28 1935 |  -15.72 2878 |  Detroit Mercy
2290  ArDarius Grayson          =  -0.98      294  |   +0.58 1081 |   -1.56 2982 |  -14.02 2780 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Vuk Boskovic              =  -0.98      275  |   -2.31 3158 |   +1.33  435 |  -14.10 2785 |  Bethune-Cookman
2292  Andrija Radojevic         =  -0.98      124  |   -0.08 1754 |   -0.91 2555 |   -9.88 2493 |  North Dakota
2293  EJ Mosley                 =  -0.99      270  |   -0.13 1825 |   -0.86 2514 |   -5.67 2116 |  Purdue Fort Wayne
2294  Yuto Yamanouchi-Williams  =  -0.99      166  |   -1.37 2829 |   +0.38 1197 |  -11.84 2643 |  Southern Ind.
2295  Dani Pounds               =  -0.99      182  |   -1.73 3014 |   +0.74  848 |   -9.38 2454 |  Louisiana
2296  Jayden Cooper             =  -0.99      214  |   -1.75 3022 |   +0.76  825 |   -2.99 1855 |  ETSU
2297  Kenneth Francis Jr.       =  -0.99      111  |   +0.29 1383 |   -1.28 2815 |   -5.95 2137 |  Brown
2298  DeVontes Cobbs            =  -1.00      111  |   -0.10 1786 |   -0.90 2549 |  -10.02 2507 |  Alabama A&M
2299  Jayden Teat               =  -1.00      265  |   -0.47 2146 |   -0.53 2193 |  -10.69 2556 |  Le Moyne
2300  Kenyon Goodin             =  -1.00      363  |   -0.78 2412 |   -0.22 1866 |   -7.30 2260 |  Bellarmine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Tyler Kropp               =  -1.00      225  |   -1.94 3084 |   +0.94  693 |   -7.66 2297 |  Washington St.
2302  Willan Marie-Anais        =  -1.00      230  |   -0.49 2169 |   -0.51 2171 |   -4.97 2046 |  Abilene Christian
2303  Easton Reagan             =  -1.01      222  |   -1.72 3011 |   +0.72  863 |   -5.22 2067 |  UC Riverside
2304  Dylan Faulkner            =  -1.01      334  |   +0.38 1282 |   -1.39 2874 |   -0.74 1643 |  Clemson
2305  AJ Patterson              =  -1.01      179  |   -0.74 2385 |   -0.27 1917 |   -2.65 1823 |  Air Force
2306  Eric Mejia                =  -1.01      126  |   -0.80 2430 |   -0.21 1857 |   -6.97 2225 |  Fairfield
2307  Alex Kazanecki            =  -1.01      122  |   -0.68 2340 |   -0.33 1982 |   -6.23 2165 |  Delaware
2308  Leon Horner               =  -1.01      314  |   +1.35  535 |   -2.36 3173 |   -5.02 2051 |  Jacksonville St.
2309  Aaron Womack III          =  -1.01      285  |   -0.66 2318 |   -0.35 2006 |  -15.64 2873 |  Milwaukee
2310  Ryan Curry                =  -1.01      387  |   -0.06 1741 |   -0.95 2582 |   -6.17 2158 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Mason Nicholson           =  -1.01      154  |   -0.29 2002 |   -0.72 2387 |   -6.15 2156 |  Georgia St.
2312  Rashaan Mbemba            =  -1.02      217  |   -0.25 1955 |   -0.77 2429 |   -3.33 1882 |  Colorado St.
2313  Tarris Bouie              =  -1.02      101  |   -0.84 2472 |   -0.17 1816 |   -2.01 1760 |  Alabama
2314  Sean Stewart              =  -1.02      125  |   -0.51 2183 |   -0.50 2167 |   +1.89 1406 |  Oregon
2315  Edouard Benoit            =  -1.02      246  |   +0.16 1517 |   -1.17 2740 |   -4.12 1968 |  Lehigh
2316  Luke Flynn                =  -1.02      190  |   +0.15 1528 |   -1.17 2734 |  -11.81 2638 |  Wofford
2317  RJ Taylor                 =  -1.02      275  |   +0.11 1558 |   -1.13 2709 |  -16.89 2934 |  Oakland
2318  Chris Komin               =  -1.02      350  |   +0.62 1050 |   -1.64 3013 |  -12.31 2663 |  Northern Ariz.
2319  Ore Odutayo               =  -1.02      287  |   -1.29 2792 |   +0.27 1335 |   -1.95 1749 |  Iona
2320  Anthony Parker            =  -1.03      335  |   -1.22 2752 |   +0.19 1413 |   -5.70 2119 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Matheo Coffi              =  -1.03      339  |   -0.86 2486 |   -0.17 1809 |  -10.84 2573 |  NJIT
2322  Hunter Carter             =  -1.03      187  |   -1.07 2631 |   +0.04 1601 |  -11.32 2603 |  Nicholls
2323  Zion Sensley              =  -1.03      407  |   -0.44 2118 |   -0.60 2257 |   -1.67 1720 |  LMU (CA)
2324  Jaylan Ouwinga            =  -1.03      377  |   -0.54 2209 |   -0.49 2157 |   -3.59 1916 |  Toledo
2325  TRE.BLASSINGAME           =  -1.04      215  |   -1.09 2650 |   +0.05 1584 |   -8.47 2368 |  William & Mary
2326  Rylan Parsley             =  -1.04      125  |   -0.59 2244 |   -0.45 2113 |   -5.72 2121 |  Fresno St.
2327  Adrian Petkovic           =  -1.05      123  |   -0.92 2528 |   -0.12 1770 |   -6.80 2209 |  Drexel
2328  Gabriel Ferreira          =  -1.05      162  |   -1.06 2624 |   +0.01 1632 |  -12.87 2708 |  Radford
2329  Cameron Ward              =  -1.05      220  |   -0.07 1748 |   -0.98 2607 |   +5.26 1101 |  Michigan St.
2330  Jalyke Gaines-Wyatt       =  -1.05      419  |   -0.32 2028 |   -0.74 2401 |   -7.62 2291 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Jacob Furphy              =  -1.05      131  |   -0.32 2035 |   -0.73 2393 |   +2.60 1341 |  Boston College
2332  Bryan Ndjonga             =  -1.06      273  |   -1.02 2594 |   -0.04 1681 |   +2.49 1352 |  Stony Brook
2333  Anthony Finkley           =  -1.06      267  |   -0.57 2233 |   -0.49 2152 |   -4.85 2033 |  La Salle
2334  Ante Beljan               =  -1.06      150  |   +0.40 1257 |   -1.46 2924 |   -8.45 2366 |  UNC Greensboro
2335  Jadin Collins-Roberts     =  -1.06      301  |   -1.78 3028 |   +0.72  862 |   -5.81 2131 |  Marist
2336  KaiMani Murdock           =  -1.06      173  |   -2.24 3148 |   +1.18  523 |  -11.48 2613 |  Lafayette
2337  De'Vion Lavergne          =  -1.06      267  |   -1.48 2894 |   +0.41 1166 |   -7.79 2309 |  Louisiana
2338  Max Iversen               =  -1.06      415  |   +1.14  658 |   -2.21 3155 |   -6.74 2200 |  North Dakota St.
2339  Andrej Shoshkikj          =  -1.07      210  |   -0.04 1712 |   -1.03 2642 |   +2.40 1361 |  South Fla.
2340  Robert Davis Jr.          =  -1.07      293  |   +0.52 1132 |   -1.59 2988 |   -8.03 2334 |  Troy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Chuck Hare                =  -1.07      188  |   -0.46 2138 |   -0.60 2273 |  -14.05 2783 |  Holy Cross
2342  Eltramon Smith            =  -1.07      385  |   -0.17 1870 |   -0.89 2548 |   -4.48 2004 |  Ga. Southern
2343  Jaden Schutt              =  -1.07      415  |   -0.96 2559 |   -0.10 1745 |   -1.47 1699 |  Kansas St.
2344  Thiago Sucatzky           =  -1.07      324  |   +0.53 1130 |   -1.60 2989 |  -16.73 2929 |  Stetson
2345  Musa Sagnia               =  -1.07      133  |   -0.87 2490 |   -0.20 1845 |   +2.41 1358 |  Virginia Tech
2346  Michael Eley              =  -1.07      254  |   -0.87 2492 |   -0.20 1840 |  -23.38 3102 |  Prairie View
2347  Max Frazier               =  -1.07      321  |   -1.41 2856 |   +0.34 1246 |   -9.48 2461 |  Hampton
2348  Hugo Tidare               =  -1.07      304  |   +0.42 1242 |   -1.49 2934 |   -9.25 2437 |  Lipscomb
2349  Christopher Parker        =  -1.07      187  |   -2.40 3170 |   +1.33  440 |   -8.93 2413 |  South Carolina St.
2350  Teshaun Steele            =  -1.08      371  |   -1.30 2794 |   +0.22 1386 |  -10.37 2528 |  New Haven


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Zavier Fitch              =  -1.08      225  |   -0.49 2165 |   -0.59 2247 |  -11.42 2610 |  UNC Greensboro
2352  Ryan Bewley               =  -1.08      195  |   -1.06 2626 |   -0.02 1669 |  -14.77 2824 |  LIU
2353  Ethan Greenberg           =  -1.08      216  |   +1.00  753 |   -2.08 3130 |   -2.03 1763 |  Air Force
2354  Will Shortt               =  -1.09      181  |   -0.62 2279 |   -0.46 2121 |   -9.94 2500 |  Northern Ky.
2355  Leif Moeller              =  -1.09      286  |   -0.82 2447 |   -0.27 1921 |   +1.82 1412 |  UTEP
2356  Brenden Moss              =  -1.09      145  |   -0.98 2572 |   -0.11 1749 |   -4.43 1999 |  Kent St.
2357  Cameron Williams          =  -1.09      172  |   -0.23 1938 |   -0.86 2518 |   -3.76 1940 |  Kent St.
2358  Mathok Majok              =  -1.09      128  |   -0.51 2181 |   -0.58 2245 |   -9.21 2435 |  Charleston So.
2359  Tristan Gross             =  -1.09      320  |   -1.59 2948 |   +0.49 1083 |   -8.87 2406 |  Radford
2360  Rich Barron               =  -1.09      151  |   -0.85 2473 |   -0.25 1893 |   -9.36 2453 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  D'Aundre Samuels          =  -1.09      233  |   -0.22 1924 |   -0.87 2532 |   +1.70 1423 |  Houston Christian
2362  Davion Cunningham         =  -1.10      119  |   -0.07 1745 |   -1.03 2645 |  -10.63 2548 |  Morehead St.
2363  Jamese Jordan             =  -1.10      149  |   -0.97 2565 |   -0.13 1773 |  -16.07 2892 |  Norfolk St.
2364  Thomas Zorbas             =  -1.10      134  |   -0.68 2330 |   -0.42 2082 |  -11.82 2641 |  Oral Roberts
2365  Seifeldin Hendawy         =  -1.10      336  |   -0.06 1739 |   -1.04 2654 |  -10.60 2546 |  Winthrop
2366  Devin Brown               =  -1.11      153  |   -1.55 2931 |   +0.44 1140 |  -12.01 2651 |  Alabama A&M
2367  Chris Walker              =  -1.11      307  |   -1.05 2612 |   -0.06 1700 |  -14.99 2834 |  Norfolk St.
2368  Roger Fabrega Urpina      =  -1.11      370  |   -0.03 1699 |   -1.08 2684 |   -1.51 1704 |  Fresno St.
2369  Jae'Coby Osborne          =  -1.11      299  |   -0.89 2500 |   -0.23 1874 |   -7.88 2322 |  New Mexico St.
2370  Nehemiah Turner           =  -1.11      154  |   -0.73 2374 |   -0.38 2040 |  -16.09 2896 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Miles Mitchell            =  -1.11      106  |   -1.86 3054 |   +0.74  841 |  -16.60 2915 |  Norfolk St.
2372  Jordan Brathwaite         =  -1.11      297  |   -0.95 2548 |   -0.16 1805 |   -8.63 2387 |  Yale
2373  Rickey Paulding III       =  -1.11      123  |   -1.15 2702 |   +0.03 1606 |   -9.13 2425 |  Drexel
2374  Truman Claytor IV         =  -1.12      477  |   -1.40 2847 |   +0.28 1319 |   -4.38 1993 |  Ga. Southern
2375  Brandin Cummings          =  -1.12      142  |   +0.31 1363 |   -1.42 2896 |   -7.24 2254 |  Memphis
2376  Tyler Thompson            =  -1.12      264  |   -0.85 2474 |   -0.27 1922 |  -11.68 2631 |  Montana
2377  Steele Venters            =  -1.12      278  |   +0.62 1048 |   -1.74 3040 |   -0.67 1638 |  Washington
2378  Josh Holloway             =  -1.12      146  |   -0.66 2308 |   -0.47 2128 |   -7.75 2306 |  Memphis
2379  JJ Gray                   =  -1.12      189  |   +0.29 1387 |   -1.41 2887 |  -11.35 2606 |  Long Beach St.
2380  David Wilson              =  -1.13      209  |   -1.33 2814 |   +0.21 1398 |   -9.41 2456 |  SIUE


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Malachi Johnson           =  -1.13      305  |   -0.91 2516 |   -0.22 1862 |  -12.45 2676 |  Idaho St.
2382  Alec Anigbata             =  -1.13      327  |   -1.28 2777 |   +0.14 1458 |   -1.18 1680 |  Utah
2383  Stephen Osei              =  -1.14      125  |   -1.07 2637 |   -0.06 1702 |  -16.66 2922 |  Monmouth
2384  Caleb Zhu                 =  -1.14      136  |   -1.18 2725 |   +0.04 1602 |   -9.27 2441 |  Elon
2385  Saxton Simley             =  -1.14      162  |   -0.81 2443 |   -0.33 1985 |   -4.92 2040 |  N.C. A&T
2386  Casmir Chavis             =  -1.14      354  |   -1.84 3048 |   +0.70  876 |   -1.02 1664 |  North Texas
2387  Jalen Haynes              =  -1.14      162  |   -0.09 1769 |   -1.06 2669 |   -1.47 1700 |  Dayton
2388  Manasseh Stackhouse       =  -1.15      220  |   -0.60 2259 |   -0.54 2205 |   -3.95 1951 |  IU Indy
2389  Cameron Love              =  -1.15      142  |   +0.24 1425 |   -1.39 2880 |   -2.76 1836 |  Kansas City
2390  Bishop Boswell            =  -1.15      236  |   -0.71 2354 |   -0.44 2101 |   -2.53 1812 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Sidi Gueye                =  -1.15      171  |   +0.34 1317 |   -1.49 2933 |   -1.13 1676 |  Santa Clara
2392  Isaiah Kerr               =  -1.15      114  |   +0.15 1530 |   -1.29 2830 |   -5.16 2063 |  Hawaii
2393  RJ Smith                  =  -1.15      173  |   -1.56 2938 |   +0.41 1171 |   -7.90 2324 |  La Salle
2394  Ray Adams                 =  -1.15      125  |   -0.17 1863 |   -0.98 2608 |   +2.95 1309 |  Seattle U
2395  Kaan Onat                 =  -1.15      173  |   -1.03 2603 |   -0.12 1767 |   -4.10 1963 |  UT Martin
2396  Alex Constanza            =  -1.15      189  |   +0.31 1358 |   -1.46 2922 |   +0.83 1510 |  Pepperdine
2397  Holden Pierre-Louis       =  -1.16      132  |   -1.11 2671 |   -0.04 1684 |  -17.87 2967 |  Quinnipiac
2398  Mike White                =  -1.16      198  |   +0.23 1444 |   -1.39 2878 |  -17.80 2965 |  ULM
2399  Langston Hackworth        =  -1.16      109  |   -0.47 2147 |   -0.69 2358 |  -13.23 2732 |  Presbyterian
2400  Sebastian Robinson        =  -1.16      215  |   +0.49 1162 |   -1.65 3020 |   -8.68 2390 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Jaylon Johnson            =  -1.16      150  |   -1.36 2824 |   +0.20 1409 |  -12.31 2662 |  UNC Asheville
2402  Miles Goodman             =  -1.16      123  |   -0.22 1917 |   -0.94 2578 |   -9.21 2433 |  UT Arlington
2403  Harrison Pickett          =  -1.16      121  |   -1.57 2944 |   +0.41 1168 |  -34.90 3204 |  Ark.-Pine Bluff
2404  Karmani Gregory           =  -1.16      305  |   -1.45 2880 |   +0.29 1308 |   -5.26 2070 |  Indiana St.
2405  Peter Da Cruz             =  -1.16      180  |   -1.81 3039 |   +0.65  926 |  -10.89 2576 |  Hampton
2406  Kaiden Myers              =  -1.16      105  |   -0.00 1663 |   -1.16 2730 |   -5.94 2136 |  Rice
2407  Magnus Entenmann          =  -1.16      332  |   +0.36 1307 |   -1.52 2947 |  -17.35 2946 |  Stetson
2408  JT Rock                   =  -1.16      105  |   -0.31 2022 |   -0.86 2519 |   -7.83 2318 |  Kansas St.
2409  Brandon Hardy             =  -1.17      342  |   -0.24 1945 |   -0.93 2569 |   -6.76 2203 |  Grambling
2410  Carson Schwieger          =  -1.17      173  |   -0.78 2416 |   -0.39 2049 |   -1.87 1738 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Carter Hopoi              =  -1.18      283  |   -1.10 2661 |   -0.08 1718 |   +1.42 1448 |  Valparaiso
2412  Gage Howard               =  -1.18      144  |   -0.85 2478 |   -0.33 1983 |  -13.95 2774 |  Loyola Maryland
2413  Max Langenfeld            =  -1.18      265  |   -0.15 1841 |   -1.04 2649 |   -3.30 1879 |  Evansville
2414  Melakih Cunningham        =  -1.19      252  |   -0.24 1944 |   -0.95 2580 |  -10.93 2577 |  Missouri St.
2415  Ian Smikle                =  -1.19      167  |   +0.05 1614 |   -1.24 2784 |  -10.98 2585 |  UNI
2416  Hunter Vaughn             =  -1.19      175  |   -1.18 2728 |   -0.01 1651 |   -9.14 2426 |  Western Ill.
2417  Kerrington Kiel           =  -1.19      327  |   -0.04 1714 |   -1.15 2719 |   -6.96 2223 |  Troy
2418  Landyn Colyer             =  -1.19      218  |   -1.46 2885 |   +0.26 1340 |   -6.39 2178 |  Middle Tenn.
2419  Trevion LaBeaux           =  -1.19      184  |   +0.14 1537 |   -1.33 2849 |   -3.51 1906 |  Western Ky.
2420  Yohandry Ortiz            =  -1.20      150  |   -0.22 1925 |   -0.97 2602 |  -16.74 2930 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Lucas Scroggins           =  -1.20      181  |   -0.92 2521 |   -0.28 1929 |   +0.84 1508 |  UIC
2422  Mateo Esmeraldo           =  -1.20      490  |   +0.21 1462 |   -1.41 2891 |   -8.81 2400 |  Lipscomb
2423  Jaelon Germany            =  -1.20      337  |   -0.91 2510 |   -0.29 1944 |  -11.65 2626 |  Holy Cross
2424  Hayden Wood               =  -1.20      266  |   +0.17 1503 |   -1.37 2866 |  -14.51 2810 |  Jacksonville
2425  Omer Mayer                =  -1.20      172  |   -2.06 3119 |   +0.86  745 |   -0.89 1651 |  Purdue
2426  Jace Posey                =  -1.21      330  |   +0.15 1529 |   -1.35 2855 |   -5.39 2086 |  UTRGV
2427  Kingston McKoy            =  -1.21      284  |   -0.81 2441 |   -0.40 2057 |   -5.52 2096 |  Colgate
2428  Amar Hot                  =  -1.21      149  |   +0.39 1274 |   -1.60 2990 |  -12.62 2692 |  East Texas A&M
2429  Isaiah Brown              =  -1.21      121  |   +0.20 1473 |   -1.41 2886 |  -14.64 2819 |  North Florida
2430  Kenyon Aguino             =  -1.21      130  |   -1.21 2738 |   -0.00 1647 |  -14.12 2787 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Josh Baldwin              =  -1.21      245  |   -0.25 1959 |   -0.96 2590 |   -9.51 2463 |  William & Mary
2432  Ben Ndour                 =  -1.21      248  |   -2.47 3172 |   +1.26  476 |  -20.55 3052 |  Florida A&M
2433  Phillip Tillman           =  -1.22      368  |   -1.16 2711 |   -0.06 1701 |  -16.61 2916 |  ULM
2434  David Fuchs               =  -1.22      211  |   -1.18 2727 |   -0.04 1679 |   -4.36 1989 |  Clemson
2435  Antoine Almuttar          =  -1.22      286  |   -0.56 2227 |   -0.66 2327 |   -7.52 2279 |  Northwestern St.
2436  Hunter Te Ratana          =  -1.22      192  |   -1.13 2690 |   -0.09 1735 |  -18.15 2978 |  Mercyhurst
2437  Gerlouis Tokody           =  -1.22      119  |   -1.88 3062 |   +0.66  916 |  -24.93 3130 |  UMES
2438  Kaleb Siler               =  -1.23      206  |   -1.14 2697 |   -0.09 1730 |   -6.03 2147 |  Middle Tenn.
2439  Shadrak Lasu              =  -1.23      196  |   -1.38 2842 |   +0.15 1449 |  -11.22 2597 |  Eastern Ky.
2440  Martins Kilups            =  -1.23      143  |   +0.22 1453 |   -1.46 2920 |  -12.36 2667 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Jordan Gabriel            =  -1.24      225  |   -0.96 2560 |   -0.27 1924 |   -6.56 2190 |  Marist
2442  Larry Hughes II           =  -1.24      249  |   -1.26 2770 |   +0.03 1612 |   -9.79 2486 |  Sacramento St.
2443  Aidan Braccia             =  -1.24      124  |   -0.83 2459 |   -0.41 2071 |   -5.25 2068 |  San Francisco
2444  Ja'Corey Lipkins          =  -1.24      293  |   -1.12 2683 |   -0.12 1765 |   -9.63 2474 |  UNC Asheville
2445  Samuel Dada               =  -1.24      177  |   +0.08 1589 |   -1.32 2846 |  -12.20 2661 |  Western Caro.
2446  Andre Mills               =  -1.24      252  |   -0.36 2062 |   -0.88 2541 |   +1.10 1477 |  Maryland
2447  Bukky Oboye               =  -1.24      207  |   +0.26 1410 |   -1.50 2939 |   +4.35 1190 |  Auburn
2448  Johann Pautsch            =  -1.24      174  |   -0.17 1864 |   -1.07 2674 |  -13.56 2747 |  Southern Ind.
2449  Michael Montano           =  -1.25      130  |   -0.32 2036 |   -0.92 2561 |  -15.92 2885 |  Southern Miss.
2450  SIMMMARTEN.SAADI          =  -1.25      150  |   +0.19 1483 |   -1.44 2906 |  -11.28 2601 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Kevin Kearney             =  -1.25      133  |   -0.44 2123 |   -0.81 2471 |  -12.86 2706 |  Manhattan
2452  Stef van Bussel           =  -1.25      226  |   -0.88 2497 |   -0.37 2026 |   -5.38 2085 |  South Dakota
2453  Melvin Bell Jr.           =  -1.26      380  |   +0.66 1015 |   -1.92 3097 |   -7.26 2256 |  North Dakota St.
2454  Torrey Brooks Jr          =  -1.26      297  |   -0.66 2314 |   -0.60 2260 |   -9.44 2460 |  Monmouth
2455  T.J. Caldwell             =  -1.26      257  |   -0.07 1753 |   -1.18 2751 |   -3.12 1870 |  UAB
2456  Kjay Bradley              =  -1.26      293  |   -0.93 2530 |   -0.33 1988 |   -0.28 1609 |  CSU Bakersfield
2457  Jonny Jordan Jr.          =  -1.26      354  |   -0.94 2541 |   -0.32 1967 |  -10.18 2521 |  Omaha
2458  Jahni Summers             =  -1.26      337  |   -0.66 2322 |   -0.60 2258 |   -3.29 1878 |  South Dakota
2459  Maxime Carrio             =  -1.26      133  |   -0.54 2205 |   -0.72 2385 |  -13.07 2724 |  East Texas A&M
2460  Cam Cole                  =  -1.26      306  |   -1.78 3027 |   +0.52 1057 |   -9.93 2495 |  Navy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Jaden Newell              =  -1.26      138  |   +0.09 1575 |   -1.35 2856 |  -22.40 3085 |  Jacksonville
2462  Garrett Shoemaker         =  -1.27      310  |   +0.86  861 |   -2.13 3141 |  -12.03 2654 |  Southeastern La.
2463  Cooper Kesler             =  -1.27      387  |   -0.30 2020 |   -0.97 2592 |   -8.04 2337 |  Lafayette
2464  Sean Blake                =  -1.27      307  |   -1.37 2834 |   +0.10 1519 |   -9.26 2440 |  Ball St.
2465  Najimi George             =  -1.28      125  |   -0.60 2262 |   -0.67 2339 |   -8.52 2376 |  Samford
2466  Richie Rosa               =  -1.28      150  |   -1.33 2810 |   +0.05 1593 |  -18.44 2989 |  Rider
2467  Mark Brown                =  -1.28      319  |   -0.03 1694 |   -1.26 2796 |  -10.09 2512 |  Utah Tech
2468  Mekhi Fitts               =  -1.29      286  |   -1.28 2779 |   -0.01 1655 |   -9.81 2487 |  Grambling
2469  Talon Todd                =  -1.29      117  |   +0.31 1348 |   -1.60 2992 |   -9.15 2427 |  Austin Peay
2470  Gus Etchison              =  -1.29      266  |   +0.15 1526 |   -1.44 2910 |   -5.37 2081 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Miikka Muurinen           =  -1.29      219  |   -0.10 1788 |   -1.19 2758 |   +4.62 1162 |  Arkansas
2472  Babacar Sane              =  -1.30      140  |   -0.24 1941 |   -1.06 2671 |   +3.76 1244 |  St. John's (NY)
2473  Camaren Sparrow           =  -1.30      354  |   -1.49 2906 |   +0.19 1414 |  -16.04 2889 |  Coppin St.
2474  Drew Haffner              =  -1.30      163  |   -0.13 1823 |   -1.17 2736 |   -7.21 2247 |  Abilene Christian
2475  Jalik Dunkley             =  -1.30      282  |   -1.17 2723 |   -0.13 1774 |  -11.93 2647 |  Robert Morris
2476  Franck Emmou              =  -1.30      311  |   -0.39 2084 |   -0.92 2559 |   -3.39 1889 |  Tarleton St.
2477  Rashaad Davis             =  -1.31      288  |   +0.26 1407 |   -1.57 2985 |  -14.36 2802 |  Southern Utah
2478  Jack Karasinski           =  -1.31      295  |   -0.30 2012 |   -1.01 2633 |   -6.25 2167 |  Northwestern
2479  Always Wright             =  -1.31      147  |   -0.03 1702 |   -1.28 2818 |  -10.10 2515 |  UTRGV
2480  Michael Collins           =  -1.31      214  |   -0.24 1940 |   -1.08 2678 |   -2.35 1800 |  Lamar University


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Jinup Dobuol              =  -1.31      144  |   -1.71 3004 |   +0.40 1179 |  -14.41 2805 |  Monmouth
2482  Travelle Bryson           =  -1.31      162  |   -0.27 1980 |   -1.04 2655 |  -13.12 2727 |  Western Caro.
2483  Kyle Marshall             =  -1.32      119  |   -0.83 2456 |   -0.49 2160 |  -17.36 2947 |  Bucknell
2484  Courtney Wallace          =  -1.32      263  |   -1.44 2874 |   +0.12 1484 |   -7.94 2326 |  Yale
2485  Jack Smiley               =  -1.32      328  |   -0.17 1866 |   -1.15 2721 |   -3.23 1873 |  Belmont
2486  Ayomi Odetoyinbo          =  -1.32      101  |   -1.50 2914 |   +0.18 1427 |  -13.56 2745 |  Colgate
2487  Daivion Traylor           =  -1.32      238  |   -0.31 2027 |   -1.01 2628 |  -13.09 2726 |  Western Ill.
2488  Elton Smith               =  -1.32      117  |   -0.74 2382 |   -0.58 2244 |   -8.56 2380 |  ETSU
2489  KJ Garris Jr              =  -1.32      250  |   -0.26 1970 |   -1.06 2670 |  -14.83 2828 |  Robert Morris
2490  Christian Barnes          =  -1.33      126  |   -0.72 2363 |   -0.61 2277 |  -15.63 2872 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Darryl Simmons II         =  -1.33      105  |   -0.40 2095 |   -0.93 2570 |   -3.35 1885 |  Villanova
2492  Cam McDaniels             =  -1.33      241  |   -0.33 2042 |   -1.00 2619 |   +2.31 1367 |  UTEP
2493  Cam Lowe                  =  -1.33      308  |   +1.58  402 |   -2.91 3212 |   -8.50 2374 |  Wofford
2494  Robert Cowherd            =  -1.33      229  |   -0.42 2103 |   -0.91 2556 |  -17.45 2950 |  ULM
2495  Evan Morton               =  -1.34      234  |   -0.78 2417 |   -0.56 2218 |  -11.78 2636 |  UMBC
2496  Jose Roberto Tanchyn      =  -1.34      226  |   -1.69 2995 |   +0.35 1235 |   -2.83 1839 |  San Diego
2497  Mikkel Tyne               =  -1.34      250  |   +0.21 1468 |   -1.55 2970 |   -7.14 2241 |  Buffalo
2498  Thomas Duchamp            =  -1.35      245  |   -1.45 2883 |   +0.11 1507 |  -12.95 2714 |  East Texas A&M
2499  Arius Alijosius           =  -1.35      295  |   -1.70 3001 |   +0.36 1223 |  -11.65 2628 |  Holy Cross
2500  Nasir Muhammad            =  -1.35      301  |   -1.32 2804 |   -0.03 1676 |   -4.37 1992 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Clayton Everett, Jr       =  -1.35      153  |   -1.85 3049 |   +0.49 1086 |  -13.60 2753 |  South Carolina St.
2502  Luke Soden                =  -1.36      304  |   +0.26 1404 |   -1.62 3004 |  -10.94 2578 |  Bucknell
2503  Noah Amenhauser           =  -1.36      216  |   +0.38 1279 |   -1.74 3042 |  -10.64 2550 |  Long Beach St.
2504  Chamberlain Burgess       =  -1.36      244  |   -0.82 2453 |   -0.54 2201 |  -14.59 2816 |  Weber St.
2505  Brock Scholl              =  -1.36      145  |   -0.97 2564 |   -0.39 2053 |  -15.21 2848 |  Omaha
2506  Parby Kabamba             =  -1.36      125  |   -0.25 1961 |   -1.11 2696 |  -12.97 2716 |  Radford
2507  Cameron McNamee           =  -1.37      256  |   +0.63 1043 |   -1.99 3117 |   -3.97 1952 |  Dartmouth
2508  Makai Kvamme              =  -1.37      356  |   -0.38 2083 |   -0.98 2610 |  -10.77 2565 |  Western Ill.
2509  SAM.SIMMONS               =  -1.37      134  |   -0.42 2105 |   -0.95 2579 |   -5.60 2107 |  Richmond
2510  Brandon Arnold            =  -1.37      132  |   -1.56 2940 |   +0.19 1419 |  -11.19 2593 |  Marist


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Deuce Jones               =  -1.37      351  |   -0.46 2142 |   -0.90 2552 |   -2.48 1808 |  UAB
2512  Leo Beath                 =  -1.37      259  |   -0.02 1684 |   -1.35 2853 |   -8.06 2340 |  UC San Diego
2513  Rich Brisco               =  -1.37      291  |   -1.11 2667 |   -0.26 1913 |  -16.07 2894 |  Rider
2514  Daquan Davis              =  -1.38      395  |   -1.07 2633 |   -0.30 1961 |  -12.69 2695 |  LIU
2515  Steven Reynolds III       =  -1.38      222  |   -1.12 2681 |   -0.26 1906 |  -10.28 2524 |  California Baptist
2516  Carson Smith              =  -1.38      112  |   +0.54 1118 |   -1.92 3096 |  -15.39 2859 |  North Dakota St.
2517  Villiam Garcia Adsten     =  -1.38      153  |   -1.97 3096 |   +0.59  971 |  -13.34 2737 |  Maine
2518  Treysen Eaglestaff        =  -1.38      201  |   -0.12 1811 |   -1.26 2801 |   -9.43 2458 |  UC San Diego
2519  Junseok Yeo               =  -1.38      226  |   -1.89 3066 |   +0.51 1070 |   +6.75  958 |  Seattle U
2520  Cam Gillus                =  -1.39      460  |   -1.96 3091 |   +0.57  995 |   -2.16 1774 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Jaylen Cross              =  -1.39      335  |   -0.62 2277 |   -0.77 2431 |   -4.98 2048 |  Coastal Carolina
2522  Reece Hagy                =  -1.39      100  |   -0.99 2578 |   -0.40 2059 |  -11.64 2625 |  IU Indy
2523  Delyle Williams           =  -1.39      207  |   -0.64 2292 |   -0.75 2418 |  -19.92 3034 |  Jackson St.
2524  Alex Cotton               =  -1.39      262  |   -1.54 2929 |   +0.15 1453 |   -4.52 2008 |  Howard
2525  Taison Chatman            =  -1.39      292  |   -0.43 2113 |   -0.96 2591 |   -2.28 1793 |  Utah
2526  Dante Kearse              =  -1.39      266  |   +0.02 1645 |   -1.41 2892 |   -8.42 2363 |  Queens (NC)
2527  Noah Collier              =  -1.39      267  |   -0.17 1871 |   -1.22 2778 |   -5.25 2069 |  La Salle
2528  Ralfs Rudusans            =  -1.40      114  |   -1.10 2662 |   -0.30 1949 |  -10.49 2534 |  Lehigh
2529  Misha Bednostin           =  -1.40      143  |   -1.62 2966 |   +0.23 1383 |  -14.30 2798 |  Lafayette
2530  Thomas Ndong              =  -1.40      111  |   -0.16 1860 |   -1.23 2781 |   -3.32 1881 |  Saint Mary's (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Trey Moss                 =  -1.40      201  |   +0.11 1553 |   -1.51 2944 |   -7.27 2257 |  La Salle
2532  Junior Sileu              =  -1.40      106  |   -0.83 2461 |   -0.57 2231 |  -19.67 3025 |  Nicholls
2533  Samuel Hincapie           =  -1.40      332  |   -0.64 2294 |   -0.76 2426 |   -6.32 2172 |  North Dakota
2534  Symon Ghai                =  -1.41      102  |   -0.75 2395 |   -0.65 2319 |  -15.87 2882 |  Northwestern
2535  DeAndre Lewis             =  -1.41      162  |   -0.66 2317 |   -0.75 2409 |   -9.34 2446 |  Purdue Fort Wayne
2536  Abdullah Amzil            =  -1.41      199  |   -1.08 2640 |   -0.33 1987 |  -14.46 2808 |  Loyola Maryland
2537  Jamil Miller              =  -1.42      313  |   -0.92 2523 |   -0.50 2162 |  -11.98 2649 |  Eastern Wash.
2538  Jordan Cain               =  -1.42      111  |   -1.91 3075 |   +0.49 1088 |  -13.82 2766 |  Western Ill.
2539  Leroy Kelly IV            =  -1.42      335  |   -1.16 2713 |   -0.26 1909 |   -6.19 2161 |  Tarleton St.
2540  Andrew Nagy               =  -1.42      284  |   +0.10 1573 |   -1.52 2946 |   -9.39 2455 |  North Dakota St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  PJ Farmer                 =  -1.42      214  |   -0.04 1706 |   -1.38 2872 |  -11.44 2611 |  Southeast Mo. St.
2542  Travis Torain             =  -1.42      348  |   +0.18 1496 |   -1.61 2995 |  -10.47 2533 |  FDU
2543  Casey Jones               =  -1.43      138  |   -1.19 2732 |   -0.23 1886 |  -10.38 2529 |  Washington St.
2544  Miles Klapper             =  -1.43      300  |   +0.08 1587 |   -1.51 2943 |   -5.97 2140 |  Idaho
2545  N'famara Dabo             =  -1.43      302  |   -1.05 2621 |   -0.38 2031 |   -4.37 1991 |  Brown
2546  Justin McCarter           =  -1.43      221  |   -0.50 2177 |   -0.93 2567 |  -10.59 2544 |  Eastern Ky.
2547  Christian Jones           =  -1.43      371  |   -0.46 2137 |   -0.97 2598 |   -4.53 2009 |  UMass Lowell
2548  Ollie Engen               =  -1.43      511  |   -1.21 2739 |   -0.23 1876 |   -8.07 2342 |  UAlbany
2549  Cian Medley               =  -1.44      405  |   -1.13 2694 |   -0.30 1960 |   -2.69 1827 |  East Carolina
2550  Davee Flowers             =  -1.44      166  |   -0.18 1876 |   -1.27 2802 |  -15.63 2871 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Jean Paul Ndong           =  -1.45      113  |   -0.94 2537 |   -0.51 2168 |  -16.37 2905 |  UMBC
2552  Fontaine Williams, Jr.    =  -1.45      332  |   -1.05 2611 |   -0.40 2058 |  -12.59 2688 |  Southeast Mo. St.
2553  Dehrio McCaskill          =  -1.45      241  |   -0.94 2543 |   -0.50 2164 |   -8.49 2371 |  SIUE
2554  Quante Berry              =  -1.45      344  |   -0.16 1857 |   -1.29 2823 |   +1.10 1474 |  Lamar University
2555  Jaquan Johnson            =  -1.45      216  |   -0.91 2515 |   -0.54 2203 |   +6.48  989 |  Iowa St.
2556  Ace Talbert               =  -1.46      233  |   -0.99 2581 |   -0.47 2126 |  -16.01 2888 |  Gardner-Webb
2557  Jalen Kampen              =  -1.47      197  |   -0.29 2006 |   -1.17 2738 |  -10.95 2580 |  Central Mich.
2558  Yaniel Rivera             =  -1.47      292  |   -1.45 2882 |   -0.01 1661 |   -6.12 2152 |  Abilene Christian
2559  Antonio Shannon           =  -1.47      220  |   -0.26 1972 |   -1.20 2763 |   -8.61 2384 |  Grambling
2560  Gianni Cobb               =  -1.47      315  |   -1.89 3063 |   +0.42 1163 |   -8.13 2344 |  SIUE


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Hermann Koffi             =  -1.47      119  |   -0.66 2312 |   -0.81 2472 |   -8.68 2392 |  App State
2562  Oswin Erhunmwunse         =  -1.47      166  |   -0.67 2325 |   -0.80 2460 |   +0.94 1498 |  Creighton
2563  All Wright                =  -1.47      339  |   -0.52 2192 |   -0.95 2584 |   -2.51 1811 |  LMU (CA)
2564  Gabrielius Bubnys         =  -1.47      121  |   -0.75 2387 |   -0.73 2390 |   -8.03 2335 |  UT Martin
2565  Chip Brunt                =  -1.48      108  |   -1.43 2867 |   -0.05 1687 |  -23.39 3103 |  Jackson St.
2566  Max Green                 =  -1.48      273  |   -0.66 2311 |   -0.82 2482 |   -2.57 1818 |  Col. of Charleston
2567  Kam Martin                =  -1.48      359  |   -0.32 2029 |   -1.16 2731 |   -6.89 2216 |  Denver
2568  Mykolaus Ivanauskas       =  -1.48      150  |   -1.18 2729 |   -0.30 1947 |   -5.48 2091 |  NIU
2569  Deshawn Jean-Charles      =  -1.48      200  |   -0.46 2141 |   -1.02 2637 |  -15.03 2840 |  LIU
2570  Abdou Khadre Kébé         =  -1.48      392  |   -1.22 2745 |   -0.27 1919 |  -12.56 2684 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Jaden Slaughter           =  -1.48      288  |   -0.51 2186 |   -0.97 2594 |   -7.54 2283 |  Sacred Heart
2572  Edir Ortiz                =  -1.48      206  |   -0.30 2016 |   -1.18 2746 |   -9.93 2496 |  Purdue Fort Wayne
2573  Jayden Wright             =  -1.48      255  |   -0.75 2393 |   -0.73 2399 |  -16.63 2918 |  Eastern Ill.
2574  Malik Johnson             =  -1.49      114  |   -0.46 2139 |   -1.02 2639 |  -17.74 2963 |  Idaho St.
2575  Justin Payne              =  -1.49      109  |   -1.34 2818 |   -0.15 1793 |  -17.97 2970 |  Morehead St.
2576  Ethan Duncan              =  -1.49      241  |   -0.63 2283 |   -0.87 2528 |   -8.81 2401 |  California Baptist
2577  Robert Hinton             =  -1.50      317  |   -0.84 2464 |   -0.66 2326 |  -10.46 2532 |  Harvard
2578  Rashaad Williams          =  -1.50      275  |   -1.09 2652 |   -0.41 2065 |   -5.38 2084 |  Ga. Southern
2579  Kade Speckman             =  -1.50      111  |   -0.94 2535 |   -0.56 2223 |  -15.55 2868 |  Indiana St.
2580  Justin Menard             =  -1.50      248  |   -0.68 2338 |   -0.82 2479 |   -2.28 1794 |  Colorado St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Matthew Hampton           =  -1.50      313  |   -0.80 2431 |   -0.70 2367 |   +0.10 1576 |  Chattanooga
2582  Darius Kane               =  -1.51      246  |   -1.25 2764 |   -0.25 1898 |  -17.06 2940 |  N.C. Central
2583  Trey Perry                =  -1.51      349  |   -0.95 2547 |   -0.55 2216 |   -6.16 2157 |  Coastal Carolina
2584  Leandro Gysel             =  -1.51      308  |   -1.38 2840 |   -0.13 1780 |  -11.81 2640 |  Le Moyne
2585  Chris Lockett Jr.         =  -1.51      383  |   -0.28 1988 |   -1.24 2783 |   -5.87 2134 |  Jacksonville St.
2586  Ashton Williamson         =  -1.51      135  |   -0.84 2469 |   -0.67 2338 |  -12.92 2711 |  Purdue Fort Wayne
2587  Erik Oliver-Bush          =  -1.52      287  |   -2.89 3198 |   +1.37  409 |   -7.13 2240 |  New Hampshire
2588  Ross Candelino            =  -1.52      405  |   +0.09 1582 |   -1.61 2998 |   -3.02 1858 |  Fresno St.
2589  John Awoke                =  -1.52      156  |   +0.02 1644 |   -1.55 2965 |  -11.26 2599 |  Morgan St.
2590  Marcus Banks              =  -1.53      312  |   -1.15 2709 |   -0.38 2034 |  -12.02 2653 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Bobby Cannon              =  -1.54      214  |   -0.76 2403 |   -0.78 2442 |  -27.98 3163 |  Alcorn
2592  Jerry Ashley Jr.          =  -1.54      280  |   -1.20 2737 |   -0.34 1992 |   -9.52 2464 |  Navy
2593  Ebenezer Ogoh             =  -1.54      118  |   -1.05 2615 |   -0.49 2156 |  -24.46 3122 |  UMES
2594  Duane Thompson            =  -1.54      275  |   -0.80 2436 |   -0.74 2406 |   -8.89 2411 |  Bryant
2595  Omer Suljanovic           =  -1.54      131  |   -0.23 1934 |   -1.31 2841 |   -2.21 1783 |  UC Davis
2596  Ryan Abelman              =  -1.54      331  |   +0.67 1005 |   -2.22 3156 |  -13.56 2748 |  Northern Ariz.
2597  Gavin Griffiths           =  -1.55      346  |   -0.29 2007 |   -1.25 2794 |   -3.48 1901 |  Temple
2598  Mobi Ikegwuruka           =  -1.55      164  |   -0.41 2101 |   -1.14 2711 |  -10.79 2568 |  Troy
2599  Will Mortimore            =  -1.55      150  |   +0.30 1368 |   -1.85 3074 |   -7.78 2308 |  Col. of Charleston
2600  Lewis Walker              =  -1.55      155  |   +0.55 1108 |   -2.10 3135 |   -2.43 1803 |  UCF


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Ace Meeks                 =  -1.55      168  |   -1.66 2987 |   +0.11 1501 |   -2.14 1772 |  James Madison
2602  Lyndell Buckingham Jr.    =  -1.55      183  |   -0.34 2050 |   -1.22 2776 |  -20.64 3053 |  Jacksonville
2603  Ahmed Nedal Abdelrahman   =  -1.55      194  |   -0.03 1695 |   -1.53 2954 |  -21.89 3080 |  Texas Southern
2604  Bencao Vungo              =  -1.55      347  |   -1.07 2632 |   -0.48 2147 |  -20.30 3042 |  Texas Southern
2605  Eddie Placer              =  -1.55      306  |   -0.01 1678 |   -1.54 2962 |   -7.59 2288 |  North Florida
2606  Jon Carroll               =  -1.55      331  |   -1.12 2680 |   -0.43 2096 |   -2.94 1847 |  Drake
2607  Doyel Cockrill III        =  -1.56      349  |   -0.98 2568 |   -0.58 2241 |  -11.79 2637 |  Nicholls
2608  Naas Cunningham           =  -1.56      254  |   -0.62 2281 |   -0.93 2571 |   -7.70 2299 |  Jacksonville St.
2609  Reece Robinson            =  -1.56      181  |   -0.04 1707 |   -1.52 2948 |   -5.57 2103 |  North Texas
2610  Dylan Anderson            =  -1.56      127  |   -0.80 2432 |   -0.76 2420 |  -21.70 3074 |  Northern Ariz.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Carl Thompson III         =  -1.56      172  |   -0.90 2504 |   -0.67 2335 |  -10.04 2509 |  Purdue Fort Wayne
2612  Parrish Edmond, Jr.       =  -1.57      210  |   +0.25 1422 |   -1.81 3062 |   -3.63 1919 |  Siena
2613  Joe Hurlburt              =  -1.57      317  |   -0.00 1665 |   -1.56 2981 |  -12.89 2709 |  The Citadel
2614  De'Undrae Perteete        =  -1.57      189  |   -0.92 2522 |   -0.65 2314 |   -8.99 2416 |  UC Riverside
2615  Josiah Davis              =  -1.57      299  |   -1.09 2648 |   -0.48 2140 |   -5.73 2123 |  CSUN
2616  Jayden Moore              =  -1.57      240  |   -1.14 2695 |   -0.43 2094 |   -7.80 2312 |  North Dakota
2617  Robbie Long III           =  -1.57      217  |   -1.32 2806 |   -0.25 1894 |  -12.33 2664 |  Loyola Maryland
2618  Camarion Bead             =  -1.58      111  |   -1.02 2599 |   -0.55 2213 |  -15.88 2883 |  Central Ark.
2619  Zion Stanford             =  -1.58      322  |   -1.02 2600 |   -0.56 2217 |   +0.62 1531 |  Towson
2620  Lucius Gibson-Savadel     =  -1.58      303  |   -1.71 3005 |   +0.13 1477 |  -23.51 3108 |  UMES


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Quincy Allen              =  -1.59      309  |   -0.27 1981 |   -1.32 2845 |  -12.87 2707 |  Southeastern La.
2622  Antoine Shannon           =  -1.60      152  |   -0.95 2549 |   -0.64 2311 |  -14.45 2807 |  Grambling
2623  Jah'Likai King            =  -1.60      351  |   +0.47 1182 |   -2.08 3129 |   -7.48 2275 |  Little Rock
2624  David Jevtic              =  -1.60      307  |   +0.03 1634 |   -1.64 3012 |  -10.82 2570 |  FDU
2625  Joshua Ingram             =  -1.60      275  |   -0.24 1951 |   -1.36 2859 |   -5.99 2143 |  Lehigh
2626  Yesan Warren              =  -1.61      157  |   -1.17 2719 |   -0.43 2097 |  -14.76 2822 |  Southern Ind.
2627  Mike Evbagharu            =  -1.61      275  |   -0.20 1899 |   -1.41 2885 |  -13.12 2728 |  North Ala.
2628  Latif Diouf               =  -1.61      254  |   -0.56 2221 |   -1.05 2663 |   -3.63 1920 |  Kent St.
2629  Trevor Best               =  -1.61      343  |   -1.04 2607 |   -0.57 2229 |   -3.38 1888 |  East Carolina
2630  Ryan Tolliver             =  -1.61      205  |   -0.81 2445 |   -0.80 2455 |  -10.70 2558 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Gavin Welch               =  -1.61      318  |   -0.56 2225 |   -1.05 2662 |  -17.64 2957 |  Eastern Ill.
2632  EJ King                   =  -1.61       99  |   -0.33 2040 |   -1.28 2816 |  -18.36 2986 |  North Ala.
2633  Nate Guerengomba          =  -1.61      206  |   -0.06 1732 |   -1.55 2973 |  -17.66 2959 |  Quinnipiac
2634  Kyle Grill                =  -1.61      155  |   -1.90 3070 |   +0.29 1309 |   -8.53 2378 |  Bradley
2635  Adam Boyd                 =  -1.61      282  |   -1.60 2956 |   -0.01 1659 |   -3.26 1877 |  Louisiana Tech
2636  Maguire Mitchell          =  -1.61      327  |   -1.90 3069 |   +0.29 1313 |   -7.82 2316 |  Indiana St.
2637  Tycen McDaniels           =  -1.62      228  |   -0.82 2450 |   -0.80 2465 |   -9.04 2417 |  UT Arlington
2638  Dan Civello               =  -1.62      158  |   +0.01 1654 |   -1.63 3009 |   -7.84 2319 |  Dartmouth
2639  Jordan Mathews            =  -1.62      181  |   -1.29 2791 |   -0.33 1989 |  -13.50 2741 |  Saint Peter's
2640  Marcus Eaves              =  -1.62      204  |   +0.56 1102 |   -2.18 3149 |  -13.86 2770 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Eze Wali                  =  -1.63      266  |   -0.09 1781 |   -1.53 2958 |   -8.59 2382 |  West Florida
2642  Josh Pickett              =  -1.63      252  |   -1.93 3079 |   +0.30 1293 |  -13.77 2764 |  LIU
2643  Zach Matulu               =  -1.63      334  |   -0.59 2245 |   -1.04 2656 |  -10.43 2531 |  UAlbany
2644  Tom Beattie               =  -1.63      184  |   -0.07 1747 |   -1.56 2978 |   -9.77 2484 |  UC San Diego
2645  Collin Kuhl               =  -1.63      219  |   +0.60 1068 |   -2.23 3157 |  -20.47 3049 |  Stetson
2646  Veniamin Abosi            =  -1.63      181  |   -2.39 3169 |   +0.76  821 |   -0.91 1652 |  UC Davis
2647  D'Andre Harrison          =  -1.63      207  |   -0.95 2546 |   -0.68 2352 |  -15.07 2842 |  Loyola Maryland
2648  Curtis Stinson Jr.        =  -1.63      282  |   -1.33 2815 |   -0.30 1952 |  -14.52 2812 |  Cleveland St.
2649  Wyatt Triestman           =  -1.63      150  |   -1.72 3010 |   +0.09 1526 |  -13.34 2736 |  Maine
2650  Daye Kaba                 =  -1.63      104  |   -0.13 1828 |   -1.50 2935 |  -19.59 3023 |  Wagner


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Halon Rawlins             =  -1.63      241  |   -1.22 2743 |   -0.42 2079 |   -2.99 1853 |  Fairfield
2652  Jacob Huggins             =  -1.64      186  |   -0.66 2310 |   -0.98 2605 |   -6.29 2170 |  Princeton
2653  Daniil Glazkov            =  -1.64      113  |   -1.52 2920 |   -0.11 1763 |  -13.91 2772 |  Vermont
2654  Greyson Uelmen            =  -1.64      359  |   -0.17 1872 |   -1.47 2928 |   -8.83 2403 |  UNI
2655  Clayton Mpiana            =  -1.64      177  |   -0.52 2191 |   -1.12 2701 |  -16.67 2923 |  Montana
2656  Armonii Benjamin          =  -1.64      105  |   -0.80 2437 |   -0.84 2497 |  -29.87 3181 |  Southern U.
2657  Declan Ryan               =  -1.64      151  |   -0.48 2156 |   -1.17 2732 |  -18.56 2994 |  Holy Cross
2658  Malek Archie              =  -1.65      133  |   -0.96 2556 |   -0.69 2359 |  -20.48 3050 |  Lindenwood
2659  Jahki Howard              =  -1.65      311  |   +0.51 1143 |   -2.16 3144 |  -13.63 2756 |  LIU
2660  Cameron Wallace           =  -1.65      271  |   -0.09 1775 |   -1.56 2979 |   -9.70 2479 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Isaiah Campbell-Finch     =  -1.65      155  |   -0.68 2333 |   -0.97 2600 |   -8.15 2346 |  Samford
2662  Cam Estevez               =  -1.66      253  |   -1.72 3007 |   +0.06 1575 |  -21.44 3071 |  Wagner
2663  Caden Harris              =  -1.66      241  |   -0.78 2413 |   -0.88 2538 |  -13.68 2759 |  North Ala.
2664  Abdou Yadd                =  -1.67      231  |   -0.37 2068 |   -1.30 2835 |  -10.27 2523 |  Sacred Heart
2665  Stephen Williams          =  -1.67      302  |   +0.17 1506 |   -1.84 3070 |   -6.14 2154 |  South Alabama
2666  Charles Barnes            =  -1.67      216  |   -0.72 2360 |   -0.96 2586 |  -11.91 2645 |  UNC Greensboro
2667  TJ.COPE                   =  -1.67      272  |   -1.43 2868 |   -0.24 1890 |   -8.79 2399 |  Tarleton St.
2668  Amont'e Allen-Johnson     =  -1.67      346  |   -0.25 1957 |   -1.42 2897 |  -10.76 2563 |  USC Upstate
2669  Matar Diop                =  -1.68      121  |   -1.02 2598 |   -0.65 2321 |  -20.44 3048 |  Lindenwood
2670  Jeremiah Hammond          =  -1.68      211  |   +0.13 1542 |   -1.81 3061 |  -13.52 2742 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Omer Hamama               =  -1.68      162  |   -0.39 2090 |   -1.29 2826 |  -14.30 2799 |  Eastern Ky.
2672  Spencer Elliott           =  -1.69      149  |   -1.13 2689 |   -0.56 2219 |   -2.04 1764 |  UNCW
2673  Keon Mitchell             =  -1.69      145  |   -1.32 2801 |   -0.37 2027 |  -21.79 3076 |  Norfolk St.
2674  Bryce Eaton               =  -1.69      313  |   -1.90 3072 |   +0.22 1391 |   -9.32 2445 |  Saint Peter's
2675  Logan Threatt             =  -1.69      151  |   -0.60 2256 |   -1.09 2686 |  -11.99 2650 |  Denver
2676  Griffin Barrouk           =  -1.70      375  |   +0.89  839 |   -2.58 3197 |   -7.19 2244 |  Sacred Heart
2677  Clarence Payia            =  -1.70      115  |   -0.85 2479 |   -0.85 2503 |  -14.24 2794 |  Green Bay
2678  Hunter Caldwell           =  -1.70      230  |   -0.52 2187 |   -1.18 2748 |  -12.71 2697 |  Northern Colo.
2679  Tyrese Lacey              =  -1.70      222  |   -0.50 2178 |   -1.20 2759 |   -9.10 2422 |  Little Rock
2680  Nassim Mashhour           =  -1.70      410  |   +0.27 1400 |   -1.97 3113 |  -18.00 2971 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Sublime Gbiegba           =  -1.70      201  |   -0.25 1960 |   -1.45 2918 |   -9.20 2430 |  Vermont
2682  Isaiah Alexander          =  -1.70      332  |   -0.53 2202 |   -1.17 2735 |   -6.92 2220 |  West Florida
2683  Andre Ngomabie            =  -1.70      162  |   -1.11 2672 |   -0.59 2253 |  -11.91 2644 |  South Carolina St.
2684  Justin Redmond            =  -1.71      344  |   -0.53 2197 |   -1.18 2744 |  -12.55 2682 |  West Ga.
2685  Fazl Oshodi               =  -1.72      178  |   -0.68 2332 |   -1.04 2652 |   -4.23 1982 |  Marshall
2686  Samu Adler                =  -1.72      257  |   -1.69 2994 |   -0.03 1674 |   +1.57 1435 |  Butler
2687  Derek Edmond              =  -1.72      366  |   -1.72 3012 |   +0.00 1636 |  -10.84 2571 |  USC Upstate
2688  Bo Aldridge               =  -1.72      329  |   +0.35 1311 |   -2.07 3128 |  -11.52 2617 |  East Texas A&M
2689  Michael Parrotta          =  -1.72      166  |   -1.32 2803 |   -0.41 2066 |  -15.79 2881 |  Quinnipiac
2690  Trey Simpson              =  -1.72      150  |   -1.56 2941 |   -0.16 1806 |   -7.97 2330 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Semaj Carter              =  -1.73      118  |   -1.13 2692 |   -0.60 2261 |  -19.71 3028 |  Montana
2692  Rokas Zilys               =  -1.73      204  |   -0.29 1999 |   -1.44 2909 |   -7.94 2327 |  VMI
2693  Ismail Habib              =  -1.73      398  |   -1.22 2744 |   -0.52 2174 |  -14.49 2809 |  UIW
2694  Yvens Paul                =  -1.73      188  |   -0.69 2345 |   -1.04 2660 |  -15.00 2836 |  Eastern Ky.
2695  Ziyade Ndancky            =  -1.74      220  |   -0.54 2207 |   -1.20 2762 |  -18.03 2972 |  ULM
2696  Jalen Calloway            =  -1.74      280  |   -0.45 2127 |   -1.29 2829 |  -16.28 2903 |  Eastern Ill.
2697  Joven Dulay               =  -1.75      147  |   -0.46 2132 |   -1.29 2828 |  -15.71 2876 |  Idaho St.
2698  Jaylen Peterson           =  -1.75      339  |   -1.08 2644 |   -0.67 2332 |   -9.61 2473 |  Presbyterian
2699  Damarion Bonds            =  -1.75      215  |   -0.94 2536 |   -0.81 2475 |  -21.02 3060 |  Alabama St.
2700  Kyrell Shaw               =  -1.75      161  |   -0.24 1946 |   -1.51 2941 |  -14.15 2790 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Kenneth Chime             =  -1.75      344  |   -0.32 2034 |   -1.43 2900 |  -13.59 2752 |  West Ga.
2702  Darius Carr               =  -1.75      143  |   -1.45 2881 |   -0.30 1956 |  -12.57 2686 |  UTRGV
2703  Drew Harris               =  -1.76      319  |   -1.36 2823 |   -0.40 2060 |   -4.27 1985 |  Howard
2704  Jaylen Robinson           =  -1.76      296  |   -0.63 2284 |   -1.13 2705 |   -6.74 2201 |  Sacred Heart
2705  Gio Sanford               =  -1.76      241  |   -1.52 2921 |   -0.23 1885 |  -13.98 2778 |  Southeastern La.
2706  Trey Pettigrew            =  -1.76      138  |   -1.73 3016 |   -0.03 1672 |  -18.56 2993 |  Morgan St.
2707  David Simonovic           =  -1.77      213  |   -0.20 1901 |   -1.57 2983 |   -8.15 2345 |  Drexel
2708  Vophcy Prophete           =  -1.77      209  |   -0.54 2203 |   -1.23 2780 |  -15.04 2841 |  FDU
2709  Tamaje Izuagbe            =  -1.77      152  |   -0.22 1919 |   -1.55 2972 |   -9.27 2442 |  Purdue Fort Wayne
2710  Kayden Fish               =  -1.77      144  |   -0.30 2018 |   -1.46 2926 |   -8.94 2414 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Jaylen Wharton            =  -1.77      127  |   -0.93 2534 |   -0.84 2494 |  -30.04 3183 |  Prairie View
2712  David Burnett             =  -1.78      320  |   -1.10 2659 |   -0.68 2348 |  -10.84 2574 |  Navy
2713  James Graham              =  -1.78      303  |   -1.18 2726 |   -0.60 2266 |   -9.35 2450 |  Alabama A&M
2714  Sean Griffin              =  -1.78      149  |   -0.74 2383 |   -1.04 2651 |  -14.31 2800 |  Navy
2715  T'Johnn Brown             =  -1.78      136  |   -0.91 2512 |   -0.87 2531 |  -12.11 2657 |  UTRGV
2716  Fidel Rotta               =  -1.78      260  |   -0.16 1855 |   -1.63 3008 |   -9.26 2439 |  Niagara
2717  Mohamed Diakite           =  -1.79      389  |   +0.17 1504 |   -1.95 3107 |  -10.97 2584 |  East Texas A&M
2718  Arman Madi                =  -1.79      146  |   -1.40 2849 |   -0.39 2045 |  -13.69 2761 |  Sacramento St.
2719  Cole Edelen               =  -1.79      140  |   -1.80 3036 |   +0.01 1627 |   -4.58 2012 |  Fairfield
2720  Bobby Montgomery Jr.      =  -1.79      234  |   -2.22 3146 |   +0.43 1153 |   -6.84 2211 |  Binghamton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  K'Jei Parker              =  -1.79      180  |   -1.50 2912 |   -0.29 1941 |   -9.74 2481 |  Ball St.
2722  Vinny Sigona              =  -1.80      239  |   -0.61 2269 |   -1.18 2750 |  -18.43 2988 |  Canisius
2723  Jordan Blair              =  -1.80      139  |   -2.16 3137 |   +0.36 1219 |  -16.19 2900 |  Missouri St.
2724  Jayden Thomas             =  -1.80      195  |   -0.62 2274 |   -1.19 2753 |  -17.94 2969 |  UIW
2725  Sadiku Ibine Ayo          =  -1.80      216  |   -0.70 2353 |   -1.10 2689 |   -8.54 2379 |  Iona
2726  Christian Winborne        =  -1.81      199  |   -0.38 2076 |   -1.43 2899 |  -12.40 2671 |  Nicholls
2727  Aidan Losiewicz           =  -1.81      165  |   -0.23 1933 |   -1.58 2986 |  -15.01 2838 |  New Haven
2728  Anastasios Rozakeas       =  -1.81      161  |   -2.00 3103 |   +0.20 1412 |  -16.95 2937 |  Mount St. Mary's
2729  William Kassi             =  -1.81      149  |   -0.16 1861 |   -1.64 3019 |  -23.36 3101 |  Oakland
2730  JaJuan Nicholls           =  -1.81      203  |   -1.48 2897 |   -0.33 1986 |  -15.37 2858 |  Southern Utah


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Makhi Myles               =  -1.81      188  |   +0.23 1451 |   -2.04 3125 |  -21.56 3072 |  Stetson
2732  Luke Hunger               =  -1.81      213  |   -0.03 1696 |   -1.79 3054 |   +1.83 1411 |  Boston College
2733  Ben Eisendrath            =  -1.82      292  |   -1.05 2614 |   -0.77 2440 |  -10.97 2583 |  Harvard
2734  Gustav Knudsen            =  -1.83      307  |   -1.54 2926 |   -0.29 1940 |   -0.52 1631 |  San Francisco
2735  Ahmad Torrence            =  -1.83      130  |   -1.52 2919 |   -0.31 1965 |  -20.65 3054 |  Norfolk St.
2736  Alex Chaikin              =  -1.83      174  |   +0.82  893 |   -2.65 3200 |  -12.63 2693 |  UC San Diego
2737  Daniel Johnson            =  -1.84      285  |   -0.39 2092 |   -1.45 2916 |  -16.72 2927 |  Bethune-Cookman
2738  Malik Olafioye            =  -1.84      162  |   -1.23 2753 |   -0.61 2283 |  -16.58 2914 |  Chicago St.
2739  DaJohn Craig              =  -1.85      139  |   -1.04 2606 |   -0.81 2473 |  -12.57 2685 |  Coastal Carolina
2740  Andrew Crawford           =  -1.85      275  |   -1.00 2582 |   -0.85 2510 |  -13.43 2740 |  Northern Colo.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Jamari Piercy             =  -1.85      257  |   -1.62 2965 |   -0.23 1882 |  -18.66 2997 |  Coppin St.
2742  Jayden Williams           =  -1.86      349  |   -1.58 2946 |   -0.28 1928 |  -12.60 2689 |  Bucknell
2743  Isaiah Dorceus            =  -1.86      180  |   -1.09 2647 |   -0.77 2435 |  -20.04 3038 |  Milwaukee
2744  Andrej Acimovic           =  -1.86      219  |   -0.59 2250 |   -1.27 2804 |  -13.69 2760 |  Missouri St.
2745  Cameron Simpson           =  -1.86      165  |   -1.31 2796 |   -0.55 2214 |  -17.42 2949 |  Nicholls
2746  Jackson Furman            =  -1.86      330  |   -0.60 2251 |   -1.27 2803 |  -12.99 2720 |  Southeastern La.
2747  Dylan Warlick             =  -1.87      387  |   -0.36 2064 |   -1.51 2940 |  -15.76 2879 |  Weber St.
2748  Gavin Headings            =  -1.87      144  |   -0.35 2058 |   -1.52 2950 |  -18.35 2985 |  Cleveland St.
2749  Noah Shelby               =  -1.87      313  |   +0.06 1606 |   -1.94 3102 |   -7.36 2265 |  UT Arlington
2750  Cam Ryans                 =  -1.88      333  |   -1.20 2735 |   -0.68 2350 |   -7.55 2285 |  Austin Peay


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Marcus Hall               =  -1.88      420  |   +0.36 1303 |   -2.24 3160 |   -6.13 2153 |  Green Bay
2752  Zion Wilburn              =  -1.88      153  |   -0.94 2539 |   -0.94 2575 |   -6.87 2213 |  Georgia St.
2753  Wilguens Junior Exacte    =  -1.89      355  |   -0.98 2570 |   -0.91 2554 |  -14.21 2793 |  Mount St. Mary's
2754  DJ Daniel                 =  -1.89      175  |   -1.07 2635 |   -0.81 2478 |  -16.63 2917 |  Gardner-Webb
2755  Rayzhon Bergersen         =  -1.89      160  |   -1.44 2872 |   -0.45 2112 |   +0.17 1569 |  Boise St.
2756  Jordyn Buchanan           =  -1.89      199  |   -1.66 2986 |   -0.23 1879 |   -7.42 2268 |  East Carolina
2757  Jeremy Nyakundi           =  -1.90      104  |   -1.48 2900 |   -0.41 2074 |  -35.05 3205 |  Ark.-Pine Bluff
2758  Jacob Wassler             =  -1.90      305  |   -0.08 1758 |   -1.82 3064 |   -9.76 2483 |  Bellarmine
2759  Jasteven Walker           =  -1.90      134  |   -1.73 3015 |   -0.17 1814 |  -24.84 3129 |  Alabama St.
2760  Jacob Daniels             =  -1.90      308  |   -0.64 2297 |   -1.26 2798 |   -7.87 2320 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Xavier Abreu              =  -1.91      242  |   -0.75 2392 |   -1.16 2726 |   -4.66 2015 |  Col. of Charleston
2762  Jake Lemelman             =  -1.91      442  |   -0.55 2213 |   -1.36 2858 |  -13.04 2723 |  Mercyhurst
2763  Mason Porter-Brown        =  -1.91      199  |   -1.11 2670 |   -0.80 2462 |   -9.25 2438 |  Fla. Atlantic
2764  Wyatt Nausadis            =  -1.91      235  |   -1.29 2786 |   -0.63 2293 |   -7.66 2296 |  American
2765  Max Gaspa                 =  -1.92      245  |   -1.12 2677 |   -0.80 2459 |   -8.32 2356 |  Bradley
2766  Phoenix Gill              =  -1.92      253  |   -1.48 2901 |   -0.44 2105 |   -9.16 2429 |  Northwestern
2767  Kevin McCarthy            =  -1.93      204  |   -0.06 1740 |   -1.86 3079 |  -15.26 2852 |  Army West Point
2768  Tanner Cuff               =  -1.93      201  |   -1.21 2740 |   -0.72 2386 |   -3.18 1871 |  Hawaii
2769  Christian Matos           =  -1.93      147  |   -0.65 2303 |   -1.29 2821 |   -7.42 2269 |  Chattanooga
2770  Ezenwa Nwakamma           =  -1.93      197  |   -0.56 2231 |   -1.37 2865 |  -15.59 2869 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Emil Skytta               =  -1.94      155  |   -1.64 2973 |   -0.30 1954 |  -12.11 2656 |  Portland St.
2772  Darrion Baker             =  -1.94      219  |   -1.53 2924 |   -0.41 2072 |  -10.78 2566 |  SIUE
2773  Lohan Stephane Djiya      =  -1.95      170  |   -1.74 3019 |   -0.21 1852 |  -19.08 3009 |  Chicago St.
2774  Daylon Dickerson          =  -1.95      255  |   -0.98 2571 |   -0.97 2595 |   -9.65 2476 |  West Florida
2775  Isaiah Griffin            =  -1.95      322  |   -1.22 2750 |   -0.73 2394 |  -21.84 3079 |  UMES
2776  Caleb Crawford            =  -1.95      206  |   -0.49 2166 |   -1.46 2923 |  -11.67 2630 |  Maine
2777  Jalyn Patterson           =  -1.95      352  |   -2.15 3134 |   +0.19 1416 |  -12.18 2660 |  USC Upstate
2778  Ty Tabales                =  -1.95      242  |   -0.60 2258 |   -1.35 2854 |  -10.79 2567 |  Bryant
2779  Isaiah Barganier          =  -1.95      146  |   -1.67 2988 |   -0.29 1939 |  -25.41 3142 |  Alabama St.
2780  Will Fowler               =  -1.96      168  |   -1.78 3029 |   -0.17 1819 |  -18.28 2981 |  Canisius


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Nedas Cholevinskas        =  -1.96      106  |   -1.12 2682 |   -0.84 2496 |  -18.97 3007 |  Quinnipiac
2782  Keith Richard             =  -1.97      334  |   -1.69 2993 |   -0.28 1933 |  -12.81 2703 |  Morgan St.
2783  Mazi Mosley               =  -1.97      352  |   -1.41 2851 |   -0.57 2228 |   -3.46 1898 |  LMU (CA)
2784  Nathan Amoran             =  -1.97      270  |   -1.57 2943 |   -0.40 2064 |  -15.02 2839 |  Idaho St.
2785  Cam Amboree               =  -1.97      219  |   +0.17 1501 |   -2.15 3143 |  -24.98 3132 |  Southern U.
2786  Malachi Brown             =  -1.97      239  |   -1.62 2964 |   -0.35 2010 |  -13.95 2775 |  Western Caro.
2787  Ace Flagg                 =  -1.98      366  |   -1.60 2954 |   -0.38 2036 |  -10.59 2545 |  Maine
2788  Aaron Bliss               =  -1.98      124  |   -0.70 2350 |   -1.28 2819 |  -19.71 3030 |  Utah Tech
2789  Micah Davis               =  -1.98       99  |   -0.95 2545 |   -1.03 2646 |  -28.28 3165 |  Winthrop
2790  Brandon McCreesh          =  -1.98      382  |   -1.65 2980 |   -0.32 1976 |  -16.65 2921 |  UIW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Kevin Stubblefield Jr     =  -1.98      251  |   -2.26 3151 |   +0.28 1323 |  -12.93 2713 |  Missouri St.
2792  Ky Pernell                =  -1.98      124  |   -0.42 2109 |   -1.56 2977 |   +0.93 1499 |  Texas St.
2793  Tsvet Sotirov             =  -1.99      117  |   -0.87 2493 |   -1.11 2698 |  -14.03 2781 |  Ga. Southern
2794  Riley Fox                 =  -1.99      325  |   -1.48 2895 |   -0.51 2169 |   -9.20 2431 |  Yale
2795  Jael Martin               =  -1.99      215  |   -1.05 2613 |   -0.94 2574 |   -8.62 2386 |  CSUN
2796  Duor Duor                 =  -1.99      236  |   -1.12 2675 |   -0.87 2533 |  -18.67 2998 |  N.C. Central
2797  Jaden Vance               =  -1.99      135  |   -0.39 2088 |   -1.60 2994 |  -15.71 2877 |  UC San Diego
2798  Finley Sheridan           =  -1.99      106  |   -1.44 2873 |   -0.55 2211 |  -26.29 3149 |  Stetson
2799  Xander Wedlow             =  -2.00      157  |   -1.62 2967 |   -0.37 2025 |  -23.96 3116 |  Texas Southern
2800  Dionte Neal               =  -2.00      327  |   -0.35 2059 |   -1.64 3016 |  -11.24 2598 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Cristian Sanon            =  -2.00      324  |   -1.16 2712 |   -0.84 2493 |  -16.94 2936 |  N.C. Central
2802  Isaac Johnson             =  -2.00      163  |   -1.37 2836 |   -0.63 2295 |   -9.56 2467 |  Manhattan
2803  Caleb Cameron             =  -2.00      348  |   -1.00 2584 |   -1.00 2623 |  -24.37 3121 |  Mississippi Val.
2804  Greg Grays Jr.            =  -2.01      133  |   -0.97 2567 |   -1.04 2650 |  -21.76 3075 |  Detroit Mercy
2805  Qadir Martin              =  -2.01      168  |   -0.66 2309 |   -1.35 2857 |   -8.30 2355 |  Fairfield
2806  Petar Ivancic             =  -2.01      136  |   -1.65 2979 |   -0.36 2015 |   -7.08 2233 |  CSU Bakersfield
2807  Daeshun Ruffin            =  -2.01      244  |   -1.83 3046 |   -0.18 1824 |  -26.78 3157 |  Jackson St.
2808  Raysean Johnson           =  -2.01      143  |   -1.37 2837 |   -0.64 2304 |  -18.62 2995 |  FDU
2809  Kedrick Osby              =  -2.02      309  |   -0.84 2471 |   -1.18 2745 |  -13.78 2765 |  LSU New Orleans
2810  Ladji Dembele             =  -2.02      196  |   -0.24 1947 |   -1.78 3053 |  -12.54 2681 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Tanner Thomas             =  -2.03      307  |   -1.42 2859 |   -0.60 2270 |  -10.54 2536 |  Hofstra
2812  Kyle Morgan               =  -2.03      250  |   -0.82 2454 |   -1.20 2768 |  -13.93 2773 |  Winthrop
2813  Seth Brown                =  -2.03      286  |   -1.50 2910 |   -0.53 2197 |  -17.79 2964 |  Gardner-Webb
2814  Cole Kirouac              =  -2.03      140  |   -1.77 3026 |   -0.26 1910 |   -6.26 2168 |  Georgia Tech
2815  Kaden Brown               =  -2.03      300  |   -1.95 3088 |   -0.08 1723 |  -12.79 2701 |  Southern Ind.
2816  Levi Beckwith             =  -2.04      248  |   -1.50 2909 |   -0.54 2204 |  -24.16 3119 |  UMES
2817  Vasean Allette            =  -2.04      247  |   -1.16 2715 |   -0.88 2535 |  -16.06 2891 |  LIU
2818  Macarhy Morris            =  -2.04      366  |   -0.79 2424 |   -1.25 2792 |  -14.55 2814 |  Idaho St.
2819  Quaran McPherson          =  -2.05      183  |   -1.15 2705 |   -0.90 2550 |  -18.85 3004 |  ULM
2820  Jalen StClair             =  -2.05      146  |   -1.62 2963 |   -0.43 2091 |  -11.21 2596 |  Delaware St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Mike Loughnane            =  -2.05      398  |   -0.51 2185 |   -1.54 2959 |   -5.78 2126 |  Northeastern
2822  Andre Wright Jr.          =  -2.06      399  |   -0.61 2271 |   -1.44 2914 |   -6.73 2199 |  Campbell
2823  Tim Walker                =  -2.06      251  |   -1.89 3067 |   -0.17 1818 |  -13.86 2768 |  New Haven
2824  Desmond Williams          =  -2.06      114  |   -1.37 2835 |   -0.69 2362 |  -13.58 2750 |  South Alabama
2825  Redd Thompson Jr.         =  -2.07      403  |   -1.11 2666 |   -0.96 2588 |  -13.61 2755 |  Mount St. Mary's
2826  David Simon               =  -2.07      157  |   -1.15 2700 |   -0.92 2560 |  -19.49 3020 |  West Ga.
2827  KJ Greene                 =  -2.07      393  |   -0.68 2336 |   -1.39 2875 |   -2.00 1759 |  Tulane
2828  Sayed Sayed               =  -2.08      142  |   -2.55 3180 |   +0.47 1108 |  -24.53 3124 |  Texas Southern
2829  Xinyi Li                  =  -2.08      119  |   -1.08 2639 |   -1.00 2625 |  -23.49 3107 |  LIU
2830  Jon Mani                  =  -2.09      285  |   -2.01 3104 |   -0.07 1711 |  -12.44 2675 |  UNC Greensboro


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Kaleb Myers               =  -2.09       99  |   -1.60 2957 |   -0.49 2149 |  -21.34 3068 |  New Hampshire
2832  Christian Thompson        =  -2.09      160  |   -1.83 3043 |   -0.27 1916 |  -17.20 2944 |  Missouri St.
2833  Miles Rose                =  -2.10      217  |   +0.85  873 |   -2.95 3214 |  -11.17 2592 |  UAlbany
2834  Austin Ball               =  -2.11      231  |   -1.71 3003 |   -0.40 2056 |  -13.00 2721 |  Eastern Ky.
2835  Chris Tshibola            =  -2.11      252  |   -1.64 2972 |   -0.47 2130 |   -7.49 2277 |  Lehigh
2836  Isaac Ondekane            =  -2.11      245  |   -0.73 2373 |   -1.38 2869 |  -14.84 2830 |  Omaha
2837  Emmett Marquardt          =  -2.11      283  |   -1.48 2896 |   -0.63 2297 |  -14.03 2782 |  Eastern Wash.
2838  Chol Machot               =  -2.11      151  |   -1.79 3031 |   -0.32 1968 |   -2.94 1848 |  Georgetown
2839  Jaxon Olvera              =  -2.12      378  |   -1.25 2765 |   -0.87 2526 |   -8.44 2365 |  Portland
2840  Dylan Veillette           =  -2.12      116  |   -0.85 2475 |   -1.27 2811 |  -17.50 2953 |  Merrimack


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Elijah Crispin            =  -2.12      125  |   -2.29 3156 |   +0.17 1441 |  -20.71 3058 |  Bryant
2842  Daniel Michelini-Jackson  =  -2.12      317  |   -1.09 2651 |   -1.03 2647 |   -8.43 2364 |  A&M-Corpus Christi
2843  Jess Esso Essis           =  -2.13      275  |   -1.59 2952 |   -0.53 2198 |  -13.37 2739 |  Cal Poly
2844  Jasiah Cannady            =  -2.13      326  |   -1.70 2999 |   -0.43 2088 |   -6.75 2202 |  UMass Lowell
2845  Rontavious Blackshear     =  -2.13      151  |   -1.27 2776 |   -0.86 2516 |  -15.11 2844 |  Niagara
2846  Je'kel Cotton             =  -2.13      126  |   +0.05 1621 |   -2.18 3147 |  -22.76 3094 |  Detroit Mercy
2847  Iker Garmendia            =  -2.13      168  |   -1.52 2916 |   -0.62 2286 |  -13.08 2725 |  Elon
2848  Marquintez Dixon          =  -2.14      148  |   -1.12 2679 |   -1.02 2634 |  -24.80 3128 |  Alabama St.
2849  Truman Byrne              =  -2.14      300  |   -0.76 2401 |   -1.38 2870 |  -14.66 2820 |  Lipscomb
2850  Connor Dick               =  -2.14      104  |   -1.62 2962 |   -0.52 2183 |  -24.22 3120 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Rajan Roberts             =  -2.15      158  |   -0.68 2339 |   -1.47 2927 |   -4.12 1967 |  Valparaiso
2852  Jayden Joseph             =  -2.15      174  |   -1.76 3024 |   -0.39 2050 |  -25.07 3136 |  Florida A&M
2853  Diego Roman               =  -2.15      237  |   -1.61 2959 |   -0.54 2206 |   -8.83 2404 |  South Alabama
2854  Kaden Rickard             =  -2.15      157  |   -1.11 2665 |   -1.05 2661 |   -5.29 2074 |  Kennesaw St.
2855  Josh Dixon                =  -2.15      230  |   +0.41 1251 |   -2.56 3194 |   -8.41 2362 |  Ga. Southern
2856  Landren Blocker           =  -2.16      165  |   -1.47 2887 |   -0.69 2360 |  -19.71 3029 |  Southeast Mo. St.
2857  KJ Tenner                 =  -2.17      345  |   -0.60 2260 |   -1.56 2980 |   -7.32 2261 |  UTSA
2858  Jaden Zimmerman           =  -2.17      155  |   -0.62 2276 |   -1.55 2967 |   -3.92 1948 |  Grand Canyon
2859  Marcus Wilson             =  -2.17      242  |   -1.28 2783 |   -0.88 2542 |  -12.42 2673 |  Sacramento St.
2860  Chris Arias               =  -2.17      271  |   -0.26 1971 |   -1.90 3091 |   -9.66 2477 |  Wofford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Jamias Ferere             =  -2.17      201  |   +0.48 1172 |   -2.65 3199 |  -19.42 3017 |  Gardner-Webb
2862  Aleksa Ristic             =  -2.17      187  |   -0.75 2389 |   -1.42 2895 |   -9.96 2502 |  Belmont
2863  Collin Tanner             =  -2.17      134  |   -1.19 2730 |   -0.99 2613 |   -7.70 2300 |  Richmond
2864  Oliver Spence             =  -2.18      137  |   -0.87 2494 |   -1.30 2834 |  -20.33 3044 |  Morgan St.
2865  Niko Bundalo              =  -2.18      195  |   -0.90 2508 |   -1.27 2812 |  -12.97 2717 |  UT Arlington
2866  Dom Clay                  =  -2.18      221  |   -2.00 3102 |   -0.18 1820 |  -13.95 2776 |  Lindenwood
2867  Brett Wright              =  -2.18      192  |   -0.36 2067 |   -1.82 3063 |  -13.02 2722 |  Long Beach St.
2868  Darren Williams           =  -2.18      286  |   -1.70 3000 |   -0.48 2139 |   -6.77 2205 |  FGCU
2869  Isaiah Coleman            =  -2.19      190  |   +0.05 1617 |   -2.23 3159 |  -10.56 2539 |  UTSA
2870  Jordan Wright             =  -2.19      101  |   -1.89 3064 |   -0.30 1955 |  -12.60 2690 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Baasil Saunders           =  -2.19      258  |   -2.32 3159 |   +0.13 1479 |  -19.49 3021 |  Coppin St.
2872  Cayden Ward               =  -2.20      180  |   -0.35 2055 |   -1.85 3073 |  -18.74 3000 |  Cal Poly
2873  Danilo Jovanovich         =  -2.20      371  |   +0.29 1373 |   -2.50 3189 |  -16.00 2887 |  Milwaukee
2874  Keith McKnight            =  -2.20      374  |   -0.60 2255 |   -1.61 2997 |  -12.57 2687 |  Quinnipiac
2875  Mark Lavrenov             =  -2.21      241  |   -1.96 3092 |   -0.25 1895 |  -12.10 2655 |  New Mexico St.
2876  Tyler Mrus                =  -2.21      321  |   -0.69 2344 |   -1.52 2949 |  -13.30 2735 |  The Citadel
2877  Corey Caulker             =  -2.22      292  |   -0.42 2111 |   -1.79 3057 |   -4.21 1980 |  FIU
2878  Ty Bevins                 =  -2.22      304  |   -0.29 2008 |   -1.92 3099 |  -17.67 2960 |  Rider
2879  Zoumana Traore            =  -2.22      303  |   -3.27 3213 |   +1.05  612 |  -13.54 2744 |  New Haven
2880  Hussain Williams          =  -2.22      248  |   -1.44 2870 |   -0.78 2446 |  -19.34 3014 |  Coppin St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Mason Blackwood           =  -2.22      186  |   -0.92 2519 |   -1.31 2837 |   -4.03 1957 |  St. Bonaventure
2882  Dywane Chess              =  -2.22      290  |   -1.43 2863 |   -0.80 2457 |   -9.35 2447 |  Marist
2883  Sean Morgan               =  -2.23      217  |   -0.18 1884 |   -2.04 3127 |  -20.70 3056 |  Stetson
2884  Yakhya Diop               =  -2.23      266  |   -1.59 2951 |   -0.64 2300 |  -14.30 2797 |  Mount St. Mary's
2885  Josh Smith                =  -2.23      164  |   -0.67 2329 |   -1.56 2975 |   -3.82 1941 |  Duquesne
2886  Nasir Mann                =  -2.23      549  |   +0.48 1176 |   -2.71 3203 |   -5.85 2133 |  Queens (NC)
2887  Kam Wylie                 =  -2.23      144  |   -1.28 2785 |   -0.95 2581 |  -23.19 3098 |  Rider
2888  Justas Stonkus            =  -2.23      297  |   -0.29 2000 |   -1.94 3104 |   -9.71 2480 |  California Baptist
2889  Warren Marshall IV        =  -2.23      294  |   -0.41 2100 |   -1.83 3065 |  -18.84 3003 |  Oakland
2890  Brady Loughlin            =  -2.24      292  |   -1.45 2876 |   -0.79 2450 |   -6.44 2180 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Tre Norman                =  -2.24      356  |   -0.97 2561 |   -1.27 2810 |  -17.57 2955 |  Milwaukee
2892  Tameron Ferguson          =  -2.24      391  |   -0.05 1717 |   -2.19 3150 |   +3.12 1300 |  Arkansas St.
2893  Keziah Ekissi             =  -2.24      234  |   -1.06 2625 |   -1.18 2747 |   -7.61 2290 |  CSUN
2894  Atuka Bakhtadze           =  -2.24      206  |   -0.85 2477 |   -1.39 2877 |   -7.23 2253 |  Kansas City
2895  Cal Furnish               =  -2.24      289  |   -0.88 2496 |   -1.37 2864 |  -10.74 2561 |  Oral Roberts
2896  Brendan Johnson           =  -2.24      438  |   -1.32 2802 |   -0.93 2568 |  -18.26 2980 |  Coppin St.
2897  Tyler Ringgold            =  -2.25      289  |   -0.15 1849 |   -2.09 3133 |   -4.19 1977 |  Tulane
2898  Bradley Ballinger         =  -2.25      103  |   -0.33 2039 |   -1.92 3098 |  -21.82 3077 |  New Haven
2899  Samuele Miccoli           =  -2.25      381  |   -1.27 2772 |   -0.98 2604 |   -7.23 2252 |  Niagara
2900  Akira Jacobs              =  -2.26      234  |   -0.71 2356 |   -1.55 2968 |   -1.79 1730 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Mason Abittan             =  -2.26      295  |   -0.59 2242 |   -1.67 3028 |  -15.51 2866 |  Weber St.
2902  Trevor Hennig             =  -2.26      231  |   -1.25 2762 |   -1.02 2635 |   -5.57 2105 |  ETSU
2903  Davis Bynum               =  -2.26      169  |   -1.54 2927 |   -0.73 2389 |  -28.51 3167 |  Prairie View
2904  Justyn Fernandez          =  -2.26      243  |   -1.43 2865 |   -0.84 2492 |   -5.58 2106 |  UAB
2905  Rocco Awad                =  -2.26      230  |   -2.67 3189 |   +0.41 1169 |  -16.99 2938 |  NJIT
2906  Taj Bryant                =  -2.27      259  |   -2.84 3196 |   +0.57  993 |  -21.07 3062 |  Wagner
2907  Coen Collier              =  -2.27      187  |   -2.49 3175 |   +0.22 1388 |  -15.67 2874 |  USC Upstate
2908  Jack Sullivan             =  -2.27      260  |   -1.03 2601 |   -1.24 2788 |  -11.66 2629 |  Yale
2909  U-Mier Graham             =  -2.27      376  |   -1.79 3030 |   -0.48 2143 |  -11.58 2622 |  UAlbany
2910  Dylan Rowe                =  -2.27      194  |   -0.84 2462 |   -1.44 2904 |  -15.00 2837 |  Missouri St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Damien King               =  -2.28      219  |   -2.05 3115 |   -0.23 1880 |  -17.16 2943 |  Le Moyne
2912  Elijah Kelly              =  -2.28      205  |   -2.18 3140 |   -0.10 1741 |   -8.87 2407 |  Longwood
2913  Jalen Griffith            =  -2.28      161  |   -1.47 2893 |   -0.81 2469 |  -19.69 3026 |  Eastern Wash.
2914  Sano Rutatika             =  -2.28      246  |   -0.49 2167 |   -1.79 3055 |  -10.96 2581 |  West Florida
2915  Kameron Tinsley           =  -2.28      290  |   -0.66 2316 |   -1.62 3005 |   -5.89 2135 |  IU Indy
2916  Zion Pipkin               =  -2.29      250  |   -1.58 2947 |   -0.70 2369 |  -10.87 2575 |  Sam Houston
2917  Eddrin Bronson            =  -2.29      266  |   -1.42 2858 |   -0.87 2527 |  -13.36 2738 |  The Citadel
2918  Hunter Adam               =  -2.29      416  |   -1.04 2608 |   -1.25 2793 |   -8.29 2352 |  Portland
2919  Shay Stephens             =  -2.29      255  |   -0.91 2513 |   -1.38 2873 |  -15.35 2856 |  Western Ill.
2920  Nasir Whitlock            =  -2.30      268  |   -1.12 2686 |   -1.17 2739 |   -3.71 1935 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Jaxson Whitaker           =  -2.30      295  |   +0.10 1566 |   -2.41 3176 |  -12.16 2658 |  Central Mich.
2922  Damone King               =  -2.30      270  |   -0.91 2511 |   -1.39 2882 |  -12.40 2670 |  Eastern Ky.
2923  Rocco Lamuno              =  -2.30      352  |   -1.59 2950 |   -0.72 2379 |  -12.98 2719 |  Bucknell
2924  Ja'Corey Robinson         =  -2.30      239  |   -2.19 3144 |   -0.11 1756 |  -14.77 2823 |  Radford
2925  Cameron Johnson           =  -2.31      281  |   -2.37 3167 |   +0.06 1573 |  -16.07 2893 |  Mercyhurst
2926  Anthony Breland           =  -2.32      184  |   -1.04 2609 |   -1.28 2813 |  -18.29 2982 |  Southern Utah
2927  Cham Okey                 =  -2.32      291  |   -0.67 2327 |   -1.65 3023 |  -14.42 2806 |  LSU New Orleans
2928  Armani Mighty             =  -2.33      109  |   -2.03 3109 |   -0.30 1946 |   -1.08 1669 |  Pittsburgh
2929  Xander Alarie             =  -2.33      199  |   -1.33 2813 |   -1.00 2620 |  -10.67 2554 |  Bradley
2930  JJ Starling               =  -2.33      316  |   -1.66 2982 |   -0.67 2340 |   -8.82 2402 |  Buffalo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Marsai Mason              =  -2.33      259  |   -2.33 3162 |   +0.00 1640 |  -13.61 2754 |  Lindenwood
2932  Haki Muhammad II          =  -2.33      109  |   -0.81 2438 |   -1.52 2952 |  -26.44 3150 |  Southeastern La.
2933  Nick Richart              =  -2.33      146  |   -0.72 2364 |   -1.61 2999 |  -14.51 2811 |  California Baptist
2934  Caleb Middleton           =  -2.33      174  |   +0.14 1535 |   -2.47 3187 |  -13.26 2734 |  Coastal Carolina
2935  Narit Chotikavanic        =  -2.34      313  |   -0.86 2481 |   -1.48 2930 |   -3.71 1933 |  SFA
2936  Drey Carter               =  -2.34      265  |   +0.00 1657 |   -2.34 3170 |  -14.79 2826 |  North Ala.
2937  Spence Sims               =  -2.34      386  |   -0.10 1796 |   -2.23 3158 |  -11.38 2608 |  Winthrop
2938  Raphel Laurent            =  -2.34      305  |   -1.19 2733 |   -1.15 2717 |  -12.16 2659 |  Central Conn. St.
2939  Mike Williams             =  -2.34      325  |   -2.06 3118 |   -0.28 1934 |  -24.71 3126 |  Jackson St.
2940  Ty Francis                =  -2.34      343  |   -2.48 3174 |   +0.13 1470 |  -12.37 2668 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  DJ Davis                  =  -2.35      173  |   -1.14 2699 |   -1.21 2773 |  -27.11 3158 |  Jackson St.
2942  Ethan Blackmon            =  -2.35      150  |   -2.02 3107 |   -0.33 1984 |  -11.37 2607 |  Louisiana Tech
2943  Jozohn Price              =  -2.36      129  |   -0.73 2372 |   -1.63 3007 |  -26.72 3156 |  N.C. Central
2944  Jonas Zilinskas           =  -2.36      155  |   -0.48 2157 |   -1.87 3081 |  -16.48 2910 |  California Baptist
2945  Sean Van Dorn Jr.         =  -2.36      171  |   +0.09 1580 |   -2.45 3183 |  -28.72 3169 |  Southern U.
2946  AJ Dixon                  =  -2.36      113  |   -1.05 2619 |   -1.31 2836 |  -16.63 2919 |  Utah Valley
2947  Terrence Hampton Jr.      =  -2.36      180  |   -1.48 2898 |   -0.88 2540 |  -25.43 3143 |  Alabama St.
2948  Derrian Ford              =  -2.37      361  |   -0.12 1814 |   -2.25 3162 |   -4.99 2050 |  Temple
2949  Favour Aire               =  -2.37      108  |   -1.69 2996 |   -0.68 2349 |  -30.68 3188 |  Coppin St.
2950  Danny Young               =  -2.38      232  |   -1.94 3081 |   -0.44 2102 |  -15.00 2835 |  New Haven


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Ja'Caiden Cone            =  -2.39      126  |   -0.85 2476 |   -1.54 2960 |  -17.22 2945 |  South Carolina St.
2952  Jaiden Feroah             =  -2.39      324  |   -1.67 2989 |   -0.72 2380 |  -16.16 2899 |  Southern Utah
2953  Chase Dawson              =  -2.39      371  |   -0.26 1967 |   -2.13 3142 |   -9.53 2466 |  Morehead St.
2954  Ta'Zir Smith              =  -2.39      300  |   -2.13 3130 |   -0.26 1914 |  -14.53 2813 |  Robert Morris
2955  Myles Parker              =  -2.40      160  |   -2.06 3121 |   -0.33 1990 |  -12.70 2696 |  Marist
2956  Andrew Austin             =  -2.41      113  |   -1.81 3040 |   -0.60 2256 |  -26.44 3151 |  Eastern Ill.
2957  Jamyron Keller            =  -2.41      272  |   -1.94 3083 |   -0.47 2132 |  -10.58 2543 |  Louisiana
2958  Anthony Igiede            =  -2.42      376  |   -0.25 1958 |   -2.17 3145 |  -10.00 2505 |  Southern Miss.
2959  Khayri Dunn               =  -2.42      229  |   -0.06 1737 |   -2.36 3172 |  -16.07 2895 |  UNC Asheville
2960  Justin Jones              =  -2.42      256  |   -2.15 3135 |   -0.27 1918 |  -19.37 3015 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Camden Thompson           =  -2.42      213  |   -0.98 2573 |   -1.44 2908 |  -22.54 3091 |  Oakland
2962  Olavi Suutela             =  -2.43      136  |   -0.68 2335 |   -1.75 3043 |  -15.98 2886 |  UC San Diego
2963  Josh Ibukunoluwa          =  -2.43      141  |   -2.11 3125 |   -0.32 1969 |  -15.68 2875 |  Bradley
2964  Tybo Bailey               =  -2.43      197  |   -1.44 2869 |   -0.99 2616 |  -16.68 2924 |  Southeastern La.
2965  Guzman Vasilic            =  -2.44      218  |   -0.83 2457 |   -1.61 3000 |  -16.39 2906 |  Cal Poly
2966  Trey Brown                =  -2.45      288  |   -2.12 3128 |   -0.32 1977 |  -19.69 3027 |  N.C. Central
2967  Ryan Pettis               =  -2.46      164  |   -2.04 3113 |   -0.41 2076 |  -25.05 3135 |  Wagner
2968  Jeromy Davis              =  -2.46      288  |   -0.68 2334 |   -1.78 3052 |   -9.10 2423 |  Ga. Southern
2969  Manning Shareef           =  -2.46      179  |   -1.17 2717 |   -1.29 2827 |  -17.36 2948 |  Northern Colo.
2970  Pearse McGuinn            =  -2.46      106  |   -0.19 1895 |   -2.27 3164 |  -25.70 3146 |  Stonehill


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Josh Scott                =  -2.47      289  |   -1.60 2958 |   -0.86 2522 |  -12.93 2712 |  Lipscomb
2972  Luke Kearney              =  -2.47      184  |   -0.54 2208 |   -1.93 3100 |  -15.50 2865 |  Portland St.
2973  Daniel Ntambwe            =  -2.47      201  |   -1.49 2905 |   -0.98 2603 |  -19.03 3008 |  Eastern Ill.
2974  Tuscan Onuoha             =  -2.47      113  |   -1.85 3052 |   -0.62 2289 |  -32.60 3193 |  Florida A&M
2975  Jinwoo Kim                =  -2.48      372  |   -1.01 2591 |   -1.47 2929 |  -11.26 2600 |  Navy
2976  Julius Gizzi              =  -2.48      183  |   -1.20 2736 |   -1.28 2817 |  -16.41 2908 |  Bellarmine
2977  JR Bartelus               =  -2.48      225  |   -2.11 3127 |   -0.37 2022 |  -15.24 2849 |  North Florida
2978  Geon Hutchins             =  -2.48      198  |   -1.96 3093 |   -0.52 2181 |  -14.56 2815 |  UNI
2979  Davis Kern                =  -2.48      317  |   -0.46 2133 |   -2.03 3120 |   -1.60 1716 |  South Dakota St.
2980  Jamai Felt                =  -2.49      153  |   -1.61 2960 |   -0.88 2534 |  -15.11 2843 |  Little Rock


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  David Castillo            =  -2.49      280  |   -0.89 2501 |   -1.60 2993 |   -2.12 1770 |  Santa Clara
2982  Stephaun Walker           =  -2.50      267  |   -1.45 2877 |   -1.05 2666 |  -11.71 2634 |  Alabama A&M
2983  Jhace Johnson             =  -2.50      245  |   -1.92 3076 |   -0.58 2243 |  -14.68 2821 |  Central Conn. St.
2984  DeAndre Williams          =  -2.51      406  |   -0.81 2439 |   -1.70 3033 |  -11.53 2618 |  Maine
2985  Meechie White             =  -2.52      212  |   -0.84 2468 |   -1.68 3029 |  -12.81 2702 |  Indiana St.
2986  Jackson Seastrunk         =  -2.52      116  |   -0.83 2458 |   -1.69 3030 |  -18.34 2984 |  Bradley
2987  Luke Jungers              =  -2.52      275  |   -1.63 2969 |   -0.89 2546 |   -8.58 2381 |  Iona
2988  Devon Malcolm             =  -2.52      140  |   -3.41 3217 |   +0.88  723 |  -14.93 2833 |  UC Riverside
2989  Elijah Hernandez          =  -2.53      125  |   -1.90 3071 |   -0.63 2296 |  -41.21 3216 |  Ark.-Pine Bluff
2990  Jalen Carruth             =  -2.53      117  |   -0.25 1956 |   -2.28 3166 |  -19.95 3035 |  Alabama A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  Devin Dinkins             =  -2.54      180  |   -1.65 2975 |   -0.89 2545 |   -9.99 2504 |  Delaware
2992  Saxby Sunderland          =  -2.54      266  |   -0.96 2553 |   -1.58 2987 |  -29.13 3174 |  Alcorn
2993  Justin Hinds              =  -2.54      162  |   -0.80 2425 |   -1.74 3041 |   -7.83 2317 |  Air Force
2994  Quron Elliott             =  -2.54      317  |   -0.14 1830 |   -2.41 3177 |   -7.79 2310 |  Manhattan
2995  Nas Hart                  =  -2.54      262  |   -1.95 3087 |   -0.60 2262 |  -13.75 2763 |  Quinnipiac
2996  B.J. Davis-Ray            =  -2.55      388  |   -1.81 3037 |   -0.74 2404 |   -8.05 2338 |  Northern Ky.
2997  Seth Hubbard              =  -2.55      328  |   -1.42 2860 |   -1.12 2702 |  -11.46 2612 |  Hampton
2998  Jordan Muller             =  -2.55      332  |   -0.61 2265 |   -1.94 3103 |   -9.58 2471 |  California Baptist
2999  Tai Hamilton              =  -2.55      109  |   -1.91 3073 |   -0.64 2309 |  -23.96 3115 |  Winthrop
3000  Cade Orness               =  -2.56      167  |   -2.17 3138 |   -0.39 2051 |  -20.35 3046 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Nigel Thomas              =  -2.56      130  |   -1.72 3006 |   -0.84 2500 |  -36.41 3207 |  Alcorn
3002  Cornelius Robinson Jr.    =  -2.57      201  |   -1.31 2798 |   -1.26 2799 |  -16.51 2912 |  Hampton
3003  Aaron Powell              =  -2.58      226  |   -1.85 3050 |   -0.73 2400 |  -18.14 2977 |  Weber St.
3004  Ibrahima Traore           =  -2.59      269  |   -2.08 3122 |   -0.51 2170 |  -14.38 2804 |  Morgan St.
3005  Assane Mbaye              =  -2.59      179  |   -2.00 3098 |   -0.59 2254 |  -30.16 3185 |  Florida A&M
3006  Matt Anglo                =  -2.59      172  |   -0.84 2465 |   -1.75 3046 |  -29.00 3173 |  Mississippi Val.
3007  Miles Webb                =  -2.60      304  |   -0.63 2287 |   -1.96 3112 |  -14.89 2832 |  USC Upstate
3008  Dyllan Thompson           =  -2.60      171  |   -0.08 1755 |   -2.52 3191 |  -21.66 3073 |  Weber St.
3009  Chandler Thomas           =  -2.60       99  |   -1.05 2618 |   -1.55 2963 |  -29.82 3180 |  N.C. Central
3010  Jakai Sanders             =  -2.61      237  |   -2.00 3100 |   -0.61 2275 |  -18.08 2974 |  Monmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Joel Mokweza              =  -2.61      103  |   -0.76 2402 |   -1.85 3072 |  -39.55 3212 |  Florida A&M
3012  Riley Parker              =  -2.61      368  |   -1.53 2925 |   -1.08 2679 |   -9.86 2491 |  Portland
3013  Eddie Cooke III           =  -2.61      239  |   -3.26 3212 |   +0.65  923 |  -17.47 2951 |  Robert Morris
3014  Mooda Gittens             =  -2.61      164  |   -1.32 2807 |   -1.29 2825 |  -15.44 2863 |  Sacred Heart
3015  Jaden Smith               =  -2.61      188  |   -1.82 3042 |   -0.79 2453 |  -17.01 2939 |  Ball St.
3016  Jovan Ristic              =  -2.61      278  |   -2.19 3143 |   -0.42 2084 |  -14.35 2801 |  UMBC
3017  Jayden Kelsey             =  -2.62      172  |   -1.24 2760 |   -1.38 2871 |  -11.53 2619 |  Binghamton
3018  Xavier Spencer            =  -2.63      329  |   -2.14 3131 |   -0.49 2158 |  -12.52 2680 |  Lindenwood
3019  Samuel Shoptaw            =  -2.63      207  |   -1.51 2915 |   -1.13 2707 |  -11.19 2594 |  South Alabama
3020  Carlos Lopez              =  -2.65      124  |   -0.74 2384 |   -1.91 3092 |  -17.69 2961 |  Hofstra


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  John St. Germain III      =  -2.65      150  |   -1.86 3057 |   -0.79 2448 |  -21.17 3066 |  Holy Cross
3022  Cole Farrell              =  -2.65      231  |   -1.83 3045 |   -0.82 2484 |  -13.65 2758 |  Niagara
3023  Angel Montas Jr.          =  -2.66      295  |   -0.80 2429 |   -1.86 3077 |   -9.82 2489 |  Toledo
3024  Kieran Mullen             =  -2.67      173  |   -1.94 3085 |   -0.73 2397 |  -12.97 2718 |  Fla. Atlantic
3025  Caleb Williams            =  -2.68      272  |   -0.79 2418 |   -1.89 3085 |  -20.06 3039 |  Jacksonville
3026  Jason Kimbrough Jr.       =  -2.68      325  |   -0.67 2324 |   -2.01 3119 |  -22.50 3090 |  Texas Southern
3027  Alphonzo Billups III      =  -2.68      385  |   -0.77 2405 |   -1.91 3094 |   -4.51 2006 |  Longwood
3028  John Roland               =  -2.68      110  |   -1.24 2759 |   -1.45 2915 |  -23.25 3099 |  William & Mary
3029  Ewan Steele               =  -2.68      129  |   -2.06 3120 |   -0.62 2291 |  -25.32 3141 |  Stonehill
3030  JJ Kelly                  =  -2.68      273  |   -1.23 2757 |   -1.45 2917 |  -10.79 2569 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Will Gerdes               =  -2.70      130  |   -1.24 2758 |   -1.46 2925 |  -20.87 3059 |  UNI
3032  Sebastien Emenalo         =  -2.71      251  |   -1.71 3002 |   -1.00 2621 |  -17.73 2962 |  Loyola Maryland
3033  Titas Sargiunas           =  -2.71      426  |   -1.01 2588 |   -1.71 3035 |  -11.04 2586 |  Lipscomb
3034  London Maiden             =  -2.72      234  |   -2.14 3133 |   -0.58 2238 |  -21.20 3067 |  Detroit Mercy
3035  Paul McMillan IV          =  -2.72      271  |   -1.41 2852 |   -1.32 2844 |  -23.35 3100 |  Alabama St.
3036  Tanner Vogel              =  -2.73      233  |   -0.28 1989 |   -2.45 3185 |  -24.47 3123 |  Eastern Ill.
3037  Victor Vanderstraeten     =  -2.73      412  |   -1.49 2904 |   -1.24 2789 |  -14.28 2796 |  NJIT
3038  Dramane Camara            =  -2.75      245  |   -0.87 2488 |   -1.88 3084 |  -20.00 3037 |  Norfolk St.
3039  Aris Rodriguez            =  -2.76      236  |   -1.23 2755 |   -1.53 2953 |  -15.77 2880 |  Utah Tech
3040  Tyler Jones               =  -2.77      438  |   -2.83 3195 |   +0.06 1572 |  -10.68 2555 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Jaelyn Lee                =  -2.77      193  |   -0.56 2229 |   -2.20 3153 |  -30.37 3186 |  Prairie View
3042  Josiah Coleman            =  -2.78      313  |   -4.04 3222 |   +1.27  470 |  -10.07 2511 |  New Hampshire
3043  Daniel Thomas             =  -2.78      374  |   -1.37 2830 |   -1.41 2888 |  -12.65 2694 |  UNC Asheville
3044  Augustine Ekwe            =  -2.78      377  |   -2.05 3116 |   -0.73 2391 |  -16.68 2925 |  Weber St.
3045  Tyler Weaver              =  -2.78      133  |   -1.69 2992 |   -1.10 2688 |  -16.54 2913 |  Utah Valley
3046  Jaylin Payne              =  -2.78      110  |   -1.94 3082 |   -0.85 2507 |  -14.16 2791 |  FIU
3047  Tayvion Tangiora          =  -2.79      163  |   -1.80 3035 |   -0.99 2614 |  -16.64 2920 |  Morehead St.
3048  Darrae Goodwin            =  -2.80      370  |   -1.50 2911 |   -1.30 2833 |  -19.15 3010 |  UIW
3049  Langston Reynolds         =  -2.81      328  |   -1.11 2668 |   -1.70 3032 |  -13.56 2746 |  Northern Colo.
3050  Cahmai Crosby             =  -2.81      318  |   -1.83 3044 |   -0.98 2609 |  -15.35 2857 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  KyeRon Lindsay-Martin     =  -2.82      180  |   -0.34 2047 |   -2.48 3188 |  -11.13 2590 |  UAB
3052  Darius Lopes              =  -2.82      337  |   -2.05 3114 |   -0.77 2432 |  -12.35 2665 |  Maine
3053  Christian Valarezo        =  -2.82      207  |   -0.93 2531 |   -1.89 3088 |  -13.97 2777 |  West Florida
3054  Jayme Mitchell Jr.        =  -2.82      167  |   -2.56 3182 |   -0.26 1915 |  -18.65 2996 |  Hampton
3055  Jamie Phillips Jr.        =  -2.82      348  |   -0.03 1698 |   -2.79 3205 |  -18.37 2987 |  Jacksonville
3056  Chris Fields Jr.          =  -2.83      423  |   -0.55 2215 |   -2.28 3165 |  -19.81 3032 |  Oakland
3057  Willie Foster             =  -2.83      242  |   -1.55 2933 |   -1.28 2820 |  -14.37 2803 |  Northern Ky.
3058  Tafara Gapare             =  -2.85      341  |   -2.20 3145 |   -0.65 2315 |  -19.48 3018 |  Coppin St.
3059  Jordan Pennick            =  -2.87      345  |   -1.34 2817 |   -1.53 2956 |  -10.17 2520 |  Navy
3060  Devin Booker              =  -2.88      239  |   -1.22 2748 |   -1.66 3025 |  -12.61 2691 |  La Salle


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Justin Page               =  -2.88      239  |   -0.31 2025 |   -2.57 3195 |  -27.42 3161 |  Southern U.
3062  Josiah Dunham             =  -2.89      200  |   -1.59 2953 |   -1.30 2832 |  -18.83 3002 |  Southern Ind.
3063  Keenan Garner             =  -2.89      308  |   -0.50 2174 |   -2.39 3175 |  -12.81 2704 |  Central Mich.
3064  Jayden Mott               =  -2.90      174  |   -2.26 3150 |   -0.64 2308 |  -19.97 3036 |  Central Conn. St.
3065  Aaron Davis               =  -2.91      200  |   -2.33 3163 |   -0.57 2236 |  -16.68 2926 |  Hampton
3066  Ayden Carter              =  -2.91      243  |   -0.96 2555 |   -1.95 3105 |  -20.68 3055 |  Detroit Mercy
3067  Mark Butler               =  -2.91      310  |   -1.26 2769 |   -1.65 3022 |  -20.34 3045 |  Rider
3068  Roman Miller              =  -2.92      141  |   -1.17 2720 |   -1.75 3044 |  -29.34 3176 |  Stetson
3069  Khalil Williams           =  -2.92      326  |   -1.97 3095 |   -0.95 2583 |  -13.87 2771 |  Le Moyne
3070  Jalen Reed                =  -2.92      101  |   -2.15 3136 |   -0.77 2430 |  -11.15 2591 |  Michigan


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Jah-Mel Bruce             =  -2.92      185  |   -1.31 2797 |   -1.62 3003 |  -20.29 3041 |  Nicholls
3072  Jude Haigh                =  -2.93      149  |   -1.74 3020 |   -1.18 2749 |  -22.56 3092 |  Holy Cross
3073  Anton Safin               =  -2.93      112  |   -1.66 2984 |   -1.27 2808 |  -23.47 3106 |  California Baptist
3074  Kendall Blue              =  -2.93      199  |   -0.50 2171 |   -2.44 3179 |   -7.00 2227 |  St. Thomas (MN)
3075  Joshua DeCady             =  -2.93      323  |   -1.37 2831 |   -1.57 2984 |  -11.64 2624 |  Hofstra
3076  Deandre Jones             =  -2.94      198  |   -2.18 3142 |   -0.75 2414 |  -22.93 3097 |  Cleveland St.
3077  Tristen Wilson            =  -2.94      371  |   -2.25 3149 |   -0.69 2355 |  -15.43 2861 |  Holy Cross
3078  Adam Tokpah               =  -2.95      201  |   -2.90 3199 |   -0.06 1693 |  -33.33 3199 |  Alcorn
3079  Zine Eddine Bedri         =  -2.96      156  |   -0.93 2533 |   -2.03 3122 |   -9.29 2443 |  San Jose St.
3080  Jeremiah Kwarteng         =  -2.96      278  |   -1.84 3047 |   -1.12 2704 |  -17.15 2942 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Cortez Graham-Howard      =  -2.99      136  |   -1.55 2934 |   -1.44 2905 |  -28.83 3170 |  North Ala.
3082  Joel Cwik                 =  -3.00      199  |   -2.03 3110 |   -0.97 2593 |  -22.67 3093 |  Winthrop
3083  Aaron Hall                =  -3.00      121  |   -2.38 3168 |   -0.62 2288 |  -34.40 3203 |  Southern U.
3084  Jordan Skyers             =  -3.00      380  |   -1.35 2822 |   -1.64 3018 |  -17.57 2956 |  Norfolk St.
3085  Tory James Jr.            =  -3.02      221  |   -1.58 2945 |   -1.44 2913 |  -28.90 3171 |  Mississippi Val.
3086  Ken Walker                =  -3.03      173  |   -1.08 2641 |   -1.95 3106 |  -18.16 2979 |  Saint Peter's
3087  Makoi Mabor Makoi         =  -3.03      257  |   -1.87 3059 |   -1.17 2733 |  -16.05 2890 |  Mercer
3088  Noah Limol                =  -3.04      143  |   -1.86 3055 |   -1.19 2752 |  -24.06 3118 |  Mount St. Mary's
3089  Jaden Ellis               =  -3.04      143  |   -1.68 2990 |   -1.36 2861 |  -19.48 3019 |  Army West Point
3090  Ryan Archey               =  -3.05      181  |   -1.28 2781 |   -1.77 3051 |  -23.46 3105 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Teon Tindal               =  -3.05      183  |   -1.28 2784 |   -1.77 3048 |  -20.55 3051 |  South Carolina St.
3092  Christian Richardson      =  -3.06      206  |   -0.76 2399 |   -2.30 3167 |  -38.01 3210 |  Alcorn
3093  Chase Rawlins             =  -3.06      244  |   -2.14 3132 |   -0.92 2562 |   -5.37 2083 |  UC Davis
3094  Bobby Gardner             =  -3.06      347  |   -1.86 3058 |   -1.20 2761 |  -25.00 3134 |  UMES
3095  Julien Smith              =  -3.06      121  |   -3.16 3209 |   +0.09 1524 |  -25.55 3144 |  Mount St. Mary's
3096  Darius Livingston         =  -3.07      339  |   -2.27 3152 |   -0.80 2461 |  -16.73 2928 |  Robert Morris
3097  Tymias Williams           =  -3.08      370  |   -1.97 3094 |   -1.11 2697 |  -25.66 3145 |  Mississippi Val.
3098  Kehlin Farooq             =  -3.09      259  |   -0.76 2400 |   -2.33 3169 |  -25.19 3139 |  Texas Southern
3099  Kobe Edwards              =  -3.12      117  |   -1.02 2596 |   -2.10 3134 |  -18.06 2973 |  Col. of Charleston
3100  Nick Jones                =  -3.12      266  |   -1.12 2678 |   -2.00 3118 |  -17.07 2941 |  LSU New Orleans


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Elijah Mitchell           =  -3.12      289  |   -1.88 3061 |   -1.24 2785 |  -27.56 3162 |  Prairie View
3102  Gabe Pickens              =  -3.12      121  |   -1.49 2902 |   -1.64 3010 |  -22.46 3088 |  New Mexico St.
3103  Daveyon Lydner            =  -3.13      158  |   -1.95 3089 |   -1.18 2741 |  -25.80 3148 |  Coppin St.
3104  Trent Edwards             =  -3.14      357  |   -2.95 3201 |   -0.20 1842 |  -15.43 2862 |  Morgan St.
3105  Andre Pasha               =  -3.15      339  |   -1.89 3068 |   -1.26 2795 |  -12.02 2652 |  Bryant
3106  Tyrell Bowles             =  -3.16      272  |   -2.51 3176 |   -0.66 2325 |  -17.66 2958 |  LIU
3107  Rob Diaz III              =  -3.18      327  |   -1.31 2799 |   -1.87 3080 |  -12.47 2678 |  North Dakota St.
3108  John Kelly                =  -3.19      260  |   -2.62 3185 |   -0.56 2225 |  -18.90 3006 |  NJIT
3109  Devon Arlington           =  -3.20      262  |   -2.87 3197 |   -0.34 1991 |  -16.50 2911 |  Stonehill
3110  Alfred Worrell Jr.        =  -3.21      348  |   -1.66 2983 |   -1.55 2974 |  -15.44 2864 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Devin Ceaser              =  -3.22      225  |   -2.67 3188 |   -0.55 2210 |  -16.93 2935 |  UMBC
3112  Roderick Williams Jr      =  -3.22      164  |   -1.42 2861 |   -1.80 3060 |  -17.52 2954 |  South Alabama
3113  Khalil Farmer             =  -3.24      331  |   -1.36 2826 |   -1.88 3082 |  -19.92 3033 |  Rider
3114  Nathan Ojukwu             =  -3.24      151  |   -1.06 2623 |   -2.19 3151 |  -21.04 3061 |  Northwestern St.
3115  Kahlil Singleton          =  -3.26      355  |   -1.56 2937 |   -1.70 3034 |  -15.30 2854 |  LSU New Orleans
3116  Ace Valentine             =  -3.26      272  |   -1.47 2888 |   -1.79 3056 |  -18.69 2999 |  Robert Morris
3117  Tayshaun Wells            =  -3.27      226  |   -1.75 3021 |   -1.52 2951 |  -22.86 3095 |  Gardner-Webb
3118  Aidan Richard             =  -3.29      374  |   -2.28 3154 |   -1.01 2631 |  -15.63 2870 |  Holy Cross
3119  Max Ortega                =  -3.30      119  |   -1.89 3065 |   -1.41 2890 |  -27.99 3164 |  Loyola Maryland
3120  Jacen Holloway            =  -3.33      356  |   -2.75 3192 |   -0.58 2240 |  -10.57 2541 |  Army West Point


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Shaedon Simpson           =  -3.33      129  |   -2.09 3123 |   -1.23 2782 |  -23.90 3114 |  Saint Peter's
3122  Tajae Jones               =  -3.34      176  |   -2.65 3187 |   -0.69 2361 |  -30.09 3184 |  Wagner
3123  Clarence Massamba         =  -3.34      250  |   -1.93 3077 |   -1.41 2889 |   -5.43 2087 |  UC Davis
3124  Danny Stephens            =  -3.35      239  |   -2.53 3177 |   -0.83 2486 |  -16.40 2907 |  Western Ill.
3125  Lance Stone               =  -3.36      259  |   -1.53 2922 |   -1.83 3066 |  -22.92 3096 |  Detroit Mercy
3126  DeAndre Craig             =  -3.36      307  |   -0.55 2214 |   -2.81 3206 |  -10.33 2526 |  Purdue Fort Wayne
3127  Braylhan Thomas           =  -3.36      184  |   -2.00 3097 |   -1.36 2863 |  -35.36 3206 |  Alcorn
3128  Bahsil Laster             =  -3.36      362  |   -1.63 2968 |   -1.73 3039 |  -18.54 2992 |  Norfolk St.
3129  Jacoi Hutchinson          =  -3.36      353  |   -1.60 2955 |   -1.77 3047 |  -11.60 2623 |  Troy
3130  Jermaine Coleman          =  -3.37      132  |   -1.81 3038 |   -1.56 2976 |  -26.54 3154 |  Youngstown St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  Alex Montes               =  -3.39      174  |   -1.21 2742 |   -2.17 3146 |  -32.72 3195 |  Florida A&M
3132  AJ Dent                   =  -3.39      386  |   -3.41 3218 |   +0.02 1624 |  -14.09 2784 |  Nicholls
3133  Royal Blue Smith          =  -3.39      139  |   -1.29 2789 |   -2.11 3136 |  -11.77 2635 |  Arkansas St.
3134  Anthony Arrington, Jr.    =  -3.44      316  |   -1.35 2821 |   -2.08 3131 |  -18.33 2983 |  Mount St. Mary's
3135  Devin Davenport           =  -3.44      144  |   -1.80 3034 |   -1.65 3021 |  -33.61 3200 |  Eastern Ill.
3136  Chas Lewless              =  -3.45      364  |   -1.41 2853 |   -2.04 3124 |  -16.15 2898 |  West Ga.
3137  Michael Wilson Jr.        =  -3.46      402  |   -1.95 3086 |   -1.51 2942 |  -16.86 2933 |  Canisius
3138  Jackson Skipper           =  -3.46      202  |   -1.85 3051 |   -1.61 3001 |  -23.78 3111 |  Gardner-Webb
3139  Xavier Istomin-Monroe     =  -3.47      161  |   -1.22 2749 |   -2.25 3163 |  -30.48 3187 |  Detroit Mercy
3140  Kaden Stuckey             =  -3.48      162  |   -1.36 2827 |   -2.12 3139 |  -27.20 3159 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Ben Kalonji               =  -3.48      231  |   -2.64 3186 |   -0.84 2501 |  -21.97 3081 |  Chicago St.
3142  Godswill Erheriene        =  -3.49      379  |   -1.65 2981 |   -1.83 3067 |  -18.47 2991 |  UIW
3143  Grant Whitaker            =  -3.50      151  |   -1.06 2628 |   -2.44 3181 |  -24.99 3133 |  Bellarmine
3144  Jalen Brown               =  -3.50      200  |   -2.23 3147 |   -1.27 2805 |  -21.84 3078 |  Montana
3145  Ries Naugle               =  -3.52      382  |   -2.11 3126 |   -1.41 2884 |  -14.14 2788 |  USC Upstate
3146  Shelton Henton            =  -3.53      198  |   -1.33 2811 |   -2.21 3154 |  -16.41 2909 |  Lafayette
3147  Gideon Ekukwai            =  -3.55      190  |   -1.37 2828 |   -2.18 3148 |  -15.14 2846 |  Delaware St.
3148  Victor Ezeh               =  -3.55      305  |   -3.16 3210 |   -0.39 2043 |  -24.78 3127 |  UMES
3149  Elijah Elliott            =  -3.55      301  |   -1.72 3009 |   -1.83 3068 |  -14.17 2792 |  North Florida
3150  Marcos Gonzales           =  -3.56      125  |   -0.86 2482 |   -2.70 3202 |  -28.91 3172 |  The Citadel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Kelcy Phipps              =  -3.56      287  |   -1.70 2998 |   -1.86 3078 |  -16.20 2901 |  UNC Asheville
3152  Davius Loury              =  -3.58      156  |   -2.54 3179 |   -1.04 2653 |  -29.46 3177 |  Chicago St.
3153  Marko Markovic            =  -3.58      117  |   -2.27 3153 |   -1.31 2839 |  -29.26 3175 |  East Texas A&M
3154  Ralph Martino Jr.         =  -3.58      239  |   -1.46 2886 |   -2.13 3140 |  -31.67 3191 |  Florida A&M
3155  James Jones               =  -3.59      236  |   -3.11 3206 |   -0.49 2151 |  -18.79 3001 |  Central Conn. St.
3156  Tayeshawn Cunningham-Pemb =  -3.60      305  |   -1.74 3018 |   -1.86 3075 |  -16.75 2931 |  Quinnipiac
3157  Deraje Agbaosi            =  -3.62      357  |   -2.54 3178 |   -1.08 2683 |  -17.92 2968 |  Mercyhurst
3158  Pavle Stosic              =  -3.63      173  |   -0.75 2396 |   -2.88 3211 |  -25.26 3140 |  FDU
3159  Zach Kraft                =  -3.63      276  |   -1.19 2731 |   -2.44 3182 |  -13.13 2729 |  North Dakota
3160  Carter Berg-McLean        =  -3.63      343  |   -2.03 3111 |   -1.60 2991 |  -16.79 2932 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Jahmari Hamilton-Brown    =  -3.64      158  |   -2.13 3129 |   -1.52 2945 |  -45.91 3220 |  Ark.-Pine Bluff
3162  Tyler Spratt              =  -3.65      295  |   -1.76 3023 |   -1.89 3086 |  -22.48 3089 |  Detroit Mercy
3163  Khalil Badru              =  -3.66      232  |   -0.44 2124 |   -3.22 3219 |  -13.21 2731 |  Vermont
3164  Luke Mayberry             =  -3.66      145  |   -2.80 3194 |   -0.86 2524 |  -23.84 3112 |  Navy
3165  Braylon Johnson           =  -3.67      195  |   -1.31 2800 |   -2.36 3171 |  -41.40 3217 |  Ark.-Pine Bluff
3166  Mike James                =  -3.69      260  |   -1.74 3017 |   -1.96 3108 |  -26.57 3155 |  Alabama St.
3167  Denver Anglin             =  -3.71      365  |   -1.32 2809 |   -2.38 3174 |  -10.14 2518 |  Merrimack
3168  Malek Robinson            =  -3.72      315  |   -2.33 3161 |   -1.39 2881 |  -19.34 3013 |  Chicago St.
3169  Daniel Dormu              =  -3.73      259  |   -1.49 2903 |   -2.24 3161 |  -28.51 3168 |  Southern U.
3170  Nate Fouts                =  -3.74      305  |   -2.01 3105 |   -1.72 3038 |  -20.32 3043 |  Canisius


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  Mario Tatum, Jr.          =  -3.75      369  |   -1.85 3053 |   -1.90 3089 |  -16.35 2904 |  NJIT
3172  Flash Burton              =  -3.78      295  |   -2.28 3155 |   -1.50 2938 |  -17.50 2952 |  UMBC
3173  Trenton Ruth              =  -3.79      262  |   -2.58 3184 |   -1.21 2772 |  -18.89 3005 |  Stonehill
3174  Jahseem Felton            =  -3.79      136  |   -1.87 3060 |   -1.92 3095 |  -40.87 3215 |  Alcorn
3175  Deondrea Lindsey          =  -3.79      203  |   -2.74 3191 |   -1.05 2665 |  -15.41 2860 |  Tennessee St.
3176  Jordan Lowery             =  -3.82      192  |   -1.86 3056 |   -1.96 3109 |  -24.93 3131 |  Cleveland St.
3177  Rayvon Griffith           =  -3.84      251  |   -0.10 1793 |   -3.73 3222 |  -23.40 3104 |  Cleveland St.
3178  Vince Buzelis             =  -3.84      358  |   -1.93 3080 |   -1.90 3090 |   -9.08 2420 |  South Dakota
3179  Kean Webb                 =  -3.84      224  |   -2.34 3164 |   -1.50 2936 |  -22.00 3082 |  UAlbany
3180  Jesse Mcintosh            =  -3.84      177  |   -0.72 2365 |   -3.12 3218 |  -22.45 3087 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Darrion Sutton            =  -3.86      236  |   -1.29 2788 |   -2.58 3196 |  -22.33 3084 |  Southeast Mo. St.
3182  Dorian McMillian          =  -3.88      405  |   -3.12 3207 |   -0.76 2423 |  -25.12 3137 |  Jackson St.
3183  Nicholas McLean           =  -3.90      181  |   -1.45 2884 |   -2.45 3184 |  -21.36 3069 |  Queens (NC)
3184  Rex Stirling              =  -3.92      128  |   -1.93 3078 |   -1.99 3115 |  -36.65 3208 |  Jacksonville
3185  Chandler Davis            =  -3.92      223  |   -2.55 3181 |   -1.38 2868 |  -31.74 3192 |  Florida A&M
3186  Juok Riak                 =  -3.94      148  |   -1.27 2775 |   -2.66 3201 |  -29.64 3179 |  Southern Utah
3187  Juaquin Dixon             =  -3.95      187  |   -2.71 3190 |   -1.24 2790 |  -24.67 3125 |  West Ga.
3188  Alvin Cole                =  -3.96      276  |   -2.76 3193 |   -1.20 2760 |  -28.39 3166 |  UMES
3189  Drew McKenna              =  -4.03      254  |   -3.25 3211 |   -0.78 2441 |  -16.26 2902 |  New Hampshire
3190  Calvin Sirmans            =  -4.03      331  |   -1.41 2857 |   -2.62 3198 |  -34.27 3202 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  Josh Pratt                =  -4.04      261  |   -2.00 3101 |   -2.04 3123 |   -6.28 2169 |  Columbia
3192  MACALEAB.RICH             =  -4.04      140  |   -2.29 3157 |   -1.75 3045 |  -46.48 3222 |  Ark.-Pine Bluff
3193  Armari Carraway           =  -4.09      155  |   -1.65 2976 |   -2.44 3180 |  -29.48 3178 |  Chicago St.
3194  Jai’chaunn Hayes          =  -4.12      297  |   -2.02 3106 |   -2.11 3138 |  -39.90 3214 |  Ark.-Pine Bluff
3195  LeBron Thomas             =  -4.13      121  |   -2.03 3108 |   -2.11 3137 |  -26.47 3153 |  Green Bay
3196  Geoff Sprouse             =  -4.23      364  |   -3.04 3203 |   -1.19 2757 |  -18.45 2990 |  Mercyhurst
3197  Patrick O'Brien           =  -4.24      203  |   -3.53 3219 |   -0.71 2378 |  -23.84 3113 |  Bucknell
3198  Gabriel Martinez          =  -4.29      301  |   -1.82 3041 |   -2.47 3186 |  -30.72 3189 |  Mississippi Val.
3199  Nikk Williams             =  -4.31      227  |   -3.30 3215 |   -1.01 2630 |  -33.06 3196 |  Jackson St.
3200  Bryce Baker               =  -4.33      360  |   -1.11 2669 |   -3.22 3220 |  -22.09 3083 |  Rider


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Micah Bell                =  -4.34      221  |   -2.46 3171 |   -1.88 3083 |  -32.70 3194 |  Prairie View
3202  CJ Smith                  =  -4.35      283  |   -1.80 3032 |   -2.56 3193 |  -39.64 3213 |  Ark.-Pine Bluff
3203  Jaden Miller              =  -4.37      183  |   -0.82 2455 |   -3.54 3221 |  -33.70 3201 |  Eastern Ill.
3204  Ben Pearce                =  -4.38      325  |   -2.47 3173 |   -1.91 3093 |  -13.57 2749 |  Manhattan
3205  Karris Bilal              =  -4.47      434  |   -3.05 3204 |   -1.42 2894 |  -23.69 3110 |  Texas Southern
3206  Dayjaun Anderson          =  -4.47      431  |   -1.62 2961 |   -2.85 3209 |  -20.40 3047 |  ULM
3207  Marqueas Bell             =  -4.51      274  |   -1.64 2971 |   -2.87 3210 |  -20.71 3057 |  Southeast Mo. St.
3208  Everett Barnes            =  -4.60      204  |   -2.99 3202 |   -1.61 3002 |  -26.47 3152 |  Loyola Maryland
3209  Brandon Weston            =  -4.61      243  |   -1.80 3033 |   -2.81 3207 |  -19.77 3031 |  Southern Miss.
3210  Trey Thomas               =  -4.64      354  |   -2.32 3160 |   -2.31 3168 |  -33.09 3197 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Markus Blackwell          =  -4.84      111  |   -3.29 3214 |   -1.55 2969 |  -45.93 3221 |  Eastern Ill.
3212  Killian Gribben           =  -4.87      207  |   -2.91 3200 |   -1.96 3110 |  -25.15 3138 |  Maine
3213  Clinton Efinda            =  -5.00      395  |   -2.06 3117 |   -2.95 3213 |  -19.64 3024 |  Canisius
3214  Preist Ryan               =  -5.09      388  |   -3.06 3205 |   -2.03 3121 |  -20.11 3040 |  Canisius
3215  Josh Powell               =  -5.09      217  |   -2.35 3166 |   -2.74 3204 |  -41.60 3218 |  Alcorn
3216  Daisean Williford         =  -5.10      368  |   -2.11 3124 |   -2.99 3216 |  -29.97 3182 |  Florida A&M
3217  Jalen Tatum               =  -5.18      406  |   -3.34 3216 |   -1.85 3071 |  -37.97 3209 |  Ark.-Pine Bluff
3218  Kalli Johnson             =  -5.34      243  |   -2.34 3165 |   -3.00 3217 |  -43.85 3219 |  Ark.-Pine Bluff
3219  Treven Raymon             =  -5.55      218  |   -2.56 3183 |   -2.99 3215 |  -25.80 3147 |  South Carolina St.
3220  Jaden Kempson             =  -5.94      374  |   -3.90 3221 |   -2.04 3126 |  -31.07 3190 |  Florida A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 21
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3221  Ma'Kye Taylor             =  -5.97      308  |   -3.12 3208 |   -2.85 3208 |  -38.88 3211 |  Alcorn
3222  Saadiq Moore              =  -6.36      300  |   -4.17 3223 |   -2.20 3152 |  -33.23 3198 |  UMES
3223  Creed Williamson          =  -7.34      323  |   -3.60 3220 |   -3.73 3223 |  -47.93 3223 |  Ark.-Pine Bluff
```
