# WINVAL-style men's college basketball player ratings, 2026-27

Adjusted plus-minus in the spirit of WINVAL, the system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks. **Not their system and not affiliated with them**; its formula was never published, and it only ever rated NBA players. [How it works and how well it predicts](docs/WINVAL.md) · Other tables: [NBA](WINVAL.md) · [Women's D-I](WINVAL_WOMEN.md) · [College team ratings](README.md)

Through 2026-12-20. Regenerate with `python -m winval page --league mens --markdown > WINVAL_MEN.md`.

```
WINVAL-STYLE MEN'S COLLEGE BASKETBALL PLAYER RATINGS 2026-27 - an independent replica

WINVAL was the player-rating system Wayne Winston and Jeff Sagarin built for the Dallas Mavericks around
2002. Its formula was never published; this rebuilds the idea from what is public (adjusted plus-minus) and
is NOT their system or affiliated with them. Method and tests: docs/WINVAL.md
WINVAL itself was NBA-only; this applies the same method to college lineups (NCAA play-by-play).

Through games of 2026 December 20 Sunday, 2093 games between Division I teams.

Every possession is explained by the ten players on the floor. A player's WINVAL is how many points per
40 minutes his team is better with him on the floor than with an average player, after allowing for every
teammate and opponent he shared the floor with and for home court. OFFENSE and DEFENSE split it into points
added at each end (they sum to WINVAL). RAW is plain on-court plus-minus per 40, for comparison.

Players with 97+ minutes (estimated from possessions). Ratings are pulled toward average by 1000 possessions' worth of
evidence (ridge regression), so short-minute players sit near zero. Home court = +3.6 points
per 40 minutes; pace = 69.8 possessions per team per game.

________________________________________________________________________________________________________________________
2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
   1  Tyler Tanner              =  +7.18      376  |   +3.28   29 |   +3.89    5 |  +32.24    8 |  Vanderbilt
   2  Pryce Sandfort            =  +6.72      408  |   +5.36    1 |   +1.36  414 |  +26.07   47 |  Nebraska
   3  Motiejus Krivas           =  +6.58      368  |   +3.89   11 |   +2.70   36 |  +22.33  107 |  Arizona
   4  Quinn Ellis               =  +6.53      447  |   +3.47   21 |   +3.06   16 |  +21.00  142 |  St. John's (NY)
   5  Dedan Thomas Jr.          =  +6.22      404  |   +3.31   27 |   +2.91   19 |  +22.93   98 |  Houston
   6  Quentin Coleman           =  +6.14      329  |   +4.90    3 |   +1.24  484 |  +29.07   20 |  Illinois
   7  Mason Falslev             =  +5.98      385  |   +4.35    4 |   +1.63  263 |  +28.64   24 |  Utah St.
   8  Andrej Stojakovic         =  +5.94      339  |   +5.28    2 |   +0.67  911 |  +29.06   21 |  Illinois
   9  Dallin Hall               =  +5.77      398  |   +4.20    6 |   +1.57  293 |  +27.83   31 |  Utah St.
  10  Donovan Dent              =  +5.70      424  |   +2.98   52 |   +2.72   35 |  +23.23   90 |  LSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  11  Brayden Shorter           =  +5.51      309  |   +2.82   70 |   +2.68   41 |  +28.47   25 |  Murray St.
  12  Tomislav Ivisic           =  +5.48      289  |   +3.96   10 |   +1.52  324 |  +31.91    9 |  Illinois
  13  Brady Koehler             =  +5.46      380  |   +4.21    5 |   +1.25  476 |  +17.66  247 |  Notre Dame
  14  Jaeden Mustaf             =  +5.43      340  |   +2.74   78 |   +2.69   38 |  +27.23   37 |  Indiana
  15  Tounde Yessoufou          =  +5.41      350  |   +1.85  284 |   +3.56    8 |  +22.52  105 |  St. John's (NY)
  16  Austin Goosby             =  +5.39      349  |   +1.99  242 |   +3.40   10 |  +26.49   44 |  Texas
  17  Robert Wright III         =  +5.31      290  |   +3.78   13 |   +1.53  321 |  +23.23   89 |  BYU
  18  Shelton Henderson         =  +5.27      397  |   +0.98  764 |   +4.30    1 |  +25.46   52 |  Miami (FL)
  19  Johann Grünloh            =  +5.23      387  |   +1.78  316 |   +3.45    9 |  +22.99   95 |  Virginia
  20  Jaylen Petty              =  +5.20      340  |   +2.98   51 |   +2.22   99 |  +25.75   50 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  21  Caleb Holt                =  +5.11      376  |   +3.12   42 |   +1.99  135 |  +19.24  189 |  Arizona
  22  Ben Henshall              =  +5.08      299  |   +2.78   76 |   +2.31   79 |  +25.18   57 |  Ole Miss
  23  Darren Harris             =  +5.07      357  |   +4.06    7 |   +1.01  627 |  +25.74   51 |  Indiana
  24  Royce Parham              =  +5.04      361  |   +2.55  111 |   +2.50   56 |  +21.80  124 |  Marquette
  25  Cruz Davis                =  +5.03      374  |   +1.09  672 |   +3.94    4 |  +22.78  104 |  Texas Tech
  26  Zavier Zens               =  +4.94      277  |   +3.47   22 |   +1.47  351 |  +29.34   19 |  Illinois
  27  Brandon Williams          =  +4.88      205  |   +2.93   59 |   +1.95  145 |  +35.19    2 |  UCLA
  28  Lincoln Williams          =  +4.88      207  |   +3.83   12 |   +1.05  603 |  +31.75   10 |  Illinois
  29  Brent Bland               =  +4.88      206  |   +2.97   53 |   +1.91  155 |  +33.97    3 |  Miami (FL)
  30  Cayden Boozer             =  +4.83      281  |   +2.15  192 |   +2.68   43 |  +22.31  109 |  Duke


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  31  Michael Ruzic             =  +4.83      283  |   +2.56  107 |   +2.26   92 |  +27.15   38 |  LSU
  32  Nikola Kusturica          =  +4.82      352  |   +2.43  131 |   +2.39   69 |  +24.19   71 |  UCLA
  33  Caleb Gaskins             =  +4.80      267  |   +1.56  403 |   +3.23   13 |  +32.71    6 |  Miami (FL)
  34  Jeremy Dent-Smith         =  +4.78      367  |   +3.69   16 |   +1.09  586 |  +13.80  422 |  Saint Mary's (CA)
  35  Asim Djulovic             =  +4.78      367  |   +3.35   26 |   +1.43  374 |  +16.45  291 |  Butler
  36  Ethan Brown               =  +4.73      345  |   +2.55  110 |   +2.19  101 |  +27.40   36 |  Illinois
  37  Thijs De Ridder           =  +4.71      355  |   +2.89   62 |   +1.82  183 |  +23.31   86 |  Virginia
  38  Jalil Bethea              =  +4.70      274  |   +2.35  146 |   +2.35   75 |  +21.94  117 |  Pittsburgh
  39  Dovydas Butka             =  +4.68      359  |   +2.29  159 |   +2.40   66 |  +17.16  261 |  Boise St.
  40  Adam Clark                =  +4.67      383  |   +2.67   88 |   +2.00  134 |  +21.68  128 |  Ole Miss


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  41  John Mobley Jr.           =  +4.58      426  |   +3.71   14 |   +0.87  726 |  +10.93  619 |  Ohio St.
  42  Tre White                 =  +4.58      369  |   +2.33  149 |   +2.25   94 |  +17.42  252 |  Kansas
  43  J.P. Estrella             =  +4.54      337  |   +3.62   17 |   +0.92  688 |  +11.86  554 |  Michigan
  44  Joseph Tugler             =  +4.54      330  |   +2.83   68 |   +1.70  229 |  +21.13  138 |  Houston
  45  Amari Allen               =  +4.52      390  |   +3.14   41 |   +1.38  394 |   +8.94  782 |  Alabama
  46  Urban Klavzar             =  +4.52      281  |   +2.61   98 |   +1.91  156 |  +19.39  186 |  Florida
  47  Alijah Arenas             =  +4.50      421  |   +2.28  161 |   +2.22   98 |  +17.83  238 |  Southern California
  48  Braden Huff               =  +4.50      346  |   +2.45  128 |   +2.05  122 |  +12.44  507 |  Gonzaga
  49  Narcisse Ngoy             =  +4.49      190  |   +1.38  498 |   +3.11   15 |  +27.73   32 |  Auburn
  50  Joe Philon III            =  +4.48      248  |   +2.55  108 |   +1.92  153 |  +29.46   18 |  UCLA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  51  Jermaine O'Neal Jr.       =  +4.46      166  |   +2.45  127 |   +2.00  133 |  +33.75    4 |  SMU
  52  Josh Clark                =  +4.45      182  |   +3.01   48 |   +1.43  371 |  +29.65   17 |  Marquette
  53  Tre Singleton             =  +4.44      356  |   +1.20  609 |   +3.25   12 |  +21.00  141 |  Iowa St.
  54  Cale Jacobsen             =  +4.42      346  |   +1.07  690 |   +3.35   11 |  +23.07   93 |  Nebraska
  55  Ryan Prather Jr.          =  +4.39      351  |   +2.00  236 |   +2.40   65 |  +21.33  134 |  Iowa St.
  56  JJ Andrews                =  +4.39      245  |   +1.99  239 |   +2.40   67 |  +21.02  139 |  Arkansas
  57  Jake Hall                 =  +4.38      359  |   +2.37  142 |   +2.01  131 |  +13.12  472 |  New Mexico
  58  Jordan Scott              =  +4.37      296  |   +1.89  271 |   +2.48   58 |  +16.85  273 |  Michigan St.
  59  Ryan Moesch               =  +4.36      352  |   +2.30  158 |   +2.06  121 |  +20.91  145 |  Syracuse
  60  Baba Oladotun             =  +4.35      239  |   +1.49  441 |   +2.87   24 |  +17.60  250 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  61  Chase Foster              =  +4.34      383  |   +2.82   72 |   +1.52  322 |  +17.65  248 |  Pittsburgh
  62  Kevair Kennedy            =  +4.33      422  |   +3.22   33 |   +1.11  568 |  +16.40  293 |  Wake Forest
  63  Isaac Asuma               =  +4.32      382  |   +2.02  228 |   +2.31   82 |  +17.54  251 |  Minnesota
  64  Samet Yigitoglu           =  +4.31      256  |   +1.72  336 |   +2.59   48 |  +27.98   29 |  Indiana
  65  David Punch               =  +4.30      347  |   +2.78   74 |   +1.52  323 |  +23.52   81 |  Texas
  66  Trevan Leonhardt          =  +4.30      227  |   +2.66   91 |   +1.64  254 |  +31.02   11 |  Nebraska
  67  Isaiah Johnson            =  +4.29      362  |   +2.13  198 |   +2.17  106 |  +21.61  129 |  Texas
  68  Damarion Dennis           =  +4.28      234  |   +1.36  509 |   +2.92   18 |  +28.23   26 |  Texas Tech
  69  Jeremy Fears Jr.          =  +4.27      353  |   +2.00  238 |   +2.28   88 |  +16.47  290 |  Michigan St.
  70  Adrien Stevens            =  +4.26      336  |   +2.50  119 |   +1.76  196 |  +20.88  147 |  Marquette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  71  Sebastian Williams-Adams  =  +4.25      286  |   +2.51  118 |   +1.74  207 |  +30.22   15 |  Vanderbilt
  72  Kashie Natt               =  +4.24      371  |   +3.21   35 |   +1.03  617 |  +18.52  212 |  Oklahoma St.
  73  Ace Glass III             =  +4.23      287  |   +2.38  138 |   +1.84  178 |  +30.24   14 |  Vanderbilt
  74  Sananda Fru               =  +4.20      301  |   +0.51 1139 |   +3.69    6 |  +22.87   99 |  Marquette
  75  Coen Carr                 =  +4.20      263  |   +1.96  250 |   +2.24   95 |  +19.59  178 |  Michigan St.
  76  Adonis Ratliff            =  +4.19      240  |   +2.59  100 |   +1.59  281 |  +24.53   66 |  Southern California
  77  Amadou Seini              =  +4.18      168  |   +1.75  324 |   +2.44   62 |  +30.62   13 |  West Virginia
  78  Tyran Stokes              =  +4.18      285  |   +2.03  224 |   +2.15  107 |  +18.82  202 |  Kansas
  79  Jamichael Stillwell       =  +4.16      243  |   +1.31  548 |   +2.86   25 |  +24.13   72 |  Texas Tech
  80  Tyler Tejada              =  +4.16      317  |   +2.21  182 |   +1.95  147 |  +20.48  159 |  Cincinnati


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  81  Sam Lewis                 =  +4.16      364  |   +1.81  304 |   +2.35   74 |  +21.89  119 |  Virginia
  82  Eric Dailey Jr.           =  +4.14      327  |   +1.85  285 |   +2.29   86 |  +23.86   76 |  UCLA
  83  Braylon Mullins           =  +4.12      334  |   +3.26   32 |   +0.86  738 |  +16.81  276 |  UConn
  84  Matas Vokietaitis         =  +4.09      327  |   +1.42  470 |   +2.67   44 |  +24.44   69 |  Texas
  85  Miles Heide               =  +4.08      222  |   +1.35  519 |   +2.74   34 |  +22.29  111 |  Virginia Tech
  86  Moustapha Thiam           =  +4.08      230  |   +2.69   85 |   +1.38  397 |  +15.17  364 |  Michigan
  87  Tae Simmons               =  +4.08      253  |   +3.18   39 |   +0.90  703 |  +18.37  218 |  San Diego St.
  88  Thomas Haugh              =  +4.06      387  |   +3.49   20 |   +0.57  994 |  +13.92  414 |  Florida
  89  Ivan Kharchenkov          =  +4.02      351  |   +2.66   92 |   +1.36  411 |  +16.20  307 |  Arizona
  90  Seydou Traore             =  +4.02      249  |   +2.62   97 |   +1.40  388 |  +23.05   94 |  West Virginia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
  91  Trey Kaufman-Renn         =  +4.02      326  |   +1.22  593 |   +2.80   31 |  +17.86  237 |  Kansas
  92  Leroy Blyden Jr.          =  +4.02      359  |   +1.13  644 |   +2.89   20 |  +17.00  267 |  Kansas
  93  Miles Sadler              =  +4.01      355  |   +2.92   60 |   +1.09  583 |  +20.00  167 |  West Virginia
  94  Elijah Perryman           =  +4.01      213  |   +2.70   82 |   +1.31  442 |  +25.32   53 |  Cincinnati
  95  Chandler Bing             =  +4.00      297  |   +2.67   89 |   +1.33  431 |  +28.81   22 |  Vanderbilt
  96  Cooper Koch               =  +4.00      305  |   +2.27  167 |   +1.73  214 |  +19.11  193 |  Iowa
  97  Jacob Cofie               =  +4.00      288  |   +1.12  653 |   +2.87   23 |  +21.78  125 |  Southern California
  98  Sadiq White Jr.           =  +3.99      285  |   +2.09  209 |   +1.90  159 |  +21.85  122 |  Syracuse
  99  Kael Combs                =  +3.99      225  |   +2.70   83 |   +1.29  456 |  +21.86  121 |  Iowa
 100  Peter Bandelj             =  +3.99      315  |   +1.51  429 |   +2.47   59 |  +15.55  345 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 101  Nojus Indrusaitis         =  +3.98      324  |   +3.00   50 |   +0.98  656 |  +15.93  324 |  California
 102  Bryce Lindsay             =  +3.96      312  |   +2.86   66 |   +1.10  577 |  +22.82  101 |  Indiana
 103  Santiago Trouet           =  +3.93      254  |   +1.67  350 |   +2.26   91 |  +25.10   58 |  Ole Miss
 104  Martin Somerville         =  +3.93      264  |   +2.70   84 |   +1.23  490 |  +23.60   78 |  West Virginia
 105  Stefan Vaaks              =  +3.92      312  |   +3.45   23 |   +0.47 1100 |  +26.04   48 |  Illinois
 106  Layden Blocker            =  +3.92      334  |   +0.97  769 |   +2.95   17 |  +15.67  339 |  DePaul
 107  Flory Bidunga             =  +3.91      375  |   +2.62   96 |   +1.28  458 |  +11.24  596 |  Louisville
 108  Simon Majok               =  +3.85      212  |   +1.38  492 |   +2.47   61 |  +20.28  162 |  Nevada
 109  Kam Williams              =  +3.85      198  |   +1.17  630 |   +2.68   42 |  +16.82  274 |  Kentucky
 110  Tyler Boston              =  +3.84      353  |   +0.28 1389 |   +3.56    7 |  +17.23  256 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 111  Leon Bond III             =  +3.84      209  |   +1.03  722 |   +2.81   29 |  +24.68   63 |  Iowa St.
 112  Mason Williams            =  +3.81      287  |   +2.12  201 |   +1.69  237 |  +18.50  214 |  Seattle U
 113  Robert Fields             =  +3.80      307  |   +2.55  109 |   +1.25  479 |  +20.73  151 |  Texas St.
 114  Tamin Lipsey              =  +3.79      355  |   -0.46 2153 |   +4.25    2 |  +20.38  160 |  Iowa St.
 115  Abdi Bashir Jr.           =  +3.78      292  |   +2.80   73 |   +0.98  653 |  +24.67   64 |  LSU
 116  Jalen Shelley             =  +3.77      310  |   +2.75   77 |   +1.02  618 |  +19.65  173 |  Texas A&M
 117  Jackson McAndrew          =  +3.77      271  |   +3.45   24 |   +0.32 1255 |  +15.14  366 |  Creighton
 118  Hampton Sanders           =  +3.76      268  |   +2.96   57 |   +0.80  784 |  +16.30  303 |  Columbia
 119  Patrick Ngongba           =  +3.76      282  |   +0.94  792 |   +2.81   28 |  +17.99  232 |  Duke
 120  Gavin Hightower           =  +3.75      235  |   -0.23 1937 |   +3.98    3 |  +17.68  246 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 121  Jackson Shelstad          =  +3.74      428  |   +1.25  577 |   +2.49   57 |  +10.21  671 |  Louisville
 122  Lovro Urbiha              =  +3.74      309  |   +2.27  169 |   +1.47  350 |  +20.95  143 |  George Washington
 123  Keanu Dawes               =  +3.74      255  |   +1.86  280 |   +1.87  170 |  +19.90  168 |  Kansas
 124  Mihailo Petrovic          =  +3.73      222  |   +1.03  719 |   +2.70   37 |  +16.96  269 |  Seton Hall
 125  Brenen Lorient            =  +3.72      303  |   +2.53  113 |   +1.19  507 |  +20.89  146 |  West Virginia
 126  Daniel Freitag            =  +3.70      355  |   +3.26   30 |   +0.44 1133 |  +20.06  166 |  Oregon St.
 127  JJ Mandaquit              =  +3.69      396  |   +1.73  330 |   +1.96  144 |  +15.36  358 |  Arizona
 128  Mo Dioubate               =  +3.68      298  |   +2.37  140 |   +1.31  443 |  +22.79  103 |  LSU
 129  Jacob Walker              =  +3.68      359  |   +1.98  246 |   +1.70  232 |  +17.71  241 |  Oklahoma St.
 130  Davi Remagen              =  +3.68      316  |   +2.52  115 |   +1.16  529 |   +9.36  749 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 131  Chance Mallory            =  +3.67      346  |   +2.97   54 |   +0.71  872 |  +20.58  153 |  Virginia
 132  Jayden Ross               =  +3.67      354  |   +1.66  360 |   +2.01  130 |  +16.07  315 |  UConn
 133  Zak Smrekar               =  +3.65      367  |   +2.32  152 |   +1.33  435 |  +15.39  356 |  Boston College
 134  Pavle Nikolic             =  +3.64      190  |   +1.50  433 |   +2.14  109 |  +26.99   39 |  Murray St.
 135  Mike McNair, Jr.          =  +3.64      341  |   +2.27  168 |   +1.37  404 |  +11.30  590 |  Maryland
 136  Blake Ellwein             =  +3.64      109  |   +1.79  311 |   +1.85  177 |  +26.79   41 |  South Dakota St.
 137  Berke Buyuktuncel         =  +3.64      295  |   +2.47  125 |   +1.17  519 |  +27.58   34 |  Vanderbilt
 138  Silas Demary Jr.          =  +3.63      373  |   +2.28  165 |   +1.35  420 |  +14.59  389 |  UConn
 139  Brandon Benjamin          =  +3.62      239  |   +1.58  389 |   +2.04  123 |  +21.21  135 |  Boston College
 140  Brayden Fagbemi           =  +3.59      140  |   +1.01  734 |   +2.58   50 |  +26.83   40 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 141  Jason Rivera-Torres       =  +3.59      294  |   +0.99  755 |   +2.61   46 |  +15.90  327 |  High Point
 142  Aiden Sherrell            =  +3.59      349  |   +2.10  207 |   +1.49  337 |  +24.51   68 |  Indiana
 143  Jalen Cox                 =  +3.59      163  |   +1.08  681 |   +2.51   54 |  +30.87   12 |  Southern California
 144  Trevin Jirak              =  +3.58      227  |   +2.72   79 |   +0.86  739 |  +22.23  112 |  Iowa
 145  Vincent Iwuchukwu         =  +3.58      316  |   +3.70   15 |   -0.13 1769 |  +16.68  280 |  Georgetown
 146  Joel Foxwell              =  +3.57      409  |   +1.67  351 |   +1.91  157 |  +14.72  380 |  Arizona St.
 147  Omari Witherspoon         =  +3.56      297  |   +0.68  987 |   +2.88   22 |  +21.55  131 |  George Washington
 148  Baye Ndongo               =  +3.55      383  |   +2.26  171 |   +1.29  457 |  +15.48  352 |  Pittsburgh
 149  Isaac Garrett             =  +3.55      302  |   +2.08  213 |   +1.47  349 |  +18.00  231 |  High Point
 150  Seth Trimble              =  +3.54      246  |   +2.37  139 |   +1.17  520 |  +11.20  598 |  Louisville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 151  Josh Hubbard              =  +3.53      425  |   +2.04  221 |   +1.49  338 |  +11.39  582 |  Mississippi St.
 152  Jayden Leverett           =  +3.53      111  |   +1.82  301 |   +1.71  225 |  +38.81    1 |  Vanderbilt
 153  Kur Teng                  =  +3.50      179  |   +2.66   90 |   +0.84  751 |  +23.31   87 |  Michigan St.
 154  Tyshawn Archie            =  +3.50      160  |   +1.55  410 |   +1.94  148 |  +32.78    5 |  Texas A&M
 155  Elijah Williams           =  +3.49      221  |   +2.48  120 |   +1.01  629 |  +20.55  157 |  Baylor
 156  Chase McCarty             =  +3.49      232  |   +0.85  864 |   +2.64   45 |  +20.86  148 |  Houston
 157  Benjamin Bill             =  +3.48      302  |   +2.47  124 |   +1.01  628 |  +13.18  468 |  St. Bonaventure
 158  Thomas Dowd               =  +3.47      303  |   +0.24 1431 |   +3.23   14 |  +17.71  242 |  Auburn
 159  David Iweze               =  +3.46      117  |   +2.34  148 |   +1.12  555 |  +32.36    7 |  Cincinnati
 160  Ben Hammond               =  +3.46      352  |   +1.98  244 |   +1.48  340 |  +16.94  270 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 161  Blake Barkley             =  +3.46      260  |   +2.01  232 |   +1.45  356 |  +16.13  310 |  Grand Canyon
 162  DeWayne Brown II          =  +3.46      343  |   +1.04  712 |   +2.42   64 |  +13.43  459 |  Tennessee
 163  Keyshawn Hall             =  +3.45      414  |   +2.31  156 |   +1.14  536 |  +17.40  253 |  St. John's (NY)
 164  Paul Djobet               =  +3.45      373  |   +2.01  230 |   +1.44  367 |  +18.51  213 |  Texas St.
 165  Trent Pierce              =  +3.44      327  |   +2.19  183 |   +1.26  475 |  +13.65  433 |  Missouri
 166  Derek Dixon               =  +3.44      402  |   +1.64  365 |   +1.81  186 |  +14.93  374 |  Arizona
 167  BJ Davis                  =  +3.44      361  |   +0.84  866 |   +2.60   47 |  +11.55  572 |  Creighton
 168  Damarius Owens            =  +3.42      208  |   +1.35  517 |   +2.07  118 |  +24.79   60 |  Marquette
 169  Sam Alexis                =  +3.42      219  |   +2.82   71 |   +0.60  969 |  +24.52   67 |  Indiana
 170  Gavin Walsh               =  +3.42      340  |   +3.19   37 |   +0.22 1373 |  +13.54  441 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 171  Rodney Brown Jr.          =  +3.41      263  |   +1.05  710 |   +2.37   71 |  +15.39  357 |  Seton Hall
 172  Quentin Jones             =  +3.41      413  |   +2.87   65 |   +0.55 1011 |  +14.73  379 |  Saint Louis
 173  Kyler Theophile           =  +3.41      280  |   +2.24  177 |   +1.17  517 |  +11.75  561 |  Kennesaw St.
 174  Tim Ibukunoluwa           =  +3.41      502  |   +2.00  234 |   +1.41  384 |   +8.26  825 |  Siena
 175  Chauncey Wiggins          =  +3.40      164  |   +2.17  185 |   +1.23  491 |  +15.67  338 |  Gonzaga
 176  Leonardo Marangon         =  +3.39      202  |   +1.48  447 |   +1.92  154 |  +15.86  331 |  Providence
 177  Ilias Kamardine           =  +3.39      342  |   +1.17  624 |   +2.22   97 |  +20.61  152 |  Ole Miss
 178  Delrecco Gillespie        =  +3.39      298  |   +1.26  570 |   +2.13  113 |  +19.15  190 |  Houston
 179  Javan Buchanan            =  +3.37      241  |   +1.78  317 |   +1.59  283 |  +22.48  106 |  West Virginia
 180  Nick Dorn                 =  +3.37      255  |   +1.80  308 |   +1.58  291 |  +24.76   61 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 181  Luka Bogavac              =  +3.37      198  |   +1.33  528 |   +2.04  124 |  +21.86  120 |  Oklahoma St.
 182  Chance Gladden            =  +3.37      303  |   +3.30   28 |   +0.07 1544 |  +14.09  407 |  San Diego St.
 183  Nikos Chitikoudis         =  +3.36      213  |   +0.97  770 |   +2.39   68 |  +17.83  239 |  Xavier
 184  Isaac Williams            =  +3.36      266  |   +1.48  449 |   +1.89  165 |  +18.21  224 |  Baylor
 185  Latrell Allmond           =  +3.33      204  |   +1.74  328 |   +1.60  279 |  +23.40   84 |  Oklahoma St.
 186  Toni Bryant               =  +3.33      336  |   +1.35  515 |   +1.98  140 |  +15.39  355 |  Missouri
 187  Justin Ray                =  +3.33      348  |   +3.97    8 |   -0.64 2317 |  +15.94  322 |  Wake Forest
 188  Jamichael Davis           =  +3.33      252  |   +2.41  134 |   +0.92  695 |  +17.11  263 |  Rutgers
 189  Alex Condon               =  +3.33      341  |   +2.03  223 |   +1.30  453 |  +13.83  419 |  Florida
 190  Somto Cyril               =  +3.32      267  |   +1.35  523 |   +1.97  141 |  +26.47   45 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 191  Armelo Boone              =  +3.32      281  |   +0.96  775 |   +2.36   73 |   +8.93  785 |  Western Ky.
 192  Collin Chandler           =  +3.31      268  |   +3.56   19 |   -0.25 1897 |  +19.32  187 |  BYU
 193  Brandon Bass Jr.          =  +3.31      238  |   +2.65   93 |   +0.66  920 |  +18.61  206 |  Florida St.
 194  Preston Edmead            =  +3.28      397  |   +3.97    9 |   -0.69 2358 |  +14.04  409 |  NC State
 195  Will Hornseth             =  +3.28      316  |   +2.57  106 |   +0.71  866 |  +26.19   46 |  Utah St.
 196  Ismaila Diagne            =  +3.28      291  |   +1.11  656 |   +2.17  105 |   +9.48  739 |  San Francisco
 197  Christian Bliss           =  +3.27      263  |   +0.99  750 |   +2.28   87 |  +15.50  350 |  Stanford
 198  Blake Harper              =  +3.27      347  |   +2.33  150 |   +0.94  681 |  +12.34  514 |  VCU
 199  Dra Gibbs-Lawhorn         =  +3.26      296  |   +1.13  647 |   +2.13  114 |  +20.93  144 |  Texas Tech
 200  Dante Allen               =  +3.25      372  |   +1.64  363 |   +1.61  270 |  +22.17  113 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 201  London Jemison            =  +3.25      216  |   +3.40   25 |   -0.14 1782 |  +14.98  372 |  Alabama
 202  Abass Bodija              =  +3.25      262  |   +0.86  854 |   +2.39   70 |  +13.86  416 |  Fordham
 203  Mason Williams            =  +3.25      230  |   +2.40  136 |   +0.85  747 |  +15.68  336 |  Kentucky
 204  John Blackwell            =  +3.24      339  |   +1.58  390 |   +1.67  243 |  +16.53  288 |  Duke
 205  Garwey Dual               =  +3.24      204  |   +1.99  241 |   +1.25  478 |  +17.22  257 |  Syracuse
 206  Dame Sarr                 =  +3.22      325  |   +1.26  571 |   +1.97  143 |  +17.22  258 |  Duke
 207  Layne Taylor              =  +3.22      434  |   +1.53  420 |   +1.70  234 |   +9.91  697 |  Arkansas St.
 208  Luke Ertel                =  +3.22      239  |   +2.63   95 |   +0.60  970 |  +11.47  578 |  Purdue
 209  Corey Hadnot II           =  +3.21      240  |   +1.33  530 |   +1.89  166 |  +22.04  114 |  Houston
 210  Mercy Miller              =  +3.20      343  |   +2.70   81 |   +0.50 1071 |  +19.47  183 |  Houston


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 211  Kellen Pickett            =  +3.20      346  |   +2.36  145 |   +0.84  749 |  +12.69  499 |  Wright St.
 212  MJ Collins                =  +3.20      328  |   +1.65  362 |   +1.55  303 |  +18.44  216 |  Cincinnati
 213  Caden Hinker              =  +3.19      293  |   +2.64   94 |   +0.54 1015 |  +11.73  563 |  Lamar University
 214  Aidan Mahaney             =  +3.19      242  |   +1.95  254 |   +1.24  485 |  +18.41  217 |  UC Santa Barbara
 215  Michael Gray Jr.          =  +3.18      210  |   +0.60 1066 |   +2.58   49 |  +16.26  304 |  Wichita St.
 216  Christian Collins         =  +3.17      212  |   +1.65  361 |   +1.52  325 |  +20.57  154 |  Southern California
 217  Taj DeGourville           =  +3.17      230  |   +1.59  383 |   +1.58  292 |  +21.92  118 |  Nebraska
 218  DJ Thomas                 =  +3.15      286  |   +0.38 1285 |   +2.77   33 |  +18.10  228 |  TCU
 219  Jalen Stokes              =  +3.14      305  |   +1.52  424 |   +1.62  266 |  +13.42  460 |  UC Davis
 220  Gustav Winther            =  +3.14      203  |   +2.08  214 |   +1.07  600 |  +10.34  664 |  Evansville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 221  Drew Cooper               =  +3.14      171  |   +1.70  340 |   +1.44  366 |   +5.73 1054 |  Southeast Mo. St.
 222  Jalen Reece               =  +3.14      163  |   +1.42  473 |   +1.72  216 |  +26.62   43 |  Texas A&M
 223  Damon Wilkinson           =  +3.14      224  |   +1.41  480 |   +1.73  213 |  +22.93   97 |  Nebraska
 224  Adam Olsen                =  +3.13      279  |   +1.42  475 |   +1.71  223 |  +17.23  255 |  Auburn
 225  Semaj Stampley            =  +3.13      242  |   +2.97   55 |   +0.16 1437 |  +13.80  424 |  South Dakota St.
 226  RJ Keene                  =  +3.12      162  |   +1.45  462 |   +1.67  240 |  +19.56  179 |  NC State
 227  Brandon Lee               =  +3.12      318  |   +3.04   46 |   +0.08 1537 |  +12.26  523 |  James Madison
 228  Arafan Diane              =  +3.12      191  |   +1.18  619 |   +1.94  150 |  +24.55   65 |  Houston
 229  Rodney Rice               =  +3.11      379  |   +1.57  401 |   +1.54  314 |  +15.96  318 |  Southern California
 230  Luke Wilson               =  +3.10      261  |   +1.66  358 |   +1.45  358 |  +20.13  164 |  Syracuse


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 231  Tom Koppens               =  +3.10      245  |   +2.51  116 |   +0.59  974 |   +9.73  719 |  CSU Bakersfield
 232  Jason Schofield           =  +3.10      235  |   +2.34  147 |   +0.75  825 |  +14.17  403 |  Loyola Chicago
 233  Connor May                =  +3.10      162  |   +0.66 1004 |   +2.43   63 |   +9.66  723 |  Yale
 234  Bryson Howard             =  +3.09      118  |   +1.46  456 |   +1.63  262 |  +28.09   28 |  Duke
 235  William Berg              =  +3.09      270  |   +1.55  409 |   +1.53  318 |  +14.95  373 |  Wichita St.
 236  Isiah Harwell             =  +3.08      314  |   +2.69   86 |   +0.39 1178 |  +10.99  614 |  Gonzaga
 237  Junior County             =  +3.07      196  |   +1.52  422 |   +1.55  304 |  +18.92  198 |  UConn
 238  KJ Lewis                  =  +3.05      327  |   +1.22  590 |   +1.82  182 |  +18.57  210 |  Southern California
 239  Solomon Callaghan         =  +3.04      333  |   +1.94  257 |   +1.10  581 |  +23.95   74 |  Utah St.
 240  Efrem Johnson             =  +3.03      211  |   +2.16  189 |   +0.87  727 |  +18.87  200 |  Virginia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 241  Juke Harris               =  +3.03      309  |   +0.80  905 |   +2.23   96 |  +13.97  411 |  Tennessee
 242  Isaac Carr                =  +3.03      285  |   +1.27  568 |   +1.76  200 |  +16.73  279 |  Wake Forest
 243  Isaiah West               =  +3.02      254  |   +0.18 1495 |   +2.84   26 |  +10.40  660 |  Belmont
 244  Tyler Betsey              =  +3.02      369  |   +1.85  288 |   +1.17  514 |  +15.49  351 |  BYU
 245  François Wibaut           =  +3.02      212  |   +1.59  381 |   +1.42  377 |  +14.22  401 |  Penn St.
 246  Zymicah Wilkins           =  +3.01      196  |   +3.22   34 |   -0.21 1847 |  +19.72  171 |  NC State
 247  Jordan Ross               =  +3.01      311  |   +2.39  137 |   +0.62  958 |  +13.69  432 |  California
 248  Braedan Lue               =  +3.01      189  |   +1.00  742 |   +2.01  132 |  +17.96  233 |  Tennessee
 249  Riley Allenspach          =  +3.01      161  |   +2.44  130 |   +0.57  991 |  +24.85   59 |  Cincinnati
 250  Aaron McGee               =  +2.99      322  |   +1.49  439 |   +1.50  334 |  +13.72  430 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 251  Joson Sanon               =  +2.98      270  |   +2.37  143 |   +0.62  961 |  +20.57  155 |  West Virginia
 252  Nasir Meyer               =  +2.98      369  |   +1.40  488 |   +1.58  288 |  +13.72  428 |  Wyoming
 253  Kingston Tosi             =  +2.98      320  |   +1.85  286 |   +1.13  552 |  +23.93   75 |  Utah St.
 254  Damari Wheeler-Thomas     =  +2.98      361  |   +2.60   99 |   +0.37 1189 |  +13.64  435 |  Boise St.
 255  Kimani Hamilton           =  +2.97      309  |   +1.32  538 |   +1.66  245 |  +12.75  493 |  Mississippi St.
 256  Juan Fernández            =  +2.97      320  |   +1.09  673 |   +1.88  167 |  +13.34  462 |  South Carolina
 257  Kellen Thames             =  +2.97      305  |   +1.42  472 |   +1.55  305 |  +17.70  245 |  Saint Louis
 258  Taylen Kinney             =  +2.96      338  |   +2.06  217 |   +0.89  707 |  +15.31  360 |  Kansas
 259  Jaden Bailes              =  +2.96      233  |   +0.63 1034 |   +2.33   77 |  +18.59  209 |  Seattle U
 260  Chance Westry             =  +2.95      258  |   +1.23  588 |   +1.72  215 |  +15.04  370 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 261  Blue Cain                 =  +2.95      394  |   +1.15  634 |   +1.79  188 |  +13.30  464 |  Georgia
 262  Karson Templin            =  +2.94      279  |   +2.69   87 |   +0.26 1331 |  +24.71   62 |  Utah St.
 263  Tomislav Buljan           =  +2.93      285  |   +2.48  122 |   +0.45 1116 |  +11.95  548 |  Maryland
 264  Brooks Bahr               =  +2.91      182  |   +1.31  545 |   +1.61  273 |  +18.92  197 |  BYU
 265  Thierry Darlan            =  +2.91      241  |   +3.26   31 |   -0.35 1989 |  +11.13  604 |  Santa Clara
 266  Jonathan Powell           =  +2.91      469  |   +1.05  709 |   +1.86  173 |  +13.48  452 |  Pittsburgh
 267  DJ Hall                   =  +2.90      361  |   +2.43  132 |   +0.47 1099 |  +17.19  259 |  Texas St.
 268  Jack Stanton              =  +2.89      269  |   +2.16  190 |   +0.73  843 |   +7.38  897 |  Princeton
 269  Jaylen Crocker-Johnson    =  +2.89      365  |   +2.53  112 |   +0.36 1209 |  +14.50  392 |  Minnesota
 270  Brock Harding             =  +2.89      403  |   +2.31  154 |   +0.58  986 |  +14.64  384 |  TCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 271  Anthony Robinson II       =  +2.89      260  |   +1.52  426 |   +1.37  408 |  +16.11  311 |  Florida St.
 272  Elijah Crawford           =  +2.88      359  |   +1.47  450 |   +1.41  383 |   +9.88  701 |  Villanova
 273  Jarin Stevenson           =  +2.88      333  |   +1.62  374 |   +1.26  470 |   +6.81  941 |  North Carolina
 274  Kenny Noland              =  +2.88      145  |   +0.82  880 |   +2.06  120 |  +17.70  243 |  Michigan
 275  Brian Carter Jr.          =  +2.87      291  |   +1.52  423 |   +1.35  419 |   +5.20 1104 |  William & Mary
 276  Derrion Reid              =  +2.87      325  |   +1.09  671 |   +1.78  192 |  +14.60  388 |  Oklahoma
 277  Armoni Zeigler            =  +2.86      376  |   +1.26  572 |   +1.61  274 |  +13.51  447 |  Boston College
 278  Boden Kapke               =  +2.86      260  |   +2.15  193 |   +0.71  862 |  +23.20   92 |  Nebraska
 279  Jasper Johnson            =  +2.86      159  |   +1.04  716 |   +1.82  184 |  +15.71  335 |  Oregon
 280  Nick Janowski             =  +2.85      399  |   +1.29  554 |   +1.56  302 |  +14.63  387 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 281  Dylan Mingo               =  +2.84      263  |   +0.94  793 |   +1.90  158 |  +16.73  278 |  Baylor
 282  Nolan Adekunle            =  +2.84      296  |   +1.82  299 |   +1.02  625 |  +21.15  137 |  Virginia
 283  Tristan Reed              =  +2.84      254  |   +1.57  395 |   +1.27  466 |  +13.14  470 |  Mississippi St.
 284  Dillon Battie             =  +2.84      287  |   +2.51  117 |   +0.32 1248 |  +13.97  410 |  Wichita St.
 285  Na'jai Hines              =  +2.83      275  |   +2.25  175 |   +0.58  980 |  +15.64  341 |  UConn
 286  Kayden Mingo              =  +2.82      323  |   +1.78  318 |   +1.04  609 |  +13.61  437 |  Baylor
 287  Latrell Davis             =  +2.81      325  |   +2.27  166 |   +0.54 1020 |  +12.14  537 |  San Diego St.
 288  Kyan Evans                =  +2.81      393  |   +1.89  270 |   +0.91  697 |  +13.92  413 |  Minnesota
 289  Jahari Long               =  +2.81      318  |   +1.25  578 |   +1.56  299 |  +14.09  408 |  Wichita St.
 290  Eduardo Klafke            =  +2.81      401  |   +2.52  114 |   +0.29 1298 |  +12.30  519 |  Butler


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 291  Ben Kopetzki              =  +2.81      342  |   +1.02  730 |   +1.79  190 |   +5.67 1062 |  App State
 292  Fred Payne                =  +2.81      348  |   +3.01   49 |   -0.20 1846 |   +9.92  696 |  Oregon
 293  Miro Little               =  +2.80      223  |   +1.17  622 |   +1.63  258 |  +18.48  215 |  UC Santa Barbara
 294  Luke Almodovar            =  +2.80      293  |   +2.42  133 |   +0.38 1183 |   +4.63 1149 |  Memphis
 295  Jayden Reid               =  +2.80      422  |   +1.43  468 |   +1.38  401 |   +4.72 1138 |  Memphis
 296  Eemeli Yalaho             =  +2.79      177  |   +2.89   63 |   -0.09 1729 |  +19.45  184 |  NC State
 297  Legend Smiley             =  +2.79      347  |   +3.04   47 |   -0.24 1885 |  +19.09  194 |  Oregon St.
 298  Mark Morano               =  +2.79      251  |   +1.41  478 |   +1.38  398 |  +23.54   79 |  Syracuse
 299  Kahmare Holmes            =  +2.78      209  |   +1.91  266 |   +0.87  730 |  +18.19  226 |  DePaul
 300  Acaden Lewis              =  +2.77      426  |   +1.47  453 |   +1.31  446 |  +22.00  115 |  Miami (FL)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 301  Jaxon Kohler              =  +2.77      311  |   +2.24  180 |   +0.54 1025 |  +16.60  285 |  BYU
 302  Sonny Wilson              =  +2.77      477  |   +3.17   40 |   -0.40 2057 |   +8.87  789 |  South Fla.
 303  Bruce Branch III          =  +2.76      379  |   -0.04 1725 |   +2.80   30 |  +15.55  344 |  BYU
 304  Divine Ugochukwu          =  +2.75      258  |   +0.72  954 |   +2.03  128 |  +22.29  110 |  LSU
 305  Markus Burton             =  +2.75      332  |   +1.98  245 |   +0.77  811 |  +21.71  127 |  Indiana
 306  Andrija Grbovic           =  +2.74      166  |   +0.98  757 |   +1.75  204 |  +21.43  133 |  Oklahoma St.
 307  Antwone Woolfolk          =  +2.73      252  |   +0.80  895 |   +1.93  152 |  +12.36  512 |  Miami (OH)
 308  Aaron Bradshaw            =  +2.72      227  |   +1.05  706 |   +1.67  239 |   +8.80  796 |  Tennessee St.
 309  Amarri Monroe             =  +2.71      270  |   +2.26  174 |   +0.46 1114 |  +18.95  196 |  Syracuse
 310  Xaivian Lee               =  +2.71      274  |   -0.08 1766 |   +2.79   32 |  +11.53  573 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 311  Kyle Jorgensen            =  +2.71      384  |   +1.57  397 |   +1.14  539 |   +7.24  913 |  Colorado St.
 312  Ryder Frost               =  +2.71      186  |   +1.07  684 |   +1.63  259 |  +23.44   83 |  George Washington
 313  Malik Presley             =  +2.70      150  |   +1.19  611 |   +1.51  331 |  +23.24   88 |  George Mason
 314  Vangelis Zougris          =  +2.70      374  |   +2.78   75 |   -0.08 1709 |  +10.61  639 |  Saint Mary's (CA)
 315  Rowan Brumbaugh           =  +2.69      257  |   +0.89  828 |   +1.80  187 |  +13.84  417 |  SMU
 316  Myles Colvin              =  +2.68      217  |   +1.05  703 |   +1.63  260 |  +19.06  195 |  Cincinnati
 317  Tahj Staveskie            =  +2.68      285  |   +0.64 1019 |   +2.04  125 |  +12.80  491 |  Akron
 318  Jordan Butler             =  +2.68      174  |   +1.61  375 |   +1.07  596 |  +16.97  268 |  Furman
 319  Skyy Clark                =  +2.68      393  |   +2.26  170 |   +0.42 1148 |  +18.68  205 |  LSU
 320  Ahmad Nowell              =  +2.68      241  |   +1.87  278 |   +0.81  774 |  +15.92  325 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 321  Anthony Brown Jr          =  +2.67      202  |   +1.02  729 |   +1.65  249 |  +26.69   42 |  Vanderbilt
 322  Garrett Sundra            =  +2.66      300  |   +1.48  448 |   +1.19  508 |  +11.75  562 |  James Madison
 323  Rylan Griffen             =  +2.66      291  |   +0.18 1490 |   +2.47   60 |  +15.12  367 |  Texas A&M
 324  Elijah Fisher             =  +2.65      328  |   +1.41  482 |   +1.24  482 |  +12.20  530 |  Seton Hall
 325  Andrija Jelavic           =  +2.64      315  |   +1.62  370 |   +1.02  621 |  +10.06  685 |  Ohio St.
 326  T.O. Barrett              =  +2.64      166  |   +0.35 1316 |   +2.30   84 |  +28.74   23 |  Vanderbilt
 327  Isaiah Denis              =  +2.64      115  |   +1.32  535 |   +1.32  439 |  +19.13  191 |  North Carolina
 328  Churchill Abass           =  +2.64      182  |   +2.12  204 |   +0.52 1038 |  +10.74  629 |  UCF
 329  Azavier Robinson          =  +2.63      216  |   +2.58  102 |   +0.05 1571 |  +25.30   54 |  UCLA
 330  Petar Majstorovic         =  +2.63      328  |   +1.83  295 |   +0.80  779 |   +8.79  797 |  Pepperdine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 331  Terry Copeland Jr.        =  +2.63      192  |   -0.06 1734 |   +2.68   40 |  +16.23  306 |  Seton Hall
 332  Dimp Pernell              =  +2.63      311  |   +0.44 1221 |   +2.18  102 |  +19.55  180 |  Texas St.
 333  Tate Sage                 =  +2.63      239  |   +1.20  607 |   +1.43  372 |  +18.19  227 |  Iowa
 334  Mading Kuany              =  +2.62      129  |   +0.98  762 |   +1.64  255 |  +21.96  116 |  Georgia
 335  Alex Samodurov            =  +2.61      128  |   +1.08  679 |   +1.53  319 |  +17.26  254 |  North Carolina
 336  Ben Roseborough           =  +2.61      297  |   +1.85  290 |   +0.77  814 |  +10.24  670 |  Towson
 337  Pop Isaacs                =  +2.61      325  |   +1.42  469 |   +1.18  509 |  +13.84  418 |  Oklahoma
 338  Sharron Young             =  +2.60      318  |   +0.73  947 |   +1.87  169 |   +5.85 1043 |  Western Ky.
 339  Patton Pinkins            =  +2.60      299  |   +0.74  941 |   +1.87  171 |  +20.84  149 |  Ole Miss
 340  Tariq Francis             =  +2.60      331  |   +1.80  307 |   +0.80  778 |  +13.08  478 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 341  Darin Smith, Jr.          =  +2.59      223  |   +2.44  129 |   +0.15 1445 |  +16.58  286 |  Rutgers
 342  James Scott               =  +2.59      336  |   +1.88  273 |   +0.71  863 |  +13.72  429 |  Georgia
 343  Wes Enis                  =  +2.59      426  |   +2.01  229 |   +0.58  985 |   +9.14  770 |  Creighton
 344  Tyler Johnson             =  +2.59      269  |   +0.80  903 |   +1.79  189 |  +15.33  359 |  Virginia Tech
 345  Luigi Suigo               =  +2.59      294  |   +0.89  825 |   +1.69  236 |   +9.13  771 |  Villanova
 346  Roko Prkačin              =  +2.58      330  |   +2.47  123 |   +0.10 1493 |   +9.91  698 |  Penn St.
 347  Malique Ewin              =  +2.58      280  |   +2.24  178 |   +0.34 1232 |  +10.68  636 |  Oregon
 348  Xavion Staton             =  +2.58      310  |   +2.48  121 |   +0.09 1511 |  +20.10  165 |  Oregon St.
 349  Keitenn Bristow           =  +2.56      147  |   +0.99  756 |   +1.57  294 |  +16.90  271 |  Alabama
 350  Donovan Atwell            =  +2.55      240  |   -0.02 1707 |   +2.57   51 |  +17.65  249 |  Texas Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 351  Bangot Dak                =  +2.54      186  |   +1.51  427 |   +1.03  614 |  +27.70   33 |  Vanderbilt
 352  Felix Kossaras            =  +2.54      275  |   +1.09  668 |   +1.45  354 |  +20.49  158 |  George Washington
 353  Marcus Scurry             =  +2.54      200  |   +1.85  287 |   +0.69  886 |  +11.56  571 |  SFA
 354  Jakub Nečas               =  +2.53      289  |   +1.00  738 |   +1.53  320 |  +15.55  346 |  South Carolina
 355  Davion Thompson           =  +2.53      337  |   +2.07  216 |   +0.47 1110 |  +13.14  471 |  Arkansas
 356  Jacob Bannarbie           =  +2.53      263  |   +1.22  591 |   +1.31  445 |  +10.61  640 |  Providence
 357  Josh Pascarelli           =  +2.53      426  |   +0.93  801 |   +1.60  275 |   +5.07 1112 |  Colorado St.
 358  Christian Gurdak          =  +2.53      275  |   +2.15  191 |   +0.37 1190 |  +13.80  423 |  Rutgers
 359  Dillan Shaw               =  +2.52      413  |   +1.66  357 |   +0.87  734 |  +13.08  476 |  Arizona St.
 360  CJ Worsham                =  +2.52      189  |   +1.87  275 |   +0.65  940 |   +5.47 1085 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 361  Rihards Vavers            =  +2.52      353  |   +1.63  369 |   +0.89  711 |   +5.53 1075 |  Memphis
 362  Trent Lincoln             =  +2.51      158  |   +0.67  997 |   +1.84  179 |  +23.53   80 |  TCU
 363  Jerrell Colbert           =  +2.51      153  |   +0.94  791 |   +1.57  297 |  +16.79  277 |  McNeese
 364  Josiah Lake II            =  +2.50      389  |   +2.16  188 |   +0.34 1236 |  +18.03  229 |  Oregon St.
 365  Daniel Culberson          =  +2.50      133  |   +0.89  829 |   +1.61  269 |  +12.68  500 |  CSUN
 366  Tru Washington            =  +2.49      369  |   +0.78  920 |   +1.72  218 |  +11.05  609 |  Xavier
 367  Josiah Moseley            =  +2.49      168  |   -0.39 2090 |   +2.88   21 |  +25.86   49 |  Texas Tech
 368  Nikola Dzepina            =  +2.49      355  |   +1.46  454 |   +1.02  624 |   +6.13 1011 |  Washington
 369  Keyshuan Tillery          =  +2.48      386  |   +1.86  282 |   +0.62  957 |   +9.78  709 |  Charlotte
 370  Ethan Roberts             =  +2.48      310  |   +0.94  794 |   +1.54  313 |  +14.75  377 |  Notre Dame


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 371  Michael Cooper            =  +2.48      329  |   +1.68  349 |   +0.80  782 |  +11.30  591 |  California
 372  Gavin Ward                =  +2.47      267  |   +1.61  378 |   +0.87  732 |   +4.51 1165 |  William & Mary
 373  Nolan Minessale           =  +2.47      230  |   +0.36 1302 |   +2.11  116 |  +20.33  161 |  Marquette
 374  Warren Keel               =  +2.45      277  |   +2.09  211 |   +0.37 1198 |   -0.18 1592 |  Radford
 375  Fredrick King             =  +2.45      151  |   +1.94  255 |   +0.51 1057 |  +13.24  465 |  Creighton
 376  Rubén Prey                =  +2.45      355  |   +0.73  942 |   +1.72  220 |  +15.87  329 |  St. John's (NY)
 377  George Kimble III         =  +2.44      218  |   +1.10  662 |   +1.35  422 |  +16.15  309 |  Auburn
 378  Chase Thompson            =  +2.44      348  |   +0.13 1537 |   +2.31   80 |   +5.54 1074 |  Clemson
 379  Oziyah Sellers            =  +2.44      395  |   +0.68  990 |   +1.76  198 |  +11.90  550 |  SMU
 380  Lateef Patrick Jr         =  +2.44      306  |   +3.05   45 |   -0.62 2293 |  +11.29  592 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 381  Drew Fielder              =  +2.43      274  |   +2.46  126 |   -0.04 1673 |   +7.24  914 |  Alabama
 382  Kalek House               =  +2.42      243  |   +1.13  649 |   +1.30  452 |  +12.19  532 |  Xavier
 383  Colin Porter              =  +2.42      137  |   +1.37  504 |   +1.05  605 |  +21.76  126 |  Marquette
 384  Corey Stephenson          =  +2.42      321  |   +0.77  922 |   +1.65  248 |  +19.13  192 |  Ole Miss
 385  Torey Alston              =  +2.41      281  |   +2.95   58 |   -0.53 2192 |  +13.17  469 |  VCU
 386  Evan Ipsaro               =  +2.41      295  |   +1.37  502 |   +1.04  610 |  +10.44  653 |  Miami (OH)
 387  Mackenzie Mgbako          =  +2.41      333  |   +1.29  556 |   +1.12  559 |  +16.65  282 |  Texas A&M
 388  Parker Gerrits            =  +2.41      302  |   +0.69  978 |   +1.71  224 |  +14.25  400 |  Wyoming
 389  Cord Stansberry           =  +2.41      140  |   +1.62  371 |   +0.78  798 |  +11.66  566 |  Missouri
 390  Malachi Moreno            =  +2.40      312  |   +2.89   61 |   -0.49 2157 |   +9.76  713 |  Kentucky


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 391  Justin Begg               =  +2.40      293  |   +1.42  474 |   +0.98  652 |   +1.99 1388 |  Sam Houston
 392  Kristian Payne            =  +2.40      123  |   +0.85  861 |   +1.54  310 |  +14.27  399 |  CSU Bakersfield
 393  Matthew Willenborg        =  +2.40      283  |   +1.57  399 |   +0.83  764 |   +8.33  818 |  Cal St. Fullerton
 394  Antwane Daniels           =  +2.39      162  |   +0.25 1417 |   +2.13  111 |  +13.04  480 |  Kennesaw St.
 395  Kolby King                =  +2.38      225  |   +1.53  416 |   +0.85  744 |  +15.93  323 |  Auburn
 396  Carmelo Pacheco           =  +2.37      258  |   +3.11   43 |   -0.74 2398 |   +7.92  854 |  UCF
 397  Jaden Toombs              =  +2.37      328  |   +2.05  220 |   +0.33 1245 |  +13.75  427 |  SMU
 398  Kamrin Oriol              =  +2.37      187  |   +2.26  172 |   +0.12 1481 |  +15.26  361 |  Akron
 399  Anthony Felesi            =  +2.37      348  |   +0.23 1439 |   +2.14  108 |  +15.95  320 |  Oklahoma St.
 400  Austin Rapp               =  +2.37      239  |   +1.40  484 |   +0.96  665 |   +9.80  708 |  Wisconsin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 401  Caleb Williams            =  +2.37      210  |   +1.79  313 |   +0.58  983 |  +15.11  368 |  Auburn
 402  Shaun Arnold              =  +2.37      221  |   +0.93  802 |   +1.44  363 |  +12.30  521 |  Tennessee Tech
 403  Sam Hughes                =  +2.36      351  |   +1.10  660 |   +1.26  474 |   +7.35  901 |  Boston U.
 404  Cameron Williams          =  +2.36      115  |   +1.36  513 |   +1.00  636 |  +27.94   30 |  Duke
 405  Dior Johnson              =  +2.36      427  |   +2.01  231 |   +0.35 1222 |   +5.47 1086 |  UCF
 406  Dominick Stewart          =  +2.35      362  |   +1.33  529 |   +1.02  619 |   +7.34  906 |  Richmond
 407  Sebastian Wilkins         =  +2.35      199  |   +0.59 1069 |   +1.76  202 |  +17.09  264 |  Duke
 408  Bobby Durkin              =  +2.35      294  |   +1.69  344 |   +0.66  919 |  +14.65  383 |  Minnesota
 409  Robert Miller III         =  +2.34      198  |   +1.39  489 |   +0.95  673 |  +22.84  100 |  Miami (FL)
 410  Jalen Haynes              =  +2.34      358  |   +1.97  249 |   +0.37 1192 |   +9.33  752 |  Southern Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 411  Rakim Chaney              =  +2.33      344  |   +0.48 1171 |   +1.85  175 |   +7.42  894 |  Valparaiso
 412  Rueben Chinyelu           =  +2.33      293  |   +3.08   44 |   -0.75 2411 |  +13.50  448 |  Florida
 413  Tyler Perkins             =  +2.33      391  |   +0.36 1304 |   +1.97  142 |   +7.89  856 |  Villanova
 414  Khadim Mboup              =  +2.32      234  |   +0.61 1056 |   +1.72  221 |  +16.00  316 |  BYU
 415  Dylan Grant               =  +2.32      235  |   +0.56 1100 |   +1.76  201 |  +13.81  421 |  Charlotte
 416  Ty Owens                  =  +2.32      285  |   +1.55  412 |   +0.77  808 |   +9.76  711 |  Tennessee Tech
 417  Billy Richmond III        =  +2.32      375  |   +1.38  494 |   +0.94  684 |  +11.85  555 |  Arkansas
 418  Austin Herro              =  +2.31      250  |   +1.81  303 |   +0.50 1063 |   +9.19  766 |  St. Thomas (MN)
 419  Ofri Naveh                =  +2.31      300  |   +1.51  432 |   +0.80  780 |   +4.23 1195 |  Middle Tenn.
 420  Trey Parker               =  +2.31      279  |   +0.28 1395 |   +2.03  127 |  +12.32  517 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 421  Amari Evans               =  +2.30      208  |   +1.80  306 |   +0.50 1065 |  +25.29   55 |  Texas
 422  Mekhi Wallace             =  +2.30      118  |   +0.86  850 |   +1.43  370 |   +5.79 1049 |  A&M-Corpus Christi
 423  Bubz Alvarez              =  +2.30      244  |   +1.31  543 |   +0.99  649 |  +12.30  520 |  Houston Christian
 424  Jacobe Coleman            =  +2.29      336  |   +0.40 1270 |   +1.89  162 |   +1.13 1465 |  Sam Houston
 425  Jacob Patrick             =  +2.29      101  |   +1.38  499 |   +0.91  699 |  +23.47   82 |  SMU
 426  Jan Vide                  =  +2.29      117  |   +0.53 1127 |   +1.76  199 |  +25.21   56 |  Virginia
 427  Jeremiah Wilkinson        =  +2.29      220  |   +0.74  938 |   +1.54  311 |  +18.30  220 |  Arkansas
 428  Jordan Burks              =  +2.28      268  |   +2.28  163 |   +0.00 1634 |  +15.53  348 |  Oklahoma St.
 429  Jax Kerr                  =  +2.28      210  |   +2.28  164 |   +0.00 1637 |  +19.63  175 |  Saint Louis
 430  Jake Ensminger            =  +2.28      348  |   +0.61 1051 |   +1.67  242 |   +8.70  802 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 431  Jaxon Johnson             =  +2.28      181  |   +1.02  727 |   +1.26  472 |   +9.83  705 |  Utah
 432  Jonah Butler              =  +2.28      154  |   +1.49  436 |   +0.79  792 |  +16.36  297 |  Stony Brook
 433  Chris Howell              =  +2.27      222  |   +1.57  398 |   +0.70  875 |  +12.24  525 |  New Mexico
 434  Juslin Bodo Bodo          =  +2.27      165  |   +1.54  414 |   +0.72  848 |  +19.60  176 |  Baylor
 435  Alvaro Folgueiras         =  +2.26      333  |   +1.79  309 |   +0.47 1103 |   +9.61  726 |  Louisville
 436  Cavin Holden              =  +2.26      290  |   +2.06  218 |   +0.20 1392 |   +3.68 1246 |  Montana St.
 437  Lefteris Liotopoulos      =  +2.26      202  |   +0.88  830 |   +1.37  405 |  +18.00  230 |  St. John's (NY)
 438  Cade Phillips             =  +2.26      143  |   +0.81  892 |   +1.45  357 |  +30.08   16 |  Texas A&M
 439  Logan Carey               =  +2.25      205  |   +0.99  754 |   +1.27  465 |  +15.03  371 |  Saint Joseph's
 440  Tylik Weeks               =  +2.24      376  |   +1.07  689 |   +1.18  512 |   +4.14 1203 |  Memphis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 441  Braden East               =  +2.24      151  |   +0.89  823 |   +1.34  423 |  +22.80  102 |  Houston
 442  Tahaad Pettiford          =  +2.23      274  |   +1.98  243 |   +0.25 1341 |  +14.39  397 |  Auburn
 443  Jean Aranguren            =  +2.23      300  |   +2.00  233 |   +0.23 1368 |  +18.33  219 |  George Washington
 444  Avantae Parker            =  +2.23      343  |   +1.06  695 |   +1.17  516 |   +2.48 1350 |  Queens (NC)
 445  Kanon Catchings           =  +2.23      363  |   +1.05  702 |   +1.18  511 |  +12.02  544 |  Georgia
 446  ZZ Clark                  =  +2.23      226  |   +1.40  485 |   +0.82  767 |   +5.28 1094 |  William & Mary
 447  Josh Gatete               =  +2.23      216  |   +1.57  393 |   +0.65  932 |   +9.49  738 |  Air Force
 448  Deron Rippey Jr.          =  +2.22      142  |   +0.33 1329 |   +1.89  164 |  +21.44  132 |  Duke
 449  Kaspar Sepp               =  +2.22      221  |   +1.36  507 |   +0.86  741 |   +8.85  791 |  Cornell
 450  Gallagher Placide         =  +2.22      271  |   +1.35  524 |   +0.87  725 |  +16.60  284 |  Wake Forest


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 451  Mantas Juzenas            =  +2.22      458  |   +2.12  202 |   +0.10 1505 |   +8.91  786 |  Saint Mary's (CA)
 452  Noah Barnett              =  +2.21      325  |   +2.57  105 |   -0.36 2007 |   +4.03 1215 |  Vermont
 453  Cam Hutson                =  +2.21      217  |   +1.47  451 |   +0.74  836 |  +18.61  208 |  Saint Louis
 454  Luke Moore                =  +2.21      300  |   +1.06  694 |   +1.15  535 |   +0.73 1511 |  Central Ark.
 455  Patrick Wessler           =  +2.21      341  |   +1.66  355 |   +0.54 1016 |  +11.11  607 |  UNCW
 456  Martin Carrere            =  +2.20      119  |   +1.26  569 |   +0.94  679 |  +28.16   27 |  Virginia
 457  Jayden Thomas             =  +2.20      193  |   +0.57 1095 |   +1.64  257 |   +3.90 1228 |  North Dakota
 458  Jaden Henley              =  +2.20      350  |   +0.12 1546 |   +2.08  117 |  +10.48  649 |  Grand Canyon
 459  Jordan Pope               =  +2.20      329  |   +1.79  315 |   +0.41 1151 |  +15.60  343 |  Texas A&M
 460  B.J. Edwards              =  +2.19      331  |   +1.43  467 |   +0.76  820 |  +12.31  518 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 461  Parker Robinson           =  +2.19      157  |   +1.77  321 |   +0.42 1149 |  +22.32  108 |  Oklahoma St.
 462  Gabriel Pozzato           =  +2.18      212  |   +1.62  373 |   +0.56 1000 |  +16.35  298 |  Xavier
 463  Christian Hammond         =  +2.18      300  |   +2.12  205 |   +0.06 1560 |  +13.54  442 |  NC State
 464  Micah Robinson            =  +2.18      397  |   +2.12  200 |   +0.05 1572 |  +13.46  456 |  TCU
 465  Caleb Williams            =  +2.18      268  |   +1.44  463 |   +0.74  841 |  +14.51  390 |  Georgetown
 466  Jared Turner              =  +2.17      316  |   +1.95  251 |   +0.22 1376 |   +7.93  852 |  Old Dominion
 467  Tavari Johnson            =  +2.17      335  |   +2.10  206 |   +0.07 1547 |   +5.55 1072 |  Col. of Charleston
 468  Baraka Okojie             =  +2.17      336  |   -0.01 1694 |   +2.18  103 |  +14.39  396 |  George Mason
 469  Derwin Hodge              =  +2.17      200  |   +0.52 1131 |   +1.64  251 |   +2.81 1321 |  South Carolina St.
 470  Daniel Jacobsen           =  +2.17      346  |   +2.02  226 |   +0.14 1456 |   +8.17  829 |  Purdue


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 471  Fedor Zugic               =  +2.16      235  |   +0.57 1089 |   +1.59  282 |  +11.24  597 |  Santa Clara
 472  Efe Demirel               =  +2.16      297  |   +0.86  851 |   +1.30  454 |  +10.60  641 |  Grand Canyon
 473  Shon Abaev                =  +2.14      191  |   +0.98  761 |   +1.16  526 |  +21.84  123 |  Florida St.
 474  Barrington Hargress       =  +2.14      383  |   +1.85  289 |   +0.29 1289 |   +6.52  974 |  Colorado
 475  Elyjah Freeman            =  +2.14      302  |   +1.29  557 |   +0.85  745 |  +20.57  156 |  Texas
 476  Arminas Vilkas            =  +2.14      246  |   +1.37  501 |   +0.76  819 |   +7.38  898 |  UT Martin
 477  Darrion Williams          =  +2.13      254  |   +1.35  522 |   +0.79  793 |  +16.37  295 |  Texas Tech
 478  Jace Whiting              =  +2.13      244  |   +1.92  264 |   +0.21 1383 |  +11.71  564 |  UTEP
 479  Jack Benter               =  +2.13      294  |   +1.48  442 |   +0.65  937 |   +9.51  737 |  Purdue
 480  Josh Scovens              =  +2.12      418  |   +1.00  741 |   +1.12  561 |  +13.21  467 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 481  Matas Deniusas            =  +2.11      265  |   +1.08  682 |   +1.04  611 |  +14.74  378 |  Rhode Island
 482  Terrence Hill Jr.         =  +2.11      324  |   -0.15 1849 |   +2.27   89 |  +11.59  568 |  Tennessee
 483  ROBBIE.AVILA              =  +2.11      159  |   +1.50  434 |   +0.61  965 |  +16.09  313 |  TCU
 484  Jaylen Lawal              =  +2.11      298  |   +0.49 1161 |   +1.61  268 |  +10.85  623 |  Tulsa
 485  Emmanuel Manyuon          =  +2.11      338  |   -0.16 1856 |   +2.26   90 |   +8.40  815 |  Marshall
 486  Sekou Konneh              =  +2.10      222  |   +1.93  263 |   +0.18 1417 |  +12.16  535 |  San Diego
 487  Drayton Jones             =  +2.09      314  |   +1.55  407 |   +0.54 1023 |  +12.06  541 |  Butler
 488  RJ Johnson                =  +2.09      327  |   +0.61 1052 |   +1.48  342 |  +10.15  673 |  Mississippi St.
 489  C.J. Cox                  =  +2.09      328  |   +2.58  104 |   -0.49 2152 |   +8.29  822 |  Purdue
 490  Jordan Watford            =  +2.09      422  |   +2.31  157 |   -0.22 1865 |   +1.30 1447 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 491  Aginaldo Neto             =  +2.09      383  |   +1.20  605 |   +0.88  714 |  +11.38  583 |  Boise St.
 492  Kamai Samuels             =  +2.09      266  |   +2.70   80 |   -0.62 2296 |  +10.05  686 |  Tennessee Tech
 493  Kevin Patton Jr.          =  +2.08      247  |   +1.77  319 |   +0.31 1265 |   -2.64 1814 |  Bethune-Cookman
 494  Max Weisbrod              =  +2.08      367  |   +3.60   18 |   -1.52 2954 |   +6.69  948 |  NIU
 495  Anthony Ponga             =  +2.08      281  |   +1.57  400 |   +0.51 1053 |   +6.86  940 |  Cal St. Fullerton
 496  Denzel Aberdeen           =  +2.08      339  |   +2.28  160 |   -0.21 1850 |  +11.31  588 |  Florida
 497  DeMarcus Surratt          =  +2.08      245  |   +1.91  267 |   +0.17 1424 |   +1.22 1456 |  Bellarmine
 498  Ayden Evans               =  +2.07      251  |   +0.31 1353 |   +1.76  197 |   +1.10 1468 |  Maine
 499  Karim Rtail               =  +2.07      210  |   +3.18   38 |   -1.11 2691 |   +5.49 1081 |  Campbell
 500  Justin Pippen             =  +2.07      344  |   +2.22  181 |   -0.15 1789 |   +7.03  932 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 501  Jahnathan Lamothe         =  +2.07      262  |   +0.21 1458 |   +1.86  172 |  +10.87  621 |  UNCW
 502  Samis Calderon            =  +2.06      298  |   +0.12 1547 |   +1.94  149 |  +11.82  557 |  Butler
 503  Zoom Diallo               =  +2.06      314  |   +0.65 1014 |   +1.41  382 |   +9.56  732 |  Kentucky
 504  Kalu Anya                 =  +2.06      168  |   +0.44 1222 |   +1.61  267 |  +21.02  140 |  Virginia
 505  Trent Perry               =  +2.06      309  |   +0.34 1323 |   +1.72  217 |  +19.63  174 |  UCLA
 506  Dorian Grosber            =  +2.06      451  |   +1.40  487 |   +0.65  927 |   +0.66 1516 |  Northeastern
 507  Aden Holloway             =  +2.05      316  |   +1.70  342 |   +0.36 1212 |   +4.12 1206 |  Alabama
 508  Blake Buchanan            =  +2.04      250  |   -0.32 2031 |   +2.36   72 |  +19.83  169 |  Iowa St.
 509  Tristan Vukotic           =  +2.03      122  |   +1.69  343 |   +0.34 1230 |  +13.52  445 |  Rice
 510  Caleb Embeya              =  +2.03      211  |   +1.56  405 |   +0.48 1096 |  +10.44  655 |  Towson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 511  Colben Landrew            =  +2.03      358  |   +0.88  835 |   +1.16  530 |  +11.44  579 |  UConn
 512  Edwin Suarez Jr.          =  +2.03      150  |   +2.08  212 |   -0.05 1683 |   +8.13  833 |  Temple
 513  Chris Loofe               =  +2.03      265  |   +0.80  896 |   +1.23  492 |  +12.36  511 |  Tulsa
 514  Louie Semona              =  +2.03      159  |   +1.31  541 |   +0.72  855 |  +11.43  580 |  Illinois St.
 515  Zach Halligan             =  +2.03      193  |   +0.56 1107 |   +1.47  348 |  +13.50  450 |  Akron
 516  Enel St. Bernard          =  +2.03      289  |   +0.96  778 |   +1.06  601 |   +1.46 1432 |  Sam Houston
 517  Jordan Smith Jr           =  +2.02      339  |   +1.95  253 |   +0.06 1559 |  +10.24  669 |  Arkansas
 518  Isaiah Sy                 =  +2.01      218  |   +0.31 1357 |   +1.70  230 |  +12.73  495 |  San Diego St.
 519  Joah Chappelle            =  +2.01      230  |   +0.68  991 |   +1.34  430 |   +7.84  862 |  Tulane
 520  Reed Bailey               =  +2.01      148  |   +0.91  810 |   +1.10  582 |  +19.25  188 |  St. John's (NY)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 521  JRob Croy                 =  +2.01      225  |   +1.94  259 |   +0.07 1546 |  +17.91  235 |  Arizona St.
 522  Tajh Ariza                =  +2.01      211  |   +0.45 1208 |   +1.56  300 |   +9.40  745 |  Oregon
 523  Mike Nwoko                =  +2.01      296  |   +0.46 1196 |   +1.55  308 |  +11.88  553 |  Xavier
 524  CJ Shaw                   =  +2.00      246  |   +0.58 1080 |   +1.42  375 |  +15.94  321 |  UC Santa Barbara
 525  Sayerr Senghore           =  +2.00       99  |   +1.81  302 |   +0.19 1404 |  +13.53  444 |  Binghamton
 526  Jahari Williamson         =  +2.00      331  |   +0.48 1172 |   +1.51  328 |   +7.21  919 |  Pepperdine
 527  Alex Zakheim              =  +1.99      181  |   +0.90  818 |   +1.09  584 |  +11.71  565 |  Boston U.
 528  Magoon Gwath              =  +1.99      233  |   +0.31 1349 |   +1.68  238 |  +13.77  425 |  DePaul
 529  Mason Bendinger           =  +1.99      177  |   +1.84  292 |   +0.15 1452 |  +11.75  560 |  Western Mich.
 530  Sebastian Rancik          =  +1.99      418  |   +1.99  240 |   -0.01 1645 |  +11.99  546 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 531  Kendyl Sanders            =  +1.98      127  |   +1.32  532 |   +0.66  914 |  +18.20  225 |  Mississippi St.
 532  Chris Tadjo               =  +1.98      213  |   +0.64 1024 |   +1.34  426 |  +12.20  529 |  Santa Clara
 533  Joe Sterling              =  +1.98      154  |   +1.25  576 |   +0.73  846 |  +24.21   70 |  Texas
 534  Paulius Murauskas         =  +1.96      426  |   +1.27  563 |   +0.69  891 |  +12.50  506 |  Arizona St.
 535  Hayden Jones              =  +1.96      171  |   +0.63 1030 |   +1.33  437 |   +5.86 1041 |  Wisconsin
 536  Bryce Slay                =  +1.96      387  |   +1.31  547 |   +0.65  929 |   +7.52  890 |  Marshall
 537  Frankquon Sherman         =  +1.95      241  |   +0.50 1159 |   +1.46  353 |  +13.44  458 |  High Point
 538  Xavier Edmonds            =  +1.95      295  |   +1.30  552 |   +0.66  925 |  +15.20  363 |  TCU
 539  Kai Shinholster           =  +1.95      194  |   +0.45 1210 |   +1.50  335 |  +13.65  434 |  Minnesota
 540  Paul McNeil, Jr.          =  +1.95      422  |   +1.62  372 |   +0.33 1244 |  +11.13  605 |  NC State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 541  Josiah Sanders            =  +1.95      117  |   +1.31  539 |   +0.63  952 |   +2.75 1327 |  Montana
 542  Braden Frager             =  +1.94      382  |   +1.63  366 |   +0.31 1262 |  +18.89  199 |  Nebraska
 543  Jaylen Benard             =  +1.94      386  |   +1.83  297 |   +0.12 1477 |   +3.01 1309 |  Longwood
 544  Adrian Wooley             =  +1.94      392  |   +1.66  354 |   +0.28 1310 |   +7.80  866 |  Louisville
 545  Joshua Dent               =  +1.94      450  |   +2.00  235 |   -0.06 1697 |   +8.49  808 |  Saint Mary's (CA)
 546  Maper Maker               =  +1.94      108  |   +2.37  141 |   -0.43 2095 |  +21.18  136 |  Arkansas
 547  Naithan George            =  +1.93      427  |   +0.70  974 |   +1.23  489 |  +12.58  501 |  Pittsburgh
 548  Ilija Milijasevic         =  +1.93      312  |   +1.32  531 |   +0.61  966 |  +11.13  606 |  Wright St.
 549  Alex Steen                =  +1.93      217  |   +2.12  203 |   -0.19 1829 |  +15.67  337 |  Florida St.
 550  Alex Lloyd                =  +1.93      139  |   +2.13  199 |   -0.20 1840 |  +19.59  177 |  Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 551  Elzie Harrington          =  +1.92      321  |   +1.00  739 |   +0.92  692 |  +10.69  634 |  San Diego St.
 552  Qayden Samuels            =  +1.92      262  |   +2.05  219 |   -0.13 1771 |   +5.93 1032 |  Alabama
 553  Jadis Jones               =  +1.92      192  |   +0.08 1594 |   +1.84  180 |  +15.41  354 |  Southern California
 554  Austin Swartz             =  +1.92      357  |   +1.13  642 |   +0.79  796 |   +8.73  799 |  Creighton
 555  Franck Kepnang            =  +1.91      111  |   -0.26 1970 |   +2.17  104 |  +15.92  326 |  Kentucky
 556  Zvonimir Ivisic           =  +1.89      145  |   +0.42 1244 |   +1.47  347 |  +23.99   73 |  Illinois
 557  Braden Hausen             =  +1.89      350  |   +0.81  889 |   +1.08  589 |  +11.09  608 |  High Point
 558  Noah Taitz                =  +1.89      153  |   +0.81  887 |   +1.08  590 |   +3.14 1299 |  Lindenwood
 559  Jalen Haralson            =  +1.89      218  |   +1.87  277 |   +0.02 1610 |  +12.22  526 |  Tennessee
 560  Bubu Benjamin             =  +1.89      320  |   +0.59 1074 |   +1.30  451 |   +7.25  910 |  Old Dominion


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 561  Khaden Bennett            =  +1.89      347  |   +1.61  377 |   +0.28 1308 |  +12.11  540 |  Wyoming
 562  Hudson Greer              =  +1.88      237  |   -0.11 1795 |   +1.99  137 |  +10.12  676 |  Creighton
 563  Jacob Lanier              =  +1.88      101  |   +1.00  746 |   +0.88  719 |  +27.44   35 |  Nebraska
 564  Amani Hansberry           =  +1.88      336  |   +1.71  339 |   +0.17 1425 |  +13.62  436 |  Virginia Tech
 565  Martin Kheil              =  +1.87      187  |   +0.13 1542 |   +1.75  206 |   +8.11  835 |  Iona
 566  Owen Foxwell              =  +1.87      349  |   +0.54 1122 |   +1.34  428 |   +5.72 1055 |  Wisconsin
 567  Luca Vincini              =  +1.87      139  |   +0.95  784 |   +0.92  691 |  +16.31  302 |  San Diego St.
 568  Koren Johnson             =  +1.87      189  |   -0.02 1703 |   +1.89  163 |   +6.31  992 |  Portland St.
 569  Roman Domon               =  +1.87      437  |   +1.36  512 |   +0.51 1052 |  +17.70  244 |  Murray St.
 570  Cole Franklin             =  +1.87      252  |   +0.85  863 |   +1.02  623 |   +6.53  970 |  North Texas


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 571  Imanuel Zorgvol           =  +1.87      201  |   +0.56 1101 |   +1.31  447 |   +1.43 1436 |  Hofstra
 572  Tristian Ford             =  +1.87      355  |   +2.96   56 |   -1.10 2680 |   +7.24  911 |  Dayton
 573  Gavin Placide             =  +1.87      388  |   +1.08  675 |   +0.78  801 |  +13.08  475 |  Wake Forest
 574  Justin Kirby              =  +1.86      279  |   +0.61 1060 |   +1.26  471 |   +9.56  731 |  Miami (OH)
 575  Keoni Sacco               =  +1.86      115  |   +1.57  396 |   +0.29 1288 |  +20.13  163 |  Saint Joseph's
 576  Kent Jackson              =  +1.86      377  |   +0.71  960 |   +1.15  533 |   +0.61 1521 |  North Florida
 577  Tre Holloman              =  +1.86      328  |   +1.08  677 |   +0.78  806 |   +8.29  821 |  Grand Canyon
 578  Jaden Brown               =  +1.86      135  |   +0.19 1481 |   +1.67  244 |  +12.71  497 |  Fairfield
 579  Evan Chatman              =  +1.86      201  |   -0.45 2139 |   +2.31   81 |  +15.16  365 |  Baylor
 580  Efeosa Oliogu-Elabor      =  +1.86      268  |   +0.85  860 |   +1.00  634 |  +15.07  369 |  George Mason


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 581  Jasen Green               =  +1.85      206  |   +1.30  550 |   +0.55 1004 |   +9.22  765 |  Creighton
 582  Trey McKenney             =  +1.85      401  |   +2.24  176 |   -0.39 2037 |   +6.23 1002 |  Michigan
 583  Jacolb Fredson-Cole       =  +1.85      403  |   +1.95  252 |   -0.10 1740 |   +3.55 1258 |  Georgia St.
 584  Kajus Kublickas           =  +1.85      295  |   +0.57 1083 |   +1.27  463 |   +2.74 1328 |  South Dakota
 585  Jakai Newton              =  +1.85      364  |   +0.19 1474 |   +1.65  246 |   +2.63 1338 |  UMass Lowell
 586  Fawaz "Tacko" Ifaola      =  +1.84      220  |   +1.84  291 |   +0.00 1636 |   +4.37 1178 |  Fla. Atlantic
 587  Jonah Hinton              =  +1.84      301  |   +1.45  461 |   +0.39 1177 |  +13.93  412 |  Rhode Island
 588  Michael Phillips II       =  +1.83      144  |   +0.73  945 |   +1.10  575 |  +23.66   77 |  Marquette
 589  Braeden Shrewsberry       =  +1.83      373  |   +2.37  144 |   -0.53 2190 |  +10.68  635 |  Notre Dame
 590  Aaron McBride             =  +1.83      303  |   +0.41 1258 |   +1.42  378 |   +5.22 1098 |  LMU (CA)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 591  Mark Mitchell             =  +1.83      242  |   +1.53  418 |   +0.30 1275 |  +16.32  300 |  Missouri
 592  Aleksas Bieliauskas       =  +1.83      290  |   +0.44 1231 |   +1.39  392 |  +10.98  615 |  South Carolina
 593  Davante Hackett           =  +1.83      210  |   +1.41  481 |   +0.42 1146 |  +10.43  657 |  Tennessee Tech
 594  Kam Craft                 =  +1.82      359  |   +1.38  497 |   +0.45 1125 |   +8.11  836 |  Georgia Tech
 595  Jackson Fields            =  +1.82      289  |   +1.63  368 |   +0.19 1398 |   +8.01  843 |  Georgia Tech
 596  Cooper Bowser             =  +1.82      300  |   +0.23 1438 |   +1.59  285 |  +13.50  449 |  Arkansas
 597  Zach Bleshoy              =  +1.82      281  |   +1.58  391 |   +0.24 1356 |   +7.38  896 |  Chattanooga
 598  Marcus Spears Jr.         =  +1.81      264  |   +0.31 1361 |   +1.50  332 |  +19.44  185 |  Texas
 599  Jake Fiegen               =  +1.81      381  |   -0.02 1702 |   +1.83  181 |   +7.99  846 |  Villanova
 600  Austin Maurer             =  +1.81      252  |   -0.75 2391 |   +2.56   52 |   +9.19  767 |  Stanford


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 601  Andrew Meadow             =  +1.81      287  |   +1.90  269 |   -0.10 1735 |   +7.61  882 |  Oregon
 602  Bryson Tiller             =  +1.80      351  |   +1.07  686 |   +0.73  842 |  +10.04  687 |  Missouri
 603  Jeremiah Anderson         =  +1.80      227  |   +0.83  877 |   +0.98  660 |   +1.28 1450 |  Merrimack
 604  Martay Barnes             =  +1.80      178  |   +0.64 1026 |   +1.16  522 |  +14.29  398 |  Florida St.
 605  Braydon Hawthorne         =  +1.80      176  |   +0.97  768 |   +0.83  765 |  +12.55  502 |  Kentucky
 606  Niccolo Moretti           =  +1.80      292  |   +1.56  404 |   +0.24 1360 |  +10.59  643 |  Lamar University
 607  Martin Kalu               =  +1.80      266  |   +1.42  471 |   +0.38 1186 |   +5.00 1116 |  Col. of Charleston
 608  Brogan Madson             =  +1.80      225  |   +1.03  717 |   +0.76  817 |   +9.24  763 |  St. Thomas (MN)
 609  Jaylon Dean-Vines         =  +1.79      226  |   +1.10  663 |   +0.69  888 |   +9.69  721 |  McNeese
 610  Macon Emory               =  +1.79      220  |   +0.72  956 |   +1.07  593 |  +11.95  547 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 611  Nate Pickens              =  +1.79      214  |   +0.80  898 |   +0.99  648 |  +15.44  353 |  BYU
 612  Justin Román              =  +1.79      227  |   +0.46 1203 |   +1.33  433 |   +7.56  885 |  FIU
 613  Joey Chammaa              =  +1.79      395  |   +0.99  751 |   +0.80  786 |   +6.73  946 |  San Jose St.
 614  Nordin Kapic              =  +1.78      342  |   +1.72  333 |   +0.06 1561 |   +1.19 1462 |  Campbell
 615  Andrew Phillips           =  +1.78      190  |   +1.59  382 |   +0.19 1401 |  +19.76  170 |  George Washington
 616  Mason Klabo               =  +1.78      277  |   +2.85   67 |   -1.08 2667 |   +5.80 1047 |  Illinois St.
 617  Austin Parks              =  +1.78      270  |   +0.64 1025 |   +1.14  542 |   +4.60 1153 |  Toledo
 618  Gavin Sykes               =  +1.77      278  |   +0.33 1335 |   +1.44  361 |  +13.52  446 |  TCU
 619  Logan Imes                =  +1.77      251  |   +0.75  930 |   +1.01  626 |  +10.71  633 |  Notre Dame
 620  Kaden Gumbs               =  +1.77      227  |   +1.05  708 |   +0.72  857 |  +19.49  181 |  Texas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 621  Alex Couto                =  +1.76      150  |   +1.36  508 |   +0.40 1164 |   +5.16 1105 |  Oral Roberts
 622  Jayden Jones              =  +1.76      219  |   -0.37 2073 |   +2.13  110 |   +4.58 1156 |  Tennessee St.
 623  Kash Polk                 =  +1.76      181  |   +1.14  640 |   +0.63  956 |   +4.60 1154 |  Jacksonville St.
 624  Jason Scott               =  +1.76       98  |   +1.66  356 |   +0.10 1496 |   +2.91 1317 |  Cal Poly
 625  Teagan Moore              =  +1.76      311  |   +0.79  907 |   +0.96  668 |   +5.12 1108 |  Western Ky.
 626  David Douglas Jr.         =  +1.75      333  |   +1.59  385 |   +0.17 1429 |   +6.42  982 |  NIU
 627  Isaia Howard              =  +1.75      270  |   +1.46  455 |   +0.29 1291 |  +13.61  438 |  Iowa
 628  Jonas Nichols             =  +1.75      135  |   +1.72  334 |   +0.03 1607 |  +14.46  394 |  Houston Christian
 629  Acen Jimenez              =  +1.75      173  |   +1.11  658 |   +0.64  947 |   +8.65  804 |  Dartmouth
 630  Panagiotis Pagonis        =  +1.75      251  |   +0.71  964 |   +1.04  612 |   +4.32 1185 |  Drexel


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 631  Max Vanlaningham          =  +1.74      112  |   +0.21 1455 |   +1.53  317 |   +3.94 1221 |  Long Beach St.
 632  Braden Pierce             =  +1.74      229  |   +0.36 1307 |   +1.38  396 |   +7.22  917 |  Col. of Charleston
 633  Trey Green                =  +1.74      384  |   +2.10  208 |   -0.36 1995 |  +12.17  533 |  Saint Louis
 634  Owen Freeman              =  +1.74      177  |   +2.13  197 |   -0.40 2053 |  +14.50  393 |  Auburn
 635  Trent Mosquera            =  +1.73      317  |   +1.32  534 |   +0.42 1150 |   +8.00  845 |  Tennessee Tech
 636  Spencer Mahoney           =  +1.73      141  |   +0.83  878 |   +0.91  701 |   +3.99 1216 |  Denver
 637  Tyrell Ward               =  +1.73      128  |   +1.29  558 |   +0.44 1127 |  +17.77  240 |  VCU
 638  Marcus Millender          =  +1.73      363  |   +1.17  625 |   +0.56  999 |  +12.12  539 |  Georgia
 639  Jovan Milicevic           =  +1.73      338  |   +0.33 1338 |   +1.40  389 |  +10.89  620 |  Xavier
 640  Jason Crowe Jr            =  +1.72      405  |   +1.17  631 |   +0.56 1002 |   +9.76  712 |  Missouri


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 641  Cooper Campbell           =  +1.72      312  |   +1.68  348 |   +0.04 1589 |   +6.56  964 |  Liberty
 642  CJ Brown                  =  +1.72      324  |   +1.15  635 |   +0.57  990 |  +12.36  513 |  High Point
 643  Sader Servilus            =  +1.72      148  |   +0.06 1617 |   +1.65  247 |  +11.37  584 |  Valparaiso
 644  TJ Drain                  =  +1.71      150  |   +1.84  293 |   -0.12 1763 |  +11.48  577 |  Liberty
 645  Jojo McIver               =  +1.71      304  |   +0.73  950 |   +0.98  655 |   +5.47 1084 |  Colorado St.
 646  AJ Levine                 =  +1.71      139  |   +0.17 1501 |   +1.54  312 |   +9.84  704 |  Penn
 647  Zaide Lowery              =  +1.70      248  |   -0.07 1754 |   +1.78  193 |   +7.90  855 |  Dayton
 648  Davis Fogle               =  +1.70      371  |   +0.74  940 |   +0.96  669 |   +6.63  955 |  Gonzaga
 649  PJ Haggerty               =  +1.70      323  |   +0.07 1606 |   +1.63  264 |  +10.97  616 |  Texas A&M
 650  Harry Bates               =  +1.70      235  |   +0.56 1105 |   +1.14  541 |   +1.05 1476 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 651  Brad Longcor III          =  +1.70      313  |   +1.74  326 |   -0.05 1681 |   +8.23  826 |  Santa Clara
 652  Brayden Gross             =  +1.70      227  |   +1.70  341 |   -0.01 1646 |   +6.62  956 |  NIU
 653  Connor Igoe               =  +1.69      355  |   +0.09 1572 |   +1.60  276 |   +7.92  853 |  Columbia
 654  Jameel Brown              =  +1.69      209  |   +0.18 1491 |   +1.51  330 |   +8.23  827 |  Delaware
 655  Jeremiah Jackson          =  +1.69      349  |   +1.86  281 |   -0.17 1805 |   +7.87  858 |  Southern Ill.
 656  Ben Waller                =  +1.68      189  |   +1.93  261 |   -0.25 1895 |   +4.33 1184 |  UC Riverside
 657  Brant Byers               =  +1.68      283  |   -0.28 1992 |   +1.95  146 |   +9.08  776 |  Penn St.
 658  Ben Defty                 =  +1.67      216  |   +0.33 1333 |   +1.34  424 |  +16.37  296 |  Arizona St.
 659  Caleb Sanders             =  +1.67      352  |   +2.82   69 |   -1.15 2733 |   +6.13 1010 |  Tennessee Tech
 660  Kevin Overton             =  +1.67      246  |   -0.40 2097 |   +2.06  119 |  +14.46  395 |  Auburn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 661  Anton Bonke               =  +1.66      153  |   -0.05 1731 |   +1.72  219 |  +17.04  265 |  Michigan St.
 662  Jimmy Oladokun Jr.        =  +1.66      270  |   +0.38 1291 |   +1.28  460 |   +6.57  963 |  Rice
 663  Chaz Watson               =  +1.66      277  |   +1.18  616 |   +0.48 1092 |   +9.29  757 |  Arkansas St.
 664  Jayden Tyler              =  +1.66      160  |   +0.45 1216 |   +1.21  497 |   +0.50 1537 |  Youngstown St.
 665  Marcus Kell               =  +1.65      286  |   +1.79  314 |   -0.13 1772 |  +10.02  689 |  Furman
 666  Rikus Schulte             =  +1.65      178  |   +1.08  676 |   +0.57  992 |  +12.92  487 |  Fordham
 667  Andreas Holst             =  +1.65      138  |   +2.00  237 |   -0.35 1985 |   +6.61  958 |  FIU
 668  Shawn Simmons II          =  +1.64      126  |   +0.82  883 |   +0.83  762 |  +17.19  260 |  Houston Christian
 669  Michael Zanoni            =  +1.64      406  |   +1.32  536 |   +0.32 1258 |   +4.79 1130 |  Penn
 670  Brooklyn Hicks            =  +1.63      303  |   +0.49 1160 |   +1.14  540 |   +2.39 1359 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 671  Justin Nordin             =  +1.63      126  |   +0.19 1476 |   +1.44  365 |   +0.96 1487 |  Navy
 672  Eric Michaels             =  +1.63      238  |   +0.41 1257 |   +1.22  496 |   +4.39 1175 |  American
 673  Riccardo Greppi           =  +1.62      203  |   +0.01 1667 |   +1.61  272 |   +1.76 1406 |  Sam Houston
 674  Renars Sondors            =  +1.62      197  |   +1.68  347 |   -0.06 1695 |  +12.13  538 |  Wyoming
 675  Oskar Giltay              =  +1.62      179  |   -0.12 1805 |   +1.74  210 |  +15.66  340 |  UConn
 676  Adrian Myers              =  +1.62      302  |   +0.59 1070 |   +1.03  616 |   +9.26  762 |  James Madison
 677  Dez White                 =  +1.62      199  |   +1.05  704 |   +0.57  996 |   +6.05 1016 |  Temple
 678  Jonathan Moss             =  +1.62      192  |   +0.10 1566 |   +1.51  327 |   +6.04 1018 |  App State
 679  Jevon Hill                =  +1.61      244  |   +1.61  376 |   -0.01 1647 |   +9.01  781 |  San Diego
 680  Brewer Carruth            =  +1.61      111  |   -0.14 1836 |   +1.75  203 |   +4.34 1183 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 681  Matt Able                 =  +1.61      344  |   +2.14  196 |   -0.53 2187 |   +4.36 1180 |  North Carolina
 682  Myles Rigsby              =  +1.61      308  |   -0.18 1880 |   +1.79  191 |   +9.99  690 |  Tulsa
 683  Conrad Martinez           =  +1.61      198  |   +0.68  994 |   +0.93  686 |  +14.20  402 |  High Point
 684  Christian Jones           =  +1.61      255  |   +1.37  506 |   +0.24 1359 |  +17.87  236 |  Murray St.
 685  Cam Scott                 =  +1.61      353  |   +2.58  103 |   -0.97 2590 |   +2.49 1348 |  Temple
 686  Tanner Davis              =  +1.60      113  |   +1.08  680 |   +0.52 1042 |   +9.30  754 |  Utah Valley
 687  Jaquay Randolph           =  +1.59      321  |   +1.35  520 |   +0.25 1352 |   +0.49 1539 |  Portland St.
 688  Andrea Holden             =  +1.59      293  |   +1.20  604 |   +0.39 1176 |  +11.03  611 |  Wright St.
 689  Miles Rubin               =  +1.59      272  |   +0.60 1065 |   +0.99  647 |  +11.31  589 |  Tennessee
 690  Kobi Pearson              =  +1.59      136  |   +0.48 1169 |   +1.11  572 |  +10.83  626 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 691  Ladji Coulibaly           =  +1.59      146  |   +0.45 1215 |   +1.14  538 |  +17.02  266 |  Seattle U
 692  Derin Saran               =  +1.59      381  |   +2.31  155 |   -0.73 2390 |   +5.99 1024 |  Richmond
 693  Teodor Simic              =  +1.58      196  |   +0.66 1009 |   +0.93  687 |   +2.01 1386 |  UT Arlington
 694  Tyler Jackson             =  +1.58      143  |   +0.57 1084 |   +1.01  631 |   +0.84 1495 |  Hampton
 695  Jonathan Barton           =  +1.58      209  |   -0.61 2268 |   +2.19  100 |   +8.14  832 |  Towson
 696  Chris Davis Jr            =  +1.58      421  |   +1.34  526 |   +0.24 1354 |   +7.65  877 |  South Fla.
 697  Davion Hannah             =  +1.57      171  |   -0.07 1750 |   +1.65  250 |  +16.40  292 |  South Carolina
 698  Elijah Moore              =  +1.57      328  |   +1.51  431 |   +0.07 1550 |   +7.20  921 |  McNeese
 699  Elisee Assui              =  +1.57      277  |   +0.89  824 |   +0.68  900 |  +12.38  510 |  Florida St.
 700  BJ Plummer                =  +1.57      245  |   -0.04 1720 |   +1.61  271 |   +1.62 1421 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 701  Filip Petkovski           =  +1.57      281  |   +0.73  946 |   +0.84  750 |   +5.56 1071 |  UT Martin
 702  Keyon Kensie Jr.          =  +1.57      170  |   +0.90  819 |   +0.67  907 |  +10.45  652 |  Nevada
 703  Maxim Logue               =  +1.57      106  |   +0.44 1230 |   +1.13  549 |   +7.06  928 |  Memphis
 704  Mekhi Mason               =  +1.57      397  |   +0.87  839 |   +0.69  887 |   +6.94  936 |  San Jose St.
 705  Ted Neal                  =  +1.57      190  |   +0.50 1155 |   +1.07  599 |   +6.75  944 |  App State
 706  Davion Hill               =  +1.56      262  |   +2.14  194 |   -0.57 2241 |   +8.44  813 |  San Diego
 707  Cooper Haynes             =  +1.56      117  |   +0.86  855 |   +0.70  874 |  +10.84  625 |  Belmont
 708  Riley Kugel               =  +1.56      322  |   +1.72  335 |   -0.16 1795 |   +5.25 1096 |  UCF
 709  Alex Dickeson             =  +1.56      338  |   +1.10  666 |   +0.46 1111 |   +6.71  947 |  Colorado
 710  Darnell Lloyd IV          =  +1.56      182  |   -0.97 2555 |   +2.53   53 |   +9.54  733 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 711  Xzayvier Brown            =  +1.56      274  |   +0.18 1497 |   +1.38  395 |   +8.87  788 |  Oklahoma
 712  Dante Censori-Hercules    =  +1.56      190  |   +0.42 1242 |   +1.14  545 |   +1.33 1443 |  Portland
 713  Jake Wilkins              =  +1.56      288  |   +0.99  753 |   +0.57  989 |  +10.86  622 |  California
 714  Trent Perry               =  +1.55      133  |   +2.17  187 |   -0.62 2298 |  +15.76  333 |  Kansas
 715  Kachi Nzeh                =  +1.55      309  |   +0.21 1453 |   +1.34  429 |   +4.91 1123 |  Delaware
 716  Money Williams            =  +1.55      292  |   +1.18  618 |   +0.37 1194 |   +9.84  703 |  Boston College
 717  Gabe Oldham               =  +1.54      252  |   +0.38 1284 |   +1.16  525 |   +2.83 1320 |  Drake
 718  Malachi Richmond          =  +1.54      196  |   +1.04  711 |   +0.50 1064 |   -2.73 1825 |  Eastern Wash.
 719  Jalen Jackson             =  +1.54      336  |   +1.17  628 |   +0.37 1188 |  +10.09  681 |  Butler
 720  Courterius Scott          =  +1.54      116  |   -0.58 2241 |   +2.12  115 |  +11.89  552 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 721  Reid Cason                =  +1.54      151  |   +0.79  911 |   +0.75  828 |  +12.70  498 |  UTEP
 722  Promis N'Landu            =  +1.54      224  |   +1.28  562 |   +0.26 1333 |  +17.92  234 |  George Washington
 723  Jordan Frison             =  +1.53      275  |   +1.48  446 |   +0.06 1569 |  +11.18  601 |  Wichita St.
 724  Gicarri Harris            =  +1.53      257  |   +1.86  283 |   -0.32 1961 |   +7.80  867 |  Purdue
 725  Makaih Williams           =  +1.53      173  |   +0.88  837 |   +0.66  924 |  +15.89  328 |  Grand Canyon
 726  Elliot Cadeau             =  +1.53      384  |   +0.39 1273 |   +1.14  544 |   +6.57  962 |  Michigan
 727  Onyx Nnani                =  +1.53      336  |   +0.29 1377 |   +1.24  486 |   -1.89 1731 |  Bryant
 728  Curtis Givens III         =  +1.52      164  |   -0.18 1877 |   +1.70  231 |  +10.13  674 |  Ohio St.
 729  Anthony Pacciarelli       =  +1.52       99  |   +0.47 1178 |   +1.05  606 |   +9.26  761 |  Manhattan
 730  Talis Soulhac             =  +1.51      288  |   +0.11 1554 |   +1.40  390 |  +18.74  204 |  Murray St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 731  Yanis Bamba               =  +1.51      169  |   -0.75 2384 |   +2.26   93 |   -0.34 1605 |  Maine
 732  DaKari Spear              =  +1.51      157  |   -1.00 2579 |   +2.51   55 |  +23.20   91 |  Texas Tech
 733  Kendall Campbell          =  +1.51      214  |   +0.71  959 |   +0.80  790 |   +7.82  864 |  ETSU
 734  Christian Jeffrey         =  +1.51      254  |   -0.52 2203 |   +2.03  126 |   +8.07  841 |  Loyola Chicago
 735  Chase Walker              =  +1.51      209  |   +2.89   64 |   -1.38 2883 |   +6.17 1007 |  Illinois St.
 736  Grant Randall             =  +1.50      365  |   +1.73  331 |   -0.23 1869 |   +5.96 1028 |  Dayton
 737  Isaiah Brown              =  +1.50      153  |   +1.17  629 |   +0.33 1238 |  +13.05  479 |  Florida
 738  Alex Mack                 =  +1.50      206  |   +0.23 1441 |   +1.27  464 |   -7.54 2283 |  Canisius
 739  Maxim Klitschko           =  +1.50      164  |   +0.78  916 |   +0.72  858 |   +5.70 1059 |  East Carolina
 740  Taj Manning               =  +1.50      159  |   +0.39 1279 |   +1.11  567 |  +20.82  150 |  Iowa St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 741  Emmanuel Kanga            =  +1.50      189  |   +0.25 1418 |   +1.25  481 |  +16.31  301 |  George Mason
 742  Ian Platteeuw             =  +1.49      317  |   -0.21 1919 |   +1.71  227 |  +12.73  494 |  Davidson
 743  Chadlyn Traylor           =  +1.49      275  |   +0.97  771 |   +0.52 1036 |  +11.84  556 |  Wright St.
 744  Kavien Jones              =  +1.49      160  |   +0.28 1387 |   +1.21  499 |   +7.79  868 |  Tennessee St.
 745  Ian Inman                 =  +1.49      264  |   +1.21  597 |   +0.28 1312 |   +7.52  889 |  Colorado
 746  Arne Osojnik              =  +1.49      112  |   -0.26 1972 |   +1.75  205 |   +3.96 1218 |  Northwestern St.
 747  Brayden Boe               =  +1.49      164  |   +0.54 1114 |   +0.94  677 |  +22.98   96 |  Utah St.
 748  Roor Akhuar               =  +1.49      200  |   +0.33 1337 |   +1.16  528 |  +11.24  595 |  Fordham
 749  Caden Wilkins             =  +1.48      233  |   +1.38  496 |   +0.10 1501 |   +7.22  918 |  St. Thomas (MN)
 750  Shane Kirker              =  +1.47      265  |   +1.69  345 |   -0.21 1855 |   -5.55 2092 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 751  Rashad King               =  +1.47      453  |   +0.80  897 |   +0.67  909 |   -0.18 1591 |  Northeastern
 752  Kenyon Giles              =  +1.47      322  |   +1.91  268 |   -0.44 2100 |  +12.16  536 |  Wichita St.
 753  Darren Buchanan Jr.       =  +1.47      295  |   +0.30 1362 |   +1.16  524 |  +10.44  654 |  Rutgers
 754  Ousmane Ndiaye            =  +1.46      174  |   +1.37  505 |   +0.09 1512 |  +10.11  678 |  Kentucky
 755  Robert Vaihola            =  +1.46      320  |   +0.29 1380 |   +1.17  513 |   +8.28  823 |  San Jose St.
 756  Styles Phipps             =  +1.46      350  |   +0.80  902 |   +0.66  918 |   +9.59  728 |  Nevada
 757  Jimmie Williams           =  +1.46      244  |   +1.31  540 |   +0.15 1448 |   +8.43  814 |  Ohio St.
 758  Trey Pearson              =  +1.46      151  |   +0.19 1473 |   +1.26  468 |  +16.90  272 |  High Point
 759  Tama Isaac                =  +1.46      304  |   +0.69  986 |   +0.77  809 |   +5.36 1091 |  UC Irvine
 760  Arden Conyers             =  +1.45      198  |   +0.91  815 |   +0.54 1014 |  +12.39  509 |  Charlotte


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 761  Bruno Alocen              =  +1.45      176  |   +0.34 1324 |   +1.11  565 |   +8.58  806 |  Valparaiso
 762  Todd Brogna               =  +1.45      252  |   +0.00 1679 |   +1.44  359 |   -0.96 1652 |  Merrimack
 763  Malick Kordel             =  +1.44      193  |   +0.50 1156 |   +0.94  676 |  +16.57  287 |  Minnesota
 764  Diego Trejo-Delgado       =  +1.44      163  |   +0.99  747 |   +0.45 1121 |   +2.09 1381 |  Idaho
 765  Pearson Carmichael        =  +1.44      248  |   +0.70  972 |   +0.74  832 |  +11.89  551 |  Boise St.
 766  Alex Wilkins              =  +1.44      287  |   +1.66  353 |   -0.22 1861 |   +7.41  895 |  Kentucky
 767  Brayden O'Connor          =  +1.44      356  |   -0.16 1861 |   +1.60  278 |  +12.82  490 |  George Mason
 768  Jermaine Washington       =  +1.44      284  |   +0.35 1311 |   +1.08  588 |   -1.71 1718 |  New Mexico St.
 769  Peyton Law                =  +1.44      245  |   +0.26 1411 |   +1.18  510 |   +1.45 1433 |  South Alabama
 770  Morris Ugusuk             =  +1.44      301  |   +1.88  272 |   -0.45 2111 |   +8.37  817 |  Stony Brook


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 771  Okku Federiko             =  +1.43      308  |   +0.74  937 |   +0.69  890 |   +0.21 1555 |  Northwestern
 772  Jakub Szumert             =  +1.43      275  |   -0.00 1686 |   +1.44  368 |  +13.83  420 |  SMU
 773  Brian Harris              =  +1.43      117  |   +0.36 1300 |   +1.07  598 |   +4.41 1172 |  South Carolina St.
 774  Kory Mincy                =  +1.43      345  |   +0.06 1621 |   +1.37  406 |  +10.35  663 |  South Carolina
 775  Jake Wahlin               =  +1.43      289  |   +0.35 1309 |   +1.08  591 |  +13.10  473 |  BYU
 776  Nolan Groves              =  +1.43      160  |   -1.42 2848 |   +2.84   27 |  +17.14  262 |  Minnesota
 777  Ian Jackson               =  +1.42      346  |   +0.51 1147 |   +0.92  694 |  +14.63  386 |  St. John's (NY)
 778  Manie Joses               =  +1.42      148  |   -0.28 1994 |   +1.71  228 |   +8.09  838 |  Hawaii
 779  Cole Cloer                =  +1.42      243  |   +0.78  918 |   +0.64  942 |   +5.40 1089 |  Alabama
 780  Kobi Williams             =  +1.42      269  |   +1.51  428 |   -0.09 1727 |  +10.13  675 |  Tulsa


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 781  Denton Forsythe           =  +1.42      156  |   +0.46 1200 |   +0.96  667 |  +14.15  405 |  Tulsa
 782  Brice Dessert             =  +1.42      229  |   +1.06  697 |   +0.36 1208 |  +16.81  275 |  LSU
 783  Bol Agu                   =  +1.41      253  |   -0.17 1871 |   +1.58  290 |   -2.22 1772 |  FDU
 784  Ari Fulton                =  +1.41      340  |   +0.41 1261 |   +1.00  643 |  +10.55  645 |  St. Bonaventure
 785  Rob Dockery               =  +1.41      236  |   +0.21 1456 |   +1.20  504 |   +4.39 1176 |  La Salle
 786  Pharaoh Compton           =  +1.41      148  |   +1.35  518 |   +0.06 1567 |   +7.60  883 |  Oregon
 787  Jalen Wilson              =  +1.41      176  |   -0.29 2002 |   +1.69  235 |   -1.99 1747 |  UNI
 788  Tanner Toolson            =  +1.41      314  |   +1.79  310 |   -0.38 2028 |  +13.71  431 |  TCU
 789  DJ Hudson                 =  +1.41      129  |   +1.31  544 |   +0.10 1503 |  +12.85  489 |  UIC
 790  TJ Nadeau                 =  +1.41      327  |   +0.87  848 |   +0.54 1019 |   +4.05 1212 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 791  Tyler Bike                =  +1.41      398  |   +0.09 1586 |   +1.32  440 |   -0.71 1631 |  New Hampshire
 792  DeShawn Harris-Smith      =  +1.41      374  |   +0.40 1271 |   +1.01  630 |   +4.06 1211 |  Delaware
 793  Rob Lee Jr.               =  +1.40      225  |   +1.01  735 |   +0.39 1175 |   +7.62  880 |  Western Mich.
 794  Dusty Stromer             =  +1.40      376  |   +1.14  639 |   +0.27 1323 |   +5.94 1031 |  San Diego
 795  Denis Badalau             =  +1.40      129  |   +0.02 1664 |   +1.38  399 |   +9.34  751 |  Towson
 796  Aleks Alston              =  +1.40      221  |   +0.73  943 |   +0.66  913 |   +3.61 1252 |  UAB
 797  Trent Egbiremolen         =  +1.40      517  |   +1.49  435 |   -0.09 1728 |   +5.11 1109 |  Siena
 798  Nils Cooper               =  +1.39      298  |   +0.68  992 |   +0.72  853 |   +5.70 1060 |  UC Irvine
 799  Donovan Criss             =  +1.39      159  |   +0.28 1388 |   +1.11  566 |  +14.11  406 |  UTEP
 800  Lino Mark                 =  +1.39      303  |   +1.48  445 |   -0.09 1719 |   +9.97  692 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 801  Quel'Ron House            =  +1.39      260  |   +1.36  510 |   +0.03 1604 |  +13.36  461 |  Texas St.
 802  Kaden Johnson             =  +1.39      218  |   +0.01 1668 |   +1.37  403 |   +4.43 1171 |  Eastern Mich.
 803  Tristan Beckford          =  +1.39      290  |   +1.57  394 |   -0.19 1822 |   +3.49 1263 |  Bowling Green
 804  Zacch Wiggins             =  +1.39      375  |   +1.13  646 |   +0.26 1334 |   +5.81 1045 |  Old Dominion
 805  Aziz Olajuwon             =  +1.39      298  |   +1.35  521 |   +0.04 1596 |   +9.04  778 |  Stanford
 806  Keelan Steele             =  +1.38      131  |   +0.57 1097 |   +0.82  769 |   +4.67 1141 |  Mercer
 807  Kai Rogers                =  +1.38      214  |   +0.05 1631 |   +1.33  434 |  +10.45  651 |  Oklahoma
 808  Christian Reeves          =  +1.38      109  |   +1.25  575 |   +0.13 1469 |  +16.63  283 |  Kansas
 809  Ernas Valauskas           =  +1.38      133  |   +0.44 1227 |   +0.94  678 |  +10.57  644 |  Dartmouth
 810  Preston Squire            =  +1.38      272  |   +0.05 1633 |   +1.33  436 |   +4.20 1199 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 811  Corneilous Williams       =  +1.37      196  |   +2.14  195 |   -0.76 2426 |   +4.13 1204 |  Memphis
 812  Ryan Beasley              =  +1.37      401  |   +0.90  817 |   +0.47 1101 |   +4.03 1214 |  Washington
 813  Finley Bizjack            =  +1.37      250  |   +0.23 1442 |   +1.14  537 |  +15.51  349 |  West Virginia
 814  Brady Dunlap              =  +1.37      208  |   +0.33 1328 |   +1.03  613 |  +12.73  496 |  Georgia
 815  Thomas Bassong            =  +1.37      266  |   +0.84  869 |   +0.53 1034 |  +10.43  656 |  Mississippi St.
 816  Vincent Neugebauer        =  +1.36      267  |   +0.08 1590 |   +1.28  462 |   +4.79 1131 |  Belmont
 817  Jahmere Tripp             =  +1.36      243  |   +1.02  731 |   +0.34 1228 |  +13.31  463 |  Rhode Island
 818  Chuck Bailey III          =  +1.36      314  |   +1.31  546 |   +0.05 1575 |   +6.21 1004 |  Delaware
 819  Jaland Lowe               =  +1.36      456  |   +1.53  421 |   -0.17 1801 |   +9.74  717 |  Georgetown
 820  Zach Philipkoski          =  +1.36      378  |   +1.37  500 |   -0.02 1658 |   +9.59  727 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 821  Jaiden Glover-Toscano     =  +1.36      336  |   +0.26 1412 |   +1.10  579 |  +10.73  630 |  Saint Joseph's
 822  Elmarko Jackson           =  +1.36      423  |   +2.24  179 |   -0.88 2532 |   +9.82  706 |  Georgetown
 823  Guillaume Grotzinger      =  +1.35      325  |   -0.29 2004 |   +1.64  253 |   +6.76  942 |  Loyola Chicago
 824  Benjamin Ahmed            =  +1.35      151  |   +0.13 1539 |   +1.22  495 |  +18.25  222 |  Oklahoma St.
 825  DeShawn Gory              =  +1.35      383  |   +1.04  713 |   +0.31 1269 |  +16.52  289 |  Oregon St.
 826  LJ Smith                  =  +1.35      210  |   +2.09  210 |   -0.75 2408 |  +10.31  666 |  Ohio St.
 827  Malik Reneau              =  +1.35      227  |   +0.83  873 |   +0.51 1050 |  +18.56  211 |  Miami (FL)
 828  Avery Thomas II           =  +1.34      265  |   +0.25 1422 |   +1.10  580 |   +6.66  952 |  Kennesaw St.
 829  Brigham Rogers            =  +1.34      330  |   -0.08 1759 |   +1.42  379 |  +18.29  221 |  Murray St.
 830  Bilal Abdur-Rahman        =  +1.34      156  |   -0.00 1688 |   +1.35  421 |   +0.78 1504 |  Alabama A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 831  Aleksa Milenkovic         =  +1.34      127  |   +0.46 1194 |   +0.87  724 |   +3.44 1271 |  California Baptist
 832  Noah Meeusen              =  +1.34      302  |   +1.20  608 |   +0.14 1458 |   +8.85  792 |  DePaul
 833  Jaden Steppe              =  +1.34      215  |   +1.31  549 |   +0.03 1601 |   +3.53 1259 |  Montana St.
 834  Griffen Goodbary          =  +1.33      106  |   +0.33 1330 |   +1.00  640 |   +8.39  816 |  Drake
 835  Hayden Tibbits            =  +1.33      435  |   +1.92  265 |   -0.59 2261 |   +5.58 1068 |  St. Thomas (MN)
 836  Micah Smith               =  +1.33      234  |   +0.54 1117 |   +0.79  794 |   -5.54 2090 |  West Ga.
 837  Yoav Vitlem               =  +1.33      375  |   -0.96 2548 |   +2.29   85 |   +4.90 1125 |  San Francisco
 838  Jurian Dixon              =  +1.33       98  |   +0.89  827 |   +0.43 1136 |  +23.32   85 |  Virginia
 839  Aiden Argabright          =  +1.33      373  |   +0.61 1061 |   +0.72  851 |   +5.90 1036 |  Richmond
 840  Ade Popoola               =  +1.33      303  |   +0.65 1016 |   +0.68  898 |   +9.12  773 |  DePaul


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 841  Taylor Bol Bowen          =  +1.32      122  |   +0.96  780 |   +0.37 1201 |  +12.55  503 |  Oregon
 842  Roman Siulepa             =  +1.32      156  |   -0.14 1826 |   +1.46  352 |  +19.48  182 |  Ole Miss
 843  Isaiah Elohim             =  +1.32      288  |   +0.82  884 |   +0.51 1060 |  +13.09  474 |  Virginia Tech
 844  Will Heimbrodt            =  +1.32      354  |   -0.16 1850 |   +1.47  346 |  +13.01  481 |  Seattle U
 845  Chris Johnson             =  +1.32      304  |   +1.66  359 |   -0.34 1983 |  +16.39  294 |  Oregon St.
 846  Gasper Kocevar            =  +1.31      123  |   +0.33 1327 |   +0.98  658 |   +8.12  834 |  Howard
 847  Cam Miles                 =  +1.31      343  |   +1.51  430 |   -0.20 1835 |   +1.80 1404 |  UNLV
 848  Kole Williams             =  +1.31      220  |   +0.63 1035 |   +0.68  894 |   -0.88 1643 |  Le Moyne
 849  Jonas Boulefaa            =  +1.31      176  |   +1.24  583 |   +0.08 1540 |  +18.61  207 |  Murray St.
 850  Ryan Mela                 =  +1.31      237  |   +0.22 1449 |   +1.09  585 |   +3.36 1280 |  Providence


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 851  Andrew Alekseyenko        =  +1.31      235  |   +0.30 1370 |   +1.01  632 |   +1.22 1454 |  Colgate
 852  Augustinas Kiudulas       =  +1.31      221  |   -0.18 1883 |   +1.49  339 |   +8.52  807 |  Western Mich.
 853  Zayden High               =  +1.30      350  |   +0.48 1170 |   +0.82  768 |   +9.27  760 |  South Fla.
 854  Evan Sterck               =  +1.30      233  |   +0.46 1202 |   +0.84  748 |   -8.92 2411 |  Jacksonville
 855  Landen Joseph             =  +1.30      316  |   +0.78  917 |   +0.52 1048 |   +5.58 1069 |  Dayton
 856  Justin Neely              =  +1.29      213  |   +1.79  312 |   -0.50 2159 |   +7.34  905 |  Colorado
 857  Lachlan Crate             =  +1.29      246  |   +0.07 1611 |   +1.22  494 |  +18.22  223 |  Murray St.
 858  Garrett Johnson           =  +1.29      339  |   +1.77  320 |   -0.48 2143 |   +7.76  870 |  South Fla.
 859  Nigel James Jr.           =  +1.29      331  |   -0.70 2343 |   +1.98  138 |  +16.09  312 |  Marquette
 860  Lase Olalere              =  +1.28      234  |   +0.00 1682 |   +1.28  461 |   +2.55 1346 |  Charleston So.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 861  TJ Coulter                =  +1.28      187  |   +0.97  773 |   +0.31 1260 |  +11.20  599 |  Nevada
 862  Marcus Johnson            =  +1.28      292  |   +1.14  638 |   +0.14 1457 |   +8.93  784 |  South Carolina
 863  Halvine Dzellat           =  +1.28      308  |   -0.07 1757 |   +1.35  415 |  +13.00  482 |  Seattle U
 864  Jaion Pitt                =  +1.28      352  |   +0.65 1017 |   +0.63  951 |   +4.96 1119 |  Pacific
 865  Dominic Eason             =  +1.28      253  |   +0.85  858 |   +0.42 1144 |   +6.61  957 |  Lamar University
 866  Eric Dibami               =  +1.27      179  |   +0.30 1373 |   +0.98  659 |  +14.71  381 |  UC Santa Barbara
 867  Nick Townsend             =  +1.27      412  |   +0.51 1140 |   +0.76  821 |   +8.09  839 |  Stanford
 868  KJ Younger                =  +1.27      201  |   +0.35 1313 |   +0.92  693 |  +13.76  426 |  Texas St.
 869  Amarion Dickerson         =  +1.27      247  |   +1.53  417 |   -0.26 1905 |   +7.55  886 |  Grand Canyon
 870  Amare Bynum               =  +1.26      416  |   +1.86  279 |   -0.60 2276 |   +5.90 1035 |  Ohio St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 871  Iyran Francis Jr.         =  +1.25      246  |   +0.61 1058 |   +0.64  941 |   +6.51  976 |  Louisiana Tech
 872  Siebe Ledegen             =  +1.25      280  |   +1.00  744 |   +0.25 1349 |   +6.33  991 |  Ohio
 873  Eric Mahaffey             =  +1.25      179  |   +0.50 1152 |   +0.75  830 |  +13.55  440 |  Cincinnati
 874  CJ O'Hara                 =  +1.24      306  |   +0.86  852 |   +0.38 1182 |   +9.19  768 |  Wright St.
 875  Jayden Harris             =  +1.24      283  |   +0.67  995 |   +0.57  995 |   +0.25 1553 |  UMass Lowell
 876  Mohammad Habhab           =  +1.24      333  |   +0.08 1603 |   +1.16  523 |   +3.48 1264 |  Eastern Mich.
 877  Jake DiMichele            =  +1.24      254  |   +0.87  845 |   +0.37 1191 |  +10.11  677 |  Duquesne
 878  Tijan Saine Jr.           =  +1.24      370  |   +1.45  459 |   -0.22 1858 |   +3.50 1262 |  FIU
 879  AJ Bates                  =  +1.23      141  |   -0.12 1810 |   +1.35  418 |  +21.58  130 |  Utah St.
 880  Jaxson Thompson           =  +1.23      317  |   +1.58  386 |   -0.35 1988 |   +4.65 1145 |  Rice


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 881  Trevon Lewis              =  +1.23      136  |   +0.24 1427 |   +0.98  650 |  -10.29 2519 |  Texas Southern
 882  Mekhi Lowery              =  +1.23      315  |   +0.43 1235 |   +0.80  788 |   +7.28  908 |  UIC
 883  Isaiah Chappell           =  +1.23      288  |   +0.75  933 |   +0.48 1088 |   +9.77  710 |  UC Davis
 884  Anthony Nimani            =  +1.22      246  |   +0.44 1229 |   +0.79  795 |   +5.58 1067 |  Cornell
 885  Braeden Carrington        =  +1.22      337  |   +0.37 1294 |   +0.86  740 |   +4.75 1135 |  Wisconsin
 886  Gregory Dunson Jr         =  +1.22      176  |   +1.36  511 |   -0.13 1773 |   +5.50 1079 |  Colorado St.
 887  Shane Pendergrass         =  +1.22      159  |   +0.57 1090 |   +0.65  935 |  +16.32  299 |  George Mason
 888  Goc Malual                =  +1.22      107  |   -1.46 2873 |   +2.68   39 |  +11.35  587 |  Colorado
 889  Johan Munch               =  +1.22      200  |   +0.57 1088 |   +0.65  936 |  +11.26  593 |  SMU
 890  Brandon Jennings          =  +1.22      276  |   +1.52  425 |   -0.30 1938 |   +9.96  693 |  VCU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 891  Eli Shetlar               =  +1.22      239  |   +0.22 1444 |   +1.00  644 |   +3.94 1222 |  Drake
 892  Braylon Wenger            =  +1.21      360  |   -0.23 1934 |   +1.44  364 |   +4.66 1143 |  Louisiana Tech
 893  Jonovan Wilkinson         =  +1.21      182  |   +0.90  822 |   +0.31 1263 |   +7.16  923 |  St. Thomas (MN)
 894  Decarl Payne              =  +1.21      134  |   +0.33 1334 |   +0.88  720 |  +10.41  659 |  ETSU
 895  Garret Dutro              =  +1.21      158  |   +0.69  983 |   +0.52 1045 |   -0.55 1619 |  Montana
 896  Derrick Green             =  +1.20      206  |   -1.10 2660 |   +2.30   83 |   +2.25 1365 |  Coastal Carolina
 897  Zander Carter             =  +1.20      314  |   +1.38  495 |   -0.18 1813 |   +5.48 1082 |  Liberty
 898  Braeden Smith             =  +1.20      381  |   +1.76  322 |   -0.56 2227 |  +10.50  647 |  Notre Dame
 899  Ace Buckner               =  +1.20      410  |   +1.17  626 |   +0.03 1602 |   +1.61 1423 |  Clemson
 900  Brock Mendoza             =  +1.20      152  |   +1.19  614 |   +0.01 1628 |   -0.98 1656 |  Central Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 901  Sammy Jackson             =  +1.20      100  |   -0.35 2052 |   +1.55  309 |  +19.69  172 |  VCU
 902  Tylen Riley               =  +1.20      212  |   +0.20 1470 |   +1.00  639 |  +12.26  524 |  Cincinnati
 903  Jamarion Batemon          =  +1.20      263  |   +0.85  859 |   +0.34 1229 |  +15.96  319 |  Iowa St.
 904  Dylan Ducommun            =  +1.19      285  |   +0.81  890 |   +0.39 1179 |   -1.60 1706 |  Buffalo
 905  Jalin Holland             =  +1.19      283  |   +0.06 1625 |   +1.14  543 |   +6.27  997 |  Colorado
 906  Khoi Thurmon              =  +1.19      185  |   -0.25 1963 |   +1.44  360 |   +7.35  902 |  Old Dominion
 907  LA Pratt                  =  +1.19      414  |   +0.96  776 |   +0.23 1369 |   -1.32 1681 |  Northwestern
 908  Ege Demir                 =  +1.19      226  |   +0.51 1145 |   +0.68  895 |  +10.35  662 |  Duquesne
 909  Dylan Darling             =  +1.19      361  |   -0.29 2000 |   +1.48  345 |   +8.82  795 |  Grand Canyon
 910  Eetu Heinonen             =  +1.19      130  |   -0.01 1697 |   +1.20  502 |  +16.67  281 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 911  Jayson Petty              =  +1.18      261  |   -0.02 1700 |   +1.20  503 |   -3.36 1883 |  Central Mich.
 912  Isaiah Henry              =  +1.18      364  |   +0.93  800 |   +0.25 1342 |   -1.56 1703 |  Queens (NC)
 913  Jaden Matingou            =  +1.18      212  |   +0.31 1346 |   +0.87  733 |   +6.60  959 |  Hawaii
 914  Walter Campbell           =  +1.18      129  |   +0.28 1396 |   +0.90  702 |   -1.86 1729 |  LSU New Orleans
 915  Koree Cotton              =  +1.18      278  |   -0.07 1753 |   +1.25  477 |  +11.95  549 |  DePaul
 916  Khalil London             =  +1.18      264  |   +0.71  965 |   +0.47 1106 |  -10.73 2554 |  ULM
 917  Milan Momcilovic          =  +1.18      393  |   +1.18  621 |   +0.00 1639 |   +6.38  986 |  Kentucky
 918  Jaden Daughtry            =  +1.17      251  |   +1.13  650 |   +0.05 1583 |   +8.27  824 |  Stony Brook
 919  LeJuan Watts              =  +1.17      360  |   +1.46  458 |   -0.29 1922 |   +3.36 1281 |  Washington
 920  Mervedi Miteo             =  +1.17      100  |   +0.83  874 |   +0.34 1235 |  +15.25  362 |  Rutgers


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 921  CJ Luster                 =  +1.17      294  |   +2.32  153 |   -1.15 2731 |   +9.29  756 |  UNCW
 922  Jack Janicki              =  +1.17      104  |   +0.72  955 |   +0.45 1124 |  +13.46  455 |  Wisconsin
 923  Landon Vanderwarker       =  +1.16      162  |   -0.41 2108 |   +1.57  295 |   +5.95 1030 |  Kent St.
 924  Jalen Pitre               =  +1.16      184  |   +0.63 1038 |   +0.54 1022 |   -0.07 1579 |  Buffalo
 925  Matas Buteliauskas        =  +1.16      120  |   -0.44 2129 |   +1.60  277 |   +3.71 1244 |  Buffalo
 926  Davian Williams           =  +1.16      193  |   +0.09 1577 |   +1.07  595 |  -10.80 2567 |  Prairie View
 927  Jeremiah Jones            =  +1.16      276  |   +0.59 1071 |   +0.57  993 |   +8.00  844 |  Lamar University
 928  Joaquim Boumtje Boumtje   =  +1.16      269  |   +0.26 1410 |   +0.90  704 |  +12.40  508 |  Duke
 929  Timothy Bollin            =  +1.16      255  |   -0.09 1781 |   +1.25  480 |   +2.37 1360 |  Brown
 930  Kaiden Bailey             =  +1.16      165  |   +0.27 1401 |   +0.88  717 |   +9.52  736 |  Georgia Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 931  Cameron Lomax             =  +1.15      117  |   +2.02  225 |   -0.87 2520 |  +16.07  314 |  SMU
 932  Moussa Konare             =  +1.15      159  |   -0.11 1797 |   +1.26  469 |   +4.77 1133 |  Western Ky.
 933  Jemai Lake                =  +1.15      167  |   +0.88  832 |   +0.27 1319 |  +18.78  203 |  Oregon St.
 934  Jonathan Sanderson        =  +1.15      186  |   +1.09  670 |   +0.06 1564 |  +10.32  665 |  Notre Dame
 935  Derek Rollins             =  +1.15      141  |   +0.28 1386 |   +0.86  735 |   -0.85 1640 |  Lindenwood
 936  Nedas Raupelis            =  +1.14      201  |   +0.99  748 |   +0.15 1444 |  +10.63  638 |  Rhode Island
 937  Sam Brown                 =  +1.14      383  |   +0.50 1158 |   +0.64  943 |  +11.50  576 |  Davidson
 938  Shane Cherry              =  +1.14      239  |   +1.05  699 |   +0.09 1524 |   -1.82 1726 |  Mercer
 939  Grayson Grove             =  +1.14      212  |   +1.41  479 |   -0.27 1907 |  +10.85  624 |  Minnesota
 940  Nathan De Sousa           =  +1.14      187  |   +1.68  346 |   -0.54 2196 |   +6.64  954 |  Gonzaga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 941  Billy White III           =  +1.14      242  |   +2.32  151 |   -1.19 2756 |  +10.47  650 |  SMU
 942  Drae Vasser               =  +1.14      152  |   +0.38 1289 |   +0.76  823 |   +3.12 1301 |  Eastern Ky.
 943  KJ LaMonte                =  +1.14      299  |   +0.66 1007 |   +0.48 1090 |   -3.02 1854 |  Mercer
 944  Dylan Williamson          =  +1.14      326  |   +0.62 1040 |   +0.51 1051 |  +11.17  602 |  Rhode Island
 945  Conrad Luczynski          =  +1.13      132  |   +0.85  862 |   +0.28 1302 |   -2.26 1777 |  Central Mich.
 946  Ethan Elliott             =  +1.13      221  |   +0.24 1430 |   +0.89  709 |   +3.82 1234 |  Northern Ky.
 947  London Praytor            =  +1.13      134  |   +0.00 1676 |   +1.13  550 |   +3.30 1286 |  Montana St.
 948  Tennessee Rainwater       =  +1.13       97  |   +0.70  976 |   +0.44 1135 |   +2.46 1352 |  Mercyhurst
 949  Jeremiah Davis            =  +1.13      250  |   +2.26  173 |   -1.13 2707 |   +1.92 1396 |  Montana St.
 950  Gage Lattimore            =  +1.13      174  |   +0.19 1477 |   +0.94  683 |   +7.81  865 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 951  Dasonte Bowen             =  +1.13      383  |   +1.37  503 |   -0.25 1891 |   +6.21 1003 |  Penn St.
 952  Darrel Yepdo              =  +1.12      163  |   +0.93  797 |   +0.19 1408 |   +4.10 1207 |  Vermont
 953  Elijah Jones              =  +1.12      231  |   +0.16 1507 |   +0.95  672 |  +13.87  415 |  George Mason
 954  Tyler Doyle               =  +1.11      401  |   +1.06  698 |   +0.06 1566 |   -3.89 1939 |  Bellarmine
 955  Miles Byrd                =  +1.11      373  |   -0.52 2198 |   +1.63  261 |   +6.11 1012 |  Providence
 956  CHRIS.JONES               =  +1.11      215  |   +0.44 1225 |   +0.67  902 |   +4.57 1158 |  Georgia St.
 957  Jordan Clayton            =  +1.10      367  |   +0.66 1008 |   +0.44 1130 |   +2.18 1369 |  Massachusetts
 958  Jaziah Harper             =  +1.10      208  |   +2.28  162 |   -1.18 2751 |   -0.68 1629 |  North Dakota St.
 959  Devin Vanterpool          =  +1.10      153  |   -0.27 1981 |   +1.37  407 |   +6.01 1021 |  Providence
 960  John Carter               =  +1.09      233  |   -0.75 2393 |   +1.85  176 |  +12.32  516 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 961  Tamiel Green              =  +1.09      174  |   +0.59 1073 |   +0.50 1062 |   -3.61 1912 |  Northern Ariz.
 962  Triston Wilson            =  +1.09      348  |   +1.32  537 |   -0.23 1870 |   -2.91 1839 |  Presbyterian
 963  David Tubek               =  +1.09      268  |   +0.30 1366 |   +0.78  800 |   -5.23 2061 |  USC Upstate
 964  Jeremiah Cherry           =  +1.08      281  |   +0.83  875 |   +0.25 1338 |   +9.12  772 |  San Diego St.
 965  Kobe McDowell-White       =  +1.08      348  |   +1.02  732 |   +0.07 1552 |   +4.65 1144 |  Chattanooga
 966  Cameron Fens              =  +1.08      127  |   +0.39 1272 |   +0.68  896 |   +5.89 1038 |  North Carolina
 967  Jaquan Womack             =  +1.07      327  |   +0.62 1042 |   +0.45 1118 |   +5.90 1037 |  Towson
 968  Trevor Mullin             =  +1.07      344  |   +0.82  882 |   +0.26 1337 |   -3.31 1875 |  Yale
 969  Nolan Winter              =  +1.07      310  |   +0.19 1485 |   +0.88  716 |   +4.25 1192 |  Wisconsin
 970  Jackson Keith             =  +1.07      239  |   +0.61 1053 |   +0.46 1115 |  +12.05  542 |  Davidson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 971  BJ Ranson                 =  +1.07      336  |   -0.08 1771 |   +1.15  531 |   +9.54  735 |  Saint Joseph's
 972  Emmanuel Okorafor         =  +1.07      113  |   +0.86  856 |   +0.21 1385 |  +10.41  658 |  Wichita St.
 973  Clayton Parker            =  +1.06      335  |   +1.94  260 |   -0.87 2524 |   -2.99 1846 |  Morehead St.
 974  Anthony Thompson          =  +1.06      234  |   +0.54 1119 |   +0.52 1037 |   +9.58  730 |  Ohio St.
 975  Ahmere Carson             =  +1.06      283  |   +0.81  891 |   +0.25 1350 |   -1.34 1683 |  Green Bay
 976  RJ Smith                  =  +1.05      203  |   -0.31 2022 |   +1.36  409 |  +13.23  466 |  UC Santa Barbara
 977  EJ Horton                 =  +1.05      189  |   -1.27 2774 |   +2.32   78 |   +7.34  904 |  North Texas
 978  Giannos Xanthopoulos      =  +1.05      109  |   -0.72 2356 |   +1.77  195 |   +2.12 1376 |  New Hampshire
 979  Cedric Taylor III         =  +1.05      451  |   -0.51 2190 |   +1.56  301 |   +0.99 1482 |  Howard
 980  Momo Nkugwa               =  +1.05      305  |   +1.21  601 |   -0.16 1793 |   -0.09 1583 |  Vermont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 981  Caleb Foster              =  +1.05      245  |   +0.59 1076 |   +0.46 1112 |  +11.76  559 |  Duke
 982  Jeremy Clayville          =  +1.05      131  |   -0.06 1743 |   +1.11  569 |   -0.59 1620 |  Le Moyne
 983  Jacob Dar                 =  +1.04      288  |   +0.25 1421 |   +0.80  789 |   +3.35 1282 |  Rice
 984  Kruz McClure              =  +1.04      245  |   -0.95 2542 |   +1.99  136 |  +11.59  569 |  DePaul
 985  Jeremy Foumena            =  +1.04      159  |   +0.69  980 |   +0.35 1223 |   +3.14 1300 |  UNLV
 986  Kanye Clary               =  +1.04      118  |   +0.33 1340 |   +0.71  864 |  +10.52  646 |  Oklahoma St.
 987  Chaze Harris              =  +1.04      243  |   +1.87  276 |   -0.83 2492 |   +8.23  828 |  Charlotte
 988  Malchiah Marable          =  +1.04      156  |   +0.17 1502 |   +0.87  729 |   +0.05 1568 |  Central Ark.
 989  Lee Dort                  =  +1.03      118  |   +1.07  687 |   -0.04 1674 |  +11.58  570 |  California
 990  Malick Diallo             =  +1.03      182  |   -0.37 2072 |   +1.40  387 |   +4.69 1139 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
 991  Damon Howard Jr           =  +1.02      107  |   -0.40 2105 |   +1.42  376 |  +12.22  527 |  Tennessee St.
 992  D.J. Wagner               =  +1.02      336  |   +0.95  785 |   +0.07 1545 |   +6.38  987 |  Maryland
 993  Michael Mora              =  +1.02      234  |   +0.61 1057 |   +0.41 1154 |  +11.20  600 |  Wyoming
 994  Dominik Robinson          =  +1.02      149  |   +0.54 1121 |   +0.48 1085 |   +0.46 1543 |  Washington St.
 995  Carlos Medlock Jr.        =  +1.01      153  |   +1.25  574 |   -0.24 1881 |  +12.89  488 |  Michigan St.
 996  Parker Jones              =  +1.01      329  |   +0.99  749 |   +0.02 1611 |   -0.78 1637 |  Colgate
 997  Jordy Barnes              =  +1.01      310  |   +0.10 1567 |   +0.91  698 |   +1.00 1478 |  Utah Valley
 998  Boubacar Djigo            =  +1.01      142  |   +0.34 1318 |   +0.67  910 |   +8.69  803 |  Marshall
 999  Preston Fowler            =  +1.00      356  |   +1.82  298 |   -0.82 2478 |   +7.88  857 |  James Madison
1000  Mikey Williams            =  +1.00      174  |   -0.81 2429 |   +1.81  185 |   -1.35 1686 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1001  Matthieu Biembongo        =  +1.00      115  |   -0.90 2509 |   +1.90  161 |   -0.95 1649 |  Western Ill.
1002  Khaafiq Myers             =  +1.00      344  |   +0.34 1322 |   +0.66  922 |   +8.72  800 |  Saint Joseph's
1003  Javan Simmons             =  +0.99      310  |   +1.11  657 |   -0.12 1756 |   +5.10 1110 |  Ohio
1004  Nino Carter-Smith         =  +0.99      131  |   +0.57 1092 |   +0.42 1143 |   +8.84  793 |  NIU
1005  Zach Clemence             =  +0.99      225  |   +0.71  962 |   +0.28 1314 |  +11.43  581 |  Texas A&M
1006  Kolton Mitchell           =  +0.99      293  |   +1.36  514 |   -0.37 2011 |   +5.83 1044 |  Ohio
1007  Will Garlock              =  +0.99      192  |   +0.18 1489 |   +0.80  783 |   +3.98 1217 |  Wisconsin
1008  RaSheed Jones             =  +0.99      203  |   +0.77  923 |   +0.22 1380 |   +9.76  714 |  Rutgers
1009  Kaleb Glenn               =  +0.98      160  |   -0.06 1746 |   +1.05  607 |  +12.96  483 |  Michigan St.
1010  Joshua Dalton             =  +0.98      311  |   +0.84  870 |   +0.15 1450 |   -2.54 1803 |  Elon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1011  Adriel Nyorha             =  +0.98      394  |   +1.09  669 |   -0.11 1750 |   +4.73 1136 |  Pacific
1012  Brett Freeman             =  +0.98      140  |   -0.45 2143 |   +1.43  369 |   -1.65 1710 |  Tarleton St.
1013  Jaylen Smith              =  +0.98      389  |   +0.87  842 |   +0.11 1487 |   +3.05 1306 |  Kansas City
1014  Christian King            =  +0.98      217  |   +1.12  655 |   -0.14 1779 |   +2.60 1340 |  Montana St.
1015  Sheek Pearson             =  +0.98      133  |   +0.36 1306 |   +0.62  960 |  +15.98  317 |  Saint Louis
1016  Jaydon Young              =  +0.98      209  |   +1.08  683 |   -0.10 1737 |   +4.63 1147 |  North Carolina
1017  Mouhamed Sylla            =  +0.98      234  |   +0.87  841 |   +0.10 1495 |  +14.51  391 |  West Virginia
1018  Kameron Taylor            =  +0.97      391  |   +1.83  294 |   -0.86 2509 |  +10.25  668 |  Florida St.
1019  Abdramane Siby            =  +0.97      170  |   +0.50 1150 |   +0.47 1102 |  +16.25  305 |  Syracuse
1020  Kyran Tilley              =  +0.97      360  |   -0.62 2279 |   +1.59  284 |   +4.55 1162 |  Louisiana Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1021  RJ Jones                  =  +0.97      170  |   +0.16 1514 |   +0.81  775 |   +1.20 1461 |  Washington St.
1022  Jason Clarke Jr.          =  +0.97      176  |   +0.47 1180 |   +0.49 1075 |   +1.41 1439 |  IU Indy
1023  Roddy Gayle Jr.           =  +0.97      286  |   +0.16 1511 |   +0.81  777 |   +3.90 1229 |  Michigan
1024  Peyton McCollum           =  +0.96      150  |   +1.74  327 |   -0.78 2435 |  +14.86  376 |  Iowa
1025  Mister Dean               =  +0.96      104  |   +0.95  783 |   +0.01 1624 |   +3.79 1237 |  UCF
1026  Sasa Ciani                =  +0.96      161  |   -0.04 1723 |   +1.00  637 |   -1.98 1745 |  Sacramento St.
1027  Dontrez Williams          =  +0.96      255  |   +0.45 1207 |   +0.51 1055 |   +1.99 1387 |  UNLV
1028  Jackson Holt              =  +0.96      197  |   +0.07 1610 |   +0.89  710 |   -2.31 1783 |  Eastern Ky.
1029  Trevon Carter-Givens      =  +0.96      127  |   -0.35 2051 |   +1.30  449 |  +13.54  443 |  Creighton
1030  Al Amadou                 =  +0.96      101  |   +1.48  443 |   -0.52 2180 |   -7.32 2261 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1031  Mason Fuentes             =  +0.96      147  |   +0.15 1526 |   +0.81  776 |   -9.01 2418 |  Stetson
1032  Peyton Marshall           =  +0.95      136  |   +0.69  984 |   +0.26 1324 |  +11.78  558 |  Charlotte
1033  Tristen Guillouette       =  +0.95      125  |   +1.13  648 |   -0.18 1814 |   +9.43  743 |  FGCU
1034  Kaden House               =  +0.95      249  |   +0.72  958 |   +0.23 1365 |   +4.82 1129 |  Maryland
1035  Antione West              =  +0.95      317  |   +0.57 1096 |   +0.38 1180 |   +5.77 1051 |  Purdue
1036  Cheikh Biteye             =  +0.95      113  |   -0.17 1874 |   +1.12  562 |   -3.95 1945 |  Nicholls
1037  Erik Makke                =  +0.95      245  |   +1.55  411 |   -0.60 2274 |   +3.75 1240 |  SFA
1038  Aaron Goldstein           =  +0.95      125  |   +1.27  566 |   -0.32 1962 |   +2.45 1353 |  South Alabama
1039  King Grace                =  +0.95      245  |   +1.73  332 |   -0.78 2439 |   +8.82  794 |  Mississippi St.
1040  Ashley Sims, II           =  +0.95      303  |   +0.08 1597 |   +0.87  731 |   -7.29 2258 |  Southeastern La.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1041  Kerem Konan               =  +0.94      332  |   +0.65 1012 |   +0.29 1292 |   +7.86  859 |  Duquesne
1042  Arrinten Page             =  +0.94      231  |   +0.02 1662 |   +0.92  690 |   +5.76 1053 |  Providence
1043  Lance Waddles             =  +0.94      420  |   +1.94  256 |   -1.00 2613 |   -1.08 1665 |  Campbell
1044  Jaylin Stewart            =  +0.94      113  |   +1.41  477 |   -0.47 2126 |   +6.26  999 |  SMU
1045  Baron Walker              =  +0.93      128  |   +0.88  831 |   +0.05 1578 |  +10.71  632 |  Butler
1046  Kaleb Banks               =  +0.93      184  |   +0.19 1478 |   +0.74  834 |   +8.94  783 |  Tulsa
1047  Katrelle Harmon           =  +0.93      278  |   +0.98  763 |   -0.05 1687 |   +7.61  881 |  Creighton
1048  Kristian Gonzalez         =  +0.93      242  |   +0.62 1043 |   +0.31 1267 |   +0.23 1554 |  Idaho
1049  Amadou Doumbia            =  +0.93      248  |   +0.08 1599 |   +0.85  743 |   +7.93  851 |  Arkansas St.
1050  Yonatan Levy              =  +0.93      244  |   +0.38 1282 |   +0.54 1012 |   +5.22 1099 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1051  Hudson Mayes              =  +0.93      245  |   +1.21  600 |   -0.28 1917 |   +8.45  810 |  New Mexico
1052  Brett Decker Jr.          =  +0.92      244  |   +0.94  789 |   -0.02 1659 |  +13.55  439 |  Baylor
1053  Khaman Maker              =  +0.92      192  |   +0.23 1437 |   +0.69  889 |   +7.95  850 |  Marshall
1054  Vincent Delano            =  +0.92      230  |   +0.91  811 |   +0.01 1626 |   -6.25 2153 |  Northern Colo.
1055  Kennard Davis Jr.         =  +0.92      333  |   +0.22 1447 |   +0.70  879 |   +7.84  861 |  Missouri
1056  Colin White               =  +0.92      135  |   -0.25 1956 |   +1.17  518 |   +9.68  722 |  Akron
1057  Olivier Rioux             =  +0.92      204  |   +0.53 1126 |   +0.39 1174 |   +5.25 1097 |  UC Irvine
1058  Gabe Weis                 =  +0.92      129  |   +0.68  988 |   +0.24 1362 |   +4.45 1170 |  Western Ky.
1059  Gabriel Landeira          =  +0.92      159  |   +0.63 1037 |   +0.29 1286 |  +11.63  567 |  Georgetown
1060  Uzziah Buntyn             =  +0.92      212  |   +0.91  809 |   +0.00 1633 |   +6.25 1000 |  NIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1061  Jamari McDowell           =  +0.91      301  |   +1.93  262 |   -1.02 2623 |  +10.50  648 |  Wake Forest
1062  Dominick Nelson           =  +0.91      318  |   -0.14 1830 |   +1.05  604 |   +0.49 1538 |  Utah Valley
1063  Isaiah Lewis              =  +0.91      155  |   +0.03 1649 |   +0.87  723 |   -0.01 1574 |  A&M-Corpus Christi
1064  Marley Zeller             =  +0.91      141  |   +0.31 1350 |   +0.59  972 |   +4.52 1163 |  Cal St. Fullerton
1065  Troy Henderson            =  +0.90      137  |   +0.80  901 |   +0.10 1499 |  +12.51  505 |  Tennessee
1066  Adlan Elamin              =  +0.90      146  |   +0.25 1420 |   +0.65  934 |  +13.48  451 |  Cincinnati
1067  Grant Neal                =  +0.90      180  |   +0.31 1345 |   +0.58  981 |   -3.00 1848 |  Bellarmine
1068  Mike James                =  +0.89      394  |   -0.33 2043 |   +1.23  493 |   +7.12  927 |  South Fla.
1069  Dallis Dillard            =  +0.89      220  |   +0.79  914 |   +0.11 1490 |   +1.86 1400 |  Temple
1070  Jaxson Ford               =  +0.89      177  |   -0.18 1878 |   +1.07  594 |   -4.38 1983 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1071  Michael Belle             =  +0.89      212  |   +0.60 1063 |   +0.29 1294 |   +8.06  842 |  VCU
1072  Jonathan Griman           =  +0.89      135  |   +0.39 1274 |   +0.50 1073 |   +7.69  874 |  Arizona St.
1073  Rory Hawke                =  +0.89       98  |   +1.32  533 |   -0.43 2089 |  +13.48  454 |  Saint Mary's (CA)
1074  Logan Duncomb             =  +0.89      312  |   +1.94  258 |   -1.05 2653 |  +11.35  585 |  Notre Dame
1075  Jerrin Samuel             =  +0.89      142  |   -0.02 1706 |   +0.91  700 |  +10.78  628 |  Furman
1076  Mookie Cook               =  +0.88      224  |   +0.81  888 |   +0.07 1542 |   +6.01 1022 |  San Jose St.
1077  Tyus Parrish-Tillman      =  +0.88      217  |   -0.24 1940 |   +1.12  558 |   -0.93 1648 |  UC Riverside
1078  Chansey Willis Jr.        =  +0.88      286  |   +0.73  952 |   +0.16 1439 |   +1.54 1428 |  Kent St.
1079  Elias Rapieque            =  +0.88      196  |   -1.25 2764 |   +2.13  112 |   +4.57 1159 |  Loyola Chicago
1080  Isaac Hawkins             =  +0.88      181  |   +0.97  767 |   -0.10 1733 |   +1.25 1451 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1081  Uriyah Rojas              =  +0.88      305  |   +1.59  384 |   -0.71 2384 |  +10.06  684 |  Wyoming
1082  Kayde Dotson              =  +0.87      149  |   +0.17 1503 |   +0.71  868 |   -1.13 1670 |  UC San Diego
1083  Rene D'Amelio             =  +0.87      181  |   -0.13 1823 |   +1.01  633 |   +0.29 1550 |  California Baptist
1084  Kris Keinys               =  +0.87      151  |   +0.80  894 |   +0.07 1549 |   +9.93  695 |  Houston Christian
1085  Solomon Ominu             =  +0.87      149  |   +0.30 1364 |   +0.56  997 |   -6.45 2171 |  LSU New Orleans
1086  Zach Kinziger             =  +0.87      162  |   +0.79  912 |   +0.08 1534 |   +5.20 1103 |  Wisconsin
1087  Devin Royal               =  +0.87      371  |   +0.20 1465 |   +0.66  916 |   +6.46  979 |  Villanova
1088  EJ Vernon                 =  +0.86      193  |   -0.84 2464 |   +1.71  226 |   +7.27  909 |  Boston U.
1089  Julius Thedford           =  +0.86      192  |   +0.73  949 |   +0.14 1461 |   +4.25 1191 |  Memphis
1090  Rolyns Aligbe             =  +0.86      181  |   -0.38 2079 |   +1.24  488 |  +12.16  534 |  Xavier


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1091  Julien Gomez              =  +0.86      184  |   +0.43 1236 |   +0.43 1138 |   +7.04  931 |  Western Mich.
1092  Christophe Pare           =  +0.85      126  |   -0.69 2339 |   +1.55  307 |   -8.29 2353 |  UIW
1093  Ty Pence                  =  +0.85      253  |   +0.36 1301 |   +0.49 1082 |   +8.71  801 |  Akron
1094  Dax Hall                  =  +0.85      215  |   +1.98  247 |   -1.12 2706 |   +9.58  729 |  New Mexico
1095  Montana Wheeler           =  +0.85      164  |   +0.91  816 |   -0.06 1696 |   +3.45 1270 |  Kansas St.
1096  Cameron Holmes            =  +0.84      198  |   +1.24  581 |   -0.40 2050 |  +12.01  545 |  Arizona
1097  M.J. Wardlow              =  +0.84      190  |   +0.88  836 |   -0.03 1671 |   +5.50 1080 |  Lamar University
1098  Aidan McDowell            =  +0.84      342  |   +0.27 1404 |   +0.57  988 |   -1.90 1732 |  Sam Houston
1099  Cade Bennett              =  +0.84      194  |   +1.16  632 |   -0.32 1960 |   -5.79 2117 |  Northern Ariz.
1100  Caden Powell              =  +0.84      215  |   +0.32 1342 |   +0.52 1040 |  +10.59  642 |  Baylor


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1101  Isaiah Johnson-Arigu      =  +0.84      290  |   +1.56  406 |   -0.72 2386 |   -5.12 2052 |  UNI
1102  Roddie Anderson III       =  +0.84      331  |   -0.05 1728 |   +0.89  712 |   +9.44  742 |  Seton Hall
1103  Josh Bowman               =  +0.84      137  |   +1.03  724 |   -0.19 1825 |   +7.35  903 |  Chattanooga
1104  Billy Smith               =  +0.84      306  |   +1.45  460 |   -0.62 2292 |   +0.84 1496 |  IU Indy
1105  Cade Norris               =  +0.83      317  |   +1.43  466 |   -0.60 2268 |   -0.16 1589 |  Samford
1106  Will Felton               =  +0.83      246  |   +0.00 1681 |   +0.83  760 |   +2.92 1315 |  N.C. A&T
1107  Jayden Dawson             =  +0.83      297  |   +0.37 1296 |   +0.46 1113 |   +5.52 1077 |  Loyola Chicago
1108  Orlando Lovejoy           =  +0.83      299  |   +0.18 1488 |   +0.64  945 |   -1.41 1688 |  Green Bay
1109  Aidan Hadaway             =  +0.82      162  |   -0.72 2357 |   +1.54  316 |   -1.24 1677 |  Green Bay
1110  Owen Bronston, Jr.        =  +0.82      160  |   +0.15 1528 |   +0.67  901 |   -4.30 1975 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1111  Michael Marcus Jr.        =  +0.81      110  |   +0.96  781 |   -0.14 1783 |  +15.72  334 |  George Mason
1112  Ven-Allen Lubin           =  +0.81      382  |   +0.50 1149 |   +0.31 1270 |   +9.38  746 |  NC State
1113  Vaughn Weems              =  +0.81      348  |   +0.80  900 |   +0.01 1629 |   +7.55  887 |  Nevada
1114  Kaden Magwood             =  +0.81      157  |   +0.48 1174 |   +0.33 1237 |  +12.93  486 |  Murray St.
1115  HARRY.BEAUCHAMP           =  +0.81       99  |   -0.11 1799 |   +0.92  696 |   -1.52 1696 |  Central Ark.
1116  Elijah Mahi               =  +0.81      278  |   +0.87  843 |   -0.06 1698 |   +5.78 1050 |  Santa Clara
1117  Gerard O'Keefe            =  +0.81      340  |   +0.97  772 |   -0.16 1797 |   +6.28  995 |  Columbia
1118  Mason Lee                 =  +0.81      277  |   +0.73  948 |   +0.08 1539 |   +2.56 1345 |  North Florida
1119  Cameron Grant             =  +0.81      336  |   +1.41  476 |   -0.61 2286 |   -5.63 2101 |  UNC Greensboro
1120  Devin Williams            =  +0.80      235  |   +0.92  807 |   -0.12 1758 |   +8.86  790 |  Seton Hall


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1121  Ishan Sharma              =  +0.80      375  |   +1.23  584 |   -0.43 2088 |  +10.72  631 |  Saint Louis
1122  Dellquan Warren           =  +0.80      283  |   +0.91  813 |   -0.11 1748 |   +6.69  949 |  McNeese
1123  Madden Collins            =  +0.80      357  |   +1.72  337 |   -0.92 2557 |   +0.30 1548 |  American
1124  Kaia Isaac                =  +0.80      265  |   -0.84 2462 |   +1.64  252 |   -3.00 1850 |  Portland
1125  Beau Billingsley          =  +0.80      156  |   -0.36 2063 |   +1.16  527 |   +0.51 1536 |  A&M-Corpus Christi
1126  Ozgur Cengiz              =  +0.79      196  |   +1.55  413 |   -0.75 2416 |   +5.99 1025 |  Stony Brook
1127  Dai Dai Ames              =  +0.79      256  |   -0.01 1696 |   +0.80  781 |   +7.97  848 |  Tennessee
1128  Lazar Milosevic           =  +0.79      240  |   +2.08  215 |   -1.29 2825 |   +1.76 1408 |  Longwood
1129  Marqus Marion             =  +0.79      269  |   +0.31 1356 |   +0.48 1091 |   +2.63 1337 |  ETSU
1130  Kamari Jones              =  +0.79      111  |   +0.23 1440 |   +0.55 1003 |   -3.70 1923 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1131  Eli Sancomb               =  +0.78      319  |   +1.67  352 |   -0.88 2531 |   +4.47 1168 |  Liberty
1132  Ruben Dominguez           =  +0.78      229  |   -0.46 2151 |   +1.24  483 |  +11.35  586 |  Xavier
1133  Malik Mack                =  +0.78      400  |   +0.42 1251 |   +0.37 1199 |   +4.58 1157 |  Providence
1134  Javon Perry               =  +0.78      101  |   +0.42 1250 |   +0.36 1203 |  +13.46  457 |  Rhode Island
1135  Elias Obenyah             =  +0.78      162  |   +0.07 1609 |   +0.71  871 |   +7.65  878 |  Stanford
1136  Terrence Brown            =  +0.77      370  |   +0.15 1529 |   +0.63  955 |   +2.44 1354 |  North Carolina
1137  Anton Strelnikov          =  +0.77      195  |   +0.30 1368 |   +0.47 1109 |   +4.93 1121 |  Dartmouth
1138  Adam Harakow              =  +0.77      237  |   +0.05 1627 |   +0.71  861 |   +6.44  980 |  Western Mich.
1139  Dhani Miller              =  +0.77      251  |   -0.18 1884 |   +0.95  674 |   +1.76 1407 |  Kent St.
1140  Precious Idiaru           =  +0.76      255  |   +1.46  457 |   -0.69 2362 |   -0.25 1595 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1141  Christopher Kirkpatrick   =  +0.76      289  |   +0.92  805 |   -0.16 1796 |   +1.94 1395 |  Princeton
1142  Cale Barclay              =  +0.76      210  |   +0.44 1224 |   +0.32 1253 |   -7.97 2326 |  Southern Utah
1143  Julius Price              =  +0.76      414  |   +0.61 1050 |   +0.15 1453 |   +6.95  935 |  Stanford
1144  Cole Certa                =  +0.76      398  |   -0.21 1920 |   +0.97  664 |   +0.96 1486 |  Clemson
1145  Oliver Junker             =  +0.76      121  |   +0.51 1141 |   +0.25 1353 |   +0.00 1571 |  North Dakota St.
1146  Antoine Lorick III        =  +0.75      272  |   +0.11 1552 |   +0.64  946 |   -1.97 1743 |  Buffalo
1147  Andrew Osasuyi            =  +0.75      125  |   +0.09 1579 |   +0.66  915 |  +12.03  543 |  Georgia
1148  Caden Pierce              =  +0.75      273  |   +0.52 1135 |   +0.23 1364 |   +4.73 1137 |  Purdue
1149  Jasraj Gill               =  +0.75      302  |   +0.25 1416 |   +0.50 1074 |   -2.05 1758 |  Lafayette
1150  Elijah Price              =  +0.75      363  |   +1.38  493 |   -0.64 2313 |   +7.69  876 |  Nevada


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1151  Christian Williams        =  +0.75      318  |   +0.66 1010 |   +0.09 1517 |   +3.23 1291 |  Cal St. Fullerton
1152  Marqui Worthy             =  +0.74      283  |   +1.47  452 |   -0.73 2392 |   +5.37 1090 |  San Diego
1153  Max Pikaar                =  +0.74      327  |   +1.58  392 |   -0.83 2490 |   +6.08 1014 |  Southern Ill.
1154  Maki Johnson              =  +0.74      289  |   +2.40  135 |   -1.66 3009 |   +4.87 1126 |  ETSU
1155  Ariik Mawien              =  +0.74      113  |   +0.69  977 |   +0.04 1587 |   -1.92 1735 |  Northern Colo.
1156  Elijah Duval              =  +0.74      202  |   +0.87  838 |   -0.14 1778 |   +3.21 1293 |  UAB
1157  David Terrell Jr.         =  +0.74      291  |   +0.44 1223 |   +0.30 1282 |   +9.82  707 |  SMU
1158  Hudson Scroggins          =  +0.74      103  |   +0.71  967 |   +0.03 1608 |   +7.16  925 |  Valparaiso
1159  Arness Lawson             =  +0.74      188  |   +0.56 1106 |   +0.18 1413 |   +7.75  871 |  Duquesne
1160  Langston Redfield         =  +0.73      161  |   +0.60 1062 |   +0.13 1467 |   +4.98 1118 |  UC Irvine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1161  Fynn Lastring             =  +0.73      202  |   +0.48 1176 |   +0.26 1335 |   +5.09 1111 |  New Mexico
1162  Ryan Jackson, Jr.         =  +0.73      115  |   +0.71  961 |   +0.01 1621 |   +9.63  725 |  UTEP
1163  Eoin Dillon               =  +0.73      193  |   -0.27 1987 |   +1.00  641 |   +2.70 1332 |  Belmont
1164  Ben Bradford              =  +0.73      324  |   -0.09 1777 |   +0.82  771 |   +2.56 1344 |  Col. of Charleston
1165  Quan Lax                  =  +0.73      193  |   +0.64 1023 |   +0.08 1528 |   -5.36 2072 |  North Ala.
1166  JaQualon "JQ" Roberts     =  +0.72      156  |   +0.28 1385 |   +0.44 1134 |  +12.20  531 |  Davidson
1167  John Bol                  =  +0.72      297  |   +0.03 1650 |   +0.69  885 |   +3.57 1254 |  UCF
1168  Hunter Harding            =  +0.71      160  |   +0.94  795 |   -0.22 1868 |   -2.07 1760 |  Elon
1169  Demar Burton              =  +0.71      188  |   +0.33 1331 |   +0.38 1185 |  -10.74 2555 |  Eastern Ill.
1170  Darius Washington III     =  +0.71      301  |   +0.55 1112 |   +0.16 1435 |   -1.31 1680 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1171  Milhan Charles            =  +0.71      139  |   +0.56 1102 |   +0.15 1449 |   +2.77 1326 |  Fla. Atlantic
1172  Parker Friedrichsen       =  +0.70      150  |   +0.49 1168 |   +0.22 1377 |   +5.21 1102 |  Washington
1173  Sam Wright                =  +0.70      282  |   +0.81  885 |   -0.11 1746 |   -0.40 1611 |  Colgate
1174  Kayvaun Mulready          =  +0.70      432  |   +1.60  380 |   -0.90 2544 |   +9.28  758 |  Georgetown
1175  Ryan Blount               =  +0.70      243  |   +0.45 1212 |   +0.25 1344 |   +3.16 1296 |  Tulane
1176  Luke Gray                 =  +0.70      280  |   +0.39 1276 |   +0.31 1268 |   -3.23 1870 |  Oral Roberts
1177  Jon Mekonnen              =  +0.70      281  |   +1.24  580 |   -0.54 2205 |   +5.93 1033 |  South Dakota St.
1178  Luka Savanovic            =  +0.70      114  |   +0.66 1002 |   +0.03 1600 |   +1.90 1397 |  Campbell
1179  Izzy Miles                =  +0.70      153  |   +0.63 1033 |   +0.07 1554 |   -2.79 1830 |  Northwestern St.
1180  Josh Reed                 =  +0.69      334  |   +0.28 1390 |   +0.41 1152 |   +6.31  993 |  Penn St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1181  Akbar Waheed III          =  +0.68      109  |   -0.44 2134 |   +1.13  551 |   +9.96  694 |  St. Bonaventure
1182  Dimitri Clerc             =  +0.68      112  |   -0.02 1704 |   +0.70  876 |   +6.34  990 |  Massachusetts
1183  Liutauras Lelevicius      =  +0.68      341  |   +0.62 1045 |   +0.06 1562 |   +2.04 1385 |  Clemson
1184  Marcis Ponder             =  +0.68      265  |   +0.67  996 |   +0.01 1630 |  +10.64  637 |  Florida St.
1185  Elijah Gertrude           =  +0.68      232  |   -0.13 1824 |   +0.81  773 |  +14.63  385 |  Virginia
1186  Josh Irving               =  +0.68      165  |   -0.12 1811 |   +0.80  787 |  +15.54  347 |  Texas A&M
1187  Dominykas Daubaris        =  +0.68      155  |   +1.27  567 |   -0.59 2256 |  +11.00  613 |  California
1188  Marcus McDonald           =  +0.68      169  |   +0.57 1091 |   +0.11 1488 |   -8.09 2339 |  LSU New Orleans
1189  Elton James               =  +0.68      169  |   +0.49 1162 |   +0.18 1409 |   -0.51 1616 |  Ga. Southern
1190  Sir Issac Herron          =  +0.68      108  |   +0.14 1534 |   +0.53 1027 |   +2.72 1330 |  Temple


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1191  Abou Magassa              =  +0.67      158  |   +1.09  667 |   -0.42 2075 |   -3.32 1876 |  UNC Asheville
1192  TreVaun Clark             =  +0.67      126  |   +0.03 1651 |   +0.65  939 |   +0.00 1572 |  UT Arlington
1193  Sam Orme                  =  +0.67      252  |   +0.13 1543 |   +0.54 1013 |  +14.16  404 |  Nebraska
1194  Marin Petkov              =  +0.67      140  |   +0.14 1535 |   +0.53 1033 |   +5.15 1106 |  Ohio
1195  Ryan Burbach              =  +0.67      152  |   -0.16 1866 |   +0.83  753 |   +4.60 1152 |  Cornell
1196  Bryson Lucas              =  +0.67      327  |   +2.17  186 |   -1.50 2944 |   +0.96 1488 |  FGCU
1197  Daemar Kelly              =  +0.67      117  |   -0.22 1928 |   +0.89  708 |   -4.06 1955 |  Mercyhurst
1198  Oscar Goodman             =  +0.67      110  |   +0.39 1278 |   +0.28 1307 |   +9.89  700 |  Michigan
1199  Kris Parker               =  +0.67      181  |   -1.07 2635 |   +1.74  212 |   +7.74  872 |  Kennesaw St.
1200  Dylan Bordon              =  +0.66      414  |   -0.45 2138 |   +1.12  564 |   +3.48 1266 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1201  Amon Dörries              =  +0.66      303  |   +1.73  329 |   -1.07 2663 |   +4.51 1166 |  Richmond
1202  Saliou Niang              =  +0.66      295  |   +0.56 1103 |   +0.10 1497 |  +15.87  330 |  LSU
1203  Chendall Weaver           =  +0.66      209  |   +0.21 1462 |   +0.45 1117 |  +13.08  477 |  Houston
1204  Foday Sheriff             =  +0.66      210  |   +1.31  542 |   -0.65 2329 |   -7.04 2227 |  Chicago St.
1205  Dylan James               =  +0.66      292  |   -0.93 2524 |   +1.58  287 |  +16.18  308 |  George Washington
1206  Ndewedo Newbury           =  +0.66      259  |   -0.55 2222 |   +1.20  501 |   +4.30 1187 |  San Francisco
1207  Sean Logan                =  +0.65      321  |   -1.12 2680 |   +1.77  194 |   +8.48  809 |  Saint Joseph's
1208  Lathan Sommerville        =  +0.65      214  |   +1.24  582 |   -0.59 2253 |   +2.36 1361 |  Washington
1209  Augustus Gerhart          =  +0.65      243  |   +0.47 1186 |   +0.18 1410 |   +4.18 1200 |  Penn
1210  Josiah Cunningham         =  +0.65      246  |   +0.98  759 |   -0.33 1973 |   +7.99  847 |  Columbia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1211  Brandon Rechsteiner       =  +0.65      397  |   +0.42 1241 |   +0.23 1370 |   -0.66 1627 |  Kansas St.
1212  Ronnie Harrison           =  +0.65      290  |   +0.53 1124 |   +0.12 1480 |   -2.00 1749 |  Washington St.
1213  Joshua Obiora             =  +0.65      340  |   +1.13  651 |   -0.48 2131 |   -1.35 1684 |  Delaware St.
1214  Caden Symons              =  +0.65      289  |   +0.82  881 |   -0.17 1804 |   +1.56 1426 |  Evansville
1215  Deywilk Tavarez           =  +0.64      128  |   +1.15  636 |   -0.50 2167 |   -3.76 1930 |  Hofstra
1216  Korbin Dixon              =  +0.64      108  |   -0.46 2150 |   +1.10  574 |   +0.74 1510 |  Elon
1217  Donovan Williams Jr.      =  +0.64      138  |   +1.29  555 |   -0.65 2325 |  +14.70  382 |  Georgia
1218  Del Jones                 =  +0.64      123  |   -0.98 2565 |   +1.62  265 |   +9.74  718 |  Seton Hall
1219  Xabi Lopez                =  +0.64      107  |   +1.21  598 |   -0.57 2240 |   +1.70 1411 |  Abilene Christian
1220  Seydina N'Diaye           =  +0.64      226  |   -0.50 2180 |   +1.13  547 |   +3.82 1235 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1221  Jahki Gupton              =  +0.64      172  |   +3.20   36 |   -2.56 3183 |   -7.80 2310 |  Norfolk St.
1222  Izaiah Day                =  +0.64      165  |   +1.21  599 |   -0.57 2239 |   -3.52 1901 |  Morehead St.
1223  Will James, Jr.           =  +0.64      289  |   -0.30 2016 |   +0.94  680 |   +0.27 1551 |  Toledo
1224  Luke Skaljac              =  +0.64      277  |   +1.14  637 |   -0.50 2165 |   +5.32 1092 |  Miami (OH)
1225  Julen Iturbe              =  +0.64      310  |   +0.46 1199 |   +0.18 1415 |   +1.06 1473 |  American
1226  Tunde Vahlberg Fasasi     =  +0.64      328  |   +0.58 1082 |   +0.06 1568 |   +7.23  916 |  New Mexico
1227  Riley Jacobs              =  +0.63      330  |   -0.07 1748 |   +0.70  878 |   -5.81 2121 |  UMBC
1228  Chidi Chiakwelu           =  +0.63      252  |   +0.19 1479 |   +0.44 1131 |   -2.76 1828 |  Presbyterian
1229  Maruan Cicic              =  +0.63      145  |   +1.20  603 |   -0.57 2237 |   -0.99 1657 |  Green Bay
1230  Ylan Esso Essis           =  +0.63      274  |   -0.08 1758 |   +0.71  870 |   +6.27  996 |  UC Davis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1231  Bryce Heard               =  +0.63      259  |   +0.08 1602 |   +0.55 1005 |   +9.76  715 |  Wichita St.
1232  Ali Assran                =  +0.63      152  |   -0.35 2050 |   +0.97  661 |   -4.89 2029 |  Cal Poly
1233  Jaylen Thompson           =  +0.63      226  |   -0.68 2324 |   +1.31  444 |   +3.90 1227 |  Pacific
1234  Jaheem Webber             =  +0.63      226  |   +0.37 1292 |   +0.25 1339 |   +7.37  900 |  Southern Ill.
1235  Noah Lewis                =  +0.63      179  |   +0.54 1120 |   +0.09 1516 |   +9.75  716 |  Wright St.
1236  Mike Broxton jr           =  +0.63      129  |   +1.39  490 |   -0.76 2425 |   -0.91 1647 |  UTSA
1237  Dallas Washington         =  +0.63      177  |   +0.35 1314 |   +0.27 1315 |   -0.35 1606 |  UC Riverside
1238  Maksim Brnovic            =  +0.62      184  |   +1.19  610 |   -0.57 2236 |  +10.94  618 |  Arizona
1239  Buddy Hammer Jr.          =  +0.62      170  |   -0.06 1741 |   +0.68  897 |   +9.17  769 |  Akron
1240  Dayan Nessah              =  +0.62      280  |   +0.14 1530 |   +0.47 1098 |   +5.95 1029 |  Loyola Chicago


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1241  Brandon Garrison          =  +0.62      246  |   +1.71  338 |   -1.10 2679 |   +4.07 1210 |  Alabama
1242  Scottie Hubbard           =  +0.62      119  |   +0.51 1143 |   +0.11 1491 |   +6.64  953 |  Old Dominion
1243  Will Shaver               =  +0.62      243  |   -0.10 1788 |   +0.72  859 |   -0.33 1601 |  Samford
1244  Gus Yalden                =  +0.61      152  |   +0.70  971 |   -0.09 1723 |   +5.29 1093 |  Vermont
1245  Ben Shtolzberg            =  +0.61      179  |   +0.82  879 |   -0.21 1852 |  +15.83  332 |  Murray St.
1246  Dillon Watt               =  +0.61      303  |   +0.58 1077 |   +0.03 1605 |   -2.68 1816 |  Army West Point
1247  Luke Rasmussen            =  +0.61      267  |   +0.10 1569 |   +0.52 1047 |   +4.23 1196 |  Marshall
1248  Emmanuel Stephen          =  +0.61      101  |   +0.86  857 |   -0.24 1889 |   +2.92 1316 |  CSUN
1249  Tylon Chatman             =  +0.61      236  |   -0.58 2245 |   +1.19  506 |   -3.16 1866 |  UNC Asheville
1250  Yoav Berman               =  +0.61      363  |   +0.62 1039 |   -0.02 1657 |   +7.23  915 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1251  Trey Harris III           =  +0.61      185  |   +0.51 1146 |   +0.10 1502 |   -0.88 1642 |  Tarleton St.
1252  Shane Blakeney            =  +0.61      129  |   +0.55 1111 |   +0.06 1565 |  +11.04  610 |  South Carolina
1253  Elidjah Savane            =  +0.61      261  |   -0.78 2409 |   +1.39  393 |   -0.76 1636 |  Ga. Southern
1254  Jacob Bascom              =  +0.60      147  |   -0.89 2506 |   +1.50  336 |   -2.18 1766 |  Central Mich.
1255  Kany Musungay Tchanda     =  +0.60      136  |   +0.79  909 |   -0.19 1826 |   +0.41 1545 |  Longwood
1256  Darius Adams              =  +0.60      198  |   -0.52 2201 |   +1.13  553 |  +11.51  574 |  NC State
1257  Stas Sivka                =  +0.60      192  |   +0.41 1259 |   +0.19 1400 |   +0.11 1562 |  William & Mary
1258  Mason Ritter              =  +0.60      289  |   +1.04  714 |   -0.44 2103 |   +6.26  998 |  Columbia
1259  Tianhao (Howie) Wu        =  +0.59      129  |   +0.19 1484 |   +0.40 1160 |  -15.27 2835 |  Mississippi Val.
1260  Braelon Green             =  +0.59      317  |   -0.84 2454 |   +1.43  373 |   +2.14 1373 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1261  Aidan Cammann             =  +0.59      184  |   +0.39 1280 |   +0.20 1389 |   +9.30  755 |  Stanford
1262  CADE.TYSON                =  +0.59      144  |   +1.23  587 |   -0.64 2318 |  +10.10  679 |  Minnesota
1263  Jamarion Davis-Fleming    =  +0.59      104  |   -0.93 2528 |   +1.52  326 |   +5.76 1052 |  Alabama
1264  Torian Lee                =  +0.59      135  |   +0.16 1510 |   +0.43 1139 |   +4.78 1132 |  UC Irvine
1265  Brandon Fussell           =  +0.59      148  |   +0.38 1283 |   +0.20 1390 |   +1.29 1449 |  Samford
1266  Rashaud Marshall          =  +0.58      241  |   -0.25 1967 |   +0.83  752 |   -3.65 1917 |  Austin Peay
1267  Jay Rodgers               =  +0.58      101  |   +0.15 1518 |   +0.43 1141 |   +9.32  753 |  Penn St.
1268  Johnny Kinziger           =  +0.58      385  |   +1.12  652 |   -0.54 2198 |   +1.65 1419 |  Illinois St.
1269  Tyler Harris              =  +0.58      156  |   -0.72 2362 |   +1.30  450 |   +1.54 1427 |  UNLV
1270  Brayden Young             =  +0.58      230  |   -0.90 2510 |   +1.48  343 |   -0.31 1598 |  Northeastern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1271  Hank Alvey                =  +0.58      290  |   -0.10 1790 |   +0.68  899 |   -0.39 1609 |  Lehigh
1272  Jaylen Alexander          =  +0.58      242  |   -1.40 2845 |   +1.98  139 |   -0.34 1603 |  Kansas St.
1273  Nic Codie                 =  +0.57      161  |   -0.74 2371 |   +1.31  441 |   +8.45  811 |  SMU
1274  Taj Au-Duke               =  +0.57      379  |   -0.17 1868 |   +0.74  833 |   +7.78  869 |  St. Bonaventure
1275  Alton Hamilton IV         =  +0.57      302  |   +0.03 1653 |   +0.55 1008 |   -7.21 2248 |  Eastern Wash.
1276  Diing Maiwen              =  +0.57      147  |   -0.23 1929 |   +0.80  785 |   -3.98 1948 |  FDU
1277  Boogie Fland              =  +0.57      122  |   +0.19 1483 |   +0.38 1181 |   +3.91 1226 |  Florida
1278  Adante’ Holiman           =  +0.57      295  |   +1.80  305 |   -1.23 2781 |   +5.47 1083 |  Old Dominion
1279  Damien Mayo Jr.           =  +0.57      325  |   +0.39 1277 |   +0.18 1411 |   +6.39  985 |  Southern Ill.
1280  Kareem Stagg              =  +0.57      268  |   +1.88  274 |   -1.31 2838 |   +9.71  720 |  Georgia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1281  Jabez Jenkins             =  +0.57      272  |   -0.85 2469 |   +1.42  380 |   +3.38 1278 |  Belmont
1282  Jalen Vazquez             =  +0.57      254  |   +1.02  726 |   -0.46 2120 |   +0.76 1506 |  Lehigh
1283  Alliou Fall               =  +0.56      197  |   -0.46 2149 |   +1.02  620 |   +0.81 1498 |  Iona
1284  Fabian Flores             =  +0.56      193  |   -0.52 2202 |   +1.09  587 |   +9.10  774 |  DePaul
1285  Massamba Diop             =  +0.56      262  |   +1.30  553 |   -0.74 2400 |   +6.56  966 |  Gonzaga
1286  Tristan Burth             =  +0.56      237  |   -0.61 2270 |   +1.17  521 |   -3.42 1887 |  New Haven
1287  Spencer Ahrens            =  +0.56      344  |   +1.63  367 |   -1.07 2665 |   +8.74  798 |  Boise St.
1288  Axton Perry               =  +0.56      178  |   +0.69  982 |   -0.13 1774 |   -4.96 2038 |  Southeast Mo. St.
1289  Jamari Phillips           =  +0.55      275  |   -0.18 1889 |   +0.74  838 |   -1.64 1708 |  Washington St.
1290  Armon Almuttar            =  +0.55      105  |   +0.05 1629 |   +0.50 1066 |   -2.58 1809 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1291  Christian Doerr           =  +0.55      231  |   -0.15 1842 |   +0.70  881 |   +6.58  961 |  Towson
1292  Gediminas Alisas          =  +0.55      207  |   +1.44  465 |   -0.89 2534 |   +3.12 1304 |  SFA
1293  Jeremiah Johnson          =  +0.55      180  |   +0.42 1252 |   +0.14 1460 |   +7.48  892 |  Tulsa
1294  Samson Reilly             =  +0.55      289  |   +2.18  184 |   -1.64 3000 |   -3.06 1856 |  Sacred Heart
1295  Benny Gealer              =  +0.55      303  |   +0.95  786 |   -0.40 2051 |   +5.91 1034 |  UIC
1296  Caleb Hollenbeck          =  +0.55      213  |   +1.06  693 |   -0.52 2177 |   +6.42  981 |  Tennessee Tech
1297  Myles Walker              =  +0.55      131  |   -0.19 1903 |   +0.74  831 |   +6.42  983 |  Nevada
1298  Marcus Jackson            =  +0.55      181  |   -0.18 1888 |   +0.73  845 |   -6.40 2166 |  Mercyhurst
1299  Matt Bewley               =  +0.55      124  |   -0.66 2309 |   +1.21  500 |   -7.06 2229 |  LIU
1300  Alonzo Clawson-Smith      =  +0.54      236  |   +0.75  936 |   -0.20 1842 |   -7.34 2264 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1301  Jed Miller                =  +0.54      246  |   +0.64 1022 |   -0.10 1736 |   +0.90 1492 |  Montana St.
1302  Brennan Miller            =  +0.54      241  |   +0.95  787 |   -0.41 2062 |   -2.48 1798 |  SIUE
1303  Trevian Carson            =  +0.54      131  |   -0.02 1698 |   +0.55 1007 |  +12.93  485 |  Cincinnati
1304  Ty-Laur Johnson           =  +0.54      265  |   -0.91 2513 |   +1.44  362 |   +0.59 1524 |  Tennessee St.
1305  Jorke Aav                 =  +0.53      206  |   -0.19 1894 |   +0.72  852 |   +1.21 1459 |  Longwood
1306  Jibbe Sicking             =  +0.53      295  |   -0.98 2563 |   +1.51  329 |   +3.12 1302 |  Kansas City
1307  Chad Cook                 =  +0.53      142  |   -1.17 2714 |   +1.70  233 |   +3.93 1223 |  Richmond
1308  Frederik Erichsen         =  +0.53      247  |   -0.44 2132 |   +0.97  663 |   -3.72 1927 |  Radford
1309  Eli Herbert               =  +0.52      283  |   +1.49  438 |   -0.96 2585 |   +3.93 1224 |  Liberty
1310  Cooper Schwieger          =  +0.52      167  |   -0.13 1818 |   +0.65  931 |  +12.53  504 |  Florida St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1311  Tajuan Simpkins           =  +0.52      262  |   +1.48  444 |   -0.96 2579 |   +7.69  875 |  Mississippi St.
1312  Gavin Gores               =  +0.52      234  |   -0.26 1969 |   +0.78  802 |  +10.03  688 |  Wyoming
1313  Kameron Foman             =  +0.52      277  |   +0.45 1211 |   +0.07 1543 |   -8.18 2345 |  Chicago St.
1314  Jayden Riley              =  +0.52      114  |   +0.01 1670 |   +0.51 1054 |   -0.70 1630 |  SIUE
1315  Brock Vice                =  +0.52      287  |   +1.02  728 |   -0.50 2166 |   -1.17 1672 |  Kansas St.
1316  Christian Martin          =  +0.52      127  |   -0.36 2061 |   +0.88  721 |   +4.13 1205 |  Massachusetts
1317  BJ Ward                   =  +0.52      368  |   +0.46 1197 |   +0.06 1570 |   +2.19 1368 |  ETSU
1318  Amael L'Etang             =  +0.51      310  |   -0.16 1855 |   +0.67  905 |   +4.63 1146 |  Dayton
1319  Bo Ogden                  =  +0.51      134  |   -0.19 1904 |   +0.70  873 |  +18.85  201 |  Texas
1320  Jaxson Terry              =  +0.51      139  |   +0.61 1059 |   -0.10 1732 |   +5.72 1056 |  Boston U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1321  Nehemiah Pollard          =  +0.51       98  |   +0.47 1189 |   +0.04 1590 |   +1.94 1394 |  Portland St.
1322  Connor Dubsky             =  +0.51      254  |   +1.64  364 |   -1.13 2713 |   -4.57 2002 |  UNC Asheville
1323  Isaiah Abraham            =  +0.50      290  |   +0.44 1228 |   +0.07 1551 |   +1.22 1457 |  Kansas St.
1324  Jordan Marsh              =  +0.50      200  |   +0.38 1290 |   +0.13 1472 |   +2.35 1362 |  Temple
1325  Kamden McGilveary         =  +0.50      181  |   +0.48 1173 |   +0.02 1609 |   -5.66 2104 |  Ball St.
1326  Luke Winkel               =  +0.50      294  |   +0.36 1305 |   +0.15 1454 |   -2.33 1785 |  North Dakota
1327  De'Ante Green             =  +0.50      304  |   +0.54 1116 |   -0.04 1675 |   +6.56  967 |  Tennessee Tech
1328  Dallas Hobbs              =  +0.50      221  |   +0.18 1494 |   +0.32 1249 |   +1.09 1471 |  Rice
1329  Ben Oosterbaan            =  +0.50      196  |   -0.28 1995 |   +0.78  799 |   +8.16  830 |  San Francisco
1330  Emmanuel Innocenti        =  +0.50      195  |   +0.50 1157 |   -0.00 1642 |   +7.71  873 |  Arizona St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1331  Xander Pintelon           =  +0.50      200  |   -0.25 1959 |   +0.75  829 |   +9.63  724 |  Wake Forest
1332  Reese Miller              =  +0.50      272  |   -0.33 2046 |   +0.83  756 |   +6.91  937 |  UTEP
1333  Andrew Hilman             =  +0.50      319  |   +0.24 1428 |   +0.25 1343 |   +2.93 1314 |  San Francisco
1334  Isaac Celiscar            =  +0.50      257  |   -0.05 1727 |   +0.54 1017 |   +9.88  702 |  Baylor
1335  Paulius Narvilas          =  +0.50      249  |   +0.78  919 |   -0.28 1920 |   +2.12 1377 |  VMI
1336  Josh Smith                =  +0.49      250  |   +0.94  788 |   -0.45 2115 |   -4.62 2005 |  Southern Ind.
1337  Isaiah Mbeng              =  +0.49      214  |   +0.17 1499 |   +0.32 1256 |   -2.00 1750 |  Elon
1338  Federico Grani            =  +0.49      123  |   +0.01 1673 |   +0.48 1086 |   +9.46  740 |  New Mexico
1339  Josiah Moore              =  +0.49      302  |   -0.28 1991 |   +0.77  815 |   +3.14 1298 |  Tulane
1340  Ashton Simmons            =  +0.49      101  |   +0.66 1005 |   -0.18 1810 |   +6.50  977 |  SFA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1341  Kevon Vanderhorst         =  +0.48      448  |   -0.65 2304 |   +1.14  546 |   -0.63 1624 |  Iona
1342  Josiah Shackelford        =  +0.48      319  |   +1.54  415 |   -1.06 2657 |   +1.48 1430 |  Bowling Green
1343  Kam Burton                =  +0.48      257  |   +1.83  296 |   -1.35 2857 |   -1.03 1661 |  La Salle
1344  Jabri Fitzpatrick         =  +0.48      282  |   +0.13 1540 |   +0.35 1216 |   +2.13 1375 |  Eastern Mich.
1345  Darius Ratliff            =  +0.48      251  |   -0.22 1926 |   +0.70  884 |  +15.60  342 |  Southern California
1346  Jayden Johnson            =  +0.48      100  |   +1.22  594 |   -0.74 2401 |   +1.68 1415 |  Bowling Green
1347  Jaden Tengan              =  +0.48      322  |   +2.02  227 |   -1.54 2959 |   -5.78 2115 |  Long Beach St.
1348  Joe Sayler                =  +0.48      310  |   +1.29  560 |   -0.81 2472 |   +5.22 1100 |  South Dakota St.
1349  Jack Browder              =  +0.47      193  |   +1.00  743 |   -0.53 2184 |   -0.03 1577 |  Campbell
1350  Tom House                 =  +0.47      325  |   +1.23  585 |   -0.76 2422 |   +7.43  893 |  Furman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1351  Noah Feddersen            =  +0.47      291  |   -0.65 2299 |   +1.12  556 |   +3.47 1269 |  Colorado
1352  Kareem Thomas             =  +0.47      121  |   -1.55 2932 |   +2.02  129 |  +13.48  453 |  Seton Hall
1353  Karl Poom                 =  +0.47      166  |   +1.00  745 |   -0.53 2189 |   -4.60 2004 |  North Dakota St.
1354  Luke Isaak                =  +0.46      109  |   -0.05 1730 |   +0.52 1043 |   +6.19 1005 |  UC Irvine
1355  Tiefing Diawara           =  +0.46      142  |   +1.76  323 |   -1.30 2831 |   +6.54  968 |  South Fla.
1356  Jeremy Elyzee             =  +0.46      330  |   +1.27  564 |   -0.81 2471 |   +0.49 1540 |  UAB
1357  Anquan Boldin Jr.         =  +0.46      225  |   +0.51 1138 |   -0.05 1692 |   -7.11 2234 |  Stonehill
1358  Blake Forrest             =  +0.46      268  |   -0.08 1763 |   +0.54 1021 |   -1.57 1704 |  Colgate
1359  Bradyn Hubbard            =  +0.46      243  |   +1.20  606 |   -0.74 2403 |   -2.69 1818 |  Little Rock
1360  Mikehi Williams           =  +0.46      180  |   +0.94  796 |   -0.48 2134 |   +3.50 1261 |  Cornell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1361  Dace Pleasant             =  +0.45      184  |   -0.91 2512 |   +1.36  412 |   -7.38 2266 |  Omaha
1362  Jayden Williams           =  +0.45      111  |   +0.15 1517 |   +0.30 1279 |  -15.18 2832 |  Jackson St.
1363  Kanaan Carlyle            =  +0.45      405  |   +0.68  993 |   -0.22 1864 |   -1.55 1699 |  Fla. Atlantic
1364  Chandler Watts            =  +0.45      158  |   +0.41 1255 |   +0.04 1597 |   -4.73 2012 |  Southern Miss.
1365  Oliver Kanden             =  +0.45      139  |   +0.96  777 |   -0.52 2175 |   +2.65 1335 |  Pepperdine
1366  Owen Larson               =  +0.45      379  |   -0.07 1749 |   +0.52 1044 |   +1.21 1458 |  Drake
1367  Jeff Nwankwo              =  +0.45      315  |   -0.23 1930 |   +0.67  904 |   -3.41 1886 |  Youngstown St.
1368  Isaiah Sutherland         =  +0.44      203  |   +0.41 1263 |   +0.04 1594 |   -2.25 1774 |  Green Bay
1369  Jaiun Simon               =  +0.44      129  |   -0.21 1918 |   +0.65  930 |   +7.83  863 |  Dayton
1370  Jayce Nathaniel           =  +0.44      227  |   +0.38 1288 |   +0.07 1555 |   +4.90 1124 |  UIC


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1371  Trey Williams Jr          =  +0.44      131  |   +0.22 1448 |   +0.22 1375 |   +0.93 1490 |  Missouri St.
1372  Romari Robinson           =  +0.44      123  |   +0.32 1343 |   +0.12 1475 |   -3.57 1906 |  Sacramento St.
1373  Xavier Amos               =  +0.44      159  |   -0.26 1974 |   +0.70  880 |   +6.29  994 |  Loyola Chicago
1374  Jamier Jones              =  +0.44      279  |   +0.40 1268 |   +0.04 1598 |   +4.08 1209 |  Missouri
1375  TJ Power                  =  +0.44      400  |   +0.42 1246 |   +0.02 1618 |   +2.41 1356 |  Penn
1376  Carter Bjerke             =  +0.44      363  |   +0.72  957 |   -0.28 1918 |   +4.93 1120 |  St. Thomas (MN)
1377  Quintero Barnett          =  +0.43      342  |   -0.16 1852 |   +0.59  973 |   -1.09 1666 |  Middle Tenn.
1378  Landon Clark              =  +0.43      273  |   +0.52 1130 |   -0.09 1724 |   +0.67 1515 |  Princeton
1379  Nyk Lewis                 =  +0.43      343  |   +1.11  659 |   -0.68 2352 |   +7.52  888 |  VCU
1380  Devon Pryor               =  +0.43      256  |   -0.57 2239 |   +1.00  635 |   -3.12 1865 |  UTRGV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1381  Josh Goodwin              =  +0.43      116  |   +0.12 1548 |   +0.31 1273 |   +1.08 1472 |  Northeastern
1382  Nick Petronio             =  +0.42      353  |   +0.75  932 |   -0.33 1968 |   +2.14 1374 |  Delaware
1383  Danny Carbuccia           =  +0.42      318  |   -1.17 2718 |   +1.60  280 |   +2.70 1331 |  Massachusetts
1384  JT Pettigrew              =  +0.42      281  |   +0.67 1000 |   -0.24 1888 |   +4.25 1193 |  Valparaiso
1385  Dorian Finister           =  +0.42      241  |   -0.58 2246 |   +1.00  642 |   +5.80 1048 |  Charlotte
1386  James Morrow              =  +0.42      212  |   -0.02 1708 |   +0.44 1128 |  -11.11 2586 |  Jacksonville
1387  Je'Shawn Stevenson        =  +0.42      406  |   +0.46 1193 |   -0.04 1680 |   +1.84 1402 |  North Texas
1388  Dwayne Aristode           =  +0.42      210  |   +1.17  627 |   -0.75 2412 |   +5.69 1061 |  Oregon
1389  Luke Jack                 =  +0.42      161  |   -0.24 1947 |   +0.66  921 |   -4.79 2015 |  Lipscomb
1390  Terrance Ford Jr.         =  +0.42      109  |   -1.15 2704 |   +1.57  296 |   -0.06 1578 |  UNLV


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1391  Ognjen Stankovic          =  +0.41      307  |   +0.06 1619 |   +0.35 1214 |   -2.74 1827 |  Manhattan
1392  Dallas Gardner            =  +0.41      460  |   +0.43 1237 |   -0.02 1654 |   -1.96 1741 |  Ga. Southern
1393  Ryan Agarwal              =  +0.41      269  |   -0.14 1834 |   +0.56 1001 |   +4.32 1186 |  Loyola Chicago
1394  Izan Almansa              =  +0.41      238  |   -0.80 2420 |   +1.21  498 |   +3.88 1231 |  Gonzaga
1395  Jevon Porter              =  +0.41      368  |   +0.79  910 |   -0.38 2023 |   +0.89 1493 |  LMU (CA)
1396  Abdullah Ahmed            =  +0.41      197  |   -1.49 2892 |   +1.90  160 |   +0.98 1483 |  Massachusetts
1397  Martin Giant              =  +0.41      148  |   +0.93  798 |   -0.52 2182 |   -5.06 2046 |  UNC Greensboro
1398  Papa Amadou Kante         =  +0.41      211  |   +0.77  926 |   -0.36 1999 |   -2.04 1756 |  Little Rock
1399  Rahmir Barno              =  +0.41      171  |   +1.25  573 |   -0.85 2500 |   -1.99 1746 |  UC San Diego
1400  Armandas Bancevicius      =  +0.40      142  |   +0.24 1435 |   +0.17 1428 |   +2.27 1364 |  UT Martin


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1401  Harrison Beauchamp        =  +0.40      100  |   +0.63 1031 |   -0.24 1874 |   -5.49 2083 |  Central Ark.
1402  Cobi Campbell             =  +0.40      127  |   +1.58  388 |   -1.19 2755 |   +6.05 1017 |  Liberty
1403  Will Occomy               =  +0.40       99  |   -1.18 2726 |   +1.58  289 |   -3.43 1890 |  Robert Morris
1404  Aleksa Dimitrijevic       =  +0.40      100  |   +0.34 1319 |   +0.05 1573 |   +8.09  840 |  Tulsa
1405  Damarien Yates            =  +0.40      140  |   -0.48 2169 |   +0.88  722 |   -6.22 2150 |  North Ala.
1406  Isaiah Malone             =  +0.39      161  |   +0.72  953 |   -0.33 1971 |   +3.09 1305 |  UCF
1407  Tyran Mason               =  +0.39      359  |   +0.11 1558 |   +0.28 1299 |   +2.94 1313 |  ETSU
1408  Evan Stinson              =  +0.39      194  |   -0.90 2511 |   +1.29  455 |   +4.56 1160 |  Stanford
1409  Nick Allen                =  +0.39      123  |   -0.02 1701 |   +0.41 1157 |   +4.22 1197 |  Illinois St.
1410  Jaylen Harrell            =  +0.39      338  |   +1.40  486 |   -1.02 2620 |   -3.74 1928 |  Washington St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1411  Tim Franks                =  +0.39      302  |   +0.29 1375 |   +0.09 1513 |   +3.94 1220 |  St. Thomas (MN)
1412  Makhan Diouf              =  +0.38      161  |   -0.25 1965 |   +0.64  948 |   -2.23 1773 |  Lindenwood
1413  Dayton Forsythe           =  +0.38      157  |   +0.51 1144 |   -0.12 1764 |   +9.91  699 |  Oklahoma
1414  Jayden Pretty             =  +0.38      111  |   +0.08 1592 |   +0.30 1277 |   +0.76 1505 |  South Carolina St.
1415  Joshua Skinner            =  +0.38      205  |   -1.55 2929 |   +1.93  151 |   -8.60 2380 |  LIU
1416  Kyle Evans                =  +0.38      159  |   -0.45 2135 |   +0.83  759 |   +9.01  780 |  NC State
1417  Ashton Reynolds           =  +0.38      174  |   -0.24 1951 |   +0.62  959 |   -7.11 2235 |  Central Conn. St.
1418  Ethan Lin                 =  +0.38      202  |   +1.16  633 |   -0.78 2443 |   +2.77 1325 |  Penn
1419  Jamie Kaiser, Jr.         =  +0.37      373  |   +0.66 1006 |   -0.29 1923 |   +3.43 1273 |  Richmond
1420  Damarion Winston          =  +0.37      136  |   -1.30 2788 |   +1.67  241 |   -3.52 1900 |  A&M-Corpus Christi


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1421  Mari Jordan               =  +0.37      270  |   -0.55 2227 |   +0.92  689 |   -9.95 2494 |  Bethune-Cookman
1422  Jacob Meyer               =  +0.37      464  |   +0.07 1604 |   +0.29 1290 |   +0.99 1481 |  Georgia St.
1423  Kiyan Anthony             =  +0.36      247  |   -0.57 2236 |   +0.93  685 |  +12.28  522 |  Syracuse
1424  Jackson Williams          =  +0.36      140  |   -0.09 1778 |   +0.45 1122 |  +10.81  627 |  Duquesne
1425  Youssouf Singare          =  +0.35      219  |   -1.53 2917 |   +1.88  168 |  -14.61 2802 |  Wagner
1426  Kai Simpson               =  +0.35      301  |   +0.30 1365 |   +0.05 1581 |   -5.87 2125 |  Northwestern St.
1427  Jaylen Fenner             =  +0.35      392  |   -0.69 2340 |   +1.04  608 |   +3.16 1297 |  Louisiana Tech
1428  Tristan Thompson          =  +0.35      319  |   -0.77 2402 |   +1.12  560 |   -2.12 1762 |  Coastal Carolina
1429  Victory Onuetu            =  +0.35      114  |   -1.29 2783 |   +1.64  256 |   +5.41 1088 |  Wisconsin
1430  Timotej Malovec           =  +0.35      233  |   +1.02  733 |   -0.67 2345 |   -2.06 1759 |  Kansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1431  Isaac Davis               =  +0.34      236  |   +0.30 1363 |   +0.04 1592 |   -0.16 1587 |  Utah Valley
1432  Tayshawn Comer            =  +0.34      267  |   -0.80 2427 |   +1.15  532 |   +2.59 1341 |  Washington
1433  Julian Bowie              =  +0.34      203  |   +1.05  705 |   -0.71 2381 |   +6.53  971 |  Boise St.
1434  Yaroslav Nikonov          =  +0.34      334  |   +0.70  970 |   -0.36 2006 |   -2.33 1788 |  Portland St.
1435  Keegan Harvey             =  +0.34      336  |   -0.85 2472 |   +1.19  505 |   -4.40 1986 |  Bryant
1436  Trevon Payton             =  +0.34      287  |   -1.00 2582 |   +1.34  427 |   -2.71 1821 |  Bradley
1437  Paul Jones III            =  +0.33      250  |   -0.20 1913 |   +0.54 1026 |   +5.05 1114 |  James Madison
1438  Dillon Tingler            =  +0.33      201  |   -0.68 2321 |   +1.00  638 |   -1.40 1687 |  Drexel
1439  Novak Manojlovic          =  +0.32      134  |   -0.54 2213 |   +0.86  737 |   -3.59 1909 |  Manhattan
1440  Tony Williams             =  +0.32      294  |   +0.16 1513 |   +0.16 1431 |   +2.05 1384 |  Fairfield


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1441  Krisnan-Cole Ioane        =  +0.32      225  |   -0.41 2107 |   +0.73  847 |  -11.58 2628 |  UIW
1442  Tahlan Pettway            =  +0.32      367  |   +1.10  665 |   -0.78 2437 |   +7.04  930 |  UNCW
1443  Tyler King                =  +0.32      166  |   -1.06 2629 |   +1.38  400 |   +1.22 1453 |  SIUE
1444  Elijah Saunders           =  +0.32      164  |   +0.91  812 |   -0.60 2269 |   +3.87 1233 |  Providence
1445  Jazz Gardner              =  +0.32      149  |   -0.70 2346 |   +1.02  622 |   +7.02  933 |  Saint Mary's (CA)
1446  Charles Johnston          =  +0.31      299  |   +1.07  688 |   -0.75 2418 |   +6.76  943 |  Furman
1447  Jovan Jester Jr.          =  +0.31      280  |   +0.40 1269 |   -0.08 1714 |   +2.81 1322 |  UC Irvine
1448  Sayon Keita               =  +0.31      255  |   +0.25 1419 |   +0.06 1557 |   +1.35 1442 |  North Carolina
1449  Matai Baptiste            =  +0.31      206  |   +1.19  615 |   -0.87 2523 |   +4.28 1188 |  Boston U.
1450  Josh Omojafo              =  +0.31      277  |   +1.09  674 |   -0.77 2433 |   +5.85 1042 |  South Fla.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1451  Salim London              =  +0.31      382  |   +0.64 1029 |   -0.32 1966 |   -0.33 1602 |  UAB
1452  Austin Williford          =  +0.31      248  |   -0.92 2522 |   +1.24  487 |   +9.37  747 |  Saint Joseph's
1453  Tolu Samuels              =  +0.31      100  |   +0.34 1317 |   -0.03 1672 |   +9.54  734 |  NIU
1454  Elhadji Diallo            =  +0.31      156  |   -1.43 2854 |   +1.74  208 |   -0.64 1626 |  UMass Lowell
1455  Dominykas Pleta           =  +0.31      192  |   -0.31 2019 |   +0.61  962 |  +12.34  515 |  Iowa St.
1456  Iliam Fevry               =  +0.31      217  |   +0.94  790 |   -0.64 2312 |   +0.98 1485 |  South Dakota
1457  Bryce Ruglass Dortch      =  +0.31      136  |   -0.13 1825 |   +0.44 1132 |   +9.23  764 |  Notre Dame
1458  Amir Taylor               =  +0.30      250  |   +0.20 1471 |   +0.11 1486 |   +3.67 1247 |  Kennesaw St.
1459  Isaiah Williams           =  +0.30      156  |   +0.09 1581 |   +0.22 1379 |   +6.52  973 |  Wright St.
1460  Bradey Henige             =  +0.30      289  |   +0.91  814 |   -0.61 2287 |   +0.06 1567 |  Fresno St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1461  Jamal Sumlin              =  +0.30      250  |   +0.62 1046 |   -0.32 1956 |   +0.55 1529 |  Kent St.
1462  Will McClendon            =  +0.30      271  |   +0.98  766 |   -0.68 2351 |   +4.49 1167 |  Pepperdine
1463  Terry McMorris            =  +0.30      224  |   -0.73 2366 |   +1.03  615 |   +1.79 1405 |  San Diego
1464  Jason Fontenet II         =  +0.30      299  |   +0.41 1260 |   -0.11 1753 |   +9.10  775 |  Rhode Island
1465  Marvin Christie III       =  +0.30      100  |   -0.20 1908 |   +0.49 1076 |   -0.91 1646 |  Jacksonville St.
1466  DeMarco Johnson           =  +0.29      106  |   +0.13 1544 |   +0.17 1427 |   +5.80 1046 |  Marshall
1467  Timoty van der Knaap      =  +0.29      194  |   -0.99 2574 |   +1.28  459 |   -2.54 1805 |  Bradley
1468  Antonio Dorn              =  +0.29      113  |   +0.23 1436 |   +0.05 1574 |   +9.06  777 |  Wake Forest
1469  Rytis Petraitis           =  +0.29      136  |   -0.03 1715 |   +0.32 1252 |   +6.35  989 |  New Mexico
1470  Troy Plumtree             =  +0.28      163  |   +2.03  222 |   -1.75 3040 |   -5.45 2078 |  Cal Poly


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1471  Caleb Steger              =  +0.28      102  |   +0.68  989 |   -0.40 2054 |  +10.28  667 |  Texas St.
1472  Chace Holley              =  +0.28      200  |   -0.49 2172 |   +0.77  810 |   +2.42 1355 |  San Diego
1473  Michael Walz              =  +0.28      232  |   +0.19 1480 |   +0.09 1520 |   +5.63 1064 |  Charlotte
1474  Matt Dann                 =  +0.28      138  |   -0.20 1909 |   +0.48 1089 |   -3.11 1864 |  Sam Houston
1475  Dennis Parker, Jr.        =  +0.28      124  |   +0.85  865 |   -0.57 2230 |   +7.86  860 |  Kansas
1476  Trap Johnson              =  +0.28      266  |   -0.38 2083 |   +0.65  928 |   +1.32 1444 |  VMI
1477  Rickey Ballard            =  +0.27      363  |   +0.19 1472 |   +0.08 1533 |   -2.33 1786 |  Queens (NC)
1478  Justin McBride            =  +0.27      110  |   +0.45 1209 |   -0.19 1821 |   +7.16  924 |  Kentucky
1479  Uriah Tenette             =  +0.26      340  |   +0.31 1352 |   -0.05 1686 |   +5.52 1076 |  New Mexico
1480  Cameron Hiatt             =  +0.26      253  |   +0.77  925 |   -0.51 2170 |   -1.13 1669 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1481  Kylan Howze               =  +0.26      233  |   -0.19 1896 |   +0.45 1119 |   +5.60 1066 |  Old Dominion
1482  Brendan Coyle             =  +0.26      429  |   +0.22 1451 |   +0.04 1586 |   +3.69 1245 |  Siena
1483  Marcus Adams Jr.          =  +0.26      142  |   -1.22 2741 |   +1.48  341 |   +1.71 1409 |  Hawaii
1484  Nathan Kirk               =  +0.26      214  |   +0.69  985 |   -0.43 2085 |   -0.38 1608 |  Iona
1485  Benicio Leons             =  +0.26      213  |   -0.12 1807 |   +0.37 1187 |   -6.56 2183 |  Stonehill
1486  Mekai Johnson             =  +0.26      127  |   -0.57 2238 |   +0.83  758 |   +7.19  922 |  Saint Joseph's
1487  Travis Perry              =  +0.26      149  |   +0.36 1299 |   -0.11 1747 |   +7.05  929 |  Dayton
1488  Josh Ahayere              =  +0.25      308  |   +0.57 1086 |   -0.32 1955 |   -2.19 1768 |  Colgate
1489  Isaiah Wilks              =  +0.25      156  |   -0.57 2240 |   +0.83  761 |   -5.84 2123 |  Louisiana
1490  Makhi Leach               =  +0.25      332  |   +1.49  440 |   -1.24 2788 |   +1.20 1460 |  Bowling Green


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1491  Dean Shepherd             =  +0.25      149  |   +0.01 1672 |   +0.24 1361 |   +0.83 1497 |  Delaware St.
1492  Eian Elmer                =  +0.25      221  |   -0.34 2047 |   +0.58  978 |   +4.52 1164 |  Wisconsin
1493  DANIEL.JAMES              =  +0.25      162  |   -0.87 2489 |   +1.12  563 |   -1.96 1740 |  Central Conn. St.
1494  Aidan Rice                =  +0.24      249  |   +0.46 1192 |   -0.22 1859 |   -1.82 1725 |  UC Riverside
1495  Elijah Garner             =  +0.24      200  |   +0.79  913 |   -0.54 2204 |   -9.36 2450 |  Idaho St.
1496  Terrance Arceneaux        =  +0.24      159  |   +0.09 1574 |   +0.15 1451 |  +14.90  375 |  George Washington
1497  Kaseem Watson             =  +0.23      330  |   +0.06 1623 |   +0.18 1419 |   +0.58 1526 |  East Carolina
1498  Eternity Eguagie          =  +0.23      242  |   +1.22  592 |   -0.99 2607 |   +3.56 1256 |  Rice
1499  Preston Turner            =  +0.23      139  |   -1.13 2692 |   +1.36  410 |   -1.49 1693 |  UTSA
1500  Oskar Stumer              =  +0.23      338  |   +0.67  998 |   -0.44 2106 |   -3.69 1921 |  Denver


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1501  Christian Alston          =  +0.22      185  |   +1.22  595 |   -0.99 2608 |   +0.75 1507 |  Tennessee St.
1502  Cameron Elwer             =  +0.22      256  |   +0.64 1028 |   -0.41 2067 |   +7.63  879 |  Furman
1503  Dontae Russo-Nance        =  +0.22      189  |   -0.66 2308 |   +0.88  713 |   +6.60  960 |  Pepperdine
1504  Alexander Leeth           =  +0.22      153  |   -0.29 2006 |   +0.52 1041 |   +1.18 1463 |  Rice
1505  Erich Harding             =  +0.22      181  |   -1.63 2964 |   +1.85  174 |   +2.69 1333 |  Marshall
1506  Ryan Hunt                 =  +0.22      135  |   +0.55 1108 |   -0.33 1975 |  +11.51  575 |  TCU
1507  Bryce Quinet              =  +0.22      366  |   +0.75  934 |   -0.53 2185 |   +0.48 1541 |  Evansville
1508  Hamad Mousa               =  +0.22      287  |   +0.89  826 |   -0.67 2349 |   -8.02 2329 |  Cal Poly
1509  Bryson Wheatfall          =  +0.22      113  |   -0.63 2283 |   +0.85  746 |   -4.95 2036 |  A&M-Corpus Christi
1510  Sean Cusano               =  +0.22      150  |   +0.93  799 |   -0.71 2382 |   +3.58 1253 |  Chattanooga


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1511  Tylis Jordan              =  +0.22      391  |   +1.49  437 |   -1.27 2815 |   +4.26 1190 |  Georgia Tech
1512  Jasai Miles               =  +0.22      377  |   -0.23 1938 |   +0.45 1120 |   +0.52 1533 |  LMU (CA)
1513  Pace Prosser              =  +0.21      537  |   +1.23  586 |   -1.02 2625 |   +3.48 1267 |  Siena
1514  Sebastian Mack            =  +0.21      302  |   +0.45 1213 |   -0.24 1875 |   -0.29 1597 |  UNLV
1515  Jelani Hamilton           =  +0.21      298  |   +1.18  617 |   -0.97 2591 |   -2.29 1782 |  Fla. Atlantic
1516  Riley Massey              =  +0.21      386  |   +0.84  871 |   -0.63 2303 |   -4.71 2011 |  North Dakota St.
1517  Tiernan Stynes            =  +0.21      276  |   +1.39  491 |   -1.18 2746 |   +2.66 1334 |  Cal St. Fullerton
1518  Chudi Dioramma            =  +0.21      182  |   +0.10 1564 |   +0.10 1494 |   +3.74 1241 |  CSU Bakersfield
1519  Julius Halaifonua         =  +0.21      280  |   +0.65 1011 |   -0.45 2110 |  +11.14  603 |  Oklahoma St.
1520  Tucker Anderson           =  +0.20      195  |   +0.31 1355 |   -0.10 1743 |   -3.25 1871 |  Central Ark.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1521  Brady MacAdams            =  +0.20      108  |   -0.51 2195 |   +0.72  860 |   -1.54 1697 |  Marist
1522  Kyrone Alexander          =  +0.20      403  |   +0.00 1678 |   +0.20 1393 |   +3.72 1243 |  Boston U.
1523  Dusan Makitan             =  +0.20      332  |   +1.03  720 |   -0.84 2493 |   +3.96 1219 |  Ohio
1524  Josh Ward                 =  +0.20      343  |   +0.55 1110 |   -0.35 1992 |   +1.48 1431 |  Cal St. Fullerton
1525  David Torresani           =  +0.20      111  |   -1.35 2817 |   +1.55  306 |   +9.36  748 |  San Diego St.
1526  Jackson Hicke             =  +0.19      369  |   -0.16 1851 |   +0.35 1218 |   +0.01 1569 |  Princeton
1527  Jaxon Prunty              =  +0.19      159  |   -0.04 1717 |   +0.23 1366 |   -6.46 2173 |  Western Caro.
1528  Mason Jones               =  +0.19      283  |   -1.54 2923 |   +1.74  211 |   -5.97 2130 |  Ball St.
1529  Julian Greer              =  +0.19      113  |   -0.05 1733 |   +0.25 1351 |  -19.34 3001 |  Southern U.
1530  K.J. Windham              =  +0.19      292  |   +0.14 1533 |   +0.05 1579 |   +6.00 1023 |  James Madison


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1531  Gavin Ripp                =  +0.19      336  |   +0.05 1626 |   +0.13 1462 |   +3.76 1239 |  Pacific
1532  Jhett Carter              =  +0.19      222  |   +0.63 1036 |   -0.44 2105 |   -1.86 1728 |  Wofford
1533  Ponce James               =  +0.19      257  |   -1.40 2843 |   +1.59  286 |   +1.88 1399 |  N.C. A&T
1534  Marvin McGhee IV          =  +0.18      177  |   +0.97  774 |   -0.78 2444 |  +10.07  683 |  UC Santa Barbara
1535  BB.WASHINGTON             =  +0.18      170  |   +0.32 1344 |   -0.14 1777 |   +3.66 1248 |  FGCU
1536  Antoine Hurns             =  +0.18      168  |   -0.14 1837 |   +0.32 1247 |   +2.15 1371 |  N.C. A&T
1537  Evan Ashe                 =  +0.18      174  |   -0.07 1755 |   +0.25 1345 |   -1.15 1671 |  Binghamton
1538  BRAXTON.STACKER           =  +0.18      113  |   +0.09 1570 |   +0.08 1530 |   -9.16 2428 |  UNC Greensboro
1539  Josiah Sanders            =  +0.18      328  |   +0.77  927 |   -0.59 2259 |   +3.88 1232 |  Colorado
1540  Elijah Parker             =  +0.17      167  |   +0.09 1580 |   +0.08 1525 |   -3.81 1934 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1541  Eric Parnell              =  +0.17      123  |   +0.65 1013 |   -0.48 2141 |   +3.38 1279 |  Georgia St.
1542  Alonzo Dodd               =  +0.17      279  |   +0.96  779 |   -0.79 2446 |   -7.64 2293 |  East Texas A&M
1543  Reid Ducharme             =  +0.17      396  |   +1.20  602 |   -1.04 2641 |   +3.42 1275 |  Siena
1544  Frank Oguche              =  +0.17      216  |   +0.58 1081 |   -0.41 2066 |   +4.61 1151 |  Charlotte
1545  Issac Williamson          =  +0.16      204  |   -1.14 2697 |   +1.30  448 |   -1.18 1673 |  UNLV
1546  Daniel Ogunyemi           =  +0.16      267  |   +0.38 1287 |   -0.22 1857 |   -5.16 2054 |  Yale
1547  Chike Ndefo               =  +0.16      123  |   -2.18 3132 |   +2.34   76 |   +5.54 1073 |  Towson
1548  Jaden Alexander           =  +0.16      330  |   +0.45 1205 |   -0.30 1932 |   +2.64 1336 |  CSU Bakersfield
1549  Louis OKeefe              =  +0.15      145  |   -0.82 2444 |   +0.97  662 |   +0.80 1500 |  Princeton
1550  Matt Mayock               =  +0.15      308  |   +0.98  758 |   -0.83 2484 |   -0.14 1585 |  American


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1551  Roberts Blums             =  +0.15      157  |   +0.48 1175 |   -0.32 1964 |   +1.62 1422 |  Penn St.
1552  Beckett Currie            =  +0.15      337  |   +0.36 1308 |   -0.20 1845 |   -3.40 1885 |  Lafayette
1553  Brock McClure             =  +0.15      109  |   +0.87  846 |   -0.72 2388 |   +5.98 1026 |  Southern Ill.
1554  Tanner Hayhurst           =  +0.15      251  |   -0.92 2521 |   +1.07  597 |   +4.14 1202 |  Western Mich.
1555  Bryson Wilson             =  +0.15      133  |   -0.39 2089 |   +0.53 1032 |   -4.81 2019 |  Saint Peter's
1556  Kaden Tate                =  +0.14      173  |   -1.60 2944 |   +1.74  209 |   -6.21 2148 |  North Dakota St.
1557  Sammie Yeanay             =  +0.14      251  |   -0.19 1900 |   +0.33 1239 |   +9.45  741 |  California
1558  Darius Bivins             =  +0.14      331  |   +0.56 1099 |   -0.42 2079 |   +5.21 1101 |  Saint Mary's (CA)
1559  Jayden Ndjigue            =  +0.14      132  |   -0.74 2377 |   +0.88  718 |   -1.25 1678 |  Massachusetts
1560  Cal Liston                =  +0.14      107  |   +0.22 1445 |   -0.08 1712 |   +1.67 1416 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1561  Tre Powell                =  +0.14      142  |   +0.98  765 |   -0.84 2494 |  -13.87 2763 |  Alabama St.
1562  Madison Durr              =  +0.14      314  |   -0.54 2215 |   +0.67  903 |   -9.81 2482 |  Monmouth
1563  Lazar Djokovic            =  +0.14      323  |   -0.27 1986 |   +0.41 1156 |   +7.13  926 |  VCU
1564  Obinna Ekezie Jr.         =  +0.13      180  |   -0.16 1865 |   +0.29 1284 |   +4.77 1134 |  Louisville
1565  Justin Bolis              =  +0.13      268  |   +0.09 1578 |   +0.04 1599 |   -7.73 2302 |  Omaha
1566  Isaiah Brown              =  +0.13      171  |   -0.35 2054 |   +0.48 1094 |   +0.01 1570 |  Howard
1567  Isaiah Watts              =  +0.12      259  |   -0.10 1786 |   +0.22 1374 |   -3.65 1918 |  UTSA
1568  Jacoby Hill               =  +0.12      279  |   -0.40 2104 |   +0.53 1035 |   +4.59 1155 |  Kennesaw St.
1569  Kaleb Popotte             =  +0.12      106  |   -0.71 2355 |   +0.83  754 |  -10.65 2547 |  Chicago St.
1570  Douglas Langford          =  +0.12      221  |   +0.18 1492 |   -0.06 1701 |   +5.72 1057 |  Columbia


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1571  Colton Watson             =  +0.12      108  |   -0.53 2207 |   +0.64  944 |   -2.59 1811 |  Lehigh
1572  Ruey Ruey                 =  +0.12      300  |   +0.47 1187 |   -0.35 1990 |   -1.94 1737 |  Niagara
1573  Tyler Lundblade           =  +0.11      226  |   -0.60 2256 |   +0.71  869 |   +8.15  831 |  Tennessee
1574  Grant Best                =  +0.11      346  |   -0.33 2042 |   +0.44 1129 |   +0.78 1503 |  Air Force
1575  Zion Ibekwe               =  +0.11      104  |   +0.52 1133 |   -0.41 2063 |   -2.72 1823 |  Hampton
1576  Kayden Allen              =  +0.11      153  |   +0.50 1151 |   -0.40 2049 |   +1.95 1393 |  Georgia Tech
1577  Baboucarr Njie            =  +0.11      166  |   +0.11 1560 |   -0.00 1644 |   +1.11 1467 |  Temple
1578  CJ Beaumont               =  +0.10       97  |   -0.20 1912 |   +0.30 1276 |   +6.18 1006 |  Kennesaw St.
1579  Jarne Elouna Eyenga       =  +0.10      146  |   +1.35  516 |   -1.25 2799 |   -0.31 1600 |  Rice
1580  Taj Glover                =  +0.10      124  |   +0.02 1661 |   +0.08 1535 |   -4.18 1966 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1581  Izaiah Pasha              =  +0.10      241  |   -0.17 1872 |   +0.26 1325 |   +6.14 1009 |  Duquesne
1582  Bol Dengdit               =  +0.10      261  |   -0.26 1975 |   +0.36 1204 |   +3.20 1294 |  Hawaii
1583  Vice Zanki                =  +0.10      105  |   +0.17 1504 |   -0.07 1705 |   -2.72 1824 |  La Salle
1584  Bradley Floyd             =  +0.10      235  |   -1.03 2601 |   +1.12  557 |   -5.14 2053 |  Austin Peay
1585  Nate Malosa               =  +0.09      250  |   -1.24 2757 |   +1.33  432 |  -11.44 2617 |  Milwaukee
1586  RJ.YOUNG                  =  +0.09      121  |   -0.70 2341 |   +0.78  797 |   -3.63 1916 |  Central Ark.
1587  Eren Banks                =  +0.09      179  |   +0.34 1325 |   -0.25 1892 |   +0.00 1573 |  App State
1588  Aliou Maiga               =  +0.09      122  |   +0.27 1403 |   -0.18 1816 |   +7.49  891 |  Arkansas St.
1589  Lucas Toukam              =  +0.09      277  |   +0.26 1409 |   -0.17 1807 |   -8.89 2408 |  Northern Ariz.
1590  Jack Payne                =  +0.08      313  |   -0.11 1801 |   +0.20 1394 |   -6.31 2160 |  Long Beach St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1591  Victor Yimga Moukouri     =  +0.08      145  |   +0.47 1177 |   -0.39 2039 |   -3.20 1868 |  Abilene Christian
1592  James Brown               =  +0.08      337  |   -0.23 1935 |   +0.31 1261 |   +0.13 1561 |  Howard
1593  Sean Jones                =  +0.08      408  |   +0.27 1399 |   -0.20 1838 |   -1.56 1701 |  Toledo
1594  Anthony Smith lll         =  +0.07      334  |   +2.59  101 |   -2.52 3180 |   -7.23 2250 |  Winthrop
1595  Noah Cleveland            =  +0.07      222  |   -0.76 2396 |   +0.83  757 |   +0.09 1564 |  Illinois St.
1596  Connor Teasley            =  +0.07      108  |   -0.16 1854 |   +0.23 1371 |  -12.52 2684 |  Bethune-Cookman
1597  James O'Donnell           =  +0.07      201  |   -0.44 2128 |   +0.50 1061 |   -2.98 1844 |  Portland
1598  Jackson Holcombe          =  +0.06      337  |   -0.66 2313 |   +0.73  844 |   +1.44 1434 |  Utah
1599  Owen Mackay               =  +0.06      357  |   -0.06 1738 |   +0.12 1474 |   -6.60 2190 |  Utah Tech
1600  Melian Martinez           =  +0.06      137  |   -0.27 1977 |   +0.33 1241 |  -11.39 2614 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1601  Desmond Kent Jr.          =  +0.06      185  |   +0.29 1383 |   -0.22 1866 |   -5.50 2084 |  A&M-Corpus Christi
1602  Lenny Anigbata            =  +0.06      291  |   +0.04 1638 |   +0.02 1616 |   +2.60 1339 |  Chattanooga
1603  Turk Brown                =  +0.06      277  |   +1.17  623 |   -1.11 2692 |   +1.00 1480 |  FGCU
1604  Abijah Franklin           =  +0.06      273  |   +0.74  939 |   -0.68 2354 |   +6.56  965 |  Furman
1605  Edward Onyia              =  +0.06      191  |   -0.61 2272 |   +0.67  908 |   -4.35 1977 |  Marist
1606  Mikah Ballew              =  +0.06      271  |   +0.33 1336 |   -0.27 1909 |   -1.54 1698 |  CSUN
1607  William Whorton           =  +0.06      121  |   +0.44 1219 |   -0.39 2034 |   +0.67 1514 |  Memphis
1608  Peteris Pinnis            =  +0.05      146  |   +0.52 1137 |   -0.46 2125 |  +12.77  492 |  Oregon St.
1609  Adrame Diongue            =  +0.05      143  |   -1.07 2639 |   +1.12  554 |   -5.35 2071 |  New Mexico St.
1610  Josiah Parker             =  +0.05      260  |   +0.92  808 |   -0.86 2515 |   +6.97  934 |  Georgetown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1611  Blake Nettles             =  +0.05      164  |   +0.08 1596 |   -0.03 1668 |  -14.62 2804 |  Jackson St.
1612  Ethan Croley              =  +0.05      266  |   +1.06  692 |   -1.02 2629 |   -3.60 1911 |  Jacksonville St.
1613  KC Ugwuakazi              =  +0.04      248  |   -1.13 2688 |   +1.17  515 |   -8.87 2406 |  Robert Morris
1614  Dalton Scantlebury        =  +0.04      145  |   -0.06 1737 |   +0.10 1498 |   +2.17 1370 |  Penn
1615  Anthony Isaac Jr.         =  +0.04      237  |   -0.09 1782 |   +0.13 1463 |   -4.22 1971 |  Purdue Fort Wayne
1616  Colt Langdon              =  +0.04      149  |   +0.27 1397 |   -0.24 1876 |   +3.24 1290 |  Marshall
1617  Nes Emeneke               =  +0.04      173  |   -0.27 1980 |   +0.31 1272 |   +1.98 1390 |  UC Irvine
1618  Josh Lowe                 =  +0.04      235  |   +0.29 1382 |   -0.25 1896 |   -5.68 2108 |  Eastern Ky.
1619  Justus McNair             =  +0.04      218  |   +0.33 1339 |   -0.29 1927 |   +2.08 1382 |  Valparaiso
1620  Taye Moore                =  +0.03      205  |   -0.71 2347 |   +0.74  839 |   -7.62 2289 |  Western Ill.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1621  Gioacchino Panzini        =  +0.03      119  |   -0.45 2137 |   +0.48 1087 |   +3.04 1307 |  Cornell
1622  Chuck Love III            =  +0.03      185  |   -0.02 1705 |   +0.05 1580 |   -6.87 2212 |  Austin Peay
1623  Ryan Zan                  =  +0.02      363  |   -0.29 2005 |   +0.32 1257 |   -2.43 1792 |  New Hampshire
1624  Dragos Lungu              =  +0.02      351  |   +0.21 1452 |   -0.19 1830 |   -0.24 1594 |  Fresno St.
1625  Zsombor Maronka           =  +0.02      119  |   +1.03  723 |   -1.01 2614 |  +11.01  612 |  St. John's (NY)
1626  Youssouf Traore           =  +0.02      184  |   +1.22  596 |   -1.19 2763 |   +6.09 1013 |  UTEP
1627  Wyatt DeGraaf             =  +0.02      107  |   +0.11 1562 |   -0.09 1725 |   -0.44 1613 |  Brown
1628  Felipe Patino             =  +0.02      223  |   -0.72 2358 |   +0.74  840 |   -7.67 2298 |  Stonehill
1629  Tomas Valentiny           =  +0.02      136  |   -0.54 2214 |   +0.55 1006 |   +7.37  899 |  Stony Brook
1630  RJ Nance                  =  +0.02      267  |   -0.84 2457 |   +0.85  742 |   -3.90 1940 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1631  Kevin Paul Jr.            =  +0.02      177  |   +0.65 1018 |   -0.63 2306 |   -5.05 2045 |  Alabama A&M
1632  Michelangelo Oberti       =  +0.01      286  |   +1.34  525 |   -1.33 2852 |   +2.98 1310 |  Boston U.
1633  LJ Hackman                =  +0.01      236  |   +1.02  725 |   -1.01 2616 |   +0.46 1542 |  Western Ky.
1634  Michael Madueme           =  +0.01      174  |   -1.49 2893 |   +1.50  333 |   +4.18 1201 |  Columbia
1635  Felipe Minzer             =  +0.01      283  |   -1.09 2653 |   +1.10  578 |   -7.23 2249 |  Austin Peay
1636  Evan Boisdur              =  +0.01      259  |   +0.11 1553 |   -0.10 1742 |   -3.07 1859 |  Abilene Christian
1637  Ernest Shelton            =  +0.01      250  |   +0.70  968 |   -0.70 2366 |  +10.95  617 |  Boston College
1638  Liam McChesney            =  +0.01      242  |   +0.70  973 |   -0.69 2360 |   -3.47 1893 |  Manhattan
1639  Courtland Muldrew         =  +0.01      114  |   -0.27 1988 |   +0.28 1306 |  +10.10  680 |  Georgia Tech
1640  Alon Michaeli             =  +0.01      145  |   -0.53 2210 |   +0.53 1029 |   +5.70 1058 |  Saint Louis


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1641  BJ Omot                   =  +0.00      176  |   -0.30 2008 |   +0.30 1278 |   -3.43 1891 |  CSUN
1642  Ne'quan Brown             =  +0.00      230  |   +0.95  782 |   -0.95 2576 |   -2.90 1838 |  Green Bay
1643  Dallas Thomas             =  -0.00      250  |   -0.77 2403 |   +0.77  812 |   +0.53 1531 |  Clemson
1644  Leo Ricketts              =  -0.01      273  |   -0.53 2206 |   +0.52 1039 |   -8.34 2356 |  Loyola Maryland
1645  Evan Mahaffey             =  -0.02      271  |   -0.51 2193 |   +0.50 1072 |   +6.51  975 |  Akron
1646  Bowyn Beatty              =  -0.02      119  |   +0.42 1247 |   -0.43 2093 |   -3.74 1929 |  La Salle
1647  Jeremy Lorenz             =  -0.02      358  |   +0.84  867 |   -0.86 2504 |   +3.48 1265 |  St. Thomas (MN)
1648  Alex Atkinson             =  -0.02      158  |   -1.73 3010 |   +1.71  222 |   +3.53 1260 |  Towson
1649  Keshawn Fisher            =  -0.02      388  |   +1.97  248 |   -1.99 3112 |   -8.75 2394 |  Winthrop
1650  Derek Goodman             =  -0.02      333  |   +0.69  981 |   -0.71 2378 |   -7.82 2313 |  Mercer


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1651  Shaun Wysocki             =  -0.02      422  |   +0.81  886 |   -0.83 2486 |   -4.15 1963 |  Denver
1652  Jaylen Jones              =  -0.02      206  |   +1.10  661 |   -1.12 2702 |   -9.94 2491 |  Bethune-Cookman
1653  Filip Borovicanin         =  -0.02      348  |   -0.06 1736 |   +0.04 1595 |   +6.54  969 |  Xavier
1654  Chance Trujillo           =  -0.02      309  |   -1.10 2664 |   +1.07  592 |   +2.46 1351 |  Hawaii
1655  Jake West                 =  -0.02      372  |   +0.70  975 |   -0.72 2389 |   -3.66 1919 |  Northwestern
1656  Hamoudy Mashhour          =  -0.03      172  |   +0.52 1136 |   -0.54 2200 |  -13.99 2769 |  Oakland
1657  Cooper Noard              =  -0.03      330  |   +1.05  707 |   -1.08 2668 |   -1.90 1733 |  Samford
1658  Alier Maluk               =  -0.03      227  |   +1.12  654 |   -1.15 2727 |   +4.41 1173 |  McNeese
1659  Jean Lafleur              =  -0.03      110  |   -0.38 2077 |   +0.34 1227 |  -17.82 2948 |  ULM
1660  Oliver Kullamäe           =  -0.03      184  |   +0.34 1321 |   -0.37 2014 |   +4.09 1208 |  San Jose St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1661  Jaren Curtis              =  -0.03      123  |   +0.54 1123 |   -0.57 2233 |  -13.26 2729 |  Wagner
1662  Deng Garang               =  -0.04      121  |   +0.67  999 |   -0.70 2375 |   +0.75 1508 |  Illinois St.
1663  Tyrin Jones               =  -0.04      357  |   +0.93  803 |   -0.97 2587 |   -1.22 1676 |  UNLV
1664  DJ Sandi                  =  -0.04      134  |   -0.74 2380 |   +0.70  877 |   -1.49 1692 |  American
1665  Jacob McFarland           =  -0.04      113  |   -0.12 1816 |   +0.08 1527 |   +2.15 1372 |  Pacific
1666  Ayuba Bryant Jr.          =  -0.04      292  |   -0.31 2020 |   +0.27 1322 |   -2.43 1793 |  North Florida
1667  Diego Garavaglia          =  -0.04      108  |   +0.88  834 |   -0.92 2558 |   +9.98  691 |  Rutgers
1668  Jotham Nweke              =  -0.04      138  |   +0.05 1635 |   -0.09 1720 |   +4.24 1194 |  Old Dominion
1669  Kyle Waltz                =  -0.04      206  |   +0.35 1312 |   -0.40 2046 |   +3.40 1277 |  Miami (OH)
1670  Ose Okojie                =  -0.04      153  |   -0.87 2492 |   +0.83  755 |   -0.03 1576 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1671  Takai Simpkins            =  -0.04      343  |   +1.74  325 |   -1.79 3052 |   -7.07 2230 |  Lipscomb
1672  Wei Lin                   =  -0.05      198  |   -0.26 1971 |   +0.21 1382 |   +5.07 1113 |  Oregon
1673  Brycen Blaine             =  -0.05      390  |   -0.78 2408 |   +0.72  849 |   -0.41 1612 |  East Carolina
1674  JoJo Wallace              =  -0.05      218  |   +0.25 1424 |   -0.30 1935 |   -2.66 1815 |  Sacred Heart
1675  Max Majerle               =  -0.05      144  |   +1.27  565 |   -1.33 2849 |   -9.78 2480 |  Northern Ariz.
1676  Jordan Ellerbee           =  -0.06      225  |   -0.48 2166 |   +0.42 1147 |   +5.57 1070 |  Butler
1677  Landon Williams           =  -0.06      243  |   +0.52 1132 |   -0.58 2250 |   -1.75 1722 |  Dartmouth
1678  Jayden Harrington         =  -0.06      155  |   -1.04 2614 |   +0.98  651 |   -2.84 1835 |  Colgate
1679  Cole Crissman             =  -0.06      105  |   -0.64 2293 |   +0.59  977 |   -3.02 1853 |  Ga. Southern
1680  Frederik Jellum           =  -0.06      104  |   +0.78  915 |   -0.84 2496 |   +4.67 1142 |  Duquesne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1681  Tan Yildizoglu            =  -0.06      303  |   -0.59 2253 |   +0.53 1030 |   +3.30 1288 |  Siena
1682  Curtis Williams Jr.       =  -0.06      279  |   -0.37 2070 |   +0.31 1271 |   +8.88  787 |  High Point
1683  Camden Heide              =  -0.06      292  |   +0.52 1128 |   -0.59 2254 |   +6.06 1015 |  South Carolina
1684  Jaidyn Coon               =  -0.06      117  |   -0.14 1838 |   +0.08 1531 |  +11.25  594 |  Iowa
1685  Peyton White              =  -0.07      247  |   +0.24 1434 |   -0.30 1939 |   +6.49  978 |  Nevada
1686  Parker Seithel            =  -0.07      147  |   -0.09 1775 |   +0.02 1612 |   -5.98 2133 |  Lindenwood
1687  Linus Holmstrom           =  -0.07      281  |   +0.11 1559 |   -0.18 1812 |   -4.96 2037 |  Youngstown St.
1688  MJ Williams               =  -0.08      359  |   +1.28  561 |   -1.36 2869 |   -0.31 1599 |  Longwood
1689  Connor Sevilla            =  -0.08      232  |   -0.07 1751 |   -0.01 1648 |   +7.97  849 |  UC Davis
1690  Jake Holmes               =  -0.08      178  |   +0.57 1085 |   -0.66 2335 |   -6.02 2137 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1691  LaDricus Pittman          =  -0.09      338  |   +0.44 1226 |   -0.53 2183 |   -2.36 1789 |  Drexel
1692  Anthony Ruffolo           =  -0.09      384  |   +0.25 1423 |   -0.33 1978 |   -1.01 1659 |  Charleston So.
1693  Kota Suttle Jr.           =  -0.09      125  |   -0.18 1881 |   +0.09 1519 |   -2.19 1769 |  UNLV
1694  Arturo Dean               =  -0.09      336  |   +0.09 1573 |   -0.18 1819 |   +1.10 1469 |  UCF
1695  David Thomas              =  -0.09      414  |   +0.76  928 |   -0.85 2501 |   +0.18 1556 |  Georgia St.
1696  Declan Wucherpfennig      =  -0.09      288  |   -1.44 2862 |   +1.35  417 |   +3.44 1272 |  Fairfield
1697  Howie Keene               =  -0.09      214  |   -0.26 1976 |   +0.17 1421 |   -2.08 1761 |  Montana St.
1698  RJ Greer                  =  -0.09      153  |   +0.75  935 |   -0.84 2495 |   -3.50 1898 |  UNC Greensboro
1699  Justin Houser             =  -0.09      205  |   -0.32 2036 |   +0.23 1367 |   -0.95 1650 |  FGCU
1700  Tristan Hankins           =  -0.10      365  |   +0.50 1153 |   -0.60 2273 |   -3.87 1937 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1701  Malik Abdullahi           =  -0.10      216  |   -0.37 2074 |   +0.27 1316 |   -0.61 1622 |  Princeton
1702  Perry Smith Jr.           =  -0.10       98  |   -0.15 1847 |   +0.05 1576 |   -2.89 1837 |  Delaware St.
1703  CJ Geathers               =  -0.10      186  |   +1.82  300 |   -1.92 3097 |   +6.03 1019 |  Arkansas St.
1704  Jefferson McLamb          =  -0.10      218  |   -0.01 1695 |   -0.09 1721 |   -3.70 1924 |  Charleston So.
1705  Quentin Duncan            =  -0.11      169  |   -0.48 2165 |   +0.37 1193 |   -8.52 2373 |  NJIT
1706  Maximo Adams              =  -0.11      298  |   -1.46 2872 |   +1.35  416 |   +1.22 1455 |  North Carolina
1707  KiJan Robinson            =  -0.11      158  |   -0.44 2125 |   +0.33 1243 |   -0.08 1581 |  Binghamton
1708  Cam Thrower               =  -0.11      166  |   +0.04 1645 |   -0.15 1787 |   -4.43 1989 |  Elon
1709  Colin Hardrick            =  -0.11      210  |   +0.75  931 |   -0.86 2512 |   +2.10 1379 |  NIU
1710  Malik Ferguson            =  -0.11      220  |   -0.58 2249 |   +0.47 1104 |  -18.14 2960 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1711  Rashund Washington Jr     =  -0.11      310  |   -0.13 1820 |   +0.02 1619 |   +4.38 1177 |  UIC
1712  Mike Price                =  -0.11      317  |   +0.37 1295 |   -0.48 2142 |  -11.12 2587 |  Chicago St.
1713  Andy Sigiscar             =  -0.12      201  |   -0.86 2479 |   +0.74  835 |   -0.20 1593 |  LMU (CA)
1714  Zati Loubaki              =  -0.12      124  |   -0.72 2361 |   +0.60  967 |   +2.25 1366 |  Utah
1715  Christian Nitu            =  -0.12      185  |   -0.12 1814 |   +0.00 1638 |   +3.65 1250 |  McNeese
1716  Mert Kocagozoglu          =  -0.12      127  |   +0.73  944 |   -0.85 2503 |   -7.78 2306 |  Bucknell
1717  Trey Campbell             =  -0.12      412  |   +0.02 1665 |   -0.14 1780 |   +1.05 1475 |  Utah
1718  Xavier McKinney           =  -0.12      155  |   +1.04  715 |   -1.16 2737 |   -6.25 2155 |  Cleveland St.
1719  Mantas Kocanas            =  -0.13      103  |   +0.05 1632 |   -0.17 1808 |   +5.00 1115 |  California
1720  Ryan Kalambay             =  -0.13      159  |   -1.38 2835 |   +1.26  473 |   +4.98 1117 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1721  Caleb McAbee              =  -0.13      115  |   -0.30 2014 |   +0.17 1422 |   -4.92 2032 |  Campbell
1722  Dezdrick Lindsay          =  -0.13      162  |   +0.27 1398 |   -0.40 2059 |   -3.79 1932 |  Kansas St.
1723  Makuei Riek               =  -0.13      289  |   -0.64 2289 |   +0.51 1056 |   +0.88 1494 |  Evansville
1724  Kenyon DeMuynck           =  -0.13      264  |   +0.30 1367 |   -0.43 2094 |  -10.29 2520 |  Idaho St.
1725  Larry Johnson             =  -0.13      296  |   +1.23  589 |   -1.36 2868 |   +3.93 1225 |  McNeese
1726  Jeremiah Jenkins          =  -0.13      342  |   -0.18 1887 |   +0.05 1577 |   -1.68 1714 |  Brown
1727  Carl Daughtery Jr.        =  -0.13      230  |   -0.08 1767 |   -0.05 1689 |   +0.08 1566 |  Kansas City
1728  Chase Cormier             =  -0.13      241  |   -0.33 2038 |   +0.19 1399 |   -7.96 2325 |  The Citadel
1729  KK Robinson               =  -0.14      132  |   -0.25 1954 |   +0.11 1489 |   -7.29 2257 |  New Mexico St.
1730  Chris Mubiru              =  -0.14      283  |   +1.19  613 |   -1.33 2850 |   +5.45 1087 |  Houston Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1731  Mitchell Taylor           =  -0.14      233  |   -1.01 2584 |   +0.87  728 |   -4.80 2017 |  South Carolina St.
1732  Jase Butler               =  -0.14      444  |   +1.56  402 |   -1.71 3026 |   +0.98 1484 |  Colorado St.
1733  Gasper Skorjanc           =  -0.14      247  |   -1.62 2957 |   +1.48  344 |   -8.88 2407 |  East Texas A&M
1734  Cade Kelderman            =  -0.14      420  |   +0.45 1206 |   -0.60 2271 |   -1.68 1713 |  South Dakota
1735  Sash Gavalyugov           =  -0.14      229  |   +0.47 1188 |   -0.61 2289 |   +4.28 1189 |  Santa Clara
1736  Elijah Hulsewe            =  -0.14      101  |   +0.40 1266 |   -0.55 2209 |   +3.30 1287 |  UCF
1737  Kade Sebastian            =  -0.15      146  |   +0.34 1320 |   -0.49 2149 |   -3.01 1851 |  American
1738  Joshua Osayanrhion        =  -0.15      166  |   -0.12 1815 |   -0.02 1663 |   -4.49 1994 |  Queens (NC)
1739  Elijah Brooks             =  -0.15      211  |   -0.25 1955 |   +0.10 1506 |   -1.04 1663 |  FGCU
1740  Jovani Ruff               =  -0.15      155  |   -1.69 2993 |   +1.54  315 |   +4.86 1127 |  California


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1741  Ty'Reek Coleman           =  -0.15      170  |   +0.08 1601 |   -0.23 1872 |  +10.36  661 |  Iowa
1742  Kaden Cooper              =  -0.15      212  |   -0.27 1978 |   +0.11 1483 |   +0.74 1509 |  East Carolina
1743  Cameron Jackson           =  -0.16      198  |   +0.45 1217 |   -0.60 2277 |   -5.67 2105 |  Radford
1744  Luke Susko                =  -0.16      205  |   -0.24 1949 |   +0.08 1526 |   +4.37 1179 |  Southern Ill.
1745  Ethan Taylor              =  -0.16      144  |   +0.61 1055 |   -0.77 2430 |   +7.21  920 |  Michigan St.
1746  Jalen Lyn                 =  -0.16      256  |   +1.00  740 |   -1.16 2736 |   -4.30 1976 |  Little Rock
1747  Phat Phat Brooks          =  -0.16      321  |   +0.55 1113 |   -0.70 2374 |   -7.04 2228 |  Central Mich.
1748  Amire Robinson            =  -0.16      105  |   -0.09 1783 |   -0.07 1703 |   -7.19 2243 |  Oral Roberts
1749  Justin Johnson            =  -0.16      293  |   -1.02 2597 |   +0.86  736 |  -10.53 2534 |  LIU
1750  Samuel Mbingazo           =  -0.17      132  |   -0.08 1760 |   -0.09 1726 |  -12.77 2698 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1751  Isaiah Howard             =  -0.17      349  |   -0.10 1792 |   -0.06 1702 |   -5.51 2085 |  Grambling
1752  Jaden Johnson             =  -0.17      257  |   +1.34  527 |   -1.50 2942 |   -2.56 1807 |  La Salle
1753  Sam Walters               =  -0.17      222  |   +0.46 1195 |   -0.63 2311 |   -4.97 2039 |  Troy
1754  Amari McCottry            =  -0.17      337  |   -0.86 2482 |   +0.69  892 |   +6.88  938 |  Saint Louis
1755  Keyshawn Mitchell         =  -0.17      336  |   -0.14 1835 |   -0.03 1665 |   -2.51 1799 |  Iona
1756  Carlos Varela             =  -0.18      247  |   -1.17 2713 |   +0.99  646 |   -7.13 2237 |  UMBC
1757  Victor Payne              =  -0.18      181  |   +0.41 1254 |   -0.59 2257 |   -4.90 2030 |  Central Conn. St.
1758  Justin Moore              =  -0.18      321  |   -0.31 2023 |   +0.13 1464 |   -6.77 2206 |  Hofstra
1759  Jameel Morris             =  -0.18      225  |   -0.46 2146 |   +0.28 1313 |  -12.43 2677 |  Bethune-Cookman
1760  Erwann Bussing            =  -0.18      157  |   -0.53 2211 |   +0.35 1217 |   -5.35 2070 |  UAlbany


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1761  Ty Robinson               =  -0.18      280  |   +0.47 1181 |   -0.66 2333 |   -4.87 2027 |  Central Ark.
1762  Sentinel Moore            =  -0.18      234  |   -0.50 2183 |   +0.32 1259 |   -3.76 1931 |  Campbell
1763  Daemon Ely                =  -0.18      142  |   -0.29 1998 |   +0.10 1500 |   -4.50 1995 |  North Dakota
1764  Brandon Ivery             =  -0.18      113  |   -0.65 2303 |   +0.47 1105 |   -1.71 1719 |  N.C. A&T
1765  Caden Bell                =  -0.19      237  |   +0.20 1468 |   -0.39 2030 |   -5.18 2058 |  UTRGV
1766  EJ Walker                 =  -0.19      210  |   +0.62 1048 |   -0.81 2467 |   +1.69 1414 |  Western Ky.
1767  Kelvin Amoako             =  -0.19      246  |   -0.12 1808 |   -0.08 1707 |   -5.73 2112 |  Youngstown St.
1768  Sasha Savkov              =  -0.20      329  |   -0.47 2157 |   +0.27 1318 |   +1.63 1420 |  UT Martin
1769  Brenden Moss              =  -0.20      131  |   -0.40 2102 |   +0.20 1391 |   -1.59 1705 |  Kent St.
1770  Ethan Potter              =  -0.20      359  |   +0.05 1634 |   -0.24 1890 |   -7.64 2292 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1771  Marcus Whitlock           =  -0.20      245  |   +0.71  963 |   -0.91 2555 |   -2.51 1800 |  Middle Tenn.
1772  Jaeden Roberts            =  -0.20      227  |   +0.30 1369 |   -0.50 2168 |   -8.73 2393 |  Western Caro.
1773  Chace Watley              =  -0.20      349  |   +0.40 1267 |   -0.61 2283 |   -5.81 2120 |  Wofford
1774  Eli Wilborn               =  -0.21      182  |   -1.62 2954 |   +1.41  381 |   -4.64 2006 |  Merrimack
1775  Luka Skoric               =  -0.21      156  |   -0.98 2568 |   +0.78  805 |   +5.63 1063 |  San Diego St.
1776  Sheridan Sharp            =  -0.21      272  |   -0.70 2342 |   +0.49 1080 |  -10.14 2513 |  Nicholls
1777  Quentin Heady             =  -0.21      132  |   +1.25  579 |   -1.46 2921 |   -9.87 2485 |  Bethune-Cookman
1778  Ilja Kurucs               =  -0.21      116  |   +0.21 1459 |   -0.42 2071 |   -1.34 1682 |  Georgia Tech
1779  Alex Charlotin            =  -0.21      100  |   -0.50 2182 |   +0.29 1295 |   -1.99 1748 |  Marshall
1780  Khani Rooths              =  -0.21      260  |   -0.98 2562 |   +0.76  818 |   +7.57  884 |  Oklahoma


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1781  Nikola Janicic            =  -0.21      190  |   -0.93 2530 |   +0.72  856 |   +0.65 1518 |  UT Martin
1782  Luca Ace-Nasteski         =  -0.22      149  |   -0.97 2553 |   +0.75  826 |   -8.38 2361 |  Harvard
1783  Tyler Rolison             =  -0.22      387  |   +0.56 1098 |   -0.78 2442 |   -9.31 2445 |  Southeastern La.
1784  Ousmane Ndour             =  -0.22      216  |   -0.36 2065 |   +0.15 1455 |   -0.16 1588 |  North Texas
1785  Bailey Nunn               =  -0.22      238  |   -0.32 2027 |   +0.10 1507 |   +1.25 1452 |  Cal St. Fullerton
1786  Aaron Rowe                =  -0.22       99  |   +0.27 1405 |   -0.49 2148 |   +1.67 1417 |  Missouri
1787  Corey Chest               =  -0.22      109  |   -0.16 1859 |   -0.06 1700 |   -1.65 1709 |  McNeese
1788  Demetrius Lilley          =  -0.22      290  |   +0.15 1516 |   -0.38 2018 |   -0.52 1617 |  Binghamton
1789  Markus Maxwell-Grimes     =  -0.22      117  |   +0.43 1238 |   -0.65 2326 |  -10.67 2548 |  Mercyhurst
1790  Stevie Elam               =  -0.22      269  |   +0.15 1519 |   -0.37 2017 |   +2.91 1318 |  Miami (OH)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1791  Ryan Lafferty             =  -0.22      153  |   -0.47 2163 |   +0.25 1346 |   -3.55 1905 |  Idaho
1792  Cbo Newton                =  -0.22      118  |   -0.41 2115 |   +0.19 1402 |   -3.03 1855 |  Tennessee Tech
1793  MJ Thomas                 =  -0.22      162  |   +0.16 1506 |   -0.39 2033 |   -2.56 1806 |  UNLV
1794  Amir Lindsey              =  -0.23      284  |   -0.15 1844 |   -0.08 1708 |   +4.91 1122 |  Fordham
1795  Gavin Doty                =  -0.23      189  |   +0.28 1384 |   -0.52 2176 |  +12.21  528 |  Syracuse
1796  Angelo Brizzi             =  -0.23      125  |   +0.25 1415 |   -0.49 2150 |   +0.79 1501 |  North Carolina
1797  Almar Atlason             =  -0.24      277  |   +0.86  849 |   -1.10 2687 |   +3.81 1236 |  Miami (OH)
1798  Emondrek Erkins-Ford      =  -0.24      190  |   -0.15 1846 |   -0.09 1722 |   -0.09 1582 |  Western Ky.
1799  Assane Diop               =  -0.24      356  |   +0.76  929 |   -1.00 2611 |   +1.85 1401 |  Kansas City
1800  Chad Moodie               =  -0.24      264  |   -0.25 1961 |   +0.01 1627 |   -0.91 1644 |  App State


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1801  Rodrigo Farias            =  -0.24      127  |   -0.23 1936 |   -0.01 1650 |   -6.93 2221 |  West Florida
1802  Ricky Liburd              =  -0.24      224  |   -0.09 1779 |   -0.15 1791 |   +2.95 1311 |  Michigan
1803  TJ Burch                  =  -0.24      249  |   -0.40 2103 |   +0.16 1438 |   +0.26 1552 |  Utah
1804  Terron Garrett            =  -0.25      267  |   +0.20 1463 |   -0.45 2114 |   +3.64 1251 |  Valparaiso
1805  Jaylen Hunter-Coleman     =  -0.25      122  |   +0.04 1647 |   -0.28 1921 |   -0.34 1604 |  San Francisco
1806  Trashaun Combs-Pierce     =  -0.25      117  |   -0.81 2432 |   +0.56  998 |   -4.13 1961 |  Louisiana Tech
1807  Zack Davidson             =  -0.25      204  |   -0.20 1914 |   -0.04 1679 |   +2.19 1367 |  Hawaii
1808  Charlie Dimmock           =  -0.25      114  |   -0.12 1812 |   -0.13 1770 |   -6.96 2223 |  Denver
1809  Alex Harper               =  -0.25      167  |   +0.31 1348 |   -0.57 2228 |   -2.46 1796 |  Charleston So.
1810  Jordan Pyke               =  -0.25      336  |   +0.46 1201 |   -0.71 2380 |   +6.67  950 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1811  Junjie Wang               =  -0.25      306  |   -0.97 2558 |   +0.72  850 |   -0.07 1580 |  Massachusetts
1812  Patrick Tivnan Jr.        =  -0.25      170  |   +0.04 1637 |   -0.30 1936 |   +1.97 1391 |  Dartmouth
1813  Lazerek Houston           =  -0.26      360  |   +0.99  752 |   -1.24 2795 |   -4.77 2013 |  Washington St.
1814  Jay Tyler                 =  -0.26      225  |   -0.10 1794 |   -0.15 1790 |   +0.54 1530 |  Louisiana Tech
1815  Aaron Ekwere              =  -0.26      326  |   -0.69 2335 |   +0.43 1137 |   -7.57 2286 |  The Citadel
1816  Marcus Overstreet         =  -0.26      101  |   -0.32 2035 |   +0.06 1556 |   -8.29 2352 |  Southern Miss.
1817  Jack Graham               =  -0.26      298  |   -0.73 2369 |   +0.48 1095 |   -4.70 2010 |  Marist
1818  JaVaughn Hannah           =  -0.26      333  |   +0.64 1027 |   -0.90 2543 |   +3.43 1274 |  San Jose St.
1819  Pharrel Payne             =  -0.26      356  |   +0.26 1413 |   -0.52 2178 |   +2.78 1324 |  Maryland
1820  Jaylen Washington         =  -0.26      274  |   -0.84 2461 |   +0.58  984 |   +3.66 1249 |  Western Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1821  Chase Martin              =  -0.26      237  |   -0.22 1924 |   -0.05 1684 |   -4.19 1969 |  Oral Roberts
1822  Fallou Diagne             =  -0.27      109  |   -0.06 1744 |   -0.20 1843 |   -6.52 2177 |  Southern Miss.
1823  Jacobe Whitted            =  -0.27      174  |   +0.28 1394 |   -0.55 2207 |   -8.84 2401 |  North Ala.
1824  Deke Cooper Jr            =  -0.27      184  |   +0.24 1426 |   -0.51 2174 |   -1.94 1738 |  Army West Point
1825  Boden Williams            =  -0.27      352  |   +0.43 1233 |   -0.70 2371 |   -5.69 2109 |  Oral Roberts
1826  Sawyer Dotson             =  -0.27      183  |   -0.12 1809 |   -0.16 1792 |   -8.35 2357 |  Lipscomb
1827  Nehemiah Lawrence         =  -0.27      107  |   -0.88 2500 |   +0.61  964 |  -12.77 2697 |  Hampton
1828  Mohamed Sankhe            =  -0.28      151  |   -0.64 2288 |   +0.36 1206 |   -5.03 2044 |  Washington St.
1829  Samuel Nosakhare          =  -0.28      271  |   +0.09 1571 |   -0.37 2015 |  -12.82 2705 |  Gardner-Webb
1830  Trey Beamer               =  -0.28      364  |   -0.30 2013 |   +0.02 1613 |   +0.66 1517 |  FIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1831  Jacob Zhu                 =  -0.28      189  |   +0.32 1341 |   -0.61 2282 |   -8.21 2347 |  Western Caro.
1832  Jalen Langsy              =  -0.28      369  |   +0.52 1129 |   -0.81 2470 |   -3.61 1913 |  South Alabama
1833  Karter Knox               =  -0.29      346  |   -0.19 1897 |   -0.10 1734 |   +1.97 1392 |  Louisville
1834  Akir Souare               =  -0.29      145  |   -0.45 2145 |   +0.17 1430 |   +6.41  984 |  Pittsburgh
1835  Jayshayne Woodard         =  -0.29      137  |   -0.01 1693 |   -0.28 1916 |   -2.46 1795 |  East Carolina
1836  Drew Fuquay               =  -0.29      180  |   -0.99 2571 |   +0.70  883 |   -4.70 2009 |  Coastal Carolina
1837  Isaac Dye                 =  -0.29      264  |   +1.29  559 |   -1.58 2982 |   -3.82 1936 |  Abilene Christian
1838  Khalon Hudson             =  -0.29      135  |   -0.09 1784 |   -0.20 1836 |   -5.99 2134 |  Presbyterian
1839  AJ Abrams                 =  -0.29      247  |   -0.64 2287 |   +0.35 1225 |  -21.10 3058 |  Mississippi Val.
1840  Ilia Ermakov              =  -0.29      358  |   +0.26 1408 |   -0.55 2215 |   +6.52  972 |  St. Bonaventure


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1841  Kordrick Turner           =  -0.29      208  |   -0.82 2449 |   +0.53 1031 |   -7.27 2254 |  Northwestern St.
1842  Mynor Strong              =  -0.29      416  |   -0.36 2059 |   +0.06 1558 |   -1.97 1742 |  Toledo
1843  Seven Spurlock            =  -0.29      154  |   +0.34 1326 |   -0.63 2305 |   +0.61 1522 |  Oregon
1844  Josiah Johnson            =  -0.30      226  |   -1.09 2652 |   +0.79  791 |   +1.06 1474 |  UC Irvine
1845  Caleb Jones               =  -0.30      414  |   +1.44  464 |   -1.74 3036 |   -4.98 2040 |  Queens (NC)
1846  Fynn Schott               =  -0.30      138  |   +0.98  760 |   -1.28 2821 |   -2.28 1778 |  Utah
1847  Victor Valdes             =  -0.30      306  |   -0.14 1827 |   -0.17 1800 |   +0.08 1565 |  Georgia Tech
1848  Pape N'Diaye              =  -0.30      123  |   -1.01 2587 |   +0.71  867 |   -4.55 2000 |  Kansas St.
1849  Timo George               =  -0.30      258  |   -0.19 1901 |   -0.11 1754 |   -6.08 2139 |  Portland
1850  Tyrone Riley IV           =  -0.31      102  |   +1.13  643 |   -1.44 2910 |  +12.94  484 |  Oregon


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1851  Nick Jefferson            =  -0.31      285  |   +0.06 1616 |   -0.37 2016 |   -7.20 2245 |  Hofstra
1852  Lucas Lueth               =  -0.31      329  |   +0.49 1163 |   -0.80 2461 |   +0.55 1528 |  Penn
1853  Jasiah Jervis             =  -0.31      293  |   -0.81 2437 |   +0.50 1069 |   +8.32  819 |  Michigan St.
1854  Matija Samar              =  -0.31      205  |   +0.80  899 |   -1.11 2694 |   +1.43 1435 |  Kansas City
1855  AJ Casey                  =  -0.31      127  |   -0.41 2110 |   +0.10 1504 |   +0.36 1546 |  Evansville
1856  Peyton Smith              =  -0.31      234  |   -0.58 2248 |   +0.27 1320 |   -0.17 1590 |  Fairfield
1857  Xavier Booker             =  -0.31      193  |   -0.14 1829 |   -0.17 1809 |   +9.28  759 |  UCLA
1858  Anthony Robinson          =  -0.31      262  |   +1.08  678 |   -1.40 2893 |   +2.85 1319 |  Pepperdine
1859  Cole McCormick            =  -0.32      241  |   +1.03  718 |   -1.35 2863 |   -5.47 2080 |  Central Ark.
1860  Jake Davis                =  -0.32      154  |   -1.28 2781 |   +0.96  666 |   -8.79 2398 |  Cal Poly


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1861  Dylan Benner              =  -0.33      192  |   -0.15 1841 |   -0.18 1815 |   -5.49 2082 |  Army West Point
1862  Preston Vandermyde        =  -0.33      170  |   +0.39 1275 |   -0.72 2385 |  -10.55 2535 |  Utah Tech
1863  RChaun King               =  -0.33      206  |   +0.70  969 |   -1.03 2636 |  -19.60 3013 |  Southern U.
1864  Shareef Jackson           =  -0.33      270  |   -0.40 2094 |   +0.07 1548 |   -4.38 1981 |  Lafayette
1865  Jaylen Colon              =  -0.33      360  |   -0.24 1941 |   -0.09 1730 |   -0.50 1615 |  App State
1866  Trevor Polite             =  -0.33      147  |   +1.58  387 |   -1.91 3095 |   -2.20 1770 |  NIU
1867  Tyler Behrend             =  -0.33      172  |   +0.31 1347 |   -0.65 2324 |   +4.68 1140 |  Grand Canyon
1868  Levi Valdo                =  -0.34      168  |   +0.02 1660 |   -0.36 1998 |   -8.67 2388 |  UNI
1869  Greg Jones                =  -0.34      239  |   +0.36 1303 |   -0.70 2370 |   -2.74 1826 |  American
1870  Osiris Grady              =  -0.34      229  |   -0.62 2281 |   +0.28 1305 |   -7.33 2263 |  Sacramento St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1871  Ethan Simmon              =  -0.34      199  |   -1.69 2991 |   +1.34  425 |   +4.63 1148 |  Stony Brook
1872  Kwame Evans Jr.           =  -0.35      252  |   -0.60 2265 |   +0.25 1340 |   +2.09 1380 |  Villanova
1873  Treyvon Maddox            =  -0.35      150  |   -0.46 2147 |   +0.11 1492 |   +3.88 1230 |  UNCW
1874  Zaxton King               =  -0.35      154  |   -1.45 2869 |   +1.10  576 |   -0.01 1575 |  Illinois St.
1875  Daniel Rouzan             =  -0.36      137  |   +0.69  979 |   -1.05 2651 |  -14.12 2779 |  Bethune-Cookman
1876  Evan Haywood              =  -0.36      337  |   +0.62 1041 |   -0.98 2597 |   +2.39 1358 |  Pepperdine
1877  Jackson Cooper            =  -0.36      316  |   -0.24 1946 |   -0.12 1761 |   -5.30 2067 |  Indiana St.
1878  Gavin Lowe                =  -0.36      360  |   +0.17 1500 |   -0.53 2186 |  -12.39 2673 |  Weber St.
1879  CJ Happy                  =  -0.36      122  |   -0.62 2276 |   +0.26 1332 |   -1.70 1716 |  Princeton
1880  Levi Ball                 =  -0.37      209  |   -0.79 2415 |   +0.43 1142 |   +4.04 1213 |  Kennesaw St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1881  Bryce Cofield             =  -0.37      280  |   -0.95 2545 |   +0.59  975 |   +1.31 1445 |  CSU Bakersfield
1882  Dennis Johnson III        =  -0.37      305  |   +0.77  921 |   -1.14 2720 |   -4.26 1974 |  Portland St.
1883  Quinn Gibson              =  -0.37      208  |   +0.87  847 |   -1.24 2785 |   +0.35 1547 |  Cornell
1884  Sebastian Akins           =  -0.37      233  |   -0.61 2275 |   +0.24 1355 |   -4.47 1992 |  Washington St.
1885  Treyson Anderson          =  -0.38      215  |   -0.21 1917 |   -0.17 1802 |   +4.22 1198 |  Butler
1886  Jah Hatchett              =  -0.38      302  |   -0.56 2234 |   +0.19 1407 |   +0.14 1560 |  Fairfield
1887  Andrew Ball               =  -0.38      179  |   +0.16 1505 |   -0.54 2195 |   +0.30 1549 |  Richmond
1888  Collin O'Connor           =  -0.38      123  |   -0.19 1895 |   -0.19 1827 |   +1.70 1412 |  Stony Brook
1889  Ben Tweedy                =  -0.38      259  |   -0.06 1735 |   -0.32 1965 |   -4.37 1979 |  Manhattan
1890  Marshal Destremau         =  -0.38      109  |   -0.71 2352 |   +0.33 1242 |  -12.45 2679 |  West Ga.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1891  Mayar Wol                 =  -0.38      126  |   -1.02 2589 |   +0.64  949 |   +5.87 1039 |  Seton Hall
1892  Yoda Oke                  =  -0.38      277  |   +1.01  736 |   -1.39 2887 |   -5.17 2057 |  Sam Houston
1893  Dominic Pangonis          =  -0.38      159  |   +0.37 1298 |   -0.75 2413 |   +6.17 1008 |  Wright St.
1894  Jacob Hogarth             =  -0.38      164  |   -0.20 1905 |   -0.19 1828 |   +1.60 1424 |  James Madison
1895  Michael Eley              =  -0.39      221  |   -1.02 2596 |   +0.63  950 |  -18.13 2959 |  Prairie View
1896  Kareem Watson             =  -0.39      231  |   -0.40 2093 |   +0.01 1631 |  -14.89 2818 |  Wagner
1897  Spence Wewe               =  -0.39      138  |   -0.21 1915 |   -0.19 1823 |  -10.26 2517 |  Hofstra
1898  Jackson Paveletzke        =  -0.39      340  |   +0.22 1446 |   -0.61 2290 |   +2.73 1329 |  Ohio
1899  Tai Turnage               =  -0.39      248  |   +0.41 1262 |   -0.80 2458 |   -8.01 2328 |  Quinnipiac
1900  Brock Felder              =  -0.39      120  |   +1.13  645 |   -1.53 2956 |  -11.58 2627 |  Weber St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1901  Christian Gibson          =  -0.39      350  |   +1.55  408 |   -1.95 3107 |   -7.43 2271 |  Utah Tech
1902  Zach Howell               =  -0.39      311  |   +0.59 1075 |   -0.98 2599 |   -0.40 1610 |  Bowling Green
1903  Mason Blazer              =  -0.40      207  |   +0.04 1644 |   -0.44 2101 |   +0.16 1559 |  FIU
1904  Aaron Clark               =  -0.40      315  |   +0.33 1332 |   -0.73 2393 |   -4.77 2014 |  Little Rock
1905  Aiden Derkack             =  -0.40      364  |   -0.58 2244 |   +0.18 1416 |   +2.81 1323 |  Dayton
1906  Max Alexander             =  -0.40      299  |   +0.92  806 |   -1.33 2848 |   +4.36 1181 |  Houston Christian
1907  Stefanos Spartalis        =  -0.40      404  |   -0.94 2538 |   +0.54 1018 |  -10.10 2505 |  Monmouth
1908  Deion Ware                =  -0.41      158  |   +0.07 1608 |   -0.48 2129 |   -8.36 2359 |  Louisiana
1909  Tim Hall Jr.              =  -0.41      114  |   -0.89 2507 |   +0.49 1081 |   -9.42 2457 |  West Florida
1910  Connor Dow                =  -0.41      213  |   +0.42 1243 |   -0.83 2487 |   -5.51 2086 |  Oral Roberts


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1911  Jaden Winston             =  -0.41      200  |   -0.46 2148 |   +0.05 1584 |   +3.55 1257 |  Pacific
1912  Josh Hayes                =  -0.41      193  |   -1.52 2913 |   +1.11  570 |   -4.41 1988 |  Tarleton St.
1913  Trey Miller               =  -0.41      228  |   -0.68 2327 |   +0.27 1317 |  -15.91 2866 |  Alabama St.
1914  Liam Koelsch              =  -0.41      152  |   +0.44 1218 |   -0.86 2507 |   -4.52 1997 |  Northeastern
1915  Josh Harris               =  -0.41      344  |   +0.46 1198 |   -0.87 2522 |   -2.83 1833 |  Fla. Atlantic
1916  Brannon Martinsen         =  -0.42      126  |   -1.36 2822 |   +0.94  675 |   +0.59 1525 |  San Diego
1917  Cam'Ron Fletcher          =  -0.42      244  |   -0.79 2413 |   +0.37 1200 |   +9.01  779 |  High Point
1918  Tyler Nelson              =  -0.42      283  |   +1.18  620 |   -1.60 2989 |   +5.61 1065 |  UNCW
1919  Vernon Collins Jr.        =  -0.42      133  |   -1.53 2916 |   +1.10  573 |   -9.59 2469 |  UNC Greensboro
1920  Josh Townley-Thomas       =  -0.42      206  |   +0.00 1675 |   -0.43 2084 |   -2.58 1810 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1921  Tey Barbour               =  -0.42      296  |   -0.11 1796 |   -0.32 1954 |   -7.89 2321 |  Harvard
1922  Quinton Perkins II        =  -0.42      357  |   -0.11 1803 |   -0.31 1944 |   -8.07 2338 |  Mercer
1923  Simeon Wilcher            =  -0.43      177  |   -0.39 2091 |   -0.03 1669 |   +6.35  988 |  Seton Hall
1924  Ayden Johnson             =  -0.43      326  |   +0.00 1677 |   -0.43 2090 |   -5.80 2119 |  Merrimack
1925  Danny Delgardo III        =  -0.43      291  |   -0.50 2186 |   +0.07 1541 |   -1.11 1668 |  N.C. A&T
1926  Eric Acker                =  -0.43      405  |   -0.41 2112 |   -0.02 1660 |   -4.94 2035 |  Northern Ky.
1927  Abdoulaye Fall            =  -0.43      186  |   -1.39 2839 |   +0.96  670 |   -7.29 2256 |  UAlbany
1928  Chiante Tramble           =  -0.43      128  |   +0.73  951 |   -1.16 2734 |   -8.35 2358 |  Northern Colo.
1929  TJ Robinson               =  -0.43      260  |   +0.02 1657 |   -0.45 2116 |   -1.45 1690 |  Longwood
1930  Kedrick Curtis            =  -0.43      359  |   +1.01  737 |   -1.44 2911 |   -4.81 2018 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1931  DJ Hubbard                =  -0.43      315  |   -1.10 2663 |   +0.66  912 |   -2.19 1767 |  Charleston So.
1932  Nikas Stuknys             =  -0.43      186  |   +0.37 1293 |   -0.80 2463 |   -1.70 1715 |  UT Martin
1933  Bennett Basich            =  -0.44      180  |   -0.61 2274 |   +0.18 1418 |   +0.58 1527 |  NIU
1934  Luka Toews                =  -0.44      204  |   -0.80 2425 |   +0.37 1196 |   +4.45 1169 |  Furman
1935  Trent Middleton Jr.       =  -0.44      189  |   -0.80 2421 |   +0.36 1202 |   -4.44 1990 |  Louisiana
1936  Arterio Morris            =  -0.44      209  |   -0.56 2229 |   +0.12 1478 |   -0.97 1654 |  Tennessee St.
1937  Cameron Williams          =  -0.44      141  |   +0.47 1179 |   -0.91 2553 |   -2.99 1845 |  Kent St.
1938  Jacob Beccles             =  -0.44      210  |   -0.53 2209 |   +0.09 1523 |   +2.11 1378 |  Cornell
1939  Baye Fall                 =  -0.44      140  |   -0.18 1893 |   -0.26 1900 |   -3.06 1857 |  Fresno St.
1940  Alex Dupre                =  -0.44      154  |   +0.03 1648 |   -0.48 2132 |   -2.72 1822 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1941  McCaden Adams             =  -0.44      336  |   +0.31 1354 |   -0.75 2415 |   -6.92 2219 |  Long Beach St.
1942  Ousseynou Sambe           =  -0.44      149  |   -0.61 2267 |   +0.16 1432 |   -2.54 1804 |  UT Martin
1943  Aleksander Pachucki       =  -0.45      398  |   +0.00 1683 |   -0.45 2113 |  -10.77 2560 |  Bucknell
1944  Trent Sisley              =  -0.45      106  |   +0.20 1469 |   -0.64 2323 |  +10.21  672 |  Indiana
1945  Ethan Kizer               =  -0.45      110  |   -0.08 1770 |   -0.37 2008 |   -1.91 1734 |  South Dakota
1946  Eric Chatfield Jr         =  -0.45      190  |   +0.22 1450 |   -0.67 2344 |   -7.75 2303 |  Bryant
1947  Jackson Kiss              =  -0.45      187  |   -0.90 2508 |   +0.45 1126 |   -2.32 1784 |  UNLV
1948  Trey Patterson            =  -0.45      237  |   -0.06 1739 |   -0.39 2040 |   -6.92 2218 |  Saint Peter's
1949  Eyal Harel                =  -0.46      104  |   +0.02 1658 |   -0.48 2136 |  -13.19 2726 |  Idaho St.
1950  Owen Kelly                =  -0.46      316  |   -0.31 2026 |   -0.15 1785 |   -4.83 2022 |  Lafayette


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1951  Amaree Abram              =  -0.46      336  |   -1.13 2691 |   +0.67  906 |   -3.09 1860 |  Drexel
1952  Taj Walters               =  -0.46      208  |   +1.05  700 |   -1.52 2952 |   -6.45 2172 |  Little Rock
1953  Jaylin Craine             =  -0.47      127  |   -0.38 2081 |   -0.09 1731 |  -27.24 3156 |  Alcorn
1954  Ogbe Uagboe               =  -0.47      167  |   -0.47 2161 |   -0.00 1641 |   -8.06 2336 |  Cleveland St.
1955  Hassan Washington         =  -0.47      175  |   -0.54 2217 |   +0.07 1553 |   -6.55 2181 |  Grambling
1956  Tate McCubbin             =  -0.47      209  |   +0.90  821 |   -1.37 2875 |   -7.52 2280 |  UNI
1957  Ras Elijah Godbolt        =  -0.47      168  |   -0.97 2557 |   +0.50 1068 |  -11.29 2602 |  FDU
1958  Terrell Wright            =  -0.47      172  |   -0.63 2284 |   +0.16 1434 |   -6.29 2158 |  UTRGV
1959  Jordan Stiemke            =  -0.47      342  |   +0.14 1531 |   -0.62 2294 |   -4.66 2007 |  Jacksonville St.
1960  Noah Pagotto              =  -0.47      380  |   -0.56 2233 |   +0.09 1522 |   -4.09 1956 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1961  KC Ibekwe                 =  -0.48      207  |   -1.43 2853 |   +0.95  671 |   -4.84 2024 |  Portland St.
1962  Myles Blackley            =  -0.48      259  |   -0.59 2252 |   +0.11 1484 |   -4.82 2020 |  New Hampshire
1963  Aeneas Alexander          =  -0.48      259  |   -0.73 2364 |   +0.25 1348 |   +1.03 1477 |  North Texas
1964  Tyler Wagner              =  -0.48      211  |   -0.37 2069 |   -0.11 1749 |   -5.65 2102 |  North Dakota
1965  JR Jacobs                 =  -0.48      332  |   -0.28 1996 |   -0.20 1837 |   -8.65 2385 |  FDU
1966  Freddie Dilione V         =  -0.48      232  |   -2.04 3106 |   +1.56  298 |   +7.24  912 |  Georgia
1967  Trevor Roe                =  -0.48      379  |   -0.27 1983 |   -0.21 1854 |   -8.65 2384 |  Le Moyne
1968  Cheick Sylla              =  -0.48      108  |   -0.36 2062 |   -0.13 1767 |   -3.34 1880 |  Massachusetts
1969  TJ Crumble                =  -0.49      164  |   -1.31 2795 |   +0.82  770 |   +0.81 1499 |  North Texas
1970  Isaiah Langham            =  -0.49      200  |   +0.06 1622 |   -0.55 2206 |   -3.58 1908 |  Brown


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1971  Abdou Toure               =  -0.49      142  |   -0.03 1713 |   -0.46 2121 |   +8.62  805 |  Arkansas
1972  Emanuel Richards          =  -0.49      266  |   -1.00 2580 |   +0.51 1058 |   -0.16 1586 |  Eastern Mich.
1973  Mikhail Dulkay            =  -0.49      203  |   -1.32 2802 |   +0.83  763 |   -7.15 2241 |  Louisiana
1974  Osmar Garcia-Araujo       =  -0.49      132  |   -0.48 2167 |   -0.02 1655 |   -2.25 1776 |  Liberty
1975  Max Garcia-Plata          =  -0.49      118  |   -0.51 2192 |   +0.01 1622 |  -16.24 2885 |  UIW
1976  Logan Woods               =  -0.49      418  |   +0.63 1032 |   -1.13 2708 |   -4.19 1967 |  Niagara
1977  Peter Kramer              =  -0.50      125  |   +0.04 1642 |   -0.54 2194 |   -3.10 1863 |  Lehigh
1978  Isak Homelius             =  -0.50      186  |   +0.66 1001 |   -1.17 2740 |  -10.14 2511 |  Eastern Wash.
1979  Chandler Jackson          =  -0.50      298  |   +0.80  906 |   -1.30 2830 |  -12.51 2683 |  Milwaukee
1980  Delang Muon               =  -0.50      251  |   -0.58 2250 |   +0.08 1536 |   +4.86 1128 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1981  Angelo Ciaravino          =  -0.50      361  |   -0.11 1800 |   -0.40 2048 |   -3.10 1862 |  Northwestern
1982  Carson Johnson            =  -0.51      454  |   -0.02 1699 |   -0.49 2158 |   -4.80 2016 |  Denver
1983  Deng Deng                 =  -0.51      117  |   -0.75 2388 |   +0.24 1358 |   -5.45 2079 |  Utah Valley
1984  Ahmad Henderson II        =  -0.51      217  |   -1.62 2956 |   +1.11  571 |   +3.32 1285 |  UIC
1985  Bryson Cokley             =  -0.51      267  |   +0.56 1104 |   -1.07 2664 |   -5.53 2089 |  Elon
1986  Jarred Hall               =  -0.51      144  |   +0.47 1183 |   -0.98 2602 |   -3.23 1869 |  Middle Tenn.
1987  Adrian Shackleton         =  -0.52      207  |   -0.23 1933 |   -0.29 1926 |   -5.57 2095 |  Tarleton St.
1988  Will Davies               =  -0.52      419  |   +1.30  551 |   -1.81 3062 |   -1.56 1702 |  Vermont
1989  Alexander Daushvili       =  -0.52      216  |   -0.87 2485 |   +0.35 1219 |   -1.55 1700 |  VMI
1990  Jamar Livingston          =  -0.53      125  |   -1.50 2902 |   +0.98  657 |   -7.40 2268 |  Youngstown St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
1991  Kenyata Carbon            =  -0.53      188  |   +0.14 1536 |   -0.66 2338 |   -3.50 1896 |  Morehead St.
1992  Segun Ezekiel Obe         =  -0.53       98  |   +0.71  966 |   -1.24 2786 |  -20.00 3030 |  Rider
1993  Will Feagles              =  -0.53      144  |   +0.28 1393 |   -0.81 2468 |   -3.10 1861 |  William & Mary
1994  Terry Coner Jr.           =  -0.53      338  |   -0.16 1864 |   -0.37 2013 |   -4.05 1953 |  California Baptist
1995  Colby Duggan              =  -0.53      243  |   -0.82 2446 |   +0.29 1296 |   +6.24 1001 |  Boston College
1996  Mikhail Pocknett          =  -0.53      252  |   +0.16 1512 |   -0.69 2361 |  -14.79 2812 |  Gardner-Webb
1997  Trevor Manhertz           =  -0.54      141  |   +0.61 1049 |   -1.15 2730 |  +10.07  682 |  Indiana
1998  Josiah Lawson             =  -0.54      253  |   -0.29 2001 |   -0.25 1893 |   -1.28 1679 |  Howard
1999  Quinn Costello            =  -0.54      249  |   +0.61 1054 |   -1.15 2728 |   +1.37 1440 |  Michigan
2000  Seth Joba                 =  -0.54      222  |   +0.83  872 |   -1.37 2878 |   -3.92 1942 |  Idaho


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2001  Jyi Dawkins               =  -0.54      140  |   -0.16 1857 |   -0.38 2025 |   -7.46 2273 |  Wofford
2002  Carmelo Adkins            =  -0.54      327  |   -0.23 1939 |   -0.31 1942 |   +0.73 1512 |  Rice
2003  Makhai Valentine          =  -0.54      279  |   -0.63 2285 |   +0.09 1518 |   +8.44  812 |  George Mason
2004  Todd Jones Jr.            =  -0.55      133  |   -0.16 1853 |   -0.39 2038 |   -5.74 2114 |  Louisiana
2005  Dayton Williams           =  -0.55      114  |   -0.00 1690 |   -0.54 2203 |   +0.93 1491 |  Loyola Chicago
2006  Shey Eberwein             =  -0.55      194  |   -0.17 1873 |   -0.38 2024 |   -7.50 2279 |  UTSA
2007  Jared Taylor              =  -0.55      210  |   -1.96 3088 |   +1.40  386 |   -9.95 2492 |  Nicholls
2008  Malik Messina-Moore       =  -0.56      300  |   +0.52 1134 |   -1.08 2666 |   -0.85 1641 |  Illinois St.
2009  Noah Williams             =  -0.56      176  |   -1.55 2930 |   +0.99  645 |   -6.12 2142 |  Bradley
2010  Ali Diouf                 =  -0.56      112  |   +0.31 1358 |   -0.86 2514 |  -10.75 2557 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2011  Jaylen Curry              =  -0.56      282  |   -0.37 2067 |   -0.19 1832 |   +5.96 1027 |  Virginia Tech
2012  Isaiah Carroll            =  -0.56      123  |   -1.17 2716 |   +0.61  963 |   -2.28 1781 |  Penn
2013  Clen David Jacob Moore    =  -0.56      177  |   +0.59 1068 |   -1.15 2732 |   -6.68 2198 |  Merrimack
2014  Fredy-Salam Sylla         =  -0.56      210  |   -0.68 2325 |   +0.12 1476 |   -8.33 2355 |  Southern Ind.
2015  Quincy Wadley             =  -0.57      124  |   +0.87  844 |   -1.43 2906 |   +5.13 1107 |  Oklahoma
2016  Clem Edomwonyin           =  -0.57      222  |   -0.89 2502 |   +0.32 1251 |   -4.14 1962 |  Drexel
2017  Hudson Franz              =  -0.57      338  |   -0.78 2410 |   +0.22 1378 |   -6.86 2211 |  Maine
2018  Cutter Sisk               =  -0.57      158  |   +0.60 1064 |   -1.17 2739 |   -7.58 2287 |  Wofford
2019  Austin Goode              =  -0.57      203  |   -0.56 2230 |   -0.01 1652 |  -10.77 2561 |  Cal Poly
2020  TJ Johnson                =  -0.57      296  |   -0.25 1968 |   -0.31 1952 |   -0.97 1653 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2021  Tyler McKinley            =  -0.57      146  |   -0.47 2158 |   -0.10 1739 |   +2.56 1343 |  Charlotte
2022  EESHER.SINGH.SARAI        =  -0.57      175  |   +0.49 1165 |   -1.06 2658 |  -13.54 2742 |  Winthrop
2023  Ryan Williams             =  -0.57      122  |   +0.24 1433 |   -0.81 2473 |   -8.70 2392 |  Northeastern
2024  Amari Jedkins             =  -0.57      120  |   -0.45 2140 |   -0.12 1762 |  -10.42 2526 |  Montana
2025  Roi Behar                 =  -0.58      313  |   -0.50 2181 |   -0.08 1710 |   -6.64 2194 |  Bryant
2026  Matt Mbole                =  -0.58       99  |   -1.23 2750 |   +0.66  926 |   -2.01 1753 |  UAB
2027  Sir Mohammed              =  -0.58      119  |   -0.67 2318 |   +0.09 1514 |   -2.70 1820 |  Penn
2028  Aaron Womack III          =  -0.58      246  |   -0.21 1921 |   -0.37 2012 |  -12.48 2682 |  Milwaukee
2029  T'Johnn Brown             =  -0.58      110  |   -0.38 2085 |   -0.20 1844 |   -7.67 2299 |  UTRGV
2030  LoLo Rudolph              =  -0.58      131  |   -0.20 1911 |   -0.39 2029 |  -10.71 2552 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2031  JaVar Daniel              =  -0.58      110  |   +0.08 1593 |   -0.66 2340 |   -7.07 2231 |  Tarleton St.
2032  Elijah Perkins            =  -0.59      188  |   -0.74 2378 |   +0.15 1441 |   -6.39 2164 |  Saint Peter's
2033  Julian Adigun             =  -0.59      106  |   -0.68 2328 |   +0.10 1509 |  -11.71 2638 |  Harvard
2034  Japhet Moupadele          =  -0.59      197  |   -0.74 2373 |   +0.15 1447 |   -7.76 2305 |  Youngstown St.
2035  Louis Hutchinson          =  -0.59      174  |   -0.32 2029 |   -0.27 1912 |  -14.02 2772 |  West Ga.
2036  Pedro Santos              =  -0.59      262  |   -0.15 1845 |   -0.44 2107 |   -9.36 2452 |  UAlbany
2037  Donovan Oday              =  -0.59      306  |   +0.83  876 |   -1.42 2900 |   -5.29 2065 |  Troy
2038  Karon Boyd                =  -0.60      373  |   -0.49 2178 |   -0.10 1741 |   -6.90 2217 |  Mercer
2039  Dean Hogans               =  -0.60      138  |   -0.29 2003 |   -0.31 1945 |   -3.54 1902 |  American
2040  Ethan Griffin             =  -0.60      112  |   -0.89 2505 |   +0.29 1285 |  -23.98 3111 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2041  Malek Gomma               =  -0.60      140  |   -0.36 2064 |   -0.24 1880 |   -1.43 1689 |  Utah
2042  Neil Summers              =  -0.60       97  |   +0.51 1142 |   -1.11 2693 |   +4.40 1174 |  Wyoming
2043  Randall Pettus II         =  -0.61      311  |   -0.13 1822 |   -0.48 2128 |   -6.11 2141 |  Elon
2044  DJ Dudley                 =  -0.61      249  |   -1.43 2856 |   +0.83  766 |   -8.04 2332 |  New Mexico St.
2045  Juan Cranford, Jr.        =  -0.61      201  |   +0.43 1240 |   -1.04 2642 |   -3.54 1903 |  Bowling Green
2046  AJ Rodriguez              =  -0.62      167  |   -1.03 2600 |   +0.41 1153 |  -19.40 3006 |  Wagner
2047  Christian Jones           =  -0.62      170  |   -1.09 2655 |   +0.47 1097 |   -7.53 2281 |  Long Beach St.
2048  Nehemiah Reedus           =  -0.62      107  |   -1.03 2605 |   +0.41 1155 |   -9.70 2474 |  Delaware St.
2049  Donovan Rakotonanahary    =  -0.62      223  |   -0.30 2015 |   -0.32 1959 |   -5.80 2118 |  Northern Ky.
2050  Dwayne Pierce             =  -0.62      322  |   +0.18 1496 |   -0.80 2459 |   -7.47 2275 |  Grambling


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2051  Azmar Abdullah            =  -0.62      332  |   -0.20 1907 |   -0.43 2087 |   +1.36 1441 |  Boston U.
2052  Aidan Able                =  -0.63      344  |   -1.41 2846 |   +0.78  803 |   -8.85 2402 |  UMBC
2053  A'lahn Sumler             =  -0.63      356  |   -0.23 1931 |   -0.40 2056 |   +7.30  907 |  Pittsburgh
2054  Tyler Mason               =  -0.63      299  |   -1.38 2837 |   +0.76  824 |  -14.84 2815 |  N.C. Central
2055  Sam Donald                =  -0.63      389  |   +0.58 1079 |   -1.21 2771 |   -6.70 2200 |  Bellarmine
2056  Latief Lorenzano-White    =  -0.63      329  |   -0.20 1906 |   -0.44 2099 |   -3.50 1897 |  Drexel
2057  Lucas Sekasi              =  -0.64      361  |   -0.40 2101 |   -0.24 1877 |   -8.16 2344 |  Quinnipiac
2058  Elliot Tulip              =  -0.64      116  |   -0.21 1922 |   -0.42 2081 |   -4.56 2001 |  Southern Miss.
2059  Tayeshaun Smith           =  -0.64      164  |   -0.96 2549 |   +0.32 1250 |  -10.64 2544 |  Western Caro.
2060  Rashawn Inglemon          =  -0.64      416  |   +1.03  721 |   -1.67 3013 |   -3.49 1895 |  Campbell


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2061  Luca Soroa Schaller       =  -0.64      385  |   +0.02 1666 |   -0.66 2331 |  -10.91 2576 |  Bucknell
2062  Chase Konieczny           =  -0.64      363  |   +1.06  696 |   -1.70 3021 |   -0.75 1633 |  FGCU
2063  Jahvin Carter             =  -0.64      344  |   -0.30 2009 |   -0.34 1984 |   -2.97 1843 |  Middle Tenn.
2064  Amar Amkou                =  -0.65      229  |   -1.43 2851 |   +0.78  804 |   -1.03 1662 |  North Texas
2065  Markus Pastorcic-Straun   =  -0.65      166  |   +0.04 1639 |   -0.69 2357 |   -3.67 1920 |  IU Indy
2066  Jason Singleton           =  -0.65      230  |   +0.08 1591 |   -0.73 2395 |   -8.24 2349 |  Harvard
2067  Aiden Disu                =  -0.65      293  |   -0.86 2483 |   +0.21 1381 |   -0.82 1638 |  Iona
2068  Tate Laczkowski           =  -0.65      276  |   -1.01 2586 |   +0.36 1207 |   -6.10 2140 |  Army West Point
2069  Darnez Slater             =  -0.65      144  |   -1.24 2754 |   +0.58  979 |   -6.39 2165 |  Montana St.
2070  Peyton Heiss              =  -0.65      237  |   -0.62 2282 |   -0.03 1664 |   -2.88 1836 |  IU Indy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2071  Lincoln Goodwin           =  -0.65      346  |   +1.41  483 |   -2.06 3128 |   +1.81 1403 |  Kansas City
2072  KJ Martin Jr.             =  -0.65      235  |   -0.02 1709 |   -0.63 2308 |   +1.71 1410 |  San Jose St.
2073  Semetri (TT) Carr         =  -0.66      242  |   -0.08 1762 |   -0.58 2246 |   +5.51 1078 |  California
2074  Amani Lyles               =  -0.66      117  |   -0.99 2577 |   +0.34 1234 |   +6.86  939 |  Cincinnati
2075  Bryce Adams               =  -0.66       97  |   -0.37 2075 |   -0.29 1924 |  -12.85 2706 |  South Carolina St.
2076  Felipe Quinones           =  -0.66      385  |   +1.05  701 |   -1.71 3029 |   -3.34 1881 |  Fla. Atlantic
2077  Jordan Pickett            =  -0.66      293  |   -0.81 2440 |   +0.15 1440 |   -6.14 2144 |  SIUE
2078  Alex Egbuonu              =  -0.66      105  |   +0.01 1669 |   -0.68 2350 |   +9.43  744 |  Marquette
2079  Colin Smith               =  -0.67      201  |   -0.84 2460 |   +0.18 1420 |   -5.97 2131 |  Northwestern
2080  Kellen Robinson           =  -0.67      153  |   -0.50 2179 |   -0.17 1806 |   -8.18 2346 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2081  Adam Oumiddoch            =  -0.67      114  |   +0.29 1379 |   -0.96 2583 |   +3.26 1289 |  Villanova
2082  Kevin Gad                 =  -0.67      107  |   +0.57 1094 |   -1.24 2791 |   +0.45 1544 |  Saint Mary's (CA)
2083  Gavin Headings            =  -0.67      127  |   +0.21 1460 |   -0.88 2529 |  -10.11 2508 |  Cleveland St.
2084  Steven Reynolds III       =  -0.67      198  |   -1.08 2642 |   +0.40 1163 |   -5.87 2124 |  California Baptist
2085  Jeremiah Evans            =  -0.67      122  |   -1.07 2641 |   +0.40 1165 |  -10.11 2507 |  Louisiana
2086  Mathieu Grujicic          =  -0.68      306  |   -0.24 1953 |   -0.43 2091 |   -7.64 2295 |  Radford
2087  Krystian Lewis            =  -0.68      423  |   -0.13 1817 |   -0.55 2213 |   +0.78 1502 |  Tulane
2088  Carter Evanson            =  -0.68      320  |   -0.09 1772 |   -0.59 2264 |   -4.02 1950 |  North Dakota
2089  Mathis Courbon            =  -0.68      128  |   -0.93 2527 |   +0.25 1347 |   +9.35  750 |  Murray St.
2090  Jaiden Martin             =  -0.68      208  |   +0.18 1487 |   -0.87 2517 |   -1.51 1695 |  Eastern Mich.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2091  Dionjahe Thomas           =  -0.68      137  |   -0.32 2037 |   -0.36 1996 |   -9.27 2438 |  Northwestern St.
2092  Jayden Williams           =  -0.68      193  |   -0.55 2224 |   -0.13 1776 |   -5.09 2049 |  Ga. Southern
2093  Jaden Jackson             =  -0.68      388  |   +0.41 1256 |   -1.09 2678 |   +1.65 1418 |  Georgia St.
2094  Gabrielius Jokubauskas    =  -0.68      174  |   +0.43 1234 |   -1.12 2696 |   -7.81 2312 |  Northern Ky.
2095  Isaac Taveras             =  -0.69      310  |   -1.82 3040 |   +1.13  548 |   -6.34 2162 |  Southern Miss.
2096  Caleb Smith               =  -0.69      109  |   -0.52 2204 |   -0.16 1798 |   -5.12 2051 |  CSUN
2097  Dylan Godfrey             =  -0.69      272  |   -0.00 1689 |   -0.68 2356 |   -2.59 1812 |  Binghamton
2098  Kase Wynott               =  -0.69      308  |   +0.11 1556 |   -0.80 2462 |   -4.16 1965 |  Idaho
2099  Da'Mori Lytch             =  -0.69      185  |   -0.24 1942 |   -0.45 2117 |   -2.69 1817 |  App State
2100  Josh Jones                =  -0.69      232  |   -0.81 2435 |   +0.12 1479 |   -4.44 1991 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2101  KaiMani Murdock           =  -0.69      154  |   -2.09 3119 |   +1.40  391 |   -8.94 2413 |  Lafayette
2102  Alex Godley               =  -0.69      249  |   +0.28 1392 |   -0.97 2594 |   -6.60 2189 |  West Florida
2103  Chris Uwayo Jr            =  -0.70      127  |   -0.88 2494 |   +0.18 1412 |   -5.67 2106 |  UTRGV
2104  Cameron Brown             =  -0.70      139  |   -0.16 1867 |   -0.53 2191 |   -8.47 2366 |  Little Rock
2105  Robbie Long III           =  -0.70      194  |   -1.09 2657 |   +0.40 1171 |   -7.84 2317 |  Loyola Maryland
2106  Yohandry Ortiz            =  -0.70      147  |   +0.04 1641 |   -0.74 2404 |  -14.62 2805 |  LSU New Orleans
2107  Kaidon Rayfield           =  -0.70      163  |   -1.11 2672 |   +0.41 1158 |  -10.56 2536 |  Northern Colo.
2108  Clayton Jewell            =  -0.70      101  |   -0.59 2255 |   -0.11 1745 |  -12.42 2675 |  Southeast Mo. St.
2109  Dom Aekins                =  -0.70      330  |   -0.30 2011 |   -0.40 2058 |   -6.89 2215 |  Youngstown St.
2110  Jordan Clark              =  -0.70      275  |   -1.30 2792 |   +0.59  971 |  -10.63 2542 |  Montana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2111  Cauã Pacheco              =  -0.71      283  |   -0.35 2055 |   -0.35 1993 |   -5.16 2055 |  Troy
2112  Jerry Guerrero            =  -0.71      137  |   +0.46 1204 |   -1.16 2738 |  -13.85 2761 |  Canisius
2113  Chase DeGraffenried       =  -0.71      209  |   -0.80 2416 |   +0.09 1521 |  -10.94 2577 |  Southern Utah
2114  Leif Moeller              =  -0.71      254  |   -0.38 2084 |   -0.33 1974 |   +3.17 1295 |  UTEP
2115  KJ Torbert                =  -0.71      100  |   +0.80  904 |   -1.51 2947 |   -5.62 2100 |  Bowling Green
2116  Jacob Taylor              =  -0.71      340  |   -1.05 2619 |   +0.34 1233 |   -2.47 1797 |  Charleston So.
2117  Etienne Strothers         =  -0.72      285  |   -1.06 2626 |   +0.34 1231 |   -6.59 2188 |  Hampton
2118  Chris Morgan              =  -0.72      179  |   -0.33 2045 |   -0.38 2026 |   -6.56 2182 |  Purdue Fort Wayne
2119  Jaxon Richardson          =  -0.72      162  |   -0.12 1804 |   -0.61 2281 |   -1.82 1724 |  Alabama
2120  Kam Sanders               =  -0.72      377  |   +1.07  685 |   -1.79 3055 |   -1.09 1667 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2121  Josiah Dotzler            =  -0.72      312  |   +0.02 1659 |   -0.74 2406 |   -3.54 1904 |  South Dakota
2122  Ben Brown                 =  -0.72      176  |   -1.10 2666 |   +0.38 1184 |   +1.14 1464 |  Dartmouth
2123  Bryce Ford                =  -0.72      117  |   +0.35 1315 |   -1.07 2662 |   +6.01 1020 |  Arizona St.
2124  Ryder Bradley             =  -0.72      329  |   +0.49 1166 |   -1.21 2773 |  -15.34 2837 |  Oakland
2125  EJ Smith                  =  -0.73      157  |   +0.42 1245 |   -1.15 2725 |   -8.50 2370 |  Presbyterian
2126  Maurice Vassel            =  -0.73      132  |   -1.08 2644 |   +0.35 1215 |  -16.11 2883 |  N.C. Central
2127  Carey Booth               =  -0.73      408  |   +0.42 1249 |   -1.15 2729 |   +0.60 1523 |  Colorado St.
2128  Neo Avdalas               =  -0.73      100  |   -0.10 1793 |   -0.63 2307 |   +2.31 1363 |  North Carolina
2129  Sami Pissis               =  -0.74      258  |   +0.21 1461 |   -0.94 2569 |   -6.40 2168 |  Alabama A&M
2130  Mier Panoam               =  -0.74      363  |   +0.66 1003 |   -1.40 2895 |   -5.35 2069 |  UT Arlington


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2131  EJ Ryans                  =  -0.74      322  |   +0.37 1297 |   -1.10 2686 |   +2.57 1342 |  South Dakota St.
2132  Caleb Walker              =  -0.74      377  |   +0.28 1391 |   -1.02 2627 |   -0.98 1655 |  Air Force
2133  Noah Otshudi              =  -0.74      402  |   -1.03 2604 |   +0.29 1297 |   +1.99 1389 |  Marshall
2134  Musa Sagnia               =  -0.74      129  |   -0.75 2392 |   +0.01 1625 |   +3.73 1242 |  Virginia Tech
2135  Jaquan Johnson            =  -0.75      203  |   -0.17 1876 |   -0.57 2242 |   +8.10  837 |  Iowa St.
2136  Jayson Peterson           =  -0.75      202  |   -1.15 2698 |   +0.40 1167 |   -7.13 2238 |  UTSA
2137  Will Lovings-Watts        =  -0.75      317  |   +0.64 1020 |   -1.39 2888 |  -11.32 2606 |  Chicago St.
2138  Lance Carr                =  -0.75      251  |   -1.65 2974 |   +0.90  705 |  -15.26 2833 |  ULM
2139  JJ Chaikovsky             =  -0.75      125  |   -0.27 1989 |   -0.48 2130 |   -9.21 2432 |  Long Beach St.
2140  Duce Paschal              =  -0.75      206  |   -0.50 2187 |   -0.25 1894 |   -6.79 2207 |  Indiana St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2141  Chance Puryear            =  -0.75      262  |   +0.53 1125 |   -1.29 2826 |   -6.71 2201 |  Indiana St.
2142  Chancellor Perkins        =  -0.76      107  |   -0.44 2130 |   -0.32 1958 |  -11.19 2592 |  Grambling
2143  LJ Wells                  =  -0.76       97  |   -0.00 1687 |   -0.76 2421 |   -2.33 1787 |  Louisville
2144  Drew Steffe               =  -0.76      336  |   -0.18 1892 |   -0.58 2247 |   -6.02 2136 |  Buffalo
2145  Mambourou Mara            =  -0.76      215  |   +0.04 1636 |   -0.81 2466 |   +3.02 1308 |  Houston Christian
2146  Aaron Gutman              =  -0.76      265  |   -0.65 2300 |   -0.11 1752 |   -2.83 1832 |  Evansville
2147  Jalen Harper              =  -0.77      130  |   +0.44 1220 |   -1.21 2770 |   +3.47 1268 |  Rhode Island
2148  Noah Mendy                =  -0.77      275  |   -0.59 2254 |   -0.18 1811 |   +0.17 1558 |  FIU
2149  Garrett Shoemaker         =  -0.77      284  |   +1.10  664 |   -1.87 3080 |  -10.12 2510 |  Southeastern La.
2150  Robert Jennings           =  -0.77      139  |   -0.98 2561 |   +0.21 1387 |   +0.52 1532 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2151  DJ Shine                  =  -0.77      295  |   -0.85 2474 |   +0.08 1532 |   -6.22 2151 |  West Florida
2152  Benjamin Thornbrue        =  -0.78      210  |   -0.57 2235 |   -0.21 1853 |   -6.47 2174 |  Bradley
2153  Edwin Daniel              =  -0.78       99  |   -1.55 2927 |   +0.77  807 |   -1.63 1707 |  SFA
2154  George Natsvlishvili      =  -0.78      221  |   +0.31 1359 |   -1.08 2671 |   -9.51 2462 |  Winthrop
2155  Ray Cuevas                =  -0.78      208  |   -2.18 3133 |   +1.41  385 |   -4.90 2031 |  Brown
2156  Isaiah Buckley            =  -0.78      121  |   -0.91 2514 |   +0.13 1466 |  -15.53 2852 |  N.C. Central
2157  Grant Stubblefield        =  -0.78      275  |   -0.70 2344 |   -0.08 1711 |   -9.30 2444 |  Omaha
2158  Isaiah Manning            =  -0.78      199  |   -1.13 2690 |   +0.35 1224 |  -10.03 2500 |  Western Caro.
2159  Vasileious Pourlidas      =  -0.79      196  |   +0.87  840 |   -1.66 3008 |   -2.94 1842 |  N.C. A&T
2160  Vince Dawson III          =  -0.79      310  |   +0.77  924 |   -1.56 2971 |   -6.79 2208 |  Morehead St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2161  Vukasin Todorovic         =  -0.79      115  |   -1.07 2630 |   +0.28 1311 |   -6.62 2193 |  Niagara
2162  Hassan Koureissi          =  -0.79      188  |   -1.68 2990 |   +0.89  706 |   +0.61 1520 |  Fordham
2163  Lureon Walker             =  -0.79      111  |   -0.95 2541 |   +0.16 1436 |  -13.34 2733 |  Monmouth
2164  Jack Medalie              =  -0.79      140  |   -1.05 2623 |   +0.26 1329 |  -11.65 2633 |  Stonehill
2165  Sherman Weatherspoon IV   =  -0.79      132  |   -1.15 2701 |   +0.36 1211 |   -3.94 1944 |  Utah Valley
2166  Isaiah Sullivan           =  -0.79      284  |   +0.15 1524 |   -0.94 2567 |   -3.92 1941 |  Delaware St.
2167  Trey Lewis                =  -0.79      304  |   +0.07 1614 |   -0.86 2505 |   -8.76 2396 |  Ball St.
2168  Brandon Stores Jr.        =  -0.80      286  |   -1.33 2811 |   +0.54 1024 |  -11.57 2625 |  NJIT
2169  Erik Taylor               =  -0.80      245  |   -0.24 1945 |   -0.56 2219 |   -6.54 2180 |  Presbyterian
2170  Josiah LeGree             =  -0.80      160  |   +0.30 1372 |   -1.10 2684 |   -8.48 2369 |  UTSA


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2171  Justin Burns              =  -0.80      146  |   -0.44 2131 |   -0.36 2002 |   -0.12 1584 |  Drake
2172  Iverson King              =  -0.80      169  |   -0.10 1785 |   -0.71 2376 |   -7.46 2272 |  Presbyterian
2173  Amare Hereford            =  -0.80      357  |   +0.27 1402 |   -1.08 2669 |  -13.10 2722 |  Milwaukee
2174  Deke Thompson             =  -0.81      271  |   -0.54 2216 |   -0.27 1908 |  -10.90 2575 |  Omaha
2175  Deshaun Jackson Jr.       =  -0.81      297  |   -1.09 2659 |   +0.28 1301 |   -6.59 2187 |  South Carolina St.
2176  Anderson Diaz             =  -0.81      172  |   -0.50 2185 |   -0.31 1951 |   -2.59 1813 |  Alabama
2177  Augusto Cassia            =  -0.82      222  |   -1.96 3091 |   +1.15  534 |   +3.23 1292 |  UTEP
2178  Mateen Rafiq              =  -0.82      219  |   -0.23 1932 |   -0.59 2262 |   -0.63 1623 |  Cornell
2179  Alessandro Perotti        =  -0.82      189  |   -1.12 2686 |   +0.30 1274 |   -8.68 2390 |  USC Upstate
2180  Jack Whitbourn            =  -0.82      216  |   +0.12 1545 |   -0.95 2570 |   +1.42 1438 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2181  Zyree Collins             =  -0.82      373  |   -1.08 2646 |   +0.26 1327 |   -7.61 2288 |  Austin Peay
2182  Cole Scherer              =  -0.82      243  |   -1.11 2671 |   +0.28 1300 |  -11.70 2637 |  Eastern Wash.
2183  Christian Green           =  -0.83      200  |   -0.42 2117 |   -0.41 2065 |   -1.67 1711 |  SFA
2184  Jackson Crawford          =  -0.83      312  |   -0.18 1890 |   -0.64 2321 |   -3.43 1888 |  Charleston So.
2185  Dre Kindell               =  -0.83      365  |   +0.50 1154 |   -1.33 2851 |   -0.75 1634 |  Drake
2186  Josiah Sabino             =  -0.83      400  |   -0.28 1990 |   -0.56 2216 |   -4.40 1985 |  Manhattan
2187  David Bolden              =  -0.83      454  |   -1.33 2809 |   +0.50 1070 |  -10.84 2569 |  NJIT
2188  Mason Watkins             =  -0.83      305  |   -1.23 2747 |   +0.40 1170 |   -6.45 2170 |  North Florida
2189  Andrew Alia               =  -0.83      300  |   +0.35 1310 |   -1.19 2757 |   -1.35 1685 |  Drake
2190  Samuel Obenjo             =  -0.84      257  |   -0.71 2353 |   -0.12 1765 |  -12.78 2699 |  Robert Morris


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2191  Brady Shoulders           =  -0.84      375  |   -0.27 1985 |   -0.56 2224 |   -8.98 2415 |  Mercer
2192  Jaevian Alston            =  -0.84      120  |   -0.07 1756 |   -0.76 2428 |   -8.25 2350 |  Coastal Carolina
2193  Thomas Allard             =  -0.84      337  |   +0.40 1265 |   -1.25 2796 |   +3.34 1283 |  Penn St.
2194  Hudson Ward               =  -0.85      236  |   +0.59 1072 |   -1.43 2907 |   -5.31 2068 |  Idaho
2195  Nick Coval                =  -0.85      111  |   -1.48 2881 |   +0.63  954 |   +2.54 1347 |  Davidson
2196  Evan Ramsey               =  -0.85      195  |   -0.36 2058 |   -0.49 2156 |   -7.56 2285 |  Wofford
2197  Dalen Davis               =  -0.85      152  |   -1.51 2905 |   +0.66  923 |   -5.54 2091 |  Princeton
2198  Rickey Bradley            =  -0.85      281  |   -0.80 2419 |   -0.05 1690 |   -1.73 1720 |  VMI
2199  Binael Basil              =  -0.85      163  |   -1.36 2818 |   +0.50 1067 |   -9.35 2448 |  A&M-Corpus Christi
2200  Myles Mayfield            =  -0.86      356  |   -0.41 2111 |   -0.45 2109 |   -8.66 2386 |  UNC Asheville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2201  Xavier Thomas             =  -0.86      300  |   -1.92 3071 |   +1.06  602 |   -8.67 2389 |  Saint Peter's
2202  Jeremiah Quigley          =  -0.86      366  |   -0.10 1791 |   -0.76 2419 |   -2.25 1775 |  Binghamton
2203  Noah Treadwell            =  -0.86      261  |   -1.16 2712 |   +0.30 1280 |   -7.83 2316 |  South Carolina St.
2204  CJ Jones                  =  -0.86      372  |   -1.36 2821 |   +0.49 1078 |   +1.29 1448 |  Pacific
2205  Hayden Johns              =  -0.86      195  |   -0.75 2386 |   -0.12 1755 |   -6.53 2179 |  Vermont
2206  Eli Greenberg             =  -0.87      218  |   -1.26 2768 |   +0.39 1172 |  -11.52 2623 |  Stonehill
2207  Deuce Jones               =  -0.87      322  |   -0.01 1691 |   -0.86 2511 |   -2.43 1794 |  UAB
2208  Gabe Cupps                =  -0.87      252  |   -0.46 2154 |   -0.41 2060 |   +2.06 1383 |  UIC
2209  Victor Okojie             =  -0.87      411  |   -0.37 2076 |   -0.50 2164 |   -3.43 1889 |  UMass Lowell
2210  Kelvin Odih               =  -0.87      169  |   -0.51 2196 |   -0.36 1997 |   -0.36 1607 |  Fordham


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2211  Kole Hanson               =  -0.87      254  |   -1.14 2695 |   +0.26 1326 |  -11.82 2649 |  Holy Cross
2212  Ian Imegwu                =  -0.87      111  |   -0.41 2114 |   -0.46 2123 |   -3.58 1907 |  Cornell
2213  Bastien Rieber            =  -0.88      376  |   +0.07 1607 |   -0.95 2574 |   -5.52 2088 |  Niagara
2214  Kosy Akametu              =  -0.88      124  |   -0.74 2376 |   -0.14 1781 |   -9.36 2453 |  Iona
2215  John Broom                =  -0.88      349  |   +1.53  419 |   -2.41 3166 |   -0.99 1658 |  Vermont
2216  Josh Ojianwuna            =  -0.88      116  |   -0.11 1798 |   -0.77 2432 |   +1.49 1429 |  Ohio St.
2217  Bobby Crawford Jr         =  -0.89      181  |   -0.41 2109 |   -0.48 2133 |   -6.61 2191 |  UTRGV
2218  Alex Doyle                =  -0.89      207  |   +0.45 1214 |   -1.33 2854 |  -16.04 2874 |  Stetson
2219  Mike Williams III         =  -0.89      101  |   -1.02 2599 |   +0.14 1459 |   -1.21 1675 |  Tulsa
2220  Maleek Arington           =  -0.89      199  |   -0.44 2126 |   -0.45 2112 |   +6.67  951 |  Seattle U


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2221  Kilian Brockhoff          =  -0.89      136  |   -1.02 2588 |   +0.13 1470 |   -4.40 1987 |  Eastern Mich.
2222  Kendrick De Luna          =  -0.89      186  |   -1.05 2618 |   +0.16 1433 |   -1.70 1717 |  Cal St. Fullerton
2223  John Squire               =  -0.89      313  |   -0.65 2297 |   -0.24 1883 |   -4.89 2028 |  New Hampshire
2224  Julius Clark              =  -0.89      131  |   -1.20 2735 |   +0.31 1264 |  -12.57 2688 |  North Ala.
2225  Filip Brankovic           =  -0.89      132  |   -1.16 2707 |   +0.27 1321 |   +4.56 1161 |  High Point
2226  Brian Amuneke             =  -0.89      352  |   +1.19  612 |   -2.09 3133 |   -2.03 1754 |  Fresno St.
2227  Braden Housley            =  -0.90      242  |   -0.17 1875 |   -0.73 2391 |   -3.62 1914 |  Utah Valley
2228  Ty Davis                  =  -0.90      268  |   +0.58 1078 |   -1.48 2936 |   -4.03 1951 |  Samford
2229  Regimantas Ciunys         =  -0.90      122  |   -1.48 2886 |   +0.58  982 |  -11.84 2651 |  UMBC
2230  Lucas Hobin               =  -0.90      334  |   +0.31 1351 |   -1.21 2775 |   -1.05 1664 |  Air Force


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2231  Jake Blackburn            =  -0.90      134  |   -0.36 2060 |   -0.54 2202 |   -4.01 1949 |  Binghamton
2232  Ivan Juric                =  -0.90      327  |   +0.19 1475 |   -1.10 2682 |   +0.68 1513 |  Penn St.
2233  Tony Duckett              =  -0.91      274  |   -0.09 1776 |   -0.82 2477 |   -4.24 1973 |  UC Riverside
2234  Javion Guy-King           =  -0.91      194  |   -1.04 2610 |   +0.13 1468 |   -6.38 2163 |  Ball St.
2235  Alessio Calamita          =  -0.91      177  |   -0.57 2237 |   -0.34 1982 |   -7.49 2277 |  Indiana St.
2236  Isaiah Rogers             =  -0.91      143  |   -0.64 2290 |   -0.27 1913 |   +3.33 1284 |  Stanford
2237  Brandon Hall              =  -0.92      107  |   +0.01 1674 |   -0.92 2561 |   -0.63 1625 |  Duquesne
2238  ND Okafor                 =  -0.92      155  |   -1.27 2775 |   +0.36 1210 |   +3.57 1255 |  Mississippi St.
2239  Demari Williams           =  -0.92      107  |   +0.11 1561 |   -1.02 2633 |   -8.48 2368 |  UTSA
2240  Matthew Zobrist           =  -0.92      175  |   +0.20 1467 |   -1.12 2697 |   -3.32 1877 |  Belmont


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2241  Jaiden Haynes             =  -0.92      356  |   -0.51 2191 |   -0.41 2068 |   -6.69 2199 |  Youngstown St.
2242  Afan Trnka                =  -0.92      230  |   -1.28 2778 |   +0.36 1213 |   -9.05 2420 |  Southern Ind.
2243  Kevin de Kovachich        =  -0.92      117  |   -0.72 2360 |   -0.20 1839 |   -6.47 2175 |  Middle Tenn.
2244  Dylan Sanders             =  -0.93      209  |   -0.03 1714 |   -0.90 2542 |  -14.25 2787 |  Southern Utah
2245  Kyler D'Augustino         =  -0.93      141  |   -1.12 2685 |   +0.19 1397 |   -2.14 1765 |  Ohio
2246  Jayden Teat               =  -0.93      265  |   -0.52 2199 |   -0.41 2070 |  -10.69 2551 |  Le Moyne
2247  Chris Komin               =  -0.93      312  |   +0.81  893 |   -1.74 3034 |  -10.75 2558 |  Northern Ariz.
2248  Christopher Parker        =  -0.93      187  |   -2.31 3150 |   +1.37  402 |   -8.93 2412 |  South Carolina St.
2249  Eli DeLaurier             =  -0.93      168  |   -0.08 1765 |   -0.85 2502 |   -4.83 2023 |  East Carolina
2250  Lionel Larvadain          =  -0.93      157  |   -1.69 2996 |   +0.76  822 |  -21.15 3061 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2251  Jack Smiley               =  -0.94      294  |   +0.00 1684 |   -0.94 2568 |   -1.98 1744 |  Belmont
2252  Dante Kearse              =  -0.94      251  |   +0.09 1582 |   -1.03 2634 |   -7.39 2267 |  Queens (NC)
2253  Belal El Shakery          =  -0.94      135  |   +0.15 1522 |   -1.09 2673 |  -19.34 3002 |  Oakland
2254  Caden Diggs               =  -0.94      120  |   +0.26 1407 |   -1.20 2767 |  -10.05 2503 |  Troy
2255  Louis Bond                =  -0.94      432  |   +1.07  691 |   -2.01 3118 |   -3.69 1922 |  Northeastern
2256  Jordyn Kee                =  -0.94      132  |   -1.10 2662 |   +0.15 1442 |  -11.49 2621 |  Radford
2257  Connor Lyons              =  -0.94      100  |   -1.49 2895 |   +0.55 1009 |  -13.59 2748 |  Bryant
2258  Darius Carr               =  -0.94      122  |   -0.80 2418 |   -0.15 1786 |  -10.15 2514 |  UTRGV
2259  Raúl Villar               =  -0.94      267  |   +0.12 1551 |   -1.06 2659 |   -7.21 2247 |  Elon
2260  Zack Parks                =  -0.95      280  |   -0.99 2573 |   +0.05 1585 |   -5.06 2047 |  North Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2261  Shamiere Green            =  -0.95      303  |   -1.54 2918 |   +0.59  976 |   -7.01 2226 |  Lindenwood
2262  Jerimiyah Smith           =  -0.95      139  |   -0.35 2053 |   -0.60 2275 |   -7.47 2274 |  UT Arlington
2263  ArDarius Grayson          =  -0.95      294  |   +0.60 1067 |   -1.55 2968 |  -14.02 2771 |  Weber St.
2264  Carl Parrish              =  -0.95      361  |   +0.07 1613 |   -1.02 2624 |   -6.89 2214 |  Presbyterian
2265  Melakih Cunningham        =  -0.95      232  |   -0.14 1833 |   -0.81 2475 |   -9.61 2471 |  Missouri St.
2266  O'Marion Harvey           =  -0.96      163  |   -0.08 1764 |   -0.88 2526 |  -12.99 2716 |  Monmouth
2267  Easton Reagan             =  -0.96      222  |   -1.66 2979 |   +0.70  882 |   -5.23 2059 |  UC Riverside
2268  Kenneth Francis Jr.       =  -0.96      111  |   +0.31 1360 |   -1.27 2811 |   -5.95 2129 |  Brown
2269  Isaiah Kalala             =  -0.96      117  |   -1.27 2776 |   +0.31 1266 |   -7.21 2246 |  Longwood
2270  Thomas Batties II         =  -0.96      309  |   -1.45 2866 |   +0.49 1083 |   -9.57 2467 |  Harvard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2271  AT Manyuon                =  -0.96      216  |   -0.92 2520 |   -0.04 1676 |  -21.12 3059 |  Jackson St.
2272  Stefan Marjanovic         =  -0.96      122  |   -1.14 2694 |   +0.17 1423 |  -13.78 2757 |  Monmouth
2273  Deuce Drake               =  -0.96      123  |   +0.42 1248 |   -1.38 2882 |   -5.66 2103 |  Temple
2274  Matheo Coffi              =  -0.96      339  |   -0.83 2450 |   -0.13 1775 |  -10.85 2570 |  NJIT
2275  EJ Mosley                 =  -0.97      270  |   -0.12 1813 |   -0.84 2497 |   -5.68 2107 |  Purdue Fort Wayne
2276  Dwayne Wimbley, Jr.       =  -0.97      360  |   -1.51 2910 |   +0.55 1010 |   -0.84 1639 |  Massachusetts
2277  Andrija Radojevic         =  -0.97      124  |   -0.08 1761 |   -0.89 2537 |   -9.88 2486 |  North Dakota
2278  Niko Abusara              =  -0.97      197  |   +0.08 1595 |   -1.05 2650 |   -4.93 2034 |  Dartmouth
2279  Ethan Connery             =  -0.97      238  |   +0.49 1167 |   -1.46 2925 |   -8.75 2395 |  William & Mary
2280  Lenni Kunzewitsch         =  -0.97      214  |   +0.93  804 |   -1.90 3087 |   -5.09 2048 |  South Alabama


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2281  Kenyon Goodin             =  -0.97      363  |   -0.75 2389 |   -0.22 1863 |   -7.30 2259 |  Bellarmine
2282  Isaiah Vick               =  -0.98      271  |   -1.46 2870 |   +0.48 1093 |   -8.40 2362 |  Northwestern St.
2283  Colby Garland             =  -0.98      308  |   -0.49 2174 |   -0.49 2155 |   -1.94 1736 |  Georgia Tech
2284  Joseph Hunter             =  -0.98      142  |   +0.15 1520 |   -1.13 2712 |  -21.40 3066 |  Southern U.
2285  Dalman Alexander          =  -0.98      229  |   -1.38 2831 |   +0.39 1173 |   -8.53 2375 |  Morehead St.
2286  Isaiah Walter             =  -0.98      350  |   -0.08 1768 |   -0.90 2545 |   -4.06 1954 |  UMass Lowell
2287  Dan Mukuna                =  -0.98      251  |   -0.55 2223 |   -0.44 2098 |   -7.83 2315 |  A&M-Corpus Christi
2288  Filip Radaković           =  -0.98      136  |   -1.18 2722 |   +0.19 1395 |   -3.80 1933 |  Lamar University
2289  Dani Pounds               =  -0.98      182  |   -1.72 3006 |   +0.74  837 |   -9.38 2455 |  Louisiana
2290  Jayden Cooper             =  -0.98      214  |   -1.75 3019 |   +0.76  816 |   -3.00 1849 |  ETSU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2291  Zion Sensley              =  -0.99      406  |   -0.40 2098 |   -0.59 2255 |   -1.67 1712 |  LMU (CA)
2292  Vuk Boskovic              =  -0.99      275  |   -2.31 3151 |   +1.32  438 |  -14.10 2777 |  Bethune-Cookman
2293  Jack Riley                =  -0.99      312  |   -0.73 2365 |   -0.26 1902 |  -10.57 2538 |  Western Ill.
2294  Shadrak Lasu              =  -1.00      170  |   -1.34 2816 |   +0.35 1220 |  -10.34 2523 |  Eastern Ky.
2295  Curtis Stinson Jr.        =  -1.00      262  |   -1.36 2824 |   +0.37 1197 |  -11.03 2582 |  Cleveland St.
2296  Bryan Ndjonga             =  -1.00      273  |   -0.97 2560 |   -0.02 1662 |   +2.49 1349 |  Stony Brook
2297  Bencao Vungo              =  -1.00      329  |   -0.95 2540 |   -0.05 1693 |  -17.87 2950 |  Texas Southern
2298  Anthony Parker            =  -1.00      334  |   -1.21 2737 |   +0.21 1388 |   -5.70 2110 |  Delaware St.
2299  Tyler Kropp               =  -1.00      225  |   -1.94 3082 |   +0.94  682 |   -7.67 2297 |  Washington St.
2300  Ore Odutayo               =  -1.00      287  |   -1.30 2787 |   +0.29 1287 |   -1.95 1739 |  Iona


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2301  Dylan Faulkner            =  -1.00      334  |   +0.38 1281 |   -1.39 2885 |   -0.74 1632 |  Clemson
2302  Donovan Hunter            =  -1.01      193  |   +0.11 1557 |   -1.12 2695 |  -12.91 2710 |  Southern Ind.
2303  Yaniel Rivera             =  -1.01      268  |   -0.96 2551 |   -0.04 1677 |   -6.21 2149 |  Abilene Christian
2304  Eli Pippins               =  -1.01      296  |   -0.82 2445 |   -0.19 1824 |  -22.41 3084 |  Mississippi Val.
2305  Alex Kazanecki            =  -1.01      122  |   -0.68 2329 |   -0.33 1969 |   -6.23 2152 |  Delaware
2306  Cooper Kesler             =  -1.01      354  |   -0.40 2092 |   -0.62 2295 |   -6.66 2197 |  Lafayette
2307  DeVontes Cobbs            =  -1.01      111  |   -0.10 1787 |   -0.91 2556 |  -10.02 2499 |  Alabama A&M
2308  Ryan Curry                =  -1.01      387  |   -0.05 1726 |   -0.97 2589 |   -6.17 2147 |  Army West Point
2309  Cam Gillus                =  -1.02      429  |   -1.68 2988 |   +0.66  917 |   -2.13 1763 |  Howard
2310  Carson Vis                =  -1.02      348  |   +0.15 1521 |   -1.17 2741 |   -8.77 2397 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2311  Sean Stewart              =  -1.02      125  |   -0.52 2197 |   -0.51 2171 |   +1.89 1398 |  Oregon
2312  RJ Taylor                 =  -1.02      275  |   +0.11 1563 |   -1.13 2711 |  -16.90 2920 |  Oakland
2313  Tarris Bouie              =  -1.02      101  |   -0.86 2481 |   -0.17 1799 |   -2.01 1752 |  Alabama
2314  Thiago Sucatzky           =  -1.03      289  |   +0.43 1239 |   -1.45 2918 |  -18.35 2969 |  Stetson
2315  Eric Mejia                =  -1.03      126  |   -0.80 2424 |   -0.22 1862 |   -6.97 2224 |  Fairfield
2316  Alec Squires              =  -1.03      171  |   -0.32 2033 |   -0.71 2379 |   +1.12 1466 |  South Dakota St.
2317  Edouard Benoit            =  -1.03      246  |   +0.15 1523 |   -1.18 2747 |   -4.12 1960 |  Lehigh
2318  Ante Beljan               =  -1.03      150  |   +0.41 1253 |   -1.44 2913 |   -8.45 2365 |  UNC Greensboro
2319  Roger Fabrega Urpina      =  -1.03      370  |   +0.00 1680 |   -1.03 2638 |   -1.51 1694 |  Fresno St.
2320  Jaylan Ouwinga            =  -1.04      377  |   -0.56 2232 |   -0.48 2135 |   -3.59 1910 |  Toledo


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2321  Cameron Ward              =  -1.04      220  |   -0.04 1722 |   -1.00 2609 |   +5.27 1095 |  Michigan St.
2322  Rashaan Mbemba            =  -1.04      217  |   -0.26 1973 |   -0.78 2441 |   -3.33 1879 |  Colorado St.
2323  Luke Flynn                =  -1.04      190  |   +0.15 1527 |   -1.19 2761 |  -11.82 2648 |  Wofford
2324  Mason Nicholson           =  -1.05      154  |   -0.31 2025 |   -0.74 2399 |   -6.15 2145 |  Georgia St.
2325  Rylan Parsley             =  -1.05      125  |   -0.60 2258 |   -0.46 2118 |   -5.72 2111 |  Fresno St.
2326  Hunter Carter             =  -1.05      187  |   -1.07 2636 |   +0.02 1617 |  -11.32 2605 |  Nicholls
2327  Gabriel Ferreira          =  -1.05      162  |   -1.06 2628 |   +0.01 1632 |  -12.88 2708 |  Radford
2328  Yuto Yamanouchi-Williams  =  -1.06      166  |   -1.38 2834 |   +0.33 1246 |  -11.85 2652 |  Southern Ind.
2329  Andrej Shoshkikj          =  -1.06      210  |   -0.04 1719 |   -1.02 2628 |   +2.40 1357 |  South Fla.
2330  Timeo Pons                =  -1.06      238  |   +0.64 1021 |   -1.70 3024 |   -6.65 2195 |  Abilene Christian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2331  Adrian Petkovic           =  -1.06      123  |   -0.93 2532 |   -0.13 1768 |   -6.80 2209 |  Drexel
2332  Drew Haffner              =  -1.06      152  |   -0.09 1773 |   -0.97 2592 |   -7.53 2282 |  Abilene Christian
2333  Eltramon Smith            =  -1.06      385  |   -0.16 1858 |   -0.90 2548 |   -4.49 1993 |  Ga. Southern
2334  Ian Smikle                =  -1.06      151  |   +0.08 1600 |   -1.14 2721 |  -12.16 2666 |  UNI
2335  Jacob Furphy              =  -1.06      119  |   -0.40 2096 |   -0.67 2343 |   +0.51 1535 |  Boston College
2336  Jadin Collins-Roberts     =  -1.06      301  |   -1.78 3027 |   +0.72  854 |   -5.81 2122 |  Marist
2337  Anthony Finkley           =  -1.07      267  |   -0.58 2242 |   -0.49 2153 |   -4.85 2025 |  La Salle
2338  Jamese Jordan             =  -1.07      149  |   -0.95 2543 |   -0.12 1757 |  -16.07 2879 |  Norfolk St.
2339  Chuck Hare                =  -1.07      188  |   -0.47 2159 |   -0.60 2272 |  -14.05 2775 |  Holy Cross
2340  De'Vion Lavergne          =  -1.07      267  |   -1.47 2879 |   +0.40 1161 |   -7.79 2308 |  Louisiana


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2341  Max Iversen               =  -1.07      414  |   +1.13  641 |   -2.20 3149 |   -6.74 2203 |  North Dakota St.
2342  TRE.BLASSINGAME           =  -1.07      214  |   -1.09 2647 |   +0.01 1623 |   -8.48 2367 |  William & Mary
2343  Jack Collins              =  -1.07      389  |   -1.59 2941 |   +0.52 1046 |  -11.21 2594 |  Monmouth
2344  Will Shortt               =  -1.08      181  |   -0.62 2277 |   -0.46 2119 |   -9.95 2493 |  Northern Ky.
2345  Miles Mitchell            =  -1.08      106  |   -1.83 3044 |   +0.75  827 |  -16.61 2900 |  Norfolk St.
2346  David Wilson              =  -1.08      185  |   -1.17 2717 |   +0.09 1515 |   -9.30 2443 |  SIUE
2347  Chris Walker              =  -1.08      306  |   -1.03 2609 |   -0.05 1691 |  -15.00 2821 |  Norfolk St.
2348  Davion Cunningham         =  -1.09      119  |   -0.06 1745 |   -1.02 2631 |  -10.63 2543 |  Morehead St.
2349  Robert Davis Jr.          =  -1.09      293  |   +0.51 1148 |   -1.59 2986 |   -8.03 2330 |  Troy
2350  Seifeldin Hendawy         =  -1.09      336  |   -0.05 1732 |   -1.04 2643 |  -10.60 2541 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2351  Rich Barron               =  -1.09      151  |   -0.86 2480 |   -0.24 1879 |   -9.37 2454 |  Toledo
2352  Ryan Bewley               =  -1.10      195  |   -1.07 2634 |   -0.03 1666 |  -14.78 2810 |  LIU
2353  Alexander Lesburt Jr.     =  -1.10      361  |   -0.80 2426 |   -0.30 1933 |   -5.59 2098 |  Merrimack
2354  Jordan Brathwaite         =  -1.10      297  |   -0.96 2547 |   -0.14 1784 |   -8.63 2383 |  Yale
2355  Isaiah Kerr               =  -1.10      114  |   +0.16 1509 |   -1.26 2807 |   -5.16 2056 |  Hawaii
2356  Mathok Majok              =  -1.11      128  |   -0.51 2194 |   -0.59 2266 |   -9.22 2434 |  Charleston So.
2357  Thomas Zorbas             =  -1.11      134  |   -0.68 2330 |   -0.42 2080 |  -11.82 2650 |  Oral Roberts
2358  Cam McDaniels             =  -1.11      210  |   +0.02 1655 |   -1.13 2714 |   +3.42 1276 |  UTEP
2359  Tanner Thomas             =  -1.11      288  |   -0.73 2368 |   -0.38 2020 |   -8.85 2403 |  Hofstra
2360  Max Frazier               =  -1.11      320  |   -1.44 2863 |   +0.33 1240 |   -9.48 2461 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2361  Tristan Gross             =  -1.11      320  |   -1.60 2951 |   +0.49 1079 |   -8.87 2404 |  Radford
2362  Cameron Love              =  -1.11      142  |   +0.20 1466 |   -1.32 2845 |   -2.76 1829 |  Kansas City
2363  Steele Venters            =  -1.11      278  |   +0.62 1044 |   -1.73 3033 |   -0.67 1628 |  Washington
2364  Malachi Johnson           =  -1.12      305  |   -0.89 2504 |   -0.22 1867 |  -12.45 2680 |  Idaho St.
2365  Devin Brown               =  -1.12      153  |   -1.54 2922 |   +0.43 1140 |  -12.01 2659 |  Alabama A&M
2366  Zavier Fitch              =  -1.12      225  |   -0.50 2188 |   -0.61 2291 |  -11.43 2616 |  UNC Greensboro
2367  Tyler Thompson            =  -1.12      264  |   -0.86 2478 |   -0.26 1904 |  -11.69 2636 |  Montana
2368  JJ Gray                   =  -1.12      189  |   +0.29 1378 |   -1.41 2897 |  -11.36 2610 |  Long Beach St.
2369  D'Aundre Samuels          =  -1.12      233  |   -0.22 1927 |   -0.90 2546 |   +1.70 1413 |  Houston Christian
2370  Nehemiah Turner           =  -1.12      154  |   -0.74 2379 |   -0.38 2022 |  -16.10 2882 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2371  Truman Claytor IV         =  -1.12      477  |   -1.38 2836 |   +0.26 1330 |   -4.39 1984 |  Ga. Southern
2372  Dennis Evans              =  -1.12      168  |   -1.24 2755 |   +0.11 1482 |   +8.30  820 |  Oregon St.
2373  Nate Guerengomba          =  -1.12      173  |   +0.19 1486 |   -1.31 2839 |  -15.45 2848 |  Quinnipiac
2374  Jae'Coby Osborne          =  -1.13      299  |   -0.93 2529 |   -0.19 1833 |   -7.88 2320 |  New Mexico St.
2375  David Simon               =  -1.13      150  |   -0.66 2312 |   -0.46 2124 |  -16.06 2876 |  West Ga.
2376  Ray Adams                 =  -1.13      125  |   -0.15 1843 |   -0.98 2598 |   +2.95 1312 |  Seattle U
2377  Karmani Gregory           =  -1.13      304  |   -1.45 2867 |   +0.32 1254 |   -5.27 2064 |  Indiana St.
2378  Ethan Duncan              =  -1.13      222  |   -0.37 2068 |   -0.77 2429 |   -5.91 2127 |  California Baptist
2379  Alec Anigbata             =  -1.13      327  |   -1.28 2779 |   +0.15 1446 |   -1.18 1674 |  Utah
2380  Alex Bruskotter           =  -1.13      162  |   -1.16 2708 |   +0.03 1606 |  -14.15 2782 |  Cleveland St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2381  Ja'Corey Lipkins          =  -1.13      270  |   -0.88 2493 |   -0.26 1899 |   -9.28 2441 |  UNC Asheville
2382  Narit Chotikavanic        =  -1.14      254  |   -0.36 2057 |   -0.78 2438 |   -0.60 1621 |  SFA
2383  Brandin Cummings          =  -1.14      142  |   +0.29 1381 |   -1.42 2903 |   -7.25 2252 |  Memphis
2384  Casmir Chavis             =  -1.14      354  |   -1.85 3051 |   +0.71  865 |   -1.02 1660 |  North Texas
2385  Caleb Zhu                 =  -1.14      135  |   -1.18 2723 |   +0.04 1593 |   -9.28 2439 |  Elon
2386  SAM.SIMMONS               =  -1.14      122  |   -0.18 1891 |   -0.96 2582 |   -6.62 2192 |  Richmond
2387  Antoine Almuttar          =  -1.14      266  |   -0.49 2177 |   -0.65 2327 |   -9.58 2468 |  Northwestern St.
2388  Isaiah Brown              =  -1.15      113  |   +0.04 1646 |   -1.18 2754 |  -13.99 2770 |  North Florida
2389  Harrison Pickett          =  -1.15      121  |   -1.55 2926 |   +0.40 1162 |  -34.91 3196 |  Ark.-Pine Bluff
2390  Bishop Boswell            =  -1.15      236  |   -0.71 2350 |   -0.44 2102 |   -2.53 1802 |  Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2391  Kaan Onat                 =  -1.15      173  |   -1.03 2607 |   -0.12 1759 |   -4.11 1958 |  UT Martin
2392  Rickey Paulding III       =  -1.15      123  |   -1.18 2721 |   +0.03 1603 |   -9.14 2425 |  Drexel
2393  Stephen Osei              =  -1.15      115  |   -0.84 2459 |   -0.31 1941 |  -18.06 2956 |  Monmouth
2394  Saxton Simley             =  -1.15      162  |   -0.82 2448 |   -0.33 1972 |   -4.92 2033 |  N.C. A&T
2395  Miles Goodman             =  -1.15      123  |   -0.22 1925 |   -0.94 2566 |   -9.22 2433 |  UT Arlington
2396  Quincy Allen              =  -1.15      283  |   +0.10 1565 |   -1.26 2803 |  -11.06 2583 |  Southeastern La.
2397  Josh Holloway             =  -1.16      146  |   -0.68 2323 |   -0.48 2137 |   -7.75 2304 |  Memphis
2398  Jalen Haynes              =  -1.16      162  |   -0.09 1780 |   -1.07 2661 |   -1.47 1691 |  Dayton
2399  Jalyke Gaines-Wyatt       =  -1.16      419  |   -0.38 2086 |   -0.78 2440 |   -7.62 2291 |  Southern Miss.
2400  Langston Hackworth        =  -1.17      109  |   -0.47 2162 |   -0.69 2359 |  -13.23 2728 |  Presbyterian


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2401  Ronald Jessamy            =  -1.17      150  |   -0.75 2383 |   -0.42 2077 |   +5.86 1040 |  Texas St.
2402  Mike White                =  -1.17      198  |   +0.23 1443 |   -1.39 2891 |  -17.81 2947 |  ULM
2403  Kaiden Myers              =  -1.17      105  |   +0.00 1685 |   -1.17 2742 |   -5.94 2128 |  Rice
2404  RJ Smith                  =  -1.18      173  |   -1.57 2936 |   +0.40 1168 |   -7.90 2322 |  La Salle
2405  Manasseh Stackhouse       =  -1.18      220  |   -0.62 2280 |   -0.55 2214 |   -3.96 1946 |  IU Indy
2406  Peter Da Cruz             =  -1.18      180  |   -1.83 3043 |   +0.65  933 |  -10.90 2573 |  Hampton
2407  Jayden Thomas             =  -1.18      185  |   -0.64 2286 |   -0.55 2208 |  -16.66 2908 |  UIW
2408  Kenyon Aguino             =  -1.19      130  |   -1.20 2734 |   +0.02 1620 |  -14.13 2780 |  Montana
2409  Duran Parish              =  -1.19       97  |   -1.76 3023 |   +0.58  987 |  -25.94 3144 |  Southern U.
2410  Carson Schwieger          =  -1.19      173  |   -0.80 2417 |   -0.39 2044 |   -1.87 1730 |  Tulane


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2411  Hunter Vaughn             =  -1.19      175  |   -1.18 2725 |   -0.01 1651 |   -9.14 2426 |  Western Ill.
2412  Max Langenfeld            =  -1.20      265  |   -0.16 1860 |   -1.03 2639 |   -3.30 1874 |  Evansville
2413  Kingston McKoy            =  -1.20      283  |   -0.81 2430 |   -0.39 2031 |   -5.52 2087 |  Colgate
2414  Landyn Colyer             =  -1.20      218  |   -1.46 2874 |   +0.26 1328 |   -6.40 2167 |  Middle Tenn.
2415  Aleix Sempere             =  -1.20      208  |   -0.67 2314 |   -0.54 2193 |  -14.25 2786 |  West Ga.
2416  MJ Russell                =  -1.20      211  |   -0.68 2326 |   -0.52 2179 |   -2.39 1790 |  SFA
2417  Joe Hurlburt              =  -1.20      283  |   +0.06 1620 |   -1.26 2806 |  -10.50 2533 |  The Citadel
2418  David Fuchs               =  -1.20      211  |   -1.17 2719 |   -0.03 1667 |   -4.37 1978 |  Clemson
2419  Kerrington Kiel           =  -1.21      326  |   -0.07 1747 |   -1.14 2724 |   -6.96 2222 |  Troy
2420  Hunter Te Ratana          =  -1.21      192  |   -1.13 2689 |   -0.09 1715 |  -18.16 2962 |  Mercyhurst


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2421  Jonny Jordan Jr.          =  -1.21      280  |   -0.56 2228 |   -0.66 2336 |  -11.12 2588 |  Omaha
2422  Gage Howard               =  -1.22      144  |   -0.85 2475 |   -0.36 2005 |  -13.95 2767 |  Loyola Maryland
2423  Jaelon Germany            =  -1.22      336  |   -0.92 2517 |   -0.30 1937 |  -11.65 2632 |  Holy Cross
2424  Carter Hopoi              =  -1.22      283  |   -1.11 2679 |   -0.11 1744 |   +1.42 1437 |  Valparaiso
2425  Jahni Summers             =  -1.22      337  |   -0.65 2298 |   -0.57 2234 |   -3.29 1873 |  South Dakota
2426  Samuel Dada               =  -1.22      177  |   +0.08 1588 |   -1.31 2837 |  -12.20 2670 |  Western Caro.
2427  Phillip Tillman           =  -1.22      368  |   -1.16 2710 |   -0.06 1699 |  -16.62 2902 |  ULM
2428  Bukky Oboye               =  -1.23      206  |   +0.26 1406 |   -1.49 2937 |   +4.35 1182 |  Auburn
2429  Kyle Marshall             =  -1.23      119  |   -0.81 2438 |   -0.42 2073 |  -17.37 2931 |  Bucknell
2430  Michael Montano           =  -1.23      130  |   -0.33 2041 |   -0.90 2547 |  -15.93 2868 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2431  Sebastian Hartmann        =  -1.23      279  |   -0.84 2458 |   -0.39 2042 |   -2.04 1757 |  Kansas City
2432  Hayden Wood               =  -1.23      266  |   +0.14 1532 |   -1.37 2880 |  -14.52 2797 |  Jacksonville
2433  Sidi Gueye                =  -1.23      153  |   +0.46 1191 |   -1.70 3020 |   -1.83 1727 |  Santa Clara
2434  Trevion LaBeaux           =  -1.23      184  |   +0.12 1549 |   -1.35 2864 |   -3.51 1899 |  Western Ky.
2435  Clayton Everett, Jr       =  -1.23      138  |   -1.64 2969 |   +0.40 1159 |  -12.13 2665 |  South Carolina St.
2436  Kaleb Siler               =  -1.24      206  |   -1.15 2700 |   -0.09 1718 |   -6.03 2138 |  Middle Tenn.
2437  Xander Wedlow             =  -1.24      146  |   -1.49 2896 |   +0.26 1336 |  -18.90 2995 |  Texas Southern
2438  Gerlouis Tokody           =  -1.24      119  |   -1.88 3063 |   +0.65  938 |  -24.94 3125 |  UMES
2439  Jordan Gabriel            =  -1.24      225  |   -0.97 2552 |   -0.27 1911 |   -6.57 2184 |  Marist
2440  Stef van Bussel           =  -1.24      226  |   -0.88 2499 |   -0.36 2004 |   -5.38 2076 |  South Dakota


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2441  Martins Kilups            =  -1.25      143  |   +0.21 1457 |   -1.46 2920 |  -12.37 2672 |  Oral Roberts
2442  Yanis Ndjonga             =  -1.25      299  |   -0.66 2311 |   -0.58 2252 |  -10.15 2515 |  Southeastern La.
2443  Kjay Bradley              =  -1.25      293  |   -0.93 2533 |   -0.32 1957 |   -0.28 1596 |  CSU Bakersfield
2444  Andre Mills               =  -1.25      252  |   -0.37 2071 |   -0.88 2533 |   +1.10 1470 |  Maryland
2445  Kevin Kearney             =  -1.25      133  |   -0.44 2127 |   -0.82 2476 |  -12.87 2707 |  Manhattan
2446  SIMMMARTEN.SAADI          =  -1.26      150  |   +0.19 1482 |   -1.45 2915 |  -11.28 2601 |  Central Ark.
2447  Josh Akpovwa              =  -1.26      126  |   -1.62 2961 |   +0.37 1195 |  -24.79 3122 |  Texas Southern
2448  Josh Baldwin              =  -1.26      245  |   -0.24 1948 |   -1.02 2626 |   -9.51 2463 |  William & Mary
2449  Mark Brown                =  -1.26      319  |   -0.03 1711 |   -1.23 2783 |  -10.10 2506 |  Utah Tech
2450  Drew Harris               =  -1.26      302  |   -1.02 2593 |   -0.24 1886 |   -3.72 1926 |  Howard


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2451  Mekhi Connor              =  -1.26      208  |   -1.47 2876 |   +0.21 1386 |  -16.89 2919 |  UIW
2452  Mohamed Diakite           =  -1.26      362  |   +0.30 1371 |   -1.56 2976 |  -10.14 2512 |  East Texas A&M
2453  Alex Constanza            =  -1.26      171  |   +0.08 1589 |   -1.35 2858 |   -1.75 1723 |  Pepperdine
2454  Najimi George             =  -1.26      125  |   -0.60 2261 |   -0.66 2339 |   -8.53 2374 |  Samford
2455  Jaden Newell              =  -1.27      137  |   +0.09 1585 |   -1.35 2865 |  -22.41 3083 |  Jacksonville
2456  Caden Harris              =  -1.27      213  |   -0.83 2453 |   -0.43 2097 |  -15.46 2849 |  North Ala.
2457  Melvin Bell Jr.           =  -1.27      380  |   +0.65 1015 |   -1.92 3098 |   -7.26 2253 |  North Dakota St.
2458  Sean Blake                =  -1.28      306  |   -1.37 2829 |   +0.10 1508 |   -9.27 2437 |  Ball St.
2459  Richie Rosa               =  -1.28      149  |   -1.32 2804 |   +0.04 1591 |  -18.45 2974 |  Rider
2460  Leo Beath                 =  -1.28      259  |   +0.05 1628 |   -1.33 2855 |   -8.06 2335 |  UC San Diego


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2461  Johann Pautsch            =  -1.28      174  |   -0.19 1898 |   -1.09 2676 |  -13.57 2745 |  Southern Ind.
2462  Gianni Cobb               =  -1.28      283  |   -1.88 3061 |   +0.60  968 |   -7.64 2294 |  SIUE
2463  Larry Hughes II           =  -1.28      249  |   -1.29 2782 |   +0.00 1635 |   -9.79 2481 |  Sacramento St.
2464  Malek Archie              =  -1.29      118  |   -0.85 2468 |   -0.44 2104 |  -18.94 2997 |  Lindenwood
2465  Jalik Dunkley             =  -1.29      281  |   -1.16 2711 |   -0.12 1766 |  -11.93 2656 |  Robert Morris
2466  Ismail Habib              =  -1.29      372  |   -0.96 2546 |   -0.33 1976 |  -14.94 2819 |  UIW
2467  Ryan Abelman              =  -1.29      294  |   +0.88  833 |   -2.17 3145 |  -11.72 2640 |  Northern Ariz.
2468  Treysen Eaglestaff        =  -1.30      200  |   -0.04 1721 |   -1.26 2801 |   -9.44 2458 |  UC San Diego
2469  Babacar Sane              =  -1.30      140  |   -0.25 1958 |   -1.05 2652 |   +3.76 1238 |  St. John's (NY)
2470  Holden Pierre-Louis       =  -1.30      109  |   -1.23 2752 |   -0.07 1704 |  -18.69 2984 |  Quinnipiac


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2471  Sebastian Robinson        =  -1.30      198  |   +0.30 1374 |   -1.59 2988 |  -10.37 2524 |  A&M-Corpus Christi
2472  Jackson Furman            =  -1.30      305  |   -0.38 2088 |   -0.92 2559 |  -10.95 2578 |  Southeastern La.
2473  Christian Henry           =  -1.31      195  |   -0.74 2382 |   -0.56 2223 |   -4.98 2041 |  Kent St.
2474  Travelle Bryson           =  -1.31      162  |   -0.27 1982 |   -1.04 2640 |  -13.13 2723 |  Western Caro.
2475  Misha Bednostin           =  -1.31      127  |   -1.55 2925 |   +0.24 1357 |  -13.31 2732 |  Lafayette
2476  Antonio Shannon           =  -1.31      220  |   -0.19 1899 |   -1.12 2699 |   -8.61 2381 |  Grambling
2477  Jose Roberto Tanchyn      =  -1.31      226  |   -1.66 2978 |   +0.35 1226 |   -2.83 1831 |  San Diego
2478  Miikka Muurinen           =  -1.31      218  |   -0.12 1806 |   -1.20 2764 |   +4.62 1150 |  Arkansas
2479  Cam Cole                  =  -1.31      306  |   -1.78 3026 |   +0.47 1108 |   -9.93 2489 |  Navy
2480  Teshaun Steele            =  -1.32      342  |   -1.36 2825 |   +0.05 1582 |   -8.68 2391 |  New Haven


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2481  Ayomi Odetoyinbo          =  -1.32      101  |   -1.50 2901 |   +0.19 1406 |  -13.57 2743 |  Colgate
2482  Courtney Wallace          =  -1.32      263  |   -1.45 2868 |   +0.13 1465 |   -7.94 2323 |  Yale
2483  Collin Kuhl               =  -1.32      194  |   +0.47 1184 |   -1.79 3054 |  -21.71 3072 |  Stetson
2484  Lucas Scroggins           =  -1.32      173  |   -1.09 2649 |   -0.24 1878 |   -0.96 1651 |  UIC
2485  Darryl Simmons II         =  -1.33      105  |   -0.40 2100 |   -0.93 2563 |   -3.35 1882 |  Villanova
2486  Dylan Anderson            =  -1.33      114  |   -0.73 2370 |   -0.59 2263 |  -20.01 3032 |  Northern Ariz.
2487  Nasir Muhammad            =  -1.33      301  |   -1.31 2796 |   -0.02 1661 |   -4.38 1982 |  Delaware St.
2488  Cam Lowe                  =  -1.33      308  |   +1.60  379 |   -2.93 3204 |   -8.50 2371 |  Wofford
2489  Elton Smith               =  -1.33      117  |   -0.74 2372 |   -0.60 2267 |   -8.57 2378 |  ETSU
2490  Rokas Zilys               =  -1.33      185  |   -0.10 1789 |   -1.23 2782 |   -5.12 2050 |  VMI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2491  Robert Cowherd            =  -1.34      229  |   -0.42 2121 |   -0.91 2554 |  -17.46 2936 |  ULM
2492  Camaren Sparrow           =  -1.34      354  |   -1.51 2911 |   +0.18 1414 |  -16.05 2875 |  Coppin St.
2493  Daivion Traylor           =  -1.34      238  |   -0.33 2039 |   -1.01 2618 |  -13.10 2721 |  Western Ill.
2494  Naas Cunningham           =  -1.34      253  |   -0.48 2170 |   -0.86 2510 |   -7.71 2300 |  Jacksonville St.
2495  Mikkel Tyne               =  -1.35      250  |   +0.20 1464 |   -1.55 2969 |   -7.14 2240 |  Buffalo
2496  Gus Etchison              =  -1.35      265  |   +0.11 1555 |   -1.46 2923 |   -5.37 2073 |  IU Indy
2497  Arius Alijosius           =  -1.35      295  |   -1.71 3000 |   +0.36 1205 |  -11.66 2634 |  Holy Cross
2498  Jack Karasinski           =  -1.35      294  |   -0.32 2032 |   -1.03 2637 |   -6.25 2154 |  Northwestern
2499  Magnus Entenmann          =  -1.35      306  |   +0.24 1429 |   -1.59 2987 |  -18.82 2988 |  Stetson
2500  Cameron McNamee           =  -1.35      256  |   +0.62 1047 |   -1.97 3109 |   -3.97 1947 |  Dartmouth


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2501  Junseok Yeo               =  -1.35      226  |   -1.86 3054 |   +0.51 1059 |   +6.75  945 |  Seattle U
2502  Rashaad Davis             =  -1.36      288  |   +0.26 1414 |   -1.61 2991 |  -14.36 2792 |  Southern Utah
2503  Chamberlain Burgess       =  -1.36      244  |   -0.82 2441 |   -0.54 2199 |  -14.60 2801 |  Weber St.
2504  Parby Kabamba             =  -1.36      125  |   -0.25 1962 |   -1.11 2690 |  -12.97 2713 |  Radford
2505  Carson Smith              =  -1.36      112  |   +0.54 1115 |   -1.91 3094 |  -15.40 2842 |  North Dakota St.
2506  Ethan Sage                =  -1.36      212  |   -0.44 2124 |   -0.93 2564 |   -3.07 1858 |  Belmont
2507  Noah Amenhauser           =  -1.37      216  |   +0.38 1286 |   -1.75 3039 |  -10.64 2545 |  Long Beach St.
2508  Ashton Walker             =  -1.37      340  |   -1.52 2914 |   +0.15 1443 |  -12.13 2664 |  Monmouth
2509  Evan Morton               =  -1.37      234  |   -0.81 2434 |   -0.56 2226 |  -11.78 2645 |  UMBC
2510  Rich Brisco               =  -1.37      291  |   -1.10 2667 |   -0.27 1910 |  -16.08 2881 |  Rider


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2511  Brandon Arnold            =  -1.37      132  |   -1.56 2934 |   +0.19 1403 |  -11.19 2590 |  Marist
2512  Taison Chatman            =  -1.38      292  |   -0.41 2116 |   -0.96 2586 |   -2.28 1779 |  Utah
2513  T.J. Caldwell             =  -1.38      246  |   -0.14 1831 |   -1.24 2793 |   -3.88 1938 |  UAB
2514  Makai Kvamme              =  -1.38      356  |   -0.40 2099 |   -0.98 2603 |  -10.78 2562 |  Western Ill.
2515  KJ Garris Jr              =  -1.38      250  |   -0.30 2012 |   -1.09 2672 |  -14.84 2814 |  Robert Morris
2516  Mateo Esmeraldo           =  -1.39      451  |   +0.09 1584 |   -1.48 2933 |   -9.05 2421 |  Lipscomb
2517  Jaylen Cross              =  -1.39      335  |   -0.62 2278 |   -0.77 2431 |   -4.99 2042 |  Coastal Carolina
2518  Reece Hagy                =  -1.40      100  |   -1.00 2581 |   -0.39 2045 |  -11.64 2631 |  IU Indy
2519  Leroy Kelly IV            =  -1.40      302  |   -1.48 2882 |   +0.08 1529 |   -7.16 2242 |  Tarleton St.
2520  DeAndre Lewis             =  -1.40      162  |   -0.65 2301 |   -0.74 2407 |   -9.34 2447 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2521  Derek Edmond              =  -1.40      346  |   -1.80 3031 |   +0.40 1169 |   -9.00 2417 |  USC Upstate
2522  Omer Mayer                =  -1.40      156  |   -2.21 3140 |   +0.82  772 |   -4.10 1957 |  Purdue
2523  Tim Walker                =  -1.40      231  |   -1.75 3018 |   +0.35 1221 |   -9.90 2488 |  New Haven
2524  Alex Cotton               =  -1.40      261  |   -1.64 2967 |   +0.24 1363 |   -4.53 1998 |  Howard
2525  Delyle Williams           =  -1.40      206  |   -0.64 2292 |   -0.76 2423 |  -19.93 3028 |  Jackson St.
2526  Mykolaus Ivanauskas       =  -1.40      138  |   -1.04 2613 |   -0.36 2003 |   -2.84 1834 |  NIU
2527  Samuel Hincapie           =  -1.40      332  |   -0.65 2294 |   -0.75 2417 |   -6.32 2161 |  North Dakota
2528  Ralfs Rudusans            =  -1.40      114  |   -1.10 2670 |   -0.30 1934 |  -10.50 2532 |  Lehigh
2529  Daquan Davis              =  -1.40      395  |   -1.09 2656 |   -0.31 1947 |  -12.70 2693 |  LIU
2530  PJ Farmer                 =  -1.40      214  |   -0.03 1712 |   -1.37 2879 |  -11.44 2619 |  Southeast Mo. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2531  Jamil Miller              =  -1.40      312  |   -0.92 2519 |   -0.48 2146 |  -11.98 2657 |  Eastern Wash.
2532  Thomas Duchamp            =  -1.40      245  |   -1.40 2841 |   -0.01 1649 |  -12.95 2712 |  East Texas A&M
2533  Travis Torain             =  -1.41      348  |   +0.21 1454 |   -1.62 2994 |  -10.47 2530 |  FDU
2534  Makhi Myles               =  -1.41      180  |   +0.44 1232 |   -1.84 3073 |  -20.53 3045 |  Stetson
2535  Trey Moss                 =  -1.42      201  |   +0.10 1568 |   -1.51 2949 |   -7.28 2255 |  La Salle
2536  Miles Klapper             =  -1.42      300  |   +0.09 1575 |   -1.51 2945 |   -5.97 2132 |  Idaho
2537  All Wright                =  -1.42      339  |   -0.47 2160 |   -0.95 2575 |   -2.51 1801 |  LMU (CA)
2538  Noah Collier              =  -1.42      267  |   -0.20 1910 |   -1.22 2779 |   -5.26 2062 |  La Salle
2539  Jordan Cain               =  -1.43      111  |   -1.92 3072 |   +0.49 1077 |  -13.83 2760 |  Western Ill.
2540  Junior Sileu              =  -1.43      106  |   -0.85 2476 |   -0.57 2235 |  -19.68 3018 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2541  Andrew Nagy               =  -1.43      284  |   +0.09 1587 |   -1.51 2950 |   -9.39 2456 |  North Dakota St.
2542  Symon Ghai                =  -1.43      102  |   -0.76 2398 |   -0.67 2342 |  -15.88 2864 |  Northwestern
2543  Thomas Ndong              =  -1.43      111  |   -0.19 1902 |   -1.24 2789 |   -3.33 1878 |  Saint Mary's (CA)
2544  Casey Jones               =  -1.43      138  |   -1.19 2727 |   -0.24 1884 |  -10.38 2525 |  Washington St.
2545  Jean Paul Ndong           =  -1.43      113  |   -0.94 2534 |   -0.50 2161 |  -16.38 2890 |  UMBC
2546  Always Wright             =  -1.44      135  |   +0.02 1656 |   -1.46 2926 |  -11.89 2653 |  UTRGV
2547  Christian Barnes          =  -1.44      114  |   -0.65 2295 |   -0.79 2453 |  -15.57 2854 |  South Carolina St.
2548  N'famara Dabo             =  -1.44      302  |   -1.05 2624 |   -0.39 2035 |   -4.37 1980 |  Brown
2549  Ollie Engen               =  -1.44      511  |   -1.22 2739 |   -0.23 1871 |   -8.07 2337 |  UAlbany
2550  Villiam Garcia Adsten     =  -1.45      153  |   -1.98 3095 |   +0.53 1028 |  -13.35 2734 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2551  Fontaine Williams, Jr.    =  -1.45      332  |   -1.05 2621 |   -0.40 2047 |  -12.59 2689 |  Southeast Mo. St.
2552  Davee Flowers             =  -1.45      166  |   -0.18 1885 |   -1.27 2810 |  -15.63 2857 |  Western Ill.
2553  Chip Brunt                =  -1.45      108  |   -1.42 2847 |   -0.03 1670 |  -23.41 3099 |  Jackson St.
2554  Cian Medley               =  -1.45      405  |   -1.12 2683 |   -0.33 1977 |   -2.69 1819 |  East Carolina
2555  Matar Diop                =  -1.46      108  |   -1.25 2766 |   -0.21 1848 |  -19.62 3015 |  Lindenwood
2556  Jayden Wright             =  -1.46      255  |   -0.76 2399 |   -0.70 2368 |  -16.64 2905 |  Eastern Ill.
2557  Jaden Slaughter           =  -1.46      288  |   -0.50 2184 |   -0.96 2584 |   -7.54 2284 |  Sacred Heart
2558  Jaelyn Lee                =  -1.46      162  |   -0.16 1863 |   -1.30 2832 |  -23.12 3093 |  Prairie View
2559  Max Green                 =  -1.46      273  |   -0.67 2316 |   -0.79 2452 |   -2.57 1808 |  Col. of Charleston
2560  Aidan Braccia             =  -1.46      116  |   -1.07 2637 |   -0.39 2041 |   -5.56 2093 |  San Francisco


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2561  Dylan Rowe                =  -1.47      171  |   -0.33 2040 |   -1.14 2716 |  -12.02 2660 |  Missouri St.
2562  Ace Talbert               =  -1.47      233  |   -0.99 2575 |   -0.47 2127 |  -16.02 2873 |  Gardner-Webb
2563  Jordan Briggs             =  -1.47      185  |   -1.11 2676 |   -0.36 1994 |  -16.67 2909 |  Detroit Mercy
2564  Rashaad Williams          =  -1.47      275  |   -1.07 2632 |   -0.40 2055 |   -5.38 2075 |  Ga. Southern
2565  Ahmed Nedal Abdelrahman   =  -1.47      185  |   -0.04 1716 |   -1.43 2905 |  -20.49 3043 |  Texas Southern
2566  Bo Aldridge               =  -1.47      305  |   +0.24 1432 |   -1.71 3028 |  -11.23 2597 |  East Texas A&M
2567  Christian Jones           =  -1.48      371  |   -0.47 2164 |   -1.00 2612 |   -4.53 1999 |  UMass Lowell
2568  Ethan Greenberg           =  -1.48      196  |   +0.55 1109 |   -2.03 3122 |   -4.86 2026 |  Air Force
2569  Kayden Fish               =  -1.48      132  |   -0.13 1819 |   -1.35 2862 |   -7.13 2236 |  Belmont
2570  Edir Ortiz                =  -1.48      206  |   -0.30 2007 |   -1.18 2753 |   -9.93 2490 |  Purdue Fort Wayne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2571  Oswin Erhunmwunse         =  -1.48      166  |   -0.69 2336 |   -0.79 2448 |   +0.94 1489 |  Creighton
2572  Jalen Kampen              =  -1.48      197  |   -0.30 2018 |   -1.18 2748 |  -10.96 2579 |  Central Mich.
2573  Willan Marie-Anais        =  -1.49      207  |   -0.71 2354 |   -0.77 2434 |   -7.94 2324 |  Abilene Christian
2574  Antoine Shannon           =  -1.49      141  |   -0.99 2569 |   -0.50 2162 |  -15.61 2855 |  Grambling
2575  Patrick McDonough         =  -1.49       99  |   -1.06 2627 |   -0.43 2086 |  -12.19 2669 |  Army West Point
2576  Franck Emmou              =  -1.49      278  |   -0.86 2477 |   -0.63 2309 |   -4.83 2021 |  Tarleton St.
2577  Justin Payne              =  -1.49      109  |   -1.34 2815 |   -0.15 1788 |  -17.98 2953 |  Morehead St.
2578  Malik Johnson             =  -1.49      114  |   -0.47 2156 |   -1.02 2630 |  -17.75 2945 |  Idaho St.
2579  Deshawn Jean-Charles      =  -1.49      200  |   -0.48 2168 |   -1.01 2617 |  -15.04 2823 |  LIU
2580  Jordan Blair              =  -1.49      126  |   -1.98 3094 |   +0.48 1084 |  -14.63 2806 |  Missouri St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2581  Darius Kane               =  -1.50      246  |   -1.24 2758 |   -0.25 1898 |  -17.07 2928 |  N.C. Central
2582  Kam Martin                =  -1.50      359  |   -0.32 2028 |   -1.18 2749 |   -6.89 2216 |  Denver
2583  Ross Candelino            =  -1.50      404  |   +0.09 1576 |   -1.59 2985 |   -3.02 1852 |  Fresno St.
2584  Torrey Brooks Jr          =  -1.50      265  |   -0.60 2257 |   -0.91 2551 |  -11.32 2603 |  Monmouth
2585  John Awoke                =  -1.50      156  |   +0.02 1654 |   -1.53 2958 |  -11.26 2599 |  Morgan St.
2586  Amar Hot                  =  -1.50      130  |   +0.49 1164 |   -2.00 3114 |  -15.10 2828 |  East Texas A&M
2587  Grayson Bennett           =  -1.51       98  |   +0.04 1643 |   -1.55 2967 |   -5.23 2060 |  Arkansas St.
2588  Bobby Cannon              =  -1.51      214  |   -0.76 2400 |   -0.75 2410 |  -27.99 3161 |  Alcorn
2589  Jaden Schutt              =  -1.51      386  |   -1.10 2661 |   -0.42 2072 |   -4.15 1964 |  Kansas St.
2590  Abdou Khadre Kébé         =  -1.51      391  |   -1.23 2751 |   -0.28 1915 |  -12.57 2686 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2591  Matthew Hampton           =  -1.52      312  |   -0.81 2436 |   -0.70 2373 |   +0.10 1563 |  Chattanooga
2592  Justin Menard             =  -1.52      248  |   -0.69 2337 |   -0.82 2481 |   -2.28 1780 |  Colorado St.
2593  Eze Wali                  =  -1.52      240  |   -0.27 1984 |   -1.25 2797 |   -8.37 2360 |  West Florida
2594  Reece Robinson            =  -1.52      181  |   -0.03 1710 |   -1.49 2938 |   -5.57 2094 |  North Texas
2595  Ashton Williamson         =  -1.52      135  |   -0.85 2466 |   -0.67 2348 |  -12.93 2711 |  Purdue Fort Wayne
2596  Trey Perry                =  -1.52      349  |   -0.95 2539 |   -0.57 2243 |   -6.16 2146 |  Coastal Carolina
2597  Assane Mbaye              =  -1.52      156  |   -1.73 3009 |   +0.21 1384 |  -23.60 3104 |  Florida A&M
2598  Davis Kern                =  -1.52      286  |   +0.04 1640 |   -1.57 2979 |   +0.52 1534 |  South Dakota St.
2599  Austin Ball               =  -1.53      212  |   -1.18 2720 |   -0.35 1987 |  -10.90 2574 |  Eastern Ky.
2600  Leandro Gysel             =  -1.53      283  |   -1.32 2805 |   -0.21 1851 |  -11.32 2604 |  Le Moyne


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2601  Gabrielius Bubnys         =  -1.53      121  |   -0.77 2405 |   -0.76 2420 |   -8.04 2331 |  UT Martin
2602  Kade Speckman             =  -1.53      111  |   -0.95 2544 |   -0.58 2245 |  -15.56 2853 |  Indiana St.
2603  Zoumana Traore            =  -1.53      278  |   -2.98 3196 |   +1.45  355 |   -9.89 2487 |  New Haven
2604  AJ Patterson              =  -1.53      157  |   -0.99 2572 |   -0.54 2197 |   -6.57 2185 |  Air Force
2605  Josh Scott                =  -1.54      269  |   -0.94 2536 |   -0.60 2270 |  -10.65 2546 |  Lipscomb
2606  Duane Thompson            =  -1.54      275  |   -0.80 2423 |   -0.73 2396 |   -8.90 2409 |  Bryant
2607  Jerry Ashley Jr.          =  -1.54      280  |   -1.20 2732 |   -0.34 1981 |   -9.53 2464 |  Navy
2608  Jon Carroll               =  -1.54      331  |   -1.11 2677 |   -0.42 2082 |   -2.94 1840 |  Drake
2609  Gavin Griffiths           =  -1.54      346  |   -0.27 1979 |   -1.27 2813 |   -3.48 1894 |  Temple
2610  Maxime Carrio             =  -1.54      119  |   -0.88 2497 |   -0.66 2337 |  -15.35 2839 |  East Texas A&M


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2611  Jayden Moore              =  -1.54      240  |   -1.13 2693 |   -0.41 2061 |   -7.81 2311 |  North Dakota
2612  Quante Berry              =  -1.54      311  |   +0.07 1605 |   -1.62 2992 |   +1.31 1446 |  Lamar University
2613  Darrion Baker             =  -1.54      199  |   -1.50 2898 |   -0.05 1682 |   -9.46 2459 |  SIUE
2614  Erik Oliver-Bush          =  -1.54      287  |   -2.90 3193 |   +1.36  413 |   -7.14 2239 |  New Hampshire
2615  EJ King                   =  -1.54       99  |   -0.25 1966 |   -1.29 2827 |  -18.37 2971 |  North Ala.
2616  Will Mortimore            =  -1.54      150  |   +0.29 1376 |   -1.84 3070 |   -7.78 2307 |  Col. of Charleston
2617  Lewis Walker              =  -1.55      155  |   +0.54 1118 |   -2.08 3132 |   -2.43 1791 |  UCF
2618  Tom Beattie               =  -1.55      184  |   -0.01 1692 |   -1.54 2960 |   -9.78 2479 |  UC San Diego
2619  Ebenezer Ogoh             =  -1.55      118  |   -1.05 2622 |   -0.50 2160 |  -24.47 3116 |  UMES
2620  TJ.COPE                   =  -1.55      239  |   -1.36 2820 |   -0.20 1834 |  -10.04 2501 |  Tarleton St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2621  Mobi Ikegwuruka           =  -1.55      164  |   -0.42 2119 |   -1.14 2718 |  -10.79 2564 |  Troy
2622  Omer Suljanovic           =  -1.56      131  |   -0.21 1916 |   -1.35 2861 |   -2.21 1771 |  UC Davis
2623  Lyndell Buckingham Jr.    =  -1.56      183  |   -0.34 2048 |   -1.22 2776 |  -20.65 3048 |  Jacksonville
2624  Ace Meeks                 =  -1.56      168  |   -1.67 2983 |   +0.11 1485 |   -2.14 1764 |  James Madison
2625  Carl Thompson III         =  -1.56      172  |   -0.89 2503 |   -0.67 2347 |  -10.04 2502 |  Purdue Fort Wayne
2626  Parrish Edmond, Jr.       =  -1.57      210  |   +0.25 1425 |   -1.81 3061 |   -3.63 1915 |  Siena
2627  De'Undrae Perteete        =  -1.57      189  |   -0.93 2523 |   -0.64 2322 |   -8.99 2416 |  UC Riverside
2628  Gavin Welch               =  -1.57      318  |   -0.58 2251 |   -0.99 2605 |  -17.64 2942 |  Eastern Ill.
2629  Brandon Hardy             =  -1.57      312  |   -0.32 2030 |   -1.26 2802 |   -8.66 2387 |  Grambling
2630  Doyel Cockrill III        =  -1.58      349  |   -0.98 2567 |   -0.59 2265 |  -11.80 2646 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2631  Nelson Lamizana           =  -1.58       98  |   -0.97 2556 |   -0.60 2278 |  -28.18 3162 |  Coppin St.
2632  Robert Hinton             =  -1.58      317  |   -0.87 2487 |   -0.71 2377 |  -10.46 2529 |  Harvard
2633  Josiah Davis              =  -1.58      298  |   -1.09 2648 |   -0.49 2154 |   -5.74 2113 |  CSUN
2634  Luke Hunger               =  -1.59      200  |   -0.18 1879 |   -1.41 2898 |   +1.00 1479 |  Boston College
2635  David Jevtic              =  -1.59      307  |   +0.06 1615 |   -1.65 3006 |  -10.83 2568 |  FDU
2636  Camarion Bead             =  -1.59      111  |   -1.02 2598 |   -0.57 2229 |  -15.89 2865 |  Central Ark.
2637  Jalyn Patterson           =  -1.59      326  |   -2.28 3146 |   +0.69  893 |   -9.95 2496 |  USC Upstate
2638  Trevor Best               =  -1.59      343  |   -1.02 2594 |   -0.57 2238 |   -3.38 1884 |  East Carolina
2639  Jinup Dobuol              =  -1.59      137  |   -1.89 3066 |   +0.30 1281 |  -16.62 2901 |  Monmouth
2640  Dehrio McCaskill          =  -1.59      224  |   -1.03 2603 |   -0.57 2231 |   -9.15 2427 |  SIUE


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2641  Zion Stanford             =  -1.60      322  |   -1.03 2608 |   -0.56 2225 |   +0.62 1519 |  Towson
2642  Kyle Grill                =  -1.60      155  |   -1.88 3058 |   +0.28 1309 |   -8.54 2376 |  Bradley
2643  Lucius Gibson-Savadel     =  -1.60      303  |   -1.73 3007 |   +0.13 1471 |  -23.52 3103 |  UMES
2644  Darren Williams           =  -1.60      263  |   -1.24 2759 |   -0.36 2001 |   -5.26 2063 |  FGCU
2645  Mekhi Fitts               =  -1.60      257  |   -1.31 2801 |   -0.29 1928 |  -12.17 2668 |  Grambling
2646  Justin Redmond            =  -1.60      305  |   -0.68 2320 |   -0.93 2565 |  -14.10 2778 |  West Ga.
2647  Jasir Rencher             =  -1.61       97  |   -1.11 2675 |   -0.50 2163 |   -8.09 2340 |  Washington
2648  Marcus Eaves              =  -1.61      204  |   +0.57 1093 |   -2.18 3147 |  -13.87 2764 |  Southeast Mo. St.
2649  Joshua Ingram             =  -1.62      275  |   -0.25 1960 |   -1.36 2871 |   -5.99 2135 |  Lehigh
2650  Ryan Tolliver             =  -1.62      205  |   -0.82 2443 |   -0.80 2456 |  -10.71 2553 |  Northern Ky.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2651  Jah'Likai King            =  -1.62      350  |   +0.47 1185 |   -2.09 3134 |   -7.49 2276 |  Little Rock
2652  Dan Civello               =  -1.62      158  |   +0.01 1671 |   -1.63 2996 |   -7.85 2318 |  Dartmouth
2653  Jordan Mathews            =  -1.62      181  |   -1.29 2785 |   -0.33 1970 |  -13.50 2739 |  Saint Peter's
2654  Eddie Placer              =  -1.63      276  |   -0.17 1870 |   -1.46 2927 |   -6.53 2178 |  North Florida
2655  Jayden Williams           =  -1.63      322  |   -1.55 2924 |   -0.08 1713 |  -13.38 2736 |  Bucknell
2656  Daye Kaba                 =  -1.63      104  |   -0.14 1828 |   -1.50 2939 |  -19.60 3014 |  Wagner
2657  Veniamin Abosi            =  -1.63      181  |   -2.40 3163 |   +0.77  813 |   -0.91 1645 |  UC Davis
2658  Tycen McDaniels           =  -1.63      228  |   -0.83 2452 |   -0.80 2457 |   -9.04 2419 |  UT Arlington
2659  Wyatt Triestman           =  -1.64      148  |   -1.65 2977 |   +0.02 1615 |  -13.26 2730 |  Maine
2660  Marsai Mason              =  -1.64      240  |   -1.92 3073 |   +0.28 1303 |  -11.00 2581 |  Lindenwood


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2661  Halon Rawlins             =  -1.64      241  |   -1.23 2743 |   -0.41 2069 |   -2.99 1847 |  Fairfield
2662  Zach Matulu               =  -1.64      334  |   -0.60 2259 |   -1.04 2648 |  -10.44 2527 |  UAlbany
2663  Josh Pickett              =  -1.64      252  |   -1.94 3081 |   +0.30 1283 |  -13.78 2758 |  LIU
2664  Maguire Mitchell          =  -1.64      327  |   -1.93 3074 |   +0.28 1304 |   -7.82 2314 |  Indiana St.
2665  Clayton Mpiana            =  -1.65      177  |   -0.52 2205 |   -1.12 2703 |  -16.68 2910 |  Montana
2666  Jermaurhiyun Anderson     =  -1.65      114  |   -1.46 2875 |   -0.18 1817 |  -14.39 2794 |  UNC Asheville
2667  Daniil Glazkov            =  -1.65      113  |   -1.54 2919 |   -0.11 1751 |  -13.92 2765 |  Vermont
2668  Isaiah Campbell-Finch     =  -1.65      155  |   -0.67 2317 |   -0.98 2596 |   -8.16 2343 |  Samford
2669  Jacob Huggins             =  -1.65      186  |   -0.67 2315 |   -0.98 2600 |   -6.30 2159 |  Princeton
2670  Armonii Benjamin          =  -1.65      105  |   -0.82 2442 |   -0.83 2488 |  -29.88 3182 |  Southern U.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2671  Jeremiah Hammond          =  -1.65      211  |   +0.15 1525 |   -1.80 3058 |  -13.53 2741 |  Northern Colo.
2672  Hunter Caldwell           =  -1.65      230  |   -0.49 2176 |   -1.16 2735 |  -12.72 2695 |  Northern Colo.
2673  Declan Ryan               =  -1.67      151  |   -0.49 2171 |   -1.18 2752 |  -18.57 2979 |  Holy Cross
2674  Abdou Yadd                =  -1.67      231  |   -0.35 2056 |   -1.32 2847 |  -10.27 2518 |  Sacred Heart
2675  Jalen Calloway            =  -1.67      280  |   -0.45 2141 |   -1.22 2778 |  -16.28 2888 |  Eastern Ill.
2676  Stephen Williams          =  -1.68      302  |   +0.18 1493 |   -1.86 3078 |   -6.14 2143 |  South Alabama
2677  Leon Horner               =  -1.68      280  |   +0.79  908 |   -2.47 3176 |   -6.66 2196 |  Jacksonville St.
2678  Yesan Warren              =  -1.68      157  |   -1.20 2731 |   -0.48 2144 |  -14.76 2808 |  Southern Ind.
2679  Adam Boyd                 =  -1.69      282  |   -1.63 2965 |   -0.06 1694 |   -3.26 1872 |  Louisiana Tech
2680  Griffin Barrouk           =  -1.69      375  |   +0.90  820 |   -2.59 3189 |   -7.19 2244 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2681  Bryce Eaton               =  -1.69      313  |   -1.91 3069 |   +0.22 1372 |   -9.32 2446 |  Saint Peter's
2682  Kevin Stubblefield Jr     =  -1.69      232  |   -2.14 3124 |   +0.45 1123 |  -11.57 2626 |  Missouri St.
2683  Abdullah Amzil            =  -1.69      172  |   -1.10 2665 |   -0.59 2260 |  -14.45 2796 |  Loyola Maryland
2684  Charles Barnes            =  -1.69      216  |   -0.71 2349 |   -0.98 2601 |  -11.92 2655 |  UNC Greensboro
2685  Ben Ndour                 =  -1.69      247  |   -2.68 3179 |   +0.98  654 |  -20.56 3046 |  Florida A&M
2686  Xander Alarie             =  -1.70      178  |   -1.09 2650 |   -0.61 2284 |   -8.94 2414 |  Bradley
2687  Jahki Howard              =  -1.70      311  |   +0.47 1182 |   -2.17 3144 |  -13.63 2750 |  LIU
2688  D'Andre Harrison          =  -1.70      207  |   -0.92 2516 |   -0.78 2436 |  -15.08 2826 |  Loyola Maryland
2689  Mike Evbagharu            =  -1.70      251  |   -0.24 1944 |   -1.46 2924 |  -15.72 2861 |  North Ala.
2690  Spencer Elliott           =  -1.70      149  |   -1.15 2699 |   -0.55 2211 |   -2.04 1755 |  UNCW


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2691  Fazl Oshodi               =  -1.70      178  |   -0.66 2310 |   -1.04 2644 |   -4.23 1972 |  Marshall
2692  Logan Threatt             =  -1.70      151  |   -0.61 2266 |   -1.10 2683 |  -11.99 2658 |  Denver
2693  Semaj Carter              =  -1.71      118  |   -1.12 2681 |   -0.59 2258 |  -19.71 3021 |  Montana
2694  Atuka Bakhtadze           =  -1.71      195  |   -0.42 2118 |   -1.29 2828 |   -5.61 2099 |  Kansas City
2695  Keon Mitchell             =  -1.71      145  |   -1.33 2812 |   -0.38 2019 |  -21.80 3073 |  Norfolk St.
2696  Cam Estevez               =  -1.72      253  |   -1.72 3004 |   -0.00 1640 |  -21.45 3068 |  Wagner
2697  Jace Posey                =  -1.72      267  |   +0.12 1550 |   -1.84 3071 |   -8.15 2342 |  UTRGV
2698  Yvens Paul                =  -1.72      174  |   -0.97 2559 |   -0.75 2409 |  -14.61 2803 |  Eastern Ky.
2699  Cameron Wallace           =  -1.72      271  |   -0.14 1832 |   -1.58 2983 |   -9.70 2475 |  Southern Miss.
2700  Jaylen Robinson           =  -1.72      296  |   -0.60 2260 |   -1.12 2704 |   -6.75 2204 |  Sacred Heart


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2701  Samu Adler                =  -1.73      257  |   -1.69 2992 |   -0.04 1678 |   +1.57 1425 |  Butler
2702  Tyrese Lacey              =  -1.73      222  |   -0.52 2200 |   -1.21 2768 |   -9.10 2423 |  Little Rock
2703  Trey Simpson              =  -1.74      150  |   -1.57 2935 |   -0.17 1803 |   -7.98 2327 |  Kennesaw St.
2704  Trey Pettigrew            =  -1.74      138  |   -1.72 3005 |   -0.02 1656 |  -18.57 2978 |  Morgan St.
2705  Ziyade Ndancky            =  -1.74      220  |   -0.54 2212 |   -1.20 2766 |  -18.04 2955 |  ULM
2706  Nassim Mashhour           =  -1.74      410  |   +0.27 1400 |   -2.01 3120 |  -18.01 2954 |  Oakland
2707  Isaac Ondekane            =  -1.74      201  |   -0.32 2034 |   -1.42 2902 |  -15.29 2836 |  Omaha
2708  David Simonovic           =  -1.75      213  |   -0.18 1882 |   -1.57 2978 |   -8.15 2341 |  Drexel
2709  Finley Sheridan           =  -1.75      104  |   -1.31 2800 |   -0.43 2096 |  -24.95 3127 |  Stetson
2710  Damarion Bonds            =  -1.75      215  |   -0.93 2526 |   -0.82 2479 |  -21.03 3055 |  Alabama St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2711  Sublime Gbiegba           =  -1.75      200  |   -0.28 1993 |   -1.47 2932 |   -9.20 2430 |  Vermont
2712  Jaylon Johnson            =  -1.75      121  |   -1.51 2906 |   -0.24 1887 |  -16.72 2914 |  UNC Asheville
2713  Danny Young               =  -1.75      222  |   -1.60 2946 |   -0.16 1794 |  -11.20 2593 |  New Haven
2714  Hugo Tidare               =  -1.76      279  |   -0.09 1774 |   -1.67 3011 |  -11.08 2585 |  Lipscomb
2715  Tamaje Izuagbe            =  -1.76      151  |   -0.21 1923 |   -1.54 2963 |   -9.28 2440 |  Purdue Fort Wayne
2716  Chris Lockett Jr.         =  -1.76      353  |   -0.40 2095 |   -1.37 2872 |   -6.58 2186 |  Jacksonville St.
2717  James Graham              =  -1.77      303  |   -1.16 2709 |   -0.60 2280 |   -9.36 2451 |  Alabama A&M
2718  Jaylen Peterson           =  -1.77      339  |   -1.09 2658 |   -0.67 2346 |   -9.61 2470 |  Presbyterian
2719  Joven Dulay               =  -1.77      147  |   -0.45 2142 |   -1.31 2842 |  -15.72 2859 |  Idaho St.
2720  David Castillo            =  -1.77      264  |   -0.45 2136 |   -1.32 2846 |   -0.47 1614 |  Santa Clara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2721  Alex Chaikin              =  -1.77      174  |   +0.86  853 |   -2.63 3192 |  -12.63 2692 |  UC San Diego
2722  Kyrell Shaw               =  -1.77      161  |   -0.25 1964 |   -1.52 2951 |  -14.16 2783 |  Morehead St.
2723  Bobby Montgomery Jr.      =  -1.77      234  |   -2.19 3135 |   +0.42 1145 |   -6.84 2210 |  Binghamton
2724  Je'kel Cotton             =  -1.77      111  |   +0.09 1583 |   -1.86 3079 |  -20.78 3052 |  Detroit Mercy
2725  Vinny Sigona              =  -1.78      239  |   -0.60 2263 |   -1.17 2745 |  -18.44 2973 |  Canisius
2726  Jayden Joseph             =  -1.78      154  |   -1.37 2828 |   -0.41 2064 |  -21.59 3070 |  Florida A&M
2727  Vophcy Prophete           =  -1.78      209  |   -0.55 2221 |   -1.24 2787 |  -15.05 2824 |  FDU
2728  Arman Madi                =  -1.78      146  |   -1.40 2842 |   -0.38 2027 |  -13.70 2755 |  Sacramento St.
2729  Fidel Rotta               =  -1.78      260  |   -0.15 1840 |   -1.64 3001 |   -9.26 2436 |  Niagara
2730  Andre Ngomabie            =  -1.78      151  |   -1.22 2742 |   -0.56 2221 |  -11.37 2611 |  South Carolina St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2731  Sean Griffin              =  -1.79      149  |   -0.74 2381 |   -1.04 2645 |  -14.32 2790 |  Navy
2732  Cole Edelen               =  -1.79      140  |   -1.81 3037 |   +0.02 1614 |   -4.58 2003 |  Fairfield
2733  K'Jei Parker              =  -1.80      180  |   -1.51 2904 |   -0.30 1931 |   -9.75 2477 |  Ball St.
2734  David Burnett             =  -1.81      320  |   -1.11 2673 |   -0.70 2372 |  -10.85 2571 |  Navy
2735  Anastasios Rozakeas       =  -1.81      161  |   -2.01 3101 |   +0.19 1396 |  -16.96 2923 |  Mount St. Mary's
2736  Marcus Banks              =  -1.81      285  |   -0.98 2566 |   -0.83 2491 |  -11.35 2609 |  The Citadel
2737  Akira Jacobs              =  -1.82      217  |   -0.47 2155 |   -1.35 2860 |   -1.75 1721 |  Fordham
2738  Sadiku Ibine Ayo          =  -1.82      216  |   -0.72 2359 |   -1.10 2681 |   -8.54 2377 |  Iona
2739  Greyson Uelmen            =  -1.82      330  |   +0.07 1612 |   -1.89 3083 |  -10.29 2521 |  UNI
2740  Daniel Johnson            =  -1.82      285  |   -0.38 2078 |   -1.45 2916 |  -16.73 2915 |  Bethune-Cookman


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2741  Ahmad Torrence            =  -1.82      130  |   -1.52 2912 |   -0.31 1940 |  -20.66 3049 |  Norfolk St.
2742  Andrew Crawford           =  -1.83      275  |   -0.99 2570 |   -0.85 2499 |  -13.44 2737 |  Northern Colo.
2743  Nasir Mann                =  -1.83      515  |   +0.57 1087 |   -2.40 3165 |   -5.48 2081 |  Queens (NC)
2744  Christian Thompson        =  -1.83      131  |   -1.57 2937 |   -0.26 1901 |  -17.43 2934 |  Missouri St.
2745  Collin Tanner             =  -1.84      124  |   -1.20 2730 |   -0.64 2316 |   -8.04 2333 |  Richmond
2746  Greg Grays Jr.            =  -1.84      120  |   -0.87 2484 |   -0.97 2593 |  -21.13 3060 |  Detroit Mercy
2747  Dylan Warlick             =  -1.84      387  |   -0.34 2049 |   -1.50 2941 |  -15.77 2862 |  Weber St.
2748  JaJuan Nicholls           =  -1.84      203  |   -1.48 2887 |   -0.36 2000 |  -15.38 2841 |  Southern Utah
2749  Nedas Cholevinskas        =  -1.84       99  |   -1.01 2585 |   -0.83 2485 |  -17.95 2952 |  Quinnipiac
2750  William Kassi             =  -1.84      149  |   -0.16 1862 |   -1.68 3017 |  -23.37 3098 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2751  Isaiah Dorceus            =  -1.86      159  |   -1.30 2794 |   -0.56 2217 |  -18.84 2990 |  Milwaukee
2752  Ky Pernell                =  -1.86      112  |   -0.15 1848 |   -1.71 3027 |   -0.75 1635 |  Texas St.
2753  Eddrin Bronson            =  -1.86      237  |   -1.21 2738 |   -0.65 2328 |  -10.75 2559 |  The Citadel
2754  Zion Wilburn              =  -1.86      153  |   -0.94 2537 |   -0.92 2560 |   -6.87 2213 |  Georgia St.
2755  Isaiah Alexander          =  -1.87      296  |   -0.87 2486 |   -1.00 2610 |   -6.92 2220 |  West Florida
2756  DaJohn Craig              =  -1.87      139  |   -1.04 2611 |   -0.83 2483 |  -12.57 2687 |  Coastal Carolina
2757  Campbell Blogg            =  -1.87       99  |   -2.33 3155 |   +0.47 1107 |  -21.42 3067 |  Northern Colo.
2758  Malik Olafioye            =  -1.87      162  |   -1.23 2749 |   -0.64 2315 |  -16.59 2899 |  Chicago St.
2759  Jacob Daniels             =  -1.87      308  |   -0.60 2262 |   -1.27 2812 |   -7.88 2319 |  Wofford
2760  Christian Winborne        =  -1.88      199  |   -0.41 2106 |   -1.47 2931 |  -12.41 2674 |  Nicholls


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2761  Max Gaspa                 =  -1.88      231  |   -1.37 2826 |   -0.51 2173 |   -8.51 2372 |  Bradley
2762  Jamari Piercy             =  -1.88      257  |   -1.64 2968 |   -0.24 1882 |  -18.67 2982 |  Coppin St.
2763  Justas Stonkus            =  -1.88      279  |   -0.58 2243 |   -1.31 2835 |   -7.32 2260 |  California Baptist
2764  Aidan Losiewicz           =  -1.88      147  |   -0.30 2010 |   -1.58 2984 |  -14.15 2781 |  New Haven
2765  Noah Shelby               =  -1.88      313  |   +0.06 1624 |   -1.94 3101 |   -7.36 2265 |  UT Arlington
2766  Jacob Wassler             =  -1.88      305  |   -0.06 1740 |   -1.82 3065 |   -9.77 2478 |  Bellarmine
2767  Ben Eisendrath            =  -1.88      292  |   -1.08 2643 |   -0.81 2469 |  -10.98 2580 |  Harvard
2768  Jordyn Buchanan           =  -1.89      199  |   -1.65 2976 |   -0.23 1873 |   -7.42 2269 |  East Carolina
2769  Jeremy Nyakundi           =  -1.89      104  |   -1.47 2877 |   -0.42 2074 |  -35.07 3197 |  Ark.-Pine Bluff
2770  Wilguens Junior Exacte    =  -1.89      355  |   -0.98 2564 |   -0.91 2550 |  -14.21 2785 |  Mount St. Mary's


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2771  Tanner Cuff               =  -1.89      201  |   -1.19 2728 |   -0.70 2367 |   -3.18 1867 |  Hawaii
2772  Omer Hamama               =  -1.89      153  |   -0.75 2387 |   -1.14 2719 |  -14.86 2816 |  Eastern Ky.
2773  Cameron Simpson           =  -1.89      165  |   -1.31 2799 |   -0.58 2249 |  -17.43 2933 |  Nicholls
2774  Xavier Abreu              =  -1.89      242  |   -0.76 2395 |   -1.14 2717 |   -4.66 2008 |  Col. of Charleston
2775  DJ Daniel                 =  -1.90      175  |   -1.07 2631 |   -0.83 2489 |  -16.63 2903 |  Gardner-Webb
2776  Ty Francis                =  -1.90      318  |   -2.09 3120 |   +0.19 1405 |  -11.08 2584 |  Le Moyne
2777  Phoenix Gill              =  -1.91      253  |   -1.48 2883 |   -0.43 2092 |   -9.17 2429 |  Northwestern
2778  Mason Porter-Brown        =  -1.91      198  |   -1.12 2682 |   -0.79 2449 |   -9.25 2435 |  Fla. Atlantic
2779  Jasteven Walker           =  -1.92      134  |   -1.73 3011 |   -0.18 1818 |  -24.85 3124 |  Alabama St.
2780  Sano Rutatika             =  -1.92      237  |   +0.03 1652 |   -1.94 3104 |   -9.73 2476 |  West Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2781  Ace Flagg                 =  -1.92      339  |   -1.55 2931 |   -0.37 2010 |  -10.49 2531 |  Maine
2782  Emil Skytta               =  -1.92      155  |   -1.63 2966 |   -0.29 1925 |  -12.11 2663 |  Portland St.
2783  Caleb Crawford            =  -1.92      191  |   -0.49 2173 |   -1.44 2908 |  -11.73 2641 |  Maine
2784  Clarence Payia            =  -1.92      109  |   -0.88 2495 |   -1.05 2649 |  -16.54 2896 |  Green Bay
2785  Jake Lemelman             =  -1.93      442  |   -0.56 2231 |   -1.37 2874 |  -13.04 2719 |  Mercyhurst
2786  Luke Soden                =  -1.93      273  |   +0.02 1663 |   -1.95 3106 |  -13.82 2759 |  Bucknell
2787  Kevin McCarthy            =  -1.93      204  |   -0.04 1724 |   -1.89 3085 |  -15.26 2834 |  Army West Point
2788  Wyatt Nausadis            =  -1.94      235  |   -1.30 2789 |   -0.64 2314 |   -7.66 2296 |  American
2789  Christian Matos           =  -1.94      147  |   -0.65 2302 |   -1.29 2824 |   -7.43 2270 |  Chattanooga
2790  Nathan Amoran             =  -1.94      269  |   -1.55 2928 |   -0.39 2032 |  -15.03 2822 |  Idaho St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2791  Michael Parrotta          =  -1.94      153  |   -1.93 3075 |   -0.01 1653 |  -16.25 2886 |  Quinnipiac
2792  Justin McCarter           =  -1.95      202  |   -0.25 1957 |   -1.70 3025 |  -11.76 2643 |  Eastern Ky.
2793  Marcus Hall               =  -1.95      385  |   +0.13 1541 |   -2.08 3131 |   -7.11 2233 |  Green Bay
2794  Micah Davis               =  -1.95       99  |   -0.94 2535 |   -1.02 2621 |  -28.30 3163 |  Winthrop
2795  Jaden Vance               =  -1.96      135  |   -0.33 2044 |   -1.63 2995 |  -15.72 2860 |  UC San Diego
2796  Mazi Mosley               =  -1.96      352  |   -1.38 2833 |   -0.58 2244 |   -3.47 1892 |  LMU (CA)
2797  Tyler Mrus                =  -1.96      294  |   -0.69 2338 |   -1.27 2808 |  -11.44 2618 |  The Citadel
2798  Ty Tabales                =  -1.96      241  |   -0.60 2264 |   -1.36 2867 |  -10.79 2563 |  Bryant
2799  Rocco Lamuno              =  -1.96      322  |   -1.23 2753 |   -0.73 2394 |  -13.70 2756 |  Bucknell
2800  Aaron Bliss               =  -1.97      124  |   -0.69 2334 |   -1.28 2819 |  -19.72 3023 |  Utah Tech


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2801  Riley Fox                 =  -1.97      325  |   -1.48 2890 |   -0.49 2147 |   -9.20 2431 |  Yale
2802  Cam Amboree               =  -1.97      219  |   +0.16 1508 |   -2.13 3141 |  -24.99 3128 |  Southern U.
2803  Keith Richard             =  -1.98      334  |   -1.68 2987 |   -0.30 1930 |  -12.81 2703 |  Morgan St.
2804  Lohan Stephane Djiya      =  -1.98      170  |   -1.76 3022 |   -0.22 1860 |  -19.09 3000 |  Chicago St.
2805  Malachi Brown             =  -1.98      239  |   -1.63 2963 |   -0.35 1991 |  -13.96 2768 |  Western Caro.
2806  Will Fowler               =  -1.98      168  |   -1.80 3033 |   -0.19 1820 |  -18.29 2965 |  Canisius
2807  Isaiah Barganier          =  -1.98      146  |   -1.67 2984 |   -0.31 1948 |  -25.42 3137 |  Alabama St.
2808  Isaiah Griffin            =  -1.99      322  |   -1.23 2744 |   -0.76 2424 |  -21.85 3075 |  UMES
2809  Tsvet Sotirov             =  -1.99      117  |   -0.84 2463 |   -1.15 2726 |  -14.04 2773 |  Ga. Southern
2810  Jael Martin               =  -2.00      215  |   -1.05 2620 |   -0.95 2572 |   -8.62 2382 |  CSUN


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2811  Truman Byrne              =  -2.00      271  |   -0.79 2414 |   -1.21 2772 |  -14.78 2811 |  Lipscomb
2812  Isaac Johnson             =  -2.00      163  |   -1.37 2830 |   -0.63 2302 |   -9.56 2466 |  Manhattan
2813  Nas Hart                  =  -2.00      251  |   -1.54 2920 |   -0.46 2122 |  -11.49 2622 |  Quinnipiac
2814  Duor Duor                 =  -2.00      236  |   -1.14 2696 |   -0.87 2516 |  -18.68 2983 |  N.C. Central
2815  Xavier Spencer            =  -2.01      301  |   -1.94 3078 |   -0.07 1706 |  -10.67 2549 |  Lindenwood
2816  Dom Clay                  =  -2.01      200  |   -2.09 3117 |   +0.08 1538 |  -12.81 2701 |  Lindenwood
2817  Rayzhon Bergersen         =  -2.01      160  |   -1.50 2900 |   -0.51 2172 |   +0.17 1557 |  Boise St.
2818  Gio Sanford               =  -2.01      218  |   -1.80 3032 |   -0.21 1856 |  -14.53 2798 |  Southeastern La.
2819  Petar Ivancic             =  -2.01      136  |   -1.66 2981 |   -0.35 1986 |   -7.08 2232 |  CSU Bakersfield
2820  Brock Scholl              =  -2.02      109  |   -1.04 2615 |   -0.97 2595 |  -22.06 3079 |  Omaha


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2821  Raysean Johnson           =  -2.02      143  |   -1.38 2838 |   -0.63 2310 |  -18.63 2980 |  FDU
2822  Macarhy Morris            =  -2.02      366  |   -0.77 2404 |   -1.25 2798 |  -14.56 2800 |  Idaho St.
2823  Qadir Martin              =  -2.02      168  |   -0.66 2307 |   -1.36 2870 |   -8.31 2354 |  Fairfield
2824  Jalen StClair             =  -2.03      146  |   -1.60 2952 |   -0.42 2076 |  -11.21 2595 |  Delaware St.
2825  Caleb Cameron             =  -2.03      348  |   -1.02 2591 |   -1.01 2615 |  -24.38 3115 |  Mississippi Val.
2826  Dionte Neal               =  -2.03      327  |   -0.38 2082 |   -1.65 3005 |  -11.25 2598 |  UNC Greensboro
2827  Kyle Morgan               =  -2.03      250  |   -0.81 2431 |   -1.22 2777 |  -13.94 2766 |  Winthrop
2828  Cristian Sanon            =  -2.03      324  |   -1.15 2705 |   -0.87 2525 |  -16.95 2922 |  N.C. Central
2829  Kedrick Osby              =  -2.03      283  |   -1.07 2640 |   -0.96 2580 |  -14.83 2813 |  LSU New Orleans
2830  Daeshun Ruffin            =  -2.04      243  |   -1.83 3048 |   -0.20 1841 |  -26.79 3153 |  Jackson St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2831  Cam Ryans                 =  -2.04      292  |   -1.38 2832 |   -0.65 2330 |  -10.12 2509 |  Austin Peay
2832  Ladji Dembele             =  -2.04      196  |   -0.24 1952 |   -1.79 3057 |  -12.54 2685 |  Washington St.
2833  Desmond Williams          =  -2.04      114  |   -1.36 2819 |   -0.68 2355 |  -13.58 2747 |  South Alabama
2834  Seth Brown                =  -2.04      286  |   -1.48 2888 |   -0.56 2222 |  -17.80 2946 |  Gardner-Webb
2835  Daylon Dickerson          =  -2.04      245  |   -0.79 2412 |   -1.26 2800 |   -9.68 2473 |  West Florida
2836  Kaden Brown               =  -2.05      300  |   -1.97 3092 |   -0.09 1716 |  -12.79 2700 |  Southern Ind.
2837  Tuscan Onuoha             =  -2.05      106  |   -1.74 3015 |   -0.31 1949 |  -29.07 3172 |  Florida A&M
2838  Quaran McPherson          =  -2.06      183  |   -1.15 2702 |   -0.90 2549 |  -18.86 2993 |  ULM
2839  Cole Kirouac              =  -2.06      140  |   -1.78 3025 |   -0.28 1914 |   -6.26 2156 |  Georgia Tech
2840  Vasean Allette            =  -2.07      247  |   -1.17 2715 |   -0.90 2541 |  -16.07 2878 |  LIU


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2841  Levi Beckwith             =  -2.07      248  |   -1.51 2907 |   -0.56 2218 |  -24.18 3113 |  UMES
2842  Mike Loughnane            =  -2.07      397  |   -0.53 2208 |   -1.54 2961 |   -5.79 2116 |  Northeastern
2843  Xinyi Li                  =  -2.07      119  |   -1.09 2651 |   -0.99 2606 |  -23.51 3102 |  LIU
2844  Kaleb Myers               =  -2.08       99  |   -1.60 2945 |   -0.48 2145 |  -21.35 3064 |  New Hampshire
2845  KJ Greene                 =  -2.08      393  |   -0.69 2332 |   -1.39 2889 |   -2.00 1751 |  Tulane
2846  Kenneth Chime             =  -2.08      305  |   -0.68 2322 |   -1.40 2894 |  -15.92 2867 |  West Ga.
2847  Redd Thompson Jr.         =  -2.08      403  |   -1.11 2678 |   -0.97 2588 |  -13.62 2749 |  Mount St. Mary's
2848  Damone King               =  -2.09      247  |   -0.70 2345 |   -1.39 2892 |  -11.42 2615 |  Eastern Ky.
2849  Emmett Marquardt          =  -2.10      283  |   -1.48 2885 |   -0.62 2300 |  -14.04 2774 |  Eastern Wash.
2850  Jaxon Olvera              =  -2.10      378  |   -1.23 2745 |   -0.88 2527 |   -8.45 2364 |  Portland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2851  Brandon McCreesh          =  -2.10      369  |   -1.79 3028 |   -0.32 1953 |  -17.43 2935 |  UIW
2852  Rontavious Blackshear     =  -2.11      151  |   -1.25 2765 |   -0.86 2506 |  -15.12 2830 |  Niagara
2853  Miles Rose                =  -2.11      216  |   +0.84  868 |   -2.95 3207 |  -11.17 2589 |  UAlbany
2854  Jon Mani                  =  -2.11      285  |   -2.03 3103 |   -0.09 1717 |  -12.45 2678 |  UNC Greensboro
2855  Andre Wright Jr.          =  -2.11      399  |   -0.65 2296 |   -1.46 2929 |   -6.73 2202 |  Campbell
2856  Chol Machot               =  -2.12      151  |   -1.79 3030 |   -0.32 1963 |   -2.94 1841 |  Georgetown
2857  Chris Tshibola            =  -2.12      252  |   -1.64 2971 |   -0.48 2138 |   -7.50 2278 |  Lehigh
2858  Elijah Crispin            =  -2.12      125  |   -2.29 3148 |   +0.17 1426 |  -20.72 3051 |  Bryant
2859  Gustav Knudsen            =  -2.13      307  |   -1.75 3020 |   -0.38 2021 |   -0.52 1618 |  San Francisco
2860  Tre Norman                =  -2.13      328  |   -0.71 2351 |   -1.42 2899 |  -16.58 2898 |  Milwaukee


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2861  Jess Esso Essis           =  -2.13      275  |   -1.60 2950 |   -0.53 2188 |  -13.37 2735 |  Cal Poly
2862  Daniel Michelini-Jackson  =  -2.13      287  |   -1.03 2602 |   -1.11 2689 |   -9.46 2460 |  A&M-Corpus Christi
2863  Nick Richart              =  -2.13      137  |   -0.82 2447 |   -1.31 2840 |  -12.22 2671 |  California Baptist
2864  Marquintez Dixon          =  -2.14      148  |   -1.12 2684 |   -1.02 2622 |  -24.81 3123 |  Alabama St.
2865  Diego Roman               =  -2.14      237  |   -1.60 2948 |   -0.54 2201 |   -8.84 2400 |  South Alabama
2866  Kaden Rickard             =  -2.15      157  |   -1.10 2669 |   -1.04 2646 |   -5.29 2066 |  Kennesaw St.
2867  Connor Dick               =  -2.15      104  |   -1.62 2959 |   -0.52 2181 |  -24.24 3114 |  Montana
2868  Jaylen Wharton            =  -2.15      127  |   -1.02 2592 |   -1.13 2709 |  -30.06 3183 |  Prairie View
2869  Dylan Veillette           =  -2.15      110  |   -1.01 2583 |   -1.14 2723 |  -19.53 3012 |  Merrimack
2870  Josh Dixon                =  -2.15      230  |   +0.41 1264 |   -2.56 3185 |   -8.42 2363 |  Ga. Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2871  Jaden Zimmerman           =  -2.15      155  |   -0.61 2269 |   -1.55 2966 |   -3.92 1943 |  Grand Canyon
2872  Iker Garmendia            =  -2.16      168  |   -1.53 2915 |   -0.63 2304 |  -13.09 2720 |  Elon
2873  Ja'Caiden Cone            =  -2.16      123  |   -0.81 2439 |   -1.34 2856 |  -16.00 2871 |  South Carolina St.
2874  Jasiah Cannady            =  -2.16      326  |   -1.71 3002 |   -0.45 2108 |   -6.75 2205 |  UMass Lowell
2875  Jonas Zilinskas           =  -2.16      137  |   -0.88 2496 |   -1.28 2822 |  -13.87 2762 |  California Baptist
2876  Amont'e Allen-Johnson     =  -2.16      326  |   -0.42 2122 |   -1.74 3035 |  -10.80 2565 |  USC Upstate
2877  Danilo Jovanovich         =  -2.16      371  |   +0.13 1538 |   -2.30 3158 |  -16.01 2872 |  Milwaukee
2878  Landren Blocker           =  -2.17      165  |   -1.47 2880 |   -0.69 2364 |  -19.72 3022 |  Southeast Mo. St.
2879  KJ Tenner                 =  -2.17      344  |   -0.61 2271 |   -1.56 2974 |   -7.32 2262 |  UTSA
2880  Rajan Roberts             =  -2.17      158  |   -0.71 2348 |   -1.47 2930 |   -4.12 1959 |  Valparaiso


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2881  Oliver Spence             =  -2.17      137  |   -0.87 2490 |   -1.30 2833 |  -20.34 3039 |  Morgan St.
2882  Chris Arias               =  -2.18      271  |   -0.24 1950 |   -1.93 3100 |   -9.67 2472 |  Wofford
2883  Jordan Wright             =  -2.18      101  |   -1.88 3060 |   -0.30 1929 |  -12.61 2690 |  Eastern Mich.
2884  Ezenwa Nwakamma           =  -2.18      191  |   -0.83 2451 |   -1.35 2859 |  -16.99 2925 |  LSU New Orleans
2885  Isaiah Coleman            =  -2.18      190  |   +0.06 1618 |   -2.25 3153 |  -10.56 2537 |  UTSA
2886  Brett Wright              =  -2.18      192  |   -0.37 2066 |   -1.82 3064 |  -13.03 2718 |  Long Beach St.
2887  Corey Caulker             =  -2.19      292  |   -0.42 2120 |   -1.77 3046 |   -4.22 1970 |  FIU
2888  Marcus Wilson             =  -2.19      241  |   -1.30 2790 |   -0.89 2538 |  -12.42 2676 |  Sacramento St.
2889  Aleksa Ristic             =  -2.19      167  |   -0.75 2385 |   -1.44 2912 |  -10.44 2528 |  Belmont
2890  Raphel Laurent            =  -2.19      278  |   -1.30 2793 |   -0.89 2540 |  -11.35 2608 |  Central Conn. St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2891  Mark Lavrenov             =  -2.20      241  |   -2.00 3097 |   -0.21 1849 |  -12.11 2662 |  New Mexico St.
2892  Baasil Saunders           =  -2.21      258  |   -2.33 3152 |   +0.12 1473 |  -19.50 3010 |  Coppin St.
2893  Jamias Ferere             =  -2.21      201  |   +0.47 1190 |   -2.67 3194 |  -19.43 3007 |  Gardner-Webb
2894  Darius Lopes              =  -2.21      310  |   -1.85 3050 |   -0.37 2009 |  -11.22 2596 |  Maine
2895  Hussain Williams          =  -2.22      248  |   -1.44 2857 |   -0.79 2447 |  -19.35 3004 |  Coppin St.
2896  Mason Blackwood           =  -2.23      186  |   -0.91 2515 |   -1.31 2841 |   -4.03 1952 |  St. Bonaventure
2897  Cayden Ward               =  -2.23      180  |   -0.38 2087 |   -1.84 3074 |  -18.74 2986 |  Cal Poly
2898  Dywane Chess              =  -2.23      290  |   -1.43 2855 |   -0.80 2460 |   -9.35 2449 |  Marist
2899  Josh Smith                =  -2.24      164  |   -0.67 2319 |   -1.56 2973 |   -3.82 1935 |  Duquesne
2900  Tameron Ferguson          =  -2.24      391  |   -0.04 1718 |   -2.20 3148 |   +3.12 1303 |  Arkansas St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2901  Warren Marshall IV        =  -2.24      294  |   -0.41 2113 |   -1.83 3066 |  -18.85 2991 |  Oakland
2902  Yakhya Diop               =  -2.24      266  |   -1.60 2947 |   -0.64 2319 |  -14.30 2789 |  Mount St. Mary's
2903  Niko Bundalo              =  -2.24      194  |   -0.93 2525 |   -1.31 2844 |  -12.98 2714 |  UT Arlington
2904  Ty Bevins                 =  -2.25      304  |   -0.30 2017 |   -1.94 3103 |  -17.68 2944 |  Rider
2905  Mason Abittan             =  -2.25      294  |   -0.58 2247 |   -1.67 3012 |  -15.52 2851 |  Weber St.
2906  Keziah Ekissi             =  -2.25      234  |   -1.06 2625 |   -1.19 2762 |   -7.62 2290 |  CSUN
2907  Coen Collier              =  -2.25      180  |   -2.20 3137 |   -0.05 1685 |  -14.72 2807 |  USC Upstate
2908  Kam Wylie                 =  -2.25      144  |   -1.29 2784 |   -0.96 2581 |  -23.20 3094 |  Rider
2909  Brady Loughlin            =  -2.25      292  |   -1.44 2864 |   -0.81 2465 |   -6.44 2169 |  Brown
2910  Samuele Miccoli           =  -2.25      381  |   -1.27 2770 |   -0.98 2604 |   -7.23 2251 |  Niagara


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2911  Jhace Johnson             =  -2.25      234  |   -1.69 2995 |   -0.56 2220 |  -13.67 2753 |  Central Conn. St.
2912  Andrej Acimovic           =  -2.26      219  |   -0.80 2422 |   -1.46 2922 |  -13.70 2754 |  Missouri St.
2913  Cal Furnish               =  -2.26      289  |   -0.89 2501 |   -1.37 2873 |  -10.74 2556 |  Oral Roberts
2914  Davis Bynum               =  -2.26      149  |   -1.71 2998 |   -0.55 2212 |  -26.24 3146 |  Prairie View
2915  Justyn Fernandez          =  -2.27      243  |   -1.51 2909 |   -0.75 2414 |   -5.58 2097 |  UAB
2916  Tyler Ringgold            =  -2.27      289  |   -0.17 1869 |   -2.10 3138 |   -4.19 1968 |  Tulane
2917  Keith McKnight            =  -2.27      346  |   -0.49 2175 |   -1.78 3048 |  -11.73 2642 |  Quinnipiac
2918  Hunter Adam               =  -2.27      415  |   -0.99 2576 |   -1.28 2817 |   -8.29 2351 |  Portland
2919  Trevor Hennig             =  -2.27      231  |   -1.25 2762 |   -1.02 2632 |   -5.57 2096 |  ETSU
2920  Sean Morgan               =  -2.27      188  |   -0.46 2152 |   -1.81 3063 |  -23.65 3105 |  Stetson


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2921  Jalen Griffith            =  -2.28      161  |   -1.47 2878 |   -0.80 2464 |  -19.70 3019 |  Eastern Wash.
2922  Brendan Johnson           =  -2.28      438  |   -1.33 2813 |   -0.95 2571 |  -18.27 2964 |  Coppin St.
2923  Jack Sullivan             =  -2.28      259  |   -1.04 2612 |   -1.24 2790 |  -11.67 2635 |  Yale
2924  U-Mier Graham             =  -2.28      376  |   -1.79 3029 |   -0.49 2151 |  -11.59 2629 |  UAlbany
2925  Rocco Awad                =  -2.28      230  |   -2.68 3180 |   +0.40 1166 |  -17.00 2926 |  NJIT
2926  Elijah Kelly              =  -2.29      205  |   -2.18 3134 |   -0.10 1738 |   -8.87 2405 |  Longwood
2927  Nasir Whitlock            =  -2.29      267  |   -1.11 2674 |   -1.18 2750 |   -3.71 1925 |  Georgia Tech
2928  Zion Pipkin               =  -2.29      250  |   -1.59 2943 |   -0.70 2365 |  -10.88 2572 |  Sam Houston
2929  Shay Stephens             =  -2.31      255  |   -0.92 2518 |   -1.39 2886 |  -15.36 2840 |  Western Ill.
2930  Spence Sims               =  -2.31      386  |   -0.08 1769 |   -2.23 3152 |  -11.38 2613 |  Winthrop


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2931  Anthony Breland           =  -2.31      184  |   -1.03 2606 |   -1.28 2823 |  -18.30 2966 |  Southern Utah
2932  Cameron Johnson           =  -2.32      281  |   -2.38 3161 |   +0.06 1563 |  -16.08 2880 |  Mercyhurst
2933  Latif Diouf               =  -2.32      207  |   -0.54 2219 |   -1.78 3049 |   -8.21 2348 |  Kent St.
2934  Ja'Corey Robinson         =  -2.32      239  |   -2.20 3136 |   -0.12 1760 |  -14.77 2809 |  Radford
2935  Kameron Tinsley           =  -2.32      290  |   -0.69 2333 |   -1.63 2999 |   -5.90 2126 |  IU Indy
2936  Taj Bryant                =  -2.32      259  |   -2.84 3189 |   +0.51 1049 |  -21.08 3056 |  Wagner
2937  Sayed Sayed               =  -2.33      142  |   -2.62 3174 |   +0.29 1293 |  -24.54 3118 |  Texas Southern
2938  Jaxson Whitaker           =  -2.33      295  |   +0.05 1630 |   -2.38 3164 |  -12.16 2667 |  Central Mich.
2939  Michael Collins           =  -2.34      194  |   -0.38 2080 |   -1.96 3108 |   -6.50 2176 |  Lamar University
2940  Caleb Middleton           =  -2.34      174  |   +0.16 1515 |   -2.49 3178 |  -13.27 2731 |  Coastal Carolina


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2941  Jakai Sanders             =  -2.35      221  |   -1.73 3013 |   -0.61 2288 |  -18.45 2975 |  Monmouth
2942  AJ Dixon                  =  -2.35      113  |   -1.05 2616 |   -1.30 2834 |  -16.64 2906 |  Utah Valley
2943  Sean Van Dorn Jr.         =  -2.36      171  |   +0.08 1598 |   -2.43 3171 |  -28.73 3167 |  Southern U.
2944  Terrence Hampton Jr.      =  -2.36      180  |   -1.48 2889 |   -0.88 2528 |  -25.44 3138 |  Alabama St.
2945  Ethan Blackmon            =  -2.36      150  |   -2.05 3108 |   -0.31 1946 |  -11.38 2612 |  Louisiana Tech
2946  Olavi Suutela             =  -2.36      135  |   -0.64 2291 |   -1.72 3030 |  -15.99 2870 |  UC San Diego
2947  JJ Starling               =  -2.36      316  |   -1.68 2989 |   -0.68 2353 |   -8.83 2399 |  Buffalo
2948  Mike Williams             =  -2.37      325  |   -2.05 3109 |   -0.31 1950 |  -24.72 3120 |  Jackson St.
2949  Derrian Ford              =  -2.38      361  |   -0.11 1802 |   -2.26 3155 |   -4.99 2043 |  Temple
2950  Jozohn Price              =  -2.38      129  |   -0.74 2375 |   -1.64 3002 |  -26.73 3151 |  N.C. Central


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2951  Damien King               =  -2.39      200  |   -1.99 3096 |   -0.40 2052 |  -17.61 2941 |  Le Moyne
2952  DJ Davis                  =  -2.40      173  |   -1.16 2706 |   -1.24 2792 |  -27.12 3155 |  Jackson St.
2953  Myles Parker              =  -2.40      160  |   -2.06 3111 |   -0.34 1979 |  -12.71 2694 |  Marist
2954  Andrew Austin             =  -2.41      113  |   -1.84 3049 |   -0.57 2232 |  -26.46 3147 |  Eastern Ill.
2955  Justin Jones              =  -2.41      256  |   -2.14 3128 |   -0.26 1903 |  -19.38 3005 |  Norfolk St.
2956  Favour Aire               =  -2.41      108  |   -1.71 3003 |   -0.69 2363 |  -30.70 3185 |  Coppin St.
2957  Jamyron Keller            =  -2.41      272  |   -1.93 3076 |   -0.48 2139 |  -10.59 2540 |  Louisiana
2958  Josh Ibukunoluwa          =  -2.42      141  |   -2.10 3121 |   -0.32 1967 |  -15.69 2858 |  Bradley
2959  Elijah Mitchell           =  -2.42      254  |   -1.54 2921 |   -0.88 2530 |  -23.46 3100 |  Prairie View
2960  Camden Thompson           =  -2.42      213  |   -0.97 2554 |   -1.45 2919 |  -22.55 3087 |  Oakland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2961  Manning Shareef           =  -2.43      179  |   -1.15 2703 |   -1.27 2814 |  -17.37 2932 |  Northern Colo.
2962  Chase Dawson              =  -2.43      371  |   -0.29 1999 |   -2.14 3142 |   -9.53 2465 |  Morehead St.
2963  Jaiden Feroah             =  -2.44      324  |   -1.67 2985 |   -0.76 2427 |  -16.16 2884 |  Southern Utah
2964  Ta'Zir Smith              =  -2.44      300  |   -2.16 3129 |   -0.28 1919 |  -14.53 2799 |  Robert Morris
2965  Guzman Vasilic            =  -2.45      218  |   -0.85 2467 |   -1.60 2990 |  -16.40 2891 |  Cal Poly
2966  Trey Brown                =  -2.45      288  |   -2.14 3126 |   -0.31 1943 |  -19.70 3020 |  N.C. Central
2967  Pearse McGuinn            =  -2.45      106  |   -0.18 1886 |   -2.27 3156 |  -25.71 3141 |  Stonehill
2968  Luke Kearney              =  -2.45      184  |   -0.54 2218 |   -1.91 3096 |  -15.51 2850 |  Portland St.
2969  Haki Muhammad II          =  -2.46      105  |   -0.76 2394 |   -1.70 3022 |  -26.79 3152 |  Southeastern La.
2970  Will Gerdes               =  -2.46      128  |   -1.10 2668 |   -1.35 2866 |  -19.90 3026 |  UNI


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2971  Jeromy Davis              =  -2.46      288  |   -0.69 2331 |   -1.77 3047 |   -9.10 2424 |  Ga. Southern
2972  Daniel Ntambwe            =  -2.47      201  |   -1.51 2908 |   -0.95 2577 |  -19.04 2999 |  Eastern Ill.
2973  Ryan Pettis               =  -2.47      164  |   -2.05 3107 |   -0.43 2083 |  -25.06 3132 |  Wagner
2974  Jordan Muller             =  -2.48      314  |   -0.44 2133 |   -2.03 3125 |   -7.72 2301 |  California Baptist
2975  Julius Gizzi              =  -2.48      183  |   -1.20 2733 |   -1.28 2818 |  -16.41 2893 |  Bellarmine
2976  Miles Webb                =  -2.48      273  |   -0.79 2411 |   -1.69 3019 |  -12.90 2709 |  USC Upstate
2977  Stephaun Walker           =  -2.49      267  |   -1.44 2858 |   -1.05 2654 |  -11.72 2639 |  Alabama A&M
2978  Jamai Felt                =  -2.49      153  |   -1.62 2958 |   -0.87 2521 |  -15.12 2829 |  Little Rock
2979  Devon Malcolm             =  -2.50      140  |   -3.39 3208 |   +0.88  715 |  -14.94 2820 |  UC Riverside
2980  Jackson Seastrunk         =  -2.51      116  |   -0.81 2433 |   -1.70 3023 |  -18.34 2968 |  Bradley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2981  Anton Safin               =  -2.51       97  |   -1.21 2736 |   -1.31 2836 |  -20.61 3047 |  California Baptist
2982  Anthony Igiede            =  -2.51      375  |   -0.31 2021 |   -2.21 3150 |  -10.01 2498 |  Southern Miss.
2983  Ayden Carter              =  -2.51      225  |   -0.42 2123 |   -2.09 3136 |  -18.79 2987 |  Detroit Mercy
2984  Jinwoo Kim                =  -2.51      372  |   -1.02 2590 |   -1.50 2940 |  -11.27 2600 |  Navy
2985  Jalen Carruth             =  -2.52      117  |   -0.24 1943 |   -2.28 3157 |  -19.96 3029 |  Alabama A&M
2986  Elijah Hernandez          =  -2.53      125  |   -1.91 3067 |   -0.62 2299 |  -41.23 3207 |  Ark.-Pine Bluff
2987  Luke Jungers              =  -2.53      275  |   -1.64 2972 |   -0.89 2536 |   -8.59 2379 |  Iona
2988  Justin Hinds              =  -2.53      158  |   -0.73 2367 |   -1.80 3059 |   -8.91 2410 |  Air Force
2989  Devin Dinkins             =  -2.54      180  |   -1.65 2973 |   -0.89 2535 |   -9.99 2497 |  Delaware
2990  Saxby Sunderland          =  -2.54      266  |   -0.96 2550 |   -1.58 2981 |  -29.14 3173 |  Alcorn


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
2991  B.J. Davis-Ray            =  -2.54      388  |   -1.80 3034 |   -0.74 2405 |   -8.05 2334 |  Northern Ky.
2992  Meechie White             =  -2.55      212  |   -0.85 2473 |   -1.69 3018 |  -12.81 2702 |  Indiana St.
2993  Cham Okey                 =  -2.55      265  |   -0.76 2397 |   -1.79 3053 |  -15.96 2869 |  LSU New Orleans
2994  Cahmai Crosby             =  -2.55      257  |   -1.45 2865 |   -1.10 2688 |  -16.79 2917 |  Omaha
2995  Geon Hutchins             =  -2.56      193  |   -2.07 3113 |   -0.48 2140 |  -15.35 2838 |  UNI
2996  Tai Hamilton              =  -2.56      109  |   -1.92 3070 |   -0.64 2320 |  -23.97 3110 |  Winthrop
2997  Cade Orness               =  -2.56      167  |   -2.17 3131 |   -0.39 2043 |  -20.36 3041 |  Mount St. Mary's
2998  Quron Elliott             =  -2.57      317  |   -0.13 1821 |   -2.44 3172 |   -7.80 2309 |  Manhattan
2999  Aaron Powell              =  -2.57      226  |   -1.83 3046 |   -0.73 2397 |  -18.15 2961 |  Weber St.
3000  Seth Hubbard              =  -2.57      328  |   -1.44 2860 |   -1.13 2710 |  -11.47 2620 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3001  Matt Anglo                =  -2.58      172  |   -0.84 2456 |   -1.74 3037 |  -29.01 3171 |  Mississippi Val.
3002  Riley Parker              =  -2.58      368  |   -1.49 2891 |   -1.09 2677 |   -9.87 2484 |  Portland
3003  Dyllan Thompson           =  -2.58      171  |   -0.07 1752 |   -2.51 3179 |  -21.67 3071 |  Weber St.
3004  Ibrahima Traore           =  -2.58      269  |   -2.08 3114 |   -0.50 2169 |  -14.39 2795 |  Morgan St.
3005  Khayri Dunn               =  -2.59      221  |   -0.14 1839 |   -2.44 3173 |  -16.99 2924 |  UNC Asheville
3006  Chandler Thomas           =  -2.59       99  |   -1.07 2638 |   -1.52 2953 |  -29.84 3181 |  N.C. Central
3007  Samuel Shoptaw            =  -2.60      207  |   -1.48 2884 |   -1.12 2700 |  -11.19 2591 |  South Alabama
3008  Nigel Thomas              =  -2.60      130  |   -1.73 3012 |   -0.87 2518 |  -36.42 3199 |  Alcorn
3009  Cornelius Robinson Jr.    =  -2.60      200  |   -1.33 2808 |   -1.28 2816 |  -16.52 2895 |  Hampton
3010  DeAndre Williams          =  -2.61      376  |   -0.77 2406 |   -1.84 3072 |  -11.81 2647 |  Maine


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3011  Jaden Smith               =  -2.61      188  |   -1.82 3041 |   -0.79 2451 |  -17.02 2927 |  Ball St.
3012  Mooda Gittens             =  -2.62      164  |   -1.32 2806 |   -1.30 2829 |  -15.44 2846 |  Sacred Heart
3013  Jayden Kelsey             =  -2.62      172  |   -1.23 2746 |   -1.39 2890 |  -11.54 2624 |  Binghamton
3014  Jovan Ristic              =  -2.62      278  |   -2.20 3138 |   -0.42 2078 |  -14.36 2791 |  UMBC
3015  Jason Kimbrough Jr.       =  -2.63      311  |   -0.66 2306 |   -1.97 3111 |  -21.16 3062 |  Texas Southern
3016  Christian Valarezo        =  -2.63      188  |   -0.87 2488 |   -1.76 3041 |  -13.67 2752 |  West Florida
3017  Deandre Jones             =  -2.63      169  |   -1.71 2999 |   -0.92 2562 |  -20.96 3054 |  Cleveland St.
3018  Cole Farrell              =  -2.64      231  |   -1.81 3038 |   -0.82 2480 |  -13.66 2751 |  Niagara
3019  Tybo Bailey               =  -2.64      197  |   -1.57 2938 |   -1.07 2660 |  -16.69 2911 |  Southeastern La.
3020  John St. Germain III      =  -2.66      149  |   -1.86 3055 |   -0.79 2450 |  -21.18 3063 |  Holy Cross


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3021  Eddie Cooke III           =  -2.66      239  |   -3.30 3204 |   +0.63  953 |  -17.48 2937 |  Robert Morris
3022  Kieran Mullen             =  -2.67      173  |   -1.95 3084 |   -0.72 2387 |  -12.98 2715 |  Fla. Atlantic
3023  Ewan Steele               =  -2.68      129  |   -2.06 3110 |   -0.62 2297 |  -25.33 3136 |  Stonehill
3024  Alphonzo Billups III      =  -2.68      385  |   -0.77 2407 |   -1.91 3091 |   -4.52 1996 |  Longwood
3025  Angel Montas Jr.          =  -2.68      295  |   -0.84 2465 |   -1.84 3069 |   -9.82 2483 |  Toledo
3026  Alex Montes               =  -2.68      157  |   -0.85 2470 |   -1.83 3068 |  -27.82 3160 |  Florida A&M
3027  John Roland               =  -2.69      110  |   -1.24 2760 |   -1.44 2914 |  -23.26 3095 |  William & Mary
3028  KyeRon Lindsay-Martin     =  -2.70      157  |   -0.06 1742 |   -2.63 3193 |  -13.49 2738 |  UAB
3029  Tanner Vogel              =  -2.71      233  |   -0.28 1997 |   -2.42 3167 |  -24.49 3117 |  Eastern Ill.
3030  Caleb Williams            =  -2.71      272  |   -0.81 2428 |   -1.90 3089 |  -20.06 3034 |  Jacksonville


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3031  Paul McMillan IV          =  -2.71      271  |   -1.40 2844 |   -1.31 2843 |  -23.36 3097 |  Alabama St.
3032  JJ Kelly                  =  -2.72      273  |   -1.26 2767 |   -1.46 2928 |  -10.80 2566 |  UTSA
3033  Dramane Camara            =  -2.73      245  |   -0.85 2471 |   -1.88 3082 |  -20.01 3031 |  Norfolk St.
3034  Titas Sargiunas           =  -2.74      387  |   -1.19 2729 |   -1.54 2965 |  -11.34 2607 |  Lipscomb
3035  Aris Rodriguez            =  -2.74      236  |   -1.23 2748 |   -1.51 2946 |  -15.78 2863 |  Utah Tech
3036  Victor Vanderstraeten     =  -2.75      411  |   -1.49 2894 |   -1.26 2804 |  -14.29 2788 |  NJIT
3037  Augustine Ekwe            =  -2.75      377  |   -2.04 3105 |   -0.71 2383 |  -16.69 2912 |  Weber St.
3038  Langston Reynolds         =  -2.77      328  |   -1.09 2654 |   -1.68 3016 |  -13.57 2744 |  Northern Colo.
3039  Khalil Williams           =  -2.78      298  |   -1.58 2939 |   -1.20 2765 |  -13.02 2717 |  Le Moyne
3040  Tyler Weaver              =  -2.78      133  |   -1.69 2994 |   -1.09 2675 |  -16.54 2897 |  Utah Valley


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3041  Josiah Coleman            =  -2.78      313  |   -4.04 3213 |   +1.26  467 |  -10.08 2504 |  New Hampshire
3042  Jaylin Payne              =  -2.78      110  |   -1.94 3080 |   -0.84 2498 |  -14.16 2784 |  FIU
3043  Tyler Jones               =  -2.79      438  |   -2.83 3188 |   +0.04 1588 |  -10.69 2550 |  UAlbany
3044  Max Ortega                =  -2.80      109  |   -1.74 3016 |   -1.06 2656 |  -25.23 3134 |  Loyola Maryland
3045  Joshua DeCady             =  -2.81      285  |   -1.25 2763 |   -1.56 2977 |  -12.74 2696 |  Hofstra
3046  Willie Foster             =  -2.82      241  |   -1.56 2933 |   -1.26 2805 |  -14.38 2793 |  Northern Ky.
3047  Roman Miller              =  -2.83      135  |   -1.05 2617 |   -1.78 3051 |  -29.67 3178 |  Stetson
3048  Tayvion Tangiora          =  -2.84      163  |   -1.82 3042 |   -1.01 2619 |  -16.65 2907 |  Morehead St.
3049  London Maiden             =  -2.84      216  |   -2.24 3143 |   -0.60 2279 |  -20.95 3053 |  Detroit Mercy
3050  Jayme Mitchell Jr.        =  -2.84      167  |   -2.58 3173 |   -0.27 1906 |  -18.66 2981 |  Hampton


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3051  Marcos Gonzales           =  -2.85      113  |   -0.87 2491 |   -1.97 3110 |  -25.00 3129 |  The Citadel
3052  Jordan Pennick            =  -2.86      344  |   -1.31 2797 |   -1.54 2964 |  -10.18 2516 |  Navy
3053  Jamie Phillips Jr.        =  -2.86      348  |   -0.05 1729 |   -2.81 3198 |  -18.38 2972 |  Jacksonville
3054  Tafara Gapare             =  -2.86      341  |   -2.21 3139 |   -0.66 2334 |  -19.49 3008 |  Coppin St.
3055  Justin Page               =  -2.87      239  |   -0.31 2024 |   -2.56 3184 |  -27.43 3157 |  Southern U.
3056  Denver Anglin             =  -2.88      344  |   -0.75 2390 |   -2.13 3140 |   -9.95 2495 |  Merrimack
3057  Chris Fields Jr.          =  -2.88      422  |   -0.55 2226 |   -2.33 3160 |  -19.82 3025 |  Oakland
3058  Jayden Mott               =  -2.88      167  |   -1.93 3077 |   -0.95 2573 |  -19.67 3017 |  Central Conn. St.
3059  Devin Booker              =  -2.90      239  |   -1.24 2756 |   -1.66 3010 |  -12.62 2691 |  La Salle
3060  Cortez Graham-Howard      =  -2.91      136  |   -1.43 2852 |   -1.48 2935 |  -28.84 3168 |  North Ala.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3061  Daniel Thomas             =  -2.92      344  |   -1.24 2761 |   -1.67 3015 |  -13.18 2725 |  UNC Asheville
3062  Keenan Garner             =  -2.92      308  |   -0.55 2225 |   -2.37 3163 |  -12.82 2704 |  Central Mich.
3063  Jude Haigh                =  -2.93      149  |   -1.74 3017 |   -1.19 2760 |  -22.57 3088 |  Holy Cross
3064  Aaron Davis               =  -2.94      200  |   -2.36 3160 |   -0.58 2251 |  -16.69 2913 |  Hampton
3065  Kendall Blue              =  -2.94      199  |   -0.50 2189 |   -2.43 3170 |   -7.00 2225 |  St. Thomas (MN)
3066  Darrae Goodwin            =  -2.95      359  |   -1.66 2982 |   -1.28 2820 |  -20.06 3033 |  UIW
3067  Mark Butler               =  -2.95      310  |   -1.28 2777 |   -1.67 3014 |  -20.35 3040 |  Rider
3068  Adam Tokpah               =  -2.95      200  |   -2.90 3192 |   -0.05 1688 |  -33.35 3191 |  Alcorn
3069  Josiah Dunham             =  -2.96      200  |   -1.62 2960 |   -1.33 2853 |  -18.84 2989 |  Southern Ind.
3070  Jeremiah Kwarteng         =  -2.96      277  |   -1.83 3047 |   -1.12 2705 |  -17.16 2929 |  Morgan St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3071  Zine Eddine Bedri         =  -2.96      156  |   -0.93 2531 |   -2.03 3123 |   -9.29 2442 |  San Jose St.
3072  Tristen Wilson            =  -2.96      371  |   -2.27 3145 |   -0.70 2369 |  -15.43 2844 |  Holy Cross
3073  Jah-Mel Bruce             =  -2.97      185  |   -1.32 2807 |   -1.64 3004 |  -20.30 3037 |  Nicholls
3074  Tyler Spratt              =  -2.98      259  |   -1.60 2949 |   -1.38 2881 |  -20.52 3044 |  Detroit Mercy
3075  Jordan Skyers             =  -2.98      379  |   -1.34 2814 |   -1.64 3003 |  -17.58 2940 |  Norfolk St.
3076  Joel Cwik                 =  -2.99      198  |   -2.03 3104 |   -0.95 2578 |  -22.68 3089 |  Winthrop
3077  Kelcy Phipps              =  -2.99      269  |   -1.46 2871 |   -1.53 2957 |  -15.08 2825 |  UNC Asheville
3078  Xavier Istomin-Monroe     =  -3.00      148  |   -0.99 2578 |   -2.01 3119 |  -28.66 3166 |  Detroit Mercy
3079  Aaron Hall                =  -3.01      121  |   -2.38 3162 |   -0.62 2301 |  -34.42 3195 |  Southern U.
3080  Elijah Elliott            =  -3.01      270  |   -1.27 2769 |   -1.74 3038 |  -11.91 2654 |  North Florida


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3081  Tory James Jr.            =  -3.02      220  |   -1.59 2940 |   -1.44 2909 |  -28.91 3170 |  Mississippi Val.
3082  Ken Walker                =  -3.03      173  |   -1.08 2645 |   -1.95 3105 |  -18.17 2963 |  Saint Peter's
3083  Noah Limol                =  -3.05      143  |   -1.86 3053 |   -1.19 2759 |  -24.07 3112 |  Mount St. Mary's
3084  Sebastien Emenalo         =  -3.05      217  |   -1.95 3085 |   -1.10 2685 |  -18.07 2958 |  Loyola Maryland
3085  Jaden Ellis               =  -3.05      143  |   -1.68 2986 |   -1.37 2877 |  -19.49 3009 |  Army West Point
3086  Julien Smith              =  -3.05      121  |   -3.15 3201 |   +0.10 1510 |  -25.57 3139 |  Mount St. Mary's
3087  Makoi Mabor Makoi         =  -3.06      257  |   -1.88 3062 |   -1.17 2743 |  -16.06 2877 |  Mercer
3088  James Dyson-Merwe         =  -3.06       97  |   -1.30 2786 |   -1.76 3045 |  -23.04 3092 |  Evansville
3089  Ryan Archey               =  -3.06      181  |   -1.27 2773 |   -1.79 3056 |  -23.47 3101 |  N.C. Central
3090  Kehlin Farooq             =  -3.07      253  |   -0.61 2273 |   -2.45 3174 |  -23.89 3108 |  Texas Southern


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3091  Chase Rawlins             =  -3.07      244  |   -2.16 3130 |   -0.91 2552 |   -5.38 2074 |  UC Davis
3092  Darius Livingston         =  -3.08      339  |   -2.26 3144 |   -0.81 2474 |  -16.74 2916 |  Robert Morris
3093  Tymias Williams           =  -3.09      370  |   -1.97 3093 |   -1.12 2701 |  -25.67 3140 |  Mississippi Val.
3094  Kobe Edwards              =  -3.10      117  |   -1.02 2595 |   -2.08 3130 |  -18.07 2957 |  Col. of Charleston
3095  Bobby Gardner             =  -3.11      347  |   -1.88 3059 |   -1.23 2780 |  -25.01 3131 |  UMES
3096  Christian Richardson      =  -3.11      206  |   -0.77 2401 |   -2.35 3162 |  -38.03 3202 |  Alcorn
3097  Gabe Pickens              =  -3.12      121  |   -1.51 2903 |   -1.62 2993 |  -22.47 3086 |  New Mexico St.
3098  Daveyon Lydner            =  -3.13      158  |   -1.95 3086 |   -1.17 2744 |  -25.81 3143 |  Coppin St.
3099  Trent Edwards             =  -3.14      357  |   -2.95 3194 |   -0.19 1831 |  -15.43 2845 |  Morgan St.
3100  Andre Pasha               =  -3.15      339  |   -1.89 3064 |   -1.27 2809 |  -12.03 2661 |  Bryant


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3101  Tayeshawn Cunningham-Pemb =  -3.16      274  |   -1.74 3014 |   -1.42 2901 |  -15.08 2827 |  Quinnipiac
3102  Rob Diaz III              =  -3.16      327  |   -1.31 2798 |   -1.85 3076 |  -12.47 2681 |  North Dakota St.
3103  Tyrell Bowles             =  -3.17      272  |   -2.52 3168 |   -0.66 2332 |  -17.66 2943 |  LIU
3104  Devon Arlington           =  -3.18      262  |   -2.84 3190 |   -0.34 1980 |  -16.51 2894 |  Stonehill
3105  Alfred Worrell Jr.        =  -3.20      347  |   -1.66 2980 |   -1.54 2962 |  -15.45 2847 |  Morgan St.
3106  Roderick Williams Jr      =  -3.20      164  |   -1.42 2850 |   -1.78 3050 |  -17.53 2939 |  South Alabama
3107  Nick Jones                =  -3.21      235  |   -1.27 2772 |   -1.94 3102 |  -19.02 2998 |  LSU New Orleans
3108  John Kelly                =  -3.21      260  |   -2.63 3176 |   -0.58 2248 |  -18.91 2996 |  NJIT
3109  Devin Ceaser              =  -3.24      225  |   -2.69 3181 |   -0.55 2210 |  -16.94 2921 |  UMBC
3110  Lance Stone               =  -3.24      222  |   -1.59 2942 |   -1.65 3007 |  -22.23 3081 |  Detroit Mercy


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3111  Shelton Henton            =  -3.25      184  |   -1.22 2740 |   -2.03 3124 |  -14.86 2817 |  Lafayette
3112  Khalil Farmer             =  -3.26      331  |   -1.37 2827 |   -1.90 3086 |  -19.93 3027 |  Rider
3113  Drey Carter               =  -3.27      242  |   -0.65 2305 |   -2.62 3190 |  -19.51 3011 |  North Ala.
3114  Tayshaun Wells            =  -3.31      226  |   -1.75 3021 |   -1.55 2970 |  -22.87 3090 |  Gardner-Webb
3115  Aidan Richard             =  -3.31      374  |   -2.28 3147 |   -1.03 2635 |  -15.63 2856 |  Holy Cross
3116  Ralph Martino Jr.         =  -3.32      211  |   -1.42 2849 |   -1.90 3088 |  -28.85 3169 |  Florida A&M
3117  Ace Valentine             =  -3.32      272  |   -1.49 2897 |   -1.83 3067 |  -18.70 2985 |  Robert Morris
3118  DeAndre Craig             =  -3.33      307  |   -0.54 2220 |   -2.79 3197 |  -10.34 2522 |  Purdue Fort Wayne
3119  Shaedon Simpson           =  -3.33      129  |   -2.10 3122 |   -1.23 2784 |  -23.91 3109 |  Saint Peter's
3120  Bahsil Laster             =  -3.34      362  |   -1.61 2953 |   -1.73 3031 |  -18.54 2977 |  Norfolk St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3121  Jacen Holloway            =  -3.35      356  |   -2.74 3182 |   -0.61 2285 |  -10.58 2539 |  Army West Point
3122  Clarence Massamba         =  -3.35      250  |   -1.95 3083 |   -1.40 2896 |   -5.43 2077 |  UC Davis
3123  JR Bartelus               =  -3.35      206  |   -2.49 3167 |   -0.86 2508 |  -17.85 2949 |  North Florida
3124  Danny Stephens            =  -3.36      239  |   -2.54 3169 |   -0.83 2482 |  -16.41 2892 |  Western Ill.
3125  Tajae Jones               =  -3.37      176  |   -2.63 3175 |   -0.74 2402 |  -30.10 3184 |  Wagner
3126  Jacoi Hutchinson          =  -3.38      353  |   -1.62 2955 |   -1.76 3042 |  -11.61 2630 |  Troy
3127  Jermaine Coleman          =  -3.38      132  |   -1.82 3039 |   -1.56 2975 |  -26.55 3148 |  Youngstown St.
3128  Braylhan Thomas           =  -3.38      184  |   -2.00 3098 |   -1.38 2884 |  -35.38 3198 |  Alcorn
3129  Royal Blue Smith          =  -3.39      139  |   -1.30 2791 |   -2.09 3137 |  -11.78 2644 |  Arkansas St.
3130  Nathan Ojukwu             =  -3.41      140  |   -0.88 2498 |   -2.53 3181 |  -24.61 3119 |  Northwestern St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3131  AJ Dent                   =  -3.41      386  |   -3.41 3209 |   -0.00 1643 |  -14.10 2776 |  Nicholls
3132  Devin Davenport           =  -3.44      143  |   -1.81 3036 |   -1.63 2997 |  -33.63 3192 |  Eastern Ill.
3133  Teon Tindal               =  -3.45      158  |   -1.44 2861 |   -2.00 3116 |  -21.46 3069 |  South Carolina St.
3134  Anthony Arrington, Jr.    =  -3.45      316  |   -1.36 2823 |   -2.09 3135 |  -18.34 2967 |  Mount St. Mary's
3135  Jalen Brown               =  -3.47      200  |   -2.23 3142 |   -1.24 2794 |  -21.85 3074 |  Montana
3136  Michael Wilson Jr.        =  -3.49      401  |   -1.96 3090 |   -1.52 2955 |  -16.87 2918 |  Canisius
3137  Grant Whitaker            =  -3.49      151  |   -1.07 2633 |   -2.42 3168 |  -25.00 3130 |  Bellarmine
3138  Gideon Ekukwai            =  -3.50      190  |   -1.33 2810 |   -2.17 3143 |  -15.15 2831 |  Delaware St.
3139  Jackson Skipper           =  -3.50      202  |   -1.87 3056 |   -1.63 2998 |  -23.79 3106 |  Gardner-Webb
3140  Ben Kalonji               =  -3.51      231  |   -2.64 3177 |   -0.87 2519 |  -21.98 3077 |  Chicago St.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3141  Marko Markovic            =  -3.54      114  |   -2.41 3164 |   -1.13 2715 |  -29.55 3176 |  East Texas A&M
3142  James Jones               =  -3.55      229  |   -2.88 3191 |   -0.67 2341 |  -18.35 2970 |  Central Conn. St.
3143  Godswill Erheriene        =  -3.56      353  |   -1.71 3001 |   -1.84 3075 |  -20.15 3036 |  UIW
3144  Victor Ezeh               =  -3.57      305  |   -3.18 3202 |   -0.39 2036 |  -24.79 3121 |  UMES
3145  Rayvon Griffith           =  -3.57      219  |   +0.17 1498 |   -3.75 3213 |  -21.10 3057 |  Cleveland St.
3146  Zach Kraft                =  -3.61      276  |   -1.18 2724 |   -2.42 3169 |  -13.14 2724 |  North Dakota
3147  Pavle Stosic              =  -3.61      173  |   -0.74 2374 |   -2.87 3202 |  -25.27 3135 |  FDU
3148  Davius Loury              =  -3.64      156  |   -2.56 3171 |   -1.08 2670 |  -29.48 3174 |  Chicago St.
3149  Deraje Agbaosi            =  -3.64      357  |   -2.55 3170 |   -1.09 2674 |  -17.93 2951 |  Mercyhurst
3150  Everett Barnes            =  -3.64      178  |   -2.75 3184 |   -0.89 2539 |  -23.31 3096 |  Loyola Maryland


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3151  Jahmari Hamilton-Brown    =  -3.64      157  |   -2.14 3125 |   -1.50 2943 |  -45.93 3211 |  Ark.-Pine Bluff
3152  Ries Naugle               =  -3.64      364  |   -2.08 3115 |   -1.57 2980 |  -13.51 2740 |  USC Upstate
3153  Braylon Johnson           =  -3.67      195  |   -1.32 2803 |   -2.34 3161 |  -41.42 3208 |  Ark.-Pine Bluff
3154  Luke Mayberry             =  -3.67      145  |   -2.81 3186 |   -0.86 2513 |  -23.85 3107 |  Navy
3155  Khalil Badru              =  -3.70      232  |   -0.45 2144 |   -3.24 3211 |  -13.22 2727 |  Vermont
3156  Kahlil Singleton          =  -3.71      327  |   -1.91 3068 |   -1.80 3060 |  -17.24 2930 |  LSU New Orleans
3157  Mike James                =  -3.72      259  |   -1.73 3008 |   -2.00 3115 |  -26.58 3149 |  Alabama St.
3158  Daniel Dormu              =  -3.75      259  |   -1.50 2899 |   -2.25 3154 |  -28.53 3165 |  Southern U.
3159  Mario Tatum, Jr.          =  -3.76      369  |   -1.85 3052 |   -1.91 3090 |  -16.36 2889 |  NJIT
3160  Nate Fouts                =  -3.76      305  |   -2.02 3102 |   -1.73 3032 |  -20.32 3038 |  Canisius


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3161  Juaquin Dixon             =  -3.77      173  |   -2.65 3178 |   -1.12 2698 |  -25.71 3142 |  West Ga.
3162  Malek Robinson            =  -3.77      315  |   -2.34 3157 |   -1.43 2904 |  -19.35 3003 |  Chicago St.
3163  Jahseem Felton            =  -3.77      136  |   -1.87 3057 |   -1.91 3092 |  -40.89 3206 |  Alcorn
3164  Trenton Ruth              =  -3.78      262  |   -2.57 3172 |   -1.21 2769 |  -18.90 2994 |  Stonehill
3165  Deondrea Lindsey          =  -3.79      202  |   -2.74 3183 |   -1.05 2655 |  -15.42 2843 |  Tennessee St.
3166  Chandler Davis            =  -3.80      200  |   -2.35 3159 |   -1.45 2917 |  -29.79 3180 |  Florida A&M
3167  Flash Burton              =  -3.81      295  |   -2.30 3149 |   -1.51 2948 |  -17.50 2938 |  UMBC
3168  Kean Webb                 =  -3.82      224  |   -2.34 3158 |   -1.48 2934 |  -22.01 3078 |  UAlbany
3169  Vince Buzelis             =  -3.83      358  |   -1.94 3079 |   -1.89 3084 |   -9.08 2422 |  South Dakota
3170  Jesse Mcintosh            =  -3.86      177  |   -0.73 2363 |   -3.14 3209 |  -22.46 3085 |  William & Mary


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3171  LeBron Thomas             =  -3.87      113  |   -1.96 3089 |   -1.91 3093 |  -26.94 3154 |  Green Bay
3172  Darrion Sutton            =  -3.87      236  |   -1.28 2780 |   -2.58 3188 |  -22.34 3082 |  Southeast Mo. St.
3173  Kaden Stuckey             =  -3.87      153  |   -1.70 2997 |   -2.17 3146 |  -29.68 3179 |  Le Moyne
3174  Carter Berg-McLean        =  -3.89      305  |   -2.13 3123 |   -1.76 3043 |  -16.64 2904 |  Loyola Maryland
3175  Dorian McMillian          =  -3.94      404  |   -3.14 3200 |   -0.80 2455 |  -25.13 3133 |  Jackson St.
3176  Chas Lewless              =  -3.95      330  |   -1.89 3065 |   -2.06 3127 |  -18.85 2992 |  West Ga.
3177  Juok Riak                 =  -3.95      148  |   -1.27 2771 |   -2.68 3195 |  -29.65 3177 |  Southern Utah
3178  Karris Bilal              =  -3.95      396  |   -2.81 3187 |   -1.14 2722 |  -21.90 3076 |  Texas Southern
3179  Rex Stirling              =  -3.96      128  |   -1.95 3087 |   -2.01 3117 |  -36.66 3200 |  Jacksonville
3180  Nicholas McLean           =  -3.96      181  |   -1.39 2840 |   -2.57 3186 |  -21.37 3065 |  Queens (NC)


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3181  Alvin Cole                =  -3.98      276  |   -2.77 3185 |   -1.21 2774 |  -28.41 3164 |  UMES
3182  MACALEAB.RICH             =  -3.99      140  |   -2.23 3141 |   -1.76 3044 |  -46.51 3213 |  Ark.-Pine Bluff
3183  Josh Pratt                =  -4.02      261  |   -2.00 3099 |   -2.02 3121 |   -6.28 2157 |  Columbia
3184  Drew McKenna              =  -4.05      254  |   -3.26 3203 |   -0.80 2454 |  -16.26 2887 |  New Hampshire
3185  Calvin Sirmans            =  -4.07      330  |   -1.44 2859 |   -2.63 3191 |  -34.29 3194 |  Alcorn
3186  Jordan Lowery             =  -4.08      192  |   -2.09 3118 |   -1.99 3113 |  -24.94 3126 |  Cleveland St.
3187  Jai’chaunn Hayes          =  -4.11      297  |   -2.00 3100 |   -2.11 3139 |  -39.92 3205 |  Ark.-Pine Bluff
3188  Armari Carraway           =  -4.12      155  |   -1.65 2975 |   -2.47 3175 |  -29.49 3175 |  Chicago St.
3189  Geoff Sprouse             =  -4.23      364  |   -3.05 3197 |   -1.19 2758 |  -18.45 2976 |  Mercyhurst
3190  Gabriel Martinez          =  -4.32      300  |   -1.83 3045 |   -2.48 3177 |  -30.73 3186 |  Mississippi Val.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3191  CJ Smith                  =  -4.34      283  |   -1.77 3024 |   -2.57 3187 |  -39.66 3204 |  Ark.-Pine Bluff
3192  Jaden Miller              =  -4.36      183  |   -0.84 2455 |   -3.52 3212 |  -33.72 3193 |  Eastern Ill.
3193  Nikk Williams             =  -4.36      227  |   -3.31 3207 |   -1.04 2647 |  -33.08 3188 |  Jackson St.
3194  Bryce Baker               =  -4.36      359  |   -1.13 2687 |   -3.23 3210 |  -22.10 3080 |  Rider
3195  Ben Pearce                =  -4.39      324  |   -2.47 3166 |   -1.93 3099 |  -13.57 2746 |  Manhattan
3196  Micah Bell                =  -4.48      209  |   -2.42 3165 |   -2.06 3129 |  -31.35 3187 |  Prairie View
3197  Dayjaun Anderson          =  -4.49      431  |   -1.63 2962 |   -2.86 3200 |  -20.41 3042 |  ULM
3198  Patrick O'Brien           =  -4.51      194  |   -3.72 3211 |   -0.79 2445 |  -25.98 3145 |  Bucknell
3199  Marqueas Bell             =  -4.52      273  |   -1.64 2970 |   -2.88 3203 |  -20.72 3050 |  Southeast Mo. St.
3200  Brandon Weston            =  -4.63      243  |   -1.80 3035 |   -2.83 3199 |  -19.78 3024 |  Southern Miss.


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3201  Trey Thomas               =  -4.64      354  |   -2.33 3153 |   -2.31 3159 |  -33.10 3189 |  Alcorn
3202  Treven Raymon             =  -4.69      196  |   -2.14 3127 |   -2.55 3182 |  -22.93 3091 |  South Carolina St.
3203  Killian Gribben           =  -4.84      186  |   -2.97 3195 |   -1.87 3081 |  -26.68 3150 |  Maine
3204  Markus Blackwell          =  -4.87      111  |   -3.31 3206 |   -1.56 2972 |  -45.96 3212 |  Eastern Ill.
3205  Clinton Efinda            =  -5.01      395  |   -2.06 3112 |   -2.95 3206 |  -19.65 3016 |  Canisius
3206  Daisean Williford         =  -5.02      334  |   -2.08 3116 |   -2.94 3205 |  -27.58 3158 |  Florida A&M
3207  Josh Powell               =  -5.09      216  |   -2.34 3156 |   -2.75 3196 |  -41.61 3209 |  Alcorn
3208  Jaden Kempson             =  -5.11      343  |   -3.74 3212 |   -1.37 2876 |  -27.66 3159 |  Florida A&M
3209  Preist Ryan               =  -5.13      388  |   -3.08 3198 |   -2.05 3126 |  -20.12 3035 |  Canisius
3210  Jalen Tatum               =  -5.15      405  |   -3.30 3205 |   -1.86 3077 |  -37.99 3201 |  Ark.-Pine Bluff


2026-27 Men's D-I (WINVAL-style replica)    through games of 2026 December 20
                               WINVAL/40  MINUTES  |     OFFENSE    |     DEFENSE    |     RAW +/-    |  TEAM
3211  Kalli Johnson             =  -5.35      243  |   -2.33 3154 |   -3.01 3208 |  -43.87 3210 |  Ark.-Pine Bluff
3212  Ma'Kye Taylor             =  -6.01      308  |   -3.14 3199 |   -2.87 3201 |  -38.90 3203 |  Alcorn
3213  Saadiq Moore              =  -6.41      300  |   -4.19 3214 |   -2.22 3151 |  -33.24 3190 |  UMES
3214  Creed Williamson          =  -7.33      323  |   -3.59 3210 |   -3.75 3214 |  -47.96 3214 |  Ark.-Pine Bluff
```
